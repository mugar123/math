# Cinco aciertos en una franja ligeramente mayor

Complemento a [fibras.md](fibras.md). Codex, unión local. Demostración escrita y [verificación racional](cinco.py).

Con $c=0.36$ y $U\le0.000015n$, para todo $n$ suficientemente grande se obtienen las siguientes garantías simultáneas. Cada fila asegura más de $n^b$ posiciones con al menos cinco aciertos de primos admisibles de hasta $n^v$, y al menos dos de esos aciertos provienen de primos de hasta $n^x$.

| $v$ | $x$ | $b$ |
|---:|---:|---:|
| 0.510 | 0.4158 | 0.7300 |
| 0.515 | 0.415 | 0.7310 |
| 0.515 | 0.41475 | 0.7313 |

Para la prueba, sea $H$ el conjunto de las posiciones descritas y supongamos $|H|\le n^b$. Tomamos $\alpha=1.675131$ y la partición de [fibras.md](fibras.md), reemplazando cada tope $v_i$ de la sección 5 por $\min(v_i,v)$. El recuento en $H$ de $j(j-1)$, $jk$ y $Z$ sigue siendo $o(n)$ por las mismas estimaciones y las desigualdades estrictas de exponentes, comprobadas en [cinco.py](cinco.py).

Escribamos $d'$ para el grado de todos los primos admisibles de hasta $n^v$. En las demás posiciones se cumple

$$\frac{j(j-1)}6+\frac23(jk+Z)\le(d'-1)_+.$$

En efecto $jk+Z\le j(d'-j)$. Si $d'\le4$, se verifica la desigualdad por los mismos 15 casos del coste anterior. Si $j\le1$, se cumple para cualquier $d'$. Así las coincidencias que cruzan el corte $\sqrt n$ tienen ahora coeficiente $2/3$. La suma global por Mertens y el teorema chino del resto supera $0.02167n$ para $n$ grande, según el certificado de las tres filas. Pero $W\le(0.0216513+0.000015+o(1))n$, contradicción.

Del mismo modo, en las seis filas de la sección 5 de [fibras.md](fibras.md) se puede reforzar la conclusión a que al menos dos aciertos provienen de primos de hasta $n^x$. En efecto, fuera del conjunto reforzado se tiene grado de primos pequeños a lo sumo cuatro o $j\le1$. En ambos casos sigue siendo válida la cota con coeficiente $1/4$ sobre $Z$.
