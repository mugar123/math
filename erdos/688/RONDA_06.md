# Erdős 688 · Sexta ronda

**22 de diciembre de 2026** · [Resumen](README.md) · [Quinta ronda](RONDA_05.md) · [LeanMarathon](LEANMARATHON.md) · [Auditoría de Lean](AUDITORIA.md) · [Cuaderno](Erdos688.ipynb)

Para cada primo $n^c<p\le n$ se elige una clase módulo $p$. Queremos saber para qué cortes $c$ puede cubrirse todo $[1,n]$ y cómo se comporta el supremo $\varepsilon_n$ de esos cortes.

**El problema sigue abierto.** No se ha excluido aún la cobertura para $c=0.36$. La cota general verificada en Lean se mantiene en $\limsup\varepsilon_n\le1/e$. La [estimación escrita de segundo orden](concentracion/ronda5/capacidad_geometrica.md) sigue siendo $\varepsilon_n\le1/e+(0.05506+o(1))/\log n$.

## Qué añade esta ronda

| Resultado para $n$ suficientemente grande | Alcance | Evidencia |
|---|---|---|
| En el corte $0.36$, se pierden al menos $n^{0.932}/(1048576\log^2 n)$ aciertos por repetición. | Cualquier elección de clases | [Lean](LossTest.lean) |
| Esa pérdida es al menos una constante por $n^{0.96}/\sqrt{\log n}$. | Cualquier elección de clases | [Prueba escrita](concentracion/ronda6/redundancia.md) |
| Aun excluyendo primos de suma recíproca $\le1/5000$, hay más de $K\sqrt n$ posiciones con ocho aciertos de otros primos pequeños, para cada $K$ fijo. | Corte $0.36$ y hasta $n/50000$ huecos | [Lean](EightAfter.lean) |
| Se pueden elegir más de $n^{0.36007}/2000000$ posiciones con ocho aciertos pequeños cada una, sin repetir ninguno de los primos elegidos. | Mismo corte y tolerancia de huecos | [Lean](EightMatching.lean) |
| Para cobertura completa en $0.36$ hacen falta más de $n^{0.504}$ posiciones con ocho aciertos pequeños. | Los primos pueden repetirse entre posiciones | [Prueba escrita](concentracion/ronda6/r6_extremo.md) |
| Existen familias de conjuntos que cubren todo y cumplen los recuentos de cardinales, de pares y de ternas. | Los conjuntos pueden apartarse de las progresiones aritméticas | [Modelo auxiliar](concentracion/ronda6/r6_perfiles.md) |

Un primo pequeño es un primo admisible de hasta $\sqrt n$. Con $t(m)$ aciertos en $m$ y $U$ huecos, el número de aciertos redundantes es $W=\sum_{m=1}^n(t(m)-1)_+$. Por capacidad,
$$W\le(\log(25/9)-1+o(1))n+U$$
en $0.36$. Para descartar toda cobertura por esta vía aún falta forzar más del $2.1651247\ldots\%$ de $n$ en redundancia, con margen suficiente para el error. Las cotas de esta ronda son sublineales.

## 1. Pérdida uniforme en Lean

Sea
$$\lambda(c)=\min\left(\frac{14-13c}{10},\frac{7-9c}{4}\right).$$
Para todo $n$ suficientemente grande y simultáneamente para $9/25\le c\le2/5$, [LossTest.lean](LossTest.lean) prueba
$$W\ge\frac{n^{\lambda(c)}}{1048576(\log n)^2}.$$
Esto incluye $\lambda(0.36)=0.932$ y $\lambda(1/e)=0.9217567\ldots$. La [prueba para compactos más amplios](LossUniform.lean) conserva cualquier exponente $\lambda(c)-\epsilon$ hasta todo extremo fijo menor que $1/2$.

