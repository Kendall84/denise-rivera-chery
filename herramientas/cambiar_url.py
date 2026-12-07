#!/usr/bin/env python3
"""Cambia la dirección pública del sitio en todos los archivos.

Uso (desde la raíz del repo):
    python3 herramientas/cambiar_url.py https://dennise-rivera-chery.pages.dev/

Reemplaza la dirección vieja (GitHub Pages) en canonical, og:url, og:image,
twitter:image, datos estructurados, sitemap.xml, robots.txt y el generador
de páginas. Solo toca texto; no borra nada.
"""
import pathlib
import sys

VIEJA = "https://kendall84.github.io/denise-rivera-chery/"
EXTENSIONES = {".html", ".xml", ".txt", ".py", ".js", ".json"}
OMITIR = {".git", "vendor", "node_modules"}


def main() -> int:
    if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
        print(__doc__)
        return 1
    nueva = sys.argv[1].rstrip("/") + "/"
    raiz = pathlib.Path(__file__).resolve().parent.parent
    yo = pathlib.Path(__file__).resolve()
    cambiados = 0
    for f in sorted(raiz.rglob("*")):
        if f == yo or not f.is_file() or f.suffix not in EXTENSIONES:
            continue
        if any(p in OMITIR for p in f.relative_to(raiz).parts):
            continue
        texto = f.read_text(encoding="utf-8")
        if VIEJA in texto:
            f.write_text(texto.replace(VIEJA, nueva), encoding="utf-8")
            print(f"  {f.relative_to(raiz)}: {texto.count(VIEJA)} cambio(s)")
            cambiados += 1
    print(f"Listo: {cambiados} archivo(s) actualizados a {nueva}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
