# Resultado de la evaluación a ciegas — p01-c07 (Parte I, Capítulo VII)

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
| Juez Anthropic | 45 | 45 | 0 |
| Juez OpenAI | 33 | 33 | 0 |

## Resumen por modelo

| Modelo | Etiqueta | Juez Anthropic: graves | Juez Anthropic: menores | Juez OpenAI: graves | Juez OpenAI: menores | Pasajes señalados por ambos | Elegido como base por |
|---|---|---|---|---|---|---|---|
| Anthropic (claude-sonnet-5-5) | C | 1 | 13 | 4 | 10 | 8 | Juez Anthropic |
| OpenAI (gpt-6.2-sol) | B | 1 | 10 | 2 | 2 | 2 | Juez OpenAI |
| Google (gemini-4-hydrogen) | A | 0 | 20 | 3 | 12 | 10 | — |

## Anthropic — claude-sonnet-5-5 (versión C)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P25 | Теперь он загадал, что… новый режим вылечит его | Ahora se había propuesto que… el nuevo régimen lo curaría | Ahora se había fijado como presagio que… («proponerse que» expresa un propósito, no un augurio) | sentido | sí |

**Juez OpenAI** (4)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 5 | глядя на вызываемых то через pince-nez, то сквозь него | «mirando a los llamados ya a través del *pince-nez*, ya por encima de él» | «mirando a los que llamaba unas veces por encima de los quevedos y otras a través de ellos». El segundo miembro ruso, «сквозь него», indica que mira a través de los cristales. | sentido | sí |
| 19 | отставившего ногу и держащегося за саблю | «que adelantaba un pie y se sujetaba el sable» | «con una pierna apartada y agarrado al sable». La pierna está apartada y el general se agarra al sable. | sentido | sí |
| 25 | Теперь он загадал, что если | «Ahora se había propuesto que, si» | «Ahora hizo la cábala de que, si…». Matvéi interpreta el número de pasos como un indicio de si sanará. | sentido | sí |
| 26 | Прокурор этот только что четвертый раз обвинял | «Este fiscal no había ejercido la acusación más que por cuarta vez» | «Aquel fiscal ejercía la acusación apenas por cuarta vez». El imperfectivo describe su cuarta actuación, la que está en curso. | aspecto verbal | sí |

### Errores menores

**Juez Anthropic** (13)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P1 | также на бок выставляемой нижней губой | con el labio inferior que sacaba también de lado | y el labio inferior sacado también hacia un lado | calco | sí |
| P5 | то через pince-nez, то сквозь него | ya a través del *pince-nez*, ya por encima de él | ya por encima del *pince-nez*, ya a través de él (*сквозь* es «a través»; la alternancia se conserva, pero invertida) | sentido | sí |
| P19 | яркий портрет | un vivo retrato | un retrato de vivos colores («vivo retrato» sugiere gran parecido) | sentido | sí |
| P19 | держащегося за саблю | se sujetaba el sable | se agarraba al sable | sentido | sí |
| P19 | в роде фабричных или горничных | del tipo de obreras de fábrica o doncellas | con aspecto de obreras de fábrica o criadas | calco | no |
| P21 | Суд идет! | ¡El tribunal entra! | ¡Entra el tribunal! | calco | no |
| P25 | вниз оттянутыми | tirados hacia abajo | caídos en las comisuras | calco | sí |
| P25 | с нынешнего утра начал | desde esta mañana había comenzado | esa mañana había comenzado | calco | sí |
| P26 | членов, вышедших на возвышение | de los miembros, salidos al estrado | de los miembros que habían salido al estrado | calco | no |
| P26 | Он также поспешно | Con la misma prisa | También él apresuradamente | omisión («también él») | no |
| P26 | Прокурор этот только что четвертый раз обвинял | no había ejercido la acusación más que por cuarta vez | Era apenas la cuarta vez que este fiscal ejercía la acusación | gramática española | sí |
| P26 | добиваться обвинения по всем делам, по которым он будет обвинять | lograr la condena… le tocara acusar | conservar la raíz repetida (acusación / acusar) | sentido (repetición perdida) | no |
| P26 | приготовиться к делу… выписывал из дела | para el caso… causas… expediente | «causa» en todos los casos | sentido (repetición perdida) | sí |

