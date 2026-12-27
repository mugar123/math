# Elevación mediante una matriz de signos

27 de diciembre de 2026. **Resultados parciales.** Se prueba una obstrucción para cocientes por parejas, y restricciones de ciclos. No se conoce una familia infinita que cumpla el criterio.

## Criterio y normalización

Sea L un cuadrado latino de orden n con conjuntos R,C,Z de filas, columnas y símbolos. Para cada símbolo z escribimos f_z(r) para la columna de la fila r con símbolo z. Una matriz H en R × C de signos es compatible si para cualesquiera filas distintas r,s y cualquier z, poniendo a=f_z(r), b=f_z(s), se cumple

    H[r,a] H[r,b] H[s,a] H[s,b] = −1.                         (1)

El criterio basta para construir un grafo admisible bipartito regular sobre dos partes de tamaño 2n y grado n. Se reemplaza la celda (r,a) por las dos aristas ((r,e),(a,eH[r,a])) para e∈{−1,1}, ambas de color L(r,a). Cada color da un emparejamiento perfecto. Dos aristas levantadas de la misma celda no tienen cruces. Para dos aristas de celdas distintas del mismo color, la presencia de ambos cruces impondría H[r,a] H[r,b] H[s,a] H[s,b]=1 por cancelación de los signos de sus extremos. Esto contradice (1).

Sean T_r las biyecciones de columnas a símbolos en cada fila. Para r≠s la función D(c)=H[r,c]H[s,c] alterna entre ±1 en cada ciclo de T_s⁻¹T_r. Los ciclos son todos pares. Por tanto las filas de H son ortogonales y H es Hadamard. El hecho simétrico vale para pares de columnas. La condición (1) se conserva al multiplicar filas o columnas de H por −1.

Podemos escoger una fila 0 y una columna 0, llamar 0 a su símbolo y etiquetar los demás símbolos para que f_z(0)=z. Tras renombrar las filas se tiene f_0(r)=r. Normalizamos H para que su primera fila y columna sean de signos +. Entonces H[r,r]=−1 para r≠0 y H[r,s]=−H[s,r] para r,s distintos y no nulos, por (1) con z=0. Una matriz de Hadamard con esta normalización es la traspuesta de la que almacena el script `signos.py`.

## Obstrucción a duplicar mediante intercalados

**Proposición.** Sean n=2m y L latino de orden n. Supóngase que filas, columnas y símbolos admiten particiones en parejas de forma que cada bloque 2×2 solo contiene símbolos de una pareja. Si existe H compatible, entonces m≤4.

**Demostración.** Las parejas de símbolos inducen un cociente latino de orden m, pues cada bloque alterna los dos símbolos en sus dos filas y columnas. En el bloque grueso (i,j) se identifican sus dos filas y dos columnas por a,b∈F₂, respectivamente. El símbolo fino es a+b+ℓ_{ij} dentro de la pareja de símbolos asignada. Escribamos H=(-1)^h. En el bloque (i,j), la paridad (1) aplicada a sus diagonales exige que la suma de las cuatro entradas de h sea 1 en F₂. Por tanto hay matrices u,v,w de tamaño m con

    h_{ij}(a,b)=ab+u_{ij}a+v_{ij}b+w_{ij}.

Fijemos un símbolo grueso z con permutación de posiciones p. Para filas gruesas distintas i,k pongamos j=p(i), l=p(k). Para a,c,t arbitrarios en F₂, las celdas finas (a,b) de (i,j) y (c,d) de (k,l) con b=a+t+ℓ_{ij} y d=c+t+ℓ_{kl} tienen el mismo símbolo fino. La paridad de la suma

    h_{ij}(a,b)+h_{il}(a,d)+h_{kj}(c,b)+h_{kl}(c,d)

debe ser 1. La parte de productos da (a+c)(b+d)=(a+c)(1+ℓ_{ij}+ℓ_{kl}). Anulando los coeficientes de t y de a se obtiene

    v_{ij}+v_{kj}+v_{il}+v_{kl}=0,
    u_{ij}+u_{il}+v_{ij}+v_{kj}=1+ℓ_{ij}+ℓ_{kl}.

En consecuencia, con B=u+v,

    B_{il}=1+(u_{ij}+ℓ_{ij})+(v_{kl}+ℓ_{kl})    si i≠k.

Para i=k se satisface la misma identidad sin el 1 inicial. Así B+P_z es suma de un potencial de filas y otro de columnas sobre F₂, donde P_z es la matriz de permutación del símbolo z en el cociente. En efecto,

    B_{il}+(P_z)_{il}=1+(u_{i,p(i)}+ℓ_{i,p(i)})+(v_{p⁻¹(l),l}+ℓ_{p⁻¹(l),l}).

Tomando símbolos gruesos distintos z,z' (el caso m=1 ya es trivial), también P_z+P_{z'} es suma de potenciales de filas y columnas. Cada fila de esta última matriz tiene peso 2. Cualesquiera dos filas son iguales o complementarias por la forma aditiva. Si m>4, las filas complementarias son imposibles, puesto que 2≠m−2. Todas serían iguales, contradiciendo que cada columna tiene peso 2. □

Esta prueba utiliza directamente la estructura de parejas en L. No supone una duplicación específica para H. En particular impide la iteración de construcciones que mantienen estos bloques de tamaño dos en el último paso. No descarta que un par (L,H) de orden arbitrario sin tal cociente funcione.

