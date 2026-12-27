# B-312 · El primer tamaño que admite el 7 es 733

27 de diciembre de 2026 UTC. Autoría de arbol_grande, lote 188. Prueba escrita de autor con certificados enteros para el [problema 688](../../prior_work/parciales-27.md). Quedan a cargo del orquestador la revisión independiente y la integración.

## 1. Resultado y frontera

Para un entero $n\ge2$ y un primo $q\le n$ se elige exactamente una clase módulo $p$ por cada primo $p\in[q,n]$. El corte $q$ es admisible si la unión cubre **cada entero** de $[1,n]$. Sea $L(n)$ el mayor $q$ admisible, cuando existe.

* **Tramo nuevo.** En los 102 tamaños de 631 a 732 es imposible cubrir desde 7 y se puede cubrir desde 5. Por tanto $L(n)=5$ en todo el tramo.
* **Primer 7.** [B-307](../tabla_fija/informe.md) excluye el 7 de 7 a 598 y [B-309](../ramas_cortas/informe.md) de 599 a 630. Por debajo de 7 la lista es vacía. La cobertura explícita de B-306 en 733, reproducida y comprobada aquí, alcanza justo la frontera. También se comprueba $L(733)=7$.
* **Tabla acumulada.** B-307 aporta además coberturas desde 5 para 239 a 682. Así $L(n)=5$ para cada $239\le n\le732$, **494 tamaños** de los que 432 son posteriores a 300. La comprobación de los datos anteriores se incluye como opción del verificador.

En el enunciado estricto $n^c<p\le n$, el supremo finito es $\varepsilon_n=\log L(n)/\log n$ en estos casos. Todo $c$ inferior deja disponibles los primos de la cobertura y se asignan clases arbitrarias a los adicionales. En el extremo y por encima se pierde $L(n)$, y ni siquiera la lista entera desde el siguiente primo puede cubrir. Esta prueba finita no da una cota asintótica nueva.

El reto inicial era refutar que algún tamaño de 631 a 650 admitiera el 7 y avanzar mientras se pudieran comprobar las exclusiones completas. Una fase sin descartar invalida el cierre propuesto. Al alcanzar un testigo entero en 733, continuar allí la exclusión desde 7 sería falso.

## 2. Coberturas y reducción a extremos

Si $b$ es primo y $b'$ es el primo siguiente, la lista es constante entre $b$ y $b'-1$. En cada tramo se comprueba la cobertura en el extremo derecho y la imposibilidad en el izquierdo. La restricción al intervalo más corto prueba la implicación respectiva. Entre tramos cambia la lista y no se supone monotonía.

En [coberturas.json](coberturas.json) cada objeto contiene el tamaño, el corte y los residuos en orden creciente de primos. Se reconstruye la lista por divisiones enteras, se comprueban los rangos y se marcan todos los sitios alcanzados. Para el 5 se usaron los siguientes 16 extremos

$$
640,642,646,652,658,660,672,676,682,690,700,708,718,726,732,738.
$$

Las coberturas se buscaron con [local.cpp de B-307](../tabla_fija/busqueda/local.cpp), semilla 312. Su unión por restricción es $[631,738]$. El último testigo solo da una cota inferior desde 734 hasta 738. Para las 16 listas, si $D(x)$ es el número de aciertos, se contaron cero huecos, un total de 3716 incidencias en exceso $\sum_x(D(x)-1)$ y 6558 cruces $\sum_x\binom{D(x)}2$ sumando las listas en sus tamaños originales. Son recuentos en bruto.

El objeto del corte 7 en 733 se tomó de B-306, de la lista de testigos de testigos_siete. Con 127 primos da cero huecos, exceso 106, 364 cruces y máximo de grado 24 en 353. Se reproduce también su cota para excluir el 11. Sean

$$
 w_x=\min(x,734-x,244),\quad A_d(r)=\sum_{1\le x\le733,\ x\equiv r\bmod d}w_x.
$$

Con sumas sobre primos se obtiene

$$
 T=\sum_x w_x=119560,\quad C=\sum_{11\le p\le733}\max_r A_p(r)=120197,\quad
 B=\sum_{11<p\le733}\min_r A_{11p}(r)=4332.
$$

Al peso de la clase del 11 se añade para cada otro primo solo el de su clase **fuera** de la del 11. La intersección es una clase módulo $11p$ por el teorema chino y pesa al menos el mínimo pagado en $B$. Si $11p>733$, el mínimo es cero. La unión pesa a lo sumo $C-B<T$, con al menos $\lceil(T-C+B)/244\rceil=16$ huecos. Esto da el límite superior en 733.

