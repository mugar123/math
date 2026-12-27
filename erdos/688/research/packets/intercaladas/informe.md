# B-105 · Dos retornos por parejas disjuntas

Codex-intercaladas, 26 de diciembre de 2026. Argumento del autor para revisión.

**Resultado.** Bajo $W\le n^{0.9475}$, la posición opuesta de dos retornos por cuatro primos distintos reproduce en promedio la distribución del intervalo accesible, incluso para una partición de las posiciones en $n^{0.006}$ colores elegida tras ver las clases. El error se mide **antes** de promediar el primer salto y la segunda pareja. Tres vértices tienen grado al menos $n^{0.048}$ casi siempre, pero la probabilidad de que **los cuatro** tengan ese grado es $O(n^{-0.05458+o(1)})$. Construyo asignaciones abstractas con $W=O(n^{0.9465})$, los mismos recuentos globales de pares y marginales, unicidad triple y buen reparto local, en las que los cuatro vértices son altos con probabilidad separada de cero. No obtengo una mejora de exponente para W.

En B-99 las parejas comparten un primo y el cuarto vértice conserva esa fila. Aquí no hay fila común. La criba para productos de dos primos perdería demasiado si se usara la multiplicidad máxima de un desplazamiento reducido. El paso que ahorra potencia es un sexto momento multiplicativo de los **multiplicadores del primer salto**, tras recuperar la raíz a partir de las dos parejas.

## 1. Experimento y estimación

Pongo $P=n^{0.369}$, $K=\lfloor n/P^2\rfloor$, $T=n^{0.048}$, $S$ el conjunto de primos de $(P,2P]$. En $[1,n]$ sean $S_x$ las etiquetas acertadas, $D(x)=|S_x|$, $G=(D-1)_+$, $W=\sum G$. Para una pareja no ordenada $e$ escribo $m_e$ para el producto y $X_e$ para sus aciertos comunes. Cada etiqueta tiene una sola clase global. Por coprimalidad
$$
 |X_e|=n/m_e+O(1)\asymp K,\qquad A=\sum_e|X_e|=\sum_x\binom{D(x)}2\asymp n/\log^2 n .
$$
Solo se usa $|S|\asymp P/\log n$. Para recordar la cota elemental, $\theta(2j)-\theta(j)\le 2j\log 2$ por el binomial central, con $\theta$ la suma de logaritmos de primos. Iterar con techos da $\theta(t)\le 2t\log 2+O(\log^2(2t))$. En $\binom{2j}j\ge 4^j/(2j+1)$ cada potencia prima aporta a lo sumo una vez el logaritmo del primo por la fórmula de partes enteras del factorial. Las potencias de orden superior cuestan $O(\sqrt j\log j)$ agrupando por primo, y los primos en $(2j/3,j]$ no aportan a primer orden. Queda $\theta(2j)-\theta(j)\ge (2j/3)\log 2-O(\sqrt j\log j+\log^2 j)$. Sirve $j=\lfloor P\rfloor$.

* Sortear $(e,x)$ uniforme entre las A incidencias y luego $y$ uniforme en $X_e\setminus\{x\}$. Para $D(x)<4$ se descarta la muestra sin renormalizar.
* Elegir $b$ uniforme entre las parejas de $S_x\setminus e$, independientemente de y dado $(e,x)$. Tomar $z$ uniforme en $X_b\setminus\{x\}$, poner $h=y-x$, $v=z+h$, $J_h=[1,n]\cap[1+h,n+h]$.

Los retornos pierden exactamente las etiquetas de la raíz que no pertenecen a su pareja, pues $P^3>n$. Si v está en el intervalo pierde las cuatro de $e\cup b$, pues sus diferencias con y y z son múltiplos no nulos de los productos respectivos de salto, de módulo menor que $P^3$. La suma orientada de los cuatro saltos es cero.

Para f con valores en cualquier espacio euclídeo finito, extendida por cero, sea $F^2=n^{-1}\sum\|f(i)\|^2$. Pruebo, sin hipótesis sobre W,
$$
 \mathbb E_{e,x,y,b}1_{D(x)\ge T}
 \left\|\mathbb E_z f(v)-\frac1n\sum_{i\in J_h} f(i)\right\|
 \le n^{-13/3000+o(1)} F . \tag{1}
