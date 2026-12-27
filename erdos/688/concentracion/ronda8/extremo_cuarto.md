# La igualdad en el corte de un cuarto

La conclusión de [cuarto_extremos](cuarto_extremos.md) se extiende a $\delta=1/4$. La diferencia es que para empezar se agrupan las obligaciones $p m$ sobre todos los primos desplazados $p$ de un tramo fijo. En la factorización bilineal se coloca $p$ de antemano en el primer factor, antes de llegar al primo de cruce. Así no se pierde el factor $p^{1/2}$ en el nivel. El desplazamiento $+r$ de las funciones de criba compensa la pérdida restante.

## 1. Distribución de las obligaciones agrupadas

Tomemos $X=n/3$, $L=\log n$, $y=n^{1/u}$ y las demás convenciones de [dos_extremos](dos_extremos.md). Para cualquier subconjunto $\mathcal P$ de los primos entre $y$ (excluido) y $n^{1/4}$, sea
$$
 \mathcal B=\{p m\le X:p\in\mathcal P,\ m\ge1\text{ liso hasta }y\}.
$$
Cada elemento tiene una única factorización de este tipo. Si $D=\sqrt n/y^{3/4}$,
$$
 \sum_{\substack{1<d\le D\\d\text{ libre de cuadrados}\\l\mid d,\ l\text{ primo}\Rightarrow l>y}}
 \max_{(a,d)=1}\left|\#\{b'\in\mathcal B:b'\equiv a\pmod d\}-|\mathcal B|/\varphi(d)\right|
 \ll_B nL^{-B}\tag{1}
$$
para cada $B>0$ fijo.

El término principal real de ortogonalidad es $\#\{b'\in\mathcal B:(b',d)=1\}/\varphi(d)$. La sustitución cuesta en total
$$
 \ll n\sum_{p\in\mathcal P}\frac1p\sum_{p\mid d,\ d\le D}\frac1{\varphi(d)}
 \ll nL\sum_{p>y}\frac1{p(p-1)}\ll nL/y
$$
con $d$ libre de cuadrados. Para el resto escribimos $d=r e$ con $r>y$ conductor y $(r,e)=1$. Antes de tomar los valores absolutos de las sumas se conserva la restricción $(p,e)=1$ para el factor $p$ de $b'=p m$, pues el carácter primitivo no detecta esos factores. Los factores de $r$ sí se detectan automáticamente por anulación del carácter. Agrupamos primero por $e$ y por $Q<r\le2Q$. Basta acotar la suma de módulos sobre los caracteres primitivos con factor $O(1/Q)$, uniformemente en la restricción anterior. Se amplía la suma a todos los conductores libres de cuadrados de la franja después de tomar módulos y se paga al final $\sum_{e\le D}1/\varphi(e)\ll L$.

Aplicamos la criba grande (2) de cuarto_extremos. Hasta $X^{0,9}$ basta directamente el indicador de la subfamilia coprima con $e$, con coste $O(X^{0,9}+Q X^{0,45})$ por franja. Para $b'>X^{0,9}$ escribimos $b'=h j k$, donde empezamos por $p$ y anexamos los factores de $m$ en orden creciente hasta que $h j\ge\sqrt X$ por primera vez. Así $j\le y$ es primo, $\sqrt X/j\le h<\sqrt X$ y $h$ contiene el único factor de $\mathcal P$ coprimo con $e$, con los demás factores primos $\le j$. La condición exacta en $h$ es que sea producto de ese primo por un entero liso hasta $j$. Todos los factores de $k$ están en $[j,y]$. El corte existe pues $p<\sqrt X$. Las condiciones se separan y la única frontera restante es $X^{0,9}/j<h k\le X/j$. El cálculo por rectángulos de cuarto_extremos §1 es idéntico. En su último término el coste sumado sobre $j$ es $O(Q\sqrt{X y})$ salvo factores polilogarítmicos, y ahora
$$
 Q\sqrt{X y}\ll n y^{-1/4}.
