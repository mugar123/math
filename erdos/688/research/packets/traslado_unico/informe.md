# B-334 · Un único traslado y cuotas en cualquier parte del conjunto

**Pregunta.** ¿Se puede elegir la parte que se quiere estudiar después de desplazar todas las clases, separar las frecuencias y fijar los emparejamientos? La respuesta es afirmativa si se admite una ventana de restos algo más ancha que en B-332. Se puede exigir a la vez que dos sitios nunca compartan dos colores.

**Alcance.** Condición necesaria de primer orden para que la pérdida tienda a cero. La prueba es escrita. No excluye la condición, ni mejora todavía la constante. Los controles del fichero adjunto verifican cálculos y pasos finitos, no los límites. Se parte de las ideas de B-331 §§3 y 4.2 y B-332 §§2–5. La novedad principal es el paso de un control por color a un control de **dos colores** bajo el mismo traslado, §§3 y 4. La curvatura de una función racional sustituye la independencia que se perdería al condicionar en el traslado.

## 1. Enunciado

Escribo $I=[1,n]\cap\mathbb Z$, $X_p(x)=1_{x\equiv a_p\bmod p}$, $s_U=\sum_{p\in U}1/p$, $D_U=\sum_{p\in U}X_p$. Las clases iniciales son arbitrarias. Sean

$$
 u=0.36790,\quad v=0.36795,\quad b=0.36800,\quad
 R=(n^u,n^v]\cap\mathbb P,\quad Q=(n^v,n^b]\cap\mathbb P,
$$
$$
 L=n^b,\quad \beta=\sqrt{L/n}=n^{-0.316},\quad
 H=\lfloor n^{0.999}\rfloor,\quad M=\lfloor n^{0.002}\rfloor,\quad
 B=\lfloor n^{0.3661}\rfloor,\quad K=\lfloor n^{0.105}\rfloor,\quad D_0=n^{0.260}.
$$

Sean $r=D_R,\ d=D_Q$ y $w=n^{-1}\sum_{x\in I}(r(x)+d(x)-1)_+$. Supongamos $w\to0$ en alguna sucesión con $n\to\infty$. Sea $k\to\infty$ entero con $kw\to0$ y $k\le n^{0.001}$. Siempre se puede tomar, por ejemplo, la parte entera de $\min(w^{-1/2},n^{0.001})$, interpretando $0^{-1/2}=+\infty$.

**Teorema.** Existe un entero $|T|\le H$, aplicado a todas las clases, y un conjunto de etiquetas $S\subset Q$, con $\mathcal E\subset\binom S2$, tales que se cumplen a la vez las propiedades siguientes. Denoto $b_i=[a_i+T]_i$, resto no negativo.

* Los restos $b_q$ de $q\in S$ son distintos, están en $[1,B]$ y
$$
 |S|\le n^{0.052},\qquad s_S=(1+o(1))\beta s_Q,\qquad
 \left|\binom S2\setminus\mathcal E\right|\le n^{0.1035}.                 \tag{1}
$$
Para cada $q\in S$, los números
$$
 [h(b_q-b_l)l^{-1}]_q,\qquad \{q,l\}\in\mathcal E,\quad 0<|h|\le K          \tag{2}
$$
son todos distintos y pertenecen a $[D_0,q-D_0]$. Además, en cada $\{q,l\}\in\mathcal E$,
$$
 |a/q+a'/l|\ge n^{-b-0.006}\quad
 (|a|,|a'|<M,\ (a,a')\ne(0,0),\ a,a'\in\mathbb Z).                        \tag{3}
$$

* Considérense las incidencias $(e,x)$ con $e=\{q,l\}\in\mathcal E$, $x\in I$, $x\equiv b_i\bmod i$ para $i=q,l$. Se quitan $o(L)$ incidencias. Las demás tienen sitios $x$ todos distintos, cada uno en exactamente dos clases de $S$. Su conjunto $X$ tiene tamaño $(s_Q^2/2+o(1))L$. A cada $x\in X$ se asignan **exactamente $k$ colores** diferentes de $R$, cada uno con $x\equiv b_p\bmod p$. Para cada color, las parejas asignadas forman un emparejamiento, sin repetición de ningún extremo. Para cada pareja de colores hay **a lo sumo un sitio** que lleva ambos.