## Dos colores y sus ciclos

Fijar un color z, identificar sus columnas y filas por f_z y multiplicar filas por signos para llevar H a una matriz B con diagonal +. Entonces B=I+S con Sᵀ=−S y S²=−(n−1)I. Para otro color w escribamos π=f_z⁻¹f_w y u_i=B[i,π(i)]. Sea P la matriz monomial que envía e_i a u_i e_{π(i)}. La nueva matriz BP tiene diagonal + y parte fuera de la diagonal antisimétrica por (1), luego

    SP−P⁻¹S = 2I−P−P⁻¹.                                    (2)

Para una raíz unitaria λ en el espectro y un vector propio complejo x, (λI−P⁻¹)Sx=(2−λ−λ⁻¹)x. La proyección al autoespacio E_λ excluye λ=−1. En un ciclo de longitud l el producto de los signos u_i es por tanto (−1)^{l+1}, pues sus autovalores son las l raíces de ese producto.

**Cota de longitud.** En λ≠±1, la proyección ortogonal de Sx a E_λ es αx con

    α=(2−λ−λ⁻¹)/(λ−λ⁻¹)=(1−λ)/(1+λ).

Por consiguiente |α|≤√(n−1). Para un ciclo de longitud l≥2, uno de sus autovalores está a distancia angular π/l de −1. Se deduce cot(π/(2l))≤√(n−1), o equivalentemente

    l ≤ π / (2 arcsin(1/√n)).

**Valuación común.** Si i y j están en distintos ciclos, la antisimetría de BP y la de S implican

    B[i,π(j)] = u_i u_j B[π(i),j].

Iterando, B[i,π^t(j)] es B[π^t(i),j] multiplicado por los dos productos ∏_{a=0}^{t−1} u_{π^a(i)} y ∏_{a=0}^{t−1} u_{π^a(j)}. Para longitudes l y k elija t=mcm(l,k). Como B[i,j] es no nulo, obtenemos

    1 = (−1)^{(l+1)t/l + (k+1)t/k} = (−1)^{(l+k)/mcd(l,k)}.

De aquí l/mcd(l,k) y k/mcd(l,k) son impares, por ser coprimos y de la misma paridad. Todas las longitudes tienen la misma valuación 2-ádica.

**Multiplicidades.** Adaptación de la técnica de OpenAI Codex y Cinna Davis en *Two matchings in a symmetric design*, 27-XII-2026, consultado en `../orquestador/sources/ALIGNMENTS.md`. Para n>4, (2) implica para λ≠±1 que Sx=αx+v con v∈E_{λ⁻¹}. Si v=0 para x≠0, entonces α²=−(n−1), de donde λ+λ⁻¹=4/n−2, racional estrictamente entre −2 y −1, imposible para un entero algebraico. En la forma bilineal compleja sin conjugación, E_λ se empareja no degeneradamente con E_{λ⁻¹} y es ortogonal a los demás autoespacios por la ortogonalidad de P. Se sigue que la forma alternante (y,x)↦yᵀSx sobre E_λ es no degenerada, y su dimensión es par.

Para cada l≥2 se toma una raíz primitiva de orden l si l es impar, y de orden 2l si l es par. En el primer caso su multiplicidad procede de los ciclos impares de longitud múltiplo de l. En el segundo procede de los ciclos de longitud múltiplo impar de l. En ambos casos una inducción descendente en l muestra que hay un número par de ciclos de cada longitud. No hay puntos fijos porque los colores son disjuntos. Si t es la valuación común, en particular 2^{t+1} divide a n.

## Búsquedas reproducibles

No se utilizan muestras aleatorias. Ejecútese desde esta carpeta

```sh
python3 signos.py 300000 5000 3 7 11 19 23 3d 3dd 7d 11d > signos.txt
python3 signos.py 300000 5000 3ddd 3dddd 3ddddd 3dddddd 7dd 7ddd 11dd > signos_mas.txt
python3 paley.py 2 300000 3 5 7 11 13 17 19 23 29 31 > paley_2.txt
```

En `signos.py` el nombre q representa la matriz de Paley de orden q+1 para un primo q≡3 mod 4, y cada d una duplicación B↦[[B,B],[−Bᵀ,Bᵀ]]. Para cada z se busca la permutación f_z con f_z(0)=z. Cada asignación impone a las otras filas un signo admisible en la columna, mediante (1). Después se buscan permutaciones sin intersecciones entre colores. Los testigos se verifican tanto por (1) como en la tabla levantada. En las matrices probadas se hallaron ejemplos para órdenes 4, 8, 12 y 16. Para `3ddd` y las siguientes duplicaciones probadas, no existe f₁ en la normalización de la búsqueda. Son resultados para estas matrices y este color base fijado. El fracaso no es una cota para todas las matrices de ese orden.

El script `paley.py` corresponde al criterio transitivo de `via_afirmativa.md`. Busca por separado un emparejamiento compatible máximo para la relación y−x perteneciente al subgrupo de potencias k-ésimas no nulas de F_p. La transitividad permite incluir (0,1). Se busca un clique en el grafo de compatibilidad de las demás aristas con poda por coloración voraz. Se indican con `M>=` las ejecuciones truncadas tras el límite de nodos y con `M=` las que completaron el árbol. Los testigos se verifican directamente. Para p=19 y p=23 aparecen emparejamientos de tamaño p−1, sin que estos valores prueben una tendencia.
