# Inversos de productos de dos primos

Extensión del argumento de [inversos](inversos.md) de Proyecciones. Al trabajar simultáneamente con todos los pares de primos que inciden en un punto se obtiene, en la frontera $c=1/e$, el nuevo umbral abierto
$$
 \boxed{\gamma_*=(12-19c)/6=0.83504843629\ldots .}
$$
La conclusión es que en las franjas próximas a $c$ la energía de las colisiones no se puede concentrar en $n^\gamma$ puntos para $\gamma<\gamma_*$. Es uniforme en la elección de las clases y no prueba por sí sola una mejora estricta en el corte $c$.

## 1. Estimación global

Sean $1/3<u\le v<1/2$ fijos, $S$ cualquier conjunto de primos de $[n^u,n^v]$ y $R_p$ la clase elegida para cada uno. Escribamos $P=n^v$, $K=\lceil n^{1-2u}\rceil$, $U=\lfloor n^\eta\rfloor$ con $0\le\eta<u$. Para $x\in[1,n]$ sean $S_x=\{p\in S:x\in R_p\}$ y $d(x)=|S_x|$. Para $T\ge4$ y cualquier conjunto $E$ de puntos de grado al menos $T$ pongamos
$$ A=\sum_{x\in E}\binom{d(x)}2.$$
Entonces
$$
 \boxed{ A\ll P^2+\frac{P^3}T
 \left(\frac1T+\left(\frac{UK}P\right)^{1/4}
 +\left(\frac{K}{T^4 U}\right)^{1/4}\right). }\tag{1}
$$

Fijemos $x\in E$, $D=d(x)$. Para cada $r\in S\setminus S_x$ formamos un grafo simple en $S_x$. Sus aristas son los pares no ordenados $e=\{p,q\}$ tales que $E\cap R_p\cap R_q\cap R_r$ sea no vacío. Sea $m_r$ el número de aristas. La intersección tiene un solo punto $y$ porque $pqr>n$. Como $r\notin S_x$, $y\ne x$. Para el representante $a_r$ de la clase $R_r$ se cumple
$$
 y=x+jpq,\qquad 0<|j|\le K,\qquad
 (a_r-x)(pq)^{-1}\equiv j\pmod r.\tag{2}
$$
En particular el factor común $a_r-x$ es invertible módulo $r$. Para el recuento en sentido inverso ponemos $L_e=|E\cap R_p\cap R_q|$. Se obtiene
$$
 \sum_{x\in E}\sum_{r\notin S_x} m_r(x)
 =\sum_e(L_e-1)\sum_{y\in E\cap R_p\cap R_q}(d(y)-2)
 \ge(T-2)(A^2/P^2-A).\tag{3}
$$
En la suma izquierda se entiende siempre $r\in S$. En la derecha se cuentan dos puntos distintos $x,y$ de la misma pareja y un tercer primo en $y$. Este no puede acertar en $x$ por la unicidad anterior. El par y el tercer primo recuperan $y$. Los $L_e=0$ aportan cero y el resto se acota usando $\sum_e L_e=A$, Cauchy y a lo sumo $P^2$ pares. El caso sin pares es inmediato.

## 2. Coincidencias de sumas ponderadas

Si $m_r\ge4D$, por cada primera arista hay al menos $m_r/2$ segundas aristas disjuntas, pues las que tocan un extremo de la primera son a lo sumo $2D$. Consideramos las tuplas de dos aristas disjuntas en orden con dos coeficientes $1\le a,b\le U$. Para $e=\{p,q\}$ escribimos $M_e=pq$. En virtud de (2), las sumas
$$
 \frac a{M_e}+\frac b{M_f}\pmod r
$$
multiplicadas por $a_r-x$ se representan por enteros en $[-2UK,2UK]$. Hay al menos $m_r^2 U^2/2$ tuplas. Por Cauchy hay $\gg m_r^4 U^4/(UK)$ pares ordenados de tuplas con la misma suma modular.

Al sumar en $r$ fijamos primero las dos tuplas de aristas disjuntas dentro de cada una, permitiendo cualquier intersección entre tuplas. Hay dos casos.

