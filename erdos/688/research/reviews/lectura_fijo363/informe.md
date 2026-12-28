# B-363 · Dictamen sobre el divisor fijo y los conjuntos de cardinal exacto

**Dictamen favorable a los argumentos matemáticos de los §§1–7 y (1)–(7) del [informe de autor](../../packets/divisor_fijo_lean/informe.md). Objeción de §6 resuelta.** La primera versión del verificador atribuía al conjunto inicial vacío una comparación que ejecutaba con el intervalo entero. Comprobé por separado los 48 casos y doy una prueba general en §3. La versión corregida comprueba el conjunto vacío y detecta la inversión del índice. También se corrigió la descripción del primer rechazo, que ocurre en $M=4$ con la franja $\{2\}$. Se mantienen las fórmulas y las declaraciones de Lean.

Se obtiene una condición necesaria y suficiente para que sea positiva la densidad mínima de la unión auxiliar. Las mejoras del exponente son **condicionales**. En particular, para $0<t<1$ fijo basta una cota inferior $\gamma M\log M$ del logaritmo del divisor fijo para todos los conjuntos de $\lfloor tM\rfloor$ raíces y todo $M$ grande, con $\gamma>t^2/(e-1)$. Sigue faltando esa cota. Las dos preguntas del #688 y la cota general $1/e$ mantienen el estado anterior. El anexo A separa precisiones y consecuencias escritas del lector, incluidas dos comprobaciones de frontera que exceden los tipos de la entrega.

## 1. Identidad, lectura previa y alcance

Codex, revisión independiente `lectura_fijo363`, lote 280, 28 de diciembre de 2026 UTC. Base `24dacd6219c011b92f2abe2c123434f6e93cbb29`, rama `r20/lectura_fijo363` en `f7411cf846e3bb4dcfc9132466e3a3c0ccd7c6af`, versiones de estado, prioridad y catálogo **164/15/343**. De la base a la copia cambia solo la reserva del catálogo. Sin remoto configurado. Clave de alcance `b7aaffd3f63ee5356a2eb7f3041e03464909d0d68576856a594eaec31a54d28a`.

Autoría de Codex `divisor_fijo_lean`, lote 273, base `042912d72e70f2079ce95eede1d599288ab55081`, versiones 160/15/336. La integración `c5f4968e46a7472e286b4b61fc3580ec175b6487` contiene las mismas nueve fuentes, informe y verificador. Desde la base del autor las únicas novedades entre los archivos Lean son los nueve módulos examinados. Cotejé los diez archivos de la [ficha B-363](../../../docs/research/priority-state.json) y los once del relevo de autor. En la referencia local `main` observada en `3b66c143cfb2fb90f07b13f2d4bfadf7cc9a8291`, versiones 164/15/347, permanecen idénticos la ficha, el relevo, esos archivos, las fuentes Lean, los recortes y el registro específico.

En la primera fase recibí solo el HEAD, los [tipos](../../statement_checks/lectura32/tipos.txt) y las [premisas](../../statement_checks/lectura32/premisas.txt). Escribí la [lectura previa](../../statement_checks/lectura32/lectura.md) y comuniqué su huella antes de consultar el informe y las pruebas. Se conserva íntegra. En la segunda fase revisé el procedimiento, el [estado](../../../docs/STATE.md), el [obstáculo](../../../docs/research/bottleneck-brief.md), reservas, relevos, diario e intentos pertinentes. Mi primer ensayo fue buscar un fallo al levantar una clase mínima y al identificar los dos extremos del coste. El criterio de cierre fue aislar una inferencia inválida o reconstruir los pasos hasta las cotas del límite superior, indicando los límites de los ensayos.

**Cotejo suplementario del lote 280.** El dictamen original se conserva en `979620748d9ef62da2194e66e34a08c82070e471`. Revisé primero `a3cd1b2b8994bdc9eaa58ed2f1dda6fa56606bd4`, versiones 164/15/348, y después `c29dc1d6ac333611dc13920d9e6b4b01f064f4f7`, versiones 164/15/350, en la misma rama. La segunda es la versión final cotejada. Coinciden con sus huellas los diez archivos de la ficha y los once del relevo actualizado. Desde el dictamen inicial, `git diff --exit-code` dio cero para todas las fuentes `*.lean`, `research/statement_checks/lectura32`, el registro de los nueve módulos, la configuración de Lake, `lean-toolchain`, `auditar.py` y `research/lean/compuerta.sh`. Repetí el extractor y los cotejos de firmas y de importaciones. Este suplemento se limita a la evidencia de §6, la huella de §7 y la identidad de las declaraciones.

| Archivo de la revisión inicial | SHA-256 |
| --- | --- |
| `tipos.txt` | `40ae9072832839c0e034e5950760a476733ee5240d1e5538da927cd1e15d2b5f` |
| `premisas.txt` | `fb5a15680a9797b8a5c1702db62b81eec8d27957592e53dc11dcfd16b1f43197` |
| `lectura.md` previa | `53ccee24d3bf45dfbce44eb228a45d917820d30e09233c7b420ce8cab17255ac` |
| [Manifiesto de tipos](../../statement_checks/lectura32/fuentes.sha256) | `2fc426eb286be009f390e2f095b84a6bdfdc9307c7cd520979029bb11803e53e` |
| [Manifiesto de premisas](../../statement_checks/lectura32/premisas.sha256) | `938dfccb440df6d48dd85d72d927ac2f538bc37cc85dde488e99e44108eeec53` |
| Informe de autor | `726488274811cda7afe55390aefaf71f46a2a411b5bcf25970046d60e2877ffb` |
| Verificador de autor | `06fb57031cda0a09b065622a5d60034c229b224f2bc13f19aa987e2d034abd55` |
| Recibo de autor | `0d4c96dd5aad10cfb9f422c960c6009376b2c46a0fb97242e07bf220487b7051` |
| [Registro de nueve módulos](../../lean/9-divisor.log) | `0e54e544afe34190bcde0af222609b9648c190c0f8cd00fd34bc91b5d034a992` |
| Control del lector | `22e4e0a7ccba25ad18e4f6addc3826bebfd4558c177a2005c9fd2f3e13d45fcf` |
| Dictamen del lector | `bb2444ccd63039b1569ff461d59c5858d0895d114e23d56e8e89ea5bab671e14` |

| Archivo del cotejo suplementario | SHA-256 |
| --- | --- |
| Informe de autor intermedio en `a3cd1b2` | `52bf951e0e710eab7d71104bbcca6e4992e5db4a5c8246c7c9f3d66de397d6b3` |
| [Informe de autor final](../../packets/divisor_fijo_lean/informe.md) | `809c523d4fc1d625ec18751ce2a3acc56bcf665c56022f2f695dd278268022b4` |
| [Verificador corregido](../../packets/divisor_fijo_lean/verificar.py) | `a98de3e5d7b79cfd9d51d3fc816e521fb41922180d872c02d28a1fcfc1bff4fa` |
| [Recibo corregido](../../packets/divisor_fijo_lean/gate0_receipt.json) | `74c82687705192aabee1bf5527bbb63d44db617dc58cea453745bceb56195f0b` |
| [Control del lector actualizado](control.py) | `26c1a03508a99f5683562c3c42be0968e8bf0b5a876617cd538ba2c89570b784` |

