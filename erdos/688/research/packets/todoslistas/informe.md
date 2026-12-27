# B-133 · Emparejamientos aditivos con todos los primos de la mitad superior

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión. La prueba inferior que sigue parte de tres listas arbitrarias. No requiere que se obtengan de una esfera ni que se conozca una estructura de sus cifras.

## 1. Enunciado

Para $P_n$ el conjunto de **todos** los primos de $(n/2,n]$ y $H\subseteq [n]=\{1,\ldots,n\}$, sea $I_n(H)$ el máximo de puntos de $H$ cubiertos eligiendo una clase de residuos por primo. Sea $F_n(H)$ el máximo crédito al repartir una unidad de masa por primo entre sus clases, contando en cada punto el mínimo de uno y su masa recibida. Sea
$$
 G(n)=\max_{H\subseteq[n]}(F_n(H)-I_n(H)).
$$
Sea $M(N)$ el máximo tamaño $s$ de tres listas inyectivas $u_i,v_i,w_i\in[N]$ tales que
$$
 u_i+v_j=w_k\quad\Longleftrightarrow\quad i=j=k .
$$
Se permiten coincidencias de valores entre listas distintas. Todos los logaritmos son naturales.

**Teorema.** Sean $s=M(N)$, $K$ la menor potencia de dos que satisface $K\ge (N/s)(\log N)^7$, y $n=2000KN$. Para $N$ suficientemente grande
$$
 G(n)\gg \frac{s}{(\log N)^5},\qquad n\ll\frac{N^2}{s}(\log N)^7.               \tag{1}
$$
La lista que produce la cota inferior admite cobertura fraccionaria completa. En sentido opuesto, poniendo $Q=n/\log n$, para todo $n$ suficientemente grande
$$
 G(n)\ll Q^{9/11}M(n)^{2/11}.                                                  \tag{2}
$$

**Consecuencia.** Para cada $\alpha>0$ fijo, la existencia de $b>0$ con $M(N)\le N\exp(-b(\log N)^\alpha)$ para todo $N$ grande es equivalente a la misma propiedad para $G$, con una constante que puede ser distinta. También son equivalentes las propiedades de ser $O_A(N/(\log N)^A)$ para **todo** $A>0$. Estas equivalencias dejan abierta la cuestión de si $G(n)=o(n/\log n)$.

En efecto, (1) implica
$$
 \frac{G(n)}n\gg \frac{(s/N)^2}{(\log N)^{12}},\qquad \log N\le\log n\le3\log N
$$
para $N$ grande. Basta usar en $n$ la cota hipotética para $G$, que se supone uniforme a partir de un umbral. El sentido opuesto se deduce de (2). Esta última cota es inmediata de la [reducción de B-114](../aristascoste/informe.md), con [su alcance](../aristascoste/alcance.md). Para $\eta=G(n)/Q>0$ se tiene $\eta\le2$ por el teorema de los primos y la cota trivial $G(n)\le\pi(n)$. El tamaño que da la reducción es $\gg\eta^{11/2} Q$, pues $\kappa(t)$ es un múltiplo positivo de $t^5$ y $\lceil16/\eta\rceil\le18/\eta$. Para $\eta=0$ la cota es trivial.

El resto de la prueba trata (1). El problema al introducir todos los primos es que aparecen parejas que no se habían previsto. Solo reservaremos una pareja para cada diferencia adicional que **realmente se pueda formar** en ciertas ventanas. La elección de representantes con poca carga permite agrupar esas parejas con pocas etiquetas. Las demás diferencias de las ventanas seguirán sin poder formarse.

## 2. Cinco familias de primos

