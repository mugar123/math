# Dispersión forzada de candidatos y clases elegidas

Intervalos, ronda 3. Prueba escrita. En contraste con [fracciones.md](fracciones.md), aquí las familias de primos mayores que la raíz y todas sus clases son arbitrarias. No presuponemos una cota para su segundo momento ni reducimos los residuos a pocos centros.

Supongamos que en una sucesión de cortes $c_n\to c=1/e$ se cubre $n-o(n)$, así que $W=o(n)$. Fijamos $1/2<b<1-c$ y $0\le\gamma<6(1-b-c)$. Sea $Q$ la franja de primos $\sqrt n<q\le n^b$ y $H$ **cualquier** conjunto de hasta $n^\gamma$ posiciones. Denotamos por $D$ el grado de una colección de clases de dichos primos, sin duplicados por primo, de masa $v=O(1)$ contando cada clase con peso $1/q$. Los momentos recortados se dividen por $n$.

## 1. Clases elegidas

Si se toma la clase realmente elegida en cada módulo de cualquier subfamilia de $Q$, entonces

$$\boxed{\frac1n\sum_{m\notin H}D(m)(D(m)-1)\ge v^2-o(1).} \tag{1}$$

De hecho, si $v$ está separada de cero, en **más de $n^\gamma$ posiciones** deben acertar simultáneamente al menos $K$ primos de esa subfamilia y al menos $K$ primos de cualquier subfamilia pequeña $S\subset(n^{c_n},n^x]$ de masa separada de cero, para cualquier $K$ fijo y $c<x<1-b-\gamma/6$. Por ejemplo para $b=0.515$ se permite $\gamma=0.702$ y $x=0.36795$. Al tomar $b$ próximo a $1/2$ el límite superior de $\gamma$ se acerca a $3-6/e=0.79272\ldots$. Las dos subfamilias pueden depender de todas las clases, y la conclusión no exige que sean franjas completas.

Más generalmente para un número fijo de tales subfamilias grandes de masas $v_i$ y redundancias $g_i=(D_i-1)_+$, la matriz
$$\left(\frac1n\sum_{m\notin H}g_i(m)g_j(m)-v_i v_j\right)_{ij}$$
tiene autovalor mínimo al menos $-o(1)$. Esta restricción permite productos cruzados pequeños a cambio de mayores momentos propios.

## 2. Candidatos

Fijada una semilla $S$ como arriba y de masa $s$, calculamos $G_q$ como en [listas.md](listas.md), sin recorte. Tomamos ahora cualquier colección de masa $v=O(1)$ entre las clases con $G_q\ge s-o(1)$, donde la tolerancia es uniforme y tiende a cero. No hay restricción al número de candidatas de cada primo más allá de ser clases distintas. Con $\lambda=\log((1-b)e)$ se tiene

$$\boxed{\frac1n\sum_{m\notin H}D(m)(D(m)-1)\ge
\left(1+\frac1{1-\lambda}\right)v^2-v-o(1).} \tag{2}$$

Por tanto si $v>1-\lambda$ con holgura fija, hay un exceso de orden lineal sobre el momento factorial $v^2n$ incluso fuera de $H$. Para $b=0.515$ el umbral es $-\log(0.485)=0.7236\ldots$. El exceso es una alternativa a la restricción del número de opciones. No se ha excluido su existencia para clases totalmente arbitrarias.

## 3. Demostración

Usamos la norma cuadrática con medida uniforme en $[1,n]$ y $d_S$ para el grado de $S$. La colección de candidatos tiene a lo sumo $O(n^b)$ clases. Puesto que dos clases distintas de primos de $Q$ se cortan en a lo sumo un punto, se tiene $\sum_m D^2\ll n^{2b}$. Por otra parte $\sum_m d_S^3\ll n^{3x}$, pues las ternas distintas aciertan a lo sumo en un punto por $3c_n>1$, y los momentos primero y segundo son $O(n)$ por el resto chino. Hölder da
$$\sum_{m\in H}d_S D\ll |H|^{1/6}n^{x+b}=o(n).$$
También $\sum_H D\ll |H|^{1/2}n^b=o(n)$ porque $6(1-b-c)<2(1-b)$ para $b>1/2$. Escribimos $D'=1_{[1,n]\setminus H}D$, de media $v+o(1)$, y $f=(d_S-1)_+/s$, de media $o(1)$ y norma $1+o(1)$ por el resto chino y la identidad de [listas.md, §3](listas.md).

En el caso de las clases elegidas, $\langle d_S,D'\rangle=sv+o(1)$ por $x+b<1$, el resto chino y el recorte. Al sustituir los dos grados por sus redundancias la pérdida puntual es a lo sumo la redundancia global, ya que las dos familias de primos son disjuntas. En particular $\langle f,1_{[1,n]\setminus H}(D-1)_+\rangle=v+o(1)$. Proyectar sobre $f$ demuestra la afirmación matricial y (1). Sobre posiciones donde uno de los grados es menor que $K$ el producto de las redundancias suma $O(KW)=o(n)$. Si las posiciones restantes fueran a lo sumo $n^\gamma$ bastaría tomarlas como $H$, contradiciendo la identidad para las redundancias.

En el caso de candidatos se tiene $\langle f,D'\rangle\ge v-o(1)$ por las puntuaciones y el recorte. Sea $P$ el conjunto de primos admisibles hasta $n^{1-b}$ y $\lambda_n$ su masa. Por el resto chino $\langle d_P,D'\rangle\le\langle d_P,D\rangle=\lambda_n v+o(1)$, pues el coste de redondeos es $O(\pi(n^{1-b})n^b)=o(n)$. Asimismo
$$\|d_P-\lambda_n\|_2^2=\lambda_n+o(1),\qquad
\langle f,d_P-\lambda_n\rangle=\lambda_n+o(1).$$
Para la segunda igualdad se usa $g_S d_S=d_S(d_S-1)$ y para $P\setminus S$ se pierden a lo sumo $W$ incidencias al sustituir $d_S$ por $g_S$. Por consiguiente $\|f-(d_P-\lambda_n)\|_2^2=1-\lambda+o(1)$ y
$$v-o(1)\le\langle f-(d_P-\lambda_n),D'-v\rangle
\le\sqrt{1-\lambda+o(1)}\|D'-v\|_2.$$
Expandir este último cuadrado y restar la media de $D'$ prueba (2).
