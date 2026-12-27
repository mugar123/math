# Árboles inducidos a una sola escala por control de cruces

Aplicación de [crucesOptimo](crucesOptimo.md). La existencia de los árboles se obtiene con altura arbitraria y un exponente en el **grado**, sin necesidad de que este sea de tamaño potencia en $n$. El resultado de [capas](../ronda5/capas.md) tiene exponente en $n$, pero exige altura fija y separación de franjas.

## 1. Elección de escala

Supongamos cobertura salvo $o(n)$ en la frontera $c=1/e$. Fijamos una franja $1/e<u<v<3/8$ y sus primos $S$. Ponemos $K=\lfloor n^{0.23}\rfloor$, menor que la mitad de la longitud mínima de las clases de pares para $n$ grande, y $d(x)=|S_x|$ con $S_x=\{p\in S:x\in R_p\}$.

Para cualquier $0<\epsilon<1/2$ fijamos $0<\lambda<\epsilon/5$. Existe una escala $T=T_n\to\infty$, con $T\le n^{0.14}$, y un conjunto de centros concordantes $H$ de grados $T\le d<2T$ con
$$
 \alpha=\frac{\sum_{x\in H}\binom{d(x)}2}{\sum_x\binom{d(x)}2}\ge T^{-\lambda}.
$$
En efecto, por [capas, §2](../ronda5/capas.md) se puede trabajar en un conjunto de masa $1-o(1)$ para la medida de parejas y grados crecientes concordantes en cualquier lista fija de franjas admisibles de masa separada de cero hasta $\sqrt n$. Como tres primos aciertan a lo sumo en un punto, $\sum d^3\ll n+n^{3v}$, por lo que podemos también descartar $d>n^{0.14}$ con pérdida $o(1)$ en esa medida. El extremo inferior puede tomarse de grado $\ge J_n\to\infty$. Si todas las franjas diádicas restantes tuvieran masa inferior a $T^{-\lambda}$, la suma sería $O_\lambda(J_n^{-\lambda})=o(1)$, imposible.

Partimos cada clase de un par $e$ en ventanas de longitud entre $K$ y $2K$. Para una ventana $V$ de $e$ escribimos
$$
 B_V=\bigcup_{x\in H\cap V}(S_x\setminus e),\qquad |B_V|\le4KT .
$$
Cada etiqueta en esa lista corresponde a un único punto de la ventana.

**Afirmación.** En esta escala, cualquier árbol de a lo sumo $T^{3/2-\epsilon}$ vértices se realiza por ventanas de pares con todas sus etiquetas de base distintas, de forma que cada ventana tiene $\gg\alpha K$ centros en $H$, las ventanas vecinas comparten un único centro en $H$, todos esos centros son distintos, y dos ventanas no vecinas son disjuntas dentro de $H$.

## 2. Un grafo de ventanas con muchas salidas

Conectamos ventanas de pares disjuntos que se cortan en $H$. Cada encuentro es único por producto de tres primos mayor que $n$. En un punto de grado $d$ hay $\binom d2\binom{d-2}2/2$ aristas. Al sumar se obtienen $\gg\alpha n T^2$ aristas, pues $\sum_x\binom{d(x)}2\asymp n$ por el resto chino. Hay $O(n/K)$ ventanas. Por poda ordinaria del grafo no dirigido hay un subgrafo no vacío de grado mínimo
$$ m=c_0\alpha K T^2 $$
para $c_0>0$ fijo suficientemente pequeño. En particular sus ventanas tienen $\gg\alpha K$ centros en $H$, ya que cada centro da a lo sumo $2T^2$ vecinos.

Para dos ventanas $V,W$ pongamos $Y(V,W)=|B_V\cap B_W|/(4KT)\le1$. Si $W$ se elige uniformemente en un subconjunto de al menos $m/2$ ventanas del grafo y $V$ es cualquier ventana fija,
$$
 \mathbb E Y(V,W)\ll \frac1{\alpha\sqrt T}.\tag{1}
$$
En efecto con lista $B_V$ y umbral $C K\sqrt T$ hay solo $O(KT)$ excepciones por [crucesOptimo, (1)](crucesOptimo.md). El límite de $2T$ marcas por punto cumple la condición del lema para $n$ grande. En las excepciones se usa $Y\le1$ y fuera $Y\ll T^{-1/2}$. La cota es uniforme en el subconjunto elegido.

