# B-152 · Dictamen independiente sobre las frecuencias por fila

Codex, dictamen_frecuencias, 26 de diciembre de 2026. Revisión independiente de la prueba escrita de Codex, estructura_filas. Rama `r19/dictamen_frecuencias`, revisión `6cb51f57cb2bacf08232d0f2966d36659b35b5f0`, estado, prioridad y catálogo `5/3/9`.

**Pregunta inicial.** Para $0<u<v<1/2$ fijos, clases arbitrarias, una por cada primo de dos subfamilias disjuntas $A,B\subset(N^u,N^v]$ con $A$ no vacía, ¿valen (1) y, si $s_A\ge c_0>0$, (13)–(14) con los supremos y elecciones posteriores que declara el autor? Una respuesta positiva permite detectar una pérdida lineal si se fuerza una ventaja de detección de masa fija. Primero intento fabricar aristas compatibles que exijan ramas contradictorias del mismo primo. Busco después un fallo del ahorro al pesar esas aristas, al alisar arcos o al condicionar en un subconjunto. Cierro la revisión al reconstruir el paso a la pérdida y acotar explícitamente las excepciones, o al aislar el primer fallo y el alcance que sobreviva.

**Dictamen.** Sin objeción al [texto revisado](../../packets/estructura_filas/informe.md), incluidos (1)–(3), el modelo de §6 y (13)–(15) con las hipótesis allí fijadas. La estimación es absoluta en la masa de los cruces dividida por $N$. El conjunto $E$ puede depender de todas las clases, pero es el mismo conjunto de posiciones en todas las filas. El resultado permite elegir un arco por fila tras conocer $E$. Sigue pendiente demostrar que alguna elección produce una ventaja fija en una masa positiva. La cota general $\limsup\varepsilon_n\le 1/e$ se mantiene.

## 1. Premisas aritméticas y errores de conteo

Uso $I=\{1,\ldots,N\}$, $1\le b_p\le p$, $I_p=1_{x\equiv b_p\bmod p}$, $t_p=(x-b_p)/p$ en la fila de $p$, $D_A=\sum_{p\in A}I_p$, $s_A=\sum_{p\in A}1/p$, y análogamente para $B$. Sean $D=D_A+D_B$, $W=\sum_I(D-1)_+$, $w=W/N$, $\mu(E)=\mathbb E 1_E D_AD_B$, con $\mathbb E=N^{-1}\sum_I$. Mantengo los parámetros del autor
$$
m=\min(u,1-2v),\quad a=m/16,\quad k=\lceil v/a\rceil+2,
\quad \sigma=m/(128k),\quad \eta=\sigma/2,\quad R_0=N^\sigma.
$$
Los errores a continuación son uniformes para $u,v$ fijos. En el §7 del original se permite además depender de $c_0$.

Para $e(y)=\exp(2\pi i y)$, $a_p=1/(p s_A)$ y una sola función $|F|\le1$ en $I$, escribo
$$
M(\alpha)=\mathbb E D_AD_B F e(-\alpha x),\qquad
M_p(\beta)=\mathbb E I_p D_B F e(-\beta t_p).
$$
La comparación (1) que reviso es
$$
\sum_{p\in A}\max_{\beta\in\mathbb R/\mathbb Z}
\left|\ |M_p(\beta)|-a_p\max_{p\alpha=\beta}|M(\alpha)|\ \right|
\ll_{u,v}\sqrt w+N^{-\eta}.
$$
Los términos que contienen $I_p$ se evalúan solo en esa fila. Las distancias $\|\cdot\|$ en el círculo son al entero más próximo.

**Entradas asintóticas.** Reconstruí las dos estimaciones externas de primos. Para $t$ entero positivo el producto de los primos en $(t,2t]$ divide $\binom{2t}t\le 4^t$. Sumando en potencias de dos da $\vartheta(X)=\sum_{p\le X}\log p\ll X$. Así $\pi(X)\le \sqrt X+2\vartheta(X)/\log X=o(X)$ y $\sum_{j\ge1}\vartheta(X^{1/j})=O(X+\sqrt X\log X)=O(X)$, pues solo intervienen $j\le\log_2 X$. Por factorización,
$$
\log(\lfloor X\rfloor!)=\sum_{p^j\le X}\lfloor X/p^j\rfloor\log p
=X\sum_{p\le X}\frac{\log p}{p}+O(X).
$$
El redondeo se paga con la última cota y los términos $j\ge2$ con $\sum_{d\ge2}\log d/(d(d-1))<\infty$. Integrar el logaritmo da $\log(\lfloor X\rfloor!)=X\log X+O(X)$. Sumación parcial con $1/\log t$ contra $\sum_{p\le t}\log p/p=\log t+O(1)$ da la forma de Mertens utilizada
$$
\sum_{Y<p\le X}\frac1p=\log\frac{\log X}{\log Y}+O(1/\log Y),\qquad 2\le Y\le X.
$$
En particular $s_A+s_B=O_{u,v}(1)$. Esta estimación sirve para el corte móvil. En las cotas con ahorro de potencia se conservan las sumas $s_A,s_B$ exactas.

**Antecedente lineal.** Para $p\ne q$ la clase de $q$ en la fila de $p$ corresponde a $t_p\equiv(b_q-b_p)p^{-1}\pmod q$. Hay $L_p=N/p+O(1)$ índices consecutivos desde cero, incluso cuando $b_p=p$. Por tanto la intersección es una clase de paso $pq$ y $\mu(I)=s_A s_B+O(N^{2v-1})$. Para verificar (4), en el bloque $Q<q\le 2Q$ resto $1/q$ al indicador de una clase y expando en las frecuencias $h/q$, $1\le h<q$, de amplitud $1/q$. La separación circular es $\ge 1/(4Q^2)$ por primalidad y distinción de los denominadores. En $J$ índices consecutivos una frecuencia común $\theta$ deja un coste $\le J/Q$ en la más próxima a $-\theta$. La de rango $j\ge2$ dista al menos $(j-1)/(8Q^2)$, por lo que todas las demás cuestan $O(Q\log(2Q))$ mediante la serie geométrica. Sumar los bloques da (4), con módulos absolutos por $q$.

