# B-182 · Posiciones de grado tres después de separar y borrar

Revisión matemática independiente de Codex, `lectura_separadas`, 26 de diciembre de 2026. Autor de [B-176](../../packets/listas_intervalo/informe.md) · `listas_intervalo`. Objeto del dictamen · §§4–5 y 7, con sus consecuencias.

**Dictamen favorable.** Reconstruí (10), (11), (12)–(15) y (21), incluidos los costes de los borrados. En (10) se quiere deducir literalmente (13) de [B-171](../../packets/ofertas_fijas/alcance.md) y hace falta el margen indicado para absorber el error. En (11) basta **cualquier constante fija** en el tope de posiciones separadas para mejorar estrictamente $1/e$. La deducción sigue siendo condicional. No conozco una familia que satisfaga el tope. En §7 se mantienen las dos implicaciones numéricas en el intervalo abierto de exponentes declarado.

Tomo (6) de B-176 §3 como entrada de la redacción original. Doy también una comprobación independiente con otro umbral, suficiente para ambas reducciones. El uso de (15) en la franja corta presupone (16) de §6. No dictamino sobre las pruebas de (2)–(7) ni (16)–(20). Las **ampliaciones del §6 de esta revisión** necesitan otro revisor. Ninguna de ellas es una hipótesis del dictamen.

**Ensayo y parada.** Busqué una sobrecarga de parejas que afectase a las ternas condicionadas, un sesgo por la selección en cada primo y un borrado con pérdida del ancla o del grado exacto. Los controles decisivos son la cuenta al fijar una terna, dos aplicaciones sucesivas de la criba al mismo traslado y la factorización con los tres modos no nulos. El criterio de parada era reconstruirlos uniformemente o encontrar el primer fallo y conservar la parte válida.

## 1. Marco y entradas

En $I=[1,n]\cap\mathbb Z$ hay una clase por cada primo seleccionado de $P=(n^u,n^v]\cap\mathbb P$, con $u=0{,}37$, $v=0{,}495$, $Q=n^v$, $N=|P|$. Para un perfil sobre $A\subseteq P$ uso
$$
s_A=\sum_{p\in A}p^{-1},\qquad D_A(x)=\sum_{p\in A}1_{x\equiv b_p\bmod p},
\qquad w_A=n^{-1}\sum_x(D_A(x)-1)_+,
$$
$$
 B(d)=\binom d2-(d-1)_+,\qquad Z(A)=\sum_{x\in I} B(D_A(x)).
$$
Cada pareja acierta $n/(pq)+O(1)$ veces por el resto chino. Un tramo de $m$ enteros cuesta a lo sumo $m s_A^2/2+|A|^2$ en parejas. Tres primos distintos solo pueden compartir una posición, pues $pqr>n^{3u}>n$. Son cuentas para clases arbitrarias y dan
$$
 \frac{Z(A)}n=\frac{s_A^2}2-w_A+O\left(\frac{N^2}n+n^{-u}\right).
 \tag{A}
$$

Para exponentes fijos $0<a<b\le1$ uso $\sum_{n^a<p\le n^b}1/p=\log(b/a)+O_a(1/\log n)$ y $\pi(y)\ll y/\log y$. Se siguen de las cuentas de [B-166, §1](../../packets/poisson_minimo/informe.md). En efecto, cada potencia de primo en $(m,2m]$ aporta al menos un factor primo al binomial central. Sumando diádicamente resulta $\sum_{p^j\le y}\log p\ll y$, de donde sale la cota de $\pi$ al separar en $\sqrt y$. Al factorizar $\lfloor y\rfloor!$ se paga $O(y)$ por los suelos. Dividir por $y$ y quitar las potencias $j\ge2$ de contribución acotada da $\sum_{p\le y}\log p/p=\log y+O(1)$. La suma parcial contra $1/\log p$ da la fórmula. En particular $N\ll Q/\log n$ y $s_P\to s=\log(99/74)<0{,}295$.

Escribo $\alpha=n^{-1/300}$, $t=n^{-0{,}249}$, $\beta=\alpha t=n^{-757/3000}$. Así $n\alpha^3=n^{0{,}99}$ y $n\beta^3=n^{0{,}243}$. En la redacción original se excluyen los grados $\ge n^{0{,}246}$ por (6) con $\rho=\alpha$ o $1$. El coste es $o(n\rho^3)$ en $B$.

**Comprobación independiente de la cola que se necesita.** Basta cambiar ese umbral de descarte a $T=n^{0{,}248}$, manteniendo los exponentes de las restricciones de la selección. Sean $M\le \rho Q$ los primos usados, $m$ los puntos con grado $\ge T$ y $U$ la suma de sus grados. Dos puntos distintos comparten a lo sumo dos etiquetas por unicidad triple. Si $u_p$ cuenta los puntos de la cola que toca $p$, entonces
$$
 U^2\le M\sum_p u_p^2\le M\big(U+2m(m-1)\big),\qquad m\le U/T.
$$
Como $2M/T^2=o(1)$ se obtiene $U\le 2M$ eventualmente, incluso si la cola está vacía. La suma de $B$ en ella es $\le MU/2=O(M^2)=o(n\rho^3)$ en los dos casos. El único otro uso del umbral en la poda es $tT=o(1)$. Para $\rho=\alpha$ este argumento funciona incluso con $T=n^{0{,}246}$. Para $\rho=1$ no recupera aquel umbral más bajo.

## 2. Poda de §4

Para cada perfil $C$ de las listas, $J(C)$ maximiza el número de **registros** tomados entre las posiciones de grado exactamente tres de $C$. Cada registro lleva su terna única. Entre los registros elegidos se exige que cada pareja aparezca a lo sumo
$$
 L_{pq}=1+\left\lfloor t\log n\left(\frac{n}{pq}+1\right)\right\rfloor
$$
veces y cada primo que figure aparezca al menos $f_p=n\beta^2/(p\log n)$ veces. El vacío vale. Si $pq\ge n^{0{,}754}$ entonces $L_{pq}=1$ eventualmente. El mínimo de $f_p$ es al menos $n^{1/3000}/\log n$.

