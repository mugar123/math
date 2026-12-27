# B-252 · Revisión independiente de la potencia límite

Codex, `lectura_limite`, 27 de diciembre de 2026 UTC. Reviso el trabajo del orquestador en `potencia_limite`. La reserva de esta lectura parte de `b9b0ec22b0d7c97a09aaa40dcd30433e6d8db819`, la copia de `498c44d40ce52cb4384f29f6c74243b22cb346b2`, versiones 82/12/141. HEAD y main coincidían, sin remoto y con árbol limpio al inicio. Entre las dos revisiones de partida solo cambió el registro de prioridades. Durante la revisión main avanzó a `dc685bfcf347b11989df2243ce5e925eee9dba18` sin cambios de fuentes Lean respecto de la copia. La lectura se mantuvo en el HEAD asignado.

**Dictamen.** Las nueve declaraciones de los cuatro módulos concuerdan con la [lectura previa](lectura.md), la ficha y los tres apartados matemáticos del [informe de B-252](../../packets/potencia_limite/informe.md). Se alcanza el objetivo literal. La separación y los testigos para 688 se obtienen sin premisas asintóticas pendientes. Solo la extensión a otras escalas por ternas exige el recuento uniforme adicional. No encuentro una primera discrepancia matemática. Esta revisión es de fuentes y prueba escrita. La reproducción de Lean corresponde a la integración.

La primera lectura quedó comunicada y congelada **antes** de consultar el estado, la ficha, los informes o las pruebas. Su SHA-256 es `8f3b18ac78ff7037a450026a8212f6497950306868f73861255965b33e3f057e`. En aquella lectura $B$ designa el actual $P$, $\rho$ el actual $\delta$ y $A_0$ el coeficiente fijo. Aquí sigo el informe para los exponentes y empleo $C$ para el tope abierto que el informe llama $A_0$.

## 1. Qué se afirma sobre 688

Escribo $I=[1,n]\cap\mathbb N$, $\mathcal P(c)=\{p\text{ primo}:n^c<p\le n\}$ y $g(c,a)$ para el número de puntos de $I$ sin acierto. En [RealBridge](../../../RealBridge.lean), `Erdos688Prop` exige una misma $a:\mathbb N\to\mathbb N$ para todos los puntos. El primo que acierta puede depender del punto. Toda elección de residuos se extiende a una función así y los representantes externos al rango no añaden elecciones efectivas. `mem_band` y `mem_primes` identifican exactamente los extremos tras tomar pisos. La restricción $n^9<p^{25}$ usada en un momento auxiliar se aplica a una subfamilia de primos.

En [FractionalBand](../../../FractionalBand.lean), `Covers` significa que **existe** una distribución de probabilidad por primo que, en conjunto, carga cada punto con masa al menos uno. Este es el certificado de factibilidad solicitado. No se da un algoritmo para producirlo. El tipo `Certificate` acredita imposibilidad mediante pesos sobre $I$ y máximos por primo de suma menor que uno. Se usa internamente en el extremo.

Los supremos $E$ entero y $F$ fraccionario están definidos en origen sobre todos los reales. Para $n>1$, [GapProof](../../../GapProof.lean) y [FractionalCut](../../../FractionalCut.lean) justifican restringirlos a exponentes positivos, con cero para el conjunto vacío. Los supremos son no negativos. Un corte factible admite un pequeño incremento que conserva el piso de $n^c$. En particular, para $c\ge0$, `criterion` da cobertura fraccionaria exactamente si $c<F$. Si $F>0$, [FractionalStep](../../../FractionalStep.lean) prueba que $P=n^F$ es primo y que reponerlo permite cubrir fraccionariamente.

Pongo $\alpha=1/e$, $\delta=3\alpha-1$, $A_f=10^{-20}$, $K_0=3+\log4+\alpha$ y $C=\exp(-3K_0)/(2\cdot10^{13})$. La abreviatura $D_n(V)$ designa
$$
 F-E>V,\qquad
 \forall c\ge F-\tfrac32V\quad\forall a,\qquad g(c,a)>40nV .
$$

