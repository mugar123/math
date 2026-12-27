# B-310 · 446 coberturas y el extremo estricto

El [dictamen independiente de lectura_mascara310](../../reviews/lectura_mascara310/informe.md) es favorable al [informe](informe.md), integrado en 574dbae6a15d114ed717aca599866395a92d312e. Copia de lectura 437ed42fb81d413dbc28c6ad3ac5e1f8bfab3e86, revisión integrada en 11b9a6e627a7ad8a863185ed2f9710e2888af8e4.

* [CoverData](../../../CoverData.lean) prueba la cobertura con el corte 5 para todos los enteros de 239 a 682. Los ejemplos de 240 y 250 son variantes de los de Juan Beltran, según la [comparación de datos](../tabla_fija/alcance.md).
* [CoverRecords](../../../CoverRecords.lean) da el corte 7 en 733 y el 11 en 1879, como cotas inferiores.
* La revisión comprobó las 6568 clases de las 74 listas y los 207 074 sitios de los 446 tamaños. El [control independiente](../../reviews/lectura_mascara310/control.py) rechaza 18 alteraciones. El revisor cotejó los tipos de los teoremas y los registros de axiomas aportados por el orquestador. La ejecución de Lean corresponde al orquestador.
* [CoverCut](../../../CoverCut.lean) convierte una cobertura a corte primo y la exclusión del siguiente en el valor del supremo con extremo estricto. Para obtener las igualdades hacen falta las dos direcciones. B-310 por sí sola no prueba imposibilidad alguna ni decide las preguntas asintóticas.
