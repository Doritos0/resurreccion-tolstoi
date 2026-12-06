# Resultado de la evaluación a ciegas — p01-c04 (Parte I, Capítulo IV)

Informe del orquestador: solo tabula lo que dijeron los jueces; no añade juicio propio sobre las traducciones.

## Configuración

| Etiqueta | Proveedor | Modelo traductor | Esfuerzo |
|---|---|---|---|
| A | Anthropic | claude-sonnet-5-5 | medium |
| B | Google | gemini-4-hydrogen-high | high |
| C | OpenAI | gpt-6.2-sol | medium |

- Juez Anthropic: `claude -p` con claude-sonnet-5-5, esfuerzo medium → `juez-anthropic.md`.
- Juez OpenAI: `codex exec` con gpt-6.2-sol, esfuerzo medium → `juez-openai.md`.

## Verificación de citas rusas

Cada cita se buscó con `grep -F` en `docs/resurreccion-tolstoi-ruso.txt` (las citas con «…» o « / » se buscaron fragmento a fragmento; se quitaron las comillas envolventes y las acotaciones del juez sin cirílico).

| Juez | Filas de error | Verificadas | Descartadas |
|---|---|---|---|
| Juez Anthropic | 40 | 40 | 0 |
| Juez OpenAI | 41 | 41 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | A | 1 | 10 | 2 | 10 | 7 | Juez Anthropic |
| OpenAI (gpt-6.2-sol) | C | 0 | 13 | 1 | 12 | 6 | Juez OpenAI |
| Google (gemini-4-hydrogen-high) | B | 1 | 15 | 1 | 15 | 9 | — |

## Anthropic — claude-sonnet-5-5 (versión A)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 17 | когда его пролетка совсем уже беззвучно подкатилась к асфальтовому подъезду суда | «cuando su calesín […] rodaba hasta la entrada» (perfectivo vertido como acción en curso) | «cuando su calesín […] llegó rodando hasta la entrada» | aspecto verbal | sí |

**Juez OpenAI** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 15 | `Марьи Васильевны` | «Maria Vasílievna» | «María Vasílievna», con la tilde del nombre en español. | gramática española | sí |
| 17 | `подкатилась к асфальтовому подъезду суда` | «rodaba hasta la entrada asfaltada del tribunal» | «llegó rodando a la entrada asfaltada del tribunal». El verbo ruso presenta la llegada como consumada. | aspecto verbal | sí |

### Errores menores

**Juez Anthropic** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | Он объяснял это чувство | «Él explicaba ese sentimiento» | «Explicaba ese sentimiento» | calco | sí |
| 1 | слишком тонко развитым эстетическим чувством | «un sentido estético» (rompe la repetición чувство… чувство… чувством) | «un sentimiento estético demasiado finamente desarrollado» | sentido | sí |
| 9 | извозчик на резиновых шинах | «un cochero conocido, con ruedas de goma» (parece que las ruedas son del cochero; шины son llantas) | «un cochero conocido, con su coche de llantas de goma» | calco | sí |
| 11 | следует или не следует жениться на Корчагиной | «la Korcháguina», frente a «los Korchaguin» | Unificar la acentuación: «Korcháguin / Korcháguina» | gramática española | no |
| 12 | кроме приятностей домашнего очага | «los agrados del hogar doméstico» | «lo agradable del hogar» | calco | sí |
| 13 | Гордость его не мирилась с тем, чтобы | «Su orgullo no se avenía con que» | «no se avenía a que» | gramática española | no |
| 14 | к какой из двух вязанок обратиться | «los dos haces de heno» | «los dos haces» | añadido | sí |
| 15 | от Марьи Васильевны | «Maria Vasílievna» | «María Vasílievna» | gramática española | sí |
| 15 | (жены предводителя) | «(la esposa del mariscal de la nobleza)» | «(la esposa del mariscal)», con la aclaración en N. del T. | añadido | no |
| 18 | как я всегда делаю и считаю должным | «como siempre hago y considero mi deber» | «como siempre hago y considero debido hacer» | sentido | sí |

