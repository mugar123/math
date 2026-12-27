# Ronda 21 · Once primos en una misma posición

**26 de diciembre de 2026.** El [problema 688](https://www.erdosproblems.com/688) sigue abierto. La mejor cota general demostrada aquí sigue siendo $1/e=0{,}36787944\ldots$. Hemos comprobado una nueva condición que tendría que cumplir toda asignación de clases si quisiera cubrir casi todos los enteros a $0{,}36$.

## 1. Dos recuentos en Lean con el mismo conjunto de posiciones eliminado

Fijemos un entero $K\ge0$. Para $n$ suficientemente grande en función de $K$, se elige una clase módulo cada primo $n^{0{,}36}<p\le n$. Si quedan como máximo $n/50000$ enteros de $[1,n]$ sin cubrir, incluso después de tachar hasta $K\sqrt n$ posiciones se encuentran las dos familias de la tabla. Una posición tachada no puede ser testigo de una coincidencia. El número de huecos se mide antes de tachar.

| Familia | Tamaño máximo de los cuatro primos señalados | Conjuntos distintos de once primos |
|---|---:|---:|
| $S$ | $n^{0{,}445}$ | Al menos $n/1500$ |
| $T$ | $n^{0{,}454}$ | Al menos $n/1200$ |

En cada conjunto, los once primos son como máximo $n^{0{,}64}$ y sus clases coinciden en un mismo entero que sigue disponible. El producto de cualquiera de los cuatro señalados por cualquiera de los once es como máximo $n$. Se puede exigir $S\subseteq T$. Por eso no se suman los tamaños. Los otros siete pueden incluir primos pequeños. La [ronda 20](RONDA_20.md) imponía en su recuento formal de diez primos al menos cuatro a cada lado de un corte común.

El [teorema](ElevenSets.lean#L101) cuenta conjuntos. El [informe de autor](research/packets/onceformal/informe.md) explica por qué las posiciones son más de $K\sqrt n$ para cada $K$ fijo. El [contraste de tipos](research/statement_checks/lectura21/contraste.md) documenta la revisión independiente y los controles adicionales. Se mantiene la cota más fuerte sobre posiciones de [B-164](research/packets/sitios/alcance.md), por otra prueba escrita que usa proyecciones aritméticas.

## 2. Por qué importa el undécimo primo

En cada posición se ordenan los primos que aciertan. Sea $A$ el conjunto de los que no pasan del umbral elegido. Cada pareja de $A$ recibe peso dos. Algunas parejas de un primo de $A$ y otro mayor reciben peso diez, según una [escalera de 127 bloques](ElevenNumber.lean). Al primo mayor se le carga el peso de la pareja.

Los primeros diez primos cuestan como máximo treinta veces la pérdida que ocasionan. Si el undécimo tiene cuatro vecinos compatibles, ya se puede formar un grupo de once. Si el duodécimo tiene cuatro, se pueden fijar y elegir los otros seis entre siete primos anteriores. Eso da al menos siete grupos con ese máximo. El [cálculo exacto](ElevenColumns.lean) compensa la diferencia de la undécima columna con lo que sobró en las diez primeras.

El resultado es una desigualdad de coste con coeficiente 30 por grupo. Un rectángulo completo de seis bajos y cinco altos muestra que el 30 no se puede bajar con esa sola desigualdad. Un rectángulo de cinco por seis muestra que cambiar once por doce en el argumento del prefijo lo invalida.

## 3. Qué ocurre cuando solo se ofrecen algunas clases

En una franja fija de primos entre $n^a$ y $n^b$ con $1/2<a<b<1$, se permite elegir una subfamilia y una clase por primo tras ver todas las ofertas. Si dada la historia la probabilidad de ofrecer cada clase es a lo sumo $\beta_n n/p^2$ con $\beta_n\to0$, el grado de la selección tiene ley asintótica de Poisson. Su media es la suma de los recíprocos de los primos elegidos. El resultado vale incluso conjuntamente con el grado de cualquier perfil con elecciones libres para primos inferiores, con independencia asintótica.

La [revisión de la criba](research/reviews/criba_altos/informe.md) y la [revisión de la distribución](research/reviews/ley_altos/informe.md) delimitan las hipótesis. A $0{,}36$ y con hasta $n/50000$ huecos, con probabilidad tendente a uno la masa de los primos altos en que una asignación acierta en la oferta tiene que ser menor que $0{,}062107466$. Con la condición (16) sobre el resto baja a $0{,}021671686$. Véase el [alcance preciso](research/packets/poisson_altos/alcance.md). Ofrecer todas las clases, como se permite en el problema original, queda fuera de esta ley.

## 4. Una condición para mejorar la cota sin suponer ofertas aleatorias

En la banda de primos entre $n^{0{,}37}$ y $n^{0{,}495}$ fijamos $\alpha=n^{-1/300}$. Imaginemos que se entrega a cada primo $p$ una lista de $\lfloor\alpha p\rfloor$ clases posibles. Se puede escoger cualquier conjunto $A$ de esos primos con $\sum_{p\in A}1/p\le0{,}3\alpha$ y una clase de la lista por cada primo escogido. Sea $D_A(x)$ el número de aciertos en $x$.

Buscamos una familia de listas por cada tamaño suficientemente grande que garantice, frente a **toda** elección,
$$
 d_0\sum_{x=1}^n\binom{\max(D_A(x)-1,0)}{2}\le n^{99/100}.
$$

| Si las listas existen con | Entonces se obtendría |
|---|---|
| $d_0=24$ | Una mejora estricta de $1/e$ |
| $d_0=49$ | $\limsup\varepsilon_n<0{,}3599$ |

**Qué está demostrado.** Dadas esas listas, por desfavorables que sean, se puede trasladar un perfil libre por un mismo entero y conservar suficientes ternas de entre las clases permitidas. En una posición se elige el menor primo incidente y se cuentan las parejas de los restantes. De este modo la contribución máxima de una posición con once aciertos es 45, aunque haya 165 conjuntos posibles de tres primos. Tres primos de esa banda pueden coincidir en una sola posición del intervalo. Esto permite aplicar la criba a una colección sin repeticiones. Se obtiene la [implicación anterior](research/packets/ofertas_fijas/alcance.md).

**Qué sigue abierto.** Falta construir las listas y probar el tope uniforme. No hay un argumento que permita sustituir todas las elecciones por la elección media. El [dictamen sobre la transferencia](research/reviews/listas_fijas/dictamen.md) deja fuera una ley auxiliar de la última parte del §6 que no se usa en los dos criterios. El controlador se ejecutó en ambos modos de Python y las cifras se comprobaron por fracciones.

## 5. Qué se aprende de una muestra y dónde falla una estimación

**Muestra independiente.** En cualquier banda fija de exponentes entre $1/e$ y $1/2$, sea $w_*$ la pérdida mínima por entero con todas las clases disponibles. Retenemos cada primo independientemente con probabilidad $\lfloor\alpha p\rfloor/p$, ahora con $\alpha$ constante entre cero y uno. La pérdida mínima por entero en la parte retenida está entre $\alpha^2w_* /(1+\alpha)-o_{\mathbb P}(1)$ y $w_*$. Para la mitad de los primos en promedio se conserva al menos una sexta parte, salvo un error que tiende a cero en probabilidad. El [informe de alcance](research/packets/poisson_minimo/alcance.md) distingue este resultado del caso de menús de clases. [B-174](research/reviews/testigo_inversa/informe.md) revisó la mejora del coeficiente con testigo aleatorio.

**Cerca de la raíz.** Al medir simultáneamente las desviaciones de las clases para todos los primos $L\sqrt n<p\le H\sqrt n$, la mejor constante de una criba ponderada tiene orden
$$
 1+\log\!\left(\frac{\log(2H)}{\log(2L)}\right).
$$
Los extremos $1\le L<H$ se fijan antes de hacer crecer $n$. El [resultado y su dependencia externa](research/reviews/orden_borde/alcance.md) descartan que la misma desigualdad valga con una constante absoluta en toda la banda desde la raíz. El argumento de la cota inferior usa el teorema 1.6 de Tao y Teräväinen. No proporciona una tasa de divergencia para la ventana completa.

## 6. Verificaciones y próximos pasos

* La [auditoría de Lean](AUDITORIA.md) comprueba 1662 teoremas públicos en 322 módulos, incluidos los 39 nuevos. La [segunda comprobación](research/lean/322-serial.log) reprodujo los 322 módulos y revisó aparte los axiomas de 376 resultados. El control de axiomas es distinto de la [lectura del enunciado](research/statement_checks/lectura21/contraste.md).
* La verificación conjunta pasó con 119 paquetes finitos, 52 cotejos de manifiestos, ocho pruebas de coordinación y 21 programas de revisión. La compilación partió de la revisión que ya contenía los ocho módulos nuevos. A lo largo de la prueba se integraron revisiones escritas y controles adicionales. Se volvieron a cotejar las fuentes y los controles en la copia entregada.
* Las secciones 75 a 79 del [cuaderno](Erdos688.ipynb) reproducen el coste de la undécima columna, las dos sumas racionales, los casos de ternas, los umbrales y el cálculo de masas en arcos. El [estado](docs/STATE.md) es la versión 23, prioridades 6 y catálogo 33. Al cerrar la ronda quedan cuatro encargos en copias separadas. Sus borradores no se usan como resultados. La vía inmediata es ensayar las listas de clases consecutivas y formalizar la contabilidad de ternas en Lean.
