# Resultado de la evaluación a ciegas — p01-c07 (Parte I, Capítulo VII)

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
| Juez Anthropic | 37 | 37 | 0 |
| Juez OpenAI | 30 | 30 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | A | 2 | 8 | 4 | 8 | 7 | — |
| OpenAI (gpt-6.2-sol) | C | 1 | 7 | 0 | 3 | 3 | Juez Anthropic, Juez OpenAI |
| Google (gemini-4-hydrogen-high) | B | 3 | 16 | 3 | 12 | 7 | — |

## Anthropic — claude-sonnet-5-5 (versión A)

### Errores graves

**Juez Anthropic** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 25 | с нынешнего утра начал, по совету доктора, новый режим | «desde esta mañana había comenzado […] un nuevo régimen» | «esta mañana había comenzado» | gramática española | sí |
| 25 | Теперь он загадал, что если… | «Ahora se había propuesto que, si… el nuevo régimen lo curaría» | «Ahora se había planteado este augurio: si…» («proponerse que» expresa una intención, no un augurio) | sentido | sí |

**Juez OpenAI** (4)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 5 | то через pince-nez, то сквозь него | ya a través del *pince-nez*, ya por encima de él | ya por el *pince-nez*, ya a través de él. Las dos preposiciones rusas indican que mira a través de las lentes. | sentido | no |
| 26 | сели на свои резные кресла за покрытый зеленым сукном стол | se sentaron en sus sillones tallados ante la mesa cubierta con el paño verde | se sentaron en sus sillones tallados detrás de la mesa cubierta con el paño verde | sentido | no |
| 26 | товарищ прокурора | el sustituto del fiscal | el fiscal adjunto. El ruso designa el cargo que ocupa. | sentido | no |
| 26 | Прокурор этот только что четвертый раз обвинял. | Este fiscal no había ejercido la acusación más que por cuarta vez. | Apenas era la cuarta vez que este fiscal ejercía la acusación. | gramática española | sí |

### Errores menores

**Juez Anthropic** (8)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | он до сих пор держался на нем | «hasta ahora se mantenía en él» | «hasta entonces se mantenía en él» / «aún se mantenía en él» | calco | no |
| 19 | яркий портрет во весь рост генерала | «un vivo retrato de cuerpo entero de un general» | «un retrato de colores vivos y de cuerpo entero de un general» («vivo retrato de» significa «parecido exacto») | sentido | sí |
| 25 | большими, вниз оттянутыми, добрыми глазами | «ojos grandes, bondadosos, tirados hacia abajo» | «ojos grandes, bondadosos, estirados hacia abajo» | calco | sí |
| 26 | вышедших на возвышение | «salidos al estrado» | «que habían salido al estrado» | gramática española | no |
| 26 | Прокурор этот только что четвертый раз обвинял | «no había ejercido la acusación más que por cuarta vez» | «apenas ejercía la acusación por cuarta vez» | gramática española | sí |
| 26 | добиваться обвинения по всем делам, по которым он будет обвинять | «lograr la condena […] acusar» | Conservar la raíz repetida: «lograr que prosperara la acusación […] acusar» | sentido (repetición perdida) | no |
| 26 | приготовиться к делу / Сущность дела / по всем делам / из дела | «caso», «causa», «causas», «expediente» | «causa» en todos los casos | sentido (repetición perdida) | sí |
| 27 | Ему хотелось поговорить… и прежде разговора хотелось ознакомиться | «Tenía ganas de hablar […] quería familiarizarse» | «Tenía ganas de hablar […] tenía ganas de familiarizarse» | sentido (repetición perdida) | sí |

