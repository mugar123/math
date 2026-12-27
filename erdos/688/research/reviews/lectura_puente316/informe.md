# B-316 · Dictamen sobre el corte 7 de 907 a 1870

**Favorable** al [informe de puente_siete](../../packets/puente_siete/informe.md), §§1–3 y conclusiones matemáticas del §4. Hay cobertura de $[1,n]$ con una sola clase por cada primo $7\le p\le n$ en los **964 tamaños** de 907 a 1870. En **toda** cobertura con esos primos hay un sitio donde coinciden al menos tres de las clases de $7,11,13,17,19,23$. En los últimos 382 tamaños los testigos tienen grado máximo cuatro, de modo que el mínimo posible del grado máximo es tres o cuatro.

Revisión matemática y de los certificados enteros por el agente de IA de OpenAI Codex `lectura_puente316`, lote 204, 27 de diciembre de 2026 UTC. Autor de B-316, el agente `puente_siete`, lote 198. El [control independiente](control.py) usa la biblioteca estándar de Python. Mi primer ensayo fue clasificar las fases del teorema chino del resto (TCR) por la primera coincidencia triple. Un hueco, un grado excesivo, una fase sin tratar o una hoja con margen no positivo habría invalidado el paso correspondiente. El criterio de cierre fue comprobar los testigos, todos los descartes y los empalmes.

## 1. Los grados de los testigos

Generé los primos por criba. Para cada par de primos consecutivos $b,b'$ con $907\le b<1871$ exigí el testigo de $e=b'-1$, con corte 7 y un entero $0\le a_p<p$ para cada primo del corte en orden creciente. En $b\le n\le e$ la lista de primos es constante. Basta restringir a $[1,n]$ la elección del extremo derecho. Los bloques primero y último son 907–910 y 1867–1870.

En los [131 objetos](../../packets/puente_siete/testigos.json) validé los **28 427 residuos**. Para $i=(a_p-1)\bmod p$ la máscara de la clase se obtiene truncando a $e$ bits la suma $2^i\sum_{j=0}^{\lfloor e/p\rfloor}2^{pj}$. El bit cero representa el sitio 1. El residuo cero comienza en el sitio $p$. Mantuve conjuntos $E_k$ de sitios con grado al menos $k$, con $E_0=[1,e]$. Al llegar la máscara $C$ actualicé $E_k$ por $E_k\cup(C\cap E_{k-1})$ en orden descendente. Así cada acierto sube exactamente un nivel. Es el método de niveles del [dictamen sobre B-308](../lectura_once308/informe.md).

Para cada restricción puse $d_k=|E_k\cap[1,n]|$. Los huecos son $n-d_1$, el exceso $W=\sum_{k\ge2} d_k$ y los cruces no ordenados $J=\sum_{k\ge2}(k-1)d_k$. El último nivel no vacío da $\max D$. El total sobre los 964 tamaños da 1 338 514 sitios, cero huecos, 1 669 038 incidencias, $W=330524$ y $J=485321$.

| Tamaños | $\max D$ en los testigos | Cantidad |
|---|---:|---:|
| 907–1446, 1451–1480, 1483–1488 | 16 | 576 |
| 1447–1450 | 6 | 4 |
| 1481–1482 | 11 | 2 |
| 1489–1870 | 4 | 382 |

Para el mayor prefijo alineado $A$ resolví sucesivamente las congruencias. Si la fase común actual es $t$ módulo $Q$, la nueva es $t+Q((a_p-t)Q^{-1}\bmod p)$ módulo $Qp$. Uso el primer representante **positivo**, incluido el periodo si la fase es cero. Al superar $n$ ya no cabe el prefijo ni ninguna prolongación. Obtuve $A=3,4,15,16$ respectivamente en $340,68,112,444$ tamaños. El primo número 16 desde el 7 es el 67. Coinciden las nueve filas del §2 del autor. Por ejemplo, en 1290 hay grado 16 y $A=15$, por lo que las dos estadísticas son distintas. El límite de grado cuenta todas las clases, también en el remate de [buscar.cpp](../../packets/puente_siete/buscar.cpp). El cambio en 1489 corresponde al límite impuesto. Este cálculo deja abierto el primer tamaño que admite grado máximo a lo sumo cuatro.