| Módulo de `Erdos688.Fixed` | Definiciones | Teoremas | SHA-256 |
| --- | ---: | ---: | --- |
| [FixedDivisor](../../../FixedDivisor.lean) | 4 | 9 | `9b213b3873dc4092eb4b6245f811b08617fa7df35c3f75611cecac0723bbc701` |
| [FixedLift](../../../FixedLift.lean) | 0 | 5 | `6ae0d46885fe6da54121288da4513fd2eb45e18dcb1fccde7c687f3dce238e0e` |
| [FixedCost](../../../FixedCost.lean) | 2 | 6 | `875435c4377f071d435082710caa69b4133e1cc29a88b312feb918cc4e7f417d` |
| [FixedLog](../../../FixedLog.lean) | 1 | 6 | `9fd234caf8dd47361da656017c03a93b2acb1c9932db49a243843d2f5397e6c4` |
| [FixedCriterion](../../../FixedCriterion.lean) | 1 | 8 | `a46d5da4956b144c0a62381b9676ecabc7e03ab46f5c44f9a1cb29165b2f7043` |
| [FixedFactorial](../../../FixedFactorial.lean) | 0 | 2 | `4c13582f3eadc5f3caa71b4125331cf0bc5effdf86eb175d48bfeb3c4d3fa2bc` |
| [FixedHead](../../../FixedHead.lean) | 0 | 5 | `2030bd9a1e01c50507dd48d649611856f5788efd8b770aaf686208264202dc72` |
| [FixedTotal](../../../FixedTotal.lean) | 1 | 5 | `5b0bd49940916c677682cb571236595942f1156e144b7e4c45fbf5e2c5ea6fcf` |
| [FixedSlice](../../../FixedSlice.lean) | 1 | 5 | `ee6074a736e4ce0d4a34bfbf1760faa26c0eca90ff4e143e4891bdf656e5df4d` |

Leí los diez cuerpos de definición y las 51 demostraciones. El control coteja contra el texto fuente, sin invocar el extractor, las 30 definiciones y 51 firmas de `tipos` y las 15 de `premisas`, incluido el ámbito. Las «51 declaraciones» del registro son teoremas. Las diez definiciones nuevas se cuentan aparte. Cada nombre aparece en `#print axioms`, `auditar.py` y `research/lean/compuerta.sh`. El registro recoge nueve reproducciones. Para `dvd_difference` imprime `propext` y `Quot.sound` y para los otros 50 añade `Classical.choice`. Cotejé el registro como documento. **No ejecuté Lean, Lake ni el núcleo**. La compilación completa y la reproducción corresponden a integración.

El entorno fijado es Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. El cierre de importaciones locales desde `FixedSlice` suma 166 ficheros, SHA-256 `c86c5f7b6268ed39d05d1f5220fdc633eacf513ca4acf7ebc82054647817604c` de las líneas de `sha256sum` ordenadas por ruta relativa. Verifiqué la identidad de ese cierre. La lectura de cuerpos se concentra en los pasos usados. Incluye los nueve `RowFraction` de [B-356](../../packets/umbral_general_lean/alcance.md), las pruebas auxiliares citadas abajo y los pasos del [informe B-357](../../packets/denominadores_intervalos/informe.md) contrastados con su [dictamen](../lectura_divisor357/informe.md). Revisé también el [informe B-356](../../packets/umbral_general_lean/informe.md) y su [dictamen](../lectura_fraccion356/informe.md). La lectura del historial y los demás módulos transitivos fue parcial. No reaudité las demostraciones internas de Mathlib ni usé servicios externos.

## 2. El divisor de todos los valores y los levantamientos

Sea $P_T(X)=\prod_{x\in T}(X-x)$ para un conjunto finito de naturales. En $z=-1$ todos los factores son no nulos, aun si $0\in T$. El mcm $N(T)$ de los divisores naturales comunes hallados entre los de $|P_T(-1)|$ divide todos los valores. Cada divisor común está en la lista y divide al mcm. Así $N(T)>0$ por la evaluación en $-1$. Pasar de valores absolutos a enteros con signo preserva ambas direcciones de `divisor_spec`. Para $T=\varnothing$ resulta 1.

Para un primo $p$, llamo $k_r$ al número de raíces de resto $r$ y $m_p=\min_r k_r$. Para cualquier entero $z$, el resto euclídeo usado por `least_pow_dvd` representa una clase natural aun si $z<0$. En esa clase cada factor es múltiplo de $p$. Por tanto $p^{m_p}$ divide $P_T(z)$, también en las raíces. Este paso de divisibilidad vale incluso para un módulo compuesto positivo. La desigualdad de órdenes de (2) requiere un primo y solo factoriza el entero positivo $N(T)$. Si $k_r=0$, evaluar en $r$ da un producto de enteros coprimos con $p$, de modo que $\nu_p N(T)=0$. Junto con la primera desigualdad queda incluso la equivalencia de los ceros.

Para $T\subseteq I=[1,M]$ y $M<p^2$, se tiene $p m_p\le |T|\le M$. Tomo un resto mínimo $r$ reducido. Entre $0\le i<p$ falta algún cociente $\lfloor x/p\rfloor$ de las raíces de ese resto porque hay menos de $p$. Así $z=r+pi$ pertenece a $[0,p^2)$ y está fuera de $T$. Cada diferencia tiene módulo en $[1,p^2-1]$. Su valuación es el indicador de la coincidencia módulo $p$. Solo aquí se usa aditividad de órdenes de factores no nulos. Como $N(T)\mid P_T(z)$, se obtiene la otra desigualdad de (3).

* En $p=2,T=\{1,2,3\}$ la clase impar ocupa ambas elevaciones, la par deja $z=0$ y el orden del 2 es uno. Evaluar en una raíz y usar `Nat.factorization 0` daría cero. En $p=2,T=[1,4]$ se tiene $N(T)=24$, $m_2=2$ y orden tres.
* Preciso mi lectura previa sobre $|T|<p^2$. `lift_missing` por sí solo da $z\notin T$, sin excluir la congruencia módulo $p^2$ con una raíz grande. En $T=\{1,4\},p=2,z=0$ el orden es dos en vez de uno. Sin embargo, para obtener la igualdad fuera del tipo de `order_eq` sí basta $|T|<p^2$ si se elige una elevación **ausente módulo $p^2$**. Reduciendo los cocientes módulo $p$ quedan a lo sumo $m_p<p$ posibilidades ocupadas en la clase mínima. En el ejemplo sirve $z=2$.
* El testigo se elige por primo. Para una lista finita se podrían combinar testigos que realizan los órdenes por el teorema chino de los restos, fijando cada argumento módulo $p^{\nu_p N(T)+1}$. Tal combinación no asegura $|P_T(z)|=N(T)$. Por ejemplo $T=\{1,5\}$ da valores $-3,-4$ en 2 y 3, de mcd uno, y dos enteros separados por cuatro no pueden tener ambos valor absoluto uno.

