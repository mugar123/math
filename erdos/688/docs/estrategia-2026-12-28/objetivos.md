# Qué objetivo merece la siguiente sesión

[Propuesta](README.md) · [Bibliografía](bibliografia.md) · [Inventario](historial.md) · [Detalle del ensayo](ensayo.md)

**Decisión propuesta, 28 de diciembre de 2026.** La condición de éxito de primer orden sería una cota general estrictamente menor que $1/e$. La de largo alcance sigue siendo $0{,}36$ como paso intermedio. Son hitos de fuerzas diferentes. Para la parte I se busca un orden de magnitud y para la II se pregunta si $\varepsilon_n$ tiende a cero. Ni siquiera una mejora numérica hasta $0{,}36$ contestaría por sí sola a una de las dos.

## 1. Qué distancia mide una pérdida

En $I=\{1,\ldots,n\}$ elegimos una clase por primo $n^c<p\le n$. El grado $D(x)$ es el número de esas clases que contienen a $x$. El desperdicio es $W=\sum_x(D(x)-1)_+$. Contar los aciertos y restar lo ya cubierto da el número de huecos

$$
 n-\sum_{x\in I}D(x)+W
  =n(1+\log c)+W+o(n)
$$

para $0<c<1$ fijo, uniformemente en las clases. El error procede de los extremos de las progresiones y de Mertens. Véanse la [contabilidad finita](../../BandLoss.lean), la [capacidad cerca de $1/e$](../../OverlapLimit.lean) y la [ronda 25](../../RONDA_25.md).

* En $c=1/e$ desaparece el término principal sin pérdidas. Si una familia de primos incluida por encima del corte crítico garantiza $W/n\ge\delta-o(1)$ para toda elección, con $\delta>0$ fijo, da $\limsup\varepsilon_n\le \exp(-1-\delta)$. Se excluye cada corte fijo entre esa exponencial y el corte crítico, y se usa monotonía.
* En $c=0{,}36$, para que este balance por sí solo garantice una fracción positiva de huecos, la pérdida por sitio debe superar $\log(25/9)-1=0{,}02165124753198\ldots$ con holgura fija. Son algo más de 21.651 aciertos desperdiciados por millón de posiciones. Llegar exactamente al umbral dejaría por examinar los términos inferiores.
* La mejora [verificada en Lean en la ronda 28](../../RONDA_28.md) entre elección entera y fraccionaria tiene una garantía que disminuye con $n$. Puede haber una brecha real mayor. La garantía de hoy no basta para aplicar el primer punto.

## 2. Tres comparaciones que impiden prometer demasiado

**El método de la primera opción.** Con dos franjas contiguas $(u,z]$ y $(z,v]$ de exponentes entre $0.36$ y $1/2$, sean $s=\log(z/u)$ y $t=\log(v/z)$. El margen uniforme de [FirstMargin](../../FirstLimit.lean) tiene un techo de $(s-s^2/2)t$. En la franja baja se escoge cero. Tres primos de esa franja tienen producto mayor que $n$, así que no hay ternas. Promediar los residuos de cada primo superior acota el coste de la opción más barata. El [cálculo y su anexo](../../research/statement_checks/lectura25/contraste.md) dan un techo menor que $0{,}02481245$ sobre todas las divisiones admitidas. La pérdida que se necesita para $0{,}36$ supera el **87,25 %** de ese techo. No se conoce siquiera un margen positivo uniforme en ese método. El porcentaje solo compara dos constantes de esta reducción.

**La escala del ensayo propuesto.** Para sus tres franjas la masa recíproca total tiende a

$$
 m=\log(369/368)+\log(493/490)+\log(499/496)
   \simeq 0.01484766.
$$

La masa de todos los aciertos de esas franjas queda por debajo del umbral. Hay una comprobación más ajustada. Si $D$ aquí solo cuenta esas tres franjas, $(D-1)_+\le \binom D2$. Cada pareja de primos distintos $p,q$ se cruza $n/(pq)+O(1)$ veces. El número de parejas es $o(n)$ y la suma de $1/p^2$ tiende a cero. Por tanto, la pérdida por sitio de las tres franjas es a lo sumo $m^2/2+o(1)$, unos **110,23 por millón**. El denominador de [la desigualdad (A)](ensayo.md) cuenta visitas de dos de las franjas. No se puede equiparar el margen $\theta$ de (A) al margen $\delta$ de la cota general.

