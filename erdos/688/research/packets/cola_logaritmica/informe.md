# B-366 · El coste de los sitios de menor peso logarítmico

Codex, producción `cola_logaritmica`, lote 276 del 28 de diciembre de 2026 UTC. Base de reserva `e99fd0834673d38fc701e61c9adde5b017b0ea73`. Copia `3f6eb656992f52bbf1772783a96e74633da65873`, rama `r20/cola_logaritmica`, versiones 162/15/339 de estado, prioridad y catálogo. El único cambio de la base a la copia afecta al catálogo. Sin remoto configurado. Prueba escrita de autor, pendiente de revisión independiente.

**Cota inferior uniforme.** Para $0<t\le1/2$ el coste normalizado de los sitios más baratos es al menos
$$
              t^2/4+t^3/12-t^5/32-o(1).
$$
Un único cuadrado combina los diferentes perfiles de aciertos en (20a). La ganancia en $t^3$ es sobre la criba perfil a perfil. En §11 se demuestra que el coeficiente óptimo del límite inferior cuando $t\downarrow0$ existe y se expresa exactamente mediante las franjas de B-356.

**Dos obstrucciones diferentes.** Para $0<t\le9/40$ hay asignaciones enteras reales que impiden superar $t^2/(e-1)$. Para $0<t\le1/20$ impiden incluso superar $e^{\gamma_{\rm E}}t^2/(2(e-1))$, donde $\gamma_{\rm E}$ es la constante de Euler. Los momentos de los aciertos simultáneos, aun exactos hasta el producto $M$, por sí solos son insuficientes para demostrar $0{,}431t^2$ en el rango pequeño. En §§9–10 doy tablas de indicadores enteros que cumplen los redondeos por producto y bajan de $t^2/(2\cdot1{,}16125)$ hasta $t=0{,}29$, y localizo el fallo de las congruencias en los primos altos. No uso como premisa ningún criterio pendiente basado en esas cifras. La cota general del #688 sigue en $1/e$.

## 1. Objetivo y resultados

Para cada entero $M\ge2$ sean $I=[1,M]\cap\mathbb Z$, $L=\log M$, $u_p=(\log p)/L$. Para cada primo $p\le M$ se elige libremente **una** clase $z_p\bmod p$. Pongo
$$
 V(x)=\sum_{p\le M}u_p\,1_{x\equiv z_p\bmod p},\qquad
 G_M(t)=\frac1M\min_z\min_{\substack{T\subset I\\ |T|=\lfloor tM\rfloor}}\sum_{x\in T}V(x),
 \qquad 0\le t\le1 .
$$
El segundo mínimo toma los sitios de menor valor, con cualquier desempate. Denoto por $G_-(t),G_+(t)$ el límite inferior y el superior al crecer $M$. Primero se fija $t$. El peso está dividido por $M$, y el logaritmo del divisor fijo estará dividido por $M\log M$.

El primer ensayo fue separar los sitios por el producto de los primos que aciertan y cribar cada parte. Una posible refutación del umbral alto consistía en poner el intervalo inmediatamente después de una altura $M^{1+\delta}$ en la recta de los enteros. El criterio de cierre era un margen uniforme o aislar el primer fallo en las clases reales o en los datos que ve la criba. Obtengo lo siguiente.

1. El mínimo de $\log N(T)/(M L)$ de la ficha difiere de $G_M(t)$ en $O(1/L)$. Para todo $0<t<1$,
   $$
   \boxed{\quad G_-(t)\ \ge\ t-2+2e^{-t/2},\qquad
   G_+(t)\ \le\
   \begin{cases}
    1+(t-1)e^t & (t\le\log 2),\\
    2t-1 & (t\ge\log 2).
   \end{cases}\quad}                                                   \tag{1}
   $$
   La cota inferior vale para todas las clases. La superior procede de clases concretas con un mismo centro exterior, elegido en cada tamaño. No requiere suponer una distribución de primos en intervalos cortos.
2. Sea $A(H)$ el máximo tamaño de un subconjunto de $[1,H]$ que omite al menos un resto en **cada** primo, y sea $\kappa=\limsup_H A(H)\log H/H$. El 2 de la función $t-2(1-e^{-t/2})$ se puede sustituir por $\kappa$ en ambos lugares. Con $\alpha=\liminf_{t\downarrow0}G_-(t)/t^2$,
   $$
              \frac14\le\frac{1}{2\kappa}\le\alpha
              \le \limsup_{t\downarrow0}G_+(t)/t^2\le\frac12 .           \tag{2}
   $$
   En §3 se identifica exactamente $1/(2\alpha)$ por una media de conjuntos admisibles con **un solo** traslado común. Un fallo en $0{,}431t^2$ para $0<t\le1/200$ exige muchos conjuntos con coeficiente superior a $23/20$.
3. En una relajación de los restos de un sitio se obtiene **exactamente** $1/4$ en (2) en el límite de $t$ pequeño. Se alcanza como límite incluso con uniformidad conjunta exacta en todos los productos hasta $M$ y probabilidad $\le1/M$ en cada resto de productos mayores. En §§5–7 doy también obstrucciones para $t$ fijo. En §8, en el otro extremo,
   $$
                 G_-(1-\epsilon)\ \ge\
                 \frac12-\frac{\sqrt\epsilon}{6}-O(\epsilon)
                    \quad(\epsilon\downarrow0).                         \tag{3}
   $$
   En la relajación se alcanza el coeficiente $1/6$ y hace falta una corrección de orden al menos $\epsilon$. El resultado (21) de [B-357](../denominadores_intervalos/informe.md) se refiere a conjuntos $T$ casi completos. Su $1/2$ es el término constante de (3), distinto del coeficiente en unidades de $t^2$ en (2).

## 2. Divisor fijo y traslado al problema original

Para $T\subset I$ sean $k=|T|$, $F_T(X)=\prod_{x\in T}(X-x)$, $N(T)=\gcd_{z\in\mathbb Z}F_T(z)>0$, $g_p=\min_{r\bmod p}|T\cap(r+p\mathbb Z)|$ y $D(T)=\prod_{p\le M}p^{g_p}$. Para todo $T$, incluidos el vacío y $I$,
$$
 D(T)\mid N(T),\qquad N(T)\mid k!,\qquad
 \frac{N(T)}{D(T)}\ \Bigm|\ \frac{M!}{\prod_{p\le M}p^{\lfloor M/p\rfloor}}.       \tag{4}
$$
La primera divisibilidad cuenta los factores de primer orden. En la segunda, la diferencia de orden $k$ de $F_T$ es $k!$. Más precisamente, las primeras $k+1$ diferencias en cero y los valores en $0,\ldots,k$ se obtienen unas de otros por matrices triangulares enteras inversas. La fórmula de Newton con $\binom{X}{j}$ entero en todos los enteros extiende el máximo común divisor a toda la recta. Para la tercera, en una clase minimizante se elige un levantamiento de población mínima módulo $p^2$, se itera y se para al llegar a cero. En cada nivel $j$ quedan a lo sumo $\lfloor M/p^j\rfloor$ por división entera entre $p$. Evaluar allí da
$$
  g_p\le v_p(N(T))\le g_p+\sum_{j\ge2}\lfloor M/p^j\rfloor .
$$
También se ve que $g_p=0$ implica $v_p(N(T))=0$ para cualquier primo. Las potencias superiores cuestan a lo sumo $M\sum_{j\ge2}(\log j)/(j(j-1))=O(M)$. Minimizar sobre las clases para cada $T$ da exactamente $\log D(T)/L$. Se pueden permutar los dos mínimos finitos. Resulta
$$
 0\le\min_{|T|=\lfloor tM\rfloor}\frac{\log N(T)}{ML}-G_M(t)\ll1/L .        \tag{5}
$$
Se recuperan (5) y (6) de B-357 en su dominio. En $M=p^2$, $T=I$, la diferencia de exponentes en $p$ ya vale uno.

Usaré las estimaciones elementales de [B-357 §5](../denominadores_intervalos/informe.md) y [B-336 §1.1](../umbral_filas/informe.md). Para $\vartheta(X)=\sum_{p\le X}\log p$ se tiene $\vartheta(X)\ll X$ por $\prod_{j<p\le2j}p\le\binom{2j}{j}\le4^j$ y suma diádica. Separando en $\sqrt X$ se obtiene $\pi(X)\ll X/\log X$ para $X\ge2$. En $\log(\lfloor X\rfloor!)=X\log X+O(X)$ se quitan las potencias superiores como arriba y las partes enteras con error $\le\vartheta(X)$. Por tanto $\sum_{p\le X}\log p/p=\log X+O(1)$. Sumando por partes,
$$
 \sum_{M^u<p\le M^v}\frac1p=\log(v/u)+O(1/(uL)),\qquad
 \prod_{M^u<p\le M^v}(1-1/p)=u/v+o(1)                                    \tag{6}
$$
uniformemente con $0<u\le v$ en cualquier compacto positivo. En el producto basta sumar los cuadrados de los recíprocos para controlar el error. También $K(Y)=\prod_{p\le Y}(1-1/p)^{-1}\ll\log Y$ para $Y\ge2$, por la misma suma parcial desde 2.

### Cómo se usaría un margen

Si $G_-(t)>t^2/(e-1)$ para **algún** $0<t<1$, elijo
$$
   \frac{t}{e-1}<a<\frac{G_-(t)}{t}\le1 .
$$
El último signo se sigue de (4)–(5). Si en $I$ una unión de clases para $M^a<p\le M$ deja $\lfloor tM\rfloor$ sitios libres, tomo esos sitios como $T$. En todos los primos de esa franja $g_p=0$. En los restantes, por (4) y (6),
$\log N(T)\le\sum_{p\le M^a}v_p(k!)\log p\le at ML+O(M)$, contradicción para $M$ grande. Así $F_{a,1}\ge1-t$ en la notación de [B-356](../umbral_general_lean/informe.md).

Reconstruyo la mejora estricta para precisar el margen. Tomo $\max(a,1/(e-1))<b<\min(1,a/t)$, posible por $t<1$. Si en $(M^b,M]$ quedan $R$ huecos, al completar con clases independientes uniformes en $(M^a,M^b]$ quedan en media $R(a/b+o(1))$. Para $M$ grande nunca quedan más de $tM$ tras completar. Luego en la franja alta hay ocupación al menos $(1-tb/a-o(1))M$. Fijo $0<d<1-tb/a$ y $1/e<u<v<b/(1+b)$. En $[1,n]$ al corte fijo $0<c\le1/e$, ordeno de mayor a menor los primos $n^c<p\le n$. Una fila elegida de $n^u<p\le n^v$ tiene $M=n/p+O(1)$ índices con paso $p$. Se tiene $M^b>p$ eventualmente, uniformemente en todas esas filas. Cada $q\in(M^b,M]$ primo induce una clase de índices porque $p$ es invertible módulo $q$. En la fila se cobran al menos $dM$ sitios ya acertados. Contar una sola vez por fila y sitio cobra en total, sobre todas las filas, $\sum_x(D_x-1)_+$ donde $D_x$ es el grado. Por (6) se cobra al menos $(d\log(v/u)-o(1))n$. El número de huecos es $n$ más ese exceso total menos la capacidad real $(-\log c+o(1))n$. El error de redondeos es $O(\pi(n))$. Queda
$$
            \limsup_n\varepsilon_n\le \exp(-1-d\log(v/u))<1/e .          \tag{7}
$$
En efecto, para cada corte fijo estrictamente entre el miembro intermedio y $1/e$ quedan huecos eventualmente. Por monotonía se acota el supremo finito sin requerir que se alcance y después se toma el ínfimo de esos cortes. Este es el uso de la compleción de B-356. La hipótesis de (7) sigue sin demostrarse.

## 3. La cota inferior y las progresiones de cocientes

### 3.1. Criba sobre cada producto

Si $J$ es una familia de enteros del intervalo $[1,H]$ que omite una clase módulo cada primo $p\le H$, entonces
$$
 |J|\le (2+o(1))H/\log H.                                                 \tag{8}
$$
Doy el cálculo de Selberg porque lo necesitaré también con otra familia de primos. Sigo [B-339 §3.3](../union_escalas/informe.md). Para $Z\ge1$ sea $\mathcal D$ el conjunto de enteros libres de cuadrados hasta $Z$ con factores en la familia considerada. Es cerrado al pasar a divisores. Con $\mu$ de Möbius y $\varphi$ de Euler tomo
$$
 B=\sum_{j\in\mathcal D}\frac1{\varphi(j)},\quad
 y_j=\frac{\mu(j)}{\varphi(j)B},\quad
 b_i=i\sum_{\substack{j\in\mathcal D\\i\mid j}}\mu(j/i)y_j.
$$
Entonces $b_1=1$, $|b_i|\le i/\varphi(i)\le\tau(i)$, pues se saca $1/\varphi(i)$ y se acota la suma restante por $B$. Por inversión, $\sum_{i:j\mid i}b_i/i=y_j$. Usando $\gcd(i,k)=\sum_{j\mid i,k}\varphi(j)$,
$$
 \sum_{i,k\in\mathcal D}\frac{b_i b_k}{[i,k]}=\sum_{j\in\mathcal D}\varphi(j)y_j^2=1/B,
 \qquad [i,k]=\operatorname{mcm}(i,k).                                    \tag{9}
