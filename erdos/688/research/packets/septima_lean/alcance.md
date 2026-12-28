# B-341 · La condición exacta que bastaría para 0,35999

Sea $N=2^j$. Se elige una clase por primo $N^2<q\le N^3$. La [hipótesis `Cubes`](../../../SeventhCubes.lean) exige que, para **cada** $d<1/7$, a partir de algún $j_0(d)$ **todas** las elecciones de clases ocupen al menos $d N^3$ enteros de $[1,N^3]$. Un sitio con varios aciertos se cuenta solo una vez. La hipótesis sigue abierta.

El [informe](informe.md) desarrolla [B-336](../umbral_filas/alcance.md). Lean verifica tres consecuencias de `Cubes` en [SeventhResult](../../../SeventhResult.lean).

* `holes` da más de $6n/10^6$ huecos para cualquier elección en $n^{35999/100000}<p\le n$ si $n$ es suficientemente grande.
* `exclude` descarta la cobertura a ese corte eventualmente.
* `limit` concluye $\limsup\varepsilon_n\le 35999/100000$ sin requerir que se alcance el supremo finito.

El cálculo de los logaritmos deja $6{,}26$ huecos por millón después de redondear las cotas. El enunciado público retiene seis. La [cota analítica](../../../SeventhTail.lean) usa una suma telescópica con pesos $\log p/p$ y no depende de la hipótesis. Sí la requiere su conversión en pérdida real mediante las filas.

La [lectura previa](../../statement_checks/lectura30/lectura.md) de las definiciones y firmas coincide con el [dictamen independiente](../../reviews/lectura_cubo341/informe.md) favorable a las 18 declaraciones y la interpretación de la prueba en la fuente `965558db4f062a0f6a1bb066fc70e7495b94293a`. Se conservan las [huellas del cierre local de 157 módulos y de las comprobaciones](../../statement_checks/lectura30/revision.sha256). Los [siete módulos añadidos](../../lean/7-condicional.log) se recompilaron con los avisos como errores y cada uno fue reproducido por el núcleo. El [control de contraste](../../reviews/lectura_cubo341/control.py) detecta, entre otros fallos, el uso del propio primo como socio. **La cota general incondicional sigue en $1/e$.**
