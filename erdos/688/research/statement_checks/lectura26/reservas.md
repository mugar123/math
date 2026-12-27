# Dictamen independiente B-219 · fase 3 · Erdős 688

**Alcance.** Copia `b2a8b240…`, versiones 56/8/92, ceñido a las reservas de `revision.md` (`1a165638…`). Reviso las fuentes nuevas (`RecoverScore`, `FirstRatio`, `FirstLoss`, `FirstBound`, `FirstInteger`, `FirstCost`, `FirstSite`, `FirstIdentity`, `FirstRound`, `FirstChoice`, `FirstFinite`, `FirstLimit`, `OverlapLimit`, `BandLimit`, `Bands`, `RepairGreedy`, `RealBridge`, `HarmonyPick`, `HarmonyBands`, `HarmonyLimit`, `HarmonyCut`, `HarmonyTarget`) frente a los siete puntos abiertos. **No he ejecutado ni compilado nada**; no verifico `#print axioms`, cuyas salidas no constan. Reconstrucción a mano de cada paso citado.

## 1. `score`, `best_score` y `extend`: reserva cerrada

`RecoverScore` define

`score n P g a = center n P + (#P)² + Σ g² + 2·Σ g − 2·pay n P g a`.

Los cuatro primeros sumandos **no dependen de `a`**: `center n P = n(w_P² − diag P)` y los demás solo de `n`, `P`, `g`. Luego `score` es imagen afín estrictamente decreciente de `pay`, con pendiente −2, exactamente la forma que la fase 2 conjeturó sin poder confirmar. Por tanto `best_score` (`Best a ⇒ score a ≤ score b`) equivale a `pay b ≤ pay a`, y en `extend` el cierre `unfold score; linarith only [hs]` es legítimo: tras `rw [profile_eq he]` el objetivo es `pay n T (profile X Y a) a ≤ pay n T (profile X Y a) b` y las constantes se cancelan. Las hipótesis son las justas: `ht : ∀ p ∈ T, 0 < p` (para `best_exists` y para que `Best` no sea insatisfacible) y `hd : Disjoint (X∪Y) T` (para que `b = a` en `X∪Y`, vía `ite_eq_right`, y de ahí `profile_eq`). **Se retira la reserva del §2.5 de `revision.md`**; el tramo `Ceiling`/`Margin` queda cerrado salvo `separate_top`, `lower_estimate` y `upper_estimate`, que siguen sin verse.

## 2. `gain_reduce`: sigue siendo entrada, pero su enunciado está determinado

No aparece en ninguna fuente. En `FirstChoice.cheaper` se aplica a `he : gain … p (b p) ≤ gain … p (a p % p)` para obtener la cota con `a p`; por tanto debe ser `gain n g p (z % p) = gain n g p z`. Es inmediato de `gain n g p z = Σ_x g x·[z%p = x%p]` y `(z%p)%p = z%p`, válido incluso para `p = 0`. La aplicación exige `a p % p < p`, que se obtiene de `hl : b p < p`, luego `0 < p`: correcto. Lo registro como **entrada no visible, enunciado forzado y verdadero**.

## 3. `compare_barrier` y la cadena de factores: correctos

`compare_barrier (hd) (ha) (ht) (hr : 0 ≤ r) (h : Waste n (A∪T) d)` produce `Barrier n A T ((min 1 (r²)·d − toll n A T r/2)/factor r)`. La derivación es `min·d ≤ min·lost(A∪T) ≤ factor r·fee + toll/2`, con `factor_pos`. Verifiqué las tres ramas de `compare_loss`:

- `r ≤ 1`: `low_rule : Rule r (2r²) (2r²)` exige `2r² ≤ 2` ✔; `rule_loss` da `2r²·lost ≤ (2r+2+2r²)·fee + toll`, es decir `r²·lost ≤ (r²+r+1)·fee + toll/2` ✔.
- `1 ≤ r ≤ 2`: `Rule r (4−2r) 2` da `2·lost ≤ 6·fee + toll`, o sea `factor = 3` ✔.
- `r ≥ 2`: `sharp_loss` da `lost ≤ (r+1)·fee + toll/2` ✔.

`factor` es continua en `r = 1` y `r = 2` (vale 3 en ambos empalmes), y `scale 1 = min(1,1)/3 = 1/3`, lo que confirma el `ρ/3` de `loss_to_margin` y el `2ρ/5` compuesto. En `loss_margin_back` la interpolación `w·factor r/min < d < ρ` y el uso de `toll_limit` para absorber el error son correctos, con `n > 0` exigido explícitamente.

## 4. `toll_limit` y `tendsto_band_ceil`

`toll_limit` (hipótesis: solo `Span u a v`, con `r = ratio u a v` fijado) descompone `toll/n = (w_T − r·w_A)² + (#T + r·#A)²/n`. El primer término tiende a 0 por `mass_gap`, que usa `ratio·log(a/u) = log(v/a)`: aquí es **esencial** que `r` sea exactamente el cociente de masas límite, lo que en `low_limit` se consigue con `ratio = 1` de `Balanced`. El segundo se acota por `(1+r)²·#band(0,1/2)²/n` usando `band_inside` con `1 ≤ n`, `0 ≤ u` y `v ≤ 1/2`: `v ≤ 1/2` se usa ahí y solo ahí.

