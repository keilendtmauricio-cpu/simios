"""Pone el resultado de un ataque en las 9 áreas de calidad y prepara el trabajo del Juez.

  evaluar.py areas      <evaluacion.json>            tabla por área, veredicto y fallo del Juez, en Markdown
  evaluar.py expediente <evaluacion.json> [--corto]  qué debe repetir el Juez. El atacante no lo elige

evaluacion.json lo escribe el Jefe junto al informe:
{"cruces": [{"entrada": "config.json", "patron": 5, "resultado": "resistió", "casos": 300, "repetir": "ataque.py json"},
            {"entrada": "todo", "patron": 27, "resultado": "no aplica", "motivo": "no hay usuarios"}],
 "fallas": [{"id": 1, "titulo": "...", "gravedad": "alta", "patron": 2, "estado": "abierta", "repetir": "ataque.py cortes"}],
 "juez":   {"quien": "otro agente", "revisiones": [{"que": "falla 1", "resultado": "confirmada", "nota": ""}]}}
Resultado de un cruce: resistió, falló, sellado, pendiente o no aplica. Una falla sin patrón lleva "area" en su lugar.
El Juez responde: confirmada, no se repite u otra gravedad, con "propone" (fallas); resiste o falla (cruces); no se pudo (ambos).
Si el Jefe acepta lo que el Juez objetó y lo cambia aquí, la objeción queda resuelta sin otra vuelta.
"""
import hashlib
import json
import math
import sys
from pathlib import Path

from memoria import AREAS, fronteras

RESULTADOS = {"resistió", "falló", "sellado", "pendiente", "no aplica"}
GRAVEDADES = ["crítica", "alta", "media", "baja"]
DEL_JUEZ = {"falla": {"confirmada", "no se repite", "otra gravedad", "no se pudo"}, "cruce": {"resiste", "falla", "no se pudo"}}
QUIEN = {"otro agente", "el mismo"}
MINIMO = 10  # Con menos casos en total, «resistió» no alcanza para dar por mirado un patrón.


def por_area() -> dict[str, set[int]]:
    """Qué patrones responden por cada área. El 8 es un barrido de todos: no pertenece a ninguna."""
    areas = {a: set() for a in AREAS}
    for f in fronteras():
        if f[4] in areas:
            areas[f[4]].add(int(f[0]))
    return areas


