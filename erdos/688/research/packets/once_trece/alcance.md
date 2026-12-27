# B-313 · Alcance de las exclusiones y la barrera de tres primos

El [dictamen independiente de lectura_tramos313](../../reviews/lectura_tramos313/informe.md) es favorable al [informe](informe.md) y a los datos del orquestador, integrados en 879bad8e85d3bf060de3c11c6b87f60b88f9a4e7. Copia de lectura 057c39cf315046b02c57c69f7fd3417adda7441b, revisión integrada en 7259832951835c029b672393627f402116db92ed.

* El revisor comprobó los 347 012 máximos y las 59 956 tuplas de los prefijos de la prueba de exclusión. Resulta $N_{11}\ge1291$ y $N_{13}\ge2411$. Al añadir las [82 listas de B-308](../testigos_once/alcance.md) se tiene $1291\le N_{11}\le1871$ y $L(n)=11$ para los 540 tamaños de 1871 a 2410.
* En 1321 para el 11 y en 2477 para el 13, las mezclas con los tres primeros primos en el centro se completaron hasta cargas mínimas $10018/10000$ y $10008/10000$ respectivamente. Esta observación excluye los precios ordinarios para tales prefijos incluso sobre una subventana del intervalo con todos los primos libres originales.
* El [control independiente](../../reviews/lectura_tramos313/control.py) rechaza 25 alteraciones. La ejecución de la búsqueda y la comparación byte a byte corresponden al autor. El revisor no repitió la búsqueda ni formalizó la exclusión en Lean.

No se deduce la existencia en 1291 o 2411. Tampoco se deduce la exclusión a partir de una búsqueda incompleta. La extensión a 2477 es objeto de B-314.
