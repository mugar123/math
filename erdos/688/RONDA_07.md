# Séptima ronda · Progresiones y ciclos de coincidencias

**El #688 sigue abierto.** La cota general verificada es [la de $1/e$](Baseline.lean). La principal novedad es una restricción geométrica para el corte $c=0.36$. Supongamos que se cubren los enteros de $1$ a $n$ eligiendo una clase de residuos por primo $n^c<p\le n$. Cuando dos primos coinciden en una posición, sus aciertos comunes se repiten con paso $pq$. Esta ronda obliga a que muchos de esos retornos coincidan a su vez con otros primos.

## 1. Qué está verificado en Lean

Incluso si quedan hasta $n/50000$ huecos, para $n$ suficientemente grande hay al menos una constante positiva por $n^{4/7}$ posiciones $x$ desde las que salen **dos progresiones con ocho aciertos pequeños en cada posición**. «Pequeño» significa que el primo no supera $\sqrt n$. Los saltos tienen una pareja de primos común.

$$
 \begin{array}{ccccc}
 x && x+d && x+2d\\
 x && x+g && x+2g
 \end{array}
 \qquad
 \begin{gathered}
 0<d\le Bpq,\quad pq\mid d,\quad pq\mid g,\\
 g>(T+2)d,\qquad g>n/B .
 \end{gathered}
$$

Aquí $B$ es una constante y $T$ puede ser cualquier entero no negativo fijado antes de tomar $n$ grande. De los dos primos $p,q$, al menos $p$ es pequeño. Las cinco posiciones son distintas y **las únicas etiquetas que comparten cualesquiera dos son $p$ y $q$**. Se pueden excluir de antemano, después de ver las clases, primos de masa recíproca total hasta $1/5000$ para la cuenta de los ocho pequeños y para $p$. También se pueden excluir hasta $K\sqrt n$ posiciones para cada $K$ fijo. El conjunto de orígenes contiene progresiones de longitud tres con al menos una constante por $n$ diferencias distintas.

La forma exacta está en [five_points](ReturnFive.lean) y la versión con toda potencia inferior a $4/7$ en [spread_eight](ReturnCover.lean). Otra lectura de [holes_few_eight](ReturnCover.lean) es que si a lo sumo $n^{0.5714}$ posiciones reciben ocho primos pequeños, más de $n/50000$ enteros se quedan sin cubrir.

### Cómo se prueba

1. [ReturnPairs](ReturnPairs.lean) y [ReturnBudget](ReturnBudget.lean) controlan las parejas de la escalera de la sexta ronda. Hay $o(n)$ parejas distintas y la suma de $\lfloor n/(pq)\rfloor$ no supera $n$. Tras las exclusiones, [ReturnMass](ReturnMass.lean) garantiza $22n/10^6$ incidencias de parejas orientadas con posiciones aptas.
2. [ReturnBlock](ReturnBlock.lean) y [ReturnScale](ReturnScale.lean) aplican el teorema de Roth a los índices de una clase. Si $S$ no tiene progresiones con diferencia $kRpq$ para $1\le k\le B$, entonces $D|S|\le n/(pq)+RB$. Se fija primero $D$ y después $B$. El factor $R$ se puede elegir por pareja.
3. [ReturnLaunch](ReturnLaunch.lean) descuenta los comienzos fallidos. Si se piden hasta $J$ escalas con $\sum_{p,q} R(p,q)B\le2n$ en cada una, [ReturnMany](ReturnMany.lean) conserva al menos $19n/10^6$ incidencias en las que **todas** las escalas se realizan en un mismo origen y para la misma pareja. Aquí se usa $D=10^6(J+1)$. [ReturnShape](ReturnShape.lean) elige las escalas corta y larga.
4. [ReturnSteps](ReturnSteps.lean) usa que tres primos admisibles tienen producto mayor que $n$. Una diferencia positiva de hasta $n$ permite a lo sumo dos orientaciones. [ReturnProjection](ReturnProjection.lean) y [ReturnStarts](ReturnStarts.lean) obtienen para los comienzos la potencia $6/11$ por la desigualdad de tres proyecciones. [ReturnSix](ReturnSix.lean) usa [Roth dos veces](RothPattern.lean) y el [patrón de seis índices](SixPattern.lean) para alcanzar $4/7$.

Estas potencias se refieren al número de posiciones necesarias. La estimación no da un umbral numérico práctico para $n$.

## 2. Qué añade la prueba escrita

