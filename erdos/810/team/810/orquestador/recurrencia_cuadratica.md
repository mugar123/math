# Recurrencia para dos acciones binarias conjugadas por una aplicación cuadrática

27-XII-2026. Argumento de investigación para el [modelo de dos acciones regulares](recurrencia.md). La prueba usa los teoremas de Balog–Szemerédi–Gowers y Freiman–Ruzsa en espacios vectoriales binarios, sólo en sus formas cualitativas con constantes dependientes de la densidad. El lema que obtiene un fragmento afín de las frecuencias de las derivadas es el paso habitual del argumento inverso de Gowers. Se incluye el cálculo para fijar las normalizaciones. No se afirma que la hipótesis sobre el grado se pueda imponer en el problema general.

## 1. Resultado

El informe de Xiuzhi Yang del 25 de diciembre de 2026 [descarta energía aditiva de orden cúbico en la gráfica de un transversal binario denso](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/additive-energy-obstruction/proof.md). La hipótesis de polarización que se usa aquí fuerza energía de orden a lo sumo cuadrático. En efecto, para cada desplazamiento de entrada no nulo, cada diferencia de salida admite a lo sumo 2^c preimágenes. El régimen de energía y la exigencia de disjunción en toda la extensión son diferencias relevantes entre ambas obstrucciones.

Sea V un espacio de dimensión m sobre el cuerpo binario, n=2^m. Se identifica ξ del dual con el carácter χ_ξ(x)=(−1)^{ξ(x)}. Para una permutación α de V de grado algebraico a lo sumo dos sea

    B(d,x) = α(d+x)+α(d)+α(x)+α(0),       B_d x = B(d,x).

Es bilineal alternante. El superíndice * denota la traspuesta entre espacios duales. Supongamos que existe una constante fija c tal que

    dim ker B_d ≤ c                      para d≠0.                     (1)

Se consideran las acciones U_h x=x+h y V_h=α⁻¹ U_h α. Dado δ>0, hay κ=κ(δ,c)>0 tal que, para m suficientemente grande, todo conjunto S⊂V de tamaño al menos δn satisface

    E_{h,s∈V} 1_S(s) 1_S(U_h V_h U_h s) ≥ κ.                           (2)

En particular no se puede satisfacer (1) de [recurrencia.md](recurrencia.md) en estas circunstancias. Por ejemplo en el cuerpo de 2^m elementos y con m impar, α(x)=x³ es una permutación y B(d,x)=dx(d+x) tiene para d≠0 exactamente dos ceros en x.

En lo que sigue podemos normalizar α(0)=0 por traslación de la llegada, sin alterar V_h ni B. Todas las cotas O(1), los subespacios de codimensión acotada y las densidades positivas independientes de m en los argumentos por sucesiones se entienden en cada subsucesión pertinente.

## 2. Cálculo de la media

Escríbase f=1_S, T_d=I+B_d, F_d(s)=f(s) f(s+d). El paso U_h V_h U_h lleva s a s+d exactamente si

    α(s+h)+α(s+h+d)=h,     es decir,      T_d h = α(d)+B_d s.

El número de h que lo cumplen es el peso

    w_d(s) = |ker T_d| 1_{s+α(d)∈im T_d}
           = ∑_{ξ∈ker T_d*} χ_ξ(s+α(d)).                              (3)

Se usó que B_d s y s difieren en T_d s. La igualdad de caracteres es la ortogonalidad en el cociente. Así el miembro izquierdo de (2) es E_{d,s} w_d(s) F_d(s). Para cada d se tiene E_s w_d(s)=1. También

    E_d |ker T_d| ≤ 1+2^c.                                             (4)

En efecto, para h≠0, la condición T_d h=0 equivale a B_h d=h, con a lo sumo 2^c elecciones de d. Para h=0 hay n.

## 3. Un lema de frecuencias

Supóngase que para una proporción positiva de los d∈V se han escogido frecuencias ξ_d con

    |E_s F_d(s) χ_{ξ_d}(s)| ≥ η

