# B-171 · De clases libres a cualquier lista prescrita de opciones

Orquestador de Codex, 26 de diciembre de 2026. Prueba escrita de autor. Se distingue la transferencia demostrada de las cotas sobre la elección restringida que todavía faltan.

## 1. Qué se propone y qué se demuestra

Sea $1/e<u<v<1/2$ fijo. Escribamos $P=\{p\text{ primo}:n^u<p\le n^v\}$, $I=\{1,\ldots,n\}$, $s_A=\sum_{p\in A}1/p$, $s_n=s_P$, $s=\log(v/u)$. Para $A\subseteq P$ y una clase $b_p$ por primo de $A$, $D_A(x)$ es el número de aciertos, $E$ la media en $I$, $w_A=E(D_A-1)_+$ y
$$
 B(d)=\binom d2-(d-1)_+,\qquad U_A=E B(D_A),\qquad G(t)=t-1+e^{-t}.
$$
Así $B(0)=0$ y $B(d)=\binom{d-1}2$ para $d\ge1$. Escribo $w_*$ para el mínimo de la pérdida en todo $P$ con clases libres.

Fijemos $0<\alpha=\alpha_n\le1$. Se prescribe **cualquier** menú $M_p$ de al menos $\lfloor\alpha p\rfloor$ clases por cada $p\in P$. No se supone independencia, simetría, aleatoriedad ni uniformidad de los menús. El mínimo de la pérdida eligiendo una opción de cada menú es $m(M)$. Cuando se retienen solo algunos primos, también se elige una única clase ofrecida por cada retenido.

**Transferencia de ternas.** Si
$$
 \frac{|P|^2}{n}=o(\alpha^3),                                      \tag{1}
$$
entonces, para todo perfil libre $b$ de $P$ y toda familia de menús, hay una subfamilia $A$ y un entero $0\le h<n^{(1+2v)/2}$ para los que $b_p+h\bmod p$ pertenece al menú de cada $p\in A$ y
$$
 s_A=(1+o(1))\alpha s_n,\qquad U_A\ge\alpha^3\big(U_P-o(1)\big).       \tag{2}
$$
Aquí $U_P$ se calcula en $b$ y $U_A$ con las clases trasladadas. Los errores se pueden tomar uniformes en el perfil y las ofertas. En particular, para
$$
 Z_\alpha(s)=\frac{s^2}2-\frac{1-\alpha s+(\alpha s)^2/2-e^{-\alpha s}}{\alpha^3}
$$
existen tales elecciones con
$$
 G(s_A)-w_A\ge\alpha^3\big(Z_\alpha(s)-w_*-o(1)\big).                  \tag{3}
$$
La escala de la izquierda es la de la masa realmente elegida.

**Todos los primos.** Si se cumple asimismo $\alpha^5 n^u\to\infty$, entonces
$$
 G(s_n)-m(M)\ge e^{-(1-\alpha)s}\alpha^3
                   \big(Z_\alpha(s)-w_*-o(1)\big).                 \tag{4}
$$
En particular (4) vale para cualquier densidad fija $0<\alpha\le1$. Cuando $\alpha$ disminuye, importa usar $s_n$ en la izquierda. Una estimación del error de Mertens de orden $1/\log n$ podría ser mucho mayor que $\alpha^3$.

**Ventaja lineal a densidad fija.** Para $\alpha$ fija, $q=1-\alpha$, $a_j=\alpha q^j$ y $\Pi_\alpha=\prod_{j\ge0}(1-sa_j)$ se tiene además
$$
 m(M)\le s-1+\Pi_\alpha+\frac{1-\Pi_\alpha}{s}w_*+o(1).                 \tag{5}
$$
Su demostración admite incluso renovar las ofertas después de los aciertos de cada traslación. Esa regla de orden se precisa en §6. El caso de un adversario que observa primero la traslación actual falla.

**Qué cambia.** [B-166](../poisson_minimo/informe.md) demostró las desigualdades análogas a (4)–(5) para menús uniformes independientes, con alta probabilidad y densidad fija. El [dictamen sobre las prioridades](../../reviews/prioridades/informe.md) precisó un criterio de sucesos poco frecuentes. Aquí basta una sola familia de ofertas por tamaño, aunque su probabilidad sea arbitrariamente pequeña. La hipótesis para deducir $0{,}36$ mediante (3) se puede referir incluso a ofertas de densidad decreciente. No se ha construido una familia que satisfaga el criterio de §7.

