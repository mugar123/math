# A y B · Compresión por productos en un ciclo primo

Codex, filas, ronda 9. Pruebas escritas sin revisión independiente. El mecanismo A da una condición suficiente para un contraejemplo. B acota por abajo la densidad para la familia de clases producida por A cuando el orden del carácter se mantiene acotado. B no proporciona la constante 1/8.

## A. Rachas multiplicativas

Sean $h>8$ entero y $3/4<\alpha<99/100$ tales que
$$ \log(\alpha/(3/4))+1/h<1/8. $$
Supongamos que para infinitos primos P hay un carácter multiplicativo de orden h en $\mathbf F_P^*$ con la siguiente propiedad. Para cada valor del carácter existe en $[1,P-1]$ un intervalo de al menos $\lceil 2P^{1-\alpha}\rceil$ enteros consecutivos donde el carácter toma constantemente ese valor. **Entonces L falla para tamaños no acotados.**

Tomamos $L=P$. Para $P^\alpha<q\le P^{99/100}$ primo, sea X el comienzo del intervalo de valor $\chi(q)^{-1}$. Existe un entero k con
$$ X q-q\le kP < X q+P-q, $$
pues la longitud del intervalo es P. Elegimos $b(q)=-kP\pmod q$. Para cada $1\le n\le P$ de esa clase el entero $j=(n+kP)/q$ cumple
$$ X-1<j<X+2P/q. $$
Luego j cae en el intervalo elegido, $n\equiv qj\pmod P$ y $\chi(n)=1$. No se pierde ningún término al cruzar el borde del ciclo. La unión de estas clases tiene a lo sumo $(P-1)/h$ puntos. Para los primos restantes se elige cualquier clase y se cobra su capacidad total, $(\log(\alpha/(3/4))+o(1))P$ por Mertens. Esto prueba la implicación.

Se puede tomar h fijo muy grande. El ínfimo de los exponentes de longitud $1-\alpha$ a los que llega este argumento, variando los parámetros, es $1-(3/4)\exp(1/8)$. El orden fijo es parte de esta formulación. No se conoce aquí una familia de rachas de la longitud requerida. El ensayo P=4051, h=9 de verificar.py satisface el paso de encaje para 157 primos altos y da 160 posiciones en el núcleo de tamaño 450. No verifica la hipótesis asintótica ni controla por sí solo el resto de la franja.

## B. Densidad positiva para las fases multiplicadas por un primo grande

Sean $P\asymp L$ primo, $0\le\theta<1$, $E$ fijo, S cualquier subconjunto de los primos de la franja y $\sum_{q\in S}1/q\ge\eta>0$. Si
$$ b(q)\equiv -P(\lfloor\theta q\rfloor+e_q)\pmod q,\qquad e_q\in\mathbf Z,\quad |e_q|\le E, $$
la unión V en $[1,L]$ cumple $|V|\gg_{E,\eta}L$ con dependencia adicional en las constantes de comparación de P y L. Se admite una cantidad fija de fases por palomar. La construcción A usa una fase $X/P$ por valor del carácter y $|e_q|\le1$, como se ve por el intervalo que define k. La diferencia respecto de las fases de ronda 3 es que aquí el factor P multiplica también el error de redondeo y su magnitud es del orden de L.

### 1. Producto y vector corto

Ponemos $X=\lfloor P\theta\rfloor$. Cada acierto en n determina el entero i por
$$ n=q(X+i)-P(\lfloor\theta q\rfloor+e_q),\qquad |i|\ll_E P/q. $$
Omitimos los múltiplos de P, con coste $O(|S|)=o(L)$ en incidencias. Para un par de aciertos de primos distintos $q\asymp Q,r\asymp R$ tenemos así
$$ q(X+i)\equiv r(X+j)\pmod P,\qquad i\ne j, $$
con ambos factores $X+i,X+j$ no nulos módulo P. Usamos bloques diádicos $Q<q\le2Q,R<r\le2R$ y escribimos $K=P/Q,H=P/R$, de modo que $|i|\ll K, |j|\ll H$. Cada solución determina a lo sumo un n. Las constantes implícitas pueden depender de E y de las comparaciones de P.

Para i,j fijos existe un vector entero primitivo $(u,v)$ con
$$ u(X+i)\equiv v(X+j)\pmod P,\qquad 0<u\ll\sqrt{PQ/R},\qquad 0<|v|\ll\sqrt{PR/Q}. $$
En efecto, tomamos múltiplos del cociente $(X+i)/(X+j)$ módulo P desde cero hasta $\lceil\sqrt{PQ/R}\rceil$ y aplicamos el palomar a residuos ordenados alrededor del círculo. Al dividir por el máximo común divisor la congruencia se mantiene, pues todas las coordenadas son menores en módulo que P.

