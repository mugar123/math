# Informe de lectura ciega — B‑187

Copia de trabajo `fb8d815…`, fuente `tipos.txt` SHA‑256 `5c22d6bb…`. No he ejecutado nada; todo lo que sigue es lectura del extracto de tipos. Reconstruyo los seis enunciados pedidos más `Lists`, separo hipótesis de conclusiones y anoto objeciones comprobables.

## 0. Normalizaciones que condicionan todo lo demás

- `P n = band n u v` = primos en `(⌊n^0.37⌋, ⌊n^0.495⌋]`; `α n = n^(−1/300)`; `Q n = n^(99/200)`; `H n = ⌊n^(199/200)⌋+1`; `r n = 1 − n^(−11/30)`.
- `cap_identity` dice `n·α³ = Q²` (en efecto `n^(1−1/100) = n^(99/100)`): el «presupuesto» `n α n ^ 3` es exactamente `Q n ^ 2`.
- `B d = C(d,2) − (d−1)` con resta truncada en ℕ: `B 0 = B 1 = B 2 = 0` y `B d = (d−1)(d−2)/2` para `d ≥ 1`. No hay truncamiento espurio (`C(d,2) ≥ d−1` para `d ≥ 1`). Por tanto `∑ B(degree …)` **solo penaliza coincidencias triples o superiores**.
- `lost` también usa resta de ℕ: es `∑_m (deg − 1)⁺`, no `∑ (deg − 1)`; los `m` sin cubrir aportan 0, no −1.
- `degree A b x` cuenta `p ∈ A` con `b p ≡ x (mod p)`.
- `s = log(v/u) = log(99/74) ≈ 0.2910548`; `gain d = s²/2 − 1/d`; `threshold d = e^{−1−gain d}`.

## 1. `Lists n d`

Existe **una** familia de listas `M : ℕ → Finset ℕ` (elegida antes de todo lo demás) tal que:

1. para `p ∈ P n`, `M p ⊆ {0,…,p−1}` (residuos legítimos mód `p`);
2. `|M p| = ⌊α n · p⌋` (densidad relativa ≈ `α n = n^{−1/300}`);
3. para **toda** `A ⊆ P n` con `weight A = ∑_{p∈A} 1/p ≤ (3/10)·α n`, y **toda** `b : ℕ → ℕ` con `b p ∈ M p` para `p ∈ A`:
 `d · ∑_{x=1}^{n} B(degree A b x) ≤ n·α n³`.

Lectura: un sistema de listas de densidad `α` cuya «energía de colisiones triples», restringida a subfamilias de peso diminuto, está acotada por `n α³/d`. Observaciones:

- El orden `∃M ∀A ∀b` es uniforme: la misma `M` sirve para todas las subfamilias y todas las selecciones.
- `d` mayor ⟹ condición **más fuerte** (`∑ ≤ nα³/d`). Luego `Lists n 49 ⟹ Lists n 24`.
- La restricción `weight A ≤ (3/10)α n` es severísima: el peso total de `P n` tiende a `s ≈ 0.291`, mientras la cota tiende a 0. Como `1/p ≥ n^{−v}` en la banda, esto fuerza `|A| ≲ (3/10)·α n·Q n`, el mismo orden que la cota `|M p| ≤ α·Q` de `density_range`.
- Casos límite: `A = ∅` siempre es admisible y da `0 ≤ nα³` (cierto); si `α n·p < 1` entonces `M p = ∅` y las conclusiones de tipo «existe `A` con energía grande» serían falsas — pero todos los enunciados afectados son `∀ᶠ n`, así que es inocuo para `n` grande (`α n·p > n^{0.37−1/300} → ∞`).
- **No hay en el extracto ningún teorema que afirme `∀ᶠ n, Lists n d` para ningún `d`.** Es una hipótesis importada. Esto es el punto de vacuidad potencial número uno (§6).

## 2. `limsup_le_threshold`

