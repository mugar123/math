# B-242 · Revisión independiente del criterio de dos franjas

**Dictamen favorable para las dos implicaciones finitas.** Las 37 firmas públicas y las seis definiciones de `Erdos688.Mix` concuerdan con la [lectura congelada](lectura.md), las demostraciones y los apartados 1–3 del [informe del orquestador](../../packets/cruce_lean/informe.md). No encontré discrepancias en ese alcance. El criterio responde a la pregunta literal de B-242. Obtiene huecos para **cada elección entera en todos los primos del corte**. Separa el recuento de ternas como hipótesis universal. No establece por sí solo las hipótesis para todo tamaño grande. La primera inferencia inválida al ampliar el alcance sería dar por disponible el tope $8/n$ a partir de la sola existencia del certificado o de `by_size`.

Revisión de Codex `lectura_cruce`, 27 de diciembre de 2026 UTC. Base de reserva `e34fca380878c11c21025a31ad3d6cbb5fd0d59f`. Copia inicial `HEAD = main = 515e0d6286c1e7ca03494dea6a8a7c3370182e7d`, versiones 77/11/129, sin remoto ni cambios. Entre reserva y copia solo cambia el catálogo. En la primera fase los únicos datos matemáticos fueron los dos extractos y sus huellas. Comuniqué y congelé el SHA-256 `30ae5df48541dd918e8e9e9007ababd0c23cbea9b2c8bab087c01413ec59b043` de `lectura.md` antes de conocer la pregunta matemática de la ficha y consultar las fuentes. Los números de línea siguientes corresponden a esa copia.

## 1. Qué se cuantifica y dónde termina la conclusión

Para $n>1$, denoto por $E,F$ los supremos entero y fraccionario de [RealBridge](../../../RealBridge.lean) y [FractionalBand](../../../FractionalBand.lean). La cobertura fraccionaria distribuye una unidad de masa entre todos los residuos de cada primo con coeficientes no negativos y exige carga total al menos uno en cada posición. Una elección entera se representa con `Weighted.single`, por lo que $E\le F$. Pongo $I=\{1,\ldots,n\}$ y $B=\{p\text{ primo}: n^F<p\le n\}$. Cada $a:\mathbb N\to\mathbb N$ especifica **una** clase por primo. Todo sistema de residuos admite tales representantes, con extensión libre fuera de $B$. En `Gap.holes` se cuenta el complemento en $I$ de la unión de esas clases. Así $g(a)$ es un cardinal, independiente de cualquier precio, incluso en los sitios de precio cero. Las equivalencias de `Bands.mem_band`, `Fractional.mem_primes` y `Gap.mem_holes` respetan ambos extremos y los suelos.

En [MixTransfer](../../../MixTransfer.lean), líneas 13–49, se fijan $n,h\ge1$ enteros, $S,T$ disjuntos con $S\cup T\subseteq B$, $s=|S|$, $t=|T|$, $m=\sum_S1/p$, $\beta=\sum_T1/p$. En $S$ se exige $n^9<p^{25}$, equivalente a $n^{9/25}<p$ por [PrimeBridge.cut_iff](../../../CutBridge.lean). En $T$ no se pide la desigualdad $n^9<p^{25}$, aunque sí la primalidad y la inclusión. Para reales $P>0,H$ se pide
$$
p\le 2P\quad(p\in S),\qquad 1/10\le\beta\le1,\quad
t^2\le n,\qquad 40Pt\le h\le H\le n .
$$
Se necesita un [certificado](../../../Fractional.lean) para $B,I$ de nivel uno. Sus pesos son no negativos, de masa uno y $\le8/n$ sobre $I$. Para $p\in B$, $M(p)$ es un máximo **alcanzado** de la masa de una clase y $\sum_B M(p)<1$. Ni la positividad estricta de cada peso ni condiciones sobre $w$ fuera de $I$ figuran en el tipo.

Con $D=20\,000\,000\,000$, ambas versiones concluyen $\forall a,\ g(a)>H$, es decir, al menos $\lfloor H\rfloor+1$ huecos. A lo anterior se añade en cada versión lo siguiente.

* `quantitative` pide $n\le s^3$ y $DHP^3\le n^2$.
* `quantitative_trimmed` pide $s>0$, $1\,740\,800P^2\le n$, $L\ge n$ real y $DHP^3L\le n^2s^3$. Para **toda** asignación $c$, incluidos sus traslados, debe valer $\sum_{i\in I,\ d_S(c,i)^2\le4s} F_3(d_S(c,i))\le L$. Aquí $d$ cuenta aciertos, $F_k(d)$ cuenta las listas ordenadas de $k$ aciertos distintos, con valor cero para $d<k$. El real $L$ acota una cuenta sin pesos. No hay restricción de cobertura ni de incidencia de $T$.

