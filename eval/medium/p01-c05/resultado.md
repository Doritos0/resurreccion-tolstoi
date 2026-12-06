# Resultado de la evaluación a ciegas — p01-c05 (Parte I, Capítulo V)

Informe del orquestador: solo tabula lo que dijeron los jueces; no añade juicio propio sobre las traducciones.

## Configuración

| Etiqueta | Proveedor | Modelo traductor (esfuerzo medium) |
|---|---|---|
| A | OpenAI | gpt-6.2-sol |
| B | Anthropic | claude-sonnet-5-5 |
| C | Google | gemini-4-hydrogen |

- Juez Anthropic: `claude -p` con claude-sonnet-5-5, esfuerzo medium → `juez-anthropic.md`.
- Juez OpenAI: `codex exec` con gpt-6.2-sol, esfuerzo medium → `juez-openai.md`.

## Verificación de citas rusas

Cada cita se buscó con `grep -F` en `docs/resurreccion-tolstoi-ruso.txt` (las citas con «…» o « / » se buscaron fragmento a fragmento; se quitaron las comillas envolventes y las acotaciones del juez sin cirílico).

| Juez | Filas de error | Verificadas | Descartadas |
|---|---|---|---|
| Juez Anthropic | 29 | 29 | 0 |
| Juez OpenAI | 44 | 44 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | B | 1 | 9 | 2 | 14 | 7 | Juez Anthropic |
| OpenAI (gpt-6.2-sol) | A | 1 | 7 | 1 | 10 | 6 | Juez OpenAI |
| Google (gemini-4-hydrogen) | C | 2 | 9 | 1 | 16 | 9 | — |

## Anthropic — claude-sonnet-5-5 (versión B)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P11 | «был теперь учителем гимназии» | «era ahora profesor de gimnasio» | «maestro de liceo / de instituto (*gimnazium*)»; en español se entiende «profesor de gimnasia» | sentido | sí |

**Juez OpenAI** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | просители | «los demandantes» | «los solicitantes» | sentido | sí |
| 13 | учителем гимназии | «profesor de gimnasio» | «profesor de secundaria» | sentido | sí |

### Errores menores

**Juez Anthropic** (9)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P2 | «просители или подсудимые» | «los demandantes o los acusados» | «los solicitantes» (*demandante* es *истец*) | sentido | sí |
| P5 | «Нехлюдов пошел по указанию» | «se fue según las indicaciones» | «Nejliúdov siguió la indicación» | calco | sí |
| P7 | «— сказал он, подавая … руку, — потрудиться надо» | «—dijo, tendiéndole … —, hay que trabajar» (tras «Baklashov, del segundo gremio», queda una coma entre oraciones independientes) | «…que no apretaba—. Hay que trabajar» | gramática española | no |
| P9 | «Был один отставной в мундире» | «un militar retirado» | «un retirado, de uniforme» | añadido | sí |
| P11 | «а кто так, только догадываясь» | «y otros así, tan solo adivinando» | «y otros simplemente adivinando» | calco | sí |
| P11 | «своей «коммунностью»» | ««comunería»», con nota que da la etimología francesa como segura | «comunería» evoca a los *comuneros*; usar «comunez» y presentar la etimología como probable | sentido | sí |
| P12 | «это гражданская доблесть» | «eso es heroísmo cívico» | «eso es valor cívico» | sentido | no |
| P13 | «что-то оживленно рассказывавшего … Он рассказывал» | «que contaba algo … Relataba» | «Contaba» | sentido (repetición perdida) | no |
| P13 | «который умел дать делу» | «que había sabido dar» | «que sabía dar» | aspecto verbal | sí |

