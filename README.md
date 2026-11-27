# Conchena enguachinao · Optimización del posicionamiento

Trabajo de la asignatura **Motores de Búsqueda** (Universidad de Huelva, 2026/27): web diseñada para aparecer lo más arriba posible en Google al buscar a la vez **conchena** y **enguachinao**.

**Web publicada:** https://manuelmr7.github.io/Optimizacion-de-Posicionamiento/

## Estructura

```
docs/            Sitio publicado por GitHub Pages (generado, no editar a mano)
src/build.py     Generador: plantilla común, metadatos, JSON-LD, sitemap y robots
src/paginas/     Contenido de cada página (fragmentos HTML)
src/estaticos/   CSS e imágenes (SVG originales, imagen Open Graph)
```

## Regenerar el sitio

```bash
python3 src/build.py \
  --base https://manuelmr7.github.io/Optimizacion-de-Posicionamiento/ \
  --repo https://github.com/manuelmr7/Optimizacion-de-Posicionamiento \
  --autor "Manuel" \
  --gsc CODIGO_DE_VERIFICACION_DE_SEARCH_CONSOLE \
  --salida docs
```

Cada regeneración actualiza `dateModified` y el `lastmod` del sitemap.

## Publicación

1. *Settings → Pages → Build and deployment*: **Deploy from a branch**, rama `main`, carpeta `/docs`.
2. Google Search Console → *Añadir propiedad* → **Prefijo de URL** con la URL de arriba → verificación por **etiqueta HTML**: copia el `content` y regenera con `--gsc`.
3. En Search Console: *Sitemaps* → `sitemap.xml`, y *Inspección de URLs* → **Solicitar indexación** de cada página.

## Páginas

| URL | Estrategia |
|---|---|
| `/` | Contenido largo y original, palabras en title, H1, primer párrafo y H2; FAQ con datos estructurados; mareómetro interactivo |
| `/diccionario.html` | Definiciones con `DefinedTermSet`, fuentes enlazadas |
| `/guia-conchenas-huelva.html` | Contenido temático de apoyo (campo semántico) y enlazado interno |
| `/conchena-enguachinao.html` | Experimento: página corta, palabras clave en la URL y alta densidad |
| `/sobre-el-proyecto.html` | Autoría y transparencia |
