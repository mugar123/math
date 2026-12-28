# D · Ciclos de hasta dieciséis sitios con el mismo primo alto

B-383. D, Codex. Mejora de [A, §§3–4](../a/informe.md) sobre las visitas retenidas allí hasta (A1). Se mantiene una sola elección de columnas de lista de $T$ para todas las filas. El cambio consiste en guardar varias opciones de arista por visita y dejar la decisión para cuando se retiran los grupos. Es esencial controlar los conflictos en los dos sentidos.

**Afirmación.** En la hipótesis $\mathcal D_n(P)\to0$ se pueden repartir $(1-o(1))V$ visitas en grupos como los de A, ahora con
$$
 w=\lceil n^{.004}\rceil,\qquad 2\le l\le8.
$$
Para las visitas con $d(x)\ge2n^{.0145}$ incluidas en el reparto se puede exigir $l\le6$. La excepción global es $o(V)$, sin afirmación relativa si el régimen alto tiene masa despreciable. En cada grupo hay $w$ caminos de longitud $l$ con los mismos extremos, sin sitios repetidos ni primos repetidos salvo los extremos comunes. Se conserva la compatibilidad de las listas en cada bloque. Emparejar los caminos da al menos $(1-o(1))V/16$ ciclos alternantes disjuntos en visitas. Cada grupo da $w-1$ relaciones linealmente independientes en los símbolos de los primos, sin afirmar independencia entre grupos.

## 1. Guardar alternativas

Conservamos las columnas elegidas por A tras descartar de su sorteo las listas de tamaño mayor que $L=(\log n)^3$. En los sitios retenidos, $d(x)\le h u(x)$ con $h=\lceil4\log n\rceil$, donde $u$ es el número de esas columnas que pasan por $x$. Separamos por filas $r$ y por escalas $D\le d(x)<2D$, $D$ una potencia de dos. Hay $O(\log n)$ escalas. No usamos copias de primos de $T$.

En cada fila y escala, por sitio, fijamos $t=\lceil D/h\rceil$ de sus primos disponibles. Son suficientes por (A1). Cada visita retenida $(p,r,x)$ se representa por **todas** las $t$ aristas que unen su bloque izquierdo de A con esos primos derechos. La marca es $x$. Se mantienen los bloques completos de $J=\lfloor n^{.12}\rfloor$ visitas de $p,r$ antes de filtrar, salvo el último de longitud a lo sumo $J$. El grafo es simple y en un vértice los vecinos tienen etiquetas distintas, por $pqr>n$. Una marca se repite a lo sumo $2Dt$ veces en la fila y a lo sumo $2D$ veces en un vértice. Cada primo de $P$ da $O(n^{.0145})$ bloques.

Quitamos sucesivamente grupos completos como en A, con el nuevo $w$ y el nuevo límite de longitud según $D$. Cada vez que usamos una arista borramos **todas** las opciones de la visita que representa. En el grupo no hay dos aristas con la misma marca. Así no se ha usado una visita dos veces, y en el residuo cada visita sobrante sigue teniendo sus $t$ opciones.

## 2. Poda y conteo

Si sobrase una fracción positiva en una subsucesión, alguna fila y escala tendrían $\gg Nt/\log n$ aristas con $N=n/r\asymp n^{.5025}$. En su bloque, cada arista dirige un conflicto hacia las otras aristas cuyas marcas están en la lista de su primo derecho. Hay a lo sumo $Lt$ conflictos salientes porque los sitios del bloque son distintos módulo ese primo, con a lo sumo $t$ aristas por sitio en el bloque. Eliminamos aristas con más de $Lt\log n$ conflictos entrantes. Cuestan a lo sumo una fracción $1/\log n$ y cada arista restante tiene $O(Lt\log n)$ conflictos en ambos sentidos juntos.

Como los lados tienen $O(n^{.3825})$ y $O(n^{.493})$ vértices, podar sucesivamente hasta grados mínimos $n^{.12}t/\log^5 n$ y $n^{.0095}t/\log^5 n$ cuesta $O(Nt/\log^5 n)$ aristas. Al alargar un camino compatible y sin repeticiones se excluyen $O(1)$ vecinos por etiquetas, $O(D)$ por marcas y $O(Lt\log n)$ por conflictos. Es despreciable frente a ambos grados, pues $D/t\le h$. Desde un bloque izquierdo, para $m=8$ si $D<n^{.0145}$ y $m=6$ en otro caso, quedan al menos
$$
 \gg n^{(.12+.0095)m/2} t^m / \log^{5m}n
$$
caminos admisibles de longitud $m$.

Como en (A2), sea $F_l$ el máximo de caminos admisibles de longitud $l$ entre extremos fijos. Con $Z=w\max(D,n^{.0145})\log^4 n$, se tiene $F_l\ll_l Z^{l-1}$. Para $l=1$ basta simplicidad. Para $2\le l\le m$ una familia maximal de caminos compatibles entre sí tiene menos de $w$ miembros por construcción. Todo camino entra en conflicto con algún miembro. Las posibilidades para cada uno, con $O_l(w)$ elecciones de conflicto y posición, son las siguientes.

* Etiqueta interior a distancia $i$. Hay $O(n^{.0145}F_iF_{l-i})$ posibilidades.
* Marca en una arista interior $j$. Hay $O(DtF_{j-1}F_{l-j})$ posibilidades, contando ambas orientaciones.
* Marca en una arista extrema o conflicto de lista en un extremo. Hay $O((D+Lt\log n)F_{l-1})$ posibilidades. Sin etiqueta interior repetida, solo los extremos pueden ser bloques comunes a dos caminos.

La inducción se cumple porque $w n^{.0145}\le Z$, $wDt\le Z^2$ y $w(D+Lt\log n)\ll Z$.

El extremo final es izquierdo, de modo que el recuento desde la raíz no supera $O(n^{.3825} Z^{m-1})$. Al comparar con la cota inferior, en el primer régimen basta $t\ge1$ y en el segundo usamos $t\ge D/h$. Los márgenes después de ignorar potencias de logaritmos son, respectivamente,
$$
 .518-.3825-7(.0145+.004)=.006,\qquad
 .3885-.3825-5(.004)+.0145=.0005.
$$
Ambos son positivos y contradicen la existencia del residuo supuesto. Esto prueba la afirmación.

## 3. Alcance

La lectura aritmética de A §4 sigue siendo válida. Los caminos se emparejan dentro de cada grupo y, si $w$ es impar, se pierde a lo sumo $1/w$ de la masa. Los bloques siguen teniendo longitud $J$, de modo que para un mismo $(x,r)$ se conserva la distinción de los primos de $T$ que marcan los destinos por pasos de $P$ diferentes. Las distintas visitas de ese centro quedan en grupos distintos. No se afirma que todas las marcas del grafo original sean disjuntas, ni que cada visita esté en un ciclo que contenga todas las demás visitas del centro.

[Control finito](control_refuerzo.py) de las potencias, el borrado por visita y los conflictos dirigidos. [Revisión de A](../a/revision_refuerzo.md). La prueba es combinatoria y escrita. Queda por excluir aritméticamente la coexistencia de tantos grupos distintos en las mismas clases.
