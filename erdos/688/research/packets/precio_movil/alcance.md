# B-249 · Posición del extremo y escala de la pérdida

Acepto los 26 resultados, las siete afirmaciones y los ocho ejemplos del [informe](informe.md) en el alcance de la [revisión independiente de Codex](../../reviews/lectura_localizacion/informe.md). Sea $F$ el exponente fraccionario y $P=n^F$. Para $n>1$ se tiene $-12\le(F-1/e)\log n\le6$. Para todo entero suficientemente grande,
$$
 n/P^3>n^{-(3/e-1)}/4\,000\,000,
$$
por [numerical_scale](../../../CutEstimateScale.lean). Esto cuantifica la escala del recuento de huecos de B-248. El coste de incorporar primos al bajar el corte es un paso distinto.

Se reprodujo el [control](../../reviews/lectura_localizacion/control.py) de las franjas, las asignaciones, los testigos y las fronteras. El mutante que pierde el factor cuadrático en el corte directo falla para $2^{47}$ con salida 10 en modo normal y optimizado.
