# Sexta ronda. Un modelo entero para los solapamientos altos y bajos

## Resultado y alcance

Sea $L=\log n$ y $9/25\le c\le1/e$, posiblemente variable. Escribamos $\mathcal P=\{p\text{ primo}:n^c<p\le n\}$. Para todo $n$ suficientemente grande existe una familia de conjuntos $A_p\subset[1,n]$ con las siguientes propiedades simultáneas.

1. Cada $|A_p|=\lfloor n/p\rfloor$.
2. Para todo $p\ne q$, si $pq\le n$ se tiene $|A_p\cap A_q|=\lfloor n/(pq)\rfloor$. Si $pq>n$, la intersección tiene cero o un elemento.
3. Para cualesquiera tres primos distintos $|A_p\cap A_q\cap A_r|\le1$. En particular dos posiciones no comparten más de dos etiquetas.
4. El grado máximo $d(m)=\#\{p:m\in A_p\}$ es $O(\sqrt L)$.
5. Se puede lograr cobertura entera de $[1,n]$ siempre que $1/e-c\ge C/\sqrt L$ para una constante absoluta $C$. En el resto del intervalo se dejan a lo sumo $O(n/\sqrt L)$ huecos.

El modelo no exige que $A_p$ sea una clase de residuos. Así no resuelve el problema aritmético. Sí realiza las condiciones puntuales de cardinalidad de todo el lado bajo y el alto, incluso los techos individuales de todos los pares y la unicidad de los triples. En particular una imposibilidad de cobertura en $c=0,36$ no puede seguir exclusivamente de esas condiciones. Para $c_n=1/e-C/\sqrt{\log n}$ realiza además cobertura con redundancia $O(n/\sqrt{\log n})$. Las constantes son uniformes en el intervalo indicado.

## 1. Etiquetas obligadas a encontrarse

Llamamos activas a las etiquetas $p\in\mathcal P$ con $p\le n^{1-c}$. Solo ellas intervienen en los pares con $pq\le n$. Usamos conjuntos de etiquetas, llamados perfiles en esta nota. Cada perfil se asignará a una posición nueva, sin restricciones sobre su coordenada. Las repeticiones de perfiles se permiten y se contabilizan con su multiplicidad. El objetivo inicial es realizar todos los encuentros forzados gastando $O(n/\sqrt L)$ unidades de redundancia en la parte activa. El coste de un perfil $Z$ es $(|Z|-1)_+$.

Pongamos $T=\sqrt L$ y $M=\lfloor n/T^2\rfloor$. Tomemos $M$ perfiles independientes. En cada uno incluimos las etiquetas activas independientemente con probabilidades $T/p$. La suma esperada de los tamaños de los perfiles es $O(n/T)$ por Mertens. Para cada par activo $p<q$ llamemos $Z_{pq}$ al número de perfiles que lo contienen y $\lambda_{pq}=n/(pq)$. Es una variable binomial de media $\mu_{pq}=MT^2/(pq)\le\lambda_{pq}$ y varianza $\le\lambda_{pq}$. En los pares obligatorios $pq\le n$ tenemos
$$
 \mathbb E|Z_{pq}-\lfloor\lambda_{pq}\rfloor|
 \le \sqrt{\lambda_{pq}}+1+T^2/(pq).
$$
En los pares $pq>n$, $\mathbb E(Z_{pq}-1)_+\le\mathbb E\binom{Z_{pq}}2\le\lambda_{pq}^2/2$.

Ambos errores suman $O(n/L)$. Para verlo usamos las consecuencias elementales de Chebyshev
$$
 \sum_{q\le X}q^{-1/2}\ll\sqrt X/\log X,\qquad
 \sum_{q>X}q^{-2}\ll 1/(X\log X)
$$
sobre primos, por sumación parcial. Para cada $p$ activo, $X=n/p\ge n^c$. Así la primera estimación multiplicada por $\sqrt{n/p}$ y la segunda por $(n/p)^2$ dan $O(n/(pL))$ en cada caso. El sumando uno en la cota de pares obligatorios está absorbido por $\sqrt{\lambda_{pq}}$. El resto de los redondeos cuesta $O(T^2)$ al sumar y $\sum_{p\text{ activo}}1/p=O(1)$.

Para cada triple distinto, el número $Z_{pqr}$ de apariciones tiene media $\le nT/(pqr)$. Por tanto
$$
 \sum_{p<q<r}\mathbb E(Z_{pqr}-1)_+
 \le\frac{n^2T^2}2\left(\sum_{p>n^c}p^{-2}\right)^3
 \ll n^{2-3c}T^2=o(n/L).
$$
En estas desigualdades solo sumamos sobre etiquetas activas salvo cuando ampliamos las sumas por positividad.

Para limitar el tamaño de los perfiles, si $D$ es el tamaño de uno, $\mathbb E e^D\le\exp((e-1)T\sum_{p\text{ activo}}1/p)$. Por consiguiente para una constante absoluta $C_0$ suficientemente grande,
$\mathbb E[D^2 1_{D>C_0T}]\ll e^{-T}$, usando $D^2\ll e^{D/2}$. La suma de los cuadrados de los tamaños descartados tiene esperanza $o(n/L)$.

Por Markov aplicado a la suma de las cantidades no negativas normalizadas podemos fijar una realización con tamaño total $O(n/T)$ y con la suma de todos los defectos anteriores y de los cuadrados descartados $O(n/L)$.

## 2. Reparación entera sin violar la capacidad de cada etiqueta

