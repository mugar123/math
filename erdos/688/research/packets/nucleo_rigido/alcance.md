# B-337 · Los primos de las propias filas

Sea $1/(e-1)<a<b<3/5$. Si una clase por primo $M^a<p\le M^b$ ocupa en conjunto solo $o(M)$ puntos de $[1,M]$, el [argumento de rigidez](../rectas_digitos/alcance.md) permite seleccionar grupos de filas conservando casi todas las incidencias. El [informe](informe.md) refuerza lo que debe ocurrir en esos grupos.

* En dimensión dos, para algún par que determina el sistema, $O((\log M)^{5/2})$ ecuaciones bastan para forzar en ambas filas la misma función afín del sitio. El coste se refiere a certificar la relación en el par.
* Mediante una **selección adicional** se conserva el rango en todos los primos de las propias filas que quedan, bajo los borrados admitidos en §2.
* En dimensión tres, las soluciones racionales fuera del plano afín dan pendientes dos a dos distintas al escribirlas en la coordenada del sitio.

[Revisión independiente](../../reviews/lectura_rigidez337/informe.md) favorable a (1)–(32) en esos dominios, sobre la versión 340457d62356d409e28fb97de06d19c997ade5e7. Los [ejemplos de control](../../reviews/lectura_rigidez337/control.py) muestran por qué hacen falta las hipótesis de selección y verticalidad. Es una prueba escrita. Falta excluir los grupos que aún cumplen estas condiciones. En esa franja, obtener una densidad uniforme positiva bastaría para una mejora estricta en $1/e$ por (4). Una sola aplicación de (4) en esta franja no llegaría a $0{,}36$.
