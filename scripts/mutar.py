"""Rompe el código a propósito, de a un cambio, y mira si las pruebas lo notan. Solo Python.

  mutar.py <carpeta> [-n 30] [-t 120] [--semilla 1] [--solo app/calculo.py] -- <comando de pruebas>

Trabaja en copias temporales: la carpeta no se toca. Primero corre las pruebas sin cambios, varias a la vez como después;
si no pasan, no sigue: fallarían por estorbarse y parecería que notan todo.
Un cambio que nadie nota no siempre es una falla: hay cambios que dan lo mismo. Míralos antes de informar.
"""
import argparse
import ast
import os
import random
import shutil
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from queue import Queue

from martillo import correr

FUERA = {".git", "node_modules", ".venv", "venv", "__pycache__", "_simios", "tests", "test", "pruebas", "build", "dist", "docs"}
COMPARAR = {ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt,
            ast.In: ast.NotIn, ast.NotIn: ast.In, ast.Is: ast.IsNot, ast.IsNot: ast.Is}
SIGNO = {ast.Eq: "==", ast.NotEq: "!=", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">=", ast.In: "in", ast.NotIn: "not in",
         ast.Is: "is", ast.IsNot: "is not", ast.And: "and", ast.Or: "or", ast.Add: "+", ast.Sub: "-"}


def cambiar(arbol: ast.AST, elegido: int | None = None) -> list[tuple[int, str]]:
    """Los cambios posibles, siempre en el mismo orden. Con un número, además hace ese."""
    vistos = []

    def anotar(nodo, texto, hacer):
        if len(vistos) == elegido:
            hacer()
        vistos.append((nodo.lineno, texto))

    for nodo in list(ast.walk(arbol)):
        if isinstance(nodo, ast.Compare) and type(nodo.ops[0]) in COMPARAR:
            viejo, nuevo = type(nodo.ops[0]), COMPARAR[type(nodo.ops[0])]
            anotar(nodo, f"{SIGNO[viejo]} por {SIGNO[nuevo]}", lambda: nodo.ops.__setitem__(0, nuevo()))
        elif isinstance(nodo, ast.BoolOp):
            nuevo = ast.Or if isinstance(nodo.op, ast.And) else ast.And
            anotar(nodo, f"{SIGNO[type(nodo.op)]} por {SIGNO[nuevo]}", lambda: setattr(nodo, "op", nuevo()))
        elif isinstance(nodo, ast.BinOp) and type(nodo.op) in (ast.Add, ast.Sub) and not any(
                isinstance(x, (ast.JoinedStr, ast.List)) or isinstance(x, ast.Constant) and isinstance(x.value, (str, bytes)) for x in (nodo.left, nodo.right)):
            nuevo = ast.Sub if isinstance(nodo.op, ast.Add) else ast.Add
            anotar(nodo, f"{SIGNO[type(nodo.op)]} por {SIGNO[nuevo]}", lambda: setattr(nodo, "op", nuevo()))
        elif isinstance(nodo, ast.Constant) and isinstance(nodo.value, bool):
            anotar(nodo, f"{nodo.value} por {not nodo.value}", lambda: setattr(nodo, "value", not nodo.value))
        elif isinstance(nodo, ast.Return) and nodo.value is not None and not isinstance(nodo.value, ast.Constant):
            anotar(nodo, "devolver el resultado por no devolver nada", lambda: setattr(nodo, "value", ast.Constant(None)))
    return vistos


def archivos(carpeta: Path, solo: str | None):
    for raiz, carpetas, nombres in os.walk(carpeta):
        carpetas[:] = sorted(c for c in carpetas if c.lower() not in FUERA)
        for n in sorted(nombres):
            relativa = (Path(raiz) / n).relative_to(carpeta).as_posix()
            if n.endswith(".py") and not n.startswith(("test_", "conftest")) and (not solo or relativa.startswith(solo)):
                yield relativa


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("carpeta", type=Path)
    p.add_argument("-n", type=int, default=30, help="cuántos cambios probar")
    p.add_argument("-t", type=float, default=120, help="segundos por cada corrida de pruebas")
    p.add_argument("--semilla", type=int, default=1)
    p.add_argument("--solo", help="una carpeta o archivo, desde la raíz")
    corte = sys.argv.index("--") if "--" in sys.argv else len(sys.argv)
    comando = sys.argv[corte + 1:]
    a = p.parse_args(sys.argv[1:corte])
    if not a.carpeta.is_dir() or not comando or a.n < 1 or a.t <= 0:
        p.error("falta la carpeta o, después de --, el comando de pruebas, o -n o -t no son mayores que 0")
    puntos, ilegibles = [], 0
    for r in archivos(a.carpeta, a.solo):
        try:
            puntos += [(r, i, *x) for i, x in enumerate(cambiar(ast.parse((a.carpeta / r).read_bytes())))]
        except (SyntaxError, ValueError, OSError):
            ilegibles += 1
    if not puntos:
        sys.exit("No hay código Python donde hacer cambios")
    elegidos = random.Random(a.semilla).sample(puntos, min(a.n, len(puntos)))
    a_la_vez = min(4, max(1, (os.cpu_count() or 2) // 2), len(elegidos))
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"  # Un compilado anterior taparía el cambio.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        copias = Queue()
        for i in range(a_la_vez):
            shutil.copytree(a.carpeta, c := Path(t) / str(i), ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__", "_simios"))
            copias.put(c)

        def probar(punto):
            copia = copias.get()
            try:
                archivo = copia / punto[0]
                original = archivo.read_bytes()
                cambiar(arbol := ast.parse(original), punto[1])  # Sin número no cambia nada: es el control.
                archivo.write_text(ast.unparse(arbol), encoding="utf-8")
                try:
                    return correr(comando, a.t, copia)
                finally:
                    archivo.write_bytes(original)
            finally:
                copias.put(copia)

        with ThreadPoolExecutor(a_la_vez) as grupo:
            try:
                controles = list(grupo.map(probar, [(r, None) for r, *_ in elegidos[:a_la_vez]]))
            except OSError as e:
                p.error(f"no se pudo ejecutar {comando[0]}: {e.strerror}")
            if malo := next((x for x in controles if x[0] != 0), None):
                sys.exit("Las pruebas no pasan sin cambios, así que no se puede medir:\n"
                         + (f"tardaron más de {a.t:g} s; sube -t o deja fuera las más lentas" if malo[0] is None else malo[1][-600:]))
            codigos = [x[0] for x in grupo.map(probar, elegidos)]
    callados = sorted((r, linea, texto) for (r, _, linea, texto), c in zip(elegidos, codigos) if c == 0)
    notados = len(elegidos) - len(callados)
    print(f"Las pruebas notaron {notados} de {len(elegidos)} cambios ({notados * 100 // len(elegidos)} %), de {len(puntos)} posibles")
    if callados:
        print("Nadie notó:")
        for r, linea, texto in callados:
            print(f"  {r}:{linea}  {texto}")
    if ilegibles:
        print(f"Sin mirar: {ilegibles} archivos que no se pueden leer como Python")


if __name__ == "__main__":
    main()
