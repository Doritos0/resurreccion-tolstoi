# Resultado de la evaluación a ciegas — p01-c06 (Parte I, Capítulo VI)

Informe del orquestador: solo tabula lo que dijeron los jueces; no añade juicio propio sobre las traducciones.

## Configuración

| Etiqueta | Proveedor | Modelo traductor | Esfuerzo |
|---|---|---|---|
| A | Google | gemini-4-hydrogen-high | high |
| B | OpenAI | gpt-6.2-sol | medium |
| C | Anthropic | claude-sonnet-5-5 | medium |

- Juez Anthropic: `claude -p` con claude-sonnet-5-5, esfuerzo medium → `juez-anthropic.md`.
- Juez OpenAI: `codex exec` con gpt-6.2-sol, esfuerzo medium → `juez-openai.md`.

## Verificación de citas rusas

Cada cita se buscó con `grep -F` en `docs/resurreccion-tolstoi-ruso.txt` (las citas con «…» o « / » se buscaron fragmento a fragmento; se quitaron las comillas envolventes y las acotaciones del juez sin cirílico).

| Juez | Filas de error | Verificadas | Descartadas |
|---|---|---|---|
| Juez Anthropic | 39 | 39 | 0 |
| Juez OpenAI | 39 | 39 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | C | 2 | 10 | 3 | 12 | 6 | Juez Anthropic, Juez OpenAI |
| OpenAI (gpt-6.2-sol) | B | 3 | 11 | 4 | 7 | 5 | — |
| Google (gemini-4-hydrogen-high) | A | 4 | 9 | 1 | 12 | 6 | — |

## Anthropic — claude-sonnet-5-5 (versión C)

### Errores graves

**Juez Anthropic** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P8 | Удивительно, как не совестно | Es asombroso, cómo no le da vergüenza | Es asombroso que no le dé vergüenza | gramática española | sí |
| P30 | «не нужно никих выражений преданности» | «no hacen falta ningunas muestras de devoción» | «No hace falta ninguna muestra de devoción» | gramática española | no |

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 8 | «Удивительно, как не совестно» | «Es asombroso, cómo no le da vergüenza» | «Es asombroso que no le dé vergüenza» | gramática española | sí |
| 23 | «Они провожали товарища» | «Habían despedido a un compañero» | «Estaban despidiendo a un compañero» | aspecto verbal | sí |
| 28 | «где будут больше крестьяне» | «donde habría más campesinos» | «donde la mayoría serían campesinos» | sentido | no |

### Errores menores

**Juez Anthropic** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P1 | с большими седеющими бакенбардами | con grandes patillas encanecidas (ya canas; lo mismo en P9) | con grandes patillas entrecanas | sentido | sí |
| P1 | проезжавшей с юга в Петербург | pasaba desde el sur camino de Petersburgo | pasaba por allí en su viaje del sur a Petersburgo | calco | no |
| P7 | Вечно опаздывает | Eternamente llega tarde | Siempre llega tarde | calco | no |
| P9 | не отступит от своего | no se apartaría de lo suyo | no se apartaría de su decisión | calco | sí |
| P9 | Вот и живи хорошей, нравственной жизнью | Y ahí tienes, vive una vida buena, moral (ambiguo: «vive» puede leerse como referido al presidente) | ¡Para que luego uno viva una vida buena, moral! | calco | no |
| P19 | махая свободной рукой так, что плоскость руки | agitando el brazo libre […] el plano de la mano (rompe la repetición de *рука*) | agitando la mano libre […] el plano de la mano | sentido | no |
| P23 | Они провожали товарища | Habían despedido a un compañero (puede entenderse como «destituido») | Habían estado en la despedida de un compañero | sentido | sí |
| P23 | особенно предан православию | particularmente adicto a la ortodoxia | particularmente devoto de la ortodoxia | calco | no |
| P28 | где состав присяжных был интеллигентный | la composición del jurado era culta | la composición de los miembros del jurado era culta | glosario | sí |
| P29 | нельзя было не отнять имущество у старушки и не отдать его дельцу | no se podía no quitarle los bienes […] y no entregárselos | era imposible no quitarle los bienes […] y no entregárselos | calco | sí |

