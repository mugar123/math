# Octava ronda · Una red de cuadrículas y ciclos

**Resultado principal.** Si una elección de clases para el corte $9/25$ deja como máximo $n/50000$ huecos, para $n$ suficientemente grande tiene que contener una red de cuadrículas. En cada posición de esa red coinciden cuatro cuadrículas con solo esa posición en común. La red admite ciclos incluso después de borrar hasta $n/250000$ contactos. [Lean verifica la afirmación con sus cuantificadores](GridCycle.lean).

El resultado da una condición que habría que descartar para llegar a $0,36$. **La mejor cota superior general verificada aquí sigue siendo $1/e$.** Las dos preguntas originales continúan abiertas. La [búsqueda de antecedentes](research/prior_work/688.md) y su [contraste más reciente](research/prior_work/revision-2600.md) no encontraron un cierre. Hubo fuentes que no se pudieron consultar.

## 1. Qué se ha demostrado en Lean

Fijamos $K\ge 0$. Existe una elección de constantes positivas $A,B,D$ que sirve para cada separación fija $T$ a partir de cierto $n$. El umbral puede depender de $T$. Elegimos una clase por primo $n^{9/25}<p\le n$. Se permiten las siguientes excepciones.

* Hasta $n/50000$ enteros de $[1,n]$ pueden quedar sin cubrir.
* Se puede retirar un conjunto de etiquetas $E$ con $\sum_{p\in E}1/p\le 1/5000$ del recuento de primos pequeños. La segunda etiqueta de una pareja puede ser un primo admisible cualquiera cuando así lo permite la definición de fila.
* Pueden prohibirse hasta $K\sqrt n$ posiciones del intervalo al construir la red.

La [red de incidencias](GridCore.lean) tiene al menos $21n/10^6$ incidencias de parejas y posiciones. Llamamos $S$ al conjunto de posiciones que aparecen en ella. Se tiene $n^4\le D|S|^7$. Por cada posición de $S$ pasan al menos ocho de las clases pequeñas admitidas fuera de $E$.

Una incidencia con pareja $(p,q)$ en $z$ lleva una [cuadrícula de nueve enteros](GridShape.lean) de la forma
$$
 \{x+i d+j g:0\le i,j\le2\},\qquad
 pq\mid d,\quad pq\mid g,\quad 0<d\le A pq,\quad (T+3)d<g,\quad n<Bg.
$$
La posición $z$ puede estar en cualquier casilla. Las nueve incidencias vuelven a pertenecer a la misma red. Dos puntos distintos de la fila comparten exactamente esos dos primos admisibles. Un tercero haría que su distancia fuese divisible por un producto mayor que $n$.

[GridStar](GridStar.lean) selecciona cuatro parejas disjuntas en cada $z$. Sus respectivas cuadrículas se cortan solo en $z$ y dan **33 enteros distintos**. La selección puede repetirse en los puntos obtenidos. Estas conclusiones están reunidas en [GridResult.rich_network](GridResult.lean).

Para pasar a un grafo, [GridSwitch](GridSwitch.lean) empareja en cada columna filas disjuntas del mismo sentido. Cada arista une dos filas en un punto común. Las aristas de una misma fila tienen colores distintos si usamos la posición como color. La [cuenta de contactos](GridContact.lean) y la [traducción al grafo](GridGraph.lean) dan los presupuestos siguientes.

| Magnitud | Garantía |
|---|---|
| Vértices | A lo sumo $n/4\,000\,000$ |
| Aristas | Al menos $9n/2\,000\,000$ |
| Borrados permitidos | Hasta $n/250\,000$ aristas |
| Aristas tras borrar | Al menos $2n/4\,000\,000$ |

Un bosque finito tiene menos aristas que vértices si tiene algún vértice. De aquí sale el ciclo en [robust_network y robust_cover](GridCycle.lean). La prueba formal no acota su longitud por una constante ni exige que posiciones de aristas alejadas sean distintas.

## 2. Qué aporta la investigación escrita

