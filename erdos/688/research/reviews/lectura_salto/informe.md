# B-243 · Lectura independiente del precio en el salto

**Dictamen favorable.** No encontré un paso inválido en las cinco declaraciones públicas ni en la deducción matemática del [informe de producción](../../packets/precio_salto/informe.md). Para cada $C>11/4$ fijo hay un umbral común a todos los certificados estrictos y sitios. El resultado incluye $w_i<3/n$ y proporciona la interfaz $w_i\le8/n$. La prueba es eventual. No fija un primer tamaño ni da por sí sola una mejora de $1/e$ para el exponente entero.

Revisión de Codex `lectura_salto` sobre el trabajo de Codex `precio_salto`, 27 de diciembre de 2026 UTC. Reserva `e34fca380878c11c21025a31ad3d6cbb5fd0d59f`, copia `515e0d6286c1e7ca03494dea6a8a7c3370182e7d` en `r20/lectura_salto`, versiones 77/11/129. Sin remoto configurado. La rama local `main` al inicio coincidía con la copia. La reserva y la copia difieren solo en las asignaciones del catálogo.

## 1. Pregunta y alcance de los tipos

Para $n\in\mathbb N$, sean $I=\{1,\ldots,n\}$, $F=\mathrm{Fractional.exponent}(n)$ y $P=\{p\text{ primo}\mid n^F<p\le n\}$. Para cada real fijo $C>11/4$ se busca refutar o justificar la siguiente afirmación.

$$
\begin{gathered}
\exists N\in\mathbb N\ \forall n\in\mathbb N,\ n\ge N\ \Longrightarrow\ \forall w,M:\mathbb N\to\mathbb R,\\
\mathrm{Certificate}(P,I,1,w,M)\ \Longrightarrow\quad
\forall i\in I,\quad w_i<C/n .
\end{gathered}
$$

Mi primer ensayo separó la capacidad al reponer el primo de frontera y la penalización de las dos franjas superiores. Busqué refutar la cuenta omitiendo el coste de reponerlo, confundiendo media y máximo o cambiando un extremo. El criterio de parada era localizar el primer fallo con su parte válida o reconstruir el paso completo y comprobar una mutación falsa.

En [WeightedRows](../../../WeightedRows.lean) la fila $R_{p,a}$ suma $w_i$ sobre los $i\in X$ con $i\bmod p=a$. Una mezcla exige $p>0$, $\mu_{p,a}\ge0$ y $\sum_{0\le a<p}\mu_{p,a}=1$ por módulo. [Feasible y Certificate](../../../Fractional.lean) son condiciones diferentes.

* La factibilidad a nivel uno exige una mezcla con $\sum_p\mu_{p,i\bmod p}\ge1$ para cada $i\in X$. Una elección entera de **una clase por primo** da una mezcla pura por [of_integer](../../../FractionalBand.lean). La implicación inversa falla ya en $n=6$.
* El certificado a nivel uno exige $w_i\ge0$ en $X$, $\sum_Xw_i=1$, $R_{p,a}\le M_p$ para todo $p\in P$ y todo $0\le a<p$, igualdad para algún residuo de cada $p$ y $\sum_PM_p<1$. Quedan libres $w$ fuera de $X$ y $M$ fuera de $P$. La condición `tight` pertenece al tipo aunque el descuento usa solo la mayoración. Si se cuenta con cotas no alcanzadas de suma menor que uno y módulos positivos, basta rebajarlas a los máximos reales sin cambiar $w$. El certificado puede tener coste superior al mínimo entre los pesos.

