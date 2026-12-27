# B-291 · Las dos fases en el cuarto momento de las visitas

Autor `pendiente_alta`, producción del lote 162 del 27 de diciembre de 2026. Base `6cef25b6fc81d55dada33f5318b2503c04dd4ba4`, copia de trabajo `1835c7200189522823a06de0828686c3b826e30f`, versiones 104/13/211. Clave `dd60307ca3897582fc99fd975f4bf3edd2af34e39feb1fe53f24f4eee3e7e2ae`. Prueba escrita y contrastes finitos del autor. Pendientes el dictamen independiente y la decisión de integración.

## 1. Pregunta, alcance y resultado

Fijo $I=[1,n]\cap\mathbb Z$ y las franjas completas de primos

\[
 P=(n^u,n^v],\quad Q=(n^a,n^b],\qquad
 (u,v,a,b)=(368,369,633,634)/1000.
\]

Así $1/e<u$, $pq>n$ y $p<q$. Elijo una clase $a_p$ por $p\in P$ y, cuando haga falta, una $b_q$ por $q\in Q$. Sobre los enteros, $X_p$ indica $x\equiv a_p\bmod p$. Para cualquier grupo $C$ de las clases, $D_C$ es la suma de indicadores, $U_C=1_{D_C>0}$ y

\[
 w_C=\frac1n\sum_{x\in I}(D_C(x)-U_C(x)),\qquad
 s=\sum_{p\in P}\frac1p,\qquad \rho=\frac1n\sum_{x\in I}U_P(x).
\]

Para $q\in Q$, $K=n/q\ge n^{0.366}$ y $z\in\mathbb F_q$, uso

\[
 T_q f(z)=K^{-1}\sum_{x\in\mathbb Z,\ x\equiv z\bmod q}f(x),
 \qquad L_q(z)=T_q(1_I U_P)(z).
\]

Si $0\le z<q$, la visita de $p$ ocurre cuando el índice $j\equiv (a_p-z)\bar q\bmod p$ cumple $1\le z+qj\le n$. Hay a lo sumo uno. Si $z=0$, el índice cero queda fuera. Dos primos pueden visitar el mismo sitio. La pregunta es si una masa recíproca fija de $q$ obliga a $L_q(b_q)$ a superar una constante positiva cuando $w_P,w_Q=o(1)$.

El ensayo de la ficha consiste en usar las frecuencias $h$ de tamaño $pq/n$ de esa condición y sumar en $z$ la cuarta potencia. He contrastado la hipótesis de que bastaría contar divisores tras quitar diagonales, y la de que bastaría quitar unos centros del momento de $D_P$. Los §§6 y 8 dan las falsaciones. El paso que conservo es una condición necesaria con signos para toda sucesión excepcional. Sirve sin catálogo de centros y se refiere al mínimo real de las visitas.

**Teorema.** En el §2 defino una suma explícita $\mathcal T_q$ sobre cuaternas de primos distintos y de inversos con sus amplitudes. Depende de la elección inferior y de ciertos descartes permitidos. Para toda elección inferior, salvo $q$ de masa recíproca $O(n^{-0.002})$, se cumple **simultáneamente en todos los residuos y todos los descartes**

\[
 \operatorname{Re}\mathcal T_q\ \ge\
 \max_{z\in\mathbb F_q}|L_q(z)-\rho|^4-o(1).
 \tag{1}
\]

Aquí $|h|<q/2$ y las amplitudes proceden de repartir los sitios de $U_P$ una sola vez. Si $w_P=o(1)$, una segunda construcción explícita da, con $|h|\le o(q)$,

\[
 \operatorname{Re}\mathcal T_q\ \ge\
 \left(s-\min_{z\in\mathbb F_q} L_q(z)\right)_+^4-o(1).
 \tag{2}
\]

Los términos de error son uniformes, en (2) en función de $n$ y $w_P$. Ninguna de las dos cotas necesita una elección en $Q$. Entre los términos que pueden quitarse a la vez están todas las cuaternas con una pareja de etiquetas prohibida por un grafo de grado pequeño, muchas frecuencias simples y sumas de dos frecuencias y las cuaternas sobre una familia de hiperplanos afines. En particular, se pueden exigir las cuatro frecuencias libres de relaciones enteras homogéneas independientes de su suma con coeficientes hasta $n^{0.029}$. En el §7 doy una alternativa en el rango corto $|h|\le 8pq/n$ con un término de frecuencia alta especificado.

**Efecto sobre el problema.** Se tiene $s\to\sigma=\log(v/u)>0$, $\sum_Q 1/q\to t=\log(b/a)>0$ y $\rho=s-w_P+O(n^{v-1})$. Para recordar las estimaciones de primos, el producto de los primos en $(m,2m]$ divide $\binom{2m}{m}\le4^m$. Sumando en potencias de dos se obtiene $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ se deduce $\pi(x)=O(x/\log x)$. En $\log(\lfloor x\rfloor!)=\sum_{p^j\le x}\lfloor x/p^j\rfloor\log p$ las potencias con $j\ge2$ cuestan $O(x)$ por convergencia de $\sum_{d\ge2}\log d/(d(d-1))$, y quitar las partes enteras en $j=1$ cuesta $O(x)$. La comparación con la integral de $\log$ da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Sumación parcial con $1/\log x$ entre $n^\alpha$ y $n^\beta$ da $\log(\beta/\alpha)+O_\alpha(1/\log n)$, para $0<\alpha<\beta\le1$ fijos.

Una sucesión con $w_{P\cup Q}=o(1)$ tendría $w_P=o(1)$ y

\[
 \sum_{q\in Q}\frac{L_q(b_q)}q
 =\frac1n\sum_{x\in I} U_P(x)D_Q(x)\le w_{P\cup Q}.
 \tag{3}
\]

La desigualdad vale sitio por sitio. Por tanto **en ambas versiones** y para toda elección de descartes, $\operatorname{Re}\mathcal T_q\ge\sigma^4-o(1)$ salvo masa recíproca $o(1)$. Para obtener una mejora estricta bastaría que, en toda sucesión inferior con $w_P\to0$, a lo largo de alguna subsucesión una masa recíproca fija de $q$ admitiera descartes con $\operatorname{Re}\mathcal T_q\le\sigma^4-\epsilon$ en cualquiera de las versiones, con $\epsilon>0$ fijo en la subsucesión.

En efecto, se excluiría toda sucesión $w_{P\cup Q}\to0$, luego existiría $\eta>0$ tal que $w_{P\cup Q}\ge\eta$ para toda elección y todo $n$ grande. El corte $c_0=\exp(-1-\eta/2)<1/e$ incluye ambas franjas. La capacidad de $(n^{c_0},n]$ es a lo sumo $(1+\eta/2+o(1))n$ por la estimación anterior y el error $\le\pi(n)$ de los extremos. El exceso es al menos $\eta n$, así que quedarían al menos $(\eta/2-o(1))n$ huecos. Por monotonía, $\limsup\varepsilon_n\le c_0$. **Falta esa cota superior con signos. La cota general permanece en $1/e$.**

## 2. La suma de inversos y lo que se puede borrar

Escribo $e(t)=\exp(2\pi i t)$, $e_m(t)=e(t/m)$ y una barra sobre un entero para su inverso en el módulo indicado. Las normas en $\mathbb F_q$ para funciones de $z$ son con la media y $\widehat f(\ell)=q^{-1}\sum_z f(z)e_q(-\ell z)$. Las normas de los coeficientes son con la suma. En cada construcción uso funciones reales $f_p=f_{p,q}$ con $F=\sum_{p\in P} f_p$. Para $\ell\in\{0,\ldots,q-1\}$ el único representante $h$ de $\ell p\bmod q$ con $|h|<q/2$ determina $k=(\ell p-h)/q$. Los coeficientes no nulos tienen $1\le k<p$, $p\nmid h$ y la forma

\[
 c_p(\ell)=\widehat f_p(\ell)=\frac{1}{p}\,
 A_p\left(\frac{h}{pq}\right)e_p(h a_p\bar q).
 \tag{4}
\]

La regla para anular los demás y la definición de $A_p$ van en los §§3–4. Como $p\bar p+q\bar q\equiv1\bmod pq$, la fase al evaluar en $z$ es exactamente

