# Un test de seis índices para la ley de orientaciones

27-XII-2026. Condición necesaria en el régimen completo de 810. No demuestra una cota que decida la pregunta.

Supóngase que se tienen r matrices de permutación P_i de orden N y vectores indicadores b_i de longitud N que satisfacen

    ⟨P_i b_j,P_j b_i⟩=0    (i≠j).

La tabla inicial da esta situación por [las orientaciones](../../../notes/orientations.md). También se admiten cualesquiera subconjuntos de los índices originales, restringiendo los vectores al mismo espacio de estados, sin cambiar N. Sea d=∑_i |b_i|/(rN).

Supóngase que d≥δ>0 y N=o(r²). Entonces, para seis índices uniformes distintos, poniendo i₇=i₁,

    E tr( ∏_{a=1}^6  (P_{i_a} P_{i_{a+1}}ᵀ)² )
                ≥ 1+(δ/(1−δ))⁶−o(1).                         (1)

El producto se toma en el orden de los factores de izquierda a derecha. La traza cuenta puntos fijos. Por ejemplo, seis permutaciones independientes uniformes no dan el exceso constante requerido. A continuación justifico (1) sin hipótesis de independencia de las permutaciones.

Sea T la matriz simétrica por bloques T_{ij}=(P_i P_jᵀ)²/r y g el vector con bloques g_i=P_i b_i. Entonces T1=1 y

    ⟨g,Tg⟩=(1/r)∑_{i,j} ⟨P_i b_j,P_j b_i⟩ = Nd.

Como ||g−d1||²=rNd(1−d), el cociente de Rayleigh del vector centrado es (1/r−d)/(1−d). Para r≥2 no puede ocurrir d=1. Se deduce que, con t=tr(T⁶),

    t ≥ 1+((δ−1/r)/(1−δ))⁶

si δ>1/r. Expandir t da el miembro izquierdo de (1) antes de imponer índices distintos.

El coste de eliminar las repeticiones se controla por tr(T⁴)/r por cada pareja de posiciones. En efecto,

* Si las dos posiciones son consecutivas en el ciclo de seis, el coste es tr(T⁵)/r≤tr(T⁴)/r, pues T_{ii}=I/r y T es una contracción.
* Si están a distancia dos, el coste es tr(T⁴)/r pues (T²)_{ii}=I/r.
* Si son opuestas, el coste es ∑_i ||(T³)_{ii}||²_F, con norma de Frobenius. El bloque de fila completo T_{i,*} tiene norma de operador 1/√r porque su producto por su traspuesta es I/r. Se obtiene ∑_i ||(T³)_{ii}||²_F≤∑_i ||(T²)_{*,i}||²_F/r=tr(T⁴)/r.

Todos los términos de la traza expandida son no negativos. La unión sobre quince parejas y Cauchy–Schwarz en los autovalores acotan la pérdida por

    15 tr(T⁴)/r ≤ 15 √(Nt)/r = o(t),

dado que tr(T²)=N y t≥1. Renormalizar el promedio de los índices distintos sólo puede aumentarlo. Queda demostrado (1).

La misma cuenta para la cuarta potencia da una expresión más familiar. Si i,j,k,l son independientes, tr(T⁴) es el número esperado de puntos fijos del conmutador de P_l P_jᵀ y P_i P_kᵀ. Esto se verifica suprimiendo factores inversos al conjugar el producto cíclico. Aquí quitar las repeticiones puede ya costar N/r, por lo que este test de cuarto orden no tiene la misma consecuencia.

La barrera de (1) es que el número de puntos fijos requerido supera a uno sólo en una constante. En familias que conservan incluso una partición binaria común puede superar el umbral de forma trivial. Conviene buscar una descomposición que extraiga de forma iterada el exceso del subespacio negativo después de descontar todas esas particiones.

Para comprobar el control aleatorio, si las seis permutaciones son uniformes independientes y N≥2, la esperanza de la traza de (1) es exactamente 1+(N−1)⁻³. Póngase X_a=P_{i_a}ᵀ. Tras las cancelaciones cíclicas la traza coincide con la de ∏_a X_{a+1} X_aᵀ. La dirección constante contribuye uno. En el complemento estándar de dimensión h=N−1 los coeficientes ortogonales de una permutación uniforme cumplen E[X_{uv}X_{st}]=1_{u=s,v=t}/h por Schur. Al expandir la traza sobre el complemento se promedian ∏_a (X_{a+1})_{u_a v_a} (X_a)_{u_{a+1} v_a}. Deben coincidir los v_a y se exige u_{a−1}=u_{a+1} para cada a. Quedan h³ elecciones y un factor h⁻⁶.

## Extensión a cualquier anchura polinómica

Se puede sustituir seis por cualquier entero par 2k≥6 y la hipótesis N=o(r²) por N=o(r^{k−1}). Así se conserva la conclusión de exceso constante para cualquier anchura polinómica eligiendo k fijo suficientemente grande. Es importante usar índices distintos.

En la notación anterior, sea t=tr(T^{2k}). El mismo cociente de Rayleigh da t≥1+((δ−1/r)/(1−δ))^{2k}. La contribución a t de una coincidencia de dos índices a distancia cíclica d es como máximo tr(T^{2k−2})/r. Para d=1 se usa T_{ii}=I/r y la contracción de T. Para 2≤d≤2k−2, sea E_i la inclusión del bloque i y V_i=√r T E_i. Es isométrica pues (T²)_{ii}=I/r. Así,

    (T^d)_{ii}=V_iᵀ T^{d−2} V_i/r.

Diagonalícese T con autovalores λ_a. En esa base Π_i=V_i V_iᵀ es una proyección ortogonal. La contribución del índice i a la coincidencia es

    tr((T^d)_{ii}(T^{2k−d})_{ii})
       = r⁻² ∑_{a,b} λ_a^{d−2} λ_b^{2k−d−2} |Π_i(a,b)|²
       ≤ r⁻² ∑_a λ_a^{2k−4} Π_i(a,a).

La desigualdad usa la media geométrica ponderada y que ∑_b |Π_i(a,b)|²=Π_i(a,a). Al sumar en i se obtiene lo anunciado porque ∑_i Π_i=r T². Por tanto el coste total de las colisiones es a lo sumo

    k(2k−1) tr(T^{2k−2})/r
       ≤ k(2k−1) N^{1/(k−1)} t^{(k−2)/(k−1)}/r = o(t),

donde se interpoló entre las trazas de las potencias segunda y 2k. Resulta, para i₁,…,i_{2k} uniformes distintos e i_{2k+1}=i₁,

    E tr( ∏_{a=1}^{2k} P_{i_{a+1}}ᵀ P_{i_a} )
           ≥ 1+(δ/(1−δ))^{2k}−o(1).

El valor con permutaciones uniformes independientes es 1+(N−1)^{3−2k} por la misma expansión por índices que antes. En particular la ampliación por dos columnas con criterio AND, si se latiniza también sobre los huecos, tiene N=O(r²) y entra en el test de ocho índices.
