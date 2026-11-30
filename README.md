# Conchena y enguachinao

Trabajo de posicionamiento web de Motores de Búsqueda (Universidad de Huelva, 2026/27).

La idea es conseguir que mi página salga lo más arriba posible en Google cuando se buscan a la vez las palabras **conchena** y **enguachinao**. Las dos son palabras que se dicen en Huelva: conchena es una concha de la playa y enguachinao es empapado.

He hecho dos páginas para comparar dos formas de posicionar:

- **Página A** (GitHub Pages): https://manuelmr7.github.io/Optimizacion-de-Posicionamiento/
  Texto normal, pensado para que se lea bien, con las palabras en el título y en el encabezado.
- **Página B** (Netlify): https://conchena-enguachinao.netlify.app/
  Texto corto con las dos palabras repetidas muchas veces y metidas en el nombre del dominio.

Están en sitios distintos porque Google suele enseñar una o dos páginas de cada web, y si estuvieran juntas no se podrían comparar. Tampoco se enlazan entre ellas.

## Carpetas

- `docs/` es la página A, la que publica GitHub Pages.
- `netlify/` es la página B, la que publica Netlify (lo indica `netlify.toml`).

## Verlas en el ordenador

Descarga el repo (`git clone` o Code > Download ZIP) y abre con doble clic `docs/index.html` o `netlify/index.html`. No hay que instalar nada.

## Publicarlas

- GitHub Pages: Settings > Pages > rama `main`, carpeta `/docs`.
- Netlify: importar el repo desde GitHub. Coge la carpeta `netlify/` sola.
- Después, dar de alta cada URL en Google Search Console y pedir la indexación.
