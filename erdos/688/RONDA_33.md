# Ronda 33 · Un solo primo bastaría para refutar una condición necesaria

28 de diciembre de 2026. **Las dos preguntas de Erdős siguen abiertas.** La cota general de primer orden sigue siendo $1/e=0.367879441\ldots$. Queremos aprovechar que, en caso de igualdad, la estructura excepcional de las tuplas de la [ronda 32](RONDA_32.md) se tendría que repetir en un mismo intervalo.

## Un criterio sin excepciones

Tomemos $M$ enteros consecutivos positivos $z+1,\ldots,z+M$. Para cada primo $p\le M^{3/20}$, contemos los términos que son divisibles por $p$ y que, una vez divididos por $p$, no tienen ningún factor primo hasta $M$. Escribimos
$$
 b_z(p)=\frac{p\log M}{M}\#\{1\le x\le M:p\mid z+x,\
         \gcd((z+x)/p,\prod_{q\le M,\ q\ {\rm primo}}q)=1\}.
$$
El [argumento de B-372](research/packets/cocientes_sin_excepciones/alcance.md) ha superado la [revisión independiente](research/reviews/lectura_todos372/informe.md). Demuestra que si $\limsup\varepsilon_n=1/e$, hay intervalos arbitrariamente largos para los que $b_z(p)>1.16125$ para **todos** esos primos a la vez. La [versión revisada de la ronda 32](research/packets/cocientes_simultaneos/alcance.md) permite excepciones en los promedios que incluyen muchos primos crecientes.

