# Densidad lineal para clases definidas por curvas

Codex, unión local, ronda 3. Prueba escrita. Conservamos las notaciones de [fases.md](fases.md). La conclusión es uniforme incluso con fase y curva variables con $L$.

**Teorema.** Sean $E,C,\eta>0$ fijos. Sea $\mathcal P$ cualquier subconjunto de los primos de $(L^{3/4},L^{0.99}]$ con $\sum_{q\in\mathcal P}1/q\ge\eta$. Para cada uno se elige una clase
$$b_q=\lfloor\theta q+f(q)\rfloor+e_q\pmod q,\qquad 0\le\theta<1,\quad |e_q|\le E.$$
Suponemos $f\in C^3([1,\infty))$, $|f(1)|\le C$, $0<f'\le C$, $f''\le0$ y
$$ (x f'(x))'\asymp f'(x),\qquad (-x^2f''(x))'\asymp f'(x),\tag{1}$$
con constantes de comparación entre $1/C$ y $C$. Entonces la unión de las clases en $[1,L]$ tiene tamaño $\gg_{E,C,\eta}L$.

Por ejemplo se puede tomar cualquier suma positiva de potencias $x^\gamma$ con exponentes en un compacto de $(0,1)$ y suma de coeficientes acotada. Las razones en (1) para cada término son $\gamma$ y $\gamma(1-\gamma)$. El coeficiente total puede tender a cero a cualquier velocidad. Los errores permitidos incluyen redondeos arbitrarios por primo.

## 1. Geometría de dos aciertos

Elegimos $0<\delta<10^{-4}$ suficientemente pequeño en función de $\eta$ para que al descartar los primos hasta $L^{3/4+100\delta}$ quede masa al menos $\eta/2$, por Mertens. Contaremos las parejas de aciertos en $L/2<x\le L$. El primer momento del grado es $\gg_\eta L$, luego por Cauchy basta acotar el número de parejas por $O(L)$. Todas las constantes implícitas pueden depender de $E,C,\eta,\delta$.

Una pareja de primos distintos $q,r$ que aciertan en $x$ da
$$x=(j+\theta)q+f(q)+O(1+E)=(k+\theta)r+f(r)+O(1+E).$$
Los índices enteros están entre $L^{0.01}/4$ y $2L^{1/4-100\delta}$. Son distintos por monotonía y podemos tomar $j>k$. Fijamos $j,k$ y ponemos
$$Q=L/j,\qquad R=L/k,\qquad F=(j+\theta)/(k+\theta),\quad H=R f'(R)(j-k)/j,\qquad H_*=\max(1,H).$$
En el intervalo $Q/4\le y\le2Q$ consideramos la única solución $z=z(y)>y$ de
$$(k+\theta)z+f(z)=(j+\theta)y+f(y).$$
En particular $z\asymp R$ y la condición para $q,r$ implica
$$Q/4\le q\le2Q,\qquad |r-z(q)|\le C_0/k\tag{2}$$
para una constante fija $C_0$. Cada solución determina a lo sumo un $x$ para los índices dados.

Poniendo $G(y)=f(z(y))-f(y)$ tenemos uniformemente
$$z(y)=Fy-G(y)/(k+\theta),\qquad G\asymp H,\quad G'\asymp H/Q,\quad -G''\asymp H/Q^2.\tag{3}$$
En efecto $z-y\asymp R(j-k)/j$ por la ecuación. En intervalos de razón acotada la derivada $f'$ es comparable a su valor inicial porque $0\le-xf''(x)\le f'(x)$. Para $z\ge2y$, integrando la primera condición (1) se obtiene además $f(z)-f(y)\ll z f'(z)$, con la cota inversa por monotonía. Así $G\asymp H$. Si $T(x)=f(x)-xf'(x)$, entonces $0\le T(z)-T(y)\le G$. La derivación implícita da
$$z'=\frac zy\left(1+\frac{T(z)-T(y)}{z(k+\theta+f'(z))}\right)=\frac zy(1+O(H/L)),\qquad z'\ge z/y.$$
Ahora $yG'=zf'(z)-yf'(y)+O(zf'(z)H/L)$ con error no negativo. La diferencia principal es comparable a $G$ por (1). Asimismo
$$y^2(k+\theta+f'(z))z''= y^2f''(y)-z^2 f''(z)(yz'/z)^2.$$
La diferencia sin el factor cuadrático es comparable a $G$ por (1), y el término adicional es no negativo y $O(zf'(z)H/L)=O(H)$. Esto prueba (3).

## 2. Curvatura grande

Se incluyen aquí los pares de índices con
$$H\ge Q/(k L^{20\delta}).$$
Trabajamos en un bloque $J\le j<2J$ con $k$ fijo, escribiendo $Q_0=L/J$. En todas las cotas del bloque se puede reemplazar $Q$ por $Q_0$ hasta constantes. Se tiene $J>k/2$ y, para $L$ grande,
$$k\le L^{1/4-90\delta},\quad Q_0\ge L^{3/4+90\delta},\quad
k\sqrt R/Q_0\ll L^{-1/8}.$$

Para $1\le a,b\le L^{\delta/100}$ contamos las soluciones enteras de (2) con $a\mid q,b\mid r$, sin imponer primalidad, y llamamos al resultado $N_{a,b}(j,k)$. Afirmamos que
$$\sum_{j\text{ del bloque, curvatura grande}}
\left|N_{a,b}(j,k)-\frac{(7Q/4)2C_0}{kab}\right|
\ll L^{-\delta/2} JQ_0/k.\tag{4}$$
Usamos la desigualdad de Erdős–Turán en $z(am)/b$ para $am$ en el intervalo de (2), con corte $M=\lceil k L^\delta\rceil$. El arco a considerar tiene longitud $2C_0/(bk)$. El error por índice es
$$\ll 1+Q_0/M+\sum_{1\le h\le M}\frac1h\left|\sum_m e(hz(am)/b)\right|.$$
Por (3), la estimación de van der Corput de segunda derivada da para cada suma
$$\ll \sqrt{hH/(bk)}+\frac{Q_0}a\sqrt{bk/(hH)}.$$
El primer sumando cuesta en total por índice $O(\sqrt{R L^\delta})$, suficiente. Para el segundo agrupamos los índices por $H_0\le H<2H_0$ diádico. Salvo si
$$\left\|\frac{ha(j+\theta)}{b(k+\theta)}\right\|
\le\frac1{bk}+C_1\frac{ha H_0}{bkQ_0},\tag{5}$$
la derivada de la fase es monótona y queda a distancia al menos $1/(bk)$ de los enteros, tomando $C_1$ suficientemente grande en función de (3). La estimación de Kusmin–Landau da $O(bk)$, cuyo coste $O(bk\log L)$ por índice es admisible.

El número de $j$ en el bloque que cumplen (5) es
$$\ll J\,\frac{ha}{k}(1+H_0/Q_0).$$
Para verlo, la expresión lineal tiene pendiente $\rho=ha/(b(k+\theta))$. Si el lado derecho es $V$, basta multiplicar $O(1+J\rho)$ por $O(1+V/\rho)$ cuando $V<1/2$. Como $J>k/2$ se tiene $1+J\rho\ll Jha/k$. Si $V\ge1/2$ la cota resulta trivial. Por tanto el coste del segundo sumando de van der Corput, sumado en $h,j$ dentro de ese bloque de $H$, dividido por $JQ_0/k$, es
$$\ll \sqrt{bkM/H_0}(1+H_0/Q_0)\ll
L^\delta(k/\sqrt{H_0}+k\sqrt{H_0}/Q_0).$$
Aquí $H_0\gg Q_0/(kL^{20\delta})$, $H_0\ll R$. Ambas contribuciones son $O(L^{-2\delta})$ por las cotas de los exponentes. Sumar los $O(\log L)$ bloques prueba (4).

Aplicamos la criba superior de Selberg al producto $qr$ en este conjunto de puntos enteros reunido sobre $j$. Para $d$ libre de cuadrados, la condición $d\mid qr$ se expande en $\le3^{\omega(d)}$ términos con $a,b\mid d$ usando $1_{p\mid q}+1_{p\mid r}-1_{p\mid q}1_{p\mid r}$ por primo. Por (4) la densidad principal es multiplicativa con valor $2/p-1/p^2$ en un primo. El peso total principal es $O(JQ_0/k)$. En la prueba de (4) de fases.md tomamos ahora $z_0=L^{\delta/1000}$ como límite de los divisores de Selberg. El mismo cálculo de la forma cuadrática da $G_{\rm criba}\gg(\log L)^2$ porque $1-2/p+1/p^2=(1-1/p)^2$. El coste agregado de los errores es
$$\ll z_0^4 L^{-\delta/2+o(1)}JQ_0/k,$$
ya que los mínimos comunes múltiplos son $\le z_0^2$, los coeficientes en módulo son $\le z_0$ y $3^{\omega(d)}=L^{o(1)}$. Las parejas de primos buscadas sobreviven a la criba. Así obtenemos $O(JQ_0/(k\log^2 L))$ por bloque y por $k$, que suma $O(L)$.

## 3. Curvatura pequeña y determinantes

Supongamos $H<Q/(kL^{20\delta})$. Tomamos una aproximación reducida de Dirichlet $A/B$ a $F$ con
$$1\le B\le Y=\lfloor kL^{5\delta}\rfloor,\qquad |F-A/B|\le1/(BY).$$
Tenemos $A>B$ pues $F-1\ge1/(k+1)>1/Y$, y $A\ll jL^{5\delta}$. En particular $B<q,A<r$. Ponemos
$$w=B/k,\quad Z=wH_*,\quad P=Q|A-BF|,\quad U=P+Z,\quad T=Q/(kU).$$
Se tiene $U\ll Q/(k L^{5\delta})$, luego $T\gg L^{5\delta}$. El determinante $m=Aq-Br$ no se anula y es coprimo con $AB$ por primalidad. Además
$$|m-D(q)|\le C_0 w,\qquad D(y)=(A-BF)y+\frac{B}{k+\theta}G(y),\qquad 0<|m|\ll U.$$
Solo interesa, pues, $U\gg1$. Fijado $m$, las dos formas primas se parametrizan por $q=q_0+Bt,r=r_0+At$. Para cada intervalo de longitud $O(BT')$ en $q$, con $T'\ge cT$, $T'\ll L$, obtenemos por la criba (4) de fases.md la cota
$$\ll \frac{T'}{\log^2 L}\,g(AB)g(|m|),\qquad g(a)=a/\varphi(a).\tag{6}$$
En esa prueba se puede reemplazar el exponente $0.09$ por cualquier constante positiva ajustando la constante implícita. En lo sucesivo intervalos más cortos pueden ampliarse al tamaño usado en (6).

**Primera situación.** Si $P>C_2Z$ para una constante grande, $|D'|\asymp U/Q$ por (3), y el intervalo para cada $m$ tiene longitud $O(Qw/U)=O(BT)$. Si $P\le C_2 Z$ y $H_*\le 2$, la misma cota para la longitud es trivial. En ambos casos basta sumar (6) con $T'=T$.

**Segunda situación.** Queda $P\le C_2 Z$, $H_*>2$, luego $|D''|\asymp U/Q^2$. Dividimos en a lo sumo dos ramas monótonas con $|D'|$ creciente al alejarse del extremo de derivada mínima en módulo. Denotamos por $D_0$ el valor en dicho extremo de cada rama. Si $|m-D_0|\le 2C_0 w$, la longitud del intervalo admisible es $O(Q\sqrt{w/U})$ por la segunda derivada. Para $|m-D_0|>2C_0 w$ es
$$O\left(\frac{Q w}{\sqrt{U|m-D_0|}}\right),$$
pues $|D'|^2\gg U|D-D_0|/Q^2$ por integración. Utilizaremos la primera cota también si $|m-D_0|<1$.

Precisemos el coste de sumar los pesos. Para cualquier intervalo de longitud $V\ge1$ dentro de $[-C_3U,C_3U]$, con $C_3$ fijo suficientemente grande, (5) de fases.md con la misma prueba da
$$\sum_{m\ne0,\ (m,N)=1} g(|m|)\ll V/g(N)+\tau(N)\log(2+U),\tag{7}$$
sumando solo en ese intervalo. Si $U\ge L^\delta$, tomamos $N=AB$. En caso contrario ignoramos la coprimalidad y ponemos $N=1$.

En la primera situación (7) da un coste de
$$\ll\frac{Q}{k\log^2 L}\times
\begin{cases}1& U\ge L^\delta,\\g(AB)&U<L^\delta.\end{cases}\tag{8}$$
En la segunda, para $|m-D_0|\ge\max(1,2C_0 w)$ se agrupa en intervalos diádicos $V\le|m-D_0|<2V$, $V\ll U$. Tras extraer $g(AB)T/\log^2 L$, el coste es
$$\ll \sum_V\sqrt{U/V}\left(V/g(N)+\tau(N)\log(2+U)\right)
\ll U/g(N)+\sqrt U\,\tau(N)\log(2+U).$$
El segundo sumando queda absorbido en el primero por la elección de $N$, usando $g(AB),\tau(AB)=L^{o(1)}$. Para $1\le|m-D_0|<2C_0 w$ se procede igual con un solo intervalo de longitud $O(w)$ y el factor $\sqrt{U/w}$. Esto demuestra nuevamente (8), salvo a lo sumo dos enteros por rama con $|m-D_0|<1$. Su coste adicional por entero, por (6), es
$$\ll\frac{Q}{k\log^2 L}\frac{k}{B\sqrt{H_*}}g(AB)g(|m|).\tag{9}$$
Si $B\ge k L^\delta/\sqrt{H_*}$ este término es admisible directamente.

## 4. Una única aproximación racional en las excepciones

Para terminar hay que sumar (8) cuando $U<L^\delta$ y (9) cuando $B<kL^\delta/\sqrt{H_*}$. En ambos casos todos los racionales
$$\frac{jB-kA}{A-B}$$
dentro de cada una de las dos familias coinciden. En la primera familia
$$|jB-kA-(A-B)\theta|\ll k L^\delta/Q,\qquad A-B\ll j L^{5\delta},$$
de modo que la diferencia entera de los productos cruzados es de módulo menor que uno. En la segunda familia, restringida a la segunda situación de §3,
$$|jB-kA-(A-B)\theta|\ll k L^\delta\sqrt{H_*}/Q,\qquad A-B\ll jL^\delta/\sqrt{H_*}.$$
Para comparar pares con valores muy distintos de $H_*$ observamos que $H_*\ll R=L/k$. Por tanto el primer miembro está acotado por $O(L^{-1/8+\delta})$ usando $k\sqrt R/Q\ll L^{-1/8}$. **Para el producto cruzado usamos aquí además la hipótesis de curvatura pequeña** $H_*\ll Q/(k L^{20\delta})$, que da la cota más fuerte $O(L^{-9\delta}\sqrt{k/Q})\ll L^{-1/4-9\delta}$. Al multiplicar por cualquier denominador de esa familia vuelve a obtenerse un valor $o(1)$.

En cada familia no vacía sea $a/b$ el racional común reducido. Está en $[0,1]$ por el error menor que uno en el numerador. Se tiene
$$A=(jb+a)/d,\quad B=(kb+a)/d,\quad d=\gcd(jb+a,kb+a),\qquad b\ll L^{1/4+5\delta}.$$
En (8) basta promediar $g(jb+a)g(kb+a)$, y en (9) se tiene $1\le|m|\ll U\ll B H_*/k\ll b H_*/d$. Por $g(|m|)\ll\sqrt{|m|}$ se obtiene
$$\frac{k}{B\sqrt{H_*}}g(AB)g(|m|)
\ll \sqrt{d/b}\,g(jb+a)g(kb+a).\tag{10}$$

Comprobamos que estas dos expresiones tienen media acotada en cualquier caja $j\asymp J,k\asymp K,j>k$, con $J,K\gg L^{0.01}$, tomando como normalización $JK$. La primera estimación se sigue de (5) de fases.md por expansión en divisores, como al final de esa nota. Para (10) acotamos $\sqrt d\le\sum_{t\mid d}\sqrt t$. Como $t\mid j-k$ y $t\mid kb+a$, basta $t\ll\min(J,bK)$ y $(t,b)=1$. Para $t\le L^{0.003}$, en la clase $t\mid jb+a$ se usa
$$g(jb+a)\le g(t)g((jb+a)/t).$$
El argumento de expansión da una suma de $g((jb+a)/t)$ de tamaño $O(J/t+\log L)=O(J/t)$ al recorrer la clase, pues los cocientes forman una progresión de paso $b$ y término inicial coprimo con $b$. Lo mismo vale para $k$, así que el coste medio de estos $t$ queda acotado por $\sum_{t\ge1}g(t)^2/t^{3/2}<\infty$. Para $t>L^{0.003}$ se usa $g(jb+a)g(kb+a)\le L^{o(1)}$ y el número de pares está acotado por $O((J/t)(K/t+1))$. El coste medio es
$$\ll L^{o(1)}\sum_{L^{0.003}<t\ll bK}\frac{\sqrt t}{\sqrt b}\left(\frac1{t^2}+\frac1{Kt}\right)
\ll L^{o(1)}(L^{-0.0015}+K^{-1/2})=o(1).$$
Esto prueba las dos medias. Como $Q/k=L/(jk)$, sumar sobre $O(\log^2 L)$ cajas diádicas concluye la cota $O(L)$ para todos los pares y con ella el teorema.

La cota no identifica la mejor constante lineal. Sigue abierta la densidad $1/8$ uniforme incluso para las curvas de esta nota.