**Juez OpenAI** (14)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | то быстро ходили, то рысью даже, не поднимая ног от пола, но шмыгая ими, запыхавшись бегали взад и вперед с поручениями и бумагами | «ora caminaban deprisa, ora incluso al trote, sin levantar los pies del suelo, sino arrastrándolos, corrían sofocados de un lado a otro con recados y papeles» | «Iban y venían sin aliento con recados y papeles, unas veces andando deprisa y otras hasta al trote, sin levantar los pies del suelo, sino arrastrándolos». | calco | no |
| 2 | проходили то туда, то сюда | «pasaban ya hacia aquí, ya hacia allá» | «pasaban de acá para allá» | calco | no |
| 6 | Так бы и сказали. | «Haberlo dicho así». | «Haberlo dicho antes». | sentido | no |
| 7 | Нехлюдов пошел по указанию. | «Nejliúdov se fue según las indicaciones». | «Nejliúdov fue en la dirección indicada». | calco | sí |
| 11 | Был один отставной в мундире | «Había uno, un militar retirado, de uniforme» | «Había un hombre retirado que llevaba uniforme» | añadido | sí |
| 12 | сознания совершения общественного важного дела | «la conciencia de estar realizando un importante asunto público» | «la conciencia de estar cumpliendo una importante tarea pública» | calco | no |
| 13 | кто познакомившись, а кто так, только догадываясь, кто — кто | «unos tras haberse presentado, y otros así, tan solo adivinando quién era quién» | «unos ya presentados y otros apenas adivinando quién era quién» | calco | sí |
| 13 | поспешили познакомиться с Нехлюдовым | «se apresuraron a presentarse a él» | «se apresuraron a conocer a Nejliúdov» | sentido | no |
| 13 | В числе присяжных нашелся знакомый Нехлюдова. | «Entre los miembros del jurado se encontró un conocido de Nejliúdov». | «Entre los miembros del jurado resultó haber un conocido de Nejliúdov». | calco | no |
| 13 | своим самодовольным хохотом | «por su risotada satisfecha de sí misma» | «por la satisfacción consigo mismo que mostraba en sus carcajadas» | sentido | no |
| 13 | своей «коммунностью» | «su “comunería”» | «su “vulgaridad”», con la nota sobre el francés *commun* | calco | sí |
| 14 | А, и вы попали | «Ah, también le ha tocado a usted» | «Ah, usted también cayó» | sentido | no |
| 17 | который умел дать делу знаменитый адвокат | «que había sabido dar al asunto un célebre abogado» | «que un célebre abogado sabía darle al asunto» | aspecto verbal | sí |
| 19 | знать всё по-настоящему | «saberlo todo como es debido» | «saberlo todo de verdad» | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P2 · «просители или подсудимые» · sentido · **menor** | 2 · просители · sentido · **grave** |
| 2 | P5 · «Нехлюдов пошел по указанию» · calco · **menor** | 7 · Нехлюдов пошел по указанию. · calco · **menor** |
| 3 | P9 · «Был один отставной в мундире» · añadido · **menor** | 11 · Был один отставной в мундире · añadido · **menor** |
| 4 | P11 · «а кто так, только догадываясь» · calco · **menor** | 13 · кто познакомившись, а кто так, только догадываясь, кто — кто · calco · **menor** |
| 5 | P11 · «был теперь учителем гимназии» · sentido · **grave** | 13 · учителем гимназии · sentido · **grave** |
| 6 | P11 · «своей «коммунностью»» · sentido · **menor** | 13 · своей «коммунностью» · calco · **menor** |
| 7 | P13 · «который умел дать делу» · aspecto verbal · **menor** | 17 · который умел дать делу знаменитый адвокат · aspecto verbal · **menor** |

## OpenAI — gpt-6.2-sol (versión A)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P11 | «своей «коммунностью»» | «su «espíritu de comuna»» | neologismo sobre *commun* («vulgar»), p. ej. «su «comunez»», con nota. La etimología es interpretativa: *коммуна* permitiría la lectura de A, pero el contexto (familiaridad, carcajada, juicio de la hermana) apunta a «ordinariez» | sentido | sí |

**Juez OpenAI** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 13 | своей «коммунностью» | «su “espíritu de comuna”» | «su “vulgaridad” [N. del T.: Tolstói pone entre comillas «коммунность», voz relacionada con el francés *commun*, ‘vulgar, ordinario’.]» | sentido | sí |

