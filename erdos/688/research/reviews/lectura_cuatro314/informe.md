# B-314 · Dictamen sobre el corte 13 entre 2411 y 2477

**Favorable a la prueba escrita y al certificado entero de [cuatro_trece](../../packets/cuatro_trece/informe.md).** Con una clase por cada primo de $[13,2477]$ queda al menos un hueco en $[1,2411]$. Esto excluye el corte inclusivo 13 en los **67 tamaños** de 2411 a 2477. Las [coberturas de B-308](../../packets/testigos_once/alcance.md) y la [exclusión de B-313](../../packets/once_trece/informe.md) completan la igualdad $L(n)=11$ para los 607 enteros de 1871 a 2477. El §4 separa dos observaciones adicionales de esta revisión.

Revisor independiente de IA de OpenAI Codex `lectura_cuatro314`, lote 201, 27 de diciembre de 2026 UTC. Autor de B-314, el orquestador de Codex como `cuatro_trece`, lote 193. Mi criterio de cierre fue reconstruir cada máximo y cubrir cada cuádrupla, con atención a una posible fase omitida, un margen nulo o un primo nuevo sin pagar. El [control propio](control.py) solo lee los [datos de B-314](../../packets/cuatro_trece/datos.json.xz).

## 1. Qué garantizan los precios

Una criba de Eratóstenes da los cuatro primos iniciales $F=(13,17,19,23)$ y otros 358 primos $P$ de 29 a 2477 inclusive. En total son 362. Una fila del certificado fija un entero $0\le a<96577$, una lista $w$ de $23\le m\le2411$ pesos enteros no negativos y una lista $C$ de 358 entradas en el orden de $P$. Para cada $f\in F$ recuperé las progresiones módulo $f$ que solo contienen ceros de $w$. En estos datos hay exactamente una por módulo, la de $a$. Para la prueba basta que sea nula la de $a$.

Pongo $w_x$ en el sitio $y_x=z+\sigma(x-1)$, $1\le x\le m$, con $\sigma=1$ y $1\le z\le2412-m$, o $\sigma=-1$ y $m\le z\le2411$. Todos los sitios están en $[1,2411]$ y son distintos. Para la cuádrupla de clases
$$
u_f=z+\sigma((a-1)\bmod f)\pmod f\qquad(f\in F),
$$
la condición $y_x\equiv u_f\pmod f$ equivale a $x\equiv a\pmod f$. Ningún primo inicial paga un peso positivo. Para $p\in P$, la preimagen de cualquier clase es una sola clase, porque el signo es invertible. El peso de la unión en esa ventana no supera
$$
\sum_{p\in P} C_p,\qquad
C_p=\max_{0\le i<p}\sum_{j\ge0,\ 1+i+jp\le m} w_{1+i+jp}.
$$
Si el margen $g=\sum_x w_x-\sum_{p\in P} C_p$ es positivo, falta peso y queda algún sitio sin cubrir. Los solapamientos solo pueden reducir el peso de la unión respecto de la suma. El argumento vale igualmente si los primos de $P$ reparten cada uno una unidad entre clases y se pide carga al menos uno en cada sitio. El máximo de un primo domina la media de sus precios.

**Cómputo exacto.** Una columna $i$ del máximo es la clase de $i+1$ módulo $p$, incluida la del cero. En el modo ordinario separé los pesos en bloques sucesivos de $p$ sitios. Solo las primeras $d=\min(p,m-p)$ columnas pueden tener dos o más entradas, ninguna si $d\le0$. Las restantes suman a lo sumo $M=\max w$. A su vez el máximo de todas las columnas es al menos $M$ por no negatividad. Basta comparar $M$ con el mayor valor de esas $d$ columnas.

En cada bloque codifiqué las primeras $d$ entradas como cifras de base $2^{16}$, en orden creciente de potencia, con ceros finales si el bloque es corto. Sumé los enteros de los bloques y leí las cifras de la suma. Cada suma parcial de columna está acotada por $M\lceil m/29\rceil$, a lo sumo 41 984 en el archivo. Se comprueba antes de sumar que es menor que 65 536. Por ello no hay acarreos. El modo `--directo` prescinde del empaquetado y de los atajos para clases cortas. Suma por separado las $p$ progresiones para cada $p$, incluidas las vacías. Ambas vías exigen **igualdad** con cada máximo guardado.

| Cantidad | Recuento |
|---|---:|
| Filas | 447 |
| Longitudes mínima y máxima | 2273 y 2358 |
| Pesos, incluidos ceros | 1 028 448 |
| Máximos, $447\cdot358$ | 160 026 |
| Clases de esos máximos, $447\sum_{p\in P}p$ | 188 058 264 |
| Suma de pesos de las filas | 118 195 747 |
| Suma de máximos de las filas | 118 192 376 |
| Menor y mayor margen | 1 y 75 |
| Filas con margen 1 | 72 |

