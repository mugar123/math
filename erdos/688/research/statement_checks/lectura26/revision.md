# Dictamen de revisión independiente B-219 · fase 2 · Erdős 688

## 1. Alcance exacto

Revisión matemática de la copia `b2a8b240…` (base `47094141…`, versiones 56/8/92) sobre: las 55 firmas nuevas (`822c6565…`), las 17 firmas auxiliares (`50a5845d…`), mi lectura ciega (`3fdf9fd8…`), los quince módulos completos y el informe de autor (`0abf936d…`). **No he ejecutado nada** ni compilado; no verifico `#print axioms`, cuyas salidas no constan en las fuentes. Compilación, Git, SHA y versiones son del orquestador.

He reconstruido a mano: la desigualdad puntual y su optimalidad, la suma sobre sitios, la identidad `value+defect=together`, el paso a bandas, las tres implicaciones entre márgenes, la cadena al exponente y **todas** las constantes numéricas. Quedan fuera por no estar en las fuentes: `FirstBound`, `FirstIdentity`, `FirstRatio`, `FirstTarget`, `OverlapSync`, `BandLimit`, `RepairScale`, `MenuLoss`, `Blueprint`, y los auxiliares `balance`, `center_error`, `diag_cost`, `charge_mono`, `gain_reduce`, `barrier_waste`, `compare_barrier`, `ratio`, `factor`, `tendsto_band_length_pow` y la definición de `score`. Los insumos analíticos (Mertens vía `tendsto_band_mass`, `tendsto_band_ceil`, `rate_limit`) se reciben como premisas: **no auditados**.

## 2. Dudas de la fase 1: confirmación o corrección

1. **Monotonía en ε.** Resuelta: `cover_of_exponent_le` está en `RealBridge.lean` y es correcta (necesita `1 ≤ n` para la monotonía de `n^ε`). `sup_le_of_no_cover` la usa bien. Retiro la objeción.
2. **`Barrier` (solo sobre `Cheapest`) ⇒ cota para toda `a`.** Resuelta y correcta: `choose_min` construye `b` que coincide con `a` en `A` (gracias a `Disjoint A T`), es `Cheapest` y cumple `fee b ≤ fee a`; `occupied_congr` garantiza que el perfil no cambia. `all_iff_cheapest` es legítimo. Depende de `gain_reduce` (invariancia de `gain` módulo `p`), no suministrado pero evidente.
3. **Definiciones «muertas».** Corregido: `center`, `distSq`, `extra`, `scale`, `factor` se usan en `FirstRound`/`FirstLimit`. No hay truncamiento detectable salvo lo del punto 5.
4. **`v ≤ 1/2`.** Correcto y no apurado: `edge_limit` acota ambas cardinalidades por `#band n 0 (1/2)` y usa `small_card_sq`, que es `π(√n)²/n → 0` por el conteo trivial `n^{1/2}`; el caso `v = 1/2` no requiere ahorro logarítmico extra.
5. **Único hueco real de la fase 2:** `best_score` se enuncia con `score n P g a ≤ score n P g b` para `Best a`, y `score` **no aparece en ninguna fuente**. El uso en `extend` (`unfold score; linarith only [hs]`) solo cierra si `score` es imagen afín *decreciente* de `pay` (p. ej. `-pay`). Es coherente, pero con el material dado no puedo cerrar ese paso. Es la única dependencia estructural del tramo `Ceiling`/`Margin` que queda sin comprobar.
6. **Margen positivo.** Confirmado: en los quince módulos **no hay ninguna declaración** de la forma `∃ ρ > 0, Margin …` ni `LossMargin …`. `example_span` solo exhibe una configuración `Balanced` admisible. Todo el resultado sobre el exponente es condicional, y el informe lo dice.

## 3. `cut_floor` frente a `cut_above36`, y la hipótesis `hu`

**Sí, `cut_floor` requiere `hc` adicional, y es imprescindible.** Las dos afirmaciones no son comparables:

- `cut_above36`: `Balanced` + `9/25 ≤ u` ⟹ `cut(2ρ/5) > 0,3638`, sin `hc`.
- `cut_floor`: `Balanced` + `hc : cut(2ρ/5) < u` ⟹ `cut(2ρ/5) > 0,3642`, sin cota inferior sobre `u`.

`hc` entra por `width → ratio_floor → reach`, que exige `cut σ < u` para deducir `e^{-u/v} < v ≤ 1/2` y `u/v > log 2`. Sin `hc` la conclusión no es derivable con estos ingredientes: `margin_cap` solo da `ρ ≤ target = log²(v/u)/4`, y una banda ancha (`R ≥ 0,3169`) admitiría formalmente `ρ ≥ 0,02511`, es decir `cut(2ρ/5) ≤ 0,3642`. Luego `hc` no es decorativa. **Corrijo expresamente mi lectura ciega**, donde escribí que `cut_floor` «subsume a `cut_above36` con menos hipótesis»: es falso, cambia una hipótesis por otra.

