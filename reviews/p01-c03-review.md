# Revisión comparativa — Parte I, Capítulo III (`p01-c03`)

- **Fuente rusa:** `docs/resurreccion-tolstoi-ruso.txt` (líneas 94–147: 26 párrafos del Capítulo III + notas `[1]`–`[3]` en líneas 8187–8189; PSS, Tomo 32).
- **Modalidad aplicada:** Balance oficial **85–90 % literalidad / 10–15 % naturalidad**.
- **Traducciones evaluadas:**
  - **Anthropic:** `translations/anthropic/p01-c03.md` — `claude-sonnet-5-5 (medium)`
  - **OpenAI:** `translations/openai/p01-c03.md` — `gpt-6.2-sol (medium)`
  - **Google:** `translations/google/p01-c03.md` — `gemini-4-hydrogen (high)`

---

## Tabla de evaluación

| Criterio | Anthropic (`claude-sonnet-5-5 medium`) | OpenAI (`gpt-6.2-sol medium`) | Google (`gemini-4-hydrogen high`) |
| --- | :---: | :---: | :---: |
| **Fidelidad semántica (0–10)** | 9.2 | 9.1 | **9.4** |
| **Tiempos y aspectos verbales (0–10)** | 8.7 | **9.5** | 9.2 |
| **Adhesión al glosario y realia (0–10)** | **9.5** | 8.8 | 9.4 |
| **Literalidad estructural y balance 85–90/10–15 (0–10)** | 9.0 | 9.4 | **9.4** |
| **Promedio** | **9.10** | **9.20** | **9.35** |

---

## Análisis comparativo por pasajes clave

### 1. Tiempos y aspectos verbales
- **Presente y futuro en estilo indirecto (`предстоит`, `теперь предлагает`, `вышлются`):** **Google** (*le aguarda hacer hoy*, *ahora se lo propone*, *Este dinero se enviará*) y **OpenAI** (*le toca hacer hoy*, *ahora se lo propone*, *Ese dinero se enviará*) preservan exactamente los cambios temporales de Tolstói. **Anthropic** los nivela al pasado/condicional (*tenía que hacer*, *proponía*, *se enviaría*).
- **Imperfectivos narrativos (`не мог разорвать`, `бегал искать ее`, `писал сочинение`):** **Anthropic** (*no podía romper*, *corría a buscarla*, *escribía*) y **OpenAI** (*no podía romper*, *anduvo corriendo en su busca*, *escribía*) capturan mejor el aspecto imperfectivo/indeterminado que **Google** (*no pudo romper*, *corrió*, *escribió*).

### 2. Terminología, transliteración y realia
- **Transliteración de `Корчагина`:** **Anthropic** (*Korcháguina*) y **OpenAI** (*Korchaguina*) aciertan con la grafía española `gu`; **Google** escribió *Korchágina* (que en español suena con *j*), lo que se corrige en la versión aprobada.
- **Distinción `княгиня` / `княжна` (párrafo 9):** **Google** (*de la princesa madre, sea de la princesa hija* + `[N. del T.]`) y **OpenAI** (*de la princesa madre o de la joven princesa*) son más precisas que *princesita* de **Anthropic**.
- **Notas culturales (`kalach`, `predvodítel`, `zemstvo`, `desiatina`, `servir`):** **Anthropic** y **Google** ofrecen notas sobrias y útiles para la lectura de cotejo; **OpenAI** las omite salvo en las frases francesas.

### 3. Frases en francés (`[1]`, `[2]`, `[3]`) y repeticiones
- Los tres modelos conservan en cursiva las tres expresiones francesas seguidas de `[N. del T.: ...]` acorde a las notas del Tomo 32, así como las repeticiones deliberadas de Tolstói (*la sonrisa de Agrafena Petrovna*, *agradable y desagradable*, *asamblea del zemstvo*, el doble `выплыла` y el contraste *«Social statics»* / *«Estática social»*).

---

## Decisión final para `aprobadas/p01-c03.md`

Se aprueba como base la traducción de **Google (`gemini-4-hydrogen high`)**, incorporando **5 ajustes puntuales** del cotejo con **OpenAI** y **Anthropic**:
1. Corregir la transliteración `Korchágina` / `Korchaguin` → **`Korcháguina`** / **`Korcháguin`** en todo el capítulo.
2. Párrafo 5: añadir nota breve `[N. del T.]` para *kalach* (*калач*, pan blanco de trigo en forma de candado).
3. Párrafo 20: `no pudo romper` → **`no podía romper`** (imperfectivo durativo `не мог`).
4. Párrafo 23: `corrió a buscarla` → **`corría a buscarla`** (verbo indeterminado imperfectivo `бегал`).
5. Párrafos 24–25: `no solo escribió` → **`no solo escribía`** (`писал`), y `no tenía ningunos medios` → **`no tenía ningún medio`**.
