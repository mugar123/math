# B-250 · Mismas clases al comparar cortes

Acepto los cinco teoremas del [informe](informe.md) con la [revisión independiente de Codex](../../reviews/lectura_descenso/informe.md). El [recuento de primos](../../../SieveSliceCount.lean) combina B-246 y B-247 sin hipótesis residuales. El [coste de la franja](../../../SieveSlice.lean) satisface la definición de [Pass.Cost](../../../PassWindow.lean) para todo natural $n$. Si $L=\log n\ge40$, $d\le1$, $v>0$, $vL\le1/8$ y $n^{1/5}\le n^d vL$,
$$
 g(d,a)\le g(d-v,a)+640nv
$$
para toda asignación $a$. Las clases antiguas permanecen fijas. En una aplicación a un corte menor toma uno la asignación del corte menor y la restringe. El primo $n^d$, si lo hay, se añade al bajar.

El [control](../../reviews/lectura_descenso/control.py) recorrió 105822 cambios en 914 elecciones, incluidos 19514 con franja vacía y 33822 con solapamientos. Se reprodujo el contraejemplo a redondear hacia abajo con $n=2^{61}-1$, que pierde el propio $n$ y hace fallar el mutante con el código 10 en modo normal y optimizado. El informe del lector da además una prueba de que no se puede suprimir la exigencia de una misma elección.