En $\mathcal C$ se exige $s_C\le0{,}3\beta$, distancia entre primos $\ge n^{0{,}248}$ y ausencia, en todo el perfil, de ternas distintas con alguna de las relaciones de (9) en algún orden,
$$
 ap\equiv\pm bq\pmod r,\qquad apq\equiv\pm b\pmod r,\qquad
 1\le a,b\le n^{1/2000}.
$$
Fijada una representación por terna, se orienta hacia $p$. El entero divisible por $r$ es no nulo, porque ni $a$ ni $b$ alcanzan ningún primo de la banda y $p\ne q$. Su módulo es menor que $n^{3u}$ eventualmente. Por tanto hay a lo sumo dos primos divisores en la banda. Con $p$ fijo el número de ternas orientadas es $O(Q n^{0{,}001})\le n^{0{,}497}$ eventualmente. Fijada otra etiqueta, en el papel de $q$ hay $O(n^{0{,}001})$ posibilidades y en el de $r$ hay $O(n^{0{,}001}(1+Q/r))$ por la congruencia lineal invertible para $q$. La suma es $\le n^{0{,}246}$ eventualmente. Solo se usan estos dos topes orientados, no un grado máximo sobre todas las ternas incidentes a $p$.

Tomo ahora $s_A\le0{,}3\alpha$. Tras quitar la cola, cada terna de un punto de grado $d\ge3$ recibe peso $3/d$. En el punto hay peso total $B(d)$ y peso a lo sumo $3$ por pareja, aun si el grado crece. Se quitan primero las ternas prohibidas y las que contienen primos demasiado cercanos. Por unicidad de la posición, la primera pérdida es $\le |A| n^{0{,}497}\ll n^{0{,}495-1/300+0{,}497}=o(n\alpha^3)$. La segunda es $\ll n s_A n^{0{,}248-u}=o(n\alpha^3)$ al sumar sobre los $O(n^{0{,}248})$ vecinos por primo, pues $n/(pq)+1\le2n/(pq)$. Para todo $P$, con peso a lo sumo $L$ por pareja y posición, ambas pérdidas son $o_L(n)$.

Retengo independientemente cada primo con probabilidad $t'=(1-1/\log n)t$ y, por separado, marco cada terna con probabilidad su peso. Fijada una terna marcada $e$ cuyos tres primos se retienen, las demás monedas siguen con su ley original.

* Un cuarto acierto en su origen sobrevive con probabilidad a lo sumo $tT$ con el umbral anterior.
* Al borrar ambos extremos de las parejas próximas y el vértice orientado de cada prohibida íntegramente retenida, se amenaza a $e$ con probabilidad $O(t n^{0{,}248}+t^2 n^{0{,}497}+t n^{0{,}246})=o(1)$. Para cada vértice suyo se pagan dos retenciones nuevas en las prohibidas que solo comparten ese vértice y una en las que comparten un segundo. Ninguna comparte los tres. Los borrados se deciden a la vez sobre el conjunto retenido.
* La masa previa al borrado tiene media $\le0{,}3\beta(1-1/\log n)+3n^{-u}$ y varianza $\le0{,}3n^{-u}\beta$, sumando los cuadrados de $1/p$ fuera de $e$. La holgura es $\gg\beta/\log n$ y Chebyshev cuesta $O(n^{-u}\log^2 n/\beta)=o(1)$. Si se excede la masa se toma el vacío.
* En una pareja de $e$, cada registro adicional requiere un tercer primo exterior a $e$, aunque la posición sea la misma. No puede reaparecer $e$ en otro lugar. El número esperado de otros registros marcados y retenidos es $\le3t(n/(pq)+1)$. Para que el total exceda $L_{pq}$ hacen falta al menos $L_{pq}$ **otros**. Markov cuesta $\le3/\log n$ por pareja, sin hipótesis de independencia entre los registros vecinos.

Las ternas sin fallo dan posiciones diferentes con grado tres en el perfil tras los borrados. Si se elimina de la cuenta todo registro que contiene una etiqueta de frecuencia positiva inferior a $f_p$, esa etiqueta se apaga para siempre. Iterar cuesta $\le\sum_{p\in C} f_p\le0{,}3n\beta^3/\log n$. No se borran clases en esta fase. Por linealidad de la esperanza, antes de esta última poda se obtenían al menos $(1-o(1))t^3(Z(A)-o(n\alpha^3))$ registros en media. Tomar el máximo sobre las selecciones posibles y dividir por $n\beta^3$ da (10), para cualquier familia de listas o clases libres.

El término $1+o(1)$ de (10) impide deducir literalmente (13) de B-171 a partir de una cota solo con coeficiente $1/d_0$ exacto. Un coeficiente fijo menor basta. Estimar con ese margen únicamente los perfiles con coordenadas separadas no justifica (10).

## 3. Traslación, competidores y umbral del §5

En las listas intervalo $c_p+[0,\lfloor\alpha p\rfloor)\bmod p$ uso los representantes $z_p=(b_p+h-c_p)\bmod p$ en $[0,p)$. La separación de $\mathcal C_{\rm sep}$ se mide entre estos enteros, con mínimo $1/t$, también cuando las rotaciones $c_p$ difieren. Fijo cualquier perfil libre de $P$, $H=\lfloor n^{0{,}995}\rfloor$ y $h=h_1+h_2$ con sumandos independientes uniformes en $[0,H)\cap\mathbb Z$. Sean $F_p=1_{z_p<\lfloor\alpha p\rfloor}$, $\theta_p=\lfloor\alpha p\rfloor/p$. Para cada pareja distinta, condicionando en $h_2$ se tiene
$$
 |\mathbb E F_p F_q-\theta_p\theta_q|\le \alpha^2pq/H.
$$
Por tanto $\mathbb E F_p F_q=(1+o(1))\alpha^2$ uniformemente, dado que $Q^2=o(H)$ y $\theta_p=\alpha+O(n^{-u})$.