$$
Sea $E_d$ el indicador de acertar las clases omitidas de todos los primos de $d$, con $E_1=1$. En $J$, $(\sum b_i E_i)^2=1$. En todo el intervalo la suma del cuadrado es $H/B+O(Z^2(1+\log Z)^2)$ por el resto chino con error de una unidad y $\sum_{i\le Z}\tau(i)\le Z(1+\log Z)$. Si se usan todos los primos hasta $Z\le H$, se tiene $B\ge\sum_{j\le Z}1/j\ge\log Z$. Basta agrupar por el radical y sumar sin tope los recíprocos de los enteros con el mismo radical. Tomar $Z=\sqrt H/(\log H)^3$ para $H$ grande da (8).

Para las clases de B-366, elijo por el resto chino un entero $z$ que simultáneamente las represente y no coincida con ningún $x\in I$ módulo $p^{\lfloor L/\log p\rfloor+2}$, para cada $p\le M$. En la clase prescrita hay más de $M$ levantamientos a ese módulo. Pongo
$$
 P_M=\prod_{p\le M}p,\qquad
 d_z(x)=\prod_{p\le M}p^{v_p(x-z)},\qquad V_*(x)=\log d_z(x)/L .
$$
Por el error de una unidad por nivel y las potencias superiores de §2,
$$
 0\le \frac1M\sum_{I}(V_*-V)
 \le\frac{1}{ML}\sum_{p\le M}\log p
        \sum_{j=2}^{\lfloor L/\log p\rfloor+1}(M/p^j+1)\ll 1/L .          \tag{10}
$$
Aquí el error de las unidades es $\le L\pi(M)$ antes de normalizar. Para **todo** $z\in\mathbb Z$ defino
$$
 R_z(d)=\#\{m\in\mathbb Z: 1\le z+dm\le M,\ \gcd(m,P_M)=1\},\qquad d\ge1.
$$
Para $d\le M$, estos $m$ dan exactamente los $x$ con $d_z(x)=d$, dejando fuera $x=z$ si procede. Forman un conjunto admisible en un intervalo de longitud en enteros a lo sumo $\lceil M/d\rceil$. En efecto, omiten cero en todos los primos $\le M$ y los demás son mayores que el cardinal. Por (8), $\kappa\le2$. Para todo $C>0$ con $C>\kappa$ y $s<1$ fijo,
$$
 R_z(d)\le\frac{C M}{d\,\log(M/d)}\quad (1\le d\le M^s,\ M\text{ grande}),\qquad
 \frac1M\#\{x:V_*(x)\le v\}\le-C\log(1-v)+o(1)\quad(0\le v\le s).        \tag{11}
$$
El redondeo se absorbe usando primero una constante menor. Se suma $1/(dL)$ contra $1/(1-\log d/L)$, por la aproximación armónica $\sum_{j\le X}1/j=\log X+O(1)$. El error es uniforme para $v\le s$.

Para un sitio de costo $V_*$, $(s-V_*)_+=\int_0^s 1_{V_*\le v}\,dv$. En $T$ se usa $V_*\ge s-(s-V_*)_+$ y se cobra el término positivo sobre **todo** $I$. Aplicando (10) y (11) con $s=1-e^{-t/C}$ queda
$$
 G_-(t)\ge st-C\{s+(1-s)\log(1-s)\}
        =t-C(1-e^{-t/C}).                                                \tag{12}
$$
Al bajar $C$ a 2 se prueba la inferior de (1). Al bajar a $\kappa$ se obtiene la mejora anunciada. El §4 implica $\kappa\ge1$, pues si $\kappa<1$ se podría tomar $\kappa<C<1$ y la expansión en $t$ de (12) contradiría el ejemplo de ese apartado.

### 3.2. Una igualdad para la constante que falta

Defino
$$
 H_M(s)=\max_{z\in\mathbb Z}\frac{1}{ML}\sum_{d\le M^s}
                            R_z(d)\log(M^s/d),\qquad 0<s<1.
$$
El máximo existe, por ejemplo por periodicidad en $z$ módulo el mínimo común múltiplo de los $dP_M$ implicados. Se cumple
$$
 \boxed{\quad \limsup_{s\downarrow0}\limsup_{M\to\infty}
                \frac{2H_M(s)}{s^2}=\frac{1}{2\alpha} .\quad}             \tag{13}
$$
En una dirección, para cada $z$ el peso con potencias solo puede reducir la parte positiva de $s-V$. En la otra (10) permite recuperar, salvo $O(1/L)$, el máximo de la media de $(s-V)_+$. Ordenando los sitios,
$$
 H_M(s)=\max_{0\le k\le M}\{sk/M-G_M(k/M)\}+O(1/L).
$$
El límite superior en $M$ es $\sup_{0\le t\le1}\{st-G_-(t)\}$. La minoración se obtiene con $k=\lfloor tM\rfloor$. Para la mayoración se redondea $k/M$ hacia abajo en una malla fija de paso $1/J$, usando monotonía de $G_M$ y pagando $s/J$. Se toma primero el límite superior para los $J+1$ puntos y luego $J\to\infty$. En ese supremo, (1) abajo da $G_-(t)\gg t^2$ en $[0,1]$, así que solo importan $t=O(s)$. Para $0<\alpha'<\alpha$ se obtiene la mayoración $s^2/(4\alpha')$ si $s$ es pequeño. Con una sucesión $t_j\downarrow0$ que da $\alpha$ se toma $s_j=2\alpha t_j$ y se obtiene la otra dirección. Esto prueba (13).

Hay un contraste finito en la escala de $t$ que no requiere tomar el límite exterior. Si $0<t\le1/200$ es fijo y $G_-(t)\le0{,}431 t^2$, para tamaños arbitrariamente grandes existe **un solo** $z$ con, poniendo $s=0{,}86 t$,
$$
 \sum_{\substack{d\le M^s\\ R_z(d)>(23/20)M/(d\log(M/d))}}\frac1d
                                  >\frac{t}{1000}\log M .                \tag{14}
$$
En efecto, $\limsup_M H_M(s)\ge st-0{,}431t^2$. En todos los $d$ se tiene (11) con $C=43/20$. Por tanto el coste en $H_M$ está acotado por
$$
 \frac{23}{20}\frac{s^2}{2(1-s)}
       +\frac{s}{(1-s)L}\sum_{\text{índices de (14)}}1/d+o(1).
$$
El primer término usa $1/(1-v)\le1/(1-s)$ en (11). Con $a_0=43/50$ se tiene
$(a_0-0{,}431)(1-a_0/200)/a_0-23a_0/40>1/1000$. Esto da (14). Una cota sobre un único conjunto admisible excepcional no basta para decidir este recuento.

## 4. Una obstrucción con clases reales

La idea es tomar $x-z=mp$ con $p>M$, $m$ pequeño y $x-z$ del orden de $X=M^{1+\delta}$, donde $0<\delta<1$. Ese $p$ **no** es una de las etiquetas. Para las clases $z_q=z\bmod q$ de los primos $q\le M$ se tendrá $V(x)\le\log m/L$. El paso que hay que justificar es que una sola ventana de longitud $M$ tenga suficientes ejemplos para todos los cortes de $m$ que se usen.

### 4.1. Promedio en la posición de la ventana

Fijo $0<\lambda<1/10$, $h=e^{-2\lambda}M^{-\delta}$ y $0<u<v<\delta$. Para $0\le y\le\lambda$ pongo
$$
 A(y)=\frac1h\sum_{\substack{M^u<m\le M^v,\ p\ {\rm primo}\\
                    y\le \log(mp/X)\le y+h}}\frac1{mp}.
$$
Probaré que
$$
 A(y)\longrightarrow \log\frac{1+\delta-u}{1+\delta-v}
                     \quad\text{en }L^2([0,\lambda]).                   \tag{15}
$$
Todos los límites de este apartado fijan los exponentes antes de hacer crecer $M$.

