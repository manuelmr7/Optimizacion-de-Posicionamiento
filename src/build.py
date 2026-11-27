#!/usr/bin/env python3
"""Genera el sitio estático de Conchena enguachinao.

Uso:
  python3 build.py --base https://USUARIO.github.io/conchena-enguachinao/ \
                   --autor "Nombre Apellidos" \
                   --repo https://github.com/USUARIO/conchena-enguachinao \
                   [--gsc CODIGO_VERIFICACION_SEARCH_CONSOLE] --salida ../site
"""
import argparse, datetime, html, json, os, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))

PAGINAS = [
    {
        "fichero": "index.html", "ruta": "",
        "titulo": "Conchena enguachinao: la concha empapada de Huelva",
        "descripcion": "Qué significa conchena enguachinao: la concha de la playa empapada por la marea en el habla de Huelva. Origen de las palabras, ejemplos y mareómetro.",
        "menu": "Inicio", "tipo": "home", "prioridad": "1.0",
    },
    {
        "fichero": "diccionario.html", "ruta": "diccionario.html",
        "titulo": "Conchena y enguachinao: significado en el habla de Huelva",
        "descripcion": "Definición de conchena (concha de la playa) y enguachinao (empapado, harto de agua), con origen, ejemplos de uso, glosario onubense y fuentes.",
        "menu": "Diccionario", "tipo": "diccionario", "prioridad": "0.9",
        "miga": "Diccionario",
    },
    {
        "fichero": "guia-conchenas-huelva.html", "ruta": "guia-conchenas-huelva.html",
        "titulo": "Guía de conchenas de Huelva: de la coquina al ostión",
        "descripcion": "Las siete conchenas más comunes de las playas de Huelva, cómo reconocerlas cuando están enguachinao y en qué playas buscarlas.",
        "menu": "Guía de conchenas", "tipo": "articulo", "prioridad": "0.8",
        "miga": "Guía de conchenas",
    },
    {
        "fichero": "conchena-enguachinao.html", "ruta": "conchena-enguachinao.html",
        "titulo": "Conchena enguachinao en un minuto | Significado rápido",
        "descripcion": "Conchena enguachinao significa concha de la playa empapada de agua. Resumen en un minuto de las dos palabras onubenses.",
        "menu": "En un minuto", "tipo": "articulo", "prioridad": "0.7",
        "miga": "En un minuto",
    },
    {
        "fichero": "sobre-el-proyecto.html", "ruta": "sobre-el-proyecto.html",
        "titulo": "Sobre Conchena enguachinao: autor y proyecto",
        "descripcion": "Quién hace Conchena enguachinao, por qué existe esta web sobre las palabras conchena y enguachinao y cómo se ha construido.",
        "menu": "Sobre el proyecto", "tipo": "sobre", "prioridad": "0.5",
        "miga": "Sobre el proyecto",
    },
]

FAQ = [
    ("¿Qué significa «conchena enguachinao»?",
     "Una concha de la playa empapada de agua de mar. Conchena es concha de la playa en el habla de Huelva y enguachinao significa empapado o encharcado."),
    ("¿Conchena está en el diccionario de la RAE?",
     "No. Es un localismo onubense recogido en vocabularios populares de Huelva. Enguachinar, en cambio, sí figura en el Diccionario de la lengua española."),
    ("¿Dónde se dice enguachinao?",
     "Se oye en buena parte de Andalucía occidental y también aparece en vocabularios de Jaén y de Ciudad Real. En Huelva se usa sobre todo para la tierra o la arena encharcadas y para quien ha bebido demasiada agua."),
    ("¿Puedo llevarme conchenas de la playa?",
     "Lo recomendable es llevarse solo alguna conchena vacía y nunca animales vivos: el marisqueo está regulado en Andalucía y las conchas también forman parte del ecosistema de la playa."),
]


def jsonld(p, cfg, hoy):
    base = cfg.base
    url = base + p["ruta"]
    autor = {"@type": "Person", "name": cfg.autor, "affiliation": {"@type": "CollegeOrUniversity", "name": "Universidad de Huelva"}}
    grafo = []
    if p["tipo"] == "home":
        grafo.append({"@type": "WebSite", "@id": base + "#web", "url": base, "name": "Conchena enguachinao",
                      "inLanguage": "es", "description": "Las palabras onubenses conchena y enguachinao: significado, origen y guía de conchas de la playa de Huelva.",
                      "author": autor})
        grafo.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    if p["tipo"] == "diccionario":
        grafo.append({"@type": "DefinedTermSet", "@id": url + "#terminos", "name": "Diccionario del habla de Huelva: conchena y enguachinao",
                      "hasDefinedTerm": [
                          {"@type": "DefinedTerm", "name": "conchena", "description": "Concha de la playa; valva de un molusco que aparece suelta en la arena.", "url": url + "#conchena"},
                          {"@type": "DefinedTerm", "name": "enguachinao", "description": "Empapado, encharcado; también, con el estómago pesado por beber mucha agua.", "url": url + "#enguachinao"},
                          {"@type": "DefinedTerm", "name": "conchena enguachinao", "description": "Concha de la playa empapada por la marea.", "url": url + "#conchena-enguachinao"},
                      ]})
    grafo.append({"@type": "Article" if p["tipo"] != "home" else "WebPage", "@id": url + "#pagina", "url": url,
                  "headline" if p["tipo"] != "home" else "name": p["titulo"], "description": p["descripcion"],
                  "inLanguage": "es", "author": autor, "datePublished": cfg.publicado, "dateModified": hoy,
                  "image": base + "img/og-conchena-enguachinao.png",
                  "isPartOf": {"@id": base + "#web"},
                  "about": [{"@type": "Thing", "name": "conchena"}, {"@type": "Thing", "name": "enguachinao"}]})
    if p["tipo"] != "home":
        grafo.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Conchena enguachinao", "item": base},
            {"@type": "ListItem", "position": 2, "name": p["miga"], "item": url}]})
    return json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, indent=1)


