# Rango de las pruebas por parejas proyectadas a las columnas

28 de diciembre de 2026. Lema de trabajo para [las orientaciones simultáneas](patrones_conjuntos.md). Se da una conclusión incondicional en norma nuclear para las tablas del 810 y una condición suficiente, en términos del espectro de la máscara, para la independencia de los patrones.

## Una tabla y sus proyecciones

Completamos con índices vacíos las tres partes X,I,Y a un tamaño común n. En la tabla T con filas u en X y columnas i en I se pone p_i u en Y, cuando está definido. Cada letra ocupa un emparejamiento. Sea Ω el recuento de octaedros ordinarios y sea ρ=Ω/n⁵. Para los casos del 810 se tiene ρ=o(1) por la [cota de octaedros](../../../notes/octahedra.md) y la [simetría de las partes](../../../notes/unbalanced-octahedra.md).

Sean f(x,u), g(x,i), h(u,i) funciones reales, con x en otro conjunto de tamaño n. Suponemos |h|≤1 y que cada fila de f y g tiene norma euclídea a lo sumo √n. En particular esto vale si están acotadas por uno. Se define

    C(x,y) = n⁻¹ ∑_{u,i:p_i u=y} f(x,u) g(x,i) h(u,i).

La norma nuclear, suma de los valores singulares, verifica

    ||C||_* ≤ n^{3/2} ρ^{1/16}.                               (1)

Así toda prueba sobre los tres pares de variables x,u,i, al proyectarla a x y a la etiqueta y de la pareja u,i, da una matriz aproximable en error cuadrático medio arbitrariamente pequeño por matrices de rango o(n), uniformemente en la prueba. Por ejemplo, al retener los primeros r valores singulares la suma de cuadrados del resto es a lo sumo ||C||_*²/r.

## Prueba de la cota nuclear

Sea H_y(u,i)=h(u,i) 1[p_i u=y]. Para toda matriz ortogonal real W de orden n pongamos

    Q_x=n^{−1/2} ∑_y W(x,y) H_y.

Por ortogonalidad y porque H_y es un emparejamiento con pesos acotados por uno en valor absoluto,

    ∑_x Q_x Q_xᵀ = n⁻¹ ∑_y H_y H_yᵀ ≤ Id,
    ∑_x Q_xᵀ Q_x = n⁻¹ ∑_y H_yᵀ H_y ≤ Id,

donde el orden es el de matrices semidefinidas positivas. Además

    E = ∑_x Q_x ⊗ Q_x = n⁻¹ ∑_y H_y ⊗ H_y,
    ||E||_{S₄}⁴ = n⁻⁴ ∑_{a,b,c,d} tr(H_a H_bᵀ H_c H_dᵀ)² ≤ Ω/n⁴.   (2)

La última desigualdad se obtiene ignorando los pesos en cada suma de rectángulos.

Para cada x tomemos un valor singular máximo σ_x de Q_x y vectores singulares unitarios izquierdo a_x y derecho b_x. Las matrices L,T con columnas σ_x a_x⊗a_x y σ_x b_x⊗b_x son contracciones. En efecto,

    LLᵀ = ∑_x σ_x² (a_x a_xᵀ) ⊗ (a_x a_xᵀ)
        ≤ (∑_x σ_x² a_x a_xᵀ) ⊗ Id
        ≤ (∑_x Q_x Q_xᵀ) ⊗ Id ≤ Id.

La prueba para T es la misma con las traspuestas. Ahora la diagonal de D=Lᵀ E T cumple

    D(x,x) = σ_x² ∑_z (a_xᵀ Q_z b_x)² ≥ σ_x⁴.

Puesto que tr((DᵀD)²) es la suma de cuadrados de las entradas de DᵀD, concluimos por (2)

    ∑_x σ_x^{16} ≤ ∑_x D(x,x)⁴ ≤ ||D||_{S₄}⁴ ≤ ||E||_{S₄}⁴ ≤ Ω/n⁴.   (3)

La penúltima desigualdad es la contracción de los valores singulares al componer con operadores de norma a lo sumo uno. Finalmente

    |∑_{x,y} W(x,y) C(x,y)|
      = n^{−1/2} |∑_x f(x,·)ᵀ Q_x g(x,·)|
      ≤ √n ∑_x σ_x ≤ n^{3/2} ρ^{1/16}.

Tomar el máximo sobre W da (1) por la descomposición en valores singulares. □

## Aplicación a las orientaciones

Supongamos ahora |B(x,y)|≤1 y pongamos H(x,u,i)=B(x,p_i u), tomando cero fuera de dominio. Escribamos σ_j(B) para los valores singulares en orden no creciente. Para 1≤r≤n definamos

    E_r(B) = n⁻² ∑_{j≤r} σ_j(B)².

Con f,g,h como antes se cumple

    |E_{x,u,i} H(x,u,i) f(x,u) g(x,i) h(u,i)|
        ≤ √E_r(B) + √(n/r) ρ^{1/16}.                          (4)

En efecto el primer miembro es n⁻² veces el valor absoluto del producto escalar de B y C. C tiene entradas de valor absoluto a lo sumo uno por Cauchy–Schwarz y la propiedad de emparejamiento. La parte de B de rango r contribuye a lo sumo √E_r(B) por Cauchy–Schwarz. La parte restante tiene norma de operador a lo sumo n/√r, y se usa (1).

La misma cota superior vale para la octava potencia de la norma de caja tridimensional de H, es decir, para la cantidad J(B) de [la nota sobre concentración](concentracion_mascaras.md). Para verlo se fijan las otras tres variables x',u',i' en la media que define la norma. Aparte del factor H(x,u,i) cada factor restante depende a lo sumo de dos de las tres variables x,u,i y tiene valor absoluto a lo sumo uno. Se los agrupa en tres funciones f,g,h y se usa (4).

Si ρ=o(1) y E_r(B)=o(1) para toda sucesión r=o(n), se tiene J(B)=o(1). Por ejemplo se puede elegir r=⌈nρ^{1/16}⌉, con un mínimo de uno. Recíprocamente, si J(B)≥η>0, al menos η²/4 de energía normalizada se concentra en los primeros ⌈4nρ^{1/8}/η²⌉ valores singulares para n grande en ese régimen no vacío. La independencia simultánea de [los patrones](patrones_conjuntos.md) se deduce para B=A−p si no hay esa concentración. La conclusión sobre las pruebas proyectadas C es incondicional para tablas admisibles.

La condición sobre E_r(B) no está establecida en general. Tampoco se deduce la independencia entre las dos orientaciones de **un mismo color**, ni siquiera de J(B)=o(1). Por último, (4) no garantiza que la matriz B truncada a los valores singulares grandes conserve la acotación de las entradas. Esta última cuestión impide sustituir todos los factores de un producto simultáneamente sin otro argumento.

## Mejora del exponente

La identidad (5) de [la descomposición incondicional](descomposicion_caja.md) permite usar ∑_x σ_x⁸≤∑_x ||Q_x||_{S₄}⁸≤Ω/n⁴ directamente. Se mejora así 1/16 a 1/8 en (1) y (4). El argumento con contracciones sigue siendo válido con su exponente anterior.