* Con $C_p(Y)$ el número de sitios de $Y$ que llevan el color $p$, se cumple
$$
 \boxed{\quad\sup_{Y\subset X}\sum_{p\in R}
  \left|C_p(Y)-\frac{k|Y|}{p s_R}\right|=o(kL).\quad}                      \tag{4}
$$
Aquí los conjuntos, las clases y el reparto son comunes a todas las pruebas. No se restringe la forma de elegir $Y$.

La ventana de B-332 era de longitud $\le 2n^{0.296}$ y la de aquí tiene longitud $\le n^{0.3661}$. Aún es $o(q)$ con ahorro de potencia. No pretendo obtener la ventana original con las cuotas (4). Las masas $s_Q,s_R$ tienen límites constantes positivos por la suma de recíprocos de primos. Todas las constantes implícitas pueden depender de las franjas fijas.

## 2. Pesos antes de desplazar

Hasta §6 se trabaja con los sitios originales. Pongo $E=n^{-1}\sum_I$, $A=\{r+d\ge2\}$ y $\lambda=s_Q/s_R$. Para toda familia real acotada por una constante con $\sum_{p\in R\cup Q} c_p/p=0$ se cumple uniformemente
$$
 E1_A\left(\sum c_p X_p\right)^2\ll w+n^{2b-1}.                             \tag{5}
$$
La diagonal cuesta $O(w)$ porque $1_A(r+d)\le 2(r+d-1)_+$. Los productos de dos etiquetas distintas viven en $A$. Por el resto chino sus términos principales suman $-\sum c_p^2/p^2\le0$, y hay $O(n^{2b})$ errores de tamaño $O(1/n)$. En particular sirve para $d-\lambda r$. En
$$
 G=\{r\ge k,\ d\le 2\lambda r\}
$$
tenemos $r>0$ y, para $n$ grande, $G\subset A$. Fuera de $G$,
$\sum_{I\setminus G}\binom d2=o(n)$. En efecto, en $A$ con $d>2\lambda r$ se usa (5) y en el resto de $A\setminus G$ se usa $d\ll k$ y $E1_A d\le2w$.

Llamo admisibles a los pares $e=\{q,l\}\subset Q$ que cumplen (3). Si se infringe (3) ambos coeficientes son no nulos y $|al+a'q|<n^{b-0.006}$. Para $q,a,a'$ fijos hay $O(n^{b-0.006})$ valores de $l$. Se excluyen $O(n^{2b+0.004-0.006})=O(n^{0.734})$ pares. Las sumas indexadas por $e$ de los §§2–5 recorren solo pares admisibles.

Para $x\in G$, $p,s\in R$ y $e=\{q,l\}$ defino
$$
 u_{xp}=X_p(x)/r(x),\quad
 a_{ps,e}=\sum_{x\in G}X_q(x)X_l(x)u_{xp}u_{xs},\quad
 w_{p,e}=\sum_s a_{ps,e},\quad A_e=(\sqrt{ps}\,a_{ps,e})_{p,s\in R}.
$$
Así $\sum_p u_{xp}=1$ y $A_e$ es semidefinida positiva. Por el resto chino dos clases de primos distintos $i,j$ coinciden $n/(ij)+O(1)$ veces. Tres lo hacen a lo sumo una vez, pues $3u>1$. Se sigue que
$$
 \begin{split}
 0\le w_{p,e}\le 1/k,\qquad
 \sum_{e\ni q} w_{p,e}&\ll n^{0.2642},\qquad
 \sum_e w_{p,e}\le C n/p,\\
 \sum_{e\ni q}a_{ps,e}&\ll1,\qquad
 \sum_e a_{ps,e}\ll n/(ps)\quad(p\ne s),\qquad
 \sum_{p,e}a_{pp,e}\ll nw.                                                  \tag{6}
 \end{split}
$$
En la primera suma por extremo se paga $d/r\ll1$ por coincidencia $p,q$. En la fila completa se paga $\ll r$ en la clase de $p$ y $\sum_I X_p r\ll n/p$ por el recuento en parejas. Para $p\ne s$, al fijar además $q$ hay a lo sumo un sitio y se paga $\le d/r^2$. Sin fijar $q$ se paga $\le d^2/r^2$ en cada coincidencia $p,s$. La traza sin factores $p$ cuesta $\le\sum_G d^2/r\ll\sum_A r\ll nw$.

Para $U\subset R$ tomo $c_p=1_{p\in U}-s_U/s_R$, $y_p=c_p/\sqrt p$. Por (5),
$$
 \|y\|^2\le s_R,\qquad \sup_{U\subset R} y^\mathsf T\left(\sum_e A_e\right)y=o(n),       \tag{7}
