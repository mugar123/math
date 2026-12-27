# B-166 · Cuándo una selección de menús reduciría la pérdida de Poisson

Codex, `poisson_minimo`, 26 de diciembre de 2026. Prueba escrita de autor para revisión independiente.

**Resultado principal.** Si una banda fija admite pérdida libre $o(n)$ en una sucesión, para **cada** densidad fija $0<\alpha<1$ se puede reducir estrictamente la pérdida de Poisson con probabilidad tendente a uno sobre esa sucesión. Se elige una clase ofrecida por **cada** primo. Reutilizar el perfil mediante traslaciones cortas da una ganancia de orden $\alpha$ cuando $\alpha$ es pequeña. Con una sola prioridad la ganancia garantizada era de orden $\alpha^2$.

Hay una recíproca cuantitativa a una sola densidad para dos experimentos precisos, el de prioridades trasladadas y el de primos marcados con relleno uniforme. Para el segundo demuestro además que una subfamilia aleatoria de primos con probabilidad fija de retención detecta por sí sola la pérdida libre sublineal. Para la **selección sin restricciones** doy cotas bilaterales y una implicación condicional para $0{,}36$. Sigue abierto si en la banda aritmética se logra una ganancia fija sobre Poisson. El ejemplo de ceros de [B-162, §6](../../reviews/ley_grado/informe.md) tiene el signo contrario.

## 1. Objetivos y cantidades que se optimizan

Sean $1/e<u<v<1/2$ fijos, $P=\{p\text{ primo}:n^u<p\le n^v\}$, $I=[1,n]\cap\mathbb Z$. Para $J\subseteq P$ y una clase $b_p$ por cada $p\in J$, escribo
$$
 X_{p,z}(x)=1_{x\equiv z\bmod p},\quad
 D_b=\sum_{p\in J}X_{p,b_p},\quad s_J=\sum_{p\in J}1/p,\quad
 w_b=E(D_b-1)_+ .
$$
Aquí $E$ promedia en $I$. En traslaciones extiendo las mismas congruencias a todos los enteros. Para los sorteos uso $\mathbb E,\mathbb P$. Con $s_n=s_P$, $s=\log(v/u)$ y $G(t)=t-1+e^{-t}$, defino
$$
 w_*(J)=\min_{b\text{ libre en }J}w_b,\qquad
 w_*=w_*(P),\qquad m_\alpha=\min_{b_p\in M_p,\ p\in P}w_b .
$$
Se sortean independientemente subconjuntos uniformes $M_p$ de $m_p=\lfloor\alpha p\rfloor$ clases sin reposición, no vacíos para $n$ grande. En $m_\alpha$ se ven **todos** los menús antes de decidir. Escribo $q=1-\alpha$. Los límites en $n$ mantienen $\alpha$ fija salvo indicación expresa. Los errores en probabilidad también son válidos en media para pérdidas acotadas.

Los siguientes resultados distinguen las decisiones permitidas.

* En §2, el mínimo sin restricciones satisface
$$
 G(s)-m_\alpha\ \ge\
 e^{-qs}\alpha^3\big[Z_\alpha(s)-w_*\big]-o_{\mathbb P}(1),\qquad
 Z_\alpha(s)=\frac{s^2}2-\frac{1-\alpha s+(\alpha s)^2/2-e^{-\alpha s}}{\alpha^3}.
 \tag{1}
$$
El umbral $Z_\alpha$ crece de $s^2/2-s^3/6$ a $G(s)$. En §6 obtengo también una cota superior uniforme de orden $O_s(\sqrt\alpha\log(2/\alpha))$ para la ganancia cuando primero se hace $n\to\infty$.
* En §§3–4, poniendo $a_j=\alpha q^j$ para $j\ge0$ y $P_\alpha=\prod_{j\ge0}(1-sa_j)$,
$$
 w_*\ \le\ m_\alpha\ \le\
 s-1+P_\alpha+\frac{1-P_\alpha}{s}\,w_*+o_{\mathbb P}(1).
 \tag{2}
$$
El valor $s-1+P_\alpha$ caracteriza la pérdida libre sublineal al optimizar la **media** de las reglas de prioridad de §3. La pendiente óptima de su ganancia en el origen se calcula en §4.
* En §5, si $T$ tiene ley producto de inclusiones $m_p/p$,
$$
 w_*(T)\ \ge\ \frac{\alpha^2}{\alpha+3/2}\,w_*-o_{\mathbb P}(1).
 \tag{3}
$$
El subconjunto puede proceder de los menús. Para la pérdida de una elección completa que marca $T$ y rellena al azar, el umbral correspondiente es $s-1+e^{-qs}(1-\alpha s)$.

**Ensayo y falsación.** Partí de la sugerencia de conservar una clase preferida cuando se ofrece. Busqué refutar que una mejora libre pase con el mismo signo a todas las densidades mediante ese procedimiento. El §2 distingue ambas afirmaciones aun respetando los dos primeros momentos. El criterio de parada era una transferencia cuantitativa que alcanzase el mínimo libre y delimitase la inversa, con las implicaciones para el corte de Erdős. El §7 explicita qué falta.

### Recuentos comunes

Pongo $N=|P|$, $\rho=n^{2v-1}+n^{-u}=o(1)$. Por el resto chino y un redondeo por fila o pareja distinta,
$$
 ED_b=s_J+O(N/n),\qquad E D_b(D_b-1)=s_J^2+O(\rho),\qquad
 w_b=ED_b-1+\mathbb P_I(D_b=0).
 \tag{4}
$$
Aquí $\mathbb P_I$ denota proporción en $I$. En un intervalo de longitud $H$ se reemplaza $N/n$ por $N/H$ y el error del segundo momento por $O(N^2/H+\sum_{p\in P}p^{-2})$. Todas las cotas son uniformes en el perfil y las omisiones.

Uso la cuenta elemental de [B-162, §1](../../reviews/ley_grado/informe.md). Para $\psi(y)=\sum_{p^k\le y}\log p$ se tiene $\psi(y)=O(y)$ sumando diádicamente la aportación de las potencias de $(l,2l]$ a $\log\binom{2l}l\le2l\log 2$ para $l$ potencia de dos. Luego $\pi(y)=O(y/\log y)$ separando en $\sqrt y$. La factorización de $\lfloor y\rfloor!$ da
$y\sum_{p^k\le y}\log p/p^k=y\log y+O(y)$ por la comparación integral y el coste $O(\psi(y))$ de los suelos. Para $k\ge2$ basta la serie convergente $\sum_{l\ge2}\log l/(l(l-1))$. Sumación parcial contra $1/\log y$ da masa $\log(b/a)+O(1/\log n)$ en $(n^a,n^b]$ para exponentes en un compacto de $(0,\infty)$. En particular $s_n\to s<1/3$.

Al cambiar una clase de $p$, la pérdida normalizada o la proporción de un grado dado cambian a lo sumo en $2(1/p+1/n)$. Lo mismo vale para $m_\alpha$ si se sustituye el menú de $p$, comparando un óptimo en cada sentido. Revelando variables independientes, los incrementos de las esperanzas condicionadas tienen media condicional cero y módulo acotado por esas sensibilidades. Son ortogonales, por lo que la varianza es $O(\sum_{p\in P}1/p^2)=o(1)$. Así $m_\alpha=\mathbb E m_\alpha+o_{\mathbb P}(1)$. Una regla aleatoria factible da una cota superior de $\mathbb E m_\alpha$ por su pérdida media. Tomar un elemento uniforme independiente de cada menú da clases uniformes sin condición, con proporción media de ceros $\prod_p(1-1/p)=e^{-s}+o(1)$. En particular
$$
 0\le w_*\le m_\alpha\le G(s)+o_{\mathbb P}(1).
 \tag{5}