Hipótesis: `d > 0`, `threshold d < u = 37/100`, y `hl : ∀ᶠ n, Lists n d`. Conclusión: `limsup_{n→∞} epsilonFunction n ≤ threshold d` (no estricta).

Es consecuencia directa de `sup_eventually`: para cada `c` con `threshold d < c ≤ u` se tiene `∀ᶠ n, ε(n) ≤ c`, luego `limsup ≤ c`; tomando ínfimo sobre tales `c` se obtiene `≤ threshold d`. La hipótesis `threshold d < u` es exactamente lo que garantiza que ese intervalo de `c` admisibles sea no vacío.

`epsilonFunction n = sSup {ε | Erdos688Prop n ε}`. Nótese que `Erdos688Prop` fija primero `a : ℕ → ℕ` y luego pide para cada `m ∈ [1,n]` un primo `p` con `n^ε < p ≤ n` y `a p ≡ m (mod p)`; el conjunto es un rayo hacia abajo, acotado por 1. Para `n = 1` es vacío y para `n = 0` es todo ℝ; en ambos casos la convención de Lean da `sSup = 0`. Irrelevante para `limsup … atTop`, pero conviene registrarlo: el enunciado solo tiene contenido por el lado «no hay recubrimiento».

## 3. `bound24` y `bound49`

`bound24` (hipótesis `∀ᶠ n, Lists n 24`): `limsup ε < 0.3676258` **y** `limsup ε < e^{−1}`.
`bound49` (hipótesis `∀ᶠ n, Lists n 49`): `limsup ε < 0.3598931` **y** `limsup ε < 0.3599`.

En ambos casos la segunda conjunción está **implicada por la primera** (`0.3676258 < e^{−1} = 0.367879…` y `0.3598931 < 0.3599`); son redundantes lógicamente, presumiblemente retóricas. Ambos son instancias de `limsup_le_threshold` + `threshold24_lt` / `threshold49_lt`, usando `gain d > 0` (lemas `gain24`, `gain49`) para la variante `< e^{−1}`, y `threshold d < u` para aplicar el lema base.

Verificación numérica independiente (aritmética a mano, pendiente de confirmación con precisión alta):
`s ≈ 0.29105479`, `s²/2 ≈ 0.04235645`. Entonces `gain 24 ≈ 0.00068978` (el lema afirma `> 0.00068976`: margen ≈ 2·10⁻⁸) y `threshold 24 ≈ 0.36762577` frente al tope `0.3676258` (**margen ≈ 3·10⁻⁸**). Análogamente `gain 49 ≈ 0.02194829` vs. `0.02194827`, y `threshold 49 ≈ 0.35989290` vs. `0.3598931` (margen ≈ 2·10⁻⁷). **Primera objeción comprobable: estas desigualdades son extremadamente ajustadas**; cualquier cota de `log(99/74)` o de `exp` con menos de ~9 cifras exactas las rompe. `mass_lower` (`s > 0.29105475`) tiene margen ≈ 4·10⁻⁸ respecto a mi estimación. Lo mismo `room49`: `1 + gain 49 − log(25/9) ≈ 0.0002971` frente a `0.000297` (margen 10⁻⁷).

Nota estructural coherente: `gain d > 0 ⟺ d > 2/s² ≈ 23.6`, lo que explica que 24 sea el menor entero utilizable.

## 4. `holes49`

Instancia de `holes_eventually` con `d = 49`, `c = 9/25 = 0.36` (cumple `0 < c ≤ u = 0.37`), `h = 297/10⁶` (cumple la hipótesis `h < 1 + gain 49 − log(1/c)` vía `room49`). Dice: `∀ᶠ n`, si vale `Lists n 49`, entonces **para toda** `a : ℕ → ℕ`, el número de `m ∈ {1,…,n}` no cubiertos por ningún primo `p ∈ (⌊n^{0.36}⌋, n]` con `a p ≡ m (mod p)` es `> 0.000297·n`. El umbral en `n` es uniforme en `a` (el `∀ᶠ n` precede a `∀a`).

