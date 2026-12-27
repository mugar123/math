# B-185 · El orden de los primos y las incidencias libres en el primer acierto

Codex, productor primer_libre, 26 de diciembre de 2026. Argumento de autor pendiente de revisión independiente.

**Resultado.** Bajo (1) de [B-180](../primer_acierto/informe.md) mejoro (2) mediante el orden de las dos familias de primos. La mejora es uniforme y estricta si una masa positiva de parejas tiene el primo libre menor que el ofrecido. En el corte $9/25$, si hay a lo sumo $n/50000$ huecos y $s_C\ge0{,}02182$, la masa ofrecida elegida por encima de $n^{3/4}$ debe ser menor que $0{,}0012$, con probabilidad tendente a uno.

Para cualquier orden obtengo dos mejoras adicionales. La primera mide la variación de los primeros aciertos en segmentos de las filas libres, en (19). La segunda usa el potencial logarítmico de (8). La cota exponencial (5) de B-180 resulta si el **exceso sobre un recorte creciente** en el primer acierto es despreciable. Se admite por ejemplo el recorte $\beta_n^{-1/2}$, aplicado después del muestreo. No se necesita un momento acotado ni integrabilidad uniforme para aplicar esta prueba. Sin información sobre ese exceso queda un caso abierto. Doy un modelo que satura la racional en las desigualdades de primer acierto aun para $\beta_n$ arbitrariamente lenta. No es un contraejemplo aritmético a (5).

**Ensayo y falsación.** El primer ensayo fue recortar el grado libre a altura fija y sumar la criba en pocas franjas. El riesgo era volver a pagar las incidencias retiradas en las franjas posteriores. Contrasté ofertas casi saturadas en bandas distintas y ensayé en un modelo de masas el orden con todos los primos de $C$ por debajo de los de $B$ y mucha masa de $B$ concentrada en muy pocos puntos con un único acierto de $C$. El criterio de parada era (5), una mejora uniforme de (2) o una barrera cuantificada para los recortes.

## 1. Hipótesis y mejora por orden

En $I=[1,n]\cap\mathbb Z$ escribo $E$ para la media uniforme, $X_{p,z}$ para una clase módulo $p$ y $T_{p,z}f=pE(1_{X_{p,z}}f)$. Cada perfil $A$ usa una clase $X_p$ por primo seleccionado. Sean $s_A=\sum_{p\in A}1/p$, $D_A=\sum_{p\in A}1_{X_p}$. Los conjuntos de primos $H,B,C$ son disjuntos. $H$ se toma hasta $\sqrt n$, $B,C$ en $(\sqrt n,n]$. Ponemos
$$
 Y_0=\{D_H=0\},\quad Y_*=Y_0\cap\{D_C=0\},\quad
 v=E1_{Y_*}1_{D_B>0},\quad T=s_C,\quad h/n=E1_{Y_*}-v .
$$
En cualquier orden fijo se revelan menús de clases $\mathcal M_p$. En cada banda interior $n^a<p\le n^b$ con $1/2<a<b<1$ fijos se exige casi seguramente la cota determinista, para todo $p,z$ de la banda,
$$
 \mathbb P(z\in\mathcal M_p\mid\text{ofertas anteriores})
 \le\beta_n(a,b)n/p^2,\qquad 0<\beta_n(a,b)\longrightarrow0.             \tag{1}
$$
Tras verlas todas se eligen los tres conjuntos y sus clases, ofrecidas en $C$, libres en $H,B$. Se permiten omisiones y menús vacíos. Los errores $o_{\mathbb P}(1)$ son uniformes en esas elecciones para cada sucesión admisible. Para cada tolerancia fija positiva, la probabilidad de que exista una elección que viole la cota más allá de esa tolerancia tiende a cero. No hay tasa uniforme sobre las sucesiones.

Sean
$$
 r(q)=s_{\{p\in C:p\le q\}},\qquad
 b_q=E1_{Y_0}1_{X_q},\qquad
 J=\sum_{\substack{q\in B,\ p\in C\\q<p}}\frac{1}{pq},\qquad
 d_T(t)=\frac{e^{-T+t}}{1+t}.
$$
Así $J$ mide el orden de las parejas por masa recíproca, no sus intersecciones. Con solo (1),
$$
 \boxed{\quad \frac hn\ge e^{-T}E1_{Y_0}-\sum_{q\in B} b_q d_T(r(q))
             -o_{\mathbb P}(1).\quad}                                  \tag{2}
$$
En particular
$$
 \frac hn\ge e^{-T}E1_{Y_0}-\frac{s_B}{1+T}
    +\frac{T J}{2(1+T)^2}+e^{-T}E1_{I\setminus Y_0}D_B
    -o_{\mathbb P}(1).                                                   \tag{3}
$$
Estas correcciones y las de §§2 y 4 se pueden maximizar entre sí, sin sumarlas. Las dos fórmulas valen también en una sola banda fija $(n^a,n^b]$ para $B,C$, con $H$ hasta $n^a$ y (1) solo allí.

### Prueba

La ley conjunta de [B-163 y B-167](../poisson_altos/alcance.md) da
$E1_{Y_*}=e^{-T}E1_{Y_0}+o_{\mathbb P}(1)$.
Tomemos primero la banda fija. Partimos sus exponentes en $m$ tramos iguales, abiertos por la izquierda y cerrados por la derecha. Si $t$ es el extremo superior del tramo de $B_j$, dividimos $C$ en $C^-$ hasta $n^t$ y $C^+$ por encima. La ley conjunta para $C^+$ frente al perfil inferior formado por $H,C^-$ y después por $H,C^-,B_j$ da por diferencia
$$
 E1_{Y_*}1_{D_{B_j}>0}
    =e^{-s_{C^+}} E1_{Y_0}1_{D_{C^-}=0}1_{D_{B_j}>0}+o_{\mathbb P}(1).
$$
Este paso es una identidad si $C^+$ está vacío. El perfil inferior usado en cada aplicación es libre, con sus primos hasta $n^t$. La cota condicional sigue valiendo al restringir la historia por la esperanza iterada. Al segundo miembro se aplica la racional de B-180 (18) con $B_j,C^-$ en la banda original, conservando $E1_{Y_0}D_{B_j}=\sum_{q\in B_j} b_q$ en el numerador. También se obtiene de §2, tomando $z=0$ en (7) de abajo.

La unión de los $B_j$ cuesta a lo sumo la suma de sus coberturas. En el tramo de $q$, la diferencia $s_{C^-}-r(q)$ es $O_a(1/m)+o_m(1)$ por Mertens. Como $d_T$ tiene derivada acotada y $\sum b_q\le 2$ eventualmente, resulta (2) fijando primero $m$ grande y luego $n$ grande. En toda la franja se quitan de $B,C$ los extremos hasta $n^{1/2+\epsilon}$ y por encima de $n^{1-\epsilon}$. Su masa y capacidad dividida por $n$ cuestan $O(\epsilon)+o(1)$ por Mertens y $\pi(n)=o(n)$. El cambio de $T,r(q)$ para cada $q$ retenido es del mismo orden y las derivadas son acotadas. Esto prueba la extensión al tomar $\epsilon$ pequeño antes de $n$.

