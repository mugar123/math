# Subdivisiones con pasos consecutivos del resto chino

Ronda 7. Aplicamos la extracción de expansores y los puentes de [Unión, puente §§2–3 y 7](puente.md) directamente a un grafo de posiciones. En esta variante los pasos son productos de dos primos, sin ningún multiplicador libre. A cambio se necesita una hipótesis cuantitativa de redundancia. Es válida en particular al buscar un cambio en el exponente de una cota inferior de redundancia.

## 1. Enunciado

Fijemos $1/3<u<v<1/2$. Se elige una clase por primo en $(n^u,n^v]$ y $W$ denota la suma en $[1,n]$ de las incidencias en exceso de la primera por posición, dentro de esa franja. Se permite tomar como $W$ cualquier cota superior positiva. Sea $L=\log n$. Para constantes $c>0$ suficientemente pequeña y $C>0$ suficientemente grande en función de $u,v$, tomemos
$$
 1\le m\le \frac{c n}{W L^7}\quad\text{entero},\qquad h=2\lceil C L^3\rceil.
$$
Hay una franja $(P,2P]$ contenida en la inicial y un conjunto de al menos $2m$ posiciones distintas $\mathcal V$ en $[1,n]$, todas de la **misma paridad**, con la siguiente propiedad. Para cualquier multigrafo sin bucles sobre posiciones de $\mathcal V$ y con a lo sumo $m$ aristas, omitiendo los vértices aislados, cada arista puede sustituirse simultáneamente por un camino de longitud exactamente $h$ entre sus extremos, con lo siguiente.

* Cada paso tiene la forma $y-x=\pm p q$ con primos distintos de $(P,2P]$ que aciertan en $x,y$. Los dos puntos son consecutivos en la clase común.
* Todos los primos asignados a los pasos son distintos en la colección completa. Los vértices internos de las rutas son todos distintos entre sí y de los extremos del multigrafo utilizado. Un primo elegido acierta entre los vértices utilizados **solo** en los dos extremos de su propio paso.
* En todos los vértices utilizados el grado en la franja diádica es $\gg_{u,v} n/(WL)$.

Incluso sin cobertura, al tener $W\le n^{1-\tau}$ con $\tau>0$ fijo se admite $m=\lfloor n^{\tau/2}\rfloor$ para $n$ grande. Dos aristas paralelas dan un ciclo inducido de longitud $2h$ y una igualdad entre sumas de productos de primos con coeficientes $\pm1$ y todas las etiquetas distintas. Todos sus vértices están en un intervalo de longitud $\le8hP^2+1$.

## 2. Un grafo de saltos inmediatos

Partimos de $\gg_{u,v} L$ franjas diádicas disjuntas dentro del intervalo de la hipótesis. Las redundancias calculadas por separado suman a lo sumo $W$ punto por punto al comparar con la redundancia total. Elegimos una de ellas con redundancia $\le C_0 W/L$. Escribimos $S$ para sus primos, $S_x$ para los que aciertan en $x$ y $d(x)=|S_x|$. Por el resto chino y la distribución de los primos,
$$
 B=\sum_x\binom{d(x)}2\asymp n/L^2.
$$
En efecto la masa de cada franja es $\asymp1/L$, el coste de la diagonal es $O(n/P)$ y el de redondeo $O(P^2)=o(n/L^2)$.

Tomamos $D=c_1 n/(WL)$ con $c_1>0$ suficientemente pequeño según $u,v$. Los puntos de grado inferior a $D$ aportan $\le D C_0 W/(2L)\le B/20$ a la suma. El grafo inicial tiene por aristas no orientadas todas las parejas de posiciones consecutivas de cada clase común de dos primos de $S$. No hay aristas múltiples porque su longitud determina los factores. Tiene $B-O(P^2)$ aristas, y cada vértice grado a lo sumo $2\binom{d(x)}2$. Quitamos los puntos de grado $d(x)<D$, a coste $\le B/10$. En lo sucesivo $D$ tiende a infinito pues $m\ge1$ implica $D\gg L^6$.

