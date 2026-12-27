# Novena ronda · Catorce posiciones obligatorias y la distancia a una elección al azar

**26 de diciembre de 2026.** La parte I, determinar el orden de $\varepsilon_n$, y la parte II, decidir si tiende a cero, siguen abiertas. La mejor cota superior general verificada aquí es $\limsup\varepsilon_n\le 1/e\simeq0,367879$. La meta intermedia es $0,36$. El porcentaje de Kanvas mide las entregas que ya pasaron su criterio de aceptación. No tiene una conversión matemática a la fracción del problema resuelta.

## 1. Un ciclo con exactamente 28 primos

Elegimos un residuo cualquiera por cada primo $n^{9/25}<p\le n$. Supongamos que quedan como máximo $n/50000$ enteros sin cubrir en $[1,n]$. Sea $E$ un conjunto de primos que queremos evitar con $\sum_{p\in E}1/p\le 1/5000$. Para todo $n$ suficientemente grande se verifican a la vez las siguientes propiedades.

1. Hay catorce enteros distintos $x_0,\dots,x_{13}$ en $[1,n]$. El índice siguiente al 13 es el 0.
2. En cada pareja consecutiva $x_i,x_{i+1}$ hay **exactamente dos** primos admisibles que aciertan en ambos extremos. Los llamamos $p_i,q_i$.
3. Los 28 primos son distintos, están fuera de $E$ y no exceden $n^{0,51}$. Cada producto $p_iq_i$ es a lo sumo $n^{0,87}$ y divide el salto $x_{i+1}-x_i$.

[El resultado en Lean](RampResult.lean) se llama `Erdos688.Ramp.fourteen`. [La definición](RampCircuit.lean) exige la igualdad para la intersección de las etiquetas y la inyectividad de las posiciones. Se excluyen etiquetas en el ciclo. Los aciertos en la cobertura original se cuentan **antes** de la exclusión. Ni las clases ni los primos excluidos se fijan de antemano al elegir el umbral asintótico.

### Cómo se llega al resultado

* [Cincuenta rectángulos](RampNumber.lean) permiten sumar la masa de pares ordenados compatibles con el corte $p q\le n^{0,87}$. La minoración es $100/1521$. El [descuento de diagonales y etiquetas](RampLoss.lean) deja al menos $6555/100000$ de masa para $n$ grande.
* [El recuento en las filas](RampSource.lean) da al menos $655n/10000$ incidencias de parejas orientadas. [La cuenta de pérdidas](RampBudget.lean) admite como máximo $217n/10000$ aciertos repetidos. Al descontar tres veces ese máximo quedan al menos $n/2500$ cambios orientados de pareja.
* El grafo usa parejas de primos como vértices. Cada arista une dos parejas que se intercambian en una posición, que determina su color. [La regla local](GridNeighbor.lean) y [su aplicación](RampGraph.lean) garantizan que las etiquetas sean disjuntas en cada vecindad cerrada y que dos aristas incidentes tengan colores distintos.
* El [criterio de ciclos](CyclePeel.lean) usa los parámetros $r=2n^{1/8}$ y $d=1200n^{1/8}$. Se cumplen $588r<d$ y $|V|\le50n^{0,87}$. El margen es $1-0,87-1/8=1/200>0$. El grafo tiene suficientes aristas para imponer un ciclo de longitud catorce con colores y etiquetas sin repeticiones.

