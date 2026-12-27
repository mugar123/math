# B-306 · El corte 7 ya se alcanza en 733

**Resultado finito.** $L(733)=7$ y $L(n)=7$ para **todo** $739\le n\le906$. Son 169 tamaños. En particular, el primer tamaño que admite el corte 7 es a lo sumo 733, una reducción de 154 respecto de 887. La prueba combina [37 testigos explícitos](testigos.json) con una cota que descuenta los cruces con la clase de 11. Esta última fuerza al menos cuatro huecos para el corte 11 en todo $11\le n\le906$.

## Alcance e hipótesis

Para el entero $n\ge2$ y el primo $q\le n$ se elige exactamente una clase $a_p\pmod p$ por cada primo $q\le p\le n$. Una cobertura exige que cada entero de $[1,n]$ pertenezca a alguna de las clases elegidas. $L(n)$ es el máximo $q$ que lo permite cuando existe. El corte 7 incluye al 7. El [control de partida](../../../experiment.py) usa corte **estricto** y por tanto toma `cutoff=6` para la misma familia.

Si $b$ es el mayor primo $\le n$, la familia de primos es constante de $b$ a $n$. Una cobertura de $[1,n]$ se restringe a cada $[1,t]$ con $b\le t\le n$. A la inversa, $k$ huecos inevitables en $[1,b]$ persisten en todas esas longitudes. Esta observación permite verificar las coberturas en el extremo derecho de cada tramo y la obstrucción en el izquierdo.

En el [enunciado original](../../../docs/STATE.md) el exponente $c>0$ permite usar los primos $n^c<p\le n$. Si $L(n)=7$, para $c<\log 7/\log n$ basta completar con clases arbitrarias los primos adicionales. Para $c\ge\log 7/\log n$ las clases admitidas usan un subconjunto de los primos de $[11,n]$, que ni siquiera juntos bastan. Se sigue

$$
\varepsilon_n=\frac{\log 7}{\log n}
$$

como supremo, con extremo excluido. En particular $\varepsilon_{733}>0{,}29496$, por la comparación entera $7^{12500}>733^{3687}$.

## Cobertura desde 7

Cada objeto de [testigos.json](testigos.json) contiene `n`, `q=7` y la lista `residuos`, en orden creciente de los primos de $[7,n]$. Los valores están en $[0,p-1]$. [verificar.py](verificar.py) reconstruye los primos por división de prueba, comprueba los representantes y calcula para cada $x=1,\ldots,n$

$$
D(x)=\sum_{7\le p\le n\text{ primo}} [x\bmod p=a_p].
$$

Todos los grados son positivos. El verificador reúne los intervalos $[b,n]$ de los objetos y comprueba su unión exacta $\{733\}\cup[739,906]$. Incluye controles directos en 739 y en 887 además de los testigos de 742 y 906 que cubren sus respectivos tramos. De 887 a 906 siguen disponibles los mismos 151 primos, pues el siguiente es 907.

El exceso es $W=\sum_x(D(x)-1)$ y los cruces no ordenados son $J=\sum_x\binom{D(x)}2$. La prueba cuenta el número de huecos por separado. El verificador también contrasta el perfil de 733 y las siguientes filas del informe.

| $n$ | primos | huecos | $W$ | $J$ | máximo de $D$ |
|---:|---:|---:|---:|---:|---:|
| 733 | 127 | 0 | 106 | 364 | 24 |
| 739 | 128 | 0 | 109 | 413 | 26 |
| 742 | 128 | 0 | 110 | 420 | 26 |
| 887 | 151 | 0 | 152 | 457 | 26 |
| 906 | 151 | 0 | 167 | 586 | 30 |

En 733 hay 654 sitios de grado uno, 73 de grado dos, cinco de grado tres y uno de grado 24, el sitio 353. Se cuentan $839=733+106$ incidencias. Un único sitio explica 276 de los 364 cruces, ilustrando la [diferencia entre cruces y pérdida](../../../docs/research/bottleneck-brief.md).

## Por qué el siguiente primo no basta

Sea $b$ un primo entre 11 y 887. Tomamos $h=\lfloor b/3\rfloor$ y pesos enteros

$$
w_x=\min(x,b+1-x,h)\quad(1\le x\le b),\qquad
T=\sum_x w_x=h(b+1-h).
$$

