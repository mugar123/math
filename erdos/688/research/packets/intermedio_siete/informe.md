# B-315 · Todas las coberturas del 7 en 734

Orquestador de Codex, lote 194, 27 de diciembre de 2026 UTC. Base c00d59b9d3335b602fede8c051efe123e176a3cc, copia con reserva 6d05511cbe8df77cc114fd6c82608a4eac9427fd. Continuación de los [resultados parciales del problema 688](../../prior_work/parciales-27.md) a petición del usuario. A partir del primer testigo de B-306 y del método de B-312 se ha conseguido clasificar una familia completa. La receta de B-312 se empleó cuando estuvo disponible, sin cambiar sus fuentes.

## 1. Resultado

Sea $\mathcal P$ el conjunto de los 127 primos de 7 a 733, ambos incluidos. Una elección es una tupla $(a_p)_{p\in\mathcal P}$ con $0\le a_p<p$. Cubre si para todo $1\le x\le734$ existe algún $p$ tal que $x\equiv a_p\bmod p$.

**Teorema finito, con certificado entero.** Existen exactamente

$$
2\cdot24! = 1\,240\,896\,803\,466\,478\,878\,720\,000
$$

elecciones que cubren. Una es la [lista de 127 residuos](734.json), en orden creciente de los primos. Todas se obtienen permutando las posiciones que se asignan a 24 primos y aplicando, si se quiere, la reflexión $x\mapsto735-x$ a todas las clases. En particular, el vector de las primeras cien clases es único salvo reflexión. En una orientación se reúnen **21 clases en el sitio 356**. Todos los ejemplos comparten el perfil siguiente, con el sitio de grado 21 en 356 o en 379.

| Grado | 1 | 2 | 3 | 4 | 21 |
|---|---:|---:|---:|---:|---:|
| Sitios | 649 | 78 | 5 | 1 | 1 |

Son 845 incidencias, 111 coberturas de exceso y 309 intersecciones por parejas contadas con multiplicidad. El punto de grado 21 aporta 210 de esas intersecciones y cuesta 20 de exceso.

En los cinco tamaños que faltaban entre las listas de B-306 se obtiene

$$
L(734)=7,\qquad L(735)=L(736)=L(737)=L(738)=5.
$$

Aquí $L(n)$ es el máximo corte primo inclusivo admisible. Como en la formulación original el extremo es estricto, para cada uno de estos tamaños hay cobertura con el exponente real $c$ exactamente cuando $c<\log L(n)/\log n$. La igualdad está excluida.

## 2. Cómo se fuerzan las primeras cien clases

Se usa el método de precios de Balsa y Beltran con las familias y los recortes de B-312, programa de arbol_grande integrado en ab1ab9807597c58fc4e6ca0282243d0b8de0d41f. El argumento se detalla aquí para que la clasificación pueda comprobarse por separado. Fijado un vector de clases para los primeros primos, un precio no negativo sobre cada sitio que las clases no alcanzan permite descartar el vector si el peso total excede la suma de los mayores precios de una clase por cada primo aún libre.

El [árbol](precios.xz) parte de todas las $7\cdot11\cdot13\cdot17=17017$ tuplas de clases iniciales. En cada nivel añade el siguiente primo $p$, desde 19 hasta 563. Si $S$ es el producto de los primos anteriores desde 7, cada tupla se escribe como una fase $u$ módulo $S$ por el teorema chino de los restos. Sus $p$ continuaciones son $u+jS\bmod Sp$ para $0\le j<p$. Se examinan sin suponer que la fase provenga de una posición del intervalo.

Sea $M=Sp$. Una fila guarda un ancla $a\bmod M$, precios enteros $w_x\ge0$ para $1\le x\le734$ y capacidades $C_q$ para cada $q\in\mathcal P$ mayor que $p$. El control exige las condiciones siguientes.

1. Si $x\equiv a\bmod f$ para algún primo anterior $f$ desde 7, entonces $w_x=0$. En los niveles $p<47$ se requiere además $w_x=0$ para $x\equiv a\bmod p$.
2. Para todo $q>p$ en la lista, $C_q$ es al menos la suma de $w$ en cualquier clase módulo $q$. Se escribe $C=\sum_{q>p} C_q$ y se exige $C<\sum_x w_x$.
3. En los niveles $p<47$ se toma $c=a$. Si $p\ge47$ se prueban todas las alternativas $c\equiv a\bmod S$. Definimos $d(c)=\sum_{x\equiv c\bmod p} w_x$, que en el primer caso vale cero.

Para un entero $-733\le h\le733$ sea $I_h=\{x\in[1,734]:1\le x+h\le734\}$. Si

