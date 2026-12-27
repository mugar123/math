# Lectura independiente de B-312 · Primer tamaño del corte 7

**Dictamen favorable** a la exclusión desde 7 en 631–732, a la primera aparición del 7 en 733 y a la frontera exacta de precios para los dos tamaños del §5 del autor. Con B-306, B-307 y B-309 resulta $L(n)=5$ en 239–732 y $L(733)=7$. Es una revisión de la prueba escrita y de sus certificados enteros.

Revisión de lectura_grande312 (OpenAI Codex), lote 200 del 27 de diciembre de 2026 UTC, rama local `r20/lectura_grande312`. Base `118280f6a5f0db9c15b2b45702e852ea833174a6`, reserva y referencia inicial `6461c8ead96844f1bd60f02131ae8ca70c5bca60`. Estado 120, prioridad 14, catálogo 251. Sin remoto. Objeto de revisión [el informe de arbol_grande](../../packets/arbol_grande/informe.md) y sus certificados de `ab1ab9807597c58fc4e6ca0282243d0b8de0d41f`.

## Alcance fijado al comenzar

Para todo entero $631\le n\le732$ se debe excluir **cada** elección de una clase por primo $7\le p\le n$ en $[1,n]$ y exhibir una desde 5. Para deducir la primera aparición del 7 en 733 se deben unir las exclusiones previas sin saltos y cotejar el testigo de 733. Su optimalidad exige excluir desde 11. En 719 y 727 interesa además la lista exacta de prefijos con continuación fraccionaria al penúltimo nivel.

El primer ensayo es rehacer el transporte de pesos sobre el destino y separar los residuos del nuevo primo de las fases anteriores. Un hijo omitido, una igualdad aceptada como desigualdad estricta o una mezcla que no complete su presupuesto invalidaría el paso correspondiente. El criterio de parada es la reconstrucción de los conjuntos y de los testigos, o la localización de un primer fallo verificable. Este alcance es finito y no decide las dos preguntas asintóticas del #688.

## 1. Los dos sentidos de la prueba

Para un primo $q\le n$, el corte $q$ admite los primos en $[q,n]$, ambos extremos incluidos. $L(n)$ es el máximo corte primo factible cuando existe. Basta verificar el extremo derecho de cada intervalo con lista de primos constante para la existencia, y el izquierdo para la imposibilidad. Toda asignación en el extremo derecho se restringe al izquierdo con las mismas clases. Cruzar un primo al acortar un testigo puede quitar una clase necesaria.

El [control independiente](control.py) vuelve a cribar por eliminación de múltiplos hasta 739 y recorre las posiciones $x=1,\ldots,n$ de cada testigo. Exige una lista del tamaño exacto y en orden de primos, con representantes enteros en rango. Para cada $x$ suma los indicadores $[x\bmod p=a_p]$. Al deducir tamaños menores comprueba de nuevo que la lista completa de primos sea idéntica en cada tamaño. Obtuve los siguientes resultados.

* Las 72 listas de [B-307](../../packets/tabla_fija/informe.md) cubren desde 5 en 239–682. Las 16 de B-312 lo hacen en 631–738. Sus extremos derechos son 640, 642, 646, 652, 658, 660, 672, 676, 682, 690, 700, 708, 718, 726, 732 y 738. En estas 16 listas, a los tamaños declarados, hay cero huecos, exceso total 3716 y suma de pares 6558.
* Coincide la lista de 733 con [el testigo de B-306](../../packets/testigos_siete/testigos.json). Sus 127 primos desde 7 dejan cero huecos. El exceso es 106, la suma de pares 364 y el grado máximo 24 en 353. Se cuentan $\sum_x(D(x)-1)$ y $\sum_x\binom{D(x)}2$ por separado una vez comprobado $D(x)\ge1$.
* Para descartar el 11 en 733 rehice los extremos por la convolución de [B-306](../../packets/testigos_siete/informe.md). El precio $w_x=\min(x,734-x,244)$ cuenta las representaciones $x=i+j$ con $1\le i\le244$ y $0\le j<490$. Para módulo $t$, quito de ambas listas los períodos completos. Si los restos de las longitudes son $s,r$, cada clase recibe una parte común $(244\cdot490-sr)/t$ y el solapamiento de dos arcos de tamaños $s,r$. Al desplazar uno se alcanzan $\max(0,s+r-t)$ y $\min(s,r)$. Por tanto el precio total es $119560$, y la suma de máximos para primos $11\le p\le733$ es $120197$. Para $p>11$, la intersección con la clase del 11 forma una sola clase módulo $11p$ por coprimalidad. La suma de los mínimos para esos módulos es $4332$. Se añade la clase del 11 una vez y de cada clase posterior solo lo que quede fuera de ella. Así nunca se descuenta más de lo contado. La unión cuesta a lo sumo $120197-4332$, lo que deja al menos $\lceil3695/244\rceil=16$ huecos.