La prueba exige positividad **en cada fila**. La diferencia de los dos totales no bastaría. El verificador de autor también separa las filas. Su modo rápido prueba la cota superior por plegados sucesivos, sin exigir en general que se alcance. Comprobé que en cada plegado el desplazamiento es múltiplo de $p$ cifras y que se reduce la longitud hasta $p$. El control previo de sumas y topes por debajo de la mitad de la base evita acarreos y préstamos al comparar. El modo directo del autor exige el máximo exacto.

## 2. Cobertura de todas las cuádruplas

Marqué el producto cartesiano de los cuatro conjuntos de residuos transportando las progresiones nulas desde ambos extremos de cada ventana. Aparecen **99 432** marcas y **96 577** cuádruplas distintas. Hay 93 722 con una marca y 2855 con dos. Cada orientación da 48 315 cuádruplas distintas y 53 aparecen en ambas. La enumeración cubre las 23 opciones del 23 para cada una de las $13\cdot17\cdot19=4199$ ternas. No se restringe la elección a un centro situado en el intervalo.

Hay un segundo control breve. Ordenando por ancla, los intervalos enteros $[a,a+2411-m]$ empiezan en 1206 y se unen sin huecos hasta 49 520. Las reflexiones respecto del intervalo completo producen $2412-[1206,49520]=[-47108,1206]$. La unión contiene 96 629 enteros consecutivos, suficientes para todos los residuos módulo $S=13\cdot17\cdot19\cdot23=96577$. Por coprimalidad, reducir módulo cada $f$ da una biyección entre los 96 577 residuos módulo $S$ y las cuádruplas. En términos del autor, $2412-(a+t)=t'+m+1-a$ con $t'=2411-m-t$, que recorre el mismo rango. Se justifica la reflexión sin ninguna hipótesis de simetría sobre la asignación.

**Falsaciones.** Suprimir la primera fila deja 107 cuádruplas sin tratar. Acortar la base a 2410 conservando todo $P$ deja 170. El segundo fallo explica por qué las mismas ventanas no prueban la afirmación reforzada con esa base. En la fila 11, $a=2067$, $m=2299$, el peso es 148 245 y la suma de máximos 148 244. Al bajar el primer peso de 8 a 7 se conservan los 358 máximos y el margen se anula. Los controles detectan estos tres cambios por sus causas, además del extremo derecho alterado, un tope omitido, un peso booleano, un ancla errónea y las alteraciones de una unidad de los máximos del 29 y del 2477.

## 3. Conexiones y atribución

**Los saltos de primo.** Para $2411\le n\le2477$ una cobertura de $[1,n]$ con los primos de $[13,n]$ cubriría $[1,2411]$ y seguiría haciéndolo al completar arbitrariamente hasta 2477. Los nueve primos de $(2411,2477]$ son 2417, 2423, 2437, 2441, 2447, 2459, 2467, 2473 y 2477. Cada uno se paga en cada fila con $C_p=M$ por ser mayor que $m$. También se paga el 2411. No se interpola la imposibilidad entre tamaños con listas de primos diferentes.

**La barrera de tres primos.** Tomé del §4 de B-313 únicamente el caso de 2477. Con 13, 17 y 19 en las clases del sitio 1239 quedan 2038 sitios y 359 primos desde el 23. Al acumular las 2286 ternas por primo y clase y consultar cada sitio por su resto, obtuve 852 074 fichas de déficit y 870 224 sin asignar, con unidad 10 000. Cada ficha libre de cualquier primo puede cubrir una unidad en cualquier sitio deficitario. Por tanto se completa la mezcla. El 23 ya emplea 9993 fichas en 13 clases distintas. Esto explica por qué la mezcla es compatible con B-314. Al imponer una sola clase de 23 desaparecen **todas** las continuaciones, incluso fraccionarias para los 358 primos posteriores. Por ejemplo, la cuádrupla central $(4,15,4,20)$ usa la fila 1 con $a=1206$, $m=2358$, $z=34$, $\sigma=1$. Su margen es $632181-632156=25$.

**Empalme.** B-313 excluye el 13 hasta 2410. Su último bloque es $2399$–$2410$. La revisión independiente de `lectura_tramos313` está en `7259832951835c029b672393627f402116db92ed`. El [dictamen sobre B-308](../lectura_once308/informe.md) acredita 82 listas desde 11. Como control local del empalme, tomé de [testigos.json](../../packets/testigos_once/testigos.json) solo las once listas finales, de 2410 a 2477. Rehice los primos y comprobé por congruencias que el grado mínimo es uno al final de cada tramo. Por restricción con la misma lista de primos cubren 2399–2477. En 2477 hay 363 primos desde 11, 2891 incidencias y grado máximo 61. La optimalidad en los 540 tamaños anteriores a 2411 usa B-313 y la existencia en los 607 usa B-308.

