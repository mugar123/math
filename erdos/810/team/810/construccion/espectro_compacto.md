# Separación de modos y compacidad en los tests de dos órdenes

27-XII-2026. La meta es aplicar el test de [seis estados](seis_estados.md) a la situación general de [conmutadores](../../../notes/commutators.md). En esta nota se prueba un criterio espectral y se verifica en un ejemplo en que la acción sobre los estados puede ser primitiva. La parte no resuelta es construir el factor compacto del criterio sin suponer de antemano una estructura aditiva.

## 1. Los modos relevantes para una contradicción

En una sucesión con r tendiendo a infinito supóngase que hay p_i en [δ,1] para una constante δ>0, números complejos c_{ik} con ∑_k |c_{ik}|²≤1 en cada fila y matrices hermitianas K_k de orden r con entradas de módulo a lo sumo uno. El índice k recorre una familia finita de cardinal posiblemente creciente. Supóngase que

    p_i p_j + ∑_k c_{ik} conjugado(c_{jk}) K_k(i,j) = 0       (i≠j).   (1)

Se supone además lo siguiente.

1. Para alguna potencia m fija, ∑_k (||K_k||_op/r)^m = O(1).
2. Hay conjuntos I de Ω(r) índices donde vale la siguiente propiedad uniforme. Si B⊂I tiene Ω(r) índices y algún k verifica que la media de K_k sobre B×B es menor que −γ, con γ>0 fijo, entonces hay C⊂B de Ω(r) índices con Re K_k(i,j)≥0 en todo C×C. Las constantes pueden depender de γ y de una cota inferior para |B|/r.

**Proposición.** Una familia así no existe.

**Prueba.** Ordénense los modos en orden decreciente de norma de operador, completando con ceros. Se tiene ||K_k||_op/r=O(k^{−1/m}). Por extracción diagonal tienen límite todos los valores μ_k=r^{-1} ∑_i |c_{ik}|², que denotamos por μ_k^*. La suma de los μ_k^* es a lo sumo uno. Escójase ε=δ²/16. Si |I|≥a r, tómese L≥1 fijo con ∑_{k>L} μ_k^*<a ε/4. Hay una sucesión l_r→∞ tan lenta que ∑_{L<k≤l_r} μ_k≤a ε/2. Al menos la mitad de I tiene ∑_{L<k≤l_r} |c_{ik}|²≤ε. En esa mitad, por una partición fija del disco unitario, elíjase un conjunto B de tamaño Ω(r) en que cada uno de los L primeros coeficientes difiere a lo sumo ε/L de una constante compleja de módulo a lo sumo uno.

Si en B×B algún k≤L tiene media inferior a −ε/L, úsese la segunda hipótesis para restringir B a C. Ese modo queda tratado en toda subfamilia posterior por positividad de su parte real. Al cabo de a lo sumo L restricciones se obtiene B final de tamaño Ω(r) en que todos los primeros L modos tienen media al menos −ε/L.

Promédiese la expresión izquierda de (1) sobre B×B, incluida la diagonal. El primer término es al menos δ². La contribución de los primeros L modos es al menos −3ε, contando el coste de cambiar los coeficientes por sus constantes. El tramo L<k≤l_r resta a lo sumo ε por Cauchy–Schwarz en k, incluso entrada a entrada. La cola k>l_r contribuye en valor absoluto a lo sumo

    sup_{k>l_r} ||K_k||_op / |B| = o(1)

por la suma de las masas cuadráticas dentro de B. El promedio sería positivo y separado de cero, en contradicción con (1) y la cota trivial de dos en la diagonal. □

La distinción entre la cola de masas pequeñas y la de normas pequeñas evita pedir que el tamaño del conjunto extraído en el paso de compacidad sea grande frente al umbral espectral. Tal comparación perdería el argumento.

## 2. Un principio de compacidad aditiva

Sean H grupos abelianos finitos de orden O(r²) y A⊂H de tamaño r. Considérense matrices K_k indexadas por A de la forma K_k(u,v)=b_k(u,v), donde cada b_k es un bicaracter alternante no degenerado. Es decir, es carácter en cada variable por separado, vale uno en la diagonal y v↦b_k(·,v) es inyectiva. Si (1) y la primera hipótesis se verifican, entonces se obtiene un I como en la segunda hipótesis y por tanto una contradicción.

En efecto, al promediar (1) sobre todo A×A se obtiene algún k con ||K_k||_op/r≥δ²/2 para r suficientemente grande. Escribamos λ para el autovalor correspondiente de K_k/r, y h un autovector normalizado por E_{v∈A}|h(v)|²=1. Se tiene ||h||_∞≤1/|λ|. Por lo tanto

    ∑_{u∈H} |E_{v∈A} b_k(u,v) h(v)|⁴ ≥ r |λ|⁴.

Por ortogonalidad de caracteres, el lado izquierdo está acotado superiormente por |H| E_+(A)/(r⁴ |λ|⁴), donde E_+(A) cuenta las soluciones a a+b=c+d en A. Así E_+(A)=Ω(r³). El teorema de Balog–Szemerédi–Gowers y las desigualdades de Plünnecke–Ruzsa dan un conjunto I⊂A de Ω(r) elementos tal que |I+I|+|I+I+I|=O(r).