**Enlace con los cortes anteriores.** Releí [B-307, §§2–3](../../packets/tabla_fija/informe.md) y [B-309, §§2–3](../../packets/ramas_cortas/informe.md). Para su bloque $[b,t]$ de tamaños, el prefijo contiene primos consecutivos desde 7 hasta $p\le b$. El control completo verifica en cada hoja de longitud $m\le b$ los ceros en las clases del prefijo, la no negatividad y el margen estricto tras pagar los máximos de los primos de $(p,t]$. Estos incluyen todos los que podrían usarse en cualquier tamaño del bloque, incluso si se cruzan primos. Toda elección de las clases del prefijo tiene una única fase módulo su producto. Se ensayan los desplazamientos $0\le h\le b-m$ y en ambas orientaciones cabe la ventana. En el reflejo el control usa $b+1-a-h$ en lugar de $m+1-a+h$. Los conjuntos coinciden al cambiar la variable $h$ por $b-m-h$.

En B-307 se empieza en cada bloque con el producto entero del prefijo. En B-309 se empieza con los 77 residuos del producto de 7 y 11 y se levantan todos los que quedan cada vez que se incorpora otro primo. Al aumentar el prefijo, toda continuación de una fase descartada ya era imposible. Comprobé los conjuntos vacíos tras las 680 hojas de B-307 y las 2660 de B-309, con uniones de tamaños exactamente $[7,598]$ y $[599,630]$. Para $2\le n<7$ faltan todos los primos del corte 7.

## 2. Reconstrucción de la exclusión desde 631

Fijo un inicio primo $b$ de uno de los dos bloques y un nivel de primo $p$. Escribo $S$ para el producto de los primos $7\le f<p$, $M=pS$. Una elección en esos primos anteriores queda representada por un único $u\in[0,S)$ por el teorema chino. Antes de borrar nada, mi control abre para cada $u$ superviviente una máscara con **los $p$ bits encendidos**. El bit $R$ se refiere directamente a la clase $R\bmod p$. Después de los borrados se reconstruye cada fase aún abierta como

$$
y=u+S\big((R-u)S^{-1}\bmod p\big)\in[0,M).
$$

Compruebo ambas proyecciones y la simetría del conjunto resultante por $y\mapsto b+1-y\pmod M$. La contabilidad exige que la cantidad de fases que quedan más las borradas por primera vez sea exactamente $p$ veces el número de padres.

### La desigualdad para una clase concreta

Se lee cada fila $(a,m,w,C)$ del archivo de [precios](../../packets/arbol_grande/precios.xz). Uso como posiciones almacenadas las que cumplen $\gcd(x-a,D)=1$, con $D=M$ si $p<47$ y $D=S$ en el resto. Esto identifica exactamente los ceros obligatorios, incluidos los correspondientes a un primo en que el residuo sea cero. Los pesos y costes se decodifican como enteros sin signo en orden de byte menos significativo primero. Recalculo cada máximo sumando las entradas no nulas en la casilla de $x\bmod q$, con enteros de Python. Exijo igualdad con la tabla para $p<q<m$ y con $\max w$ para $q\ge m$ hasta el extremo superior del bloque. En este último caso dos sitios distintos difieren en menos de $q$. La igualdad incluye $q=m$.

