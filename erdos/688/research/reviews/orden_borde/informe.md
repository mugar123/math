# B-173 · Coste de la criba en una ventana sobre la raíz

**Dictamen favorable sobre [B-169, §§6–7](../frontera_altos/informe.md).** Para toda subfamilia de los primos $\sqrt n<p\le n$ se cumple
$$
 M/128\le C_{\rm ind}\le C\le14M.
$$
Para **todos** los primos $L\sqrt n<p\le\min(H\sqrt n,n)$, $1\le L<H$, las tres cantidades tienen orden
$$
 R(L,H)=1+\log\!\left(\frac{\log(2H)}{\log(2L)}\right)
$$
con constantes absolutas. La superior vale para todo $n\ge2$ y extremos incluso variables. La inferior usa el teorema externo que detallo en §4 y vale para cada par fijo a partir de $n_0(L,H)$. Puede ser falsa con extremos móviles. Para $L$ fijo la divergencia a infinito equivale a $H(n)\to\infty$. No encontré un error en las afirmaciones de B-169. Mi §6 propone constantes mejores y queda fuera del dictamen.

## 1. Identificación y alcance

Codex, revisión matemática independiente de `lectura_borde`, 26 de diciembre de 2026. B-169 es de `dictamen_frontera`, sobre una observación de `dictamen_criba` en la revisión de B-163 de `poisson_altos`. Reserva B-173 como revisor, clave `77e4d829f721464e97aec268542d8f07c6f763d933a0986e5884de8e32019e97`, base de reserva `aa7bf58bfe6651416b879e88783548ffefec3a15`. La copia y `main` al inicio estaban en `b477451e1971f17a336b975429f2fd19ba428a80`, versiones 19/5/30, sin remoto. Desde la reserva solo había cambiado el catálogo.

Empecé por reconstruir la estimación de un determinante y comprobar si una misma función indicadora servía para un arco cerrado a través de cero. Busqué refutaciones quitando la frecuencia cero de forma incorrecta, contando dos veces un extremo, conservando el centro de la caja ancha en la estrecha o permitiendo crecer el número de formas en el teorema externo. El criterio de parada era reconstruir ambas cotas con el orden exacto de los cuantificadores o aislar el primer fallo.

| Fuentes locales | SHA-256 |
|---|---|
| [B-169, informe](../frontera_altos/informe.md) | `2daee29d213124ec9f0b4919e33a2e16494fa9d0e8bddcb4cb095f9668982dbd` |
| [B-169, control](../frontera_altos/control.py) | `5e54ac29b0da2e76c07dbac5addb9c1ae4893c5f51f6b059cdc2c9c400633715` |
| [Primera revisión de la criba](../criba_altos/informe.md) | `dd6f38a31a9653478284b6f108799ff3031c447db6216d6feab2dc66d9bd9dec` |
| [B-163](../../packets/poisson_altos/informe.md) | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| [Alcance de B-163 y B-167](../../packets/poisson_altos/alcance.md) | `7c93fb698e767679f5ac6887ac1b690f19baf652d9d739d578cad4d83aaf9185` |
| [B-75](../../packets/universales/informe.md) | `b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9` |
| [B-79](../../packets/menus/informe.md) | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |

Leí estos textos completos y las instrucciones, el estado y el obstáculo. La lectura del catálogo, el diario, los intentos, los programas anteriores a B-169 y la fuente externa fue selectiva. De B-75 (4), B-79 (3) y B-163 (4)–(6) solo se necesita la parte determinista. No reviso de nuevo las leyes de los menús.

## 2. Cómo comparar las tres cantidades

En $I=\{1,\ldots,n\}$, $n\ge2$, sea $E$ la media uniforme. Para $f:I\to\mathbb R$ y $S_z=\sum_{x\equiv z\bmod p}f(x)$ defino
$$
 Q(f)=\sum_{p\in\mathcal P}\frac n{p^3}\sum_{z\bmod p}
       \left|\frac pn S_z-Ef\right|^2,\qquad
 \nu=\sum_{p\in\mathcal P}\frac n{p^2}\sum_{j=1}^{p-1}\delta_{j/p}.
