# B-248 · Dictamen independiente sobre los huecos en el corte fraccionario

Codex, revisión `lectura_movil`, 27 de diciembre de 2026 UTC. La producción corresponde al orquestador, `franja_movil`. Revisé íntegros los siete módulos `Mobile` y su [informe](../../packets/franja_movil/informe.md), con los antecedentes indicados abajo. Esta lectura matemática y de tipos se hace sobre la copia `213561e5523927d06cb47a32353f0effe68bfcc9`, reserva `eed5cc51c843b11d9dd5711255b9347c842e8cf6`, versiones 77/11/134.

**Dictamen favorable para las dos conclusiones y sus 15 lemas públicos.** No encontré un paso inválido. Para todo $n$ suficientemente grande, cada elección de clases para **todos** los primos en $(P,n]$ deja estrictamente más de $n^2/(2\cdot10^{10}P^3)$ huecos. El resultado con ternas admite una ganancia si la estimación truncada es uniforme y se refiere a la franja exacta. La escala es eventual. Los tipos no dan un umbral efectivo ni una separación de exponentes por sí solos.

**Pregunta y prueba de fallo.** Intenté hacer fallar la conclusión en el primer extremo abierto, en el paso de la estimación dual a todos los primos o en el sitio añadido al redondear la ventana. Una cota de huecos para dos subfamilias, un certificado que dependiera del traslado elegido o un recuento de ternas limitado a la elección inicial no justificarían la transferencia invocada. El criterio de cierre fue localizar el primer error o reconstruir la cadena hasta las dos desigualdades estrictas. El §6 examina aparte una posible adaptación escrita de B-241. No interviene en el dictamen.

## 1. Qué se cuenta y qué se cuantifica

Sea $n\in\mathbb N$, $n>1$, $I=\{1,\ldots,n\}$. En `Bands.band n u v` los extremos son $\lfloor n^u\rfloor$ y $\lfloor n^v\rfloor$ en un intervalo natural abierto por la izquierda y cerrado por la derecha, filtrado por primalidad. Por tanto
$$
 A(c)=\operatorname{band}(n,c,1)=\{p\text{ primo}:n^c<p\le n\}.
$$
En [WeightedRows](../../../WeightedRows.lean), [Fractional](../../../Fractional.lean) y [FractionalBand](../../../FractionalBand.lean), `Covers n c` significa que existen números $\mu_p(r)\ge0$ para $0\le r<p$, $\sum_r\mu_p(r)=1$ por cada $p\in A(c)$, y $\sum_{p\in A(c)}\mu_p(i\bmod p)\ge1$ para cada $i\in I$. Las funciones están definidas en todos los naturales. Solo importan esas restricciones. El corte $F=$ `Fractional.exponent n` toma el supremo sobre los $c$ reales factibles. `positive_sup` lo identifica con el supremo sobre los positivos, con valor cero para el conjunto vacío.

Hay una precisión de lenguaje en la ficha. El «máximo fraccionario» es el **supremo no alcanzado**. En [FractionalCut](../../../FractionalCut.lean), si $c$ es factible, se elige $b>c$ con $n^b<\lfloor n^c\rfloor+1$. La familia no cambia y $c<b\le F$. En sentido inverso, para $0\le c<F$ la monotonía da factibilidad. En consecuencia $A(F)$ ya es infactible. Si $F>0$, escribamos $P=n^F$, $k=\lceil P\rceil-1\ge1$. El corte $\log k/\log n<F$ vuelve a ser factible y los enteros mayores que $k$ son precisamente los enteros $\ge P$. La diferencia solo puede consistir en $P$ mismo. Así [FractionalStep.endpoint_prime](../../../FractionalStep.lean) obliga a que $P$ sea primo y $\le n$. Al reponerlo se recupera factibilidad fraccionaria. El «si lo hay» del informe es inocuo y puede precisarse porque $F>0$ en el rango eventual.

En lo sucesivo $A=A(F)$. Una elección es $a\colon\mathbb N\to\mathbb N$. Para $R\subseteq A$ escribo
$$
 D_R(a,i)=\#\{p\in R:a(p)\bmod p=i\bmod p\},\qquad
 g(F,a)=\#\{i\in I:D_A(a,i)=0\}.
$$
Son `Energy.degree` y el cardinal de `Gap.holes` por [Energy](../../../Energy.lean) y [GapHoles](../../../GapHoles.lean). Cualquier colección de una clase por primo tiene representantes naturales y se extiende arbitrariamente fuera de $A$. Los valores extra y los múltiplos de $p$ añadidos a $a(p)$ no influyen. Esto concuerda con la elección entera de [RealBridge](../../../RealBridge.lean). Al reducir $A$ los huecos **crecen** en sentido débil, por lo que bastaría un error de sentido aquí para invalidar el objetivo.

Pongo
$$
 \begin{aligned}
 S&=(P,2P]\cap\mathbb P, & s&=|S|, &
 T&=(n^{38/100},n^{43/100}]\cap\mathbb P, & t&=|T|,\\
 h&=\lceil n^{83/100}\rceil, & D&=20\,000\,000\,000, &
 H_0&=\frac{n^2}{DP^3}.
 \end{aligned}
$$
Para $d_i=D_S(c,i)$ sea
$$
 U(c)=\sum_{\substack{i\in I\\d_i^2\le4s}}d_i(d_i-1)(d_i-2).
