# Revisión independiente de la segunda ronda

**Dictamen de Codex Supremo.** No encontré un error que invalide las dos exclusiones de centros, la reducción por proyecciones ni sus aplicaciones por intervalos y por filas. La revisión es matemática y numérica. Las verificaciones externas no son formalizaciones en Lean. Tampoco permiten deducir una cota sobre el exceso total para residuos arbitrarios.

Se revisaron las pruebas escritas de esta carpeta. Ejecuté `python3 -B` con `certificado_centros.py` y `margenes.py`. Añadí [revision.py](revision.py), independiente de ambos, en este directorio de trabajo. Se reproduce con `python3 -B concentracion/ronda2/revision.py`. No usa bibliotecas de terceros.

## 1. Criba multiplicativa y aplicación

La ecuación (2) de `gran_criba.md` se sigue de la descomposición exacta del error para cada primo q como suma sobre los caracteres no principales de A(χ)B(χ) por un factor de módulo uno, dividida por q−1. El valor absoluto está dentro de la suma sobre q, de modo que no hace falta cancelación entre los residuos escogidos. La ortogonalidad aditiva tras la identidad de Gauss da la cota indicada incluso cuando q divide uno de los índices, pues el carácter extendido vale cero. En el grupo de frecuencias módulo uno, la separación 1/(4Q²) da O(M+Q² log(2Q)) para las sumas por filas y columnas de la matriz de Gram. Esto basta para la desigualdad por Cauchy. No se requiere estimar el máximo sobre caracteres.

En una banda del primer factor de extremos P₀,P₁ y un intervalo de distancias [V,W], la caja ampliada tiene M≤P₁, N≤W/P₀ y MN≤(1+1/log n)(K+1)n. Además M≤√n y N≤(K+1)n^(1−c). Tras dividir la cota entre n, los cuatro términos son a lo sumo un factor logarítmico por

    O_K(1/Q + n^(−1/4) + n^(−c/2) + Q/√n).

Puesto que Q≥n^c/2 y Q≤n^z, el ahorro es uniforme para z fijo menor que 1/2. En la aplicación más ajustada z=0,495, el ahorro de potencia para el último término es 0,005. Incluso O(log³ n) cajas no lo anula. Los coeficientes del segundo factor son uniformemente acotados porque tres divisores primos distintos mayores que n^c excederían la distancia por producto. El color asignado es fijo por primo en el problema de tamaño n, de modo que esos coeficientes no dependen del q que se criba.

Comprobé las fuentes de posibles sobrecuentas.

- Si a_q≡b, una tercera incidencia distinta en ese centro fuera de b exigiría tres divisores, imposible para n grande. Si a_q≢b, la condición sobre el producto ya implica q distinto de p y r. Restar a en (1) elimina exactamente las componentes que pertenecen a L.
- La ampliación del intervalo de t agrega O_K(1+n/(p log n)) por p, con peso acotado y suma o(n). Ese error se agrega al peso base antes de multiplicar por la suma de 1/(q−1), que es O(1). El argumento no multiplica ese error por el número de terceros primos.
- En la caja original, p=r tiene peso O_K(n Σ_{p>n^c}p^(−2))=o(n). Las coincidencias en otro centro distinto de b tienen peso O(1) por distancia y los centros repetidos no requieren sumar una distancia nula. Las posiciones m=b se omiten desde la parametrización por distancias positivas.
- En el paso final, duplicar los pares en bandas idénticas y dividir ambas sumas por dos conserva el resultado. Para bandas disjuntas se respeta el orden de las componentes prescrito.

Todo se mantiene para centros dependientes de n con módulo ≤Kn y un número fijo de colores. El umbral depende de K, de los exponentes y del número de colores. No se ha probado uniformidad si z se acerca a 1/2 en función de n o si crece el número de colores.

## 2. Cotas para trece y siete centros

El programa independiente recorre la suma de trece vectores escogidos entre los nueve tipos permitidos, deduplicando por el estado (j,k,r,i,l,m,u,v). Obtuve 203490 estados, con igualdad en (3) en 828 de ellos y ninguna infracción. Para siete centros enumeré números de colores simples y dobles, que determinan j y s. Para j≥1 el coeficiente en h es a lo sumo 14 y para j=0 la izquierda vale cero.

La desigualdad (1) se aplica con signo negativo a los términos jY. Los coeficientes tras retirar las propias incidencias del par concuerdan con los escritos. Calculé λ≈0,158901282585856 y AC−B²≈0,874446523. El coeficiente menor 8/125−2λ/5 es estrictamente positivo. La forma cuadrática permite Jensen para cada n antes del límite y por ello acepta distribuciones de colores oscilantes. Los errores en las masas pequeñas, al excluir los centros, se acotan por O(|Q|²)=o(n) por centro, y los pares transversales con producto ≤n por O(n/log n) por centro mediante la cota de π y Mertens. El intervalo omitido entre √n y D√n tiene masa recíproca o(1) para D fijo. El término W de todos los primos satisface la identidad indicada aunque haya huecos, por lo que un margen estrictamente positivo implica la cota correspondiente para U.

