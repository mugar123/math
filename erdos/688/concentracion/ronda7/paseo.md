# Caminos paralelos por un paseo reversible

Mejora de [ciclos](ciclos.md) propuesta por Unión. Conservamos todo el resultado de §1 de esa nota con los parámetros simultáneos
$$
 K=\lceil e^{3\sqrt L}\rceil,\quad
 h=\lfloor e^{0,65\sqrt L}\rfloor,\quad
 m=\lceil e^{0,2\sqrt L}\rceil,\qquad L=\log n,
$$
donde ahora hay al menos $m$ caminos paralelos del mismo largo $j$ con $2\le j\le h$. Sigue cumpliéndose $(2h+1)Kn^{2v}=o(n)$.

## 1. Transición

Hacemos la poda de ciclos §2. Los grados de ventana $d_V$ están entre $c\alpha K$ y $K$, y en un contacto $x$ hay $N_x$ ventanas incidentes con $cT^2\le N_x\le 2T^2$, donde $\alpha\gg 1/L$, $T\to\infty$. Desde una ventana $V$ se elige uniformemente uno de sus contactos $x$. El siguiente paso consiste en elegir una ventana $U$ incidente en $x$ cuya pareja sea disjunta de la de $V$.

En cada contacto hay una matriz simétrica biestocástica $Q_x$ sobre las ventanas incidentes, soportada en estos pasos admisibles y con entradas $\le2/N_x$. En efecto cada ventana tiene a lo sumo $4T$ incompatibles pues cada primo suyo puede ir con menos de $2T$ compañeros. El grafo bipartito de compatibilidad sobre dos copias de las ventanas incidentes tiene grado mínimo mayor que $N_x/2$ y por Hall posee emparejamiento perfecto. Elegimos una permutación uniforme $\pi$ compatible y tomamos $Q_x(V,U)=\Pr(\pi(V)=U)$. Pasar a la inversa preserva la distribución. Para la cota de entradas, si $\pi(V)=U$, el intercambio de las imágenes de $V$ y $W$ sigue siendo válido para al menos $N_x-8T$ elecciones de $W$, admitiendo $W=V$. La permutación resultante determina $W$ como preimagen de $U$, y luego determina $\pi$. Se concluye por conteo.

El paso marcado $V,x,U$ tiene probabilidad $Q_x(V,U)/d_V$. Para toda trayectoria de $V$ a $U$ el cociente entre su probabilidad y la de su reversa, cuando es positiva, es $d_U/d_V\le 1/(c\alpha)$ por telescopado. Esta pérdida solo se paga una vez al invertir la trayectoria completa.

## 2. Supervivencia

Seguimos la cadena durante $h$ pasos sin renormalizar al exigir las condiciones de validez individual de ciclos §3. Dada una historia todavía válida, los anteriores contactos y los puntos que reciban etiquetas pasadas ajenas a la ventana actual excluyen $O(h)$ opciones de contacto, por unicidad de la intersección con cada primo ajeno. Las dos etiquetas de la ventana actual están ya excluidas en la nueva pareja por construcción.

Hay que impedir que una etiqueta de la nueva pareja incida en un contacto pasado. Para $T\le\sqrt{\alpha K}$ se pueden excluir directamente los puntos que reciban alguno de los $O(hT)$ primos de los contactos anteriores, salvo las etiquetas de la ventana actual. Para $T>\sqrt{\alpha K}$, en un contacto nuevo $x$ cada contacto anterior $y$ comparte con $x$ a lo sumo dos primos. Entre las $N_x$ ventanas posibles se excluyen a lo sumo $O(hT)$, cada una de probabilidad $\le 2/N_x$. Sumando la probabilidad condicional de primer fallo en los $h$ pasos resulta
$$
 O\left(\frac{h^2}{\alpha K}+
 \min\left(\frac{h^2T}{\alpha K},\frac{h^2}T\right)\right)
 \ll \frac{h^2}{\sqrt{\alpha K}}=o(1).
$$
La última desigualdad usa $2\cdot0,65<3/2$. Es uniforme en la ventana de salida y en la velocidad de crecimiento de $T$.

## 3. Masa entre ventanas

Sea $M_j$ la máxima probabilidad, partiendo de una ventana dada, de acabar en otra prefijada tras $j$ pasos válidos, maximizando sobre ambas. Como cada dos ventanas distintas comparten a lo sumo un punto y no se permiten bucles,
$M_1\le 1/(c\alpha K)$. Si no existen $m$ caminos simultáneos del resultado para ningún largo hasta $h$, afirmamos
$$
 M_j\le \frac{C m h^2}{\alpha^2 K}
 \max_{1\le i\le\lceil j/2\rceil} M_{j-i}\quad(2\le j\le h).
$$
En efecto, fijada una colección maximal de menos de $m$ caminos entre los extremos, se distinguen los mismos conflictos de ciclos §4. La orientación del conflicto desde el extremo más cercano cuesta a lo sumo $1/(c\alpha)$ por reversibilidad. Para un índice $i$ ya orientado y un prefijo de longitud $i-1$, un contacto prefijado, o que reciba un primo ajeno prefijado, cuesta a lo sumo $1/(c\alpha K)$. Existen $O(mh)$ de esas prohibiciones. Para una etiqueta que deba figurar en la pareja nueva, el primo fija el contacto si la transición es válida y deja $O(T)$ ventanas nuevas. Así la probabilidad es $O(1/(\alpha KT))$. Hay $O(mhT)$ de estas prohibiciones contando todos los primos en contactos de la colección. Se suma sobre índices y prefijos, que tienen peso total a lo sumo uno para cada índice. Al acotar el sufijo se puede olvidar la historia previa. Esto prueba la afirmación.

El coeficiente anterior $a=C m h^2/(\alpha^2 K)$ tiende a cero y domina $M_1$. Se sigue $M_j\le a^{1+\lfloor\log_2 j\rfloor}$ por inducción. Por supervivencia desde una ventana cualquiera y porque hay $O(n/K)$ ventanas,
$$
 1-o(1)\le O(n/K)a^{1+\lfloor\log_2 h\rfloor}.
$$
El logaritmo del lado derecho es a lo sumo
$$
 \left(1-\frac{0,65(3-1,30-0,20)}{\log 2}+o(1)\right)L,
$$
negativo con margen de orden $L$. La contradicción demuestra el resultado.