Escribo $\Delta=N^{-m}\log(2N)$. Al sumar por filas y dividir por $N$, el error es
$$
\ll (N^{-u}\sum_p L_p/N+|A|N^{v-1})\log(2N)\ll\Delta.
$$
Se puede cambiar $\theta$ entre filas. Para (9) aplico esto con fase $p\alpha$ en cada fila y $q\ne p$ de $A$. Queda $(s_A-1/p)I_p e(\alpha x)$ sumado en $p$. Otra aplicación de (4) en $I$ sustituye $I_p$ por $1/p$, con pesos acotados porque ya hay valor absoluto por primo. La diagonal se trata igual con peso uno. Resultan la fórmula para pares ordenados y $\mathbb E D_A^2\le s_A+s_A^2+O(\Delta)$. También
$$
\mathbb E D_A D_B e(\alpha x)=s_A s_B\mathbb E e(\alpha x)+O(\Delta).
$$
Aquí basta sustituir la lista $A\setminus\{p\}$ de la primera aplicación por $B$. Esto recupera directamente el uso de [B-146, §§5–6](../../packets/medidafilas/informe.md) para caracteres. No interviene su descenso para nilsecuencias.

## 2. Reconstrucción del levantamiento simultáneo

Fijé una frecuencia $\beta_p$ cualquiera por fila. Los $pq$ valores de $\alpha_p-\alpha_q$ con $p\alpha_p=\beta_p$, $q\alpha_q=\beta_q$ son una traslación de la malla de paso $1/(pq)$. En efecto $qi-pj\bmod pq$, $0\le i<p$, $0\le j<q$, recorre cada clase una vez. Por ello la distancia mínima a cero es $\|q\beta_p-p\beta_q\|/(pq)$. El radio de compatibilidad es $R_0/N$. La condición $2R_0pq<N$ es estricta para $N$ grande porque $\sigma<1-2v$. En la igualdad pueden entrar dos parejas si la malla está desplazada medio paso.

**Selección de filas.** Supóngase que la masa de aristas dirigidas es $\ge N^{-\sigma}$ con peso $1/(pq)$. El grado ponderado de $p$ es $\sum_{q:p\to q}1/q\le s_A$. Al descartar bloques de grado medio ponderado $<N^{-\sigma}/(2s_A)$ quedan al menos $N^{-\sigma}/2$ de masa. En algún bloque diádico $(P,2P]$ queda masa de filas $\ell\gg N^{-\sigma}/\log(2N)$. Con $k$ muestras independientes de pesos $1/(p\ell)$, si $\rho_q$ es la probabilidad de alcanzar a $q$ en una muestra, la esperanza de masa común es
$$
\sum_q\rho_q^k/q\ \ge\ s_A^{1-k}\left(\sum_q\rho_q/q\right)^k
\ \ge\ s_A^{1-k}\left(N^{-\sigma}/(2s_A)\right)^k
\ \gg_{u,v} N^{-k\sigma}.
$$
La estimación sigue siendo válida para $s_A$ pequeño.

Con $U=\lfloor N^a\rfloor$, $H_0=\lceil N^{2a}\rceil$, $M=U^{k-1}\gg_k N^{v+a}$, considero las sumas $\sum_{i<k}z_i p_i\bmod p_k$, $0\le z_i<U$. En todas las tuplas hay $O_k(P^kM+P^{k-1}M^2)$ colisiones ordenadas. Fuera de la diagonal de vectores $z$, una coordenada tiene diferencia invertible módulo $p_k$ porque $U<p_k$. Dados los otros primos fija la restante salvo $O(1)$ elecciones. Si el conjunto $S$ de sumas tiene $|S|<P N^{-a}$, Cauchy exige más de $M^2N^a/P$ colisiones en la tupla. Las tuplas malas y las repetidas suman $O_k(P^k N^{-a})$. Su probabilidad es
$$
O_k(N^{-a}\ell^{-k})\ll_{u,v}N^{-a+k\sigma}\log^k(2N)=o(N^{-k\sigma}),
$$
pues $a-2k\sigma=3m/64>0$. Como la masa común es $\le s_A$, alguna tupla buena conserva la cota inferior de orden $N^{-k\sigma}$.

En $\mathbb Z/p_k$ el conjunto $S-S$ genera el grupo porque $|S|>1$. Las traslaciones de $S$ por los vértices pares de un camino mínimo con esos pasos son disjuntas, pues de lo contrario se acortaría. La longitud es $O(p_k/|S|)=O(N^a)$. Sumar los pasos y corregir el último coeficiente en enteros produce, para cada $0\le y<p_k$, una igualdad $h_y\cdot\mathbf p=y$ con $\|h_y\|_\infty\ll_k H_0$. En la corrección se usa $p_i/p_k\le 2$.

**Un denominador y una escala.** Conviene reunir los recuentos de §§3.2 y 7.2. En un intervalo de longitud $\le2Q$ con $\gg Q N^{-b}$ aciertos de $\|r\xi+\theta_0\|\le E$ en enteros, supónganse $QN^{-2b}\to\infty$, $E N^b=o(1)$. Dos aciertos consecutivos dan $1\le d\ll N^b$, $d\xi=j+\omega$, $j$ entero, $|\omega|\le2E$. Si $\omega\ne0$, recorrer una clase módulo $d$ da paso $\omega$ en la recta. Hay $O(1+Q|\omega|/d)$ intervalos visitados de radio $E$ alrededor de enteros, con $O(1+E/|\omega|)$ visitas cada uno. Al sumar, los términos $d+Q|\omega|+QE$ son $o(QN^{-b})$. Debe ser $|\omega|\ll d E N^b/Q\ll E N^{2b}/Q$, válido también para $\omega=0$.

En §3.2 son primos de $(Q,2Q]$, $Q\gg N^u$, $\theta_0=0$, $b=2k\sigma$, $E\le N^{-m/2}$. Se cumplen las dos condiciones y además $E N^{2b}=o(1)$. Cada acierto da $\|qj/d\|\le E+2Q|\omega|/d\ll E N^b<1/d$. Como $q>d$ es primo, $d\mid j$. Ya $q|\omega|/d=o(1)$, luego $\|\xi\|=|\omega|/d\le E/q\le E/Q$. Este último paso elimina la pérdida $N^b$.

**Un solo ángulo.** Algún bloque $(Q,2Q]$ reúne $\gg Q N^{-k\sigma}/\log(2N)\ge Q N^{-2k\sigma}$ vecinos comunes para $N$ grande. Para cualquier relación entera $h\cdot\mathbf p=0$ con $\|h\|_\infty\le C_k H_0$, (5) implica simultáneamente en ese bloque
$$
\|q(h\cdot\boldsymbol\beta)\|\le E_0=4k C_k H_0 R_0 P Q/N\ll_k N^{-m+2a+\sigma}\le N^{-m/2}.
$$
El recuento anterior da $\|h\cdot\boldsymbol\beta\|\le\delta_0=E_0/Q$ para **todas** esas relaciones. No hay que escoger un subconjunto nuevo de vecinos para cada $h$.