$$
El filtro conserva la igualdad. Son ternas **ordenadas de primos distintos** en un mismo sitio, sin pesos, sin exigir acierto de $T$ ni otro umbral inferior. Las restas naturales de `Mix.trimmed_eq` en [MixTest](../../../MixTest.lean) dan cero para grados 0, 1, 2, igual que el producto entero.

La lectura conjunta de los dos teoremas, tomando un umbral común, es
$$
 \exists N\ \forall n\in\mathbb N,\ n\ge N\Longrightarrow
 \begin{cases}
  \forall a,\quad H_0<g(F,a),\\
  \forall L,H\in\mathbb R,\quad
  \big[n\le L,\ H_0\le H\le n,\ (\forall c,\ U(c)\le L),\
       DHP^3L\le n^2s^3\big]\Longrightarrow
       \forall a,\ H<g(F,a).
 \end{cases}
$$
Los símbolos $a,c$ en estas dos líneas son funciones $\mathbb N\to\mathbb N$. Los cardinales se comparan como reales y la primera línea equivale a tener al menos $\lfloor H_0\rfloor+1$ huecos. $L,H$ pueden depender de $n$. El umbral es independiente de ambos y de las funciones. La cota universal de $U$ puede demostrarse para las restricciones a $S$, pues solo estas intervienen. Su aplicación formal incluye elecciones trasladadas.

## 2. Reconstrucción del testigo y de los ingredientes analíticos

**Certificado.** En [DualCut](../../../DualCut.lean), `critical_certificate` se obtiene del fallo en $F$ para $n>1$. La cadena `DualSpace`, `DualBox`, `DualLevels`, `DualRows`, `DualPrice` y `DualStrict` separa estrictamente el compacto convexo de cargas posibles del ortante cerrado de coordenadas $\ge1$. El conjunto de cargas es no vacío por positividad de todos los módulos, incluso si la familia es vacía. La separación orientada hacia el ortante da coeficientes no negativos, porque cada coordenada puede crecer sin límite. La separación estricta excluye el funcional nulo. Dividiendo por su suma y tomando las mejores clases simultáneamente se obtiene
$$
 w_i\ge0,\quad\sum_{i\in I}w_i=1,\quad
 M_p=\max_{0\le r<p}\sum_{\substack{i\in I\\i\equiv r\bmod p}}w_i
 \quad(p\in A),\qquad\sum_{p\in A}M_p<1.
$$
Es exactamente `Certificate A (Icc 1 n) 1 w M`, incluidas las cláusulas de cota y de realización del máximo. No se requiere optimizar $w$. Para **cada** elección $c$ se deduce $\sum_i w_iD_A(c,i)\le\sum_A M_p<1$.

**Tamaño de las franjas fijas.** Para $0<u<v\le1$ fijos, la masa recíproca entre $x=n^u$ e $y=n^v$ tiende a $\log(v/u)$. La suma de Abel usada en los antecedentes da, escribiendo $\pi(z)$ para la cuenta hasta $\lfloor z\rfloor$,
$$
 \frac{\pi(y)}y-\frac{\pi(x)}x+\int_x^y\frac{\pi(z)}{z^2}\,dz.
$$
El teorema cualitativo de los números primos controla el cociente con $z/\log z$ en toda la cola $z\ge x$. Los extremos tienden a cero y la integral modelo es $\log(v/u)$. El error al sustituir $n/p$ por techos y dividir la suma por $n$ es a lo sumo $\pi(n)/n=o(1)$. Así se justifican las entradas de [Bands](../../../Bands.lean), [BandLimit](../../../BandLimit.lean) y [GapRange](../../../GapRange.lean). Para $c=9/25<e^{-1}$ la masa hasta $n$ supera 1 y la mezcla uniforme cubre. Para $c=3/8>e^{-1}$ la suma de techos es menor que $n$ y [GapUniform.nominal_price](../../../GapUniform.lean) impide cubrir. Se obtiene eventualmente $9/25<F\le3/8$. No he sustituido una variable $F$ en una convergencia para exponentes fijos.

**Cota uniforme del mismo testigo.** En [JumpPriceFinite](../../../JumpPriceFinite.lean) y [JumpPrice](../../../JumpPrice.lean), sea $A_p=\lceil n/p\rceil$, $Q=(n/3,n]\cap\mathbb P$ y $V=(n/2,n]\cap\mathbb P$. Los cocientes naturales de la fuente equivalen a esos cortes sobre enteros. Para $n\ge9$ y $1/3<F\le1/2$ se tiene $P\le\sqrt n\le n/3$, de modo que $V\subseteq Q\subseteq A$. La cobertura fraccionaria con $P$ repuesto implica $n\le A_P+\sum_A A_p$. Para cada $i\in I$ se tienen $M_p\ge1/p$ por promedio y $M_p\ge w_i$ por su fila. Según $p$ esté fuera de $Q$, en $Q\setminus V$ o en $V$, se usa $A_p\le n/p+1,3,2$ respectivamente. Por ello
$$
 A_p+\mathbf1_Q(p)(nw_i-2)+\mathbf1_V(p)\le nM_p+1,\qquad
 |Q|(nw_i-2)+|V|<|A|+A_P .