$$
\sum_{x\in I_h} w_x>C+d(c),                                      \tag{1}
$$

se pueden eliminar las fases $c+h$ y $735-c-h$ módulo $M$. En efecto, por la biyección sobre la imagen $x\mapsto x+h$ o $x\mapsto735-(x+h)$, toda clase conserva la condición de congruencia en la preimagen. Las clases anteriores solo pueden cubrir peso cero. El primo $p$ puede pagar a lo sumo $d(c)$, incluso si se le cuentan los pesos fuera de $I_h$. Los demás pagan a lo sumo $C$ en conjunto. Una cobertura completa contradiría (1) en la imagen de $I_h$. En particular, se admite un recorte **solo** si se verifica la desigualdad estricta con el peso realmente retenido.

Por inducción sobre los 96 niveles, toda tupla realizable sobrevive. El cálculo con enteros da los recuentos siguientes. En esta tabla se distinguen los dos sentidos de una fase reflejada.

| Último primo | Filas del nivel | Tuplas que quedan |
|---:|---:|---:|
| 19 | 8577 | 3190 |
| 23 | 3239 | 454 |
| 47 | 784 | 456 |
| 101 | 10031 | 1968 |
| 127 | 4892 | 116 |
| 131 | 467 | 16 |
| 173 | 53 | 14 |
| 373 | 462 | 38 |
| 389 | 30 | 2 |
| 563 | 1 | 2 |

Se recorrieron **3 535 165 continuaciones**, desde 48 055 padres, y se usaron 81 793 filas con 8 376 892 cotas. En 563 quedan exactamente el prefijo del testigo y su reflejo. Por ejemplo, la clase módulo 7 solo puede ser 6 o 1. La parte de la prueba que usa las dos ventanas en el §4 ya se podría hacer al llegar al 173.

## 3. La cuenta exacta

El prefijo de cien primos de [734.json](734.json) deja estos 30 sitios libres.

~~~text
17 116 154 260 306 311 331 336 341 346 351 353 354 355 358
366 380 381 401 404 406 416 420 436 453 463 464 630 687 731
~~~

Quedan 27 primos, de 569 a 733. Puesto que $2\cdot569>734$, una clase de estos primos toca a lo sumo dos sitios. Al examinar las diferencias de los 30 sitios, las únicas clases que alcanzan dos de ellos son

| Primo | Pareja |
|---:|---|
| 571 | 116, 687 |
| 577 | 154, 731 |
| 613 | 17, 630 |

Como $30=27+3$, se necesitan las tres parejas y todos los demás primos han de ir a sitios libres distintos. Los 24 sitios restantes están entre 260 y 464. Para cualquiera de los 24 primos, dos sitios distintos de esa lista dan clases distintas, y la clase de cada uno de ellos solo toca ese sitio en todo el intervalo. En efecto $464-569<1$ y $260+569>734$. Por tanto cualquier biyección de esos 24 primos con esos 24 sitios da una cobertura. Se obtienen $24!$ vectores diferentes, todos con el mismo perfil de incidencias.

La reflexión $a_p\mapsto735-a_p\bmod p$ envía biyectivamente estos vectores a los de la otra orientación. Las dos familias son disjuntas porque el resto del 7 cambia de 6 a 1. Los dos prefijos del §2 están realizados y todos los vectores que cubren están contados exactamente una vez. En particular, el factor $24!$ no cuenta permutaciones de la lista de primos. Se mantienen los módulos en orden y se cambian las clases que se les asignan.

## 4. Dos ventanas y la función de Jacobsthal

Si una elección de las clases para $\mathcal P$ cubriera $[1,735]$, su restricción a $[1,734]$ exigiría $a_7\in\{1,6\}$. Al restringirla a $[2,735]$ y trasladar una unidad a la izquierda, la clase módulo 7 sería $a_7-1\bmod7$, en $\{0,5\}$. Tal elección no cubre $[1,734]$ por el §2. Los primos disponibles no cambian de 733 a 738. Se excluye así el corte 7 en 735–738.

Sea $M_*=\prod_{p\in\mathcal P}p=733\#/5\#$, donde el símbolo $\#$ indica el primorial. Denotemos por $j(M_*)$ el menor entero positivo $k$ tal que cada intervalo de $k$ enteros consecutivos contiene algún coprimo con $M_*$. Cada vector de clases corresponde a un único $t\bmod M_*$ mediante $t\equiv-a_p\bmod p$. La condición de cobertura en el sitio $x$ equivale a $\gcd(t+x,M_*)>1$. La existencia en 734 y la imposibilidad en 735, para esta lista **fija** de primos, dan

$$
\boxed{j(M_*)=735}.
$$