Si un corte primo mayor que 11 permitiera una cobertura, bastaría añadir las clases omitidas hasta el 13 para contradecir la exclusión. Para el #688, $0<c<\log(11)/\log n$ deja el 11 disponible y se pueden añadir los primos admisibles restantes. En la igualdad y por encima se pierde el 11, pues el extremo es estricto. Así $\varepsilon_n=\log(11)/\log n$ es el supremo y no se alcanza en esos 607 tamaños.

**Créditos.** Cotejé los dictámenes públicos locales de [David Balsa](https://erdosproblemaday.com/submission/5g2wo9), [Juan Beltran](https://erdosproblemaday.com/submission/33p8j8) e [Iban Ameztoy](https://erdosproblemaday.com/submission/0wue9a), los lemas 1–3 de Beltran y el §2 del [informe de julio](https://erdosproblemaday.com/report/688). El criterio de precios por hoja y la reflexión se encuentran en los antecedentes de Balsa y Beltran. El uso de ventanas para bloques con distintos primos procede de [B-307, §3](../../packets/tabla_fija/informe.md), y [B-309](../../packets/ramas_cortas/informe.md) trata el paso a un primo adicional. El dictamen sobre la entrega de Ameztoy confirma $L(2477)\ge11$ y deja abierta su optimalidad. La declaración pública de Ameztoy le atribuye la dirección y los criterios de control, y a OpenAI Codex la construcción y la prueba. Las listas de `testigos_once` son propias del proyecto. No tuve acceso a los archivos privados de Ameztoy ni comprobé su Lean. No afirmo prioridad mundial.

## 4. Consecuencias adicionales del lector

1. Para cualquier elección de una clase por primo de $[13,n]$, $2411\le n\le2477$, sea $e$ el número de primos de $(n,2477]$. Han de quedar **al menos $e+1$ huecos en $[1,2411]$**. Si hubiera a lo sumo $e$, se dedicaría un primo adicional a cada hueco y se completaría la cobertura imposible. En 2411 son al menos diez huecos. Además, el siguiente primo tras 2477 es 2503. De 2478 a 2502 se mantiene la exclusión del 13 por la misma lista. Junto con B-313, todo tamaño que admita el 13 es al menos 2503. Esto no establece la existencia desde 11 después de 2477.
2. Para $2411\le n\le2477$ fijemos una clase de cada uno de 13, 17 y 19. Supongamos que los primos de $[23,n]$ pueden completar la cobertura de $[1,n]$ repartiendo cada uno una unidad entre sus clases. Sea $\lambda_j$ la masa de una clase $j$ del 23. Elijo una fila y una ventana que traten esa terna y $j$. Dicha clase solo toca peso cero. Si $T$ es el máximo de las 23 sumas de clase de $w$ módulo 23, el peso cubrible por ese primo es a lo sumo $(1-\lambda_j)T$. Como los primos mayores que 23 aportan a lo sumo $\sum_{p\in P} C_p$, se requiere $1-\lambda_j\ge g/T$. El mínimo de $g/T$ entre las 447 filas es $1/28043$. Para la terna central de 2477 el mínimo entre sus 23 marcas es $1/7197$, y para la clase central $j=20$ se obtiene $25/29544$. Son cotas necesarias para estas mezclas, sin afirmación de optimalidad.

**Primer límite y siguiente ensayo.** En 2503 entraría un primo más. Pagarlo sobre las mismas ventanas costaría $M\ge128$, superior a todos los márgenes actuales. La siguiente prueba podría usar ventanas más largas dentro de $[1,2503]$ y exigir de nuevo la cobertura de todas las cuádruplas con el primo nuevo incluido. La evidencia es finita y no altera la cota general $1/e$ ni responde a las dos preguntas asintóticas.

## 5. Trazabilidad y reproducción

Base `4fc796550ad2c45a1ac8d0afd31feddc551b123e`, copia reservada `9e697dbd9f7e4ea698e317a7abe8c7518165acae`, rama `r20/lectura_cuatro314`, versiones 120/14/253. Sin remoto configurado. Cotejé los SHA-256 de las ocho fuentes de la tarjeta y de las siete evidencias del relevo con el [catálogo](../../../docs/research/priority-state.json). Los siete archivos integrados en `1599ae450c33f4a007328989d69af688f64a4f10` coinciden byte a byte. En la copia solo se añadió al paquete el recibo de comprobación. En `main` hasta `5a63ec0c40a033a0531fcf13f05549d47b81cca3` (121/14/255) seguían iguales las fuentes y evidencias cotejadas. Se incorporaron la revisión de B-313 y la decisión v121.

Leí las instrucciones de la ronda, el estado, el obstáculo, la ficha, los relevos pertinentes, las fuentes de la ficha y el paquete de autor. Del diario y del registro de intentos consulté las partes pertinentes. Leí las pruebas escritas de B-308 y B-313 y sus dictámenes para contrastar las implicaciones. Los cálculos auxiliares del §3 se ciñen al empalme y a la mezcla de 2477. El control reproducible propio se ciñe a B-314. No repetí las otras dos revisiones completas ni ejecuté Lean o los buscadores. La reducción de la ventana por tanteos en el buscador de B-314 solo propone filas. No supuse monotonía del margen al recortar ni convergencia del optimizador.

Desde la raíz, con Python 3.12.14 y biblioteca estándar, los controles de autor y del lector salieron con 0 en ambas vías de cálculo y con 10 en las pruebas negativas, también con `-O`. El autor rechazó sus seis alteraciones. El control propio tardó 4,45 y 4,42 segundos de CPU en modo ordinario, 35,09 y 36,51 en directo. El máximo de memoria residente de estas ejecuciones fue 53 092 KiB. La ejecución ordinaria en la compuerta con 2 GiB y 10 segundos de límite tardó 5,803 segundos de reloj. El análisis estático, el cotejo del recibo de autor, el antecedente B-307, los controles de espacios en blanco y de archivos públicos pasaron.

~~~sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
v=research/reviews/lectura_cuatro314/control.py
p=research/packets/cuatro_trece
for o in '' -O; do
    python3 $o "$p/verificar.py" --detalle
    python3 $o "$p/verificar.py" --directo --detalle
    python3 $o "$v"
    python3 $o "$v" --directo
    for s in "$p/verificar.py" "$v"; do
        rc=0
        python3 $o "$s" --self-test || rc=$?
        test "$rc" -eq 10
    done
    rc=0
    python3 $o "$v" --directo --self-test || rc=$?
    test "$rc" -eq 10
done
python3 -O research/packets/tabla_fija/verificar.py
python3 tools/verification/packet_gate.py lint-verifier "$v" --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir "$p" --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK B-314 ordinario filas 447 máximos 160026 fases 96577 mínimo 1 central 23
CONTROL_OK B-314 directo filas 447 máximos 160026 fases 96577 mínimo 1 central 23
VIOLATION: nueve alteraciones rechazadas por su causa
~~~

Huellas SHA-256 de las principales entradas y del control independiente. Los cuatro textos públicos son copias locales de las páginas recogidas en la [nota del 27 de diciembre](../../prior_work/parciales-27.md). Cotejé los HTML con las huellas de esa nota.

~~~text
dbc67ecafa119afef66fdd4bf65ffd7f10452143d6b3359ef0ad17b2683ceb7a  cuatro_trece/informe.md
c3c8112b72ed3e1701603cc277fbaa48dd2b4a0a769f3753935122f6ae36479e  cuatro_trece/verificar.py
1775c8adaec273b4ef3ff92dc146545209c0c1c7d1fa098944d17458963bdbee  cuatro_trece/datos.json.xz
a3e765f2bb97c2b9b4b60dbc3c269d103383067cb7b264eba037f3d7b8980917  JSON descomprimido
79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648  testigos_once/informe.md
dc9ac4806209e5f6d13478da0b17626040dfb940bd2c91340bfcd9bc6794db4d  testigos_once/testigos.json
c3490e432b644896a6a03f3c78e500feebd0c0bcbe91e0098ecf2b72ba397fd3  lectura_once308/informe.md
62de3c8ad64a744f1ad3b3c5691aff1e5d5c3b5b3507fb030f2df550a2e70979  once_trece/informe.md
5b9f25db7ed0d0aae0d113fa67bee63352957e387e9ba79cd122589dc98341cb  once_trece/datos.json.xz
92dfa1767f0df10bdc1e699b7d7ca1f3ba73fac06240dd81a97b04994f0ba0e8  lectura_tramos313/informe.md en main
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
a27d366f172ec5fbe244a689bc42fe8ae91d7fd0b4782196f4779fa22b3a48a9  ad_5g2wo9.txt
27da858b608cabad572cd0050ad9844148ad30a519e0d6f582beb8969787b998  ad_33p8j8.txt
c84c42c5e913ac133b13bb3c0bacf48bee3ca6ea89f18b40f16566abd60546da  ad_0wue9a.txt
0ea28a1b4490680b2eaaeeba75ecafcd1e0fbccbdc7f6bb599731485d1b34ef0  ad_688.txt
2bc960fd32b0f190cb2efc58dad8d1165f7ee6f8687cc59eac4c48d2ffdc4c5b  lectura_cuatro314/control.py
~~~
