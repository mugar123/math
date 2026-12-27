# Informe de revisión independiente — B-159, versión cf7ce4df, lectura de las firmas

## 0. Advertencia metodológica

No dispongo de las pruebas ni del informe del autor, sólo de las definiciones y de cinco firmas. Todo lo que sigue es análisis del **significado de los enunciados tal como están escritos**, no de su verdad ni de su demostrabilidad. No he ejecutado Lean ni he comprobado que el conjunto compile.

## 1. Lo que dicen las definiciones

**`testPrime p`.** Es `2 ≤ p` y `∀ j ∈ {2,…,p-1}`, `p % j ≠ 0` (pues `List.range' 2 (p-2)` recorre `2,3,…,p-1` cuando `p ≥ 2`). Para `p = 2` el rango es vacío (`p-2 = 0`) y da `true`; para `p = 3`, rango `{2}`, da `true`. Es, pues, un test de primalidad correcto sobre ℕ, pero *booleano y distinto de `Nat.Prime`*: ésta es la primera trampa del conjunto, porque `primes` usa `testPrime` y `band` usa `Nat.Prime`. Sin un lema puente (que el nombre del fichero `PrimeBridge.lean` sugiere pero que no aparece entre las firmas dadas) ambos mundos no están identificados en el material que tengo.

**`primes n`.** Primos `p ≤ n` con `n⁹ < p²⁵`, es decir `p > n^{9/25}` en el sentido exacto entero. Extremo superior `n` incluido; extremo inferior estricto. No hay cota superior del tipo `n^{16/25}`: `primes n` llega hasta `n`.

**`hits`, `total`, `holes`.** Fijada `a : ℕ → ℕ`, digamos que `p` *incide* en `m` si `a(p) ≡ m (mod p)`. Entonces `holes n a` es la lista de `m ∈ {1,…,n}` (ojo: `1..n`, no `0..n-1`) sin ningún primo incidente en `primes n`. Es la criba tipo Erdős–Jacobsthal: `a` juega el papel de elección de clases residuales y los *holes* son los enteros no cubiertos.

**`band n u v`.** Primos en `(⌊n^u⌋, ⌊n^v⌋]`, con suelos de potencias reales. Obsérvese: `lower n = band n (9/25) (89/200)` y `upper n = band n (89/200) (16/25)`. **`middle` está definida pero no aparece en ninguna de las cinco firmas**, y además `upper` *no* empieza donde acaba `middle` sino donde empieza `middle`: `middle = band n (89/200) (1/2)` está contenida en `upper`. No hay disyunción entre `middle` y `upper`; sí la hay entre `lower` y `upper`, por ser intervalos `Ioc` consecutivos con el mismo punto de corte `⌊n^{89/200}⌋`.

**`rank A p`** = número de elementos de `A` que son `≤ p`; para `p ∈ A` es la posición de `p` en el orden creciente, empezando en 1.

**`good i h`** = `4 ≤ i ∧ 4 ≤ h ∧ 10 ≤ i+h`. **`corners n A B`** = pares `(p,q) ∈ A × B` con `p` al menos cuarto de `A`, `q` al menos cuarto de `B`, suma de rangos al menos 10, y `p·q ≤ n`. Es un conjunto de *pares*, no de conjuntos de diez primos.

**`points n a m`** = `corners n (incident (lower n) a m) (incident (upper n) a m)`: pares de primos incidentes en `m`, uno bajo y otro alto, con producto `≤ n` y rangos suficientes *dentro de los conjuntos incidentes*, no dentro de `lower n`/`upper n`.

**`groups n a m`** = pares `(U,V)` de subconjuntos de los incidentes bajos/altos con `|U| ≥ 4`, `|V| ≥ 4`, `|U|+|V| = 10` y `p·q ≤ n` para todo `p ∈ U`, `q ∈ V`. Nótese que `|U|+|V| = 10` junto con ambas `≥ 4` fuerza `(|U|,|V|) ∈ {(4,6),(5,5),(6,4)}`.

