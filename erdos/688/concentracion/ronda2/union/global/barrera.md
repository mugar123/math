# Filas compartidas. Una barrera con redondeos y triples

**Alcance.** Esto es un ejemplo de incidencias abstractas. No construye clases de congruencia y no refuta B-01 ni la hipótesis local. Su propósito es separar las consecuencias de contar incidencias de la compatibilidad aritmética que sigue pendiente.

## Enunciado

Sean c=9/25, P los primos de (n^c,n], P₀ los de (n^c,n^(1−c)] y K=⌊exp((log n)^(1/4))⌋. Escribamos H=n/K y dividamos [1,n] en las celdas I_j=((j−1)H,jH] de enteros. Para n suficientemente grande existen conjuntos A_p de posiciones, uno por primo p de P, con todas las propiedades siguientes.

1. En cada celda j se tiene |A_p ∩ I_j|=h_j(p) y |A_p ∩ A_q ∩ I_j|=h_j(pq) para p≠q, pq≤n, donde h_j(u)=⌊jH/u⌋−⌊(j−1)H/u⌋. Son precisamente los datos del residuo 0 para cada primo y cada par forzado.
2. Para pq>n, |A_p ∩ A_q|≤1. Tres primos distintos nunca coinciden en dos posiciones. En particular dos posiciones diferentes tienen a lo sumo dos etiquetas comunes.
3. En cada celda, sumando sólo las incidencias de P₀, la redundancia es o(H) uniformemente en j. Todos los conjuntos A_p son globales, compartidos entre las distintas filas. El análogo abstracto de las filas activas de LocalRow cumple ∑_{p∈P, p≤√n} #{m∈A_p: ∃q∈P, p<q, pq≤n, m∈A_q} ≤ ∑_m (d_{P₀}(m)−1)₊ = o(n), donde d_{P₀} cuenta las etiquetas en P₀. En efecto, cualquier par forzado está en P₀ y en cada posición se cuentan a lo sumo todas sus etiquetas de P₀ salvo la mayor. Sus incidencias de pares forzados son sin embargo ≥0.098007461 n para n grande, por LocalFloor.
4. La unión de las A_p es [1,n]. La suma E₄ con las etiquetas pequeñas cumple E₄/n → log²(25/18), puesto que los pares pequeños ordenados tienen ese límite y se pierde como máximo cuatro veces la redundancia en P₀.

Estos datos incluyen desigualdades por posiciones, todas las capacidades inferiores, la unicidad de triples y una partición en más de (log n)^A celdas para cada A fijo. Aun imponiéndolos juntos no puede deducirse un factor constante positivo en la cota inferior de las filas activas.

## Control de los bordes

Usamos Mertens para los primos. Escribimos s=∑_{p∈P₀}1/p=log(16/9)+o(1)<0.58. Uniformemente para n^c≤X≤n y cada celda,
    
    ∑_{q primo, X/K² < q ≤ X} (⌊jX/(Kq)⌋−⌊(j−1)X/(Kq)⌋) = o(X/K).

En efecto, agrupamos por el cociente entero t≥1 del múltiplo tq dentro de ((j−1)X/K,jX/K]. Se tiene t≤K². Para cada t el intervalo de posibles q tiene longitud Y=X/(Kt) y extremo derecho ≤KY. Su número de primos mayores que X/K² es O(Y log K / log n), uniformemente. Para verlo, si j=1 basta π(Y)≪Y/log Y. Para j≥2 todos los enteros del intervalo son >Y. Los primos del intervalo mayores que ⌈Y⌉ dividen el binomial con índice superior ⌊jY⌋ e inferior ⌊jY⌋−⌊(j−1)Y⌋, cuyo logaritmo es O(Y log K). A lo sumo se añade un primo. Sumando 1/t, el error relativo es O((log K)²/log n)=o(1).

Para X=n esto da

    ∑_{p∈P} h_j(p) = (log(25/9)+o(1)) H.

Para los p≤n/K² la suma se obtiene directamente por Mertens y error O(n/K²). En particular para cada una de las franjas fijas (.70,.75] y (.80,.85] de exponentes, la suma es respectivamente (log(.75/.70)+o(1))H y (log(.85/.80)+o(1))H.

Para X=n/p, con p∈P₀, se tiene

    ∑_{q∈P₀, q≠p, pq≤n} h_j(pq) ≤ (s+o(1)) H/p.

En efecto para pq≤n/K² basta sumar H/(pq)+1, y el resto es el borde anterior. Los pares del borde n/K²<pq≤n requieren en total o(H) incidencias en cada celda.

## Bloques en cada celda

Tratamos las celdas en orden. Los bloques no son todavía posiciones numeradas. Cada bloque será una posición donde aparecen juntas todas sus etiquetas. Sea B=⌊(log n)^(1/10)⌋ y tomemos M=⌊H s²/(B(B−1))⌋ bloques independientes, con B extracciones independientes por bloque según Prob(p)=1/(sp) sobre P₀.

