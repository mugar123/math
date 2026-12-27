# C y D · Una criba para las coincidencias que admiten un cofactor pequeño

Codex, filas, ronda 9. Argumentos escritos y controles aritméticos locales. El arbitraje inicial detectó un error de truncamiento en C, corregido en §3. La ampliación posterior se documenta en [Criba conjunta](simultanea/prueba.md). No hay demostración de L general ni de la imposibilidad de cubrir a 9/25.

## D. Resultado sin hipótesis de estructura en las clases

En el problema local, sean $L^{3/4}<q\le L^{99/100}$ los primos, con una clase por primo y $V$ la unión en $[1,L]$. Una fila es la progresión de las posiciones de una clase. Se permite partir cada fila en progresiones aritméticas disjuntas, llamadas bloques, de longitudes
$$ M\ge \exp((\log\log L)^4). $$
El bloque puede ser la fila completa. Numeramos sus puntos por $0\le t<M$ en su orden. Para cada bloque elegimos una función afín entera $H(t)=At+B$, no idénticamente nula. Tanto las particiones como los coeficientes pueden elegirse conociendo todos los residuos.

Llamaremos predicha una incidencia de $q$ en una posición $x$ del bloque si **existe otro primo incidente** $r$ en $x$ tal que
$$ |H(t)|=r m,\qquad 1\le m\le M^\beta,\quad m\text{ entero}. $$
Sea $U_x$ el número de incidencias no predichas en $x$. Con $\beta=6/25$ se tiene para L suficientemente grande
$$ \frac{|V|}{L}+\frac1L\sum_x(U_x-1)_+>0.12524. \tag{1}$$
En particular, en una violación de L son necesarias más de $0.00024 L$ incidencias no predichas en exceso de la primera por posición, **simultáneamente contra toda elección de los predictores**. Si hubiera una partición y unos predictores para los cuales en cada posición quedara a lo sumo una incidencia sin predecir, se obtendría L en esa familia de clases. Se puede fijar la etiqueta mayor como la única exenta y exigir que las restantes se predigan por etiquetas mayores. El resultado permite decidir la exención a posteriori y cualquier testigo distinto de la propia etiqueta.

Cada bloque de longitud M admite también un número fijo J de rectas con exponentes $0<\beta_j<1$ fijos. En la prueba se suma el coste de todas las rectas. En particular la misma conclusión vale si $\prod_j(1-\beta_j)\ge19/25$. No hace falta ninguna hipótesis de independencia.

## D global. Ciclos en una posición

Supongamos que los primos $n^{9/25}<p\le n$, con una clase por primo, cubren $[1,n]$. En cada posición $x$ formamos el grafo con los $d_x$ primos incidentes y todas las aristas $p<q$ de producto $pq\le n^{999/1000}$. Para cada pareja tomamos ahora como fila las posiciones de intersección, de paso $pq$. Repetimos la partición y la elección de las rectas por bloque con n en vez de L. Hay al menos $\lfloor n^{1/1000}\rfloor$ puntos en cada fila. Borramos de su grafo la arista de una posición si hay un primo incidente $r\notin\{p,q\}$ tal que $|H(t)|=rm$ con $1\le m\le M^\beta$. Los predictores entre parejas distintas no necesitan concordar.

En los grafos después de los borrados, el resultado que corresponde a cada fila de la tabla es obligatorio para n suficientemente grande. Se suma sobre posiciones. El rango de ciclos es el número de aristas fuera de un bosque generador. El núcleo de grado mínimo h se obtiene podando vértices de grado menor que h hasta que no queden tales vértices.

| $\beta$ | Cantidad sumada | Cota inferior estricta |
|---|---|---|
| $8/25$ | rango de ciclos | $0.0007 n$ |
| $6/25$ | rango de ciclos | $0.022 n$ |
| $6/25$ | aristas en el núcleo de grado mínimo 3 | $0.0007 n$ |
| $1/8$ | aristas en el núcleo de grado mínimo 4 | $0.0066 n$ |
| $1/20$ | aristas en el núcleo de grado mínimo 5 | $0.001 n$ |

Son ciclos de etiquetas **en una misma posición**. El mapa C de cambios de parejas entre posiciones distintas pide otro objeto. Tampoco se garantiza que el número de posiciones con ciclos sea lineal.