\[
 e_p(h a_p\bar q)e_q(\ell z)
 = e\left(\frac{h a_p}{pq}\right)
   e_q\left(h(z-a_p)\bar p\right).
 \tag{5}
\]

En particular hay que conservar también el primer factor de la derecha. Un representante distinto de $a_p$ cambia en sentidos opuestos las dos fases de la derecha.

Elijo en cada $q$ los descartes siguientes, con libertad de depender de los coeficientes.

* Una relación simétrica $p\sim r$ en $P$ que incluye todos los lazos y tiene a lo sumo $D$ vecinos por etiqueta, contando el lazo. Se prohíbe $p_i\sim p_j$ en **cualquiera** de las seis parejas.
* Un conjunto simétrico $J=-J$ de frecuencias prohibidas en cada coordenada, con $|J|\le n^{0.36}$. Escribo
  \[
  \Lambda=1+\frac1q\sum_z\left|\sum_{\ell\in J}e_q(\ell z)\right|,
  \qquad D\Lambda\le 10n^{0.045}.
  \]
* Otro conjunto simétrico $\Omega=-\Omega$, $|\Omega|\le n^{0.36}$, prohibido para $\ell_1+\ell_2$. Esto lo prohíbe también para $\ell_3+\ell_4$.
* Una lista de $M$ ecuaciones afines $\sum_{i=1}^4 \gamma_i\ell_i=d$ sobre $\mathbb F_q$ que se prohíben. En cada una, ningún valor de $\gamma_i$ aparece tres veces. Se pide $D^2 M\le 10 n^{0.09}$.

Defino
\[
 \mathcal T_q=q
 \sum_{\substack{p_i\in P,\ \ell_i\in\mathbb F_q\\
                  \ell_1+\ell_2+\ell_3+\ell_4=0\\
                  \text{se respetan todos los descartes}}}
 \prod_{i=1}^4 c_{p_i}(\ell_i).
 \tag{6}
\]
Las cuaternas son ordenadas. Una lista afín asimétrica puede dejar un número complejo. Con $D=1$ se permiten por ejemplo $n^{0.09}$ frecuencias arbitrarias con simetría por $\Lambda\le1+\sqrt{|J|}$, o un intervalo simétrico de $n^{0.36}$ frecuencias por la cota logarítmica del §3. Restar $\gamma_4$ de los coeficientes de una relación con $|\gamma_i|\le n^{0.029}$ deja $O(n^{0.087})$ ternas. Si tres eran iguales y la cuarta distinta, una relación homogénea forzaría una frecuencia cero, ausente de (4). Las relaciones con los cuatro coeficientes iguales ya se deducen de la suma de las frecuencias.

En cada término no nulo pongo $R=\prod_i p_i$, $N=\sum_i h_i R/p_i$. Se cumple

\[
 (N,R)=1,\quad N\ne0,\qquad
 \sum_i\ell_i=0\bmod q\ \Longleftrightarrow\ q\mid N,\qquad
 \prod_i e_{p_i}(h_i a_{p_i}\bar q)=e((N/q)A/R)
 \tag{7}
\]
en la suma, con $A\equiv a_{p_i}\bmod p_i$ por el teorema chino del resto. Para lo primero, módulo $p_i$ queda el término $h_i R/p_i$ no nulo. Para lo segundo se multiplica por $R$ módulo $q$. Para la fase se comparan los numeradores con denominador $R$ módulo cada $p_i$. Así se aprovecha el signo del entero $N$ y también la clase simultánea de los cuatro centros inferiores.

Fijados $p_i,h_i$ con $|h_i|\le q/2$, el entero $|N|\le 4n^{b+3v}<n^{3a}$ admite a lo sumo dos divisores primos de $Q$. Si $|h_i|\le 8p_i q/n$, entonces $|N|\le32 n^{b+4v-1}<n^{2a}$ y se admite a lo sumo uno. Esto vale para las franjas enteras. En el §6 se comprueba por qué la unicidad por sí sola no paga la suma.

## 3. La versión exacta por reparto y la gran criba

Reparto $1_I U_P$ en conjuntos $Y_p\subset I$ disjuntos, dando cada sitio a un solo primo que lo visita, por ejemplo el menor. Este reparto se fija antes de recorrer los $q$. Escribo $\Pi_S$ para retener las frecuencias de un conjunto $S$ en $\mathbb F_q$, y $|\ell|_q$ para la distancia a cero en representantes centrados. Tomo

\[
 J_0=\{\ell:|\ell|_q\le q/(2n^u)\},\qquad
 f_p=(1-\Pi_{J_0})T_q1_{Y_p},\qquad
 A_p(\xi)=\frac pn\sum_{y\in Y_p}e(-y\xi).
 \tag{8}
\]

Para $\ell\notin J_0$, $\ell p/q$ dista de ambos extremos $0,p$ más de $1/2$. Luego el entero más próximo $k$ está entre 1 y $p-1$ y $p\nmid h$. Al escribir $\ell/q=k/p+h/(pq)$ en $n^{-1}\sum_{y\in Y_p}e(-y\ell/q)$ se obtiene (4) porque $-k\equiv h\bar q\bmod p$. Para $\ell\in J_0$ el coeficiente es cero. Este corte previo y obligatorio no consume presupuesto de $J$.

La norma de convolución de $\Pi_{J_0}$ sobre el supremo es $O(1+\log q)$. En efecto, por suma geométrica, su núcleo en $z\ne0$ tiene valor absoluto $\le q/(2|z|_q)$ y en cero es $\le q$. Se promedia su módulo. La misma estimación sirve para cualquier intervalo de frecuencias. Antes del corte, cada función es a lo sumo $1/K$ por $pq>n$ y la suma a lo sumo $1+1/K$ por disjunción. Como el núcleo es común, para $B_0=1+\log n$ obtenemos

\[
 \max_p |f_p(z)|\ll B_0/K,\qquad \sum_p|f_p(z)|\ll B_0.
 \tag{9}
\]

Usaré una estimación de muestreo también en la segunda construcción. Para una señal $g$ acotada por una constante en $I$ y con $\sum_{x\notin I}|g(x)|\ll n^{-12}$, independiente de $q$, se tiene

\[
 \sum_{q\in Q}\sum_{\ell=1}^{q-1}
 \left|n^{-1}\sum_x g(x)e(-x\ell/q)\right|^2
 \ll n^{2b-1}.
 \tag{10}
\]

En el círculo las fracciones reducidas de la izquierda distan al menos $n^{-2b}$ entre sí. Para $S(\xi)=\sum_{x\in I}g(x)e(-x\xi)$, en cada una de las franjas disjuntas de longitud $n^{-2b}$ centradas en ellas, el valor de $|S|^2$ en el centro es a lo sumo la media más la integral de $2|S'||S|$. Al sumar, Parseval y Cauchy dan $(n^{2b}+4\pi n)\sum_I |g|^2$ como cota. Se divide por $n^2$. El resto exterior es despreciable incluso en la suma de $O(n^{2b})$ muestras. Esta prueba admite señales que dependan de todas las clases inferiores.

Salvo masa recíproca $O(n^{2b-1+0.363-a})=O(n^{-0.002})$, la suma interior de (10) es $\le n^{-0.363}$. Se pueden imponer simultáneamente un número fijo de tales condiciones. Aplíquese a $1_IU_P$. Entonces $\nu=\|F\|_2^2\le n^{-0.363}$, y el corte $J_0$ solo retira, además de la constante $\rho$, una función de supremo

\[
 \ll (n^{b-u}n^{-0.363})^{1/2}\ll n^{-0.0485}.
\]

Se concluye $F(z)=L_q(z)-\rho+o(1)$ **para todos** los residuos. En particular $\|F\|_\infty\ll1$. El §5 prueba (1) a partir de estas estimaciones.

## 4. Recortar las repeticiones antes de formar las fases

Ahora supongo $w_P=o(1)$. Construyo pesos $W_p$ sobre $\mathbb Z$ con valores en $[0,1]$ que anulan los sitios repetidos que no pertenecen a $Y_p$. Los necesito con transformada soportada en una banda de radio $o(1/p)$ para que $|h|=o(q)$ en (4).

