# Árboles inducidos sin hipótesis de potencia de grado

Combinamos la [concordancia de redundancias](../../OverlapAgreement.lean) con un argumento de franjas ordenadas. La prueba es elemental una vez establecida la concordancia. La selección de un nivel diádico común cancela el coste del grado en la longitud de las listas prohibidas.

## 1. Resultado

Supongamos cobertura salvo $o(n)$ en una sucesión con corte tendiendo a $c=1/e$. Fijemos $h\ge1$ entero y cualquier intervalo abierto $(a,b)\subset(c,1/2)$ de exponentes. Existe $\xi>0$ tal que, para todo $n$ suficientemente grande en la sucesión, cualquier árbol enraizado de altura a lo sumo $h$ y a lo sumo $n^\xi$ vértices se realiza como sigue.

* A cada vértice se asigna un par de primos $e=\{p,q\}$ en $(n^a,n^b)$, todos los primos distintos. Sean $X_e=[1,n]\cap R_p\cap R_q$ y $H$ un conjunto común de centros de grados crecientes y concordantes en cualquier lista fija de familias admisibles de masa separada de cero hasta $\sqrt n$.
* Para cada par elegido, $|X_e\cap H|\ge n^{-o(1)}|X_e|$. Dos pares vecinos del árbol se cortan en un punto de $H$ y los puntos correspondientes a aristas distintas son distintos. Dos pares no vecinos no tienen intersección en $H$.
* Se pueden exigir las franjas fijas prescritas $I_0,\ldots,I_h$ de §2 por profundidad, y aun que ninguna etiqueta individual de la pareja menos profunda de dos no vecinas acierte en la otra dentro de $H$. Para profundidades iguales se pueden exigir ambas orientaciones.

Es admisible todo $0<\xi<2\min_{i<h}(u_{i+1}-v_i)$ con las franjas de §2. El conjunto $H$ se elige antes del árbol. La afirmación no excluye intersecciones adicionales fuera de $H$.

## 2. Selección de una escala común

Elijamos franjas de exponente $I_i=[u_i,v_i]$ para $0\le i\le h$ dentro de $(a,b)$, con $u_i<v_i<u_{i+1}$. Se usa $I_i$ también para la familia de primos de esa franja. Sean $d_i(x)$ sus grados, $s_i$ las masas recíprocas y
$$
 W_i=\sum_x\binom{d_i(x)}2=\sum_{e\subset I_i}|X_e|=(s_i^2/2+o(1))n,
 \qquad \nu_i(x)=\binom{d_i(x)}2/W_i.
$$
Los pares son siempre no ordenados y de tamaño dos. Sea $f=(d_{\rm peq}-1)_+/s_{\rm peq}$ para la familia de todos los primos admisibles hasta $\sqrt n$.

Por concordancia, $\|(d_i-1)_+/s_i-f\|_2=o(1)$ con norma normalizada en $n$, $\|f\|_2^2=1+o(1)$, $\|f\|_1=o(1)$. Por Cauchy y la identidad $d_i(d_i-1)=(d_i-1)_+^2+(d_i-1)_+$ resulta
$$
 \sum_x |\nu_i(x)-f(x)^2/n|=o(1).\tag{1}
$$
Hay un conjunto $G$ con $\sum_{x\in G} f^2/n=1-o(1)$ donde $f\ge J_n\to\infty$ y $d_i=(s_i+o(1))f$ simultáneamente, también para las familias adicionales fijadas en el enunciado. Se obtiene eliminando $f<J_n$ con $J_n\|f\|_1=o(1)$ y las excepciones relativas con error tendiendo lentamente a cero.

Por partición de $G$ en $O(\log n)$ franjas diádicas de $f$ hay alguna
$$
 H=G\cap\{T\le f<2T\},\qquad
 \sum_{x\in H} f^2/n\gg 1/\log n.
$$
Aquí $T\to\infty$. Usamos en adelante las medidas restringidas
$$
 W_i'=\sum_{x\in H}\binom{d_i(x)}2\gg n/\log n,\qquad
 \nu_i'(x)=1_H(x)\binom{d_i(x)}2/W_i'.
$$
Aunque la masa de $H$ pueda tender a cero, $\nu_i'$ son todas iguales con error relativo uniforme $o(1)$ en $H$, pues allí $\binom{d_i(x)}2=(s_i^2/2+o(1))f(x)^2$. Sería insuficiente dividir (1) por una masa pequeña sin este argumento puntual. Para $e\subset I_i$ su lista de etiquetas alcanzables en $H$ satisface
$$
 B_e=\bigcup_{x\in X_e\cap H}\bigcup_{k=0}^h \{p\in I_k:x\in R_p\},
 \qquad |B_e|\ll_h n^{1-2u_i} T.\tag{2}
$$

## 3. Flujo entre niveles y poda reversible

