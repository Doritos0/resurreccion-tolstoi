# Revisión comparativa — Parte I, Capítulo I (`p01-c01`)

- **Fuente rusa:** `docs/resurreccion-tolstoi-ruso.txt` (líneas 16–54: 4 epígrafes evangélicos + 16 párrafos del Capítulo I; PSS, Tomo 32).
- **Traducciones evaluadas:**
  - **Anthropic:** `translations/anthropic/p01-c01.md` — `claude-haiku-5-5 (max)`
  - **OpenAI:** `translations/openai/p01-c01.md` — `gpt-6.1-terra (high)`
  - **Google:** `translations/google/p01-c01.md` — `gemini-4-hydrogen (high)`

---

## Tabla de evaluación

| Criterio | Anthropic (`claude-haiku-5-5 max`) | OpenAI (`gpt-6.1-terra high`) | Google (`gemini-4-hydrogen high`) |
| --- | :---: | :---: | :---: |
| **Fidelidad semántica (0–10)** | 7.5 | 9.0 | **9.5** |
| **Tiempos y aspectos verbales (0–10)** | 7.5 | 9.0 | **9.2** |
| **Adhesión al glosario (0–10)** | 9.0 | 9.5 | **9.5** |
| **Literalidad estructural y repeticiones (0–10)** | 7.0 | 8.2 | **9.3** |
| **Promedio** | **7.75** | **8.93** | **9.38** |

---

## Análisis comparativo por pasajes clave

### 1. Epígrafes evangélicos de la Parte I
- **Mat. XVIII, 21–22** (`сколько раз прощать брату моему, согрешающему против меня? ... Иисус говорит ему`):
  - **Google** conserva el infinitivo deliberativo exacto (*¿Cuántas veces perdonar...?*), el participio presente (*que peca*), el presente histórico (*le dice*) y agrega una `[N. del T.]` precisa sobre la fórmula eslava *седмижды семидесяти раз*.
  - **OpenAI** traduce muy bien, convirtiendo solo el infinitivo en futuro (*perdonaré*).
  - **Anthropic** cambia *согрешающему* a subjuntivo (*peque*), traduce *бревно* como *tronco* en vez de *viga* (Mat. VII, 3) y rompe el registro bíblico al usar *ustedes* en Juan VIII, 7.
- **Lucas VI, 40** (`но и усовершенствовавшись, будет всякий, как учитель его`):
  - **Google** (*mas aun habiéndose perfeccionado, cada uno será como su maestro*) es la más fiel; **OpenAI** agrega *discípulo* donde el ruso dice *всякий*; **Anthropic** omite *и* (*aun/incluso*).

### 2. Párrafo 1 — Apertura célebre de la novela
- **Polisíndeton** (`Веселы были и растения, и птицы, и насекомые, и дети`): solo **Google** conserva el polisíndeton intencional de Tolstói (*Alegres estaban y las plantas, y las aves, y los insectos, y los niños*).
- **Repetición de `священно и важно`** (`...не это весеннее утро... а священно и важно то, чтò они сами выдумали`): **Google** y **OpenAI** conservan ambas ocurrencias; **Anthropic** omite la segunda repetición y comete un desliz gramatical (*engañar y atormentar a sí mismos y a unos a otros*).
- **Verbo `дымили`** (`как ни дымили каменным углем и нефтью`): **Google** y **Anthropic** respetan el verbo intransitivo (*humeaban con carbón...*); **OpenAI** añade *el aire* (*llenaban el aire de humo*).

### 3. Párrafo 2 — La oficina de la cárcel de la gobernación
- **`даны умиление и радость весны`:** **Google** acierta tanto en el aspecto resultativo-presente (*les son dados*) como en el sustantivo *умиление* (*enternecimiento*), y mantiene *людям* = *hombres* (en continuidad con el párrafo 1). **Anthropic** cambia a *personas* y **OpenAI** pasa a pluscuamperfecto de subjuntivo (*hubieran sido dadas*).
- **`бумага`:** **Google** y **Anthropic** conservan *papel* (crucial para la ironía burocrática de Tolstói y su repetición en el párrafo 12); **OpenAI** suaviza a *documento*.