### Errores menores

**Juez Anthropic** (7)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P10 | «оторвало от дела … общественного важного дела» | «de sus ocupaciones … una importante tarea pública» | «de sus asuntos … un importante asunto público» (conservar la repetición de *дело*) | sentido (repetición perdida) | sí |
| P11 | «кто так, только догадываясь» | «otros apenas adivinando» | «otros solo adivinando» (*apenas* = a duras penas) | sentido | no |
| P11 | «принимал выказываемые ему знаки уважения … от выказанного ему неуважения» | «las muestras de respeto que le daban … cuando no se las daban … la falta de respeto que le mostraron» | usar el mismo verbo: «que le mostraban … que le mostraron» | sentido (repetición perdida) | sí |
| P11 | «Петр Герасимович» (también en P12) | «Gerásimovich» | «Guerásimovich» (en español, *ge* suena /xe/) | gramática española (transliteración) | sí |
| P11 | «бывший учитель детей его сестры … был теперь учителем гимназии» | «antiguo maestro … ahora era profesor de secundaria» | «antiguo maestro … ahora era maestro de gimnasio (liceo)», sin que se lea como gimnasia, o con nota | sentido (repetición y realia) | no |
| P13 | «около бритого высокого, представительного господина» | «un señor alto, bien afeitado» | «un señor afeitado, alto» | añadido | sí |
| P13 | «удивительный оборот, который умел дать делу» | «que un abogado célebre había sabido darle» | «que … sabía dar al asunto» | aspecto verbal | sí |

**Juez OpenAI** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | не поднимая ног от пола, но шмыгая ими | «sin levantar los pies del suelo, deslizándolos» | «sin levantar los pies del suelo, sino arrastrándolos» | omisión | no |
| 8 y 9 | добродушный человек / добродушный купец | «un hombre afable» / «el afable comerciante» | «un hombre bonachón» / «el comerciante bonachón» | sentido | no |
| 12 | многих это оторвало от дела | «aquello había apartado a muchos de sus ocupaciones» | «aquello había arrancado a muchos de sus ocupaciones» | sentido | sí |
| 13 | признавал это свое превосходство и принимал выказываемые ему знаки уважения как должное и оскорблялся | «reconocía sin duda esa superioridad suya, tomaba como cosa debida las muestras de respeto que le daban y se ofendía» | «reconocía sin duda esa superioridad suya y tomaba como cosa debida las muestras de respeto que le daban y se ofendía» | omisión | sí |
| 14 | А, и вы попали | «Ah, a usted también le tocó» | «Ah, usted también cayó» | sentido | no |
| 15 | строго и уныло | «serio y sombrío» | «con severidad y abatimiento» | sentido | no |
| 16 | заговорил Петр Герасимович | «dijo Piotr Gerásimovich» | «empezó a decir Piotr Gerásimovich» | aspecto verbal | sí |
| 17 | выразив на своем лице такую печаль | «poniendo una cara de tal tristeza» | «tras poner una cara de tal tristeza» | aspecto verbal | no |
| 17 | бритого | «bien afeitado» | «afeitado» | añadido | sí |
| 17 | который умел дать делу знаменитый адвокат | «que un abogado célebre había sabido darle al asunto» | «que un abogado célebre sabía darle al asunto» | aspecto verbal | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P10 · «оторвало от дела … общественного важного дела» · sentido (repetición perdida) · **menor** | 12 · многих это оторвало от дела · sentido · **menor** |
| 2 | P11 · «принимал выказываемые ему знаки уважения … от выказанного ему неуважения» · sentido (repetición perdida) · **menor** | 13 · признавал это свое превосходство и принимал выказываемые ему знаки уважения как должное и оскорблялся · omisión · **menor** |
| 3 | P11 · «Петр Герасимович» (también en P12) · gramática española (transliteración) · **menor** | 16 · заговорил Петр Герасимович · aspecto verbal · **menor** |
| 4 | P11 · «своей «коммунностью»» · sentido · **grave** | 13 · своей «коммунностью» · sentido · **grave** |
| 5 | P13 · «около бритого высокого, представительного господина» · añadido · **menor** | 17 · бритого · añadido · **menor** |
| 6 | P13 · «удивительный оборот, который умел дать делу» · aspecto verbal · **menor** | 17 · который умел дать делу знаменитый адвокат · aspecto verbal · **menor** |

