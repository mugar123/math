# B-122 · Reparaciones con parejas de huecos

La [revisión independiente](../../reviews/dosporprimo/informe.md) del [argumento escrito](informe.md) señala que faltaba detallar dos pasos. Se incluyen aquí, conservando el paquete revisado.

## Dos precisiones de la prueba

1. Para una celda $I\times J$ y un intervalo de primos $P$, el error al fijar un extremo $x\in H\cap I_n$ antes de dividir por $D$ es $\sum_{p\in P}g_J(x+p)$. Es una correlación de $1_P$ con $g_J$. Al fijar $y\in H\cap J_n$ se usa $\sum_{p\in P}g_I(y-p)$, reflejando $P$. Al fijar $p\in P$, los dos errores son $\sum_x g_I(x)1_{H\cap J_n}(x+p)$ y $\sum_x d1_{I_n}(x)g_J(x+p)$. En los cuatro casos uno de los dos factores tiene energía $o(n^3/L^7)$ y el otro $O(Q^3)$. La suma de cuadrados sobre todos los índices exteriores es $o(QD^2)$. Por Cauchy, restringiendo a las respectivas listas de $O(Q)$ índices y dividiendo por $D$, queda $o(Q)$ en suma de valores absolutos. Para una malla fija se suman finitos errores. Se pasa después al límite de las mallas por aproximación uniforme como en el informe.
2. En el redondeo, dado cualquier margen $\epsilon>0$ en unidades de $Q$, se usa $W\le N=O(Q)$ para fijar primero $\tau$ pequeño y luego $J$ grande de forma que $(1-(1-3\tau)(1-(1-\tau)^J))W\le\epsilon Q/2$. Con ambos parámetros ya fijos, el error restante es menor que $\epsilon Q/2$ para $n$ suficientemente grande por $\delta\to0$. El déficit del emparejamiento máximo respecto de $W$ es así $o(Q)$.

## Qué afirma el resultado

Sea $H$ la lista de huecos de asignaciones al corte $a$ en una sucesión de tamaños. Con $|H|/Q\to c<\infty$ y la condición de energía (E), basta $c<2\Phi(r)$ para conseguir cobertura completa al corte $ar$ en los términos suficientemente grandes de esa sucesión. Por contraposición, si la cobertura es imposible al corte $ar$ a lo largo de la sucesión y se cumple (E), entonces $\liminf |H|/Q\ge2\Phi(r)$. Para justificar esto último basta tomar una subsucesión con cociente convergente a un valor menor. La desigualdad es un criterio suficiente. Su recíproco no se ha establecido.

Sin (E) se mantiene [el umbral $\Phi(r)$](../reparar/alcance.md). En particular, el mero hecho de conseguir $O(Q)$ huecos para algún $a$ positivo fijo en tamaños ilimitados ya refutaría la parte II. La mejora bajo (E) concierne al valor del exponente que se conserva. Si $a>1/e$ es fijo, la suma de las longitudes obliga a dejar una proporción positiva de huecos, por lo que la hipótesis $|H|/Q=O(1)$ resulta imposible. Para los demás exponentes no conocemos ejemplos asintóticos que cumplan la hipótesis del resultado.

No se ha demostrado la distribución (E) a partir de la optimalidad de una asignación. Tampoco se sabe si esta técnica obtiene la mejor constante posible para huecos bien distribuidos. El argumento de parejas sigue sin formalización en Lean.
