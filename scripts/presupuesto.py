"""Cuánto pueden gastar los simios: avisa antes, controla durante y recuerda lo que costó.

  presupuesto.py aviso    <proyecto> <nivel> --cinco 35 --semana 20 [--tope 10] [--contexto 40] [--reinicio "1h 30m"]
  presupuesto.py empezar  <estado.json> <nivel> --cinco 35 --semana 20 --tope 10
  presupuesto.py control  <estado.json> --cinco 38 --semana 20      -> SEGUIR, CERRAR o PARAR
  presupuesto.py terminar <estado.json> <proyecto> --cinco 41 --semana 21 [--modelo "Claude Opus 5.6" --casos 900 --fallas 4]
  presupuesto.py arreglado <proyecto> --arregladas 4 --antes 120 --despues 0 [--minutos 12]  -> filas para estadisticas.md

Los números son los porcentajes usados del plan, tal como los muestra la app. El tope son puntos del límite de 5 horas:
con 35 % usado y tope 10, el ataque llega a lo más a 45 %. Lo que costó queda en <proyecto>/informes-simios/consumo.json.
"""
import argparse
import json
import sys
import time
from datetime import date
from pathlib import Path

from comun import escribir, reemplazar

NIVELES = {"controlado": 10, "chimpance": 15, "gorila": 30, "kingkong": 50}  # Tope que se propone si nadie fija uno.
FRENO = 90    # Con cualquiera de los dos límites aquí se para: el resto es para el trabajo de la persona.
RESERVA = 80  # A este porcentaje del tope se deja de atacar: lo que queda es para confirmar e informar.
MINIMO = 3    # Con menos puntos no se alcanza a atacar e informar.


def porcentaje(texto: str) -> int:
    n = int(texto.strip().rstrip("%").strip())
    if not 0 <= n <= 100:
        raise ValueError
    return n


def cantidad(texto: str) -> int:
    n = int(texto)
    if n < 0:
        raise ValueError
    return n


def numero(v) -> bool:
    return type(v) is int and 0 <= v <= 100


