# Resultado de la evaluación a ciegas — p01-c05 (Parte I, Capítulo V)

Informe del orquestador: solo tabula lo que dijeron los jueces; no añade juicio propio sobre las traducciones.

## Configuración

| Etiqueta | Proveedor | Modelo traductor | Esfuerzo |
|---|---|---|---|
| A | Google | gemini-4-hydrogen-high | high |
| B | Anthropic | claude-sonnet-5-5 | medium |
| C | OpenAI | gpt-6.2-sol | medium |

- Juez Anthropic: `claude -p` con claude-sonnet-5-5, esfuerzo medium → `juez-anthropic.md`.
- Juez OpenAI: `codex exec` con gpt-6.2-sol, esfuerzo medium → `juez-openai.md`.

## Verificación de citas rusas

Cada cita se buscó con `grep -F` en `docs/resurreccion-tolstoi-ruso.txt` (las citas con «…» o « / » se buscaron fragmento a fragmento; se quitaron las comillas envolventes y las acotaciones del juez sin cirílico).

| Juez | Filas de error | Verificadas | Descartadas |
|---|---|---|---|
| Juez Anthropic | 32 | 32 | 0 |
| Juez OpenAI | 32 | 32 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | B | 0 | 7 | 3 | 9 | 4 | Juez Anthropic |
| OpenAI (gpt-6.2-sol) | C | 1 | 14 | 1 | 9 | 6 | — |
| Google (gemini-4-hydrogen-high) | A | 1 | 9 | 2 | 8 | 4 | Juez OpenAI |

## Anthropic — claude-sonnet-5-5 (versión B)

### Errores graves

**Juez Anthropic** (0)

Ninguno.

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | Сторожа то быстро ходили, то рысью даже, не поднимая ног от пола, но шмыгая ими, запыхавшись бегали взад и вперед с поручениями и бумагами | «Los ujieres ora caminaban deprisa, ora incluso al trote, sin levantar los pies del suelo, sino arrastrándolos, corrían sofocados de un lado a otro con recados y papeles» | «Los ujieres iban y venían jadeantes con recados y papeles, unas veces a paso rápido y otras incluso al trote, sin levantar los pies del suelo, sino arrastrándolos». | gramática española | no |
| 2 | просители | «los demandantes» | «los solicitantes». | sentido | sí |
| 13 | учителем гимназии | «profesor de gimnasio» | «profesor de un instituto de enseñanza secundaria». | sentido | sí |

### Errores menores

**Juez Anthropic** (7)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P2 | «просители или подсудимые не под стражей» | «los demandantes» (término procesal que corresponde a *истцы*) | «los solicitantes» | sentido | sí |
| P7 | «Нехлюдов пошел по указанию.» | «Nejliúdov se fue según las indicaciones.» | «Nejliúdov siguió la indicación.» | calco | sí |
| P11 | «Был один отставной в мундире» | «un militar retirado, de uniforme» | «un retirado de uniforme» | añadido | no |
| P13 | «кто познакомившись, а кто так, только догадываясь» | «y otros así, tan solo adivinando» | «y otros sin eso, tan solo adivinando» | calco | sí |
| P13 | «был теперь учителем гимназии» | «profesor de gimnasio» | «profesor de instituto clásico (*gymnasium*)», o «gimnasio» con nota | calco | sí |
| P17 | «что-то оживленно рассказывавшего… Он рассказывал про тот удивительный оборот» | «contaba… Relataba» | «contaba… Contaba» | sentido (repetición perdida) | no |
| P19 | «он всех обрывал» | «él cortaba a todos» | «él los cortaba a todos» | gramática española | no |