### Ventana de los extremos

Para una función sumable de enteros escribo $\mathcal W(\xi)=n^{-1}\sum_x W(x)e(-x\xi)$ en el círculo. Uso $\|\xi\|$ para la distancia a $\mathbb Z$. Sea $B=n^{-0.98}$, $L=n^{0.985}$ y $m=\lceil n^{0.995}\rceil$. Convoluciono $1_{[m,n-m]\cap\mathbb Z}$ con la sucesión

\[
 \kappa(x)=C_L^{-1}
 \left(\frac{\sin(\pi x/L)}{\pi x/L}\right)^{1600}
\]

de suma uno, con cociente uno en cero. Aquí y en el §7 la convolución de sucesiones usa la suma sin normalizar. El resultado $Z$ satisface

\[
 0\le Z\le1,\qquad \mathcal Z(0)=1-o(1),\qquad
 \sum_{x\notin I} Z(x)\ll n^{-14},\qquad
 \mathcal Z(\xi)=0\text{ si }\|\xi\|>B.
 \tag{11}
\]

En efecto $C_L\asymp L$ por el intervalo $|x|\le L/2$ y la cota $\min(1,L/|x|)$ del cociente en módulo. La cola da $\ll n(L/m)^{1599}$ para la suma exterior. Para el soporte, el cociente es el coeficiente $x$ de la densidad uniforme del intervalo centrado de longitud $1/L$ del círculo. Su potencia es coeficiente de la convolución de 1600 copias, continua, soportada en $\|\xi\|\le800/L<B$ eventualmente. La serie de los coeficientes es absolutamente convergente y recupera la función. Para justificar la unicidad, las medias de Fejér de la serie son convoluciones con $d^{-1}|\sum_{j=0}^{d-1}e(j\xi)|^2$, de masa uno y de masa $O_\delta(1/d)$ fuera de $\|\xi\|<\delta$ por suma geométrica. Recuperan uniformemente una función continua. Esta misma prueba sirve para el núcleo triangular del §7.

### Ceros impuestos por proyección

Para $1\le d\le n$, tomo $v_x=d^{-1/2}(e(jx/n))_{0\le j<d}$ en $\mathbb C^d$. Si $E\subset I$, sea $P_E$ la proyección ortogonal sobre el espacio generado por sus $v_x$ y sea $R_{E,d}(x)=\|P_E v_x\|^2$. Esta función de período $n$ está entre cero y uno, vale uno en $E$ y solo tiene frecuencias $j/n$ con $|j|\le d-1$. Además

\[
 \frac1n\sum_{x\in I}R_{E,d}(x)
 =\frac{\operatorname{rango}(P_E)}{d}\le\frac{|E|}{d}.
 \tag{12}
\]

La identidad resulta de $n^{-1}\sum_{x\in I}v_xv_x^*=\mathrm{Id}/d$ tomando traza después de multiplicar por $P_E$. No se supone separación de los sitios.

Pongo $E_p=(I\cap\{X_p=1\})\setminus Y_p$, así que $\sum_p|E_p|=nw_P$. Con $\tau=\max(1/\log n,\sqrt{w_P})$ y $d_p=\lceil\tau n/p\rceil$, elijo
\[
 R_p=R_{E_p,d_p},\qquad W_p=Z(1-R_p),\qquad
 f_p=T_q((X_p-1/p)W_p),\qquad A_p=\mathcal W_p.
 \tag{13}
\]

La transformada de $W_p$ se anula para $\|\xi\|>\theta/p$ con $\theta=\tau+n^v B=o(1)$ por (11) y (12), pues $(d_p-1)/n\le\tau/p$. En $I$ se cumple $\sum_p X_p W_p\le U_P$ y

\[
 0\le \sum_p\frac{1-A_p(0)}p
 \le s(1-\mathcal Z(0))+\frac{w_P}{\tau}+O(n^{-15})=o(1).
 \tag{14}
\]

Aquí $A_p(0)\le1$ por la masa total de $Z$, y para la pérdida por $R_p$ se usa (12) en $I$ y la cola de $Z$ fuera.

Por ortogonalidad finita, para estas funciones
\[
 c_p(\ell)=\frac1p\sum_{k=1}^{p-1}
 e_p(-k a_p)\mathcal W_p(\ell/q-k/p).
 \tag{15}
\]
Al tomar representantes entre cero y uno, la diferencia dista de los dos extremos $\pm1$ al menos $1/p$. Solo puede contribuir el único $k$ con $|h|=|\ell p-kq|\le\theta q<q/2$. La frecuencia cero queda excluida y $p\nmid h$. Se obtiene (4) con este corte. Recíprocamente, para un $h$ con $|h|<q/2$ y $p\nmid h$, si $\ell=h\bar p\bmod q$, la elección de representantes da $0\le k\le p$ y $k=0,p$ son imposibles.

La cota (9) ahora vale incluso con $B_0=1$, porque las visitas con peso suman a lo sumo $U_P$ en $I$, cada $p$ aporta a lo sumo una visita, y la parte sustraída por $p$ aporta $\le(1+1/K)/p+O(n^{-14})\ll1/K$. Fuera de $I$ incluso la suma de las colas sin normalizar es $O(n^{v-14})$. La señal $\sum_p(X_p-1/p)W_p$ está acotada en $I$ y tiene esa misma cota para la cola. Por (10) y la ausencia de frecuencia cero se obtiene $\nu=\|F\|_2^2\le n^{-0.363}$ salvo masa recíproca $O(n^{-0.002})$.

Queda una precaución para pasar al mínimo. Eliminar las repeticiones también disminuye la cantidad sustraída en la fila. Para
\[
 H(x)=\sum_p W_p(x)/p
\]
la media total es $s-o(1)$ por (14). La transformada tiene soporte en $\|\xi\|\le\theta n^{-u}$. Por (10) aplicada a $H$ y Cauchy en las $O(n^{b-u})$ frecuencias no constantes, $T_qH(z)=s+o(1)$ para **todo** $z$, salvo otra masa $O(n^{-0.002})$. Luego
\[
 F(z)\le L_q(z)-s+o(1).
 \tag{16}
\]
No hay que multiplicar $w_P$ por el número de centros superiores ni postular $w_Q=o(1)$. El precio por la anulación es la extensión desde las frecuencias cortas de la ventana $Z$ hasta el radio $\theta q$.

## 5. Estimación del cuarto momento tras los descartes

Pruebo para las dos construcciones, en los $q$ retenidos,
\[
 \operatorname{Re}\mathcal T_q\ge \max_z |F(z)|^4-o(1).
 \tag{17}
\]
Solo usaré (9) con $B_0=1+\log n$, $\|F\|_\infty\ll1$ y $\nu=\|F\|_2^2\le n^{-0.363}$. La uniformidad respecto de las elecciones será importante al tomar el mínimo.

Pongo $V_p=(1-\Pi_J) f_p$, $V=\sum_p V_p$ y $B_2(z)=\sum_p|V_p(z)|^2$. Son funciones reales por la simetría. Por Cauchy, convolución con el núcleo común y contracción ortogonal,

\[
\begin{aligned}
 \|V-F\|_\infty &\le\sqrt{|J|\nu}=o(1),
 &\|V\|_2^2&\le\nu, \quad \|V\|_\infty\ll1,\\
 \max_p|V_p|&\ll B_0\Lambda/K,
 &\sum_p|V_p|&\ll B_0\Lambda,\\
 \|B_2\|_\infty&\ll B_0^2\Lambda^2/K,
 &\mathbb E_z B_2&\ll B_0^2/K .
\end{aligned}
\tag{18}
\]

Para la última desigualdad se aplica la contracción por separado a cada $p$ y luego (9). Sea $G=\sum_{p\not\sim r}V_p V_r$ y $\Pi=1-\Pi_\Omega$. Vale $\|G-V^2\|_\infty\le D\|B_2\|_\infty$ por $2|xy|\le x^2+y^2$. Usando $\|V^2\|_2\ll\sqrt\nu$ y $\|\Pi_\Omega f\|_\infty\le\sqrt{|\Omega|}\|f\|_2$,
\[
 \|\Pi G-F^2\|_\infty
 \ll \sqrt{|J|\nu}+\sqrt{|\Omega|\nu}
 +(1+\sqrt{|\Omega|})D B_0^2\Lambda^2/K=o(1).
 \tag{19}
\]
En el último término basta $0.18+0.09-0.366<0$. Por tanto $q\|\Pi G\|_2^2\ge\max_z |F(z)|^4-o(1)$. La expansión de la izquierda impone ya el corte simple, el de la suma de las dos primeras frecuencias y las dos prohibiciones internas $p_1\not\sim p_2$, $p_3\not\sim p_4$.

