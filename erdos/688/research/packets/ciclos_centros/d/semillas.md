# D · Reconstrucción de las posiciones con menos clases iniciales

B-384. Refuerzo de [A, §§4–5](../a/informe.md), bajo las mismas hipótesis y con la libertad de escoger las permutaciones de sucesores **antes** de agrupar. En la versión I con un mismo $q$ para todo el centro $(x,r)$ se pueden reconstruir los sitios de $(1-o(1))V$ cuádruplas usando la tabla de nombres $(p,r,p',q)$ y las clases de solo $O(n^{.159})$ primos de $P$, elegibles por la tabla. El resultado de A da $O(n^{.202})$ sin este cuidado en la elección de las permutaciones.

## 1. Tres sucesores distintos

En la aplicación de A §4, antes de asignar las etiquetas derechas, pedimos $d\ge K_n\to\infty$ con $K_n\ge4$, $d\le n^{.054}$ y $s\le d$. Esta última restricción solo cuesta $o(V)$ visitas dado que en $s>d$ se cumple $ds\le s(s-1)$ y $\sum s(s-1)=O(n\sigma^2)=o(V)$. Se retienen centros completos, pues los filtros dependen de $x$. El reparto equilibrado de las filas entre los $q$ disponibles de A se mantiene.

Para cada $(x,r)$ retenido elegimos un orden cíclico uniforme de los $d=d(x)$ primos incidentes en $x$, independientemente entre centros. Etiquetamos el extremo derecho de la visita de $p$ con su sucesor $p'$ junto a $q$ y la copia de fila de A. Fijada una visita, la probabilidad de que el conjunto de sus **tres sucesores consecutivos** se repita para ese $p$ en otra fila del mismo sitio es a lo sumo
$$
 (s-1)/\binom{d-1}3=o(1).
$$
Fijamos órdenes que pierdan por repetición solo $o(V)$ visitas. Es una cuenta de excepciones, sin borrar aristas todavía. La inyección de A §2 se cumple para todos los órdenes elegidos porque cada sucesión cíclica es una permutación. Aplicar su teorema I deja fuera $o(V)$ visitas y rompe a lo sumo tres cadenas de tres arcos por visita retirada.

En la tabla de etiquetas retenida, fijados $q,r$, leemos las cuádruplas como arcos $p\to p'$. Dos arcos sucesivos corresponden al mismo sitio en **toda** realización de la tabla. El primo intermedio de $P$ junto a $q,r$ determina, por sus clases, a lo sumo un sitio. Así se reconocen las cadenas de tres arcos
$$
 p\to p_1\to p_2\to p_3 .
$$
En cada $p$ desechamos las cadenas cuyas ternas no ordenadas $\{p_1,p_2,p_3\}$ aparecen más de una vez. Cualquier repetición necesariamente ocurre en el mismo sitio pues $p_1p_2p_3>n$, y para $p,r$ dados en ese sitio había una única visita. Por tanto solo se han excluido las repeticiones ya cargadas. Quedan $(1-o(1))V$ cadenas contadas por su primera arista.

## 2. Recuperar primero los primos de P

Llamemos abundante al primo de salida $p$ con $E_p\ge n^{.6305}$ cadenas restantes. Los demás cuestan $\le n^{.6305}\#P=o(V)$ cadenas. Para un $p$ abundante las ternas son distintas y cumplen los dos límites siguientes.

* Dado $p_0\ne p$, aparece en $O(n^{.318})$ ternas. Hay a lo sumo $1+n/(pp_0)\le 1+n^{.264}$ sitios, y a lo sumo $n^{.054}$ filas por sitio.
* Dos primos fijados juntos aparecen en $O(n^{.054})$ ternas. Junto con $p$ fijan un único sitio posible.

Sorteamos los primos de $P$ independientemente con probabilidad $\theta=n^{-.210}$. Para $Y_p$ el número de ternas enteramente sorteadas,
$$
 \mathbb EY_p=E_p\theta^3,\qquad
 \operatorname{Var}Y_p\ll E_p(\theta^3+n^{.054}\theta^4+n^{.318}\theta^5).
$$
Separamos la diagonal y los pares de ternas con dos o con un primo común. Los pares disjuntos son independientes. Dividiendo por el cuadrado de la media obtenemos
$$
 O(n^{-.0005}+n^{-.1565}+n^{-.1025})=o(1).
$$
Con $\lceil3\log n\rceil$ repeticiones independientes, la probabilidad de que algún $p$ abundante no disponga de una terna completa es $o(1)$ por Chebyshev y unión, pues la probabilidad individual en una repetición es finalmente menor que $1/2$. El tamaño esperado de la unión de las muestras es $O(\theta\log n\,\#P)=O(n^{.159})$. Existe tal conjunto de tamaño $O(n^{.159})$ por Markov y puede elegirse examinando solo las ternas de la tabla.

Dadas sus clases, en una terna completa se determina el sitio único por $p_1p_2p_3>n$ y así la clase de $p$. Esto recupera todos los $p$ abundantes. Cada arco original de la tabla aparece en a lo sumo tres cadenas, una por posición. Los primos de salida no abundantes inician solo $o(V)$ arcos en la tabla, pues además de las cadenas contadas se perdieron $o(V)$ posibles inicios. Para casi todo inicio de cadena, sus tres arcos salen entonces de primos abundantes. Sus tres clases distintas $p,p_1,p_2$ determinan el sitio de la primera cuádrupla. La conclusión vale para todas las realizaciones que compartan la tabla y los datos iniciales. No se ha estimado el número de tablas posibles.

[Revisión independiente de A](../a/revision_semillas.md).