## 1. Lema de criba y promedios uniformes

En lo que sigue $g(d)=d/\varphi(d)$ para $d\ge1$. Usamos un intervalo de N enteros consecutivos y una forma $D j+B$ con $D\ne0$. El número de j para los que la forma no es divisible por ningún primo $p\le\sqrt N$ que no divida a D es a lo sumo
$$ (2+o(1)) g(|D|)N/\log N. \tag{2} $$
El $o(1)$ es uniforme. Damos una prueba para fijar la constante. Sea S el conjunto contado y $z=\sqrt N/(\log N)^2$. Para cada d libre de cuadrados, $d\le z$, $(d,D)=1$, tomamos todas las frecuencias reducidas de denominador d, incluida 0 para $d=1$. Si c es la raíz de la forma módulo d, entonces $(j-c,d)=1$ para $j\in S$. Por el producto de sumas geométricas sobre los primos de d,
$$ \sum_{a\bmod d,(a,d)=1}e(a(j-c)/d)=\mu(d),\qquad e(y)=\exp(2\pi i y). $$
Cauchy da una contribución al menos $|S|^2/\varphi(d)$ al sumar los cuadrados de $\sum_{j\in S}e(aj/d)$ en las frecuencias de denominador d. La suma sobre d de $1/\varphi(d)$ es al menos $\log z/g(|D|)$. En efecto, sin la restricción de coprimalidad agrupar $1/m$ para $m\le z$ por el radical d da como máximo $1/\varphi(d)$ en cada grupo. Al imponer la restricción se pierde a lo sumo el factor $\prod_{p\mid D}(1+1/(p-1))=g(|D|)$ por descomposición del radical.

Por otra parte, las frecuencias distan entre sí al menos $z^{-2}$ en el círculo. La matriz de Gram de sus exponenciales restringidas al intervalo tiene diagonal N y suma de módulos fuera de la diagonal por fila $O(z^2\log(2z))$ por la serie geométrica y la separación. Esto acota la norma del operador de Gram por $N+o(N)$ y, por tanto, la suma de cuadrados sobre frecuencias por $(N+o(N))|S|$. Dividiendo se obtiene (2).

Sea ahora X grande, $d\le X^C$, C fijo, y $\log M\ge(\log\log X)^4$. Para $0\le u\le1$,
$$ \frac{g(d)}{\log M}\sum_{m\le M^u,(m,d)=1}\frac1m=u+o(1). \tag{3} $$
Por inclusión-exclusión, al reemplazar la suma armónica de los múltiplos de $a\mid d$ hasta $M^u$ por $(u\log M)/a$, el error es $O((1+\log a)/a)$ incluso para $a>M^u$. Sumando sobre los divisores libres de cuadrados el error antes de normalizar es
$$ O\left(g(d)\left(1+\sum_{p\mid d}(\log p)/p\right)\right). $$
Por Mertens, los primos hasta $\log X$ aportan $g$ a lo sumo $O(\log\log X)$ y suma logarítmica $O(\log\log X)$. Para los mayores, $\sum_{p\mid d}\log p\le C\log X$ limita la suma a $O(1)$ y el factor en g a $O(1)$. Así el error normalizado es $O((\log\log X)^3/\log M)=o(1)$. La estimación es uniforme. Por aproximación escalonada (3) sirve también para integrar funciones continuas fijas de $\log m/\log M$.

## 2. Cota de predicción por bloque

En ambas aplicaciones X es L o n y $r>M$ para X grande. En efecto las longitudes de filas son a lo sumo $L^{1/4}+1$ o $n^{7/25}+1$, mientras los primos superan $L^{3/4}$ o $n^{9/25}$. Un r puede acertar como mucho una vez en la fila. El paso original es coprimo con r y hay menos de r términos. Esto se conserva en cualquier bloque.

