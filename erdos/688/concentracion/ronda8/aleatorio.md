# Control aleatorio de los núcleos y del coste en redundancia

Las propiedades cualitativas de [cierre](cierre.md), incluida la reiteración sin límite, son compatibles con una asignación aleatoria de clases. Damos una constante explícita y señalamos qué parte del presupuesto de cobertura falta.

## 1. Probabilidad y comparación

Fijemos $1/3<c<v<1/2$ y un entero $r\ge8$. Para cada primo $n^c<p\le n$ se elige una clase uniforme e independiente. Sean $U$ la cantidad de huecos y $W=\sum_x (d(x)-1)_+$ la redundancia total para el grado conjunto $d$. Sea $S$ el conjunto de puntos con exactamente $r$ aciertos de exponentes en $(c,v]$ y ninguno fuera. Con probabilidad tendiendo a uno,
$$
 |S|/n=\pi_r+o(1),\qquad \pi_r=c\,\frac{\log^r(v/c)}{r!},
 \qquad U/n=c+o(1),\qquad W/n=\log(1/c)-1+c+o(1).
$$
En efecto, para cada punto la probabilidad de hueco es $\prod_p(1-1/p)=c+o(1)$ por Mertens. Para la de $S$ se multiplica esa cantidad por la función simétrica elemental de orden $r$ de los $1/(p-1)$ en la banda. Las repeticiones en la potencia cuestan $o(1)$ por la suma de cuadrados. Para cualquiera de los dos conteos, cambiar una clase afecta a lo sumo a $2\lceil n/p\rceil$ posiciones. La varianza es $O(\sum_p (n/p)^2)=o(n^2)$ por la martingala de revelación y ortogonalidad de incrementos. La identidad para $W$ se sigue de $W=\sum_x d(x)-n+U$ y Mertens.

Con $r=8,v=.48$ las cifras aproximadas son

| $c$ | $\pi_8$ | $28\pi_8$ | $W/n$ aleatorio | $W/n$ que exigiría cobertura |
|---|---:|---:|---:|---:|
| $.36$ | $4.189\cdot10^{-10}$ | $1.173\cdot10^{-8}$ | $.38165125$ | $.02165125$ |
| $1/e$ | $2.289\cdot10^{-10}$ | $6.409\cdot10^{-9}$ | $.36787944$ | $0$ |

La última columna admite el término $o(1)$, y en la primera fila la hipótesis $U\le n/50000$ permitiría sumar $0.00002$. Los puntos de $S$ contribuyen $(r-1)\pi_r+o(1)$ a $W/n$. Las cifras de incidencia de la tercera columna corresponden a parejas no ordenadas.

## 2. Poda por posiciones de grado fijo

Para cualquier $\lambda>0$ fija se puede retener $S'\subset S$ con $|S'|\ge |S|-\lambda n$, conservando **todas** las parejas en cada punto retenido y admitiendo cada transición entre dos parejas disjuntas en ese punto en una familia de [cierre](cierre.md). Todas las cuadrículas y todos los contactos de cada testigo están en $S'$. Se usan los parámetros de cierre con $Z=2v$ y $\theta<\beta(1-2v)$, y las constantes pueden depender de $r,\lambda,k$. Se obtienen así al menos cuatro parejas disjuntas por posición. La afirmación es determinista dado el conjunto $S$ con los grados especificados.

Se borra un punto si alguna de sus parejas carece de cuadrícula grande viva, con prioridad para esta regla, o si alguna de sus transiciones disjuntas no pertenece a ninguna familia admisible viva. Por la primera regla se borra a lo sumo $\lambda n/2$, eligiendo la densidad de bloques pequeña, pues al marcar en cada punto una pareja fallida se aplica el primer borrado de [cuadriculas](../ronda7/cuadriculas.md) a cada pareja. Al usar la segunda regla se anota una transición fallida y se guardan las dos cuadrículas grandes de sus extremos en el momento del borrado.

Si por la segunda regla se borrasen al menos $\lambda n/2$ puntos, esas transiciones tendrían masa al menos $\lambda n/(2\binom r2)$ en los pesos de cierre. No hay duplicación de transiciones. Los argumentos de cierre §§3–4 aplican a esta colección con los testigos guardados. La separación por grados es trivial y los límites superiores sobre el peso saliente y los regresos siguen valiendo al restringir las transiciones. Se obtiene una familia entera usando solo transiciones guardadas. En el primer borrado de un contacto de esa familia aún estaban vivos todos sus contactos y todos los puntos de los testigos guardados de los que proceden sus subcuadrículas. Esto contradice que la transición que se anotó allí fuese fallida. Así se cumple la cota prometida. El filtro final de esquinas menores también cuesta una fracción arbitrariamente pequeña de $n$ por el mismo recuento de bloques.

## 3. Qué falta en el límite crítico

Si $c_n\to1/e$ y $W=o(n)$, para cualquier $R$ fijo la masa de parejas en puntos de grado $\le R$ es $\le RW/2=o(n)$. En una banda fija bajo la raíz de masa recíproca $s>0$ la masa de parejas es $(s^2/2+o(1))n$ por CRT. Por tanto **casi toda** esa masa debe estar en grados crecientes. La existencia de núcleos de grado fijo con masa positiva, por pequeña que sea, no puede sustituir a esta exigencia. En particular la construcción aleatoria no modela la concentración que impone la casi cobertura.
