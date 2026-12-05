# Revisión comparativa — Parte I, Capítulo II (`p01-c02`)

- **Fuente rusa:** `docs/resurreccion-tolstoi-ruso.txt` (líneas 57–91: 17 párrafos del Capítulo II; PSS, Tomo 32).
- **Traducciones evaluadas:**
  - **Anthropic:** `translations/anthropic/p01-c02.md` — `claude-sonnet-5-5 (medium)`
  - **OpenAI:** `translations/openai/p01-c02.md` — `gpt-6.2-sol (medium)`
  - **Google:** `translations/google/p01-c02.md` — `gemini-4-hydrogen (high)`

---

## Tabla de evaluación

| Criterio | Anthropic (`claude-sonnet-5-5 medium`) | OpenAI (`gpt-6.2-sol medium`) | Google (`gemini-4-hydrogen high`) |
| --- | :---: | :---: | :---: |
| **Fidelidad semántica (0–10)** | 9.0 | 8.7 | **9.6** |
| **Tiempos y aspectos verbales (0–10)** | 9.0 | 8.8 | **9.6** |
| **Adhesión al glosario (0–10)** | 9.5 | 9.2 | **9.5** |
| **Literalidad estructural y repeticiones (0–10)** | 9.0 | 8.2 | **9.4** |
| **Promedio** | **9.13** | **8.73** | **9.53** |

---

## Análisis comparativo por pasajes clave

### 1. Léxico y precisión semántica
- **`жарила, молола, подавала кофе` (párrafo 4):** **Google** acierta con *tostaba, molía, servía el café*. **Anthropic** pone *asaba* y **OpenAI** *freía*, menos propios del café.
- **`на пухлых голых руках` (párrafo 10):** **Google** (*regordetes brazos desnudos*) y **Anthropic** (*brazos rollizos y desnudos*) captan correctamente que los brazaletes van en los brazos; **OpenAI** traduce *manos rollizas y desnudas*.
- **`В третьем, четвертом часу` (párrafo 16):** **Google** (*Pasadas las dos o las tres*) y **Anthropic** (*Pasadas las dos, pasadas las tres*) traducen exactamente el sistema horario ruso; **OpenAI** simplifica a *Entre las dos y las cuatro*.
- **`с убийцами и воровками` (párrafo 17):** **Google** y **OpenAI** aciertan con *asesinas y ladronas* (cárcel de mujeres, siendo *убийца* de género común en ruso); **Anthropic** traduce *asesinos y ladronas*.

### 2. Tiempos y aspectos verbales
- **Oposición `жила` (párrafo 6) vs. `прожила` (párrafo 17):** Solo **Google** mantiene el contraste aspectual exacto (*Así vivía ella hasta los 16 años* vs. *Así vivió Máslova siete años*). **Anthropic** y **OpenAI** neutralizan ambos en *vivió*.
- **Iterativo `бивала` (párrafo 4):** Los tres lo resuelven bien (**Google**: *solía pegar*, **Anthropic**: *a veces pegaba*, **OpenAI**: *le pegaba de vez en cuando*).
- **Participio imperfectivo `принимавшая` (párrafo 8):** **Google** (*que asistía*) conserva el valor imperfectivo; **Anthropic** y **OpenAI** pasan a pluscuamperfecto (*había asistido*).

### 3. Glosario y repeticiones tolstoianas
- **`каторжную жизнь` / `в эту каторгу` (párrafo 11):** Los tres respetan estrictamente el glosario (*trabajos forzados*).
- **`вели на суд` (párrafo 17):** **Google** (*la conducían a juicio*) y **OpenAI** (*la llevaban a juicio*) eligen *juicio* (proceso/acto) frente a *tribunal* de **Anthropic**; ambos son admisibles según glosario, resultando *juicio* especialmente preciso aquí tras *después de seis meses en la cárcel*.
- **Repetición de `преступление` (párrafos 15–16):** **Google** y **Anthropic** mantienen de forma coherente *transgresión / transgresiones* en las tres ocurrencias; **OpenAI** cambia de *transgresión* a *delito / delitos*.
- **Polisíndeton `и... и...`** (párrafos 14 y 16): **Google** conserva íntegramente tanto *y de su seductor, y del dependiente, y de todas las personas* como *y en verano y en invierno, y en días laborables y en fiestas*.

### 4. Realia y notas del traductor
- **Google** y **Anthropic** aportan notas breves, precisas y útiles sobre los diminutivos (*Katka / Kátenka / Katiusha*), *stanovói*, *billete amarillo* y la escala Réaumur de los *treinta grados* (37,5 °C).

---

## Decisión final para `aprobadas/p01-c02.md`

Se aprueba como base la traducción de **Google (`gemini-4-hydrogen high`)**, incorporando **3 ajustes mínimos**:
1. Párrafo 11: eliminar el *Pero* inicial en `Приказчик же...` → `El dependiente, por su parte, que había prometido casarse...` (más fiel a la partícula rusa *же*).
2. Párrafo 14: unificar la transliteración `Китаевой` → `Kitáieva` (en línea con `Máslova`, `Katiusha`).
3. Párrafo 16: `с вечера и до рассвета` → `desde el anochecer y hasta el amanecer`, conservando la conjunción *и*.

### Calibración de estilo (85–90 % literalidad / 10–15 % naturalidad)
Tras cotejo de lectura en paralelo, se adoptó oficialmente el balance **85–90 % literalidad / 10–15 % naturalidad** en `rules/reglas-traduccion.md` y se aplicó a `aprobadas/p01-c02.md` (conservando íntegramente semántica, tiempos/aspectos, glosario y repeticiones, y suavizando calcos sintácticos del ruso como pronombres sujeto redundantes y gerundios compuestos).