**Juez OpenAI** (8)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 18 | пропуская друг друга в дверях | cediéndose el paso en las puertas | cediéndose el paso en la puerta | sentido | no |
| 19 | яркий портрет | un vivo retrato | un retrato de vivos colores | sentido | sí |
| 19 | отставившего ногу и держащегося за саблю | que adelantaba un pie y se sujetaba el sable | que tenía una pierna apartada de la otra y se agarraba al sable. El ruso indica que separa una pierna, sin precisar que la adelante. | sentido | no |
| 25 | с большими, вниз оттянутыми, добрыми глазами | de ojos grandes, bondadosos, tirados hacia abajo | de ojos grandes, alargados hacia abajo y bondadosos | calco | sí |
| 25 | с нынешнего утра начал | desde esta mañana había comenzado | esta misma mañana había comenzado. La expresión sitúa el inicio del régimen esa mañana. | calco | sí |
| 25 | Теперь он загадал, что если | Ahora se había propuesto que, si | Ahora hizo esta cábala. Si… Matvéi fija de antemano qué resultado tomará por buen augurio. | sentido | sí |
| 26 | ему нужны были еще некоторые данные, и их то он теперь поспешно и выписывал из дела | le faltaban aún algunos datos, y eran esos los que ahora extraía apresuradamente del expediente | aún necesitaba algunos datos, y esos eran precisamente los que ahora copiaba a toda prisa del expediente. El verbo ruso especifica que los anotaba por escrito. | omisión | sí |
| 27 | прежде разговора хотелось ознакомиться с нею | antes de la conversación quería familiarizarse con él | antes de la conversación quería familiarizarse con el artículo. El femenino ruso remite inequívocamente a «статья». | sentido | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 19 · яркий портрет во весь рост генерала · sentido · **menor** | 19 · яркий портрет · sentido · **menor** |
| 2 | 25 · с нынешнего утра начал, по совету доктора, новый режим · gramática española · **grave** | 25 · с нынешнего утра начал · calco · **menor** |
| 3 | 25 · большими, вниз оттянутыми, добрыми глазами · calco · **menor** | 25 · с большими, вниз оттянутыми, добрыми глазами · calco · **menor** |
| 4 | 25 · Теперь он загадал, что если… · sentido · **grave** | 25 · Теперь он загадал, что если · sentido · **menor** |
| 5 | 26 · Прокурор этот только что четвертый раз обвинял · gramática española · **menor** | 26 · Прокурор этот только что четвертый раз обвинял. · gramática española · **grave** |
| 6 | 26 · приготовиться к делу / Сущность дела / по всем делам / из дела · sentido (repetición perdida) · **menor** | 26 · ему нужны были еще некоторые данные, и их то он теперь поспешно и выписывал из дела · omisión · **menor** |
| 7 | 27 · Ему хотелось поговорить… и прежде разговора хотелось ознакомиться · sentido (repetición perdida) · **menor** | 27 · прежде разговора хотелось ознакомиться с нею · sentido · **menor** |

## OpenAI — gpt-6.2-sol (versión C)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 5 | то через pince-nez, то сквозь него | «unas veces por el *pince-nez* y otras a través de él» | «ya por encima del *pince-nez*, ya a través de él» (en C las dos alternativas dicen lo mismo) | sentido | no |

**Juez OpenAI** (0)

Ninguno.

### Errores menores

**Juez Anthropic** (7)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 2 | он до сих пор держался на нем | «hasta entonces se había mantenido en él» | «hasta entonces se mantenía en él» | aspecto verbal | no |
| 19 | отставившего ногу | «con una pierna apartada» | «con una pierna adelantada» | calco | no |
| 25 | с нынешнего утра начал… задержал его нынче дома | «aquella mañana empezó […] lo retuvo hoy en casa» (deixis incoherente) | «esta mañana había empezado […] lo había retenido hoy en casa» | gramática española | sí |
| 25 | Теперь он загадал | «Ahora se dijo que» | «Ahora se había planteado este augurio» | sentido | sí |
| 26 | поспешно и скромно опуская глаза, сели | «bajaron los ojos apresurada y modestamente y se sentaron» (acciones sucesivas) | «bajando apresurada y modestamente los ojos, se sentaron» | aspecto verbal | sí |
| 26 | приготовиться к делу / Сущность дела / по всем делам / из дела | «causa», «causa», «causas», «expediente» | «del expediente» → «de la causa» | sentido (repetición perdida) | no |
| 27 | хотелось ознакомиться с нею | «familiarizarse con el artículo» | «familiarizarse con él» | añadido | no |

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 25 | с нынешнего утра начал, по совету доктора, новый режим, и этот новый режим задержал его нынче дома | aquella mañana empezó, por consejo del médico, un nuevo régimen, y aquel nuevo régimen lo retuvo hoy en casa | aquella mañana empezó, por consejo del médico, un nuevo régimen, y ese nuevo régimen lo retuvo en casa aquel día. Las dos referencias temporales tienen el mismo punto de vista. | sentido | sí |
| 25 | Теперь он загадал, что если | Ahora se dijo que, si | Ahora hizo esta cábala. Si… El verbo indica que fija cómo interpretar el resultado del recuento como augurio. | sentido | sí |
| 26 | поспешно и скромно опуская глаза, сели | bajaron los ojos apresurada y modestamente y se sentaron | se sentaron bajando los ojos apresurada y modestamente. El gerundio ruso presenta ambos movimientos como simultáneos. | aspecto verbal | sí |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 25 · с нынешнего утра начал… задержал его нынче дома · gramática española · **menor** | 25 · с нынешнего утра начал, по совету доктора, новый режим, и этот новый режим задержал его нынче дома · sentido · **menor** |
| 2 | 25 · Теперь он загадал · sentido · **menor** | 25 · Теперь он загадал, что если · sentido · **menor** |
| 3 | 26 · поспешно и скромно опуская глаза, сели · aspecto verbal · **menor** | 26 · поспешно и скромно опуская глаза, сели · aspecto verbal · **menor** |