### 3.1. El coste agregado de una supresión

Para comprobar (12) reconstruí la criba de [B-171, §2](../../packets/ofertas_fijas/informe.md). En un tramo de $H$ traslaciones, pongo $R=\lceil Q\rceil^2$. Las frecuencias no nulas $k/p$ reducidas módulo uno tienen separación circular $\ge1/R$. Mayorar el tramo por el promedio de los traslados en $[-R,R]$ del tramo ensanchado en $R$ por cada lado da una función de suma $H+2R$. Su suma exponencial en frecuencia $\theta$ no entera se acota por $1/(4(2R+1)\|\theta\|^2)$ usando las dos geométricas. Por cada frecuencia, la suma de los módulos fuera de la diagonal es $\le R$ al enumerar distancias a ambos lados y usar $\sum j^{-2}\le2$. Tras aplicar $2|ab|\le |a|^2+|b|^2$, Parseval por primo da
$$
 \mathbb E\left|\sum_p a_p(F_p-\theta_p)\right|^2
 \le (1+3R/H)\alpha\sum_p |a_p|^2 .
$$
En efecto, la energía por período es $\theta_p(1-\theta_p)\le\alpha$. Se puede fijar $h_2$ antes de este cálculo y promediar después. Dualizar en la ley resultante de $h$ da (12) para **cualquier** función real $f(h)$, sin pedir independencia respecto de los $F_p$.

Tomo una colección de ternas distintas con un orden por terna, pesos $w_e\in[0,1]$ independientes del traslado y suma $U=O_L(n)$. Para $0\le Y_{pq}\le F_p F_q$ común a todos los terceros primos de la pareja, Cauchy y (12) dan
$$
 \sum_{(p,q,r)} w_e|\mathbb E Y_{pq}(F_r-\theta_r)|
 \ll \sqrt{U}\left(\alpha\sum_{p,q}\mathbb E Y_{pq}^2\right)^{1/2}
 \ll_L \sqrt n\,N\alpha^{3/2}=o_L(n\alpha^3).
$$
Aquí se usa $N^2\ll n^{0{,}99}/\log^2 n$ y se suman solo parejas distintas. El error de sustituir $\theta_r$ por $\alpha$ es $O_L(n^{1-u}\alpha^2)$. Así se obtiene (13a).

Para $0\le G_p(h)\le F_p$ se sustituye $Y_{pq}=G_pF_q$. Escribo $d_{pq}=\sum_r w_{pqr}$ en los órdenes fijados. Aunque una pareja tenga muchos terceros, $d_{pq}\le N$ y $\sum d_{pq}^2\le NU$. El error al sustituir ahora $F_q$ por $\theta_q$ está acotado por
$$
 \ll \alpha\sqrt{NU}\left(\alpha\sum_p\mathbb E G_p^2\right)^{1/2}
 \ll_L\alpha^2 N\sqrt n=o_L(n\alpha^3),
$$
pues $\mathbb E G_p^2\le\mathbb E F_p\ll\alpha$. Queda
$$
 \sum_e w_e\mathbb E G_p F_q F_r
 \le \alpha^2 U\,\sup_p\mathbb E G_p+o_L(n\alpha^3).
 \tag{B}
$$
Esto prueba (14) si el supremo es $o(\alpha)$. Se puede reordenar una vez cada terna para cada uno de los tres papeles. No se permite adaptar $Y_{pq}$ al tercer primo en la primera sustitución.

### 3.2. Aplicación a los registros

Para $S_h=\sum_p F_p/p$, la cota de síntesis y $\sum p^{-2}\le n^{-u}s_P$ dan $\mathbb E(S_h-\alpha s_P)^2\ll \alpha n^{-u}$. Como $s<0{,}295$, la probabilidad de $S_h>0{,}295\alpha$ es $O(n^{-u}/\alpha)=o(\alpha)$. En (B) se usa $G_p=F_p$ por la indicadora de ese fallo.

En el perfil libre, para $L\ge3$ fijo, doy a cada terna en $y$ de grado $d\ge3$ peso $\lambda_d=\min(1,L/d)$. El peso total allí es $\min(d,L) B(d)/3$, con $\le L$ por pareja. Quitar el tramo $y>n-2H$ cuesta $O_L(H+N^2)=o_L(n)$, y la cola y las dos exclusiones previas del §2 de esta revisión cuestan $o_L(n)$. Por (A) el peso total restante $U$ es $O_L(n)$. Trasladar conserva la distinción de los puntos y el acierto de cada clase ofrecida retenida en $y+h\in I$. Por (13a) con $Y_{pq}=F_pF_q$, al marcar por peso y retener los ofrecidos con probabilidad $t$, la esperanza inicial es $\beta^3 U+o_L(n\beta^3)$.

Al borrar el primo mayor de cada pareja retenida con $|z_p-z_\ell|<1/t$ hay dos costes diferentes.

1. Si ambos primos son de la propia terna se aplica (13a) a $Y_{pq}=F_pF_q1_{|z_p-z_q|<1/t}$. Entre sus opciones hay $O(\alpha\min(p,q)/t)$ parejas próximas. El resto chino da $\mathbb E Y_{pq}\ll\alpha/(t n^u)=o(\alpha^2)$.
2. Para competidores exteriores menores que $p$, fijados $h$ y la retención de la terna, la probabilidad de borrar $p$ por ellos se acota por
$$
 G_p=F_p\min\left(1,t\sum_{\ell<p}F_\ell1_{|z_p-z_\ell|<1/t}\right).
$$
La unión se toma primero sobre los exteriores, con sus monedas libres. Solo al mayorar se reincorporan los internos a la suma, lo que deja una única función de $p,h$ para (B). Cada $\ell<p$ aporta antes del factor $t$ a lo sumo $O(\alpha/(tp))$. Por tanto $\mathbb E G_p\ll\alpha\pi(p)/p\ll\alpha/\log n$. Orientar el borrado hacia el primo mayor es lo que permite este último ahorro.