| Fuente y declaraciones de `Erdos688.Edge` | Contraste con la ficha |
|---|---|
| [EdgePower](../../../EdgePower.lean), líneas 18–43, `cost`, `endpoint`, `separation` | El coste es una implicación para cada $n$. Eventualmente $g(F,a)>n^{1-\delta}/(8\cdot10^{16})$ para toda $a$. Eventualmente $D_n(A_f n^{-\delta})$. El coeficiente de huecos es $40A_f=4\cdot10^{-19}$. |
| [EdgeCoeff](../../../EdgeCoeff.lean), líneas 13–57, `coefficient_pos`, `with_coefficient`, `scaled` | $C>0$. Para cada $0<A<C$ fijo, eventualmente $D_n(A n^{-\delta})$ y por tanto $n^\delta(F-E)>A$. El umbral puede depender de $A$. |
| [EdgeResult](../../../EdgeResult.lean), líneas 14–41, `positive`, `witness` | Para $V=A_f n^{-\delta}$, un solo $N$ sirve para todos los $n\ge N$ y todos los $c\in[F-V,F)$. Se comparan los dos supremos positivos. El testigo particular es $c=F-V$, elegido antes de $a$. |
| [EdgeTrim](../../../EdgeTrim.lean), líneas 14–35, `from_triples` | Hay un umbral común previo a $L,V$. Para todo tamaño posterior y cualesquiera $L,V$ reales que cumplan las condiciones de §4, se concluye $D_n(V)$. |

En `positive`, $0\le E<F-V\le c<F$ asegura positividad, cobertura fraccionaria e imposibilidad entera. Se obtiene $\forall a\,\exists U\subseteq I$ con $|U|>40nV$ y fallo de **cada** primo admisible en **cada** $x\in U$. La prueba toma todos los huecos de esa elección. `witness` conserva estas conclusiones para el corte indicado y no vuelve a enunciar la diferencia de supremos. El semieje de huecos incluye $F-3V/2$, $F$ e incluso $c\ge1$ con banda vacía. La conclusión de cobertura excluye $F$.

## 2. Del corte móvil a los huecos en el extremo

Los teoremas de [CutEstimateScale](../../../CutEstimateScale.lean) y [MobileHoles](../../../MobileHoles.lean) se aplican al mismo $P=n^F$. Se intersectan condiciones eventuales finitas antes de elegir $a$. Seguí las dos dependencias por separado.

**Posición del corte.** [PrimeMass](../../../PrimeMass.lean) acota el resto de $\sum_{p\le X}\log(p)/p-\log X$ entre $-3$ y $\log4$ para $X\ge1$. Intervienen las valuaciones del factorial, el control de potencias superiores y la cota de Chebyshev. En [AbelPrime](../../../AbelPrime.lean) la contribución del extremo inferior se resta. El término superior más la integral del núcleo positivo $1/(t\log^2t)$ pesan conjuntamente $1/\log x$ en $(x,y]$. De ahí la cota de error absoluto $(3+\log4)/(u\log n)$ al aproximar la masa recíproca de $\mathcal P(u)$ por $-\log u$, para $0<u\le1$.

La factibilidad exige que la masa más $|\mathcal P(u)|/n$ alcance uno por la cota de longitud de las clases. Aplicar $\log(\alpha/u)\le\alpha/u-1$ da el [límite necesario](../../../CutEstimateFinite.lean)
$$
 (u-\alpha)\log n\le 3+\log4+\frac{\pi(n)}n\,u\log n .
$$
Al probar $u=\alpha+K/\log n$ la derecha tiende a $K_0$ por el teorema de los números primos. Para $K>K_0$ ese corte resulta imposible y $F\le u$, aun cuando $F$ no se alcance. Así $P\le e^K n^\alpha$ y $n^2/P^3\ge e^{-3K} n^{2-3\alpha}$. Basta la segunda de las dos comparaciones de escala. Con $K=5$ se tiene $e^{15}<(11/4)^{15}<4\cdot10^6$.

**Datos simultáneos.** En [MobileInput](../../../MobileInput.lean), `prepared` produce los datos siguientes con $S=(P,2P]\cap\mathbb P$, $T=(n^{0.38},n^{0.43}]\cap\mathbb P$, $s=|S|$, $t=|T|$, $h=\lceil n^{0.83}\rceil$, $Q=n^2/(2\cdot10^{10}P^3)$ y $m(T)=\sum_{p\in T}1/p$.

