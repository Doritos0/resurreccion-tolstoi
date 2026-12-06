# Resultado de la evaluación a ciegas — p01-c08 (Parte I, Capítulo VIII)

Informe del orquestador: solo tabula lo que dijeron los jueces; no añade juicio propio sobre las traducciones.

## Configuración

| Etiqueta | Proveedor | Modelo traductor | Esfuerzo |
|---|---|---|---|
| A | OpenAI | gpt-6.2-sol | medium |
| B | Anthropic | claude-sonnet-5-5 | medium |
| C | Google | gemini-4-hydrogen-high | high |

- Juez Anthropic: `claude -p` con claude-sonnet-5-5, esfuerzo medium → `juez-anthropic.md`.
- Juez OpenAI: `codex exec` con gpt-6.2-sol, esfuerzo medium → `juez-openai.md`.

## Verificación de citas rusas

Cada cita se buscó con `grep -F` en `docs/resurreccion-tolstoi-ruso.txt` (las citas con «…» o « / » se buscaron fragmento a fragmento; se quitaron las comillas envolventes y las acotaciones del juez sin cirílico).

| Juez | Filas de error | Verificadas | Descartadas |
|---|---|---|---|
| Juez Anthropic | 37 | 37 | 0 |
| Juez OpenAI | 41 | 41 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | B | 3 | 10 | 4 | 13 | 6 | — |
| OpenAI (gpt-6.2-sol) | A | 0 | 8 | 0 | 7 | 3 | Juez Anthropic, Juez OpenAI |
| Google (gemini-4-hydrogen-high) | C | 3 | 13 | 3 | 14 | 8 | — |

## Anthropic — claude-sonnet-5-5 (versión B)

### Errores graves

**Juez Anthropic** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 11 | Не опускайте руки, держите так, — обратился он к молодому человеку | «No bajen la mano, manténganla así —se dirigió a un joven» (plural dirigido a una sola persona; el plural ruso es el de cortesía) | «No baje la mano, manténgala así» | sentido | sí |
| 12 | очень определенно и высоко, другие как будто неохотно и неопределенно | «muy definidamente… indefinidamente» («indefinidamente» significa «por tiempo ilimitado») | «de manera muy decidida… de manera indecisa» | sentido | sí |
| 12 | вызывающими жестами держали свои щепотки | «mantenían muy, muy apretadas sus pizcas» («pizca» no designa los dedos juntos) | «mantenían muy, muy apretados sus dedos en pinza» | gramática española | sí |

**Juez OpenAI** (4)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 11 | Теперь повторяйте за мной | «Ahora repitan conmigo» | «Ahora repitan después de mí». El sacerdote enuncia cada frase y luego deja una pausa. | sentido | no |
| 11 | Не опускайте руки, держите так, — обратился он к молодому человеку, опустившему руку | «No bajen la mano, manténganla así —se dirigió a un joven que había bajado la mano» | «No baje la mano, manténgala así —dijo, dirigiéndose a un joven que había bajado la mano». El tratamiento cortés ruso se dirige aquí a una sola persona. | sentido | sí |
| 12 | очень определенно и высоко, другие как будто неохотно и неопределенно | «muy definidamente y en alto; otros, como de mala gana e indefinidamente» | «muy firmes y en alto; otros, como de mala gana y con vacilación». El pasaje describe la firmeza del gesto. | calco | sí |
| 12 | держали свои щепотки, а другие распускали их и опять собирали | «mantenían muy, muy apretadas sus pizcas […] y otros las aflojaban y volvían a juntarlas» | «mantenían las puntas de los dedos muy, muy juntas […] y otros separaban los dedos y volvían a juntarlos». La frase describe una posición de los dedos. | sentido | sí |

### Errores menores

