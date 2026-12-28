# Truncación singular y norma de caja en tablas admisibles

28 de diciembre de 2026. Argumento candidato para el régimen que deja la [cota de octaedros ordinarios](../../../notes/octahedra.md). Utiliza la [versión con una sola parte acotada](../../../notes/unbalanced-octahedra.md). No se supone estructura de bloques, ni una cota sobre los momentos o el espectro de la máscara. El resultado representa en corte los patrones de colores independientes por expresiones en una matriz de rango sublineal. Queda por controlar la interacción entre las dos orientaciones del mismo color.

## 1. Enunciado

Los conjuntos X,I,Y tienen tamaño n, tras rellenar con etiquetas sin usar si hace falta. Para cada i en I se da una inyección parcial p_i de X en Y, de gráficos disjuntos. El conjunto de ternas es H={(u,i,p_i u)}. Para cada y sea P_y la matriz binaria en X por I de las parejas etiquetadas por y. Sea Ω(S) el número de octaedros ordinarios al retener sólo las ternas con y en S, contando degeneraciones. La hipótesis para los resultados analíticos (2) y (9) es

    Ω(S) ≤ η(s) s³ n²      si |S|=s,       η(s)→0.                (1)

Se cumple para las tablas admisibles del 810 por [la cota rectangular](../../../notes/unbalanced-octahedra.md), pues los grados en Y no superan n. No se requiere la propiedad arcoíris al cambiar el papel de los colores. Para (2) y (9) basta la cota (1) para las etiquetas Y. En la aplicación a patrones de arcos se exigirá además que en el tablero X por Y, coloreado por I, todo rectángulo completo de filas y columnas distintas tenga cuatro colores distintos.

Para toda matriz real B en X por Y con |B(x,y)|≤1, hay una **truncación de su descomposición en valores singulares** L tal que

    rango(L)=o(n),        B=L+R,       J(R)=o(1),                (2)

donde

    F_D(x,u,i)=D(x,p_i u) si está definido, y cero en otro caso,
    J(D)=E_{u,v,i,j} ( E_x F_D(x,u,i) F_D(x,v,i)
                            F_D(x,u,j) F_D(x,v,j) )².

Esta J es la octava potencia de la norma de caja tridimensional. Las medias son uniformes e independientes. Los errores en (2) son uniformes para una función η común en (1). Se puede exigir además que haya tres tramos singulares

    B=L+M+Q,       ||M||_F=o(n),       ||Q||_op ||L||_* =o(n²),

con R=M+Q en (2). Los subíndices op, F y * denotan las normas de operador euclídea, Frobenius y nuclear respectivamente.

## 2. Un cálculo bilineal

Definimos

    A_x(D,h)=n⁻¹ ∑_y D(x,y) h(y) P_y,
    J(D,E)=E_{x,z} ||A_x(D,E(z,·))||_{S₄}⁴.

La cuarta potencia de la norma de Schatten aquí vale tr((AᵀA)²). Expandir el producto a lo largo de un rectángulo en X por I muestra que J(D,D)=J(D). La cuarta raíz de J(D,E) satisface la desigualdad triangular en cada una de las variables, por la norma de Schatten y Minkowski.

Cuando las filas y columnas de D y E tienen norma euclídea a lo sumo √n,

    J(D,E) ≤ n⁻² min( ||D||_F², ||E||_F² ).                   (3)

En efecto para h=E(z,·), por Cauchy–Schwarz y la norma de operador de P_y,

    ||A_x(D,h)||_op ≤ E_y |D(x,y) h(y)| ≤ 1.

Como los P_y tienen soportes disjuntos y cada uno tiene a lo sumo n unos,

    ||A_x(D,h)||_{S₄}⁴ ≤ ||A_x(D,h)||_F² ≤ E_y D(x,y)² h(y)².

Al promediar en x,z y usar la cota de las columnas se obtiene (3). Para h fijo de norma a lo sumo √n también se obtiene E_x ||A_x(D,h)||_{S₄}⁴ ≤ 1.

## 3. Una fila de pesos comparables