### 4. Párrafos 3–11 — Celda, retrato de Máslova y diálogo con la vieja
- **Repetición de `лицо`** (`В лице этом поражали, особенно на матовой бледности лица`): **Google** y **OpenAI** conservan la repetición (*rostro... rostro*); **Anthropic** sustituye por sinónimo (*semblante*), contraviniendo las reglas.
- **Concordancia temporal:** **Anthropic** introduce presentes/futuros ajenos a la secuencia pasada (*todo lo que le exijan*, *ella ya no hará nada*). **OpenAI** y **Google** mantienen correctamente la correlación (*exigieran*, *haría*).
- **`острожные коты`:** **Google** ofrece *zapatos de presidio* con una `[N. del T.]` útil y sobria explicando *коты* (*kotý*); **Anthropic** introduce *toscos* donde el original aún no usa *неуклюжие*.
- **Juego con `одно` en el diálogo:** **Google** (*una sola cosa* / *todo es uno* / *uno, y no dos*) y **OpenAI** preservan el retruécano; **Anthropic** lo pierde en la réplica de Máslova.

### 5. Párrafos 12–16 — Salida por la ciudad y cierre
- **`тифозный воздух` (párrafo 5):** **OpenAI** (*de tifus*) es más preciso que **Google** (*tifoideo*), pues *тиф* en las cárceles rusas designa el tifus exantemático.
- **`форточка` vs. `калитка` (párrafos 12 y 13):** **OpenAI** y **Anthropic** distinguen bien *ventanillas* (*форточки*) de *postigo* (*калитка*); **Google** usa *postigo* para ambos.
- **`напившийся чаю в трактире` (párrafo 14):** **OpenAI** (*había bebido cuanto té quiso*) y **Anthropic** (*había tomado té hasta saciarse*) capturan mejor el matiz perfectivo-reflexivo de *напиться* que **Google** (*había bebido té*).
- **`чуть не задела` (párrafo 16):** **OpenAI** y **Anthropic** (*casi rozó*) preservan el pretérito perfectivo estricto frente al presente coloquial *por poco roza* de **Google**.

---

## Decisión final para `aprobadas/p01-c01.md`

Se aprueba como versión base la traducción de **Google (`gemini-4-hydrogen high`)**, por ser la más fiel en semántica, polisíndeton, repeticiones tolstoianas y literalidad de los epígrafes evangélicos, incorporando **4 ajustes puntuales** detectados en el cotejo con el original y con **OpenAI (`gpt-6.1-terra high`)**:

1. Párrafo 5: `aire opresivo, de tifus` en lugar de `tifoideo` (`тифозный воздух`).
2. Párrafo 12: `ventanillas de las puertas` en lugar de `postigos de las puertas` (`форточках дверей`), reservando `postigo` para `калитка` en el párrafo 13.
3. Párrafo 14: `había bebido té hasta saciarse en la taberna` (`напившийся чаю в трактире`).
4. Párrafo 16: `casi rozó con el pie a un palomo gris azulado` (`чуть не задела ногою одного сизяка`), manteniendo el pretérito perfectivo.

### Calibración de estilo (85–90 % literalidad / 10–15 % naturalidad)
Tras adoptar el balance oficial **85–90 % literalidad / 10–15 % naturalidad**, se recalibró el Capítulo I con **Gemini 4 Hydrogen (high)** y se actualizó `aprobadas/p01-c01.md` manteniendo íntegros el significado, tiempos/aspectos, glosario, polisíndeton, repeticiones y las 4 correcciones previas (incluyendo `Mateo.` completo en los epígrafes).