**`collections n a Z`** = unión *de los pares* `(U,V)` sobre `m ∈ {1,…,n} \ Z`. Al ser `biUnion` sobre un `Finset (Finset ℕ × Finset ℕ)`, **se identifican los pares que provienen de `m` distintos**: la cardinalidad cuenta pares `(U,V)` distintos, no incidencias `(m,U,V)`. Ésta es la segunda trampa importante.

**`sites n a`** = los `m ∈ {1,…,n}` que admiten al menos un grupo.

## 2. Qué se puede concluir del conjunto

Las cinco firmas son todas de la forma «para todo `K`, eventualmente en `n`, para toda `a` y todo `Z` admisible…». Los cuantificadores sobre `a` y `Z` están **dentro** del `∀ᶠ n`, lo cual es la forma fuerte: el umbral en `n` es uniforme en `a` y `Z`, dependiendo sólo de `K`.

Hipótesis recurrentes: `Z ⊆ [0,n]` (sólo `∀ m ∈ Z, m ≤ n`; no se exige `1 ≤ m`), `|Z|² ≤ K²n` (es decir `|Z| ≤ K√n`), y en cuatro de ellas `50000·|holes| ≤ n`, o sea *pocos holes*.

Como cadena, el conjunto es coherente: `eventual_margin` da una desigualdad de margen que combina holes y esquinas; `eventual_corners` la convierte, bajo «pocos holes», en una cota inferior `n/16000` para el número total de esquinas fuera de `Z`; `eventual_groups` da la misma cota para los pares-grupo; `eventual_ten_sets` empaqueta lo anterior en conjuntos `P` de diez primos con `P = U ∪ V`, `|P| = 10`, todos incidentes en un mismo `m ∉ Z`, `m ∈ [1,n]`, con `U` en la banda baja y `V` en la banda alta, y productos cruzados `≤ n`. `eventual_sites` es de distinta naturaleza: concluye `K²n < |sites|²`, o sea `|sites| > K√n`, **y no tiene hipótesis sobre `Z`**; es la que permite afirmar que ningún `Z` admisible puede cubrir todos los sitios.

Lo que **no** se sigue: nada sobre `middle`; nada que ligue `primes n` con `lower n ∪ upper n` (dominios de primalidad distintos y rangos distintos: `primes` llega a `n`, las bandas a `n^{16/25}`); ninguna conclusión sobre el problema de Erdős 688 propiamente dicho, pues no aparece el enunciado final; y ninguna cota *superior* de ningún tipo.

## 3. Puntos fáciles de malinterpretar

1. **`P.card = 10` con `P = U ∪ V`** no se deduce de `|U|+|V| = 10` salvo que `U ∩ V = ∅`; aquí la disyunción de bandas la garantiza, pero el enunciado la afirma *además*, y conviene leer `P.card = 10` como dato independiente, no redundante.
2. En `eventual_ten_sets` las cotas de banda son **reales y exactas** (`n^{9/25} < p ≤ n^{89/200}`), no con suelos; es un enunciado más limpio que `band`, y en los extremos difiere en principio de `Finset.Ioc ⌊·⌋ ⌊·⌋`.
3. `∃ m ∈ Icc 1 n, m ∉ Z` usa `Icc 1 n`, mientras `interval n` usa `List.range' 1 n |>.toFinset` = `{1,…,n}`: coinciden, pero son presentaciones distintas.
4. `T` sólo cumple `n ≤ 16000·|T|`; **no** se afirma que los `P ∈ T` sean distintos como configuraciones con su `m`, ni que `m` sea el mismo o distinto entre ellos.
5. `rank` se calcula sobre los conjuntos *incidentes*, no sobre las bandas completas.
6. `eventual_sites` cuantifica `∀ a` sin `Z`; mezclar su `K` con el `K` de las otras requiere cuidado.
7. `holes` es una `List` con posible repetición nula pero `length` sobre `range'` sin duplicados: correcto, aunque `interval` sí pasa por `toFinset`.
