# Erdős 688 · Segunda ronda

**22 de diciembre de 2026** · [Plan y fuentes](README.md) · [Primera ronda](RONDA_01.md) · [Auditoría de Lean](AUDITORIA.md) · [Cuaderno](Erdos688.ipynb)

**El caso de tres centros está demostrado.** Si cada primo entre $n^{0.36}$ y $\sqrt n$ elige la clase de uno de tres centros comunes de $[0,n]$, queda sin cubrir al menos el **0,9671495 %** de los enteros para todo $n$ suficientemente grande. Los primos mayores que $\sqrt n$ pueden elegir sus clases libremente.

**El caso general sigue abierto.** La cota demostrada para residuos arbitrarios es $\limsup\varepsilon_n\le 1/e\simeq 0.36787944$. Para llegar a $0.36$ se han identificado varias condiciones suficientes. Ninguna de sus hipótesis pendientes se da por cierta. Incluso demostrar $0.36$ dejaría abierta la cuestión de si $\varepsilon_n\to0$ y la de su orden de magnitud.

Kanvas registra 24 de 27 tareas verificadas (88,9 %) al cierre de esta ronda. Cada tarea cuenta una vez, desde formular un enunciado hasta demostrar un resultado. No hay un porcentaje matemático fiable de la solución. El usuario ha delegado en el orquestador la activación de YOLO y la aceptación de entregas tras revisarlas.

## 1. Qué hace falta para excluir una cobertura

Para $n\ge2$ y $c>0$ se elige una clase $a_p$ por cada primo $n^c<p\le n$. Una cobertura alcanza todos los enteros de $[1,n]$. Sea $\varepsilon_n$ el supremo de los exponentes para los que existe cobertura, con la convención de [RealBridge.lean](RealBridge.lean). La condición $n^c<p$ es estricta.

La cota clásica sale de sumar capacidades. Para $0<c<1$ fijo se tiene $\sum_{n^c<p\le n}\lceil n/p\rceil=(\log(1/c)+o(1))n$. Por tanto $c>1/e$ impide una cobertura para $n$ grande. El proyecto da una demostración local en [Baseline.lean](Baseline.lean).

En lo sucesivo fijamos $c=9/25$. Sean $P$ todos los primos admisibles y $Q$ los de $P$ hasta $\sqrt n$ inclusive. Llamaremos pequeños a los primos de $Q$. En cada entero $m$, las cantidades $t_m,d_m$ cuentan los aciertos de $P,Q$, respectivamente. Usamos $x_+=\max(x,0)$ y

$$
\begin{aligned}
U&=\#\{m:t_m=0\}, & C&=\sum_{p\in P}\lceil n/p\rceil,\\
W&=\sum_m(t_m-1)_+, & T&=\sum_m d_m(d_m-1),\\
E_4(H)&=\sum_{m\in H}(d_m-4)_+(d_m-1)_+, & E_4&=E_4([1,n]).
\end{aligned}
$$

Tenemos $W=\sum_m t_m-n+U\le C-n+U$. Cada par ordenado de primos pequeños distintos impone una clase módulo $pq$ por el teorema chino del resto. El error total de redondeo es a lo sumo $\pi(\sqrt n)^2=o(n)$. Eliminar la diagonal cuesta $o(n)$. En [BandLimit.lean](BandLimit.lean), [BandProducts.lean](BandProducts.lean) y [PairLimit.lean](PairLimit.lean) se obtiene, uniformemente en las clases,

$$
T/n\to \log^2(25/18),\qquad C/n\to\log(25/9).
$$

Para cubrir, se puede perder por solapamiento a lo sumo $(0.0216512475\ldots+o(1))n$ incidencias. Como $T\le4W+E_4$, una cobertura exigiría

$$
E_4/n\ge\log^2(25/18)-4(\log(25/9)-1)+o(1)=0.021309931889\ldots+o(1).
$$

Con constantes racionales, Lean da $E_4+4U\ge0.0213099n$ para $n$ suficientemente grande. La hipótesis de B-01, $E_4\le0.020n$, sería suficiente. Falta demostrarla o sustituirla por otra estimación.

## 2. Un resultado general que no presupone cobertura