En ambas cuentas y en el descarte de traslaciones con masa alta se multiplica por $t^3$, pues se cuentan ternas retenidas. El coste es $o_L(n\beta^3)$. Fijado un traslado admisible, la masa tras la retención condicionada tiene media $\le0{,}295\beta+3n^{-u}$ y varianza $O(n^{-u}\beta)$. Los demás fallos del §2 se acotan de la misma manera con $t$ en lugar de $t'$ y $L/\log n$ por pareja. Los registros de grado tres se conservan al podar frecuencias. Se sigue precisamente
$$
 \max_{C\in\mathcal C_{\rm sep}}\frac{J(C)}{n\beta^3}
 \ge \frac1{3n}\sum_y\min(D_P(y),L)B(D_P(y))-o_L(1).
 \tag{C}
$$
El error es uniforme en el perfil y las rotaciones para cada $L$ fijo. No se ha intercambiado el traslado común por tres ofertas independientes.

### 3.3. Qué constante hace falta

Para la banda completa tomo $s=\log(99/74)$ y $w_*$ mínimo de $w_P$ entre perfiles libres. Si para cada tamaño grande existe una familia de rotaciones en que el máximo de (C) es $\le K+o(1)$ con $K$ fijo, en el perfil minimizante la parte con grado $\ge L$ aporta a $Z(P)/n$ a lo sumo $3K/L+o_L(1)$. Para $d<L$ se usa $B(d)\le (L/2)(d-1)_+$. Por (A),
$$
 \liminf_n w_*\ \ge\ \frac{s^2/2-3K/L}{1+L/2}.
$$
Es (15). Se escoge $L>\max(3,6K/s^2)$ fijo antes de tomar el límite. Basta disponer del tope para una familia por cada tamaño suficientemente grande, en **todas** sus selecciones admisibles. Un $K$ que crece con $n$ no da esta conclusión. Si se toma (16) de §6 como entrada, el mismo argumento usa $s=\log(79/74)$ y el máximo de $Z(A)/(n\alpha^3)$ allí especificado.

Para cualquier banda considerada y un corte fijo $0<c<u$, una cobertura usaría al menos esa pérdida en la banda. La pérdida total normalizada es la media del grado menos uno, a lo sumo $-1-\log c+o(1)$ por el recuento de primos y un error de redondeo por fila. Si $\liminf w_*\ge w_0>0$, ningún $c\in(\exp(-1-w_0),u)$ admite coberturas para infinitos tamaños. Cualquier cobertura a corte superior se extendería añadiendo clases hasta ese $c$. Esto justifica el paso al supremo y $\limsup\varepsilon_n\le \exp(-1-w_0)<1/e$.

## 4. Densidades de §7

Tomo $\gamma=n^{-\sigma}$ con $0<\sigma<1/150$ fijo. Las listas son intervalos rotados de $\lfloor\gamma p\rfloor$ clases. Elijo $H=\lfloor n^{1-\eta}\rfloor$ con $0<2\eta<0{,}02-3\sigma$ y de nuevo $h=h_1+h_2$. La potencia cumple $Q^2=o(H)$ y $H=o(n)$. En cada $y\le n-2H$ del perfil libre se cuentan solo las ternas que contienen su primer acierto. Hay $Z(P)-o(n)$ de ellas por la cota del tramo, todas distintas. Para cada $h$ los registros con tres ofertas simultáneas caben en $Z(A_h)$ con las clases trasladadas. En un punto, si cae el primer acierto no se cobra nada. Si se conserva, los cobros cuentan parejas de otros aciertos conservados. Esta distinción es necesaria porque $\binom{d}{3}$ puede superar a $B(d)$.

En el desarrollo de $F_p(h)$ el modo cero es $\theta_p=\gamma+O(n^{-u})$ y cada modo $0<|a|\le p/2$ tiene coeficiente de módulo $\le1/(2|a|)$ por la geométrica y el seno. La rotación solo cambia la fase. El módulo de $\mathbb E e^{2\pi i h x}$ es $\Lambda_H(x)\le\min(1,(2H\|x\|)^{-2})$. Para uno o dos modos no nulos, la suma de las frecuencias dista al menos $Q^{-2}$ de los enteros, por coprimalidad. En las $O(n)$ ternas esto cuesta $O(n Q^4 H^{-2}\log^2(2n))$.

Para tres modos no nulos fijos $a,b,c$, resto el entero más cercano $l$ a $a/p+b/q+c/r$. Los primos son impares para $n$ grande, de modo que $l\in\{-1,0,1\}$. Con $A_0=a-lp$ se tiene
$$
 j=A_0qr+bpr+cpq,\qquad
 (A_0q+bp)(A_0r+cp)=A_0j+bcp^2 .