La suma se obtiene contando las capas $w_x\ge j$, de cardinal $b+2-2j$ para $1\le j\le h$. Para $m\ge1$ sea $A_m(r)=\sum_{1\le x\le b,\ x\equiv r\ (m)}w_x$. Usamos los números

$$
C=\sum_{11\le p\le b\text{ primo}} \max_{r\bmod p} A_p(r),\qquad
B=\sum_{11<p\le b\text{ primo}} \min_{r\bmod 11p} A_{11p}(r).
$$

El sumando de $B$ correspondiente a $p$ vale cero si $11p>b$, al haber alguna clase vacía. Para cualquier asignación, sean $R_p$ los sitios de su clase en $[1,b]$. Por el teorema chino del resto, $R_{11}\cap R_p$ es la restricción de una sola clase módulo $11p$. Así, la suma de los pesos de esas intersecciones, contando cada primo $p>11$, es al menos $B$.

La unión se obtiene añadiendo primero $R_{11}$ y luego los $R_p\setminus R_{11}$. La suma de los pesos de esas partes es a lo sumo $C-B$ y acota por arriba el peso de la unión. Incluso si un sitio de $R_{11}$ pertenece a otras $d$ clases, quitarlo una vez de cada una descuenta exactamente $d$ copias y conserva la de 11. En consecuencia, si $H$ es el número de huecos, se cumple

$$
hH\;\ge\; T-C+B.
$$

También hay una fórmula directa para comprobar los extremos de $A_m$. Sea $k=b+1-h$. Entonces $w_x$ cuenta las parejas $(i,j)$ con $1\le i\le h$, $0\le j<k$ e $i+j=x$, ya que $h\le k$. Escribimos $h=um+s$ y $k=vm+t$, con $0\le s,t<m$. Las multiplicidades módulo $m$ de los dos intervalos son constantes $u$ y $v$, más un ejemplar de cada residuo de un arco de longitud $s$ y $t$, respectivamente. Al contar $i+j\equiv r\pmod m$ las partes constantes contribuyen $F=muv+ut+vs$. El resto es la intersección del primer arco con la imagen del segundo por $j\mapsto r-j$. Al variar $r$ se recorren todas sus traslaciones. Si alguno es vacío, el solapamiento es cero. En los demás casos se maximiza haciendo coincidir los comienzos y se minimiza situando el comienzo del segundo arco inmediatamente después del último residuo del primero. Por tanto

$$
\min_r A_m(r)=F+\max(0,s+t-m),\qquad
\max_r A_m(r)=F+\min(s,t).
$$

El verificador usa `extremos` para contrastar las dos sumas obtenidas mediante esta fórmula con las de la acumulación directa de pesos por clases. Para reproducir la tabla basta la fórmula, con dos divisiones enteras por módulo.

La función `descartar_once` de [verificar.py](verificar.py) evalúa estas sumas en enteros para los 150 posibles valores primos de $b$ en $[11,906]$. En todos comprueba $T-C+B>3h$. En $733\le b\le887$ el menor margen es 945. La cuenta para 733 fuerza 16 huecos como mínimo.

| $b$ | $h$ | $T$ | $C$ | $B$ | $T-C+B$ |
|---:|---:|---:|---:|---:|---:|
| 733 | 244 | 119560 | 120197 | 4332 | 3695 |
| 739 | 246 | 121524 | 122338 | 4421 | 3607 |
| 887 | 295 | 174935 | 181036 | 7046 | 945 |

Los tres ejemplos cumplen $C>T$. El descuento de las intersecciones permite certificar la desigualdad estricta. Por restricción a $[1,b]$ se obtienen los cuatro huecos en todo el intervalo de tamaños indicado. Una supuesta cobertura con corte mayor que 11 se podría completar hasta 11. Esto prueba la cota superior necesaria para $L$.

## Cómo se obtuvieron las clases

La pregunta inicial era si algún tamaño inferior a 887 admite el corte 7. El primer ensayo fue elegir cada clase por el número de huecos que cubre. En 887, 3000 intentos de ese prototipo dejaron al menos 16 huecos. Una búsqueda en haz de prefijos y cambios de una clase a la vez produjo coberturas hasta 829. Muchos primos pequeños coincidían en un mismo sitio. La búsqueda final conserva esa idea y fija un centro para el prefijo, restringiendo así el espacio que se explora.