## 2. Qué seis clases pueden evitar una terna

Sea $P=\{7,11,13,17,19,23\}$ y $M=\prod P=7436429$. Toda elección de las seis clases equivale por el TCR a una única fase $t$ módulo $M$. Para cada producto $d$ de tres primos distintos de $P$, el primer sitio de esa terna es $\rho_d(t)=1+((t-1)\bmod d)$. En particular $\rho_{1001}(t)\le1001$ porque $7\cdot11\cdot13=1001$. Desde 1001 hay triple en esas tres clases sin hipótesis de cobertura.

Para $907\le n\le1000$ la clasificación exacta de las fases sin triple en $[1,n]$ es

$$
t=1001j-z\pmod M,\qquad
j\in\{0,1,3715\},\qquad 0\le z\le1000-n. \tag{R}
$$

**Cálculo independiente.** Evitar ya la primera terna en $[1,907]$ exige $0\le z\le93$ y deja libre el índice $0\le j<7429$. La representación es única por reducción primero módulo 1001 y después módulo 7429 del cociente. Para cada $j$ y cada uno de los 20 productos pongo $v=\rho_d(1001j)$. Si $v\le907$, evitar la terna exige $z\ge v$ y esto basta, pues $v-z+d\ge1-93+1001>907$. Si $v>907$ hace falta y basta $z\le v-908$. Intersecté esas cotas con $[0,93]$ en cada uno de los 7429 índices. Solo sobreviven los tres de (R), cada uno con el intervalo completo. Para las 282 fases comprobé $\min_d\rho_d(t)=1001-z$, lo que prueba (R) en todos los tamaños. El modo completo recorre también directamente las $M$ fases y compara las primeras coincidencias.

Resultan $3(1001-n)$ posibilidades en cada tamaño. En 1000 aún quedan las fases $0,1001,3718715$, todas con primera terna en 1001. La clasificación incluye las coincidencias que ocurrirían justo fuera del intervalo. En el recorrido del autor, al añadir una clase se crea la primera terna exactamente si la clase toca un sitio ya doble. Actualizar los dos conjuntos con sus valores anteriores conserva esa interpretación. Comparé aparte las tuplas de ese recorrido con las de (R) en los siete inicios. Coinciden como conjuntos.

## 3. Exclusión de todas las fases de (R)

En una [ventana](../../packets/puente_siete/pesos.json.xz) de parámetros $b,r,a,u,m$ usé la fase local $s=a+3714\cdot1001u$ módulo $M$. Es la del autor porque $2s\equiv 2a-1001u\pmod M$ y $M$ es impar. Los cambios de variable son $x\mapsto h+x$ y $x\mapsto h+m+1-x$ para $0\le h\le b-m$. En ambos casos la imagen de $[1,m]$ cabe en $[1,b]\subseteq[1,n]$. Las fases globales son $h+s$ y $h+m+1-s$ módulo $M$.

Se puede ver el reparto sin suponer ninguna alineación. Escribamos $D_0=1001-b$, par en estos bloques.

* Con $u=0$, los intervalos $[a,a+b-m]$ de las filas de cada bloque parten $[b+1,1001]$. Son las fases $j=1$ de (R) en $n=b$. Al reflejarlas por $t\mapsto b+1-t$, invirtiendo también el orden de los desplazamientos $h$, aparecen todas las de $j=0$.
* En cada bloque hay una fila con $u=1$, $a=b+1$ y $b-m+1=D_0/2$. En sentido directo da $j=3715$ y $z=D_0-1-h$. En sentido inverso da el mismo $j$ y $z=D_0/2-1-h$ porque $-3714\equiv3715\bmod7429$. Así se cubren las dos mitades.

