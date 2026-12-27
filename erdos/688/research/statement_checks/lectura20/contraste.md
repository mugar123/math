# B-159 · Qué cuentan los conjuntos de diez primos

El [informe de autor](../../packets/diez_grupos/informe.md) corresponde al enunciado explícito de [TenSets](../../../TenSets.lean). La [lectura a ciegas](lectura.md) y el [dictamen sobre la prueba](revision.md) se conservan íntegros. Este contraste del orquestador separa la procedencia de los cálculos.

## Qué se obtiene

Para cada $K$ fijo, a partir de un umbral de $n$ independiente de la asignación y de las excepciones, supónganse $h\le n/50000$ huecos. Aun excluyendo hasta $K\sqrt n$ posiciones a elección, hay al menos $n/16000$ conjuntos diferentes de diez primos, con las bandas y los productos que especifica el informe. La distinción entre conjuntos recuperando la partición es esencial. Una misma posición puede sostener muchos conjuntos. En cambio, un conjunto no se puede repetir en dos posiciones porque tres de sus primos ya tienen producto mayor que $n$. El [resultado sobre posiciones](../../../TenGroups.lean) es estrictamente mayor que $K\sqrt n$ para cada $K$ fijo.

La primera lectura planteó tres dudas resueltas en la segunda. Para enteros $p$ y potencias reales no negativas, $p>\lfloor n^u\rfloor$ es equivalente a $p>n^u$ y $p\le \lfloor n^v\rfloor$ a $p\le n^v$. Véase [mem_band](../../../Bands.lean). El puente entre las dos formulaciones de primalidad pasa por [primes_eq_band](../../../BandLimit.lean) y la disjunción de los grupos de dos posiciones por [groups_disjoint](../../../TenGroups.lean).

El solapamiento de $X$ e $Y$ se paga al sumar dos desigualdades independientes. Para $j+k\ge3$ son $30X\le 90(j+k)-180+30z$ y $8Y\le S+90+26z$. Al sumarlas aparece $90(j+k-1)$ y se acumulan ambos descuentos por $z$. Para $j+k\le2$ se comprueba directamente. Véase [TenCost](../../../TenCost.lean).

## Precisiones sobre los números del dictamen

El cálculo correcto de la última conversión es $35/560000=1/16000$. La igualdad abreviada $35/56=1/16000$ del punto 6 omite el factor $10^4$. El propio desarrollo de TenMass en la sección 1 sí lo tiene. Las diferencias $34/161-2111/10000$ y $22/189-1164/10000$ valen aproximadamente $8{,}01\cdot10^{-5}$ y $2{,}12\cdot10^{-6}$ respectivamente. El límite $\log^2(25/18)$ vale aproximadamente $0{,}1079149220$. En el argumento se usan desigualdades exactas. No se afirma que todas las constantes sean óptimas.

El revisor no ejecutó software. El orquestador repitió el [control](../../packets/diez_grupos/verificar.py) con Python optimizado, 24301 perfiles y 11631 elecciones. Con la opción `--self-test`, un cuadrado de cinco por cinco con todas las columnas pequeñas exige $950\le900$ al reemplazar diez por once. Se obtuvo la señal de violación y el código 10. Esto descarta esa sustitución en el certificado.

## Qué se leyó y cuándo

* La reserva de autoría y su estado 10, prioridad 4 y catálogo 16 son históricos. El orquestador cotejó las siete fuentes entre la entrega `9110e14` y la base de revisión `cf7ce4df27aeb087c823273ec67b9c8b793b4719` con Git, sin diferencias. Esta segunda base corresponde al estado 13, prioridad 4 y catálogo 18. El [manifiesto completo](revision.sha256) fija las siete fuentes, el informe, el control y su recibo. Se comprueba desde la raíz con `sha256sum --check research/statement_checks/lectura20/revision.sha256`. Así quedan identificadas ambas etapas sin sobrescribir el relevo de autor.
* La primera consulta incluía el número de catálogo de autoría por error. Recibió solo [definiciones y cinco firmas](tipos.txt) de la versión de revisión, sin pruebas ni conclusión solicitada. El [manifiesto de ese recorte](fuentes.sha256) omite deliberadamente TenCost, que solo es necesario para la demostración. La respuesta se fijó en `f0d98bc5d93d65657e9fcde35f5c10408166e2ef`.
* La segunda consulta corrigió el número del catálogo. Incluyó las dos guías, la lectura inicial, los [lemas importados](premisas.txt) admitidos por su tipo, los siete ficheros completos y el informe de autor. La respuesta se fijó en `1af43211319ca2e6cd166fb445fce5f53de1e12c`. [extraer.py](extraer.py) coteja ambos recortes y sus manifiestos.
* Se solicitó `claude-opus-5-6` en las dos consultas de Claude Code sin herramientas. Las dos terminaron normalmente. La contabilidad del cliente menciona 5.6, 5.5 y 5 en ambas. No se puede atribuir cada dictamen en exclusiva a 5.6.

La revisión avala esta condición necesaria. Siguen abiertos tanto la existencia de las asignaciones del antecedente como el paso a una pérdida que supere la capacidad disponible.
