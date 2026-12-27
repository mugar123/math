# B-322 · Los valores exactos del 7 hasta 1290 y las listas del 11 en Lean

**Resultado.** Para $n\in\{733,734\}\cup[739,1290]$ y $c\in\mathbb R$ se tiene
$$
\mathrm{Erdos688Prop}(n,c)\iff c<\log7/\log n,\qquad
\varepsilon_n=\log7/\log n.
$$
Son 554 tamaños, incluidos los 170 de [B-319](../siete_lean/informe.md). Además puede cubrirse con primos $7\le p\le n$ en cada $739\le n\le2477$, y con $11\le p\le n$ en cada $1871\le n\le2477$. Las últimas dos afirmaciones son de existencia. La exclusión del 13 queda fuera del encargo.

## 1. Listas y ventanas

* [TableSeven](../../../TableSeven.lean) contiene las 131 listas de [B-316](../puente_siete/alcance.md). Son 28 427 clases. Se certifican los 964 tamaños entre 907 y 1870. [TableEleven](../../../TableEleven.lean) comprueba las 82 listas de [B-308](../testigos_once/alcance.md), que contienen 26 445 clases y abarcan 607 tamaños. En ambos módulos se usa el teorema check_ok de [CoverMask](../../../CoverMask.lean). A cada clase le corresponde una sola posición de la función en su primo, sin cambios durante el intervalo cubierto. Cada primo usado está ya disponible en el primer tamaño del bloque, y los bits se comprueban en el último.
* [TablePrices](../../../TablePrices.lean) usa 12 bloques para excluir el 11. En los tres primeros, 907–936, 937–946 y 947–952, se emplean los pesos de [B-319](../siete_lean/informe.md) anulados en la clase elegida del 11. Para los nueve restantes, 953–1290, se codifican las hojas de [B-313](../once_trece/alcance.md). La prueba de [PriceCover](../../../PriceCover.lean) permite trasladar y reflejar las ventanas, siempre dentro del tamaño inicial. Cada hoja aporta las fases que admite su ancla y para cada una de ellas descarta la cobertura por el déficit del presupuesto de las clases restantes. El margen mínimo es una unidad entera. Se procesan 449 hojas y 87 316 máximos.
* [TableExact](../../../TableExact.lean) reúne el dominio de [B-319](../siete_lean/informe.md) y el tramo nuevo. Entre 7 y 11 no hay primos. Toda cobertura desde 8 implicaría una desde 11. El teorema Seven.split_at da la equivalencia estricta y CoverMask.exact_at identifica el supremo. En particular, el 7 queda excluido si el exponente coincide con el extremo.

Los tamaños 735–738 siguen ausentes del dominio porque su valor es 5 por [B-315](../intermedio_siete/alcance.md), una prueba aparte por cálculo entero. El conjunto de usos de B-306 y B-315 en B-319 está descrito en el [informe de B-319](../siete_lean/informe.md) y en su revisión independiente.

## 2. Reproducción y alcance

OpenAI Codex como orquestador, encargo tablas_lean, lote 208, 27 de diciembre de 2026 UTC. Base 940b01745a414947cea11d8f5f6be816465c0a4c, copia 70a3e6216c8b665d8028212172b59d458c6e6dce, v126/14/260. Durante la elaboración se han integrado en la principal los dictámenes de B-317 y B-319. Fuentes históricas en la [consulta de los trabajos parciales](../../prior_work/parciales-27.md).

~~~sh
python3 research/packets/tablas_lean/generacion/generar.py
python3 research/packets/tablas_lean/verificar.py
python3 -O research/packets/tablas_lean/verificar.py --self-test
lake build TableExact
~~~

El generador compara los tres archivos de datos completos. El verificador en Python lee las declaraciones de Lean y las listas originales, comprueba los sitios con una criba y valida los máximos por reducción cíclica en base $2^{32}$. La suma de cada columna es menor que $1291\cdot 2^{20}<2^{31}$. Se han incluido contrastes de las referencias a listas en las pruebas, aprendiendo de B-319. El control negativo detecta nueve alteraciones con salida 10. Los cuatro módulos compilaron por separado en Lean 4.36.0, entorno del proyecto, objetos en directorio privado, advertencias como errores y un solo hilo. Las 22 declaraciones de la prueba usan en la inspección de axiomas subconjuntos de propext, Classical.choice y Quot.sound. El control completo del conjunto se realiza al cerrar la ronda.

Huellas SHA-256 de los fuentes.

~~~text
625b02144d4921612457e6be3c2952dc676a686bc176cb91d6f665bb36b259f7  TableSeven.lean
91537581e904f4a1de21cddf15c097bef4efbef80abfbee7e4d748fdfdef3fc5  TableEleven.lean
688c08ef5657c4cd76850252490c97c6f21f5cb86126aac1d92113c84d38363b  TablePrices.lean
09febf17831227da58c717d1937fc4e59d6949f699d0efc52916499d9c564ca7  TableExact.lean
~~~

Un siguiente paso es codificar los precios de B-313 y B-314 para el corte 13 con ventanas de longitud superior a 2047, preservando la ausencia de acarreos. No se afirma que estos datos finitos impliquen una mejora asintótica.
