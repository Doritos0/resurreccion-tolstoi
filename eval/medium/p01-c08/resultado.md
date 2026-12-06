# Resultado de la evaluación a ciegas — p01-c08 (Parte I, Capítulo VIII)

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
| Juez Anthropic | 49 | 49 | 0 |
| Juez OpenAI | 65 | 65 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | B | 2 | 14 | 4 | 21 | 9 | — |
| OpenAI (gpt-6.2-sol) | A | 1 | 13 | 0 | 12 | 6 | Juez Anthropic, Juez OpenAI |
| Google (gemini-4-hydrogen) | C | 3 | 16 | 2 | 26 | 15 | — |

## Anthropic — claude-sonnet-5-5 (versión B)

### Errores graves

**Juez Anthropic** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 12 | очень определенно и высоко, другие как будто неохотно и неопределенно | «muy definidamente y en alto; otros… e indefinidamente» («indefinidamente» significa sin límite de tiempo) | «muy resueltamente y en alto; otros… sin resolución» | calco | sí |
| 12 | крепко-крепко… держали свои щепотки | «mantenían muy, muy apretadas sus pizcas» («pizca» es la porción, no los dedos) | «mantenían muy, muy apretados los dedos en pinza» | calco | sí |

**Juez OpenAI** (4)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 11 | `Не опускайте руки, держите так, — обратился он к молодому человеку, опустившему руку` | «No bajen la mano, manténganla así —se dirigió a un joven que había bajado la mano» | «No baje la mano, manténgala así». El destinatario es el joven. | sentido | sí |
| 12 | `очень определенно и высоко, другие как будто неохотно и неопределенно` | «muy definidamente y en alto; otros, como de mala gana e indefinidamente» | «con mucha firmeza y en alto; otros, como de mala gana y con vacilación». Se describe la firmeza del gesto. «Indefinidamente» sugiere duración. | sentido | sí |
| 12 | `держали свои щепотки, а другие распускали их и опять собирали` | «mantenían […] sus pizcas […] y otros las aflojaban y volvían a juntarlas» | «mantenían los dedos juntos como para tomar una pizca, y otros los separaban y volvían a juntarlos». «Щепотки» designa aquí la postura de los dedos. | sentido | sí |
| 14 | `гладил разрезной нож` | «acariciaba la plegadera» | «acariciaba el cortapapeles». | sentido | no |

### Errores menores

**Juez Anthropic** (14)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | с оголенными саблями | «con los sables desnudos» | «con los sables desenvainados» | calco | no |
| 1 | немолодая женщина | «una mujer no joven» | «una mujer ya no joven» | calco | sí |
| 3 | глянцевито-блестящими глазами | «brillantes como el charol» (símil que no está en el original) | «de un brillo lustroso» | añadido | sí |
| 3 | поспешно отвернулся | «se volvió apresuradamente» (no dice que se aparta) | «se apartó apresuradamente» / «apartó la vista» | sentido | sí |
| 5 | пополнение неявившихся запасными | «el reemplazo de los no comparecidos» | «el reemplazo de los que no habían comparecido» | calco | no |
| 9 | в своих преклонных годах | «en sus años avanzados» | «a su avanzada edad» | calco | sí |
| 9 | был труд нехороший | «fuera un trabajo no bueno» | «fuera un mal trabajo» | calco | sí |
| 9 | знакомясь с хорошими господами | «con señores distinguidos» | «con buenos señores» | sentido | no |
| 11 | Не опускайте руки, держите так, — обратился он к молодому человеку | «No bajen la mano, manténganla así —se dirigió a un joven» | «No baje la mano, manténgala así» | sentido | sí |
| 12 | как будто с задором | «como con empecinamiento» | «como con ardor» / «como con brío» | sentido | sí |
| 13 | эта правильность, последовательность и торжественность | «esta regularidad, orden y solemnidad» (el demostrativo femenino abarca «orden», masculino) | «esta regularidad, este orden y esta solemnidad» | gramática española | no |
| 14 | уравнивал края бумаги | «los bordes de los papeles» | «los bordes del papel» | sentido | no |
| 15 | они подвергались наказанию | «se verían sometidos a castigo» | «quedaban sometidos a castigo» | aspecto verbal | no |
| 16 | удерживая шумную отрыжку | «conteniendo ruidosos eructos» | «conteniendo un ruidoso eructo» | sentido | sí |