**Juez OpenAI** (9)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | проходили то туда, то сюда | «pasaban ya hacia aquí, ya hacia allá» | «pasaban de un lado para otro». | calco | no |
| 7 | Нехлюдов пошел по указанию | «Nejliúdov se fue según las indicaciones» | «Nejliúdov siguió la indicación». | calco | sí |
| 13 | кто познакомившись, а кто так, только догадываясь, кто — кто | «unos tras haberse presentado, y otros así, tan solo adivinando quién era quién» | «unos que ya se habían conocido y otros que solo iban adivinando quién era quién». | calco | sí |
| 13 | поспешили познакомиться с Нехлюдовым | «se apresuraron a presentarse a él» | «se apresuraron a conocerlo». | sentido | no |
| 13 | вся его жизнь не являла никаких особенных достоинств | «toda su vida no mostraba ningún mérito particular» | «en toda su vida no se veía ningún mérito particular». | calco | no |
| 13 | В числе присяжных нашелся знакомый Нехлюдова | «Entre los miembros del jurado se encontró un conocido de Nejliúdov» | «Resultó que entre los miembros del jurado había un conocido de Nejliúdov». | calco | no |
| 14 | А, и вы попали | «Ah, también le ha tocado a usted» | «¡Ah, usted también cayó!». | sentido | no |
| 17 | который умел дать делу знаменитый адвокат | «que había sabido dar al asunto un célebre abogado» | «que el célebre abogado sabía dar al asunto». | aspecto verbal | no |
| 19 | как будто он один мог знать всё по-настоящему | «como si solo él pudiera saberlo todo como es debido» | «como si solo él pudiera saberlo todo de verdad». | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P2 · «просители или подсудимые не под стражей» · sentido · **menor** | 2 · просители · sentido · **grave** |
| 2 | P7 · «Нехлюдов пошел по указанию.» · calco · **menor** | 7 · Нехлюдов пошел по указанию · calco · **menor** |
| 3 | P13 · «кто познакомившись, а кто так, только догадываясь» · calco · **menor** | 13 · кто познакомившись, а кто так, только догадываясь, кто — кто · calco · **menor** |
| 4 | P13 · «был теперь учителем гимназии» · calco · **menor** | 13 · учителем гимназии · sentido · **grave** |

## OpenAI — gpt-6.2-sol (versión C)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P13 | «своей «коммунностью»» | «su «espíritu de comuna»», sin nota (sugiere comunitarismo o afinidad con la Comuna) | «su «comunería»», con nota: del francés *commun*, «vulgar, ordinario» | sentido | sí |

**Juez OpenAI** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 13 | своей «коммунностью» | «por su “espíritu de comuna”» | «por su “ordinariez”». Una nota breve puede explicar que el ruso forma la palabra sobre el francés *commun*, «ordinario, vulgar». | sentido | sí |

### Errores menores

**Juez Anthropic** (14)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P1 | «когда Нехлюдов вошел в него» | «cuando entró Nejliúdov» | «cuando Nejliúdov entró en él» | omisión | no |
| P9, P10, P11, P13 | «комната присяжных» | «sala del jurado» | «sala de los miembros del jurado / de los jurados» | glosario | no |
| P11 | «Был один отставной в мундире» | «un hombre retirado» (puede entenderse como «apartado, solitario») | «un retirado de uniforme» | sentido | no |
| P12 | «оторвало от дела… общественного важного дела» | «ocupaciones… tarea» | «asuntos… asunto» | sentido (repetición perdida) | sí |
| P13 | «кто так, только догадываясь» | «otros apenas adivinando» | «otros solo adivinando» | sentido | sí |
| P13 | «выговаривал хорошо по-английски, по-французски и по-немецки» | «pronunciara bien en inglés, en francés y en alemán» | «pronunciara bien el inglés, el francés y el alemán» | calco | no |
| P13 | «выказываемые ему знаки уважения… выказанного ему неуважения» | «le daban… le mostraron» | «le mostraban… le mostraron» | sentido (repetición perdida) | no |
| P13, P14, P16 | «Петр Герасимович» | «Piotr Gerásimovich» (en español se lee con sonido /x/) | «Piotr Guerásimovich» | gramática española | sí |
| P13 | «был теперь учителем гимназии» | «profesor de secundaria» (se pierde el *гимназия*) | «profesor de instituto clásico (*gymnasium*)» | sentido | no |
| P13 | «своим самодовольным хохотом» | «sus carcajadas de satisfacción consigo mismo» | «su carcajada satisfecha de sí misma» | calco | no |
| P15 | «строго и уныло сказал Нехлюдов» | «serio y sombrío» | «severo y abatido» | sentido | sí |
| P16 | «еще громче хохоча, заговорил Петр Герасимович» | «dijo» | «se puso a decir» | aspecto verbal | sí |
| P17 | «около бритого высокого, представительного господина» | «bien afeitado» | «afeitado» | añadido | sí |
| P19 | «он всех обрывал» | «él cortaba a todos» | «él los cortaba a todos» | gramática española | no |

