# B-356 · Qué se deduce de la ocupación mínima de una franja

**Dictamen favorable** a (1)–(4) y §§1–7 del [informe de producción](../../packets/umbral_general_lean/informe.md) y a la correspondencia de los 43 enunciados públicos con la prueba y el problema 688. Para una sola franja fija $0<a<b\le1$, escribo $F_{a,b}$ para el límite inferior de su mínima ocupación relativa. Si $0<\delta\le F_{a,b}$ y $1/e\le u<v\le a/(1+a)$, se obtiene
$$
 \limsup_n\varepsilon_n\le \exp(-1-\delta\log(v/u))<1/e .
$$
Se admiten ambos extremos a la vez. La prueba reforzada da la mejora estricta incluso para $a=1/(e-1)$ y, más generalmente, para $a>(1-\delta)/(e-1)$. La cota explícita reforzada de (4) se afirma en el dominio más restringido $a\ge1/(e-1)$.

**Sigue faltando la minoración de $F_{a,b}$ para clases arbitrarias.** Ninguno de los tres cortes numéricos es una mejora incondicional. Las partes I y II siguen abiertas y la cota general verificada sigue en $1/e$. En §7 doy una comprobación adicional del alcance de la fórmula en las franjas de B-333.

## 1. Identidad de la revisión y lectura previa

Revisor independiente de Codex `lectura_fraccion356`, lote 262, 28 de diciembre de 2026 UTC. Rama `r20/lectura_fraccion356`, base `a1be87997d110dff04791b6c8919f98d3bea5866`, cabeza `f55b093af18777b9f70c6cc486bdd9a1d9556af7`, versiones de estado, prioridad y catálogo 154/15/324. Sin remoto configurado. Clave de alcance `e9c3cbaa357e5c62874d8ac1ced7b9dd1b7519b457b48f3b630fdc620ea04e74`. Producción de Codex `umbral_general_lean`, lote 258, base `d80bf1e18a164a75304cf96e42873e6fcc7668be`, versiones 154/15/320, integrada en `b2e66af993cccbb5d9b2a65fb0e34d434b4fa18d`.

Leí primero solo [tipos](../../statement_checks/lectura31/tipos.txt) y [premisas](../../statement_checks/lectura31/premisas.txt). Escribí y fijé la [reconstrucción previa](../../statement_checks/lectura31/lectura.md) antes de consultar la ficha, las demostraciones y el informe. Ahí registré los puntos susceptibles de fallo. Mi criterio fue localizar una primera inferencia inválida o reconstruir hasta las tres aplicaciones, comprobando también las regresiones. Conservo íntegra la lectura inicial.

| Documento | SHA-256 |
| --- | --- |
| `tipos.txt` | `667f0ef868100075462d600171fd8e384481be67df0081948db4a641098d2587` |
| `premisas.txt` | `97f7625c6557c1c9001fa5b8ff518b28073039ccc572805a687d818c646c0035` |
| `lectura.md` previa | `e2e311ea3dd18c3c3bc987ca5e0b05366c65db6a7b0940b44852a773fa4550cf` |
| [Fuentes de los tipos](../../statement_checks/lectura31/fuentes.sha256) | `d3ee42450f2287fdc91de25c156ba3e83973a76db28d302255cdc6f9bedc0501` |
| [Fuentes de las premisas](../../statement_checks/lectura31/premisas.sha256) | `6e695da2bbe0c1157e2b670d4064188b3ea20780b16839e11d90a1802006877b` |
| Informe de producción | `b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30` |
| [Verificador de producción](../../packets/umbral_general_lean/verificar.py) | `2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221` |
| [Control de esta revisión](control.py) | `ea08a64ca8f15b015834c16f4b1e9d9fb6ef8f209d80430a231fa1eaae5ef29c` |

Coinciden las 16 fuentes de la [ficha](../../../docs/research/priority-state.json), los 11 archivos del relevo y las 43 huellas de §7 de producción. Desde la base del productor, las únicas diferencias entre fuentes Lean son las nueve incorporaciones siguientes. Comprobé los cuerpos completos, incluidas las nueve definiciones y los diez lemas privados.

| Módulo | Teoremas públicos | SHA-256 |
| --- | ---: | --- |
| [RowFractionBands](../../../RowFractionBands.lean) | 5 | `9109cdd5893aa03419186717f94dd08df71e117c33f649578edea7334e8f5b7b` |
| [RowFractionRows](../../../RowFractionRows.lean) | 4 | `a3b1070d5a593833e0fb9e5e757ace7728e744ee077624fdd358d313ee14caaa` |
| [RowFractionLoss](../../../RowFractionLoss.lean) | 4 | `33767f9a45b339de66648e231fd148b1f5fb091c1dd085994cc2426f912f67d1` |
| [RowFractionCut](../../../RowFractionCut.lean) | 10 | `52e9fc0f6b188f7010703026faddb2fcd6fb19b595f7064b4b1f9c6fc7a8a8e1` |
| [RowFractionProfile](../../../RowFractionProfile.lean) | 3 | `157746684343672c9bc0a26ef6d574f526e2e3e76450ad77fd2e1ffd425cca40` |
| [RowFractionTail](../../../RowFractionTail.lean) | 1 | `38fbc01cea65dfe159f04ec35445e68098e28269af8b4236500555fcd89b786e` |
| [RowFraction](../../../RowFraction.lean) | 6 | `d5768c053f28afaf5c854318f354918aaf8992559b310890ff25129370d9304d` |
| [RowFractionPowers](../../../RowFractionPowers.lean) | 4 | `58fde8c4d0f5d080cd45408847150b509e5cd8f05716b735a17d83b460d3c552` |
| [RowFractionNumbers](../../../RowFractionNumbers.lean) | 6 | `87198a7eb589309eadf797ee847c934885f114f8aaf65e6c8ed48b5d922ca681` |

