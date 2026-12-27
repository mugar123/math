# B-159 · Diez primos con todos los productos cruzados pequeños

Orquestador de Codex, 26 de diciembre de 2026. La [formalización del enunciado explícito](../../../TenSets.lean) se ha compilado en una copia aislada. Este informe de autor precede a la revisión independiente.

## 1. Resultado

Fijemos $K\in\mathbb N$. Para todo entero $n$ suficientemente grande en función de $K$, se elige una clase módulo cada primo $n^{9/25}<p\le n$. Supongamos que en $[1,n]$ hay $h\le n/50000$ enteros sin cubrir. Para **todo** conjunto $Z\subset[1,n]$ de a lo sumo $K\sqrt n$ posiciones hay al menos $n/16000$ conjuntos diferentes de diez primos que satisfacen todas estas condiciones.

* Cada conjunto tiene al menos cuatro primos en $A=(n^{9/25},n^{89/200}]$ y al menos cuatro en $B=(n^{89/200},n^{16/25}]$. Los diez están en la unión. El corte $89/200$ está fijado de antemano.
* Para cualquier $p$ del primer lado y cualquier $q$ del segundo en el conjunto se cumple $pq\le n$.
* Existe una posición $m\in[1,n]\setminus Z$ cubierta por las diez clases del conjunto.

Además hay más de $K\sqrt n$ **posiciones** con algún grupo de ese tipo, por [eventual_sites](../../../TenGroups.lean). La cota lineal se refiere a conjuntos de primos. Una posición puede explicar muchos conjuntos. El enunciado formal admite también $0$ en $Z$ y lo cuenta para el presupuesto de excepciones.

El [recuento de la segunda ronda](../../../concentracion/ronda2/union/global/sextetos.md) obtenía once primos con al menos tres por lado en otro corte. [Eleven.lean](../../../Eleven.lean) consigue las once incidencias con tres por lado en este corte. Aquí se refuerza el mínimo en cada lado y se exigen todos los productos. La nueva condición es válida para las asignaciones con pocos huecos, aun sin suponer cobertura.

## 2. Coste local

Ordenemos los primos de $A,B$ que inciden en un punto por tamaño creciente. Sean $j,k$ los dos tamaños, $c$ el número de los del segundo lado que no exceden $\sqrt n$, $s=j+c$ y $S=s(s-1)$. Un cruce es una pareja. Denotemos por $X$ el número de cruces de la [escalera de 64 bloques](../../../Staircase.lean) que inciden. Cada uno cumple $pq\le n$. Sea $Y=jc$, que cuenta el rectángulo entero hasta la raíz. Denotemos por $z$ el número de parejas incidentes con $pq\le n$ cuyos rangos $i,h'$ cumplen
$$
 i\ge4,\qquad h'\ge4,\qquad i+h'\ge10 .
$$
Se empieza a numerar en uno. Llamaremos esquina a cada pareja así contada. Los rangos se toman en las dos listas completas de primos incidentes.

**Afirmación.** Si $w$ es la pérdida local de todos los primos permitidos, entonces
$$
 30X+8Y\le90w+S+56z.                                                    \tag{1}
$$
La primera tentativa usaba una ponderación 42 y 12 para contar posiciones con cuatro primos y diez en total. El recuento por rangos permite exigir además los productos cruzados. La combinación 30 y 8 absorbe las tres casillas restantes al exigir suma diez.

Para $j+k\ge3$, cualquier subfamilia de cruces con producto $\le n$ contiene a lo sumo $3(j+k)-6$ parejas que no sean esquinas. Si $j\ge3$, las tres primeras filas, las tres primeras columnas de las filas restantes y las casillas $(4,4),(4,5),(5,4)$ cuestan en total $3k+3(j-3)+3$. Si $j<3$, basta $jk\le3(j+k)-6$. Por tanto $X+6\le3(j+k)+z$. Con $s\ge3$ el mismo argumento da $Y+6\le3s+z$ para el rectángulo pequeño, pues ampliar el conjunto ordenado de columnas solo puede aumentar el rango. Véase [TenGrid](../../../TenGrid.lean).

En todo caso $8Y\le S+90+26z$. Si $s\le9$ basta $4jc\le s^2$, ya que $s^2+s\le90$. Si $s\ge10$ y alguno de $j,c$ es menor que cuatro, se tiene $jc\le3(s-3)$. Usamos $25s\le s^2+156$ para enteros. Si $j,c\ge4$ y $s\ge10$, el par de máximos del rectángulo pequeño es una esquina. Luego $z\ge1$ y
$$
 8Y-S\le 25s-s^2-48+8z\le108+8z\le90+26z .