La prueba con exponente exacto usa $S$ formado por los primos entre $Y=\lfloor n^c\rfloor$ y $2Y$. Con $d$ su número de aciertos, $s=|S|$, $B=n^{1-2c}$ y $T=n^{1-\lambda(c)}$, se compara
$$
 \sum d(d-1)\ge s^2B/16,
 \qquad \sum_{d\ge32768T}d^2\le s^2B/32.
$$
La primera desigualdad procede del [recuento de pares](LossDyad.lean) y la segunda del [cuarto momento con constantes](LossEndpoint.lean) y el [recorte de grados](LossTail.lean). En el resto $d(d-1)\le32768T(t-1)_+$. Al usar $s\log n\ge n^c$ se obtiene la fórmula. El [lema de recorte](LossSlice.lean) se puede reutilizar con otras cotas de energía.

En particular, el teorema `certified_cut_test` permite acotar directamente el supremo por $c$ cuando la suma de techos queda por debajo de $n$ más la pérdida certificada. Exige $n$ suficientemente grande y no da un umbral numérico para $n$.

Por escrito se obtiene una mejora con el [tercer momento de una franja](concentracion/ronda6/momentobanda.md), el cruce con una segunda franja de masa fija y Hölder. En cualquier compacto de $(1/3,1/2)$ el resultado [uniforme](concentracion/ronda6/redundancia.md) es
$$ W\gg n^{(3-3c)/2}/\sqrt{\log n}.$$
La prueba se apoya en el [método del determinante](concentracion/ronda5/pendientes.md) y en estimaciones de puntos en curvas. Estas herramientas analíticas están fuera de la auditoría de Lean.

## 2. Seleccionar ocho aciertos sin reutilizar primos

[EightLinks.lean](EightLinks.lean) cuenta los pares orientados que empiezan en un primo pequeño. Incluye las dos orientaciones entre pequeños y los cruces con mayores de la [escalera de 128 franjas](Staircase.lean). Todo par contado cumple $pq\le n$.

Al excluir un conjunto $E$ de primeras etiquetas se pierden a lo sumo
$$\frac65 n\sum_{p\in E}1/p$$
pares con posición, por [EightRows.lean](EightRows.lean) y [EightCost.lean](EightCost.lean). Si quedan como máximo siete primeras etiquetas en una posición, sus pares se pagan con $7(t-1)_+$. Aun descartando $K\sqrt n$ posiciones cualesquiera, $U\le n/50000$ huecos y una masa prohibida de $1/5000$, el margen por posición es al menos
$$0.107914922+0.04405-7(0.021651248+0.00002)-0.000004-0.00024=0.000022186.$$
Por [EightAfter.lean](EightAfter.lean) quedan más de $K\sqrt n$ posiciones con ocho aciertos permitidos.

Ahora se excluyen primero todos los primos hasta $n^{0.36007}$ y luego los ocho elegidos en cada paso. Mientras se hayan elegido como máximo $n^{0.36007}/2000000$ posiciones, la masa prohibida sigue dentro del presupuesto. [EightSelect.lean](EightSelect.lean) garantiza una posición nueva y [EightMatching.lean](EightMatching.lean) concluye por inducción. El teorema `disjoint_eight` admite huecos y `cover_matching` enuncia la consecuencia para coberturas completas con todas las condiciones explícitas.

## 3. Cuántas posiciones distintas hacen falta

Las pruebas escritas estiman el número de posiciones sin exigir que sus primos sean distintos entre sí. Para $L=\log n$ se obtiene un mínimo de orden $n^{\gamma_*}/L^{3/2}$ en cada fila. Los exponentes de la tabla son aproximaciones inferiores a las raíces exactas. En particular, para $n$ suficientemente grande el número de posiciones supera $n$ elevado al exponente decimal mostrado.

