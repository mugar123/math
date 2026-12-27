# Ronda 23 · Qué bastaría para mejorar el exponente

**26 de diciembre de 2026.** El problema de Erdős 688 sigue abierto. La cota universal verificada aquí es $\limsup\varepsilon_n\le 1/e$. La contribución principal de esta ronda es demostrar en Lean el paso desde una condición combinatoria sobre listas hasta el exponente, con el control de los errores incluido. No sabemos construir las listas que exige el teorema.

## 1. La afirmación pendiente

Tomemos $P_n$ como los primos entre $n^{0{,}37}$, excluido, y $n^{0{,}495}$, incluido. Sea $\alpha=n^{-1/300}$. Para cada tamaño suficientemente grande queremos encontrar una lista $M_p$ de exactamente $\lfloor\alpha p\rfloor$ clases distintas en cada primo. Fijada la familia de listas, otra persona puede escoger cualquier parte $A$ de los primos de masa $\sum_{p\in A}1/p\le 0{,}3\alpha$ y cualquier clase $b_p\in M_p$ por primo de esa parte. Para cada entero $x$ del intervalo $[1,n]$ se cuenta el número $D_A(x)$ de aciertos.

Se quiere que, para **todas** esas decisiones, se cumpla
$$
 d\sum_{x=1}^n \binom{\max(0,D_A(x)-1)}{2}\le n^{99/100}.
$$
Esta es la definición [Lists](MenuData.lean). Con dos aciertos un entero aporta cero. Tres aciertos aportan uno y cinco aportan seis. El problema es evitar que muchas parejas queden concentradas en pocos enteros.

## 2. Qué se ganaría

| Si existiesen las listas para todo tamaño grande | Consecuencia demostrada en [MenuTarget](MenuTarget.lean) |
|---|---|
| Con $d=24$ | $\limsup\varepsilon_n<0{,}3676258<1/e$ |
| Con $d=49$ | $\limsup\varepsilon_n<0{,}3598931<0{,}36$ |

[MenuCapacity](MenuCapacity.lean) obtiene el límite superior $\exp(-1-s^2/2+1/d)$, con $s=\log(99/74)$, para $d>0$ si ese límite es menor que $0{,}37$ y se cumple la condición. La primera columna de la tabla sigue siendo una hipótesis en los dos casos.

**Lo que ya se puede afirmar para toda familia.** En el corte $0{,}36$ y para $n$ grande, si una elección libre de clases deja como máximo $297n/10^6$ huecos, entonces cada familia de listas de esos tamaños admite una violación estricta del tope con 49. El teorema [translated49](MenuTarget.lean) permite obtener las clases que lo violan de la asignación original, sumando un **mismo** entero $0\le j\le\lfloor n^{0{,}995}\rfloor$ a sus residuos y conservando una parte de los primos. Es una condición necesaria que tendría que satisfacer incluso una cobertura completa.

## 3. Qué se ha demostrado desde la ronda anterior

* [B-181](research/packets/criba_lean/informe.md) elimina la hipótesis de criba en la selección de un traslado. Compara las frecuencias $k/p$ con nodos de una malla y aplica dos veces la identidad de Parseval. La [lectura independiente](research/statement_checks/lectura23/contraste.md) aclara el alcance de la condición de signo.
* [B-187](research/packets/margen_lean/informe.md) verifica el margen normalizado, incluidos los suelos de los tamaños de las listas y el límite del número de primos de la banda. Luego compara la pérdida con la capacidad de cubrir todo el intervalo. El [segundo contraste](research/statement_checks/lectura23b/contraste.md) coteja supremos, cuantificadores y constantes.
* [B-186](research/reviews/grados/alcance.md) mejora otra condición escrita de la [ronda 22](RONDA_22.md). En un problema de selección mucho más dispersa, para el máximo $J$ de posiciones de grado tres con las restricciones de la ecuación (11), una cota $J\le(1/37+o(1))n^{0{,}243}$ bastaría para bajar de $0{,}36$. Ese tope está abierto. Es un criterio diferente del de la tabla.

## 4. Qué enseña el muestreo

En [B-189](research/packets/soporte_critico/alcance.md) se elige independientemente cada primo de $(n^u,n^v]$ con probabilidad $\beta=n^{-(1-v)/2}$. La persona que trata de acumular solapamientos ve la muestra y puede elegir cualquier clase en los primos que utilice. Se registran posiciones con exactamente tres aciertos. Cada pareja de primos se utiliza como máximo una vez, cada producto en una pareja debe superar $n\beta\log n$ y cada primo $p$ tiene un presupuesto $\kappa\log(v/u)n^v/p$ para el número de registros que lo contienen. $\kappa$ es una constante positiva fijada de antemano.

Cuando $4u\ge1+v$, si las clases de la banda completa pudiesen tener pérdida $o(n)$, en casi todas las muestras se podrían utilizar casi todos esos presupuestos en conjunto. Bastaría demostrar una fracción fija de déficit para una sola $\kappa$ y una parte de las muestras. El [teorema (1)](research/packets/soporte_critico/informe.md) precisa qué probabilidades de éxito son suficientes. Con $u=0{,}368$ y $v=0{,}3681$ el número de primos de la muestra es del orden de $n^{0{,}05215}/\log n$. El reto es controlar a la vez todas las decisiones en una muestra.