Fijemos C≥1 y supongamos ||D||_op≤C√n, con las filas y columnas de D de norma a lo sumo √n. Para una función real h de norma a lo sumo √n, supongamos primero que sus valores no nulos tienen valor absoluto entre a y 2a, con a>0. Sean S su soporte, s=|S|≥1 y p=E_y h(y)². Escribamos A_x=A_x(D,h).

Se tiene

    E_x ||A_x||_{S₄}⁴ ≤ e_C(s) p²,          e_C(s)→0,          (4)

con e_C(s)≤4, para C fijo y con la convergencia uniforme en todo lo demás.

Para demostrarlo se completa D/(C√n) por debajo con n filas más hasta una matriz W con WᵀW=Id. Se puede usar la raíz cuadrada semidefinida positiva de Id−DᵀD/(C²n). Pongamos

    Q_x=n^{−1/2} ∑_y W(x,y) h(y) P_y,       1≤x≤2n.

Por la ortogonalidad de las columnas de W,

    ∑_x Q_x ⊗ Q_x = n⁻¹ ∑_y h(y)² P_y ⊗ P_y.

Para cualesquiera matrices reales Q_x se verifica

    ||∑_x Q_x ⊗ Q_x||_{S₄}⁴
      = ∑_{a,b,c,d} tr(Q_a Q_bᵀ Q_c Q_dᵀ)²
      ≥ ∑_x ||Q_x||_{S₄}⁸.                                    (5)

Basta retener los términos con a=b=c=d. En las primeras n filas se tiene A_x=C Q_x. Por (5), la cota h(y)²/n≤4p/s, la fórmula de octaedros en los P_y y (1),

    ∑_{x≤n} ||A_x||_{S₄}⁸
       ≤ C⁸ ||n⁻¹ ∑_y h(y)² P_y ⊗ P_y||_{S₄}⁴
       ≤ C⁸ (4p/s)⁴ Ω(S) ≤ 256 C⁸ η(s) p⁴ n²/s.              (6)

Para aprovechar el factor n²/s se usa la masa de cada fila en S. Sea t_x=n⁻¹∑_{y∈S} D(x,y)². Se tiene t_x≤1 y ∑_x t_x≤s. Como en (3),

    ||A_x||_op² ≤ p t_x,          ||A_x||_F² ≤ 4np t_x/s,
    ||A_x||_{S₄}⁴ ≤ 4np² t_x²/s.

Esto prueba (4) con el tope 4. Para 0<α≤1 las filas con t_x<α contribuyen a la media a lo sumo 4αp². Son a lo sumo s/α las restantes. Por Cauchy–Schwarz y (6) su contribución es a lo sumo 16 C⁴ p² √(η(s)/α). Primero se puede fijar α pequeño y luego hacer crecer s. Esto demuestra (4).

## 4. Una fila difusa

Bajo las mismas hipótesis sobre D y C, ya sin condición de comparabilidad, se verifica

    E_x ||A_x(D,h)||_{S₄}⁴ = o(1)
      cuando ||h||₂≤√n y max_y h(y)²/n→0.                     (7)

La afirmación es uniforme para C y η fijos. Dividir h en las partes h_l de valor absoluto en [2^l,2^{l+1}), donde l recorre los enteros. Sólo se consideran partes no vacías. Sean S_l,s_l,p_l,t_{x,l} los parámetros del apartado anterior para cada una y A_{x,l}=A_x(D,h_l). Se tiene ∑_l p_l≤1, así como

    ||A_{x,l}||_op ≤ √(p_l t_{x,l}),
    ||A_{x,l}||_F ≤ 2^{l+1} √t_{x,l},
    E_x t_{x,l} ≤ s_l/n ≤ 2^{−2l} p_l.

En la expansión de la cuarta potencia de la norma de Schatten, ordenar los cuatro niveles de cada término como a≤b≤c≤d, manteniendo el orden original de los factores y sus traspuestas en la traza. La desigualdad de Hölder para la traza permite usar normas de Frobenius en los dos niveles menores y de operador en los dos mayores. Así la media en x del valor absoluto de la traza es a lo sumo

    4·2^{a+b} √(p_c p_d) E_x √(t_{x,a} t_{x,b} t_{x,c} t_{x,d})
      ≤ 4·2^{a+b−c−d} p_c p_d.                                (8)

