# Ronda 18 · Reparación de huecos y distribución de los cruces

**26 de diciembre de 2026.** La cota general demostrada en el proyecto sigue siendo $\limsup \varepsilon_n\le 1/e$. La parte I y la parte II continúan abiertas. La mejora obtenida en esta ronda afecta al número de huecos que basta poder reparar al cambiar el exponente.

## 1. Qué cantidad ha mejorado

Sea $h_n(a)$ el menor número de huecos posibles si podemos usar los primos $n^a<p\le n$, con una clase por primo. Sea $Q=n/\log n$. Supongamos que una elección concreta deja $h$ huecos. Al pasar de $a$ a $b<a$, podemos incorporar los primos $n^b<p\le n^a$ y reasignar parte de las clases anteriores.

El [argumento de centros y dilataciones](research/packets/centrodil/informe.md) con su [revisión y alcance](research/packets/centrodil/alcance.md) da, para cada pareja fija $0<b<a<1$, un factor $0<s<b/a$ tal que

$$h_n(b)\ \le\ \max\{0,(s+o(1))h-(1-s+s\log s+o(1))Q\}.$$

Los errores son uniformes en la elección inicial. Por tanto basta $h\le c Q$ para una constante fija $c<\Phi(s)=1/s-1+\log s$ y tamaños suficientemente grandes. La mejora es estricta para cada pareja fija, sin afirmar un margen uniforme al variar los exponentes.

| Diseño al pasar de 0,36 a 0,18 | Umbral $\Phi$ para $h/Q$ | Evidencia al integrar esta ronda |
|---|---:|---|
| Nuevas clases independientes | $1-\log 2\approx0{,}30685282$ | [Regla de reparación anterior](research/packets/reparar/alcance.md) |
| Centro compartido en $(1/4,1/3]$ | Entre 0,30721264 y 0,30721266 | [Cálculo y prueba escrita revisada](research/packets/centrodil/alcance.md), con entradas analíticas externas |
| Centro para la franja entera | Propuesta superior a 0,316060 | [Cálculo de B-141](research/packets/alturaoptima/informe.md) y [transferencia condicional en Lean](DilationNumber.lean). La optimalidad es otra afirmación. |

En la segunda fila $\lambda=\log(4/3)$ y $s=\tfrac23(1-\lambda+\lambda^2/2-\lambda^3/6)$. La [estimación de uniformidad](research/packets/franjadiv/alcance.md) usada en la prueba escrita depende de resultados de [Teräväinen](https://arxiv.org/abs/2610.03707v2) y de las referencias allí especificadas. La hipótesis cuantitativa no queda formalizada en Lean. El [argumento alternativo por concatenación](research/packets/concatenar/informe.md) está pendiente de revisión.

**Qué faltaría para la parte II.** Si un exponente positivo fijo permitiese llegar a $O(n/\log n)$ huecos para tamaños arbitrariamente grandes, podríamos elegir un corte menor y reparar esos ejemplos. Falta construir tales asignaciones o excluirlas en la generalidad requerida. Las cifras de la tabla no son nuevas cotas de $\varepsilon_n$.

## 2. Qué comprueba Lean

La nueva elección se modela por una distribución finita. No se presupone que los residuos de una muestra sean independientes. Se exige que una misma distribución controle, para todo punto, su probabilidad de sobrevivir y, para cada una de las primeras $K$ capas de primos antiguos, el número medio de filas liberadas. El umbral para $n$ puede depender de $K$ y de la tolerancia, y precede a la elección inicial de clases.

| Módulo | Paso |
|---|---|
| [DilationPart](DilationPart.lean) | Apartar los huecos que exceden la reserva y reasignar las filas liberadas. |
| [DilationDeal](DilationDeal.lean) | Escoger una realización con un saldo favorable antes de tomar la parte positiva. |
| [DilationLayers](DilationLayers.lean) | Precisar la hipótesis simultánea de distribución y sumar capas disjuntas. |
| [DilationBound](DilationBound.lean) | Pasar de la suma finita a la expresión asintótica, con un error positivo arbitrario. |
| [DilationThreshold](DilationThreshold.lean) | Convertir un descenso estricto de $s$ en una mejora del umbral. |
| [DilationNumber](DilationNumber.lean) | Certificar los umbrales suficientes 0,307212 y 0,316060 bajo las leyes correspondientes. |

La [lectura independiente de las firmas](research/statement_checks/lectura18/contraste.md) confirma que el último teorema es una implicación sobre el **mismo** $n$. El tipo conserva la hipótesis de distribución y la premisa de que la cobertura inicial tenga pocos huecos.

## 3. Obstáculos que subsisten

**Redondeo.** La [construcción B-136](research/packets/residuoexacto/alcance.md) da el conjunto completo de huecos $H$ de una asignación concreta para los primos $\lfloor\exp((\log n)^{7/10})\rfloor<p\le n/2$. Al usar los primos restantes $n/2<p\le n$, el óptimo fraccional es $|H|$ y el entero es $|H|-\lfloor n\exp(-5\sqrt{\log n})\rfloor$. La elección inferior queda fijada. El resultado no impide que otra elección sea mejor. La [extensión hasta una escala de Dickman](research/packets/listacritica/informe.md) se evalúa por separado.

**Solapamientos.** [B-146](research/packets/medidafilas/informe.md) propone una restricción para residuos arbitrarios, incluso al elegir una función de prueba distinta por fila. Si los cruces se concentran en pocas posiciones, habría que detectarlos con funciones de bajo coste. Una buena aproximación en promedio sobre todos los enteros podría perder casi todos los cruces. Esta distinción guía la [investigación siguiente](docs/research/bottleneck-brief.md).

## 4. Comprobaciones y método

El [índice de Lean](AUDITORIA.md) recoge 1553 teoremas públicos en 305 módulos, 30 teoremas más que en la [ronda 17](RONDA_17.md). La [reproducción serial](research/lean/305-serial.log) comprobó los 305 módulos y, por separado, los axiomas de 267 declaraciones, entre ellas las 30 nuevas. Las pruebas utilizan como máximo los tres axiomas estándar. El [cuaderno](Erdos688.ipynb) contiene 134 celdas, 66 de código ejecutadas. El control completo de esta ronda reprodujo 104 paquetes de cálculo y cotejó 49 expedientes de revisión. Las [fuentes analíticas](research/prior_work/centros-y-franjas.md) se identifican por versión y por la hipótesis que aportan.

El [protocolo local](autoresearch.md) adopta la guía de agentes de Erdős 99 para el problema 688. Las investigaciones se distribuyen en ramas aisladas. Los [comprobadores](tools/verification/README.md) funcionan desde la propia carpeta. Los informes independientes, los certificados finitos y las pruebas Lean se conservan por separado. El [estado](docs/STATE.md) registra las decisiones matemáticas.
