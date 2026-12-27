# Un mismo conjunto de símbolos no admite tres subcuadrados completos en la construcción por signos

27 de diciembre de 2026. Teorema **condicional al criterio** de [signos.md](signos.md). Es una restricción de esa vía a 810 y no una prueba del enunciado general.

## Resultado

Sea L un cuadrado latino de orden n y H una matriz de signos compatible, esto es, el producto de los signos es −1 en todo rectángulo con dos símbolos opuestos iguales. Sea Z un subconjunto de k≥3 símbolos. **Hay a lo sumo dos subcuadrados latinos de orden k cuyos símbolos sean exactamente Z.** Si hay dos, cada bloque cruzado de H entre ellos es también una matriz de Hadamard de orden k.

En particular, no se puede formar L por un cociente latino de orden m≥3 con un cuadrado latino de tamaño k≥3 en cada bloque, usando en cada bloque la clase de símbolos del cociente. Para k=2, el argumento por coeficientes sobre F₂ de [signos.md](signos.md) descarta m>4.

## Dos lemas lineales

Considérese primero un cuadrado latino de orden k con matriz de signos compatible B. Para cada símbolo a, la matriz Q_a tiene entrada B[x,j] si la celda (x,j) es de símbolo a y cero en otro caso. Es monomial ortogonal. Poniendo p_a(x)=j para el lugar de a en la fila x, y u_x=B[x,p_a(x)] cuando se fije a, la convención será

    (Q_a)_{x,p_a(x)}=u_x.

La compatibilidad equivale a que BQ_aᵀ tenga unos en la diagonal y parte fuera de la diagonal antisimétrica. Por tanto

    BQ_aᵀ+Q_aBᵀ=2I,       Q_aᵀB+BᵀQ_a=2I.                (1)

La segunda identidad se obtiene multiplicando la primera por Q_aᵀ a la izquierda y por Q_a a la derecha. Como ∑_a Q_a=B, la suma de las identidades da BBᵀ=BᵀB=kI.

**Lema 1.** Si Y es real simétrica y conmuta con todas las Q_a, entonces Y es escalar.

En efecto Y conmuta también con las traspuestas, con B y con Bᵀ. Por (1),

    Q_aᵀ BY + Y Bᵀ Q_a=2Y.

La diagonal en la columna j=p_a(x) da B[x,j](BY)[x,j]=Y[j,j]. Variando el símbolo, esto vale para todas las celdas, luego BY=B diag(Y). La invertibilidad de B da Y=diag(Y). La conmutación con todas las Q_a iguala todas sus entradas diagonales porque las p_a llevan cualquier índice a cualquier otro al variar a. □

**Lema 2.** Si k≥3 y la matriz real U cumple Q_a U Q_a=U para todo a, entonces U=0.

La identidad Q_a U=U Q_aᵀ en la posición (x,x) implica U[p_a(x),x]=U[x,p_a(x)]. Al variar a se deduce Uᵀ=U. Sea W la matriz W[x,j]=B[x,j]U[x,j]. Para x≠y se tiene

    U[y,p_a(x)] = U[p_a(x),y] = u_x u_y U[x,p_a(y)],
    B[y,p_a(x)] = −u_x u_y B[x,p_a(y)].

La primera igualdad usa la simetría y la identidad Q_a U=U Q_aᵀ. La segunda es la compatibilidad. Así W[x,p_a(y)]=−W[y,p_a(x)]. Escribamos r_x y c_j para las sumas por filas y columnas de W. Sumando en y para cada x, con j=p_a(x), resulta

    r_x + c_j = 2W[x,j].

Al variar a esta relación vale para todo x,j. Si T es la suma total, sumar la relación sobre la tabla da 2kT=2T, conque T=0. Sumando en cada fila y cada columna se obtiene (k−2)r_x=(k−2)c_j=0. Sigue W=0, y como B solo tiene signos, U=0. □

## Prueba del resultado

Dos subcuadrados distintos de símbolos Z tienen sus conjuntos de filas y de columnas disjuntos. Si compartieran una fila, en ésta los símbolos Z determinarían las mismas columnas y una sola de esas columnas fijaría todas sus filas. El mismo argumento se aplica al compartir una columna.

Sea a₀∈Z. Ordenamos cada subcuadrado de modo que a₀ esté en su diagonal y cambiamos signos de filas de H para hacer positivos esos signos. Esto no afecta a la compatibilidad. Escribamos B_i para cada bloque de signos de un subcuadrado, Q_i^a para sus matrices locales según la convención de los lemas y X_{ij} para el bloque de H en filas del subcuadrado i y columnas del j. Cada Q_i^{a₀}=I. Para cualquier i≠j, la condición sobre celdas de a₀ da

    X_{ji}ᵀ=−X_{ij}.

La condición para cualquier a∈Z entre las dos diagonales de a da X_{ij}(Q_j^a)ᵀ=−Q_i^a X_{ji}ᵀ. Por tanto, para todo a∈Z,

    Q_i^a X_{ij}=X_{ij}(Q_j^a)ᵀ,      (Q_i^a)ᵀ X_{ij}=X_{ij} Q_j^a.       (2)

De (2), X_{ij}X_{ij}ᵀ conmuta con todas las Q_i^a. Por el lema 1 es escalar, y sus entradas diagonales son k por estar llenas de signos las filas de X_{ij}. De ahí X_{ij}X_{ij}ᵀ=kI. En particular se ha demostrado la afirmación sobre los bloques cruzados, sin suponer de antemano su invertibilidad.

Si hubiese tres subcuadrados, entonces U=X_{12} X_{23} X_{31} sería invertible. Aplicando (2) tres veces se obtiene Q_1^a U=U(Q_1^a)ᵀ para cada a, imposible por el lema 2. □

## Alcance

Con un cociente latino de orden m, un símbolo del cociente corresponde a m subcuadrados sobre los mismos k símbolos finos, lo que prueba la consecuencia indicada. En cambio, un cuadrado latino arbitrario puede tener pocos subcuadrados. El teorema por sí solo no da una cota para n. El testigo de orden 16 de `signos.py` para `3dd` contiene ejemplos con exactamente dos subcuadrados de orden 4 sobre los mismos cuatro símbolos, de modo que no se puede sustituir «dos» por «uno».