**Juez OpenAI** (21)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | `с оттопыренными большими пальцами` | «con los pulgares separados» | «con los pulgares salientes». | sentido | no |
| 1 | `не взглядывая на судей и зрителей, внимательно смотрел на скамью` | «Sin mirar a los jueces ni a los espectadores, miraba atentamente el banco» | «Sin echar una mirada a los jueces ni a los espectadores, miraba atentamente el banco». | sentido | no |
| 1 | `с края` | «en el borde» | «en un extremo». El espacio que deja a los demás está a lo largo del banco. | sentido | no |
| 1 | `давая место другим` | «dejando sitio a las otras» | «dejando sitio a los demás». El ruso deja el grupo sin especificar. | sentido | no |
| 1 | `немолодая женщина` | «una mujer no joven» | «una mujer que ya no era joven». | calco | sí |
| 1 | `арестантской косынкой` | «un pañuelo de presidiaria» | «un pañuelo de presa», en consonancia con «bata de preso» en el mismo párrafo. | sentido | no |
| 3 | `черными глянцевито-блестящими глазами` | «ojos negros, brillantes como el charol» | «ojos negros y lustrosos». La comparación explícita con el charol se introduce en español. | añadido | sí |
| 3 | `поспешно отвернулся` | «se volvió apresuradamente» | «se volvió apresuradamente hacia otro lado». | omisión | sí |
| 5 | `перечисление присяжных заседателей` | «la enumeración de los miembros del jurado» | «se pasó lista a los miembros del jurado». Se comprueba la asistencia. | calco | no |
| 9 | `в своих преклонных годах` | «en sus años avanzados» | «a su avanzada edad». | calco | sí |
| 9 | `которой он оставит, кроме дома` | «a la cual dejaría, además de una casa» | «a la que dejaría, además de la casa». Se trata de la casa que ya posee. | sentido | no |
| 9 | `он привел к присяге` / `приводить людей к присяге над Евангелием` | «había tomado juramento» / «hacer jurar a la gente sobre el Evangelio» | «había tomado juramento» / «tomar juramento a la gente sobre el Evangelio». Se conserva la repetición. | omisión | no |
| 9 | `был труд нехороший` | «fuera un trabajo no bueno» | «fuera un mal trabajo». | calco | sí |
| 9 | `Теперь он не без удовольствия познакомился` | «Ahora había conocido, no sin placer» | «Ahora conoció, no sin placer». El perfectivo presenta el encuentro como un hecho de la escena, sin marcarlo como anterior. | aspecto verbal | no |
| 11 | `Теперь повторяйте за мной` | «Ahora repitan conmigo» | «Ahora repitan lo que yo diga». Los jurados siguen al sacerdote frase por frase. | sentido | no |
| 12 | `как будто с задором` | «como con empecinamiento» | «como con aire de desafío». | sentido | sí |
| 12 | `все тотчас же согласились` | «todos asintieron al instante» | «todos estuvieron de acuerdo al instante». El ruso expresa el acuerdo sin especificar el gesto con que se manifiesta. | añadido | no |
| 12 | `шагая через ноги друг другу` | «pasando por encima de los pies unos de otros» | «pasando por encima de las piernas unos de otros». | sentido | no |
| 15 | `спрашивать подсудимых через председателя` | «interrogar a los acusados por medio del presidente» | «hacer preguntas a los acusados por medio del presidente». Es el derecho a formular preguntas por ese conducto. | sentido | no |
| 15 | `чтобы они судили не ложно, а справедливо` | «que juzgaran no falsamente, sino con justicia» | «que juzgaran no contra la verdad, sino con justicia». | calco | no |
| 16 | `удерживая шумную отрыжку` | «conteniendo ruidosos eructos» | «conteniendo un eructo ruidoso». El original presenta un solo eructo. | sentido | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · немолодая женщина · calco · **menor** | 1 · `немолодая женщина` · calco · **menor** |
| 2 | 3 · глянцевито-блестящими глазами · añadido · **menor** | 3 · `черными глянцевито-блестящими глазами` · añadido · **menor** |
| 3 | 3 · поспешно отвернулся · sentido · **menor** | 3 · `поспешно отвернулся` · omisión · **menor** |
| 4 | 9 · в своих преклонных годах · calco · **menor** | 9 · `в своих преклонных годах` · calco · **menor** |
| 5 | 9 · был труд нехороший · calco · **menor** | 9 · `был труд нехороший` · calco · **menor** |
| 6 | 11 · Не опускайте руки, держите так, — обратился он к молодому человеку · sentido · **menor** | 11 · `Не опускайте руки, держите так, — обратился он к молодому человеку, опустившему руку` · sentido · **grave** |
| 7 | 12 · очень определенно и высоко, другие как будто неохотно и неопределенно · calco · **grave**<br>12 · как будто с задором · sentido · **menor** | 12 · `очень определенно и высоко, другие как будто неохотно и неопределенно` · sentido · **grave**<br>12 · `как будто с задором` · sentido · **menor** |
| 8 | 12 · крепко-крепко… держали свои щепотки · calco · **grave** | 12 · `держали свои щепотки, а другие распускали их и опять собирали` · sentido · **grave** |
| 9 | 16 · удерживая шумную отрыжку · sentido · **menor** | 16 · `удерживая шумную отрыжку` · sentido · **menor** |

