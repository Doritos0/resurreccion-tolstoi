# Resurrección (Воскресение) — Traducción directa del ruso

Proyecto de traducción directa y literal del ruso al español de ***Resurrección*** (*Воскресение*) de **Lev Tolstói**, basado en la edición crítica académica de dominio público (Полное собрание сочинений в 90 томах, Том 32, редакция Н. К. Гудзия, 1933).

## Objetivo

Obtener una traducción fiel al texto ruso original que priorice el **significado exacto y los tiempos/aspectos verbales por sobre la elegancia literaria**, con el fin de comparar capítulo a capítulo contra una edición antigua impresa en español durante la lectura.

## Avance

<!-- avance:inicio -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/avance/indice-oscuro.svg">
  <img alt="Avance: 12 de 129 capítulos aprobados (9,3 %), 2 traducidos pendientes de aprobación, 115 pendientes. Parte I: 12 de 59 aprobados; Parte II: 0 de 42 aprobados; Parte III: 0 de 28 aprobados." src="assets/avance/indice-claro.svg">
</picture>
<!-- avance:fin -->

<sub>Generado desde [`progress.json`](progress.json) con `python scripts/update_readme.py`.</sub>

## Estructura

- [`AGENTS.md`](AGENTS.md) — Propósito del proyecto, reglas y flujo de trabajo para agentes.
- `docs/` — Texto original ruso en edición crítica (`resurreccion-tolstoi-ruso.pdf` y `resurreccion-tolstoi-ruso.txt`).
- `edicion-impresa/` — Ficha de la edición impresa de cotejo (1949, W. M. Jackson, Inc., Editores); las fotografías locales están excluidas en `.gitignore`.
- `rules/` — Normas detalladas de traducción ([`reglas-traduccion.md`](rules/reglas-traduccion.md)) y glosario obligatorio ([`glosario.md`](rules/glosario.md)).
- `translations/` — Traducciones por proveedor (`anthropic/`, `openai/`, `google/`).
- `reviews/` — Revisiones comparativas capítulo por capítulo.
- `aprobadas/` — Capítulos aprobados listos para publicación.
- `output/` — Compilaciones incrementales (`resurreccion-tolstoi.pdf` y `resurreccion-tolstoi.epub`).
- [`progress.json`](progress.json) — Seguimiento del avance de los 129 capítulos (Parte I: 59, Parte II: 42, Parte III: 28).

## Ramas

- **`revision`** *(rama principal de trabajo)*: Traducciones en borrador por modelo, revisiones comparativas, reglas, scripts y trabajo en curso.
- **`aprobada`**: Traducciones definitivas ya aprobadas junto con la compilación incremental en `output/`. Los capítulos se integran exclusivamente mediante **un Pull Request por capítulo** hacia `aprobada` (sin push directos).
