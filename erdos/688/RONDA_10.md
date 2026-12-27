# Décima ronda · Una propuesta por primo con correcciones

**26 de diciembre de 2026.** El problema [Erdős 688](https://www.erdosproblems.com/688) sigue abierto en sus dos partes. El avance principal es una condición necesaria que se puede poner a prueba sobre cualquier asignación de clases. Seguimos sin mejorar $\limsup\varepsilon_n\le 1/e$ para el problema general.

## 1. Qué debería cumplir una cobertura

Para cada primo $n^{9/25}<p\le n$ se elige un residuo $a_p$. Las posiciones son los enteros del 1 al $n$. Una posición es un hueco si no pertenece a ninguna de las clases elegidas. Aquí medimos un grupo de primos por **la suma de sus inversos**, pues un primo $p$ cubre aproximadamente $n/p$ posiciones. Los primos bajos llegan hasta $\sqrt n$ y su masa tiende a $\log(25/18)$.

Recorremos los primos bajos en orden creciente. En cada uno, una regla da **una sola propuesta**. Antes de avanzar conoce la respuesta correcta de ese primo. Dispone también de un mensaje elaborado a partir de la asignación completa. Para todo $n$ suficientemente grande existe una regla fija para cada escenario que admite un mensaje con las garantías siguientes.

| Escenario | Masa máxima de errores en los bajos | Porcentaje de la masa baja con acierto |
|---|---:|---:|
| Se cubren todos los enteros | 0,02189086 | Más de 93,33 % |
| Quedan a lo sumo $n/50000$ huecos | 0,023287 | Más de 92,91 % |

Hasta el final de cada bloque $P<p\le 2P$ se leen en total $O(Pn^{-\lambda})$ bits del mensaje, donde $\lambda>0$ depende del margen elegido. Las correcciones anteriores se cuentan aparte. En particular, el mensaje puede contener información sobre las elecciones futuras. Las cotas son asintóticas. Los ejemplos de constantes de la prueba usan potencias de ahorro tan pequeñas como $2\cdot10^{-19}$. No hay un tamaño inicial efectivo ni una garantía práctica de compresión para los tamaños del cuaderno.

[Prueba escrita de B-80](research/packets/unica/informe.md) · [Control racional](research/packets/unica/verificar.py) · [Revisión independiente de Opus 5.6](research/reviews/univalor/informe.md) · [Recálculo](research/reviews/univalor/repeticion.log)

**Consecuencia que distingue la regla de una lista.** Para cada primo bajo podemos escoger dos residuos cualesquiera en función de las respuestas anteriores y tirar una moneda entre ambos. Si ninguna de las caras supera el $92,9\,\%$ de probabilidad condicionada a la historia, la probabilidad de conseguir a lo sumo $n/50000$ huecos, aun reajustando después todas las clases altas, es como máximo $\exp(-\Omega(n^{9/25}/\log n))$. Es esencial que se use el resultado de cada lanzamiento. Las elecciones deterministas más favorables podrían obedecer a reglas muy diferentes.

### Cómo se distingue una clase verdadera

1. Un grupo $A$ de primos bajos se examina en orden. Los primos conservados tras el recorte superior y que están fuera de $A$ componen $B$. Se toman segmentos de las clases de $B$ como muestra. Se comunica su origen, su paso y su longitud.
2. En un residuo candidato se cuentan las posiciones que siguen libres tras los primos anteriores de $A$. Se descuentan una estimación de las que cubre $B$ y el coste de los primos que faltan de $A$. Para un residuo falso, el teorema chino del resto limita ese último coste. La puntuación que sobrevive se explica por los huecos, salvo un error pequeño.
3. En los residuos verdaderos se cuenta una posición solo la primera vez que se retira. Así las colisiones de muchas clases cuestan la redundancia real. Si la puntuación verdadera sigue baja en demasiados primos, haría falta más redundancia de la que permite la capacidad.
4. La etapa siguiente examina los primos cuya puntuación verdadera fue baja. Se pueden calcular todas las puntuaciones de un primo antes de revelar su respuesta. Tras recibirla se reconstruye su pertenencia a cada etapa. Este orden de lectura permite prescindir de una lista de etiquetas para los primos futuros.

El revisor no encontró una objeción de fondo. En el §3 de la prueba la palabra «recortados» designa los primos que se conservan tras el recorte. El control de 375 perfiles usa muestras completas. La sección 39 del [cuaderno](Erdos688.ipynb) completa ese ensayo recorriendo las 65.536 muestras de un caso con probabilidad de inclusión $1/2$. En 1.025 de ellas se cumplen a la vez los tres requisitos del ejercicio.

## 2. Qué ocurre si los primos se eligen al azar

Supongamos que se propone para cada primo admisible un residuo uniforme e independiente. Después de ver las propuestas, se permite conservar cualquier grupo $A$ y rehacer el resto $B$. Con probabilidad que tiende a uno, simultáneamente para todas estas decisiones, se cumple
$$
 \frac hn \ \ge\ e^{-s_A}-\frac{s_B}{1+s_A}-o(1),
 \qquad s_J=\sum_{p\in J}\frac1p.
$$
Para $h\le n/50000$ se obtiene $s_A\le 0,021908194+o(1)$. Un perfil que cumpliera ese límite de huecos tendría que cambiar **más del 97,85 %** de la masa recíproca de una propuesta típica, ahora sobre **todos** los primos. [B-75](research/packets/universales/informe.md) y [su revisión](research/reviews/universo/informe.md) especifican la probabilidad, la selección adaptativa y el efecto de truncar las multiplicidades.

[B-79](research/packets/menus/informe.md) permite menús con dependencia del pasado si tanto el tamaño máximo como el factor que multiplica a $1/p$ en la probabilidad condicional de inclusión son $n^{o(1)}$. En este caso, si $a$ y $b$ son las masas retenidas bajo y sobre la raíz, el denominador de la cota anterior mejora a $a+e^b$. El caso de igualdad probado para la mejor extensión exige que todos los primos estén por encima de la raíz. La [revisión](research/reviews/predictiva/informe.md) explica esa restricción.

La parte determinista de B-79 admite clases arbitrarias. Una lista de hasta $2\lceil(\log n)^5\max(1,p^2/n)\rceil$ candidatos por primo y un mensaje por bloques bastan para acertar salvo una masa de $0,021908194+O(\log\log n/\log n)$, con índice en la lista y correcciones. Para los primos altos las listas pueden ser grandes. Los porcentajes de esta sección y de la tabla anterior tienen denominadores y supuestos diferentes.

## 3. Qué verificó Lean

Se formalizó un paso finito de los argumentos de muestreo. Para un conjunto de segmentos $J$ cada segmento se conserva de forma independiente con probabilidad $\beta$. Si una posición pertenece a $d$ segmentos, entra en la unión con probabilidad $1-(1-\beta)^d$. Al dividir por $\beta$ resulta $g_\beta(d)=\sum_{i<d}(1-\beta)^i$, que disminuye al aumentar $\beta$.

| Módulo | Declaración verificada |
|---|---|
| [SampleMass](SampleMass.lean) | Normalización de la ley en las partes de $J$, probabilidad de no acertar y probabilidad de acertar. |
| [SampleMean](SampleMean.lean) | Media ponderada de la unión y control de la probabilidad de tomar al menos $k$ segmentos. |
| [SampleStep](SampleStep.lean) | Dada una cota local para muestras pequeñas, su transferencia a la medida ponderada, incluido el cambio de probabilidad. |
| [SampleChain](SampleChain.lean) | Iteración finita, control de la cobertura y de los huecos mediante las cotas locales y la hipótesis de supervivencia. |

Las estimaciones de criba, concentración y predicción de B-75, B-79 y B-80 se revisaron por escrito. Los cuatro módulos no formalizan por sí solos esos resultados asintóticos. El [registro de la comprobación serial](research/lean/222-serial.log) incluye el replay de 222 módulos y la inspección externa de 47 declaraciones. [La auditoría local](AUDITORIA.md) detalla por separado los 1.135 teoremas públicos del proyecto. Ninguna de las dos comprobaciones establece una solución del enunciado completo.

## 4. Qué falta en la parte determinista

Para superar $1/e$ basta, entre otras vías, demostrar una pérdida lineal por solapamiento en alguna franja fija inmediatamente superior a $1/e$. La dificultad sigue siendo la concentración de muchos aciertos en pocos enteros. Entre las propuestas que se han ensayado están las siguientes.

* [Sesgo de las clases grandes](research/packets/sesgo/informe.md) y [promedios con listas de centros](research/packets/maximal/informe.md). Hay condiciones bajo las que la distribución por residuos pequeños es casi uniforme. Falta el caso de orígenes libres en todas las franjas.
* [Pasos arbitrarios](research/packets/pasos/informe.md). Se establece una [equivalencia de dos proposiciones auxiliares](research/packets/pasos/alcance.md), tras [revisión independiente](research/reviews/direcciones/informe.md). Una se refiere a la cola de multiplicidades en una banda de primos altos. La otra se refiere a progresiones de longitud polinómica en el número de pasos. Los pasos en la segunda formulación pueden ser enteros positivos arbitrarios. Ambas proposiciones siguen abiertas en el exponente de interés.
* [Traslaciones](research/packets/ritmo/informe.md) y [mezclas de dos perfiles](research/packets/desacuerdos/informe.md). Las mezclas aleatorias pueden perder una fracción positiva de la cobertura. No se ha demostrado que una cobertura hipotética obligue a que esas mezclas también cubran.

El control general terminó con 41 paquetes finitos y 12 versiones revisadas. Al incorporar R82 se repitió el cotejo, con 13 versiones verificadas. Se ejecutaron las 40 celdas de código del cuaderno. Los estados de revisión se registran en el [mapa de lemas](research/maps/688_map.tsv). Los controles finitos se repiten con `python3 research/comprobar.py` y las versiones revisadas se contrastan con `python3 research/reviews/comprobar.py`. Las lecturas independientes se refieren a los argumentos matemáticos. La cuestión de la originalidad exige una búsqueda distinta. Las dos preguntas de Erdős, determinar el orden de $\varepsilon_n$ y decidir si tiende a cero, quedan abiertas.