## OpenAI — gpt-6.2-sol (versión A)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3 | пока она проходила и усаживалась, и потом, когда она уселась | «mientras pasaba y se sentaba, y luego, cuando se hubo sentado, como si se sintiera culpable, volvió…» (el sujeto principal es el gendarme: parece que es él quien pasa y se sienta) | «mientras ella pasaba y se sentaba, y luego, cuando ella se hubo sentado…» | sentido | sí |

**Juez OpenAI** (0)

Ninguno.

### Errores menores

**Juez Anthropic** (13)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | немолодая женщина | «una mujer de edad» | «una mujer ya no joven» | sentido | sí |
| 1 | Женщина эта казалась | «La mujer parecía» | «Aquella mujer parecía» | omisión | no |
| 3 | черными глянцевито-блестящими глазами | «ojos negros y lustrosos» | «ojos negros, de un brillo lustroso» | omisión | no |
| 3 | мимо которого она проходила | «junto al cual pasó» (rompe además la repetición проходила… проходила) | «junto al cual pasaba» | aspecto verbal | sí |
| 3 | поспешно отвернулся | «volvió la cabeza apresuradamente» (no dice que la aparta) | «apartó apresuradamente la vista» / «se volvió apresuradamente hacia otro lado» | sentido | sí |
| 9 | но любил это привычное занятие | «le gustaba aquella ocupación habitual» | «amaba aquella ocupación habitual» | sentido | no |
| 9 | за одно только дело старушки | «solo por la causa de la viejecita» | «por una sola causa, la de la viejecita» | omisión | no |
| 11 | складывая эти пальцы в щепоть | «juntando esos dedos por las puntas» | «juntando esos dedos como para tomar una pizca» | omisión | sí |
| 12 | очень определенно и высоко, другие как будто неохотно и неопределенно | «muy firmes y en alto… con vacilación» (se pierde la antítesis определенно / неопределенно) | «muy resueltamente y en alto… de mala gana y sin resolución» | calco inverso / sentido | no |
| 12 | как будто с задором… вызывающими жестами | «con aire de desafío… ademanes desafiantes» (iguala задор y вызывающий) | «como con brío» / «ademanes desafiantes» | sentido | sí |
| 12 | держали свои щепотки | «mantenían los dedos apretados» | «mantenían apretadas sus pinzas de dedos» | omisión | sí |
| 15 | чтобы они судили не ложно, а справедливо | «juzgar con justicia y sin faltar a la verdad» (invierte el contraste) | «que juzgaran no falsamente, sino con justicia» | sentido | sí |
| 15 | с посторонними | «con personas ajenas al jurado» | «con personas ajenas» | añadido | no |

