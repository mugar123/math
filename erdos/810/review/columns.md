# Revisión independiente de la ampliación por columnas

27 de diciembre de 2026. Revisé [la propuesta](versions/columns-input.md)
y [el manuscrito](../paper/rainbow.tex) frente a la [formulación](../sources/ErdosProblems/810.lean)
del problema 810. El SHA-256 de la propuesta termina en `fdc0d1ba` y el del
manuscrito en `58cae8d8`.

**Dictamen.** La reducción inicial y la ampliación son correctas. El último
paso pierde un factor $M/r$. No se deduce la cota propuesta para anchura
polinómica. A continuación doy contraejemplos al incremento de energía
uniforme con $M=r^{\Theta(\log\log r)}$, incluso entre tablas obtenidas por la
ampliación indicada. Esta anchura supera toda potencia fija de $r$. La
revisión no resuelve el caso polinómico ni el problema 810.

## 1. Reducción y ampliación

Un corte aleatorio conserva en media la mitad de las aristas. Se completan
ambas orillas con vértices aislados hasta $n$. Si la densidad es $a>0$, se
descartan las celdas que pertenecen a grupos de multiplicidad mayor que
$L=\lceil8/a\rceil$ en una fila o columna. La suma de los cuadrados de las
multiplicidades de cada lado es a lo sumo $2n^2$, pues un par de filas
puede presentar dos celdas de igual color en una columna a lo sumo una vez,
y se aplica el mismo argumento a las columnas. Se pierden a lo sumo
$4n^2/L\le an^2/2$ celdas. Dentro de cada color queda un grafo bipartito de
grado máximo $L$, descomponible en $L$ emparejamientos por el teorema de
Kőnig. Separar colores nunca crea una repetición. Para densidad resultante
$\delta$, al menos $\delta n/2$ filas tienen densidad al menos $\delta/2$.

En la ampliación, dos celdas distintas de igual color determinan el mismo
pivote $i$, idénticas coordenadas ajenas a $i$ y dos celdas originales del
mismo color. La coloración propia implica que difieren tanto las filas
como las columnas originales. Cada cruce conserva todos los bits de su fila
salvo, a lo sumo, el del pivote. Si este pasa a cero, la palabra cae en $D$.
Así, un cruce ocupado exige que el cruce original esté ocupado. En particular
también se conserva la condición más fuerte de que ambos cruces estén vacíos.
La prueba admite coordenadas repetidas dentro de las tuplas.

Una palabra con $s$ unos tiene $s$ predecesores distintos, diferentes de la
palabra. Su probabilidad de aceptación es $(3/4)(1-(3/4)^s)$. Bajo la medida
uniforme en todas las tuplas, para una fila de densidad $p$ se tiene
$s\sim\mathrm{Bin}(q,p)$. La media sobre $D$ es por tanto
$(3/4)(1-(1-p/4)^q)$. Si $q>\log(6)/[-\log(1-\delta/8)]$ la media global
supera $5/8$, y se elige un único $D$ para toda la tabla. El argumento de la
media no necesita una elección que funcione por separado para cada fila.
El número de colores es a lo sumo $qCn^q$.

## 2. Pérdida en la proyección

En una tabla propia de $r$ filas y $M$ columnas con a lo sumo $BM$ colores,
normalícense la energía y el exceso por $rM$. Cada bloque no vacío de $W_z$
tiene norma al cuadrado exactamente uno. El recuento de cruces y la
desigualdad de Cauchy–Schwarz del manuscrito dan
\[
 \langle A_{\mathcal P}-A,W\rangle\ge hrM-kBM/2,
 \quad \|W\|^2\le BrM,
 \quad \|W_z\|^2\le k.
\]
El término $kBM/2$ es una **cota superior** del error en la dirección
necesaria. El número de cruces también puede quedar muy por debajo de la
mitad de la masa.