Para la segunda cota se usó t_{x,a},t_{x,b}≤1 y Cauchy–Schwarz en los otros dos términos.

La suma de (8) para d−a>K es O(2^{−K/2}). En efecto 2^{a+b−c−d}≤2^{−K/2} 2^{−(d−a)/2} 2^{−(c−b)}. Fijados c,d la suma de las dos últimas potencias multiplicadas sobre a≤b≤c es acotada por una constante geométrica. Luego se usa ∑ p_l≤1. Hay a lo sumo 24 órdenes de los factores.

Para d−a≤K aplicamos Hölder con las cuatro normas de Schatten de orden cuatro y luego Hölder en x. La media del valor absoluto de cada término es a lo sumo la media aritmética de los cuatro números E_x ||A_{x,l}||_{S₄}⁴ correspondientes, contando repeticiones. La suma es por (4) a lo sumo

    (2K+1)³ ∑_l e_C(s_l) p_l².

Para cualquier entero S≥1 la suma sin el prefactor está acotada por

    sup_{s≥S} e_C(s) + 4S max_y h(y)²/n,

pues p_l≤s_l max_y h(y)²/n. Se elige K grande, luego S grande con C fijo, y finalmente se hace suficientemente pequeño el máximo de los pesos. Esto prueba (7).

## 5. Elección de la truncación singular

Sea 0<ε<1. Para cada C≥1 elijamos δ(C)>0 tal que (7) acote la media por ε siempre que max_y h(y)²/n≤δ(C). Se toma δ(C)≤1. Luego se elige D(C) tan grande que

    D(C)≥C/ε,                4/(D(C)² δ(C))≤ε.

Tomemos k=⌈1/ε⌉ intervalos consecutivos partiendo de C₀=1 y poniendo C_{j+1}=D(C_j) para 0≤j<k. Como ||B||_F²≤n², existe un intervalo de valores singulares

    C_j√n < σ ≤ C_{j+1}√n

que aporta como máximo εn² a la norma de Frobenius al cuadrado. Escribamos C=C_j y D=C_{j+1}. Sean L,M,Q los tramos de la descomposición en valores singulares de B correspondientes, respectivamente, a σ>D√n, C√n<σ≤D√n y σ≤C√n. Pueden tener términos nulos. Cada tramo o suma de tramos tiene filas y columnas de norma a lo sumo √n por ortogonalidad, y

    rango(L)≤n/D²,        ||M||_F²≤εn²,       ||Q||_op≤C√n,
    ||L||_* ≤ √rango(L) ||L||_F ≤ n^{3/2}/D.

Pongamos R=B−L. Para controlar el peso máximo de sus filas sea U la proyección ortogonal sobre los vectores singulares izquierdos de L. Se tiene L=UB y ∑_z ||U e_z||²=rango(L). Excepto en a lo sumo 4n/(D² δ(C))≤εn filas, ||U e_z||≤√δ(C)/2. En cada fila restante,

    |R(z,y)|/√n ≤ 1/√n + ||U e_z|| ≤ √δ(C),

para n suficientemente grande. Es importante que la lista de posibles C sea finita y esté fijada antes de escoger n grande. Para Q y cada una de estas filas h=R(z,·) se aplica (7). En las excepcionales se usa la cota uno del apartado 2. En consecuencia

    J(Q,R)≤2ε,       J(M,R)≤ε

por (3). Aplicar Minkowski en el primer argumento da

    J(R)^{1/4}=J(R,R)^{1/4} ≤ (2ε)^{1/4}+ε^{1/4}.

Hacer tender ε a cero por diagonalización demuestra (2), así como la versión con tres tramos. □

## 6. Patrones de varios colores

En (2) L y R pueden tener entradas no acotadas uniformemente, pero cada una de sus filas y columnas tiene norma a lo sumo √n. Fijemos t≥1 y t sentidos, cada uno directo o traspuesto. Tomamos i₁,…,i_t independientes uniformes. En cada capa j escribimos F_{D,j}(x,u) para F_D(x,u,i_j) o F_D(u,x,i_j) según el sentido fijado. Entonces, con la norma de corte normalizada por n²,

    E || ∏_j F_{B,j} − ∏_j F_{L,j} ||_□ = o(1).              (9)