| Pregunta | Resultado y alcance |
|---|---|
| ¿Basta la geometría de las cuadrículas? | [Poda simultánea](concentracion/ronda8/cierre.md) mantiene las cuadrículas disjuntas entre pasos con las hipótesis de la ronda anterior. [El control aleatorio](concentracion/ronda8/aleatorio.md) muestra que la forma cualitativa es compatible con perfiles de residuos que pierden capacidad. Falta aprovechar el presupuesto numérico de pérdidas. |
| ¿Qué exigiría una pérdida sublineal? | [Rango](concentracion/ronda8/rango.md) estudia una matriz de sumas con signos. [El modelo afín](concentracion/ronda8/campoTernas.md) y [su revisión](concentracion/ronda8/revisiones/revision_campo.md) delimitan lo que pueden probar los recuentos de pares y ternas. [La prueba de los detectores](concentracion/ronda8/revisiones/revision_detectores.md) distingue entre el modelo y las clases de enteros. |
| ¿Qué pasa con el umbral de $1/8$? | La [criba conjunta](research/packets/union/simultanea/prueba.md) da por escrito $|V|>0,12504 L$ bajo una hipótesis de centro racional de altura $O(L^{12/5})$ y masa recíproca de excepciones a lo sumo $1/20000$. [El contraste](research/packets/criba_revision/informe.md) es de la misma familia de modelos. El caso libre de [OneEighth](FixedUnion.lean) queda abierto. |
| ¿Qué queda de la vía de ventanas? | El [control de vías](research/maps/688_map.md) distingue las restricciones para fases, gráficas racionales y elecciones aleatorias. Una configuración excepcional podría escapar a todas. |

### El modelo con centro hasta un sexto

Sea $\rho$ la función de Dickman, $\kappa>0$ fija e $y=n^{1/\rho^{-1}(\kappa/\log n)}$. Para $y<p\le n/6$ se usa la clase de $\lceil n/2\rceil$ y para $n/6<p\le n$ se permite una clase cualquiera por primo. Aquí se estudia el parámetro $\kappa$ de esta construcción concreta. El exponente correspondiente todavía tiende a cero.

* **Construcción.** Se han reproducido dos cálculos racionales independientes para [766 registros en 120 celdas](research/packets/dobles/proof.md) con $\kappa=1,13045$. El [análisis de reserva](research/packets/transferencia/resultados.md) propone subir a $1,130513712$. La [transferencia](research/packets/transferencia/transferencia.md) usa resultados externos sobre lisos y emparejamientos. La prueba analítica sigue pendiente de revisión entre familias.
* **Obstrucción.** El [dual](research/packets/dual/dual.md) da la fracción $466005491733/409090877500<1,139124624$. Se han comprobado las operaciones finitas. La [revisión](research/packets/dual/revision.md) detecta problemas en el borrador variacional. Se conserva [una reparación propuesta](research/packets/dual/reparacion.md) para examinarla por separado. Estas cifras no certifican el umbral óptimo.
* **Cambios de centro.** [Dos extremos](concentracion/ronda8/dos_extremos.md) y [la extensión](concentracion/ronda8/cuarto_extremos.md) estudian la libertad de los primos inferiores a $n^\delta$ y superiores a $n/J$ para $J\le(\log n)^A$. La [igualdad en $\delta=1/4$](concentracion/ronda8/extremo_cuarto.md) cuenta con [una lectura crítica interna](research/packets/cuarto/informe.md).

## 3. Reproducción y límites

La [auditoría](AUDITORIA.md) identifica **984 teoremas públicos en 195 módulos**. Se compiló cada archivo con avisos tratados como errores y se consultaron los axiomas de todas esas declaraciones. Se usaron únicamente `propext`, `Classical.choice` y `Quot.sound`.

[La segunda comprobación](research/lean/195-serial.log) reprodujo los 195 módulos con `leanchecker` y auditó por separado 16 declaraciones elegidas. La ejecución agrupada de Lean 4.36.0 terminó con un fallo de segmentación. El [adaptador](research/lean/replay_serial.py) ejecuta un proceso oficial por módulo y exige la reproducción de todos. Esta comprobación se limita a los lemas indicados. No hay un puente formal desde ellos hasta una solución del #688.

Desde la raíz se puede ejecutar `bash verificar.sh`. El [cuaderno](Erdos688.ipynb) contiene 34 celdas ejecutadas. Las secciones 32 a 34 presentan el ejemplo de 33 posiciones, la cuenta del ciclo y la aritmética de las dos cifras del sexto.

Para repetir los controles adicionales desde la versión actual, usar Python 3.11 o posterior, NumPy y los verificadores incluidos.

~~~sh
python3 research/comprobar.py --kit
bash research/lean/compuerta.sh --serial
~~~

El [diario](research/journal.md) documenta cada ronda. El [archivo histórico](research/historial/entregas.json) conserva las entregas y sus anotaciones.
