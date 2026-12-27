# B-322 · Alcance de las tablas del 7 y el 11

El [dictamen independiente de lectura_tablas322](../../reviews/lectura_tablas322/informe.md) es favorable al [informe](informe.md) y a los fuentes integrados en 703361c55c882c6304bc41723baf003910258630. Copia de lectura bca3ea01eb7ae1905a1fdda4ca724f95f5024982, dictamen integrado en b6ec8abb8d1cd6238e0c265da1fb5d88821ffde5.

* [TableExact](../../../TableExact.lean) establece que para $n\in\{733,734\}\cup[739,1290]$ y todo real $c$, se cubre en el enunciado original si y solo si $c<\log7/\log n$. El extremo coincide con el supremo y no se admite. De estos 554 tamaños, 384 amplían [B-319](../siete_lean/alcance.md). También hay cobertura desde el 7 en 739–2477 y desde el 11 en 1871–2477. La exclusión del 13 corresponde a B-326.
* El [control independiente](../../reviews/lectura_tablas322/control.py) revisó las 213 listas de existencia, 87 316 máximos y 17 336 fases. En 56 hojas el margen es solo una unidad. La verificación auxiliar rechaza 28 alteraciones. Se incorpora a la regresión.
* El orquestador compiló por separado y por Lake, e inspeccionó los axiomas de las 22 declaraciones. El revisor contrastó los registros con los enunciados. La compuerta del conjunto se realiza por separado al cierre de ronda.

La revisión detecta una barrera específica al entrar 1291. Las dos ventanas de la tabla anterior compatibles con la fase central 646 no bastan, ni siquiera combinadas con coeficientes no negativos y fijando el primo entrante en 499. Las pruebas en otras ramas se estudian en B-318.
