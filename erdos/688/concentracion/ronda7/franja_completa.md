# Pasos consecutivos sin restringir a una diádica

En la situación de [consecutivos §1](consecutivos.md) se puede mejorar la hipótesis al usar la franja entera $(n^u,n^v]$ de dos maneras. Se pierde la prescripción de extremos.

* Si $2\le m\le c n/(W L^2)$, hay $m$ caminos paralelos de longitud exactamente $\lceil L\rceil$ entre las mismas dos posiciones, sin repetir posiciones internas ni etiquetas, con pasos consecutivos $\pm pq$. Esta primera versión admite aciertos adicionales de alguna etiqueta elegida en otras posiciones utilizadas.
* Si $2\le m\le c n/(W L^6)$, hay $m$ caminos paralelos de longitud exactamente $2\lceil C L^3\rceil$ con las mismas propiedades y sin esos aciertos adicionales.

Todos los puntos usados tienen grado $\gg n/W$ en la franja. Aquí $L=\log n$, $c>0$ pequeño y $C$ grande según $u,v$. Para la frontera $c_n\to1/e$ se pueden usar franjas fijas entre $1/e$ y la raíz.

## 1. Grafo

Sea $S$ la franja completa y $d(x)=|S_x|$ su grado. El mismo recuento de [consecutivos §2](consecutivos.md) da ahora $B=\sum\binom{d(x)}2\asymp n$, sin pérdidas logarítmicas. Tomamos $D=c_1 n/W$ con $c_1$ pequeño. Se retiran los puntos de grado inferior a $D$, cuyo coste en $B$ es $\le DW/2$. Se poda el grafo de pares consecutivos $y=x\pm pq$ hasta que el grado de cada punto superviviente sea $\gg d(x)^2$. El coste es admisible como en la referencia indicada. Conservamos la notación $D$ en ambas versiones. A diferencia del caso diádico no se presupone que los aciertos en un primo arbitrario $r$ estén poco representados entre los destinos de un paso.

## 2. Traza para etiquetas distintas

Sea $P$ el paseo simple sin estancias del grafo podado. Es autoadjunto para los pesos de grado. Escribamos $E_x$ para el proyector diagonal en el vértice $x$ y $A_r$ para la parte de $P$ soportada en aristas que usan la etiqueta $r$. Las $A_r$ son autoadjuntas y $\sum A_r=2P$. Por el grado mínimo y porque una arista que contiene $r$ tiene a lo sumo $2d(x)$ posibilidades desde $x$, se tiene
$$
 \sum_x E_xP^2E_x\mathbf1\ll D^{-2}\mathbf1,\qquad
 \sum_r A_r^2\mathbf1\ll D^{-1}\mathbf1.
$$
Para la primera cota, $P^2(x,x)$ es la media sobre vecinos de los inversos de sus grados.

Aplicamos [traza §3](traza.md) a paseos cerrados de largo $2h$ con $h=\lceil L\rceil$. Una repetición de posición a distancia uno es imposible, y a distancia entre dos y $2h-2$ tiene peso a lo sumo
$$
 \sum_x\operatorname{tr}(E_xP^2E_xP^{2h-2})\ll D^{-2}\operatorname{tr}(P^{2h-2}).
$$
Una repetición de etiqueta entre dos aristas tiene peso a lo sumo
$$
 \sum_r\operatorname{tr}(A_r^2P^{2h-2})\ll D^{-1}\operatorname{tr}(P^{2h-2}).
$$
En ambas cotas se usan autoadjunción, convexidad en los exponentes y la suma de filas como en esa referencia. Por Hölder el cociente de trazas consecutivas pares es $O(1)$. Así la fracción de ciclos defectuosos es $O(L^2/D)$. Condicionando en los extremos y suprimiendo un camino por cada conflicto entre $2m$ muestras, como en traza §4, se concluye la primera versión.

## 3. Validez individual por estacionariedad

Para la segunda extraemos la parte expansora bipartita $G$ de [consecutivos §§2–3](consecutivos.md). Usamos el paseo simple sin estancias $P_G$, estacionaria $\pi$ y tiempo par $h=2\lceil C L^3\rceil$. Conservamos los apartados 1 y 3 de [consecutivos §4](consecutivos.md). Desde cualquier $x$, llegar a una posición prescrita cuesta $O(D^{-2})$, usar una etiqueta prescrita cuesta $O(D^{-1})$ y elegir alguna etiqueta que acierte en un $z\ne x$ prefijado cuesta $O(D^{-1})$ porque $|S_x\cap S_z|\le2$.

En el paseo de largo $h$ iniciado en estacionariedad, la probabilidad de repetir alguna posición o etiqueta es $O(h^2/D)$. Para una incidencia adicional, fijemos una arista y una posición de la trayectoria no adyacente a ella. Orientamos la trayectoria de modo que aparezca primero la posición y luego la arista. La ley estacionaria es invariante por inversión. Si la posición ya coincide con el origen de la arista, esto pertenece a las repeticiones. En otro caso el coste de que la arista utilice alguna etiqueta de esa posición es $O(1/D)$ por la cota anterior. Por tanto el paseo es individualmente válido salvo probabilidad $O(h^2/D)$. Existen dos extremos distintos $a,b$ tales que el puente entre ellos es individualmente válido con probabilidad $\ge 1-O(h^2/D)$, al promediar sobre ambos extremos.

## 4. Compatibilidad entre puentes

Tomamos dos puentes independientes entre esos extremos. El coste de que uno no sea individualmente válido ya está controlado. Fijada la trayectoria válida del primero, las ocupaciones de posiciones internas del segundo se examinan por entrada desde el extremo más próximo como en consecutivos §6. La probabilidad de una coincidencia interna con un vértice del primero es $O(h^2/D^2)$ por mezcla. La de repetir una etiqueta del primero en el segundo cuesta $O(h^2/D)$.

Para cada arista del segundo puente, impedir que utilice etiquetas incidentes en cualquier vértice del primero, excepto los extremos permitidos de la propia arista, cuesta en total $O(h^2/D)$ como en consecutivos §6. En efecto, se mira la arista desde el extremo más próximo. Si el punto prohibido coincide con el origen de la arista, esa repetición ya fue excluida o el punto es el extremo permitido. De lo contrario se aplica la cota $O(1/D)$ del §3 por vértice. **Para la incidencia en sentido contrario intercambiamos los dos puentes independientes** y condicionamos ahora al segundo. No se usa un control de la probabilidad de alcanzar una clase prefijada. La incompatibilidad total tiene probabilidad $O(h^2/D)$.

Entre $2m$ puentes independientes el número esperado de pares malos es $O(m^2 h^2/D)<m$ para $c$ pequeño. Retirando un índice por cada par malo se obtienen las rutas pedidas. Esta selección usa dos extremos adecuados y no garantiza que sirvan cualesquiera dos prescritos de la parte expansora.
