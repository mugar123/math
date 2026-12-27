# B-265 · Todos los objetivos con cuatro primos de una misma posición

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_cuatro/informe.md) se adopta el [informe](informe.md) con la precisión siguiente. En (1) y (13) el parámetro $m$ es un **entero positivo**, como en el §4. La lectura real falla ya para $m=\sqrt 2$ y objetivo cero sin pasos nulos. Se repitieron el [control](verificar.py) y el [ensayo independiente](../../reviews/lectura_cuatro/control.py), incluidos sus casos de fallo. Las extensiones propuestas por la revisión quedan aparte.

En una banda fija $1/e<u<v\le3/8$ de exponentes, sea $R=n^{3v-1/2}$ y sea $F=n^{o(1)}$, $F\ge1$. Una incidencia consiste en un sitio de $[1,n]$ y un par de primos distintos de la banda que aciertan allí. Si el exceso por sitio $w$ tiende a cero, se pueden fijar para cada primo hasta $J$ multiplicadores enteros no nulos, de módulo a lo sumo $n^u$, con $Jw\to0$. Se fijan después de ver las clases y **antes** de las exclusiones de incidencias.

Salvo $o(n)$ incidencias, en cada extremo $p$ del par casi todos los pasos $pt$, $0<|pt|\le R$, llevan desde el sitio $x$ a posiciones $x+jpt$ cuyo único acierto es $p$, para todos los multiplicadores $j$ de su lista a la vez. A partir de dos pares conservados disjuntos en el mismo sitio se pueden ordenar los cuatro primos y formar
$$
 p_1t_1+p_2t_2+mp_3t_3+mp_4t_4=d
$$
para **cada** $m\in\mathbb Z\cap[1,F]$ y $d\in\mathbb Z$ con $|d|\le mR/2$. El número de soluciones con los pasos descritos es comparable a $R^3/(mp_1p_2p_3p_4)$, incluso si se excluye una pequeña proporción adicional de cada lista de pasos después de conocer el objetivo. Si se amplía la familia para pedir color único, se emplea su pérdida en la hipótesis, conservando el grado y las incidencias de la banda original.

No hay una garantía de este tipo ante borrados arbitrarios con tres términos a esta escala. Tampoco se sabe que la cobertura completa obligue a que falte algún objetivo en los cuatro términos. El límite $1/e$ se mantiene.
