# Auditoría cada 10 capítulos

En los capítulos cuyo número es múltiplo de 10, un segundo juez (`gemini-4-hydrogen-high`, `agy -p`) aplica `rules/protocolo-juez-unico.md` sobre `translations/openai/<id>.md` y guarda `eval/<id>/juez-google.md`. Aquí se anotan solo los **errores graves que encontró y que el juez Anthropic no señaló** (cruce por solapamiento de la cita rusa). «Aplicado» indica si la corrección pasó a `aprobadas/<id>.md`; solo se aplica si la cita rusa existe en `docs/resurreccion-tolstoi-ruso.txt` (`grep -F`).

| Capítulo | Párrafo | Cita rusa | Lo que decía la versión | Corrección del juez Google | Tipo | Cita verificada | Aplicado |
|---|---|---|---|---|---|---|---|
| p01-c10 | 8 | что они приобретены вместе с ним | que lo había ganado junto con él | que había sido adquirido junto con él | sentido (sujeto ambiguo) | sí | sí |

## Resumen por capítulo auditado

| Capítulo | Filas del juez Google | Graves | Graves que el juez Anthropic no vio |
|---|---|---|---|
| p01-c10 | 5 | 2 | 1 |