**La escala de una ampliación eventual.** Usar toda la banda de exponentes $(0.36,0.5]$ cambiaría el techo de parejas a $\log^2(25/18)/2\simeq0.05395746$ por sitio. Aquí sigue habiendo $o(n)$ parejas de primos por el teorema de los números primos. Si toda la pérdida necesaria procediera de esa banda, haría falta convertir en desperdicio más del **40,12 %** del total de parejas, concretamente más de $0.40126512\ldots$ del total. Ese denominador es distinto del de la primera opción. Una elección puede concentrar muchas parejas en los mismos enteros, por lo que este techo no es una cota inferior.

**Criterio para volver a $0{,}36$.** Solo después de obtener un ahorro habría que expresar su tamaño en función de las tres franjas y comprobar qué parte de la banda completa cubre. Con $X_p$ la clase de $p$ restringida al intervalo, el registro exacto para cualquier orden fijo de incorporación de primos es

$$
 W=\sum_p\left|X_p\cap\bigcup_{q\text{ anterior a }p}X_q\right|.
$$

Se cargaría cada acierto repetido al primo que se incorpora. Solo se sumarían contribuciones compatibles que no cobren dos veces el mismo acierto. Para justificar el retorno se exigiría una cota uniforme para esa suma dividida por $n$, superior a $\log(25/9)-1$ con holgura fija una vez descontados los errores. Sin esa ampliación no se proyectará un margen de una franja estrecha a todo el intervalo.

## 3. Qué alternativas se compararon

Se aplicaron cuatro preguntas a todas las vías. ¿Qué enunciado mueve el problema? ¿Qué parte del enlace está demostrada? ¿Qué puede fallar incluso con los resultados publicados? ¿Qué hecho concreto justificaría reabrir la vía?