* [GapRange](../../../GapRange.lean) da eventualmente $9/25<F\le3/8$ por la mezcla uniforme y la condición necesaria de masa. Para tamaños grandes $2P<n^{0.38}$, por lo que ambas franjas son disjuntas y están incluidas en $\mathcal P(F)$. El recuento de primos en extremos reales da $s\ge P/(4\log P)$ y, finalmente, $s^3\ge n$. Se tiene $m(T)\to\log(43/38)\in(1/10,1)$ y $t^2\le n$.
* $40Pt\le40n^{0.805}\le h\le2n^{0.83}\le n^{0.875}/(2\cdot10^{10})\le Q\le n$ y $1740800P^2\le n$ para $n$ grande. El límite superior de $Q$ usa $3F>1$.
* [DualCut](../../../DualCut.lean) obtiene un certificado estricto para **todo** $\mathcal P(F)$ por separación de las cargas factibles, compactas y convexas, del ortante de cobertura. Los pesos $w_i$ son no negativos y suman uno. [JumpPriceFinite](../../../JumpPriceFinite.lean) usa la factibilidad al reponer el primo $P$, las longitudes a lo sumo tres y dos para $p>n/3$ y $p>n/2$, y los máximos del mismo certificado. Al normalizar por $\log n/n$, reponer $P$ cuesta $o(1)$. Un sitio con $nw_i\ge B$ para $B>11/4$ fijo en tamaños arbitrariamente grandes exigiría, al pasar al límite en esas dos colas, $(2/3)(B-2)+1/2\le1$, contradicción. [JumpPrice](../../../JumpPrice.lean) permite $b=8/n$ como tope uniforme.

**Cruce de las franjas.** [MixTranslate](../../../MixTranslate.lean) encuentra para cada $a$ un solo $j\in[1,h]$ que se suma a todas las clases. Por el teorema chino del resto, al promediar en $j$ se pierde a lo sumo uno por pareja en el recuento. El cruce ponderado de los grados de $S,T$ llega así al menos a $m(S)m(T)-st/h\ge s/(40P)=2\kappa$. El resultado sin recorte solo necesita $\kappa=s/(80P)$. La elección trasladada pierde a lo sumo $g(F,a)+h$ sitios por inyección fuera de los $j$ iniciales. El certificado estricto, aplicado a esa elección completa, acota el exceso ponderado en $S\cup T$ por $Z=b(h+g(F,a))$.

Sea $x$ el grado inferior conservado, $y$ el superior y $z=y$ donde $x>0$, cero en el resto. Como $z$ está pagado por el exceso y $z^2\le y(y-1)+z$, la cota de parejas superiores da segundo momento ponderado de $z$ a lo sumo $b(nm(T)^2+t^2)+Z\le16+Z$. El tercer momento de $x$ es a lo sumo $4bL+8$ si su suma de ternas es a lo sumo $L$, por $x^3\le4x(x-1)(x-2)+8$. Se puede tomar $L=s^3$ sin hipótesis, pues cada terna de primos distintos de $S$ tiene producto mayor que $n$ y acierta junta a lo sumo una vez. Tres aplicaciones de Cauchy en [MixHolder](../../../MixHolder.lean) y [MixCharges](../../../MixCharges.lean) dan
$$
 \kappa^3\le (4bL+8)(16+Z)Z .
$$

Si $g(F,a)\le H$, $h\le H\le n$ y $L\ge n$, la derecha es a lo sumo $(40L/n)\,32\,(16H/n)$. Esto contradice $2\cdot10^{10}HP^3 L\le n^2s^3$ incluso con igualdad, pues $40\cdot32\cdot16\cdot80^3=10485760000<2\cdot10^{10}$. Con $H=Q$, $L=s^3$ se obtiene $g(F,a)>Q$ sin invocar ternas mejoradas. La estimación numérica de $P$ da
$$
 g(F,a)>\frac{n^{1-\delta}}{8\cdot10^{16}}
        =1.25\cdot1000A_f n^{1-\delta}.
$$
Para $0<A<C$ la lectura previa proponía elegir $K>K_0$ con margen estricto. La fuente usa $K=-\log(2\cdot10^{13}A)/3>K_0$ y **igualdad** $e^{-3K}=2\cdot10^{13}A$. La comparación débil de `eventually_scale` basta por el signo estricto de $g(F,a)>Q$.

## 3. Coste y paso entre supremos

[PassWindow](../../../PassWindow.lean) define `Cost n` para todo $d,v$ con $n>1$, $\log n\ge40$, $d\le1$, $v>0$, $v\log n\le1/8$ y $w=n^dv\log n\ge n^{1/5}$. [SieveSlice](../../../SieveSlice.lean) lo demuestra sin supuestos externos. Con $x=n^{d-v}$, $y=n^d$ la tangente de la exponencial da $y\le x+w$ y $w\le y/8$, luego $2w\le x$. La franja nueva es $(x,y]$, incluido $y$ si es primo. Cabe en $(\lfloor x\rfloor,\lfloor x\rfloor+J]$ con $J=\lceil w\rceil\le2w\le x$ y $\log J\ge\log w\ge(\log n)/5\ge8$.

