# Precisiones de B-85

Estas notas recogen las observaciones de la [revisión de Opus](../../reviews/lectura/informe.md). Se puede cotejar el [original revisado](informe.md) con los nueve archivos de la versión congelada.

* En la partida completa se anuncia cada primo admisible **exactamente una vez**. La respuesta se compara como residuo módulo $p$. El orden puede cambiarse sobre la marcha. Las etiquetas que la regla de §6 ignora reciben la propuesta cero.
* La estimación general de los errores se vuelve trivial para cobertura completa si $c\le e^{-2}$, ya que el término principal de la derecha alcanza entonces la masa total. La mejora de interés se da en $9/25$ y en el límite $1/e$.
* La cota del módulo de cada incremento para una fila $T$ pendiente utiliza (2) con la etiqueta de $T$ como primer argumento. Para $0\le a,b\le m$ se usa $(a-b)^2\le m|a-b|\le m(a+b)$. Los dos signos se tratan mediante $\sum(a+b)=2\sum b+\sum(a-b)\le 2t+|\sum(a-b)|$.
* En las pruebas de la regla se incluyeron tanto respuestas elegidas para discrepar como respuestas dadas por asignaciones fijas. El primer control redondea hacia arriba el término logarítmico del análisis y trabaja con $\delta=1/3$. El [programa independiente](../../reviews/lectura/scripts/control_revisor.py) usó el logaritmo natural y varios valores de $\delta$. Su [repetición](../../reviews/lectura/repeticion.log) detectó el fallo introducido y pasó 516 recorridos sin esa alteración.
* La prueba matemática no da un exponente estrictamente menor que $1/e$ para el problema general. Se trata de una restricción que se aplicaría a todas las coberturas en esos regímenes, sin afirmar su existencia.