$$

## 2. Conservación de una clase y umbral del signo

Se fija un perfil $b$ antes del sorteo. Si $b_p\in M_p$ se elige esa clase. En otro caso se toma una clase uniforme del menú con monedas independientes. La ley marginal de la clase final es
$$
 \gamma_p\delta_{b_p}+(1-\gamma_p)\operatorname{Unif}(\mathbb Z/p),
 \qquad \gamma_p=\frac{m_p-1}{p-1}=\alpha+O(1/p).
$$
En efecto la probabilidad de $b_p$ es $m_p/p$ y las otras son iguales. Hay independencia entre primos. Para una posición $x$, cuando $x\equiv b_p$ la probabilidad de acierto es $\alpha+O(1/p)$, en caso contrario es $q/p+O(1/p^2)$. En promedio en $x$ podemos sustituir cada acierto por una Bernoulli de parámetro $\alpha$ en las filas preferidas activas y agregar en **todos** los primos Bernoulli independientes de parámetros $q/p$. El coste en probabilidad de desacoplamiento es
$$
 O\left(\sum_p p^{-2}+\sum_p E X_{p,b_p}/p\right)=o(1).
$$
Dentro de una fila preferida se paga también la posibilidad de acierto adicional $q/p$. Una Bernoulli de parámetro $t\le1$ difiere de una Poisson del mismo parámetro en norma uno $2t(1-e^{-t})\le2t^2$ al comparar el átomo uno con el resto. Convolucionar por una probabilidad contrae esa norma. Las Poisson se suman por el binomio y cambiar la media en $\epsilon$ cuesta a lo sumo $2|\epsilon|$ por acoplamiento.

Por tanto, si $d$ se sortea con la ley empírica de $D_b$, la ley empírica del grado final tiene distancia $o_{\mathbb P}(1)$ en norma uno a
$$
 \operatorname{Bin}(d,\alpha)+\operatorname{Pois}(qs).
 \tag{6}
$$
Los sumandos son independientes condicionalmente en $d$. Para pasar de la media a la ley observada se usa la varianza de §1 para un número fijo de átomos, y luego la cota de la cola por la media acotada. Los errores son uniformes **en la probabilidad de fallo para cada perfil prefijado**. No se toma una unión de sucesos sobre perfiles que conocen los menús. Por (4), la pérdida resultante es
$$
 s-1+e^{-qs} E(1-\alpha)^{D_b}+o_{\mathbb P}(1).
 \tag{7}
$$

Para $d\ge0$ escribo $R_t(d)=(1-t)^d-1+td$ y $B(d)=\binom d2-(d-1)_+$. La pérdida esperada tras retener cada uno de $d$ aciertos con probabilidad $t$ es $R_t(d)$. Con $d\ge1$ vale $R_t(d)=t\sum_{i=1}^{d-1}(1-(1-t)^i)$, de donde
$$
 t^2(d-1)_+\le R_t(d)\le t(d-1)_+.
 \tag{8}
$$
Las parejas retenidas que **no** contienen al primer acierto retenido se cuentan con
$$
 \Delta_t(d)=\binom d2t^2-R_t(d)
 =t^2\sum_{i=1}^{d-1}(d-i)(1-(1-t)^{i-1})\ \ge\ t^3 B(d).
 \tag{9}
$$
Para la pareja $i<j$ se necesita un retenido anterior a $i$. Las sumas vacías dan cero. En grado cuatro con $t=1/2$ se obtiene $7/16>3/8$. Reemplazar la desigualdad por igualdad en grados altos perdería la mayor parte del efecto de los picos.

Como $E B(D_b)=s^2/2-w_b+o(1)$, (9) da
$$
 E(1-\alpha)^{D_b}\le
 1-\alpha s+\alpha^2s^2/2-\alpha^3(s^2/2-w_b)+o(1).
$$
Usar un óptimo libre en (7) prueba (1). El resto integral de Taylor da
$$
 \frac{s^2}{2}-Z_\alpha(s)
 =\frac{s^3}{2}\int_0^1(1-t)^2e^{-\alpha st}\,dt .
$$
De aquí la monotonía estricta y los extremos de §1. Como $G(s)-Z_0(s)<s^4/24$, una mejora libre sobre Poisson de al menos $s^4/24$ basta para una mejora en **cada** densidad fija.

### Tres controles del signo

**Ceros.** Para $b_p=0$ se tiene $D_b\le2$ en $I$ pues $3u>1$. Entonces $E(1-\alpha)^{D_b}=1-\alpha s+\alpha^2s^2/2+o(1)>e^{-\alpha s}$ eventualmente. Se reproduce la pérdida mayor que la de Poisson de [B-162](../../reviews/ley_grado/informe.md).

**Pico.** Si $w_b=o(1)$, la proporción de posiciones con dos aciertos o más es $o(1)$ y su primer momento también, por $d1_{d\ge2}\le2(d-1)_+$. En (6) queda $\operatorname{Bern}(\alpha s)+\operatorname{Pois}(qs)$ y (7) da $s-1+e^{-qs}(1-\alpha s)<G(s)$. El segundo momento factorial de la ley límite es $s^2(1-\alpha^2)$, mientras que los perfiles siguen cumpliendo (4). Un modelo con los dos momentos exactos tiene masas $s^2/(k(k-1)),s-s^2/(k-1),1-s+s^2/k$ en $k,1,0$ para $k\ge2$. Su pérdida es $s^2/k$ y el tercer momento factorial es $(k-2)s^2$.

**Límite de una recíproca.** Para $Z_\alpha(s)<w<G(s)$, sea $r=s^2/2-w$. La ley de masas
$$
 (1-s+w,\ s-s^2+3r,\ s^2/2-3r,\ r)
$$
en $0,1,2,3$ es válida pues $0<r<s^3/6$. Tiene media $s$, segundo momento factorial $s^2$ y pérdida $w$. Hay igualdad en (9). Para esa ley la expresión de (7) es **mayor** que $G(s)$, aun cuando $w<G(s)$. La frontera (1) es exacta ahí con solo esos momentos. Estos dos modelos de grados no se afirman realizables por clases de enteros. Si se permite variar la densidad hasta uno, (1) y (5) sí dan
$$
 \sup_{0<\alpha<1}\limsup_n (G(s)-\mathbb E m_\alpha)
  =\limsup_n(G(s)-w_*),
$$
y también con ambos límites superiores sustituidos por límites inferiores. Se fija $\alpha$ antes de cada límite en $n$.

## 3. Prioridades trasladadas y ganancia lineal en la densidad

Fijo $2v<\gamma<1$, $H=\lfloor n^\gamma\rfloor$, $K=\lceil\log n\rceil$. Antes de ver los menús y las traslaciones se dan $K$ perfiles libres $b^{(j)}$ de $P$, $0\le j<K$. Pueden ser todos iguales. Se sortean traslaciones $h_j$ uniformes en $\{0,\ldots,H-1\}$, independientes entre sí y de los menús. Para cada $p$ se elige el primer residuo $b^{(j)}_p+h_j\bmod p$ ofrecido, y si faltan todos, un elemento uniforme del menú. Sea $\Gamma_n(\alpha)$ la mínima pérdida **esperada** sobre las listas de perfiles prefijadas. Pongo
$$
 L_\alpha=s-1+P_\alpha,\quad
 C_- = P_\alpha\sum_{j\ge0}\frac{a_j^2}{1-sa_j},\qquad C_+=\frac{1-P_\alpha}{s}.