**Juez OpenAI** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | и также на бок выставляемой нижней губой | «con el labio inferior que sacaba también de lado» | «y que también sacaba el labio inferior hacia un lado». | calco | sí |
| 18 | пропуская друг друга в дверях | «cediéndose el paso en las puertas» | «cediéndose el paso en la puerta». El plural ruso se refiere aquí al hueco de la puerta que acaba de señalar el ujier. | calco | no |
| 19 | яркий портрет во весь рост генерала | «un vivo retrato de cuerpo entero de un general» | «un retrato de cuerpo entero y de vivos colores de un general». «Vivo retrato» sugiere viveza o parecido en la representación, mientras que el adjetivo ruso describe su apariencia vistosa. | sentido | sí |
| 25 | с большими, вниз оттянутыми, добрыми глазами | «de ojos grandes, bondadosos, tirados hacia abajo» | «de ojos grandes, alargados hacia abajo y bondadosos». | calco | sí |
| 25 | с нынешнего утра начал, по совету доктора, новый режим | «desde esta mañana había comenzado, por consejo del doctor, un nuevo régimen» | «esa misma mañana había comenzado, por consejo del doctor, un nuevo régimen». El complemento fecha el comienzo. | calco | sí |
| 26 | сели на свои резные кресла за покрытый зеленым сукном стол | «se sentaron en sus sillones tallados ante la mesa cubierta con el paño verde» | «se sentaron en sus sillones tallados detrás de la mesa cubierta de paño verde». Desde la sala se ve la mesa delante de los sillones. | sentido | no |
| 26 | товарищ прокурора | «el sustituto del fiscal» | «el fiscal adjunto». El ruso designa un cargo subordinado. | sentido | no |
| 26 | приготовиться к делу | «prepararse para el caso» | «prepararse para la causa». Se conserva la repetición de «дело» con «causa» más adelante en el mismo párrafo. | sentido | sí |
| 26 | и их то он теперь поспешно и выписывал из дела | «y eran esos los que ahora extraía apresuradamente del expediente» | «y eran esos los que ahora copiaba apresuradamente del expediente de la causa». El verbo indica que pone por escrito los datos que toma del expediente. | sentido | sí |
| 27 | и прежде разговора хотелось ознакомиться с нею | «y antes de la conversación quería familiarizarse con él» | «y antes de la conversación quería familiarizarse con el artículo». El femenino ruso remite inequívocamente a «статья». | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P1 · также на бок выставляемой нижней губой · calco · **menor** | 1 · и также на бок выставляемой нижней губой · calco · **menor** |
| 2 | P5 · то через pince-nez, то сквозь него · sentido · **menor** | 5 · глядя на вызываемых то через pince-nez, то сквозь него · sentido · **grave** |
| 3 | P19 · яркий портрет · sentido · **menor** | 19 · яркий портрет во весь рост генерала · sentido · **menor** |
| 4 | P19 · держащегося за саблю · sentido · **menor** | 19 · отставившего ногу и держащегося за саблю · sentido · **grave** |
| 5 | P25 · вниз оттянутыми · calco · **menor** | 25 · с большими, вниз оттянутыми, добрыми глазами · calco · **menor** |
| 6 | P25 · с нынешнего утра начал · calco · **menor**<br>P25 · Теперь он загадал, что… новый режим вылечит его · sentido · **grave** | 25 · с нынешнего утра начал, по совету доктора, новый режим · calco · **menor**<br>25 · Теперь он загадал, что если · sentido · **grave** |
| 7 | P26 · Прокурор этот только что четвертый раз обвинял · gramática española · **menor** | 26 · Прокурор этот только что четвертый раз обвинял · aspecto verbal · **grave** |
| 8 | P26 · приготовиться к делу… выписывал из дела · sentido (repetición perdida) · **menor** | 26 · приготовиться к делу · sentido · **menor**<br>26 · и их то он теперь поспешно и выписывал из дела · sentido · **menor** |

## OpenAI — gpt-6.2-sol (versión B)

### Errores graves

**Juez Anthropic** (1)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P5 | то через pince-nez, то сквозь него | unas veces por el *pince-nez* y otras a través de él | unas veces por encima del *pince-nez* y otras a través de él (la alternancia desaparece: las dos opciones dicen lo mismo) | sentido | sí |

