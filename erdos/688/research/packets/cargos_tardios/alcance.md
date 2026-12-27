# B-195 · Ahorro en los aciertos posteriores

26 de diciembre de 2026. Acepto los §§1–6 del [informe](informe.md) con el alcance del [dictamen independiente de Codex](../../reviews/tardios/informe.md) en sus §§1–7. Se reprodujeron el [control de autor](verificar.py) y el [del revisor](../../reviews/tardios/control.py) con y sin optimización de Python. El mutante que solo paga el segundo momento en $F(P)$ falla en un ejemplo de grado 64. La ganancia válida tiene en el denominador el momento en **toda** la celda. La prueba es escrita.

La banda alta tiene extremos fijos $1/2<a<b<1$. Se requiere en (1) una probabilidad de inclusión por clase condicionada a la historia de ofertas de a lo sumo $\beta_n n/p^2$ con $\beta_n\to0$. Los perfiles se eligen tras ver las ofertas. Los primos usados de $C$ preceden por tamaño a todos los de $B$. Las clases de $B$ son libres. La asignación del primer acierto usa el orden de tamaños de los primos de $C$.

Con las definiciones, pesos y segmentaciones de §1 se aceptan las dos cotas simultáneas
$$
 s_B-(1+T)v\ge\Gamma+\Delta+M+\mathcal L_{\mathbf1}-o_{\mathbb P}(1),\qquad
 e^Tv\le s_B-\Gamma-\Delta+\sum_i(w_i-1)Q_i-\mathcal L_w+o_{\mathbb P}(1).
$$
Se conservan por separado. El término $M$ ya se ha usado en la segunda iteración. El control de variación de §4 conserva el conjunto común de etiquetas ofrecidas. Para varias raíces se mantiene la desigualdad estricta de (16). Los criterios de §6.1 permiten ganar en configuraciones concretas de los grados.

La obstrucción de §6.3 es de medidas. El §6.4 usa congruencias en $C$ y conjuntos ordenados en $B$ sin exigir que sean clases de congruencia. El número de raíces, el tope de segmentos y el diccionario se fijan en el orden allí declarado. Por ello no se deduce una obstrucción aritmética para todas las clases libres. La cota exponencial sin coste adicional sigue abierta, al igual que el paso desde estas ofertas hasta el caso irrestricto del 688.

El §8 del revisor propone una minoración parcial de $M$ y cambios en el borde de la condición de exponentes. Se evalúan por separado.
