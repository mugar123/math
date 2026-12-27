# B-165 · Dos familias anidadas de conjuntos de once primos

Orquestador de Codex, 26 de diciembre de 2026. La [formalización](../../../ElevenSets.lean) se ha compilado módulo por módulo con Lean 4.36.0 y avisos como errores. Este informe de autor precede al contraste independiente y al resultado de la comprobación serial.

## 1. Resultado

Fijemos $K\in\mathbb N$. Para todo entero $n$ suficientemente grande en función de $K$, se elige una clase módulo cada primo $n^{9/25}<p\le n$. Supongamos que en $[1,n]$ hay $h\le n/50000$ enteros sin cubrir. Se permite eliminar cualquier conjunto $Z$ de a lo sumo $K\sqrt n$ posiciones. Entonces existen dos familias $S\subseteq T$ de conjuntos de once primos distintos con
$$
 |S|\ge n/1500,\qquad |T|\ge n/1200.
$$
Para cada $P$ de cada familia se cumplen simultáneamente las siguientes condiciones.

* Todos sus primos pertenecen a $(n^{9/25},n^{16/25}]$. Existe una posición de $[1,n]\setminus Z$ cubierta por los once.
* En $P$ se pueden señalar cuatro primos $p$ con $p\le n^b$ y $pq\le n$ para **todo** $q\in P$. Aquí $b=89/200$ para $S$ y $b=227/500$ para $T$. Los siete restantes pueden incluir otros primos menores que $n^b$.

La elección de las clases es libre y el conjunto eliminado puede depender de ella. El número de huecos se mide antes de la eliminación. En el enunciado formal se permite también $0\in Z$, que no pertenece al intervalo. Se cuenta cada conjunto una sola vez. No se pueden sumar los dos recuentos. El número de posiciones con grupos admisibles, ya en la franja estrecha, supera $K\sqrt n$ para cada $K$ fijo si $n$ es suficientemente grande.

La pregunta inicial fijaba $0{,}445$. Al optimizar el coste local se ha conservado ese resultado y se ha añadido una segunda franja. El [argumento escrito para once con cuatro a cada lado](../cuatro_once/alcance.md) y el [recuento de posiciones por rangos](../sitios/teorema.md) imponen condiciones distintas. En particular, aquí no se exige que todos los cuadros de cuatro y siete admitan un mismo corte de separación. Tampoco se utiliza un teorema externo de proyección para el número de posiciones.

## 2. Cómputo exacto por columnas

En una posición $x$, sean $R$ los primos incidentes de la franja $(n^{9/25},n^{16/25}]$ y $A$ los que no pasan de $n^b$. Escribo $j=|A|$. Los productos de dos miembros de $A$ no pasan de $n$. Sea $X$ el número de parejas incidentes de una escalera entre $A$ y $R\setminus A$ con producto $\le n$. Sea $G$ el número de subconjuntos de once de $R$ con cuatro miembros de $A$ estrictamente menores que el máximo y de producto admisible con él. La comparación clave de [ElevenCost](../../../ElevenCost.lean) es
$$
 j(j-1)+10X\ \le\ 30(|R|-1)_++30G. \tag{1}
$$
La primera versión usaba $100G$. Se puede llegar a $30G$ con un argumento para la undécima columna y otro para todas las posteriores. El coeficiente 30 no se puede bajar en esta desigualdad para grafos de parejas. Con seis primos bajos y cinco altos en un rectángulo completo hay $330=300+30$, con un solo grupo.

Ordenemos $R$ y asignemos cada pareja a su primo mayor. En las primeras diez columnas hay $i$ primos bajos y $k$ de los otros. El [prefijo](../../../ElevenPrefix.lean) tiene coste a lo sumo
$$
 i(i-1)+10ik\ \le\ 30(i+k-1)_+-10(i-6)_+.
$$
Se comprueba para $i+k\le10$. Para cada columna posterior $q$ llamemos $d$ al número de primos menores de $A$ con $pq\le n$ y $t$ al de todos sus predecesores. La columna cuesta a lo sumo $10d$. Si $d\ge4$, al fijar cuatro de estos vecinos se obtienen al menos $\binom{t-4}6$ grupos diferentes con máximo $q$, pues los otros seis se eligen libremente. Para $t\ge11$ la cantidad es al menos $t-4$, por Pascal e inducción desde $\binom76=7$. Así, con $G_q$ grupos de máximo $q$, se tiene $d\le3+3G_q$. La misma cota vale si $d\le3$.

