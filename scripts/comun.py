"""Lo que comparten los scripts que guardan algo."""
import json
import os
import time
from pathlib import Path


def reemplazar(origen: Path, destino: Path):
    """En Windows, el antivirus o el indizador pueden tomar un archivo un instante: se espera hasta un segundo."""
    for intento in range(20):
        try:
            return os.replace(origen, destino)
        except PermissionError:
            if intento == 19:
                raise
            time.sleep(0.05)


def escribir(ruta: Path, datos):
    """Aparte y reemplazando: nunca queda a medias."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    parcial = ruta.with_name(ruta.name + ".parcial")
    parcial.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    reemplazar(parcial, ruta)
