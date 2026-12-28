# Códigos binarios y cambios de signo al intercambiar dos índices

27-XII-2026. Programa de construcción para 810. La idea es admitir permutaciones con signo que anticonmutan sólo sobre un vector elegido. Queda abierta la existencia de ejemplos en el régimen lineal requerido. Se indican restricciones que excluyen códigos de dimensión pequeña y grupos con muchas variaciones independientes de signo.

## 1. La ecuación binaria

Sean Ω un conjunto de N estados, p_i permutaciones, a_i:Ω→𝔽₂ y 1≤i≤r. Se pide

    a_j(p_i x)+a_j(x)+a_i(p_j x)+a_i(x)=1         (i≠j, x∈Ω).        (1)

Para ver por qué bastaría, considérese sobre Ω×𝔽₂ la permutación

    g_i(x,b)=(p_i^{-1} x, b+a_i(p_i^{-1} x)).

Para S=Ω×{0}, los dos conjuntos g_i g_j S y g_j g_i S son disjuntos exactamente cuando las funciones a_i(x)+a_j(p_i x) y a_j(x)+a_i(p_j x) son distintas en todo x. Por la [reducción a conmutadores](../../../notes/commutators.md) esto da una tabla de r filas por 2N columnas con rN celdas y 2N colores. Directamente, en la fila i se ocupan las columnas y∈g_i S, con color g_i y. Si dos celdas de filas i,j con el mismo color tuvieran presentes los dos cruces, ese color pertenecería a g_i g_j S ∩ g_j g_i S. Esto descarta también las repeticiones de color en columna. Con r≥δN en órdenes crecientes de cociente acotado se resolvería 810.

Sobre funciones reales escribamos Q_i f(x)=(−1)^{a_i(x)}f(p_i x). Son matrices monomiales ortogonales. (1) equivale a

    Q_i Q_j 1 = −Q_j Q_i 1       (i≠j).

La igualdad se exige únicamente en el vector constante. Por ello la cota exponencial habitual para matrices anticonmutativas en todo el espacio no se aplica directamente.

## 2. Restricción de dimensión

Póngase v(x)=(a_1(x),…,a_r(x)). Para cada x la matriz D_x cuyas filas son v(p_i x)+v(x) verifica sobre 𝔽₂

    D_x+D_xᵀ=J+I.

El segundo miembro tiene rango r si r es par y r−1 en caso contrario. Así el subespacio generado por las diferencias de palabras tiene dimensión al menos ⌊r/2⌋. En particular, si r es lineal en N, no sirven códigos lineales ni contenidos en subespacios afines de dimensión o(N). Tampoco puede ocurrir que tres transiciones desde x tengan la misma palabra de llegada. En tal caso habría tres filas iguales en D_x y el subcuadro correspondiente tendría una fila con tres bits distintos dos a dos.

Cuando p_i p_j=p_j p_i para todo i,j, las Q_i anticonmutan como matrices, pues la igualdad sobre las constantes ya compara los signos en cada fila y las columnas de destino coinciden. En este caso N≥2^{⌊r/2⌋}. Para comprobarlo basta tomar 2k=2⌊r/2⌋ de ellas. Los 2^{2k} productos en orden creciente sobre subconjuntos de esos índices son ortogonales para el producto escalar de Frobenius. En efecto, el producto de la inversa de uno por otro conmuta con cada generador con el signo que da el tamaño de la diferencia simétrica, descontando el generador consultado si pertenece a ella. Para una diferencia no vacía, si su tamaño es par se escoge un generador de dentro, y si es impar se escoge uno de fuera. El signo es negativo, de modo que la traza se anula por conjugación. Por tanto 2^{2k}≤N².

## 3. Una vía mediante una órbita de vectores

Una variante de (1) usa matrices monomiales de signos U_i de orden r que satisfacen

    U_i e_j=−U_j e_i           (i≠j),                               (2)

con e_j los vectores coordenados. Se busca una órbita Ω de vectores w∈{−1,0,1}^r bajo el grupo generado por las U_i que tenga tamaño O(r), con una fracción positiva de coordenadas no nulas en w. No se requiere que las U_i anticonmuten en todo el espacio.

Para cada w y cada j se toma como etiqueta el estado Y_j=U_jᵀ w. Se declara que el estado y contiene a i cuando y_i>0. Para i≠j las coordenadas (Y_j)_i y (Y_i)_j son opuestas por (2). Con w uniforme en Ω todas las Y_j tienen la misma ley uniforme. Se obtiene la [formulación por orientaciones](../../../notes/orientations.md), pudiendo unir Ω y −Ω para asegurar que la densidad media sea la mitad de la proporción de coordenadas no nulas. Las aplicaciones w↦Y_j son permutaciones. Esto constituye un criterio suficiente para 810 con la misma condición de tamaños y cocientes acotados.

## 4. El núcleo de cambios de signo

