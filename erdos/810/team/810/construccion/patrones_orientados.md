# Orientaciones que aparecen dentro de cada familia densa de colores

27-XII-2026. Argumento candidato para 810. Se refina el [recuento de cruces por acoplamiento](../orquestador/graphon.md), ahora para localizar subemparejamientos donde todos los cortes del digrafo de cruces se comportan como en una orientación aleatoria. Se usa una aproximación por dos particiones, como en la regularidad fuerte. La primera parte no supone la exclusión de los dos cruces.

## Lema de localización

Sea A una matriz de ceros y unos de orden n. Sus unos están descompuestos en a lo sumo Cn emparejamientos disjuntos M_z. Para un emparejamiento M y dos de sus aristas e=(x,y), e'=(x',y') escribamos D(e,e')=A(x,y'). Se cuenta también la diagonal, de valor uno.

Dadas ε>0 y η>0, hay constantes b>0 y a>0, dependientes sólo de C, ε, η, tales que se puede descartar un total de a lo sumo εn² aristas y dividir cada M_z restante en subemparejamientos B de tamaño al menos bn. Cada B tiene un parámetro p_B≥a y cumple

    | ∑_{e∈S,e'∈T} (D(e,e')−p_B) | ≤ η |B|²       para todos S,T⊂B.        (1)

Se puede tomar a dependiente sólo de ε. Si se permite que el descarte de aristas se haga después de fijar una subfamilia arbitraria de ellas, se aplica la misma prueba, manteniendo la matriz original A para evaluar los cruces.

El interés del lema frente a la regularidad ordinaria es que B puede ser una fracción muy pequeña de las clases que definen el parámetro p_B. La regularidad uniforme para todas las parejas de subconjuntos de esas proporciones pediría controlar el umbral de regularidad en función del propio número de clases. Aquí se usa que el número de colores es lineal en n y se agrupan los emparejamientos por la clase de **un solo extremo** antes de subdividirlos por densidades.

## Dos particiones

Se pueden suponer C≥1 y ε,η∈(0,1). En todo el argumento se normalizan las normas de matrices de orden n por la probabilidad uniforme en las n² posiciones. La norma de corte es el máximo del valor absoluto de la suma sobre un rectángulo dividido por n². Para una partición P de filas y de columnas, A_P designa la matriz de medias sobre los rectángulos.

Para cualquier γ>0 y cualquier función positiva Δ(k) no creciente de los enteros, existen particiones P y Q, con Q refinando P, tales que si k es el máximo de los dos números de clases de P,

    ||A_Q−A_P||₁ ≤ γ,                ||A−A_Q||_□ ≤ Δ(k),

y k está acotado en función sólo de γ y Δ. En efecto, partiendo de P trivial se obtiene Q subdividiendo sucesivamente por las filas y columnas de un corte testigo hasta que la segunda desigualdad se cumpla. Cada paso incrementa ||A_Q||₂² en más de Δ(k)² por proyección ortogonal y Cauchy–Schwarz, y como máximo duplica los dos números de clases. Si falla la primera desigualdad se reemplaza P por Q. Entonces la energía de P aumenta en más de γ². Como todas las energías son a lo sumo uno, los dos procesos terminan con las cotas indicadas.

## Prueba de la localización

Tomar

    a=ε/4,       L=⌈4/η⌉,       τ=ε/(8CL),
    γ=εητ/(16C),                Δ(k)=η(τε/(8k))²/4.

Sea K la cota anterior para k. Descartar las aristas con A_P(x,y)<a, a lo sumo an² por la definición de medias. Descartar también las situadas en clases de filas I de P con |I|<ε n/(8k), a lo sumo εn²/8.

Para cada z e I agrupar las aristas de M_z que quedan con fila en I según el intervalo al que pertenece A_P(x,y). Se usan L intervalos de longitud 1/L que cubren [0,1] sin solaparse, salvo que se asigna el extremo 1 al último. Descartar los grupos B de tamaño m_B<τ|I|. Su masa total es a lo sumo Cn L τ n=εn²/8. Así m_B≥bn con b=τε/(8K) para los grupos conservados.

