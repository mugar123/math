# Lectura independiente del lote 280, primera fase

La base de esta lectura son exclusivamente las declaraciones de `tipos.txt` y `premisas.txt` de `research/statement_checks/lectura32/` en el HEAD `f7411cf846e3bb4dcfc9132466e3a3c0ccd7c6af`. Las huellas SHA256 de las entradas son las siguientes.

| Archivo | SHA256 |
| --- | --- |
| `tipos.txt` | `40ae9072832839c0e034e5950760a476733ee5240d1e5538da927cd1e15d2b5f` |
| `premisas.txt` | `fb5a15680a9797b8a5c1702db62b81eec8d27957592e53dc11dcfd16b1f43197` |

Leo los tipos como enunciados. Los dos textos permiten identificar conclusiones e hipótesis, pero no comprobar cuerpos de pruebas, axiomas utilizados, dependencias efectivas ni compilación.

## Objeto de las cotas

Para un natural n y un real r, `Erdos688Prop n r` pide una función A de naturales a naturales tal que para **cada** entero natural m de 1 a n exista un primo p con n^r < p ≤ n y A(p) congruente con m módulo p. Se fija una elección por primo antes de recorrer los m. El primo testigo puede depender de m. La elección puede depender de n y r. `epsilonFunction n` es el supremo real de los r admisibles. No se afirma que se alcance. Escribo L para el límite superior de esa función cuando n tiende a infinito. Una cota estricta de L no identifica su valor ni afirma convergencia.

En las definiciones auxiliares, `Blueprint.IsPrime` exige p ≥ 2 y descarta divisores naturales distintos de 1 y p. `testPrime` ensaya los divisores de 2 a p−1. `Admissible` combina la primera noción con n⁹ < p²⁵ y p ≤ n. `primes` filtra de 0 a n con la prueba booleana y esa desigualdad de potencias, correspondiente al corte 9/25. `hits` conserva las entradas de una lista con residuo coincidente y `total` cuenta su longitud, con multiplicidades. `mods` usa primos en (p,L₀] y `covered` cuenta cada posición cubierta de [1,L₀] una sola vez como elemento de un conjunto. Estos tipos auxiliares no incluyen aquí un certificado de cobertura ni un teorema que identifique todos los tests con `Nat.Prime`.

## El mínimo sobre elecciones

Escribo I = [1,M] en los naturales y B = `band M a b`. Por `mem_band`, B consta exactamente de los primos con M^a < p ≤ M^b. Los pisos naturales de la definición respetan estos extremos. `sites a b M z` es la unión dentro de I de las clases z(p) módulo p para p en B. Se cuenta cada sitio una vez aunque lo alcancen varios primos. Aquí interesa la **menor** cardinalidad que puede producir cualquier z, sin exigir que cubra I.

- `minimum` es el ínfimo natural de esas cardinalidades. Las premisas `attained` y `minimum_le` dan realización y minimalidad para cada M.
- `fraction` divide ese mínimo por M en los reales. Está entre 0 y 1. Para M = 0 se aplica la convención de división de Lean. `density` es el límite inferior de estas fracciones, con la minimización efectuada en cada M.
- `Uniform a b δ` significa que existe un umbral de M a partir del cual **todas** las elecciones z cubren al menos δM sitios. El umbral es común a las elecciones. Implica δ ≤ `density a b`. Según `le_density_iff`, esta última desigualdad equivale a `Uniform a b d` para todo real d < δ, con umbral que puede depender de d. No autoriza en general a tomar d = δ.

## Divisor fijo y coste exacto

Para cualquier conjunto finito T de naturales, sea P(z) el producto de z−x sobre x en T, evaluado en enteros. `value` toma su valor absoluto natural. Como P(−1) es no nulo, `divisor` forma el mcm de los divisores naturales de |P(−1)| que dividen todos los valores. Los tipos caracterizan el resultado D(T) como entero natural positivo tal que d divide D(T) si y solo si d divide P(z) para todo entero z. Incluye evaluaciones negativas y ceros del polinomio. Para T vacío el producto vale 1.

