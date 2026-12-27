# B-269 · Tres primos de una misma raíz y el máximo de la suma ponderada

Codex, producción `tres_raices`, 27 de diciembre de 2026 UTC. Lote 128, base `8a484ce23afef676cc28d6e2ef3c1adbecf4a040`, copia `83f0ce3c27a8817d7c7b9c239967008ca673559e`, versiones 90/13/166. Prueba escrita de autor.

**Resultado.** Para $1/e<u<v\le7/19$, con el peso $f_*$ y pérdida $w\to0$, tres filas de primos distintos que aciertan en una misma posición dan la ley del intervalo al sumar un término de cada una. El error tiende a cero **en media del máximo absoluto sobre todos los objetivos enteros**. Vale en particular en $3x$ y en $3x+kpq$ con cualquier elección de $k$. En esas mismas ternas, repetir el primer paso en lugar del tercero obliga a divergencia en los objetivos centrales de la clase $3x\bmod p$. La diferencia se comprueba sobre la ley auténtica de raíces.

Para $7/19<v<3/8$ se obtiene la ley completa en las raíces de grado en $A$ al menos $n^{(19v-7)/2}$. En las otras se localiza el único sector que puede aportar divergencia. Los **tres** destinos deben tener grado superior a $n^{3-8v}(D_A(x)-2)$. En toda la franja del encargo, sin descartar por su tamaño las raíces pequeñas, casi toda terna representa a la vez cada objetivo central con muchos triples de sitios de grado creciente y diferentes de la raíz. Para $f_0$ sin recorte construyo tres focos que fuerzan divergencia sobre masa fija si se permiten clases arbitrarias, y en media si se parte de una hipotética sucesión de pérdida sublineal. Sigue abierto descartar esa sucesión.

**Ensayo y falsación.** El paso inicial era comparar la suma de las dos primeras filas con la triangular y después probarla en la tercera. Una estimación cuadrática sobre todos los objetivos parciales puede perder demasiado al seleccionar el tercer primo por la raíz. Para comprobar si bastaba, separé la diagonal y todos los retardos de su autocorrelación en los índices de la segunda fila. Eliminar estos últimos da una cota falsa en el control del §8. El criterio de cierre era un margen uniforme o una comparación que soportase el cambio desde primos independientes a los de una sola raíz.

## 1. Enunciados y normalizaciones

Sean $n\to\infty$ entero, $I=[1,n]\cap\mathbb Z$ y $\mathcal P$ los primos de $(n^u,n^v]$ para $1/e<u<v<3/8$ fijos. Por cada primo se elige una clase $a_p\bmod p$, con fila $L_p$ en $I$. Como en [B-266, §2](../operador_filas/informe.md), se parte la familia en $A,B$ de masas $s_A=\sum_{p\in A}1/p$, $s_B=\sum_{p\in B}1/p$ acotadas inferiormente por una constante positiva. Se permite partir después de ver las clases. Denoto por $D_A,D_B$ los números de aciertos, $D=D_A+D_B$, $E=n^{-1}\sum_I$ y $w=E(D-1)_+$. Uso
$$
 h=3v-1,\quad m=1-2v,\quad h/2<\gamma<m/4,\quad T=n^\gamma,\quad
 \tau=m-2h=3-8v,\quad \kappa=5h/2-m=(19v-7)/2.
$$
Estos intervalos son no vacíos pues $2h<m$. Las constantes pueden depender de $u,v,\gamma$ y de la cota inferior de las dos masas. Todos los errores son uniformes en las clases y particiones. Se prolongan por cero los pesos fuera de $I$.

Pongo $f_0=D_B/s_B$. Para $S\ge2$ entero, incluso variable, sea
$$
 F=\frac{(D_B-1)_+}{s_B}\,1_{D\le T}\,1_{D_B\ge S}.
