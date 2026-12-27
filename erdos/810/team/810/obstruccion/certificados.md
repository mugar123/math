# Cuántos emparejamientos admite el mismo soporte

27 de diciembre de 2026. Esto restringe los levantamientos de [la ley de dos filas](delsarte.md) al régimen lineal. Es un resultado de recuento, insuficiente para decidir el problema 810.

## 1. Cota determinista

Sea $A$ una matriz de ceros y unos de orden $n$, $d\in[d_0,1]$ con $d_0>0$ fijo y $J$ la matriz de unos. Pongamos

$$
 F=A-dJ,\qquad
 C=1+\frac{\operatorname{tr}((FF^\top)^2)}{n^3}.
$$

Llamemos admisible a un emparejamiento de unos de $A$ en el que los dos cruces de cualesquiera dos aristas no son ambos unos. Se permiten todos los tamaños, incluido cero.

**Proposición.** El número de emparejamientos admisibles es como máximo $(2+C)^{O_{d_0}(n)}$. Para $C$ acotado, el logaritmo es $O_{d_0,C}(n)$, frente a la cota trivial de orden $n\log n$. La proposición no exige que las aristas de $A$ se puedan partir en emparejamientos admisibles.

**Certificado.** Sea $P$ la matriz de un emparejamiento admisible de tamaño $s=\beta n$, con $s\ge n/\log n$. Para cada celda $(x,y)$ el entero

$$
 B(x,y)=(AP^\top A)(x,y)
       =\sum_{(u,v)\in P} A(x,v)A(u,y)
$$

cuenta aristas que impiden añadir la celda, contando también la propia celda en caso de pertenecer a $P$. En todas las aristas de $P$ vale uno. Tomamos una muestra de $m=\lceil 8d_0^{-2}\log n\rceil$ aristas de $P$ sin reemplazamiento, posible para $n$ grande. Una celda con $B(x,y)\ge d^2s/2$ tiene probabilidad a lo sumo $(1-d_0^2/2)^m\le n^{-4}$ de no tener ninguna arista que la impida entre las de la muestra. Hay $n^2$ celdas. Existe por ello una muestra que descarta todas esas celdas. Ninguna arista de $P$ ajena a la muestra queda descartada.

Denotemos por $S,T$ los conjuntos de filas y columnas de $P$. El desarrollo exacto es

$$
 B(x,y)=d^2s+d(F1_T)(x)+d(F^\top1_S)(y)+(FP^\top F)(x,y).
$$

Declaramos excepcionales las filas donde $|(F1_T)(x)|>ds/8$ y las columnas donde $|(F^\top1_S)(y)|>ds/8$. El número total de índices excepcionales es a lo sumo

$$
 \frac{128\|F\|_{\rm op}^2}{d^2s}
 \le \frac{128\sqrt C n^{3/2}}{d_0^2s}
 =O_{d_0}(\sqrt{Cn}/\beta).
$$

Esto usa $\|F1_T\|_2^2\le s\|F\|_{\rm op}^2$ y la análoga para $S$. Fuera de las líneas excepcionales toda celda superviviente satisface $|(FP^\top F)(x,y)|>d^2s/4$. La desigualdad

$$
 \|FP^\top F\|_F^2
   =\operatorname{tr}\big((F^\top F)(P^\top FF^\top P)\big)
   \le \|F^\top F\|_F\,\|FF^\top\|_F
   \le C n^3
$$

se debe a Cauchy–Schwarz y $\|P\|_{\rm op}\le1$. En consecuencia el conjunto restante de candidatos tiene a lo sumo $16 Cn/(d_0^4\beta^2)$ celdas. En particular para $C$ y $1/\beta$ acotados, $O(\log n)$ aristas, junto con $O(\sqrt n)$ líneas excepcionales, dejan sólo $O(n)$ celdas candidatas en total.