**Juez OpenAI** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1, 3 | `княжне` | «a la princesa» | «a la joven princesa». *Княжна* designa a la hija soltera de un príncipe y la distingue de la princesa casada. | sentido | no |
| 1 | `это чувство слишком тонко развитым эстетическим чувством` | «ese sentimiento por un sentido estético demasiado finamente desarrollado» | «ese sentimiento por un sentimiento estético demasiado finamente desarrollado», con la repetición de *чувство*. | omisión | sí |
| 5, 7 | `Слушаю-с.` / `Слушаю.` | «A sus órdenes» en ambas réplicas | «A sus órdenes, señor» en la primera y «A sus órdenes» en la segunda. El enclítico de deferencia *-с* aparece solo en la primera. | omisión | no |
| 9 | `извозчик на резиновых шинах` | «un cochero conocido, con ruedas de goma» | «un cochero conocido en un coche con cubiertas de goma». Las cubiertas son de goma y pertenecen al coche. | calco | sí |
| 11 | `стал перед ним` | «se plantó ante él» | «se le planteó». «Se plantó» añade un matiz de brusquedad. | sentido | no |
| 12 | `кроме приятностей домашнего очага` | «además de los agrados del hogar doméstico» | «además de los placeres del hogar». | calco | sí |
| 12 | `что семья, дети дадут смысл` | «que la familia, los hijos, darían sentido» | «que la familia, los hijos darían sentido». El original enumera dos elementos y la segunda coma convierte «los hijos» en inciso. | gramática española | no |
| 13 | `ценил это свойство очень высоко` | «apreciaba muy altamente esa cualidad» | «apreciaba mucho esa cualidad». | calco | no |
| 14 | `к какой из двух вязанок` | «hacia cuál de los dos haces de heno» | «hacia cuál de los dos haces». El original deja implícito el contenido de los haces. | añadido | sí |
| 18 | `как я всегда делаю и считаю должным` | «como siempre hago y considero mi deber» | «como siempre hago y considero que se debe hacer». El inciso expresa que juzga debido cumplir la obligación. | sentido | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · Он объяснял это чувство · calco · **menor**<br>1 · слишком тонко развитым эстетическим чувством · sentido · **menor** | 1 · `это чувство слишком тонко развитым эстетическим чувством` · omisión · **menor** |
| 2 | 9 · извозчик на резиновых шинах · calco · **menor** | 9 · `извозчик на резиновых шинах` · calco · **menor** |
| 3 | 12 · кроме приятностей домашнего очага · calco · **menor** | 12 · `кроме приятностей домашнего очага` · calco · **menor** |
| 4 | 14 · к какой из двух вязанок обратиться · añadido · **menor** | 14 · `к какой из двух вязанок` · añadido · **menor** |
| 5 | 15 · от Марьи Васильевны · gramática española · **menor** | 15 · `Марьи Васильевны` · gramática española · **grave** |
| 6 | 17 · когда его пролетка совсем уже беззвучно подкатилась к асфальтовому подъезду суда · aspecto verbal · **grave** | 17 · `подкатилась к асфальтовому подъезду суда` · aspecto verbal · **grave** |
| 7 | 18 · как я всегда делаю и считаю должным · sentido · **menor** | 18 · `как я всегда делаю и считаю должным` · sentido · **menor** |

## OpenAI — gpt-6.2-sol (versión C)

### Errores graves

**Juez Anthropic** (0)

Ninguno.

**Juez OpenAI** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 15 | `Марьи Васильевны` | «Maria Vasílievna» | «María Vasílievna», con la tilde del nombre en español. | gramática española | sí |

### Errores menores