def pagina(p, cfg, hoy):
    url = cfg.base + p["ruta"]
    cuerpo = open(os.path.join(AQUI, "paginas", p["fichero"]), encoding="utf-8").read()
    cuerpo = cuerpo.replace("{{AUTOR}}", html.escape(cfg.autor)).replace("{{REPO_URL}}", cfg.repo)
    menu = "\n".join(
        f'        <li><a href="{q["ruta"] or "./"}"{" aria-current=\"page\"" if q is p else ""}>{q["menu"]}</a></li>'
        for q in PAGINAS)
    gsc = f'\n  <meta name="google-site-verification" content="{html.escape(cfg.gsc)}">' if cfg.gsc else ""
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(p["titulo"])}</title>
  <meta name="description" content="{html.escape(p["descripcion"])}">
  <meta name="author" content="{html.escape(cfg.autor)}">
  <meta name="robots" content="index, follow, max-image-preview:large">{gsc}
  <link rel="canonical" href="{url}">
  <link rel="icon" href="img/logo-conchena.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">
  <meta name="theme-color" content="#083d42">
  <meta property="og:type" content="{"website" if p["tipo"] == "home" else "article"}">
  <meta property="og:locale" content="es_ES">
  <meta property="og:site_name" content="Conchena enguachinao">
  <meta property="og:title" content="{html.escape(p["titulo"])}">
  <meta property="og:description" content="{html.escape(p["descripcion"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{cfg.base}img/og-conchena-enguachinao.png">
  <meta property="og:image:alt" content="Conchena enguachinao: concha de la playa empapada por la marea">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="css/estilos.css">
  <script type="application/ld+json">
{jsonld(p, cfg, hoy)}
  </script>
</head>
<body>
  <a class="saltar" href="#principal">Saltar al contenido</a>
  <header class="cabecera">
    <div class="dentro">
      <a class="marca" href="./"><img src="img/logo-conchena.svg" width="34" height="34" alt="">Conchena enguachinao</a>
      <nav aria-label="Principal"><ul class="menu">
{menu}
      </ul></nav>
    </div>
  </header>
  <main id="principal">
{cuerpo}
  </main>
  <footer class="pie">
    <div class="dentro">
      <div>
        <p><strong>Conchena enguachinao</strong> · las palabras de la orilla de Huelva</p>
        <p>Trabajo de Motores de Búsqueda · Universidad de Huelva · {html.escape(cfg.autor)}</p>
      </div>
      <div>
        <p><a href="diccionario.html">Significado de conchena y enguachinao</a></p>
        <p><a href="guia-conchenas-huelva.html">Conchenas de las playas de Huelva</a></p>
        <p>Actualizado el {datetime.date.fromisoformat(hoy).strftime("%d/%m/%Y")}</p>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://manuelmr7.github.io/conchena-enguachinao/")
    ap.add_argument("--autor", default="Manuel")
    ap.add_argument("--repo", default="https://github.com/manuelmr7/conchena-enguachinao")
    ap.add_argument("--gsc", default="")
    ap.add_argument("--publicado", default=datetime.date.today().isoformat())
    ap.add_argument("--salida", default=os.path.join(AQUI, "..", "site"))
    cfg = ap.parse_args()
    if not cfg.base.endswith("/"):
        cfg.base += "/"
    hoy = datetime.date.today().isoformat()
    out = os.path.abspath(cfg.salida)
    os.makedirs(out, exist_ok=True)
    for sub in ("css", "img"):
        src = os.path.join(AQUI, "estaticos", sub)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(out, sub), dirs_exist_ok=True)
    for p in PAGINAS:
        with open(os.path.join(out, p["fichero"]), "w", encoding="utf-8") as f:
            f.write(pagina(p, cfg, hoy))
    # 404
    p404 = {"fichero": None, "ruta": "404.html", "titulo": "Página no encontrada | Conchena enguachinao",
            "descripcion": "Esta página no existe. Vuelve a Conchena enguachinao.", "menu": "", "tipo": "sobre", "miga": "404"}
    with open(os.path.join(AQUI, "paginas", "_404.html"), encoding="utf-8") as f:
        cuerpo404 = f.read()
    html404 = pagina({**p404, "fichero": "_404.html"}, cfg, hoy).replace(
        '<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    html404 = html404.replace(f'  <link rel="canonical" href="{cfg.base}404.html">\n', "")
    # en GitHub Pages el 404 se sirve desde cualquier ruta: enlaces absolutos
    html404 = html404.replace('href="css/', f'href="{cfg.base}css/').replace('src="img/', f'src="{cfg.base}img/') \
                     .replace('href="img/', f'href="{cfg.base}img/').replace('href="./"', f'href="{cfg.base}"')
    for q in PAGINAS:
        if q["ruta"]:
            html404 = html404.replace(f'href="{q["ruta"]}"', f'href="{cfg.base}{q["ruta"]}"')
    with open(os.path.join(out, "404.html"), "w", encoding="utf-8") as f:
        f.write(html404)
    # sitemap y robots
    urls = "\n".join(
        f"  <url>\n    <loc>{cfg.base}{p['ruta']}</loc>\n    <lastmod>{hoy}</lastmod>\n    <priority>{p['prioridad']}</priority>\n  </url>"
        for p in PAGINAS)
    with open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    with open(os.path.join(out, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {cfg.base}sitemap.xml\n")
    # GitHub Pages: no procesar con Jekyll
    open(os.path.join(out, ".nojekyll"), "w").close()
    print("Sitio generado en", out)


if __name__ == "__main__":
    main()
