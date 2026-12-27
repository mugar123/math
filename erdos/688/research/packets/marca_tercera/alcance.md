# B-157 · Una marca para todas las filas que comparten un tercer primo

Se aceptan como resultados escritos las afirmaciones (1), (2), (11) y (13) del [informe](informe.md), SHA-256 `700b887eebbe497b6aa5711ff44c96d4c62774f61aa9f11472fb714992796107`, con los límites de la [revisión independiente](../../reviews/marca_tercera/informe.md), rama `9d44e609`. La estimación (16) es una pregunta abierta.

Tomemos tres familias disjuntas $A,B,C$ de primos entre $n^u$ y $n^v$, con $1/e<u<v<3/8$ fijos. Una posición $x$ tiene peso $D_A(x)D_B(x)$ y el tercer primo $r\in C$ tiene peso $1/r$. El resultado (1) controla en promedio la distribución de las diferencias entre el índice de $x$ en cada fila $p\in A$ que lo contiene y el índice de un destino de la misma fila que también acierta $r$. La marca $F_r$ puede variar con $r$ y debe ser común a las filas para ese $r$.

Para los arcos de (2) y (13) se mantiene $r/p\ge n^\delta$ con $\delta>0$ fijo. Cada arco puede variar con $(p,r)$ y cada multiplicador con $p$. El arco se elige para todas las posiciones de partida. En (13) las tres masas recíprocas están separadas de cero, $w=W/n$ usa las tres familias, $\eta=(3-8v)/8$ y se exigen
$$
 \rho\to0,\quad w+n^{-2\eta}=o(\rho),\quad n^{1-3u}=o(\rho),
 \quad T\to\infty,\quad Tw=o(1).
$$
Con los largos del §6.3, para una proporción tendente a uno de las parejas ponderadas $(x,r)$ se obtienen al menos $(1-o(1))\rho D_A(x)/2$ destinos distintos $y\ne x$ con $D_C(y)\ge T$. Un destino puede servir para dos filas. El [control independiente](../../reviews/marca_tercera/control.py) reproduce una colisión de ese tipo.

El modelo del §7.2 se admite para las tres franjas del ejemplo. Conserva recuentos y ensayos de diferencias, con una numeración que no procede de las progresiones aritméticas reales. La distinción del §8 exige marcas por pareja. Se mantiene la barrera que supone conservar una sola marca por $r$. No se deduce una pérdida lineal.