Sea $b'$ un representante de $\beta_{p_k}$. El defecto aditivo de $f_0(y)=h_y\cdot\boldsymbol\beta-yb'/p_k$ en $\mathbb Z/p_k$ corresponde a
$h_y+h_z-h_{(y+z)\bmod p_k}-\lfloor(y+z)/p_k\rfloor e_k$.
El último término corrige el acarreo. La relación cabe en $C_kH_0$ con $C_k$ fijo suficientemente grande. Los defectos reales centrados $d(y,z)$ tienen módulo $\le\delta_0$. Por asociatividad,
$$
d(y,z)+d(y+z,t)-d(y,z+t)-d(z,t)=0,
$$
pues es entero de módulo $\le4\delta_0<1$. Promediar en $t$ da $d(y,z)=g(y)+g(z)-g(y+z)$ con $|g|\le\delta_0$. El homomorfismo $f_0-g$ está determinado por el valor $j/p_k$ en $1$. Para $\theta=(b'+j)/p_k$ resulta $\|h_y\cdot\boldsymbol\beta-y\theta\|\le\delta_0$ y $p_k\theta=\beta_{p_k}$ en el círculo.

Para $1\le t\le H_0$, escribir $tp_i=l p_k+y$ da otra relación corta $te_i-le_k-h_y$ porque $l\le2H_0$. De ahí $\|t(\beta_{p_i}-p_i\theta)\|\le2\delta_0$. Si $\|t\xi\|\le b_0<1/3$ para $1\le t\le J$, sus representantes centrados son $t$ veces el primero, pues en la recurrencia el error entero tiene módulo $\le3b_0<1$. Por tanto $\|\beta_{p_i}-p_i\theta\|\le2\delta_0/H_0\ll_k R_0P/N$.

Para **cada** vecino común $q$, ya fuera o dentro del bloque seleccionado, $\xi_q=\beta_q-q\theta$ cumple $\|p_i\xi_q\|\ll_k R_0Pq/N$. Los $h_y$ dan $\|y\xi_q\|\ll_k H_0R_0Pq/N=o(1)$ hasta $p_k-1$. Por la misma recurrencia $\|\xi_q\|\ll_k H_0R_0q/N$. Ahora $p_k\|\xi_q\|=o(1)$, así que la cota para $p_k\xi_q$ quita el factor $H_0$. Se obtienen ramas de ambas filas a distancia $O_k(R_0/N)$ de $\theta$. Aunque la constante pueda exceder uno, su diferencia dista de la usada por la arista a lo sumo $O_k(R_0/N)=o(1/(p_i q))$. La inyectividad de la malla obliga a que sean las dos ramas usadas.

## 3. Aristas y filas excepcionales

Escribo $\mathcal L_p=\{\alpha:p\alpha=\beta_p\}$, $r=N^{-1+2\sigma}$ y $r'=N^{-1+4\sigma}$. Un punto es popular si las listas $\mathcal L_q$ que se le acercan a distancia $\le r$ tienen masa $\sum 1/q\ge N^{-2k\sigma}$. Si las aristas con rama derecha impopular pesaran $\ge N^{-\sigma}$, la sección anterior produciría ramas derechas todas a distancia mutua $O(R_0/N)<r$ con masa $\gg N^{-k\sigma}$. Esto las haría populares. Invertir las aristas da el mismo control del extremo izquierdo.

Dos puntos separados más de $4r$ solo comparten un primo a lo sumo en sus listas de aproximantes. Compartir $q$ aproxima la diferencia de puntos a una fracción no nula módulo uno de denominador $q$ con error $\le 2r$. Compartir dos primos distintos exigiría $N^{-2v}\le4r$. Por inclusión y exclusión hasta pares, $J$ centros populares así separados consumen masa al menos $JN^{-2k\sigma}-\binom J2 N^{-u}$. Con $J=\lceil C N^{2k\sigma}\rceil$, $C$ grande, esto excede $s_A$ porque $4k\sigma=m/32<u$. Un conjunto maximal da la cubierta de radio $4r$.

Para $\mathbb E|f|^2\le1$ sea $M_f(\alpha)=\mathbb E D_A f e(-\alpha x)$. Si $J$ puntos con $|M_f|\ge N^{-\sigma}$ se separan más de $r'$, la matriz de Gram de $D_Ae(\alpha x)$ tiene diagonal $O(1)$ y entradas restantes $O((Nr')^{-1}+\Delta)=O(N^{-4\sigma})$ por (9). Para una combinación con suma de cuadrados de coeficientes uno, la suma de módulos es $\le\sqrt J$. Proyectar contra $f$ y maximizar da
$$
JN^{-2\sigma}\le\sum_j|M_f(\alpha_j)|^2\ll 1+JN^{-4\sigma}.
$$
Se absorbe el último término. Bastan $O(N^{2\sigma})$ centros adicionales de radio $r'$.

En ambas cubiertas reunidas hay $O(N^{2k\sigma})$ centros. Dos ramas distintas de la misma fila a distancia $\le5r'$ de la lista deben usar dos centros distintos, pues $10r'<1/p$. Cada par de centros puede producir este conflicto para un solo primo por la separación $20r'<N^{-2v}$. La masa de filas descartadas es $O(N^{4k\sigma-u})$. Las aristas incidentes en ellas pesan a lo sumo $2s_A$ veces esa masa. Eligiendo la rama única cerca de la lista cuando existe y una arbitraria en las demás filas se satisfacen conjuntamente las propiedades 1 y 2 de §4. La primera pierde $O(N^{-\sigma})$ en peso de aristas y la segunda $O(N^{4k\sigma-u})$ en peso de filas.

**Regresión.** Hace falta admitir excepciones. En $N=2431$, $u=3/10$, $v=2/5$ se tiene $1<R_0<2$. Con $\beta_{11}=\beta_{13}=0$, $\beta_{17}=8/11$, las ramas para $11,13$ coinciden en cero y las de $11,17$ en $5/11$. La arista $13,17$ es incompatible porque $5/11>R_0/11$. En las dos aristas orientadas desde $11$, la mínima masa que debe descartarse es $1/(11\cdot17)$. El mismo resultado vale con radio $1/N$ en el control finito. Este ejemplo impide suprimir la excepción y respeta su escala.

