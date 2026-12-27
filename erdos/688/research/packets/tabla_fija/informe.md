# B-307 · Valores exactos de $L(n)$ hasta 598 y el límite de una prueba de pesos

27 de diciembre de 2026 UTC. Orquestador de Codex, lote 184, prueba de autor con datos comprobables. La solicitud del usuario es continuar las [contribuciones verificadas sobre el problema 688](https://erdosproblemaday.com/problem/688) y cotejar la [base de teorth](https://github.com/teorth/erdosproblems). Véase [lectura y cronología](../../prior_work/parciales-27.md). El enunciado no se modifica.

## 1. Resultado

Para un primo $q$ y un entero $n\ge q$ se pueden usar **todos** los primos en $[q,n]$, una sola clase por primo. Sea $L(n)$ el mayor $q$ primo para el que así se cubre $[1,n]$ cuando tal primo existe. Los certificados de este paquete prueban conjuntamente

$$
\begin{aligned}
&\text{no hay cobertura desde }7 &&(7\le n\le598),\\
&\text{hay cobertura desde }5 &&(239\le n\le682),\\
&\boxed{L(n)=5,\qquad \varepsilon_n=\log(5)/\log(n)}
      &&(239\le n\le598).
\end{aligned}                                                    \tag{1}
$$

Son **360 valores exactos**, incluidos los 62 entre 239 y 300 ya establecidos por [Juan Beltran](https://erdosproblemaday.com/submission/33p8j8). Los **298 tamaños del 301 al 598** amplían el tramo de esa fuente. No se reivindica prioridad mundial. La exclusión hasta 598 solo usa este paquete. Para $n<7$ ni siquiera hay un primo del corte 7. Así, el menor tamaño que admite el 7 es al menos 599 si existe. Para $599\le n\le682$ la construcción indica solo $L(n)\ge5$.

En (1) se entiende supremo. Todo exponente menor que $\log_n5$ deja disponible el 5 y los demás primos mayores. Se asigna una clase cualquiera a cada primo adicional. Desde ese exponente en adelante se excluye el 5 y solo quedarían primos desde 7 o un subconjunto. Añadir clases no destruye una cobertura. Así una exclusión desde 7 basta para todos los cortes más altos.

La cuestión comprobable al empezar era si se podía prolongar la tabla a partir de 301. Un fallo en cualquiera de los dos certificados invalidaría la justificación propuesta, aunque el valor podría seguir siendo cierto. La regla de parada de esta entrega es el primer obstáculo a los pesos tras permitir el prefijo $7,11,13$. En §5 se da un testigo exacto del obstáculo.

## 2. Coberturas

En [coberturas.json](coberturas.json) cada objeto indica $n,q$ y los residuos en orden creciente de los primos de $[q,n]$. Se han incluido exactamente 72 objetos con $q=5$. El [verificador](verificar.py) reconstruye esos primos por divisiones hasta la raíz entera, examina el rango de cada clase y para **cada** entero busca al menos un acierto. En este control todos los cálculos son enteros.

Si $P$ es el último primo de la lista, la misma elección demuestra el resultado para cada $n'\in[P,n]$. No hay primos en $(P,n]$ y se necesita cubrir un subconjunto. Es el uso por tramos de Beltran. La unión de los 72 intervalos se coteja como conjunto con $[239,682]$. No se presupone monotonía al pasar un primo.

La búsqueda es de intercambios al estilo WalkSAT. [local.cpp](busqueda/local.cpp) fija primero las clases de varios primos pequeños en un centro. Después elige un punto libre, compara cuánto se gana al mover cada primo admisible hasta él y evita en lo posible deshacer un movimiento inmediato. Para 240 y 250 se reutilizan los centros 140 y 120 hasta el 41, **leídos en las coberturas de Beltran**. El resto de esos dos testigos se vuelve a buscar. No se presume que todas las clases resultantes sean distintas de las publicadas. El tramo a partir de 301 se generó sin esos datos, con la semilla 42.

## 3. Exclusiones por un intervalo más corto

Consideremos $[b,r]$ de tamaños, un prefijo $P$ de los primos desde 7 con $\max P\le b$, $S=\prod_{p\in P}p$ y $m\le b$. Definimos $Q=\{p\text{ primo}:\max P<p\le r\}$. Para cada parámetro $a$ usado en el certificado se dan pesos $w_1,\ldots,w_m\in\mathbb Z_{\ge0}$ con

$$
\begin{split}
w_x&=0\qquad\text{si }x\equiv a\pmod p\text{ para algún }p\in P,\\
\sum_{p\in Q}\max_{0\le c<p}
       \sum_{\substack{1\le x\le m\\x\equiv c\bmod p}}w_x
       &< \sum_{x=1}^m w_x .
\end{split}                                                     \tag{2}
$$

Esto excluye en $[1,m]$ el prefijo fijado por $a$ incluso permitiendo todo $Q$. Si hubiera cobertura, todo peso positivo se cobraría al menos una vez y el lado izquierdo sería como mínimo el derecho. Es el criterio de [David Balsa](https://erdosproblemaday.com/submission/5g2wo9) y [Beltran](https://erdosproblemaday.com/submission/33p8j8), aplicado también por [Nicolas Fernando Martini](https://erdosproblemaday.com/submission/dxv5z2).

El paso que comprime el árbol es pedir

$$
\bigcup_a\bigcup_{0\le h\le b-m}
  \{\,a+h,\ h+m+1-a\,\} \bmod S
    =\mathbb Z/S\mathbb Z.                                      \tag{3}
$$

En efecto, dadas las clases de un hipotético cubrimiento con $b\le n\le r$, el teorema chino proporciona un parámetro común $u$ para $P$. La ecuación (3) da una ventana $[h+1,h+m]\subset[1,b]$. Si $u\equiv a+h\bmod S$, llevamos $x$ a $h+x$. Si $u\equiv h+m+1-a\bmod S$, llevamos $x$ a $h+m+1-x$. En ambos casos las preimágenes de las clases del prefijo son las clases de $a$. La preimagen de cualquier otra clase es una sola clase del mismo primo. Cada primo usado fuera del prefijo pertenece a $Q$ y los que faltan hasta $r$ se pueden agregar libremente. Se contradice (2). El supuesto $\max P\le b$ se cumple en todos los datos y se comprueba en el programa.

Así, una sola hoja puede tratar hasta $2(b-m+1)$ vectores de clases del prefijo **y** todos los tamaños del bloque. En particular no hace falta que $b$ y $r$ tengan el mismo mayor primo. El número de hojas por bloque es un dato de la construcción, no un mínimo.

## 4. Datos y obtención de los pesos

El archivo [exclusiones.json](exclusiones.json) contiene registros $[b,r,m,P,L]$ con $L$ la lista de pares $[a,w]$. El programa recorre todos los residuos de cada primo restante, comprueba los ceros y los dos miembros de (2), enumera el conjunto (3) y comprueba la unión de los bloques. Hay solapamiento deliberado en $293,\ldots,310$. La unión de las exclusiones es exactamente $[7,598]$. En total hay 28 bloques, 680 hojas y 372.661 pesos, todos entre 0 y 2048. La columna final da el menor margen entero del bloque, en la escala del propio certificado.

| $b$ | $r$ | $m$ | Último primo fijado | Hojas | Margen mínimo |
|---:|---:|---:|---:|---:|---:|
| 7 | 10 | 7 | 7 | 7 | 6 |
| 11 | 30 | 8 | 7 | 1 | 1 |
| 31 | 72 | 28 | 7 | 1 | 1 |
| 73 | 138 | 70 | 7 | 1 | 1 |
| 139 | 226 | 136 | 7 | 1 | 5 |
| 227 | 310 | 224 | 7 | 1 | 2 |
| 293 | 358 | 290 | 7 | 1 | 18 |
| 359 | 400 | 356 | 7 | 1 | 3 |
| 401 | 430 | 398 | 7 | 1 | 21 |
| 431 | 438 | 428 | 7 | 1 | 5 |
| 439 | 442 | 436 | 7 | 1 | 16 |
| 443 | 448 | 440 | 7 | 1 | 4 |
| 449 | 462 | 437 | 11 | 3 | 10 |
| 463 | 478 | 451 | 11 | 3 | 4 |
| 479 | 490 | 474 | 11 | 7 | 4 |
| 491 | 498 | 486 | 11 | 7 | 2 |
| 499 | 502 | 497 | 11 | 13 | 1 |
| 503 | 508 | 501 | 11 | 13 | 1 |
| 509 | 520 | 507 | 11 | 13 | 7 |
| 521 | 540 | 506 | 13 | 32 | 2 |
| 541 | 556 | 532 | 13 | 51 | 3 |
| 557 | 562 | 547 | 13 | 46 | 1 |
| 563 | 568 | 555 | 13 | 56 | 1 |
| 569 | 570 | 561 | 13 | 56 | 1 |
| 571 | 576 | 564 | 13 | 63 | 1 |
| 577 | 586 | 571 | 13 | 72 | 1 |
| 587 | 592 | 583 | 13 | 101 | 1 |
| 593 | 598 | 590 | 13 | 126 | 1 |

Por ejemplo, para 293 a 358, basta $m=290$, $P=\{7\}$ y $a=0$. Con $h=0,1,2,3$ la primera familia de (3) cubre los residuos $0,1,2,3$ y la segunda $4,5,6,0$. La suma de los pesos es 4493 y la de los máximos es 4475, incluyendo los primos hasta 358. El tamaño 358 no tiene el mismo mayor primo que el 293.

* Hasta 520 se usa programación lineal, salvo el primer bloque inmediato. Con pesos acotados por 1 y nulos en los sitios del prefijo, se minimiza $\sum t_p-\sum w_x$ bajo $t_p\ge1$ y $t_p\ge\sum_{x\equiv c\bmod p} w_x$ para todas las clases con al menos dos sitios libres. Para las demás basta $t_p\ge1$. Las soluciones se redondean a enteros y se evalúan otra vez. Un margen mayor que $h\max w$ permite agregar $h$ primos más porque son mayores que el tamaño original. La verificación utiliza directamente los primos del extremo superior, sin emplear ese atajo.
* Desde 521, [dual.cpp](busqueda/dual.cpp) minimiza una aproximación suavizada con gradiente proyectado y extrapolación. Se incluyen en cada máximo las sumas de clase y el valor 1. Para un vector $v$ de esos candidatos el suavizado es el máximo de $\langle v,y\rangle-\mu\|y\|^2/2$ sobre el simplex. Se disminuye $\mu$ en etapas. La elección de pasos y de cuándo parar es heurística. No se necesita ni su convergencia ni el óptimo. [gradiente.py](busqueda/gradiente.py) busca anclas y redondea únicamente para proponer testigos.
* El programa de decisión solo usa los datos producidos. Toda la validez depende de la aritmética exacta de (2), la igualdad de conjuntos de (3) y la comprobación de los aciertos. Un fallo en la búsqueda de un vector no es una prueba de imposibilidad.

## 5. Qué ocurre en 599 al fijar tres primos

Con $n=599$ impongo para $7,11,13$ las clases del sitio 300. Los sitios que faltan forman un conjunto $U$ de tamaño 430. Quedan 103 primos $p$ entre 17 y 599. Si se permite repartir la unidad de cada primo entre varias clases, **hay cobertura fraccionaria**. Esto impide cualquier certificado de (2) para ese prefijo, incluso con pesos reales no negativos.

El [testigo de la barrera](barrera.json) tiene cabecera $[599,13,300,100000]$ seguida de 463 términos $(p,c,f)$. Para cada primo se dispone de $D=100000$ unidades y se destinan $f$ a todos los sitios de su clase $c\bmod p$. La verificación comprueba que las masas son positivas y enteras, que las clases son válidas y que no se supera ningún presupuesto. Si $z_x$ es la masa recibida de los 463 términos y $B_p$ la reserva del primo, resulta

$$
 \sum_{x\in U}(D-z_x)_+=2296780
       < 2300235 =\sum_p B_p.                                     \tag{4}
$$

Cada unidad restante de cualquier primo se puede dirigir a un sitio cualquiera tomando la clase de ese sitio. Esto no quita masa en otros sitios. Se satisfacen así todos los déficits y se distribuye arbitrariamente el sobrante de 3455 unidades. Al dividir por $D$, cada primo ha destinado una unidad de masa repartida entre clases y todo sitio tiene carga al menos uno.

Para cualquier lista de precios no negativos nulos sobre el prefijo, el precio total de esta cobertura fraccionaria es al menos la suma de los precios. Por otra parte la aportación de cada primo es una combinación convexa de precios de clase, acotada por su máximo. De aquí la imposibilidad estricta de (2). Incluso si se recorta una ventana y se refleja, la solución fraccionaria se restringe y sus clases se transportan. Seguir con (2) y (3) al mismo nivel no puede excluir la elección central en 599.

No se ha producido aquí una cobertura entera en 599. Para excluirla hay que utilizar integridad adicional, por ejemplo una rama en el 17 solo para los prefijos que no ceden a los precios. Esta separación explica el final de la presente tabla, sin afirmar que sea el final de la racha de cincos. Ningún resultado finito de este paquete mejora el límite superior de $1/e$.

## 6. Reproducción y alcance

En la carpeta de este paquete basta con Python 3 y su biblioteca estándar. La opción de detalle imprime (4), luego las filas de §4.

~~~sh
python3 verificar.py --detalle
python3 -O verificar.py
python3 verificar.py --self-test
python3 -O verificar.py --self-test
~~~

El caso positivo sale con código 0 y los dos negativos con 10. Los seis cambios intencionados son una omisión de primo, fijar todas las clases en cero, eliminar todas las hojas de un bloque, anular sus precios, rebasar el presupuesto de un primo y dejar sin asignar toda la masa inicial de la mezcla.

~~~text
MEZCLA 430 103 463 2296780 2300235 3455
CONTROL_OK 444 239 682 592 7 598 L(n)=5 239 598 360
VIOLATION: se rechazaron seis alteraciones de primos, cobertura, ramas, pesos y mezcla
~~~

Para reproducir además la búsqueda se puede ejecutar [repetir.sh](busqueda/repetir.sh) con Bash. Se usa una carpeta temporal y se comparan los tres archivos de datos con los incluidos, sin sobrescribirlos. Aquí se regeneraron los tres byte a byte con GCC 14.2.0, Python 3.12.14, NumPy 2.3.5 y SciPy 1.17.0 en un núcleo por proceso. Otra librería de optimización o un cambio en el barajado pueden dar datos distintos. [mezcla.py](busqueda/mezcla.py) busca la solución de (4) en coma flotante y redondea hacia abajo. Solo las comprobaciones enteras del verificador se usan en la prueba.

**Control externo.** Se leyeron la ficha y las siete fuentes de la [nota previa](../../prior_work/parciales-27.md). Se consultaron el [texto de Beltran](https://github.com/Mandrilsquad1441/erdos-resultados/blob/a9e07e6/erdos688/cuerpo_envio.md) y sus [datos](https://github.com/Mandrilsquad1441/erdos-resultados/tree/a9e07e6/erdos688/datos), además de los [datos de Martini](https://github.com/rolottr/erdos-688-covering-records/tree/9b88516/data). Sin ejecutar programas ajenos se comprobaron por separado los 63 testigos de Beltran y sus 11 exclusiones de corte 7 en 239 a 293, y los diez testigos y once exclusiones de Martini. Quedan fuera de este cotejo los dos árboles de corte 5 de Beltran y los archivos privados de Ameztoy. El control de [experiment.py](../../../experiment.py) en 43 dio cero huecos con el 3 y capacidad 41 sin él. El corte entero que recibe esa función es estricto, a diferencia de $q$ aquí.

**Trazabilidad.** Base local b58ade5b33dbea899d469bd0fbcb6b590bc517ad, copia 20e0fc8009755811397975fe2df5c5df410ee0b7, estado 115, prioridad 14 y catálogo 235. Se consultaron las instrucciones locales, el procedimiento, la ficha, las fuentes y los relevos, con lectura parcial de los antecedentes ajenos a la pregunta. La integración concurrente de B-304 y la reserva de B-308 en el catálogo 236 no alteran las premisas. No hay servidor Git asociado al proyecto. La verificación en Lean y el dictamen matemático independiente quedan separados de este informe.

~~~text
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742  coberturas.json
3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66  exclusiones.json
f00a83f98c716ed3275d6085a73cdddacaf209655d9f150ef0ac703a0445765a  barrera.json
b20d2d57decf70cfdc2515f15876572085f285ba486eea7f2884a6ba1371c88f  verificar.py
~~~