Para toda elección de las clases y $n$ suficientemente grande, [RedundancyBound.lean](RedundancyBound.lean) demuestra

$$
W\ge\frac{n^{23/25}}{768\log n}.
$$

La idea es tomar $y=\lfloor n^{9/25}\rfloor$ y los $s$ primos de $(y,2y]$. Si $T_y$ cuenta sus pares ordenados, cada par se encuentra al menos $\lfloor n/(4y^2)\rfloor$ veces. Un mismo triple solo se puede encontrar en una posición, porque el producto de tres primos admisibles supera $n$. Cauchy aplicado con pesos iguales a las incidencias redundantes da $T_y^2\le W(s^3+2T_y)$. Las estimaciones de [Dyadic.lean](Dyadic.lean) y [Redundancy.lean](Redundancy.lean) completan la desigualdad. Esta pérdida es sublineal. El argumento de capacidad por sí solo requeriría una pérdida lineal con constante mayor que $\log(25/9)-1$.

## 3. De uno a seis centros

Un centro es un entero $b\in[0,n]$. Un primo que elige ese centro usa $a_p\equiv b\pmod p$. Los centros pueden cambiar con $n$ y cada primo puede elegir cualquiera de ellos. Las cotas siguientes rigen para $n$ suficientemente grande. En todas las filas son libres los primos que exceden el límite indicado.

| Máximo de centros | Primos sujetos a la condición | Fracción mínima de huecos | Fuente formal |
|---:|---|---:|---|
| 1 | $n^{0.36}<p\le\sqrt n$ | 5,4331193 % | [FewColors.lean](FewColors.lean) |
| 2 | $n^{0.36}<p\le\sqrt n$ | 2,3084647 % | [FewColors.lean](FewColors.lean) |
| **3** | $n^{0.36}<p\le\sqrt n$ | **0,9671495 %** | [FewColors.lean](FewColors.lean) |
| 4 | $n^{0.36}<p\le\sqrt n$ | 0,2402862 % | [FewColors.lean](FewColors.lean) |
| 5 | $n^{0.36}<p\le n^{0.64}$ | 0,0731 % | [Eleven.lean](Eleven.lean) |
| 6 | $n^{0.36}<p\le n^{0.64}$ | 0,0067 % | [SixCenters.lean](SixCenters.lean) |

Las primeras demostraciones de [ThreeCenters.lean](ThreeCenters.lean) y [FourCenters.lean](FourCenters.lean) se conservan. El argumento que sigue refuerza sus garantías y la de dos centros de la primera ronda.

**Pares del mismo centro.** Coloreamos cada primo pequeño según su centro. Fuera de los centros hay como máximo dos aciertos de cada color. En caso contrario, tres primos distintos dividirían la diferencia no nula $m-b$ de módulo a lo sumo $n$. Si $S$ cuenta pares ordenados pequeños del mismo color, Cauchy sobre las sumas recíprocas por color y el recuento de pares dan $kS\ge0.107914922n$ para $k$ colores y $n$ grande. Véase [ColorTight.lean](ColorTight.lean).

**Pares que cruzan el corte.** Para $b\in(0.36,0.5]$ y $N$ franjas, ponemos $v_i=b+(0.64-b)i/N$. Para cada $i=0,\ldots,N-2$ contamos coincidencias entre primos con exponentes en $(0.36,\min(b,1-v_{i+1})]$ y $(v_i,v_{i+1}]$. Así $pq\le n$. Se cuenta una sola orientación. La suma $R$ de esos recuentos para $b=1/2,N=128$ cumple $R\ge0.04405n$. El certificado usa $\log(x/y)\ge2z+2z^3/3$ para $x\ge y>0$ y $z=(x-y)/(x+y)$. Los detalles están en [Staircase.lean](Staircase.lean) y [StairNumbers.lean](StairNumbers.lean).

**Costo por posición.** Cuando ningún color supera dos aciertos, $d\le2k$ y el número $s$ de pares del mismo color satisface $s\le d$. Para $d\ge2$ se tiene

$$4k(d-1)-d(d-1)-(2k-1)d=(d-2)(2k-d)\ge0.$$

Si $d\le1$ no hay pares pequeños. Cada acierto grande participa en a lo sumo $2k$ pares cruzados. Al sumar se obtiene

