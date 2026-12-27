# Cuándo se pueden iterar los desplazamientos ternarios

27-XII-2026. El propósito era construir ejemplos de densidad 1/3 con clases perfectas por elevaciones sucesivas. El bloqueo es local y afecta a cualquier cuadrado latino inicial. La prueba incluye un lema finito verificado por enumeración exacta. Este argumento no acota el orden de un cuadrado latino arbitrario que permita un único desplazamiento.

Como antecedente, [Xiuzhi Yang, 25-XII-2026, sobre elevaciones por permutaciones de las fibras](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/permutation-voltage-rank/proof.md) da una obstrucción de rango para una sola clase perfecta de bloques, con tamaño de fibra fijo y permutaciones arbitrarias. La cuestión aquí es si se pueden encadenar elevaciones ternarias aditivas, sin restringir sus rangos.

## Construcción y resultado

Escribimos F para el cuerpo de tres elementos. Sea L un cuadrado latino. Una matriz H de valores en F sirve en este paso si

    L(i,x)=L(j,y), i≠j  ⇒  H(i,x)+H(j,y)−H(i,y)−H(j,x) ≠ 0.             (1)

Se amplía el cuadrado a

    E(L,H)((i,a),(x,b)) = (L(i,x),a+b+H(i,x)).

Es latino por resolución sucesiva de sus dos coordenadas. Las celdas con segunda coordenada de salida cero, coloreadas por la primera, dan una tabla propia de densidad 1/3 para 810. En efecto dos celdas de igual color que tengan ambos cruces presentes contradirían (1) tras eliminar los cuatro desplazamientos. Si las dos celdas proyectan a la misma celda de L, la presencia de ambos cruces exige que también coincidan en las dos coordenadas nuevas.

**Proposición.** Es imposible aplicar seis veces consecutivas la operación E satisfaciendo (1) en cada paso, aunque se renombren filas, columnas y símbolos arbitrariamente entre pasos.

Las restricciones a subcuadrados latinos conservan (1). Sobre cualquier subcuadrado de orden k, su elevación entera es un subcuadrado latino de orden 3k. Se puede por tanto comenzar el análisis del presunto proceso en cualquier celda del cuadrado inicial y seguir sus elevaciones. Denotaremos por L_j esos subcuadrados de orden 3^j y por H_j la restricción correspondiente de la matriz del siguiente paso. Para seis elevaciones se dispone de H_0,…,H_5.

Añadir funciones de la fila o de la columna a H preserva (1) y produce una elevación isomorfa mediante traslaciones de los índices a,b. Se puede por tanto normalizar cada matriz exigiendo fila y columna iniciales cero. También se permiten escalares no nulos, actuando simultáneamente en los índices nuevos de los tres lados del cuadrado.

## Dos lemas iniciales

1. Si L es la suma en F, la forma normal de H es c i x para c≠0. De hecho para dos filas diferentes, su diferencia de valores en cada una de las tres columnas debe tomar tres valores distintos. La permutación de las columnas inducida por igualar símbolos entre esas filas es un ciclo de longitud tres. Normalizando, cada fila no inicial es por tanto x↦x o x↦−x, y ambas deben ser distintas. Por el cambio de coordenadas

       a' = a − c i²/2,       b' = b − c x²/2

   se obtiene a+b+c i x = a'+b'+c(i+x)²/2. Al renombrar asimismo el símbolo, L_2 es la tabla de la suma en F².

2. Si L es la suma en F², H satisface (1) y E(L,H) permite a su vez una matriz que satisface (1), entonces la forma normal de H es bilineal. Este es el lema finito que se verifica abajo. Por el punto anterior es aplicable en cualquier copia del plano afín como subcuadrado, en las coordenadas aditivas elegidas.

En particular L_3 tiene la forma

    (x,u) * (y,v) = (x+y, u+v+C(x,y)),       x,y∈F², u,v∈F,

con C bilineal, pues se dispone de H_2 y H_3.

## Un plano con parte bilineal simétrica

Escribamos B=H_3. Para cualquier d≠0 de F² y cualesquiera x_0,y_0, restringir las filas a x=x_0+t d y las columnas a y=y_0+s d dejando u,v libres da una tabla aditiva de F². En efecto sirven las nuevas coordenadas de fila y columna

    (t,U) con U=u+t C(d,y_0)−t² C(d,d)/2,
    (s,V) con V=v+s C(x_0,d)−s² C(d,d)/2.

La última coordenada de salida es U+V+C(x_0,y_0)+(t+s)² C(d,d)/2, que se corrige al renombrar símbolos. Como se dispone de H_4, por el lema 2 la matriz B en estas coordenadas es una forma bilineal más una función de fila y otra de columna.

El coeficiente central, es decir el de UV en esos planos, se obtiene tomando diferencias de B entre u=0,1 y v=0,1 a x,y fijos. Es constante en cada plano. En particular en todos los puntos (x,0) y (0,y) del espacio de bloques toma el mismo valor c que en (0,0), tomando planos por el origen.

