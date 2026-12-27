# B-99 · Qué controla la prueba de los dos retornos

La [prueba del autor](informe.md) se conserva como se entregó a la [revisión independiente R99](../../reviews/inverso/informe.md). El revisor no encontró objeciones a las fórmulas (1) a (4). Las precisiones de lectura que siguen forman parte del argumento.

* Dados los primos $p,q,r$ y la raíz $x$, los retornos completos muestrean $X_{pq}\setminus\{x\}$ y $X_{pr}\setminus\{x\}$. Cada conjunto es una intersección de dos clases. En los dos se mantiene la etiqueta $p$.
* Para $v=L/q\ge2$, se cumple $|B_q|-1\ge\lfloor v\rfloor-1\ge v/3$. En $[2,3)$ basta 1 y para $v\ge3$ basta $v-2$. El factor 3 cubre el redondeo en el borde.
* Las estimaciones son asintóticas para los extremos de franja fijados. La suma de recíprocos tiende a $\log(370/369)$ y el recíproco de su cuadrado supera cien mil. No se asigna un tamaño de arranque a una cota efectiva ni se extrapolan los ejemplos pequeños.
* El orquestador repitió las [pruebas del revisor](../../reviews/inverso/comprobaciones_revisor.py) y añadió [cuatro controles negativos](../../reviews/inverso/mutaciones.py), con [registro](../../reviews/inverso/repeticion.log). Fallan como se esperaba al alterar la criba, la normalización, la desigualdad principal o la supuesta conservación de un cuarto choque. También se exige $2b>1-a$.

En el régimen $W=o(n)$ los choques del cuarto vértice son infrecuentes y, aun así, casi toda su masa ponderada corresponde a cuatro grados altos. La prueba excluye una estabilidad aditiva de **frecuencias**. Para concluir $W\gg n$ se necesitaría impedir que la masa se sostenga en los pocos vértices que sobreviven. Esa cuestión continúa abierta en B-01. No hay formalización completa de B-99.