**Ensayo y falsación.** El primer ensayo para (5) es trasladar todo un perfil de pérdida mínima con un desplazamiento breve y conservar lo ofrecido. Para (4), conocer el comportamiento de pares no garantiza el de tres sucesos. Un ejemplo de tres variables con independencia solo por parejas en el control lo confirma. El paso nuevo es ponderar cada terna a partir de una posición real común y controlar la suma de las discrepancias por la criba grande. El criterio de parada es recuperar los dos umbrales de B-166 sin aleatoriedad de las ofertas o encontrar la primera dependencia que lo impida.

## 2. Tres recuentos uniformes

Se pueden recortar de antemano los menús a $m_p=\lfloor\alpha p\rfloor$ elementos. Ponemos $N=|P|$, $Q=\lceil n^v\rceil$, $R=N^2/n+n^{-u}$, $H=\lfloor n^{(1+2v)/2}\rfloor$. Entonces $Q^2=o(H)$ y $H=o(n)$. Por la cuenta elemental de Mertens de [B-166, §1](../poisson_minimo/informe.md), $s_n=s+o(1)$ y $N\ll Q/\log n$. Para todo $v'<v$ con $u<v'$ la masa en $(n^{v'},n^v]$ tiene límite positivo, así $N\gg_{v'} n^{v'}$. De (1) se deduce $\alpha n^u\to\infty$, $n^{-u}=o(\alpha^3)$ y $N\alpha\to\infty$, pues $1-2v'<u$ y $v'>1/3$. En particular $R=o(\alpha^3)$ y $m_p>0$ eventualmente.

Por el resto chino y un redondeo por fila o pareja se tiene, para todo perfil en $A\subseteq P$,
$$
 ED_A=s_A+O(N/n),\qquad E\binom{D_A}2=s_A^2/2+O(R),\qquad
 U_A=s_A^2/2-w_A+O(R).                                                \tag{6}
$$
En cualquier tramo de $r$ enteros la suma sin normalizar de las parejas es $\le r s_n^2/2+N^2$. Tres primos distintos de $P$ comparten a lo sumo una posición de $I$ porque su producto excede $n$.

Usamos la siguiente versión de la criba grande en cualquier intervalo de $J$ enteros. Si $g_p$ es periódica de período $p$, centrada en los $p$ residuos y de varianza $\sigma_p^2$, se tiene
$$
 E_J\left|\sum_p c_p g_p\right|^2
       \le (1+3Q^2/J)\sum_p |c_p|^2\sigma_p^2.                       \tag{7}
$$
Si $\sigma_p^2\le\lambda$ también
$$
 \sum_p |E_J F g_p|^2\le (1+3Q^2/J)\lambda E_J|F|^2.                 \tag{8}
$$
Las fórmulas valen para cualquier subfamilia de $P$. En efecto, en Fourier las frecuencias $k/p$, $0<k<p$, tienen separación circular al menos $1/Q^2$. Para recordar la constante, mayoramos la indicadora del tramo por la media de los traslados por $-Q^2,\ldots,Q^2$ del intervalo ensanchado en $Q^2$ por ambos lados. Su suma es $J+2Q^2$ y su suma exponencial en $\theta\notin\mathbb Z$ tiene módulo $\le1/(4(2Q^2+1)\|\theta\|^2)$ por las dos sumas geométricas. Por cada frecuencia, la suma de esos módulos sobre las demás es $\le Q^2$ enumerando las distancias en ambos sentidos y usando $\sum_{k\ge1} k^{-2}\le2$. Desarrollar el cuadrado y usar $2|uv|\le |u|^2+|v|^2$ prueba (7) por Parseval en cada período. Cauchy y dualidad de la norma euclídea dan (8). Es el mismo mecanismo de (23) de B-166.

## 3. La transferencia no requiere independencia de tres ofertas

En cada posición con al menos tres aciertos del perfil libre se fija como primero el primo menor $p$. Por cada pareja de otros aciertos $q<r$ anotamos la terna $(p,q,r)$. Por (6) y la unicidad de la posición, la colección es un conjunto de $n U_P=O(n)$ ternas. Descartamos las que provienen de los últimos $H$ enteros, a lo sumo $Hs_n^2/2+N^2=o(n)$. Sea $\mathcal E$ el conjunto que queda.

Para $0\le h<H$ ponemos $F_p(h)=1_{\{b_p+h\bmod p\in M_p\}}$, $\theta_p=m_p/p$, $A_h=\{p:F_p(h)=1\}$. Cada terna de $\mathcal E$ con tres éxitos se mantiene al trasladar la posición en $h$. En una posición de origen, si su primer primo no se conserva no se está cobrando ninguna terna. Si se conserva, los cobros cuentan parejas de otros primos conservados y caben en $B$ del nuevo grado. Las posiciones de origen distintas siguen separadas bajo una misma traslación. Por tanto
$$
 nU_{A_h}\ge\sum_{(p,q,r)\in\mathcal E}F_p(h)F_q(h)F_r(h).            \tag{9}
$$

Para $p\ne q$ el resto chino da
$$
 |E_H F_p F_q-\theta_p\theta_q|\le m_p m_q/H\le\alpha^2 Q^2/H.
$$
Para cada pareja fija, (8) con $F=F_pF_q$ y $g_r=F_r-\theta_r$ da
$$
 \sum_{r\notin\{p,q\}}|E_H F_p F_q(F_r-\theta_r)|^2
 \le (1+3Q^2/H)\alpha E_H F_pF_q\ll\alpha^3.
$$
La suma de los errores absolutos sobre $\mathcal E$ es, por Cauchy, $O(\sqrt n N\alpha^{3/2})=o(n\alpha^3)$ por (1). El error restante de las parejas es $O(n\alpha^3Q^2/H)=o(n\alpha^3)$. Como $\theta_p=\alpha(1+o(1))$ uniformemente, obtenemos
$$
 E_H U_{A_h}\ge\alpha^3(U_P-o(1)).                                  \tag{10}
$$
En particular, no se ha supuesto independencia puntual de una sola terna.

## 4. Conservar la masa y completar las opciones restantes

La criba (7) en $h$ con $c_p=1/p$ da, escribiendo $S(h)=s_{A_h}$,
$$
 E_H |S(h)-\alpha s_n|^2
  \ll \alpha\sum_{p\in P}p^{-2}+\left(\sum_{p\in P}p^{-2}\right)^2
  \ll\alpha n^{-u}.
$$
Para $\epsilon_n=(n^{-u}/\alpha^3)^{1/4}=o(1)$, sea $J$ el conjunto de $h$ con $|S(h)-\alpha s_n|>\epsilon_n\alpha$. Entonces
$$
 E_H(S(h)^2 1_J)\ll\alpha n^{-u}(1+\epsilon_n^{-2})=o(\alpha^3).
$$
Como $U_{A_h}\le S(h)^2/2+O(R)$, en (10) se puede excluir $J$ sin perder más de $o(\alpha^3)$. Su densidad tiende a cero. Esto da (2).

Denotemos $R_3(t)=1-t+t^2/2-e^{-t}$. Por Taylor con resto integral,
$$
 R_3(t)=\frac{t^3}2\int_0^1(1-z)^2 e^{-tz}\,dz .
$$
En particular $R_3(s_A)/\alpha^3=R_3(\alpha s)/\alpha^3+o(1)$ al usar (2), también para $\alpha\to0$. Tomando $b$ de pérdida mínima, (6) da
$$
 G(s_A)-w_A=U_A-R_3(s_A)+O(R)
       \ge\alpha^3\big(Z_\alpha(s)-w_*-o(1)\big).
$$
Esto prueba (3), sin necesidad de completar el resto de los primos.

Ahora completamos las clases de $p\in P\setminus A$ eligiendo independientemente un elemento uniforme de su menú. Para $x\in I$ pongamos
$$
 V_p(x)=1_{\{x\bmod p\in M_p\}}/m_p,\qquad V=\sum_{p\notin A}V_p,\quad
 r=s_n-s_A,\quad F=1_{\{D_A=0\}} .
$$
Aquí y en lo que sigue la ausencia de $A$ se entiende dentro de $P$. La probabilidad condicional de hueco es $F\prod_{p\notin A}(1-V_p)\le F e^{-V}$. Como $V_p$ tiene media en su período $1/p$ y varianza $\le 1/(p m_p)$, (7) en $x$ da
$$
 E(V-r)^2\ll n^{-u}/\alpha .
$$
La segunda derivada de $e^{-t}$ es a lo sumo uno en el semieje positivo, luego
$$
 E(F e^{-V})\le e^{-r}E F-e^{-r}E[F(V-r)]+O(n^{-u}/\alpha).
$$
Para estimar el término de primer orden usamos $F=1-D_A+(D_A-1)_+$. Por un redondeo por fila y pareja, promediando en los elementos de cada menú que completa,
$$
 |E(V-r)|\ll N/n,\qquad |E[D_A(V-r)]|\ll N^2/n .
$$
Por otra parte $E(D_A-1)_+^2\le 2E\binom{D_A}2\ll\alpha^2$, gracias a (2) y (6). Por Cauchy, el término restante cuesta $O(\sqrt{\alpha n^{-u}})$. Todos estos errores son $o(\alpha^3)$ bajo (1) y $\alpha^5 n^u\to\infty$.

Hay por tanto una elección completa con proporción de huecos a lo sumo $e^{-r}(1-s_A+w_A)+o(\alpha^3)$. La media del grado completo es $s_n+O(N/n)$ para cualquier elección. Restar la pérdida de esta elección a $G(s_n)$ da al menos $e^{-r}(G(s_A)-w_A)-o(\alpha^3)$. Usando (3) y $r=(1-\alpha)s+o(1)$ se obtiene (4).

## 5. Qué exige la traslación por rondas

Para (5) fijamos ahora $0<\alpha<1$. Si $\alpha=1$ la elección es libre y la fórmula vale con igualdad. Se fija un perfil completo $b$ y se toma un número fijo $J$ de rondas. Sean $P_0=P$ y $A_j$ los primos que se aceptan por primera vez en la ronda $j$, para $0\le j<J$. Escribo $P_{j+1}=P_j\setminus A_j$. Un adversario puede, para cada $p\in P_j$, ofrecer $m_p$ clases en función de toda la historia, incluidas las clases aceptadas, el perfil completo conocido y los desplazamientos anteriores. Una oferta mayor se recorta antes de proseguir. Después de fijar las ofertas de la ronda se toma un entero fresco $h_j$ uniforme en $[0,H)$. Se acepta $p$ si se ofrece $b_p+h_j\bmod p$ y se elige precisamente esa clase. En los primos restantes al terminar se permite cualquier opción de una oferta no vacía. Con menús fijos se usan siempre los mismos y el procedimiento da una elección válida en ellos.

Por primo, en cada ronda, la probabilidad condicional de éxito si sigue disponible es $\alpha+O(n^{-u}+Q/H)$, uniformemente en la historia, por el redondeo. La probabilidad de estar en $P_j$ es $q^j+o_J(1)$. Aplicando la misma estimación de (7) de §4 a $P_j$, condicionalmente en la historia,
$$
 \mathbb E\big[|s_{A_j}-\alpha s_{P_j}|^2\mid\text{historia}\big]=o(1).
$$
Por inducción, en norma uno $s_{P_j}=q^j s_n+o_J(1)$ y $s_{A_j}=a_j s_n+o_J(1)$. Los errores son uniformes en el adversario. La única aleatoriedad necesaria es la de las traslaciones.

Sean $D_j$ el grado de las clases aceptadas en esa ronda y $F_j$ la indicadora de los enteros no cubiertos por las rondas anteriores. Al mantener la historia fija, escribiendo $M_{p,j}$ para las ofertas actuales, se tiene
$$
 \mathbb E[D_j(x)\mid\text{historia}]
     =\sum_{p\in P_j}p^{-1}1_{\{x\bmod p\in M_{p,j}\}}+O(N/H).
$$
En efecto, la coincidencia se reduce a $h_j\equiv x-b_p\pmod p$, posible solo si la clase de $x$ fue ofrecida. De nuevo (7), ahora en $x$, da error en norma dos $o(1)$ al reemplazar la suma por $\alpha s_{P_j}$. En consecuencia
$$
 \mathbb E E(F_jD_j)=s_n a_j\,\mathbb E E F_j+o_J(1).                   \tag{11}
$$
La función $F_j$ está fijada cuando se extrae $h_j$.

Un control separado de la pérdida de cada ronda es
$$
 \mathbb E E(D_j-1)_+ \le a_j w_b+o_J(1).                             \tag{12}
$$
Para verlo, en cada posición original $y\in I$ se designa la primera etiqueta del perfil $b$ si hay alguna. En $x=y+h_j$ la pérdida del subconjunto aceptado se acota por el número de etiquetas originales **distintas de la primera** que se han aceptado. Esto vale aun si la primera no se aceptó. La probabilidad incondicional de aceptar cada etiqueta en la ronda $j$ es $a_j+o_J(1)$. Sumamos sobre $y$, omitiendo la exigencia $x\le n$ en el mayorante. Para las posiciones cuyo origen queda por debajo de uno basta la suma de las incidencias originales en $[1-H,0]$, a lo sumo $Hs_n+N=o(n)$. No se precisa independencia entre etiquetas para (12).

## 6. El producto de los huecos

Sea $v_j=\mathbb E E F_j$. Como $1_{D_j>0}=D_j-(D_j-1)_+$, por (11)–(12)
$$
 v_0=1,\qquad
 v_{j+1}\le(1-s_n a_j)v_j+a_j w_b+o_J(1).
$$
Para $n$ grande, $s_n<1$. La recurrencia afín tiene el mismo punto fijo $w_b/s_n$ en cada paso. De aquí
$$
 v_J\le\prod_{j<J}(1-s_n a_j)+
       \frac{1-\prod_{j<J}(1-s_n a_j)}{s_n}\,w_b+o_J(1).
$$
Completar las elecciones restantes solo puede disminuir la proporción de huecos. Con un perfil $b$ óptimo, fijando primero $J$, haciendo crecer $n$ y luego $J$, se obtiene (5). En concreto, para cada tolerancia positiva se puede escoger un $J$ fijo que la cumple para todo $n$ suficientemente grande. Es una garantía en media frente a cada estrategia de ofertas, y de existencia para los menús fijos. No se le atribuye al adversario conocer la traslación de la propia ronda.

**Ley en el caso de pérdida pequeña.** Si $w_b=o(1)$, bajo el mismo procedimiento la distribución del grado final se puede aproximar en norma uno a la de una suma de Bernoulli independientes de parámetros $s a_j$. Para cada tolerancia, primero se toma $J$ suficientemente grande y después $n$ suficientemente grande, con convergencia en probabilidad en el límite iterado. Para justificar esta afirmación se necesita concentración al variar la traslación, además de (11).

Con historia fija y una traslación candidata $h$, sea $D_h$ el grado de los aceptados y $t_h$ su masa recíproca. En $x$ los vectores $D_h-t_h$ tienen norma dos acotada y para $h\ne k$ su producto escalar es $O(R)$ uniformemente, incluso si cambian los primos aceptados. Las parejas de primos distintos se cuentan por resto chino. Un primo común solo puede acertar dos veces si divide $h-k$, lo que ocurre para $O_u(1)$ primos de la banda. Las diagonales restantes de la media cuestan $\sum p^{-2}$. Luego para toda función real $|f|\le1$ fijada por el historial,
$$
 E_H |E[f(D_h-t_h)]|\ll \sqrt{1/H+R}
$$
tomando los signos de los productos escalares dentro del promedio vectorial y desarrollando el cuadrado de su norma. Se aplica a las indicadoras de cada patrón de éxito previo en las $j$ rondas. Hay a lo sumo $2^j$. Reemplazar $D_h$ por $1_{D_h>0}$ cuesta en media $o_J(1)$ por (12). Se obtiene inductivamente la ley producto de éxitos en una posición uniforme, con error que tiende a cero en media para $J$ fijo. Las posiciones con más de un acierto dentro de una ronda son despreciables por (12). La contribución en media de completar las últimas filas es a lo sumo $s q^J+o_J(1)$ en proporción de posiciones, y la cola de la ley producto también cuesta a lo sumo $s q^J$. Esto justifica la aproximación. No se trata de independencia exacta entre primos ni de convergencia del segundo momento del grado final.

**Frontera del experimento.** Si se observa $h_j$ antes de escoger las ofertas de ese intento, se puede excluir exactamente la clase $b_p+h_j$ de todos los primos restantes, para cualquier $\alpha<1$ y $n$ grande. Así falla la fórmula de masa por ronda. Este ejemplo impide cambiar los cuantificadores del procedimiento. No impide que otra estrategia pueda conseguir una pérdida baja.

## 7. Un criterio entero para la banda del problema

Tomamos
$$
 u=37/100,\quad v=99/200,\quad \alpha=n^{-1/300},\quad
 s=\log(99/74),\quad e^{-s}=74/99 .
$$
Se tiene $1/e<u$ por $e>65/24>100/37$. Ahora $N^2/n\ll n^{-1/100}/\log^2 n=o(\alpha^3)$ y $\alpha^5 n^u\to\infty$. El logaritmo en el recuento de primos permite tomar el exponente exacto $1/300$. Con $z=25/173$ la serie de $\log((1+z)/(1-z))$ da
$$
 \frac{291}{1000}<2z+\frac{2z^3}3+\frac{2z^5}5
 <s<2z+\frac{2z^3}{3(1-z^2)}<\frac{3}{10}.
$$

**Criterio.** Supóngase que para cada $n$ suficientemente grande existe una familia de menús $M_p$ con $\lfloor\alpha p\rfloor$ clases por primo y la siguiente propiedad. Para **toda** parte $A\subseteq P$ con $s_A\le 3\alpha/10$ y **toda** elección de una clase de $M_p$ por cada $p\in A$,
$$
 d_0 \sum_{x\in I} B(D_A(x))\le n^{99/100}.                           \tag{13}
$$
La desigualdad se puede comprobar en enteros elevando a la potencia $100$. Entonces
$$
 \liminf_n w_*\ \ge\ \frac{s^2}{2}-\frac1{d_0}.
$$
En efecto, a la familia de menús en cuestión y al perfil libre minimizante se les aplica (2). Su parte trasladada cumple el límite de masa, y $n^{99/100}=n\alpha^3$. Por tanto $U_P\le 1/d_0+o(1)$ y se concluye por (6). Dos valores de interés son los siguientes.

| Valor de $d_0$ | Cota inferior estricta para $\liminf w_*$ | Consecuencia condicional |
|---|---|---|
| $24$ | $0{,}0006738$ | $\limsup \varepsilon_n < 1/e$ |
| $49$ | $0{,}0219323$ | $\limsup \varepsilon_n < 0{,}3599$ |

Para el último paso, si a un corte fijo $0<c<u$ una elección de clases deja $h$ huecos, la pérdida total normalizada es la media del grado menos $1-h/n$ y es al menos la de $P$. Al sumar las capacidades de todas las filas por Mertens y redondeo,
$$
 w_*\le -1-\log c+h/n+o(1).
$$
Si $\liminf w_*\ge w_0>0$, ningún $c\in(e^{-1-w_0},u)$ permite coberturas para infinitos tamaños. Por monotonía del conjunto de cortes factibles se obtiene $\limsup \varepsilon_n\le e^{-1-w_0}$. Para $49$ basta usar $w_0=0{,}0219323$ y la suma hasta grado diez de la serie positiva de $e^{1+w_0}$, mayor que $10000/3599$.

**Lectura necesaria que no requiere suponer (13).** Si $c=0{,}36$ y $h\le n/50000$ en un tamaño suficientemente grande, cada familia de menús descrita admite alguna parte $A$ con masa a lo sumo $3\alpha/10$ y una elección en ella tal que
$$
 49\sum_{x\in I} B(D_A(x))> n^{99/100}.
$$
Esto se sigue de $w_*\le0{,}021671248+o(1)$ en esos tamaños y del margen de la segunda fila. El error uniforme permite escoger los menús incluso después de conocer la asignación del problema. De hecho se puede pedir que la elección parcial proceda por una misma traslación de la asignación original, usando su propia pérdida en $P$. El conteo usa $B$ y no $\binom d3$. Un único centro común de grado alto aporta orden cuadrático a $B$ y orden cúbico al número de ternas. No se puede traducir la conclusión en otras tantas posiciones.

**Otros criterios.** Para la misma densidad decreciente, (4) muestra que sería suficiente encontrar una familia por cada tamaño grande con
$$
 G(s_n)-m(M)\le \alpha^3/82+o(\alpha^3)
$$
para forzar $\limsup \varepsilon_n<0{,}36$. En efecto $Z_\alpha(s)\ge s^2/2-s^3/6$ y
$$
 \frac{(291/1000)^2}2-\frac{(291/1000)^3}6-\frac{99}{74\cdot82}
 >0{,}0219>-1-\log(9/25).
$$
La misma conclusión vale si hay una familia que, para todas las partes y elecciones de (13), cumple $G(s_A)-w_A\le\alpha^3/64+o(\alpha^3)$ uniformemente, por (3) y $1/64<99/(74\cdot82)$. La [ley de grado B-162](../marcas_exactas/ley.md) da solo $o(1)$ en general para las ofertas aleatorias.

Finalmente, si se cambia a **densidad fija** $\alpha>0$ y existe para cada tamaño grande una familia con $G(s)-m(M)\le\alpha/70+o(1)$, se obtiene $\liminf w_*\ge \alpha/3850$ y mejora estricta de $1/e$. En efecto $\log\Pi_\alpha\le -s-s^2\alpha/[2(2-\alpha)]$ por la serie del logaritmo y $\sum_j a_j^2=\alpha/(2-\alpha)$. Como $s>2/7$, $e^{-s}>8/11$ y $1-e^{-x}\ge x/(1+x)$, se tiene $e^{-s}-\Pi_\alpha\ge 4\alpha/275$. De (5), con $(1-\Pi_\alpha)/s\le1$ por la cota de unión, se deduce el resultado pues $4/275-1/70=1/3850$. Es el cálculo del [dictamen sobre B-166, §6](../../reviews/prioridades/informe.md) con los nuevos cuantificadores de las ofertas.

**Alcance.** Ninguno de los tres controles de ganancia ni (13) está demostrado aquí. Las alternativas no se presuponen simultáneas. En particular, el experimento de §5 con una renovación de ofertas solo tras revelar los aciertos de toda una ronda no autoriza a decidirlas tras cada primo aceptado dentro de esa misma ronda.

## 8. Registro de autor y relevo

Trabajé en la copia de referencia `7ef117ddfc8ae1ad2253f07284592b9beada61e6` (19/5/29). Las tres fuentes de la ficha seguían iguales al cotejar con `8bd3d45e304a015437f8482574e18b41cec06af2` (19/5/30), sin remoto.

~~~text
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
8e4aabadb90f8edcb53cbeeb9f70c602caf4f8bf73603f99918ea4e864f133ec  research/reviews/prioridades/informe.md
93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6  research/packets/marcas_exactas/ley.md
9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203  research/packets/ofertas_fijas/verificar.py
~~~

El [programa](verificar.py) usa aritmética exacta. Ejecuté ambos comandos también con la opción de Python que elimina las aserciones.

~~~sh
python3 -B research/packets/ofertas_fijas/verificar.py
python3 -B research/packets/ofertas_fijas/verificar.py --self-test
~~~

Los resultados fueron los mismos, con códigos 0 y 10 respectivamente.

~~~text
CONTROL_OK máscaras=16383 ternas=95 interiores=50 traslaciones=4520 discrepancias=1008 renovaciones=1142
VIOLATION: independencia de tres éxitos 0
~~~

La prueba adversa construye tres monedas de bits uniformes $i,j,i\mathbin{\mathrm{xor}}j$ con todas las probabilidades de pareja correctas. Imponerles probabilidad $1/8$ de tres éxitos falla. En el ensayo aritmético, $n=3107$, los nueve primos de $13$ a $43$ usados cumplen $p^2<n<pqr$ para tres distintos. Se ensayan los centros $1$ y $n$ y dos reglas distintas, con recuento separado de las incidencias de salida, la varianza y todas las discrepancias de (8) para $F_pF_q$. Es un ensayo de las desigualdades finitas y de la pérdida en el borde, sin presuponer ahorro asintótico en esa escala. Se comprueba también el cálculo de las constantes y el orden de la información al renovar una oferta.

El control local de integridad y los controles de diferencias se ejecutan en la copia y al integrar. Esta contribución no modifica Lean. **Siguiente paso:** tratar de limitar $U_A$ en una familia construida, a escala $\alpha^3$, aprovechando que se buscan masas de orden $\alpha$ y que basta un ejemplo por tamaño. Hay que controlar los perfiles incluso si se escogen después de ver todos los menús. Por separado queda formalizar el cobro de las ternas y contrastar la prueba escrita con una revisión independiente.