def leer_consumo(ruta: Path) -> tuple[list, bool]:
    """Los ataques anteriores que se entienden, y si había algo dañado."""
    try:
        todos = json.loads(ruta.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return [], False
    except (OSError, ValueError):
        return [], True
    if not isinstance(todos, list):
        return [], True
    sanos = [x for x in todos if isinstance(x, dict) and x.get("nivel") in list(NIVELES) and type(x.get("gastado")) is int and x["gastado"] >= 0]
    return sanos, len(sanos) != len(todos)


def consumo_de(proyecto: Path) -> Path:
    if not proyecto.is_dir():
        sys.exit(f"No existe la carpeta: {proyecto}")
    return proyecto / "informes-simios" / "consumo.json"


def aviso(a):
    ataques = [x for x in leer_consumo(consumo_de(a.proyecto))[0] if x["nivel"] == a.nivel][-5:]
    previos = [x["gastado"] for x in ataques]
    pedido = NIVELES[a.nivel] if a.tope is None else a.tope
    tope = min(pedido, FRENO - a.cinco)
    print(f"Simio: {a.nivel}")
    print(f"Tu plan ahora: {a.cinco}% usado del límite de 5 horas" + (f" (se renueva en {a.reinicio})" if a.reinicio else "") + f", {a.semana}% del semanal")
    print("Costo esperado: " + (f"entre {min(previos)} y {max(previos)} puntos, según {len(previos)} ataque(s) de este nivel aquí"
                                if previos else "sin datos todavía; este ataque será el primero en medirse"))
    if ataques and type(ataques[-1].get("minutos")) is int:
        modelo = ataques[-1].get("modelo")
        print(f"Tiempo esperado: el último tardó {ataques[-1]['minutos']} min" + (f" con {modelo}" if modelo and isinstance(modelo, str) else ""))
    if a.semana >= FRENO or tope < MINIMO:
        print("NO ALCANZA: queda muy poco para atacar e informar. Conviene esperar a que se renueve el límite")
        return
    print(f"Tope {'pedido' if a.tope is not None else 'propuesto'}: {tope} puntos, o sea hasta {a.cinco + tope}% del límite de 5 horas"
          + (f" (bajado de {pedido} para no pasar de {FRENO}%)" if tope < pedido else ""))
    if a.contexto is not None and a.contexto >= 70:
        print(f"Esta conversación va en {a.contexto}% de su capacidad: conviene lanzar el ataque en una sesión nueva")
    print("Se mide entre pasos: puede pasarse un poco. También cuenta lo que gastes en otras sesiones mientras tanto")


def empezar(a):
    tope = min(a.tope, FRENO - a.cinco)
    if a.semana >= FRENO or tope < MINIMO:
        sys.exit("NO ALCANZA: no se empezó")
    escribir(a.estado, {"nivel": a.nivel, "tope": tope, "ultimo": a.cinco, "gastado": 0, "desde": int(time.time())})
    print(f"SEGUIR: 0 de {tope} puntos")


def medir(a) -> dict | None:
    """Suma lo gastado desde la última medición. Si el límite se renovó a mitad de camino, cuenta desde cero."""
    try:
        e = json.loads(a.estado.read_text(encoding="utf-8"))
        assert e["nivel"] in list(NIVELES) and numero(e["ultimo"]) and type(e["gastado"]) is int and e["gastado"] >= 0
        assert numero(e["tope"]) and e["tope"] > 0 and type(e["desde"]) is int and e["desde"] > 0
    except (OSError, ValueError, KeyError, TypeError, AssertionError):
        return None
    e["gastado"] += a.cinco - e["ultimo"] if a.cinco >= e["ultimo"] else a.cinco
    e["ultimo"] = a.cinco
    escribir(a.estado, e)
    return e


def control(a):
    e = medir(a)
    if e is None:
        print("PARAR: no se puede leer cuánto se ha gastado. Escribe el informe con lo que hay")
        return
    van = f"{e['gastado']} de {e['tope']} puntos"
    if e["gastado"] >= e["tope"] or a.cinco >= FRENO or a.semana >= FRENO:
        print(f"PARAR: {van}. Escribe el informe con lo que hay; lo demás queda pendiente")
    elif e["gastado"] * 100 >= e["tope"] * RESERVA:
        print(f"CERRAR: {van}. No empieces ataques nuevos; confirma lo hallado e informa")
    else:
        print(f"SEGUIR: {van}")


def terminar(a):
    ruta = consumo_de(a.proyecto)
    e = medir(a)
    if e is None:
        sys.exit("No se puede leer cuánto se gastó: no se anota nada")
    previos, danado = leer_consumo(ruta)
    if danado:
        reemplazar(ruta, ruta.with_name("consumo-danado.json"))
    minutos = max(0, round((time.time() - e["desde"]) / 60))
    detalle = {k: v for k, v in (("modelo", a.modelo.strip()), ("casos", a.casos), ("fallas", a.fallas)) if v not in (None, "")}
    escribir(ruta, previos + [{"fecha": f"{date.today()}", "nivel": e["nivel"], "tope": e["tope"], "gastado": e["gastado"],
                               "minutos": minutos, **detalle}])
    a.estado.unlink()
    print(f"Gastó {e['gastado']} de {e['tope']} puntos en {minutos} min")


def arreglado(a):
    """Qué pasó al repetir el mismo ataque después de arreglar. Se agrega al último ataque; lo que no se da, no se cambia."""
    ruta = consumo_de(a.proyecto)
    ataques, danado = leer_consumo(ruta)
    if not ataques:
        sys.exit("No hay un ataque anotado en este proyecto: no se anota nada")
    x = ataques[-1]
    x.update({k: v for k, v in (("modelo", a.modelo.strip()), ("casos", a.casos), ("fallas", a.fallas)) if v not in (None, "")})
    antes = x.get("arreglo") if isinstance(x.get("arreglo"), dict) else {}
    x["arreglo"] = antes | {k: v for k in ("arregladas", "antes", "despues", "minutos") if (v := getattr(a, k)) is not None}
    if danado:
        reemplazar(ruta, ruta.with_name("consumo-danado.json"))
    escribir(ruta, ataques)
    ver = lambda d, k, unidad="": f"{d[k]}{unidad}" if k in d else "sin medir"
    r = x["arreglo"]
    print("Filas para references/estadisticas.md. Completa los «…» sin nombrar el proyecto:")
    print(f"| {ver(x, 'fecha')} | {x['nivel']} | … | … | {ver(x, 'modelo')} | {ver(x, 'minutos', ' min')} | {ver(x, 'casos')} | {ver(x, 'fallas')} | {x['gastado']} puntos |")
    print(f"| {ver(x, 'fecha')} | … | {ver(r, 'arregladas')} de {ver(x, 'fallas')} | {ver(r, 'antes')} | {ver(r, 'despues')} | {ver(r, 'minutos', ' min')} |")


def main():
    sys.stdout.reconfigure(errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ordenes = p.add_subparsers(dest="orden", required=True)
    for nombre, posiciones in (("aviso", ("proyecto", "nivel")), ("empezar", ("estado", "nivel")), ("control", ("estado",)), ("terminar", ("estado", "proyecto"))):
        o = ordenes.add_parser(nombre)
        for x in posiciones:
            o.add_argument(x, **({"choices": list(NIVELES)} if x == "nivel" else {"type": Path}))
        o.add_argument("--cinco", type=porcentaje, required=True)
        o.add_argument("--semana", type=porcentaje, required=True)
        if nombre in ("aviso", "empezar"):
            o.add_argument("--tope", type=porcentaje, required=nombre == "empezar")
        if nombre == "terminar":
            o.add_argument("--modelo", default="")
            o.add_argument("--casos", type=cantidad)
            o.add_argument("--fallas", type=cantidad)
        if nombre == "aviso":
            o.add_argument("--contexto", type=porcentaje)
            o.add_argument("--reinicio", default="")
    o = ordenes.add_parser("arreglado")
    o.add_argument("proyecto", type=Path)
    o.add_argument("--modelo", default="")
    for x in ("casos", "fallas", "arregladas", "antes", "despues", "minutos"):
        o.add_argument(f"--{x}", type=cantidad)
    a = p.parse_args()
    {"arreglado": arreglado, "aviso": aviso, "empezar": empezar, "control": control, "terminar": terminar}[a.orden](a)


if __name__ == "__main__":
    main()
