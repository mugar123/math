# B-321 · El primer descarte al acortar la lista de 1872

Orquestador, lote 208. Base de reserva 940b01745a414947cea11d8f5f6be816465c0a4c, copia 70a3e6216c8b665d8028212172b59d458c6e6dce, versiones 126/14/260. Registro de cierre del 27 de diciembre de 2026 UTC.

Con los primos desde el 11 se recorta la primera [lista de B-308](../testigos_once/testigos.json), de 1872 sitios, a las seis ventanas posibles de 1867. Ya no está disponible el 1871. Se intentó modificar solo las últimas clases para conservar la cobertura en el nuevo intervalo.

* Con desplazamientos 0, 1, 2, hasta el 281 se admite cobertura fraccionaria. Fijar también el 283 la impide.
* Con desplazamientos 3, 4, 5, los dos extremos son 263 y 269.

El margen mínimo de los seis descartes enteros es uno. Cualquier intento de cubrir 1867 desde el 11 debe modificar por lo menos una clase de cada prefijo prohibido. No se prueba que sea imposible modificarlo con éxito.

## Cómo se certifica el primer fallo de cada prefijo

Se traslada la lista de referencia de restos $a_p$ a $(a_p-t)\bmod p$ y se fijan en orden creciente todos sus primos hasta un extremo $P$. Se permiten en total todos los primos desde el corte inclusivo hasta $n$. Sea $U$ la parte de $[1,n]$ que no han cubierto los fijados. La prueba ordinaria por pesos de [B-313](../once_trece/informe.md), siguiendo los [antecedentes de los certificados](../../prior_work/parciales-27.md), exige pesos no negativos soportados en $U$ tales que
$$
       \sum_x w_x>\sum_{P<p\le n}\max_{a\bmod p}\sum_{x\equiv a\bmod p}w_x.
$$
Una cobertura real o fraccionaria de $U$ con los primos libres contradice la desigualdad al sumar pesos. Si se fija otro primo, se ponen a cero los pesos en su clase. La izquierda pierde como máximo lo que se retira de la derecha y el resto de los máximos no crece. Por tanto el descarte se conserva para el prefijo más largo.

Los [datos](datos.json) guardan por cada traslación dos certificados sobre extremos consecutivos. En el menor se da un denominador $D$ y cada primo libre dispone de $D$ fichas. Un registro $(p,b,h)$ gasta $h$ fichas de $p$ y da $h$ unidades a todos los sitios de su clase $b$. La suma de los déficits positivos de los sitios de $U$ respecto de $D$ no excede el total de fichas no gastadas. Basta dedicar una a cada unidad pendiente, eligiendo la clase de su sitio. Al dividir por $D$ resulta una cobertura fraccionaria. Para el segundo extremo se aportan pesos enteros con desigualdad estricta y se recalcula cada máximo. El resultado identifica exactamente la primera exclusión por este criterio para el prefijo señalado. No da el primer descarte por otras pruebas ni decide si existe otra cobertura entera.

Las listas de cobertura se comprueban por separado, generando los primos por divisiones y tachando los sitios de sus clases. Se reutilizan para todo tamaño hasta el de la lista, desde el mayor primo que usa. La optimización previa usó HiGHS en punto flotante. La verificación solo usa enteros y biblioteca estándar de Python. La opción de detalle muestra por fila la longitud, el traslado, ambos extremos, el sobrante de fichas y el margen estricto. Se comprobaron los modos ordinario y adverso con y sin optimización. El segundo rechaza alteraciones de mezclas, máximos y listas.

```sh
python3 verificar.py --detalle
python3 verificar.py --self-test
```

Este es el cierre documental de cálculos realizados antes de cambiar la prioridad a la cota general. No se ha ampliado la búsqueda. Evidencia de autor, sin formalización nueva ni revisión independiente. El cambio de pregunta queda en el relevo de investigación.