Afirmamos que en un bloque hay a lo sumo
$$ (2\log(1/(1-\beta))+o(1)) M \tag{4} $$
incidencias predichas. Con menos de dos aciertos es inmediato. Con dos aciertos, $|A|\le 2 X M^\beta$ y $|B|\le 3 X M^{1+\beta}$. Asignamos un solo testigo r por acierto. Descartamos los r que dividen el contenido $c=\gcd(A,B)>0$. Hay $O(1)$ de ellos por el límite de altura y la cota inferior de r. Si $A=0$ hemos terminado. En caso contrario, dividimos la forma por c. En los aciertos restantes c divide m y basta estudiar la forma primitiva $D t+E$ con $D=A/c$ y cofactor $m'\le M^\beta$. Para cada cofactor, necesariamente $(m',D)=1$. La divisibilidad de la forma por $m'$ determina una clase de t módulo $m'$. En ella la forma dividida por $m'$ tiene pendiente D y recorre $N=M/m'+O(1)$ valores consecutivos en el índice. Su módulo debe ser un primo $r>M$, de modo que (2) se aplica sin factor dos adicional por el signo. Como $N\gg M^{1-\beta}$, sumando (2) y usando (3) se obtiene
$$ (2+o(1)) M\int_0^\beta\frac{du}{1-u}+o(M). $$
Todos los errores son uniformes, por lo cual se pueden sumar sobre cualquier partición. La unión de las predicciones de J funciones se acota por suma.

En el caso local hay $(\log(33/25)+o(1))L$ incidencias por Mertens, con error de redondeo $O(L^{0.99})$. La suma $\sum U_x$ es a lo sumo $|V|+\sum(U_x-1)_+$. Por (4) el coeficiente inferior es $\log(33/25)(1-2\log(25/19))>0.12524$, lo que prueba (1).

En el caso global la suma de los números de aristas antes del borrado es $(I+o(1))n$, donde, con $z=999/1000$,
$$ I=\int_{9/25}^{z/2}\log((z-x)/x)\,dx/x. $$
En efecto el resto chino da $n/(pq)+O(1)$ y hay $O(n^z)=o(n)$ parejas por unicidad de la factorización. La fórmula integral se obtiene por Mertens, aproximando el triángulo por rectángulos y quitando la diagonal de masa $o(1)$. Con $a=(18/25)/z$ y $l=\log(1/a)$, al sustituir $u=2x/z$ e imponer $\log((2-u)/u)\ge2(1-u)+2(1-u)^3/3$ obtenemos
$$ I\ge2(l-1+a)+\frac23\left(l-3(1-a)+\frac32(1-a^2)-(1-a^3)/3\right)>0.097758. $$
Tras el borrado, la suma de aristas $\sum E_x$ es al menos $((1+2\log(1-\beta))I+o(1))n$. Por la cobertura, $\sum(d_x-1)=(\log(25/9)-1+o(1))n$. El rango de ciclos es al menos $E_x-(d_x-1)$. Al podar para obtener grado mínimo $k+1$ se pierden a lo sumo $k(d_x-1)$ aristas, porque al retirar el último vértice ya no quedan aristas. Con k de 1 a 4 estas desigualdades dan la tabla, cuyos márgenes racionales se verifican en verificar.py. La hipótesis de cobertura solo interviene al calcular la suma de $d_x-1$. Si hay U huecos se usa $(d_x-1)_+$ y se descuenta $kU$ de la cota del núcleo, manteniendo el margen asintótico estricto correspondiente.

## 3. C. Centros racionales hasta altura $L^{2.38}$

Para una constante fija $C\ge1$, supongamos que hay enteros a y $d\ge1$ coprimos, dependientes de L, con
$$ \max_{1\le x\le L}|d x-a|\le C L^{119/50}. $$
Sea S cualquier parte de la franja en la que $q\mid d b(q)-a$. Si los primos de la franja fuera de S tienen suma recíproca a lo sumo $1/20000$, entonces
$$ |V|>0.1251 L $$
para todo L suficientemente grande. La prueba distingue los triples por el tamaño de lo que queda al dividir el valor lineal por sus tres primos. La cota elemental de grado dos solo alcanza el exponente $9/4$ sin este paso.