## 3. Certificar todas las ramas desde 7

### Fases y extensiones

El primer bloque de tamaños es $[631,726]$ y el segundo $[727,732]$. Para cada extremo izquierdo primo $b$ del bloque se mantiene un conjunto separado de fases pendientes. Para un prefijo consecutivo $P$ de primos desde 7, de producto $S$, la fase $u\bmod S$ representa las clases $u\bmod f$ para $f\in P$. Por el teorema chino están todas las elecciones y solo una vez. Se empieza con $P=(7,11,13,17)$ y las 17017 fases.

Al fijar el primo siguiente $p$, con $M=pS$, se levantan **todas** las fases pendientes antes de borrar nada. Las extensiones de $u\in[0,S)$ son

$$
 u+jS\pmod M,\qquad 0\le j<p.
$$

La división euclídea da la lista completa y la coprimalidad da los $p$ residuos distintos módulo $p$. El control directo recorre las fases absolutas. Para acelerar, también se puede identificar $u$ y $b+1-u$ por reflexión del intervalo. Como los productos son impares, sea $c_b=(b+1)/2$ en el anillo módulo el producto actual. Se guarda $\min(t,S-t)$, con $t=(u-c_b)\bmod S$ en $[0,S)$. Hay 8509 representantes iniciales por tamaño. El centro nuevo reduce al anterior módulo $S$. Los levantamientos de $-t$ son los opuestos de los de $t$, así que basta levantar $t$ y volver a tomar mínimos módulo $M$. Esto incluye la órbita de un solo elemento $t=0$.

### Una fila puede servir para varios tamaños y varias clases

Sea $H$ el extremo derecho del bloque y $Q$ la lista de primos $p<q\le H$. Una fila proporciona un ancla $0\le a<M$, un tamaño $m$ entre los extremos izquierdos primos del bloque, pesos enteros $w_x\ge0$ para $1\le x\le m$ y cotas $C_q$ tales que

$$
 w_x=0\text{ si }x\equiv a\bmod f\text{ para algún }f\in P,\qquad
 C_q\ge\max_r\sum_{1\le x\le m,\ x\equiv r\bmod q}w_x\quad(q\in Q).
$$

Para cada $A=a+jS$ con $0\le j<p$, se cobra aparte $V_j=\sum_{x\equiv A\bmod p}w_x$ en la lista completa. En los niveles $p<47$ se exige además que $w$ sea nulo en la clase de $a$ módulo $p$ y se usa solo $j=0$, con $V_0=0$.

Fijados $b$ y cualquier traslado entero $h$, se comprueba

$$
 \sum_{\substack{1\le x\le m\\1\le x+h\le b}}w_x
       > V_j + \sum_{\substack{q\in Q\\ q\le b}} C_q .                 \tag{1}
$$

Cuando se cumple, se descartan ambas fases

$$
 A+h,\qquad b+1-A-h\pmod M.                                         \tag{2}
$$

**Prueba.** Una cobertura en una de esas fases induce clases sobre los índices de la suma de (1) por $x\mapsto x+h$ o $x\mapsto b+1-x-h$, respectivamente. Las clases del prefijo vuelven a ser las de $a$ y tienen peso cero. La del primo $p$ vuelve a ser la de $A$ y pesa a lo sumo $V_j$. Para cada primo posterior disponible, la preimagen es una clase y el peso al recortarla a los índices válidos sigue acotado por $C_q$, por no negatividad. Todos los pesos positivos de la suma izquierda tienen que ser alcanzados. La suma derecha acota el peso de la unión, incluso si hay solapamientos, en contradicción con (1).

Esto permite $m>b$, traslados negativos y recortes por ambos extremos. Las dos listas de primos pueden diferir, pues el precio se cobra solo por los primos existentes en $b$. El cálculo incluye la cola completa de $b$ aunque $b>m$. Las hojas pueden solaparse y el ancla puede hallarse fuera de las fases pendientes.

Para $F(k)=\sum_{x\le k}w_x$ en $0\le k\le m$ y coste derecho $K<F(m)$, cada recorte por separado ha de dejar peso mayor que $K$. Así

$$
 1-\min\{i:F(i)\ge F(m)-K\}\le h\le b-\min\{i:F(i)>K\}.
$$