Sea G el grupo generado por las U_i, y sea L su imagen en las permutaciones de las r coordenadas al olvidar signos. Escribamos U_i e_j=(−1)^{s_i(j)}e_{π_i(j)}. De (2) se infiere que π_i(j)=π_j(i) para todo i,j, así que, fijado j, los valores π_i(j) recorren todas las coordenadas exactamente una vez. En particular L actúa transitivamente.

El núcleo de G→L se identifica con un subespacio K de 𝔽₂^r, por los signos de la diagonal. Sea d=dim K. La conjugación por un elemento de G permuta las coordenadas de K por su imagen en L, así que K es L-invariante. Supongamos que en un vector w de la órbita hay al menos δr posiciones no nulas. Escoger d coordenadas en que la proyección de K tiene rango d. Por transitividad algún trasladado de esas coordenadas por L tiene al menos δd posiciones en común con el soporte de w. El rango en el trasladado sigue siendo d, de modo que sobre la intersección se logran todas las combinaciones de signos. Por consiguiente

    |Ω| ≥ 2^{δd}.

En particular d=O_δ(log r) si |Ω|=O(r).

## 5. No sirve una imagen abeliana de las matrices monomiales

**Proposición.** En el programa del apartado 3, si L es abeliano, no pueden darse |Ω|=O(r), soporte de proporción ≥δ>0 y r→∞.

**Prueba.** La acción de L es regular, pues en una acción conmutativa transitiva toda permutación que fija un punto fija todos. Escogiendo un origen se identifican las coordenadas con el grupo abeliano A=L y se escribe π_i(j)=b_i+j. De π_i(j)=π_j(i) se tiene b_i=i+b_0. Multiplicando todas las U_i por U_0^{-1} a la izquierda se conserva (2), las nuevas matrices están en G y las nuevas permutaciones son j↦i+j. Se usan a continuación s_i para sus funciones de signo.

Sea M la matriz binaria M(i,j)=s_i(j), de modo que M+Mᵀ=J+I. Para cualquier i,k las matrices U_i U_k y U_{i+k} tienen la misma permutación subyacente, de donde

    s_{i+k}(j)+s_i(j+k)+s_k(j) ∈ K     como función de j.                (3)

Si T_k es la matriz que actúa en funciones por f(i)↦f(i+k), por (3) la matriz T_k M+M T_kᵀ tiene rango ≤d+1. Sumando su traspuesta se obtiene T_k+T_kᵀ, que tiene rango al menos r/2 cuando 2k≠0. En efecto su núcleo está formado por las funciones invariantes bajo la traslación por 2k. Puesto que d=O(log r), para r grande se tiene 2k=0 para todo k. Por tanto A=𝔽₂^m y r=2^m.

Cuando K no es trivial, sea D=⌊log₂ d⌋, y si es trivial póngase D=0. Toda función de K, escrita como polinomio multilineal en m variables binarias, tiene grado ≤D. En efecto, sea S un monomio de grado máximo con coeficiente uno en una de ellas. Restringiendo las variables exteriores a S a cero, las 2^{|S|} diferencias iteradas en subconjuntos de S tienen monomios superiores distintos, uno por subconjunto complementario. Son independientes, y todas provienen de elementos de K por invariancia bajo traslaciones. Luego 2^{|S|}≤d.

Sean e_l las direcciones coordenadas en A y f_l=s_{e_l}. Al comparar cuadrados y conmutadores de las U_{e_l} se obtiene

    Δ_l f_l ∈ K,                Δ_k f_l + Δ_l f_k ∈ K,

donde Δ_k es la diferencia en dirección e_k. En efecto el cuadrado tiene permutación trivial y los dos productos en órdenes contrarios tienen permutaciones iguales.

Existe una función f de A tal que para todo l, f_l+Δ_l f tenga grado ≤D+1. Para construirla, los coeficientes de f_l sobre monomios T de tamaño ≥D+2 se anulan cuando l∈T, por la primera condición de diferencias. Cuando l∉T, poniendo S=T∪{l}, el coeficiente de f_l en S∖{l} coincide con el de f_k en S∖{k} para todo k∈S distinto de l, por la segunda condición aplicada al monomio S∖{k,l}. Así se puede asignar ese valor común al coeficiente de f en S, tomando cero en los demás casos. Esto prueba la afirmación.

La regla (3) se conserva al sustituir s_i(j) por E_i(j)=s_i(j)+f(i+j)+f(j). Usándola repetidamente con los generadores, todos los E_i tienen grado ≤D+1 en la variable j, pues los traslados no aumentan el grado y los errores pertenecen a K. Pero

    (J+I)_{ij}=E_i(j)+E_j(i)+f(i)+f(j).

El segundo miembro tiene rango a lo sumo 2+2∑_{l≤D+1} binom(m,l). Como D=O(log m), esta cantidad es 2^{o(m)}=o(r), mientras que J+I tiene rango r−1. Se concluye la contradicción. □

La proposición no exige que las U_i conmuten como matrices, sólo que lo hagan tras olvidar los signos. Es una restricción para la construcción de órbitas del apartado 3. La ecuación (1) y las leyes de orientaciones más generales no exigen que exista una representación de este tipo.

