#!/usr/bin/env python3
"""Pruebas de la skill (ver PLAN_DE_PRUEBAS.md). Uso: python3 pruebas/probar.py"""
import datetime
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "webs-on-cloudflare"
fallas = 0


def prueba(nombre, ok):
    global fallas
    print("PASA " if ok else "FALLA", nombre)
    fallas += not ok


def correr(script, *args):
    return subprocess.run([sys.executable, str(SKILL / "scripts" / script), *map(str, args)], capture_output=True, text=True)


md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
frente = md.split("---")[1]
descripcion = re.search(r"^description: (.*)$", frente, re.M).group(1)
prueba("P1 frontmatter válido", "name: webs-on-cloudflare" in frente and len(descripcion) <= 1024 and not set("<>") & set(descripcion))
citadas = set(re.findall(r"`(references/[\w-]+\.md)`", md))
prueba("P2 las guías citadas existen", len(citadas) == 5 and all((SKILL / c).is_file() for c in citadas))

with tempfile.TemporaryDirectory() as tmp:
    sitio = Path(tmp) / "sitio"
    args = (sitio, "--nombre", 'Café "Luna" & Sol', "--dominio", "cafe-luna.mx", "--descripcion", "Café de especialidad")
    prueba("P3 crea el sitio", correr("nuevo_sitio.py", *args).returncode == 0)
    prueba("P4 no sobrescribe", correr("nuevo_sitio.py", *args).returncode != 0)
    textos = "".join(f.read_text(encoding="utf-8") for f in sitio.rglob("*") if f.is_file())
    prueba("P5 sin marcadores y con texto escapado", "{{" not in textos and "&quot;Luna&quot; &amp; Sol" in textos)
    fecha = re.search(r'"compatibility_date": "([\d-]+)"', (sitio / "wrangler.jsonc").read_text()).group(1)
    prueba("P9 fecha de compatibilidad con margen", (datetime.date.today() - datetime.date.fromisoformat(fecha)).days >= 14)
    revisar = lambda: correr("revisar_indexacion.py", sitio / "public", "--dominio", "cafe-luna.mx")
    prueba("P6 la plantilla pasa la revisión", revisar().returncode == 0)
    robots = sitio / "public" / "robots.txt"
    original = robots.read_text()
    robots.write_text("User-agent: *\nDisallow: /\n")
    prueba("P7 detecta robots que bloquea", "bloquea a Googlebot" in revisar().stdout)
    robots.write_text(original)
    index = sitio / "public" / "index.html"
    index.write_text(index.read_text().replace("<head>", '<head><meta name="robots" content="noindex">'))
    prueba("P8 detecta noindex", "tiene noindex" in revisar().stdout)
    index.write_text(index.read_text().replace('content="noindex"', 'content="max-image-preview:none"'))
    prueba("P10 max-image-preview:none no es noindex", revisar().returncode == 0)

sys.exit(1 if fallas else 0)