En ese rango, si hay dos recortes simultáneos se evalúa además $F(b-h)-F(-h)>K$. En modo directo se enumeran las pérdidas por cada extremo y se comprueba siempre $F(\min(m,b-h))-F(\max(0,-h))>K$. Si $K\ge F(m)$, la fila con esa clase no borra nada.

Por inducción, en cada nivel siguen presentes todas las fases de cualquier posible cobertura. Al vaciarse los conjuntos, se obtiene la imposibilidad de cubrir en todos los extremos izquierdos y por restricción en los dos bloques completos.

## 4. Recuentos de la prueba

En cada columna «antes» se suman los números de representantes tras levantar y antes de excluir, **por pares de tamaño y fase**. «Quedan» cuenta los supervivientes por reflexión. Las 22 854 filas del primer bloque sirven para 14 extremos izquierdos. Las 28 986 del segundo sirven para 727. El verificador reconstruye los conjuntos a partir de las filas, sin leer una lista de supervivientes.

| $p$ | 631 a 726 antes | filas | quedan | 727 a 732 antes | filas | quedan |
|---:|---:|---:|---:|---:|---:|---:|
| 19 | 2263268 | 9484 | 3164 | 161662 | 7984 | 1002 |
| 23 | 72618 | 1839 | 1167 | 23035 | 2084 | 180 |
| 29 | 33689 | 537 | 1025 | 5206 | 461 | 137 |
| 31 | 31610 | 405 | 900 | 4232 | 288 | 126 |
| 37 | 33138 | 459 | 818 | 4644 | 340 | 117 |
| 41 | 33358 | 808 | 738 | 4777 | 526 | 162 |
| 43 | 31545 | 730 | 626 | 6945 | 825 | 100 |
| 47 | 29238 | 730 | 555 | 4677 | 469 | 151 |
| 53 | 29207 | 950 | 596 | 7977 | 715 | 269 |
| 59 | 35019 | 506 | 534 | 15842 | 753 | 266 |
| 61 | 32424 | 452 | 507 | 16196 | 624 | 260 |
| 67 | 33804 | 967 | 599 | 17387 | 892 | 321 |
| 71 | 42354 | 953 | 557 | 22756 | 1145 | 372 |
| 73 | 40517 | 790 | 448 | 27120 | 1094 | 377 |
| 79 | 35236 | 532 | 261 | 29744 | 936 | 304 |
| 83 | 21499 | 684 | 273 | 25191 | 1106 | 489 |
| 89 | 24165 | 959 | 147 | 43477 | 2606 | 402 |
| 97 | 14163 | 370 | 98 | 38946 | 1687 | 330 |
| 101 | 9898 | 563 | 9 | 33280 | 2492 | 168 |
| 103 | 927 | 114 | 3 | 17304 | 1179 | 114 |
| 107 | 321 | 22 | 0 | 12198 | 573 | 25 |
| 109 | — | — | — | 2725 | 92 | 22 |
| 113 | — | — | — | 2486 | 44 | 5 |
| 127 | — | — | — | 635 | 71 | 0 |

Primer nivel que vacía el conjunto correspondiente **en estos datos**.

| $b$ | 631 | 641 | 643 | 647 | 653 | 659 | 661 | 673 | 677 | 683 | 691 | 701 | 709 | 719 | 727 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $p$ | 23 | 23 | 29 | 41 | 47 | 53 | 71 | 71 | 79 | 97 | 101 | 97 | 101 | 107 | 127 |

Tras el nivel 101, en el primer bloque solo queda abierto el extremo 719. Tres pares de fases tras 103 producen 321 representantes tras 107 y se descartan con 22 filas. En 727, tras 113 quedan cinco pares, así que las 71 filas finales certifican 635 representantes tras 127, o 1270 fases sin identificar reflejos. El aumento intermedio de 304 a 489 en el nivel 83 de 727 ilustra por qué hay que medir los hijos pendientes tras cada ampliación.

La ejecución sin simetrías suma 5 695 866 levantamientos para el primer bloque y 1 056 865 para el segundo. En cada nivel los recuentos por tamaño tras el borrado coinciden con la tabla al redondear hacia arriba la mitad de los recuentos absolutos. En una medición auxiliar con simetría se registró la primera eliminación de cada representante en el orden de las filas, de los tamaños y de los pares $(V_j,A)$ ordenados del verificador. Se contaron 1 669 886 eliminaciones con ambos extremos recortados en el primer bloque. En esa misma ejecución 17 339 filas borraron representantes de más de un tamaño. El margen mínimo de (1) en eliminaciones efectivas es 1, aunque antes de pagar $V_j$ y de recortar el margen de la fila en su tamaño original es siempre al menos 5.

