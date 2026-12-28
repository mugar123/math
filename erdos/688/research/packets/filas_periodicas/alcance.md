# B-338 · Qué tamaño necesita un patrón periódico que contenga la unión

Sean $M=N^3$ y $U$ la unión en $[1,M]$ de una clase por primo $N^2<p\le N^3$. Para $H$ entero positivo, un patrón de periodo $H$ consiste en permitir un conjunto de restos módulo $H$. Si contiene $U$, debe contener todos los restos de $U$.

El [informe](informe.md) prueba para cualquier constante $C>0$, uniformemente en todas las clases y todos los $1\le H\le C N^2$, que
$$
 \frac{|U\bmod H|}{H}\ge
 \max\left(\frac1{1+4H/N^2},\frac1{2+H/N^2}\right)-o(1).
$$
En particular, el patrón ocupa al menos $1/3-o(1)$ del intervalo hasta $H=N^2$ y al menos $1/7-o(1)$ hasta $H=5N^2$. Para $H=o(N^2)$ necesita casi todo el intervalo.

El §4 prueba también una densidad positiva para una combinación booleana de un número fijo de patrones con periodos individuales $O(N^2)$ y mínimo común múltiplo $O(N^3)$ que contenga la unión. El enunciado (11) especifica cuántos primos y qué proporción de las incidencias bastan. El [dictamen independiente](../../reviews/lectura_periodos338/informe.md) es favorable como prueba escrita a (1)–(19) y al apéndice A de la versión 3d46ef3b3cdc56f14dfcf9b93e88781405f32664. Precisa la cuenta triangular, los intervalos recortados y el caso de dos periodos. Se usa el teorema clásico de los números primos para la disponibilidad de los bloques arbitrariamente estrechos.

**Qué falta.** Esta densidad corresponde al patrón que contiene la unión. Una pequeña parte de las filas ya fuerza una proyección grande y su unión puede tener densidad tendente a cero. [B-336](../umbral_filas/alcance.md) exige una cota sobre la unión misma. Aún no se ha verificado en Lean este resultado sobre proyecciones.
