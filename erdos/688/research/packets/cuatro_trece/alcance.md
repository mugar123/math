# B-314 · Alcance de los 607 valores del 11

El [dictamen independiente de lectura_cuatro314](../../reviews/lectura_cuatro314/informe.md) es favorable al [informe](informe.md) y a los datos del orquestador integrados en 1599ae450c33f4a007328989d69af688f64a4f10. Copia de lectura 9e697dbd9f7e4ea698e317a7abe8c7518165acae, revisión integrada en 5af42f3bc8d279adc746c58497f1ad8303a324cd.

* El revisor comprobó las 96 577 cuádruplas de residuos, los 160 026 máximos y las 188 058 264 clases. Las 447 listas de precios tienen margen positivo. El [control independiente](../../reviews/lectura_cuatro314/control.py) rechaza nueve alteraciones.
* Los primeros 2411 enteros no se pueden cubrir ni con todos los primos de 13 a 2477. De ahí se sigue que **el tamaño 2477 del dictamen de Ameztoy tiene corte óptimo 11**. Al añadir [B-308](../testigos_once/alcance.md) y [B-313](../once_trece/alcance.md) se tiene $L(n)=11$ para cada $1871\le n\le2477$. El supremo estricto en el problema original es $\log11/\log n$.
* El orquestador comprobó el corolario del §4 del dictamen sobre los saltos de la lista. Los primos de 2412 a 2477 son 2417, 2423, 2437, 2441, 2447, 2459, 2467, 2473 y 2477. Si en 2411 hubiese a lo sumo nueve huecos, se cubriría cada uno con un primo distinto de esa lista, en contradicción con el certificado. El siguiente primo es 2503. Por tanto $N_{13}\ge2503$. No se necesita un nuevo certificado para el tramo de 2478 a 2502.

La observación adicional del revisor sobre la masa máxima distribuida por el 23 queda separada de este resultado. La existencia desde 11 en tamaños superiores a 2477, la formalización en Lean y el comportamiento asintótico se estudian aparte.
