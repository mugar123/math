# B-316 · Cubrir desde 7 los 964 tamaños entre 907 y 1870

**Resultado.** Para cada entero $907\le n\le1870$ hay una elección de una sola clase por cada primo $7\le p\le n$ que cubre $[1,n]$. Además, **en toda cobertura desde 7** de esos tamaños existe un sitio donde coinciden al menos tres de las seis clases de $7,11,13,17,19,23$.

Los [131 testigos](testigos.json) se obtuvieron sin fijar previamente ninguna clase. El límite impuesto al grado rige sobre **todos** los sitios y todos los primos disponibles. Se consigue grado máximo a lo sumo **16** en 907–1488 y a lo sumo **4** en 1489–1870. En estos últimos 382 tamaños, el menor grado máximo que puede tener una cobertura desde 7 es por tanto **3 o 4**.

## 1. Qué se deduce para el problema 688

Sea $L(n)$ el mayor corte primo inclusivo que permite cubrir, cuando existe. Las listas dan $L(n)\ge7$. Para $0<c<\log(7)/\log(n)$ los primos de $[7,n]$ pertenecen a $(n^c,n]$ y cualquier otro primo permitido puede recibir una clase arbitraria. Se sigue

$$
\varepsilon_n\ge\frac{\log 7}{\log n}.
$$

En el extremo ya no está disponible el 7. Para probar igualdad habría que excluir el corte 11 por separado. Esta prueba prescinde de esas exclusiones. Con los testigos de [B-306](../testigos_siete/alcance.md) hasta 906 y los de [B-308](../testigos_once/informe.md) desde 1871, a los que se puede añadir la clase del 7, se obtiene $L(n)\ge7$ para **todo** $739\le n\le2477$.

En el contraste de [Erdős Problem a Day](../../prior_work/parciales-27.md) constan los ejemplos de Iban Ameztoy en 887 y 2477. Esta entrega continúa la vía de los certificados finitos. Las listas de esos dos ejemplos privados no se utilizaron.

## 2. Coberturas y grados

Para primos consecutivos $b,b'$, en todo $[b,b'-1]$ se conserva el mismo conjunto de primos. Guardamos el testigo de $e=b'-1$, que se restringe a cada tamaño del tramo. El primer tramo es $907,\ldots,910$ y el último es $1867,\ldots,1870$. No se traslada la cobertura a través de un cambio de lista.

El [control](verificar.py) reconstruye los primos por división de prueba, exige todos los extremos en orden y lee en cada objeto el tamaño `n` igual a $e$, el corte `q` igual a 7 y los `residuos` en orden creciente de primos, enteros $0\le a_p<p$. Para **cada** tamaño marca las progresiones que comienzan en $a_p$ si es positivo y en $p$ si es cero. En los 1 338 514 sitios comprueba

$$
D(x)=\sum_{7\le p\le n\ {\rm primo}} [x\equiv a_p\pmod p]\ge1.
$$

El número de huecos es cero. El exceso es $W=\sum_x(D(x)-1)$ y los cruces no ordenados son $J=\sum_x\binom{D(x)}2$. La comprobación de las longitudes de las progresiones da $n+W$ incidencias.

Mido la alineación del prefijo por $A$, el mayor número de primos **iniciales** del corte 7 cuyas clases tienen un sitio común en $[1,n]$. Se intersectan las progresiones en orden hasta obtener el conjunto vacío.

| $n$ | Primos | $W$ | $J$ | Máximo de $D$ | $A$ |
|---:|---:|---:|---:|---:|---:|
| 907 | 152 | 169 | 293 | 16 | 16 |
| 910 | 152 | 170 | 294 | 16 | 16 |
| 997 | 165 | 195 | 331 | 16 | 16 |
| 1000 | 165 | 199 | 338 | 16 | 16 |
| 1001 | 165 | 199 | 338 | 16 | 16 |
| 1290 | 206 | 300 | 461 | 16 | 15 |
| 1488 | 233 | 384 | 564 | 16 | 16 |
| 1489 | 234 | 375 | 526 | 4 | 3 |
| 1870 | 282 | 526 | 751 | 4 | 3 |

Sobre los 964 tamaños, $A$ vale 3 en 340, 4 en 68, 15 en 112 y 16 en 444. El máximo de $D$ vale 4 en 382, 6 en cuatro, 11 en dos y 16 en 576. El primo número 16 del corte es el 67. En los testigos de 1489–1870 el prefijo alineado llega como mucho hasta el 17. En ellos tampoco comparten sitio cinco clases de primos no consecutivos. El cambio entre 1488 y 1489 refleja el tope de búsqueda, sin pretensión de que 1489 sea el primer tamaño que admite grado máximo cuatro.