`fiber` separa los x de T congruentes con c módulo p. `least` es la menor cardinalidad sobre c natural, alcanzada y acotada por cada fibra. Si se denota por l ese mínimo, p·l ≤ |T| y, para p > 0, p^l divide D(T). Para p primo resulta l ≤ νₚ(D(T)), donde νₚ es el exponente en la factorización. La ausencia de una clase da νₚ(D(T)) = 0 sin restricción de tamaño.

Hay que distinguir los alcances de las afirmaciones de igualdad. Si |T| < p², `lift_missing` proporciona z natural menor que p², fuera de T y en una fibra mínima. Para p primo y x,z distintos menores que p², el orden de |z−x| es 1 si coinciden módulo p y 0 en otro caso. Para evaluar el producto con `value_order` se exige además que todos los x de T estén bajo p² y que z no esté en T. `order_eq` da νₚ(D(T)) = l para p primo, T contenido en I y M < p². La sola cota de cardinalidad de `lift_missing` no sustituye esas condiciones.

`orderSum` suma los νₚ(D(T)) en B. El coste de S es |S| más esa suma para T = I ∖ S. Para cualquier S finito el coste domina `minimum`. Si S es el conjunto de sitios de una elección z, la suma se anula y el coste vale |S|. Por `minimum_isLeast` y `minimum_eq`, el mínimo de cobertura es exactamente el menor coste de un S contenido en I, alcanzado. Esta identidad no exige M < p² en la banda ni afirma que todo minimizador sea de la forma `sites`.

## De los órdenes a las hipótesis asintóticas

`part` es el producto positivo de p elevado a νₚ(D(T)) en B. Su logaritmo es la suma de esos órdenes ponderados por log p. Si M > 0 queda entre `orderSum` multiplicada por a log M y por b log M. Para todo T contenido en el complemento de los sitios de una elección, la parte vale 1. En sentido inverso, `log_lower` da una cota cuantitativa si M > 0, a ≥ 0 y toda elección cubre al menos δM sitios en ese M. Para |S| ≤ εM, el logaritmo de la parte de I ∖ S es al menos a(δ−ε)M log M.

Los tres predicados siguientes tienen parámetros reales fijos y exigen sus desigualdades para **todo** M natural suficientemente grande y para **todos** los conjuntos indicados en ese M. Los umbrales preceden a la elección del conjunto.

| Predicado | Conjuntos cuantificados | Desigualdad exigida |
| --- | --- | --- |
| `Budget a b ε η` | S ⊆ I, con \|S\| ≤ εM | log de la parte en B de D(I ∖ S) ≥ ηM log M |
| `Total ε γ` | S ⊆ I, con \|S\| ≤ εM | log D(I ∖ S) ≥ γM log M |
| `Slice t γ` | T ⊆ I, con \|T\| = ⌊tM⌋₊ | log D(T) ≥ γM log M |

Para a ≥ 0, `Uniform a b δ` da `Budget a b ε (a*(δ-ε))`. Un presupuesto con η > 0 da `Uniform a b ε` y densidad al menos ε. Para a > 0 se caracteriza δ ≤ densidad mediante **para todo** ε < δ **existe** η > 0 con ese presupuesto. η puede depender de ε. En particular, densidad positiva equivale a la existencia de ε y η ambos positivos con presupuesto. No se obtiene su existencia solo de la equivalencia.

`dvd_difference` conserva la divisibilidad común de los valores de una función entera al iterar diferencias hacia delante de paso 1. Se enuncia D(T) ∣ |T|! y, para T ⊆ I, D(T) ∣ M!. `log_divisor` descompone el logaritmo completo por factores primos. Las premisas acotan νₚ(n!) entre n/p−1 y n/(p−1), la suma de log p/(p(p−1)) hasta n por 2 para n ≥ 1 y el error de la suma de log p/p hasta X respecto de log X entre −3 y log 4 para X ≥ 1. `head_upper` acota la contribución a log D(T) hasta X por |T|(log X + log 4 + 2). Para a ≥ 0, M ≥ 1 y T ⊆ I, resulta

    log D(T) ≤ |T|(a log M + log 4 + 2) + log(part a 1 M T).