| Declaración de `Erdos688.JumpPrice` | Dictamen y dominio |
|---|---|
| [mean_le_price](../../../JumpPriceFinite.lean#L15) | Válida para $X,P$ finitos de naturales, $p\in P$, $p>0$ y certificado a nivel uno. Da $1/p\le M_p$. |
| [length_le](../../../JumpPriceFinite.lean#L25) | Válida para todo $n\ge0$ natural y $p>0$ natural. El cociente del lado izquierdo se calcula en naturales antes de pasarlo a reales. |
| [finite_discount](../../../JumpPriceFinite.lean#L44) | Válida con los módulos y las dos familias anidadas del §2. No exige primalidad, $r\le n$, familias no vacías ni optimalidad. |
| [eventually_lt](../../../JumpPrice.lean#L69) | Válida con los cuantificadores anteriores. El certificado corresponde a la banda completa en el supremo estricto. |
| [eventually_le_eight](../../../JumpPrice.lean#L120) | Válida por especialización en $8$ y debilitamiento del signo. Equivale a $nw_i\le8$ para $n>0$. |

## 2. Reconstrucción del descuento finito

En este apartado $P,Q,T$ son conjuntos finitos arbitrarios de naturales. Fijo $r\notin P$, una cobertura fraccionaria de $I$ con $P\cup\{r\}$, un certificado en $P$ y $i\in I$. Se tiene $n>0$ por el sitio elegido y todos los módulos son positivos por la mezcla. Sean $T\subseteq Q\subseteq P$ con $3p>n$ en $Q$ y $2p>n$ en $T$. Escribo $A_p=\lceil n/p\rceil=\lfloor(n+p-1)/p\rfloor$. La división euclídea da $A_p\le n/p+1$ incluso si $p\mid n$, caso en que $A_p=n/p$.

**Capacidad.** Por [class_upper](../../../PrimeBridge.lean#L102), dos sitios de una clase con el mismo cociente $\lfloor(i-1)/p\rfloor$ coinciden, pues tienen también el mismo resto de $i-1$. El cociente está entre $0$ y $A_p-1$. Así [constant_price](../../../GapUniform.lean) acota cada longitud por $A_p$. Sumar la carga de la mezcla sobre $I$ da al menos $n$, y cada módulo aporta una media ponderada de esas longitudes. Esta es la aplicación de [price_cover](../../../WeightedBalance.lean) con pesos constantes uno en `sum_lengths`. El término de $r$ aparece una sola vez por $r\notin P$.

**Dos cotas de un precio.** [exchange](../../../WeightedRows.lean) con función constante uno da $\sum_{a<p} R_{p,a}=1$, pues las clases particionan $I$. Además [single_site](../../../GapPrices.lean) da $w_i\le R_{p,i\bmod p}$ por no negatividad. Luego $M_p\ge\max(1/p,w_i)$. Sumar ambas cotas en el mismo módulo sería incorrecto. En el caso $n=3$ del §5, $M_3=w_1=7/8<1/3+w_1$.

**Identidad de márgenes.** Pongo $D_p=\mathbf1_{p\in Q}(nw_i-2)+\mathbf1_{p\in T}$. Para $p\notin Q$ uso $A_p\le n/p+1$ y $nM_p\ge n/p$. En $Q\setminus T$ uso $A_p\le3$ y en $T$ uso $A_p\le2$, ambas veces con $nM_p\ge nw_i$. Así $nM_p+1-A_p-D_p\ge0$, incluso si $nw_i-2<0$. Reagrupando directamente,

$$
\begin{aligned}
|P|+A_r-|Q|(nw_i-2)-|T|
&=\left(A_r+\sum_{p\in P}A_p-n\right)\\
&\quad+\sum_{p\in P}(nM_p+1-A_p-D_p)\\
&\quad+n\left(1-\sum_{p\in P}M_p\right)>0 .
\end{aligned}
$$

Los dos primeros sumandos son no negativos y el tercero es positivo. Esto prueba (1) del autor sin dividir por ningún cardinal. Con $nw_i\ge8$, en $T$ queda $A_p-nM_p\le-6$, un ahorro de siete frente al techo de una unidad. Con $P=\varnothing$, $n=1$, $r=2$, la clase $1\bmod2$ cubre y el descuento se reduce a $0<1$. Con $n=0$ no existe $i\in I$ ni distribución de masa uno.

## 3. Por qué se puede reponer exactamente un primo

[RealBridge](../../../RealBridge.lean#L25), [Bands](../../../Bands.lean#L17) y [FractionalBand](../../../FractionalBand.lean) conservan $[1,n]$ y el intervalo de primos $(n^c,n]$. El supremo fraccionario se define sobre todos los cortes reales. Para $n>1$ [positive_sup](../../../FractionalCut.lean) lo identifica con el de los cortes positivos, con valor cero en vacío. La factibilidad se conserva al bajar el corte añadiendo distribuciones en los nuevos módulos. El conjunto está acotado por uno. Una cobertura en $c$ permanece al aumentar $c$ un poco, dejando $n^c$ por debajo del siguiente entero $\lfloor n^c\rfloor+1$. Así `below` da $c<F$, incluso si $n^c$ era entero. En sentido inverso, un fallo en $c\ge0$ da $F\le c$ por monotonía y el convenio en vacío. Por tanto se cubre en $0\le c<F$ y se falla en $F$.

Si $F>0$, sea $k=\lceil n^F\rceil-1\ge1$. En $b=\log k/\log n$ se tiene $0\le b<F$ y $n^b=k$. Los enteros mayores que $k$ son al menos $n^F$. Como la cobertura de $b$ no sobrevive a $F$, debe perderse un primo y el único posible es $r=n^F$. Esto da [endpoint_prime](../../../FractionalStep.lean) con $r\le n$, $r\notin P$ y factibilidad en $P\cup\{r\}$. Basta la desigualdad $k\le n^b$ que demuestra `preceding_power`. La hipótesis $F>0$ importa. Para $n=2$, cubrir ambos sitios con el único módulo $2$ exigiría masa uno en cada residuo. Se tiene $F=0$ y $2^F=1$.

La existencia de un certificado es un paso separado. [critical_certificate](../../../DualCut.lean) lo da para todo $n>1$, incluido $F=0$. Rehice el argumento de [B-233](../../packets/dual_lean/informe.md). La imagen de las mezclas del cubo unidad en las coordenadas de carga es compacta y convexa, contiene las elecciones puras y, al fallar la cobertura, es disjunta del ortante cerrado de niveles $\ge1$. La separación estricta en [DualBox](../../../DualBox.lean) tiene coeficientes no negativos porque el ortante permite crecer en cada eje. Su suma es positiva porque el funcional cero no puede separar conjuntos no vacíos. Tras normalizar por esa suma, se pueden maximizar todas las filas a la vez mediante una elección pura, como en [DualRows](../../../DualRows.lean) y [DualPrice](../../../DualPrice.lean). Resulta un coste menor que uno. El tipo universal de B-243 se aplica a **cualquier** certificado, sin tener que elegir el que realiza la separación geométrica.

## 4. Recuento de primos, coste del salto y constante terminal

**Localizar el corte.** Para $0<u<v\le1$ fijos pongo $a=n^u$, $b=n^v$. La suma de $1/p$ en $(a,b]$ es

$$
\frac{\pi(b)}b-\frac{\pi(a)}a+\int_a^b\frac{\pi(t)}{t^2}\,dt .
$$

Las comparaciones de Abel de [Capacity](../../../Capacity.lean#L83) y [MassLower](../../../MassLower.lean#L23) descartan respectivamente el segundo y el primer término por su signo. Por el teorema de los números primos, en todo $t\ge a$ la razón $\pi(t)/(t/\log t)$ está entre $1-\eta$ y $1+\eta$ para $n$ grande en función de $\eta>0$. Los extremos contribuyen $o(1)$ y la integral principal es $\log(v/u)$. Por [Bands](../../../Bands.lean#L38) y [BandLimit](../../../BandLimit.lean), la suma de techos dividida por $n$ tiene el mismo límite, pues el error es a lo sumo $\pi(n)/n$.

En $v=1$, bajo $1/e$ la mezcla uniforme tiene eventualmente carga mayor que uno y sobre $1/e$ falla incluso la capacidad, por [GapUniform](../../../GapUniform.lean). [GapRange](../../../GapRange.lean) aplica esto a $u$ fijo. Comprobé $9/25<1/e$ con los dos primeros términos positivos de la serie usada en [MomentPrimes](../../../MomentPrimes.lean#L47), que dan $\log(25/9)\ge 2(8/17+(8/17)^3/3)=14896/14739>1$. La otra desigualdad, $1/e<3/8$, sigue de $e>8/3$. Así se obtiene simultáneamente $1/3<F\le1/2$ para $n$ grande. En ningún punto se aplicó una convergencia para corte fijo directamente a $F(n)$.

**Extremos.** Desde $n\ge9$ y en ese rango de $F$,

$$
n^{1/3}\le r\le\sqrt n\le n/3,\qquad
T=(n/2,n]\cap\mathbb P\subseteq Q=(n/3,n]\cap\mathbb P\subseteq P .
$$

La comparación $\sqrt n\le n/3$ admite igualdad en $n=9$. Para $k=2,3$ la prueba compara $q>\lfloor n/k\rfloor$ en naturales, exactamente $kq>n$. Si $q=n/2$ es primo, pertenece a $Q\setminus T$ aunque $A_q=2$. Si $q=n/3$ es primo, queda fuera de $Q$ y pertenece a $P$ solo cuando $q>r$. El primo $r$ está excluido siempre. Si $n$ es primo, $q=n$ está en $T$ y $A_n=1$. Cambiar $>$ por $\ge$ en la comparación con el suelo puede añadir módulos de longitud $k+1$ cuando $k\nmid n$.

**Normalización.** Con $d_n=\log n/n>0$, el lema `cost_of_endpoint` usa $1\le n/r$, luego

$$
d_n A_r \le 2\log n/r \le 2\log n/n^{1/3}\longrightarrow0 .
$$

Es el coste de capacidad de una clase restituida. No se asigna a $r$ el valor arbitrario $M_r$ de la función del certificado. En [CenterPrimes](../../../CenterPrimes.lean), para $t>0$ fijo y $tn>1$,

$$
d_n\pi(\lfloor tn\rfloor)=
 t\,\frac{\pi(\lfloor tn\rfloor)}{tn/\log(tn)}
 \left(1-\frac{\log t}{\log(tn)}\right)\longrightarrow t .
$$

El teorema `Nat.isEquivalent_primeCounting` ya incluye el suelo. `Nat.primesLE` cuenta hasta el extremo incluido y `Nat.floor_div_eq_div` identifica los dos suelos con los cocientes naturales. La diferencia de conjuntos de `mem_tail` y la de `free_count` dan $|Q|=\pi(n)-\pi(\lfloor n/3\rfloor)$ y $|T|=\pi(n)-\pi(\lfloor n/2\rfloor)$. [CenterWeights](../../../CenterWeights.lean#L21) y [CenterDistribution](../../../CenterDistribution.lean#L15) fijan esta convención y el factor $d_n$.

**Contradicción.** Si $nw_i\ge C$, (1) y $|P|\le\pi(n)$ obligan a

$$
d_n\bigl(|Q|(C-2)+|T|\bigr)
 < d_n\pi(n)+2\log n/n^{1/3}.
$$

El límite del lado izquierdo menos el del derecho es
$\frac23(C-2)+\frac12-1=(4C-11)/6$. Es positivo para cada $C>11/4$. `count_margin` da eventualmente la desigualdad contraria antes de elegir $w,M,i$. Para $C=3$ el margen es $1/6$ y para $C=8$ es $7/2$. Con solo $Q=T$ se obtendría $(C-1)/2-1$, que exige $C>3$. Equivalentemente, como $d_n|Q|\to2/3>0$ y $d_n|P|\to1$, la cota finita $nw_i<2+(|P|+A_r-|T|)/|Q|$ tiene lado derecho tendente a $11/4$. El tipo probado no permite tomar $C=11/4$ ni sustituir $C$ por una sucesión arbitraria decreciente hacia $11/4$. No afirma optimalidad.

El [§4 de B-240](../../packets/efectivo/informe.md) usa el mismo descuento con $C=3{,}05$ y recuentos efectivos. Recalculé su mayoración $(2-C)0{,}921+0{,}557+(C-2)0{,}372=-389/20000<-0{,}019$. El signo negativo del coeficiente de $\pi(n)$ exige allí una cota inferior. El argumento de B-243 usa límites y no hereda el umbral $\log n\ge1000$.

## 5. Control independiente y refutaciones

El [programa](control.py) usa enteros y fracciones. Para $P\ne\varnothing$ y $\sum_{p\in P}1/p<1$ calculé

$$
u(P)=\min_{\varnothing\ne K\subseteq P}
\frac{1-\sum_{p\in P\setminus K}1/p}{|K|}.
$$

Para todo certificado estricto, $w_i<u(P)$ porque se puede cobrar $w_i$ en $K$ y $1/p$ en su complemento. El control comprueba además $\sum_P\max(u(P),1/p)=1$. Esto permite contrastar (1) para todos los pesos admisibles de cada familia ensayada sin muestrear una rejilla de distribuciones.

Se recorren $1\le n\le30$, $P\subseteq\{1,\ldots,10\}$ y $r$ de ese conjunto fuera de $P$. Se filtra por las dos condiciones necesarias $\sum_P1/p<1$ y $A_r+\sum_P A_p\ge n$, midiendo las longitudes directamente por residuos. Las 35 922 ternas $(n,P,r)$ retenidas pueden incluir casos que no tienen mezcla o certificado. Para $q=|Q|$, $t=|T|$ se prueban todos los tamaños posibles, desde cero hasta $q_{\max}=\#\{p\in P\mid 3p>n\}$ y $t\le\min(q,\#\{p\in P\mid 2p>n\})$. Toda pareja así se realiza eligiendo primero $T$ y completando $Q$. Lo contrasté asignando a cada módulo una de tres etiquetas, fuera de $Q$, en $Q\setminus T$ o en $T$. Al agrupar las 1 332 862 elecciones admisibles por tamaños quedan 271 161 comparaciones. Con $q>0$ basta comprobar $\le$ en $u(P)$ por la estricta desigualdad de los pesos. Hubo 230 igualdades en esa cota, ninguna en un certificado admisible. Con $q=0$ se comprueba directamente $0<|P|+A_r$. Se incluyen $P=\varnothing$, módulos compuestos y módulos mayores que $n$. El control de longitudes incluye $n=0$.

**Saltos certificados en ambos lados.** En estos casos se verifican directamente todas las probabilidades, las cargas por sitio, los máximos por residuo y el déficit para los mismos pesos.

* En $n=3$ se recupera el ejemplo del autor con $(7,1,0)/8$ y el descuento $13/8<3$. Usar el suelo para el primo repuesto daría capacidad total $1+1<3$ pese a la cobertura. Con ambos primos el peso $(1,2,1)/4$ tiene coste exactamente uno y coexiste con la cobertura. Un coste no estricto no certifica el fallo.
* En $n=6$ la mezcla uniforme para $2,3,5$ produce $31/30$. Las 30 elecciones enteras cubren a lo sumo cinco sitios y alguna cubre cinco. Tras retirar el dos, $P=Q=\{3,5\}$ y $T=\{5\}$. El peso uniforme cuesta $2/3$. Usé además $(9,6,5,0,0,0)/20$, de coste $9/10$, por tanto no óptimo. En $i=1$ ambos máximos son $9/20$. El descuento da $12/5<5$. El ensayo `--self-test` omite $A_2=3$ y exige falsamente $12/5<2$.
* Para $n=23$ reconstruí la [mezcla de B-233](../../statement_checks/lectura27/contraste.md) con $r=3$. La suma recíproca antes del salto es menor que uno y la carga común de la mezcla es $74394429/74364290>1$. El sitio 23 tiene residuo cero módulo 23 y recibe $13/460$ en ese módulo. Tras retirar el 3 el peso uniforme cuesta $19/23$.
* Para cada tamaño de la tabla, la mezcla uniforme desde el primo 5 incluido da carga mayor que uno y el peso uniforme tras excluirlo cuesta menos que uno. Así $r=5$ en seis saltos reales con $5^2\le n<5^3$. La columna de longitudes muestra cómo cambia la capacidad justo después de la igualdad.

| Primo | Tamaños en orden | Pertenencia en orden | $A_q$ | Coste tras retirar el 5 |
|---|---|---|---|---|
| $q=37$ | $110,111,112$ | $Q\setminus T,\ P\setminus Q,\ P\setminus Q$ | $3,3,4$ | $(n-8)/n$ |
| $q=59$ | $117,118,119$ | $T,\ Q\setminus T,\ Q\setminus T$ | $2,2,3$ | $(n-7)/n$ |

También se cotejan los dos recuentos para $9\le n\le500$ y las inclusiones y costes en 1 476 pares $(n,r)$ con $r$ primo y $r^2\le n<r^3$. Esta prueba aritmética permite $r=3,n=9$ en la frontera y no presupone que todo par se realice como salto.

## 6. Uso en el problema y siguiente ensayo

La cota anterior [cap_by_size](../../../GapPrices.lean) daba $|P|w_i<1$. Como $|P|=\pi(n)-\pi(r)\sim n/\log n$ por $r\le\sqrt n$, la condición $b|P|\ge1$ de [weight_cap](../../../GapFinite.lean) falla eventualmente para $b=8/n$ y en general para $b=C/n$ con $C$ fijo. El paso correcto es entregar directamente la cota al argumento `hu` de [finite_shift](../../../GapShift.lean) o [Mix.critical](../../../MixFinite.lean) con el mismo certificado y las demás hipótesis intactas. En [MixTransfer](../../../MixTransfer.lean) las dos variantes cuantitativas piden literalmente $8/n$.

Comprobé además el uso en B-248 de la revisión Git `eed5cc51c843b11d9dd5711255b9347c842e8cf6` mediante `git show`. `Mobile.prepared` obtiene `hcert` para la banda completa por `critical_certificate` y usa `he hcert` con `he` procedente de `eventually_le_eight`. `MobileHoles` y `MobileTrim` entregan juntos el certificado y su cota. Allí el número llamado $P$ en el informe corresponde a mi $r$. Este cotejo se limita a la interfaz. B-243 por sí sola no prueba una cota para las ternas, una pérdida de huecos al bajar el corte ni ninguna de las dos partes del problema 688.

**Ensayo adicional del revisor, separado del dictamen y sin formalizar.** Para conservar el extremo $C=11/4$ con los mismos insumos analíticos, se puede añadir a (1), a la izquierda, $|R|/2$ para $R=(n/4,2n/7]\cap\mathbb P$. En efecto, eventualmente $r\le\sqrt n\le n/4$, luego $R\subseteq P\setminus Q$. En este tramo $A_p\le4$ y $nM_p\ge n/p\ge7/2$, así que cada margen de fila del §2 es al menos $1/2$. El recuento fijo da $d_n|R|\to1/28$, con margen adicional $1/56$. Bastaría $C>305/112$. El control ensaya el descuento reforzado en 24 007 comparaciones con $R$ no vacío, tomando los módulos de $P$ del tramo indicado. El siguiente paso concreto sería separar este caso en la suma de `finite_discount` y añadir los dos recuentos en `count_margin`. El interés de este ensayo es reducir el trabajo de formalización. No lo atribuyo a B-243.

**Relación con resultados anteriores.** El [§5.1 de B-228](../../packets/brecha_entera/informe.md) ya obtiene en (20) una cota menor para minimizadores con el perfil adicional de B-106. Si se admiten (3) y (18) de ese trabajo, el paso se extiende a todo certificado estricto. En efecto, llamando $V$ al coste óptimo en el salto y $S=\sum_P1/p$, el exceso satisface

$$
\sum_{p\in P}(M_p-1/p)<1-S=(1-V)+(V-S)\le(J+o(1))/\log n .
$$

Aquí (3) da $1-V=o(1/\log n)$ y (18) controla el segundo sumando con $J=0{,}14923041$. Se puede entonces repetir la suma de (20) sobre $p>\theta n$ con $\theta=30303/50000$ y $nw_i$ en lugar de la concentración del minimizador. Esta comparación es condicional a esos antecedentes. El dictamen de B-243 no los necesita.

## 7. Correspondencia de fuentes y controles

Lectura completa de los dos módulos y del informe de B-243, de las siete fuentes de la ficha y de las demostraciones locales usadas arriba. Contrasté los relevos y las lecturas de [B-233](../../statement_checks/lectura27/contraste.md), [B-236](../../statement_checks/lectura27b/contraste.md) y [B-240](../lectura_efectivo/informe.md). Para B-228, B-242, B-248 y los antecedentes ajenos a las deducciones anteriores, la lectura fue parcial. El ensayo de la mitad alta procede de la ficha del orquestador y el descuento en dos tramos de Codex `efectivo`. La formalización y el umbral $11/4$ son de Codex `precio_salto`.

Comprobé las tres fuentes de la entrega frente a `75e1e06d29c550457be8a7699ba1e7103eaa7bd6` y las doce entradas de la tabla del autor. Coinciden los SHA-256 de las fuentes y evidencias de B-233, B-236, B-240 y B-243. Son 66 archivos distintos en la copia de producción `e3185e7e8f7abae14e83b37783eaa5243cb3858a` y 71 en la de revisión, por la entrega de B-243 y los dos archivos del dictamen de B-240. El SHA-256 de las 71 líneas `hash`, dos espacios, ruta y salto de línea LF ordenadas por ruta es `a81fc00bca5e5a2aa4c302d43186ff33b215fd3176284420d889a842c8007105`. En `main` a `65887fe05434129649ba25cf3044ffbf969fe65b` (79/11/137) seguían intactas la ficha, la asignación y las fuentes de B-243.

| Fuente | SHA-256 |
|---|---|
| `JumpPriceFinite.lean` | `c630a7ca269a6fe6e75c6edcc111c7149ebc7c9d2c72a0e3470af8442f81f07a` |
| `JumpPrice.lean` | `ec7eca6eaaab7f14bcacd82ea7c5d5d3db7f29dcbb8bc7bb02ee4341a45b0c94` |
| `research/packets/precio_salto/informe.md` | `cdd172fc0ecc3e7abcd2cf15d5095a93f04a69c530fee898463759dd64ba16d7` |
| `DualCut.lean` | `a530e0d8b8c7fcb81b8fa8af2991b6677247731a22b9469a3821a38563630b57` |
| `GapPrices.lean` | `a7bc4b9550f2472de02001146e9ab18368cc20a50dead7e5221fa71239a43df5` |
| `FractionalBand.lean` | `50456dbcd856c05cbdf8073b2ff4a2eeebe0f1efacfcac3b85719d78f393ef57` |
| `FractionalStep.lean` | `30bfe83c263013b595a18a50db41acba70dbec4947342d2210a6becd9a64066d` |
| `GapRange.lean` | `ff3d29b268888d516ee7425fe7de49238e4d10430c941075971ad50b66e31208` |
| `BandLimit.lean` | `7d2f39e4ac4f54baca65244894dd1adf42fb5f8616b5029b6d3f5aa7b3969557` |
| `research/packets/efectivo/informe.md` | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| `CenterPrimes.lean` | `85c7f4edb8daa208ca93031e41eff56572165652e17e772ae7b527f3021336c0` |
| `GapUniform.lean` | `1088cc4b02f81fce0a82998d2c9728487393f3201769db506afdb47e44e1a253` |
| `Mathlib/NumberTheory/LSeries/WeakPNT.lean` | `bd640757904ef7308aec299b7f54f145f51d23b35d5226c200063a108767da1f` |
| `research/reviews/lectura_salto/control.py` | `c7edae47d22c0e100a381dc67b5c6be2a2bf17f49ce20506c29d1aeaad90e5f4` |

El `lean-toolchain` fija Lean 4.36.0. El árbol local de Mathlib consultado en lectura coincide con `lake-manifest.json`, revisión `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Verifiqué la formulación y deducción de `Nat.isEquivalent_primeCounting` en `WeakPNT.lean` y los pasos utilizados de recuento, suelo, sumación de Abel y `isLittleO_log_rpow_atTop`. La lectura de Mathlib es parcial. No he reauditado la vía analítica hasta Wiener–Ikehara. Las cinco consultas `#print axioms` están en las fuentes. Los resultados del compilador y las listas de axiomas referidos por el autor son evidencia de producción. **No ejecuté Lean** en esta revisión de tipos y prueba escrita. La reproducción formal integrada queda a cargo del orquestador.

Con Python 3.12.14 ejecuté desde la raíz

```sh
python3 -B research/statement_checks/lectura27/extraer.py
python3 -B research/statement_checks/lectura27b/extraer.py
sed -n '70,94p' research/packets/precio_salto/informe.md | python3 -B
python3 -B research/packets/efectivo/verificar.py
python3 -B research/packets/efectivo/verificar.py --self-test
python3 -B research/reviews/lectura_salto/control.py
python3 -B research/reviews/lectura_salto/control.py --self-test
python3 -B -O research/reviews/lectura_salto/control.py
python3 -B -O research/reviews/lectura_salto/control.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_salto/control.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
```

Los extractores confirmaron tipos, premisas y manifiestos. El intento directo de `sha256sum --check` desde la raíz no resolvía `tipos.txt` relativo a su carpeta. Los extractores lo comprueban en la ubicación correcta. El fragmento del autor dio `357 2418 16` sin optimización. Su uso de `assert` no se traslada al control independiente. El verificador B-240 reprodujo 96 intervalos, 264 casos, 65 840 traslados y 257 pruebas de dos centros. La supresión de la diagonal falló en $n=6$ con código 10.

Las dos salidas del control independiente, con códigos 0 y 10 respectivamente, fueron idénticas con y sin optimización, también desde `docs/` con ruta absoluta. Pasó asimismo la función `run` de `scripts/test_reviews.py` para ambos modos de prueba.

```text
CONTROL_OK familias 35922 descuentos 271161 igualdades 230 refuerzos 24007 extremos 1476 etiquetadas 1332862
VIOLATION: descuento en n = 6 r = 2 i = 1 12/5 >= 2
```

La inspección estricta del programa dio cero errores y cero avisos. Pasaron `git diff --check` y el control local con 2 347 archivos, 454 módulos, 241 lemas y objetivos, 106 investigaciones y ocho reservas. Para cada archivo nuevo ejecuté además `git diff --no-index --check /dev/null RUTA`, sin diagnósticos y con código 1 por diferencia. El cálculo finito contrasta la aritmética. La prueba general se basa en los argumentos de los §§2–4.
