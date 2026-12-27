# Precisiones de B-87

La [propuesta](informe.md) y [su revisión](../../reviews/cuatro/informe.md) requieren $c_n\to1/e$ y $o(n)$ huecos para el corolario sobre coberturas. En realidad basta que la pérdida de la banda $P$ sea $o(n)$. Para deducirlo de la primera hipótesis se suma $n/p+1$ sobre todos los primos admisibles. Resultan a lo sumo $n+o(n)$ aciertos por Mertens y la cota de Chebyshev. Al restar la cardinalidad de la unión y usar $g_P\le g_{\rm todos}$ queda lo pedido.

Al comparar cuatro observaciones se usa $D_i\ge U_i$ y la no negatividad de $g_i$ para eliminar el término mixto, seguido de Cauchy–Schwarz en la suma de las $U_i$. La condición $ML^2/n=o(1)$ al límite de las pendientes estimadas usa los dos logaritmos del recuento de primos. No se ha aumentado el extremo superior de la banda.

En el ejemplo de plano finito basta una transformación de orden proyectivo $q+1$. La [comprobación inicial](verificar.py) usa tres direcciones para el ejemplo de orden once. La [repetición del control independiente](../../reviews/cuatro/repeticion.log) trata 968 tramos, pendientes negativas, iteraciones y dos ejemplos con $\lfloor sq\rfloor$ direcciones en órdenes 17 y 23. Se ejecutó con las aserciones habilitadas.

Una intersección después de un cambio de variable no implica por sí sola que en la posición original haya dos clases. Esta condición necesaria todavía no da una cota lineal de la pérdida en el #688.
