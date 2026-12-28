# Lectura independiente de los tipos 31

Lectura previa al cotejo. Solo he consultado los dos textos indicados y la identidad de la rama. El punto de partida es `f55b093af18777b9f70c6cc486bdd9a1d9556af7`. Las huellas SHA-256 de los bytes leídos coinciden con las recibidas.

| Texto en este directorio | SHA-256 |
| --- | --- |
| `tipos.txt` | `667f0ef868100075462d600171fd8e384481be67df0081948db4a641098d2587` |
| `premisas.txt` | `97f7625c6557c1c9001fa5b8ff518b28073039ccc572805a687d818c646c0035` |

## Objetos y orden lógico

Escribo [N] para los naturales de 1 a N, inclusive. Todas las asignaciones son funciones de los naturales a los naturales, sin condición de coherencia entre primos. Un acierto en i por p significa igualdad de los restos de i y del valor de la función en p. Para n natural y x real, `Erdos688Prop n x` pide una asignación que, para **cada** i de [n], tenga al menos un acierto por un primo que satisfaga n^x < p ≤ n. La misma asignación sirve para todo [n] y el primo puede variar con i. `epsilonFunction n` es el supremo real de los x con esa propiedad. La conclusión que aparece es sobre su límite superior cuando n tiende a infinito. No presupongo que el supremo se alcance ni que el límite exista.

Escribo P(N,u,v) para `band N u v`. Es el conjunto de primos de (⌊N^u⌋₊,⌊N^v⌋₊], o equivalentemente N^u < p ≤ N^v según `mem_band`. Los exponentes son reales. `sites a b M z` es la unión dentro de [M] de las clases que z elige para P(M,a,b). Sea U(M,a,b,z) su cardinal. `minimum` es el ínfimo natural de estos cardinales sobre z. `attained` y `minimum_le` afirman que hay un minimizador para cada a,b,M y que el valor mínimo acota inferiormente todo U. La función minimizadora puede cambiar con M. `fraction` divide el mínimo por M en los reales, incluso en M=0 con la convención de Lean. `fraction_bounds` da [0,1] en todo M. D(a,b) = `density a b` es el límite inferior de **estas fracciones**.

`Uniform a b δ` significa que existe M₀ tal que para todo M ≥ M₀ y todo z vale U(M,a,b,z) ≥ δM. Implica δ ≤ D. El recíproco exacto de `le_density_iff` es

    δ ≤ D(a,b)  ↔  para todo real d < δ existe M₀(d) tal que
                    para todo M ≥ M₀(d) y todo z, U(M,a,b,z) ≥ dM.

No se concede el extremo d=δ, una cota para un único z ni una densidad promedio. Tampoco hay en esos tipos una demostración de positividad de D para ninguna banda concreta.

## Conteos y premisas

