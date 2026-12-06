# Resultado de la evaluación a ciegas — p01-c06 (Parte I, Capítulo VI)

Informe del orquestador: solo tabula lo que dijeron los jueces; no añade juicio propio sobre las traducciones.

## Configuración

| Etiqueta | Proveedor | Modelo traductor (esfuerzo medium) |
|---|---|---|
| A | Google | gemini-4-hydrogen |
| B | OpenAI | gpt-6.2-sol |
| C | Anthropic | claude-sonnet-5-5 |

- Juez Anthropic: `claude -p` con claude-sonnet-5-5, esfuerzo medium → `juez-anthropic.md`.
- Juez OpenAI: `codex exec` con gpt-6.2-sol, esfuerzo medium → `juez-openai.md`.

## Verificación de citas rusas

Cada cita se buscó con `grep -F` en `docs/resurreccion-tolstoi-ruso.txt` (las citas con «…» o « / » se buscaron fragmento a fragmento; se quitaron las comillas envolventes y las acotaciones del juez sin cirílico).

| Juez | Filas de error | Verificadas | Descartadas |
|---|---|---|---|
| Juez Anthropic | 51 | 51 | 0 |
| Juez OpenAI | 47 | 47 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | C | 1 | 15 | 3 | 16 | 10 | Juez Anthropic |
| OpenAI (gpt-6.2-sol) | B | 4 | 13 | 3 | 10 | 6 | — |
| Google (gemini-4-hydrogen) | A | 2 | 16 | 1 | 14 | 5 | Juez OpenAI |

## Anthropic — claude-sonnet-5-5 (versión C)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 39 | сияя пластроном широко раскрытого жилета | resplandeciente con la pechera que dejaba ver el chaleco muy abierto (parece que la pechera deja ver el chaleco) | con la pechera que el chaleco muy abierto dejaba ver | gramática española | no |

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 8 | Удивительно, как не совестно | «Es asombroso, cómo no le da vergüenza» | «Es asombroso cómo no le da vergüenza». La subordinada que funciona como sujeto de «es asombroso» va unida al predicado sin coma. | gramática española | sí |
| 18, 21, 23, 25 y 27 | товарищ прокурора | «sustituto del fiscal» | «fiscal adjunto». Es el nombre de un cargo. «Sustituto» presenta a Breve como alguien que ocupa el lugar del fiscal. | sentido | no |
| 28 | на сессию уездного города | «a las sesiones en una ciudad de distrito» | «a la sesión de la capital del distrito». Se trata de una sola sesión en la cabecera administrativa. | sentido | sí |

### Errores menores

**Juez Anthropic** (15)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | большими седеющими бакенбардами | grandes patillas encanecidas | grandes patillas que empezaban a encanecer | aspecto verbal | sí |
| 1 | проезжавшей с юга в Петербург | que ahora pasaba desde el sur camino de Petersburgo | que ahora pasaba por allí, de camino del sur a Petersburgo | calco | no |
| 3 | Ничто так не поддерживает | Nada entona tanto | Nada mantiene tan bien | sentido | sí |
| 8 | Вечно опаздывает | Eternamente llega tarde | Siempre llega tarde | calco | sí |
| 8 | Удивительно, как не совестно | Es asombroso, cómo no le da vergüenza | Es asombroso cómo no le da vergüenza | gramática española (coma indebida) | sí |
| 9 | не отступит от своего | no se apartaría de lo suyo | no cedería en lo suyo | calco | sí |
| 9 | На этом он уехал | Con esto se marchó él | Con esto se marchó | calco | sí |
| 31 | поехали к женщинам | fueron donde las mujeres | fueron a ver a unas mujeres | gramática española (regionalismo) | no |
| 31 | много пили и играли до 2 часов, а потом поехали | Habían despedido …, bebieron … y jugaron …, y después fueron | habían bebido …, jugado … y después habían ido | gramática española (anterioridad) | sí |
| 31 | особенно предан православию | particularmente adicto a la ortodoxia | particularmente devoto de la ortodoxia | calco | no |
| 37 | должно было перенестись на сессию | a las sesiones | a la sesión | sentido | sí |
| 38 | о котором говорил представительный господин присяжным | de la que hablaba a los miembros del jurado el señor | de la que había hablado | aspecto verbal | sí |
| 38 | В сделанный перерыв | En el receso que se hizo | Durante el receso decretado | calco | no |
| 38 | нельзя было не отнять … и не отдать | no se podía no quitarle … y no entregárselos | no se podía dejar de quitarle … ni de entregárselos | calco | sí |
| 39 | «не нужно никих выражений преданности» | «no hacen falta ningunas muestras de devoción» | «No hace falta ninguna muestra de devoción» | gramática española | no |

