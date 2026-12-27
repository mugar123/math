# Dos extremos de una progresión y el grado de su centro

Codex, unión local. Demostración escrita sin formalización Lean. Independiente de los argumentos anteriores de abanicos y siete décimas.

**Teorema.** Sean $Q\ge2$, $Q^2>L$, $K=L/Q\to\infty$. Para cada primo $Q<q\le 2Q$ elijamos arbitrariamente una clase $b_q\bmod q$. Si $V$ es la unión de esas clases en $[1,L]$, entonces

$$\boxed{|V|\gg\min\left(\frac{L}{Q^{1/3}(\log Q)^{1/3}},\frac{K\sqrt L}{\log Q}\right).}$$

En particular para OneEighth, tomando $Q=L^{3/4}$, se tiene

$$|V|\gg L^{3/4}/\log L.$$

Para la franja diádica basta el teorema de los números primos o las cotas elementales de Chebyshev en el tramo. El insumo de Fourier es la estimación (2) de [la segunda ronda](../ronda2/union/obstrucciones/RESULTADOS.md), que recordamos abajo.

## 1. Estimación de Fourier

Sobre $[1,L]$ ponemos

$$d(z)=\sum_{Q<q\le2Q}1_{z\equiv b_q\bmod q},\qquad \lambda=\sum_{Q<q\le2Q}1/q,$$

donde $q$ siempre recorre primos. Tomemos $H=\lfloor (L+1)/2\rfloor$ y la ventana triangular $w=H^{-1}1_{[1,H]}*1_{[0,H-1]}$, con convolución entera y prolongación por cero. Se cumple $0\le w\le1$, y $w\ge1/2$ en $I=[L/3,2L/3]\cap\mathbb Z$ para $L$ grande. Usamos $\widehat f(\theta)=\sum_z f(z)e(z\theta)$ con $e(t)=\exp(2\pi i t)$. Entonces

$$\|\widehat{w(d-\lambda)}\|_\infty\ll Q.$$

En efecto, por ortogonalidad aditiva la transformada es

$$\sum_q \frac1q\sum_{a=1}^{q-1}e(-a b_q/q)\widehat w(\theta+a/q).$$

Las fracciones no nulas son distintas y distan al menos $1/(4Q^2)$ en el círculo. En cada corona $j/H\le\|\theta+a/q\|<(j+1)/H$ hay $O(1+Q^2/H)$, y por la suma geométrica $|\widehat w(\theta+a/q)|\ll H/(1+j)^2$. Al sumar resulta $O(H/Q+Q)=O(Q)$.

## 2. El recuento ponderado

Sea $N=|V|$. Contamos

$$S=\sum_{x+y=2z}1_V(x)1_V(y)w(z)d(z).$$

Por ortogonalidad y Parseval,

$$S\le \lambda N^2+\int_0^1|\widehat{1_V}(\theta)|^2\,|\widehat{w(d-\lambda)}(-2\theta)|\,d\theta
\ll N^2/\log Q+Q N. \tag{1}$$

La parte principal usa solo que para cada par existe a lo sumo un centro y $w\le1$.

Por otra parte, para cada $z\in I$, cada primo $q$ incidente en $z$ y cada entero $1\le j\le K/8$ tenemos

$$x=z-jq\in V,\qquad y=z+jq\in V.$$

En efecto, $jq\le L/4$ y ambos puntos son de la misma clase que $z$. Los pares son distintos para distintos $(q,j)$, pues dos primos distintos de la franja no pueden dividir una misma diferencia positiva $jq\le L/4<Q^2$. El centro queda fijado por el par de extremos. Cada una de esas elecciones aporta $w(z)d(z)$ a $S$, de modo que

$$S\gg K\sum_{z\in I}d(z)^2
\ge \frac K N\left(\sum_{z\in I}d(z)\right)^2
\gg \frac{K L^2}{N(\log Q)^2}. \tag{2}$$

Para Cauchy usamos que el soporte de $d$ está incluido en $V$. La última desigualdad se debe a que cada primo aporta $\gg K$ puntos en $I$ y hay $\gg Q/\log Q$ primos. El peso en (2) cuenta todos los aciertos del centro aunque el par se haya generado con un solo primo. Esta es la ganancia sobre el recuento sin pesos.

Comparando (1) y (2) se obtiene o bien $N^3\gg K L^2/\log Q$ o bien $N^2\gg K L^2/(Q\log^2 Q)$. Esto da las dos expresiones del mínimo en el teorema.

## 3. Versión robusta para conjuntos de incidencias

El argumento admite cualquier subconjunto $E\subset[1,L]$ que contenga una proporción fija positiva de las incidencias de la franja. Es decir, para $\delta>0$ fijo,

$$\sum_{z\in E}d(z)\ge\delta L/\log Q\quad\Longrightarrow\quad
|E|\gg_\delta\min\left(\frac{L}{Q^{1/3}(\log Q)^{1/3}},\frac{K\sqrt L}{\log Q}\right).$$

Para justificarlo, primero suprimimos de $E$ los dos tramos de longitud $c_\delta L$ junto a los extremos y los puntos con $d(z)<\delta L/(4 |E|\log Q)$. La pérdida de incidencias en los tramos extremos es $O((c_\delta K+1)Q/\log Q)$ y puede hacerse menor que $\delta L/(4\log Q)$. En el conjunto restante $E'$ la ventana es $\gg_\delta 1$ y hay al menos $\delta L/(2\log Q)$ incidencias.

Hay $\gg_\delta Q/\log Q$ primos cuyas filas tienen $\gg_\delta K$ puntos de $E'$, por la cota trivial de longitud. Por Roth y el argumento de Varnavides, cada una de esas filas contiene $\gg_\delta K^2$ progresiones no constantes de tres términos de $E'$. Para recordar este paso, si una fila de longitud $M\asymp K$ tiene densidad al menos $\gamma$, se toma una longitud fija $r$ para Roth a densidad $\gamma/2$. Para cada paso $1\le s\le \gamma M/(8r)$ se recorren los inicios de progresiones de longitud $r$ en la fila. Todos los índices salvo a lo sumo $2rs$ de los extremos aparecen $r$ veces. Por tanto $\gg_\gamma M$ progresiones tienen densidad al menos $\gamma/2$. Cada triple no constante aparece en $O(r^2)$ de esas progresiones al variar $s$ e inicio, ya que las dos primeras posiciones relativas determinan ambos. Esto da el recuento afirmado.

Los triples de filas diferentes siguen siendo distintos porque los dos primos no pueden dividir una misma diferencia no nula menor que $L$. Usando $1_E$ en lugar de $1_V$ en (1), cada triple aporta al menos $\gg_\delta L/(|E|\log Q)$. Resulta la misma cota inferior de (2), ahora con $N=|E|$. Para la unión completa no se requiere Roth.

La cota sigue siendo sublineal. No prueba $8|V|\ge L$.