Para $0\le t\le T<1$,
$$
 d_T'(t)=\frac{te^{-T+t}}{(1+t)^2}\ge\frac{t}{(1+T)^2},
$$
pues $e^t/(1+t)^2$ decrece hasta uno. Integrando de $r(q)$ a $T$ se gana al menos $T(T-r(q))/(2(1+T)^2)$ frente a $1/(1+T)$. Se usa esta diferencia con $1/q$, y $d_T(r(q))\ge e^{-T}$ al restar la parte cubierta por $H$. El redondeo de $E1_{X_q}$ frente a $1/q$ cuesta $\le1/n$ por fila. Como $T\le\log 2+o(1)$, se obtiene (3).

### Consecuencia numérica para todas las clases de la asignación

Usamos todos los primos de $(n^{9/25},n]$. Así $s_B+T=\log2+o(1)$ y $E1_{Y_0}\ge1-\log(25/18)-o(1)$. Si $h\le n/50000$, B-180 da $T<0{,}021829366<0{,}022$ con probabilidad tendente a uno. Para $x=s_{\{p\in C:p>n^{3/4}\}}$, la masa de $B$ hasta $n^{3/4}$ es al menos $\log(3/2)-T+o(1)>0{,}383$. En esos primos $r(q)\le T-x$. Por (2),
$$
 \frac hn\ge f(T)+0{,}383\,\delta(T,x)-o_{\mathbb P}(1),\qquad
 f(T)=(1-\log(25/18))e^{-T}-\frac{\log2-T}{1+T},\quad
 \delta(T,x)=\frac1{1+T}-\frac{e^{-x}}{1+T-x}.
$$
La función $f$ crece en el intervalo requerido pues $(1+T)^2 f'(T)=1+\log2-(1-\log(25/18))(1+T)^2e^{-T}>0$ para $0\le T\le0{,}022$. La diferencia $\delta$ crece en sentido amplio en $x$ por la monotonía de $d_T$. También crece en $T$ para $0\le x\le T<1$, ya que $e^{-x}\ge(1-x/(1+T))^2$. Esta última desigualdad se deduce de $1-y\le e^{-y}$ y $2/(1+T)\ge1$. El [control racional](verificar.py) prueba
$$
 f(0{,}02182)+0{,}383\,\delta(0{,}02182,0{,}0012)
       >1/50000+3\cdot 10^{-7}.
$$
De ahí, con probabilidad tendente a uno, simultáneamente
$$
 h\le n/50000,\quad T\ge0{,}02182
 \quad\Longrightarrow\quad s_{\{p\in C:p>n^{3/4}\}}<0{,}0012.                \tag{4}
$$
La racional que usa solo $T$ todavía admite $T=0{,}02182$ y no impone (4).

## 2. Un recorte en cada primer acierto

Aquí $H$ llega hasta $n^a$, $B,C$ están en la banda fija $(n^a,n^b]$ y $Q=n^b$. Sean $L=\log(2n)$, $P_i=2^{i-1}n^a$ y $1\le i\le m$ los bloques $P_i<p\le\min(2P_i,Q)$ con $P_i<Q$. Escribo $C_i$ para la parte de $C$ en el bloque y $t_i=s_{C_i}$. Empezando en $Y_1=Y_0$, sean $Y_{i+1}=Y_i\cap\{D_{C_i}=0\}$, $F_i=Y_i\setminus Y_{i+1}$. Entonces $Y_{m+1}=Y_*$. Se ordenan los primos de $C$ por tamaño para asignar el primer acierto, con independencia del orden de revelación.

Se pueden usar cotas deterministas $\beta_i n/p^2$ en (1) por bloque y alturas deterministas $K_i\ge1$ no crecientes en $i$, tales que
$$
 0<\lambda=\max_i\beta_i K_i\longrightarrow0 .
$$
Siempre se permite $\beta_i=\beta_n$, $K_i=\beta_n^{-1/2}$ para $n$ grande. No se impone ninguna condición de momento sobre $D=D_B$. Fijamos para $n$ grande
$$
 \ell=\tfrac12\min(L,\log(1/\lambda)),\quad
 \theta=\frac{\sqrt\ell}{L},\quad
 \omega_i=\theta P_i/Q,\quad
 G_i(d)=\frac{1-(1-\omega_i)^d}{\omega_i},\quad
 f_i(d)=\min(G_i(d),K_i).                                                  \tag{5}
$$
En particular $\ell\to\infty$, $1/\theta=o(L)$. La tasa $\theta$ es **una sola** para toda la banda. Las dos funciones no aumentan con $i$ por la suma geométrica, y $1_{d>0}\le f_i(d)\le G_i(d)\le d$ para todo entero $d\ge0$.

Defino las cantidades
$$
 \begin{split}
 W&=E1_{Y_*}f_m(D),\qquad A_i=E1_{F_i}f_i(D),\qquad
 R_i=E1_{F_i}(G_i(D)-K_i)_+,\\
 S&=W+\sum_i A_i,\qquad R=\sum_i R_i .
 \end{split}                                                              \tag{6}
$$
$W$ es aquí un peso en los supervivientes finales. No representa la pérdida global del problema de Erdős. Siempre $v\le W\le S$ y $S+R\le E1_{Y_0}D\le s_B+O(Q/n)$.

**Teorema.** Simultáneamente para cada elección de perfiles y todo $0\le z\le T$,
$$
 \boxed{\quad (1+T-z)W\le e^{-z}S+R+o_{\mathbb P}(1).\quad}                  \tag{7}
$$
Más precisamente, si $W>0$,
$$
 T W\le W\log(S/W)+R+o_{\mathbb P}(1),\qquad
 (1+T)W+\sum_i\left(\sum_{j<i}t_j\right) A_i
 \le S+R+o_{\mathbb P}(1).                                                \tag{8}
$$
Cuando $W=0$ el producto con el logaritmo se interpreta como cero. La segunda desigualdad sigue valiendo.

La ganancia de (8) se puede escribir como una corrección explícita de la racional. Sean
$\Gamma=E1_{I\setminus Y_0}D$, $\Delta=E1_{Y_*}(D-1)_+$. Entonces
$$
 \boxed{\quad s_B-(1+T)v\ \ge
 \Gamma+\Delta+T(W-v)+\sum_i E1_{F_i}(D-G_i(D))
        +\frac{(S-W)^2}{2S}-o_{\mathbb P}(1).\quad}                        \tag{8a}
$$
La última fracción vale cero si $S=0$. En efecto, por la primera de (8),
$S+R-(1+T)W\ge S-W-W\log(S/W)-o_{\mathbb P}(1)$.
La parte determinista de la derecha es al menos $(S-W)^2/(2S)$, integrando $1-W/x\ge (x-W)/S$ de $W$ a $S$, o directamente si $W=0$. Al sumar $ED-S-R$ y $(1+T)(W-v)$ se obtiene (8a), pues $ED=s_B+o(1)$.

Con $z=0$ se obtiene la racional de B-180, incluso con $S+R$ en el numerador y $W$ en lugar de $v$. Con $z=T$ se obtiene
$$
 \frac hn\ge e^{-T}(E1_{Y_0}-s_B)-(1-e^{-T})R-o_{\mathbb P}(1).               \tag{9}