## 3. Mínimo exacto y corrección de §6 del autor

Sea $\mathcal P$ la banda de primos $M^a<p\le M^b$ y $U_z$ la unión en $I$ para una clase $z(p)$ por primo. [Bands.mem_band](../../../Bands.lean) conserva ambos extremos al tomar los pisos. Escribo $\mu=\min_z|U_z|$ y
$$
 C(S)=|S|+\sum_{p\in\mathcal P}\nu_pN(I\setminus S).
$$
Para cada $S$, elijo para cada primo una clase mínima en $T=I\setminus S$. La elección se prolonga arbitrariamente a una función de naturales a naturales. Fuera de $S$ se cubren a lo sumo $\sum_p m_p$ sitios por subaditividad. Por (2), $\mu\le C(S)$. A la inversa, en $I\setminus U_z$ falta la clase elegida para cada primo. Entonces $C(U_z)=|U_z|$. La buena ordenación de la imagen no vacía de los cardinales proporciona $z$ óptima. Esto prueba `minimum_isLeast` y (4), incluidos $M=0$, la banda vacía y $S=I$. El teorema `minimum_le_cost` tolera incluso $S$ exterior al intervalo. Se distingue el coste de cada $S$ del mínimo, y (3) no interviene. La identidad amplía [B-357, (2)](../../packets/denominadores_intervalos/informe.md) a los primos pequeños.

**Objeción histórica al índice en el control de autor.** En `minimization` de la versión inicial, líneas 86–104, `powerset(m)` enumera $T$ desde el vacío hasta $I$. Como se guarda $M-|T|$, `costs[0]` vale $C(I)=M$. El indicador anunciado en §6 debía comparar contra `costs[-1]`, que vale $C(\varnothing)$. En $M=2,\mathcal P=\{2\}$ se tiene $\mu=C(\varnothing)=1<C(I)=2$. Es un caso discriminante fuera de las 48 franjas, útil para que un control detecte la confusión. También muestra que hay minimizadores de $C$ que no son uniones $U_z$, pues en él ya minimiza el vacío y cada clase de 2 ocupa un sitio.

Para las 48 franjas indicadas el resultado anunciado es cierto. En efecto $N(I)=M!$ por $P_I(z)=M!\binom{z-1}M$ y la evaluación en cero. Elegir clases de $I$ con población mínima da
$$
 \mu\le\sum_{p\in\mathcal P}\lfloor M/p\rfloor
 <\sum_{p\in\mathcal P}\nu_p(M!)=C(\varnothing)
$$
si hay al menos un $p$ con $p^2\le M$, por la contribución estricta de esa potencia en Legendre. Mi control usa $S$ como máscara directa, contrasta $C(\varnothing)$ con el factorial y verifica las 48 desigualdades. En 44 de las 48, $C(\varnothing)\ne C(I)$ pese a que ambos ensayos devuelven el mismo indicador.

