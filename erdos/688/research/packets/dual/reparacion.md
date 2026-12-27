# Del plan marcado a certificados racionales y a coberturas

Esta nota completa los pasos ausentes al final de [umbral_sexto](umbral_sexto.md) bajo la lectura y < p ≤ n. La [revisión](revision.md) explica qué se comprobó. Las primeras tres secciones tratan solo el problema continuo. La última invoca los resultados aritméticos de [transferencia](../../../concentracion/ronda3/transferencia.md).

## 1. Escala y reserva

Sea 0 < κ < K < K₆ y c=κ/K. El plan marcado de §2, promediado con su reflejo, tiene masa de activos 5/6 y masa de marcas K+5/6. Descartamos las familias de cero o una marca. La suma de masa por beneficio ℓ−1 de las restantes, con ℓ el número de marcas, es al menos K, pues las descartadas tenían beneficio no positivo. Escalamos sus masas por c y reservamos una fracción 1−c de los activos t en (1/6,1/2] para mantener el centro. Así, en las coordenadas normalizadas t,u de §3, las capacidades de proyección son

* c por dt para activos retirados en (1/6,1/2], y 1 para los libres en (1/2,1].
* c por signo y por primo subyacente para cada tipo A en (1/6,1/2] y B en (1/6,1/4].
* κ|R_d|/30 por signo en la forma normalizada para un liso de divisor d. El dominio es (0,1/(2c_j)], con c_j=1 para d impar y 2 para d par.

Se suman las cargas de **todos** los papeles de cada capacidad. El beneficio escalado es al menos κ. Vamos a permitir una pérdida η < (1−c)/2. Si el plan resultante tiene masa H de aristas y beneficio G ≥ κ−η, cubre H+G en marcas. Queda demanda
$$
 D=κ+5c/6-H-G
$$
y queda masa de activos disponibles para uso individual
$$
 P=c/3+1/2-H,\qquad P-D=(1-c)/2+G-κ>0.
$$
Aquí se incluyen los retirados que no participan en arista. La función de las familias de una sola marca puede por tanto dejarse al relleno individual.

## 2. Aproximación interior de medidas arbitrarias

Para cada familia se toma su medida en (t,u). Solo importan las posiciones marcadas. Se puede reducir la cadena a los índices entre la primera y la última marca, trasladando la fase. Las posiciones intermedias no marcadas pertenecen al intervalo por convexidad. La positividad de las formas, los signos, la franja del activo y cada intervalo de marca se expresan mediante desigualdades lineales estrictas salvo sus fronteras. Cada igualdad de frontera tiene masa cero porque corresponde al activo o a una forma marcada con proyección absolutamente continua. Se restringe a compactos interiores con pérdida arbitrariamente pequeña. No se suprimen en este paso las coincidencias de dos etiquetas primas, que podrían sostener toda la medida de una familia.

Convolucionamos cada medida con un núcleo continuo no negativo de masa uno y soporte de radio ε suficientemente pequeño. Cada proyección de un papel v tenía densidad g_v en L¹, al estar dominada por la capacidad de su tipo. Tras convolución tiene densidad g_v convolucionada con la imagen del núcleo por v. La distancia en L¹ entre estas dos densidades tiende a cero por continuidad de las traslaciones en L¹. No se necesita que coincidan los núcleos proyectados. Para cada tipo i, la suma h_i de densidades resultantes es continua, de soporte compacto en el interior de su intervalo y cumple
$$
 \int(h_i-C_i)_+=o(1),
$$
con C_i su capacidad constante positiva. Esto se sigue sumando el número finito de errores en L¹, con extensión por cero fuera de los intervalos.

Definimos θ_i(z)=C_i/max(C_i,h_i(z)). Multiplicamos la densidad de cada familia en el plano por el mínimo de θ_i(v(t,u)) sobre sus papeles, incluido el activo. Cada suma proyectada pasa a estar acotada por θ_i h_i ≤ C_i. La masa perdida es a lo sumo
$$
 \sum_i\int(1-θ_i)h_i = \sum_i\int(h_i-C_i)_+,
$$
porque uno menos el mínimo es a lo sumo la suma de las pérdidas por papel. El beneficio perdido es a lo sumo cinco veces esa masa. Las nuevas densidades siguen siendo continuas de soporte compacto interior. Se aproximan por debajo por funciones escalonadas de alturas racionales no negativas en rectángulos racionales interiores disjuntos por familia, con pérdida arbitrariamente pequeña. Se usan rectángulos semiabiertos para evitar ambigüedades en los bordes. Las cotas de proyección son válidas casi en todas partes, y para el uso aritmético se pueden descartar las líneas de frontera que ocasionen excepciones, con O(n) puntos enteros por línea. Se puede, equivalentemente, tomar todos los rectángulos abiertos. Se conserva para cada familia el reparto uniforme en las unidades de §3 del original, que solo se necesita al realizarla en enteros.

## 3. Certificados inferiores de K₆ sin transferencia

Para κ racional positivo se enumeran c racionales en (0,1) y listas finitas de familias de dos a seis marcas de los tipos descritos, con rectángulos y pesos racionales. Se comprueban las desigualdades interiores, las capacidades anteriores y
$$
 (1-c)/2+G-κ>0 .