El control exige igualdad de conjuntos, unicidad de la ventana con su orientación y desplazamiento, y que cada tamaño quede tratado. La unicidad es una comprobación de estos datos. Para la prueba basta la inclusión de todas las fases necesarias. Son 804 fases sumadas en los inicios, 402 por orientación. La tabla cuenta también los **13 395 pares** $(n,t)$ exigidos en los 94 tamaños.

| Tamaños | Fases al inicio | Pares $(n,t)$ | Filas | Hojas | Menor margen |
|---|---:|---:|---:|---:|---:|
| 907–936 | 282 | 7155 | 5 | 145 | 8 |
| 937–952 | 192 | 2712 | 5 | 89 | 5 |
| 953–970 | 144 | 2133 | 4 | 88 | 22 |
| 971–982 | 90 | 882 | 4 | 88 | 35 |
| 983–990 | 54 | 348 | 3 | 59 | 6 |
| 991–996 | 30 | 135 | 2 | 30 | 76 |
| 997–1000 | 12 | 30 | 2 | 30 | 163 |

**Una clase por primo.** Toda preimagen de una clase por cualquiera de los dos cambios de variable es una sola clase del mismo módulo. En 18 filas se fija el 29 y se recorren sus 29 residuos sin imponerle ninguna condición de terna. Las imágenes de los 29 residuos locales forman una permutación para cada desplazamiento y signo. En siete filas el 29 queda libre y se cobra su máximo. Así se obtienen $18\cdot29+7=529$ hojas.

En cada hoja, para todos los pesos positivos comprobé $\gcd(x-s,M)=1$ y, si el 29 estaba fijado, $x\bmod29$ distinto del índice de la hoja. Sea $R$ la lista de todos los primos libres hasta $r$. En una cobertura los sitios de precio positivo deben cobrarse al menos una vez por esos primos. Contar también los primos de $(n,r]$ solo aumenta el coste permitido. Se exige en cambio

$$
\sum_{x=1}^m w_x >
\sum_{p\in R}\max\left(32768,\ \max_{c\bmod p}\sum_{x\equiv c\ (p)} w_x\right),
$$

con las sumas interiores en $[1,m]$. Esta contradicción excluye cada fase.

**Aritmética.** Recalculé los 80 664 máximos de los 493 612 pesos enteros. Cada hoja tiene máximo 32768. Para $p\ge m$ basta ese valor. Para $p<m\le2p$ sumé por parejas a distancia $p$ y usé 32768 para las clases unitarias. Si $2p<m$, dividí la lista en filas de longitud $p$, completé con ceros y sumé por columnas. En el modo completo sumé además las progresiones para cada residuo de cada primo y comparé el máximo exacto sin elevarlo a 32768. Coincidieron todos. En el [verificador de autor](../../packets/puente_siete/verificar.py), la suma máxima por hoja, 14 423 752, es menor que $2^{32}$. Plegar los dígitos en bloques de longitud $p$ conserva las sumas sin acarreo hasta tener un dígito por clase. El cambio de $x$ a $x-1$ permuta las clases y solo las primeras $\min(p,m-p)$ columnas pueden tener dos sitios o más para $p<m$.

## 4. Consecuencia exacta y límites

B-316 da por sí sola $L(n)\ge7$ en 907–1870. La exclusión de 11 de [B-313](../../packets/once_trece/alcance.md), ya [revisada por lectura_tramos313](../lectura_tramos313/informe.md), comprende 907–952 por descuento y 953–1290 por ventanas. Como cualquier corte mayor se completaría hasta el 11, se obtienen **384 nuevas igualdades** en 907–1290. Junto con [B-306](../../packets/testigos_siete/alcance.md) resultan