También se da la versión con M en lugar de |T|. Así, con a ≥ 0, `Total ε γ` da `Budget a 1 ε η` si a + η < γ y densidad en (a,1) al menos ε si a < γ. La banda aquí termina en exponente 1.

Para M ≥ 1 y a,t ≥ 0, si alguna elección en esa banda cubre estrictamente menos de (1−t)M, `witness_of_small` produce T ⊆ I de tamaño ⌊tM⌋₊ con log D(T) ≤ tM(a log M + log 4 + 2). El tipo no exige explícitamente que el testigo esté en el complemento. Si `Slice t γ` y at < γ, esa cota superior es incompatible para M grande con la inferior de la sección. Se deducen `Uniform a 1 (1-t)` y densidad al menos 1−t. El piso es natural y el tamaño exigido es exacto. Fuera de 0 ≤ t ≤ 1 hay que vigilar la truncación o la vacuidad. Tampoco se debe atribuir contenido positivo a una cota con ε negativo cuando no hay S admisible.

## Conclusiones condicionales y precisión numérica

Sea e = exp(1). Las definiciones auxiliares `wt` y `kernel` son log(p)/p y ese peso dividido por la diferencia entre el argumento real y log p. Para v = a/(1+a) y s = a/(1+a−δ), `tailGain` vale G = log(s/v) − ((1−δ)/a) log((1−v)/(1−s)). `improvedCut` es exp((−1−δ log v−G)/(1−δ)). Estas definiciones por sí solas no imponen restricciones de dominio. La premisa `improved` exige 1/(e−1) ≤ a < b ≤ 1 y 0 < δ ≤ densidad. Da L ≤ `improvedCut a δ` < exp(−1−δ log(v/exp(−1))) ≤ exp(−1).

Los enunciados finales dan las siguientes condiciones suficientes para L < exp(−1).

- Un `Budget` con ε,η > 0 y 1/(e−1) ≤ a < b ≤ 1. La variante desplazada admite 0 < a < b ≤ 1 con (1−ε)/(e−1) < a. Son las variantes de `strict` y `shifted` con la densidad obtenida del presupuesto.
- Un `Total` con ε,γ > 0 y (1−ε)/(e−1) < γ. La variante clásica exige ε > 0 y γ ≥ 1/(e−1).
- Un `Slice` con 0 < t < 1 y t²/(e−1) < γ.

Para los cortes numéricos hay tres implicaciones distintas.

1. `Budget (3/4) (99/100) (10504/100000) η` con η > 0 da L < 9/25. Las premisas incluyen tanto la cota del corte mejorado como el criterio de densidad para esa banda.
2. `Total (10504/100000) γ` con γ > 3/4 da L < 9/25. Su vía por densidad tiene extremo superior 1. La expresión del corte mejorado no depende de b.
3. `Slice (6/7) γ` con **γ > 4/7** da **L < 359986/1000000**, estrictamente menor que 9/25. En efecto, a = 2/3 y t = 6/7 dan at = 4/7 y 1−t = 1/7. La banda llega a 1 y la premisa `cut_seventh` usa exactamente ese a y esa fracción. El tipo no incluye el caso γ = 4/7.

Las cotas superiores factoriales y las identidades finitas no suministran por sí mismas las cotas inferiores uniformes requeridas. En estas entradas no aparece una demostración de la existencia de parámetros que satisfagan esos criterios numéricos, de una cota estricta incondicional para L ni de un resultado para cada n individual. Un ejemplo finito, una sucesión de tamaños favorables o una sola elección por tamaño tampoco satisfarían los cuantificadores de las hipótesis.
