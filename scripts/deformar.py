"""De una muestra válida saca todas sus versiones dañadas, para atacar a quien la lee.

Como programa:  python deformar.py <muestra> <carpeta nueva>
Desde un ataque: from deformar import variantes  ->  for nombre, contenido in variantes(ruta): ...

JSON: cambia o quita cada valor, uno por uno, y sigue siendo JSON válido (es lo que más se escapa).
Todo archivo: vacío, cortado en varios puntos, bytes cambiados y basura. Siempre las mismas variantes.
"""
import copy
import json
import random
import sys
from pathlib import Path

REEMPLAZOS = (None, 3, -1, True, "x", "", [], {}, [1], {"x": 1})
QUITAR = object()


def _rutas(valor, ruta=()):
    yield ruta
    if isinstance(valor, dict):
        for k in valor:
            yield from _rutas(valor[k], ruta + (k,))
    elif isinstance(valor, list) and valor:
        yield from _rutas(valor[0], ruta + (0,))  # Los demás elementos se leen igual.


def _con(valor, ruta, nuevo):
    if not ruta:
        return nuevo
    copia = copy.deepcopy(valor)
    nodo = copia
    for paso in ruta[:-1]:
        nodo = nodo[paso]
    if nuevo is QUITAR:
        del nodo[ruta[-1]]
    else:
        nodo[ruta[-1]] = nuevo
    return copia


def de_json(valor):
    """(nombre, valor deformado) por cada nodo y cada reemplazo."""
    for ruta in _rutas(valor):
        nombre = "/".join(map(str, ruta)) or "(raíz)"
        if ruta:
            yield f"{nombre} quitado", _con(valor, ruta, QUITAR)
        for nuevo in REEMPLAZOS:
            yield f"{nombre} = {json.dumps(nuevo)}", _con(valor, ruta, copy.deepcopy(nuevo))


def de_bytes(datos: bytes, cambios: int = 40):
    yield "vacío", b""
    yield "basura", b"esto no es lo que esperabas\n" * 50
    for i in sorted({len(datos) * k // 12 for k in range(1, 12)} | {max(0, len(datos) - 1)}):
        yield f"cortado en {i}", datos[:i]
    azar = random.Random(7)
    for i in sorted(azar.sample(range(len(datos)), min(cambios, len(datos)))):
        yield f"byte {i} cambiado", datos[:i] + bytes([datos[i] ^ 0xFF]) + datos[i + 1:]


def variantes(muestra):
    """(nombre, bytes) de todo lo anterior."""
    datos = Path(muestra).read_bytes()
    yield from de_bytes(datos)
    if Path(muestra).suffix.lower() == ".json":
        for nombre, valor in de_json(json.loads(datos.decode("utf-8-sig"))):
            yield nombre, json.dumps(valor, ensure_ascii=False).encode("utf-8")


def main():
    if len(sys.argv) != 3:
        sys.exit("Uso: python deformar.py <muestra> <carpeta nueva>")
    muestra, salida = Path(sys.argv[1]), Path(sys.argv[2])
    if not muestra.is_file():
        sys.exit(f"No existe la muestra: {muestra}")
    if salida.exists() and (not salida.is_dir() or any(salida.iterdir())):
        sys.exit(f"Usa una carpeta nueva o vacía, para no pisar archivos: {salida}")
    try:
        todas = list(variantes(muestra))
    except ValueError:
        sys.exit("La muestra debe ser válida: es un .json que no se puede leer")
    salida.mkdir(parents=True, exist_ok=True)
    indice = {}
    for i, (nombre, contenido) in enumerate(todas):
        archivo = f"{i:04d}{muestra.suffix}"
        (salida / archivo).write_bytes(contenido)
        indice[archivo] = nombre
    (salida / "_indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(todas)} variantes en {salida}")


if __name__ == "__main__":
    main()