$$
Con $S=2$ es exactamente $f_*$. Denoto por $\mu_p U=(p/n)\sum_{y\in L_p}U(y)$ la integral en una fila. Para $p,q,r\in A$ distintos defino
$$
 C_{pq}(t;U,V)=\frac{pq}n
       \sum_{\substack{y\in L_p,\ y'\in L_q\\y+y'=t}} U(y)V(y'),
 \quad C_{pq}(t)=C_{pq}(t;F,F),
 \quad R_{pqr}(d)=\frac rn\sum_{z\in L_r}F(z)C_{pq}(d-z).
$$
Así la normalización de la terna ordenada es $pqr/n^2$. No hay vuelta cíclica. Las referencias son
$$
 C_I(t)=\frac1n\#\{(y,y')\in I^2:y+y'=t\},\qquad
 J(d)=\frac1n\sum_{z\in I} C_I(d-z)\le1 .
$$

Escribo $A_x=\{p\in A:x\in L_p\}$ y $b_x=D_A(x)$. Para una prueba $V(x,p,q,r)$ uso la medida
$$
 {\cal L} V = \frac1n\sum_{x:b_x\ge3}\frac1{b_x-2}
         \sum_{p,q,r\in A_x}^{\ne} V(x,p,q,r).                         \tag{1}
$$
La suma interior es ordenada sin repetición. Para la ley del encargo se divide por $E D_A(D_A-1)$ y se da el resto de masa al caso sin terna. En efecto el sitio pesa $b_x(b_x-1)$ y después la terna es uniforme. Por el teorema chino del resto y un redondeo por pareja distinta,
$$
 E D_A(D_A-1)=s_A^2+O(\rho),\qquad \rho=n^{-u}+n^{-m}.
$$
La masa sin terna antes de dividir es $\le2w$. La masa de cualquier pareja ordenada fija en (1) es $\le |L_p\cap L_q|/n\ll1/(pq)$, luego la de cada etiqueta fija es $\ll1/p$. No se supone dominación de las ternas por $1/(pqr)$.

### 1.1. Comparación fuerte

Sea
$$
 \chi(x,z)=1_{\{\,b_x\ge n^\kappa\ \text{o}\ D(z)\le n^\tau (b_x-2)\,\}},
 \quad
 B_{pqr,x}=\sup_{d\in\mathbb Z}\frac rn\sum_{z\in L_r}
     F(z)\chi(x,z)\left|C_{pq}(d-z)-C_I(d-z)\right|.
$$
Probaré
$$
 \boxed{\quad {\cal L} B_{pqr,x}\ll S w+o(1).\quad}                      \tag{2}
$$
Con la parte positiva en lugar del valor absoluto, el segundo miembro es $o(1)$ **para toda asignación**. El módulo dentro de la suma permite multiplicar cada tercer término por una marca arbitraria de módulo a lo sumo uno después de ver la raíz, las tres etiquetas y el objetivo. Para las ternas independientes con peso $1/(pqr)$, excluidas las repeticiones, valen los dos enunciados con $\chi=1$ en todo el rango $v<3/8$.

En particular,
$$
 \boxed{\quad {\cal L}\left[1_{b_x\ge n^\kappa}
                   \sup_d|R_{pqr}(d)-J(d)|\right]\ll S w+o(1).\quad}      \tag{3}
$$
También aquí basta $o(1)$ para la parte positiva. Si $v\le7/19$ el indicador es uno. Para $v>7/19$, si $n^\kappa w\to0$, las raíces omitidas tienen masa $o(1)$ porque $E b_x(b_x-1)1_{b_x<n^\kappa}\le n^\kappa w$. Se obtiene entonces convergencia en probabilidad en toda la ley cuando $Sw\to0$, sin afirmar que la integral del máximo en esas raíces omitidas sea pequeña.

En cualquier raíz pequeña, llámese $R^{\rm bajo}_{pqr,x}$ a la parte de $R$ con **alguno** de los tres destinos $y$ satisfaciendo $D(y)\le n^\tau(b_x-2)$. Entonces
$$
 {\cal L}\left[1_{b_x<n^\kappa}
       \sup_d\left(R^{\rm bajo}_{pqr,x}(d)-3J(d)\right)_+\right]=o(1).     \tag{4}
$$
No se pide pérdida pequeña en (4).

### 1.2. Existencia en todas las raíces salvo masa evanescente

Supongamos $w\to0$. Se puede tomar cualquier $S\to\infty$ con $Sw\to0$. En toda la franja $v<3/8$, con probabilidad $1-o(1)$ en la ley del encargo, la misma terna de primos admite para **cada** entero $5n/4\le d\le7n/4$ al menos
$$
                         n^{2-3v-3\gamma-o(1)}                           \tag{5}
$$
soluciones $y+y'+z=d$ en $L_p,L_q,L_r$ respectivamente, con los tres sitios distintos entre sí y de $x$, y con $D_B\ge S$, $D\le T$ en los tres. Puede pedirse $\chi(x,z)=1$. La potencia es positiva. Para $3x$ esto cubre las raíces de $5n/12\le x\le7n/12$. La comparación (2) sí se aplica a $3x$ para todo $x$.

## 2. Cuentas de filas y de grados

Usaré $L=\log n$, $Z=n^m$, $M=n^{h/2}L^{-5/2}$ y
$$
 \bar f=f_0\,1_{D\le Z},\qquad R_p=1+\mu_p \bar f^2 .
$$
No se confunde $R_p$ con la cuenta de tres etiquetas. Se tiene $0\le F\le\bar f\le f_0$.

Las masas de primos están acotadas, y en una franja fija $(n^a,n^b]$ la masa es $\log(b/a)+o(1)$. Recuerdo la prueba elemental de [B-260, §2](../segmentos_crt/informe.md). Para un entero $j$, cada potencia prima en $(j,2j]$ aporta al menos un factor de su primo a $\binom{2j}{j}\le4^j$ en la fórmula de las valoraciones por suelos. Sumando intervalos diádicos se obtiene $\sum_{p^k\le X}\log p\ll X$ y por separación en $\sqrt X$, $\pi(X)\ll X/\log X$ para $X\ge2$. En $\log(\lfloor X\rfloor!)$ se reemplaza $\lfloor X/p^k\rfloor$ por $X/p^k$ con coste total $O(X)$ y las potencias de orden $\ge2$ cuestan $O(X)$ por $\sum_{d\ge2}\log d/(d(d-1))<\infty$. Comparar con la integral da $\sum_{p\le X}\log p/p=\log X+O(1)$. Sumación parcial con $1/\log X$ da la afirmación para la franja, con error $O(1/\log n)$.

Para cualquier intervalo de enteros $J_0\subseteq I$ y $p\in A$ se tiene
$$
 \mu_p(f_0 1_{J_0})=|J_0|/n+O(n^{-m}),\quad
 \mu_p f_0^2\ll n^h,\quad ED^2\ll1 .                                    \tag{6}
$$
La primera cota suma sobre $b\in B$ la cuenta $|J_0|/(pb)+O(1)$. Para la segunda, cada pareja distinta de $B$ tiene a lo sumo un cruce en $L_p$ pues el producto de tres primos excede $n$. El coste es $O(1+p|B|^2/n)$. La tercera es la cuenta en todo el intervalo de clases y de parejas.

Necesitamos el ahorro logarítmico en
$$
 E D^2\min(D,Z)\ll M,\qquad
 \sum_{p\in A}R_p/p\ll M,\qquad
 \sum_{p\in A}\mu_p(f_0-\bar f)/p\ll M/Z .                               \tag{7}
$$
Las dos últimas siguen de la primera al contar $D_A$ y usar $D_A D_B\le D^2$. Para la primera uso exactamente [B-253, (1)](../copias_filas/informe.md) con su [alcance](../copias_filas/alcance.md). En $(P,2P]$ con $s'$ primos, grado $d$, $K=\lceil n/P^2\rceil$ y $1\le n<P^3$, aquella cuenta da
$$
 E d(d-1)\min((d-2)_+,2K)\le 24(s')^2\sqrt{s'K}/n .
$$
La restricción a $2K$ es esencial. Allí cada tercer primo marca a lo sumo un índice de una fila de paso producto. La prueba toma $K$ copias con índices de marca $t-j$ y conserva un factor de cada $K$ traslaciones en las órbitas del máximo común divisor. El recuento final de residuos usa una sola copia por producto.

En nuestra aplicación los bloques tienen $P_j=2^{-j-1}n^v$ hasta cubrir la banda, con el último recortado y $P_j\ge n^u/2$. Así $n<P_j^3$, $K_j\ge Z$, $K_j\ll n/P_j^2$ para $n$ grande, y $s'_j\ll P_j/L$. El coste de cada bloque es $\ll 2^{-3j/2}M$. Sea $J_1=O(L)$ el número de bloques. Para $D\le4J_1$ basta $O(J_1^3)=o(M)$. En los restantes sitios los bloques con $d_j\ge3$ reúnen al menos $D/2$. Tomando $c_j=(1-2^{-1/4})2^{-j/4}$, cuya serie suma uno, alguno de ellos tiene $d_j\ge c_j D/2$. Allí
$$
 D^2\min(D,Z)
 \le (2/c_j)^3 d_j^2\min(d_j,Z)
 \le 5(2/c_j)^3 d_j(d_j-1)\min((d_j-2)_+,2K_j).
$$
La suma de costes converge por $\sum_j c_j^{-3}2^{-3j/2}<\infty$. Esto prueba (7).

En particular, con $\eta_p=\mu_p(f_0-F)$,
$$
 \sum_{p\in A}\eta_p/p=E D_A(f_0-F)\ll S w+M/T .                        \tag{8}
$$
En $D>T$ se paga $ED^2 1_{D>T}\ll M/T$ por (7). En el resto, donde $D_A D_B>0$, basta $O(S)D_A$ y $E D1_{D\ge2}\le2w$.

## 3. La energía de las dos primeras filas

Para $0\le U_p\le\bar f$ en cada $L_p$, con **un** $U_p$ por fila, escribo
$$
 M_p(t;U_p)=\frac pn\sum_{y\in L_p} U_p(y)1_I(t-y),\qquad
 E_{pq}(t;U_p)=C_{pq}(t;U_p,\bar f)-M_p(t;U_p).
$$
El objetivo de este paso es
$$
 \boxed{\quad
 \sum_{p\ne q\in A}\frac1{pq R_p}\frac1n
       \sum_{t\in\mathbb Z}|E_{pq}(t;U_p)|^2
       \ll n^{-m+h/2}L .
 \quad}                                                               \tag{9}
$$
La división por la energía $R_p$ permitirá introducir el coste real de esa fila en el otro factor de Cauchy. No se toma un supremo en $t$ en (9).

### 3.1. Transformada del grado en una fila

Sea $e(t)=\exp(2\pi i t)$. Usaré la cuenta de [B-152, §2, (4)](../estructura_filas/informe.md) y [B-266, (8)](../operador_filas/informe.md). Para cualquier intervalo de $N\le 2n$ índices, una clase $c_b$ por primo de una subfamilia de la franja y cualquier $\theta\in\mathbb R$,
$$
 \sum_b\left|\sum_j(1_{j\equiv c_b\bmod b}-1/b)e(j\theta)\right|
                  \ll (N n^{-u}+n^v)L.                                \tag{10}
$$
En cada bloque $P<b\le2P$ las frecuencias $k/b$ con $0<k<b$ están separadas por $1/(4P^2)$ en el círculo. Al desarrollar los indicadores centrados cada coeficiente tiene módulo $1/b$. La frecuencia más cercana a $-\theta$ cuesta a lo sumo $N/P$. La suma geométrica de las demás, ordenadas por distancia, da un total $\ll P\log(2P)$. La suma diádica prueba (10), también para las clases de máximo elegidas por separado.

Fijo $q\in A$, $N_q=n/q$ y $1\le a_q\le q$. Los índices $j$ con $a_q+qj\in I$ son consecutivos, en número $N_q+O(1)$. En ellos tomo
$$
 e_q(j)=f_0(a_q+qj)-1,\qquad
 \bar e_q(j)=\bar f(a_q+qj)-1,
$$
ambas sucesiones cero fuera. Cada primo de $B$ selecciona una clase en esos índices. Para $V_q(\theta)=N_q^{-1}\sum_j e_q(j)e(-j\theta)$, (10) y (6) dan
$$
 \|V_q\|_\infty\ll n^{-m}L,\qquad
 N_q\int_0^1 |V_q|^2\ll n^h.                                          \tag{11}
$$
Se usa $u>m$ y $n^v/N_q\le n^{-m}$. La segunda cota es Parseval.

### 3.2. Qué retardos se conservan

Defino
$$
 c_q(\ell)=N_q^{-2}\sum_j e_q(j)e_q(j+\ell),\qquad
 \bar c_q(\ell)=N_q^{-2}\sum_j \bar e_q(j)\bar e_q(j+\ell).
$$
Los $c_q$ son los coeficientes de $|V_q|^2$ salvo el signo del índice, irrelevante aquí. Hay $O(N_q)$ retardos. Por Cauchy y (11),
$$
 \sum_\ell |c_q(\ell)|\ll
    \sqrt{N_q\int_0^1 |V_q|^4}\ll n^{-m+h/2}L .
$$
Al pasar a $\bar c_q$, el coste en esta suma absoluta es
$$
 \sum_\ell|\bar c_q(\ell)-c_q(\ell)|
 \le N_q^{-2}\|\bar e_q-e_q\|_{\ell^1}
       (\|e_q\|_{\ell^1}+\|\bar e_q\|_{\ell^1})
 \ll \mu_q(f_0-\bar f).                                                \tag{12}
$$
Basta telescopar cada producto y sumar todas las parejas. Para el retardo cero se aprovecha además $\bar c_q(0)\ll R_q/N_q$. El corte en $Z$ se hace **antes** de pagar esta diagonal.

Pongo $A_p(k)=\sum_y U_p(y)U_p(y+k)$, extendiendo $U_p$ por cero fuera de $L_p$. Se tiene $A_p(k)=0$ si $p\nmid k$ y $|A_p(k)|\le(n/p)R_p$. Para la parte centrada de la segunda fila, una expansión exacta da
$$
 \begin{split}
 \frac1n\sum_t |C_{pq}(t;U_p,\bar f-1_I)|^2
 &=\frac{p^2}{n}\sum_{\ell:p\mid\ell} A_p(q\ell)\bar c_q(\ell)\\
 &\le p R_p\sum_{\ell:p\mid\ell}|\bar c_q(\ell)|.
 \end{split}                                                           \tag{13}
$$
En efecto, al igualar $y+a_q+qj=y'+a_q+qj'$ hay $y'-y=q(j-j')$. Como $p\ne q$, la condición es $p\mid j-j'$. Es la misma operación que promediar $|N_q^{-1}\sum\bar e_q(j)e(-qj\theta)|^2$ sobre las $p$ réplicas $\theta+i/p$ de la primera transformada. Puede sobrevivir cualquier múltiplo de $p$, incluido el cero.