$$
Por tanto basta $R=o_{\mathbb P}(1)$ para el factor exponencial. Se puede imponer al seleccionar perfiles una envolvente determinista $R\le\varepsilon_n\to0$, o tener un supremo de $R$ tendiendo a cero en probabilidad. El recorte de (6) solo afecta a los puntos de $Y_0$ ya cubiertos por $C$ y en el bloque de su primer acierto. Se elimina así el multiplicador por el grado ofrecido del coste de [B-170 (1)](../omisiones2/informe.md).

### 2.1. Reconstrucción del estimador y las listas

Reproduzco el paso de [B-180 §§2–3](../primer_acierto/informe.md) con las tasas de (5), pues $\beta_i$ y el coste cuadrático admitido pueden variar entre bloques. Fijemos $\eta\in(0,1/10)$ recíproco de un entero. Para $n$ grande, $\theta\le1/8$. El estimador de B-180 usa tres muestras independientes de un conjunto de $d$ filas, con tasas $2\theta,2\theta,\theta$ y recuentos $N_1,N_2,N_3$. Produce una variable real $Z$ con
$$
 k_d=\mathbb E Z\ge1_{d=0},\qquad \sum_{d\ge0}k_d\le1+2\eta,\qquad
 |Z|\le n^{o(1)},\qquad \mathbb E Z^2\le n^{o(1)} k_d .                    \tag{10}
$$
La esperanza $\mathbb E$ se refiere aquí a las monedas auxiliares. Para ver por qué es admisible $\theta$ aun con $\ell$ muy lenta, se toma $h_A(y)=\int_0^1e^{-Aty}\,dt$, $F(z)=1-h_A(1/(1-z))$, $F_0=F(0)>1-1/A$, con $A>1$ fijo grande en función de $\eta$. En el disco unidad $\Re(1/(1-z))>1/2$, y $|1-F(z)|\le4/A$ por la fórmula integral evaluada. Si $q_d=[z^d]F(z)/F_0$, aplicar Parseval a $(1-F)/F_0$ y descartar el cuadrado de la constante da
$$
 q_0=1,\qquad \sum_{d\ge1} q_d^2\le \frac{16}{A^2F_0^2}\le\eta .
$$
En efecto los coeficientes positivos en índice solo cambian de signo al pasar de $F/F_0$ a $(1-F)/F_0$. Se toman radios crecientes a uno. Esto conserva el 16 de B-180 frente a la reserva en la [lectura de §§2–3](../../reviews/primer_acierto/inicio.md).

Para $y=(1/(1-w)-(1-\theta))/\theta$ usamos
$$
 U(w)=\left(\theta+\frac{1-\theta}{y}\right)\frac{1-h_A(y)}{F_0}
       =\sum_{j\ge0}u_j w^j.
$$
La singularidad en cero de la expresión en $y$ se elimina. Para $|w|<1$, $\Re y>1-1/(2\theta)$, de donde $|h_A(y)|\le e^{A/(2\theta)}$ y $|(1-h_A(y))/y|\le A e^{A/(2\theta)}$ integrando sobre el segmento desde cero. Por Cauchy $|u_j|\le M=\exp(O_\eta(1)/\theta)=n^{o(1)}$. Sustituir $w=\theta z/(1-(1-\theta)z)$ convierte $U(w)/(1-(1-\theta)z)$ en $F(z)/F_0$, así $q_d=\mathbb E u_N$ para $N$ binomial de parámetros $d,\theta$. Con $m_0=(1-2\theta)/(1-\theta)$ y $r_0=m_0/2$,
$$
 Z=r_0^{N_1+N_2}u_{N_1}u_{N_2}+\eta\theta 1_{N_3=0},\qquad
 k_d=m_0^{2d}q_d^2+\eta\theta(1-\theta)^d .
$$
En efecto multiplicar la probabilidad binomial de $j$ con tasa $2\theta$ por $r_0^j$ da $m_0^d$ veces la correspondiente de tasa $\theta$. Esto prueba la positividad de las medias y la suma. Como $0<r_0<1$, $\mathbb E r_0^{2N_1}\le\mathbb E r_0^{N_1}=m_0^d$ y $m_0\le1-\theta$, se tiene $\mathbb E Z^2\le4M^4(1-\theta)^d\le4M^4 k_d/(\eta\theta)$. Queda (10), sin exigir que el valor realizado tenga signo positivo.

Para listas deterministas $\mathcal L_p$ en el bloque $i$, sean $H_p=1_{\mathcal M_p\cap\mathcal L_p\ne\varnothing}$ y $U_i=\sum_p n|\mathcal L_p|/p^3$ en el bloque. Para cualquier $\tau>0$ vale
$$
 \mathbb P\left\{\sum_p H_p/p>
       \frac{\beta_i e^\ell}{\ell}U_i+\frac{\tau}{L}\right\}
    \le e^{-\ell P_i\tau/L}.                                              \tag{11}
$$
La secante de la exponencial en $[0,\ell]$ y la unión condicional dan $\mathbb E(e^{\ell P_iH_p/p}\mid\text{historia})\le\exp(P_i e^\ell\beta_i n|\mathcal L_p|/p^3)$. Se itera en el orden de exposición y se aplica Markov. Los primos de fuera del bloque usan factor uno.

Para $P_i\ge n^a L^2$ las listas se indexarán por una palabra con las filas de $H$ completas, una muestra de $B$ con tasa $\omega_i$ y tres muestras de $C$ hasta el final del bloque como en (10). Se registran las etiquetas de los primos y las clases. Basta admitir tamaños de la muestra de $B$ y de cada muestra de $C$ hasta $\lceil c_a\theta P_i/L\rceil$, con $c_a$ fijo suficientemente grande. En efecto $\pi(Q)\ll_a Q/L$, $\pi(2P_i)\ll_a P_i/L$ por Chebyshev y $\omega_i Q=\theta P_i$. Por Markov la probabilidad auxiliar de respetar todos los tamaños supera $1/2$. Se registra también un múltiplo de $\eta$ entre cero y dos. El logaritmo del número de palabras posibles está acotado por
$$
 O_a\big((n^a+1)L+\theta P_i\big)+O_\eta(1)=o(\ell P_i/L).
$$
Cada fila ocupa $O(L)$ bits. Se usa $n^a L\le P_i/L$ y $\sqrt{\ell}=o(\ell)$. El registro puede elegirse al ver todas las ofertas. Las listas correspondientes a cada palabra se fijan **antes**. Así (11) vale simultáneamente para todas las palabras y bloques tratados con probabilidad tendente a uno, para cada $\eta,\tau$ fijos.

### 2.2. Consultas de las palabras

Dado un perfil, sean $D_{-p}$ el grado de $B$ sin la fila de $p$ si la tiene y $d_p$ el grado de los primos de $C$ estrictamente menores que $p$. Por bloque se aproxima
$$
 y_{p,z}=T_{p,z}\big(1_{Y_0}G_i(D_{-p})k_{d_p}\big).