$$
El producto converge a un valor positivo porque $\sum a_j=1$ y $s<1$. Afirmo
$$
 L_\alpha+C_- w_*-o(1)\ \le\ \Gamma_n(\alpha)\
 \le\ L_\alpha+C_+w_*+o(1).
 \tag{10}
$$
La cota superior da (2) por concentración de $m_\alpha$. La inferior se refiere a $\Gamma_n$, que puede ser mayor que $\mathbb E m_\alpha$. Para $\alpha$ fija, $\Gamma_n(\alpha)-L_\alpha\to0$ en cualquier sucesión si y solo si $w_*\to0$ en esa sucesión.

### Cálculo del átomo cero

Si las primeras $K$ propuestas son distintas módulo $p$, la probabilidad condicional en las traslaciones de usar la prioridad $j$ es
$$
 \frac{m_p}{p-j}\prod_{i<j}\left(1-\frac{m_p}{p-i}\right).
$$
La comparación sucesiva con ensayos de parámetro $\alpha$ cuesta a lo sumo $\sum_{i<K}|m_p/(p-i)-\alpha|=O(K^2/p)$. Queda la cola $q^K$ si se ignora el relleno. Si hay una repetición, se descarta para la comparación ese primo entero, pagando $O((K+1)(1/p+1/n))$ en promedio en $x$ por todas sus filas y la clase realizada. La probabilidad de repetición es $\le\binom K2(1/p+1/H)$ al condicionar en una de las dos traslaciones. El coste medio total de estos primos es $O(K^3(\sum p^{-2}+s_n/H))=o(1)$.

Para los demás primos una posición puede activar a lo sumo una prioridad en cada primo. La probabilidad de quedar descubierta factoriza entonces por prioridades tras el reemplazo por la ley geométrica. El coste del reemplazo, ponderando por el tamaño de las filas en que difieren las dos elecciones acopladas, es $O(K^2\sum p^{-2}+q^K s_n)=o(1)$. Así la proporción media de ceros vale
$$
 E_x\prod_{j<K}\mathbb E_{h_j}(1-a_j)^{D_{b^{(j)}}(x-h_j)}+o(1).
 \tag{11}
$$
Los errores son uniformes en las listas. El factor de (11) puede escribirse
$$
 c_j+y_j(x)+O(a_j N/H),\qquad
 c_j=1-s_n a_j,\quad y_j(x)=\mathbb E_{h_j} R_{a_j}(D_{b^{(j)}}(x-h_j)).
$$
Por (4) en intervalos de longitud $H$ y por (9),
$$
 0\le y_j(x)\le a_j^2(s_n^2+O(\rho+N^2/H))/2,\qquad
 E_x y_j= E R_{a_j}(D_{b^{(j)}})+O(a_j(H+N)/n).
 \tag{12}
$$
La segunda cuenta usa $R_t(d)\le td$ y el coste de los extremos de longitud $\le H$. Como $s_n\to s\in(0,1)$, $c_j+y_j\le1$ eventualmente. El coste total de suprimir $O(a_j N/H)$ en los factores es $o(1)$.

Por positividad, el incremento del producto sobre $\prod c_j$ es al menos $\sum_j y_j\prod_{i\ne j}c_i$. También es a lo sumo $\sum_j y_j\prod_{i<j}c_i$ por telescopado y la cota uno en los factores posteriores. Al promediar y aplicar (8), la primera expresión da el término $C_-w_*$ en (10). Para la segunda se repite un perfil óptimo y se usa $\sum_{j<K}a_j\prod_{i<j}c_i=(1-\prod_{j<K}c_j)/s_n$. Los errores de los extremos tienden a cero y la cola del producto cuesta $O(q^K)$. Esto prueba (10).

### Ley obtenida cuando $w_*=o(1)$

Al repetir un óptimo de pérdida $o(1)$, la ley empírica del grado converge en probabilidad, en norma uno, a la de
$$
 \sum_{j\ge0} Y_j,\qquad Y_j\text{ independientes con ley }\operatorname{Bern}(s a_j).
 \tag{13}
$$
El resultado concierne a una selección efectuada con las prioridades y las monedas indicadas. En particular con alta probabilidad en los menús existe una selección con esa aproximación. Justifico la concentración también en las traslaciones, que son comunes a todos los primos.

Sea $D_h(x)=D_b(x-h)$ y $U_h=1_{D_h>0}$. Para todo $h<H$ se tiene $E|D_h-U_h|\le w_b+O((H+N)/n)=o(1)$. Si $h\ne k$,
$$
 |E(D_h-s_n)(D_k-s_n)|=O(\rho).
$$
En los primos distintos se usa (4) por parejas y en un mismo primo solo puede haber acierto común si $p\mid h-k$, lo que ocurre para $O_u(1)$ primos por tamaño. La diagonal está acotada. Para cualquier $|f|\le1$, tomando signos $\epsilon_h$ según los productos escalares,
$$
 \frac1H\sum_{h<H}|E f(D_h-s_n)|
 \le\left\|\frac1H\sum_{h<H}\epsilon_h(D_h-s_n)\right\|_{L^2(I)}
 = O(\sqrt{1/H+\rho}).
$$
La cota se conserva con error $o(1)$ para $U_h$. Fijado $k$ se multiplica una elección de $U_{h_j}$ o $1-U_{h_j}$ para cada $j<k$. Se reemplazan los factores uno a uno por $s$ o $1-s$, condicionando en todas las otras traslaciones. El error medio absoluto del promedio en $I$ es $o(1)$. Esto da la ley conjunta asintótica de $k$ Bernoulli independientes de parámetro $s$ en una posición uniforme.

En esos $k$ intentos se pueden ignorar las posiciones de grado $D_{h_j}\ge2$ y las coincidencias de propuestas en un mismo módulo, por las cuentas anteriores. La selección de la prioridad $j$ para una fila activa cuesta ahora un factor $a_j$. Para filas activas de primos distintos los menús son independientes. Así se obtiene la ley truncada de (13) en media condicional en las traslaciones, con error que tiende a cero en probabilidad sobre ellas. La concentración de §1 se aplica a cada átomo del grado truncado para las traslaciones dadas. La esperanza de la proporción de posiciones tocadas por elecciones posteriores a esos $k$ intentos es a lo sumo $s_n q^k+o(1)$. La suma de los parámetros omitidos de (13) es $s q^k$. Markov y luego $k\to\infty$ completan la prueba.

Como $\log(1-y)\le-y-y^2/2$ y $\sum_j a_j^2=\alpha/(2-\alpha)$,
$$
 G(s)-L_\alpha=e^{-s}-P_\alpha
 \ \ge\ e^{-s}\Big(1-\exp\big(-s^2\alpha/[2(2-\alpha)]\big)\Big).
 \tag{14}
$$
Este ahorro supera el de una sola prioridad, pues $\prod_{j\ge1}(1-sa_j)<e^{-qs}$. Es compatible con pérdida lineal en $n$ para $\alpha<1$, ya que $\prod(1-sa_j)>1-s$ al haber al menos dos parámetros positivos.

