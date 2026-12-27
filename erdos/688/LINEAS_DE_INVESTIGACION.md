# Qué convendría investigar por separado

**Dictamen del 26 de diciembre de 2026.** Si se busca una línea que pueda cambiar la cota superior del #688, la prioridad es la concentración de solapamientos. Si se busca convertir el trabajo ya hecho en un resultado autónomo con un objetivo de cierre claro, merece una auditoría el modelo de centro hasta $n/4$. Ninguna de las dos líneas tiene por ahora una novedad certificada.

## 1. La pregunta de mayor impacto para el #688

Fijar $1/e<u<v<s<t<1/2$. Llamemos $A$ a los primos en $(n^u,n^v]$ y $B$ a los de $(n^s,n^t]$. Elegimos una clase por primo. Sea $S$ el conjunto de enteros en $[1,n]$ que aciertan en alguna clase de A y en alguna clase de B.

**Pregunta.** ¿Existen dos franjas fijas de este tipo y $\delta>0$ tales que, para todo $n$ suficientemente grande y para cualquier elección de las clases, $|S|\ge\delta n$?

Se trata de una pregunta suficiente para un avance. Podría fallar la pregunta para cada pareja prefijada sin que fallase toda la vía de la redundancia. Si $d_A,d_B$ cuentan aciertos, el teorema chino del resto y Mertens dan, uniformemente en las clases,
$$
\sum_{x\le n}d_A(x)d_B(x)=\bigl(\log(v/u)\log(t/s)+o(1)\bigr)n.
$$
El término de redondeo es a lo sumo $|A||B|\le n^{v+t}=o(n)$. El problema es cuántos enteros **distintos** reciben esa masa. Una misma clase de $p$ debe servir simultáneamente para todas sus parejas $(p,q)$.

Para cualquier corte $c<1/e$ están disponibles las dos franjas. Cada entero de $S$ consume al menos una incidencia redundante. Una cobertura de $[1,n]$ exigiría
$$
 1+\delta\le\log(1/c)+o(1).
$$
Una respuesta positiva implicaría $\limsup\varepsilon_n\le \exp(-1-\delta)$, por aproximación al umbral desde arriba. Para mejorar $1/e$ bastaría cualquier $\delta>0$. Para excluir directamente la cobertura en $9/25$ mediante este cálculo haría falta $\delta>\log(25/9)-1\simeq0,02165125$. Una mejora parcial conservaría abiertas las dos preguntas originales.

**Primer criterio de decisión.** Buscar una cota que distinga las clases por primo de un modelo con una clase libre por producto $pq$. Una cota uniforme de la forma $n^{1-o(1)}$ para $|S|$ ya justificaría estudiar su alcance por sí misma. Una colección adicional de patrones locales que también admite un modelo de pérdida grande no bastaría para mantener la línea.

## 2. Un resultado autónomo con centro hasta un cuarto

La [síntesis del modelo](CENTRO_CUARTO.md) cambia mi valoración inicial. Ya hay una obstrucción en el valor frontera $\kappa=1$, bajo resultados analíticos publicados, con la misma cota para todos los centros del intervalo, incluso dejando clases libres en los dos extremos. La [formalización de paridad](ParityLimit.lean) verifica una parte más débil con las estimaciones como hipótesis. Esto merece una nota matemática separada dentro del proyecto y una búsqueda bibliográfica específica.

La pregunta que queda para obtener un umbral de primer orden es si para **cada** $0<\kappa<1$ fijo se alcanza una cobertura para todo $n$ suficientemente grande en el mismo modelo. Basta el centro medio sin cambios de clase. La [transferencia corregida](research/packets/aristasmixtas/alcance.md) cuenta con revisión independiente y depende de los resultados externos citados. El [emparejamiento](research/packets/seleccion/informe.md) tiene propuesta y controles finitos, con la revisión externa pendiente. Mantengo abierta la cuestión de prioridad y no recomiendo dar por cerrado el umbral.

La [ronda 14](RONDA_14.md) incorpora los centros exteriores a distancia inicial $a$. Cuando $n^{1+\eta}\le a\le n^{3/2}$ basta exigir el centro en $(n^{0{,}12},n/4]$ para que queden del orden de $n/u$ huecos. El resultado depende de una cota para la altura del centro. No resuelve la selección en el sentido de construcción.

