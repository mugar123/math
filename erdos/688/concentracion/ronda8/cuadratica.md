# Cancelación cuadrática uniforme en filas y centros

Sea $1/3<u<v<1/2$, $R=n^u$, $P=n^v$, $\delta=\min(u/4,(1-2v)/3)$. Sean $\mathcal Q$ primos distintos de $[R,P]$ y $n/P\ll L\le n$. Para cualesquiera pesos complejos $|w_q|\le1$ y residuos $b_q$, escribamos
$$
 D(i)=\sum_{q\in\mathcal Q} w_q(1_{i\equiv b_q\bmod q}-1/q).
$$
Uniformemente en intervalos $J\subset [1,L]$ y $\theta,\alpha$ reales se cumple con $e(t)=\exp(2\pi it)$
$$
 L^{-1}\left|\sum_{i\in J} D(i)e(\theta i^2+\alpha i)\right|
 \le n^{-\delta+o(1)}.\tag{1}
$$
También se cumple para $L=n$ y $\mathcal Q$ cualquier familia de productos de dos primos distintos de $[R,P]$, con $\delta'=\min(u/3,(1-2v)/3)$. Los pesos y residuos de los productos son libres.

En particular se puede elegir una fase distinta en cada fila de longitud $\asymp n/p$ al medir al resto de clases sobre ella, y se puede medir globalmente la distribución de los encuentros de dos etiquetas mediante cualquier fase cuadrática. Las matrices de residuos no necesitan hipótesis de concordancia.

## 1. Arcos mayores

Para $\theta=0$ la cota es $n^{o(1)}(1/R+P/L)$ con primos. En efecto, por bloque $Q<q\le 2Q$ la expansión tiene frecuencias no nulas $k/q$ separadas por al menos $1/(4Q^2)$, con coeficientes de módulo a lo sumo $1/Q$. Para cualquier $\alpha$ la suma en $i$, dividida por $L$, está acotada por $\min(1,1/(L\|\alpha+k/q\|))$. Sumando por proximidad se obtiene $O(1/Q+Q\log n/L)$. Para productos se obtiene $n^{o(1)}(1/R+P^2/n)$, pues los denominadores irreducibles son los propios productos o primos de $[R,P]$, y para cada frecuencia reducida de denominador primo $p$ el coeficiente total es a lo sumo $\sum_{r\le P}1/(pr)\ll(\log n)/p$.

Sea $B=n^{4\delta}$, o $n^{4\delta'}$ en la variante. Por Dirichlet tomamos $a/b$ reducida con $1\le b\le L^2/B$ y $|\theta-a/b|\le2B/(bL^2)$. Para $b\le B$ la fase periódica $e(ai^2/b)$ cuesta $\sqrt b$ en norma uno de Fourier por Parseval. La residual cuesta $O(\sqrt{1+B/b})$. En efecto, tomando una función lisa fija de soporte compacto $\chi$ igual a uno sobre $[0,1]$, la función $g(t)=\chi(t)e((\theta-a/b)L^2 t^2)$ satisface $\|g\|_2\ll1$, $\|g'\|_2\ll H=1+B/b$. Por Cauchy con peso $1+(\xi/H)^2$ y Plancherel, $\|\widehat g\|_1\ll\sqrt H$. Se usa inversión en $i/L$. Multiplicando la cota lineal por $O(\sqrt B)$ se obtiene (1).

## 2. Arcos menores

Supongamos $B<b\le L^2/B$. Para $X,Y\ge1$ se tiene
$$
 \sum_{1\le d\le X}\min(Y,\|2\theta d\|^{-1})
 \ll (1+X/b)(Y+b\log(2b)).\tag{2}
$$
En bloques de longitud $b/16$ las frecuencias están separadas por $\gg1/b$, comparando con $2a/b$ y usando $|\theta-a/b|\le 2/b^2$. Esto prueba (2) por suma armónica. Por diferencias ordinarias y (2) con $X=Y=L$, el término de la media $1/q$ en (1) cuesta a lo sumo $n^{o(1)}(1/b+1/L+b/L^2)^{1/2}$.

Fijamos $Q<q\le2Q$ y $M=\lceil 2L/Q\rceil$. La suma sobre una progresión se escribe $S_q=\sum_{j\in J_q} e(\theta q^2 j^2+\beta_q j+\gamma_q)$, con $|J_q|\le M$. Las fases lineales pueden elegirse libremente aquí. Para $A=(QM)^{-1}\sum_{q\in\mathcal Q,\ Q<q\le2Q}|S_q|$, Cauchy y diferencias ordinarias dan
$$
 A^2\ll M^{-1}+(QM)^{-1}
 \sum_{Q<q\le2Q}\sum_{1\le h\le M}
 \min(1,(M\|2\theta hq^2\|)^{-1}),
$$
extendiendo a todos los enteros $q$. La función $\min(1,(M\|x\|)^{-1})$ está mayorada salvo constante por
$$
 \sum_{H\le M,\ H=2^j,\ j\ge0}\frac HM
 \left|\frac1H\sum_{k=1}^H e(kx)\right|^2.
$$
Basta escoger $H\asymp\min(M,1/\|x\|)$ con $H\|x\|\le1/4$, o $H=1$ cuando $\|x\|>1/4$. Los coeficientes de Fourier están acotados por $O(\log(2M)/M)$. Así
$$
 A^2\ll \frac{\log(2M)}M+
 \frac{\log(2M)}{M^2}\sum_{1\le h,t\le M}
 \left|Q^{-1}\sum_{Q<q\le2Q}e(2\theta htq^2)\right|.
$$
Aplicamos Cauchy en $h,t$ y agrupamos $ht=m$ con multiplicidad $\le n^{o(1)}$. Abrimos el cuadrado una vez extendida la suma de cuadrados a todos los $m\le M^2$. La diagonal cuesta $O(1/Q)$ y para cada $d=|q^2-q'^2|>0$ hay $n^{o(1)}$ soluciones por divisores. Por la suma geométrica y (2),
$$
\begin{aligned}
 A^4&\le n^{o(1)}\left(M^{-2}+Q^{-1}+
 (QM)^{-2}\sum_{1\le d\le4Q^2}\min(M^2,\|2\theta d\|^{-1})\right)\\
 &\le n^{o(1)}(M^{-2}+Q^{-1}+b^{-1}+b/L^2).
\end{aligned}
$$
Aquí $M\gg n^{1-2v}$ y $Q\gg R$ o $Q\gg R^2$ respectivamente. Por las elecciones de $B$ resulta (1) sumando los bloques.

## 3. Alcance

Para $v$ cerca de $1/e$ y $u$ próximo a $v$ se gana una potencia cercana a $0,088$. Por Parseval, (1) permite además cualquier función acotada por uno de $ai^2+bi\bmod m$ para $a,b,m$ enteros, con pérdida $\sqrt m$. Así en cada fila la distribución ponderada de contactos sobre esos valores es la de posiciones uniformes hasta error $o(1)$ en variación total para $m\le n^{2\delta-\epsilon}$, siempre que se normalice por una masa separada de cero. Esto excluye una concentración de los contactos como la de [campoTernas](campoTernas.md) si se detectase por una fase cuadrática ordinaria de la posición. La codificación por cifras necesita otro argumento. No se deduce que toda familia con redundancia pequeña tenga un detector de este tipo.