- `IsPrime` exige p ≥ 2 y que todo divisor natural sea 1 o p. `testPrime` prueba p ≥ 2 y la ausencia de divisores de 2 a p−1. `primes n` filtra 0,…,n por ese test y n⁹ < p²⁵. `testPrime_iff`, `mem_primes` y `primes_nodup` identifican la lista sin repeticiones con `Admissible`. `smallPrimes` añade p² ≤ n. Para n > 1 los conjuntos de ambas listas son P(n,9/25,1) y P(n,9/25,1/2), respectivamente. `band_inside` permite incluir una banda en otra para n ≥ 1 si el extremo inferior exterior es menor o igual y el superior exterior mayor o igual.
- `hits` filtra una lista por los aciertos, `total` toma su longitud y `degree` cuenta aciertos en un conjunto. `degree_hits` los identifica al pasar de lista sin repeticiones a conjunto. `redundancy` suma sobre [n] los excesos de `total` para la lista de primos admisibles. `lost` hace lo mismo para `degree` en cualquier conjunto P. En ambos la resta de 1 es natural y se trunca en 0. `missing` recoge los puntos de grado cero y `nominal` suma (n+p−1) div p sobre el conjunto convertido a lista. Para p positivos son techos de n/p. `lost_le_partial` expresa monotonía bajo inclusión. `lost_le` da n + lost ≤ nominal + |missing| con módulos positivos. Una cobertura completa para x deja vacío `missing` para P(n,x,1) por `missing_empty`.
- `mods L p` son los primos p < q ≤ L y `covered L p b` sus aciertos en [L]. `Hit` es el predicado de algún acierto y `missed X P g` su complemento en X por `mem_missed`. `rowActive` cuenta m de [n] acertados por p y por algún q de `mods (n div p) p`. Para p en `smallPrimes n`, las premisas dan p primo, p ≤ n div p, (n div p)⁹ < p¹⁶ y M ≤ n div p si M² ≤ n. `Local.transfer` da una asignación en esa longitud con cardinal cubierto ≤ `rowActive`. `sum_active` acota la suma de esas filas por la redundancia. `residue_surj` produce para cada resto buscado t un i < p con f(i) ≡ t si p > 0 y la congruencia de imágenes implica congruencia de argumentos.
- `mertens_explicit` acota por 3 el valor absoluto del error en la suma de log p / p hasta X frente a log X, para X ≥ 1. `abs_sum_inv_sub_log_log_le` convierte una cota C ≥ 0 para dicho error en todo [x,y], con 1 < x ≤ y, en un error absoluto ≤ 2C/log x para la suma de 1/p en (x,y] frente a log log y − log log x. Para 0 < u < v, `tendsto_band_mass` da límite log(v/u) de la suma recíproca. Si v ≤ 1 también se da ese límite para la suma de techos dividida por n sobre listas sin repetición que representen P(n,u,v) para n > 1.
- `sup_le_of_no_cover` permite pasar de exclusión a cota superior del supremo con n ≥ 1 y exponente no negativo. `sup_nonneg` da la cota inferior 0 para n ≥ 1. No hace falta resolver aquí el caso n=0.

## De una fracción local a una pérdida global

Para z, P y p dados, `charged n P z p` cuenta en [n] los m acertados por p y además por **algún** q de P mayor que p. No exige p ∈ P en la definición. `sum_charged` identifica la suma sobre p ∈ P con `lost`. Espero que cada m de grado k positivo aporte k−1 veces, una por cada acierto salvo el mayor.

Para n ≥ 1, p primo y p ≤ n^v, `length_bounds` da n^(1−v) ≤ n/p < M donde n/p es real y M = (n div p)+1. Si 0 < a, b ≤ 1 y v ≤ a/(1+a), `scale` añade que todo q ∈ P(M,a,b) cumple p < q ≤ n. El nuevo `RowFraction.transfer` es para p > 0 y cualquier conjunto Q de primos mayores que p contenidos en P. Para cada z existe una asignación y tal que la unión de aciertos de Q con y en [M] tiene cardinal ≤ charged + 1. Aquí no se restringe p a los primos pequeños anteriores. Se admite perder una posición por fila.

Defino L(n,u,v,d) = d ∑_{p∈P(n,u,v)} 1/p − |P(n,u,v)|/n. `finite_charged` da nL ≤ suma de `charged` en P(n,u,v), usando como conjunto de testigos P(n,c,1), para todo z. Exige n ≥ 1, 0 < a, b ≤ 1, v ≤ a/(1+a), d ≥ 0, c ≤ u y U(M,a,b,y) ≥ dM para todo M natural ≥ n^(1−v) y todo y. `tendsto_lower` da L → d log(v/u) si 0 < u < v ≤ 1.

Para 0 < a, b ≤ 1, 0 < u < v ≤ a/(1+a), 0 < δ ≤ D(a,b) y w < δ log(v/u), `charged_lower` y `loss` dan eventualmente en n y **simultáneamente** para todo c ≤ u y todo z que nw es estrictamente menor que esa suma y que la pérdida de P(n,c,1), respectivamente. La holgura en w permite usar un d positivo estrictamente menor que δ.