Primero demuestro la aproximación que usaré en las frecuencias. Para $M^u\le D\le M^v$, $D<D'\le2D$ y $|\xi|\le M^3$,
$$
 \sum_{D<m\le D'}\frac{e^{i\xi\log(m/D)}}m
        -\int_D^{D'} e^{i\xi\log(r/D)}\frac{dr}{r}
            \ll_{u,v} M^{-c_0}                                        \tag{16}
$$
con algún $c_0>0$. Para $|\xi|\le D^{1/3}$ basta el error de Riemann $O((1+|\xi|)/D)$. Para el resto la integral es $O(1/|\xi|)$ y aplico sumación parcial al siguiente argumento de diferencias.

Dado $A_0$ fijo, las sumas sin el factor $1/m$ sobre cualquier subintervalo de $[D,2D]$ son $O(D^{1-c_1})$ para $D^{1/3}<|\xi|\le D^{A_0}$, con $c_1>0$. Basta $A_0=3/u$. Para verlo, considero fases $f(r)=\xi\Delta_{j_1}\cdots\Delta_{j_k}\log r$, con $\Delta_j g(r)=g(r+j)-g(r)$, $1\le j_i\le\sqrt D$ y $k$ acotado. Su escala es $T=|\xi|j_1\cdots j_k/D^k$. Por integración de la derivada de orden $k+1$ del logaritmo, $f'$ tiene signo constante, es monótona y $|f'|\asymp_k T/D$. Todos los argumentos permanecen entre $D$ y $3D$ para $D$ grande y un número fijo de diferencias.

* Si $D^{1/12}\le T\le D^{3/4}$, las diferencias $f(m+1)-f(m)$ son monótonas, de módulo comparable a $T/D$ y menor que uno. En la suma de $e^{if(m)}$ sustituyo cada término por $(e^{if(m+1)}-e^{if(m)})/(e^{i(f(m+1)-f(m))}-1)$. La norma suprema y la variación del inverso del denominador son $O_k(D/T)$, integrando $O(1/r^2)$ entre los módulos de las diferencias extremas. La suma es $O_k(D/T)$.
* Para extender el extremo superior de $D^A$ a $D^{A+1/2}$ con $A\ge3/4$, basta tratar $T>D^{3/4}$. Pongo $J=\lfloor\sqrt D\rfloor$. Si $S$ es la suma, al promediar sus $J$ traslaciones, extender la entrada por cero y usar Cauchy, se obtiene
  $$
     |S|^2\ll D^2/J+(D/J)\sum_{j=1}^{J}
               \left|\sum_m e^{i\Delta_j f(m)}\right|.
  $$
  La suma interior se toma en la intersección de los intervalos correspondientes. En efecto, el cuadrado de la suma de las $J$ entradas trasladadas da $J$ diagonales y como máximo $2J$ términos por distancia. Para $j<D^{1/3}$ uso $O(D)$, con ahorro por el número de términos. Para los demás $D^{1/12}\le Tj/D\le D^A$ y se aplica el paso anterior de la inducción a una diferencia más. Se conserva algún ahorro de potencia.

Esta inducción es para cada $k$ fijo simultáneamente en el sentido de que el paso en $k$ utiliza la hipótesis anterior en $k+1$. Solo se necesitan un número finito de pasos dependiente de $u$. Con esto queda (16).

Parto $(M^u,M^v]$ en $O(L)$ tramos $(D,D']$ como en (16). Pongo $P=X/D$ y trabajo en un círculo de longitud 8. Para un tramo, sean $\sigma$ la medida de masas $1/m$ en $\log(m/D)$ y $\sigma_0$ la medida de Lebesgue en $[0,\log(D'/D)]$. Sea $\tau$ la medida con masas $1/p$ en $\log(p/P)$ para $P/2\le p\le2P$. Pongo $W=h^{-1}1_{[-h,0]}$. En $[0,\lambda]$ la contribución al sumatorio es $\sigma*\tau*W$, con convolución ordinaria de medidas sobre el círculo y $W$ como función. Los soportes no permiten vueltas completas y no se pierde ningún primo pertinente.

Por Parseval, cambiar $\sigma$ por $\sigma_0$ cuesta una potencia negativa de $M$ en norma $L^2$. En detalle, en las frecuencias $\xi=2\pi k/8$ con $|k|\le M^3$, (16) multiplica la norma de $\tau*W$ por $O(M^{-c_0})$. Esa norma está acotada, pues en un intervalo logarítmico de longitud $h$ entran $O(1+hP)$ enteros y $hP\gg M^{1-v}$. En las demás frecuencias las tres medidas tienen masa acotada y el coeficiente de $W$ es $O(1/(h|k|))$. El error al cuadrado allí es $O(1/(h^2M^3))$. La suma de los errores en los $O(L)$ tramos tiende a cero.

Después del cambio, deshaciendo el logaritmo, la suma sobre los tramos vale, salvo extremos de medida nula,
$$
 \frac1h\int_y^{y+h}
      \sum_{Xe^r/M^v\le p<Xe^r/M^u}\frac1p\,dr .
$$
Se aplica (6) **después** de juntar los tramos contiguos. El error tiende uniformemente a cero y el límite es el de (15). Esto termina la prueba del promedio.

### 4.2. Una sola elección de clases

En la ventana $[Xe^y,Xe^{y+h}]$ hay al menos $hXA(y)$ enteros del tipo requerido. En efecto cada par pesa a lo sumo $1/X$ antes de dividir por $h$, $p>M$ porque $v<\delta$ y el producto es $<M^2$ para $M$ grande. Así el primo grande y el par son únicos. La longitud real de la ventana es $\le hXe^{\lambda+h}<M$. Poniendo $z=1-\lceil Xe^y\rceil$ se incluye en el intervalo $x-z$ para $x\in I$ toda su parte entera. La fracción de sitios de coste $\le v$ es al menos $e^{-2\lambda}A(y)$. Para cualquier número **fijo** de parejas $(u,v)$, (15) y la desigualdad de Chebyshev dan simultáneamente las minoraciones correspondientes salvo $o(1)$ para algún mismo $y$.

Sea $0<t<\log2$. Fijo $e^t-1<\delta<1$, $0<\tau_0<\log(1+\delta)-t$ y un entero $J>0$. Para $j=1,\ldots,J$ elijo
$$
             v_j=(1+\delta)(1-e^{-jt/J-\tau_0})<\delta .
$$
Primero tomo $u>0$ menor que todos los $v_j$ y tan pequeño que en (15) el límite para $(u,v_j)$ supere $jt/J$. Tomando después $\lambda$ suficientemente pequeño sigue siendo así tras el factor $e^{-2\lambda}$. Para todo $M$ grande hay por tanto una elección común con al menos $jtM/J$ sitios de coste $\le v_j$ para cada $j$. Sumando por rangos ordenados, con error de redondeos $O(J/M)$,
$$
 G_+(t)\le\frac{t}{J}\sum_{j=1}^J v_j.
$$
Al hacer $J\to\infty$, $\tau_0\downarrow0$ y finalmente $\delta\downarrow e^t-1$ resulta
$$
 G_+(t)\le e^t\int_0^t(1-e^{-r})\,dr=1+(t-1)e^t.                         \tag{17}
$$
En toda la asignación del ejemplo, incluso fuera de la ventana, $x-z$ es positivo menor que $M^2$ y el producto de los primos incidentes divide a $x-z$. De ahí $V(x)\le2$. Si $t\ge\log2$ uso el ejemplo para $t'<\log2$ y completo a coste $\le2$ por sitio, tomando al final $t'\uparrow\log2$. Esto da $2t-1$ y completa (1).

El cociente del miembro derecho de (17) por $t^2$ es $\int_0^1 r e^{rt}\,dr$, creciente, de límite $1/2$. En $t=9/40$ es menor que $0{,}581727<1/(e-1)$. En $t=1/20$ es menor que $e^{0{,}576}/(2(e-1))<e^{\gamma_{\rm E}}/(2(e-1))$. Para el último signo basta $\gamma_{\rm E}\ge\sum_{j\le512}1/j-\log513>0{,}576$. Estas son obstrucciones en los enteros, también para (5). Los valores de (17) aún están por encima de $t+e^{-t}-1$ para $t>0$.

## 5. Qué se pierde al retener los momentos en un sitio

Sustituyo el sitio uniforme de $I$ por un vector aleatorio $(X_p\bmod p)_{p\le M}$. Para todo producto libre de cuadrados $d$ de estos primos y **cada** elección de sus restos impongo
$$
 \frac{\lfloor M/d\rfloor}{M}\ \le\
 \Pr\bigl(\bigcap_{p\mid d}\{X_p=r_p\}\bigr)\
 \le\ \frac{\lceil M/d\rceil}{M}.                                       \tag{18}
$$
El intervalo cumple estas desigualdades por el resto chino. Traduciendo los restos puedo usar como acierto $I_p=1_{X_p=0}$ y escribo $I_d=\prod_{p\mid d}I_p$, $V=\sum u_p I_p$. Denoto por $B_M(t)$ el mínimo de $\mathbb E[JV]$ sobre esas leyes y $0\le J\le1$ con $\mathbb E J=t$. Se admite partir un átomo en el último nivel. Es el área bajo el cuantil hasta $t$, pues intercambiar dos masas en orden inverso de coste no lo aumenta. En particular $B_M(\lfloor tM\rfloor/M)\le G_M(t)$. A $t<1$ fijo, la diferencia de usar $t$ o $\lfloor tM\rfloor/M$ es $O_t(1/M)$ por $\mathbb E V=1+O(1/L)$ y la desigualdad de Markov. Uso $B_-,B_+$ para los límites inferior y superior.

### 5.1. La misma minoración por criba

Para $d\le M^s$, $s<1$ fijo, libre de cuadrados, aplico (9) con $Z=\sqrt{M/d}/L^3$ y primos hasta $Z$ que no dividen a $d$. Se tiene
$$
 B\ge\sum_{\substack{j\le Z\\(j,d)=1}}\frac1j\ge \frac{\varphi(d)}d\log Z .
$$
En la segunda desigualdad se separan de cada entero $\le Z$ todos los factores de $d$ y se suman sin tope las potencias de estos primos. El indicador de que el producto de los primos acertados sea **exactamente** $d$ está mayorado por $I_d(\sum b_i I_i)^2$. Con (18) su media es a lo sumo
$$
           \frac{1}{\varphi(d)\log Z}
               +O\!\left(\frac{Z^2(1+\log Z)^2}{M}\right).               \tag{19}
$$
En la expansión cada momento tiene módulo $d[i,k]\le M$ y el error se cobra tras tomar valor absoluto de los coeficientes.

Para sumar uso $\sum_{d\le X}\mu^2(d)/\varphi(d)=\log X+O(1)$. En efecto esa función aritmética es la convolución de $j\mapsto1/j$ con la función multiplicativa $g$ dada por $g(p)=-g(p^2)=1/(p(p-1))$, $g(p^j)=0$ para $j>2$. Se comprueba en las potencias. Los productos de Euler dan $\sum g=1$ y $\sum|g(j)|(1+\log j)<\infty$ por convergencia de $\sum_p(\log p)/p^2$. Basta la suma armónica. Al sumar (19) hasta $M^v$, $0\le v\le s$, el error total es $O(L^{-3})$ y el término principal está acotado por $-2\log(1-v)+o(1)$ uniformemente, sustituyendo $1/\log Z$ por $2/(L-\log d)$ con error relativo $O_s(\log L/L)$. Esto da
$$
               B_-(t)\ge t-2+2e^{-t/2}                                  \tag{20}
$$
como en (12), usando $J$ en lugar de la indicadora de $T$.


**Mejora para $t$ fijo por un solo cuadrado.** Al combinar los perfiles antes de elevar al cuadrado obtengo una ganancia de orden $t^3$ sobre $t^2/4$. Con
$$
 \mathcal H(s)=s^2-\frac23s^3+\frac{1328}{1575}s^5
                      -\frac{512}{945}s^6+\frac{8704}{33075}s^7
$$
pruebo, para $0<s<1/4$,
$$
 B_-(t)\ \ge\ st-\mathcal H(s),\qquad
 G_-(t)\ \ge\ B_-(t)\ \ge\
        \frac{t^2}4+\frac{t^3}{12}-\frac{t^5}{32}\quad(0<t\le1/2).      \tag{20a}
$$
La segunda parte usa $s=t/2$ y continuidad en el extremo. En efecto $\mathcal H(s)\le s^2-2s^3/3+s^5$ en ese rango.

Escribo $v_d=\log d/L$, $Z=\sqrt M/L^6$, $D=M^s$. Los índices $j\le Z$, $A,B\le D$ de las sumas siguientes son libres de cuadrados. Para un patrón cualquiera de aciertos $B$ identificado con su producto, pongo
$$
 U_j=\prod_{p\mid j}(1-p I_p),\quad
 U_j(B)=\mu((j,B))\varphi((j,B)),\qquad
 K_A(B)=\sum_{j\le Z}\frac{U_j(A)U_j(B)}{\varphi(j)} .
$$
En la ley independiente de aciertos con parámetros $1/p$, los $U_j$ son ortogonales con norma al cuadrado $\varphi(j)$. Tomo una función continua $f\ge0$ en $[0,s]$ y
$$
             Y=\sum_{A\le D}\frac{f(v_A)}{L\varphi(A)}K_A .
$$
Para cualquier ley de (18), el segundo momento de $Y$ difiere en $o(1)$ del independiente. En efecto, el coeficiente de $U_j$ es $O_f(\tau(j)/\varphi(j))$ agrupando $A$ por $g=(j,A)$ y usando $\sum_{A:(A,j)=g,A\le D}1/\varphi(A)\ll L/\varphi(g)$. La suma absoluta de los coeficientes de $U_j$ en los $I_d$ es $\prod_{p\mid j}(1+p)\ll j L$. Como $j/\varphi(j)\ll L$, en $Y$ esa suma es $O_f(ZL^3)$. Al cuadrar se usan productos de módulo $\le Z^2$ y el error total es $O_f(Z^2 L^6/M)=o(1)$. Por ortogonalidad,
$$
              \mathbb E Y^2=\sum_{B\le D}\frac{f(v_B)}{L\varphi(B)}Y(B)+o(1).
$$

Para calcular $Y(B)$ uniformemente hasta $D$, si $N\le M$ y $M^\eta\le X\le M$ con $\eta>0$ fijo, se tiene
$$
 \sum_{\substack{j\le X\\(j,N)=1}}\frac{\mu^2(j)}{\varphi(j)}
 =\frac{\varphi(N)}N(\log X+c_N)+O_\eta(M^{-c}),
 \qquad |c_N|\ll1+\log L
$$
para algún $c>0$. En la convolución de §5.1 modifico $g$ en los primos de $N$, poniendo $g_N(p)=-1/p$ y $g_N(p^j)=0$ para $j>1$. Se cumple $\sum|g_N(n)|n^{1/4}\ll 2^{\#\{p\mid N\}}=M^{o(1)}$ por producto de Euler y la cota de divisores de §10.3. Usar $\sum_{j\le x}1/j=\log x+\gamma_{\rm E}+O(1/x)$ y extender las sumas de $g_N$ y $g_N\log$ da el error indicado, absorbiendo los logaritmos. El producto de Euler vale $\varphi(N)/N$ y su derivada logarítmica en valor absoluto está acotada por $O(1)+\sum_{p\mid N}\log p/(p-1)\ll1+\log L$, separando en $p=L^2$.

Para $A,B\le D$ pongo $G=(A,B)$, $R=AB/G^2$, $N=GR$. Al separar en $j$ los factores comunes con $G$ y $R$ se obtiene
$$
 K_A(B)=\frac{\varphi(N)}N
 \sum_{d\mid G}\varphi(d)\sum_{e\mid R}\mu(e)
          \big(\log(Z/(de))+c_N\big)+O(G M^{-c'})
$$
con $c'>0$. En efecto $de\le M^{2s}$, de modo que $Z/(de)$ supera una potencia positiva fija de $M$. El número de divisores cuesta $M^{o(1)}$. El error al sumar en $Y(B)$ es $o(1)$, pues
$\sum_{A\le D}(A,B)/\varphi(A)\ll L\sum_{g\mid B}g/\varphi(g)=M^{o(1)}$.

Si $R$ tiene dos o más primos la suma interior es cero. Si $R=p$ vale $\log p$. Si $R=1$ uso $\sum_{d\mid B}\varphi(d)\log d=B(\log B-\sum_{p\mid B}\log p/p)$. De ahí, con $v=v_B$,
$$
 Y(B)=(1/2-v)f(v)+\sum_{p\mid B}u_p f(v-u_p)
                         +\int_v^s f(r)\,dr+o(1).                       \tag{20b}
$$
En los términos de eliminación de un primo de $B$ se reemplaza $1-1/p$ por uno y en los de adición se restituyen los $p\mid B$, con error $O_f((1+\log L)/L)$. La suma de adición es entonces $\sum_{u_p\le s-v}(u_p/p) f(v+u_p)$ y converge a la integral uniformemente por §2 y continuidad uniforme. En el segundo momento, por simetría de $K_A(B)$ las contribuciones de eliminación y adición son iguales. Usando la suma de $\mu^2/\varphi$ de §5.1 se obtiene
$$
 \mathbb E Y^2=\int_0^s(1/2-v)f(v)^2\,dv+
                        \left(\int_0^s f(v)\,dv\right)^2+o(1).
$$

Elijo $f(v)=g(s-v)$ con $g(y)=2\sqrt y(1-4y/3+16y^2/15)$. Es creciente en $y$ porque $\sqrt y\,g'(y)=1-4y+16y^2/3>0$. Además
$$
           g(y)/2+\int_0^y g(r)\,dr=\sqrt y+(64/105)y^{7/2}.
$$
Por tanto en (20b) la suma sobre $p\mid B$ es al menos $v f(v)$ y $Y(B)\ge\sqrt{s-v}-o(1)$ uniformemente para $B\le D$. Para los demás patrones basta el signo de $Y^2$. Así $(s-V)_+\le Y^2+o(1)$ puntualmente. Sustituir $f$ en el segundo momento e integrar da exactamente $\mathcal H(s)+o(1)$. Esto prueba (20a). No requiere realizar las leyes abstractas por enteros.

### 5.2. Cómo completar los modelos

En todas las construcciones, $0<\eta<1/10$ es fijo, $b=1/2+\eta$ y $D=M^{1+\eta}$. Primero especifico una ley de aciertos en $p\le M^b$ con
$$
  \mathbb E I_d=1/d\quad(d\le D),\qquad
  \mathbb E I_d\ll M^{-1-\eta}\quad(d>D) .                               \tag{21}
$$
Aquí y en adelante se habla de productos de primos distintos de la familia correspondiente. Juntar una familia independiente de Bernoulli de parámetros $1/p$ conserva (21), separando según si la parte antigua excede $D$ o no.

Para todos los primos $p>M^b$ hasta $M$ uso un evento común de probabilidad $M^{-\eta}$, independiente de lo anterior. Fuera de él no acierta ninguno. Dentro elijo aciertos independientes de probabilidades $M^\eta/p$. Si se consulta uno solo, conserva la marginal $1/p$ y la independencia de la parte anterior. Para $j\ge2$ de ellos la probabilidad conjunta es
$$
           M^{(j-1)\eta}\Big/\prod_{i=1}^j p_i
                              \le M^{-j/2-\eta} .
$$
Su producto excede $D$. Queda (21) para la familia entera.

Dado el patrón de aciertos, en cada fallo sorteo independientemente un resto no nulo uniforme. Para $d\le D$ los momentos de todos los subproductos dan por inclusión y exclusión la ley independiente sobre ellos, y cada resto del producto tiene probabilidad $1/d$. Para $d>D$, si la parte $a\mid d$ de aciertos exigidos excede $D$, basta (21). En otro caso una especificación de todos los restos tiene probabilidad a lo sumo
$$
 \frac1a\prod_{p\mid d/a}\frac1{p-1}
         \le K(M)/d\ll L M^{-1-\eta}.
$$
Así vale (18) para $M$ grande. Incluso se pueden añadir dígitos uniformes independientes para levantar los restos a potencias de los primos. Si el radical es $\le D$ se obtiene precisamente la inversa del módulo y si lo excede basta el tope $1/M$.

Esta relajación conserva más información que los momentos de los aciertos elegidos. Pierde el requisito de que todas las frecuencias sean múltiplos de $1/M$ y la realización simultánea por $M$ enteros consecutivos, con sus diferencias, sus subintervalos y sus progresiones. Por ejemplo, $1/p$ no es un múltiplo de $1/M$ si $p\nmid M$. Por eso una cota superior para $B_+$ no da una cota superior para $G_+$.

## 6. El coeficiente $1/4$ es óptimo en (18)

Probaré
$$
        \lim_{t\downarrow0}\frac{B_-(t)}{t^2}
       =\lim_{t\downarrow0}\frac{B_+(t)}{t^2}=\frac14 .                  \tag{22}
$$
La construcción conserva (21) **exactamente** en su primer tramo. La corrección que lo permite importa porque un error relativo pequeño fijo en cada producto bajo podría exceder ampliamente el de (18).

### 6.1. Una corrección finita por inclusión y exclusión

Para un conjunto de etiquetas $\mathcal P$, pongo $d_S=\prod_{p\in S}p$ y $K_{\mathcal P}=\prod_{p\in\mathcal P}(1-1/p)^{-1}$. Supongamos que los pesos no negativos $w(S)$ sobre los patrones exactos satisfacen
$$
 \left|\sum_{S\supseteq A} w(S)-1/d_A\right|\le\xi/d_A
       \quad(d_A\le D),\qquad
 \sum_{S\supseteq A}w(S)\le 3/d_A\quad(d_A>D).
$$
Incluyo $A=\varnothing$, permitiendo que inicialmente la masa difiera de uno. Mezclo $w$ en proporción $1-\theta$ con la ley independiente $w_0$ en proporción $\theta\in(0,1)$, obteniendo $w_1$. Defino
$$
 r_A=1/d_A-\sum_{S\supseteq A}w_1(S)\quad(d_A\le D),\qquad
 c(S)=\sum_{\substack{A\supseteq S\\d_A\le D}}(-1)^{|A\setminus S|}r_A.
$$
Para $d_A\le D$ la corrección de su momento es $r_A$, invirtiendo en cada intervalo de subconjuntos, y para $d_A>D$ es cero. Además
$$
 |c(S)|\le \frac{\xi}{d_S}\prod_{p\in\mathcal P}(1+1/p)
          \le\frac{\xi K_{\mathcal P}}{d_S},\qquad
 w_0(S)\ge\frac{1}{d_S K_{\mathcal P}}.
$$
Con $\xi K_{\mathcal P}^2\le\theta$, la ley $w_1+c$ domina puntualmente a $(1-\theta)w$, tiene masa uno y satisface (21).

### 6.2. Una medida armónica con paridad

Fijo $0<a<\eta$ y pongo $Y=M^a$, $\mathcal P=\{p:Y<p\le M^b\}$, $N_0=M^{1+2\eta}$ y $N_1=M^{1+3\eta}$. Para $N_0<n\le N_1$ tomo masa
$$
          \frac{1-f(n)}{\eta L n},\qquad f(n)=(-1)^{\#\{p>Y:p\mid n\}}.   \tag{23}
$$
Se cuentan factores primos **distintos**, incluidos los mayores que $M$. Proyecto a $S=\{p\in\mathcal P:p\mid n\}$. En esta construcción $n$ es solo una variable auxiliar para fabricar pesos.

Si $d=d_A>D$, el momento es a lo sumo $2(\eta L+1)/(\eta L d)$ por suma armónica de los múltiplos, también si $N_0/d<1$. Si $d\le D$, el término de (23) sin $f$ vale $(1+o(1))/d$ uniformemente, pues $N_0/d\ge M^\eta$. En el otro término sustituyo $f(dm)$ por $f(d)f(m)$. El error relativo a $1/d$ tiende a cero uniformemente porque los $m$ con un factor común cuestan a lo sumo $O(\sum_{p\mid d}1/p)=O_{\eta,a}(M^{-a})$ tras dividir la masa armónica por $\eta L$. En efecto, por primo la suma de los recíprocos de esos múltiplos es $\le(\eta L+1)/p$.

Para $0\le u\le1+3\eta$ se cumple uniformemente
$$
 \frac1L\sum_{m\le M^u}\frac{f(m)}m
    =\sum_{j\ge0}\frac{(-2)^j}{j!}
         \int_{v_i\ge a} (u-\textstyle\sum_i v_i)_+
                                      \prod_i\frac{dv_i}{v_i}+o(1)
    =\int_0^u\rho(r/a)\rho((u-r)/a)\,dr+o(1),                           \tag{24}
$$
donde
$$
 \rho(x)=\sum_{j\ge0}\frac{(-1)^j}{j!}
      \int_{\substack{v_i\ge1\\\sum_i v_i\le x}}\prod_i\frac{dv_i}{v_i}
                 \qquad(x\ge0)
$$
es la función de Dickman, con término vacío uno. En (24) el término vacío es $u$. Para la primera igualdad, desarrollo $f(m)$ como producto de $1-2\,1_{p\mid m}$ para los primos $p>Y$ hasta $M^{1+3\eta}$. La suma armónica sobre los múltiplos de cada producto da el factor positivo con error $O(1/L)$ tras extraer los recíprocos del producto. Solo hay $\le(1+3\eta)/a$ factores por término. La masa de las tuplas es acotada para $a,\eta$ fijos por (6) y las repeticiones añadidas al pasar a potencias de la medida cuestan $o(1)$ por $\sum_{p>Y}p^{-2}=o(1)$. La sustitución por las integrales es uniforme, ya que el factor positivo es acotado y de variación acotada en cada variable y (6) controla las acumuladas. Para la segunda igualdad se multiplican las dos series finitas tras el cambio de escala. Dados los dos juegos de variables, la longitud disponible para $r$ es $(u-\sum v_i)_+$ y se suman los coeficientes binomiales.

Para justificar la pequeñez necesaria, $\rho=1$ hasta 1 y $x\rho'(x)=-\rho(x-1)$ para $x>1$. En cada integral se deriva en la cara $\sum v_i=x$ y se multiplica por $\sum v_i$, cancelando por turno cada denominador. Queda la integral en las demás variables hasta $x-1$ y el factor $j$. Esto se puede hacer por tramos entre enteros y extender por continuidad la identidad integrada
$$
                 x\rho(x)=\int_{x-1}^{x}\rho(w)\,dw\quad(x\ge1).
$$
Un primer cero contradiría esa identidad. Así $\rho$ es positiva y decrece después de 1. Por iteración $\rho(x)\le 1/\lfloor x\rfloor!$. En (24), si $u\ge\eta$, al menos uno de los dos argumentos es $\ge\eta/(2a)$. En ambos extremos $u=\log(N_i/d)/L$ se aplica esta cota. Para $M$ suficientemente grande en función de $a,\eta$ se puede tomar en §6.1
$$
              \xi=\frac{4}{\eta\,\lfloor\eta/(2a)\rfloor!}.
$$
Por (6), $K_{\mathcal P}\to b/a$. Fijados $\eta,\theta$ se puede tomar $a$ tan pequeño como haga falta para que la corrección sea legítima.

### 6.3. Cuánta masa queda cerca de cero

En (23) tomo $n=mp$ donde $m\le M^\eta$ tiene todos los factores $\le Y$ y $N_0/m<p\le N_1/m$. Ese primo es $>M^b$ y es el único factor $>Y$. No hay repetición de los enteros, $1-f(n)=2$ y $S=\varnothing$. Uniformemente en $m$, por (6) la suma de $1/p$ en ese intervalo es al menos $\eta/(1+3\eta)+o(1)$. La suma de $1/m$ sobre **todos** los $Y$-lisos es $K(Y)$. Bajo los pesos normalizados la esperanza de $\log m$ es
$$
                 \sum_{p\le Y}\frac{\log p}{p-1}=aL+O(1)
$$
por las series geométricas y §2. Por Markov la restricción $m\le M^\eta$ deja al menos $(1-a/\eta-o(1))K(Y)$. Tras la corrección, la probabilidad de $S=\varnothing$ es por tanto al menos
$$
          \left(\frac{2(1-\theta)(1-a/\eta)}{1+3\eta}-o(1)\right)
                              \frac{K(Y)}{L}.
$$
Completo $p\le Y$ de forma independiente y $p>M^b$ como en §5.2. Para $0\le s\le a$, la probabilidad de que el producto en $p\le Y$ sea $\le M^s$ es
$$
         \frac1{K(Y)}\sum_{d\le M^s}\frac{\mu^2(d)}{\varphi(d)}
                \ \ge\ \frac{sL}{K(Y)}
$$
por la agrupación por radical de §3. La probabilidad de que el evento común alto no ocurra tiende a uno. Resulta
$$
 \liminf_M\Pr(V\le s)\ge C s,\qquad
 C=\frac{2(1-\theta)(1-a/\eta)}{1+3\eta},\qquad 0\le s\le a.             \tag{25}
$$
Para $0<t<Ca$, $B_+(t)\le\int_0^t r/C\,dr=t^2/(2C)$. Basta tomar sucesivamente una partición fija de $[0,t]$, cotas de los cuantiles por la derecha con un margen arbitrario dentro de $[0,a]$, y refinar. La ley sirve para todos los puntos de la partición. Primero se eligen $\eta,\theta$ pequeños y después $a$ mucho menor, con $C$ tan próximo a 2 como se desee. Se mantiene $a>0$ fijo al hacer crecer $M$. Junto con (20) se obtiene (22).

## 7. Obstrucciones de los momentos en intervalos explícitos de $t$

La construcción anterior toma $t$ muy pequeño en función del margen. Doy dos modelos adicionales para eliminar esa restricción. Obtengo
$$
 \begin{aligned}
 B_+(t)&<0{,}423\,t^2 && (0<t\le0{,}296),\\
 B_+(t)&<0{,}429\,t^2 && (0<t\le0{,}47),\\
 B_+(t)&\le t+e^{-t}-1 && (0<t\le\log 2),\\
 B_+(t)&\le t-\tfrac12 && (\log 2\le t<1).
 \end{aligned}                                                         \tag{26}
$$
La primera línea cubre todo $0<t\le0{,}18$. En particular es menor que $t^2/(2\cdot1{,}16125)$ en ese intervalo. La comparación numérica con la pregunta posterior de B-367 no presupone su implicación para el #688.

### 7.1. Truncar los momentos de una sola franja

Pongo $a=1/4$, $Y=M^a$. En $\mathcal P=\{p:Y<p\le\sqrt M\}$ prescribo los momentos $m_A=1/d_A$ si $d_A\le D$ y cero en los demás casos. Los pesos exactos son
$$
               w(S)=\sum_{A\supseteq S}(-1)^{|A\setminus S|}m_A .
$$
En efecto, la inversión recupera los momentos. Hay que comprobar positividad. Si $d_S>D$ el peso es cero. En los demás casos, después de sacar $1/d_S$, el término de orden cero es uno y el de orden uno tiene módulo $\le\lambda_M=\sum_{p\in\mathcal P}1/p=\log 2+o(1)$. Al pasar de orden $j$ al siguiente, la masa sin signo se multiplica a lo sumo por $\lambda_M/(j+1)$, suprimiendo un primo de cada extensión. Por tanto $w(S)\ge(1-\lambda_M)/d_S$ y para $M$ grande se tiene una ley que satisface (21).

Para el vacío conservo los cuatro términos de órdenes 0 a 3. Todas las parejas entran y la diagonal cuesta $o(1)$. El término cúbico sin signo, al hacer primero $M\to\infty$ y después $\eta\downarrow0$, tiende a
$$
 \frac16\int_{\substack{1/4\le u_i\le1/2\\\sum_{i=1}^3u_i\le1}}
                      \prod_{i=1}^3\frac{du_i}{u_i}
 \le\frac1{12}\int_0^1\frac{r^2}{1+r}\,dr
 =\frac{\log2-1/2}{12}.
$$
Se aplica (6) con borde de medida nula y se quitan las repeticiones por suma de cuadrados. Para la desigualdad sustituyo $x_i=4u_i-1$ y uso $\prod(1+x_i)\ge1+r$, $r=\sum x_i$. Así en ese orden de límites
$$
 \liminf_{\eta\downarrow0}\liminf_M w(\varnothing)
 \ \ge\ 1-\log 2+(\log 2)^2/2-(\log 2-1/2)/12>0{,}530 .
$$
También $p w(\{p\})\ge0{,}306$ eventualmente para cada etiqueta en la franja. Completo independientemente $p\le Y$ y $\sqrt M<p\le M^b$ y aplico §5.2 al resto. La probabilidad de evitar la franja intermedia $\sqrt M<p\le M^b$ tiende a $(1/2)/b$, que tiende a uno en el límite exterior.

### 7.2. Una estimación elemental del producto

Para evitar usar una constante externa, demuestro $K(Y)\le(1{,}79+o(1))\log Y$. Sea $F_Y(x)$ la suma de $1/m$ sobre los $Y$-lisos $\le Y^x$, dividida por $\log Y$. Para $0\le x\le3$,
$$
 F_Y(x)\le x-\int_1^{\max(x,1)}\frac{x-r}{r}\,dr
                            +(x-2)_+^3/12+o(1).                         \tag{27}
$$
Hasta $x=2$ hay igualdad salvo el error. Por inclusión y exclusión se descuenta una vez la presencia de cada primo mayor que $Y$. Para las parejas se añade a lo sumo $\frac12\int_{r,s\ge1}(x-r-s)_+\,dr\,ds=(x-2)_+^3/12$ tras retirar los denominadores $rs\ge1$. Las sustituciones usan la suma armónica y (6), igual que en (24), de modo uniforme. Para $m$ con ley proporcional a $1/m$ en todos los $Y$-lisos se tiene $\mathbb E(\log m/\log Y)=1+o(1)$ como en §6.3. Integrando su probabilidad de exceder $x$ hasta 3,
$$
 1+o(1)\ge3-\frac{\log Y}{K(Y)}\int_0^3 F_Y(x)\,dx .
$$
Por (27), $\limsup K(Y)/\log Y\le(17/2-(9/2)\log3+1/48)/2<1{,}79$.

Para $0\le v\le1/2$ sea $E(v)=0$ si $v\le a$ y
$E(v)=v\log(v/a)-v+a$ si $a<v\le1/2$. El producto de los aciertos independientes en $p\le Y$ tiene probabilidad de ser $\le M^v$ al menos $(v-E(v)+o(1))L/K(Y)$, por agrupar los $Y$-lisos en (27) por radical. En el caso de un solo acierto medio $p\le M^v$ se pide al producto pequeño ser $\le M^{v-u_p}$, con $0\le v-u_p\le a$. Sumando esta última minoración, (6) da $\sum_{Y<p\le M^v}(v-u_p)/p=E(v)+o(1)$ para $v>a$. En consecuencia
$$
 \liminf_{\eta\downarrow0}\liminf_M\Pr(V\le v)\ge
  \frac{4}{1{,}79}\big(0{,}530\,v-(0{,}530-0{,}306)E(v)\big).
$$
El miembro derecho es cóncavo y domina la poligonal por los nodos
$$
 (0,0),\qquad (1/4,0{,}296),\qquad (3/8,0{,}430),\qquad(1/2,0{,}543).
$$
Como en (25), la integral de la inversa $q$ de la poligonal hasta $t$ mayora $B_+(t)$ para $t<0{,}543$. Se usan mallas finitas comunes y la elección de $\eta$ puede depender de la malla. La razón de esa integral a $t^2$ es creciente en sentido amplio porque vale $\int_0^1 r\,q(rt)/(rt)\,dr$ y $q$ es convexa con $q(0)=0$. En el primer tramo vale $(1/4)/(2\cdot0{,}296)<0{,}423$, y en $0{,}47$ es $<0{,}429$.

### 7.3. Proyección sin el signo

Tomo las etiquetas $p\le M^b$ de §5.2 y la proyección armónica de §6.2 con pesos $1/(\eta L n)$ en vez de (23). En §6.1 se puede usar $\xi=O(M^{-\eta}/(\eta L))$ por la suma armónica de los múltiplos hasta $D$, pues $N_0/D=M^\eta$. En los productos mayores sigue valiendo el tope $3/d$. Como $K(M^b)\ll L$, se puede tomar $\theta=M^{-\eta/2}$. Así se obtiene (21).

Si $n=mp$ con $m\le M^v$, $0\le v\le1/2$ y $N_0/m<p\le N_1/m$, entonces $p>M^b$ y los demás factores son $\le M^{1/2}$. La representación es única. En ausencia del evento común alto $V\le v$. La masa de estos $n$ es al menos
$$
 \frac1{\eta L}\sum_{m\le M^v}\frac1m
       \left(\frac{\eta}{1+3\eta-\log m/L}+O_\eta(1/L)\right)
       =\int_0^v\frac{du}{1+3\eta-u}+o(1)
$$
por (6) y $\log(x/y)\ge (x-y)/x$ para $x\ge y>0$. La corrección y el evento alto cuestan $o(1)$. Al tomar $\eta\downarrow0$, el cuantil hasta $t<\log2$ queda mayorado en el límite por $1-e^{-t}$. Integrando se obtiene la tercera línea de (26). Para el extremo y los $t$ mayores, observo que antes del evento alto la masa total de los pesos de las etiquetas bajas es $b+o(1)$ en esperanza, por (21). La función de coste mínimo por fracción de sitios en esa parte es convexa, al ser integral de un cuantil creciente. Se puede seleccionar íntegramente fuera del evento alto para cada $t<1$ fijo, ajustando la fracción en un factor $1/(1-M^{-\eta})=1+o(1)$. Interpolo entre un $t'<\log2$ y el extremo de masa uno de la ley baja. Tomo sucesivamente $M\to\infty$, $\eta\downarrow0$ y $t'\uparrow\log2$. La cuerda de $(\log2,\log2-1/2)$ a $(1,1/2)$ da la última línea de (26).

En particular, $(t+e^{-t}-1)/t^2=\int_0^1(1-r)e^{-rt}\,dr$ decrece y en $t=0{,}47$ ya es menor que $0{,}431$. En el tramo final $(t-1/2)/t^2\le1/2$. Los momentos de (18) dejan por debajo de $1/(e-1)$ todo el rango de $t$ en unidades de $t^2$.

## 8. El extremo de conjuntos casi completos

Aquí los momentos permiten precisar el error de [B-357 §6](../denominadores_intervalos/informe.md). Para $\epsilon\downarrow0$ obtengo
$$
 \frac12-\frac{\sqrt\epsilon}{6}-O(\epsilon)
   \ \le\ B_-(1-\epsilon)\ \le\ B_+(1-\epsilon)
   \ \le\ \frac12-\frac{\sqrt\epsilon}{6}-\frac{\epsilon}{3}.             \tag{28}
$$
La primera cota vale también para $G_-$, que es lo afirmado en (3). La última se construye solo en (18).

### 8.1. La cota inferior

Trabajo con (18). Para intervalos de exponentes contenidos en $(0,1]$ uso los pesos $u_p I_p$. La suma esperada de los pesos de una franja fija de longitud $a$ es $a+o(1)$ por §2. La media del producto sumado en tuplas ordenadas de primos **distintos**, uno en cada una de hasta tres franjas, es el producto de las longitudes más $o(1)$ si los extremos superiores suman a lo sumo uno. En efecto, la suma de $\prod u_p/p$ pierde $o(1)$ por las diagonales, pues $\sum u_p^2/p^2\ll1/L^2$. El error de $1/M$ en cada tupla cuesta $o(1)$ por $\pi(M^v)\ll_v M^v/L$ con extremos $v>0$ fijos.

Sea $U$ la masa descartada de probabilidad $\epsilon$ y $\mathbb E_U Z=\mathbb E[1_U Z]$, sin normalizar. Se puede partir un átomo. A $\epsilon$ fijo usaré un número finito de franjas. En las cuentas siguientes omito $o_M(1)$, tomando si hace falta una subsucesión donde todas las medias acotadas y las probabilidades utilizadas tienen límite. Sea $H$ la suma en $(1/3,1/2]$, de anchura $\mu_0=1/6$. Para cualquier subfranja de anchura $d$ con suma $H'$,
$$
  (\mathbb E_U H')^2\le\epsilon\mathbb E_U (H')^2
       \le\epsilon(d^2+\tfrac12\mathbb E_U H'),\qquad
  \mathbb E_U H'\le d\sqrt\epsilon+\epsilon/2 .                         \tag{29}
$$
La parte sin diagonal está acotada por su media en toda la ley. Defino $\Delta=\mu_0\sqrt\epsilon+\epsilon/2-\mathbb E_U H\ge0$. Hay que evitar que las franjas inferiores consuman a la vez un error mucho mayor que $\epsilon$ y que $H$ alcance casi el tope de (29).

Para $s=2^{-j}/12$, $j\ge0$, con $s\ge64\sqrt\epsilon$, tomo $H_s$ en $(1/3,1/3+s]$ y $L_s$ en $(1/3-4s,1/3-2s]$. Aplicando (29) al resto de $H$ se tiene $\mathbb E_U H_s\ge s\sqrt\epsilon-\Delta$. Por ello
$$
 \mathbb E_U(H_s-s/\sqrt\epsilon)^2
 \le \tfrac12(s\sqrt\epsilon+\epsilon/2)+2s\Delta/\sqrt\epsilon .
$$
En particular, para $R_s=U\cap\{H_s<s/(2\sqrt\epsilon)\}$,
$$
                 \Pr(R_s)\le 8(\epsilon^{3/2}+\sqrt\epsilon\,\Delta)/s . \tag{30}
$$
Fuera de $R_s$ en $U$, las parejas sin diagonal de $H_s$ pesan al menos $H_s(H_s-1/2)\ge s^2/(8\epsilon)$. El producto de esas parejas por $L_s$ tiene media $2s^3$, pues los tres extremos suman uno exactamente. Se sigue $\mathbb E_{U\setminus R_s}L_s\le16s\epsilon$.

En $R_s$ uso las ternas sin repeticiones de $L_s$. Su peso domina $(L_s-2/3)_+^3$, porque cada etiqueta retirada cuesta a lo sumo $1/3$ y se retiran a lo sumo dos al elegir el siguiente término. Así Hölder da
$$
          \mathbb E_{R_s} L_s
             \le 2s\Pr(R_s)^{2/3}+\Pr(R_s).
$$
Los $s$ usados cubren por sus franjas inferiores $(0,1/3-2s_{\min}]$ para $\epsilon$ suficientemente pequeño. El resto hasta $1/3$ cuesta $O(\epsilon)$ por (29), cuya prueba vale para toda franja bajo la raíz, ya que $s_{\min}<128\sqrt\epsilon$. En (30) la suma de las probabilidades es $\le(\epsilon+\Delta)/4$ porque $\sum 1/s\le2/s_{\min}$. La suma de $2s\Pr(R_s)^{2/3}$ es
$$
           O(\epsilon+\epsilon^{1/3}\Delta^{2/3})
             \le \Delta/4+O(\epsilon)
$$
por $\sum s^{1/3}\ll1$ y la desigualdad de Young. Por tanto el coste descartado hasta la raíz es a lo sumo $\mu_0\sqrt\epsilon+O(\epsilon)$ al restar $\Delta$ en la franja de $H$. La masa total hasta la raíz es $1/2$ en el límite. Descartar en la minoración los primos mayores prueba la primera parte de (28). Como variante para todo $t$, la suma hasta la raíz tiene varianza $1/8+o(1)$ por las parejas y $\sum_{p\le\sqrt M}u_p^2/p\to1/8$ por sumación parcial. Cauchy con $J-t$ da también $B_-(t)\ge t/2-\sqrt{t(1-t)/8}$.

### 8.2. Una ley que concentra las parejas

Uso §5.2. En la franja $1/3+\eta<u_p\le1/2$ tomo un evento de probabilidad $\beta=(\epsilon-M^{-\eta})/(1-M^{-\eta})>0$ para $M$ grande. En él uso aciertos independientes de probabilidades $1/(p\sqrt\beta)$. Fuera de él asigno a cada patrón de un solo acierto en $p$ masa **incondicional** $(1-\sqrt\beta)/p$ y al patrón vacío toda la masa restante. Cabe, pues $\sum 1/p\le\log(3/2)+o(1)<1$ y $1-\sqrt\beta\le1-\beta$. Las marginales son $1/p$, las parejas tienen probabilidad $1/(pq)$ y las ternas ya tienen producto $>M^{1+3\eta}$. Para $j\ge3$ la probabilidad es $\beta^{1-j/2}/\prod p_i\ll_\epsilon M^{-1-3\eta}$, pues cada factor adicional cuesta a lo sumo uno. Se cumple (21). Todas las demás etiquetas hasta $M^b$ se toman independientes de esta franja y entre sí.

Fuera de ambos eventos excepcionales queda exactamente la fracción $1-\epsilon$. No hay aciertos altos allí. La franja concentrada de longitud $1/6-\eta$ retiene el factor $1-\sqrt\beta$ en su media antes de descartar el evento alto. Las demás etiquetas bajas tienen anchura total $1/3+2\eta$ y retienen el factor $1-\epsilon$ tras ambos descartes. Al tomar $M\to\infty$ y luego $\eta\downarrow0$ resulta la última cota de (28). La probabilidad condicional elevada de tres o más etiquetas en los mismos sitios no está vinculada en este modelo a diferencias de enteros.

## 9. Obstrucción **entera** para los momentos de las clases elegidas

La objeción de que en (18) se repartían fracciones de un sitio se puede evitar si se conservan las intersecciones de las clases **marcadas**. Doy una construcción distinta que conserva incluso las potencias y parte de la geometría. Es relevante para decidir qué información extra debería usar una cota inferior de $0{,}43058t^2$.

### 9.1. Enunciado

Fijo $\delta=1/200$, $B=M^{1/2+\delta}$, $H=\lfloor M/B\rfloor$. En los $M$ sitios de $I$ asigno para cada $p\le M$ indicadores $I_{p^j}(x)$ anidados, $j\ge1$. Para $d$ con primos hasta $M$ sea $I_d=\prod_{p^j\parallel d}I_{p^j}$, $I_1=1$. Hay tablas enteras, para todo $M$ grande, con estas propiedades.

* Hasta $B$ son **clases auténticas** $I_{p^j}(x)=1_{p^j\mid x-z_p}$ en los enteros, con el mismo $z_p$ en todas las potencias.
* Para todos los productos, sin restricción de número de factores,
  $$
           \lfloor M/d\rfloor\le\sum_{x\in I} I_d(x)\le\lceil M/d\rceil.  \tag{29a}
  $$
  Si interviene un primo $>B$, la igualdad con el piso vale para los productos con un único primo alto a exponente uno y también cuando hay alguna potencia alta de orden $\ge2$.
* Para $p>B$ los aciertos se enumeran por índices $1\le i\le\lfloor M/p\rfloor$. En el sitio $x_{p,i}$, para todo $q\le B$ y toda potencia suya,
  $$
     I_{q^j}(x_{p,i})=1_{q^j\mid i},\qquad
     |x_{p,i}-ip|\ll ip\,M^{-3\delta/4}.                                \tag{29b}
  $$
  El conjunto de **todos** los sitios altos tiene tamaño $o(M)$. Los índices se asignan en la construcción. No se exige que ordenen los sitios de menor a mayor.
* Para cada $0<t\le0{,}29$ fijo se pueden lograr además, con $V=\sum u_p I_p$,
  $$
        \limsup_{M\to\infty}
        \frac1M\min_{|T|=\lfloor tM\rfloor}\sum_{x\in T} V(x)
                              \ \le\ \frac{50}{117}t^2
                      \ <\ \frac{t^2}{2\cdot1{,}16125}.                 \tag{29c}
  $$
  El límite superior corresponde a una elección de tablas para esos tamaños. La selección de los sitios es entera.

Lo que falta es que los $x_{p,i}$ de un mismo primo alto formen la clase real de paso $p$. El error relativo de (29b) no implica congruencia. Tampoco se garantiza (18) para todas las elecciones alternativas de restos en los primos altos. Los modelos de §§5–8 y de este apartado retienen información diferente.

### 9.2. Reservar muchas copias de cada patrón de valuaciones

Escribo $R=L^8$. En los primos hasta $B$ elijo las clases así.

* Para $q\le R$ pongo $z_q=0$ salvo $z_2=1$. Para $M^{1/4}<q\le\sqrt M$ pongo $z_q=0$.
* Para $R<q\le M^{1/4}$ y $\sqrt M<q\le B$ sorteo $z_q$ uniformemente módulo $q^{\lfloor L/\log q\rfloor+1}$, de modo independiente entre primos. Fijo cualquier representante entero para las consultas de orden superior.

Para $1\le i\le H$ divido $I$ en $J_i=\lfloor M^{1/2-\delta/4}/i\rfloor$ bloques consecutivos de longitudes que difieren a lo sumo en uno. Con probabilidad tendente a uno, **en cada bloque de cada $i$** hay
$$
     \gg M^{1/2+\delta/4}/L
     \quad\text{sitios con}\quad v_q(x-z_q)=v_q(i)\quad(q\le B),         \tag{30a}
$$
con $v_q(0)=+\infty$. Los conjuntos candidatos de distintos $i$ son disjuntos, pues los primos de $i$ están todos bajo $B$ y el perfil determina $i$.

Para probarlo fijo $i$ y un bloque. Condiciono los sorteos que intervienen en $i$ a sus primeros $v_q(i)$ dígitos. Los sitios con las divisibilidades mínimas requeridas son una progresión de paso $i$ por el resto chino. Hay $N\asymp M^{1/2+\delta/4}$ de ellos. En los índices consecutivos de esa progresión se debe evitar una clase por cada $q\le B$, para no ganar el siguiente dígito. Para $q\mid i$ se divide primero la diferencia por $q^{v_q(i)}$ y el paso que queda es unidad módulo $q$. En los primos sorteados la clase por evitar sigue siendo uniforme independiente tras el condicionamiento.

Primero trato los primos deterministas. Sea $P_R=\prod_{q\le R}(1-1/q)\gg1/\log R$. En los $N$ índices, evitar estas clases deja
$$
               (P_R+o(1/\log R))N+O(M^{o(1)}).
$$
También se tiene esta fórmula con $N/q$ en lugar de $N$ al exigir la clase de **un** primo $M^{1/4}<q\le\sqrt M$, de manera uniforme. En efecto, uso los dos truncamientos consecutivos de inclusión y exclusión de órdenes $k$ y $k+1$, $k=\lfloor(\log L)^2\rfloor$. Los signos opuestos de las cotas se siguen al sumar los binomiales alternos del número de aciertos. Los errores de redondeo cuestan $(1+R)^{k+1}=M^{o(1)}$ por el resto chino. La cola de la media independiente está acotada por $\sum_{j\ge k}(\sum_{p\le R}1/p)^j/j!=o(1/\log R)$ por (6). Al descontar por suma todas las clases de la franja determinista superior se paga a lo sumo $(\log2+o(1))NP_R+M^{1/2+o(1)}$. Quedan $\gg N/\log R$ candidatos.

La supervivencia esperada frente a las demás clases vale por lo menos $K(R)/K(B)\gg\log R/L$ porque $K(R)\ge\sum_{j\le R}1/j$. La esperanza del número final es $\gg N/L$. Alterar un sorteo de un primo $q$ cambia el número en a lo sumo $c_q=2(N/q+1)$. Así
$$
             \sum c_q^2\ll N^2/R+B\ll N^2/R .
$$
La probabilidad de perder más de la mitad de la esperanza es $\le\exp(-c L^6)$ para una constante $c>0$. Para comprobar la desigualdad usada, al revelar las variables independientes en orden, cada incremento de la esperanza condicional tiene media condicional cero y módulo $\le c_q$. Por convexidad, su momento exponencial a parámetro $s$ es a lo sumo $\cosh(s c_q)\le\exp(s^2 c_q^2/2)$. Iterar, aplicar Markov y minimizar en $s$ da $\exp(-r^2/(2\sum c_q^2))$ para la desviación inferior $r$. Todo el cálculo es uniforme en los dígitos prefijados. Al quitar el condicionamiento y sumar los fallos sobre $\sum_i J_i\ll M^{1/2-\delta/4}L$ bloques se prueba (30a).

### 9.3. Asignar las filas altas

Por (6) elijo un primo $K_0$ con $\sqrt M<K_0\le M^{1/2+\delta/8}$. En cada bloque $j$ de cada $i$ reservo $K_0$ sitios distintos de (30a), uno $x(i,j,y)$ por $y\in\mathbb F_{K_0}$. Hay suficientes pues $M^{\delta/8}/L\to\infty$. En total se reservan
$$
                K_0\sum_i J_i\ll M^{1-\delta/8}L=o(M)
$$
sitios distintos. Cada primo $p>B$ recibe una pareja distinta $(a_p,b_p)\in\mathbb F_{K_0}^2$, posible por $K_0^2>M$. Para $1\le i\le\lfloor M/p\rfloor$, sea $j(i,p)$ el bloque de $i$ que contiene $ip$. Defino
$$
                  x_{p,i}=x(i,j(i,p),a_p i+b_p).
$$
Estos son todos los aciertos de $p$. Para $j\ge2$ tomo $I_{p^j}=0$. La longitud de un bloque es $O(i M^{1/2+\delta/4})$, que prueba la precisión relativa de (29b). El resto de (29b) se sigue de (30a). Las filas de dos primos altos distintos se cortan en a lo sumo un sitio. En efecto, compartir un sitio exige el mismo $i$, el mismo bloque y el mismo valor de las dos rectas. Los $i$ son distintos en el cuerpo porque $H<K_0$.

Los productos de primos bajos con sus potencias cumplen (29a) por el resto chino. Para $p>B$ y $d$ con todos los primos bajos, los aciertos comunes de $p$ y $d$ se dan en los índices divisibles por $d$, en número $\lfloor M/(pd)\rfloor$. En los demás casos el producto es $>M$ y basta la intersección de tamaño a lo sumo uno o la ausencia de potencias altas. Esto da (29a) incluso cuando $d$ tiene muchas cifras.

### 9.4. La cola baja de la tabla y un fallo distinguible

La fracción de $I$ que evita las clases cero de $M^{1/4}<q\le\sqrt M$ supera $0{,}530$ eventualmente. Uso los términos hasta las ternas como en §7.1, esta vez para múltiplos reales. En parejas se pagan $O(\pi(\sqrt M)^2/M)=o(1)$ por los pisos y en ternas basta la mayoración por los recíprocos de productos $\le M$. Las de producto $>M$ no tienen múltiplo en $I$. Se obtiene la misma integral de §7.1 con la condición de suma $\le1$.

Por ahora ignoro los primos $\le R$ y los $>B$. En cada sitio de esa fracción, para $0<v\le1/4$, la probabilidad de coste $\le v$ es al menos la de evitar la franja sorteada superior y tener producto hasta $M^v$ en la inferior. El primer factor tiende a $(1/2)/(1/2+\delta)=1/1{,}01$. Para el segundo, incluso añadiendo indicadores independientes de parámetros $1/q$ hasta $R$, se tiene por §6.3 la cota $vL/K(M^{1/4})$. En consecuencia la fracción esperada en todo $I$ supera en el límite inferior
$$
                 \frac{4\cdot0{,}530}{1{,}79\cdot1{,}01}v>1{,}17v .
$$
La concentración de §9.2 con $N=M$ sirve para cualquier margen fijo, pues cambiar una clase altera la cuenta en a lo sumo $2(M/q+1)$. Por tanto se consiguen a la vez (30a) y las cuotas en toda malla fija de tales $v$. Al restaurar los primos hasta $R$ se añade un peso medio $O((\log R)/L)=o(1)$ por §2, de modo que basta aplicar primero la cuenta con $v$ ligeramente menor y usar Markov. Restaurar los primos altos afecta como máximo a los $o(M)$ sitios reservados. Puesto que $1{,}17/4>0{,}29$, el argumento de particiones de §4.2 da (29c) integrando $r/1{,}17$. Cada partición prueba la cota correspondiente para todo $M$ suficientemente grande. Se puede escoger la tabla de coste mínimo entre las que cumplen la construcción en cada tamaño.

Una violación precisa es la siguiente. Para una fila alta de longitud $\ge R$, si la enumeración fuese $r+p(i-1)$ con $1\le r\le p$, el acierto en el índice $q$ de cada primo $q\le R$ impondría $r-p\equiv z_q\bmod q$. Los primos impares hasta $R$ fuerzan $r=p$, pues su producto excede $M$. Para verlo, $\sum_{\sqrt R<q\le R}\log(q)/q=\tfrac12\log R+O(1)$ y se multiplica por $\sqrt R$. El primo 2 exige en cambio $r-p$ impar. Hay filas de esa longitud, por ejemplo para $B<p\le M^{3/5}$ cuando $M$ es grande. Las frecuencias enteras de todos los productos marcados y el respeto de los índices bajos dentro de cada fila alta no garantizan la congruencia entre etiquetas. Este ejemplo tampoco atribuye a las clases auténticas la cota superior (29c).


## 10. Una tabla entera que conserva cada visita a las clases bajas

Doy una segunda construcción entera. En §9 se comprimían todas las filas altas, pero la lectura de los perfiles por índices ya detectaba un fallo. Aquí comprimo solo la parte pertinente para la cola baja. Esto permite conservar el orden, la lectura auténtica de cada perfil en cada índice y los redondeos en muchos intervalos a la vez.

### 10.1. Qué datos se conservan

Conservo $\delta,B,R$ y la elección de las clases bajas de §9.2. Escribo
$$
 \sigma=\delta/2,\qquad \xi=\sigma/4,\qquad
 \Delta=\lfloor M^{1/2+\sigma}\rfloor,\qquad
 W=\operatorname{mcm}(1,\ldots,\lfloor L/\log L\rfloor).
$$
Por §2, $\log W=O(L/\log L)=o(L)$, sumando también las potencias. Antes de construir la tabla se pueden fijar hasta $M^\xi$ cortes enteros $\mathcal E\subset[0,M]$, incluyendo $0,M$. Parto de todas las clases verdaderas hasta $B$ y de la clase cero **auténtica** para cada $p>B$. Esta última visita los sitios $ip$, $1\le i\le\lfloor M/p\rfloor$. Dejaré intactos los indicadores bajos y moveré los altos a sitios $x_{p,i}$ de forma que

1. $0\le ip-x_{p,i}<\Delta<p$, $x_{p,i}\equiv ip\bmod W$. Los índices son el orden creciente real. En **cada** índice se cumple
   $$
       1_{q^j\mid x_{p,i}-z_q}=1_{q^j\mid ip-z_q}
                     \quad(q\le B,\ j\ge1).                              \tag{31}
   $$
   Esto conserva cualquier consulta conjunta de aciertos o fallos de las clases bajas marcadas a lo largo de una fila alta, incluso con las potencias, y cualquier resto módulo $W$.
2. En **cada** intervalo $(a,b]\subset[0,M]$ con extremos enteros y $a\in\mathcal E$ o $b\in\mathcal E$, se cumple para todos los productos de (29a)
   $$
      \lfloor (b-a)/d\rfloor
          \le\sum_{a<x\le b}I_d(x)
          \le\lceil (b-a)/d\rceil .                                     \tag{32}
   $$
   En particular vale en todo prefijo y sufijo. Sin la condición de un extremo fijado, el error respecto a $(b-a)/d$ es $<2$ por diferencia de prefijos.
3. Se mantiene la cota superior (29c) para la **tabla modificada**. Las clases genuinas de partida solo se usan para generar los datos de (31). La tabla final deja de ser un sistema de clases altas de paso $p$.

### 10.2. Qué sitios interesa mover

En las elecciones de §9.2 prefijo para cada $q\le B$ los primeros $h_q=\lfloor L/\log q\rfloor+1$ dígitos, deterministas o sorteados como allí. Añado un dígito más que evite todo $x\in I$, posible porque como máximo un sitio coincide a nivel $h_q$. Tomo representantes enteros. Escribo
$$
       D_0(x)=\prod_{q\le B}q^{v_q(x-z_q)},\qquad
       D_R(x)=\prod_{q\le R}q^{v_q(x-z_q)} .
$$
No hay factores infinitos. Por (10) y §2, uniformemente en todas las elecciones, el peso medio de $\log D_0(x)/L$ sobre el de primeros aciertos bajos difiere en $O(1/L)$, y la media de $\log D_R(x)/L$ es $o(1)$. Por tanto $\#\{D_R>M^\xi\}=o(M)$. Llamo activos a los sitios $D_0\le M^{1/4}$. En ellos no se acierta ningún primo de la franja determinista $M^{1/4}<q\le\sqrt M$. El argumento de §9.4 con Markov y un margen arbitrario da en probabilidad, para cada malla finita de $0<v\le1/4$,
$$
            \#\{x:D_0(x)\le M^v\} \ \ge\ 1{,}17v M                     \tag{33}
$$
simultáneamente con probabilidad tendente a uno.

Excluyo de los movimientos todas las filas $p>B$ para las que
$$
          p\mid E+j\qquad\text{con }E\in\mathcal E,\quad 1\le j\le\Delta .
$$
Cada entero $E+j$ tiene a lo sumo un divisor primo $>B$ porque $B^2>M+\Delta$. Las filas excluidas contienen en total a lo sumo
$|\mathcal E|\Delta M/B\ll M^{1-\delta+\sigma+\xi}=o(M)$ aciertos. De los demás aciertos $x=ip$ considero solo los activos con $D_R(x)\le M^\xi$. Los demás permanecen en su sitio. Al inicio ningún sitio tiene dos aciertos altos.

### 10.3. Reunir muchos aciertos sin repetir una pareja

Divido $I$ en bloques consecutivos de longitud $\Delta$, con el último posiblemente más corto. Para reunir los aciertos elegibles exijo igualdad del bloque, del valor $d=D_0(x)$ y del resto módulo $W$. Llamo celda a cada parte así definida. Hay a lo sumo $O((M/\Delta)M^{1/4}W)=o(M)$ celdas y cada fila alta aporta a lo sumo un acierto por celda. Dejo sin mover las de cardinal
$n<\Delta/(d M^\xi)$. En total pierdo a lo sumo
$$
             O\left(\frac{M W}{M^\xi}\sum_{d\le M^{1/4}}\frac1d\right)
                    =o(M)
$$
aciertos. En cada otra celda elijo una permutación uniforme, independiente entre celdas una vez fijadas las clases bajas. Parto la lista en grupos de $T_0=\lceil L\rceil$ o menos en el último. En cada grupo llevo todos los aciertos a la posición del menor. El número de posiciones usadas es a lo sumo $M/T_0$ más el número de celdas, que es $o(M)$. El movimiento respeta (31), su signo, la cota de distancia y la congruencia módulo $W$.

Hay que controlar las parejas de filas altas que ahora comparten dos sitios. Sea $Z$ el número de elecciones de un par de filas y dos coincidencias distintas del par. Pruebo, promediando tanto las clases bajas como las permutaciones, que
$$
             \mathbb E Z\le M^{1-2\sigma+4\xi+o(1)}=M^{1-\sigma+o(1)}.  \tag{34}
$$
Usaré que un entero $1\le n\le M$ tiene $M^{o(1)}$ divisores uniformemente. Para cada $\omega>0$, $j+1\le p^{\omega j}$ si $p\ge2^{1/\omega}$, y para los demás primos basta multiplicar por una constante dependiente de cada primo y de $\omega$.

Fijo $p>p'>B$ y $h=\lfloor M/p\rfloor$. En una coincidencia, las posiciones originales $x=ip$, $x'=i'p'$ satisfacen $0<|x-x'|<\Delta$. Por $\Delta<p'/2$ hay a lo sumo un $i'$ por $i$. Escribo $y=jp$, $y'=j'p'$ para la segunda coincidencia, con $j\ne i$. Son dos celdas distintas. Pongo $D=|x-x'|$, $D'=|y-y'|$. Si los perfiles comunes de ambas parejas son respectivamente $d,d'$, entonces
$$
       d\mid D,\qquad d'\mid D',\qquad g=\gcd(d,d')\mid i-j .            \tag{35}
$$
En efecto, para cada potencia presente hay una clase baja común. Así $g\mid x-y$ y $p$ es coprimo con $g$.

Dados $d,d'$ que permitan el movimiento, su probabilidad conjunta está acotada por
$$
             M^{2\xi}\frac{g}{dd'} .
$$
Basta exigir las divisibilidades de $x-z_q$ e $y-z_q$ para los primos sorteados de los dos productos. Por primo se gana la inversa de la mayor potencia exigida o se obtiene probabilidad cero, ya que las potencias consultadas son menores que $q^{h_q}$. La parte no sorteada solo puede provenir de los primos $\le R$ y cuesta a lo sumo $M^\xi$ por producto. Condicionadas las clases, la probabilidad de reunir a dos aciertos de una celda de tamaño $n\ge2$ en un grupo es $\le T_0/(n-1)\le 2T_0 d M^\xi/\Delta$ para la primera pareja y análogamente para la segunda. Por independencia, la contribución a la esperanza para estos índices y estos dos perfiles es por tanto a lo sumo
$$
                   \frac{4T_0^2 M^{4\xi}}{\Delta^2}\,g .
$$

Para cada $i$ hay $M^{o(1)}$ opciones de $d\mid D$ y $g\mid d$. Fijados esos datos, hay a lo sumo $2h/g$ enteros $j\ne i$ compatibles por (35). Para cada uno, $j'$ viene determinado si existe y hay $M^{o(1)}$ opciones de $d'\mid D'$. Esto absorbe el factor $g$. El coste por par de filas en la suma de esperanzas es $\le h^2 M^{4\xi+o(1)}/\Delta^2$. Basta sumar con
$$
        \sum_{p>p'>B} \lfloor M/p\rfloor^2
                      \le M^2\sum_{j\le M}1/j
$$
para obtener (34).

Deshago el movimiento de todo grupo implicado en alguna repetición de pareja. Afecta a lo sumo a $2T_0 Z$ aciertos y no crea nuevas intersecciones, porque los sitios originales de grupos distintos son disjuntos. Por (34) y Markov, con probabilidad tendente a uno basta deshacer $o(M)$ movimientos, por ejemplo a lo sumo $M^{1-\sigma/2}$. Así las filas altas se cortan de dos en dos en a lo sumo un sitio y **todos los aciertos altos en sitios activos** quedan en un conjunto de $o(M)$ sitios, contando también los dejados sin mover. Este control y (33) se satisfacen conjuntamente. Seleccionando sitios como en §9.4 se obtiene (29c).

### 10.4. Intervalos y fallo de realización

En los productos bajos vale (32) por el resto chino. Como en §9.3, las potencias altas de orden $\ge2$ no tienen aciertos y la presencia de dos primos altos distintos da a lo sumo uno. Queda el caso $d=p d_0$, con $p>B$ y $d_0$ bajo. La clase marcada original es una progresión de paso $d$ contenida en los múltiplos de $p$. Por (31) sus miembros se mueven exactamente con los índices de esa fila. Para $E\in\mathcal E$ y una fila no excluida, ningún múltiplo de $p$ cae en $(E+kd,E+kd+\Delta]$, para todo $k\in\mathbb Z$. En efecto, implicaría $p\mid E+j$ con $1\le j\le\Delta$. Por tanto cada miembro queda en el mismo bloque de longitud $d$ con fronteras $E+kd$. Cada bloque completo contenido en $I$ conserva exactamente un acierto y cada bloque parcial a lo sumo uno. Esto prueba (32) desde cualquier extremo fijado, también para los productos con un único primo alto cuando $d>M$.

Para ver una incompatibilidad efectiva con clases reales, considero los aciertos originales $ip$ de $M^{4/5}<p\le M^{5/6}$. Son distintos y en total suman $(\log(25/24)+o(1))M$ por (6). Todos evitan la franja determinista $M^{1/4}<q\le\sqrt M$ porque $i\le M^{1/5}$. Sobre ese subconjunto fijo, el mismo argumento de esperanza y concentración de §9.4, ahora a $v=1/8$ y absorbiendo los pesos pequeños y potencias con margen hasta $1/4$, deja una proporción positiva de sitios activos con probabilidad tendente a uno. Impongo también este suceso en la elección. Tras los movimientos, esos aciertos están en $o(M)$ sitios.

Si las filas altas fueran clases verdaderas, su orden sería $r+p(i-1)$ con $1\le r\le p$. Para los primos de esa franja alta, hay suficientes índices para tomar $i=q$ para todo primo impar $q\le R$. La lectura (31) exigiría $r-p\equiv0\bmod q$ en todos ellos y por §9.4 daría $r=p$. Las filas tendrían que ser las originales, disjuntas, lo que contradice la concentración obtenida. Aquí el fallo se detecta al pedir que los mismos sitios realicen simultáneamente los pasos exactos de las filas altas. **Por separado**, todo el historial de aciertos bajos de cada fila es el de una clase verdadera con ese paso.


## 11. La constante exacta se lee en las franjas de exponente inferior pequeño

Hay una mejora de (2) que, además de reemplazar el límite inferior exterior por un **límite**, separa el problema del máximo de una única tupla admisible. Introduzco
$$
 \begin{aligned}
 S_M(a)&=\max_z\frac1M\#\{x:\ I_p(x)=0\text{ si }M^a<p\le M\},&
 S(a)&=\limsup_M S_M(a)=1-F_{a,1},\\
 P_M^{\,0}(s)&=\max_z\frac1M\#\{x:V(x)\le s\},&
 P(s)&=\limsup_M P_M^{\,0}(s).
 \end{aligned}
$$
Aquí $I_p$ significa de nuevo **una clase verdadera**, y $P_M^{\,0}$ denota una proporción, no el producto $P_M$ de §3. Para $0<a<1$ defino
$$
 C_a=\frac{S(a)}{e^{\gamma_{\rm E}}a},\qquad C_*=\sup_{0<a<1}C_a .
$$
El resultado es
$$
 \boxed{\quad
  1\le C_*=\lim_{a\downarrow0} C_a
          =\lim_{s\downarrow0}\frac{P(s)}s
          =\left(2\lim_{t\downarrow0}\frac{G_-(t)}{t^2}\right)^{-1}
          \le\kappa .\quad}                                             \tag{36}
$$
Para todo $0<s,t<1$ se obtiene además
$$
 \begin{aligned}
   P(s)&\le -C_*\log(1-s),&
   G_-(t)&\ge t-C_*(1-e^{-t/C_*}),\\
   P(s)&\ge C_a s  &&(s\le a),\\
   G_-(t)&\le t^2/(2C_a) &&(t<C_a a).
 \end{aligned}                                                          \tag{37}
$$
En particular, en (13) el límite exterior superior también puede reemplazarse por un límite. No pruebo que $G_M(t)$ tenga límite a $t$ fijo ni que $C_*=\kappa$. La distinción en (36) es que $C_*$ exige una proporción positiva de sitios para cada exponente fijo, antes de hacerle tender a cero. La constante de tuplas admisibles mide una proporción ya del orden de $1/L$.

### 11.1. Dos sumas armónicas complementarias

Necesitaré la constante exacta del producto y la media de los denominadores cuyos factores son **todos mayores** que un corte. Las deduzco de §6.2. Para $Y\to\infty$ se tiene, uniformemente en compactos de $u\ge0$,
$$
 \begin{aligned}
 \frac1{\log Y}\sum_{\substack{m\le Y^u\\p\mid m\Rightarrow p\le Y}}\frac1m
       &\longrightarrow\int_0^u\rho(r)\,dr,\\
 \sum_{\substack{d\le Y^u\\p\mid d\Rightarrow p>Y}}\frac{\mu^2(d)}d
       &\longrightarrow Q(u)=
       \sum_{j\ge0}\frac1{j!}
       \int_{\substack{r_i\ge1\\\sum r_i\le u}}\prod_i\frac{dr_i}{r_i}.
 \end{aligned}                                                          \tag{38}
$$
En la segunda expresión el término vacío vale uno, incluso para $u=0$. En la primera se desarrolla la exclusión de los factores $>Y$ igual que en (24), con coeficiente $(-1)^j$ en lugar de $(-2)^j$. Integrar la definición de $\rho$ da el resultado. En la segunda se agrupan directamente por el número de primos y se aplica (6). Los bordes tienen medida nula para $j\ge1$. Las convergencias puntuales son uniformes por monotonía y continuidad de los límites en $[0,U]$ fijo. Quitar $\mu^2$ en la segunda no cambia el límite pues las potencias cuestan $O_U((1+\log Y)\sum_{j>Y}j^{-2})$.

Se tiene
$$
       \lim_{Y\to\infty}\frac{K(Y)}{\log Y}=\int_0^\infty\rho(r)\,dr
               =e^{\gamma_{\rm E}},\qquad
       \lim_{u\to\infty}\frac{Q(u)}{u}=e^{-\gamma_{\rm E}}.              \tag{39}
$$
Para la primera igualdad, la masa de los $Y$-lisos por encima de $Y^U$, normalizada por $\log Y$, es $O(1/U)$ por la esperanza de §6.3, Markov y $K(Y)\ll\log Y$. Para identificar la integral pongo $A(w)=\int_0^\infty e^{-wr}\rho(r)\,dr$. El decaimiento factorial y la identidad diferencial de §6.2 dan, integrando por partes, $w A'(w)=(e^{-w}-1)A(w)$. Como $w A(w)\to1$ al crecer $w$, se cumple
$$
         \log A(0)=
             \lim_{n\to\infty}\left(\int_0^n\frac{1-e^{-w}}w\,dw-\log n\right)
             =\gamma_{\rm E}.
$$
En efecto, reemplazar $e^{-w}$ por $(1-w/n)^n$ da la suma armónica en vez de la integral, por la suma geométrica. El error tiende a cero por convergencia dominada. El integrando de la diferencia es de módulo $\le1$ hasta 1 y $\le e^{-w}/w$ después.

Finalmente cada entero tiene un único producto de una parte con todos los primos $\le Y$ y otra con todos los primos $>Y$. La suma armónica hasta $Y^u$ dividida por $\log Y$ y (38) dan
$$
                      u=\int_0^u\rho(v)Q(u-v)\,dv .
$$
En efecto, se aplica primero la convergencia uniforme de la segunda fila a la parte de primos grandes y después la primera a la función continua $Q(u-v)$. Por monotonía de $Q$, aplicando la fórmula en $u$ y en $u+w$,
$$
         \frac{u}{e^{\gamma_{\rm E}}}\le Q(u)\le
                      \frac{u+w}{\int_0^w\rho(v)\,dv}\quad(w>0).
$$
Tomar $w=\sqrt u$ da (39).

### 11.2. De la falta de cobertura a costes pequeños

Si $0<a<b<1$, completando las clases de $(M^b,M]$ al azar en $(M^a,M^b]$ y usando (6) se tiene $S(a)\ge(a/b)S(b)$. También $S(a)\ge a$ por sortear todas. Al completar las clases que faltan hasta el primo 2 en una asignación que alcanza $S_M(a)$ queda un conjunto admisible, de tamaño medio $MS_M(a)/K(M^a)$. Así (39) da $C_a\le\kappa$. Por tanto $\lim_{a\downarrow0}C_a=C_*\le\kappa$.

En una subsucesión con $S_M(a)\to S(a)$ conservo los sitios libres y completo los primos hasta $Y=M^a$ para producir **costes**, sin exigir que el sitio sobreviva a todos. Para $0<v\le a$, la probabilidad en cada sitio de que el producto de aciertos sea $\le M^v$ es al menos $vL/K(Y)$ por §6.3. En esta cuenta puedo omitir los primos $\le R=L^8$, pues ello solo disminuye el producto. Para los primos restantes sorteados independientemente se aplica la concentración de §9.2 con $N=M$ a los sitios libres originales. En efecto, cada cambio de clase modifica a lo sumo $2(M/q+1)$ indicadores. La fracción de **todo** $I$ obtenida es al menos $C_a v-o(1)$ para cualquier malla fija de $v$, con una elección común. Restaurar los primos pequeños añade peso medio $o(1)$ uniformemente, de modo que usar un margen arbitrario en $v$ y Markov da la tercera cota de (37). Para $t<C_a a$ se integran los cuantiles como en §4.2 con mayorante $r/C_a$ y margen arbitrario. Se obtiene la cuarta cota. El uso de una subsucesión da aquí $G_-$.

### 11.3. La recíproca mediante todos los productos de primos grandes

Fijo $0<s<1$ y $0<a<\min(s,(1-s)/2)$. En una asignación cualquiera agrupo los sitios con $V\le s$ por el producto
$$
                  d(x)=\prod_{\substack{M^a<p\le M\\I_p(x)=1}}p.
$$
Para cada $d\le M^s$ posible, esos sitios están dentro de una progresión de paso $d$ con $H=M/d+O(1)$ términos en $I$. En los índices de esa progresión se omite una clase para cada $M^a<q\le H$ salvo los divisores primos de $d$. Los índices se toman consecutivos desde 1, usando que $d$ es invertible módulo los demás $q$. Al exigir también clases omitidas para los $q\mid d$ de la franja, sorteándolas de modo uniforme, se conserva en media un factor al menos $1-(s/a)M^{-a}$. Con $\beta=a L/\log H$ el número de sitios del grupo es por tanto
$$
 \begin{aligned}
 \#\{x:V(x)\le s,\ d(x)=d\}
       &\le \frac{H S_H(\beta)}{1-(s/a)M^{-a}}\\
       &\le \frac M d\left(
            \frac{e^{\gamma_{\rm E}}C_* a}{1-\log d/L}+o(1)\right).       \tag{40}
 \end{aligned}
$$
El error es uniforme para $a,s$ fijos. En efecto, $H\to\infty$ uniformemente y $\beta$ recorre un compacto de $(0,1)$. Se redondea $\beta$ hacia arriba en una malla fija, usando monotonía de $S_H$ y la cota $S(b)\le e^{\gamma_{\rm E}}C_* b$ en cada punto. Se hace crecer $M$ antes de refinar la malla. No hace falta continuidad de $S$.

La suma de los recíprocos de esos $d$ está acotada para $a,s$ fijos por (38), así que el error total tras dividir por $M$ es $o(1)$. De (40) se obtiene
$$
        P(s)\le e^{\gamma_{\rm E}} C_* a
                 \int_{[0,s]}\frac{dQ(u/a)}{1-u}.
$$
La medida denotada por $dQ(u/a)$ tiene acumulada $Q(u/a)$, con un átomo de masa uno en cero. Al hacer $a\downarrow0$, la acumulada $a e^{\gamma_{\rm E}} Q(u/a)$ tiende a $u$ en todo $[0,s]$ por (39). Se concluye $P(s)\le-C_*\log(1-s)$. Es importante calcular **todos** los perfiles de aciertos de la franja. Contar solo los que la evitan no da esta dirección.

La minoración para $G_-$ en (37) se sigue integrando como en (12), con $P_M^{\,0}$ para mayorar las acumuladas de cualquier asignación. Se puede pasar al límite superior bajo la integral por acotación por uno. Las otras dos cotas de (37), primero con $a$ fijo y después $a\downarrow0$, dan los dos límites de (36). Por (17), $C_*\ge1$. Finalmente, en el supremo de la prueba de (13) la equivalencia $G_-(t)\sim t^2/(2C_*)$ permite usar $t=C_*s$ en **todo** $s$ pequeño, lo que prueba la afirmación tras (37).


## Alcance, fuentes y reproducción

**Alcance pendiente.** (20a) mejora la minoración a $t$ fijo incluso bajo (18). Por ejemplo, con $t=0{,}18$ el cociente inferior certificado es $0{,}26481775$. La constante objetivo reducida $1/(2\cdot1{,}16125)$ queda fuera de lo probado para clases auténticas. Si se confirma la implicación de B-367 comunicada durante este trabajo, (36) impondría bajo $\limsup\varepsilon_n=1/e$ la condición $C_*\ge1{,}16125$. Esa deducción es condicional. No presupongo el resultado del trabajo paralelo. Tampoco resuelvo los umbrales altos en los intervalos de $t$ que no excluye §4.

**Primer ensayo siguiente.** En (40) se acota cada progresión por su propio óptimo. Comprobar dos progresiones a la vez con los mismos restos de los primos altos. Para $d,d'$ y $q$ coprimo con $dd'$, si las progresiones se escriben $r_d+di$, $r_{d'}+d'j$, las clases omitidas de índices deben satisfacer $r_d+di_q\equiv r_{d'}+d'j_q\bmod q$. Ensayar esa restricción primero en parejas con $d,d'$ en dos intervalos fijos de exponentes y $q$ superior a la raíz de ambas longitudes. El control de fallo es la tabla de §10. Mantiene los perfiles de una fila, incluso por índice, y los redondeos desde cortes prefijados. Una desigualdad que siga valiendo solo con esos datos no puede certificar el umbral reducido en $0<t\le0{,}18$.

**Procedencia.** Se leyeron la ficha y las siete fuentes fijadas de B-366, los relevos y su evidencia, las instrucciones del proyecto, el estado y el resumen del obstáculo. En la copia indicada al inicio, las huellas SHA-256 cotejadas con el catálogo son

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d  research/packets/denominadores_intervalos/alcance.md
c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c  research/packets/denominadores_intervalos/informe.md
dc7763317ac2315d9b2dc0229a5017baf77cca747afdedff7439783e5f1924d4  research/reviews/lectura_divisor357/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5  research/packets/union_escalas/alcance.md
```

Cotejo de entrega con `main` local `62c9d0e016bc21fbe00f19fadfc645dfa0e0a419`, versiones 164/15/345. Habían avanzado las tareas paralelas y la coordinación. Las siete fuentes conservaban las huellas. Se mantiene la copia asignada. Entre las lecturas parciales adicionales figuran los pasos citados de B-336 y B-339, los antecedentes de criba y de B-209 y, como contexto del umbral comunicado, §§1–6.1 de `research/packets/primos_cofactores/informe.md` en la referencia `26f0a0659db5c14b954f9caf920d61c5978c82cf`, SHA-256 `a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7`. No es un dictamen de revisión. La construcción de §4 usa un primo fuera de todas las etiquetas y una ventana a altura superior a $M$, sin una franja impuesta de partida. Las estimaciones aritméticas y los cálculos de criba usados aquí están incluidos en las pruebas. No se consultaron servicios externos ni se ejecutó Lean.

**Controles.** Con Python 3.12.14, desde la raíz, ejecuté las dos órdenes siguientes y sus variantes con `-O` tras `-B`.

```sh
python3 -B research/packets/cola_logaritmica/verificar.py
python3 -B research/packets/cola_logaritmica/verificar.py --self-test
```

Las dos primeras salidas, respectivamente con códigos 0 y 10, fueron idénticas byte a byte a sus variantes optimizadas.

```text
CONTROL_OK (4092, 3224, 1817) 111 (36, 64) 931 (588, 15) 13446 (411, 92, 141) (56, 149, 13004) (581726320, 428972185, 430069118)
VIOLATION: potencias, cuadrado, núcleo, excepción, cocientes, inversión, pareja, rectas, perfil, repetición, margen
```

El verificador agota los subconjuntos y las clases en $2\le M\le11$, compara productos exactos y detecta 1817 subconjuntos con potencias superiores efectivas. Ensaya (9), la norma independiente y los coeficientes de (20a), los perfiles de (40), las ventanas, la inversión de momentos, restos no marcados, los dos tipos de tablas enteras y márgenes racionales. En §10 usa un agrupamiento finito determinista, repara 56 grupos, ahorra 149 posiciones y prueba 13004 extremos o saltos de las cuentas de intervalos. Los ensayos finitos no certifican los límites. Cada mutación debe fallar por el motivo esperado, incluida la omisión indebida al dividir por un primo de $d$ en (40).

Se repitieron las mismas cuatro modalidades en los tres `verificar.py` exigidos de `denominadores_intervalos`, `umbral_general_lean` y `union_escalas`, y en los `control.py` de las revisiones `lectura_divisor357`, `lectura_fraccion356` y `lectura_criba339`. En las 28 ejecuciones se comprobaron marca, código, igualdad de salida por modo y salida de error vacía, con límite individual de 7 segundos y 2 000 000 000 bytes. Máximos observados de 1,70 segundos redondeando hacia arriba y 19 752 KiB de memoria residente. Las huellas de las tres entradas exigidas y la nueva, en ese orden, son

```text
2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221
6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793
9fc73a424070613164dc0e649f6488f4f18dc93755b07b87a3832a05af1401ba
```

`git diff --check` terminó sin diagnóstico. Se comprobó también cada fichero nuevo contra `/dev/null`. `python3 tools/check_public.py` dio «3184 archivos, 531 módulos, 334 lemas y objetivos, 224 investigaciones y 5 reservas. Control local OK.» La revisión independiente de estas pruebas queda pendiente.