En un periodo módulo $M_*$ hay exactamente $2\cdot24!$ comienzos de bloques máximos. Ambos enteros contiguos a cada bloque son coprimos con $M_*$, puesto que en caso contrario el bloque se prolongaría a 735. Esta es la conexión con la formulación de Jacobsthal en el [informe de julio](https://erdosproblemaday.com/report/688).

Faltan dos comprobaciones para los máximos $L(n)$. Las [siete listas del 5](cinco.json) cubren de 683 a 738 por los tramos que empiezan en los primos 683, 691, 701, 709, 719, 727 y 733. En cada tramo se comprueba la lista del último tamaño y se restringe a los anteriores sin perder primos. Para excluir el 11 en 734 se repite el descuento de B-306. Se toma $w_x=\min(x,735-x,244)$, $U_m$ el máximo peso de una clase módulo $m$ y $D_m$ el mínimo. La unión de las clases desde 11 pesa a lo sumo
$$
\sum_{11\le p\le734} U_p-\sum_{11<p\le734} D_{11p}.
$$
Se cobra primero el 11. Cada primo posterior pierde al menos la clase de su intersección con el 11, que por coprimalidad tiene módulo $11p$. La diferencia entre el peso total y esa cota superior es 3716. Se excluyen así el 11 y cualquier corte superior. Junto con B-306, B-307, B-309 y B-312 esto cierra todos los valores de 239 a 906.

## 5. Reproducción y alcance

Desde el directorio de este paquete basta uno de los dos controles completos.

~~~sh
python3 verificar.py --completo --detalle
bash tuplas.sh
~~~

* El [programa de Python](verificar.py) usa la biblioteca estándar. Construye todas las fases absolutas como enteros de precisión arbitraria. Suma las cargas por bloques binarios y comprueba la ausencia de acarreos con un bit de guarda. Un primo de la cola tiene a lo sumo $\lceil734/p\rceil$ sitios por clase. Se elige un ancho con el que todas las sumas parciales y todos los topes están por debajo de la guarda. Al sumar la guarda y el tope y restar la carga, el bit sigue encendido justamente cuando la carga no supera el tope. La prueba sin opciones solo confirma las coberturas, el descuento, la huella y la terminación de los dos prefijos dados. Para verificar su exhaustividad se debe usar el árbol completo.
* El [programa de C++17](tuplas.cpp) lee los mismos datos, pero usa tuplas de residuos y suma los pesos de cada clase por separado. Exige que el precio registrado sea el máximo exacto y recorre todas las traslaciones con imagen no vacía. [tuplas.sh](tuplas.sh) ejecuta el cálculo y contrasta los dos prefijos con la lista de 734 mediante la parte final de Python. Este segundo recorrido no identifica tuplas por simetría. Para los dos programas la cuenta final es independiente del orden en que aparezcan las tuplas.
* La prueba negativa usa la opción `--self-test` y devuelve el código 10. Detecta siete alteraciones y comprueba dos recortes cuyo coste iguala el margen. La igualdad no autoriza eliminar una fase. Las salidas normales y con optimización de Python son iguales.
* El archivo comprimido [precios.xz](precios.xz) usa el formato binario de B-312. Empieza con la cabecera de bloque 734, 738, 96, 47, 1. Cada nivel lleva el primo y el número de filas en decimal. La cabecera de cada fila consta del ancla, la longitud 734 y dos anchos en bytes. Siguen en orden de menor a mayor byte los pesos de los sitios no anulados de antemano y los precios de los primos libres en orden creciente. Los SHA-256 del archivo comprimido y del flujo descomprimido son respectivamente 835a6008f2507648c1186a1599c73c291407cc1a4a4215e00d562277585a483d y f071166ae7c699a6d531085394bf89e2687fead538b2a0fa90cb935331ed89c4.
* En el proyecto completo, [busqueda/repetir.sh](busqueda/repetir.sh) reproduce la búsqueda en un directorio temporal con el generador y el optimizador de B-312 y el buscador del 5 de B-307. Se usaron g++ 14.2 y Python 3.12. La búsqueda inicial del 7 por centros y programación entera con límites de tiempo no había dado un testigo. La lista proviene de completar los pares tras el árbol hasta 563. La búsqueda usa redondeos y sus decisiones pueden variar en otro equipo. La demostración sobre los archivos entregados es entera.

**Límites y relevo.** Es una prueba finita apoyada en cálculo de autor. La revisión matemática independiente y la formalización son etapas distintas. Para estudiar una posible extensión, interesa si las coberturas de un intervalo extremo deben forzar un prefijo muy concentrado también para otros cocientes de primoriales. Un dato en 734 no implica esa rigidez en la escala asintótica ni reduce $1/e$.