## 4. Cancelación en los puntos múltiples y transferencia

Para $\mathcal C\supset\{D_A\ge2\}$ y $f$ nula fuera de $\mathcal C$, fijo las frecuencias y las ramas de §3 de este dictamen. Pongo $a_p=1/(p s_A)$, $h_p=c_pe(-\alpha_p x)$ con $|c_p|\le1$, $h_*=\sum a_p h_p$, $g_p=h_p-h_*$, $Z=\sum I_p g_p$. La diagonal de $\mathbb E1_{\mathcal C}|Z|^2$ cuesta a lo sumo $4\mathbb E1_{\mathcal C}D_A$. En los términos con $p\ne q$ puedo retirar $1_{\mathcal C}$ porque $I_pI_q$ ya está soportado allí. Punto a punto
$$
\sum_{p\ne q}\frac{g_p\overline{g_q}}{pq}
=-\sum_p\frac{|g_p|^2}{p^2}\le0
$$
por $\sum g_p/p=0$. Para sustituir $I_pI_q$ por $1/(pq)$ en la suma cruzada comprobé por separado los cuatro términos.

* Para $h_p\overline{h_q}$, al restar la media de la clase módulo $d=pq$ quedan traslaciones de $\xi=\alpha_q-\alpha_p$ por $j/d$, $1\le j<d$. Si ninguna entra en el radio $R_0/N$, la más cercana cuesta $O(1/(dR_0))$ y las demás $O(\log(2d)/N)$ por separación $1/d$. Una infracción exige una arista compatible representada por otra pareja de ramas. Basta la cota trivial $2/d+1/N\le3/d$ en la excepción. El coste total es $O(R_0^{-1}+N^{2v-1}\log(2N)+N^{-\sigma})$.
* Para $h_p\overline{h_*}$, después de abrir la suma en $j$ con pesos $a_j$, fijo $p,j$. La fase $p(\alpha_j-\alpha_p)$ es común al sumar en $q\ne p$, incluso si $q=j$ está incluido. Por (4) sustituir $I_q$ por $1/q$ cuesta $O(\Delta)$ en conjunto, pues $\sum a_j=1$. Al sustituir luego $I_p$ por $1/p$, el peso es $(s_A-1/p)a_j$. Si $j=p$ la fase es cero y las traslaciones no nulas distan al menos $1/p$. Si $j\ne p$, una traslación no nula módulo $p$ también es no nula en la malla de $pj$. La excepción cuesta $O(N^{-\sigma})$ porque $(s_A-1/p)a_j/p\le1/(pj)$. El resto cuesta $O(R_0^{-1}+N^{v-1}\log(2N))$. Conjugar e invertir $p,q$ cubre $h_*\overline{h_q}$.
* Para $|h_*|^2$ la suma de módulos de coeficientes es $\le1$. La identidad de pares ordenados de (9) da error $O(\Delta)$.

Así $\mathbb E1_{\mathcal C}|Z|^2\le4\mathbb E1_{\mathcal C}D_A+O(N^{-\sigma})$. Cauchy con $f$ y las fases $c_p$ que alinean cada sumando de $\mathbb E fZ$ acota
$$
\sum_p\left|\mathbb E I_p f e(-\alpha_p x)-a_p M_f(\alpha_p)\right|
\ll\sqrt{\mathbb E1_{\mathcal C}D_A}+N^{-\eta}.
$$
En la fila el factor $e(-\alpha_p b_p)$ desaparece al tomar módulo. La diferencia entre los módulos se acota por el módulo de la diferencia. Reemplazar $|M_f(\alpha_p)|$ por el máximo en $\mathcal L_p$ cuesta a lo sumo $N^{-\sigma}$ al sumar con $a_p$ fuera de la excepción. Dentro, si $s_A\ge N^{-\sigma}$, cuesta $O(N^{(4k+1)\sigma-u})=O(N^{-\eta})$ por $\sup |M_f|\ll1$. Si $s_A<N^{-\sigma}$, las dos sumas a comparar se acotan cada una por $\mathbb E D_A|f|\le(\mathbb E D_A^2)^{1/2}\ll N^{-\eta}$, sin necesidad de descartar filas. Esto justifica (10).

Las $\beta_p$ pueden maximizar el error por separado, después de elegir $f$, porque la estimación anterior vale para toda la lista simultáneamente. Cada máximo existe por continuidad de las ramas locales y compacidad. En $\mathcal C=\{D\ge2\}$ uso $f=1_{D_A>0}D_B F$ dividido por una constante de $u,v$ que garantice norma dos a lo sumo uno. Basta (9) para $B$. Puesto que $\mathbb E1_{\mathcal C}D_A\le2w$, obtengo (1) para toda marca común $|F|\le1$. La frecuencia global $\alpha$ restringida a las filas da $\beta_p=p\alpha$, por lo que $\max_\alpha |M(\alpha)|\le\sum_p\max_\beta|M_p(\beta)|$. Para la desigualdad contraria con error se usa (1) y $\sum a_p=1$.

**Presupuesto de la parte marcada.** Escribo $C_p=\sum_{x\in I_p}\Psi_p(t_p)$ usando $x\in I_p$ para los aciertos, $C=\sum C_p$ y $R_J=N\mathbb E1_J D_B\sum_p I_p(1-\Psi_p)$. Para $H=\{D>T\}$, $T\ge2$, $E\subset H$, $0<\lambda\le1$, la marca $F=1_E-\lambda1_H$ tiene módulo $\le1$. Si cada $1-\Psi_p$ tiene expansión finita con suma de módulos de coeficientes $\le L$, abrirla y usar (1) da
$$
|R_E-\lambda R_H|/N\le L\left(\sup_\alpha|M(\alpha)|+O(\sqrt w+N^{-\eta})\right).
$$
Este es (2) con $\zeta=\sup|M|$. Se controla $\lambda R_H$ sin dividir por una $\lambda$ potencialmente pequeña.

