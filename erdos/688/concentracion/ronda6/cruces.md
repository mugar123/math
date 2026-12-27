# Cruce de listas de primos en ventanas de clases semiprimas

Usamos la desigualdad de determinante de [pendientes, §2](../ronda5/pendientes.md), junto con Bézout y la criba mayor elemental. El nuevo paso consiste en contar pares **en la misma columna** y comparar las componentes por las traslaciones $Y\mapsto Y+\ell X$. Así se evitan las pérdidas $n^\epsilon$ de las cotas generales para puntos enteros en curvas. Los resultados valen en particular con grado que tiende a infinito más despacio que cualquier potencia de $n$.

## 1. Enunciado del cruce

Sean $1/3<u<v<1/2$ fijos, $S$ cualquier familia de primos de $[n^u,n^v]$ y $R_p$ una clase elegida para cada primo. Para todo par no ordenado $e=\{p,q\}\subset S$ sean $M_e=pq$ y $X_e=[1,n]\cap R_p\cap R_q$. Un primo de $S\setminus e$ acierta a lo sumo en un punto de $X_e$, porque $3u>1$.

Sean $K$ entero con $n^b\le K\le n^{u-\epsilon}$ para $b,\epsilon>0$ fijos, $D\to\infty$ con $D\le n$, y $C$ fijo. Para cada $e$ tomemos una familia arbitraria de ventanas disjuntas en $X_e$, cada una formada por a lo sumo $2K$ puntos consecutivos de esa progresión. En cada punto $y$ de cada ventana marcamos a lo sumo $D$ primos de $S\setminus e$ que aciertan en $y$. Escribimos $B_V$ para la lista de primos marcados en la ventana $V$.