Los datos son universales bajo esas hipótesis. Basta exhibir un certificado y una elección de parámetros que las cumplan antes de aplicar la conclusión a todas las $a$. El parámetro real $P$ no lleva hipótesis de ser primo ni de coincidir con $n^F$. Si se elige $P=n^F$, se deduce $p>P$ en ambas franjas por la inclusión. Con $H_0=n^2/(DP^3)$ se obtiene $g(a)/n>n/(DP^3)$ siempre que $h\le H_0\le n$ y se verifique el resto. La otra versión permite $H=H_0s^3/L$ bajo sus propias restricciones. Solo mejora el presupuesto si $L<s^3$.

## 2. Reconstrucción de la prueba

Escribo $\mathbb E f=\sum_{i\in I}w_i f_i$, $q_U=(d_U-1)_+$, $G_U(a)$ para los huecos originales con módulos $U$. Los criterios intermedios admiten un conjunto finito $U$ de módulos positivos cualesquiera con $S\cup T\subseteq U$, certificado en $U,I$ y tope $b\ge0$. Para estos criterios uso
$$
A=b(n\beta^2+t^2),\qquad C(G)=b(h+G),\qquad
K(L,G)=(4bL+8)(A+C(G))C(G).
$$

**Un traslado elegido solo por el cruce.** En [MixTranslate](../../../MixTranslate.lean), líneas 12–50, para el sitio fijo $i$ se cuenta en $j$ la clase $(p-1)a(p)+i\bmod p$. Es equivalente a $a(p)+j\equiv i\bmod p$ y evita la resta truncada. [OverlapKernel](../../../OverlapKernel.lean) aplica el teorema chino del resto y las cotas de [PairCount](../../../PairCount.lean) y [PrimeBridge](../../../PrimeBridge.lean). Cada par de primos distintos da una clase en $[1,h]$ con error absoluto a lo sumo uno frente a $h/(pq)$, incluso para $pq>h$. La intersección es vacía y hay $st$ pares en $S\times T$. Si $st\le h(m\beta-r)$, la suma en $j$ es al menos $hr$ en cada $i$. Tras multiplicar por los pesos fijos, sumar e intercambiar las sumas se obtiene
$$
\forall a\quad\exists j\in\{1,\ldots,h\},\quad
\mathbb E[d_S(a+j)d_T(a+j)]\ge r.
$$
Pongo $c(p)=a(p)+j$. El $j$ elegido sirve para la media sobre el intervalo y se aplica a **todos** los módulos. No se afirma una cota inferior puntual simultánea en los sitios. `pick` usa $h\ge1$ y admite $r$ real. El resto del argumento usa cotas válidas para cualquier $c$. Los antecedentes de una sola franja `GapMoment`, `GapTranslate` y `GapShift` no dan simultaneidad de promedios.

**Diagonal y exceso.** En [MixHolder](../../../MixHolder.lean) y [MixCharges](../../../MixCharges.lean) sea $0\le x\le d_S(c)$ entero, $y=d_T(c)$, $z=y\mathbf1_{x>0}$ y $Y=\mathbb E q_{S\cup T}(c)$. Pongo $J=\mathbb E(xz)=\mathbb E(xy)$, $V=\mathbb E(x^2\sqrt z)$, $W=\mathbb E(z\sqrt z)$. Cauchy da $J^2\le VW$, $V^2\le\mathbb E(x^3)J$, $W^2\le \mathbb E(z^2)\mathbb E z$. Si $J>0$ se divide $J^4$ por $J$. En cero basta la no negatividad. La disjunción y `degree_add` dan $z\le q_{S\cup T}(c)$. Siempre $z^2\le F_2(y)+z$. Por tanto
$$
J^3\le\mathbb E(x^3)\,\mathbb E(z^2)\,Y
\le\mathbb E(x^3)(\mathbb E F_2(y)+Y)Y .
$$
Aquí bastan pesos no negativos. [MixSupport](../../../MixSupport.lean) aplica `together_round` a $T,T$ en $[1,n]$. El producto tras descontar la intersección es $y^2-y=F_2(y)$, también en cero. Se descuenta $\sum_T1/p^2$ en el término principal, se acota el error total por $t^2$ y se paga a lo sumo $b$ por pareja en cada posición, lo que da $\mathbb E F_2(y)\le A$. Esta cota es uniforme en $c$.

