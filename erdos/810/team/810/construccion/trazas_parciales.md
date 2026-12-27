# Test de trazas que borra los pasos no deseados

27-XII-2026. Refinamiento del [test de seis estados](seis_estados.md). No hace falta completar permutaciones ni imponer latinidad a los huecos. Las trazas resultantes cuentan dibujos concretos en la tabla inicial. El argumento da una condición necesaria, no la eliminación de todos los ejemplos.

## 1. Contracciones rectangulares

Sean H=ℝ^N y G=ℝ^M. Para cada i∈[r] sea U_i una aplicación H→G de norma de operador a lo sumo uno. Póngase

    K_{ij}=U_jᵀ U_i /r  sobre H^{⊕r}.

La matriz K es simétrica de norma a lo sumo uno por la cota de las normas de los bloques. Además 0≤K_{ii}≤I/r y 0≤(K²)_{ii}≤I/r en orden semidefinido. Para k≥3 sea t=tr(K^{2k}). Se verifica

    | t − E[1_{distintos} tr( ∏_{a=1}^{2k} U_{i_{a+1}}ᵀ U_{i_a})] |
      ≤ k(2k−1) tr(K^{2k−2})/r
      ≤ k(2k−1) N^{1/(k−1)} t^{(k−2)/(k−1)}/r ,                 (1)

si los bloques tienen entradas no negativas. La esperanza es en índices independientes uniformes, i_{2k+1}=i₁, y el indicador impone que no se repitan. La última desigualdad usa tr(K²)≤N.

Para la primera, se acota la masa de cada pareja de posiciones repetida. A distancia uno es

    ∑_i tr(K_{ii} (K^{2k−1})_{ii}) ≤ tr(|K|^{2k−1})/r ≤ tr(K^{2k−2})/r

por el teorema espectral y la cota de K_{ii}. A distancia d entre dos y 2k−2, póngase V_i=√r K E_i, siendo E_i la inclusión del bloque i. Ahora V_i es una contracción, de modo que Π_i=V_i V_iᵀ verifica Π_i²≤Π_i. Con los λ_a autovalores de K y en esa base,

    tr((K^d)_{ii}(K^{2k−d})_{ii})
       = r⁻² ∑_{a,b} λ_a^{d−2} λ_b^{2k−d−2} |Π_i(a,b)|²
       ≤ r⁻² ∑_a λ_a^{2k−4} Π_i(a,a).

Basta la media geométrica ponderada y ∑_b |Π_i(a,b)|²≤Π_i(a,a). La suma en i usa ∑_i Π_i=r K². Con entradas no negativas la unión sobre todas las parejas prueba (1). Borrar una flecha en una matriz de permutación parcial mantiene las hipótesis.

Si N=O(r^q) con q fijo y k>q+1 fijo, la pérdida es o(t) siempre que t esté separado de cero. También se permiten 2k=c log r+O(1) pasos. En este caso N^{1/(k−1)}=O_{q,c}(1), y si t≥λ^{2k} para λ>0 fijo, entonces la pérdida relativa sigue siendo O_{q,c,λ}(log² r/r). Para detectar un exceso λ^{2k} sobre una base de tamaño constante hace falta además λ^{2k}≫log² r/r.

## 2. Borrado por signos en ciclos de índices distintos

Si se han completado las U_i hasta matrices de permutación con gráficas mutuamente disjuntas, puede verse el borrado directamente sobre los productos con índices distintos. Se ponen signos justos e independientes en todas las flechas que se desea borrar. Cada sumando de la traza corresponde a puntos x_a en H y puntos z_a en G con

    U_{i_a}(x_{a+1}) = U_{i_{a+1}}(x_a) = z_a,

donde aquí U_i(x) designa la imagen del punto x en la permutación subyacente. El índice i_a interviene exactamente dos veces. Si usase la misma flecha, se tendría z_{a−1}=z_a y por tanto

    U_{i_{a−1}}(x_a)=U_{i_{a+1}}(x_a),

imposible por disjunción. Así todo sumando que utiliza alguna flecha con signo tiene esperanza cero. Para justificar el descuento de las repeticiones en (1) se trabaja directamente con las contracciones borradas, evitando un uso indebido de la unión de sucesos sobre sumandos con signo.

## 3. Un autovalor negativo sin el vector propio constante

En una tabla propia sobre r filas, N columnas y M colores, sea U_i la aplicación parcial que envía una columna ocupada de la fila i a su color y actúa por cero en los demás vectores de la base. Denótese por w el indicador de la ocupación, por d su densidad, y normalícese el producto escalar por rN. Si no hay rectángulos con color repetido,

    ⟨w,K w⟩=d/r.

En cambio β=⟨1,K w⟩ es exactamente el número de triángulos del grafo tripartito de las tres proyecciones dividido por r²N. En efecto al escoger i,j y una columna x se pide que x esté en las filas i,j y que el color de (i,x) aparezca en la fila j. El par columna-color determina i de forma única. En una tabla cuadrada con M=O(N) y d separado de cero hay β=Ω(1) por el lema de eliminación de triángulos, pues las celdas aportan d rN triángulos disjuntos en aristas.

