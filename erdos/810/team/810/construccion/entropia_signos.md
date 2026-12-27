# La elevación binaria por signos no admite tamaño no acotado

27-XII-2026. **Prueba propuesta para una clase especial de 810.** No se supone un cociente latino ni ecuaciones algebraicas en la tabla. El argumento requiere emparejamientos enteros en la base y que el producto de los signos sea exactamente −1 en cada rectángulo pertinente. Estas hipótesis no se han deducido del enunciado general.

## Teorema

Sea H una matriz de signos de orden n. Sea F una familia de m permutaciones de las columnas, escritas p(x) para x fila, con soportes disjuntos como matrices de permutación. Supóngase que para toda p de F y todo par de filas x≠y se tiene

    H[x,p(x)] H[y,p(y)] H[x,p(y)] H[y,p(x)] = −1.               (1)

Entonces m=o(n), uniformemente en H y F. En particular, los órdenes posibles del criterio latino completo m=n descrito en [signos.md](signos.md) forman un conjunto acotado.

## 1. Separación de filas y columnas

Supongamos por contradicción que m≥δn para δ>0 fijo y n arbitrariamente grande. En dos filas x≠y la sucesión D(j)=H[x,j]H[y,j] toma signos opuestos en p(x) y p(y) para cada p. Cada columna de D puede participar a lo sumo dos veces porque las p tienen soportes disjuntos. Por tanto hay al menos m/2 posiciones de cada signo. Así la distancia de Hamming entre dos filas distintas, incluso tras elegir signos arbitrarios para ambas, es al menos δn/2. Lo mismo vale en columnas intercambiando los lados y usando p⁻¹. Una fila o columna y su opuesta distan n.

Escojamos una permutación de F y llevémosla a la diagonal por reordenación de las columnas, multiplicando luego filas por signos para hacer positiva la diagonal. Se conservan (1) y las separaciones. Por la condición correspondiente a esa permutación,

    H+Hᵀ=2I.

Para p∈F sea Q_p la matriz monomial ortogonal con entrada H[x,p(x)] en (x,p(x)). De (1) se sigue H Q_pᵀ + Q_p Hᵀ=2I, pues el producto tiene diagonal positiva y parte fuera de la diagonal antisimétrica. Denotando B=Hᵀ obtenemos

    Q_p B Q_p = 2 Q_p − H = B + 2 Q_p − 2 I.                  (2)

Por consiguiente el operador T_p(X)=Q_p X Q_p cambia B en a lo sumo dos entradas de cada fila y de cada columna. También su inverso posee esta propiedad porque las operaciones de multiplicar por matrices monomiales a izquierda y derecha preservan los máximos de esas distancias.

## 2. Pocos productos cortos

Trabajamos en el grupo de pares de matrices monomiales reales con signos que actúan mediante X↦R X C. La composición de (R,C) después de (R',C') es (R R',C' C). Se permite que dos pares actúen igual. Los generadores son los pares (Q_p,Q_p), junto con la identidad. Para una palabra de longitud s en ellos y sus inversos, por (2) y la desigualdad triangular

    R B C y B difieren en a lo sumo 2s celdas por fila y por columna.     (3)

Existe una lista S de k=O_δ(log n) índices de filas en la que cualesquiera dos columnas distintas de B, con signos arbitrarios, tienen al menos δk/4 discrepancias. Basta muestrear k filas uniformes con reemplazo. Para un par de columnas con signos, la media de discrepancias es al menos δk/2, y la probabilidad de bajar de δk/4 es a lo sumo exp(−δk/16) por Chernoff. La unión sobre menos de 4n² pares da la existencia. La misma conclusión de separación vale para una columna y su opuesta. Se cuentan multiplicidades en S.