## 3. Añadir un hijo sin cruces prohibidos

Fijamos $N=\lfloor T^{3/2-\epsilon}\rfloor$ y $b_*=c_0\alpha T/100$. En cualquier construcción parcial de $\le N$ ventanas exigimos para cada ventana usada $V$
$$ \sum_{W\ne V\ \text{usada}}Y(V,W)\le b_*.\tag{2}$$
Si se cumple (2) podemos añadir un hijo a cualquier padre $V$ con al menos $m/2$ candidatos antes de comprobar (2) de nuevo. Veamos el recuento.

El par de base del padre es $e$ y el nuevo vecino tiene par $f$, con intersección asignada $x\in V\cap H$. Rechazamos los $\le N$ puntos de paso ya usados, de coste $O(N T^2)$. Para evitar todos los primos usados por parejas anteriores distintas de $e$ pagamos $O(N T)$ candidatos, pues cada primo exterior a $e$ acierta en un solo punto de $V$ como máximo. Ambas pérdidas son $o(m)$, por $N/\alpha\le T^{3/2-\epsilon+\lambda}\le n^{0.21}$ y $K\asymp n^{0.23}$.

Consideremos otra ventana antigua $W$ de par $g$. Si el nuevo vecino toca $W$ en un punto $y\in H$, entonces $y\ne x$ porque las intersecciones previas con el padre ya se excluyeron. Los dos primos de $f$ pertenecen a $B_V\cap B_W$. Fijado uno de ellos, determina $x$ en $V$ y $y$ en $W$ por unicidad. Como $x\ne y$, esos puntos comparten a lo sumo dos primos. Así queda determinado $f$ y su ventana, la que contiene $x$. Por ello el coste de esta exclusión es a lo sumo $|B_V\cap B_W|$. Sumando y usando (2) se pierden $\le4 KT b_*< m/4$ candidatos. Esto deja al menos $m/2$ candidatos, todos geométricamente admisibles.

## 4. Mantener todos los presupuestos de cruces

En cada etapa elegimos uniformemente entre los candidatos geométricamente admisibles. Primero restringimos ese sorteo a quienes tengan suma de $Y$ con todas las ventanas antiguas $\le b_*/2$. Esta restricción conserva una proporción $1-o(1)$, pues por (1) y Markov la proporción excluida es
$$ O\left(\frac N{\alpha\sqrt T b_*}\right)=O(T^{-\epsilon+2\lambda})=o(1).$$
Tras condicionar, el coste esperado con cada ventana anterior sigue siendo $\le C/(\alpha\sqrt T)$ por (1) y el factor de condicionamiento. Se parte de cualquier ventana del subgrafo como raíz y se recorre el árbol en orden de padres antes que hijos. Si algún presupuesto (2) falla, se detiene el sorteo y se cuentan incrementos cero desde ese momento.

Para una ventana introducida en cualquier etapa, su suma inicial es $\le b_*/2$. Los incrementos posteriores $Y_j\in[0,1]$ tienen esperanza condicional $\le C/(\alpha\sqrt T)$, incluso si dependen de toda la historia, por el razonamiento anterior. Por $e^y\le1+(e-1)y$ en $[0,1]$ e iteración de esperanzas condicionadas se tiene
$$
 \Pr\left(\sum_j Y_j>b_*/2\right)
 \le \exp\left(-b_*/2+(e-1)CN/(\alpha\sqrt T)\right)
 \le \exp(-b_*/3)
$$
para $n$ grande. La cota es uniforme en la historia hasta insertar la ventana. Si una posición de inserción nunca llega a usarse se considera que no falla. Como $N\exp(-b_*/3)=o(1)$, hay alguna ejecución sin fallo. Esto demuestra la afirmación.

El argumento solo da tamaño $T^{3/2-\epsilon}$, que puede crecer más lentamente que cualquier potencia de $n$. Sin la estimación de cruces, el recuento de emparejamientos de capas §6 permite de forma inmediata tamaños $o(\alpha T)$. En ambos casos las intersecciones adicionales fuera de $H$ no se controlan.