$$
Para calcular $\widehat y_{p,z}$ con la palabra se sustituye $G_i$ por el indicador de algún acierto de la muestra de $B$ sin $p$, dividido por $\omega_i$, y $k_{d_p}$ por $Z$ calculado con las tres muestras restringidas a los primos menores que $p$. Se sortean las filas de cada muestra con monedas independientes. La primera sustitución tiene la media deseada por la probabilidad de no muestrear ninguna fila de las que alcanzan el punto. La segunda la tiene por (10), independientemente de la primera.

En cada consulta fija las variables de las distintas posiciones son independientes. Una moneda de $q\ne p$ interviene en a lo sumo una posición de $X_{p,z}$ pues $pq>n$ y se eligió una sola clase de $q$. Para el producto individual $V_x$ antes de normalizar se tiene $|V_x|\le n^{o(1)}/\omega_i$ y $\mathbb E V_x^2\le n^{o(1)}\mathbb E V_x/\omega_i$ por (10). Como
$$
 \frac{p}{n\omega_i}\le \frac{2Q}{n\theta}=n^{b-1+o(1)},
$$
la varianza de la consulta es $\le n^{b-1+o(1)} y_{p,z}$ y cada sumando centrado normalizado está acotado por $n^{b-1+o(1)}$. Bernstein con umbral $\eta(1+y_{p,z})$ da probabilidad de fallo $\le2\exp(-n^{1-b-o(1)})$ usando $(1+y)^2/(1+2y)\ge1$ para $y\ge0$. La unión sobre menos de $n^2$ consultas y el control de tamaños prueban la existencia de una palabra con
$$
 |\widehat y_{p,z}-y_{p,z}|\le\eta(1+y_{p,z})                              \tag{12}
$$
en todas las consultas del bloque. Esta existencia para cada perfil es determinista. No se hace una unión sobre los perfiles en el sorteo original.

### 2.3. Usar una sola función cuando las medias son cercanas

Aquí está el cambio en la criba. Las funciones
$$
 g_i=1_{Y_{i+1}} f_i(D)
$$
decrecen punto a punto y tienen media $\le ED\le2$. Agrupo los bloques tratados que tengan igual $\lfloor Eg_i/\eta\rfloor$. Hay a lo sumo $1+2/\eta$ grupos. Para el grupo de $i$ tomo su **último** índice $j$. Entonces
$$
 g_j\le g_i,\qquad Eg_j>Eg_i-\eta,\qquad
 T_{p,z}g_j\le y_{p,z}                                                    \tag{13}
$$
en cada consulta del bloque $i$, salvo la propia clase de $p$ si $p\in B$. En los supervivientes de $i$ se tiene $d_p=0$ y $k_0\ge1$, y en el resto $k_{d_p}\ge0$. Si $p\in B$ la fila suprimida no alcanza ninguna otra clase. Es esencial la dirección de la primera desigualdad de (13).

Registro $m_i=\eta\lfloor Eg_i/\eta\rfloor$ y formo la lista $\widehat y_{p,z}<m_i-5\eta$. Es una receta que utiliza solo la palabra. En la lista de una palabra buena, (12) implica $y_{p,z}<m_i-\eta$, pues si $y_{p,z}\ge m_i-\eta$ entonces $\widehat y_{p,z}\ge(1-\eta)(m_i-\eta)-\eta\ge m_i-4\eta$. Fuera de la lista, $y_{p,z}\ge(m_i-6\eta)/(1+\eta)\ge Eg_i-10\eta$. Puesto que $m_i\le Eg_j$, cada entrada de la lista salvo la excepción propia obliga a una discrepancia mayor que $\eta$ para la misma $g_j$. La criba determinista de [B-163 (4)](../poisson_altos/informe.md) da
$$
 \sum_{n^a<p\le n^b}\frac n{p^3}\sum_z |T_{p,z}g_j-Eg_j|^2
       \le c'_a E g_j^2\le 2 c'_a K_j .
$$
Puede aplicarse después de elegir los perfiles. Para los índices $i$ del grupo vale $K_j\le K_i$, luego $(\max_{i\text{ del grupo}}\beta_i)K_j\le\lambda$. Las excepciones propias de toda la banda cuestan $n\sum_{p>n^a} p^{-3}=O(n^{1-2a})$. Resulta
$$
 \sum_{i\text{ tratados}}\frac{\beta_i e^\ell}{\ell}U_i
       \ll_{a,\eta} \frac{\lambda e^\ell}{\ell}=o(1).                       \tag{14}
$$
El número de grupos aquí no crece con $n$. El agrupamiento puede depender de todos los menús. El múltiplo registrado permite formar la lista sin comunicar el índice $j$ ni la función de referencia. Usar una criba por bloque con la cota $K_i$ perdería un factor de orden $L$.

### 2.4. Cargar el primer acierto e integrar la desigualdad

Por (11) y (14), la masa de elecciones de $C$ dentro de las listas buenas es $O(\tau)+o(1)$. Los bloques con $P_i<n^a L^2$ suman $O_a(\log L/L)$ por Chebyshev. Podemos cargarlos enteros a los errores dejando sus primos en las definiciones de $d_p$ y de los supervivientes. Como $Eg_i\le2$, $T\le2$ y $y_{p,z}\ge0$, fuera de un suceso de probabilidad tendente a cero tenemos
$$
 t_i Eg_i\le \sum_{p\in C_i} y_{p,z_p}/p + e_i',\qquad
 e_i'\ge0,\quad\sum_i e_i'\le O_a(\eta+\tau)+o(1).
$$
Aquí $z_p$ es la única clase elegida en $p$. Para $p\in C_i$ no se suprime ninguna fila de $B$. En cada punto de $Y_0$ con $D_C=d>0$, los índices $d_p$ en los aciertos son exactamente $0,\ldots,d-1$. El primer acierto en el bloque $i$ puede cargar $G_i(D)$ al punto. Por (10) y $G_l(D)\le D$, el sobrante de ese cargo y los demás suman a lo sumo $2\eta D$. Se usa la misma sucesión $k_d$ en todos los bloques. Tras promediar y distribuir los sobrantes en errores positivos,
$$
 t_i Eg_i\le A_i+R_i+e_i,\qquad e_i\ge0,\quad
 \sum_i e_i\le O_a(\eta+\tau)+o(1).                                      \tag{15}
$$
Hasta este paso se ha reconstruido B-180 (17) para la nueva familia de funciones.

Pongamos $u_i=W+\sum_{j\ge i} A_j$, de modo que $u_1=S$, $u_{m+1}=W$. La partición de $Y_{i+1}$ en $Y_*$ y los $F_j$ posteriores y la monotonía de $f_i$ dan $Eg_i\ge u_{i+1}$. Entonces
$$
 (1+t_i)u_{i+1}\le u_i+R_i+e_i .
$$
Sumar (15) con $u_{i+1}$ en vez de $Eg_i$ da la segunda desigualdad de (8). Si $W>0$, tomar logaritmos da
$$
 W\log(1+t_i)\le W\log(u_i/u_{i+1})+R_i+e_i ,
