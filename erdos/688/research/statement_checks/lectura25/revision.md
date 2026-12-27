# Dictamen B-210 · Fase 2 (código e informe) · Erdős 688

**Alcance exacto.** He examinado los trece módulos `First*.lean` con las huellas indicadas, el extracto de firmas auxiliares (`premisas.txt`), el extracto de tipos (`tipos.txt`) y el informe `research/packets/primera_lean/informe.md`, sobre la copia `9f0979b2…` (base `13b62824…`, versiones 49/7/80). Reconstrucción matemática manual y simbólica. **No he ejecutado nada**: no hay compilación, ni `#print axioms`, ni verificación Lean por mi parte; cuando digo «correcto» me refiero al argumento matemático reconstruido a partir del texto, no a que Lean lo acepte. Los lemas de `premisas.txt` (`together_round`, `small_card_sq`, `lost_le`, `missing_empty`, `tendsto_band_ceil`, `tendsto_band_mass`, `center_error`, `diag_cost`, `sup_le_of_no_cover`, `gain_reduce`, `pay_split`, `best_exists`, `mem_band`, `band_inside`) **no están auditados aquí**: los uso como caja negra y su contenido aritmético (conteo CRT por parejas, π(√n)² = o(n), capacidad nominal, Mertens) es real y queda fuera de este dictamen.

## 1. Resolución de las dudas abiertas en fase 1

1. **`rule_site` con `D_A = 0` y el papel de `c ≤ 2`.** Confirmado. Con `D_A = 0` se tiene `charge_A = 0`, `occupied = 0`, `extra = charge(A∪T) = (D_T−1)⁺ =: k`, y la meta es `c·k ≤ k² + k`. Se cierra con `k ≤ k²` (válido en ℕ) y `c ≤ 2`. La condición es **exacta**: en `k = 1` la desigualdad es `c ≤ 2`. Es decir, `c ≤ 2` no es holgura sino el límite real del método puntual.
2. **`remainder_le` sin disyunción.** Confirmado y correcto. Sumando la cota superior de `center_error` en `(T,T)` y, multiplicada por `r²`, en `(A,A)`, y la cota **inferior** de `together_round` en `(A,T)` multiplicada por `2r ≥ 0`, el término en `n` queda `n(w_T − r w_A)² − n[diag T + r² diag A − 2r diag(A∩T)]`, y el corchete es exactamente `diag_cost A T 1 r ≥ 0`. Los errores dan `(#T)² + r²(#A)² + 2r#A#T = (#T + r#A)²`. La disyunción es innecesaria porque `together` ya resta `deg_{A∩T}` y porque la diagonal descartada tiene el signo favorable.
3. **`extra_le` sin disyunción ni primalidad.** Confirmado: `extra` es el **cast de una resta en ℕ** gracias a `charge_mono` (`Nat.cast_sub hx` en el código), de modo que `integer_gap` se aplica con `f, g` naturales genuinos. La integralidad se usa explícitamente, como exige el argumento.
4. **Contabilidad de huecos.** Confirmado: `holes_eventually` combina `lost_le` (`n + lost ≤ nominal + #missing`), `tendsto_band_ceil` (`nominal/n → log(1/c)`) y `LossMargin` trasladado por `waste_mono` desde `band n u v` a `band n c 1` (requiere `c ≤ u` y `v ≤ 1`). El resultado es `liminf #missing/n ≥ 1 + ρ − log(1/c)`, con el `1` procedente de la capacidad y `ρ` como ganancia sobre el primer momento. Con `ρ = 0` se recupera exactamente la barrera clásica `c > e^{−1}`.
5. **Dónde se prueba `FirstMargin`.** En ningún sitio. Sigue siendo hipótesis. El informe lo declara en su «Alcance» y en §5; no hay sobreafirmación.

Quedan también aclaradas dos observaciones menores de fase 1: `nominal` y `center` sí se usan (en `holes_eventually` y `remainder_le`); `hit` y `off` no aparecen en estos módulos.

## 2. Los tres tramos

Verifiqué las identidades algebraicas, no solo la plausibilidad.

