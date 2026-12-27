# B-307 · Dictamen sobre la tabla hasta 598 y el prefijo central de 599

**Favorable para (1)–(4) del [informe de tabla_fija](../../packets/tabla_fija/informe.md).**
El control independiente confirma, con los extremos incluidos, que hay cobertura desde 5 para
$239\le n\le682$ y que es imposible desde 7 para $7\le n\le598$. Por tanto

$$
L(n)=5,\qquad \varepsilon_n=\frac{\log 5}{\log n}
\quad(239\le n\le598).
$$

Son 360 valores. Los 62 primeros coinciden con la tabla de Juan Beltran y los 298 restantes la prolongan. La mezcla de 599 impide proseguir **con los mismos tres primos fijados y solo precios**. Por sí sola deja abierta la cobertura entera desde 7 en ese tamaño. El anexo propone por separado dos tramos de valores exactos del supremo fraccionario.

**Autoría y alcance.** Revisión independiente de Codex, agente `lectura_tabla307`, lote 189, 27 de diciembre de 2026 UTC. El [expediente de autor](../../packets/tabla_fija/) es del orquestador de Codex, lote 184, identificado como `tabla_fija` en el relevo. Esta revisión comprende la prueba escrita completa, los tres archivos de datos completos, los cálculos y las dependencias señaladas abajo. Es una revisión por IA. No ejecuté Lean, ni participé en la búsqueda original ni actualicé el estado matemático.

## 1. Qué había que comprobar

Para cada entero $n$ y primo $q\le n$, se asigna a **cada** primo $p\in[q,n]$ exactamente un residuo, y debe quedar cubierto cada entero de $[1,n]$. El mayor $q$ factible, cuando existe, es $L(n)$. El primer ensayo fue reconstruir las coberturas en cada tamaño y recorrer **todas las tuplas** de las exclusiones. Una sola posición libre, una tupla sin ventana o una hoja con igualdad bastaba para objetar ese certificado. Para la barrera reconstruí una matriz final con los presupuestos completos. El criterio de parada era agotar los datos y contrastar las dos direcciones y los extremos, sin exigir optimalidad a los buscadores.

**Coberturas.** El [control](control.py) rehace la criba hasta 683 por tachado de múltiplos. En cada entrada de [coberturas.json](../../packets/tabla_fija/coberturas.json), si $N$ es el tamaño consignado y $P$ el mayor primo hasta $N$, volví a generar los primos para *cada* $n\in[P,N]$. Para cada residuo $a$ quité del conjunto pendiente la progresión que empieza en $a$ si $a>0$, y en $p$ si $a=0$. El resultado fue vacío en los 444 tamaños, con 204 462 posiciones en total. Los 72 intervalos forman una partición. En particular, el testigo de 306 da los tamaños 293 a 306 y el de 598 da 593 a 598. La justificación es que no hay primos en $(P,N]$. Al bajar de 239 a 238 y quitar el último primo del testigo de 240 queda libre el 128. No se puede extender ese argumento cruzando un primo.

**Supremo.** Para $239\le n\le598$ y $0<c<\log_n 5$, todos los primos de $[5,n]$ están en $(n^c,n]$. Se completa la asignación en los demás de forma arbitraria. Si $c\ge\log_n 5$, incluso en la igualdad, los primos disponibles forman un subconjunto de los de $[7,n]$. Una cobertura se extendería a estos últimos añadiendo clases. La exclusión siguiente prueba que los exponentes positivos factibles forman exactamente $(0,\log_n 5)$. El extremo derecho no se alcanza. Para $n<7$ el corte 7 no proporciona ningún primo. Si existe un primer tamaño que admite el 7, B-307 da como mínimo 599.

## 2. Reconstrucción de las exclusiones

Fijé en cada [bloque](../../packets/tabla_fija/exclusiones.json) $7\le m\le b\le r\le598$. Comprobé que $P$ es la lista consecutiva de primos de 7 a $k=\max P\le b$, y tomé $Q$ igual a **todos** los primos de $(k,r]$. Para una hoja $(a,w)$ comprobé los $m$ enteros no negativos y los ceros sobre $x\equiv a\pmod p$ para cada $p\in P$. Calculé