Al dividir por $pR_p$ y sumar en $p\ne q$, cada $\ell\ne0$ cuesta a lo sumo una vez, pues $|\ell|\le n/q<n^{2u}$ para $n$ grande. El cero cuesta $\ll n^v R_q/N_q\le n^{-m}R_q$. Así el lado izquierdo de (9) con $C_{pq}(U_p,\bar f-1_I)$ en lugar de $E_{pq}$ queda acotado por
$$
 \ll \sum_q\frac1q
 \left(n^{-m}R_q+n^{-m+h/2}L+\mu_q(f_0-\bar f)\right)
 \ll n^{-m+h/2}L
$$
por (7). La potencia de $p$ de (13) se cancela antes de estimar los retardos no nulos.

### 3.3. La fila de unos

Falta controlar $C_{pq}(U_p,1_I)-M_p(U_p)$. Escribo
$$
 U'_p(\theta)=\frac pn\sum_{y\in L_p}U_p(y)e(-y\theta),\qquad
 V(\theta)=\frac1n\sum_{y\in I}e(-y\theta).
$$
Por Parseval e inversión en el círculo, la energía con divisor $n$ de esa diferencia es
$$
 n\int_0^1 |U'_p(\theta)|^2
  \left|\sum_{j=1}^{q-1}e(-j a_q/q)V(\theta-j/q)\right|^2\,d\theta.    \tag{14}
$$
En efecto el carácter de índice cero produce $M_p$. Como $|V(\theta)|\le\min(1,1/(2n\|\theta\|))$, con $\|\cdot\|$ distancia al entero, la suma de módulos es $\ll1+(q/n)\log(2q)\ll1$ y $n\int |V|\ll L$. El cuadrado del módulo de la suma es, por tanto, $O(1)$ veces la suma de módulos.