**Juez OpenAI** (9)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | не поднимая ног от пола, но шмыгая ими | «sin levantar los pies del suelo, deslizándolos» | «sin levantar los pies del suelo, sino arrastrándolos». | omisión | no |
| 12 | оторвало от дела / общественного важного дела | «había apartado a muchos de sus ocupaciones» / «una importante tarea pública» | «había apartado a muchos de sus asuntos» / «un importante asunto público». | omisión | sí |
| 13 | только догадываясь, кто — кто | «apenas adivinando quién era quién» | «solo adivinando quién era quién». | sentido | sí |
| 14 | А, и вы попали | «Ah, a usted también le tocó» | «¡Ah, usted también cayó!». | sentido | no |
| 15 | строго и уныло | «serio y sombrío» | «con severidad y abatimiento». | sentido | sí |
| 16 | еще громче хохоча, заговорил Петр Герасимович | «dijo Piotr Gerásimovich, riendo a carcajadas aún más fuertes» | «empezó a decir Piotr Gerásimovich, riendo a carcajadas aún más fuertes». | aspecto verbal | sí |
| 17 | выразив на своем лице такую печаль | «poniendo una cara de tal tristeza» | «tras adoptar una expresión de tal tristeza». | aspecto verbal | no |
| 17 | бритого | «bien afeitado» | «afeitado». | añadido | sí |
| 17 | который умел дать делу знаменитый адвокат | «que un abogado célebre había sabido darle al asunto» | «que el célebre abogado sabía dar al asunto». | aspecto verbal | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P12 · «оторвало от дела… общественного важного дела» · sentido (repetición perdida) · **menor** | 12 · оторвало от дела / общественного важного дела · omisión · **menor** |
| 2 | P13 · «кто так, только догадываясь» · sentido · **menor** | 13 · только догадываясь, кто — кто · sentido · **menor** |
| 3 | P13 · «своей «коммунностью»» · sentido · **grave** | 13 · своей «коммунностью» · sentido · **grave** |
| 4 | P15 · «строго и уныло сказал Нехлюдов» · sentido · **menor** | 15 · строго и уныло · sentido · **menor** |
| 5 | P13, P14, P16 · «Петр Герасимович» · gramática española · **menor**<br>P16 · «еще громче хохоча, заговорил Петр Герасимович» · aspecto verbal · **menor** | 16 · еще громче хохоча, заговорил Петр Герасимович · aspecto verbal · **menor** |
| 6 | P17 · «около бритого высокого, представительного господина» · añadido · **menor** | 17 · бритого · añadido · **menor** |

## Google — gemini-4-hydrogen-high (versión A)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P3–P6, P9, P14–P16, P18 | «— Где окружный суд?» | «— ¿Dónde está…» (espacio tras la raya inicial en todos los diálogos) | «—¿Dónde está…» | gramática española | sí |

**Juez OpenAI** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | Сторожа то быстро ходили, то рысью даже, не поднимая ног от пола, но шмыгая ими, запыхавшись бегали взад и вперед с поручениями и бумагами | «Los ordenanzas ya caminaban deprisa, ya incluso al trote, sin levantar los pies del suelo, sino arrastrándolos, corrían jadeantes de un lado a otro con encargos y papeles» | «Los ordenanzas iban y venían jadeantes con encargos y papeles, unas veces a paso rápido y otras incluso al trote, sin levantar los pies del suelo, sino arrastrándolos». | gramática española | no |
| 13 | учителем гимназии | «profesor de gimnasio» | «profesor de un instituto de enseñanza secundaria». | sentido | sí |

### Errores menores