$$
M_p(w)=\max_{c\bmod p}\sum_{x\in[1,m],\ x\equiv c\bmod p} w_x,
\qquad
\Delta=\sum_{x=1}^m w_x-\sum_{p\in Q}M_p(w).
$$

Para cada $p$ escribí $w$ en filas de longitud $p$ y completé con ceros la última. Las columnas representan las clases $1,2,\ldots,p-1,0$. Si $m<p$, basta la única fila porque las columnas que faltan valen cero. Es una forma de calcular los máximos independiente de la acumulación por resto del verificador original. Una cobertura de la ventana cobraría todos los pesos positivos al menos una vez en $Q$. Cobrar dos veces un sitio de peso no negativo solo aumenta la cuenta. Se necesita $\Delta>0$ para la contradicción.

**Orden de elección.** Para cualquier $n\in[b,r]$ y cualquier elección inicial $(c_p)_{p\in P}$, busqué una misma aplicación $T(x)=s x+d$ para todos los primos, con $0\le h\le b-m$ y

$$
(s,d)=(1,h)\quad\text{o}\quad(-1,h+m+1).
$$

Ambas llevan $[1,m]$ a $[h+1,h+m]\subseteq[1,b]$. Se exigió que $(s(c_p-d)\bmod p)_{p\in P}$ fuese la tupla de una hoja comprobada. Es la preimagen correcta porque $s^2=1$. Enumeré el producto cartesiano de las clases, sin usar el teorema chino en el control. Al usar el teorema chino se obtienen precisamente $a+h$ y $h+m+1-a$ módulo $\prod_{p\in P}p$, como en (3). Para cada primo restante la preimagen sigue siendo una sola clase. Se pueden añadir los primos de $(n,r]$ en la ventana aun si superan $m$. Por tanto la misma prueba excluye **todas** las elecciones de la cola en todos los tamaños del bloque. En particular, entre 293 y 358 se cruza más de un primo.

| Cuenta independiente | Valor |
|---|---:|
| Bloques y hojas | 28 y 680 |
| Tuplas por bloques, sumadas sin repetir dentro de cada bloque | 9 632 |
| Tuplas que necesitan el reflejo entre las ventanas de esos datos | 4 749 |
| Pesos, mínimo y máximo | 372 661, 0 y 2048 |
| Máximos por primo y hoja | 65 561 |
| Sumas de pesos y de máximos en las escalas originales | 9 006 737 y 8 998 986 |
| Margen mínimo de las 680 desigualdades | 1 |

La resta total, 7751, es solo una comprobación. Verifiqué la positividad **en cada hoja** y el mínimo de cada una de las 28 filas impresas del §4. La unión da 592 tamaños, con multiplicidad dos exactamente en 293 a 310. En el bloque $[293,358]$, $a=0$ y $m=290$ dan $4493-4475=18$. Al reflejar se obtienen los residuos $4,5,6,0$, que completan los directos $0,1,2,3$.

**Ensayos que discriminan.** En $[449,462]$ se usan $m=437$, $P=(7,11)$ y las anclas $71,7,20$. Al retirar la de 20 siguen apareciendo por separado las siete y las once clases, pero solo 51 de las 77 parejas. Por ejemplo, falta $(6,9)$. El control lo rechaza. También rechaza la igualdad positiva obtenida con $b=r=11$, $m=8$, $P=(7)$, $a=6$ y todo el peso en $x=1$. Las ventanas alcanzan las siete clases pero el 11 cobra el peso completo. Rebajar de 11 a 10 el inicio del segundo bloque del archivo pierde una tupla al acortar el intervalo de traslaciones.

## 3. La barrera de 599

En [barrera.json](../../packets/tabla_fija/barrera.json) fijé en 7, 11 y 13 las clases de 300. Quedan 430 sitios $U$ y 103 primos de 17 a 599. Reconstruí una matriz no negativa de masas por primo y residuo con denominador $D=100000$, incluidas las tres clases fijas con masa $D$. Los 463 términos dados gastan 7 999 765 unidades de la cola. A partir de las cargas iniciales $z_x$ comprobé