$$
Al escalar por $\log n/n$, el lado derecho tiene límite superior a lo sumo 1, pues $|A|\le\pi(n)$ y $A_P\le2n/P$. Si $nw_i\ge C$ para un $C>11/4$, el izquierdo queda minorado por una expresión de límite $(2/3)(C-2)+1/2>1$. Esto vale uniformemente en el certificado y en $i$. `eventually_le_eight` basta con $C=8$. El testigo se escoge una vez para $A$ antes de elegir clases o traslados.

## 3. Dictamen por afirmación de los siete módulos

Todas las afirmaciones de esta sección tienen **dictamen favorable**. Indico dónde se comprueban las hipótesis susceptibles de perderse al componerlas. Los números de línea son los del inicio de cada declaración en la copia.

### [MobileCount](../../../MobileCount.lean) · La variable real

* `mem_dyadic` (19). Para todo real $x\ge0$, el conjunto es la diferencia entre primos hasta $\lfloor 2x\rfloor$ y primos hasta $\lfloor x\rfloor$. La primalidad del candidato se obtiene del primer conjunto, de modo que restar el segundo equivale precisamente a $x<p$. Si $p=x$ se excluye y si $p=2x$ se conserva cuando es primo. Por ejemplo $x=5/2$ conserva 5 y $x=5$ lo excluye. Para $x=0$ la franja es vacía. Con $x=P$ en el rango eventual se excluye el primo $P$ y $2P$ es compuesto.
* `dyadic_card` (29). Para $x\ge0$ el segundo conjunto está contenido en el primero. La resta natural se convierte sin truncamiento a $\pi(2x)-\pi(x)$ en reales. Es importante tomar el suelo de $2x$, no duplicar el suelo de $x$.
* `dyadic_lower` (38). La eventualidad aquí es sobre **reales** $x\to+\infty$. Para $x>1$ con $\log x\ge5\log2$ y ambas estimaciones asintóticas válidas, $\log(2x)\le(6/5)\log x$. La cota inferior de $\pi(2x)$ con factor $9/10$ da al menos $(3/2)x/\log x$. La superior de $\pi(x)$ con factor $11/10$ deja $(2/5)x/\log x\ge x/(4\log x)$. Los denominadores son positivos. No se exige que el extremo se mueva monótonamente.

### [MobileBounds](../../../MobileBounds.lean) · Composición en el corte

* `power_eventually` (17). Para reales fijos $a<b$, $C>0$, basta $n^{a-b}<1/C$ con $n>0$. Se concluye $Cn^a\le n^b$ eventualmente.
* `base_bounds` (27). La estimación del §2 y la monotonía de la potencia real para $n\ge1$ dan $n^{9/25}\le P\le n^{3/8}$. Se debilita la cota estricta de abajo sin perjuicio.
* `base_atTop` (34). Basta el minorante $n^{9/25}\to+\infty$. Se puede aplicar la estimación anterior de primos a $x=P$ con un umbral en $n$.
* `cube_size` (39). La diferencia $9/25-1/3=2/75$ es positiva. Para $n$ grande, $1<P\le n$ y $4\log n\le n^{2/75}$, de donde $4n^{1/3}\log P\le n^{9/25}\le P$. Luego $s\ge n^{1/3}$ y $s^3\ge n$. Se usa el logaritmo de $P$ con el signo correcto.

### [MobileSupport](../../../MobileSupport.lean) · Extremos y disjunción

* `upper_weight` (17). La masa $\beta=\sum_{q\in T}1/q$ tiende a $\log(43/38)$. Al aplicar $\log z\le z-1$ a la razón y a su inversa se obtiene $1/10<5/43\le\log(43/38)\le5/38<1$. Es suficiente para $1/10\le\beta\le1$ eventualmente.
* `upper_square` (33). Para todo $n\ge1$, `Gap.band_max` da $t\le n^{43/100}$, luego $t^2\le n^{86/100}\le n$. No es preciso controlar $t^2$ por $h$.
* `split_bands` (43). La diferencia $38/100-3/8=1/200$ absorbe el factor 2 y da $2P\le n^{38/100}$. Si hay igualdad, el punto común de los intervalos cerrados solo podría entrar en $S$, porque $T$ lo excluye. En el otro extremo $T$ incluye un primo igual a $n^{43/100}$ si lo hay. Se obtiene a la vez disjunción y $S\cup T\subseteq A$. Esta inclusión y la disjunción son hipótesis distintas de la transferencia.

### [MobileWindow](../../../MobileWindow.lean) · Presupuesto de la ventana

* `enough_width` (17). $40Pt\le40n^{161/200}\le n^{83/100}\le h$. La diferencia de exponentes es $1/40$.
* `width_le` (30). Por [GapWindow.window_bound](../../../GapWindow.lean), $1\le h<n^{83/100}+1\le2n^{83/100}$. Así $DhP^3\le2D n^{391/200}\le n^2$ pues $2-391/200=9/200>0$. El factor $2D$ paga el redondeo completo incluso junto a una potencia entera. Se obtiene $h\le n^{7/8}/D\le H_0$. La desigualdad estricta sugerida en la ficha para la cota intermedia también vale eventualmente, aunque el tipo solo requiere la débil.
* `allowance_le` (49). $P^3\ge n^{27/25}\ge n$ basta para $H_0\le n$. Es independiente de $s^3\ge n$.
* `small_square` (65). $1\,740\,800 P^2\le1\,740\,800 n^{3/4}\le n$ eventualmente. Este margen se usa para retirar grados altos.

### [MobileInput](../../../MobileInput.lean), [MobileHoles](../../../MobileHoles.lean) y [MobileTrim](../../../MobileTrim.lean)

