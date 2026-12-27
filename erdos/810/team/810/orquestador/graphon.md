# Cota local de densidad por acoplamiento de emparejamientos

27-XII-2026. Argumento de trabajo para el problema 810. La prioridad bibliográfica no está determinada. El resultado no decide si se puede alcanzar una constante positiva.

## Proposición

Sea C una constante. En una sucesión de grafos bipartitos con partes de tamaño n → ∞, a lo sumo Cn colores y todos los cuadriláteros arcoíris, cualquier límite en norma de corte W cumple W ≤ 1/2 casi en todas partes. En particular cada grafo tiene a lo sumo (1/2 + o(1))n² aristas. En grafos simples arbitrarios en n vértices, con el mismo presupuesto de colores, el límite también cumple W ≤ 1/2 y hay a lo sumo (1/4 + o(1))n² aristas. Los términos pequeños son uniformes para C fijo.

La versión local implica además que para dos conjuntos arbitrarios de vértices S,T el número de pares adyacentes ordenados de S a T es a lo sumo |S||T|/2 + o(n²), uniformemente en S,T. Un límite con densidad total 1/2 ha de ser constante.

## Reducción a coloración propia

Este paso se debe al agente principal de esta investigación. Se aplica directamente a un grafo general con N vértices. Para cada centro u y cada color emparejar arbitrariamente las hojas de ese color en parejas disjuntas, dejando a lo sumo una sin emparejar. Cada pareja {v,w} así elegida tiene como único vecino común a u, porque si tuviera otro, las dos aristas incidentes en u darían un cuadrilátero con color repetido. En particular no se elige la misma pareja dos veces.

Construir un grafo tripartito sobre tres copias de V. A cada pareja elegida se asocia el triángulo (u,v,w), con el centro en la primera parte y las hojas ordenadas según un orden fijo. Los triángulos construidos no comparten aristas. En efecto una pareja de hojas aparece una sola vez y cada hoja está emparejada a lo sumo una vez en cada centro. Tampoco hay otros triángulos, pues una pareja de hojas que forma una arista tiene un único vecino común en el grafo original y éste determina el centro. El número de triángulos es O(N²) = o(N³). El lema de eliminación de triángulos implica que hay o(N²) triángulos, pues es necesario borrar al menos una arista por cada triángulo construido. Si una estrella monocromática tiene tamaño k, basta marcar k−1 aristas para borrarlas y k−1 ≤ 2⌊k/2⌋. La unión de las marcas tiene tamaño o(N²) y deja una coloración propia. En el caso bipartito se toma N=2n. Esta modificación no altera el límite en norma de corte.

Para el grafo general propio usar el doble recubrimiento bipartito. Unir las dos copias opuestas de extremos adyacentes en las dos orientaciones, con el color inicial. Cada color sigue siendo un emparejamiento. Cada cuadrilátero de este grafo usa cuatro etiquetas originales distintas, por la ausencia de lazos y porque en un cuadrilátero bipartito cada uno de los dos vértices de una parte es adyacente a ambos de la otra. Se duplican las aristas y la matriz bipartita es la matriz de adyacencia original.

## Límite y notación

Basta la compacidad habitual de los graphons bipartitos en distancia de corte. Puede usarse la versión simétrica para el grafo general. Relabelar los grafos de una subsucesión de modo que sus matrices escalonadas A=A_n converjan a W en norma de corte, es decir

    Δ = sup_{S,T medibles} |∫_{S×T}(A−W)| → 0.

Cada vértice de las filas tiene una región X_i de medida 1/n y cada vértice de las columnas una región Y_j de medida 1/n, sin exigir que sean intervalos. Los grafos son propios. Las fórmulas que siguen admiten regiones X_i,Y_j cortadas por los bloques de prueba. Por integración sobre superniveles, |∫(A−W)f(x)g(y)| ≤ Δ para 0 ≤ f,g ≤ 1.

Fijar un rectángulo de prueba B=U×V con U,V intervalos diádicos y una partición diádica finita P de las filas que refina U. Denotar por W_P(x,y) el promedio de W en la variable x dentro de la parte I de P que contiene a x. Sea τ>0. Para cada I ⊆ U y color z, definir la medida

    dμ_{Iz}(x,y) = n 1_{I×V}(x,y) ∑_{ij de color z} 1_{X_i×Y_j}(x,y) dx dy.