Pongo $V_r=\sum_{x\equiv r\bmod p}w_x$. Si $p<47$ solo uso $r=a\bmod p$, con $V_r=0$. En los otros niveles, los $a+jS$ para $0\le j<p$ tienen todos la misma proyección anterior y recorren **exactamente** los residuos $r$ del primo $p$. El control cobra $V_r$ según ese resto. El entero $a+jS$ puede exceder $M$, lo que no cambia las clases.

Para un desplazamiento $h$ defino

$$
I_h=[1,m]\cap[1-h,b-h],\qquad
z_h=\sum_{x\in I_h}w_x-\sum_{p<q\le b,\ q\ \mathrm{primo}} C_q .
$$

Si $V_r<z_h$ se borran los dos pares padre y residuo

$$
\begin{aligned}
&(a+h\bmod S,\ r+h\bmod p),\\
&(b+1-a-h\bmod S,\ b+1-r-h\bmod p).
\end{aligned}
$$

En efecto, $x\mapsto x+h$ y $x\mapsto b+1-x-h$ llevan $I_h$ dentro de $[1,b]$. Para cada orientación, las preimágenes de las clases anteriores son las del ancla, que solo pueden acertar sitios de peso cero. La de $p$ es $r$ y por no negatividad cuesta a lo sumo $V_r$ aun con recortes. La preimagen de cualquier clase de un primo de la cola es una clase de igual módulo. Si se permite repartir una unidad de ese primo entre sus clases, el precio que aporta es una media de precios de clase, acotada por $C_q$. Para alcanzar al menos una unidad en cada sitio todo el peso de $I_h$ debe cobrarse. Esto contradice $V_r<z_h$, incluso en la relajación fraccionaria de la cola.

Se paga hasta **$b$**, aunque $m<b$, y se omiten los primos $q>b$ aunque $m>b$. En el primer caso puede haber clases de un solo sitio que sí deben pagarse. Se mantiene la misma orientación para todos los primos. En $m=7,b=5,h=-2$ los sitios retenidos son 3 a 7. El reflejo correcto es $8-x$, mientras que usar $m+1+h-x$ enviaría el 7 fuera del intervalo.

### Traslaciones y simetría

El control enumera los solapes por longitud. Si $b\ge m$, las inclusiones completas usan $0\le h\le b-m$. Si $b<m$, recorro todas las ventanas de longitud $b$ con $h=0,-1,\ldots,b-m$, actualizando la suma al salir y entrar un sitio. Puede faltar peso en los dos extremos. No supongo monotonía en ese recorrido. En ambos casos, para $1\le t<\min(b,m)$, los otros dos solapes de longitud $t$ tienen $h=b-t$ y $h=t-m$. Al disminuir $t$ sus pesos no aumentan. Si ambos han quedado bajo el umbral o en igualdad, se puede parar. Contrasté el resultado con una enumeración directa para todos los vectores binarios de longitudes 1 a 6, $b=1,\ldots,7$ y costes del cero a la longitud del vector.

Para cada $z_h>0$ tomo la máscara de los $r$ admisibles con $V_r<z_h$ y la de sus inversos aditivos módulo $p$. Las roto en $h$ y en $b+1-h$, respectivamente. Borrar esos bits implementa los dos pares anteriores. No se restringe el ancla a estar activa. Si dos orientaciones o dos filas coinciden, un bit ya apagado permanece apagado. El control opera sobre todas las fases, incluidas las centrales.

En el verificador del autor, con $F(i)$ la suma acumulada y $K=V_r+\sum_{p<q\le b}C_q<F(m)$, el recorte izquierdo requiere $F(-h)<F(m)-K$ cuando $h<0$, y el derecho requiere $F(b-h)>K$ cuando $b-h<m$. La primera búsqueda toma el primer índice con $F(i)\ge F(m)-K$ y la segunda el primero con $F(i)>K$. Los extremos de §3 son correctos incluso cuando hay ceros. Si se recortan ambos lados falta comprobar la diferencia de las dos sumas acumuladas. Con siete unos, $b=5,h=-1,K=5$, cada comprobación separada deja seis, pero juntos quedan cinco. El autor hace también la comprobación conjunta.

