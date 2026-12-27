# B-249 · Revisión independiente de la localización del corte fraccionario

Codex, `lectura_localizacion`, 27 de diciembre de 2026. Reviso la entrega
de Codex `precio_movil` en la base `65887fe05434129649ba25cf3044ffbf969fe65b`,
copia `82c9f37de09c8015715c532eb2e10a4ad0b6ccaf`, versiones 79/11/137.
La única diferencia entre ambas referencias es el registro de reservas.

**Dictamen favorable.** No encontré un primer error en las afirmaciones
(1)–(7) del [informe](../../packets/precio_movil/informe.md) ni en su
traducción a los 26 tipos públicos. Se alcanza el criterio de B-249 en
ambas direcciones. La afirmación sometida a prueba fue que la masa con
extremos móviles permite localizar el supremo, incluso si es cero, y
convertir el desplazamiento logarítmico en el factor cúbico que se cobra
por hueco. Busqué en particular una pérdida de un primo, un error de
signo en Abel, una inversión de la prueba de cobertura uniforme o una
aplicación del criterio del supremo fuera de su dominio. Los dos últimos
ejemplos de la entrega solo cubren parte del enlace con B-252.

## 1. Qué se localiza

Fijo $n\in\mathbb N$, $n>1$, $L=\log n$, $\alpha=e^{-1}$,
$D=3+\log4$, $A=D+\log4$. Para $u,v\in\mathbb R$,
`Bands.band n u v` filtra por primalidad el intervalo natural
$(\lfloor n^u\rfloor,\lfloor n^v\rfloor]$. Para un primo entero esto
equivale a $n^u<p\le n^v$. La potencia se calcula en los reales antes del
suelo. `Sync.weight` suma los inversos reales, sin división natural.
Escribo $S(u,v)$ para esta suma, $S_a=S(a,1)$ y $m_a$ para el número
de primos de esa cola. En $u=v$ el conjunto es vacío. En general no se
trunca la franja en $n$, por ejemplo $n=2,u=1,v=2$ incluye el tres.

En `FractionalBand` y `Fractional`, `Covers n a` pide una función
$\mu:\mathbb N\to\mathbb N\to\mathbb R$ con $\mu(p,r)\ge0$ para
$0\le r<p$ y $\sum_{r<p}\mu(p,r)=1$ por cada primo de $(n^a,n]$.
Para todo $x$ entero de $1$ a $n$ exige $\sum_p\mu(p,x\bmod p)\ge1$.
Las entradas ajenas a esas filas y residuos no intervienen. En
`Erdos688Prop` una sola elección $b:\mathbb N\to\mathbb N$ sirve para
todos los sitios. Cada sitio debe coincidir con $b(p)$ módulo algún primo
de la cola. Las masas puntuales dan `of_integer` y por tanto
$\varepsilon(n)\le F$ por `integer_le`, con $F=$ `Fractional.exponent n`.

`FractionalCut` parte del supremo de **todos** los cortes reales que
cubren. Por `below`, si $a$ cubre, cualquier $b$ estrictamente entre $a$
y $\log(\lfloor n^a\rfloor+1)/L$ mantiene los primos, así que $a<F$.
En particular falla la cobertura en $F$. Si falla en $a\ge0$, la
monotonía da $F\le a$. Aquí `Real.sSup_le` pide una cota no negativa
porque `Real.sSup_empty` vale cero. De ahí `criterion` en $a\ge0$ y
`positive_sup`, pues todo corte positivo inferior a $F$ cubre. En
$a<0$ quedan los mismos primos que en cero. Con $n=2$ solo queda el dos,
cuya carga total es uno, insuficiente para dos sitios. Entonces $F=0$
y $-1<F$ sin cobertura. En $a\ge1$ no hay primos ni cobertura para
ningún $n>1$.

Sea $P=n^F$. Para $F=0$, $P=1$. Para $F>0$,
`Fractional.endpoint_prime` de `FractionalStep` usa $k=\lceil P\rceil-1\ge1$ y
$b=\log k/L<F$. En $b\ge0$ se cubre, al llegar a $F$ se pierde algún
primo y el único entero posible en $(k,P]$ es $P$ mismo. Este es el
primo que se excluye al llegar al corte y se repone al bajarlo.

