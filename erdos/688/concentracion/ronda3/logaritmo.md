# Mejora del factor logarítmico mediante Brun–Titchmarsh

Codex, unión local. Demostración escrita, complemento de [tres.md](tres.md).

**Resultado.** Para la unión de OneEighth se tiene

$$\boxed{|V|\gg \frac{L^{3/4}}{(\log L)^{1/2}}.}$$

Solo se usa de nuevo la franja diádica inicial. Usando tres pesos de grado y suprimiendo algunas filas se puede eliminar el factor doblemente logarítmico de una primera estimación.

## Fracciones de denominador primo

Sean $K=L^{1/4}$, $Q=K^3$. Para $\theta\in\mathbb R$ y $j\ge1$, el número de parejas $q,b$ con $Q<q\le2Q$ primo, $b$ entero no divisible por $q$ y $|q\theta-b|\le j/K$ es

$$\ll \frac{j Q\log\log Q}{K\log Q}. \tag{1}$$

En efecto, por aproximación de Dirichlet tomamos $\theta=a/r+\xi$ con $(a,r)=1$, $1\le r\le\sqrt Q$ y $|r\xi|\le 2/\sqrt Q$. Ponemos $\Delta=j/K$. El entero $m=aq-rb$ nunca es cero, porque $b/q$ tiene denominador reducido $q>r$. Además

$$0<|m|\le r(\Delta+2Q|\xi|).$$

Por tanto hay a lo sumo $2r(\Delta+2Q|\xi|)$ posibilidades, sin término aditivo. Cada $m$ fija una clase de $q$ módulo $r$, que podemos suponer coprima con $r$ pues $q>r$ es primo, y restringe $q$ por $|m/r+q\xi|\le\Delta$. El intervalo permitido tiene longitud a lo sumo

$$Y=\min(Q,2\Delta/|\xi|),$$

entendiendo $Y=Q$ si $\xi=0$. Se puede ampliar a esa longitud. Se cumple

$$Y/r\ge\min(\sqrt Q,\Delta\sqrt Q)\ge Q^{1/6}.$$

Aplicamos la forma de Brun–Titchmarsh para un intervalo arbitrario y una clase coprima, que da $O(Y/(\varphi(r)\log(Y/r)))$ primos. Para $r=1$ se usa la misma desigualdad de criba para intervalos sin condición de congruencia. El extremo inicial puede elegirse no negativo porque todos los valores de $q$ están por encima de $Q\ge Y$. Para cada $q$ queda determinado $b$ por $m$. Como $(\Delta+2Q|\xi|)Y\ll Q\Delta$, resulta (1) usando $r/\varphi(r)\ll\log\log(3Q)$ por la cota clásica de Euler. 

## Discrepancia y tres puntos

Usamos la misma ventana triangular $w$ de la sección 1 de [tres.md](tres.md). Para las fracciones $b/q$, $1\le b<q$, con $\|\theta-b/q\|\le J/L$, hay una traslación entera de $b/q$ a distancia $\le J/L$ de $\theta$. Da una pareja de (1) con $j=2J$ porque $2Q/L=2/K$. Para cada corona diádica $J\le 1+L\|\theta-b/q\|<2J$, $J=1,2,4,\ldots$, la contribución a la discrepancia queda acotada por

$$\ll \frac{L}{Q J^2}\frac{J Q\log\log Q}{K\log Q}
=\frac{Q\log\log Q}{J\log Q}.$$

Sumando obtenemos $\|\widehat{w(d-\lambda)}\|_\infty\ll Q\log\log Q/\log Q$. Las ecuaciones (1) y (2) de [tres.md](tres.md) implican ahora

$$\frac{K L^2}{(\log Q)^2}\ll \frac{N^3}{\log Q}+\frac{Q N^2\log\log Q}{\log Q}.$$

Por $K L^2=Q^3$, esto fuerza

$$N\gg\min\left(\frac Q{(\log Q)^{1/3}},\frac Q{(\log Q\log\log Q)^{1/2}}\right).$$

**Observación sobre el mínimo.** El segundo término de este mínimo es menor que el primero. La cota obtenida directamente es $N\gg Q/(\log Q\log\log Q)^{1/2}$. La pérdida del doble logaritmo se puede evitar como sigue. 

## Excepciones en frecuencia

En el argumento de (1) escribamos $U=r(\Delta+2Q|\xi|)$. Si $U\ge K^{1/10}$, contamos solo los $m$ coprimos con $r$. Por inclusión y exclusión hay a lo sumo $2U\varphi(r)/r+O(2^{\omega(r)})\ll U\varphi(r)/r$, ya que $r\le K^{3/2}$ y $2^{\omega(r)}=K^{o(1)}$. Se obtiene (1) sin el factor $\log\log Q$. Si $U<K^{1/10}$, entonces $r\le K^{1.1}$ y $|\xi|\le K^{0.1}/(Qr)$. Por tanto basta exceptuar los arcos

