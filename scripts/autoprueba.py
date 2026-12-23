"""Ataca los scripts de la propia habilidad. Debe pasar entera antes de aceptar un cambio."""
import json, subprocess, sys, tempfile, time
from pathlib import Path

S = Path(__file__).resolve().parent
TEMPORAL = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
T = Path(TEMPORAL.name)
sys.stdout.reconfigure(errors="replace")
PY = sys.executable
res = []


def corre(script, *args, limite=25):
    t = time.perf_counter()
    try:
        r = subprocess.run([PY, str(S / script), *map(str, args)], cwd=T, capture_output=True,
                           text=True, errors="replace", timeout=limite)
        return r.returncode, r.stdout + r.stderr, time.perf_counter() - t
    except subprocess.TimeoutExpired:
        return None, "COLGADO", time.perf_counter() - t


def caso(nombre, ok, detalle=""):
    res.append(ok)
    print(("ok    " if ok else "FALLA ") + nombre + ("" if ok else f"  -> {detalle.strip()[-160:]}"))


def limpio(salida):
    return "Traceback" not in salida


# jaula: secretos y datos que no deben entrar
p = T / "proy"
prohibidos = [".env", ".npmrc", ".pypirc", ".netrc", "secrets/claves.txt", "credentials/a.txt",
              "clave.kdbx", "token.pickle", "appsettings.Production.json", "volcado.sql",
              "datos.accdb", "datos.mdb", "correo.eml", "app.log", "datos.parquet", "DATOS.CSV"]
for n in prohibidos + ["src/app.py"]:
    (p / n).parent.mkdir(parents=True, exist_ok=True)
    (p / n).write_text("x")
c, o, _ = corre("jaula.py", p, T / "jaula")
for n in prohibidos:
    caso(f"jaula deja fuera {n}", not (T / "jaula" / n).exists(), "se copió")
caso("jaula copia el código", (T / "jaula/src/app.py").exists(), o)
(T / "archivo").write_text("x")
for nombre, args in [("destino es un archivo", (p, T / "archivo")),
                     ("origen no existe", (T / "nada", T / "j2")),
                     ("destino dentro del origen", (p, p / "j"))]:
    c, o, _ = corre("jaula.py", *args)
    caso(f"jaula: {nombre}", c != 0 and limpio(o), o)

# venenos: no pisar archivos ajenos
v = T / "ajena"
v.mkdir()
(v / "roto.json").write_text("IMPORTANTE")
c, o, _ = corre("venenos.py", v)
caso("venenos no sobrescribe archivos", (v / "roto.json").read_text() == "IMPORTANTE", "sobrescrito")
c, o, _ = corre("venenos.py", T / "archivo")
caso("venenos: destino es un archivo", c != 0 and limpio(o), o)
c, o, _ = corre("venenos.py", T / "v_ok")
caso("venenos genera en carpeta nueva", c == 0, o)

# martillo
c, o, _ = corre("martillo.py", "-n", 1, "--", "no-existe-este-programa")
caso("martillo: programa inexistente", c == 2 and limpio(o), o)
c, o, _ = corre("martillo.py", "-n", 1, "-o", T / "sub/dir/m.json", "--", PY, "-c", "pass")
caso("martillo: registro en carpeta nueva", c == 0 and limpio(o), o)
c, o, _ = corre("martillo.py", "-n", 1, "-t", 0, "--", PY, "-c", "pass")
caso("martillo: rechaza -t 0", c == 2, o)
hijo = "import subprocess,sys;subprocess.run([sys.executable,'-c','import time;time.sleep(12)'])"
c, o, d = corre("martillo.py", "-n", 1, "-t", 2, "--", PY, "-c", hijo)
caso("martillo corta cuelgue con proceso hijo", d < 8, f"tardó {d:.1f}s con límite de 2s")
c, o, _ = corre("martillo.py", "-n", 1, "-t", 5, "-o", "e.json", "--", PY, "-c", "input()")
j = json.loads((T / "e.json").read_text(encoding="utf-8"))
caso("martillo: comando que pide teclado no espera", "más de" not in j["detalle"][0]["error"] if j["detalle"] else False, str(j))
c, o, _ = corre("martillo.py", "-n", 300, "-t", 10, "-o", "g.json", "--", PY, "-S", "-c", "raise SystemExit(1)", limite=200)
j = json.loads((T / "g.json").read_text(encoding="utf-8"))
caso("martillo: registro acotado", len(j["detalle"]) <= 100 and j["fallas"] == 300, f"{len(j['detalle'])} detalles")

c, o, _ = corre("jaula.py", p, T / "jaula_datos", "--con-datos")
caso("jaula --con-datos sigue sin copiar secretos", not (T / "jaula_datos/.npmrc").exists() and (T / "jaula_datos/volcado.sql").exists(), o)

print(f"\n{len(res)} casos, {res.count(False)} fallas")
sys.exit(1 if False in res else 0)