## Google — gemini-4-hydrogen-high (versión B)

### Errores graves

**Juez Anthropic** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 25 | с нынешнего утра начал | «desde esta mañana había comenzado» | «esta mañana había comenzado» | gramática española | sí |
| 25 | привычка загадывать всеми возможными средствами на вопросы | «hacer cábalas […] sobre las preguntas» | «buscar por todos los medios augurios que respondieran a las preguntas» («hacer cábalas sobre» es conjeturar) | sentido | no |
| 25 | Теперь он загадал, что если… | «Ahora había hecho la cábala de que si…» | «Ahora se había planteado este augurio: si…» | gramática española | no |

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 3 | — Что же, господа, собрались все? | — Pues bien, señores, ¿se han reunido todos? | —Pues bien, señores, ¿se han reunido todos? Suprimir el espacio tras la raya de apertura en todo el capítulo. | gramática española | sí |
| 3 | глядя через него | mirando por encima de él | mirando a través de los quevedos | sentido | sí |
| 5 | то через pince-nez, то сквозь него | ya por encima del *pince-nez*, ya a través de él | ya por el *pince-nez*, ya a través de él. Las dos preposiciones rusas indican que mira a través de las lentes. | sentido | no |

### Errores menores

**Juez Anthropic** (16)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | походкой на бок | «con un andar hacia un lado» | «con un andar ladeado» | calco | sí |
| 3–24 (todos los diálogos) | — Что же, господа, собрались все? | «— Pues bien…» (espacio tras la raya inicial) | «—Pues bien…» | gramática española | sí |
| 3 | надевая pince-nez и глядя через него | «mirando por encima de él» | «mirando a través de él» (discutible: «через» admite ambas lecturas, pero con unos lentes lo normal es «a través») | sentido | sí |
| 5 | Вот поверим | «Ahora comprobaremos» | «Ahora lo comprobaremos» | gramática española | no |
| 17 | — приятным жестом указывая на дверь, сказал пристав | «—señalando la puerta con un gesto amable, dijo el alguacil» | «—dijo el alguacil, señalando la puerta con un gesto amable» | calco | no |
| 19 | стояли в два ряда стулья | «había en dos filas sillas» (también en A) | «había dos filas de sillas» | calco | no |
| 19 | в роде фабричных или горничных | «como obreras de fábrica o criadas» | «con aspecto de obreras de fábrica o criadas» | sentido | no |
| 23 | в кабачок поедем | «iremos a la taberna» | «iremos a una tabernita» | sentido (diminutivo perdido) | sí |
| 24 | Ничего нет смешного | «Nada hay de gracioso» | «No tiene nada de gracioso» | calco | no |
| 25 | всегда опаздывал, — этот член был | «siempre llegaba tarde —este miembro era…» (raya que no se cierra) | «siempre llegaba tarde; este miembro era…» | gramática española | no |
| 25 | когда он входил на возвышение | «mientras entraba al estrado» | «mientras subía al estrado» | calco | no |
| 26 | стеклянные вазы | «copas de cristal» | «jarrones / recipientes de vidrio» | sentido | sí |
| 26 | лежала бумага чистая и прекрасная и вновь очиненные карандаши | «yacía papel […] y lápices» | «había papel […] y lápices» | calco | sí |
| 26 | по которым он будет обвинять | «en las que acusaría» | «en las que acusara» | gramática española | no |
| 26 | добиваться обвинения… будет обвинять | «lograr la condena […] acusaría» | Conservar la raíz repetida: «lograr que prosperara la acusación» | sentido (repetición perdida) | no |
| 27 | которую он достал и читал вчера | «que había conseguido y estado leyendo ayer» | «que había conseguido y que ayer había estado leyendo» | gramática española | no |

