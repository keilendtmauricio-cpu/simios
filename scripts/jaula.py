"""Copia un proyecto a una jaula, sin secretos ni datos reales."""
import argparse
import fnmatch
import os
import shutil
import sys
from pathlib import Path

CARPETAS = {".git", "node_modules", ".venv", "venv", "env", "__pycache__", "dist",
            "build", ".aws", ".ssh", "informes-simios", "secrets", ".secrets",
            "credentials"}
SECRETOS = [".env", ".env.*", "*.pem", "*.key", "*.pfx", "*.p12", "*credential*",
            "*secret*", "*token*.json", "id_rsa*", "service-account*.json", ".npmrc", ".pypirc", ".netrc",
            "*.kdbx", "*token*.pickle", "*.keystore", "*.jks", "appsettings.*.json"]
DATOS = ["*.xlsx", "*.xls", "*.xlsm", "*.csv", "*.db", "*.sqlite", "*.sqlite3",
         "*.bak", "*.pdf", "*.docx", "*.zip", "*.sql", "*.accdb", "*.mdb", "*.eml",
         "*.msg", "*.pst", "*.log", "*.parquet"]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("origen", type=Path)
    p.add_argument("destino", type=Path)
    p.add_argument("--con-datos", action="store_true",
                   help="copia también planillas, bases y documentos (solo si son inventados)")
    a = p.parse_args()
    sys.stdout.reconfigure(errors="replace")
    origen, destino = a.origen.resolve(), a.destino.resolve()
    if not origen.is_dir():
        sys.exit(f"No existe la carpeta: {origen}")
    if destino == origen or origen in destino.parents:
        sys.exit("La jaula no puede estar dentro del proyecto.")
    if destino.exists() and (not destino.is_dir() or any(destino.iterdir())):
        sys.exit(f"El destino debe ser una carpeta nueva o vacía: {destino}")

    patrones = SECRETOS + ([] if a.con_datos else DATOS)
    fuera, copiados = [], 0
    for raiz, carpetas, archivos in os.walk(origen):
        raiz = Path(raiz)
        validas = []
        for c in carpetas:
            ruta = raiz / c
            enlace = ruta.is_symlink() or getattr(os.path, "isjunction", lambda _: False)(ruta)
            if c.lower() in CARPETAS or enlace:
                fuera.append(str(ruta.relative_to(origen)) + os.sep)
            else:
                validas.append(c)
        carpetas[:] = validas
        for f in archivos:
            ruta = raiz / f
            if ruta.is_symlink() or any(fnmatch.fnmatch(f.lower(), x) for x in patrones):
                fuera.append(str(ruta.relative_to(origen)))
                continue
            final = destino / ruta.relative_to(origen)
            try:
                final.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ruta, final)
                copiados += 1
            except OSError as e:
                fuera.append(f"{ruta.relative_to(origen)} (no se pudo copiar: {e.strerror})")

    print(f"Jaula lista: {destino} ({copiados} archivos)")
    if fuera:
        print(f"Quedaron fuera ({len(fuera)}):")
        for x in fuera[:60]:
            print("  " + x)


if __name__ == "__main__":
    main()