$$
Aquí $\mathcal P$ es cualquier subfamilia indicada al inicio. $C$ es el supremo de $Q(f)/E(f^2)$ para $f\ne0$, $C_{\rm ind}$ su restricción a indicadores y $M$ la máxima masa de $\nu$ en un arco cerrado de radio $1/n$ del círculo. Hay máximo por la finitud del soporte. Con $e(u)=\exp(2\pi i u)$ y $F(\theta)=\sum_{x\in I}f(x)e(x\theta)$, se obtiene
$$
 \sum_{j=1}^{p-1}|F(j/p)|^2=p\sum_z S_z^2-\left(\sum_z S_z\right)^2,\qquad
 Q(f)=n^{-2}\int |F|^2\,d\nu.                                      \tag{1}
$$
La primera igualdad se obtiene incluyendo las $p$ frecuencias por ortogonalidad y restando la trivial exactamente una vez por primo. En particular la misma $f$ interviene en todos los sumandos.

En un intervalo centrado de longitud $\Delta$ el valor central de $|F|^2$ no supera la media más $\int 2|FF'|$ sobre él. Para centros $\Delta$-separados se suman los intervalos de interiores disjuntos y Parseval con Cauchy da $(1/\Delta+4\pi n)\sum_x f(x)^2$. En un bloque $P<p\le2P$ se puede tomar $\Delta=1/(4P^2)$, pues la diferencia circular de fracciones reducidas distintas es al menos la inversa del producto de denominadores. Para toda la banda tomo $\Delta=1/n$ y pondero con $\nu$. En cada punto la suma de pesos de los intervalos que lo contienen es a lo sumo $M$ porque su radio es $1/(2n)$. Por (1) resulta $C\le(1+4\pi)M\le14M$.

Fijado un centro máximo $t$, reparto los $\lceil n/8\rceil$ primeros $x$ por octantes semiabiertos de $\{tx\}$. Alguno contiene al menos $\lceil n/64\rceil$ puntos. Elijo de él exactamente esa cantidad para $Y$. Para cada átomo $\theta$ del arco tomo $\delta\equiv\theta-t\bmod1$ con $|\delta|\le1/n$. Las fases $\{tx\}+x\delta$ de $Y$ caben en un intervalo real de longitud
$$
 \le 1/8+(\lceil n/8\rceil-1)/n\le1/4 .
$$
Esta cota usa la oscilación de $x\delta$ para un único $\delta$ a la vez. Vale también si los representantes cruzan cero. Proyectar sobre la dirección central de ese intervalo da $|F(\theta)|^2\ge |Y|^2/2$ para $f=1_Y$. Así $Q(1_Y)/E1_Y\ge M|Y|/(2n)\ge M/128$. Para $n=2$ los dos levantamientos del punto opuesto dan la misma fase y el átomo solo se cuenta una vez. La familia vacía da tres ceros.

## 3. Superior uniforme en los extremos

Pongo $B_d(y)=\sum_{1\le w\le y,(w,d)=1}1/w$, $\mathcal H=B_1$ y $\Pi_d(y)=\prod_{\ell\le y,\ell\nmid d}(1-1/\ell)^{-1}$ sobre primos, con $\Pi=\Pi_1$.

**Progresiones.** En $N\ge1$ enteros consecutivos, $m$ valores primos mayores que $\sqrt N$ de $r+du$, $d\ge1$, $(r,d)=1$, satisfacen
$$
 m B_d(\sqrt N)\le14N.                                               \tag{2}
$$
Tras trasladar índices a $[1,N]$ y ajustar $r$, sea $G$ la suma exponencial de los índices elegidos. Para $q\le\sqrt N$ libre de cuadrados y coprimo con $d$, el cero $u_0$ de la progresión módulo $q$ deja $(u-u_0,q)=1$ para cada índice elegido. La suma de $G(j/q)e(-ju_0/q)$ sobre $j$ invertibles vale $m\mu(q)$ porque por el resto chino cada factor primo aporta $-1$. Para $q=1$ aporta $m$. Cauchy da energía al menos $m^2/\varphi(q)$. Esas frecuencias reducidas tienen separación circular $\ge1/N$, luego la energía total es $\le14Nm$ por §2. La suma de $1/\varphi(q)$ sobre los módulos usados domina $B_d(\sqrt N)$ al agrupar cada $w$ por su radical $q$ y extender todas sus series geométricas. Se obtiene (2), incluido $m=0$.

