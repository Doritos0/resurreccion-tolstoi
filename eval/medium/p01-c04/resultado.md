# Resultado de la evaluación a ciegas — p01-c04 (Parte I, Capítulo IV)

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
| Juez Anthropic | 41 | 41 | 0 |
| Juez OpenAI | 45 | 45 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | B | 1 | 10 | 2 | 11 | 5 | Juez Anthropic |
| OpenAI (gpt-6.2-sol) | A | 0 | 12 | 0 | 6 | 1 | Juez OpenAI |
| Google (gemini-4-hydrogen) | C | 2 | 16 | 3 | 23 | 14 | — |

## Anthropic — claude-sonnet-5-5 (versión B)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 17 | пролетка совсем уже беззвучно подкатилась | «su calesín […] rodaba hasta la entrada» | «su calesín […] rodó hasta la entrada» | aspecto verbal (perfectivo vertido como acción en curso) | no |

**Juez OpenAI** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | знакомый извозчик на резиновых шинах уже ожидал его | «un cochero conocido, con ruedas de goma, ya lo estaba esperando» | «Ya lo esperaba un cochero conocido con su coche de llantas de goma». Las llantas son del coche. | sentido | sí |
| 17 | подкатилась к асфальтовому подъезду суда | «rodaba hasta la entrada asfaltada del tribunal» | «Llegó rodando a la entrada asfaltada del tribunal». La llegada se presenta como un hecho consumado. | aspecto verbal | no |

### Errores menores

**Juez Anthropic** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | чувство слишком тонко развитым эстетическим чувством | «ese sentimiento por un sentido estético» | «ese sentimiento por un sentimiento estético» | sentido (repetición deliberada perdida) | sí |
| 3 | записку о том, что он благодарит | «una esquela diciendo que agradecía» | «una esquela en la que decía que agradecía» | gramática española (gerundio especificativo) | no |
| 9 | извозчик на резиновых шинах | «un cochero conocido, con ruedas de goma» | «un cochero conocido, con su coche de llantas de goma» | calco / sentido (*шины* no son las ruedas; el cochero parece tenerlas) | sí |
| 11 | и он, как в большинстве вопросов […] не мог решить его | «y él, como en la mayoría de las cuestiones» | «y, como con la mayoría de las cuestiones» | calco (pronombre redundante y régimen) | no |
| 12 | кроме приятностей домашнего очага | «además de los agrados del hogar doméstico» | «además de los placeres del hogar» | calco | sí |
| 12 | во-вторых, и главное | «en segundo lugar, y principal» | «en segundo lugar, y esto era lo principal» | calco | no |
| 12 | Это было за женитьбу вообще | «Esto era en favor del matrimonio» | «Esto estaba a favor del matrimonio» | gramática española | no |
| 13 | ценил это свойство очень высоко | «apreciaba muy altamente esa cualidad» | «tenía en muy alta estima esa cualidad» | calco | sí |
| 14 | к какой из двух вязанок | «los dos haces de heno» | «los dos haces» | añadido | sí |
| 15 | (жены предводителя) | «(la esposa del mariscal de la nobleza)» | «(la esposa del mariscal)» y aclaración en N. del T. | añadido | no |