**Juez OpenAI** (12)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | с длинной шеей и походкой на бок | de cuello largo, con un andar hacia un lado | de cuello largo y andar ladeado. Se describe su manera de andar. | calco | sí |
| 2 | потому что пил запоем | porque bebía por rachas | porque tenía rachas de beber sin parar. Conviene conservar en el relato la intensidad que la versión solo explica en la nota. | sentido | no |
| 18 | пропуская друг друга в дверях | cediéndose el paso unos a otros en las puertas | cediéndose el paso unos a otros en la puerta | sentido | no |
| 19 | отставившего ногу | con una pierna adelantada | con una pierna apartada de la otra | sentido | no |
| 23 | в кабачок | a la taberna | a la tabernita | omisión | sí |
| 25 | с нынешнего утра начал | desde esta mañana había comenzado | esta misma mañana había comenzado. La expresión sitúa el inicio del régimen esa mañana. | calco | sí |
| 25 | ровно на двадцать седьмом подошел к креслу | exactamente en el vigésimo séptimo se acercó al sillón | llegó al sillón justo en el vigésimo séptimo paso. Ahí termina el recuento porque alcanza el sillón. | sentido | no |
| 26 | стеклянные вазы, в которых бывают в буфетах конфеты | copas de cristal como aquellas en que suele haber caramelos en los bufés | recipientes de vidrio como los que en los aparadores suelen contener caramelos. Aquí «буфетах» designa muebles y «вазы», recipientes para guardar o exhibir los caramelos. | sentido | sí |
| 26 | и лежала бумага чистая и прекрасная и вновь очиненные карандаши разных размеров | y yacía papel limpio y magnífico y lápices recién afilados de distintos tamaños | y había papel limpio y magnífico y lápices recién afilados de distintos tamaños | calco | sí |
| 26 | Прокурор этот только что четвертый раз обвинял. | Este fiscal apenas acusaba por cuarta vez. | Apenas era la cuarta vez que este fiscal ejercía la acusación. La restricción recae sobre las veces que había acusado. | calco | no |
| 26 | выписывал из дела | copiaba […] de la causa | copiaba […] del expediente. La segunda aparición de «дело» se refiere aquí a los documentos de los que saca los datos. | calco | no |
| 27 | прежде разговора хотелось ознакомиться с нею | antes de la conversación deseaba familiarizarse con él | antes de la conversación deseaba familiarizarse con el artículo. El femenino ruso remite inequívocamente a «статья». | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | 1 · походкой на бок · calco · **menor** | 1 · с длинной шеей и походкой на бок · calco · **menor** |
| 2 | 3–24 (todos los diálogos) · — Что же, господа, собрались все? · gramática española · **menor** | 3 · — Что же, господа, собрались все? · gramática española · **grave** |
| 3 | 3 · надевая pince-nez и глядя через него · sentido · **menor** | 3 · глядя через него · sentido · **grave** |
| 4 | 23 · в кабачок поедем · sentido (diminutivo perdido) · **menor** | 23 · в кабачок · omisión · **menor** |
| 5 | 25 · с нынешнего утра начал · gramática española · **grave** | 25 · с нынешнего утра начал · calco · **menor** |
| 6 | 26 · стеклянные вазы · sentido · **menor** | 26 · стеклянные вазы, в которых бывают в буфетах конфеты · sentido · **menor** |
| 7 | 26 · лежала бумага чистая и прекрасная и вновь очиненные карандаши · calco · **menor** | 26 · и лежала бумага чистая и прекрасная и вновь очиненные карандаши разных размеров · calco · **menor** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión C → OpenAI (gpt-6.2-sol).
- Juez OpenAI: versión C → OpenAI (gpt-6.2-sol).