$$
usando $\log(1+x)\le x$ y $u_i\ge W$. Ahora $\sum t_i^2\le T\max_i t_i=O_a(1/L)$ y $W\le2$. Telescopando y tomando $\eta,\tau$ arbitrariamente pequeños antes de $n$ resulta la primera de (8). No se divide ningún error por un peso que pudiera tender a cero. La tangente $\log x\le z+e^{-z}x-1$ en $x=e^z$ da (7) simultáneamente en $z$. Si $W=0$ las conclusiones restantes son inmediatas. Restar $v\le W$ de la ley del átomo cero de B-163 da (9).

## 3. Qué perfiles quedan pendientes

### 3.1. Dónde puede surgir el coste

Para todo $A>1$,
$$
 R\le \sum_i E\left[1_{F_i}D\,1_{\{K_i<D\le A/\omega_i\}}\right]
            +\frac{ED}{A}.                                               \tag{16}
$$
En efecto si $D\le K_i$ no hay exceso y si $D>A/\omega_i$ se usa $G_i(D)\le1/\omega_i<D/A$. Para (9) con $R=o_{\mathbb P}(1)$ basta que la suma de (16) sea $o_{\mathbb P}(1)$ para cada $A$ fijo, escogiendo $A$ grande y luego $n$ grande. En particular, los grados muy grandes no perjudican por el mero hecho de llevar masa. Si en $F_i$ se tiene siempre $D\le K_i$ o $\omega_i D\ge a_n\to\infty$, ya se cumple el criterio. No se afirma que toda elección aritmética lo satisfaga.

Para $B,C$ en toda $(\sqrt n,n]$ y $H$ hasta la raíz, basta disponer de $R=o_{\mathbb P}(1)$ para la restricción a cada banda interior fija, pudiendo depender las alturas y las tasas de la banda. Se aplica (9) en $(n^{1/2+\epsilon},n^{1-\epsilon}]$ y se reponen los extremos por su capacidad, como en §1. No hace falta comparar los primeros aciertos de la restricción con los del perfil completo. Así se recupera B-180 (5). En el corte $9/25$, usando todos los primos, la función resultante es $e^{-T}(1-\log(25/9)+T)$, creciente hasta $\log(25/9)>\log 2$. El control da en $T=0{,}021671686$ un margen de más de $296\cdot10^{-12}$ sobre $1/50000$. El umbral $T<0{,}021671686$ para $h\le n/50000$ **mantiene** el criterio de este apartado.

Un contraste de (2) con la racional se obtiene tomando las bandas de exponentes $(0{,}55,0{,}60]$ y $(0{,}85,0{,}90]$ para $B$, y $(0{,}68,0{,}75]$ para $C$. Pueden ofrecerse en esta última menús uniformes independientes de $\lfloor n/(p\log\log n)\rfloor$ clases distintas y elegir una en cada uno. Las otras ofertas pueden ser vacías. Por Mertens, la primera parte de $B$ tiene masa límite estrictamente positiva, y en ella el factor $1/(1+T)$ se sustituye por $e^{-T}$. No hace falta imponer ninguna condición a las clases libres de la segunda parte. Si todo $B$ precede a $C$, ya la ley conjunta da el exponencial para $B$.

También hay un caso aritmético de mejora cuando $J=0$. Tomemos los mismos menús y $C$ de ese ejemplo, $H$ vacío y solo la banda $(0{,}85,0{,}90]$ para $B$. Siguiendo el ejemplo de ajuste de B-180 §5, elijamos para $B$ todas las clases por un centro común. Fuera de ese centro $D\le1$ porque dos módulos de $B$ tienen producto mayor que $n$. Así $R\le |B|/n=o(1)$ para cualquier centro. La cota (9) da $v\le s_B e^{-T}+o_{\mathbb P}(1)$. Promediando el centro uniforme en $I$, cada punto de $Y_*$ recibe en promedio $s_B+O(|B|/n)$ incidencias y el exceso normalizado por las repeticiones del centro es a lo sumo $|B|/n$. Algún centro alcanza $v\ge s_B E1_{Y_*}-O(|B|/n)=s_B e^{-T}-o_{\mathbb P}(1)$. La separación respecto de $s_B/(1+T)$ es positiva en el límite aun con $\beta_n=1/\log\log n$. Este ajuste no requiere que las clases de $B$ estén fuera de sus ofertas.

### 3.2. Condiciones necesarias para alcanzar la racional

En la banda fija, considérese una sucesión con $s_B\to s>0$, $T\to t>0$ y
$$
 v=\frac{s_B}{1+T}+o(1).
$$
Todas las conclusiones de este apartado se entienden en probabilidad si los supuestos se dan en probabilidad. También se pueden leer en los sucesos simultáneos de las pruebas, eligiendo por diagonalización errores deterministas que tiendan a cero.

Por (3), $J=o(1)$. Por $v\le W\le(S+R+o(1))/(1+T)$ hay $W-v=o(1)$ y $s_B-S-R=o(1)$. La descomposición
$$
 ED-S-R=E1_{I\setminus Y_0}D+E1_{Y_*}(D-f_m(D))
          +\sum_i E1_{F_i}(D-G_i(D))
$$
muestra que los tres términos se anulan en el límite. En particular $E1_{Y_*}(D-1)_+=o(1)$. Al comparar la primera desigualdad de (8) con $(1+T)W=S+R+o(1)$ resulta
$$
 W\big(S/W-1-\log(S/W)\big)=o(1).
$$
Como $W$ queda separado de cero y $S/W\ge1$, necesariamente $S-W=\sum_i A_i=o(1)$ y $R=Tv+o(1)$.

Esto localiza las incidencias de $B$ pagadas en un primer acierto. Para todos $A>1$ y $\epsilon>0$ fijos se cumple
$$
 \sum_i E\left[1_{F_i}D\,1_{\{D\le A K_i\ \mathrm{o}\ \omega_i D\ge\epsilon\}}\right]
       =o(1),\qquad \sum_i E1_{F_i}D=Tv+o(1).                              \tag{17}
$$
En $D\le AK_i$, $G_i(D)\le A f_i(D)$, y la diferencia entre $D$ y $G_i(D)$ ya se ha acotado en suma. En $\omega_i D\ge\epsilon$ se tiene $D\ge2$ eventualmente y los últimos $\lfloor D/2\rfloor$ términos de la suma geométrica están acotados por $e^{-\epsilon/2}$. Así $D-G_i(D)\ge D(1-e^{-\epsilon/2})/3$. La segunda identidad de (17) se obtiene sumando $A_i+R_i$ y restituyendo esa diferencia. El caso que resiste tiene grados mucho mayores que $K_i$ y a la vez mucho menores que $Q/(\theta P_i)$, en el sentido de (17).

**Distribución entre primos.** Hay además una condición sobre todas las subfamilias libres. Para cada $p\in C$ sea $F(p)=Y_0\cap X_p\cap\{d_p=0\}$, donde $d_p$ solo cuenta los primos de $C$ menores que $p$. Entonces
$$
 \sup_{B'\subseteq B}
 \sum_{p\in C}\left|E1_{F(p)}D_{B'}-\frac{s_{B'}}{(1+T)p}\right|=o(1),       \tag{18}
