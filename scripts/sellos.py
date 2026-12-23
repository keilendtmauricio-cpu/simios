"""Lo que ya resistió no se vuelve a atacar mientras no cambie.

  python sellos.py ver <proyecto>                      qué sigue vigente y qué hay que atacar de nuevo
  python sellos.py poner <proyecto> <resultados.json>  sella lo que resistió

resultados.json: [{"entrada": "config.json", "patron": 5, "casos": 300, "archivos": ["app/leer.py"]}]
«archivos» son los del proyecto de los que depende el resultado. Un sello vence solo si cambia alguno de ellos o si
cambia el patrón en references/patrones.md. Se guardan en <proyecto>/informes-simios/sellos.json.
"""
import hashlib
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

PATRONES = Path(__file__).resolve().parents[1] / "references" / "patrones.md"


def huella(datos: bytes) -> str:
    return hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()[:16]  # Git puede cambiar los fines de línea.


def patrones() -> dict[int, str]:
    filas = re.findall(r"(?m)^\| (\d+) \|.*$", texto := PATRONES.read_text(encoding="utf-8"))
    return {int(n): huella(re.search(rf"(?m)^\| {n} \|.*$", texto)[0].encode()) for n in filas}


def valido(s) -> bool:
    return (isinstance(s, dict) and isinstance(s.get("entrada"), str) and bool(s["entrada"].strip())
            and type(s.get("patron")) is int and type(s.get("casos")) is int and s["casos"] > 0)


def leer(ruta: Path) -> tuple[list, bool]:
    """Los sellos que se entienden, y si había algo dañado. Ante la duda no hay sello: se ataca de nuevo."""
    try:
        todos = json.loads(ruta.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return [], False
    except (ValueError, OSError):
        return [], True
    if not isinstance(todos, list):
        return [], True
    sanos = [s for s in todos if valido(s) and isinstance(s.get("fecha"), str) and isinstance(s.get("huella"), str)
             and isinstance(s.get("archivos"), dict) and s["archivos"] and all(isinstance(h, str) for h in s["archivos"].values())]
    return sanos, len(sanos) != len(todos)


def dentro(proyecto: Path, archivo) -> Path | None:
    if not isinstance(archivo, str):
        return None
    try:
        ruta = (proyecto / archivo).resolve()
        return ruta if ruta.is_relative_to(proyecto) and ruta.is_file() else None
    except (OSError, ValueError):
        return None


def por_que_vencio(s: dict, proyecto: Path, vigentes: dict) -> str:
    if vigentes.get(s["patron"]) != s["huella"]:
        return "cambió el patrón"
    for archivo, h in s["archivos"].items():
        ruta = dentro(proyecto, archivo)
        if not ruta:
            return f"ya no está {archivo}"
        if huella(ruta.read_bytes()) != h:
            return f"cambió {archivo}"
    return ""


def ver(proyecto: Path, ruta: Path):
    sellos, danado = leer(ruta)
    actuales = patrones()
    if danado:
        print("AVISO: hay sellos dañados; esos se atacan de nuevo")
    vigentes = [s for s in sellos if not por_que_vencio(s, proyecto, actuales)]
    print(f"VIGENTES, no atacar ({len(vigentes)}):")
    for s in vigentes:
        print(f"  {s['entrada']} x patrón {s['patron']}: {s['casos']} casos, {s['fecha']}")
    vencidos = [s for s in sellos if s not in vigentes]
    print(f"VENCIDOS, atacar de nuevo ({len(vencidos)}):")
    for s in vencidos:
        print(f"  {s['entrada']} x patrón {s['patron']}: {por_que_vencio(s, proyecto, actuales)}")
    print("Lo que no aparece aquí nunca se ha sellado: se ataca.")


def poner(proyecto: Path, ruta: Path, resultados: Path):
    try:
        nuevos = json.loads(resultados.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        sys.exit(f"No puedo leer los resultados: {resultados}")
    actuales = patrones()
    if not isinstance(nuevos, list) or not nuevos:
        sys.exit("Los resultados deben ser una lista con al menos un cruce")
    listos = []
    for i, s in enumerate(nuevos, 1):  # Todos o ninguno.
        if not valido(s) or not isinstance(s.get("archivos"), list) or not s["archivos"]:
            sys.exit(f"Cruce {i}: faltan entrada, patron, casos o archivos. No se selló nada")
        if s["patron"] not in actuales:
            sys.exit(f"Cruce {i}: no existe el patrón {s['patron']}. No se selló nada")
        rutas = {a: dentro(proyecto, a) for a in s["archivos"] if isinstance(a, str)}
        if len(rutas) != len(s["archivos"]) or not all(rutas.values()):
            sys.exit(f"Cruce {i}: un archivo no está en el proyecto o se repite. No se selló nada")
        listos.append({"entrada": s["entrada"].strip(), "patron": s["patron"], "casos": s["casos"], "fecha": f"{date.today()}",
                       "huella": actuales[s["patron"]], "archivos": {a: huella(r.read_bytes()) for a, r in rutas.items()}})
    sellos, danado = leer(ruta)
    if danado:
        os.replace(ruta, ruta.with_name("sellos-danado.json"))
    todos = {(s["entrada"], s["patron"]): s for s in sellos + listos}
    ruta.parent.mkdir(exist_ok=True)
    parcial = ruta.with_name("sellos.json.parcial")
    parcial.write_text(json.dumps(sorted(todos.values(), key=lambda s: (s["entrada"], s["patron"])), ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(parcial, ruta)
    print(f"{len(listos)} cruces sellados en {ruta}")


def main():
    sys.stdout.reconfigure(errors="replace")
    a = sys.argv[1:]
    if not (len(a) == 2 and a[0] == "ver" or len(a) == 3 and a[0] == "poner"):
        sys.exit(__doc__)
    proyecto = Path(a[1]).resolve()
    if not proyecto.is_dir():
        sys.exit(f"No existe la carpeta: {proyecto}")
    ruta = proyecto / "informes-simios" / "sellos.json"
    ver(proyecto, ruta) if a[0] == "ver" else poner(proyecto, ruta, Path(a[2]))


if __name__ == "__main__":
    main()