El centro $c$ de la reflexión satisface $2c\equiv b+1\pmod S$ y es único porque $S$ es impar. Al pasar a $M$, el centro nuevo reduce al anterior. Escribiendo la fase como $c+t$, identificar $t$ y $-t$ conserva el conjunto de órbitas de todas las extensiones, pues tomar opuestos las permuta entre las dos fibras. En $t=0$ la fibra contiene un único punto fijo y $(p-1)/2$ pares. El redondeo hacia arriba de la mitad del cardinal se hace **por tamaño**. Esto explica los 8509 representantes de las 17017 fases iniciales por cada $b$.

**Ejemplo real de doble recorte.** Sumé aparte las progresiones de la primera fila del 19, con $a=537$, $m=719$ y peso total 79 456. El coste hasta 719 es 79 447. En $b=631$, el coste baja a 76 119. Para $h=-66$ los dos recortes por separado dejarían márgenes 38 y 2795, pero sobre $[67,697]$ el margen real es $-504$. Esa fila no permite borrar las fases 471 y 161 mediante ese traslado. En $b=641$, con coste 76 375 y $h=-49$, queda en $[50,690]$ un peso 76 387. Se pueden borrar 488 y 154 con margen 12.

### Control de los máximos del autor

En el empaquetado del autor, para base $B=2^{16}$ o $2^{32}$ cada suma parcial pertenece a una sola clase de $x-1$ y es menor que $B/2$ por la cota comprobada. En cada plegado con salto $s=2^i q$ se suman grupos disjuntos y se conserva la clase módulo $q$. Los $q$ dígitos finales contienen todas las sumas. El desfase de un sitio permuta sus nombres. Cada dígito de la comparación vale $B/2+C_q-\text{suma}$, en $[0,B-1]$ sin préstamos ni acarreos. El bit alto comprueba exactamente $\text{suma}\le C_q$. Esta cota superior basta para la prueba. Mi control exige además que se alcance en alguna clase. Tampoco depende de la precisión del gradiente de búsqueda.

## 3. Cuánto descarta cada árbol

Mi control completo compara las fases con las mezclas **después** de reconstruirlas. Ninguna lista de supervivientes entra en la inicialización de ese modo. La opción corta sí parte de las fases indicadas por las mezclas. Solo da la exclusión de sus extensiones, además de las existencias y del cálculo para el corte 11.

| Inicios del bloque | Filas | Hijos antes del borrado, sin cociente | Último nivel | Hijos de ese nivel | Restantes |
|---|---:|---:|---:|---:|---:|
| 631 a 719 | 22 854 | 5 695 866 | 107 | 642 | 0 |
| 727 | 28 986 | 1 056 865 | 127 | 1270 | 0 |

Al sumar niveles se cuentan hijos en distintos espacios de fases. El primer nivel que cierra cada inicio en estos datos fue el siguiente.

| $b$ | 631 | 641 | 643 | 647 | 653 | 659 | 661 | 673 | 677 | 683 | 691 | 701 | 709 | 719 | 727 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $p$ | 23 | 23 | 29 | 41 | 47 | 53 | 71 | 71 | 79 | 97 | 101 | 97 | 101 | 107 | 127 |

Se reconstruyeron 5 873 270 máximos de clase en las 51 840 filas nuevas. Los recuentos de hijos borrados por primera vez con $b<m$, $b=m$ y $b>m$ fueron respectivamente 5 004 896, 1 710 201 y 320. Su suma es 6 715 417. La diferencia respecto de los 6 752 731 hijos abiertos es la suma de las fases que sobreviven en algún nivel y se usan como padres en el siguiente. En particular sí hay que pagar primos posteriores a la longitud de una fila. En 17 339 filas se descartan fases de más de un inicio.