* `prepared` (34). La intersección finita de eventualidades da `Ready n`. Se aplican al mismo $n$ las cotas de los apartados previos, $n>1$, $P>0$, $1\le h$ y el certificado con su tope simultáneo. Para $p\in S$, `Gap.band_admissible` y [PrimeBridge.Admissible](../../../PrimeBridge.lean) exigen primalidad, $p^{25}>n^9$ y $p\le n$. Las tres se siguen de $p\in A$ y el extremo **abierto** $p>P\ge n^{9/25}$. Para $q\in T$ se usa primalidad por `mem_band`. Se conserva $p\le2P$.
* `holes_at_endpoint` (14). El testigo de `Ready.cert` llena las premisas de [Mix.quantitative](../../../MixTransfer.lean) sobre $A$. Con $H=H_0$ el último coste es una igualdad $DH_0P^3=n^2$ por $P>0$. El §4 explica por qué la conclusión sigue siendo estricta.
* `holes_with_triples` (14). Se deduce $s>0$ de $0<n\le s^3$ y $h\le H$ de $h\le H_0\le H$. Se pasa el tope de $U$ para toda elección a `Mix.quantitative_trimmed`, junto con $n\le L$, $H\le n$, el coste y el margen cuadrático. La variante tiene contenido para $L=s^3,H=H_0$. Con una mejora hasta $n\le L<s^3$ el límite superior admisible de $H$ es $\min(n,H_0s^3/L)$.

## 4. Por qué el cruce implica huecos para todos los primos

Reconstruí la transferencia de [B-242](../../packets/cruce_lean/informe.md) desde las definiciones. Escribo $\mathbb E f=\sum_{i\in I}w_i f_i$, $b=8/n$, $m=\sum_{p\in S}1/p$, $\kappa=s/(80P)>0$. Los pesos son los del §2 y no varían en la media sobre traslados.

**Traslado común.** Por [MixScale](../../../MixScale.lean), $m\beta\ge s/(20P)=4\kappa$ y $st/h\le2\kappa$. Fijado $i$, el acierto de $a(p)+j$ equivale a $j\equiv i-a(p)\pmod p$, representado en naturales por $i+(p-1)a(p)$. Para cada pareja $p\in S,q\in T$ hay una clase de $j$ módulo $pq$ por coprimalidad. En $1\le j\le h$ el error respecto de $h/(pq)$ es a lo sumo uno. El error total es a lo sumo $st$, sin diagonal por disjunción. Sumando con los mismos $w_i$ y permutando las dos sumas, [MixTranslate.pick](../../../MixTranslate.lean) proporciona **un** $j$ común con
$$
 \mathbb E[d y]\ge2\kappa,\qquad
 c(p)=a(p)+j,\quad d_i=D_S(c,i),\quad y_i=D_T(c,i).
$$
Para la versión sin recorte se puede pedir directamente $\kappa$, como hace `quantitative`.

**Gasto en los bordes.** Para $v=D_A(c,i)$ se cumple $1+(v-1)_+=v+\mathbf1_{v=0}$. Como $\mathbb E D_A(c,\cdot)<1$,
$$
 Y=\mathbb E(D_{S\cup T}(c,\cdot)-1)_+
 \le\mathbb E(D_A(c,\cdot)-1)_+
 <\sum_{i:D_A(c,i)=0}w_i
 \le b\big(g(F,a)+h\big).
$$
En efecto, un hueco de $c$ con $i>j$ se inyecta en los de $a$ mediante $i-j$. Se pueden perder los primeros $j$ sitios, **incluido $j$**, y $j\le h$. Es [MixShift.charge_shift](../../../MixShift.lean), con [GapHoles.shift_card](../../../GapHoles.lean). La desigualdad de exceso usa los conjuntos en el sentido correcto y la cota estricta usa el universo $A$ completo.

**Momentos y diagonal.** Por [MixSupport](../../../MixSupport.lean), las parejas ordenadas de primos **distintos** de $T$ aportan
$$
 \mathbb E[y(y-1)]\le B_T=b(n\beta^2+t^2)\le16.