**Juez OpenAI** (12)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | `арестантский халат` | «bata de presidiario», en las dos apariciones | «bata de preso», en ambas. El adjetivo ruso indica que se trata de ropa de preso, sin precisar una condena. | sentido | no |
| 1 | `с оттопыренными большими пальцами` | «con los pulgares separados» | «con los pulgares salientes». Sobresalen de las manos. | sentido | no |
| 1 | `не взглядывая на судей и зрителей, внимательно смотрел на скамью` | «Sin mirar a los jueces ni a los espectadores, miraba atentamente el banco» | «Sin echar una mirada a los jueces ni a los espectadores, miraba atentamente el banco». Se recupera la diferencia entre echar una mirada y mirar sostenidamente. | sentido | no |
| 1 | `немолодая женщина` | «una mujer de edad» | «una mujer que ya no era joven». El ruso deja más abierta su edad. | sentido | sí |
| 1 | `арестантской косынкой` | «un pañuelo de presidiaria» | «un pañuelo de presa». | sentido | no |
| 3 | `мимо которого она проходила, не спуская глаз, смотрел на нее, пока она проходила и усаживалась` | «junto al cual pasó la miró sin quitarle los ojos de encima mientras pasaba y se sentaba» | «junto al cual pasaba la miraba sin quitarle los ojos de encima mientras pasaba y se sentaba». El original presenta el paso y la mirada en curso y repite el verbo «pasar». | aspecto verbal | sí |
| 3 | `поспешно отвернулся` | «volvió la cabeza apresuradamente» | «se volvió apresuradamente hacia otro lado». | omisión | sí |
| 9 | `на шляпке` | «en el sombrero» | «en el sombrerito». | omisión | no |
| 11 | `складывая эти пальцы в щепоть` | «juntando esos dedos por las puntas» | «juntando las puntas de esos dedos como para tomar una pizca». | omisión | sí |
| 12 | `как бы боясь, что выпустят что-то, вызывающими жестами держали свои щепотки` | «como si temieran que se les escapara algo, con ademanes desafiantes», tras «mantenían los dedos apretados, bien apretados» | «mantenían, con ademanes desafiantes, los dedos apretados, bien apretados, en el gesto de tomar una pizca, como si temieran que se les escapara algo». Se recupera el gesto del párrafo anterior. | omisión | sí |
| 12 | `старшину` | «un portavoz» | «un presidente del jurado». Aplicar también la equivalencia en las demás apariciones. «Portavoz» solo recoge la función de hablar por el grupo. | sentido | no |
| 15 | `чтобы они судили не ложно, а справедливо` | «juzgar con justicia y sin faltar a la verdad» | «que juzgaran no contra la verdad, sino con justicia». Se conserva el orden y la oposición de la frase. | omisión | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · немолодая женщина · sentido · **menor** | 1 · `немолодая женщина` · sentido · **menor** |
| 2 | 3 · мимо которого она проходила · aspecto verbal · **menor**<br>3 · пока она проходила и усаживалась, и потом, когда она уселась · sentido · **grave** | 3 · `мимо которого она проходила, не спуская глаз, смотрел на нее, пока она проходила и усаживалась` · aspecto verbal · **menor** |
| 3 | 3 · поспешно отвернулся · sentido · **menor** | 3 · `поспешно отвернулся` · omisión · **menor** |
| 4 | 11 · складывая эти пальцы в щепоть · omisión · **menor** | 11 · `складывая эти пальцы в щепоть` · omisión · **menor** |
| 5 | 12 · как будто с задором… вызывающими жестами · sentido · **menor**<br>12 · держали свои щепотки · omisión · **menor** | 12 · `как бы боясь, что выпустят что-то, вызывающими жестами держали свои щепотки` · omisión · **menor** |
| 6 | 15 · чтобы они судили не ложно, а справедливо · sentido · **menor** | 15 · `чтобы они судили не ложно, а справедливо` · omisión · **menor** |