Para comprobar la primera eliminación de cada órbita en el orden del autor, tras cada borrado tomé una vez la órbita de $(u,R)$ y $(b+1-u,b+1-R)$ reducidos en los módulos correspondientes. Para cada orientación hay a lo sumo un $h$ posible porque $S>b+m$ y $1-m\le h\le b-1$. Del padre se obtiene ese $h$ y del residuo se recupera $r=R-h\pmod p$, usando en ambos pasos la misma orientación. Entre los casos válidos tomé el primero en orden de $(V_r,j,h)$, donde $j=(r-a)S^{-1}\bmod p$. La cuenta de órbitas se contrasta en cada nivel con la diferencia entre las cantidades de representantes antes y después. Coinciden las 1 669 886 primeras eliminaciones con recortes en ambos extremos del primer bloque. En total hubo 3 357 716 primeras eliminaciones de órbitas, 43 590 de ellas con margen uno.

## 4. Frontera de la relajación por precios

Para el corte 7 en el tamaño $n$, se fija una clase en cada primo de $[7,k]$ y se permite distribuir una unidad por cada primo $k<q\le n$. Una fase excluida en un nivel anterior tampoco puede aparecer en una solución de esta relajación. De haber tal solución, los primos recién fijados se podrían liberar conservando sus distribuciones puntuales. La exclusión en §2 impide esa solución.

Los conjuntos de supervivientes son los siguientes, contando también los reflejos.

* **719 después de 103.** Son $345,346,347,373,374,375$, entendidos módulo el producto de los primos desde 7 hasta 103.
* **727 después de 113.** La primera columna indica todas las clases hasta 109 por sus residuos. Cada entrada de la segunda columna da una opción en 113.

| Fase hasta 109 | Residuos del 113 |
|---:|---|
| 346 | 7, 22, 105 |
| 347 | 23, 106 |
| 381 | 27, 57 |
| 382 | 28, 43, 58 |

Para obtener esta tabla, $728\equiv50\pmod{113}$, luego el reflejo lleva $r$ a $50-r$. Por ejemplo, la fase común 382 tiene residuo 43 en 113 y se refleja en $(346,7)$. No se puede deducir la clase de 113 mirando solo el centro hasta 109. En la fase de control de 727 tras 97, 364 coincide con su reflejo. Verifiqué que está entre las 659 fases absolutas pendientes en ese nivel, sin deducir que las demás admitan mezclas.

### Comprobación constructiva

Para cada una de las nueve mezclas de [mezclas.json](../../packets/arbol_grande/mezclas.json) y [fases.json](../../packets/arbol_grande/fases.json) construí una matriz final de masas, también para cada reflejo. Comprobé los residuos de las fases módulo cada primo fijado, el nivel, el denominador $d=10000$, la pertenencia de cada término a la cola y la reserva no negativa **primo por primo**. Los números de sitios libres, primos libres, términos, déficit y reserva coincidieron individualmente con las nueve filas de §5 del autor.

Sea $U$ el conjunto de sitios libres, $l=|U|$, $e_x$ el déficit positivo o cero inicial de $x$ en unidades del denominador, $D=\sum_{x\in U}e_x$ y $B$ el saldo agregado. Para evitar depender de un reparto arbitrario del sobrante, multipliqué todos los importes por $l$ y destiné a cada sitio $x\in U$ la cantidad $l e_x+B-D$. La suma de esos pagos es exactamente $l B$. Basta ir tomando un primo $q$ con saldo y aplicar tantas unidades como se puedan a la clase $x\bmod q$ hasta saldar el importe de $x$. El acierto simultáneo de otros sitios solo aumenta su carga. Se asigna al prefijo la masa puntual $ld$ en sus clases fijas.

Recalculé desde la matriz completa la suma $ld$ en cada primo y la carga total de cada sitio. Tras dividir por $ld$, la carga es al menos 1 en todos ellos y al menos $1+(B-D)/(ld)$ en los libres. Para el reflejo se permutaron las entradas de cada fila de la matriz por $r\mapsto n+1-r\pmod q$ y se cotejaron de nuevo los presupuestos, las clases del prefijo y las demandas. Esta prueba admite todos los precios reales no negativos. Multiplicar las desigualdades de carga por un precio y sumar da un coste por primo acotado por el máximo de clase. También cubre los precios que valen cero fuera de cualquier ventana y los transportados por una reflexión.