$$
Para cada pareja hay a lo sumo $n/(qq')+1$ sitios, y se aplica el tope de peso. Para $x=d$ o $x=d\mathbf1_{d^2\le4s}$, sea $z=y\mathbf1_{x>0}$. En su apoyo $x>0$ implica $D_{S\cup T}\ge1+y$. Se tiene $\mathbb E z\le Y$ y $z^2\le y(y-1)+z$. Por [MixCharges](../../../MixCharges.lean) y [MixHolder](../../../MixHolder.lean), aplicando Hölder a $x,z^{2/3},z^{1/3}$,
$$
 (\mathbb E[xy])^3=(\mathbb E[xz])^3
 \le\mathbb E[x^3]\ \mathbb E[z^2]\ \mathbb E[z]
 \le\mathbb E[x^3]\,(B_T+Y)Y.
$$
La diagonal se paga con $Y$ en ese apoyo. Antes del recorte, sobre **todo** $I$, solo usamos $\mathbb E[y^2]\le B_T+1$ gracias a $D_T\le D_A$ y al certificado.

**Pérdida del recorte.** Sea $J=\{i\in I:d_i^2>4s\}$ y $R=\sum_J d_i^2$. Dos sitios distintos no pueden compartir tres primos de $S$, ya que su producto superaría $n$ y dividiría una diferencia no nula menor que $n$. Al fijar $i\in J$ y sumar las longitudes sobre $J$ de sus filas incidentes se obtiene a lo sumo $d_i+2|J|$. Si $C_p$ es la fila elegida sobre $J$, entonces $R=\sum_{p\in S}\sum_{i\in C_p}d_i$. Cauchy primero en $p$ y después dentro de cada fila da
$$
 R^2\le s\sum_{i\in J}d_i^2(d_i+2|J|)\le s(s+2|J|)R.
$$
Se trata $R=0$ por separado. De $4s|J|\le R\le s(s+2|J|)$ resulta $R\le2s^2$, como en [Energy](../../../Energy.lean) y [MixLarge](../../../MixLarge.lean). Por [MixDiscard](../../../MixDiscard.lean),
$$
 (\mathbb E[d y\mathbf1_J])^2
 \le 2bs^2(B_T+1)\le272s^2/n\le\kappa^2
$$
pues $272\cdot80^2=1\,740\,800$. Queda $\mathbb E[xy]\ge\kappa$.

**Ternas y coste estricto.** Para todo grado natural $x$, $x^3\le4x(x-1)(x-2)+8$, incluidos los tres grados pequeños. Para $x=3+k$ la holgura es $3k^3+15k^2+17k+5$. En la versión completa, cada terna ordenada de primos distintos de $S$ cabe en a lo sumo un sitio por la misma divisibilidad, y hay a lo sumo $s^3$ ternas. Para la versión recortada se usa $U(c)\le L$ **después** de seleccionar $j$. Por [MixCubic](../../../MixCubic.lean) y [MixTrim](../../../MixTrim.lean), en ambas versiones $\mathbb E[x^3]\le4bL+8\le40L/n$ tomando $L=s^3$ en la primera.

Si $g(F,a)\le H$, entonces $Y\le16H/n\le16$ dado $h\le H\le n$. Al combinar los márgenes de [MixFinite](../../../MixFinite.lean), [MixTest](../../../MixTest.lean) y [MixPower](../../../MixPower.lean) se obtiene
$$
 \kappa^3\le (40L/n)\,32\,(16H/n)
 =20\,480\,LH/n^2
 \le\frac{20\,480}{D}\frac{s^3}{P^3}
 <\frac{s^3}{80^3 P^3}=\kappa^3 .
$$
En efecto, $20\,480\cdot80^3=10\,485\,760\,000<D$. Queda margen incluso en la igualdad del coste y sin explotar la estricta del testigo al final. No se pierde una unidad al volver al cardinal natural.

## 5. Qué coincide con las pruebas escritas

* Los §§1–3 del informe B-248 coinciden con los tipos en extremos, cuantificadores y constantes. En el §4 el alcance matemático y la necesidad de estudiar el descenso son correctos. Las dos compilaciones y los axiomas observados allí son datos declarados por el productor. El §7 precisa mi comprobación estática.
* [B-240](../../packets/efectivo/informe.md), §§3–7, emplea $S'=(P,1{,}21P]$, $T'=(n^{0{,}37},n^{0{,}44}]$ sobre primos, $h'=\lceil n^{0{,}88}\rceil$ y $w_i<3{,}05/n$ para $\log n\ge1000$. En el propio extremo obtiene más de $(0{,}0312/3{,}05)n^2/P^3$ huecos y paga además los primos que se incorporan al bajar el corte. Su (21) pide una media ponderada en sitios y traslados sobre un apoyo más restringido, con un grado mínimo y un acierto de la segunda franja. Aquí se obtiene una potencia comparable en $P$ con otra constante mediante un traslado elegido y una cota sin peso uniforme de las ternas. El control de $P/n^{1/e}$ y la criba del descenso quedan fuera de B-248.
* [B-241](../../packets/curvatura/informe.md), (4), demuestra una cota sin peso para **cada** elección en $S'$, con el filtro $d_i'^2\le4|S'|$. Al ampliar la familia cambian el grado y el umbral. Puede desaparecer un sumando si el grado supera el umbral nuevo, o aparecer una terna con un primo fuera de $S'$. Por ejemplo, con primos $>89$ en $[1,576]$, $S'=\{97,101,103,107\}$ y $|S|=16$. Hacer coincidir los 16 en 1 retira en $S$ las 24 ternas visibles allí en $S'$. Hacer coincidir solo los otros 12 en dos grupos de seis en 2 y 3, y los primeros cuatro en 1, añade en $S$ dos grupos de 120 ternas. Fuera de esos centros cada grupo aporta a lo sumo un acierto. Los cambios ilustran la falta de una comparación directa. La advertencia del §3 de B-248 es necesaria.

## 6. Ensayo escrito adicional para la franja exacta

**Propuesta de esta lectura, pendiente de revisión independiente.** Al comprobar la última diferencia encontré que se puede conservar el 8 de B-241 (4) en $(P,2P]$ modificando la altura permitida en sus §§2–5. La idea de las filas, los menores y el entero de curvatura procede de [B-241](../../packets/curvatura/informe.md) y su [dictamen](../lectura_curvatura/informe.md), §§1–4. Detallo los cambios para que se puedan refutar por separado. Esta propuesta no está formalizada ni es premisa de B-248.

Sea $\ell=\log n\ge1000$, $K=\lceil n/P^2\rceil$ y $B=\sqrt{sK}$. Por B-240 (13)–(14), usando la franja corta **solo** para minorar el cardinal,
$$
 n^{0{,}36}<P\le(7/4)n^{1/e}<n^{0{,}3685},
 \qquad P/(50\ell)<s<P .
$$
En efecto, hay $P$ enteros en $(P,2P]$ y $2P$ es compuesto. Así $K>n^{0{,}263}$, $K\le1{,}001n/P^2$ y $K/s<50{,}05\ell e^{-0{,}08\ell}<10^{-28}$. Basta evaluar en 1000 por monotonía. En particular $B/s<10^{-14}$ y $B>10^{50}$.

Para cada pareja no ordenada $p,q\in S$, $p\ne q$, la fila tiene coordenadas $(M,z)$ con $M=pq$ y $1\le z\le M$ en la clase común. Sus términos en $I$ son $i=z+jM$ con $0\le j<K$. Una marca es un tercer primo $r$ que acierta allí y para el que $d_i^2\le4s$. Cada $r$ marca la fila a lo sumo una vez porque $pqr>n$. La marca impone la recta $Y+jX-c(r)=0\bmod r$. Hay $B^2=sK$ etiquetas $(r,j)$. Por factorización única las filas corresponden a puntos distintos. El recuento $U(c)$ es el doble del total de marcas, por los dos órdenes de la pareja.

La cota de coordenadas $P^{2{,}002}$ del informe original ya no se obtiene del nuevo extremo en el umbral indicado. Póngase $a=2{,}004=501/250$. Se cumple $M,z\le4P^2<P^a$, porque $\log P>360$ y $2\log 2<1{,}4<0{,}004\cdot360$. Estas son las comprobaciones en todos los lugares donde interviene la altura.

1. **Múltiplo y factor.** Para un factor irreducible primitivo $G$ de grado $d\ge2$ con más de $32d^2$ filas, sean $l=32d$, $J=\binom{l+2}2$, $m$ el rango de evaluación. Los múltiplos de $G$ dan $m/(J-m)\le63/961$. Se conserva $3J\le P^{0{,}02d}$ por $J\le600d^2$ y $d\le2^d$. Si $T_0=\lfloor P^{4{,}21d}\rfloor$, las evaluaciones de coeficientes entre 0 y $T_0$ en $m$ filas independientes tienen módulo $\le JT_0P^{al}$. La desigualdad
$$
 (32a+0{,}02)\frac{63}{961}=4{,}21-\frac{2243}{480500}<4{,}21
$$
   da menos de $(T_0+1)^J$ vectores distintos. La diferencia de dos polinomios es no nula y se anula en todas las filas. Bézout sobre puntos racionales fuerza que sea múltiplo de $G$, por haber más de $dl$ filas, y el lema de Gauss da cofactor entero. La cota de medida de Mahler de B-241 §3.2 da $\|G\|_\infty\le 2^{33d}JT_0\le P^{4{,}30d}$, pues $4{,}21+0{,}02+33\cdot0{,}7/360<4{,}30$.

2. **Entero de curvatura y rectas.** Cada derivada de orden uno o dos en el punto está acotada por $16^d P^{(4{,}30+a)d}<P^{6{,}32d}$, ya que $4{,}30+a+4\cdot0{,}7/360<6{,}32$. El numerador $\mathcal K_G=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}$ sigue sin ser múltiplo de $G$. En un punto racional con $G_Y\ne0$, cuya existencia se sigue de Bézout y la cantidad de filas, tal divisibilidad forzaría curvatura nula en un arco y una recta racional como factor. Se apartan a lo sumo $3d^2$ ceros. En el resto $0<|\mathcal K_G|\le4P^{18{,}96d}<P^{19d}$. Si la recta de una marca divide la reducción de $G$, la derivada segunda tangencial se anula allí módulo $r$, y $r\mid\mathcal K_G$ incluso en una reducción singular. Al ser distintos esos primos $>P$, se pierden menos de $19d$ marcas por fila. Para grado uno, $G=AX+CY+E$ con al menos dos puntos da $|C|\le P^a$, $|E|\le2P^{2a}$ por producto vectorial. Con $C=0$ no hay factor con coeficiente de $Y$ igual a 1. Con $C\ne0$, un factor de ese tipo exige $r\mid Ci+E$. Salvo un posible cero, $|Ci+E|\le3P^{4{,}8}<P^5$ ya que $a+25/9<4{,}8$ y $2a<4{,}8$. El cero se paga con $2\sqrt s$ y el resto con $5K$, en total menos de $0{,}01 B$.

