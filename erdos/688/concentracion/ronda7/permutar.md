# Límite del criterio espectral de separaciones

Partimos de [perturbaciones](perturbaciones.md) de la misma ronda. Después de permutar aleatoriamente todas las posiciones de su ejemplo se mantienen los recuentos exactos de encuentros por pares, la unicidad de ternas, la cobertura de todo el intervalo, el grado máximo polilogarítmico y la redundancia activa $o(n)$. En este modelo se obtiene incluso la conclusión espectral de [espectroSaltos](espectroSaltos.md) en **cada fila y cada salto no nulo** del régimen pequeño. El perfil permutado pierde el control sobre la posición de cada acierto respecto de la clase original. En particular no se presenta como una mejora del ejemplo de perturbaciones en todos sus parámetros.

## 1. Enunciado

Tomemos $c_n=1/e-(\log n)^{-1/8}$ en perturbaciones y fijemos $1/e<u<v<1/2$. Escribamos $P=n^v$ y $S$ para los primos de $(n^u,P]$. Tras la permutación, para cada $r\in S$ ordenemos de menor a mayor las $L=L_r=n/r+O(1)$ posiciones de la fila de $r$. Sean $u_p(i)$ los indicadores de que el primo $p\in S\setminus\{r\}$ acierta en la posición de índice $i$ de esa fila. Existe una permutación para la cual **simultáneamente** para todo $r\in S$ y todo $0<|j|\le L$,
$$
 \boxed{\left\|\left(
 \frac{\sqrt{pq}}{L}\sum_{1\le i,i+j\le L} u_p(i)u_q(i+j)
 -\frac{1-|j|/L}{\sqrt{pq}}
 \right)_{p,q\in S\setminus\{r\}}\right\|_{\rm op}\ll n^{-\eta}}\tag{1}
$$
con $\eta=\eta(v)>0$. Se incluye la diagonal. En la aplicación a clases auténticas, la diagonal puede distinguirse de inmediato al tomar $j=p$ porque entonces todos los aciertos en $p$ se repiten mientras se siga dentro de la fila. La conclusión relevante para la comparación con espectroSaltos es la que restringe (1) a familias disjuntas, como allí.

Se deduce la misma cuenta con error $o(L)$ para subconjuntos de etiquetas adaptados al salto incluso tras borrar todos los centros de bajo grado o de desacuerdo entre una lista fija de franjas, fuera de filas de masa recíproca $o(1)$ y una fracción $o(1)$ de los saltos. En efecto el argumento de concordancia cuadrática usa solo recuentos de pares y redundancia, y da una pérdida $o(L)$ de incidencias en esas filas como en [saltos §4](saltos.md). Al sumar todas las pérdidas de pares sobre los saltos la magnitud es $o(L)O(L)$, suficiente por Markov. En §4 precisaremos una versión sin excepciones en los saltos.

## 2. Un lema de permutaciones

Sean $a_i,b_i$ vectores reales de dimensiones $d_a,d_b$, $1\le i\le m$, y $\pi$ una permutación uniforme. Escribamos
$$
 X=\sum_i a_i b_{\pi(i)}^t,\quad
 \overline X=m^{-1}(\sum a_i)(\sum b_i)^t,\quad
 V=\max\left\{
 \max_i\|a_i\|^2\left\|\sum b_i b_i^t\right\|,\ 
 \max_i\|b_i\|^2\left\|\sum a_i a_i^t\right\|
 \right\}.
$$
Las normas son euclídeas y de operador. Para todo $k\ge1$ entero,
$$
 \mathbb E\|X-\overline X\|^{2k}\le(d_a+d_b)(16 k V)^k.\tag{2}
$$

Primero recordamos una demostración para signos independientes $\varepsilon_i$ y matrices simétricas $A_i$. Para $Y=\sum\varepsilon_i A_i$ y $Y_i$ el resultado de invertir solo el signo $i$,
$$
 \mathbb E\operatorname{tr}Y^{2k}
 =\frac12\sum_i\mathbb E\varepsilon_i\operatorname{tr}\big(A_i(Y^{2k-1}-Y_i^{2k-1})\big)
 \le(2k-1)\left\|\sum A_i^2\right\|\mathbb E\operatorname{tr}Y^{2k-2}.
$$
Para $k=1$ hay igualdad antes de usar la norma. Para $k>1$ se desarrolla la diferencia telescópica con $Y-Y_i=2\varepsilon_i A_i$. Si $a+b=2k-2$, el valor absoluto de $\operatorname{tr}(A_iY^a A_iY_i^b)$ se acota por
$$
 \frac a{a+b}\operatorname{tr}(A_i^2Y^{a+b})
 +\frac b{a+b}\operatorname{tr}(A_i^2Y_i^{a+b}).
$$
Basta diagonalizar separadamente $Y,Y_i$ y aplicar la desigualdad aritmético-geométrica a los valores absolutos de sus autovalores, con pesos dados por los cuadrados de los coeficientes de $A_i$ entre las dos bases. Ambas matrices tienen la misma distribución. La iteración da cota $d(2k\|\sum A_i^2\|)^k$ para el momento de orden $2k$ de la norma en dimensión $d$.

