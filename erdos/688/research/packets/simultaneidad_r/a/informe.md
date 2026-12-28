# A · Ciclos de saltos cortos y columnas compartidas

**B-383, quinta sesión.** A, Codex. Base `2b01329c7f35657ca8dfefb637ff585ea6e7baf6`, versiones 179/16/376. Prueba escrita condicional. Uso [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md), [B-382](../../paso_exacto/informe.md) y la idea de separar conflictos en caminos de [B-340](../../ciclos_cubos/informe.md).

**Resultado.** Si $\mathcal D_n(P)\to0$, una misma elección de columnas de lista de $T$ permite distribuir $(1-o(1))V$ visitas en grupos de $\lceil n^{.001}\rceil$ caminos de igual longitud con extremos comunes. Dos caminos cualesquiera del mismo grupo dan un ciclo en una misma fila $r$. Los saltos alternan entre pasos cortos $kpr$ y repeticiones reales de una columna de $T$ con paso $\ell qr$. Los ciclos tienen a lo sumo veinte sitios, sin repetir sitios ni primos de salto. En el §4 se precisa qué se comparte entre centros. Queda abierta la exclusión aritmética de estos grupos.

## 1. Datos de partida

Sean $n=5^j\to\infty$ y $P,T,S$ los primos de $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$, $(n^{.4975},2n^{.4975}]$. Sus masas recíprocas son $a,b,\sigma$, de órdenes $1,1,1/\log n$. Dados los residuos de $P$, sea $d(x)$ su grado en $[1,n]$. Ponemos
$$
 L_q=\left\{z:\sum_{x\equiv z\bmod q} d(x)1_{d(x)\le3}\le .05\,na/q\right\},
 \qquad m(x)=\sum_{q\in T}\frac{1_{x\bmod q\in L_q}}{|L_q|},
$$
omitiendo denominadores nulos. Supongamos
$$
 \mathcal D_n(P)=
 \underbrace{\frac1n\sum_{q\in T}\min_z\sum_{x\equiv z\bmod q}1_{d(x)>0}}_{M(P)}
 +\frac1{na\sigma}\sum_{r\in S}\min_z\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}
 \to0.
$$

Fijamos un minimizador en cada $r$, con grado conjunto $s$. Una visita $(p,r,x)$ exige las clases elegidas de ambos primos. Su total es $V=\sum ds\sim na\sigma$ por el resto chino. Bajo la visita uniforme, el sitio tiene ley $\mu=ds/V$.

Sean $J=\lfloor n^{.12}\rfloor$ y $R_{pr}$ la marca armónica de [B-382 C, §4](../../paso_exacto/c/informe.md). Para el salto $x\mapsto x+kpr$ solo aportan los $q$ cuya lista contiene el residuo final y excluye el inicial. Usamos $R_{pr}^\pm$ para los dos sentidos, tomando en cada uno la inversa del promedio de $1/(1+u_k)$ para $1\le k\le J$, menos uno, con $u_k$ la suma de $1/|L_q|$ de esos primos. Recordemos que $E_{C,K}$ exige $d(x)\ge K$ y un $r$ para el que $R_{pr}^+(x)>C$ al menos para la mitad de los $p$ incidentes en $x$.

Podemos retener $(1-o(1))V$ visitas con
$$
 K_n\le d\le D=n^{.054},\qquad R_{pr}^+,R_{pr}^->C_n,
 \qquad x\in E_{C_n,K_n}
$$
para $K_n,C_n\to\infty$ suficientemente lentos, usando como testigo del conjunto de B-382 el propio $r$. En efecto $m\to\infty$ en probabilidad por hipótesis y $d\to\infty$ por $\sum sm\ll n\sigma$ y corte de $m$ en un nivel grande. Usamos (C3) de B-382 C para el corte superior de $d$. La prueba de su §4 vale también hacia atrás, pues la inyección pierde a lo sumo $J$ sitios en el otro extremo y los residuos siguen siendo distintos. Condicionando en $(x,r)$, la proporción de $p$ que fallan alguno de los dos controles es $o(1)$ en probabilidad por Markov. Así en los centros retenidos se puede exigir que al menos la mitad los cumplan.

## 2. Una columna por primo para todas las filas

Primero se toman los minimizadores de $M(P)$, con grado $t$. Por B-381 D, §§1 y 4,
$$
 \sum(d+t-1)_+=o(n),\qquad \sum_q |L_q|/q=O(1).
$$
También $\sum_{d+t\ge2}(t-bd/a)^2=o(n)$. En la expansión los términos diagonales en ese dominio cuestan $o(n)$ por la primera cota. Los productos de clases distintas ya se anulan fuera del dominio. Por resto chino sus términos principales suman a lo sumo $n(b-ba/a)^2=0$ y el error es $O(n^{.986})$.