para η>0 fijo. Entonces, en una proporción positiva de esos d, se verifica ξ_d=P d+ℓ para alguna aplicación lineal P:V→V* y una constante ℓ∈V*. Las proporciones pueden depender de η y de la proporción inicial.

Para verlo, ponga M(d,ξ)=|E_s F_d(s)χ_ξ(s)|² en V×V*. Se tiene 0≤M≤1, ∑ M≤n por Parseval en ξ. Para la transformada sin normalizar con emparejamiento

    ((d,ξ),(e,τ)) ↦ ξ(e)+τ(d)

la transformada de M es n M. En efecto al desarrollar el cuadrado la suma en ξ impone que las dos variables de f difieran en e. Reagrupar los factores en las dos parejas de diferencia e da el cuadrado correspondiente en la frecuencia τ y el factor n.

Sea Γ el grafo de las elecciones (d,ξ_d). Denótese por H la transformada no normalizada de su indicador. Por la identidad anterior,

    ∑ M |H| ≥ n ∑_{Γ} M = Ω(n²).

Hölder y ∑M≤n dan ∑|H|⁴=Ω(n⁵). Por ortogonalidad, la energía aditiva de Γ es Ω(n³). Balog–Szemerédi–Gowers da un subconjunto de Ω(n) elementos con constante de doblado acotada. Freiman–Ruzsa en el cuerpo binario lo sitúa en un espacio afín de O(n) elementos. La proyección de éste a la primera coordenada tiene Ω(n) valores por inyectividad sobre Γ. Por tanto el núcleo vertical tiene tamaño acotado y el espacio es unión de un número acotado de gráficas afines sobre la proyección. Se prolonga una de ellas a V, como se quería.

## 4. Aplicaciones que pueden entrar en los núcleos

Para una forma lineal ξ escribimos C_ξ d=B_d* ξ, definiendo C_ξ:V→V*. Consideraremos una sucesión m→∞ y permitiremos siempre extraer subsucesiones.

Diremos que una sucesión P:V→V* de aplicaciones lineales tiene la propiedad (5) si para cada término existe un subespacio W≤V de codimensión O(1) tal que

    B_d* P d ∈ W^⊥                     para d∈W.                         (5)

Aquí W^⊥ es el anulador, y la constante de codimensión está acotada a lo largo de la sucesión. Todas las aplicaciones de rango O(1) tienen la propiedad, tomando W=ker P. La propiedad se preserva al sumar un número acotado de aplicaciones, intersectando los W.

**Lema.** Si para P y ℓ se tiene

    T_d*(P d+ℓ)=0

en una proporción positiva de d, entonces P tiene la propiedad (5).

**Prueba.** La función vectorial anterior de d es cuadrática. La polarización de su parte cuadrática es la aplicación bilineal simétrica

    R(a,b)=B_a* P b+B_b* P a.

Si cuatro puntos d,d+a,d+b,d+a+b son ceros, entonces R(a,b)=0. Hay Ω(n³) de estos paralelogramos por Cauchy–Schwarz en las sumas de dos elementos del conjunto de ceros. Por tanto R(a,b)=0 para una proporción positiva de las parejas a,b. Para una proporción positiva de a, la aplicación b↦R(a,b) tiene rango O(1), porque la proporción del núcleo es dos elevado al negativo del rango.

Por el lema de Bogolyubov, hay un subespacio U de codimensión acotada en la suma de cuatro copias de ese conjunto de a. En particular existe un entero K fijo tal que para todo a∈U el rango de R(a,·) es a lo sumo K.

Hay un subespacio U'≤U de codimensión acotada en V y un E≤V* de dimensión acotada con R(U',U')⊂E. Para probarlo se eligen sucesivamente parejas (a_i,b_i) en U y se impone que ambas coordenadas nuevas pertenezcan al núcleo de todas las secciones R(a_j,·),R(b_j,·) anteriores. Se pide además que R(a_i,b_i) no esté generado por las imágenes anteriores. No se pueden hacer K+1 elecciones, pues R(∑_i a_i,b_j)=R(a_j,b_j) daría rango mayor que K. Al detenerse se toman como U' la intersección restante, de codimensión en U a lo sumo 2K², y como E el espacio de imágenes generado.

