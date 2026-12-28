# Agrupación de perfiles y concentración en subtablas equilibradas

28 de diciembre de 2026. Dos condiciones parciales para el 810. El segundo argumento precisa cuándo se puede quitar la hipótesis de momentos en [las orientaciones simultáneas](patrones_conjuntos.md).

## Dispersión de las filas de un soporte admisible

Sea A la máscara de una tabla propia sobre n filas y n columnas con a lo sumo Cn colores. No se admiten dos cruces ocupados para ninguna pareja de aristas del mismo color en posiciones distintas. Sea λ una ley de probabilidad en las filas. Escribamos

    f(y)=∑_x λ_x A(x,y),       d=E_y f(y).

Se verifica

    E_y f(y)(1−f(y)) ≥ d²/(2C) − d max_x λ_x /2.               (1)

En efecto, para cada color i sumemos los productos λ_x λ_u sobre las parejas no ordenadas de sus celdas con filas x,u diferentes. Cada pareja cuenta como mínimo un cruce ausente. Desde una celda (x,y) de ese color la masa de los cruces ausentes en su columna es a lo sumo 1−f(y). Como cada celda activa tiene un color, al sumar la cuenta sobre las celdas desde las que se mira el cruce obtenemos la cota superior n E_y f(y)(1−f(y)). Por Cauchy–Schwarz la suma de los cuadrados de las masas de los colores es al menos (nd)²/(Cn). El total de términos diagonales es a lo sumo nd max λ_x. Dividir la diferencia por 2n prueba (1).

En particular, en toda clase de s filas de densidad al menos p, la distancia media de Hamming normalizada entre dos filas uniformes independientes es al menos p²/C−1/s. Esto vale sin hipótesis alguna de regularidad del resto de la tabla. Aplicado a las clases de cualquier partición en k partes da

    E (A−A_P)² ≥ (E A)²/(2C) − k/(2n),

donde A_P promedia dentro de cada clase de filas.

Como consecuencia, si E A≥δ>0, ninguna matriz de rango r puede aproximar A con error cuadrático medio menor que una constante c(δ,C)>0, salvo si r≥c'(δ,C) log n. En efecto al menos δn/2 filas tienen densidad al menos δ/2. Fijemos a=δ²/(8C) y s₀>1/a entero. Ninguna bola de radio √a/3 en la norma euclídea normalizada de las filas puede contener s₀ de esas filas, por (1). Si el error cuadrático medio de una matriz B es menor que δa/400, al menos δn/4 de esas filas tienen error en norma menor que √a/9. Las correspondientes filas de B viven en la bola de radio dos de un subespacio real de dimensión r. Esta bola se cubre por a lo sumo (1+36/√a)^r bolas de radio √a/9 por la cota de volumen de un empaquetado. Cada una recoge menos de s₀ filas. El resultado sigue tomando logaritmos. La cota es simétrica para columnas.

## Una condición más débil para el cálculo de las orientaciones

Escribimos la tabla en los tres índices X,I,Y, con n posibles etiquetas en cada uno tras completar con elementos sin incidencias. Son las filas, los colores y las columnas, respectivamente. Dado i, la inyección parcial p_i envía una fila u a su columna de color i. La máscara auxiliar B en X por Y tiene valor absoluto a lo sumo uno. Escribamos b_y=B(·,y) y usemos el producto escalar normalizado por n. Definamos la función

    H(x,u,i)=B(x,p_i u),

con cero para las aplicaciones indefinidas. El objetivo es que la siguiente media, que es la octava potencia de la norma de caja tridimensional, tienda a cero,

    J(B)=E_{u,v,i,j} ( E_x H(x,u,i) H(x,v,i) H(x,u,j) H(x,v,j) )².

Esta conclusión implica todas las afirmaciones sobre patrones conjuntos de [la nota anterior](patrones_conjuntos.md) porque J(B) es la media cuadrática de F allí, tras intercambiar las sumas.

Supóngase que para todo τ>0 los grados

    k_τ(y) = |{w: |⟨b_y,b_w⟩|≥τ}|

están acotados en probabilidad cuando se escoge y uniforme. Esto significa que para todo ε>0 hay una constante K tal que, para n grande, a lo sumo εn columnas tienen k_τ(y)>K. **Entonces J(B)=o(1)** en una tabla admisible. No se necesita D(B)=O(n). Por ejemplo los grados permiten n² correlaciones de orden 1/log n.

La razón es que, fijado 0<γ<1 y τ=γ²/2, toda función g de norma euclídea normalizada a lo sumo uno cumple

    |{y: k_τ(y)≤K, |⟨g,b_y⟩|≥γ}| ≤ 2K/γ².                    (2)

Si hay l columnas de ese tipo, sumar sus vectores tras ajustar el signo para que el producto escalar sea positivo da un vector de norma al menos lγ. El cuadrado de su norma es a lo sumo lK+l²τ por los grados, y se deduce (2).

