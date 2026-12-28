# B-369 · Dictamen sobre la criba de tuplas y el límite superior

**Favorable a los §§1–6 y a las fórmulas (1)–(6) del [informe de autor](../../packets/tuplas_lean/informe.md), dentro de sus hipótesis.** Las 14 definiciones y las 45 declaraciones de teoremas de los diez módulos reproducen el argumento. Para $E=\limsup_n\varepsilon_n$ se obtiene
$$
\mathsf{DiameterFloor}(0.99)
\ \Longrightarrow\ \mathsf{Upper}(1.02)
\ \Longrightarrow\ E\le \exp\big(-1-\log(375/368)/1021\big)
<0.367873<1/e .
$$
La segunda implicación usa la [transferencia de B-356](../../../RowFractionCut.lean). **Ambas premisas sobre tuplas siguen abiertas.** La criba para extraer las tuplas se demuestra en la entrega. La cota general sigue en $1/e$ y no se decide ninguna de las dos preguntas del #688. El anexo A recoge una deducción adicional del lector sobre tuplas disjuntas con omisiones comunes. Queda fuera del dictamen de los diez módulos.

## 1. Identidad y fases

Lector independiente de Codex `lectura_tuplas369`, lote 299, 28 de diciembre de 2026 UTC. Base `be20a66ab66ea16c50349e5035fbf3e2af875b8a`, rama `r20/lectura_tuplas369`, HEAD `bbe485813afb09658460a864f03d5e50b0216b85`, versiones de estado, prioridad y catálogo **173/16/364**. Clave `b71e9c58ee9510f515f9bab8ee8e94ba06e28af5ff05e48b343ae3b8844f117d`. De la base al HEAD solo cambia la reserva en el catálogo. Sin remoto configurado.

Autor de Codex `tuplas_lean`, lote 282, base `e14be0d5f659826c8cf14ba55e3c81ed70f05ceb`, copia `3b66c143cfb2fb90f07b13f2d4bfadf7cc9a8291`, versiones **164/15/347**. La integración `f42def9488f87769415f5e55c13e406fb634dd91` incorpora el informe, verificador, fuentes y recortes. Las únicas nuevas fuentes Lean respecto de esa base son los diez `Tuple*.lean`. Verifiqué los 12 archivos de la [ficha B-369](../../../docs/research/priority-state.json) y los 12 del relevo de autor por sus huellas. En el contraste con `main` local `2478043331936492ce670b915b9bae49d3883e12`, versiones **174/16/365**, se conservan las fuentes, los recortes, el registro de los diez módulos y las declaraciones de las herramientas de auditoría.

La fase ciega usó como entradas matemáticas solo [tipos](../../statement_checks/lectura33/tipos.txt) y [premisas](../../statement_checks/lectura33/premisas.txt). Sellé la [lectura previa](../../statement_checks/lectura33/lectura.md) antes de consultar la ficha, las fuentes y el informe. La conservo íntegra, incluidas las barras inversas duplicadas en su notación matemática. Las fórmulas de este dictamen se escriben con la notación habitual. En la segunda fase consulté el protocolo y las hojas comunes, el [estado](../../../docs/STATE.md), el [obstáculo](../../../docs/research/bottleneck-brief.md), la reserva, el relevo, el diario y los intentos pertinentes. Mi criterio fue aislar una inferencia inválida o reconstruir el paso desde una asignación arbitraria hasta el límite superior.