## 2. Reconstrucción y veredictos

**(4), correcta.** En `PrimeMassFactorial` y `PrimeMass`, con
$T(t)=\sum_{p\le t}\log(p)/p$, $R(t)=T(t)-\log t$, $m=\lfloor t\rfloor$
y $t\ge1$, la primera potencia en Legendre y la suma geométrica dan
$m/p-1\le v_p(m!)\le m/(p-1)$. Así
$$
mT(m)\le\log(m!)+\vartheta(m),\qquad
\log(m!)\le m(T(m)+2).
$$
La segunda usa que $b(j)=(\log j+2)/j$ satisface
$b(j)-b(j+1)\ge\log(j+1)/(j(j+1))$ para $j\ge1$. En efecto,
$(j+1)\log(1+1/j)\le2$. Se amplía la suma a todos los enteros desde
dos y se telescopa desde $b(1)=2$. Por inducción con
$x\log(1+1/x)\le1$ y por $m!\le m^m$ se tiene
$m(\log(m+1)-1)\le\log(m!)\le m\log m$. La cota del primorial da
$\vartheta(m)\le m\log4$. Como $T(t)=T(m)$ y
$\log m\le\log t\le\log(m+1)$, resulta $-3\le R(t)\le\log4$,
también cuando $1\le t<2$.

Para $0<u\le v$, $x=n^u>1$, $y=n^v$, `AbelPrime` resta las dos
sumas acumuladas con extremo incluido. El factor $1/\log t$ tiene
derivada negativa, por lo que queda
$$
S(u,v)-\log(v/u)=\frac{R(y)}{\log y}-\frac{R(x)}{\log x}
                  +\int_x^y\frac{R(t)}{t\log^2t}\,dt .
$$
El peso positivo suma $1/\log y+(1/\log x-1/\log y)=1/\log x$,
igual al valor absoluto del negativo. La anchura $D$ se paga una vez.
`band_error` da error absoluto $\le D/(uL)$ incluso si $u,v$ dependen
de $n$. `tail_error` da $|(S_a+\log a)aL|\le D$ para $0<a\le1$.
La desigualdad es uniforme, aunque el error permitido puede no tender
a cero si $uL$ sigue acotado. La convergencia para parámetros fijos de
`BandLimit` no justificaría este paso.

**(5), correcta.** `Gap.uniform_cover` reparte $1/p$ por residuo y
admite $S_a=1$. En la otra dirección sumé las cargas por sitios y por
filas, como en `WeightedRows`, `WeightedBalance` y `GapUniform`.
`PrimeBridge.class_upper` separa los representantes de una clase por
$\lfloor(x-1)/p\rfloor$, inyectivo en esa clase. Cada media de tamaños
es a lo sumo el máximo $\lfloor(n+p-1)/p\rfloor=\lceil n/p\rceil$,
exactamente $n/p$ si $p\mid n$. `Gap.nominal_price` y
`JumpPrice.length_le` dan $n\le\sum_p\lceil n/p\rceil\le nS_a+m_a$.
La conversión de lista a conjunto no pierde multiplicidad porque la
lista procede de un conjunto sin duplicados. `mass_needed` divide por
el real positivo $n$. Tanto este paso bajo cobertura como `count_cost`
valen para cualquier $a$ real. Para el segundo basta
$m_a aL\le\sum_{n^a<p\le n}\log p\le\vartheta(n)\le n\log4$.

**(6) y cota superior de (1), correctas.** Si $a>0$ cubre, $a<1$.
De $\log(\alpha/a)\le\alpha/a-1$, (4) y (5) sale `covered_bound`,
$$
(a-\alpha)L\le(1+\log a)aL\le D+(m_a/n)aL.
$$
`upper` usa `count_cost` sin sustituir el factor $a$ por uno. Se obtiene
$F\le\alpha+A/L$ tomando el supremo, pues los cortes no positivos y
el conjunto vacío también satisfacen esta cota positiva. No se supuso
factibilidad en el propio supremo.