**Juez OpenAI** (12)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1, 9 | «седеющими бакенбардами» (1), «седеющие бакенбарды» (9) | «patillas encanecidas» | «patillas que iban encaneciendo» | sentido | sí |
| 3 | «обливание водою» | «las abluciones con agua» | «echarse agua por encima» | sentido | no |
| 3 | «перед долгим сидением заседания» | «antes de la larga permanencia sentado en una sesión» | «antes de pasar largo rato sentado durante la sesión» | calco | no |
| 9 | «не отступит от своего» | «no se apartaría de lo suyo» | «no cedería» | calco | sí |
| 10 | «принес какое-то дело» | «trajo cierta causa» | «trajo el expediente de una causa» | calco | no |
| 18, 21, 23, 25, 27 | «товарищ прокурора» | «sustituto del fiscal» | «fiscal adjunto» | sentido | no |
| 23 | «теперь хотел пробежать его» | «ahora quería recorrerla por encima» | «ahora quería leerla por encima» | calco | no |
| 24 | «о скопцах» | La nota añade «perseguida por la ley» | Suprimir «perseguida por la ley» de la nota | añadido | no |
| 28 | «где состав присяжных был интеллигентный» | «donde la composición del jurado era culta» | «donde los miembros del jurado eran gente instruida» | calco | sí |
| 28 | «на сессию уездного города» | «a las sesiones en una ciudad de distrito» | «a la sesión en la capital del distrito» | sentido | no |
| 29 | «нельзя было не отнять имущество у старушки и не отдать его дельцу» | «no se podía no quitarle los bienes a la viejecita y no entregárselos al negociante» | «era imposible evitar que le quitaran los bienes a la viejecita y se los entregaran al negociante» | calco | sí |
| 29 | «что ж это будет?» | «¿Qué va a ser esto?» | «¿Qué va a pasar?» | calco | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P1 · с большими седеющими бакенбардами · sentido · **menor** | 1, 9 · «седеющими бакенбардами» (1), «седеющие бакенбарды» (9) · sentido · **menor** |
| 2 | P8 · Удивительно, как не совестно · gramática española · **grave** | 8 · «Удивительно, как не совестно» · gramática española · **grave** |
| 3 | P9 · не отступит от своего · calco · **menor** | 9 · «не отступит от своего» · calco · **menor** |
| 4 | P23 · Они провожали товарища · sentido · **menor** | 23 · «Они провожали товарища» · aspecto verbal · **grave** |
| 5 | P28 · где состав присяжных был интеллигентный · glosario · **menor** | 28 · «где состав присяжных был интеллигентный» · calco · **menor** |
| 6 | P29 · нельзя было не отнять имущество у старушки и не отдать его дельцу · calco · **menor** | 29 · «нельзя было не отнять имущество у старушки и не отдать его дельцу» · calco · **menor** |

## OpenAI — gpt-6.2-sol (versión B)

### Errores graves

**Juez Anthropic** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P9 | Вот и живи хорошей, нравственной жизнью | Así que lleva una vida buena, moral (atribuye la vida moral al presidente y pierde la ironía) | ¡Para que luego uno viva una vida buena, moral! | sentido | sí |
| P30 | сияя пластроном широко раскрытого жилета и самодовольным лицом | con el brillo del plastrón que se veía por el chaleco muy abierto y el de su cara satisfecha de sí mismo | resplandeciente con la pechera del chaleco muy abierto y con el rostro satisfecho de sí mismo | gramática española | no |
| P30 | старушка с цветами осталась не при чем | que la anciana de las flores quedara al margen | que la viejecita de las flores se quedara sin nada | sentido | sí |

**Juez OpenAI** (4)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | «Вот и живи хорошей, нравственной жизнью» | «Así que lleva una vida buena, moral» | «¡Anda, vive una vida buena, moral!» | sentido | sí |
| 19 | «плоскость руки была перпендикулярна к направлению его хода» | «el plano del brazo quedaba perpendicular a la dirección en que avanzaba» | «el plano de la mano quedaba perpendicular a la dirección en que avanzaba» | sentido | no |
| 28 | «где будут больше крестьяне» | «donde habría más campesinos» | «donde la mayoría serían campesinos» | sentido | no |
| 30 | «старушка с цветами осталась не при чем» | «la anciana de las flores quedara al margen» | «la viejecita de las flores se quedara sin nada» | sentido | sí |

### Errores menores

