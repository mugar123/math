# Erdős 688 · Formalización en Lean

Adoptamos las dos etapas y los cuatro roles de [LeanMarathon](https://github.com/YuanheZ/LeanMarathon) en un flujo local de Lake. El proyecto de referencia organiza la formalización de una prueba escrita. Aquí todavía se investiga la prueba, así que las propuestas heurísticas se mantienen fuera de los resultados demostrados.

Las etapas siguientes documentan la formalización. Para elegir investigación nueva se consultan las [hojas de los pares](research/pares/README.md), el [procedimiento vigente](docs/research/agent-procedure.md) y el [estado matemático](docs/STATE.md). Una hipótesis abierta sigue abierta aunque se verifique una implicación que la utiliza.

## Etapa 1 · Revisar el objetivo

El equipo mantiene este plan en común. Cada participante escoge una tarea libre, declara sus dependencias y se coordina directamente con quien deba revisarla. El **Blueprinter** escribe las proposiciones en Blueprint.lean. El **Target-Reviewer** revisa el enunciado de forma independiente contra [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean). El **Refiner** corrige las objeciones sin debilitar el objetivo. La primera revisión de fidelidad fue favorable.

Para cada entero positivo k, la condición n < p^k corresponde a n^(1/k) < p. Para n ≥ 2 basta considerar estos exponentes, pues para todo c > 0 existe k con 0 < 1/k < c y la familia admisible decrece con el exponente. La ausencia de cobertura en 1/k da una cota superior para el supremo, aun cuando el valor frontera no se alcance. RealBridge.lean verifica este puente con Mathlib. El corte 9/25 del hito de solapamiento es independiente de la familia 1/k.

| ID | Entrega | Depende de | Estado |
|---|---|---|---|
| P01 | Primalidad elemental, corte estricto y cobertura | — | Definiciones compiladas |
| P02 | TargetII con umbral uniforme en los residuos | P01 | Enunciado abierto |
| P03 | CounterexampleII con k fijo y tamaños no acotados | P01 | Enunciado abierto |
| P04 | Equivalencia de P02 con la negación de P03 | Definiciones P02 y P03 | Verificada en Lean |
| R01 | Revisar corte, cuantificadores y equivalencia matemática con el original | P01–P04 | Contrastado con el original y con una derivación independiente de Opus |
| R02 | Formalizar la equivalencia con el supremo real | R01, Mathlib | Verificado en RealBridge.lean |

## Etapa 2 · Resolver y revisar por dependencias

Una vez revisado el objetivo, cada **Worker** elige un nodo cuyos prerrequisitos estén disponibles y anuncia su enunciado y archivo. Devuelve una prueba compilable o un bloqueo concreto. El **Refiner** divide los bloqueos en lemas y devuelve cualquier cambio de enunciado a la primera etapa. La revisión independiente y la compilación preceden a la integración acordada entre pares.

| ID | Entrega | Depende de | Estado |
|---|---|---|---|
| F01 | Desigualdad de solapamiento para listas | — | Verificada en Overlap.lean |
| F02 | Certificado de cobertura y suma de capacidades para 43 | — | Verificado en Overlap.lean |
| A01 | Pasar de módulos arbitrarios a primos admisibles sin repeticiones | R01, F01 | Verificado en PrimeBridge.lean |
| A02 | Contar pares ordenados por el teorema chino del resto y Mertens | A01 | Cotas unilaterales verificadas en MassLower.lean y Capacity.lean |
| B01 | Probar o refutar la cota uniforme propuesta para el exceso | F01 | Abierta. Exceso localizado en B12, B20 y B23, sin cota global |
| B02 | Excluir dos centros y acotar el coste de las excepciones | A02 | Verificado en Results.lean |
| B03 | Excluir tres centros | A02 | Verificado en ThreeCenters.lean y reforzado en B10 |
| B04 | Excluir cuatro centros con pares del mismo color | A02 | Verificado en FourCenters.lean y reforzado en B10 |
| B05 | Cuantificar puntos con siete incidencias pequeñas | B03 | Verificado en Dispersion.lean y EnergyPeak.lean |
| B06 | Determinar el alcance del modelo abstracto de pares | A02 | Caracterización en MomentLaw.lean y aplicación en MomentBarrier.lean |
| B07 | Forzar once incidencias | A02 | Verificado en Eleven.lean y Crowded.lean |
| B08 | Excluir seis centros para primos hasta n^0,64 | A02 | Verificado en SixCenters.lean |
| B09 | Contar triples por filas | A02 | Verificado en TripleBound.lean |
| B10 | Reforzar las garantías de uno a cuatro centros | B04, B05 | Verificado en FewColors.lean |
| B11 | Controlar el exceso en conjuntos de hasta n^0,565 posiciones | A02, B05 | Verificado en WindowBound.lean y Moderate.lean |
| B12 | Mejorar el exponente con progresiones aritméticas | B11 | Verificado en APMass.lean y APModerate.lean y reforzado hasta b < 439/700 |
| B13 | Reducir la cota a una unión local de clases | B09 | Implicación verificada en LocalReduction.lean. Falta LocalUnion |
| B14 | Reducir la meta a un octavo en una única franja | B13 | Implicación en FixedUnion.lean. Umbral finito en LocalThreshold.lean |
| B15 | Acotar la unión mediante progresiones de tres puntos | B14 | FixedLower.lean prueba la cota para cada exponente menor que 29/44 |
| B16 | Alargar las progresiones en la unión | B15 | Verificado en LongUnion.lean hasta potencias menores que 11/16 |
| B17 | Localizar el exceso con dos aplicaciones de Roth | B12 | Verificado en APModerate.lean para θ > 261/1400 |
| B18 | Mejorar el exponente escrito de la unión | B16 | Pruebas de incidencias y revisiones en concentracion/ronda3 |
| B19 | Recontar las ternas a través de clases de residuos | B16 | Verificado en TripleUnion.lean para cada exponente menor que 3/4 |
| B20 | Combinar las ternas con los pares ponderados | B19 | Verificado en TripleMass.lean y WeightedPairs.lean |
| B21 | Excluir concentraciones en franjas y raíces de polinomios | B19 | Pruebas escritas y certificados en alta.md y bandas.md |
| B22 | Uniformizar la pérdida de capacidad | B09 | Verificado en BandLoss.lean para 0.36 ≤ c ≤ 0.4 |
| B23 | Controlar proyecciones en cada clase de un tercer primo | B20 | FanMass.lean y CriticalMiddle.lean, para b < 199/275 y θ > 38/275 |
| B24 | Predecir listas de clases desde otras franjas | B20 | Prueba escrita y revisiones en listas.md y revelacion.md |
| B25 | Acotar la unión al variar una fase común | B19 | Prueba escrita y revisión de fases.md |
| B26 | Limitar los centros racionales de los primos grandes | B24 | Prueba escrita y revisión de treinta.md |
| B27 | Estimar las listas por encima de la raíz | B26 | Restricción escrita en fracciones.md, con control de centros |
| B28 | Tratar clases de curvas y órdenes de predicción | B25 | Pruebas escritas en curvas.md y prediccion.md |
| B29 | Comparar las redundancias de dos grupos arbitrarios | B24 | Paso al límite en OverlapAgreement.lean |
| B30 | Estudiar ventanas y posiciones comunes | B27 | Cuarto momento y dispersión por escrito. Exponentes en ventanas.py |
| B31 | Cuantificar el soporte compartido a ambos lados de la raíz | B29 | Cota finita en JointSupport.lean y ejemplos asintóticos en JointBands.lean |
| B32 | Estudiar transformaciones afines y árboles inducidos | B30 | Pruebas escritas y revisiones independientes de afinidad, rigidez y capas |
| B33 | Controlar la concordancia de varias familias | B31 | CoreLimit.lean y CoreThreshold.lean |
| B34 | Dispersar pares por recuentos en filas | B33 | PackEnergy.lean y PackResult.lean. Parámetros en exponentes.py |
| B35 | Exigir suficientes posiciones con varios aciertos en 0,36 | B33, B22 | BandPressure.lean y BandSparse.lean, incluyendo el caso con huecos |
| B36 | Mejorar la capacidad de segundo orden | B22 | Prueba escrita de capacidad_geometrica.md y dos verificaciones racionales |
| B37 | Revisar el argumento del determinante por filas y pares | B33 | Pruebas escritas en pendientes.md y determinantelocal.md |
| B38 | Uniformar la pérdida para cortes variables | B34 | LossTest.lean y demostración escrita de redundancia.md |
| B39 | Estimar la presión con cruces por encima de la raíz | B35, B37 | r6_extremo.md y disjuncion.md. Dieciséis raíces con certificado racional |
| B40 | Revisar listas en progresiones y las hipótesis de orden | B32, B37 | crucesOptimo.md, arbolesCruces.md, altaSinPerdida.md y r6_perfiles.md |
| B41 | Seleccionar ocho primos sin reutilizar etiquetas | B35, B38 | EightAfter.lean para las excepciones y EightMatching.lean para la selección |
| B42 | Describir distancias y ciclos en las filas de cada pareja | B40 | Pruebas escritas en saltos.md, traza.md y nucleo.md con revisión del recuento de incidencias |
| B43 | Formalizar las progresiones de posiciones con ocho aciertos | B41 | ReturnMany.lean para las escalas adaptativas y ReturnFive.lean para la geometría |
| B44 | Contar orígenes distintos de las progresiones | B41 | ReturnProjection.lean da 6/11 y ReturnSix.lean llega a 4/7 |
| B45 | Medir el efecto de desplazar términos y encuentros | B40 | Construcción en anclas.md y obstrucciones con fases típicas en fusiones.md y cuatro_relativa.md |
| B46 | Combinar las mejores cotas de soporte disponibles | B40 | combinado.md y tresaltos.md, con márgenes certificados por fracciones |
| B47 | Comparación de rangos y modelos de ternas | B40 | Prueba escrita y dos revisiones internas |
| B48 | Separación de cuadrículas de distintas incidencias | B42 | Poda escrita y límite del enfoque aleatorio |
| B49 | Red de cuadrículas | B43 | GridResult y GridStar en Lean |
| B50 | Ciclos de contactos | B43 | GridCycle en Lean |
| B51–B53 | Búsqueda de vías y coordinación inicial | — | [Diario de controles](research/journal.md) |
| B54–B60 | Grafo de filas, asignación de consultas y circuitos | — | [Dictámenes](research/reviews/comprobar.py) y criterio de [catorce](CyclePeel.lean) |
| B61–B69 | Tablas de ternas, hexágonos y poda del grafo | — | [Catorce posiciones y 28 primos en Lean](RampResult.lean). Otras restricciones son pruebas escritas |
| B70–B74 | Costes, predicción y selección después de ver las propuestas | — | [Retención de clases altas](research/packets/adaptativa/informe.md) revisada en prosa. Siguen abiertas las elecciones arbitrarias |
| B75–B77 | Ampliación a todos los primos, sesgo y bloques | — | [Archivo de investigación](research/historial/entregas.json) |
| H01 | Obtener limsup ≤ 0.36 por esta vía | A02, B01 si se demuestra | Varias implicaciones verificadas. Falta demostrar una hipótesis suficiente |
| C01 | Buscar una familia con exponente fijo o una vía afirmativa para todo k | R01 | Investigación abierta |
| C02 | Estudiar el umbral del centro hasta n/2 | R01 | Obstrucción condicional en Lean y construcción escrita en parejas.md |
| C03 | Liberar primos por debajo de n/2 | R01 | Construcción escrita, implicación en CenterConstruction.lean y ejemplo exacto en Exact71.lean |
| C04 | Calcular el umbral del centro hasta n/4 | C03 | Necesidad en CenterParity.lean, suficiencia escrita en innovacion.md. Igualdad abierta |
| C05 | Superar el coeficiente 1 con el centro hasta n/6 | C04 | Reparto y pesos revisados por separado en sexto.md y coste.md |
| C06 | Limitar las construcciones con cortes variables | C05 | Centro medio bajo SmoothLaw en CenterUniform.lean, centro general por escrito en impares.md |
| C07 | Limitar el parámetro para cualquier centro | C06 | Pesos por paridad y posición en doble.md y doble.py |
| C08 | Admitir más distancias lisas simultáneas | C05 | Construcción escrita en cadenas.md, con dos verificaciones racionales |
| C09 | Añadir distancias dobles al modelo del sexto | C08 | Malla de 120 celdas y 766 registros reproducidos. Transferencia en prosa |
| C10 | Liberar extremos del intervalo de primos | C07 | Supuestos de criba delimitados por escrito |
| C11 | Evaluar la propuesta variacional | C08 | Cálculo del dual y objeciones a la prueba del umbral |
| C12 | Contrastar el extremo de un cuarto | — | Revisión interna del argumento y controles finitos |

H01 por sí solo no implica P02. Un ejemplo que viole B01 tampoco implica P03. Un resultado experimental debe incluir los parámetros, los residuos y un modo de reproducirlo.

En el cierre de la [segunda ronda](RONDA_02.md) se contabilizaron 24 entregas verificadas de 27. P02 y P03 registran el trabajo de formular los enunciados. La resolución de la parte II se contabiliza en C01.

La [tercera ronda](RONDA_03.md) separa las nuevas condiciones necesarias de las construcciones y detalla cuáles de sus hipótesis siguen abiertas.

La [cuarta ronda](RONDA_04.md) incorpora los módulos de coincidencia, el soporte común y la nueva construcción con cadenas. La parte de uniformidad de lisos sigue siendo una prueba escrita.

La [quinta ronda](RONDA_05.md) distingue entre la dispersión de pares formalizada y la estimación más fuerte por curvas. Los certificados de capacidad comprueban las constantes de una prueba analítica escrita.

La [sexta ronda](RONDA_06.md) añade al control de energía los certificados disjuntos de ocho primos, la estimación de pérdidas en una franja móvil y los límites de los argumentos que solo usan perfiles.

La [séptima ronda](RONDA_07.md) conecta las progresiones y los ciclos de los solapamientos, revisa las mejores cotas anteriores y distingue las fases arbitrarias de las aleatorias.

La [octava ronda](RONDA_08.md) incorpora el núcleo de cuadrículas, sus cambios de pareja y un ciclo tras borrados. Se conservan las propuestas aún pendientes de revisión en [el mapa](research/maps/688_map.md).

## Coordinación de la investigación

El [protocolo de investigación](autoresearch.md) organiza los encargos. El proyecto incluye los [comprobadores locales](tools/verification/README.md) necesarios para reproducir los controles técnicos anteriores.

La [novena ronda](RONDA_09.md) fija la longitud del ciclo y verifica su aplicación con la pérdida de masa permitida. Se distinguen las pruebas de familias elegidas al azar de las necesarias para una elección arbitraria.

La [décima ronda](RONDA_10.md) introduce un mensaje por bloques para describir los residuos y una transferencia finita de muestras. El paso [Sample.Tests.holes_lower](SampleChain.lean) se usa con sus hipótesis locales. Las cotas asintóticas de clases propuestas y corregidas se documentan aparte como pruebas escritas.

La [undécima ronda](RONDA_11.md) incorpora las desigualdades condicionales de las etapas de predicción y la [garantía finita para menús ordenados](ForecastChoice.lean). La independencia de las respuestas futuras y el límite de errores se comprueban por separado. [Los límites de la regla por niveles](research/packets/precios/alcance.md) y [los centros compartidos por intervalos](research/packets/dilataciones/alcance.md) tienen revisiones escritas.

## Control local

Ejecutar `bash verificar.sh` en la carpeta del proyecto. La comprobación compila los módulos y revisa sus declaraciones de axiomas. El par que ejecuta los controles registra el resultado junto con la revisión de fidelidad. La ejecución local no requiere Colab, Slurm ni una sesión de Claude.

## Ronda 19 · Revisión de la condición de abundancia de cruces

[RowMass.lean](RowMass.lean) formaliza la desigualdad por filas y [CrossCut.lean](CrossCut.lean) la especializa a grado cuatro. El [dictamen sobre la desigualdad finita](research/reviews/masafila/informe.md) y la [lectura de las firmas antes de ver la prueba](research/statement_checks/lectura19/contraste.md) separan el alcance de las dos verificaciones. La condición de abundancia limitada a coberturas es equivalente a su imposibilidad eventual. El margen lineal de huecos es un resultado cuantitativo separado. No se cierra P02 ni P03.

## Ronda 20 · Rangos de los primos y coincidencias

Los nuevos módulos [TenGrid](TenGrid.lean) y [TenCost](TenCost.lean) prueban las operaciones locales. [TenBands](TenBands.lean), [TenLocal](TenLocal.lean) y [TenMass](TenMass.lean) las conectan con las franjas, las desigualdades asintóticas y la eliminación de posiciones. [TenGroups](TenGroups.lean) y [TenSets](TenSets.lean) distinguen el número de posiciones y el de conjuntos no etiquetados. El [contraste de las firmas](research/statement_checks/lectura20/contraste.md) se realizó en dos etapas con los tipos importados como lemas. Las variantes para once primos tienen pruebas escritas. No se cierra P02 ni P03.

## Ronda 21 · Dos familias anidadas de once

[ElevenPrefix](ElevenPrefix.lean), [ElevenColumns](ElevenColumns.lean) y [ElevenCost](ElevenCost.lean) prueban el recuento por máximos. [ElevenNumber](ElevenNumber.lean) comprueba las dos elecciones de parámetros, [ElevenStair](ElevenStair.lean) y [ElevenBandCost](ElevenBandCost.lean) controlan las masas. [ElevenMass](ElevenMass.lean) suma las desigualdades con un conjunto de posiciones excluido. [ElevenSets](ElevenSets.lean) cuenta conjuntos sin repeticiones. La misma asignación y el mismo conjunto excluido sirven para las dos familias de [eventual_eleven_sets](ElevenSets.lean#L101). La [lectura independiente](research/statement_checks/lectura21/contraste.md) documenta el contraste de firmas y los límites del resultado.

## Ronda 22 · Trasladar una selección de ternas

La [ronda 22](RONDA_22.md) añade ocho módulos. [AnchorTriples](AnchorTriples.lean), [AnchorTranslation](AnchorTranslation.lean) y [AnchorTail](AnchorTail.lean) forman el núcleo de los recuentos y los traslados. [AnchorFibers](AnchorFibers.lean) inyecta las ternas en ternas ordenadas para agrupar por las dos primeras etiquetas. [AnchorAverage](AnchorAverage.lean) prueba la desigualdad dual y la suma de errores. [AnchorSelect](AnchorSelect.lean) separa las traslaciones de masa excesiva. [AnchorPair](AnchorPair.lean) maneja dos residuos independientes por el teorema chino del resto. [AnchorCriterion](AnchorCriterion.lean) da el criterio finito de existencia.

El [primer contraste](research/statement_checks/lectura22/contraste.md) y el [segundo](research/statement_checks/lectura22b/contraste.md) se hicieron por separado. El término cuadrático se expresa con las funciones indicadoras centradas de las ofertas, sin formular la conservación buscada como hipótesis. Las condiciones numéricas y la estimación de operador siguen presentes en el tipo de la selección final. La prueba escrita de criba no se da por formalizada en esta ronda.

## Ronda 23 · De una condición de listas al exponente

La [ronda 23](RONDA_23.md) cierra la parte de la deducción que antes usaba dos hipótesis auxiliares. La condición [Lists](MenuData.lean) exige la existencia de listas y el tope sobre todas sus selecciones admisibles. Obtener ese tope sigue siendo el problema matemático de esta vía.

* [SieveGrid](SieveGrid.lean), [SievePerturb](SievePerturb.lean), [SieveNodes](SieveNodes.lean), [SieveMenus](SieveMenus.lean), [SieveQuadratic](SieveQuadratic.lean) y [SieveConclusion](SieveConclusion.lean) dan la cota de criba y la aplican al [criterio de traslado](AnchorCriterion.lean). La [lectura de B-181](research/statement_checks/lectura23/contraste.md) distingue la suma finita de una media esperada.
* [MenuScale](MenuScale.lean), [MenuData](MenuData.lean), [MenuLimits](MenuLimits.lean), [MenuMargin](MenuMargin.lean), [MenuLoss](MenuLoss.lean), [MenuCapacity](MenuCapacity.lean), [MenuNumber](MenuNumber.lean) y [MenuTarget](MenuTarget.lean) controlan las potencias, redondeos y márgenes, y obtienen las consecuencias condicionales para 24 y 49. La [lectura de B-187](research/statement_checks/lectura23b/contraste.md) verifica la formulación con límite superior y el sentido del resultado para pocos huecos.

El [registro de reproducción](research/lean/344-serial.log) cubre los 344 módulos y contiene el control externo de 503 declaraciones seleccionadas. La [auditoría desde la fuente](AUDITORIA.md) comprueba 1.789 teoremas públicos. La lectura independiente de los tipos se hizo aparte de ambos controles.

## Ronda 24 · Del coste de una clase a un margen global

[B-194](research/packets/recupera_lean/informe.md) y [B-198](research/packets/penalizacion_lean/informe.md) aportan 126 teoremas nuevos en 26 módulos. La [explicación de la ronda](RONDA_24.md) distingue entre la elección de las listas, las condiciones finitas de muestreo y parada y la hipótesis abierta de separación del mínimo.

* [RecoverBound](RecoverBound.lean), [RecoverDeficit](RecoverDeficit.lean) y [RecoverCriterion](RecoverCriterion.lean) dan el factor cinco, el paso de 16 a $7/2$ en las subfamilias y una comparación por suma de déficits. La [lectura en dos fases](research/statement_checks/lectura24/contraste.md) precisa qué elección es simultánea y el caso de las palabras de peso cero.
* [PricePoint](PricePoint.lean) y [PriceSquare](PriceSquare.lean) controlan todos los grados. [PriceMean](PriceMean.lean), [PriceStop](PriceStop.lean) y [PriceFactor](PriceFactor.lean) deducen el factor $39/25$ con errores explícitos. [PriceFamily](PriceFamily.lean), [PriceLimit](PriceLimit.lean) y [PriceTarget](PriceTarget.lean) transfieren a la cota del exponente una hipótesis sobre cada mezcla. La [lectura independiente](research/statement_checks/lectura24b/contraste.md) contrasta los cuantificadores y la hipótesis que permanece abierta.

El [registro del núcleo de Lean](research/lean/370-serial.log) cubre los 370 módulos y un segundo control de axiomas en 629 declaraciones seleccionadas. La [auditoría desde la fuente](AUDITORIA.md) comprueba 1.915 teoremas públicos. Los argumentos de muestreo y el coste de la decodificación se documentan aparte de las implicaciones de Lean.

## Ronda 25 · La primera opción y el exponente

En [B-210](research/packets/primera_lean/informe.md) se incorporan 55 teoremas en trece módulos. [FirstSite](FirstSite.lean), [FirstIdentity](FirstIdentity.lean) y [FirstRound](FirstRound.lean) separan el coste de atravesar la unión inferior, las repeticiones y el error de contar parejas. [FirstChoice](FirstChoice.lean) y [FirstFinite](FirstFinite.lean) permiten elegir simultáneamente los mínimos de todos los primos superiores.

[FirstBound](FirstBound.lean), [FirstInteger](FirstInteger.lean), [FirstCost](FirstCost.lean) y [FirstRatio](FirstRatio.lean) dan el coeficiente por tramos y el resto de masas. [FirstLoss](FirstLoss.lean) permite pasar al límite con dos bandas fijas. [FirstLimit](FirstLimit.lean) da la equivalencia de márgenes positivos. [FirstBands](FirstBands.lean) y [FirstTarget](FirstTarget.lean) demuestran la transferencia al exponente, con sus hipótesis explícitas.

Se conservan la [revisión en dos fases y el anexo](research/statement_checks/lectura25/contraste.md), la [reproducción de los 383 módulos y control de 684 declaraciones](research/lean/383-serial.log) y la [auditoría desde la fuente](AUDITORIA.md). En la ronda se llegó a 1.970 teoremas públicos. La [explicación de la ronda](RONDA_25.md) distingue los coeficientes condicionales y los resultados de revisión escrita que no forman parte del código Lean.

## Ronda 26 · Tres grupos y las parejas de la mitad superior

[B-219](research/packets/armonica_lean/informe.md) añade 55 teoremas en quince módulos. [HarmonySite](HarmonySite.lean), [HarmonyUpper](HarmonyUpper.lean) y [HarmonySharp](HarmonySharp.lean) separan los términos de la desigualdad local y prueban la optimalidad del factor $5/2$ en esa familia de desigualdades. [HarmonySum](HarmonySum.lean), [HarmonyScore](HarmonyScore.lean) y [HarmonyPick](HarmonyPick.lean) permiten sumar e identificar la mejor clase por primo. [HarmonyBands](HarmonyBands.lean), [HarmonyFrame](HarmonyFrame.lean), [HarmonyLimit](HarmonyLimit.lean), [HarmonyCut](HarmonyCut.lean) y [HarmonyTarget](HarmonyTarget.lean) dan la conclusión sobre el exponente bajo un déficit uniforme. [HarmonyRange](HarmonyRange.lean), [HarmonyGreedy](HarmonyGreedy.lean), [HarmonyReach](HarmonyReach.lean) y [HarmonyBarrier](HarmonyBarrier.lean) delimitan lo que puede conseguir ese criterio. Véase la [lectura independiente de las declaraciones y pruebas](research/statement_checks/lectura26/contraste.md).

[B-226](research/packets/parejas_lean/informe.md) añade 47 teoremas en ocho módulos. [UpperWitnessDeal](UpperWitnessDeal.lean) y [UpperWitnessPairs](UpperWitnessPairs.lean) exigen un solo reparto de los testigos. [UpperWitnessPrice](UpperWitnessPrice.lean), [UpperWitnessGain](UpperWitnessGain.lean) y [UpperWitnessFinite](UpperWitnessFinite.lean) relacionan los precios y las parejas. [UpperWitnessBands](UpperWitnessBands.lean), [UpperWitnessLimit](UpperWitnessLimit.lean) y [UpperWitnessNumbers](UpperWitnessNumbers.lean) dan cotas numéricas bajo las hipótesis de perfil. El [dictamen sobre los tipos](research/statement_checks/lectura26b/contraste.md) indica cuáles se necesitan para cada resultado.

Al concluir esta ronda se han auditado [2.072 teoremas en 406 módulos](AUDITORIA.md). Se ha completado la [reproducción independiente](research/lean/406-serial.log) con 786 controles de axiomas. La [separación de exponentes](research/packets/brecha_entera/alcance.md) tiene revisión matemática escrita. La verificación que aparece en esta ronda no comprende su prueba asintótica.

## Ronda 27 · Separación de los exponentes y número de huecos

[B-233](research/packets/dual_lean/informe.md) añade 45 teoremas en once módulos. [DualStrict](DualStrict.lean) proporciona la alternativa para la cobertura fraccionaria. [FractionalBand](FractionalBand.lean) y [FractionalCut](FractionalCut.lean) definen el exponente y tratan el supremo, también si no hay exponente positivo factible. En [DualCut](DualCut.lean) se obtiene una distribución de probabilidad en los enteros del intervalo que impide cubrir en el corte extremo. La [revisión de las definiciones](research/statement_checks/lectura27/contraste.md) distingue entre la elección de ese certificado y la minimización de su coste.

[B-234](GapMoment.lean) controla el tercer momento y [B-235](GapTranslate.lean) permite trasladar simultáneamente todas las clases sin mover los pesos. [B-236](research/packets/brecha_lean/informe.md) los aplica a [un criterio finito](GapFinite.lean) y al [coste de bajar el corte](GapBudget.lean). El [límite fraccionario](GapRange.lean), las [estimaciones en una banda](GapBound.lean) y [el coste asintótico](GapScales.lean) llevan al [resultado general](GapProof.lean). [GapResult](GapResult.lean) exhibe un mismo corte con factibilidad fraccionaria e imposibilidad entera y conserva una cota por el número de sitios sin cubrir para cada asignación. Estas tres aportaciones reúnen 56 teoremas en 19 módulos. [Lectura sin las pruebas y dictamen posterior](research/statement_checks/lectura27b/contraste.md).

La separación cuantitativa formalizada vale para cualquier $\rho>3/e-1$ fijo, sin umbral efectivo para $n$. El [resultado escrito de la ronda 26](research/packets/brecha_entera/alcance.md) es más fuerte. La [auditoría completa](AUDITORIA.md) identifica las declaraciones comprobadas en esta versión.

En [la reproducción independiente con leanchecker](research/lean/436-serial.log) pasaron los 436 módulos y los 887 controles de axiomas. El núcleo comprueba el contenido matemático de las declaraciones. Su correspondencia con el enunciado publicado de Erdős se revisa aparte, como detallan las lecturas anteriores.

## Ronda 28 · La potencia exacta y la criba en la franja móvil

Se integraron 137 teoremas en 46 módulos adicionales. El [primer contraste de enunciados](research/statement_checks/lectura28/contraste.md) cubre los dos criterios de [MixTransfer](MixTransfer.lean). La cota de ternas de su segunda variante se pide para toda elección, incluidas las trasladadas.

[JumpPrice](JumpPrice.lean), la [estimación de la suma ponderada](research/packets/suma_prima/alcance.md) y la [sumación parcial](research/packets/abel_primos/alcance.md) permiten trabajar en el propio extremo fraccionario. [MobileHoles](MobileHoles.lean) cuenta los huecos y [CutEstimateScale](CutEstimateScale.lean) controla la posición de dicho extremo. [ShortSieve](ShortSieve.lean) y [SieveMass](SieveMass.lean) permiten estimar el número de primos en el intervalo que se incorpora al bajar el corte. [SieveSlice](SieveSlice.lean) cierra el coste requerido por [PassStep](PassStep.lean).

[EdgePower](EdgePower.lean) y [EdgeCoeff](EdgeCoeff.lean) ensamblan la prueba para todo $n$ suficientemente grande. [EdgeResult](EdgeResult.lean) incluye las clases enteras y la existencia de una cobertura con fracciones para cada corte en la ventana indicada. El [segundo contraste](research/statement_checks/lectura28b/contraste.md) distingue ese resultado de la [interfaz que recibe una cota sobre ternas](EdgeTrim.lean). La prueba finita [por copias de las filas](research/packets/copias_filas/alcance.md) y su aplicación escrita a la interfaz siguen sin formalizar.

La [auditoría completa](AUDITORIA.md) comprueba 2.310 teoremas públicos. En la [reproducción con leanchecker](research/lean/482-serial.log) pasaron 482 módulos y 1.024 controles de axiomas. El resultado formal no incluye umbral efectivo para $n$ ni una mejora de primer orden.

## Ronda 29 · Investigación escrita

Se mantuvieron las fuentes formales de la ronda 28. El [resumen](RONDA_29.md) distingue los resultados escritos de los que ya tenían comprobación formal.

## Ronda 30 · Del cubo a un corte inferior a 0,36

Las [comprobaciones finitas](research/lean/515-serial.log) se integraron antes de la implicación asintótica. El [contraste de tipos](research/statement_checks/lectura30/lectura.md) de esta última fija la hipótesis sobre una clase por primo en los intervalos de tamaño $8^j$. La [lectura independiente](research/reviews/lectura_cubo341/informe.md) abarca el encadenamiento de las 18 declaraciones de los siete módulos. [SeventhResult](SeventhResult.lean) deduce los huecos, la exclusión de la cobertura y la cota del límite superior bajo esa hipótesis. Demostrar la hipótesis sigue pendiente.

La [auditoría completa](AUDITORIA.md) recompiló los 522 módulos con avisos tratados como errores y comprobó los axiomas de los 2.537 teoremas públicos. En la [reproducción en serie](research/lean/522-serial.log) pasaron los 522 módulos y 1.182 controles de axiomas. La herramienta comprueba la prueba de cada enunciado formal. El contraste con la pregunta de Erdős es una revisión independiente del enunciado.

## Ronda 31 · Cualquier proporción positiva en una franja admisible

Los [nueve módulos](research/lean/9-fraccion.log) nuevos separan la fracción mínima sobre clases arbitrarias, su traslado a la pérdida de la familia efectiva y las instancias numéricas. La [selección de enunciados](research/statement_checks/lectura31/tipos.txt) se obtiene con el [extractor](research/statement_checks/lectura31/extraer.py). Se han comprobado por separado en el núcleo e incorporado a la [auditoría](AUDITORIA.md). La [lectura previa](research/statement_checks/lectura31/lectura.md) y el [dictamen](research/reviews/lectura_fraccion356/informe.md) son favorables. La [reproducción en serie](research/lean/531-serial.log) ha pasado para los 531 módulos y 1.225 declaraciones seleccionadas. La auditoría completa ha comprobado los 2.580 teoremas públicos.

## Ronda 32 · El divisor fijo y el tamaño de las raíces

Las [51 declaraciones nuevas](research/lean/9-divisor.log) de B-363 comprueban la fórmula exacta del mínimo, la equivalencia del criterio sobre una franja y dos condiciones suficientes sobre el divisor completo. El [informe](research/packets/divisor_fijo_lean/informe.md) separa las cotas uniformes pendientes de las implicaciones verificadas. En la lectura previa se usan los [tipos](research/statement_checks/lectura32/tipos.txt) y las [premisas](research/statement_checks/lectura32/premisas.txt).

La [lectura previa](research/statement_checks/lectura32/lectura.md) y el [dictamen independiente](research/reviews/lectura_fijo363/informe.md) son favorables. El [manifiesto](research/statement_checks/lectura32/revision.sha256) fija las 166 fuentes locales del cierre de importaciones y doce archivos de apoyo. La objeción al control auxiliar de §6 quedó resuelta sin modificar las declaraciones.

La [reproducción conjunta](research/lean/540-serial.log) pasó para los 540 módulos y 1.276 declaraciones seleccionadas. La auditoría desde la fuente recompiló los 540 módulos y comprobó los axiomas de los 2.631 teoremas públicos.

## Ronda 33 · Criba de tuplas admisibles

El [alcance de B-369](research/packets/tuplas_lean/alcance.md) precisa las dos premisas alternativas que darían una mejora hasta $0.367873$. Se han compilado diez módulos, con catorce definiciones y 45 teoremas nuevos. El [registro por módulo](research/lean/10-tuplas.log) contiene los axiomas y las reproducciones del núcleo. La [primera lectura](research/statement_checks/lectura33/lectura.md) quedó fijada antes de abrir el resto de fuentes al lector. El [dictamen](research/reviews/lectura_tuplas369/informe.md) confirma el alcance condicional. El [manifiesto](research/statement_checks/lectura33/revision.sha256) incluye las 167 fuentes de Lean del cierre local de importaciones.

La [reproducción conjunta](research/lean/550-serial.log) pasó en los 550 módulos y en los controles de axiomas de 1.321 declaraciones seleccionadas. No se usó la opción de comparación automática de enunciados. La lectura independiente figura arriba. Queda pendiente la auditoría completa desde la fuente. La compilación de la entrega individual emitió un aviso de Lake sobre el sistema de módulos en el primer archivo, sin errores de elaboración.