Sea L=⌊√n⌋. Para n suficientemente grande, el número de pares (R,C) que se obtienen mediante palabras de longitud ≤L es a lo sumo (2n)^k. En efecto, basta fijar las filas de R en la lista S, cada una con 2n opciones. Si dos pares tienen las mismas filas allí, componiendo el primero con el inverso del segundo se obtiene (R₀,C₀) de longitud ≤2L tal que R₀ fija individualmente las filas de S con signo positivo. En esas filas B C₀ difiere de B en a lo sumo 4Lk celdas en total, por (3). Cada columna movida o de signo cambiado por C₀ cuesta al menos δk/4 discrepancias. Luego C₀ mueve o cambia el signo de a lo sumo 16L/δ columnas.

Ahora R₀ B difiere de B en a lo sumo 4L+16L/δ entradas por fila. Como esto es menor que δn/2 para n grande, R₀=I por la separación completa de las filas. También C₀=I, pues por (3) cada columna de B C₀ difiere de su original en a lo sumo 4L entradas. Así la elección de las filas indicadas determina el par entero.

## 3. Promedio casi invariante

Sea μ la medida que da masa 1/2 a la identidad y reparte la otra mitad uniformemente entre los m generadores. Para 0≤t≤L sea ν_t la ley del producto de t pasos independientes de ley μ, con ν₀ concentrada en la identidad. Escribamos Ent para la entropía de Shannon con logaritmos naturales. La cota anterior implica

    Ent(ν_L) ≤ k log(2n) = O_δ((log n)²).

Si g tiene ley μ y W_t tiene ley ν_t independientemente de g, el producto gW_t tiene ley ν_{t+1}. La información mutua entre g y gW_t es

    Ent(ν_{t+1})−Ent(ν_t) = ∑_g μ(g) KL(gν_t || ν_{t+1}).

Aquí gν_t es la traslación por la izquierda y KL es la entropía relativa. La igualdad se sigue de que cada traslación conserva la entropía. Sumando en t, hay un t<L para el que el incremento es O_δ((log n)²/L)=o(1). La desigualdad de Pinsker y Cauchy–Schwarz dan

    ∑_g μ(g) d_TV(gν_t,ν_{t+1}) = o(1).

Por la masa al menos 1/2 de la identidad, d_TV(ν_t,ν_{t+1})=o(1). De la desigualdad triangular se concluye

    m⁻¹ ∑_{p∈F} d_TV(T_p ν_t,ν_t) = o(1).                  (4)

En esta fórmula T_p designa el par (Q_p,Q_p). Definamos la matriz real

    A = E_{(R,C) de ley ν_t} R B C.

Cada entrada de cada matriz promediada es un signo. Así, con norma de máximo por entradas,

    m⁻¹ ∑_{p∈F} ||Q_p A Q_p − A||_max = o(1)                (5)

por (4) y la cota de 2 veces la variación total en cada expectativa. En cambio, por (3),

    ∑_{i,j} |A[i,j]−B[i,j]| ≤ 4Ln = o(n²).                (6)

## 4. Contradicción

Multiplicar por Q_pᵀ a la derecha preserva la norma máxima. Las entradas diagonales de Q_p A−A Q_pᵀ son H[i,p(i)](A[p(i),i]−A[i,p(i)]). Por (5),

    ∑_{p∈F} ∑_i |A[p(i),i]−A[i,p(i)]| = o(mn).

Sin embargo, B es antisimétrica fuera de su diagonal. Todas las mn posiciones (i,p(i)) son distintas, y a lo sumo n son diagonales. Por (6) la misma suma es al menos

    2(mn−n) − 2∑_{i,j}|A[i,j]−B[i,j]| = 2mn−o(n²).

Es imposible para m≥δn. □

## Alcance exacto

El paso esencial es la identidad (2), que hace que cada generador sea una simetría salvo dos excepciones por fila y por columna. Si se permite que en muchos pares de aristas del mismo color falten los dos cruces, la matriz de ocupación deja de proporcionar esta identidad. Tampoco se ha justificado completar emparejamientos parciales como permutaciones con pocas excepciones. Por esos motivos la prueba no responde por sí sola a 810.
