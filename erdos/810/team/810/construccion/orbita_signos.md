# Órbita del vector de unos y estimación de la altura

28-XII-2026. Argumento de investigación para los [giros monomiales con marcas](flujos_marcas.md). Se utiliza aquí la entropía de un vector en lugar de la del producto entero. Los logaritmos son naturales.

## Resultado

Se suponen las condiciones sobre las listas $X,Y$, los giros $U_i$, los puntos fijos $F_i$, las marcas $D_i$ y su dispersión de la [nota sobre el rango](rango_binario_giros.md), excepto por la separación en $F_i$ y la existencia de una palabra común. Sea $m=\log n$. Para cada paso activo se usa el operador

$$
 (T_i v)_l=(-1)^{1_{l\in F_i}}v_{\pi_i l}.
$$

Denotemos por $B$ el logaritmo del tamaño de la órbita de $\mathbf 1$ bajo los $T_i$. Tras el recorte habitual $|D_i|\ge\delta n$ por índice, aumentando si hace falta la constante $C$ de dispersión y cambiando $\delta$, se tiene en cada banda $h\le |F_i|<2h$ de masa $p$ y $h\ge1$

$$
                         p h \le O_{C,\delta}(1+B).                   \tag{1}
$$

Si hay una pareja $x\in X,y\in Y$ que coincide salvo quizá signo global, entonces $B\le 2m+\log 2$. Más generalmente basta que el vector $\mathbf 1$ o su opuesto sea producto coordenada a coordenada de $k$ vectores $x^j\odot y^j$ con $x^j\in X,y^j\in Y$ y $k$ impar para obtener $B\le 2km+\log2$. Por tanto la altura típica en esta situación es $O_{C,\delta}(km)$, sumando (1) sobre bandas de razón dos. Para $k$ acotado se retiran los factores logarítmicos de la [cota general de altura](altura_refinada.md).

El control de $B$ se debe a que $T_i(x\odot y)=-(U_i^t y)\odot(U_i x)$. El producto de $k$ palabras sigue transformándose de este modo, puesto que $k$ es impar. Cuando es par actúa la permutación sin signos, por lo que no basta una relación par.

## Demostración de (1)

Condicionar a la banda y definir

$$
 r_i=\mathbb E_{x\in D_i} x\odot U_i x,\quad r=\mathbb E_i r_i,
 \qquad \mathbb E_i|\langle r_i,v\rangle|^2\le C_0 \|v\|_2^2/p,
$$

para $C_0=C/\delta$, por [Bessel](prueba_bidireccional.md). Se tiene $T_i r_i=-r_i$ y $\langle r_i,\mathbf1\rangle=|F_i|$. Tomemos un paso $J$ inactivo con probabilidad $1/2$, en cuyo caso $T_J=I$ y $r_J=0$, o de la ley condicionada con la otra mitad. Sea $V_0=\mathbf1$, $V_{s+1}=T_J V_s$ con $J$ independiente del pasado. Por contar a lo sumo $2h$ cambios de signo en cada paso, además de la permutación,

$$
 \|V_s-\mathbf1\|_2^2\le 8hs.
$$

En particular $\langle r,\mathbb E V_s\rangle\ge h-\sqrt{8C_0hs/p}\ge h/2$ si $s\le ph/(32C_0)$. El test $\langle r_J,V_{s+1}\rangle$ tiene media real $-\langle r,\mathbb E V_s\rangle/2$ y al sustituir la etiqueta por una fresca la media es $\langle r,\mathbb E V_{s+1}\rangle/2$. En ambas leyes el segundo momento es $O_{C,\delta}(h^2)$ para $s+1\le ph/(32C_0)$ por la cota anterior, Bessel y la identidad $T_i r_i=-r_i$ en la ley real. Cauchy–Schwarz con la distancia entre raíces cuadradas de densidades da $I(J;V_{s+1})\ge c_{C,\delta}>0$ en ese intervalo, como en la [primera prueba de altura](altura_marcas.md).

Como $T_J$ es invertible para cada $J$, se cumple exactamente

$$
                     I(J;V_{s+1})=H(V_{s+1})-H(V_s).
$$

Al sumar sobre $s=0,\ldots,\lfloor ph/(32C_0)\rfloor-1$, la entropía del estado final es a lo sumo $B$. Queda (1) también si el intervalo es vacío.

## Una prueba que sobrevive a condicionar los índices

Supongamos ahora que $F_i$ separa $X$ y que $|F_i|\le K m$ con $K$ fijo. En la ley de los índices activos, sea $Z$ cualquier variable finita, incluso obtenida del índice por un canal aleatorio. Dado $Z$, se toman $i,j$ independientes de la ley condicional. Si $H(Z)=o(m)$, entonces

$$
              \mathbb E\left[\,|F_j|-\sum_{l\in F_j}r_i(l)\,\right]
                    \ge c_{C,\delta,K} m.                            \tag{2}
$$

En efecto la ley de una pareja de palabras $(x,U_i x)$, muestreada primero por $i$ y luego por $x$ uniforme sobre $D_i$, está dominada por $C_0$ veces el producto uniforme. Dado $Z=z$, esta cota se multiplica a lo sumo por $1/\Pr[Z=z]$. Con probabilidad $1-o(1)$ se tiene $\Pr[Z=z]\ge e^{-m/4}$ por Markov aplicado a $-\log\Pr[Z]$. Para un $j$ fijado, las proyecciones de ambas listas a $F_j$ son inyectivas porque $U_j$ conserva esas coordenadas y da una biyección entre las listas. El producto uniforme asigna probabilidad a lo sumo

$$
               n^{-1}\sum_{a\le \varepsilon m}{|F_j|\choose a}
                        \le e^{-m/2}
$$

a una distancia de Hamming a lo sumo $\varepsilon m$ entre las proyecciones, tomando $\varepsilon=\varepsilon(K)>0$ suficientemente pequeño. Promediar en $z,j$ da probabilidad $o(1)$ de esa distancia en la ley estudiada. La expresión dentro de la esperanza en (2) es dos veces la media de la distancia de Hamming para $x\in D_i$, como se quería.

El mismo argumento muestra $\mathbb E|F_j\setminus F_i|\ge c m$, pues las discrepancias en las coordenadas fijas de $i$ no son posibles. Con $Z=F_i\cap S$ para un conjunto determinista $S$, esto fuerza al menos $cm$ puntos fijos en media fuera de $S$ cuando la restricción a $S$ tiene entropía $o(m)$.

Para un bloque de dos pasos $T_i T_j$ con los índices de (2), al actuar sobre $\mathbf1$ quedan idénticos todos los signos en las coordenadas fijas de ambos. La firma de $i$ da en ese estado

$$
 \langle r_i,T_i T_j\mathbf1\rangle=-|F_i|+2\sum_{l\in F_j}r_i(l).
$$

Por (2) su esperanza es inferior a $\mathbb E|F_i|$ en al menos $2cm$. Una firma fresca tiene esperanza a distancia $O(\sqrt{m})$ de $\mathbb E|F_i|$ por Bessel. Este contraste inicial todavía no basta para una cadena de bloques. Al introducir una cola $W$ se necesita controlar los términos $\langle r_i,T_j(W\mathbf1-\mathbf1)\rangle$ bajo el acoplamiento. La estimación de Bessel para $r_i$ se aplica contra vectores independientes. Condicionar a $Z$ puede costar un factor mayor que cualquier potencia de $m$ aun si $H(Z)=o(m)$.