Contrasté también `main` local `1f894423ab06392107922e9d2b097265dc45925e`, versiones 155/15/327. Permanecen idénticas la ficha, reserva, evidencia, fuentes de B-356 y fuentes Lean. El cambio de estado registra B-353. Repetí el cotejo en `6ad430db4f0f2f9aa1d852c66ef874a3665cebfb`, versiones 156/15/327. La incorporación de B-354 mantiene intactos esos datos. El archivo `research/lean/9-fraccion.log` de esa referencia, SHA-256 `d80009b225a43d1930902179617e1eb6d16ff6875227dece6d0ce2e706f40584`, contiene las nueve huellas y nueve líneas de reproducción. Cotejé los 43 nombres, uno por uno, con las 43 salidas `[propext, Classical.choice, Quot.sound]`. El entorno fijado es Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. **No ejecuté Lean ni Lake.** La validación completa con el núcleo corresponde a integración.

El [control](control.py) compara directamente cada fragmento con el cuerpo de definición o el tipo hasta el inicio de la prueba, incluido el ámbito. Son 35 definiciones y 48 teoremas en `tipos`, entre ellos cinco teoremas previos de `Seventh`, y 23 teoremas en `premisas`. Los dos manifiestos abarcan 35 módulos distintos. En [OutsideResidue](../../../OutsideResidue.lean) el parámetro implícito $p$ de `residue_surj` viene de una declaración `variable` de naturales exterior al recorte. No arrastra una hipótesis de primalidad. Verifiqué además `tendsto_band_length` y `Color.log_capacity_precise` en sus fuentes. No hallé divergencia de sentido al reponer el contexto.

Tras la primera lectura consulté las instrucciones, el [estado](../../../docs/STATE.md), el [obstáculo](../../../docs/research/bottleneck-brief.md), ficha, relevos, evidencia, diario e intentos relativos a la cuestión. Reconstruí las pruebas locales pertinentes y los pasos citados de [B-324 §1](../../packets/descuento_general/informe.md), [B-333 §§1 y 8](../../packets/rectas_digitos/informe.md), [B-336 §§1, 2.1 y 5.1](../../packets/umbral_filas/informe.md) y [B-341](../../packets/septima_lean/informe.md), incluidos los siete módulos `Seventh` de esa prueba. [B-352](../../packets/sumas_en_fila/alcance.md) delimita otra vía y no aporta una premisa de densidad. La lectura del historial, los trabajos colaterales y el resto de las dependencias transitivas fue parcial. No reaudité las demostraciones internas de Mathlib.

## 2. Interpretación de los tipos y del problema

Uso $P(N,u,v)$ para los primos de $(N^u,N^v]$ y $[N]$ para los naturales de 1 a $N$. El suelo en [Bands](../../../Bands.lean) conserva exactamente ambas desigualdades. Para cada $M$ las funciones $z:\mathbb N\to\mathbb N$ representan todas las listas de una clase por primo. Se reducen módulo el primo y se pueden prolongar arbitrariamente fuera de la franja. Defino
$$
 U(M,z)=\{i\in[M]:\exists q\in P(M,a,b),\ i\equiv z(q)\pmod q\},
 \qquad f_{a,b}(M)=\min_z |U(M,z)|/M.
$$
La imagen en los naturales antes de dividir es no vacía, aun si no hay primos. Su ínfimo se alcanza y está entre $0$ y $M$. En $M=0$ la fracción de Lean vale cero. En los demás tamaños se divide por un real positivo. Las dos cotas permiten usar el límite inferior real sin problemas de acotación.

La afirmación $\delta\le F_{a,b}=\liminf_M f_{a,b}(M)$ equivale exactamente a
$$
 \forall d<\delta\ \exists M_0(d)\ \forall M\ge M_0(d)\ \forall z,\quad
 dM\le |U(M,z)|.
$$
En una dirección se compara el mínimo eventual con $d$. En la otra, un $d$ intermedio descartaría $F_{a,b}<\delta$. `Uniform a b δ` exige la desigualdad eventual en el propio extremo y es suficiente. Preciso mi nota previa sobre «un único $z$». Cada elección individual queda cubierta por el cuantificador universal, pero verificar una sola o una media no basta para justificarlo. Para $M=8$ y primos 5 y 7 las ocupaciones extremas son 1 y 4. Una violación con margen fijo en una sucesión de longitudes refutaría la premisa. Una franja vacía para todo $M$ grande tiene $F=0$.