$$
La función es común a todas las ramas, puede depender de la asignación y el error es uniforme en ella. Incluso se puede restringir z a cualquier intervalo elegido por rama **sin renormalizar**, recortando también $J_h$ por ese intervalo trasladado.

## 2. Multiplicidad del primer salto

Fijar b, $m=m_b$. Para cada $x\in X_b$ de grado al menos T y cada pareja e disjunta acertada en x, dar al entero $j=m_e$ peso
$$
 a_j=1/\binom{D(x)-2}{2}.
$$
Para b fijo, j determina e y hay a lo sumo una x por unicidad triple. Los j son unidades módulo m, $\sum a_j\ll K$, $\max a_j\ll T^{-2}$ y en cada residuo hay a lo sumo cuatro j porque $j\le4P^2<4m$. Al reunirlos en una función a en las unidades se tiene $\sum a^2\ll K/T^2$.

Sea $R(c)=\sum_j a_j\#\{1\le t\le K:tj\equiv c\pmod m\}$. Para n grande $K<P$. La masa de saltos h de residuo c, sumando los pesos anteriores por cada y posible, está dominada por $R(c)+R(-c)$. Si U es el indicador de $[1,K]$ en las unidades, $R=a*U$ con convolución multiplicativa sin normalizar. Se cumple
$$
 (\sum R^2)^3\le (\sum a^2)^2(\sum a)^2\sum (U*U*U)^2. \tag{2}
$$
En efecto, en la media sobre caracteres el cuadrado de la norma es la media de $|\widehat a|^2|\widehat U|^2$, con transformada por suma. Hölder con exponentes $3/2,3$ y $|\widehat a|\le\sum a$ da (2) por Parseval. Estas identidades se obtienen diagonalizando simultáneamente las traslaciones unitarias que conmutan. Cada autovector común está determinado por su valor en la identidad y los autovalores multiplicativos de módulo uno, así que los caracteres normalizados forman base ortonormal.

Cada producto de tres enteros de $[1,K]$ admite $n^{o(1)}$ representaciones. Para cada $\epsilon>0$, los factores $\binom{d+2}2$ de la cuenta para potencias primas $p^d$ son $\le 3^d\le p^{\epsilon d}$ salvo finitos primos, y en cada excepción basta una constante adicional porque el factor es polinómico en d. Por residuo hay a lo sumo $1+K^3/m$ enteros posibles, y la masa total es $K^3$. Resulta
$$
 \sum_c R(c)^2\ll n^{o(1)} K^{7/3}T^{-4/3}(1+K^3/P^2)^{1/3}. \tag{3}
$$
Esto admite pesos adversos acotados en valor absoluto por los originales incluso tras observar y, por dominación previa a la convolución.

## 3. Criba del segundo salto y combinación

Defino $M_m(c)=\max_I\|m\sum_{i\in I,\ i\equiv c\ (m)} f(i)-\sum_{i\in I} f(i)\|$ sobre intervalos de $[1,n]$. Con $d=1+\lceil\log_2 n\rceil$,
$$
 \sum_b\sum_{c\bmod m_b} M_{m_b}(c)^2
 \le 8d^2P^2\big(16P^4+13n+2P(4P^2+13n)\big)n F^2 . \tag{4}
