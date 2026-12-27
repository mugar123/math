# B-308 · Revisión de las coberturas desde 11 y del descuento por filas

**Dictamen favorable a los resultados finitos de los §§1–4 del [informe de testigos_once](../../packets/testigos_once/informe.md).** Para cada entero $n\ge2$ y primo $q\le n$, se permite exactamente una clase por primo de $[q,n]$ y se exige cubrir todos los enteros de $[1,n]$. Sea $L(n)$ el mayor $q$ factible cuando existe y $N_{11}$ el menor tamaño factible para $q=11$. Esta entrega por sí sola demuestra

$$
1223\le N_{11}\le1871,\qquad
L(n)=11\quad(1871\le n\le2236),\qquad
11\le L(n)\le13\quad(2237\le n\le2477).
$$

Revisión de cálculo y prueba escrita por OpenAI Codex, agente `lectura_once308`, lote 197, 27 de diciembre de 2026 UTC. Autor de B-308, `testigos_once`, lote 185. Partí de la posibilidad de que al cambiar de tamaño se perdiera un primo, que un cruce se descontara dos veces o que un margen se anulara en el extremo. El criterio de cierre fue comprobar los 607 tamaños, cada tramo de exclusión y los dos límites de reutilización de la prueba, en 1867 y en 1223.

## 1. Los 82 testigos y el supremo