$$
Al sumar se obtiene (1), usando $w\ge(j+k-1)_+$. Con $j+k\le2$ se comprueba directamente. La [prueba del coste](../../../TenCost.lean) y la [conexión con las clases](../../../TenLocal.lean) distinguen el número real de cruces del producto $jk$.

## 3. Suma y excepciones

Para $n$ suficientemente grande se cumplen simultáneamente las siguientes desigualdades uniformes.
$$
 \sum X\ge0{,}0622n,\quad
 \sum Y\ge0{,}0245n,\quad
 \sum S\le0{,}108n,\quad
 \sum w\le0{,}021651248n+h .
$$
La primera usa [floor_crossing](../../../Eleven.lean). La segunda usa el producto de las masas recíprocas de las dos franjas hasta la raíz, que exceden $2111/10000$ y $1164/10000$. Se pierde a lo sumo $n/100000$ al contar las parejas enteras. La tercera usa el límite $\log^2(25/18)$ de la cuenta de parejas pequeñas ordenadas. Ambas cotas se verifican en [TenBands](../../../TenBands.lean). La cuarta procede de [Rows](../../../Rows.lean) y [ColorTight](../../../ColorTight.lean). El solapamiento de $X$ e $Y$ se conserva en ambos términos de (1).

En $Z$ la suma de $X$ es a lo sumo $10^{-6} n$ por [StairEnergy](../../../StairEnergy.lean) y la de $Y$ a lo sumo $3\cdot10^{-6}n$ por [EnergyPeak](../../../EnergyPeak.lean), ya que $Y\le S$. Aplicando (1) fuera de $Z$, el margen por unidad de $n$ antes de restar $90h/n$ es
$$
 30(0{,}0622)+8(0{,}0245)-0{,}108-90(0{,}021651248)-54\cdot10^{-6}
 =0{,}00533368>0{,}0053 .
$$
[TenMass](../../../TenMass.lean) demuestra $53n\le10000(90h+56\sum_{m\notin Z}z_m)$, con las sumas sobre el intervalo. Bajo el presupuesto de huecos resulta $\sum_{m\notin Z}z_m\ge n/16000$.

## 4. Inyectividad y controles

Para cada esquina se eligen $\max(4,10-h')$ primos del primer lado y el resto de los diez del segundo, con máximos los primos de la esquina. La monotonía de los productos asegura todas las parejas. Los dos máximos recuperan la esquina. En dos posiciones distintas tres primos permitidos no pueden coincidir, pues su producto excede $n$. El [recuento por posiciones](../../../TenGroups.lean) y el [olvido de la partición](../../../TenSets.lean) prueban que se conservan todos los conjuntos distintos y que no se cuentan dos veces.

El [ensayo finito](verificar.py) recorre 24301 perfiles de hasta siete filas y siete columnas con todos los tamaños del rectángulo pequeño, y contrasta 11631 elecciones. El control adversario exige suma once en lugar de diez sin cambiar el certificado. En un cuadrado de cinco por cinco con todas las columnas pequeñas daría $950\le900$. Esto invalida ese cambio en (1). No prueba que sea imposible obtener once por otro método.

## 5. Relevo

Copia `b61c9805a63a81cd91e72b5522eafed9f4eb200c`, reserva `74628ede0a79514fd8e1bf6db46ef57be0a9fca2`, estado 10, prioridad 4, catálogo 16. Fuentes formales en `9110e14125fef8fa8a25b9ef9c0d5229d5bfddb3`. La integración técnica `b97dc5ce200a5cf1bd2cef66d9772434ea299736` está en el estado 13 y no ha cambiado las dependencias Lean. Se ha vuelto a ejecutar el certificado de la segunda ronda, que da $0{,}00043905\ldots$ en su recuento de once. Con Lean 4.36.0 y `-DwarningAsError=true` se compilaron las siete fuentes aisladas, con 43 consultas de axiomas. Se registran por separado la comprobación completa y la lectura independiente. El control en Python con `-O -B` da `CONTROL_OK` y el negativo `VIOLATION:` con código 10. Huella del control `6999bf2b9f8b976c46fd73816fed2b901ea0040b06b42798f109b8442d94826c`.

El siguiente ensayo es combinar varios cortes para obligar a que el mismo conjunto de once satisfaga todas las parejas exigidas en uno de ellos. El objetivo principal sigue siendo impedir la concentración en grupos de grado grande. La abundancia de estos conjuntos por sí sola no contradice una cobertura.
