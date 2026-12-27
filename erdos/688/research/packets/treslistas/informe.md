# B-132 · Emparejamientos aditivos y pérdida al redondear clases de primos

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión. En este resultado **se puede elegir el conjunto de primos**.

## 1. Dos máximos

Escribimos $[n]=\{1,\ldots,n\}$. Un emparejamiento aditivo de tamaño $s$ consiste en tres listas inyectivas $u_i,v_i,w_i\in[n]$ tales que
$$
 u_i+v_j=w_k\quad\Longleftrightarrow\quad i=j=k .
$$
Sea $M(n)$ el mayor $s$ posible. Las tres listas pueden compartir valores entre sí. Para $P$ un subconjunto cualquiera de los primos en $(n/2,n]$ y $H\subseteq[n]$, sea $I_P(H)$ el máximo de puntos de $H$ que se pueden cubrir eligiendo una clase de residuos por primo. Sea $F_P(H)$ el máximo crédito si se reparte una unidad de masa por primo entre sus clases, acreditando a cada punto el mínimo de uno y su masa recibida. Ponemos
$$
 G^*(n)=\max_{P,H}(F_P(H)-I_P(H)),\qquad Q=n/\log n
$$
con logaritmo natural.

**Teorema.** Hay constantes absolutas $c,C>0$ tales que para todo $n$ suficientemente grande
$$
 \frac{c M(n)}{(\log n)^5}\ \le\ G^*(n)\
 \le\ C Q^{9/11} M(n)^{2/11}.                                      \tag{1}
$$
La cota inferior se alcanza como desigualdad con $F_P(H)=|H|$ y con $P$ contenido en $[0{,}60n,0{,}625n]$. Así, para cada $\alpha>0$, existe una constante $b>0$ con $M(n)\le n\exp(-b(\log n)^\alpha)$ para todo $n$ grande si y solo si existe una constante, posiblemente distinta, con la misma propiedad para $G^*$. Análogamente, la propiedad de ser $O_A(n/(\log n)^A)$ para **todo** $A>0$ es equivalente para las dos funciones.

## 2. La dirección que extrae un emparejamiento

Se aplica la [reducción de B-114](../aristascoste/informe.md) con [las precisiones de su revisión](../aristascoste/alcance.md). Como $G^*(n)\le\pi(n)$, para $n$ grande se tiene $G^*(n)=\eta Q$ con $0\le\eta\le2$. Si $\eta>0$, B-114 da un emparejamiento aditivo con entradas en $[n]$, de tamaño al menos
$$
 \frac{\eta\sqrt{\kappa(\eta/4)/3}}{18\lceil16/\eta\rceil^2}Q
 \ \gg\ \eta^{11/2} Q,
 \qquad
 \kappa(t)=(t/3)^2(t/9)(t/72)^2 .
$$
En efecto, $\lceil16/\eta\rceil\le18/\eta$ en este rango. Despejando $\eta Q$ resulta la segunda desigualdad de (1). Vale también para $\eta=0$.

## 3. Pasos primos para una lista cualquiera

Sean $N=\lfloor n/2000\rfloor$ y $D=\lfloor N/2\rfloor$. Existe un emparejamiento en $[N]$ de tamaño $s\gg M(n)$. Para verlo, particionamos cada una de las listas $u,v$ de un emparejamiento máximo en $[n]$ según intervalos de $D$ valores consecutivos. Hay $O(1)$ pares de intervalos. Conservamos la caja más numerosa y restamos de cada una de las dos primeras coordenadas el comienzo de su intervalo menos uno. A $w$ se le resta la suma de esas dos traslaciones. Como $w_i=u_i+v_i$, la nueva tercera lista está en $[2,2D]$. Las igualdades diagonales y la ausencia de otras igualdades se conservan.