Así, las 6 y 10 fases son exactamente las que admiten continuación fraccionaria. Al fijar una clase del 107 o del 127 quedan $6\cdot107=642$ y $10\cdot127=1270$ hijos por examinar. Tras las 22 y 71 filas respectivas no queda ninguno. Esto prueba que en orden creciente hacen falta y bastan esos niveles para excluir por precios **todas** las ramas de cada tamaño. No demuestra optimalidad del número de filas, ni necesidad de esos primos con otros órdenes o al descontar intersecciones.

**Segundo cotejo de los hijos finales.** Repetí como cálculo auxiliar el recorrido inverso que describe el autor, separado del control por máscaras. Para cada hijo absoluto $y$ y cada fila final, ensayé $Y=y$ y $Y=b+1-y$. Tomé el representante centrado de $Y-a\pmod S$ como $h$ y, solo si $1-m\le h\le b-1$, sumé directamente los pesos retenidos. Cobré la clase $(Y-h)\bmod p$ sobre la fila completa y los máximos posteriores hasta $b$. Contando una sola vez cada fila que sirve, en 719 hay 502 hijos para los que sirve una única fila, y en 727 hay 1012. Retirar la última fila deja abiertos cuatro hijos del primer grupo y dos del segundo. En cada grupo el mínimo sobre hijos del mejor margen de sus filas es uno. Estas cuentas auxiliares miden la sensibilidad de los datos guardados.

## 5. Conclusión para el problema

La lista de primos permanece constante desde cada uno de los 15 inicios del §3 hasta inmediatamente antes del siguiente primo. El último de esos intervalos termina en 732. Por tanto se excluye el corte 7 en los 102 tamaños de 631 a 732 para toda asignación de una clase por primo. Las exclusiones anteriores enlazan en 598–599 y 630–631, sin asumir monotonía entre esos pares. La existencia en 733 y el descarte de 11 establecen que **733 es el primer tamaño que admite el corte 7 y $L(733)=7$**.

En 239–732 se tiene $L(n)=5$. Son 494 valores, de los que 432 son posteriores a 300. Para los casos exactos de este dictamen, poniendo $q=L(n)$, los exponentes positivos factibles forman el intervalo $(0,\log q/\log n)$. Por debajo del extremo se pueden asignar clases arbitrarias a los primos adicionales. Desde el extremo, incluido este, cualquier cobertura se extendería a los primos desde el siguiente primo después de $q$, ya excluidos. En consecuencia $\varepsilon_n=\log q/\log n$ es un supremo no alcanzado.

El último testigo del 5 prueba también $L(n)\ge5$ en 734–738. El precio del 11 en 733 y la ausencia de primos nuevos hasta 739 dan allí $L(n)\le7$. Este dictamen no elige entre 5 y 7 en esos cinco tamaños. El siguiente paso es cotejar allí los testigos o las exclusiones de los trabajos de continuación, conservando el centro de reflexión como división modular por dos si se investiga un extremo par.

## 6. Qué se comprobó y qué queda fuera

Leí las instrucciones de la copia, el estado, el obstáculo, la ficha y los relevos pertinentes. En el diario y la tabla histórica de intentos la lectura fue parcial. Cotejé las nueve fuentes de la [ficha B-312](../../../docs/research/priority-state.json) y los diez archivos de evidencia de su relevo de autor. En la copia solo se añadió a ese paquete el recibo de control corto. Leí íntegros el informe, el verificador y las cuatro fuentes de búsqueda de B-312, las pruebas de B-306, B-307 y B-309 y los dictámenes de [lectura_siete306](../lectura_siete306/informe.md), [lectura_tabla307](../lectura_tabla307/informe.md) y [lectura_ramas309](../lectura_ramas309/informe.md). No uso las ampliaciones de sus anexos como premisas.

