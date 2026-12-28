# B-340 · Lo que debe ocurrir si falla la hipótesis del cubo

Sea $M=N^3$ con $N=2^j$. Se elige una clase módulo cada primo $N^2<q\le M$. Si para algún $\eta>0$ fijo y una sucesión $j\to\infty$ la unión en $[1,M]$ ocupa como máximo $(1/7-\eta)M$ enteros, entonces, para $j$ grande de esa sucesión,

* ya en $M^{2/3}<q\le M^{4/5}$ se pueden escoger más de $0{,}0024665 M$ ciclos de ocho primos distintos, disjuntos en incidencias. Una incidencia es un sitio junto con la etiqueta del primo que lo cubre. Cada paso es un múltiplo no nulo del primo correspondiente con coeficiente de módulo $<M^{1/5-\eta/32}$.
* Los ciclos proceden de grupos de $\lfloor M^{\eta/32}\rfloor$ caminos con extremos comunes. Solo se cobran parejas disjuntas de caminos. Las otras parejas dan relaciones adicionales, sin contarlas una segunda vez para la cuota.

En otra franja, $M^{0{,}583}<q\le M^{0{,}590}$, una unión de tamaño $o(M)$ exige pasos alternos de coeficiente $\pm1$ en ciclos de cuatro u ocho primos que usan casi todas las incidencias. Con todas las ternas dirigidas de los dos sentidos antes del recorte, las clases de $O(M^{0{,}18})$ primos determinan las de una familia de masa recíproca $\log(590/583)-o(1)$. Esta segunda hipótesis es distinta de la de los cubos.

El [dictamen independiente](../../reviews/lectura_ciclos340/informe.md) es favorable como prueba escrita a (1)–(11) y a la implicación condicional de §6.3 del [informe](informe.md) en la versión `adb6fa2b2c6dbe8a434ded421e9940ceaf30c7fc`. Su §2.3 separa una variante con exponente fijo. **Falta excluir aritméticamente** estas configuraciones simultáneas. La existencia de muchos ciclos aislados es compatible incluso con clases aleatorias. Sigue abierta la premisa de [B-336](../umbral_filas/alcance.md) y se mantiene la cota general $1/e$.
