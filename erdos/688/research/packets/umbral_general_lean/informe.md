# B-356 · Qué basta probar en una sola franja de primos

Codex, producción Lean `umbral_general_lean`, lote 258 del 28 de diciembre de 2026 UTC. Base de reserva `d80bf1e18a164a75304cf96e42873e6fcc7668be`, copia `d0b5d232ebc52f96ea480e10f6cfea9c1e5c89d9`, rama `r20/umbral_general_lean`, versiones de estado, prioridad y catálogo 154/15/320. Clave de alcance `e9c3cbaa357e5c62874d8ac1ced7b9dd1b7519b457b48f3b630fdc620ea04e74`. En el cotejo con `main` local `c0a18163544500f862faf2104e189800e3854916`, versiones 154/15/323, siguen idénticos la ficha, sus fuentes, las demás entradas del §7 y los módulos previos de Lean. No hay remoto configurado.

**Resultado condicional.** Una densidad mínima positiva en una sola franja fija con $1/(e-1)<a<b\le1$ basta para bajar estrictamente de $1/e$. La cota pedida se conserva en ambos extremos. Al completar las clases que faltan se obtiene una cota más fuerte que da la mejora estricta incluso para $a=1/(e-1)$. **La positividad local sigue abierta.** La cota general incondicional sigue en $1/e$.

## 1. Enunciado y cuantificadores

Dado un entero $M\ge1$, sea $U_{a,b}(M,z)$ el conjunto de enteros $i\in[1,M]$ para los que existe algún primo $M^a<q\le M^b$ con $i\equiv z(q)\pmod q$. Se elige una clase por primo. Los valores de $z$ ajenos a la franja son irrelevantes. Pongo

$$
 f_{a,b}(M)=\frac{\min_z |U_{a,b}(M,z)|}{M},\qquad
 F_{a,b}=\liminf_{M\to\infty} f_{a,b}(M).
$$

En [RowFractionBands](../../../RowFractionBands.lean), `sites`, `fraction` y `density` representan estas cantidades. El mínimo se alcanza por buena ordenación de los naturales. Se tiene $0\le f_{a,b}(M)\le1$ con valor cero en $M=0$. El umbral para $M$ debe ser independiente de $z$. En concreto, `Uniform a b δ` significa que existe $M_0$ tal que $|U_{a,b}(M,z)|\ge\delta M$ para todo $M\ge M_0$ y toda $z$. Por `le_density_iff`,

$$
 \delta\le F_{a,b}
 \quad\Longleftrightarrow\quad
 \forall d<\delta\quad \exists M_0(d)\quad
 \forall M\ge M_0(d)\quad\forall z,\qquad |U_{a,b}(M,z)|\ge dM.
$$

Así, `Uniform a b δ` implica $\delta\le F_{a,b}$. El mínimo se vuelve a tomar en cada longitud y la constante puede depender de la franja.

En [RowFractionCut](../../../RowFractionCut.lean), `limit_of_liminf` prueba para $a>0$, $b\le1$, $0<\delta\le F_{a,b}$,

$$
 \boxed{\quad e^{-1}\le u<v\le\frac{a}{1+a}
 \quad\Longrightarrow\quad
 \limsup_n\varepsilon_n\le \exp\big(-1-\delta\log(v/u)\big)<e^{-1}.\quad} \tag{1}
$$

La primera desigualdad de la conclusión es el tipo de `limit_of_liminf`. La segunda se sigue de $v/u>1$. `limit` usa directamente `Uniform`. En particular, si $a>1/(e-1)$, sirven $u=e^{-1}$ y $v=a/(1+a)$ simultáneamente. `below_baseline_of_liminf` y `below_baseline` formalizan la desigualdad estricta. El caso interesante tiene $a<b$, pues una franja vacía nunca da una densidad positiva.

El punto de partida es [B-324, §1](../descuento_general/informe.md), recogido en [B-333, §1](../rectas_digitos/informe.md). Para la segunda franja uso [B-336, §§1 y 2.1, fórmula (8)](../umbral_filas/informe.md) y los lemas de [B-341](../septima_lean/informe.md). La meta inicial era verificar (1) con axiomas estándar. El primer ensayo usaba $\lfloor n/p\rfloor$ y un margen en el extremo superior. La longitud que sigue evita el paso al límite en ese margen.

