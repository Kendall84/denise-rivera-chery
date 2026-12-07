"""Genera una página por modelo (tiggo-4.html, himla.html, ...) a partir de modelo.html.

Para qué sirve: WhatsApp y Facebook no ejecutan JavaScript, así que al compartir
modelo.html?m=tiggo-4 la vista previa salía genérica ("Modelo") con la foto del Tiggo 8 Pro.
Cada página generada trae ya escritos el título, la descripción y la foto de su modelo.

Cuándo correrlo: después de cambiar data/modelos.json o modelo.html.
    python3 herramientas/paginas_modelos.py
"""
import html
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITIO = "https://kendall84.github.io/denise-rivera-chery/"

plantilla = (RAIZ / "modelo.html").read_text(encoding="utf-8")
datos = json.loads((RAIZ / "data" / "modelos.json").read_text(encoding="utf-8"))


def meta(texto, patron, valor):
    nuevo, n = re.subn(patron, lambda m: m.group(1) + html.escape(valor, quote=True) + m.group(2), texto)
    if n != 1:
        raise SystemExit("No encontré en modelo.html: " + patron)
    return nuevo


urls = []
for m in datos["modelos"]:
    slug = m["slug"]
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise SystemExit("slug inválido: " + slug)
    titulo = m["nombre"] + " | Denisse Rivera, asesora Chery"
    desc = m["resumen"]["es"] + " Cotiza por WhatsApp con Denisse Rivera."
    img = m["imagenes"][0]
    url_img = SITIO + "img/modelos/" + slug + "/" + img["id"] + "-" + str(img["jpg"]) + ".jpg"
    url = SITIO + slug + ".html"
    p = plantilla
    p = meta(p, r"(<title>)[^<]*(</title>)", titulo)
    p = meta(p, r'(<meta name="description" content=")[^"]*(">)', desc)
    p = meta(p, r'(<link rel="canonical" href=")[^"]*(">)', url)
    p = meta(p, r'(<meta property="og:title" content=")[^"]*(">)', titulo)
    p = meta(p, r'(<meta property="og:description" content=")[^"]*(">)', desc)
    p = meta(p, r'(<meta property="og:image" content=")[^"]*(">)', url_img)
    p = meta(p, r'(<meta name="twitter:title" content=")[^"]*(">)', titulo)
    p = meta(p, r'(<meta name="twitter:description" content=")[^"]*(">)', desc)
    p = meta(p, r'(<meta name="twitter:image" content=")[^"]*(">)', url_img)
    p = p.replace('<body data-pagina="modelo">', '<body data-pagina="modelo" data-modelo="' + slug + '">', 1)
    p = p.replace('<meta property="og:locale"', '<meta property="og:url" content="' + url + '">\n<meta property="og:locale"', 1)
    p = p.replace("<head>", "<head>\n<!-- Generado por herramientas/paginas_modelos.py desde modelo.html. No lo edites a mano. -->", 1)
    (RAIZ / (slug + ".html")).write_text(p, encoding="utf-8")
    urls.append(url)

mapa = ['<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        "  <url><loc>" + SITIO + "</loc></url>"]
mapa += ["  <url><loc>" + u + "</loc></url>" for u in urls]
mapa.append("</urlset>")
(RAIZ / "sitemap.xml").write_text("\n".join(mapa) + "\n", encoding="utf-8")
print("Listo:", len(urls), "páginas de modelo y sitemap.xml")
