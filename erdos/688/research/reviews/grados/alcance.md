# B-186 · Convertir un límite de ternas separadas en una pérdida

El [dictamen independiente de Opus](lectura.md) revisó las ampliaciones de [B-182 §6](../separadas/informe.md), de huella `27190f18b7273427c92b5d40536d23c3211ac6cc5fa3fc60815083aaa0792958`. Se aceptan (D), la versión de productos grandes, (E) en su alcance cualitativo y (F), con las precisiones siguientes. El orquestador cotejó las huellas y reprodujo el [control con racionales](../separadas/control.py). Las expresiones decimales intermedias del lector se entienden como aproximaciones.

Partimos de [B-176 (11)](../../packets/listas_intervalo/alcance.md). Mantenemos **todas** las restricciones del máximo de $J(C)$, incluidas las separaciones y los tamaños de las listas, y ponemos $s=\log(99/74)$, $P_2=s^2/2$, $\beta=n^{-757/3000}$. Si para cada tamaño grande podemos prefijar una familia de rotaciones tal que
$$
 \max_C J(C)\le (K+o(1))n\beta^3,
$$
entonces, para cada entero fijo $k\ge2$,
$$
 \liminf_n w_*\ \ge\ \frac{2((2k-1)P_2-3K)}{k(k+1)} .
$$
Aquí $w_*$ es la mínima pérdida en la banda libre, dividida por $n$. El paso usa el carácter entero del grado y elige $L=2k-1$ antes de pasar al límite. La misma familia, con el mismo $K$, se usa para todos los valores fijos de $L$.

| Recuento que se limita | Constante $K$ suficiente | Consecuencia condicional |
|---|---:|---|
| $J$ de (11) | $1/37$ | $\limsup \varepsilon_n<0{,}36$ |
| $J$ de (11) | $1/38$ | $\limsup \varepsilon_n<0{,}3599$ |
| $J_1$, registros con toda pareja de producto al menos $n^{0{,}75101}$ y usada una vez | $1/39$ | $\limsup \varepsilon_n<0{,}3599$ |

Las tres filas usan $k=3$. En la última se sustituye $K$ en la fórmula por $K+5b_0$ con $b_0<0{,}000217073$, como en §6.2. La condición solo se aplica a los productos que figuran en los registros. Para la variante (E) se admite una mejora estricta de $1/e$ para cualquier costo fijo $K$, con el ajuste por $\delta$ del §6.3. No se trasladan las cifras de la tabla a esa variante.

La afirmación (F) es diferente. Trata del tope para $Z$, en listas intervalo de densidad ideal $n^{-\sigma}$ con $0<\sigma\le 0{,}10$, sin las dos separaciones. Se admite su tabla con el descuento triangular y la cota racional de $s$ que usa el programa. La cifra $0{,}291$ redondeada por defecto no basta por sí sola para la tabla entera. El área de la región omitida usa la parte positiva de $4v-T$ incluso si es cero.

En particular el factor 37 no reemplaza al 49 en el enunciado sobre listas fijas de [B-171](../../packets/ofertas_fijas/alcance.md). Los objetos y los presupuestos son distintos. **Ninguno de los tres topes de esta tabla está demostrado.**