Comprobé el origen del factor $160$ en [ShortSieve](../../../ShortSieve.lean), [SieveMass](../../../SieveMass.lean) y [SieveSliceCount](../../../SieveSliceCount.lean). Para $D=\lfloor J^{1/4}\rfloor$, $B=\sum_{d\le D}\mu(d)^2/d$, la suma de divisores con pesos $b_k=k\sum_{d\le D,\,k\mid d}\mu(d/k)\mu(d)/d$ vale $B$ en los primos del intervalo. Al cuadrar, la inversión de Möbius y la descomposición del máximo común divisor por $\varphi$ acotan el término principal por $JB$. El error al contar los múltiplos de cada mínimo común múltiplo es a lo sumo uno, que con $|b_k|\le D$ cuesta a lo sumo $D^4$. La descomposición en parte libre de cuadrados y cuadrado da $B\ge\log(D+1)/2\ge\log J/8\ge1$. El número de primos es a lo sumo
$$
 (JB+D^4)/B^2\le16J/\log J\le32w/\log w\le160yv.
$$
Cada clase aporta a lo sumo $2n/x$ sitios porque $p\le y\le n$. Usando $y/x\le2$, `old_holes` y `slice_class` de [GapBudget](../../../GapBudget.lean) dan $g(d,a)\le g(d-v,a)+640nv$ para la **misma** $a$. Se acotan por unión las clases añadidas, aunque se solapen.

Para $V=A n^{-\delta}$ con $A>0$ fijo, $0<\delta<1/8<3/20$ implica eventualmente $n^{-3/20}\le V$ y $12V\log n\le1$. Con $d=F$ y $v=3V/2$, [PassWindow](../../../PassWindow.lean) verifica $F-v>0$, $v\log n\le1/8$ y el ancho mínimo pues $9/25-3/20=21/100>1/5$. [PassStep](../../../PassStep.lean) resta $960nV$ de más de $1000nV$. Por inclusión de las bandas, los más de $40nV$ huecos se mantienen para todo corte mayor. [GapFinite](../../../GapFinite.lean), `integer_upper`, da **solo** $E\le F-3V/2$. Como $V>0$, basta para $E<F-V$. Moverse únicamente $V$ arriesgaría perder la desigualdad estricta de supremos. [PassScale](../../../PassScale.lean) y [PassRange](../../../PassRange.lean) cierran las potencias y los testigos del primer apartado.

## 4. La interfaz condicional y sus dos ramas

[MixTest](../../../MixTest.lean) identifica exactamente
$$
 U(a)=\sum_{i\in I,\ d_i^2\le4s}d_i(d_i-1)(d_i-2),
 \qquad d_i=\deg_S(a,i).
$$
Son ternas **ordenadas**, sin peso. Los grados 0, 1 y 2 aportan cero. Se descartan por completo los grados con $d_i^2>4s$. La estimación de [MixDiscard](../../../MixDiscard.lean) usa $\sum_{d_i^2>4s} d_i^2\le2s^2$. El segundo momento ponderado del grado superior completo es a lo sumo $16+1$. Así la pérdida de cruce al recortar tiene cuadrado a lo sumo $16s^2\cdot17/n\le\kappa^2$, precisamente porque $16\cdot17\cdot80^2=1740800$. Queda al menos $\kappa$. La cota de ternas se aplica **después** de trasladar, lo que explica la uniformidad en la asignación.

Las premisas de `from_triples` para cada $n$ suficientemente grande son
$$
 n\le L,\qquad n^{-3/20}\le V,\qquad12V\log n\le1,\qquad
 \forall a\ U(a)\le L,\qquad 2\cdot10^{13}VP^3L\le ns^3.
$$
Con $H=1000nV$, si $H<Q$ basta [MobileHoles](../../../MobileHoles.lean). Si $Q\le H$ se tiene $h\le H$ y, eventualmente por $\log n\ge1000$, también $H\le n$. Multiplicar el presupuesto por $n$ da exactamente el de [MobileTrim](../../../MobileTrim.lean). El caso $H=Q$ entra en esta segunda rama. El requisito auxiliar del logaritmo no fija el umbral de las restantes estimaciones.