$$
Para I fijo la suma de cuadrados sobre c dividida por m es la suma de $\|\sum_{i\in I}f(i)e^{2\pi \mathrm{i} i' i/m}\|^2$ sobre $1\le i'<m$, por ortogonalidad (la unidad imaginaria se entiende en el exponente). Las fracciones reducidas de denominador compuesto aparecen una vez con separación circular $1/(16P^4)$ como mínimo. Las de denominador primo aparecen a lo sumo $2P$ veces y tienen separación al menos $1/(4P^2)$ entre las distintas. Para separación $1/H$, integrar en arcos disjuntos de longitud $1/H$ acota la suma de valores de $\|B\|^2$ por $H\int\|B\|^2+2\int\|B\|\|B'\|$ para el polinomio trigonométrico B. Cauchy y ortogonalidad dan $(H+13n)\sum_I\|f\|^2$. Multiplicar por $m\le4P^2$. Completando con ceros hasta una potencia de dos, cada intervalo se descompone en a lo sumo dos bloques diádicos por nivel. Cauchy cuesta $2d$ y cada posición se usa una vez por nivel en la suma de todos los bloques. Así se obtiene (4).

Sea $l=|X_b|-1$. El conjunto trasladado describe exactamente la clase de y módulo m en $J_h$ salvo y. Partiendo el intervalo a ambos lados de y se obtiene
$$
 \left\|\mathbb E_z f(v)-n^{-1}\sum_{J_h} f\right\|
 \le \frac{2M_m(y\bmod m)+\|f(y)\|}{ml}+\frac{2F}{l},
$$
pues $|l-n/m|\le2$. Vale también con el recorte anunciado. Se puede absorber $\|f(y)\|$ en $M_m(y\bmod m)/(m-1)$ por el intervalo unitario. Para b fijo, y tiene clase $c+x_b$ donde $c=h\bmod m$ y $x_b$ es la única clase de $X_b$. El coste de elegir y es $\ll1/K$. Por Cauchy, el lado izquierdo de (1) es a lo sumo
$$
 O(F/K)+O\left(\frac{
 (\sum_{b,c}R_b(c)^2)^{1/2}(\sum_{b,c}M_{m_b}(c)^2/n^2)^{1/2}}{AK}\right).
$$
El primer cuadrado bajo raíz tiene exponente a lo sumo $0.738+(7\cdot0.262-4\cdot0.048+0.048)/3$ por (3), donde el último $0.048$ procede de $K^3/P^2$. El segundo tiene exponente $6\cdot0.369-1=1.214$ aparte de $F^2$. La semisuma menos $1.262$ da $-13/3000$. Los logaritmos y divisores se incorporan a $n^{o(1)}$.

## 4. Dos particiones y consecuencias

Supongamos $W\le n^{0.9475}$. El coste de $D(x)<T$ es $\le TW/(2A)=n^{-0.0045+o(1)}$ como cota superior. La misma estimación vale para y por reversibilidad en $X_e$. Para z vale por simetría de las parejas dada x, incluso limitando las raíces a $D(x)\ge T$. La probabilidad de $v\in[1,n]$ es $2/3+o(1)$ por (1) con $f=1$ y la distancia media $m_e(|X_e|+1)/3$ entre índices distintos de $X_e$ en coordenadas originales. Esta última fórmula sale sumando $2j(|X_e|-j)$ para $1\le j<|X_e|$ y dividiendo por $|X_e|(|X_e|-1)$ antes de multiplicar por $m_e$.

Para $H=\{D\ge T\}$, $|H|/n\le W/(n(T-1))\ll n^{-0.1005}$. Aplicando (1) a $1_H$ se obtiene
$$
 \Pr(x,y,z,v\in H)\le |H|/n+n^{-13/3000+o(1)}\sqrt{|H|/n}
 \ll n^{-0.05458+o(1)} .
$$
Incluso sin exigir y,z altos rige esta cota si x es alto. Se mantiene este recorte al estimar la persistencia.

Más concretamente, tomar dos particiones arbitrarias de S, por ejemplo por índices alternos y por tramos de los residuos elegidos. Para la primera se puede seleccionar cualquier suceso de $(e,x,y,b)$, incluida una condición sobre las franjas de e y el patrón completo en y. Para la segunda, colorear cada posición según los recuentos en sus franjas, agrupados de cualquier modo en $L\le n^{0.006}$ colores. Con f igual al vector unitario del color, (1) y $\|u\|_1\le\sqrt L\|u\|_2$ acotan el error medio en norma uno entre el histograma de llegada y las masas de colores en $J_h$ divididas por n por
$$
 n^{-1/750+o(1)} .
$$
Aquí se exige raíz alta, y quitar el recorte cuesta a lo sumo dos veces la probabilidad de raíz baja. Se permite escoger qué colores contar después de observar toda la primera rama y b. En vez de multiplicar por una indicadora de suceso se puede cambiar la ley de b tras ver y, con densidad relativa acotada por B, pagando un factor B sobre el error recortado. Por ejemplo se puede elegir uniformemente entre una de $n^{0.003}$ partes de tamaños comparables de las parejas admisibles, decidida en función de y, usando un solo test escalar de norma cuadrática media acotada. Esto no cubre elegir una pareja individual arbitraria. El coste para reportar una probabilidad condicionada a un suceso incluye dividir por su masa.

También se puede usar como vector el número de aciertos en cada franja, sin limitar su número, pues $F^2\le n^{-1}\sum D^2\ll1/\log n$ por los recuentos de pares y simples. Para $f=G$ la masa media de exceso en v sobre raíces altas es $O(W/n+n^{-13/3000+o(1)})$. El vértice opuesto no tiene un primo forzado que aporte una unidad a D.

### Persistencia simultánea en franjas intercaladas

Para hacer explícito un test común a los dos modelos, tomar dos particiones, cada una en $r\le n^{0.01}$ franjas, con pesos relativos $\lambda_j=(\sum_{p\in S_j}1/p)/(\sum_{p\in S}1/p)\ge1/(3r)$. Sirven por ejemplo el índice del primo módulo r y el cociente entero del índice por r módulo r, con $r=\lfloor n^{0.01}\rfloor$, por $r^2=o(|S|)$ y la razón dos entre pesos. Llamar equilibrada una posición si en ambas particiones todos los grados de franja cumplen $|D_j-\lambda_j D|\le n^{-0.01}\lambda_j D$.

En cualquiera de los dos sistemas se tiene, para una partición,
$$
 \sum_{D\ge2}\sum_j(D_j-\lambda_j D)^2\le 4W+O(P^2).
$$
En efecto, asignar al primo p el vector $u_p$ igual al unitario de su franja menos el vector de pesos. Su norma al cuadrado es a lo sumo dos. La diagonal cuesta a lo sumo $2\sum_{D\ge2}D\le4W$. Los productos cruzados usan todas las parejas. Reemplazar sus cuentas por $n/(pq)$ cuesta $O(P^2)$, y la suma principal es no positiva por $\sum u_p/p=0$ y retirada de la diagonal. Así la probabilidad de desequilibrio en x es $O(n^{0.04}(W+P^2)/A)=O(n^{-0.0125+o(1)})$ entre ambas particiones. La misma cota sirve para y,z por simetría. Es uniforme en la elección de las dos particiones, sin afirmar un único conjunto bueno para todas.

Por tanto casi siempre x,y,z son altos y equilibrados en ambas. Para clases reales la probabilidad de que v también lo sea es a lo sumo la cota anterior para cuatro altos. En el modelo del §5 los cuatro pueden ser altos y equilibrados con probabilidad separada de cero. El paso de tres a cuatro usa (1) en el sistema real, y no se deduce de la estimación cuadrática de esta subsección.

## 5. Separación con los mismos recuentos de pares

Construyo para todo n suficientemente grande un sistema de subconjuntos de $[1,n]$ etiquetados por S. Fijo como objetivos $B_{pq}$ y $A_p$ los recuentos de pares y simples de **cualquier** asignación real inicial. Obtendré esos enteros exactamente, sin repetir ninguna terna de etiquetas. Para todo intervalo I y toda progresión de residuo r módulo $d\le n^{0.262}$ en I de cardinal $L\ge P^2\log^4 n$, los recuentos serán simultáneamente $(1+o(1))L/(pq)$ y $(1+o(1))L/p$. Esto incluye intervalos de longitud $n^{0.75}$. No afirmo el error aditivo uno de las progresiones auténticas.

### Bloques de etiquetas

Sean $k=\lfloor n^{0.0535}\rfloor$, $N=|S|$, Q primo entre $N/k$ y $2N/k$ (tomar el extremo inferior abierto) y $B=\lfloor (n/P^2)(1-n^{-0.06})\rfloor$. Existe tal Q por la estimación elemental del §1. Tenemos $k<Q$, $B<Q$ por $0.262<0.3155$. Distribuir las etiquetas equilibradamente en k grupos y asignar a cada una una ordenada distinta dentro de su grupo en $\mathbb F_Q$. Se pueden escoger las ordenadas de modo que cada polinomio
$$
 aX^2+bX+c,\qquad 0\le a<B,\quad b,c\in\mathbb F_Q,
$$
acierte una ordenada asignada en al menos $k/4$ grupos al evaluarlo en sus k abscisas distintas. En efecto, elegir inyecciones uniformes independientes por grupo da media $N/Q\ge k/2$ e indicadores independientes para cada polinomio. A continuación conservar cada acierto p independientemente con probabilidad $P/p$. Con probabilidad tendente a uno cada bloque conserva al menos $k/16$ etiquetas. Dos etiquetas de grupos diferentes compartían exactamente B polinomios por interpolación de b,c a a fijo. Tras el recorte su cuenta tiene media $BP^2/(pq)$ y, simultáneamente, difiere de esta en menos de $(n/P^2)n^{-0.06}/10$. Así queda por debajo de $B_{pq}$ con déficit $O(K n^{-0.06})$. Tres etiquetas no comparten dos polinomios distintos por interpolación.

Para precisar las probabilidades, una suma de indicadores independientes de media total $\mu$ tiene función generadora exponencial acotada por $\exp(\mu(e^t-1))$ para todo t real, multiplicando factores y usando $1+u\le e^u$. Para desviación $s\le\mu$ se obtiene $2\exp(-s^2/(4\mu))$ en ambas colas con $t=\pm s/(2\mu)$ y $e^t\le1+t+t^2$ en ese rango. Los exponentes anteriores dominan $\log n$ pues $K n^{-0.12}\gg n^{0.142}$. Basta unión sobre un número polinómico de sucesos.

Añadir bloques de dos etiquetas hasta completar cada $B_{pq}$. Los pares internos requieren $O(K N^2/k)$ bloques y los restantes $O(KN^2n^{-0.06})$. El total de incidencias ya asignadas de p es a lo sumo $\sum_{q\ne p}B_{pq}\ll n/(p\log n)<A_p$, de modo que se completa con bloques simples y vacíos, ya que $\sum A_p=o(n)$. Los $M=BQ^2\asymp n^{0.893}/\log^2 n$ bloques polinómicos cuestan a lo sumo $Mk$ de exceso. En conjunto
$$
 W\ll Mk+KN^2/k+KN^2n^{-0.06}\ll n^{0.9465}/\log^2 n.
$$
Los bloques polinómicos contienen todos salvo $o(A)$ de los pares con posición. Todos sus grados superan T para n grande.

### Posiciones aritméticamente concentradas

Tomar un primo $R\in(n^{0.30},2n^{0.30}]$, $J=\lceil 2MR/n\rceil$, y $U=\{i\le n:i\ge1,\ 0\le i\bmod R<J\}$. Así $J\to\infty$, $J=o(R)$ y $|U|\sim2M$. Inyectar uniformemente los M bloques polinómicos en U y permutar uniformemente los restantes bloques en las posiciones libres.

Para una progresión de la afirmación con L términos, el paso d es invertible módulo R. En cada R términos se entra J veces en U y el resto cuesta a lo sumo J. La fracción de U muestreada es por tanto $(L/n)(1+O(R/L+R/n))$, uniformemente. El número de posiciones de bloques polinómicos en la progresión es a lo sumo $o(L)$ incluso determinísticamente. Condicionada la inyección, la fracción muestreada de los sitios libres es también $(1+o(1))L/n$.

Para un par o una etiqueta, en la primera etapa la cuenta es hipergeométrica y en la segunda lo es condicionalmente. Para una muestra sin reemplazo la misma cota exponencial del apartado anterior vale porque la media de productos de h valores distintos de una lista de valores positivos (aquí $1,e^t$ con repeticiones por índice) no supera la potencia h de la media. En efecto, promediar dos entradas manteniendo su suma aumenta débilmente la suma de productos, al aumentar su producto y mantener los demás términos agrupados. Repetir con máximo y mínimo converge a la lista constante por el descenso de la varianza. Si $\mu_0$ es la meta global multiplicada por $L/n$, cada media de etapa es $\le2\mu_0$ y el error de cada etapa supera $\mu_0/\log n$ con probabilidad $\le 2\exp(-\mu_0/(8\log^2 n))$ usando $t=\pm1/(4\log n)$ en la misma prueba. Como $\mu_0\gg\log^4 n$ se puede unir sobre todas las consultas. Esto prueba el reparto local con probabilidad tendente a uno.

### Persistencia en el modelo

Ejecutar el sorteo del §1 con las intersecciones abstractas. Se puede sortear primero en los bloques, sin conocer su posición. Con probabilidad $1-o(1)$ los tres bloques de x,y,z son polinómicos por la simetría de las ramas y la cuenta de pares añadidos. Son distintos, pues un segundo bloque que contuviera las cuatro etiquetas repetiría una terna. Sus posiciones son una muestra ordenada sin reemplazo de U. Con probabilidad separada de cero las tres están en $[0.4n,0.6n]$ y sus residuos en $[0.4J,0.6J]$, contando ciclos completos. Entonces $v=y+z-x\in U$. Si coincide con una posición usada ya es alto, y en otro caso está ocupado por un bloque polinómico con probabilidad $(M-3)/(|U|-3)\sim1/2$. Para exigir además equilibrio en las dos particiones por índices del §4, descartar primero las ramas con x,y,z desequilibrados, de probabilidad $o(1)$. Entre los M bloques polinómicos solo $o(M)$ están desequilibrados, pues cada uno aporta $\gg k^2$ pares y $Mk^2\asymp A$. Si v ocupa una posición nueva, su bloque condicionado a ser polinómico es uniforme entre los restantes. Así la probabilidad media de cuatro vértices altos y equilibrados queda separada de cero. Como el fallo del reparto local tiene probabilidad $o(1)$ existe una realización con ambas propiedades. Contradice la conclusión de (1) para $1_H$ en el modelo abstracto.

La separación compara el mismo experimento definido por intersecciones de etiquetas. El modelo no conserva las diferencias prescritas por los productos de primos. Tampoco simula todas las discrepancias locales de tamaño uno. La estimación para clases reales utiliza simultáneamente la forma de los dos saltos y la clase de llegada fijada para cada b. No he encontrado una razón que obligue a que el cuarto vértice sea alto en las asignaciones reales.

## 6. Comprobación y alcance

En este directorio, con Python 3, `python3 -B verificar.py` dio `CONTROL_OK 21 3256 2004` y código 0. Se prueban las longitudes 801, 905 y 999 con 11, 13, 17 y 19 centrados en la mitad entera y el último desplazado de 0 a 4 (escala de prueba P igual a 10). También 4321 y 5678 con los seis primos entre 22 y 44, los dos últimos desplazados de 0 a 2 (P igual a 22). Se comprueban las pérdidas, la reducción de los saltos, la desigualdad de intervalos con f igual al exceso, (2), el recuento de productos y (4). Se añaden doce pruebas ponderadas de (2), la desigualdad de equilibrio para dos y tres franjas con ambos índices, los exponentes racionales y una construcción pequeña sin recorte aleatorio en cuatro grupos sobre el cuerpo de cinco elementos. Esta última completa exactamente las cuentas de clases cero para veinte primos y registra 60 cuartos vértices altos en 300 recorridos entre bloques polinómicos, con densidad alta $25/65536$. Es un control de la interpolación y del mecanismo aditivo, no un ensayo del régimen asintótico de concentración.

El control negativo `python3 -B -O verificar.py --self-test` devolvió código 10 con `VIOLATION: persistencia falsa 400 77 543 220 (17, 19) (11, 13)`. El recibo de ejecución local de `packet_gate.py run` pasó con límites de diez segundos y 2 GB. Sin auditoría global, Lean, lean_gate ni revisión entre familias. Las dos preguntas originales siguen abiertas.