`tendsto_band_ceil` (`hnd`, `hP` solo para `1 < n`, `0 < u`, `u < v`, `v ≤ 1`) se obtiene de `tendsto_band_round` encajando `n·masa − #P` y `n·masa + #P`; `ceil_loss` acota `⌈n/p⌉ ≤ n/p + 1` con holgura. Sus dos usos (`near_capacity` con `u = e^{−1−ε/2}`, `v = 1`; `loss_holes` con `c` y `1`) satisfacen las hipótesis: en `loss_holes`, `c ≤ u < z < v ≤ 1/2 < 1` da `c < 1`. El sumando `nominal` coincide literalmente con la expresión del lema. Correcto.

## 5. `small_card_sq` y el «conteo trivial» del §2.4: **la mención es falsa**

`small_card_sq` se demuestra elevando al cuadrado `tendsto_band_length_pow` con `u = 0`, `v = 1/2`: `#band n 0 (1/2)/n^{1/2} → 0`, y `(n^{1/2})² = n`. Ese lema descansa en `eventually_band_length` → `count_small` → `primeCounting_ratio_upper`, es decir, en `π(x) ≤ 2x/log x` eventualmente: un insumo de tipo Chebyshev/PNT **no presente en las fuentes**.

El conteo trivial `π(n^{1/2}) ≤ n^{1/2}` da `#²/n ≤ 1`, que **no** tiende a cero. Por tanto:

1. `small_card_sq` no se sigue del conteo trivial; exige el ahorro logarítmico `π(x) = o(x)`.
2. En `toll_limit` con `v = 1/2` el ahorro es inevitable incluso con exponentes separados, porque el término `(#band(a,v))²/n` es `O(1)` por conteo trivial.
3. Solo en `edge_limit` el conteo trivial bastaría si se acotara cada banda por su propio exponente (`z + v < 1`), pero la prueba no lo hace: acota ambas por `#band(0,1/2)`.

Conclusión: **la lectura ciega de fase 1 tenía razón** al señalar que el caso `v = 1/2` necesita el ahorro logarítmico, y la «corrección» del §2.4 de `revision.md` debe retirarse. El resultado (`edge`, `toll` → 0) no cambia; lo que cambia es la dependencia: queda colgando un insumo analítico no auditado.

## 6. Entradas registradas (lemas no visibles)

`gain_reduce`; `separate_top`, `lower_estimate`, `upper_estimate`, `value_estimate`, `defect_round`, `profile`/`value`/`defect` de `HarmonyScore`/`HarmonySum`; `best_exists`, `best_score`, `pay_split`; `together_round`, `diag_cost`, `charge_mono`, `charge_sq` (visible), `degree_add`, `degree_mono`; `lost_le`, `missing_empty`, `rate_limit`; y, como núcleo analítico, `primeCounting_ratio_upper`, `primeCounting_ratio_lower`, `abel_upper`, `abel_lower` y `MassLower`/`Rectangle`. Toda la uniformidad en las clases y los `o(n)` dependen de este último bloque.

## 7. Extremos y observaciones menores

- `Barrier` no es vacío porque `prime_mem` excluye `0 ∈ T`; `Waste` es universal sin optimalidad ✔.
- `scale r → 0` cuando `r → 0`: la conversión pérdida→barrera degenera para bandas muy desiguales; con `Balanced` siempre es `1/3`.
- `epsilonFunction` en `n ∈ {0,1}` vale 0 por convenio; irrelevante para `limsup`. `cover_of_exponent_le` cierra la monotonía en `ε` ✔.
- Homonimia: `Erdos688.First.Rule r b c` y `Erdos688.Harmony.Rule c p q` conviven con `open First` en los módulos de Harmony; resuelve bien por prioridad de espacio propio, pero es un riesgo de lectura y de refactor.
- No hay en ninguna fuente una declaración `∃ ρ > 0, Margin …` o `LossMargin …`: el resultado sobre el exponente sigue siendo **condicional**.

## 8. Veredicto

**Favorable con una reserva sustituida.** Se cierran los puntos de `extend`/`score`/`best_score` (reserva principal de la fase 2), y `gain_reduce`, `compare_barrier`, `toll_limit` y `tendsto_band_ceil` resultan correctos con hipótesis completas y necesarias donde las he podido rastrear. En cambio **corrijo el §2.4 de la segunda lectura: la atribución de `small_card_sq` al conteo trivial `n^{1/2}` es falsa**; el lema requiere `π(x) = o(x)` y, con `v = 1/2`, `toll_limit` no admite sustituto trivial. Primer paso siguiente: suministrar `primeCounting_ratio_upper` y `abel_upper` para auditar ese insumo, y después `separate_top`, `lower_estimate` y `upper_estimate`.