**Comprobación de la corrección.** En [`minimization`, líneas 101–110](../../packets/divisor_fijo_lean/verificar.py#L101), la ejecución normal toma `costs[-1]`, comprueba que la última entrada tiene $|S|=0$ y contrasta el coste con $\sum_{p\in\mathcal P}\nu_p(M!)$. Exige además que el mínimo obtenido por enumeración de clases sea estrictamente menor. Recalculé con las máscaras del lector el vector completo `[138, 10579, 48, 48, 44]` de las franjas consecutivas, contando las vacías por pareja de índices. Las 48 comprobaciones estrictas y las 44 discrepancias concuerdan.

La perturbación `vacío` sustituye únicamente el extremo por `costs[0]`. El primer rechazo posible exige $p^2\le M$. Por ello el ejemplo del lector en $M=2$ queda fuera del bucle de autor, pese a lo indicado en la versión intermedia de su informe. La primera franja afectada es $M=4,\mathcal P=\{2\}$, donde $\mu=2$, $C(\varnothing)=\nu_2(4!)=3$ y $C(I)=4$. Una comparación de $\mu$ con cualquiera de los dos costes daría verdadero. La identidad con el factorial sí discrimina. Tras calcular este caso por separado, mi control ejecuta `minimization("vacío")` de la fuente fijada y comprueba en la excepción el motivo `coste de S vacío`, la longitud, la franja y los valores de ambos índices. El rechazo se produce en la línea 106. El §6 final describe correctamente el caso.

## 4. Producto de una banda, límites y cuantificadores

Con $V(T)=\sum_{p\in\mathcal P}\nu_pN(T)$, la parte $P_{a,b}(T)=\prod_{p\in\mathcal P}p^{\nu_pN(T)}$ es positiva. En $M>0$ su logaritmo queda entre $aV(T)\log M$ y $bV(T)\log M$. Se aplican las comparaciones sumando los exponentes con multiplicidad. Si $T\subseteq I\setminus U_z$, cada uno vale cero y la parte es uno.

Según [RowFractionBands](../../../RowFractionBands.lean), $F_{a,b}$ es el límite inferior de $\mu/M$ tras minimizar en cada longitud. La fracción está en $[0,1]$ y vale cero en $M=0$ por la convención de Lean. Para $\delta\le F_{a,b}$ se obtiene exactamente
$$
 \forall d<\delta\quad\exists M_0(d)\quad
 \forall M\ge M_0(d)\quad\forall z,\qquad dM\le |U_z|.
$$
En una dirección se usa la cota estricta por debajo del límite inferior y en la otra se descarta un $d$ intermedio. `Uniform a b δ` es la cota eventual en $\delta$ mismo.

Si se dispone de `Uniform a b d`, para $|S|\le\epsilon M$ resulta $V(I\setminus S)\ge(d-\epsilon)M$ por (4). Para $a\ge0$ se obtiene `Budget a b ε (a*(d-ε))`, con escala $M\log M$. Si $a>0$ y $\epsilon<\delta\le F_{a,b}$, elegir $\epsilon<d<\delta$ da $\eta=a(d-\epsilon)>0$. En sentido inverso, para un presupuesto fijo con $\eta>0$ no puede haber $|U_z|\le\epsilon M$ cuando $M>1$ supera el umbral. Tomar $S=U_z$ obligaría al logaritmo cero a dominar una cantidad positiva. El tipo conserva $|U_z|\ge\epsilon M$ y por ello $F_{a,b}\ge\epsilon$.

Queda probado (5), y para el extremo $\delta$ la condición exacta de `density_iff` tiene orden $\forall\epsilon<\delta\ \exists\eta>0\ \exists M_0\ \forall M\ge M_0\ \forall S$ con $S\subseteq I$, $|S|\le\epsilon M$. Los negativos $\epsilon$ son vacuos para $M>0$. En `positive_iff` se exige alguna pareja estrictamente positiva. No se infiere un margen uniforme al acercarse a $\delta$. En el dominio de [B-357, (4)](../../packets/denominadores_intervalos/informe.md) se recupera la equivalencia entre A y B. Las modalidades de interpolación C y D quedan fuera de estos nueve módulos.

## 5. Divisor completo, factorial y tamaño exacto

**(6).** Para $d=|T|$, $P_T$ es mónico de grado $d$ en $\mathbb Z[X]$. Si $D$ divide cada valor, divide cada diferencia de paso uno y por inducción toda diferencia iterada. En $\Delta X^j$ el término dominante es $jX^{j-1}$ para $j>0$, así que $\Delta^dP_T=d!$. Para $d=0$ queda la constante 1. Esto reconstruye la aplicación de `Polynomial.fwdDiff_iter_degree_eq_factorial` en `FixedFactorial`. De aquí $N(T)\mid d!$ y para $T\subseteq I$ también $N(T)\mid M!$. Para esta última afirmación el informe usa alternativamente $P_T(0)$, cuyo módulo divide $M!$ en ese dominio.

**(7).** Para $X\ge1$ sea $A(X)=\sum_{p\le X}(\log p)/p$. En [PrimeMassFactorial](../../../PrimeMassFactorial.lean) y [PrimeMass](../../../PrimeMass.lean), Legendre da
$$
 d/p-1\le\nu_p(d!)\le d/(p-1).
$$
Aplicando la primera cota a $j=\lfloor X\rfloor\ge1$, con $\log(j!)\le j\log j$ y $\theta(j)\le j\log4$ de Chebyshev, se obtiene $A(X)\le \log X+\log4$. Para la segunda, se descompone $1/(p-1)=1/p+1/[p(p-1)]$. La suma adicional con peso $\log p$ queda acotada por dos, pues para todo $k\ge2$
$$
 \frac{\log k}{k(k-1)}
 \le \frac{\log(k-1)+2}{k-1}-\frac{\log k+2}{k}.
$$
Basta $k\log(k/(k-1))\le k/(k-1)\le2$. Se amplía a los enteros y se telescopa. La misma estimación, con $\log(j!)\ge j(\log(j+1)-1)$ por inducción, da $A(X)\ge\log X-3$ para el uso posterior.

Por (6), $\nu_p N(T)\le\nu_p(d!)$. La contribución hasta $X=M^a$ vale a lo sumo $d(a\log M+\log4+2)$. Para $M\ge1$, $a\ge0$, el extremo $X$ pertenece al tramo inferior si es primo y queda fuera de $(X,M]$. Todo primo del divisor es $\le d\le M$. Las dos sumas cubren su soporte sin duplicarlo. Esto prueba `total_card_upper` incluso si $a>1$, cuando la parte alta es uno. El tipo `total_upper` reemplaza $d$ por $M$ gracias a la no negatividad. La cota precisa con $d$ conserva el factor que necesita (1).

**`Total`.** Sea $C=\log4+2$. Si para todo $M$ suficientemente grande y todo $S\subseteq I$ de tamaño $\le\epsilon M$ se tiene $\log N(I\setminus S)\ge\gamma M\log M$, resulta
$$
 \log P_{a,1}(I\setminus S)\ge M((\gamma-a)\log M-C).
$$
Para $a\ge0$ y $a+\eta<\gamma$ basta $\log M\ge C/(\gamma-a-\eta)$. Con $a<\gamma$ sirve $\eta=(\gamma-a)/2$ y se obtiene $F_{a,1}\ge\epsilon$. Si $\epsilon,\gamma>0$ y $\gamma>(1-\epsilon)/(e-1)$, se puede intercalar $a$ entre $\max(0,(1-\epsilon)/(e-1))$ y $\min(1,\gamma)$, pues $e>2$. Procede `shifted` de §6. La igualdad $\gamma=1/(e-1)$ es suficiente con $\epsilon>0$ fijo. No equivale a un límite exterior igual a $1/(e-1)$ al hacer $\epsilon\downarrow0$ en B-357 (24).

**`Slice` y (1).** Fijados $a,t\ge0$, $M\ge1$, si $|U_z|<(1-t)M$ en la banda $(M^a,M]$, quedan $M-|U_z|>tM$ sitios. Se escogen exactamente $\lfloor tM\rfloor$ entre ellos. La prueba de `witness_of_small` construye el subconjunto dentro de los huecos aunque el tipo final solo dé su inclusión en $I$, su tamaño y la cota. Se aplica `part_subsites` al mismo subconjunto, sin trasladar el mínimo de otra elección. Por (7),
$$
 \log N(T)\le \lfloor tM\rfloor(a\log M+C)\le tM(a\log M+C).
$$
Si $\gamma>at$, para todo $M$ grande se tiene $(\gamma-at)\log M>tC$. La cota de `Slice` rige para **cada** $T$ de ese tamaño, de modo que se puede aplicar al elegido después de conocer $z$. Queda `Uniform a 1 (1-t)` con umbral común, y $F_{a,1}\ge1-t$. No se pide que los huecos tengan cardinal exacto. En $t>1$ la hipótesis se hace vacua y la conclusión de densidad es trivial. En $t=0$ el conjunto vacío excluye $\gamma>0$. En $t=1$ la densidad obtenida es cero como cota inferior.

Para $0<t<1$, la posibilidad de elegir
$$
 \frac{t}{e-1}<a<\min(1,\gamma/t)
$$
equivale a $\gamma>t^2/(e-1)$. Un factor $t$ procede de $d\le tM$ y el otro de $(1-\delta)/(e-1)$ con $\delta=1-t$. El extremo de igualdad no deja intervalo por este argumento. Sirve de contraste $t=3/4$, $\gamma=1/3$, $a=11/25$, pues $t/(e-1)<a<1/(e-1)$ y $at=33/100<\gamma$. Se necesita la transferencia desplazada. Este ensayo comprueba la aritmética sin afirmar `Slice` para esa pareja. Para el corte numérico $t=6/7,a=2/3$ dan $at=4/7$ y $\delta=1/7$. La hipótesis del tipo es $\gamma>4/7$.

## 6. Reconstrucción del enlace con el exponente original

**El orden de elección.** En [RealBridge](../../../RealBridge.lean), `Erdos688Prop n c` fija primero una función $z$ y luego exige para cada $x\in[1,n]$ algún primo $n^c<p\le n$ cuya clase elegida contenga a $x$. `epsilonFunction` es el supremo sobre exponentes reales admisibles. Para $n>1$ toda cobertura admite exponente cero y entonces también alguno positivo con $n^c<2$. Esto da el mismo supremo que el enunciado de estado. Sin cobertura el supremo real del vacío vale cero. Para $n\ge1$ la admisibilidad está acotada por uno y decrece al subir el corte. Excluir un $c\ge0$ da $\varepsilon_n\le c$. En $n=2$ ni siquiera el 2 basta. Para $n=3$ bastan la clase impar y el 2 módulo 3 por debajo de $\log2/\log3$, pero al alcanzar ese corte se pierde el 2.

**Filas e incidencias.** Fijo $0<a<b\le1$, $0<\delta\le F_{a,b}$ y un corte $0<c<1$. Uso la familia $P=(n^c,n]\cap\mathbb P$ al corte efectivo. Para cada sitio de grado $D(x)>0$ se descarta su mayor primo incidente. Los demás aportan una unidad cada uno al cobrar las filas con algún socio mayor. El total es $W=\sum_x(D(x)-1)_+$, incluso en los huecos donde la resta natural se trunca. En un triple se cobran dos unidades. La longitud de `hits` coincide con `degree` en listas sin repeticiones por [EnergyPeak](../../../EnergyPeak.lean). La doble cuenta y la cota por clase en [PrimeBridge](../../../PrimeBridge.lean) dan [Redundancy.lost_le](../../../BandLoss.lean),
$$
 n+W=h+\sum_xD(x)\le h+\sum_{p\in P}\lceil n/p\rceil
$$
con $h$ huecos. En las fuentes completas `testPrime_iff` y `prime_iff_isPrime` enlazan los tests del recorte. El corte auxiliar $n^9<p^{25}$ corresponde a $9/25$ y no se usa en sustitución de $c$. En $n=21$ con clases cero, $W=2$ a $9/25$ y $W=0$ a $11/30$.

Pongo $v_0=a/(1+a)$, $M=\lfloor n/p\rfloor+1$, $r=1+((z(p)+p-1)\bmod p)$. En una fila $n^c<p\le n^{v_0}$ se tiene $n^{1-v_0}\le n/p<M\le n$, $p\le M^a$. Cada $q\in(M^a,M^b]$ es mayor que $p$ y como $b\le1$ también $q\le M$. En [RowFractionRows](../../../RowFractionRows.lean) se usa [Outside.residue_surj](../../../OutsideResidue.lean) para inducir una única clase de índices $i\equiv1+(z(q)-r)p^{-1}\pmod q$. La aplicación $i\mapsto r+p(i-1)$ es inyectiva y sus primeras $M-1$ imágenes pertenecen al intervalo. Se descuenta un solo índice de la unión por fila. En $n=12,p=3,q=M=5$ con restos cero, el índice final 5 corresponde a 15 y no hay encuentro real.

Para $d<\delta\le F_{a,b}$ con $d>0$, el umbral de las longitudes vale simultáneamente para todas las filas grandes y todas las clases. Por [BandLimit](../../../BandLimit.lean), en exponentes fijos $0<u<v\le1$ la suma de recíprocos tiende a $\log(v/u)$ y el número de primos es $o(n)$. Comprobé los dos lados de Abel con $\pi(x)\sim x/\log x$ en [Capacity](../../../Capacity.lean), [MassLower](../../../MassLower.lean) y [Bands](../../../Bands.lean). Los términos de borde $\pi(x)/x$ tienden a cero y la integral de $\pi(x)/x^2$ queda entre factores arbitrariamente próximos a uno por la diferencia de logaritmos iterados. Así los techos cuestan $o(n)$ y [RowFractionLoss](../../../RowFractionLoss.lean) permite todo margen inferior a $\delta\log(v_0/c)$ para $W/n$ en el primer tramo, si $0<c<v_0$.

**Filas adicionales.** Revisé [SeventhCompletion](../../../SeventhCompletion.lean), [SeventhProduct](../../../SeventhProduct.lean), [RowFractionProfile](../../../RowFractionProfile.lean) y [RowFractionTail](../../../RowFractionTail.lean). Sea $k=\lfloor M^a\rfloor$. La unión de las clases para $k<q\le M$ contiene la de la hipótesis local. Conservando las clases reales de $q>p$, se completan en los índices los primos $k<q\le p$ eligiendo una clase que quite a lo sumo la media de los huecos. El factor inverso de supervivencia en cada paso es a lo sumo $q/(q-1)\le\exp(1/(q-1))$. Si $p>k$ es primo, el precio incluye $p$. El cobro de encuentros usa solo $q>p$.

Sean $d<d'<\min(1,F_{a,b})$, $K^2=(1-d)/(1-d')>1$ con $K>0$. Por [AbelPrime](../../../AbelPrime.lean) con $|A(x)-\log x|\le3$, la suma de $1/q$ en $(k,p]$ para $1<k\le p$ difiere de $\log\log p-\log\log k$ en a lo sumo $6/\log k$. El núcleo $1/(x\log^2x)$ es positivo, y el término adicional al pasar de $1/q$ a $1/(q-1)$ cuesta a lo sumo $1/k$. Eventualmente $7/\log k\le\log K$ y $a\log M\le K\log k$ porque $M^a\le2k$. Para $0<S\le\log M$ y $aS\le\log p$ el producto inverso queda acotado por $K^2\log p/(aS)$, también si $p<k$ por vacuidad. Así, si $H$ era el número de huecos para los socios reales, en la unión completada quedan al menos $H/(K^2\log p/(aS))$ y a lo sumo $(1-d')M$. Como $(1-d')K^2=1-d$, la ocupación de los socios reales es al menos
$$
 R_pM,\qquad R_p=1-\frac{1-d}{a}\frac{\log p}{S}.