Denotar por X_B e Y_B las filas y columnas de B. El error E=|A_Q−A_P|, entrada a entrada, satisface

    ∑_B m_B^{-1} ∑_{x∈X_B,y∈Y_B} E(x,y) ≤ C γ n²/τ.              (2)

En efecto, para cada I e y hay a lo sumo |I| aristas de A en I×{y}, luego a lo sumo |I| grupos B con esa I y con y∈Y_B. Como m_B≥τ|I|, resulta incluso la cota γ n²/τ sin el factor C. Por tanto los grupos para los que la suma interior de (2) sea mayor que ηm_B²/4 contienen en total a lo sumo 4Cγn²/(ητ)=εn²/4 aristas. Se descartan.

Para cada B que queda escoger p_B igual a uno de los valores de A_P en sus aristas. Como todo X_B está en una sola clase I, A_P difiere de p_B en a lo sumo η/4 en **todo** X_B×Y_B. En cualquier corte S×T de B, el error de sustituir A por A_Q es a lo sumo Δ(k)n²≤ηm_B²/4 porque las proyecciones de S y T son inyectivas. El error siguiente, al sustituir A_Q por A_P, es a lo sumo ηm_B²/4 por (2) y el descarte. Se obtiene (1), con margen. Las cantidades descartadas suman menos de εn². La prueba sólo ha usado de los grupos que son emparejamientos disjuntos de unos de A, así que sirve también para cualquier selección inicial de aristas sin cambiar la matriz de cruces. □

## Consecuencias para 810

Supóngase que las dos cruces de dos aristas distintas del mismo color nunca están presentes a la vez. Entonces cada digrafo D, prescindiendo de los lazos, es orientado. Para cada B de (1) se tiene p_B≤1/2+η+1/(2|B|), por el corte completo. Además, para cualquier digrafo orientado finito F sobre k vértices sin lazos, con l flechas y h parejas sin flecha, el número de aplicaciones inyectivas que lo realizan exactamente dentro de B es

    |B|^k [ p_B^l (1−2p_B)^h + O_F(η+1/|B|) ].                 (3)

Para probarlo, a cada flecha se le asigna el factor D(e,e') en el orden correspondiente. A una pareja sin flecha se le asigna 1−D(e,e')−D(e',e), que es su indicador de ausencia fuera de la diagonal. Se sustituyen los factores uno a uno por sus valores constantes. Al fijar todas las demás variables, los factores restantes que contienen alguno de los dos argumentos del factor actual se separan en un producto de dos funciones univariadas acotadas por uno en valor absoluto. La desigualdad (1) se aplica a tales productos con coste adicional a lo sumo cuatro, por integración de conjuntos de nivel de las partes positiva y negativa. En cada pareja ausente se usan dos direcciones. Las aplicaciones con alguna coincidencia tienen coste O_F(1/|B|) tras normalizar.

En particular, en cualquier subfamilia de al menos δn² aristas se realiza **cada torneo finito prefijado** entre aristas de un mismo color, para n grande en función del torneo, δ y C. Basta elegir ε=δ/2 y η suficientemente pequeño en función de a y del torneo, y usar h=0 en (3). Se obtienen de hecho Ω(n^{k+1}) aplicaciones inyectivas monocromáticas, porque ∑_B |B|≥δn²/2 y cada B tiene tamaño al menos bn. Un digrafo orientado cualquiera aparece como subdigrafo, completándolo primero a torneo.

Así no son posibles construcciones de densidad positiva en las que cada color se descomponga en un número acotado de partes acíclicas, ni aquellas donde cada clase evite un mismo torneo de tamaño fijo. Para el segundo caso basta una parte de tamaño lineal en cada clase de una familia densa que evite ese torneo. La cuenta no fuerza un digón. En un producto con los dos factores D(e,e') y D(e',e), la separación de funciones usada en (3) ya no es válida.