Para cada $p$ y $\alpha$,
$$
 \sum_{\substack{q\in A\\q\ne p}}\sum_{j=1}^{q-1}|U'_p(\alpha+j/q)|^2
       \ll (1+n^{2v}p/n)R_p\ll n^hR_p.                                \tag{15}
$$
En la coordenada de índice de $L_p$ se evalúa un polinomio trigonométrico en las frecuencias $pj/q$, salvo una fase y una traslación común. Son distintas, separadas por $n^{-2v}$. Para recordar la prueba de [B-260, (5)](../segmentos_crt/informe.md), se traslada el intervalo de índices para empezar por cero. Con $N$ coeficientes, el cuadrado del módulo en un punto se acota por su media en el arco de longitud $\Delta$ centrado allí más la integral en el arco de $2|U U'|$ para el polinomio $U$ y su derivada. Si los arcos tienen interiores disjuntos, la suma es a lo sumo $(\Delta^{-1}+4\pi N)$ por la suma de cuadrados de coeficientes, por Parseval y Cauchy. Aquí esa última suma es $\le(p/n)R_p$ y $N\le n/p+1$.

Tras el cambio $\alpha=\theta-j/q$ en (14) se aplica (15), usando $1/q\le n^{-u}$. En la media de (9) el coste es $\ll n^{h-u}L$, pues se divide por $R_p$ y $\sum_p1/p\ll1$. Es menor que la cota pedida ya que $m+h/2=(1-v)/2<u$. Junto con (13) y el cuadrado de una suma, resulta (9).

## 4. La tercera etiqueta elegida en la raíz

Este es el cambio de ley. Fijo para **cada** $(x,p,q,r)$ de (1) un entero cualquiera $d_{xpqr}$, sin exigir que se repita para ningún otro dato. Podrían ser los maximizadores de una discrepancia. Para $p\ne q$ pongo $K=n/(pq)$, $X=L_p\cap L_q$ y
$$
 W_{pq}(t)=\frac1K\sum_{\substack{x\in X\\b_x\ge3}}
          \sum_{r\in A_x\setminus\{p,q\}}
       \frac r{b_x-2}\,1_{z\in L_r}F(z)\chi(x,z),
       \qquad z=d_{xpqr}-t .                                           \tag{16}
$$
Para $V_{pq}\ge0$, el recuento en los dos órdenes es
$$
 {\cal L}\left[\frac rn\sum_{z\in L_r}F(z)\chi(x,z)
           V_{pq}(d_{xpqr}-z)\right]
  =\sum_{p\ne q}\frac1{pq}\frac1n\sum_t W_{pq}(t)V_{pq}(t).             \tag{17}
$$
Una vez fijados $p,q$, un mismo $r$ aparece a lo sumo una vez en (16). Dos apariciones obligarían a dos sitios distintos de $I$ en la misma clase módulo $pqr>n$.

Probaré que
$$
 \boxed{\quad
 \sum_{p\ne q}\frac{R_p}{pq}\frac1n\sum_t W_{pq}(t)^2
 \ll T^2 M + n^{h-\kappa} M^2 + n^{h+\tau} M .
 \quad}                                                               \tag{18}
$$