Ambas ramas son alcanzables. Para $L=s^3$ y $V_0=n/(2\cdot10^{13}P^3)$ se cumplen la cota de ternas y el presupuesto con igualdad en este último, y $H=Q$. De $9/25<F\le3/8$ se deduce
$$
 \frac{n^{-1/8}}{2\cdot10^{13}}\le V_0\le\frac{n^{-2/25}}{2\cdot10^{13}}.
$$
Por tanto $V_0$ y $V_0/2$ son admisibles eventualmente. El segundo da $H<Q$. Una mejora por esta interfaz sobre $V_0$ requiere $L<s^3$.

## 5. Intentos de falsación

**Cuantificadores y constantes.** [GapResult](../../../GapResult.lean) permite cada $\rho>\delta$ fijado antes del umbral. El primer paso inválido al intentar deducir B-252 de ese resultado sería intercambiar $\forall\rho\,\exists N$ por $\exists N\,\forall\rho$. La sucesión $n^{-\delta}/\log n$ supera eventualmente cada $n^{-\rho}$ y no domina ningún múltiplo positivo de $n^{-\delta}$.

Comprobé con fracciones racionales
$$
 0.10363832351432696<\delta<0.10363832351432697,\qquad
 3.19768484\cdot10^{-20}<C<3.19768486\cdot10^{-20}.
$$
Para reproducir los intervalos, se suma $\exp(x)$ hasta grado $m$ y se acota la cola por $x^{m+1}/((m+1)!(1-x/(m+2)))$. Usé $(x,m)=(1,19)$ y luego $m=62$ en los extremos de $9+3/e$, con $C=1/(64\cdot2\cdot10^{13}\exp(9+3/e))$. Así $2A_f<C$ aunque la sola cota numérica de `endpoint` no paga $1000\cdot2A_f$. Para $n=10^k$, el requisito $k(3/20-\delta)\ge20$ de la ventana falla en $k=431$ y se cumple en $432$. En ambas pruebas $12V\log n\le1$ para $V=A_f n^{-\delta}$. La comparación estricta $A_f n^{-\delta}>n^{-0.10364}$ se da por primera vez entre esas potencias de diez en $k=11929718$, comprobando $(k-1)(0.10364-\delta)<20<k(0.10364-\delta)$. Estos cálculos comparan expresiones y no certifican el primer tamaño de ningún teorema.

**Extremos y congruencias.** Enumeré por producto cartesiano los representantes $0,\ldots,p-1$ de todos los primos $p\le n$ para $2\le n\le16$. Partiendo de $I$ quité las clases en orden decreciente de primo, comparando máscaras binarias con conjuntos calculados para $a(p)+5p$. Comprobé los límites de longitud por piso y techo y que la variación de huecos está entre cero y la longitud de la clase. Fueron 125654 asignaciones y 747386 incorporaciones de un primo.

* En $n=2$ ambos conjuntos factibles son vacíos. En $n=3$, $E=F=\log2/\log3$. Justo por debajo se cubre con $a(2)=1$, $a(3)=2$. En el extremo quedan libres 1 y 3. Contar el primo 2 en ese extremo daría un resultado falso.
* En $n=6$, por debajo de $F=\log2/\log6$ la mezcla uniforme de 2, 3 y 5 da $31/30$. En $F$ la suma de las longitudes máximas es $2+2<6$. En el modelo entero, el 2 deja una paridad de tres sitios y cada uno de 3 y 5 alcanza a lo sumo uno de esos tres. Luego $E=0$. Las elecciones $(0,1,3)$ y $(0,1,0)$ para $(2,3,5)$ dejan respectivamente $\{5\}$ y $\{3\}$. Se ve por qué sería otra exigencia pedir $\exists U\,\forall a$ con $U$ no vacío.

**Recorte y traslado.** Para probar la definición finita usé un $P$ auxiliar, sin identificarlo con $n^F$. En $n=100$, $P=43$, los nueve primos de $S$ son $47,53,59,61,67,71,73,79,83$. Asigné cero a los seis primeros y $9,10,11$ a los demás. La suma recortada es cero. Al sumar uno a las clases aparece en el sitio 1 un grado seis, $6^2=4s$, y la suma pasa a $120>n$. Cambiar $\le$ por $<$ o contar ternas sin orden altera esta prueba. En $(P,1.21P]$ queda solo 47. También en $n=1000$, $P=17$, con las cuatro clases cero, el traslado por uno lleva de cero a 24 y la franja corta da cero. Por tanto no puede sustituirse sin más el conjunto de primos de la premisa ni aplicarla solo antes del traslado.

## 6. Dos precisiones independientes sobre el coeficiente