$$
\sum_{x\in U}(D-z_x)_+=2\,296\,780,
\qquad
\sum_p B_p=2\,300\,235,
\qquad
2\,300\,235-2\,296\,780=8\cdot430+15,
$$

con $B_p\ge0$ la reserva por primo de la cola. Para cada $x\in U$ asigné el déficit inicial más ocho desde los primos con reserva, siempre al residuo $x\bmod p$. Aunque se sirva a varios sitios por la misma clase, la masa se descuenta una sola vez. Las 15 unidades finales se colocaron en residuos cero de los primos con saldo. Recalculé desde la matriz final la suma exacta $D$ por primo y la carga de cada uno de los 599 sitios. El mínimo en $U$ es $100008$. Los demás ya tienen un acierto fijo.

Para cualquier $w\ge0$ real nulo fuera de $U$, si $y_{p,c}$ es la masa de la cola dividida por $D$, se obtiene

$$
\sum_{\substack{17\le p\le599\\p\text{ primo}}} M_p(w)
\ \ge\ \sum_{p,c} y_{p,c}\sum_{x\equiv c\bmod p}w_x
\ \ge\ \frac{12501}{12500}\sum_{x\in U}w_x.
$$

La primera desigualdad compara un máximo y una media convexa para cada primo. La segunda usa el recálculo de las cargas. Se conserva al poner precio cero fuera de cualquier ventana y transportar las clases por $T$. Un certificado de (2) no puede alcanzar esa elección, aunque se admita una lista arbitraria de ventanas y precios. En sentido contrario, cuando una hoja de un tamaño anterior fija menos de tres primos, fijar los siguientes hasta 13 solo puede facilitar la exclusión. Al poner a cero los pesos de las clases recién fijadas se pierde a lo sumo la suma de sus antiguos máximos, que desaparecen del coste. Los otros máximos no aumentan. Para $13\le n\le598$ se excluyen así también las colas fraccionarias tras fijar simultáneamente una clase entera en cada uno de los primos 7, 11 y 13, cualesquiera que sean esas tres clases.

Hay un fallo concreto al intentar alargar sin cambios el último bloque. Con $m=590$, $a=297$ y $h=3$ la ventana directa corresponde al centro 300. La hoja da $36779-36746=33$. Al incluir el nuevo primo 599 su máximo es 128 y el margen pasa a $-95$. Esta cuenta sola descartaría una hoja particular. La matriz descarta todo precio estricto para el prefijo central. Sigue siendo necesario incorporar integridad adicional, por ejemplo comprobar por separado las 17 elecciones siguientes en una rama que sobreviva.

## 4. Procedencia y límites de la revisión