$$
Con $p=M,S=\log M$ se obtiene $F_{a,b}\le1-a$ para $0<a\le1$, $b\le1$, pues la familia es vacía. Luego $0<\delta\le F_{a,b}$ implica $\delta<1$.

Sea $s=a/(1+a-\delta)$, con $v_0<s\le1/2$. En $n^v<p\le n^s$ para $v_0\le v<s$ se toma $S=\log(n/p)>0$. Entonces $aS\le\log p$ y $M>n/p\ge n^{1-s}$. Si $R_p\ge0$, sustituir $M$ por $n/p$ mantiene la cota inferior. Si $R_p<0$, basta la no negatividad del cobro. Al sumar se usa [SeventhTail](../../../SeventhTail.lean). Con $L=\log n$, $B=(1-s)L-7>0$ y $d_p=\log p/p$, ordeno de mayor a menor. Antes de $p$, $A_p=B+\sum_{q>p}d_q$ en el tramo. El error de Mertens entre dos extremos cuesta seis y $d_p\le1$, luego $A_p+d_p\le L-\log p$. Se suma
$$
 \frac{d_p}{L-\log p}\le \frac{d_p}{A_p+d_p}\le\log(A_p+d_p)-\log A_p.
$$
Al final $B+\sum d_p\le(1-v)L$, así que el límite superior de la suma es $\le\log((1-v)/(1-s))$. Tras elegir $d<\delta$ con margen suficiente y pagar un índice por fila, queda disponible toda cota estrictamente inferior a
$$
 G(v,s)=\log(s/v)-\frac{1-\delta}{a}\log\frac{1-v}{1-s}
       =\int_v^s\frac{s-x}{s x(1-x)}\,dx>0.