| Objetivo | Lo utilizable | Juicio y condición para retomarlo |
|---|---|---|
| Bajar de $1/e$ mediante posiciones y grados | [B-266](../../research/packets/operador_filas/alcance.md), [B-289](../../research/packets/maximo_primos/alcance.md) y [B-325](../../research/packets/consistencia_local/alcance.md) limitan cómo se podrían acumular los cruces. | **Un ensayo.** Los pasos de una pareja se repiten y los de otra saltan de tramo. La lectura solo justifica ensayar esta diferencia. Exigimos ahorro tras estimar, no otra condición necesaria. |
| Llegar directamente a $0{,}36$ mediante uniones | [B-356](../../research/packets/umbral_general_lean/alcance.md) da una transferencia numérica en Lean desde $F_{3/4,99/100}\ge0.10504$, donde $F$ es la fracción mínima límite inferior ocupada por una clase de cada primo en esa banda de exponentes. | **En reserva.** En otra franja, $(7/12,0.59]$, incluso la mera positividad de la fracción sigue abierta. Esta última bastaría para bajar de $1/e$ con margen libre. Retomar con una cota proporcional a la longitud, o un argumento para sumar sin pérdidas cotas de bloques. Véanse [Green](bibliografia.md) y la [comparación de exponentes](progresiones.md). |
| Cribar conjuntamente muchos cocientes | Si se alcanza $1/e$, para cada $J$ fijo [B-374](../../research/packets/divisores_completos/alcance.md) exige intervalos arbitrariamente largos con un traslado común dentro de cada perfil prefijado. Cada primo de $[M^{0.08},2M^{0.08}]$ debe cumplir $b_z(p)>1.203$, con la normalización del informe. | **Principal alternativa.** Retomar si se controla simultáneamente lo que sobrevive a los primos pequeños y lo que elimina la misma clase de cada primo alto. Sumar cotas por separado vuelve a permitir el perfil extremo. |
| Mejorar el tamaño de las tuplas admisibles | Según [B-367](../../research/packets/primos_cofactores/alcance.md), $\limsup\varepsilon_n=1/e$ exigiría $C>1.16125$ para el máximo tamaño normalizado en el límite superior. Una cota de $1.009$ daría $0.35998$. [B-369](../../research/packets/tuplas_lean/alcance.md) verifica en Lean otra implicación con hipótesis $1.02$ y conclusión $<0.367873$. | **En reserva.** La [criba examinada](cribas.md) sigue teniendo coeficiente principal 2. Mejorar un término del denominador no resuelve esa diferencia. Retomar con una estimación aplicable a las tuplas especiales que aquí se producirían o con una mejora genuina del coeficiente. |
| Refutar la parte II mediante una construcción | Por la [ronda 16](../../RONDA_16.md), basta dejar $O(n/\log n)$ huecos para un corte **positivo fijo** en tamaños arbitrariamente grandes. La reparación puede bajar el corte. | **Mayor impacto, sin mecanismo suficiente identificado.** Las construcciones centradas más cercanas usan cortes que tienden a cero. [Las grandes lagunas](lagunas.md) emplean primos pequeños y parámetros de cobertura que aquí faltan. Retomar si hay una construcción a corte fijo que controle los huecos o sus agrupaciones útiles. |
| Probar la parte II afirmativa | [Rondas 16 y 17](rondas12-22.md) reducen el problema a demostrar que el mínimo número de huecos domina $n/\log n$ para cada corte positivo, con opciones para simplificar las longitudes. | **Sin reducción suficiente a un corte fijo.** Un ahorro válido cerca de $1/e$ no se puede iterar automáticamente cuando aparecen los primos pequeños. Retomar con un principio que pase de un corte al siguiente y conserve los cuantificadores. |
| Mejorar la tabla finita o un término que se anula | Hay [casos exactos](rondas23-33.md) y una separación entera comprobada en [Lean](../../EdgeResult.lean). | **Fuera de esta sesión.** Una tabla más extensa tendría sentido para refutar una afirmación finita precisa o si se demostrase una regla de propagación. Un nuevo término decreciente necesitaría un mecanismo de suma de orden constante. |

## 4. Qué modificó la crítica entre los cuatro participantes

Cada participante defendió una opción y recibió objeciones de los demás antes de la recomendación común.

* **Filtrar primero las parejas y elegir el tercer perfil después.** Se retiró como vía nueva. [B-281, informe de autor, §2, después de (4)](../../research/packets/tercero_recortado/informe.md) ya admite filtrar antes de cobrar a los terceros siempre que se conserve masa de parejas y se cuenten todos los terceros. Seleccionar el filtro sin conocer aún la elección de las terceras clases cambia el orden de los cuantificadores. Había que demostrar que la selección traía una restricción aritmética adicional. La posibilidad de volver al mismo problema por minimax y redondeo fue una objeción, no una equivalencia probada aquí.
* **Estudiar dos sitios de una progresión y elegir luego una subfamilia.** Una selección posterior puede limitarse a pedir de nuevo que un solo sitio tenga grado acotado. Los trabajos sobre [cambios en un paseo](../../research/packets/paseo_doble/informe.md) y [retornos por un paso primo](../../research/packets/paso_primo/alcance.md) obligan a especificar qué etiquetas se conservan. Se mantuvo la idea de dos visitas, con residuo común y grados de una franja intermedia.
* **Acotar la peor fila de cocientes por una suma ponderada.** Si los pesos no negativos de suma uno se escogen después de ver las filas, su mínimo es el valor de la menor fila. No hemos ganado una desigualdad. El [informe B-374, §§3–5](../../research/packets/divisores_completos/informe.md) también explica por qué hace falta estimar lo que restan las clases altas. El perfil previo a esa resta ya permite valores grandes.
* **Evitar picos simultáneos de dos tablas de parejas.** Una suma de parejas puede crecer por unos pocos sitios. Si las dos listas se obtienen por colores intercambiables, queda sin justificar qué aporta la segunda. Se cambió a peso por visita y se separaron los exponentes para disponer de pasos a ambos lados de una misma longitud. [B-282](../../research/packets/producto_analitico/alcance.md) y [B-328, informe de autor](../../research/packets/energia_recortada/informe.md) delimitan lo que ya se puede expresar con un solo máximo y lo que se pierde al usar la varianza de una muestra.