**Juez OpenAI** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 5 | глядя на вызываемых то через pince-nez, то сквозь него | «mirando a los que llamaba unas veces por el *pince-nez* y otras a través de él» | «mirando a los que llamaba unas veces por encima de los quevedos y otras a través de ellos». En español, «por el» y «a través de él» sugieren mirar por los cristales y borran la alternancia. | sentido | sí |
| 25 | Теперь он загадал, что если | «Ahora se dijo que, si» | «Ahora hizo la cábala de que, si…». Matvéi establece una señal para adivinar si se curará. | sentido | sí |

### Errores menores

**Juez Anthropic** (10)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P9 | отозвался худой человек | el hombre delgado | un hombre delgado (con «el» parece alguien ya presentado, y el único «hombre delgado» anterior es el alguacil) | sentido | no |
| P19 | висел киот | un marco para iconos | una vitrina de iconos | sentido | no |
| P19 | величием убранства залы | magnificencia del decorado | magnificencia del ornato («decorado» remite al teatro) | sentido | no |
| P22 | председательствующий… бакенбардами; потом мрачный член суда | …magníficas patillas. Luego, el sombrío miembro del tribunal… (oración sin verbo principal) | mantener una sola oración con punto y coma | gramática española | no |
| P25 | тот самый Матвей Никитич, который всегда опаздывал, — этот член был | Y por fin, el tercer miembro… que siempre llegaba tarde. Este miembro era | unir con punto y coma o raya | gramática española | no |
| P25 | вниз оттянутыми | alargados hacia abajo | caídos, tirados hacia abajo en las comisuras | sentido | no |
| P25 | с нынешнего утра начал… этот новый режим задержал его нынче | aquella mañana empezó… aquel nuevo régimen lo retuvo hoy | esa mañana había comenzado… lo había retenido hoy (la anterioridad exige pluscuamperfecto; «aquella» choca con «hoy») | gramática española | no |
| P25 | Теперь он загадал | Ahora se dijo | Ahora se había fijado como presagio (se pierde el acto de echar suertes) | sentido | sí |
| P26 | поспешно и скромно опуская глаза, сели | bajaron los ojos… y se sentaron | bajando apresurada y modestamente los ojos, se sentaron | aspecto verbal (simultaneidad convertida en sucesión) | no |
| P26 | приготовиться к делу… выписывал из дела | causa… expediente | mantener «causa» | sentido (repetición perdida) | no |

**Juez OpenAI** (2)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 19 | Один конец ее был занят возвышением | «En uno de sus extremos había un estrado» | «Uno de sus extremos estaba ocupado por un estrado». | omisión | no |
| 26 | считал необходимым добиваться обвинения по всем делам, по которым он будет обвинять | «consideraba necesario conseguir que prosperara la acusación en todas las causas en que ejerciera la acusación» | «consideraba necesario lograr una condena en todas las causas en las que ejerciera la acusación». La formulación «que prosperara la acusación» deja impreciso el desenlace que busca. | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P5 · то через pince-nez, то сквозь него · sentido · **grave** | 5 · глядя на вызываемых то через pince-nez, то сквозь него · sentido · **grave** |
| 2 | P25 · Теперь он загадал · sentido · **menor** | 25 · Теперь он загадал, что если · sentido · **grave** |

## Google — gemini-4-hydrogen (versión A)

### Errores graves

**Juez Anthropic** (0)

Ninguno.

**Juez OpenAI** (3)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 19 | отставившего ногу и держащегося за саблю | «que adelantaba una pierna y se sujetaba el sable» | «con una pierna apartada y agarrado al sable». La pierna está apartada y el general se agarra al sable. | sentido | sí |
| 19 | В правом углу висел киот с образом Христа в терновом венке | «En el rincón derecho colgaba una hornacina con una imagen de Cristo con corona de espinas» | «En el rincón derecho colgaba un marco para iconos con una imagen de Cristo con corona de espinas». El objeto que cuelga es el marco que aloja la imagen. | sentido | sí |
| 26 | стеклянные вазы, в которых бывают в буфетах конфеты | «unos jarrones de cristal como los que suele haber con caramelos en los bufés» | «unos jarrones de cristal como los que suelen contener caramelos en los aparadores». Aquí se describe un mueble. | sentido | no |

