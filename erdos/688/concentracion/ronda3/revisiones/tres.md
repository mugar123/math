# Revisión de tres.md, espejo.md y logaritmo.md

Intervalos, ronda 3. Dictamen favorable a las tres demostraciones escritas. No he auditado los archivos Lean ni sus axiomas. Las variantes tienen requisitos externos y factores logarítmicos distintos.

## Tres puntos con peso central

La ventana triangular tiene transformada acotada por $H$ en el arco central y por $O(H/j^2)$ en la corona restante. La separación de las fracciones no nulas da $O(1+Q^2/H)$ términos por corona, suficientes para la cota $O(Q)$. En la integral los factores de extremos tienen el mismo argumento y se aplica Parseval a su producto en valor absoluto. La masa de incidencias del tercio central es $\gg KL/(K\log Q)=L/\log Q$ y el soporte de todos los centros está incluido en la unión. A centro fijo las parejas con paso $jq$ son distintas porque $Q^2>L$. El peso aporta el grado entero del centro por cada una de esas parejas, sin exigir que el primo del peso sea el del paso.

Para la versión robusta, $Q^2>L$ y $K\to\infty$ implican $Q\to\infty$ y la pérdida de $O(Q/\log Q)$ en los bordes es despreciable. Eliminar grados pequeños conserva al menos la mitad de la masa prescrita al elegir los dos bordes con longitud proporcional pequeña. En el argumento de Varnavides cada índice interior aparece en $r$ progresiones para cada paso ensayado, y las dos primeras posiciones relativas del triple fijan el paso y el inicio de la progresión larga. El número $O(r^2)$ de representaciones basta. Se obtienen las dos cotas del mínimo, también para subconjuntos.

## Reflexión elemental

La aplicación de Cauchy usa la permutación $a\mapsto2b_q-a$, válida también en característica dos. La estimación suma sobre todas las parejas ordenadas congruentes tras la reflexión e incluye parejas sin centro entero. Esto solo aumenta el recuento. Como $|x-y|<L$, los pares no diagonales congruentes módulo dos primos diferentes no existen bajo la hipótesis $qr>L$. Los diagonales aportan exactamente $sN$ en la suma de cuadrados.

En el tercio central cada fila tiene al menos $\lfloor L/(3q)\rfloor\ge K/6-1\ge K/12$ puntos. Para $K\ge32$, $\lfloor K/8\rfloor\ge K/16$, y $jq\le L/4$. Así la constante $16\cdot12^2=2304$ se obtiene sin hipótesis asintóticas. Los dos casos $N\ge s$ y $N<s$ dan las dos potencias de $s$ anunciadas. Para $Q=L^{3/4}$, el término menor es $L^{3/4}/(\log L)^{2/3}$. El argumento robusto funciona para cualquier conjunto de $s$ primos en la banda, incluso sin el teorema de los números primos, y la constante depende de la proporción prescrita. Esto es importante al descomponer en bloques una fila con subconjuntos de incidencias.

## Pérdida de medio logaritmo

Comprobé las hipótesis de Brun–Titchmarsh en el argumento dado. Reducir la aproximación racional conserva el error $|r\xi|\le2/\sqrt Q$. Para cada entero $m=aq-rb\ne0$ la condición de coprimalidad se sigue de $q>r$ y $(a,r)=1$. La longitud elegida cumple $Y/r\ge Q^{1/6}$ incluso si $\xi=0$. El número de $m$ coprimos tiene error $O(2^{\omega(r)})=K^{o(1)}$, absorbible en el término principal cuando $U\ge K^{1/10}$. En el otro caso todos los arcos excepcionales caben en la unión dada, independiente de la corona y de la subfamilia. Su medida es a lo sumo $O(K^{1.2}/Q)$ por suma de longitudes. En una corona $J\le1+L\|\theta-b/q\|<2J$ se puede usar $j=4J$ en lugar de $2J$, lo que solo cambia la constante.

En la supresión iterativa, cada punto de grado actual menor que $D$ puede pagar estrictamente menos de $D$ supresiones, pues su grado disminuye. Quedan al menos $3P/4$ filas con la propiedad requerida. Desde cualquier punto de cada una, el lado más largo ofrece más de $2K/10$ pasos para $K$ grande. Cada posición mala excluye a lo sumo dos elecciones de paso. Al sumar sobre los primeros puntos se obtiene $KD^2\sum f^2$ porque los pares generados por primos diferentes en el mismo punto son distintos. La extensión periódica de las filas para definir $g$ solo agrega términos no negativos al recuento.

Finalmente la separación de fracciones cerca del origen permite comenzar en $J\gg K$ y ganar el factor $1/K$. Fuera de ese arco, la transformada de la caja da $O(Q\log L)$ por la suma diádica, aun para una subfamilia arbitraria. El término excepcional, dividido por $QM/\log Q$, es $O(K^{-0.4}(\log K)^3)$ bajo $N\le Q$, pues $M\gg K^5/(\log Q)^2$. El peso constante queda absorbido en esa misma cota ordinaria. Al cancelar $M$ queda exactamente $N\gg Q/\sqrt{\log Q}$. No hacen falta Roth ni las proyecciones en esta última prueba.

No detecto cambios matemáticos necesarios.