**Recuento.** Se puede suponer $C\le\sqrt n$, pues en el otro caso la cota trivial $(n+1)^n$ basta. Los tamaños $s\le n/\log n$ admiten a lo sumo $\exp(O(n))$ posibilidades eligiendo las aristas ordenadas. Para los demás tamaños codificamos $s$, la muestra, las líneas excepcionales y todas las aristas de $P$ incidentes en ellas. El coste en logaritmo es

$$
 O_{d_0}\big((\log n)^2+\sqrt{Cn}(\log n)^2\big)=o_{d_0}(n).
$$

Los candidatos restantes se conocen ya a partir de $A$ y del certificado. Si $K=\lceil16 Cn/(d_0^4\beta^2)\rceil$, seleccionar hasta $s$ de ellos cuesta a lo sumo

$$
 \log\left(\sum_{j=0}^{s}\binom{K}{j}\right)
 \le \log(s+1)+s\log(eK/s)
 =O_{d_0}\big(n\log(2+C)\big),
$$

pues $K\ge 2s$ y $\beta\log(1/\beta)$ está acotado. Esta codificación prueba el recuento.

## 2. Aplicación a una ley de varias filas

En una tabla aleatoria de orden $n$ con $l\le C_0n$ colores determinados y soporte $A$, supongamos que casi seguramente es propia y sin rectángulos completos con diagonal repetida. Sea $T$ la variable aleatoria tabla completa, indicando también sus vacíos. Por la proposición se tiene la cota de entropía en logaritmo natural

$$
 H(T)\le n^2\log2+ O_{d_0,C_0}(n^2)\log(2+\mathbb E C).
 \tag{1}
$$

En efecto, se revela $A$ y luego un emparejamiento admisible por color. Basta la cota del logaritmo del tamaño del soporte de la ley condicional y la concavidad del logaritmo.

Si los dominios de cada dos filas tienen distancia de variación total $O(1/n)$ a dos subconjuntos independientes uniformes de tamaño $s=dn$, entonces $\mathbb E C=O(1)$. En este caso $d$ puede depender de $n$. Para verlo, la cantidad $\operatorname{tr}((FF^\top)^2)$ es la suma sobre pares de filas del cuadrado del producto escalar de las filas centradas. Los términos diagonales suman a lo sumo $n^3$. En el modelo independiente cada término no diagonal tiene esperanza igual a la varianza de una hipergeométrica con población $n$, $s$ elementos marcados y muestra de $s$, a lo sumo $n$. La variación total modifica cada esperanza en $O(n)$, ya que el término no supera $n^2$. Esto demuestra la afirmación.

Así, cualquier ley sobre un número lineal de filas que conserve los datos de cada pareja de [acoplamiento.md](acoplamiento.md) tiene $H(T)=O(n^2)$ en el caso cuadrado. El mismo razonamiento funciona con proporciones fijas entre filas y columnas, usando las matrices rectangulares en la prueba anterior. No basta que cada fila por separado sea uniforme. Para comparar, si todas las filas son independientes y cada fila es un emparejamiento uniforme de tamaño $s$ en $[n]\times[n]$, la entropía conjunta es

$$
 n\log\left(\binom ns^2s!\right)=\Theta_{d_0}(n^2\log n).
$$

La hipótesis del segundo párrafo de esta sección se cumple para la ley de dos filas de la [barrera semidefinida](delsarte.md). La cota (1) exige una pérdida de un factor logarítmico en la entropía conjunta en cualquier levantamiento a la escala lineal. No lo impide por sí sola. En general basta una semilla común de entropía pequeña para reproducir leyes marginales de mucha menor dimensión que el número de variables.

## 3. Qué no se ha probado

La cota determinista puede dejar de mejorar el orden trivial si $C$ crece como una potencia de $n$. La convergencia en norma de corte a una constante sólo implica $C=o(n)$ y no basta para tener $C=O(1)$. Incluso en este último caso el certificado todavía puede dejar exponencialmente muchos emparejamientos. En particular no se ha demostrado una cota sublineal para el tamaño de una colección disjunta.

## 4. Una cota universal sin hipótesis de momentos

Para cualquier soporte $A$ de orden $n$, el número de emparejamientos admisibles de tamaño $s\le n$ es como máximo