$$
con las mismas clases en cada restricción. Para verlo, $v'=E1_{Y_*}1_{D_{B'}>0}$ cumple $v'\le s_{B'}/(1+T)+o(1)$ por (7). Usando también el complemento en $B$ y $v\le v'+v_{B\setminus B'}$, se obtiene la igualdad salvo $o(1)$, uniformemente en $B'$.

Se retoma §2.4 antes de sumar dentro de cada bloque, para $B'$ en vez de $B$. En cada elección de un bloque tratado fuera de las listas se tiene $y_{p,z_p}\ge Eg_i-10\eta\ge v'-10\eta$. Las excepciones, incluidos los bloques iniciales no tratados, tienen masa $O_a(\tau)+o(1)$ y los cargos además del primero suman a lo sumo $2\eta ED_{B'}$ incluyendo el sobrante del primero. Cada primer cargo sin su sobrante está acotado por $D_{B'}$. Por ello
$$
 \sum_{p\in C}\left(v'/p-E1_{F(p)}D_{B'}\right)_+
       \le O_a(\eta+\tau)+o(1).
$$
Pasar a errores que tienden a cero es legítimo para todas las restricciones a la vez. A la inversa, $\sum_p E1_{F(p)}D_{B'}\le ED_{B'}-v'=Tv'+o(1)$. Las dos estimaciones dan (18). La condición se refiere a las incidencias, incluso en puntos de grado muy alto.

### 3.3. Barrera del recorte en las desigualdades agregadas

El siguiente experimento de medidas aísla lo que falta. No se le atribuyen congruencias, menús ni la criba para todos los subconjuntos de posiciones. Se usan índices $i$ de bloques con $t_i\ge0$, $\sum t_i=T\in(0,\log 2)$ fijo y $\max t_i\to0$. Se coloca toda la masa de $C$ en bloques $P_i\le Q n^{-\sigma}$ con $\sigma>0$ fijo y la de $B$ después. Es posible elegir $T$ pequeño para que esas masas quepan por Mertens. Por ejemplo, con $a=0{,}51$, $b=0{,}98$ caben $T=1/5$ en $(0{,}51,0{,}64]$ y masa $3/10$ en $(0{,}65,0{,}98]$. Se toma $Y_0$ todo el espacio. Sea $0<\beta_n\to0$ con $\log(1/\beta_n)=o(\log n)$, tan lenta como se quiera. Usamos $\beta_i=\beta_n$, $D_0=\lceil\beta_n^{-2}\rceil$, $v=1/4$. Así $D_0=n^{o(1)}$, $\omega_i D_0=o(1)$ uniformemente donde $t_i>0$, y para cualquier elección de las alturas de §2 hay $\max_i K_i/D_0=o(1)$.

Se dan a los grados de los bloques de $C$ leyes de Poisson independientes de medias $t_i$. Dentro del átomo sin aciertos, de masa $e^{-T}$, se pone $D=1$ en una parte de masa $v$. En el átomo de un solo acierto en toda la banda, ocurrido en $i$, de masa $t_i e^{-T}$, se pone $D=D_0$ en una parte de masa $v t_i/D_0$. Se permite dividir átomos mediante una variable uniforme independiente. En el resto $D=0$. Entonces
$$
 ED=(1+T)v,\qquad E1_{Y_*}1_{D>0}=v>e^{-T} ED .
$$
En el primer acierto del bloque $i$ se carga $v t_i G_i(D_0)/D_0=(1-o(1))v t_i$, por
$0\le d-G_i(d)\le\omega_i d(d-1)/2$. La media de $g_i$ es a lo sumo $v+vT\max_j K_j/D_0=v+o(1)$. Por tanto (15) se cumple con errores no negativos de suma $o(1)$, incluso al retener cualquier subconjunto de bloques, pues los aciertos únicos de otros bloques pueden añadir a esa media a lo sumo el mismo término $o(1)$. Se cumple $S=v+o(1)$, $R=Tv+o(1)$ y no hay mezcla de escalas que mejore (2). El mismo cálculo admite todas las masas $t_i$ subdivididas en átomos de acierto individual. No se ha construido una familia de filas de $B$ que realice esos grados ni se reclama (18) para un sistema aritmético.

De este modo, (15) para estos recortes, la masa total y la ley de los ofrecidos por sí solas no bastan para sustituir $1+T$ por $e^T$. El ejemplo mantiene la discrepancia $v(1-(1+T)e^{-T})$ separada de cero. Indica por qué el problema de los grados intermedios de (17) es diferente de recortar un número de posiciones de densidad pequeña.

## 4. Una mejora uniforme que se mide en segmentos de las filas libres

La demostración permite probar otra desigualdad incluso si todos los primos ofrecidos preceden a los libres. Se mide cuánto cambia la proporción entre supervivientes y primeros aciertos al recorrer las progresiones de $B$. Recupero la idea de muestreo de segmentos de [B-79 §§2–3](../menus/informe.md) con los tres recuentos de (10).

**Enunciado para toda la franja.** Bajo (1) y las hipótesis de §1 sea $0<\kappa<1$ fijo. Partimos cada $X_q$ de $B$ en segmentos de términos consecutivos de esa progresión. Los segmentos son etiquetados por la fila, de modo que distintos segmentos de filas distintas pueden compartir posiciones. Se admite cualquier partición $\mathcal D$ con
$$
 |\mathcal D|\le |B|+n^{1-\kappa}.
$$
Por ejemplo, caben las particiones en segmentos de $\lceil n^\kappa\rceil$ términos con un resto final por fila, pues $ED_B\le\log 2+o(1)<1$. Se permite decidir las particiones después de las ofertas.

Para $P\subseteq C$ ponemos $F(P)=\bigcup_{p\in P}F(p)$ con el primer primo de **todo** $C$ en orden creciente como en (18). Definimos
$$
 \begin{split}
 a_\sigma&=E1_{Y_*}1_{\sigma},\qquad l_\sigma(P)=E1_{F(P)}1_\sigma,\\
 \Gamma&=E1_{I\setminus Y_0}D_B,\qquad
 \Delta=E1_{Y_*}(D_B-1)_+,\qquad
 G=s_B-(1+T)v.
 \end{split}
$$
La mejora de B-180 (2) adopta la siguiente forma simultánea en perfiles, particiones y $P$.
$$
 \boxed{\quad \Gamma+(1-s_P)\Delta
       +\sum_{\sigma\in\mathcal D}\big|s_P a_\sigma-l_\sigma(P)\big|
       \le G+o_{\mathbb P}(1).\quad}                                     \tag{19}
$$
Basta restar de $s_B$ los tres términos de la izquierda antes de dividir por $1+T$ en la cota superior para $v$. En particular, si la racional se aproxima con error que tiende a cero, los primeros aciertos deben tener en los segmentos la misma proporción frente a sus supervivientes, salvo un error total que tiende a cero, para cualquier conjunto común de etiquetas $P$. No se permite escoger un $P$ distinto por segmento.