**(7) y cota inferior de (1), correctas.** La desigualdad recíproca
$\log(a/\alpha)\le a/\alpha-1$ da
$S_a-1\ge(\alpha-a)/\alpha-D/(aL)$ para $0<a\le1$.
`uniform_test` basta si $(\alpha-a)aL\ge\alpha D$. En `lower`,
$K=eD$, $a=\alpha-K/L$. Para $a\le0$ se usa $F\ge0$.
Para $a\ge\alpha^2$, se tiene $aK\ge\alpha^2K=\alpha D$.
Para $0<a<\alpha^2$, la positividad da $\alpha L>K$ y
$\alpha^2L>D$. En el corte auxiliar $\alpha^2$ resulta
$S_{\alpha^2}\ge2-D/(\alpha^2L)>1$ y $a<\alpha^2<F$.
En Lean basta la desigualdad débil para el test de masa. El control
de abajo discrimina el error de omitir este corte auxiliar.

**Potencias de (1) y objetivo, correctos.** `power_shift` usa
$n^{\alpha+K/L}=e^K n^\alpha$ para todo $K$ real. `power_upper_of`
y `power_lower_of` preservan el orden con $n>1$. `power_upper` y
`power_lower` concluyen conjuntamente
$$
\alpha-eD/L\le F\le\alpha+A/L,\qquad
e^{-eD}n^\alpha\le P\le e^A n^\alpha .
$$
`explicit_bounds` relaja a 12 y 6 para **todo** $n>1$. En particular
`upper24`, `lower24`, `power_upper24` y `power_lower24` enuncian las
cuatro formas eventuales de la ficha. Incluso con la cota planteada de
$6/\log x$, el mismo cálculo escrito con $D'=6$ daría
$D'+\log4<8$ y $eD'<17$, o con el TNP bastarían coeficientes estrictamente
mayores que $6+\alpha$ y $6$. El código usa el valor más fino de $D$.

**(2), correcta.** En `shift_limit` y `cost_limit`, para $K$ real fijo
y $a=\alpha+K/L$ se tiene $a\to\alpha$ y
$(\pi(n)/n)aL=(\pi(n)/(n/L))a\to\alpha$. El TNP cualitativo
`Nat.isEquivalent_primeCounting` tiene variable real y suelo natural,
que al restringir a naturales devuelve $n$. Solo se evalúa en $n$.
Para $K>D+\alpha$, eventualmente $a>0$ y ese coste es menor que $K-D$.
Como $m_a\le\pi(n)$, (6) sería imposible. `eventually_upper` deduce
$F\le a$. Para $K>D$, $a=\alpha-K/L$ acaba en $(0,1)$ y
$aK\to\alpha K>\alpha D$. `eventually_lower` da $a<F$ por (7).
`eventually_power` combina ambas con $K_-=4{,}387$ y $K_+=4{,}755$
y debilita la inferior a $\le$. Cada constante se fija antes de elegir
el umbral. No se demuestra igualdad en los límites admisibles de $K$,
ni se calcula un primer tamaño común.

**(3), correcta.** `scale_aux` parte de $P\le e^K n^\alpha$ e invierte
tras elevar al cubo cantidades positivas. Da
$e^{-3K}n^{b-3\alpha}\le n^b/P^3$ para todo $b$ real.
`scale_of_power` toma $b=1,2$ simultáneamente. `finite_scale` usa
$K=A$ y `eventually_scale` admite cualquier $K>D+\alpha$ fijo.
`exp_fifteen_lt` usa $11^{15}=4177248169415651<4294967296000000
=4000000\cdot4^{15}$. Así $e^{15}<4000000$ y `numerical_scale` con
$K=5$ da las dos desigualdades estrictas de (3).

## 3. Qué aportan los ocho ejemplos y dónde se completa B-252

