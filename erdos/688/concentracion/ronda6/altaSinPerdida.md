# Presión de cuádruplas en el exponente límite con una ganancia logarítmica

Usamos [crucesOptimo](crucesOptimo.md), [momentobanda](momentobanda.md), [presionalta](presionalta.md) y [r6_cuadros](r6_cuadros.md). La mejora afecta al segundo momento de los primos altos. La consecuencia para el corte $9/25$ permite recortar posiciones en el exponente límite multiplicado por una potencia positiva del logaritmo.

## 1. Segundo momento de los primos altos

Sea $L=\log n$. Para $\sqrt n\le Q\le n^{0.65}$ consideremos una familia arbitraria de primos de $(Q,2Q]$ con clases arbitrarias y su grado $d$. Escribimos
$$
 h=d1_{d>\sqrt{n/L}},\qquad g=d-h.
$$
Entonces
$$
 \boxed{\sum h\ll Q/L,\qquad
 \sum g^2\ll n/L+Q\sqrt n/L^{3/2}.}\tag{1}
$$
La cola se prueba como en presionalta §1, usando que $(n/L)/(Q/L)\to\infty$. La estimación de la parte baja se puede probar completando primero todas las clases de la franja. Los puntos en que el grado inicial no supera el umbral pero el completado sí cuestan en el segundo momento a lo sumo $\sqrt{n/L}$ veces la primera cota para la familia completada. Suponemos, pues, $s\asymp Q/L$ primos.

Si $Q\le\sqrt{nL}$, dos clases de primos distintos se cortan a lo sumo una vez, y $\sum d^2\ll n/L+s^2\ll n/L$. Para $Q>\sqrt{nL}$, sea $K=\lfloor n/(2Q)\rfloor$. Cada fila tiene de $K$ a $2K+2$ posiciones y $K/Q=o(1)$ uniformemente. Para cada $q$ de la franja escribimos $M_q$ para el número de otros primos $r$ que aciertan en la fila $q$ en una posición de grado a lo sumo $\sqrt{n/L}$. Tenemos
$$
 \sum_{d\le\sqrt{n/L}} d(d-1)=\sum_q M_q.
$$
Para todo umbral entero $B$ con $C\sqrt{n/L}\le B\le s$ se satisface
$$
 \#\{q:M_q\ge B\}\ll K(s/B)^2.\tag{2}
$$
Esto es la prueba de crucesOptimo con un primo de fila en vez del par y una sola ventana por módulo. Precisamos los cambios para garantizar uniformidad en este borde. Se levantan los primeros $K$ puntos de cada fila a columnas $(q,z_q+jq)$ con $z_q$ primer punto. Se marcan $B$ impactos de otros primos y las pendientes están entre $-3K$ y $3K$ con $6K+1<Q$ para $n$ grande, condición suficiente para toda la prueba de las pendientes. Cada punto marcado tiene $\le B/4$ etiquetas si $C\ge4$. Las alturas son $O(n)$ y los primos están entre $\sqrt n$ y $2n^{0.65}$, con $K\ge n^{0.34}$. Así las constantes para los divisores, el determinante y el corte de grado de Binyamini–Cluckers–Novikov son uniformes. La única propiedad de los módulos necesaria además de las pendientes es la unicidad del impacto de cada primo ajeno a la fila, que se cumple por $qr>n$. Finalmente $sK\asymp n/L$, de modo que basta fijar $C$ grande en (2).

Sumando los valores menores que $C\sqrt{n/L}$ trivialmente y la cola (2) por integración o franjas geométricas,
$$
 \sum_q M_q\ll s\sqrt{n/L}+Ks^2/\sqrt{n/L}
 \ll Q\sqrt n/L^{3/2}.
$$
El término lineal $\sum d\ll n/L$ completa (1).

En particular, para cualquier familia de primos de $(\sqrt n,Y]$, $Y\le n^{0.65}$, escribimos $D=G+H$ sumando las partes de (1) por franjas diádicas. Resulta
$$
 \sum H\ll Y/L,\qquad
 \sum G^2\ll n+Y\sqrt n/L^{3/2}.\tag{3}
