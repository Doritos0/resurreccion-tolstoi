# Calibración — p01-c04 a p01-c08

Tabla total de la evaluación a ciegas de los capítulos IV–VIII de la Parte I. El orquestador solo agrega los recuentos de los jueces; el detalle está en `eval/<id>/resultado.md`.

Esta es la **ronda 2**: Google traducido con Gemini 4 Hydrogen en **high**. Las traducciones de Anthropic y OpenAI son las mismas de la ronda 1; se volvió a sortear A/B/C y los dos jueces juzgaron de nuevo las tres versiones. La ronda 1 (Google en medium) está archivada en `eval/medium/` y sus traducciones en `translations/google-medium/`.

## Configuración

| Papel | CLI | Modelo | Esfuerzo |
|---|---|---|---|
| Traductor Anthropic | `claude -p` | claude-sonnet-5-5 | medium |
| Traductor OpenAI | `codex exec` | gpt-6.2-sol | medium |
| Traductor Google | `agy -p` | gemini-4-hydrogen-high | high |
| Juez Anthropic | `claude -p` | claude-sonnet-5-5 | medium |
| Juez OpenAI | `codex exec` | gpt-6.2-sol | medium |

## Total por modelo (5 capítulos, ronda 2)

| Modelo | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Graves (suma de ambos jueces) | Menores (suma de ambos jueces) | Pasajes señalados por ambos | …de ellos, graves para ambos | …graves para uno solo | Elegido como base (J. Anthropic / J. OpenAI) |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | 8 | 45 | 16 | 52 | 24 | 97 | 30 | 5 | 7 | 3 / 1 |
| OpenAI (gpt-6.2-sol) | 5 | 53 | 6 | 38 | 11 | 91 | 23 | 3 | 1 | 2 / 3 |
| Google (gemini-4-hydrogen-high) | 12 | 62 | 10 | 61 | 22 | 123 | 34 | 4 | 7 | 0 / 1 |

Las sumas de ambos jueces cuentan dos veces los pasajes que los dos señalan; la columna «Pasajes señalados por ambos» indica cuántos son.

## Desglose por capítulo (ronda 2)

Cada celda: graves/menores según Juez Anthropic · graves/menores según Juez OpenAI · pasajes señalados por ambos.

| Capítulo | Anthropic | OpenAI | Google (high) | Base J. Anthropic | Base J. OpenAI |
|---|---|---|---|---|---|
| p01-c04 | 1/10 · 2/10 · 7 | 0/13 · 1/12 · 6 | 1/15 · 1/15 · 9 | Anthropic | OpenAI |
| p01-c05 | 0/7 · 3/9 · 4 | 1/14 · 1/9 · 6 | 1/9 · 2/8 · 4 | Anthropic | Google |
| p01-c06 | 2/10 · 3/12 · 6 | 3/11 · 4/7 · 5 | 4/9 · 1/12 · 6 | Anthropic | Anthropic |
| p01-c07 | 2/8 · 4/8 · 7 | 1/7 · 0/3 · 3 | 3/16 · 3/12 · 7 | OpenAI | OpenAI |
| p01-c08 | 3/10 · 4/13 · 6 | 0/8 · 0/7 · 3 | 3/13 · 3/14 · 8 | OpenAI | OpenAI |

## Ronda 1 (Google medium) frente a ronda 2 (Google high)

Cada celda: graves/menores. Las traducciones de Anthropic y OpenAI son idénticas en las dos rondas, así que la diferencia en sus filas es variación de los jueces entre una pasada y otra, no de la traducción.

| Modelo | J. Anthropic, ronda 1 | J. Anthropic, ronda 2 | J. OpenAI, ronda 1 | J. OpenAI, ronda 2 | Pasajes de ambos, ronda 1 | Pasajes de ambos, ronda 2 | Base (J.A / J.O), ronda 1 | Base (J.A / J.O), ronda 2 |
|---|---|---|---|---|---|---|---|---|
| Anthropic (misma traducción) | 6/61 | 8/45 | 15/72 | 16/52 | 39 | 30 | 4 / 0 | 3 / 1 |
| OpenAI (misma traducción) | 7/55 | 5/53 | 6/40 | 6/38 | 21 | 23 | 1 / 4 | 2 / 3 |
| Google (medium → high) | 9/77 | 12/62 | 10/91 | 10/61 | 53 | 34 | 0 / 1 | 0 / 1 |

## Verificación de citas

- Ronda 2: 368 filas de error en los 10 informes; descartadas porque la cita rusa no aparece en `docs/resurreccion-tolstoi-ruso.txt` (`grep -F`): 0.
- Ronda 1: 449 filas; descartadas: 0.
- Antes de buscar se quitaron las comillas envolventes y las acotaciones en español del juez dentro de la celda, y las citas con «…», « / » o varias entrecomilladas se buscaron fragmento a fragmento.

## Notas de método

- «Pasaje señalado por ambos»: los dos jueces marcan la misma versión con citas rusas que se solapan (al menos dos palabras seguidas en común, o la misma palabra cuando la cita es de una sola). Es un cruce mecánico por pasaje: no garantiza que los dos describan el mismo defecto ni le den la misma gravedad; el detalle está en cada `resultado.md`.
- Los jueces trabajaron sobre `eval/<id>/A.md`, `B.md`, `C.md` generados por `scripts/blind.py`; el orquestador abrió `.mapping.json` solo después de recibir los informes. Durante la ronda 2 la evaluación de la ronda 1 estuvo fuera del repositorio.
- Cada juez es el mismo modelo que uno de los traductores. Elección de base de su propia familia: ronda 1, Juez Anthropic 4 de 5 y Juez OpenAI 4 de 5; ronda 2, Juez Anthropic 3 de 5 y Juez OpenAI 3 de 5.
- Google no se pudo ejecutar con `opencode run` (Gemini 4 Hydrogen no está en `opencode models`) ni con el CLI `gemini` (retirado por Google); se usó `agy -p --model gemini-4-hydrogen-<esfuerzo> --dangerously-skip-permissions`, autorizado por el usuario.
- En la ronda 2 el juez OpenAI de p01-c04 falló en el primer intento por un error del sandbox de Windows (`CreateProcessAsUserW failed: 5`) sin escribir informe; se relanzó con el mismo comando y el informe vigente es el del segundo intento.
- Cumplimiento del «no leas»: en los logs de `codex exec` (traductores y jueces) no aparece ningún comando que abra carpetas vetadas ni `.mapping.json`. Los logs de `claude -p` y `agy -p` solo contienen la respuesta final, así que en ellos no se puede comprobar.
- En p01-c06 el traductor de Anthropic declaró haber consultado `aprobadas/p01-c02.md` como referencia de formato (carpeta no vetada por el encargo).
- No se aprobó ningún capítulo ni se modificó `progress.json`, `aprobadas/` ni `output/`.
