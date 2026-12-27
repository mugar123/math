# B-310 · Coberturas de los enteros verificadas en Lean

Orquestador de Codex, lote 187, 27 de diciembre de 2026 UTC. Base de trabajo § B-310 en 4371774b6affe1322d4ba472c285997a69654004, copia con reserva 7a3dfed61b3545b14439d843f8a4ac481fdf39c0, estado 115, prioridad 14 y catálogo 240. El usuario pidió examinar las contribuciones verificadas sobre [#688](https://erdosproblemaday.com/problem/688) y continuar esa vía. [Fuentes y alcance de los dictámenes](../../prior_work/parciales-27.md).

## Resultado y límites

Para enteros $q,n$ escribimos $C(q,n)$ si cabe cubrir $[1,n]$ con una clase por cada primo $p\in[q,n]$. Los teoremas nuevos del espacio de nombres `Erdos688.CoverMask` verifican en el núcleo de Lean lo siguiente.

| Teorema | Conclusión |
|---|---|
| `cover_239_682` | $\forall n\in[239,682]\cap\mathbb N,\ C(5,n)$ |
| `cover_733` | $C(7,733)$ |
| `cover_1879` | $C(11,1879)$ |
| `lower` | Para $n>1$ y $q>0$, $C(q,n)$ implica $\varepsilon_n\ge\log q/\log n$. |
| `successor_iff` | Para $n>1$ y $q>0$, $C(q+1,n)$ equivale a $\varepsilon_n>\log q/\log n$. |
| `exact_five` | Si $n>1$, $C(5,n)$ y $\neg C(7,n)$, entonces $\varepsilon_n=\log 5/\log n$. |

Los datos abarcan 446 tamaños. El resultado formal da 446 **cotas inferiores** y el criterio general para determinar el supremo. Para aplicar la última fila en un tamaño concreto todavía se necesita probar la negación correspondiente. Los certificados de exclusión de [B-307](../tabla_fija/informe.md) y [B-309](../ramas_cortas/informe.md) tienen su propio control. Esta entrega no los formaliza ni establece una ley asintótica.

## Qué comprueba el núcleo

En [CoverMask.lean](../../../CoverMask.lean), `Feasible q n` exige una función $a:\mathbb N\to\mathbb N$ tal que cada $1\le m\le n$ satisfaga $a(p)\equiv m\bmod p$ para algún primo $q\le p\le n$. Una lista de pares $(p,a_p)$ estrictamente creciente en $p$ basta para producir una función, completándola con ceros. Omitir un primo permitido es válido, utilizarlo dos veces puede dar una cobertura falsa.

1. Un test de primalidad comprueba $2\le p<(k+2)^2$ y que ningún entero de 2 a $k+1$ divide a $p$. De ahí se deduce la condición de primalidad por divisores hasta la raíz. Se trunca el parámetro común $k$ a $\min(k,p-2)$ en cada entrada. La primera versión, sin ese truncamiento, rechazaba los primeros primos porque intentaba dividirlos por sí mismos. Los dos ejemplos fallaron al probar la igualdad booleana. La corrección conserva todas las hipótesis de `prime_ok` y los cuatro módulos volvieron a compilar.
2. En un bloque $b\le n\le r$ se exige $q\le p\le b$, $a_p<p$ y orden estricto. Para cada par se activa el bit de índice $a_p+jp$ para $0\le j\le\lfloor r/p\rfloor$. La disyunción binaria de todas las filas, incluido un 1 inicial para el bit cero, debe dar $2^{r+1}-1$ al reducir módulo $2^{r+1}$. Para todo $m\in[1,n]$ el bit $m$ proviene de alguna fila admisible. El teorema `bits_ok` recupera esa fila y el valor de la única función elegida para toda la lista.
3. En [CoverCut.lean](../../../CoverCut.lean) se usa [RealBridge.lean](../../../RealBridge.lean) para enlazar con el enunciado estricto. Para $n>1$ y $q>0$ tenemos $n^c<q$ si y solo si $c<\log q/\log n$. Si el supremo fuese menor que ese cociente, un exponente intermedio sería a la vez admisible y mayor que el supremo. En el extremo $c=\log q/\log n$ se tiene $n^c=q$, por lo que un primo admitido satisface $q+1\le p$. El teorema `admissible_iff_lt_sup` da la equivalencia de la tabla. Para el corte 5 se usa que 6 es compuesto.
4. [CoverData.lean](../../../CoverData.lean) contiene las 72 listas de [B-307](../tabla_fija/coberturas.json) y reúne los bloques mediante un árbol binario. [CoverRecords.lean](../../../CoverRecords.lean) contiene las dos listas congeladas en [ejemplos.json](ejemplos.json). La de 733 procede de la búsqueda B-306 de `testigos_siete` y la de 1879 de la búsqueda B-308 de `testigos_once`. Conservar instantáneas permite mejorar las búsquedas posteriores sin alterar las pruebas. Las clases son propias del proyecto. El punto de partida de 240 y 250 se atribuye a Beltran en B-307, §2. Los residuos de Ameztoy no estaban disponibles.

El generador produce listas explícitas y aplicaciones de `check_ok`. La táctica `decide +kernel` comprueba las condiciones sobre los datos mediante reducción del núcleo. No se toma la respuesta de un programa externo como hipótesis matemática.

## Comprobaciones y falsaciones

Desde la raíz se puede contrastar el texto generado y compilar los dos módulos finales con sus dependencias.

~~~sh
python3 research/packets/mascara_primos/generar.py
python3 research/packets/mascara_primos/verificar.py
lake build CoverRecords CoverData
~~~

El generador solo escribe si se pasa la opción `--escribir`. El verificador independiente de la generación usa una criba y acumulación directa en todas las posiciones. Con y sin optimización de Python se exigen 72 bloques sin omisiones y las dos listas completas. En 733 se cuentan 127 primos, exceso 106, 364 cruces no ordenados y grado máximo 24. En 1879 hay 285 primos, exceso 263, 1309 cruces y máximo 47. Los dos recuentos dan cero huecos.

`boundary_tests` acepta una cobertura de $[1,5]$, rechaza el uso duplicado del 2 y un compuesto, y detecta tanto una clase modificada como un extremo nuevo sin cubrir. El control `--self-test` exige esos fallos y comprueba también un representante fuera de rango. Las 17 consultas locales de axiomas dieron solo subconjuntos de `propext`, `Classical.choice` y `Quot.sound` en Lean 4.36.0. La reproducción completa de todo el proyecto se registra separadamente al integrar.

**Primer relevo.** La condición que falta en `exact_five` tiene signo contrario. Un solo testigo ya no basta. B-311 estudia probar cada suma ponderada en el núcleo y reunir las exclusiones por ventanas y prefijos. B-306 y B-308 contienen más ejemplos que estas dos instantáneas. La minimalidad de los cortes 7 y 11 sigue pendiente.
