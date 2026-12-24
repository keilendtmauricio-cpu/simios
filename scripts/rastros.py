"""Busca claves y datos de personas escritos dentro de los archivos. Nunca muestra lo que encontró, solo dónde.

  rastros.py <carpeta>

Sirve para revisar la jaula antes de atacar y para el patrón 26, sobre el código y sobre lo ya construido.
Reconoce formas conocidas: que no encuentre nada no prueba que no haya nada.
"""
import os
import re
import sys
from pathlib import Path

FUERA = {".git", "node_modules", ".venv", "venv", "__pycache__"}
MAXIMO = 5_000_000
CLAVES = {
    "clave privada": r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY",
    "clave de un servicio": r"\b(?:AKIA[0-9A-Z]{16}|AIza[\w-]{35}|gh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{40,}|xox[abprs]-[\w-]{10,}|sk-[\w-]{20,}|sk_live_\w{16,})",
    "sesión escrita": r"\beyJ[\w-]{10,}\.eyJ[\w-]{10,}\.[\w-]{10,}",
    "usuario y clave en una dirección": r"\b[a-z][a-z0-9+]*://[^\s:/@\"'{}<>$]+:[^\s@/\"'{}<>$]{3,}@",
    "clave en una dirección web": r"https?://[^\s\"']*[?&](?:key|token|api_?key|password|clave)=(?![{$<%\"'+])[\w-]{8,}",
    "clave asignada": r"(?i)\b\w*(?:password|passwd|contrase(?:ñ|n)a|secret|api_?key|access_?token|clave_?api)\w*[\"']?\s*[:=]\s*[\"']([^\"'\s{}<>$%]{8,})[\"']",
}
PERSONAS = {"RUT": r"\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b", "correo": r"\b[\w.+-]+@(?!example\.|ejemplo\.)[\w-]+\.[a-z]{2,}\b"}
DE_MENTIRA = re.compile(r"(?i)^(?:x+|\*+|\.+)$|ejemplo|example|changeme|placeholder|your[_-]|tu[_-]|prueba|dummy|falsa?o?$")


def buscar(carpeta: Path):
    """(archivo, línea, qué es) y los archivos que no se pudieron mirar."""
    hallados, sin_leer = [], []
    for raiz, carpetas, archivos in os.walk(carpeta):
        carpetas[:] = sorted(c for c in carpetas if c.lower() not in FUERA)
        for nombre in sorted(archivos):
            ruta = Path(raiz) / nombre
            relativa = ruta.relative_to(carpeta).as_posix()
            try:
                if ruta.stat().st_size > MAXIMO:
                    sin_leer.append(f"{relativa} (muy grande)")
                    continue
                datos = ruta.read_bytes()
            except OSError:
                sin_leer.append(f"{relativa} (no se pudo abrir)")
                continue
            binario = b"\0" in datos[:4000]
            for n, linea in enumerate(datos.decode("latin-1" if binario else "utf-8", "replace").splitlines(), 1):
                for que, regla in (CLAVES if binario else CLAVES | PERSONAS).items():
                    m = re.search(regla, linea[:20_000])
                    if m and not (m.groups() and DE_MENTIRA.search(m[1])):
                        hallados.append((relativa, n, que))
    return hallados, sin_leer


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit(__doc__)
    hallados, sin_leer = buscar(Path(sys.argv[1]))
    claves = [h for h in hallados if h[2] in CLAVES]
    print(f"Posibles claves: {len(claves)}")
    for archivo, n, que in claves[:60]:
        print(f"  {archivo}:{n}  {que}")
    personas = {}
    for archivo, _, que in hallados:
        if que in PERSONAS:
            personas[(archivo, que)] = personas.get((archivo, que), 0) + 1
    print(f"Posibles datos de personas: {sum(personas.values())}, en {len({a for a, _ in personas})} archivos")
    for (archivo, que), n in list(personas.items())[:30]:
        print(f"  {archivo}  {que} x{n}")
    if sin_leer:
        print(f"Sin mirar: {len(sin_leer)}\n  " + "\n  ".join(sin_leer[:20]))
    print("Míralos uno a uno: puede haber falsas alarmas. No copies el valor al informe.")


if __name__ == "__main__":
    main()
