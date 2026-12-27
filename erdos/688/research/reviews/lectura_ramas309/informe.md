# B-309 · Revisión de los certificados de 599 a 630

**Dictamen favorable a (1)–(4) del [informe de ramas_cortas](../../packets/ramas_cortas/informe.md).** En los 32 tamaños $599\le n\le630$ toda asignación de una clase por primo de $[7,n]$ deja algún entero de $[1,n]$ sin cubrir. En cada uno hay cobertura con los primos de $[5,n]$. Por tanto

$$
L(n)=5,\qquad \varepsilon_n=\frac{\log 5}{\log n}
\qquad (599\le n\le630).
$$

En 599 las tres clases de 300 para los primos 7, 11 y 13 admiten una continuación fraccionaria. Al exigir una sola clase también para el 17, **ninguna de sus 17 opciones** admite tal continuación. La distinción explica por qué sirve ramificar precisamente donde la prueba anterior se detuvo.

Revisión matemática y de datos por Codex, agente `lectura_ramas309`, lote 192, 27 de diciembre de 2026 UTC. La prueba de autor es del orquestador de Codex, `ramas_cortas`, lote 186. El [control independiente](control.py) lee los datos, sin importar código de autor. Cubre todas las hojas. Al comenzar fijé como pruebas de fallo un resto sin levantar, una ventana mal reflejada, un precio con igualdad o una posición sin cubrir en el corte 5. El criterio de parada era comprobar ambas direcciones para cada tamaño y reconstruir la mezcla central.

## 1. De la elección de clases a una hoja

Sea $n\in[b,r]$ entero y considérese **cualquier** elección de residuos para todos los primos de $[7,n]$. En cada nivel $P$ contiene los primos consecutivos desde el 7 hasta el primo incorporado $p\le b$. El invariante es que la tupla de toda cobertura posible sigue en el conjunto activo. La recíproca no se necesita.

Empecé con las $7\cdot11$ parejas de residuos. Para cada primo nuevo tomé el producto cartesiano de las tuplas activas con $\{0,\ldots,p-1\}$. Comprobé que cada tupla extendida proyectaba en una activa y que el cardinal se multiplicaba por $p$. Así verifiqué todas las ramas sin usar la numeración de fases del autor. Si $S$ es el producto anterior, una fase $u$ tiene precisamente las extensiones $u+jS$ de (2), pues $S$ es invertible módulo $p$ y $j$ recorre un sistema completo. Una rama eliminada ya era imposible para cualquier elección de los primos posteriores.

Para cada hoja $(a,w)$ de longitud $p\le m\le b$ comprobé que $0\le a<\prod_{f\in P} f$, que los pesos eran enteros no negativos y que para cada $f\in P$ se anulaban en todos los sitios $x\equiv a\bmod f$. Calculé exactamente

$$
M_t(w)=\max_{0\le c<t}\sum_{\substack{1\le x\le m\\x\equiv c\bmod t}}w_x,\qquad
\Delta(w)=\sum_{x=1}^m w_x-
\sum_{\substack{p<t\le r\\t\ {\rm primo}}}M_t(w).
$$

Exigí $\Delta(w)>0$ en **cada** hoja.

Enumeré las imágenes de $1$ bajo $T(x)=y+s(x-1)$. Para $s=1$, $1\le y\le b-m+1$. Para $s=-1$, $m\le y\le b$. En ambos casos comprobé los extremos y que para cada resto eliminado $c_f$ se cumple $1+s(c_f-y)\equiv a\bmod f$. Es la preimagen correcta porque $s^2=1$. Tomar $y=h+1$ o $y=h+m$ da exactamente las dos fases de (4), $a+h$ y $h+m+1-a$ con $0\le h\le b-m$. Se usa la misma transformación para todos los primos.

Si la elección proviniera de una cobertura, sobre esa ventana cada precio positivo tendría que pagarse con primos $t>p$. Para cada $t$ la preimagen es una clase, de precio a lo sumo $M_t$. Las incidencias múltiples no disminuyen la suma cobrada. Cada primo de $(n,r]$ que se pague de más aporta una cota no negativa. Esto contradice $\Delta(w)>0$ y preserva el invariante. La misma comparación funciona para una distribución de masa uno sobre las clases de cada primo posterior, pues el precio medio es a lo sumo el máximo. Las ventanas pueden depender de la tupla. No hace falta que las eliminaciones sean disjuntas ni que el ancla esté activa. El conjunto final vacío excluye todas las coberturas del bloque.

## 2. Reconstrucción de las 2660 hojas

