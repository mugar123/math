# Anexo B-181 · Reserva (a) y alcance de `H < n`

**Alcance.** Este anexo se basa solo en la lectura de las fuentes aportadas. No he ejecutado nada. Las definiciones de `density` y `Admissible` no venían en el envío; las tomo de la provisión anterior.

## 1. Reserva (a) sobre (1): se cierra

Ahora las definiciones aparecen literalmente:

- `success a M h p := if (a p + h) % p ∈ M p then 1 else 0`, con valores en ℕ (`AnchorTranslation`).
- `flag a M h p := (success a M h p : ℝ)`, que es solo la inmersión en ℝ (`AnchorAverage`).
- `centered a M θ h p := flag a M h p − θ p`.

Por tanto, `centered a M (density M) h p = 1_{(a_p+h) mod p ∈ M_p} − θ_p`. Esto es exactamente lo que el informe enuncia en (1), con la orientación `a_p + h` y el representante canónico.

Coherencia con las pruebas:

- **`complete_wave`.** En la rama `hv`, el miembro izquierdo vale `p⁻¹·p = 1`, y `flag` se reduce a `1` al desplegar `success`. En la rama `¬hv`, ambos miembros valen `0`. El `simp [hv, flag, success, hpn]` no oculta ninguna otra lectura.
- **`count_success` y `paired_sq`.** `prod_boole` y la idempotencia por `split` usan la misma definición booleana. La cadena `count_success → total_tally → total_retained` habla, por tanto, de la misma indicadora que `quadratic`.

**`hit` y `off` (`OverlapKernel`).**

- `hit a m p = 1_{a_p mod p = m mod p}` es la indicadora de incidencia del perfil libre, en la variable `m` y no en `h`.
- `off f p q` vale `0` si `p = q` y `f p · f q` en caso contrario.

Ninguno de los dos interviene en `SieveMenus` ni en `SieveConclusion`. De `OverlapKernel` solo llegan allí `Sync.weight P = ∑ 1/p` y `Sync.diag P = ∑ 1/p²`, a través de `hgap`, `Margin` y `lowerCount`. Ambas son las masas que usé en la §2(d). No hay colisión de nombres ni de semánticas entre `hit` y `flag`.

**Dictamen:** la reserva (a) queda **cerrada por lectura**. La semántica de (1) ya no depende de la compilación. La compilación sigue siendo necesaria solo para certificar las pruebas, no el significado de los enunciados.

## 2. Signo de `W`, conjunto `P` no vacío y `H < n`

**Consecuencias de `Margin`.**

- El miembro izquierdo es `≥ 0`, porque `K ≥ 0`, `D = constant H·b₁ ≥ 0`, `diag ≥ 0` y la raíz es `≥ 0`.
- Por `hL` y `hb`, el factor `(Hb₀² − Z²)·b₀` es `≥ 0`.
- Luego `Margin` fuerza siempre `b₀ > 0`, `Z² < Hb₀²` y `lowerCount > 0`.

Con `w = weight P` y `d = diag P`, la condición `lowerCount > 0` equivale a:

  `n(w² − d) > H w² + 3|P|² + 2W`.

**Cuándo se sigue `H < n`.**

- **Si `P = ∅`:** la condición se reduce a `W < 0` y no restringe `H`.
- **Si `P ≠ ∅` y `W ≥ −3|P|²/2`:** entonces `n w² ≥ n(w² − d) > H w²` con `w > 0`, luego `H < n` estrictamente. Además, `w² > d` obliga a `|P| ≥ 2`.
- **Si `W ≥ 0`:** el caso `P = ∅` queda excluido (exigiría `W < 0`), luego `P ≠ ∅` y `H < n`. Con `hs` aplicado a `q = p` se obtiene `p² ≤ H < n`, es decir, `p < √n`.

**En `menu_shift`.** `hw` y `lost ∈ ℕ` dan `0 ≤ W`. Por tanto, `P ≠ ∅`, `|P| ≥ 2`, `H < n` y `p < √n` son **consecuencias de sus hipótesis**. Para `H ≥ n` el teorema es vacuo.

**En `loss_forced`.** No hay `hw`, y `W < 0` es admisible. En ese caso no se sigue ni `P ≠ ∅` ni `H < n`:

- Con `P = ∅`, `W = −100`, `n = 0`, `H = 1`, `K = 0`, `b₀ = 1`, `Z = 0`, el miembro izquierdo de `Margin` vale `0` y el derecho `100`, con `H ≥ n`.
- Con `P = {p}`, `w² = d` y `W` suficientemente negativo, también se satisface `Margin` con `H ≥ n` y `P ≠ ∅`.

En ambos casos la conclusión `W < lost` es trivial, porque `lost ≥ 0 > W`. El enunciado solo es informativo para `W ≥ 0`, y es en ese régimen donde valen `P ≠ ∅` y `H < n`.

**Corrección a mi §2(d).** La frase «de `lowerCount > 0` sale … luego `H < n` y por tanto `p < √n`» estaba formulada sin condiciones. Debe leerse así:

- Como **consecuencia** bajo `P ≠ ∅` y `W ≥ −3|P|²/2`, lo que incluye `menu_shift` y `loss_forced` con `W ≥ 0`.
- Como **descripción del régimen de aplicación útil** en `loss_forced` cuando `W < 0`, donde no se deduce y además no hace falta.

La banda `n^{9/25} < p < √n` hereda la misma condición. Su cota inferior procede de `Admissible`, cuya definición no se aportó en este envío.