$$
 L(n)=7,\qquad \varepsilon_n=\frac{\log 7}{\log n}
 \qquad(739\le n\le1290),
$$

552 tamaños consecutivos. Para $0<c<\log7/\log n$ están disponibles todos los primos del testigo y se completan los demás arbitrariamente. En el extremo y por encima se dispone como mucho de un subconjunto de los primos desde 11. El supremo no se alcanza. En los 580 tamaños de 1291 a 1870, con la exclusión del 13 de B-313, se deduce únicamente $7\le L(n)\le11$ de estos argumentos.

Recomprobé la cobertura de las 37 listas de B-306 y las 82 de [B-308](../../packets/testigos_once/alcance.md). A las últimas se puede añadir una clase del 7. Así se verifica $L(n)\ge7$ de 739 a 2477. El paso a través de 907 y 1871 utiliza testigos distintos. No repetí el cálculo de las exclusiones de B-313.

En 907–1000 se permite que el trío dependa de la elección. La prueba no exige una coincidencia de las seis clases ni determina si basta grado máximo tres en 1870. En el próximo ensayo de ese tamaño conviene comprobar en cada prefijo que para **cada** primo pendiente quede al menos un residuo que evite todos los sitios ya de grado tres. Si algún primo pierde todos sus residuos, se descarta ese prefijo. Una búsqueda fallida no da una exclusión general. Las dos preguntas asintóticas del #688 permanecen abiertas.

## 5. Procedencia y reproducción

La entrega de autor es `d1f46cb42376f3056ffabea4170f22d842abc771`. Base reservada `45dc4a44a93015c5421b7c63e16533f14ed92ca7`, copia `d11385560730a778877be3c02951ba267724cd6e` en `r20/lectura_puente316`, versiones 121/14/256 y sin remoto. Frente a la entrega solo se agregó un recibo al paquete. Cotejé los SHA-256 de las ocho fuentes de la tarjeta y las seis evidencias del relevo con el [catálogo](../../../docs/research/priority-state.json). En `main` local `880b630a9ba540fb63c2364c7487f5bf0020d9bc`, versiones 124/14/257, seguían idénticos la tarjeta, el relevo, la reserva y las fuentes de esta revisión.

Leí las instrucciones de la copia, el estado, el obstáculo, la tarjeta y sus fuentes, las pruebas citadas, los dictámenes de B-306, B-308 y B-313 y los programas del paquete. La consulta del diario, los intentos y los relevos ajenos fue parcial. La [nota del 27](../../prior_work/parciales-27.md) conserva los créditos del criterio de precios de David Balsa y Juan Beltran y del uso de tramos entre primos. Las ventanas y la ramificación tienen antecedentes locales en [B-307](../../packets/tabla_fija/informe.md) y [B-309](../../packets/ramas_cortas/informe.md). No consulté las webs externas ni los residuos privados de Ameztoy. No ejecuté búsquedas ni Lean. La reproducción de los generadores y los ensayos fallidos de búsqueda queda fuera de este dictamen.

El control propio no importa el programa del autor. En una comparación auxiliar en memoria de `precio` con `tarifa` coincidieron las 80 664 salidas individuales. De ellas 2111 corresponden a $p\ge m$, 36 509 a $p<m\le2p$ y 42 044 a $2p<m$. El modo completo del control contrasta por congruencias los grados y los primeros sitios de los prefijos en los extremos, además del recorrido de las fases y las progresiones.

**Pruebas de fallo.** El control propio rechaza 21 alteraciones por el motivo esperado, incluidas las siguientes.

