# Ronda 33 · Un solo primo bastaría para refutar una condición necesaria

28 de diciembre de 2026. **Las dos preguntas de Erdős siguen abiertas.** La cota general de primer orden sigue siendo $1/e=0.367879441\ldots$. Queremos aprovechar que, en caso de igualdad, la estructura excepcional de las tuplas de la [ronda 32](RONDA_32.md) se tendría que repetir en un mismo intervalo.

## Un criterio sin excepciones

Tomemos $M$ enteros consecutivos positivos $z+1,\ldots,z+M$. Para cada primo $p\le M^{3/20}$, contemos los términos que son divisibles por $p$ y que, una vez divididos por $p$, no tienen ningún factor primo hasta $M$. Escribimos
$$
 b_z(p)=\frac{p\log M}{M}\#\{1\le x\le M:p\mid z+x,\
         \gcd((z+x)/p,\prod_{q\le M,\ q\ {\rm primo}}q)=1\}.
$$
El [argumento de B-372](research/packets/cocientes_sin_excepciones/informe.md) está pendiente de revisión independiente. Propone la siguiente condición necesaria. Si $\limsup\varepsilon_n=1/e$, hay intervalos arbitrariamente largos para los que $b_z(p)>1.16125$ para **todos** esos primos a la vez. La [versión revisada de la ronda 32](research/packets/cocientes_simultaneos/alcance.md) permite excepciones en los promedios que incluyen muchos primos crecientes.

En particular, **bastaría encontrar un solo primo que falle en cada intervalo suficientemente largo**. El primo puede depender del intervalo. El [apartado 10](research/packets/cocientes_sin_excepciones/informe.md#10-aplicación-a-los-cortes-del-688) da dos umbrales suficientes.

| Para todo $z\ge0$ y todo $M$ grande existe un primo que cumple | Resultado que se seguiría |
|---|---|
| $p\le M^{3/20}$ y $b_z(p)\le1.16125$ | $\limsup\varepsilon_n<1/e$ |
| $p\le M^{1/80}$ y $b_z(p)\le1.009$ | $\limsup\varepsilon_n\le0.35998$ |

Ninguna de las dos hipótesis de la tabla está demostrada. Para la primera implicación solo se necesita el caso de los primos. El [apartado 11](research/packets/cocientes_sin_excepciones/informe.md#11-el-mínimo-no-sale-de-la-media-por-un-cambio-de-pesos) da una prueba más breve de ese caso y muestra cómo cambiar un intervalo para anular grupos concretos sin perder los controles de media en el límite. La comparación se hace en cada intervalo, sin afirmar desigualdad estricta entre los valores óptimos de los dos problemas.

## Qué más tiene que ocurrir en el mismo intervalo

La prueba completa pide además el mismo exceso para todas las potencias de primo y para todos los enteros con un número acotado de factores primos, con multiplicidad, hasta un exponente positivo menor que puede depender de esa cota. Se conservan las exigencias de media de la ronda anterior. El [programa de control](research/packets/cocientes_sin_excepciones/verificar.py) comprueba las identidades finitas y las perturbaciones especificadas en el informe. La afirmación para longitudes arbitrariamente grandes sigue siendo un argumento escrito.