$$
El resto tiene también ahorro superior a cualquier potencia logarítmica por $Q>y/2$ y porque ambos lados de las cajas son $\gg X^{0,4}/y$. Esto prueba (1) con el nivel indicado, sin suponer una versión uniforme en $\epsilon$ de la cota anterior.

## 2. Inicio de la criba y cierre

Tomemos una dirección desde el centro con al menos $n/3$ posiciones. Para las distancias $b'\in\mathcal B$ evitamos los residuos no nulos elegidos para los primos desplazados $S$ en esa dirección. Los demás primos hasta $n^{1/4}$ conservan el centro y no aciertan porque el único factor de $b'$ mayor que $y$ se tomará en $S$. Podemos agregar prohibiciones no nulas ficticias en los primos que faltan. Aplicamos la prueba de cuarto_extremos §2, ahora con (1) en el paso de distribución y
$$
 r=1/u,\qquad z=1/4,\qquad H=1/2-3/(4u),\qquad (H+r)/z=2+1/u .
$$
La función $f(s)$ es un múltiplo positivo de $\log(s-1)/s$ en $[2,3]$ por su definición, luego $(r/z) f(2+1/u)\gg u^{-2}$. La pérdida de discretización $O(u^2/L)$ es de orden menor. Por tanto quedan
$$
 \gg |\mathcal B|/u^2-O_B(nL^{-B})
$$
obligaciones para los finales. El término de error es aditivo y no requiere una cota inferior previa del tamaño de $\mathcal B$.

Fijado cualquier $0<r_0<1/4$ tomamos $\mathcal P=S\cap(n^{r_0},n^{1/4}]$. Por Hildebrand y dos_extremos (4), para todo $p\in\mathcal P$ se cumple
$$
 \Psi(X/p,y)\gg_\kappa (n/p)t^6/L
$$
pues $X/p\ge n^{3/4}/3$ y $p>y^6$ para $n$ grande. Con el presupuesto (4) de cuarto_extremos, que usa Bombieri–Vinogradov solo hasta $n^{1/4}$, se deduce
$$
 \sum_{p\in\mathcal P}\frac1p\ll_{\kappa,A}u^2(1+t\log u)/t^6=o(1/t).
$$

Para terminar basta elegir, por ejemplo, $r_0=1/1000$. En la demostración elemental de dos_extremos §§3–5 se criban primero los desplazados hasta $n^{r_0}$ para productos de hasta tres de esos primos. Los desplazados mayores se restan por la cota de unión y cuarto_extremos (1) con $X'=n/(3d)\gg n^{1-3r_0}$ y $\epsilon=1/10$, con coste $o(1/t)\Psi(X',y)+O_B(X'L^{-B})$ uniforme. Es de orden menor que la cota de supervivencia $\gg e^{-M}\Psi(X',y)$ pues $e^{-M}\gg 1/u$ y $u=o(t)$. Así (5) de dos_extremos vale con la masa pequeña en el paréntesis. En (6) se cuenta todo $S$ y la diferencia entre las dos masas es $o(1/t)$. Se deduce primero que la masa pequeña es menor que uno por el ensayo de tres primos, y luego $T=O(1)$ por el de dos. La estimación (7) allí se necesita solo para la masa de los mayores que $y^2$. Para $p\le n^{r_0}$ se conserva su demostración y para los restantes la cota anterior $O(u^2(1+t\log u)/t^6)$ es incluso $o(1/t^2)$. En el último paso ponderado todos los productos $d$ usados son $n^{o(1)}$, de modo que cuarto_extremos (1) basta para las exclusiones de clases de todo $S$. El límite $\kappa e^T\le C+A T+o(1)$ queda intacto.

Esta extensión llega a la igualdad $1/4$ con una pérdida polinómica en $u$ y no alcanza ningún exponente fijo mayor. Para este último propósito el argumento de inicio necesitaría salvar una diferencia fija de exponentes en el nivel o en el umbral de criba.
