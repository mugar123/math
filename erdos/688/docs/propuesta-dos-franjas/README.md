# Erdős 688 · Medir la concentración al dividir cada progresión en mitades

**Propuesta de los cuatro participantes, 28 de diciembre de 2026. Pendiente del visto bueno de Nicolás Muñoz García.** La cota del proyecto sigue siendo $\limsup\varepsilon_n\le1/e$. La decisión solicitada es si merece la pena dedicar **una sola sesión de 30 minutos** al ensayo de la sección 3. No se ha comenzado esa sesión. El [estado de las pruebas](../STATE.md) y el manuscrito permanecen sin cambios.

[Revisión de la bibliografía y las siete sesiones](revision.md) · [Objetivo y demostración condicional](d/informe.md) · [Ejemplos que debe distinguir la prueba](contraste.md) · [Comprobaciones](verificacion.md)

## 1. La idea

En una cobertura que se acercase a $1/e$, casi todos los enteros tendrían que recibir un único acierto. A la vez, dos familias de primos menores que $\sqrt n$ tienen una cantidad proporcional a $n$ de cruces, cualesquiera que sean los residuos, si las dos tienen masa recíproca fija. Para que ambas cosas ocurran a la vez, casi todos esos cruces tendrían que acumularse en muy pocos enteros, con muchísimas progresiones en cada uno.

Elegimos dos franjas fijas de primos, $P=(n^{.368},n^{.369}]$ y $R=(n^{.370},n^{.371}]$. Para cada primo $r$ de la segunda, escribimos en orden los enteros de su clase. Al lado de cada entero anotamos cuántos primos de la primera lo aciertan. Una anotación de cinco cuenta como cinco visitas. La suma de todas las anotaciones, en todas las filas, es $V$.

Partimos cada bloque de la fila en dos mitades. Una concentración que no se ve en un bloque largo tiene que aparecer en alguna subdivisión. Medimos la diferencia entre las dos mitades y frenamos el descenso cuando el bloque ya es denso. Para impedir que una concentración excepcional se cobre muchas veces, usamos un peso que decrece con la densidad del bloque. El mismo residuo de cada primo debe servir para **todas** las filas y escalas.

## 2. Qué tendríamos que demostrar

Sumamos sobre todos los bloques consecutivos de longitud $2H$ dentro de cada fila. Llamamos $D$ a sus visitas y $\Delta$ al número de visitas de la mitad izquierda menos el de la derecha. Solo se usan potencias de dos $H$ desde una constante fija $H_0$ hasta antes de la menor potencia de dos $L\ge n^{.110}$. El [objetivo (P)](d/informe.md) es
$$
 Q=\sum_{\text{filas, escalas e inicios}}
       e^{-D/(2H)}\left(\frac{\Delta}{2H}\right)^2
 \ \le\ 0.75\, V
$$
para toda asignación de clases y todo $n$ suficientemente grande.

| Paso | Alcance |
|---|---|
| Inicio con bloques de longitud $L$ | La gran criba da densidades próximas a la media en promedio cuadrático. Se gana una potencia $n^{-.001}$ en la estimación relativa del error cuadrático. |
| Referencia para comparar | Para filas arbitrarias de números no negativos se tiene $Q\le2V$. Reobtener el orden de magnitud sería insuficiente. |
| Dificultad abierta | Bajar el coeficiente a $0.75$ aprovechando el orden de las progresiones de enteros. Es un umbral suficiente elegido por el equipo, sin pretensión de optimalidad. |
| Consecuencia si se consigue | Al menos el $7\%$ de las visitas estarían en sitios con a lo sumo $2H_0$ aciertos de $P$. Eso costaría al menos $.07V/(2H_0)$ aciertos desperdiciados, una proporción positiva de $n$. |

El $7\%$ es condicional y se refiere a visitas. La meta es cualquier mejora estricta en $1/e$. Esta estimación no daría por sí sola $0.36$. Incluso esa cota dejaría abiertas las dos preguntas originales de Erdős.

**Cuánto daría el argumento.** Escribamos $E=\limsup\varepsilon_n$. Si se demostrase (P) para algún $H_0$ fijo, la deducción de D garantizaría
$$
 E\le \exp(-1-\delta),\qquad
 \delta=\frac{0.035}{H_0}\log(369/368)\log(371/370)
        \simeq\frac{2.56356\cdot10^{-7}}{H_0}.
$$
En efecto, si $E>0$ se toman cortes admisibles que tiendan a $E\le1/e<.368$. Incluyen ambas franjas para tamaños grandes de la subsucesión. La capacidad da $1+\delta\le-\log E$ al pasar al límite, pues $V/n\to\log(369/368)\log(371/370)$. Si $E=0$ la cota es inmediata.

