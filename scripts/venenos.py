"""Genera textos y archivos venenosos para probar entradas."""
import json
import sys
from pathlib import Path

TEXTOS = {
    "vacio": "", "espacios": "     ", "enorme": "A" * 100_000,
    "tildes": "Ñandú Águila ü ç", "emojis": "🐒💥" * 50, "rtl": "\u202eabc",
    "salto_word": "a\x0bb", "salto_pagina": "a\x0cb", "invisibles": "a\u200bb\ufeffc\u00add\u2028e", "control": "a\x01b\x1fc",
    "mitad_de_emoji": "a\ud83db", "nulo": "a\x00b", "saltos": "a\r\nb\tc", "comillas": "\"'`\\",
    "html": "<script>alert(1)</script>", "sql": "' OR '1'='1",
    "formula": "=1+1", "formula_arroba": "@SUM(1,1)", "html_imagen": "<img src=x onerror=alert(1)>", "ruta": "..\\..\\x", "reservado": "CON",
    "negativo": "-1", "cero": "0", "gigante": "9" * 40, "coma": "1,5",
    "nan": "NaN", "infinito": "Infinity", "fecha_falsa": "31-02-2026",
    "no_bisiesto": "29-02-2027", "fecha_antigua": "01-01-1900",
}

ARCHIVOS = {
    "vacio.csv": b"",
    "solo_encabezado.csv": b"fecha,nombre,valor\n",
    "columnas_disparejas.csv": b"fecha,nombre,valor\n1,2\n1,2,3,4,5\n",
    "latin1.csv": "nombre\nÑandú\n".encode("latin-1"),
    "binario.txt": bytes(range(256)) * 64,
    "falso.xlsx": b"esto no es un excel",
    "cortado.xlsx": b"PK\x03\x04\x14\x00\x00\x00",
    "roto.json": b'{"a": [1, 2,',
    "falsa.png": b"\x89PNG\r\n\x1a\n",
    "con espacios y ñ (1).csv": b"a\n1\n",
}


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python venenos.py <carpeta>")
    salida = Path(sys.argv[1])
    if salida.exists() and (not salida.is_dir() or any(salida.iterdir())):
        sys.exit(f"Usa una carpeta nueva o vacía, para no pisar archivos: {salida}")
    salida.mkdir(parents=True, exist_ok=True)
    for nombre, contenido in ARCHIVOS.items():
        (salida / nombre).write_bytes(contenido)
    (salida / "venenos.json").write_text(
        json.dumps(TEXTOS, indent=1), encoding="utf-8")
    print(f"{len(ARCHIVOS)} archivos y {len(TEXTOS)} textos en {salida}")


if __name__ == "__main__":
    main()