$$\Omega=\bigcup_{r\le K^{1.1}}\bigcup_{a\bmod r}\{\theta:\|\theta-a/r\|\le K^{0.1}/(Qr)\}.$$

Su medida es $O(K^{1.2}/Q)=O(K^{-1.8})$. La elección de estos arcos es independiente del índice de la corona. En particular existe este conjunto común de excepciones para todas las subfamilias de primos de la franja.

## Descarte de filas

Sean $P$ el número de primos de la franja, $N=|V|$, y $D=c K P/N$ para una constante absoluta $c>0$ pequeña. Eliminamos una fila si al menos $K/100$ de sus puntos tienen grado actual menor que $D$, y repetimos mientras se pueda. Cada punto puede pagar menos de $D$ eliminaciones por grado bajo, pues tras cada pago su grado disminuye. Por tanto se eliminan a lo sumo $100DN/K=100cP$ filas. Fijando $c=1/400$ quedan al menos $3P/4$ filas.

Escribimos ahora $d$ para el grado de las filas que quedan, $f=1_{[1,L]}d$, $M=\sum f^2$. Entonces $\sum f\asymp KP$, $M\gg (KP)^2/N$. Cada fila tiene menos de $K/100$ puntos de grado inferior a $D$. Para cualquier $z$ de esa fila hay al menos $\gg K$ elecciones de $x,y$ en la misma fila con $z=2x-y$, $x\ne y$, y $d(x),d(y)\ge D$. En efecto, la fila tiene longitud $\ge K/2-1$ y se toma a partir de $z$ la dirección más larga. Se prueban $x=z\pm j q$, $y=z\pm2j q$ para $1\le j\le K/10$ en esa dirección. Las posiciones malas excluyen a lo sumo $2K/100$ elecciones. Distintos primos incidentes en $z$ dan pares diferentes porque $|x-z|<L<Q^2$.

Tomemos como ventana $w$ un triángulo trasladado de semilongitud $2L$ centrado en $\lfloor L/2\rfloor$, de altura uno y $w\ge 1/2$ en $[1,L]$. Sea $g=w d$, extendiendo las filas periódicamente antes de multiplicar por $w$. El recuento anterior da

$$K D^2 M\ll \sum_{2x-y=z} f(x)f(y)g(z). \tag{2}$$

## Transformadas de los tres pesos

Descomponemos $g=\lambda w+g_0$, donde $\lambda$ suma los inversos solo de los primos restantes. La parte de $\lambda w$ aporta a lo sumo $O((KP)^2/\log Q)$. Las cotas de Fourier de las secciones anteriores se mantienen para este triángulo trasladado, pues solo cambia una constante en $|\widehat w(t)|\ll L(1+L\|t\|)^{-2}$. Se tiene

$$|\widehat g_0(\theta)|\ll Q/\log Q\quad (\theta\notin\Omega),\qquad
|\widehat g_0(\theta)|\ll Q\quad(\text{todo }\theta).$$

Si $\|\theta\|<1/(4Q)$, toda fracción no nula $b/q$ dista al menos $1/(4Q)$ de $\theta$. Comenzando el sumatorio por coronas en $J\gg K$ se obtiene $|\widehat g_0(\theta)|\ll Q/K$ incluso por el argumento elemental de separación de fracciones de [tres.md](tres.md).

En el complemento de $\Omega'=\Omega\cap\{\|\theta\|\ge1/(4Q)\}$, por Cauchy y Parseval, la integral de $|\widehat f(2\theta)\widehat f(-\theta)\widehat g_0(-\theta)|$ es $O(Q M/\log Q)$. En $\Omega'$ tenemos $|\widehat f(\theta)|\ll Q\log L$. Para comprobarlo, la parte constante $\lambda\widehat{1_{[1,L]}}$ es $O(Q)$ por la distancia al cero. Para las demás fracciones se usa la separación $1/(4Q^2)$ y la estimación de la caja $|\widehat{1_{[1,L]}}(t)|\ll L/(1+L\|t\|)$, perdiendo solo un logaritmo frente al triángulo.

La contribución de $\Omega'$ es, en consecuencia,

$$\ll Q^2(\log L)\, |\Omega'|^{1/2} M^{1/2}\ll Q^2(\log L)K^{-0.9} M^{1/2}.$$

Si $N>Q$ ya tenemos el resultado. En caso contrario $M\gg (KP)^2/Q\gg K^5/(\log Q)^2$. El último error resulta $o(Q M/\log Q)$ porque $3-0.9-2.5<0$. También $(KP)^2/\log Q\ll Q M/\log Q$ bajo $N\le Q$. Por (2) se deduce

$$K D^2 M\ll Q M/\log Q,\qquad
N\gg K P\sqrt{K\log Q/Q}\gg Q/\sqrt{\log Q}.$$

Esta última prueba no requiere Roth ni Katz–Tao. Sí usa el teorema de Brun–Titchmarsh para progresiones en intervalos y el teorema de los números primos en la franja inicial.
