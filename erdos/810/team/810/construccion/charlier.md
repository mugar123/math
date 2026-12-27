# Positividad de los cruces al separar los grados de un recuento

27-XII-2026. La idea surgió al buscar soportes geométricos mediante coincidencias de palabras. El lema trata las posiciones **después de condicionar a un emparejamiento arbitrario**. La distribución conjunta de los dos cruces no se supone independiente. El enunciado general de 810 sigue abierto en esta vía. Para una matriz indicadora arbitraria sólo se tiene de entrada un estadístico de dos valores, y el argumento usa que el soporte límite del recuento es no acotado y de un solo lado.

## 1. Criterio

Sea Z una sucesión de matrices de enteros no negativos de orden n que tiende a infinito. Las probabilidades y esperanzas no calificadas para Z se toman en una posición uniforme. Supongamos que los momentos de Z convergen a los de una ley ν sobre los enteros no negativos, con soporte no acotado y momento exponencial finito para algún parámetro positivo. Sean P_j sus polinomios ortogonales reales mónicos de grado j, con P_0=1. Aplicamos los polinomios entrada a entrada. Para

    B_j = P_j(Z)/n

se usan las normas habituales de matrices, en particular ||·||_* para la suma de los valores singulares. Supongamos para todo par fijo j<l que

    ||B_j||_* · ||B_l||_op → 0.                                          (1)

El criterio permite en su lugar que el producto escalar de las dos listas de valores singulares ordenadas de mayor a menor tienda a cero. Esto se sigue por la desigualdad de traza de von Neumann. Para la aplicación posterior basta (1).

Tomemos cualquier emparejamiento de s≥c n posiciones, con c>0 fijo. Escríbanse sus filas y columnas como (x_i,y_i), 1≤i≤s. Elegir i,t independientes y uniformes en [s] define las dos variables

    U=Z(x_i,y_t),             V=Z(x_t,y_i).

Para cualquier sucesión de funciones a_n de los enteros no negativos en [−1,1],

    liminf ( E[a_n(U)a_n(V)] − (E a_n(Z))² ) ≥ 0.                         (2)

En particular si una matriz de soporte A difiere de una función indicadora de Z en o(n²) posiciones y es densa, ningún emparejamiento compatible con A tiene tamaño lineal. La conclusión vale incluso si las posiciones del emparejamiento se permiten fuera de A y se pide sólo que los dos cruces de cualesquiera dos de ellas no estén a la vez en A. El error en cada cruce por las excepciones es o(n²)/s²=o(1), mientras que la coincidencia i=t cuesta a lo sumo 1/s.

### Prueba del criterio

Restringir B_j a las filas y columnas del emparejamiento, en el orden indicado, produce una matriz cuadrada D_j. La restricción no aumenta las normas nuclear ni de operador. El momento mixto satisface

    E[P_j(U)P_l(V)] = (n/s)² tr(D_j D_l).

Para j≠l tiende a cero por (1) y la desigualdad |tr(D_jD_l)|≤||D_j||_* ||D_l||_op en el orden conveniente. En particular, tomando j=0, los momentos de cada marginal convergen a los de ν. Este cálculo resuelve el cambio de ley al condicionar, aunque las proyecciones del emparejamiento no tengan distribución uniforme en las partes completas.

Pasemos a un límite en ley (U_*,V_*) sobre una subsucesión. La acotación de todos los momentos, con órdenes dobles y cuádruples si hace falta, da integrabilidad uniforme de cada producto fijo de polinomios. Ambas marginales tienen ley ν, que queda determinada por sus momentos. Además los polinomios son densos en L²(ν). En efecto, para una función g ortogonal a todos ellos, la serie ∑_t g(t)ν(t)z^t converge en un disco de radio mayor que uno por el momento exponencial y Cauchy–Schwarz. Todas sus derivadas en uno se anulan. La unicidad de la serie da g=0.

La ortogonalidad de los momentos mixtos de órdenes diferentes implica por tanto

    E[P_j(V_*) | U_*] = ρ_j P_j(U_*)             para todo j≥0,

con ρ_0=1 y |ρ_j|≤1. Para j>0 el polinomio mónico P_j está acotado inferiormente en la semirrecta no negativa. Su esperanza condicional conserva esa cota. Como P_j(t) tiende a infinito a lo largo de los átomos t de ν, es imposible tener ρ_j<0. Esta es la razón de la **positividad tras condicionar**. No basta que los polinomios sean ortogonales.

Desarrollando cualquier función acotada a en la base ortogonal se obtiene E[a(U_*)a(V_*)]≥(E_ν a)². En el caso de a_n variable, de cualquier subsucesión se puede extraer una ulterior con convergencia puntual de a_n en todos los enteros no negativos. La tensión de las leyes y la acotación por uno permiten pasar al límite, lo que prueba (2).

## 2. Palabras con coordenadas de alfabeto creciente