Coherencia interna del mecanismo: `loss_eventually` (bajo `Lists n d`, `lost > n·w` para `w < gain d`) y `budget_eventually` (pocos huecos ⟹ `lost ≤ n·w` con `w > h + log(1/c) − 1`) se contradicen precisamente cuando `h < 1 + gain d − log(1/c)`, que es la hipótesis de `holes_eventually`. Igualmente `no_cover_eventually` sale de `missing_empty` (que traduce `⌊n^c⌋ < p ↔ n^c < p` correctamente para `p` natural) con `h = 0`, y la condición `0 < 1 + gain d − log(1/c)` es literalmente `c > threshold d`. La cadena es consistente.

## 5. `translated_necessary` y `translated49`

`translated_necessary` (hipótesis `d>0`, `0<c≤u`, `h < 1 + gain d − log(1/c)`): `∀ᶠ n`, para toda `a` con `|missing n (band n c 1) a| ≤ n·h`, y para **toda** `M` que cumpla **solo las dos condiciones estructurales** de `Lists` (listas de residuos, `|M p| = ⌊α n·p⌋` —sin la cota de energía—), existen `j < H n` y `A ⊆ P n` con `weight A ≤ (3/10)α n`, `(a p + j) mod p ∈ M p` para todo `p ∈ A`, y
`n·α n³ < d · ∑_{x=1}^n B(degree A (translate a j) x)`.

Es exactamente la **negación de la cláusula 3 de `Lists`** para `b = translate a j`, con testigo explícito del desplazamiento `j` y de la subfamilia `A`. En consecuencia `translated_necessary ⟹ holes_eventually` bajo las mismas hipótesis (si `Lists n d` valiera con testigo `M`, ese `M` cumple las dos condiciones estructurales y `A`, `b` darían la contradicción). Es, pues, el enunciado más fuerte de la familia.

`translated49` es su instancia `d = 49`, `c = 9/25`, `h = 297/10⁶`, y es **incondicional** (no presupone `Lists`), como corresponde.

Puntos a vigilar: (i) el rango de desplazamientos es `j < H n = ⌊n^{0.995}⌋+1`, no `j < p` ni `j < n`; (ii) `M` no está restringida a `p ∈ P n` en su dominio, pero solo se usa ahí; (iii) las `M` con las dos condiciones estructurales existen (p. ej. `M p = {0,…,⌊αp⌋−1}`), luego esa cuantificación no es vacía; (iv) la hipótesis «pocos huecos» puede ser insatisfacible para `n` dado, en cuyo caso el enunciado es vacío para ese `n` — por diseño, pues esa rama ya daría `ε(n) < c`.

## 6. Objeciones y comprobaciones pendientes

1. **Vacuidad principal**: `bound24`/`bound49`/`limsup_le_threshold` son condicionales a `∀ᶠ n, Lists n d`, que el extracto no establece. `Lists n d` es una condición uniforme muy fuerte; su satisfacibilidad para `d = 24, 49` es la pieza que falta y debe buscarse en la rama `Margin`/`scale_margin`/`margin_eventually`.
2. **Márgenes numéricos de 10⁻⁷–10⁻⁸** en `mass_lower`, `gain24`, `gain49`, `threshold24_lt`, `threshold49_lt`, `room49`.
3. **Redundancias**: segundas conjunciones de `bound24`/`bound49`; `holes_eventually` implicado por `translated_necessary`.
4. **Compatibilidad `s`**: `mass_upper` (`s < 0.2925`) ↔ `mass_gap_eventually` (`40 s ≤ 39·0.3`) son la misma desigualdad; mi estimación `s ≈ 0.29105` la respeta.
5. Conclusión de `limsup_le_threshold` es `≤`, no `<`; la estrictez de `bound24/49` proviene solo de las cotas numéricas.