Por último sea W=U'∩E^⊥. Para d,x∈W se tiene

    0 = R(d,x)(d) = (P x)(B(d,d))+(P d)(B(x,d)) = (B_d* P d)(x).

Aquí es esencial la alternancia de B. Esto prueba (5). □

## 5. Número de aplicaciones independientes módulo rango acotado

Diremos que P₁,…,P_t son independientes módulo rango acotado si toda combinación lineal no nula tiene rango tendiendo a infinito. Si todas satisfacen (5), entonces **t≤c**.

Se toma W común a las t aplicaciones en (5), con codimensión acotada. Dentro de W, pedir simultáneamente B_d* P_i d=0 exige sólo O(1) ecuaciones escalares de grado a lo sumo dos, porque todos los valores están en W^⊥. Son posibles en d=0. Un sistema de un número acotado de ecuaciones de grado acotado sobre el cuerpo binario tiene, si no es vacío, una proporción positiva de soluciones. En efecto el producto de los indicadores es un polinomio no nulo de grado acotado, y un polinomio multilineal no nulo de grado D toma el valor uno en al menos la fracción 2^{−D}. Esta última cota se prueba por inducción en el grado, tomando una diferencia no nula en una variable, tras multilinealizar.

Para una proporción 1−o(1) de d, los P_i d son linealmente independientes, por la hipótesis de rangos y la unión sobre sus 2^t−1 combinaciones. Se encuentra por tanto d≠0 con t elementos independientes en ker B_d*, lo que implica t≤c por (1).

Análogamente, no puede haber más de c formas lineales ζ₁,…,ζ_t independientes para las que todos los C_{ζ_i} tienen rango O(1). El núcleo común de éstos contiene un d no nulo y entonces todas esas formas están en ker B_d*.

## 6. El conjunto de desplazamientos

Construimos en una subsucesión un conjunto D⊂V definido por O(1) ecuaciones polinómicas de grado acotado que se satisfacen en cero. Tendrá la propiedad de que **en ninguna subsucesión posterior** puede haber para una proporción positiva de d∈D un elemento no nulo de ker T_d* dado por una única aplicación afín d↦P d+ℓ.

Para la construcción se maximiza el número t de aplicaciones con (5) independientes módulo rango acotado, permitiendo cualquier paso a una subsucesión. Existe un máximo t≤c por la sección anterior. Fijada una subsucesión y las P_i que lo alcanzan, cualquier otra aplicación con (5), aun en una subsucesión posterior, difiere, tras volver a extraer, de una combinación P de las elegidas por una aplicación de rango O(1). En efecto si no hubiera tal subsucesión, los rangos de todas esas diferencias tenderían a infinito y se superaría t.

Hacemos lo mismo con una familia máxima de formas lineales ζ_j de la última afirmación de la sección 5. Toda otra forma ζ con C_ζ de rango O(1), aun en una subsucesión posterior, es combinación de éstas después de extraer. Para cada una de las finitísimas combinaciones P de las P_i observamos también si hay en alguna subsucesión una forma η_P tal que P+C_{η_P} tenga rango O(1). Si la hay, extraemos y fijamos esa forma. Si no la hay, la imposibilidad persiste en toda extracción posterior. Se hacen estas elecciones sucesivamente. Las maximalidades anteriores se conservan.

Se toma un W común para (5) y se exige d∈W junto con las condiciones

    B_d* P_i d = 0                  para todo i,
    C_{ζ_j} d = 0                   para todo j,
    (P+C_{η_P})d=0                 para cada η_P fijada.

Esto define D. El número de ecuaciones escalares se acota como en la sección 5 para la primera línea, y por los rangos para las otras dos. El conjunto D contiene a cero y tiene densidad positiva.

Si hubiera en una subsucesión una aplicación afín P' d+ℓ que da un elemento no nulo de ker T_d* en Ω(n) puntos de D, el lema de la sección 4 daría (5) para P'. Tras extraer elegimos una combinación P tal que P'+P tenga rango acotado. En Ω(n) puntos de los anteriores el valor del vector afín es entonces P d+η con η constante en d. Por definición de D, en esos puntos se debe cumplir

    0 = T_d*(P d+η) = (P+C_η)d + η .