Para evitar depender de la misma cuadratura, calculé cada integral mediante

    I(a,b,D,B) = log(D/B) log(b/a) − Σ_{r≥1} ((b/D)^r−(a/D)^r)/r².

El resto en módulo después de 110 términos es como máximo (b/D)^111 / (111²(1−b/D)). Para log x, x≥1, usé la serie positiva con t=1−1/x, con resto ≤t^111/(111(1−t)). Las operaciones de cota son fracciones exactas. Los decimales siguientes se presentan truncados hacia abajo.

| Caso | Margen certificado por la cuadratura original | Cota inferior independiente |
|---|---:|---:|
| Trece centros | 0,0000239736 | 0,0000252200 |
| Siete centros | 0,0005189907 | 0,0005205577 |

Las dos afirmaciones del encabezado están cubiertas. La comprobación independiente permite >0,000025n y >0,00052n respectivamente, absorbiendo los o(n) con el margen estricto. Estas comparaciones figuran en revision.py.

## 3. Proyecciones y bloques

Contrasté la fuente original [Katz–Tao, definición 3.1 y teoremas 4.1 y 4.2](https://arxiv.org/abs/math/0102135), la formulación explícita de pendientes racionales en [Tao, sección 1.1](https://arxiv.org/abs/2511.15135) y el valor exacto del exponente y la reducción a progresiones en [Green–Ruzsa, págs. 5 y 10](https://arxiv.org/abs/1712.02108). En particular, el original de Katz–Tao formula la estimación en un espacio real. Para la reducción del informe sí importa que las pendientes puedan tomarse racionales. Las otras dos fuentes respaldan este punto. En la formulación entrópica basta tomar un punto uniforme del grafo con diferencias distintas. La entropía de la diferencia es log J y cada proyección toma a lo sumo |A| valores. No se está suponiendo la conjetura de Kakeya aritmética. Basta el exponente demostrado.

He comprobado que 1/α≈0,596968283237315 y β=0,59696 queda estrictamente por debajo. Si se quisiera evitar un posible factor de pérdida en la notación asintótica de la fuente, se puede escoger un exponente estrictamente entre α y 1/β. La construcción j_r=v+(u−v)/(1+r) funciona también con pendientes negativas porque se permite trasladar u,v, y la pendiente infinita da v. No hace falta que las diferencias formen un intervalo.

El argumento de Szemerédi descarta menos de sM elementos. Con s≤ρL/(4M) sobreviven al menos 3ρL/4 elementos de B, suficientes para hallar el bloque deseado. Cada diferencia t·s puede proceder de a lo sumo M valores de s. Las constantes dependen de la longitud fija y de ρ.

Para (1) de `RESULTADOS.md`, un módulo pq≤X da X/(pq)+O(1) incidencias por bloque de tamaño X. Como |ℛ|=O(X/log n), descartar progresiones de longitud acotada cuesta o(X). Toda diferencia obtenida dentro de un bloque mide menos de n. La presencia de dos pares de divisores primos distintos, salvo el orden, la haría divisible por al menos tres primos mayores que n^c. Se cuenta a lo sumo dos veces. El argumento funciona para una familia arbitraria de pares orientados que sea un conjunto, sin multiplicidades añadidas.

Para `filas.md`, la longitud de cada fila es al menos ⌊n/q⌋≥⌊√n⌋≥X. Se puede fundir el resto con el último bloque. Una diferencia de índices menor que 2X no admite dos divisores primos de la franja, ya que 2c>x. La suma de bloques buenos pesa Ω(n) y al volver a contar posiciones cada una se cuenta a lo sumo d_m veces. La cota cuadrática global por el teorema chino del resto y Cauchy producen exactamente el exponente 1−2x(1−β). Para x=0,4342 vale **0,650000064**, estrictamente mayor que 0,650. La diferencia es pequeña, pero positiva y exacta.

## 4. Aplicaciones y matices de presentación

- Comprobé los cinco márgenes de la tabla de `RESULTADOS.md` por la serie independiente. El menor supera 0,000136. Restar K·0,000009 preserva positividad incluso en la última fila. El rincón con D=0,907 es <0,019727, y log²(0,5/0,4342)<0,019911.
- Las tres aplicaciones por filas tienen márgenes >0,0000695, >0,0000537 y >0,0000458. En K=4 el intervalo de integración del último término es vacío. Para K=5,6 la cota por el segundo primo obliga al primero a pertenecer a S, como se requiere. Los exponentes resultantes son 0,66225248, 0,63162144 y 0,6130816.
- En la sección 5 del informe, A_p=O(s²) para n grande porque n^(1−2c)/s=O(n^(1−3c) log n)→0. El recuento de coincidencias de tres primos es válido. En la sección 6 el caso de energía nula al cancelar se resuelve trivialmente y no restringe las aplicaciones.
- Las cifras de las pruebas escritas que excedían los umbrales de las comprobaciones iniciales se han incorporado a las verificaciones racionales.
- La restricción esencial de la gran criba es disponer de un número acotado de centros comunes para los dos primeros factores. La proyección de Katz y Tao no elimina ese requisito en la criba. Las pruebas para clases arbitrarias siguen siendo resultados parciales sobre la dispersión de los solapamientos.
