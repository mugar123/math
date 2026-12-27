# B-323 · Primera barrera comprobada en el orden creciente

El [dictamen independiente de lectura_filas323](../../reviews/lectura_filas323/informe.md) es favorable a los §§1–5 del [informe](informe.md), integrado en 41039652e9f5eefc85f7d00389b0ca1dede0c2c4. Copia de lectura 2730d92dc88249d79bf3049d49cf12701e2d78eb, dictamen integrado en f5aebf2e7935b23873878318e0da007834cc5ef0. El [control independiente](../../reviews/lectura_filas323/control.py) se incorpora a la regresión.

* Desde el primo 17, en orden creciente y con los descuentos anteriores independientes por fila, hasta 3930 se puede excluir la cobertura con pesos no negativos. En 3931 se tiene $2\,000\,000\Delta\le-214\max w$ para **todos** esos pesos, incluidos los asimétricos. Esta barrera se refiere al criterio de §1.
* Condicionando en la clase del 17 y escogiendo los pesos después, se prueba imposibilidad hasta 3942. Las listas del último paso extendidas por cero no resuelven el tamaño 3943. No se fija el primer tamaño donde hay cobertura desde el 17.
* Sin el 13, toda elección de las clases desde el 17 deja al menos 13 huecos en 3727 y 11 en 3769. En toda cobertura desde el 13 eso da las mismas cotas inferiores al número de sitios que solo cubre el 13.

El control completo del lector recalculó 16 240 máximos y otros 8456 de los reflejos. El lector comprobó la desigualdad dual en las 26 377 clases parciales almacenadas y sus reflejos, y rechazó catorce alteraciones. La conclusión es computacional con enteros, sin verificación en Lean.
