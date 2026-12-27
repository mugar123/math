# B-295 · Qué descarta el modelo por planos

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_matriz/informe.md), se admite como prueba escrita la [versión corregida](corregido.md) en sus respectivos dominios. Se conserva la [versión inicial](informe.md) para el cotejo. Los [controles iniciales](verificar.py) y [de lectura](../../reviews/lectura_matriz/control.py) se han vuelto a ejecutar, incluidos sus casos negativos, en Python normal y con optimización. Solo el control de lectura distingue los errores de normalización que se detallan abajo.

## Interés para el problema

En el intervalo verdadero y con una clase por primo para exponentes entre $0{,}368$ y $0{,}369$, se construye una matriz de control cuyo segundo momento es escalar salvo un error que tiende a cero en norma de operador. Durante la aproximación se conserva el primo y el vector de restos en ese primo. La condición (5) indica qué correlación debería conseguir un aproximante acotado y de rango pequeño para forzar una bajada de $1/e$. No se dispone de tal aproximante. En la hipótesis de pérdida decreciente, (6) y (20) calculan el error óptimo hasta $o(1)$ en los casos de concentración indicados en el informe. El radio de (19) es dos.

**El §7 proporciona una prueba de los límites del método.** Para cualquier masa límite entre cero y uno se construye otra tabla con una única configuración fija y permutaciones de sus posiciones. Cada pareja cuenta el mismo número exacto de posiciones, cada terna como máximo una, y el exceso relativo tiende a cero. Se obtiene a la vez la condición de segundo momento (9) y la concentración $Ch\to\sigma^4$ para masa límite $\sigma$. En la comparación del revisor con grupos completos de la tabla reparada de [campoTernas](../../../concentracion/ronda8/campoTernas.md), el producto converge a $2\sigma^4$. La mejora del ejemplo muestra que no bastan esas condiciones ni siquiera junto con la concentración en el mínimo asintótico.

El modelo tiene un solo tamaño efectivo de etiqueta. No exige denominadores primos distintos ni que los encuentros de cada pareja se repitan con paso $pq$ en los enteros. También cumple (15) globalmente, pero en un plano dado hay a lo sumo $k$ etiquetas activas. La estimación por etiqueta del §6.2 sobre $s_{\omega,p}$ falla en el ejemplo. No se usa para la conclusión matricial del §7. La variante que mezcla planos tiene un alcance aparte. Esto no es una construcción para el #688 ni un avance numérico en la constante. No se ha llevado a Lean.

## Dos correcciones aplicadas

* En §6.1 el producto principal de un bloque de etiqueta es $s r_p$, porque $B'=T+sF$. Para el desarrollo del cuadrado de (18) se toma $a_p^*=s/(s^2+\delta C_p)\le1/s$. La cota (18) no cambia.
* En (20), con $H_p/h_*\to1$ en medida de los pesos recíprocos, la energía agregada es $(s+o(1))h_*$ en la parte retenida. La fórmula correcta es $\mathcal E(m)=s h_*/(\delta+h_*)+o(1)$, donde $\delta=m/N$. Al tomar $\delta/h_*\to1$ se obtiene $s/2$ en el límite correspondiente. La fracción de la versión inicial daría $s/(1+s)$ y el ejemplo lo distingue.
