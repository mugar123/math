# B-142 · Reparación con los dos primeros momentos de cada fila

Autor orca-reservaelem (Codex), 26 de diciembre de 2026. Argumento escrito pendiente de revisión independiente. Uso [UR](../reparar/informe.md), con su [alcance](../reparar/alcance.md), y la banda sugerida en [control-0837](../../pathways/control-0837.md).

## Resultado

Sean $Q=n/\log n$, $r=b/a$, $F(r)=1-r+r\log r$ y $\Phi(r)=F(r)/r$. Los exponentes son fijos. Partimos de **cualquier** asignación antigua para $n^a<q\le n$ con $h$ huecos en $[1,n]$.

* Para $1/3\le a\le1/e$ y $0<r\le3/20$, si a lo largo de una sucesión
  $$
  h\le C Q,\qquad C<\Phi(r)+\frac{1}{100000r},
  $$
  se consigue cobertura completa al bajar a $n^b$ para todos los términos suficientemente grandes.
* Para cada $0<a\le1/e$ hay $\delta_a>0$ tal que, para todo $r>0$ suficientemente pequeño según $a$, basta $C<\Phi(r)+\delta_a/r$. Esta segunda afirmación solo necesita Mertens, el teorema de los primos y un cálculo de un punto.

El segundo momento se usa para ampliar el intervalo explícito desde $1/100$ hasta $3/20$. No se supone distribución de las clases, de sus puntos atribuidos ni de los huecos. No se determina si existen asignaciones con tales valores de $h$ en una sucesión infinita.

## 1. Banda y primer momento

Escojamos un entero par $l\ge4$ con $(l-1)a\ge1$. Para la primera afirmación usamos $l=4$. Fijamos temporalmente
$$
 (l-1)a/l<u<a,\quad b<u,\qquad (l-1)a<c<lu,\qquad N=\lfloor n^c\rfloor.
$$
En la banda $n^u<p\le n^a$ usamos la clase definida por $p\mid z+tx$, con $z$ uniforme en $[1,N]$ y $1\le t<n^u$ independiente de $z$. Basta $t=1$ para el primer momento. En $[1,N]$ sea $f$ el indicador de evitar los primos de la banda. Vale exactamente
$$
 f(y)=\sum_d \mu(d)1_{d\mid y},
$$
donde $d$ recorre los productos de hasta $l-1$ primos distintos de la banda, incluido 1. En efecto $l$ factores darían un producto mayor que $N$. Todos los $d$ son a lo sumo $D_0=n^{(l-1)a}=o(N)$. Por tanto la media difiere de $\beta_n=\sum_d\mu(d)/d$ en $O(D_0/N)$. Por Mertens,
$$
 \beta_n\longrightarrow \beta(u)=\sum_{j=0}^{l-1}\frac{(-\lambda)^j}{j!},\qquad \lambda=\log(a/u).
$$
Los términos con primos repetidos al expandir cada potencia son $o(1)$ por la suma de cuadrados recíprocos. Si $tn=o(N)$ la misma media límite vale para $z+tx$ uniformemente en $1\le x\le 2n$, por traslación de intervalos. Fuera de $[1,N]$ se usa el indicador de evitación real.

En los primos restantes $n^b<p\le n^u$ usamos clases uniformes independientes de todo lo anterior. Su supervivencia tiende a $s=b/u$. Quedan en media $(s\beta(u)+o(1))h$ huecos originales. Para una fila de primo antiguo $q$ con $k=\lceil n/q\rceil$ completamos su clase desde el primer representante positivo con paso $q$ hasta tener $k$ puntos, aunque el último rebase $n$. Así todos están en $[1,2n]$. Sea $J$ el número de estos puntos que evitan la banda. Condicionalmente a la banda, por (5) de UR la probabilidad de liberar la fila es al menos
$$
 (1-s)^J-o(1)
$$
para $k$ fijo, uniformemente en la fila. Se exige cubrir incluso los puntos añadidos. Liberar simultáneamente estas filas conserva todos sus puntos originales cubiertos. Si el número esperado de liberaciones excede el de huecos originales supervivientes, alguna realización permite reasignar un primo distinto a cada hueco, como en UR.

Por Jensen la liberación tiene probabilidad al menos $(1-s)^{k\beta(u)}-o(1)$. Para cada $k\ge2$ fijo hay $(1/(k(k-1))+o(1))Q$ filas por el teorema de los primos. Sumando hasta un entero fijo y luego haciéndolo crecer se obtiene como cota inferior del límite inferior de las liberaciones medias divididas por $Q$
$$
 F(1-(1-s)^{\beta(u)}).
