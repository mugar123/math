# B-319 · Alcance de los 170 valores del 7 en Lean

El [dictamen independiente de lectura_siete319](../../reviews/lectura_siete319/informe.md) es favorable al [informe](informe.md) y a los fuentes integrados en 4ed58de64010a89849c4d1b72536992d14d0b599. Copia de lectura 64fa35ccc05013a448c1d4bd1d7d1dfca8b75470, revisión integrada en 545b14c19d97266d967ea8961d8e141a00ab9689.

* [SevenExact](../../../SevenExact.lean) establece que para $n\in\{733,734\}\cup[739,906]$ y todo real $c$, se cubre en el enunciado original si y solo si $c<\log7/\log n$. El extremo coincide con el supremo y no se admite. Además se certifica una cobertura de corte 5 para 239–738.
* La revisión reconstruye 4350 clases y 4807 máximos, con margen mínimo 60. Se incorpora a la regresión el [control independiente](../../reviews/lectura_siete319/control.py) que rechaza 23 alteraciones. Dos cambios de referencia a listas en las pruebas escapan al control de literales del autor en Python. El generador de los archivos y el control independiente comprueban también esas referencias.
* El orquestador compiló los módulos por separado y por Lake, probó el archivo autónomo descomprimido y comprobó los axiomas de las 17 declaraciones de la prueba. El revisor leyó los registros. La compuerta del conjunto se realiza por separado al cierre de ronda.

Junto con [B-317](../arbol_bits/alcance.md) se han formalizado 562 valores exactos. La clasificación de todas las soluciones en 734 y la imposibilidad del 7 en 735–738 siguen dependiendo de los certificados enteros de [B-315](../intermedio_siete/alcance.md).