**Parte coprima truncada.** Se tiene $\Pi(y)\asymp\log(2y)$ para $y\ge1$. En efecto, cada potencia prima en $(m,2m]$ aporta al menos el logaritmo de su primo a $\log\binom{2m}m$. La suma diádica da $\sum_{\ell^k\le y}\log\ell=O(y)$. Al expresar $\log(\lfloor y\rfloor!)$ mediante esas potencias, sustituir los pisos por $y/\ell^k$ cuesta $O(y)$. El aporte de $k\ge2$ es $O(y)$ por convergencia de $\sum_{j\ge2}\log j/(j(j-1))$. Por comparación integral se obtiene $\sum_{\ell\le y}(\log\ell)/\ell=\log y+O(1)$ para $y\ge2$. Sumación parcial da $\sum_{\ell\le y}1/\ell=\log\log y+c_0+O(1/\log y)$ y los términos restantes de $\log\Pi$ suman $O(1)$.

La descomposición única de $w\le y$ en su parte coprima con $d$ y la soportada en los primos de $d$ hasta $y$ da
$$
 B_d(y)\le\Pi_d(y),\qquad \mathcal H(y)\le B_d(y)\Pi(y)/\Pi_d(y).
$$
Así $B_d(y)\asymp\Pi_d(y)$ uniformemente, incluso si todos los primos hasta $y$ dividen $d$. Para $1\le x\le y$ se sigue
$$
 \frac{B_d(y)}{B_d(x)}\ll\frac{\Pi_d(y)}{\Pi_d(x)}
 \le\frac{\Pi(y)}{\Pi(x)}\ll\frac{\log(2y)}{\log(2x)}.                  \tag{3}
$$
En particular $B_d(\sqrt N)\gg B_d(N)$. Sustituir en (2) prematuramente la suma coprima por $(\varphi(d)/d)\mathcal H(\sqrt N)$ perdería esta comparación.

**Determinantes con signo.** Supongo $n\ge16$ y fijo $t$. El hueco circular mínimo entre los $\lfloor\sqrt n\rfloor+1$ múltiplos consecutivos de $t$ desde cero es a lo sumo $1/(\lfloor\sqrt n\rfloor+1)$, también cuando coinciden. Al restar los índices y reducir su aproximación elijo un par que mantengo fijo en todos los bloques, con $(d,h)=1$, $d\ge1$, $e_0=dt-h$ y $\lambda=\max(d,n|e_0|)\le\sqrt n$. Puede haber varias elecciones válidas.

Para $P=L\sqrt n\,2^i$, $i\ge0$, en el bloque $(P,2P]$ truncado, levanto $j$ de modo que $|j-pt|\le p/n$. Para cada clase el levantamiento es único, y un primo puede contribuir varias clases. Pongo $v=dj-hp$. Se obtiene
$$
 (v,d)=1,\quad 0<|v|\le4\lambda P/n,\quad |v-pe_0|\le2dP/n.
$$
En efecto $p>d$, $p\nmid j$, y $v=0$ daría $p\mid d$. Fijado $v$ se tiene $hp\equiv-v\bmod d$, una única clase reducida incluso si $d=1$, y cada $p$ determina $j$. Para $\lambda=d$ basta el bloque entero. Para $\lambda>d$ el intervalo de los $p$ tiene longitud a lo sumo $4dP/\lambda$ para ambos signos de $e_0$. En ambos casos los índices de paso $d$ caben en $N=\lceil4P/\lambda\rceil+2$ enteros consecutivos. Se cumplen
$$
 \max(4L,|v|)\le 4P/\lambda\le N\le7P/\lambda,\qquad
 N\le4P+3<p^2
$$
por $\lambda^2\le n$, $p>P$ y $p\ge5$. Se puede completar el intervalo de índices para (2).

Por (2)–(3) y el peso máximo $n/P^2$, el bloque aporta por $v$ a lo sumo un múltiplo absoluto de $n/(\lambda P B_d(\max(L,|v|)))$. Sumar $n/(\lambda P)$ sobre los $P\ge n|v|/(4\lambda)$ cuesta $\le8/|v|$. Además $P<H\sqrt n$ da $|v|\le4H$. Para cada signo, los $1\le |v|\le L$ coprimos con $d$ suman en la mayoración $B_d(L)/B_d(L)=1$. La cola satisface
$$
 \sum_{L<w\le4H}\frac{B_d(w)-B_d(w-1)}{B_d(w)}
 \le\log\frac{B_d(4H)}{B_d(L)}
 \le O(1)+\log\frac{\log(2H)}{\log(2L)}.
$$
El primer paso integra $1/x$ entre sumas consecutivas y el segundo usa (3) y $\log(8H)\le3\log(2H)$. Ambos signos cuestan a lo sumo el doble. Para $n<16$ basta acotar la masa de todos los átomos. Queda la superior uniforme de (7) de B-169.