**Términos cruzados.** Dos sumandos distintos tienen etiquetas $r\ne r'$. Tras las dos reflexiones y traslaciones, los soportes de sus filas cortan un intervalo de longitud a lo sumo $n$ en una misma clase módulo $rr'$. Hay a lo sumo $n/(rr')+1$ enteros, por lo que, antes de los pesos $1/(K(b_x-2))$, el producto contribuye $\ll T^2$ a la media en $t$. Los pesos suman $\le|X|/K\ll1$. Esto da el primer término de (18) al sumar con (7). El argumento no requiere que los objetivos coincidan.

**Diagonal.** Para la pareja fija su aportación exacta a $n^{-1}\sum_t W_{pq}^2$ es
$$
 \frac1{K^2}\sum_{x\in X:b_x\ge3}\frac1{(b_x-2)^2}
     \sum_{r\in A_x\setminus\{p,q\}} r\,\mu_r(F^2\chi(x,\cdot)).         \tag{19}
$$
En una raíz con $b_x<n^\kappa$, la última media es $\ll n^\tau (b_x-2)$ por $F\le f_0$, (6) y el recorte de $\chi$. Se cancela el otro $b_x-2$ al sumar en $r$. Como $n^v/K\le n^h$ y $|X|\ll K$, esta parte cuesta $\ll n^{h+\tau}$ por pareja. Da el último término de (18).

Para $b_x\ge n^\kappa$ la media se acota por $R_r$. Aplicando $r/K\le n^h$ y $1/(pqK)=1/n$ a (19) con el peso $R_p/(pq)$, el coste es a lo sumo
$$
 \frac{n^h}n\sum_{x:b_x\ge\max(3,n^\kappa)}
       \sum_{p,q,r\in A_x}^{\ne}\frac{R_p R_r}{(b_x-2)^2}
 \ll \frac{n^{h-\kappa}}n\sum_x\sum_{p\ne r\in A_x} R_pR_r
 \ll n^{h-\kappa}M^2 .
$$
En la primera desigualdad se suman los $b_x-2$ valores de $q$ y se usa $1/(b_x-2)\le3/b_x$. En la última se cuenta la intersección exacta de $p,r$, que tiene $n/(pr)+O(1)$ sitios, y se usa (7). Así se pagan las dos normas de fila sin imponerles un máximo común más costoso.

Tomando $V_{pq}=|E_{pq}(\cdot;U_p)|$, Cauchy en (17) y las cotas (9), (18) dan
$$
 {\cal L}\left[\sup_d\frac rn\sum_{z\in L_r}F(z)\chi(x,z)
                    |E_{pq}(d-z;U_p)|\right]=o(1).                   \tag{20}
$$
En efecto el cuadrado queda acotado por una constante por
$$
 n^{-m+h/2} L\big(T^2 M+n^{h-\kappa} M^2+n^{h+\tau}M\big)
 = n^{-m+h+2\gamma}L^{-3/2}+L^{-4}+L^{-3/2}.
$$
Aquí $h+2\gamma<m$, $5h/2-m-\kappa=0$ y $2h-m+\tau=0$. El ahorro logarítmico de (7) permite incluir las igualdades. Las funciones de (20) tienen soporte finito en $d$, y (17) admite cada elección de máximos.

**Contraste con etiquetas independientes.** Para la medida $\sum_{p,q,r}^{\ne}1/(pqr)$ se usa en (17) el peso $W_{pq}(t)=\sum_{r\ne p,q}1_{z\in L_r}F(z)$, con $z=d_{pqr}-t$. En $n^{-1}\sum_t W_{pq}^2$ la diagonal cuesta $\sum_r R_r/r\ll M$ y los términos cruzados $\ll T^2\sum_{r\ne r'}1/(rr')\ll T^2$. Basta $O((M+T^2)M)$ en (18), que da (20) con $\chi=1$ para todo $v<3/8$. La ley de raíz necesita el cálculo distinto de (19). Sin aprovechar el divisor que queda después de sumar en $q$ ni recortar las raíces pequeñas, el producto en (20) tendría en general la cota $n^{5h/2-m}L^{-4}$ para la diagonal, que deja de ser pequeña al pasar $7/19$.

## 5. Retirar el exceso de la segunda fila

Sea $G=\bar f-F\ge0$. Por (6) y (8), para todo $t$,
$$
 C_I(t)-\eta_p-O(n^{-m})\le M_p(t;F)\le C_I(t)+O(n^{-m}),
 \qquad 0\le M_p(t;G)\le\eta_p .
$$
Aquí se usa el intervalo $I\cap(t-I)$. La identidad que evita un tercer factor grande es
$$
 C_{pq}(t)=M_p(t;F)+E_{pq}(t;F)-C_{pq}(t;F,G),
 \qquad
 0\le C_{pq}(t;F,G)\le C_{qp}(t;G,\bar f)
                    =M_q(t;G)+E_{qp}(t;G).                            \tag{21}
$$
Tras permutar $p,q$, el peso retirado $G$ está en la primera fila, donde (9) solo pide la norma cuadrática, y el tercer peso de (16) sigue siendo $F$. En particular,
$$
 \begin{split}
 (C_{pq}(t)-C_I(t))_+ &\le |E_{pq}(t;F)|+O(n^{-m}),\\
 |C_{pq}(t)-C_I(t)| &\le |E_{pq}(t;F)|+|E_{qp}(t;G)|
                              +\eta_p+\eta_q+O(n^{-m}).
 \end{split}
$$
Aplicamos (20) en ambos órdenes. Como $\mu_r F\ll1$ y la marginal de $p$ o $q$ en (1) es $\ll1/p$ o $\ll1/q$, (8) paga los otros términos. Esto demuestra (2), también en la versión independiente.

Para pasar a (3) se usa
$$
 \frac rn\sum_{z\in L_r}F(z) C_I(d-z)
    =\frac1n\sum_{y\in I} M_r(d-y;F)
    \in [J(d)-\eta_r-O(n^{-m}),\ J(d)+O(n^{-m})].
$$
El mismo argumento da (4) por positividad, tomando la unión de los tres casos posibles para el sitio que cumple el recorte, y permutando las etiquetas en (2). La comparación para el producto independiente da igualmente el análogo de (3) sin el indicador y con $1/(pqr)$.

### 5.1. Cuantiles de la raíz y número de soluciones

Queda (5). Hace falta mostrar que el recorte de $\chi$ deja suficiente peso en la tercera fila, aunque $b_x$ sea pequeño. Sea
$$
 H=\{D\ge2\},\qquad G_A=(D_A-1)_+/s_A .
$$
La cuenta centrada de [B-262, §3](../momento_filas/informe.md) se puede hacer aquí con solo dos familias. Se tiene
$$
 E1_H(D_A/s_A-D_B/s_B)^2\ll w+\rho .                                   \tag{22}
$$
En efecto los coeficientes $c_p=1/s_A$ en $A$ y $-1/s_B$ en $B$ cumplen $\sum c_p/p=0$. En el cuadrado de $\sum c_p1_{L_p}$, los términos con dos primos distintos se pueden calcular en todo $I$, pues se anulan fuera de $H$. Su contribución es $-\sum c_p^2/p^2+O(n^{2v-1})$. La diagonal restringida a $H$ cuesta $O(w)$ por $E1_H D\le2w$. Esto prueba (22).

Por Cauchy, (6), (7) y (22),
$$
 E D_A |F-G_A|\ll \sqrt{w+\rho}+S w+M/T=o(1).                          \tag{23}
$$
En $H$ se sustituye primero $G_A$ por $D_A/s_A$, con coste $\ll w$ al integrar contra $D_A$, después por $f_0$ mediante (22) y por último por $F$ con (8). Fuera de $H$ ambos pesos originales son cero. Elijo una constante $C>1+2s_B/s_A$ válida uniformemente. En $D>C D_A$ con $D_A\ge2$ se cumple $|D_A/s_A-D_B/s_B|\ge D_A/s_A$. Así
$$
 E D_A G_A\,1_{D>C D_A}\ll w+\rho.                                     \tag{24}
$$

Para cada $r\in A$ pongo
$$
 m_r(j)=\mu_r(G_A1_{D_A\le j}),\qquad
 e_r=\mu_r(|F-G_A|+G_A1_{D>C D_A}).
$$
Por (23)–(24), $\sum_r e_r/r=o(1)$. Si $b_x\ge3$ y $D_A(z)\le b_x$, $D(z)\le C D_A(z)$, entonces $D(z)\le n^\tau (b_x-2)$ para todo $n$ grande, ya que $\tau>0$ y $b_x/(b_x-2)\le3$. Por tanto
$$
                       \mu_r(F\chi(x,\cdot))\ge m_r(b_x)-e_r .         \tag{25}
$$
La masa de (1) en un par $(x,r)$ con $r\in A_x$ y $b_x\ge3$ es $(b_x-1)/n=s_A G_A(x)/n$. Para cada $a\ge0$,
$$
 {\cal L}\,1_{m_r(b_x)\le a}
 \le s_A\sum_{r\in A}\frac1r\mu_r(G_A1_{m_r(D_A)\le a})
 \le s_A^2 a .                                                        \tag{26}
$$
La última desigualdad se comprueba por fila tomando el último nivel $j\in\{0,\ldots,|A|\}$ con $m_r(j)\le a$, o el conjunto vacío si no existe. Es una cuenta de cuantiles que permite empates. No presupone independencia entre $x$ y $r$.

Para todo objetivo central y todo $z\in I$, $C_I(d-z)\ge1/4-1/n$. Luego la mínima densidad de representaciones con $\chi(x,z)=1$ en esos objetivos es al menos
$$
          (1/4-1/n)(m_r(b_x)-e_r)-B_{pqr,x}.
$$
Sea $\xi_n={\cal L}(e_r+B_{pqr,x})=o(1)$ por (2) y (23)–(24). Tomamos $a_n=L^{-1}+\sqrt{\xi_n}$. Por (26) y Markov, salvo masa $o(1)$ se tiene $m_r(b_x)>a_n$ y $e_r+B_{pqr,x}\le a_n/16$. Así la misma terna da densidad al menos $a_n/8$ en todos los objetivos centrales para $n$ grande. Se puede tomar, por ejemplo, $S=\max(2,\lfloor(w+1/n)^{-1/2}\rfloor)$.

Si se fija uno de los destinos en $x$, los otros dos tienen $O(1+n/(qr))$ posibilidades para los primos restantes $q,r$. Si coinciden dos destinos, el valor común tiene $O(1+n/(pq))$ posibilidades para las etiquetas correspondientes $p,q$, y el otro queda determinado. Sumando las seis excepciones y reponiendo $pqr/n^2$ y el peso máximo, se pierde $O(n^{v-1+3\gamma})=o(1/L)$. Cada solución superviviente contribuye $\ll n^{3v-2+3\gamma}$, de donde (5). Se mantienen las mismas excepciones de ternas para todos los $d$. Este resultado es sobre filas de longitud $n/p+O(1)$ y destinos de grado alto. [B-265, §5.1](../cuatro_colores/informe.md) permitía borrar todos los testigos de tres términos en una escala más corta y con otra clase de destinos.

### 5.2. Borrado de aciertos compartidos

Puede exigirse además que los conjuntos de aciertos de $y,y',z$ sean disjuntos dos a dos y que cada uno comparta con la raíz solo su primo prescrito. Al cotejar la rama principal encontré el recuento pertinente en el anexo B de `research/reviews/lectura_operador/informe.md` en `11cf6ac4fca7719da0ba3dc0301f997f0543d78a`, posterior a la reserva. Reproduzco el argumento de ese lector para (5), con el peso y los objetivos de esta nota.

Si $y$ acierta también en $q$ o $r$, por ejemplo en $q$, hay $O(n/(pq))$ opciones para $y$ y, fijada esta, $O(n/(qr))$ para la pareja restante. El coste normalizado es $O(T^3/q)$. Si $y,y'$ comparten una etiqueta $\ell$ diferente de las tres prescritas, hay $O(n/(p\ell))$ opciones para $y$. Después $y'$ queda determinado módulo $q\ell r$ porque debe cumplir además $y'\equiv d-y-a_r\bmod r$. Hay a lo sumo una posibilidad en $I$. Al sumar sobre $\ell$ se paga $O(T^3qr/n)=O(n^{3\gamma-m})$. Estas dos cuentas, permutando las tres etiquetas, cubren todos los aciertos comunes entre destinos.

Por (7), las raíces con $D>T$ tienen masa $\ll M/T=o(1)$. Fuera de ellas, para cada $\ell\ne p$ que acierte en $x$, exigir que $y$ acierte en $\ell$ permite $O(n/(p\ell))$ opciones. Fijada una, quedan $O(n/(qr))$ parejas. La suma de los costes de estos aciertos en los tres destinos es $O(T^4 n^{-u})$. Todas las pérdidas de densidad anteriores son $o(1/L)$ pues $4\gamma<m<u$. Por ello la misma potencia en (5) subsiste con estos borrados.

## 6. Repetir un paso da una conclusión opuesta

Reconstruyo la parte de [B-266, (6)](../operador_filas/informe.md) necesaria para comparar exactamente las dos leyes. Tomo $S=2$ y $w\to0$. El argumento siguiente para pesos sin marcas evita la entrada de levantamiento de frecuencias de B-152.

Para $t\equiv2a_p\bmod p$ sea
$$
 C_p(t;U,V)=\frac pn\sum_{y\in L_p} U(y)V(t-y).
$$
El otro término, si pertenece a $I$, está automáticamente en $L_p$. Sea $Q_p(t;U)=C_p(t;U,f_0-1_I)$ en esa clase. Para $U=F$ o $f_0-F$ se tiene
$$
 \frac pn\sum_{t\equiv2a_p\ (p)} |Q_p(t;U)|^2
       \ll n^{-2m+h}L^2 .
$$
En la coordenada $t=2a_p+pj$ es la convolución de dos sucesiones de índices, dividida por $N_p=n/p$. Las transformadas normalizadas por $N_p$ tienen integrales de su módulo al cuadrado $\ll n^h/N_p$ por (6). Para la segunda se tiene además la cota uniforme de (11). Parseval da la desigualdad. La inversión de la convolución en $j$ tiene integral absoluta de los coeficientes $\ll n^h$ por Cauchy, pues el factor de inversión es $N_p$. La del cuadrado del módulo es por tanto $\ll n^{2h}$ al multiplicar las integrales, con frecuencias dadas por diferencias.

Restringimos $t$ a $[2,2n]$ y además a cualquier clase $z\bmod q$, $q\ne p$. Es una clase en el índice $j$. Para aplicar (10) al cuadrado anterior se puede tomar el máximo de la discrepancia en la clase de cada $q$ antes de integrar, ya que (10) es uniforme en las clases y la frecuencia. Tras dividir por $N_p$ se obtiene
$$
 \sum_{\substack{q\in A\\q\ne p}}\frac1q\max_{z\bmod q}
 \frac{pq}n\!\!\!\sum_{\substack{2\le t\le2n\\t\equiv2a_p\ (p)\\t\equiv z\ (q)}}
 |Q_p(t;U)|^2
 \ll n^{-2m+h}L^2+n^{2h-m}L=o(1).                                    \tag{27}
$$
En esta expresión $p$ queda fijo. El segundo término usa $p n^{v-1}\le n^{-m}$ y $2h<m$.

Como en (21), ahora usando $f_0$ sin recortar como mayorante,
$$
 C_p(t;F,F)\ge C_I(t)-2\eta_p-O(n^{-m})
                      -|Q_p(t;F)|-|Q_p(t;f_0-F)|.
$$
Para $d\equiv3a_p\bmod p$, el tercer término en $L_q$ debe estar en $X=L_p\cap L_q$. La densidad con pasos $p,p,q$ es exactamente
$$
 R_{ppq}(d)=\frac{p^2 q}{n^2}
      \sum_{\substack{y+y'+z=d\\y,y'\in L_p,\ z\in L_q}}F(y)F(y')F(z)
    =\frac1K\sum_{z\in X}F(z)C_p(d-z;F,F).                             \tag{28}
$$
Por (27), (8) y Markov, salvo parejas de masa $\sum1/(pq)=o(1)$, **para cada** $d$ central de la clase indicada, $C_p(d-z;F,F)\ge1/8$ en todos salvo $o(K)$ sitios de $X$. En efecto $d-z$ recorre parte de la progresión con residuos $2a_p$ y $d-a_q$, y la referencia es al menos $1/4-1/n$. La excepción de sitios puede variar con $d$.

En (22), donde $D_B/s_B\ge D_A/(2s_A)$ y $D_A\ge2$, se tiene $D_A^2/(1+D_B)\ll D_A$. En el resto con $D_A\ge2$, el cuadrado de (22) domina una constante por $D_A^2$. Así
$$
 \sum_{p\ne q\in A}\frac1{pq}\frac1K\sum_{z\in X}\frac1{1+D_B(z)}
 = E\frac{D_A(D_A-1)}{1+D_B}\ll w+\rho .                              \tag{29}
$$
La media análoga para $1_{D>T}$ es $\ll M/T=o(1)$. Por Markov, para casi todas las parejas, salvo $o(K)$ sitios adicionales se conserva el recorte y la media interior de (29) es $\le\sqrt{w+\rho}$, salvo una constante. En los sitios conservados para cada $d$, de número $(1-o(1))K$, Cauchy da media de $1+D_B$ con divisor $K$ al menos $(1-o(1))$ dividido por esa media interior. Usando $(D_B-1)_+\ge (1+D_B)-2$ en (28) se obtiene
$$
 \min_{\substack{5n/4\le d\le7n/4\\d\equiv3a_p\ (p)}}R_{ppq}(d)\to\infty .
$$
Por la marginal de parejas de (1) esto sigue valiendo para casi toda terna de la ley del encargo, **a la vez** que (3) cuando $v\le7/19$. En particular se puede elegir en ambos ensayos cualquier $d=3x+kpq$ del intervalo central. Existen tales $k$ porque $pq=o(n)$. Para $3x$ se exige que ese objetivo sea central en la afirmación de divergencia.

En tres filas distintas el paso de (28) que imponía $z\equiv a_p$ ya no vale. El residuo de $y'\in L_q$ módulo $p$ puede cambiar. El ensayo del §8 lo distingue en $d=3x$ con una terna de sitios diferentes de la raíz.

## 7. Tres focos para el peso sin recorte y alcance para el problema

### 7.1. Fallo en masa en un solo objetivo prescrito

Para $f_0$ llamaré $R^{(0)}_{pqr}$ a la suma de tres filas distintas. En toda la franja del encargo, para **cualquier entero central $d$ fijado de antemano**, hay clases con
$$
          {\cal L}\,1_{\{R^{(0)}_{pqr}(d)\gg n^{6u-2}\}}\gg1 .         \tag{30}
$$
En (30) la desigualdad dentro del indicador significa una cota inferior con una constante fija positiva. Se puede partir de clases arbitrarias. Más precisamente, para $1/\log n\le\delta\le\delta_0$ con $\delta_0$ suficientemente pequeña en función de las cotas inferiores de $s_A,s_B$, basta modificar primos de masa recíproca $O(\delta)$ para obtener
$$
          {\cal L}\,1_{\{R^{(0)}_{pqr}(d)\ge c\delta^3 n^{6u-2}\}}
                          \ge c'\delta^3                              \tag{31}
$$
con $c,c'>0$ uniformes. La ley de (31) es la de las **nuevas** clases. Esto deja fuera la posible explicación de una sola raíz excepcional en el contraste (30).

Elijo en $A$ tres grupos $A_1,A_2,A_3$ disjuntos y análogamente $B_1,B_2,B_3$ en $B$, cada uno de masa entre $\delta$ y $2\delta$. Se consiguen por acumulación, pues cada primo aporta $\le n^{-u}=o(1/L)$. Las etiquetas de $A_i\cup B_i$ tomarán la clase de $Y_i$. Elijo $Y_1,Y_2$ independientemente uniformes en el intervalo entero $J_0=[2n/5,3n/5]\cap\mathbb Z$ y $Y_3=d-Y_1-Y_2$. Los tres pertenecen a $I$ para $n$ grande, ya que $n/20\le Y_3\le19n/20$.

En $\gg n$ sitios $x$ hay a lo sumo un acierto de $A$ antes de cambiar nada, por $E D_A=s_A+o(1)$ y $s_A\le\log(v/u)+o(1)<1$. Fijo uno de ellos y $p\in A_1,q\in A_2,r\in A_3$. Las condiciones $Y_1\equiv x\bmod p$, $Y_2\equiv x\bmod q$, $Y_3\equiv x\bmod r$ dan $|J_0|/p+O(1)$ opciones para $Y_1$ y, fijada una, $|J_0|/(qr)+O(1)$ para $Y_2$. Se pueden exigir distintos $x,Y_1,Y_2,Y_3$ con probabilidad conjunta todavía $\gg1/(pqr)$. En efecto, fijar un $Y_i=x$ deja $O(n/(p_jp_k))$ opciones para los otros dos por el resto chino, con $(p_1,p_2,p_3)=(p,q,r)$. Igualar $Y_i=Y_j$ deja $O(n/(p_ip_j))$ valores comunes. El coste relativo es $O(n^{v-1})$. Aquí se ha usado $p_jp_k=o(n)$ uniformemente.

En cada éxito, $3\le b_x\le7$ después del cambio. Cada grupo de $A$ aporta a lo sumo dos primos, por ser $0<|x-Y_i|<n$ y exceder $n$ el producto de tres. El resto de $A$ aporta a lo sumo uno. El término $(Y_1,Y_2,Y_3)$ en la fila de la terna satisface
$$
 \frac{pqr}{n^2}\prod_{i=1}^3 f_0(Y_i)
    \ge \frac{n^{3u}}{n^2}\left(\frac{\delta n^u}{s_B}\right)^3,
$$
pues $|B_i|\ge\delta n^u$. Por linealidad de la esperanza, el número de éxitos, sumado en los sitios y las ternas señaladas, tiene media $\gg n\delta^3$. Cada uno cuenta en (1) con peso al menos $1/(5n)$. Alguna elección da (31). El peso $F$ borra los tres centros porque $\delta n^u>T$ para $n$ grande.

En (30) se toma $\delta$ constante. Si existiera una sucesión con $w\to0$, tomar $\delta=1/L$ mantendría $w\to0$ después del cambio, ya que las nuevas clases añaden a lo sumo $O(\delta n+n^v)$ incidencias. Sin embargo (31) fuerza
$$
               {\cal L}R^{(0)}_{pqr}(d)\gg n^{6u-2}/L^6\to\infty .
$$
En esta variante condicional podría ser evanescente la probabilidad del suceso. Solo se refuta, dada la existencia de la sucesión inicial, la ley en media para $f_0$. La modificación no garantiza conservar una cobertura. Tampoco se refiere a $d=3x$ variable con la raíz.

### 7.2. Qué queda para una pérdida fija

Las fórmulas (2)–(5) dan condiciones necesarias para pérdida pequeña. Por ejemplo, sea $F=f_*$ y en (5) exijamos solo $D_B\ge 2$ y los borrados de §5.2. Un límite inferior positivo uniforme para la probabilidad de que **falte** algún objetivo central, con las ternas ausentes contadas como fallos, excluiría $w\to0$. La prueba es por contradicción usando (5) con $S\to\infty$. Si no hubiese sucesión de pérdida tendente a cero, habría $\epsilon>0$ con $w\ge\epsilon$ en la franja para todo tamaño grande. En un corte fijo $\exp(-1-\epsilon)<t<1/e$ están todos esos primos. El número total de incidencias del corte es $(\log(1/t)+o(1))n$ por la cuenta de primos del §2 y $\pi(n)=o(n)$. El exceso no disminuye al añadir clases. Así quedaría una proporción positiva de sitios sin cubrir y $\limsup\varepsilon_n\le t<1/e$, por extensión de las elecciones con cortes mayores. No he probado esa probabilidad de fallo ni mejorado el límite.

**Primer paso pendiente para las tres filas.** Si $v>7/19$, aplicar el máximo en $d$ solo a las soluciones con $b_x<n^\kappa$ y
$$
      D(y),\ D(y'),\ D(z)> n^\tau (b_x-2).
$$
Por (4) cualquier divergencia para $f_*$ ha de venir de este sector. Se puede ensayar primero $d=3x$ separando en (19) las parejas de etiquetas $p,r$ que reaparecen en varias raíces de grado pequeño. Para este objetivo $t=3x-z$ cae siempre en la clase $2a_r\bmod r$ y las posiciones de $z$ para dos raíces comunes difieren, a $t$ fijo, en un múltiplo de $3pr$. Falta explotar esa dependencia antes de Cauchy. Una cuenta de raíces sin tercer término seleccionado omite precisamente el coste $n^{h-\kappa}$ de (18). Para la vía de pérdida fija, un ensayo distinto es buscar una obstrucción aritmética para (5) en $3x$, con las incidencias disjuntas de §5.2. El simple argumento de congruencia del §6 ya no la proporciona.

## 8. Fuentes, comprobaciones y relevo

La asignación de `r20/tres_raices` solo cambiaba el catálogo frente a la base. Cotejé los siete SHA-256 de la ficha B-269 tanto en la copia de reserva como en `main` en `11cf6ac4fca7719da0ba3dc0301f997f0543d78a`, versiones 92/13/168. Se incorporaron los alcances de B-260 y B-266 sin cambiar las fuentes usadas. No había remoto. La prueba se mantiene en la copia 90/13/166.

Leí las fuentes de la ficha y las demostraciones utilizadas. La premisa matemática que tomo del proyecto es (1) de B-253, con la precisión de su revisión. La cuenta de caracteres de B-152, las estimaciones elementales de B-260, el argumento centrado de B-262 y el caso de B-266 con paso repetido se reconstruyen en esta nota. B-265 da el contraste de escala y borrados. La lectura de los dictámenes, de B-152 y de las dependencias históricas es parcial, limitada a las secciones pertinentes. En el anexo A de la revisión de B-266 se emplean también autocorrelaciones, allí para un segundo momento en todos los objetivos con dos etiquetas. El §5.2 adapta el anexo B. No se presupone ningún resultado de esos anexos.

| Fuente adicional | SHA-256 |
|---|---|
| [B-253, §§1–6](../copias_filas/informe.md) | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| [Dictamen de B-253, §§1–2](../../reviews/lectura_copias/informe.md) | `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334` |
| [B-152, §2](../estructura_filas/informe.md) | `22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21` |
| [B-265, §5.1](../cuatro_colores/informe.md) | `dd93f5c1f5cee0c7d497b3a0410fcfd06638abd7090d8111f4fc585e922f33df` |
| Dictamen de B-266 en la revisión de `main` arriba indicada, §6 y anexos | `6e928645a002af56165cd6cad4a55d7ab27e6a14502a80fcd4f8b2f76f4e0c70` |
| [Verificador propio](verificar.py) | `2f0dd41b69aa70d566a98e52ce1e7eec9a3c416d4c94a90f8c0c2930e2609196` |

Desde la raíz, con Python 3.12.14 y la biblioteca estándar, ejecuté

~~~sh
f=research/packets/tres_raices
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
sha256sum "$f/informe.md" "$f/verificar.py"
~~~

Las cuatro ejecuciones dieron códigos 0, 10, 0, 10, con idéntica salida estándar para cada modo entre los dos intérpretes, y sin salida de error. Repetí desde la carpeta del paquete con ruta absoluta. En estas ocho ejecuciones, limitadas por proceso a ocho segundos de reloj, ocho segundos de CPU y $2\,000\,000\,000$ bytes de espacio de direcciones, medí como máximo 0,870 segundos de reloj y 15.216 KiB de memoria residente. Las salidas son

~~~text
CONTROL_OK límites 1400 banda (26061, 26351, 5, 15, 2, 222, 6, (222, 62, 28), (222, 62, 318), (3, 11850, 11865)) réplicas (360, 85, 239, 10)
VIOLATION: cota por réplicas p 7 q 11 directo 132864977701308106 cota 84676873043329680
~~~

* Las 1.400 pruebas racionales incluyen $v=7/19$ y los dos bordes para $\gamma$ en el balance de (20). El uso de $\gamma>h/2$ en (8) y $4\gamma<m$ en la aplicación se mantiene.
* Para $n=10^{12}$, $u=0{,}368$, $v=0{,}3684$, $\gamma=0{,}06$, hay 29 primos, diez en $A$. Se hallan los extremos por potencias enteras. Las raíces se enumeran por tres etiquetas de $A$, y el soporte de $F$ en cada $L_p$ por una de $A$ y dos de $B$, pues ningún producto de tres permite dos sitios. El primer perfil tiene quince raíces de grado en $A$ al menos tres y pierde dos sitios del soporte por el recorte. De 222 ternas ordenadas, en seis se infracuenta en $3x$ si se exige que el tercer término pase también por la primera clase como en (28). Hay una solución explícita con tres destinos distintos de la raíz.
* Se reconstruyen (17) y (19) con el peso entero $s_B f_*$, tanto en $3x$ como alineando los objetivos en función del tercer primo. Las 62 parejas ordenadas con varias columnas en (16) generan 28 y 318 coincidencias, respectivamente, entre columnas distintas. El perfil de tres focos en $0{,}47n$, $0{,}52n$, $0{,}51n$ da tres ternas en el orden de los grupos de (31). Sus contribuciones individuales de los focos en $3n/2$, multiplicadas por mil y redondeadas hacia abajo, van de 11.850 a 11.865.
* Las 360 comparaciones de (13) usan convolución directa y autocorrelaciones enteras después de retirar denominadores. En 85 la energía supera la diagonal y en 239 queda por debajo. En diez perfiles de fila se comprueba (12) con recorte efectivo. El mutante conserva la energía directa y presupone que solo el retardo cero contribuye a la cota superior de (13). La desigualdad falla con $n=313$, $p=7$, $q=11$.

Repetí también, con `-B`, los cuatro modos de los programas de autor en `operador_filas`, `cuatro_colores`, `estructura_filas` y `copias_filas`. Se recuperaron los 1.820 perfiles y 3.282 pruebas de congruencia de B-266, los 100.001 objetivos con multiplicador uno de B-265, los 108 sistemas de B-152 y los 267 casos de B-253. Todos los mutantes dieron 10. El filtro del paquete propio pasó con cero errores y cero avisos. El control público de la copia dio 2.516 archivos, 482 módulos, 262 lemas y objetivos, 127 investigaciones y cuatro reservas. Se comprobaron los blancos también contra el vacío para los dos archivos nuevos. Estos controles finitos no demuestran los límites. Quedan la lectura matemática independiente y el ensayo de §7.2. No ejecuté Lean, ni hice integración o cambio de estado.