* **`point_balance`.** Correcta en los dos casos. Con `D_A = 0`: ambos miembros valen `t² − t` (incluido `t = 0`, donde `f = 0`). Con `D_A = d+1`: `g = d`, `f = t`, y ambos miembros valen `t² + t + r²d² + r²d − 2rdt`. Identidad exacta.
* **Tramo `0 ≤ r ≤ 1` (`small_gap`, `low_rule`).** La desigualdad clave es `r²g ≤ (f−rg)² + f`. Para `f < g` y `g > 1` el paso decisivo es la identidad `(g−1)[(f−rg)² + f − r²g] = g(rg−r−f)² + f(g−1−f)`, que **expandí término a término y es exacta**; ambos sumandos son no negativos porque `f + 1 ≤ g`. Da `Rule r (2r²) (2r²)` y, por `rule_loss`, `r²W ≤ (r²+r+1)M + E_r/2`.
* **Tramo `1 ≤ r ≤ 2` (`mid_gap`, `mid_rule`).** Equivale a `(f−rg)² + (r²−2)g + (3−2r)f ≥ 0`. En el caso central `g ≤ f ≤ 2g` comprobé la identidad `(r²−2)g + (3−2r)f = (2g−f)(r−1)² + (f−g)(r−2)²`, exacta, de modo que basta el cuadrado. En `f < g` la combinación `[(g−f)²−(g−f)] + 2(r−1)(g−f) + (r−1)²g` reproduce la meta; en `f > 2g`, `[D²−D] + 2(2−r)D + (r−2)²g` con `D = f−2g ≥ 1`. Los tres hints de `linarith` coinciden con esas combinaciones. Da `Rule r (4−2r) 2` y `W ≤ 3M + E_r/2`.
* **Tramo `r ≥ 2` (`integer_gap`, `twice_loss`, `sharp_loss`).** `f ≤ 2g` usa `(2r−4)g ≥ 0`; `f ≥ 2g+1` usa `(f−rg−1)² ≥ 0` y deja el residuo `f − 2g − 1 ≥ 0`. La combinación con `balance_le` da `2W + r(r−2)w_A ≤ 2(r+1)M + E_r`, y descartando `r(r−2)w_A ≥ 0`, `W ≤ (r+1)M + E_r/2`.

**Empalme.** `C(1) = 3` por ambos lados y `C(2) = 3 = r+1`; `factor` es continua y `compare_loss` unifica los tres tramos con `β = min(1, r²)`. Todo coincide con el recuadro de §2 del informe, incluida la lectura «el factor pasa de cuatro a tres» para `r = 1` y la **mitad** del error (`E_r/2` frente a `E_r` en `weighted_loss`).

**Agudeza.** El método puntual no admite constantes mejores: en `r = 1` la familia `f = g−1` da igualdad en `small_gap` para todo `g`; `(f,g) = (0,1)` da igualdad para todo `r ≤ 1`; `(3,1)` con `r = 2` da igualdad en `mid_gap`; y `c ≤ 2` es exacta en el sitio vacío.

## 3. Cuantificadores

* `Erdos688Prop n ε` conserva el orden fuerte `∃a ∀m ∃p` con `n^ε < p ≤ n`.
* `Barrier` cuantifica sobre elecciones *cheapest*; `Waste` sobre **todas**. El puente `all_iff_cheapest`/`choose_min` es correcto y la construcción de `b` solo toca `T` (la disyunción da `b = a` en `A`, y `occupied_congr` garantiza que minimizar contra `occupied A a` o `occupied A b` es lo mismo).
* `FirstMargin u z v ρ` equivale, como afirma §4 del informe, a: para todo `w < ρ` y todo `n` grande en función de `w`, **toda elección inferior** cumple `M_* ≥ wn`. La equivalencia es legítima: si `a` es *cheapest*, `fee = ∑_{q∈T} min_z gain = M_*(a|_A)`, y `gain_reduce` hace que el mínimo sobre `z < q` sea el mínimo global.
* `holes_eventually` y `holes36` tienen la forma fuerte `∀ᶠ n, ∀ a` (uniformidad en `a` dentro del «eventualmente»), que es la que se necesita para negar `∃a` en `exclude_eventually`. Orden correcto.
* `first_to_loss` **conserva** `ρ`; `loss_margin_back` lo multiplica por `scale(r) = min(1,r²)/factor(r) < 1`. `positive_iff` solo afirma equivalencia de positividad. El informe lo dice así y no sobrevende.