**Juez Anthropic** (13)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | слишком тонко развитым эстетическим чувством | «un sentimiento estético demasiado refinado» (falta развитым) | «un sentimiento estético demasiado finamente desarrollado» | omisión | sí |
| 1, 16 | сознание это было очень неприятно / И это сознание того, что | «ser consciente de ello» / «ser consciente de que» (se pierde el sustantivo repetido y, en el párr. 16, это) | «esa conciencia era muy desagradable» / «Y esa conciencia de que» | sentido | no |
| 2 | Он с тяжелым чувством посмотрел | «Con pesadumbre miró» (se pierde la repetición de чувство) | «Miró con un sentimiento penoso» | omisión | no |
| 2 | в невеселом расположении духа | «con el ánimo abatido» | «en un estado de ánimo poco alegre» | sentido | sí |
| 3 | Тотчас же найдя в ящике | «En cuanto encontró» | «Tras encontrar enseguida» | sentido | sí |
| 3 | пожал в стене пуговку | «oprimió un botón» | «oprimió un botoncito» | omisión | sí |
| 9 | уже ожидал его | «lo esperaba» (el «ya» de «ya vestido» no traduce este уже) | «ya lo esperaba» | omisión | sí |
| 11 | никак, ни в ту ни в другую сторону, не мог решить его | «no lograba de ningún modo resolverla» | «de ningún modo […] podía resolverla» | sentido | no |
| 12 | семья, дети дадут смысл | «la familia y los hijos» | «la familia, los hijos» | añadido | no |
| 15 | от Марьи Васильевны | «Maria Vasílievna» | «María Vasílievna» | gramática española | sí |
| 15 | (жены предводителя) | «(la mujer del mariscal de la nobleza)» | «(la mujer del mariscal)», con la aclaración en N. del T. | añadido | no |
| 15, 17 | Впрочем | «De todos modos» (la misma fórmula que para Всё равно del párr. 8) | «Por lo demás» | sentido | no |
| 17 | пролетка […] подкатилась | «su coche ligero llegó» (se pierde el rodar) | «su coche ligero llegó rodando» | omisión | no |

**Juez OpenAI** (12)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1, 3 | `княжне` | «a la princesa» | «a la joven princesa». *Княжна* designa a la hija soltera de un príncipe y la distingue de la princesa casada. | sentido | no |
| 1 | `слишком тонко развитым эстетическим чувством` | «un sentimiento estético demasiado refinado» | «un sentimiento estético demasiado finamente desarrollado». Tolstói caracteriza cómo se ha desarrollado la sensibilidad. | sentido | sí |
| 2 | `в невеселом расположении духа` | «con el ánimo abatido» | «con el ánimo poco alegre». «Abatido» intensifica el estado de ánimo. | sentido | sí |
| 3 | `Тотчас же найдя` | «En cuanto encontró» | «Tras encontrar enseguida». La inmediatez califica el hallazgo de la citación. | omisión | sí |
| 3 | `постарается приехать к обеду` | «procuraría ir a comer» | «procuraría llegar a la hora de la comida». El ruso indica cuándo procuraría llegar. | omisión | no |
| 3 | `пожал в стене пуговку` | «oprimió un botón en la pared» | «oprimió un botoncito en la pared», con el diminutivo de *пуговку*. | omisión | sí |
| 4 | `извозчиком` | «un cochero» | «un cochero de punto». Se trata de un cochero que presta servicio por tarifa. | omisión | no |
| 9 | `уже ожидал его` | «lo esperaba» | «ya lo esperaba», con la anterioridad explícita de *уже*. | omisión | sí |
| 11, 13 | `Корчагиной` / `Корчагину` | «Korchaguina» | «Korcháguina». La tilde conserva el acento del apellido ruso. | gramática española | no |
| 13 | `она была породиста` | «era de buena cuna» | «era de buena estirpe» o «era de raza». *Породиста* aplica a la mujer el vocabulario del linaje animal. | sentido | no |
| 13 | `во-вторых, еще то` | «y, en segundo lugar, que» | «en segundo lugar, además, que», con el refuerzo de *еще*. | omisión | no |
| 17 | `его пролетка совсем уже беззвучно подкатилась` | «su coche ligero llegó, ya sin hacer el menor ruido» | «su calesín llegó rodando, ya sin hacer el menor ruido». *Пролетка* nombra el tipo de coche y *подкатилась* explicita su movimiento. | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · слишком тонко развитым эстетическим чувством · omisión · **menor** | 1 · `слишком тонко развитым эстетическим чувством` · sentido · **menor** |
| 2 | 2 · в невеселом расположении духа · sentido · **menor** | 2 · `в невеселом расположении духа` · sentido · **menor** |
| 3 | 3 · Тотчас же найдя в ящике · sentido · **menor** | 3 · `Тотчас же найдя` · omisión · **menor** |
| 4 | 3 · пожал в стене пуговку · omisión · **menor** | 3 · `пожал в стене пуговку` · omisión · **menor** |
| 5 | 9 · уже ожидал его · omisión · **menor** | 9 · `уже ожидал его` · omisión · **menor** |
| 6 | 15 · от Марьи Васильевны · gramática española · **menor** | 15 · `Марьи Васильевны` · gramática española · **grave** |