En el resto, sean $U$ los sitios pendientes y $R$ los primos aún disponibles. En cada paso se permiten pesos $0\le u_x\le S$ enteros y se calcula

$$
D_u=\sum_{x\in U}u_x-
\sum_{p\in R}\max\left(S,\max_{r\bmod p}\sum_{x\in U,\ x\equiv r\ (p)}u_x\right).
$$

El máximo con $S$ permite posponer los primos que solo aportarán un sitio. Si $|U|\le |R|$, cada sitio pendiente recibe un primo distinto y se completan los restantes de forma arbitraria. Si $D_u>0$, la cota ponderada de la unión impide completar la rama. En ramas con descartes, el máximo recorre solo las clases que aún se están considerando. Si fijar una clase reduce el máximo de su primo en más de $-D_u$, esa clase tampoco puede servir en la rama.

[buscar.cpp](buscar.cpp) conserva los parámetros y semillas de los ensayos que produjeron la lista. Su índice interno $x$ corresponde al entero $x+1$, y al emitir suma uno módulo cada primo. En las rondas se suman los pesos por clase, se eligen máximos y se modifica $u_x$ en proporción a uno menos el número de clases máximas elegidas que alcanzan $x$, recortando al intervalo $[0,S]$. Es un paso de descenso por subgradientes de la función convexa $-D_u$. Cuando gana la opción constante $S$, ese primo aporta cero al recuento de clases. Se registran las clases que más veces ganan.

* En 35 casos el programa fija en cada ronda las clases más frecuentes de varios primos y vuelve a calcular los pesos.
* Para 739 retiene hasta 12 continuaciones por etapa y prioriza las de mayor holgura estimada.
* Para 733 fija en el entero 353 todos los primos de 7 a 89. En el resto prueba primero una clase prometedora y, al retroceder, la excluye. Cuando algunos primos ya precisan una clase con varios aciertos, prioriza los que tienen pocas opciones.

El código comprueba su propio resultado por progresiones antes de emitirlo. Únicamente los residuos y las sumas enteras intervienen en la prueba. Las semillas, desempates, descartes de la búsqueda y cualquier ensayo sin solución quedan fuera de la justificación de existencia.

## Reproducción y controles

Desde la raíz de la copia, con GNU g++ 14.2.0 y Python 3.12.14. El verificador solo usa la biblioteca estándar y lee la lista adjunta. El buscador es opcional para comprobar la prueba.

~~~sh
d=research/packets/testigos_siete
tmp=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$d/buscar.cpp" -o "$tmp/buscar"
"$tmp/buscar" > "$tmp/testigos.json"
cmp "$tmp/testigos.json" "$d/testigos.json"
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
python3 "$d/verificar.py" --self-test
echo "$?"
python3 -O "$d/verificar.py" --self-test
echo "$?"
python3 experiment.py
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

El buscador reconstruyó el JSON byte por byte en una sola CPU. Al repetir la compilación sustituyendo `-O3` por `-O2 -fsanitize=undefined -fno-sanitize-recover=all` se obtuvo el mismo archivo sin diagnósticos. La opción de exploración `"$tmp/buscar" --buscar 733 353 89` obtuvo también el mismo objeto de 733. Los parámetros son tamaño, centro **en base 1** y último primo permitido en el prefijo. La rama de búsqueda libre admite tamaños de 301 a 906, centros de 1 a 1001 y topes de 13 a 113. Prueba hasta 14 000 nodos. Devuelve 0 y un objeto JSON al encontrar un testigo, 1 si la exploración no lo encuentra y 2 para argumentos inválidos. La ejecución sin argumentos usa los ensayos fijos, con los centros escritos **en base 0** en el código.

Ambas ejecuciones ordinarias del verificador devolvieron 0 con el mismo texto. Los dos controles alterados cambiaron $a_7$ de 3 a 4 en 733, detectaron el hueco en 3 y devolvieron 10, también por la salida estándar.

~~~text
CONTROL_OK L=7 37 testigos 169 tamaños n=733,739..906 (primos,W,cruces,grado máximo) 733=(127, 106, 364, 24) 739=(128, 109, 413, 26) 887=(151, 152, 457, 26) corte 11 excluido en 150 inicios de tramo
VIOLATION: n=733 no cubre x=3
~~~

