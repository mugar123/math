# B-327 · Listas del 13 y límite al mover la de 3727

Orquestador, copia d00521354a9a9856f689f09437e179d62ff0095a, versiones 130/14/268, rama tramos_trece. Registro de cierre del 27 de diciembre de 2026 UTC.

La lista de referencia es la de índice 172 de [B-320](../buscar_trece/testigos.json), de 3727 sitios. Al intentar acortarla o ampliarla la exclusión por pesos aparece en estos extremos.

* Al bajar a 3719, en las nueve ventanas con $0\le t\le8$, el 569 mantiene la posibilidad fraccionaria. Fijar además el 571 la excluye.
* Al aumentar a 3728 por la izquierda, $t=-1$, los extremos son 797 y 809. Por la derecha, $t=0$, son 907 y 911. El margen mínimo de los once descartes es 43.

Se certifican también nueve listas propias con primos desde el 13 para 3739–3752 y 3889–3942. La primera añade 3740–3752 a las coberturas disponibles y las otras ocho prolongan la cadena desde 3888 hasta 3942. Todas se comprueban independientemente de los prefijos anteriores. Para deducir la optimalidad en esos intervalos se necesita la exclusión desde el 17 de B-323. El cálculo deja abiertos 3719, 3728–3732 y 3753–3760.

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