**Búsqueda.** El primer ensayo con el prefijo alineado de B-306 hasta el 89 cubrió los 131 extremos. Usé el método de redondeo con centro $\lfloor n/2\rfloor$ en base cero, 36 pasos, grupo de 7 y semilla 9637209236. Los 21 primos del prefijo daban ya grado al menos 21 en ese centro. Para saber si se podía reducir la concentración cambié la condición de búsqueda. En [buscar.cpp](buscar.cpp) los primos empiezan libres y se descarta cualquier nueva clase que hiciera rebasar el tope de grado. La prioridad de los primos pequeños depende del primo, sin privilegiar el residuo de un centro. La alineación observada en algunos resultados surge durante la búsqueda.

Se adapta el redondeo por votos de [B-306](../testigos_siete/buscar.cpp). Se empieza con pesos trapezoidales y se actualizan por pasos enteros. Cada primo libre vota por una clase de peso máximo entre las disponibles si supera el valor de reservar un acierto. Los pesos aumentan en los sitios sin demanda y bajan en los disputados. Al final de una etapa se fijan varias clases según los votos, una preferencia por primos menores de 100 y un desempate seudoaleatorio. En las cuatro primeras etapas se fija una sola por etapa. Si quedan tantos primos como huecos o más, se intenta dedicar un primo a cada hueco respetando los topes también en los otros sitios. Se comprueba el resultado completo. Los ensayos fallidos no prueban imposibilidad, tampoco la necesidad de un prefijo concreto.

## 3. Una triple coincidencia inevitable

Desde $n=1001$ el teorema chino del resto hace coincidir las tres clases de $7,11,13$ en algún sitio de $[1,1001]$, pues $7\cdot11\cdot13=1001$. Para $907\le n\le1000$ la cobertura sí interviene en la prueba. Se conservan las seis clases de

$$
P=\{7,11,13,17,19,23\}.
$$

En un bloque $[b,r]$ de tamaños, si una elección no tiene triple coincidencia de $P$ en $[1,n]$, tampoco la tiene en $[1,b]$. Se enumeran **todas** esas elecciones en $[1,b]$. Sean $U$ los sitios alcanzados y $V$ los alcanzados dos veces, inicialmente vacíos. Para cada primo sucesivo se prueban todas sus clases $M$ restringidas a $[1,b]$. Se omite la clase si $V\cap M\ne\varnothing$, y en caso contrario se pasa a

$$
(U\cup M,\;V\cup(U\cap M)).
$$

Por inducción se descartan exactamente las ramas con una triple coincidencia entre los primos ya asignados. Las listas restantes se representan por sus seis residuos.

### Descartes por pesos

Un registro de [pesos.json.xz](pesos.json.xz) es $[b,r,a,u,m,\text{hojas}]$. En $[1,m]$, con $m\le b$, la elección local de las clases para $p\in P$ es

$$
s_p=(2a-1001u)2^{-1}\pmod p,\qquad u\in\{0,1\}.
$$

Todos los primos son impares. Esta parametrización solo propone elecciones. La enumeración anterior comprueba por separado la exhaustividad de los descartes.

* Una hoja única deja libre el 29 y fija solo $P$.
* Con 29 hojas se fija además la clase $j$ del primo 29 en la hoja de índice $j=0,\ldots,28$. La prueba recorre los 29 residuos sin imponer al 29 restricción alguna de triple coincidencia.

En cada hoja, $F$ denota el conjunto de primos fijados en ella. Se comprueba que los $m$ pesos enteros $0\le w_x\le S=32768$ son nulos en todas las clases fijadas y que

$$
\Delta=\sum_{x=1}^m w_x-
\sum_{\max F<p\le r\ {\rm primo}}
\max\left(S,\max_{t\bmod p}\sum_{x\equiv t\ (p)}w_x\right)>0. \tag{1}
$$

Las sumas interiores se restringen a $[1,m]$. En una cobertura los sitios de peso positivo tendrían que ser alcanzados por los primos libres. Cada uno aportaría como máximo su sumando en (1). También se ha pagado por todos los primos hasta $r$ que pudieran faltar en el tamaño real. Por tanto, el coste en (1) debería alcanzar al menos la suma total de los pesos, en contradicción con $\Delta>0$.

Para $0\le h\le b-m$ se aplica esta obstrucción en la ventana $[h+1,h+m]$ de $[1,n]$, con las aplicaciones $x\mapsto h+x$ y $x\mapsto h+m+1-x$. Así se descartan los dos vectores de residuos sobre $P$