## Google — gemini-4-hydrogen (versión C)

### Errores graves

**Juez Anthropic** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P3, P4, P7, P12, P14 | «— Где окружный суд?» (y demás diálogos) | «— ¿Dónde…», con espacio tras la raya de apertura | «—¿Dónde…» (error sistemático, de arreglo mecánico) | gramática española | sí |
| P11 | «был теперь учителем гимназии» | «era ahora maestro de gimnasio» | «maestro de liceo / de instituto (*gimnazium*)»; en español se entiende «maestro de gimnasia» | sentido | sí |

**Juez OpenAI** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 13 | учителем гимназии | «maestro de gimnasio» | «profesor de secundaria» | sentido | sí |

### Errores menores

**Juez Anthropic** (9)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P4 | «Так бы и сказали» | «Haberlo dicho antes» | «Haberlo dicho así» / «Haberlo dicho» | añadido | no |
| P5 | «Нехлюдов пошел по указанию» | «fue siguiendo la indicación» | «siguió la indicación» (perfectivo, sin progresivo) | aspecto verbal | sí |
| P11 | «кто познакомившись, а кто так, только догадываясь» | «unos habiéndose presentado y otros así» | «unos ya presentados y otros simplemente adivinando» | calco | sí |
| P11 | «от самых первых поставщиков» | «de los primeros proveedores» | «de los mejores / primerísimos proveedores» | sentido | sí |
| P11 | «своим самодовольным хохотом» | «su carcajada autosuficiente» | «su carcajada satisfecha de sí misma» | calco | sí |
| P11 | «своей «коммунностью»» | ««vulgaridad»» | conservar la rareza de la palabra rusa: «comunez», con la nota | sentido | no |
| P12 | «как проголодаетесь» | «Espere a que pase hambre» | «Espere a que le entre hambre» | sentido | sí |
| P13 | «который умел дать делу» | «que había sabido dar» | «que sabía dar» | aspecto verbal | sí |
| P13 | «должна будет ни за что заплатить большие деньги» | «tendría que pagar por nada mucho dinero» | «tendría que pagar sin motivo alguno mucho dinero» | calco | sí |

