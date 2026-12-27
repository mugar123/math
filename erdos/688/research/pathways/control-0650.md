# Ronda de reparación · 26 de diciembre de 2026

El [objetivo](../statement_checks/parte-II.md), el [mapa](../maps/688_map.md), la [revisión de fuentes](../prior_work/revision-0424.md) y los [antecedentes sobre muestras](../prior_work/muestreo-y-primos-altos.md) delimitan lo buscado. Sea $h_n(a)$ el mínimo número de posiciones sin cubrir eligiendo una clase de cada primo $n^a<p\le n$ en $[1,n]$. Ponemos $L=\log n$, $\ell=\log L$, $Q=n/L$. Las dos cuestiones originales están abiertas.

## Nuevo paso y prueba de contraste

* B-119 y B-120. Investigar $h_n(b)$ cuando conocemos $h_n(a)$, con $0<b<a<1$. A diferencia de los argumentos de concentración, al bajar el corte se reciben primos adicionales, y es posible reasignar algunos de los primos usados en la primera solución. Hay un criterio elemental. Suprimiendo los $m\sim Q/2$ primos superiores a $n/2$, se pierden a lo sumo $2m$ aciertos. Con los nuevos primos se deja a lo sumo $(b/a+o(1))(h_n(a)+2m)$ por elección sucesiva de una clase más poblada. Si quedan $m$ o menos se reasignan los primos finales. Se deduce que basta $h_n(a)\le C Q$ y $b/a<1/(2+2C)$. Deberá darse una versión formal y buscar una mejora. Toda transferencia que use esta línea puede demostrar por sí misma el criterio de tres frases.
* B-121. Si una muestra aleatoria de densidad fija se cubre, el primer censo de las elecciones para $p\le n/L$ deja $O(Q\ell)$ huecos de la población total. Se necesita rebajar a $O(Q)$ o cubrirlos directamente con las filas disponibles. Los cuantificadores sobre la criba inicial y sobre las muestras son cruciales.
* B-122. Los primos que se puedan reasignar sirven para más de un hueco si existen parejas disjuntas de diferencia prima apropiada. Estudiar el incremento real. No se presupone que los huecos tengan la distribución de una muestra uniforme. Una asignación puede ser adversaria y solo su cardinal podría estar restringido.
* B-123. En el modelo del [corte crítico](../packets/transicion/alcance.md) se pregunta por la estricta desigualdad de las cotas del umbral. Esta tarea aporta una comparación, independiente de la transferencia determinista.

## Vías descartadas y criterio de parada

Una cota sobre la media sin controlar su uniformidad sobre las asignaciones no acredita un argumento de transferencia. La distribución fraccionaria no equivale a la integral. Las desigualdades de emparejamiento no garantizan la presencia de aristas entre huecos prescritos. Tampoco se autoriza identificar un conjunto aleatorio con los huecos de una criba. Las cinco tareas parten de estas distinciones. Se pide un solo intento independiente en cada una de las tres investigaciones externas, con revisión y seguimiento solo si se obtiene una implicación nueva o un contraejemplo concreto.