$$
(h+s_p\bmod p)_{p\in P},\qquad(h+m+1-s_p\bmod p)_{p\in P}. \tag{2}
$$

Cada clase restante tiene por preimagen una clase del mismo primo. Si hay 29 hojas, una de ellas corresponde necesariamente a la preimagen de la clase del 29. Se comprueba que la unión de (2) sobre todos los registros del bloque contiene los vectores enumerados sin triple. Por tanto **ninguno** de estos últimos puede formar parte de una cobertura.

| Tamaños | Vectores sin triple en el inicio | Ventanas registradas | Hojas | Mínimo de $\Delta$ |
|---:|---:|---:|---:|---:|
| 907–936 | 282 | 5 | 145 | 8 |
| 937–952 | 192 | 5 | 89 | 5 |
| 953–970 | 144 | 4 | 88 | 22 |
| 971–982 | 90 | 4 | 88 | 35 |
| 983–990 | 54 | 3 | 59 | 6 |
| 991–996 | 30 | 2 | 30 | 76 |
| 997–1000 | 12 | 2 | 30 | 163 |

En total, 25 registros y 529 hojas. Para obtener los pesos, [pesos.cpp](pesos.cpp) parte de un perfil trapezoidal, deja a cero los sitios fijados y usa el mismo ajuste de pesos que la búsqueda positiva. Si no alcanza el margen con el 29 libre, repite el cálculo con cada clase del 29.

**Suma exacta por clases.** Como en [B-309](../ramas_cortas/informe.md), se usa $B=2^{32}$ y se representa el vector por $N=\sum_{i=0}^{m-1} w_{i+1}B^i$. Para un primo $p$, mientras $N\ge B^p$ se reemplaza por $(N\bmod B^p)+\lfloor N/B^p\rfloor$. La suma de los dígitos es a lo sumo $1000S<B$, de modo que no hay acarreos. En cada paso disminuye el índice máximo ocupado y se conservan las sumas por clase del índice módulo $p$. Al terminar, los dígitos son esas sumas. El desfase $x-1$ permuta las clases. Basta mirar los primeros $\min(p,m-p)$ dígitos si $p<m$, porque los demás proceden de a lo sumo un sitio y ya se incluye $S$. Si $p\ge m$ basta $S$.

## 4. Reproducción y alcance

Desde la raíz, en Linux x86-64, con Python 3.12.14, GNU g++ 14.2.0 y XZ Utils 5.8.1. El control solo requiere la biblioteca estándar de Python.

~~~sh
set -eu
d=research/packets/puente_siete
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
rc=0
python3 "$d/verificar.py" --self-test || rc=$?
test "$rc" -eq 10
rc=0
python3 -O "$d/verificar.py" --self-test || rc=$?
test "$rc" -eq 10
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

Para regenerar los datos en un solo núcleo, en la misma sesión de Bash, sin sobrescribir las listas originales.

~~~sh
w=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$d/buscar.cpp" -o "$w/buscar"
g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$d/pesos.cpp" -o "$w/pesos"
"$w/buscar" > "$w/testigos.json"
cmp "$w/testigos.json" "$d/testigos.json"
"$w/pesos" > "$w/pesos.json"
xz --threads=1 -c "$w/pesos.json" > "$w/pesos.json.xz"
cmp "$w/pesos.json.xz" "$d/pesos.json.xz"
~~~

Ambos generadores reprodujeron los datos byte a byte. Los dos modos de Python devolvieron 0 en positivo y 10 al alterar el residuo del 7 en el primer testigo de 1 a 2. Las salidas respectivas fueron

~~~text
CONTROL_OK 131 testigos 964 tamaños 1338514 sitios 25 ventanas 529 hojas L>=7 907..1870
VIOLATION: n=907 sin cubrir x=1
~~~

Con el espacio de direcciones limitado a 2 GiB, los controles positivos tardaron 4,20 y 3,33 segundos de reloj, con menos de 28 MiB de memoria residente. En pruebas auxiliares del autor se rechazaron 22 alteraciones, incluidas la omisión de un primo, una clave repetida, la ausencia de una rama del 29, la asignación de peso a un sitio fijado, un margen nulo y la falta de una ventana. Una segunda cuenta por congruencias y máscaras comprobó los 28 427 residuos de los testigos. La función `experiment.measure` confirmó los huecos y el exceso en los 964 tamaños. Una acumulación directa por clases, sin empaquetar, repitió los 80 664 máximos de (1) y dio el mismo margen mínimo de 5. El máximo de la suma de pesos por hoja fue 14 423 752.

El análisis estático del paquete pasó sin avisos, omitiendo recibo y constantes externas. Pasaron el control de archivos públicos y el de espacios en blanco.