En [RealBridge](../../../RealBridge.lean) se toma el supremo sobre exponentes reales. Para $n>1$, cualquier cobertura admite exponente cero y entonces uno positivo pequeño con $n^c<2$. Se obtiene por tanto el mismo valor que en el estado para exponentes positivos. Si no hay cobertura, `Real.sSup_empty` vale cero. Además, por monotonía, excluir $c\ge0$ da $\varepsilon_n\le c$. Esto permite que el supremo no se alcance. Para $n=2$ falta cobertura incluso con el 2. Para $n=3$ bastan la clase impar del 2 y el resto 2 del 3 hasta $\log 2/\log 3$ por la izquierda. En el extremo se pierde el 2 y la cobertura.

## 3. Pérdida a corte real y transferencia

Sea $P=P(n,c,1)$, $D(x)$ el grado y $h$ el número de sitios de grado cero. Al cambiar las sumas de `sum_charged`, en cada sitio no vacío quedan exactamente los aciertos salvo el de mayor primo. En un sitio vacío la resta natural se trunca. Con $C_p$ la cuenta `charged`,
$$
 \sum_{p\in P} C_p=W=\sum_x(D(x)-1)_+,\qquad
 n+W=h+\sum_xD(x)\le h+\sum_{p\in P}\lceil n/p\rceil.
$$
En un triple se cobran **dos unidades**, una en cada fila menor. Contar una por pareja daría tres. Esta identidad explica [BandLoss](../../../BandLoss.lean) incluso sin cobertura. [MenuLoss](../../../MenuLoss.lean) convierte una cobertura en ausencia de huecos.

Revisé el test de divisores, la ausencia de repeticiones, el paso de listas a conjuntos y la identificación de los grados en `PrimeBridge`, `PairCount`, `Rows`, `EnergyPeak` y `BandLimit`. Las condiciones $n^9<p^{25}$ y $p^2\le n$ recuperan los extremos $9/25$ y $1/2$. En [LocalReduction](../../../LocalReduction.lean), para $p$ primo de `smallPrimes n` se tiene $p^2\le n$, luego $p\le\lfloor n/p\rfloor$. Además $\lfloor n/p\rfloor^9p^9\le n^9<p^{25}$ por el corte inferior. Si $J^2\le n$, entonces $Jp\le n$, de donde $J\le\lfloor n/p\rfloor$. [LocalRow](../../../LocalRow.lean) y `sum_active` usaban ese dominio y solo parte de los socios. La monotonía de [FirstRound](../../../FirstRound.lean) no transporta una minoración de la familia grande a la pequeña. Con $n=21$ y restos cero la pérdida a $11/30$ es cero. A $9/25$ entra el 3 y se cobran 15 y 21. Aquí siempre se usa $P$ al corte efectivo.

Para la nueva transferencia basta $p>0$. Sea $r$ el único representante en $[1,p]$ de $z(p)$, $M=\lfloor n/p\rfloor+1$ y $x_i=r+p(i-1)$. Para cada socio primo $q>p$ en $P$, el paso $p$ es invertible módulo $q$. Así $j\mapsto r+pj$ permuta los restos. Elegir el representante $j$ que da $z(q)$ y poner $y(q)=j+1$ induce una clase de índices, también si $p$ es compuesto. Para $1\le i<M$ se tiene $x_i\le pi\le n$ y la imagen es inyectiva. Borrar $M$ **de la unión** cuesta a lo sumo uno. En $n=12,p=3$ y con un único socio $q=M=5$, $r=z(5)=1$ da el encuentro real 1. Con $r=3,z(5)=0$ el índice 5 da 15 y no hay encuentro real. Así se comprueban la inclusión de $q=M$ y el coste del extremo.

Si $n\ge1$, $p\in P(n,u,v)$, $a>0$, $b\le1$, $c\le u$ y $v\le a/(1+a)$, se verifica
$$
 n^{1-v}\le n/p<M\le n,\qquad p\le n^v\le n^{(1-v)a}\le M^a .
$$
Aquí $M\le n$ usa $p\ge2$. Por tanto $P(M,a,b)$ solo contiene socios permitidos. Vale también con $p=n^v$ y $b=1$. Si toda unión en esas longitudes cubre $dM$ con $d\ge0$, la fila da $C_p+1\ge d\,n/p$. Así `finite_charged` descuenta $|P(n,u,v)|/n$ después de normalizar. No necesita $c>1/3$ ni la comparación finita de parejas de [B-336 §4.1](../../packets/umbral_filas/alcance.md).

## 4. Límites y exclusión