$$T+(2k-1)S+2R\le4kW+o(n).$$

La pérdida en un conjunto excepcional de hasta $K\sqrt n$ puntos, con $K$ fijo, es $o(n)$ por [Energy.lean](Energy.lean) y [Crowded.lean](Crowded.lean). La razón aritmética es que dos puntos distintos comparten como máximo dos primos admisibles. En particular, el argumento admite excepciones mucho más numerosas que los propios centros. La cota de huecos también da una cota inferior sobre la suma de las capacidades $\lceil n/p\rceil$ de los primos que deban cambiar de clase para obtener cobertura.

**Seis centros.** La hipótesis más fuerte controla además los primos entre $\sqrt n$ y $n^{0.64}$. Fuera de los centros, si $j$ y $k$ son los números de aciertos pequeños y de la segunda franja, entonces $j+k\le12$. Un color con un acierto de la segunda franja no puede tener dos pequeños, ni dos de la segunda franja. Esto da $s+2k\le12$. La desigualdad puntual con $X\le jk$ pares cruzados es

$$13j(j-1)+178X+341s\le708(j+k-1)_+.$$

El cuaderno comprueba los 70 casos de grados admisibles. Lean verifica también el paso a la suma y los errores asintóticos.

## 4. Qué concentración necesitaría una cobertura arbitraria

**Once incidencias.** Para cada $K$ fijo, con $n$ suficientemente grande, una cobertura requeriría más de $K\sqrt n$ puntos con al menos once aciertos de primos hasta $n^{0.64}$. En esos puntos hay además al menos tres aciertos a cada lado del corte $n^{0.445}$ al contar todos los primos admisibles. Esto vale incluso si $U<0.000731n$. La constante proviene de la partición con $b=89/200,N=64$, que fuerza al menos $0.0622n$ coincidencias cruzadas. Véase [Crowded.lean](Crowded.lean).

**Triples distintos.** En la fila de un primo pequeño $p$ que acierta en $m$, contamos como seguidores los primos pequeños mayores que $p$ que aciertan allí y los grandes que aciertan y forman con $p$ un par de la partición de la sección 3. Si $w_p(m)$ es su número, $Z_m=\sum_p\binom{w_p(m)}2$ cuenta triples sin repetir. El primo mínimo determina la fila y el producto de los tres supera $n$, por lo que un triple no puede repetirse en otra posición.

Para $X_m$ pares cruzados en $m$, [RowOrder.lean](RowOrder.lean) y [RowCost.lean](RowCost.lean) dan

$$73d_m(d_m-1)+199X_m\le27Z_m+448(t_m-1)_+.$$

Se puede truncar $27Z_m$ por el lado izquierdo. Fuera de un conjunto arbitrario de a lo sumo $K\sqrt n$ puntos, una cobertura exigiría una suma truncada de al menos $6.943976n$. En particular hacen falta **al menos $0.257184n$ triples distintos**. Véanse [RowTriples.lean](RowTriples.lean) y [TripleBound.lean](TripleBound.lean).

**Conjuntos pequeños.** Para todo $b<133/220\simeq0.604545$ fijo y $n$ suficientemente grande, cualquier elección de los residuos cumple

$$|H|\le n^b\quad\Longrightarrow\quad E_4(H)\le0.019395n.$$

Este resultado de [APMass.lean](APMass.lean) mejora el exponente $0.565$ obtenido con energía. La demostración separa los primos pequeños en $n^{0.435}$ y llama $j_m$ al número de aciertos de la franja inferior. Los pares de la franja superior aportan a lo sumo $0.019394n$. Basta acotar la suma de $d_m j_m$ en $H$.

Se recorren las posiciones de cada primo pequeño $q$ en bloques de escala $R=\lfloor n^{0.435}\rfloor$ de la fila. Si $A$ son los índices de $H$ en un bloque, las demás clases inducen progresiones en esos índices. Una diferencia positiva entre índices que represente dos primos distintos adicionales exigiría que el producto de esos dos y $q$ dividiera una diferencia menor que $n$. El argumento de [Varnavides.lean](Varnavides.lean) basado en Roth convierte la densidad en diferencias de progresiones de tres puntos.