Ahora se permiten los resultados externos de proyecciones de Katz y Tao, Szemerédi y las estimaciones del método del determinante. En la tabla aparecen exponentes $\gamma$ con **más de $n^\gamma$ posiciones** para $n$ grande.

| Configuración en la posición | Cobertura completa | Hasta $n/50000$ huecos |
|---|---:|---:|
| Siete primos pequeños | 0,61946202 | 0,61927562 |
| Ocho primos pequeños | 0,59751489 | 0,59741573 |
| Dos bajos y dos superiores a $n^{0.53}$ | 0,60196735 | 0,60194788 |
| Dos bajos y dos superiores a $n^{0.54}$ | 0,59756320 | 0,59754355 |
| Al menos ocho entre bajos y altos, con tres o más a cada lado de la raíz | 0,59775465 | 0,59772635 |

Las primeras cuatro filas se justifican en [combinado](concentracion/ronda7/combinado.md) con [certificado racional](concentracion/ronda7/certificado.py). Para las filas tercera y cuarta los cuatro productos bajo-alto están limitados por la región indicada en esa nota. La quinta usa [tresaltos](concentracion/ronda7/tresaltos.md) y [otro certificado](concentracion/ronda7/certificado_tres.py). Las estimaciones de [la sexta ronda](RONDA_06.md) para tres, cinco y seis aciertos y para los cuadros con frontera en la raíz siguen siendo aplicables.

**Comparación con rondas anteriores.** Para ocho aciertos, la tabla de la sexta ronda daba 0,5040204 con un argumento de momentos. La [segunda ronda, §§1–3](concentracion/ronda2/RESULTADOS.md) ya daba por escrito 0,597 bajo cobertura completa. La comparación correcta de las mejores pruebas escritas para ese caso es de 0,597 a 0,59751489. El paso nuevo consiste en aplicar proyecciones sobre la progresión de un primo alto y después controlar el segundo momento recortado de esas filas.

### Estructura simultánea

El [argumento de eliminación sucesiva](concentracion/ronda7/nucleo.md) refuerza las dos primeras filas. Las progresiones pueden tener cualquier longitud fija, y cada posición del conjunto conservado pertenece a una familia de ciclos con todos sus contactos en ese conjunto. Los [parámetros](concentracion/ronda7/verificar_nucleo.py) permiten hasta $n^{0.0004}$ caminos simultáneos para ocho aciertos y $n^{0.02}$ para siete. Los caminos tienen $h=\lceil\log n\rceil$ pasos y comparten dos parejas extremas.

Al recorrer dos caminos en sentidos contrarios, la suma de los desplazamientos es cero. Se obtiene una relación entre productos de $4h$ primos diferentes,
$$
 \sum_{i=1}^{2h} a_i p_i q_i=0,\qquad 0<|a_i|\ll m(\log n)^4 ,
$$
donde $m$ es la cantidad de caminos exigida. En cada contacto aciertan exactamente cuatro de los primos seleccionados para la familia de caminos. Otros primos ajenos a la familia pueden acertar allí. El [refuerzo para las incidencias](concentracion/ronda7/incidencias.md) permite que cada pareja usada en los contactos de los caminos participe también en las dos progresiones. La [versión con cuadrículas](concentracion/ronda7/cuadriculas.md) garantiza incluso que estén presentes todos los puntos $x_0+id+jg$ para $0\le i,j<k$, con $k$ fijo arbitrario. Para una misma pareja en los caminos se pueden elegir cuadrículas que son traslaciones disjuntas unas de otras. La [revisión independiente](concentracion/ronda7/revisiones/revision_nucleo.md) examina la eliminación y la corrección del argumento de tolerancias. La [variante por rectángulos](concentracion/ronda7/rectangulos.md) exige una distribución de al menos tres etiquetas a cada lado. Ninguna de estas relaciones ha producido todavía una contradicción aritmética.

## 3. Qué ocurre cerca de $1/e$

Si los cortes convergen a $1/e$ y la proporción de huecos tiende a cero, los solapamientos deben concentrarse en posiciones de grado creciente y concordante entre varias familias. Esta ronda precisa cómo se distribuyen.