Para la banda ancha $(0{,}37,0{,}495]$ sí hay un coste por parejas pequeñas. Tras descontarlo, con $\kappa=5/2$ bastaría que el máximo de registros fuese $\le(1/38+o(1))n^{0{,}2425}$ con la probabilidad requerida para bajar de $0{,}36$. Ese tope está abierto. Es importante distinguir los tres cálculos.

| Problema que queda por demostrar | Condición suficiente para $<0{,}36$ | Deducción |
|---|---|---|
| Listas de §1 | $49\sum B(D_A(x))\le n^{0{,}99}$ para toda selección admisible | Lean |
| Selecciones y separaciones de [B-186](research/reviews/grados/alcance.md) | $J\le(1/37+o(1))n^{0{,}243}$ | Escrita revisada |
| Muestras con capacidades de [B-189](research/packets/soporte_critico/alcance.md) | $J(C)\le(1/38+o(1))n^{0{,}2425}$ con la probabilidad de (2) | Escrita revisada |

## 5. Qué se puede reconstruir a partir de las parejas

En [B-184](research/packets/emparejadas/alcance.md), para la subbanda $(0{,}38,0{,}3801]$, se pueden imponer condiciones nuevas antes de buscar un tope. Fijado un primo, agrupamos los dos compañeros que tiene en cada terna. En al menos el 99 % de los grupos de cuatro de sus parejas, conocer las clases de los ocho compañeros basta para identificar la clase del primo central. Si están dadas las ternas, aun sin las posiciones, basta identificar un conjunto apropiado de hasta $n^{0{,}062}$ primos activos con sus clases para recuperar todas las clases activas.

El [contraejemplo del revisor](research/reviews/estrellas/informe.md#7-intento-de-falsación-con-cuatro-centros-y-un-exterior-común) muestra un límite de la deducción local. Con $n=10^{32}$ y las mismas 28 clases exteriores hay dos elecciones simultáneas para las cuatro centrales que pasan las pruebas locales. El ejemplo incumple el grado mínimo y el recorte de extremos de la reducción completa.

## 6. Otros tres resultados escritos y revisados

* [B-188](research/packets/restriccion/alcance.md) permite estudiar la concentración en intervalos más cortos, donde cada pareja acierta como máximo una vez. Una variante mide posiciones de grado tres en longitud $n^{0{,}735}$ y otra un coste de raíz en longitud $\lfloor\sqrt n/\log n\rfloor$. Los máximos de llegada siguen abiertos.
* [B-191](research/reviews/rotaciones/alcance.md) permite listas con una pendiente invertible por primo en la banda ancha, elegida antes de las clases y de las rotaciones. Se demuestra una cota para la contribución de cuatro frecuencias. El tope sobre las ternas con separación entre los índices de las opciones sigue pendiente.
* [B-185](research/packets/primer_libre/alcance.md) mejora el cálculo bajo **ofertas aleatorias escasas** para primos mayores que la raíz. A corte $0{,}36$, con todos los primos y hasta $n/50000$ huecos, si se utilizan ofertas de masa recíproca al menos $0{,}02182$, la parte que viene de primos por encima de $n^{3/4}$ debe tener masa menor que $0{,}0012$ con probabilidad tendente a uno. La restricción de ofertas es esencial.

## 7. Verificación y alcance

* [Auditoría de Lean](AUDITORIA.md) de 1.789 teoremas públicos en 344 módulos con Lean 4.36.0, incluidos 78 teoremas de 14 módulos nuevos. Se admitieron únicamente los axiomas habituales de elección clásica, cocientes y extensionalidad proposicional. La [reproducción serial](research/lean/344-serial.log) comprobó los 344 módulos y auditó aparte las dependencias de 503 declaraciones seleccionadas. La correspondencia con los enunciados se revisó por separado.
* Las secciones 85 a 90 del [cuaderno](Erdos688.ipynb) reproducen dos márgenes condicionales, los pesos del muestreo, un fallo de monotonía y el ejemplo de dos soluciones, entre otros controles. Se ejecutaron las 90 celdas de código entre las 182 celdas del cuaderno. Los ejemplos no demuestran las afirmaciones asintóticas.
* La ejecución completa de `bash verificar.sh` incluyó 127 paquetes finitos y 30 programas independientes de revisión. Después de añadir el control del autor de B-190 y la revisión de B-188, se repitió el tramo de controles de investigación. Pasaron 128 paquetes, 52 cotejos de manifiestos, ocho pruebas de coordinación y 31 programas independientes de revisión. Las fuentes de Lean fueron idénticas en las dos comprobaciones.
* [Estado matemático](docs/STATE.md) v35, prioridades 6, catálogo 58. El [borrador de recuperación](research/packets/recuperacion/informe.md) está pendiente de revisión independiente en esta entrega. Tampoco se usan para la decisión los trabajos en curso sobre muestras con cuaternas de parejas, recuperación en Lean ni los §§7–8 del dictamen de segmentos.
* La revisión matemática y de los enunciados ha usado agentes de Codex y Claude Code. En las consultas a Claude se solicitó Opus 5.6. Algunos registros de uso incluyen también modelos auxiliares de la familia Opus.

[Ronda anterior](RONDA_22.md) · [Procedimiento](docs/research/agent-procedure.md) · [Objetivo principal](docs/research/bottleneck-brief.md)