La existencia cualitativa de este tipo de ciclo en grafos densos ya se desprende del [teorema 3.1 de Janzer](https://arxiv.org/pdf/2006.01062v3) al especializar los parámetros. Aquí se ha comprobado en Lean una demostración con constantes explícitas y su aplicación al problema. No se reivindica prioridad matemática. La [evaluación de las líneas de investigación](LINEAS_DE_INVESTIGACION.md) separa las cuestiones de grafos de las aritméticas.

**Qué falta.** La conclusión es necesaria para cubrir casi todo. Por sí sola no excluye una cobertura. En la sección 36 del [cuaderno](Erdos688.ipynb) se construye un ciclo con estas propiedades y se deja el entero 2 sin cubrir. Esto muestra la compatibilidad aritmética de un ciclo aislado. No demuestra que todos los requisitos simultáneos de una cobertura sean compatibles.

## 2. Un resultado sobre la selección de propuestas

Para $0<c<1$ fijo se propone un residuo uniforme e independiente por cada primo admisible mayor que $\sqrt n$. Después de verlos **todos** podemos conservar cualquier subconjunto $A$ de propuestas. Para los primos restantes $B$ podemos elegir libremente las clases, incluidos los primos menores. Escribamos $s_D=\sum_{p\in D}1/p$ y $h_*(A)$ para el menor número de huecos entre las extensiones.

La [prueba escrita](research/packets/adaptativa/informe.md) obtiene, con probabilidad que tiende a uno y para todo $A$ simultáneamente,
$$
  h_*(A)/n\ge e^{-s_A}(1-s_B)-o(1).
$$
Hay igualdad hasta $o(1)$ si $c\ge1/2$. El punto delicado consiste en mantener la uniformidad cuando las decisiones dependen de la muestra. Se usa una criba sobre los residuos, un control de colisiones dentro de cada bloque y un muestreo auxiliar de segmentos. Al cambiar de escala, el peso $[1-(1-\beta)^d]/\beta$ disminuye para cada multiplicidad $d$. Esa monotonía permite encadenar los bloques.

En $c=9/25$, una asignación con hasta $n/50000$ huecos debe coincidir con la muestra en una masa alta menor que $0,021672$ para $n$ suficientemente grande, en ese mismo suceso de alta probabilidad. Deberá cambiar más del **96,87 % de la masa recíproca de los primos mayores que la raíz**. La referencia es $\log 2+o(1)$. Esta cantidad no mide el número de primos ni el progreso del proyecto. La afirmación admite que haya soluciones muy excepcionales.

[La revisión ciega R74](research/reviews/retencion/informe.md) no formuló objeciones matemáticas. El [control finito](research/packets/adaptativa/verificar.py) incluye 175 promedios, 512 segundos momentos y 35 420 comparaciones entre elecciones y filas. El control adversario invierte el orden de dos probabilidades. Los cálculos y la revisión de IA dejan pendiente la verificación formal de la prueba asintótica.

Otro [argumento escrito](research/packets/extension/informe.md) fija de antemano la franja aleatoria de exponentes entre $0,36$ y $0,51$. Predice un $23,058\ldots\%$ de huecos incluso al optimizar después el resto. Su [revisión R73](research/briefs/opinion/promedio.json) quedó interrumpida sin dictamen. No lo usamos como premisa en el resultado anterior.

## 3. Qué sigue abierto en los solapamientos

| Pregunta | Avance y límite |
|---|---|
| ¿Hay concentraciones compatibles con $0,36$? | [B-63](research/packets/comun/informe.md) extrae seis posiciones y siete primos, uno común, con [revisión escrita](research/reviews/comun/informe.md). Para [B-69](research/packets/hexagonos/informe.md), [R69](research/reviews/capas/informe.md) precisa que en el recuento de la cola se usan todos los primos ancla de la posición, de modo que aportan $z(z-1)$. La comparación con el azar deja libre el caso adversario. |
| ¿Qué significaría una pérdida sublineal? | [B-58](research/packets/rectangulos/informe.md) exige una misma tabla con seis proyecciones. [B-61](research/packets/colineales/informe.md) descarta los cierres colineales frecuentes para la medida de filas, fijada la familia de bloques. El recuento sin pesos requiere celdas diádicas completas. Véanse [R58](research/reviews/cuadro/informe.md) y [R61](research/reviews/ternas/informe.md). No se han excluido los cierres no colineales. |
| ¿Bastan las pruebas restringidas? | [Las señales con signos](research/packets/armonicosp/informe.md), [las tablas de costes](research/packets/acopladas/informe.md) y [los predictores de desplazamientos](research/packets/adversaria/informe.md) tienen controles finitos. Mantienen abiertas la estimación de la pérdida y la revisión matemática. |

El [control de vías](research/pathways/control-2648.md) mantiene abiertas tres premisas suficientes. La primera consiste en acotar el exceso de solapamiento, la segunda en demostrar que cierta unión en una fila alcanza un octavo y la tercera en conseguir una pérdida lineal uniforme en una franja. Se evita seguir generando ciclos locales sin una nueva restricción que se pueda cobrar en la cuenta global.

## 4. Cómo comprobar este corte

* [Auditoría del proyecto](AUDITORIA.md). Se verificaron 1110 teoremas públicos en 218 módulos, con los axiomas estándar. Para reproducir la comprobación y los controles finitos se ejecuta `bash verificar.sh`.
* [Comprobación de Mining Science](research/lean/218-serial.log). Se ejecutó `leanchecker` con [un proceso por módulo](research/lean/replay_serial.py), ya que el modo agrupado dio un fallo de segmentación. Las 36 declaraciones seleccionadas pasaron la auditoría adicional de axiomas. No hay un puente formal que convierta la condición de catorce en una prueba de alguna de las preguntas abiertas.
* [Nueve revisiones](research/reviews/comprobar.py). Cada manifiesto congelado, texto y recibo de repetición se comprueba por separado. Los dictámenes que señalan objeciones también se conservan. Por ejemplo, la [revisión de la escalera](research/reviews/escalera/informe.md) observó una dependencia que faltaba en el paquete. El recuento orientado de Lean se demostró directamente.
* [Cuaderno](Erdos688.ipynb). Las secciones 35 a 37 reproducen las constantes, un ciclo con clases concretas y el promedio de los segmentos. Las pruebas asintóticas requieren los archivos del proyecto.
* [Búsqueda de antecedentes](research/prior_work/revision-2647.md), [mapa de lemas](research/maps/688_map.md) y [registro de intentos](research/attempts.tsv). Algunas fuentes no fueron accesibles. El registro usa la duración observada por Orca cuando está disponible. Las estimaciones de tiempo de los agentes dentro de sus informes pueden ser inexactas.