* [Saltos](concentracion/ronda7/saltos.md) estima las distancias entre centros de una fila. Cerca del corte, para todo exponente estrictamente mayor que $0.15545748\ldots$ se puede escoger una franja fija suficientemente estrecha para acotar las excepciones de cada fila buena por esa potencia de $n$. [Espectro](concentracion/ronda7/espectroSaltos.md) permite adaptar las dos familias de primos después de ver el salto, con más excepciones. Véase la [revisión independiente](concentracion/ronda7/revisiones/revision_saltos.md).
* La cuenta de [ciclos](concentracion/ronda7/ciclos.md) y el [paseo reversible](concentracion/ronda7/paseo.md) llevan al [método de la traza](concentracion/ronda7/traza.md), que da $m$ caminos con ventanas de longitud $O(m\log^3 n)$. El [argumento por puentes](concentracion/ronda7/puente.md) permite controlar los extremos dentro de una parte del grafo.
* Si además la redundancia de una franja fija es suficientemente pequeña respecto a $n/\log^7 n$, hay resultados para [pasos consecutivos](concentracion/ronda7/consecutivos.md) de tamaño exactamente $pq$. Las [variantes de franja completa](concentracion/ronda7/franja_completa.md) distinguen los supuestos cuantitativos para evitar coincidencias adicionales. La hipótesis de que la redundancia sea $o(n)$ por sí sola no implica esas tasas.

## 4. Por qué hay que controlar los índices exactos

El [modelo de conjuntos aproximados](concentracion/ronda7/anclas.md) construye coberturas para cualquier $0.36\le c<1/e$ si se permite desplazar cada término una fracción fija arbitrariamente pequeña de su período. También conserva los encuentros de cada pareja con $pq\le n$, en orden, dentro de la misma tolerancia relativa al producto. Se puede hacer que ambas tolerancias tiendan a cero lentamente cuando el corte se acerca a $1/e$. La construcción permite cambiar qué términos individuales de las dos clases se encuentran y puede crear encuentros nuevos cuando $pq>n$. **Los conjuntos resultantes no están obligados a ser clases de residuos.** Este ejemplo limita el uso de estimaciones aproximadas.

Se conservan los pasos previos sobre [clases aproximadas](concentracion/ronda7/casi_clases.md) y [desplazamientos relativos](concentracion/ronda7/perturbaciones.md), la [revisión de esos pasos](concentracion/ronda7/revisiones/revision_perturbaciones.md) y la [revisión de la construcción completa](concentracion/ronda7/revisiones/revisionAnclas.md). El [modelo permutado](concentracion/ronda7/permutar.md) muestra qué propiedades espectrales también pueden darse cuando se pierde la localización.

Para fases aleatorias se puede ir en sentido contrario. Exigimos que cada encuentro original de una pareja con $pq\le n$ esté cerca de uno nuevo y viceversa. Si además $|A_p|\le\lceil n/p\rceil$ para cada etiqueta y $c=0.36$, con probabilidad que tiende a uno las siguientes tolerancias fuerzan huecos.

| Tolerancia por pareja | Primos con fase uniforme e independiente, desde $n^{0.36}$ excluido | Proporción de huecos garantizada para $n$ grande |
|---|---:|---:|
| $n^{0.219}\max(p,q)$ | Hasta $\sqrt n$ | Mayor que 0,0002 |
| $n^{-0.179}pq$ | Hasta $n^{0.4475}$ | Mayor que 0,0003 |

Las fases restantes pueden depender de las primeras. La [conservación de marcas](concentracion/ronda7/rigidez_anclas.md) y el [recuento de fusiones](concentracion/ronda7/fusiones.md) usan hasta tres primos. La segunda nota también da una estimación determinista para las clases hasta un corte $Y$. Para cuatro primos se necesitan [la cuenta de encuentros](concentracion/ronda7/cuatro_anclas.md), [las ventanas locales](concentracion/ronda7/cuatro_fusiones.md), [las tolerancias relativas](concentracion/ronda7/cuatro_relativa.md) y [las proporcionales al primo mayor](concentracion/ronda7/cuatro_indice.md). En la revisión se corrigió el caso de tres encuentros concurrentes en la primera sección de la prueba relativa. Los [controles de la cuenta inicial](concentracion/ronda7/revisiones/revision_fusiones.md) y los verificadores de márgenes están incluidos. Estas estimaciones de probabilidad dejan abierta la elección excepcional de fases.

## Reproducción

Ejecutar `bash verificar.sh` en la carpeta completa. La [auditoría](AUDITORIA.md) comprueba las declaraciones de Lean y sus axiomas. Los programas racionales verifican desigualdades numéricas usadas en las pruebas escritas. El [cuaderno](Erdos688.ipynb) contiene un ejemplo de cinco posiciones y 32 primos, la tabla de multiplicidad de las distancias y las cuentas de los márgenes en las secciones 28 a 31.