Para **toda lista** $B\subseteq S$ de tamaño a lo sumo $CKD$, incluso elegida después de construir las ventanas y sus marcas, tenemos, si además $D\le K^5$,
$$
 \boxed{\#\{V: |B\cap B_V|>K D^{9/10}\}\ll K D^{3/5}.}\tag{1}
$$
Sin exigir $D\le K^5$ se tiene para todo $\delta>0$ fijo
$$
 \boxed{\#\{V: |B\cap B_V|>\delta KD\}\ll_\delta K.}\tag{2}
$$
Los términos implícitos admiten dependencia en los parámetros fijos, nunca en $D$. Una lista de una ventana es un ejemplo de $B$ con $C=2$. El enunciado no exige cobertura ni concordancia.

## 2. Determinante y columnas

Demostramos ambas afirmaciones a la vez. Para (1) sea $A=D^{1/10}$ y $L=KD/A$. Para (2) sea $A=1$ y $L=\delta KD$. Fijamos una ventana excepcional por cada módulo $M_e$ que tenga alguna. Su número se denota por $F$. Por la unicidad de la incidencia con cada primo ajeno a $e$, un mismo módulo tiene a lo sumo $CKD/L\ll A$ ventanas excepcionales. Basta pues obtener
$$ F\ll K A^5.$$
Supongamos por el contrario que en una subsucesión $F/(K A^5)\to\infty$. En cada ventana tomamos exactamente $\lceil L\rceil$ marcas pertenecientes a $B$, con a lo sumo $D$ por posición. Si $z_e$ es el primer punto de la ventana, las marcas proceden de puntos $z_e+t M_e$ con $0\le t<2K$.

Construimos en cada módulo la columna de $K$ puntos
$$
 (X,Y)=(M_e,z_e+jM_e),\quad 0\le j<K.
$$
Para cada punto de esa columna usamos las mismas marcas. Si la marca es el primo $r$ y $a_r$ es su residuo, se verifica $Y-a_r\equiv(j-t)X\pmod r$. Hay a lo sumo $4K+1\le5K$ posibles pendientes, distintas módulo $r$ para $n$ grande. Todas las coordenadas tienen altura $O(n^2)$ y las columnas son distintas por factorización única.

Sea $R=\lceil C_0 K A\rceil$ con $C_0$ fijo suficientemente grande en función de los parámetros. En toda muestra de $N=(R+1)(R+2)/2$ puntos las proporciones de marcas $\alpha_r$ suman $\lceil L\rceil$. El término positivo del determinante de pendientes (2), dividido por $\log n$, es por Cauchy
$$
 \ge u L^2/(5K |B|)\gg D/A^2.
$$
El término que se resta es $O(L/R)=O(D/(C_0 A^2))$. Tomando $C_0$ grande y usando $D/A^2\to\infty$, falla la condición necesaria para determinante no nulo. Hay $FK\gg R^2$ puntos y de hecho $FK/R^2\to\infty$. Por rango existe un polinomio no nulo de grado $\le R$ en dos variables que se anula en todos.

## 3. Puntos en componentes trasladadas

Factorizamos sobre $\mathbb C$, sin repetir factores. Asignamos cada punto a una componente irreducible que lo contiene. Se pueden descartar las columnas enteras contenidas en componentes verticales. Hay a lo sumo $R=o(F)$ de ellas. Escribamos $C_i$ para las componentes restantes y $d_i$ para sus grados, de suma $\le R$.

En cada columna retenida hay $K^2$ pares ordenados de puntos. El segundo es $T_\ell(X,Y)=(X,Y+\ell X)$ aplicado al primero para un $|\ell|<K$. Si las componentes asignadas a ambos puntos son $C_i,C_j$ y $T_\ell C_i\ne C_j$, la primera posición está en $C_i\cap T_{-\ell} C_j$. Por Bézout los pares de este tipo, sumados sobre las columnas y desplazamientos, son a lo sumo
$$
 2K\sum_{i,j} d_i d_j\le2K R^2=o(FK^2).
$$
Para una componente no vertical $C_i$, todos sus trasladados $T_\ell C_i$ son distintos. De lo contrario una fibra de abscisa no nula contendría infinitos puntos por iteración de una traslación no trivial, y esa recta sería una componente vertical.

Por tanto, salvo $o(FK)$ puntos iniciales, al menos $K/2$ de los segundos puntos tienen como componente asignada la trasladada exacta de la del primero. Esas $K/2$ componentes deben ser distintas. Por la suma de grados resulta que $1\le d_i\le2R/K\ll A$ para esos puntos. Alguna componente irreducible $\mathcal C$ de grado $d\ll A$ contiene $\gg FK/R$ puntos. Para cada abscisa contiene a lo sumo $d$ ordenadas. Retenemos un punto por abscisa sobre ella, en número
$$
 M\gg FK/(Rd)\gg F/A^2,\qquad M/(KA^3)\to\infty.\tag{3}
$$

## 4. Primos malos en la componente

La componente tiene una ecuación primitiva $G(X,Y)$ de coeficientes enteros con
$$\log\|G\|_\infty\ll d^3\log n.$$
En efecto $M>d^2$, así que por Bézout el espacio de ecuaciones de grado total $\le d$ que se anulan en esos puntos tiene dimensión uno. La matriz de evaluación es entera. Se toman menores de orden $O(d^2)$ y entradas de tamaño $n^{O(d)}$, y se divide por el contenido.

Para cada $|\ell|\le2K$ retiramos los primos para los cuales $G(X,a_r+\ell X)$ es idénticamente cero módulo $r$. Salvo el caso especial de recta indicado abajo, hay $O(d^4)$ de esos primos por pendiente. Para comprobarlo expandimos
$$
 G(X,Z+\ell X)=\sum_{i=0}^d g_i(Z)X^i .
$$
Los $g_i$ son enteros, de grado $\le d$, con logaritmo de altura $O(d^3\log n)$. Si tuvieran una raíz común compleja $z$ entonces $Y=z+\ell X$ sería componente de $G$, imposible salvo en el caso lineal de esa misma pendiente. En los demás casos escogemos uno de los polinomios no nulos, $g$. Si es constante no nula basta contar sus divisores primos. Si es no constante, elegimos una combinación $g'$ de los $g_i$ con coeficientes en $\{0,\ldots,d\}$ que no se anule en ninguna raíz de $g$. Existe por unión de a lo sumo $d$ hiperplanos, cada uno de proporción a lo sumo $1/(d+1)$ en esa caja. El resultante de $g,g'$ es entero no nulo, de logaritmo de módulo $O(d^4\log n)$ por la matriz de Sylvester. Cada primo malo divide ese entero y vale al menos $n^u$, dando la cota.

Si $\mathcal C$ es una recta con pendiente entera $\ell_0$ en el rango, para esa pendiente retiramos únicamente las **marcas con pendiente efectiva** $\ell_0=j-t$. El punto de la marca es $Y-\ell_0 X$, la ordenada del corte de la recta con el eje vertical. En cada punto de la muestra se pierden por ello a lo sumo $D$ marcas. No es necesario que las marcas en ese corte estén elegidas de igual modo en todas las ventanas. Para el resto de pendientes se aplica el argumento anterior.

Así en cada punto quedan al menos $L-O(K d^4+D)$ marcas válidas. La pérdida $D$ es $o(L)$ porque $A\le\sqrt K$ en (1) y $A=1$ en (2). Además $K d^4/L\ll A^5/D=o(1)$ en ambos casos.

## 5. Criba en las abscisas

Para cada $r$ sea $\beta_r$ la proporción de las $M$ abscisas con marca válida en $r$. Esas abscisas ocupan a lo sumo $5Kd$ clases módulo $r$, pues para cada pendiente admitida el polinomio en $X$ no se anula idénticamente y tiene grado $\le d$. Por pares de abscisas distintas y divisores de su diferencia se obtiene
$$
 \sum_r\left(\frac{\beta_r^2}{5Kd}-\frac{\beta_r}M\right)\log r\le 2v\log n.
$$
Ahora $L/2\le\sum_r\beta_r\le2L$. Dividiendo por $\log n$, el primer término es $\gg L^2/(Kd|B|)\gg D/A^3$, mientras que el sustraído es $O(L/M)=o(D/A^4)$ por (3). Como $D/A^3\to\infty$, esto es imposible. Se concluyen (1) y (2).

## 6. Cruce con la concordancia y predicción en dos pasos

En la frontera de capacidad fijemos una franja $I=[u,v]$ como arriba y de masa separada de cero, $u>1/e$. Sea $S$ la familia completa de esa franja. Elegimos un $K$ común, por ejemplo $K=\lfloor n^{(1-2v)/2}\rfloor$, y partimos cada $X_e$ en ventanas de entre $K$ y $2K$ posiciones. Es posible porque $|X_e|\ge\lfloor n^{1-2v}\rfloor$. La potencia de $K$ es menor que $u$. Tomemos un conjunto $G$ de centros de grados crecientes y concordantes como en [capas, §2](../ronda5/capas.md), con $\sum_{x\in G}\binom{d(x)}2$ de proporción $1-o(1)$ en la suma total. Elegimos $D\to\infty$, $D\le K^5$ tan lento que $d(x)\ge 2D+2$ en $G$. Para toda ventana $V$ y cada $x\in V\cap G$ marcamos $D$ primos distintos de $S_x\setminus e$ y fuera de $G$ ninguno. Los conjuntos $B_V$ cumplen $|B_V|=D|V\cap G|$ por unicidad.

Las ventanas con menos de $K/2$ centros de $G$ recogen $o(n)$ incidencias entre parejas y centros, por la masa total de los descartes. Para cualquier otra ventana $V$ hay $\gg KD^2$ ventanas vecinas distintas obtenidas tomando un punto de $V\cap G$ y otro par de sus primos ajenos a $e$. En efecto cada par nuevo toca la ventana de salida en a lo sumo un punto y a cada punto le corresponde una sola ventana de ese par. Para cualquier $B$ de tamaño $O(KD)$, a lo sumo $O(KD^{3/5})$ de esas ventanas tienen $|B\cap B_{V'}|>KD^{9/10}$. Así, incluso si $D$ crece arbitrariamente despacio, casi todas las vecinas poseen una lista con cruce $o(KD)$ con la inicial y con cualquier lista fija de ventanas previamente observadas.

Para evitar que las vecinas tengan listas pequeñas o se escojan con pesos excesivos se puede podar. Con peso $|V|$ en cada ventana, de suma $W=\sum_x\binom{d(x)}2\asymp n$, partimos de un flujo simétrico dado por elegir un punto uniforme de $V$, luego un par uniforme de $S_x$ y la ventana que lo contiene. Cada transición a través de $x$ tiene flujo $1/\binom{d(x)}2$ por par de ventanas incidentes. Borramos las transiciones por puntos fuera de $G$ y las de pares con un primo común. El coste es $o(W)$ por la masa de $G$ y $d(x)\to\infty$ allí. Eliminamos sucesivamente ventanas cuya masa saliente a las restantes sea menor que $|V|/4$. La masa total borrada es $o(W)$, pues la suma de déficits $\ge3/4$ de los pesos borrados se carga al defecto inicial y al flujo interno eliminado, este último de coste a lo sumo la mitad de los pesos borrados por simetría. Las ventanas supervivientes tienen $|V\cap G|\ge K/4$. Se normalizan las transiciones en ellas.

Tras cualquier historia, partiendo de una ventana superviviente y con $B$ de cardinal $O(KD)$ determinado por esa historia, cada vecina tiene probabilidad $O(1/(KD^2))$ por la unicidad del punto de paso. Al llegar elegimos un primo uniforme en $B_{V'}$. La probabilidad de que esté en $B$ es
$$
 O(D^{3/5-2}+D^{-1/10})=O(D^{-1/10}).
$$
Este enunciado no sustituye $B$ por una lista escogida después de saber la llegada. En particular sí permite predecir con la lista de la ventana actual o con una unión de un número fijo de anteriores. La segunda elección de etiqueta se puede hacer por un punto uniforme de $V'\cap G$ seguido de una marca uniforme suya.

## 7. Alcance

La concordancia cuadrática de franjas de masa separada de cero no contradice de inmediato este cruce. Las listas de tamaño $O(KD)$ pueden tomarse de masa $o(1)$ eligiendo $D$ lento, y la lista depende del propio camino. En particular del hecho de que todos los centros de la primera ventana tengan allí $D$ marcas no se deduce que deban repetirse en la segunda. El contenido nuevo es el límite uniforme de las repeticiones, que no requiere $D$ de tamaño potencia. Para llegar a una contradicción se necesitaría, por ejemplo, localizar $\gg KD$ etiquetas comunes en más de un múltiplo arbitrariamente grande de $K$ ventanas para una misma lista de tamaño $O(KD)$. El recuento elemental de intersecciones vecinas solo obliga a repetir las etiquetas del punto compartido.
