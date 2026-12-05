# AGENTS.md — Proyecto de Traducción Directa de *Resurrección* (*Воскресение*)

## Propósito del proyecto

Este proyecto tiene como objetivo producir una **traducción directa y literal del ruso al español** de la novela ***Resurrección* (*Воскресение*)** de **Lev Nikoláievich Tolstói** (obra de dominio público), tomando como texto base la **edición crítica académica del ruso original**:

- **Fuente crítica:** Л. Н. Толстой, *Полное собрание сочинений в 90 томах* (Edición Académica Jubilar), **Tomo 32: «Воскресение»**, bajo la redacción de N. K. Gudzi (Moscú: GIJL, 1933). Texto íntegro sin censura zarista, obtenido del archivo académico digital oficial [`tolstoy.ru/online/90/32/`](https://tolstoy.ru/online/90/32/).
- **Motivación práctica:** Disponer de una versión fiel y literal del ruso para contrastarla capítulo a capítulo contra una edición impresa antigua en español (*Resurrección*, 1949, W. M. Jackson, Inc., Editores) durante la lectura.

## Principio rector de traducción

> **Balance 85–90 % literalidad / 10–15 % naturalidad en español:** el significado exacto y los tiempos/aspectos verbales están SIEMPRE por encima de la elegancia literaria, evitando a la vez calcos sintácticos del ruso que suenen artificiales en español.

Todo agente o colaborador que traduzca o revise capítulos debe respetar las reglas detalladas en:
- [`rules/reglas-traduccion.md`](rules/reglas-traduccion.md) — Criterios del balance 85–90 / 10–15, tiempos verbales, sintaxis, notas y formato.
- [`rules/glosario.md`](rules/glosario.md) — Glosario obligatorio de términos clave en ruso y su traducción preferente.

### Reglas resumidas de máxima prioridad
1. **No embellecer ni parafrasear:** Si Tolstói repite una palabra (recurso intencional y central en su estilo tardío), se conserva la repetición en español.
2. **Respetar tiempos y aspectos verbales:** Mantener la distinción entre pasado imperfectivo (acción en curso/habitual) y perfectivo (acción puntual/concluida), así como los cambios deliberados al presente histórico.
3. **Naturalidad sobria sin calcos (10–15 %):** Suprimir pronombres sujeto redundantes del ruso (*ella... ella...*), evitar hipérbaton forzado o calcos como *sucedió así que* y reemplazar gerundios compuestos pesados (*habiendo + participio*) por construcciones españolas equivalentes (*tras + infinitivo*, *al + infinitivo*) que mantengan intacto el valor temporal.
4. **No omitir ni suavizar:** La edición crítica del Tomo 32 incluye pasajes originalmente mutilados por la censura zarista (sobre la Iglesia, el Estado, los tribunales y las cárceles). Todo debe traducirse íntegramente y sin atenuaciones.
5. **Glosario estricto:** Usar siempre las equivalencias definidas en `rules/glosario.md`.
6. **Notas del traductor (`[N. del T.: ...]`):** Usarlas con moderación cuando un término jurídico, administrativo, religioso o modismo ruso requiera aclaración literal.

## Estructura del repositorio

```text
resureccion-tolstoi/
├── AGENTS.md                           # Este archivo: propósito, reglas y flujo para agentes
├── README.md                           # Descripción general del proyecto
├── progress.json                       # Estado de traducción, revisión y aprobación de los 129 capítulos
├── docs/
│   ├── resurreccion-tolstoi-ruso.pdf   # Edición crítica en ruso (PDF generado desde el Tomo 32)
│   └── resurreccion-tolstoi-ruso.txt   # Edición crítica en ruso (texto plano UTF-8 para trabajo directo)
├── edicion-impresa/                    # Fotos locales de la edición 1949 (W. M. Jackson, Inc., Editores); ignoradas en .gitignore salvo README.md
│   └── README.md                       # Ficha bibliográfica de la edición impresa de cotejo
├── rules/
│   ├── reglas-traduccion.md            # Manual detallado de normas de traducción y revisión
│   └── glosario.md                     # Tabla obligatoria de términos rusos y traducciones preferentes
├── translations/
│   ├── anthropic/                      # Traducciones generadas por modelos de Anthropic
│   ├── openai/                         # Traducciones generadas por modelos de OpenAI
│   └── google/                         # Traducciones generadas por modelos de Google
├── reviews/                            # Revisiones comparativas y observaciones por capítulo
├── aprobadas/                          # Traducciones finales aprobadas por capítulo
├── scripts/
│   └── build_book.py                   # Compilador incremental a PDF y EPUB editorial desde aprobadas/
└── output/                             # Libro compilado incrementalmente (PDF y EPUB)
    ├── resurreccion-tolstoi.pdf
    └── resurreccion-tolstoi.epub
```

## Convención de nombres de capítulos

La novela consta de **3 partes y 129 capítulos** en total:
- **Parte I (`ЧАСТЬ ПЕРВАЯ`):** Capítulos I–LIX (`59` capítulos) → `p01-c01.md` a `p01-c59.md`
- **Parte II (`ЧАСТЬ ВТОРАЯ`):** Capítulos I–XLII (`42` capítulos) → `p02-c01.md` a `p02-c42.md`
- **Parte III (`ЧАСТЬ ТРЕТЬЯ`):** Capítulos I–XXVIII (`28` capítulos) → `p03-c01.md` a `p03-c28.md`

Usar siempre el identificador `pXX-cYY` (por ejemplo, `p01-c01.md` para Parte I, Capítulo I) en:
- `translations/anthropic/pXX-cYY.md`
- `translations/openai/pXX-cYY.md`
- `translations/google/pXX-cYY.md`
- `reviews/pXX-cYY-review.md`
- `aprobadas/pXX-cYY.md`

## Estrategia de ramas (Git)

El repositorio utiliza dos ramas principales y un flujo basado en Pull Requests:
- **`revision` (rama por defecto):** Única rama de trabajo directo. Aquí se suben las traducciones por modelo (`translations/`), las revisiones comparativas (`reviews/`), las versiones aprobadas en preparación (`aprobadas/`), los ajustes a reglas/glosario/scripts y las compilaciones de prueba.
- **`aprobada`:** Rama estable protegida por flujo de trabajo. **Nunca se hacen commits ni push directos a `aprobada`.** Los capítulos aprobados pasan a `aprobada` exclusivamente mediante **un Pull Request por capítulo** (por ejemplo, creando una rama puntual `cap/pXX-cYY` desde `aprobada` con `aprobadas/pXX-cYY.md`, `progress.json` y `output/`, y abriendo su PR hacia `aprobada`).

## Flujo de trabajo para agentes

1. **Lectura previa obligatoria:** Antes de traducir o revisar cualquier capítulo, leer `rules/reglas-traduccion.md`, `rules/glosario.md` y consultar `progress.json` en la rama `revision`.
2. **Texto fuente:** Tomar el capítulo exacto desde `docs/resurreccion-tolstoi-ruso.txt` (incluyendo las notas al pie correspondientes si aparecen referenciadas como `[n]`).
3. **Traducción por modelo (en `revision`):** Cada modelo guarda su borrador en `translations/<proveedor>/pXX-cYY.md` con cabecera YAML (`part`, `chapter`, `provider`, `model`, `date`) y el texto traducido respetando estrictamente la división de párrafos del original.
4. **Revisión comparativa (en `revision`):** En `reviews/pXX-cYY-review.md` se contrastan las traducciones disponibles contra el original ruso evaluando:
   - Exactitud semántica y ausencia de omisiones/añadidos.
   - Fidelidad de tiempos y aspectos verbales.
   - Cumplimiento del glosario (`rules/glosario.md`).
   - Conservación de repeticiones y estructura de Tolstói.
5. **Aprobación y PR a `aprobada`:** Una vez aprobada la versión definitiva en `aprobadas/pXX-cYY.md`, actualizado `progress.json` y regenerados `output/resurreccion-tolstoi.pdf` y `output/resurreccion-tolstoi.epub` en `revision`, se abre **un Pull Request específico para ese capítulo** hacia la rama `aprobada` (nunca push directo a `aprobada`).
6. **Compilación de salida (`output/`):** A medida que se aprueban capítulos, ejecutar `python scripts/build_book.py` para regenerar automáticamente `output/resurreccion-tolstoi.pdf` y `output/resurreccion-tolstoi.epub` incorporando todos los capítulos presentes en `aprobadas/` en orden secuencial.
