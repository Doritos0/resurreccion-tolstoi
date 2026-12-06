# Reglas detalladas de traducción

Estas reglas rigen todas las traducciones y revisiones de *Resurrección* (*Воскресение*) de Lev Tolstói en este proyecto.

## 1. Jerarquía de prioridades (Balance 85–90 % literalidad / 10–15 % naturalidad)

El objetivo es una traducción **fiel y legible** en español neutro, con un equilibrio aproximado de **85–90 % literalidad** y **10–15 % naturalidad sintáctica**:

1. **Exactitud semántica (no negociable):** Qué dice exactamente el texto ruso, sin omitir matices, sin suavizar expresiones duras ni añadir interpretaciones ajenas.
2. **Tiempos y aspectos verbales (no negociable):** Respetar el tiempo, el aspecto (imperfectivo vs. perfectivo, iterativos) y el presente gnómico/histórico del verbo ruso.
3. **Repeticiones deliberadas y glosario (no negociable):** Conservar las repeticiones léxicas y el polisíndeton intencional de Tolstói, así como el glosario de `rules/glosario.md`.
4. **Naturalidad sobria en español (10–15 %):** Evitar calcos sintácticos del ruso que en español suenan artificiales aunque en ruso sean neutros:
   - Suprimir pronombres sujeto repetitivos (*ella... ella...*, *él...*) cuando el español ya marca el sujeto en el verbo.
   - Evitar calcos rígidos de orden o giro (*sucedió así que* → *sucedió que*; hipérbaton forzado como *vestidos podía encargarse los que solamente deseara* → *podía encargarse los vestidos que deseara*).
   - Preferir *tras + infinitivo* o *al + infinitivo* frente a gerundios compuestos pesados (*habiendo aguardado*, *habiéndose enterado*), preservando exactamente la anterioridad o simultaneidad.
   - Adaptar pasivas reflejas rusas (*ведется*) a voz activa natural cuando la pasiva perifrástica (*es llevada por*) resulte forzada.
   - **Nunca** sacrificar significado, aspectos verbales ni repeticiones de Tolstói en aras del adorno literario o la paráfrasis.

## 2. Tiempos y aspectos verbales

- **Pasado imperfectivo ruso** (*говорил*, *думал*, *смотрел*): traducir preferentemente con **pretérito imperfecto** (*hablaba*, *pensaba*, *miraba*) cuando indique duración, estado o hábito, evitando convertirlo en pretérito indefinido por mera preferencia estilística.
  - **Excepción:** Un imperfectivo ruso con duración cerrada (до + fecha/edad, N лет, всю жизнь, прожил) se traduce con pretérito indefinido (Так жила она до 16-ти лет → Así vivió hasta los 16 años). El aspecto ruso no equivale mecánicamente al imperfecto español.
- **Pasado perfectivo ruso** (*сказал*, *подумал*, *посмотрел*): traducir con **pretérito perfecto simple / indefinido** (*dijo*, *pensó*, *miró*), o pretérito pluscuamperfecto solo cuando la anterioridad lógica en español sea estrictamente necesaria.
- **Presente narrativo / gnómico:** Mantener el presente cuando Tolstói cambia al presente para expresar verdades morales o descripciones inmediatas.
- **Participios y gerundios rusos:** Mantener su valor temporal y causal (simultaneidad vs. anterioridad). Si un participio ruso debe desdoblarse en oración subordinada en español por gramática, conservar exactamente su agente y tiempo verbal.

## 3. Repeticiones y estilo de Tolstói

- Tolstói repite deliberadamente palabras clave en una misma oración o párrafo (por ejemplo: *люди*, *жизнь*, *бог*, *суд*, *дело*). **No sustituir por sinónimos** para «evitar cacofonías».
- Conservar el orden de las cláusulas y la acumulación de subordinadas siempre que siga siendo gramaticalmente legible en español.

## 4. Glosario obligatorio

Todas las traducciones deben aplicar estrictamente las equivalencias de [`rules/glosario.md`](glosario.md). Si un contexto exige apartarse momentáneamente de la traducción preferente, debe justificarse en una nota breve `[N. del T.: ...]`.

## 5. Nombres propios, patronímicos y realia

- **Nombres y patronímicos:** Transliterar al español de forma consistente y conservar los patronímicos rusos completos (ej.: *Dmitri Ivánovich Nejliúdov*, *Ekaterina Mijáilovna Máslova* / *Katiusha*).
- **Títulos y rangos:** Conservar los rangos, cargos y divisiones administrativas rusas con su equivalencia literal o transliteración explicada (ej.: *губерния* → *gobernación*, *верста* → *versta*, *аршин* → *arshín*, *рубль* → *rublo*, *копейка* → *kópek*).
- **Frases en francés u otros idiomas:** En la edición crítica (Tomo 32), Tolstói incluye diálogos o expresiones en francés tal como hablaban los aristócratas rusos. Mantener la frase original en francés en cursiva seguida de la traducción literal al español entre corchetes o en nota al pie, respetando las notas del Tomo 32.

## 6. Puntuación y párrafos

- Respetar estrictamente la **división de párrafos** de `docs/resurreccion-tolstoi-ruso.txt` (relación 1:1 para facilitar la comparación línea por línea).
- Usar raya de diálogo (`—`) al estilo español, manteniendo los incisos narrativos en su posición original.

## 7. Formato de cada archivo traducido

Cada archivo en `translations/<proveedor>/pXX-cYY.md` y `aprobadas/pXX-cYY.md` debe comenzar con metadatos YAML:

```markdown
---
part: 1
chapter: 1
roman: "I"
provider: "anthropic" # anthropic | openai | google | aprobada
model: "nombre-del-modelo"
date: "YYYY-MM-DD"
source: "PSS Vol. 32 (tolstoy.ru)"
---

# Parte I — Capítulo I

[Texto traducido párrafo por párrafo...]
```

## 8. Criterios de revisión (`reviews/`)

Cada revisión en `reviews/pXX-cYY-review.md` evaluará cada traducción propuesta sobre:
1. **Fidelidad semántica (0–10):** Sin omisiones, añadidos ni suavizaciones.
2. **Tiempos y aspectos verbales (0–10):** Correspondencia exacta con el ruso.
3. **Adhesión al glosario (0–10):** Uso exacto de `rules/glosario.md`.
4. **Literalidad estructural (0–10):** Conservación de repeticiones y sintaxis.
5. **Decisiones de síntesis:** Lista de pasajes conflictivos y elección final justificada para `aprobadas/pXX-cYY.md`.
