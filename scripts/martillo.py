"""Ejecuta un comando muchas veces y registra caídas, cuelgues y tiempos.

Ejemplo: python martillo.py -n 500 -t 10 -- python atacar.py {i}
{i} se reemplaza por el número de la vuelta (sirve como semilla).
"""
import argparse
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

MAX_DETALLE = 100


def matar_arbol(proc):
    """Mata el proceso y sus hijos; solo lo que este script inició."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
    else:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    proc.wait()


def correr(args, limite, carpeta=None):
    """Devuelve (código, salida). Código None significa cuelgue."""
    with tempfile.TemporaryFile() as salida:
        proc = subprocess.Popen(args, cwd=carpeta, stdin=subprocess.DEVNULL, stdout=salida,
                                stderr=subprocess.STDOUT, start_new_session=os.name != "nt")
        try:
            codigo = proc.wait(timeout=limite)
        except subprocess.TimeoutExpired:
            matar_arbol(proc)
            codigo = None
        except KeyboardInterrupt:
            matar_arbol(proc)
            raise
        salida.seek(max(0, salida.seek(0, 2) - 2000))
        return codigo, salida.read().decode("utf-8", errors="replace")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("-n", type=int, default=100, help="vueltas")
    p.add_argument("-t", type=float, default=30, help="segundos antes de declarar cuelgue")
    p.add_argument("-o", default="martillo.json", help="registro de fallas")
    p.add_argument("comando", nargs=argparse.REMAINDER)
    a = p.parse_args()
    comando = a.comando[1:] if a.comando[:1] == ["--"] else a.comando
    if not comando or a.n < 1 or a.t <= 0:
        p.error("falta el comando, o -n es menor que 1, o -t no es mayor que 0")
    registro = Path(a.o)
    registro.parent.mkdir(parents=True, exist_ok=True)

    fallas, total, tiempos = [], 0, []
    for i in range(a.n):
        args = [x.replace("{i}", str(i)) for x in comando]
        inicio = time.perf_counter()
        try:
            codigo, texto = correr(args, a.t)
        except OSError as e:
            p.error(f"no se pudo ejecutar {args[0]}: {e.strerror}")
        tiempos.append(time.perf_counter() - inicio)
        if codigo != 0:
            total += 1
            if len(fallas) < MAX_DETALLE:
                fallas.append({"vuelta": i, "tipo": "cuelgue" if codigo is None else "caida",
                               "codigo": codigo, "error": texto or f"más de {a.t}s"})

    resumen = {"comando": comando, "vueltas": a.n, "fallas": total,
               "tiempo_medio": round(sum(tiempos) / len(tiempos), 3),
               "tiempo_maximo": round(max(tiempos), 3), "detalle": fallas}
    registro.write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{a.n} vueltas, {total} fallas, máximo {resumen['tiempo_maximo']}s -> {a.o}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