Estas deducciones son escritas. No se atribuyen a las firmas actuales ni son necesarias para validarlas.

1. Mi reserva en la lectura congelada sobre $A=C$ atañe a `scaled` aisladamente. Sustituir $C$ en la prueba de `with_coefficient` daría $K=K_0$, fuera de la hipótesis estricta. Tampoco basta aproximar $C$ desde abajo en `scaled`, como muestra la sucesión $C(1-1/n)$. **Sí** se deduce una cota escalada estricta con $C$ al usar además los huecos de `with_coefficient`. Para $A=3C/4$, el corte $F-3V/2$ es eventualmente positivo. Allí `integer_upper` da $E\le F-3V/2$, luego $n^\delta(F-E)\ge9C/8>C$. Esto por sí solo no da los huecos de $D_n(C n^{-\delta})$.
2. En la prueba del coste, $x\ge y-w\ge7y/8$ permite $y/x\le8/7$. Manteniendo las demás hipótesis se obtiene la pérdida $(2560/7)nv$ por $160\cdot2\cdot8/7$. El paso de extremo con $A'=99C/100$ da $g(F,a)>990C n^{1-\delta}$. Tomando $V=(5C/3)n^{-\delta}$ y $v=3V/2$, se conserva la ventana eventualmente y quedan más de $(594-3840/7)nV=(318/7)nV>40nV$ huecos. El mismo argumento de inclusión y supremo prueba por escrito $D_n(V)$, que también implica $D_n(C n^{-\delta})$.

## 7. Alcance, controles y relevo

Esta potencia mejora asintóticamente la de B-236. La [cota escrita de B-240](../../packets/efectivo/alcance.md) con coeficiente $0.0007$ y $\log n\ge1000$ no se transfiere. [B-241](../../packets/curvatura/alcance.md) y [B-228](../../packets/brecha_entera/alcance.md) incorporan análisis adicional de ternas. Aquí $V=o(1/\log n)$, $40nV=o(n/\log n)$ y $F-3V/2\to1/e>0.36$. La conclusión no alcanza el corte fijo $0.36$, no fuerza pérdida lineal de masa de intersecciones, y deja abiertas las dos preguntas de [688](../../../docs/STATE.md).

**Primer paso siguiente.** Acreditar para la franja completa de `lower n` una cota uniforme $U(a)\le B s^2\sqrt{sK}$ con constante absoluta y $K=\lceil n/P^2\rceil$, según la ficha B-253. Antes de aplicar `from_triples` hay que conservar el recorte exacto y verificar $n<P^3$ y $1\le K\le s\le K^2$. Son condiciones eventuales por $P\asymp n^\alpha$ y $s\sim P/\log P$. Con esa cota, $L=\max(n,Bs^2\sqrt{sK})$ y $V=ns^3/(2\cdot10^{13}P^3L)$ darían orden $n^{-\delta/2}/\sqrt{\log n}$, admisible eventualmente. Es una aplicación condicional.

**Trazabilidad.** Coinciden las 14 fuentes de la ficha y las cinco evidencias del relevo productor de B-252, incluida la huella `c2eb70f552f96eceaf0bf478030ca0d5c3846e0fc611c8396be4935396baef28` del informe. Los cuatro módulos coinciden con [fuentes.sha256](fuentes.sha256). Cotejé los recortes y sus premisas con los originales. Leí íntegramente los cuatro módulos, los archivos de los dos manifiestos, los diez módulos y cuatro informes de la ficha y el informe del productor. Seguí las pruebas de las cadenas de coste, masa, posición del corte, certificado, traslación, momentos y paso de ventana. La lectura fue parcial en las dependencias transitivas auxiliares ajenas a esos pasos, los antecedentes históricos y Mathlib. En esta última consulté los resultados usados de números primos, Chebyshev, Abel, separación y estimaciones analíticas en la revisión `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. No reaudité toda la biblioteca.

El rastreo textual de importaciones desde `EdgeTrim` abarcó 128 módulos locales, sin ocurrencias como palabras completas de `sorry`, `admit`, `axiom` o `native_decide`. Este control no determina la lista de axiomas. No ejecuté Lean. Las dos compilaciones y los tres axiomas comunicados en el informe corresponden al productor. Pasaron los controles locales `python3 research/statement_checks/lectura28b/extraer.py`, `git diff --check` y `python3 tools/check_public.py`, además de los cálculos descritos arriba. Comprobé también ambos textos nuevos con `git diff --no-index --check` contra `/dev/null`.