## 3. Qué aporta realmente el ciclo de 14

La parte puramente combinatoria ya tiene un antecedente directo. [Oliver Janzer, teorema 3.1](https://arxiv.org/pdf/2006.01062v3) da, para $k$ y $s$ fijos, un ciclo de longitud $2k$ sin conflictos entre vértices ni entre aristas si el grafo tiene $N$ vértices y al menos $C(k,s)N^{1+1/k}$ aristas, con los límites locales de conflicto del teorema.

En nuestro grafo los vértices llevan dos primos. Dos vértices están en conflicto si comparten un primo. Entre los vecinos de un vértice dado, cada primo aparece a lo sumo una vez, así que para cualquier vértice de referencia hay a lo sumo dos vecinos en conflicto con él. Dos aristas están en conflicto si tienen el mismo entero de contacto. En un vértice, un entero se usa a lo sumo una vez. Por tanto sirve $s=2$.

Para $k=7$ y $N\le n^{0,87}$, $N^{8/7}\le n^{174/175}$. La [cuenta aritmética](research/packets/banda/informe.md) propone al menos $40n/10^6$ aristas. La potencia sobrante $1/175$ absorbe cualquier constante fija. Así, **el criterio cualitativo de longitud 14 es una aplicación de un teorema existente**. La [variante local con constantes explícitas](research/packets/catorce/informe.md) sigue siendo útil para Lean. La pregunta de novedad de la aplicación aritmética debe tratarse aparte.

## Fuentes contrastadas y límites

| Fuente | Relación con la pregunta |
|---|---|
| [Janzer, Israel Journal of Mathematics](https://doi.org/10.1007/s11856-022-2380-9), teorema 3.1 del [preprint](https://arxiv.org/abs/2006.01062v3) | Contiene el criterio de existencia de un ciclo sin conflictos a la escala que se necesita. |
| [Gilboa y Pinchasi, SIAM Journal on Discrete Mathematics](https://doi.org/10.1137/130941122), [teorema 1.1](https://arxiv.org/abs/1310.4348) | Estudia uniones de progresiones con diferencias distintas. En general incluso hay ejemplos con unión sublineal respecto a la suma de las longitudes. Esos ejemplos no imponen la compatibilidad de las clases por primo. |
| [Chen y Korsky, lema 2.1](https://arxiv.org/abs/2607.26450v2) | Estudia la unión de progresiones en un mismo intervalo cuando hay pocas diferencias que dividan un mismo número. La hipótesis de unión pequeña de ese lema la compara con el número de filas. Aquí se necesita una fracción de la masa total de las filas. |
| [Koch, teorema 4](https://doi.org/10.5281/zenodo.25129821) | Manuscrito sobre los problemas 709 y 711 y uniones con diferencias distintas y desplazamientos libres. Una equivalencia en ese régimen no proporciona la cota lineal anterior. |
| [Formal Conjectures, #688](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean) | Distingue las dos preguntas asintóticas de la cota inferior ya catalogada. |

Se han consultado OpenAlex, arXiv, textos originales, un manuscrito de Zenodo y el [registro previo de antecedentes](research/prior_work/688.md). El catálogo erdosproblems.com respondió 403 y Semantic Scholar limitó peticiones. El contraste permite identificar la aplicación del teorema de Janzer. No basta para afirmar prioridad en las otras dos direcciones. No se ha iniciado otro repositorio ni se ha publicado el trabajo.

## 5. Umbral para cubrir una muestra aleatoria

Hay una pregunta autónoma con dos direcciones y una transición de escala. Se toma una muestra uniforme de $h$ posiciones en $[1,n]$ y se intenta cubrirla eligiendo una clase de cada primo mayor que $z$ y hasta $n$. El [resultado con $z=\delta n$](research/packets/huecosaltos/alcance.md), para $\delta$ fijo positivo y menor que uno, ya pasó revisión independiente. El umbral para $h$ es $B_\delta n/\log n$ en primer orden, donde $B_\delta$ es el máximo de un problema continuo que distribuye progresiones con diferentes pasos. Esto no implica que los huecos concretos del #688 se comporten así. Una muestra aleatoria de ese tamaño corta con alta probabilidad todas las clases de un primo de tamaño próximo a $n^{1/e}$ y los huecos reales evitan una de ellas.

La línea más prometedora es entender qué ocurre cuando $z$ baja hasta el orden de $n\log\log n/\log n$. Entonces las clases empiezan a ser demasiado largas para que la muestra contenga todos sus elementos. La [propuesta para esta transición](research/packets/transicion/informe.md) requiere aún revisión. Los [antecedentes sobre muestreo y reponderación](research/prior_work/muestreo-y-primos-altos.md) aconsejan distinguir el uso de esas técnicas del resultado concreto que se pretende demostrar. Si se confirma el cambio de umbral, merece una nota aparte dentro del proyecto por sí mismo. Falta verificar su novedad.

### Situación tras la ronda 15

Se ha [revisado la transición en la escala crítica](research/packets/transicion/alcance.md). Para el corte $dn\log\log n/\log n$ con $d$ fijo positivo, el término de segundo orden del tamaño de la muestra lo determina un problema variacional. La pregunta siguiente es estudiar la forma de $b(d)$ para $d<1$ y controlar la transición a potencias fijas de $n$. El resultado merece una exposición matemática propia. Antes de afirmar que sea nuevo hay que contrastar tanto los trabajos de cobertura de muestras como los de emparejamientos de rango creciente.

## 6. Pérdida al elegir clases de una en una

Para una lista de posiciones prescrita, los primos superiores a $n/2$ aportan parejas o puntos aislados. Hay dos resultados escritos con [reducción a familias de sumas sin cruces](research/packets/aristascoste/alcance.md) y [ejemplos de pérdida creciente](research/packets/ciclosprimos/alcance.md). Se puede preguntar si el peor déficit es $o(n/\log n)$. Una respuesta positiva daría un teorema uniforme sobre el último tramo de la cobertura. La relación con las dos preguntas de Erdős requiere además estudiar qué listas de posiciones puede dejar el tramo inferior.

### Situación tras la ronda 16

El [resultado para **todos** los primos altos](research/packets/todosaltos/alcance.md) y la [reducción a familias sin cruces](research/packets/aristascoste/alcance.md) dan motivos para elaborar una nota propia sobre redondeo. La cantidad que se debe comparar es
$$
 G_n=\max_{H\subseteq[1,n]}(F(H)-I(H)).
$$
Para todo $\delta>0$ fijo queda excluido $G_n=O(n^{1-\delta})$. Aún es posible $G_n=o(n/\log n)$. La demostración escrita para una lista prescrita ya ha pasado [lectura independiente](research/reviews/ventanasaltas/informe.md). Recomiendo trabajar en esa pregunta concreta, conservando el material en este proyecto mientras se comprueba la bibliografía y hasta decidir si merece un manuscrito separado. No hay motivo para presentar la construcción como resultado sobre las dos preguntas originales.

## 7. Cuánto vale una cobertura parcial en el problema original

[La equivalencia de la ronda 16](RONDA_16.md) indica qué buscar para refutar la parte II. Bastaría obtener un número de huecos de orden $n/\log n$ o menor en algún exponente positivo fijo para tamaños ilimitados. No hemos conseguido esa construcción. La transferencia en sí es directamente útil dentro del #688. La [condición de energía](research/packets/doblereparacion/alcance.md) mejora una constante bajo un supuesto adicional, y por ahora no modifica la prioridad de conseguir una cota general sobre los huecos.

## 8. Reformulaciones y una posible nota sobre el redondeo

Los [resultados formales de la ronda 17](RONDA_17.md) permiten buscar una cota en media para la parte II. Merece la pena hacerlo si la prueba media utiliza la libertad de variar la longitud del intervalo. Aplicar una cota puntual existente y promediarla dejaría el mismo problema.

La relación recíproca propuesta entre [tres listas de enteros](research/packets/treslistas/informe.md) y [todos los primos altos](research/packets/todoslistas/informe.md) ya justifica preparar una nota matemática separada. La [revisión del argumento](research/packets/todoslistas/alcance.md) confirmó el paso central. Es el paso de un emparejamiento cualquiera a una lista que conserva la pérdida al incorporar los colores adicionales. El resultado se refiere a redondear una asignación superior con posiciones prescritas. La conexión con una criba inferior concreta exige un argumento adicional. Falta comparar la formulación con la literatura de redondeo y emparejamientos aditivos antes de reivindicar novedad.