$$
                      e^{O(n)} n^{s/2}.                  \tag{2}
$$

El exponente $1/2$ del término con $s\log n$ no se puede reducir uniformemente en el soporte. Esta vez sirve una selección voraz de tipo Kleitman–Winston, a varias escalas, en el grafo de conflictos. Se permite que $A$ sea disperso.

Los vértices del grafo son los unos de $A$. Unimos dos cuando están en una misma línea o son opuestos en un rectángulo de unos. Los conjuntos independientes son exactamente los emparejamientos admisibles. En cualquier conjunto de $m\ge 4 n^{3/2}$ vértices, el grado máximo inducido es al menos $c m^3/n^4$ para una constante $c>0$. En efecto, en el tablero con sólo esos $m$ unos la suma de las codegrees de parejas de filas es al menos $m^2/(2n)-m/2\ge m^2/(4n)$. La suma de los coeficientes binomiales de orden dos de esas codegrees cuenta los rectángulos y es $\Omega(m^4/n^4)$ por convexidad, dado que la codegree media es al menos dos. Cada rectángulo da dos pares opuestos, cada uno determinando su rectángulo. Son conflictos también para el soporte original.

Para codificar un conjunto independiente, se mantiene una lista de candidatos. Se consulta el de mayor grado actual, con desempate fijado. Si pertenece al conjunto, se eliminan él y sus vecinos. En otro caso se elimina sólo él. Se detiene la consulta cuando quedan a lo sumo $L=4 n^{3/2}$ candidatos, y al final se especifica cuáles de ellos fueron seleccionados.

Dividamos las consultas según el número de candidatos justo antes de cada una. En la fase $j\ge0$, con número en $(2^j L,2^{j+1}L]$, hay a lo sumo $2^{j+1}L$ consultas y como máximo $a_j\le C_1n/4^j$ respuestas afirmativas, por la cota de grado inducido. Sólo hay $O(\log n)$ fases. Especificando los números $a_j$ y las posiciones de las respuestas afirmativas dentro de cada fase se puede reproducir el recorrido. Con $a_*$ selecciones en la lista final se tiene $a_*+\sum_j a_j=s$. El coste de especificar estos números enteros es $O((\log n)^2)$. Para las posiciones en la fase $j$ el coste logarítmico es como máximo

$$
 \log\binom{\lceil 2^{j+1}L\rceil}{a_j}
 \le \tfrac12 a_j\log n +
          a_j\log(C_2 2^j n/a_j)
$$

si $a_j>0$, y nulo en caso contrario. Sumados en $j$, los últimos términos cuestan $O(n)$ porque $a_j/n=O(4^{-j})$ y $x\log(1/x)$ es creciente para $0<x<e^{-1}$. Para la lista final se aplica lo mismo con $j=0$ y $a_*$ en lugar de $a_0$. Así se obtiene (2).

En particular, si se fija el soporte de $e$ unos y hay $l\le C_0 n$ colores etiquetados, el número de tablas propias sin rectángulos con color repetido es a lo sumo

$$
                          e^{O_{C_0}(n^2)} n^{e/2}.
$$

En efecto, se aplica (2) a cada clase y se suman los tamaños, con a lo sumo $(n+1)^l$ elecciones de la lista de tamaños. No se presupone que una combinación de las clases contadas sea disjunta.

Para ver la agudeza del exponente en (2), tómese el tablero de incidencia entre puntos y rectas del plano proyectivo sobre $\mathbb F_p$, de orden $n=p^2+p+1$ y regular de grado $p+1$. Como dos puntos distintos determinan una única recta, no hay rectángulos completos. Todo emparejamiento es admisible. El teorema del permanente de van der Waerden, aplicado a la matriz dividida por $p+1$, da al menos $(p+1)^n n!/n^n=e^{-O(n)}n^{n/2}$ emparejamientos perfectos. Éste es un ejemplo disperso y no da una cota inferior de ese orden para las tablas densas coloreadas por completo.