**Juez Anthropic** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | За ним вошла немолодая женщина | «una mujer no joven» | «una mujer ya no joven» | calco | no |
| 3 | с черными глянцевито-блестящими глазами | «brillantes como el charol» (introduce un símil) | «de un brillo lustroso» | añadido | sí |
| 5 | предложил священнику привести заседателей к присяге | «propuso al sacerdote» | «invitó al sacerdote» | calco | no |
| 9 | семьи, которой он оставит, кроме дома, капитал | «a la cual dejaría» | «a la cual dejará» | aspecto verbal | sí |
| 9 | капитал не менее тридцати тысяч в процентных бумагах | «en títulos con interés» (ambiguo) | «en títulos que devengan intereses» | calco | no |
| 9 | был труд нехороший, никогда не приходило ему в голову | «En cuanto a que su trabajo… fuera un trabajo no bueno, eso nunca se le había pasado por la cabeza» | «Que su trabajo… fuera un mal trabajo, eso nunca se le había pasado por la cabeza» | calco | sí |
| 9 | часто при этом знакомясь с хорошими господами | «con señores distinguidos» | «con buenos señores» | sentido | no |
| 12 | как будто с задором | «como con empecinamiento» | «como con ardor» / «como con brío» | sentido | sí |
| 13 | эта правильность, последовательность и торжественность | «esta regularidad, orden y solemnidad» (determinante femenino sobre serie con «orden» masculino) | «esta regularidad, este orden y esta solemnidad» | gramática española | no |
| 15 | они подвергались наказанию | «se verían sometidos a castigo» | «eran sometidos a castigo» | aspecto verbal | no |

**Juez OpenAI** (13)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | с оттопыренными большими пальцами, напряженно вытянутыми по швам | «los brazos tensamente estirados a lo largo de las costuras, con los pulgares separados» | «los brazos rígidamente estirados a los lados del cuerpo, con los pulgares hacia fuera». | calco | no |
| 1 | Голова женщины была повязана арестантской косынкой | «la cabeza envuelta en un pañuelo de presidiaria» | «llevaba un pañuelo de presa atado a la cabeza». El ruso indica cómo se llevaba el pañuelo. | sentido | no |
| 3 | с черными глянцевито-блестящими глазами | «de ojos negros, brillantes como el charol» | «de ojos negros de brillo lustroso». La imagen del charol es ajena a la frase rusa. | añadido | sí |
| 5 | перечисление присяжных заседателей | «la enumeración de los miembros del jurado» | «se pasó lista a los miembros del jurado». Se comprueba quién ha comparecido. | calco | no |
| 9 | которой он оставит | «a la cual dejaría» | «a la que dejará». El narrador introduce un futuro en medio del relato en pasado. | aspecto verbal | sí |
| 9 | кроме дома | «además de una casa» | «además de la casa». Se refiere a la casa que posee el sacerdote. | sentido | sí |
| 9 | был труд нехороший | «fuera un trabajo no bueno» | «fuera un mal trabajo». | calco | sí |
| 9 | Теперь он не без удовольствия познакомился | «Ahora había conocido, no sin placer» | «Ahora conoció, no sin placer». El encuentro ocurre en el momento introducido por «ahora». | aspecto verbal | no |
| 11 | старческим голосом | «con voz senil» | «con voz de anciano». La descripción caracteriza la voz por la edad. | sentido | no |
| 12 | как будто с задором | «como con empecinamiento» | «como con aire de desafío». La palabra caracteriza el tono con que repiten la fórmula. | sentido | sí |
| 12 | шагая через ноги друг другу | «pasando por encima de los pies unos de otros» | «pasando por encima de las piernas unos de otros». | sentido | no |
| 15 | могут спрашивать подсудимых через председателя | «podían interrogar a los acusados por medio del presidente» | «podían hacer preguntas a los acusados por medio del presidente». | sentido | no |
| 16 | удерживая шумную отрыжку | «conteniendo ruidosos eructos» | «conteniendo un eructo ruidoso». El sustantivo ruso está en singular. | añadido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 3 · с черными глянцевито-блестящими глазами · añadido · **menor** | 3 · с черными глянцевито-блестящими глазами · añadido · **menor** |
| 2 | 9 · семьи, которой он оставит, кроме дома, капитал · aspecto verbal · **menor** | 9 · которой он оставит · aspecto verbal · **menor**<br>9 · кроме дома · sentido · **menor** |
| 3 | 9 · был труд нехороший, никогда не приходило ему в голову · calco · **menor** | 9 · был труд нехороший · calco · **menor** |
| 4 | 11 · Не опускайте руки, держите так, — обратился он к молодому человеку · sentido · **grave** | 11 · Не опускайте руки, держите так, — обратился он к молодому человеку, опустившему руку · sentido · **grave** |
| 5 | 12 · очень определенно и высоко, другие как будто неохотно и неопределенно · sentido · **grave**<br>12 · как будто с задором · sentido · **menor** | 12 · очень определенно и высоко, другие как будто неохотно и неопределенно · calco · **grave**<br>12 · как будто с задором · sentido · **menor** |
| 6 | 12 · вызывающими жестами держали свои щепотки · gramática española · **grave** | 12 · держали свои щепотки, а другие распускали их и опять собирали · sentido · **grave** |

