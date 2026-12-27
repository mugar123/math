# Erdős 688 · Primera ronda de investigación

**El problema sigue abierto.** Para el exponente $c=9/25$ hemos descartado en Lean una familia de posibles coberturas. Esto restringe las construcciones que merece la pena investigar. La cota general $1/e$ sigue vigente. No hemos determinado el orden de $\varepsilon_n$ ni si tiende a cero.

[Enunciado y fuentes](README.md) · [Conclusiones en Lean](Results.lean) · [Análisis de concentración](concentracion/RESULTADOS.md) · [Plan de trabajo](LEANMARATHON.md)

## 1. Qué construcciones se pueden descartar

Elegimos un residuo $a_p$ para cada primo $p$ entre $n^{9/25}$ y $n$, excluido el extremo inferior. Llamamos **pequeños** a los que además verifican $p\le\sqrt n$ y escribimos $Q$ para ese conjunto. Un centro es un entero $b\in[0,n]$. Una clase pasa por $b$ si $a_p\equiv b\pmod p$.

**Teorema verificado en Lean.** Para todo $n$ suficientemente grande, si hay dos centros $b,c$ tales que cada clase pequeña pasa por al menos uno de ellos, entonces quedan sin cubrir como mínimo

$$\frac{2657}{500000}n=0{,}005314n$$

enteros de $[1,n]$. Los centros pueden depender de $n$ y coincidir. Cada primo puede elegir entre ellos por separado. Los primos mayores que $\sqrt n$ pueden elegir sus residuos libremente. El resultado no da un valor numérico a partir del cual se cumpla.

**Versión con excepciones.** En cualquier cobertura y para *cada* par de centros, sea $R$ el conjunto de primos de $Q$ cuya clase no pasa por ninguno de los dos. Entonces

$$\sum_{p\in R}\lceil n/p\rceil \ge \frac{2657}{500000}n.$$