## 4. Umbral y margen

`cut ρ = e^{−1−ρ}`; el umbral crítico para alcanzar `9/25` es exactamente `ρ* = log(25/9) − 1 = 0,0216512475319814…`.

* `spare`: `1 + ρ − log(25/9) ≈ 4,6802·10⁻¹⁰ > 4·10⁻¹⁰`. **Cierto**, con holgura ≈ 0,68·10⁻¹⁰.
* `cut_lt`: `cut ρ = (9/25)e^{−4,68·10⁻¹⁰} ≈ 0,36 − 1,685·10⁻¹⁰ < 0,36 − 10⁻¹⁰`. **Cierto**, holgura ≈ 0,685·10⁻¹⁰.
* Las dos son mutuamente consistentes y el método de prueba es viable: con `x ≈ 1,0216512`, el resto de la serie truncada en 14 términos es ≈ 1,7·10⁻¹¹, un orden de magnitud por debajo de las holguras (≈ 1,9·10⁻¹⁰ en la escala de `e^x` para `spare`, ≈ 1,1·10⁻⁶ para `cut_lt`). Mis cálculos son **manuales**; recomiendo al orquestador una comprobación con aritmética racional o de intervalos certificada.
* `holes36` usa `c = 9/25` y `h = 4·10⁻¹⁰`, que es precisamente el sobrante de `spare`. No es una constante robusta: cualquier `ρ` por debajo de `ρ*` anula ambas conclusiones.

El margen `21651248/10⁹` del informe y los umbrales `3599999999/10¹⁰` y `9/25` **coinciden exactamente** con `below36` y `holes36`.

## 5. Informe frente a teoremas

Coinciden punto por punto: §1 con `FirstSite`/`FirstIdentity`/`FirstRound` (incluido `M + w_A ≤ W` = `fee_le` y la forma de `E_r`); §2 con `compare_loss` y con la retención de `r(r−2)w_A/2` en `twice_loss`; §3 con `FirstChoice`/`FirstFinite` (la cadena `M_* + w_A ≤ min_T W ≤ (C M_* + E_r/2)/β` es correcta: a la izquierda `M ≥ M_*` para cualquier extensión, a la derecha se evalúa en la extensión *cheapest*); §4 con `FirstLimit`, `FirstBands` y `FirstTarget`. El recuento «55 declaraciones de teorema en trece módulos» cuadra con mi conteo (6+2+4+5+5+5+6+2+3+5+4+3+5 = 55).

**Observación estructural no explicitada en el informe.** La cadena que produce las conclusiones numéricas —`first_to_loss` → `holes_eventually` → `exclude_eventually` → `upper_limit` → `below36`/`holes36`— **no usa** `compare_loss` ni `toll`: solo usa `fee_le` (dirección trivial `M + w_A ≤ W`), `all_iff_cheapest`, `append_bands`, `lost_le` y Mertens. Todo el aparato de §2 (identidad, `E_r`, tres tramos, `β`, `C(r)`) sirve **únicamente** a la recíproca `loss_margin_back` y a `positive_iff`. Conviene decirlo: la mejora de 4 a 3 es real pero **auxiliar**, no está en el camino crítico del exponente.

## 6. Reparos

