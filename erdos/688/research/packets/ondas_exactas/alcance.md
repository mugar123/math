# B-275 · Alcance de las comparaciones de energía local

Se incorporan (1)–(27) del [informe de autor](informe.md) como prueba escrita, tras el [dictamen independiente de Codex](../../reviews/lectura_ondas/informe.md). Los dos argumentos adicionales del §7 del revisor no se promueven aquí. No se ha añadido una verificación en Lean del recuento nuevo.

## Qué permite la escala

Para $1/e<u<v<1/2$ y una clase por primo de $(n^u,n^v]$, la matriz centrada de los cruces promediados en una ventana de longitud comparable con $n^a$ satisface (6) siempre que $(8v-1)/3<a<2v$, con el suavizado indicado en §2. Los coeficientes pueden cambiar con la posición de la ventana en (11). Las clases permanecen fijas en toda la media. En particular se permiten marcas comunes y hasta $O(n^{1-\alpha})$ intervalos diferentes por primo para cada $\alpha>(8v-1)/3$ menor que uno. Los intervalos pueden elegirse después de conocer las clases.

La parte nueva de esta comparación abarca las particiones escogidas por fila con marcas comunes. En el caso más restringido de medias de grado sobre una fila sin marca, la gran criba de [B-265, §3.1](../cuatro_colores/informe.md) ya permite en su dominio acortar más bajo sus propias hipótesis. No se atribuye a (1) un umbral óptimo para todos los tipos de prueba.

## Qué bastaría para mejorar el exponente

Fijadas dos subfamilias disjuntas $A,B$ de masas recíprocas separadas de cero, las clases de $B$ determinan $G=\sqrt{D_B(D_B-1)/\mathbb E[D_B(D_B-1)]}$. La diferencia entre la masa $s_A$ y la energía $T_*$ de §4.2 se compara por ambos lados con el coste de atravesar la unión de $B$ en (22), salvo errores que tienden a cero uniformemente. Este coste ya se relaciona con la pérdida por [B-210](../primera_lean/informe.md). El factor tres para masas iguales se recupera aquí como comprobación.

* En subfamilias de masa variable se usa $s_A(n)$ en las comparaciones. No se requiere que una subfamilia arbitraria tenga límite. El límite $s_0$ de §1 corresponde a la banda completa.
* Cada máximo o mínimo en (22) se toma por primo fuera de la media en los tramos. No se afirma que sus optimizadores coincidan en tamaño finito. El dictamen da un ejemplo de mínimos disjuntos en $n=75$.
* El ejemplo de §5 conserva el valor de energía por tramos y pierde los centros del intervalo entero. Falla la cota (17) de las señales genuinas de §4. No refuta una separación para estas últimas.

La mejora estricta se seguiría de una separación positiva uniforme de $s_A-T_*$ para todas las clases de $B$. Queda por demostrar. La cota límite sigue en $1/e$.

## Controles

Se reprodujeron el [programa de autor](verificar.py), el [programa independiente](../../reviews/lectura_ondas/control.py) y el [barrido corregido de B-273](../energia_breve/verificar.py), con y sin optimización y con sus controles negativos. Entre otras pruebas, el lector verifica 1.140 desarrollos exactos de (7) y encuentra 56 pares y tiempos que exigen considerar los bordes ajenos al centrar. El mutante que los omite da un error en el tiempo 38 para los primos 3 y 5.