Descartamos los perfiles de tamaño mayor que $C_0T$. Esto pierde $O(n/L)$ incidencias de pares y nunca aumenta un exceso. Mientras algún par obligatorio supere su objetivo, algún par no obligatorio aparezca más de una vez o algún triple aparezca más de una vez, elegimos uno de los perfiles responsables y le quitamos **una sola etiqueta** del par o triple infractor. Cada paso disminuye la suma de excesos al menos en uno y ninguno puede crecer, por lo que bastan $O(n/L)$ pasos. Cada paso pierde a lo sumo $C_0T$ incidencias de pares obligatorios.

Ahora faltan $O(nT/L)=O(n/\sqrt L)$ incidencias de pares obligatorios. Añadimos cada una en un perfil nuevo de exactamente dos etiquetas. No se crea ninguna repetición de triples. De cada perfil quitamos las etiquetas que no participen allí en ningún par obligatorio y omitimos perfiles vacíos. Este último paso no pierde ningún par obligatorio. El coste total de lo realizado es
$$ W_0\ll n/T+nT/L\ll n/\sqrt L.$$

Cada aparición restante de una etiqueta activa $p$ está justificada por al menos un encuentro obligatorio en ese perfil. El número de apariciones no supera
$$
 \sum_{q\ne p,\ pq\le n}\lfloor n/(pq)\rfloor
 \le \frac np\sum_{n^c<q\le n^{1-c}}\frac1q
 \le \frac np(\log(16/9)+o(1))<\lfloor n/p\rfloor
$$
para $n$ grande, ya que $n/p\ge n^c$ y $\log(16/9)<1$. Todos los primos en la suma son admisibles. Completamos cada etiqueta hasta su objetivo con perfiles unitarios, incluidas todas las etiquetas no activas. La redundancia sigue siendo $W_0$ y el número de perfiles no vacíos es exactamente
$$
 N=\sum_{p\in\mathcal P}\lfloor n/p\rfloor-W_0
   =n\log(1/c)-W_0+O(n/L)
$$
por Mertens y Chebyshev. Si $N\le n$ distribuimos los perfiles en posiciones distintas y dejamos $n-N$ vacías. La desigualdad $\log(1/c)-1\ge e(1/e-c)$ prueba que $N\ge n$ bajo la condición de separación del enunciado, tomando $C$ suficientemente grande.

## 3. Ajuste del coste sobrante exclusivamente en el lado alto

Si $N>n$, debemos reducir el número de perfiles en $N-n\le(\log(25/9)-1+o(1))n<0,022n$. Bastan para ello los perfiles unitarios de etiquetas $n^{0,65}<p\le n^{0,9}$, que son no activas y suman
$$ (\log(0,9/0,65)+o(1))n>0,3n$$
apariciones. Unimos dos perfiles unitarios con etiquetas distintas de esa familia si el par no se ha usado previamente. Nunca habrá más de una incidencia para cada uno de estos pares y su producto excede $n$. Si el proceso se atascara, las etiquetas que aún tienen unidades disponibles formarían una clique de pares usados. Cada etiqueta tiene grado a lo sumo $n^{0,35}$ en el grafo de pares usados, así que quedarían a lo sumo $(1+n^{0,35})n^{0,35}=o(n)$ unidades. Esto es imposible antes de realizar $0,022n$ uniones. Podemos por tanto detenernos exactamente en $n$ perfiles y asignarlos a $[1,n]$.

## 4. Comprobaciones frente a las cotas de solapamiento

Para toda banda fija de primos hasta $\sqrt n$, los recuentos de pares, tanto internos como cruzados, difieren de los valores por CRT en a lo sumo una unidad por par. Esto vale simultáneamente para todas las subfamilias. Los primos activos solos tienen redundancia $O(n/\sqrt L)$. La identidad de momentos por tanto fuerza también en este modelo la concordancia relativa de grados crecientes entre las familias de masa positiva hasta $\sqrt n$, aun con corte fijo $0,36$. Las incidencias adicionales destinadas a gastar el exceso de capacidad se encuentran en etiquetas por encima de $n^{0,65}$.

El modelo cumple los umbrales de [momentobanda](momentobanda.md). Para cualquier familia, $\sum d_S^3\le O(L)\sum d_S=O(nL)$, absorbido por $\sqrt n\,P^{3/2}/L^{5/2}$ para $P\ge n^u$, $u>1/3$ fijo. Por Hölder y truncación esto basta para ambas cotas superiores de (1) de aquella nota. También respeta las cotas de impactos en filas **seleccionadas** de primos o de pares de primos. Si la fila tiene cardinal $\le K$ y hay $s$ etiquetas de prueba, el total de impactos es a lo sumo $O(K\sqrt L)$, inferior a $\sqrt{sK}$ si $s/K$ crece como potencia positiva de $n$. En particular para filas de pares en una franja diádica con $x>1/3$ se cumple $I_{pq}\le O(n^{1-2x}\sqrt L)=o(n^{(1-x)/2}/\sqrt L)$.

Esta comprobación no incluye las estimaciones simultáneas sobre todas las traslaciones de una clase, ni las restricciones de separación entre dos aciertos de una etiqueta. Para pasar a una obstrucción lineal real hace falta una propiedad adicional que el modelo no respete. Una diferencia concreta es que, numerando los aciertos de $p$ en orden creciente, los encuentros con $q$ deben formar una progresión de paso exacto $q$ en esos índices. El modelo garantiza cuántos encuentros hay pero deja su orden libre.