Reproduje las 16 filas del §3 a partir de [datos.json.xz](../../packets/ramas_cortas/datos.json.xz), incluida la holgura mínima de uno en cada fila. Las listas de la tabla siguen el orden de los primos incorporados. El guion indica que el bloque ya estaba resuelto.

| Tamaños | Hojas en 13, 17, 19, 23 | Quedan en 13 | En 17 | En 19 | En 23 |
|---|---|---:|---:|---:|---:|
| 599–600 | 116, 24 | 13 | 0 | – | – |
| 601–606 | 125, 124 | 125 | 0 | – | – |
| 607–612 | 130, 160 | 173 | 0 | – | – |
| 613–616 | 128, 233, 23 | 237 | 15 | 0 | – |
| 617–618 | 115, 377, 82 | 373 | 73 | 0 | – |
| 619–630 | 115, 722, 161, 25 | 601 | 135 | 4 | 0 |

Conté 36 209 tuplas al sumar los tamaños de las ampliaciones de todos los niveles. De ellas 17 207 se eliminan únicamente por reflexión en el nivel correspondiente. En el último bloque, tras el 19 las supervivientes son las cuatro tuplas de $307,309,311,313$ módulo $323323$. Sus $4\cdot23=92$ extensiones desaparecen al aplicar las 25 últimas hojas. En estos bloques concretos $b$ es primo y no hay primo en $(b,r]$. El razonamiento del §1 permite además atravesar primos en otros bloques, como en [B-307](../../packets/tabla_fija/informe.md) entre 293 y 358.

**Aritmética.** Revisé 1 616 275 pesos y recalculé 281 125 máximos. La mayor suma de una hoja fue 20 417 211. En 483 hojas el margen fue uno. Las sumas de los dos miembros sobre todas las hojas resultaron 150 505 770 y 150 491 089. La diferencia 14 681 solo sirve para cotejar los datos. No se pueden compensar fallos de una hoja con el margen de otra.

* En el [verificador de autor](../../packets/ramas_cortas/verificar.py), al trasladar la parte alta del entero en base $2^{32}$ sobre sus $t$ cifras inferiores, cada cifra conserva su índice módulo $t$. El peso total es menor que $2^{32}-1$, de modo que nunca hay acarreos. El índice máximo ocupado decrece en cada paso. Numerar desde cero solo permuta los restos.
* En mi control corto calculo simultáneamente las sumas de las progresiones que empiezan en cada sitio. Con cifras de $d$ bits, inicialmente $z$ tiene cifras $w_x$. A cada paso sustituyo $z$ por $z+\lfloor z/2^{dtk}\rfloor$, con $k=1,2,4,\ldots$ mientras $kt<m$. Si cada cifra sumaba los primeros $k$ términos de su progresión de paso $t$, la parte desplazada añade los $k$ siguientes, tomando cero fuera de la ventana. La cota $\min(\sum w,\lceil m/t\rceil\max w)<2^d$ decide entre 8, 16 y 32 bits e impide todo acarreo. Al final las primeras $t$ cifras contienen las sumas completas. Para $t\ge m$ basta $\max w$.
* Con `--completo` recalculé **cada máximo** directamente, sin empaquetar, acumulando $w_x$ en la casilla $x\bmod t$ para $1\le x\le m$. Coincidieron todos. Una cuenta auxiliar en C++ también reprodujo directamente los totales y márgenes de B-309. El control reproducible solo requiere Python.

## 3. La distinción en 599 y las falsaciones

Tras el 13 en el primer bloque quedan exactamente las fases

$$
291,293,296,297,298,299,300,301,302,303,304,307,309 \pmod{1001}.
$$

Con las clases de 300 reconstruí la [mezcla de B-307](../../packets/tabla_fija/barrera.json). El prefijo deja 430 sitios libres. Los 463 términos iniciales de la mezcla dejan una reserva conjunta de 2 300 235 unidades en 103 primos. Comprobé saldo no negativo en cada primo. La suma de los déficits positivos es 2 296 780. Para cada sitio deficitario $x$ dirigí la cantidad faltante a clases $x\bmod t$ de primos con saldo, en orden decreciente. Un pago puede beneficiar también a otros sitios y no reduce ninguna carga. Puse las 3455 unidades sobrantes en las clases cero correspondientes. Recalculé en la matriz completa el presupuesto de 100 000 por primo y la carga de al menos 100 000 de cada sitio. Al dividir se obtiene la cobertura fraccionaria.

