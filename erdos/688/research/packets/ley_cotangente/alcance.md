# B-285 · Cuánto cuestan los polos repetidos y qué se ve entre enteros

27 de diciembre de 2026 UTC. Tras la [revisión independiente de Codex](../../reviews/lectura_cotangente/informe.md), se admite como prueba escrita el [informe de autor](informe.md), (1)–(32) en los dominios allí indicados y con las precisiones que siguen. Se repitieron los [cálculos de autor](verificar.py) y [de revisión](../../reviews/lectura_cotangente/control.py) con y sin optimización en los modos ordinario y adversario.

Sean $X_p$ las indicadoras de una clase por período, $D=\sum_p X_p$, $w=n^{-1}\sum_{j=1}^n(D(j)-1)_+$. La matriz
$$
      R_{pq}=\frac1n\sum_{j:D(j)>0}\frac{X_p(j)X_q(j)}{D(j)}
$$
suma $w$ fuera de la diagonal. En (10) se aproxima por una matriz evaluada entre los polos de una suma de cotangentes más un término de rango uno. En (17) se emplean cosecantes con fase y en (20) la imparidad de los períodos permite que los signos coincidan en cada cruce. Para el corte completo de primos con $c_n\to1/e$ los errores totales son $O(\log\log n/\log n)$ para la primera aproximación y $O(1/\log n)$ para la segunda con fases separadas de los extremos. Se admiten niveles distintos por pareja. En (29) separar ligeramente los centros reales en un cruce de grado $d$ produce un cambio de traza de $(d-1)/n$, aunque el cambio en las fases se haga arbitrariamente pequeño.

Si se cubren todos los enteros, se puede añadir la columna de período uno en (25) **sin cambiar el denominador**. En (23) se exige energía pequeña de las sumas parciales de frecuencias de las clases, en los puntos de un mismo nivel. En (30) se puede excluir un conjunto común de $o(n)$ celdas y evaluar en cualquier punto del rectángulo de cada una de las demás, incluso en los enteros. El corte de frecuencia se escoge una vez para cada suma, antes de elegir los puntos de las celdas. La condición es de la lista completa de primos.

* En la extensión a centros reales sin polos en los extremos, la cuenta de raíces de §2.3 se cambia de $n+2$ a $ns+m+2$, con $m$ etiquetas y $s$ la suma de recíprocos de sus períodos. Es suficiente para el promedio en los niveles en (10) y (17).
* En §6.4 la exactitud periódica de (20) concierne únicamente a las entradas con signos de la primera línea, $t=u=1/2$. El ejemplo de período tres del §5 del dictamen muestra por qué se mantiene el término de error para el supremo libre de la segunda línea.

La construcción de colores y períodos repetidos no es una elección de una clase por primo. El anexo A del dictamen, con un converso propuesto y un examen de los cortes próximos, es una aportación aparte pendiente de revisión. Faltaría demostrar una discrepancia fija bajo las restricciones aritméticas del problema. No se mejora $1/e$ ni se añade formalización en Lean.