Llamaremos buenos a los pares distintos con pq≤n/K². Para ellos se desea h_j(pq) bloques. Los pares de borde n/K²<pq≤nK² se prohíben en esta primera fase. Para pq>nK² se admite a lo sumo un bloque en todas las celdas. La misma regla de unicidad se impone para todo triple. Se eliminan bloques como sigue.

- Eliminamos bloques con etiqueta repetida. Su número esperado es O(H ∑p⁻²)=O(H n^(−c)).
- Eliminamos bloques con algún par de borde. Su número esperado es O(H log K/log n) porque para cada p, los q con n/(pK²)<q≤nK²/p dan ∑1/q≪log K/log n por recubrimiento diádico y π(y)≪y/log y.
- Para un par bueno sea Y_{pq} el número de bloques que lo contienen antes de borrar nada. Es binomial con media μ≤H/(pq), por la unión sobre posiciones de las dos etiquetas. Se tiene también μ≥H/(pq)−o(1) uniformemente. En efecto acotamos por debajo la probabilidad de exactamente una copia de p y una de q, que es B(B−1)/(s²pq) por (1−1/(sp)−1/(sq))^(B−2). La pérdida absoluta en la media es O(H B n^(−3c)+B² n^(−2c))=o(1). Por tanto la suma esperada de |Y_{pq}−h_j(pq)| es O(H/√K), por Cauchy, ya que hay O(n/K²)=O(H/K) pares buenos y ∑μ=O(H). Borramos para cada par los bloques sobrantes. El número de borrados queda acotado por esa suma.
- Para un par pq>nK² ya usado en celdas anteriores se eliminan todos sus bloques. Si no había aparecido y aparece más de una vez se conservan a lo sumo uno. Los O(n) pares de ese tipo usados en bloques previos tienen media individual ≤H/(nK²). Las repeticiones nuevas dentro de la celda se acotan sumando E binom(Y_{pq},2)≤μ²/2 y usando ∑μ=O(H), max μ≤H/(nK²). El coste esperado de ambos pasos es O(H/K²).
- Se procede igual con los triples. Hay O(n B) triples de las celdas anteriores y cada uno tiene media de apariciones O(H B n^(−3c)). La suma de medias es O(H B). El coste esperado resulta O(H B² n^(1−3c)). Todas las estimaciones son uniformes en el historial y los pares aislados añadidos al final no crean triples.

La suma de todos estos costes esperados multiplicada por B² es o(H). Se cuenta el valor absoluto completo del error de los pares buenos, incluidos los déficits. Sea ε_n el supremo, sobre las celdas y sus historiales admitidos, del coste esperado multiplicado por B²/H. Por Markov, salvo probabilidad ≤√ε_n, los borrados y déficits afectan en total a lo sumo √ε_n H = o(H) pares en la celda tratada. Se aplica el argumento una sola vez en cada elección, sin sumar probabilidades sobre los historiales. Simultáneamente puede exigirse que cada p tenga inicialmente a lo sumo H/(4p) apariciones en todos los bloques de la celda. La media es ≤H s/((B−1)p), y H/p≥n^c/K, de modo que Chernoff y una unión sobre p dan probabilidad de fallo o(1). Se escoge tal resultado en cada celda por separado, con cotas uniformes.

Tras los borrados rellenamos cada déficit bueno y cada par de borde forzado pq≤n mediante un bloque aislado de dos etiquetas. Los bloques originales retenidos consumen O(H/B) incidencias y los pares añadidos o(H). Por etiqueta se consumen a lo sumo (1/4+s+o(1))H/p < h_j(p), así que podemos añadir las incidencias individuales restantes. Esto prueba la cota de redundancia de P₀.

## Completar la cobertura

Para p fuera de P₀ añadimos h_j(p) incidencias individuales en cada celda. El número de posiciones necesarias excede |I_j| en (log(25/9)−1+o(1))H. Reducimos el número en esa cantidad entera juntando una etiqueta de (.70,.75] y otra de (.80,.85] por posición, sin repetir una pareja en ninguna celda. Ambas franjas tienen más de 0.06H incidencias en la celda, y hay que juntar menos de 0.022H parejas. En cada paso, elegida una etiqueta p de la primera franja todavía libre, ésta ha utilizado a lo sumo n^.30 parejas en todas las celdas. Las etiquetas prohibidas de la segunda franja consumen a lo sumo n^.30 n^.20=o(H) incidencias. Siempre hay por tanto una pareja admisible. Finalmente distribuimos los bloques e incidencias individuales biyectivamente sobre los enteros de I_j.

El procedimiento no dice que las distancias entre las posiciones de una etiqueta sean múltiplos de dicho primo. Precisamente ese dato, o alguna otra consecuencia que no esté incluida en el modelo, es necesario para una prueba por esta vía.
