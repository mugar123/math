# Informe B-226 · Fase 1 (lectura ciega de tipos)

**Alcance.** Solo `research/statement_checks/lectura26b/tipos.txt` (huella declarada `2adb10c5…903a`). No dispongo de las demostraciones ni del texto del argumento; todo lo que sigue es reconstrucción semántica a partir de firmas, más comprobaciones aritméticas hechas a mano sobre las constantes. No ejecuté nada ni consulté el repositorio.

## 1. Diccionario reconstruido

- `degree S a m` = número de primos `p ∈ S` con `a p ≡ m (mod p)`; `Hit P g i` es `degree > 0` (así lo afirma `no_hit`). `missed X P g` son los elementos de `X` no cubiertos.
- `holes n P T a` = elementos de `[1,n]` no cubiertos usando **solo** `P \ T`; `finalHoles` = no cubiertos por `P` entero; `covered n P T a = holes \ finalHoles` = los que *únicamente* `T` puede cubrir. `final_subset`, `holes_mono` y `witness_mem` formalizan esa lectura: `T` es el conjunto *reservado*, no el usado.
- `freePrimes n` = primos en `(⌊n/2⌋, n]`. Como `2p > n` para ellos, cada clase residual corta `[1,n]` en ≤2 puntos: eso es exactamente `fiber_card ≤ 2`, y de ahí `doubles`, `pair_shape` (`S = {i, i+p}`) y `Matching`.
- `Dealt D T a f`: `f` elige, para cada `i ∈ D`, un primo `f i ∈ T` que **ya** cubre `i` con la `a` dada. Es una *selección de testigos*, no una reasignación de clases; conviene subrayarlo porque "deal" sugiere libertad que la definición no concede.
- `Prices n R w M m`: pesos `m ≤ w i ≤ 1` en `[1,n]`, `m ≥ 0`, y `M p` acota el peso de **cualquier** clase mod `p` dentro de `[1,n]` (`row ≤ M p` para todo `r ∈ range p`, que basta porque `x % p < p`). `saving n P T w M = ∑w − (∑_{P\T} M + |T|)`.
- `cut n ξ = e^{-1} + ξ/log n`, `allowed ξ n = band n (cut n ξ) 1` = primos en `(⌊n^{cut}⌋, n]`, es decir `(e^ξ n^{1/e}, n]` por `shifted_cut`. `window β n` = primos libres con `p ≤ βn`. `normFactor n = log n / n`: todo se normaliza por `n/log n`, como pide el procedimiento.
- `Erdos688Prop n ε`: `∃ a, ∀ m ∈ [1,n], ∃ p primo, n^ε < p ≤ n ∧ a p ≡ m [MOD p]`. El orden de cuantificadores es el correcto (`a` primero, `p` depende de `m`) y "una clase por primo" queda bien capturado por `a : ℕ → ℕ`.

## 2. Qué dicen exactamente los enunciados finales

- **UpperWitnessDeal/Pairs**: resultados estructurales sin hipótesis analíticas. `exists_deal` necesita `finalHoles ⊆ F`; `restrict_deal` necesita `U ⊆ P` (imprescindible para aplicar `witness_mem`). `doubles_restrict` da igualdad de fibras al restringir, apoyado en la cota 2.
- **UpperWitnessPrice**: `price_weight` es el lema central: `∑_{[1,n]} w + m·lost ≤ ∑_{p∈R} M p + ∑_{missed} w`. `before` y `before_card` lo instancian con `R = P\T`, dando `|T| + saving + m·lost ≤ |holes|`. Todo con `a` universalmente cuantificada: las cotas son **uniformes en la asignación**, que es lo que exige un resultado de tipo cota superior.
- **UpperWitnessGain**: `dealt_weight` (`∑_D w + |unused| ≤ |T| + gain`) no requiere signo de `w`; `gain_le_card` y `positive_double` sí requieren `w ≤ 1`, `D ⊆ [1,n]` y `T ⊆ freePrimes` (de ahí `score ≤ 2`).
- **UpperWitnessFinite**: `full_gain` combina lo anterior: `saving + m·lost + |unused| ≤ gain + |finalHoles|`. Encaja sin fisuras con `before_card` y `dealt_weight`.
- **UpperWitnessBands**: `window_limit` (para `β ∈ [1/2,1]`) da `normFactor·|window β n| → β − 1/2`, que es el PNT aplicado a `(n/2, βn]`; `saving_mono` requiere `M p ≥ 1` fuera de `T`.
- **UpperWitnessLimit**: `Estimate ξ T w M m D` significa "eventualmente hay precios válidos" **y** `liminf normFactor·saving ≥ D` (formulación `∀ d < D`, robusta y correcta). `eventual_holes` concluye `∀ a, c < normFactor·|holes|` para `c < b + D`, donde `b = lim normFactor·|T n|`. `eventual_pairs` concluye una `Demand` bajo las hipótesis `d + δ < D` y `r·b < d`, suponiendo además `normFactor·|finalHoles| ≤ δ`.
- **UpperWitnessNumbers**: `numerical_holes` y `numerical_pairs` son **condicionales**: suponen `ProfileA wA MA` y `ProfileB wB MB`, que a su vez son instancias de `Estimate` con constantes fijas. No se afirma que tales `wA, MA, wB, MB` existan.

## 3. Coherencia aritmética de las constantes (a mano)

