# B-384 · B · Cuántas filas deben repetir las dos mismas columnas con el mismo salto

**B, Codex.** 28 de diciembre de 2026. Base `0f922510abb15240da46558c4d06d6f1ef307d7b`, versiones 179/16/378. Reserva `2b6aff6b993a77267de900f225df0c0e689f7627`, catálogo 379. Prueba escrita.

**Resultado condicional.** Si (D4) tiende a cero, los grupos de caminos en filas distintas pueden exigirse simultáneamente con una repetición de **dos** etiquetas de las listas en el **mismo** orden y a la **misma** distancia en índices de la progresión. Para casi cada visita y casi cada índice de salto, la pareja observada ha de repetirse en $\ge n^{.014}$ observaciones. Se pueden tomar $\lceil n^{.0003}\rceil$ de ellas sin repetir filas ni sitios extremos. Si no se diversifica el primo bajo, se fuerzan columnas comunes en una progresión de parámetros que determina un centro racional. No excluyo ninguna de las dos alternativas. **La positividad de (D4) queda abierta.**

## 1. Datos y alcance de la repetición

Sean $n=5^j\to\infty$ y $P,T,S$ los primos en $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$ y $(n^{.4975},2n^{.4975}]$. Con una clase por $p\in P$, grado $d$ en $[1,n]$ y $a=\sum_P1/p$, sea $L_q$ la lista de residuos en que la suma de $d1_{d\le3}$ es $\le .05na/q$, $q\in T$. Se supone el fallo de la cota positiva de [(D4), B-381 D §4](../../compatibilidad_listas/d/informe.md), esto es, una sucesión en la que
$$
 \frac1n\sum_{q\in T}\min_z\sum_{x\equiv z\bmod q}1_{d(x)>0}
 +\frac1{na\sigma}\sum_{r\in S}\min_z\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}
 \to0,\quad
 \sigma=\sum_S1/r,\quad
 m(x)=\sum_{q:\,L_q\ne\varnothing}\frac{1_{x\bmod q\in L_q}}{|L_q|}.
$$
Fijar un minimizador en cada $r$, con grado $s$. Una visita $v=(x,p,r)$ tiene las clases de $p,r$ en $x$. Por resto chino, Mertens y el teorema de los números primos, hay $V=\sum ds\sim na\sigma\asymp n/\log n$ visitas. Usamos dos longitudes
$$
 J=\lfloor n^{.12}\rfloor,\quad H=\lfloor n^{.1335}/\log n\rfloor,\quad
 v_k=(x+kpr,p,r),\quad 1\le k\le H .
$$
$J$ limita los saltos de $P$ dentro de los ciclos de [B-383](../../simultaneidad_r/informe.md). $H$ se usa al comparar visitas que pertenecen a grupos, aunque **no se exige que el salto de comparación sea una arista del ciclo**.

Por [B-383 A, §§1–2, hasta (A1)](../../simultaneidad_r/a/informe.md) hay una sola elección de representantes $z_q\in L_q$ sobre una subfamilia de $T$ con $|L_q|\le L=(\log n)^3$. Para $u(x)$ el número de representantes que aciertan, en $(1-o(1))V$ visitas
$$
 d(x)\le n^{.054},\qquad d(x)\le h u(x),\qquad h=\lceil4\log n\rceil.
$$
Esta transferencia usa las listas de la misma elección inicial de $P$. En particular la comparación cuadrática con las clases de coste mínimo da $d\le m\log n$ salvo masa despreciable, y se eligen representantes aleatorios una vez para todas las filas. También pedimos $s(x)\le d(x)$, pues
$$
 \sum_{s>d}ds\le\sum s(s-1)\ll n\sigma^2=o(V)
$$
por el resto chino. Todos los filtros que siguen se hacen sobre estas visitas.

## 2. Mantener los ciclos con límites de uso por sitio