Sea $t_0$ el grado de los minimizadores fuera de lista o con $|L_q|>\sqrt{\log n}$. Los primeros primos tienen masa recíproca $o(1)$ por $\sum d1_{d\le3}t\le3\sum(d+t-1)_+$, y los segundos por el presupuesto de listas. Así $\sum t_0^2=o(n)$ por el resto chino. En $A=\{d>m\log n,\ m\ge1\}$ tenemos $t\le t_0+\sqrt{\log n}\,m\le t_0+d/\sqrt{\log n}$. La comparación cuadrática y $b/a\asymp1$ dan $\sum_A d^2=o(n)$. Luego
$$
 \sum_A ds\le \frac{\sum_A d^2}{\log n}
 +\sqrt{\sum_A d^2\sum_x s(s-1)}=o(n\sigma),
$$
usando $\sum s(s-1)\ll n\sigma^2$. Hemos obtenido $d\le m\log n$ salvo masa $\mu$ despreciable, sin una hipótesis de tasa.

Tomamos ahora una columna uniforme e independiente por cada $q$ con $1\le |L_q|\le L=(\log n)^3$, sin usar los demás. Sea $u$ su grado y $m_>$ la parte de $m$ con listas mayores. Por el resto chino y el presupuesto,
$$
 \sum s m_>\ll n\sigma \sum_{|L_q|>L}1/q\ll n\sigma/L,\qquad
 \mathbb E_\mu\left[1_{0<d\le m\log n}\frac{m_>}{m}\right]\ll\frac{\log n}{L}.
$$
Se entiende cero fuera del indicador. En casi toda la masa queda $\mathbb E u=m-m_>\ge m/2$. Como $\operatorname{Var}u\le\mathbb E u$ y $m\to\infty$ en probabilidad, la masa esperada donde $u<m/4$ es $o(1)$ por Chebyshev. Fijamos una realización para todas las filas. Con $h=\lceil4\log n\rceil$ podemos exigir además
$$
 d(x)\le h u(x)                                                  \tag{A1}
$$
en las visitas retenidas, todavía $(1-o(1))V$. Esta elección puede diferir de los minimizadores de $M(P)$. Cada columna es una clase de residuos auténtica perteneciente a la lista. Su coste conjunto no interviene.

## 3. Grupos de caminos

En cada fila $r$ ponemos $N=n/r$. Para cada $p$ partimos la progresión de visitas completas de $p,r$ en bloques consecutivos de $J$ sitios, salvo el último que puede ser menor. Construimos un grafo bipartito.

* A la izquierda hay vértices $(p,\text{bloque})$, a la derecha $(q,c)$ con $1\le c\le h$ para los $q$ de la elección anterior.
* En cada sitio $x$ asignamos inyectivamente a los $p$ retenidos sendos $(q,c)$ cuyas columnas pasan por él, posible por (A1). La arista de la visita une su bloque con la copia asignada y lleva como marca el sitio $x$. La etiqueta de un vértice es su primo.

Cada par $q,r$ que recibe asignaciones en menos de $n/(rq\log^2 n)$ sitios puede descartarse. Cuesta a lo sumo $hnb\sigma/\log^2 n=o(V)$ visitas en total. Así se conservan solo pares repetidos en muchos sitios del grafo inicial.