$$
pues el factor que multiplica a $(\sum c_pX_p)^2$ en cada sitio de $G$ es a lo sumo $d^2/r^2$.

## 3. Curvatura y pares de frecuencias

Escribo $\mathrm e(t)=\exp(2\pi i t)$ y $\|t\|_{\mathbb R/\mathbb Z}$ para la distancia a enteros. Fijo $e=\{q,l\}$ admisible y $\alpha=a/q+a'/l$ para coeficientes como en (3). Fijados también $0<|s_1|,|s_2|<M$ enteros, demuestro
$$
 \#\{(m,m')\in Q^2:|\alpha+s_1/m+s_2/m'|\le n^{-0.95}\}
              \ll n^{0.248}\log n.                                       \tag{8}
$$
La reducción hasta el final de (8) permite que $m,m'$ recorran todos los enteros del intervalo. En un par contado,
$$
 |\alpha m+s_1|\asymp |s_2|m/m',\quad
 c n^{v-b}\le |\alpha m+s_1|\le C n^{0.002+b-v},\quad
 |m'-F(m)|\ll n^{2b-0.95},\qquad F(t)=\frac{-s_2t}{\alpha t+s_1}.
$$
Se obtiene la última cota multiplicando la primera desigualdad de (8) por $mm'$ y dividiendo por $|\alpha m+s_1|$. Parto en $O(\log n)$ intervalos según el signo y bandas diádicas del módulo de $\alpha t+s_1$. En cada uno
$$
 |F''(t)|=\left|\frac{2s_1s_2\alpha}{(\alpha t+s_1)^3}\right|\asymp\gamma,\qquad
 c n^{-0.38015}\le\gamma\le C n^{-0.3618}.
$$
En efecto $n^{-b-0.006}\le|\alpha|\le 2n^{0.002-v}$ y $1\le |s_1s_2|\le n^{0.004}$. La exclusión en (3) evita la degeneración casi lineal.

Recuerdo una prueba del criterio de la segunda derivada. En un intervalo de longitud $\le N$ con $\eta\le|g''|\le C\eta$, $g$ de clase $C^2$, $0<\eta<1/16$, se tiene
$$
 \left|\sum_m \mathrm e(g(m))\right|\ll_C N\sqrt\eta+1/\sqrt\eta.
$$
La derivada es monótona. Con $\delta=\sqrt\eta$, la zona en que dista a lo sumo $\delta$ de un entero es unión de $O_C(1+N\eta)$ intervalos de longitud $\le2\delta/\eta$. Las celdas $[m,m+1]$ que los tocan y los extremos del intervalo cuestan $O_C((1+N\eta)(1+\delta/\eta))$. En cada tramo restante los incrementos $d_m=g(m+1)-g(m)$ son monótonos y, restando un mismo entero, quedan en $[\delta,1-\delta]$. La suma en el tramo cuesta $O(1/\delta)$ por sumación por partes en
$\mathrm e(g(m))=(\mathrm e(g(m+1))-\mathrm e(g(m)))/(\mathrm e(d_m)-1)$.
En efecto, tanto el supremo como la variación total de $(\mathrm e(t)-1)^{-1}$ en ese intervalo son $O(1/\delta)$, integrando para la variación una constante por $\sin^{-2}(\pi t)$. Sumar los tramos prueba el criterio.

Con $V=\lfloor n^{0.12}\rfloor$, el núcleo de Fejér
$$
 \mathcal F_V(t)=V^{-1}\left|\sum_{j=0}^{V-1}\mathrm e(jt)\right|^2
  =\sum_{|j|<V}(1-|j|/V)\mathrm e(jt)
$$
vale al menos $4V/\pi^2$ si $\|t\|_{\mathbb R/\mathbb Z}\le1/(2V)$, por la razón de senos. Para cada $m$ contado hay a lo sumo un $m'$ y se cumple esa condición con $t=F(m)$ porque $2b-0.95=-0.214$. Sumando el núcleo, la cota anterior aplicada a $jF$ da por intervalo
$$
 \ll \frac{n^b}V+\frac1V\sum_{j=1}^V
       \left(n^b\sqrt{j\gamma}+(j\gamma)^{-1/2}\right)
 \ll n^{0.248}+n^{0.2471}+n^{0.1301}.