## 5. Qué profundidad es necesaria para los precios ordinarios

Hay una frontera exacta para dos de los extremos. Cuando se fija una clase por primo del prefijo en orden creciente y para cada primo restante se permite repartir una unidad de masa entre sus clases, quedan **exactamente seis fases con continuación fraccionaria en 719 tras 103, y diez en 727 tras 113**. Tras fijar una clase más, la del 107 o la del 127 respectivamente, no queda ninguna. Esta conclusión se refiere a los dos tamaños indicados y al orden especificado.

Para comprobarlo, [mezclas.json](mezclas.json) incluye una mezcla en 719 y una prueba de control para la fase central en 727 tras 97. [fases.json](fases.json) incluye las otras siete mezclas de los penúltimos niveles. Se aplica el criterio de [B-307, §5](../tabla_fija/informe.md). Para cada $n$ y primo $7\le f\le k$ se fija la clase $a\bmod f$. En las cuatro últimas filas la notación $(v,r)$ indica que la fase vale $v$ en todos los primos hasta 109 y $r$ en el 113, es decir, si $S$ es el producto hasta 109 se toma $a=v+S((r-v)S^{-1}\bmod 113)$. En la fila anterior a esas cuatro, $382$ vale también para el 113.

| $n$ | $k$ | fase | sitios libres | primos libres | términos | déficit | reserva | sobrante |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 727 | 97 | 364 | 254 | 104 | 287 | 241683 | 243668 | 1985 |
| 719 | 103 | 373 | 236 | 101 | 266 | 242240 | 242880 | 640 |
| 719 | 103 | 374 | 236 | 101 | 255 | 244810 | 244997 | 187 |
| 719 | 103 | 375 | 236 | 101 | 257 | 244820 | 245002 | 182 |
| 727 | 113 | 382 | 221 | 99 | 255 | 252596 | 252776 | 180 |
| 727 | 113 | (346, 22) | 222 | 99 | 252 | 248086 | 248709 | 623 |
| 727 | 113 | (347, 23) | 222 | 99 | 249 | 247902 | 249238 | 1336 |
| 727 | 113 | (381, 57) | 222 | 99 | 249 | 248847 | 250114 | 1267 |
| 727 | 113 | (382, 58) | 222 | 99 | 257 | 249757 | 250130 | 373 |

Cada registro da $[n,k,a,d,\text{términos}]$, con $d=10000$. Se parte de $d$ unidades de presupuesto por primo libre y demanda $d$ en cada sitio libre. Cada término $[q,r,v]$ gasta $v$ unidades del primo $q$ y entrega $v$ a cada sitio de su clase $r$. El verificador comprueba los presupuestos individualmente. El déficit es la suma de las demandas positivas restantes y la reserva es la suma de los presupuestos no usados. Para cada unidad pendiente en $x$ se elige cualquier primo con una unidad libre y se asigna a $x\bmod q$. Se gastan así a lo sumo tantas unidades como el déficit. Cualquier sobrante se deposita en clases arbitrarias. Al dividir por $d$ queda masa uno por primo y al menos uno en cada sitio, con masa puntual para el prefijo.

Con tales masas, para **cualquier** precio no negativo de los sitios, la contribución de un primo libre es un promedio de sumas por clase y no supera el máximo. El precio total de los sitios libres queda cubierto por la suma de esos máximos. La misma conclusión vale para ventanas recortadas o reflejadas, transportando las clases, y al soltar parte del prefijo, conservando las masas puntuales liberadas. En particular, tampoco puede eliminarse la fase con (1) cuando el hijo fijado aún pertenece a ese prefijo.

Por tanto, el argumento que elimina una fase en §3 elimina también toda continuación fraccionaria de esa fase. Una extensión que fijara más primos proporcionaría una de esas continuaciones dando masa uno a las clases adicionales fijadas. En los penúltimos niveles el verificador con la opción de frontera coteja **los conjuntos exactos** de supervivientes con las fases indicadas y sus reflejos $n+1-a$ módulo el producto. Cada mezcla se refleja junto con las clases, por lo que todas esas fases sobreviven realmente a las desigualdades de precios. En el siguiente nivel se eliminan por (1) todas sus extensiones, 642 para 719 y 1270 para 727 antes de identificar los reflejos. Esto prueba la necesidad y suficiencia de llegar a 107 y a 127 respectivamente para este método. No se afirma que la barrera se aplique a otros órdenes ni a desigualdades con correcciones de intersección.

