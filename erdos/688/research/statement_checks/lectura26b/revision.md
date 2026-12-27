# Informe B-226 · Fase 2 (revisión matemática con código e informes)

**Alcance.** Lectura de los ocho módulos `UpperWitness*.lean`, los tipos completos, las firmas auxiliares (`premisas.txt`), los informes B-226 y B-222, el dictamen `lectura_pares`, el alcance de B-222 y `verificar.py` de B-226. No ejecuté nada; no verifiqué compilación, huellas ni versiones (competencia del orquestador). Reconstruí a mano todas las pruebas Lean de los ocho módulos y los pasos de papel que se invocan.

## 1. Correspondencia de los teoremas con el informe

El informe B-226 declara 47 teoremas en `Erdos688.Witness` repartidos en ocho módulos. Contando las declaraciones `theorem` de las fuentes: Deal 9, Pairs 4, Price 8, Gain 5, Finite 6, Bands 7, Limit 5, Numbers 3 = **47**. Coincide, y cada `#print axioms` listado sigue el orden de las declaraciones. Los nombres citados en el informe (`exists_full_deal`, `simultaneous`, `restrict_deal`, `progression_price`, `saving_mono`, `shifted_cut`, `estimate_of_totals`, `eventual_holes`, `eventual_pairs`, `nested_pairs`) existen con el enunciado que el texto les atribuye.

La traducción del §«Criterio finito» es fiel: $H_T=$`holes`, $V=$`finalHoles`, $E_p(T)=$`fiber (covered …)`, $N_0=$`unused`, $S_T=$`positive`, $B_T=$`gain`, $b_T=$`saving + m·lost`. Las tres desigualdades del informe son exactamente las cláusulas 2, 3 y 4 de `simultaneous`, con `full_gain` entregando $b_T+N_0\le B_T+|V|$ (el informe la escribe $|V|+B_T\ge b_T+N_0$: equivalente). La «variante con omisiones» es `finite_gain`, con término $|H_T\cap F|$, correcto.

Las filas de la tabla numérica corresponden a `ProfileA`/`ProfileB` con los seis parámetros $(\beta,m,b,c,d,r)$ y se usan así: $b$ es el `D` de `Estimate`, $c$ el de `eventual_holes`, $(d,r)$ los de `eventual_pairs`. Verifiqué las instancias en `numerical_holes`/`numerical_pairs`: los `by norm_num` corresponden a $c<b_{\text{límite}}+D$ con $b_{\text{límite}}=\beta-1/2$ y a $d+\delta<D$, $rb<d$. Aritmética (exacta, decimal):

- A: $0{,}5+0{,}0372820244>0{,}53728$; $0{,}42+0{,}0372820244>0{,}45728$. B: $0{,}25+0{,}0035738426>0{,}25357$. ✔
- `eventual_pairs` A: $0{,}03728+0{,}000002=0{,}037282<0{,}0372820244$ ✔ (margen $2{,}44\cdot10^{-8}$); $0{,}0887\cdot0{,}42=0{,}037254<0{,}03728$ ✔.
- B: $0{,}00357+0{,}000002=0{,}003572<0{,}0035738426$ ✔; $0{,}0142\cdot0{,}25=0{,}00355<0{,}00357$ ✔.
- `fraction` con $r=0{,}0745$, $b=1/2$, $d=0{,}03728$: $0{,}03725<0{,}03728$ ✔.

Los márgenes son estrechos pero reales; coinciden con los que declara `lectura_pares` §6. El término $e\xi A$ de `estimate_of_totals` se anula con $\xi=0$ y es consistente con (2)–(3) de B-222.

## 2. La aplicación escrita de B-222

B-222 prueba en papel (a) $|H_T|\ge w(H_T)\ge w(I)-\sum_P C_\beta+|T|+mW^-_T$ y (b) la cota por fibras. En Lean, (a) se descompone en dos piezas distintas y la correspondencia es exacta:

