# B-226 · Comprobación focalizada: `free_count` y anidamiento

**Alcance.** Lectura de las fuentes entregadas en el encargo: `CenterPrimes.lean`, `CenterDistribution.lean`, `UpperWitnessNumbers.lean`, `UpperWitnessLimit.lean`, `UpperWitnessBands.lean`, `UpperWitnessPairs.lean` y `UpperWitnessDeal.lean`. No ejecuté nada. La compilación, las huellas y las versiones corresponden al orquestador. Solo reconstruí a mano los dos puntos pedidos.

## 1. `Center.free_count`

**Enunciado real.**
`Tendsto (fun n => normFactor n * (freePrimes n).card) atTop (𝓝 (1/2:ℝ))`, en `Erdos688.Center`.

**Prueba reconstruida.**
- Para cada `n` se demuestra la identidad `cumulative freePrimes location n 1 = normFactor n * (freePrimes n).card`.
- Se usa `filter_true_of_mem`. Si `p ∈ freePrimes n`, entonces `n/2 < p ≤ n`, luego `n ≥ 1` (por `omega`). Así `p/n ≤ 1` por `div_le_one`.
- Para `n = 0` el conjunto es vacío y la igualdad vale trivialmente. La identidad es puntual, no solo eventual.
- Después `simpa` reescribe `prime_cumulative` en `t = 1`, con `1 ∈ [1/2,1]` y `1 − 1/2 = 1/2`.

Es exactamente lo que supuse en la fase 2. No añade hipótesis y hereda solo las dependencias de `prime_cumulative` y `prime_fraction`, esta última basada en `Nat.isEquivalent_primeCounting`.

**Uso en `UpperWitnessNumbers`.** El módulo abre `Center`, así que el nombre se resuelve a `Center.free_count`. `normFactor` también es el de `Center` y la coerción de `card` a `ℝ` coincide.

- **`numerical_holes`.** El teorema `eventual_holes (extend_estimate ha he) free_count` toma `T n = freePrimes n` y `b = 1/2`. La condición `c < b + D` es $0{,}53728 < 0{,}5372820244$ ✔.
- **`numerical_pairs`.** En `fraction free_count`, con $r=0{,}0745$ y $d=0{,}03728$, se exige $rb = 0{,}03725 < 0{,}03728$ ✔. La aplicación `hh₃ _ hc.count` exige que el `d` de `fraction` coincida con el `d` de la `Demand` de A. Ambos valen `3728/100000` ✔.

**Observaciones menores.**
- `CenterPrimes.lean` no incluye `#print axioms free_count`. Los `#print axioms` de `numerical_holes` y `numerical_pairs` lo cubren transitivamente.
- El fichero `tipos_completos.txt` no tiene línea para `CenterPrimes`. Es una laguna de la entrega, no del código.

**Queda cerrada la duda de la fase 2.** Retiro la laguna señalada en mi §4.

## 2. Anidamiento combinado con `numerical_pairs`

**Qué pide `nested_pairs`.** Sus hipótesis son tres:
- `hg`, un reparto sobre `covered n P (window 0,92 n)` con valores en la ventana 0,92, para `P` arbitrario;
- `ha`, el mínimo global del peso;
- `hc`, el mínimo central en $n\le 8i\le 7n$.

La conclusión es una inclusión de conjuntos independiente de `x`.

**Composición escrita.** Se fijan los mismos `n`, `a` y `f` que en `numerical_pairs`, con `P = allowed 0 n` y `w = wA n`.

1. **`hg`.** Se obtiene con `restrict_deal hu hf (window_subset _ _)`, donde `hu : freePrimes n ⊆ allowed 0 n` sale eventualmente de `free_allowed 0`. Funciona porque `covered = holes \ finalHoles` coincide por definición con el formato `holes \ F` de `restrict_deal`, igual que dentro de `eventual_pairs`. **No hace falta ninguna hipótesis especial sobre el reparto.**
2. **`ha`.** Se sigue de `ProfileA.prices`, cuya cláusula `bounds` da $m_A = 0{,}1297514 \le w_A(i)$ eventualmente en todo $[1,n]$.
3. **`hc`.** **No** está contenida en `ProfileA`, que no fija `wA` como un perfil concreto. Es una hipótesis adicional sobre los **pesos**, no sobre el reparto. En papel procede de los nudos de A más la linealidad a trozos y la simetría, como declara el informe.
4. **Cadena de inclusiones.** Con `positive_double`, que usa $w_B\le1$ de `ProfileB.prices`, `covered_subset` y `window_subset`, se tiene
   $S_B \subseteq \mathrm{doubles}_{0{,}75}(f) \subseteq S_A$
   para el mismo `f`. Por tanto las dos cuotas de `Demand` no se suman: la de A ya incluye todas las parejas de B, y además todas las fibras dobles cortas aunque no superen el umbral de B.

**Lo que no se necesita.**
- La inclusión vale para todo `a` y todo `f` que repartan la ventana 0,92.
- No requiere `|V| ≤ 2·10⁻⁶ Q` ni el `Matching` de `numerical_pairs`. El `x` que elige `nested_pairs` internamente es irrelevante, porque las fibras dobles están determinadas por `f` (`doubles_restrict`).
- La cota sobre `V` solo interviene en los recuentos $|S_A|,|S_B|>dQ$, no en el anidamiento.

**Aritmética de los dos casos.** De $2p\ge n+1$, $4p\le3n$ y $x_p+p\le n$:
- si $n\le 8x_p$, entonces $8x_p\le 8n-8p<4n\le 7n$;
- si $8x_p<n$, entonces $n<8p\le 8(x_p+p)<n+6n$.

La suma $0{,}9016248+0{,}1297514=1{,}0313762>1$ ✔.

## 3. Veredicto

- `free_count` existe, coincide con el uso que se le da y su prueba es correcta.
- El anidamiento combinado con `numerical_pairs` no exige ninguna hipótesis sobre el reparto más allá de la restricción estándar, con `free_allowed` eventual.
- Sí exige una hipótesis adicional sobre `wA`: el mínimo central eventual. Es exactamente lo que dice la frase final del §«Anidamiento» del informe.

**Mantengo la precisión (ii) de la fase 2.** Ese ensamblaje no está escrito en Lean. La composición descrita es directa y no plantea ninguna objeción matemática.

**Primer paso siguiente.** Añadir `#print axioms free_count` y enunciar como hipótesis explícita el mínimo central eventual de `wA` en la versión anidada, si se decide integrarla.