## Google — gemini-4-hydrogen-high (versión B)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3 | было слишком интимно; […] было холодно, почти оскорбительно | «una nota […] era demasiado íntimo; […] era frío, casi ofensivo» (discordancia de género) | «era demasiado íntima; […] era fría, casi ofensiva» | gramática española | sí |

**Juez OpenAI** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3 | `написав одну записку, он разорвал ее: было слишком интимно; написал другую — было холодно, почти оскорбительно` | «tras escribir una nota, la rasgó: era demasiado íntimo; escribió otra: era frío, casi ofensivo» | «tras escribir una nota, la rasgó: era demasiado íntima; escribió otra: era fría, casi ofensiva». Si se mantiene el masculino, hay que explicitar un referente como «lo escrito». | gramática española | sí |

### Errores menores

**Juez Anthropic** (15)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1, 3 | написать ответ княжне / сел писать княжне записку | «la joven princesa» | «la princesa» (si se quiere precisar el título de княжна, en nota) | añadido | no |
| 1 | В мастерской стоял мольберт | «En el taller estaba un caballete» | «En el taller había un caballete» | gramática española | no |
| 1 | над которой он бился два года | «un cuadro […] en el que había bregado» | «con el que había bregado» | gramática española | no |
| 1, 11 | в последнее время | «en el último tiempo» | «en los últimos tiempos» | calco | no |
| 4–7, 10 | — Пожалуйста, пошлите за извозчиком (y réplicas siguientes) | Raya separada por un espacio: «— Por favor» | «—Por favor» | gramática española | sí |
| 6 | что благодарю | «que agradezco» (sin complemento) | «que lo agradezco» | gramática española | no |
| 9 | извозчик на резиновых шинах | «un cochero conocido, con llantas de goma» | «un cochero conocido, con su coche de llantas de goma» | calco | sí |
| 10 | швейцар говорит: «только вышли» | «el portero dice: «acaba de salir»» | «Acaba de salir», con mayúscula | gramática española | sí |
| 11, 13 | жениться на Корчагиной / Корчагину звали Мария | «Korchágina» (en español «gi» suena /xi/; además no concuerda con «Korchaguin») | «Korcháguina» | gramática española | sí |
| 12 | кроме приятностей домашнего очага | «los agrados del hogar doméstico» | «lo agradable del hogar» | calco | sí |
| 12 | страх за лишение свободы | «el temor […] por la privación de la libertad» | «el temor […] a la privación de la libertad» | calco | sí |
| 13 | Корчагину звали Мария | «a Korchágina la llamaban María» | «Korcháguina se llamaba María» | sentido | no |
| 13 | ценил это свойство очень высоко | «valoraba esta cualidad muy alto» | «valoraba muy altamente esta cualidad» | calco | sí |
| 15 | я и не могу ничего предпринять | «tampoco puedo emprender nada» (no hay negación previa a la que se sume) | «no puedo emprender nada» | sentido | sí |
| 18 | считаю должным | «considero debido» | «considero que debo hacer» | calco | no |