**Juez OpenAI** (16)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | с большими седеющими бакенбардами | «con grandes patillas encanecidas» | «con grandes patillas que empezaban a encanecer». El participio presenta el encanecimiento en curso. | aspecto verbal | sí |
| 1 | начать и кончить раньше заседание нынешнего дня | «comenzar y terminar cuanto antes la sesión de ese día» | «empezar y terminar antes la sesión de ese día». El comparativo indica que quería adelantarla. | sentido | no |
| 3 | Ничто так не поддерживает, как обливание водою и гимнастика | «Nada entona tanto como las abluciones con agua y la gimnasia» | «Nada mantiene tan bien en forma como echarse agua por encima y hacer gimnasia». Se recuperan la idea de mantenimiento y el ejercicio concreto con agua. | sentido | sí |
| 7 | Вечно опаздывает. | «Eternamente llega tarde.» | «Siempre llega tarde». El adverbio ruso funciona aquí como reproche coloquial por un hábito. | calco | sí |
| 9 | не отступит от своего | «no se apartaría de lo suyo» | «se mantendría firme en su postura». La fórmula rusa indica que él se niega a ceder. | calco | sí |
| 9 | то и обеда не будет, чтобы он и не ждал обеда дома | «tampoco habría comida, que no esperara siquiera comer en casa» | «tampoco habría almuerzo, que ni siquiera esperara almorzar en casa». La amenaza se refiere al almuerzo. | sentido | no |
| 9 | На этом он уехал | «Con esto se marchó él» | «Con eso se fue en un vehículo». El verbo indica que se fue en un medio de transporte, cuyo tipo queda indeterminado. | omisión | sí |
| 9 | густые и длинные седеющие бакенбарды | «las espesas y largas patillas encanecidas» | «las espesas y largas patillas que empezaban a encanecer». Se mantiene el proceso descrito también en el párrafo 1. | aspecto verbal | no |
| 13 | а потом уехать | «y después marcharse» | «y después irse en un vehículo». Se conserva la misma indicación de desplazamiento que en el párrafo 9. | omisión | sí |
| 23 | Они провожали товарища | «Habían despedido a un compañero» | «Estaban despidiendo a un compañero». La despedida se presenta como la actividad que enmarca la bebida y el juego. | aspecto verbal | no |
| 23 | теперь хотел пробежать его | «ahora quería recorrerla por encima» | «ahora quería leerla por encima». El verbo ruso se refiere aquí a una lectura rápida del expediente. | calco | no |
| 28 | где состав присяжных был интеллигентный | «donde la composición del jurado era culta» | «donde el jurado estaba compuesto por gente instruida». La cualidad corresponde a quienes integran el jurado. | calco | no |
| 29 | о котором говорил представительный господин присяжным | «de la que hablaba a los miembros del jurado el señor de aspecto imponente» | «de la que había hablado a los miembros del jurado el señor de aspecto imponente». Es una referencia a la conversación anterior. | aspecto verbal | sí |
| 29 | нельзя было не отнять имущество у старушки и не отдать его дельцу | «no se podía no quitarle los bienes a la viejecita y no entregárselos al negociante» | «no se podía dejar de quitarle los bienes a la viejecita ni de entregárselos al negociante». Se conserva la doble necesidad con una construcción natural en español. | calco | sí |
| 29 | что ж это будет? | «¿Qué va a ser esto?» | «¿Pero qué va a pasar?». La anciana pregunta por lo que ocurrirá. | calco | no |
| 30 | старушка с цветами осталась не при чем, а делец | «la viejecita de las flores se quedara sin nada, y que el negociante» | «la viejecita de las flores se quedara sin nada, mientras que el negociante». El enlace ruso subraya el contraste entre los dos resultados. | omisión | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · большими седеющими бакенбардами · aspecto verbal · **menor** | 1 · с большими седеющими бакенбардами · aspecto verbal · **menor** |
| 2 | 3 · Ничто так не поддерживает · sentido · **menor** | 3 · Ничто так не поддерживает, как обливание водою и гимнастика · sentido · **menor** |
| 3 | 8 · Вечно опаздывает · calco · **menor** | 7 · Вечно опаздывает. · calco · **menor** |
| 4 | 8 · Удивительно, как не совестно · gramática española (coma indebida) · **menor** | 8 · Удивительно, как не совестно · gramática española · **grave** |
| 5 | 9 · не отступит от своего · calco · **menor** | 9 · не отступит от своего · calco · **menor** |
| 6 | 9 · На этом он уехал · calco · **menor** | 9 · На этом он уехал · omisión · **menor** |
| 7 | 31 · много пили и играли до 2 часов, а потом поехали · gramática española (anterioridad) · **menor** | 13 · а потом уехать · omisión · **menor** |
| 8 | 37 · должно было перенестись на сессию · sentido · **menor** | 28 · на сессию уездного города · sentido · **grave** |
| 9 | 38 · о котором говорил представительный господин присяжным · aspecto verbal · **menor** | 29 · о котором говорил представительный господин присяжным · aspecto verbal · **menor** |
| 10 | 38 · нельзя было не отнять … и не отдать · calco · **menor** | 29 · нельзя было не отнять имущество у старушки и не отдать его дельцу · calco · **menor** |

