# B-347 · Elegir la mejor etiqueta de cada cruce

Se adoptan los §§1–11, (1)–(30) del [informe de autor](informe.md) en la versión 6f45ffa6e08c7f042a570506e1f7ef4a04af844c, tras la [reconstrucción independiente](../../reviews/lectura_activos347/informe.md). Para el caso de una sola etiqueta en §5.2 se toma un módulo coprimo con ella y suficientemente grande, por ejemplo una potencia de dos. Ser mayor que el primo, por sí solo, no asegura que este sea una unidad. Se han repetido los programas [de autor](verificar.py) y [de revisión](../../reviews/lectura_activos347/control.py) y sus negativas en los dos modos.

Sean $P,A,B$ las franjas de exponentes $(.495,.49501],(.36817,.36821],(.4899,.4902]$ y $w$ la pérdida por sitio en su unión. Si $w=o(1)$, se puede escoger para cada cruce $(p,r,x)$ de $P,B$ **cualquier** primo de $A$ que pase por $x$, mirando todas las clases. Aun así, para cualquier elección común de rangos enteros distintos $b_q$ en $A$ y valores reales $u_p,v_r$, solo en $o(n)$ cruces se podrá conseguir
$$
                  |b_q-u_p-v_r|\le n^{.2635}.
$$

El resultado más general usa un grupo abeliano, una lista de hasta $n^\lambda$ elementos y las tres funciones de (18)–(20). La masa recíproca de cada fibra del cuadrado del código de $A$ es a lo sumo $n^{-\sigma}$. Se requiere $\sigma>.10463+24\lambda$ con el [recorte de incidencias](../incidencias_altas/alcance.md). La condición más fuerte (19) permite evitar ese recorte en la prueba de (21). La revisión confirma los márgenes de los caminos y los triángulos, y el coste de retirar las repeticiones.

Falta garantizar una elección con masa de éxito separada de cero, incluyendo los cruces sin etiqueta en los términos de §10.3. Usar una regla distinta para cada pareja puede reunir sus testigos en un intervalo, pero el centro de ese intervalo debe ser suma de dos valores compartidos. Los dos apéndices del lector quedan para un examen aparte. La conclusión sobre $1/e$ es condicional.