## 4. Máximo sobre perfiles y masa que se escapa

Defino el segundo momento factorial que puede quedar en grados arbitrariamente grandes por
$$
 A=\lim_{B\to\infty}\limsup_{n\to\infty}
 \max_{b\text{ libre en }P} E D_b(D_b-1)1_{D_b>B}.
$$
El límite existe por monotonía, $0\le A\le s^2$, y
$$
 \boxed{\quad
 \lim_{\alpha\downarrow0}\frac{\limsup_n (G(s)-\Gamma_n(\alpha))}{\alpha}
 =\frac{e^{-s}}4 A,\qquad
 A=s^2\ \Longleftrightarrow\ \liminf_n w_*=0 .
 \quad}
 \tag{15}
$$
Esta identidad discrimina la concentración del segundo momento sin exigir un tercer momento uniforme. Por $\mathbb E m_\alpha\le\Gamma_n(\alpha)$ se deduce también $\liminf_{\alpha\downarrow0}\alpha^{-1}\limsup_n(G(s)-\mathbb E m_\alpha)\ge e^{-s}A/4$.

En (11)–(12), después de quitar el término constante y el lineal en los $y_j$, el resto está entre cero y $(\sum y_j)^2/2=O_s(\alpha^2)$ para $n$ grande. Basta telescopar una segunda vez y mayorar los factores restantes por uno. Sean $S_i=\sum_{j\ge0} a_j^i$, así $S_2=\alpha/(2-\alpha)$ y $S_3=O(\alpha^2)$. Al desarrollar el logaritmo del producto hasta segundo orden se obtiene $P_\alpha=e^{-s}(1-s^2S_2/2+O_s(\alpha^2))$. En los coeficientes del término lineal basta $\prod_{i<K,\ i\ne j}c_i=e^{-s}+O_s(\alpha)+o_n(1)$ uniformemente en $j$. Por (4), (9) y (12), para cualquier lista prefijada,
$$
 G(s)-\mathbb E w_{\rm final}
 = e^{-s}\sum_{j<K} E\Delta_{a_j}(D_{b^{(j)}})+O_s(\alpha^2)+o_n(1).
 \tag{16}
$$
Aquí y en lo que sigue $n$ tiende primero a infinito para cada $\alpha>0$ fija.

Para $d\le B$ vale $\Delta_t(d)\le B\binom d2 t^3$ por (9). Para $d>B$ se usa $\Delta_t(d)\le\binom d2t^2$. Si $A_{n,B}$ es el máximo de la definición de $A$, la suma de (16) es a lo sumo $O_s(BS_3)+S_2 A_{n,B}/2$. Recíprocamente, repitiendo el mismo perfil que maximiza $A_{n,B}$, la parte $d>B$ da al menos
$$
 \left(\tfrac12\sum_{j<K}a_j^2-1/B\right) A_{n,B},
$$
pues $\sum R_{a_j}(d)\le d\le d(d-1)/B$. La parte restante es no negativa. Para la cota superior se toma $n\to\infty$, se divide por $\alpha$, y se pasa primero $\alpha\downarrow0$ y luego $B\to\infty$. Para la inferior se toma $B$ suficientemente grande en función de $\alpha$ para que el coeficiente límite sea positivo, se pasa al límite superior en $n$, luego $B\to\infty$ y al final $\alpha\downarrow0$. Esto da la primera igualdad.

Si $w_b=o(1)$ en una subsucesión, para todo $B$ fijo la parte $d\le B$ del segundo momento factorial es $\le B w_b$. Por (4) queda $A=s^2$. En sentido inverso, para cada perfil
$$
 w_b\le \tfrac12 E D_b(D_b-1)1_{D_b\le B}+\tfrac1B E D_b(D_b-1).
$$
Usar los máximos $A_{n,B}$ y hacer $B\to\infty$ prueba la otra implicación. El mismo argumento funciona dentro de cualquier sucesión. Que $\liminf w_*=0$ en una banda no construye una cobertura.

## 5. Inversa con primos marcados y una subfamilia aleatoria

En cada primo, después de ver todos los menús, se permite decidir si se **marca el primo** y, si se marca, elegir cualquier elemento de su menú. Se admiten monedas auxiliares. La única condición sobre el subconjunto $T$ de primos marcados es que su ley sin condicionar sea la ley producto con probabilidades $m_p/p$. Finalmente se rellena cada primo restante con una elección uniforme de su menú, mediante monedas nuevas independientes. Se minimiza la pérdida esperada entre estas reglas, con valor $B_n(\alpha)$. Se puede marcar exactamente cuando se ofrece una clase preferida prefijada, como en §2, de modo que el conjunto de reglas no es vacío. El mínimo existe por compacidad en los espacios finitos de distribuciones.

Pongo $L^{(1)}_\alpha=s-1+(1-\alpha s)e^{-qs}$ y $c_\alpha=\alpha^2/(\alpha+3/2)$. Probaré (3) y
$$
 L^{(1)}_\alpha+e^{-qs}c_\alpha w_*-o(1)
 \ \le\ B_n(\alpha)\ \le\
 L^{(1)}_\alpha+e^{-qs}\alpha w_*+o(1).
 \tag{17}
$$
La cota inferior vale también en probabilidad para cualquier sucesión de tales reglas y la superior en probabilidad para la regla de §2 con un óptimo libre. La inferior para $w_*(T)$ se prueba **sin menús**. Solo requiere la ley indicada de los primos retenidos. Por ejemplo, si con probabilidad separada de cero una subfamilia de esa ley admite pérdida libre normalizada $o(1)$ en una sucesión, la banda completa también. El recíproco se tiene incluso para todo subconjunto por monotonía.

### 5.1. Relleno uniforme

Para cualquier realización de $M,T$ y las clases marcadas, sea $V_p(x)=1_{x\bmod p\in M_p}/m_p$ para $p\notin T$ y $V=\sum_{p\notin T}V_p$. En cada fila el redondeo de $E V_p$ es $\le1/n$ y en cada pareja el de $E V_pV_r$ es también $\le1/n$ al promediar el resto chino. Como $\sum E V_p^2\le\sum(1/p+1/n)/m_p=o(1)$,
$$
 E(V-(s_n-s_T))^2=o(1).
$$
Estos errores son deterministas y uniformes. La probabilidad condicional de no recibir ningún acierto adicional es $\prod(1-V_p(x))=e^{-V(x)}+o(1)$ uniformemente, pues $\sum m_p^{-2}=o(1)$. Así su distancia en media a $e^{-(s_n-s_T)}$ es $o(1)$. Escribo $w_T$ para la pérdida normalizada de las clases marcadas. Por (4) y la concentración para las monedas del relleno, resulta
$$
 w_{\rm final}=s-1+e^{-qs}(1-\alpha s+w_T)+o_{\mathbb P}(1).
 \tag{18}
$$
Se usó $s_T=\alpha s+o_{\mathbb P}(1)$, por la media y la varianza $\le\sum p^{-2}$. La cota superior de (17) se sigue de (7)–(8). La inferior se sigue de (18) y de (3), a cuya prueba se dedican los tres pasos siguientes.

### 5.2. Una descripción breve para comparar excesos