| Entrada | SHA-256 |
| --- | --- |
| `research/statement_checks/lectura33/tipos.txt` | `43d266b8e902f782f80f5bc4bb432fad598d086dc56699c126fe5daf91c4e89b` |
| `research/statement_checks/lectura33/premisas.txt` | `c82b05616692f793755312643dd3933131933b15994bd0d1ea6559d6820444dc` |
| `research/statement_checks/lectura33/lectura.md` | `51b5f9639b82c382e6c0f0e4586551aa85a0ed8433f33913d42b0aaf2c198709` |
| `research/statement_checks/lectura33/extraer.py` | `1b4474d136a871f4d3e9d947018071cde9fe6c0c352ea5613b772c018346922a` |
| `research/statement_checks/lectura33/fuentes.sha256` | `cfc2eaa3ba99d0fa98874ce69be352342db1c8792fa8b8e449a732dca58ba055` |
| `research/statement_checks/lectura33/premisas.sha256` | `6724bb3620f67fedbdfb40d694cbf28ef1e44175ad09f99f0c93c272586bf935` |
| `research/statement_checks/lectura33/lectura.sha256` | `aac2c5fe5eee860c77bb633e523f02f1c1b00482c679ab5ba07d5be3c6157935` |
| `research/packets/tuplas_lean/informe.md` | `89f4b2a164486b47b12b1fbac17529c5484d8c6c666f80f5eed0cb9431865d1a` |
| `research/packets/tuplas_lean/verificar.py` | `a530660bf59f1dcc051933946f1cc916d561dcafd416f6ee26003ef6da4236ba` |
| `research/packets/tuplas_lean/gate0_receipt.json` | `54afcf0b77e308947e6ba9f73d9e97859eb67f7ba7ad8aa70165967472a18405` |
| `research/lean/10-tuplas.log` | `0e9bd2edfcefaddcbd1af3c73492c7e72a2413ba7d813c8d2c4084afc0aa221a` |
| `research/reviews/lectura_tuplas369/control.py` | `93ab9267884a201b0f394c6166d12725737d3ab328d2f0d40587177dcf2bc27f` |

| Módulo en `Erdos688.Tuple` | Definiciones | Teoremas | SHA-256 |
| --- | ---: | ---: | --- |
| [TupleSieve](../../../TupleSieve.lean) | 5 | 5 | `1bcd062842e23e8b487feaead6ac7cb5579a4a49d45be2ff921010067e3b3d5c` |
| [TupleQuadratic](../../../TupleQuadratic.lean) | 4 | 6 | `1bf2f7ab5aad0340cb2fbf6f32f6f2a8f6f52a4dd9fc588e53d1c8f629cdfe5a` |
| [TupleMoments](../../../TupleMoments.lean) | 0 | 4 | `0c9326d904a7fa6a3afa3a87e6bb9744c5bc2ab896fdb42a727d5db3c99d5555` |
| [TupleBlocks](../../../TupleBlocks.lean) | 2 | 6 | `54bccc06e8d6fc86790887329cc2b8a40a0a93e80bab775c1fe102cc7bafd1cd` |
| [TupleWindow](../../../TupleWindow.lean) | 0 | 3 | `88d47da2fce95dc473fca5a1fff4826232121f913fc15b9498cc896874eafd3f` |
| [TupleStep](../../../TupleStep.lean) | 1 | 5 | `f7cb5345a3e0681b114f15b8e6c8ef5e9c866f91d81f485d561ef8dda6dcc92a` |
| [TupleShift](../../../TupleShift.lean) | 1 | 5 | `cebda21a455a35343fcea960c177a6a48933f388b14085db790333c3dd7a301e` |
| [TupleTransfer](../../../TupleTransfer.lean) | 0 | 4 | `984bce93964a327dc0323a5a2697246993fe0cac7d267ed18928985189470d70` |
| [TupleDiameter](../../../TupleDiameter.lean) | 1 | 2 | `623cffe41ef8c6c22dd08f3f1a6d492ca84dd471c87a8a650ffa71fe9773f577` |
| [TupleGap](../../../TupleGap.lean) | 0 | 5 | `38db39440098a89b26518787feb722f4595e5e26f34cb38130227a7940d04090` |

Ejecuté el extractor en modo de comprobación. Su corte por el primer ` :=` y la primera línea en blanco sería frágil en otras fuentes, al igual que asignar el primer espacio de nombres a todo un módulo. El [control independiente](control.py) localiza cada declaración en su fuente, coteja el espacio de nombres precedente, el cuerpo de cada definición y el comienzo de cada prueba. Las 32 definiciones de la lectura previa se dividen en 14 propias y 18 de contexto. Las seis premisas son teoremas previos. Los manifiestos cubren 23 archivos Lean distintos. No hay un parámetro de sección omitido que altere estos tipos. Verifiqué las dos aperturas de `Erdos688` en `Overlap` y las dos acepciones de `Admissible` y de `hits`.