## Huecos, exclusión y primer umbral

Para 0 < c < 1 fijo, si para cada w < ρ eventualmente para todo z la pérdida de P(n,c,1) es > nw, entonces para cada r < 1+ρ+log c eventualmente para todo z hay > nr puntos ausentes (`holes_of_margin`). `holes` toma ρ = δ log(v/u) bajo 0 < a, b ≤ 1, 0 < c ≤ u < v ≤ a/(1+a), 0 < δ ≤ D(a,b). `exclude_of_holes` convierte la eventual existencia de algún hueco para toda z en la negación eventual de la propiedad de cobertura. `exclude` usa exp(−1−δ log(v/u)) < c ≤ u en las mismas condiciones.

Para 0 < C < v, excluir eventualmente cada c fijo de (C,v) implica limsup ε ≤ C por `limit_of_exclusion`. El inicio de la exclusión puede depender de c. En `limit_of_liminf` y `limit`, si 0 < a, b ≤ 1, exp(−1) ≤ u < v ≤ a/(1+a), δ > 0 y, respectivamente, δ ≤ D o `Uniform a b δ`, se obtiene limsup ε ≤ exp(−1−δ log(v/u)). `critical` asegura 0 < a y exp(−1) < a/(1+a) para a > 1/(e−1). Con b ≤ 1 y las mismas condiciones de fracción, `below_baseline_of_liminf` y `below_baseline` dan entonces limsup ε < exp(−1).

## Extensión por encima del primer intervalo de filas

`toll P` es la suma de 1/(p−1). `conserve` da para módulos mayores que 1 alguna g con |X| ≤ exp(toll P) · |missed X P g|. `missed_card` descompone M en cubiertos y omitidos para `mods M k`. Si para toda g se cubre al menos dM con estos últimos, `complete` garantiza para todo p y b que `covered M p b` tiene cardinal ≥ [1−(1−d)exp(toll(mods p k))]M. Para 1 < k ≤ p, `toll_upper` da peaje ≤ log log p − log log k + 7/log k.

Para a > 0, C > 1, `product_bound` da eventualmente en M para todo 0 < S ≤ log M y todo p natural con aS ≤ log p que

    exp(toll(mods p ⌊M^a⌋₊)) ≤ C² log p/(aS).

En ese mismo dominio de M suficientemente grande, S y p, para 0 < a, b ≤ 1, d < 1 y d < D(a,b), `completed` da para toda z una cobertura por `mods M p` de al menos [1−((1−d)/a)(log p/S)]M. No se requiere d > 0. `density_le` afirma D(a,b) ≤ 1−a si 0 < a ≤ 1 y b ≤ 1.

`wt` es log p/p y `kernel L p` es wt(p)/(L−log p). Para 0 < u < v < 1 y cualquier error e' > 0, `kernel_eventually` da eventualmente que la suma del núcleo con L=log n en P(n,u,v) no supera log((1−u)/(1−v))+e'. Defino

    T(a,v,s,δ) = log(s/v) − ((1−δ)/a) log((1−v)/(1−s)).

`tail_charged` supone 0 < a, b ≤ 1, a/(1+a) ≤ v < s < 1, δ ≤ 1 y δ ≤ D(a,b). Para cada w < T, eventualmente en n para todo c ≤ v y todo z, nw es estrictamente menor que la suma de las cargas en P(n,v,s) con conjunto de testigos P(n,c,1). El tipo no exige δ positivo ni T positivo.

Para v = a/(1+a), 0 < c < v < s < 1, 0 < a, b ≤ 1, 0 < δ ≤ 1 y δ ≤ D(a,b), `combined_loss` y `combined_holes` dan, respectivamente, eventual pérdida > nw para cada w < δ log(v/c)+T y eventual número de ausentes > nr para cada r < 1+δ log(v/c)+T+log c, en ambos casos para todo z y c fijo. Si a > 0, 0 < v < s < 1, δ < 1 y s = a/(1+a−δ), `tail_positive` afirma T > 0.