Verifiqué por separado los límites usados para los techos y el precio de completar. En [PrimeMassFactorial](../../../PrimeMassFactorial.lean) y [PrimeMass](../../../PrimeMass.lean), sea $A(X)=\sum_{q\le X}\log q/q$ sobre primos y $m=\lfloor X\rfloor\ge1$. Legendre encierra la multiplicidad en $m!$ entre $m/q-1$ y $m/(q-1)$. La primera cota, $\theta(m)\le m\log4$ de Chebyshev y $\log(m!)\le m\log m$ dan $A(X)\le\log X+\log4$. Para la otra dirección, $j\log(1+1/j)\le1$ da por inducción $\log(m!)\ge m(\log(m+1)-1)$. En la cota superior de las multiplicidades, el exceso sobre $m/q$ cuesta al dividir por $m$ a lo sumo dos, pues para todo $j\ge2$
$$
 \frac{\log j}{j(j-1)}\le \frac{\log(j-1)+2}{j-1}-\frac{\log j+2}{j}
$$
por $j\log(j/(j-1))\le2$. Sumando y usando $X<m+1$ queda $|E(X)|\le3$ con $E=A-\log$.

En [AbelPrime](../../../AbelPrime.lean), para $1<x\le y$ la suma de $1/q$ en $(x,y]$ menos $\log\log y-\log\log x$ es
$$
 E(y)/\log y-E(x)/\log x+\int_x^y E(t)\,\frac{dt}{t\log^2t}.
$$
Su valor absoluto es $\le6/\log x$. Tomar $x=n^u,y=n^v$, $0<u<v$, da límite $\log(v/u)$. Para $v\le1$ el coste de redondear y el de borrar un índice por fila son cada uno $\le\pi(n)/n=o(1)$ en proporción. Basta separar hasta $\sqrt n$ y usar $\theta(n)$ en el resto. [BandLimit](../../../BandLimit.lean) usa la vía de `Bands`, `Capacity` y `MassLower` con la estimación asintótica de $\pi(t)$ de Mathlib. Abel con $1/t$ deja extremos $o(1)$ e integral de $\pi(t)/t^2$, encerrada con factores arbitrariamente próximos a uno en toda la cola. Las listas `toList` no repiten primos.

Para $0<a$, $b\le1$, $0<u<v\le a/(1+a)$, $0<\delta\le F_{a,b}$ y $w<\delta\log(v/u)$ se fija primero $\max(0,w/\log(v/u))<d<\delta$. Como $n^{1-v}\to\infty$, el mismo umbral sirve en todas las filas. El límite de `lower` y §3 dan $W>nw$ eventualmente **a la vez** para todo $c\le u$ y toda $z$. Con $0<c\le u$ ahora fijo, la capacidad dividida por $n$ tiende a $-\log c$. Si $r<1+\delta\log(v/u)+\log c$ se puede tomar $r-\log c-1<w<\delta\log(v/u)$. Eventualmente la capacidad es menor que $(1+w-r)n$, luego $h>nr$.

Con $r=0$ se excluye cada corte fijo $C<c\le u$, donde $C=\exp(-1-\delta\log(v/u))$. Bajo $u\ge1/e$ se tiene $0<C<u$. Si el límite superior excediera $C$, se intercalaría un solo $c$ entre $C$ y el mínimo de $u$ y ese límite superior. La cota eventual $\varepsilon_n\le c$ de §2 y la cota inferior cero darían la contradicción. El umbral para la capacidad puede depender de $c$. Quedan justificados (1) y `below_baseline`, ya que $a>1/(e-1)$ equivale para $a>0$ a $a/(1+a)>1/e$.

## 5. Completar la franja y añadir filas

**El precio se paga sobre los huecos.** Para $a>0$, $b\le1$, sea $k=\lfloor M^a\rfloor$. La unión para $k<q\le M$ contiene la de $(M^a,M^b]$ para $M\ge1$. Fijo la elección para $p<q\le M$ y llamo $X$ a sus huecos. Para los primos $Q$ de $(k,p]$, entre los $\prod_{q\in Q}q$ vectores hay exactamente $\prod_{q\in Q}(q-1)$ que omiten un $i$ dado. Alguno conserva al menos $|X|\prod_{q\in Q}(1-1/q)$ huecos. [SeventhCompletion](../../../SeventhCompletion.lean) obtiene la conservación escogiendo sucesivamente una clase que quite a lo sumo la media entre los huecos restantes. Las elecciones auxiliares se usan en la hipótesis universal de longitud $M$. Cada superviviente es hueco para la familia de $(k,M]$, pues todo primo de esta familia cae a un lado u otro de $p$. La inclusión basta incluso si $p<k$ o $p>M$.

Si $d'<F_{a,b}$, eventualmente $|X|\le (1-d')M\exp T$ con $T=\sum_{q\in Q}1/(q-1)$, pues $q/(q-1)\le\exp(1/(q-1))$. El propio $p$ entra en $T$ si es un primo mayor que $k$. Solo $q>p$ dará encuentros reales. En $M=6,k=2,p=3$ el mínimo con 3 y 5 es dos y con 5 solo es uno, así que omitir el 3 del precio puede invalidar la cota.

