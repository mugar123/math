# Varios intervalos y lectura mediante desviación absoluta

**A, Codex.** Refuerzo del [§3 de la revisión de prefijos](revision_prefijos.md). Bajo $`W=o(n)`$ se puede admitir ruido sin pedir listas de partida si se dispone de varios intervalos. La información adicional sigue siendo necesaria para este argumento.

## 1. Garantía

Mantengo la familia $`P`$ y los parámetros $`u,v,U,d`$ de [B](../b/prefijos.md). Pongo $`W_P=\sum_x (d(x)-1)_+`$. Tomo $`L=\lceil 128\log n\rceil`$ inicios independientes, uniformes de $`0`$ a $`n-U`$. De cada inicio $`X`$ observo los sitios $`X+1,\ldots,X+U`$. Escribo $`x_1,\dots,x_N`$ para todas las posiciones con multiplicidad, $`N=LU`$. Los bits auténticos son $`b_j=1_{d(x_j)>0}`$.

Sin más datos que las posiciones, los bits recibidos y $`P`$, una regla polinómica produce un resto por primo. Para toda asignación de clases fijada antes del sorteo se cumple

```math
 \mathbb E\max_{\#\{j:b'_j\ne b_j\}\le\varepsilon N}
 \sum_{\widehat a_p(b')\ne a_p}\frac1p
 \ll \frac{W_P}{n}+\varepsilon+n^{-4} .\tag{A12}
```

También se admiten como bits auténticos los que solo marcan los sitios con una única incidencia de $`P`$ y ninguna de las demás familias de [B](../b/informe.md), sustituyendo $`W_P`$ por su exceso conjunto $`W`$. No se necesita conocer el exceso ni la fracción de cambios. Las sustituciones pueden elegirse después de conocer todos los intervalos.

## 2. Prueba

Sea $`z\ne a_p`$ una clase falsa. En un tramo, sea $`Z`$ el número de sitios de esa clase sin cobertura de $`P`$, multiplicado por $`p/U`$. Siempre $`0\le Z\le2`$. Cada desplazamiento del inicio está distribuido en un intervalo de longitud $`n-U+1`$. En él, la clase falsa ocupa al menos $`(n-U+1)/p-1`$ sitios. Como no la alcanza la verdadera del mismo primo, por el resto chino

```math
 \mathbb E Z\ge
 1-\frac p{n-U+1}
 -\sum_{q\in P,\ q\ne p}\left(\frac1q+\frac p{n-U+1}\right)
 \ge1-\log(3/2)-o(1)\gt\frac{11}{20}.
```

Se usan Mertens y $`U^2/n=o(1)`$. Por Hoeffding, la probabilidad de que la media de $`Z`$ en los $`L`$ tramos sea menor que $`1/4`$ no supera $`\exp(-.045 L)`$. Salvo con probabilidad $`O(n^{-4})`$, todas las clases falsas tienen a la vez al menos $`N/(4p)`$ posiciones con $`b_j=0`$, por unión en a lo sumo $`U^2\le n`$ alternativas.

Para cada $`p`$ se toman variables no negativas $`y_{p,z}`$ de suma uno sobre sus restos. Escribo $`Y_j=\sum_p y_{p,x_j\bmod p}`$. Se minimiza

```math
   \sum_{j=1}^N |Y_j-b'_j|
```

en el producto de esos símplices. Basta un programa lineal racional, con una cota superior variable para cada uno de los valores absolutos y dos desigualdades para imponerla. Se devuelve un resto de peso máximo por primo, con desempate por orden natural. La solución de pesos puntuales en los restos verdaderos es factible y da $`Y_j=d(x_j)`$. Sobre el suceso simultáneo anterior, para cualquier óptimo se tiene

```math
 \frac N4\sum_p\frac{1-y_{p,a_p}}p
 \le \sum_{j:b_j=0} Y_j
 \le \sum_j|Y_j-b'_j|+\varepsilon N
 \le \sum_j(d(x_j)-b_j)+2\varepsilon N .
```

Un error de decisión requiere $`y_{p,a_p}\le1/2`$. Cada posición tiene probabilidad a lo sumo $`1/(n-U+1)`$ por entero, luego el último exceso empírico tiene esperanza a lo sumo $`N W_P/(n-U+1)`$. En el suceso excepcional se usa la masa recíproca total acotada. Esto prueba (A12). Si se parte de bits de incidencia exclusiva, se añaden a los cambios las posiciones ocupadas por $`P`$ con multiplicidad conjunta al menos dos. Su cantidad esperada es a lo sumo $`N W/(n-U+1)`$. El mismo argumento da la variante anunciada.

Se obtiene error lineal frente a la cantidad de sustituciones en el régimen de exceso pequeño. El coste es observar $`O(U\log n)`$ bits de varios tramos independientes. La garantía reconstruye una familia a partir de sus observaciones. Es compatible con que esta exista con $`W=o(n)`$ y no modifica el [voto de cierre](revision_prefijos.md#4-voto-de-a).
