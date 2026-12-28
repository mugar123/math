# Una familia de operadores antisimétricos obtenida de cualquier sucesión densa

28 de diciembre de 2026. Nota de investigación. El argumento produce una correlación de tres variables incluso si la máscara no es cuasialeatoria. No prueba la condición exacta de giro de las notas geométricas.

## Enunciado

Sean $A$ máscaras binarias de orden $n$ con al menos $p n^2$ unos y a lo sumo $Cn$ colores en tablas propias donde todo rectángulo completo es arcoíris. Se denota por $M_i$ la matriz del emparejamiento $i$ y por $m$ el número de colores, incluyendo los vacíos si se quiere. Sobre una subsucesión existen vectores reales $a_x,b_y$ de norma a lo sumo uno y operadores reales antisimétricos $K_i$ de norma de operador a lo sumo uno, todos en el mismo espacio de dimensión a lo sumo $n$, tales que

$$
 \left\|n^{-1}\sum_x a_x a_x^t\right\|_{op}+\left\|n^{-1}\sum_y b_y b_y^t\right\|_{op}=o(1),
 \qquad \frac1{mn}\sum_{i,x,y} M_i(x,y)\langle a_x,K_i b_y\rangle\ge c>0.                 \tag{1}
$$

La constante $c$ puede depender de la subsucesión. Con elecciones de $x,y,i$ independientes, el producto escalar tiende a cero en media cuadrática por cualquiera de las cotas sobre la covarianza. Además, $a_x,b_y$ son las coordenadas singulares de las filas y columnas de un mismo residuo, y $K_i$ se obtiene de $M_i$ mediante un cambio de bases común a todos los colores.

## Paso a la parte que oscila

Se usa la compacidad de los grafones bipartitos en distancia de corte. Reordenando filas y columnas separadamente y pasando a una subsucesión, podemos suponer que $A$ converge en norma de corte a $W\colon[0,1]^2\to[0,1]$. Para usar permutaciones de las filas y columnas originales basta la forma usual de compacidad con reordenamientos finitos. Sea $W_n$ el promedio de $W$ en las $n^2$ celdas iguales, identificado con su matriz. Entonces $B=A-W_n$ tiene $\|B\|_{op}=o(n)$ por la desigualdad entre normas de corte y de operador para matrices acotadas. También $|B|\le1$ entrada a entrada.

Definimos $T_i F=M_i F^t M_i$ y $T=m^{-1}\sum_i T_i$. Son operadores autoadjuntos y contracciones para la norma de Frobenius. En particular

$$
 n^{-2}\langle B,TW_n\rangle=o(1).
$$

En efecto se aproxima $W$ en $L^2$ por una función escalonada de rango fijo $k$. El error se controla por Cauchy-Schwarz, y el término aproximante por $\|B\|_{op}$ multiplicada por la norma nuclear del aproximante, que tras aplicar $T$ no excede $O(\sqrt k n)$.

Afirmamos que $\liminf n^{-2}\langle W_n,TW_n\rangle>0$. Para verlo, sea $\tau=p/8$. La masa de unos de $A$ en celdas con $W_n\ge\tau$ es al menos $pn^2/2$ para $n$ grande. En efecto $n^{-2}\langle A,W_n\rangle\to\int W^2$, pero la afirmación de masa usa el hecho más preciso de que $A$ converge débilmente contra todo indicador fijo, por aproximación por rectángulos. La masa límite sobre $\{W<2\tau\}$ no supera $2\tau$ y $W_n\to W$ en $L^1$.

Llamemos marcadas a esas celdas. Fijemos una partición de las filas en $k$ intervalos de tamaños casi iguales y sea $H_n$ el promedio de $W_n$ por clase de filas, en cada columna. Con $k$ fijo suficientemente grande se logra $\|H_n-W_n\|_1\le\epsilon n^2$ para $n$ grande, donde la norma es la suma de valores absolutos y $\epsilon$ se elige más abajo. Esto se sigue por aproximación en $L^1$ y redondeo de los extremos de los intervalos.

Para cada color y clase de filas $I$ agrupemos las marcas en un emparejamiento de tamaño $s$. Descartemos los de tamaño menor que $b |I|$, donde $b=p/(8C)$. Se descartan a lo sumo $Cb n^2$ marcas. En cada grupo conservado tomemos todos los pares ordenados de marcas con peso $1/s$. Su peso total es al menos $3pn^2/8$. Para una de las dos cruces $(x,v)$ de las marcas $(x,y),(u,v)$,

$$
 |W_n(x,v)-W_n(u,v)|\le |W_n(x,v)-H_n(x,v)|+|W_n(u,v)-H_n(u,v)|.
$$

La segunda parte suma a lo sumo $\epsilon n^2$ con estos pesos. En la primera, una posición $(x,v)$ recibe peso total a lo sumo $1/b$, ya que hay a lo sumo $|I|$ marcas de columna $v$ en la clase $I$. Lo mismo vale para la otra cruz. Por tanto, si $4\epsilon(1+1/b)/\tau<p/8$, queda al menos $pn^2/4$ de peso en parejas con ambas cruces de valor al menos $\tau/2$. Como $s\ge b n/(2k)$, estas parejas suman al menos $pb n^3/(8k)$ sin pesos. Al dividir por $m\le Cn$ se obtiene la afirmación.

Por la condición exacta se tiene $\langle A,T A\rangle=|A|/m$, con $|A|$ el número de unos. Esto es $O(n)$ porque cada color aparece a lo sumo $n$ veces. Al expandir $A=W_n+B$ se concluye que

$$
 \frac{1}{mn^2}\sum_i \operatorname{tr}[(B M_i^t)^2]\le -c_0<0.                        \tag{2}
$$

## Extracción del operador

Tomemos una descomposición singular $B=U\Sigma V^t$ con valores singulares no nulos, y pongamos

$$
 a_x=n^{-1/2}\Sigma U^t e_x,\quad b_y=n^{-1/2}\Sigma V^t e_y,\quad
 H_i=U^t M_i V,\quad K_i=(H_i-H_i^t)/2.
$$

Las normas y covarianzas de (1) se deducen de las cotas sobre $B$. El operador $K_i$ es antisimétrico y es una contracción. Escribamos $D_i=\Sigma^{1/2}H_i\Sigma^{1/2}$. La identidad de traza de (2) toma la forma $\operatorname{tr}(D_i^2)=\|\operatorname{sym}D_i\|_F^2-\|\operatorname{skew}D_i\|_F^2$. A su vez

$$
 \sum_{x,y}M_i(x,y)\langle a_x,K_i b_y\rangle
 =n^{-1}\langle \Sigma H_i\Sigma,K_i\rangle
 =n^{-1}\|\operatorname{skew}D_i\|_F^2.
$$

Promediar y aplicar (2) prueba (1).

## Límite del argumento

La energía antisimétrica domina a la simétrica en media con margen fijo en la normalización de (2). Los operadores extraídos no tienen por qué conservar las normas ni transportar cada vector $b_y$ a $a_x$. La prueba de (2) también admite $o(n^3)$ infracciones. La [familia con defecto hereditario](../obstruccion/defecto_hereditario.md) obliga por ello a usar alguna condición adicional antes de aspirar a una contradicción en el problema completo.