## OpenAI — gpt-6.2-sol (versión B)

### Errores graves

**Juez Anthropic** (4)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | Вот и живи хорошей, нравственной жизнью | Así que lleva una vida buena, moral (se lee como «él lleva una vida moral») | Anda, vive una vida buena, moral | sentido | sí |
| 31 | Они провожали товарища | Estaban despidiendo a un compañero (se sitúa en el presente del relato) | Habían estado despidiendo a un compañero | aspecto verbal | no |
| 31 | Секретарь же нарочно, зная, что он не читал дела | sabiendo que no había leído el expediente (se entiende que no lo había leído el secretario) | sabiendo que él no había leído | omisión / gramática española | no |
| 39 | старушка с цветами осталась не при чем | la anciana de las flores quedara al margen | la viejecita de las flores se quedara sin nada | sentido | sí |

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | Вот и живи хорошей, нравственной жизнью | «Así que lleva una vida buena, moral» | «Anda, lleva una vida buena, moral». El giro introduce una exhortación irónica que el personaje se dirige a sí mismo. «Así que lleva» se lee fácilmente como una conclusión sobre el presidente. | sentido | sí |
| 19 | плоскость руки была перпендикулярна к направлению его хода | «el plano del brazo quedaba perpendicular a la dirección en que avanzaba» | «el plano de la mano quedaba perpendicular a la dirección en que avanzaba». La superficie plana que sirve de referencia es la mano. | sentido | sí |
| 30 | старушка с цветами осталась не при чем, а делец | «la anciana de las flores quedara al margen y que el negociante» | «la viejecita de las flores se quedara sin nada, mientras que el negociante». La frase contrapone lo que perdió ella a lo que obtuvo él. | sentido | sí |

### Errores menores