En particular, **bastaría encontrar un solo primo que falle en cada intervalo suficientemente largo**. El primo puede depender del intervalo. El [apartado 10](research/packets/cocientes_sin_excepciones/informe.md#10-aplicación-a-los-cortes-del-688) da dos umbrales suficientes.

| Para todo $z\ge0$ y todo $M$ grande existe un primo que cumple | Resultado que se seguiría |
|---|---|
| $p\le M^{3/20}$ y $b_z(p)\le1.16125$ | $\limsup\varepsilon_n<1/e$ |
| $p\le M^{1/80}$ y $b_z(p)\le1.009$ | $\limsup\varepsilon_n\le0.35998$ |

Ninguna de las dos hipótesis de la tabla está demostrada. Para la primera implicación solo se necesita el caso de los primos. El [apartado 11](research/packets/cocientes_sin_excepciones/informe.md#11-el-mínimo-no-sale-de-la-media-por-un-cambio-de-pesos) da una prueba más breve de ese caso y muestra cómo cambiar un intervalo para anular grupos concretos sin perder los controles de media en el límite. La comparación se hace en cada intervalo, sin afirmar desigualdad estricta entre los valores óptimos de los dos problemas.

## Qué más tiene que ocurrir en el mismo intervalo

La prueba completa de B-372 pide además el mismo exceso para todas las potencias de primo y para todos los enteros con un número acotado de factores primos, con multiplicidad, hasta un exponente positivo menor que puede depender de esa cota. Se conservan las exigencias de media de la ronda anterior. El [programa de control](research/packets/cocientes_sin_excepciones/verificar.py) comprueba las identidades finitas y las perturbaciones especificadas en el informe. La afirmación para longitudes arbitrariamente grandes sigue siendo un argumento escrito.

## Qué sigue sin resolverse

El dato que mediría un avance en la cota general es una pérdida de proporción positiva **sin hipótesis adicionales**. El [estado del problema](docs/research/bottleneck-brief.md) explica por qué las parejas de solapamientos por sí solas no bastan. En esta ronda no se ha probado una pérdida así.

El [dictamen sobre B-374](research/reviews/lectura_divisores374/informe.md) confirma que el límite para los productos con un número acotado de factores se puede subir a $M^{3/20}$. Se cuenta la multiplicidad. En el mismo intervalo, cada primo de $[M^{0.08},2M^{0.08}]$ debe cumplir $b_z(p)>1.203$. B-370 también tiene dictamen favorable. El [dictamen sobre B-371](research/reviews/lectura_filas371/informe.md) confirma el paso de seis vecinos a cuatro en los dos dominios precisos de reconstrucción.

* [B-370](research/packets/optimo_anidado/alcance.md) estudia la elección de las clases que se añaden a una familia casi óptima y las restricciones para cadenas de potencias de un primo. El apartado 8 da un ejemplo de por qué cambiar el orden de los cuantificadores sobre los divisores puede fallar.
* [B-371](research/packets/filas_modulo_q/alcance.md) encuentra conjuntos de progresiones que admiten muchas visitas en todos sus puntos, incluso sin reutilizar las posiciones de cada visita. La suma de los inversos de sus pasos tiende a cero. No hay un ejemplo de masa positiva.
* [B-374](research/packets/divisores_completos/alcance.md) estudia el perfil de los cocientes para los productos con un número acotado de factores hasta $M^{3/20}$ y un intervalo prefijado de primos. Conserva la normalización por $\log M$, aunque al dividir los enteros por $d$ se acorte el intervalo. El argumento requiere que exista una unión de densidad decreciente en la franja alta, condición que estamos tratando de refutar.

## Una restricción geométrica y una prueba sobre visitas

[B-373](research/packets/terceros_segmentos/alcance.md) ha pasado la [revisión independiente](research/reviews/lectura_terceros373/informe.md) con una precisión sobre el factor 2 en §5.3. Si la unión en la franja de B-365 ocupase una fracción decreciente, se podrían seleccionar muchas parejas de progresiones. En cada pareja se marcan los dos segmentos primarios que pasan por su encuentro. Ningún tercer segmento de las direcciones fijadas puede cortar a ambos dando tres encuentros distintos. Afinar esta cota superior ya no deja margen. Habría que demostrar que la abundancia de visitas obliga a formar alguno de esos triángulos o encontrar una contradicción en los ciclos de cuatro aristas.

[B-375](research/packets/desviacion_negativa/alcance.md) compara los momentos de las visitas con el número de sitios realmente visitados en una clase. La cota (5) retira el sitio de mayor grado antes de contar las visitas. El [dictamen independiente](research/reviews/lectura_desviacion375/informe.md) confirma esa cota, que todavía permite una clase vacía en cada primo alto. El [registro de pares](research/pares/README.md) contiene los ensayos en curso.

## Una implicación formal bajo una hipótesis de densidad

[B-369](research/packets/tuplas_lean/informe.md) estudia una hipótesis suficiente menos precisa que el criterio del primer apartado, pero que se puede trasladar a Lean con una prueba cuadrática corta. Si para todo $M$ suficientemente grande, cada conjunto de $[1,M]$ que omite al menos una clase módulo cada primo tiene a lo sumo $1.02M/\log M$ elementos, entonces
$$
 \limsup_n\varepsilon_n
 \le\exp\left(-1-\frac{\log(375/368)}{1021}\right)<0.367873.
$$
La [conclusión formal](TupleGap.lean) también se obtiene de una hipótesis sobre el diámetro de las tuplas. **Ninguna de las dos hipótesis está probada.** Los diez módulos han compilado y sus [45 declaraciones](research/lean/10-tuplas.log) pasaron la comprobación individual. La [lectura independiente](research/reviews/lectura_tuplas369/informe.md) ha confirmado el [alcance condicional](research/packets/tuplas_lean/alcance.md). La [reproducción conjunta](research/lean/550-serial.log) pasó en los 550 módulos y en los controles de axiomas de 1.321 declaraciones seleccionadas. La auditoría completa desde las fuentes sigue pendiente.

[B-377](research/packets/entropia_maximo/alcance.md) estudia cómo recuperar una clase casi entera por primo de una colección de controles sobre sumas de Fourier. La prueba de autor con dos frecuencias por control no descarta que todos los soportes reunidos ocupen pocos puntos. La [lectura independiente](research/reviews/lectura_entropia377/informe.md) confirma el control en media del §8. Sigue pendiente demostrar que la unión ocupa una fracción positiva.

[B-376](research/packets/relaciones_enteras/alcance.md) y su [revisión independiente](research/reviews/lectura_relaciones376/informe.md) muestran que se pueden recuperar las clases a partir de sumas sobre grupos de primos de longitud prefijada. El [apartado 7](research/packets/relaciones_enteras/informe.md#7-el-obstáculo-para-las-diferencias-positivas-es-real) también descarta un atajo. Algunas relaciones enteras que deberían aparecer si la unión fuese pequeña se pueden construir incluso cuando esta es grande. El ejemplo funciona con diferencias de varios órdenes positivos simultáneamente. El orden cero queda fuera de esa construcción.