## 4. Inferior para cada ventana fija

**Entrada externa.** Cotejé el [teorema 1.6 de Tao y Teräväinen, versión 4](https://arxiv.org/abs/2107.02158v4), *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, 9 de noviembre de 2023, p. 5, su contexto y §9 en el texto extraído facilitado. El SHA-256 de ese texto es `66078a398d313d689ce0565ea4fed0494ebc240ed03f7d37c6c2a77968f4d44d`. Acepto el teorema externo como entrada. No contrasté el binario ni reconstruí la prueba de los autores o la de Manners [33] de la que advierten tras 1.4.

En dimensión dos, para una lista de $r$ formas afines enteras con partes lineales de norma $\le B$ independientes **dos a dos** y constantes de módulo $\le BN$, se tiene en todo cuerpo convexo $\Omega\subset[-N,N]^2$
$$
 \sum_{(d,k)\in\Omega\cap\mathbb Z^2}\prod_i\Lambda(\psi_i(d,k))
 =\operatorname{vol}(\Omega\cap\{\psi_i>0\ \forall i\})\prod_q\beta_q
 +O_{r,B}\big(N^2(\log\log N)^{-c}\big),
$$
con $N,B,r$ enteros positivos, $c=c_{r,B}>0$, $\Lambda$ nula fuera de los positivos y $\beta_q$ la proporción de pares módulo el primo $q$ que evitan todos los ceros, dividida por $(1-1/q)^r$. Aquí $B$ es el parámetro llamado $L$ en el artículo. Se usa $N\to\infty$ con $B,r$ fijos. La observación 9.3 plantea una extensión, sin establecer esa uniformidad.

En ambas cajas las formas son homogéneas primitivas positivas y el área es un múltiplo de $N^2$ acotado inferiormente por una constante positiva del sistema y la caja. Si hay $s$ rectas distintas de ceros módulo $q$, la unión tiene $1+s(q-1)$ puntos. Se comprobará la admisibilidad para cada $q$. Fuera de los primos divisores de determinantes de pares se tiene $s=r$, de modo que
$$
 \beta_q=(1-1/q)^{-r}\left(1-r/q+(r-1)/q^2\right)=1+O_r(q^{-2}).
$$
El producto converge a un valor positivo. Las potencias primas propias hasta $O_B(N)$ son $O_B(\sqrt N\log N)$ contando por exponentes. Cada nivel de cada forma tiene $O(N)$ puntos en la caja, lo mismo que cada igualdad entre dos formas distintas. Quitando todos esos pares con el peso máximo $O_{B,r}((\log N)^r)$ se pierde $o_{B,r}(N^2)$. El término principal da por tanto pares con todas las formas primas distintas para **cada** escala suficientemente grande. La constante del producto y la proporción del área afectan al umbral, pero una vez obtenido un par no intervienen en el peso que se cuenta.

**Término creciente.** Fijo $D=\lceil L\rceil$, $U=\lfloor H/5\rfloor$. Si $U<D$ entonces $H<5D\le10L$, y si $H<100$ también $R$ queda acotada absolutamente. En el otro caso uso los pares primitivos $D\le u\le U$, $1\le v\le u$. Para cada primo $q\le U^2$ elijo independientemente un $r_q$ uniforme fuera de los residuos que anulan $ur_q+v$ para algún par con $(2u)^4\le q$. Hay a lo sumo $J(J+1)/2\le\sqrt q/4$ exclusiones, con $J=\lfloor q^{1/4}/2\rfloor$, porque cada $u$ protegido es menor que $q$. Sean $s_q$ las exclusiones reales y $s_q=0$ para primos no sorteados.

Conservo cada par que evita el cero en todos los sorteos. Cuando $q\mid u$ el par no puede fallar. Tampoco falla si está protegido. En los demás casos falla con probabilidad $\le1/(q-s_q)$. La probabilidad de sobrevivir es al menos
$$
 \prod_{q\le(2u)^4}\left(1-\frac1{q-s_q}\right)\gg\frac1{\log(2u)}.
$$
Los factores añadidos en primos no sorteados solo reducen la cota. Al dividir por $1-1/q$ queda $1-s_q/((q-1)(q-s_q))$, positivo y $1-O(q^{-3/2})$, de modo que el producto de cocientes tiene cota inferior absoluta. Se usa después §3.

Sea $S(y)=\sum_{u\le y}\varphi(u)$ con $\varphi(1)=1$. En el cuadrado de lado $\lfloor y\rfloor$ la proporción de parejas no coprimas es a lo sumo $\sum_{j\ge2}j^{-2}\le3/4$. La simetría y $\lfloor y\rfloor\ge y/2$ para $y\ge1$ dan $S(y)\ge y^2/32$. Para $g(y)=1/(y^2\log(2y))$, el peso esperado es al menos un múltiplo absoluto de
$$
 \sum_{D\le u\le U}\varphi(u)g(u)
 = S(U)g(U)-S(D-1)g(D)+\int_D^U S(y)(-g'(y))\,dy
 \ge \frac1{16}\log\frac{\log(2U)}{\log(2D)}-O(1).
$$
En efecto $S(D-1)\le D^2$ y $-g'(y)\ge2/(y^3\log(2y))$. Se tiene $\log(2U)\ge\frac12\log(2H)$ para $H\ge100$ y $\log(2D)\le2\log(2L)$. Para $R$ mayor que cierta constante absoluta hay pues una familia no vacía $\mathcal A$ de peso $\sum_{\mathcal A}u^{-2}\gg R$. No se ha supuesto independencia entre la supervivencia de pares distintos.

Para las formas $ud+vk$ de $\mathcal A$, los vectores primitivos distintos del primer cuadrante son dos a dos independientes. El par $(r_q,1)$ atestigua admisibilidad para $q\le U^2$. Para $q>U^2$ hay menos de $q$ rectas y la unión no cubre el plano. Tomo
$$
 X=\lceil\sqrt n\rceil,\quad X\le d\le 2X,\quad X/100\le k\le X/2,
 \quad N=2X,\quad B=2U.
$$
La caja tiene área $49X^2/100$. Dado el par garantizado arriba, cualquier primo $p=ud+vk>d$ implica $(d,k)=1$, pues ese máximo común divisor divide a $p$ y no supera $d$. Tomo $1\le h<d$ con $hk\equiv-1\bmod d$. Entonces $j=(hp+v)/d$ es entero y $0<j<p$ por $v<p$. Se cumple
$$
 L\sqrt n\le uX<p\le(5/2)uX\le5u\sqrt n\le H\sqrt n,\qquad
 0<j/p-h/d=\frac{v}{dp}\le\frac1{d^2}\le\frac1n .
$$
La cota del desplazamiento usa $vd\le ud<p$. Los primos son $\le n$ eventualmente. Su peso en un solo arco es $\ge\frac1{25}\sum_{\mathcal A}u^{-2}\gg R$. Redondear $X$ hacia arriba extiende la prueba a todo $n$ grande.

**Término constante.** Para todo $1\le L<H$ fijo, también cuando $H-L$ es muy pequeño, uso $A=\lceil L^2\rceil$, $\delta=\min(H-L,L)/4$, y las $A$ formas $p_i=id+k$, $1\le i\le A$. Se cumple la independencia dos a dos y $(0,1)$ módulo cualquier primo evita todos los ceros. El número de direcciones es $\min(q,A)$. La caja
$$
 (L+\delta)\sqrt n\le k\le(L+2\delta)\sqrt n,\qquad
 \delta\sqrt n/(2A)\le d\le\delta\sqrt n/A
$$
tiene área $\delta^2 n/(2A)$ y sirve con $N=\lceil2L\sqrt n\rceil$, $B=A+1$. Eventualmente $d>1$ y todos los primos obtenidos satisfacen
$$
 L\sqrt n<p_i\le (L+3\delta)\sqrt n<\min(H,2L)\sqrt n,\qquad p_i\le n .
$$
Como antes $(d,k)=1$, tomo $h$ con la misma congruencia y $j_i=(hp_i+1)/d\in[1,p_i-1]$. Aunque la corrección $1/(dp_i)$ puede superar $1/n$, la sucesión $j_i/p_i=h/d+1/(dp_i)$ es decreciente y
$$
 \frac{j_1}{p_1}-\frac{j_A}{p_A}=\frac{A-1}{p_1p_A}<\frac1n
$$
por $A-1<L^2$. Vale también para $A=1$. Al centrar en $j_1/p_1$ entran todas las frecuencias y suman al menos $A/(4L^2)\ge1/4$. En el intervalo de valores acotados de $R$ esto da la constante absoluta requerida. Se completa la inferior de (7) y §2 la transmite a las dos normas.

## 5. Qué se puede deducir para extremos móviles

Fijo $L$. Si $H(n)\to\infty$, para cualquier objetivo $T$ elijo primero un $H_0>L$ fijo con $c_1 R(L,H_0)>128T$, donde $c_1$ es la constante inferior de $M$. Para $n\ge n_0(L,H_0)$ y $H(n)\ge H_0$ la inclusión y la positividad prueban que las tres cantidades superan $T$. En sentido inverso, toda subsucesión con extremo acotado tiene las tres acotadas por §3. Si $H(n)$ es solo no acotado, existe una subsucesión que tiende a infinito. Por tanto las tres cantidades son acotadas exactamente cuando $H(n)$ es acotado, y tienden a infinito exactamente cuando $H(n)$ lo hace.

Para $L=1$ y $H(n)=n^{b-1/2}$ con $b>1/2$ fijo esto recupera la divergencia en todo $n$ grande de B-169 §6. Para cada $T$ los testigos de la caja creciente requieren a lo sumo $U^2$ primos, de masa recíproca $\le U^2/\sqrt n$. Incluso la ventana completa con $H(n)=\log n$ tiene masa recíproca $O(\log\log n/\log n)$ por la fórmula de §3 y da divergencia.

Hay tres límites precisos.

* En $n=m^2$, $L=1$ y $H(n)=1+1/n$ la ventana está dentro de $(m,m+1/m]$ y es vacía. Luego no vale una inferior absoluta uniforme para todos los extremos y tamaños grandes.
* Si también se mueve $L$, por ejemplo $L=n^{1/8}$ y $H=2L$, la superior es acotada aunque $H\to\infty$.
* El teorema externo no proporciona aquí una tasa cuando crece la lista. Para $H=\sqrt n$ y $L=1$ hay divergencia y cota superior $O(1+\log\log n)$. No queda demostrada una inferior de ese orden. Si se permite $H$ mucho mayor que $\sqrt n$, el truncamiento en $n$ mantiene la misma familia y $R(1,H)$ puede exceder cualquier múltiplo de esa superior.

## 6. Ampliación propia pendiente de revisión independiente

Esta sección no interviene en §§2–5. Para indicadores de **tamaño libre** propongo, para toda $\mathcal P$ de §2 y todo $n\ge2$,
$$
 \frac{M}{10}\le C_{\rm ind}\le C\le\frac{3M}{2}.                     \tag{4}
$$
La exigencia de tamaño exactamente $\lceil n/64\rceil$ se mantiene únicamente con la constante de §2.

**Inferior por rotación de un sector.** Para $n\le9$ basta un conjunto de un elemento. En (1) su cociente es $\nu(\mathbb R/\mathbb Z)/n\ge M/n$. Para $n\ge10$ tomo $m=\lceil n/3\rceil$, de modo que $1/3\le m/n\le2/5$. Para un centro máximo $t$ y $\alpha$ uniforme en el círculo sea
$$
 Y_\alpha=\{1\le x\le m:\|tx-\alpha\|\le1/6\},\qquad
 F_\alpha(\theta)=\sum_{x\in Y_\alpha} e(x\theta),\qquad
 D_m(u)=\sum_{x=1}^m e(xu).
$$
El tamaño medio es $m/3$. Las proyecciones en los dos armónicos $e(\pm\alpha)$ de $F_\alpha(\theta)$ como función de $\alpha$ son $\frac{\sqrt3}{2\pi}D_m(\theta\mp t)$ por integración sobre cada sector. Por ortogonalidad
$$
 \int_0^1 |F_\alpha(\theta)|^2\,d\alpha
 \ge\frac{3}{4\pi^2}\left(|D_m(\theta-t)|^2+|D_m(\theta+t)|^2\right).
$$
Las dos sumas contra $\nu$ coinciden por la simetría $j\longleftrightarrow p-j$, incluso si los arcos se solapan. Si $\|u\|\le1/n$, la fórmula de la serie geométrica, $\sin z\le z$ y el decrecimiento de $\sin z/z$ en $(0,\pi)$ dan
$$
 |D_m(u)|\ge\frac{n}{\pi}\sin(\pi m/n).
$$
En $[1/3,2/5]$ la función $\sin^2(\pi r)$ es cóncava y en cada extremo supera o iguala $(9/4)r$, ya que sus valores son $3/4$ y $(5+\sqrt5)/8$. Por (1)
$$
 C_{\rm ind}\frac{m}{3n}
 \ \ge\ \int_0^1 Q(1_{Y_\alpha})\,d\alpha
 \ \ge\ \frac{3M}{2\pi^4}\sin^2(\pi m/n)
 \ \ge\ \frac{27 M m}{8\pi^4 n}.
$$
El primer paso vale también para los conjuntos vacíos. Así $C_{\rm ind}\ge81M/(8\pi^4)\ge M/10$ en este rango, usando $\pi<22/7$.

**Superior por un núcleo de soporte corto.** En $[-1,1]$ sea $K(u)=1/2+\cos(\pi u)$. Escribo
$$
 A(a)=\int_{-1}^1 K(u)\cos(\pi a u)\,du.
$$
Se tiene $\int K^2=3/2$, $A(0)=A(1)=1$ y $A(a)\ge1$ para $|a|\le1$. Para la última afirmación basta $0<a<1$. La razón
$$
 r(u)=\frac{1-\cos(\pi a u)}{1-\cos(\pi u)}
     =\left(\frac{\sin(a z)}{\sin z}\right)^2,\qquad z=\pi u/2,
$$
es creciente para $0<u\le1$. En efecto $u r'(u)/r(u)=2(a z\cot(a z)-z\cot z)\ge0$ porque la derivada de $z\cot z$ es $(\sin z\cos z-z)/\sin^2 z<0$ en $(0,\pi/2]$. Como $K$ cambia de positivo a negativo en $2/3$, el producto $K(u)(1-\cos(\pi u))(r(u)-r(2/3))$ es no positivo en $[0,1]$, por continuidad en cero. Integrar y usar $A(0)=A(1)$ da $A(0)-A(a)\le0$.

Tomo $c=(n+1)/2$, $a_x=2(x-c)/n$ y
$$
 G(s)=\sum_{x=1}^n\frac{f(x)}{A(a_x)} e((x-c)s).
$$
Por paridad de $K$ se tiene $\int_{-1}^1 K(u)G(\theta+u/n)\,du=e(-c\theta)F(\theta)$. Cauchy da
$$
 |F(\theta)|^2\le\frac32 n\int_{\theta-1/n}^{\theta+1/n}|G(s)|^2\,ds .
$$
Aunque $c$ pueda ser semientero, $|G|^2$ es periódico y su integral en el círculo es $\sum_x |f(x)/A(a_x)|^2\le\sum_x f(x)^2$. Integrar la última cota de $|F|^2$ contra $\nu$ y cambiar el orden de integración cuesta a lo sumo la multiplicidad ponderada $M$. Por (1) queda la superior de (4).

## 7. Comprobaciones y relevo

El [control nuevo](control.py), SHA-256 `963f4ca4a4a4e8ee0bd5bbbb87d299e7b1584a2df53ac1c689d49a8269e39951`, usa enteros y fracciones de la biblioteca estándar sin importar controles anteriores.

* Para $2\le n\le13$ recorre todas las subfamilias, incluida la vacía, y todos los indicadores no vacíos. Se indexa por $0,\ldots,n-1$ trasladando las clases. El máximo de los arcos se alcanza en la malla de extremos por estar incluidos los bordes. Se comprueba aparte el centro cero, donde solo aparece $p=n$ primo y hay $\min(2,n-1)$ frecuencias. Para $D$ múltiplo común de $n$ y todos los primos, la matriz de $D^2nQ$ tiene entradas $\sum_p(D/p)^2(p1_{p\mid x-y}-1)$. La norma espectral elevada a cuatro se acota por la máxima suma absoluta por fila de su cuarta potencia, comprobando la superior nueva para todos los vectores en estos casos. Para $n\ge10$ se calcula además la media de §6 por la probabilidad exacta de seleccionar dos puntos, $(1/3-\|(x-y)t\|)_+$.
* En seis ventanas se enumeran primero los determinantes de cada signo, se invierte la congruencia para $p$ y se contrasta el resultado con los numeradores dados por pisos y techos. Se prueban las dos ramas de $\lambda$, empates, recortes y la serie geométrica. Para la cola coprima se ensaya también otra mayoración agrupando los $w$ por $2^j\le B_d(w)/B_d(L)<2^{j+1}$. Cada grupo cuesta a lo sumo dos por suma de incrementos. Se incluye un $d$ divisible por todos los primos hasta 227 y se verifica que $B_2(3)/B_2(2)>\mathcal H(3)/\mathcal H(2)$, lo cual impide esa comparación exacta sin constante.
* En las cajas anchas se usan $(d,k)=(135,67),(587,293),(203,101)$ con $U=8,17,10$ respectivamente. El residuo $r_q=d/k\bmod q$ existe en todos los sorteos. Se comprueba que respeta la protección y que el peso de los supervivientes alcanza la esperanza calculada por el producto de probabilidades. Los mismos pares dan formas primas distintas, y se ensaya el indicador prescrito por recuento en clases.
* En la ventana estrecha $L=9/4$, $H=37/16$, $n=11800^2-1$, se obtiene $A=6$, $d=30$, $k=26831$, $h=19$. Los seis primos son $26861,26891,26921,26951,26981,27011$. En $t=17012/26861$ se recogen las seis frecuencias. Con el centro antiguo $19/30$ se pierden todas, pues $dp_i<n$ y cada distancia es al menos $1/(dp_i)$. Ese es el fallo deliberado. Se prueban además $A=1,3$ y los dos lados de cada cuadrado. Estos cálculos no prueban el teorema externo ni los límites.

Con Python 3.12.14, desde la raíz de la copia, ejecuté para cada ruta de la tabla los cuatro comandos siguientes.

~~~sh
python3 -B "$F"
python3 -B "$F" --self-test
python3 -B -O "$F"
python3 -B -O "$F" --self-test
~~~

| F | SHA-256 de la salida positiva |
|---|---|
| `research/reviews/orden_borde/control.py` | `b43abaabdddc680582201982eb2fa74752d724f3c21fecc022547141efafc59c` |
| `research/reviews/frontera_altos/control.py` | `cd187b25b529892b6467ecb4ff38069b89d3b4924480ce73ae748bc0adca0c64` |
| `research/reviews/criba_altos/control.py` | `e1ded9b76d3e0950fb5789b3d7da9cb977fad4b1bfc0f072fe96bf424a211b80` |
| `research/packets/poisson_altos/verificar.py` | `4daff635718e683a0b9bf4856d0401c7851cbd01546b1936a483d99c9c95df15` |

Los dos últimos programas tienen SHA-256 `270cbc6d8d4cebe65496762ff4ab6951a5cd4e096587e8a9b0950acf5e4ed472` y `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9`. Los cuatro dieron códigos 0, 10, 0, 10, sin salida de error y con salidas idénticas con y sin optimización. Se reprodujeron las tres huellas positivas anteriores. El programa nuevo produjo las siguientes salidas.

~~~text
CONTROL_OK anchas=12 arcos=856 bloque=3616 empates=86 estrechas=9 familias=72 formas=32 incrementos=6713 indicadores=189824 locales=24 negativos=6658 positivos=6658 promedios=36 protegidos=19 recorte=3518 vacías=12
VIOLATION: centro 19/30 n 139239999 frecuencias 0 esperadas 6
~~~

Pasaron `git diff --check` y `python3 -B tools/check_public.py` en la copia asignada con 1666 archivos, 322 módulos, 157 lemas y objetivos, 32 investigaciones y 4 reservas. El cotejo de espacios con `git diff --check --no-index` frente a `/dev/null` no dio diagnósticos en ninguno de los dos archivos nuevos. En la referencia local `ad781585608e7345bdfa08bc2ef79eac4786cdc9`, versiones 20/5/31, se mantienen las fuentes, la ficha y la reserva de B-173. El cambio de estado afecta a B-166 y B-168. La entrega solo añade este informe y el programa. No ejecuté Lean ni la verificación global.

**Alcance para Erdős 688.** En el problema se elige una clase por cada primo $n^c<p\le n$ para cubrir $[1,n]$. Esta criba suma sobre todas las clases de cada primo contra una función común. La divergencia impide usar la misma constante absoluta en la estimación cuadrática al extender la banda hasta la raíz. Es compatible con la ley en norma uno de B-163 obtenida por recorte de extremos. No obliga a acertar menús de masa positiva ni acota por sí sola el segundo momento en toda la banda. Las dos preguntas permanecen abiertas y la cota general $1/e$ se mantiene.

**Siguiente ensayo.** Someter §6 a otra revisión, en particular las dos proyecciones cuando los arcos se solapan y el signo del núcleo en el tercio exterior. Para investigar la banda completa con $L=1$, el primer paso que falta es justificar un número creciente de formas con control simultáneo del error y del producto local, o encontrar un método que evite esa dependencia. La observación 9.3 sola no basta.