* Si las dos sumas racionales son iguales, el conjunto de cuatro primos debe ser el mismo. En efecto, el denominador reducido de cada suma es exactamente el producto de los cuatro primos, porque al reducir el numerador $aM_f+bM_e$ módulo un primo de $e$ queda $aM_f\ne0$ y lo mismo para $f$. Aquí se usa que los coeficientes son positivos menores que $n^u$. Fijada la primera tupla, hay a lo sumo seis pares ordenados de aristas de la segunda que cubren esos cuatro primos. Para cada uno de los seis los dos coeficientes están determinados, reduciendo el numerador módulo un primo de cada arista. No es preciso que el emparejamiento original sea el único posible. Hay pues $O(D^4 U^2)$ coincidencias racionales y a lo sumo $P$ elecciones de $r$ en cada una.
* En otro caso el numerador de la diferencia al multiplicar por los dos denominadores, con repeticiones, es un entero no nulo de módulo $\le4UP^6$. Lo divide $r$ y por ello hay $O_{u,v}(1)$ elecciones de $r$, pues $r\ge n^u$. El número de pares de tuplas antes de imponer la congruencia es $O(D^8 U^4)$.

Por tanto
$$
 \sum_{r:m_r\ge4D} m_r^4\ll UK\left(PD^4/U^2+D^8\right).
$$
Aplicando Hölder y añadiendo las aristas de grafos de tamaño menor que $4D$ se llega a
$$
 \sum_r m_r\ll PD^2
 \left(\frac1D+\left(\frac{UK}P\right)^{1/4}
 +\left(\frac{K}{D^4 U}\right)^{1/4}\right).
$$
Se suma sobre $x\in E$ usando $D\ge T$ y $\sum_E D^2\ll A$. Ahora (3) da (1) dividiendo por $A>0$. Si $A=0$ no se requiere la división.

## 3. Exponentes y frontera

Sean
$$
 a=3v-1,\qquad b=1-2u,\qquad
 w=\max\left(\frac a2,\ a+\frac{b-v+\eta}4,\ \frac a2+\frac{b-\eta}8\right).
$$
Para todo $\gamma<1-2w$ existe $\sigma>0$ tal que, uniformemente en todas las clases, familias y conjuntos $|H|\le n^\gamma$,
$$
 \sum_{x\in H}d(x)^2\ll n^{1-\sigma}.\tag{4}
$$
Basta tomar $T=n^\tau$ con $w<\tau<(1-\gamma)/2$. Los grados inferiores a $T$ cuestan $O(n^{\gamma+2\tau})$. Los demás se acotan por (1), ya que $d^2\le4\binom d2$ para $d\ge2$. Los exponentes son
$$ 2v,\quad 3v-2\tau,\quad 3v-\tau+(\eta+b-v)/4,\quad 3v-2\tau+(b-\eta)/4,$$
todos menores que uno.

En el límite $u=v=c=1/e$ la elección $\eta=(2v-b-4a)/3=(3-8c)/3$ iguala los dos últimos términos del máximo y da $w=(19c-6)/12$. Esto prueba el umbral anunciado por continuidad, tomando $c<u<v$ suficientemente próximos a $c$ para cada $\gamma<\gamma_*$. Una elección concreta es $u=0.36788$, $v=0.36790$, $\eta=0.01892$, con $w=0.082515$ y límite $\gamma<0.83497$.

Bajo cobertura salvo $o(n)$ con corte $c_n\to c$, el resto chino da $\sum_x d(x)(d(x)-1)=(s^2+o(1))n$ si $s=\sum_{p\in S}1/p$ es la masa de una franja fija o subfamilia de masa separada de cero. Como el exceso global $W=o(n)$, los grados menores que $J_n\to\infty$ con $J_n W=o(n)$ cuestan $o(n)$ en esta suma. Por (4) quedan más de $n^\gamma$ centros de grado creciente incluso después de recortar un conjunto de ese tamaño, pues la estimación admite cualquier constante fija en el cardinal de $H$. Igual que en [inversos, §4](inversos.md), la concordancia de redundancias permite exigir grados crecientes simultáneos en un número fijo de franjas de masa separada de cero hasta $\sqrt n$, con pérdida $o(n)$ en la energía.