En particular P+C_η tiene rango acotado, pues una de sus fibras tiene densidad positiva. Existía por ello una η_P en la construcción. La aplicación C_{η+η_P} tiene rango acotado, así que, tras extraer, η+η_P es combinación de las ζ_j. Esto implica (P+C_η)d=0 para **todo** d∈D. Por tanto η=0 y también P d=0 en los puntos seleccionados. Se contradice que la frecuencia elegida fuese no nula.

## 7. Conclusión

Si (2) fuera falso tendríamos una sucesión con el miembro izquierdo tendiendo a cero. Construimos D como antes. Para cualquier f=1_S con |S|≥δn,

    E_{d,s} 1_D(d) F_d(s) ≥ c₀>0                                        (6)

uniformemente en la subsucesión. Para verlo fijemos k con 2^k>2/δ. Hay Ω(n^k) tuplas (d₁,…,d_k) independientes que generan un subespacio incluido en D. En efecto exigir todas las combinaciones en D corresponde a un número acotado de ecuaciones de grado acotado que se satisfacen en la tupla cero. Se usa la cota de la sección 5 y se descarta la proporción o(1) de tuplas dependientes. Dentro de cada subespacio generado H, la media de E_s F_d(s) sobre d∈H es al menos δ² por Cauchy–Schwarz en las clases laterales. El término d=0 cuesta a lo sumo E f/2^k, a lo sumo la mitad de (E f)². Al sumar sobre las tuplas, cada d≠0 puede contarse a lo sumo (2^k−1)n^{k−1} veces, fijando la combinación no nula que produce d y todos menos uno de los sumandos. Esto prueba (6).

Por (4) se puede excluir de (6) el conjunto de d con |ker T_d|>K para K fijo suficientemente grande conservando al menos c₀/2. En los d restantes la expansión de (3) tiene a lo sumo K caracteres. Como el total E_{d,s} w_d(s) F_d(s) tiende a cero y todos estos términos físicos son no negativos, la contribución de los caracteres no triviales en valor absoluto debe compensar al menos c₀/2−o(1) en media. De aquí que en Ω(n) de esos d haya una frecuencia no nula ξ_d∈ker T_d* con

    |E_s F_d(s) χ_{ξ_d}(s)| ≥ c₀/(4K).

La sección 3 produce una selección afín en una proporción positiva de esos d, en contradicción con la sección 6. □

## 8. Límite del argumento

En la reducción de [recurrencia.md](recurrencia.md), la extensión de una aplicación parcial a una permutación con el criterio de desplazamientos fuertes usa capas adicionales y puede destruir tanto el grado dos como (1). Por ello aquí sólo se descartan las soluciones **ya presentadas** mediante las dos acciones de esta nota. No se ha deducido la imposibilidad de los transversales arbitrarios ni del problema 810. El uso de (1) para acotar cuántas aplicaciones lineales se pueden retener en la sección 5 es un obstáculo para llevar este método a ecuaciones de rango variable.

## 9. Verificación finita independiente de las identidades

Desde esta carpeta se ejecuta `python3 -B recurrencia_cuadratica.py` con semilla 810. El [programa](recurrencia_cuadratica.py) toma el cubo en los cuerpos de 8, 32 y 128 elementos, y otras cuatro permutaciones de cada tamaño obtenidas componiendo el cubo a izquierda y derecha con cambios lineales aleatorios. Calcula directamente los n² retornos U_h V_h U_h(s), compara los pesos con las dos expresiones de (3), comprueba (4) y transforma M para un conjunto binario aleatorio en cada prueba. La [salida](recurrencia_cuadratica.out) incluye los números de núcleos triviales de T_d. En el cubo sin cambio de variables sólo dos desplazamientos tienen núcleo trivial en los tres tamaños. Esta observación ilustra por qué hace falta controlar también los otros desplazamientos en la sección 7. Las verificaciones no prueban la desigualdad asintótica.
