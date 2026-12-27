# Exclusión de coloraciones perfectas a distancia o(n/log² n) de la cota trivial de tamaño

27-XII-2026. **Prueba propuesta para un caso especial de 810.** No se atribuye prioridad bibliográfica. Los antecedentes sobre la cota n≥2d−1 y los casos límite figuran en [la nota de defectos](../orquestador/defectos.md). La demostración siguiente no depende de la reducción en componentes allí analizada.

## Enunciado

Considérese un grafo bipartito d-regular con n vértices por parte y una coloración propia en d colores en la que todo cuadrilátero es arcoíris. Existen constantes absolutas c>0 y n₀ tales que, para n≥n₀,

    n−2d ≥ c n / (log n)².

En particular queda excluido el caso n=2d para todo n suficientemente grande, también cuando el multigrafo de defectos es conexo. El resultado no muestra que d/n tienda a cero.

## Demostración

Basta excluir una sucesión n→∞ en la que n−2d=o(n/(log n)²), pues siempre n−2d≥−1 como se verá. En tal sucesión d/n→1/2.

Sea A la matriz de ocupación. Cada color corresponde a una matriz de permutación P de entradas positivas en las posiciones (i,p(i)), y la suma de las d matrices es A. Reordenamos las columnas para que un color sea la identidad. Como dos aristas de un mismo color no pueden tener ambos cruces presentes, para cada P se cumple

    A Pᵀ + P Aᵀ = J + I − D_P,                              (1)

con D_P una matriz simétrica binaria de diagonal nula y suma en cada fila s=n+1−2d. En particular s≥0. Sumando (1) sobre los colores resulta

    2 A Aᵀ ≤ d(J+I)

entrada a entrada. Para dos filas distintas, el número de vecinos comunes es a lo sumo d/2 y la distancia de Hamming entre ellas es al menos d. Se obtiene la misma separación entre columnas tras intercambiar las dos partes.

Escribamos B=2Aᵀ−J. De (1), usando la matriz identidad como uno de los colores, se tiene

    P B P − B = 2(I−D_P)P − 2(I−D_I).                      (2)

Cada paso X↦P X P cambia B a lo sumo en h=2(s+1) posiciones de cada fila y de cada columna. También se conserva la separación d de B entre filas y entre columnas. Nótese que B+Bᵀ=2(I−D_I), por lo que B es antisimétrica salvo en a lo sumo n(s+1) posiciones.

El argumento de compresión de [entropia_signos.md](entropia_signos.md), apartados 2 y 3, se puede aplicar cambiando el número de excepciones por paso. Se incluyen los detalles. En el grupo de pares de matrices de permutación que actúan mediante X↦R X C, cada palabra de longitud l en los generadores (P,P) y sus inversos lleva B a una matriz a distancia de Hamming ≤hl en cada fila y columna. Esto se sigue por la desigualdad triangular porque ambos tipos de distancia máxima son invariantes al permutar filas y columnas.

Para n grande se tiene d≥n/3. Hay una lista de k=O(log n) filas en que cada par de columnas difiere en al menos k/6 posiciones. En efecto, se toman k filas uniformes independientes con reemplazo y se aplica la cota de Chernoff y una unión sobre los pares. Fijemos L=⌊n/(100h)⌋, que satisface L/(log n)²→∞ por la hipótesis de contradicción. El número de pares que pueden obtenerse con palabras de longitud ≤L es a lo sumo n^k. Basta conocer la restricción de R a las filas de la lista. Para comprobarlo, si dos palabras coinciden allí, el producto de la primera por la inversa de la segunda es un par (R₀,C₀) que deja fijas esas filas y cambia a lo sumo 2hL posiciones por fila y por columna de B. Como R₀ deja fijas las filas de la lista, C₀ puede mover a lo sumo 12hL columnas, por el coste de k/6 en cada una. En consecuencia R₀ B difiere de B en a lo sumo 14hL<n/3 posiciones por fila. Se sigue R₀=I y después C₀=I por la separación completa de columnas.

Para que la aproximación global sea o(n²) podemos reemplazar L por

    L' = ⌊√L log n⌋.

Entonces L'≤L, L'/(log n)²→∞ y hL'/n→0. Sea μ la medida que con probabilidad 1/2 da la identidad y con probabilidad 1/2 un generador (P,P) uniforme. Sea ν_t la distribución del producto de t pasos independientes de ley μ. La entropía de ν_{L'} es a lo sumo k log n. Por la regla de la cadena para la información mutua,

    Ent(ν_{t+1})−Ent(ν_t) = ∑_g μ(g) KL(gν_t || ν_{t+1}).

En efecto gν_t es una traslación de ν_t, de igual entropía, y su mezcla con pesos μ es ν_{t+1}. Hay un t<L' con incremento O((log n)²/L')=o(1). Por Pinsker, Cauchy–Schwarz y la masa de la identidad,

    d⁻¹ ∑_P d_TV((P,P)ν_t,ν_t) = o(1).

Para W=E_{(R,C) de ley ν_t} R B C esto implica

    d⁻¹ ∑_P ||P W P−W||_max = o(1),

donde la norma es el máximo de los valores absolutos de las entradas. Además, por (2),

    ∑_{i,j}|W[i,j]−B[i,j]| ≤ 2 h L' n = o(n²).

Las entradas diagonales de P W−W Pᵀ son W[p(i),i]−W[i,p(i)]. Como la norma máxima no cambia al multiplicar por Pᵀ a la derecha, se concluye

    ∑_P ∑_i |W[p(i),i]−W[i,p(i)]| = o(nd).

Al reemplazar W por B la suma cambia en o(n²) porque las posiciones de los colores son disjuntas. Pero para B la suma vale al menos 2(nd−n(s+1)) por su antisimetría fuera de las excepciones. Como d/n→1/2 y s=o(n), esto contradice la cota anterior. □

## Alcance

Esta prueba necesita que cada color sea un emparejamiento perfecto. También necesita que el número de excepciones en (2) sea pequeño frente a n/(log n)². En el problema general no se exige ninguna de las dos condiciones. No se puede invocar este argumento con un número de defectos proporcional a n.