En cada vértice, las aristas incidentes tienen marcas distintas por construcción, y sus vecinos tienen etiquetas distintas por $pqr>n$ y la elección de una única columna por primo. El grafo es simple. En toda una fila la multiplicidad de una marca es $\le D$ y la de una etiqueta es $\le\sqrt D$, pues cada $p$ tiene $O(1+N/(pJ))=O(n^{.0145})$ bloques y cada $q$ tiene $h$ copias. Los tamaños de los dos lados son
$$
 O(\#P+Na/J)=O(n^{.3825}),\qquad O(h\#T)=O(n^{.493}\log n).
$$

En un bloque declaramos incompatibles dos aristas si la lista del $q$ de una contiene el residuo del sitio de la otra en cualquiera de los dos sentidos. Desde cada arista hay a lo sumo $L$ conflictos dirigidos por distinción de residuos en el bloque. En cualquier subconjunto la media de grados del grafo de conflictos es a lo sumo $2L$. Escogiendo sucesivamente un vértice de grado mínimo y eliminando sus vecinos y él, queda una selección compatible de fracción al menos $1/(2L+1)$ en cada bloque.

Buscamos grupos de $w=\lceil n^{.001}\rceil$ caminos de igual longitud $2\le l\le10$ con el mismo par ordenado de extremos, donde todas las marcas son distintas y las etiquetas también, salvo los dos extremos comunes. Se pide compatibilidad en cada bloque entre todas las aristas del grupo. Retiramos grupos completos mientras sea posible. Probaremos que sobran $o(V)$ aristas.

Si quedara una fracción positiva a lo largo de una subsucesión, alguna fila tendría $\gg N$ aristas residuales pues $\sum_r n/r=n\sigma$. Elegir la selección compatible anterior deja $\gg N/\log^3 n$ aristas. Eliminar sucesivamente vértices de grados menores que
$$
 n^{.12}/\log^5 n\quad\text{a izquierda},\qquad
 n^{.0095}/\log^5 n\quad\text{a derecha}
$$
cuesta $O(N/\log^4 n)$ aristas por los tamaños de los dos lados. Queda un grafo no vacío, sin grupos. Llamemos limpio al camino con etiquetas y marcas sin repetición. Desde una raíz izquierda hay
$$
 \gg n^{5(.12+.0095)}/\log^{50}n=n^{.6475-o(1)}
$$
caminos limpios de longitud diez. En cada prolongación se excluyen a lo sumo veinte vecinos por las etiquetas y marcas ya usadas.

En este grafo sea $F_l$ el máximo número de caminos limpios de longitud $l$ entre dos vértices fijos. Afirmamos que
$$
 F_l\ll_l (w\sqrt D)^{l-1},\qquad 1\le l\le10.                     \tag{A2}
$$
Es claro para $l=1$. Entre dos extremos fijamos una familia maximal de caminos de longitud $l$ como en un grupo. Tiene menos de $w$ miembros. Todo camino limpio entra en conflicto con algún miembro, incluido él mismo si está en la familia. Hay $O_l(w)$ elecciones de una etiqueta interna o una marca de conflicto, incluida la posición en el nuevo camino. Los extremos no pueden coincidir con ninguna etiqueta interna por limpieza.

* Una etiqueta interna a distancia $i$ del origen cuesta a lo sumo $\sqrt D\,F_iF_{l-i}$ por las posibles copias del vértice.
* Una marca en la arista $j$ con $2\le j\le l-1$ cuesta a lo sumo $2D F_{j-1}F_{l-j}$ por las aristas orientadas posibles.
* Una marca en la primera o última arista cuesta a lo sumo $F_{l-1}$ por unicidad local.

Por inducción, con $Z=w\sqrt D$, los tres costes tras sumar conflictos son $O_l(w\sqrt D Z^{l-2})$, $O_l(wD Z^{l-3})$ cuando procede y $O_l(w Z^{l-2})$. Esto da (A2). Como el décimo extremo es izquierdo, desde la raíz hay a lo sumo
$$
 O(n^{.3825+9(.001+.027)})=O(n^{.6345})
$$
caminos, contradicción. La retirada de grupos cubre $(1-o(1))V$ visitas.

## 4. Lectura aritmética y alcance

Dos caminos del grupo producen un ciclo de $2l$ aristas. Sus sitios son las marcas sucesivas. Al pasar por un vértice izquierdo se cambia de sitio en $kpr$ con $0<|k|<J$. La clase asignada al destino está en su lista y el residuo del origen queda fuera, también en sentido inverso. En un vértice derecho la repetición de la columna elegida obliga a un salto $\ell qr$ con $0<|\ell|<n/(rq)$. En particular,
$$
 \sum_{i=1}^{l} k_i p_i+\sum_{j=1}^{l}\ell_j q_j=0,\qquad
 \left|\sum_j\ell_j q_j\right|\le 10 n^{.489}.
$$
Los $w-1$ ciclos respecto de un camino de referencia en cada grupo dan relaciones linealmente independientes en los símbolos de los primos. Cada camino nuevo tiene un primo interno exclusivo con coeficiente no nulo.

Condicionando una visita en $(x,r)$, salvo probabilidad $o(1)$ una fracción $1-o(1)$ de los $p$ incidentes está cubierta, por Markov. Estos $p$ se reparten en **grupos distintos**, pues una marca no se repite en un grupo. Si para cada uno elegimos cualquier ciclo del grupo que contenga la visita, las columnas asignadas al otro extremo de sus saltos de $P$ tienen primos distintos entre sí. En efecto, dos destinos en una misma columna darían $q\mid kp-k'p'$, imposible pues $2n^{.489}<q$ y $0<|k|,|k'|<\min P$. La libertad de elegir el compañero de camino no implica que todos esos destinos sean distintos para un mismo $p$.

Emparejando caminos sin reutilizarlos en cada grupo se obtienen al menos $(1-o(1))V/20$ ciclos disjuntos en visitas. El camino sobrante cuando $w$ es impar cuesta solo una fracción $1/w$.

Las repeticiones se exigen en columnas fijadas a escala global y en ciclos dentro de una fila. No se ha acotado el número de estos grupos para clases de residuos admisibles. El primer obstáculo es acotar simultáneamente las elecciones de columnas que hacen compatibles los ciclos de los diferentes grupos en un mismo centro. La condición obtenida no prueba (D4) ni mejora la cota de $1/e$.

**Controles.** [Control finito](control.py) de las desigualdades de exponentes, los conflictos y los ciclos de un ejemplo aritmético reducido, sin pretensión de realizar la hipótesis asintótica. Al ejecutar `python3 -B control.py` con y sin `-O` se obtiene `CONTROL_OK conflictos=99 margen=13/1000 caminos=3` y código 0. Añadir `--self-test` desplaza una arista sin salir del bloque, rompe la congruencia en $q=283$ y produce `VIOLATION` con código 10 en ambos modos. En la copia inicial pasaron `git diff --check` y `python3 -B tools/check_public.py`. Sin ejecución de Lean.
