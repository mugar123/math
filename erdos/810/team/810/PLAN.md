# Problema 810. Plan y registro de coordinación

27-XII-2026, 13.08 UTC. Orquestación de dos investigadores y una vía propia. Se coordina con la línea espectral independiente del agente principal.

## Objetivo y normalización

El objetivo afirmativo exige una misma constante ε > 0 para todo entero n suficientemente grande. Una sucesión con cociente acotado bastaría, pues se pueden añadir aislados. Una sucesión arbitraria de densidad positiva no bastaría sin justificar la interpolación. Una refutación por o(n²) es más fuerte que la negación formal.

Se usa la formulación bipartita propia, tal como anticipa el resultado registrado en [Ledger](../../sources/ledger810.json). Tras un corte aleatorio queda al menos media densidad de aristas. En cada estrella del corte, de cada clase cromática de tamaño k se conservan una arista y se borran k−1. Cada par de hojas de la misma clase sólo puede aparecer centrado en una estrella de ese lado, pues otro centro daría un cuadrilátero no arcoíris. La suma de los binomios de k sobre 2 es O(n²). Para justificar que las pérdidas son o(n²) se requiere un argumento adicional, desarrollado abajo. Una vez conseguida la propiedad se añaden vértices aislados para igualar los tamaños de las partes al presupuesto de colores. La conversión inversa usa dos partes de tamaño ⌊n/2⌋.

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
