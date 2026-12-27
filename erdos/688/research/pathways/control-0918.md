# Revisión de líneas y dos preguntas precisas

26 de diciembre de 2026, 09:18 UTC. [Mapa](../maps/688_map.md), [criterios de avance](../maps/688_stop.md), [antecedentes](../prior_work/revision-0802.md), [enunciado](../statement_checks/parte-II.md) y [trabajo sobre las franjas](control-0837.md).

Tras [R136](../reviews/listaentera/informe.md) y [R140](../reviews/tipouno/informe.md) se superan las catorce horas de tiempo agregado registrado en encargos de todo el proyecto con medidas de duración. Los trabajos solapados suman sus duraciones. La cifra no mide el tiempo restante ni doce horas de una línea individual. La [regla de avance](../maps/688_stop.md) se aplica de forma conservadora. La parte de la investigación sobre el límite general tiene ahora dos equivalencias verificadas adicionales y una condición de reparación cuantitativa, sin nueva cota superior de primer orden. Quedan abiertas las premisas P, L y W, al igual que las partes I y II. El paso decisivo de la equivalencia por huecos todavía exige probar o negar una cota $O(n/\log n)$ al corte de exponente positivo fijo en una sucesión infinita.

La estimación de tipo I para la reparación motiva volver a W por una razón distinta de buscar ciclos o ventanas. Se puede preguntar si el desplazamiento arbitrario de cada progresión deja intacto el descenso sobre nilsecuencias polinómicas. Una reducción nueva controlaría las pruebas de complejidad fija para la distribución de los puntos de solapamiento, incluso cuando dicha distribución se concentra en un conjunto de densidad cero. B-146 debe separar esto de la necesidad, mucho más fuerte, de excluir la concentración en cualquier conjunto pequeño.

El ejemplo de redondeo de B-136 se ha revisado para $y=\lfloor\exp((\log n)^{7/10})\rfloor$. La variación de B-147 altera la escala principal del número de enteros lisos que hay que borrar. Si se alcanza $\rho(\log n/\log y)=\kappa/\log n$ con $\kappa>0$ fijo, la dificultad de redondear una asignación dada aparecerá en el mismo orden del corte que las construcciones conocidas. El resultado nunca debe extrapolarse a todas las asignaciones.

Un autor por vía, hasta 50 minutos para un primer argumento y su control. Se mantiene la revisión ciega para los avances comprobables. Una nueva ronda en una vía necesita una diferencia matemática explícita. Las pruebas sobre redondeo no se computan como solución de W.