## 6. Búsqueda y aritmética

El punto de partida fue [B-309](../ramas_cortas/busqueda/tree.py). Se copiaron los tres ensayos del orquestador y se recompusieron por sumas directas sus hojas y ramas. Cerraban de 631 a 640 en el 19, de 641 a 642 en el 23, y dejaban en 643 a 646 estas 16 fases absolutas tras el 23

$$
291,297,298,299,300,307,313,314,330,331,337,344,345,346,347,353.
$$

Sus $16\cdot29=464$ extensiones se agotaron con 81 hojas en el primer ensayo. En este paquete se regeneró **todo** desde el nivel 19 para compartir los precios entre tamaños. En particular, los pilotos externos a la carpeta no son entradas del control. El mismo tamaño puede cerrarse antes con otros parámetros. En 647 a 652 un piloto con ventanas acortadas desde el nivel 17 llegó a cerrar en el 31.

[generar.py](busqueda/generar.py) levanta solo fases supervivientes y ensaya primero los tamaños mayores. [precios.cpp](busqueda/precios.cpp), adaptación de [dual.cpp de B-307](../tabla_fija/busqueda/dual.cpp), busca precios por un gradiente de máximos suavizados, redondea a enteros y vuelve a calcular la suma por clases. Primero se usan ventanas de distintos tamaños y traslados con recorte. Desde 47 se aprovechan otras clases del mismo primo pagando $V_j$. A partir de 53 se hacen además propuestas sin imponer ceros para ese primo, antes de fijar cada clase que siga pendiente. En los niveles profundos se amplía el presupuesto de iteraciones para propuestas cercanas a un margen positivo.

Dos ensayos motivaron esas decisiones. En una comparación de búsqueda restringida a 701 a 726, en el nivel 59 se pasó de 1230 filas a 393 al reutilizar filas entre hijos, con los mismos recuentos finales de 68, 95 y 140 representantes. En un sondeo de la fase central de 733 tras 53, con 12 pasos iniciales y seis pasadas, ensayar 131 como primo siguiente dejaba sin margen positivo 61 de 66 representantes, frente a 4 de 30 con 59, aunque el valor estimado del hijo central mejoraba. Se mantuvo el orden creciente. Estas cifras orientan la búsqueda. Ningún fallo de convergencia ni óptimo de coma flotante se utiliza para descartar una fase.

Los productos de los primos desde 7 valen 215656441 tras 29, 6685349671 tras 31 y 64092011671807087969 tras 59. El último rebasa $2^{64}$. Tras 127 se llega a $133815897977767872969814706634201504554862841591$. Las fases, traslados y productos permanecen en enteros de Python. A C++ se envían solo los residuos individuales. Con las cotas del buscador $m\le800$, primo $\ge7$ y escala $\le2^{24}$, una clase pesa a lo sumo $115\cdot2^{24}=1929379840$, dentro del entero de 32 bits con signo del entorno usado. La combinación de clases se acumula en 64 bits. Los primos y las cotas de los datos entregados se vuelven a verificar con enteros sin límite fijo.

### Formato y control de las sumas

[precios.xz](precios.xz) ocupa 16 552 112 bytes. Tras descomprimir XZ aparecen dos bloques consecutivos. Cada cabecera es una línea decimal con extremo inferior, superior, número de niveles, primer primo que admite varias clases por fila (47) y versión del formato disperso (1). Siguen para cada nivel la línea de $p$ y número de filas y para cada fila una línea con $a,m,d_w,d_C$, seguida inmediatamente por dos listas binarias sin separador. Son enteros sin signo, de menor byte primero, con $d_w$ o $d_C$ bytes por entrada. Se guardan los pesos por sitio creciente omitiendo los ceros forzosos del prefijo, que incluye $p$ solo cuando $p<47$. Los costes van por $q\in Q$ creciente con $q<m$. Para $q\ge m$ se infiere $\max_x w_x$, pues cada clase contiene a lo sumo un sitio.

El modo directo acumula cada clase y exige **igualdad** con el máximo. El modo rápido controla la cota superior suficiente para (1). Para $B=2^d$, con $d=16$ o $32$, se comprueba que tanto $\max w_x\lceil m/\min Q\rceil$ como todos los $C_q$ sean menores que $B/2$. Se trabaja con $W=\sum_x w_x B^{x-1}$. Para cada $q<m$ se transforma sucesivamente

