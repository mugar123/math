# Una fase común y desplazamientos por primo

Codex, unión local, ronda 3. Prueba escrita. Sea $\mathcal P$ un subconjunto cualquiera de los primos en $(L^{3/4},L^{0.99}]$. Para cada uno se fija un entero $e_q$ arbitrario. Para $0\le\theta<1$ se toman las clases
$$b_q(\theta)=e_q+\lfloor\theta q\rfloor\pmod q.$$
Escribimos $d_\theta(x)$ para el número de aciertos en $x\in[1,L]\cap\mathbb Z$, $V_\theta$ para su soporte y $\lambda=\sum_{q\in\mathcal P}1/q$.

## 1. Promedio local uniforme en todas las clases iniciales

En cualquier intervalo $I\subset[0,1]$ se cumple
$$\int_I\sum_{x\le L}\binom{d_\theta(x)}2\,d\theta
=|I|L\sum_{q<r\in\mathcal P}\frac1{qr}+O_\epsilon(L^{0.99+\epsilon}).\tag{1}$$
En particular, en la franja completa $\lambda\to\lambda_0=\log(1.32)$ y, si $|I|\ge L^{-0.009}$,
$$\frac1{|I|}\int_I |V_\theta|\,d\theta\ge (\lambda_0-\lambda_0^2/2-o(1))L>0.239L.$$
En cada uno de esos intervalos la proporción de fases que dan $|V_\theta|\ge L/8$ es al menos
$$1-\frac{\lambda_0^2}{2(\lambda_0-1/8)}-o(1)>0.74.$$
En efecto, la masa de aciertos para toda fase es $\lambda L+O(L^{0.99})$ y el exceso sobre el soporte se acota por el número de parejas. Los desplazamientos $e_q$ pueden depender de $L$ y de todas las clases iniciales, pero deben fijarse antes de variar la fase.

**Prueba de (1).** Escribimos $e(t)=\exp(2\pi i t)$. El indicador de acierto para $q,x$ es la traslación de $1_{[0,1/q)}$ en el círculo por $(x-e_q)/q$. Lo sustituimos por la media de Fejér de orden $N=\lceil L^6\rceil$. El error en norma uno es $O(\log N/N)$, por la cota $O(\|u\|)$ para la diferencia en norma uno de las traslaciones y la cota del núcleo $O(\min(N,1/(N\|u\|^2)))$. Los aproximantes están entre cero y uno, así que el coste en todos los productos integrados es $O(L^3\log N/N)$. Sus coeficientes sin trasladar satisfacen
$$c_q(0)=1/q,\qquad |c_q(h)|\le\min(1/q,1/|h|),\qquad c_q(h)=0\quad(q\mid h,\ h\ne0).$$

Los dos modos cero dan el término principal. Si solo uno es cero, la suma sobre el primo correspondiente cuesta $O(1)$ por Mertens. Para el otro primo $r$, la integral sobre $I$ cuesta $O(1/|k|)$, y la suma geométrica sobre $x$ cuesta $O(r/\min_{a\in\mathbb Z}|k-ar|)$ si $r\nmid k$. El coste total por $r$ es $O(1+\log r)$, pues para $1\le k<r$ basta sumar $1/(k\min(k,r-k))$ y en el bloque $ar<k<(a+1)r$, $a\ge1$, basta sumar $r/((ar)^2\min(k-ar,(a+1)r-k))$. Los modos negativos dan el mismo coste.

Para modos $h,k$ ambos no nulos, agrupamos en bloques diádicos $q\asymp Q,r\asymp R,|h|\asymp H,|k|\asymp K$. Fijamos primero $s=h+k$ y el entero $m$ más próximo a $h/q+k/r$. Hay $O(1+H/Q+K/R)$ posibilidades para $m$. La suma geométrica sobre $x$ cuesta $O(QR/|t|)$, donde
$$t=hr+kq-mqr,\qquad 0<|t|\le qr/2.$$
El cero queda excluido porque implicaría $q\mid h$. Dados $q,s,m,t$, la identidad
$$t-sq+mq^2=(r-q)(h-mq)$$
tiene ambos factores no nulos. Por la cota elemental del número de divisores hay $O_\epsilon(L^\epsilon)$ posibilidades para $r,h$, y $k$ queda fijado. Aquí todos los enteros a factorizar están acotados por una potencia fija de $L$. Para cada $s$, sin contar todavía la integral en $\theta$, el coste del bloque es
$$\ll_\epsilon L^\epsilon Q\log(2L)
\left(1+\frac HQ+\frac KR\right)
\frac{QR}{\max(Q,H)\max(R,K)}
\ll_\epsilon L^\epsilon Q\log(2L).$$
Al integrar en $I$ se suma sobre $|s|\le2N$ con peso $O(1/(1+|s|))$. Como $Q\le L^{0.99}$, las pérdidas logarítmicas de esta suma y de los bloques se absorben ajustando $\epsilon$. Esto prueba (1).