$$
Esto prueba (8). Si exactamente uno de $s_1,s_2$ es cero, el otro recíproco admite a lo sumo un denominador, por separación $\ge n^{-2b}$ entre recíprocos de enteros distintos. El denominador libre se tratará mediante (6).

## 4. Un traslado para todas las pruebas

Sea $T$ la diferencia de dos uniformes independientes en $\{0,\ldots,H-1\}$. Tomo
$$
 \rho_q=\mathcal F_M((a_q+T-B/2)/q),\qquad \rho_e=\rho_q\rho_l.
$$
En un período de $q$ la media de $\rho_q$ vale uno, ya que $M<q$. Se tiene $0\le\rho_q\le M$. El traslado es uniforme en uno o dos módulos distintos con error relativo $O(n^{2b}/H)$ por residuo, contando períodos de un uniforme condicionado al otro. Por tanto $\mathbf E\rho_e=1+O(n^{2b}/H)$. Además,
$$
 |\mathbf E\,\mathrm e(Tt)|\le \min(1,(2H\|t\|_{\mathbb R/\mathbb Z})^{-2})           \tag{9}
$$
por la serie geométrica, con valor uno en los enteros.

El punto clave es
$$
 \mathbf E\,\mathcal D=o(n),\qquad
 \mathcal D=\sum_{p,s\in R}\left|\sum_e a_{ps,e}(\rho_e-1)\right|.           \tag{10}
$$
En la diagonal basta la última cota de (6) y la media de $\rho_e$. Para $p\ne s$, fijos, escribo $a_e=a_{ps,e}$. Estimo el segundo momento de la suma interior. Para un $e$ fijo la contribución de los $f$ que comparten algún extremo con $e$ a
$\sum_f a_f|\mathbf E[(\rho_e-1)(\rho_f-1)]|$
es $O(n^{0.008})$, por (6) y $\rho_e\le M^2$. Esto incluye $e=f$.