Si $r\ge kB/h$ y el aumento acumulado es menor que $h^2/(16B)$, hay un
color con $\langle A_{\mathcal Q}-A,W_z\rangle\ge hr/(4B)$. Tras dividir
por ese color, la ortogonalidad solo garantiza
\[
 \frac{hr}{4B}
 \le \sqrt{rM\,(\mathcal E_{\mathcal Q'}-\mathcal E_{\mathcal Q})}\sqrt{k},
 \qquad
 \mathcal E_{\mathcal Q'}-\mathcal E_{\mathcal Q}
 \ge \frac{h^2 r}{16B^2 k M}.
\]
Para garantizar el aumento deseado con esta estimación harían falta hasta
$\lceil BkM/r\rceil$ divisiones. La cota correspondiente para el número
de clases es $k2^{\lceil BkM/r\rceil}$. Cuando $r=\Theta(n)$ y $M=n^q$ con
$q\ge2$ fijo, la cota ya excede $r$ en la primera etapa. La cota trivial de
$r$ clases no permite reiniciar el recuento de cruces. La prueba sí da un
incremento controlado si $M/r$ está acotado por una constante.

## 3. Una familia explícita que impide una mejora uniforme de esta estimación

Sea $d$ múltiplo de cuatro. Por selección voraz de palabras binarias de
longitud $d$ a distancia de Hamming al menos $d/4$, se obtienen
$2^{\Omega(d)}$ palabras. En cada paso se eliminan a lo sumo
$\sum_{j\le d/4}\binom dj\le2^{H_2(1/4)d}$, con $H_2(1/4)<1$. Se retiene
una potencia de dos $r=2^{\Theta(d)}$ de palabras y se codifican con signos
$X\subset\{-1,1\}^d$. Las columnas y los colores son los vectores de
$Y=(\mathbb Z/(4d)\mathbb Z)^d$. En $(x,y)$ se escribe $y+x$ si
\[
        x\cdot y\pmod {4d}\in\{0,\ldots,d/2-1\}.
\]
Cada fila tiene densidad $1/8$ porque el producto escalar es sobreyectivo.
La coloración es propia. Si $y+x=y'+x'$ y las celdas son distintas,
\[
 x\cdot y'-x\cdot y=x\cdot(x-x')=2\,\mathrm{dist}(x,x')\in[d/2,2d].
\]
Este desplazamiento da un intervalo disjunto del original módulo $4d$.
Intercambiando las celdas se ve que ambos cruces están vacíos.

Antes de la ampliación, se concatenan copias de esta tabla para las
$r(r-1)$ permutaciones afines $u\mapsto au+b$, $a\ne0$, de las filas
indexadas por $\mathbb F_r$. Se usan paletas disjuntas en las copias. Por
doble transitividad, todos los pares ordenados de filas distintas tienen
la misma distribución conjunta de bits en una columna aleatoria.
También la tienen después de tomar tuplas, pues las parejas de bits en las
coordenadas son independientes e idénticamente distribuidas, y cada fila
aplica la misma función de aceptación. Con $q=64$ se obtiene para algún $D$
\[
 d'\ge\frac34(1-(31/32)^{64})>\frac58,\qquad
 M=\big(r(r-1)(4d)^d\big)^{64}=r^{\Theta(\log\log r)}.
\]
Hay a lo sumo $64M$ colores. Si $A'$ es la nueva matriz de ocupación y
$P_0=J/r$ la proyección a filas constantes, su matriz de Gram centrada cumple
\[
 (I-P_0)A'(A')^T(I-P_0)/M=\lambda(I-P_0),
 \qquad 0\le\lambda\le\frac{r}{4(r-1)}.
\]
La forma de la matriz se sigue de que su diagonal y sus entradas fuera
de ella son constantes. La cota se obtiene tomando trazas y usando que
la varianza de cada columna es a lo sumo $1/4$. Para cualquier partición
de filas en $k$ clases, la diferencia de su proyección y $P_0$ es una
proyección de rango $k-1$. En consecuencia
\[
 \mathcal E_{\mathcal P}-\mathcal E_{\{X\}}
      =\lambda(k-1)/r\le (k-1)/(4(r-1)).
\]
Por tanto, el exceso inicial es al menos $5/64$ y **ninguna** partición de
$o(r)$ clases produce un incremento positivo constante. Esto también
descarta agrupar colores para obtener tal incremento en toda tabla de
tuplas sin utilizar la relación adicional entre el número de filas y la
anchura inicial.

## 4. Qué implicaría el caso polinómico

En un grafo bipartito con orillas $Y,Z$ de tamaño $m$ cuyas aristas se
parten en emparejamientos inducidos $E_x$, hágase una fila por
emparejamiento. Póngase $z$ en $(x,y)$ si $yz\in E_x$. La tabla es propia
porque las aristas son distintas y cada fila es un emparejamiento. Si se
repite $z$ en $(x,y)$ y $(x',y')$, la presencia de $(x,y')$ implicaría que
$y'z$ es una arista extra entre extremos de $E_x$. El otro cruce también
está vacío. Si cada emparejamiento tiene al menos $pm$ aristas y hay
$r\ge m^\alpha$ de ellos para $p,\alpha>0$ fijos, la ampliación con
$q=q(p)$ daría densidad superior a $5/8$ con $M=m^q\le r^{q/\alpha}$ y
a lo sumo $qM$ colores.

Así, probar la cota rectangular para todos los exponentes polinómicos
descartaría también un número polinómico de emparejamientos inducidos
de tamaño lineal en grafos de Ruzsa–Szemerédi. Para pasar de grafos
generales a bipartitos basta usar el doble recubrimiento bipartito,
duplicando cada arista y cada emparejamiento.

Revisé el [trabajo de Liu, Naidu, Nguyen y Sundaresan](https://arxiv.org/abs/2610.36577v1),
proposición 2.2, que da una formulación de la construcción de
[Goel, Kapralov y Khanna](https://doi.org/10.1137/1.9781611973099.41).
Se obtienen al menos $m^{c/\log\log m}$ emparejamientos de tamaño
$\lfloor (1/2-\eta)m\rfloor$ con $\eta>0$ fijo pequeño. La garantía del
exponente no es constante. La [cota de Jin, Xiao, Li y Xiao](https://arxiv.org/abs/2612.34390v1),
teorema 1.1, exige emparejamientos de tamaño exactamente $N/4$ sobre $N$
vértices, y que sean inducidos. Aquí, aun cuando ambos cruces estén
vacíos, las dos orillas que corresponden a columnas y colores tras la
ampliación pueden tener tamaños $M$ y $qM$. Una fila de densidad $5/8$
tiene $5M/8$ aristas y el umbral correspondiente sería $(q+1)M/4$ si
se completa la segunda orilla a $qM$. La sola densidad no da la hipótesis.
Tampoco vi una solución del caso polinómico en las consultas de arXiv
sobre grafos de Ruzsa–Szemerédi, tablas de almacenamiento en caché,
sistemas de ternas y problemas antirramsey. La búsqueda no constituye
una certificación de ausencia de resultados.

Como control finito adicional, en $d=2$ con las cuatro palabras de signos
y $64$ columnas se obtuvieron $32$ entradas y ocho pares de celdas de
igual color. Enumeré esos pares y, con $q=2$, las dieciséis opciones de $D$
y todas las tuplas, incluidas las repetidas. En todos los casos ambos
cruces estaban vacíos. Los argumentos anteriores son independientes de
esa comprobación.