Tomamos un emparejamiento aditivo de tamaño $s$ en $[N]$. Usamos el [corolario 1.7 de Green y Tao, *Linear equations in primes*](https://arxiv.org/abs/math/0606088v2). Hay $\gg n^3/(\log n)^5$ ternas enteras $(p,h_1,h_2)$ en la caja
$$
 p/n\in[0{,}622,0{,}623],\qquad h_1/n\in[0{,}002,0{,}003],\qquad
 h_2/n\in[0{,}009,0{,}010]
$$
con $p+c$ primo para todo $c\in\mathcal C=\{0,-h_1,-2h_1,-h_2,-2h_2\}$. En esta aplicación los cinco vectores son fijos, de rango tres, sin dos proporcionales, y la caja tiene volumen comparable a $n^3$. El corolario admite codimensión dos. El vector $(1,0,0)$ evita los ceros de todas las formas módulo cualquier primo. Para todo primo $l>2$ cada par es linealmente independiente módulo $l$ y el factor local vale $1+O(l^{-2})$ por las dos primeras desigualdades de inclusión y exclusión. El producto de los factores es positivo. Las contribuciones de las potencias primas propias en la versión ponderada valen $O(n^{5/2}(\log n)^6)=o(n^3)$, fijando un valor de una forma y contando $O(n^2)$ posibilidades para cada valor. Así se obtiene la estimación indicada. **No se ha impuesto ninguna congruencia adicional a este recuento.**

Para cada $i$ y cada terna guardamos la clave $(A,h_1,h_2)=(p-Kv_i,h_1,h_2)$. Hay $O(n^3)$ claves y no se repite una misma clave para un mismo índice. Alguna clave sirve para un conjunto $J_0$ de
$$
 g_0\gg s/(\log n)^5\gg s/(\log N)^5
$$
índices. Fijamos esa clave. Escribimos $p_i=A+Kv_i$. Los $5g_0$ primos $p_i+c$ son distintos ya que $|c-c'|\ge0{,}002n$ para desplazamientos distintos y $KN=n/2000$. Además $0{,}6215 n\le A\le0{,}623n$. Los pasos $h_j$ no tienen que ser múltiplos de $K$.

Llamaremos $R$ al conjunto de los residuos de $A+c$ módulo $K$ para $c\in\mathcal C$. Rigen las siguientes ventanas y lista de primos
$$
 J_c^*=[A+c-KN,A+c+KN],\qquad
 T=P_n\cap\{A+c+Kd:c\in\mathcal C,\ d\in\mathbb Z,\ |d|\le N\}.
$$
Los cinco intervalos son disjuntos y están en $[0{,}60n,0{,}625n]$. Así $|R|\le5$ y $|T|\le 5(2N+1)\le15N$. Un primo que está en una ventana pero tiene residuo distinto del de su centro no pertenece a $T$.

## 3. Poda y elección de representantes

Para $J\subseteq J_0$ y $q\in T$ sean las representaciones no diagonales
$$
 \mathcal R_q(J)=\{(i,k)\in J^2:i\ne k,\ q=A+c+K(w_k-u_i)
                         \text{ para algún }c\in\mathcal C\}.
$$
El desplazamiento $c$ queda fijado por $q$. Escribimos $r_q=|\mathcal R_q(J)|$. Un primo $p_b+c$ del conjunto inicial nunca tiene una representación no diagonal, incluso si luego se retira $b$, pues ello daría $u_i+v_b=w_k$.

Para $j\in J$ ponemos
$$
 L_j=\sum_{q:r_q>0}\frac{\#\{(i,k)\in\mathcal R_q(J):j\in\{i,k\}\}}{r_q},
 \qquad B=\frac{200N\log(2N)}{g_0}.
$$
Mientras haya un $L_j>B$, borramos ese índice y recalculamos. El potencial $\sum_{q\in T}\log(1+r_q)$ empieza a lo sumo en $30N\log(2N)$ porque $g_0\le N$. Si desaparecen $d_q$ representaciones al borrar $j$, la disminución de su sumando es al menos $d_q/(1+r_q)\ge d_q/(2r_q)$ cuando $r_q>0$. El potencial decrece, por tanto, más de $B/2$ en cada paso. Queda un $J$ de tamaño $g\ge g_0/2$ con todos los $L_j\le B$.

Definimos
$$
 S=\{p_i+c:i\in J,\ c\in\mathcal C\},\qquad
 U=\{q\in T:r_q>0\},\qquad V=T\setminus(S\cup U)
$$
usando ya el conjunto final $J$. Se tiene $U\cap S=\varnothing$. Para cada $q\in U$ elegimos independientemente una representación uniforme. El grado $D_j$ del índice $j$ en el multigrafo no dirigido resultante es una suma de indicadores independientes de media total $L_j\le B$. Por tanto $\mathbb E e^{D_j}\le e^{(e-1)B}$ y $\Pr(D_j>4B)\le e^{-2B}$. Como $B\ge200\log(2N)$, existe una elección con todos los grados a lo sumo $4B$. Coloreando sucesivamente las aristas con un color libre en ambos extremos se necesitan a lo sumo $\lceil8B\rceil+1$ colores. Partimos además por valor de $c$. Obtenemos $O(B)$ grupos de representaciones con índices disjuntos dentro de cada grupo y desplazamiento fijo. Lo importante es que
$$
 B=O((N/s)(\log N)^6)=o(K).
$$
Aunque algunos índices se hayan eliminado, **todas** las representaciones elegidas usan exclusivamente índices del conjunto final.

## 4. Grupos de puntos con diferencias en las ventanas

En cada grupo se elegirá una etiqueta $b$ módulo $K$, y un entero $z\in[n/10,n/10+K]$ de ese residuo. Se describen primero las posiciones. Las etiquetas se separan en el apartado siguiente.

**Dos grupos de ciclos.** Por cada $j=1,2$ usamos un grupo. Para cada $i\in J$ ponemos en ese grupo los puntos bajos y altos
$$
 X_{ij}=\{z+Ku_i,z+Ku_i+h_j\},\qquad
 Y_{ij}=\{z+A+Kw_i-h_j,z+A+Kw_i\}.
$$
En cada mitad son distintos por la inyectividad y porque $KN<h_j$. Una diferencia entre mitades del mismo grupo tiene la forma $A+c+K(w_k-u_i)$ con $c\in\{0,-h_j,-2h_j\}$. Si es prima, está en $T$. Si $i\ne k$ pertenece a $U$. Si $i=k$ pertenece a $S$ y las cuatro diferencias para ese índice forman el ciclo de matriz
$$
 \begin{pmatrix}p_i-h_j&p_i\\p_i-2h_j&p_i-h_j\end{pmatrix}.
$$

**Grupos de representantes.** Para cada grupo del §3, con desplazamiento $c$ y una representación $(i,k)$ por cada $q$ del grupo, se añaden
$$
 x_q=z+Ku_i,\qquad y_q=z+A+c+Kw_k.
$$
Son posiciones distintas dentro del grupo por la disjunción de los índices y la inyectividad de ambas listas. La pareja tiene diferencia $q$. Toda diferencia cruzada dentro del grupo tiene la forma $A+c+K(w_{k'}-u_i)$ con $k'\ne i$, incluso cuando se toma la propia pareja. Así, si es prima, pertenece a $U$. No se producen parejas de colores de $S$ ni de $V$.

Todos los puntos de estos grupos se encuentran en $[0{,}09n,0{,}13n]$ para las posiciones bajas y $[0{,}68n,0{,}74n]$ para las altas, para $N$ grande. En cada grupo los conjuntos de residuos bajos y altos son traslaciones por $b$ de listas de a lo sumo dos residuos fijos en cada mitad. En particular las cuatro posiciones de un ciclo no tienen que usar solo dos residuos en total.

## 5. Parejas para los primos ajenos a las ventanas protegidas

Queda añadir una pareja propia de cada $q\in P_n\setminus T$ sin compartir puntos ni crear nuevas diferencias de $T$.

### 5.1. Primos próximos al extremo superior

Existe un entero $D_0\in[0{,}01n,0{,}02n]$ tal que $|n-q-D_0|>2K$ para todos los primos $q\in P_n$ con residuo en $R$. En efecto, el número de estos primos es $o(n/K)$. Para comprobarlo fijamos un producto $W$ de primos impares distintos. Como $K$ es potencia de dos, los enteros de una clase módulo $K$ recorren todos los residuos módulo $W$ en ciclos completos al avanzar por esa clase. Para $n>2W$ todo primo de $P_n$ es coprimo con $W$. De ahí la cota $5(n/K)\varphi(W)/W+O(W)$ para el número considerado. Se toma primero el límite en $N$ y luego productos con $\varphi(W)/W$ arbitrariamente pequeño por la divergencia de la suma de recíprocos de los primos. El total de enteros excluidos como $D_0$ es $o(n/K)(4K+1)=o(n)$.

Para cada $q\in P_n$ con $n-q\le D_0$, tomamos $x_q=\lceil(n-q)/2\rceil$ e $y_q=x_q+q$. Aquí $n$ es par y cada $q$ es impar y menor que $n$. Estas dos coordenadas son inyectivas por separado. Tenemos $x_q\le D_0/2+1$ e $y_q\ge n-D_0/2$. Los demás puntos bajos de todas las parejas estarán por debajo de $0{,}30n$ y los altos por encima de $0{,}65n$. Por tanto ninguna diferencia con un extremo de este grupo puede estar en $T$, ya que entre mitades sería mayor que $0{,}625n$. Más abajo se añaden puntos aislados para $T$.

### 5.2. Residuos de $R$ fuera de sus ventanas

Consideremos los $q\in P_n\setminus T$ con $n-q>D_0$ y residuo $r\in R$. Para cada $r$ separamos los primos según su residuo módulo $2K$ y su componente del complemento en la recta de los intervalos $J_c^*$ tales que $A+c\equiv r\bmod K$. Son $O(1)$ grupos en total. En cada grupo elegimos una etiqueta $b$ módulo $K$ y tomamos $x_q$ igual al entero de residuo $b$ más próximo a $(n-q)/2$, con desempate hacia el menor. Sea $y_q=x_q+q$. El error de redondeo es constante en el grupo porque dos primos difieren en un múltiplo de $2K$. Las dos coordenadas son inyectivas. Cualquier diferencia cruzada $y_p-x_q=(p+q)/2$ tiene residuo $r$ y permanece por convexidad en la misma componente, así que no está en $T$.

La elección de $D_0$ da $n-q>D_0+2K$. El error de redondeo de módulo a lo sumo $K/2$ asegura $x_q>D_0/2+1$ e $y_q<n-D_0/2$ para $K>2$. Se evitan así las coincidencias con las parejas de 5.1. También se tiene $x_q<0{,}30n$ e $y_q>0{,}65n$. Los residuos del grupo en las dos mitades son $b$ y $b+r$.

### 5.3. Asignación de etiquetas

Asignamos juntas las etiquetas del §4 y de 5.2. En cada grupo los conjuntos de residuos de los puntos bajos y altos tienen la forma $b+X$ y $b+Y$ con $|X|,|Y|\le2$, fijados antes de elegir $b$. Al incorporar un grupo prohibimos coincidencias de residuos dentro de la misma mitad con cualquier grupo anterior, y prohibimos cualquier diferencia de residuo en $R$ entre un punto alto de un grupo y uno bajo de otro, en ambos sentidos. Cada grupo anterior prohíbe $O(1)$ residuos para $b$, pues $|R|\le5$. Hay $O(1+B)=o(K)$ grupos y por tanto siempre queda alguna elección. Denotamos por $X_0,Y_0$ las uniones de sus respectivos residuos bajos y altos. Ambas tienen tamaño $o(K)$. Esta elección impide cruces de $T$ y coincidencias entre los grupos etiquetados. Las parejas de 5.1 se tratan solo por su posición.

### 5.4. Los restantes residuos

Necesitamos conjuntos $X,Y\subseteq\mathbb Z/K\mathbb Z$ tales que
$$
 X\cap X_0=Y\cap Y_0=\varnothing,\quad
 (Y-X)\cap R=(Y-X_0)\cap R=(Y_0-X)\cap R=\varnothing
$$
y para todo $h\notin R$ haya al menos $\beta K$ valores de $b\in X$ con $b+h\in Y$, donde $\beta>0$ es absoluta.

Elijamos un conjunto aleatorio $Z$ de residuos con inclusión independiente de probabilidad $1/2$. Para $h\notin R$ y cada $b$, el suceso $b\in Z$ y $b+h\notin Z+R$ tiene probabilidad $2^{-1-|R|}\ge 1/64$. Depende de a lo sumo seis monedas en $b+(\{0\}\cup(h-R))$. Para $h$ fijo, la selección voraz de conjuntos de monedas disjuntos conserva al menos $K/36$ valores de $b$, porque cada conjunto interseca a lo sumo 36 traslados, contándose a sí mismo. Para estos valores los sucesos son independientes. Por la cota de Chernoff, salvo probabilidad $\exp(-\Omega(K))$, se obtienen al menos $K/(36\cdot128)$ éxitos. La unión sobre los a lo sumo $K$ valores de $h$ da una elección válida simultáneamente. Tomamos
$$
 X=Z\setminus (X_0\cup(Y_0-R)),\qquad
 Y=(\mathbb Z/K\mathbb Z)\setminus ((Z+R)\cup Y_0\cup(X_0+R)).
$$
Para cada $h$ se pierden $o(K)$ éxitos de la cuenta anterior. Sirve, por ejemplo, $\beta=1/10000$ cuando $N$ es grande.

Para cada $q\in P_n$ restante, $n-q>D_0$ y $h=q\bmod K\notin R$. Elegimos en cualquier orden
$$
 0{,}45(n-q)\le x_q\le0{,}55(n-q),\qquad
 x_q\bmod K\in X,\quad y_q=x_q+q,\quad y_q\bmod K\in Y.
$$
Hay al menos $\beta K(0{,}001n/K-1)\gg n$ opciones en el intervalo. Evitamos todas las coincidencias con parejas anteriores, incluidas las de 5.1, y con los ciclos. A lo sumo $O(\pi(n)+g)=o(n)$ valores quedan excluidos por coincidencias, porque cada punto existente descarta a lo sumo dos valores y $g\le N=o(n)$. El intervalo elegido implica $x_q<0{,}30n$ e $y_q>0{,}65n$. Por las diferencias de residuos no aparece ninguna nueva diferencia de $T$ en estos grupos, ni entre ellos y los grupos etiquetados. Con las parejas de 5.1 basta la separación geométrica.

## 6. Recuento de los óptimos

Escribimos $m=|P_n|$, $a=|U|+|P_n\setminus T|$ y $v=|V|$, de modo que $m=5g+a+v$. Hay $8g$ puntos de ciclos y $a$ parejas propias. Añadimos $g+v$ puntos distintos en $[0{,}45n,0{,}55n]$. Son aislados para $T$ por distancia y caben porque $g+v=O(\pi(n))=o(n)$. Llamemos $H$ a la unión. Ninguna coincidencia de puntos se ha permitido. Las diferencias de $S$ son exactamente las de los dos ciclos por índice, y ninguna diferencia de $V$ puede formarse en $H$.

Una clase por primo tiene a lo sumo dos puntos. Si tiene dos, su diferencia es el primo. Dado un emparejamiento con colores distintos, es decir, parejas que no comparten posiciones ni diferencia prima, los colores de $S$ dan a lo sumo $3g$ parejas. En efecto, cada ciclo en el que se usan dos parejas tiene que usar el color $p_i$, que solo se puede usar una vez entre ambos ciclos. Se alcanzan tres usando la antidiagonal del primer ciclo y una arista diagonal del segundo. Los $a$ primos con pareja propia dan a lo sumo $a$ parejas y los demás no dan ninguna. La cota $3g+a$ se alcanza simultáneamente usando las parejas propias. Al asignar cada punto cubierto a uno de sus primos, los primos con dos puntos atribuidos forman un emparejamiento. Recíprocamente, tras elegir un emparejamiento, se puede ir usando un primo de los que quedan por cada punto aún libre. Así
$$
 I_n(H)=\min(|H|,m+3g+a)=8g+2a+v.
$$
Damos a cada arista de ciclo media unidad de la clase que une sus extremos. Cada vértice del ciclo recibe una unidad, ningún color utiliza más de una y por índice sobran dos medias unidades en los colores $p_i-2h_j$. Esas medias unidades se asignan a un punto adicional por índice. Cada primo con pareja propia la cubre y los $v$ primos sin aristas se dedican a los $v$ puntos adicionales restantes. Resulta
$$
 F_n(H)=|H|=9g+2a+v,\qquad F_n(H)-I_n(H)=g\ge g_0/2 .
$$
Se obtiene (1). El argumento no identifica estos $H$ con conjuntos de huecos producidos por las clases de los primos de la mitad inferior. Se trata de un problema auxiliar de redondeo. La [nota de antecedentes](../../prior_work/listas-y-primos.md) identifica la versión usada del resultado de Green y Tao.

## 7. Control finito

El [programa de verificación](verificar.py) usa $N=45$, $K=128$, $n=11\,520\,000$, $A=7\,167\,969$, $h_1=23\,808$, $h_2=105\,984$ y las tres listas $(1,4)$, $(1,31)$ y $(2,35)$. Se verifican sin omitir ningún primo alto los $361\,034$ primos, la disjunción de las posiciones y las diferencias de la lista $T$. Hay 10 colores de ciclos, cuatro adicionales con representación y 47 inactivos. Se comprueba cada diferencia inactiva sobre todos los puntos y se comparan las aristas de cada color de ciclo con la lista exacta prevista. El control adversario crea expresamente una diferencia inactiva. El óptimo entero es 722017 y el fraccionario 722019.

Es un ejemplo elegido para contrastar la construcción combinatoria. A este tamaño se ha elegido directamente la potencia de dos sin usar la cota asintótica para $K$, se usa una etiqueta por representante y los cinco desplazamientos coinciden en residuo. Se comprueban las etiquetas restantes por enumeración y se descarta cada coincidencia de posiciones. Aparte se comprueban 981 términos de la desigualdad racional usada en la poda. El programa no establece la cuenta de ternas primas ni los cuantificadores asintóticos.