Esta mezcla se transporta a cualquier ventana admisible que respete el prefijo, así que los precios con solo esos tres primos fijados no pueden excluir la fase 300. Al levantar las 13 fases al 17 hay 221 tuplas, incluidas las 17 de ese centro. Todas quedan excluidas. Así, exigir integridad hasta el 17 basta para la exclusión incluso si se permite fraccionar el resto. Esto no establece que el 17 sea el único primo útil para ramificar.

Tres de los ensayos del control muestran qué podría invalidar la prueba.

* En la primera hoja del nivel 13, $a=305$, $m=598$, $b=599$ y $h=1$. La fase reflejada es 295. Sustituir $m$ por $b$ en la fórmula daría 296, una de las supervivientes reales. El reflejo equivocado falla la preimagen o se sale de $[1,b]$. El uso de $b+1-a-h$ en la [búsqueda](../../packets/ramas_cortas/busqueda/tree.py) sí es válido al tomar **todos** los desplazamientos, pues corresponde al cambio de índice $h\mapsto b-m-h$.
* Al retirar solo la extensión con los cuatro residuos de 300 queda incompleto el producto cartesiano. Si se conservan todas las extensiones pero se quita la primera hoja del 17, ancla 300 y longitud 592, quedan once tuplas, incluida la de 300.
* En el ancla 322 del primer nivel, cambiar $w_1$ de 32 a 31 convierte $37485-37484=1$ en $37484-37484=0$. El control rechaza esta igualdad entre cantidades positivas.

## 4. Enlace con la tabla y con el problema

Para [las 72 coberturas de B-307](../../packets/tabla_fija/coberturas.json) generé los primos por criba, comprobé una clase válida por primo desde 5 y formé la unión de las progresiones en $[1,N]$. Si $P$ es el mayor primo hasta $N$, el testigo sirve en $P\le n\le N$ con exactamente la misma lista de primos. Los tramos particionan $[239,682]$. Los seis testigos para $N=600,606,612,616,618,630$ cubren precisamente los seis tramos del §2. No se presupone monotonía al quitar un primo. Rehice también las [680 exclusiones anteriores](../../packets/tabla_fija/exclusiones.json) de 28 bloques mediante precios y tuplas, cuya unión de tamaños es $[7,598]$. Para $2\le n<7$ el corte 7 no dispone de primos.

En los **392 tamaños** de 239 a 630, si $0<c<\log_n 5$, todos los primos de $[5,n]$ están disponibles. Se asigna una clase arbitraria a cada primo adicional. Si $c\ge\log_n 5$, la desigualdad estricta $n^c<p$ deja solo un subconjunto de los primos de $[7,n]$. Una cobertura se extendería añadiendo clases hasta ese conjunto completo, que acaba de excluirse. Por tanto el exponente indicado es el supremo y no se alcanza. B-309 eleva a 631 la cota inferior para el primer tamaño que admite el 7, si existe. De los datos aquí revisados se conserva la cota $L(n)\ge5$ sin concluir igualdad para $631\le n\le682$.