**Ternas y precios.** [MixCubic](../../../MixCubic.lean) usa $d^3\le4F_3(d)+8$. Para $d=0,1,2$ quedan $0,1,8\le8$ y para $d=3+k$ sobra $3k^3+15k^2+17k+5$. La masa uno paga el sumando 8 una vez. Si $\sum_I F_3(x)\le L$, entonces $\mathbb E x^3\le4bL+8$. Para el grado completo vale $L=s^3$ por [Redundancy](../../../Redundancy.lean), líneas 19–63. Tres primos admisibles distintos tienen producto mayor que $n$ y no pueden dividir una misma diferencia no nula entre sitios. Cada terna sin orden aparece a lo sumo una vez y $6\binom{s}{3}\le s^3$.

[GapPrices](../../../GapPrices.lean), [WeightedRows](../../../WeightedRows.lean) y [GapRepetitions](../../../GapRepetitions.lean) dan para $c$ la carga $\mathbb E d_U\le\sum_U M(p)<1$ y el balance
$$
1+\mathbb E q_U=\mathbb E d_U+\sum_{i\text{ sin aciertos de }U}w_i.
$$
Así $Y\le\mathbb E q_U<bG_U(c)$ por monotonía de grados. Un hueco trasladado $i>j$ procede inyectivamente de $i-j$ en la elección original. El prefijo cuesta a lo sumo $j$. Por [GapHoles](../../../GapHoles.lean) y [MixShift](../../../MixShift.lean), $Y<C(G_U(a))$. No se supone invariancia de $w$ al trasladar.

