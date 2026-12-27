# L · Ronda 9 · Codex filas

## Alcance fijado antes de los ensayos

Para todo entero L suficientemente grande y toda elección de un residuo b(q) por cada primo L^(3/4)<q≤L^(99/100), ¿hay al menos L/8 puntos de [1,L] en la unión V? Un sí cierra L y, usando F en FixedUnion.lean, permite H2. Un no exige tamaños no acotados, retira L y no refuta el enunciado global de Erdős. El mapa de esta ronda deja L y F sin verificar al inicio. Revisados M1–M4 del registro completo, el enunciado de FixedUnion.lean, los antecedentes y las condiciones. Solo síntesis y ensayos pequeños hasta 23:53 UTC del 25 de diciembre de 2026 como máximo. Ninguna búsqueda de escala ni afirmación de revisión independiente.

## A. Rachas multiplicativas

1. **Barrera.** M2 y M3 permiten repartir masa y mover contactos. Cada racha de un carácter multiplicativo permite encajar clases completas sin cambiar un solo punto usando vueltas exactas en un ciclo primo.
2. **Puente.** Para L primo y h fijo de orden del carácter, bastan rachas de longitud ≈2L^(1−α) para cada uno de sus h valores, si log(α/(3/4))+1/h<1/8. Se reduce a una propiedad unidimensional del carácter, sin mencionar las clases ni la unión. Es una condición suficiente para un contraejemplo, no una necesidad.
3. **Prueba inmediata.** Construir rachas por enumeración en ciclos primos pequeños, barrer las clases de pasos elegibles y verificar contención y cardinales, con control y reducción artificial del límite superior en el mismo objeto.
4. **Escala.** Cuando h crece entre propuestas de orden fijo, el ínfimo admisible del exponente de longitud se aproxima a 1−(3/4)exp(1/8)≈0,15014. Considerar inicios próximos al borde del ciclo y redondeos a ambos lados de 2L/q. No se extrapolan rachas cortas a potencias fijas.
5. **Ganancia.** Una familia ilimitada de tales ciclos elimina L del mapa. Una obstrucción a rachas aisladamente no decide L.

## B. Retículos de productos en una vuelta modular

1. **Barrera.** M1 pierde el valor aritmético de la diferencia. Se usa el determinante múltiplo del primo auxiliar y la primalidad de las dos coordenadas. El multiplicador de la parte entera de la fase es del orden de L, fuera del error acotado de fases.md.
2. **Puente.** Probar densidad lineal para clases −P⌊θq⌋ (mod q), con P primo comparable a L y errores acotados en el índice de la parte entera. Se incluyen las construcciones A de orden acotado por división en grupos. Es una familia restringida. Se cuentan pares mediante un retículo para cada par de índices cortos y una criba sobre sus líneas.
3. **Prueba inmediata.** Comprobar la congruencia del producto, la parametrización por determinante y la unicidad racional en pares con vector corto. Inyectar un límite de determinante demasiado pequeño y restaurarlo.
4. **Escala.** Índices de tamaño hasta L^0,25 y vector corto excepcional de tamaño hasta L^0,28. Producto cruzado O(L^0,81) frente a P comparable a L. Ensayar fases nulas, próximas a racionales y sin denominador corto evidente. La prueba numérica solo valida las identidades finitas.
5. **Ganancia.** Restringir cualquier secuencia con densidad tendiendo a cero excluyendo masa positiva descrita por un número fijo de estas fases. La constante implícita de criba deja L abierto.

## C. Cofactor de una incidencia triple

