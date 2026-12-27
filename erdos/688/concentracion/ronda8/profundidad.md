# Iteración de las rutas libres a profundidad creciente

Refuerzo de [rutas_libres](rutas_libres.md). Ahora se fija una incidencia de partida y se imponen los testigos sucesivamente a todas las incidencias generadas. Esto distingue la iteración finita de la exigencia de una relación global cerrada.

## 1. Resultado

Usamos $a,b,\theta,h,P,Q,X,k,T,H,B$ de esa nota y $2\le m\le n^\theta$. Fijamos $\epsilon>0$. Para cualquier entero $d\ge1$ tal que
$$
 (2k^2 m h)^d\le n^{a-\epsilon}\tag{1}
$$
y para cualquier incidencia inicial $(x,e)$ con $n/4\le x\le 3n/4$ y pareja $e$ de las dos franjas dadas, existen clases con las siguientes propiedades. Los primos de $e$ llevan las clases de $x$.

Hay familias anidadas $\mathcal I_0\subseteq\cdots\subseteq\mathcal I_d$ de incidencias verdaderas en la banda espacial $[n/4,3n/4]$, siendo $\mathcal I_0=\{(x,e)\}$. Cada incidencia de $\mathcal I_i$, $i<d$, es un contacto con su pareja en una familia de $m$ caminos inducidos de longitud $h$ con las propiedades 1–3 de rutas_libres §1, admitiendo que el contacto sea la esquina mayor en vez de la menor. Todas las incidencias de los contactos y las cuadrículas de esa familia pertenecen a $\mathcal I_{i+1}$. Para todo punto del soporte de $\mathcal I_d$ hay al menos ocho aciertos pequeños. La inducción se entiende, como en [cierre](cierre.md), entre las etiquetas de cada familia testigo. Los contactos interiores, excluidos los primeros y últimos de cada ruta, se pueden tomar **distintos de todos los puntos generados anteriormente**.

En particular el soporte de $\mathcal I_d$ tiene tamaño al menos
$$
 (2k^2mh)^{d-1}m(h-2).\tag{2}
$$
Para $m$ fijo, la profundidad máxima admitida por (1) es $(a-\epsilon+o(1))\log n/\log\log n$ si $\epsilon<a$, y (2) da $n^{a-\epsilon-o(1)}$ posiciones tomando esa profundidad. Por ejemplo se puede tomar $a=.486$, $b=.4865$ para la cota $Z=.973$ de siete. En ningún caso se obtiene así la masa lineal de incidencias ni los exponentes de soporte del núcleo de 0,36.

## 2. Un paso con el primer contacto fijado

Supongamos dados $(x,e)$ en la banda espacial y una lista de primos ya usados y de puntos ya generados, de tamaño $O_k(n^{a-\epsilon})$. La pareja $e$ está en la lista de primos. Tomamos una pareja fresca $f$ de las dos franjas. Orientamos toda la familia hacia el centro, con signo $\tau=1$ si $x\le n/2$ y $\tau=-1$ en caso contrario. Para $j=0,\ldots,m-1$ ponemos
$$
 A_j=40h j P_e,\qquad
 B_j=2P_f\left\lceil A_j/(2P_f)\right\rceil,\qquad
 x_j=x+\tau H A_j,\qquad
 y_j=x+\tau H(D+B_j).
$$
Usamos $r=h-1$ y elegimos $D\equiv r\bmod 2$ en $[r\nu,r\nu+X]$, con $\nu$ la media de §2 de rutas_libres. Para cada $p\mid P_e$ excluimos $D\equiv-B_j\bmod p$ y para cada $p\mid P_f$ excluimos $D\equiv A_j\bmod p$, para todo $j$. El coste es $O(m(X/P+1))=o(X)$ y quedan candidatos. Fijamos las clases de $f$ en $y_0$. Todos los $x_j$ llevan $e$ y todos los $y_j$ llevan $f$, sin aciertos cruzados. Además $x_0=x$, y
$$
 \tau(y_j-x_j)/H=D+B_j-A_j\equiv r\bmod 2,\qquad
 |D+B_j-A_j-r\nu|\le9X.
$$

