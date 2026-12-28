# B-339 · Cuántas copias garantizan densidad

En $[1,M]$ se elige una clase por primo $P<p\le M$, con $P=M^a$ y $1/2<a<1$. Sean $U$ la unión, $T$ un conjunto no vacío de enteros, $J$ la intersección de los intervalos trasladados y $L=M-\operatorname{diam}T$. Para $L/M$ acotado inferiormente por una constante positiva el [informe](informe.md) obtiene, de forma uniforme,

$$
 \frac{|J\cap (U+T)|}{L}\ge
 \frac{1}{1+\frac{2a}{2a-1}\frac{P^2}{L|T|}}-o(1).
$$

Para $M=N^3$ y $P=N^2$, se pueden tomar **cualesquiera $N$ traslaciones distintas de diámetro $o(N^3)$**. Juntas ocupan al menos $1/5-o(1)$ de la longitud. Bastan $\lceil 2N/3\rceil$ para $1/7-o(1)$. Si se eligen listas diferentes por primo, se obtiene la misma cota para $L=M$ tomando en cada primo al menos ese número de **restos distintos**. La prueba usa separación de frecuencias, una criba sobre los denominadores y un control separado de arcos próximos a racionales.

El [dictamen independiente](../../reviews/lectura_criba339/informe.md) es favorable como prueba escrita a (1)–(27) de la versión 2c9057490e57fc28293cf4a8132a782734b2fe09. Su §3.2 comprueba (4) por una segunda vía. El §4.3 refuta la extensión de (26) a listas diferentes en las que se permiten restos repetidos.

**Distancia al objetivo.** El resultado ya se obtiene con una franja fija $P<p\le HP$, $H>1$. Sin trasladar, la suma de los tamaños de las clases de esa franja es $O(M/\log M)$. [B-336](../umbral_filas/alcance.md) requiere una cota para una sola copia y permite usar todos los primos hasta $M$. Ni la cota para la unión original ni una mejora de $1/e$ están demostradas.
