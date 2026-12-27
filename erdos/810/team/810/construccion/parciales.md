# Extensión por entropía a colores parciales casi completos

27-XII-2026. **Prueba propuesta para un caso especial de 810.** Se usa una aproximación de los productos en distancia de Hamming y se comprime el producto final, no cada paso. Esto permite excepciones distribuidas arbitrariamente entre las filas. El resultado contiene el de [perfectas.md](perfectas.md) y cubre otros grafos no regulares.

## Resultado

Fíjese α>0. Para una matriz A de ceros y unos de orden n sean M₁,…,M_m emparejamientos disjuntos en su soporte, con m≥αn. Supóngase que para dos celdas distintas de un mismo emparejamiento no pueden estar ocupados los dos cruces en A. Puede haber unos de A no cubiertos por los M_z. Póngase

    ρ = |A|/n²,      η = (1/(mn)) ∑_z (n−|M_z|),

donde |A| cuenta los unos. Existen constantes c_α>0 y n_α tales que para n≥n_α

    max(0, 1/2−ρ) + η ≥ c_α / (log n)².                    (1)

En particular, si el soporte admite una coloración propia con a lo sumo n/2 colores y todos los rectángulos completos arcoíris, entonces

    |A| ≤ (1/2−c/(log n)²)n²

para una constante absoluta c>0 y n grande. En efecto, basta el caso ρ≥1/3 y se toman como emparejamientos las clases de color. Se tiene m≥ρn y η=1−ρn/m≤1−2ρ.

## Prueba de (1)

Si fallara (1) habría una sucesión n→∞ en la que

    ε = max(0, 1/2−ρ) + η + 1/n = o(1/(log n)²).

En lo sucesivo las constantes pueden depender de α. Se completan las M_z arbitrariamente a matrices de permutación P_z, en la convención (P_z)_{i,p_z(i)}=1. Las partes añadidas pueden solaparse y pueden caer sobre ceros. Reordenar las columnas permite suponer que la permutación correspondiente a un color z₀ con a lo sumo ηn filas no cubiertas es I.

### Separación

Son buenas las filas cubiertas por al menos 3m/4 de los emparejamientos originales. Hay a lo sumo 4ηn filas no buenas y vale lo mismo para las columnas. Para dos filas buenas distintas i,j, en al menos m/2 colores ambas están cubiertas. Por cada uno de esos colores, en al menos una de las columnas p_z(i), p_z(j) las entradas de A en i,j difieren. Cada columna puede contribuir a lo sumo dos veces porque las celdas de los M_z son disjuntas. La distancia de Hamming de las dos filas es por ello al menos m/4≥αn/4. Hay igual separación en columnas buenas.

### Error acumulado

Sea B=2Aᵀ−J. Escribamos D(X,Y) para la fracción de entradas distintas de dos matrices de orden n. Para p=p_z, P=P_z y e_z=n−|M_z| se tiene

    D(P B P, −Bᵀ) = D(A Pᵀ, J−P Aᵀ) ≤ 1−2ρ + 2/n + 4e_z/n.       (2)

Para la igualdad basta multiplicar a la derecha por Pᵀ y comparar signos. La discrepancia equivale a igualdad de los dos bits (A Pᵀ)[i,j], (P Aᵀ)[i,j]. Ambos valen uno en a lo sumo n+2e_z n posiciones, pues fuera de la diagonal y de las filas o columnas no cubiertas el caso 11 está prohibido. La suma total de los dos bits es 2ρn². El recuento 00+11=n²−2ρn²+2·11 da (2).

En particular D(B,−Bᵀ)=O(ε) tomando P=I, y al promediar en z

    E_z D(P_z B P_z, B)=O(ε).

En el grupo de pares de matrices de permutación con acción (R,C)X=R X C y producto (R,C)(R',C')=(R R',C' C), denotemos g(z)=(P_z,P_z). Si z₁,…,z_L son independientes uniformes, por la invariancia de D y la desigualdad triangular

    E D(W B,B) = O(L ε)                                    (3)

para cualquier subpalabra W del producto U=g(z₁)⋯g(z_L). Escójase L entero con L/(log n)²→∞ y L ε→0. Por ejemplo se puede tomar L=⌊(log n)/√ε⌋.

### Compresión del producto final

En el grupo usaremos la distancia biinvariante d de Hamming entre las dos permutaciones de filas más la distancia de Hamming entre las dos de columnas, normalizadas ambas por n. Existe una variable Z que es función de U, con a lo sumo n^{O(log n)} valores, y una reconstrucción Û=Û(Z) tal que E d(U,Û)=o(1).

Para demostrarlo se toma una lista S de k=O_α(log n) filas con repeticiones. Se requieren las dos condiciones siguientes.