Respecto de la coordenada orientada los orígenes están separados por al menos $40HhX$ y los recorridos miden menos de $5HhX$ para $n$ grande. El diámetro conjunto es $O_{k,T}(mhX)=o(n)$. Para cada recorrido elegimos los $r$ productos condicionados como en rutas_libres §§2–4 usando la suma anterior y el signo $\tau$ en los saltos. Las mismas cotas de separación, de divisores y de fallo dentro de la familia son válidas, pues multiplicar por $\tau$ no cambia ninguna divisibilidad.

Además imponemos que ningún factor de los productos interiores esté ya usado, incluyendo los cuatro de $e,f$. Para un producto la probabilidad de fallo es $O_k(n^{a-\epsilon} L/P)=o(1)$ por la dominación de un sumando en la ley condicionada. Exigimos también que los $h-2$ contactos interiores de la ruta no coincidan con puntos anteriores. Para un contacto dado, se usa el extremo más cercano dejando al menos $r/2$ sumandos sin revelar. En la ley independiente fijamos todos los sumandos revelados salvo uno. La igualdad con un punto dado prescribe ese producto, de probabilidad $\le 1/N\ll L^2/X$. Tras sumar sobre los puntos el coste por contacto es $O_k(n^{a-\epsilon}L^2/X)$.

Hay que controlar los factores $mh$ sin perder la profundidad de (1). En la generación $i+1$ la lista de primos y puntos de generaciones anteriores y de las familias de esa generación ya procesadas tiene tamaño $O_k((2k^2mh)^{i+1})$, que puede llegar al límite de (1). Por ello **no** usamos una unión sobre $m$ rutas para los dos requisitos nuevos. En cada ruta condicionamos de nuevo sobre su cumplimiento, incluyendo en la lista todas las generaciones y familias ya procesadas, pero no las demás rutas de la familia actual. La probabilidad de fallo por ruta es $O_k(h n^{-\epsilon}L+h n^{a-\epsilon} L^2/X)=o(1)$ uniformemente. Las rutas siguen siendo independientes. Cada evento de fallo de rutas_libres §4 involucra a lo sumo dos rutas, de modo que su probabilidad aumenta a lo sumo por un factor $(1-o(1))^{-2}$. La unión de esos fallos sigue costando $O((mh)^2L/P)=o(1)$. Así se cumplen todos los requisitos simultáneamente.

Se asignan las clases de cada pareja interior y se usan las cuadrículas de rutas_libres §5, multiplicando ambos desplazamientos por $\tau$. Las cuadrículas siguen en la banda dada porque desde $x$ se avanza a lo sumo $o(n)+kn/B<n/4$ en una misma dirección. Se conserva toda la disjunción dentro de la familia. En caso de necesitar solo ocho aciertos pequeños se pueden asignar al final de toda la construcción ocho primos frescos por punto del soporte.

## 3. Tamaño de la iteración

Se procesan por generaciones **ocurrencias** de incidencias, incluso si una incidencia aparece en varias ramas. Cada aplicación del paso da exactamente $R=2k^2mh$ ocurrencias hijas, una por cada punto de cada cuadrícula con su pareja. La raíz tiene generación cero. Para generar hasta la profundidad $d$ se efectúan $1+R+\cdots+R^{d-1}$ aplicaciones. Cada una usa $O(mh)$ primos nuevos y $O_k(mh)$ puntos. Por tanto el coste total incluido el aumento final de grados es $O_k(R^d)=O_k(n^{a-\epsilon})$. Esto valida el tamaño de las listas y permite las elecciones de primos frescos por el teorema de los números primos. La nueva asignación no altera la inducción en familias anteriores porque ninguna de sus etiquetas se cambia.

Tomamos $\mathcal I_i$ como la unión sin multiplicidad de las incidencias de generaciones hasta $i$. Una incidencia que aparezca ya en generación $j\le i<d$ tiene una familia testigo con todas las hijas en generación $j+1$. En la última tanda hay $R^{d-1}$ aplicaciones y cada una deja $m(h-2)$ contactos interiores nuevos y distintos, lo que prueba (2).

Esta construcción no cierra la última generación sobre sí misma. Su coste en primos casi alcanza al tamaño del soporte. En particular una prueba de imposibilidad que use la reiteración del núcleo necesitará aprovechar algo más que exigir esos testigos a profundidad fija con $m$ fijo.