**Crédito.** El árbol, el uso de varias clases del nuevo primo con una fila y los certificados de B-312 corresponden a arbol_grande. El orquestador produjo B-307 y B-309 y proporcionó pilotos a la investigación. La lista desde 7 y el descuento de la intersección con el 11 proceden de testigos_siete. La [nota del 27](../../prior_work/parciales-27.md) recoge los antecedentes de David Balsa, Juan Beltran y Nicolas Fernando Martini sobre precios, ramas o intervalos entre primos. Se conserva la atribución de los testigos de 240 y 250 de B-307 como variantes de las coberturas de Beltran. No afirmo prioridad mundial.

Para esta revisión desarrollé el control de máscaras por resto del primo nuevo, el barrido por longitudes de solape y la comprobación de las matrices completas. El reparto uniforme del saldo sigue la idea del dictamen de B-307 y aquí escala por el número de sitios libres. No tomé código ni resultados intermedios de una comprobación del orquestador de B-312. Tampoco se importa código de los paquetes. Los únicos insumos de mi control son los datos indicados por huella.

No repetí la búsqueda ni los pilotos. No certifico sus tiempos ni optimalidad, ni la reproducibilidad de los redondeos en otro entorno. Los datos se deciden con aritmética exacta. La búsqueda trabaja con los residuos individuales al pasar a C++ y permite escalas de hasta $2^{24}$. Para $m\le800$ y primos desde 7 se tiene $\lceil800/7\rceil2^{24}=1929379840<2^{31}$ por clase. En cambio el producto desde 7 hasta 59 supera $2^{64}$. En esta revisión tanto los módulos como las fases y las sumas se mantienen en enteros de Python. No volví a consultar los sitios externos, no ejecuté Lean, no integré cambios y no modifiqué el estado matemático.

### Falsaciones

Las catorce alteraciones se ensayan después de comprobar las huellas. Se exige el motivo de rechazo. Abarcan pérdida de un primo, residuo booleano, hueco en 733, mezcla vacía, uso de un primo fijado, exceso por primo, olvido de la clase excepcional en 113, igualdad por doble recorte, máximo rebajado y primo omitido, cierre incompleto de hermanos, pérdida de un reflejo y retirada de la última fila en cada uno de los dos árboles.

Un ejemplo que separa hijos se obtiene en $n=p=47$ con el único peso unitario en 1, ancla 0 y padres 0 y 48 módulo el producto hasta 43. De los 94 hijos permanecen los de residuos 1 y 0 respectivamente. Son los que cobran el peso completo en las orientaciones posibles para estos padres. Cobrar cero a todos los hermanos borraría ambos incorrectamente. El ensayo del primo omitido toma también peso unitario en 1 y el primo 53, que puede cobrarlo íntegramente aunque la fila termine en 47.

## 7. Reproducción y versiones

En Linux con Python 3.12.14, desde la raíz de la copia. Los comandos de fallo salen con código 10 y los positivos con 0.

~~~sh
a=research/packets/arbol_grande/verificar.py
f=research/reviews/lectura_grande312/control.py
python3 -B experiment.py
python3 -B "$a" --frontera --historia --detalle
python3 -B "$a" --self-test
python3 -B -O "$a" --self-test
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
python3 -B -O "$f" --completo
python3 -B tools/verification/packet_gate.py lint-verifier "$f" --strict-warnings
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El experimento en 43 dio cero huecos con el 3 y capacidad 41 al retirarlo. Su corte estricto 6 corresponde a incluir el 7. El control de autor con frontera e historia duró 71,186 s de reloj. Sus dos controles negativos rechazaron las nueve alteraciones previstas. En el control propio corto, con límite de memoria de 2 GiB, medí 1,899 s de CPU y 102 144 KiB de memoria residente máxima. Con `-O`, 1,917 s y 105 428 KiB. Las dos ejecuciones negativas consumieron 1,319 y 1,706 s de CPU. Se usó un único proceso de cómputo a la vez.

El control completo propio con `-O` duró 239,954 s de CPU y 397,109 s de reloj, con 105 568 KiB de memoria residente máxima. Una primera versión sin el recuento adicional por órdenes de eliminación confirmó también, con Python sin optimizar, las fases de frontera y el cierre de ambos árboles. En los 45 niveles coincidieron con el control del autor las columnas de representantes antes y después del borrado y las cantidades de filas. El análisis estático del control pasó sin avisos. Pasaron `git diff --check` y el control local de 2804 archivos públicos. Se comprobó el espacio en blanco de los dos ficheros nuevos también con `git diff --check --no-index` frente a `/dev/null`.

