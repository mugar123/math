# Arbitraje independiente de los ciclos de elecciones repetidas

28 de diciembre de 2026. Revisión matemática y computacional por un subagente de Codex ajeno a la autoría. Las versiones de entrada quedaron en `3fdb53458ed101949ec169063fa547bc38bb1ae8`. Al final constan sus huellas SHA-256 y la de una corrección documental.

## Dictamen y alcance

**Acepto el teorema y el corolario de [los ciclos](../notes/tournament-cycles.md), la [cota espectral](../notes/tournament-spectrum.md) de la que dependen y los dos resultados de [las muestras](../notes/probe-matchings.md) con los alcances que declaran.** No quedan objeciones pendientes.

La [formulación formal del 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) pide algún $\epsilon>0$ común a todos los órdenes suficientemente grandes. Admite cuerdas y sólo exige la distinción de los seis pares de colores en cada ciclo de cuatro vértices distintos. La [reducción a orientaciones](../notes/orientations.md) admite pares sin arcos y sólo necesita una masa positiva de conjuntos de tamaño lineal en una ley de soporte lineal. Para $r\ge3$ la uniformidad de las elecciones y (1) fuerzan que cada fila de $H$ esté equilibrada, pues sus medias suman cero dos a dos. Recíprocamente, con marginal común y sin arcos opuestos, una media de $r/2$ incluyendo los lazos satura todas las desigualdades $p_i+p_j\le1$ y fuerza un torneo. La reducción desde una densidad positiva arbitraria no proporciona esta saturación.

Incluso en torneos, $N=2r$ cumple holgadamente la primera alternativa del corolario. La segunda permite que haya muchas direcciones singulares pequeñas. **Estas notas dejan abierto el 810.** No examiné prioridad absoluta ni verifiqué los argumentos en Lean.

## Cota espectral de partida

**Repeticiones y eliminación.** Tres elecciones del mismo índice exigirían tres signos opuestos dos a dos. Por tanto $r\le2N$. Cuando coinciden $i,j$ en $y$, cualquier otro índice usado iguala sus dos signos por la ecuación (1), mientras $y$ los distingue. Esto da (3) de la nota de ciclos, incluso con columnas idénticas.

