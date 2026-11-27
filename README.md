<div align="center">

# 🐚 Conchena enguachinao

**Experimento de posicionamiento en buscadores (SEO)**
Trabajo de la asignatura *Motores de Búsqueda* · Universidad de Huelva · 2026/27

[![Página A · GitHub Pages](https://img.shields.io/badge/P%C3%A1gina%20A-GitHub%20Pages-0e4d64?style=for-the-badge&logo=github)](https://manuelmr7.github.io/Optimizacion-de-Posicionamiento/)
[![Página B · Netlify](https://img.shields.io/badge/P%C3%A1gina%20B-Netlify-c4533a?style=for-the-badge&logo=netlify&logoColor=white)](https://conchena-enguachinao.netlify.app/)

</div>

---

## 🎯 Propósito

El reto de la asignatura es **conseguir que una página web aparezca lo más arriba posible en Google** al buscar a la vez dos palabras que casi no tienen resultados:

> **conchena** · **enguachinao**

Las dos son palabras del habla de Huelva: *conchena* es la concha de la playa y *enguachinao* significa empapado, harto de agua. La evaluación es en directo: se hace la búsqueda y se mira en qué posición sale cada web. También puntúan el contenido y la originalidad.

Como parte opcional, el enunciado propone **comparar varias estrategias**. Por eso hay dos páginas, alojadas en sitios distintos para que Google no las agrupe:

| | Dónde | Estrategia | Qué la caracteriza |
|---|---|---|---|
| **A** | GitHub Pages | 🌊 **Contenido natural** | Texto escrito para personas: significado, por qué brilla una concha mojada y las conchas típicas de la orilla |
| **B** | Netlify | 🎯 **Palabras clave a fondo** | Texto corto con «conchena enguachinao» en el dominio, el título, todos los encabezados y repetido en el texto |

La pregunta que responde el experimento: **¿posiciona mejor el contenido de calidad o la repetición de palabras clave?**

## 📁 Estructura

```
docs/            Página A (la publica GitHub Pages)
  index.html
  sitemap.xml
  robots.txt
netlify/         Página B (la publica Netlify)
  index.html
netlify.toml     Le indica a Netlify que publique la carpeta netlify/
```

Cada página es un único archivo HTML con su CSS dentro. No hay JavaScript, frameworks ni nada que instalar.

## 💻 Verla en tu PC

1. Descarga el proyecto, con `git clone https://github.com/manuelmr7/Optimizacion-de-Posicionamiento.git` o con **Code → Download ZIP**.
2. Abre con doble clic `docs/index.html` (página A) o `netlify/index.html` (página B).

Si prefieres un servidor local:

```bash
# Windows
py -m http.server 8000
# macOS / Linux
python3 -m http.server 8000
```

Después abre http://localhost:8000/docs/ o http://localhost:8000/netlify/

## 🚀 Publicación

**Página A · GitHub Pages**
1. *Settings → Pages → Deploy from a branch* → rama `main`, carpeta `/docs`.
2. Queda en https://manuelmr7.github.io/Optimizacion-de-Posicionamiento/

**Página B · Netlify**
1. En [app.netlify.com](https://app.netlify.com) → *Add new site → Import an existing project → GitHub* → este repositorio. Coge la configuración de `netlify.toml` sola.
2. *Site configuration → Change site name* → `conchena-enguachinao`.
3. Queda en https://conchena-enguachinao.netlify.app/

**Para que Google las encuentre**
1. Da de alta cada URL en [Google Search Console](https://search.google.com/search-console) como propiedad de tipo *Prefijo de URL*.
2. Usa *Inspección de URLs → Solicitar indexación*. En la página A envía también `sitemap.xml`.
3. Anota cada pocos días la posición de cada página para la memoria, buscando en una ventana de incógnito.

> Las dos páginas no se enlazan entre sí a propósito: así una no influye en la otra y la comparación es más limpia.