- `price_weight` demuestra $\sum_I w+m\cdot\text{lost}\le\sum_R M+\sum_{\text{missed}}w$ vía `sum_price` con la mezcla `single a` (masa 1 en la clase elegida) y `repeat_cost`, $v+m(d-1)\le vd+[d=0]v$. Reconstruí `repeat_cost`: para $d=0$ da $v+m\cdot0\le 0+v$ ✔ (resta natural $0-1=0$); para $d\ge1$, $v+md\le v(d+1)$ ⇔ $md\le vd$ ✔ con $m\le v$. Correcto.
- `before`/`before_card` instancian $R=P\setminus T$ y absorben $|T|$ por definición de `saving`. Correcto.

La parte **analítica** de B-222 —valor de $\sum_P C_\beta(p/n)$, $D_\beta(f)$, el barrido racional, $M_f(t)=M(p)$ vía `progression_price`— **no está formalizada** y queda como hipótesis: es exactamente el contenido de `Estimate`/`ProfileA`/`ProfileB`. El informe lo dice sin ambigüedad («quedan como entradas externas los precios de esas progresiones, la estimación de las dos sumas y los datos de los perfiles»; «no se formaliza aquí el barrido racional»). Esa delimitación es correcta y no la objeto.

Un punto que merece precisión: `progression_price` traduce «máximo sobre progresiones contenidas en $[1,n]$» a «cota de cada fila». Reconstruí la prueba: toma el mínimo de la clase no vacía, parametriza $S=\{i+jp\}_{j\le k}$ con $k=\lfloor (n-i)/p\rfloor$, e invoca `h i hb k`. La hipótesis `h₀ : 0 ≤ M p` cubre la clase vacía. Correcto y es la pieza que conecta $M_f(p/n)$ de papel con `Prices.cap`. Pero conviene subrayar que $M_f$ de B-222 es el máximo **continuo** sobre progresiones de paso $t=p/n$ en $[0,1]$, mientras `h` exige la cota sobre progresiones **discretas** $i,\dots,i+kp$ con $w(i)=f(i/n)$; el paso de una a otra (mayoración del discreto por el continuo) es el argumento de §2 de B-222 y no está en Lean. No es error: es una entrada de papel más.

## 3. Objeciones de las lecturas ciegas: resolución

- **`simultaneous` truncado** (objeción 4.1 de fase 1): resuelta. El enunciado completo aparece y la prueba es la composición esperada: `exists_matching` fuera del `∀T`, luego `restrict_deal hu hf ht`, `before_card`, `full_gain`, `gain_le_card`, `positive_pair`. Verifiqué el `rw [← add_assoc]` que reconcilia `(T.card + b)` con la forma `T.card + saving + m*lost` de `before_card`. ✔
- **Alias `missing`/`missed` y `range' 1 n` vs `Icc 1 n`** (4.3): resuelta dentro de `price_weight`, que demuestra `hi : (List.range' 1 n).toFinset = Icc 1 n` por `ext`+`omega` y la usa para reescribir `lost`. El lema de identificación existe, inline. ✔
- **Resta natural en `lost`** (4.2): confirmo que **fortalece** el miembro izquierdo y que `repeat_cost` lo soporta. No hay error de signo. La objeción nominal («"lost" sugiere balance con signo») es terminológica.
- **La simultaneidad es débil** (lectura suplementaria): coincido. `simultaneous` no es más fuerte que la conjunción de sus siete auxiliares, porque `x` sale de `exists_matching` aplicado a $U$ y `doubles_restrict` garantiza que la fibra restringida *es* la global. Lo relevante no es la fuerza lógica sino que **el mismo $f$ y el mismo $x$** sirven para los dos $T$ de la tabla; eso es justamente lo que B-222 necesita para no sumar las dos cuotas y lo que `numerical_pairs` entrega (un único `x` existencial antes de las dos `Demand`). La objeción no afecta al uso.
- **`apart` redundante**: es efectivamente demostrable (la prueba lo hace a partir de que $f$ es función), pero su presencia en la estructura es necesaria porque `Matching` se usa como hipótesis en `eventual_pairs`, donde el `x` llega del exterior. Inofensivo y justificado.
- **Falta de puente a `Erdos688Prop`**: se mantiene. Ningún teorema de los ocho módulos menciona `Erdos688Prop` ni `epsilonFunction`. `RealBridge` solo conecta con `Blueprint.TargetII`.
- **`ProfileA`/`ProfileB` no realizados**: se mantiene. Nada en el código construye $w,M$ que satisfagan `Estimate`. El informe lo reconoce y `estimate_of_totals` es el puente previsto, también condicional.

