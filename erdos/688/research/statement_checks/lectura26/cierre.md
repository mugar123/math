# Dictamen B-219 · fase final · referencias pendientes de reservas.md

**Alcance.** Copia `b2a8b240…`, versiones 56/8/92. Fuentes leídas íntegramente: `RecoverChoice.lean` (`d60bcf41…`), `RecoverScore.lean`, `Capacity.lean` (`51837bdb…`), `BandLimit.lean`, `Bands.lean`, `OverlapLimit.lean`, `FirstLoss.lean`, `HarmonyPick.lean`, `HarmonySum.lean`, `HarmonyScore.lean`, `HarmonySite.lean`, `HarmonyBands.lean` y `HarmonyFrame.lean` (`5bd1b6e5…`). **No he ejecutado ni compilado nada.** La reconstrucción es manual. La compilación, `#print axioms` y las huellas corresponden al orquestador. Se admite `Nat.isEquivalent_primeCounting`.

## 1. `gain_reduce`: visible y correcto

`gain n g p (z % p) = gain n g p z` se demuestra con `simp only [gain, Nat.mod_mod]`. La identidad `(z%p)%p = z%p` vale para todo `p`, incluido `p = 0`. El enunciado coincide con el que reservas.md §2 había deducido como forzado. Deja de ser una entrada.

## 2. De `best_score` a `extend`: correcto

- **`pay_split`.** Reescribe `degree` como suma de `hit`, intercambia las sumas y cierra por `rfl`. El `if` de `gain` coincide definicionalmente con `hit a x p`. Depende de `hit_sum`, que no se ha suministrado (véase §6).
- **`best_exists`.** Toma un máximo sobre `range p`, que no es vacío gracias a `0 < p`, y aplica `choose`. Correcto.
- **`best_score`.** Para cada `p ∈ P`, `hh.1 : a p < p` da `0 < p` y, por tanto, `b p % p < p`. La optimalidad aplicada a `z = b p % p`, junto con `gain_reduce`, da `gain (b p) ≤ gain (a p)`. Sumando se obtiene `pay b ≤ pay a`. Como `score = (términos sin a) − 2·pay`, el cierre por `linarith` es legítimo. No exige nada sobre `b`.
- **`extend`.** Se construye `b = if p ∈ T then c p else a p`. La disyunción `hd` da `b = a` en `X∪Y`, y `profile_eq` transporta el perfil. `best_score hm a` da `score b ≤ score a` con el perfil fijo de `a`, es decir, `pay a ≤ pay b`, que es el objetivo tras `rw [profile_eq he]`. Las hipótesis `ht` y `hd` son las necesarias.
- **`ceiling_iff`.** Se sigue directamente.

Se confirma reservas.md §1.

## 3. Cadena analítica hasta los dos límites

- **`primeCounting_ratio_upper`.** Para todo `c > 1`, se cumple eventualmente en `x ∈ ℝ` que `π(⌊x⌋) ≤ c·x/log x`. La conversión mediante `isEquivalent_iff_tendsto_one` exige que `x/log x ≠ 0` eventualmente, lo cual vale para `x > 1`. `eventually_lt_const` y `div_lt_iff₀` cierran la prueba. Correcto. Usa el TNP completo, más de lo necesario (bastaría Chebyshev), pero está admitido.
- **`abel_upper`.** Hipótesis: `1 < a ≤ b` y `hπ` para `t ≥ a`. La sumación de Abel con `f = x⁻¹` da `b⁻¹π(⌊b⌋) − a⁻¹π(⌊a⌋) + ∫_{(a,b]} t⁻²π(⌊t⌋)`. El término de borde en `a` es no negativo y se descarta. La integral se acota punto a punto en `(a,b]`, donde `t > a` permite aplicar `hπ`, por `c·t⁻¹/log t`. Su primitiva da `c(log log b − log log a)`. `integral_mono_of_nonneg` evita tener que probar la medibilidad del integrando. Correcto.
- **Límite de masas, mitad superior (`eventually_band_mass_lt`).** Se fija `1 < c < d/L` y un umbral `T` uniforme. Para `n` grande, `y = n^u ≥ T` y `y > 1`. `count_small` en `z = n^v` absorbe `z⁻¹π(z)`. La hipótesis `hπ` se descarga con `hT t (hTn.trans ht)`. Correcto.
- **Segundo límite (`small_card_sq`).** La cadena es `count_small → eventually_band_length → tendsto_band_length_pow → small_card_sq`. Usa `π(⌊n^v⌋)` como cota del cardinal de la banda, con `u = 0` permitido. El paso `(n^{1/2})² = n` vale para todo `n ≥ 0`. Correcto, y confirma reservas.md §5: hace falta `π(x) = o(x)`, que aquí procede del TNP.

## 4. Cuantificadores de `tendsto_band_ceil`

