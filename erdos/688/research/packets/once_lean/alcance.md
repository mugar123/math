# B-326 · Óptimo exacto del 11 en Lean

El [dictamen independiente de lectura_once326](../../reviews/lectura_once326/informe.md) es favorable al [informe](informe.md) y a los fuentes integrados en f523f40396085edd8aed83927de9a005fc12b9cd. Copia de lectura 139ac6cf03c54b12a934e8dbb07092c6d7fcffd3, dictamen integrado en aeb5116095343e49e98f89be022a6d1715d83a33.

* [WideExact](../../../WideExact.lean) establece que para $1871\le n\le2502$ y todo real $c$, la cobertura del problema existe si y solo si $c<\log11/\log n$. El extremo coincide con el supremo y no se admite. Son 632 enteros, entre ellos el ejemplo de 2477 de [Ameztoy](https://erdosproblemaday.com/submission/0wue9a). Las listas se obtuvieron en este proyecto.
* El [control independiente](../../reviews/lectura_once326/control.py) revisó 83 listas de existencia, 2 800 363 pesos, 423 992 máximos y 139 009 tuplas de residuos. Las 18 alteraciones se rechazaron por las causas previstas. El control de muestra se incorpora a la regresión.
* El orquestador compiló los módulos por separado e inspeccionó los axiomas de las 30 declaraciones. El revisor contrastó el registro con los enunciados. La compuerta del conjunto se realiza por separado al cierre de ronda.

La extensión a 2503–2520 del §4 del dictamen es un cálculo del lector distinto de los teoremas de B-326. La vía de B-329 estudia los tamaños desde 2503 con certificados nuevos.
