# Cuánto puede dispersarse la ley de una celda antes de producir conflictos

28 de diciembre de 2026. Argumento candidato sobre la recoloración de un soporte fijo. Se usa una aproximación por medias de filas a dos escalas, con pesos por clase como en [la prueba para grafones](graphon.md). No se necesitan hipótesis espectrales sobre el soporte. El objetivo es una [mejora del recuento de coloraciones](entropia_soporte.md).

## Hipótesis y conclusión

Sea $A$ una matriz de ceros y unos de orden $n$. Una matriz no negativa $Q$ apoyada en sus unos representa pesos en las celdas. Se usa la norma de Schatten $\|Q\|_{S_4}^4=\operatorname{tr}((QQ^\top)^2)$ sin normalizar y la suma $|Q|=\sum_{x,y}Q(x,y)$. Para dos muestras independientes con esos pesos escribimos
$$
     M_A(Q)=\operatorname{tr}((QA^\top)^2)
        =\sum_{x,y,u,v}Q(x,y)Q(u,v)A(x,v)A(u,y).
$$
Cuando $|Q|=1$ es la probabilidad de dos cruces ocupados. Se incluyen las coincidencias de fila o columna y la diagonal.

**Teorema.** Sean $C,L$ fijos. En una sucesión de soportes $A$, sea $Q$ una matriz aleatoria no negativa apoyada en $A$, con
$$
           \mathbb E Q(x,y)\le C/n^2\quad\text{en cada celda},
                \qquad \mathbb E M_A(Q)\to0.
$$
Entonces
$$
       \mathbb E\left[|Q|\,1_{n\|Q\|_{S_4}\le L}\right]\to0.      \tag{1}
$$
La ley de $Q$ no tiene que estar apoyada en emparejamientos. En particular, si $|Q|=1$ siempre, entonces $n\|Q\|_{S_4}$ tiende a infinito en probabilidad. El recíproco no se afirma.

## Reducción a pesos con marginales de fila acotadas

Si (1) falla, ponemos $Q=0$ en el suceso $n\|Q\|_{S_4}>L$ y pasamos a una subsucesión con $\mathbb E|Q|\ge 2\delta>0$. Para $r_x=\sum_y Q(x,y)$ se tiene
$$
           \sum_x r_x^2\le n\|Q\|_{\rm op}^2\le L^2/n .
$$
Al borrar las filas con $r_x>B/n$, donde $B\ge L^2/\delta$, se pierde masa a lo sumo $L^2/B$ en cada matriz. La cuarta potencia de la norma de Schatten es una suma de productos no negativos de cuatro entradas, luego tampoco aumenta al borrar. En lo sucesivo tenemos
$$
   \mathbb E|Q|\ge\delta,\qquad r_x\le B/n,\qquad
   \|Q\|_{S_4}\le L/n,\qquad \mathbb E Q\le CA/n^2.              \tag{2}
$$

## Particiones y el test ponderado

Denotemos por $P_{\mathcal I}$ las medias de $A$ en una partición $\mathcal I$ de **filas**, manteniendo la columna completa. Para matrices del tablero escribamos $\|F\|_1=n^{-2}\sum |F(x,y)|$. Para $I\in\mathcal I$ escribimos $s_I=|I|/n$. El número de partes es a lo sumo $k$. Fijamos $0<\eta<1$ con $C\eta\le\delta/2$, y llamamos grandes a las partes de tamaño relativo al menos $\eta/k$.

Escribamos $P=P_{\mathcal I}$. Se cumple
$$
        \mathbb E\sum_{I\text{ grande}}\sum_{x\in I,y}
                         Q(x,y)P(x,y)\ge\delta^2/(4C).             \tag{3}
$$
En efecto, la masa esperada en las partes grandes es al menos $\delta/2$ por (2). En la columna $y$ de una parte $I$, la masa esperada $b_{Iy}=\sum_{x\in I}\mathbb E Q(x,y)$ es a lo sumo $C s_I P(I,y)/n$, usando el valor común $P(I,y)$ en dicha parte. Por tanto el primer miembro de (3) es al menos $C^{-1}\sum_{I\text{ grande},y} b_{Iy}^2/(s_I/n)$ y se concluye por Cauchy.

Damos a los pares de filas el peso $w(x,u)=1/s_I$ si están en la misma parte grande $I$, y cero en otro caso. Para $0\le F\le1$ definimos
$$
    R(F)=\mathbb E\sum_{x,y,u,v} w(x,u)Q(x,y)Q(u,v)F(x,v)F(u,y).