Su masa m_{Iz} es a lo sumo |I|. Sus densidades marginales f_{Iz},g_{Iz} toman valores entre cero y uno por ser cada color un emparejamiento. Se tiene

    n⁻¹ ∑_z dμ_{Iz} = 1_{I×V} A dx dy,
    n⁻¹ ∑_z g_{Iz}(y) = 1_V(y) ∫_I A(x,y) dx ≤ |I|.

Conservar sólo índices (I,z) con m_{Iz} ≥ τ|I|, llamados grandes. Denotar por D la densidad de n⁻¹∑_{grandes} μ_{Iz}. Se cumple 0 ≤ D ≤ 1_B A y ∫(1_B A−D) ≤ Cτ. Formar la densidad de cruces

    K(x,y) = n⁻¹ ∑_{grandes} f_{Iz}(x)g_{Iz}(y)/m_{Iz}.

El punto clave es 0 ≤ K ≤ 1/τ. Para cada x sólo interviene su parte I y basta usar f_{Iz}(x) ≤ 1, m_{Iz} ≥ τ|I| y la cota anterior para la suma de las g. Además K y D tienen las mismas integrales en las filas de cada I, para casi todo y, pues la integral de f_{Iz} es m_{Iz}. En particular ∫W_P K = ∫W_P D.

## Conteo

En una pareja de aristas diferentes de un color, como mucho uno de los cruces está en A. Al tomar dos puntos independientes de μ_{Iz}/m_{Iz}, se obtiene

    ∫ A(x,y) f_{Iz}(x)g_{Iz}(y) dx dy
      ≤ m_{Iz}²/2 + (1/2)∑_{ij de color z} μ_{Iz}(X_i×Y_j)²
      ≤ m_{Iz}²/2 + m_{Iz}/(2n),

ya que cada celda tiene masa a lo sumo 1/n. Sumar, tras dividir por nm_{Iz}, da

    ∫ A K ≤ (1/2)∫D + C |P|/(2n).

Por la definición de Δ también se cumple

    |∫(W−A) K| ≤ (CΔ/τ) ∑_{I⊆U} 1/|I|.

Aquí la partición P es fija al pasar al límite en n. Con la identidad de marginales y la cota puntual de K se concluye

    ∫_B W A
      ≤ Cτ + ∫W D
      ≤ Cτ + (1+1/τ) ||W−W_P||₁ + ∫W K
      ≤ Cτ + (1+1/τ) ||W−W_P||₁
        + (CΔ/τ) ∑_{I⊆U} 1/|I| + (1/2)∫_B A + C |P|/(2n).

Como 1_B W es una función fija integrable, aproximarla en L¹ por combinaciones finitas de indicadores de rectángulos permite pasar a ∫_B W² en el lado izquierdo. Primero n → ∞, luego refinar la partición diádica, por último τ ↓ 0. La convergencia ||W−W_P||₁ → 0 sigue por aproximación por funciones escalonadas diádicas. Resulta

    ∫_B W² ≤ (1/2) ∫_B W.

Esto vale en cada rectángulo diádico B. El teorema de diferenciación, o la convergencia de las esperanzas condicionales diádicas, da W² ≤ W/2 casi en todas partes y concluye la prueba.

## Igualdad y concentraciones

Si W=1/2 en un rectángulo B y las aristas diagonales se restringen a B, entonces los cruces que faltan ambos tienen masa total o(n³) en el conteo sin normalizar de parejas de aristas del mismo color en B. Para verlo, para cada z en el bloque usar marginales f_z,g_z sin cortar por I y masa m_z de μ_z. La diferencia entre ∫A f_z g_z y m_z²/2 tiene valor absoluto ≤ Δ. La medida de parejas con dos cruces ausentes es m_z² − 2∫A f_zg_z + ∑_{ij} μ_z(X_i×Y_j)², a lo sumo 2Δ + 1/n por color. En un conteo sobre los vértices de todo el grafo esto implica que, si se alcanza densidad límite 1/2, cada clase cromática induce una orientación casi completa, salvo o(n³) parejas en total. Este dato por sí solo no da una contradicción.

## Dependencias

Se han usado el lema de eliminación de triángulos de Ruzsa–Szemerédi y la compacidad de los graphons en distancia de corte, además de aproximación elemental de funciones medibles. El argumento de los cruces ponderados no usa eliminación de hipergrafos, ni hipótesis de que las clases de colores tengan tamaños comparables.