## OpenAI — gpt-6.2-sol (versión A)

### Errores graves

**Juez Anthropic** (0)

Ninguno.

**Juez OpenAI** (0)

Ninguno.

### Errores menores

**Juez Anthropic** (8)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | вперив глаза в председателя | «con los ojos clavados en el presidente» (estado) | «clavando los ojos en el presidente» | aspecto verbal | no |
| 1 | За ним вошла немолодая женщина | «una mujer de edad» (sugiere ancianidad) | «una mujer ya no joven» | sentido | sí |
| 1 | Женщина эта казалась совершенно спокойной | «La mujer parecía completamente tranquila» | «Aquella mujer parecía completamente tranquila» | omisión | no |
| 5 | предложил священнику привести заседателей к присяге | «pidió al sacerdote» | «invitó al sacerdote» | sentido | no |
| 12 | очень определенно и высоко, другие как будто неохотно и неопределенно | «muy firmes y en alto… como de mala gana y con vacilación» (se pierde la antítesis léxica) | «de manera muy decidida y en alto… como de mala gana e indecisos» | sentido | no |
| 12 | вызывающими жестами держали свои щепотки | «Unos mantenían los dedos apretados» (desaparece щепотки) | «mantenían sus dedos juntos en pinza» | omisión | sí |
| 15 | Обязанность состояла в том, чтобы они судили не ложно, а справедливо | «Su deber consistía en juzgar con justicia y sin faltar a la verdad» (invierte el orden y convierte «no…, sino…» en una suma) | «El deber consistía en que juzgaran no con falsedad, sino con justicia» | sentido | sí |
| 15 | установления сношений с посторонними | «con personas ajenas al jurado» | «con personas ajenas» | añadido | no |

**Juez OpenAI** (7)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | Мужчина был одет в арестантский халат / Голова женщины была повязана арестантской косынкой | «bata de presidiario» y «pañuelo de presidiaria» | «bata de preso» y «pañuelo de presa». El original identifica la indumentaria carcelaria sin implicar una condena. | sentido | no |
| 1 | с оттопыренными большими пальцами, напряженно вытянутыми по швам | «los brazos rígidamente estirados a lo largo de las costuras, con los pulgares separados» | «los brazos rígidamente estirados a los lados del cuerpo, con los pulgares hacia fuera». | calco | no |
| 1 | немолодая женщина | «una mujer de edad» | «una mujer que ya no era joven». | sentido | sí |
| 11 | складывая эти пальцы в щепоть | «juntando esos dedos por las puntas» | «juntando las puntas de esos dedos como para tomar una pizca». La frase precisa la forma de la mano. | omisión | no |
| 12 | отставали от священника | «se quedaban atrás» | «se quedaban rezagados respecto del sacerdote». | omisión | no |
| 12 | держали свои щепотки | «mantenían los dedos apretados» | «mantenían las puntas de los dedos juntas, como para tomar una pizca». Se retoma la posición del juramento. | omisión | sí |
| 15 | чтобы они судили не ложно, а справедливо | «juzgar con justicia y sin faltar a la verdad» | «que no juzgaran faltando a la verdad, sino con justicia». Se conserva el orden y la oposición de la frase rusa. | omisión | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · За ним вошла немолодая женщина · sentido · **menor** | 1 · немолодая женщина · sentido · **menor** |
| 2 | 12 · вызывающими жестами держали свои щепотки · omisión · **menor** | 12 · держали свои щепотки · omisión · **menor** |
| 3 | 15 · Обязанность состояла в том, чтобы они судили не ложно, а справедливо · sentido · **menor** | 15 · чтобы они судили не ложно, а справедливо · omisión · **menor** |

## Google — gemini-4-hydrogen-high (versión C)

### Errores graves