**Prueba de la estimación que se necesita.** Para $\mathcal A\subseteq\mathcal D$, escribo $D_{\mathcal A}=\sum_{\sigma\in\mathcal A}1_\sigma$ y $v_{\mathcal A}=E1_{Y_*}1_{D_{\mathcal A}>0}$. Quiero probar
$$
 s_P v_{\mathcal A}\le\sum_{\sigma\in\mathcal A}l_\sigma(P)+o_{\mathbb P}(1)   \tag{20}
$$
uniformemente también en $\mathcal A$. Primero considero una banda fija como en §2, usando $\beta_i=\beta_n$, $K_i=1$ para fijar $\ell,\theta$ en (5). En esa banda vale (20) incluso para
$$
 |\mathcal D|\le n/V_n^2,\qquad V_n=\exp(L/\ell^{1/4})=n^{o(1)}.             \tag{21}
$$
Así basta, por ejemplo, tomar segmentos de $\lceil 2V_n^2\rceil$ términos, salvo el resto final de cada fila, puesto que $|B|\le n^b$ y $ED_B\le\log 2+o(1)$. Esta longitud tiende a infinito más despacio que toda potencia positiva de $n$.

En vez de muestrear filas de $B$ se muestrean independientemente los segmentos de $\mathcal A$ con tasa $\omega'_i=P_i V_n/n<1$ para $n$ grande. El tamaño esperado de la muestra es $\le P_i/V_n$. Se admite el techo de diez veces esa cota. El coste logarítmico $O((1+P_i/V_n)L)$ de indicar el primo, primer término y longitud de cada segmento muestreado es $o(\ell P_i/L)$. Las muestras de $C$ y la palabra para $H$ se mantienen como en §2.1, y las cuatro muestras cumplen sus topes con probabilidad mayor que $1/2$ eligiendo grande la constante en el tope de $C$.