$$
En efecto, para franjas con $Q>\sqrt{nL}$ basta el segundo término de (1), sumando normas por Minkowski y una serie geométrica. Para las demás hay $O(1+\log L)$ franjas, cuyo coste conjunto es $O(n(1+\log L)^2/L)=o(n)$. Se admite incluir en $G$ los primos admisibles inferiores a la raíz porque su segundo momento es $O(n)$ por el resto chino.

## 2. Integración en los cruces

Fijemos parámetros $a,b,z$ de una fila de [r6_cuadros](r6_cuadros.md), o más generalmente $1/3<a<z-b$, $b\ge1/2$, $z\le1$, $z-b<1/2$, $z-a\le0.65$. Sea $A(m)$ el número de pares bajo-alto que aciertan en $m$ con $p>n^a$, $q>n^b$, $pq\le n^z$. Entonces para todo $E\subseteq[1,n]$ se cumple
$$
 \boxed{\sum_{m\in E} A(m)\ll
 \frac{n^z}L+
 |E|^{1/6}n^{5/12+z/2}L^{-7/12}.}\tag{4}
$$
Partimos los bajos en $(P,2P]$ para $P=2^j n^a<n^{z-b}$. Los altos correspondientes son a lo sumo $Y=n^z/P$. Para los grados bajos $d=g+h$ se tiene por momentobanda en una sola franja y dos divisores por diferencia
$$
 \sum g^3\ll\sqrt n P^{3/2}/L^{5/2},\qquad \sum h\ll P/L .
$$
En efecto se toma el umbral de grado $\sqrt{\pi_P\lceil n/P^2\rceil}$ con $\pi_P$ el cardinal de la franja completa. El cuadrado de este umbral excede ampliamente $\pi_P$ por la separación respecto a la raíz. El recuento por Cauchy de presionalta con dos divisores por diferencia da la cota de la cola en norma uno. Todas las constantes son uniformes al variar los exponentes en el compacto dado.

En cada franja los términos con alguna cola cuestan $O(PY/L^2)$ por las cotas triviales de los dos grados $O(P/L),O(Y/L)$ y las colas de norma uno. Se suman en $O(L)$ franjas. Para el resto, por Hölder y (3)
$$
 \sum_E gG
 \ll |E|^{1/6} n^{1/6}P^{1/2}L^{-5/6}
 \left(\sqrt n+Y^{1/2}n^{1/4}L^{-3/4}\right).
$$
El primer término se suma geométricamente en $P$ y cuesta $O(|E|^{1/6}n^{2/3+(z-b)/2} L^{-5/6})$, absorbido por (4) porque $b\ge1/2$. El segundo coste por franja es $O(|E|^{1/6}n^{5/12+z/2}L^{-19/12})$ y al sumar resulta (4).

## 3. Consecuencias

En particular si $|E|=o(n^{7/2-3z}L^{7/2})$ la contribución es $o(n)$. Más cuantitativamente, para cualquier margen fijo positivo se puede retirar por adelantado cualquier conjunto de $\le c_0 n^{7/2-3z}L^{7/2}$ posiciones con $c_0$ suficientemente pequeño según el margen, conservando al menos la mitad de la presión bruta. Así en las cuatro filas y con los huecos permitidos por r6_cuadros siguen existiendo $\gg n$ cuádruplas fuera del recorte, modificando solo las constantes del empaquetamiento si es preciso. El número de posiciones con al menos dos bajos y dos altos de cruces permitidos es
$$
 \gg n^{7/2-3z}(\log n)^{7/2}.
$$
Para usar las constantes de r6_cuadros sin modificarlas basta elegir $c_0$ tan pequeño que en (4) se pierda menos que el margen bruto mínimo de la fila menos $0.00002+0.00001$. Por ejemplo, la primera fila da $\gg n^{0.635}(\log n)^{7/2}$ posiciones cuando $U\le0.00002n$.

La misma prueba mejora el recorte de [presionalta, §2](presionalta.md) sustituyendo $z$ por $1/2+X$, e incluyendo los primos menores en (3). La estimación (4) por sí sola no excluye la concentración en una fracción evanescente de los sitios.