Adapto el muestreo de [B-102, §§1–3](../distancia/informe.md). Hay tres diferencias relevantes. Uso directamente toda la banda, permito omisiones que varían con el perfil y conservo el coste lineal en la pérdida sin suponerla pequeña. Fijo $t_0=\alpha s/2$. Escribo $D$ para un perfil parcial de masa $t\ge t_0$, $g_D=(D-1)_+$, $w_D=E g_D$. A cada uno le asignaré una palabra de dos listas ordenadas de $m$ primos con su clase verdadera, con repeticiones. Sean
$$
 B=n^{3v-1},\quad L=\lceil 10\log(2n)\rceil,\quad
 m=\lceil \sqrt B\,L^3\rceil,\quad \delta=1/L .
$$
El logaritmo del número de palabras es $O(m\log n)=n^{(3v-1)/2+o(1)}$ como cota superior, y $(3v-1)/2<1/4<u$. Con $X_p$ la fila registrada, defino
$$
 F=m^{-2}\sum_{\substack{p\text{ en la primera lista},\ r\text{ en la segunda}\\p\ne r}}
 pr X_p X_r ,
$$
contando ocurrencias. $F^{(-l)}$ suprime del sumatorio las parejas que usan $l$ manteniendo el denominador. Tomo $0/0=0$ en estos cocientes. Se elige una palabra con
$$
 EF=1+o(1),\qquad t^2 E(F/D)=w_D+o(1),
 \qquad
 t^2 l E(X_{l,z} F^{(-l)}/D)\le l E(X_{l,z}g_D)+o(1)
 \tag{19}
$$
para cada $l\in P$ y cada $z$. Los errores se pueden tomar uniformes en el perfil.

Para probarlo, cada extracción se hace independientemente con probabilidad $1/(tp)$ entre los primos presentes. Así $\mathbb E F=D(D-1)/t^2$. Las medias en $I$ de cada sumando $prX_pX_r$ y de su cociente por $D$, para $p\ne r$, son $\le 1+n^{2v-1}\le2$. Los promedios sobre las $m^2$ entradas tienen varianza $O(1/m)$ pues solo hay $O(m^3)$ pares de entradas que comparten un índice de extracción. Por (4) y Chebyshev se obtienen las dos primeras exigencias con probabilidad $1-o(1)$, con error $O_{t_0}(\delta+\rho)$.

Para la tercera se usa la matriz, dependiente de $l,z$,
$$
 H(p,r)=prl\,E(X_p X_r X_{l,z}/D),
$$
con valor cero si se repiten primos. Está en $[0,B]$ porque $3u>1$ da a lo sumo una posición. Sus medias ponderadas por filas y por columnas son $\le C=2/t_0$ ya que al promediar en $r$ se cancela el factor $r$ y $\sum_r X_r\le D$ sobre los sumandos permitidos. Su media total $\mu$ es a lo sumo $l E(X_{l,z}g_D)/t^2$.

Para una variable $0\le X\le M$ de media $b$, la media de $m$ copias independientes supera $b+h$ con probabilidad $\le\exp(-mh^2/[4M(b+h)])$. En efecto, por convexidad entre los extremos y $e^x-1-x\le x^2$ para $0\le x\le1/2$, el momento exponencial de $x(X-b)/M$ es $\le\exp(bx^2/M)$. Se toma $x=h/(2(b+h))$.

Muestreando primero la lista de $p$, la media de las medias por fila supera $\mu+\delta$ con probabilidad $\le e^{-L}$ eventualmente, usando $M=C$. Para cada columna, con $M=B$ y $h=C+8BL/m$, su media muestreada es $\le 2C+8BL/m$ salvo error de probabilidad $\le e^{-L}$. Condicionalmente en esos éxitos, al extraer la lista de $r$ se usa $M'=2C+8BL/m$ y $h=\delta$ para obtener una media $\le\mu+2\delta$ salvo error $\le e^{-L}$ para $n$ grande, pues $m\delta^2/M'\gg L^3$. Hay $O(n^3)$ pruebas aun incluyendo las columnas. La unión de los errores prueba (19).

### 5.3. Perfiles de la misma palabra

Sean $D,E'$ dos perfiles de la misma palabra, de masas $t,t'$ y excesos $g,g'$. Uso $E'$ para un grado y $E$ para promediar. Como ambas listas figuran en ambos perfiles, al sumar la tercera desigualdad de (19) con peso $1/l$ en las clases de $E'$ se obtiene
$$
 E(g E')\ge t^2 E(F(E'-2)/D)-o(1).
$$
Cada pareja activa del sumatorio suprime exactamente sus dos etiquetas de $E'$. Intercambiando los perfiles y usando
$t^2 E'/D+(t')^2 D/E'\ge2tt'$ sobre $F>0$ se obtiene por las otras dos partes de (19)
$$
 E(g E')+E(g'D)\ge 2tt'-2w_D-2w_{E'}-o(1).