La distribución base en las parejas del nivel $i$ es $\mu_i(e)=|X_e\cap H|/W_i'$. Para dos niveles vecinos $i,j$ se define un flujo simétrico a través de centros $x\in H$.
$$
 Q_{ij}(e,x,e')=
 \min(\nu_i'(x),\nu_j'(x))\,
 \frac{1_{x\in X_e}}{\binom{d_i(x)}2}\,
 \frac{1_{x\in X_{e'}}}{\binom{d_j(x)}2}.
$$
Fuera de $H$ se pone cero. En los puntos retenidos los denominadores son positivos para $n$ grande. El flujo total vale $1-o(1)$ por la concordancia relativa y su marginal sobre cada lado está dominada por $\mu_i$ o $\mu_j$. La parte correspondiente a un par fijo $e$ y centro fijo $x$ es a lo sumo $1/W_i'$, por la definición de $\nu_i'$. Si se fija además un primo del nivel vecino que debe pertenecer al par de llegada, esta última cota se multiplica por $2/d_j(x)\ll1/T$ o por cero si no acierta en $x$, al elegir un par entre $d_j(x)$ primos.

Ponemos $\theta=1/(2h+2)$. Primero eliminamos todos los pares con $|X_e\cap H|<|X_e|/\log^2 n$, de masa total $O_h(1/\log n)$ por las cotas sobre $W_i,W_i'$. Luego eliminamos sucesivamente un par $e$ de nivel $i$ si hacia **alguno** de los niveles vecinos $j$ su flujo a los pares aún presentes es menor que $\theta\mu_i(e)$. Sea $b_i$ la masa $\mu_i$ eliminada. Para cada par eliminado después de la poda inicial se elige un único vecino testigo. Entonces
$$
 (1-\theta)\sum_{i=0}^h b_i
 \le o(1)+\sum_{i=0}^{h-1}\min(b_i,b_{i+1})
 \le o(1)+\frac h{h+1}\sum_{i=0}^h b_i.
$$
En efecto, el coste inicial y el déficit de flujo original suman $o(1)$ porque hay un número fijo de niveles. El flujo hacia pares ya eliminados se carga a aristas con ambos extremos eliminados, y solo puede cobrarse una vez, al eliminar el segundo extremo. Por dominación marginal, entre dos niveles cuesta a lo sumo la menor masa eliminada. Para la última desigualdad se orienta el camino de niveles desde el índice de máximo $b_i$ hacia ambos extremos y se acota cada mínimo por la masa del hijo, omitiendo así el máximo. Por tanto $\sum_i b_i=o(1)$.

En los pares conservados cada flujo hacia un nivel vecino se normaliza por su suma saliente. Esto define núcleos de probabilidad en ambos sentidos, incluyendo el centro de paso. En particular desde $e$ cada posible centro de paso tiene probabilidad
$$ \le 1/(\theta |X_e\cap H|)\le (\log n)^2/(\theta |X_e|).\tag{3}$$

Si además se impone la pertenencia de un primo dado al par de llegada, se mantiene el factor adicional $O(1/T)$ porque al podar solo se reduce el numerador original.

## 4. Recorrer un camino en cualquiera de los dos sentidos

Muestreamos la raíz según $\mu_0$ restringida y normalizada en los pares conservados. Cada hijo se elige con el núcleo hacia el nivel siguiente, independientemente de los hermanos dado el padre. A profundidad $i$ la marginal está dominada por $2\theta^{-i}\mu_i$, usando la simetría y las cotas inferiores de las sumas salientes. La distribución conjunta sobre cualquier camino simple del árbol, incluidos sus centros, está dominada por una constante de $h$ por la ley obtenida partiendo de cualquiera de sus extremos con la medida base restringida sin normalizar y siguiendo los núcleos en el orden del camino.

Para comprobar esta última afirmación, empezamos en el ancestro común más reciente de los extremos y usamos su cota marginal y la independencia condicional de las dos ramas, una de las cuales puede ser vacía. Para invertir una arista basta
$$
 \mu_i(e)P_{ij}(e,x,e')\le\theta^{-1} Q_{ij}(e,x,e')
 \le\theta^{-1}\mu_j(e')P_{ji}(e',x,e).
$$
Se invierten a lo sumo $h$ aristas. La constante no depende del número de hermanos ni del tamaño del árbol.

Consideremos dos vértices no vecinos, asignados a $e,g'$ de profundidades $i\le j$. Sea $f'$ el vecino de $e$ en el camino a $g'$, de profundidad $k$. Se cumple $k<j$. Si $e$ es antepasado, $k=i+1<j$ por no ser vecinos. Si no lo es, $k=i-1<j$. Recorremos el camino desde $g'$ hacia $e$. En el último paso, condicionado en todo lo anterior, para que un primo de $e$ pertenezca a $B_{g'}$ es necesario que el centro de paso en $X_{f'}$ pertenezca a la clase de alguno de los primos de $I_i\cap B_{g'}$. Cada uno es distinto de los dos de $f'$ y puede acertar en a lo sumo un punto de $X_{f'}$, por producto de tres primos mayor que $n$. Pongamos $g=2\min_{k<h}(u_{k+1}-v_k)$. Así, por (2), (3) y el factor adicional $O(1/T)$, la probabilidad del evento en la ley original es
$$
 \ll_h (\log n)^2 |B_{g'}|/(T|X_{f'}|)\ll_h (\log n)^2 n^{2v_k-2u_j}\ll_h (\log n)^2 n^{-g},
$$
entendiendo el primer cociente como cota uniforme sobre los estados condicionados. Cuando $i=j$ aplicamos también el otro sentido.

La cota de unión directa ya permite $2\xi<g$. El siguiente recorte permitirá $\xi<g$.

## 5. Un árbol universal con tolerancia a borrados

Dado un entero $N\ge1$ y altura $h$, existe un árbol enraizado $U_h(N)$ con $O_h(N(1+\log N)^h)$ vértices y pesos no negativos de suma $O_h((1+\log N)^h)$ tal que, al borrar cualquier conjunto de vértices de peso total menor que uno, el componente de la raíz conserva, sin exigir copias disjuntas, todos los árboles enraizados de altura a lo sumo $h$ y tamaño a lo sumo $N$ como subárboles con esa raíz.

En altura cero basta un vértice de peso uno. Para la inducción ponemos una raíz de peso uno. Por cada potencia de dos $m\le N$ le adosamos $2k_m$ copias disjuntas de $U_{h-1}(2m)$, con $k_m=\lceil N/m\rceil$, conectadas por sus raíces. En cada copia multiplicamos todos los pesos por $1/k_m$. Las cotas de tamaño y peso siguen de sumar las inductivas en $O(1+\log N)$ escalas, pues $k_m m\le 2N$. En cada escala quedan al menos $k_m$ copias con coste interno de borrado anterior al escalado menor que uno. En el árbol que queremos incluir hay a lo sumo $k_m$ hijos de la raíz cuyos subárboles tienen tamaño en $[m,2m)$. A cada uno le asignamos una copia distinta de esa escala y usamos inducción. Esto prueba el lema, incluida la conservación de la raíz.

Muestreamos ahora el árbol universal para $N=\lfloor n^\xi\rfloor$ con $0<\xi<g$. Marcamos ambos extremos de cada pareja no vecina que incurra en el conflicto de §4. La probabilidad de que un vértice dado sea marcado es $O_h(n^{\xi-g}(1+\log n)^{h+2})$ por la cota de unión. El peso total esperado de los marcados es $o(1)$, de modo que alguna realización conserva tras su borrado un árbol universal para los tamaños anunciados. No se usa independencia de los conflictos.

Entre los vértices conservados, dos no vecinos no se cortan en $H$ y no repiten primos, porque cada primo de $g'$ pertenece a $B_{g'}$. Los vecinos son de franjas distintas y se cortan exactamente en su centro de paso. Dos aristas con el mismo centro obligarían a dos vértices no vecinos a compartirlo. Esto termina la construcción. En particular para cualquier $\xi<(1-2/e)/h$ se pueden elegir las franjas dentro de $(1/e,1/2)$ con esos parámetros.

## 6. Comparación elemental y límite de la conclusión

Incluso dentro de una única franja con grados crecientes $\ge J_n$ y masa relativa fija, la poda de [propagación §3](propagacion.md) da árboles inducidos de $o(\min(J_n,K_-))$ vértices sin la conclusión sobre listas. Al añadir un hijo en un centro $x$ del padre que no se ha usado y no pertenece a otros pares ya presentes, cada par antiguo $g$ salvo el padre prohíbe un emparejamiento de a lo sumo $d(x)/2$ nuevos pares disjuntos de $g$. En efecto cada primo nuevo acierta a lo sumo una vez en $X_g$, y un punto distinto de $x$ comparte con $x$ a lo sumo dos primos. Para asegurar que exista tal centro $x$ también hay que evitar que el nuevo par corte a los no vecinos, exactamente la prohibición anterior, y excluir de los candidatos todos los primos ya usados. El coste total relativo es $o(1)$ entre las parejas de cada $x$, mientras que una proporción fija son buenas. El padre dispone de $\gg K_-$ centros y solo hay que evitar las intersecciones previas con sus vecinos.

El tamaño potencia del resultado principal no depende de la rapidez con que $J_n$ tienda a infinito. El argumento no da altura arbitrariamente creciente con un mismo exponente positivo, ni excluye que los árboles obtenidos existan. La propiedad necesaria demostrada aquí todavía es compatible con los recuentos triviales de parejas y centros.