**Recorte.** [MixLarge](../../../MixLarge.lean) separa $d_S=x+u$ con $u=d_S\mathbf1_{d_S^2>4s}$. Sobre los sitios altos $J'$ se tiene
$$
4s|J'|\le Q=\sum_Iu^2\le s(s+2|J'|)\quad\Longrightarrow\quad Q\le2s^2.
$$
La cota superior para $Q$ viene de [Energy](../../../Energy.lean), líneas 27–99. Dos sitios distintos comparten a lo sumo dos primos por [Centers](../../../concentracion/Centers.lean). Al sumar los tamaños de las clases que pasan por $i$ dentro de $J'$ se obtiene como máximo $d_S(i)+2|J'|$. Cauchy primero en primos y luego dentro de las clases, con pesos $d_S(i)$, da $Q^2\le s(s+2|J'|)Q$. Se trata $Q=0$ por separado. La deducción de $Q\le2s^2$ tampoco divide por $s$.

[MixDiscard](../../../MixDiscard.lean) usa $T\subseteq U$ para $\mathbb E y^2\le A+1$ y Cauchy para $(\mathbb E uy)^2\le2bs^2(A+1)$. Si $2bs^2(A+1)\le\delta^2$ con $\delta\ge0$, el cruce conservado es al menos $\kappa$ tomando $r=\kappa+\delta$. [MixTrim](../../../MixTrim.lean), líneas 31–41, aplica `kept_cross c` y `hL c` a la **misma** elección $c=a+j$. [MixTest](../../../MixTest.lean) identifica `trimmed` con el recuento al umbral original, incluido el empate. Solo se anula el grado alto de $S$. El grado de $T$ y el exceso usado en $Y$ permanecen completos.

**Conclusión y constantes.** [MixFinite](../../../MixFinite.lean) y `MixTest` pasan a $U=B$. Si $\kappa\ge0$ y $g(a)\le H$, se deduce $\kappa^3\le K(L,g(a))\le K(L,H)$, en contradicción con la hipótesis estricta $K(L,H)<\kappa^3$. La monotonía se usa con $0\le g(a)\le H$ y $L\ge0$, esto último también se deduce de `hL a`. Esos criterios generales admiten $H<0$ con conclusión trivial.

En [MixScale](../../../MixScale.lean) y [MixPower](../../../MixPower.lean) se toma $\kappa=s/(80P)$. La cota $m\ge s/(2P)$ implica $m\beta\ge4\kappa$, y $40Pt\le h$ implica $st\le2h\kappa$. Esto alcanza para $r=2\kappa$. Sin recorte basta $r=\kappa$. Con recorte se toma $\delta=\kappa$. Para $b=8/n$ se obtiene $A\le16$, y $2bs^2(A+1)\le272s^2/n\le\kappa^2$ si $n\ge272\cdot80^2 P^2=1\,740\,800P^2$. Además
$$
C(H)\le16H/n\le16,\qquad 4bL+8\le40L/n,\qquad
K(L,H)\le20\,480\,LH/n^2.
$$
El factor $20\,480\cdot80^3=10\,485\,760\,000<D$ deja el signo estricto incluso al agotar $DHP^3L=n^2s^3$, pues $s>0$. En la primera versión se toma $L=s^3\ge n>0$, de donde también $s>0$. Se cancela $s^3$ y queda la escala solicitada.

## 3. Falsaciones y fronteras

**Caso en que cada traslado favorable viola la cota media de parejas.** Para $n=16$, tomo $S=\{3,5,7\}$, $T=\{11,13\}$. Con el 2 añadido, los residuos $(0,0,1,0,2,5)$ en orden creciente de primos cubren todo $I$. Al excluirlo, los pesos
$$
18w_i=\begin{cases}
1 & i=4,5,13,14,\\
2 & 6\le i\le12,\\
0 & \text{en otro caso}
\end{cases}
$$
dan máximos $(6,4,3,2,2)/18$ de suma $17/18<1$. Por tanto $E=F=1/4$ y $B=S\cup T$ exactamente. Tomo $x=d_S$ sin recorte y $a(p)=-18\bmod p$ con representante natural para $p\in B$, $h=54$ y $r=m\beta-6/h=107/45045>0$. Para $0\le j\le54$ y todo sitio con peso positivo, $|i-(j-18)|\le32<3\cdot11$. Un cruce de peso positivo exige $i=j-18$, y entonces coinciden los cinco primos. Los únicos $j$ favorables a `pick` son $22,\ldots,32$. En cada uno, $\mathbb E(xy)$ es $1/3$ o $2/3$ y
$$
\mathbb E F_2(y)\ \ge\ 1/9\ >\ \beta^2+4/54=56450/552123.
$$
Sin embargo, la media de este último momento en los 54 traslados es $2/54=1/27$. Por tanto la segunda cota de [B-240, (15)](../../packets/efectivo/informe.md) para el promedio no se puede imponer al $j$ del cruce por el solo argumento de promedios. El valor uniforme de `MixSupport` con $b=1/9$ es $91012/184041$ y sí sirve.

En la asignación inicial hay cero ternas, pues $105$ no divide ningún $i+18$ en $I$. En cada $j$ favorable hay seis ternas ordenadas, conservadas porque $3^2\le4\cdot3$. Ninguno de estos $j$ hereda el tope cero. Tampoco hay $j$ universal previo a $a$. Para cada $j$ prescrito, tomando $a(p)=-j\bmod p$ el cruce trasladado es cero por $16<33$. Estos ejemplos comprueban los pasos locales. Con $h>n$ no cumplen la escala de `MixTransfer`.

**Prueba exhaustiva independiente.** Rehice el ejemplo del apartado 131 del [cuaderno](../../../Erdos688.ipynb) con pesos $(0,1,1,1,1,2,2,2,2,2,2,1,1,1,1,0)/20$, máximos $(7,4,3,2,2)/20$. Por el teorema chino del resto, las 15.015 elecciones son exactamente los centros $0\le u<15015$ con $a(p)=u\bmod p$. La cota mixta se cumple en todas, incluidas 2.439 de producto cero. Hay al menos dos huecos, con igualdad en alguna elección. Quitar el término $Y$ del paréntesis produce **11.550 fallos**. El primero, $u=35$, da en unidades de $1/20$ los valores $(J,\mathbb E x^3,\mathbb E z^2,\mathbb E F_2(y),Y)=(1,26,1,0,3)$. Con $h=60$ y $r=27/2002$ verifiqué promedio, existencia, coste del prefijo y exceso en 900.900 traslados. En 120.120 sube la cuenta de ternas recortadas.

**Otras fronteras.** Con centro 2 y los cuatro primeros primos de $B$ hay 24 ternas recortadas, pues $4^2=4\cdot4$. Con los cinco no queda ninguna, pues $5^2>4\cdot5$ y no hay otra terna. Si $S=T=\{3\}$, $a(3)=0$ e $i=3$, se tiene $z=1$ y $q_{S\cup T}=0$. Desaparece así el argumento al omitir la disjunción. Con $n=5$ los residuos $(1,2,4)$ para $(2,3,5)$ cubren $I$ y al sumar uno dejan fuera el sitio 1. No cabe suprimir en general el prefijo del traslado.

## 4. Qué falta en el salto y al bajar el corte

[FractionalCut](../../../FractionalCut.lean) demuestra para $n>1$ que la definición con supremo sobre reales coincide con la de cortes positivos, con cero en vacío. Toda cobertura fraccionaria persiste al subir un poco el corte sin alcanzar el siguiente entero en la escala de módulos. Por tanto falla en $F$. Si $F>0$, [FractionalStep](../../../FractionalStep.lean) baja hasta el entero inmediatamente anterior a $n^F$. Como reaparece cobertura y la única posible incorporación es $n^F$, este valor es primo y reponerlo permite cubrir fraccionariamente. Para $n=2$ se tiene $E=F=0$ y $n^F=1$ no es primo. El caso $n=1$ tampoco permite las hipótesis de masa de $T$.

[DualCut](../../../DualCut.lean), línea 14, da algún certificado para $n>1$. En `DualSpace` se acotan también las coordenadas no usadas por el intervalo unidad. La caja contiene todas las elecciones puras. `DualBox` aplica el teorema geométrico de Hahn–Banach de Mathlib para separar estrictamente la imagen compacta convexa de cargas del ortante cerrado $[1,\infty)^I$. Las direcciones positivas del ortante obligan a coeficientes no negativos, de suma positiva por la separación. `DualLevels`, `DualRows` y `DualPrice` normalizan y realizan simultáneamente los máximos por una elección pura. El precio resultante es estrictamente menor que uno. Esto no exige optimizar $w$. [GapFinite](../../../GapFinite.lean) usa $w_i\le M(p)$ para todo $p\in B$, de donde `by_size` permite $b$ si $|B|b\ge1$. Para $b=8/n$ esa condición acaba fallando, ya que $|B|\le\pi(n)=o(n)$. El resultado separado [JumpPrice.eventually_le_eight](../../../JumpPrice.lean) de B-243 sí trata todo certificado de este corte para $n$ suficientemente grande. No es una premisa importada por `MixTransfer`.

**Ensayo de aplicación con los datos escritos.** Uso aquí como resultados escritos [B-240, apartados 3–5](../../packets/efectivo/informe.md) y [B-241, (2)–(4) y apartado 6](../../packets/curvatura/informe.md). Para $\ell=\log n\ge1000$ tomo $P=n^F$, $R=n/P^3$, $S=(P,1{,}21P]\cap\mathbb P$, $T=(n^{0{,}37},n^{0{,}44}]\cap\mathbb P$ y **$h=\lceil n^{0{,}83}\rceil$**. Se tiene $n^{0{,}36}<P<n^{0{,}3685}$, $1{,}21P\le n^{0{,}37}$, $s>0{,}02P/\ell$, $t<3n^{0{,}44}/\ell$, $\beta>0{,}17$, $w_i<3{,}05/n$. También $\beta<1$, pues $M(p)\ge1/p$ por promediar las clases. Resulta $t^2\le n$ y
$$
s^3/n>0{,}02^3 e^{0{,}08\ell}/\ell^3>1,\quad
40Pt<120n^{0{,}8085}/\ell\le h\le2n^{0{,}83}<n^{0{,}8945}/D<H_0<n .
$$
La función $e^{0{,}08\ell}/\ell^3$ crece desde $\ell=1000$ y $2^{64}>2D$ basta para el margen de $h$. También $n/P^2>e^{263}>1\,740\,800$. Así se justifican las condiciones sin recorte. Copiar directamente el $h=\lceil n^{0{,}88}\rceil$ de B-240 puede fallar. En $1000\le\ell\le1001$, por $F>1/e-1{,}12/\ell$,
$$
H_0/n^{0{,}88}<\exp(3{,}36+(1{,}12-3/e)\ell)/D<e^{22}/D<1.
$$
Basta $e<49/18<11/4$, $1{,}12-54/49<0{,}018$ y $(11/4)^{22}<D$. La prueba escrita de B-240 tiene otro presupuesto y no necesita $h\le H_0$.

Para el recorte, B-240 (21) con ponderación, promedio en traslados y restricciones $y>0$ y $x$ por encima de un umbral inferior, **no suministra directamente** `hL`. B-241 (4) sí lo hace en la franja indicada de razón $1{,}21$. Con $K_0=\lceil n/P^2\rceil$, $\lambda=0{,}0175/\sqrt{R\ell}$, $U=\lambda R$,
$$
\sum_{d_S^2\le4s}F_3(d_S)\le8s^2\sqrt{s K_0}\le s^3/\lambda=L .
$$
En efecto $K_0/s<50{,}05R\ell$ y $0{,}14^2\cdot50{,}05<1$. Se usan $1<\lambda$ y $U\le10^{-9}/\ell^3$, de donde $L/n>0{,}02^3/(U\ell^3)\ge8000$. Sirve $H=\lambda H_0=nU/D\le n$ con igualdad en el presupuesto $DHP^3L=n^2s^3$. La cuenta geométrica de B-241 requiere su propia formalización. No se puede ampliar sin más $S$ a $(P,2P]$ ni importar las constantes finales de B-240 o B-241.

**Siguiente paso para B-242.** Para la aplicación eventual sin recorte, enlazar el certificado con B-243 y especializar $P=n^F$, $S=(P,2P]\cap\mathbb P$. [GapRange](../../../GapRange.lean) permite $9/25<F\le3/8$ eventualmente. [Redundancy.dyad_uniform](../../../BandLoss.lean) da $2P\le s\log n$ al usar el entero $P$ del salto, por lo que $s^3\ge n$ eventualmente. Con $h=\lceil n^{0{,}83}\rceil$ y $T=(n^{0{,}38},n^{0{,}43}]\cap\mathbb P$, [BandLimit](../../../BandLimit.lean) da $\beta\to\log(43/38)\in(5/43,5/38)$. Eventualmente $2P\le n^{0{,}38}$, $t^2\le n^{0{,}86}$ y $40Pt\le40n^{0{,}805}\le h\le2n^{0{,}83}<n^{0{,}875}/D\le H_0$. Este enlace corresponde a B-248 y queda fuera del dictamen de B-242. Para obtener desde esta escala la potencia exacta de B-240 hace falta además $P\ll n^{1/e}$, pues la mera convergencia $F\to1/e$ solo da $P=n^{1/e+o(1)}$. La revisión de la localización en B-249 es independiente de esta.

**Descenso y problema 688.** En $c<F$ se incorporan los primos de $(n^c,P]$, incluido $P$. En $c=F$ no se incorpora ninguno. Como control escrito de la pérdida, supóngase $P=n^F$, $16n/P\le H\le n$ y $g(a)>H$ para toda $a$. Se deduce $P\ge16$. Con $c=F-H/(16n\log n)$ y $v=(F-c)\log n$ se tiene $0<v\le1/16<\log P$, de donde $0<c<F\le1$ y $e^v\le 1/(1-v)\le1+2v$. El coste de [GapBudget](../../../GapBudget.lean) es a lo sumo
$$
2n(e^v-1+e^v/P)\le 4nv+4n/P\le H/2.
$$
`Gap.pass_holes` y `Gap.integer_upper` dan más de $H/2$ huecos en todo corte superior o igual a $c$ y $F-E\ge H/(16n\log n)$. En el ensayo de $\ell\ge1000$ la condición de tamaño se cumple porque $H_0P/n=n/(DP^2)>e^{263}/D>16$ y en el caso recortado $H>H_0$. Se pierde un logaritmo al contar todos los enteros. Conservar la tasa del salto al descender requiere otro control, como la criba del apartado 6 de B-240. Sin controlar la pérdida, la mera existencia de huecos para toda elección en $F$ es compatible con $E=F$, como ilustra el ejemplo de 16 sitios.

El [problema 688](../../../docs/STATE.md) pide el orden de $E$ y si $E\to0$. Para demostrar lo segundo hay que excluir toda elección para cada corte positivo fijo y todo $n$ suficientemente grande. Para refutarlo basta construir coberturas a algún corte fijo positivo en tamaños arbitrariamente grandes. El exceso ponderado del traslado no da la cota lineal de exceso sin pesos a corte $0{,}36$ del [obstáculo actual](../../../docs/research/bottleneck-brief.md). Las dos preguntas y esa mejora siguen abiertas.

## 5. Alcance de la lectura y controles

* El productor figura en el relevo de [B-242](../../../docs/research/priority-state.json), líneas 6414–6450, con base `36ece321dd9351053026b7526e0c9d205e932b7f`, versiones 73/11/124. Su informe identifica la copia `e3185e7e8f7abae14e83b37783eaa5243cb3858a`. Comprobé los 9 SHA-256 de la ficha y los 20 del relevo, incluido `8dcae36e7f841917459c6e269964c6bb910683ff551494754241513237fd79ff` del informe.
* Leí completos los 14 módulos `Mix`, incluidas las dos pruebas privadas `pair_real` y `swap`, las fuentes de las definiciones y las 16 premisas, y cerré la lectura de las importaciones locales. El conjunto de [MixTransfer](../../../MixTransfer.lean) e importaciones transitivas locales consta de 84 módulos, con SHA-256 agregado `16cb464bd2ae36dcf1872c181a590fe99ce8f6606f577581b3efed939c1c48a3`. Al añadir `GapBand`, `GapRange`, `GapTail`, `GapUniform`, `GapWindow`, `JumpPrice`, `JumpPriceFinite` y `MomentPrimes` son 92, con SHA-256 `8c4794493d16bdca0a57abca077acd1fb642deaaf7fcfa79d5fed037ef380460`. Cada agregado se calcula en memoria sobre texto UTF-8 ordenado por ruta relativa, con una línea por fichero formada por SHA-256 hexadecimal, dos espacios, ruta y salto de línea LF. Leer las importaciones no implica revisar de nuevo cada resultado ajeno al argumento.
* Cotejé los 66 bloques de [tipos](tipos.txt) y los 16 de [premisas](premisas.txt) contra el módulo y espacio de nombres correspondientes. El [extractor](extraer.py) es textual. Omite las pruebas y no reproduce por sí solo el contexto de elaboración. En las fuentes consulté también las aperturas de espacios de nombres, las conversiones de naturales a reales y los delimitadores de las declaraciones. No encontré hipótesis omitidas. Los 37 teoremas están enumerados en `auditar.py` y `research/lean/compuerta.sh`. Cada uno tiene una directiva `#print axioms` en su módulo. Los 14 módulos figuran en `lakefile.toml`.
* Leí íntegros los informes B-240, B-241, B-242 y B-243 para cotejar los insumos usados. El [estado](../../../docs/STATE.md) y el resumen del obstáculo se consultaron completos. Fueron parciales las lecturas del catálogo, el diario, los intentos y el cuaderno, limitadas a las entradas pertinentes. SHA-256 del cuaderno `26cf89d9e43ff4b541f3fb427999b463bbaf0217830bf79c20c3be52f5c30e42`. No audité Mathlib. La referencia a compilación en Lean 4.36.0 y a los axiomas `propext`, `Classical.choice` y `Quot.sound` procede del informe del productor. Por encargo no ejecuté Lean. El presente dictamen es de fidelidad y reconstrucción matemática, con cálculos exactos aparte. La comprobación de integración queda a cargo del orquestador.
* Cotejé además `main` en `82c9f37de09c8015715c532eb2e10a4ad0b6ccaf`, versiones 79/11/137. Las adiciones de B-244 y B-245 en el estado y los nuevos módulos de otras fichas no cambian el enunciado de 688, la ficha, reserva o relevo examinados, los 92 módulos, los informes comparados ni los recortes. Mi copia permanece en 77/11/129.

Con Python 3.12.14 y Git 2.56.1 ejecuté desde la raíz de la copia los siguientes controles.

~~~sh
export PYTHONDONTWRITEBYTECODE=1
python3 research/statement_checks/lectura28/extraer.py
sed 's|  tipos.txt$|  research/statement_checks/lectura28/tipos.txt|' research/statement_checks/lectura28/fuentes.sha256 | sha256sum --check
sed 's|  premisas.txt$|  research/statement_checks/lectura28/premisas.txt|' research/statement_checks/lectura28/premisas.sha256 | sha256sum --check
python3 -B research/packets/efectivo/verificar.py
python3 -B research/packets/efectivo/verificar.py --self-test
python3 -B research/packets/curvatura/verificar.py
python3 -B research/packets/curvatura/verificar.py --self-test
git diff --check
python3 tools/check_public.py
~~~

El extractor confirmó los cuatro ficheros, sin regeneración. Las 27 y 15 entradas de los manifiestos coinciden. Ambos verificadores ordinarios devolvieron `CONTROL_OK` y código 0. Los dos `--self-test` devolvieron código 10 como se esperaba al suprimir la diagonal en $n=6$ y al cambiar de 2 a 1 el coeficiente del término mixto de la curvatura, con resto 56 módulo 107. `git diff --check` sin diagnósticos. El control público indicó 2347 archivos, 454 módulos, 241 lemas y objetivos, 106 investigaciones, 8 reservas y `Control local OK`. Comprobé también los dos Markdown nuevos, fuera del índice. `git diff --no-index --check` frente a `/dev/null` devolvió 1 por la diferencia, sin avisos de espacios.

## Apéndice · Reproducción del control de 16 sitios

Ejecuté el bloque con Python 3 sin optimización. Se suman los numeradores enteros de los pesos. Las tres cantidades multiplicadas a la derecha y el cubo de la izquierda llevan el mismo denominador. La salida fue `15015 11550 900900 120120 11 107/45045`.

~~~python
from fractions import Fraction as R
from math import prod
I = range(1,17)
S, T = (3,5,7), (11,13)
B = S+T
N = prod(B)
m, beta = (sum(R(1,p) for p in V) for V in (S,T))
assert m == R(71,105) and beta == R(24,143)
assert all(16**9 < p**25 for p in S)
def caps(w):
    return [max(sum(w[i-1] for i in I if i%p == r) for r in range(p)) for p in B]
def degree(i,u,V):
    return sum((i-u)%p == 0 for p in V)
def triples(u,V):
    d = (degree(i,u,V) for i in I)
    return sum(x*(x-1)*(x-2) for x in d if x*x <= 4*len(V))
def stats(u,w):
    J = X = Z = W = Y = G = G_w = charge = 0
    for i,v in zip(I,w):
        x,y = degree(i,u,S), degree(i,u,T)
        J += v*x*y
        X += v*x**3
        Z += v*y*y*(x>0)
        W += v*y*(y-1)
        Y += v*max(x+y-1,0)
        G += (x+y == 0)
        G_w += v*(x+y == 0)
        charge += v*(x+y)
    L = triples(u,S)
    assert charge == sum(w)+Y-G_w < sum(w)
    assert Y < G_w <= max(w)*G
    assert J**3 <= X*Z*Y <= X*(W+Y)*Y
    assert L <= 27 and X <= 4*max(w)*L + 8*sum(w)
    assert W <= max(w)*(16*beta**2+4)
    return J,L,G,Y,X,Z,W

assert [i for i in range(1,6) if all((i-r-1)%p for p,r in zip((2,3,5),(1,2,4)))] == [1]
assert all(any((i-r)%p == 0 for p,r in zip((2,3,5),(1,2,4))) for i in range(1,6))
assert all(any((i-r)%p == 0 for p,r in zip((2,)+B,(0,0,1,0,2,5))) for i in I)
assert (triples(2,B[:4]),triples(2,B)) == (24,0)
w = (0,)+(1,)*4+(2,)*6+(1,)*4+(0,)
assert sum(w) == 20 and caps(w) == [7,4,3,2,2]
A = [stats(u,w) for u in range(N)]
assert N == 15015 and min(a[2] for a in A) == 2 and sum(a[0]==0 for a in A) == 2439
bad = [(u,J,X,Z,W,Y) for u,(J,L,G,Y,X,Z,W) in enumerate(A) if J**3 > X*W*Y]
assert len(bad) == 11550 and bad[0] == (35,1,26,1,0,3)
k = m*beta - R(6,60)
assert k == R(27,2002)
up = 0
for u,a in enumerate(A):
    V = [A[(u+j)%N] for j in range(1,61)]
    assert sum(v[0] for v in V) >= 60*20*k and max(v[0] for v in V) >= 20*k
    for j,v in enumerate(V,1):
        assert v[2] <= a[2]+j and v[3] < 2*(a[2]+j)
        up += v[1] > a[1]
assert up == 120120
assert all(degree(i,0,S)*degree(i,0,T)==0 for i in I)

w = tuple(1 if i in (4,5,13,14) else 2 if 6<=i<=12 else 0 for i in I)
assert sum(w) == 18 and caps(w) == [6,4,3,2,2]
V = [stats(j-18,w) for j in range(55)]
k = m*beta - R(6,54)
assert k == R(107,45045) and V[0][:2] == (0,0)
good = [j for j in range(1,55) if V[j][0] >= 18*k]
assert good == list(range(22,33))
assert {(V[j][0],V[j][1],V[j][6]) for j in good} == {(6,6,2),(12,6,4)}
assert R(sum(v[6] for v in V[1:]),18*54) == R(1,27) < beta**2+R(4,54) < R(1,9)
assert beta**2+R(4,54) == R(56450,552123)
assert (16*beta**2+4)/9 == R(91012,184041)
print(N,len(bad),60*N,up,len(good),k)
~~~