**Juez Anthropic** (13)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3 | сделать мулинэ | el *moulinet* [molinete] (el ruso lo escribe en cirílico, no es una frase en francés) | el molinete | añadido (formato) | no |
| 5 | В комнату вошел | Entró en el despacho | Entró en la habitación | sentido | no |
| 9 | Она просила дать ей вперед | Ella le pidió que le adelantara dinero | Ella le pedía que le diera un adelanto | aspecto verbal | sí |
| 9 | чтобы он и не ждал обеда дома | que no esperara almorzar en casa | que ni siquiera esperara almorzar en casa | omisión | no |
| 10, 31 | принес какое-то дело / дело об отравлении | un expediente / el expediente del envenenamiento (alterna con «causa») | causa en todos los casos | sentido (repetición de дело) | no |
| 15 | сообразив, что это такое дело | calculando que era una causa | tras calcular que era una causa | aspecto verbal | no |
| 23 | плоскость руки | el plano del brazo | el plano de la mano | sentido | sí |
| 31 | много пили и играли до 2 часов, а потом поехали | bebieron mucho y jugaron …, y luego fueron | habían bebido mucho y jugado …, y luego habían ido | gramática española (anterioridad) | sí |
| 31 | все служащие в России немцы | los alemanes al servicio del Estado en Rusia | los alemanes que sirven en Rusia | añadido | sí |
| 38 | гениальный адвокат | el genial abogado (como si ya se hubiera mencionado) | un abogado genial | sentido | no |
| 38 | та самая старушка / Старушка была толстая женщина | la misma anciana / La anciana (se pierde el diminutivo, en todo el párrafo y el siguiente) | viejecita | sentido | sí |
| 38 | что ж это будет? | ¿Qué va a pasar? | ¿Qué va a ser esto? | sentido (repetición) | no |
| 39 | сияя пластроном широко раскрытого жилета и самодовольным лицом | con el brillo del plastrón que se veía por el chaleco muy abierto y el de su cara | resplandeciente con la pechera que el chaleco muy abierto dejaba ver y con el rostro satisfecho de sí mismo | gramática española | no |

**Juez OpenAI** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 9 | Она просила дать ей вперед | «Ella le pidió que le adelantara dinero» | «Ella le pidió que se lo diera por adelantado». Lo que pide que le adelante es la asignación mensual que acaba de mencionarse. | sentido | sí |
| 9 | не отступит от своего | «se mantendría en lo dicho» | «se mantendría firme en su postura». El ruso alude a su postura, sin mencionar una declaración previa. | sentido | no |
| 9 | На этом он уехал | «Con eso se marchó» | «Con eso se fue en un vehículo». El verbo indica que se fue en un medio de transporte, cuyo tipo queda indeterminado. | omisión | no |
| 13 | сказал председатель, сообразив | «dijo el presidente, calculando» | «dijo el presidente al darse cuenta». La conclusión se presenta como alcanzada al hablar. | aspecto verbal | no |
| 13 | а потом уехать | «y que después podría marcharse» | «y después podría irse en un vehículo». Se conserva la misma indicación de desplazamiento que en el párrafo 9. | omisión | sí |
| 23 | как все служащие в России немцы | «como todos los alemanes al servicio del Estado en Rusia» | «como todos los alemanes que prestaban servicio en Rusia». La traducción explicita un empleador que la frase rusa deja implícito. | añadido | sí |
| 28 | По уговору же с председателем | «Según lo acordado con el presidente» | «En cambio, según lo acordado con el presidente». La partícula rusa contrapone el traslado pactado al posible resultado de ver la causa allí. | omisión | no |
| 29 | В сделанный перерыв | «Durante el receso» | «Durante el receso que se hizo». El participio explicita que se hizo una pausa en la vista. | omisión | no |
| 29–30 | старушка | «anciana» | Repetir «viejecita». Se conserva el diminutivo que emplea el narrador cada vez que vuelve a nombrarla. | omisión | sí |
| 30 | выражений преданности | «manifestaciones de adhesión» | «muestras de devoción». El ruso expresa una entrega personal más intensa que la adhesión. | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 9 · Она просила дать ей вперед · aspecto verbal · **menor** | 9 · Она просила дать ей вперед · sentido · **menor** |
| 2 | 9 · Вот и живи хорошей, нравственной жизнью · sentido · **grave** | 9 · Вот и живи хорошей, нравственной жизнью · sentido · **grave** |
| 3 | 23 · плоскость руки · sentido · **menor** | 19 · плоскость руки была перпендикулярна к направлению его хода · sentido · **grave** |
| 4 | 31 · много пили и играли до 2 часов, а потом поехали · gramática española (anterioridad) · **menor** | 13 · а потом уехать · omisión · **menor** |
| 5 | 31 · все служащие в России немцы · añadido · **menor** | 23 · как все служащие в России немцы · añadido · **menor** |
| 6 | 38 · та самая старушка / Старушка была толстая женщина · sentido · **menor**<br>39 · старушка с цветами осталась не при чем · sentido · **grave** | 29–30 · старушка · omisión · **menor**<br>30 · старушка с цветами осталась не при чем, а делец · sentido · **grave** |