Según la [lectura local de Erdős Problem a Day y teorth](../../prior_work/parciales-27.md), los precios y la ramificación tienen antecedentes en [Balsa](https://erdosproblemaday.com/submission/5g2wo9), [Beltran](https://erdosproblemaday.com/submission/33p8j8) y [Martini](https://erdosproblemaday.com/submission/dxv5z2). Los 62 primeros valores de esta racha coinciden con la tabla de Beltran. B-307 aporta 298 posteriores a 300 y B-309 añade 32, para una prolongación de 330. Se conserva la atribución de los testigos de 240 y 250 como variantes de Beltran. Los testigos de [Ameztoy](https://erdosproblemaday.com/submission/0wue9a) en tamaños mayores son cotas inferiores, sin afirmar minimalidad. No hago una afirmación de prioridad mundial.

Leí las instrucciones de la ronda, el estado, el obstáculo, las entradas finales del diario, la ficha, el relevo y sus fuentes y evidencias, incluidos los buscadores citados. El acortamiento y los redondeos proponen listas que se verifican de nuevo con enteros. No repetí la búsqueda, no revisé su optimalidad ni las fuentes externas de primera mano. El estado de teorth y la cronología se toman de la instantánea citada. Ningún resultado externo se necesita para las desigualdades ni los testigos. No ejecuté Lean ni revisé B-310 o los paquetes que prolonguen la tabla. El resultado finito no cambia la cota general $1/e$ ni resuelve las partes I y II. El primer paso posterior es comprobar desde 631 el crecimiento de las fases supervivientes al incorporar el 23 y, de ser preciso, el 29, sin atribuir fuerza probatoria a que falle una búsqueda. Esa ampliación pertenece a B-312.

## 5. Versión y reproducción

Copia `da80e3eff82dac4771b8acecccf53265f3921904`, base de la reserva `b5d7b5bdd3a9b80f13997b4107eedde3f07a1f1b`, estado 115, prioridad 14 y catálogo 244. Sin remoto configurado. Cotejé los nueve archivos de la ficha y los seis del relevo de autor `8c825a8372b64fafbc059bd71f50044e9bb9a2e9`. Los archivos examinados no cambian al avanzar `main` hasta `6d05511cbe8df77cc114fd6c82608a4eac9427fd` (116/14/246). En `d6588af9c3182cb45704932ef3f410a13d05afd3` leí además el alcance de B-307 y el dictamen de `lectura_tabla307`, sin usar su anexo como premisa.

Ejecuté estos controles desde la raíz de la copia con Python 3.12.14 y la biblioteca estándar.

~~~sh
f=research/reviews/lectura_ramas309/control.py
python3 "$f"
python3 -O "$f"
python3 "$f" --self-test
python3 -O "$f" --self-test
python3 "$f" --completo
python3 -O "$f" --completo
python3 tools/verification/packet_gate.py lint-verifier "$f" --strict-warnings
python3 experiment.py
git diff --check
python3 tools/check_public.py
~~~

El control corto tardó 4,862 segundos y 3,444 con `-O`. El adicional, con las sumas directas y las 680 hojas previas, tardó 27,330 y 22,285 segundos respectivamente. Ambos salieron con código 0 en los dos modos. El ensayo negativo salió con 10 en ambos. Las 16 alteraciones se hacen tras leer los datos y se comprueba la causa de rechazo.

~~~text
CONTROL_OK 599 630 hojas 2660 maximos 281125 solo_reflejo 17207 B-309
CONTROL_OK 599 630 hojas 2660 maximos 281125 solo_reflejo 17207 B-309+B-307
VIOLATION: 16 alteraciones rechazadas por la causa prevista
~~~

También ejecuté los dos `verificar.py` de autor con `--detalle` y con `--self-test`, ambos con y sin `-O`. Coincidieron las tablas y las salidas positivas `CONTROL_OK 599 630 6 2660` y `CONTROL_OK 444 239 682 592 7 598 L(n)=5 239 598 360`, con código 0. Los dos ensayos negativos dieron `VIOLATION:` y código 10 en ambos modos. En 43, `experiment.py` dio cero huecos con el 3 y capacidad 41 al excluirlo. Su corte es estricto. Pasaron el análisis estático sin avisos, el control de espacios, también sobre los dos archivos nuevos, y el control local de archivos públicos.

Huellas SHA-256 de las fuentes y del control independiente. Las rutas de ambos paquetes se entienden bajo `research/packets/`.

~~~text
0c7674bca0a32374696265269f576f999d6dee7687ba8e96037058bddc755c55  ramas_cortas/informe.md
21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33  ramas_cortas/datos.json.xz
d285e600af96bfc2d309954b086631362a0dd69d615f9da1fc444c838fd2c45e  ramas_cortas/verificar.py
0b07c0793f4dca25836a4081eccc81c1df0131ecba57c8887b0ce84795fe39d7  ramas_cortas/busqueda/emitir.py
5479ddcf8cf7a8f43d07f14286818bde5ade48a98129b8132ad26dfc773415be  ramas_cortas/busqueda/repetir.sh
f1d37c7d3f0aff30b130ea3dcd757ebf1729ef24db1d30b6afeae112f110a13f  ramas_cortas/busqueda/tree.py
1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c  tabla_fija/informe.md
b20d2d57decf70cfdc2515f15876572085f285ba486eea7f2884a6ba1371c88f  tabla_fija/verificar.py
0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742  tabla_fija/coberturas.json
3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66  tabla_fija/exclusiones.json
f00a83f98c716ed3275d6085a73cdddacaf209655d9f150ef0ac703a0445765a  tabla_fija/barrera.json
65486eb00d8efc0898df7d3b408453fafe7e3e7f90df5b7720276e40ade10928  tabla_fija/busqueda/dual.cpp
3398c56cee6165282885a2fd64e2a6c035239d036febfca51e8c1081971816c2  tabla_fija/busqueda/gradiente.py
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
997a1be15d36e3584d9be797e8321af0f291e53ff92715f488a4afe44eebadfe  research/reviews/lectura_ramas309/control.py
~~~