**Juez OpenAI** (11)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | это чувство слишком тонко развитым эстетическим чувством | «ese sentimiento por un sentido estético demasiado finamente desarrollado» | «Ese sentimiento por un sentimiento estético demasiado finamente desarrollado». Se repite la misma palabra rusa. | sentido | sí |
| 5 y 7 | — Слушаю-с. / — Слушаю. | «A sus órdenes» en los dos casos | Primero «A la orden, señor» y después «A la orden». La partícula de deferencia aparece en la primera respuesta. | omisión | no |
| 6 | тут дожидаются от Корчагиных | «ahí están esperando de parte de los Korchaguin» | «Aquí está esperando alguien de parte de los Korchaguin». | sentido | no |
| 11 | нерешенный вопрос, занимавший его постоянно в последнее время: следует или не следует жениться на Корчагиной, стал перед ним | «la cuestión no resuelta que lo ocupaba constantemente en los últimos tiempos —si debía o no debía casarse con la Korcháguina— se plantó ante él» | «Se le planteó la cuestión aún sin resolver que lo ocupaba constantemente en los últimos tiempos, la de si debía o no debía casarse con la Korcháguina». | calco | no |
| 12 | приятностей домашнего очага | «los agrados del hogar doméstico» | «Los placeres del hogar». | calco | sí |
| 13 | она была породиста | «era de raza» | «Era de buena cuna». Se alude a su linaje. | calco | no |
| 13 | ценил это свойство очень высоко | «apreciaba muy altamente esa cualidad» | «Apreciaba muchísimo esa cualidad». | calco | sí |
| 13 | по его понятиям | «según los conceptos de él» | «Según él lo entendía». | calco | no |
| 14 | к какой из двух вязанок обратиться | «hacia cuál de los dos haces de heno dirigirse» | «Hacia cuál de los dos haces dirigirse». El original deja sin especificar qué contienen. | añadido | sí |
| 15 | от Марьи Васильевны | «de Maria Vasílievna» | «De María Vasílievna». | gramática española | no |
| 18 | как я всегда делаю и считаю должным | «como siempre hago y considero mi deber» | «Como siempre hago y considero que se debe hacer». El juicio recae en lo que corresponde hacer. | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · чувство слишком тонко развитым эстетическим чувством · sentido (repetición deliberada perdida) · **menor** | 1 · это чувство слишком тонко развитым эстетическим чувством · sentido · **menor** |
| 2 | 9 · извозчик на резиновых шинах · calco / sentido (*шины* no son las ruedas; el cochero parece tenerlas) · **menor** | 9 · знакомый извозчик на резиновых шинах уже ожидал его · sentido · **grave** |
| 3 | 12 · кроме приятностей домашнего очага · calco · **menor** | 12 · приятностей домашнего очага · calco · **menor** |
| 4 | 13 · ценил это свойство очень высоко · calco · **menor** | 13 · ценил это свойство очень высоко · calco · **menor** |
| 5 | 14 · к какой из двух вязанок · añadido · **menor** | 14 · к какой из двух вязанок обратиться · añadido · **menor** |

## OpenAI — gpt-6.2-sol (versión A)

### Errores graves

**Juez Anthropic** (0)

Ninguno.

**Juez OpenAI** (0)

Ninguno.

### Errores menores

**Juez Anthropic** (12)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | сознание это было очень неприятно | «le resultaba muy desagradable ser consciente de ello» | «aun así, esa conciencia era muy desagradable» | sentido (paráfrasis; se pierde el sustantivo) | no |
| 2 | Он с тяжелым чувством посмотрел | «Con pesadumbre miró» | «Con un sentimiento penoso miró» | sentido (se pierde *чувство*, repetido desde el párr. 1) | no |
| 2 | в невеселом расположении духа | «con el ánimo abatido» | «en un estado de ánimo nada alegre» | sentido (intensifica) | no |
| 9 | знакомый извозчик на резиновых шинах уже ожидал его | «lo esperaba un cochero conocido» | «ya lo esperaba» | omisión (*уже*) | sí |
| 11 | следует или не следует жениться на Корчагиной | «la Korchaguina» (también en párr. 13) | «la Korcháguina» | gramática española (la falta de tilde desplaza el acento) | no |
| 12 | семья, дети дадут смысл | «la familia y los hijos dieran sentido» | «la familia, los hijos, dieran sentido» | sentido (se pierde el asíndeton) | no |
| 13 | она была породиста | «era de buena cuna» | «era de raza» | sentido (suaviza una expresión propia de la cría de animales) | no |
| 14 | называл себя Буридановым ослом | «se llamaba el asno de Buridán» | «se llamaba a sí mismo el asno de Buridán» | gramática española (puede leerse como «su nombre era») | no |
| 15, 17 | Впрочем | «De todos modos» | «Por lo demás» | sentido (lo confunde con *Всё равно* del párr. 8) | no |
| 15 | (жены предводителя) | «(la mujer del mariscal de la nobleza)» | «(la mujer del mariscal)» y aclaración en N. del T. | añadido | no |
| 16 | И это сознание того, что он может и должен медлить решением | «Y ser consciente de que podía y debía demorar la decisión» | «Y esa conciencia de que podía y debía…» | omisión (*это*; se pierde el sustantivo) | no |
| 17 | пролетка совсем уже беззвучно подкатилась | «su coche ligero llegó» | «llegó rodando» | omisión (matiz de rodar) | no |