## Google — gemini-4-hydrogen (versión A)

### Errores graves

**Juez Anthropic** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | потом три раза легко присел | se agachó ligeramente tres veces | se agachó tres veces con facilidad | sentido | sí |
| 31 | Секретарь же нарочно, зная, что он не читал дела об отравлении | El secretario, en cambio, adrede, sabiendo que no había leído la causa (se entiende que no la había leído el secretario) | sabiendo que él (Breve) no la había leído | omisión / gramática española | no |

**Juez OpenAI** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 30 | сияя пластроном широко раскрытого жилета | «resplandeciendo con la pechera del chaleco ampliamente abierto» | «luciendo la pechera de la camisa que dejaba ver el chaleco muy abierto». El chaleco abierto deja ver la pechera. | sentido | sí |

### Errores menores

**Juez Anthropic** (16)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | эту рыженькую Клару Васильевну | aquella pelirroja Klara Vasílievna | aquella pelirrojita Klara Vasílievna | sentido | sí |
| 1 | с которой у него прошлым летом на даче завязался роман | con quien el verano pasado en la dacha se había entablado un romance | con quien el verano anterior había entablado un romance en la dacha | calco | no |
| 8 | как не совестно | [N. del T.: Lit. … «cómo no tiene conciencia moral / escrúpulos»] | Suprimir la nota; la glosa «literal» no corresponde a la construcción impersonal | añadido | sí |
| 9 | с женой за то, что жена израсходовала | con su mujer porque ella había gastado | con su mujer porque su mujer había gastado | omisión (repetición) | no |
| 9 | данные ей на месяц деньги | el dinero que se le daba para el mes | el dinero que se le había dado para el mes | aspecto verbal | no |
| 9 | Она просила дать ей вперед | Ella le pidió que se lo diera por adelantado | Ella le pedía que se lo diera por adelantado | aspecto verbal | no |
| 9 | На этом он уехал | Con esto él se marchó | Con esto se marchó | calco | sí |
| 15 | сообразив, что это такое дело | calculando que era una causa tal | tras calcular que era una causa tal | aspecto verbal | no |
| 19 y ss. | Бреве | Brevé | Breve | sentido (nombre propio) | no |
| 23 | плоскость руки была перпендикулярна | la palma quedaba perpendicular | el plano de la mano quedaba perpendicular | sentido | no |
| 25 | Михаил Петрович просил узнать | Mijaíl Petróvich pidió averiguar | Mijaíl Petróvich pedía que averiguara | calco | no |
| 31 | все служащие в России немцы | los alemanes al servicio en Rusia | los alemanes que sirven en Rusia | calco | no |
| 33 | Ну, а как же о скопцах? | ¿Y qué hay de la de los *skoptsý*? | Bueno, ¿y qué hay de la de los *skoptsý*? | omisión | no |
| 38 | в которой шло то дело | en la que se desarrollaba aquel asunto | aquella causa | sentido (repetición de дело) | no |
| 39 | сияя пластроном широко раскрытого жилета | resplandeciendo con la pechera del chaleco ampliamente abierto | resplandeciendo con la pechera de la camisa que el chaleco muy abierto dejaba ver | sentido | sí |
| 39 | не нужно никих выражений преданности | No hacen falta muestras de devoción | No hace falta ninguna muestra de devoción | omisión | no |