**Juez Anthropic** (11)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P1 | с большими седеющими бакенбардами | de grandes patillas que empezaban a encanecer | de grandes patillas entrecanas | añadido | no |
| P2 | он защелкнул дверь | echó el pestillo | echó el pestillo a la puerta | omisión | no |
| P5 | В комнату вошел | Entró en el despacho | Entró en la habitación | sentido | no |
| P9 | Она просила дать ей вперед | Ella le pidió que le adelantara dinero | Ella le pedía que le adelantara dinero | aspecto verbal | sí |
| P9 | На этом он уехал | Con eso se marchó (tras «Su mujer dijo…», el sujeto parece ser ella) | Con eso se marchó él | sentido | no |
| P10 | принес какое-то дело | trajo un expediente (rompe la repetición de *дело* = causa; lo mismo en P23: «el expediente del envenenamiento», dos veces) | trajo una causa; la causa del envenenamiento | sentido | no |
| P16 | — Здесь, — отвечал секретарь | respondió el secretario (en P7 el mismo *отвечал* es «respondía») | respondía el secretario | aspecto verbal | sí |
| P23 | Они провожали товарища | Estaban despidiendo a un compañero | Habían estado despidiendo a un compañero | gramática española | no |
| P23 | все служащие в России немцы | todos los alemanes al servicio del Estado en Rusia | todos los alemanes que sirven en Rusia | añadido | sí |
| P28 | где состав присяжных был интеллигентный | cuyo jurado estaba compuesto por gente instruida | donde la composición de los miembros del jurado era instruida | glosario | no |
| P29 | вышла та самая старушка (y las demás apariciones de *старушка*) | la misma anciana | aquella misma viejecita / ancianita | sentido | sí |

**Juez OpenAI** (7)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | «Она просила дать ей вперед» | «Ella le pidió que le adelantara dinero» | «Ella le pedía que le adelantara dinero» | aspecto verbal | sí |
| 9 | «не отступит от своего» | «se mantendría en lo dicho» | «no cedería» | sentido | no |
| 16 | «отвечал секретарь» | «respondió el secretario» | «respondía el secretario» | aspecto verbal | sí |
| 23 | «как все служащие в России немцы» | «como todos los alemanes al servicio del Estado en Rusia» | «como todos los alemanes que prestaban servicio en Rusia» | añadido | sí |
| 29 | «о котором говорил представительный господин присяжным» | «de la que había hablado a los miembros del jurado el caballero de porte distinguido» | «de la que hablaba a los miembros del jurado el caballero de porte distinguido» | aspecto verbal | no |
| 29, 30 | «старушка» | «anciana» | «viejecita» en las apariciones de ambos párrafos | omisión | sí |
| 30 | «выражений преданности» | «manifestaciones de adhesión» | «muestras de devoción» | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P9 · Она просила дать ей вперед · aspecto verbal · **menor** | 9 · «Она просила дать ей вперед» · aspecto verbal · **menor** |
| 2 | P9 · Вот и живи хорошей, нравственной жизнью · sentido · **grave** | 9 · «Вот и живи хорошей, нравственной жизнью» · sentido · **grave** |
| 3 | P16 · — Здесь, — отвечал секретарь · aspecto verbal · **menor** | 16 · «отвечал секретарь» · aspecto verbal · **menor** |
| 4 | P23 · все служащие в России немцы · añadido · **menor** | 23 · «как все служащие в России немцы» · añadido · **menor** |
| 5 | P29 · вышла та самая старушка (y las demás apariciones de *старушка*) · sentido · **menor**<br>P30 · старушка с цветами осталась не при чем · sentido · **grave** | 29, 30 · «старушка» · omisión · **menor**<br>30 · «старушка с цветами осталась не при чем» · sentido · **grave** |

## Google — gemini-4-hydrogen-high (versión A)

### Errores graves

**Juez Anthropic** (4)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P2 | потом три раза легко присел | luego se agachó ligeramente en cuclillas tres veces | luego se puso en cuclillas con facilidad tres veces | sentido | sí |
| P9 | Вот и живи хорошей, нравственной жизнью | ¡Y así vive una vida buena, moral! (parece decir que el presidente vive así) | ¡Para que luego uno viva una vida buena, moral! | sentido | sí |
| P29 | всё повторяла: «что ж это будет? | repetía sin cesar: «¿qué va a ser esto? | repetía sin cesar: «¿Qué va a ser esto? | gramática española | sí |
| P30 | как бы говорил: «не нужно никих выражений преданности» | como que decía: «no hace falta ninguna expresión de devoción» | como si dijera: «No hace falta ninguna expresión de devoción» | gramática española | no |

**Juez OpenAI** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | «Вот и живи хорошей, нравственной жизнью» | «¡Y así vive una vida buena, moral!» | «¡Anda, vive una vida buena, moral!» | sentido | sí |

