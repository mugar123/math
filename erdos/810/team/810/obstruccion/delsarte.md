# Un límite del método de Lovász y Delsarte sobre dos filas de 810

27 de diciembre de 2026. Argumento para la obstrucción en el sistema general de 810. El resultado identifica una relajación semidefinida que por sí sola no puede dar $o(n)$ filas. Una solución afirmativa requeriría simultaneidad sobre una lista de emparejamientos, que aquí queda abierta.

## 1. Grafo de filas

Sean $Y,Z$ conjuntos de $n$ puntos y $s=\lfloor dn\rfloor$ con $0<d<1/2$ fijo. Cada vértice $M$ es un emparejamiento de $s$ aristas en $Y\times Z$, es decir, una biyección $M:D_M\to C_M$ entre dos $s$-subconjuntos de $Y,Z$. Denotemos por $\mathcal M$ este conjunto de vértices. La ley uniforme se obtiene tomando $D_M,C_M$ independientes uniformes y luego una biyección uniforme.

Una tabla de 810 con $r$ filas de ese tamaño equivale a $r$ de estos emparejamientos, sin aristas comunes entre dos de ellos y sin camino alternante de cuatro pasos con extremos en $Z$ en su unión. Se incluye el cierre en un ciclo de cuatro pasos. En efecto, dos aristas consecutivas de un mismo color de la tabla significan dos flechas con el mismo extremo en $Z$, y los dos cruces ocupados las prolongan por sendas flechas de los otros emparejamientos. La condición se comprueba por pares de filas.

Para hacer más fuerte la barrera, usamos un grafo $G$ con una condición adicional. Dos emparejamientos son adyacentes si son disjuntos en aristas y cada componente no trivial de su unión es un camino de longitud a lo sumo tres, sin distinguir la parte de los extremos. Se excluyen así los ciclos. Todo clique en $G$ da una tabla admisible de 810. Se buscan cliques de tamaño lineal en el grafo más amplio del problema.

**Teorema.** Existe una matriz estocástica simétrica $P$ con filas y columnas indexadas por $\mathcal M$, soportada en la adyacencia de $G$, tal que
$$
 \|P-J\|_{2\to2}=O_d(1/n),
 \tag{1}
$$
donde $J$ es la proyección a constantes. En particular, el número de Lovász $\vartheta(\overline G)$ es $\Omega_d(n)$, y lo mismo vale para el grafo más amplio de 810. La misma conclusión se mantiene al requerir en la formulación semidefinida que las entradas de la matriz testigo sean no negativas.

## 2. Un promedio sobre estabilizadores de cuatro partes

Se necesita un hecho sobre una biyección aleatoria $\sigma:D\to C$ con $|D|=|C|=s$. Sean $U\subset D$, $V\subset C$ independientes uniformes de tamaños dados $p,q$, independientes de $\sigma$. Si $f$ es una función real de media cero de $\sigma$, entonces
$$
 \mathbb E\left|\mathbb E\big(f(\sigma)\mid U,V,\sigma U,\sigma^{-1}V\big)\right|^2
 \le \frac{C_0}{s}\mathbb E|f(\sigma)|^2
 \tag{2}
$$
con $C_0$ absoluto, uniformemente en $p,q$.

Para verlo, pongamos $L=\sigma^{-1}V$. La terna $\sigma,U,L$ consta de variables independientes con las respectivas leyes uniformes. La fibra de la información condicionante consta de $\sigma k$ para las permutaciones $k$ de $D$ que preservan $U$ y $L$ conjuntistamente. Éste es el subgrupo que permuta por separado las cuatro celdas que definen $U$ y $L$, incluidas las celdas vacías. Luego el miembro izquierdo de (2) es
$$
 \mathbb E_{U,L}\|\Pi_{U,L}f\|_2^2
 =\left\langle f,(\mathbb E_{U,L}\Pi_{U,L})f\right\rangle
$$
para las proyecciones ortogonales dadas por ese promedio a derecha. La ley de la partición es invariante por permutación de $D$. Por Schur, el operador medio actúa en cada irreducible como un escalar, la media de la razón entre la dimensión del espacio de invariantes y la dimensión de ese irreducible.

Detallamos por qué, para una partición en hasta cuatro partes de tamaños arbitrarios, esa razón es $O(1/s)$ en todo irreducible no trivial. Usamos la clasificación usual de las representaciones complejas del simétrico por particiones $\lambda$ y la regla de Young. El irreducible de forma $\lambda$ tiene dimensión $f^\lambda$, el número de tableaux estándar de esa forma. La dimensión de sus invariantes por el subgrupo de Young de tamaños $a_1,\ldots,a_4$ es el número de tableaux semiestándar de la forma y ese contenido, por reciprocidad de Frobenius y la regla de Young. Aquí las filas de un tableau semiestándar son débilmente crecientes y las columnas estrictamente crecientes.

