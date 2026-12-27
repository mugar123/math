# Extensión a tres bajos y tres altos

Complemento de [combinado](combinado.md) y [r6_tres_altos](../ronda6/r6_tres_altos.md), con [certificado racional](certificado_tres.py). Sea $c=9/25$, $U\le u_0 n$ y téngase una clase por primo. Hay más de $n^\gamma$ posiciones con al menos ocho aciertos entre primos bajos de exponentes $(c,z-b]$ y altos de exponentes $(b,z-c]$, al menos tres de cada lado y con un $K_{3,4}$ o $K_{4,3}$ de cruces de producto $\le n^z$. Aquí $z=(1-\gamma)/(1-\beta)$ con $\beta=0,5969682832$.

| $b$ | $\gamma$ para $u_0=0$ | $\gamma$ para $u_0=0,00002$ |
|---|---:|---:|
| $0,5$ | 0,59775465 | 0,59772635 |
| $0,5005$ | 0,59752495 | 0,59749663 |

En ambos casos $z<0,999$, $z-b<0,4985$ y $z-c<0,639$. La segunda fila conserva las restricciones de la sexta ronda y mejora su cota de posiciones.

En efecto el verificador comprueba
$$
 \int_c^{z-b}\log((z-x)/b)\,\frac{dx}{x}>2(\log(1/c)-1+u_0)+10^{-10}.
$$
Sea $A$ la cuenta puntual de tales cruces. Por el resto chino y Mertens hay margen lineal positivo en $\sum(A-2(t-1)_+)$, con $t$ el grado total. Por la estimación de proyecciones de [RESULTADOS §2](../ronda2/RESULTADOS.md), $\sum_E A=o(n)$ para cualquier $|E|\le n^\gamma$, aplicando primero el teorema con producto $\le n^{z-\epsilon}$ y acotando el resto por su masa global para luego hacer $\epsilon\to0$. Así debe haber más de $n^\gamma$ posiciones de presión positiva. Como en r6_tres_altos, si hay $j$ bajos y $k$ altos, la desigualdad $jk\ge A>2(j+k-1)$ obliga a $j,k\ge3$ y $j+k\ge8$. Ordenando las vecindades decrecientes, en ausencia de ambos grafos completos se tendría $A\le 2k+3+2(j-3)<2(j+k-1)$. Esto prueba la conclusión.