Este grafo es bipartito por paridad. Primero se eliminan sucesivamente los vértices de grado residual menor que $d(x)^2/20$. El coste es $\le\sum_{d(x)\ge D}d(x)^2/20\le B/5$ para $D\ge2$. En el grafo restante aplicamos la extracción por cortes de puente §2. Conserva una parte con aristas, grado $d_G(x)\ge d(x)^2/160$ en cada vértice y conductancia $\ge c_2/L$. En detalle, se divide cada parte con conductancia pequeña en los dos lados de su corte, podando además cualquier vértice cuyo grado actual sea inferior a un octavo del grado al inicio de la extracción. La poda cuesta a lo sumo un cuarto de las aristas originales de la extracción. En los cortes se carga al hijo de menor volumen original a razón de $\le c_2/L$ veces cada grado original, y cada vértice se carga $O(L)$ veces por reducción a la mitad. Con $c_2$ pequeño queda una parte no vacía como se afirma.

Ambas orillas de $G$ contienen al menos $D^2/160\gg m$ vértices. Como $\mathcal V$ puede tomarse cualquiera de las dos orillas.

## 3. Mezcla sin cambiar las longitudes

Sea $P_G$ el paseo simple sin estancias y $\pi$ su distribución estacionaria proporcional al grado. La brecha espectral superior es $\gg L^{-2}$ por la desigualdad de conductancia demostrada en puente §3, aplicada a $(I+P_G)/2$. Por bipartición el espectro es simétrico respecto de cero. La conectividad da autovalores simples $1,-1$, cuyos vectores propios normalizados en $\ell^2(\pi)$ son $1$ y el signo de las orillas. Así para $t$ de la paridad que permite llegar de $a$ a $b$,
$$
 \left|\frac{P_G^t(a,b)}{\pi(b)}-2\right|
 \le\frac{(1-c_3/L^2)^t}{\sqrt{\pi(a)\pi(b)}}.
$$
Como $\min\pi\ge n^{-2}$, fijando $C$ grande todos los cocientes admisibles están entre uno y tres para $t\ge\lfloor h/5\rfloor$. Entre $a,b\in\mathcal V$ condicionamos el paseo de largo $h$ a terminar en $b$ partiendo de $a$. La ley de cualquier prefijo de largo $\le\lceil3h/4\rceil$ está dominada por tres veces la del paseo sin condicionar. Lo mismo en sentido inverso por reversibilidad. Para dos prefijos de largo $t=\lfloor h/3\rfloor$ desde ambos extremos la ley conjunta está dominada por tres veces la de los dos paseos independientes de esos largos. Si llegan a $w,z$ el cociente es
$$
 \frac{P_G^{h-2t}(w,z)/\pi(z)}{P_G^h(a,b)/\pi(b)} .
$$
La paridad es compatible automáticamente en esas aplicaciones.

## 4. Evitar incidencias en un paso

Desde un vértice $x$ del grafo extraído, un paso ordinario cumple uniformemente lo siguiente.

1. Llegar a un punto dado cuesta en probabilidad $O(1/D^2)$.
2. Para todo $r\in S$, llegar a un punto de $R_r$ cuesta $O(1/D)$. En efecto para $y=x\pm pq$ se requiere $pq\equiv\pm(a_r-x)\pmod r$. Si $r\in S_x$, solo sirven parejas que lo incluyan. En otro caso, fijados el signo y $p\in S_x$, el residuo de $q$ módulo $r$ queda determinado. El intervalo $(P,2P]$ tiene longitud menor que $r$, luego hay a lo sumo una elección. En ambos casos hay $O(d(x))$ aristas, frente a grado $\gg d(x)^2$.
3. Elegir un primo prefijado en la arista cuesta $O(1/D)$ por el mismo recuento. Si $z\ne x$ es una posición prefijada, exigir que algún primo de la arista acierte en $z$ cuesta también $O(1/D)$, pues $|S_x\cap S_z|\le2$ por divisibilidad de $x-z$.