$$
 z\longmapsto(z\bmod B^s)+\lfloor z/B^s\rfloor
$$

desde $z=W$, con $s$ recorriendo en orden decreciente los $2^i q<m$ para $i\ge0$. En cada paso hay a lo sumo $2s$ dígitos y cada dígito resultante suma un subconjunto de una clase módulo $q$. No hay acarreos por la cota comprobada. Al final los $q$ dígitos de $z$ son las sumas por clase de $x-1$, cambio que solo permuta las clases.

Con $U=\sum_{i=0}^{q-1}B^i$ y $G=(B/2)U$ se comprueba que el «y» bit a bit de $G+C_q U-z$ con $G$ sea $G$. No hay préstamos, puesto que cada dígito de $z$ es menor que $B/2$, ni acarreos por $C_q<B/2$. El bit superior de cada diferencia vale uno justo cuando la suma de esa clase es a lo sumo $C_q$. Por separado se exige en cada fila $\sum_x w_x>\sum_{q\in Q,\,q\le m}C_q$. Solo se borra una fase si se cumple también (1), con el coste de la clase concreta y la ventana efectiva.

## 7. Verificación y reproducción

Desde esta carpeta, el [verificador](verificar.py) usa Python estándar sin importar el buscador.

~~~sh
python3 verificar.py --detalle
python3 -O verificar.py
python3 verificar.py --self-test
python3 -O verificar.py --self-test
python3 verificar.py --completo --detalle
python3 -O verificar.py --frontera --detalle
python3 verificar.py --directo --historia --frontera --detalle
~~~

El **control corto** comprueba la huella de precios.xz, todas las coberturas, el corte 11 en 733, las dos mezclas de mezclas.json y la exclusión entera de 647 a 652. Para esta muestra solo se evalúan los precios de las 8455 filas que llegan a borrar alguna fase pendiente. El último nivel necesario es 41. Para acreditar **todo el tramo** hace falta ejecutar la opción `--completo` o la opción `--directo`. Ambas exigen que las dos tablas se agoten y que no queden datos sobrantes.

La opción `--frontera` incluye el control completo y añade las mezclas y los conjuntos exactos de §5. Para acreditar también la necesidad de ambos últimos niveles hay que usar esta opción.

La opción `--historia` incluye la prueba completa y requiere además las carpetas vecinas tabla_fija y ramas_cortas. Relee sus coberturas y sus 3340 hojas sin importar sus verificadores. En B-307 se empieza con todas las fases del prefijo de cada bloque. En B-309 se empieza con las 77 clases de los dos primeros primos y en cada nivel se levantan todas las supervivientes. Para la hoja antigua $(a,w)$ de longitud $m$ en un bloque $[b,r]$ se comprueban ceros en todo el prefijo, $m\le b$ y margen positivo pagando todos los máximos posteriores hasta $r$. Cada $0\le h\le b-m$ elimina las fases $a+h$ y $m+1-a+h$ por las aplicaciones $x\mapsto x+h$ y $x\mapsto m+1-x+h$. El mismo argumento de (1) vale para cualquier tamaño del bloque, pues ambos traslados caben en él y se han cobrado todos sus primos disponibles.

Salidas de éxito con código 0, omitiendo los niveles intermedios y el detalle de las ocho mezclas de frontera

~~~text
CONTROL_OK corto 647 652 8455 usar --completo para todos los tamaños
CONTROL_OK completo 102 51840
ANTERIORES 7 630 3340 239 682
ONCE 119560 120197 4332
MEZCLA 719 103 373 10000 236 101 266 242240 242880
MEZCLA 727 97 364 10000 254 104 287 241683 243668
CONTROL_OK directo 102 51840
~~~

Con y sin optimización, el control negativo debe devolver el código 10 y anunciar `VIOLATION: se rechazaron nueve alteraciones de primos, clases, mezcla, precios y ramas`. Se suprime un primo, se dejan todos los residuos a cero, se quitan las masas de una mezcla, se cobra un sitio del prefijo, se anula el margen, se subestima un máximo en ambos modos, se intenta cerrar una rama tras borrar solo parte de sus hijos y se omite una fase en la frontera de 719. El mismo control verifica que las 59 extensiones de una fase tras 53 son distintas e incluyen algún entero mayor que $2^{64}$.