1. En S, cada par de columnas buenas de B difiere en al menos αk/8 entradas.
2. Para U=(R,C), sea r la permutación tal que (R X)[i,j]=X[r(i),j]. La fracción de discrepancias de U B y B sobre las filas r⁻¹(S), con multiplicidad, tiene esperanza o(1) en U.

Una lista uniforme independiente satisface la primera condición con probabilidad 1−o(1), por la separación completa, Chernoff y una unión sobre pares. Para la segunda condición la esperanza conjunta de dicha fracción es o(1) por (3), pues r⁻¹(S) es una lista uniforme para U fijo. Por promedio condicionado a la primera condición existe una lista fija con ambas.

Codificamos U por Z=r⁻¹(S). Sean (R,C) y (R',C') dos realizaciones condicionalmente independientes de U dado Z. Escribamos c y c' para las permutaciones que actúan mediante (X C)[i,j]=X[i,c(j)]. En las filas r⁻¹(S)=(r')⁻¹(S), la diferencia de las matrices R B C y R' B C' tiene fracción esperada o(1), por la segunda condición y la desigualdad triangular. Sin embargo sus columnas j en esa lista son precisamente las columnas c(j),c'(j) de B restringidas a S. Cuando ambas son buenas y distintas, discrepan al menos en la fracción α/8. Las excepciones por columnas no buenas son a lo sumo 8ηn. De aquí E d_H(c,c')=o(1), con d_H normalizada. Por (3),

    E D(R B,R' B) ≤ E D(R B C,R' B C') + E d_H(c,c') = o(1).

La separación de las filas buenas de B da entonces E d_H(r,r')=o(1). El coste esperado de las dos realizaciones es o(1). Escoger para cada valor del código una realización que minimice ese coste condicional da la reconstrucción afirmada. El número de códigos es a lo sumo n^k.

### Un paso oculto al código

Por la regla de la cadena para la información mutua,

    ∑_{j=1}^L I(z_j ; Z | z₁,…,z_{j−1}) = Ent(Z) ≤ k log n = o(L).

En efecto Z es función de los L índices. Hay por tanto un j para el que esa información mutua condicional es o(1). Escribamos V=g(z_j)⋯g(z_L), pref=g(z₁)⋯g(z_{j−1}). La aproximación V̂=pref⁻¹Û es función del prefijo de índices y de Z, y E d(V,V̂)=o(1) por biinvariancia. Por independencia de z_j del prefijo y procesamiento de datos, I(z_j ; V̂)=o(1).

Para toda función F(z,G) con valores en [−1,1] que sea Lipschitz en G para d con constante uniforme en z y n se sigue

    E F(z_j,V) = E F(z',V) + o(1),                          (4)

donde z' es uniforme e independiente de todo lo anterior. En efecto, se reemplaza V por V̂ en ambos lados con coste o(1), y Pinsker aplicado a la ley conjunta de (z_j,V̂) y al producto de sus marginales da la afirmación.

### Prueba de dependencia

Para cada índice z y par G=(R,C) se usa la función

    F(z,G) = (1/n) ∑_i (R B C)[i,p_z(i)].

Está en [−1,1] y es 2-Lipschitz para d porque la suma utiliza exactamente una celda por fila y por columna. Si W=g(z_{j+1})⋯g(z_L), entonces V=g(z_j) W y

    F(z_j,V) = (1/n) ∑_i (W B)[p_{z_j}(i),i].

Aquí se usa que (P X P)[i,p(i)]=X[p(i),i] para una matriz de permutación P. La palabra W es independiente de z_j. Por (3) se puede reemplazar W B por B en esta esperanza con error o(1). En detalle, en el promedio sobre las posiciones originales de los M_z cada celda se usa a lo sumo una vez, y por tanto el error es ≤(2n/m) E D(W B,B). Para las posiciones añadidas se suma una cota 2η. Y B[p_z(i),i]=1 en cada posición original, luego

    E F(z_j,V) = 1−o(1).

En el lado derecho de (4) se puede igualmente reemplazar V B por B pues z' es independiente de V. Pero ahora se promedian las entradas B[i,p_z(i)]. Sobre las posiciones originales valen −1 salvo las excepciones de D(B,−Bᵀ)=O(ε), que pesan O((n/m) ε)=o(1). Las posiciones añadidas siguen pesando η. De aquí

    E F(z',V) = −1+o(1),

en contradicción con (4). □

## Diferencia con el objetivo abierto

Si los colores son de tamaño típico βn con β<1 fijo, los errores de completar las aplicaciones parciales ya no son o(1/log² n). Si ρ<1/2 es fija, el primer término de (2) tampoco es pequeño. La compresión de este argumento requiere que la palabra de longitud mucho mayor que log² n conserve la matriz en promedio en casi todas las celdas. No se ha establecido esto bajo las hipótesis generales de 810.
