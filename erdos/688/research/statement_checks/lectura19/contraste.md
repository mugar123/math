# B-154 · Qué implica una cota sobre los cruces de grado bajo

El [informe original](../../packets/corte029/informe.md) y [CrossCut.lean](../../../CrossCut.lean) se cotejaron en dos fases. Esta nota recoge la decisión del orquestador. Las respuestas de revisión se conservan íntegras, incluso donde hay que corregir un decimal o un comentario.

## Alcance del resultado

1. Para **toda** asignación, dos grupos disjuntos de primos permitidos, capacidad $C$ y $h$ huecos, se tiene $3J_{\le4}+4n\le4(C+h)$. La cota es de CrossCut a partir de [Rows](../../../Rows.lean) y [RowMass](../../../RowMass.lean). La contribución en un punto de grado dos más dos es cuatro.
2. Para todo $n$ suficientemente grande, cada asignación con $1000J_{\le4}\ge 29n$ tiene $10^9h\ge98752n$. Esto aporta una **cantidad** de huecos. La sola imposibilidad de cubrir bajo esa condición daría $h\ge1$, insuficiente para deducir esta cota lineal.
3. En una cobertura y para $n$ suficientemente grande, $J_{\le4}/n\le86604992/(3\cdot10^9)=0{,}02886833066\ldots$ para **todos** los grupos. La expresión $0{,}0288683$ del dictamen es un redondeo hacia abajo. Para una desigualdad de siete decimales se puede usar $0{,}0288684$.
4. Si se exige el umbral $0{,}029$ únicamente en las hipotéticas coberturas, la hipótesis de cada uno de los dos teoremas de límite superior equivale a $\varepsilon_n\le9/25$ finalmente. En un sentido, los dos umbrales son incompatibles. En el otro, por [CutBridge](../../../CutBridge.lean) finalmente no hay coberturas y la condición universal sobre ellas se cumple de forma vacía. Aunque fijar las dos franjas restringe la elección de testigos, las dos hipótesis eventuales resultan equivalentes. La sola cota del límite superior permite en principio rebasar el umbral por cantidades que tienden a cero.

Así, la contribución efectiva es una restricción cuantitativa sobre incidencias y huecos. Sería incorrecto contar la reformulación del objetivo eventual como una reducción a un problema demostrado más sencillo. El valor cero del supremo cuando no hay exponentes admisibles es el de la convención del proyecto.

## Reproducción y procedencia

En la copia de trabajo `21dbfbf6a8d5872763d126de9721789be8913cc4`, estado 8, revisión de prioridades 3, catálogo 14, [extraer.py](extraer.py) extrajo [definiciones y firmas](tipos.txt) y [premisas](premisas.txt) de dos [listas](fuentes.sha256) de [fuentes](premisas.sha256). Para comprobar la correspondencia, ejecutar desde la raíz `python3 research/statement_checks/lectura19/extraer.py`. La huella de CrossCut es `1bcd7d04a2e4d292d77e107b96957eaa6f9a8740fd728f4f282f12ae442ecbd0`.

* El agente de Claude Code recibió solamente el primer recorte en la [fase ciega](lectura.md). Identificó la equivalencia por incompatibilidad y dejó pendientes el espacio de nombres de la pérdida y la relación entre las nociones de primo. La primera lectura quedó fijada en `47503224f3f3a21e9567a4d768c4b516ad2c6e4d` antes de la segunda consulta.
* En la [segunda fase](revision.md) recibió ambas extracciones, la primera lectura, la prueba, el informe y el procedimiento. Reconstruyó los pasos de la prueba, tomando como lemas los tipos importados, y cotejó los dos puntos que faltaban. Respuesta guardada en `b9b3761cbed1f3585afef346a175e133c4992ac6`. Se pidió `claude-opus-5-6` en las dos llamadas, sin herramientas. El registro de consumo contiene 5.6 y 5.5 en ambas, además de 5 en la segunda. No se atribuye el texto en exclusiva a una versión del modelo.
* El orquestador comprobó el caso finito, las constantes, la [reproducción de Lean](../../lean/307-serial.log) y el sentido de las implicaciones. La fidelidad al enunciado matemático se revisa aparte del núcleo de Lean.

Para el siguiente ensayo se toma el coeficiente $T^2/(4(T-1))$ multiplicado por la pérdida, sin dividir una segunda vez por $T-1$ como en la última sugerencia del dictamen. Para $T$ impar se puede usar $\lfloor T^2/4\rfloor/(T-1)$. Un cambio de franjas debe producir una consecuencia comprobable también con huecos para evitar depender de la existencia de una cobertura.