[ChainCount.lean](ChainCount.lean) y [KatzTao.lean](KatzTao.lean) demuestran la desigualdad de [Katz y Tao sobre tres proyecciones](https://arxiv.org/abs/math/9906097) en la forma $\#\mathrm{pasos}(A)^6\le|A|^{11}$. Combinada con la cota trivial de longitud, permite pagar un término proporcional a $R^{5/11}|A|$ y una fracción arbitrariamente pequeña de la longitud total. La suma de $|A|$ sobre las filas es $\sum_{m\in H}d_m\le\sqrt{2n|H|}$. Se obtiene $o(n)$ cuando

$$\frac{87}{200}\frac5{11}+\frac{1+b}{2}<1,$$

que equivale a $b<133/220$. Así, el exceso que exige una cobertura no puede concentrarse enteramente en tan pocos puntos.

**Lo que falta.** [APModerate.lean](APModerate.lean) aplica esa cota a los grados altos. Como $\sum d_m^2\le2n$ para $n$ grande, hay a lo sumo $2n^{1-2(0.198)}$ puntos con $d_m\ge n^{0.198}$. Para cubrir tendría que cumplirse

$$E_4(\{m:5\le d_m<n^{0.198}\})\ge0.0019149n.$$

Bastaría probar que ese mismo término es como máximo $0.00191n$ en toda cobertura hipotética para $n$ grande. **Falta la cota superior completa.** La pequeña diferencia entre estos dos números es el margen elegido para obtener una contradicción.

## 5. Una pregunta local que bastaría para llegar a 0,36

Tomemos un entero $L$ y un primo $p\le L$ con $L^9<p^{16}$. Para cada primo $p<q\le L$ elegimos una clase cualquiera módulo $q$. Sea $V$ la unión de esas clases dentro de $[1,L]$ y $F(L,p)=\sum_{p<q\le L}\lfloor L/q\rfloor$, sumando sobre todos esos primos.

> **Hipótesis abierta [LocalUnion](LocalProblem.lean).** Para todo $L$ suficientemente grande y todas las elecciones anteriores se cumple
> $$|V|\ge0.221F(L,p)-10^{-6}L.$$

La conclusión [$\limsup\varepsilon_n\le0.36$ bajo esta hipótesis](LocalReduction.lean) sí está demostrada. Para cada $p\in Q$ se toman las primeras $L=\lfloor n/p\rfloor$ posiciones de su clase. Al renumerarlas, cada $q$ mayor impone una clase de índices porque $p$ es invertible módulo $q$. Además $p\le L$ y $L^9<p^{16}$. La suma de las uniones locales no supera $W$ porque en cada punto, entre los primos que aciertan, el mayor nunca contribuye como fila activa. Véase [LocalRow.lean](LocalRow.lean).

Por [LocalFloor.lean](LocalFloor.lean), $\sum_{p\in Q}F(\lfloor n/p\rfloor,p)\ge0.098007461n$ y la suma de las longitudes es como máximo $n$ para $n$ grande. Al restar el exceso de capacidad, la hipótesis dejaría al menos

$$\left(0.221\cdot0.098007461-0.000001-0.021651248\right)n=0.000007400881n$$

huecos. La versión con excepciones asigna a cada fila para la que **exista** una elección local que falle el peso $F(L,p)$. Una cobertura exigiría un peso total de esas filas de al menos $0.000033488n$. Bastaría una cota superior de $0.000033487n$. Esta reformulación permite intentar un resultado en promedio.


### 5.1. El umbral de la primera vía tiene que ser enorme

[LocalThreshold.lean](LocalThreshold.lean) demuestra la existencia de $L,p$ que **violan la desigualdad local** con $2^{110000}\le L\le2^{110032}$ y $L/2<p\le L$. El ejemplo finito no resuelve la proposición eventual, que permite un umbral mayor.

Si $p>L/2$, cada primo $q>p$ hasta $L$ puede escoger la clase del punto $\lfloor L/2\rfloor+1$. Esa clase contiene solo ese punto. Cada suelo vale uno. Si se cumpliera la desigualdad para todas las longitudes de ese intervalo y tomásemos como $p$ el primer primo por encima de $L/2$, resultaría

$$221000\pi(L)\le221000\pi(\lfloor L/2\rfloor)+L+1221000.$$

Si no hay primo en la mitad superior, la desigualdad también se cumple. Iterar 32 veces daría para $N=2^{110032}$ y $T=2^{110000}$

$$221000\pi(N)\le2N+221000(T+1)+32\cdot1221000.$$

Esto contradice $N\le110032\pi(N)$, consecuencia de las cotas elementales de Chebyshev $N\log2\le\psi(N)\le\pi(N)\log N$.

### 5.2. Una sola franja fija

Podemos eliminar el parámetro $p$ de la hipótesis a cambio de una exigencia de densidad. Llamemos $V_L$ a la unión en $[1,L]$ de una clase por cada primo $L^{3/4}<q\le L^{99/100}$.

> **Hipótesis abierta [OneEighth](FixedUnion.lean).** Para todo $L$ suficientemente grande y para todas las clases, $8|V_L|\ge L$.

Utilizamos solo las filas $n^{9/25}<p\le n^{3/7}$, con $L=\lfloor n/p\rfloor+1$. Se cumple $p^7\le n^3$ y por tanto $p^4<L^3$. Todos los primos de la franja fija son mayores que $p$ y menores que $L$. Al retirar la última posición perdemos a lo sumo un punto por fila. La suma de los suelos de estas filas dividida por $n$ tiende a $\log(25/21)>0.1743$, y el número de filas es $o(n)$. En Lean la hipótesis implica al menos **135 huecos por millón** para $n$ grande, y en consecuencia $\limsup\varepsilon_n\le 0.36$. La primera vía y esta son suficientes por separado.

### 5.3. Cota demostrada para cualquier elección

Sean $Q=\lfloor L^{3/4}\rfloor$ y $s=\pi(2Q)-\pi(Q)$. Para $L$ grande, todos los primos de $(Q,2Q]$ pertenecen a la franja fija. En cada bloque completo de $6Q$ enteros se encuentran tres términos consecutivos de cada clase, con diferencias distintas. Aplicamos la desigualdad de tres proyecciones a la intersección de la unión con cada bloque. Si tiene $A$ elementos, $s^6\le A^{11}$. Al sumar se obtiene

$$
|V_L|\ge\left\lfloor\frac{L}{6Q}\right\rfloor s^{6/11}
\ge\frac{L^{29/44}}{12(2\log L)^{6/11}}.
$$

[FixedBlocks.lean](FixedBlocks.lean), [FixedScale.lean](FixedScale.lean) y [FixedLower.lean](FixedLower.lean) verifican la demostración, incluida la consecuencia $|V_L|\ge L^b$ para cada exponente fijo $b<29/44$ y $L$ suficientemente grande. Esto supera lo que se puede obtener en cierto [modelo que olvida las diferencias exactas](concentracion/ronda2/union/modelos/barrera.md), que permite uniones de orden $L^{5/8}/\sqrt{\log L}$. La cota demostrada aún es sublineal.

En [FixedExample.lean](FixedExample.lean) se comprueba que con $L=64$ bastan cinco enteros para contener todas las clases escogidas. En la [búsqueda finita](concentracion/ronda2/union/ejemplos/README.md) se ven ejemplos mucho mayores de proporción inferior al octavo. Los certificados contienen un residuo por primo, comprobados por un segundo programa. Son ejemplos locales. No proporcionan una cobertura del problema de Erdős ni una sucesión infinita que refute OneEighth.

## 6. Por qué el recuento abstracto de pares deja una laguna

Dados pesos $w_i\ge0$ con máximo $0<t<1$, consideremos una ley de probabilidad en subconjuntos no vacíos que tenga marginales $w_i$ y probabilidades de inclusión por parejas $w_iw_j$ para $i\ne j$. [MomentBarrier.lean](MomentBarrier.lean) prueba que existe exactamente cuando $\sum_iw_i\ge1+t$.

La necesidad se obtiene condicionando a que falte un índice de peso máximo. Para la suficiencia se interpola entre dos medidas con los momentos correctos. La primera es el producto independiente al que se retira la masa del vacío. La segunda es $t^2$ veces el producto con probabilidades $w_i/t$, más masa $(1-t)w_i$ en cada singleton. La primera tiene masa a lo sumo uno y la segunda al menos uno.

Para $w_p=1/p$ y cada corte fijo $0<c<1/e$ se cumple el criterio para $n$ grande. El modelo permite que todas las posiciones tengan algún acierto. No impone que las posiciones sean enteros de un intervalo ni que las incidencias procedan de clases módulo primos. Para avanzar hay que explotar alguna de esas restricciones aritméticas.

## 7. Qué está formalizado y qué tiene revisión escrita

La [auditoría](AUDITORIA.md) registra **502 teoremas públicos en 77 módulos**. El script [verificar.sh](verificar.sh) recompila cada fuente, trata los avisos del comprobador como errores y comprueba las dependencias de axiomas. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`. Las implicaciones conservan sus hipótesis. Las 12 celdas de código del [cuaderno](Erdos688.ipynb) se ejecutaron localmente. El cuaderno usa Lean para el lema inicial y Python para los experimentos y los márgenes. La comprobación de los resultados asintóticos necesita el proyecto con Mathlib.

Las siguientes extensiones tienen prueba escrita y [revisión independiente](concentracion/ronda2/REVISION.md). Los programas certifican sus constantes racionales. Las demostraciones asintóticas de estas extensiones siguen pendientes de formalización.

- [Proyecciones por filas](concentracion/ronda2/filas.md) aplica una versión más fuerte de Katz y Tao junto con Szemerédi para dar $E_4(H)<0.01992n$ cuando $|H|\le n^{0.650}$.
- [Once incidencias](concentracion/ronda2/once_centros.md) estudia una franja hasta $n^{0.6299}$ y obtiene $\gg n^{0.601}$ puntos en una cobertura hipotética.
- [Criba multiplicativa](concentracion/ronda2/gran_criba.md) excluye siete centros si se restringen los primos hasta $n^{0.495}$ y trece centros si se restringen hasta $n^{0.64}$. El [análisis de catorce centros](concentracion/ronda2/catorce.md) exige condiciones adicionales.
- [Centros variables](concentracion/ronda2/centros_variables.md) acota la contribución de pares a los que se asigna el mismo centro. Queda por controlar la de centros diferentes.
- [Unión y progresiones](concentracion/ronda2/union/obstrucciones/RESULTADOS.md) refuerza el exponente de la sección 5.3 hasta $0.69772$ con divisor $(\log L)^{0.59696}$ y una constante implícita. El argumento sigue valiendo fuera de conjuntos de densidad separada de uno con norma de Fourier pequeña. La [variante elemental](concentracion/ronda2/union/obstrucciones/multiplicativa_elemental.md) trata condiciones de divisibilidad por primos pequeños.
- El [modelo global](concentracion/ronda2/union/global/barrera.md) muestra que es compatible cubrir en un modelo que solo exige las capacidades, los recuentos de pares en muchas subregiones y la unicidad de los triples. El modelo pierde las distancias exactas entre posiciones de la misma clase.
- El [recuento de configuraciones](concentracion/ronda2/union/global/sextetos.md) fuerza, en una cobertura, al menos $0.2571457255n$ conjuntos de seis primos con tres a cada lado del corte $n^{0.445}$ y los nueve productos cruzados a lo sumo $n$. Se incluyen el [certificado racional](concentracion/ronda2/union/global/certificado.py) y una variante de once primos.

## 8. Coordinación y decisión de avance

El equipo Codex se dividió en concentración, primos y supremo. El orquestador mantuvo el enunciado, integró los lemas, comprobó los axiomas y revisó las entregas en Kanvas. Las dos consultas de Claude Code en esta ronda se enfocaron en las limitaciones de los momentos y la idea de estudiar cada fila por separado. Se configuró `claude-opus-5-6`. El registro de uso cita también `claude-opus-5-5`, así que no podemos atribuir todo el trabajo a una sola versión. Los resultados se comprobaron de forma independiente.

Quedan abiertas **B-01**, sobre el exceso para residuos arbitrarios, **H-01**, sobre el corte $0.36$, y **C-01**, sobre el límite cero. La vía local permite trabajar sobre una sola fila e intentar después un resultado en promedio. La otra vía prioritaria es estimar el exceso en los grados intermedios de la sección 4. Ambas exigen información aritmética adicional.
