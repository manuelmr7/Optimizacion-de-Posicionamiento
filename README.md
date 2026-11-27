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

## Ejecutar la web en tu PC

La web es estática (solo HTML, CSS, SVG y un poco de JavaScript): no necesita base de datos ni instalar dependencias. Solo hace falta **Git** para descargarla y **Python 3** para servirla en local.

### 1. Descargar el proyecto

```bash
git clone https://github.com/manuelmr7/Optimizacion-de-Posicionamiento.git
cd Optimizacion-de-Posicionamiento
```

Sin Git: en GitHub, botón verde **Code → Download ZIP**, y descomprime.

### 2. Levantar un servidor local

Desde la carpeta del proyecto:

| Sistema | Comando |
|---|---|
| Windows (PowerShell o CMD) | `py -m http.server 8000 --directory docs` |
| macOS / Linux | `python3 -m http.server 8000 --directory docs` |

Abre **http://localhost:8000/** en el navegador. Para pararlo, `Ctrl + C` en la terminal.

Alternativas:
- **VS Code:** instala la extensión *Live Server*, abre la carpeta `docs/`, clic derecho en `index.html` → *Open with Live Server*. Recarga sola al guardar.
- **Node.js:** `npx serve docs`.

> No abras `docs/index.html` con doble clic: con `file://` los enlaces a la portada (`./`) muestran el contenido de la carpeta en lugar de la página. Usa siempre un servidor local.

Notas:
- En local, la página 404 y los enlaces de Open Graph apuntan a la URL de GitHub Pages. Es normal y no afecta a la navegación.
- Si el puerto 8000 está ocupado, usa otro (por ejemplo `8080`) en el comando y en la URL.

### 3. Editar y volver a generar

El contenido se edita en `src/paginas/` (textos) y `src/estaticos/` (CSS e imágenes), **no** en `docs/`. Después regenera el sitio (siguiente apartado), recarga el navegador y, cuando esté bien, sube los cambios:

```bash
git add -A
git commit -m "Actualiza contenido"
git push
```

GitHub Pages publica la nueva versión en uno o dos minutos.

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
