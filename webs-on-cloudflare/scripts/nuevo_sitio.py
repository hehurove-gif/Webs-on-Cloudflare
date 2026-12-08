#!/usr/bin/env python3
"""Copia la plantilla a una carpeta nueva y rellena nombre, dominio y descripción."""
import argparse
import datetime
import html
import re
import sys
from pathlib import Path

PLANTILLA = Path(__file__).resolve().parent.parent / "assets" / "plantilla"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("destino", type=Path)
    p.add_argument("--nombre", required=True)
    p.add_argument("--dominio", required=True, help="ejemplo.com, sin https://")
    p.add_argument("--descripcion", required=True)
    a = p.parse_args()

    if not re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+", a.dominio):
        sys.exit("Dominio no válido: usa solo el dominio, por ejemplo ejemplo.com")
    archivos = [f for f in PLANTILLA.rglob("*") if f.is_file()]
    salidas = {f: a.destino / (".gitignore" if f.name == "gitignore" else f.relative_to(PLANTILLA)) for f in archivos}
    ocupados = [str(s) for s in salidas.values() if s.exists()]
    if ocupados:
        sys.exit("No se sobrescribe nada. Ya existen: " + ", ".join(ocupados))

    valores = {
        "NOMBRE": html.escape(a.nombre),
        "DESCRIPCION": html.escape(a.descripcion),
        "DOMINIO": a.dominio,
        "DOMINIO_REGEX": a.dominio.replace(".", r"\."),
        "SLUG": re.sub(r"[^a-z0-9]+", "-", a.dominio.rsplit(".", 1)[0]).strip("-"),
        # 30 días atrás: un wrangler instalado hace semanas no arranca con una fecha posterior a su versión.
        "FECHA": (datetime.date.today() - datetime.timedelta(days=30)).isoformat(),
    }
    for origen, salida in salidas.items():
        texto = origen.read_text(encoding="utf-8")
        texto = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: valores[m.group(1)], texto)
        salida.parent.mkdir(parents=True, exist_ok=True)
        salida.write_text(texto, encoding="utf-8")
    print(f"Sitio creado en {a.destino}")


if __name__ == "__main__":
    main()
