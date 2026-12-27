# Undécima ronda · Qué se puede deducir sin conocer las clases

**26 de diciembre de 2026.** Las dos preguntas de [Erdős 688](https://www.erdosproblems.com/688) siguen abiertas. La mejor cota general verificada en esta investigación es $\limsup\varepsilon_n\le 1/e$. La mejoría de esta ronda se refiere a cómo tendrían que ser las coberturas si existieran.

## 1. Un límite para las elecciones de los primos altos

Elijamos un residuo $a_p$ por primo $n^c<p\le n$. Un **centro** de $p$ es un entero $C$ entre 1 y $n$ con $a_p\equiv C\bmod p$. Cualquier clase admite alguno. La restricción interesante aparece cuando varios primos se deben servir de los mismos centros.

Sea $D(x)$ el número de aciertos en $x$ y llamemos $W=\sum_{x\le n}(D(x)-1)_+$ al número de aciertos que se repiten después del primero. Supongamos disponibles todos los primos entre $n^{0,37}$ y $n^{0,40}$ y entre $n^{0,70}$ y $n^{0,85}$. Para estos últimos dividamos cada bloque $(Q,2Q]$, con $Q$ potencia de dos, en $\lceil n^{0,04}\rceil$ intervalos de igual longitud. Permitimos elegir en cada intervalo una lista propia de hasta $b$ centros, siendo $b$ un entero fijo. Se pueden elegir las listas después de ver todas las clases. Denotemos por $m$ la suma de $1/q$ de los primos altos que se pueden explicar así.

La [prueba escrita B-95](research/packets/dilataciones/informe.md), con [revisión independiente](research/reviews/intervalosaltos/informe.md) y [precisiones](research/packets/dilataciones/alcance.md), obtiene
$$
m\ \ll_b\ (W/n)^{1/3}+o(1).
$$

En particular, si $c\to1/e$ y la proporción de huecos tiende a cero, $W=o(n)$ por recuento. La parte de la masa alta que se puede explicar con esas listas tiende a cero, mientras que la masa disponible tiende a $\log(17/14)$. Una elección por tramos de esta forma no puede servir. La restricción sigue permitiendo una elección distinta para cada primo si los centros varían lo bastante.

La prueba identifica aciertos simultáneos en **los mismos enteros**. Tomamos una fila alta $x=C+dq$, donde $d$ recorre un intervalo de tamaño comparable con $n/q$. Al variar $q$, la gran criba da suficiente contacto con las filas bajas. Para que esas coincidencias cuesten poco habría que concentrarlas. Una estimación del tercer momento de las filas altas lo impide, usando que cada intervalo de primos comparte centros. Ahí se pierde la generalidad.

## 2. Un solo intento por primo

Antes de conocer el residuo de cada primo anunciado se propone uno. Se revela el verdadero valor después de cada turno, incluso si se falló. Los primos pueden aparecer en cualquier orden, una sola vez cada uno. La regla de [B-85](research/packets/orden/informe.md) y su mejora de [B-88](research/packets/precios/informe.md) no precisan ningún dato auxiliar sobre la asignación. Las [precisiones sobre el primer cálculo](research/packets/orden/alcance.md) y [sobre el segundo](research/packets/precios/alcance.md) recogen las observaciones de [R85](research/reviews/lectura/informe.md) y [R88](research/reviews/frontera/informe.md).

Se mide cada primo con peso $1/p$. La tabla muestra **el porcentaje mínimo de la masa total de primos que se acertaría** para $c=0,36$ y $n$ suficientemente grande si se cumple la condición de huecos. El porcentaje de trabajo en Kanvas mide otra cosa.

| Condición | Primera regla | Regla por niveles |
|---|---:|---:|
| Se cubren todos los enteros | Más de 95,76 % | Más de 97,88 % |
| A lo sumo $n/50000$ huecos | Más de 95,72 % | Más de 97,22 % |

Para entender las cifras llamemos $h$ al número de huecos, $s=\log(1/c)$ y $z=h/n$. Si $c$ está separado de cero el peso total es $s+o(1)$ y $W/n=s-1+z+o(1)$. La primera regla da una masa de errores de hasta $2W/n+z\log_2(1/z)+o(1)$, con el término logarítmico nulo si no hay huecos. La nueva regla obtiene a la vez, para cada entero fijo $j\ge1$,
$$
\sum_{p:\,\widehat a_p\ne a_p} \frac1p
\le s-1+\frac{2}{j}\left(s-1+2^j z\right)+o(1).
$$
Tomando $j=8$ se obtiene la segunda fila. Si $z=o(1)$, primero se toma el límite con $j$ fijo y después se hace crecer $j$. Para $c=0,36$ la fracción de acierto tiene límite inferior al menos $1/\log(25/9)=0,9788075944\ldots$ La convergencia de la garantía puede ser lenta. Ni este cálculo ni la [prueba de optimalidad para particiones abstractas](research/packets/precios/alcance.md) deciden si existe una cobertura por primos.

En [B-89](research/packets/secuencia/informe.md) se pasa de una regla válida para cada orden a una descripción mediante un subconjunto sin ordenar de las respuestas. [R89](research/reviews/codificacion/informe.md) revisó la primera versión. La [combinación posterior con B-88](research/packets/secuencia/alcance.md) permite usar respuestas de masa a lo sumo $0,021651248+o(1)$ en el caso de $0,36$ con $o(n)$ huecos. El procedimiento de reconstrucción puede requerir enumerar todas las extensiones.

## 3. Qué comprobó Lean

Se añadieron 17 módulos. Las declaraciones de la tabla son resultados **finitos**. No incluyen la transferencia asintótica de las estimaciones a los primos.

| Archivos | Alcance |
|---|---|
| [Primeras retiradas](ProposalFirst.lean), [puntuación](ProposalScore.lean) y [rondas](ProposalRounds.lean) | Bajo las hipótesis explícitas de etapas e interferencias, se controla el coste y se selecciona una etapa de pérdida pequeña. Las cuatro desigualdades de `numerical` dan $r+t<0,023287$. |
| [Partida](ForecastPlay.lean), [balance](ForecastBalance.lean), [precios](ForecastLedger.lean) y [prueba por fila](ForecastTest.lean) | Se descuentan las posiciones recién cubiertas y se limita el precio de cada fila pendiente. |
| [Hipótesis](ForecastMenu.lean), [cota](ForecastResult.lean) y [elección](ForecastChoice.lean) | Para todo menú finito ordenado y admisible se construye una regla que usa solo respuestas anteriores y cumple la desigualdad finita de B-85. El orden de los menús se fija en los datos de Lean. La prueba formal no incluye la complejidad computacional ni la independencia del orden futuro. |

En B-88 la desigualdad más fuerte se ha revisado por escrito. Su formalización se sigue en B-90. El [control serial](research/lean/239-serial.log) reprodujo 239 módulos y comprobó los axiomas de 75 declaraciones seleccionadas. La [auditoría completa](AUDITORIA.md) comprueba por separado la lista de teoremas del proyecto. Ninguna de estas comprobaciones cierra el enunciado de Erdős.

## 4. Qué permanece abierto

* La [prueba sobre traslaciones afines por tramos](research/packets/adversario/informe.md), [revisada en R87](research/reviews/cuatro/informe.md), exige intersecciones tras ciertas transformaciones de una cobertura casi completa. Las [hipótesis](research/packets/adversario/alcance.md) importan porque un acierto transformado puede corresponder a posiciones originalmente distintas.
* La [revisión bibliográfica](research/prior_work/proyecciones-y-prediccion.md) incluye la reproducción en Lean de 25 módulos de Watson, ajenos al recuento del proyecto. Las propuestas sobre [pasos arbitrarios](research/packets/arbol/informe.md) y [filas de primos](research/packets/alturas/informe.md) siguen pendientes de revisión. R92 y R94 se interrumpieron por avisos de seguridad sin dictamen. [B-93](research/packets/truncados/informe.md) estudia un sesgo en subconjuntos de etiquetas y tampoco da una cota lineal.
* Siguen faltando una cota suficientemente pequeña para el exceso de parejas, una unión de tamaño al menos $L/8$ en las filas o un coste lineal de solapamiento para clases libres. Son vías alternativas del [mapa de investigación](research/maps/688_map.md). Incluso llegar a $0,36$ no decidiría por sí solo si $\varepsilon_n$ tiende a cero.

El [cuaderno](Erdos688.ipynb) contiene 43 celdas de código ejecutadas, incluidas las comprobaciones de las reglas y los ejemplos de particiones que fuerzan errores. Los [controles finitos](research/comprobar.py) y el [cotejo de revisiones](research/reviews/comprobar.py) son reproducibles por separado.
### Reproducción

La [auditoría](AUDITORIA.md) terminó con **1243 teoremas públicos en 239 módulos**. El control completo también reprodujo 50 paquetes finitos, incluido el control de C-13 que se incorporó mientras se ejecutaba, y comprobó los 18 cotejos archivados hasta R95. Los ensayos de la ronda siguiente que ya aparecen en el tablero y la carpeta de investigación conservan el estado indicado en sus respectivas fichas.