**Juez OpenAI** (14)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | эту рыженькую Клару Васильевну | «aquella pelirroja Klara Vasílievna» | «aquella pelirrojita Klara Vasílievna». El diminutivo conserva el matiz familiar. | omisión | sí |
| 2 | вбок | «hacia los lados» | «hacia un lado». El ruso indica una dirección lateral. | sentido | no |
| 2 | три раза легко присел | «se agachó ligeramente tres veces» | «se agachó tres veces con ligereza». El adverbio indica cómo se agachó. | sentido | sí |
| 3 | Ничто так не поддерживает, как обливание водою и гимнастика | «Nada mantiene tan bien como las abluciones de agua y la gimnasia» | «Nada mantiene tan bien en forma como echarse agua por encima y hacer gimnasia». El contexto aclara qué se mantiene, y el sustantivo ruso designa la acción de echarse agua por encima. | calco | no |
| 8 | Удивительно, как не совестно | «Es asombroso cómo no le da vergüenza» y la glosa «Lit., […] “cómo no tiene conciencia moral / escrúpulos”» | Conservar «Es asombroso cómo no le da vergüenza» y suprimir la glosa. La expresión rusa se refiere a sentir vergüenza. | añadido | sí |
| 9 | то и обеда не будет, чтобы он и не ждал обеда дома | «tampoco habría comida, que ni siquiera esperara comida en casa» | «tampoco habría almuerzo, que ni siquiera esperara almorzar en casa». El ruso se refiere a esa comida del día. | sentido | no |
| 9 | На этом он уехал | «Con esto él se marchó» | «Con eso se fue en un vehículo». El verbo indica que se fue en un medio de transporte, cuyo tipo queda indeterminado. | omisión | sí |
| 11 | Какое же дело пустим первым? | «¿Qué causa pasaremos primero?» | «¿Qué causa veremos primero?» | calco | no |
| 13 | сказал председатель, сообразив | «dijo el presidente, calculando» | «dijo el presidente al darse cuenta». La conclusión se presenta como alcanzada al hablar. | aspecto verbal | no |
| 13 | а потом уехать | «y luego marcharse» | «y luego irse en un vehículo». Se conserva la misma indicación de desplazamiento que en el párrafo 9. | omisión | no |
| 19 | быстро шагал по коридору | «caminaba rápidamente por el pasillo» | «avanzaba deprisa a grandes pasos por el pasillo». Se pierde el modo de andar que aporta el verbo. | omisión | no |
| 28 | где состав присяжных был интеллигентный | «donde la composición de los miembros del jurado era culta» | «donde el jurado estaba compuesto por gente instruida». La cualidad corresponde a quienes integran el jurado. | calco | no |
| 28 | на сессию уездного города | «a la sesión de una ciudad de distrito» | «a la sesión de la capital del distrito». El ruso identifica la cabecera administrativa. | sentido | no |
| 29 | что ж это будет? | «¿Pero qué va a ser esto?» | «¿Pero qué va a pasar?». La anciana pregunta por lo que ocurrirá. | calco | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · эту рыженькую Клару Васильевну · sentido · **menor** | 1 · эту рыженькую Клару Васильевну · omisión · **menor** |
| 2 | 2 · потом три раза легко присел · sentido · **grave** | 2 · три раза легко присел · sentido · **menor** |
| 3 | 8 · как не совестно · añadido · **menor** | 8 · Удивительно, как не совестно · añadido · **menor** |
| 4 | 9 · На этом он уехал · calco · **menor** | 9 · На этом он уехал · omisión · **menor** |
| 5 | 39 · сияя пластроном широко раскрытого жилета · sentido · **menor** | 30 · сияя пластроном широко раскрытого жилета · sentido · **grave** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión C → Anthropic (claude-sonnet-5-5).
- Juez OpenAI: versión A → Google (gemini-4-hydrogen).