**Juez OpenAI** (6)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3 | Тотчас же найдя | «En cuanto encontró» | «Tras encontrar enseguida». La inmediatez corresponde al hallazgo de la citación. | sentido | no |
| 3 | пожал в стене пуговку | «oprimió un botón en la pared» | «Oprimió un botoncito en la pared». | omisión | no |
| 4 | пошлите за извозчиком | «mande buscar a un cochero» | «Mande buscar a un cochero de alquiler». | omisión | no |
| 9 | уже ожидал его | «lo esperaba» | «Ya lo esperaba». | omisión | sí |
| 15 | от Марьи Васильевны | «de Maria Vasílievna» | «De María Vasílievna». | gramática española | no |
| 17 | его пролетка | «su coche ligero» | «Su calesín». | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 9 · знакомый извозчик на резиновых шинах уже ожидал его · omisión (*уже*) · **menor** | 9 · уже ожидал его · omisión · **menor** |

## Google — gemini-4-hydrogen (versión C)

### Errores graves

**Juez Anthropic** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | через мастерскую […] развешены были этюды | «estudio» (taller) y «estudios» (bocetos): «de los estudios y de todo el estudio» | «de los estudios y de todo el taller» | sentido (confunde dos palabras y crea una repetición inexistente) | no |
| 10 | а швейцар говорит: «только вышли» | ««acaban de salir»» | ««Acaba de salir»» | sentido (plural de respeto referido solo a Nejliúdov, vertido como varias personas; además, minúscula inicial) | sí |

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | знакомый извозчик на резиновых шинах уже ожидал его | «el cochero conocido, con llantas de goma, ya lo esperaba» | «Un cochero conocido ya lo esperaba con su coche de llantas de goma». Las llantas son del coche. | sentido | sí |
| 10 | вы только уехали от князя Корчагина, — сказал извозчик, полуоборачивая свою крепкую загорелую шею в белом вороте рубахи, — и я приехал, а швейцар говорит: «только вышли». | «usted apenas acababa de irse de casa del príncipe Korchaguin […] el portero dice: “acaban de salir”» | «Usted apenas se había marchado de casa del príncipe Korchaguin […] el portero dice: “Acaba de salir”». El portero se refiere a Nejliúdov, el mismo «usted» del relato. | sentido | sí |
| 13 | очень вероятно можно бы было найти девушку | «muy probablemente habría sido posible encontrar a una joven» | «Muy probablemente se podría encontrar a una joven». Se sopesa una posibilidad todavía abierta. | aspecto verbal | sí |

### Errores menores

**Juez Anthropic** (16)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | написать ответ княжне | «a la joven princesa» (también en párr. 3) | «a la princesa» | añadido (*joven*) | sí |
| 1 | над которой он бился два года | «en el que él se había afanado» | «en el que se había afanado» | calco (pronombre redundante) | no |
| 1, 11 | в последнее время | «en el último tiempo» | «en los últimos tiempos» | calco | sí |
| 2 | с тяжелым чувством | «Con un sentimiento pesado» | «Con un sentimiento penoso» | calco | sí |
| 4–7, 10 | — Пожалуйста, пошлите за извозчиком | «— Por favor» (espacio tras la raya en todos los parlamentos) | «—Por favor» | gramática española | sí |
| 9 | извозчик на резиновых шинах | «el cochero conocido, con llantas de goma» | «el cochero conocido, con su coche de llantas de goma» | calco | sí |
| 11 | и он, как в большинстве вопросов […] не мог решить его | «y él, como en la mayoría de las cuestiones» | «y, como con la mayoría de las cuestiones» | calco | no |
| 12 | немолодым холостякам | «solterones ya no jóvenes» | «solteros ya no jóvenes» | sentido (connotación despectiva) | sí |
| 12 | страх за лишение свободы | «el temor […] por la pérdida de la libertad» | «el temor a perder la libertad» | calco | sí |
| 13 | ценил это свойство очень высоко | «apreciaba esta cualidad muy altamente» | «tenía en muy alta estima esta cualidad» | calco | sí |
| 13 | признание его высоких достоинств […] имеющую еще гораздо больше достоинств | «altas cualidades», «más cualidades» | «altos méritos», «más méritos» | sentido (confunde *достоинства* con *свойство*) | sí |
| 13 | об ее уме и верности суждения | «su inteligencia y rectitud de juicio» | «la inteligencia de ella y lo certero de su juicio» | sentido (*rectitud* sugiere cualidad moral; *su* es ambiguo) | sí |
| 13 | можно бы было найти девушку | «habría sido posible encontrar» | «se podría encontrar» | aspecto verbal / tiempo (sugiere una posibilidad ya perdida) | sí |
| 15 | я и не могу ничего предпринять | «tampoco puedo emprender nada» | «no puedo emprender nada» | sentido (*и* es enfático, no aditivo) | sí |
| 15 | (жены предводителя) | N. del T.: «En el original, *предводитель* (*predvodítel dvoriánstva*)» | transliterar solo *predvodítel* y explicar que se trata del mariscal de la nobleza | añadido (atribuye al original una palabra que no está) | sí |
| 18 | как я всегда делаю и считаю должным | «considero debido» | «considero que se debe» | calco | sí |