En cada sumando telescópico hay un factor R y los demás son B o L. Para cada pareja x,u el segundo momento en i de un factor cualquiera es a lo sumo uno, pues los p_i u definidos son distintos y las filas tienen norma a lo sumo √n. Podemos poner a cero los valores absolutos mayores que T de todos los factores salvo el R, con coste en media absoluta a lo sumo (t−1)/T por la independencia de los índices.

La cuarta potencia de la norma de corte de un producto es a lo sumo la media del producto en las cuatro esquinas de un rectángulo por dos aplicaciones de Cauchy–Schwarz. Promediando en las capas independientes, cada factor truncado aporta a lo sumo T⁴ en valor absoluto. La media en la capa del R de su producto de cuatro factores es una función de las cuatro filas del rectángulo cuya media cuadrática es J(R), por intercambio de las sumas. Por Cauchy–Schwarz, la esperanza de la cuarta potencia del corte queda acotada por T^{4(t−1)} √J(R). Se deja crecer n con T fijo y luego T, lo que prueba (9).

Supongamos ahora la condición arcoíris en el tablero X por Y coloreado por I. Para B=A−p, con A máscara de ese tablero y 0≤p≤1/2, sea U el conjunto de filas comunes a las t clases de color. En parejas distintas de U el indicador de un arco x→u en la capa i es A(x,p_i u), y el de ausencia de arcos es 1−A(x,p_i u)−A(u,p_i x). Dos arcos opuestos completarían un rectángulo con i en una diagonal. Por eso son incompatibles. Este paso utiliza la hipótesis adicional. Al expandir las prescripciones conjuntas por capas, (9) muestra que se puede sustituir A por p+L en corte en cada patrón conjunto. La restricción a U no aumenta la norma de corte, incluso tras elegir los colores. Quitar la diagonal cuesta o(1) en media también para las expresiones con L, por el segundo momento puntual anterior.

El resultado no afirma que las expresiones con L estén en [0,1] en cada celda. La afirmación es sobre la distancia en corte. Si L tiene energía o(1) en media cuadrática, la conclusión se reduce a independencia con probabilidades p,p,1−2p.

## 7. El obstáculo de las dos orientaciones del mismo color

Sea V_i la matriz de la inyección de filas en columnas del color i y T(D)=n⁻¹∑_i V_i Dᵀ V_i. Las normas de operador, de Frobenius y nuclear son contractivas para T por la propiedad de emparejamiento. En la notación de (2), se deduce

    |⟨R,T(L)⟩| ≤ ||Q||_op ||L||_* + ||M||_F ||L||_F = o(n²).

Por simetría de T,

    ⟨B,T(B)⟩ = ⟨L,T(L)⟩ + ⟨R,T(R)⟩ + o(n²).

El producto escalar aquí es el de Frobenius sin normalizar. No se sabe hacer pequeño el segundo sumando, ni controlar su signo, sólo a partir de la norma de caja de R. La prueba de (9) usa independencia de las capas en un paso esencial. El [ejemplo de desfase](../obstruccion/desfase.md) muestra cómo una correlación de los dos sentidos del mismo color puede persistir con pocas coincidencias de rectángulos y con una máscara de espectro extendido. El enunciado completo del 810 sigue requiriendo aprovechar la prohibición exacta de cruces simultáneos.

## Comprobaciones finitas

El programa [verifica_descomposicion.py](verifica_descomposicion.py) comprueba con aritmética entera las cuentas de octaedros, la identidad de rectángulos, la suma ortogonal, la desigualdad (5) y los términos mixtos de (8). Usa 36 tablas parciales de órdenes 2 a 7 y reflexiones de Householder, con semilla 81028113. Se obtiene [esta salida](verifica_descomposicion.out) ejecutando `OPENBLAS_NUM_THREADS=1 python3 -B verifica_descomposicion.py` con NumPy en esta carpeta. No se requiere la propiedad arcoíris para esas identidades finitas. La verificación no sustituye la demostración del paso asintótico ni la revisión independiente.
