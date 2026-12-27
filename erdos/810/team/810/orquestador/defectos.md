# Dos restricciones en los parámetros siguientes de coloraciones perfectas

Borrador interno del 27-XII-2026. Estos argumentos se restringen a grafos bipartitos d-regulares con n vértices por parte y una coloración propia en d colores, cada cuadrilátero arcoíris. Las coloraciones perfectas fueron estudiadas por [Gyárfás, Sárközy y Wagner](https://doi.org/10.1016/j.disc.2026.115005) y se usa también la notación de [Davis y Codex](https://github.com/1337isnot1337/solved-conjectures/blob/dc0fa55e2bf8de81dc1e1f6d6d3986c2d520f91c/research/erdos-burr-graham-sos-rainbow-four-cycle/ALIGNMENTS.md). No se ha revisado la prioridad de las deducciones siguientes.

Sea A la matriz bipartita, P una de las d matrices de permutación que forman las clases cromáticas, J la matriz de unos. Entonces

    APᵀ+PAᵀ=J+I−D_P,

donde D_P es simétrica, binaria, de diagonal nula y grado n+1−2d. Sus aristas son los pares de filas en que ambas cruces faltan. Sumando en P se obtiene 2AAᵀ=d(J+I)−∑D_P. Para B=2A−J y C=BPᵀ, vale C+Cᵀ=2(I−D_P).

## Caso n=2d

Cada D_P es un emparejamiento perfecto. L=∑D_P es la matriz de adyacencia de un multigrafo regular de grado d. Vale

    BBᵀ=2(dI−L).

Por tanto el núcleo de Bᵀ se compone exactamente de los vectores constantes sobre cada componente de L. Análogamente el núcleo de B se obtiene de las componentes de L' en el lado de columnas. Para cada P, la forma cuadrática de C es no negativa, pues coincide con la de I−D_P. Si Cv=0 entonces (I−D_P)v=0 y Cᵀv=0. El recíproco se demuestra igual. En particular

    P ker B = ker Bᵀ.

Una permutación que lleva el espacio de vectores constantes por bloques de una partición al de otra lleva bloques enteros a bloques enteros, pues estar en el mismo bloque equivale a ser indistinguibles por todos los vectores del espacio. Así toda clase cromática da una biyección entre las componentes de los dos lados.

Cada bloque rectangular R×S de componentes tiene la mitad de aristas en cada fila y cada columna porque B1_S=0, Bᵀ1_R=0. En particular hay una arista y su color empareja R con S. De aquí que **todas las componentes de ambos lados tienen el mismo tamaño par m**. La restricción a R×S vuelve a ser una coloración perfecta de grado m/2 con m vértices por parte. Si m=2, las submatrices del bloque son permutaciones 2×2, sus colores forman un cuadrado latino en el cociente, y las permutaciones llevan signos cuyo producto tiene que ser −1 en cada rectángulo con una diagonal del mismo símbolo. Es la construcción estudiada por el investigador de la vía afirmativa. La posibilidad m=n da un bloqueo para iterar esta reducción.

## Caso d impar, n=2d+1, n>9

Aquí cada D_P es una 2-factorización individual, es decir, un grafo 2-regular. Los coeficientes fuera de la diagonal de ∑D_P son impares por la identidad de AAᵀ y cada fila suma 2d=n−1. Todos son uno. Por ello BBᵀ=(n+1)I−J y BᵀB=(n+1)I−J, usando la misma prueba en columnas. C es normal. Escribir

    D=D_P,   K=C−I+D,   Kᵀ=−K.

La normalidad implica KD=DK y

    −K²=(n+1)I−J−(I−D)².                           (1)

Se tiene K1=0. Todos los ciclos de D son impares. Para verlo restringir K a las filas y columnas de un ciclo de longitud l. Ese bloque conmuta con la adyacencia del ciclo. El autoespacio real de cada frecuencia distinta de 0 y l/2 es el plano de seno y coseno correspondiente. En cada plano el bloque es antisimétrico y por tanto conmuta con la rotación cíclica. En los autoespacios unidimensionales se anula. Así el bloque es circulante. Si l fuera par, su entrada en posiciones antipodales sería nula por antisimetría, imposible pues son posiciones que no son aristas de D y allí K vale ±1.

Sean l₁,…,l_k las longitudes impares de los ciclos, con k impar. Definir para l impar

    F_l(n) = ∏_{j=1}^{(l−1)/2} [n+1−(1−2cos(2πj/l))²].

Entonces las dos cantidades siguientes deben ser cuadrados de enteros

    n^{(k−3)/2} ∏ l_i,              n^{(k−3)/2} ∏ F_{l_i}(n).              (2)

En efecto, sea E la matriz cuyas columnas son los indicadores de los ciclos, Λ la diagonal de longitudes y U=EΛ^{-1/2}. El subespacio generado por U es el autoespacio para 2 de D y es invariante por K. La matriz antisimétrica T=UᵀKU cumple −T²=nI−vvᵀ, con v_i=√l_i. El producto de los autovalores no nulos de T es n^{(k−1)/2}, y su adjunta clásica es ese producto por la proyección vvᵀ/n sobre el núcleo. El cofactor principal de EᵀKE=Λ^{1/2}TΛ^{1/2} es pues la primera cantidad de (2), cuadrado entero por ser el cuadrado de un pfaffiano entero.

Para la segunda, usar la descomposición espectral de D en (1). Sobre los planos de frecuencias distintas de cero del ciclo l, los autovalores de −K² son los factores de F_l(n), cada uno dos veces. Son positivos por n>9. El producto de los autovalores no nulos de K es n^{(k−1)/2}∏ F_{l_i}(n), pues K es antisimétrica y su núcleo lo genera 1. Dividir por n da el cofactor principal de K y de nuevo un cuadrado de un entero. El caso k=1 está incluido.

Hay una condición aritmética adicional. Fijado un ciclo I de longitud l, sea s_{IJ} la suma de las entradas de C sobre filas de I en una columna cualquiera de otro ciclo J de longitud t. Es constante en J por la conmutación con D. Además es un múltiplo impar de l/mcd(l,t), por sumar l signos y porque al sumar el bloque entero por filas se obtiene un múltiplo de l. En el bloque propio la suma es −1 por la forma circulante de K. De C1=−1 y CCᵀ=(n+1)I−J se sigue

    ∑_{J≠I} t s_{IJ}=0,           ∑_{J≠I} t s_{IJ}²=l(n−l).

Los filtros siguen siendo necesarios. Su suficiencia no se ha establecido.
