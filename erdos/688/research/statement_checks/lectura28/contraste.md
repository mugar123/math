# B-242 · Decisión tras la lectura de los dos criterios de cruce

**Acepto las dos implicaciones finitas de [MixTransfer](../../../MixTransfer.lean).** El segundo lector reconstruyó los 37 teoremas en la [fase ciega](lectura.md) antes de consultar el [informe de producción](../../packets/cruce_lean/informe.md). El SHA-256 comunicado antes de abrir la segunda fase fue 30ae5df48541dd918e8e9e9007ababd0c23cbea9b2c8bab087c01413ec59b043. Coincide con el archivo incorporado. Los agregados de los 84 módulos de dependencia y de los 92 con el contexto adicional del [dictamen](revision.md) también coinciden. El orquestador generó los manifiestos de [primera](lectura.sha256) y [segunda](revision.sha256) fase a partir de las dos copias y reprodujo los controles del apéndice.

## Qué se ha demostrado

* El universo de las clases es todo $p\in(n^F,n]$ primo para $F$ el supremo fraccionario. Las dos franjas $S,T$ son auxiliares y disjuntas. Se pide un certificado para ese **universo completo** con peso por sitio a lo sumo $8/n$. Un precio que solo controle la unión de las franjas no basta.
* Escribo $s=|S|$, $t=|T|$ y $D=2\cdot10^{10}$. Con las hipótesis de admisibilidad, masa y tamaños del [teorema](../../../MixTransfer.lean), incluida la ventana $40Pt\le h\le H\le n$, la versión directa usa $n\le s^3$ y $DHP^3\le n^2$. Da más de $H$ posiciones sin cubrir para cada elección.
* En la variante con recorte, $s>0$, $1\,740\,800P^2\le n$, $L\ge n$ y $DHP^3 L\le n^2s^3$. Hay que acotar por $L$ la **suma sin ponderar de ternas ordenadas** en todos los sitios de grado $d_S$ con $d_S^2\le4s$, para toda asignación. Se mantiene la misma conclusión. La fórmula explícita para las ternas está en [MixTest](../../../MixTest.lean). Los umbrales de validez de B-240 y B-241 no se transfieren automáticamente a esta formalización.

## Controles de los cuantificadores

El apéndice del lector dio 15.015 elecciones, 11.550 fallos al eliminar el término de exceso dentro del paréntesis, 900.900 traslados y 120.120 aumentos en la cuenta de ternas. El [anexo de integración](anexo.py) reproduce con fracciones el segundo ejemplo del lector. En $n=16$, los once traslados favorables tienen seis ternas ordenadas en vez de cero y exceden la cota de parejas que solo se conoce en promedio. La mutación que pide heredar el tope inicial falla con código 10. En ese ejemplo $h=54>n$. Se refutan pasos intermedios más fuertes, sin satisfacer las hipótesis del criterio completo.

La [prueba del precio](../../../JumpPrice.lean) se decide en B-243 y los datos de las franjas en [B-248](../../packets/franja_movil/informe.md). Para trasladar el resultado a una diferencia entre exponentes hace falta controlar el coste de los primos que se incorporan al bajar el corte. Un recuento positivo de huecos justo en el supremo fraccionario no implica por sí mismo que los supremos sean distintos.