**Juez OpenAI** (15)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3 | `Тотчас же найдя в ящике огромного стола, под отделом срочные,повестку` | «Tras encontrar enseguida en un cajón de la enorme mesa, bajo el apartado “urgentes”, la citación» | «Tras encontrar enseguida en un cajón de la enorme mesa, en el apartado “urgentes”, la citación». El apartado es la categoría en la que está archivada. | calco | no |
| 3 | `постарается приехать к обеду` | «procuraría ir a comer» | «procuraría llegar a la hora de la comida». El ruso indica cuándo procuraría llegar. | omisión | no |
| 4 | `извозчиком` | «un cochero» | «un cochero de punto». Se trata de un cochero que presta servicio por tarifa. | omisión | sí |
| 4–7, 10 | `— Пожалуйста` / `— Слушаю-с.` / `— Да скажите` / `— Слушаю.` / `— А вчера` | «— Por favor», «— A sus órdenes», «— Y diga», «— A sus órdenes», «— Pues ayer» | Escribir la raya inicial pegada a la primera palabra de cada réplica, según la puntuación española. | gramática española | no |
| 9 | `знакомый извозчик на резиновых шинах` | «un cochero conocido, con llantas de goma» | «un cochero conocido en un coche con llantas de goma». Las llantas corresponden al coche. | calco | sí |
| 10 | `полуоборачивая свою крепкую загорелую шею в белом вороте рубахи` | «volviendo a medias su cuello fuerte y bronceado en el blanco cuello de la camisa» | «girando a medias su cuello fuerte y bronceado, ceñido por el cuello blanco de la camisa». El cuello de la camisa ciñe el del cochero. | calco | no |
| 10 | `говорит: «только вышли»` | «dice: “acaba de salir”» | «dice: “Acaba de salir”», con mayúscula inicial en la cita directa. | gramática española | sí |
| 11, 13 | `Корчагиной` / `Корчагину` | «Korchágina» | «Korcháguina». La *u* conserva el sonido de la *г* rusa ante *i*. | sentido | sí |
| 11 | `ни в ту ни в другую сторону` | «ni hacia un lado ni hacia el otro» | «ni en un sentido ni en el otro». El giro se refiere a cómo resolver la cuestión. | calco | no |
| 12 | `кроме приятностей домашнего очага` | «además de los agrados del hogar doméstico» | «además de los placeres del hogar». | calco | sí |
| 12 | `страх за лишение свободы` | «el temor […] por la privación de la libertad» | «el temor […] a perder la libertad». La pérdida de libertad es lo que temen. | calco | sí |
| 13 | `ценил это свойство очень высоко` | «valoraba esta cualidad muy alto» | «valoraba mucho esta cualidad». | calco | sí |
| 13 | `верности суждения` | «la rectitud de su juicio» | «lo certero de su juicio». Nejliúdov considera acertado el juicio de ella. | sentido | no |
| 15 | `жены предводителя` | «la mujer del mariscal» y la precisión «del distrito» en la nota | «la mujer del mariscal de la nobleza». Si se conserva la nota, basta con explicar el cargo. El capítulo deja sin especificar su jurisdicción. | añadido | no |
| 15 | `я и не могу ничего предпринять` | «tampoco puedo emprender nada» | «no puedo emprender nada». El *и* refuerza la negación. «Tampoco» la presenta como una negación adicional. | sentido | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 3 · было слишком интимно; […] было холодно, почти оскорбительно · gramática española · **grave** | 3 · `написав одну записку, он разорвал ее: было слишком интимно; написал другую — было холодно, почти оскорбительно` · gramática española · **grave** |
| 2 | 4–7, 10 · — Пожалуйста, пошлите за извозчиком (y réplicas siguientes) · gramática española · **menor** | 4 · `извозчиком` · omisión · **menor** |
| 3 | 9 · извозчик на резиновых шинах · calco · **menor** | 9 · `знакомый извозчик на резиновых шинах` · calco · **menor** |
| 4 | 10 · швейцар говорит: «только вышли» · gramática española · **menor** | 10 · `говорит: «только вышли»` · gramática española · **menor** |
| 5 | 11, 13 · жениться на Корчагиной / Корчагину звали Мария · gramática española · **menor** | 11, 13 · `Корчагиной` / `Корчагину` · sentido · **menor** |
| 6 | 12 · кроме приятностей домашнего очага · calco · **menor** | 12 · `кроме приятностей домашнего очага` · calco · **menor** |
| 7 | 12 · страх за лишение свободы · calco · **menor** | 12 · `страх за лишение свободы` · calco · **menor** |
| 8 | 13 · ценил это свойство очень высоко · calco · **menor** | 13 · `ценил это свойство очень высоко` · calco · **menor** |
| 9 | 15 · я и не могу ничего предпринять · sentido · **menor** | 15 · `я и не могу ничего предпринять` · sentido · **menor** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión A → Anthropic (claude-sonnet-5-5).
- Juez OpenAI: versión C → OpenAI (gpt-6.2-sol).