Sean k=k(n) y q=q(n) con q→∞ y k/q→λ∈(0,∞). A cada fila x y columna y asignamos palabras u(x),v(y) de longitud k en un alfabeto de tamaño q. Suponemos que en cada una de las dos partes, bajo la ley uniforme, todo conjunto de t coordenadas distintas tiene ley uniforme producto, para cada t fijo a partir de un cierto orden. Las palabras de los dos lados pueden pertenecer a códigos diferentes y se permiten repeticiones.

Defínase el recuento

    Z(x,y) = #{i : u_i(x)=v_i(y)}.

Entonces se verifica (2). En particular, ningún soporte denso que dependa sólo del número de coincidencias admite una coloración de coste lineal para 810. El resultado vale también si se toma como soporte, por ejemplo, la ausencia total de coincidencias.

**Prueba.** Para t fijo, el momento factorial E[(Z)_t] es (k)_t/q^t y tiende a λ^t, de modo que la ley objetivo es Poisson de media λ. Para el cálculo de las normas conviene usar polinomios dependientes de k,q. Pongamos p=1/q y

    R_j(Z) = j! ∑_{|I|=j} ∏_{i∈I} (1_{u_i=v_i}−p).

Son polinomios mónicos en Z. En efecto el generador de R_j/j! es

    (1+(1−p)w)^Z (1−p w)^{k−Z}
    = ∑_{h=0}^k binom(Z,h) w^h (1−p w)^{k−h}

para Z entero entre 0 y k. Para j fijo los coeficientes del polinomio convergen a los de

    P_j(t) = j! [w^j] (1+w)^t exp(−λw),

los polinomios de Charlier mónicos. Su ortogonalidad se comprueba tomando esperanza del producto de dos series generadoras. Para T de ley Poisson(λ),

    E[(1+w)^T(1+z)^T exp(−λ(w+z))] = exp(λwz).

Tómese una base ortonormal de funciones reales en el alfabeto uniforme formada por la constante uno y φ_a, 1≤a<q. Por completitud

    1_{b=c}−p = q⁻¹ ∑_{a=1}^{q−1} φ_a(b) φ_a(c).

Al sustituir en R_j aparecen binom(k,j)(q−1)^j productos de funciones del lado de filas por funciones del lado de columnas. En cada lado las funciones son ortonormales en la medida uniforme por la hipótesis para 2j coordenadas. Por tanto R_j(Z)/n tiene exactamente esos valores singulares no nulos, todos iguales a j! q^{−j}. Así su norma nuclear es O_j(q^j) y su norma de operador es O_j(q^{−j}). Para j=0 se obtiene en efecto la matriz constante dividida por n.

Con estos polinomios variables, el producto requerido para j<l es O_{j,l}(q^{j−l}) y tiende a cero. En los momentos mixtos se pueden cambiar R_j por P_j a coste o(1) por la convergencia de coeficientes y la acotación de todos los momentos en los cruces. Esta última también se deduce inmediatamente de s≥cn y de que cada marginal de los cruces tiene densidad relativa a lo sumo c^{−2} respecto de las posiciones uniformes. Queda así probado el criterio en esta situación. No se afirma que la norma de operador de P_j(Z)/n tenga el mismo orden que la de R_j(Z)/n cuando k/q tiende lentamente a λ.

## 3. Qué falla al trasladarlo a una tabla rectangular

Con r filas y M columnas la normalización natural es 1/√(rM), y el factor frente a la traza en la primera prueba es rM/s². En la ampliación por [tuplas de columnas](../orquestador/tuplas_completas.md) una clase puede tener s proporcional a r y M/r no acotado. Además, dentro de una clase todas las columnas salvo una componente quedan fijadas. No se puede invocar sin prueba la ley marginal original para los cruces.

Más precisamente, el argumento por momentos sigue siendo válido en una sucesión de emparejamientos rectangulares si en cada proyección del **propio emparejamiento** las funciones de producto de la sección 2 tienen matrices de Gram de norma acotada a cada orden fijo, y las marginales de Z en los cruces convergen en momentos a la ley Poisson indicada. En efecto las normas de operador de las matrices de funciones divididas por √s son entonces acotadas. Esto conserva las dos cotas de normas de la segunda sección para las matrices restringidas, normalizadas por s. La afirmación no establece esas hipótesis para el procedimiento de pivotes.

Con un recuento de Bernoulli de parámetro constante y número fijo de copias se obtienen polinomios de Krawtchouk y una ley binomial con soporte finito. La desigualdad ρ_j≥0 deja de estar justificada. De hecho una pareja de Bernoulli con P(1,1)=0 y marginal p≤1/2 tiene correlación de primer grado −p/(1−p). Se requieren nuevas ideas para obtener del 810 general un recuento apto para la prueba o construir ejemplos cuyas escalas espectrales permanezcan solapadas.