Omitimos el posible cero de $d x-a$ con coste $o(L)$ en incidencias. Sea $T$ el número de posiciones restantes con tres etiquetas de S. Cuatro son imposibles por altura. Por tanto
$$ 2|V|\ge L\sum_{q\in S}1/q-T-o(L). \tag{5} $$
En un triple $q_1,q_2,q_3$, escribimos $u_i=\log q_i/\log L-3/4$, $m=|d x-a|/(q_1q_2q_3)$, $t=\log(m/C)/\log L$ y $\rho=13/100$. Tenemos $\sum u_i+t\le\rho$ y $t<\rho$. La suma de los tres pesos
$$ w(u_i,t)=(2/3-u_i/(\rho-t))_+ $$
es al menos uno, pues al quitar las partes positivas la suma es $2-\sum_i u_i/(\rho-t)\ge1$. Se conserva el signo de t incluso para $m<C$.

**Corrección tras el arbitraje del 25 de diciembre.** Antes se usaba $\max(0,t)$. Para $C=2,L=10^6,d=1$, los primos 60013, 60017, 60029 tienen producto $Q=216212465466409$. Tomando $a=1-Q$ se cumple $L^{119/50}<Q<Q+L-1\le2L^{119/50}$. En $x=1$ se tiene $m=1$. Los pesos truncados son los tres positivos, pero suman menos de uno porque $\sum_i u_i>\rho$. El árbitro identificó este contraejemplo en arbitrajeL/arbitraje.md. Lo reproduje y restauré t con signo en el mismo objeto. La desigualdad puntual corregida basta para conservar la conclusión. El control T en verificar.py prueba además $m=C$ y $m>C$.

Para q fijo, con parámetro u, y m fijo, el entero $d x-a$ es múltiplo de $qm$. Se exige $(qm,d)=1$. Tras dividir, la forma lineal en el índice de esa clase tiene pendiente d y $N=L/(qm)+O(1)\gg_C L^{0.12}$ términos, pues $u+t\le\rho$. Su valor absoluto en un triple es producto de dos primos mayores que $L^{3/4}$. Aplicamos (2) y sumamos con el peso w. Por (3) con $M=X=L$ y por Mertens en q, extendiendo la suma superior a toda la franja,
$$ \frac{T}{L}\le \int_0^\rho\int_0^{2(\rho-t)/3}
\frac{2(2/3-u/(\rho-t))}{(3/4+u)(1/4-t-u)}\,du\,dt+o(1). \tag{6} $$
En efecto $d=O_C(L^{1.38})$ por la diferencia entre extremos, y el factor $g(d)$ de la criba se cancela en (3). Para $m<C$ hay $O_C(1)$ valores y la suma normalizada cuesta $O_C(g(d)/\log L)=o(1)$ por (3) y su prueba. El denominador de criba satisface $\log N/\log L=1/4-u-t+O_C(1/\log L)$, con $1/4-u-t\ge0.12$. En los restantes m el desplazamiento $\log C/\log L$ no cambia la medida límite. El integrando ponderado tiene cota fija y la única discontinuidad problemática al extender el peso por cero está en el vértice $(0,\rho)$, de área nula. Se justifica la integral aproximando por rectángulos, con la región próxima al vértice separada.

Para certificar la constante, sustituimos $1/(3/4+u)$ por $4/3$, $t=\rho(1-z)$ y $u=(2/3)\rho z y$. La mayorante en (6) sin el error es
$$ \frac{128\rho^2}{27}\int_0^1\int_0^1
\frac{z(1-y)}{1-4\rho(1-z+(2/3)zy)}\,dy\,dz. $$
Al desarrollar la serie geométrica, el coeficiente de $(4\rho)^k$ en la integral es
$$ \frac1{(k+1)(k+2)}\sum_{j=0}^k\frac{(2/3)^j}{j+2}, $$
por el binomio y las integrales de $z^{j+1}(1-z)^{k-j}$ e $y^j(1-y)$. El resto desde $k=18$ se acota por $(4\rho)^{18}/(4(1-4\rho))$. Con ello $T/L\le0.027348+o(1)$. Como $\log(33/25)>0.277631$, (5) da la conclusión.

Una elección general de clases sí admite un centro entero por el resto chino, pero el tamaño que este garantiza supera el de la hipótesis. D exige predicciones simultáneas para pasar de una condición necesaria a una contradicción. Ningún argumento aquí proporciona esas predicciones para las clases arbitrarias.