**Uniformidad de (2).** Fijo $d<d'<\min(1,F_{a,b})$ y $C=\sqrt{(1-d)/(1-d')}>1$. Para $1<k\le p$, [SeventhProduct](../../../SeventhProduct.lean) suma al error de Abel a lo sumo $\sum_{j=k+1}^p(1/(j-1)-1/j)\le1/k$. Así $T\le\log\log p-\log\log k+7/\log k$. Eventualmente $k>1$, $7/\log k\le\log C$ y $a\log M\le C\log k$, esta última por $M^a\le2k$ y $\log 2\le(C-1)\log k$. Por tanto, en todo $0<S\le\log M$ con $aS\le\log p$,
$$
 e^T\le C\frac{\log p}{\log k}\le C^2\frac{\log p}{aS}\quad(k\le p).
$$
Si $p<k$ se usa directamente $e^T=1\le C^2\log p/(aS)$. El umbral solo depende de los parámetros fijos. Sustituir en la cota de $|X|$ da (2) porque $(1-d')C^2=1-d$. Se permite $d\le0$. Si $0<a\le1$ y $F_{a,b}>1-a$, elegir $1-a<d<\min(1,F_{a,b})$, $p=M$ y $S=\log M$ obligaría a una ocupación positiva con la familia vacía. Así `density_le` garantiza $\delta\le1-a<1$ en la aplicación.

**Suma adicional.** Sea $v_0=a/(1+a)$ y $v_0\le v<s<1$. Para $n^v<p\le n^s$ se dispone de $M>n/p\ge n^{1-s}$ y $S=\log(n/p)>0$. Se cumplen $S\le\log M$ y $aS\le\log p$. Para todo $c\le v$, los primos de $(p,M]$ están en la familia al corte $c$. Con $R_p=1-(1-d)\log p/(aS)$, si $R_p\ge0$ se obtiene $C_p+1\ge R_p M\ge R_p n/p$. Si $R_p<0$ basta $C_p+1\ge0\ge R_p n/p$. La sustitución directa en la primera cadena invertiría una desigualdad en este segundo caso.

Repasé la cota de [SeventhTail](../../../SeventhTail.lean) con $L=\log n$, $B=(1-s)L-7>0$. Al procesar en orden decreciente los primos de la franja, antes de $p$ sea $A=B+\sum_{p<q\le n^s}\log q/q$ y $d_p=\log p/p$. El error en los dos extremos de §4 cuesta a lo sumo seis y $0\le d_p\le1$, luego $A+d_p\le L-\log p$. Con ello
$$
 \frac{d_p}{L-\log p}\le \frac{d_p}{A+d_p}\le\log(A+d_p)-\log A .
$$
El denominador intermedio incluye $d_p$. Al final $B+\sum d_p\le(1-v)L$, así que el total es $\le\log((1-v)/(1-s))+\log(1+7/B)$. El error se paga una vez.

Defino $G(v,s)=\log(s/v)-((1-\delta)/a)\log((1-v)/(1-s))$. Para $w<G(v,s)$ elijo $\eta>0$ con
$$
 w<\log(s/v)-\eta-\frac{1-(\delta-\eta)}a
             \left(\log\frac{1-v}{1-s}+\eta\right).
$$
Existe por continuidad. Tomo $d=\delta-\eta<\min(1,F_{a,b})$ cuando $\delta\le1$ y $\delta\le F_{a,b}$. El coeficiente del núcleo que se resta es no negativo. La masa recíproca menos el coste de los últimos índices supera eventualmente $\log(s/v)-\eta$. Así `tail_charged` da más de $nw$ en esas filas uniformemente en $c\le v,z$, aunque el margen no sea positivo.

**Signo y corte.** Para $0<a<b\le1$ y $0<\delta\le F_{a,b}$, pongo $s=a/(1+a-\delta)$, con $v_0<s\le1/2$. Entonces $(1-\delta)/a=(1-s)/s$. El argumento de `tail_positive` compara los logaritmos con las tangentes en uno, estrictamente para $v/s<1$. Una comprobación independiente para $0<v<s$ da
$$
 G(v,s)=\int_v^s\frac{s-t}{s\,t(1-t)}\,dt\ \ge\ \frac{2(s-v)^2}{s}>0 .
$$
Para $0<c<v_0$ se suman márgenes estrictos de los tramos $(c,v_0]$ y $(v_0,s]$ en el mismo $P$. Para cualquier $w$ por debajo de la suma de las dos cotas se intercala el primer margen entre $w-G(v_0,s)$ y $\delta\log(v_0/c)$, y se toma el resto en el segundo tramo. Las filas son disjuntas aunque compartan sitios. La identidad de §3 controla el total. La frontera $p=n^{v_0}$ se cobra solo en el primer tramo. Queda (3), con más de $nr$ huecos para cada $r<R(c)$ y
$$
 R(c)=1+\log c+\delta\log(v_0/c)+G(v_0,s)
      =(1-\delta)\log(c/K),\qquad
 \log K=-1-\frac{\delta\log(ev_0)+G(v_0,s)}{1-\delta}.
$$
Para $a\ge1/(e-1)$ se tiene $\log(ev_0)\ge0$. Resulta $K<\exp(-1-\delta\log(ev_0))\le1/e\le v_0$. Con cada $K<c<v_0$ se puede tomar $r=0$ y aplicar §4. Esto da (4), con desigualdad estricta frente a la cota anterior también en $v_0=1/e$. La banda rectangular por sí sola degeneraría en ese extremo.

En `shifted`, si $v_0<1/e$ y $a>(1-\delta)/(e-1)$ se tiene $s>1/e$. Se toma únicamente $(1/e,s]$, cuyo aporte positivo permite excluir $\exp(-1-G(1/e,s))<c<1/e$. La conclusión que se conserva aquí es la mejora estricta. En la igualdad $a=(1-\delta)/(e-1)$ este último tramo sería vacío.

## 6. Potencias, equivalencia de hipótesis y regresiones

La ida en `powers_iff` usa $B^j\to\infty$ con $B>1$ entero fijo. Para el regreso se requieren **todas** las potencias suficientemente grandes para cada $d<\delta$. Los $d\le0$ son inmediatos. Fijo $0<d<d'<d''<\delta$, $a<t<b$ con $\log(t/a)<d''-d'$ y un entero $L>d/(d'-d)$. En $m=B^j$ grande el coste de quitar $(m^a,m^t]$ es menor que $(d''-d')m$ por los techos de §4. `trim` usa inclusión de la unión y la capacidad del trozo quitado, sin exigir disjunción de los sitios. Queda $d'm$ para toda elección en $(m^t,m^b]$.

En cada $M$ grande se toma el máximo $j$ con $Lm\le M$. Así $j\to\infty$ y $M<BLm$. Eventualmente $(BL)^a\le m^{t-a}$ y entonces $M^a\le m^t$, $m^b\le M^b$. En el bloque $x+[m]$ se induce $y(q)=z(q)+q-(x\bmod q)$, sin truncación. Se conserva la elección global al trasladar de vuelta. Los $w=\lfloor M/m\rfloor\ge L$ bloques son disjuntos y $wd'm\ge d(w+1)m\ge dM$. Se puede perder el resto final. Otra elección válida en una prueba escrita es el último $m\le M/\log M$ como en B-336. Entonces $m=o(M)$, $\log m\sim\log M$, y basta el mismo recorte con $t>a$ fijo.

En base ocho, $(8^j)^{2/3}=4^j$ sobre los reales, incluso para $j=0$. El extremo inferior es estricto, luego `Seventh.Cubes` equivale a $1/7\le F_{2/3,1}$ con su margen para cada $d<1/7$. La hipótesis de [FixedUnion](../../../FixedUnion.lean) exige $M\le8|U|$ en toda longitud grande para $(3/4,99/100)$, que da `Uniform` al octavo por conversión de naturales a reales. No se usa un recíproco en ese extremo.

Para las pruebas numéricas cotejé los doce redondeos. Las dos minoraciones de logaritmos por fila usan cuatro términos de la serie en $(x-1)/(x+1)$ con resto no negativo. Las mayoraciones se prueban superando el argumento con los seis primeros términos de una exponencial, y con 13, 14 y 14 para $1/c$ respectivamente, incluido el lema de [ColorTight](../../../ColorTight.lean). Verifiqué el signo de cada coeficiente y $1-\delta>0$ al despejar. Las tres `cut_…` son aritméticas. Las tres afirmaciones sobre $\varepsilon_n$ llevan las premisas indicadas.

Para evitar depender de la misma serie rehice el encierro con
$$
 R(c)=1+\log s+(1-\delta)\log(c/v_0)
       +\frac{1-\delta}{a}\log\frac{1-s}{1-v_0}.
$$
Todos los coeficientes son positivos y los argumentos $x$ están en $(0,1]$. Con $u=1-x$ y $S_{96}=\sum_{j=1}^{96}u^j/j$, se tiene $-S_{96}-u^{97}/(97x)\le\log x\le-S_{96}$ al mayorar la cola por una geométrica. La tabla da la minoración publicada para cada margen, la parte entera de $10^{12}R(c)$ y el entero $k$ con $k<10^{15}K<k+1$. Verifiqué $R(k/10^{15})<0<R((k+1)/10^{15})$ y ambos extremos del intervalo para la parte entera.

| Hipótesis pendiente | $s$ | $c$ con $\limsup\varepsilon_n<c$ | Minoración estricta de $R(c)$ | Parte entera | $k$ |
| --- | --- | --- | --- | ---: | ---: |
| $F_{3/4,99/100}\ge0{,}10504$ | $3125/6854$ | $0{,}36$ | $6301071/12500000000000$ | 505503 | 359999796660106 |
| `Local.OneEighth` | $6/13$ | $0{,}35798$ | $191/8000000000$ | 25666 | 357979989499153 |
| `Seventh.Cubes` | $7/16$ | $0{,}359986$ | $6847/7000000000$ | 980807 | 359985588077067 |

El margen se vuelve negativo al ensayar por separado $0{,}10503$ como primera densidad o $0{,}3579799$ y $0{,}359985$ como segundo y tercer cortes. Solo falla el certificado de (3). También comprobé $R(0{,}36)>0{,}00492357$ con el octavo y $R(0{,}35999)>0{,}00001050493$ con los cubos. Así se recuperan, bajo sus mismas hipótesis, los márgenes anteriores de `FixedUnion` y [SeventhResult](../../../SeventhResult.lean). Estos dos cálculos adicionales son racionales y la deducción por (3) es escrita.

## 7. Contraste adicional del alcance de la fórmula

Este apartado es una comprobación independiente escrita, fuera de las declaraciones Lean. Para $0<a<t\le b\le1$ se puede completar **manteniendo el extremo $b$**. Tomo una elección mínima en $(M^t,M^b]$. Completo $(M^a,M^t]$ como en §5. Así
$$
 (1-f_{t,b}(M))\prod_{M^a<q\le M^t}(1-1/q)\le 1-f_{a,b}(M)
$$
con producto sobre primos. Su límite es $a/t$ por §4, pues $\left|\sum_{M^a<q\le M^t}(\log(1-1/q)+1/q)\right|$ es $\le\sum_{j>M^a}1/(j(j-1))=o(1)$. Al tomar límites superiores resulta
$$
 1-F_{t,b}\le(t/a)(1-F_{a,b}),\qquad F_{a,b}\le1-a/b
$$
donde se usa $t=b$ para la segunda. Esto verifica otra vez `shifted`. Si $a\le1/(e-1)$ y se satisface la hipótesis desplazada, existe $1/(e-1)<t<a/(1-\delta)\le b$. Así $F_{t,b}>0$ y ya se puede aplicar (1) a la franja recortada.

**La fórmula de dos tramos tampoco certifica $0{,}36$ en una sola franja de $1/(e-1)\le a<b\le2/3$.** En efecto $e<68/25$ por la serie hasta grado cinco y resto $\le7/(6\cdot6!)$. Así $a>25/43$, $\delta\le1-a/b<11/86$, $s\le b/(1+b)\le2/5$. En la integral de §5 el coeficiente de $dt/t$ decrece desde $\delta$ en $v_0$ hasta cero en $s$. Para $c=9/25<v_0$,
$$
 R(c)\le\log(ec)+\delta\log(s/c)
       < -13/625+11/774<0
$$
por $\log x\le x-1$. Esto extiende a (3) la cautela de B-333 §8.3 sobre el cálculo rectangular. No impide la mejora estricta respecto de $1/e$ ni excluye otras estimaciones.

**Primer paso pendiente.** Tomaría $M=2^j$, $a=7/12$, $b=59/100$. Se cumple $e>163/60>19/7$ y $1/(e-1)<a<b<3/5$. Si no hubiese ninguna proporción positiva uniforme en esas potencias, una subsucesión de minimizadores tendría $|U|=o(M)$. Su masa de incidencias dividida por $M$ tiende a $\log(177/175)>0$ por §4. Con $N=O(M^b/\log M)$ filas se tiene $N^{3/2}=o(M)$. Por (26) de B-333, excluir con $0<\eta<1$, $L\ge2$ fijos toda colección de grupos disjuntos en filas que alcance masa $S-\kappa M$, $\kappa>0$ fijo y $S$ masa total, daría $|U|\ge(\eta\kappa/L-o(1))M$.

Para ensayar esa exclusión estudiaría los certificados simultáneos de dimensión dos de la **segunda selección de B-337**. Es el caso pendiente según el alcance de B-353 en la referencia v155, SHA-256 `57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c`. La disjunción de soportes de (38) es para cada par fijo y los compañeros de (39) pueden cambiar. No se ha descartado la coexistencia de esos certificados para pasos primos y clases arbitrarias. B-353 sirve para orientar el ensayo, sin intervenir en este dictamen sobre B-356.

## 8. Reproducción, controles de fallo y límites

Python 3.12.14, biblioteca estándar, sin `assert` en mi control. Lo ejecuté junto con los seis verificadores y cinco controles previos con `subprocess.run`, siete segundos de pared, `RLIMIT_CPU` de siete segundos y `RLIMIT_AS` de 2 000 000 000 bytes por proceso. Las 48 ejecuciones cumplieron los límites, con salida de errores vacía. En cada pareja hubo igualdad byte a byte entre la ejecución ordinaria y `-O`, código 0 con `CONTROL_OK` y código 10 con `VIOLATION:` al introducir fallos. Mi control tardó menos de 1,3 segundos en cada uno de los cuatro modos de la medición. La lista ordenada de los once controles anteriores según el bucle, con líneas de `sha256sum`, tiene SHA-256 `ca19333d24a74bb3a8afd1f5490d123b7940fd8213d82d8eb9d26a341021ae52`.

~~~bash
export PYTHONDONTWRITEBYTECODE=1
python3 research/statement_checks/lectura31/extraer.py
sha256sum -c research/statement_checks/lectura31/lectura.sha256
for f in research/packets/{umbral_general_lean,umbral_filas,rectas_digitos,sumas_en_fila,descuento_general,septima_lean}/verificar.py \
         research/reviews/{lectura_septima,lectura_rectas333,lectura_fila352,lectura_descuento324,lectura_cubo341,lectura_fraccion356}/control.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test || test "$?" -eq 10
  python3 -O "$f" --self-test || test "$?" -eq 10
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/umbral_general_lean --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

El verificador del autor reprodujo el recibo y rechazó las siete alteraciones por los motivos previstos. Para $n=13,c=3/8$ hay $3\cdot5\cdot7\cdot11\cdot13=15015$ elecciones. En la fila del 3, $M=5$ y el socio local es 5. El último índice sale en dos de los tres restos del 3 y su imagen fija un resto del 5. Hay $2\cdot7\cdot11\cdot13=2002$ casos. Las otras cuentas contrastan los dos tramos, la incorporación de las clases que faltan y los bloques.

~~~text
CONTROL_OK 15015 2002 63 183 297 135 505503 25666 980807
VIOLATION: propio, parejas, corte, último, producto, traslado, cola
~~~

Huellas de esas dos salidas, con salto de línea final, `b69e9504936fc31d1038bbab347f952717038ad994ecfa278a008b35941fbdf9` y `e88f470a29696a586775313437099897fa3ee89b9ee007f91af35e06b3cb8b68`. Las del [contraste propio](control.py) son `537cfc900907313bd663ceb0b108e2ef6032ee155c34b557cfe3b333cf721dad` y `674cf6e31b4c92d67be23902e1bac41e8b3795ed720e765f307cdccfb482291b`.

~~~text
CONTROL_OK 106 30030 28 28200 4436 2095 18346 13322 4 1395 27 927 4640 505503 25666 980807
VIOLATION: firma improved, izquierdo, derecho, corte, propia, parejas, socio, último, precio, longitud, signo, traslado, cola
~~~

El primer número cuenta las 106 declaraciones contrastadas sin invocar el extractor. Se comprueba además la lista de `#print axioms`, el alta de los módulos en `lakefile.toml` y de las declaraciones en `auditar.py` y `research/lean/compuerta.sh`. El cierre de importaciones locales desde `RowFractionNumbers` tiene 157 módulos, SHA-256 `707a5f1c08f34e99425587d33a1568748001685514bdb79a4d44a073a8a320c4`. Añadiendo `SeventhResult` tiene 169, SHA-256 `967c3dd849e4e90f43353c46bfbdb78c307e46a65966edc2cb774a3587b13449`. En ambos casos se resume la lista de líneas de `sha256sum`, ordenada por ruta relativa. Son verificaciones del texto y su identidad.

Las demás cifras se interpretan en este orden.

* En $n=13,c=1/4$ comprobé las 30 030 elecciones de los seis primos, con 28 pares distintos $(W,h)$. Contrasté los grados con las intersecciones de cada fila y la unión de las mayores, además de la capacidad, incluso en casos con huecos.
* Para $0\le n\le24$, $1\le p\le6$ y los dos primos siguientes a $p$ busqué los índices directamente en un periodo, para todos los restos. De 28 200 filas, 4436 pierden el último sitio. También se ensayan socios mayores que $M$.
* Para $0\le M\le14$, $0\le k,p\le M+3$ verifiqué 2095 comparaciones del producto. Calculé la distribución de las uniones acumulando multiplicidades por conjuntos de sitios, el primer momento exacto de los huecos y los mínimos.
* Para $2\le n\le1024$ y $a=1/2,7/12,2/3,3/4$ comparé las potencias por enteros en los primos $p\le\sqrt n$. Hubo 18 346 casos del primer tramo, 13 322 por encima y cuatro igualdades en el extremo.
* En 1395 comparaciones combiné mínimos, franja con extremo $b$ conservado, producto exacto de completar, paso a $n/p$ y coste final. En 27 se pagan primos retirados y queda cota positiva tras el coste. En 927 el coeficiente resulta negativo. En $n=12,p=3,a=1/2,b=1$, $M=5$ el mínimo inicial es uno, el factor $3/2$ y el coeficiente $-1/5$. La sustitución indebida exigiría $-4/5\le-1$.
* Comprobé 4640 bloques completos con bases 2, 3 y 5, todas las clases de los socios conservados, $a=1/3,t=2/3$, $b=1$ o $4/5$. Verifiqué el coste de recortar, la identidad de los sitios trasladados, la disjunción y la pérdida del resto. Las tres últimas cifras son los encierros de §6.

El autocontraste altera por separado la igualdad admisible en `improved`, los dos extremos, el corte, el cobro propio y por parejas, el socio $q=M$, el último índice, el coste del primo $p$, la longitud, el signo, la traslación y la contribución adicional. Cada caso debe fallar por su motivo concreto. Pasaron el extractor sin regeneración, las huellas, la comprobación del recibo sin errores ni avisos, `git diff --check`, la revisión de espacios en los tres archivos nuevos y `python3 tools/check_public.py`. Los ensayos finitos no prueban los límites ni la hipótesis abierta. El dictamen se apoya en la reconstrucción matemática y el cotejo de tipos.