**Procedencia.** Agente OpenAI Codex `puente_siete`, B-316, lote 198. Base de reserva `00b14b57e1c0e962ed1507b8c98e9192052f7733`, copia privada `0e26c83e331bd6c39a410d58505e1f4d4266ded3`, versiones 119/14/248, sin remoto. Se leyeron las instrucciones, el obstáculo, la ficha, sus ocho fuentes y los relevos pertinentes. La lectura del estado histórico, diario, intentos y antecedentes ajenos a la pregunta fue parcial. En la copia local de referencia `def9746ac88220cec841a6e447da04b0119a6a40` (121/14/254) coincidían la ficha y las ocho fuentes. Allí ya se recoge la exclusión del 11 hasta 1290 de B-313. Esa exclusión, combinada con estas coberturas, daría $L(n)=7$ en 907–1290. La exclusión queda fuera de este control.

La [nota del 27](../../prior_work/parciales-27.md) es la fuente indirecta de los resultados externos. Se sigue el uso de tramos entre primos de Juan Beltran y el criterio de pesos de David Balsa y Beltran. Se reutilizan ideas del redondeo de B-306, de las ventanas de B-307 y de la ramificación y las sumas por clase de B-309. Las listas y los pesos de B-316 proceden de esta búsqueda. Se reprodujeron los controles de [B-306](../testigos_siete/verificar.py) y [B-308](../testigos_once/verificar.py). El control de [experiment.py](../../../experiment.py) en 43 dio cero huecos, redundancia 7 y capacidad 41 al retirar el 3. Su corte es estricto, así que para el corte inclusivo 7 se usa 6.

**Límites y relevo.** Nada aquí establece la necesidad de que las seis clases se crucen todas en el mismo sitio. La obstrucción obliga a que se crucen al menos tres de ellas. La búsqueda se cerró con un testigo de cada extremo y un límite uniforme sobre los grados. El siguiente ensayo es decidir si puede lograrse grado máximo tres en 1870. Al fijar una clase se deben excluir todos los residuos posteriores que toquen los sitios ya de grado tres. Al reemplazar por 3 el límite de grado en el generador y probar los ensayos $t=0,\ldots,8$ en 1870 quedaron huecos, sin que ello constituya una exclusión. Las dos preguntas asintóticas del #688 quedan abiertas. No se usó Lean. El dictamen independiente y la promoción al estado corresponden a etapas posteriores.

Huellas SHA-256 de las fuentes de la ficha, los antecedentes adicionales usados en el control y los archivos de cálculo de esta entrega.

~~~text
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c  research/packets/tabla_fija/informe.md
46169e9590b98bf73fdc1628834ea8a3afbf863e017da07f616b3a364f4a2ef9  research/packets/tabla_fija/busqueda/local.cpp
1ac1aa379193596f4df06ea4a5e29196f371b2dbdf69bedc945f3d576990a829  research/packets/testigos_siete/alcance.md
1e56b05f8e5fcb01e8c52c48b8a42e0351e3f7b28863422bc5503413392ce46b  research/packets/testigos_siete/informe.md
22438e6e7d6d6f89a373f4b22ee30e61e02e91d97ee501be6cade5517c71005c  research/packets/testigos_siete/buscar.cpp
81f991359488df6c2fadbf3f78f5136fda948530fdbb9092730685686a4bc759  research/packets/testigos_siete/verificar.py
79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648  research/packets/testigos_once/informe.md
7b4ca0d7fba61d6a8e842b5f8c89ae1da4a7b459f087a53eb014d4c53734ea19  research/packets/testigos_once/verificar.py
0c7674bca0a32374696265269f576f999d6dee7687ba8e96037058bddc755c55  research/packets/ramas_cortas/informe.md
d285e600af96bfc2d309954b086631362a0dd69d615f9da1fc444c838fd2c45e  research/packets/ramas_cortas/verificar.py
d7b2f16e9fcdf18e06e6b989a5bd73a615899e67657a47ac170e261acead29f8  research/packets/puente_siete/buscar.cpp
6486599193623e03e66e973f2639c9832b2d13efc44e96096fa3e38cdb67e744  research/packets/puente_siete/pesos.cpp
14f7e655db6eac72c9ae965495b02226d53384a800d7e473b42a3b3e0f8437ee  research/packets/puente_siete/testigos.json
d33b665c6cec8520f9a243d86d61ae1753c82d12fd289a2be5369053108d488d  research/packets/puente_siete/pesos.json.xz
f007b532861c40cfa08bc126136c583e94ed7ab7eb31ab1cd14b034ca01d6442  research/packets/puente_siete/verificar.py
~~~