El diseño combinado conserva la propuesta de dos visitas, las dos escalas y la elección de una sola clase por primo. Se revisó además contra [B-303](../../research/packets/arcos_cuadraticos/alcance.md), que permite concentración en un modelo abstracto, y [B-378, informe de autor](../../research/packets/encuentros_forzados/informe.md), que advierte de recuentos geométricos sin grados que pueden ser automáticos. B-378 usa otras franjas. No se toma como premisa.

**Riesgo principal.** El centrado del [ensayo](ensayo.md) puede ser otra forma de escribir el mismo total. La repetición de una pareja impide reutilizar la misma tercera etiqueta en la visita siguiente. Todavía faltaría impedir que otras etiquetas distintas la sustituyan casi siempre. El consenso de los cuatro es dar una sola oportunidad a esa comparación y exigir un ahorro uniforme. No hay una estimación defendible de la probabilidad de éxito.

## 5. Cómo decidiríamos el siguiente objetivo más allá de la constante

El primer ensayo solo pone a prueba una propiedad del caso casi sin pérdida. A un corte menor puede haber cobertura con pérdida proporcional a $n$. El paso de $1/e$ a $0{,}36$ necesitaría **estabilidad cuantitativa**, es decir, una versión de las desigualdades que siga dando información cuando la pérdida ya es positiva. Si el mecanismo propuesto solo funciona bajo $W=o(n)$, su alcance terminaría en la mejora estricta.

Para tratar las dos preguntas originales ya tenemos una cantidad común en [B-119, §§1 y 5](../../research/packets/reparar/informe.md) y su [revisión independiente](../../research/packets/reparar/alcance.md). Es $H_n(y)$, el mínimo de huecos en $[1,n]$ al fijar una clase por primo $y<p\le n$. El registro de cada posible ampliación debería traducir el ahorro en una cota sobre este mínimo, con los valores de $y$ y los errores que admite.

* **Respuesta afirmativa a II.** Habría que demostrar $H_n(n^a)/(n/\log n)\to\infty$ para **todo** $0<a<1$ fijo. La [ronda 17](../../RONDA_17.md) permite centrarse en la sucesión de longitudes $2^j$. Haría falta una razón nueva para que la pérdida siga superando la capacidad sobrante al añadir franjas más bajas. Aún no la tenemos.
* **Respuesta negativa a II.** Si al tratar de refutar la estimación aparecieran clases reales que concentrasen los cruces, comprobaríamos qué queda sin cubrir **en todo el intervalo**. Para un solo $a>0$ fijo en $(0,1)$, una construcción que dejase a lo sumo $C n/\log n$ huecos, con $C$ fijo en una sucesión ilimitada de tamaños, bastaría tras la reparación de B-119. Una tabla abstracta, la concentración en tres franjas o una sola longitud no son esa construcción.
* **Orden de magnitud pedido en I.** La misma nota obtiene por escrito $\varepsilon_n\sim D_n$ para
$$
 D_n=\sup_{2\le y\le\sqrt n}\frac{\log y}{\log n}
 r\left(\frac{H_n(y)\log n}{n}\right),\qquad
 \frac1{r(t)}-1+\log r(t)=t,\quad 0<r(t)\le1 .
$$
El supremo todavía contiene el óptimo desconocido. Una vía hacia I requeriría acotarlo por una función explícita de $n$ y construir ejemplos del mismo orden. La primera escala de comparación sería la [cota inferior clásica](bibliografia.md), del orden de $\log_3 n/\log_2 n$ con logaritmos iterados. No tenemos una cota superior correspondiente ni suponemos que ese orden sea el verdadero.

Estos tres criterios son para evaluar los resultados futuros. No se propone abrir tres campañas paralelas ni iniciar ninguna sin la decisión sobre el primer ensayo.