def leer(ruta: Path) -> dict:
    """La evaluación, o una explicación de qué está mal. Con un dato dudoso no hay veredicto."""
    try:
        e = json.loads(ruta.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        sys.exit(f"No puedo leer la evaluación: {ruta}")
    areas = por_area()
    patrones = {int(f[0]) for f in fronteras()}
    malos = []
    texto = lambda v: isinstance(v, str) and bool(v.strip())
    lista = lambda d, k: d.get(k) if isinstance(d.get(k), list) else None
    e = e if isinstance(e, dict) else {}
    if not lista(e, "cruces") or lista(e, "fallas") is None:
        sys.exit("Faltan «cruces» (con al menos uno) o «fallas»")
    for i, c in enumerate(e["cruces"], 1):
        c = c if isinstance(c, dict) else {}
        r = c.get("resultado")
        if not texto(c.get("entrada")) or type(c.get("patron")) is not int or c["patron"] not in patrones or r not in list(RESULTADOS):
            malos.append(f"cruce {i}: falta la entrada, el patrón o un resultado válido")
        elif r == "no aplica" and not texto(c.get("motivo")):
            malos.append(f"cruce {i}: «no aplica» necesita un motivo")
        elif r in ("resistió", "falló", "sellado") and not (type(c.get("casos")) is int and c["casos"] > 0):
            malos.append(f"cruce {i}: «{r}» necesita cuántos casos se corrieron")
    ids = []
    for i, f in enumerate(e["fallas"], 1):
        f = f if isinstance(f, dict) else {}
        con_patron = type(f.get("patron")) is int and f["patron"] in patrones and (f["patron"] != 8 or f.get("area") in list(areas))
        if not texto(f.get("titulo")) or f.get("gravedad") not in GRAVEDADES or not (con_patron or f.get("patron") is None and f.get("area") in list(areas)):
            malos.append(f"falla {i}: falta el título, la gravedad, o un patrón (o su área si no calza con ninguno)")
        if f.get("estado", "abierta") not in ("abierta", "arreglada"):
            malos.append(f"falla {i}: el estado es «abierta» o «arreglada»")
        ids.append(f.get("id"))
    if any(type(x) is not int for x in ids) or len(set(map(str, ids))) != len(ids):
        malos.append("cada falla lleva un número propio en «id»")
    j = e.get("juez")
    if j is not None:
        rev = lista(j, "revisiones") if isinstance(j, dict) else None
        if rev is None or j.get("quien") not in list(QUIEN):
            malos.append("«juez» necesita «quien» (otro agente o el mismo) y sus «revisiones»")
        else:
            for i, r in enumerate(rev, 1):
                tipo = "falla" if isinstance(r, dict) and str(r.get("que")).startswith("falla ") else "cruce"
                if not isinstance(r, dict) or not texto(r.get("que")) or r.get("resultado") not in list(DEL_JUEZ[tipo]):
                    malos.append(f"revisión {i}: falta «que» o un resultado válido")
                elif r["resultado"] == "otra gravedad" and r.get("propone") not in GRAVEDADES:
                    malos.append(f"revisión {i}: «otra gravedad» necesita cuál «propone»")
    if malos:
        sys.exit("La evaluación no se puede usar:\n  " + "\n  ".join(malos[:12]))
    return e


def area_de(f: dict) -> str:
    return f["area"] if f.get("area") in AREAS else next(a for a, p in por_area().items() if f["patron"] in p)


def estados(e: dict) -> list[dict]:
    """Un área cumple solo si todos sus patrones se atacaron o se justificó por qué no aplican."""
    filas = []
    for area, suyos in por_area().items():
        abiertas = [f for f in e["fallas"] if f.get("estado", "abierta") == "abierta" and area_de(f) == area]
        cruces = [c for c in e["cruces"] if c["patron"] in suyos]
        pendientes = {c["patron"] for c in cruces if c["resultado"] == "pendiente"}
        atacados = {c["patron"] for c in cruces if c["resultado"] in ("resistió", "falló", "sellado")}
        con_falla = {f["patron"] for f in e["fallas"] if f.get("patron") in suyos} | {c["patron"] for c in cruces if c["resultado"] == "falló"}
        pocos = {p for p in atacados - con_falla if sum(c.get("casos", 0) for c in cruces if c["patron"] == p) < MINIMO}
        atacados = atacados - pocos | con_falla
        ajenos = {c["patron"] for c in cruces if c["resultado"] == "no aplica"} - atacados - pendientes
        faltan = suyos - ajenos - (atacados - pendientes)
        peor = min((GRAVEDADES.index(f["gravedad"]) for f in abiertas), default=9)
        estado = ("No cumple" if peor <= 1 else "Con reparos" if peor <= 3 else "No aplica" if ajenos == suyos
                  else "No evaluado" if not atacados else "Parcial" if faltan else "Cumple")
        filas.append({"area": area, "estado": estado, "abiertas": abiertas, "mirados": len(atacados - pendientes),
                      "aplican": len(suyos - ajenos), "faltan": sorted(faltan), "pocos": sorted(pocos)})
    return filas


def nombre(c: dict) -> str:
    return f"{c['entrada'].strip()} x {c['patron']}"


def corregida(e: dict, r: dict) -> bool:
    """¿El Jefe ya hizo en la evaluación lo que el Juez pidió?"""
    que = r["que"].strip()
    if que.startswith("falla "):
        f = next((f for f in e["fallas"] if f"falla {f['id']}" == que), None)
        return f is None if r["resultado"] == "no se repite" else bool(f) and f["gravedad"] == r.get("propone")
    suyos = [c["resultado"] for c in e["cruces"] if nombre(c) == que]
    return "falló" in suyos and "resistió" not in suyos


def expediente(e: dict, corto: bool) -> list[dict]:
    """Las fallas graves y una muestra de lo que «resistió». La muestra sale de una huella, no de quien atacó."""
    graves = sorted((f for f in e["fallas"] if f["gravedad"] in GRAVEDADES[:2]), key=lambda f: (GRAVEDADES.index(f["gravedad"]), f["id"]))
    objetados = {r["que"].strip() for r in (e.get("juez") or {}).get("revisiones", []) if r["resultado"] == "falla"}
    unicos = {k: c for c in e["cruces"] if (k := nombre(c)) and (c["resultado"] == "resistió" or k in objetados)}
    orden = sorted(unicos, key=lambda k: hashlib.sha256(k.encode("utf-8", "replace")).hexdigest())
    n = 1 if corto else min(6, max(3, math.ceil(len(orden) / 5)))
    return ([{"que": f"falla {f['id']}", "dice": f"[{f['gravedad']}] {f['titulo']}", "repetir": f.get("repetir", "")} for f in (graves[:2] if corto else graves)]
            + [{"que": k, "dice": f"resistió {unicos[k]['casos']} casos", "repetir": unicos[k].get("repetir", "")} for k in orden[:n]])


def fallo(e: dict) -> tuple[str, str]:
    j = e.get("juez")
    if not j or not j["revisiones"]:
        return "SIN REVISAR", "nadie ha repetido el trabajo de los simios"
    solo = j["quien"] == "el mismo"
    ultima = {r["que"].strip(): r for r in j["revisiones"]}  # Si volvió a mirar algo, vale lo último.
    ultimo = {q: r["resultado"] for q, r in ultima.items()}
    pedido = [x["que"] for x in expediente(e, solo)]
    faltan = [q for q in pedido if q not in ultimo]
    objeto = [q for q, r in ultimo.items() if r in ("no se repite", "otra gravedad", "falla")]
    if malas := [q for q in objeto if not corregida(e, ultima[q])]:
        return "DEVUELTO", "no coincide en: " + ", ".join(malas)
    if faltan:
        return "INCOMPLETO", "falta revisar: " + ", ".join(faltan)
    sin = [q for q, r in ultimo.items() if r == "no se pudo"]
    hechas = len(ultimo) - len(sin)
    if not hechas:
        return "INCOMPLETO", "no pudo repetir nada"
    detalle = f"repitió {hechas} de {len(ultimo)}" + (f"; no pudo con {', '.join(sin)}" if sin else "")
    if objeto:
        detalle += f"; lo devolvió y se corrigió: {', '.join(objeto)}"
    return "APROBADO" + (" TRAS CORREGIR" if objeto else "") + (", REVISIÓN CORTA" if solo else ""), detalle + ("; no es una revisión independiente" if solo else "")


def veredicto(e: dict, filas: list[dict], juez: str) -> str:
    peores = {f["gravedad"] for x in filas for f in x["abiertas"]}
    sin_mirar = [x["area"] for x in filas if x["estado"] in ("No evaluado", "Parcial") or x["abiertas"] and x["faltan"]]
    if juez == "DEVUELTO":
        return "SIN VEREDICTO: el Juez devolvió el informe"
    v = ("NO SE PUEDE ENTREGAR: hay fallas críticas" if "crítica" in peores else "NO CONVIENE ENTREGAR: hay fallas altas" if "alta" in peores
         else "SE PUEDE ENTREGAR CON REPAROS" if peores else "SE PUEDE ENTREGAR EN LO EVALUADO" if sin_mirar else "SE PUEDE ENTREGAR")
    if sin_mirar and "ENTREGAR:" not in v:
        v += f". Falta mirar: {', '.join(sin_mirar)}"
    return v + ("" if juez.startswith("APROBADO") else ". Provisional: falta el Juez")


def areas(e: dict):
    filas = estados(e)
    juez, detalle = fallo(e)
    print(f"**{veredicto(e, filas, juez)}**\n\n| Área | Resultado | Fallas abiertas | Patrones mirados |\n|---|---|---|---|")
    for x in filas:
        cuenta = [sum(f["gravedad"] == g for f in x["abiertas"]) for g in GRAVEDADES]
        fallas = ", ".join(f"{n} {g}{'s' if n > 1 else ''}" for n, g in zip(cuenta, GRAVEDADES) if n) or "—"
        falta = f" (falta {', '.join(str(p) + (', con muy pocos casos' if p in x['pocos'] else '') for p in x['faltan'])})" if x["faltan"] else ""
        print(f"| {x['area']} | {x['estado']} | {fallas} | {x['mirados']} de {x['aplican']}{falta} |")
    print(f"\nJuez: {juez}, {detalle}.\nEvaluado según las áreas de ISO/IEC 25010:2023. No es una certificación.")


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    a = sys.argv[1:]
    corto = "--corto" in a
    a = [x for x in a if x != "--corto"]
    if len(a) != 2 or a[0] not in ("areas", "expediente") or corto and a[0] == "areas":
        sys.exit(__doc__)
    e = leer(Path(a[1]))
    if a[0] == "areas":
        areas(e)
    else:
        for x in expediente(e, corto):
            print(f"{x['que']}: {x['dice']}\n    repetir: {x['repetir'] or 'sin comando: seguir los pasos del informe'}")


if __name__ == "__main__":
    main()