**Juez Anthropic** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | он держал руки с оттопыренными большими пальцами, напряженно вытянутыми по швам | «las manos con los pulgares separados, tensamente estirados a lo largo de las costuras» (los estirados son los pulgares) | «mantenía los brazos, con los pulgares separados, tensamente estirados a lo largo de las costuras» | sentido | sí |
| 9 | был труд нехороший, никогда не приходило ему в голову | «En cuanto a que su labor… fuera una labor mala, jamás se le pasaba por la cabeza» («en cuanto a que» deja la oración sin sujeto ni elemento que lo retome) | «Que su labor… fuera una labor mala jamás se le pasaba por la cabeza» | gramática española | no |
| 13 | они делают серьезное и важное общественное дело | «una obra pública seria e importante» («obra pública» significa construcción del Estado) | «una labor social seria e importante» | sentido | sí |

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | он держал руки с оттопыренными большими пальцами, напряженно вытянутыми по швам | «mantenía las manos con los pulgares separados, tensamente estirados a lo largo de las costuras» | «mantenía los brazos rígidamente estirados a los lados del cuerpo, con los pulgares hacia fuera». En ruso se estiran los brazos. La frase española atribuye la postura a los pulgares. | sentido | sí |
| 12 | выбрать старшину / Выбранный старшина объявил председателю, кто избран старшиной | «elegir un decano» y «El decano elegido anunció al presidente quién había sido elegido decano» | Usar «portavoz del jurado» en la primera mención y «portavoz» en las siguientes. El jurado elige en el acto a quien lo representa. | sentido | no |
| 13 | серьезное и важное общественное дело | «una obra pública seria e importante» | «una labor social seria e importante». Se refiere a la función que cumplen los participantes en el juicio. | sentido | sí |

### Errores menores

**Juez Anthropic** (13)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | распорядился о приводе подсудимых | «dispuso la conducción de los acusados» | «ordenó que trajeran a los acusados» | calco | no |
| 1 | Голова женщины была повязана арестантской косынкой | «La cabeza de la mujer estaba atada con un pañuelo» | «La mujer llevaba la cabeza cubierta con un pañuelo de presidiaria» | calco | sí |
| 3 | с черными глянцевито-блестящими глазами | «ojos negros lustrosamente brillantes» | «ojos negros de un brillo lustroso» | calco | sí |
| 8 | проговорил священник | «profirió el sacerdote» | «dijo el sacerdote» | sentido | no |
| 9 | за одно только дело старушки | «solo por el asunto de la viejecita» | «solo por la causa de la viejecita» | sentido | no |
| 10 | в насаленную дыру епитрахили | «epitrachelion» (forma no española) | «epitraquelio» / «estola» | gramática española | no |
| 11 | складывая эти пальцы в щепоть | «juntando esos dedos en un pellizco» (también en el párrafo 12) | «juntando esos dedos en pinza» | calco | sí |
| 11 | что по делу, по которому | «en el asunto por el cual» (dos veces, en la fórmula judicial) | «en la causa por la cual» | sentido | sí |
| 12 | а я всё-таки буду и буду говорить | «¡pues yo seguiré y seguiré hablando!» | «pues yo, a pesar de todo, hablaré y hablaré» | omisión | sí |
| 12 | выражением, говорящим: «а я всё-таки | «decía: «¡pues…» (minúscula al abrir una cita completa tras dos puntos) | «decía: «¡Pues…» | gramática española | sí |
| 12 | одни крепко-крепко, как бы боясь, что выпустят что-то, вызывающими жестами держали свои щепотки | «unos apretaban fuerte, muy fuerte…, manteniendo con gestos desafiantes sus dedos en pellizco» (añade un verbo principal sin objeto y subordina держали) | «unos mantenían fuerte, muy fuerte…, sus dedos en pinza» | calco | sí |
| 12 | Кто-то предложил старшиной представительного господина | «decano» (sugiere antigüedad o edad; se repite en el párrafo) | «portavoz» / «presidente del jurado» | sentido | no |
| 13 | эта правильность, последовательность и торжественность | «esta regularidad, orden sucesivo y solemnidad» | «esta regularidad, este orden y esta solemnidad» | calco | no |