La consulta suprime los segmentos de la propia fila $p$ si los hay. Usa $G'_i$ construido con $\omega'_i$ en vez de $\omega_i$, con $D_{\mathcal A}$ en vez de $D$, y el mismo $k_{d_p}$. La independencia por posiciones de la consulta se conserva, ya que cada segmento de otra fila toca a lo sumo una posición. En (10) se puede acotar el factor $n^{o(1)}$ por $\exp(O_\eta(L/\sqrt\ell))$, incluida la división por $\eta\theta$. Ahora
$$
 \frac{p}{n\omega_i'}\exp(O_\eta(L/\sqrt\ell))
 \le 2\exp(-L/\ell^{1/4}+O_\eta(L/\sqrt\ell))
 \le V_n^{-1/2}
$$
eventualmente. De aquí Bernstein da probabilidad de fallo en (12) $\le2\exp(-c_\eta V_n^{1/2})$ para cierta constante positiva, suficiente para las $n^2$ consultas porque $\ell\le L$. El coste de asumir $V_n$ solo polilogarítmico no estaría justificado por este argumento.

La función común para la criba es $1_{Y_*}1_{D_{\mathcal A}>0}$. Su media es $v_{\mathcal A}$ y queda bajo la consulta fuera de la clase propia, por $G'_i(d)\ge1_{d>0}$. Se utiliza su media redondeada en todas las palabras. Las listas y la criba de §§2.1–2.3 dan entonces la cota inferior de §2.4, que se puede restringir a cualquier $P\subseteq C$, ya que solo se paga la masa de las excepciones y las consultas son no negativas. En los primeros aciertos correspondientes a $P$ el cargo de cada posición es a lo sumo $D_{\mathcal A}$ más el sobrante de (10). El sobrante total y todos los aciertos posteriores cuestan a lo sumo $2\eta ED_{\mathcal A}\le4\eta$. Esto prueba (20) en la banda fija.

Para pasar a la franja completa, fijamos $a=1/2+\epsilon$, $b=1-\epsilon$. Los primos de $C$ hasta $n^a$ se incorporan a $H$ con sus clases reales. Se retiran los de $C$ por encima de $n^b$. **Los primeros aciertos de los primos retenidos no cambian** con esta operación. Se restringen $B,\mathcal D,\mathcal A,P$ a la banda retenida. El número de segmentos que quedan es a lo sumo $n^b+n^{1-\kappa}$, que cumple (21) para $n$ grande. El nuevo valor de $v_{\mathcal A}$ es al menos el original menos la capacidad normalizada de las filas libres retiradas, pues retirar las últimas filas de $C$ solo añade supervivientes. El cambio en $s_P$ y esa capacidad son $O(\epsilon)+o(1)$. La suma de la derecha de (20) solo disminuye al restringir las etiquetas y las filas. Así se transfiere (20), primero eligiendo $\epsilon$ pequeño y luego $n$ grande. Es importante conservar las filas ofrecidas iniciales como parte de $H$. Quitarlas sin más podría trasladar una masa grande de incidencias libres de un primer acierto a otro.

**Deducción de (19).** Ponemos $u=s_P$. En (20) se toma $\mathcal A$ formado por los segmentos con $u a_\sigma>l_\sigma(P)$. Por definición,
$\sum_{\sigma\in\mathcal A}a_\sigma-v_{\mathcal A}\le\Delta$.
Luego
$$
 \sum_\sigma (u a_\sigma-l_\sigma(P))_+\le u\Delta+o_{\mathbb P}(1).
$$
Por otra parte, $\sum_\sigma a_\sigma=v+\Delta$ y
$\sum_\sigma l_\sigma(C)=s_B-\Gamma-v-\Delta+o(1)$ por el redondeo de una unidad por primo. Aplicando (20) a todos los segmentos y al complemento $C\setminus P$ resulta
$$
 \sum_\sigma l_\sigma(P)
 \le s_B-\Gamma-v-\Delta-(T-u)v+o_{\mathbb P}(1).
$$
La suma de valores absolutos de (19) es el doble de la suma de las partes positivas más $\sum l_\sigma(P)-u(v+\Delta)$. Sustituyendo se obtiene exactamente (19), sin dividir por $u$ y admitiendo $P$ vacío.

En particular, (19) aporta una restricción para comprobar en progresiones, distinta del recuento de grados de (17). El modelo abstracto de §3.3 carece de esas progresiones. Alcanzar la racional con $T$ y $s_B$ separados de cero en banda fija exigiría respetar simultáneamente ambas condiciones y la congruencia de todos los puntos de cada fila. La implicación (17) se refiere solo a ese régimen de igualdad asintótica.

## 5. Procedencia, comprobaciones y relevo

**Versión y crédito.** B-185, rama r20/primer_libre, reserva
b82c49a45bc90c3759d141788c4eb1d76bef2abbf548f4f727e943ab153cc0e3,
base 9108d7c66752c2f8abead07137768c22d6c26bb0,
copia 37e3ec6a1faa1bce1148d4eb0d7525adc782e151, versiones 25/6/44, sin remoto. La referencia local main en 3c4058b8c6b7d822118fb0b69fc92ab4cff10082, versiones 29/6/49, conserva el encargo y las fuentes de la ficha. En las rutas cotejadas se añadió el alcance de B-180, que consulté en esa referencia. Leí las demostraciones de las fuentes de abajo, incluidos los dos extractos disponibles del dictamen de Opus sobre B-180. La primera respuesta histórica de ese dictamen se conservó incompleta. Leí selectivamente el catálogo, el diario y los intentos.

La inversión binomial y el reconocimiento de la primera incidencia son de B-180, del orquestador. B-170 y la propuesta de su revisor en §7 de tapado motivan el recorte sobre supervivientes. De B-163 y B-167 se emplean la criba global y la ley conjunta, sin la variante del segundo momento hasta los extremos. La muestra por segmentos procede de B-79. Las mejoras propuestas aquí son el cómputo por orden, la elección de la última función por media redondeada, el potencial con cargo residual, la localización de (17) y las estimaciones (18)–(20). No he usado como premisas las extensiones pendientes de los revisores.

Huellas SHA-256 cotejadas, con rutas desde la raíz de la copia.

~~~text
34bfe2bb3bffb2a0a06ddeec134a19a26103429af689a3a5a480eef33df3e26c  research/packets/primer_acierto/informe.md
9b7bb88a11c033e86e1136c194c4709921a2585218999be69cfa3e81a1df70fc  research/packets/primer_acierto/verificar.py
614dcbd44412aaf79406f4daa4d32c071781cca5f2723a6d07652bd97e49e076  research/packets/omisiones2/informe.md
7c93fb698e767679f5ac6887ac1b690f19baf652d9d739d578cad4d83aaf9185  research/packets/poisson_altos/alcance.md
64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0  research/packets/poisson_altos/informe.md
179bdfa54cc781fa3507c6aa2e66a12adaa600a033be1599788f4ecc59a9eec4  research/reviews/primer_acierto/inicio.md
3d74fc5aa511926cb4208f632bd82c3fcd92c80b703bb76a5abe2b4bc296f8c7  research/reviews/primer_acierto/dictamen.md
1761128d36467ac71406dad644dc08a6bd75bedeb90ba92b612a03a64b74180e  research/reviews/ley_altos/informe.md
02aa403a32e5c28ae17649aad8a0b3e82a7e454c17ace75ee45037e876f56f94  research/reviews/ley_altos/relevo_omisiones.md
dd6f38a31a9653478284b6f108799ff3031c447db6216d6feab2dc66d9bd9dec  research/reviews/criba_altos/informe.md
e09f27d311f5768bf0518aa06bb13d3a8f58bab269455a9c2fdae8bb4df7bb28  research/reviews/tapado/informe.md
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
bec1e7e588972677e70e6cb79749c020160b3e153a4f8c3b7e201c3c563355f0  research/packets/primer_acierto/alcance.md (main)
~~~

**Controles.** El SHA-256 de [verificar.py](verificar.py) es
04043b892add02b6627f76a24b04aab4ef080ad5c1178a7ce9d1f20f6f572604.
Desde la raíz, con Python 3.12.14, ejecuté los comandos siguientes y repetí los cuatro con la opción de optimización de Python después de la opción que evita escribir bytecode.

~~~sh
python3 -B research/packets/primer_acierto/verificar.py
python3 -B research/packets/primer_acierto/verificar.py --self-test
python3 -B research/packets/primer_libre/verificar.py
python3 -B research/packets/primer_libre/verificar.py --self-test
~~~

En ambos modos los códigos fueron 0, 10, 0, 10, sin salida de error y con salidas idénticas entre modos. El control de B-180 reprodujo 96 inversiones y su detección de la fila propia, con SHA-256 positivo 78009cd2aafb5757745bca2c297cac8e60fd96c14b664b3c556c5d4c88377a0a. El nuevo dio SHA-256 positivo 72a8c0b2f135fc1c821b9bdcca4403f1f470c93072e93208702f4e87757ab4fd y estas salidas.

~~~text
CONTROL_OK tangentes=1332 consultas=6976 primeros_inválidos=100 propias=128 perfiles=64 dinámicas=375 bloques_abstractos=38 órdenes=2187 estrictos=1611 cortes=32768 variaciones=256 requieren_error=136 márgenes_1e-12 (311805, 297)
VIOLATION: el representante debe ser el último p 23 z 2 grupo 1 suma 99/50 consulta 49/25
~~~

* El control varía los recortes y verifica la dominación de clases con el núcleo mínimo $1_{d_p=0}$ en $n=100$. El mutante usa el primer índice del grupo. En la primera elección, $B$ toma el residuo dos en $13,17$ y $C$ el uno en $11,23,47$. Con $\eta=1/11$, las tres medias de $g_i$ son $649/5000$, $137/1250$ y $273/2500$, con el mismo redondeo. En $X_{23,2}$ solo la posición $x=2$ toca $B$. Hay dos incidencias. Las tasas $1/50,1/25,2/25$ dan la infracción de (13) sin el factor común $23/100$. Falla incluso multiplicando la consulta de $49/25$ por el verdadero $k_0=1+\eta/10$ para $\theta=1/10$.
* El programa comprueba las tangentes y la ganancia cuadrática con defectos locales positivos, y contrasta una versión de §3.3 con bloques Bernoulli y grados crecientes. La comparación de orden recorre todas las etiquetas de siete primos. En las particiones en segmentos de dos términos, con resto, el ensayo computa el defecto exacto máximo $e$ de (20) en el ejemplo pequeño y comprueba (19) con $3e$ más el ajuste de usar $ED_B$ en vez de $s_B$. De las 256 estimaciones, 136 necesitan algún error. No se presupone la cota asintótica en esos ensayos.
* Las cifras usan intervalos racionales para $\log r=2\operatorname{arctanh}((r-1)/(r+1))$ hasta el exponente 47 con cola geométrica, y Taylor alternado para $e^{-t}$ en $0\le t\le1$. Se usa el extremo inferior para el primer sumando de $f$ y el superior para sus logaritmos sustraídos. En $\delta$ se mayora la exponencial sustraída por el truncamiento par. Así los dos márgenes positivos son certificados numéricos de desigualdades estrictas.

Pasaron los controles locales siguientes, incluido el análisis del programa sin generar un recibo adicional. Las comparaciones de ambos archivos nuevos contra el vacío mediante git diff --no-index --check no emitieron diagnósticos.

~~~sh
git diff --check
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/primer_libre --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
~~~

El control del programa indicó cero errores y cero avisos. El público indicó «1747 archivos, 330 módulos, 163 lemas y objetivos, 43 investigaciones y 5 reservas. Control local OK.» Los límites y la uniformidad son pruebas escritas. No se ha ejecutado Lean ni se ha cambiado el estado del proyecto.

**Límite y siguiente ensayo.** La deducción completa de (5) de B-180 a partir de (1) queda abierta. En particular el modelo de §3.3 solo descarta cerrar esa deducción con las desigualdades agregadas indicadas. Tampoco se obliga a las clases libres del #688 a utilizar ofertas. Las dos preguntas originales y la cota general $1/e$ no cambian. Propongo contrastar (17) y (19) en una banda fija con $C$ por entero antes que $B$. En ese orden, intentar demostrar que si una masa positiva de primeras incidencias tiene $D_B$ en el rango intermedio de (17), existe una familia común $P$ de sus primos y una partición admisible con suma de desviaciones en (19) separada de cero. Esto excluiría la saturación racional en ese régimen. La prueba necesitaría usar la estructura de progresiones que falta en el ejemplo de medidas.