$$
La igualdad usa $(1-\delta)/a=(1-s)/s$. El signo merece atención en el extremo clásico.

**Exclusión y supremo.** [RowFraction](../../../RowFraction.lean) suma las filas de $(c,v_0]$ y $(v_0,s]$ en la misma familia. Son disjuntas por primo, aunque compartan sitios. Para $0<c<v_0$ fijo, la capacidad dividida por $n$ tiende a $-\log c$, por lo que [RowFractionCut](../../../RowFractionCut.lean) permite todo margen inferior a
$$
 R(c)=1+\log c+\delta\log(v_0/c)+G(v_0,s)
$$
para $h/n$. Si $a\ge1/(e-1)$, $v_0\ge1/e$ y la raíz $C_*$ de $R$ cumple
$$
 \log C_*=-1-\frac{\delta\log(ev_0)+G(v_0,s)}{1-\delta}
 <-1-\delta\log(ev_0)\le-1.
$$
Esta raíz es `improvedCut`. Se excluye toda cobertura para cada $C_*<c<v_0$ y $n$ suficientemente grande según $c$, usando [MenuBound.missing_empty](../../../MenuLoss.lean). Si $L_*=\limsup_n\varepsilon_n>C_*$, basta intercalar un único $c$ entre $C_*$ y $\min(v_0,L_*)$. La cota eventual $\varepsilon_n\le c$ y la no negatividad dan contradicción. No se asume cobertura en el supremo.

Si $a<1/(e-1)$ pero $a>(1-\delta)/(e-1)$, se toma únicamente el intervalo $(1/e,s]$, con $v_0<1/e<s$. Su ganancia positiva permite excluir los cortes entre $\exp(-1-G(1/e,s))$ y $1/e$. La igualdad en la condición desplazada haría vacío este intervalo. No hay circularidad. La única entrada local es $\delta\le F_{a,b}$, obtenida de la hipótesis aritmética correspondiente. En particular `strict_of_budget` y `shifted_of_budget` toman $\delta=\epsilon$ mediante `le_density_of_budget`, con $\epsilon,\eta>0$. La [reducción a potencias](../../../RowFractionPowers.lean) recorta una banda de capacidad pequeña y traslada las clases a bloques disjuntos, pero ninguna de las implicaciones de B-363 invoca `Cubes`, `OneEighth` o una mejora previa de $1/e$.

## 7. Las tres conclusiones numéricas y el alcance de las premisas

En las tres filas el resultado se refiere a $L_*=\limsup_n\varepsilon_n$. Los datos $a,b,\delta$ son los que se usan para la densidad local en la demostración.

| Tipo | Hipótesis fija | $(a,b,\delta)$ | Conclusión estricta |
| --- | --- | --- | --- |
| `below36_of_budget` | `Budget` con esos $a,b$, $\epsilon=\delta$, $\eta>0$ | $(3/4,99/100,10504/100000)$ | $L_*<9/25$ |
| `below36_of_total` | `Total` con $\epsilon=10504/100000$, $\gamma>3/4$ | $(3/4,1,10504/100000)$ | $L_*<9/25$ |
| `below36_of_slice` | `Slice` con $t=6/7$, $\gamma>4/7$ | $(2/3,1,1/7)$ | $L_*<359986/10^6$ |

La segunda fila pasa por `density_of_total` e `improved`. No requiere recortar hasta $99/100$, pues el corte mejorado es independiente de $b$ dentro del dominio. En la tercera, $4/7$ es el umbral del argumento para el valor numérico concreto. Para la sola mejora estricta en $1/e$ basta $\gamma>36/(49(e-1))$.

Revisé [RowFractionNumbers](../../../RowFractionNumbers.lean) y [ColorTight](../../../ColorTight.lean). En `cut_10504` y `cut_seventh`, los pares $(v_0,s)$ son $(3/7,3125/6854)$ y $(2/5,7/16)$. Para $\log(v_0/c)$ y $\log(s/v_0)$ se usa la suma de cuatro términos $2y^{2j+1}/(2j+1)$ desde $j=0$, con $y=(x-1)/(x+1)$ para el argumento $x>1$. Los demás términos son positivos. Para acotar por arriba $\log((1-v_0)/(1-s))$ y $\log(1/c)$ se comprueba que la suma inicial de la serie de la exponencial en la cota elegida supera el argumento. Son seis términos para el primer logaritmo y trece o catorce para el segundo. En orden de aparición aquí, las cotas multiplicadas por $10^9$ son
$$
 (174353387,61899720,49076535,1021651248),\qquad
 (105399405,89612158,64538522,1021690138).
$$
Al sustituirlas en $R(c)$ dan respectivamente cotas inferiores estrictas $6301071/12500000000000$ y $6847/7000000000$. El margen es positivo en los dos casos.

**Contraste por otro método.** Para $x>0$ racional y $B=2^{160}$, parto de $\ell=\lfloor Bx\rfloor$, $h=\ell+1$. Itero 64 veces $\ell\gets\lfloor\sqrt{B\ell}\rfloor$, $h\gets1+\lfloor\sqrt{Bh}\rfloor$. Por monotonía, $\ell/B\le u=x^{1/2^{64}}\le h/B$. Aplicando $\log u\le u-1$ a $u$ y $1/u$ resulta
$$
 2^{64}(1-B/\ell)\le\log x\le2^{64}(h/B-1).
$$
El control exige $\ell>0$, resta con los extremos intercambiados y compara los pisos de $10^{12}R(c)$ en ambos extremos. Para los dos cortes dan 505503 y 980807. Este cálculo racional comprueba la holgura de la fórmula de §6. La positividad de la densidad requerida sigue siendo una hipótesis.

**Límite de B-357.** En su (21) se retiran $|S|=o(M)$ puntos. Si $\rho=|S|/M$, $k_r$ cuenta los retirados de una clase y $L_r$ todos sus sitios, la estimación (22) es
$$
 \sum_{p\le\sqrt M} p\sum_{r\bmod p}(k_r-\rho L_r)^2\le(1+4\pi)M|S|.
$$
En efecto, la transformada de $1_S-\rho$ en $I$ se anula en cero. Los racionales reducidos $h/p$ con $1\le h<p$ están separados por $1/M$ en el círculo. En intervalos de esa longitud, la suma de los promedios del módulo al cuadrado es a lo sumo $M|S|$ por Parseval. Para pasar del promedio al centro se suma el coste de la integral del valor absoluto de la derivada del módulo al cuadrado. Esa integral es a lo sumo $4\pi M|S|$ por Cauchy y Parseval, pues las frecuencias son $\le M$. La ortogonalidad da el lado izquierdo. Otra aplicación de Cauchy con $\sum_{p\le\sqrt M}(\log p)^2/p=O(\log^2 M)$ acota la pérdida de primeras potencias por $O((\rho+\sqrt\rho)M\log M)$. Así (2) sobre los primos pequeños da directamente $\log N(T)\ge(1/2-O(\sqrt\rho+1/\log M))M\log M$, usando $A(\sqrt M)$ y el coste $O(M)$ de los pisos. El error no desaparece para $\rho\to1/7$. Ni el medio en ese régimen de densidad decreciente ni (7), que es una cota superior, prueban (1).