Para $t=10$ y $d\ge4$ al menos hay un grupo y $d\le i\le6+(i-6)_+$. Por tanto basta pagar $10(i-6)_+$ extra una sola vez. Esto se compensa con la holgura del prefijo. La [suma por máximos](../../../ElevenColumns.lean) usa que solo un primo puede tener rango once y que las familias de máximos distintos son disjuntas. Se obtiene (1). Sustituir once por doce en este razonamiento fallaría ya en el rectángulo de cinco por seis.

## 3. Las masas y la eliminación

Sean $L,M$ los enteros de la tabla. El [certificado racional](../../../ElevenNumber.lean) usa $2z+2z^3/3\le\log(x/y)$ para $x\ge y>0$, $z=(x-y)/(x+y)$. Los extremos de la escalera son $e_i=b+(16/25-b)i/128$. Para $0\le i<127$ los primos superiores tienen exponentes en $(e_i,e_{i+1}]$ y los inferiores en $(9/25,\min(b,1-e_{i+1})]$. El producto recíproco sumado en los bloques tiene límite mayor que $L/10^6$. La masa recíproca de la franja baja tiene límite mayor que $M/10^5$.

| $b$ | $M$ | $L$ | $D$ |
|---|---:|---:|---:|
| $89/200$ | 21196 | 62544 | 1500 |
| $227/500$ | 23198 | 62144 | 1200 |

La [escalera](../../../ElevenStair.lean) da $\sum X\ge nL/10^6$ por las partes enteras y la [franja baja](../../../ElevenBandCost.lean) da $\sum j(j-1)\ge n((M/10^5)^2-2/10^5)$ tras descontar la diagonal y el redondeo de los pares. En $Z$ se descuentan como máximo $3n/10^6$ para la franja baja y $n/10^6$ para la escalera antes de su factor diez. Se usan las cotas uniformes de [EnergyPeak](../../../EnergyPeak.lean) y [StairEnergy](../../../StairEnergy.lean).

El coste redundante total es a lo sumo $21651248n/10^9+h$, por [ColorTight](../../../ColorTight.lean) y [Rows](../../../Rows.lean). La [suma de (1)](../../../ElevenMass.lean) fuera de $Z$ da, con $G'$ el recuento en las posiciones conservadas,
$$
 (M^2+100000 L)n\le6495704400n+300000000000(h+G').
$$
Con los huecos permitidos queda $(M^2+100000 L-6501704400)n\le300000000000G'$. El coeficiente izquierdo vale 201966016 o 250842804 respectivamente. Multiplicándolo por el $D$ correspondiente se supera $300000000000$.

Por [one_center](../../../concentracion/Centers.lean), dos posiciones distintas no pueden compartir más de dos primos admisibles. Tres primos mayores que $n^{9/25}$ tendrían producto superior a $n$ y dividirían la diferencia. Así el [recuento por posiciones](../../../ElevenSets.lean) cuenta conjuntos distintos. La unión de las dos familias de testigos se toma como familia ancha, ya que el umbral sobre los cuatro primos solo aumenta. La conclusión sobre el número de posiciones resulta de intentar borrar todas las que soportan grupos.

## 4. Reproducción y alcance

La base de autor es `afc405a166bb56e4bedf8b64a20b60c7b3fe33c6` y la rama con los ocho módulos es `f2877a5436a6ad9aff6a50a8db23ea4eadcd4403`. Se compilaron los ocho en orden de dependencias con avisos como errores y se imprimieron los axiomas de las 39 declaraciones públicas. El [control por fracciones](verificar.py) comprueba las 66 posibilidades del prefijo, 81 columnas por enumeración de los 43316 grupos, 528 perfiles por optimización independiente de las columnas, las dos escaleras y los umbrales.

~~~sh
python3 -B research/packets/onceformal/verificar.py
python3 -B -O research/packets/onceformal/verificar.py --self-test
~~~

El control normal da código 0, con márgenes después de cobrar los huecos $3155719/156250000$ y $62710701/2500000000$ antes de dividir por 30. El ensayo adverso da código 10 con $320>300$ en cinco por seis. Se comprobó el mismo comportamiento con optimización y sin ella.

El resultado admite muchos conjuntos en una sola posición. Las dos cotas son necesarias para casi cubrir y no proporcionan una mejora del exponente $1/e$. La primera pregunta siguiente es si el mismo recuento se puede restringir a las posiciones con un intervalo determinado para el rango del mayor, conservando un margen explícito. Para superar el obstáculo de fondo hay que controlar qué cantidad de la masa puede colocarse en posiciones de grado alto.