El mismo argumento sirve para subintervalos de posiciones o franjas de módulos con suma recíproca acotada y extremo superior $R_0$, reemplazando el error por $O_\epsilon(R_0L^\epsilon)$. Para dos franjas distintas se puede usar el extremo superior de la más pequeña, al factorizar con el primo menor fijado. El término con un solo modo cero puede costar el extremo superior mayor si se integra en un intervalo propio, por lo que esta última mejora se entiende para $I=[0,1]$.

## 2. Cota lineal determinista para todas las fases con errores acotados

Supongamos ahora que $|e_q|\le E$ para todo $q\in\mathcal P$, con $E$ fijo, y que $\lambda\ge\eta>0$. Entonces, uniformemente en todas las fases, incluso dependientes de $L$,
$$\boxed{|V_\theta|\gg_{E,\eta}L.} \tag{2}$$
En particular basta que exista tal subfamilia de masa recíproca positiva en una elección arbitraria de clases. La misma conclusión vale si hay una traslación entera común $c$ con $|c|\le L$ añadida a los $e_q$. En efecto, se aplica el resultado en $[1,2L]$ para las posiciones a distancia positiva de $c$ en cada dirección, reflejando si procede y conservando la masa de aciertos en la parte que interesa. Bajo reflexión se cambia $\theta$ por $1-\theta$ módulo uno y los errores aumentan a lo sumo en uno. Todos los exponentes de la prueba toleran factores constantes en la longitud.

Basta demostrar
$$\sum_{L/2<x\le L}\binom{d_\theta(x)}2\ll_E L.\tag{3}$$
En efecto, la suma de grados en esa mitad es $\lambda L/2+O(L^{0.99})$ y se aplica Cauchy. Para la variante trasladada se procede en la región $L/8\le|x-c|\le2L$, que contiene al menos $3L/4-O(1)$ posiciones de la ventana original. La prueba de (3) funciona sin cambio en dicha región tras la reflexión indicada.

### Una cota de criba

Escribimos $g(a)=a/\varphi(a)$ para enteros positivos. Usaremos la siguiente forma elemental de la criba superior de Selberg. Para dos formas lineales enteras de pendientes positivas coprimas $B,A$ y determinante no nulo $\Delta$ coprimo con $AB$, en un intervalo de longitud a lo sumo $C T$, con $L^{0.09}\le T\le L$, el número de valores enteros que hacen ambas formas primas mayores que $L^{3/4}$ es
$$\ll_C\frac{T}{\log^2 L}\,g(AB)g(|\Delta|).\tag{4}$$
En efecto, para cada primo impar hay dos raíces del producto salvo en los divisores de $AB\Delta$, donde hay una. Para detallar la uniformidad, sea $z=T^{1/10}$ y $\rho(p)$ el número de raíces, extendido multiplicativamente a los impares libres de cuadrados. Para tales $d$ ponemos $f(d)=\rho(d)/d$ y $h(p)=f(p)/(1-f(p))$, con $h$ multiplicativa. Escribamos $G=\sum_{d\le z}h(d)$ sobre esos $d$. La criba por el cuadrado de $\sum_{d\mid F(t),d\le z}\lambda_d$, con $F$ el producto y $\lambda_1=1$, da
$$ (CT+1)\sum_{d,e\le z}\lambda_d\lambda_e f([d,e])+O\left(\sum_{d,e\le z}|\lambda_d\lambda_e|\rho([d,e])\right).$$
El término cuadrático se diagonaliza como $\sum_{r\le z}y_r^2/h(r)$ para $y_r=\sum_{r\mid d}\lambda_df(d)$. Elegimos $y_r=\mu(r)h(r)/G$. Por inversión $\lambda_1=1$, la forma vale $1/G$ y $|\lambda_d|\le1/f(d)\le d$, así que el error es $O(z^6)$. Para $w=z^\kappa$ con $\kappa>0$ fijo pequeño, el producto $\prod_{3\le p\le w}(1+h(p))$ asigna, tras normalizar, peso a los productos $d$ con esperanza de $\log d$ igual a $\sum_{3\le p\le w} f(p)\log p\le2\log w+O(1)$. Al menos la mitad del peso queda en $d\le z$. Por Mertens,
$$G\gg\prod_{3\le p\le w}(1-\rho(p)/p)^{-1}\gg\log^2 L/g(|AB\Delta|),$$
como se ve comparando factor a factor con $(1-1/p)^{-2}$. Esto demuestra (4).