Para v = a/(1+a) y s = a/(1+a−δ), defino K = `improvedCut a δ` = exp((−1−δ log v−T)/(1−δ)). Si 1/(e−1) ≤ a < b ≤ 1 y 0 < δ ≤ D(a,b), `improved` afirma

    limsup ε ≤ K < exp(−1−δ log(v/exp(−1))) ≤ exp(−1).

`strict` da la consecuencia estricta incluso para a = 1/(e−1). `shifted` solo pide 0 < a < b ≤ 1, 0 < δ ≤ D(a,b) y (1−δ)/(e−1) < a para concluir limsup ε < exp(−1). No enuncia aquí la cota K para todo ese dominio. Si v está por debajo de exp(−1), comprobaría el uso de la cola empezando en exp(−1), pues la condición desplazada equivale a s > exp(−1) con denominador positivo.

## Escalas discretas y consecuencias numéricas

`trim` da U(m,a,b,z) ≤ nominal(m,P(m,a,t)) + U(m,t,b,z) sin condiciones de orden explícitas. `blocks` da U(M,a,b,z) ≥ wdm si w,m,M son naturales con wm ≤ M, P(m,t,b) ⊆ P(M,a,b) y para toda y vale U(m,t,b,y) ≥ dm. Para B natural > 1 y 0 < a < b ≤ 1, `powers_iff` equivale δ ≤ D(a,b) a exigir para **cada** d < δ y **todo** j natural suficientemente grande según d, para toda z, U(B^j,a,b,z) ≥ dB^j. Una subsecuencia arbitraria o infinitas potencias buenas no bastan en este enunciado.

`Seventh.Cubes` pide para cada d < 1/7 y todo j suficientemente grande que toda asignación cubra al menos d·8^j en [8^j] con primos de (4^j,8^j]. `cubes_iff` lo equipara a 1/7 ≤ D(2/3,1). `Local.OneEighth` exige para todo L suficientemente grande y toda b que L ≤ 8 veces el cardinal de `target`, la unión para P(L,3/4,99/100). Es una cota eventual en el propio extremo.

Las tres comparaciones de K son incondicionales. Las tres aplicaciones a limsup ε requieren las premisas de la última columna.

| a | δ | Cota estricta de K y de la respectiva conclusión | Premisa de la aplicación |
| --- | --- | --- | --- |
| 3/4 | 10504/100000 | 9/25 | δ ≤ D(3/4,99/100) |
| 3/4 | 1/8 | 35798/100000 | `Local.OneEighth` |
| 2/3 | 1/7 | 359986/1000000 | `Seventh.Cubes` |

## Puntos pendientes de cotejo

1. Confirmar ámbitos, notaciones, coerciones, textos íntegros y que no se ha supuesto una densidad establecida o un máximo de exponentes. Los dos textos no contienen cuerpos de demostración de los teoremas.
2. Examinar la identificación exacta de pérdidas, el paso afín por filas, el único puesto de borde, el suelo de las potencias y la frontera común de las dos bandas.
3. Revisar la uniformidad en S, p, c y asignaciones, incluido p por debajo del umbral entero de `product_bound`, y el sentido de las desigualdades cuando la cota de cobertura es negativa.
4. Verificar signos del núcleo y de 1−δ, márgenes estrictos, la positividad de la cola y la exclusión en intervalos abiertos suficientes para el límite superior.
5. Buscar cómo se controlan simultáneamente la fracción de bloque sobrante y el recorte de banda al volver de potencias a todos los tamaños. Verificar también los tres redondeos estrictos mediante cotas certificadas.

Esta lectura reconstruye los enunciados, sin validar aún pruebas, dependencias ni alcance respecto de una ficha externa.