* Leí las instrucciones, el estado, el obstáculo, las entradas finales del diario, la ficha, el relevo y las dos fuentes de B-307. En la [nota previa](../../prior_work/parciales-27.md) cotejé los ocho SHA-256 de los HTML locales y leí las extracciones de la ficha, el informe y las seis contribuciones de Erdős Problem a Day. El [informe del sitio](https://erdosproblemaday.com/report/688) §2 y [Moreno Ruiz](https://erdosproblemaday.com/submission/vjsrpz) explican el supremo y el cambio de corte. [Balsa](https://erdosproblemaday.com/submission/5g2wo9), [Beltran](https://erdosproblemaday.com/submission/33p8j8) y [Martini](https://erdosproblemaday.com/submission/dxv5z2) son antecedentes del criterio de pesos o de su uso. El estado de teorth se toma de la instantánea citada en la nota. No repetí una consulta remota ni la revisión de los antecedentes asintóticos.
* Con las copias disponibles de los [datos de Beltran](https://github.com/Mandrilsquad1441/erdos-resultados/tree/a9e07e6/erdos688/datos) comprobé aparte las 63 coberturas y los 11 certificados desde 7. Ocho son hojas en la raíz y tres ramifican en 7 con cuatro hojas cada uno. En estos últimos comprobé las clases de cada rama junto con su reflejo $n+1-a$ y los ceros fuera de los sitios libres. En los 20 cálculos el precio es estricto. Para los [datos de Martini](https://github.com/rolottr/erdos-688-covering-records/tree/9b88516/data) comprobé los diez testigos y sus intervalos entre primos, con 24 tamaños de corte 7, y los once certificados sin ramas de 241 a 251. Estos controles auxiliares fueron locales y están separados del control reproducible del paquete. No revisé los dos árboles de Beltran desde 5, las búsquedas anteriores ni las fuentes privadas de [Ameztoy](https://erdosproblemaday.com/submission/0wue9a).
* En 240 y 250 se reutilizan, con crédito explícito, los centros de Beltran 140 y 120 hasta el 41. La coincidencia final es mayor. Son iguales 42 de 50 residuos en 240 y 43 de 51 en 250. En ambos casos las ocho diferencias permutan los mismos puntos de clases de un solo sitio. Conviene atribuir esos dos testigos como variantes de las coberturas de Beltran. Esto es compatible con haber buscado el resto de nuevo. El primer testigo que abarca 301 es el de 306 y no usa esas dos entradas. Ninguna afirmación de (1)–(4) requiere aceptar como premisa una cobertura, exclusión o dictamen externo.
* Leí los ocho archivos de búsqueda. No repetí la generación ni certifico la historia de ejecución o la convergencia. Una precisión al §4 es que [dual.cpp](../../packets/tabla_fija/busqueda/dual.cpp#L36) conserva las clases con al menos dos sitios libres y agrega el candidato 1. Para pesos en $[0,1]$ esto deja intacto el máximo con 1, pero al suavizar hay que entender el vector **reducido**. Duplicar el candidato 1 cambiaría el valor suavizado de $1-\mu/2$ a $1-\mu/4$ en el ejemplo de uno frente a dos candidatos iguales. La precisión no afecta a las 680 verificaciones enteras.
* Ejecuté [experiment.py](../../../experiment.py) en 43. Dio cero huecos con el 3 y capacidad 41 sin él. Su corte es estricto. Ninguna parte de esta revisión usa hipótesis sobre una familia típica de asignaciones. Los intervalos son finitos y no modifican la cota asintótica $1/e$ ni resuelven las partes I y II.

## 5. Identificación y reproducción

Copia `d57def9b1f65ecc23744057ce116900163f399ef`, base de la reserva `77f7265d375ac4a18884a6ab01a2276eb52ab226`. Estado 115, prioridad 14 y catálogo 241. No hay remoto configurado. Cotejé los 13 archivos de evidencia y las dos fuentes de la ficha contra el relevo `64e6ab2f6365e7a36cf6cb5be49ccbb9d60b4515`. El avance paralelo de `main` hasta `b5d7b5bdd3a9b80f13997b4107eedde3f07a1f1b` (115/14/244) no cambia esas entradas.

Huellas SHA-256. Los ficheros sin ruta salvo `control.py` pertenecen al paquete `tabla_fija`.

~~~text
1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c  informe.md
b20d2d57decf70cfdc2515f15876572085f285ba486eea7f2884a6ba1371c88f  verificar.py
0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742  coberturas.json
3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66  exclusiones.json
f00a83f98c716ed3275d6085a73cdddacaf209655d9f150ef0ac703a0445765a  barrera.json
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
a3cefa26768216a0554663e31f1c813bc49c265046040c7c59ef41ed0f6e14e5  control.py
~~~

El SHA-256 de la concatenación de las coberturas de Beltran y sus once certificados desde 7 descomprimidos en orden creciente es `660717cd960a6b2f547168839d6579adbc0dd0958142068f29d67138c112b4d0`. Para Martini, coberturas seguidas por certificados de raíz, es `c4216c668d8363acc8a348a3f29b636576c9fc2445002bc1c5eff8dca36e05c2`. Se concatenaron los bytes de las copias locales sin separadores adicionales.

Desde la raíz, con Python 3.12.14 y biblioteca estándar, ejecuté las siguientes comprobaciones. El control propio carga los datos y el informe por huella y no importa código de búsqueda ni del verificador.

~~~sh
python3 research/reviews/lectura_tabla307/control.py
python3 -O research/reviews/lectura_tabla307/control.py
python3 research/reviews/lectura_tabla307/control.py --self-test
python3 -O research/reviews/lectura_tabla307/control.py --self-test
python3 tools/verification/packet_gate.py lint-verifier research/reviews/lectura_tabla307/control.py --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

En la repetición final las cuatro ejecuciones duraron entre 1,879 y 2,004 segundos cada una. En ambos modos la prueba positiva salió con código 0 y la negativa con 10. El análisis estático del control no dio errores ni avisos. Pasaron el control de espacios, también con `--no-index` sobre los dos ficheros nuevos, y el de archivos públicos.

~~~text
CONTROL_OK 444 592 360 solo_reflejo 4749 carga_libre_minima 100008
VIOLATION: 15 alteraciones rechazadas por la causa prevista
~~~

Los 15 ensayos alteran datos ya leídos. Se exige el motivo previsto de rechazo. Incluyen residuos inválidos o booleanos, un primo perdido, un sitio descubierto, prefijo incompleto, ausencia conjunta de ramas, igualdad en los precios, peso negativo o cobrado por el prefijo, inclusión de 599 y fallos de la mezcla. El verificador original se reprodujo además con `--detalle`, con `-O` y con sus dos pruebas negativas del §6. Coincidieron las 28 filas, los totales y los códigos 0 y 10.

## Anexo del revisor · Precios sin fijar clases

Este cálculo adicional es independiente del dictamen sobre (1)–(4). Sea $F_n$ el mismo supremo que $\varepsilon_n$ permitiendo repartir una unidad de cada primo entre sus clases, con carga mínima uno en cada sitio. Obtengo

$$
F_n=\log_n 5\quad(239\le n\le280),\qquad
F_n=\log_n 7\quad(347\le n\le682).
$$

En particular, en los 252 tamaños de 347 a 598 la diferencia de exponentes es exactamente $\log_n(7/5)$. El valor fraccionario de 599 no precisa decidir la cobertura entera.

Para la cota superior usé el perfil aproximadamente lineal con meseta que se aprecia al simetrizar los precios de Beltran en 277. La siguiente fórmula entera y los siete márgenes se comprueban sin archivos externos. Para cada bloque $[b,r]$ di a $1\le x\le b$ el precio

$$
w_x=\left\lfloor\frac{b+1}{25}\right\rfloor+
\min\!\left(x,b+1-x,\left\lfloor\frac{b+1}{3}\right\rfloor\right).
$$

Para $n\in[b,r]$ se prolonga por cero hasta $n$. Se incluyen en el coste hasta los primos de $(n,r]$. La prueba es la comparación de §3 entre máximos y medias con todos los primos libres. Si la suma de máximos es estrictamente menor que el precio total, queda excluida toda cobertura fraccionaria desde $q$.

| $q$ | $b$ | $r$ | Precio total | Suma de máximos | Margen |
|---:|---:|---:|---:|---:|---:|
| 7 | 239 | 268 | 14951 | 14909 | 42 |
| 7 | 269 | 276 | 18890 | 18830 | 60 |
| 7 | 277 | 280 | 20159 | 20149 | 10 |
| 11 | 239 | 418 | 14951 | 14902 | 49 |
| 11 | 419 | 576 | 45904 | 45839 | 65 |
| 11 | 577 | 658 | 87383 | 87229 | 154 |
| 11 | 659 | 682 | 113934 | 113507 | 427 |

Para la cota inferior, en el primer tramo sirven las coberturas enteras desde 5. Desde 347 basta repartir $1/p$ en cada clase de cada primo $p\in[7,n]$. Cada sitio recibe al menos

$$
10^{-6}\sum_{\substack{7\le p\le347\\p\text{ primo}}}\left\lfloor\frac{10^6}{p}\right\rfloor
=1{,}001186>1 .
$$

Se aplica el argumento de extremo estricto del §1 al siguiente primo excluido. En $281\le n\le346$ el anexo solo establece $\log_n5\le F_n\le\log_n7$. Las ramas enteras en el 7 no descartan poder repartir ese mismo primo. El siguiente ensayo para ese hueco es construir mezclas sin fijar el 7 en los finales de tramo entre primos y contrastarlas con precios sin prefijo al comienzo de cada tramo.