## 8. Reproducción, controles negativos y decisión

En la revisión inicial, desde la raíz, con Python 3.12.14 y solo la biblioteca estándar, ejecuté las comprobaciones siguientes. El bucle muestra las dos modalidades y las dos optimizaciones de cada archivo. Guardé la salida de cada ejecución en memoria para cotejarla byte a byte. Apliqué a cada uno de los seis programas del bucle un límite de siete segundos de pared, siete de CPU y 2.000.000.000 bytes de espacio de direcciones.

~~~sh
python3 -B research/statement_checks/lectura32/extraer.py
sha256sum -c research/statement_checks/lectura32/lectura.sha256
TMPDIR="$PWD" python3 -B research/comprobar.py --kit denominadores_intervalos umbral_general_lean divisor_fijo_lean
for f in research/packets/{umbral_general_lean,denominadores_intervalos,divisor_fijo_lean}/verificar.py \
         research/reviews/{lectura_fraccion356,lectura_divisor357,lectura_fijo363}/control.py
do
  for modo in "" "-O"
  do
    python3 -B $modo "$f" || exit 1
    python3 -B $modo "$f" --self-test
    test "$?" -eq 10 || exit 1
  done
done
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El extractor y las dos huellas concuerdan. Los tres recibos y sus tres negativos pasaron. En los seis programas, código 0 y prefijo `CONTROL_OK` en positivo, código 10 y prefijo `VIOLATION:` en negativo. Salidas iguales con y sin `-O` para cada modalidad, sin texto por stderr. En la tanda medida, el máximo fue 2,063 s y 24.620 KiB de memoria residente entre los procesos hijos. El control de este dictamen terminó en 1,311 y 1,669 s en positivo, 0,176 y 0,328 s en negativo. `git diff --check` terminó con código 0. Como los tres archivos nuevos están sin añadir, apliqué también `git diff --no-index --check /dev/null` a cada uno. Ningún diagnóstico de espacios, código 1 por diferencia de contenido. `tools/check_public.py` terminó con código 0 y devolvió `3214 archivos, 540 módulos, 336 lemas y objetivos, 226 investigaciones y 5 reservas. Control local OK.`

Salidas históricas del programa de autor, coincidentes con las transcritas en su §6 inicial.

~~~text
CONTROL_OK [8191, 46549, 4294, 30693, 78] [138, 10579, 48, 48] 1/20000 [8191, 5652, 75, 5577]
VIOLATION: igualdad, corte, extremo, margen, grado
~~~

Para obtener $N(T)$ por esa vía bastan $d+1$ argumentos consecutivos. La diferencia de orden $d+1$ se anula y los coeficientes extremos son unidades, lo que permite avanzar o retroceder indefinidamente sin cambiar el mcd. Las 138 franjas cuentan las vacías con repetición según la pareja de índices. Las 78 pruebas con alguna clase muy poblada no contradicen (3), que elige una mínima. Para $\gamma=3/4+1/10000$, en `FixedTotal` cabe $\eta=1/20000$. La reserva de §3 se limita al índice usado para el ensayo de conjunto inicial vacío.

Mi [control independiente](control.py) obtiene el mcd de los coeficientes de $P_T$ en la base $\binom Xj$. La multiplicación por $X-x$ transforma $\binom Xj$ en $(j-x)\binom Xj+(j+1)\binom X{j+1}$. Los binomiales son enteros sobre todo $\mathbb Z$ y cada coeficiente se recupera mediante la diferencia de orden $j$ evaluada en cero. Por tanto el mcd buscado es exacto. En paralelo, si $T_r=\{(x-r)/p:x\in T,\ x\equiv r\bmod p\}$, evaluar en $r+pz$ da la recursión
$$
 \nu_pN(T)=\min_{0\le r<p}(|T_r|+\nu_pN(T_r)).
$$
Los factores de las demás clases son unidades módulo $p$. Una rama vacía da cero y permite detenerse. Si todas son no vacías, cada rama reduce el tamaño. Por (2), hay igualdad con $m_p$ si y solo si alguna clase mínima deja una elevación libre módulo $p^2$. Esta recursión incluye los primos pequeños.

~~~text
CONTROL_OK 96 [24576, 46549, 4294, 30693, 8379] [156, 16301, 4701, 48, 44] [49140, 5664, 12621, 44] [5160, 1443, 32758] [505503, 980807, 151020, 427420]
VIOLATION: firma, cero, cuadrado, resto, complemento, vacío, izquierdo, derecho, piso, propio, último, desplazado, holgura, cola
~~~

Después de los 96 fragmentos cotejados, los cinco vectores se interpretan así.

1. Se ensayan 24.576 adiciones de una raíz en los subconjuntos de $[1,12]$ para el anexo A. Hay 46.549 contrastes de órdenes en $0\le M\le12$, todos los $T$ y primos $p\le M+2$. Se observan 4.294 desigualdades estrictas, 30.693 casos de $M<p^2$ y 8.379 con $|T|<p^2\le M$.
2. En las mismas longitudes incluyo todas las subfamilias de primos hasta $M$, incluso las discontinuas. Son 156 pares de longitud y familia y 16.301 asignaciones, agrupadas en 4.701 uniones por sus máscaras dentro de cada par. Las dos últimas cifras corresponden al contraste de §3.
3. En seis bandas por longitud positiva, incluidas la vacía y la invertida, hay 49.140 comparaciones por potencias enteras de las cotas logarítmicas y del coste. Para los cuatro pares $(a,t)$ del autor y $(1,3/4)$, 5.664 elecciones dejan más de $tM$ sitios libres. Para cada máscara de unión distinta por caso recorro todos los subconjuntos libres de tamaño exacto. Son 12.621 pruebas de que $N(T)$ divide la parte de $d!$ hasta $M^a$, con 44 para $t=6/7$, tamaño positivo y franja no vacía.
4. En $(n,p)=(12,3),(27,3),(43,5),(75,5)$ tomo $p$ y todos los primos $p<q\le\lfloor n/p\rfloor+1$. Recorro 5.160 asignaciones. En 1.443 hay que descontar el índice final, y la suma de $W$ es 32.758.
5. Se obtienen los dos pisos de §7 y los dos del anexo A. Para contrastar la condición desplazada se usa $163/60<e<8/3+5/96<11/4$, por la suma hasta grado cinco y por la cola desde el término $1/24$ con razón a lo sumo $1/5$.