## 2. Pérdida en el corte efectivo y paso al supremo

Fijados $n\ge1$, una familia $P$ y una asignación $z$, llamo $D(x)$ al número de aciertos en $x$. `charged` cuenta en la fila $p$ los sitios de su clase donde también acierta **algún** $q\in P$ mayor que $p$. En un sitio con aciertos se excluye exactamente el mayor de sus primos. Así [`sum_charged`](../../../RowFractionRows.lean) da la identidad

$$
 \sum_{p\in P}\operatorname{charged}(n,P,z,p)
   = W(P,z) = \sum_{x=1}^n(D(x)-1)_+ .
$$

Un acierto triple contribuye dos. Cada una de las dos filas menores aporta una unidad aunque la menor tenga dos socios. Para todo $c\le u$ tomo desde el principio $P=\{p\text{ primo}:n^c<p\le n\}$. Si $c>9/25$, la pérdida de la familia al corte $9/25$ puede ser mayor. En $n=21$, $c=11/30$, con todas las clases cero, el exceso real vale cero. Usar $9/25$ añadiría el primo 3 y contaría dos unidades en 15 y 21.

En cada fila $p\in(n^u,n^v]$ pongo $r=1+((z(p)+p-1)\bmod p)$, $M=\lfloor n/p\rfloor+1$ y $x_i=r+p(i-1)$. Como $v\le a/(1+a)$,

$$
 n^{1-v}\le n/p<M\le n,\qquad p\le n^v\le (n^{1-v})^a\le M^a.
$$

Por el extremo estricto, todo primo local $q\in(M^a,M^b]$ es mayor que $p$, pertenece a $P$ y admite la clase inducida
$i\equiv 1+(z(q)-r)p^{-1}\pmod q$. Para $1\le i<M$, la aplicación $i\mapsto x_i$ es inyectiva y tiene imagen en $[1,n]$. Se puede perder un índice como máximo en toda la unión. `RowFraction.transfer` generaliza el paso de [`Local.transfer`](../../../LocalRow.lean) mediante [`Outside.residue_surj`](../../../OutsideResidue.lean). La formulación anterior exige pertenencia a `smallPrimes n` y usa longitud $\lfloor n/p\rfloor$. La nueva acepta cualquier conjunto de socios primos mayores que $p$ pertenecientes a $P$, incluso $q=M$.

Para $0<d<\delta$ y $n$ grande, $n^{1-v}\to\infty$ permite aplicar a la vez la hipótesis a todas las filas. Escribiendo $A_n$ para los primos de $(n^u,n^v]$, [`finite_charged` y `tendsto_lower`](../../../RowFractionLoss.lean) dan

$$
 \frac{W(P,z)}n\ \ge\ \frac1n\sum_{p\in A_n}\operatorname{charged}(n,P,z,p)
 \ \ge\ d\sum_{p\in A_n}\frac1p-\frac{|A_n|}{n}
 \ \longrightarrow\ d\log(v/u)
$$

donde la flecha se refiere al último miembro. El límite usa [BandLimit](../../../BandLimit.lean). Para cada $w<\delta\log(v/u)$ se escoge $d$ con $w<d\log(v/u)$. `loss` concluye $W(P,z)>nw$ eventualmente, de forma simultánea para todos los $c\le u$ y todas las clases.

Para un corte fijo $0<c\le u$, sean $H=\sum_{p\in P}\lceil n/p\rceil$ y $h$ el número de huecos. Por [`lost_le`](../../../BandLoss.lean), $n+W\le H+h$. Como $H/n\to-\log c$, `holes` da $h>nr$ eventualmente para todo $r<1+\delta\log(v/u)+\log c$ y toda elección. Tomar $r=0$ excluye la cobertura en cada corte fijo $\exp(-1-\delta\log(v/u))<c\le u$. Con [`sup_le_of_no_cover` y `sup_nonneg`](../../../RealBridge.lean), `limit_of_exclusion` pasa al límite superior, incluido el caso de conjunto admisible vacío. No hay que alcanzar el supremo finito ni controlar uniformemente el error de $H/n$ en $c$.