1. **Metadatos.** El informe declara base `d0118ce9…`, copia `b88628d1…` y versiones **49/7/78**, mientras el encargo fija copia `9f0979b2…`, base `13b62824…` y **49/7/80**. Es asunto del orquestador, pero el informe, tal como está, no documenta la instantánea auditada.
2. El informe no señala lo indicado en §5 anterior (la mejora de §2 no interviene en §4). Una lectura rápida sugiere lo contrario.
3. La comprobación de escala de §4 es solo necesaria y su holgura es menor de lo que sugiere el texto: para `u = 0,36`, `z = 0,425`, `v = 1/2` el producto de masas es ≈ 0,026976, pero el techo realista de `M_*/n` no es ese sino ≈ `(1 − u/z)·log(v/z) = 0,152941·0,162519 ≈ 0,024856` (la densidad de puntos ocupados por `A` está esencialmente fijada por Mertens, no por el primer momento). El margen exigido, 0,0216512, es ≈ 87 % de ese techo. Es viable, pero el informe debería dar ese número en lugar del producto de masas.
4. Numéricos al borde de `10⁻¹⁰` (punto 4 anterior): pendiente de comprobación certificada.
5. `sharp_barrier` y `choices_from_small` no se usan aguas abajo; `Barrier`/`Waste` con `d < 0` son enunciados vacíos (inocuo, ya gestionado por `toll_limit` en `loss_margin_back`).
6. Detalles de los que no puedo responder sin compilar: nombres de lemas tipo `ite_eq_left`/`ite_eq_right` en `choose_min`, y la obligación de cocotación en `limsup_le_of_le` dentro de `upper_limit`. Control del orquestador.

## 7. Intento de refutación

Busqué contraejemplos y no hallé ninguno válido:

* **Sin disyunción**, `touch_le_extra` falla (`A = T = {2}`: lado izquierdo 1, `extra = 0`). La hipótesis está presente en todos los usos y `separate` la aporta en las bandas.
* **`v > 1/2`** rompe `toll_limit`: el término `(#T + r#A)²` deja de ser `o(n)`. `Span.top` es esencial, no cosmético; el código admite `v = 1/2` justo en el borde (`n/(log n)²`).
* **`r = 0`** trivializa `compare_loss` (`β = 0`); no es una fuga porque `ratio > 0` bajo `Span`.
* **Casos pequeños** (`n = 6`, `A = {2}`, `T = {3}`) quedan absorbidos por `(#T + r#A)² ≥ 1`; no hay violación.
* **Agudeza**: las familias de igualdad descritas en §2 muestran que `C(r)` y `c ≤ 2` no pueden rebajarse con este esquema puntual, pero no contradicen nada afirmado.
* **Lectura incondicional**: no es posible; `FirstMargin` figura como hipótesis explícita en `below36`, `holes36` y `below_baseline`.

Sanity check positivo: `FirstMargin u z v 0` es demostrable trivialmente (`fee ≥ 0 > n·w` para `w < 0`), de modo que `upper_limit` con `ρ = 0` y, por ejemplo, `u = 0,37 < z < v ≤ 1/2`, da **incondicionalmente** `limsup ε(n) ≤ e^{−1}`. La tubería no es vacía: reproduce la barrera clásica y `ρ` mide exactamente el exceso sobre ella.

## 8. Mejoras frente a resultados auditados

Nuevo y correcto: la identidad exacta `balance`; la cota `R ≤ E_r` sin disyunción; la mejora por integralidad `βW ≤ C(r)M + E_r/2` en los tres tramos (frente a `2(r+1)M + E_r`); la equivalencia cuantitativa `FirstMargin ⟷ LossMargin` con pérdida explícita `scale(r)`; y la aritmética de umbrales `cut_lt`/`spare`. **No** hay mejora incondicional sobre el 688: `limsup ε(n) < 1/e` y `limsup ε(n) < 9/25` siguen siendo condicionales a una hipótesis no demostrada aquí.

## 9. Veredicto

**Favorable con reparos.** La matemática de los trece módulos es, hasta donde la he reconstruido, correcta; los tres tramos, los cuantificadores, el margen `21651248/10⁹` y los umbrales `3599999999/10¹⁰`, `9/25` y `4·10⁻¹⁰` coinciden con los teoremas y con el informe; las dudas de fase 1 quedan resueltas o confirmadas como limitaciones ya declaradas. Los reparos son documentales (metadatos, encuadre de §2, número de escala) y de verificación aritmética certificada, no de validez. **Primer paso siguiente**: fijar `u = 9/25`, `z = 0,425`, `v = 1/2` y atacar la cota inferior de `M_*` por módulo, donde el obstáculo concreto es que `#A² ≈ n^{0,85}` supera la longitud `n/q ≈ n^{0,5}` de cada progresión, pese a que el error agregado `(#T + r#A)²` sí es `o(n)`.