Para $j=D_A$, $l=D_B$, $2\le d=j+l\le T$ se cumple $4jl\le d^2$ y
$T^2(d-1)-d^2(T-1)=(T-d)((T-2)(d-1)+d-2)\ge0$.
También $jl=0$ para $d\le1$. Por tanto la parte baja no captada cuesta a lo sumo $K(T)W$ con $K(T)=T^2/(4(T-1))$. Si $0\le\Psi_p\le1$, la masa captada en todos los grados es $s_B C+O((1+L)N\Delta)$ por (4). De ahí el presupuesto de [RowMass](../../../RowMass.lean), con redondeo $|A||B|$ absorbido,
$$
Ns_A s_B\le K(T)W+s_B C+R_H+O((1+L)N\Delta).
$$
Multipliqué por $\lambda$ y usé la cota superior para $\lambda R_H$ de (2), obteniendo (3) con los signos indicados. El ejemplo de §1 tiene margen $(1/2-3/8-1/16)s_As_B-o(1)=s_As_B/16-o(1)$ si $T,L$ permanecen acotados y las bandas son completas de ancho fijo. Hay que demostrar las hipótesis del ejemplo.

## 5. Qué separa el modelo de estrés

Reconstruí la comparación de §6 con [campoTernas, §§1–2](../../../concentracion/ronda8/campoTernas.md). En $N=q^{19}$ con $q$ primo impar grande y $P=q^7$, la fila tiene $q^{12}$ puntos. En dos parámetros distintos $t,r$ se despejan
$$
V=(u_r-u_t)/(r-t)-(r+t)W',\qquad
U=u_t-t(u_r-u_t)/(r-t)+trW'.
$$
Como $tr\ne0$, queda fija la sexta coordenada de $W'$ por $U_6=0$. El sistema de $Y,Z$ tiene determinante $r-t$. Quedan $q^5$ puntos. Tres parámetros distintos fijan el polinomio cuadrático y permiten a lo sumo un punto. La alternancia mata $(W')^t JW'$ y reduce los aciertos a ceros de una función afín del parámetro. Sus dos coeficientes son uniformes independientes al variar $Y,Z$. Así el núcleo tiene $q^{17}$ puntos de grado $q-1$, los huecos son $2(q-1)q^{17}$ y la fila tiene $q^{11}$ sitios del núcleo por la condición sobre $Z$.

Reparar las parejas de igual parámetro ocupa $(q-1)\binom{q^6}{2}q^5<N/(2q)$ huecos exclusivos. Se retiran por fila $(q^6-1)q^5<q^{11}$ sitios simples entre $q^{12}-q^{11}$ posibles. La reparación conserva la unicidad de ternas. Al retener todas las etiquetas de dos grupos disjuntos de $k_A,k_B$ parámetros, con $k_i=\lfloor c_i q\rfloor$, $c_i>0$ y $c_A+c_B<1$, todo cruce mixto sigue en el núcleo. Allí los grados son $k_A,k_B$ y fuera el grado total es $\le2$. Entonces $H$ para $T=2$ es el núcleo, $s_i=k_i/q$, $\mu(I)=s_A s_B$, $w=O(1/q)$.

En cada fila y con $l_i$ unidad módulo $P$, los índices con cada signo de $\cos(2\pi l_i t/P)$ son al menos $q^5(P-1)/2\ge q^{11}$. Por tanto se admite **cualquier** realización de los signos comunes de los puntos del núcleo. Comprobé la simultaneidad de la construcción aleatoria en este orden.

1. Una biyección global uniforme lleva cada pareja a una muestra sin reemplazo de $q^5$ posiciones. Condicionada la biyección, el coeficiente global marcado es $s_A s_B$ veces la media de $q^{17}$ signos independientes con fases fijas.
2. En cada pareja del núcleo las dos proporciones de signos son $1/2+O(1/q)$ salvo probabilidad exponencialmente pequeña. Condicionados los signos, la inyección uniforme en la fila convierte cada grupo de la pareja en una muestra sin reemplazo de los índices de ese signo. La mezcla de las dos medias reproduce la de la fila con error $O(1/q)$ porque allí las dos proporciones son $1/2+O(1/P)$. Para una pareja reparada se condiciona además en los índices ya ocupados. Quedan libres todos salvo una fracción $1/q$ de la fila.
3. En una muestra de $b$ valores de módulo $\le1$, las esperanzas condicionadas de la suma real cambian a lo sumo en dos por intercambio de las siguientes dos opciones. Para cada incremento centrado $X$, la convexidad en $[-2,2]$ da $\mathbb E(\exp(zX)\mid\text{pasado})\le\cosh(2z)\le\exp(2z^2)$. Iterar y aplicar Markov a ambas colas y ambas coordenadas con $z=1/(8q)$ acota por $4\exp(-b/(32q^2))$ la probabilidad de desviación de la media superior a $1/q$. La misma cota sirve para signos independientes con fases. Tras asegurar las proporciones, los tamaños relevantes son $\gg q^5$. Hay $O(q^{14})$ parejas y una malla de $q^2 N$ frecuencias basta por la cota de derivada $2\pi N$ de cada carácter. La suma de probabilidades es $o(1)$ incluso con ambas orientaciones.

Esto verifica los análogos sin marca para caracteres lineales. El error relativo al tamaño de cada intersección es $O(1/q)$ y su suma tras normalizar por $N$ sigue siendo $O(1/q)$. Para $E=\{F=1\}$ la marca de (2) es $F/2$. Se tiene $\zeta=O(1/q)$, pero en cada pareja mixta $F\cos=|\cos|\ge\cos^2$, cuya media es $1/2+O(1/q)$ por la frecuencia doble. Con $\Psi_i=(1+\cos)/2$ esto da $(R_E-R_H/2)/N\le-s_A s_B/8+O(1/q)$. Con el arco del coseno positivo se tiene $R_E=0$, mientras $(1-\overline\Psi)\mu(E)=s_A s_B/4+O(1/q)$. Fallan los análogos de (2) y (14). El denominador formal $P$ se repite y las numeraciones locales se eligen libremente. En el problema entero deben proceder de una clase por primo y de la igualdad $x=b_p+p t_p$. El modelo queda fuera de ese dominio. Aquí no se ha probado ni se presupone que verifique la uniformidad nilpotente completa.

## 6. Dispersión y arcos