* En el testigo de 1548, cambiar de 1 a 23 la clase del primo 1543 mantiene la cobertura. Los grados en 1 y 1544 bajan de tres y dos a dos y uno. El de 23 sube de cuatro a cinco y viola el tope.
* Retirar la primera ventana de 907 deja fases sin descarte. También se ensayan una fila repetida, una rama del 29 omitida y pesos positivos en sitios del prefijo o de la rama.
* En $(b,r,a,u,m)=(937,952,970,0,922)$ con residuo 3 del 29, la hoja tiene masa 12 417 413 frente a un coste de 12 417 408. Cambiar $w_5=7203$ a 7198 conserva todos los máximos y deja margen **cero**, insuficiente para excluir.

Usé Python 3.12.14, una CPU y un límite de espacio de direcciones de 2 GiB. Las dos ejecuciones positivas de cada modalidad devolvieron 0. En orden normal y con `-O`, respectivamente, los tiempos de CPU fueron 2,01 y 2,14 s para el control de autor, 3,13 y 3,16 s para el independiente ordinario y 21,24 y 20,92 s para el completo. Las pruebas adversarias devolvieron 10 en los dos modos. El programa de autor detectó el hueco en 1 al cambiar la clase del 7 en el primer testigo.

~~~sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 2097152
a=research/packets/puente_siete/verificar.py
d=research/reviews/lectura_puente316
for modo in "" -O
do
  for f in "$a" "$d/control.py"
  do
    (ulimit -t 7 && taskset -c 1 python3 $modo "$f")
    rc=0
    taskset -c 1 python3 $modo "$f" --self-test || rc=$?
    test "$rc" -eq 10
  done
  taskset -c 1 python3 $modo "$d/control.py" --completo
done
python3 tools/verification/packet_gate.py lint-verifier "$d/control.py" --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK B-316 131 testigos 964 tamaños 1338514 sitios 529 hojas 80664 máximos 13395 pares tamaño-fase ordinario
CONTROL_OK B-316 131 testigos 964 tamaños 1338514 sitios 529 hojas 80664 máximos 13395 pares tamaño-fase completo
VIOLATION: 21 alteraciones rechazadas por su causa
~~~

Pasaron el análisis estático sin avisos, el control público y el de espacios en blanco. Para los dos ficheros nuevos cotejé también `git diff --no-index --check` frente a `/dev/null`. Huellas SHA-256 de las principales fuentes y del control independiente, con rutas relativas a `research/`.

~~~text
e8aa0dc95734b0bb7d2c5007c7689079885bbc69769d021babc494f5a2c949c4  packets/puente_siete/informe.md
f007b532861c40cfa08bc126136c583e94ed7ab7eb31ab1cd14b034ca01d6442  packets/puente_siete/verificar.py
14f7e655db6eac72c9ae965495b02226d53384a800d7e473b42a3b3e0f8437ee  packets/puente_siete/testigos.json
d33b665c6cec8520f9a243d86d61ae1753c82d12fd289a2be5369053108d488d  packets/puente_siete/pesos.json.xz
d7b2f16e9fcdf18e06e6b989a5bd73a615899e67657a47ac170e261acead29f8  packets/puente_siete/buscar.cpp
6486599193623e03e66e973f2639c9832b2d13efc44e96096fa3e38cdb67e744  packets/puente_siete/pesos.cpp
662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4  packets/testigos_siete/testigos.json
dc9ac4806209e5f6d13478da0b17626040dfb940bd2c91340bfcd9bc6794db4d  packets/testigos_once/testigos.json
62de3c8ad64a744f1ad3b3c5691aff1e5d5c3b5b3507fb030f2df550a2e70979  packets/once_trece/informe.md
5b9f25db7ed0d0aae0d113fa67bee63352957e387e9ba79cd122589dc98341cb  packets/once_trece/datos.json.xz
92dfa1767f0df10bdc1e699b7d7ca1f3ba73fac06240dd81a97b04994f0ba0e8  reviews/lectura_tramos313/informe.md
6f4c0dbcc1b30d38a0200b36a9a7013bc18fb4e9da4fea93e1bdc67e2ed95ded  reviews/lectura_puente316/control.py
~~~