### Errores menores

**Juez Anthropic** (9)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P1 | с большими седеющими бакенбардами | con grandes patillas que encanecían | con grandes patillas entrecanas | calco | no |
| P1 | заседание нынешнего дня | la sesión del día de hoy | la sesión de ese día | calco | no |
| P3 | Ничто так не поддерживает | Nada sostiene tanto | Nada mantiene tanto en forma | calco | sí |
| P9 | Она просила дать ей вперед | Ella pedía que le diera por adelantado | Ella pedía que le diera un adelanto | calco | no |
| P9 | не отступит от своего | no cedería en lo suyo | no se apartaría de su decisión | calco | sí |
| P9 | На этом он уехал | Con esto se marchó (tras «La mujer dijo…», el sujeto parece ser ella) | Con esto se marchó él | sentido | no |
| P19 | быстро шагал по коридору | caminaba rápidamente por el corredor | caminaba rápidamente a grandes pasos por el corredor | omisión | no |
| P20 | Михаил Петрович просил узнать, готовы ли вы | Mijaíl Petróvich pidió saber si está usted listo | Mijaíl Petróvich ha pedido que averigüe si está usted listo | calco | sí |
| P30 | который сделал так, что старушка с цветами осталась не при чем | que había hecho de modo que la viejecita de las flores se quedara sin nada | que había logrado que la viejecita de las flores se quedara sin nada | calco | no |

**Juez OpenAI** (12)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | «и потом три раза легко присел» | «y luego se agachó ligeramente en cuclillas tres veces» | «y luego hizo tres sentadillas con ligereza» | calco | sí |
| 3 | «Ничто так не поддерживает, как обливание водою и гимнастика» | «Nada sostiene tanto como echarse agua y la gimnasia» | «Nada mantiene tanto en forma como echarse agua por encima y hacer gimnasia» | calco | sí |
| 3 | «перед долгим сидением заседания» | «antes de la larga sentada de la sesión» | «antes de pasar largo rato sentado durante la sesión» | calco | no |
| 9 | «не отступит от своего» | «no cedería en lo suyo» | «no cedería» | calco | sí |
| 10 | «принес какое-то дело» | «trajo una causa» | «trajo el expediente de una causa» | calco | no |
| 11 | «Какое же дело пустим первым?» | «¿Y qué causa pasaremos primero?» | «¿Y qué causa veremos primero?» | calco | no |
| 20 | «Михаил Петрович просил узнать» | «Mijaíl Petróvich pidió saber» | «Mijaíl Petróvich me pidió que averiguara» | calco | sí |
| 23 | «посоветовал председателю пустить его первым» | «había aconsejado al presidente pasarla primero» | «había aconsejado al presidente que viera primero esa causa» | calco | no |
| 23 | «Секретарь был либерального, даже радикального образа мыслей человек» | «El secretario era un hombre de modo de pensar liberal, incluso radical» | «El secretario era un hombre de ideas liberales, incluso radicales» | calco | no |
| 28 | «где состав присяжных был интеллигентный» | «donde la composición de los miembros del jurado era culta» | «donde los miembros del jurado eran gente instruida» | calco | no |
| 28 | «на сессию уездного города» | «a la sesión de la ciudad de distrito» | «a la sesión en la capital del distrito» | calco | no |
| 29 | «что ж это будет?» | «¿qué va a ser esto?» | «¿Qué va a pasar?» | calco | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P2 · потом три раза легко присел · sentido · **grave** | 2 · «и потом три раза легко присел» · calco · **menor** |
| 2 | P3 · Ничто так не поддерживает · calco · **menor** | 3 · «Ничто так не поддерживает, как обливание водою и гимнастика» · calco · **menor** |
| 3 | P9 · не отступит от своего · calco · **menor** | 9 · «не отступит от своего» · calco · **menor** |
| 4 | P9 · Вот и живи хорошей, нравственной жизнью · sentido · **grave** | 9 · «Вот и живи хорошей, нравственной жизнью» · sentido · **grave** |
| 5 | P20 · Михаил Петрович просил узнать, готовы ли вы · calco · **menor** | 20 · «Михаил Петрович просил узнать» · calco · **menor** |
| 6 | P29 · всё повторяла: «что ж это будет? · gramática española · **grave** | 29 · «что ж это будет?» · calco · **menor** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión C → Anthropic (claude-sonnet-5-5).
- Juez OpenAI: versión C → Anthropic (claude-sonnet-5-5).