Los seis primeros son correctos. Trasladan la cota superior a
$\varepsilon(n)$, toman $u=v$, excluyen $a\ge1$, prueban $F(2)=0$
y $F(3)=\log2/\log3$, y reúnen las cuatro formas con 24. En $n=3$
valen los residuos 1 módulo 2 y 2 módulo 3 justo antes del salto,
con $S=5/6$. Al llegar al salto solo queda el tres y su techo es uno.

El séptimo comprueba el presupuesto $2\cdot10^{10}HP^3\le n^2$
de `Mix.quantitative` con $H=n^{2-3\alpha}/(8\cdot10^{16})$.
El octavo **supone** la conclusión de `Mobile.holes_at_endpoint`.
Para cada elección entera $b$, si $g(c,b)$ cuenta los sitios descubiertos
en el corte $c$, ese supuesto y (3) dan eventualmente
$$
g(F,b)>\frac{n^2}{2\cdot10^{10}P^3}>
\frac{n^{2-3\alpha}}{8\cdot10^{16}}>
1000\cdot10^{-20}n^{1-\delta},\qquad \delta=3\alpha-1.
$$
Ambos cálculos son correctos. Por sí solos dejan pendiente `Pass.Cost`.

Cotejé en `main`, referencia `498c44d40ce52cb4384f29f6c74243b22cb346b2`,
cómo `EdgePower` importa la prueba de B-248 y usa `SieveSlice.cost`.
Para $n>1$, $L\ge40$, $d\le1$, $v>0$, $vL\le1/8$ y
$n^d vL\ge n^{1/5}$ se incorporan los primos de $(n^{d-v},n^d]$,
incluido $P$ si $d=F>0$. El recuento $\le160n^dv$, el coste de cada
clase $\le2n/n^{d-v}$ y $n^d\le2n^{d-v}$ dan $640nv$ con la misma
elección en los dos cortes. Para $V=10^{-20}n^{-\delta}$ se tiene
$0<\delta<3/20$, eventualmente $n^{-3/20}\le V$ y $12VL\le1$.
Con $9/25<F\le3/8$ eventualmente, `Pass.window` permite $v=3V/2$.
El gasto es $\le960nV$ y quedan más de $40nV$ huecos para todo
$c\ge F-3V/2$ y toda elección. Así $\varepsilon(n)\le F-3V/2<F-V$.

`EdgeResult` restringe a $F-V\le c<F$ para garantizar también
positividad y cobertura fraccionaria. El conjunto de huecos puede
depender de la elección. `EdgeCoeff` admite cualquier coeficiente fijo
positivo estrictamente menor que $e^{-3(D+\alpha)}/(2\cdot10^{13})$,
entre $3{,}19$ y $3{,}20$ por $10^{-20}$. Esta lectura comprueba el enlace
con B-252. La auditoría de la criba subyacente queda fuera de B-249.

## 4. Control independiente y falsaciones

[control.py](control.py) usa enteros y `Fraction`. Para $t\in[1,2]$
y $z=(t-1)/(t+1)$ suma $2z^i/i$ con $i$ impar hasta 39 y acota la
cola por $2z^{41}/(41(1-z^2))$. Se extraen potencias de dos. Para $e$
suma hasta $1/16!$ y añade a la cota superior $18/(17\cdot17!)$.
Así certifica $4{,}386<D<4{,}387$, $4{,}754<D+\alpha<4{,}755$,
$5{,}772<A<5{,}773$ y $11{,}923<eD<11{,}924$.

* En $2\le n\le32$ y exponentes $r/12$, $-12\le r\le24$, compara
  primos por potencias enteras y por búsqueda del suelo. Comprueba los
  tamaños de clases, los techos, el coste por el producto de primos y
  (6) cuando los techos suman al menos $n$ y el corte es positivo.
  Verifica (4) en los 9300 pares positivos ordenados. Con $n=2$,
  $u=1/1024$, $v=1$, $S=1/2$ y
  $(10\log2-1/2)\log2>D$, cambiar $uL$ por $vL$ falla.