La negativa detecta catorce alteraciones concretas, incluida la supresión del cuadrado en la firma, tomar el orden de cero, intercambiar $T$ y $S$, perder la distinción de extremos, cobrar la propia fila, omitir un descuento, usar el umbral clásico donde se precisa el desplazado y quitar la ganancia de la cola. Comprueba la causa de cada rechazo. La búsqueda finita no certifica límites ni detecta toda posible alteración de código.

| Salida con salto final | SHA-256 |
| --- | --- |
| Autor inicial, positiva | `6f3f7b8fa437793ac02d970426233923f077b4132fed69d50d05819b12bf579e` |
| Autor inicial, negativa | `e83974484514215677b53f64087cf6f5b31da1c53fc19340846532a7241b6886` |
| Autor corregido, positiva | `3c0262aac1f34cf1f7f7de148b01c280dd66a08e42cda8fe9fc8f7c42e26781a` |
| Autor corregido, negativa | `bd4ec455fe7276d9d594fd7ddcf59d3504b6fcc766d39e9a14331b3cf3b9432a` |
| Lector, positiva | `ee841fa75af9736b1958634dbeed3e84b8d7411218046fd4cf04674b955964c3` |
| Lector, negativa | `bcfb2d16f673e7a6aa2720347bea0ccc620fbfa293f4056d4143f2eedc0a4406` |

**Reproducción suplementaria.** En `c29dc1d` repetí dos veces el bucle para los dos programas de B-363. En las dos tandas de ocho ejecuciones se obtuvieron códigos 0 y 10 según la modalidad, igualdad de stdout con y sin `-O` y stderr vacío bajo los mismos límites. El tiempo máximo observado fue 1,824 s y el consumo residente máximo de los hijos fue 25.644 KiB. Las dos salidas del lector conservan sus huellas. Las nuevas salidas del autor coinciden con el §6 corregido.

~~~text
CONTROL_OK [8191, 46549, 4294, 30693, 78] [138, 10579, 48, 48, 44] 1/20000 [8191, 5652, 75, 5577]
VIOLATION: igualdad, corte, extremo, vacío, margen, grado
~~~

El recibo corresponde al programa corregido y a los 98 bytes íntegros de su salida positiva. Verifiqué también `TMPDIR="$PWD" python3 -B research/comprobar.py --kit divisor_fijo_lean`, que reprodujo la salida exacta y el control adversario. Pasaron `git diff --check` y `python3 tools/check_public.py` con 3.226 archivos, 540 módulos, 336 lemas y objetivos, 227 investigaciones y 4 reservas.

**Primer paso siguiente.** Queda resuelta la objeción histórica de §3. Se conserva el caso discriminante $M=2$ en el control del lector y $M=4$ en la prueba de inversión del autor. La comprobación de Lean y la reproducción en el núcleo corresponden a integración.

Para abordar la premisa abierta, un ensayo preciso es estudiar $M=8^j$, $t=6/7$ y el mínimo de $\log N(T)/(M\log M)$ para el tamaño exacto. Si su límite inferior supera $4/7$, se fija un $\gamma$ intermedio y se repite §5 en esas longitudes. Se obtiene la cota de sitios para todas las elecciones y todo $j$ grande. Con $a=2/3$, $b=1$ y base 8, `powers_iff` de B-356 da $F_{2/3,1}\ge1/7$. El enlace es para la densidad y no exige interpolar `Slice`. Una muestra finita de potencias o una subsucesión arbitraria carecen de esta justificación. La propuesta del autor de usar cofactores pertenece al problema separado B-367. No la doy por resuelta.

## Anexo A. Contrastes de frontera del lector

Son argumentos escritos adicionales. No se atribuyen a las firmas de los nueve módulos.

**Tamaño exacto y tamaño mínimo.** Para $U\subseteq T$ se cumple $N(U)\mid N(T)$ porque $P_U$ divide a $P_T$. Así, en cada $M$, la cota inferior para todo conjunto de tamaño $d$ equivale a la misma cota para todo tamaño al menos $d$, siempre que el lado derecho permanezca fijo. En particular `Slice t γ` implica `Total (1-t) γ` cuando $0<t<1$. Esta última hipótesis empieza en $\lceil tM\rceil$, con posible salto de una unidad. En $M=2,t=3/4$ se tienen divisores 1 para los conjuntos de tamaño uno y 2 para el intervalo. El salto puede cambiar la cota puntual.

Si $x\notin U$, $d=|U|$ y $H=\operatorname{mcm}(1,\ldots,d+1)$, se tiene
$$
 N(U)\mid N(U\cup\{x\})\mid H N(U).
$$
En efecto, para $1\le j\le d+1$ el divisor intermedio divide $jP_U(x+j)$ y por tanto $H P_U(x+j)$. El mcd de esos $d+1$ valores de $P_U$ es $N(U)$. Además $\log H=\sum_{1\le k\le\log_2(d+1)}\theta((d+1)^{1/k})=O(d+1)$ por Chebyshev, pues a partir de $k=2$ el total es $O(\sqrt{d+1}\log(d+1))$. Si hace falta, se añade un punto a cada $U$ de tamaño $\lfloor tM\rfloor$. La pérdida logarítmica es uniforme de orden $O(M)$. Por consiguiente `Total (1-t) γ` implica `Slice t γ'` para todo $\gamma'<\gamma$ y basta también para la mejora estricta si $\gamma>t^2/(e-1)$.

**Una restricción necesaria.** Si `Slice t γ` vale con $0<t<1$, entonces $\gamma\le t^2$. En otro caso elijo $t<a<\min(1,\gamma/t)$. Por `density_of_slice` y `density_le` se tendría $1-t\le F_{a,1}\le1-a$, imposible. La prueba deja un intervalo entre el umbral suficiente $t^2/(e-1)$ y el techo $t^2$.

**Los extremos de los cortes numéricos.** Las desigualdades estrictas en los tipos de §7 son correctas. Al variar $a$ se pueden incluir dos igualdades sin forzar $\gamma=at$ o $\gamma=a$ en los pasos que exigen holgura. En ambos casos $1/(e-1)<60/103<a<1$, $b=1$, $0<c<v_0<s<1$.

* Con $a=33333/50000$, $\delta=1/7$ y $c=359986/10^6$, el método de §7 da $\lfloor 10^{12}R(c)\rfloor=151020$. Para $t=6/7$ basta $\gamma>at=99999/175000$, que permite $\gamma=4/7$.
* Con $a=749999/10^6$, $\delta=10504/100000$ y $c=9/25$, el mismo piso es 427420. En `Total δ γ` basta $\gamma>749999/10^6$, que incluye $\gamma=3/4$.

En cada caso se aplica `density_of_slice` o `density_of_total` al nuevo $a$ y luego `improved`. El margen $R(c)>0$ equivale a $C_*<c$ porque $1-\delta>0$. Estas dos implicaciones son condicionales y no aportan por sí mismas la minoración uniforme del divisor.