| Propiedad en la posición | Con cobertura | Con hasta $n/50000$ huecos |
|---|---:|---:|
| Dos primos bajos y otro que puede superar la raíz | 0,8443327 | 0,8442585 |
| Cinco primos pequeños | 0,7697999 | 0,7695843 |
| Seis primos pequeños | 0,7003130 | 0,6999449 |
| Siete primos pequeños | 0,6039551 | 0,6032382 |
| Ocho primos pequeños | 0,5040204 | 0,5032982 |
| Dos bajos y dos superiores a $\sqrt n$ | 0,6357084 | 0,6355678 |
| Dos bajos y dos superiores a $n^{0.53}$ | 0,5372109 | 0,5370661 |
| Dos bajos y dos superiores a $n^{0.54}$ | 0,5044283 | 0,5042820 |

En la primera fila, con cobertura, los dos primos bajos tienen exponente a lo sumo $0.38522243+o(1)$ y el tercero llega hasta $0.52522243+o(1)$. Si se exige que el tercero esté bajo la raíz, el [umbral original](concentracion/ronda6/presion036.md) es $0.83668304\ldots$. Para los demás casos, los cortes exactos y los productos permitidos están en [r6_extremo](concentracion/ronda6/r6_extremo.md).

El argumento usa el [segundo momento de primos altos](concentracion/ronda6/presionalta.md), el [control de cruces entre listas](concentracion/ronda6/crucesOptimo.md), el [recorte sin pérdida de potencia](concentracion/ronda6/altaSinPerdida.md) y la [separación de franjas](concentracion/ronda6/disjuncion.md). El [certificado racional](concentracion/ronda6/r6_extremo.py) encierra las dieciséis raíces. Hay [revisión de los extremos](concentracion/ronda6/revisiones/r6_extremo.md) y una [comprobación de las estimaciones](concentracion/ronda6/revisiones/balance.md).

Además, las [cuádruplas](concentracion/ronda6/r6_cuadros.md) y las [configuraciones de tres primos altos y tres bajos](concentracion/ronda6/r6_tres_altos.md) permiten seleccionar una cantidad lineal de configuraciones sin repetir parejas altas. Se pueden acumular muchas en una misma posición. El [análisis de tamaños](concentracion/ronda6/r6_tamanos.md) da otros emparejamientos y detalla sus hipótesis, con [revisión independiente](concentracion/ronda6/revisiones/r6_cuadros_tamanos.md).

## 4. Por qué importa el orden de los aciertos

El [modelo entero de perfiles](concentracion/ronda6/r6_perfiles.md) asigna a cada primo un conjunto de tamaño $\lfloor n/p\rfloor$. Cada pareja con $pq\le n$ tiene $\lfloor n/(pq)\rfloor$ coincidencias, cada pareja con $pq>n$ tiene como máximo una y ninguna terna se repite. Aun así se puede cubrir todo en $0.36$ con grados $O(\sqrt{\log n})$. En este modelo se ignora la posición relativa de los aciertos. Para clases auténticas, las coincidencias de $p,q$ siguen una progresión exacta de paso $pq$.

La [estimación de listas](concentracion/ronda6/cruces.md) y su [versión reforzada](concentracion/ronda6/crucesOptimo.md) empiezan a usar esa separación. Cerca de $1/e$ se deduce la existencia de [árboles de coincidencias de altura arbitraria](concentracion/ronda6/arbolesCruces.md) a una escala de grado creciente. Para el enfoque por uniones locales también se obtienen estimaciones para [progresiones con diferencias prescritas](concentracion/ronda6/kakeya.md) y para [diferencias con factores primos distintos](concentracion/ronda6/diferencias.md). Estas condiciones permiten aún un coste sublineal.

## Reproducción

Ejecutar `bash verificar.sh` en la carpeta completa. El [cuaderno](Erdos688.ipynb) contiene en las secciones 24–27 la potencia de pérdida, el margen de la selección disjunta, las dieciséis raíces y un ejemplo finito del grafo de cruces. La [auditoría](AUDITORIA.md) comprueba las declaraciones de Lean. Los certificados racionales y las revisiones matemáticas tienen los alcances específicos descritos arriba.