* Para $2\le n\le23$ certifica exactamente $P=1$ en 2 y 4,
  $P=3$ en 19, 20 y 23, y $P=2$ en los demás. Cuando $P>1$ exhibe
  mezclas para $p\ge P$ hasta $n$. Para $p>P$ excluye cobertura con
  pesos no negativos cuya suma supera la suma de los máximos por
  clase de cada primo. Es válido porque cada fila promedia los pesos
  de sus clases. Con $P=1$ este separador ya excluye todos los cortes.
  En $n=4$ los techos suman cuatro, pero los pesos $(1,2,2,1)$ cuestan
  $3+2<6$.
* El contraste más ajustado se da en 20 y 21 con los mismos primos
  impares hasta 19. En ambos $S=4633919/4849845<1$ y los techos
  suman $n+2$. En 20 la mezcla explícita de denominador 2310 da carga
  $331/330$ en cada sitio. En 21 los pesos
  $(11,14,16,19,22,24,27,30,30,30,25)$ reflejados sin repetir el centro
  suman 471 y cuestan $157+95+68+46+41+30+30=467$. Los testigos se
  buscaron con aritmética racional y el control los verifica directamente.
* Para cada $2\le n\le16$ enumera una clase por cada primo hasta $n$.
  Recupera el ejemplo de B-243 en $n=6$. La mezcla uniforme da $31/30$
  mientras que el máximo entero es cinco, pues tras elegir la paridad
  cada uno de 3 y 5 toca a lo sumo uno de los tres sitios restantes.
* En $n=2^j$, $1\le j\le96$, las ramas de `lower` son $a\le0$
  hasta 46, $0<a<\alpha^2$ de 47 a 73 y $a\ge\alpha^2$ desde 74.
  El mutante intenta el test directo en todo corte positivo. Ya en
  $2^{47}$ se certifican $0{,}0018<a<0{,}0019$,
  $Ka<0{,}023<1{,}613<\alpha D$ y $\alpha^2 L-D>0{,}022$.
  Falla el certificado suficiente directo. La cota inferior sigue
  válida mediante el corte auxiliar.

Con Python 3.12.14 ejecuté desde la raíz de la copia

~~~sh
CONTROL=research/reviews/lectura_localizacion/control.py
python3 -B "$CONTROL"
python3 -B "$CONTROL" --self-test
python3 -B -O "$CONTROL"
python3 -B -O "$CONTROL" --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$CONTROL"
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Con y sin optimización se obtiene código 0 y
`CONTROL_OK franjas 9300 clases 42599 supremos 22 elecciones 125654 ramas 46 27 23`.
Con `--self-test` se obtiene código 10 y
`VIOLATION: n=2^47, el corte directo tiene K a < α D` en la salida de error.
El análisis del verificador dio cero errores y avisos. `git diff --check`
pasó y `git diff --no-index --check /dev/null RUTA` aplicado a cada
archivo nuevo no emitió diagnóstico, con código 1 por diferencia.
El control local pasó con 2385 archivos, 476 módulos, 243 lemas y
objetivos, 109 investigaciones y nueve reservas. Estos cálculos finitos
contrastan las pruebas y no certifican un límite asintótico.

## 5. Trazabilidad, límites y relevo

Leí íntegros los cinco módulos y el informe. Cotejé los siguientes
SHA-256 con el relevo de producción y las referencias de revisión.

| Archivo | SHA-256 |
|---|---|
| CutEstimateMass.lean | `fa3b4dc3d41c69b57fd5db9cb24cdd823cab9498d5f75458e9861a19369bfb7a` |
| CutEstimateFinite.lean | `3b794ad4b68ff52b828c6d8853751a9445d7cd90b4f5a9a1e8c6cff6848d6b76` |
| CutEstimatePower.lean | `ea899dcd44e6bba2c54eb3ef63b9c4049d05790290f76cac00fad4020a69fb75` |
| CutEstimateLimit.lean | `fad8fe65a7f0589ac9d5ea1b53b8a8483a1d8443183f793342bb361e9d45c6e5` |
| CutEstimateScale.lean | `3caa52dc1b0b523f642e64c9e82cca956c262c899d69c0293cfcf024df412d52` |
| research/packets/precio_movil/informe.md | `4d10503b797940120439cd1c4d56e50d09e4836ec48a6ba5e946f992495a7c37` |
| Bloque Lean del informe, incluido el salto de línea final | `fe065cbcbb16aebba76bc3c383924b986c15cb01e91130b7cc30c50af9acac84` |
| control.py de esta revisión | `ae3990c9ecac477b874bb2e14ebbd00f2e48e824f3262924389dcf5eda11b377` |

