# Ronda 19 · Cuántos cruces tendrían que concentrarse

**26 de diciembre de 2026.** La cota general demostrada en este proyecto sigue siendo $\limsup\varepsilon_n\le 1/e$. La dificultad pendiente es demostrar que las intersecciones entre las clases consumen suficiente capacidad. Las dos preguntas originales siguen abiertas.

## 1. Una meta concreta para 0,36

Consideremos dos conjuntos de primos $A,B$ disjuntos y permitidos. En cada posición $x$, sean $j(x),k(x)$ sus respectivos números de aciertos. Contamos $j(x)k(x)$ cruces. Si dos clases de cada conjunto pasan por el mismo punto hay cuatro cruces en ese punto. Escribamos $J_{\le4}$ para la suma restringida a $j+k\le4$.

[CrossCut.lean](CrossCut.lean) demuestra dos consecuencias numéricas para tamaños suficientemente grandes.

| Situación | Consecuencia |
|---|---|
| Una asignación cubre todo al corte $9/25$ | Para **cada** par de familias permitidas, $3\,000\,000\,000 J_{\le4}\le 86\,604\,992 n$. |
| En una asignación se encuentra un par con $1000 J_{\le4}\ge29n$ | El número de posiciones sin cubrir es al menos $98\,752 n/10^9$. |

De aquí sale el [objetivo preciso](research/packets/corte029/informe.md). Para deducir $\limsup\varepsilon_n\le9/25$ bastaría que, en todo tamaño grande, cada cobertura hipotética produjera suficientes cruces de grado bajo en algún par de familias. Esas familias podrían depender de la asignación. En las franjas fijas $(0{,}36,0{,}42]$ y $(0{,}42,0{,}57]$, el total de cruces es $(0{,}0470747888\ldots+o(1))n$. Habría que retener aproximadamente el 61,6 % de ese total en grado conjunto a lo sumo cuatro. **La estimación inferior es el supuesto abierto del teorema.**

La [lectura a ciegas y el contraste posterior](research/statement_checks/lectura19/contraste.md) detectaron un punto lógico importante. Exigir esa estimación solo en hipotéticas coberturas equivale a excluir todas las coberturas para $n$ grande, pues la primera fila de la tabla la impide. El criterio identifica una incompatibilidad. El paso nuevo que sí vale para cualquier asignación es la cota cuantitativa del número de huecos.

## 2. Qué exige una concentración

[RowMass.lean](RowMass.lean) demuestra que por debajo de un umbral de grado $T\ge2$ basta pagar $T^2/(4(T-1))$ veces la pérdida $W$. El coeficiente se alcanza para $T$ par cuando los dos grados son iguales. A $T=4$ da exactamente $4/3$. La [revisión independiente](research/reviews/masafila/informe.md) también identifica el límite de optimizar el coste de los detectores. Si se incluyen la discrepancia absoluta y la masa de grado alto no capturada, la prueba cero ya minimiza la suma de esos costes.

Se han revisado por escrito tres restricciones adicionales.

* [Uniformidad por fila](research/packets/medidafilas/alcance.md). Se pueden escoger funciones de prueba de complejidad controlada después de ver las clases. Deben ser comunes a todos los primos de la segunda franja dentro de una misma fila.
* [Pruebas por cifras](research/packets/cifraslibres/alcance.md). Las hipersuperficies de las cifras descritas en el informe admiten una fracción decreciente de cruces. Esto excluye una forma de trasladar al intervalo la concentración del modelo de dimensión 19.
* [Arcos en cada fila](research/packets/estructura_filas/alcance.md). En franjas bajo la raíz, si $W=o(n)$, los cruces en cualquier subconjunto común de posiciones se reparten entre las marcas por arcos según su coste relativo, con error $o(n)$. El control permite escoger el subconjunto y los arcos después de ver todas las clases. La [auditoría](research/reviews/estructura_filas/informe.md) reconstruye también una segunda prueba de la dispersión de frecuencias.

Falta encontrar una razón aritmética que fuerce el incumplimiento de una de estas condiciones si hubiera cobertura. Las tres conclusiones están sujetas a las hipótesis de las fuentes enlazadas.

## 3. Reparar una cobertura incompleta