### Las cuatro prohibiciones cruzadas

Hay que eliminar las aristas entre las dos parejas sin perder un factor $q$. Aplico inclusión y exclusión sobre las cuatro aristas cruzadas. Para cada intersección no vacía de sucesos de arista, antes del factor $q$, se suman productos escalares de $\Pi(V_pV_r)$ y $\Pi(V_iV_j)$ con las dos prohibiciones internas. Omito en las cotas siguientes factores $O(B_0^C)$ con exponente absoluto fijo. Los tres tipos de intersección agotan las posibilidades.

1. Si se fuerza solo $p\sim i$, los compañeros libres se suman antes de tomar módulos. Escribo $R'_p=V-\sum_{r\sim p}V_r$. El módulo de la contribución es a lo sumo
   \[
   D\sum_p\|\Pi(V_p R'_p)\|_2^2
   \ll \frac{D\Lambda^2}{K}
           \left(\nu+\frac{D^2\Lambda^2}{K^2}\right).
   \tag{20}
   \]
   En efecto $\sum_p |V_p R'_p|^2\le 2B_2(|V|^2+O(D^2 B_0^2\Lambda^2/K^2))$.
2. Si se fuerzan dos aristas disjuntas, incluso con otras más, cada pareja ordenada admite a lo sumo $D^2$ parejas opuestas y recíprocamente. Cauchy y la contracción dan
   \[
   D^2\sum_{p,r}\|V_p V_r\|_2^2
   =D^2\mathbb E_z B_2^2\ll D^2\Lambda^2/K^2 .
   \tag{21}
   \]
3. Si hay dos aristas que comparten $p$ y ninguna disjunta entre las forzadas, quedan el compañero libre de $p$ y dos vecinos de $p$. El primero se suma como en (20). Como $\|R'_p\|_\infty\ll1$ y hay a lo sumo $D^2$ elecciones de vecinos, el coste es
   \[
   \ll\frac{D^2\Lambda^2}{K^2}\sum_p\|V_p\|_2
   \ll\frac{D^2\Lambda^2}{K^2}\sqrt{n^v/K}
   \tag{22}
   \]
   por (18), con los mismos factores logarítmicos omitidos.

Después de multiplicar por $q$, los exponentes superiores en (20)–(22) son $-0.005,-0.284,-0.008,-0.0065$ usando $D\Lambda\ll n^{0.045}$. Todos absorben los logaritmos. Esto prueba (17) antes de los descartes afines.

### Las ecuaciones afines

Fijada una cuaterna de frecuencias, desarrollo por inclusión y exclusión las seis prohibiciones entre etiquetas. Cada vértice aislado aporta en módulo $|\widehat V(\ell)|$. Para cada componente de $m\ge2$ vértices con aristas forzadas, la suma en sus etiquetas tiene módulo a lo sumo

\[
 D^{m/2}\prod_{i\text{ en la componente}} C(\ell_i),\qquad
 C(\ell)=\left(\sum_p|\widehat V_p(\ell)|^2\right)^{1/2}.
 \tag{23}
\]

Para verlo, tras tomar módulos basta retener un árbol generador. Se suman hojas hasta dejar una arista, pagando $\sqrt D\,C(\ell_i)$ por hoja por Cauchy. La arista restante cuesta a lo sumo $D C(\ell_i) C(\ell_j)$ por la cota de grados en los dos extremos. No se pierde el signo en la suma de un vértice aislado antes de formarla.

Para una ecuación permitida hay una partición en dos parejas con coeficientes distintos dentro de cada una. Si algún coeficiente se repite dos veces se coloca una copia en cada pareja. Con la condición de suma cero, fijar cualquiera de las parejas determina la otra por un sistema invertible de dos ecuaciones. Por eso, sobre cualquier subconjunto de las soluciones, la suma de un producto de cuatro funciones no negativas de las frecuencias se acota por el producto de sus cuatro normas $\ell^2$. Se aplica Cauchy entre las parejas y se usa la inyectividad de ambas proyecciones. Dado que $\sum|\widehat V|^2\le\nu$ y $\sum C^2\ll B_0^2/K$, la unión de los $M$ descartes cuesta, ya con el factor $q$,
\[
 O\left(qD^2M(\nu+B_0^2/K)^2\right)=o(1),
 \qquad 0.634+0.09-2\cdot0.363=-0.002 .
\]

Se pueden contar los planos con solapamiento porque la cota vale para subconjuntos. Queda probado (17), de donde salen (1) por el §3 y (2) por (16).

## 6. Por qué el recuento en valor absoluto falla incluso en la parte corta

Para **todo** $q\in Q$ y todo descarte permitido, en cualquiera de las versiones bajo $w_P=o(1)$,

\[
 q \sum_{\substack{\text{términos de (6)}\\
              1\le |h_i|\le p_i q/(100n)}}
 \prod_{i=1}^4 |c_{p_i}(\ell_i)|\ \gg n^{0.004}.
 \tag{24}
\]

La versión (8) satisface (24) incluso sin hipótesis sobre $w_P$. En efecto, por conteo de progresiones y el teorema chino para dos primos, $\mathbb E_I D_P=s+O(n^{v-1})$ y $\mathbb E_I D_P^2\le s+s^2+O(n^{2v-1})$. Cauchy da $\rho\ge\sigma/(1+\sigma)-o(1)$. Así hay masa recíproca fija de $p$ con $A_p(0)\ge3/4$, pues en (8) $A_p(0)\le1+p/n$, $\sum_p A_p(0)/p=\rho$ y $1/(1+\sigma)>3/4$. En (13) se usa (14).

Retengo esos primos, al menos $c n^u$ de ellos para alguna constante $c>0$. Para cada uno uso las dos orientaciones de los $h$ de (24). Se cumple $1\le|h|<p$ y para $n$ grande $p q/(100n)\ge n^{0.001}/100\to\infty$. El entero $k$ asociado a $\ell=h\bar p$ está entre 1 y $p-1$. En (8), de momento dejo pendiente el corte $J_0$. Para $x\in I$ se tiene $|e(-hx/(pq))-1|\le2\pi/100$. Por positividad de las masas y la cota de la cola en (11), en ambas versiones $|A_p(h/(pq))|\ge1/2$. En (13) el radio $\theta q$ permite estas frecuencias.

Doy peso $1/p$ a cada par $(p,h)$ usado. La masa $M_0$ es $\gg q n^{u-1}$, y la masa con un $p$ dado es $O(q/n)$. Con una frecuencia $\ell$ dada, cada $h$ determina a lo sumo un $p$, puesto que $p\equiv h\bar\ell\bmod q$ y $0<p<q$. Hay $O(qn^{v-1})$ valores posibles de $h$. Por tanto, **dividiendo por $M_0$**, las masas máximas para un $p$ y una $\ell$ son respectivamente

\[
 O(n^{-u}),\qquad O(n^{v-2u})=O(n^{-0.367}).
 \tag{25}
\]

Borro $J$, también $J_0$ en (8), y, al formar parejas, las sumas en $\Omega$. La pérdida de masa de parejas es $o(M_0^2)$ por (25), pues $0.36<0.367$. Sea $C_j$ el peso de parejas restantes de suma $j$. Por simetría $C_j=C_{-j}$. Por Cauchy las cuaternas de suma cero con estos cortes pesan

\[
 \sum_j C_j^2\ \ge\ (1-o(1))M_0^4/q.
\]

Forzar una de las seis aristas del grafo cuesta a lo sumo $O(D n^{-u}n^{v-2u} M_0^4)$, eligiendo primero un vértice, un vecino y un tercer vértice libre, pues la frecuencia del cuarto queda determinada. Para un plano adicional, dos frecuencias determinan las dos de la otra pareja, como en el §5. El coste total de los planos es $O(M n^{2(v-2u)} M_0^4)$. Son ambos $o(M_0^4/q)$ por $b+0.045-u+v-2u<0$ y $b+0.09+2(v-2u)=-0.010$. Después de los descartes quedan los factores de amplitud de al menos $1/2$ cada uno. Como $M_0\gg n^{u+a-1}$, se deduce (24).

El crecimiento ya ocurre donde cada cuaterna **determina a lo sumo un primo superior** en (7). Incluso en el caso $w_P=o(1)$ el método que cambia cada término de (6) por su módulo antes de agregar no puede certificar un momento acotado.

## 7. Qué habría que añadir al ensayo de frecuencias cortas

Doy una segunda prueba por proyección, esta vez en una fila elegida. No requiere $w_P=o(1)$, ni restringe el $q$ de la franja. Aquí $\mathcal T_q(W)$ designa (6) para $f_p=T_q((X_p-1/p)W)$ con una ventana común real sumable, sin más descartes que las etiquetas distintas. Escribo $F(W)=\sum_p f_p$. Vale (15) con $W$ común. Las ventanas usadas tendrán radio $o(1/q)$, que es también $o(1/p)$.

Para llegar a $|h|=O(pq/n)$ uso una minorante con signo. Sean $m_*=\lfloor(n+1)/2\rfloor$, $t_x=(x-m_*)/n$, $B_*=4/n$ y
\[
 Z_*(x)=(1-4t_x^2)
 \left(\frac{\sin(\pi t_x)}{\pi t_x}\right)^8 .
\]
Está entre cero y uno en $I$, es no positiva fuera y $|Z_*(x)|\ll(1+|t_x|)^{-6}$. Su transformada se anula para $\|\xi\|>B_*$, por la misma prueba que en (11) con ocho factores y dos derivadas en frecuencia. Es lícito derivar dos veces la serie de la potencia octava por convergencia absoluta incluso tras multiplicar por $(x-m_*)^2$. La masa $\mu=\mathcal Z_*(0)$ es al menos $1/8$ para $n$ grande. En $|t_x|\le1/8$ cada valor es al menos $(15/16)(1-\pi^2/384)^8$, por $\sin v\ge v-v^3/6$ para $v\ge0$. Hay $n/4+O(1)$ términos así. La contribución negativa en módulo, dividida por $n$, está acotada por
\[
 \frac8{\pi^8}\int_{1/2}^\infty t^{-6}\,dt+O(1/n)
 =\frac{256}{5\pi^8}+O(1/n)
\]
por comparación con la integral a ambos lados.

Supóngase en una sucesión $L_q(z)=\delta=o(1)$. Sea $E$ el conjunto de los sitios ocupados de esa fila, de tamaño $\delta K$. Tomo $d=\lceil K\max(\sqrt{\delta},1/\log n)\rceil$ y $G=Z_* R_{E,d}$ con (12). Vale $g=n^{-1}\sum_x |G(x)|=o(1)$ porque $\sum_{j\in\mathbb Z}|Z_*(x+jn)|\ll1$ para $x\in I$ y $|E|/d=o(1)$. Su radio espectral es $\le B_*+(d-1)/n=o(1/q)$. La función $Z_*-G$ se anula en $E$ y es no positiva fuera de $I$. En la fila, $T_q(D_P(Z_*-G))(z)\le0$, y $T_q(Z_*-G)(z)=\mu+O(g)$ porque solo queda la frecuencia cero. Así

\[
 F(Z_*)(z)-F(G)(z)\le-s/8+o(1).
 \tag{26}
\]

Para $c=B_*,2B_*$ uso los núcleos no negativos
\[
 K_c(x)=c\left(\frac{\sin(\pi c x)}{\pi c x}\right)^2,\quad
 W_{c,y}(x)=nK_c(x-y)\quad(y\in\mathbb Z),\qquad V=2K_{2B_*}-K_{B_*}.
\]
La serie de Fourier sin normalizar de $K_c$ es $(1-\|\xi\|/c)_+$, por convolución de dos rectángulos y la justificación de (11). Su masa es uno. El multiplicador de $V$ vale uno en $\|\xi\|\le B_*$ y cero en $\|\xi\|\ge 2B_*$. Por tanto

\[
 G_{\rm alta}=G-G*V
\]
solo tiene frecuencias con $B_*<\|\xi\|\le o(1/q)$ y su transformada normalizada tiene supremo $O(g)=o(1)$. Se cumple
\[
 (G*V)(x)=\frac1n\sum_y G(y)\big(2W_{2B_*,y}(x)-W_{B_*,y}(x)\big).
 \tag{27}
\]

Para $W=Z_*,G,G_{\rm alta}, W_{c,y}$, uniformemente en todas las filas del módulo considerado y todos los $y$,
\[
 \max_p\|T_q((X_p-1/p)W)\|_\infty\ll 1/K.
 \tag{28}
\]
En $Z_*,G$ se suma la mayorante de exponente seis sobre una progresión de paso $pq>n$, con coste $O(1)$. En $W_{c,y}$ se usa $\sum_{x\equiv t\bmod m} K_c(x-y)\ll c+1/m$, por comparación con la integral a ambos lados del centro usando la cota $O(c/(1+c^2(x-y)^2))$. Se aplica con $m=pq$ por el teorema chino. La parte de media $T_q W$ es constante y acotada por el soporte espectral y la masa. Para $G_{\rm alta}$ se emplea además (27).

Para justificar el contraste con cuaternas distintas, en un sitio de la fila escribo $S=\sum_p f_p$, $B_j=\sum_p f_p^j$. La suma sobre cuatro etiquetas ordenadas distintas vale
\[
 S^4-6S^2B_2+3B_2^2+8SB_3-6B_4
 \ \ge\ (1-\epsilon) S^4-32\epsilon^{-1}B_2^2,\qquad 0<\epsilon<1.
 \tag{29}
\]
La identidad sale al extraer $4!$ veces el coeficiente de $t^4$ en $\prod_p(1+t f_p)$, desarrollando el logaritmo formal hasta orden cuatro. Para la cota, $|B_3|\le B_2^{3/2}$ y $B_4\le B_2^2$. Se usa $8|S| B_2^{3/2}\le4S^2B_2+4B_2^2$ y $10S^2B_2\le\epsilon S^4+25B_2^2/\epsilon$. Al sumar sobre todos los residuos se obtiene exactamente $\mathcal T_q(W)$ a la izquierda. Por (28), $q\|B_2\|_\infty^2\ll n^{b+2v-4(1-b)}=n^{-0.092}$. Con $\epsilon=n^{-0.002}$, en particular

\[
 \mathcal T_q(W)\ge(1-\epsilon)|F(W)(z)|^4-o(1).
 \tag{30}
\]

De (26) y (27) se desprende que en cada miembro de la sucesión se cumple alguna de las siguientes alternativas, con los límites entendidos sobre los índices donde corresponda.

* Si $|F(Z_*)(z)|\ge s/16$, entonces $\mathcal T_q(Z_*)\ge(\sigma/16)^4-o(1)$. Solo intervienen $|h|\le 4pq/n$.
* En caso contrario $|F(G)(z)|\ge s/16-o(1)$. Si $|F(G_{\rm alta})(z)|\ge s/32$, entonces $\mathcal T_q(G_{\rm alta})\ge(\sigma/32)^4-o(1)$, enteramente en $4pq/n<|h|\le o(p)$, con amplitudes $o(1)$.
* En el caso restante $|F(G*V)(z)|\ge s/32-o(1)$. Por (27), necesariamente $g>0$ y $\sup_{c,y}|F(W_{c,y})(z)|\gg 1/g$. Así $\sup_{c,y}\mathcal T_q(W_{c,y})\to\infty$, con $|h|\le8pq/n$.

La primera y tercera alternativas tienen divisor superior único por (7). La segunda localiza el coste de borrar los sitios ocupados de la fila. Que la amplitud individual sea $o(1)$ no permite aún desecharla en la suma.

**Escala que necesita la cancelación en las dos alternativas cortas.** Para $W=Z_*$ o para cualquier elección por módulo de $W_{c,y}$ sea $\mathcal A_q(W)$ la misma suma que $\mathcal T_q(W)$ tomando módulos término a término. Entonces
\[
 n^{0.004}\ll \sum_{q\in Q}q^{-1}\mathcal A_q(W)\ll n^{0.012}.
\]
En efecto, la prueba de (24) se aplica usando $|h|\le c_1pq/n$ con $c_1>0$ constante suficientemente pequeña. Para $Z_*$ hay una cota inferior de la amplitud por $\mu\ge1/8$ y $n^{-1}\sum_x |x Z_*(x)|=O(n)$, y en $W_{c,y}$ se usa el triángulo en módulo. Para la cota superior, cada $|h|\le8 n^{b+v-1}$, cada factor tiene módulo $O(1/p)$ y cada cuaterna $p_i,h_i$ admite a lo sumo un $q$ por (7). La suma es por ello $O((n^{b+v-1}s)^4)$. La cota superior admite incluso el supremo en las ventanas indicadas porque la mayoración es uniforme término a término.

## 8. Centros, repeticiones y contraste con los antecedentes

**Un centro común.** Si todas las clases de ambas franjas pasan por $-n$, el único residuo simultáneo de $p,q$ es $-n\bmod pq$. Para $n$ grande, $pq>2n$, y ninguna pareja visita $I$. Con un centro común interior la fila correspondiente ve exactamente un sitio de $U_P$, aunque todas las etiquetas de $P$ lo visiten.

La pérdida inferior excluye que una parte de masa recíproca fija de $P$ comparta un centro racional de altura polinómica. En efecto, sea $C\subset P$ con $B' a_p\equiv A'\bmod p$ y $p\nmid B'$, $0<|B'|\le n^H$, $|A'|\le n^H$ para $H$ fijo. Salvo a lo sumo un $x$ con $B'x=A'$, todo primo visitante divide el entero no nulo $B'x-A'$ de módulo $\le2 n^{H+1}$. Luego $D_C(x)=O_H(1)$ allí y $D_C(D_C-1)\ll_H D_C-U_C$. En el sitio excepcional cuesta $\le n^{2v}$. Al contar por parejas ordenadas de primos distintos con error $\le1$ por pareja,
\[
 \left(\sum_{p\in C}1/p\right)^2
 \ll_H w_P+n^{2v-1}+n^{-u}.
 \tag{31}
\]
El último término paga $\sum_{p\in C}1/p^2$. Esta cota es uniforme en el racional dentro de la altura indicada.

**Muchos centros pequeños.** Si existe cualquier sucesión con $w_P=o(1)$, se puede modificar preservando esa propiedad para que el cuarto momento ordinario de $D_P$ explote en **todo** $q$, incluso si se borran muchas clases por $q$. La modificación conserva también $w_{P\cup Q}=o(1)$ si se partía de tal sucesión, sin alterar las clases superiores. No se afirma la existencia de ninguna de las dos sucesiones iniciales.

En efecto, tómese un subconjunto de $P$ de masa recíproca entre $n^{-0.0002}$ y $n^{-0.0002}+n^{-u}$, sumando hasta cruzar el umbral. Contiene al menos $n^{u-0.0002}$ primos. Repartirlos en $m_1=\lfloor n^{0.0004}\rfloor$ grupos de cardinales que difieran a lo sumo en uno, y centrar cada grupo en $x_j=\lfloor n/2\rfloor+j$, $1\le j\le m_1$. La suma de los cambios en valor absoluto de los grados es $O(n^{1-0.0002}+n^v)=o(n)$. Como $d\mapsto(d-1)_+$ es de Lipschitz uno, se mantienen las condiciones sobre la pérdida.

Para todo $q$ los $x_j$ son distintos módulo $q$, y $Z_*(x_j)=1-o(1)$ por continuidad en el origen. Sobre cada uno de esos residuos la contribución de los sitios interiores a $T_q(D_P Z_*)$ es al menos
\[
 \gg n^{u-0.0002-0.0004+a-1}=n^{0.0004}.
\]
Para evitar que las colas exteriores de signo negativo cancelen este pico, considérese la ventana positiva $W_{4/n,y}$ del §7 con $y=\lfloor n/2\rfloor$. En ella $W_{4/n,y}(x_j)=4-o(1)$ y en $F(W_{4/n,y})$ solo se resta $s=O(1)$. Así se fuerza divergencia en (30) y también en la suma de las cuartas potencias de las filas reales con $1_I D_P$ centradas en $s$, aun si se suprimen $\lfloor m_1/2\rfloor$ residuos arbitrarios por módulo. El cálculo de (29)–(30) permite la misma supresión en el lado de sitios de la suma con etiquetas distintas. En cambio $L_q$ siempre es a lo sumo $1+1/K$, y en el sitio preciso del pico aporta solo $1/K$. El ejemplo separa el ensayo sin pesos de (1) y (2).

**Qué se añade.** La cuenta del índice y el umbral siguen [pendientes, §5](../../../concentracion/ronda5/pendientes.md), su [reseña](../../../concentracion/ronda5/resena_pendientes.md) y el antecedente de [inversos por pares](../../../concentracion/ronda5/inversosPares.md). La prueba de divisibilidad en (7) sigue la idea de retirar denominadores de [determinantes](../determinantes/informe.md). Para las condiciones de visitas y el coste de los cruces he contrastado [choque entre bandas](../choque_entre_bandas/alcance.md), [ofertas reales](../ofertas_reales/alcance.md), [operador de filas](../operador_filas/alcance.md) y [momento de filas](../momento_filas/informe.md). La criba aditiva de [ley de opciones, §§5.1–5.3](../ley_opciones/informe.md) trabaja también con centros racionales de altura limitada. Aquí se usa directamente el muestreo aditivo (10) de una señal inferior común y de la pérdida de proyección. La restricción sobre centros de (31) solo interviene en la falsación. No hay costes por contar centros en (17). El paso adicional para todos los residuos es el cuarto momento con (20)–(23) después de imponer los ceros de (12), o de efectuar el reparto exacto de (8).

## 9. Simultaneidad entre partes de la franja y su límite

**Dos partes de las etiquetas.** Fíjese cualquier orden de $P$ antes de recorrer los módulos superiores. En cada $q$ se permiten dos conjuntos $A,B'$ de etiquetas, cada uno unión de a lo sumo $\lfloor n^{0.001}\rfloor$ intervalos de ese orden. Pueden depender de $q$. En (6) impongo además $p_1,p_3\in A$, $p_2,p_4\in B'$ y llamo al resultado $\mathcal T_q(A,B')$. Mantengo el reparto de sitios y los pesos de **toda** $P$. Denoto $s_A=\sum_{p\in A}1/p$, $Y_A=\bigcup_{p\in A}Y_p$, $\rho_A=|Y_A|/n$, $L_A=T_q1_{Y_A}$ y análogamente para $B'$. Excepto masa recíproca $O(n^{-0.0005}\log n)$, para todos esos conjuntos, todos los descartes y todos los residuos se cumple

\[
 \operatorname{Re}\mathcal T_q(A,B')\ge
 |L_A(z)-\rho_A|^2 |L_{B'}(z)-\rho_{B'}|^2-o(1)
 \tag{32}
\]
en (8). En (13), bajo $w_P=o(1)$, se cumple
\[
 \operatorname{Re}\mathcal T_q(A,B')\ge
 (s_A-L_A(z))_+^2(s_{B'}-L_{B'}(z))_+^2-o(1).
 \tag{33}
\]

Para la prueba, completo el orden hasta una potencia de dos con etiquetas vacías y considero los bloques diádicos alineados. Para cada una de las tres familias de señales
\[
 g_p=1_{Y_p},\qquad (X_p-1/p)W_p,\qquad W_p/p
\]
que procedan en la versión elegida, escribo $g_C=\sum_{p\in C}g_p$ en un bloque. A cada nivel la suma sobre sus bloques de $\sum_{x\in I}|g_C(x)|^2$ es $O(n)$ porque $\sum_p|g_p|$ está acotada en $I$. Aplicando la prueba de (10) a cada bloque y sumando resulta
\[
 \sum_{q\in Q}\sum_C\sum_{\ell=1}^{q-1}
 \left|n^{-1}\sum_x g_C(x)e(-x\ell/q)\right|^2
 \ll n^{2b-1}\log n .
\]
Las colas son despreciables incluso sumando los $O(n^v)$ bloques. Salvo la masa de excepción indicada, las sumas interiores para el $q$ fijado son $\le n^{-0.3645}$. Cada unión permitida se descompone en $O(n^{0.001}\log n)$ bloques disjuntos, al haber a lo sumo dos bloques maximales por escala y por intervalo. Por Cauchy el coste para la unión es $O(n^{-0.3635}\log n)\le n^{-0.363}$. Esto demuestra simultáneamente las estimaciones de los §§3–4 con $F_A=\sum_{p\in A} f_p$ y $F_{B'}$. En la versión (13) el coste de (14) para una parte es a lo sumo el de toda $P$ y en $I$ la suma de las visitas ponderadas en $A$ está dominada por $1_{Y_A}$.

Para repetir el §5 se usa $V_A V_{B'}$ en lugar de $V^2$ y se toma $G$ con la primera etiqueta en $A$ y la segunda en $B'$. Su norma antes de los descartes se controla por $\|V_A\|_\infty\|V_{B'}\|_2$. La pérdida al prohibir las aristas internas sigue acotada por $D\|B_2\|_\infty$. En (20) se usa para cada compañero libre la suma de su propia parte y se aplica $2xy\le x^2+y^2$ si las partes son distintas. En (21)–(22) restringir las etiquetas deja las mismas cotas, usando en (22) la suma de la parte correspondiente al compañero libre. En (23) cada vértice aislado lleva la transformada de su propia parte y el resto se acota con el mismo $C$. Se obtiene $\operatorname{Re}\mathcal T_q(A,B')\ge |F_A(z)F_{B'}(z)|^2-o(1)$, que da (32)–(33).

En particular, en la hipotética situación de (3) con $w_{P\cup Q}\to0$, para casi todo $q$ se tendría simultáneamente $\operatorname{Re}\mathcal T_q(A,B')\ge s_A^2s_{B'}^2-o(1)$. En efecto $L_A,L_{B'}\le L_q$, y $|\rho_A-s_A|\le w_P+O(n^{v-1})$. Así se pueden tomar bandas disjuntas, adaptar sus extremos a $q$ y pedir energía entre las dos, aunque se hayan retirado las relaciones de §2.

**Por qué se fija el orden.** Para cualquier elección inferior y cualquier $q$, existe un residuo $z_q$ con $T_q(1_I D_P)(z_q)\le s+O(n^{v-1})$, por la media sobre $z$. Al quitar las etiquetas que visitan esa fila se quitan $O(K)$ etiquetas, de masa recíproca $O(n^{1-a-u})=O(n^{-0.001})$, y la fila queda vacía. Esto vale sin pérdida pequeña. Por eso pedir una cota positiva de visitas uniforme tras borrar etiquetas arbitrarias de masa $o(1)$ según el módulo sería imposible.

Más aún, para cualquier lista de a lo sumo $n^{0.0005}$ módulos de $Q$ se pueden hacer vacías esas filas con una sola nueva asignación inferior. Se toma la unión de las etiquetas anteriores. Tiene $O(n^{1-a+0.0005})=o(n^u)$ elementos. Para cada etiqueta a cambiar, los sitios de todas las filas juntas prohíben a lo sumo $O(n^{1-a+0.0005})<p$ residuos. Se elige uno de los disponibles. La masa de incidencias modificadas es $o(n)$, de modo que se preserva la pérdida $o(n)$ si se partía de ella. El argumento permite que la lista crezca, pero su masa recíproca sigue siendo $o(1)$. No contradice la meta de la ficha.

## 10. Tamaño y orientación simultánea del exceso en las sumas por parejas

Esta es una consecuencia para ensayar directamente con los dos centros. Uso (13), $w_P=o(1)$ y dos partes disjuntas $A,B'$ como en §9 con $s_A,s_{B'}\ge\eta>0$. Por ejemplo se puede partir $P$ en el exponente $(u+v)/2$ y tomar $\eta$ menor que las dos masas límite. Sin descartes adicionales, defino para $j\in\mathbb F_q$
\[
 d_{pr}(j)=\sum_\ell c_p(\ell)c_r(j-\ell),\qquad
 M_j=\sum_{p\in A,\,r\in B'}d_{pr}(j),\qquad
 E_j=\sum_{p\in A,\,r\in B'}|d_{pr}(j)|^2.
\]
El valor $E_j$ es exactamente la esperanza del cuadrado del módulo al insertar en la suma de $M_j$ signos $\epsilon_p\epsilon_r$, uno por etiqueta, independientes y uniformes en $\{-1,1\}$. Al expandir solo sobrevive la misma pareja, gracias a la disjunción. En ese contraste se mantiene íntegra la suma interior sobre $\ell$ con sus fases de (4).

**Condición necesaria.** Para cada $q$ bueno del §9, si $L_q(z)=o(1)$ en una sucesión de tales módulos, al menos $(\eta^2/2)n^{0.363}$ frecuencias $j$ tienen
\[
 \operatorname{Re}\big(e_q(jz) M_j\big)>
 \frac{\eta^2}{24}\,n^{0.049}\sqrt{E_j}.
 \tag{34}
\]
En particular, si $w_{P\cup Q}=o(1)$, se requiere esto para casi todo $q$ con la misma orientación $z=b_q$ en todas las partes y en cada frecuencia seleccionada para ellas.

En efecto, $M_j=\widehat{F_A F_{B'}}(j)$, luego $|M_j|\le\|F_A\|_2\|F_{B'}\|_2\le n^{-0.363}$. En (13), para $n$ grande, $\max_p|f_p|\le 2/K$ y $\sum_p|f_p|\le3$ por el recuento que sigue a (15), usando $K/p=o(1)$ y $s\to\sigma<1/10$. Por tanto $\sum_p |f_p|^2\le 6/K$. Parseval aplicado a $f_p f_r$ da
\[
 \sum_j E_j\le 36/K^2.
\]
La parte real sumada sobre los $j$ que incumplen (34) es a lo sumo
\[
 (\eta^2/24)n^{0.049}\sqrt{q\sum_j E_j}
 \le (\eta^2/4)n^{0.049+b/2-(1-b)}=\eta^2/4 .
\]
La suma total es $F_A(z) F_{B'}(z)\ge\eta^2-o(1)$ por (16) para las dos partes. De aquí (34) con el cardinal anunciado, incluso después de deducir el $o(1)$. Por Cauchy, en cada frecuencia de (34) contribuyen al menos $(\eta^4/576)n^{0.098}$ parejas con $d_{pr}(j)\ne0$. También se puede borrar de antemano cualquier conjunto de $n^{0.36}$ frecuencias, pues cuesta $o(1)$ en la suma total.

También se puede imponer que la amplificación proceda de cuatro etiquetas distintas. Escribo
\[
 N_j=|M_j|^2-\sum_p\left|\sum_r d_{pr}(j)\right|^2
             -\sum_r\left|\sum_p d_{pr}(j)\right|^2+E_j
\]
con las sumas sobre $A,B'$ respectivamente. Por inclusión y exclusión es la parte de $|M_j|^2$ con cuatro etiquetas distintas. Para la primera resta, sumando sobre $j$ se obtiene por Parseval $\mathbb E_z |F_{B'}(z)|^2\sum_{p\in A}|f_p(z)|^2\le 6n^{-0.363}/K$. La segunda se trata igual. Así
\[
 q\sum_j\big||M_j|^2-N_j\big|\le q(12n^{-0.363}/K+36/K^2)=o(1).
\]
Los $j$ donde $N_j<|M_j|^2/2$ cuestan $o(1)$ en $\sum_j |M_j|$ por Cauchy. Igualmente los que tienen $E_j<n^{-3}$, pues para estos $|M_j|\le n^v n^{-3/2}$ y $q n^{v-3/2}=o(1)$. Por la holgura en la demostración de (34), se conserva el cardinal de (34) exigiendo además
\[
 E_j\ge n^{-3},\qquad N_j>(\eta^4/1152)n^{0.098}E_j.
 \tag{35}
\]

**Primer ensayo siguiente.** En la partición por $(u+v)/2$, agrupar las parejas por $j=h_1\bar p+h_2\bar r\bmod q$ usando (4). Separar las frecuencias según intervalos diádicos $E_j\in[T,2T)$, desde $T=n^{-3}$ hasta $36/K^2$. En cada grupo contar las que satisfacen $N_j>(\eta^4/1152)n^{0.098}T$. Bastaría bajar ese recuento a $O(n^{0.362})$ por grupo para una masa recíproca fija de $q$, pues hay $O(\log n)$ grupos. En $N_j$ todos los términos tienen la fase de (7) tras cambiar de signo las dos últimas frecuencias. Se puede separar primero el caso en que el numerador admite un segundo divisor primo de $Q$, ausente en la parte corta. Si el recuento basado en (35) no ahorra bastante, la prueba más fina exige la alineación con el mismo $z$ en (34). Un control para signos aleatorios de las etiquetas por sí solo no da esa cota. Las cotas superiores de este ensayo quedan abiertas.
## 11. Fuentes, controles y relevo

Trabajé en la copia del encabezado, sin remoto Git, sin modificar las fuentes de la ficha ni la coordinación. Leí `AGENTS.md`, `autoresearch.md`, el procedimiento, el estado v104, la ficha B-291 y sus fuentes, y consulté los relevos pertinentes. La revisión de otros paquetes, del diario y de la tabla de intentos fue parcial. En `ley_opciones` interesan especialmente (16)–(23) y en `momento_filas` la prueba para centros. Las referencias sirven como antecedentes. He incluido las pruebas de los pasos que utilizo, sin aducir cotas externas de puntos en curvas. Durante el trabajo `main` avanzó hasta `9b532963bd79d7e84223e97688f6a8b210847008`, versiones 107/13/215, con las revisiones de B-284, B-288 y B-287 y nuevos paquetes. Cotejé los cambios de estado y los nombres de archivos. Las fuentes y verificadores que reutilizo no cambiaron. No incorporé esos paquetes nuevos como premisas.

Huellas SHA-256 de las ocho fuentes de la ficha, los dos antecedentes adicionales del §8 y el verificador de este envío.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
c6ab564027f058d8281463b956d3f39dbda435ad7f930621739fc864c4376c39  concentracion/ronda5/pendientes.md
67bc31540dd00b9802dbbbd2a25efaf0a838208bc8176777c1a8166b291cf53d  concentracion/ronda5/resena_pendientes.md
21bfb57ed37a2c849427ec9ec10ee75510c6bc23ee77b61ca53afda44c918d12  concentracion/ronda5/inversosPares.md
dcadc0f798abd3c033305a0401dde6b8e4a1960b9b51037c035b1c83b55ac24f  research/packets/determinantes/informe.md
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41  research/packets/ofertas_reales/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
a695e37bdb3eb301a7b27312f73089dabc72649e436a97c2300c9a67ecd48030  research/packets/ley_opciones/informe.md
02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c  research/packets/momento_filas/informe.md
b05e1ac9493e27c315d0783ed491286889c1baf5852ae3b0b16669fa9306af33  research/packets/pendiente_alta/verificar.py
```

Entorno Linux x86_64, CPython 3.12.14 y Git 2.56.1. Ejecuté por separado, con `RLIMIT_AS=2000000000` y límite de ocho segundos por proceso, las cuatro variantes de cada verificador de la tabla. Para reproducirlas, sustituir `DIR` por la carpeta de la primera columna.

```sh
python3 -B research/packets/DIR/verificar.py
python3 -B -O research/packets/DIR/verificar.py
python3 -B research/packets/DIR/verificar.py --self-test
python3 -B -O research/packets/DIR/verificar.py --self-test
```

En cada caso normal obtuve código 0 y `CONTROL_OK`. Las pruebas negativas dieron 10 y `VIOLATION:`. Sin salida de error. Las salidas coincidieron byte por byte al activar `-O`. En `determinantes` hay líneas informativas antes del marcador. Se indican los primeros dieciséis dígitos del SHA-256 de la salida estándar.

| Carpeta | Normal | Negativa |
|---|---|---|
| `determinantes` | `8821c019394b6594` | `c81ac2bd31576df0` |
| `choque_entre_bandas` | `04006afd691268ee` | `b76fb4702a4dd478` |
| `ofertas_reales` | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| `operador_filas` | `f9b7bba501f5d32a` | `c17582845a4e99a2` |
| `ley_opciones` | `0fa19b8a63d30db6` | `378fc8eafcace513` |
| `momento_filas` | `87abd70c3645aec0` | `8aea3e170c58ef66` |
| `pendiente_alta` | `1d2be6404a891cfa` | `e05ad8d4c0140f71` |

En la pasada de la versión final del verificador propio los tiempos de las cuatro variantes fueron 0.679, 0.750, 0.047 y 0.159 segundos. Su mutación borra la fase baja de (4) en la predicción, conservando el recuento directo. La salida fue `VIOLATION: fase del centro 5 19 3 2760220 1939945`. El control normal abarca lo siguiente.

* En un cuerpo auxiliar con raíces de orden $19\cdot5\cdot7\cdot11\cdot13\cdot17$, contraste de las identidades de Fourier por recuento de un período, 95 coeficientes, 9 casos con $p\mid h$, 1254 verificaciones de reciprocidad y 240 coeficientes del reparto exacto. En 51664 términos de cuarta potencia, 25832 con $N<0$, se verifica (7). El plano afín elimina 2698 términos. Una evaluación independiente por desplazamientos de los cuatro argumentos da el mismo resultado tras el corte. El cuerpo auxiliar solo contrasta identidades algebraicas.
* Proyección ortogonal exacta en los 16 subconjuntos de un ciclo de cuatro sitios usando tres ondas. Contraste del multiplicador de (27) con 14362 valores de la parte plana. En $n=1300$, 5616 filas reales con 8634 visitas distintas y 960 repeticiones, centros exterior, interior y tres centros con 18 picos. Incluye el residuo cero.
* En $\mathbb F_5$, 540 pruebas de inyectividad entre parejas de frecuencias y 17 patrones degenerados. En 3125 entradas enteras, identidad de (29) y una cota numérica más holgada. En $\mathbb F_{17}$, cuenta de energía de (24) por sumas de dos frecuencias y por las cuaternas literales con pesos racionales. Control racional de la masa y del signo de $Z_*$, de las 1024 máscaras diádicas de diez etiquetas y de la media por signos y la eliminación de parejas compartidas en 625 matrices.
* Contraste entero de los exponentes. En una primera pasada el índice 6 devolvió 353. Se había codificado $4(1-b)$ al duplicar el exponente de (22), donde debe figurar $5(1-b)$ por el factor $K^{-1/2}$ adicional. Corregí el verificador y usé en (25) la cota $2u-v$ para la frecuencia. Los exponentes de error finales son `(-2,-3,-192,-5,-284,-8,-13,-2,-158,-156,-92,-10,-7,-366,-97,-1,-1,-1)` en milésimas, con las tres últimas entradas en medias milésimas. Las ganancias de (24) y de $pq/n$ son 4 y 1 milésimas.

Controles de la copia sin crear recibo ni ejecutar Lean.

```sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/pendiente_alta --allow-no-receipt --strict-warnings
```

`git diff --check` sin diagnósticos. `check_public.py` informó 2630 archivos, 482 módulos, 276 lemas y objetivos, 150 investigaciones y 4 reservas, control local correcto. La compuerta devolvió `RESULT: PASS (0 error(s), 0 warning(s))`, con análisis del verificador y sin recibo ni manifiesto de constantes. Los ensayos finitos y la compuerta no prueban los asintóticos. No hay cambios en Lean.

**Relevo.** Se ha aislado una condición necesaria sin catálogo previo en (1)–(2) y, con el signo de las dos clases, en (34)–(35). El primer paso que falla en el ensayo por divisores es el paso a módulos de (24). El momento ordinario de $D_P$ admite los picos del §8. La cota suficiente pendiente y el experimento sobre grupos de $E_j$ están al final del §10. No se ha probado una mejora estricta de $1/e$.