### Errores menores

**Juez Anthropic** (20)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| P1 | походкой на бок | con un andar hacia un lado | con un andar ladeado | calco | sí |
| P2 | пил запоем | bebía por rachas | tenía rachas de borrachera (el *запой* es beber sin freno durante días) | sentido | sí |
| P2 | он до сих пор держался на нем | él hasta ahora se mantenía en él | hasta ahora se mantenía en el puesto | calco | no |
| P3 | Что же, господа, собрались все? | ¿Qué tal, señores, están reunidos todos? | Y bien, señores, ¿están todos reunidos? (*что же* no es un saludo) | sentido | sí |
| P3 | сказал он | dijo él | dijo | calco | no |
| P3 | глядя через него | mirando por encima de él | mirando a través de él. Caso discutible: en P5 *через* se opone a *сквозь* y ahí sí puede valer «por encima» | sentido | no |
| P3 y demás diálogos | — Что же, господа | — ¿Qué tal (espacio tras la raya) | —¿… (sin espacio) | gramática española | sí |
| P5 | Вот поверим | Vamos a comprobar | Vamos a comprobarlo | gramática española | no |
| P17 | Теперь пожалуйте, господа, в залу | Ahora pasen, señores, a la sala | Ahora tengan la bondad, señores, de pasar a la sala | omisión (fórmula de cortesía) | sí |
| P19 | держащегося за саблю | se sujetaba el sable | se agarraba al sable | sentido | sí |
| P19 | В правом углу висел киот | colgaba una hornacina | colgaba una vitrina de iconos (una hornacina es un hueco en el muro y no cuelga) | sentido | sí |
| P20 | вышел на середину | salió al medio | salió al centro | calco | no |
| P21 | Суд идет! | ¡El tribunal entra! | ¡Entra el tribunal! | calco | no |
| P23 | в кабачок поедем | iremos a una taberna | iremos a una tabernita | omisión (diminutivo) | sí |
| P25 | с большими, вниз оттянутыми, добрыми глазами | ojos grandes, caídos hacia abajo | ojos grandes, bondadosos, de comisuras caídas | calco (pleonasmo) | no |
| P25 | с нынешнего утра начал | desde esa misma mañana había comenzado | esa misma mañana había comenzado | calco | sí |
| P25 | загадывать всеми возможными средствами на вопросы | hacer cábalas por todos los medios posibles sobre las preguntas | buscar por todos los medios posibles presagios que respondieran a las preguntas («hacer cábalas» sugiere conjeturar) | sentido | no |
| P25 | Теперь он загадал, что | había echado la cábala de que | se había fijado como presagio que | gramática española | sí |
| P26 | лежала бумага чистая и прекрасная и вновь очиненные карандаши | yacía papel limpio y excelente y lápices | había papel limpio y excelente y lápices | calco | sí |
| P26 | добиваться обвинения по всем делам, по которым он будет обвинять | lograr la condena… en las que le tocara acusar | conservar la raíz repetida: lograr que prosperara la acusación en todas las causas en que acusara | sentido (repetición perdida) | no |

**Juez OpenAI** (12)