~~~text
ANTERIORES 7 630 3340 239 682
ONCE 119560 120197 4332
CONTROL_OK completo 102 51840
CONTROL_OK B-312 corto 642+1270 hijos mezclas 9 fases 6+10
CONTROL_OK B-312 completo 7..732 mezclas 9 fases 6+10
VIOLATION: 14 alteraciones rechazadas por su causa
~~~

Volví a cotejar la referencia local en `5a63ec0c40a033a0531fcf13f05549d47b81cca3` con versiones 121, 14 y 255. Las fuentes de la ficha y las evidencias del autor conservan las mismas huellas. Tampoco cambiaron los paquetes que proporcionan los antecedentes ni sus dictámenes aquí citados.

Huellas SHA-256 de las fuentes y de las entradas de la prueba, incluidas las identificadas por la ficha y el relevo. Las rutas parten de la raíz de la copia.

~~~text
8d67c8002a63cb51b4e6b1f7b4e43428af53d13d6f38b082eefdd7f7327d1991  research/packets/arbol_grande/informe.md
6cb26f1d81aafc736a05e2fb5c3e6853cad09109fd3869b5162e9b3284d3e615  research/packets/arbol_grande/verificar.py
4f33f2c5edfbacb4e47b51c02f757e2c1c77fa7143c646a204c49a2c792f56fe  research/packets/arbol_grande/precios.xz
b89f333581ae44a21df71bed7ac865d64d113bfb2d596d637abaccceab915f63  research/packets/arbol_grande/coberturas.json
f4eb62654b2b343727e33b18d334964a93ea4886ba4cad0027ca691bb084e5e7  research/packets/arbol_grande/mezclas.json
1ea3fb5876fa3747c7a28b0254bf74415c20d8b5cf98eebde8e5ea4b287267be  research/packets/arbol_grande/fases.json
e112fbb738f1e6e5b16b23c0acbadee564b047c28752deacb9b9b86e6dceba96  research/packets/arbol_grande/busqueda/generar.py
88a713783f20e90bba4a56706f486fbc02ec772fb3a8027e026f9851f935fa42  research/packets/arbol_grande/busqueda/fases.py
d478847f66e9fcf6c28dcd39dd8879ae2c52926ed18d3108e6b4fed61d76c694  research/packets/arbol_grande/busqueda/precios.cpp
f150c0309160141de641bbb1d84d145c8b8bed1389c87e6b2058f50a20a01987  research/packets/arbol_grande/busqueda/repetir.sh
0c7674bca0a32374696265269f576f999d6dee7687ba8e96037058bddc755c55  research/packets/ramas_cortas/informe.md
d285e600af96bfc2d309954b086631362a0dd69d615f9da1fc444c838fd2c45e  research/packets/ramas_cortas/verificar.py
21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33  research/packets/ramas_cortas/datos.json.xz
f1d37c7d3f0aff30b130ea3dcd757ebf1729ef24db1d30b6afeae112f110a13f  research/packets/ramas_cortas/busqueda/tree.py
1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c  research/packets/tabla_fija/informe.md
b20d2d57decf70cfdc2515f15876572085f285ba486eea7f2884a6ba1371c88f  research/packets/tabla_fija/verificar.py
0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742  research/packets/tabla_fija/coberturas.json
3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66  research/packets/tabla_fija/exclusiones.json
65486eb00d8efc0898df7d3b408453fafe7e3e7f90df5b7720276e40ade10928  research/packets/tabla_fija/busqueda/dual.cpp
1e56b05f8e5fcb01e8c52c48b8a42e0351e3f7b28863422bc5503413392ce46b  research/packets/testigos_siete/informe.md
662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4  research/packets/testigos_siete/testigos.json
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
c19231376ad649a2676252d50f6518f18c1c2ec94c6544162e0f274268def949  research/reviews/lectura_grande312/control.py
~~~