**Comparación espectral.** Con $s_A\ge c_0>0$ y $\delta=\min(1,\sqrt w+N^{-\eta})$, escribo $\Psi_p=b'_p+\sum_j c_{pj}e(-\beta_{pj}t)$ como en §7.1, con $0\le \Psi_p,b'_p\le1$, $\sum_j|c_{pj}|\le L$, $L\ge1$. La concentración se mide por
$$
\rho=\sup_{\theta\in\mathbb R/\mathbb Z}
\sum_{p,j}\frac{a_p|c_{pj}|}{L}1_{\|\beta_{pj}-p\theta\|\le p/N}.
$$
El caso $\delta=1$ es inmediato por $\mu(I)\ll1$. Para cualquier marca común llevo cada término mediante (1) a un máximo global entre sus ramas, con error agregado $O(L\delta)$. Si $\alpha_{pj}$ alcanza ese máximo, los pesos $u_{pj}=a_p|c_{pj}|/L$ suman a lo sumo uno. Su masa en una bola de radio $1/N$ es $\le\rho$ porque $\|\alpha_{pj}-\theta\|\le1/N$ implica $\|\beta_{pj}-p\theta\|\le p/N$.

Elijo $|z_{pj}|=1$ para alinear los $M(\alpha_{pj})$ y pongo $V=\sum u_{pj}z_{pj}e(-\alpha_{pj}x)$. Cauchy bajo la medida de cruces y la fórmula mixta de §1 de este dictamen dan
$$
\left(\sum u_{pj}|M(\alpha_{pj})|\right)^2
\le\mu(I)\mathbb E D_A D_B |V|^2
\ll \mathbb E|V|^2+\Delta,
$$
pues $|V|^2$ tiene suma de módulos de coeficientes $\le1$. En $[1,N]$, $1/N\le(2/N)(1-|x|/(2N))_+$. Al sumar esta mayorante sobre todos los enteros, cada diferencia $\xi$ de frecuencias recibe el núcleo
$N^{-2}|\sum_{0\le h<2N}e(h\xi)|^2\ll(1+N\|\xi\|)^{-2}$.
Las dos franjas a distancia entre $j/N$ y $(j+1)/N$ alrededor de una frecuencia pesan $O(\rho)$. La suma en $j$ converge, de modo que $\mathbb E|V|^2\ll\rho$.

La parte no constante cuesta $O(L(\delta+\sqrt\rho))$ incluso con valor absoluto dentro de la media, eligiendo como $F$ la fase conjugada de la suma en cada punto. Para $b_*=\sum a_p b'_p$, las constantes $b'_p-b_*$ se centran con pesos $1/p$. En $\{D\ge2\}$ la diagonal cuesta $O(w)$ y el error cruzado por el teorema chino es $O(N^{2v-1})$. Cauchy con $D_B$ da coste $O(\delta)$. Por último, la masa captada dividida por $N$ difiere de $s_B C/N$ en $O(L\Delta)$ por (4), y $\mu(I)\overline\Psi$ difiere del mismo número en $O(N^{2v-1})$ por redondeo, donde $\overline\Psi=C/\sum L_p$. Así se controla $\mu(I)|b_*-\overline\Psi|$ sin dividir por una masa pequeña. Se obtiene la afirmación de §7.1.

**Contraste de la escala.** En §7.2 probé el recuento en un radio algo mayor para contrastarlo también con la compatibilidad. Sea $\tau=m/64=2k\sigma$. Fijo $\theta$ y una constante $C_1>0$. Si una fila del bloque $P<p\le2P$ cumple
$$
\|h_p/p-p\theta\|\le C_1pN^{-1+\sigma},\qquad p\nmid h_p,
$$
hay un entero $j_p\equiv h_p\bmod p$ tal que $|p^2\theta-j_p|\le E=4C_1P^2N^{-1+\sigma}\ll N^{-m+\sigma}$. Aquí $P\gg N^u$ y $P\le N^v$. La condición de no divisibilidad será esencial.

Si hubiera $\ge PN^{-\tau}$ aciertos, habría $\gg P^2N^{-2\tau}$ pares con diferencia positiva. Las diferencias con menos de $cPN^{-2\tau}$ representaciones aportan como máximo $cP^2N^{-2\tau}$, y cada diferencia aporta $O(P)$. Tomando $c$ pequeño quedan $\gg PN^{-2\tau}$ diferencias $h$ con $\gg PN^{-2\tau}$ valores de $p$ que satisfacen $\|(2hp+h^2)\theta\|\le2E$. El recuento lineal desplazado de §2 de este dictamen con $b=2\tau$ da $d_h\ll N^{2\tau}$ positivo con
$\|2d_h h\theta\|\ll E N^{4\tau}/P$.
Fijo un mismo $d$ en $\gg PN^{-4\tau}$ diferencias y aplico la regla con $b=4\tau$ a $h$. El factor dos se incorpora al denominador resultante. Para algún entero $C_2$,
$$
1\le D_0\ll N^{6\tau},\qquad |D_0\theta-C_2|\ll E N^{12\tau}/P^2.
$$
Bastan $PN^{-8\tau}\to\infty$ y $E N^{8\tau}=o(1)$ para las dos aplicaciones. Ahora $|p^2 C_2-D_0 j_p|\ll E N^{12\tau}=o(1)$ por $12\tau+\sigma<m$. Este entero debe ser cero, imposible módulo $p$ porque $D_0<p$ y $p\nmid j_p$. Este cierre evita tener que recuperar después el representante real de $\theta$.

Por tanto la masa **sin normalizar** de filas que contribuyen es $O(N^{-\tau}\log(2N))$. Con el radio original y $s_A\ge c_0$, $\sum_j|c_{pj}|/L\le1$ da (15). El denominador $s_A$ importa en (15). Si $A=\{p\}$ y hay un único término de peso uno con $\beta=1/p$, el centro $1/p^2$ da $\rho=1$.

**Segunda comprobación de la parte no constante.** Para una frecuencia no nula $h_p/p$ por fila, una masa de aristas compatibles $\ge N^{-\sigma}$ produciría por §2 un ángulo de masa $\gg N^{-k\sigma}$ en el radio $C_1R_0/N$. Lo excluye el recuento anterior porque $\tau>k\sigma$. En una intersección $x=x_0+pqy$, el producto de un carácter de fila por el conjugado del otro tiene frecuencia $p\beta_q-q\beta_p$ en $y$. Fuera de las aristas compatibles la suma geométrica dividida por $N$ cuesta a lo sumo $1/(2pqR_0)$. Dentro basta $2/(pq)$. Para $Z'=\sum I_p c_pe(-\beta_p t_p)$ con $|c_p|\le1$ resulta
$$
\mathbb E1_{\{D\ge2\}}|Z'|^2\le2w+O(N^{-\sigma}).
$$
Cauchy con $D_B$ da $O(\sqrt w+N^{-\eta})$ para $\mathbb E D_B|Z'|$. Para varias frecuencias en cada fila, elegir una con probabilidad $|c_{pj}|/L$, con su fase como coeficiente y con coeficiente cero en la probabilidad sobrante, recupera por convexidad la cota multiplicada por $L$. Esta ruta comprueba el caso racional sin recurrir a la matriz de Gram ni a (1).