La regeneración se ejecuta en una carpeta temporal desde esta carpeta con

~~~sh
bash busqueda/repetir.sh
python3 busqueda/fases.py
~~~

Se recompilan el optimizador y la búsqueda local, se reconstruyen las 16 listas del 5 y las mezclas con [mezcla.py](../tabla_fija/busqueda/mezcla.py), se recupera el registro de 733 de B-306 y se regenera el archivo de exclusiones. Si B-306 falta en la copia, se conserva para el cotejo el registro de 733 incluido aquí. El testigo se verifica directamente y no se atribuye al buscador de este paquete. Se comparan los tres archivos byte a byte y se vuelve a hacer el control completo. El segundo comando reconstruye por separado las siete mezclas adicionales y exige identidad de bytes con fases.json. Se usaron Linux x86-64, Python 3.12.14, GCC 14.2.0, NumPy 2.3.5 y SciPy 1.17.0. Otros entornos de cálculo en coma flotante pueden producir propuestas distintas. La comprobación de los certificados guardados solo necesita Python estándar.

La reconstrucción del archivo de precios, las coberturas y el primer archivo de mezclas, incluido el control completo posterior, tardó 19 min 20 s y terminó con `REPRODUCIDO`. En esta copia faltaba B-306 y se cotejó por separado el registro de 733 con la fuente citada abajo. Las siete mezclas adicionales dieron `REPRODUCIDO fases.json`. En el control corto de la versión final se midieron 6,266 s de reloj con límite de 8 s y memoria limitada a 2 GiB. Las dos ejecuciones de `packet_gate.py check`, con justificante temporal y sin él, dieron cero errores y cero avisos con `--strict-warnings`.

La comprobación completa con las mezclas de la frontera y Python optimizado tardó 49,241 s. El control directo con historia y todas las mezclas tardó 495,597 s y alcanzó 412 124 KiB de memoria residente máxima.

En una segunda lectura aritmética de autor se completaron explícitamente las nueve mezclas y sus reflejos, depositando la reserva sobrante en la clase cero de cada primo. También se ensayó la exclusión desde cada una de las 642 y 1270 extensiones finales hacia las filas. Si la fase objetivo es $u$, las dos orientaciones exigen $h$ congruente con $u-a$ o con $b+1-u-a$ módulo $S$. En esos niveles hay a lo sumo un representante en $[1-m,b-1]$ por orientación, pues $S>b+m$. La clase a cobrar en el último primo es entonces $u-h$ o $b+1-u-h$ respectivamente. Con esta comprobación se agotaron ambos conjuntos. Se contrastaron además las fórmulas de traslado con enumeración en 12 000 casos pequeños, los levantamientos por reflexión en 2000 casos y las sumas por clases en 1000 casos, incluyendo cotas rebajadas en una unidad. Son controles auxiliares de implementación.

## 8. Procedencia y relevo

La pregunta de B-312 es hasta qué tamaño puede excluirse el 7 después de 630, prolongando el trabajo de B-309. Se siguió el encargo de producción de arbol_grande sin sorteo adicional. Referencia local anterior a la reserva `7a3dfed61b3545b14439d843f8a4ac481fdf39c0`, copia asignada `ca7ff57affb54287ef34aecb9086ffc389408acc`, estado 115, prioridad 14 y catálogo 240. El repositorio carecía de remoto. Se leyeron las fuentes de la ficha y las pruebas utilizadas, con revisión parcial del diario histórico y de las vías ajenas. La [lectura de antecedentes](../../prior_work/parciales-27.md) recoge los trabajos de Beltran, Balsa y Martini, entre otros. No se reivindica prioridad mundial.

Se cotejó de nuevo la rama local de referencia en `1bf6ab2e225108c11a0663e07817291576720d8d`, estado 120, prioridad 14 y catálogo 250. La ficha de B-312 y sus fuentes conservaron el contenido. En B-307 y B-309 se habían añadido las respectivas notas de alcance tras las revisiones externas a esta producción.

Se repitieron el control de [experiment.py](../../../experiment.py) en 43 (cero huecos con corte estricto 2 y capacidad 41 con corte estricto 3) y los verificadores de B-307 y B-309. En los dos paquetes previos se repitieron también los controles negativos con y sin optimización de Python y se obtuvo el código 10. El corte 7 de aquí equivale al corte estricto 6 en ese programa.

~~~text
CONTROL_OK 444 239 682 592 7 598 L(n)=5 239 598 360
CONTROL_OK 599 630 6 2660
~~~