El punto 2 es donde se usa de forma específica el paso consecutivo y la elección de una sola franja diádica. El punto 3 no requiere cota superior del grado en $z$.

## 5. Rutas individuales

Llamamos válida una trayectoria si sus vértices son distintos, sus etiquetas no se repiten y cada etiqueta utilizada solo aparece en los dos extremos de la arista correspondiente. Un paseo ordinario de largo $\le h$ es válido salvo probabilidad $O(h^2/D)$. Antes del primer fallo hay $O(h)$ vértices anteriores que evitar como destino y $O(h)$ etiquetas pasadas que no deben acertar en el destino. Una nueva etiqueta no puede ser de las ya utilizadas ni acertar en ninguno de los vértices anteriores distinto del actual. Estas restricciones cuestan $O(h/D)$ por paso por §4.

Para el puente entre dos posiciones distintas $a,b\in\mathcal V$, las dos mitades extendidas de largo $\lceil3h/4\rceil$ son válidas salvo probabilidad $O(h^2/D)$. Los conflictos que no se ven en ellas están dentro de la comparación de los dos prefijos de largo $\lfloor h/3\rfloor$ desde los extremos. Para dos paseos independientes desde $a,b$ se impide al primero visitar $b$ o emplear etiquetas que acierten en $b$ hasta ese tiempo, con coste $O(h/D)$ por §4, deteniéndose en la primera infracción. En el segundo paseo se prohíben además los vértices del primero, las etiquetas del primero en cada nuevo vértice y las etiquetas que acierten en cualquier vértice del primero como participantes en una arista del segundo. El origen $b$ ya cumple los requisitos. De nuevo el coste total es $O(h^2/D)$. Por la dominación conjunta del §3, la probabilidad de invalidez del puente es $O(h^2/D)$ uniformemente.

## 6. Extensión simultánea

Reservamos desde el inicio todos los extremos del multigrafo utilizado y construimos sus rutas una a una. Al trazar una ruta de $a$ a $b$ hay $O(mh)$ vértices y etiquetas anteriores. Un vértice interior debe evitar todos los vértices anteriores y los extremos reservados, y no puede recibir ninguna etiqueta anterior. Se comprueba mirando la entrada en ese vértice desde el extremo más cercano. Por §§3–4 y suma sobre posiciones cuesta en total $O(mh^2/D)$.

Se prohíben también todas las etiquetas anteriores en las nuevas aristas. Para cada arista se prohíbe además que una de sus etiquetas acierte en algún vértice anterior o reservado salvo si ese vértice es un extremo prescrito de la propia arista. Miramos la arista desde el extremo del camino más cercano. Si el punto de salida en esa orientación es interior y coincide con uno de los puntos prohibidos, ya está excluido por el párrafo anterior. Si es un extremo del camino, se exceptúa ese punto para la arista incidente. En los demás casos se aplica §4.3 al paso ordinario y se domina el prefijo por §3. La pérdida total es $O(mh^2/D)$. Las etiquetas anteriores en los extremos $a,b$ están correctamente reguladas porque esos puntos estaban reservados desde el principio.

Sumando la invalidez individual, la probabilidad de fallo es $O(mh^2/D)$. Después de fijar $C$ y las constantes de la poda, fijamos $c$ suficientemente pequeño para que esta cantidad sea menor que uno. Existe la ruta, y la inducción da la subdivisión completa.

## 7. Alcance

Para $W=o(n)$ arbitrario puede ocurrir que $n/(W L^7)$ tienda a cero. En tal caso el enunciado no produce rutas. [Traza](traza.md) cubre el régimen cualitativo con ventanas polilogarítmicas. Aquí la ventaja es imponer simultáneamente saltos consecutivos, posiciones extremas y muchos caminos. La prueba reduce la búsqueda de una mejora de potencia a descartar estas configuraciones aritméticas, sin afirmar que sean imposibles.