## Google — gemini-4-hydrogen (versión C)

### Errores graves

**Juez Anthropic** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 10 | в насаленную дыру епитрахили | «de la epitrachelion» (grafía no española y género erróneo) | «del epitraquelio» / «de la estola» | gramática española | sí |
| 11 | складывая эти пальцы в щепоть | «juntando esos dedos en tres puntas» (ininteligible) | «juntando esos dedos como para tomar una pizca» | sentido | sí |
| 12 | очень определенно и высоко | «muy decidida y altamente» («altamente» significa «sumamente», no «en alto») | «muy resueltamente y en alto» | gramática española | sí |

**Juez OpenAI** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 11 | `складывая эти пальцы в щепоть` | «juntando esos dedos en tres puntas» | «juntando las puntas de esos dedos como para tomar una pizca». La expresión describe cómo se juntan las puntas en un solo punto. | sentido | sí |
| 12 | `старшину` | «un decano» | «un presidente del jurado». Aplicar también la equivalencia en las demás apariciones. El cargo se cubre por elección del grupo. | sentido | sí |

### Errores menores

**Juez Anthropic** (16)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | распорядился о приводе подсудимых | «dispuso la conducción de los acusados» | «ordenó que trajeran a los acusados» | calco | no |
| 1 | держал руки с оттопыренными большими пальцами, напряженно вытянутыми по швам | «mantenía los brazos con los pulgares separados, tensamente estirados a lo largo de las costuras» (parece que lo estirado son los pulgares) | «mantenía los brazos tensamente estirados a lo largo de las costuras, con los pulgares separados» | gramática española | sí |
| 1 | аккуратно, с края… сел на нее | «se sentó en él cuidadosamente, por el borde» | «en el borde» | calco | sí |
| 3 | черными глянцевито-блестящими глазами | «ojos negros lustrosamente brillantes» | «ojos negros, de un brillo lustroso» | calco | sí |
| 3 | поспешно отвернулся | «volvió la cara apresuradamente» (no dice que la aparta) | «apartó apresuradamente la cara» | sentido | sí |
| 5 | пополнение неявившихся запасными | «la reposición de los ausentes» (rompe la repetición de неявившихся) | «el reemplazo de los que no habían comparecido por suplentes» | sentido | sí |
| 5 | вложил их в стеклянную вазу | «en una urna de cristal» | «en un jarrón de cristal» | sentido | sí |
| 5 | стал… вынимать по одному билетику | «empezó, tras remangarse… velludos, con gestos de prestidigitador, a sacar» (perífrasis partida por un inciso muy largo) | «tras remangarse…, empezó, con gestos de prestidigitador, a sacar» | calco | no |
| 5 | председатель спустил рукава | «el presidente bajó las mangas» | «se bajó las mangas» | gramática española | no |
| 6, 12 | Старичок-священник / старичок-священник | «El anciano sacerdote» (se pierde el diminutivo) | «El viejecito sacerdote» | sentido | sí |
| 8 | проговорил священник | «profirió el sacerdote» | «dijo el sacerdote» | sentido | sí |
| 9 | в своих преклонных годах | «en sus años avanzados» | «a su avanzada edad» | calco | sí |
| 9 | дело старушки | «el de la anciana» (se pierde el diminutivo) | «el de la viejecita» | sentido | no |
| 12 | «а я всё-таки буду и буду говорить» | «pues yo seguiré y seguiré hablando» (falta всё-таки) | «pues yo, de todos modos, hablaré y hablaré» | omisión | sí |
| 12 | одни крепко-крепко… держали свои щепотки | «unos apretaban muy fuerte… y mantenían… sus dedos juntos» («apretaban» sin objeto, se pierden крепко-крепко y la pinza) | «unos mantenían muy, muy apretados los dedos en pinza» | omisión | sí |
| 12 | выбрать старшину | «elegir un decano» (y tres veces más) | «elegir un portavoz» / «un presidente del jurado» | sentido | sí |