$$
La diferencia del lado izquierdo con $2E(gg')$ es $\le w_D+w_{E'}$. Sea $C_0$ el grado de las clases comunes con idéntico primo y residuo. Por el resto chino $E(DE'-C_0)=tt'+O(\rho)$. En particular,
$$
 0\le E(DE'-gg'-C_0)
 \le \tfrac32(w_D+w_{E'})+o(1).
 \tag{20}
$$
La no negatividad es puntual. Si ambos grados son positivos, $DE'-gg'=D+E'-1\ge C_0$, y si uno es cero todo se anula.

### 5.4. Celdas de probabilidad apreciable y elección de una clase por primo

Para cada $T$ con $s_T\ge t_0$ se fija un perfil óptimo y una palabra de (19), deshaciendo empates determinísticamente. La probabilidad de las demás subfamilias es $o(1)$. Se agrupan las primeras por palabra y por intervalo de longitud $\delta$ de $w_*(T)$, empezando en cero. Fijo $(3v-1)/2<d<u$. Las celdas de probabilidad $<\exp(-n^d)$ suman $o(1)$ por el número de palabras e intervalos.

En toda otra celda, de forma uniforme, la probabilidad condicional $\rho_p$ de que aparezca $p$ es $\ge\beta=\alpha-\eta$ salvo en primos de masa $<\eta$, donde $\eta=n^{-(u-d)/4}$. Para justificarlo, si el conjunto excepcional $J$ pesa $r\ge\eta$, la variable $Z=\sum_{p\in J\cap T}1/p$ tendría media condicional $\le(\alpha-\eta)r$. Sin condicionar tiene media al menos $(\alpha-\eta/4)r$ eventualmente. La probabilidad de $Z<(\alpha-\eta/2)r$ es a lo sumo $\exp(-\eta^2 r n^u/8)$ por independencia y $\sum_{p\in J}p^{-2}\le n^{-u}r$. Esta desigualdad se obtiene para sumandos de longitudes de rango $l_i$ usando que la segunda derivada del logaritmo de su momento exponencial es una varianza bajo cambio de pesos, a lo sumo $l_i^2/4$ por comparación con el punto medio. Integrando dos veces y optimizando Markov se obtiene $\exp(-2h^2/\sum l_i^2)$ para la cola inferior de distancia $h$. Aun dividiendo por la probabilidad de la celda se obtiene $o(\eta)$, pues $n^u\eta^3/n^d\to\infty$. Como $Z\ge0$, la media condicional excedería $(\alpha-\eta)r$. Aquí $J$ es un conjunto fijo para cada celda al calcular la probabilidad sin condicionar.

Queda completar los primos de la celda. Bajo la distribución condicional de sus perfiles, para una posición $x$ escribo $m_p(x)$ para la probabilidad de que figure $p$ y acierte en $x$, y $r_p(x)$ para la probabilidad de que sea el **primer** acierto en orden creciente. En este párrafo $m_p(x)$ se distingue del tamaño fijo $m_p$ del menú. Sean $a=\sum r_p(x)$, $b=\sum m_p(x)$, de modo que $a$ es la probabilidad de cubrir $x$ y $b-a$ el exceso medio. Para dos perfiles independientes de la celda, el valor esperado en $x$ de la expresión de (20) es
$$
 \Phi(x)=2ab-a^2-\sum_p m_p(x)^2\ \ge\ a^2-\sum_p r_p(x)^2 .
 \tag{21}
$$
Si el mismo primo acierta dos veces en $x$ su clase es común. La desigualdad usa $0\le r_p(x)\le m_p(x)\le a$, de modo que la diferencia de los dos sumatorios de cuadrados es $\le 2a(b-a)$.

Para cada primo con $\rho_p\ge\beta$ sorteo independientemente un perfil de la celda condicionado a contenerlo y uso su clase. Al estimar la pérdida en $x$ conservo provisionalmente solo los primos que eran primer acierto en su perfil de procedencia en esa posición. La esperanza del coste de reponer los demás es $\le(b-a)/\beta$. Los conservados tienen indicadores independientes y probabilidades $r_p(x)/\rho_p$. Su pérdida se acota por el número de parejas, de esperanza a lo sumo $(a^2-\sum r_p(x)^2)/(2\beta^2)$. Esto es una estimación punto a punto sobre las mismas clases sorteadas globalmente. Al promediar, por (20)–(21) y añadiendo arbitrariamente una clase por cada primo excepcional a coste $\le\eta+N/n$,
$$
 w_*\le
 \left(\frac1\beta+\frac{3}{2\beta^2}\right)
 \mathbb E\big[w_*(T)\mid\text{celda}\big]+o(1).
$$
Toda la celda comparte la pérdida salvo $\delta$ por la partición. Esto prueba (3) y completa (17). La selección de la clase en un primo nunca depende de la posición que se evalúa.

### 5.5. Si hay varias clases útiles por primo

La comparación (20) permite distinguir la ganancia con prioridades de §3 y la que se debería buscar en una selección libre. Supóngase que a cada $p$ se le ha dado, antes del sorteo, una lista de $k_p$ residuos distintos, $1\le k_p\le k_0$ fijo. Supóngase que **el conjunto de todas esas filas** tiene exceso normalizado $o(1)$ contando cada fila una vez. Tomando subsucesión escribo $s_r=\lim\sum_{p:k_p=r}1/p$, $1\le r\le k_0$, con $\sum_r s_r=s$. Estas listas deterministas se usan solo como preferencias para elegir una clase final ofrecida por primo.

Se traslada la lista entera por $h_j$ como en §3. En cada primo se toma la primera traslación que ofrece algún miembro y se sortea uno uniforme entre los ofrecidos del grupo. Si faltan todos, se rellena uniformemente. Pongo
$$
 A_j=\sum_{r=1}^{k_0}s_r(1-q^r)q^{rj}.
$$
Entonces
$$
 m_\alpha\le s-1+\prod_{j\ge0}(1-A_j)+o_{\mathbb P}(1).
 \tag{21a}
$$
Para verlo basta usar primero un número fijo $J$ de traslaciones. En un primo con listas trasladadas disjuntas, la probabilidad de usar un miembro concreto del grupo $j<J$ es
$$
 \frac{\binom{p-jr}{m_p}-\binom{p-(j+1)r}{m_p}}{r\binom{p}{m_p}}
 =\frac{(1-q^r)q^{rj}}r+o(1)
$$
por simetría y las probabilidades de evitar los primeros $jr$ o $(j+1)r$ residuos. La probabilidad de intersección de las listas es $O_{J,k_0}(1/p+1/H)$ por primo. El coste ponderado es $o(1)$ igual que en (11). Se ignora provisionalmente el relleno, de coste medio en proporción a lo sumo $s_n q^J+o(1)$.

Sea $D_r$ el grado conjunto de las filas de listas de tamaño $r$. El factor correspondiente a $j$ en el análogo de (11) es la media en $h$ de
$$
 \prod_r\left(1-\frac{(1-q^r)q^{rj}}r\right)^{D_r(x-h)} .
$$
Al linealizarlo se obtiene $1-\sum_r (1-q^r)q^{rj}D_r(x-h)/r$. El error puntual en módulo es $\le 2(\sum_r D_r(x-h)-1)_+$, por igualdad en grados cero y uno y la cota trivial en los demás. Su media en $x,h$ es $o(1)$ por la hipótesis y el coste de los extremos. La media en $h$ de $D_r(x-h)$ es $r s_r+o(1)$ uniformemente por el redondeo de $O(k_0N)$ filas. Así el factor es $1-A_j+o(1)$ en norma uno sobre $I$. Multiplicando un número fijo de factores acotados, tomando $J\to\infty$ después de $n\to\infty$ y usando §1 se obtiene (21a).

Como $\sum_j A_j=s$ y $\max_j A_j=O_{k_0}(\alpha)$, la pendiente del ahorro garantizado por (21a) es
$$
 \lim_{\alpha\downarrow0}\frac{e^{-s}-\prod_j(1-A_j)}{\alpha}
 =\frac{e^{-s}}2\sum_{r,l=1}^{k_0}\frac{rl}{r+l}s_r s_l .
 \tag{21b}
$$
En efecto, $\sum_j A_j^2=\sum_{r,l}s_rs_l(1-q^r)(1-q^l)/(1-q^{r+l})$ y $\sum_j A_j^3=O_{k_0}(\alpha^2)$. Con $k_p=k$ fijo se multiplica por $k$ el coeficiente $e^{-s}s^2/4$ de (15) en el caso extremo.

En particular, dos perfiles completos de pérdida $o(1)$ de la **misma palabra** dan listas de tamaño uno o dos con esa propiedad. La pérdida de la unión de filas distintas es
$$
 w_D+w_{E'}+E(1_{D>0}1_{E'>0}-C_0)
 \le w_D+w_{E'}+E(DE'-gg'-C_0)=o(1)
$$
por (20). Si su distancia $\sum_{p:\,b_p\ne b'_p}1/p$ tiende a $\eta>0$, entonces $s_2=\eta$, $s_1=s-\eta$, y (21b) da $e^{-s}(s^2/4+s\eta/6+\eta^2/12)$. Así, un control superior del coeficiente para el mínimo sin restricciones por $e^{-s}s^2/4$ excluiría este tipo de separación. No se presupone que existan esas listas ni esas parejas de perfiles.

## 6. Cota uniforme para la selección sin restricciones

Para cada entero fijo $L\ge0$, con $m=2^L$,
$$
 \boxed{\quad
 \sup_{b_p\in M_p}|w_b-G(s)|
 \le \frac{s^2}{2m}+\frac L2 s^{3/2}\sqrt\alpha+o_{\mathbb P}(1).
 \quad}
 \tag{22}
$$
La selección puede usar todos los menús. Aquí no se imponen marcas, monedas de relleno ni listas. Se puede tomar $L=\lceil\log_2(1/\sqrt\alpha)\rceil$ antes del límite en $n$. El orden en $\alpha$ de (22) todavía deja espacio para la ganancia de (14).

### 6.1. Desviación en las clases ofrecidas

Para una función real $f$ en $I$ pongo $\Delta_{p,z}=p E(fX_{p,z})-E f$. Si $Q=\lceil n^v\rceil$,
$$
 \sum_{p\in P}\frac1p\sum_{z\bmod p}\Delta_{p,z}^2\le
 (1+3Q^2/n)E f^2 .
 \tag{23}
$$
Doy la cuenta para conservar la constante. Por ortogonalidad el lado izquierdo es la suma de $|E_x f(x)e(x\theta)|^2$ en las fracciones $\theta=j/p$, $0<j<p$, donde $e(y)=\exp(2\pi i y)$. Están separadas en el círculo al menos por $1/Q^2$. Con $H=Q^2$ se mayora $1_I$ en los enteros por la convolución
$$
 V=1_{[1-H,n+H]}*1_{[-H,H]}/(2H+1).
$$
Vale uno en $I$ y tiene masa $n+2H$. Su suma de Fourier sin normalizar en $y\notin\mathbb Z$ tiene módulo $\le 1/(4(2H+1)\|y\|^2)$ por las dos series geométricas, con $\|y\|$ la distancia al entero más próximo. Desde una frecuencia fija, la $k$-ésima distinta en cada sentido hasta media vuelta dista al menos $k/H$. La suma de los módulos fuera de la diagonal es $\le H$ usando $\sum_{k\ge1} k^{-2}\le2$. Al expandir $\sum_x V(x)|\sum_\theta c_\theta e(x\theta)|^2$ y usar $2|c_i c_j|\le |c_i|^2+|c_j|^2$, queda $\le(n+3H)\sum |c_\theta|^2$. Cauchy con $f$ en $I$ y dualidad de la norma euclídea dan (23).

Sean $A$ un grupo de primos de un prefijo hasta $n^a$, y $B$ un grupo posterior de primos $>n^d$ con $a<d$ fijos. Escribo $D_0$ para el grado antes de $A$ y defino
$$
 f=(D_0+D_A-1)_+-(D_0-1)_+ .
$$
Se tiene $0\le f\le D_A$ y $f^2\le D_A D_0+D_A(D_A-1)$ punto a punto, distinguiendo $D_0>0$ de $D_0=0$. Luego $E f^2\le s_A s_n+O(\rho)$. Para una asignación fija del prefijo, sea $Z_p=\max_{z\in M_p}|\Delta_{p,z}|$ en $p\in B$. Cada clase está disponible con probabilidad $\le\alpha$. Al mayorar el cuadrado del máximo por la suma y usar Cauchy y (23),
$$
 \mathbb E\sum_{p\in B}\frac{Z_p}{p}
 \le \sqrt{\alpha s_B(1+3Q^2/n) E f^2}
 \le\sqrt{\alpha s_A s_B s_n}+o(1).
 \tag{24}
$$
Además $Z_p=O(1)$ uniformemente, ya que $p E(D_A X_{p,z})\le s_A+O(n^{2v-1})$. La cola superior para los sumandos independientes, por la misma prueba exponencial de §5.4 y $\sum_{p\in B}p^{-2}=O(n^{-d})$, cuesta $\exp(-\Omega(n^{(a+d)/2}))$ a distancia $n^{-(d-a)/4}$. Domina la unión sobre los $(n+1)^{n^a}$ posibles prefijos. Por tanto el lado derecho de (24) vale para la suma realizada con otro $o(1)$, simultáneamente para todas las elecciones del prefijo. Es esencial que la unión sea sobre las clases del prefijo, sin fijar las clases que se elegirán en $B$.

### 6.2. Acumulación de los errores

Divido la franja en $m$ intervalos de exponentes con extremos $u\exp(js/m)$, $0\le j\le m$. Para separar consecutivos retiro temporalmente una longitud fija $\eta>0$ pequeña al principio de cada intervalo. Cada grupo restante tiene masa $t_j\le s/m+o(1)$ y se retira masa $O_u(m\eta)+o(1)$. Esta retirada cambia la pérdida por a lo sumo la suma de las incidencias normalizadas de esas clases. También $G$ es 1-Lipschitz para $t\ge0$.

Al añadir el grupo $J$ de masa $t_j$ a un prefijo de masa $r$, grado $D_0$, exceso $g_0=(D_0-1)_+$ y pérdida $w_0$, el incremento exacto es
$$
 E(1_{D_0>0}D_J)+E(1_{D_0=0}(D_J-1)_+).
$$
El primer término es $t_j(r-w_0)-E(g_0(D_J-t_j))+O(\rho)$ por el resto chino. El segundo está entre cero y $t_j^2/2+O(\rho)$ por (4). Para $G$ el incremento correspondiente es $t_j(r-G(r))+e^{-r}G(t_j)$, con $0\le e^{-r}G(t_j)\le t_j^2/2$. Como $1-t_j\in[0,1]$ eventualmente, la diferencia absoluta final se acota por
$$
 \frac12\sum_j t_j^2+\sum_j|E(g_{<j}(D_j-t_j))|+o(1),
$$
usando $g_{<j}$ para el exceso del prefijo anterior al grupo $j$.

Parto el conjunto ordenado de grupos en dos mitades $A,B$ y repito en cada mitad hasta las hojas. Para cada $j$, el exceso anterior se descompone en los incrementos de exceso de las mitades izquierdas $A$ cuyo hermano derecho $B$ contiene a $j$. Cada grupo anterior pertenece a exactamente una de ellas y los incrementos se calculan con su prefijo real. Para tal $A$, su incremento es precisamente el $f$ de §6.1. La suma sobre $j\in B$ de $|E(f(D_j-t_j))|$ está acotada por $\sum_{p\in B} Z_p/p$. Las parejas de mitades tienen separación fija por la retirada. Se aplica (24) en todas ellas, en número fijo para $m$ dado. En cada nivel $\sum\sqrt{s_A s_B}\le s_n/2$ por disjunción. Sumando los $L$ niveles y usando $\sum t_j^2\le s^2/m+o(1)$ se obtiene (22) para la franja recortada con el coste de devolver las clases. Se elige $\eta$ arbitrariamente pequeña antes del límite en $n$. Esto prueba la afirmación para la franja completa.

## 7. Implicaciones para Erdős 688 y obstáculo restante

Considérese la banda fija $u=37/100$, $v=99/200$. Se tiene $1/e<u<v<1/2$ y
$$
 s=\log(99/74)>50/173>2/7,\qquad e^s<11/8 .
$$
Basta $\log y>2(y-1)/(y+1)$ para $y>1$ por derivación, y $e>65/24>100/37$. Se deducen dos ensayos distintos.

1. Si en una sucesión $w_*\to0$, entonces para cada $\alpha$ fija la ganancia $G(s)-m_\alpha$ es **mayor que $\alpha/70$ con alta probabilidad**. En (14) el exponente en módulo supera $\alpha/49$ y $1-e^{-\alpha/49}\ge\alpha/(49+\alpha)\ge\alpha/50$. Multiplicar por $8/11$ basta. Por tanto una cota superior de $\alpha/70+o_{\mathbb P}(1)$ para la ganancia, en una sola densidad fija y a lo largo de todos los tamaños grandes, implicaría $\liminf_n w_*>0$.
2. Si para una sola densidad fija y todos los tamaños grandes se demostrase
$$
 G(s)-m_\alpha\le\alpha^3/100+o_{\mathbb P}(1),
 \tag{25}
$$
entonces (1) daría
$$
 \liminf_n w_* \ \ge\ Z_\alpha(s)-e^{qs}/100
 \ \ge\ \frac{38}{1029}-\frac{11}{800}
 \ >\ 0{,}022\ >\ -1-\log(0{,}36).
$$
Aquí $38/1029=Z_0(2/7)$ y $e^{1{,}022}>25/9$ ya por los términos hasta grado seis. Las desigualdades probabilísticas se pueden combinar porque las dos se cumplen en sucesos de probabilidad tendente a uno y $w_*$ es determinista.

Para cualquier corte fijo $0<c<u$, las clases de los primos $n^c<p\le n$ suman a lo sumo $(-\log c+o(1))n$ incidencias por §1. Si cubren salvo $o(n)$ posiciones deben pagar también la pérdida de esta banda, por monotonía, y por tanto al menos $(1+w_*-o(1))n$ incidencias. Si $\liminf w_*\ge w_0>0$, esto excluye las coberturas para cada $c$ fijo entre $e^{-1-w_0}$ y $u$, y por monotonía en el corte da $\limsup\varepsilon_n\le e^{-1-w_0}<1/e$. En el segundo ensayo se obtendría incluso $\limsup\varepsilon_n<0{,}36$.

**Límites y relevo.** Ninguno de los dos controles de ganancia anteriores se ha demostrado para la reselección libre. La cota (22) es demasiado grande. Una ganancia estricta de esa selección a una densidad fija sí implica una mejora libre al menos igual por (5), pero esa desigualdad por sí sola no implica $w_*=o(1)$. En (10) se minimiza antes de las traslaciones y en (17) se exige la ley de $T$ y el relleno con monedas nuevas. Sustituir en sus cotas inferiores esos mínimos por $m_\alpha$ invertiría la comparación disponible. Las afirmaciones de [B-161, §6](../marcas_exactas/informe.md) sobre pérdida lineal con menús a densidad fija siguen siendo compatibles con la mejora de (14), cuyo valor final $L_\alpha$ es positivo. Las dos preguntas originales siguen abiertas.

**Primer ensayo siguiente.** En (24) se pierde una raíz de $\alpha$ al controlar los dos signos del error por la misma suma de cuadrados. Para el signo útil, en cada par de mitades bastaría estudiar los valores positivos de $p E(fX_{p,z})-E f$. Probar o refutar que su suma de cuadrados con pesos $1/p$, restringida a valores entre $0$ y $\sqrt\alpha$, tiene una cota $O(\alpha)$ uniforme en los prefijos. En esa parte el argumento de (24) daría orden $\alpha$ por nivel. Quedarían por estimar los valores mayores y la acumulación de niveles. Como prueba de estrés debe permitirse que una misma distribución de excesos se reproduzca en muchas traslaciones, tal como en §3.

## 8. Fuentes, comprobaciones y relevo de autor

Encargo B-166, productor `poisson_minimo`, clave `688a0c2276054338728bfae1bca082e674716e10abaac47dbea3fa3048719ce6`. Base de reserva `d325c2142c1318e756d08f447987a971fb187129`, copia `afc405a166bb56e4bedf8b64a20b60c7b3fe33c6`, rama `r20/poisson_minimo`. Versiones de estado, prioridades y catálogo 17/5/22. Sin remoto. Al inicio `main` coincidía con la copia y el único cambio desde la reserva era el registro del catálogo. Al cotejar `main` en `e88682f2ee7b8d564e8b0b478c03dd06b24a55d5`, versiones 18/5/24, se conservaban la reserva y las cinco huellas de la ficha. Tampoco habían cambiado B-102 ni el control de B-162. Los controles se ejecutaron sobre la copia asignada.

Leí las cinco entradas de la ficha, el dictamen con su control y el informe de B-102 completos. La lectura del diario, mapa de antecedentes e intentos fue selectiva. El primer planteamiento de conservación se debe al orquestador. [B-161](../marcas_exactas/informe.md) y el [alcance B-162](../marcas_exactas/ley.md) separan la probabilidad condicional pequeña de la densidad fija. El ejemplo de ceros y la pregunta sobre el signo son de `dictamen_grado`. [B-79](../menus/informe.md) da el antecedente de criba y reselección. [B-73](../extension/informe.md) estudia una familia fijada previamente con una sola clase aleatoria por primo y extensión libre. La compresión de §5 parte de [B-102](../distancia/informe.md). Ningún dictamen pendiente se usa como premisa.

Huellas SHA-256 de las entradas y del control entregado.

~~~text
93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6  research/packets/marcas_exactas/ley.md
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1  research/reviews/ley_grado/informe.md
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
ef6ef531045768bb2ede68c7ce419a9ccbdea89203d5ff13370ce6dd761de3df  research/packets/extension/informe.md
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
87e7f458b464be7a9aa718780f80887dabd1dc3fb3f0ada00c5015bbb75508c1  research/reviews/ley_grado/control.py
07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b  research/packets/poisson_minimo/verificar.py
~~~

Con Python 3.12.14 ejecuté desde la raíz de la copia estos comandos, y repetí cada uno con `-O` después de `-B`.

~~~sh
python3 -B research/reviews/ley_grado/control.py
python3 -B research/reviews/ley_grado/control.py --self-test
python3 -B research/packets/poisson_minimo/verificar.py
python3 -B research/packets/poisson_minimo/verificar.py --self-test
~~~

Los códigos fueron 0, 10, 0, 10 en ambos modos. Salidas iguales con y sin optimización.

~~~text
CONTROL_OK evitaciones=174 covarianzas_ampliadas=108 cobros=11628 reselecciones=10395 convoluciones=6912 centros=325 subfamilias=16
VIOLATION: evitación con idénticas marginales 5 0 1/10
CONTROL_OK grados=205 menús=17325 grupos=54 rellenos=64 traslaciones=216 colisiones=120 palabras=243 redondeos=1239 mitades=243
VIOLATION: igualdad cúbica en grado 4 7/16 3/8
~~~

En el [control propio](verificar.py), SHA-256 de la salida positiva `7fdbf6f0e478f83b0ba02d538ab501bc0c2f40f2e2128de91e385ab18a7d01c6`, se usan enteros y fracciones. Los dos ensayos positivos tardaron menos de tres segundos cada uno. Se comprueban (8)–(9), el cambio de signo y los márgenes de §7 mediante series alternadas o sumas positivas. Para $n=123$ y los primos $5,7,11$ se enumeran todos los menús de tamaños $1,2,3$ y sus elecciones, con mínimo completo, retención de ceros, optimización de las clases retenidas y relleno. Se comprueban los empates en grupos de una a tres preferencias y el coeficiente de (21b) con dos perfiles. También se contrasta el promedio de traslaciones con el producto de medias y se fuerza la coincidencia modular de dos prioridades. Las comparaciones de palabras incluyen el error observado en cada fila. Se prueba el redondeo por perfiles con omisiones y el coste del primer testigo en cada posición. La parte diádica contrasta la suma de los incrementos con el cálculo directo y enumera los máximos de los menús. El fallo provocado exige igualdad indebida en (9). Los ejemplos finitos comprueban pasos algebraicos y órdenes de elección, sin certificar las conclusiones asintóticas.

Pasaron `git diff --check` y `python3 -B tools/check_public.py` con «1617 archivos, 314 módulos, 155 lemas y objetivos, 24 investigaciones y 4 reservas. Control local OK.» Se entrega únicamente este informe y el verificador. Sin ejecución de Lean ni verificación global. Quedan pendientes la revisión matemática independiente y la decisión de integración del orquestador.
