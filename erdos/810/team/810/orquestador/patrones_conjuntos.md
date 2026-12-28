# Orientaciones simultáneas de colores independientes

28 de diciembre de 2026. Lema condicional de trabajo. Se añade una hipótesis sobre las correlaciones de las filas a la [cota de octaedros](../../../notes/octahedra.md). La localización de [patrones en un color](../construccion/patrones_orientados.md) no requiere esa hipótesis.

## Un cálculo de cuatro momentos

Sean X,Y,I conjuntos de n elementos, con posibilidad de completar con vértices sin incidencias. Para cada i en I se da una inyección parcial p_i de X en Y. Sus gráficos son disjuntos. Escribimos Ω para el número de parejas ordenadas de rectángulos con las mismas letras en la tabla de filas X, columnas I y entradas p_i(x), admitiendo degeneraciones y exigiendo que estén definidas sus ocho celdas. La permutación de papeles no cambia Ω. En efecto los ocho triples de cualquier pareja de rectángulos tienen la forma

    (x_{ac}, i_{bc}, y_{ab})     para a,b,c en {0,1}.

Cada permutación de los tres tipos se obtiene permutando los índices a,b,c, y el recuento conserva las multiplicidades.

Para una matriz real B en X por Y, con entradas de valor absoluto a lo sumo uno, defínanse

    D(B) = ∑_{x,x'} (E_y B(x,y) B(x',y))⁴,
    f_i(x,u) = B(x,p_i u) si está definido, y cero en otro caso.

Todas las medias se toman uniformes. La norma de corte es el máximo de la suma en valor absoluto sobre un rectángulo dividida por n². Cada uno de los t≥1 índices i_j se muestrea uniforme e independientemente. Sea h_j(x,u) igual a f_{i_j}(x,u) o f_{i_j}(u,x), con sentido prefijado. Entonces

    E ||∏_j h_j||_□⁴ ≤ (Ω D(B) / n⁶)^{1/4}.                  (1)

Se admite usar una matriz distinta en cada factor. Basta tener la cota D(B) para uno de ellos.

**Prueba.** La cuarta potencia de la norma de corte de h es a lo sumo la media de

    h(x,u) h(x',u) h(x,u') h(x',u'),

por dos aplicaciones de Cauchy–Schwarz. Tomando esperanza en los índices obtenemos el producto de las correspondientes medias en i, una por factor. Basta acotar la media cuadrática de una de ellas, pues todas tienen valor absoluto a lo sumo uno. Intercambiando los pares de variables si es preciso, la media a considerar es

    F(x,x',u,u') = E_i f_i(x,u) f_i(x',u) f_i(x,u') f_i(x',u').

Para una cuádrupla y en Y⁴, sea μ(y) el número de elecciones de u,u',i,i' con

    y = (p_i u, p_i u', p_{i'} u, p_{i'} u').

Si Λ(y)=E_x ∏_{s=1}⁴ B(x,y_s), se tiene

    E_{x,x',u,u'} F²
      = n⁻⁴ ∑_y μ(y) Λ(y)²
      ≤ (n⁻⁴ ∑_y μ(y)²)^{1/2} (E_y Λ(y)⁴)^{1/2}
      ≤ (Ω D(B) / n⁶)^{1/2}.

En la última desigualdad se usa |Λ|≤1 y E_y Λ(y)²=D(B)/n². Así se obtiene (1). Con dos copias de la misma matriz se obtiene el exponente 1/2 en vez de 1/4 por Cauchy–Schwarz sobre las dos medias. □

Una variante de la misma cuenta da mezcla en las variables u,i cuando se fija x. Para M_x(u,i)=f_i(x,u), la media de los productos en rectángulos de M_x, promediada en x, es n⁻⁴ ∑ μ(y) Λ(y). Por Cauchy–Schwarz resulta

    E_x ||M_x||_□⁴ ≤ (Ω D(B) / n⁶)^{1/2}.                 (2)

