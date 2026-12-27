# B-336 · Una vía para bajar de 0,36

**Una sola pregunta auxiliar.** Para $N=2^j$ elegimos una clase por cada primo $N^2<q\le N^3$. Si todas las elecciones ocupan al menos $(1/7-o(1))N^3$ enteros de $[1,N^3]$ al crecer $j$, entonces
$$
                  \limsup_{n\to\infty}\varepsilon_n\le0.35999 .
$$
**Está demostrada la implicación. La hipótesis sigue abierta.** Para una mejora estricta en $1/e$ basta cualquier proporción positiva uniforme en lugar de la séptima parte.

La clave de [§1](informe.md) es cobrar en cada clase los puntos que ya estaban cubiertos por primos mayores. Los índices de la clase forman un intervalo de tamaño $M=n/p+O(1)$. Si faltan algunos primos del intervalo auxiliar, se pueden completar con clases independientes solo para calcular el número medio de sitios que quedarían libres. La pérdida total, si vale la hipótesis, supera asintóticamente $0.02168556n$. Aun al bajar el corte a $0.35999$ quedarían más de $0.000006536n$ huecos para todo $n$ suficientemente grande. El paso a cubos se demuestra en §5.1.

## Alcance del dictamen

El [dictamen independiente de lectura_septima](../../reviews/lectura_septima/informe.md) es favorable como prueba escrita a (1)–(19) del [informe](informe.md), integrado en 207e758457f99483350a81cbd612317e996f45b6. Copia de lectura cdddf318a05d9fef0e390fabb3dccdb76c51f25a, dictamen integrado en d952401681421a75c716de8863162ed53e79475c. El [control independiente](../../reviews/lectura_septima/control.py) se incorpora a la regresión.

* En la comparación finita de parejas de §4.1 los dos extremos inferiores de franja son **estrictos**, $y>a(1-x)$ y $x>a(1-y)$. El dictamen da $n=1020$ como prueba discriminante y verifica que el coste en el límite es $O_c(n^{-c})$. Se adopta la versión estricta. El contacto con las fronteras en la integral tiene medida cero.
* Con el cambio de orden de §3.1 basta la fracción $0.1423$ en lugar de $1/7$. No se conoce ninguna de esas dos minoraciones para clases libres. La otra condición suficiente del $22.1\%$ en (4) mide la fracción de cruces conservada al eliminar repeticiones en cada fila. No mide la densidad de una unión.
* Los apéndices A y B del lector sobre el óptimo no lineal y los ciclos de índices quedan pendientes de otra revisión. La prueba escrita no es una verificación de Lean.