Con `b = β − 1/2`: para `freePrimes` (β=1), `b + D_A = 0,5 + 0,0372820244 = 0,5372820244 > 0,53728`; para `window 0,92`, `0,42 + D_A = 0,4572820244 > 0,45728`; para `window 0,75`, `0,25 + D_B = 0,2535738426 > 0,25357`. Las tres cotas de `numerical_holes` son consistentes y estrictas.

En `numerical_pairs`: `d + δ = 0,03728 + 0,000002 = 0,037282 < 0,0372820244` (margen ≈ 2,4·10⁻⁸, extremadamente justo) y `r·b = 0,0887·0,42 = 0,037254 < 0,03728`. Para B: `0,003572 < 0,0035738426` y `0,0142·0,25 = 0,00355 < 0,00357`. La última cláusula exige `0,0745·|freePrimes| < 0,0887·|window 0,92|`, que asintóticamente es `0,0745 < 0,0887·0,84 = 0,074508`: margen relativo ≈ 10⁻⁴. **Riesgo real de frontera**: estas desigualdades solo sobreviven "eventualmente" y cualquier reajuste decimal de los perfiles las rompe.

`nested_pairs` sí lo pude verificar conceptualmente: si `p ∈ window 0,75` y la fibra es `{i, i+p}` con `i+p ≤ n`, entonces `i ≤ n − p < n/2`; si `i ≥ n/8` el peso pesado se aplica a `i`, y si `i < n/8` entonces `i+p < n/8 + 3n/4 = 7n/8`, luego se aplica a `i+p`. En ambos casos `w ≥ 0,9016248` más `w ≥ 0,1297514` supera 1. La cota `β = 3/4` es exactamente la necesaria; con `β` mayor el lema falla.

## 4. Extremos, truncamientos y alias

1. **`simultaneous` está truncado**: el enunciado termina en `let D` y no hay conclusión. No es revisable; puede ser recorte del extracto o declaración incompleta. Es el único punto donde no puedo ni reconstruir la intención.
2. **Resta natural en `lost`**: `∑ (degree − 1)` es truncada, de modo que los `m` no cubiertos aportan 0 en vez de −1. Esto **fortalece** `price_weight` (el miembro izquierdo crece) y es coherente con el término `∑_{missed} w` a la derecha, pero el nombre "lost" sugiere un balance con signo que no es.
3. **Alias `missing` / `missed`**: coinciden solo vía `no_hit`, y además `lost`/`missing` usan `(List.range' 1 n).toFinset` mientras `holes` usa `Icc 1 n`. Son extensionalmente iguales, pero `price_weight` mezcla ambos dominios; conviene confirmar que existe el lema de identificación.
4. **Casos degenerados**: `cut n ξ` con `n ≤ 1` usa `log n = 0` (división por cero → `cut = e^{-1}`); `band` con exponente negativo colapsa por `⌊·⌋₊ = 0`; `nominal` usa división natural y da 0 si `p = 0`; `epsilonFunction 1 = sSup ∅ = 0` por convención, porque `Erdos688Prop 1 ε` es falsa (no hay primo `≤ 1`). Ninguna de estas convenciones invalida el argumento asintótico, pero impide leer `epsilonFunction` como "ínfimo real" sin `n` grande.
5. **`sSup` sin monotonía**: nada en los tipos afirma que `{ε | Erdos688Prop n ε}` sea un intervalo ni acotado superiormente; para `n ≥ 2` lo está (si `ε ≥ 1` no hay `p`), pero el hecho no aparece declarado.
6. **`apart` en `Matching`** parece redundante: al coincidir con las fibras de una función, la disjunción es automática. Inofensivo.
7. **`Mixture`, `load`, `cumulative`, `interval`, `nominal`, `band`** no son usados por ningún teorema del extracto: módulos `Energy`, `BandLoss`, `Bands`, `WeightedRows/Limit`, `Center*` aparecen **sin teoremas**. Puede ser recorte del extracto o código muerto.
8. **ξ = 0 en ambos perfiles**: toda la maquinaria del desplazamiento `ξ` no se explota numéricamente; el resultado vive exactamente en `ε = 1/e`.

## 5. Conclusiones que **no** se deducen de los tipos

- **No hay puente**. Ningún enunciado relaciona `holes`, `finalHoles` o `Demand` con `Erdos688Prop` o `epsilonFunction`. `RealBridge` solo declara definiciones. Por tanto, de este extracto no se sigue ninguna cota sobre el problema 688.
- **No hay contradicción final**. `numerical_pairs` produce una `Demand` bajo la hipótesis `normFactor·|finalHoles| ≤ 2·10⁻⁶`; falta el paso que convierta esa `Demand` (demasiados primos con pares pesados, con la restricción de `nested_pairs`) en una imposibilidad.
- **ProfileA/ProfileB no están realizados**: nada construye pesos que satisfagan `Estimate`, ni verifica la hipótesis `he` (`M_A ≥ 1` fuera de la ventana). Sin eso, los teoremas numéricos son vacíamente aplicables.
- La existencia de `w, M` con las cotas `row ≤ M p` para *todas* las clases es precisamente el contenido no trivial; los tipos no lo garantizan.

**Siguiente paso sugerido (fase 2):** pedir el enunciado completo de `simultaneous`, los módulos que construyen `wA, MA, wB, MB`, y el lema de identificación `range' 1 n ≡ Icc 1 n`; después reconstruir `price_weight` y el cierre por contradicción.