Se puede sustituir la fila B(x,·) por el producto de un número fijo de filas independientes, incluso de matrices distintas con entradas acotadas por uno. Se sustituye Λ por un producto de medias y basta nuevamente controlar la media cuadrática de una de ellas.

## Consecuencia para 810

Supóngase que la máscara de las celdas coloreadas es A, se cumple la condición arcoíris y, para algún p entre 0 y 1/2, se tiene

    Ω D(A−p) = o(n⁶).                                    (3)

Esto se cumple si D(A−p)=O(n), por la cota de octaedros. Una condición suficiente para D(A−p)=O(n) es que la norma de operador euclídea de B=A−p sea O(√n). En efecto D(B)≤||BBᵀ||_F²/n²≤||B||_op² ||B||_F²/n². Si Ω=O(n⁴), para (3) basta la convergencia de A a p en norma de corte, pues entonces D(A−p)=o(n²) por la cuenta de rectángulos con entradas centradas.

Tomemos t colores y el conjunto U de filas comunes a sus dominios. Un par distinto x,u de U tiene, para cada color i, tres estados posibles. Son el arco x→u si A(x,p_i u)=1, el arco u→x si A(u,p_i x)=1 y la ausencia de ambos. **Para una fracción 1−o(1) de las t-tuplas, los estados de cada pareja se comportan en norma de corte como t elecciones independientes con probabilidades p,p,1−2p.** Precisamente, la diferencia entre el indicador de cualquier patrón prefijado de t estados y el producto de esas probabilidades, restringida a U², tiene norma de corte o(1). El error se normaliza por n². Se puede restringir a cualquier subconjunto de U, aun elegido tras conocer los colores. Es suficiente expandir cada indicador de arco como p+f_i en el sentido correspondiente, y la ausencia como 1−2p menos las dos desviaciones, usando (1) y despreciando la diagonal. El número t se mantiene fijo.

Por tanto, para h fijo y una prescripción de estados en las t capas y en todos los pares de h vértices, el número de realizaciones inyectivas en U es

    |U|^h ∏_{pares, capas} probabilidad del estado + o(n^h).

Se sustituyen los factores uno a uno por su valor constante. Fijadas las otras h−2 filas, los factores restantes que contienen una de las dos filas del par se separan como dos funciones de una sola variable acotadas por uno. Para las t capas del mismo par se ha aplicado (1) antes de esta sustitución. Si la densidad es d>0, la esperanza de |U| es al menos d^t n por convexidad, así que hay una fracción acotada inferiormente de elecciones con |U| lineal.

El cálculo admite orientaciones distintas en los productos en (1), siempre con un solo sentido por color independiente. No controla el producto de las dos orientaciones de **un mismo color**. El [ejemplo con desfase](../obstruccion/desfase.md) constituye una barrera a exigir que todo producto de ese tipo tenga la densidad de mezcla. La condición (3) tampoco se deduce sólo del hecho de que Ω=o(n⁵) y D(A−p)=o(n²).

## Restricción de las letras

El [argumento rectangular](../../../notes/unbalanced-octahedra.md) del principal permite retener sólo s columnas Y₀, con s→∞ arbitrariamente despacio respecto a n, y considerar indefinidas todas las demás entradas de p_i. Definamos D₀ por la misma fórmula que D con la media en Y₀. Si D₀=O(n²/s), resulta

    E_{x,x',u,u'} F² = o((s/n)³).

En efecto la suma de Λ² sobre Y₀⁴ es s⁴ D₀/n²=O(s³), y tras la restricción Ω=o(s³ n²). La cuenta de Cauchy–Schwarz con el denominador n⁴ da el resultado. También la media de los productos en rectángulos de M_x, promediada en x, es o((s/n)³) por (2). La escala (s/n)³ es la cota trivial de la probabilidad de cuatro posiciones definidas en un rectángulo de la tabla de los p_i tras restringir las letras, ya que cada grado es a lo sumo s. Este control no da un error relativo si esa probabilidad es mucho menor, por ejemplo si es del orden de (s/n)⁴. Tampoco se sabe imponer D₀=O(n²/s) en toda subfamilia creciente.