Usaremos la siguiente consecuencia del [corolario 1.7 de Green y Tao, *Linear equations in primes*](https://arxiv.org/abs/math/0606088). Hay $\gg n^3/(\log n)^5$ ternas enteras $(p,h_1,h_2)$ en la caja
$$
 0{,}622n\le p\le0{,}623n,\qquad
 0{,}002n\le h_1\le0{,}003n,\qquad
 0{,}009n\le h_2\le0{,}010n
$$
para las que las cinco formas $p,p-h_1,p-2h_1,p-h_2,p-2h_2$ son primas. Justificamos la aplicación. La caja es convexa y de volumen comparable a $n^3$. Todas las formas tienen coeficientes fijos y valores positivos comparables a $n$. Sus vectores no son proporcionales dos a dos y tienen rango tres en conjunto, con codimensión dos. Incluso tienen complejidad de Cauchy–Schwarz a lo sumo uno. Para la primera forma se agrupan las de coeficiente $-1$ y las de coeficiente $-2$ en los pasos. Para cada otra forma se separa su compañera que usa el mismo paso del grupo que no lo usa. Ninguno de los dos grupos genera la forma considerada. No hay obstrucciones locales porque $(1,0,0)$ evita los ceros módulo todo primo. Para primos $l>2$ las parejas son independientes módulo $l$ y el factor local vale $1+O(l^{-2})$ por inclusión y exclusión hasta orden dos. El producto de los factores es positivo. Si se usa la fórmula ponderada con la función de von Mangoldt, los casos con una potencia prima de exponente al menos dos son $O(n^{5/2}\log n)$ antes de ponderar, pues fijar un valor de una forma deja $O(n^2)$ opciones. Su peso es $o(n^3)$. Dividiendo por $(\log n)^5$ basta la cota inferior enunciada.

A cada una de las $s$ entradas $v_i$ le asociamos todas estas ternas y guardamos la clave $(A,h_1,h_2)=(p-v_i,h_1,h_2)$. Hay $O(n^3)$ claves. Para $i$ fijo no hay repeticiones de clave, de modo que existe una clave compartida por
$$
 g\gg s/(\log n)^5
$$
índices diferentes. Nos quedamos solo con estos índices. Sea $p_i=A+v_i$ y sea $\mathcal C=\{0,-h_1,-2h_1,-h_2,-2h_2\}$. Los $p_i+c$ para $c\in\mathcal C$ son primos de $[0{,}60n,0{,}625n]$. Son $5g$ números distintos por la inyectividad de la segunda lista y la separación de $\mathcal C$, al menos $0{,}002n>N$. Estos primos forman $P$.

## 4. Convertir las tres listas en ciclos aislados

Para $j=1,2$ escribimos $z_j=\lfloor jn/10\rfloor$. Colocamos cuatro posiciones por cada $(i,j)$,
$$
 X_{ij}=\{z_j+u_i,\ z_j+u_i+h_j\},\qquad
 Y_{ij}=\{z_j+A+w_i-h_j,\ z_j+A+w_i\}.
$$
Los primeros conjuntos se encuentran en $[0{,}09n,0{,}22n]$ y los segundos en $[0{,}70n,0{,}84n]$ para $n$ grande. Sus $8g$ posiciones son distintas por inyectividad en cada lista y por las separaciones de los desplazamientos. Un par con diferencia en $P$ debe ir de $X$ a $Y$. Sus tipos $j$ tienen que coincidir, pues un cambio de tipo desplaza la diferencia al menos $0{,}099n$ respecto de $A+c+w_k-u_i$.

Dentro de un mismo tipo, una igualdad con un primo de $P$ exige
$$
 A+c+w_k-u_i=A+c'+v_b,\qquad c\in\{0,-h_j,-2h_j\},\quad c'\in\mathcal C.
$$
Como $|w_k-u_i-v_b|\le 2N<0{,}002n$, se tiene $c=c'$. Ahora $u_i+v_b=w_k$ obliga a $i=b=k$. Las únicas parejas posibles para cada índice son los dos ciclos de matrices de diferencias
$$
 \begin{pmatrix}p_i-h_j&p_i\\p_i-2h_j&p_i-h_j\end{pmatrix},\qquad j=1,2 .
$$
Se añaden $g$ puntos en $[0{,}45n,0{,}55n]$. Caben por $g\le N$ y están aislados para $P$.

En cada ciclo usar dos aristas disjuntas de colores distintos exige usar el primo $p_i$. Los dos ciclos lo comparten y dan juntos a lo sumo tres aristas sin repetir extremos ni colores. Tres se alcanzan con la antidiagonal del primer ciclo y una arista diagonal del segundo. Así el emparejamiento máximo tiene $3g$ aristas. Al asignar cada posición cubierta a uno de sus primos, los primos con dos posiciones asignadas forman un emparejamiento. Recíprocamente todos los primos sobrantes se pueden emplear de uno en uno. Resulta $I_P(H)=5g+3g=8g$. Para el óptimo fraccionario damos media unidad a la clase de cada arista. Cada vértice de ciclo recibe una unidad, cada color usa a lo sumo una unidad y sobran, por índice, dos medias unidades en los colores $p_i-2h_1$ y $p_i-2h_2$. Se destinan a uno de los puntos aislados. Por tanto $F_P(H)=9g=|H|$, lo cual prueba la primera desigualdad de (1).

## 5. Alcance

La equivalencia de órdenes de ahorro se deduce tomando logaritmos en (1). Para el primero basta $\log\log n=o((\log n)^\alpha)$ cuando $\alpha>0$. Para el segundo se usa que el exponente $A$ se puede tomar arbitrariamente grande en la hipótesis.

Si $B$ es un subconjunto de $[\lfloor n/2\rfloor]$ sin progresiones de longitud tres no constantes, $u_i=v_i=b_i$ y $w_i=2b_i$ dan un emparejamiento. Así se transfiere cualquier cota inferior conocida para tales conjuntos, con pérdida a lo sumo de un factor logarítmico de quinta potencia salvo constantes. La [nota de antecedentes](../../prior_work/listas-y-primos.md) distingue los resultados que sirven de entrada de la reducción demostrada aquí.

Se eligen los primos que permanecen activos. No se puede deducir la misma cota para todos los primos altos, porque otros colores pueden modificar el óptimo entero. Tampoco se sabe si estos $H$ pueden ser listas de huecos de los restantes primos del problema original. No se prueba una cota nueva para las dos preguntas de Erdős.
