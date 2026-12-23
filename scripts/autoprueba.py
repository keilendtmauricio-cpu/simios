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

# jaula: carpetas de datos y lo que git ignora
g = T / "congit"
for n in ("datos/estado.json", "respaldos/r.json", "local/equipo.json", "suelto.json", "src/ñandú.py", "src/privado.py"):
    (g / n).parent.mkdir(parents=True, exist_ok=True)
    (g / n).write_text("x")
(g / ".gitignore").write_text("/local/\n/suelto.json\n/src/privado.py\n")
subprocess.run(["git", "init", "-q", str(g)])
corre("jaula.py", g, T / "jaula_git")
quedo = {r.relative_to(T / "jaula_git").as_posix() for r in (T / "jaula_git").rglob("*") if r.is_file()}
caso("jaula deja fuera datos e ignorados por git", quedo == {".gitignore", "src/ñandú.py"}, str(quedo))

# deformar
(T / "m.json").write_text(json.dumps({"lista": [{"id": "a"}], "n": 1}), encoding="utf-8")
c, o, _ = corre("deformar.py", T / "m.json", T / "def")
indice = json.loads((T / "def/_indice.json").read_text(encoding="utf-8")) if c == 0 else {}
caso("deformar llega a los valores de adentro", {"lista/0/id quitado", "lista = 3", "vacío"} <= set(indice.values()), o)
corre("deformar.py", T / "m.json", T / "def2")
caso("deformar da siempre lo mismo", all((T / "def" / x).read_bytes() == (T / "def2" / x).read_bytes() for x in indice), "cambió")
c, o, _ = corre("deformar.py", T / "m.json", v)
caso("deformar no pisa archivos", c != 0 and limpio(o), o)
(T / "malo.json").write_text("{")
(T / "cero.bin").write_bytes(b"")
c, o, _ = corre("deformar.py", T / "malo.json", T / "def3")
caso("deformar: muestra inválida", c != 0 and limpio(o) and not (T / "def3").exists(), o)
c, o, _ = corre("deformar.py", T / "cero.bin", T / "def4")
caso("deformar: muestra vacía", c == 0 and limpio(o), o)

c, o, _ = corre("jaula.py", p, T / "jaula_datos", "--con-datos")
caso("jaula --con-datos sigue sin copiar secretos", not (T / "jaula_datos/.npmrc").exists() and (T / "jaula_datos/volcado.sql").exists(), o)

print(f"\n{len(res)} casos, {res.count(False)} fallas")
sys.exit(1 if False in res else 0)