Para deducir (2) supongamos $m\ge2$ y elijamos un emparejamiento aleatorio uniforme de los índices, dejando uno libre si $m$ es impar. Sea $\tau$ el producto de las transposiciones y $X'$ el resultado de asignar a $i$ el vector $b_{\pi(\tau(i))}$. A $\pi$ fija,
$$
 \mathbb E_\tau(X-X')=\lambda(X-\overline X),
 \qquad \lambda=m/(m-1)\text{ para }m\text{ par},\quad \lambda=1\text{ para }m\text{ impar}.
$$
Basta pues mayorar el momento de $X-X'$ por Jensen. Condicionando en el emparejamiento y en la pareja no ordenada de índices de llegada de cada arista, $X-X'$ es la suma con signos independientes de las matrices
$$
 (a_i-a_j)(b_{\pi(i)}-b_{\pi(j)})^t
$$
escogiendo una orientación de referencia. Se aplica el resultado de signos a la dilatación simétrica de cada matriz $M$ con bloques no diagonales $M,M^t$ y diagonales cero. La suma de los cuadrados de las dilataciones tiene norma $\le8V$, porque las diferencias tienen norma a lo sumo dos veces la máxima de sus vectores y
$$
 \sum_{\{i,j\}} (a_i-a_j)(a_i-a_j)^t\preceq2\sum_i a_i a_i^t
$$
y análogamente para $b$. Esto prueba (2), trivial para $m=1$.

## 3. Aplicación a todas las filas

El multiconjunto de vectores
$$
 z_i=\left(\sqrt{p/L}\,u_p(i)\right)_{p\in S\setminus\{r\}}
$$
está fijado antes de permutar. Al permutar globalmente las posiciones, su orden en cada fila es uniforme, sin necesidad de independencia entre filas. Sea $D\ll(\log n)^{0.48}$ el grado máximo. Tenemos
$$
 \max_i\|z_i\|^2\le DP/L,\qquad
 \left\|\sum z_i z_i^t\right\|\le 2D,\qquad
 \sqrt L\,\bar z=(1/\sqrt p)_p+O_{\ell^2}(P/L),
$$
donde $\bar z=L^{-1}\sum z_i$. En efecto cada primo $p$ aparece $\lfloor n/(rp)\rfloor=L/p+O(1)$ veces. Para la segunda cota se aplica Cauchy en el soporte de cada vector y se suman los recuentos por primo. Para la tercera se suman los errores cuadrados $O(p/L^2)$.

Para $j>0$, las flechas de $i$ a $i+j$ forman caminos y se dividen en dos emparejamientos dirigidos alternando colores. Para $j<0$ basta trasponer. En un emparejamiento con $m$ aristas la pareja de conjuntos de vectores de salida y llegada se toma sin reemplazo, y condicionada a esos conjuntos la correspondencia es una biyección uniforme de sus índices. Por (2) la suma $\sum_{i\to i+j}z_i z_{i+j}^t$ de ese emparejamiento difiere de $m^{-1}A B^t$, con $A,B$ las dos sumas de vectores, en norma
$$
 O(D\sqrt{(P/L)\log n})
$$
salvo probabilidad $O(n^{-10})$. Se toma $k=\lceil20\log n\rceil$ y una constante grande en la desigualdad de Markov. Para controlar $A,B$ con la misma probabilidad de excepción usamos el argumento de signos directamente en la diferencia entre dos muestras disjuntas de tamaño $m$. En efecto $2m\le L$ y dada la primera muestra, la esperanza de su diferencia con la segunda es $L(A-m\bar z)/(L-m)$. Por Jensen y emparejando cada elemento de la primera con uno de la segunda, la diferencia se escribe como suma con signos de $m$ vectores. En la dilatación simétrica de vectores columna, el bloque escalar de la suma de cuadrados cuesta $\sum\|z_i-z_{i+j}\|^2\le4mDP/L$. Por tanto la cota justificada por este argumento es
$$
 \|A-m\bar z\|+\|B-m\bar z\|\ll \sqrt{mDP\log n/L}.
$$
El primer bloque también está controlado por la traza. Al expandir $m^{-1}AB^t$, puesto que $\|\bar z\|\ll L^{-1/2}$ y $m\le L$, el error respecto a $m\bar z\bar z^t$ es
$$
 O(\sqrt{DP\log n/L}+DP\log n/L).
$$
Los emparejamientos vacíos se omiten. Sumando ambos colores y sustituyendo $\sqrt L\bar z$ por el vector de recíprocos de raíces se obtiene (1) con cualquier $0<\eta<(1-2v)/2$. La unión de todas las probabilidades descartadas es $o(1)$.

## 4. Recortes fijos antes de permutar

Para cada fila se puede fijar antes de la permutación cualquier recorte de los vectores, incluso eliminando posiciones enteras de la cuenta sin cambiar sus índices. Las dos primeras cotas para $z_i$ sobreviven al poner a cero componentes o vectores completos. Si se borran $o(L)$ incidencias, en la tercera la diferencia adicional en norma es $o(1)$ por
$$
 \sum_p p e_p^2/L^2\ll\sum_p e_p/L,
$$
donde $e_p\le L/p+O(1)$ es el número de componentes eliminadas de etiqueta $p$. Así el mismo argumento da (1) con error $o(1)$, simultáneamente para el recorte fijado y la colección completa. Vale también para una lista polinómica prefijada de recortes aumentando $k$ y la constante. Por tanto tampoco esta adaptación de centros a los recuentos de clases fuerza una contradicción en ausencia de las restricciones aritméticas.