**Juez OpenAI** (16)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | то быстро ходили, то рысью даже, не поднимая ног от пола, но шмыгая ими, запыхавшись бегали взад и вперед с поручениями и бумагами | «tan pronto caminaban deprisa como incluso al trote, sin levantar los pies del suelo, sino arrastrándolos, corrían sin aliento de un lado a otro con encargos y papeles» | «Iban y venían sin aliento con encargos y papeles, unas veces andando deprisa y otras hasta al trote, sin levantar los pies del suelo, sino arrastrándolos». | calco | no |
| 3–6, 9, 14–16 y 18 | — Где окружный суд? / — Какой вам? / — Я присяжный. / — Уголовное отделение. / — Здесь, сударь, здесь. / — А, и вы попали / — Я и не думал отвертываться / — Ну, это гражданская доблесть. / — Гениальный адвокат! | «— ¿Dónde está el tribunal de distrito?» (espacio tras la raya inicial en todas las intervenciones) | «—¿Dónde está el tribunal de distrito?» (raya inicial pegada al parlamento) | gramática española | sí |
| 7 | Нехлюдов пошел по указанию. | «Nejliúdov fue siguiendo la indicación». | «Nejliúdov fue en la dirección indicada». | aspecto verbal | sí |
| 12 | многих это оторвало от дела | «a muchos esto los había apartado de sus asuntos» | «aquello había arrancado a muchos de sus ocupaciones» | sentido | no |
| 12 | сознания совершения общественного важного дела | «la conciencia de realizar un asunto público importante» | «la conciencia de estar cumpliendo una importante tarea pública» | calco | no |
| 13 | кто познакомившись, а кто так, только догадываясь, кто — кто | «unos habiéndose presentado y otros así, solo adivinando quién era quién» | «unos ya presentados y otros apenas adivinando quién era quién» | calco | sí |
| 13 | поспешили познакомиться с Нехлюдовым | «se apresuraron a presentarse a Nejliúdov» | «se apresuraron a conocer a Nejliúdov» | sentido | no |
| 13 | от самых первых поставщиков этих товаров | «de los primeros proveedores de estos artículos» | «de los mejores proveedores de estos artículos» | sentido | sí |
| 13 | В числе присяжных нашелся знакомый Нехлюдова. | «Entre los jurados se encontró un conocido de Nejliúdov». | «Entre los jurados resultó haber un conocido de Nejliúdov». | calco | no |
| 13 | своим самодовольным хохотом | «por su carcajada autosuficiente» | «por la satisfacción consigo mismo que mostraba en sus carcajadas» | sentido | sí |
| 16 | гражданская доблесть | «virtud cívica» | «valor cívico» | sentido | no |
| 16 | как проголодаетесь | «a que pase hambre» | «a que le entre hambre» | aspecto verbal | sí |
| 16 | не то запоете! | «¡ya cantará otra cosa!» | «¡ya cantará de otro modo!» | calco | no |
| 17 | выразив на своем лице такую печаль | «expresando en su rostro una tristeza tal» | «tras mostrar en su rostro una tristeza tal» | aspecto verbal | no |
| 17 | который умел дать делу знаменитый адвокат | «que había sabido dar al asunto el célebre abogado» | «que el célebre abogado sabía darle al asunto» | aspecto verbal | sí |
| 17 | должна будет ни за что заплатить большие деньги противной стороне | «tendría que pagar por nada mucho dinero a la parte contraria» | «tendría que pagar mucho dinero a la parte contraria sin motivo alguno» | calco | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P3, P4, P7, P12, P14 · «— Где окружный суд?» (y demás diálogos) · gramática española · **grave** | 3–6, 9, 14–16 y 18 · — Где окружный суд? / — Какой вам? / — Я присяжный. / — Уголовное отделение. / — Здесь, сударь, здесь. / — А, и вы попали / — Я и не думал отвертываться / — Ну, это гражданская доблесть. / — Гениальный адвокат! · gramática española · **menor** |
| 2 | P5 · «Нехлюдов пошел по указанию» · aspecto verbal · **menor** | 7 · Нехлюдов пошел по указанию. · aspecto verbal · **menor** |
| 3 | P11 · «кто познакомившись, а кто так, только догадываясь» · calco · **menor** | 13 · кто познакомившись, а кто так, только догадываясь, кто — кто · calco · **menor** |
| 4 | P11 · «от самых первых поставщиков» · sentido · **menor** | 13 · от самых первых поставщиков этих товаров · sentido · **menor** |
| 5 | P11 · «был теперь учителем гимназии» · sentido · **grave** | 13 · учителем гимназии · sentido · **grave** |
| 6 | P11 · «своим самодовольным хохотом» · calco · **menor** | 13 · своим самодовольным хохотом · sentido · **menor** |
| 7 | P12 · «как проголодаетесь» · sentido · **menor** | 16 · как проголодаетесь · aspecto verbal · **menor** |
| 8 | P13 · «который умел дать делу» · aspecto verbal · **menor** | 17 · который умел дать делу знаменитый адвокат · aspecto verbal · **menor** |
| 9 | P13 · «должна будет ни за что заплатить большие деньги» · calco · **menor** | 17 · должна будет ни за что заплатить большие деньги противной стороне · calco · **menor** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión B → Anthropic (claude-sonnet-5-5).
- Juez OpenAI: versión A → OpenAI (gpt-6.2-sol).
