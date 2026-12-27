# Dispersión lineal y energía de las máscaras de una tabla

27-XII-2026. Condición para el problema completo. Es independiente del argumento sobre productos de permutaciones de [energía de Hamming](../obstruccion/energia.md). Se considera una tabla con r filas y a lo sumo Cr colores, propia y sin rectángulos completos con diagonal repetida. Una máscara de columna es el vector de ceros y unos que indica las filas ocupadas de esa columna. Se trabaja con las máscaras que tienen al menos δr unos para una constante δ>0. Se conservan las repeticiones.

## Rango local

Para cualquier cuerpo y cualquier espacio afín U de dimensión k, el número de esas columnas con máscara en U es a lo sumo

    C (k+1)²/δ.                                                (1)

En efecto, fijado un color z, las entradas de z en esas columnas ocupan filas y columnas distintas. La submatriz en sus filas y columnas tiene diagonal uno tras ordenarla y sus dos entradas opuestas no diagonales nunca son simultáneamente uno. Si se llama B a la submatriz, satisface B ∘ Bᵀ=I, con ∘ producto entrada a entrada. La cota clásica para un fooling set da orden a lo sumo rango(B)², por expansión de las dos matrices en suma de rangos uno. Como las columnas de B están en un subespacio de dimensión a lo sumo k+1, se obtiene el cuadrado de (1) por cada color. Al sumar y usar el tamaño mínimo de las columnas se obtiene la afirmación.

La cota persiste en la [formulación de ley común](../../../notes/orientations.md) cuando se consideran átomos de peso al menos η/r y cardinalidad al menos δr. En cada realización se toman los vértices i con lazo y con vector indicador de su conjunto de salidas en U. La misma prueba con la submatriz sobre esos vértices acota su número por (k+1)². Cada átomo considerado aporta en esperanza al menos δη vértices a la cuenta. Esta versión no necesita equiprobabilidad. Si la ley tiene probabilidad 1/2 en cada bit, puede mejorarse el cuadrado a 2(k+1)+1 sobre el cuerpo binario sin exigir lazo ni cardinalidad mínima. Basta restringirse a todos los vértices con salida en U y usar B+Bᵀ=J−I, de rango al menos orden(B)−1.

## Consecuencia en las sumas binarias

Sea S un conjunto de m vectores distintos en un espacio sobre el cuerpo binario. Supóngase

    |S ∩ U| ≤ D (dim(U)+1)²                                     (2)

para todo espacio afín U, con D≥1 fijo. Defínase r_S(d)=|S ∩ (S+d)|. Se tiene la cota

    E₊(S) = ∑_d r_S(d)² = O_D(m^{5/2} log(2m)).                 (3)

La prueba es elemental. Fijada una fracción 0<θ≤1, sea V el espacio generado por los d con r_S(d)≥θm, de dimensión h, y elíjase una base de esos d. En cada clase de V identificamos el grafo de diferencias pertenecientes a esa base con el hipercubo de dimensión h. Un conjunto de s vértices en un hipercubo induce a lo sumo s log₂ s aristas orientadas. En efecto al cortar por una coordenada, con tamaños a≤b, la suma a log₂ a+b log₂ b+2a es a lo sumo (a+b) log₂(a+b) por concavidad de la entropía binaria entre cero y 1/2. Esto prueba el enunciado por inducción, con 0 log₂ 0=0.

Por (2) cada clase tiene a lo sumo D(h+1)² elementos de S. Sumando la cuenta de aristas y la definición de la base obtenemos

    h θm ≤ m log₂(D(h+1)²).

En particular h=O_D(θ^{−1} log(2/θ)). Por ello

    ∑_{r_S(d)≥θm} r_S(d) ≤ ∑_{d∈V} r_S(d)
                              ≤ m D(h+1)²
                              = O_D(m θ^{−2} log²(2/θ)).

El mismo miembro izquierdo es a lo sumo m². Integrando entre 0 y 1 y multiplicando por m se obtiene E₊(S). Usar el tope m² hasta θ=min(1,log(2m)/√m) y después el anterior prueba (3).

En particular |S+S|≥m⁴/E₊(S) tiene orden al menos m^{3/2}/log(2m). El mismo argumento se aplica a un multiconjunto de máscaras en (1) pasando a su soporte y usando que cada multiplicidad está acotada por C/δ. En el régimen cuadrado de densidad positiva se pueden conservar linealmente muchas máscaras densas y obtener estas cotas en ambos lados del tablero.

La prueba sólo descarta la concentración de muchas máscaras en conjuntos de suma pequeña. No excluye, por ejemplo, que máscaras dispersas y sin estructura aditiva admitan la compatibilidad simultánea. Tampoco basta una estimación del rango de la tabla completa cuando éste ya es lineal.