$$
Como $j\equiv aqr\not\equiv0\bmod p$, también $A_0j+bcp^2$ es no nulo. Para $p,l,j$ fijos una factorización con signos determina $q,r$ porque $A_0\ne0$. El entero es de tamaño polinómico en $n$, por lo que hay $n^{o(1)}$ posibilidades uniformemente. En efecto, para cada $\epsilon>0$ el factor $a'+1$ correspondiente a la potencia $\ell^{a'}$ se acota por $\ell^{\epsilon a'}$ para $\ell$ grande, con una constante por cada uno de los primos restantes. El coste en $j$ se acota por
$$
 \sum_{j\ne0}\min(1,(X/|j|)^2)\le4X,\qquad X=Q^3/H,
$$
por comparación integral. Sumar en $p,l$ prueba (21). La suma sobre modos cuesta un factor $O(\log^3(2n))$, absorbible en $n^{o(1)}$. Las dos potencias de error son $0{,}98+2\eta$ y $0{,}98+\eta$, estrictamente menores que $1-3\sigma$. El término con tres ceros aporta $(1+o(1))\gamma^3$ por terna.

La cota de síntesis del §3.1 sigue dando $\mathbb E(S_h-\gamma s_P)^2\ll\gamma n^{-u}$. Por Chebyshev la probabilidad de $S_h>0{,}3\gamma$ es $O(n^{-u}/\gamma)$ y, por (A), $Z(A_h)=O(n)$ uniformemente. El coste de descartar es $o(n\gamma^3)$ porque $4\sigma<u$. Algún traslado de masa admisible da por tanto $Z(A_h)\ge\gamma^3(Z(P)-o(n))$. Aquí (A) se utiliza en el perfil libre con error $o(1)$ normalizado y para la cota uniforme $O(n)$, sin pedir $N^2=o(n\gamma^3)$.

Si en cada tamaño grande una familia satisface $d_0 Z(A)\le n\gamma^3$ para toda elección y parte de masa $\le0{,}3\gamma$, resulta $\liminf w_*\ge s^2/2-1/d_0$. Con $z=25/173$, la serie $s=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ da $s>0{,}291$. Así las cotas inferiores superan $0{,}0006738$ para $24$ y $0{,}0219323$ para $49$. La suma hasta grado diez de la serie de $\exp(1+0{,}0219323)$ supera $10000/3599$. En consecuencia bastarían, respectivamente, para mejorar $1/e$ y bajar de $0{,}3599$. La hipótesis se formula aquí sin separación.

## 5. Intentos de falsación y límites de la conclusión

* **Parejas repetidas.** En $n=10^6$ tomo los primos $(769,811,877,919)$ y las clases $(231,18,123,81)$ en las listas iniciales sin rotar. Cumplen las dos separaciones, la masa y (9), que aquí solo usa $a=b=1$. Hay exactamente dos posiciones de grado tres, $1000$ y $806963$. Comparten $877,919$ y su diferencia es $877\cdot919$. Para esa pareja $L_{pq}=1$ y todas las frecuencias mínimas son inferiores a uno. Resulta $J(C)=1$. Sería erróneo imponer la condición de pareja al total de los sitios antes de maximizar el subconjunto o contar ambos sin la restricción. Es un caso finito, no una obstrucción asintótica.
* **Borrado y ancla.** Los controles recorren incidencias con una pareja común a varios puntos, cuatro monedas de marca no deterministas, masas desiguales y borrados simultáneos. Comprobaron los dos momentos condicionales de la masa y la esperanza de los registros rivales por pareja aun en el punto de grado cuatro. En los traslados se dan seis casos con al menos tres etiquetas conservadas en un origen y el ancla ausente. Entonces el cobro anclado allí es cero. En (C) se había cambiado el mecanismo y se contaban registros aislados de peso $\lambda_d$, sin exigir ancla.
* **Rotaciones y cuantificadores.** Un tope uniforme para todas las rotaciones sería especialmente fuerte. Dadas clases libres sobre una parte de masa $\le0{,}3\beta$, se pueden ordenar los primos $p_i$ de menor a mayor y dar a sus clases coordenadas $(i-1)\lceil1/t\rceil$ mediante rotaciones distintas. En efecto $i\le p_i s_C$ y esas coordenadas son $\le0{,}3(1+t)\alpha p_i$, dentro de la lista eventualmente. Así la separación de coordenadas no limita por sí sola el perfil si se pueden adaptar las rotaciones. Para aplicar (C) basta una familia prefijada por tamaño.

No hay en lo anterior una estimación superior para $J(C)$ de orden $n\beta^3$, una construcción de listas que cumpla (13) ni una conclusión incondicional nueva sobre $\varepsilon_n$.

## 6. Ampliaciones de este revisor que necesitan nueva revisión

Estas propuestas son independientes del dictamen sobre B-176. Todas las mejoras para el problema siguen requiriendo un tope uniforme que está abierto. Escribo $P_2=s^2/2$ para la masa límite de parejas por entero en la banda completa.

### 6.1. Mejor comparación por grados

Si la izquierda de (C) es $\le K+o(1)$, entonces para cada entero $k\ge2$,
$$
 \liminf_n w_*\ \ge\ \frac{2\big((2k-1)P_2-3K\big)}{k(k+1)} .
 \tag{D}
$$
En efecto, para $L=2k-1$ se tiene punto a punto
$$
 L\binom d2-\min(d,L) B(d)\le\frac{k(k+1)}2(d-1)_+ .
$$
El doble de la holgura es $(d-1)_+(d-k)(d-k-1)$ si $d\le L$ y $(d-1)_+(k-1)(k-2)$ en caso contrario. Ambos son no negativos para grados enteros. Sumar y aplicar (A) y (C) da (D). Para $k=2$ se recupera $P_2-K$. Para $k=3$, la cota $(5P_2-3K)/6$ implica $\limsup\varepsilon_n<0{,}3599$ ya con $K=1/38$, y $<0{,}36$ con $K=1/37$. Se mantienen ambas separaciones y los borrados del §5 original.

### 6.2. Una sola aparición por pareja sin recortar la banda

Sea $J_1(C)$ el máximo de §2 de esta revisión si se pide además que **en los registros elegidos** toda pareja tenga $pq\ge n^{0{,}75101}$ y aparezca a lo sumo una vez. No se restringen los productos de parejas que nunca figuran. La unicidad ya viene de $L_{pq}=1$ en este rango, para $n$ grande, pues $t\log n(n/(pq)+1)=O(n^{-0{,}00001}\log n)=o(1)$.

Pongo $x=0{,}01101/u=1101/37000$ y
$$
 b_0=\frac{x^2}{4}-\frac{x^3}{6}+\frac{x^4}{8}<0{,}000217073 .
$$
Afirmo que, si el máximo de $J_1(C)/(n\beta^3)$ sobre $\mathcal C_{\rm sep}$ es $\le K+o(1)$, vale (D) cambiando $K$ por $K+(2k-1)b_0$. Con ello **cualquier $K$ fijo** sigue dando una mejora estricta de $1/e$ al escoger $k$ grande, pues $P_2>3b_0$. Con $k=3$ y $K=1/39$ basta incluso para $0{,}3599$.

Para verlo, en la prueba de (C) se omiten antes del traslado las ternas que contienen un producto menor. Se pierde a lo sumo
$$
 L\sum_{p<q,\ pq<n^{0{,}75101}}\left(\frac{n}{pq}+1\right)
 \le (L b_0+o_L(1))n .
$$
En efecto, los unos cuestan $O_L(N^2)=o(n)$. Para los recíprocos, la fórmula de primos del §1 permite pasar a la integral doble en exponentes con densidad $da\,db/(ab)$. Basta encajar la región entre uniones de rectángulos de una malla fija, pasar al límite en $n$ y luego afinar la malla. La frontera tiene área cero y la diagonal pesa $o(1)$. Al escribir $a=u+y$, $b=u+z$ y usar simetría y $(u+y)(u+z)\ge u(u+y+z)$ resulta la cota
$$
 \frac12\int_0^{0{,}01101}\frac{r}{u(u+r)}\,dr
 =\frac{x-\log(1+x)}2\le b_0 .
$$
La última desigualdad es la serie alternada hasta el término de cuarto grado. Se pierde $L b_0$ en el lado derecho de (C) y se concluye por la misma comparación puntual. Para la cifra más ajustada, $s>0{,}29105$ da
$$
 \frac{5(0{,}29105)^2/2-3(1/39+5b_0)}6>0{,}0219323 .
$$
La condición adicional es útil porque, fijado un primo, los otros dos primos de sus registros forman un emparejamiento.

### 6.3. Separaciones mayores para la mejora estricta

Se puede probar una variante de §6.2 con diferencias mínimas mayores, a costa de un factor constante. Dados $D>0$ y $0<\xi\le0{,}3$ fijos, basta un tope $J_1(C)\le (K+o(1))n\beta^3$ para algún $K$ fijo, solo en las selecciones de $\mathcal C_{\rm sep}$ con
$$
 s_C\le\xi\beta,\qquad
 |p-q|\ge X=\frac{D\log n}{\beta},\qquad
 |z_p-z_q|\ge Y=\frac{D\log n}{t}.
 \tag{E}
$$
En particular, por la separación de coordenadas, entre los primos $\le R$ de cualquier selección de (E) hay a lo sumo $1+\beta R/(D\log n)$ etiquetas. Esta variante da una mejora estricta de $1/e$ sin conservar el cálculo de $1/39$.

Doy primero la estimación de primos que se usa aquí. Todo intervalo de longitud $X$ contiene $O(X/\log X)$ primos. Para $z=\lfloor X^{1/6}\rfloor$, sean $\mu$ la función de Möbius, $\varphi$ la de Euler y
$$
 G=\sum_{r\le z}\frac{\mu(r)^2}{\varphi(r)},\qquad
 y_r=\frac{\mu(r)}{\varphi(r)G},\qquad
 \lambda_d=d\sum_{d\mid r,\ r\le z}\mu(r/d)y_r .
$$
Por inversión, $\sum_{d\le z,\ r\mid d}\lambda_d/d=y_r$, $\lambda_1=1$ y $|\lambda_d|\le d$. En un primo $m>z$ se tiene $(\sum_{d\le z,\ d\mid m}\lambda_d)^2=1$. Al sumar este cuadrado sobre el intervalo, el redondeo cuesta $O(z^4)$ y el coeficiente de $X$ es
$$
 \sum_{d,e\le z}\frac{\lambda_d\lambda_e}{\operatorname{mcm}(d,e)}
 =\sum_{r\le z}\varphi(r)y_r^2=\frac1G
$$
por $\gcd(d,e)=\sum_{r\mid d,\ r\mid e}\varphi(r)$. Se tiene $G\ge\sum_{r\le z}\mu(r)^2/r\ge \frac14\sum_{r\le z}1/r$. Basta descontar los múltiplos de cuadrados con $\sum_{j\ge2}j^{-2}\le3/4$ por comparación integral. Añadir los primos $\le z$ completa la cota.

Vuelvo a (C) con las omisiones del §6.2. Se quitan además de antemano las ternas que contengan primos a distancia $<X$. Cuestan $O_L(n X n^{-u})=o_L(n)$ por la cuenta de parejas. Se retiene cada ofrecido con probabilidad $\delta t$ para una constante $0<\delta<\xi$ que se fijará según $D,\xi$, independientemente de $L$. En los traslados admitidos la masa condicional tiene media $\le0{,}295\delta\beta+3n^{-u}$, por lo que satisface el nuevo límite salvo probabilidad $o(1)$. Los demás costes de la poda siguen siendo $o_L(n\beta^3)$, incluida la frecuencia mínima original.

Se borra el primo mayor de cada conflicto de (E). Los conflictos internos de coordenadas cuestan $o(\alpha^2)$ por pareja en media, pues $\alpha Y/n^u=o(\alpha^2)$. Para los externos se emplea
$$
 G_p=F_p\min\left(1,\delta t\!\sum_{\ell<p}F_\ell
     \left(1_{p-\ell<X}+1_{|z_p-z_\ell|<Y}\right)\right).
$$
Por el resto chino y la cota de primos en intervalos,
$$
 \mathbb E G_p\ll\delta t\left(\alpha^2 X/\log X+\alpha Y\,\pi(p)/p\right)
 \le c_D\delta\alpha
$$
para $n$ suficientemente grande. Es crucial promediar también la oferta del competidor cercano en valor primo. La probabilidad condicional de que se retenga entre los ofrecidos, por sí sola, no daría esta separación.

La cota (B) da un coste principal $\le3c_D\delta\alpha^3 U$ para las tres etiquetas, antes de multiplicar por $(\delta t)^3$. La constante relativa no depende de $L$. Fijamos $\delta$ con $3c_D\delta\le1/2$. Repitiendo (C), ahora con máximo sobre (E), se obtiene
$$
 \max_C\frac{J_1(C)}{n\beta^3}
 \ge \frac{\delta^3}{2}\left(
   \frac{1}{3n}\sum_y\min(D_P(y),L)B(D_P(y))-Lb_0\right)-o_L(1).
$$
Basta entonces usar (D) con $K$ sustituido por $2K/\delta^3+(2k-1)b_0$. El orden de elección de las constantes permite tomar $k$ grande al final.

### 6.4. Densidades mayores mediante el ancla mínima

En la variante de §7 de B-176 con listas intervalo y **sin separación**, supongo que para cada $n$ grande existe una familia con $d_0 Z(A)\le n\gamma^3$ para todas las partes de masa $\le0{,}3\gamma$ y todas sus elecciones. Para $0<\sigma\le0{,}10$ fijo, $\gamma=n^{-\sigma}$ y $D=(3\sigma-0{,}02)_+$ propongo
$$
 \liminf_n w_*
 \ \ge\ P_2-\frac1{d_0}
          -\frac{D^2}{24(v-D/3)^2}.
 \tag{F}
$$
La pérdida adicional se anula incluso en $\sigma=1/150$. Estos son algunos extremos condicionales. Cada fila vale también para exponentes positivos menores bajo el tope correspondiente a su propia densidad.

| $\sigma$ | $d_0$ | Inferior estricta para $\liminf w_*$ | Consecuencia |
|---|---|---|---|
| $0{,}01$ | $49$ | $0{,}0219310$ | $\limsup\varepsilon_n<0{,}3599$ |
| $0{,}02$ | $49$ | $0{,}0216609$ | $\limsup\varepsilon_n<0{,}36$ |
| $0{,}027$ | $24$ | $0{,}0000016$ | $\limsup\varepsilon_n<1/e$ |
| $0{,}10$ | $49$ | $0{,}0017006$ | $\limsup\varepsilon_n<1/e$ |

**Prueba propuesta.** Fijo $0<\eta<0{,}001$ y $H=\lfloor n^{1-\eta}\rfloor$. Ahora $h$ es suma de cuarenta enteros independientes uniformes en $[0,H)$. Descarto $y>n-40H$ con coste $o(n)$ en el perfil libre. En cada posición designo el primo **menor** como ancla. Ordeno las otras dos etiquetas de cada registro, de modo que $p<q<r$, y solo conservo los registros con
$$
 q^3 r\le n^{T},\qquad T=2-3\sigma-2\eta.
$$
Sigue valiendo el cobro por parejas posteriores al ancla para cada traslado.

Con uno o dos modos no nulos, el módulo de la media exponencial es a lo sumo $(Q^2/H)^{40}$ por separación y las cuarenta geométricas. Por tanto se paga $O(n(Q^2/H)^{40}\log^2(2n))=o(n\gamma^3)$ porque $40(1-2v-\eta)>0{,}36>3\sigma$. Con los tres modos no nulos se usan solamente dos factores geométricos, acotando el resto por uno. Se aplica la factorización del §4 de esta revisión a los registros conservados. Para cada $p$ fijo,
$$
 p^2qr\le q^3r\le n^T,\qquad
 \sum_{j\ne0}\min\left(1,\left(\frac{n^T}{pH|j|}\right)^2\right)\le\frac{4n^T}{pH}.
$$
Así, para cada elección de modos, el coste es $\ll n^{o(1)}n^T s_P/H$. Sumando los coeficientes resulta $n^{1-3\sigma-\eta+o(1)}=o(n\gamma^3)$. Los modos cero siguen aportando $(1+o(1))\gamma^3$ por registro.

La varianza sigue acotada por $\mathbb E(S_h-\gamma s_P)^2\ll\gamma n^{-u}$, condicionando en los otros treinta y nueve sumandos. En el suceso $S_h>0{,}3\gamma$ vale $S_h\ll S_h-\gamma s_P$ por el margen de masa. Además $|A_h|\le Q S_h$ y por la cuenta de parejas
$$
 Z(A_h)\le (n/2+Q^2) S_h^2 .
$$
Por ello descartar las masas altas cuesta $O(n\gamma n^{-u})=o(n\gamma^3)$, pues $2\sigma<u$. Con la cota trivial $Z(A_h)\ll n$ y solo Chebyshev este último paso no cubriría $\sigma=0{,}10$.

Falta descontar los registros con $q^3r>n^T$ antes del factor $\gamma^3$. Cada uno usa una pareja de primos mayores $q,r$ en un punto donde el ancla está determinada, por lo que para cada pareja se pierden a lo sumo $n/(qr)+1$ registros. El redondeo cuesta $o(n)$. Como en el §6.2, la suma de recíprocos se controla por la integral en exponentes. Sean $a=\log_n q$, $b=\log_n r$, $x=v-a$ e $y=v-b$. La zona omitida se incluye en
$$
 0\le y\le x,\qquad 3x+y\le D_\eta,\qquad
 D_\eta=(4v-T)_+ .
$$
El triángulo de vértices $(0,0),(D_\eta/3,0),(D_\eta/4,D_\eta/4)$ tiene área $D_\eta^2/24$. En él $ab\ge (v-D_\eta/3)^2$ y $v-D_\eta/3>u$. La pérdida por entero se acota, salvo $o_\eta(1)$, por $D_\eta^2/[24(v-D_\eta/3)^2]$. En el perfil minimizante, comparar el promedio de los registros conservados con el tope hipotético y aplicar (A) da (F) con $D_\eta$ en lugar de $D$. Primero se pasa al límite inferior en $n$, luego se hace $\eta\downarrow0$. Esto evita exigir una traslación de tamaño comparable con todo el intervalo.

El control obtiene las constantes con una cota inferior racional de $s$ por la serie hasta grado quince y el exponencial truncado en grado diez. La mejora respecto al intervalo abierto de §7 se refiere al objetivo de pérdida libre. No prueba la estimación original sin descartar registros para los exponentes mayores.

## 7. Reproducción y alcance documental

Encargo `B-182`, clave `957ef6388b2585d18c5e6c979511661082eea082d805a00438242656ae06cafa`, reserva en `9b92c2fd7b71ac2891da781d39c18a51e394f1a4` y copia `r20/lectura_separadas` en `9759702e8dbbad6e9dda9627314cd74e7a33eac9`. Versiones de estado, prioridad y catálogo `24/6/43`. Sin remoto, con `main` igual a la copia inicialmente. La diferencia desde la reserva solo afecta a la instantánea del catálogo. La ficha y el relevo de B-176 se cotejaron con las huellas. Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo y las fuentes de la ficha. La lectura del diario, del historial de intentos y de los antecedentes fuera de la prueba es parcial.

| Fuente a partir de `research/` | SHA-256 |
|---|---|
| [B-176, informe](../../packets/listas_intervalo/informe.md) | `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224` |
| [B-176, programa](../../packets/listas_intervalo/verificar.py) | `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a` |
| [B-171, informe](../../packets/ofertas_fijas/informe.md) | `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515` |
| [B-171, alcance](../../packets/ofertas_fijas/alcance.md) | `dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0` |
| [B-171, programa de contraste](../../packets/ofertas_fijas/verificar.py) | `9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203` |
| [Revisión de B-171](../listas_fijas/dictamen.md) | `0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3` |
| [B-166, §1](../../packets/poisson_minimo/informe.md) | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| [B-162, recuento de primos](../ley_grado/informe.md) | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| [B-72, comienzo del §1](../../packets/adversaria/informe.md) | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |

Las nueve huellas se repitieron sobre la base de reserva, la cabeza de la copia y la instantánea posterior de `main` `695a9f71ef4a7055b01f498abcf3091e0a9428ac` (`25/6/44`), sin diferencias. La transferencia de B-171 usa sus recuentos, la criba y el anclaje. No uso la ley al final de su §6.

Ejecuté desde la raíz con Python 3.12.14 los seis primeros comandos también con `-O`. En las dos modalidades los tres controles normales terminaron con código 0, los tres casos adversos con 10, con idéntica salida estándar por caso y sin salida de error.

~~~sh
python3 -B research/reviews/separadas/control.py
python3 -B research/reviews/separadas/control.py --self-test
python3 -B research/packets/listas_intervalo/verificar.py
python3 -B research/packets/listas_intervalo/verificar.py --self-test
python3 -B research/packets/ofertas_fijas/verificar.py
python3 -B research/packets/ofertas_fijas/verificar.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier research/reviews/separadas/control.py --strict-warnings --json
git diff --check
python3 -B tools/check_public.py
~~~

El [control independiente](control.py) tiene SHA-256 `aa0088ae3a33527690409f5a890a01d7d1d067038883dcf679ed192c26c816cd`. Las salidas propias fueron

~~~text
CONTROL_OK J=1 densidades=4 grados=10023 escenarios=16384 con_núcleo=36 condicionales=33 traslados=3001 sin_ancla=6 cribas=96 órdenes=18 modos=3840 inversas=3336 intervalos=12
VIOLATION: J = 1 sitios = 2
~~~

Huellas SHA-256 de las salidas estándar, incluido el salto de línea final.

| Programa | Normal | `--self-test` |
|---|---|---|
| B-182 | `ef48426e2c0d468cd77689161cc6bab317552bb453e71cdea775dcb25bd7f290` | `cad0e30a9209601257fbc9baf7761ed7f7dd73815a5ca7965b75f77f9dd44398` |
| B-176 | `efa495957d2025b2e80a07c566b8363b5fed7aa9bd77a3ffafb926a553c7376a` | `06d1e82606a9204b877a906d5b4b631581853a553cff7934a818ace2bfcc91bb` |
| B-171 | `b305802bf05e1738d05b97a8499f474f210d45d2fc163e0c29968b4e45ef2247` | `1c17faa561132d9abe64d2969ca6582af8b81829bb81507ceeff4a808549a9a3` |

El caso adverso propio exige falsamente que se puedan contar las dos posiciones del ejemplo de §5. Los originales detectaron respectivamente el acierto en $2109$ y la falsa independencia de tres ofertas. La poda del control propio recorre un sistema abstracto de diez etiquetas, retenciones de probabilidad $1/2$, marcas de probabilidades $1$ y $3/4$, masa no uniforme y frecuencia mínima dos. Para el ensayo de traslaciones se usaron $n=6000$, $H=1501$, seis primos y listas rotadas de densidad nominal $2/5$. En la prueba de modos se recuperan los denominadores desde los divisores con signo. Estas mallas prueban cuentas finitas y no sustituyen los pasos asintóticos.

El examen `lint-verifier` dio `PASS` sin errores ni avisos. Pasaron `git diff --check` y el control público local, que contó 1731 archivos, 330 módulos, 161 lemas y objetivos, 41 investigaciones y 7 reservas. Como los dos ficheros son nuevos y no están en el índice, también comprobé los espacios con `git diff --check --no-index /dev/null RUTA` para cada uno, sin diagnósticos y con el código 1 propio de la diferencia. No se ejecutó Lean ni se modificaron sus fuentes. La evidencia es una revisión de prueba escrita y controles de cálculo locales.

**Siguiente ensayo.** Para el tope de §6.2, en la fila $x=b_p+kp$ unir $q,r$ si un $k$ del tramo da exactamente los tres aciertos, con los tres productos admitidos. Los registros elegidos en esa fila forman un emparejamiento. Bastaría acotar la suma sobre $p$ de los tamaños de los emparejamientos máximos por $O(n\beta^3)$. Conviene intentar refutar primero este mayorante con muchas parejas fijas $\{q_i,r_i\}$ que se repitan para numerosos terceros $p_j$. En el modelo abstracto con todas las ternas $\{q_i,r_i,p_j\}$ y $m$ índices de cada tipo, los emparejamientos de las filas $p_j$ suman $m^2$ mientras que una familia que no repite parejas admite a lo sumo $m$ registros. Falta averiguar cuánto de esa diferencia puede darse con las congruencias y las dos separaciones.
