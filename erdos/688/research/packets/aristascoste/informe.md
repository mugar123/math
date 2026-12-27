# B-114 · El coste de limitar los pesos de las aristas

Codex-Orca B-114, 26 de diciembre de 2026. Argumento escrito del autor, pendiente de revisión independiente.

## 1. Resultado

Sean $n\ge4$, $Q=n/\log n$ con logaritmo natural, $H\subseteq[1,n]\cap\mathbb Z$ y $P$ cualquier subconjunto de los primos de $(n/2,n]$. Sea $I$ la cobertura máxima de puntos de $H$ con una clase por primo. Sea $F$ el máximo de $\sum_{x\in H}\min(1,d_x)$ para distribuciones de masa uno sobre las clases de cada primo, donde $d_x$ suma las masas de las clases que contienen a $x$.

Para todo $0<\varepsilon\le2$, si $F-I\ge\varepsilon Q$, existen $r$ triples $(x_i,p_i,y_i)\in H\times P\times H$, con las tres listas inyectivas, tales que
$$
 x_i+p_j=y_k\quad\Longleftrightarrow\quad i=j=k,
 \qquad r\ge
 \frac{\varepsilon\sqrt{\kappa(\varepsilon/4)/3}}{18\lceil16/\varepsilon\rceil^2}\,Q,
 \qquad
 \kappa(t)=\left(\frac t3\right)^2\frac t9\left(\frac t{72}\right)^2.
$$
Los extremos de las dos listas de puntos también son disjuntos entre listas. La cota es uniforme, sin restricción de tamaño sobre $H$. A continuación se prueba una versión finita relativa al óptimo de emparejamiento fraccionario.

## 2. Cobertura y emparejamiento

Escribimos $h=|H|$, $m=|P|$. Formamos un hipergrafo tripartito con los puntos de $H$ hasta $n/2$, los pasos de $P$ en una copia separada y los puntos de $H$ mayores que $n/2$. Las aristas son todos los triples $x+p=y$. En efecto, dos puntos distintos de una clase tienen diferencia exactamente $p$, y están en mitades distintas. Cada pareja de vértices determina a lo sumo una arista. Esta última propiedad se denomina linealidad.

Sean $\nu$ el tamaño máximo de un emparejamiento y $W=\nu^*$ el máximo de $\sum_e w_e$ con $w_e\ge0$ y $\sum_{e\ni v}w_e\le1$ en cada vértice. Entonces
$$
 I=\min(h,m+\nu),\qquad F=\min(h,m+W).                     \tag{1}
$$
Para la primera igualdad asignamos cada punto cubierto a un solo paso que lo cubre. Los pasos con dos puntos asignados forman un emparejamiento. Recíprocamente, tras usar un emparejamiento máximo, cada paso libre puede apuntar a cualquier punto restante.

Para la segunda igualdad, dada una distribución, en cada punto de carga positiva se conserva la fracción $\min(1,1/d_x)$ de cada aporte. Dentro de cada clase se puede partir su masa en porciones de crédito a dos puntos, a uno o a ninguno. Basta representar la masa por un intervalo y dar a cada punto un subintervalo inicial de longitud igual a su aporte conservado. Las intersecciones de dos créditos forman un emparejamiento fraccionario por las cotas de crédito por punto y de masa por paso. El crédito total es a lo sumo $m$ más ese peso doble.

En sentido inverso ponemos la masa de cada arista óptima en la clase correspondiente. Se han dado $2W$ créditos, con cargas a lo sumo uno. Quedan $m-W$ unidades de presupuesto y $h-2W$ de demanda. Se transporta el mínimo de ambas cantidades repartiendo el presupuesto disponible de cada paso entre puntos con demanda, por ejemplo agotando en cada operación una fila o una columna. Se escoge la clase del punto de destino y se ignoran los impactos adicionales. Todo sobrante puede gastarse arbitrariamente. Así se alcanza al menos el segundo mínimo de (1).

En particular, para $G=F-I$,
$$
 0\le G\le\min\{W-\nu,(h-m)_+,m,h/2\}.
$$
Si $h\le m+\nu$ la brecha es cero. Tanto $h=o(Q)$ como $m=o(Q)$ fuerzan $G=o(Q)$, sin concluir que el error relativo a $h$ sea pequeño. Una brecha $\varepsilon Q$ o mayor exige $h\ge m+\nu+\varepsilon Q$ y $m\ge\varepsilon Q$. Si $W=0$ no hay brecha.

## 3. Del peso al número de aristas

Para todo hipergrafo finito lineal de aristas de tamaño tres y todo $0<t\le1$, un emparejamiento fraccionario de masa $T$ con pesos a lo sumo $\kappa(t)$ da un emparejamiento de tamaño al menos $(1-t)T$. Adaptamos la ronda del [§3 de B-109](../huecosaltos/informe.md). Marcar vértices de grado casi uno no basta directamente, pues podría haber muchos grados intermedios. El coste del recorte se cargará a la masa actual.

