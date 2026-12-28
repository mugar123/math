# Erdős 688 · Una estrategia que conserva las posiciones

[Incidencia 2](https://github.com/mugar123/math/issues/2) · [Objetivo y fuentes](../../erdos/688/docs/STATE.md) · [Reducción principal](d/relleno.md) · [Verificación](verificacion.md)

[Segundo ensayo sobre D11 determinista](sesion2/README.md) · Caso polinómico demostrado. Persiste la cuestión del signo para las fases generales.

[Primer ensayo con pesos fraccionarios y selección de progresiones completas](sesion1/README.md) · El caso adversario sigue abierto.

**Decisión del 28 de diciembre de 2026.** Cerramos el programa de recuentos locales de solapamientos. Proponemos un ensayo global. La mejor cota general del proyecto sigue siendo $`\limsup\varepsilon_n\le 1/e`$. Las dos preguntas de Erdős siguen abiertas.

## Por qué cambiamos

Una progresión queda determinada en todo el intervalo en cuanto se conoce uno de sus aciertos. En el [perfil inspirado en los registros de Martini](../erdos-688-dos-franjas/retornos/contraste/perfiles.md), la tabla abstracta permite mover etiquetas hasta cubrirlo todo. Con los mismos datos, la proporción mínima de huecos entre las realizaciones auténticas tiende al [8,63 %](../erdos-688-dos-franjas/retornos/c/revision_perfiles.md). Esa cifra pertenece a **ese perfil**. El otro [contraejemplo sobre retornos largos](../erdos-688-dos-franjas/retornos/c/anexo.md) explica por qué aumentar la longitud de las observaciones locales tampoco bastaba.

Usaremos la posición de cada acierto y el hecho de que una clase se repite con exactamente el mismo paso. La primera pregunta es si una elección de clases grandes puede dejar huecos que se ajusten demasiado bien a las clases pequeñas. Una desigualdad de Fourier permite probar a la vez todas las elecciones de las pequeñas.

## Qué haríamos primero

1. **Fijar las clases grandes.** Escoger una clase completa por primo de $`(n^{.50},n^{.60}]`$. Marcar con uno las posiciones que cubren. Esa lista de ceros y unos es $`U`$. Si las clases ya desperdician una proporción fija de incidencias, se obtiene la ganancia necesaria. Solo preocupan las que desperdician una proporción que tiende a cero.
2. **Asignar pesos a algunos huecos.** Se mantienen los unos y se permiten pesos entre cero y uno donde había ceros. Estos pesos son un recurso de la prueba. Se penaliza tanto el peso añadido como la intensidad de las periodicidades que quedan para los primos de $`(n^{.368},n^{.39}]`$. El [coste R1](d/relleno.md) se calcula antes de elegir ningún residuo pequeño.
3. **Comparar con un umbral.** Para la primera pareja de franjas, el umbral exacto es $`ab=\log(.39/.368)\log(.60/.50)=.01058628\ldots`$. Conseguir un margen fijo por debajo en **todas** las elecciones altas relevantes implicaría una mejora estricta de $`1/e`$. Los pesos dan una cota superior del coste y [una onda periódica da una inferior](d/relleno.md#2-cómo-medir-si-el-relleno-ayuda).
4. **Intentar primero una regla explícita.** Proyectar $`U`$ sobre las frecuencias pequeñas. Añadir peso en los huecos donde esta proyección sea suficientemente negativa. La [fórmula CR1](c/revision_relleno.md) proporciona la desigualdad que hay que demostrar para saber si compensa.

## Qué ha pasado ya las pruebas de diseño

| Prueba | Resultado | Límite |
|---|---|---|
| [Separación del grado](a/informe.md) | La suma con multiplicidad tiene señal despreciable en todas las frecuencias bajas para estas franjas. | Al quedarse con los sitios cubiertos se puede perder esa ventaja. |
| [Picos grandes](c/revision_a.md) | Las amplitudes desde $`2n^{.195}`$ contribuyen $`o(1)`$ al término pertinente. | Entre un nivel fijo y ese umbral queda la estimación difícil. |
| [Ejemplo que bloquea la prueba sin pesos](c/revision_relleno.md) | En otra máscara artificial que alcanza el umbral sin relleno, CR1 garantiza un margen de al menos $`.000145\ldots`$ en el coste. | El ejemplo muestra que el cambio de método tiene efecto. Falta el peor caso aritmético. |
| [Mezcla con fases genuinas](a/revision_b.md) y [control de B](b/revision_c.md) | Falla la propuesta de aproximar toda la máscara en norma dos con el presupuesto y el margen ensayados. La separación espectral sobrevive. | La pérdida de la mezcla es fija. No refuta una afirmación limitada a pérdidas que tienden a cero. |
| [Transferencia en Lean](d/JointClip.lean) | Cuatro lemas comprueban las desigualdades finitas que permiten combinar franjas y usar pesos sin duplicar la pérdida. | El análisis de Fourier, el límite y la desigualdad objetivo siguen fuera de Lean. |

## Ensayo propuesto para cuatro participantes

| Participante | Trabajo en paralelo | Resultado que se pide |
|---|---|---|
| A | Atacar la regla CR1 para fases altas adversarias, usando las progresiones completas. | Una cota uniforme sobre las amplitudes intermedias o una familia auténtica que refute la regla. |
| B | Construir pesos factibles en R1 con la primera actualización o con [la iteración acotada](d/relleno.md#3-un-ensayo-reproducible-con-precisión-uniforme). | Una disminución demostrada del coste para una clase de máscaras definida por una propiedad necesaria en el régimen crítico. |
| C | Intentar refutar R3 mediante el certificado inferior R4. | Una familia genuina con desperdicio tendente a cero y coste al menos $`ab-o(1)`$, o una restricción cuantitativa sobre cualquier familia que lo consiga. |
| D | Confrontar ambos certificados en las mismas familias, con las mismas franjas y normalizaciones. | Probar que la restricción de C activa la construcción de A o B, o localizar el paso que falla. Verificar los lemas de transferencia reutilizables. |

Los cuatro comparten los testigos y se revisan por parejas. El primer dictamen compara un límite inferior y otro superior para **la misma cantidad**. Una refutación de CR1 afecta a una regla concreta. La de R3 en estas franjas requiere el certificado inferior, incluso permitiendo todos los pesos admisibles.

**Continuaríamos** si aparece una ganancia uniforme en un régimen adversario necesario, con una forma de cubrir el régimen restante. **Pararíamos** si solo se resuelven centros, elecciones aleatorias o picos ya controlados, o si el primer paso presupone la misma separación que se busca. Se excluyen del plan ampliar tablas, alargar ventanas y optimizar $`Q/V`$.

## Qué daría respecto a 0,36

Una sola pareja en la primera estimación de [D4](d/criterio.md) tiene un límite de rendimiento de $`.3640055\ldots`$. Se propone usarla para decidir si hay una ganancia real. Después pueden combinarse [tres parejas de franjas](d/criterio.md#4-dos-escalones-y-sus-límites) con [un único presupuesto por posición](d/relleno.md#4-cómo-conservar-la-opción-de-036). Si el coste conjunto se acotara por una cuarta parte de la suma de las tres aportaciones brutas, resultaría $`\limsup\varepsilon_n\lt .359944`$. El cuarto es una meta suficiente **sin demostrar**. Una mejora cualitativa en una pareja no implica el resultado conjunto.

[Comparación con el archivo y verificaciones](verificacion.md) · [Cierre de la vía anterior](../erdos-688-dos-franjas/retornos/README.md)