Para $f=\{m,m'\}$ disjunto, desarrollo ambos factores en Fourier. En cada pareja se excluye su modo constante. Los coeficientes tienen módulo $\le1$. Las frecuencias son $\alpha+s_1/m+s_2/m'$ con los modos del §3, permitiendo uno nulo en cada pareja. Cada suma de frecuencias tiene módulo $<1/2$ para $n$ grande. Si su módulo supera $n^{-0.95}$, (9) da $O(n^{-0.098})$. En total por $e$ fijo estos términos cuestan
$$
 \ll n^{0.008-0.098}\sum_f a_f\ll n^{0.1742}.
$$
Si su módulo es menor o igual y $s_1s_2\ne0$, (8) y $a_f\le1$ dan $O(n^{0.008+0.248}\log n)$ al sumar todas las elecciones de modos. Si uno es cero, por el último caso del §3 y la cota por extremo de (6) basta $O(n^{0.008})$. El segundo momento completo es
$$
 \mathbf E\left|\sum_e a_e(\rho_e-1)\right|^2
    \ll n^{0.257}\frac n{ps}=o\left((n/(ps))^2\right),
$$
uniformemente porque $n/(ps)\ge n^{0.2641}$. Cauchy y $\sum_{p,s}1/(ps)=O(1)$ dan (10).

Pongo $A_\rho=\sum_e \rho_e A_e$. Por (7) y (10),
$\sup_U y^\mathsf T A_\rho y=o_{\mathbf P}(n)$, pues el error está acotado por $\mathcal D$. Para controlar la norma en todos los vectores, aparto temporalmente las coordenadas $p$ con
$$
 B_p=\sum_e \rho_e w_{p,e}>2C n/p,
$$
con $C$ el de (6). Se cumple $\sum_{p\ \mathrm{apartado}} B_p\le2\mathcal D$ por la desigualdad triangular. Marco con estrella la restricción a las coordenadas restantes. Para toda familia $t_e\ge0$,
$$
 \left\|\sum_e t_e A_{e,*}\right\|\le
  \max_{p\ \mathrm{restante}} p\sum_e t_e w_{p,e},                         \tag{11}
$$
con cero si no hay coordenadas. Basta Cauchy en cada sitio, con pesos $u_{xp}$ que suman uno. Así $\|A_{\rho,*}\|\le 2Cn$. El coste de suprimir las filas y columnas en la forma cuadrática de $y$ es $\le2\sum_{p\ \mathrm{apartado}} B_p$, por $|c_p|\le1$.

## 5. Conservar las cuotas al elegir etiquetas

Dado $T$ tomo monedas independientes $\xi_q$ con probabilidades $\beta\rho_q\le\beta M$ y pongo $\xi_e=\xi_q\xi_l$. Demuestro
$$
 \mathbf E\left\|\sum_e \xi_e A_{e,*}-\beta^2 A_{\rho,*}\right\|=o(L).       \tag{12}
$$
La restricción de coordenadas solo depende de $T$.

Uso el siguiente hecho de B-331 §3.2 para $Z=\sum_j\zeta_j H_j$ de dimensión $D$, con matrices deterministas $0\preceq H_j\preceq BI$ y monedas independientes de cualesquiera probabilidades. Aquí $B$ en el lema es una cota local de norma, sin relación con la ventana de restos.
$$
 \mathbf E\|Z-\mathbf EZ\|\ll
 \sqrt{B\log(2D)\|\mathbf EZ\|}+B\log(2D).                                \tag{13}
$$
Doy los detalles. Si $X=\sum_j g_j T_j$ con $T_j$ simétricas fijas y $g_j$ normales estándar independientes, integrar por partes contra la densidad gaussiana da
$$
 \mathbf E\operatorname{tr}X^{2h}
 =\sum_{j}\sum_{a=0}^{2h-2}
   \mathbf E\operatorname{tr}(T_j X^a T_j X^{2h-2-a})
 \le(2h-1)\left\|\sum_jT_j^2\right\|\mathbf E\operatorname{tr} X^{2h-2}.
$$
Para la desigualdad, en la base propia de $X$ se acota $|\lambda_s^a\lambda_t^{2h-2-a}|$ por la media ponderada de $|\lambda_s|^{2h-2},|\lambda_t|^{2h-2}$ con pesos $a/(2h-2)$ y $1-a/(2h-2)$ cuando $h>1$. La simetría de las entradas al cuadrado da la cota por $\operatorname{tr}(T_j^2X^{2h-2})$. Para $h=1$ es directa. Iterando con $h=\lceil\log(2D)\rceil$ y tomando raíces $2h$ se obtiene $\mathbf E\|X\|\ll\sqrt{\log(2D)\|\sum_jT_j^2\|}$. Se obtiene lo mismo para signos independientes uniformes $\epsilon_j$ por Jensen en los módulos de las normales. Con $Z'$ copia independiente, la simetría de las diferencias y la desigualdad triangular dan
$$
 x=\mathbf E\|Z-\mathbf EZ\|\le\mathbf E\|Z-Z'\|\le
 2\mathbf E\left\|\sum_j\epsilon_j\zeta_j H_j\right\|.
$$
Aplicando la cota de signos tras fijar las monedas y usando $\sum_j\zeta_j H_j^2\preceq BZ$, resulta $x\ll\sqrt{B\log(2D)(\|\mathbf EZ\|+x)}$. Esto implica (13).

Para (12) basta una partición fija $Q=Q_1\sqcup Q_2$ y los pares admisibles que la cruzan, con cotas uniformes en la partición. En efecto, cada par aparece con probabilidad $1/2$ en una partición por monedas justas, así que para la suma completa se toma dos veces la media de esas diferencias y se usa convexidad de la norma. Pongo $A_{ql,*}=0$ si el par no es admisible. Para un corte fijo y condicionado en $T$, revelo las monedas de $Q_2$. La esperanza condicional de la matriz elegida para el corte es
$$
 Z_2=\sum_{l\in Q_2}\xi_l\left(\sum_{q\in Q_1}\beta\rho_q A_{ql,*}\right).
$$
Su media dado $T$ tiene norma $\le 2CL$ por positividad y (11). Cada paréntesis tiene norma $\ll n^v\beta M n^{0.2642}\ll n^v$ por (6) y (11). La cota (13) da error esperado $o(L)$, uniformemente, puesto que $v<b$.

En el segundo paso la matriz que multiplica a $\xi_q$ es $\sum_{l\in Q_2}\xi_l A_{ql,*}$. Para todo $p,q$ el peso $Z_{pq}=\sum_{l\in Q_2}\xi_l w_{p,\{q,l\}}$ con pesos no admisibles cero es suma de monedas de coeficientes en $[0,1]$, de media $\ll\beta M n^{0.2642}\ll n^{-0.0498}$. Por la cuerda de la exponencial en $[0,1]$,
$\mathbf E(\exp(hZ_{pq})\mid T)\le\exp(O((e^h-1)n^{-0.0498}))$.
Con $h=0.02\log n$, la probabilidad condicional de que alguno supere 800 es $O(n^{-14})$ por la unión. Fuera de ese suceso las matrices tienen norma $\le800 n^v$ por (11). Aplico (13) con media $Z_2$ y tomo esperanza usando $\mathbf E(\|Z_2\|\mid T)=O(L)$ y Jensen. El error esperado es $o(L)$. En el suceso excepcional la matriz elegida y su esperanza condicional tienen norma $O(n)$ por (6), (11) y positividad, de modo que el coste esperado sigue siendo $o(L)$. Queda (12).

Restaurar las filas y columnas apartadas en la forma cuadrática de $y$ cuesta a lo sumo $2\sum_{p\ \mathrm{apartado},e}\xi_e w_{p,e}$, de esperanza condicional $\le4\beta^2\mathcal D$. Por (7), (10)–(12), $\|y\|^2=O(1)$ y Markov, se obtiene
$$
 \sup_{U\subset R}\sum_e\xi_e\sum_{x\in G}X_q(x)X_l(x)
    \left(\sum_{p\in R}c_p u_{xp}\right)^2=o_{\mathbf P}(L),\qquad e=\{q,l\}.     \tag{14}
$$
En particular se pueden retirar incidencias después de ver las monedas. Cada sumando de la izquierda es no negativo.

## 6. Ventana, separación y conflictos

Pongo $S_0=\{q:\xi_q=1\}$. Se tiene $\mathbf E |S_0|\ll\beta n^b/\log n$. Por uniformidad del traslado en uno y dos módulos, $s_{S_0}/\beta=s_Q+o_{\mathbf P}(1)$, pues la diagonal del segundo momento sin normalizar es $O(\beta n^{-v})=o(\beta^2)$. El tamaño cumple (1) con probabilidad tendente a uno. Retiro las etiquetas con $b_q\notin[1,B]$ para formar $S$. En un período uniforme de $q$ la media de $\rho_q$ en el exterior, con denominador **todo $q$**, es $O(q/(MB))=O(n^{-0.0001})$. En efecto, se suma $\ll q^2/(M t^2)$ para distancias circulares $t\ge B/2$ desde $B/2$. La pérdida esperada de masa recíproca es $o(\beta)$. Por la ley de dos módulos el coste esperado de las incidencias de pares retirados en $I$ es $\ll\beta^2 n^{-0.0001}\sum_{q<l}(1+n/(ql))=o(L)$.

La probabilidad de dos restos seleccionados iguales es $\ll n^{2b}\beta^2 M n^{-v}=o(1)$, sumando en su valor común y usando la media uno en uno de los dos módulos. El número esperado de pares de $S$ que no cumplen (3) es $O(n^{0.734}\beta^2)=O(n^{0.102})$. Para dos restos prescritos la probabilidad de seleccionarlos en sus etiquetas es $\ll\beta^2 M^2 n^{-2v}$. Para tres es $\ll\beta^3 M^3/H$ porque $2H$ es menor que el producto de los tres módulos y cada valor de $T$ tiene probabilidad $\le1/H$.

Si los restos son distintos y hay una colisión en (2) para $l\ne m$, entonces
$$
       q\mid h(b_q-b_l)m-h'(b_q-b_m)l.
$$
El entero es no nulo al reducir módulo $l$, pues $0<|b_q-b_l|<l$ y $0<|h|<l$. Fijando $l,m$, los restos y los modos hay $O(1)$ divisores posibles $q>n^v$ por la altura polinómica. Dentro de un mismo par los modos son distintos módulo $q$. Si falla la separación de cero se tiene $q\mid h(b_q-b_l)-jl$ para $|j|\le D_0$. También es un entero no nulo al reducir módulo $l$. En esperanza los pares afectados por estos fallos con restos distintos son
$$
 \ll n^{2b} B^3 K^2 \beta^3 M^3/H
       + n^b B^2 K D_0\beta^2 M^2 n^{-2v}
 \ll n^{0.1033}+n^{0.1013}.
$$
Retiro todos los pares que incumplen (2) o (3). Por Markov se obtiene (1) y se pierden $O(n^{0.1035+1-2v})=o(L)$ incidencias con probabilidad tendente a uno.

Considero las incidencias trasladadas, identificando $x$ original con $x+T$. En los bordes interiores y exteriores de $I$ de longitud $H$ se descartan en esperanza $O(\beta^2(n^{2b}+H))=o(L)$ incidencias, contando primero en tramos fijos antes del traslado. Fuera de $G$ en $I$ se pierden en esperanza $o(L)$ por §2 y la ley de dos módulos. Si un sitio pertenece a $j\ge3$ clases de $S$, se retiran sus $\binom j2\le3\binom j3$ incidencias. El total es $\le 3\binom{|S|}3=o(L)$ por unicidad de ternas. Por el resto chino y (1) hay $(s_Q^2/2+o_{\mathbf P}(1))L$ sitios distintos restantes. En efecto el término de diagonal al desarrollar $s_S^2$ cuesta a lo sumo $n^{1-v}s_S=o_{\mathbf P}(L)$, y el error de redondeo $O(|S|^2)=o(L)$ en las realizaciones consideradas.

Antes de redondear los colores estimo dos costes. Para conflictos por un mismo color en pares distintos con un extremo común, (6) y la cota $\rho_q\le M$ dan
$$
 \mathbf E\sum_{p}\sum_{|e\cap f|=1}\xi_e\xi_f w_{p,e}w_{p,f}
   \ll \beta^3 M^3 n^{0.2642} n\ll L n^{-0.0458}.                         \tag{15}
$$
Para la repetición de una pareja de colores en dos pares disjuntos, se tiene
$$
 \mathbf E\sum_{p\ne s}\sum_{e\cap f=\varnothing}
    \xi_e\xi_f a_{ps,e}a_{ps,f}
 \ll \beta^4 M^4 n^2\left(\sum_{p\in R}p^{-2}\right)^2
 \ll \beta^4 M^4 n^{2-2u}\le n^{0.0082}.                                 \tag{16}
$$
No se presupone que los sitios sean diferentes en estas mayorantes. Solo se usarán para parejas de sitios distintos. Multiplicar (15) por $k^2$ y (16) por $k^4$ sigue dando $o(L)$. Por tanto se puede fijar una realización con todas las pérdidas anteriores $o(L)$, (1)–(3), (14) con error $o(L)$ y esos dos costes ponderados $o(L)$, por convergencia en probabilidad.

## 7. Un solo redondeo

En cada sitio que queda tomo uniformemente $k$ de sus $r$ colores originales, sin reposición, independientemente entre sitios. Cada clase se traslada por el mismo $T$. Para cualquier parte $Y$ de los sitios y $U\subset R$ la esperanza condicional del total asignado a $U$ en $Y$ difiere de $k|Y|s_U/s_R$ en $o(kL)$ uniformemente, por (14) y Cauchy, ya que el número de sitios es $O(L)$. Los pesos $u_{xp}$ se leen siempre en el sitio original.

Sea $C_1L$ una cota fija para la cantidad de sitios. Para $Y,U$ prefijados se revelan uno por uno los $k$ colores de cada sitio de $Y$. Cada incremento de la esperanza condicionada tiene módulo $\le1$. En efecto, dos continuaciones se emparejan por la permutación que intercambia las dos posibles elecciones en ese sitio y los totales difieren a lo sumo en uno. Un incremento centrado acotado por uno tiene momento exponencial a parámetro $t$ a lo sumo $\cosh(t)\le e^{t^2/2}$ por convexidad. Iterando y optimizando con las dos orientaciones, el riesgo de un desvío de más de $k^{-1/4} kL$ es a lo sumo $2\exp(-k^{1/2}L/(2C_1))$. Hay a lo sumo $2^{C_1L+|R|}$ elecciones. Como $k\to\infty$ y $|R|=o(L)$, con probabilidad tendente a uno se conservan simultáneamente todas las cuentas con error $o(kL)$. Para cada $Y$ los errores individuales suman cero. El doble del máximo de la suma sobre $U$ es la suma de los valores absolutos. Esto da (4).

En dos sitios distintos la probabilidad de usar el mismo color $p$ es $k^2 u_{xp}u_{yp}$. En un sitio la probabilidad de usar dos colores dados $p\ne s$ es a lo sumo $k^2 u_{xp}u_{xs}$ por muestreo sin reposición. Sumando con (15)–(16), la esperanza de conflictos en pares con un extremo común o en pares disjuntos con dos colores coincidentes es $o(L)$. Una misma pareja de etiquetas no puede repetir ni un solo color en dos sitios diferentes porque tres primos tienen producto mayor que $n$. Fijo un reparto con (4) y $o(L)$ conflictos y borro todos los sitios implicados. Se conservan (4) y el grado exactamente $k$ de cada sitio que queda. Esto completa la prueba.

## 8. Qué bastaría excluir

Dadas solo las etiquetas, los restos y las parejas que cumplen (1)–(3), sea $X_0$ el conjunto de todos sus sitios de pareja exacta, es decir, con exactamente dos etiquetas de $S$ y pareja en $\mathcal E$. Si $w\to0$, entonces para los datos construidos $|X_0\setminus X|=o(L)$. Para **cualesquiera** $Y_1,Y_2\subset X_0$ con $|Y_i|\ge \eta L$ y $\eta>0$ fijo, la misma familia de clases y emparejamientos del teorema tiene, salvo en masa recíproca $o(1)$ de colores, al menos
$$
                       \frac{\eta k L}{2p s_R}
$$
asignaciones en **cada** parte. Basta aplicar (4) a las dos intersecciones con $X$. La masa excepcional puede depender de las partes, con cota uniforme. No se afirma que un solo color funcione para todos los subconjuntos.

Así, para mejorar estrictamente $1/e$ basta poder elegir, en cada candidato, dos partes grandes en que una masa fija de colores no pueda alcanzar simultáneamente más de $C L/p$ visitas, para una constante $C$. Se puede inspeccionar incluso el reparto antes de elegir las partes. En particular se puede aprovechar que los grafos de dos colores apenas se tocan, pues de sus sitios coloreados comparten a lo sumo uno. Si se demuestra la exclusión, se tendría $w\ge\delta>0$ uniformemente para $n$ grande, por contradicción de sucesiones. Para $c=\exp(-1-\delta/2)<1/e<u$, las clases de la franja están admitidas y el exceso no decrece al añadir clases. Por el recuento en clases y la suma de recíprocos de primos, la capacidad dividida por $n$ es $-\log c+o(1)=1+\delta/2+o(1)$. Faltarían al menos $(\delta/2-o(1))n$ enteros para una cobertura. Esto daría $\limsup\varepsilon_n\le c$ por monotonía, aunque el supremo finito no se alcance.

El primer intento de falsación es el de un centro común. Una concentración en un sitio puede dominar el máximo de cuentas de ternas. Aquí un solo sitio recibe a lo sumo $k$ colores y las partes se pueden elegir disjuntas evitando cualquier $o(L)$ sitios conocidos. La estimación de (10) no es un máximo sobre todos los traslados. Tal máximo no se deduce de (9) y se perdería el ahorro al sustituir todos los caracteres por uno. Se demuestra existencia de un traslado y, solo entonces, uniformidad respecto de las partes.

El primer paso pendiente es encontrar dos partes que rompan el reparto de los colores para los **enteros**, o una estimación promediada que lo prohíba. Las condiciones combinatorias por sí solas no aportan esa estimación. Esta franja tiene masa total menor que $0.001$ y no puede aportar por sí sola el $0.0216512475\ldots$ requerido en $c=0.36$. La primera meta de este ensayo es una mejora estricta.

## 9. Procedencia y comprobaciones

Orquestador, rama `r20/traslado_unico`, lote 225 del 27 de diciembre de 2026 UTC. Reserva 77260b96d69869e29ade6c4870fcb90f5e658724, copia 7b9f8145684cbe496ccd99482eb32ac14ea99896, catálogo 134/15/282. Se consultó el obstáculo de la ronda, los §§2–6 de B-332, §§3 y 4.2 de B-331 y los antecedentes B-328 y B-324 en las partes relevantes. Las fuentes matemáticas de partida son los manuscritos de trabajo de esa copia, sin presuponer su validación. Se incluyen las demostraciones utilizadas.

* [B-332](../reciprocidad_cruces/informe.md), SHA-256 bb857d5c19cc874a6da6b6d536047a564458b5186cb3d0da6911f028ddfc6d36.
* [B-331](../dos_aciertos/informe.md), SHA-256 6763a749e92b51647a391f4a3b72f4b857f5088203a3c42f6e1131f0e836286b.

[El control](verificar.py) coteja con racionales los exponentes, el desarrollo de los núcleos y del segundo momento, la desigualdad matricial de pesos y el redondeo para datos pequeños. Incluye mutaciones que deben detectarse también con la optimización del intérprete. La comprobación de los límites requiere leer el argumento anterior.