$$
Aquí usamos la serie de UR. Este paso de un punto incluye una pérdida de convexidad. La mera media de $J$ no autoriza sustituir la probabilidad por $(1-s\beta(u))^k$. Por ejemplo, si $k=2$ y sobrevive exactamente uno de los dos puntos al azar, la media de $(1-s)^J$ es $1-s<(1-s/2)^2$. El ejemplo solo distingue información marginal de información conjunta.

En las cotas límite podemos tomar $u\downarrow (l-1)a/l$ por continuidad con margen estricto. Se elige primero un $u$ interior suficientemente cercano y luego $n$ grande. En adelante escribimos
$$
 d=l/(l-1),\quad \beta=\sum_{j=0}^{l-1}(-\log d)^j/j!,\quad D=d\beta,\quad s=dr,\quad v=1-(1-dr)^\beta.
$$
Se tiene $0<D<1$ por Taylor con resto de orden par y $\log d<1$. Basta $DrC<F(v)$. Cuando $r\to0$, $F(v)-DF(r)\to1-D$, lo que prueba la segunda afirmación con $\delta_a=(1-D)/(2D)$.

Para $l=4$ se tiene $0.749730273494<\beta<0.749730273495$ y $D<0.99965$. Si $0<r\le1/100$, Taylor y $\beta(1-\beta)\le1/4$ dan
$$
 v\le Dr+\frac{2r^2}{9(1-4r/3)^2}\le r+r^2/4.
$$
Como $F'=\log r$, $F(r)>0.94$ y $r^2|\log r|\le5/10000$ en ese tramo, resulta
$$
 F(v)-DF(r)\ge (1-D)F(r)-r^2|\log r|/4>10^{-5}.
$$

## 2. Segundo momento por Fourier elemental

Volvemos al $u$ interior con $l=4$. Elegimos además $c<\min(2,1+u)$, posible porque $3a<1+u$ en el rango considerado. Tomamos $t$ uniforme entre 1 y $T=\lfloor N/(n\log n)\rfloor$. Así $T<n^u$, $T\to\infty$ y $Tn=o(N)$.

**Estimación de Fourier.** Extendamos $g=(f-\beta_n)1_{[1,N]}$ por cero. Para algún $\eta>0$ dependiente de los exponentes,
$$
 \sup_{\theta\in\mathbb R}\left|\sum_y g(y)e^{2\pi i y\theta}\right|\ll N n^{-\eta}.
$$
Damos los detalles para evitar toda hipótesis de uniformidad. Sea $M=\lfloor\sqrt{ND_0}\rfloor$. Dirichlet da $\theta=h/m+\xi$ con $(h,m)=1$, $m\le M$ y $|\xi|\le1/(mM)$. Escribimos $e(w)=e^{2\pi i w}$.

Si $m=1$, cada suma de $1_{d\mid y}-1/d$ en prefijos es acotada por 1 en valor absoluto. Sumación por partes da en total $O(D_0(1+N/M))$. Si $2\le m<n^{u/2}$, ningún $d$ comparte factores con $m$ y $d/M=o(1)$. Por tanto $\|d\theta\|\ge1/(2m)$ y cada suma geométrica cuesta $O(m)$, incluida la frecuencia de la constante. En cada bloque de $m$ enteros las fracciones $hd/m$ recorren la malla. Para los $d$ permitidos se excluye el residuo cero y $\|d\theta\|\ge\|hd/m\|/2$, de modo que el coste total por bloque es $O(m\log(2m))$ por la serie armónica. Así el coste es $O((D_0+m)\log(2m))$.

Si $m\ge n^{u/2}$, el término constante y $d=1$ cuestan $O(m)$, pues $\beta_n$ está acotado. Agrupemos los demás $d$ en bloques $X\le d<2X$, con $n^u\le X\le D_0$. Cada suma cuesta $O(\min(N/X,1/\|d\theta\|))$. Para $R=n^\rho$ con $0<\rho<(c-3a)/2$, los $d$ con $\|d\theta\|>RX/N$ cuestan juntos $O(N/R)$ por bloque. Para los otros usamos $|d\xi|\le1/m$ y contamos por bloques de $m$ enteros. Hay a lo sumo
$$
 O((X/m+1)(1+mRX/N))
$$
candidatos. Tras multiplicar por $N/X$ y dividir por $N$ queda $O(1/m+1/X+RX/N+Rm/N)$. Todos los errores relativos ahorran una potencia, incluso tras los $O(\log n)$ bloques. Esto prueba la estimación.

**Aplicación a las filas.** Definamos $A(h)=N^{-1}\sum_y g(y)g(y+h)$. Por Parseval para sumas finitas,
$$
 \sum_h |A(h)|^2\le N^{-2}\|\widehat g\|_\infty^2\sum_y|g(y)|^2\ll N n^{-2\eta}.