| párrafo | cita rusa | lo que dice la versión | corrección | tipo | ¿también el otro juez? |
|---|---|---|---|---|---|
| 1 | походкой на бок и также на бок выставляемой нижней губой | «con un andar hacia un lado y el labio inferior sacado también hacia un lado» | «que andaba ladeado y también sacaba el labio inferior hacia un lado». | calco | sí |
| 2 | потому что пил запоем | «porque bebía por rachas» | «porque tenía rachas en las que bebía sin parar». La expresión rusa indica episodios de consumo intenso y sostenido. | omisión | sí |
| 3 y demás parlamentos | — Что же, господа, собрались все? | «— ¿Qué tal, señores, están reunidos todos?» | «—¿Qué tal, señores, están reunidos todos?». Quitar el espacio que sigue a la raya de apertura en todos los parlamentos. | gramática española | sí |
| 17 | Теперь пожалуйте, господа, в залу | «Ahora pasen, señores, a la sala» | «Ahora pasen, señores, a la sala, por favor». | omisión | sí |
| 23 | в кабачок поедем | «iremos a una taberna» | «iremos a una tabernita». Así se conserva el diminutivo. | omisión | sí |
| 25 | с нынешнего утра начал, по совету доктора, новый режим | «desde esa misma mañana había comenzado, por consejo del doctor, un nuevo régimen» | «esa misma mañana había comenzado, por consejo del doctor, un nuevo régimen». El complemento fecha el comienzo. | calco | sí |
| 25 | Теперь он загадал, что если | «Ahora había echado la cábala de que si» | «Ahora hizo la cábala de que, si…». Así se conserva la repetición de «cábala» con un giro idiomático. | calco | sí |
| 26 | и лежала бумага чистая и прекрасная и вновь очиненные карандаши разных размеров | «y yacía papel limpio y excelente y lápices recién afilados de distintos tamaños» | «y había papel limpio y excelente y lápices recién afilados de distintos tamaños». | calco | sí |
| 26 | товарищ прокурора | «el sustituto del fiscal» | «el fiscal adjunto». El ruso designa un cargo subordinado. | sentido | no |
| 26 | Он также поспешно, с портфелем под мышкой, и так же махая рукой, прошел к своему месту у окна | «Él también apresuradamente, con la cartera bajo el brazo y agitando del mismo modo la mano, pasó a su sitio junto a la ventana» | «También él pasó apresuradamente a su sitio junto a la ventana, con la cartera bajo el brazo y agitando del mismo modo la mano». | calco | no |
| 26 | и их то он теперь поспешно и выписывал из дела | «y esos eran precisamente los que ahora extractaba apresuradamente de la causa» | «y esos eran precisamente los que ahora copiaba apresuradamente del expediente de la causa». El verbo indica que pone por escrito los datos que toma del expediente. | sentido | no |
| 27 | и прежде разговора хотелось ознакомиться с нею | «y antes de la conversación quería familiarizarse con él» | «y antes de la conversación quería familiarizarse con el artículo». El femenino ruso remite inequívocamente a «статья». | sentido | no |

### Señalados por ambos jueces

Coincidencia = misma versión y citas rusas que se solapan (mismo pasaje). La gravedad y el tipo son los de cada juez.

| # | Juez Anthropic: párr. · cita · tipo · gravedad | Juez OpenAI: párr. · cita · tipo · gravedad |
|---|---|---|
| 1 | P1 · походкой на бок · calco · **menor** | 1 · походкой на бок и также на бок выставляемой нижней губой · calco · **menor** |
| 2 | P2 · пил запоем · sentido · **menor** | 2 · потому что пил запоем · omisión · **menor** |
| 3 | P3 · Что же, господа, собрались все? · sentido · **menor**<br>P3 y demás diálogos · — Что же, господа · gramática española · **menor** | 3 y demás parlamentos · — Что же, господа, собрались все? · gramática española · **menor** |
| 4 | P17 · Теперь пожалуйте, господа, в залу · omisión (fórmula de cortesía) · **menor** | 17 · Теперь пожалуйте, господа, в залу · omisión · **menor** |
| 5 | P19 · держащегося за саблю · sentido · **menor** | 19 · отставившего ногу и держащегося за саблю · sentido · **grave** |
| 6 | P19 · В правом углу висел киот · sentido · **menor** | 19 · В правом углу висел киот с образом Христа в терновом венке · sentido · **grave** |
| 7 | P23 · в кабачок поедем · omisión (diminutivo) · **menor** | 23 · в кабачок поедем · omisión · **menor** |
| 8 | P25 · с нынешнего утра начал · calco · **menor** | 25 · с нынешнего утра начал, по совету доктора, новый режим · calco · **menor** |
| 9 | P25 · Теперь он загадал, что · gramática española · **menor** | 25 · Теперь он загадал, что если · calco · **menor** |
| 10 | P26 · лежала бумага чистая и прекрасная и вновь очиненные карандаши · calco · **menor** | 26 · и лежала бумага чистая и прекрасная и вновь очиненные карандаши разных размеров · calco · **menor** |

## Versión base que elegiría cada juez

- Juez Anthropic: versión C → Anthropic (claude-sonnet-5-5).
- Juez OpenAI: versión B → OpenAI (gpt-6.2-sol).