**Juez Anthropic** (9)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P12 | «сознания совершения общественного важного дела» | «la conciencia de realizar un asunto público importante» | «la conciencia de estar cumpliendo un importante asunto público» | calco | no |
| P13 | «кто познакомившись, а кто так, только догадываясь» | «y otros así, solo adivinando» | «y otros sin eso, solo adivinando» | calco | sí |
| P13 | «выговаривал хорошо по-английски, по-французски и по-немецки» | «pronunciara bien en inglés, en francés y en alemán» | «pronunciara bien el inglés, el francés y el alemán» | calco | no |
| P13 | «принимал выказываемые ему знаки уважения как должное» | «aceptaba las muestras de respeto que se le manifestaban como algo debido» («como algo debido» parece depender de «manifestaban») | «aceptaba como algo debido las muestras de respeto que se le manifestaban» | calco | no |
| P13 | «был теперь учителем гимназии» | «profesor de gimnasio» (se entiende como profesor de educación física) | «profesor de instituto clásico (*gymnasium*)», o «gimnasio» con nota | calco | sí |
| P13 | «своим самодовольным хохотом» | «su carcajada autosuficiente» | «su carcajada satisfecha de sí misma» | sentido | sí |
| P13 | «своей «коммунностью»» | «su «ordinariez»» (normaliza una palabra deliberadamente rara; la nota solo lo compensa en parte) | un galicismo marcado, p. ej. «su «comunería»», con nota | sentido | no |
| P16 | «это гражданская доблесть» | «eso es virtud cívica» | «eso es valor cívico» | sentido | sí |
| P17 | «должна будет ни за что заплатить большие деньги» | «tendrá que pagar por nada mucho dinero» | «tendría que pagar sin motivo alguno mucho dinero» | calco | no |

**Juez OpenAI** (8)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3, 4, 5, 6, 9, 14, 15, 16 y 18 | — Где окружный суд? / — Какой вам? / — Я присяжный. / — Уголовное отделение. / — Здесь, сударь, здесь. / — А, и вы попали / — Я и не думал отвертываться / — Ну, это гражданская доблесть. / — Гениальный адвокат! | Espacio después de la raya de apertura en todos los turnos, por ejemplo «— ¿Dónde está el tribunal de distrito?». | Unir la raya inicial a la primera palabra, como en «—¿Dónde está el tribunal de distrito?». | gramática española | sí |
| 13 | кто познакомившись, а кто так, только догадываясь, кто — кто | «unos tras haberse conocido y otros así, solo adivinando quién era quién» | «unos que ya se habían conocido y otros que solo iban adivinando quién era quién». | calco | sí |
| 13 | вся его жизнь не являла никаких особенных достоинств | «toda su vida no mostraba ningún mérito especial» | «en toda su vida no se veía ningún mérito especial». | calco | no |
| 13 | В числе присяжных нашелся знакомый Нехлюдова | «Entre los miembros del jurado se encontró un conocido de Nejliúdov» | «Resultó que entre los miembros del jurado había un conocido de Nejliúdov». | calco | no |
| 13 | своим самодовольным хохотом | «por su carcajada autosuficiente» | «por la complacencia con que se reía a carcajadas». | sentido | sí |
| 16 | гражданская доблесть | «virtud cívica» | «valor cívico». | sentido | sí |
| 17 | выразив на своем лице такую печаль | «expresando en su rostro una tristeza tal» | «tras adoptar una expresión de tal tristeza». | aspecto verbal | no |
| 17 | который умел дать делу знаменитый адвокат | «que supo dar al asunto el célebre abogado» | «que el célebre abogado sabía dar al asunto». | aspecto verbal | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P13 · «кто познакомившись, а кто так, только догадываясь» · calco · **menor** | 13 · кто познакомившись, а кто так, только догадываясь, кто — кто · calco · **menor** |
| 2 | P13 · «был теперь учителем гимназии» · calco · **menor** | 13 · учителем гимназии · sentido · **grave** |
| 3 | P13 · «своим самодовольным хохотом» · sentido · **menor** | 13 · своим самодовольным хохотом · sentido · **menor** |
| 4 | P3–P6, P9, P14–P16, P18 · «— Где окружный суд?» · gramática española · **grave**<br>P16 · «это гражданская доблесть» · sentido · **menor** | 3, 4, 5, 6, 9, 14, 15, 16 y 18 · — Где окружный суд? / — Какой вам? / — Я присяжный. / — Уголовное отделение. / — Здесь, сударь, здесь. / — А, и вы попали / — Я и не думал отвертываться / — Ну, это гражданская доблесть. / — Гениальный адвокат! · gramática española · **menor**<br>16 · гражданская доблесть · sentido · **menor** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión B → Anthropic (claude-sonnet-5-5).
- Juez OpenAI: versión A → Google (gemini-4-hydrogen-high).