También se rechazaron la omisión del último primo en 733, un representante igual al módulo, un booleano, un corte distinto, un tamaño duplicado y la ausencia del testigo de 750. Un segundo cálculo del autor usó una criba de Eratóstenes, recorrió las progresiones para cada uno de los 169 tamaños y acumuló los pesos por residuo incluso en los módulos grandes. Reprodujo las cuentas anteriores. `experiment.py` dio cero huecos en 43, redundancia 7 y capacidad 41 al retirar el 3. La compuerta local de paquetes pasó sin errores ni avisos. Se omitieron recibo y constantes externas. El control de archivos públicos y el de espacios en blanco pasaron.

## Procedencia, versión y alcance pendiente

Trabajo de `testigos_siete`, agente OpenAI Codex, lote 184, ficha B-306 de [prioridades](../../../docs/research/priority-state.json), versiones 115/14/235. Base de reserva `b58ade5b33dbea899d469bd0fbcb6b590bc517ad`, copia `20e0fc8009755811397975fe2df5c5df410ee0b7` sin remoto. Se leyeron íntegras las dos fuentes de la ficha y las instrucciones. Del estado, diario e intentos se consultaron las partes pertinentes. La ficha carecía de controles previos registrados. La rama local principal avanzó durante el trabajo. En `77f7265d375ac4a18884a6ab01a2276eb52ab226` las versiones eran 115/14/241, con la misma ficha B-306 y las mismas dos fuentes.

[El resumen local del 27 de diciembre](../../prior_work/parciales-27.md) recoge los dictámenes de *Erdős Problem a Day* y el estado abierto en *teorth/erdosproblems*. Se consultaron las copias públicas locales de los dictámenes de [Iban Ameztoy](https://erdosproblemaday.com/submission/0wue9a), [Nicolas Fernando Martini](https://erdosproblemaday.com/submission/dxv5z2) y la parte metodológica de [Juan Beltran](https://erdosproblemaday.com/submission/33p8j8). Se sigue la monotonía por tramos de los trabajos anteriores y el criterio de pesos empleado por David Balsa y Beltran. El orquestador sugirió también probar un centro común. El caso 887 se reconstruyó de forma autónoma. Los residuos privados de la contribución de Ameztoy no estaban disponibles. Los 37 testigos son de esta búsqueda.

Huellas SHA-256 de las fuentes de la ficha, los textos públicos locales utilizados y los ficheros de cálculo de esta entrega.

~~~text
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
c84c42c5e913ac133b13bb3c0bacf48bee3ca6ea89f18b40f16566abd60546da  ad_0wue9a.txt
1734826b2774d00db2dc22dc2be1ac797a931e8bb080db73b63847191e832e3e  ad_dxv5z2.txt
27da858b608cabad572cd0050ad9844148ad30a519e0d6f582beb8969787b998  ad_33p8j8.txt
22438e6e7d6d6f89a373f4b22ee30e61e02e91d97ee501be6cade5517c71005c  buscar.cpp
662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4  testigos.json
81f991359488df6c2fadbf3f78f5136fda948530fdbb9092730685686a4bc759  verificar.py
~~~

**Relevo.** El intento `"$tmp/buscar" --buscar 727 358 13` terminó sin testigo. El primer paso para tratar sistemáticamente esa frontera es usar el teorema chino del resto en 7, 11 y 13. Toda terna inicial equivale a un centro módulo $1001$. La reflexión $x\mapsto n+1-x$ reduce esos 1001 valores a 501 órbitas porque $2$ es invertible módulo $1001$ y hay un único punto fijo. Interesa buscar una cobertura de 727 o reunir para cada órbita un árbol completo de obstrucciones con pesos enteros. Una exclusión en 727 alcanzaría 732. Para el hueco superior se puede ensayar la misma disyuntiva desde 734.

Queda abierta la minimalidad de 733. Esta búsqueda no resuelve los casos 734 a 738 ni excluye tamaños inferiores a 733. El intervalo consecutivo se cerró en 906 por ser el extremo del bloque de primos de 887. Las dos preguntas asintóticas del #688 quedan abiertas. Se entrega una prueba finita apoyada en cálculo verificable. La revisión independiente y la comprobación en Lean corresponden a etapas posteriores.
