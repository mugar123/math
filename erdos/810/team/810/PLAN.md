# Problema 810. Plan y registro de coordinación

27-XII-2026, 13.08 UTC. Orquestación de dos investigadores y una vía propia. Se coordina con la línea espectral independiente del agente principal.

## Objetivo y normalización

El objetivo afirmativo exige una misma constante ε > 0 para todo entero n suficientemente grande. Una sucesión con cociente acotado bastaría, pues se pueden añadir aislados. Una sucesión arbitraria de densidad positiva no bastaría sin justificar la interpolación. Una refutación por o(n²) es más fuerte que la negación formal.

Se usa la formulación bipartita propia, tal como anticipa el resultado registrado en [Erdős Ledger, entrada 810](https://erdosledger.com/problems/810) el 26 de diciembre de 2026. Tras un corte aleatorio queda al menos media densidad de aristas. En cada estrella del corte, de cada clase cromática de tamaño k se conservan una arista y se borran k−1. Cada par de hojas de la misma clase sólo puede aparecer centrado en una estrella de ese lado, pues otro centro daría un cuadrilátero no arcoíris. La suma de los binomios de k sobre 2 es O(n²). Para justificar que las pérdidas son o(n²) se requiere un argumento adicional, desarrollado abajo. Una vez conseguida la propiedad se añaden vértices aislados para igualar los tamaños de las partes al presupuesto de colores. La conversión inversa usa dos partes de tamaño ⌊n/2⌋.

**Reducción propia sin pérdida asintótica de orden.** Agrupar por estrella y color a un lado. Para un entero fijo K se descartan clases de tamaño mayor que K. Como k ≤ 2 binom(k,2)/K para k > K, se pierden ≤ n²/K aristas por lado. Aplicar también al otro lado. Si el corte tiene ≥ δn² aristas, K ≥ 4/δ deja ≥ δn²/2. Un subgrafo propio se obtiene eligiendo codiciosamente una arista y borrando las otras de su mismo color incidentes en cualquier extremo, a lo sumo 2(K−1) por paso. Esto sólo cuesta un factor constante. No se afirma una pérdida o(n²) al pasar a propio.

En partes X, Y, Z de tamaño n se buscan ≥ δn² ternas (x,y,z) con cada par en a lo sumo una terna. Si (x,y,z), (x′,y′,z) son distintas, no pueden aparecer simultáneamente (x,y′) y (x′,y) en la proyección a X×Y. Sólo Z desempeña el papel de color. La prohibición en las otras dos proyecciones no forma parte del enunciado.

## Descomposición

* [Construcción](construccion/). Diseños de coloración y elevaciones o productos, incluidas familias geométricas o algebraicas. Verificar todas las posiciones de los vértices, conservación de densidad y control del número de colores. Si falla una familia, establecer por qué y explorar otra.
* [Obstrucción](obstruccion/). Hipergrafos lineales, eliminación, regularidad y propagación de configuraciones. Distinguir la configuración concreta del objetivo general (7,4). Registrar por separado cada lema bibliográfico y la contribución propia.
* [Coordinación](orquestador/). Examinar la compatibilidad de las orientaciones entre permutaciones parciales mediante conteos, entropía y paso al límite. Comparar periódicamente las deducciones de los dos investigadores, cruzarlas con las propias y remitir pruebas u objeciones al agente principal.
* El agente principal mantiene la documentación global, la vía espectral y, en caso de candidato, activará una revisión adversarial ciega separada antes de una eventual publicación.

Primer balance previsto hacia 13.28–13.38 UTC o al hallar algo sustancial. Las notas y los cálculos quedan separados por directorio. Las pruebas finitas o los ejemplos de pequeñas dimensiones sirven para detectar contraejemplos a lemas y orientar la teoría. No se usan como verificación del enunciado asintótico.

## 13.26 UTC. Primer balance

* La [prueba de acoplamientos](orquestador/graphon.md) da para cualquier C fijo una cota local de 1/2 para todo límite de grafos con Cn colores. Se usa una reducción del agente principal a coloración propia con pérdida o(n²) mediante retirada de triángulos, que mejora el coste constante de la normalización inicial. El agente principal tiene además un argumento finito cuantitativo de incremento de energía. Esta cota por sí sola no responde al problema.
* La línea de [obstrucción](obstruccion/energia.md) ha deducido una obstrucción mediante energía de permutaciones en distancia de Hamming. La variante de coincidencias exactas se relaciona con un teorema previo de Davis y Codex sobre productos de grupos, atribuido en el documento. Se investiga si puede debilitarse la hipótesis de acuerdo en casi todos los puntos.
* La vía de [construcción](construccion/via_afirmativa.md) ensaya elevaciones por signos de tablas latinas, con [código](construccion/signos.py). Para que funcione esta construcción cada rectángulo de diagonal repetida debe tener producto de signos −1. Acordamos dividir el trabajo. Construcción se ocupa del caso de signos de Hadamard, coordinación de las implicaciones estructurales en clases perfectas de densidad 1/2.
* Al explorar el caso de d colores perfectos con n=2d−1 se reconstruyó la obstrucción por formas alternantes que ya figura en [Davis y Codex, ALIGNMENTS.md](https://github.com/1337isnot1337/solved-conjectures/blob/dc0fa55e2bf8de81dc1e1f6d6d3986c2d520f91c/research/erdos-burr-graham-sos-rainbow-four-cycle/ALIGNMENTS.md). No se considera aporte original. El [ensayo de Paley](orquestador/exact_skew.py) reproduce ejemplos pequeños con el comando «python3 exact_skew.py 3 7 11 19 23 31 43», desde el directorio orquestador. El caso nuevo que se explora es n=2d, y la igualdad n=2d+1 cuando d es impar.

## 13.28 UTC. Transición para la revisión ciega

* La [nota de defectos](orquestador/defectos.md) deja una reducción en bloques para coloraciones perfectas con n=2d, y condiciones aritméticas en términos de longitudes de ciclos cuando n=2d+1 y d es impar. No responde a la pregunta general. En el primer caso puede ocurrir que la reducción dé sólo un bloque. En el segundo los filtros son necesarios.
* En las elevaciones por signos se obtienen restricciones de multiplicidad de ciclos y de valuaciones 2-ádicas entre dos símbolos. La búsqueda prosigue en el directorio de construcción.
* La línea de obstrucción ha encontrado un método de promediado para productos aproximados en grupos de Lie compactos de dimensión fija y está comprobando su alcance. El intento vía Gowers–Long encuentra un conflicto cuantitativo entre la escala de error y la pérdida de densidad.
* Para dejar una plaza independiente al revisor a petición del principal, el orquestador termina su turno. Los dos investigadores enviarán los siguientes balances al principal. No se ha compartido aquí el manuscrito destinado a revisión ni se presupone su veredicto.

## 14.03 UTC. Reanudación y vía paralela

* El agente principal comunica que la cota 1/4 pasó revisión. Siguen abiertos tanto la construcción como el límite cero. La [nota de amplificación](orquestador/amplificacion.md) excluye las potencias booleanas completas con un patrón que contenga ceros si la cota local fuese estrictamente inferior a 1/2. La demostración por fibras permite coloraciones arbitrarias. Para agravarlas habría que superar la pérdida que introducen los cruces eliminados de forma adaptativa.
* El investigador de construcción obtuvo una [prueba de entropía para clases casi completas](construccion/parciales.md). Con ≤n/2 colores propios en n×n ofrece 1/2−c/(log n)² como cota de densidad para n grande. Estudia además soportes de anchura acotada.
* El investigador de obstrucción documentó una [barrera conjunta](obstruccion/barrera.md) para mezcla y energía basada en un cociente de dimensión pequeña y una [extensión de la mezcla a las fibras](obstruccion/fibras.md).
* Por encargo del agente principal, el orquestador abre al mismo tiempo una línea independiente sobre 195 en un directorio separado. Los demás continúan en 810.

## 14.18 UTC. Reorientación al caso completo

El usuario pide dedicar todo el equipo exclusivamente a 810. Se cierra la vía de 195. La cota parcial ya revisada no se toma como punto final ni se preparan nuevas publicaciones de casos particulares por cuenta del equipo.

* Construcción vuelve al problema de producir ejemplos densos de gran complejidad o, si hay una dicotomía demostrable, convertir la obstrucción de anchura acotada en una clasificación sin esa hipótesis.
* Obstrucción retorna al sistema lineal arbitrario. Se busca una descomposición que explique la correlación de los dos cruces, o un argumento de conteo en hipergrafos para todos los ejemplos.
* Coordinación investiga la extracción de cajas de permutaciones parciales en el caso general y cómo transferir las restricciones por proyecciones sin perder densidad. Se preserva la separación entre los resultados demostrados y los intentos.

## 14.37 UTC. Ampliación por columnas y alternativas

La [revisión adversarial](../../review/columns.md) verificó el aumento de densidad al sustituir las columnas por tuplas. La tabla obtenida tiene r filas y M columnas, con M del orden de una potencia de r. La cota mediante proyección pierde M/r y la estimación fuerte que ignoraba ese cociente tiene contraejemplos de anchura superpolinómica. Se reanuda el trabajo sobre tres cuestiones conectadas.

* Coordinación estudia si una transformación conjunta de filas y columnas puede conservar una paleta lineal. La primera barrera son las fibras de separadores pequeños cuando se intenta acoplar la ampliación con su traspuesta.
* Construcción investiga la compresión de las firmas de los emparejamientos de tuplas y el calendario de pivotes. Se trata de usar el detalle de esta ampliación, sin dar por buena una cota general para anchuras polinómicas.
* Obstrucción traslada el [modelo latino libre](obstruccion/bosque.md) al problema de las identificaciones forzadas por el orden finito, mediante restricciones a listas cortas de columnas y control de correlaciones.

Seguimos buscando la resolución completa. Ninguna de las ampliaciones comentadas hasta ahora ha probado que la densidad deba tender a cero.

## 15.09 UTC. Orientaciones y límite de los métodos por pivotes

* [Equilibrio](orquestador/equilibrio.md) excluye el acoplamiento directo con la traspuesta. Cuando el argumento de conservación del pivote se aplica a cada cruce por separado, la prueba de acoplamientos da el mismo tope α de densidad máxima que en la matriz de partida. La [identidad de firmas](construccion/barrera_columnas.md) explica por qué las aproximaciones que olvidan la columna pivote recuperan exactamente la densidad de la base. El [argumento con borrados](obstruccion/borrados.md) extiende la obstrucción para potencias booleanas a o(N²) supresiones adaptativas después de un adelgazamiento independiente.
* Tomamos la [ley común de orientaciones](../../notes/orientations.md) propuesta por el principal. Equivale para este problema a buscar r permutaciones de N=O(r) estados y conjuntos B_i de tamaño al menos δN tales que para i≠j las preimágenes de B_j por la permutación i y de B_i por la j sean disjuntas. Una tabla propia da permutaciones completando con estados ficticios. El investigador de construcción obtuvo un [test de seis índices](construccion/seis_estados.md), válido en todas las subfamilias grandes, y estudia la contribución de los factores comunes. El investigador de obstrucción trabaja con los conmutadores y las involuciones obtenidas al intercambiar columnas y colores de cada fila.
* Coordinación combina los resultados con una formulación mediante rango y transposición parcial. Se examina también si la ampliación de uniformidad en hipergrafos lineales puede realizarse evitando la pérdida acumulada en la densidad de cada pareja. El objetivo sigue siendo una demostración completa o un contraejemplo para todos los órdenes suficientemente grandes.

## 16.03 UTC. Permutaciones, pruebas de mezcla y celdas vacías

* La [formulación por conmutadores](../../notes/commutators.md) del principal permite trabajar con dos productos g_i g_j S y g_j g_i S de imágenes disjuntas, con r permutaciones de N=O(r) estados y S de tamaño lineal. La [nota de latinidad](orquestador/latinizar.md) corrige una propuesta de completar las aplicaciones por Hall. Para que g_i(y) sea distinto en cada fila hace falta cubrir también las celdas vacías con O(r) emparejamientos compatibles. Se demuestra que esta condición adicional puede fallar en un parche de o(r²) unos, aun recortando las filas a cualquier proporción positiva.
* El investigador de construcción desarrolló una [prueba de compacidad aditiva](construccion/espectro_compacto.md) que excluye las acciones afines de una variable sobre cuerpos finitos arbitrarios. Al intentar extenderla queda por aislar el análogo de los modos de Fourier aditivos de soporte espectral concentrado.
* El investigador de obstrucción obtuvo una [ampliación con brecha](obstruccion/brecha.md) que transforma cualquier posible ejemplo en otro en que cada par de permutaciones genera el grupo simétrico y los promedios mixtos de las acciones en tuplas de longitud hasta n/(log n)² tienen norma a lo sumo ε en el complemento de las constantes. Es necesario tener en cuenta el coste en densidad. Prosigue la búsqueda con vectores densos y pruebas conjuntas que usen las autocorrelaciones de todas las permutaciones.
* Coordinación estudia el coste de cubrir también las celdas vacías tras la ampliación por columnas y el comportamiento de productos de intercambios parciales cuando no se tiene densidad cercana a 1/2. Ninguno de los bloques anteriores resuelve todavía el enunciado completo.

## 16.55 UTC. Tablas rectangulares, leyes de parejas y traslaciones

* La [ampliación con vacías](orquestador/tuplas_completas.md) consigue densidad al menos 1−K/q en cada fila y cubre todas las celdas, también las vacías, con O(qM) emparejamientos compatibles. La dependencia lineal en q es del orden mínimo por recuento. El tamaño M=n^q mantiene el desequilibrio. En la tabla original se obtiene [dispersión lineal y baja energía de las máscaras](orquestador/energia_mascaras.md) incluso sobre el cuerpo binario. Ninguna de estas dos condiciones basta para responder al enunciado.
* La [prueba del autovalor negativo sin completar las filas](construccion/trazas_parciales.md) usa la densidad de triángulos en las proyecciones. Los signos y las ampliaciones aleatorias examinados permiten borrar modos nuevos, mientras que los originales se conservan. Se reorienta construcción hacia [transversales parciales de tablas de grupos](construccion/transversales.md). Se buscan elecciones no lineales s=a_s+b_s tales que para s,t distintos en un conjunto denso S no estén en S ambos a_s+b_t, a_t+b_s.
* En [anclas](obstruccion/anclas.md) e [inversión](obstruccion/inversion.md) se separa la mezcla con pocos índices prescritos de la exclusión exigida simultáneamente. El [acoplamiento de dos filas](obstruccion/delsarte.md) impide refutar mediante el número de Lovász correspondiente, y la [extensión a c log n filas](obstruccion/acoplamiento.md) mantiene casi la misma ley de cada pareja. El paso a una familia lineal exige dependencia conjunta de muchos dominios. Se investiga el transporte de tipos de tres letras en distribuciones de soporte lineal.
* El principal comunica una [cota espectral para torneos](../../notes/tournament-spectrum.md) con [pesos desiguales](../../notes/tournament-weights.md). En el extremo de ley común de orientaciones con media r/2 se necesitan al menos (1−o(1))r átomos para cubrir masa 1−o(1). El caso general puede incluir una proporción positiva de parejas sin orientación, lo que impide usar directamente esta prueba.
* Coordinación sigue en el caso arbitrario y examina si las restricciones conjuntas de las proyecciones, en particular las intersecciones de máscaras y la codificación de cruces, permiten amplificar la densidad sin incrementar el orden relativo de las paletas.

## 17.13 UTC. Recurrencia en el modelo de traslaciones

* El [criterio de transversales](construccion/transversales.md) de construcción equivale, ampliando el grupo por un factor cuatro, a la [recurrencia de dos acciones regulares conjugadas](orquestador/recurrencia.md). Se verificó esta ampliación en los testigos finitos obtenidos hasta ahora. No se conoce ninguna reducción del 810 completo a esos transversales.
* En espacios binarios, la [nota de recurrencia cuadrática](orquestador/recurrencia_cuadratica.md) demuestra una cota positiva para la densidad de retornos si la permutación conjugante ya es cuadrática y los núcleos de su polarización tienen dimensión acotada para cada desplazamiento no nulo. Se usa el paso de energía de la prueba inversa de Gowers, junto con Balog–Szemerédi–Gowers y Freiman–Ruzsa. La ampliación por cuatro de un transversal parcial puede destruir ambas hipótesis, por lo que la nota no descarta transversales arbitrarios.
* La coordinación busca trasladar este cálculo a la ley de orientaciones y a la formulación tripartita sin hipótesis algebraicas. Se conserva la separación entre la vía de ejemplos, la vía de leyes compatibles de muchas filas y la vía espectral del agente principal.

## 17.58 UTC. Acciones, transferencia y revisión

* Las [dos acciones semirregulares](orquestador/acciones_semirregulares.md) dan una reformulación del caso general en I×Y, con I el grupo binario de etiquetas de filas. Se propone excluir dominios arbitrarios cuando las permutaciones de estados son P_i(y)=Q(y+i)+i para una permutación cuadrática que cumple la condición de núcleos acotados de la nota anterior. Hay [verificación exacta](orquestador/acciones_semirregulares.py) de las identidades de Fourier en dimensiones tres y cinco.
* Construcción documentó la [obstrucción a seis elevaciones ternarias consecutivas](construccion/ternarias.md) y prosigue las extensiones no asociativas. Obstrucción obtuvo [un recuento de emparejamientos admisibles](obstruccion/certificados.md) y el [acoplamiento de tipos macro](obstruccion/macro.md). Continúa el control de las máscaras de cada tipo.
* A partir de la [transferencia](../../notes/block-transfer.md) del principal, la [variante por familias crecientes](orquestador/transferencia_booleana.md) combina varios pares permitidos, con un límite preciso por dominación estocástica. El principal propone una [iteración](../../notes/block-iteration.md) para jerarquías con un número de modos singulares grandes acotado en probabilidad. El orquestador deja plaza libre para revisión por encargo del principal. Continúan los dos investigadores. Siguen abiertos tanto la eliminación de la hipótesis espectral como el paso a tablas sin jerarquía.

## 18.14 UTC. Reanudación en tablas arbitrarias

La [revisión independiente de bloques](../../review/blocks.md) confirma las implicaciones de la [transferencia](../../notes/block-transfer.md), el [acoplamiento](../../notes/block-coupling.md), la [iteración](../../notes/block-iteration.md) y el [modelo triangular aleatorio](../../notes/random-triangular.md). La hipótesis de bloques compatibles y el control de los modos grandes siguen siendo condiciones adicionales en esa demostración.

* Construcción investiga relaciones de clases laterales y geometrías de gran rango, con el fin de obtener un emparejamiento compatible lineal en un soporte con simetrías transitivas. Abandona la codificación de máscaras de huecos por signos en virtud de su error acumulado.
* Obstrucción trabaja en una dicotomía estructural para productos de permutaciones con coincidencias parciales y en la covarianza de los indicadores a lo largo de etiquetas latinas latentes. La posible persistencia de etiquetas comunes entre bloques impide deducir decorrelación sólo por un cambio de coordenadas.
* Coordinación vuelve a la ley común de orientaciones y a las permutaciones sobre espacios de tamaño lineal. Se buscan pasos de transferencia que no exijan un sistema de prefijos y pruebas que permitan amplificar o reordenar una familia sin perder densidad. Una ley en un único tamaño no basta para una construcción, y la prueba negativa debe cubrir todas las tablas admisibles.

En las notas de trabajo se conservan únicamente referencias relativas y resultados reproducibles, sin necesidad de los ejecutables ni de ubicaciones particulares de la máquina.

## 18.32 UTC. Eliminación y comparación bibliográfica

* Se incorpora en las notas de [recurrencia](orquestador/recurrencia.md), [cuadráticas](orquestador/recurrencia_cuadratica.md) y [acciones semirregulares](orquestador/acciones_semirregulares.md) el [informe de Xiuzhi Yang del 25 de diciembre](https://github.com/HandsomeSteven666/math-physics/tree/main/erdos-810-rainbow-c4/stage-report-2026-12-25), que incluye el criterio de traslaciones abelianas y la obstrucción de energía aditiva para gráficas de transversales binarios. Construcción prepara una ampliación a grupos abelianos arbitrarios. Por otra vía, sus [polinomios de Charlier](construccion/charlier.md) excluyen soportes definidos por el número de coincidencias de letras bajo hipótesis de uniformidad.
* Obstrucción obtuvo [un criterio por tetraedros](obstruccion/tetraedros.md) para tablas cualesquiera y lo aplicó a grupos métricos abelianos con error constante. La [extensión no conmutativa](obstruccion/conmutacion.md) necesita muchos octaedros traspuestos. Duplicar una tabla en dos bloques diagonales, uno de ellos traspuesto, da octaedros traspuestos entre bloques a partir de los ordinarios, sin garantizar que persistan en una misma subtabla con modelo métrico.
* Coordinación generaliza la [eliminación de tetraedros a leyes arbitrarias](orquestador/tetraedros_ponderados.md). Si las cuatro ternas tienen divergencias acotadas respecto al producto y los tres datos de una celda se pueden recuperar de las parejas especificadas, la masa debe concentrarse en un número acotado de celdas tras descartar una cola pequeña. El reto es producir esas leyes o una alternativa cuando la tabla es arbitraria.

## 18.46 UTC. Transporte de matrices y energía de acciones

* Construcción obtuvo una [obstrucción de energía multiplicativa para acciones de dos grupos](construccion/energia_acciones.md). El enunciado cubre el modelo de traslaciones en grupos finitos arbitrarios y usa la inyectividad sobre el conjunto de representantes. El caso de baja energía sigue abierto.
* Coordinación combina la [cota de entropía de intercambios](../../notes/swap-entropy.md) con el [transporte de matrices de Gram](orquestador/gram.md). Se excluyen dos listas distintas emparejadas por giros ortogonales con la misma parte simétrica escalar en cualquier dimensión. Se permiten marcas parciales con concentración acotada, aunque los giros tienen que llevar las listas completas una sobre otra. Una elección de órbitas de parejas y una intersección aleatoria fuerzan rango polinómico, mientras que la seudoinversa y la entropía dan rango polilogarítmico.
* Obstrucción estudia cómo extraer una subtabla densa con pocas coincidencias de composiciones, sin exigir que el paso de Gowers y Long preserve los octaedros traspuestos. Coordinación examina si el transporte en las órbitas de pares se puede sustituir por información sobre composiciones parciales.

## 19.17 UTC. Dos propuestas para el caso de muchos octaedros

Obstrucción documentó la [reducción por dos proyecciones](obstruccion/proyecciones.md), y una [barrera a la predicción de mezcla exacta](obstruccion/desfase.md). En el régimen con muchos octaedros se compara la [estabilización por conjuntos de Sanders](obstruccion/sanders.md) con una [alternativa por cubiertas de conjugados](orquestador/conjugados.md). La segunda alternativa produce un grupo local con multiplicidad acotada o cubos arbitrariamente grandes de traslaciones. El paso final por Ramsey y Hales–Jewett para los cubos es del principal. Ambas propuestas siguen pendientes de revisión. La vía de pocos octaedros es necesaria para el problema completo. El orquestador deja plaza libre para revisión por encargo del principal.

## 19.36 UTC. Retorno a la rama de pocos octaedros

La [revisión independiente](../../review/octahedra.md) acepta [la cota o(n⁵) de octaedros ordinarios](../../notes/octahedra.md) en tablas admisibles, con la vía de [estabilización y cociente local](../../notes/metric-quotient.md). La prueba alternativa por [cubiertas de conjugados](orquestador/conjugados.md) no ha sido objeto de ese arbitraje. El paso métrico por [Ramsey](../../notes/metric-ramsey.md) evita el problema auxiliar de [cuatro palabras](orquestador/cuatro_letras.md).

* Construcción ha formulado la [localización de patrones orientados](construccion/patrones_orientados.md). En cualquier subfamilia densa aparecen todos los torneos fijos con vértices de un mismo color y arcos dados por los cruces. Examina el alcance de esta condición frente a los [códigos de signos](construccion/codigos_signos.md) y otras acciones que invierten los cruces.
* Obstrucción trabaja con los modos del operador de cruces y sus potencias que sobreviven a la cota de octaedros ordinarios. El número de modos singulares por encima de un umbral positivo es o(n) y todavía puede crecer.
* Coordinación investiga coincidencias parciales de composiciones, su transporte entre clases de colores y si se estabilizan relaciones auxiliares sin hipótesis de grupo subyacente. El objetivo sigue siendo una respuesta completa al 810.

## 28 de diciembre, 00.15 UTC. Reparto al reanudar la investigación

La cota de octaedros reduce todo contraejemplo denso a una tabla en la que, para las biyecciones parciales de color p_i, las coincidencias de q_{ij}=p_i⁻¹ p_j cumplen ∑_{i,j,k,l} |{x:q_{ij}(x)=q_{kl}(x)}|²=o(n⁵). Se cuentan sólo aplicaciones definidas. La suma sin cuadrados sigue teniendo orden n⁴ por el recuento de rectángulos. La revisión de los resultados anteriores deja tres preguntas independientes.

* Construcción busca si las orientaciones realizables mediante antiisomorfismos parciales, o mediante códigos de signos de dimensión creciente, pueden compatibilizar la dispersión de esas coincidencias con los torneos de todos los tamaños.
* Obstrucción estudia cómo localizar las proyecciones en los subespacios de dimensión o(n) dados por las trazas y cuándo sus correlaciones pueden producir una contradicción. El [ejemplo de desfase](obstruccion/desfase.md) exige una conclusión más débil que la mezcla exacta.
* Coordinación trabaja con la incidencia entre los gráficos de q_{ij} y las parejas de filas, incluidas las restricciones de disyunción de fuentes y destinos. Se examina si la dispersión de las composiciones fuerza independencia para patrones con varias etiquetas o si aparecen clases de coincidencias que se estabilizan tras restringir las filas.

El principal investiga por separado la localización de máscaras, su transporte y la incertidumbre.

## 00.29 UTC. Productos de máscaras y preparación de la revisión rectangular

* Coordinación obtuvo una [cuenta de orientaciones de varios colores independientes](orquestador/patrones_conjuntos.md). Con Ω octaedros y D la suma de las cuartas potencias de las correlaciones entre filas de la máscara centrada, Ω D=o(n⁶) implica independencia asintótica en corte de los estados de cada pareja entre capas de colores muestreadas independientemente. Es suficiente para ello una norma de operador de la máscara centrada de orden O(√n). El [argumento rectangular](../../notes/unbalanced-octahedra.md) extiende la cuenta a familias de s letras con D₀=O(n²/s), al nivel de error o((s/n)³). No se controlan los dos sentidos del mismo color.
* Construcción investiga una obstrucción en los bloques anidados con densidad límite 1/2 sin hipótesis espectral. La igualdad en las restricciones sobre lazos de los bloques les impondría ser uniones de emparejamientos inducidos. Resta examinar el paso a densidades menores.
* Obstrucción estudia intercambios ponderados por la suma de las dos orientaciones. En su soporte, fuera de la diagonal, el signo de ocupación cambia exactamente. El reto es que completar esas matrices a operadores positivos añade peso en la diagonal.

Se mantienen activas las dos líneas mientras coordinación deja plaza para la revisión independiente por encargo del principal.

## 00.39 UTC. Regreso tras la revisión rectangular

La [cota rectangular](../../notes/unbalanced-octahedra.md) ha superado la revisión. El régimen de pocas coincidencias de rectángulos sigue siendo necesario para resolver el 810.

* Construcción busca prolongar el [transporte a densidad 1/2](construccion/transporte_mitad.md) a densidades menores y prescindir de la estructura anidada. Si ese camino queda agotado, se estudiarán máscaras de umbral por producto escalar de rango creciente.
* Obstrucción sigue la ponderación de intercambios o su interacción con las matrices de cada color y la aproximación en rango bajo.
* Coordinación estudia agrupaciones de filas y columnas a partir de sus correlaciones, el coste en variación de aproximar el soporte y una posible versión sin hipótesis de los [patrones conjuntos](orquestador/patrones_conjuntos.md).

El principal trabaja por separado en transporte de información y representaciones de la ley de orientaciones.

## 01.14 UTC. Representación de las orientaciones tras eliminar el rango alto

* Coordinación obtuvo una [cota de dispersión y un criterio de concentración en subtablas equilibradas](orquestador/concentracion_mascaras.md). Para una máscara densa, la aproximación en error cuadrático medio suficientemente pequeño requiere rango al menos c log n. El [lema de pruebas proyectadas](orquestador/rango_caja.md) controla en norma nuclear toda proyección a filas y columnas de un producto de funciones de dos variables.
* El paso nuevo es una [descomposición singular sin hipótesis extra sobre la máscara](orquestador/descomposicion_caja.md), con [comprobaciones enteras](orquestador/verifica_descomposicion.out). Para una matriz acotada B, hay una truncación L de rango o(n) tal que el residuo R=B−L, evaluado en x,p_i u, tiene norma de caja tridimensional o(1). El paso usa la cota rectangular revisada y una separación entre intervalos de valores singulares. Las pruebas de corte de patrones en un número fijo de colores independientes permiten sustituir B por L. No hay tal conclusión todavía para las dos orientaciones del mismo color.
* Obstrucción documentó una [barrera a la eliminación de infracciones](obstruccion/defecto_hereditario.md). Incluso O(s⁴ log s) octaedros en cada restricción de orden s y una fracción evanescente de violaciones admiten densidad 1/2 sin ninguna restricción arcoíris de densidad positiva conservando las etiquetas.
* Los dos investigadores siguen activos. Coordinación deja sitio para la revisión independiente solicitada por el principal.

## 01.38 UTC. Regreso tras el arbitraje de la descomposición

El [informe independiente](../../review/box.md) acepta la descomposición, la cota nuclear, las cuentas de patrones conjuntos y el ejemplo hereditario de infracciones tras explicitar la hipótesis arcoíris al interpretar los estados de un color. Sus dos ejemplos sobre la correlación residual consiguen ambos signos con magnitud constante. Tienen muchas infracciones, así que no resuelven el caso con prohibición exacta.

* Construcción continúa los [giros en coordenadas](construccion/inversiones_coordenadas.md) y la geometría de umbrales, buscando que la representación abarque tablas arbitrarias.
* Obstrucción estudia una capa acotada de rango subpolinómico que conserve los estados en una clase frente a pruebas de bajo rango. Se investiga cómo recuperar la diagonal exacta y compatibilizarla con la truncación singular.
* Coordinación investiga la estructura matricial que impone la prohibición exacta al residuo de los dos sentidos del mismo color. Se mantienen los argumentos nuevos separados de las cuatro notas arbitradas.

El principal investiga emparejamientos inducidos, transporte de información y la ley de orientaciones con anticorrelación exacta.

## 02.19 UTC. Restricciones exactas y pruebas de rango

* Obstrucción obtuvo una [proyección acotada de las orientaciones](obstruccion/orientaciones_acotadas.md) que conserva la diagonal y la desigualdad entre sentidos opuestos, con norma nuclear media sublineal respecto de n^{3/2}. Queda abierta la exclusión exacta del producto entre los dos sentidos después de proyectar. Los [productos de colores](obstruccion/rango_por_productos.md) prueban que todo aproximante real de la máscara con error cuadrático medio evanescente tiene rango que dividido por log n tiende a infinito. La [barrera de los picos](obstruccion/picos_singulares.md) impide suponer entradas acotadas en cualquier truncación singular.
* Construcción obtuvo una [obstrucción con dos instantes](construccion/inversiones_dos_tiempos.md) para giros monomiales de vectores de signos, en dimensión arbitraria y con inyectividad sobre las coordenadas fijas. El caso abierto es cómo conseguir representaciones a partir de tablas no geométricas o usar directamente las relaciones de la tabla.
* Coordinación estudia la condición de exclusión para todos los subconjuntos de la máscara a la vez. Si U_i(x,u)=A(x,p_i u), cero cuando falta p_i u, se tiene U_i(x,u)U_i(u,x)=0 para x distinto de u. A la vez la suma de las U_i es AAᵀ, y restringir las etiquetas de columna y que aparecen en la suma da A diag(1_S) Aᵀ. Estas identidades son exactas antes de toda truncación. Se intenta explotar la coincidencia del espacio de columnas de las U_i y distinguir la contribución del residuo de alto rango.

## 02.36 UTC. Giro residual del caso general

Coordinación obtuvo una [representación antisimétrica](orquestador/giros_residuales.md) en cualquier sucesión densa, sin hipótesis de cuasialeatoriedad. Se resta el grafón límite y queda una correlación de cruces estrictamente negativa. Las filas y columnas del residuo dan dos listas de vectores de norma a lo sumo uno y covarianzas de norma de operador evanescente. Para cada color hay una contracción antisimétrica que correlaciona las dos listas, con margen medio positivo en las posiciones de su propio color. Este paso admite todavía o(n³) infracciones y por sí mismo no alcanza la condición exacta de giro. Queda como nota exploratoria sin arbitraje.

Construcción investiga el [flujo asociado a las marcas parciales](construccion/flujos_marcas.md) y obstrucción continúa los argumentos de rango. Las dos ramas se mantienen activas. Coordinación deja una plaza libre para el arbitraje independiente solicitado por el principal.

## 02.53 UTC. Giro correlacionado y orientaciones bajo particiones

La [revisión de la separación en torneos](../../review/gap.md) acepta $r\le N-cN/\log N$ para una lista equiprobable de longitud $N$ y signos opuestos en cada pareja. El problema general admite dos ceros y proporciones menores de filas respecto a etiquetas.

* Construcción desarrolla las [dos lecturas de un producto](construccion/prueba_bidireccional.md) y la [altura de las marcas](construccion/altura_marcas.md). Se ha planteado cómo combinar la prueba con giros de correlación media.
* Obstrucción mostró mediante [eliminación de tetraedros](obstruccion/tetraedros_orientados.md) que toda partición acotada de las incidencias deja en la proyección una proporción positiva de pares con ambos sentidos posibles. Son colores potencialmente distintos. Investiga el paso a una sola etiqueta y la compatibilidad con las dos proyecciones acotadas.
* Coordinación estudia la magnitud de la correlación que queda después de separar los modos singulares y las restricciones que la prohibición exacta impone a los giros obtenidos. Mantiene el objetivo del enunciado completo.

## 03.23 UTC. Paso a marcas individuales y límites de las sustituciones

* Coordinación pasó de la correlación media a una [cota por marca](orquestador/giros_por_marca.md) salvo una fracción arbitrariamente pequeña. El término con la matriz transpuesta tiene signo negativo aun con ponderaciones acotadas adaptativas sobre los colores. Una elección convexa de los pesos da margen positivo para la parte antisimétrica. Lo significativo es que ambas listas de vectores proceden de una sola descomposición singular y los operadores se calculan de los emparejamientos. La conclusión aún admite una cantidad subcúbica de infracciones.
* Construcción obtuvo una [exclusión con marcas parciales](construccion/fuga_y_retorno.md) para giros de signos bajo una hipótesis de pocas colisiones en las coordenadas fijas. Estudia las dos lecturas de los productos en el caso más general de la tabla.
* Obstrucción amplió la eliminación a [sustituciones simultáneas de todas las posiciones de una estrella](obstruccion/cubos_de_fila.md). El [argumento de unión en tablas libres](obstruccion/union_libre.md) delimita lo que puede conseguirse con ese patrón formal sin usar los tamaños de las partes. Busca restricciones cuantitativas adicionales.
* Coordinación examina el coste de codificar la intersección privada de dos perfiles. La [distribución de Csirmaz para emparejamientos inducidos](https://arxiv.org/abs/2612.21228) usa conjuntos de incógnitas cuya intersección para cada arista es una sola coordenada. En la tabla arcoíris se tiene esa intersección en dos perfiles, pero uno de ellos depende de dos etiquetas. Se estudia si puede reducirse la información adicional de esa dependencia.

## 03.33 UTC. Información oculta por dos mensajes

Coordinación obtuvo una [cota lineal de entropía residual](orquestador/entropia_vecino.md) con [comprobación finita](orquestador/verifica_entropia_vecino.out). Si A es una palabra uniforme de n bits y B un vecino uniforme por cambio de un bit, cualquier par de mensajes C,D que satisfaga cotas constantes para I(C;D|A) y las cuatro informaciones entre un mensaje y una palabra condicionadas a la otra deja $H(A|C,D)=\Omega(n)$. El argumento usa eliminación de triángulos con pesos y el mínimo tamaño de un subgrafo del cubo con grado mínimo prefijado. Aplicarlo a una tabla descarta una codificación no lineal de coste condicional acotado que recupere casi todos los bits mediante los dos perfiles privados. El coste real del segundo perfil puede crecer con n. Se estudia si una acción diferente sobre las palabras o el uso simultáneo de los mensajes permite aprovechar la exclusión exacta.

## 03.46 UTC. Exclusión exacta y bosques del cubo

La [cota para reconstrucciones comunes](orquestador/listas_mascara.md) se amplía a [predicciones dependientes de la fila y del color](orquestador/bosque_mascaras.md). Para cada dirección $x$ del cubo una arista se admite si satisface la predicción correspondiente fuera del perfil $E_{ix}$. La exclusión exacta de cruces fuerza un bosque por compresión de coordenadas, con cotas ponderadas para errores medios. De ello se deduce una cota logarítmica para la información de un mensaje que permita reconstruir esos bits. El argumento aún no admite que el decodificador use otro mensaje dependiente de la palabra sin incluir su coste. Las notas son candidatas pendientes de arbitraje. Construcción y obstrucción continúan en el problema completo. Coordinación deja plaza libre para la revisión independiente solicitada.

## 04.45 UTC. Vuelta al caso sin estructura de producto

El [arbitraje de información](../../review/entropy.md) aceptó las tres notas del cubo con los cuantificadores y convenciones precisados. La [cota para familias saturadas](../../notes/marked-defect.md) y el [modelo bilineal](../../notes/bilinear-crossings.md) delimitan casos en que se conoce una obstrucción. No se conoce un proceso de saturación de coste lineal y el modelo bilineal no incluye permutaciones arbitrarias.

* Construcción mantiene la rama de [giros de rango binario creciente](construccion/rango_binario_giros.md) y las [componentes de cruces](construccion/columnas_componentes.md). Se busca aprovechar la dispersión de los perfiles con marcas parciales.
* Obstrucción dejó [la construcción de permutaciones marcadas](obstruccion/marcadas.md) y la [estimación para huecos concentrados](obstruccion/acoplamiento_huecos.md). Retoma con los grafos dirigidos en las columnas de cada fila x. Hay un arco de V a W de etiqueta y si (y,V) y (x,W) tienen el mismo color. En sus extremos se tienen A(y,V)=1 y A(y,W)=0 para y distinta de x. Se investiga qué relaciones adicionales entre estos grafos se obtienen al variar x.
* Coordinación estudia si un perfil puede servir de información lateral para decodificar otro perfil, conservando el control de los costes de información. En paralelo analiza la ley común de orientaciones y si las restricciones exactas se pueden usar a través de varios de sus átomos a la vez.

El principal investiga las permutaciones sobre alfabetos fijos. Se mantiene la exigencia de una respuesta para todas las tablas admisibles o de una construcción para todos los órdenes suficientemente grandes.

## 04.53 UTC. Decodificación con información lateral

Coordinación obtuvo una [cota explícita para la reconstrucción de una columna](orquestador/vecino_informacion_lateral.md), con [comprobación finita](orquestador/verifica_lateral.out). Si el decodificador conoce la fila, el color y los bits de fuera de la columna elegida, recuperar los bits de dentro salvo el de la propia fila requiere una suma de dos informaciones mutuas de al menos $\tfrac12\log_2(M/\sum_i a_i)-3/2$. Aquí $M$ es el número de celdas y $a_i$ el mayor tamaño de un emparejamiento inducido dentro del color $i$. Una cuenta de caminos mejora el exponente para cruces con al menos un arco por pareja. La primera cota vale para tablas propias arbitrarias. Se sigue buscando el uso de la exclusión exacta entre colores.

## 04.58 UTC. Cruces de los huecos

Coordinación obtuvo una [cuenta de prismas](orquestador/prismas.md) con [verificación entera](orquestador/verifica_prismas.out). Si las posiciones del tablero se agrupan de cualquier manera en partes de tamaño $O(n)$, para cada hueco se puede elegir una lista acotada de estas partes. En conjunto las listas capturan sólo $o(n^3)$ pasos de los huecos hacia posiciones ocupadas bajo los intercambios de color. En una tabla densa el total de esos pasos es de orden $n^3$. La cuenta es una consecuencia de la cota rectangular de octaedros y de Cauchy en el espacio de operadores. Todavía permite que en cada hueco casi todos los pasos se concentren en un número divergente pero sublineal de clases.

Obstrucción continúa la vía general de grafos de filas y construcción sigue con las componentes y los giros. Coordinación deja una plaza libre para el arbitraje independiente solicitado por el principal.

## 05.24 UTC. Giros y listas en los huecos

Obstrucción demostró el [lema de selección de familias de rectángulos](obstruccion/giros_equilibrados.md). Combinado con la [dispersión de orígenes](orquestador/prismas.md) permite que los huecos se reutilicen con colores de origen distintos en varias familias. El [dictamen independiente](../../review/turns.md) precisa las condiciones y comprueba la aplicación conjunta. El siguiente objetivo es acotar el número de veces que se pueden reutilizar los huecos. La existencia de las familias por sí sola permite repetir sus imágenes.


## 05.46 UTC. Multiplicidades simétricas y control de parejas

* Obstrucción amplía el empaquetamiento a todos los papeles del tablero, admitiendo cruces entre dos huecos, para soportes con límite de corte constante $p>0$. Coordinación examina el paso a un punto de densidad de un grafón general. La dificultad es mantener la precisión de las proyecciones cuando cambia la razón entre la paleta y el tamaño de las partes al recortar.
* Coordinación combina las dos notas arbitradas en una [extensión a siete letras](orquestador/siete_letras.md) con [verificación entera](orquestador/verifica_siete.out). Se usan las dos filas, las dos columnas, los dos colores y una letra de una tabla latina auxiliar en el hueco. En cada familia todas las parejas de letras tienen multiplicidad acotada. El límite se obtiene añadiendo nueve papeles antes del redondeo y descartando los codegrados grandes mediante prismas. El control es dentro de cada familia y permite que un mismo hueco se reutilice en otras.
* Construcción obtuvo una [exclusión de filas afines en cualquier campo finito](construccion/area_afin.md) por energía del determinante y estudia si el argumento se extiende a acciones más generales. El principal cubre grupos de permutaciones y otras representaciones. La [revisión de cinco símbolos](../../review/five.md) deja separado el supuesto de alfabeto fijo del caso general.

Se buscan consecuencias de la elección simultánea de familias para el enunciado íntegro, sin hacer de estas confirmaciones parciales un criterio de cierre.

## 05.50 UTC. Involuciones y preparación del arbitraje

La [versión local de giros completos](obstruccion/giros_completos.md) trabaja directamente con el grafón general sobre regiones de densidad al menos $\tau$. Al retirar un nivel de masa nula se puede proyectar antes de medir los errores y se evita el problema del coste de la paleta. La [extensión del control de parejas](orquestador/siete_completas.md) usa un único latino auxiliar para todos los huecos, también en las parejas que intercambian dos huecos. La [comprobación de momentos](orquestador/verifica_siete_completas.out) incluye cuatro órdenes pequeños.

Obstrucción investiga la posibilidad de exigir ciclos completos dentro de grupos de marcas del mismo color. Construcción continúa las acciones generales. Coordinación deja una plaza libre para el arbitraje independiente solicitado por el principal.

## 06.32 UTC. Tras el arbitraje de las tres extensiones

El [dictamen independiente de las familias completas](../../review/layers.md) acepta los tres resultados parciales de esta línea tras aclarar las parejas seleccionadas en el ejemplo de orden 18. Las familias permiten todavía la reutilización de huecos.

* Construcción desarrolla el [acoplamiento de torneos sobre las marcas](construccion/torneos_equilibrados.md), las [leyes de composición](construccion/ordenes_marcas.md) y el papel de los [tipos de ciclos](construccion/tipos_de_ciclos.md). Examina la acción de las permutaciones de las marcas.
* Obstrucción obtuvo [mosaicos de tamaño prefijado](obstruccion/mosaicos.md) y [potencias de una permutación con el mismo conjunto de huecos](obstruccion/potencias_giros.md). Investiga la incidencia de los colores originales al variar las familias.
* Coordinación se separa de la clasificación de los ciclos y trabaja con dos copias simultáneas del intercambio de un color. Se busca una forma de pasar de correlaciones de cuatro posiciones a retornos de dos posiciones en la diagonal, sin geometría supuesta.

El principal investiga [filas definibles](../../notes/definable-rows.md) y otras acciones. El objetivo sigue siendo el caso completo de densidad positiva.

## 06.53 UTC. Intercambios simultáneos y recurrencia

* Coordinación obtuvo una [máscara común a las potencias del intercambio doble](orquestador/recurrencia_intercambios.md). Cualquier selección de marcas de densidad positiva con $o(1)$ infracciones normalizadas y multiplicidad puntual $O(1/n)$ obliga a una máscara real de corte tendente a cero, negativa al intercambiar una casilla y con correlación positiva persistente en todas las potencias pares al intercambiar dos. Para aislarla se pondera por el inverso del tamaño de cada bloque de filas. Si los caminos se dispersan, la conclusión exige que al filtrar los enlaces del núcleo de caminos hasta que tengan corte pequeño, el producto puntual de dos enlaces aleatorios siga teniendo corte grande en promedio. El [criterio de caminos sobre cuerpos finitos](../../notes/two-swap-paths.md) es la fuente del paso de cuatro factores a dos intercambios. Se busca explotar la exclusión exacta para descartar la persistencia de tales enlaces.
* Construcción obtuvo [recurrencia recíproca en productos no abelianos](construccion/recurrencia_diamantes.md), con [comprobación](construccion/verifica_diamantes.py). Documentó [cómo intentar construir las cajas con operaciones de la propia tabla](construccion/continuacion_cajas.md) y deja temporalmente plaza libre para el arbitraje independiente.
* Obstrucción amplió la selección a [giros en clases de diferencias escasas](obstruccion/giros_escasos.md) y continúa la investigación general. Las notas nuevas de las tres ramas se consideran candidatas hasta su revisión.

## 06.58 UTC. Límite del criterio de los enlaces

Coordinación obtuvo una [familia con dispersión y correlación negativa](orquestador/dispersion_alternante.md) por $n$ aplicaciones afines alternantes independientes y asignación a la primera solicitud de cada celda. La tabla es propia, tiene $O(n^4)$ octaedros ordinarios y dispersa los caminos simultáneos a longitud cinco. Su máscara centrada tiene corte tendente a cero y satisface las conclusiones de persistencia en los enlaces. Las infracciones conservan densidad positiva. Esto precisa por qué la dispersión y el recuento de octaedros por sí solos no comprueban el criterio. Quedan [pruebas racionales de las desigualdades](orquestador/verifica_intercambios.out) y [comprobaciones de los mapas alternantes](orquestador/verifica_dispersion.out).

## 07.13 UTC. Condición de rango y recuento de recoloraciones

* Coordinación obtuvo una [cota de rango aproximado para los cruces con dos huecos](orquestador/rango_huecos.md) con [comprobaciones racionales](orquestador/verifica_rango_huecos.out). Se usa una transformación racional y un argumento de firmas que permite un número acotado de filas próximas. Si la máscara necesita rango lineal en aproximación cuadrática, la suma de la fracción de filas ausentes por color y el coste normalizado de aproximar el grafo de dos huecos es al menos de orden $1/(\log n)^2$ en promedio. Sigue faltando la fracción constante de filas ausentes y la generalidad de las máscaras.
* Obstrucción obtuvo una [cota para la entropía de las recoloraciones](obstruccion/entropia_giros.md). Al combinarla con las selecciones de giros aparecen forzosamente muchos conflictos para la mayoría de recoloraciones. Esto restringe la posibilidad de transferir esas selecciones a una nueva coloración arcoíris.

## 07.35 UTC. Retorno sin suponer caracteres ni frecuencias uniformes

* Coordinación obtuvo un [criterio de retorno con tipos finitos](orquestador/retorno_por_tipos.md) y una [extensión a etiquetas métricas](orquestador/retorno_metrico.md). La extensión pide que, entre marcas de igual tipo y color, las distancias entre cada cruce y la marca de su columna difieran a lo sumo una tolerancia fijada, con un número acotado de tipos para cada tolerancia. Se normaliza por las frecuencias de tipos y por promedios locales en una columna. La escala se fija usando convergencia débil contra el conjunto malo, antes de elegir los tipos. El umbral para la masa de posiciones malas no depende de la dimensión del espacio fijo. Se incluye [una comprobación finita](orquestador/verifica_retorno.out).
* El [argumento sobre las fases](../../notes/phase-return.md) y el [arbitraje proyectivo](../../review/projective-swaps.md) motivan esta extensión. Queda por probar que alguna familia de etiquetas de retorno detecta todas las correlaciones pertinentes, o extraer otra contradicción de los desacuerdos de los cruces.
* Construcción mantiene su pausa para la revisión independiente tras [el arbitraje de torneos y mosaicos](../../review/tiles.md). Obstrucción prosigue el caso general.

## 08.03 UTC. Reparto tras el dictamen de retorno

* El [dictamen sobre retorno](../../review/returns.md) acepta los criterios de letras finitas y de etiquetas métricas, tras precisar los recortes con margen, la dispersión y el orden de los cuantificadores. El [dictamen sobre modos](../../review/modes.md) incluye la cota de rango aproximado y el control de entropía de las recoloraciones.
* Coordinación investiga cómo las sumas de máscaras codifican parejas de elecciones. En [energía por cocientes](orquestador/energia_por_cocientes.md) obtuvo la cota candidata $O_D(m^2\log^2(2m))$ sobre cualquier cuerpo para la energía aditiva de toda familia de $m$ máscaras densas. La hipótesis es una cota cuadrática en la dimensión de cada restricción afín, deducida de la condición de rectángulos. La [comprobación](orquestador/verifica_energia_cocientes.out) cubre los dos cuerpos primos menores. Queda por explotar esta restricción en la ley conjunta de las elecciones.
* Construcción reanuda el [programa de cajas](construccion/continuacion_cajas.md), con la sugerencia de contrastarlo con la inversión de normas direccionales para dos acciones. Se mantiene la búsqueda de una familia explícita con cocientes de tamaños acotados. Obstrucción sigue el problema general tras la [estimación para recoloraciones](obstruccion/entropia_giros.md). El investigador principal se ocupa de las transformaciones sobre rectas.

## 08.14 UTC. Energía con discrepancias de Hamming

La [estimación para discrepancias](orquestador/energia_hamming.md) de coordinación extiende la cota anterior a una muestra común de $k$ filas. Con cantidades lineales de colores y columnas densas, la probabilidad de que dos sumas de dos máscaras concuerden en la muestra es $O(\log^2(2k)/k^2)$. En particular, observando la suma en $n/(\log n)^a$ filas aleatorias, para $a$ fijo, quedan sólo $O(\log\log n)$ nats en promedio para identificar la pareja original. Se incluyen [pruebas exactas de las identidades](orquestador/verifica_energia_hamming.out). La siguiente cuestión es si los colores permiten acoplar suficientes muestras para transmitir información entre los dos lados.

## 08.26 UTC. Cajas conjugadas y revisión de energía

* Construcción documenta en [cajas conjugadas](construccion/cajas_conjugadas.md) la falta de conmutación de las dos acciones. La trasposición en la tercera dirección tiene un parámetro ya fijado por los dos índices, lo que impide una aplicación directa del inverso para cajas con tres direcciones dependientes.
* Obstrucción queda temporalmente en pausa durante la revisión de las dos notas de energía. Se han precisado el número de colores respecto al mínimo de marcas, el caso traspuesto y la ausencia de multiplicidades en las relaciones de cuatro vectores.
* Coordinación estudia el operador de permutaciones de las filas y la información necesaria para reconstruir, a partir de las máscaras de sus vecinos, una posición de un emparejamiento.

## 08.56 UTC. Permutaciones y lectura del orden

* El [dictamen sobre energía aditiva](../../review/energy.md) acepta las dos estimaciones para sumas de dos columnas. Las fórmulas corregidas fijan la razón entre la paleta y el tamaño de las máscaras en ambas orientaciones.
* Construcción obtuvo [retorno simultáneo de fases polinómicas](construccion/recurrencia_polinomica.md), aplicable a marcas con grupos elegibles por color y grados acotados. En la línea de signos mantiene [una estimación de la pérdida en el caso casi inyectivo](construccion/antisimetria_completa.md) y desarrolla [el argumento por colisiones](construccion/expansion_por_choques.md) para el régimen restante. Son notas candidatas. La condición de signos opuestos es más restrictiva que la ausencia de cruces simultáneos.
* Coordinación estudia [el orden de dos permutaciones](../../notes/commutators.md) con conjunto inicial de densidad positiva. La lectura del orden a partir del estado final y de las dos letras funciona sin error. Se busca cuantificar qué información aporta en secuencias largas sin suponer la condición más fuerte de signos opuestos. Obstrucción sigue en pausa durante las revisiones independientes.

## 09.11 UTC. El coste de leer una terna desde tres parejas

* Coordinación obtuvo una [caracterización de las coincidencias ordinarias](orquestador/lecturas_triangulares.md) por el acierto de tres funciones de parejas de variables independientes. Duplicar las variables da un sentido de la equivalencia. Fijar una esquina de cada octaedro y construir las tres esquinas vecinas da el otro sentido. La [comprobación](orquestador/verifica_lecturas.out) compara ambos recuentos en tablas pequeñas.
* La [desigualdad de entropía](orquestador/entropia_triangular.md) permite usar las potencias de las tres partes con lecturas que entremezclan todas las coordenadas. En un esquema de cuatro caras con dos ternas y dos cruces, si hay $k$ copias del tablero y $W$ son las variables compartidas por las cuatro caras, el déficit de entropía de las lecturas de fila y columna dado $W$ más las divergencias de las proyecciones debe superar cualquier múltiplo fijo de $k$ en una hipotética familia densa sin infracciones. La prueba usa tres duplicaciones condicionales y la [estimación de octaedros](../../notes/octahedra.md). Las [comprobaciones](orquestador/verifica_entropia_triangular.out) incluyen productos y leyes ponderadas. Queda abierta la posibilidad de exigir algún conflicto entre muchos sin asignar previamente las caras que lo verifican.
* Construcción ha cerrado los candidatos sobre [antisimetría](construccion/antisimetria_completa.md), [expansión por colisiones](construccion/expansion_por_choques.md) y [fases polinómicas](construccion/recurrencia_polinomica.md), con [controles de expansión](construccion/verifica_expansion.txt) y [fases](construccion/verifica_fases_cubos.txt). El supuesto de signos opuestos da $r\le N-cN/(\log N)^2$, aun con signos dependientes del estado y del índice. La hipótesis distinta de la tabla general se mantiene explícita.

## 09.35 UTC. Leyes de celdas y conflicto cruzado

* El [dictamen sobre signos](../../review/signs.md) acepta las cinco notas de Construcción con las precisiones allí indicadas. La mejora aparte por [listas cortas](construccion/lista_de_letras.md) propone una pérdida de orden $N/\log N$ cuando los signos son siempre opuestos, con [comprobación](construccion/verifica_lista.txt). La tabla general admite parejas sin flechas.
* Coordinación obtuvo una [cota sobre la dispersión de una ley aleatoria en las posiciones ocupadas](orquestador/dispersion_colores.md). Si su media está acotada por $C/n^2$ en cada celda y dos muestras independientes condicionales casi siempre evitan el conflicto, entonces $n\|Q\|_{S_4}$ tiende a infinito en probabilidad. El [argumento de entropía](orquestador/entropia_soporte.md) deduce para cada soporte denso de tamaño $a$ una cota $n^{a/2}\exp(-\omega(n^2))$ sobre el número de coloraciones propias sin conflictos con paleta lineal. Se incluyen [controles finitos](orquestador/verifica_dispersion_colores.out). El déficit diverge al dividirlo por el área, sin llegar a una mejora del exponente por una constante fija.
* Construcción obtuvo una [extensión que permite un emparejamiento para la segunda muestra](construccion/dispersion_mixta.md). Investiga qué restricciones genera al sustituir por otras celdas las marcas de un color. Coordinación examina los productos de leyes compatibles y cómo usar la exclusión exacta. Obstrucción sigue en pausa durante las revisiones independientes.

## 10.00 UTC. Prioridad exclusiva de la cota general

Se concentran todas las ramas en la cuestión completa o en una brecha uniforme respecto a $1/4$ que valga para **todos** los grafos. La [cota publicada](../../paper/rainbow.pdf) permite suponer que un supuesto extremo tiene máscara de densidad $1/2+o(1)$ en el doble recubrimiento y converge en corte a la constante $1/2$. Tras las eliminaciones de coste subcuadrático cada color actúa en sus extremos por una involución sin puntos fijos. En casi todas las parejas de aristas del mismo color se presentan exactamente dos de los cuatro cruces, con un extremo común.

* Construcción investiga la brecha cuando se permiten parejas sin ninguno de los dos cruces de una orientación, y mantiene la búsqueda de una construcción que conteste la pregunta general.
* Obstrucción se reincorpora tras la revisión independiente para aprovechar la simetría no bipartita de las involuciones parciales, en particular las identidades de la matriz de signos dentro de cada dominio.
* Coordinación investiga la lectura de la excepción situada en la propia arista. Fuera de las excepciones de un emparejamiento, cada uno transportado exige un cero, incluso cuando el recíproco falla. Se busca explotar la dirección de esa implicación en vez de tratar los dos tipos de discrepancia por igual. El [argumento con muestras](../../notes/probe-matchings.md) y el trabajo de [Jin, Xiao, Li y Xiao](https://arxiv.org/abs/2612.34390) delimitan lo que se deduce sólo del número y tamaño de los emparejamientos inducidos.

## 10.32 UTC. Ventanas y signos en la brecha general

* Los dictámenes sobre [lecturas](../../review/readings.md) y [dispersión](../../review/dispersion.md) aceptan las estimaciones correspondientes tras precisar los alfabetos y las condiciones de igualdad. El [segundo potencial](../../notes/color-potential.md) del investigador principal mejora el error al aproximarse a la cota de un cuarto. La cuestión central es una brecha por debajo de ese valor.
* Construcción documenta en [brecha simétrica](construccion/brecha_simetrica.md) el operador que cambia sólo un extremo y las correlaciones que podría imponer en la tabla. Queda en pausa durante las revisiones independientes.
* Obstrucción obtuvo [un argumento en ventanas](obstruccion/energia_ventanas.md) para el rango y la energía aproximados de cualquier familia creciente de máscaras densas. La [familia simétrica aproximada](obstruccion/simetria_ventanas.md) conserva la anticonmutación salvo una fracción evanescente de errores incluso con filas uniformemente casi ortogonales. No cumple la condición exacta de los ciclos ni las exigencias de rango aproximado en todas las ventanas.
* Coordinación estudia el transporte de las vecindades por las involuciones, con atención a los términos de signo conocido en las excepciones. Extraer de la casi saturación una ventana creciente de rango aproximado logarítmico contradiría la nueva estimación de Obstrucción. Por ahora ésta es una estrategia.

## 10.41 UTC. Cambio a un equipo de pares

A petición del usuario, cesa la orquestación centralizada. Este archivo conserva el historial. El [acuerdo vigente](../../AGENTS.md) describe la coordinación directa del equipo, las cuatro líneas y sus archivos de trabajo. El artículo se mantiene sin cambios hasta resolver por completo el problema.
