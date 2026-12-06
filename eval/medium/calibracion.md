# Calibración — p01-c04 a p01-c08

Tabla total de la evaluación a ciegas de los capítulos IV–VIII de la Parte I. El orquestador solo agrega los recuentos de los jueces; el detalle está en `eval/<id>/resultado.md`. **Ronda 1 (Google en medium), archivada: sus rutas `eval/<id>/` corresponden ahora a `eval/medium/<id>/`; la calibración vigente es `eval/calibracion.md`.**

## Configuración

| Papel | CLI | Modelo | Esfuerzo |
|---|---|---|---|
| Traductor Anthropic | `claude -p` | claude-sonnet-5-5 | medium |
| Traductor OpenAI | `codex exec` | gpt-6.2-sol | medium |
| Traductor Google | `agy -p` | gemini-4-hydrogen-medium | medium |
| Juez Anthropic | `claude -p` | claude-sonnet-5-5 | medium |
| Juez OpenAI | `codex exec` | gpt-6.2-sol | medium |

## Total por modelo (5 capítulos)

| Modelo | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Graves (suma de ambos jueces) | Menores (suma de ambos jueces) | Pasajes señalados por ambos | …de ellos, graves para ambos | …graves para uno solo | Elegido como base (J. Anthropic / J. OpenAI) |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | 6 | 61 | 15 | 72 | 21 | 133 | 39 | 4 | 8 | 4 / 0 |
| OpenAI (gpt-6.2-sol) | 7 | 55 | 6 | 40 | 13 | 95 | 21 | 4 | 3 | 1 / 4 |
| Google (gemini-4-hydrogen) | 9 | 77 | 10 | 91 | 19 | 168 | 53 | 3 | 10 | 0 / 1 |

Las sumas de ambos jueces cuentan dos veces los pasajes que los dos señalan; la columna «Pasajes señalados por ambos» indica cuántos son.

## Desglose por capítulo

Cada celda: graves/menores según Juez Anthropic · graves/menores según Juez OpenAI · pasajes señalados por ambos.

| Capítulo | Anthropic | OpenAI | Google | Base J. Anthropic | Base J. OpenAI |
|---|---|---|---|---|---|
| p01-c04 | 1/10 · 2/11 · 5 | 0/12 · 0/6 · 1 | 2/16 · 3/23 · 14 | Anthropic | OpenAI |
| p01-c05 | 1/9 · 2/14 · 7 | 1/7 · 1/10 · 6 | 2/9 · 1/16 · 9 | Anthropic | OpenAI |
| p01-c06 | 1/15 · 3/16 · 10 | 4/13 · 3/10 · 6 | 2/16 · 1/14 · 5 | Anthropic | Google |
| p01-c07 | 1/13 · 4/10 · 8 | 1/10 · 2/2 · 2 | 0/20 · 3/12 · 10 | Anthropic | OpenAI |
| p01-c08 | 2/14 · 4/21 · 9 | 1/13 · 0/12 · 6 | 3/16 · 2/26 · 15 | OpenAI | OpenAI |

## Verificación de citas

- Filas de error extraídas de los 10 informes: 449.
- Descartadas porque la cita rusa no aparece en `docs/resurreccion-tolstoi-ruso.txt` (`grep -F`): 0.

## Notas de método

- «Pasaje señalado por ambos»: los dos jueces marcan la misma versión con citas rusas que se solapan (al menos dos palabras seguidas en común, o la misma palabra cuando la cita es de una sola). Es un cruce mecánico por pasaje: no garantiza que los dos describan el mismo defecto ni le den la misma gravedad; el detalle está en cada `resultado.md`.
- Los jueces trabajaron sobre `eval/<id>/A.md`, `B.md`, `C.md` generados por `scripts/blind.py`; el orquestador abrió `.mapping.json` solo después de recibir los informes.
- Google no se pudo ejecutar con `opencode run` (Gemini 4 Hydrogen no está en `opencode models`) ni con el CLI `gemini` (retirado por Google); se usó `agy -p --model gemini-4-hydrogen-medium --dangerously-skip-permissions`, autorizado por el usuario.
- Cada juez es el mismo modelo que uno de los traductores. Con las versiones anonimizadas, el Juez Anthropic eligió como base la versión de Anthropic en 4 de 5 capítulos y el Juez OpenAI la de OpenAI en 4 de 5.
- Cumplimiento del «no leas»: en los logs de `codex exec` (traductores y jueces) no aparece ningún comando que abra carpetas vetadas ni `.mapping.json`. Los logs de `claude -p` y `agy -p` solo contienen la respuesta final, así que en ellos no se puede comprobar.
- En p01-c06 el traductor de Anthropic declaró haber consultado `aprobadas/p01-c02.md` como referencia de formato (carpeta no vetada por el encargo).
- No se aprobó ningún capítulo ni se modificó `progress.json`, `aprobadas/` ni `output/`.