1. **Barrera.** M1 conserva intersecciones abstractas y M4 limita centros ordinarios. Se fuerza un producto entero de altura acotada para cada triple y se criba lo que queda en una progresión corta.
2. **Puente.** Bajo q | d b(q)−a, con (a,d)=1 y altura de d x−a ≤ L^(9/4+ρ), un triple deja un cofactor m de tamaño ≤L^ρ. La masa de triples se acota distribuyendo una unidad de peso entre las tres incidencias según m y q. La gran criba actúa por separado en cada progresión de índice. Los centros racionales de altura acotada son un dominio estricto de la parametrización por el resto chino.
3. **Prueba inmediata.** Verificar en racionales el recubrimiento de ternas de exponentes, los casos de cofactor extremo, las identidades de masa y la mayoración integral con un margen racional. Subir el objetivo de densidad y restaurarlo sobre el mismo cálculo.
4. **Escala.** Para ρ≤0 no hay triples, para ρ cercano a 1/4 se pierde la longitud de criba. Probar ρ entre 0,10 y 0,15 y filas donde muchos factores del denominador son pequeños. El margen se decide por integración, no por una extrapolación de intervalos finitos.
5. **Ganancia.** Alcanzar L/8 para todas las clases de altura hasta L^(9/4+ρ) y deducir una condición necesaria cuantitativa sobre los residuos restantes. El CRT sin límite de altura sigue fuera.

## D. Predicción afín por bloques y ciclos que sobreviven al borrado

1. **Barrera.** M1 permite coincidencias sin el requisito de que en la posición t una etiqueta r divida H(t) con cofactor pequeño. M3 permite mover t. Se prueba una cota en la posición exacta mediante la criba del cofactor de C, pero sin suponer un centro común, ni siquiera dentro de una fila.
2. **Puente.** En cada bloque de M índices en progresión aritmética de una fila local de q o de una fila global de pq se pueden elegir coeficientes enteros arbitrarios a posteriori. Una incidencia es predicha si H(t)=±rm con otro primo incidente y 1≤m≤M^β. Una recta se juzga con la distribución elemental de números sin factores pequeños. Localmente la diferencia entre incidencias no predichas y |V| exige fallos simultáneos. Globalmente se compara el número de aristas supervivientes con el número total de etiquetas incidentes menos una por posición no vacía, lo que fuerza ciclos y núcleos de grado mínimo. Estos predictores constituyen una clase concreta de explicaciones de coincidencias, más restrictiva que elegir los testigos arbitrariamente.
3. **Prueba inmediata.** Verificar factorización y extracción del contenido en filas pequeñas, la poda para grafos finitos y las desigualdades de constantes por series racionales. Aumentar el margen que se exige por encima del que da el cálculo y restaurarlo.
4. **Escala.** M≥exp((log log L)^4) o la expresión con n. Los factores del contenido se cobran por separado. Se ensayan filas cortas, progresiones desplazadas, componentes no primitivas y fracciones β a ambos lados de los umbrales de núcleo.
5. **Ganancia.** Una violación de L exige un exceso de incidencias no predichas >0,00024 L. En el problema global se acotan de manera independiente los ciclos y los núcleos necesarios a 9/25. No se presupone que los datos arbitrarios tengan tales predictores.

## Comprobación reproducible

Los controles de verificar.py son pruebas de identidades locales y márgenes numéricos. El ensayo A comprueba el encaje en subfamilias de los ciclos de 41, 109, 1009 y 4051 elementos. En B se recorren los primos de la franja para 101, 257, 1009 y 4051, seis inicios y tres errores comunes por inicio, incluidos inicios repetidos si coinciden. En C se verifican 10626 cuádruplas de suma hasta 18 con tres enteros no negativos y el cuarto desde −2 y cuatro centros con triple plantado. En la calibración inicial L=101, d=1 excedía la altura de C. Se corrigió el ejemplo a L=110 manteniendo el triple de 37, 41 y 43. El caso inválido no cuenta como fallo del teorema. En D se prueba la extracción del contenido en seis formas sobre bloques de 3, 5, 11 y 21 puntos. La poda se comprueba por código en los 1024 grafos simples sobre cinco vértices. Estos barridos auxiliares carecen de repetición independiente y no son certificados de exclusión.

```sh
python3 verificar.py --self-test
python3 "$SWARM_TOOLS/packet_gate.py" run --script verificar.py --out gate0_receipt.json --timeout 10 --mem 2G
python3 "$SWARM_TOOLS/packet_gate.py" check --packet-dir . --require-constants
```