**Juez OpenAI** (23)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 y 3 | княжне | «a la joven princesa» | «A la princesa». El título identifica a la hija de un príncipe y deja abierta su edad. | añadido | sí |
| 1 | и этюдов и всей мастерской | «y de los estudios y de todo el estudio» | «Y de los estudios y de todo el taller». Conservar «taller» para мастерская a lo largo del párrafo distingue el lugar de los estudios pictóricos. | sentido | no |
| 1 y 11 | в последнее время | «en el último tiempo» | «En los últimos tiempos» en ambas apariciones. | calco | sí |
| 2 | с тяжелым чувством посмотрел | «Con un sentimiento pesado miró» | «Miró con pesadumbre». | calco | sí |
| 3 | пожал в стене пуговку | «apretó el botón en la pared» | «Apretó un botoncito en la pared». | omisión | no |
| 4 | пошлите за извозчиком | «mande llamar a un cochero» | «Mande llamar a un cochero de alquiler». | omisión | sí |
| 4–7 | — Пожалуйста, пошлите за извозчиком. / — Слушаю-с. / — Да скажите / — Слушаю. | «— Por favor», «— A la orden», «— Y diga», «— A la orden» | Escribir «—Por favor», «—A la orden», «—Y diga», «—A la orden», con la raya pegada a la primera palabra. | gramática española | sí |
| 6 | тут дожидаются от Корчагиных | «ahí esperan de parte de los Korchaguin» | «Aquí está esperando alguien de parte de los Korchaguin». | sentido | no |
| 9 | вышел на крыльцо | «salió a la escalinata» | «Salió al porche». El ruso designa el conjunto de la entrada exterior, incluidos los escalones si los hay. | sentido | no |
| 11 | нерешенный вопрос, занимавший его постоянно в последнее время: следует или не следует жениться на Корчагиной, стал перед ним | «la cuestión sin resolver que lo ocupaba constantemente en el último tiempo —si convenía o no convenía casarse con Korcháguina— se plantó ante él» | «Se le planteó la cuestión…» en lugar de «la cuestión… se plantó ante él». | calco | sí |
| 11 | следует или не следует жениться на Корчагиной | «si convenía o no convenía casarse con Korcháguina» | «Si debía o no debía casarse con la Korcháguina». El ruso plantea qué debe hacer. | sentido | no |
| 12 | приятностей домашнего очага | «las dulzuras del hogar doméstico» | «Los placeres del hogar». | calco | no |
| 12 | общий всем немолодым холостякам страх за лишение свободы | «el temor común a todos los solterones ya no jóvenes por la pérdida de la libertad» | «El temor a perder la libertad, común a todos los solteros que ya no son jóvenes». «Solterones» carga de desdén una descripción neutra. | sentido | sí |
| 13 | она была породиста | «ella era de buena raza» | «Era de buena cuna». Se alude a su linaje. | calco | no |
| 13 | ценил это свойство очень высоко | «apreciaba esta cualidad muy altamente» | «Apreciaba muchísimo esta cualidad». | calco | sí |
| 13 | по его понятиям | «según sus conceptos» | «Según él lo entendía». El posesivo ruso remite expresamente a Nejliúdov. | calco | no |
| 13 | его высоких достоинств / гораздо больше достоинств, чем Мисси | «sus altas cualidades» / «muchas más cualidades que Missy» | «Sus grandes méritos» / «muchos más méritos que Missy». Así se conserva la repetición de достоинство y se distingue de la «cualidad» anterior (свойство). | sentido | sí |
| 13 | об ее уме и верности суждения | «su inteligencia y rectitud de juicio» | «La inteligencia de ella y lo certero de su juicio». El ruso atribuye ambas cosas a Missy y elogia el acierto de su juicio. | sentido | sí |
| 15 | (жены предводителя) | «(la mujer del mariscal)» y una nota que da «predvodítel dvoriánstva» como forma del original | «(La mujer del mariscal de la nobleza)». Si se mantiene la nota, indicar que el original usa la forma abreviada предводитель. | sentido | sí |
| 15 | я и не могу ничего предпринять | «tampoco puedo emprender nada» | «Así que no puedo emprender nada». La partícula refuerza la conclusión que se deriva de las dos condiciones previas. | sentido | sí |
| 17 | его пролетка | «su coche ligero» | «Su calesín». | sentido | no |
| 18 | как я всегда делаю и считаю должным | «como siempre hago y considero debido» | «Como siempre hago y considero que se debe hacer». | calco | sí |
| 18 | общественную обязанность | «el deber público» | «El deber cívico». Se refiere a la obligación de Nejliúdov como ciudadano. | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · написать ответ княжне · añadido (*joven*) · **menor** | 1 y 3 · княжне · añadido · **menor** |
| 2 | 1, 11 · в последнее время · calco · **menor** | 1 y 11 · в последнее время · calco · **menor**<br>11 · нерешенный вопрос, занимавший его постоянно в последнее время: следует или не следует жениться на Корчагиной, стал перед ним · calco · **menor** |
| 3 | 2 · с тяжелым чувством · calco · **menor** | 2 · с тяжелым чувством посмотрел · calco · **menor** |
| 4 | 4–7, 10 · — Пожалуйста, пошлите за извозчиком · gramática española · **menor** | 4 · пошлите за извозчиком · omisión · **menor**<br>4–7 · — Пожалуйста, пошлите за извозчиком. / — Слушаю-с. / — Да скажите / — Слушаю. · gramática española · **menor** |
| 5 | 9 · извозчик на резиновых шинах · calco · **menor** | 9 · знакомый извозчик на резиновых шинах уже ожидал его · sentido · **grave** |
| 6 | 10 · а швейцар говорит: «только вышли» · sentido (plural de respeto referido solo a Nejliúdov, vertido como varias personas; además, minúscula inicial) · **grave** | 10 · вы только уехали от князя Корчагина, — сказал извозчик, полуоборачивая свою крепкую загорелую шею в белом вороте рубахи, — и я приехал, а швейцар говорит: «только вышли». · sentido · **grave** |
| 7 | 12 · немолодым холостякам · sentido (connotación despectiva) · **menor**<br>12 · страх за лишение свободы · calco · **menor** | 12 · общий всем немолодым холостякам страх за лишение свободы · sentido · **menor** |
| 8 | 13 · ценил это свойство очень высоко · calco · **menor** | 13 · ценил это свойство очень высоко · calco · **menor** |
| 9 | 13 · признание его высоких достоинств […] имеющую еще гораздо больше достоинств · sentido (confunde *достоинства* con *свойство*) · **menor** | 13 · его высоких достоинств / гораздо больше достоинств, чем Мисси · sentido · **menor** |
| 10 | 13 · об ее уме и верности суждения · sentido (*rectitud* sugiere cualidad moral; *su* es ambiguo) · **menor** | 13 · об ее уме и верности суждения · sentido · **menor** |
| 11 | 13 · можно бы было найти девушку · aspecto verbal / tiempo (sugiere una posibilidad ya perdida) · **menor** | 13 · очень вероятно можно бы было найти девушку · aspecto verbal · **grave** |
| 12 | 15 · я и не могу ничего предпринять · sentido (*и* es enfático, no aditivo) · **menor** | 15 · я и не могу ничего предпринять · sentido · **menor** |
| 13 | 15 · (жены предводителя) · añadido (atribuye al original una palabra que no está) · **menor** | 15 · (жены предводителя) · sentido · **menor** |
| 14 | 18 · как я всегда делаю и считаю должным · calco · **menor** | 18 · как я всегда делаю и считаю должным · calco · **menor** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión B → Anthropic (claude-sonnet-5-5).
- Juez OpenAI: versión A → OpenAI (gpt-6.2-sol).