Comprobé las ocho fuentes de la ficha B-249. Reproduje el cotejo del
productor de las 17 entradas de fuentes de B-244, B-245, B-249 y las
64 entradas de nueve relevos en `42d13d4`, `c6c8461` y `ea47fd5`.
En la copia de revisión, las 111 rutas distintas de evidencia de los
15 relevos de B-233, 236, 240, 242, 243, 244, 245, 248, 249 y 251
coinciden con `498c44d`. El SHA-256 de las líneas UTF-8 de huella,
dos espacios, ruta y salto de línea, ordenadas por ruta única, es
`dee4080c6a235093402d5ec19142964ff5fe67790ecca5659515e44d51f4984a`.
En esa referencia los manifiestos análogos de las 14 fuentes y cinco
evidencias de B-252 dan respectivamente
`e33553edcb582812a6b9cc98825a6aa7869ce00f67631a0eef34ebd218292799` y
`e693df5bd734841286b150d1c714be50c6c971ee6a149b2938c1f42e14dfa75e`.
Volví a cotejar los tres manifiestos y las ocho fuentes de B-249 en
`dc685bfcf347b11989df2243ce5e925eee9dba18` (82/13/143). Entre ambas
referencias de `main` cambiaron el catálogo y tres revisiones, sin
cambios en los módulos ni en esos manifiestos. La copia no tiene remoto.

Reconstruí las pruebas usadas de los antecedentes originales, incluidas
las secciones de `RealBridge`, `PrimeBridge`, `FractionalStep`,
`GapRange`, `JumpPriceFinite` y las sumas ponderadas. Contrasté B-240,
los dictámenes anteriores y los pasos de `MobileHoles`, `MixTransfer` y
`Pass` pertinentes al enlace. La lectura del diario, los antecedentes
históricos y Mathlib fue parcial. En Mathlib
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842` cotejé los lemas inmediatos
de supremo real, Legendre, primorial, Chebyshev, Abel, integrales,
cotas exponenciales y el TNP de `NumberTheory/LSeries/WeakPNT.lean`.
No reaudité Wiener–Ikehara, la dualidad general ni toda la criba.
Conté 4, 4, 10, 3 y 5 teoremas públicos con sus consultas de axiomas.
La compilación y los resultados de esas consultas corresponden al
productor. Esta revisión es matemática y de tipos, sin ejecutar Lean.

B-240, sección 3, tiene mejores constantes escritas desde $L\ge1000$.
El desarrollo de B-213 sobre $P/n^\alpha$ se consultó solo para
comparar el alcance. B-249 por sí sola no determina ese límite.
La cota inferior de B-252 para la separación tiende a cero y deja
abierta una pérdida de primer orden para el problema entero.
El siguiente ensayo concreto sería forzar $g(\alpha,b)\ge\eta n$ para
algún $\eta>0$ fijo y **toda** elección $b$, eventualmente. Bastaría
tomar $u=\alpha e^{-\eta/2}$. Las clases añadidas al bajar a $u$ cubren
a lo sumo $n S(u,\alpha)+\pi(n)\le(\eta/2+o(1))n$ sitios por (4),
los techos y el TNP, de modo que $\varepsilon(n)\le u<\alpha$.
La hipótesis sobre $g$ queda por demostrar. El presupuesto de B-249
y B-248 solo garantiza una cantidad de orden $n^{2-3\alpha}=o(n)$
en el propio supremo.