El reparto de cobertura es nítido y además complementario: para `u ∈ [0,36; 0,3638]`, `cut_above36` fuerza `cut(2ρ/5) > 0,3638 ≥ u`, es decir **`hc` falla siempre** y `upper_limit` nunca es aplicable; para `u > 0,3642`, `cut_floor` acota cualquier conclusión obtenible. Como `hc` es exactamente la hipótesis de aplicabilidad de `upper_limit`, `cut_floor` es la forma correcta del enunciado de obstrucción, y `cut_above36` queda como caso auxiliar (no redundante lógicamente, sí prescindible para la tesis del §4 del informe).

**`hu : exp(-1) ≤ u` en `below_baseline`.** Se usa *solo* para producir `hcut` en `upper_limit`, vía `cut(2ρ/5) < e^{-1} ≤ u`. Es suficiente y natural, pero **no mínima**: la hipótesis exacta es `hc`. No puede suprimirse: el argumento de huecos excluye exponentes `c` con `cut ρ < c ≤ u`, y si `u ≤ cut ρ` no hay ningún `c` admisible y no se concluye nada (ejemplo: `u = 0,1`, `v = 1/2`; `loss_cap` limita `ρ ≤ log 5 + 0,2 − 1 ≈ 0,809`, muy lejos del `ρ > 3,26` que haría falta). Tampoco puede rebajarse a `9/25 ≤ u`, por lo dicho arriba. El margen de debilitamiento es el intervalo `u ∈ [0,3642; e^{-1})`, y solo con `ρ > (5/2)·log(e^{-1}/u)`; en `u = 0,3642` eso exige `ρ ∈ (0,024992; 0,02511]`, una franja ínfima. Es decir: `hu` es prácticamente óptima en la práctica, aunque formalmente mejorable.

## 4. Los tres tramos y los cuantificadores

Las bandas son `X=(u,j]`, `Y=(j,z]`, `T=(z,v]` en escala `log p/log n`. `Balanced` impone `ratio u j z = 1` y `ratio u z v = 1`, o sea `log(j/u)=log(z/j)=s` y `log(v/z)=log(z/u)=2s`: masas límite `s, s, 2s`, **como dice el informe**, y `target = 4s² = log²(v/u)/4`. Las dos condiciones `ratio = 1` son exactamente las que anulan los cuadrados `n(w_T − w_A)²` en `toll_limit`, usadas en `low_limit`; sin ellas `low` no converge a `target`. Verificado.

Aritmética del encaje de `low`: de `defect_round`, `defect ≤ (5·lost + 3·toll₁ + toll₂)/2`, y de `value_estimate`, `value ≥ n·mass − n·edge − defect`; esto da exactamente `n·low ≤ value + (5/2)·lost` (`lower_estimate`). `upper_estimate` es `value + fee ≤ n·high`. Ambas valen **para toda `a` y todo `n ≥ 1`**, con errores independientes de las clases: la uniformidad que reclama el informe es real.

Cuantificadores: `Margin ≡ ∀w<ρ, ∀ᶠ n, ∀a (Maximal), value ≤ n(target−w)`; `ceiling_iff` (con `0<p` en `T` y disyunción) lo convierte en `∀a`. El umbral en `n` depende de `w`: es un enunciado de tipo *liminf*, no uniforme; correcto y así se usa. En `margin_to_loss` el orden `∀d<2ρ/5 → ∀ᶠ n → ∀a` se obtiene limpiamente interponiendo `w` entre `5d/2` y `ρ`; en `first_to_margin`, entre `d` y `ρ`. Ambos interpolados son correctos y las constantes `2/5` y `1/3` (vía `scale 1 = 1/3`, `factor 1 = 3`) coinciden con el informe. La composición contrae (`ρ → 2ρ/15`), sin circularidad.

Comprobaciones puntuales de la desigualdad maestra: igualdad en `(x,y,b)=(1,1,1)` (ambos lados 2) y en `(0,0,1)`; `tilted` es correcta (`(b−2d)² ≥ 0` cubre el caso `2b>3d`); los casos `b=0,1` y `d∈{0,1}` del `local_bound` cuadran uno a uno con el §2 del informe. `total_coeff` con `(k,0,2k)` y `best` con `(1,1,1)` son correctos: `1 ≤ 2c−2(p+q)` y `p+q ≥ 2` dan `c ≥ 5/2`, alcanzado.

## 5. Informe frente a teoremas: margen y umbral

Coinciden en todo lo sustantivo. Contrastes verificados a mano:

- `span_cap`: `v/u ≤ 25/18`, `log(25/18) = 0,32850 < 0,33` (la serie de 6 términos da `e^{0,33} > 1,39096 > 1,38889`), y por media aritmético-geométrica `target ≤ 0,027225 < 11/400`. Correcto.
- `cut_above36`: `2ρ/5 < 0,011`, `e^{-2ρ/5} > 0,989`, `0,989/e > 0,3638405`. Correcto (holgura 4·10⁻⁵).
- `width`: `R − R²/10 < 1 − log 2 = 0,3068528`; la raíz exacta es `R* = 0,3168955`, luego `R < 0,3169` es **cierto por 4,5·10⁻⁶**.
- `exp_floor`: `e^{-1-0,3169²/10} = 0,3642036 > 0,3642`, **cierto por ≈3,4·10⁻⁶** (rectifico mi cifra de fase 1, que daba 3,5·10⁻⁷). La ruta racional `e^{-a} ≥ (1−a/16)^{16}` con `a = 0,01004236` da `0,9900049 > 0,3642·e = 0,9899982`: válida con holgura 6,7·10⁻⁶.

Las constantes `0,3169` y `0,3642` son por tanto **casi exactamente óptimas** para este argumento; cualquier reajuste de una propaga a la otra. El informe no exagera: el techo del método es `0,3642` y la referencia `e^{-1}=0,367879`, ventana de 0,0037.

Un matiz de redacción: el recuadro del §4 («0,3642 < …») se enuncia sin hipótesis; el texto circundante sí explicita «la exigencia de que el corte sea menor que `u`». Convendría trasladar `hc` al propio recuadro, ya que es lo que distingue `cut_floor` de un enunciado incondicional falso.

## 6. Reparos, contraejemplos e intento de refutación

- **No hay contraejemplo.** Los ataques que intenté fallan todos: valores de frontera de `gap`/`reward` (`gap 0 0 = 0`, `gap(2,1)+reward(2,1)=3`), casos extremos de `local_bound` (probados arriba), vacuidad de `Barrier` con `0 ∈ T` (imposible: `prime_mem`), `Cheapest` sin disyunción (suministrada por `separate`), y la posible incompatibilidad entre `cut_floor` y `below_baseline` (la ventana `(0,3642; 0,36788)` es no vacía).
- **Resta natural truncada.** `lost` y `charge` son `∑ max(deg−1,0)`; es la lectura que hace falta para casar con `local_bound`, y así se usa. Sin incidencia, pero el nombre engaña.
- **Parámetro `z` redundante** en `loss_holes`, `loss_exclude`, `loss_upper`: solo se usan `hs.pos`, `hs.low`, `hs.high`, `hs.top`; bastaría `0<u<v≤1/2`. Cosmético.
- **`epsilonFunction` en `n ∈ {0,1}`** vale 0 por convenio (`sSup ∅`), irrelevante para los `limsup`.
- **Obstrucción conceptual, no defecto:** `positive_iff` muestra que `Margin > 0` es **equivalente** a `LossMargin > 0`. El perfil armónico reformula el problema, no lo debilita; el déficit positivo sigue siendo la dificultad entera. El informe lo admite en §5.

## 7. Mejoras propuestas (no son resultados auditados)

1. Sustituir `hu` por `hc` en `below_baseline`, dejando `exp(-1) ≤ u` como corolario.
2. Incluir la definición de `score` en el paquete, o reescribir `best_score` en términos de `pay`, para cerrar el único hueco del §2.5.
3. Añadir el corolario cuantitativo de `example_span`: con `u=0,37`, `r=21/20`, es `R=0,19516` y `target=0,009522`, luego **incluso un margen máximo daría a lo sumo `limsup ε ≤ 0,36648`**; con `v=1/2` y `u=0,37`, `≤ 0,36456`. Útil para calibrar el esfuerzo.
4. Eliminar `z` de los tres enunciados del §6 y marcar `cut_above36` como auxiliar de `cut_floor`.

## 8. Veredicto

**Favorable con reservas acotadas.** Dentro del material suministrado, las 55 declaraciones son coherentes, las hipótesis son completas y necesarias donde las he podido rastrear, los cuantificadores están en el orden fuerte, los tres tramos y las masas `s,s,2s` son correctos, y las cuatro barreras numéricas son ciertas con holguras de entre 4·10⁻⁵ y 3·10⁻⁶. `cut_floor` **sí** exige `hc` respecto de `cut_above36` y no la subsume (corrijo mi fase 1); `hu` en `below_baseline` es indispensable pero no mínima. El informe de autor coincide con los teoremas, incluidos el margen `2ρ/5` y el umbral `0,3642`, y no reclama ningún margen positivo, que efectivamente **no está demostrado en ninguna parte**: todo el resultado sobre el exponente es condicional. Reservas: el paso `extend`/`best_score` no cerrable con las fuentes dadas, y los insumos analíticos y de `First*` no auditados en esta ronda. Primer paso siguiente: suministrar `score`, `gain_reduce` y `compare_barrier` para cerrar el tramo `Ceiling`, y después auditar `toll_limit` y `tendsto_band_ceil`, de los que depende toda la uniformidad.