Fijamos $a=t/9$, $s=1-a$. Condicionamos al estado al principio de una ronda. Sean $M$ su masa, $d_v\le1$ sus grados y $0<\eta\le1$ una cota para los pesos. Activamos cada arista independientemente con probabilidad $aw_e$ y añadimos en cada vértice otra activación independiente de probabilidad
$$
 1-\frac{s}{\prod_{e\ni v}(1-aw_e)}.
$$
El producto es al menos $1-ad_v\ge s$. Se borran los vértices con alguna activación incidente y se guardan las aristas activadas que no encuentran ninguna otra activación en sus tres vértices, incluidas las auxiliares. Cada vértice sobrevive con probabilidad $s$. Condicionada la activación de $e$, la probabilidad de otra activación en un vértice suyo es a lo sumo $a$, por independencia de las demás. El número esperado de aristas guardadas es al menos $a(1-3a)M$. Las guardadas en diferentes rondas son disjuntas.

Multiplicamos los pesos supervivientes por $s^{-2}$. Para todo conjunto $A$ de vértices la probabilidad de supervivencia conjunta satisface
$$
 s^{|A|}\le \Pr(A\text{ sobrevive})\le s^{|A|}+a\binom{|A|}{2}\eta .
$$
En el producto de las probabilidades individuales se suprimen las copias repetidas de cada factor $1-aw_e$. Cada supresión aumenta el producto a lo sumo en $aw_e$, y el número de copias sobrantes es a lo sumo $\binom{|A\cap e|}{2}$. Se usa linealidad al sumar por parejas. En particular la masa esperada antes del recorte es al menos $sM$.

Para controlar el recorte definimos, sobreviva o no $v$,
$$
 Y_v=s^{-2}\sum_{e\ni v} w_e Z_e,\qquad
 Z_e=1_{\{e\setminus\{v\}\text{ sobrevive}\}}.
$$
El grado provisional de un superviviente es $Y_v$. En el segundo momento centrado en $d_v$, cada término exterior a la diagonal usa dos pares disjuntos por linealidad, luego
$$
 \mathbb E[(Z_e-s^2)(Z_f-s^2)]\le \mathbb E Z_e Z_f-s^4\le6a\eta.
$$
Para $e=f$ usamos $\mathbb E(Z_e-s^2)^2=s^4+(1-2s^2)\mathbb E Z_e\le s^2(1-s^2)\le2a$, ya que $s\ge8/9$. Con $\sum_{e\ni v}w_e^2\le\eta d_v$ se obtiene
$$
 \mathbb E(Y_v-d_v)^2
 \le s^{-4}(2a\eta d_v+6a\eta d_v^2)\le14a\eta d_v.
$$

Si $Y_v>1$, entonces $d_v\ge s^2>1/2$ porque $Y_v\le s^{-2}d_v$. Por tanto $(Y_v-1)_+\le 2d_v|Y_v-d_v|$. Por Cauchy–Schwarz el exceso esperado es a lo sumo $8d_v\sqrt{a\eta}$. Se recorta sucesivamente en cada superviviente sólo el exceso actual sobre uno, reduciendo pesos incidentes. Los grados sólo decrecen en este paso. Como $\sum_v d_v=3M$, la masa siguiente tiene esperanza condicional al menos
$$
 (s-24\sqrt{a\eta})M.                                      \tag{2}
$$

Tomamos $J$ mínimo con $s^J\le t/3$. En la ronda $i=0,\ldots,J-1$ vale $\eta_i=\kappa(t)s^{-2i}\le a(t/72)^2$ como cota determinista, incluso tras los recortes anteriores. En (2) podemos usar $b=s-at/3>0$ como factor inferior. Iterando esperanzas y sumando victorias, el tamaño esperado es al menos
$$
 a(1-3a)T\frac{1-b^J}{1-b}
 \ge T\frac{(1-t/3)^2}{1+t/3}\ge(1-t)T.
$$
Alguna realización lo alcanza. La pérdida relativa queda controlada incluso si hay muchos vértices de grado diminuto o nulo.

## 4. Dual y extracción

Supongamos $G>0$ y tomemos $t=G/(2W)$, $\kappa=\kappa(t)$. Sea $T$ el óptimo de emparejamiento fraccionario con las restricciones adicionales $w_e\le\kappa$. Por el §3, $T-\nu\le tT\le G/2$. Como $W-\nu\ge G$, se sigue
$$
 d=(W-T)/W\ge G/(2W)=t.
$$
Por dualidad fuerte de programación lineal finita existen precios no negativos $u_v,z_e$ tales que
$$
 c_e=\sum_{v\in e}u_v,\qquad c_e+z_e\ge1,\qquad
 \sum_v u_v+\kappa\sum_e z_e=T.
$$
Ambos programas son factibles y el primal es acotado. En particular $\sum z_e\le W/\kappa$. Hay además un control local decisivo. Para cualquier óptimo truncado $q$, la diferencia de objetivos es la suma de los términos no negativos
$$
 \sum_v u_v(1-\sum_{e\ni v}q_e)+\sum_e z_e(\kappa-q_e)
       +\sum_e q_e(c_e+z_e-1)=0.