Al pasar del exponente $0{,}36$ al $0{,}18$, la franja completa con altura uno eleva de $0{,}307212$ a $0{,}316060$ el número de huecos por $n/\log n$ que sabemos reparar bajo los resultados externos citados. La [deducción escrita](research/packets/alturaoptima/alcance.md) combina el [certificado](research/packets/alturaoptima/verificar.py), la [transferencia](research/packets/centrodil/alcance.md) y el [lema de uniformidad](research/packets/franjadiv/alcance.md). El [dictamen sobre la constante](research/reviews/altura_directa/informe.md) partió de la hipótesis de transferencia. La [nota del orquestador](research/reviews/altura_directa/procedencia.md) precisa qué se comprobó por separado.

La [prueba de estabilidad](research/packets/perfiles/alcance.md) amplía la comparación a uniones de intervalos y perfiles fraccionarios de masa total a lo sumo $\log 2$. Dentro de ese funcional, la única ganancia máxima se obtiene con un centro de altura uno y la franja completa, salvo centros de masa cero. El [revisor](research/reviews/perfiles/informe.md) utilizó un método numérico distinto para verificar los intervalos. Este resultado limita lo que cabe ganar cambiando los pesos en la fórmula.

[Lean](DilationNumber.lean) conserva la premisa analítica en el tipo del teorema. Sigue siendo necesario construir una asignación inicial con tan pocos huecos en tamaños arbitrariamente grandes para aplicar la reparación a la parte II.

## 4. Una dificultad de la relajación fraccionaria

Con las clases de los primos hasta $n/2$ fijadas, [B-151](research/packets/dosintrusos/alcance.md) amplía de $\kappa<1/4$ a $\kappa<1/2$ la familia de ejemplos que conserva la misma lista de huecos para todos los cortes indicados. El [lema de cuatro distribuciones marginales](research/packets/mascaras_mixtas/alcance.md) y el [emparejamiento de B-156](research/packets/cuatroimpactos/alcance.md) llegan hasta $0<\kappa<55/108=0{,}509259\ldots$ fijo, incluido $1/2$. La función de Dickman determina $u$ por $\rho(u)=\kappa/\log n$. Las clases inferiores se eligen una vez y la lista permanece idéntica para todos los cortes entre $2$ y $n^{1/u}$. La [revisión independiente](research/reviews/cuatroimpactos/informe.md) aclara que varias elecciones pueden servir.

El ajuste permite que la relajación fraccionaria cubra la lista completa y que cualquier asignación entera de los primos restantes deje al menos $\lfloor n e^{-5\sqrt{\log n}}\rfloor$ huecos. En el problema original se pueden volver a elegir todas las clases.

## 5. Método y comprobación

El [procedimiento](docs/research/agent-procedure.md), adaptado a partir de la guía de agentes de Erdős 99, organiza las tareas, contrastes y revisiones independientes. Los [relevos](docs/research/priority-state.json) identifican cada versión y sus evidencias. La [página de estado](docs/STATE.md) registra las decisiones matemáticas. El [cuaderno](Erdos688.ipynb) permite reproducir ejemplos finitos, mientras que [la auditoría de Lean](AUDITORIA.md) comprueba las declaraciones formales de la entrega completa.

Se recompilaron **1580 teoremas públicos en 307 módulos** con Lean 4.36.0. Son 27 teoremas más que en la [ronda 18](RONDA_18.md). La [reproducción serial](research/lean/307-serial.log) comprobó los 307 módulos y contrastó los axiomas de 294 declaraciones seleccionadas. `bash verificar.sh` terminó con código cero, incluyendo 111 paquetes finitos, 52 cotejos de manifiestos de revisión, ocho pruebas del sistema de coordinación y nueve programas adicionales de revisión con sus controles. El cuaderno se ejecutó completo, con 70 celdas de código entre las 142 celdas.

## 6. Siguiente paso

Una [propuesta para la tercera franja](research/packets/marca_tercera/informe.md) intenta forzar muchas coincidencias con un mismo primo desde distintas filas. Su contraste independiente continúa al cierre de esta instantánea. El otro frente investiga si se puede reforzar el [recuento de grupos de primos](concentracion/ronda2/union/global/sextetos.md) a cuatro primos a cada lado y conservar simultáneamente el límite de producto. Las reservas abiertas en el catálogo distinguen estos trabajos de las conclusiones de la ronda.