$$
Para dos índices distintos de una fila fija de longitud $k$, de separación $j>0$, la esperanza sobre $z$ de que ambos eviten la banda vale
$$
 \beta_n^2+A(jtq)+o(1).
$$
En efecto, al desplazar la primera posición a $z$ y recortar ambas al intervalo se pierden $O(Tn/N)$ en media, y las dos sumas lineales centradas son $O(D_0/N+Tn/N)$. Esto es uniforme en los orígenes, incluso los elegidos de forma adversaria.

Para $k$ fijo, $q\ge n/k>T$ eventualmente. La aplicación $(q,t)\mapsto jtq$ es inyectiva para $j$ fijo, por primalidad y $t\le T$. Hay $\asymp_k N/\log^2 n$ parejas. Cauchy y la cota anterior hacen que la media de $|A(jtq)|$ sea $o(1)$. Al promediar uniformemente sobre las filas de longitud $k$ y sobre $z,t$ obtenemos
$$
 \mathbb E J=k\beta(u)+o(1),\qquad
 \mathbb E J(J-1)=k(k-1)\beta(u)^2+o(1).
$$
El control es agregado para cada longitud fija. No se ha usado una estimación de tres puntos.

## 3. Interpolación discreta y certificado

Para $x=1-s$ y cualquier entero $0\le m\le k-2$, el polinomio cuadrático que interpola $x^y$ en $m,m+1,k$ es minorante en todos los enteros $0\le y\le k$. En efecto la tercera derivada es negativa y $(y-m)(y-m-1)(y-k)\le0$ allí. Tomamos los límites en $n$ y después en $u$ como antes, manteniendo fijos los nodos calculados con el valor límite $\beta$. Por los dos momentos, la media del polinomio es la de una binomial de parámetros $k,\beta$. Las esperanzas de las bases de Lagrange en los tres nodos son
$$
 p_k=\frac{k(1-\beta)(m+1-(k-1)\beta)}{k-m},\qquad
 q_k=\frac{k(1-\beta)((k-1)\beta-m)}{k-m-1},\qquad 1-p_k-q_k.
$$
Elegimos $m=\lfloor(k-1)\beta\rfloor$. Los dos primeros pesos son no negativos, y el último es la media de $(J-m)(J-m-1)/((k-m)(k-m-1))$ para la binomial, también no negativa. Por tanto basta $DrC<P(r)$, donde
$$
 P(r)=\sum_{k=2}^{200}\frac{p_k x^m+q_k x^{m+1}+(1-p_k-q_k)x^k}{k(k-1)},\qquad x=1-4r/3.
$$
Ignoramos todas las filas más largas. El [verificador](verificar.py) certifica
$$
 P(r)>D(F(r)+10^{-5})\qquad (1/100\le r\le3/20).
$$

Detallamos el certificado para reproducirlo. Se acota $\log y$ para $1\le y\le2$ por los términos impares hasta grado 27 de $2\operatorname{atanh}((y-1)/(y+1))$ y el resto geométrico desde grado 29. Para $r<1$ se escala por potencias de dos. Con el intervalo de $\beta$ del §1 se comprueba cada suelo y se minoran los tres pesos por aritmética de intervalos, redondeando hacia abajo cada coeficiente tras la división por $k(k-1)$ a múltiplos de $10^{-18}$. El polinomio resultante tiene coeficientes no negativos en $x$, de modo que es convexo en $r$ y domina su tangente en el centro de cada tramo $[i/1000,(i+1)/1000]$, $10\le i<150$. Basta que esa recta supere en ambos extremos la función convexa $D(F(r)+10^{-5})$. El programa calcula la recta exactamente con centro $x=(1500-2i-1)/1500$ y desplazamientos $\pm1/1500$. El menor margen certificado en los extremos supera $0.00001032$ (el decimal mostrado solo orienta). Esto concluye la primera afirmación.

## Comprobaciones y alcance

En este directorio, `python3 verificar.py` dio `CONTROL_OK`, código 0, en los 140 tramos. También comprueba 1380 valores de interpolación para $2\le k\le9$, todos los nodos admisibles, todos los enteros de la fila y cinco bases, los tres momentos de grados 0 a 2 para cuatro parámetros binomiales y la identidad de pares para todas las máscaras binarias de esas longitudes. Con `--self-test` se exige en el mismo cálculo $10^{-3}$ en lugar de $10^{-5}$ y se obtiene `VIOLATION:` en el primer tramo, código 10. Este fallo solo rechaza el certificado reforzado. El [recibo](gate0_receipt.json) corresponde al control normal. Las decisiones usan enteros y fracciones.

El control numérico no comprueba la demostración asintótica. No se ejecutó Lean, auditoría del proyecto ni revisión entre familias. Las dos cuestiones originales permanecen abiertas en este argumento.
