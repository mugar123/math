# Rango de Hankel y aproximación con entradas acotadas

Deducimos de [cubico](cubico.md) una condición que admite cualquier matriz de rango bajo como aproximante. En particular se permiten ondas en frecuencias reales arbitrarias, sin separación ni limitación de sus coeficientes o su condicionamiento.

Tomemos $u,v,S,s,w,D,F,f,b$ y $T$ como en aquella nota. Para $N=\lfloor n/2\rfloor$ y una función $a$ en $[1,n]$ escribimos
$$
 \mathcal H(a)=(a(i+j))_{1\le i,j\le N}.
$$
Usamos el producto interno matricial $\langle A,B\rangle_N=N^{-2}\sum_{i,j}A_{ij}\overline{B_{ij}}$, la norma de Frobenius normalizada $\|A\|_{2,N}$ y el máximo de los módulos de las entradas $\|A\|_{\max}$.

Para cualquier matriz compleja $G$ de rango $1\le m\le N$ se cumple
$$
 \boxed{|\langle\mathcal H(f),G\rangle_N|
 \ll\sqrt w\,\|G\|_{\max}
 +\left(n^{-\tau}+\sqrt{D\frac mn\log\frac{en}m}\right)\|G\|_{2,N}.}\tag{1}
$$
También se cumple sustituyendo $f$ por $F$ o por $b$.

En efecto, la matriz de tamaño $n$ con entradas $T(i+j\bmod n)$ tiene valores singulares $n|\widehat T(k)|$, porque al reflejar los índices de las columnas es una convolución cíclica. Extendamos $G$ por cero al cuadrado de lado $n$, sin variar su rango. Si $U$ es la proyección ortogonal sobre su espacio de columnas, podemos proyectar la matriz de $T$ por $U$ antes de tomar el producto interno. El cuadrado de la norma de Frobenius sin normalizar de esta proyección no excede $n^2$ veces la suma de los $m$ mayores $|\widehat T(k)|^2$. Basta diagonalizar el producto de la matriz por su adjunta y observar que los coeficientes de la traza contra $U$ están en $[0,1]$ y suman $m$. Por [cubico (6)](cubico.md), Cauchy y $n/N=O(1)$ queda la segunda parte de la cota. Para el resto,
$$
 N^{-2}\sum_{i,j}|T(i+j)+s f(i+j)|\le(n/N)\|T+sf\|_1\ll\sqrt w .
$$
Como $s\gg1$ esto prueba (1). Las otras dos versiones se deducen de $\|F-f\|_2\ll R^{-1/2}$ y $\|b-f\|_1\le\|b-f\|_2\ll\sqrt w$.

Si $w=o(1)$, la matriz trivaluada $\mathcal H(b)$ tiene norma cuadrática normalizada al cuadrado $s+o(1)$. Para verlo, $d-b^2$ tiene norma uno $\le2w$, mientras la media matricial de $d(i+j)$ vale $s+O(P/N)$ contando por clase en cada fila. Por otra parte
$$
 \|\mathcal H(f)-\mathcal H(b)\|_{2,N}\ll\sqrt w,\qquad
 \operatorname{rank}\mathcal H(f)\le\sum_{p\in S}p\ll P^2/\log n.
$$
La última cota viene de las expansiones exactas en las frecuencias $k/p$. La matriz aproximante es entera. Sin embargo toda matriz de entradas uniformemente acotadas con correlación de módulo separada de cero con $\mathcal H(b)$ debe tener rango
$$
 \gg n^{(3-3v)/2}(\log n)^{3/2}.
$$
Esto incluye toda aproximación de error $o(1)$ en norma de Frobenius normalizada con esa acotación uniforme. Aplicado a $G_{ij}=\sum_{t=1}^m c_t e(\theta_t(i+j))$, también da el límite para frecuencias reales arbitrarias si las entradas están acotadas. Permite incluso matrices que no sean de Hankel.

La deducción da una diferencia necesaria entre dos problemas de aproximación en caso de redundancia sublineal. Por sí misma no proporciona un procedimiento para acotar las entradas de la aproximación entera sin aumentar apreciablemente el rango. El recorte entrada a entrada puede modificar el rango y no se usa como si lo preservara.