**Juez OpenAI** (14)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | Мужчина был одет в арестантский халат | «bata de presidiario» | «bata de preso». El original identifica la indumentaria carcelaria sin implicar una condena. | sentido | no |
| 1 | Голова женщины была повязана арестантской косынкой | «La cabeza de la mujer estaba atada con un pañuelo de presidiaria» | «La mujer llevaba un pañuelo de presa atado a la cabeza». | calco | sí |
| 3 | с черными глянцевито-блестящими глазами | «de ojos negros lustrosamente brillantes» | «de ojos negros de brillo lustroso». | calco | sí |
| 5 | перечисление присяжных заседателей | «la enumeración de los miembros del jurado» | «se pasó lista a los miembros del jurado». Se comprueba quién ha comparecido. | calco | no |
| 6 | с опухшим желто-бледным лицом | «de rostro hinchado y pálido amarillento» | «de rostro hinchado y de un amarillo pálido». | calco | no |
| 9 | Теперь он не без удовольствия познакомился | «Ahora había conocido no sin placer» | «Ahora conoció, no sin placer». El encuentro ocurre en el momento introducido por «ahora». | aspecto verbal | no |
| 11 | старческим голосом | «con voz senil» | «con voz de anciano». La descripción caracteriza la voz por la edad. | sentido | no |
| 11 | складывая эти пальцы в щепоть | «juntando esos dedos en un pellizco» | «juntando las puntas de esos dedos como para tomar una pizca». El sacerdote muestra una posición de la mano. | calco | sí |
| 11 | что по делу, по которому | «que en el asunto por el cual» | «que en la causa por la cual», en las dos apariciones de la fórmula judicial. | sentido | sí |
| 12 | очень определенно и высоко, другие как будто неохотно и неопределенно | «de manera muy definida y en alto, mientras otros como de mala gana y de manera indefinida» | «muy firmes y en alto; otros, como de mala gana y con vacilación». El pasaje describe la firmeza del gesto. | calco | no |
| 12 | как будто с задором | «como con brío» | «como con aire de desafío». Se trata de una actitud desafiante al hablar. | sentido | no |
| 12 | «а я всё-таки буду и буду говорить» | «¡pues yo seguiré y seguiré hablando!» | «Pues yo, de todos modos, voy a hablar y a hablar». Se conserva tanto la insistencia de «всё-таки» como la repetición. | omisión | sí |
| 12 | держали свои щепотки, а другие распускали их и опять собирали | «sus dedos en pellizco, y otros los soltaban y volvían a juntarlos» | «mantenían juntas las puntas de los dedos, y otros las separaban y volvían a juntarlas». | calco | sí |
| 15 | могут спрашивать подсудимых через председателя | «podían interrogar a los acusados por medio del presidente» | «podían hacer preguntas a los acusados por medio del presidente». | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · он держал руки с оттопыренными большими пальцами, напряженно вытянутыми по швам · sentido · **grave** | 1 · он держал руки с оттопыренными большими пальцами, напряженно вытянутыми по швам · sentido · **grave** |
| 2 | 1 · Голова женщины была повязана арестантской косынкой · calco · **menor** | 1 · Голова женщины была повязана арестантской косынкой · calco · **menor** |
| 3 | 3 · с черными глянцевито-блестящими глазами · calco · **menor** | 3 · с черными глянцевито-блестящими глазами · calco · **menor** |
| 4 | 11 · складывая эти пальцы в щепоть · calco · **menor** | 11 · складывая эти пальцы в щепоть · calco · **menor** |
| 5 | 11 · что по делу, по которому · sentido · **menor** | 11 · что по делу, по которому · sentido · **menor** |
| 6 | 12 · а я всё-таки буду и буду говорить · omisión · **menor**<br>12 · выражением, говорящим: «а я всё-таки · gramática española · **menor** | 12 · «а я всё-таки буду и буду говорить» · omisión · **menor** |
| 7 | 12 · одни крепко-крепко, как бы боясь, что выпустят что-то, вызывающими жестами держали свои щепотки · calco · **menor** | 12 · держали свои щепотки, а другие распускали их и опять собирали · calco · **menor** |
| 8 | 13 · они делают серьезное и важное общественное дело · sentido · **grave** | 13 · серьезное и важное общественное дело · sentido · **grave** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión A → OpenAI (gpt-6.2-sol).
- Juez OpenAI: versión A → OpenAI (gpt-6.2-sol).