$$
En una parte grande, al usar $F=P$ podemos intercambiar $x,u$ en los factores de $P$. Por ello (3) y Cauchy dan
$$
  R(P)=\mathbb E\sum_{I\text{ grande}}\frac1{s_I}
     \left(\sum_{x\in I,y} Q(x,y)P(x,y)\right)^2
                  \ge \frac{\delta^4}{16C^2}=: \rho .             \tag{4}
$$
Para dos matrices de valores en $[0,1]$ también se tiene
$$
                 |R(F)-R(G)|\le 2BC\|F-G\|_1.                    \tag{5}
$$
En efecto, al cambiar el primer factor, el coeficiente de $|F(x,v)-G(x,v)|$ en una parte grande es a lo sumo
$$
        \frac{B}{ns_I}\sum_{u\in I}\mathbb E Q(u,v)\le BC/n^2 .
$$
Se procede igual para el segundo. La cota es independiente del número y de los tamaños de las clases.

## Una aproximación más fina

Sea $P'$ la media en otra partición de filas tal que
$\|A-P'\|_{\rm op}\le\epsilon n$. Entonces
$$
                  R(P')\le\frac{k}{\eta}
                     \big(\mathbb E M_A(Q)+2L^2\sqrt\epsilon\big). \tag{6}
$$
Para verlo se quita el peso por no negatividad, pagando su cota superior $k/\eta$. Se tiene
$$
 \|A-P'\|_{S_4}^2\le\|A-P'\|_{\rm op}\|A-P'\|_F\le\epsilon n^2 .
$$
Por Cauchy en la traza,
$$
     \|Q(A-P')^\top\|_F\le\|Q\|_{S_4}\|A-P'\|_{S_4}
                        \le L\sqrt\epsilon .
$$
Las normas de Frobenius de $QA^\top$ y $Q(P')^\top$ son a lo sumo $L$ usando $\|Q\|_{\rm op}\le L/n$. Así, al cambiar por separado los dos factores de la traza, el error total es a lo sumo $2L^2\sqrt\epsilon$, como se requería.

Recordemos por qué se puede obtener una aproximación así refinando una partición cualquiera de $k$ clases hasta un número acotado en función de $k,\epsilon$ solamente. Si el resto $D=A-P$ tiene norma de operador mayor que $\epsilon n$ para $0<\epsilon<1$, hay vectores reales $g,h$ con segundo momento uniforme uno tales que $\mathbb E_{x,y}D(x,y)g(x)h(y)>\epsilon$. Borrar en cada vector las entradas de módulo superior a $4/\epsilon$ cuesta a lo sumo $\epsilon/2$ en la correlación por $|D|\le1$. Reescalar a módulo uno da correlación superior a $\epsilon^3/32$ con dos multiplicadores de módulo a lo sumo uno. Se pueden tomar signos, por linealidad en cada uno. Refinar por el signo de las filas duplica a lo sumo el número de clases. El cuadrado de la norma de Frobenius de la media dividido por $n^2$ aumenta al menos $(\epsilon^3/32)^2$ por Cauchy y la ortogonalidad de las proyecciones. Esa cantidad de energía no supera uno, por lo que bastan a lo sumo $\lceil 1024\epsilon^{-6}\rceil$ refinamientos.

## Elección de las dos particiones

Empezamos con una sola parte. A partir de cada partición con cota $k$ para el número de clases, elegimos $\epsilon$ tan pequeño que $2L^2\sqrt\epsilon\, k/\eta\le\rho/4$, y tomamos el refinamiento de la sección anterior. El número de clases en cada una de las primeras $t$ particiones queda acotado independientemente de $n$ si $t$ es fijo. Tomando $t$ suficientemente grande en función de $B,C,\rho$, en dos niveles consecutivos se tiene $2BC\|P-P'\|_1\le\rho/4$, pues los cuadrados de las diferencias en norma de Frobenius normalizada suman a lo sumo uno. Entonces (4) y (5) dan $R(P')\ge3\rho/4$, pero (6) da $R(P')\le\rho/4+o(1)$ por la cota uniforme en $k$. La contradicción demuestra (1).

El argumento no requiere que las celdas estuvieran coloreadas. En un único emparejamiento de tamaño comparable con $n$, la ley uniforme tiene $n\|Q\|_{S_4}$ de orden $n^{1/4}$, por lo que (1) no excluye los propios emparejamientos de una tabla hipotética.