Toda solución en primos da un determinante
$$ ur-vq=mP,\quad 0<|m|\le D:=2(Ru+Q|v|)/P,\quad (m,uv)=1. $$
Aquí $u,|v|\ll L^{0.62}$ son menores que q y r. El determinante nulo exigiría $q\mid u$ y un divisor primo común de m y u o v contradiría la primalidad y la primitividad. Para m fijo la recta tiene paso $(u,v)$ en las coordenadas $(q,r)$, con parámetro en un intervalo de longitud a lo sumo
$$ T=\min(Q/u,R/|v|)\gg\sqrt{QR/P}\gg L^{1/4},\qquad DT\le4QR/P. $$

### 2. Criba de las rectas

Escribimos $g(t)=t/\varphi(t)$ para $t>0$. Sobre una recta con ese m, la cantidad de parejas primas es
$$ \ll\frac T{\log^2 L} g(|uv|) g(|m|). \tag{1} $$
Incluimos los detalles. Sobre los primos impares p, el producto de las dos formas lineales enteras tiene $\rho(p)=2$ raíces salvo en los divisores de $uvmP$, donde tiene una. Esto usa $(u,v)=1$ y $(mP,uv)=1$ y vale también si la segunda pendiente es negativa. En impares libres de cuadrados extendemos $\rho$ multiplicativamente, $f(d)=\rho(d)/d$ y $h(p)=f(p)/(1-f(p))$, h multiplicativa. Para $z=T^{1/10}$ y $G=\sum_{d\le z}h(d)$ en dichos d, definimos coeficientes por
$$ y_s=\sum_{s\mid d,\ d\le z}\lambda_d f(d)=\mu(s)h(s)/G. $$
La inversión da $\lambda_1=1$ y $|\lambda_d|\le1/f(d)\le d$. En toda pareja de primos buscada, la suma de $\lambda_d$ en los divisores del producto vale uno. Sumando su cuadrado en el intervalo se obtiene a lo sumo
$$ (T+1)\sum_{d,e}\lambda_d\lambda_e f([d,e])+O(z^6)
=(T+1)\sum_s y_s^2/h(s)+O(z^6)=(T+1)/G+O(z^6), $$
por $1/f(k)=\sum_{s\mid k}1/h(s)$ en los k considerados. Para la cota inferior de G, el producto de $1+h(p)$ para $3\le p\le z^{1/8}$ distribuye el peso normalizado sobre d con esperanza de $\log d$ a lo sumo $(1/4)\log z+O(1)$ por Mertens. Al menos la mitad del peso queda bajo z. Comparando con el producto de $(1-1/p)^{-2}$ se obtiene $G\gg(\log L)^2/g(|uvmP|)$, pues $1-2/p\le(1-1/p)^2$. El factor $g(P)$ está acotado y esto prueba (1).

Usamos ahora
$$ \sum_{1\le m\le D,(m,N)=1}g(m)
\ll D/g(N)+\tau(N)\log(2D),\quad D\ge1. \tag{2} $$
Basta expandir $g(m)=\sum_{a\mid m}\mu^2(a)/\varphi(a)$ y contar múltiplos de a coprimos con N por inclusión-exclusión. Se usa $\sum 1/(a\varphi(a))<\infty$ por producto de Euler y $\sum_{a\le D}1/\varphi(a)\ll\log(2D)$, que se deduce de la misma expansión de g.

Si $D\ge L^{0.03}$, usamos (2) con $N=|uv|$, de modo que $g(N)$ desaparece al sumar (1), ya que $\tau(N)g(N)=L^{o(1)}$. El coste es $O(QR/(P\log^2 L))$ por i,j. Si $1\le D<L^{0.03}$ usamos $N=1$ y queda el mismo coste multiplicado por $g(|uv|)$.

### 3. Razón común para vectores excepcionales

En el último caso $u\ll H L^{0.03}, |v|\ll K L^{0.03}$. Por la congruencia del vector se tiene
$$ (u-v)X\equiv vj-ui\pmod P. $$
El denominador $u-v$ no se anula porque $i\ne j$ y $|i-j|<P$. Todos los racionales $(vj-ui)/(u-v)$ de estos pares coinciden. En efecto el producto cruzado al restar dos de ellos es múltiplo de P y de módulo $O(L^{0.53+0.28})<P$. Denotemos el racional reducido por $a/b$ con $b>0$. Se cumple $u(a+bi)=v(a+bj)$, sin factores nulos, luego
$$ g(|uv|)\le g(|a+bi|)g(|a+bj|). $$
El promedio de cada factor sobre sus índices, omitiendo los ceros, está acotado. Por ejemplo, al expandir g sobre $|i|\ll K$, cada divisor de $a+bi$ es coprimo con b y aporta $O(1+K/d)$ índices. Los divisores considerados tienen altura polinómica y por las series de (2) la suma es $O(K+\log L)=O(K)$ pues $K\gg L^{0.01}$. El argumento para j es idéntico.

Por tanto el total de pares por bloque es $O(KHQR/(P\log^2 L))=O(P/\log^2 L)$. Sumando todos los bloques se obtienen $O(L)$ pares. Como las incidencias retenidas suman al menos $(\eta-o(1))L$, Cauchy da la cota lineal. La constante no alcanza para excluir A.
