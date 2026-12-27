# Cuánto cuesta juntar dos encuentros distintos

Si dos marcas de una misma fila acaban en el mismo sitio, las otras dos etiquetas también deben encontrarse allí. La compatibilidad con el encuentro original de esas dos etiquetas da una condición aritmética. Esta prueba escrita cuantifica la diferencia entre el modelo de [anclas](anclas.md) y el de [rigidez con obligación en una dirección](rigidez_anclas.md).

## 1. Hipótesis y resultados

Para cada primo $n^c<p\le n$, $c=9/25$, sea $R_p$ una clase restringida a $[1,n]$ y $A_p\subset[1,n]$. Se trabaja con enteros. Exigimos para cada pareja distinta de producto $pq\le n$ que todo punto de $R_p\cap R_q$ esté a distancia $\le L(p,q)$ de algún punto de $A_p\cap A_q$, y recíprocamente. No necesitamos una asignación biunívoca ni hipótesis sobre los desplazamientos individuales. Las dos tolerancias estudiadas son
$$ L(p,q)=B\max(p,q),\qquad L(p,q)=\delta pq. $$
Escribimos $W_A=\sum_y (\#\{p:y\in A_p\}-1)_+$. Cuando $|A_p|\le \lceil n/p\rceil$, cubrir todo con los $A_p$ exige $W_A\le (\log(25/9)-1+o(1))n$. Cada exceso de coste sobre este presupuesto fuerza al menos tantos huecos, salvo $o(n)$.

* **Fases arbitrarias.** Sea $W_R(Y)$ el coste análogo de las clases originales hasta $Y$. Para $Y\le\sqrt n$ y $1\le B<n^c/3$,
$$
 W_A\ge W_R(Y)-O(B^2 Y^2/\log n).\tag{1}
$$
Cuando $Y=2n^c$ se ahorra otro factor $\log n$. La pérdida de la [primera diádica](../ronda5/determinantelocal.md) sigue siendo de orden al menos $n^{0.96}/(\log n)^{3/2}$ incluso para $B=n^{0.12}$, como se detalla en §3.
* **Fases típicas.** Elegimos fases uniformes independientes solo para los primos en $(n^{0.3808},\sqrt n]$ en el primer caso, o solo en $(n^c,n^{0.4468}]$ en el segundo. Con probabilidad $1-o(1)$, simultáneamente para todas las demás fases y todas las elecciones de $A$, se tiene
$$
\begin{array}{c|c}
  B=n^{0.1904} & W_A/n>\log(25/9)-1+0.000056 \\
  \delta=n^{-0.2234} & W_A/n>\log(25/9)-1+0.000085 .
\end{array}\tag{2}
$$
Para $B=n^{0.19}$ el margen supera $0.000372$, y para $\delta=n^{-0.224}$ supera $0.000609$. En particular es imposible cubrir el intervalo en estos casos con los tamaños anteriores. La primera opción tolera una cantidad de cambios de índice que crece como una potencia. En [rigidez](rigidez_anclas.md) basta una sola dirección del control de parejas y se permite un número acotado de cambios.

## 2. El grafo de marcas en una fila

Sea $q$ un primo, y fijemos un conjunto $P_q$ de primos $p<q$ con $pq\le n$. Una marca es un punto $t_i\in R_q$ que pertenece a algún $R_p$, $p\in P_q$. Numeramos en orden todos los puntos de $R_q$, incluidos los que no están marcados, de modo que $t_j-t_i=(j-i)q$. En cada marca se puede escoger una etiqueta testigo y un encuentro nuevo $y\in A_p\cap A_q$ a distancia $\le L(p,q)$. Las etiquetas en $P_q$ son menores que $\sqrt n$, así que su producto dos a dos es inferior a $n$.

Si dos marcas distintas acaban en $y$, sus testigos $p,r$ son distintos en todos los casos que usamos. Para el mismo testigo las marcas distan al menos $pq$ y $2L(p,q)<pq$. Ordenemos los testigos de modo que $p<r$ y llamemos $t_i$ a la marca de $p$, $t_j$ a la de $r$, sin exigir $i<j$. La obligación recíproca da $u\in R_p\cap R_r$ con $|u-y|\le L(p,r)$. Por tanto, para $d=j-i$ y $k=(t_i-u)/p$ se tiene
$$
 0<|d|\le (L(p,q)+L(r,q))/q,\qquad
 |k|\le (L(p,q)+L(p,r))/p,\qquad
 r\mid dq+kp.\tag{3}
$$
Ponemos una arista entre dos índices marcados si existen testigos $p<r$ en ese orden o en el opuesto y un $k$ que satisfacen (3). Las aristas son condiciones necesarias para una fusión. En nuestras aplicaciones $|d|<p$, por lo que $dq+kp\ne0$ ya que $p\ne q$. Su valor absoluto es polinómico en $n$, luego tiene $O(1)$ divisores primos mayores que $n^c$.

Si $M_q$ es el número de marcas y $\nu_q$ la cardinalidad de un emparejamiento máximo del grafo, quedan al menos $M_q-2\nu_q$ marcas independientes al eliminar sus extremos. Sus lugares nuevos son todos distintos en esa fila. En cada uno hay una etiqueta menor que $q$, por lo que el acierto de $q$ cuenta para la redundancia. Esto permite sumar sobre las filas sin contar dos veces el mismo acierto,
$$
 W_A\ge\sum_q(M_q-2\nu_q).\tag{4}
$$
Se puede usar alternativamente el número de aristas en vez de $2\nu_q$ retirando un extremo por arista.

## 3. Conservación determinista

En la primera tolerancia de §1 se tiene $|d|\le2B$ y $|k|\le2Bq/p$. Tomamos $q\le Y\le\sqrt n$ y todos los testigos menores. Fijados $p,d,k$, la divisibilidad deja $O(1)$ opciones de $r$. Con $p,r,q,d$ fijos hay a lo sumo un $t_i$ posible porque dos soluciones diferentes tendrían diferencia divisible por $prq>n$. Así el número de aristas por fila está acotado por
$$ O\left(\sum_{n^c<p<q}B^2 q/p\right)=O(B^2 q).$$
Al sumar sobre primos $q\le Y$ y usar $\sum_{q\le Y} q\ll Y^2/\log n$ para $Y>n^c$ se obtiene (1), ya que $\sum_q M_q=W_R(Y)$. Para $Y\le n^c$ la afirmación es inmediata.

En particular, para cualquier $0\le b<0.12$ fijo y $B=n^b$ se elige $c<v<0.48-b$ y $Y=n^v$. La prueba de [redundancia](../ronda6/redundancia.md) emplea una primera franja diádica y una familia de masa separada de cero bajo la raíz. Se puede tomar esta última entre $n^{(c+v)/2}$ y $n^v$. Así $W_R(Y)\gg_b n^{0.96}/\sqrt{\log n}$ y el error en (1) es de orden estrictamente inferior. Esto transfiere el mismo límite inferior a $W_A$. En el extremo $b=0.12$ tomamos $Y=2n^c$ y usamos $\sum_{n^c<p\le2n^c}1/p\ll1/\log n$ en la cuenta de aristas. El error pasa a ser $O(n^{0.96}/(\log n)^2)$, inferior a la cota $\gg n^{0.96}/(\log n)^{3/2}$ de [determinantelocal](../ronda5/determinantelocal.md).

## 4. Fases típicas

Escribimos $x=\log_n q$ y $N=|R_q|=n/q+O(1)$. Fijamos el residuo de $q$ arbitrariamente y usamos fases independientes uniformes en el conjunto de testigos. Para cada posición de la fila, la probabilidad de marca es $1-\prod_{p\in P_q}(1-1/p)$. Si $P_q$ tiene exponentes entre $a$ y $v$ en un compacto de $(0,1)$, la probabilidad es $1-a/v+o(1)$ por Mertens, uniformemente en los extremos, incluyendo intervalos muy cortos. Los redondeos y la exclusión de $q$ cuestan $o(1)$.

Para cada $i$ y desplazamiento $d$, los sucesos $t_i\in R_p$ y $t_{i+d}\in R_r$ tienen probabilidad conjunta $1/(pr)$ si existen ambos índices y $p\ne r$. La condición (3) sobre $p,r,d,k$ es independiente de las fases.

### Tolerancia proporcional a la etiqueta mayor

Sea $B=n^b$ con $0.18\le b<0.25$. Para $2b<x<2(1-b)/3$ tomamos
$$
 a=x/2+b,\qquad v=\min(x,1-x),\qquad P_q=\{p:n^a<p\le n^v,\ p<q\}.
$$
Siempre $a\ge c$, $v\le1/2$ y $|d|\le 2B<p$ para $n$ grande. El número esperado de aristas dividido por $N$ está acotado por
$$
 \ll \sum_{p\in P_q}\frac1p B\frac{Bq}p\frac1{n^a}
 \ll \frac{B^2 q}{n^{2a}\log n}
 =\frac1{\log n},\tag{5}
$$
por la cota de divisores en (3) y $\sum_{p>n^a}p^{-2}\ll1/(n^a\log n)$ sobre primos. Basta aleatorizar las fases hasta la raíz y por encima de $n^{2b}$.

### Tolerancia proporcional al producto

Sea $\delta=n^{-\sigma}$ y $c/2<\sigma\le1/4$. Tomamos $n^c<q\le n^{2\sigma}/(\log n)^2$ y $P_q=\{p:n^c<p<q\}$. En (3), $|d|\le 2\delta r<p$ porque $2\sigma-\sigma=\sigma<c$. Se tiene $|k|\le2\delta q$. Para $Q<r\le2Q$ hay $O(\delta Q)$ valores de $d$ y cada $p,d,k$ deja $O(1)$ opciones de $r$. La media del número de aristas dividida por $N$ es
$$
 \ll \sum_{Q}\sum_{p\in P_q}\frac1p\,\delta Q\cdot\delta q\cdot Q^{-1}
 \ll (\log n)\delta^2 q\ll1/\log n.\tag{6}
$$
La primera suma es diádica. Se usan fases independientes hasta $n^{2\sigma}$.

### Concentración uniforme por emparejamientos

El número de aristas no tiene por qué ser estable al cambiar una fase. En cambio, al variar la de $p$, lo único que se modifica en el grafo se apoya en los índices donde acierta el testigo antiguo o el nuevo. Son a lo sumo $2\lceil N/p\rceil\ll N/p$ porque $pq\le n$. El número de marcas y la cardinalidad del emparejamiento máximo varían a lo sumo en esa cantidad. Para esto último se eliminan esos vértices en ambos grafos, dejando el mismo grafo, y se pierde a lo sumo una arista del emparejamiento por vértice eliminado.

La suma de los cuadrados de las sensibilidades de cada estadístico normalizado por $N$ está acotada por $O(n^{-c}/\log n)$. La desigualdad de McDiarmid con tolerancia $1/\log n$ permite tomar una unión sobre todos los primos $q$ y todos sus posibles residuos, con probabilidad total de fallo $\exp(-\Omega(n^c/\log n))$. Es irrelevante que $q$ pertenezca a la franja aleatoria porque nunca es un testigo de su propia fila. Como $\nu_q$ no excede el número de aristas, (5) y (6) implican $2\nu_q=o(N)$ uniformemente. Así (4) se puede integrar por Mertens con pesos $dx/x$. El factor logarítmico que acorta la segunda familia de filas solo quita masa $o(1)$.

## 5. Integrales

En el primer caso, con $z=2(1-b)/3$,
$$
\begin{aligned}
 W_A/n &\ge \int_{2b}^{z}\left(1-\frac{x/2+b}{\min(x,1-x)}\right)\frac{dx}{x}-o(1) \\
 &=\tfrac12\log(1/(4b))+2b-\tfrac12+(1-b)\log(2z)
   +(\tfrac12+b)\log(2(1-z))-o(1).
\end{aligned}
$$
En el segundo caso
$$
 W_A/n\ge\int_c^{2\sigma}(1-c/x)\frac{dx}{x}-o(1)
 =\log(2\sigma/c)+c/(2\sigma)-1-o(1).
$$
El [certificado racional](verificar_fusiones.py) encierra los logaritmos por la serie de la tangente hiperbólica inversa con resto geométrico y demuestra los cuatro márgenes estrictos.

La primera prueba se adapta sin cambios esenciales a $c_n\to1/e$ para cada $b<1/4$ fijo. Basta aumentar $b$ si hace falta hasta tener $2b>1/e$. La integral es entonces estrictamente positiva. La segunda se adapta para $\sigma>1/(2e)$, disminuyendo $\sigma$ si excede $1/4$. En ambos casos las fases aleatorias no permiten una redundancia $o(n)$. El argumento deja libres las elecciones excepcionales de fases, que incluyen las que se han de estudiar en el problema original.