Dado que ⟨1,K1⟩≤1 y ||w−β1||²≤1, se obtiene

    ⟨w−β1,K(w−β1)⟩ ≤ d/r−β²,

luego K tiene un autovalor ≤−β²/2 cuando d/r≤β²/2. En la tabla cuadrada se deduce una traza par separada de cero. Más concretamente, si θ es el autovalor máximo de K, entonces

    tr(K^{2k}) ≥ θ^{2k} + (β²/2)^{2k}.

El autovalor θ es positivo pues ⟨1,K1⟩≥β. Por ello (1) impone un exceso estricto para toda longitud par fija mayor o igual que seis.

## 4. Qué hacen las permutaciones aleatorias de las coordenadas restantes

Tómense las U_i parciales de la tabla inicial, con sus gráficas disjuntas, y un entero L. En N L columnas y M L colores póngase

    U'_i(x,v)=(U_i(x), h_{i,x}(v)),      v∈[L],

para cada flecha definida de U_i, y cero en los demás vectores de la base. Las h_{i,x} son permutaciones uniformes independientes de [L]. El operador K' resultante preserva las funciones constantes en v y allí coincide con K. En el complemento de ese subespacio, T=K'|_⊥ satisface para todo k≥2 fijo

    E tr(T^{2k}) ≤ C_k N L/r^{k−1}.                                (2)

Por tanto si N L crece como máximo polinómicamente en r se pueden hacer tender a cero **todos** los autovalores del complemento. No hay ninguna hipótesis de mezcla sobre la tabla de partida.

**Prueba.** Expándase la traza sobre los 2k índices y las trayectorias cerradas de la tabla de partida. Para cada sucesión de índices hay como máximo N trayectorias, pues las aplicaciones intermedias son inyecciones parciales y el punto inicial determina el resto. Cada trayectoria contribuye la traza del producto de las h_{i,x} y sus inversas en el espacio de media cero, con valor absoluto ≤L. Si una flecha (i,x) aparece una sola vez, su permutación es independiente de las demás y de media nula en ese espacio.

Por tanto una sucesión que sobreviva tiene la siguiente propiedad. Todo índice que aparezca una sola vez ha de estar flanqueado por dos índices iguales, pues si no sus dos flechas son distintas, como en el apartado 2. De hecho la misma propiedad vale **después de quitar cualquier retroceso inmediato** a,b,a y sustituirlo por a. El recorrido de ida y vuelta en los estados base retorna al mismo estado por inyectividad. El recorrido de ida y vuelta en la última coordenada también es la identidad, así que el producto de permutaciones de la trayectoria acortada sigue siendo el mismo, con la misma esperanza de su traza. Se puede entonces usar de nuevo la observación sobre las flechas de un índice simple.

Mientras haya algún índice simple y la longitud sea al menos cuatro, elimínese el retroceso correspondiente. Cada eliminación borra dos posiciones y una letra distinta. Si se termina con longitud dos, quedan a lo sumo dos letras y por tanto al comienzo había a lo sumo k+1. Si se termina con longitud 2h sin letras simples, quedan a lo sumo h letras y había a lo sumo k. Hay por tanto O_k(r^{k+1}) sucesiones que contribuyen. Dividir por r^{2k} y usar las cotas N y L anteriores prueba (2). La norma de operador elevada a 2k está acotada por la traza par.

Para índices distintos, sin usar la estimación (2), cada trayectoria base contribuye exactamente uno en media en la traza completa, porque toda flecha se usa una sola vez y el número esperado de puntos fijos de una permutación uniforme es uno.

## 5. Alcance en la ampliación por dos columnas

En el caso de la regla AND, B(i,(x,v))=A(i,x)A(i,v), sirven las flechas del apartado 4 con L=N, incluso en las posiciones con A(i,x)=1 y A(i,v)=0. Se borra todo lo demás. La condición de exclusión se conserva, ya que las dos cruces en B exigirían ambas cruces en A en la primera coordenada. El operador de los apartados 3 y 4 tiene β nuevo al menos p veces el anterior si todas las filas iniciales tienen densidad al menos p. Basta observar que, al sumar sobre v en la expresión de ⟨1,K'1_B⟩, la condición adicional es A(j,v)=1 y la aparición de un color de la primera coordenada asegura la de todas sus L copias.

La demostración revela una barrera precisa. Aleatorizar las coordenadas restantes puede borrar toda la parte del espectro perpendicular a las funciones de la primera coordenada. Aun así se conservan exactamente todos los autovalores originales en las funciones de esa coordenada. En particular la amplificación no da por sí sola el paso de una identidad de trazas a la respuesta general.

## Comprobación reproducible

El comando `python3 -B trazas_parciales.py` desde esta carpeta enumera sin muestreo las trayectorias en tres tablas pequeñas. Con L=2 la acción en el complemento de constantes es un signo. La esperanza de la contribución de cada trayectoria se obtiene comprobando que todas las flechas se usen un número par de veces. La salida en [trazas_parciales.txt](trazas_parciales.txt) incluye los denominadores y distingue las trayectorias por número de índices diferentes. Es una verificación del conteo del apartado 4, sin pretensiones asintóticas.
