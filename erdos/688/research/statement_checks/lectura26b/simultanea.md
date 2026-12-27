# B-226 · Lectura ciega suplementaria de `simultaneous`

**Fuente:** `tipos_completos.txt`, SHA-256 `e35156a4…fd1cd`. Base `860bf15e…`, copia `0460aaaf…`, versiones 62/8/101 según el encargo. Es una **lectura parcial**: solo cubre el enunciado y no he visto pruebas. No he ejecutado nada.

## Sentido reconstruido

**Datos.** Hay primos libres U ⊆ P con U ⊆ freePrimes n, es decir, primos de (n/2, n]. Hay una asignación de clases `a` y un reparto `f` que envía cada entero cubierto, `covered n P U a` (huecos de P\U que P sí cubre), a un primo de U cuya clase lo contiene.

**Conclusión.** Existe un emparejamiento `x` fijado **antes** de elegir T, w, M y m. Para todo T ⊆ U y todo sistema de precios sobre P\T, con D = covered n P T a y b = saving + m·lost(P\T):

1. f restringido reparte D dentro de T.
2. |T| + b ≤ |holes n P T a|. Es la cota inferior de huecos antes de usar T.
3. b + |unused| ≤ gain + |finalHoles|.
4. gain ≤ |positive|.
5. Cada primo positivo es doble para (covered U, U). Su fibra en D es exactamente {x p, x p + p}, con w(x p) + w(x p + p) > 1.

## Dependencias aparentes

| Cláusula | Auxiliar previsible |
|---|---|
| `Matching` | `exists_matching` (D = covered U ⊆ Icc 1 n por `covered_subset`) |
| 1 | `restrict_deal` con F = finalHoles n P a. Usa hu: si f i ∈ U ⊆ P cubre i y i es hueco de P\T, entonces f i ∈ T |
| 2 | `before_card`, sin necesidad de reparto |
| 3 | `full_gain`, alimentado por la cláusula 1 |
| 4 | `gain_le_card`. Las cotas w ≤ 1 salen de `Prices.bounds` y T ⊆ freePrimes de T ⊆ U |
| 5 | `positive_pair` con E = covered T ⊆ covered U (`covered_mono`) |

Todas las hipótesis de los auxiliares parecen obtenerse de hu, hu', hf y `Prices`. No detecto ninguna hipótesis ausente.

## Cuestionamientos

- **La simultaneidad es débil.** `positive_pair` vale para *cualquier* `x` con `Matching`. Además, en los dobles, x p queda determinado como el menor elemento de una fibra de dos elementos. La uniformidad en T, w y M no aporta contenido nuevo frente a la conjunción de auxiliares. Es un empaquetado útil, no un refuerzo. Fuera de `doubles`, x es arbitrario y el enunciado no lo usa.
- **Papel de hu.** Sin U ⊆ P, f podría enviar a primos que no están en P, y la cláusula 1 y el término finalHoles quedarían desacoplados. La hipótesis es necesaria y está presente.
- **Precios solo en P\T.** M no se restringe sobre T. Cada primo de T cuesta exactamente 1 dentro de `saving`. Es coherente con la cláusula 2, donde |T| + saving = Σw − Σ_{P\T} M.
- **Ligaduras.** `∀ T ⊆ U, ∀ w M m` sombrea las variables de sección T, w, M y m. El tipo se infiere de `Prices` (ℕ → ℝ, ℝ). `x p+p` se lee (x p) + p. No veo ambigüedad, pero conviene confirmar en Lean que la sección no añade argumentos implícitos espurios.

## Casos extremos

- **U = ∅:** covered n P ∅ a = ∅, porque holes con T = ∅ coincide con finalHoles. Entonces hf es trivial, T = ∅ y las cláusulas 3 y 4 se reducen a b ≤ |finalHoles|.
- **T = ∅:** D = ∅, gain = 0 y |unused| = 0. Queda Σw − Σ_P M + m·lost(P) ≤ |finalHoles|, coherente con `price_weight`.
- **n = 0 o 1:** freePrimes es vacío, o {1} no es primo. Se reduce al caso U = ∅.
- **0 ∈ P\T:** `Prices.pos` falla y la parte universal es vacía. Con 0 ∈ P, `Hit` trata p = 0 como «cubre g 0». Es inocuo, pero conviene registrarlo.
- **m = 0:** desaparece el término de pérdida y las cláusulas siguen siendo coherentes.
- **w fuera de Icc 1 n:** queda sin restricción. Es inofensivo, porque D ⊆ Icc 1 n.

## Relación con el uso aguas abajo

`numerical_pairs` exige un único x válido simultáneamente para las ventanas 92/100 y 75/100 y para pesos distintos (wA, wB). `Demand.pairs` se refiere a doubles(covered P freePrimes). Encaja con `simultaneous` para U = freePrimes n y P = allowed 0 n, siempre que se use `free_allowed` para obtener U ⊆ P a partir de cierto n. `eventual_pairs` cuantifica sobre todo `x` con `Matching`, de modo que basta `exists_matching`. La cláusula de ⊆ en `nested_pairs` no depende de x.

## Conclusión

No veo error en el enunciado, que parece una consecuencia directa de siete auxiliares. Su fuerza no excede la de esos auxiliares.

**Siguiente paso:** en la fase con pruebas, comprobar que la demostración instancia `restrict_deal` con F = finalHoles n P a y que no hay argumentos de sección arrastrados.
