# Uniones de progresiones enteras para diferencias prescritas

Corolario del segundo momento del lado alto. Sea $F_K(D)$ el menor cardinal de un conjunto de enteros que contenga una progresión aritmética de $K$ términos para cada diferencia $1\le d\le D$, con primer término arbitrario. Es la función de [Green–Ruzsa, arXiv:1712.02108v1, Conjecture 1, p. 2](https://arxiv.org/abs/1712.02108v1). Hay una constante absoluta $C$ tal que, para $K,D\ge 2$,
$$
 F_K(D)\gg \frac{\min(DK,D^{1/2}K^{3/2})}{\log^C(2D)}.
$$
Basta incluso que un conjunto $A$ contenga al menos $\rho K$ términos de una progresión de largo $K$ para cada primo de algún subconjunto $S\subset(D/2,D]$ de tamaño $\ge\eta D/\log(2D)$, si $\rho K\ge2$ y $\eta,\rho>0$ son fijos. En esa versión la constante implícita puede depender de ambos parámetros.

## Prueba

Reducimos $A$ al intervalo $[1,n]$ módulo $n=4DK$. Cada progresión se corta a lo sumo en dos trozos, pues su diámetro es menor que $n$. El trozo más poblado contiene al menos $\rho K/2$ puntos de la imagen $A'$, en una clase módulo $p$. Escribimos $d$ para el grado de las clases así elegidas, $s=|S|$, $Q=D/2$. Entonces $\sum_{A'}d\ge s\rho K/2$. Si $K\ge D/16$, por el resto chino
$$
\sum_{m=1}^n d(m)^2\ll sK+s^2(1+n/D^2)\ll sK.
$$
Cauchy da $|A|\gg_\rho sK$.

Si $K<D/16$, tenemos $Q>\sqrt n$. La cota (1) de [presionalta.md](presionalta.md) sigue siendo válida hasta $Q\le n$. En efecto, el único cambio potencial es que el grado $R=\lceil n/(B\sqrt{\log n})\rceil$ puede crecer más lentamente que una potencia de $n$. Todavía satisface $R\gg\sqrt{\log n}$ por $B\le s\ll Q/\log n$. En [pendientes (2)](../ronda5/pendientes.md), al multiplicar por $2(R+1)/N^2$, la pérdida de $\log(N!)$ es $O(\log R/R)$, y en el término de altura el error relativo es $O(1/R)$. Basta $R\to\infty$ en todo el argumento. Las demás condiciones $R\gg \lceil n/Q\rceil\sqrt{\log n}$, $R\le\sqrt n$ y $s/n=o(1)$ se conservan.

La suma de los grados mayores que $\sqrt n$ es $\le s/(1-s/n)$ por el argumento de pares de posiciones. Para $\rho K\ge6$ queda $\sum_{A',\,d\le\sqrt n}d\gg s\rho K$. Cauchy y (1) dan
$$
 |A|\gg_\rho\frac{s^2K^2}{Q\sqrt n\log^{O(1)} n}
 \gg_{\eta,\rho}D^{1/2}K^{3/2}\log^{-O(1)}(2D).
$$
Para $2\le\rho K<6$ tomamos dos puntos de $A$ por cada primo antes de reducir. Su diferencia positiva está entre $p$ y $Kp$. Para $D$ suficientemente grande en función de $\rho$, cada diferencia de ese tamaño es divisible por a lo sumo un primo de $(D/2,D]$. Luego $|A|^2\ge s$. Los valores acotados de $D$ se cubren directamente por $|A|\ge \rho K$. Finalmente, para $F_K(D)$ usamos todos los primos de la franja, por el teorema de los números primos.

## Alcance

Para $K=\lceil D^{1/4}\rceil$ resulta $F_K(D)\ge D^{7/8-o(1)}$. La estimación general de Gilboa y Pinchasi, *On the union of arithmetic progressions*, SIAM J. Discrete Math. 28 (2014), 1062–1073, Prop. 4.1, en la forma citada en [arXiv:2608.23502v2, §3.5, p. 10](https://arxiv.org/abs/2608.23502v2), da $D^{3/4-o(1)}$ en ese ejemplo y se aplica a cualesquiera $D$ diferencias distintas. Aquí es crucial contar con muchas diferencias primas en la escala indicada. No se obtiene el mismo resultado para diferencias arbitrarias. Tampoco se llega a la conjetura de Green–Ruzsa con $K$ fijo, ni a una cota lineal en $DK$ para $K=D^\theta$, $0<\theta<1$.