También usaremos
$$\sum_{1\le d\le U}g(d)\ll U,\quad
\sum_{\substack{1\le d\le U\\(d,N)=1}}g(d)\ll U/g(N)+O(\tau(N)\log(2U)),\tag{5}$$
para $U\ge1$. Se expande $g(d)=\sum_{a\mid d}\mu^2(a)/\varphi(a)$ y se cuentan los múltiplos de $a$ coprimos con $N$ por inclusión-exclusión. Se usa $\sum_a1/(a\varphi(a))<\infty$ y $\sum_{a\le U}1/\varphi(a)\ll\log(2U)$, esta última por sumación parcial de la primera cota de (5).

### Pendientes y determinantes

Una pareja de aciertos en $x$ da
$$x=(j+\theta)q+O(E+1)=(k+\theta)r+O(E+1),\qquad
L^{0.01}/4\le j,k\le 2L^{1/4}.$$
Podemos ampliar las constantes de los extremos para la variante trasladada. Los índices son distintos, ya que $j=k$ implicaría $(j+\theta)|q-r|\le 2(E+1)$. Intercambiando los primos tomamos $j>k$. Fijamos estos dos índices y ponemos
$$X=2L/j,\qquad F=(j+\theta)/(k+\theta),\quad w=2(E+1)/k,\qquad Y=\lfloor L^{0.65}\rfloor.$$
Buscamos primos $q\le X,r$ con $|Fq-r|\le w$. Cada solución determina a lo sumo una posición. Por Dirichlet tomamos $A/B$ reducido, $1\le B\le Y$, con $\beta=F-A/B$ de módulo a lo sumo $1/(BY)$. Tenemos $A>B$ pues $F-1\ge1/(k+1)>1/Y$. Además $B<q$ y $A<r$ en toda solución para $L$ suficientemente grande, ya que $A\le B(r+w)/q+1/Y$ y $B/q\le L^{-0.10}$.

Definimos
$$\Delta=Aq-Br,\qquad U=B(w+X|\beta|),\qquad T=\min(X/B,w/(B|\beta|)),$$
donde el segundo argumento es infinito si $\beta=0$. Necesariamente $0<|\Delta|\le U$ y $(\Delta,AB)=1$ por primalidad y las desigualdades anteriores. Para cada $\Delta$ las soluciones se parametrizan por $q=q_0+Bt$, $r=r_0+At$. El parámetro entero $t$ recorre un intervalo de longitud a lo sumo $2T$ al imponer $0<q\le X$ y $|\beta q+\Delta/B|\le w$. Se tiene
$$T\ge\min(X/Y,wY)\ge L^{0.09},\qquad UT\le2Xw\ll_E L/(jk).$$

Si $U\ge L^{0.03}$, sumamos (4) usando (5) con $N=AB$. Como $N\le L^2$ para $L$ grande, $g(N),\tau(N)\ll_\epsilon L^\epsilon$. El resultado para los dos índices fijados es $O_E(L/(jk\log^2 L))$. Sumando armónicamente en ambos índices la contribución es $O_E(L)$.

### Cuando hay pocos determinantes

Para los pares de índices con $1\le U<L^{0.03}$ tenemos $B\ll k L^{0.03}$ y $A\ll j L^{0.03}$. Además
$$|(A-B)\theta-(jB-kA)|\le(k+1)/Y\ll L^{-0.4}.$$
Todos los cocientes $(jB-kA)/(A-B)$ de estos pares coinciden. En efecto, al multiplicar en cruz la diferencia entre numeradores cruzados es un entero de módulo $O(L^{0.28-0.4})<1$. Si existe algún par, escribamos ese racional reducido como $a/b$, con $b\ge1$. Está en $[0,1]$ por el error menor que uno antes de dividir y por $0\le\theta<1$. Se sigue que
$$A/B=(jb+a)/(kb+a),\qquad g(AB)\le g(jb+a)g(kb+a).$$
Sin imponer coprimalidad al sumar $g(|\Delta|)$ en (5), la cota total en este caso es
$$\ll_E \frac L{\log^2 L}\left(\sum_{L^{0.01}/4\le j\le 2L^{1/4}}\frac{g(jb+a)}j\right)^2\ll_E L.$$
La última desigualdad es uniforme para $(a,b)=1$, $b\ll L^{0.28}$. En cada bloque $j\asymp J$, al expandir $g$, cada divisor $d$ de $jb+a$ es coprimo con $b$ y hay a lo sumo $O(J/d+1)$ soluciones. La suma de $g(jb+a)$ en el bloque es $O(J+\log L)=O(J)$ por las mismas series que en (5). Esto completa (3) y (2).

En (2) la constante obtenida por esta criba puede ser muy pequeña. La fracción $1/8$ de la sección 1 se garantiza para una proporción de las fases. Ambas conclusiones dejan abierto el caso de clases totalmente arbitrarias fijadas de antemano.