- **`hnd : ∀ n, (P n).Nodup`.** Se exige para todo `n`, pero solo se usa eventualmente (`floor_loss`, `ceil_loss`, `eventually_band_length`). Es más fuerte de lo necesario e inocuo.
- **`hP : ∀ n, 1 < n → (P n).toFinset = band n u v`.** El cuantificador universal precede a la implicación, con `u` y `v` fijos. Solo se invoca dentro de `eventually_gt_atTop 1`. Para `n ≤ 1` la banda es vacía y `P n` es irrelevante para el límite.
- **Usos.** En `near_capacity`, con `P n = (band n u 1).toList`, `hP` se cumple para todo `n`. En `tendsto_capacity`, `primes_eq_band` exige `1 < n`, justo lo que se pide.

Correcto. Observación: `tendsto_band_round` usa los dos lados de `tendsto_band_mass`. Por tanto, aunque `near_capacity` solo explote la cota superior, depende en Lean también de la cota inferior (`eventually_band_mass`, véase §6).

## 5. Tramo de HarmonyFrame: correcto

- **`separate_top`.** `append_bands` (con `1 ≤ n` y `h.lower`) seguido de `separate`. Correcto.
- **`lower_estimate`.** Parte de la mitad inferior de `value_estimate`, `value + defect ≥ n·mass − n·edge`, tras reescribir `X∪Y = band u z`. Le añade `defect_round`, `2·defect ≤ 5·lost + 3·toll₁ + toll₂`, con `lost` reescrito a `band u v` mediante `h.total`. `toll n X Y 1` queda intacto porque no contiene el patrón de la unión. Resulta `value + (5/2)·lost ≥ n·low`, y la cancelación `n·(x/n) = x` usa `n ≠ 0`. Solo intervienen `h.lower` y `h.total`. Las condiciones `equal` y `twice` se reservan para `low_limit`. El coeficiente 5/2 es el de `attained`, que `best` muestra óptimo.
- **`upper_estimate`.** Es `value_up` con `X∪Y` reescrito. La reescritura alcanza `fee`, pero no `value`, que no contiene uniones. Coincide literalmente con `n·high`.

Se cierra el tramo pendiente de reservas.md §1.

## 6. Hipótesis frente a lemas de la base

- **Lemas demostrados en fuentes suministradas, no hipótesis.** `primeCounting_ratio_upper`, `abel_upper`, `count_small`, `tendsto_band_mass` (mitad superior), `small_card_sq`, `gain_reduce`, `pay_split`, `best_exists`, `best_score`, `separate_top`, `lower_estimate`, `upper_estimate`.
- **Hipótesis de enunciado, descargadas en cada uso.** `hπ` de `abel_upper`, y `hnd`/`hP` de `tendsto_band_ceil`.
- **Hipótesis no descargada.** `Margin`/`LossMargin` siguen sin una prueba de `∃ ρ > 0`, de modo que el resultado sobre el exponente sigue siendo **condicional**.
- **Entradas aún no vistas.**
  - `hit_sum`.
  - `together_round`.
  - `local_bound`.
  - `remainder_le`.
  - `integral_inv_div_log`: su enunciado está forzado y es verdadero por el teorema fundamental del cálculo.
  - `primeCounting_ratio_lower` y `abel_lower` (`MassLower`), de los que depende la mitad inferior de `tendsto_band_mass`.
- **Admitido.** `Nat.isEquivalent_primeCounting`. Tomo su forma como `π(⌊x⌋) ~ x/log x` en `ℝ`. Si la forma de Mathlib difiere, la compilación lo detectará.

## 7. Limitaciones

Lectura completa solo de los tramos encargados. No verifico la tactiquería frente a la versión fijada de Mathlib, en particular `rw` sobre `let` en `extend`, la cadena de `rw` de `lower_estimate` y los nombres `sum_mul_eq_sub_sub_integral_mul` e `integral_inv_div_log`. Esa comprobación corresponde al orquestador. No reviso `score_bounds` ni `MassLower`.

## Veredicto

**Favorable.** Quedan cerradas las referencias pendientes de reservas.md:

- `gain_reduce` y la cadena `best_score → extend` son correctos.
- `primeCounting_ratio_upper` y `abel_upper` justifican la mitad superior del límite de masas y `small_card_sq`. Se ratifica la corrección del §5: hace falta `π(x) = o(x)`.
- Los cuantificadores de `hnd` y `hP` son correctos.
- `separate_top`, `lower_estimate` y `upper_estimate` se siguen con hipótesis completas.

Persiste la dependencia de `MassLower` y de las entradas listadas en §6, y la conclusión final sigue siendo condicional a `Margin`. **Primer paso siguiente:** suministrar `MassLower.lean`, que contiene `primeCounting_ratio_lower` y `abel_lower`.