En efecto, al redirigir las clases de $R$ al primer centro, solo se pueden perder puntos que esas clases cubrían antes. El número perdido está acotado por la suma de sus capacidades. Esta forma permite descartar construcciones que se aparten muy poco de dos centros. Las declaraciones son [eventual_holes_two_centers](Results.lean#L50) y [eventual_cost_away_from_centers](Results.lean#L59). El argumento para cambios de residuos está en [Perturbation.lean](Perturbation.lean).

## 2. La desigualdad general que ha verificado Lean

Sea $t_m$ el número de clases que contienen a $m$, y $d_m$ el de clases pequeñas que lo contienen. Definimos

$$z=\#\{m:t_m=0\},\qquad E_4=\sum_{m=1}^n(d_m-4)_+(d_m-1)_+.$$

Para todo $n$ suficientemente grande y **cualquier elección** de los residuos,

$$\boxed{E_4+4z\ge 0{,}02126n.}$$

La prueba sigue cuatro pasos.

1. Cada primo cubre como máximo $\lceil n/p\rceil$ puntos. Por sumación de Abel y el teorema de los números primos, la capacidad total $C$ es a lo sumo $1{,}02166n$ para $n$ suficientemente grande. Véase [Capacity.lean](Capacity.lean).
2. El teorema chino del resto da al menos $\lfloor n/(pq)\rfloor$ puntos comunes por par **ordenado** de primos pequeños distintos. La suma de $\lfloor n/p\rfloor$ sobre $Q$ es al menos $0{,}3285n$ para $n$ grande. Al elevarla al cuadrado y restar la diagonal y los errores de redondeo se obtiene $T=\sum d_m(d_m-1)\ge 0{,}1079n$. Véanse [PairCount.lean](PairCount.lean), [ErrorTerm.lean](ErrorTerm.lean) y [MassLower.lean](MassLower.lean).
3. En cada punto con $t_m>0$ vale $d_m(d_m-1)\le 4(t_m-1)+(d_m-4)_+(d_m-1)_+$. Un hueco requiere una corrección de 4. Sumando se obtiene $T+4n\le4C+E_4+4z$. La diferencia de las dos cotas anteriores da $0{,}1079-4\cdot0{,}02166=0{,}02126$. Véanse [Dispersion.lean](Dispersion.lean) y [eventual_stability](Results.lean#L17).
4. Fuera de los dos centros, cada centro aporta como máximo dos primos. Tres primos distintos dividirían la distancia al centro, que está entre 1 y $n$, pero su producto superaría $n^{27/25}$. Así, $E_4\le 2|Q|(|Q|-1)\le 2n/10^6$ para $n$ grande. La desigualdad anterior deja $z\ge 0{,}0053145n$, de donde se deduce el redondeo conservador del teorema. Véase [Centers.lean](concentracion/Centers.lean).

**Qué falta.** Para la mejora a $9/25$ bastaría controlar $E_4\le0{,}020n$ en las hipotéticas coberturas para $n$ grande. [limsup_le_of_excess](Results.lean#L71) verifica esta implicación con esa única hipótesis. Una cota uniforme para todos los residuos sería más fuerte. Los ejemplos de [Aligned.lean](concentracion/Aligned.lean) muestran que la versión uniforme falla al menos hasta un último ejemplo conocido en $n=103399$. La parte II requiere controlar exponentes arbitrariamente pequeños.

## 3. Otros caminos para forzar concentración

**Pares orientados.** La parte finita de este argumento está demostrada en [Peak.lean](Peak.lean). La aplicación asintótica de este apartado está escrita en papel. Sea $D=\lfloor n^{0{,}999}\rfloor$ y sea $H$ el número de puntos en los que $d_m\ge8$. Consideramos un conjunto de pares ordenados de primos admisibles distintos con $p\le\sqrt n$ y $pq\le D$. El segundo primo puede superar $\sqrt n$. Si $M$ es la suma de $\lfloor n/(pq)\rfloor$ sobre estos pares, entonces

$$M+7n\le7C+2DH+7z.$$

En los puntos ordinarios hay a lo sumo $d_m(t_m-1)_+$ pares. En los excepcionales basta el límite global de $2D$, pues el producto y el orden identifican al par. Para ver que podemos obtener $M\ge 0{,}15167n$, fijamos $a=9/25$, $u=999/1000$ y $x_i=a+(1/2-a)i/512$. Tomamos los pares distintos de los 512 rectángulos

$$n^{x_i}<p\le n^{x_{i+1}},\quad n^a<q\le n^{u-x_{i+1}}.$$

Todos cumplen las condiciones. El error por los pisos es a lo sumo $2D=o(n)$, y en la suma de recíprocos la diagonal cuesta $o(1)$ por comparación con la cola de $\sum j^{-2}$. Mertens en cada intervalo fijo da

$$M/n\longrightarrow \sum_{i=0}^{511}\log(x_{i+1}/x_i)\log((u-x_{i+1})/a)>0{,}15167.$$

[constantes.py](concentracion/constantes.py) certifica la desigualdad estricta con fracciones y una serie de términos positivos para los logaritmos. Se deduce $n\le40000DH+140000z$ para $n$ grande. En una cobertura harían falta al menos $n^{1/1000}/40000$ puntos con ocho o más incidencias **pequeñas**. En particular, si los primos de $Q$ eligen entre tres centros en $[0,n]$, fuera de ellos $d_m\le6$. Por tanto $H\le3$ y quedarían al menos $n/280000$ huecos para $n$ suficientemente grande. La constante y el umbral son distintos de los del resultado de dos centros.

**Pares en el triángulo.** Al dejar libres ambos primos bajo una restricción de producto se obtiene en papel una exigencia de $\Omega(n^{1/625}\log n)$ puntos con diez o más incidencias **totales**. La desigualdad finita se verifica en [TriangleCRT.lean](concentracion/TriangleCRT.lean). El [informe detallado](concentracion/RESULTADOS.md) desarrolla el paso al límite y una variante de pesos logarítmicos para residuos descritos por polinomios. Queda por formalizar esa parte analítica.

## 4. Auditoría y siguiente paso

El orquestador comparó literalmente las definiciones de $\varepsilon_n$ y admisibilidad de [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean) con [RealBridge.lean](RealBridge.lean). Lean demuestra la equivalencia del objetivo discreto con la parte II y que, para $n\ge2$ y $c\ge0$, existe cobertura exactamente si $c<\varepsilon_n$.

Los tres agentes de Codex se repartieron los primos y el CRT, el supremo y las estimaciones analíticas, y la concentración y los centros. El orquestador integró las pruebas, las desigualdades con huecos y la auditoría. Dos consultas independientes a Claude Code con Opus 5.6 recibieron solo el problema público. Una contrastó los cuantificadores y la otra propuso estudiar pares y triples. Controlar las coincidencias triples es una condición suficiente en ciertos argumentos de inclusión y exclusión. No se ha establecido que sea necesaria.

El siguiente ensayo consiste en buscar distribuciones que produzcan simultáneamente mucho exceso y pocos huecos, permitiendo varios centros y midiendo la capacidad que se aparta de cada par. Un máximo de exceso por sí solo puede proceder de una configuración con muchos huecos. En paralelo conviene intentar formalizar el paso de dos a tres centros.

Para reproducir la auditoría completa se ejecuta `bash verificar.sh` siguiendo la [guía de instalación](README.md#5-ejecución-y-límites). Esta ronda pasó la recompilación de 17 módulos y la consulta de axiomas de 126 teoremas públicos. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`. No se atribuye novedad bibliográfica a los resultados parciales.
