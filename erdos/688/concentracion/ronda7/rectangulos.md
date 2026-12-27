# Rectángulos para ciclos inducidos en el corte 0,36

Complemento a [traza](traza.md) para el caso de redundancia de proporción fija, a partir de la idea del orquestador de podar mediante presión. No se usa concordancia de grados. La elección de una familia de bajos y otra de altos permite las cancelaciones espectrales del argumento inducido aunque sus grados respectivos sean de tamaños muy diferentes.

## 1. Resultado

Sea $c=9/25$, una clase por primo $n^c<p\le n$ y a lo sumo $0,00002n$ huecos. Sean $L=\log n$, $h=\lceil L\rceil$, $m\ge2$ entero y $K=\lceil C m L^4\rceil\le n^{0,001}$ para $C$ suficientemente grande. Existen $m$ caminos paralelos de longitud exactamente $h$ como en [ciclos §1](ciclos.md), con las siguientes precisiones.

* Todas las parejas llevan un primo bajo de exponente en $(0,36;0,4985]$ y un alto de exponente en $(0,5005;0,639]$, con producto $\le n^{0,999}$.
* Se mantienen la ausencia de incidencias adicionales, las parejas disjuntas en primos, la unicidad de contactos y la ventana común de a lo sumo $K$ índices por pareja. Cada contacto tiene al menos ocho aciertos entre las dos franjas indicadas, con al menos tres de cada lado y un $K_{3,4}$ o $K_{4,3}$ de cruces con producto $\le n^{0,999}$. No afirmamos grado creciente ni concordancia.
* Para cualquier ciclo de dos de las rutas se obtiene por tanto una identidad de $2h$ productos bajo-alto con factores primos distintos y coeficientes no nulos de módulo menor que $K$.

## 2. Extracción

Tomamos $b=0,5005$ y $z=0,999$. Por [r6_tres_altos](../ronda6/r6_tres_altos.md), el número $A$ de cruces permitidos de exponente bajo $x>c$, alto $y>b$ y $x+y\le z$ cumple
$$
 \sum_w (A(w)-2(t(w)-1)_+)>0,00017 n
$$
para $n$ grande, con $t$ el grado total. Dividimos por separado $[c,z-b]$ y $[b,z-c]$ en intervalos semiabiertos por la izquierda de longitud máxima $\epsilon$ fija y redondeamos cada exponente al extremo derecho de su intervalo. Conservamos solo cruces de suma redondeada $\le z$. La pérdida total es $O(\epsilon n)+o(n)$ por CRT y Mertens sobre la banda $z-2\epsilon<x+y\le z$. Elegimos $\epsilon$ pequeño y denotamos por $A'$ el nuevo recuento.

En los centros con $A'>2(t-1)_+$ se conserva en conjunto masa lineal de cruces. En cada uno, sean $j_0,k_0$ los grados bajo y alto en las franjas completas. Como $A'\le j_0 k_0$ y $t\ge j_0+k_0$, se cumplen las condiciones de al menos ocho aciertos y tres de cada lado. La vecindad es decreciente al ordenar por primos crecientes. La ausencia de ambos grafos completos daría $A'\le 2k_0+3+2(j_0-3)<2(j_0+k_0-1)$, imposible.

Eliminamos de cada uno de esos recuentos los cruces que usen el primer bajo o el primer alto. Cuestan $\le j_0+k_0-1<A'/2$. Por palomar en las cajas finitas hay un par de extremos redondeados $X,Y$ con $X+Y\le z$ que conserva $\gg n$ cruces. Sean $S$ los bajos hasta $X$, $T$ los altos hasta $Y$. En todo centro que contribuye a la caja elegida el número $j$ de aciertos de $S$ y el $k$ de $T$ son ambos al menos dos, pues el primer bajo y el primer alto también pertenecen a esas familias. **Todos** los $jk$ cruces son válidos. Hay niveles diádicos $J,H$ de forma que, sobre un conjunto $E$ de esos centros con $J\le j<2J$, $H\le k<2H$,
$$
 \sum_{w\in E} j(w)k(w)=\alpha n,\qquad \alpha\gg L^{-2}.
$$

## 3. Poda ponderada y traza

Partimos las clases de parejas $S\times T$ en ventanas de $K$ términos como en ciclos. Hay $O(n/K)$ ventanas por CRT, pues $n^{1-z}\ge K$. En un centro $w\in E$ se juntan $jk$ ventanas. Damos peso simétrico $1/(jk)$ a cada transición entre dos de ellas con parejas disjuntas. Cada ventana incidente aporta por ese contacto peso saliente
$$
 \frac{(j-1)(k-1)}{jk}\ge\frac14 .
$$
El peso total dirigido es $\ge \alpha n/4$. Retiramos sucesivamente ventanas cuya suma residual de pesos sea $<c_0\alpha K$ con $c_0$ suficientemente pequeño. El peso total retirado es $\le2(c_0\alpha K) O(n/K)<\alpha n/4$. **No se renormaliza en los contactos** y no se exige que sobrevivan todas sus ventanas. Normalizamos en cada ventana superviviente por su peso saliente final. Se obtiene un paseo reversible con probabilidad de usar un contacto prefijado $\le B=1/(c_0\alpha K)$.

Las matrices de [traza §2](traza.md) tienen las mismas definiciones para esta transición. Si $r\in S$, un paso desde ventana sin $r$ que entre en una ventana con $r$ debe usar un único contacto posible. En él las ventanas que llevan $r$ son a lo sumo $k$, luego su peso saliente agregado antes de normalizar es $\le1/j\le1/J$. Por tanto
$$
 \sum_{r\in S} D_r P^2 D_r\mathbf1\le(B/J)\mathbf1,\qquad
 \sum_{r\in S} F_r^2\mathbf1\le 2JB\mathbf1 .
$$
La segunda usa que en cada contacto hay menos de $2J$ etiquetas de $S$ y la unicidad del contacto con un primo ajeno. Para $r\in T$ se tiene la misma pareja de desigualdades con $H$ en lugar de $J$. Se aplica Cauchy espectral de traza §3 **por separado** a cada familia. Así desaparece el cociente entre los dos tamaños de grados. La estimación de contactos repetidos usa solo la cota $B$. La fracción de ciclos defectuosos es por tanto
$$
 O(h^2 B)=O(L^4/K).
$$
La selección por dos puentes condicionados de traza §4 da las $m$ rutas simultáneas. Esto prueba el enunciado.
