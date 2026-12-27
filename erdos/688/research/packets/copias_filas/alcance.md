# B-253 · Una prueba por copias de las filas

El 27 de diciembre de 2026 acepto (1)–(9) y la aplicación escrita de §7 del [informe](informe.md) con las precisiones del [dictamen independiente de Codex](../../reviews/lectura_copias/informe.md). Para $P\ge2$, $1\le n<P^3$, una familia de $s$ primos en $(P,2P]$, una sola clase por primo y grado $x_i$ en cada entero $1\le i\le n$, con $K=\lceil n/P^2\rceil$, se obtiene
$$
 \sum_{i=1}^n x_i(x_i-1)\min((x_i-2)_+,2K)\le24s^2\sqrt{sK}.
$$
Si $s\le K^2$, también queda acotada por el mismo máximo la suma de las ternas ordenadas en los sitios con $x_i^2\le4s$. La prueba permite usar **toda** la banda diádica que exige [Edge.from_triples](../../../EdgeTrim.lean), con $P=n^F$ y $F$ el óptimo fraccionario. La sustitución da $F-\varepsilon_n>10^{-19}n^{-(3/e-1)/2}/\sqrt{\log n}$ para $n$ suficientemente grande. Es una nueva demostración de la escala ya obtenida con mejores constantes en [B-228](../brecha_entera/alcance.md) y [B-241](../curvatura/alcance.md). La prueba finita y su sustitución siguen fuera de Lean.

Se retienen dos precisiones.

* En la línea 28 del informe se garantizan bloques de $K$ traslaciones para los factores del **máximo común divisor** que dependen de la segunda coordenada. Puede haber otros factores aislados en el polinomio auxiliar. La prueba del §4 usa la afirmación restringida. El §3 del dictamen distingue ambas posibilidades con tres relaciones sobre una fila real.
* En el registro de los ensayos, 50.270 es el número de copias de marcas con índice negativo. Se reparten entre 10.473 copias de fila. Los 267 ensayos de ese grupo usan 241 configuraciones distintas. El [control de autor](verificar.py) y el [control independiente](../../reviews/lectura_copias/control.py) pasaron en modo normal y optimizado. Ambos detectaron sus respectivas mutaciones con código 10.

El requisito $L\ge n$ en la interfaz implica $V\le(s/P)^3/(2\cdot10^{13})=O((\log n)^{-3})$ incluso si se llega a anular el término de ternas. Esa vía aislada no puede bajar el límite $1/e$. El anexo A del dictamen ofrece una construcción de **conjuntos abstractos** que reproduce en muchos bloques los tamaños de las clases y los cruces de dos franjas reales, con ternas únicas y exceso sublineal. Su verificación matemática es una tarea separada. No se usa en la aceptación del resultado anterior.
