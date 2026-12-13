#!/usr/bin/env python3
"""Revisa en una carpeta publicable lo que suele impedir que Google indexe el sitio."""
import argparse
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = self.canonical = self.descripcion = None
        self.robots = ""
        self.titulo = ""
        self.h1 = 0
        self._en_titulo = False

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title" and not self.titulo:
            self._en_titulo = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "link" and a.get("rel", "").lower() == "canonical":
            self.canonical = a.get("href")
        elif tag == "meta":
            nombre = a.get("name", "").lower()
            if nombre == "description":
                self.descripcion = a.get("content")
            elif nombre in ("robots", "googlebot"):
                self.robots += " " + a.get("content", "").lower()

    def handle_endtag(self, tag):
        if tag == "title":
            self._en_titulo = False

    def handle_data(self, data):
        if self._en_titulo:
            self.titulo += data


def revisar(carpeta, dominio):
    fallas = []
    hosts = {dominio, "www." + dominio}

    def propia(url):
        u = urlparse(url or "")
        return u.scheme == "https" and u.netloc in hosts

    def leer(nombre):
        f = carpeta / nombre
        if not f.is_file():
            fallas.append(f"Falta {nombre}")
            return None
        texto = f.read_text(encoding="utf-8")
        if re.search(r"\{\{[A-Z_]+\}\}", texto):
            fallas.append(f"{nombre}: quedan marcadores {{{{...}}}} sin rellenar")
        return texto

    portada = leer("index.html")
    if portada is not None:
        p = Pagina()
        p.feed(portada)
        if not p.titulo.strip():
            fallas.append("index.html: sin <title>")
        if not (p.descripcion or "").strip():
            fallas.append("index.html: sin meta description")
        if not p.lang:
            fallas.append("index.html: <html> sin lang")
        if p.h1 != 1:
            fallas.append(f"index.html: debe tener un h1 (tiene {p.h1})")
        if not propia(p.canonical):
            fallas.append(f"index.html: canonical ausente o fuera de https://{dominio} ({p.canonical})")
        # "max-image-preview:none" no es noindex: se comparan directivas completas.
        if {"noindex", "none"} & set(re.split(r"[,\s]+", p.robots)):
            fallas.append("index.html: tiene noindex")

    robots = leer("robots.txt")
    if robots is not None:
        r = RobotFileParser()
        r.parse(robots.splitlines())
        if not r.can_fetch("Googlebot", f"https://{dominio}/"):
            fallas.append("robots.txt: bloquea a Googlebot")
        mapas = r.site_maps() or []
        if not any(propia(m) for m in mapas):
            fallas.append("robots.txt: no lista un sitemap del dominio")

    mapa = leer("sitemap.xml")
    if mapa is not None:
        try:
            raiz = ET.fromstring(mapa.encode("utf-8"))
            urls = [e.text.strip() for e in raiz.iter() if e.tag.endswith("}loc") and e.text]
            if not urls:
                fallas.append("sitemap.xml: sin URLs")
            fallas += [f"sitemap.xml: URL fuera del dominio: {u}" for u in urls if not propia(u)]
        except ET.ParseError as e:
            fallas.append(f"sitemap.xml: XML no válido ({e})")

    cabeceras = carpeta / "_headers"
    if cabeceras.is_file():
        ruta = ""
        for linea in cabeceras.read_text(encoding="utf-8").splitlines():
            if linea.startswith("/") or linea.startswith("http"):
                ruta = linea.strip()
            elif ruta == "/*" and re.match(r"\s*x-robots-tag:.*noindex", linea, re.I):
                fallas.append("_headers: X-Robots-Tag noindex en todo el sitio")
    return fallas


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("carpeta", type=Path)
    p.add_argument("--dominio", required=True)
    a = p.parse_args()
    fallas = revisar(a.carpeta, a.dominio)
    for f in fallas:
        print("FALLA", f)
    print("Sin problemas de indexación en el código" if not fallas else f"{len(fallas)} problema(s)")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