3. **Determinantes y filas sueltas.** Con $l_0=\lfloor0{,}29 B\rfloor$, $l_1=\lceil100B\rceil$ se tiene $10^4\le l_i<P$. En un grupo de rango completo de tamaño $J$ y determinante $\Delta$, las dos cotas superiores de $\log_P|\Delta|/J$ pasan a $2+(2a/3)l_0<1{,}34l_0$ para el plano y $2+a l_1<2{,}01l_1$ para la curva. El término 2 cubre $J!$ porque $J\le P^2$. La cota inferior por menores se conserva. Para una etiqueta con $v$ marcas, la filtración por las potencias de su recta pierde a lo sumo $D'=l_0+1$ dimensiones por nivel en el plano y $D'=d$ en la curva, donde se retiraron los factores modulares de esa forma. Una base adaptada módulo $r$ levantada por múltiplos enteros de cada potencia, completada en la curva por múltiplos de $G$, da en cada menor de esas filas valoración al menos $\sum_{u<v}\lfloor u/D'\rfloor\ge v^2/(2D')-v/2$. El cambio de base es invertible en la localización en $r$. Las etiquetas de un mismo primo tienen filas disjuntas, lo que permite sumar por Laplace y después en primos. Para la media de marcas restantes $m_*$, Cauchy en las $B^2$ etiquetas da
$$
 (m_*/B)^2\le (2D'/J)(\log_P|\Delta|/J)+(D'/J)m_* .