**Alisado.** Tomo $\Psi_p(t)=1_{l_p t/p\bmod1\in J_p}$ con un arco $J_p$ y un entero $l_p$ no divisible por $p$. Para $\delta\ge1/2$ basta la cota trivial. En otro caso $K=\lceil\delta^{-2}\rceil\ll N^{2\eta}<N^u$ eventualmente. El núcleo de Fejér de orden $K$ es no negativo de integral uno. Al convolucionar con la indicadora del arco, la suma de módulos de coeficientes es $O(\log(2K))$ porque el de orden $j\ne0$ cuesta $\le1/(\pi|j|)$. Al evaluar en $l_p t_p/p$, con $p\nmid l_p$, los términos $0<|j|<K$ dan fracciones no nulas módulo uno de denominador $p$. Como $\sqrt\rho\ll N^{-\eta}$, la prueba alisada tiene el error de (13).

A distancia mayor que $h=K^{-1/2}$ de los extremos del arco, la integral de la cola está acotada por $O(1/(Kh))=O(h)$ usando $1/(4K\|t\|^2)$. Cada ciclo de $p$ índices permuta la malla, así que los bordes ocupan proporción $O(h+1/p+p/L_p)=O(h+N^{-m})$ en cada fila, pagando todo el último ciclo incompleto. La indicadora discreta de cada borde tiene coeficientes de módulo $\le\min(1,1/(2\min(j,p-j)))$ para $0<j<p$ por suma geométrica. Multiplicar por $l_p$ los permuta. Por (4) la masa agregada de cruces en los bordes es $O(h+\Delta\log(2N))$. Esto controla el cambio de la prueba y de su coste relativo. Incluye arcos que cruzan el cero, vacíos, completos, degenerados y cualquier convención de extremos. Se obtiene (13), y restringir la misma suma a $E$ da (14).

Como precisión adicional del revisor, en (13)–(14) absolutas se puede prescindir de $s_A\ge c_0$ manteniendo $A$ no vacía. Si $s_A\le N^{-\sigma}$ basta $\mu(I)\ll N^{-\sigma}$. En otro caso $\rho\ll N^{-\tau+\sigma}\log(2N)$ y $\tau>3\sigma$ todavía da $\sqrt\rho\ll N^{-\eta}$. El error en el coste ordinario se controló fila por fila. Esta observación no extiende (15) con su misma tasa ni permite normalizar por $\mu(E)$ sin pagar ese divisor.

## 7. Cuantificadores y efecto en Erdős 688

En resumen, para cualquier $E\subset I$ los lados izquierdos de (14) y (13) se relacionan por
$$
\left|\frac{R_E}{N}-(1-\overline\Psi)\mu(E)\right|
=\left|\mathbb E1_E D_B\sum_p I_p(\Psi_p-\overline\Psi)\right|
\le\mathbb E D_B\left|\sum_p I_p(\Psi_p-\overline\Psi)\right|
\ll\delta\log(2/\delta).
$$
Se permite decidir las clases, $E$, los multiplicadores y los arcos conjuntamente. La familia de arcos se mantiene fija al recorrer los puntos. La medida relevante cuenta $D_A D_B$ veces cada punto. Si $\mu(I)$ está separada de cero, (13) dividida por $\mu(I)$ controla la desviación media absoluta de la fracción de etiquetas de $A$ que pasan la prueba, bajo esa probabilidad.

**Consecuencia útil para probar una tercera franja.** Sea $\epsilon_N$ una cota uniforme en (14), por ejemplo $C_{u,v,c_0}\delta\log(2/\delta)$. Pongo $L_*=\sum_{p\in A}L_p$, $c_p(\Psi)=C_p/L_p$,
$$
m_p(E,\Psi)=\mathbb E I_p D_B1_E\Psi_p,\qquad m_p(E)=\mathbb E I_p D_B1_E.
$$
Para cada $E$ común se deduce
$$
\boxed{\quad\sum_{p\in A}\max_{l_p,J_p}
  |m_p(E,\Psi)-m_p(E)c_p(\Psi)|\le 2\epsilon_N.\quad}
$$
En cada fila hay finitas máscaras en la malla. Elijo las que maximizan y paso al arco complementario cuando la diferencia es negativa. Así todas las diferencias son no negativas. La suma de $m_p(E,\Psi)-\mu(E)C_p/L_*$ tiene módulo $\le\epsilon_N$ por (14). La suma de $c_p(\Psi)(m_p(E)-\mu(E)L_p/L_*)$ también, aplicando (14) con arco completo en las filas con $c_p(\Psi)\ge t$ y vacío en las demás, e integrando $0\le t\le1$. Se pueden usar arcos que recojan toda la malla o ninguno de sus puntos. Restar da lo anunciado, sin dividir por $m_p(E)$.

El orden es importante. Si se eligiera un arco en cada punto y fila, una fracción aislada de la malla bastaría para captar cada acierto deseado, con coste ordinario relativo por fila $O(1/p+p^2/N)$. Esta elección queda fuera de (13). Tampoco hay una conclusión relativa uniforme sobre partes de masa tendente a cero ni sobre un conjunto $E_p$ diferente en cada fila.

Para una cobertura con corte $c_N\to1/e$ se tiene
$$
1+W_{\rm total}/N\le\sum_{N^{c_N}<p\le N}\frac1p+\pi(N)/N
=\log(1/c_N)+o(1)=1+o(1).
$$
Las dos franjas completas fijas por encima de $1/e$ están disponibles al final y $W\le W_{\rm total}$ por monotonía puntual del exceso. Una ventaja fija en (14) sobre una parte de masa $\ge c>0$, o una cota inferior fija para la suma en el recuadro, obligaría a $w\gg1$ porque $\delta\log(2/\delta)\to0$ cuando $\delta\to0$. Si se consiguiera uniformemente en todas las candidatas, se excluiría toda sucesión de tales coberturas. Esto mejoraría estrictamente el límite superior, pues si el límite superior fuese $1/e$ se podrían tomar exponentes que admitan cobertura a distancia tendente a cero del supremo en una subsucesión. El supremo no tiene que alcanzarse.

