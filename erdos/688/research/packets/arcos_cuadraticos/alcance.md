# B-303 · Una tabla con el mismo grado en todos los cruces

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_arcos/informe.md) se admite (1)–(19) del [informe de autor](informe.md) en los dominios indicados. Se han repetido el [control de autor](verificar.py), el [contraste de la revisión](../../reviews/lectura_arcos/control.py) y sus falsaciones en ambos modos. Las consecuencias adicionales que el dictamen separa de la prueba de autor no se incorporan a esta conclusión.

## Qué verifica Lean

Para cada primo $q\ge3$ y cada $k\le q$ hay una tabla con $v_0=q^7$ etiquetas y $B_0q^2$ sitios, donde $B_0=q^3v_0(v_0-1)$. En ella cada etiqueta aparece en $q^3(v_0-1)kq$ sitios. Cada pareja de etiquetas distintas aparece en exactamente $q^3k(k-1)$ sitios y cada terna de etiquetas distintas en a lo sumo uno. Los únicos sitios que pueden tener varios aciertos son los $B_0$ orígenes, todos de grado $k$. Por eso la pérdida por sitio es $(k-1)_+/q^2\le 1/q$. Los paréntesis indican la parte positiva, también para $k=0$.

* [ArcParameters](../../../ArcParameters.lean) proporciona la selección simultánea de parámetros. [ArcRigidity](../../../ArcRigidity.lean) prueba la rigidez de las tres etiquetas en característica impar.
* [ArcCounts](../../../ArcCounts.lean) cuenta incidencias y grados. [ArcModel](../../../ArcModel.lean) reúne la existencia y la pérdida en `finite_table` y `finite_table_size`. Se trabaja sin relleno en estos teoremas.
* [ArcLine](../../../ArcLine.lean) obtiene el segundo momento cruzado de la señal en una recta activa al promediar el punto y el desplazamiento sobre todo el cuerpo, **incluido el desplazamiento cero**. Con $P_0(k-1)=q(v_0-1)$ y $P_0\ne0$, este promedio es $1/P_0^2$.

## Qué se ha demostrado por escrito

Se toma $k/q\to\sigma\in(0,1)$, se completa la tabla con sitios vacíos hasta $n=\lceil q^3 k(k-1)P_0^2\rceil$ y se usan las consultas de (9)–(12). El rango de la matriz de aciertos está acotado por $O(q^{35})$. La estimación (13) se refiere al segundo momento de la señal sin restar el producto de las medias. El control de frecuencias de (18) vale para cada consulta de la ley principal, con error relativo $O(q^{-2})$ por pareja. Para (19) se eligen biyecciones comunes a todas las pruebas. Después, al cambiar la posición de consulta, como máximo una proporción $O(q^{-2})$ de las filas que acertaban la pareja sigue acertando, incluso permitiendo cambiar la semilla. No se afirma (19) para biyecciones arbitrarias.

La proporción de huecos tiende a $1-\sigma$. La tabla carece de primos distintos y de la repetición de cada cruce a distancia $pp'$ de los enteros. Es un contraejemplo a la suficiencia de las pruebas indicadas para forzar pérdida positiva en una franja. No es una cobertura del problema 688 y no mejora $1/e$.