**Juez OpenAI** (26)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | `с оттопыренными большими пальцами` | «con los pulgares separados» | «con los pulgares salientes». | sentido | sí |
| 1 | `не взглядывая на судей и зрителей, внимательно смотрел на скамью` | «Sin mirar a los jueces ni a los espectadores, miraba atentamente el banco» | «Sin echar una mirada a los jueces ni a los espectadores, miraba atentamente el banco». | sentido | no |
| 1 | `с края` | «se sentó en él cuidadosamente, por el borde» | «se sentó con cuidado en un extremo del banco». «Por el borde» indica un recorrido o una vía. | calco | sí |
| 1 | `стал шевелить мускулами в щеках` | «empezó a mover los músculos en las mejillas» | «empezó a mover los músculos de las mejillas». | calco | no |
| 1 | `Голова женщины была повязана арестантской косынкой` | «La cabeza de la mujer estaba atada con un pañuelo de presa» | «La mujer llevaba un pañuelo de presa atado a la cabeza». El objeto atado es el pañuelo. | calco | no |
| 3 | `глянцевито-блестящими` | «lustrosamente brillantes» | «lustrosos». | calco | sí |
| 3 | `поспешно отвернулся` | «volvió la cara apresuradamente» | «se volvió apresuradamente hacia otro lado». | omisión | sí |
| 5 | `перечисление присяжных заседателей` | «la enumeración de los miembros del jurado» | «se pasó lista a los miembros del jurado». | calco | no |
| 5 | `пополнение неявившихся запасными` | «la reposición de los ausentes con suplentes» | «se cubrieron con suplentes las vacantes de quienes no habían comparecido». Se cubren los puestos de los ausentes. | calco | sí |
| 5 | `в стеклянную вазу` | «en una urna de cristal» | «en un jarrón de cristal». El ruso describe la forma del recipiente. | sentido | sí |
| 6, 12 | `Старичок-священник` / `старичок-священник` | «El anciano sacerdote» / «el anciano sacerdote» | «El viejecito sacerdote» / «el viejecito sacerdote». Se conserva el diminutivo en las dos apariciones. | omisión | sí |
| 8 | `проговорил священник` | «profirió el sacerdote» | «dijo el sacerdote». La invitación del ruso lleva un verbo de habla sin el énfasis de «profirió». | sentido | sí |
| 9 | `в своих преклонных годах` | «en sus años avanzados» | «a su avanzada edad». | calco | sí |
| 9 | `он привел к присяге` / `приводить людей к присяге над Евангелием` | «había tomado juramento» / «hacer jurar a la gente sobre el Evangelio» | «había tomado juramento» / «tomar juramento a la gente sobre el Evangelio». | omisión | no |
| 9 | `часто при этом знакомясь с хорошими господами` | «conociendo a menudo en ella a buenos señores» | «en la que a menudo conocía a buenos señores». | calco | no |
| 9 | `Теперь он не без удовольствия познакомился` | «Ahora había conocido no sin agrado» | «Ahora conoció, no sin agrado». El original no marca anterioridad. | aspecto verbal | no |
| 9 | `старушки с огромными цветами на шляпке` | «la anciana de las enormes flores en el sombrero» | «la viejecita de las enormes flores en el sombrerito». Se recuperan los dos diminutivos. | omisión | no |
| 10 | `епитрахили` | «la epitrachelion» | «la estola sacerdotal ortodoxa», o «el epitraquelio» con la nota explicativa. | calco | sí |
| 11 | `Теперь повторяйте за мной` | «Ahora repitan conmigo» | «Ahora repitan lo que yo diga». | sentido | no |
| 12 | `очень определенно и высоко` | «muy decidida y altamente» | «con mucha firmeza y en alto». «En alto» indica la altura física de las manos. | calco | sí |
| 12 | `как будто с задором` | «como con brío» | «como con aire de desafío». | sentido | no |
| 12 | `а я всё-таки буду и буду говорить` | «pues yo seguiré y seguiré hablando» | «pues yo, de todos modos, hablaré y hablaré». Se recupera la insistencia de «всё-таки» y la repetición del original. | omisión | sí |
| 12 | `крепко-крепко` | «muy fuerte» | «bien apretados, bien apretados». Se recupera la repetición enfática. | omisión | sí |
| 12 | `держали свои щепотки, а другие распускали их и опять собирали` | «mantenían […] sus dedos juntos, mientras que otros los soltaban y volvían a juntarlos» | «mantenían los dedos juntos como para tomar una pizca, mientras que otros los separaban y volvían a juntarlos». | omisión | sí |
| 15 | `спрашивать подсудимых через председателя` | «interrogar a los acusados por medio del presidente» | «hacer preguntas a los acusados por medio del presidente». | sentido | no |
| 15 | `чтобы они судили не ложно, а справедливо` | «que juzgaran no falsamente, sino con justicia» | «que juzgaran no contra la verdad, sino con justicia». | calco | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · держал руки с оттопыренными большими пальцами, напряженно вытянутыми по швам · gramática española · **menor** | 1 · `с оттопыренными большими пальцами` · sentido · **menor** |
| 2 | 1 · аккуратно, с края… сел на нее · calco · **menor** | 1 · `с края` · calco · **menor** |
| 3 | 3 · черными глянцевито-блестящими глазами · calco · **menor** | 3 · `глянцевито-блестящими` · calco · **menor** |
| 4 | 3 · поспешно отвернулся · sentido · **menor** | 3 · `поспешно отвернулся` · omisión · **menor** |
| 5 | 5 · пополнение неявившихся запасными · sentido · **menor** | 5 · `пополнение неявившихся запасными` · calco · **menor** |
| 6 | 5 · вложил их в стеклянную вазу · sentido · **menor** | 5 · `в стеклянную вазу` · sentido · **menor** |
| 7 | 6, 12 · Старичок-священник / старичок-священник · sentido · **menor** | 6, 12 · `Старичок-священник` / `старичок-священник` · omisión · **menor** |
| 8 | 8 · проговорил священник · sentido · **menor** | 8 · `проговорил священник` · sentido · **menor** |
| 9 | 9 · в своих преклонных годах · calco · **menor** | 9 · `в своих преклонных годах` · calco · **menor** |
| 10 | 10 · в насаленную дыру епитрахили · gramática española · **grave** | 10 · `епитрахили` · calco · **menor** |
| 11 | 11 · складывая эти пальцы в щепоть · sentido · **grave** | 11 · `складывая эти пальцы в щепоть` · sentido · **grave** |
| 12 | 12 · очень определенно и высоко · gramática española · **grave** | 12 · `очень определенно и высоко` · calco · **menor** |
| 13 | 12 · «а я всё-таки буду и буду говорить» · omisión · **menor** | 12 · `а я всё-таки буду и буду говорить` · omisión · **menor** |
| 14 | 12 · одни крепко-крепко… держали свои щепотки · omisión · **menor** | 12 · `крепко-крепко` · omisión · **menor**<br>12 · `держали свои щепотки, а другие распускали их и опять собирали` · omisión · **menor** |
| 15 | 12 · выбрать старшину · sentido · **menor** | 12 · `старшину` · sentido · **grave** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión A → OpenAI (gpt-6.2-sol).
- Juez OpenAI: versión A → OpenAI (gpt-6.2-sol).