$$
   En el plano $D'/J=2/(l_0+2)$ y se obtiene $m_*<7{,}7B$. Para la curva, $d\le l_0$ y $D'/J=1/(l_1+(3-d)/2)\le1/(99B)$ dan $m_*<2{,}1B$. Incluso reponiendo $19d$ se queda por debajo de $7{,}7B$. Al agotarse el rango plano, los factores que contienen las filas restantes tienen suma de grados a lo sumo $l_0$. Se separan primero los factores con pocas filas y los ceros de curvatura. Al agotarse el rango de cada curva quedan a lo sumo $dl_1$ filas por Bézout. En total quedan sueltas a lo sumo $35l_0^2+l_0l_1<33 B^2$ filas, cada una con a lo sumo $s$ marcas. Su aporte a la media es a lo sumo $99 B^2/s<0{,}01B$.

Por tanto $U(c)\le 2\binom s2\,8B\le L_*:=8s^2B$ uniformemente en todas las elecciones de la **franja diádica**. Además $L_*\le s^3$ por $8B/s<1$, y
$$
 L_*^2/n^2=64s^5K/n^2>
 \frac{64e^{0{,}08\ell}}{50^5\ell^5}>1
$$
por monotonía desde 1000 y $e>8/3$. Así se pueden tomar
$$
 L=L_*,\qquad H=H_0s^3/L_*=\tfrac18 H_0\sqrt{s/K}.
$$
Se cumple $H\ge H_0$ y también $H\le n$ por $s<P$ y $L_*\ge n$. El coste es una igualdad.

Para esta aplicación escrita desde $\ell=1000$ hay que verificar además el resto de `Ready` a ese tamaño. B-240 §4 da el tope $3{,}05/n<8/n$. Su (10), aplicado a la nueva $T$, encierra $\beta$ entre $5/43-1{,}107/380$ y $5/38+1{,}107/380$. La cota de $s^3$ se sigue de $s^3\ge L_*>n$. Las desigualdades $2<n^{0{,}005}$, $40<n^{0{,}025}$, $2D<n^{0{,}045}$ y $1\,740\,800<n^{0{,}25}$ siguen de $e>8/3$. El resto es finito por los §§1–4. El valor de $H$ obtenido satisface
$$
 H>\frac{\sqrt{20/1001}\,(4/7)^{3/2}}{8D}
       \frac{n^{(3-3/e)/2}}{\sqrt{\log n}}
 >3{,}8\cdot10^{-13}\frac{n^{(3-3/e)/2}}{\sqrt{\log n}} .
$$
Es una constante mucho menor que la de B-241. La utilidad del cálculo es comprobar la compatibilidad con los cuantificadores y la franja de `MobileTrim`. El umbral 1000 de esta propuesta escrita depende de B-240 y de la reconstrucción geométrica, y no figura en las conclusiones de Lean de la ficha.

## 7. Controles, procedencia y alcance

[Control independiente](control.py), SHA-256 `f36488eacc773de678e8f9783a7a10111f786f3c1b4001e4be41d6022104edaa`. Python 3.12.14, biblioteca estándar, enteros y fracciones, sin depender de aserciones. Ejecuté desde la raíz los siguientes modos y repetí las dos primeras líneas con `-O` desde `docs` mediante ruta absoluta.

~~~sh
python3 -B research/reviews/lectura_movil/control.py
python3 -B research/reviews/lectura_movil/control.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_movil/control.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Con y sin optimización se obtuvieron respectivamente código 0 y código 10 para estos dos resultados idénticos entre intérpretes.

~~~text
CONTROL_OK diádicas 975 bandas [(262144, 20390, 171126, 3109888511976), (336463, 25621, 227639, 5528403286227)] elecciones 105 perfiles 985 aumentos 196 sitios_retirados 786 ventana_CRT 85440 precios [234, 525] extensiones [(24, 0), (24, 264)] escalas 6 coordenadas 501/250
VIOLATION: ternas en n = 576 s = 16 j = 0 por grados 0 por intersecciones 336
~~~