No hay invariantes para más de cuatro filas. En otro caso pongamos $k=s-\lambda_1\ge1$. Si $k\le s/8$, hay a lo sumo $4^k$ tableaux semiestándar del contenido dado, pues rellenar por debajo de la primera fila determina ésta. Hay al menos $\binom{s-k}{k}$ tableaux estándar. Ponemos $1,\ldots,k$ al inicio de la primera fila, elegimos los $k$ números de las filas inferiores entre los restantes, los colocamos por orden de lectura y completamos la primera fila en orden. Toda columna que alcance una fila inferior tiene índice a lo sumo $k$. Por tanto la razón es a lo sumo $(32k/(7s))^k=O(1/s)$, por la convexidad de $k\log(32k/(7s))$ entre $1$ y $s/8$.

Si $k>s/8$, la segunda fila tiene al menos $s/24$ celdas. Se tienen a lo sumo $(s+1)^{16}$ tableaux semiestándar, especificando los cuatro conteos de cada fila. Hay al menos tantos tableaux estándar como en el rectángulo de dos filas y $\lambda_2$ columnas, rellenando éste primero y luego el resto por orden de lectura. El número de Catalan correspondiente crece exponencialmente en $s$. Esto prueba la cota de la razón y concluye (2).

## 3. Acoplamiento de dos filas

Se escogen $D,D'\subseteq Y$ y $C,C'\subseteq Z$ independientes uniformes de tamaño $s$. Sean
$$
  U=D\cap D',\quad V=C\cap C',\qquad p=|U|,\quad q=|V|.