En la media J, si las cuatro celdas están definidas, llamemos y₁,y₂,y₃,y₄ a sus columnas en el orden de los factores. Las elecciones con y₄ de grado mayor que K aportan a lo sumo ε porque una columna está en a lo sumo n celdas de la tabla X por I. Para las demás, dados y₁,y₂,y₃ fijos, la condición de que la media interior tenga valor absoluto al menos γ permite a lo sumo 2K/γ² elecciones de y₄ por (2) con g=b_{y₁} b_{y₂} b_{y₃}. Por Cauchy–Schwarz el número total de rectángulos con alguna de esas cuádruplas está acotado por

    (2K n³ Ω / γ²)^{1/2} = o(n⁴),

donde Ω es el [número de octaedros ordinarios](../../../notes/octahedra.md). Las restantes elecciones aportan como máximo γ² a J. Haciendo ε y γ arbitrariamente pequeños se prueba la afirmación.

## Cuando una clase de perfiles se repite

El mismo test de predicción impone una subtabla equilibrada a escala de las clases, bajo hipótesis explícitas. Dividamos Y en m clases C_a, de tamaño como máximo s, con m≤L n/s para una constante L. Se admite s→∞ y s=o(n). Supóngase que b_y=b_a depende sólo de la clase y que para todo τ>0 el número

    |{b: |⟨b_a,b_b⟩|≥τ}|

está acotado en probabilidad para a uniforme entre las m clases. Entonces, si J(B)≥η>0, hay constantes c,c' estrictamente positivas tales que para al menos c n² celdas (u,i) con p_i u en alguna clase C_a, la tabla original contiene al menos c' s² entradas en el producto de

* a lo sumo s filas,
* las columnas de C_a,
* a lo sumo s colores.

Las tres restricciones pueden elegirse de modo que contengan la terna inicial. No se requiere la cota de octaedros para este paso.

**Prueba.** Para cada a, sea G_a la matriz binaria en X por I que indica p_i u∈C_a. Cada uno de sus grados es a lo sumo s. Aplicando (2) a las clases de perfiles, con γ²=η/4, se concluye que una proporción al menos η/2 de los rectángulos (u,v,i,j) tiene su cuarta clase dentro de una lista de longitud K' fijada por las tres primeras. En efecto los grados excepcionales pueden restringirse a una proporción η/(4L) de clases, con masa a lo sumo η/4 sobre las columnas gracias a la cota de m.

Fijemos u,v,i y una clase a para p_j u. El número de j que satisfacen esa predicción es a lo sumo

    K' (∑_b Q_{uv}(a,b)²)^{1/2},     Q_{uv}(a,b)=(G_a G_bᵀ)_{uv}.

Sumando sobre los índices y aplicando Cauchy–Schwarz se obtiene

    (η/2)n⁴ ≤ K' n² √m (∑_{a,b} ||G_a G_bᵀ||_F²)^{1/2}.

Por otra parte,

    ∑_{a,b} ||G_a G_bᵀ||_F²
      = ||∑_a G_aᵀ G_a||_F²
      ≤ m ∑_a ||G_aᵀ G_a||_F².

Por consiguiente el número total de rectángulos contenidos enteramente en alguna G_a es al menos

    η² n⁴ / (4 K'² m²) ≥ η² n² s² / (4 K'² L²).

Cada celda inicial (u,i) pertenece a una única G_a y admite a lo sumo s² rectángulos como primera esquina. La cuenta anterior exige que c n² de ellas admitan cada una al menos c' s² rectángulos, para c=c'=η²/(8 K'² L²). En esa celda, sea U el conjunto de filas v con G_a(v,i)=1 y sea I' el de los colores j con G_a(u,j)=1. Los rectángulos se cuentan exactamente por las entradas de G_a en U por I'. Sus ternas están en U por I' por C_a, y ambas partes elegidas contienen los índices de la celda. □

El argumento admite un error o(1) en media absoluta al aproximar B por los perfiles constantes en cada clase. Cada factor de H que se sustituye cuesta a lo sumo esa media, pues cada p_i u tiene a lo sumo n preimágenes contadas entre todas las celdas. La norma de caja tiende a cero si no hay ninguna concentración de la forma indicada.

En una tabla admisible de densidad fija no se puede aproximar en media absoluta toda la máscara A por una sola familia de perfiles repetidos en o(n) clases, por (1). El interés del último criterio es su aplicación a **componentes** de A. Falta demostrar que la contribución a J de cualquier máscara se puede atribuir a clases de este tipo, o hallar un argumento de transferencia cuando la concentración en bloques equilibrados sí se presenta. El paso a una subtabla de densidad c' menor que la de partida no sería por sí solo suficiente para iterar.