El registro autopruebas.log recoge las cinco salidas 10 deliberadas y los controles 0 correspondientes. El recibo incluye además los regímenes probados como metadatos de fuzz_checks. Al repetir el comando run se sobrescriben esos metadatos. Para reemitir el manifiesto tras modificar el verificador se usa python3 verificar.py --emit.

### Cotas vinculadas al cálculo racional

| Magnitud | Valor |
|---|---|
| Densidad garantizada en C | <!-- const:densidadC -->0.1251<!-- /const --> |
| Cota superior de triples en C | <!-- const:triplesC -->0.027348<!-- /const --> |
| Minorante de masa en C | <!-- const:masaC -->0.277631<!-- /const --> |
| Exceso más densidad en D local | <!-- const:localD -->0.12524<!-- /const --> |
| Minorante de la integral triangular | <!-- const:trianguloD -->0.097758<!-- /const --> |
| Rango de ciclos con β=8/25 | <!-- const:gradoD1_8 -->0.0007<!-- /const --> |
| Rango de ciclos con β=6/25 | <!-- const:gradoD1_6 -->0.022<!-- /const --> |
| Núcleo de grado 3 con β=6/25 | <!-- const:gradoD2_6 -->0.0007<!-- /const --> |
| Núcleo de grado 4 con β=1/8 | <!-- const:gradoD3_1 -->0.0066<!-- /const --> |
| Núcleo de grado 5 con β=1/20 | <!-- const:gradoD4_1 -->0.001<!-- /const --> |

## Reapertura matemática de C y D. Una sola criba para cofactores distintos

1. **Barrera.** M1 no usa residuos de las posiciones módulo divisores auxiliares. La primera prueba de D sumaba la criba para cada m y permitía que todos saturasen sus cotas a la vez. La nueva prueba usa las frecuencias reducidas comunes a los m. Aparece un término positivo entre m y mp que sobrevive a los promedios.
2. **Puente.** En un bloque, para los m hasta M^b con b<1/4 fijo, la desigualdad dual de gran criba sobre los testigos obliga a una segunda cota de masa ponderada por (1/2+b−log m/log M)^2. No depende de que el factor restante sea primo, solo de que no tenga factores hasta la raíz de la longitud del bloque. En C se combina con la masa total por primo y los pesos de las ternas sin ningún supuesto de predicción extra.
3. **Prueba inmediata.** Comparar la matriz de productos de sumas de Ramanujan con la convolución local por armónicos, comprobar el término principal diagonal y de razón potencia de primo, el residuo en ambos lados del corte y los márgenes de los dos teoremas. Introducir un fallo que suprima una interacción positiva y otro que suba el umbral certificado.
4. **Escala.** Al llegar b a 1/4 se pierde el control uniforme del error por (mn)^δ/z^δ. Se toma el límite exterior desde abajo. Los controles usan varios cortes y pendientes con muchos factores. La diagonal sola no aporta la mejora. No se presupone que muestras pequeñas reproduzcan el término principal.
5. **Ganancia.** Aumentar β en D desde 6/25 hasta al menos 7/25 y el exponente de altura de C por encima de 2,38. El objetivo L general queda separado de estas conclusiones.


## Registro de cambios de la segunda intervención

- T. El arbitraje de CRIBA.md refutó el truncamiento del signo de t con C=2 y m=1. Se usa el cociente logarítmico con signo, se amplió la malla de pesos a valores negativos y se verificaron los tres regímenes m<C, m=C y m>C.
- D. Al conservar I>0,097758, la fila de β=8/25 sube de 0,0006 n a 0,0007 n.
- [Criba simultánea](simultanea/prueba.md). La nueva restricción común a todos los cofactores mejora el exponente de altura de C hasta 12/5 y β de D local hasta 7/25 con margen. Cuenta con su propio control conjunto.py, manifiesto, autopruebas y recibo de ejecución en la misma subcarpeta. Queda pendiente su arbitraje.