$$
Por tanto **toda** arista de precio $c_e<1$ tiene $q_e=\kappa$. En cada vértice hay a lo sumo $1/\kappa$ aristas así.

Tomamos ahora un óptimo sin truncar $w$. Se tiene $\sum_e w_ec_e\le\sum_v u_v\le T$. Por ello $\sum_e w_e(1-c_e)\ge dW$. Las aristas baratas, definidas por $c_e<1-d/2$, llevan al menos $dW/2$ de masa, pues fuera de ellas el ahorro unitario es a lo sumo $d/2$ y dentro a lo sumo uno.

Bastan dos coordenadas para discretizar. Ponemos $K=\lceil4/d\rceil$ y agrupamos las baratas según $(\lfloor Ku_x\rfloor,\lfloor Ku_p\rfloor)$, con a lo sumo $K^2$ cajas. En la de mayor masa, un emparejamiento maximal tiene tamaño $L\ge dW/(6K^2)$, pues sus $3L$ vértices cubren todas las aristas de la caja y cada uno soporta masa a lo sumo uno. Numeramos sus triples.

Toda arista $(x_i,p_j,y_k)$ del hipergrafo inducido por esos vértices cumple
$$
 u_{x_i}+u_{p_j}+u_{y_k}<c_{(x_k,p_k,y_k)}+2/K\le1.
$$
Por la saturación anterior hay a lo sumo $L/\kappa$ aristas inducidas en total, sumando sólo en la primera parte. Una arista distinta de las diagonales utiliza tres índices distintos, pues dos coordenadas determinan la tercera. Conservamos cada índice independientemente con probabilidad $\rho=\sqrt{\kappa/3}$. Por cada cruce superviviente borramos uno de sus índices si todavía está presente. Quedan en esperanza al menos
$$
 \rho L-\rho^3 L/\kappa=\tfrac23\rho L.
$$
Así, para alguna realización sin cruces,
$$
 r\ge \frac{dW}{9K^2}\sqrt{\kappa(t)/3}
 \ge\frac{G}{18\lceil4/t\rceil^2}\sqrt{\kappa(t)/3}.             \tag{3}
$$
La misma demostración de (3) sirve con $G=W-\nu$ cuando es positivo, aunque la saturación de $h$ oculte ese defecto en la cobertura.

## 5. Escala y alcance

Hasta (3) se permiten pasos enteros distintos en la mitad superior. En el §2 importa la longitud de las clases y la libertad de apuntar a cualquier punto. El redondeo sólo necesita linealidad y tamaño tres. La extracción usa también las tres partes. La ecuación aditiva identifica exactamente las aristas inducidas con las soluciones cruzadas y da la linealidad. La primalidad sólo se usa aquí para pasar a $Q$.

En efecto, salvo a lo sumo el entero $\lceil n/2\rceil$, los primos de la mitad superior dividen $\binom n{\lfloor n/2\rfloor}\le2^n$. Por tanto
$$
 W\le m\le1+\frac{n\log2}{\log(n/2)}\le2Q
$$
para $n\ge4$, usando $\log n/n\le 1/e$ y $\log(n/2)\ge(\log n)/2$. Si $G\ge\varepsilon Q$ resulta $t\ge\varepsilon/4$ y (3) implica el §1 por monotonía. En particular una cota uniforme $o(Q)$ para el tamaño de las familias sin cruces implicaría $F-I=o(Q)$ uniformemente, incluso para $H$ arbitrario. La existencia de una familia sin cruces por sí sola no certifica una brecha. Si se restringen los tres conjuntos a sus listas, las diagonales mismas dan $W=\nu=r$.

No se ha usado eliminación de triángulos. Queda abierta la exclusión de familias grandes. No se resuelven las preguntas originales de Erdős 688 ni se presupone que los huecos sean aleatorios.

## 6. Controles finitos

Desde este directorio, ejecutar `python3 verificar.py` y `python3 -O verificar.py --self-test`. El programa usa racionales exactos, comprueba los certificados primal y dual del símplex y compara (1) con optimización directa de clases y enumeración de emparejamientos. Recorre los 876 casos con $1\le n\le6$, todos los subconjuntos de puntos y de pasos enteros altos, y el ejemplo de 81 de [B-109](../huecosaltos/alcance.md). Cuando el tope $1/4$ cuesta masa, comprueba además la caja y los grados inducidos. Enumera una ronda sobre tres aristas con dos vectores de pesos, un ejemplo con cruce y cinco tolerancias racionales en las desigualdades finales.

El control normal da `CONTROL_OK` y código 0. En 81 obtiene $(I,F,\nu,W)=(13,14,3,4)$. El control negativo sustituye $W$ por $\nu$ en la fórmula de $F$ para ese mismo ejemplo y da `VIOLATION: F con nu entera 14 13` seguido de los datos, código 10. Son comprobaciones finitas. El recibo de ejecución de Gate 0 no constituye una revisión matemática. No se ejecutó Lean ni hubo revisión entre familias de B-114.