* Las 975 pruebas comparan suelos y desigualdades directas en racionales, alrededor de primos y mitades de primos de la forma $p/2$. En $n=2^{50},2^{51}$ se comprueban las franjas con raíces enteras, la primera con $2P=n^{0{,}38}$. Se encierra la masa de $T$ truncando cada recíproco a doce decimales y sumando una unidad de la última cifra por término para el extremo superior. Son parámetros de prueba, sin identificar $P$ con el salto real. En ambos fallan $s^3\ge n$ y $h\le H_0$.
* Para $n=7$ sí se identifica el salto en 2. La elección $(1,0,2,4)$ para $(2,3,5,7)$ cubre todo. Sin el 2 quedan 1 y 5 y el precio uniforme total es $6/7$. Enumerar las 105 elecciones corrigió mi primera expectativa de un solo hueco. La fila larga de 3 toca ambas filas largas de 5, de modo que como máximo se cubren cinco sitios. Contar solo con la franja diádica daría más huecos en esa elección.
* En $n=576$, $P=89$ de prueba, $S$ tiene 16 primos y se usan como apoyo los 24 primeros primos mayores que 178. Es un apoyo auxiliar sintético. Se cuentan los 81 primos de $(89,576]$ con pesos 1 y $1+(i\bmod 3)$, normalizados por 576 y 1152, de precios $234/576$ y $525/1152$. En cinco repartos se verifican momentos, descarte, precio y borde para $0\le j\le196$. Con ocho clases de $S$ por centro 0 y 1, se pasa de 336 ternas a 672 en **cada** traslado positivo, todos con cruce suficiente. El tope $L=n$ inicial no se conserva. El mutante cambia únicamente $\le$ por $<$ en el filtro. La enumeración independiente de intersecciones triples y sus seis órdenes lo detecta en $j=0$. Este ejemplo no satisface $40Pt\le h$. Se verifica aparte el promedio por ambos órdenes en una ventana de 85 440.
* Seis ensayos algebraicos en $n=2^{1200}$ saturan el coste con parámetros sintéticos. También se ensayan los cambios de techo alrededor de potencias exactas y los márgenes racionales del §6. Ningún barrido finito prueba eventualidad.
* Repetí los cuatro modos de `research/packets/efectivo/verificar.py` y `research/packets/curvatura/verificar.py`. Pasaron con código 0 los controles positivos de 65 840 traslados y 634 menores respectivamente. Sus mutantes detectaron la diagonal de apoyo en $n=6$ y el resto 56 módulo 107 con código 10. El análisis estático del nuevo control pasó sin avisos.

**Fuentes.** La reserva del productor era `e34fca380878c11c21025a31ad3d6cbb5fd0d59f`, versiones 77/11/129. Comprobé los SHA-256 de las 11 fuentes de la ficha y las 8 del relevo en la reserva de lectura, la copia y la referencia local `main` observada en `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, versiones 82/13/143, sin remoto. Coinciden. En la copia solo cambió el registro de reservas respecto a la base de lectura. Las ocho evidencias de la producción son las de `3c30c8e62a57026aeb3a93fc4b926f321035aac2`.

| Evidencia | SHA-256 |
|---|---|
| `research/packets/franja_movil/informe.md` | `e70c133cd2eafa5252bf14995b348b04c10e22bbab9e1a93cfd33cabe2067010` |
| `MobileCount.lean` | `f850ed23a212700d0c583eeddc18d4b2482fa98219c4318b349158c8787805cc` |
| `MobileBounds.lean` | `31271af03bd9df7ff65d094b8458363e893e9f689044eeaacad067322635e709` |
| `MobileSupport.lean` | `8014324792806716e254e58a48a7e491d12b62bce467d9842b87e659694dea0a` |
| `MobileWindow.lean` | `3262952da79b7eba8285d1d06457119d3d81a69d1daf819e9ef5df5444d2e88b` |
| `MobileInput.lean` | `b78424705659b59812d09899dfcd31819771020d0c71b1c2c718daf6e3b74a2e` |
| `MobileHoles.lean` | `1aaf0dac22412cbe03353b07bbcbe9ca6dd4fd5bbe3df32b029bfb7eeb74edbd` |
| `MobileTrim.lean` | `26b95c86fbe2bbb8de9e50ee152275f6511913612aeb76aae990d58082931016` |

También cotejé los originales con las fichas y relevos de B-233 a B-236, B-240 a B-243 y B-248 de esta copia y los seis manifiestos `fuentes.sha256` y `premisas.sha256` de `research/statement_checks/lectura27`, `lectura27b` y `lectura28`. Resolví los `.txt` respecto de su carpeta. Al ordenar por ruta única y concatenar en UTF-8 huella, dos espacios, ruta y salto de línea, los 126 ficheros dan `8ecca75f274575d75660fc0c4e41352e53f09a615b4707eb6988fb1e88338556`. Las 19 fuentes directas solas dan `7eb19c55d80faf710dd36c277ea7d45e07bae341c92f6c22b1255f9df60dc603`. El cotejo de huellas no implica una nueva revisión de cada resultado histórico.

Consulté las entradas pertinentes de Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, en especial `WeakPNT.lean` 143, `PrimeCounting.lean` 162 y 261, `AbelSummation.lean` 127 y `LocallyConvex/Separation.lean` 197. La lectura de biblioteca se limita a los resultados usados. Los 17 teoremas aparecen en las órdenes `#print axioms`, `auditar.py` y `research/lean/compuerta.sh`. No ejecuté Lean por la separación de tareas de integración. El productor declara únicamente `propext`, `Classical.choice` y `Quot.sound`. El control público detectó inicialmente una multiplicación en TeX interpretada como enlace. Tras separarla pasó con 2364 archivos y 467 módulos. `git diff --check` también pasó.

**Siguiente paso.** Para el descenso, restar de $H_0$ una cota uniforme de $\sum_{n^c<p\le P}\lceil n/p\rceil$ que incluya $P$ si $c<F$, con el extremo inferior abierto. Para usar la mejora del §6, revisar primero de forma independiente la altura del múltiplo y la valoración de los menores en la franja ampliada. La reproducción global y la decisión de estado corresponden al orquestador.