$$
Dados estos conjuntos, el número de aristas de una biyección uniforme $D\to C$ dentro de $U\times V$ tiene ley hipergeométrica de población $s$, con $q$ elementos marcados y muestra de $p$. Tomamos $h,h'$ independientes de esa ley, y llamamos bueno al suceso
$$
   \mathcal B=\{h+h'\le\min(p,q)\}.
$$

Se tiene $\Pr(\mathcal B^c)=\exp(-\Omega_d(n))$ como cota superior. En efecto, $p,q$ tienen media $s^2/n$ y salvo probabilidad exponencialmente pequeña están entre $ds/2$ y $(d+\eta)s$, para $\eta>0$ con $2(d+\eta)<1$. Entonces $2pq/s\le 2(d+\eta)\min(p,q)$ y las colas hipergeométricas para $h,h'$ dan el resultado.

Si se cumple $\mathcal B$, elegimos en $U$ subconjuntos disjuntos $A,A'$ de tamaños $h,h'$ de forma uniforme. Independientemente elegimos subconjuntos disjuntos $B,B'$ de $V$ de los mismos tamaños. Si falla $\mathcal B$, se usan subconjuntos independientes sin exigir disjunción. En cualquiera de los dos casos, dados esos datos, se sortean independientemente una biyección $M:D\to C$ y otra $M':D'\to C'$, uniformes bajo las prescripciones
$$
 U\cap M^{-1}V=A,\qquad V\cap M U=B,
 \qquad
 U\cap (M')^{-1}V=A',\qquad V\cap M'U=B'.
$$
Son prescripciones realizables porque los tamaños se han tomado de la ley hipergeométrica indicada. Marginalmente, dados $D,D',C,C'$ y sin condicionar por $\mathcal B$, cada biyección es uniforme. Por ejemplo, dado $h$, cada pareja $A,B$ de ese tamaño es equiprobable y ésa es la descomposición exacta del muestreo de una biyección uniforme.

Condicionamos finalmente por $\mathcal B$. La ley de $(M,M')$ es simétrica y sus dos marginales son uniformes, por invariancia bajo $\operatorname{Sym}(Y)\times\operatorname{Sym}(Z)$. También son uniformes condicionando por $\mathcal B^c$ si tiene probabilidad positiva. En el caso bueno, dos aristas de emparejamientos distintos que pertenezcan ambas a $U\times V$ no pueden compartir extremo. Toda arista común estaría dentro de ese rectángulo y en un camino alternante de longitud cuatro, incluso cerrado, las dos aristas centrales están dentro de él. Ninguno de los dos casos es posible. Así $(M,M')$ es una arista de $G$ y su matriz de transición $P$ condicionada por $\mathcal B$ es simétrica y estocástica.

## 4. Norma no trivial

Sean $f,g$ de media cero en $\mathcal M$, reales y de norma $L^2$ uno para la ley uniforme. Descomponemos $f=f_0+f_1$ donde $f_0$ es la media condicional dados $D,C$ y $f_1$ tiene media cero en cada fibra de $D,C$. Análogamente $g=g_0+g_1$. Sin condicionar por $\mathcal B$, los tres productos $f_a(M)g_b(M')$ con $(a,b)\ne(1,1)$ tienen esperanza cero. Esto se sigue de la independencia de los cuatro conjuntos de partida y de la uniformidad marginal de cada biyección dados los cuatro conjuntos. Su contribución al condicionar por $\mathcal B$ es $O(\Pr(\mathcal B^c)/\Pr(\mathcal B))$ por Cauchy–Schwarz y la uniformidad marginal al condicionar por $\mathcal B^c$.

Para $f_1(M)g_1(M')$, condicionamos por la información anterior al sorteo de las dos biyecciones, en particular por las partes $A,B,A',B'$. Las esperanzas se multiplican gracias a la independencia condicional, y la de $f_1$ depende sólo de $D,C,U,V,A,B$. Sin condicionar por $\mathcal B$, el segundo momento de esa esperanza es a lo sumo $C_0/s$ por (2). En efecto, fijados $D,C,p,q$ los cortes $U,V$ son independientes uniformes e independientes de $M$. La información usada para observar $A,B$ es más débil que la de $\sigma U,\sigma^{-1}V$ de (2). Al condicionar de nuevo por $\mathcal B$, el segundo momento de esa misma función no negativa se acota superiormente dividiendo por $\Pr(\mathcal B)$. La media condicional de $g_1$ satisface la misma cota. Aplicando Cauchy–Schwarz queda
$$
  |\mathbb E(f(M)g(M')\mid\mathcal B)|
  \le \frac{C_0}{s\Pr(\mathcal B)}
       + \frac{3\Pr(\mathcal B^c)}{\Pr(\mathcal B)}
  =O_d(1/n).
$$
Esto prueba (1).

## 5. Relajación semidefinida y alcance

En la formulación de $\vartheta(\overline G)$ se maximiza la suma de las entradas de una matriz semidefinida positiva de traza uno que se anula en los pares de vértices distintos no adyacentes de $G$. Sea $v=|\mathcal M|$ y escojamos $c_d$ de forma que la norma de (1) sea a lo sumo $c_d/n$ para $n$ grande. La matriz
$$
 H=\frac1v\left(\operatorname{Id}+\frac{n}{c_d}P\right)
$$
es factible. En efecto $P$ no tiene diagonal, está soportada en las aristas y todos sus autovalores son al menos $-c_d/n$. Las entradas de $H$ son también no negativas. La suma vale $1+n/c_d$, como se afirmaba. La misma matriz sigue siendo factible cuando se admiten más aristas en el grafo de filas.

Por contraste, identificar cada emparejamiento con su indicador unitario sobre $Y\times Z$ da vectores ortogonales para filas compatibles, pues no tienen arista común. Su producto escalar con el vector unitario constante es $\sqrt{s}/n$, de modo que la caracterización ortonormal de Lovász da la cota superior $n^2/s=O_d(n)$ para esta relajación. Su orden de magnitud es por tanto lineal.

La prueba no descarta desigualdades que involucren tres o más filas y tampoco construye una distribución global de listas de tamaño lineal. La compatibilidad de cada pareja muestreada y el pequeño tamaño de las correlaciones entre funciones separadas de los dos emparejamientos no dan esa distribución.

## 6. Verificación combinatoria

La razón entre la densidad de la lista emparejada en el caso bueno, antes de normalizar por $\Pr(\mathcal B)$, y la de dos emparejamientos independientes es cero si no hay compatibilidad fuerte. En caso contrario es
$$
 \frac{\binom p{h'}\binom q{h'}}{\binom{p-h}{h'}\binom{q-h}{h'}},
$$
pues las dos condiciones nuevas son que las segundas muestras de interiores en $U,V$ eviten las primeras. La fórmula es simétrica bajo intercambio de $h,h'$.

El comando *python3 -B verifica_delsarte.py* desde esta carpeta comprueba con fracciones exactas la simetría, el soporte mediante una búsqueda independiente de caminos alternantes y la suma de las probabilidades para cuatro pares de parámetros. Por transitividad basta fijar el primer emparejamiento. Véase [la salida](verificacion_delsarte.txt). Las cuentas finitas no se usan en la prueba asintótica.