Una ganancia lineal sin constante explícita no acredita el corte $0{,}36$. En el argumento por capacidad bastaría superar $\log(25/9)-1$ con margen fijo en $W_{\rm total}/N$. Además (1) y (13) se probaron con $v<1/2$ para las dos familias. La franja que sube hasta $0{,}57$ en la propuesta de 29 cruces de grado bajo por mil posiciones queda fuera de estas hipótesis. No se ha estimado la masa de esos cruces.

**Primer ensayo pendiente.** Tomar una tercera franja disjunta fija bajo la raíz y $E_z=\{D>T,\ D_{\rm tercera}\ge z\}$, eligiendo $z$ por el peso $D_AD_B$. Si hace falta partir empates se usa el mismo subconjunto de posiciones en todas las filas. El recuadro permite maximizar la discrepancia en cada fila y sumar las discrepancias con sus masas reales. Falta deducir una suma separada de cero de la reutilización de cada clase de la tercera franja en muchas filas. La mera concentración de grado en $o(N)$ posiciones no aporta esa desigualdad.

## 8. Fuentes y controles del relevo

La lectura del [informe de B-152](../../packets/estructura_filas/informe.md) y su [control](../../packets/estructura_filas/verificar.py) fue completa. Base científica de la reserva `660675a7a81509813710835e91a873b49b395630`. La diferencia con la copia de revisión inicial se limita a las reservas del catálogo. Al inicio `HEAD` y `main` coincidían y no había remotos. Se contrastaron las tres huellas de la entrega del autor.

~~~text
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
3e81589ae685badca4e0e2bb90b257feb3e5159c94a6ec2dd353327e318a5109  research/packets/estructura_filas/verificar.py
663743c32a28a9f53fa83d9e9aba18fb6c3bd1549bef603e9a5617d0fa5d8717  research/packets/estructura_filas/gate0_receipt.json
~~~

Verifiqué también las diez huellas de las líneas 412–421 del informe mediante `sed -n '412,421p' research/packets/estructura_filas/informe.md | sha256sum --check`. Leí [B-146](../../packets/medidafilas/informe.md), [su alcance](../../packets/medidafilas/alcance.md), [RowMass](../../../RowMass.lean), la estimación de [triples](../../../concentracion/ronda5/triples.md), el centrado de [B-101](../../packets/operadores/informe.md) y [campoTernas](../../../concentracion/ronda8/campoTernas.md). Contrasté las comparaciones de §6.3 con [ventanas](../../packets/global/ventanas.md), [centros](../../packets/contraV/centros/ventanas.md) y [B-70](../../packets/armonicosp/informe.md). Para el presupuesto consulté también el [dictamen sobre B-150](../masafila/informe.md), huella `62c5c5379b3320b5d901fbe69b21272aac7f2b10d27b5d65d298e3f2dec8cdb4`. Los antecedentes comparativos se usaron para delimitar el resultado. No doy por revisadas sus demás conclusiones ni las entradas externas sobre nilsecuencias, innecesarias aquí.

El [control independiente](control.py) usa enteros y fracciones, sin importar código del autor. Huella SHA-256 `677a15da55d684eea2c2b3239bf7cfc0161b4c581863438ffad65d150154c9b2`. En el barrido se recorren los extremos y los intervalos intermedios de las bolas de centros $h/p^2$ con $p\nmid h$, para $p=5,7,11,13,17,19$ y radios $1/1009,2/8191,1/65537,1/10^6$. Las energías usan caracteres de orden divisor de cuatro y comparan la expansión con la diagonal retirada frente al cuadrado directo.

En $N=211$, $A=\{5,7\}$, $B=\{11,13\}$ y representantes respectivos $2,6,9,12$ hay 11 posiciones de cruce y 13 cruces con multiplicidad. El máximo absoluto de (14) al elegir $E$ y todos los arcos es $312/15192$ en ambos órdenes de selección. El máximo de (13) es $477/15192$. Mover el máximo de arcos dentro de la suma por puntos lo eleva a $836/15192$. Se comprobó también el recuadro de §7 en las 2048 partes del soporte con el error máximo de (14) de cada parte.

Con Python 3.12.14 desde la raíz de la copia obtuve los siguientes resultados. Cada ejecución ordinaria terminó con código 0 y cada alteración con código 10.

~~~text
python3 -B -I research/reviews/estructura_filas/control.py
CONTROL_OK mallas=3240 empates=160 barrido=15080 denominadores=259024 picos=[6, 4, 2, 1] energías=256 arcos=3200 partes=2048 máximos=(312,477,836)/15192
python3 -B -I -O research/reviews/estructura_filas/control.py --self-test
VIOLATION: excepción mínima 1/187 para las aristas 11–13 y 11–17
python3 -B -I research/packets/estructura_filas/verificar.py
CONTROL_OK sistemas=108 aristas=1296 perfiles=3465 presupuestos=10395 max_residuo_firmado=5 arcos=8880 aciertos=13058 diferencias=13896
python3 -B -I -O research/packets/estructura_filas/verificar.py --self-test
VIOLATION: levantamiento de paridad 3 70 2450/71
python3 -B -I research/packets/medidafilas/verificar.py
CONTROL_OK traslaciones=621 margen_min=0 margen_max=0.60191543 perfiles=1155 max_diferencia=3
python3 -B -I -O research/packets/medidafilas/verificar.py --self-test
VIOLATION: traslacion d=5 q=1 a=1 L=100 j=2 B=1 lhs=25350851/126755505 rhs=1050/470403763
~~~

En el cotejo final de la rama asignada seguía la revisión `6cb51f57cb2bacf08232d0f2966d36659b35b5f0`, versiones `5/3/9`. Contrasté `main` en `72b6cb36684259c1ed62a87d45c84689adde0d98`, versiones `6/3/12`. Cambiaron la decisión sobre B-150, otras tareas y controles de integración. La ficha y las fuentes de B-152, los antecedentes empleados y `tools/check_public.py` permanecen iguales. Solo se añadieron este informe y el control independiente en la copia. Pasó `git diff --check` y comprobé además los dos archivos nuevos frente a `/dev/null` sin avisos de espacios. Con `python3 -B tools/check_public.py` obtuve «1530 archivos, 306 módulos, 144 lemas y objetivos, 15 investigaciones y 5 reservas. Control local OK.».

Los controles finitos contrastan identidades y cuantificadores. El ahorro asintótico y la comparación probabilística se revisaron mediante prueba escrita. No ejecuté Lean, no integré cambios ni modifico el estado del proyecto.
