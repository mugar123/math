# Cociente local por cubiertas de conjugados, o cubos arbitrariamente grandes

27-XII-2026. Argumento candidato para la rama métrica del problema 810. Parte de la extracción de [productos cortos](../obstruccion/proyecciones.md), del cambio de intervalos de [caminos en un grupo métrico](../../../notes/metric-paths.md) y de la propuesta del principal de usar un único 1 por bloque junto con Ramsey. No usa el paso auxiliar de cuatro palabras. Esta ruta es independiente de la estabilización mediante [Sanders](../obstruccion/sanders.md).

## Hipótesis y preparación

Se opera en una sucesión de grupos con distancia biinvariante. Fijemos r=512, s=6r, L=2s+10 y 0<η<10⁻⁵. Sea A un conjunto finito simétrico que contiene la identidad, contiene al menos cn puntos 1-separados y tal que A^L se cubre por Cn bolas de radio η. Sean X,Y⊂A listas de coordenadas de filas y columnas, 1-separadas en cada familia. Tenemos al menos δn² celdas ocupadas en esas listas con coordenadas de colores Z separadas en 1, con

    d(xy,Z_{T(x,y)}) ≤ η.

Se quiere un rectángulo completo con productos diagonales de mismo color.

Para ver cómo conseguir estas condiciones en el [teorema 1.9 de Gowers y Long](https://arxiv.org/abs/1904.08732), se toma el parámetro b=10¹² y ε=1/b. Usamos las coberturas de la sección 3 de [la nota de proyecciones](../obstruccion/proyecciones.md) hasta elegir Y′ de tamaño lineal con Y′y₀⁻¹⊂P, en la notación de esa nota. El conjunto de filas X* con grado lineal en Y′ tiene tamaño lineal por el grado mínimo de las columnas. Los conjuntos xY′, x∈X*, se cubren conjuntamente por O(n) bolas de radio 6ε. Cada uno ocupa un número lineal de centros distintos por separación. Por doble recuento, para algún x₀ hay un número lineal de filas x que comparten algún centro con x₀. En esas filas, x₀⁻¹x está a distancia ≤12ε de un elemento de Y′(Y′)⁻¹⊂P². Se retienen esas filas y las columnas Y′, normalizando las filas por x₀⁻¹ a izquierda, las columnas por y₀⁻¹ a derecha y los colores por ambos multiplicadores. Quedan Ω(n²) celdas.

Tomar como A esas dos listas, sus inversas y la identidad. El conjunto P es simétrico y contiene la identidad. El mismo conteo de la cobertura de P⁴ en la nota de proyecciones, con k pasos, cubre P^k por O_k(n) bolas de radio 2(48k+24(k+1))ε. En detalle, para cada factor popular hay Ω(n) testigos d_i b_i⁻¹ a distancia 48ε, con d_i,b_i en la lista de columnas anterior a la restricción. Se sustituyen los k+1 factores y*⁻¹d₁, b_i⁻¹d_{i+1}, b_k⁻¹y* por centros de la cubierta de Y⁻¹Y a 24ε. Fijados los factores populares y un y* de la lista, los centros recuperan los testigos sucesivamente por separación. Hay Ω(n^k) listas distintas por producto, de un total O_k(n^{k+1}), y listas disjuntas para productos más separados que el radio indicado. Por maximalidad se obtiene la cubierta. Para A^L basta así η=(12L+2(96L+24(2L+1)))ε<10⁻⁵. Ninguna constante de densidad afecta a la elección de b.

## Cubiertas locales y complejidad

Todo subconjunto de A^{L−1} dentro de una bola de radio 1/5 tiene una red de radio 2η de tamaño acotado. En efecto una colección a distancias estrictamente mayores que 2η se multiplica a izquierda por los cn elementos 1-separados de A. Las distintas copias están separadas por al menos 3/5. La cobertura de A^L da la cota K=⌈C/c⌉. En particular, si coloreamos A² por una red maximal global con distancias estrictamente mayores que 2η, asignando a cada elemento uno de los centros a distancia ≤2η, toda bola de radio 1/10 tiene a lo sumo K colores.

Escribamos Ad_g(v)=gvg⁻¹. Para v∈A^s sea l(v) el menor número de bolas de radio 2η que cubren Ad_{A²}(v). Se tienen las siguientes reglas siempre que entradas y resultado estén en A^s.

* Si d(v,w)≤1/10, entonces l(w)≤K l(v), por refinamiento de las bolas ampliadas en 1/10. En particular l(v)≤K si d(v,1)≤1/10.
* l(v⁻¹)=l(v) y l(vw)≤K l(v)l(w), por refinamiento de las bolas de productos de radio 4η.
* Para h∈A^r, l(Ad_h(v))≤K² l(v). En efecto A^{r+2} está a distancia ≤2η de F A² para algún F⊂A^{r+2} de tamaño ≤K. Se escoge maximal una familia de f para los que las copias fS de la lista 1-separada S de A están mutuamente a distancia estrictamente mayor que 2η. La cobertura demuestra la cota y la maximalidad da la aproximación. Si g∈A², se aproxima gh por f a con a∈A². Así Ad_{gh}(v) está a distancia ≤4η de Ad_f Ad_a(v). Se refinan las bolas de radio 6η.

En todos los refinamientos los puntos de llegada están en A^{s+4}, de modo que se aplica la cota local.

Para cada entero B positivo, sea Z_B={v∈A^s:l(v)≤B}. Se pasa a una subsucesión en la que para cada B el máximo cardinal de un subconjunto de Z_B a distancias estrictamente mayores que 1/10 tiene límite M_B entero o infinito.

## Caso de supremo finito

Si M=sup_B M_B es finito, elíjase B con M_B=M. Para cada B′ fijo mayor que KB, una red maximal de tamaño M en Z_B cubre Z_{B′} a radio 1/10 para n grande. De lo contrario el empaquetamiento crecería. En particular Z_{B′}=Z_{KB} por la primera regla. Escogiendo B′ mayor que K(KB)² y K²(KB), el conjunto Z=Z_{KB} contiene los elementos a distancia ≤1/10 de la identidad en A^s, y está cerrado bajo inversos, productos y conjugaciones por elementos de A^r cuando las entradas y la salida siguen en A^s.

En A^r se define x~y por x⁻¹y∈Z. Es una equivalencia. En Γ=A^r/~, se toma [x]⁻¹=[x⁻¹], y [x][y]=[p] si (xy)⁻¹p∈Z, dejando el producto sin definir si no hay tal p. Para cambiar x,y por x′,y′ se usa

    (x′y′)⁻¹xy=Ad_{(y′)⁻¹}((x′)⁻¹x) · (y′)⁻¹y.

El producto y sus factores están en A^{4r}. Al combinarlo con (xy)⁻¹p se vuelve a A^{3r}. La unicidad, el cambio de p y el inverso se comprueban por las mismas reglas. Si [x][y]=[p], [y][z]=[q], [p][z]=[u] y [x][q]=[v], entonces

    (xyz)⁻¹u=Ad_{z⁻¹}((xy)⁻¹p) · (pz)⁻¹u,        (xyz)⁻¹v=(yz)⁻¹q · (xq)⁻¹v.

Todos los términos están en A^{5r} y u⁻¹v∈Z. Esto da asociatividad cuando ambas asociaciones existen. El neutro y los inversos verifican directamente los axiomas de grupo local de [Breuillard–Green–Tao, definición B.1](https://arxiv.org/abs/1110.5008).

Sea V la imagen de A. Todos los productos de hasta r elementos de V existen y coinciden con la clase del producto de representantes. Para j≤r, |V^j|≤Cn por la cobertura métrica, mientras |V|≥cn/M porque las listas 1-separadas tienen multiplicidad a lo sumo M en cada clase. Para esto último se traslada la clase de un representante hasta Z. La misma cota, con separación 1−2η, se aplica a una lista de productos representantes de colores distintos. Cada color corresponde a una única clase de producto por proximidad. Se escogen independientemente representantes de filas, columnas y de colores en cada clase, conservando en esperanza al menos δn²/M³ celdas. La tabla resultante tiene etiquetas producto exactas en Γ e inyectivas en cada lista.

El conjunto V² es un grupo aproximado local de constante acotada. Los productos de hasta 200 elementos existen. Una familia maximal de trasladados disjuntos wV, con w∈V⁴, tiene tamaño O(1) al estar en V⁵ y su maximalidad da una cubierta de V⁴ por esos wV². Se añaden los inversos de los centros. Por el teorema 2.10 de Breuillard–Green–Tao, V⁸ contiene un subgrupo finito genuino o un intervalo de potencias distintas de longitud tendiendo a infinito tras extraer una subsucesión. Se usa el razonamiento para grupos locales del paso 4 de [la nota de energía](../obstruccion/energia.md), incluido el levantamiento de una coordenada de la nilprogresión.

Denotemos ese conjunto por D. Para bases u,v∈V⁹ se marca (a,b)∈D² cuando la fila u a y la columna b⁻¹ v forman una celda conservada. Para cada a,b y cada celda hay una pareja de bases que la produce. La densidad en algún tablero de D² es Ω(1) y las filas y columnas no colapsan por cancelación de productos cortos. El [teorema 5 de Solymosi](https://arxiv.org/abs/1309.0133) da cuatro posiciones marcadas con productos a b⁻¹ iguales en diagonal. Para el intervalo de potencias se aplica en el grupo cíclico de orden doble de su longitud, con diferencias de exponentes, cuyo valor es inequívoco en ese rango. La igualdad se levanta a las potencias por las propiedades locales citadas. En el tablero original los dos productos de la diagonal son iguales en Γ, lo que da la contradicción.

## Caso de supremo infinito

Para cada dimensión binaria fija t construiremos, para n suficientemente grande, Ω_t(n) tuplas (g_u : u∈{0,1}^t) de elementos de A. Sus vértices base a=g_0 son 1-separados entre tuplas. Dentro de cada tupla los vértices están a distancias superiores a 1/40. Para cada par de índices, los dos colores de red en A² de

    g_u⁻¹ g_v,     g_u g_v⁻¹

son los mismos en todas las tuplas. Además, dentro de una tupla, los colores para dos índices con un sufijo común no cambian si ese sufijo se sustituye en ambos por otro igual de largo.

En dimensión cero sirve la lista 1-separada. Supongamos que en dimensión t tenemos al menos ρn tuplas. Tomamos J>2C/ρ. Hay un B fijo, que puede depender de esta etapa, que proporciona tantos b_j∈Z_B separados más de 1/10 como se necesiten a continuación. Sea c_u el centro de color de a⁻¹g_u común a las tuplas. Podemos conservar J índices con

    d(b_j b_k⁻¹,c_u c_v⁻¹)>1/40+6η     para todos j≠k y todos u,v.

Para j,u,v fijos se prohíbe a lo sumo un k por separación. Las condiciones inversas aparecen intercambiando u,v, así que basta comenzar con J(1+4^t) índices y elegir ávidamente.

Los productos a b_j pertenecen a A^{s+1}. Asignamos a cada uno un centro de la cubierta de A^L. Para cada j, distintos a tienen centros distintos por separación. El total de incidencias es al menos Jρn>2Cn. Por doble recuento hay j≠k fijos para los cuales Ω(n) pares de bases a,a′ cumplen

    d(a⁻¹a′, b_j b_k⁻¹) ≤ 2η.

Son pares disjuntos en cada lado. Se yuxtaponen las dos tuplas como las mitades dadas por el último bit. Ninguna pareja (g_u,g′_v) queda a distancia ≤1/40, pues eso situaría b_j b_k⁻¹ a distancia ≤1/40+6η de c_u c_v⁻¹.

Para cada pareja cruzada de posiciones, los cocientes g_u⁻¹g′_v están en una bola de radio 6η al usar los dos centros c y la aproximación entre bases. Para los del otro orden se usa

    g_u (g′_v)⁻¹=(g_u a⁻¹) · Ad_a((a⁻¹a′)⁻¹) · (a′(g′_v)⁻¹).

Los factores externos tienen colores fijos. El central está a distancia ≤2η de Ad_a(b_k b_j⁻¹), cuyos valores se cubren por B² bolas de radio 4η por definición de Z_B. Así los cocientes cruzados se cubren por un número acotado de bolas de radio ≤10η. Cada bola encuentra a lo sumo K colores. Las expresiones inversas tienen la misma propiedad por inversión. Por palomar se mantienen Ω(n) tuplas con todos los colores fijos. La invariancia de sufijos comunes se conserva porque ambas mitades ya usaban los mismos colores. Esto completa la inducción.

En el cociente g_u g_v⁻¹, cambiar un sufijo común cuesta ≤4η. Cambiar un prefijo común cuesta lo mismo por la identidad

    d(a b⁻¹,c d⁻¹)=d(a⁻¹c,b⁻¹d),

aplicando la propiedad de sufijos al otro tipo de cociente. Cambiar un intervalo común cuesta ≤8η, intercalando como en [caminos](../../../notes/metric-paths.md) un índice con prefijo e intervalo del primero y sufijo del segundo.

Para completar la prueba se usa la propuesta de Ramsey del principal. Fijada k, se toma t=km con m suficientemente grande. Se codifica cada símbolo de [m] por un único bit 1 en su bloque de m posiciones. Para dos palabras con un conjunto fijo de discrepancias y valores fijados en las posiciones discrepantes, los cocientes g_u g_v⁻¹ se alcanzan desde cualquier representante en a lo sumo k pasos de longitud ≤8η cambiando símbolos comunes de uno en uno. Hay a lo sumo O_k(1) colores de red en esta bola de pasos. En efecto en un paso se pasa sólo por la bola de radio 10η del centro anterior, que encuentra ≤K colores. Ordenamos la lista de colores por cada elección de las discrepancias y coloreamos cada pareja por el índice de su color en esa lista.

Por Ramsey finito podemos restringir cada bloque a dos símbolos de forma que el índice sea constante para cada patrón de discrepancias y de órdenes relativos en cada bloque. Para verlo se toma una lista creciente de k más el número de discrepancias de símbolos distintos en [m], se asignan por orden a los k bloques, uno en los comunes y dos en los discrepantes según el patrón de órdenes, y se colorea la lista por el índice. Hay finitos patrones. Ramsey sucesivo da una lista de 2k símbolos homogénea para todos, y se dan dos consecutivos a cada bloque. Con las discrepancias y sus valores fijos, el índice ahora constante corresponde a una misma lista de colores. Por tanto cambiar cualesquiera símbolos comunes simultáneamente altera el cociente a lo sumo en 4η.

Como en la nota de caminos, se escogen dos centros de cubrimiento u,v uniformes independientes entre a lo sumo Cn posibilidades cada uno. Se marca un par de cadenas i,j si hay una celda activa (x,y) con d(x,u g_i)≤η y d(y,g_j⁻¹v)≤η. Para cada i,j la probabilidad es al menos δ/C² por separación y cobertura de xg_i⁻¹,g_j y. En algún tablero de pares de cadenas binarias de longitud k se alcanza esa densidad. Para k arbitrariamente grande, el [teorema de Hales–Jewett de densidad](https://annals.math.princeton.edu/2012/175-3/p06) de cuatro letras da los cuatro vértices de un rectángulo, cuyas cadenas en diagonal cambian símbolos comunes y conservan todas las discrepancias. Los puntos originales son distintos en cada parte por la separación 1/40. Los colores de la diagonal están a distancia ≤10η y por tanto coinciden. Esto termina el caso de supremo infinito.

## Alcance

La preparación usa Gowers y Long sólo cuando hay Ω(n⁵) parejas de rectángulos con las mismas etiquetas. Si se verifica el argumento, una sucesión densa admisible tendrá o(n⁵) de estas parejas. No se puede deducir sin otro paso la imposibilidad de dicha sucesión.