Para $\alpha>0$ fijo hay a lo sumo $r/(2\alpha)$ pares no ordenados con $p_{ij}\ge\alpha$. En $N$ muestras independientes, conservar la primera aparición de cada par e índice produce un grafo simple. Ningún par aparece dos veces en una muestra, y la restricción a un único índice distinguible en cada muestra del par excluye aristas cruzadas entre sus extremos. Al añadir los pares como tercera parte hay $O_\alpha(N)$ vértices, al menos $2N$, y a lo sumo $N^2$ triángulos. Todo triángulo corresponde a una arista conservada y dos triángulos distintos no comparten arista. Por [el lema de eliminación de triángulos, exposición de Fox, p. 2](https://arxiv.org/abs/1006.1300v2), el número conservado es $o_\alpha(N^2)$ uniformemente en las muestras. La probabilidad $u$ de una coincidencia especificada está acotada por $1/N$. La concavidad de $1-e^{-x}$ en $[0,1]$ da $1-(1-u)^N\ge(1-e^{-1})Nu$. Se obtiene $\sum_{p_{ij}\ge\alpha}p_{ij}=o_\alpha(N)$. Los demás cuadrados suman a lo sumo $\alpha r/2$. Al hacer tender $\alpha$ a cero se deduce $\sum_{i<j}p_{ij}^2=o(N)$. La suma ordenada vale el doble. Para escribir $o(r)$ basta que $r$ y $N$ sean comparables, como en la contradicción espectral.

**Bloques rectangulares.** $WW^\top$ es diagonal de multiplicidades y $W^\top W-I$ indica las coincidencias fuera de la diagonal. Esto justifica los dos momentos y $\|W\|_{\rm op}\le\sqrt2$. Si $r\ge(1+\epsilon)N$, se fija $M$ como en la nota. En las bases singulares, $B_{12}$ tiene tamaño $\ell\times(r-\ell)$ y $B_{21}$ tiene tamaño $(N-\ell)\times\ell$. El bloque $\Sigma_2$ es rectangular. Al invertir $\Sigma_1$, el término $B_{21}^\top\Sigma_2^\top$ cuesta a lo sumo $\|B_{21}\|_F$ y el otro a lo sumo $2\sqrt\ell/M$. Usando $\|B_{21}\|_F\le\sqrt{2\ell}$ se obtiene (4). Si $\ell=0$ la estimación es inmediata.

Restar las dos normas al cuadrado cancela el bloque común $B_{11}$. La diferencia esperada es $(r/N-1)\ell-\langle E,U_1U_1^\top\rangle_F$. Por Cauchy–Schwarz el último término tiene módulo $o(\sqrt{r\ell})$. Luego $(\epsilon/2)\ell\le o(\sqrt r)\sqrt\ell$ y $\ell=o(r)$. Aunque $DF$ puede ser asimétrica, su traza está dominada por su norma nuclear y ésta por $2\ell(1+\sqrt2M)$. En la diagonal, $F_{ii}=L_{i,Y_i}$, de modo que la esperanza de esa traza es $\langle H,L\rangle_F/N=\|L\|_F^2/N\ge r-M^2$. Se contradice la cota anterior con $M$ fijo. El testigo de seis vértices y cuatro etiquetas invalida la sustitución por $r\le N$ en todo orden.

## Ciclos de dos rondas independientes

**Marcas, cuerdas y cruces, §§1–2.** Los emparejamientos superpuestos dan caminos, vértices aislados y ciclos alternantes. Las aristas paralelas cuentan como un ciclo y su número esperado es $\sum_{i<j}p_{ij}^2=o(N)$. Para una columna de $Z=V_t\cap V_s$ el signo cambia al recorrer una arista exactamente cuando ésta lleva su marca. En un ciclo el número de cambios es par y cada emparejamiento aporta como máximo uno. Luego toda marca compartida que aparece en el ciclo aparece dos veces en él, una en cada paridad. Si ambas apariciones son contiguas, el vértice común eligió lo mismo en ambas rondas. El número de vértices con elección igual en ambas rondas tiene esperanza $r/N$, que acota el recuento de estas adyacencias. Esto usa independencia entre rondas, sin independencia dentro de ninguna.

Para una marca $y$ de cuerda, cualquier columna de $Z$ con signos distintos entre $i_t,i_s$ cambia en el ciclo. Hay a lo sumo $K$ posibilidades si la longitud es a lo sumo $K$. Para $z\ne y$ hay desacuerdo exactamente cuando se cruza la cuerda de $z$, porque cualquiera de los caminos entre los extremos escogidos atraviesa una sola aparición de $z$ en ese caso. La elección del menor vértice como representante es válida. El propio $y$ puede añadir un desacuerdo en el recuento de triángulos, pero ya está incluido en la cota $K$.

La segunda aplicación de eliminación requiere controlar una cubierta elegida **después** del muestreo. Fijados $K,y$ y el signo, hay $3N$ vértices y a lo sumo $KN^2$ triángulos. La cota de cubierta $\gamma_K(N)N^2$, con $\gamma_K(N)\to0$, es uniforme para todos esos grafos. Para cada par de muestras adverso se selecciona una sola cuerda testigo $z$ usando sólo las dos rondas. La multiplicidad de cada arista entre índices es a lo sumo uno. Fijada la ronda izquierda y $z$, el otro índice elige $z$ en uno de dos vértices determinados. Fijada la derecha y $z$, el índice izquierdo elige $y$ en uno de a lo sumo dos vértices determinados. En ambos sentidos el segundo momento de la multiplicidad está acotado por
$$
 N(2/N)+N(N-1)(2/N)^2\le6.
$$
Para un signo, la suma esperada de cuadrados de multiplicidades sobre todas las aristas es a lo sumo $13N^2$. Cauchy–Schwarz y la concavidad de la raíz dan a lo sumo $\sqrt{13\gamma_K(N)}\,N^2$ triángulos seleccionados en esperanza. Esto evita suponer independencia de las aristas de la cubierta. Sumando ambos signos, dividiendo por $N^2$ y sumando sobre las $N$ marcas se obtiene $o_K(N)$ ciclos excepcionales en esperanza. Cada $y$ aparece en a lo sumo una cuerda por par de muestras. El testigo de seis vértices tiene doce pares ordenados que requieren este tipo de excepción, por lo que descartarla sin promedio sería injustificado.

**Cobro de dos marcas, §3.** Los dos arcos abiertos de la cuerda inicial son disjuntos y la contracción de cada uno termina. Al tener los extremos paridades opuestas y no contiguas, el arco final tiene al menos dos posiciones internas. La vecina interna del extremo $s$ es de tipo $t$. Emparejarla dentro violaría la minimalidad y hacerlo fuera daría un cruce entre extremos contiguos. Sin cuerdas hay al menos dos posiciones $t$ directamente. Ninguna marca cobrada se repite en otro ciclo.

Comprobación independiente en $2m$ posiciones. En cada extremo pareado $j$ sea $d_j$ la distancia al compañero avanzando cíclicamente. Las distancias son impares entre $3$ y $2m-3$. En posiciones pareadas contiguas la ausencia de cruce exige $d_j>d_{j+1}$, pues los compañeros deben llegar en orden inverso. No puede estar pareado el ciclo entero y cada racha pareada tiene longitud a lo sumo $m-2$. Si faltase una sola marca de cada paridad, habría a lo sumo dos rachas y $2m-2>2(m-2)$ extremos. Esto confirma la necesidad de dos ausencias de cada paridad.

Los ciclos de longitud mayor que $K$ son a lo sumo $r/K$. Primero se hace crecer $N$ a $K$ fijo y después $K$, lo que justifica (4) sin una tasa cuantitativa del lema de eliminación.

**Valores singulares, §4.** La matriz de diferencias restringida a $Z$ tiene sumas absolutas por fila y columna acotadas por $2$ y $4$, respectivamente. Su norma es a lo sumo $\sqrt8$. La suma parcial por piezas tiene ambas cotas a lo sumo $L$ y puede omitir las aristas que cierran ciclos. La aproximación tiene error de operador a lo sumo $\sqrt8L\le4L$. Hay $r-q_t-q_s+C_{ts}$ componentes incluyendo los aislados. Cortar cada componente en piezas consecutivas añade a lo sumo $r/L$ piezas en total. Las columnas fuera de $Z$ añaden rango a lo sumo $N-|Z|$. El núcleo izquierdo de la aproximación proporciona por minimax
$$
 d_{4L}(H)\ge |B_t\cap B_s|-C_{ts}-2(N-r)-r/L.
$$
Se incluyen los ceros izquierdos también si $r>N$. Con $b_y=\Pr(y\in B_t)$ y $\delta=1-r/N$, la probabilidad de repetición de $y$ vale $b_y-\delta$. Así $\sum b_y=N(\rho+\delta)$ y por independencia, (4) y Cauchy–Schwarz,
$$
 \frac{d_{4L}}{N}\ge
 \frac{(\rho+\delta)^2}{2}+\frac{\delta(\rho+\delta)}2
 -2\delta-\frac{1-\delta}{L}-o(1).
$$
Como $\delta\to0$ y $\rho$ es acotada, se obtiene incluso $\rho^2/2-1/L-o(1)$ para cada $L$ fijo. Esto implica (2).

## Repeticiones aisladas y corolario

**§5.** Sea $q>0$ el número de repeticiones en la ronda testigo y $b=N-r+q$ el de etiquetas omitidas. La pareja de filas elegida tiene distancia $d\le b+1$. En cualquier ronda, fuera de las dos filas implicadas, una diferencia entre sus columnas escogidas se carga a una etiqueta de desacuerdo de las filas, con multiplicidad a lo sumo dos. La distancia entre columnas es a lo sumo $2d+2$. Coincidir de etiqueta cuesta probabilidad a lo sumo $d/N$, así que por uniformidad hay a lo sumo $d$ etiquetas sin otra a esa distancia.

Tres columnas con dos distancias incidentes de tamaño a lo sumo $h$ concuerdan en al menos $r-2h$ filas. Entre estas filas, las que eligen cualquiera de las tres tienen signos comunes opuestos dos a dos. Son a lo sumo dos y su esperanza es al menos $3(r-2h)/N$. Por tanto, si $3(r-2h)>2N$, las parejas próximas son un emparejamiento. Vale para ambos umbrales de la prueba cuando $r/N\to1$ y $q=o(N)$.

En la ronda testigo hay $b+q$ etiquetas sin uso único. Descartarlas junto con sus compañeras deja al menos $f=N-d-2(b+q)$ extremos de filas emparejados. Denoto por $f_*$ el número efectivo de extremos. Las dos filas de cada pareja difieren en a lo sumo $d'=2d+4+b$ columnas. Para una etiqueta usada fuera de las dos propias basta elegir un solo representante de fila para cargar el desacuerdo. En una nueva ronda, o se cambia el signo al pasar a la fila compañera en la misma columna o se cambia en la misma fila al pasar a la columna compañera. Esto último usa el emparejamiento fijo, posiblemente mayor, de umbral $2d'+2$. El primer recuento tiene esperanza a lo sumo $f_*d'/N$. Para el segundo hay a lo sumo $N$ parejas ordenadas de columnas, con a lo sumo $2d'+2$ filas de desacuerdo en cada una y probabilidad de incidencia $1/N$. Así
$$
 f_*(1-d'/N)\le 2d'+2.
$$
Con $q=o(N)$ el lado izquierdo es $N-o(N)$ y el derecho $o(N)$. Es importante contar ambos extremos de cada pareja de filas.

**§6.** La negación del corolario permite elegir órdenes estrictamente crecientes para $c=\eta=1/j$ y $M=4j$. La cota espectral y el fallo de la primera alternativa fuerzan $r/N\to1$. Por monotonía, $d_{4L}/N\to0$ para cada $L$ fijo. Sólo después de este límite se hace crecer $L$, obteniendo $\rho\to0$. Si $\Pr(q_t>0)$ estuviera separada de cero en una subsucesión, la media condicional de $q_t$ sería $o(N)$ y existiría una ronda del soporte prohibida por el §5.

Al condicionar en $q_t=0$, el soporte sigue siendo finito y cada incidencia tiene probabilidad a lo sumo $2/N$ eventualmente. Necesariamente $r\le N$. Añadir filas siempre omitidas da biyecciones parciales y los signos cruzados opuestos implican la condición (4) en ambos órdenes. Tomé como antecedente el [teorema 2 de listas](../notes/swap-lists.md), con la misma huella que en [su revisión](swap-lists.md). Se aplica con $n=N$, $C=2$, $a=1-r/N$, $b=r/N^2$ por las diagonales y $0<d=a+b\le1/2$ eventualmente. Primero $d\gg1/\log^2 N$, luego $d/b\gg N/\log^2 N$. La segunda aplicación da $d\gg1/\log N$ y restar $b\le1/N$ conserva el orden. Esto contradice $a<1/(j\log N)$. En la otra alternativa truncar todos los valores singulares a lo sumo $M$ cuesta a lo sumo $M\sqrt r$ en norma de Frobenius, incluso contando los ceros.

## Emparejamientos de muestras

La [completación por permutaciones](../notes/reflections.md) conserva exactamente las celdas del color en el rectángulo real. El grafo de las parejas ficticias restantes tiene grado mínimo al menos la mitad del tamaño de cada lado y admiten emparejamiento perfecto por Hall. La identidad $A\cap R_iA=M_i$ se conserva al borrar celdas actualizando $M_i$. Al intercambiar una muestra, el color marcado sigue siendo único porque todos sus puntos son fijos y el intercambio es biyectivo. Ninguna otra posición ocupada queda ocupada. Para cada posición marcada hay una única arista incidente de ese nombre desde cualquiera de los lados, por inversión. Toda arista comparte exactamente una marca entre sus extremos. De aquí se deducen simplicidad e inducción.

En una posición fijada con color $i$ de tamaño $s_i$, cada conjunto de $h$ aristas adicionales requiere incluir sus filas y sus columnas. Las dos inclusiones son independientes, con probabilidades $(a-1)_h/(N-1)_h$ y $(b-1)_h/(N-1)_h$. Esto comprueba la fórmula exacta, también para $a=1$ o $b=1$. La primera corrección da la cota de unión. Como $\sum_i s_i(s_i-1)\le(N-1)|A|$, la pérdida es a lo sumo $(k-1)^2/(N-1)$ cuando $a=b=k$. Para $k^2=o(N)$ se tiene $\log M=2k\log N+o(1)$. En la aplicación directa del lema cualitativo de eliminación, $k^2=o(M)$ permite que incluso $s=\Theta(M)$ cumpla $sk^2=o(M^2)$.

Cotejé [Jin, Xiao, Li y Xiao, pp. 1–2, teorema 1.1](https://arxiv.org/abs/2612.34390v1). Sus $2M$ vértices totales exigen $M/2$ aristas por emparejamiento, con $M$ par. La [proposición 2.2 de Liu, Naidu, Nguyen y Sundaresan](https://arxiv.org/abs/2610.36577v1) efectivamente enuncia ejemplos bipartitos con $M$ vértices por lado, $\lfloor(1/2-\epsilon)M\rfloor$ aristas por emparejamiento y al menos $M^{c_\epsilon/\log\log M}$ emparejamientos para todo $M$ grande y $\epsilon$ fijo suficientemente pequeño. Esta cantidad supera cualquier potencia fija de $\log M$. Comprobé los enunciados bibliográficos, sin arbitrar esas prepublicaciones.

En la construcción de menor tamaño, cada fila contiene $m-1$ entradas porque la columna original $p_i x$ tiene grado $m$ y se suprime $x$. El otro cruce no puede estar ocupado, de modo que la densidad es $(m-1)/(n-m)$ cuando $m>0$ y $n>m$. Las cuatro permutaciones de orden diez cumplen la condición original. Las etiquetas por fila de origen y por color anterior producen, respectivamente, $(5,8;7,5)$ y $(0,1;2,0)$ en las posiciones citadas. El contraejemplo excluye sólo esas reglas.

## Reproducción y resolución de la observación documental

Con Python 3.12.14 y NumPy 2.3.5 reproduje sin diferencias las cuatro salidas originales. Comprobé directamente el testigo SAT guardado. Para el [control independiente](cycles-check.py) sólo se requiere la biblioteca estándar. Se puede repetir el cotejo en Bash desde la raíz del proyecto.

```sh
set -euo pipefail
for p in tournament_cycles tournament_spectrum probe_matchings orientations
do
    python3 -B "experiments/$p.py" | cmp - "outputs/${p//_/-}.txt"
done
python3 -B experiments/check_tournament.py
python3 -B review/cycles-check.py | cmp - outputs/cycles-review.txt
```

**Observación resuelta.** La última frase sobre tolerancias en la [versión inicial de la cota espectral](versions/tournament-spectrum-input.md) sólo daba $10^{-9}$. Al cotejar el [programa](../experiments/tournament_spectrum.py) encontré tres umbrales distintos. Los residuos deben ser menores que $10^{-9}$, las dos desigualdades de norma admiten $10^{-10}$ de margen y el rango numérico usa $10^{-8}$. Verifiqué la diferencia completa entre versiones. La [corrección](../notes/tournament-spectrum.md) precisa los tres valores y deja intacta la demostración.

La [salida independiente](../outputs/cycles-review.txt) contiene las siguientes comprobaciones exactas.

* La inclusión y exclusión sobre las aristas prohibidas de un ciclo de $2m$ posiciones calcula el total de emparejamientos parciales sin extremos de la misma cuerda contiguos. El número de elecciones de $j$ aristas prohibidas disjuntas es $\frac{2m}{2m-j}\binom{2m-j}{j}$, separando las que usan una arista fija. La enumeración por distancias decrecientes coincide con los recuentos hasta longitud 16 y deja 27 718 configuraciones admisibles de 3 679 688 a longitud 18.
* Para las cinco leyes originales y otra que triplica cada etiqueta desplazando todas las elecciones de una ronda a una misma copia uniforme, se recorrieron 464 pares de rondas y 1920 cortes en piezas. Se comprobaron paridad, desacuerdos de signos, cruces, multiplicidades condicionales, sumas de omisiones, rango y error de operador. El control de rango cuenta por congruencia entera la inercia positiva de $AA^\top-t^2 I$.
* Para esas leyes, las filas no paralelas son ortogonales. Esto permite calcular con enteros los proyectores singulares multiplicados por $N$ y verificar 352 combinaciones de ronda y umbral. Se incluyó la igualdad en el umbral 2. En la tabla triplicada hay valores singulares $\sqrt{24}>4$. En la estimación de $\|F\|$ se comprobó directamente la cota $1+7M/5$, suficiente en estos ejemplos.
* Contando subconjuntos sin ordenar y restaurando después el orden de las listas, se obtuvieron 20 160, 12 984 y 7560 aristas por marca. Como control de la fórmula alternada, dados el color de tamaño $s_i$ y la celda raíz, se pueden elegir primero $j$ de sus otras filas y $a-1-j$ de las restantes. Entonces quedan $N-1-j$ columnas admisibles para las $b-1$ elecciones. Este recuento hipergeométrico positivo da los mismos tres resultados.

Estos cálculos no establecen por sí solos los límites asintóticos.

## Identificación de versiones

```text
262660467a84adeaa7c91736fc66f1d8393419766392814a5774052927e0593f  notes/tournament-cycles.md
02fe86ca7285e0dd61795b798473a1ebd156ec362537bd5c15e134e1a56467c4  notes/tournament-spectrum.md
8652c9f0333ec48cf3d028af1787642ac5ec941475f159c8282042a274e26f75  notes/probe-matchings.md
d85f22e29bf8c8be1d2ab2ca866e389358bde5f5c9831699fe74f28fb619201e  notes/reflections.md
8e70f5d0f69d98a6a5ab6c220279a19ba18d25b28bc124129bb1207f142ba9e0  notes/orientations.md
a8ef531e21e3b6ab88a6243ffbd4d742f8a3d3223fbe5e12955c4456e4bd95df  notes/swap-lists.md
64d6df00b8341d6acdc57d58a408ecdb890f05dc34b4da7f3f0dbc206631ee1d  review/versions/tournament-spectrum-input.md
5e15ae59b8063b6f4c340c2f56c41b30ada722056bee180b2fcdd91f3a19cbd7  review/swap-lists.md
24da9790e0329c4a8007b1653f5990e847235568a3b39f1602bc778a1fb3f32e  experiments/tournament_cycles.py
b12299c6292f407300836c99a12a3337b1f715c8d3eeac1e48e9bbfc46988ac7  experiments/tournament_spectrum.py
e9410673da7703533ab48435eb20152982a61ea4e9de7f56a3b871afe564ad3c  experiments/probe_matchings.py
96db4d501cb8d3a43707a30faaac8a07cf1f7e3580f9dd663d3e4969b2538d01  experiments/orientations.py
c83890451326c043169bad43c75974292073ffb7b8ffade8829df7b2fb34c028  experiments/check_tournament.py
9140ba5eed6ed8b40f1988bc0100075784cddfeb3d62316fb74fc2f272da797e  outputs/tournament-cycles.txt
4451f1187452eb2c65907171ad20553ad02704a36b93cb04a5d14251119e9b99  outputs/tournament-spectrum.txt
aadba5213825e95b52ca675db950d1e2db2291acbf8ac94356a5ae6badb45af7  outputs/probe-matchings.txt
f226d811a67abbe62d545451da13888f6875bfa642e0f698d9a0b6e35a06f80e  outputs/orientations.txt
d113e1fd71e0bc732658484d1a56eed8fe62c6df902e433488164ece299f90c3  outputs/tournament6.json
65999ff81a4e3122be0927147e3d0f9b09500d7786cdaae4913527bf9cea9feb  review/cycles-check.py
0c7054631ac81780eb44d8e94a69767ec9b9ccda36a4661e3c02ab3674080fbd  outputs/cycles-review.txt
```