Sea ahora B⊂I de Ω(r) elementos y sea b cualquier bicaracter de la familia con media en B×B menor que −γ. Para u∈B escribamos f_u(x)=b(u,x). Hay un conjunto D⊂B de Ω(r) elementos con |a_u|=|E_{v∈B}f_u(v)|≥γ/2. Tómense X=B∪(B+B), Y=X+B, con sus respectivas probabilidades uniformes. El operador

    R:L²(Y)→L²(X),       Rf(x)=E_{v∈B} f(x+v)

tiene norma de Hilbert–Schmidt al cuadrado |Y|/|B|=O(1). Para u∈D se tiene f_u|_X=R(f_u|_Y/a_u). Las funciones a las que se aplica R tienen norma a lo sumo 2/γ. Para cualquier η>0 fijo, las imágenes admiten un recubrimiento por un número acotado de bolas de radio η en L²(X). En efecto, basta truncar los valores singulares de R inferiores a ηγ/4 y cubrir la bola resultante de dimensión acotada.

Elíjase C⊂D de Ω(r) elementos en la misma bola. Para u,u'∈C y cada s∈B, la identidad f_u(s)=f_u(s+v) conjugado(f_u(v)), promediada en v∈B, da

    |f_u(s)−f_{u'}(s)| ≤ 4η √(|X|/|B|).

Tómese η bastante pequeño para que el lado derecho no exceda uno. Sustituir s=u' y usar b(u',u')=1 da Re b(u,u')≥0 en C×C, como se quería.

## 3. La prueba en el modelo afín sobre un cuerpo

Sean q potencias de primos tendiendo a infinito. En el modelo de orientaciones considérese una familia de r≥c q permutaciones de estados φ_i(t)=a_i t+b_i de F_q, con a_i no nulo, y conjuntos arbitrarios D_i⊂F_q de tamaños al menos δq. No es posible que

    φ_i⁻¹(D_j) ∩ φ_j⁻¹(D_i) = ∅      (i≠j).

Para verlo pónganse v_i=(a_i,b_i), G_i=a_i D_i y ω(u,v)=det(u,v). Mediante x=a_i a_j t+a_i b_j la condición se escribe

    E_x 1_{G_i}(x) 1_{G_j}(x−ω(v_i,v_j))=0       (i≠j).

Sobre una recta afín que pasa por v_0 se cumple ω(v_i,v_j)=t_j−t_i, con t_i=ω(v_0,v_i). En consecuencia los G_i+t_i de índices de dicha recta son disjuntos. Ninguna recta contiene más de 1/δ índices, contados con repeticiones. Conservando sólo un índice por vector, se mantiene r=Ω(q) y también r=O(q), por ejemplo contando las rectas verticales.

La expansión de Fourier aditiva da (1) con p_i=|G_i|/q y un modo por carácter aditivo no trivial χ,

    c_{iχ}=E_x 1_{G_i}(x) conjugado(χ(x)),
    K_χ(i,j)=χ(ω(v_i,v_j)).

Parseval da la cota sobre la suma de los cuadrados de los coeficientes. Cada bicaracter es alternante y no degenerado por sobreyectividad del determinante lineal en una variable fijada la otra no nula. Falta la cota de los modos. Para ella inclúyase también el carácter trivial. Por ortogonalidad,

    ∑_χ tr(K_χ⁴) = q · #{(i,j,k,l): ω(v_i−v_k,v_j−v_l)=0}.

Hay O(r³) cuádruplas. Cuando i=k es inmediato y en caso contrario, fijados i,k,l, el punto v_j debe pertenecer a una recta con O(1) elementos de la familia. Como ||K_χ||_op⁴≤tr(K_χ⁴), queda probada la primera hipótesis con m=4. Se concluye por los apartados anteriores.

En particular esto descarta las familias de la reducción por conmutadores en que todas las g_i son afines sobre el mismo cuerpo. Basta tomar φ_i=g_i⁻¹ y D_i=g_i S. No se ha supuesto que las g_i pertenezcan a un subgrupo nilpotente o preserven un sistema no trivial de bloques.

## 4. Qué se necesita para el caso general

Para permutaciones arbitrarias la condición escrita en el apartado 3 se descompone siempre en modo constante y complemento. En el complemento aparecen los bloques U_jᵀ U_i, con U_i la acción de φ_i en las funciones de media cero, al intercalar los vectores 1_{D_i}−p_i. La primera hipótesis se parece al test de traza de [seis estados](seis_estados.md), pero éste no da por sí mismo la cota superior de las trazas. Además el complemento puede tener dimensión q−1 sin descomposición simultánea en modos escalares. Para seguir este programa habría que encontrar una versión de la compacidad que no dependa de la estructura aditiva ni de la diagonalización. El control de las líneas en el apartado 3 muestra por qué importa explotar la exclusión incluso en las subfamilias muy pequeñas antes de intentar acotar las trazas.