## 4. Puntos que examiné en detalle

**De cobertura libre al reparto.** `exists_deal` usa `h : finalHoles ⊆ F` para garantizar que todo $i\in H_U\setminus F$ es `Hit P a i`, elige testigo con `choose!`, y luego `witness_mem` fuerza $p\in U$. La implicación clave «un hueco de $H_T$ cubierto por $p\in P$ tiene $p\in T$» es `witness_mem`, correcta por contradicción. `restrict_deal` la reutiliza con `hu : U ⊆ P`. Esto reproduce exactamente el paso del §2 de B-222 que `lectura_pares` ilustra como **no reversible** con el contraejemplo $n=13$; la dirección usada es la válida. ✔

**Coste sobrante (desperdicio).** `lost` aparece siempre multiplicado por $m\ge0$ y siempre **en el lado favorable**: en `eventual_holes` y `eventual_pairs` se descarta con `mul_nonneg hp.nonneg (Nat.cast_nonneg _)`. Es decir, el término se conserva en `before`/`full_gain`/`simultaneous` (como afirma el alcance de B-222) pero no se explota numéricamente. Coherente, no es pérdida.

**Errores permitidos.** $\delta$ en `eventual_pairs` es $|V|\cdot\text{normFactor}\le\delta$, con $\delta=2\cdot10^{-6}$ en los teoremas numéricos. Confirmo que esto es más débil que $V=o(Q)$ y más fuerte que $V=O(Q)$ sin constante, tal como dicen B-222 y el informe. La afirmación de B-226 de que «toda sucesión con $|V|=o(Q)$ satisface eventualmente esta condición» es correcta; y que $|V|=o(n)$ no basta, también.

**Anidamiento (`nested_pairs`).** Reconstruí la prueba. De $p\in\text{window}(3/4)$ sale $4p\le3n$ vía `location` y `div_le_iff₀`; con $p>n/2$ y $x_p+p\le n$ se obtiene $x_p\le n-p<n/2$. Caso $n\le 8x_p$: entonces $8x_p\le 4n\le 7n$, aplica el peso central a $x_p$ ($0{,}9016248$) y el global a $x_p+p$ ($0{,}1297514$); suma $1{,}0313762>1$ ✔. Caso $8x_p<n$: entonces $8(x_p+p)<n+6n=7n$ y $8(x_p+p)>8p>4n\ge n$, aplica el central a $x_p+p$ ✔. Las hipótesis `ha`/`hc` son exactamente los dos mínimos de A y coinciden con los valores que `verificar.py` comprueba sobre la tabla `PROF` (mínimo global $1297514$, mínimo en $[12500,50000]$ igual a $9016248$, suma $>10^7$). El informe afirma que $\beta=3/4$ es el valor necesario; concuerdo: con $\beta>3/4$ la desigualdad $8(x_p+p)\le 7n$ falla. Correspondencia con §6 de `lectura_pares`: fiel.

**Alcance de `nested_pairs`.** Es puramente estructural (inclusión de conjuntos), **no** se usa en `numerical_pairs`. Por tanto el enunciado «la segunda cuenta puede estar incluida en la primera» queda como lema disponible, no integrado en el paquete numérico. El informe lo presenta así («sin imponerles todavía el umbral de B»), lo cual es exacto.

