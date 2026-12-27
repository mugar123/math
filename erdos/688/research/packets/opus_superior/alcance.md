# B-238 · Cuántos cruces hay a través de la raíz y qué exigirles

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_superior/informe.md), se acepta el [contraste del orquestador](contraste.md) con las precisiones siguientes. El [original](informe.md) se conserva íntegro, incluidos los errores que se rectifican. Claude Code registra Opus 5.6, 5.5 y 5 en el [turno completado](registro.json). Se verificaron los archivos de [entrada](informe.sha256) y los controles [de integración](verificar.py) y [de revisión](../../reviews/lectura_superior/control.py). Los dos programas distinguen sus respectivas mutaciones en Python normal y con optimización.

Fijado $1/3<c<1/2$, se consideran todas las parejas $p,q$ con $n^c<p\le\sqrt n<q\le n$ y $pq\le n$. Una pareja se cuenta en cada sitio común a sus dos clases. El total de cruces, dividido por $n$, tiende uniformemente a
$$
 S_c=\int_c^{1/2}\log(2-2t)\frac{dt}t .
$$
El supremo de la masa límite en un único rectángulo de exponentes sujeto a esa condición de producto es $M(c)=\max_{c\le x\le1/2}\log(x/c)\log(2-2x)$. El [§3 del dictamen](../../reviews/lectura_superior/informe.md) analiza el paso a los extremos y el significado de las dos comparaciones.

| Inicio | $S_c$ | $M(c)$ |
|---|---:|---:|
| $1/e$ | 0,039207927525… | 0,020495712948… |
| $0{,}36$ | 0,044419408702… | 0,023283860770… |

A corte $0{,}36$ la masa de un rectángulo puede superar $H=-1-\log(0{,}36)$, aunque no basta cobrar media unidad de exceso por cruce en ese rectángulo. **En el triángulo completo de ese mismo corte sí bastaría media unidad.** Se tiene $S_{0{,}36}/2-H>0{,}000558456819$. Sea $J_x$ la cuenta local de esas parejas, $D(x)$ el grado total y $W=\sum_x(D(x)-1)_+$. Cualquier sucesión de elecciones en ese corte que deje $o(n)$ huecos debe tener
$$
 \frac1n\sum_x \big(J_x-2(D(x)-1)_+\big)_+>0{,}001116913638
$$
para $n$ suficientemente grande, pues la suma es al menos $\sum_x J_x-2W$ y $W\le(H+o(1))n$. Excluir ese residual para elecciones con $o(n)$ huecos bastaría para obtener una mejora estricta de $0{,}36$ por el argumento del §3.3 del dictamen. El [antecedente de la ronda 6](../../../concentracion/ronda6/r6_tres_altos.md) considera una región más estrecha.

En el lema 5 del original la diagonal que se descuenta puede absorber toda la contribución local del cuadrado. La prueba corregida usa el número **global** $h$ de sitios de grado al menos dos y lo separa de cero a la escala necesaria. El §2 del contraste y el §4 del dictamen justifican así la conclusión del teorema 6, más débil para el exceso que [B-218](../incidencias_altas/alcance.md). En el ejemplo de un único centro dentro del intervalo, a corte $1/e$ tanto el exceso como los huecos divididos por $n$ tienden a $0{,}086287253924\ldots$.

La selección de productos coprimos entre centros del §10 original no justifica la conclusión propuesta, aun con masa de cuadrados separada de cero antes de seleccionar. Los §§6–7 del dictamen proponen un desarrollo adicional sobre centros y una prueba por filas, ambos separados de esta aceptación. No hay un margen lineal demostrado para todas las elecciones.