Los 45 teoremas se corresponden uno a uno con `#print axioms`, `auditar.py`, `research/lean/compuerta.sh` y las líneas del [registro](../../lean/10-tuplas.log) con `[propext, Classical.choice, Quot.sound]`. Los diez módulos figuran en `lakefile.toml` y en las diez líneas de reproducción. Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` son las versiones fijadas. El cierre local de importaciones de `TupleGap` incluye 167 archivos. El SHA-256 de las líneas de `sha256sum` ordenadas por ruta relativa es `b7b2f9c6b41ee26ea650625b09d70773da3955d1fd19507c0d49501c78541105`.

Leí las diez fuentes completas y las pruebas de las seis premisas, incluido el recorrido de `RowFraction.limit` que se reconstruye en §5. El historial, otros antecedentes y los restantes módulos transitivos tuvieron lectura parcial. El [informe de B-367, §§1–2](../../packets/primos_cofactores/informe.md) aporta motivación y convenciones sobre #1204. La prueba de B-369 no necesita sus integrales de Dickman, el trabajo externo de Ke Yu ni la discusión condicional de [B-368, §7](../../packets/cocientes_simultaneos/informe.md). No reaudité las demostraciones internas de Mathlib, no consulté servicios externos y **no ejecuté Lean, Lake ni el núcleo**. La compilación conjunta y la decisión de integración corresponden a otra comprobación.

## 2. Qué se está acotando

El [enunciado local](../../../README.md#1-qué-hay-que-demostrar), [RealBridge](../../../RealBridge.lean) y la [comparación archivada con Formal Conjectures](../../statement_checks/parte-II.md) concuerdan. En `Erdos688Prop` hay una sola función de residuos, antes de cuantificar las posiciones de $[1,n]$. El primo puede depender de la posición, satisface $n^c<p\le n$ y se compara por congruencia. Para $n>1$ una cobertura con algún exponente real permite usar todos los primos y también un exponente positivo pequeño con $n^c<2$. El supremo sobre reales coincide con el de los exponentes positivos y vale cero en el vacío. Si se cubre en $c$, se puede aumentar ligeramente $c$ sin pasar del siguiente entero superior a $n^c$. Por ejemplo, en $n=3$ el 2 cubre los impares y el 3 puede cubrir el 2. En $c=\log 2/\log 3$ se excluye el 2 y ya no hay cobertura. No se toma un máximo. El archivo [de antecedentes](../../prior_work/688.md) registra el fallo de acceso a la página original. El cotejo aquí se limita a las referencias locales.

Uso $I_M=[1,M]\cap\mathbb Z$. En `Tuple.Admissible` falta al menos un residuo, que puede variar con el primo, para **cada** primo. Para $p>|A|$ basta la cardinalidad. Un conjunto de enteros se puede trasladar a los naturales preservando cardinalidad, diámetro y clases ausentes trasladadas. Para $k\ge1$ exigir la desigualdad en todo intervalo $[a,b]$ que contenga a $A$ equivale a exigirla en sus extremos mínimo y máximo. La diferencia se calcula en reales y en $I_M$ es a lo sumo $M-1$. El paso eventual descarta $k=0$. La conjetura de diámetro $A(k)\sim k\log k$ de #1204 bastaría y es más fuerte que la premisa de diámetro. La de cardinal es una desigualdad eventual exacta. Una cota de límite superior igual a $1.02$ para el máximo normalizado daría en general solo $1.02+o(1)$, insuficiente para invocar literalmente `Upper (102/100)`.

## 3. Reconstrucción de (2)–(5)

Pongo $L=\log M$, $Y=M^{1/25}$, $P=\{p\le Y:p\text{ primo}\}$ y $S\subseteq P$. Para $0\le x\le M$, $t\ge1$ enteros, uso $m_S,V_S,r_S$ y $B(t,S)$ del autor. Si $p\in P\setminus S$ y $S'=S\cup\{p\}$, el cociente $k=(x+M+h)/t$ es único para $t>0$. En $B(t,S')$ se separan los casos $p\nmid k$ y $p\mid k$. El primero pertenece a $B(t,S)$ y el segundo a $B(tp,S')$. Recíprocamente, multiplicar el segundo cociente por $p$ solo añade a lo sumo el factor primo $p$ a la lista permitida. Hay igualdad de cardinales en este dominio. `split_block` solo usa la desigualdad suficiente. No se necesita $p\nmid t$. Con $M=2^{25},x=0,h=M,t=p=2$ los cocientes $2^{25}$ y $2^{24}$ muestran por qué conservar $p$ en la segunda rama es esencial para la partición exacta.

Escribiendo $d=\log p/(p-1)$, el incremento de $X=\log t+m_S$ es $d$ en la izquierda de (3) y $pd$ en la rama $tp$. Ambas reciben $pd^2$ adicional en $V$. La igualdad de los términos cuadráticos, con $Z=X-L/25$, es
$$
 p[(Z+d)^2+V+pd^2]=(p-1)(Z^2+V)+(Z+pd)^2+V+pd^2.
$$
Los términos constantes y lineales también coinciden. El segundo factor de (3) sale de $p(1-1/p)=p-1$. Al sumar las dos cotas (4), con pesos $p-1$ y 1, queda en las dos cardinalidades el mismo coeficiente $tL^3p\,r_{S'}\ge0$. Así se deduce (4) para $(t,S')$ dividiendo por $p>0$.

Para $X=2L/5+z$ con $z\ge0$, el polinomio vale
$$
 Q=-16L^2/625-(173/25)Lz-11z^2-11V\le0
$$
cuando $L,V\ge0$. Como $m_S\ge0$, esto cierra $\log t\ge 2L/5$. En la inducción exterior sobre $S$ se conserva la afirmación para todo $t$. En la interior se baja $\max(M-t,0)$ solo si $t<M$. En $t=M$ ya se usa el signo. Mi primer control exigía descenso aun en ese caso base. El caso $p=2,t=M$ lo refutó y la versión final lo comprueba por separado.

Para $S=\varnothing$ y $\log t<2L/5$ se tiene $W=M/t>M^{3/5}$ y $a=(x+M)/t\in[W,2W]$. Los pisos conservan exactamente $(a,a+W]$. El mapa $p\mapsto tp-x-M$ es inyectivo en los primos de esa ventana y toma valores enteros de 1 a $M$. Cada primo excede $M^{3/5}$. En $M=8,x=3,t=1$ se cuentan 13, 17 y 19, excluyendo 11. Las dos premisas `primeCounting_ratio_lower` y `primeCounting_ratio_upper` en [MassLower](../../../MassLower.lean) y [Capacity](../../../Capacity.lean) salen de `Nat.isEquivalent_primeCounting` dividiendo por el factor positivo $X/\log X$ para $X>1$. Con coeficientes fijos $0.9999$ y $1.0001$, se pueden tomar **ambos** umbrales sobre $W$. De $\log W\ge30000$ y $\log 3\le2$ se deduce $0.9998\log(a+W)\le0.9999\log W$. La diferencia de contadores es al menos
$$
 \frac{0.9998(a+W)-1.0001a}{\log W}
 \ge0.9992\,W/\log W>0.999\,W/\log W .
$$
El umbral para $M^{3/5}$ es independiente de $x,t$. Para convertir la cuenta se usa primero el mayorante no negativo $L^2+L\log t$ de la barrera vacía. Multiplicarlo por $\log W$ da $L^3-L(\log t)^2\le L^3$. Esto evita multiplicar una desigualdad por una barrera de signo desconocido. Las dos inducciones anteriores conservan el umbral.

Para evaluar la barrera, [PrimeMassFactorial](../../../PrimeMassFactorial.lean) acota el resto por 2 al sumar desde $j=2$ hasta $\lfloor Y\rfloor$ la desigualdad
$$
 \frac{\log j}{j(j-1)}\le
 \frac{\log(j-1)+2}{j-1}-\frac{\log j+2}{j}.
$$
Tras multiplicar por $j(j-1)$ basta $j\log(j/(j-1))\le2$. Los sumandos son no negativos, así que se puede restringir a los primos. Para $N=\lfloor Y\rfloor\ge1$, Legendre da $N/p-1\le\nu_p(N!)\le N/(p-1)$. Aplicando a $\log(N!)$ las cotas $N(\log(N+1)-1)$ y $N\log N$, junto al resto anterior y $\vartheta(N)\le N\log4$, se obtiene
$$
 \log(N+1)-3\le\sum_{p\le N}\frac{\log p}{p}\le\log N+\log4.
$$
Así [PrimeMass](../../../PrimeMass.lean) cubre el error absoluto 3 para $Y$ real, incluida la suma vacía. La media suma a la cantidad central el resto entre 0 y 2, por lo que $L/25-3\le m_P\le L/25+5$. Para la varianza, $p\log p/(p-1)=\log p+\log p/(p-1)\le L/25+1$. Multiplicar por $\log p/(p-1)\ge0$ y sumar da $V_P\le (L/25+1)m_P$.

Como contraste independiente, escribo $m_P=L/25-3+w$, $0\le w\le8$. Se obtiene
$$
 q(1,P)\ge \frac{639}{625}L^2-\frac{53}{25}L-66
       + w\big(14L/25+55-11w\big).
$$
El último término es no negativo para $L\ge100000$. La diferencia entre $0.999$ por los tres primeros términos y $1.021L^2$ tiene coeficiente principal $59/156250$, valor y derivada positivos en $100000$. El autor usa una minoración algo más conservadora y su control confirma el margen. Aplicar (4) en $t=1,S=P$ y cancelar $L^2>0$ da (2). El umbral para usar el teorema de los números primos sigue siendo eventual.

## 4. De la traslación al diámetro

Para cada $R\subseteq I_M$ la suma de $|B(1,P)|$ sobre $x\in R$ es la suma de los cardinales de `Tuple.hits` sobre $h\in I_M$. Aplicar (2) antes de promediar en $h$ permite escoger, para ese $R$, un **mismo** desplazamiento $h$ para todos sus elementos, con
$$
 X=\{x\in R:p\nmid x+M+h\text{ para todo primo }Y<p\le M^{3/5}\},
 \qquad r_P L|X|\ge1.021|R|.
$$
También sirve para $R=\varnothing$, pues $M\ge1$. Para los primos intermedios falta el resto $((M+h)(p-1))\bmod p$. Para los de $P$ se quita sucesivamente una clase de tamaño a lo sumo la media del conjunto **actual**. `keep_one` obtiene una clase así, sin exigir que sea la única ni la mínima exacta. `keep` conserva las omisiones porque se pasa a subconjuntos, y garantiza $|A|\ge r_P|X|$. Esta es (6), con omisión hasta $M^{3/5}$ para cualquier $R$.

Ahora sí se toma $R=I_M\setminus\mathrm{sites}(3/5,1,M,z)$. Cada primo $M^{3/5}<p\le M$ aporta su clase ausente $z(p)\bmod p$, incluso si $p=M$. Para $p>M$ falta 0. [Bands.mem_band](../../../Bands.lean) traduce sin holgura la comparación estricta por abajo y débil por arriba al intervalo de los pisos. La inclusión $A\subseteq R$ está en la prueba de `Tuple.transfer` mediante `sift`. Su conclusión pública solo guarda $A\subseteq I_M$, la admisibilidad y el tamaño. Usar `sift` sobre $I_M$ sin las clases altas no daría admisibilidad total. En particular, el factor $1.021$ en tal aplicación no contradice el supuesto $1.02$ para tuplas completas.

Si $s$ es el número de sitios ocupados, la hipótesis `Upper` da $1021(M-s)\le1000|A|L\le1020M$. De aquí $s\ge M/1021$ con un umbral común a toda $z$, es decir, `Uniform (3/5) 1 (1/1021)`. Si el tope de cardinal fuese $1.021$ la comparación solo exigiría $s\ge0$. Si se supiera únicamente que el límite superior del máximo normalizado es $\le1.02$, la misma cuenta con $1.02+\eta$ daría $s/M\ge(0.001-\eta)/1.021$ eventualmente para cada $\eta>0$. Tomando el mínimo antes del límite inferior y haciendo $\eta\downarrow0$, bastaría `limit_of_liminf` de B-356 para recuperar (1). Esta variante escrita no identifica la premisa de `strict_of_upper` con un límite superior.

Por último, una violación del tope eventual con $k=|A|$ exigiría $kL>1.02M$. Para todo $K$ fijo, eventualmente $k\ge K$ y $\log k\ge L-\log L\ge0.999L$ por $\log L=o(L)$. Se puede usar a la vez el umbral de diámetro y la cota logarítmica de `large_card`. Daría $M-1\ge0.99k\log k>1.0087902M$, imposible. La negación de `DiameterFloor` afirma violaciones estrictas para $k$ arbitrariamente grandes. Esto explica los cuantificadores de `short_tuples`, incluida la igualdad $E=0.367873$.

## 5. Premisa de B-356 y valor de la cota

Reconstruí los §§1–2 del [informe de B-356](../../packets/umbral_general_lean/informe.md), [su alcance](../../packets/umbral_general_lean/alcance.md) y el paso por los cuatro módulos `RowFractionBands`, `RowFractionRows`, `RowFractionLoss`, `RowFractionCut`. Se usa $a=3/5$, $b=1$, $u=46/125$, $v=3/8=a/(1+a)$ y $\delta=1/1021$. En [RowFractionBands](../../../RowFractionBands.lean) la imagen de los cardinales de sitios es no vacía, tiene mínimo en los naturales y ese mínimo dividido por $M>0$ está entre 0 y 1. `Uniform` implica que su límite inferior es al menos $\delta$. En sentido inverso basta cada $0<d<\delta$, con umbral que depende de $d$.

En el problema original fijo un corte $0<c\le u$, una asignación $z$ y la familia $P_c$ de los primos en $(n^c,n]$. Para un primo $n^u<p\le n^v$ se toma $M=\lfloor n/p\rfloor+1$ y $r=1+((z(p)+p-1)\bmod p)$. Entonces
$$
 n^{1-v}\le n/p<M\le n,\qquad
 p\le n^v\le(n^{1-v})^a\le M^a .
$$
En particular, $M$ tiende a infinito uniformemente en la fila. El extremo inferior estricto de la banda local obliga a $p<q\le M\le n$. La clase de $q$ en índices es $1+(z(q)-r)p^{-1}\pmod q$ por coprimalidad. [Outside.residue_surj](../../../OutsideResidue.lean) justifica esa elección. En [RowFractionRows](../../../RowFractionRows.lean) la imagen $r+p(i-1)$ es inyectiva y está en $[1,n]$ para $1\le i<M$. Solo se arriesga el último índice de **toda** la unión. Por ejemplo, con $n=19,p=3$, $M=7$, restos cero y $q=7$ local, $i=7$ se enviaría a 21. Aquí $p$ pertenece a la banda y $q=M$ se admite.

En cada posición con $D$ aciertos de $P_c$ se cobran las filas salvo la de mayor primo. El número de cobros es $(D-1)_+$, incluso para $D=0$ o una coincidencia triple. Sumando en la misma asignación se obtiene la pérdida $W$. Por [RowFractionLoss](../../../RowFractionLoss.lean) y [Sync.band_inside](../../../OverlapLimit.lean),
$$
 \frac Wn\ge d\sum_{n^u<p\le n^v}\frac1p-\frac{\#\{p:n^u<p\le n^v\}}{n}.
$$
El lado derecho tiende a $d\log(v/u)$. [BandLimit](../../../BandLimit.lean) usa sumación de Abel y las dos cotas de recuento en ambos extremos. Las contribuciones de borde son $o(1)$ y la integral de $1/(t\log t)$ da $\log(v/u)$. Redondear cada $n/p$ hacia arriba en $P_c$ cuesta a lo sumo $\pi(n)=o(n)$ en total. Así la capacidad nominal dividida por $n$ tiende a $-\log c$ para cada $c$ fijo.

Por [Redundancy.lost_le](../../../BandLoss.lean), $n+W\le\sum_{p\in P_c}\lceil n/p\rceil+\#\text{huecos}$. Sale de la doble cuenta de incidencias y el máximo de una clase en [PrimeBridge](../../../PrimeBridge.lean). Para $C=\exp(-1-\delta\log(v/u))<c\le u$ se elige $d<\delta$ tan próximo que $1+d\log(v/u)+\log c>0$. Quedan huecos para toda elección, incompatible con [MenuBound.missing_empty](../../../MenuLoss.lean). Por `sup_le_of_no_cover`, $\varepsilon_n\le c$ eventualmente. La cota inferior cero de `sup_nonneg` permite pasar al límite superior y elegir $c\downarrow C$. No se intercambian límites con las elecciones ni se requiere uniformidad en $c$ de la aproximación de capacidad.

Finalmente $1/e<u<v$ y $v/u=375/368$. Además de comprobar los dos redondeos de `TupleGap`, encierro $e$ entre $s=\sum_{j=0}^{10}1/j!$ y $s+1/(10\cdot10!)$ por serie geométrica. Para $d=\log(375/368)/1021$ uso $1-1/x\le\log x\le x-1$ y $1+d\le e^d\le1/(1-d)$. El resultado independiente es
$$
 0.367872 < \frac{40577868000}{110304136253}
 \le C\le \frac{694688400000}{1888393359541}
 <0.367873<1/e .
$$
Bajar la cifra final en una millonésima ya no se justificaría por este valor de $C$.

## 6. Reproducción y alcance de los controles

Ejecuté desde la raíz con Python 3.12.14 el cotejo de huellas, la comprobación del extractor sin regenerar y el control estático del paquete. El último informó de cero errores y cero avisos para el verificador y el recibo, sin manifiesto de constantes.

~~~sh
sha256sum --check research/statement_checks/lectura33/lectura.sha256
python3 -B research/statement_checks/lectura33/extraer.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/tuplas_lean --strict-warnings
git diff --check
python3 -B tools/check_public.py
~~~

El control público de esta copia dio «3305 archivos, 550 módulos, 345 lemas y objetivos, 235 investigaciones y 5 reservas. Control local OK.». El cotejo de espacios pasó también sobre los tres archivos nuevos por separado.

Para cada archivo del siguiente bucle comprobé las cuatro ejecuciones con límite de 7 segundos y 2 000 000 000 bytes por proceso. Las parejas dieron salidas idénticas byte a byte, sin mensajes de error. Preciso el «respectivamente» del §6 de autor. Los códigos 0 y 10 corresponden al modo ordinario y al adversario, con y sin optimización en ambos casos.

~~~sh
for f in research/packets/tuplas_lean/verificar.py \
         research/packets/primos_cofactores/verificar.py \
         research/packets/umbral_general_lean/verificar.py \
         research/reviews/lectura_tuplas369/control.py
do
  python3 -B "$f" || exit 1
  python3 -B -O "$f" || exit 1
  rc=0
  python3 -B "$f" --self-test || rc=$?
  test "$rc" -eq 10 || exit 1
  rc=0
  python3 -B -O "$f" --self-test || rc=$?
  test "$rc" -eq 10 || exit 1
done
~~~

El verificador de autor reproduce 63 ventanas, 360 particiones, 60 comparaciones de traslaciones y 540 casos algebraicos. Sus nueve mutaciones se detectaron. El ensayo de particiones amplía la elección de primos pequeños hasta $M^{3/5}$ para evitar casos vacíos. Es válido para la identidad de conjuntos. Esta ampliación no se usa para la estimación de momentos. Reproduje también los controles indicados en la ficha para B-367 y B-356. Sus huellas respectivas son `5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11` y `2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221`.

El control propio compara las declaraciones sin importar el extractor. Tras sustituir $y=(p-1)d$, la identidad algebraica tiene grados parciales a lo sumo $2,2,1,2,3$ en $L,X,V,d,p$. La malla de 216 valores racionales cubre esos grados por interpolación. Hay 275 pasos con $M=p^{25}$, incluidos los factores repetidos, y 11 203 ventanas con $1\le M\le60$ y $a\ge M^{3/5}$. Para $1\le M\le11$ se recorren 567 asignaciones altas y 12 142 combinaciones de subconjuntos y divisiones auxiliares de la parte baja. Se comprueba el traslado, la omisión heredada y el producto conservado. En $(n,p)=(19,3),(75,5)$ se enumeran 5110 asignaciones sobre la fila y sus socios locales, con 1427 pérdidas del último índice y 2494 incidencias de posición y asignación con al menos tres aciertos. La última prueba incluye el producto armónico hasta 256 y los márgenes del anexo. Ningún ejemplo finito decide la hipótesis asintótica.

~~~text
CONTROL_OK 14/18/45/6 216 (275, 11203) (12142, 567) (5110, 1427, 2494) ('40577868000/110304136253', '694688400000/1888393359541', '42737/50000000', '47/50000')
VIOLATION: firma, varianza, margen, ventana, potencias, extremo, banda, residuo, poda, último, pares, densidad, diámetro, decimal, retiradas, producto
~~~

Las 16 alteraciones se inyectan por separado y se exige el diagnóstico previsto en cada una. Los SHA-256 de las salidas ordinaria y adversaria son `516b60072a0624c3f687560583340b5c1e438d987d9c08b90d441923570e8b28` y `bc15e7b6db4dc34e9bdf35a38f30ee84e3af9bd2fce4a62cf18ea7772ce7395f`.

## Anexo A. Tuplas disjuntas con las mismas omisiones por encima de un umbral

Esta es una **consecuencia escrita del lector**, sin formalización ni segunda revisión. Si $E\ge0.367873$, para tamaños $M$ arbitrariamente grandes se puede elegir una asignación $z=z_M$ con
$$
 |R|>(1020/1021)M,\qquad
 R=I_M\setminus\mathrm{sites}(3/5,1,M,z).
$$
En efecto, `Uniform (3/5) 1 (1/1021)` ya contradice esa cota de $E$ por §5. Para cada uno de esos $M$ suficientemente grande sea $k=\lceil1.015M/L\rceil$. Entonces $0.99k\log k>M$ por `large_card` y $0.99\cdot0.999\cdot1.015>1$. Extraeré tuplas de **exactamente** $k$ sitios, todas de diámetro menor que $0.99k\log k$.

1. **Mismas clases altas.** Sobre cualquier subconjunto restante $R'\subseteq R$, `sift` da un subconjunto admisible de tamaño al menos $1.021|R'|/L$ porque las omisiones altas se heredan de $R$. Antes de retirar $\lfloor L/250\rfloor$ tuplas disjuntas de $k$ sitios, siempre se conserva
$$
 1.021|R'|/M>1.020-1.021\cdot1.015/250-o(1)
 =1.015+42737/50000000-o(1).
$$
Como $kL/M=1.015+o(1)$, se puede recortar cada tupla a $k$ y continuar. Los traslados intermedios pueden cambiar.

2. **Un traslado para todas las tuplas.** Fijo $h$ y $X$ como en §4. Así $r_PL|X|>1.020M$. Elimino clases mínimas en orden decreciente de los primos de $P$. Para cada $2\le T\le Y$ llamo $X_T$ al conjunto tras eliminar las clases de $T<p\le Y$ y $r_T=\prod_{p\le T}(1-1/p)$. Queda
$$
 r_T L|X_T|\ge r_P L|X|>1.020M.
$$
Toda parte de $X_T$ comparte las clases ausentes elegidas para **todos** los primos $p>T$, incluidas $-M-h$ en el tramo intermedio y $z(p)$ en el alto. El producto finito de las series geométricas de esos primos da $1/r_T\ge\sum_{j\le T}1/j\ge\log T$, pues todo $j\le T$ tiene sus factores primos entre los permitidos. Si se han quitado $j<\lfloor(\log T)/250\rfloor$ tuplas disjuntas de tamaño $k$ y queda $B$, se tiene
$$
 \frac{r_TL|B|}{M}>1.020-\frac{r_TLjk}{M}
 \ge 1.020-\frac{Lk}{250M}
 =1.015+47/50000-o(1).
$$
Aplicar `keep` a $B$ con los primos hasta $T$ permite sacar otra tupla admisible de $k$ sitios. Así se obtienen $\lfloor(\log T)/250\rfloor$ tuplas con esas omisiones comunes. Los conjuntos $X_T$ pueden fijarse en una sola cadena, pero las tuplas extraídas pueden variar con $T$. En particular, tomando $T=\log M$ el número de tuplas tiende a infinito. Para $T=Y$ se consiguen $\lfloor L/6250\rfloor$.

El argumento no asegura que la **unión** de las tuplas omita una clase en cada primo pequeño. Por eso no basta sumar sus cardinales para contradecir un tope de criba. El siguiente ensayo sería estimar cuántos de los restos omitidos en $p\le T$ pueden compartir esos conjuntos disjuntos sin reducir $k$. Se debe conservar el mismo $h$ y distinguir la intersección de las listas de clases ausentes de la suma de sus tamaños. Los trabajos sobre cocientes [B-372](../../packets/cocientes_sin_excepciones/alcance.md) y [B-374](../../packets/divisores_completos/alcance.md) imponen simultaneidad en otros grupos. Esta observación por sí sola tampoco excluye el caso límite.
