# B-365 · Segmentos a escalas propias y factores de los determinantes

Se aceptan como prueba escrita las conclusiones de §§1.1–1.2 del [informe](informe.md) con los dominios y las precisiones del [dictamen independiente](../../reviews/lectura_segmentos365/informe.md). Esto incluye el anexo A de la [revisión de B-359](../../reviews/lectura_arcos359/informe.md). Se incorporan los dos controles de [autor](verificar.py) y [lector](../../reviews/lectura_segmentos365/control.py).

En el supuesto de que la unión sea de tamaño $o(M)$ en la franja $(M^{0.582},M^{0.5821}]$, cada primo recibe su propia escala de segmentos. Los encuentros se realizan con los sitios de las progresiones originales y con un único par de parámetros del plano.

* El uso del mínimo común múltiplo permite conservar una proporción fija del número de encuentros y limitar el rango sin exigir factores primos distintos. Para la reducción adicional del rango de posiciones y la rigidez por grupos hay que proporcionar las parejas, tres direcciones y $O(n_F\log M)$ incidencias auxiliares.
* La selección con factores grandes distintos y muchos sitios se cuantifica por separado. La versión que conserva una proporción fija de todos los encuentros con esa distinción usa (38). La obstrucción del §11.3 es condicional a la existencia de una unión escasa y depende de la cuota que se quiera retener. Para cada $\epsilon>0$ fijo se puede retener una cuota dependiente de $\epsilon$ con multiplicidad a lo sumo $M^\epsilon$.
* Para §11.6 usamos $o(L_*M)$ en la cuenta de cruces racionales cuando la referencia es $L_*M$. Es suficiente para mantener una proporción fija. No se acepta la afirmación auxiliar más fuerte $o(M)$ a partir de ese mismo recuento. La poda alternativa del §8 del dictamen queda separada para otra lectura.

Falta excluir que exista tal unión. El §12.2 propone contar los terceros segmentos que cortan los dos de una arista fuera de su encuentro común. La cota superior por determinantes se ha revisado. No se ha probado la minoración simultánea que la contradiría.