## 3. Filas adicionales y un umbral más bajo

En adelante $0<a<b\le1$ y $0<\delta\le F_{a,b}$. En el intervalo de índices se puede ampliar el extremo superior de $M^b$ a $M$, pues la unión crece. Sean $k=\lfloor M^a\rfloor$ y $U(M,p,z)$ la unión en $[1,M]$ de las clases para $p<q\le M$. Denoto por $T(k,p)$ la suma de $1/(q-1)$ sobre los primos $k<q\le p$.

Para $d<\min(1,F_{a,b})$ escojo $d<d'<\min(1,F_{a,b})$ y $C=\sqrt{(1-d)/(1-d')}>1$. Por [`Seventh.complete`](../../../SeventhCompletion.lean), para $M$ grande se tiene

$$
 |U(M,p,z)|\ge [1-(1-d')e^{T(k,p)}]M .
$$

Al añadir una clase por cada primo pendiente se elige una que ocupe como máximo la media de los huecos restantes. Esto da el factor inverso a lo sumo $q/(q-1)\le e^{1/(q-1)}$. Las clases auxiliares solo se usan en ese intervalo. Si $p$ es primo y $p>k$ se incluye en el coste. Los encuentros que se trasladan a la fila son siempre con $q>p$.

Para $0<S\le\log M$ y $aS\le\log p$, [`product_bound`](../../../RowFractionProfile.lean) da simultáneamente

$$
 e^{T(k,p)}\le C^2\frac{\log p}{aS}.
$$

En efecto, si $p\le k$ la suma es cero. Si $k\le p$, [`Seventh.toll_upper`](../../../SeventhProduct.lean) acota $T$ por $\log\log p-\log\log k+7/\log k$. Eventualmente $7/\log k\le\log C$ y $a\log M\le C\log k$ porque $M^a\le 2k$. Resulta

$$
 |U(M,p,z)|\ge \left[1-\frac{1-d}{a}\frac{\log p}{S}\right]M. \tag{2}
$$

Con $p=M$ y $S=\log M$, el miembro izquierdo vale cero, lo que fuerza $F_{a,b}\le1-a$ por `density_le`. En particular $\delta<1$ se deduce de los datos.

Escribo $v_0=a/(1+a)$, $s=a/(1+a-\delta)$, de modo que $v_0<s\le1/2$. En $v_0\le v<s$ aplico (2) a las filas $n^v<p\le n^s$ con $S=\log(n/p)$. Se cumple $aS\le\log p$ y $\lfloor n/p\rfloor+1>n/p\ge n^{1-s}$. Si el coeficiente de $M$ es no negativo se puede sustituir $M$ por $n/p$. Si es negativo la nueva cota vale por no negatividad. La transferencia sigue costando un único sitio por fila. [`Seventh.kernel_eventually`](../../../SeventhTail.lean) acota la suma de $\log p/[p(\log n-\log p)]$ por $\log((1-v)/(1-s))+o(1)$. Con $d=\delta-\eta$ y $\eta\downarrow0$, [`tail_charged`](../../../RowFractionTail.lean) permite cualquier margen inferior a

$$
 G(v,s)=\log(s/v)-\frac{1-\delta}{a}\log\frac{1-v}{1-s}.
$$

Se tiene $G(v,s)>0$ porque $\log(v/s)<v/s-1$, $\log((1-v)/(1-s))\le(1-v)/(1-s)-1$ y $(1-\delta)/a=(1-s)/s$.

Para $0<c<v_0$ se suman los dos tramos disjuntos $(c,v_0]$ y $(v_0,s]$ en la misma familia de primos. [`combined_holes`](../../../RowFraction.lean) da $h/n>r$ eventualmente para cualquier

$$
 r<R(c)=1+\delta\log(v_0/c)+G(v_0,s)+\log c. \tag{3}
$$

Si $a\ge1/(e-1)$, entonces $v_0\ge1/e$. Resolver $R(c)=0$ da el corte $C_*$ de `improvedCut`. Se cumple
$\log C_*=-1-[\delta\log(ev_0)+G(v_0,s)]/(1-\delta)$, así que $C_*<1/e\le v_0$. Para cada $C_*<c<v_0$ se tiene $R(c)>0$. De aquí `improved` y `strict`,

$$
 \boxed{\quad
 \limsup_n\varepsilon_n\le C_*=
 \exp\!\left(\frac{-1-\delta\log v_0-G(v_0,s)}{1-\delta}\right)
 < \exp\!\big(-1-\delta\log(ev_0)\big)\le e^{-1}.\quad} \tag{4}
$$

Además, `shifted` solo requiere $a>(1-\delta)/(e-1)$ para la mejora estricta. Cuando $v_0\le1/e$, esta condición da $1/e<s$. Basta el tramo $(1/e,s]$, cuyo aporte $G(1/e,s)>0$ permite excluir los cortes entre $\exp(-1-G(1/e,s))$ y $1/e$.

## 4. Probar las longitudes geométricas basta

[`powers_iff`](../../../RowFractionPowers.lean) permite, para $0<a<b\le1$, sustituir las longitudes de la caracterización del §1 por $M=B^j$ para cualquier base entera fija $B>1$, sin variar $a$, $b$ ni $\delta$. La dirección hacia las potencias es inmediata. En sentido contrario tomo $0<d<d'<d''<\delta$, pues $d\le0$ es trivial. Escojo $a<t<b$ con $\log(t/a)<d''-d'$ y un entero $L>d/(d'-d)$. Para cada $M$ grande uso el mayor $j$ con $Lm\le M$, $m=B^j$.

* En longitud $m$ la hipótesis da $d''m$. Suprimir los primos de $(m^a,m^t]$ cuesta a lo sumo su capacidad redondeada, que dividida por $m$ tiende a $\log(t/a)$. Queda la cota $d'm$ para todas las clases de $(m^t,m^b]$.
* Como $M<mBL$ y $m\to\infty$, eventualmente $M^a\le m^t$. También $m^b\le M^b$. Los primos restantes pertenecen a la franja de $M$. En cada bloque de $m$ sitios que empieza después de $x$, se traslada la misma asignación mediante $z(q)+q-(x\bmod q)$.
* Con $w=\lfloor M/m\rfloor\ge L$, los $w$ bloques disjuntos aportan al menos $wd'm\ge d(w+1)m\ge dM$. Se descarta el último fragmento.

Con $B=8$, $a=2/3$, $b=1$ se cumple $(8^j)^{2/3}=4^j$ exactamente. Por tanto `cubes_iff` da
$\texttt{Seventh.Cubes}\ \Longleftrightarrow\ 1/7\le F_{2/3,1}$ con los cuantificadores originales de [SeventhCubes](../../../SeventhCubes.lean).

## 5. Tres aplicaciones numéricas

[RowFractionNumbers](../../../RowFractionNumbers.lean) utiliza (4). La última columna es una minoración estricta de (3) obtenida por sustitución de racionales. Cada conclusión usa solo la premisa de su fila.

| Premisa abierta | $s$ | Cota estricta para $\limsup\varepsilon_n$ | Margen certificado en el corte |
|---|---|---|---|
| $F_{3/4,99/100}\ge0{,}10504$ | $3125/6854$ | $<0{,}36$ | $6301071/12500000000000$ |
| [`Local.OneEighth`](../../../FixedUnion.lean) | $6/13$ | $<0{,}35798$ | $191/8000000000$ |
| [`Seventh.Cubes`](../../../SeventhCubes.lean) | $7/16$ | $<0{,}359986$ | $6847/7000000000$ |

En la segunda fila, la premisa original de `FixedUnion` implica `Uniform (3/4) (99/100) (1/8)`. En la tercera se aplica `cubes_iff`. Con los mismos supuestos se mejoran respectivamente los cortes $0{,}36$ y $0{,}35999$ anteriores. La primera fila muestra que para bajar de $0{,}36$ en la franja del octavo basta una fracción algo menor.

Para minorar los logaritmos de $v_0/c$ y $s/v_0$ se toman los cuatro primeros términos de $\log x=2\sum_{k\ge0}y^{2k+1}/(2k+1)$ con $y=(x-1)/(x+1)$. Para mayorar el de $(1-v_0)/(1-s)$ por $z$ se comprueba que la suma de los seis primeros términos de $e^z$ ya supera el argumento. Para $\log(1/c)$ se usan 13 términos en la primera fila, por [`Color.log_capacity_precise`](../../../ColorTight.lean), y 14 en las otras dos. El signo estricto del margen implica $C_*<c$.

## 6. Controles, alcance y continuación

El [control reproducible](verificar.py) usa enteros y fracciones. Recorre las 15 015 elecciones al corte $3/8$ en $n=13$ y contrasta los grados con la cuenta por filas. En la fila de 3 hay 2002 elecciones donde el índice final está ocupado y su imagen queda fuera del intervalo. Por ejemplo, con restos cero el índice 5 corresponde a 15 y omitir el coste de un sitio daría un cobro inexistente. Siguen 63 comprobaciones del primer tramo, 183 del adicional, 297 de la fracción de huecos después de completar y 135 de bloques trasladados. Se prueban extremos enteros, incluido $p=n^v$, y el corte $c>9/25$ del §2.

Los tres últimos enteros de la salida positiva son las partes enteras de $10^{12}$ veces una minoración de $R(c)$ para cada fila del §5. Se usan 24 términos de la serie en $y$ y resto a lo sumo $2y^{49}/(49(1-y^2))$. Se reproducen además los redondeos de Lean. El signo de (3) se vuelve negativo al cambiar, por separado, la primera densidad a $0{,}10503$, el segundo corte a $0{,}3579799$ o el tercero a $0{,}359985$. Esto delimita el alcance de la fórmula en esos ensayos. No se afirma optimalidad.

~~~text
CONTROL_OK 15015 2002 63 183 297 135 505503 25666 980807
VIOLATION: propio, parejas, corte, último, producto, traslado, cola
~~~

El autocontraste introduce y detecta siete fallos en las mismas rutinas. Cuenta la propia fila, cuenta todos los socios, usa el corte antiguo, elimina el coste del último índice, omite el producto de huecos, conserva los restos sin trasladarlos o pierde la franja adicional. Se pueden reproducir las ejecuciones desde la raíz con Python 3.12.14.

~~~sh
for paquete in umbral_filas rectas_digitos sumas_en_fila descuento_general septima_lean umbral_general_lean
do
  archivo="research/packets/$paquete/verificar.py"
  python3 "$archivo"
  python3 -O "$archivo"
  python3 "$archivo" --self-test || test "$?" -eq 10
  python3 -O "$archivo" --self-test || test "$?" -eq 10
done
~~~

Las 24 ejecuciones se contrastaron con límite individual de siete segundos y 2 000 000 000 bytes. En cada pareja se obtuvo la misma salida byte a byte, sin mensajes de error, código 0 con `CONTROL_OK` y código 10 con `VIOLATION:` en el autocontraste. El control nuevo tardó menos de un segundo por ejecución. Las huellas de sus dos salidas son `b69e9504936fc31d1038bbab347f952717038ad994ecfa278a008b35941fbdf9` y `e88f470a29696a586775313437099897fa3ee89b9ee007f91af35e06b3cb8b68`, respectivamente.

Se compilaron en serie los nueve módulos con Lean 4.36.0, revisión `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, con las dependencias previas ya disponibles. La comprobación dirigida equivale al siguiente bucle en una copia con la ruta de dependencias en `LEAN_PATH` y un directorio de salida aparte en `salida`.

~~~sh
set -e
export LEAN_NUM_THREADS=1
export LEAN_PATH="$salida:$LEAN_PATH"
for mod in RowFractionBands RowFractionRows RowFractionLoss RowFractionCut RowFractionProfile RowFractionTail RowFraction RowFractionPowers RowFractionNumbers
do
  lean -DwarningAsError=true -o "$salida/$mod.olean" "$mod.lean"
done
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/umbral_general_lean --allow-no-receipt --strict-warnings
~~~

Los 43 teoremas públicos dieron únicamente `[propext, Classical.choice, Quot.sound]` en `#print axioms`. Se cotejaron los nombres declarados con esas salidas. Pasaron `git diff --check`, el contraste de espacios de cada archivo nuevo, `check_public.py` y la comprobación de `packet_gate.py` sin recibo, esta última con cero errores y cero avisos. Las pruebas en Python contrastan identidades finitas y signos. El paso al límite depende de las pruebas de Lean. Se hizo lectura de las fuentes fijadas y de las demostraciones utilizadas, con lectura parcial del historial, los antecedentes adicionales y las dependencias transitivas. Quedan para integración la revisión independiente de las firmas y del argumento, el registro en Lake, la compilación completa y la reproducción con el núcleo.

**Primer paso pendiente.** Para la mejora estricta se puede fijar $a=7/12$, $b=59/100$ y $M=2^j$. Se tiene $e>19/7$ por la serie hasta grado cinco, luego $1/(e-1)<a$. Basta obtener cualquier densidad positiva para todas las elecciones en esas longitudes. Un ensayo concreto sería excluir en esa franja, con una pérdida fija de masa, la descomposición necesaria para una unión de tamaño $o(M)$ en [B-333, §8.3](../rectas_digitos/informe.md). El nuevo paso a potencias permite concentrar ese ensayo en una escala discreta sin disminuir la densidad. Sigue faltando la exclusión aritmética para clases arbitrarias.

## 7. Fuentes y huellas SHA-256

Las primeras dieciséis entradas se cotejaron con la ficha B-356. Se incluyen después las fuentes complementarias más inmediatas y los controles anteriores reproducidos. Todas coinciden también con la referencia local indicada al inicio.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22  research/packets/umbral_filas/alcance.md
acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756  research/packets/umbral_filas/informe.md
054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d  research/packets/rectas_digitos/alcance.md
f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067  research/packets/rectas_digitos/informe.md
80a5d1761ece68eb8061172799f39971e9e2ad3fe66c576a75fa92455c53e2fd  research/packets/sumas_en_fila/alcance.md
612098870b66a114b4510252a80c57903c25767c740cf4267e4495179fa7c50a  LocalProblem.lean
592bde5857e86f26d9c28ce41404f5f6e160a6fe4b455377138950e0793863af  LocalRow.lean
9e2c571e345e20b738fdc6bb9db33b67ad8cfde8e1de4beee91d579da6d3a3bd  LocalReduction.lean
7e4d82f348964412d850c84c6d84d2e9f969b32eabd4513a083beeccef504c95  FixedUnion.lean
2c8b583fa26212cb1434a818ecd0cd2644ec65fe27a56e1592c3e3e441ab4980  BandLoss.lean
7d2f39e4ac4f54baca65244894dd1adf42fb5f8616b5029b6d3f5aa7b3969557  BandLimit.lean
0b456f8e93712470fda65e7701186c30358b29a881336141a8a9acf6ae46fd50  OverlapLimit.lean
1780c41255883ed13239aae09c11e1f800e4d39d365b2a5159fa7a64d6b669a8  FirstRound.lean
508fb50ae8b4fff07c34b2ad16e550aadc8293258ab7f511a61b27f8f913f329  SeventhLoss.lean
57d7482c223a85dcf6f4916086c51753e385007fc0250ce2ef576a8ce547446b  SeventhResult.lean
f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349  research/packets/descuento_general/informe.md
f800e517f244a4f331e75ebc3ebf380d388aca13a6bbacfe019ea753a1d32799  research/packets/septima_lean/informe.md
8ae0a659fb62648b659794a73f9b72e959bd9439eed7545de294c5b72a847c8b  Bands.lean
85412f735cef0a2692671b4b70b0729131d1a58b2a1b1953b535aaf379755396  OutsideResidue.lean
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc  RealBridge.lean
a8d63f1a8d4b8394544d18c55b730f9816002b9fe4d404c47869d8be267a3f07  MenuLoss.lean
737458dd6b5044619be913bc4d827314f965fb50677ec1ca976fbdc2562f0317  ColorTight.lean
3514dd2bc693f2ad8a42fe72733fee93cb3cefacafcdc073dbad7f3f6f82f466  SeventhCompletion.lean
aead8b1b320362343f49fa09d7aea2f199311506eab43910d36881e3ad9d8571  SeventhProduct.lean
4860f3812b2bb911f5960e2f2b8c800738c4f4c0e606b646a62fe708eadffc39  SeventhTail.lean
095412f7d1e74d384c6cca2a1bf6a62103230eaa48d28781c7c818e845f960ba  SeventhBlocks.lean
0ed0fcbe4d86ed15e51599ab07146c86d291977a1e9709a0bb93a0a53d0a5d2e  SeventhCubes.lean
9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692  research/packets/umbral_filas/verificar.py
210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f  research/packets/rectas_digitos/verificar.py
a229a7db4a27b16c28b172c990090b5c95df614c8ab92876d7825a9273b3fa74  research/packets/sumas_en_fila/verificar.py
0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06  research/packets/descuento_general/verificar.py
5878bef9778537981b00aa88efe226509497e2745bdca56376a6f322560212fc  research/packets/septima_lean/verificar.py
~~~

Los módulos nuevos figuran en orden de compilación. Sus nombres de teoremas omiten el prefijo común `Erdos688.RowFraction.`

| Módulo | Teoremas públicos |
|---|---|
| [RowFractionBands](../../../RowFractionBands.lean) | `attained`, `minimum_le`, `fraction_bounds`, `le_density_of_uniform`, `le_density_iff` |
| [RowFractionRows](../../../RowFractionRows.lean) | `sum_charged`, `length_bounds`, `scale`, `transfer` |
| [RowFractionLoss](../../../RowFractionLoss.lean) | `finite_charged`, `tendsto_lower`, `charged_lower`, `loss` |
| [RowFractionCut](../../../RowFractionCut.lean) | `holes_of_margin`, `holes`, `exclude_of_holes`, `exclude`, `limit_of_exclusion`, `limit_of_liminf`, `limit`, `critical`, `below_baseline_of_liminf`, `below_baseline` |
| [RowFractionProfile](../../../RowFractionProfile.lean) | `product_bound`, `completed`, `density_le` |
| [RowFractionTail](../../../RowFractionTail.lean) | `tail_charged` |
| [RowFraction](../../../RowFraction.lean) | `combined_loss`, `combined_holes`, `tail_positive`, `improved`, `strict`, `shifted` |
| [RowFractionPowers](../../../RowFractionPowers.lean) | `trim`, `blocks`, `powers_iff`, `cubes_iff` |
| [RowFractionNumbers](../../../RowFractionNumbers.lean) | `cut_10504`, `cut_eighth`, `cut_seventh`, `below36`, `limit_of_eighth`, `limit_of_cubes` |

~~~text
9109cdd5893aa03419186717f94dd08df71e117c33f649578edea7334e8f5b7b  RowFractionBands.lean
a3b1070d5a593833e0fb9e5e757ace7728e744ee077624fdd358d313ee14caaa  RowFractionRows.lean
33767f9a45b339de66648e231fd148b1f5fb091c1dd085994cc2426f912f67d1  RowFractionLoss.lean
52e9fc0f6b188f7010703026faddb2fcd6fb19b595f7064b4b1f9c6fc7a8a8e1  RowFractionCut.lean
157746684343672c9bc0a26ef6d574f526e2e3e76450ad77fd2e1ffd425cca40  RowFractionProfile.lean
38fbc01cea65dfe159f04ec35445e68098e28269af8b4236500555fcd89b786e  RowFractionTail.lean
d5768c053f28afaf5c854318f354918aaf8992559b310890ff25129370d9304d  RowFraction.lean
58fde8c4d0f5d080cd45408847150b509e5cd8f05716b735a17d83b460d3c552  RowFractionPowers.lean
87198a7eb589309eadf797ee847c934885f114f8aaf65e6c8ed48b5d922ca681  RowFractionNumbers.lean
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
~~~