**`saving_mono` y la cota $0{,}53728$.** Requiere $M(p)\ge1$ en $U\setminus T$; `numerical_holes` lo recibe como hipótesis `he`, no lo prueba. El informe remite al cálculo de borde de B-222 ($\max=0{,}9944996$, más la opción de un punto de peso uno), que es papel. Correcto como condicional; la dependencia está declarada.

**`extend_estimate`.** Verifiqué que la parte `prices` se obtiene porque $\text{allowed}\setminus\text{freePrimes}\subseteq\text{allowed}\setminus\text{window}$, y la parte `margin` por `saving_mono` con `free_allowed` dando $\text{freePrimes}\subseteq\text{allowed}$. Correcto.

**`free_count`.** `numerical_holes` y `numerical_pairs` invocan `free_count` (límite $\text{normFactor}\cdot|\text{freePrimes}|\to1/2$). **No aparece en los tipos completos, ni en `premisas.txt`, ni se demuestra en los ocho módulos.** Es presumiblemente `Center.prime_cumulative` con $t=1$ bajo otro nombre, o un lema de `CenterDistribution`. Como no figura en ninguna fuente entregada, **no puedo verificar que exista ni su enunciado**; lo señalo como laguna de la entrega (no necesariamente del código). Es el único hueco que encontré en la cadena de dependencias.

**Casos degenerados.** Confirmo lo observado en fase 1: `cut` con $n\le1$, `band` con exponente negativo, `epsilonFunction 1 = 0`. Todos los resultados relevantes viven bajo `∀ᶠ n in atTop` con `eventually_gt_atTop 1`, así que no afectan.

## 5. Veredicto

**Acepto** los 47 teoremas tal como están enunciados, en su lectura matemática: no encontré ningún paso inválido en las pruebas reconstruidas, ninguna hipótesis ausente, ni discrepancia entre el informe B-226 y el código. La correspondencia con B-222 es fiel y las delimitaciones que el informe declara son las correctas. **No procede refutación.**

Reparto del alcance:

- **Demostrado en Lean** (condicionalmente, a reserva de la compilación que lleva el orquestador): toda la combinatoria del reparto, la geometría de pares, la desigualdad de precios, la ganancia, `simultaneous`, los lemas de bandas y límites, y las implicaciones `ProfileA ∧ ProfileB ⟹` tabla numérica, incluido `nested_pairs`.
- **Demostrado en el texto matemático** (B-222 + `lectura_pares`): el valor de $D_\beta(f)$, el barrido racional, el paso de $M_f$ continuo a las filas discretas, el teorema de los números primos con resto, el borde $0{,}9944996$ que da $M_A(p)=1$ fuera de la ventana A, y los límites de densidad.
- **Abierto**: la realización de `ProfileA`/`ProfileB` como instancias de `Estimate` en Lean; el puente a `Erdos688Prop`/`epsilonFunction`; y, sobre todo, la conversión de `Demand` en una imposibilidad. Esto último no es un defecto de este encargo: B-222 ya declara que no se prueba imposibilidad alguna.

**Precisiones.** (i) El margen $2{,}44\cdot10^{-8}$ en A y el relativo $\approx10^{-4}$ en la cláusula del $7{,}45\,\%$ son correctos pero no dejan holgura para reajustar decimales de los perfiles: cualquier cambio exige rehacer los `norm_num`. (ii) `nested_pairs` no está conectado a `numerical_pairs`; si se pretende el anidamiento numérico, falta ese ensamblaje. (iii) Conviene que la entrega incluya el enunciado de `free_count`. (iv) El resultado vive en $\varepsilon=1/e$ exacto: la maquinaria de $\xi$ está formalizada pero no explotada.

**Primer paso siguiente.** Formalizar `free_count` explícitamente o documentarlo, y después componer `nested_pairs` con `numerical_pairs` para obtener la versión anidada de la tabla sin duplicar cuotas.