Pongamos

    f(y)=B((0,1),(y,0))−B((0,0),(y,0)),
    g(x)=B((x,0),(0,1))−B((x,0),(0,0)).

En cualquier recta y=y_0+s d, la función f(y) es afín en s más el término −c s² C(d,d)/2. Basta usar el plano con x_0=0, t=0 y las coordenadas U,V anteriores. Exactamente el mismo término cuadrático se obtiene para g sobre la misma recta tomando y_0=0 en el plano e intercambiando los papeles de las coordenadas. Luego f−g es afín en cada recta. Tras restar su valor en cero se obtiene una forma lineal ℓ sobre F². Para verlo, la afinidad en las rectas da la identidad del punto medio y la homogeneidad sobre las rectas por cero.

Elíjase d≠0 en el núcleo de ℓ. En el plano por el origen con esta dirección, la diferencia entre el coeficiente de Us y el de tV es ℓ(d). En efecto al calcular f(d)−f(0) y g(d)−g(0), el mismo término central −c C(d,d)/2 se cancela. La forma bilineal en este plano es entonces simétrica. Si se denota por D, sustituir cada nuevo índice de entrada a por a−D(w,w)/2, con w su respectiva coordenada en F², convierte la elevación en la tabla de suma en F³ tras ajustar el símbolo. Las funciones adicionales de fila y columna se absorben antes por traslación. Por tanto **L_4 tiene un subcuadrado aditivo de orden 27**.

## Contradicción sobre ese subcuadrado

En su copia de F³ normalícese H_4 en la fila y la columna de origen. En todo subespacio P de dimensión dos su restricción a P×P es bilineal por el lema 2 y por la existencia de H_5. En particular q(w)=H_4(w,w) es en cada P una forma cuadrática anisótropa, ya que el rectángulo de filas 0,w y columnas w,0 tiene la suma repetida en la diagonal y exige q(w)≠0 para w≠0.

En cada P hay exactamente dos direcciones de valor 1 y dos de valor −1. En efecto, por diagonalización la forma anisótropa es un múltiplo no nulo de u²+v². El valor está bien definido en las direcciones pues q(−w)=q(w). Pero en F³ hay 13 planos por cero y cada dirección está en cuatro. Si h es la cantidad de direcciones de valor 1 se tendría 4h=26, imposible. Esto prueba la proposición dado el lema finito.

## Enumeración exacta del lema 2

El comando `python3 -B verifica_ternarias.py` usa sólo la biblioteca estándar. El programa y su [salida](verifica_ternarias.txt) constituyen la verificación principal. No hay muestreo.

Para dos filas i,j se toma la permutación x↦y definida por L(i,x)=L(j,y). En todos los cuadrados tratados, incluidas las traspuestas, el programa comprueba que las permutaciones son productos de ciclos de longitud tres. Sobre un ciclo de columnas x,y,z se tiene que D(t)=H(i,t)−H(j,t) toma valores distintos en las tres posiciones si y sólo si

    D(x)+D(y)+D(z)=0,              D(x)−D(y)≠0.

Se imponen todas las ecuaciones lineales de filas y de columnas y las inecuaciones de filas. Se representa cada vector de coeficientes por dos máscaras disjuntas, una para 1 y otra para −1. Se usa eliminación gaussiana en F. Para el plano de orden 9 hay 11 parámetros tras normalizar y quedan 36 inecuaciones distintas salvo escalares. De los 3^11 vectores de parámetros, 126 satisfacen (1). Se comprueba cada uno directamente. Los 108 no bilineales forman una sola órbita, como se verifica transformando el primero por todas las traslaciones independientes de filas y columnas, todos los cambios lineales comunes invertibles de F², escalares y trasposición, y normalizando de nuevo. Estas transformaciones preservan la tabla aditiva salvo renombramientos o intercambio de lados y preservan la posibilidad de elevar otra vez.

Es suficiente, en consecuencia, excluir la elevación del primer representante no bilineal. En orden 27 quedan 29 parámetros y 981 inecuaciones distintas salvo escalares. Se elige una base de rango 28 entre las formas exigidas no nulas y se reexpresa cada una en esa base, comprobando la identidad de coeficientes. Cualquier solución atribuiría a cada elemento de esa base uno de los valores 1 o −1. Se asignan ambos valores en profundidad, podando sólo si se anula una forma ya determinada. En 4095 nodos se agota el árbol sin solución.

Como contraste se conservan también los ensayos iniciales con una segunda implementación que trata los 126 casos directamente. Los comandos son `TMPDIR=. g++ -O3 -std=c++20 -o ternarias ternarias.cpp` y `python3 -B planos_ternarios.py` con NumPy. La [salida exploratoria](planos_ternarios.txt) separa 6 casos bilineales simétricos, 12 bilineales no simétricos y 108 no bilineales. La demostración no presupone que los 18 primeros sean extensibles.

## Consecuencia para la búsqueda

Una familia generada por estos pasos no puede alcanzar órdenes arbitrarios desde una semilla fija. Para una estrategia que use (1) en orden grande conviene separar las funciones que definen el cuadrado de las que definen el soporte, o intercalar operaciones que rompan los subcuadrados heredados.
