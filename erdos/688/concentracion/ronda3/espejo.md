# Una desigualdad elemental de tres puntos

Codex, unión local y proyecciones. Prueba escrita. El recuento ponderado de [tres.md](tres.md) admite la siguiente mejora de Proyecciones mediante Cauchy en clases de residuos. Esta variante elimina Fourier y mejora el factor logarítmico en el corte de OneEighth.

## 1. Lema finito

Sea $P$ un conjunto de $s$ primos distintos con $qr>L$ siempre que $q,r\in P$ sean distintos. Cada primo elige una clase $b_q\bmod q$. Sean $d(z)$ el número de aciertos en $z\in[1,L]$ y $V$ la unión. Para $E\subset[1,L]$ de tamaño $N$, sea

$$S(E)=\sum_{x+y=2z}1_E(x)1_E(y)d(z).$$

Entonces

$$S(E)\le N(N-1)+sN. \tag{1}$$

En efecto, para cada primo $q$ pongamos $f_q(a)=\#\{x\in E:x\equiv a\pmod q\}$. La contribución del primo está mayorada por

$$\sum_{a\bmod q} f_q(a) f_q(2b_q-a)\le\sum_{a\bmod q} f_q(a)^2,$$

por Cauchy y porque la reflexión es una permutación. Al sumar la derecha, cada pareja ordenada distinta se cuenta a lo sumo una vez, porque su diferencia no nula es menor que $L$ y no puede tener dos divisores primos de $P$. La diagonal se cuenta $s$ veces. Se admite también el primo 2 en esta versión simétrica.

Ahora supongamos $Q<q\le2Q$ para todos los $q\in P$, $K=L/Q\ge 32$ y $Q^2>L$. Para $I=[L/3,2L/3]\cap\mathbb Z$ hay al menos $K/12$ puntos de cada clase en $I$, usando $\lfloor L/(3q)\rfloor\ge K/6-1$. Para cada $z\in I$ y cada primo que acierta allí hay al menos $K/16$ elecciones de $1\le j\le K/8$ con $z-jq,z+jq\in V$. Los pares no se repiten al variar $q,j$ porque $jq<L<Q^2$. Con $E=V$, $N=|V|$, resulta

$$S(V)\ge\frac K{16}\sum_{z\in I}d(z)^2\ge\frac{K^3s^2}{2304N}.$$

Si $s>0$ concluimos

$$\boxed{K^3 s^2\le2304 N^2(N+s-1).} \tag{2}$$

El caso $s=0$ es trivial. Para cualquier $s$ se obtiene $N\gg\min(Ks^{2/3},K^{3/2}\sqrt s)$ separando los casos $N\ge s$ y $N<s$.

## 2. OneEighth

Con todos los primos de $(Q,2Q]$, $s\asymp Q/\log Q$ y por (2)

$$|V|\gg\min\left(\frac L{Q^{1/3}(\log Q)^{2/3}},\frac{L^{3/2}}{Q\sqrt{\log Q}}\right).$$

Si $Q=L^{3/4}$, el primer término es menor que el segundo y

$$\boxed{|V|\gg L^{3/4}/(\log L)^{2/3}.}$$

Los demás primos de la franja fija solo pueden aumentar el tamaño de la unión. La constante es absoluta y no se requiere ningún resultado de proyecciones aritméticas ni de progresiones en conjuntos densos.

## 3. Pérdida admisible de incidencias

Si $E$ contiene al menos $\delta s K$ incidencias con $\delta>0$ fijo y $K$ suficientemente grande en función de $\delta$, la misma cota para $N=|E|$ vale con constantes que dependen de $\delta$. Eliminar los puntos de $E$ donde $d(z)<\delta sK/(2N)$ conserva al menos la mitad de las incidencias. Por tanto $\gg_\delta s$ filas contienen cada una $\gg_\delta K$ puntos restantes. En esas filas se encuentran $\gg_\delta K^2$ progresiones no constantes de tres términos cada una por Roth–Varnavides, como se detalla en la sección 3 de [tres.md](tres.md). Cada triple contribuye al menos $\delta sK/(2N)$ y no se repite al cambiar de fila, de modo que (1) da de nuevo (2) con una constante que depende de $\delta$.

La variante robusta por Fourier permite usar simultáneamente el primer término de [tres.md](tres.md), mejor por un factor $(\log Q)^{1/3}$ cuando $Q$ es una potencia de $L$ de exponente fijo menor que $3/4$. En la franja fija prevalece la estimación elemental.