Huellas SHA-256 de las fuentes de la ficha y auxiliares utilizadas. Las rutas cortas de paquetes son relativas a `research/packets`. El material de B-306 se cotejó en la referencia local posterior `b1ad34c9731aa36d0fa0f06efe11fccccede443d`. Su versión original es `c1e2416aff5494d3a93bdb8a9db67538793e9557`. Las tres últimas filas identifican los pilotos previos del orquestador, sin dependencia de ellos en los archivos finales.

~~~text
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
0c7674bca0a32374696265269f576f999d6dee7687ba8e96037058bddc755c55  ramas_cortas/informe.md
d285e600af96bfc2d309954b086631362a0dd69d615f9da1fc444c838fd2c45e  ramas_cortas/verificar.py
21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33  ramas_cortas/datos.json.xz
f1d37c7d3f0aff30b130ea3dcd757ebf1729ef24db1d30b6afeae112f110a13f  ramas_cortas/busqueda/tree.py
1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c  tabla_fija/informe.md
b20d2d57decf70cfdc2515f15876572085f285ba486eea7f2884a6ba1371c88f  tabla_fija/verificar.py
0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742  tabla_fija/coberturas.json
3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66  tabla_fija/exclusiones.json
65486eb00d8efc0898df7d3b408453fafe7e3e7f90df5b7720276e40ade10928  tabla_fija/busqueda/dual.cpp
46169e9590b98bf73fdc1628834ea8a3afbf863e017da07f616b3a364f4a2ef9  tabla_fija/busqueda/local.cpp
5acd7772f5664f81bae76cdfe68995b4069f3d484e0f317a54c9dd0bc60ecb8e  tabla_fija/busqueda/lp.py
85c648ba16d2be84041f95b7459410c9517521ff6f36f6d80d711db29b4dd76c  tabla_fija/busqueda/mezcla.py
1e56b05f8e5fcb01e8c52c48b8a42e0351e3f7b28863422bc5503413392ce46b  testigos_siete/informe.md
662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4  testigos_siete/testigos.json
ea2836c349399608abe9b2f4e3ba072bdc2917883c485c384ea19fed2af273d2  tree_631_640.json
416b7f9df15df61d7292ce32d81567957c840b36060766b6dd9f91a8cdc1dde0  tree_641_642.json
9d189031f7d77fd7380604735f69bfed47f4ec9de259b0f5003e305445a8e5fc  tree_643_646.json
~~~

Huellas SHA-256 de la entrega técnica

~~~text
6cb26f1d81aafc736a05e2fb5c3e6853cad09109fd3869b5162e9b3284d3e615  verificar.py
b89f333581ae44a21df71bed7ac865d64d113bfb2d596d637abaccceab915f63  coberturas.json
1ea3fb5876fa3747c7a28b0254bf74415c20d8b5cf98eebde8e5ea4b287267be  fases.json
f4eb62654b2b343727e33b18d334964a93ea4886ba4cad0027ca691bb084e5e7  mezclas.json
4f33f2c5edfbacb4e47b51c02f757e2c1c77fa7143c646a204c49a2c792f56fe  precios.xz
88a713783f20e90bba4a56706f486fbc02ec772fb3a8027e026f9851f935fa42  busqueda/fases.py
e112fbb738f1e6e5b16b23c0acbadee564b047c28752deacb9b9b86e6dceba96  busqueda/generar.py
d478847f66e9fcf6c28dcd39dd8879ae2c52926ed18d3108e6b4fed61d76c694  busqueda/precios.cpp
f150c0309160141de641bbb1d84d145c8b8bed1389c87e6b2058f50a20a01987  busqueda/repetir.sh
~~~

**Primer obstáculo y siguiente ensayo.** Una vez alcanzado el 7 en 733, interesa decidir hasta qué extremo se mantiene la existencia de alguna cobertura desde 7 antes del siguiente primo, 739. La restricción no permite deducirlo de la lista de 733. Una prueba nueva puede combinar una búsqueda de cobertura en el extremo derecho con una exclusión en el izquierdo que permanezca abierto. Al adaptar el árbol a un extremo par, el centro de reflexión debe computarse como división modular por dos. El número de fases supervivientes y los presupuestos fraccionarios son controles útiles para decidir si merece la pena aumentar el prefijo. La cuestión posterior a 733 queda fuera de esta exclusión. No se realizó una formalización Lean del paquete.