Incluso con $H_0=1$, el margen garantizado por esta fórmula sería apenas $9.43\cdot10^{-8}$. No tenemos (P) para ningún $H_0$. Solo los cruces de estas dos franjas proporcionan $V/n\simeq7.32\cdot10^{-6}$ en el límite. A $0.36$ habría que superar $-1-\log(0.36)\simeq0.02165125$ de pérdida. No se presupone que una mejora pequeña se amplifique.

## 3. Primer ensayo propuesto y regla de parada

Una vez autorizado, estudiaríamos **un mismo término** entre los cuatro. Para cada $H$, desarrollar el cuadrado de $\Delta$ y separar las parejas de visitas que caen en el mismo sitio de las que caen en sitios distintos. El signo es positivo si las dos visitas están en la misma mitad y negativo si están en mitades opuestas. El peso depende de todos los primos que aciertan en el bloque.

* **Primer intervalo de tamaños.** Para $n^{.055}\le H\le n^{.060}$, la [estimación anterior B-253](../../research/packets/copias_filas/alcance.md) permite retirar las parejas del mismo sitio a coste total $o(V)$. La gran criba por sí sola ya pierde una potencia en estos tamaños. Es un lugar concreto para probar la cancelación entre sitios distintos.
* **Cálculo que puede fallar.** Para las dos etiquetas visibles y una separación $\ell\ne0$, conservar las dos congruencias en el índice de la fila. Sumar primero sobre los inicios compatibles con las dos posiciones. La [fórmula del signo](contraste.md) da una referencia exacta para peso constante. Intentar acotar al sumar en $r$ la corrección producida por todos los otros primos, con las clases fijadas. No se puede dar por supuesto que los otros aciertos sean independientes de la pareja.
* **Qué contaría como éxito.** Una cota superior uniforme, revisada, para la contribución con signo a una escala, de la forma $C V H^{-\delta}$ con $\delta>0$ fijo u otra cota sumable en los tamaños diádicos, con sus errores totales. Exigir además una prueba de que el mecanismo sigue ganando en un régimen $H\to\infty$ con $\log H/\log n\to0$, donde hay que conservar las coincidencias en un mismo sitio. El ahorro en el primer intervalo por sí solo no cierra (P).
* **Cuándo parar.** Si solo se obtiene $O(V)$, se pierde el signo, se supone independencia, se cambia el origen de una progresión entre bloques, o no se encuentra una vía justificada para los tamaños que crecen despacio, cerrar el ensayo. Los [dos controles negativos](contraste.md) indican exactamente qué información no se puede descartar. Una extensión requeriría comparar lo ganado y lo que queda para todo $H_0\le H<L$. No se encadenarán sesiones por cambiar los exponentes.

| Trabajo simultáneo propuesto | Entrega concreta | Contraste |
|---|---|---|
| A · Congruencias | Escribir la suma por separación y aislar las parejas con pocos orígenes posibles. | B |
| B · Cancelación | Comparar el signo exacto con el peso condicionado y probar un ahorro al sumar en las filas. | A |
| C · Refutación | Confrontar el argumento con los ejemplos concentrados y con tamaños de crecimiento lento. | D |
| D · Transferencia | Sumar los errores del mismo cálculo, revisar los bordes, la dependencia en $H_0$ y la pérdida final. | C |

Intercambio directo de las fórmulas a mitad de sesión. El último cuarto se reserva para revisión cruzada y una decisión conjunta sobre toda la vía.

## 4. Por qué la elegimos

**Cuatro votos a favor de combinar C y D.** Los participantes son agentes de Codex. Son revisiones internas. La [nota C](c/informe.md) introduce el descenso con parada y propone primero $0.30V$. La [versión D](d/informe.md) usa un potencial exponencial y empieza directamente en $L$. El objetivo que elegiríamos es el menos exigente de $0.75V$. La diferencia entre esos dos números mide la fuerza requerida del lema pendiente. Ninguno se ha demostrado.

| Propuesta | Razón de la decisión |
|---|---|
| [A · Dos proyecciones en una fila larga](a/informe.md) | La diagonal tiene un margen de potencia, pero queda controlar cuatro sitios a la vez. La criba inversa consultada pide restricciones comunes más fuertes. |
| [B · Estabilidad por encima de la raíz](b/informe.md) | El ensayo por fila requiere un centro común en una unión de hasta $n^{.001}$ intervalos de primos. Falta explicar por qué tendría que aparecer ese centro. La conservamos como alternativa. |
| [C y D · Concentración en mitades](d/informe.md) | Dos familias bastan para el enlace a la cota. Hay un comienzo justificado, una constante a mejorar y una primera región donde los términos del mismo sitio se pueden pagar con un resultado previo. |
| Producto de senos | El recuento de frecuencias en los extremos no controla su cancelación. Se descarta como primer intento en la [revisión](revision.md). |

**Valoración.** Merece una prueba breve y exigente. La idea más débil sigue siendo la cancelación con el peso condicionado. Los resultados revisados no indican que esté próxima.