$$
La proyección de un rectángulo por una forma lineal no nula tiene densidad afín por tramos con quiebres entre las imágenes de sus vértices. Esto resulta al integrar en la segunda coordenada de una transformación unimodular que empiece por la forma. En particular los valores laterales y los cortes son racionales, y la prueba de capacidad se reduce a comparaciones exactas en esos puntos. Para cada κ racional menor que K₆ se puede escoger K racional intermedio, y las secciones anteriores suministran tal lista.

Para comprobar que cualquier lista aceptada da κ ≤ K₆ se reconstruye un plan continuo completo. En las cadenas de los rectángulos se olvida la división por c_j y se conserva la fase y el orden de los sitios. Para t en (1/6,1/2] se añade masa (1−c)dt de cadenas centradas con índices desde −m hasta m, m=⌊1/(2t)⌋, fase inicial −m módulo 60 y origen −mt. Se marcan los índices no nulos, que dan exactamente la parte 1−c de A y B. Las proyecciones marcadas de los rectángulos más estas cadenas no exceden la demanda de cada tipo. En particular, para los lisos el cambio de variable multiplica la densidad permitida en la forma por 1/c_j, que da la densidad por signo κ·#{r módulo 60 con mcd(r,60)=d}/60.

Resta la medida de demanda no negativa de masa D y la de activos de masa P>D. Para cada activo sobrante tomamos la misma distribución de una posición, igual a la demanda residual dividida por P, completada con probabilidad 1−D/P de un sitio no marcado. Se elige un residuo cualquiera con el divisor pedido y un origen de la magnitud solicitada. Esto es admisible para k=1 a cualquier paso. El plan completo tiene marginal dt y cubre la demanda. Al integrar cualquier peso continuo no negativo resulta κA+B ≤ ∫M, de modo que κ ≤ K₆.

Por arriba se enumeran pesos continuos afines por tramos con nudos y valores racionales no negativos, A>0. Son densos en norma uniforme y el funcional M cambia a lo sumo seis veces el cambio uniforme. Se puede integrar exactamente por subdivisión en pasos donde dos nudos con signo pueden coexistir en una progresión, incluyendo 0 y ambos extremos entre los nudos. Solo hay finitas diferencias de nudos divididas por índices de 1 a 5 y los cortes de longitud. En cada intervalo se integra una envolvente de rectas racionales, como en [dual](dual.md). Por abajo se puede iniciar en 0, admisible por las cadenas centradas que cubren A y B. Intercalando ambas enumeraciones y conservando los mejores extremos, el intervalo converge a K₆. Esto basta para calcularlo a cualquier tolerancia positiva, sin tasa eficiente.

## 4. Uso aritmético de la reserva

Para κ real en (0,K₆) se trabaja directamente con las secciones 1–2. Las masas y rectángulos quedan fijados antes de tender n a infinito. Se retira independientemente cada primo q en (n/6,n/2] con probabilidad c, y se mantiene el centro para los demás de esa franja y para los de (y,n/6]. Los retirados dan obligaciones ±q y, si q ≤ n/4, ±2q. Los lisos se particionan por signo y divisor con 60. Su vértice se identifica por el tipo y la forma normalizada f, que da distancia f o 2f. Los tipos con distinto multiplicador identifican vértices diferentes aunque coincida f.

Se aplican la identidad (1) y la construcción de emparejamientos de transferencia §§1–6, con M=30 y entre tres y siete formas. La comprobación de sus requisitos de residuos, coordenadas y determinantes figura en [revisión](revision.md). Dentro de una realización entera, las posiciones marcadas son distintas y las diferencias entre desplazamientos son múltiplos del primo activo. No hace falta que el sitio intermedio sea una obligación. Una coincidencia de dos etiquetas que deban retirarse impone una ecuación lineal no nula por independencia de formas. Se quitan esas realizaciones **después** del engrosamiento. Hay O(n) por pareja y el coste con los pesos de transferencia es O(n log⁶ n)=o(n²/log n). Cada papel retirable tiene capacidad c en el primo de origen, de modo que la división de pesos por las probabilidades exigidas por la arista se aplica como en §6. La máscara del grado liso puede leerse en la forma normalizada f, ya que el multiplicador y el signo pertenecen a la etiqueta. El codegrado es acotado pues dos papeles fijan las coordenadas.

En el promedio de colores de §6 se asigna a toda arista original el beneficio ℓ−1, y cero a las añadidas para regularizar. Se obtiene un emparejamiento con beneficio al menos (G−o(1))n/L. En unidades de n/L, la demanda antes del emparejamiento es κ+5c/6+o(1), los activos disponibles c/3+1/2+o(1). El uso de una arista reduce la primera cantidad en ℓ sitios y la segunda en un primo, es decir, mejora el saldo en ℓ−1 unidades discretas. El saldo final es al menos (1−c)/2+G−κ−o(1)>0. Como cada primo retirado sin arista puede elegir cualquier clase, al igual que los mayores que n/2, se asigna uno por cada obligación restante. El centro sigue cubierto y la eventual obligación ficticia de borde solo cuesta O(1).

Este paso depende de las estimaciones analíticas y del redondeo de transferencia. La prueba finita del dual y la convergencia de las dos enumeraciones continuas son independientes de esos resultados.