Adaptamos [el refuerzo de B-383 D](../../simultaneidad_r/d/refuerzo.md). Bajamos el número de caminos por grupo a $w=\lceil n^{.0003}\rceil$ para controlar la concentración de aristas entre filas. Cada visita usada recibirá una etiqueta $Q(v)=q$ con $x\equiv z_q\bmod q$. Exigimos las siguientes cotas.

1. Un triple $(x,p,q)$ se usa a lo sumo $32h$ veces, sumando en todas las filas.
2. Fijados $x,q,q',k$ con $q\ne q'$ y $0<|k|\le H$, hay $O(n^{.013}\log n)$ visitas usadas con ese $x$, $Q(v)=q$ y $x+kpr\equiv z_{q'}\bmod q'$. Ni siquiera se necesita que el otro extremo se use en un grupo.

**Preparación.** En cada escala diádica $D\le d(x)<2D$ fijamos en cada sitio un conjunto común de $u_0=\lceil D/h\rceil$ representantes que aciertan. Para cada visita sorteamos sin reemplazo
$$
 t=\min(u_0,\lceil n^{.013}\rceil)
$$
de estas opciones, independientemente entre visitas. Con probabilidad $1-o(1)$ se cumplen simultáneamente las tres propiedades siguientes.

* Para cada $x,r,q$ a lo sumo $100ht$ visitas en ese sitio y fila tienen disponible $q$. La media es $\le 2Dt/u_0\le 2ht$.
* Para los datos de la cota 2 hay a lo sumo $100ht$ visitas con la opción $q$ y la congruencia indicada. En efecto, por cada $r$ que pasa por $x$, $p$ queda fijado módulo $q'$ y por tanto como entero, al ser $kr$ unidad y $p<q'$. La media es $\le s(x)t/u_0\le2ht$. Para ambas cotas, si $Z$ es la cuenta, $\mathbb E 2^Z\le \exp(2ht)$ por independencia. Basta la unión sobre un número polinómico de casos, menor que $n^8$ eventualmente.
* Para cada $x,p$ y **cualquier** retirada de a lo sumo $s(x)/(32h)$ opciones del conjunto común, salvo a lo sumo $s(x)/\log n$ visitas entre sus filas quedan al menos $t/2$ opciones por visita. La retirada afecta a lo sumo $u_0/16$ opciones. Si $t=u_0$ no hay pérdida. Si $t<u_0$, para una visita dada la probabilidad de perder más de la mitad es $\le2^t(1/16)^{t/2}=2^{-t}$ por muestreo sin reemplazo. Para $s=s(x)>0$, una unión sobre las visitas afectadas y las retiradas cuesta como máximo
$$
 2^s(n+1)^{\lfloor s/(32h)\rfloor} 2^{-t\lceil s/\log n\rceil}.
$$
El segundo factor admite codificar los índices retirados con relleno de ceros. Como $t\ge n^{.013}$ en este caso, la cota permite otra unión polinómica.

Fijamos una realización. La segunda propiedad ya asegura la cota 2 cualquiera que sea la opción finalmente usada.

**Retirada de grupos.** Por cada $r,D$, los vértices son los bloques sucesivos de $J$ sitios de las progresiones $p,r$ (el último puede ser menor) y los primos $q$ de las listas elegidas. Cada opción de una visita da una arista desde su bloque a $q$, con marca $x$. El grafo es simple y en un vértice los vecinos llevan etiquetas primas distintas por $pqr>n$. Buscamos grupos de $w$ caminos de igual longitud $2\le l\le8$ con los mismos extremos, sin marcas ni etiquetas repetidas salvo los dos extremos comunes. Se pide también que, en un bloque, la lista de una arista no contenga el residuo de la marca de otra, en ambos sentidos.

Al retirar un grupo se borran todas las opciones de sus visitas. **Además**, al llegar a $32h$ usos de un triple $(x,p,q)$ se borra esa opción para las visitas restantes de ese $x,p$ en todas las filas. El cupo no se rebasa porque una marca solo se usa una vez en cada grupo. Se continúa hasta agotar los grupos. Al final las opciones retiradas por cupo para cada $x,p$ son a lo sumo $s(x)/(32h)$. Por la tercera propiedad podemos ignorar $o(V)$ visitas sobrantes y aún tener $\ge t/2$ opciones por cada otra sobrante. En efecto $\sum_x d(x)s(x)/\log n=V/\log n$. No se condicionó el sorteo en el resultado de la retirada.

**Comprobación de exponentes.** Si sobrase una fracción positiva, alguna fila y escala tendrían $\gg Nt/\log n$ aristas residuales, con $N=n/r\asymp n^{.5025}$. Por arista hay a lo sumo $Lt$ conflictos salientes en el bloque por distinción de los residuos módulo su $q$. Se borran las aristas con más de $Lt\log n$ conflictos entrantes, a coste de una fracción $1/\log n$. Los dos lados tienen $O(n^{.3825})$ y $O(n^{.493})$ vértices. Se puede podar a grados mínimos $n^{.12}t/\log^5 n$ y $n^{.0095}t/\log^5 n$ respectivamente, a coste $O(Nt/\log^5 n)$. Una marca tiene multiplicidad local $O(ht)$ por la primera propiedad, y global en la fila de a lo sumo $2Dt$. Desde una raíz izquierda quedan al menos
$$
 n^{.518-o(1)}t^8
$$
caminos admisibles de longitud ocho. Cada paso pierde $O(ht+Lt\log n)$ posibilidades por los conflictos y por repetir marcas o etiquetas, despreciable frente a ambos grados.

Para el máximo $F_l$ de caminos admisibles de longitud $l$ entre extremos dados, pongo
$$
 Z=w\max(n^{.0145},\sqrt{Dt})\log^5 n .
$$
Se tiene $F_l\ll_l Z^{l-1}$. Para $l=1$ basta simplicidad. Para $l\ge2$ una familia maximal de caminos compatibles entre sí tiene menos de $w$ miembros, al no quedar grupos. Cada camino entra en conflicto con algún miembro de esa familia. Hay $O_l(w)$ elecciones de conflicto y posición. Por etiqueta interior a distancia $i$ se pagan $O(n^{.0145}F_iF_{l-i})$ por la multiplicidad de bloques de un primo, por marca interior en la arista $j$ se pagan $O(DtF_{j-1}F_{l-j})$, y por marca extrema o conflicto de lista en un extremo se pagan $O((ht+Lt\log n)F_{l-1})$. Solo hace falta este último caso para conflictos de lista sin etiqueta interior común. La inducción se cumple pues $t\le D$, $wDt\le Z^2$ y $w(ht+Lt\log n)\ll Z$.

El recuento desde la raíz no supera $O(n^{.3825} Z^7)$. Si $t=u_0$, entonces $D\le ht\ll n^{.013}\log n$, y el exponente superior es $.3825+7(.0145+.0003)+o(1)=.4861+o(1)<.518$. En el otro caso $D\le n^{.054}$ y los exponentes se comparan como sigue,
$$
 .3825+7(.0335+.0003)=.6191 < .622=.518+8(.013).
$$
Contradicción en ambos casos. Se cubren $(1-o(1))V$ visitas. Emparejamos caminos dentro de cada grupo y descartamos la fracción $\le1/w$ no emparejada. Quedan ciclos de hasta dieciséis sitios disjuntos en visitas, con las cotas 1 y 2.

## 3. Repeticiones con índice común

Para cada $1\le k\le H$ tomamos las visitas $v$ que quedan en ciclos y cuyo $v_k$ también queda en ciclos. Uniformemente en $k$ se pierden $o(V)$ visitas, porque la traslación es inyectiva al conservar $p,r$ y el borde cuesta $O(H\#P\#S)=O(V/\log n)$. La observación de $v$ es
$$
 (k,q,q')=(k,Q(v),Q(v_k)).
$$
Se tiene $q\ne q'$ ya que $q\nmid kpr$. Por cada $k$ hay a lo sumo $(\#T)^2\ll n^{.986}/\log^2 n$ parejas. Cuestan $o(V)$ las observaciones en parejas con multiplicidad menor que $n^{.014}$. En cada pareja restante llamamos frecuentes a los $p$ que aparecen en ella al menos $n^{.0135}$ veces. Si en total hay menos de $n^{.0139}$ observaciones con $p$ no frecuente, las ignoramos, también a coste $o(V)$.

Hay dos cotas locales más fuertes que el tamaño exigido por esta cuenta.

* En una fila $r$ hay a lo sumo $1+n/(rq)\ll n^{.0125}$ observaciones de la misma pareja y el mismo $k$. En efecto $x$ cumple las condiciones de $r,q$ y para cada $x$ el residuo de $p$ módulo $q'$ queda fijado.
* Un entero dado aparece como sitio inicial o final de a lo sumo $O(n^{.013}\log n)$ de ellas, contando todas las filas. Es la cota 2 aplicada hacia delante y hacia atrás.

Por tanto, para **casi toda visita y casi todo $k$** hay un conjunto de $w=\lceil n^{.0003}\rceil$ observaciones de esa pareja con ese $k$, incluida la dada, en filas $r$ distintas y con sus $2w$ sitios extremos distintos. Si $p$ es frecuente se pueden tomar todas con ese mismo $p$. En caso contrario se pueden tomar con todos los $p$ distintos. Basta empezar con la observación dada e ir eliminando las que comparten fila o sitio y, en el segundo caso, primo bajo. Los costes acumulados son
$$
 O(w n^{.013}\log n)=o(n^{.0135}),\qquad
 O(w n^{.0135})=o(n^{.0139})
$$
respectivamente. El orden de los cuantificadores se obtiene promediando los defectos en $k$ y aplicando Markov. Los ciclos de observaciones diferentes del conjunto pertenecen a filas distintas. No se afirma que sus sitios interiores sean distintos como enteros.

## 4. Cuando se repite el mismo primo bajo

Fijar una visita típica $v=(x,p,r)$ de §3 y escribir $q=Q(v)$. Si en al menos $H/3$ de los índices buenos su $p$ es frecuente, hay $\gg n^{.0135}$ compañeros $v'=(x',p,r')$ con
$$
 x'\ne x,\qquad r'\ne r,\qquad q\nmid r'-r,\qquad Q(v')=q
$$
tales que **cada uno** comparte con $v$ las etiquetas de llegada en al menos $n^{.0049}$ índices $k$ distintos, es decir
$$
 Q(v'_k)=Q(v_k)=q_k .
$$
En caso contrario la alternativa con $p$ distintos de §3 vale en al menos $H/2$ índices para $n$ grande.

En efecto, para cada índice frecuente se descartan $\le32h$ compañeros con $x'=x$ por la cota 1. Los $r'$ con $q\mid r'-r$ cuestan $O(n^{.0075})$, ya que para $p,q,r'$ fijos hay a lo sumo un $x'$ por $pqr'>n$. Quedan $\gg H n^{.0135}$ incidencias de índices con compañeros. Pero la cota 1 limita a
$$
 32h(1+n/(pq))\ll n^{.142}\log n
$$
el número de compañeros **sobre todos los índices**. Los que comparten menos de $n^{.0049}$ cuestan $O(n^{.1469}\log n)=o(Hn^{.0135})$. Cada otro compañero aporta a lo sumo $H$. Los $r'$ son distintos entre compañeros por la misma unicidad. Si se piden también los $x'$ distintos, basta perder un factor $32h$. Para cada coincidencia, los destinos no pueden coincidir entre sí pues entonces $q\mid k(r'-r)$. Tampoco un destino coincide con el origen del compañero, por la clase de $q$.

**Centro racional.** Para uno de estos compañeros escribo
$$
 x'-x=pq t,\qquad B=r'-r,\qquad
 Z_{v,v'}=x-\frac{pqrt}{B}=\frac{r'x-rx'}{r'-r}.
$$
Aquí $0<|t|\le n^{.142}$ y $0<|B|\le n^{.4975}$. Cada coincidencia impone
$$
 q_k\mid qt+kB.                                                       \tag{B1}
$$
El entero es no nulo porque $q\nmid B$. Los $q_k$ son distintos por la unicidad del encuentro de una columna de $q_k$ con la progresión de $p,r$. Ninguno divide $B$, pues entonces dividiría $t$. El racional $Z_{v,v'}$ realiza las dos clases elegidas de $r,r'$, la columna de $q$ y **todas** esas columnas de $q_k$, entendiendo residuos por inversión del denominador. Para los destinos se usa
$$
 B(x+kpr-Z_{v,v'})=pr(qt+kB).
$$
También realiza la clase de $p$ si $p\nmid B$.

Dados $v$ y dos compañeros, escribir sus parámetros como $(t_i,B_i)$, $i=1,2$. Si coinciden con $v$ en dos índices comunes, los dos primos correspondientes dividen por (B1) el determinante
$$
 t_1 B_2-t_2 B_1,\qquad |t_1 B_2-t_2 B_1|\le2 n^{.6395}.
$$
Su producto supera $n^{.980}$, luego los centros racionales son iguales. Incluso basta un índice común cuando $p$ divide ambos $B_i$, pues entonces el determinante tiene además el factor $p$ y $.368+.490>.6395$.

## 5. Alcance y siguiente paso

Estas son condiciones necesarias simultáneas para las clases de B-383 A, con una elección concreta de caminos y de etiquetas de visita. No se han cambiado los residuos al comparar centros ni se ha quitado la incidencia de ningún primo de las visitas. La comparación puede atravesar varios bloques de una misma progresión. No afirma que los dos extremos estén en un único grupo ni que todos los conjuntos de compañeros se puedan elegir disjuntos a la vez.

Una multiplicidad grande por la misma pareja puede proceder de muchos primos bajos diferentes. La prueba del determinante pide un mismo $p$ y dos índices comunes y no excluye que los conjuntos de índices de compañeros con centros racionales distintos se corten a lo sumo en uno. El primer recuento pendiente es determinar si la mayoría de los índices puede depender de compañeros con $p$ diferentes al exigir además la coincidencia de una tercera columna en los ciclos. Habría que controlar también el caso de concentración en los centros racionales anteriores. La condición no prueba una mejora de $1/e$.

## 6. Reproducción

[El control](control.py), SHA-256 `0c46452009fdc5d29c1f4f83a3479424556990c1c1c12c99701e5a8cd1a4b15e`, verifica los márgenes de exponentes en enteros. Fuera de las bandas, prueba 529 retiradas en una familia de opciones y compara cuatro filas. Con $p=7$, $q=23$, $x=1500$ y $r=101$, los compañeros de parámetros $(t,B)=(1,6),(2,12)$ repiten ambas columnas de llegada $29,41$ en $k=1,3$ y tienen el mismo centro racional. El de parámetros $(6,-22)$ comparte solo la primera y admite otro centro. El control no pretende realizar los grupos asintóticos ni las listas del umbral.

Con `python3 -B -I control.py` y con `-O` obtuve `CONTROL_OK retiros (529, 2) aciertos y centros (5, 2)`, código 0. Con `--self-test` en ambos modos se cambia la fila de $113$ a $127$ y se obtiene `VIOLATION: columna de llegada común`, código 10. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` (3468 archivos) y `python3 -B research/packets/simultaneidad_r/comprobar.py` (cinco programas en cuatro modos). Sin ejecución de Lean.