El [control independiente](control.py) toma como único dato del autor [testigos.json](../../packets/testigos_once/testigos.json). Generé los primos por criba y formé los tramos directamente desde los primos iniciales $b$, con final $\min(b'-1,2477)$ para el primo siguiente $b'$. En cada tamaño del tramo comprobé la lista de primos de $[11,n]$. Los 26 445 residuos de las 82 listas cumplen $0\le a_p<p$, con campos y longitudes exactos. El corte estricto de [experiment.py](../../../experiment.py) corresponde a `cutoff=10`.

Numerando los bits desde cero, cada clase ocupa las posiciones $i,i+p,\ldots,i+(k-1)p$, donde $i=(a_p-1)\bmod p$ y $k$ se fija por el último sitio admisible. La máscara es $2^i(2^{kp}-1)/(2^p-1)$. Al incorporarla a los conjuntos de grado al menos $j$, tomo la unión en cada nivel y paso su intersección anterior con la máscara al nivel siguiente. Así un sitio sube exactamente un nivel. Tras limitar al intervalo $[1,n]$, si $d_j$ es el número de sitios de grado al menos $j$, los huecos son $n-d_1$, el exceso $W=\sum_{j\ge2}d_j$ y los cruces sin ordenar $J=\sum_{j\ge2}(j-1)d_j$.

En cada uno de los 607 tamaños obtuve $d_1=n$. Sumando sobre esos tamaños, hay 1 319 618 sitios, 1 520 398 incidencias, 200 780 unidades de exceso y 1 148 076 cruces. Coinciden las cuatro filas del §1 del autor. En 1871 y 1872 hay 282 primos, $W=257$, $J=1255$ y máximo 46. En 1871 hay 1666 sitios de grado uno, 196 de grado dos, ocho de grado tres y uno de grado 46. El sitio 906 por sí solo aporta 1035 cruces y 45 unidades de exceso. En 1873 las tres últimas cifras del perfil son $(261,1356,48)$ y en 2477 son $(414,2207,61)$.

Como control de la numeración del buscador, comprobé por congruencias que las ocho listas especiales contienen, hasta el primo 211, el centro del programa más uno. Para los finales 1872, 1876, 1878, 1888, 1900, 1906, 1912 y 1972 son respectivamente 906, 906, 932, 918, 929, 927, 922 y 967. En las otras 74 listas comprobé la existencia de un centro común hasta el 199. Estos controles auxiliares de la salida no requieren reproducir los votos, el ajuste de precios ni las semillas.

**Extremos.** El primer testigo sirve en 1871 porque el siguiente primo es 1873. Si se aplica en 1870 quitando el 1871, queda exactamente el hueco 1217. Esto invalida esa restricción de la lista, sin excluir otra elección en 1870. La regla de tramos es la del lema 2 de [Beltran](https://erdosproblemaday.com/submission/33p8j8).

Cuando existe $L(n)$ y $n>1$, los exponentes admisibles del #688 son exactamente

$$
0<c<\frac{\log L(n)}{\log n}.
$$

En ese intervalo se pueden completar las clases de los primos adicionales. Desde el extremo derecho inclusive, $n^c<p$ solo permite primos estrictamente mayores que $L(n)$. Si cubrieran, se podrían añadir las clases omitidas hasta el siguiente primo tras $L(n)$, contradiciendo la maximalidad. La lista vacía tampoco cubre. Por tanto el extremo es $\varepsilon_n$ y no se alcanza. En los 366 tamaños exactos vale $\log 11/\log n$. En particular comprobé $1871^{31826}<11^{100000}<1871^{31827}$, luego $0{,}31826<\varepsilon_{1871}<0{,}31827$.

## 2. Qué descarta la prueba de parejas

En cada ventana trasladé al sitio $x$ la condición $x+j\equiv a_p\bmod p$ para los primos de $[11,933]$ del testigo de 1872. El conjunto libre $F$ consta de los 127 primos de $(933,1867]$. Ninguna de sus clases alcanza tres sitios en $[1,1867]$. Si $U$ son los huecos del prefijo, asignar una vez cada hueco a algún primo libre exige al menos $m=|U|-|F|$ primos con dos sitios. Tomando exactamente $m$ de esas parejas, cada diferencia es al menos su primo. Por disjunción, la suma no supera la diferencia $A$ entre los $m$ sitios mayores y los $m$ menores de $U$. Ha de ser al menos la suma $B$ de los $m$ primos menores de $F$.

| Traslación $j$ | Huecos | $m$ | $A$ | $B$ | $S=A-B$ |
|---|---:|---:|---:|---:|---:|
| 0, 1, 2 | 205 | 78 | 93 764 | 94 096 | −332 |
| 3, 4, 5 | 206 | 79 | 95 008 | 95 585 | −577 |

Así, **ninguno de esos seis prefijos se puede completar**. El resultado permite cambiar libremente todas las clases altas. El ensayo siguiente tendría que variar también alguna clase baja si parte de estas ventanas.

Para los parámetros auxiliares $a\le b$ y $L$ del §2, la cota de puntuación sale de acotar las tres sumas extremas mediante $x\le b+(x-b)_+$, $x\ge a-(a-x)_+$ y $p\ge L-(L-p)_+$. Al retirar un primo $p\le L$ y los sitios nuevos $A'$ se tiene $m'=m+1-|A'|$. La contribución constante varía en $(b-a-L)(1-|A'|)-(L-p)$ y se pierden los dos excesos de cada sitio retirado. Es la expresión indicada en el informe. Para el argumento necesario se usa $0<m\le |F|$ y capacidad de dos por primo.

**Contraejemplo si se permiten ternas.** En 1871, fijando el primer testigo solo hasta 863, quedan 227 huecos y 136 primos desde 877. Sale $m=91$ y $S=108793-108805=-12$. Sin embargo el mismo testigo completa la cobertura. Asignando cada hueco al menor primo libre que lo cubre, hay cinco ternas, 81 parejas y 50 aciertos simples. Por ejemplo, al 877 le corresponden 27, 904 y 1781. Esto explica por qué la puntuación durante la búsqueda no sirve para excluir asignaciones generales.

## 3. Descuento en cada fila y extremos de los tramos

Para $q\le b\le n$ con $b$ primo, usé exactamente $h=\lfloor b/3\rfloor$, $d=\lfloor b/16\rfloor$ y $w_x=d+\min(x,b+1-x,h)$ en $[1,b]$. Las capas de la parte variable tienen longitudes $b+2-2j$ para $1\le j\le h$, luego $T=bd+h(b+1-h)$ y $M=\max w_x=d+h$.

Cada sitio cubierto se asigna al menor primo que lo cubre. Para $q\le p\le b$, la contribución de $p$ solo puede usar su fila $x=r+ip$, $1\le r\le p$, fuera de la unión de las clases anteriores. Para un primo anterior $t$, la condición borrada es $i\equiv(a_t-r)p^{-1}\pmod t$. Tomar únicamente los primeros $s$ anteriores disponibles y maximizar por separado en cada fila sobre sus clases de índices solo aumenta la cota. Se obtiene el $C_p$ del autor. Cada uno de los $e=\pi(n)-\pi(b)$ primos restantes cubre a lo sumo un sitio del intervalo recortado. El peso de sus huecos es a lo sumo $MH$ si $H$ cuenta los huecos de todo $[1,n]$. Por tanto

$$
MH\ge\Delta-eM,\qquad \Delta=T-\sum_{q\le p\le b}C_p.
$$

La suma es sobre primos. Hace falta desigualdad estricta para concluir. En $b=q=11$ se tiene $\Delta=24$ y $M=3$. El octavo primo nuevo, 41, anula el margen y exige una prueba nueva. El control carga los primos adicionales de uno en uno.

**El descuento necesita la unión.** En $b=1109$, $p=17$, el máximo que saldría restando por separado las pérdidas mínimas del 11 y el 13 sería 17 225. En la fila $x=4+17i$ los índices $i\equiv5\bmod11$ e $i\equiv12\bmod13$ se encuentran en $i=38$, sitio 650 de peso 438. El peso restante es $20636-1876-1548+438=17650$, que coincide con $C_{17}$. El descuento separado daría una cota falsa.

**Cálculo.** Para $v=b\bmod p$ la longitud de fila es constante en cada uno de los intervalos no vacíos $[1,v]$ y $[v+1,p]$. Para cada patrón de borrado fijo, el peso restante es afín entre los quiebres $r\equiv h,b+1-h\bmod p$. Su máximo se obtiene en los extremos o quiebres. Se puede maximizar después sobre los patrones. La reflexión $x\mapsto b+1-x$ permuta esos candidatos, invierte el orden de los índices y lleva cada clase borrada a otra clase. En el control corto representé cada fila como cifras en base $2^{18}$. Cada máscara elimina las cifras de una clase de índices y mantiene las demás. La suma inicial se comprueba menor que $2^{18}-1$ antes de enmascarar, así que el resto módulo $2^{18}-1$ da el peso exacto tras cada borrado. Se descartan los estados que ya no pueden superar un máximo alcanzado. Si se puede borrar peso cero, esa elección domina todas las demás por inclusión de los sitios de peso positivo. En `mejorar` del autor el análogo es mantener la mejora positiva sobre una marca. Si ya hay mejora $u$, la rama siguiente solo añade la parte que supere la marca más $u$.

Con los cambios de $s$ del §3 del autor comprobé las exclusiones desde $q$ hasta 1222, 2236 y 2477 para $q=11,13,17$ respectivamente, incluido el refuerzo del §4 para $q=11$. En una segunda pasada auxiliar recorrí **todos** los primeros sitios de fila, sin usar la reducción por quiebres ni la reflexión. Coincidieron con el verificador de autor los 8579 valores de $C_p$ en 50 bases, incluida la prueba de frontera en 1223. Se recorrieron 6 175 963 primeros sitios.

* En el corte 13 reproduje los siete pares finales $(b,\Delta)$, desde $(2111,4265)$ hasta $(2221,149)$. No hay primos en $(2221,2236]$. Con el 2237 el margen de esa última prueba pasa de 149 a $149-878=-729$.
* Para el 17, en 2417 quedan $\Delta=68285$ y $M=956$. Hasta 2477 entran ocho primos, dejando 60 637 unidades positivas.
* Si se excluye un corte se excluye cualquier corte mayor, pues las clases adicionales se podrían completar. Junto con las coberturas del §1, esto da las igualdades y cotas iniciales. Para $n<11$ el corte 11 carece de primos.

## 4. Las cuatro exclusiones finales del 11

En 1103 el margen 48 permite llegar a 1108. Después fijé un prefijo de tres o cuatro clases de los primos consecutivos desde 11. Sea $z$ el peso que queda tras poner a cero **la unión** del prefijo. Para cada primo posterior $p\le b$ tomé $D_p=C_p$ salvo que $8p\le b$, caso en el que tomé el mínimo de $C_p$ y la mayor suma de $z$ en una clase módulo $p$. Ambas cotas corresponden a la misma parte asignada a $p$. Si $t$ es el último primo del prefijo, el margen es

$$
R=\sum_x z_x-\sum_{t<p\le b}D_p-eM.
$$

Pasar de tres a cuatro clases exige recalcularlo desde el nuevo $z$, sin arrastrar ahorros. Esta es también la razón de pasar `base[x]` a la siguiente rama en `fijar_clases`. El máximo provisional para una clase nueva ya es suficiente cuando alcanza $C_p$ o la mayor masa restante antes de borrar, ya que el borrado solo disminuye los pesos. Los ahorros pendientes son no negativos, por lo que parar con $R>0$ es válido.

Mi control recorre las parejas iniciales por su centro módulo 143 en índices desde cero, identificando $c$ con $(b-1-c)\bmod143$. La reflexión permuta también las clases de 17 y 19. Para restar cada intersección se tabula el índice común recorriendo un período completo de longitud $tp$ y se suma en esa progresión. El control recupera tanto el recuento completo de ternas con $R\le0$ como el de autor, que usa reflexión solo en el 11. En la segunda cifra se cuentan ambas parejas reflejadas si su residuo del 11 coincide y sus residuos del 13 difieren.

| $b$ | Último $n$ | $\Delta$ | $e$ | Ahorro exigido | Ternas completas / reducidas | Mínimo $R$ con cuatro clases | Prefijo que lo alcanza |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1109 | 1162 | −184 | 5 | 2375 | 257 / 140 | 80 | $(4,4,15,6)$ |
| 1163 | 1192 | −1329 | 3 | 2707 | 273 / 149 | 285 | $(3,6,1,3)$ |
| 1193 | 1212 | −2383 | 1 | 2855 | 269 / 147 | 349 | $(0,2,0,10)$ |
| 1213 | 1222 | −2828 | 1 | 3308 | 297 / 162 | 58 | $(1,4,16,1)$ |

Las ternas supervivientes representan $19(257+273+269+297)=20824$ extensiones al 19. Todas tienen margen positivo. Los mínimos de la tabla proceden de una comprobación auxiliar sin poda, tomando en cada bloque las $11\cdot13\cdot17\cdot19=46189$ cuádruplas, incluidas las de ternas ya descartadas. En cada una sumé los pesos directamente en todas las clases de cada primo posterior con $8p\le b$. El control corto acredita la positividad de las hojas necesarias y verifica directamente los cuatro ejemplos de la tabla, sin recalcular la minimalidad. Cada ejemplo tiene margen de terna no positivo y margen de cuádrupla menor que $M$, de modo que no autoriza a cargar otro primo nuevo.

En 1223 el margen inicial es $-3502$. Con los residuos $(6,10,12)$ pasa a $-1923$ y al añadir el residuo 5 del 19 queda en $-91$. Esta rama impide prolongar esa prueba. Ni ese dato ni los intentos fallidos en 1867 deciden la existencia de una cobertura.

## 5. Alcance, fuentes y reproducción

El testigo en 1871 baja en 606 el tamaño 2477 del [dictamen sobre la contribución de Iban Ameztoy](https://erdosproblemaday.com/submission/0wue9a) para el corte 11. El dictamen dejaba abierta la minimalidad. Leí la copia local del dictamen público del 27 de diciembre, el §2 del [informe de julio](https://erdosproblemaday.com/report/688) y los lemas de [Juan Beltran](https://erdosproblemaday.com/submission/33p8j8) sobre tramos y certificados, con el antecedente de David Balsa. Para [teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml#L13053-L13066) usé la [instantánea local](../../prior_work/parciales-27.md). El [informe B-306](../../packets/testigos_siete/informe.md) de `testigos_siete` contiene el descuento con un primo. Ninguna prueba externa de cobertura se presupone aquí.

Leí las instrucciones de la ronda, el estado, el obstáculo, las entradas finales del diario y de los intentos, la ficha, el relevo y las cuatro fuentes entregadas. Cotejé el método del [buscador](../../packets/testigos_once/buscar.cpp) y ejecuté el [verificador](../../packets/testigos_once/verificar.py). No repetí la búsqueda, los 200 remates de 1867 ni la compilación instrumentada. No dispuse de los residuos privados de Ameztoy ni comprobé el prototipo externo `para_once.cpp`. No revisé otras propuestas de prolongación, ni ejecuté Lean, ni atribuyo prioridad mundial. La prueba finita no cambia la cota general $1/e$ ni resuelve las partes I y II. Un siguiente paso para la cota inferior de $N_{11}$ sería comprobar si exigir también una clase común del 23 cierra las ramas que sobreviven en 1223.

Base de reserva `1e1ec01e85d5653542dda9aae3cabea752d4bfb8`, copia `3edcf74f513d1072123ca424b5bffd4ec72ec4c7`, estado 117, prioridad 14 y catálogo 247. Sin remoto configurado. Las cuatro fuentes de la entrega `4a3ed166c240f0ac5365d44bc6d13e8632b5baac` no cambiaron en la copia. Tampoco cambiaron esas fuentes, las de la ficha ni el informe de B-306 al cotejar `main` en `b636fdb6d188fcf1fe118f0cb880b6c8b46f4f28` (119/14/250).

Estos controles se ejecutaron desde la raíz de la copia con Python 3.12.14 y la biblioteca estándar.

~~~sh
set -eu
f=research/reviews/lectura_once308/control.py
p=research/packets/testigos_once
for s in "$f" "$p/verificar.py"; do
  for modo in '' -O; do
    python3 -B $modo "$s"
    rc=0
    python3 -B $modo "$s" --self-test || rc=$?
    test "$rc" -eq 10
  done
done
python3 -B tools/verification/packet_gate.py lint-verifier "$f" --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir "$p" --strict-warnings
python3 -B experiment.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El control independiente tardó 3,55 s en el modo ordinario y 5,29 s con `-O`. En ambos modos obtuve las mismas salidas de éxito y fallo, con códigos 0 y 10 respectivamente.

~~~text
CONTROL_OK B-308 listas=82 tamaños=607 L=11 en 1871..2236 N11=1223..1871 ventanas=6 extensiones=20824
VIOLATION: n=2477, hueco en 2476
~~~

La mutación sustituye el residuo 2476 del primo 2477 por cero. En los dos modos ensayé además, sobre copias en memoria, errores de corte y extremo, un tamaño en coma flotante, un campo extra, una lista o un resto ausentes, representantes negativos, booleanos o iguales al primo, una clave duplicada y cambios en las clases del 11 y el 1871. Se rechazaron por las causas esperadas. El verificador de autor reprodujo la huella de salida `2cc9013f6f839d56d0b6e5f71cdb4c0c82e4dc74e776cb4360338c86a239c496` y su mutación detectó el hueco 1217. El ensayo de 43 dio cero huecos, exceso 7 y capacidad 41 al retirar el 3. Pasaron los controles estáticos sin avisos, el de archivos públicos y la comprobación de espacios en blanco.

Huellas SHA-256 de los archivos examinados y del control independiente. Los nombres sin directorio dentro del paquete corresponden a `research/packets/testigos_once/`. Los tres archivos `ad_*.txt` son las copias públicas locales.

~~~text
79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648  informe.md
dc9ac4806209e5f6d13478da0b17626040dfb940bd2c91340bfcd9bc6794db4d  testigos.json
7b4ca0d7fba61d6a8e842b5f8c89ae1da4a7b459f087a53eb014d4c53734ea19  verificar.py
897bff3cc69107fcea82f41e1e6f4dc0c55e89e0fae524877d4ee9b33b6daba9  buscar.cpp
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
1e56b05f8e5fcb01e8c52c48b8a42e0351e3f7b28863422bc5503413392ce46b  research/packets/testigos_siete/informe.md
c84c42c5e913ac133b13bb3c0bacf48bee3ca6ea89f18b40f16566abd60546da  ad_0wue9a.txt
27da858b608cabad572cd0050ad9844148ad30a519e0d6f582beb8969787b998  ad_33p8j8.txt
0ea28a1b4490680b2eaaeeba75ecafcd1e0fbccbdc7f6bb599731485d1b34ef0  ad_688.txt
e2de4e28f9498f76f163a12ed711a8067740035b1dc8a0e07d378b15f7846e57  research/reviews/lectura_once308/control.py
~~~
