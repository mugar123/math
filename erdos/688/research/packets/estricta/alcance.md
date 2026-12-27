# B-123 · La forma del umbral aleatorio

La [revisión entre familias](../../reviews/curvaborde/informe.md) del [argumento escrito](informe.md) concluye sin objeción, admitiendo el umbral y la [fórmula dual del problema de muestras](../transicion/alcance.md).

Para $0\le d<r\le1/2$ se tiene $b(d)-b(r)\ge(1+1/240)(r-d)$. El enunciado cuantitativo con $V$ sigue valiendo para $0\le d<r\le1$. En el extremo $d=0$ se toma el límite de valores con $d$ fijo positivo. No se puede deducir de la sola continuidad un teorema para cualquier sucesión $d=d_n$ que tienda a cero.

La prueba de concavidad mezcla candidatos admisibles de la optimización sobre $F$ para un único peso $w$. El certificado del extremo superior tiene un margen de unas cinco millonésimas. Se conserva el [verificador racional](verificar.py), además de las comprobaciones adicionales de las [fórmulas](../../reviews/curvaborde/comprobacion_formulas.py) y de [la desigualdad (5)](../../reviews/curvaborde/comprobacion_cota5.py). Cambiar cualquier parámetro exige recalcular ese margen.

No se deduce un resultado para las posiciones sin cubrir por los demás primos del #688. La distribución de una lista de huecos arbitraria puede ser muy distinta de la de una muestra de Bernoulli.
