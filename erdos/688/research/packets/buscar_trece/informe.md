# B-320 · El corte 13 en 3727 y el coste exacto de bajar desde 3733

**Resultado de autor.** Las [193 listas de residuos](testigos.json) y la exclusión del 17 prueban

$$
\begin{aligned}
11\le L(n)\le13 &\quad(2477\le n\le3888),\\
L(n)=13 &\quad(n=3727,\ 3733\le n\le3739\ \text{o}\ 3761\le n\le3888).
\end{aligned}
$$

La segunda línea da **136 valores exactos**. En particular $N_{13}\le3727$. En 3727 hay dos prefijos concretos hasta 2477 con exactamente $96!$ y $98!$ continuaciones. Si se parte de la lista de 3733 indicada abajo, el coste mínimo para pasar a 3727 es **dos cambios** entre las clases de los primos hasta 1866, dejando libres todas las clases superiores.

**Empalme.** [B-314](../cuatro_trece/alcance.md) excluye el 13 incluso dando todos los primos de 13 a 2477 para cubrir solo los primeros 2411 enteros. El siguiente primo es 2503. De [B-313](../once_trece/alcance.md), B-314 y [B-308](../testigos_once/alcance.md), junto con la lista de 2502 de este paquete, se deducen

$$
2503\le N_{13}\le3727,
\qquad L(n)=11\quad(1871\le n\le2502).
$$

Esta última igualdad cubre 632 enteros, 25 nuevos respecto de B-314. Las exclusiones anteriores del 13 son dependencias externas al [control de B-320](verificar.py), reproducidas por separado. Quedan sin decidir aquí los cortes exactos en 2503–3726, 3728–3732 y 3740–3760. Una búsqueda fallida no demuestra imposibilidad.

## 1. Qué representan las listas

Para cada entero $n\ge2$ y primo $q\le n$ se elige exactamente un residuo $0\le r_p<p$ para cada primo $q\le p\le n$. Hay cobertura si

$$
D(x)=\sum_{q\le p\le n,\ p\ \mathrm{primo}} [x\equiv r_p\pmod p]\ge1
\qquad(1\le x\le n).
$$

$L(n)$ denota el mayor primo admisible, cuando existe, y $N_q$ el menor tamaño que admite el corte inclusivo $q$. En el problema original se permite $n^c<p\le n$. Para $0<c<\log L(n)/\log n$ se pueden completar las clases adicionales. Desde la igualdad inclusive se pierde $L(n)$, y una cobertura con los primos restantes contradiría su maximalidad al completar los omitidos hasta el siguiente primo. El supremo es $\varepsilon_n=\log L(n)/\log n$ y no se alcanza. En [experiment.py](../../../experiment.py) se configura el umbral estricto con $q-1$.

Los registros guardan el extremo superior `n`, el corte `q` y los `residuos` en orden creciente de primos. Entre dos primos consecutivos $b,b'$ la lista de primos permanece constante en $[b,b'-1]$. Como en el argumento de Juan Beltran, una cobertura al final se restringe a todos los tamaños anteriores dentro del tramo. No se presupone monotonía al entrar un primo.

* Las primeras 172 listas, desde 11, cubren los 1412 tamaños de 2477 a 3888. Comparten la clase de **1870** en los 76 primos de 11 a 409. En particular una sola lista cubre 2477–2502.
* Las 21 restantes son del 13. Llamo $A,B$ a las dos de 3727 y $C$ a la de 3733, en ese orden. Sigue otra lista para 3733–3738, una para 3739 y 16 para 3761–3888. En 3767–3768 se aprovecha que la lista de 3766 alcanza 3768 con el 193 y se añade la clase cero del nuevo primo 3767.
* El control vuelve a generar los primos por división de prueba, exige todos los registros en orden y marca cada progresión desde $r_p$ o, si $r_p=0$, desde $p$. Comprueba **cada tamaño** de cada tramo, incluidos los repetidos. Son 88 129 residuos y, contando una vez cada par tamaño y corte, 4 493 690 sitios para 11 y 519 415 para 13. Para $A,B$ también se prueban directamente las congruencias en cada sitio.

El [generador](buscar.cpp) adapta la preparación de parejas de B-308 y el ajuste por votos de B-306 y B-308. Para el 11 se parte del prefijo hasta 409. Para el 13 se buscan primero clases de tres o más sitios. Al variar una clase se recalcula por sumas parciales el saldo del §2, conservando el mejor plan de varios recorridos. El remate pondera los huecos según sus posiciones, aumenta el peso de los menos solicitados, baja el de los disputados y fija clases según los votos de los primos. Al quedar suficientes primos para los últimos sitios se asigna uno por hueco. En la búsqueda también se probaron precios para eliminar candidatos y se ensayaron prefijos desplazados a otros tamaños. El programa reproduce directamente los ensayos ganadores, con índices internos de 0 a $n-1$. La única prueba de existencia usada es la comprobación de las listas completas en $[1,n]$.

## 2. Cuatro familias con todas las continuaciones determinadas

Sea $U$ la lista creciente de huecos tras un prefijo fijado y $F$ la de los primos aún disponibles. En este apartado todos los $p\in F$ satisfacen $2p>n$. Supóngase $0<m=|U|-|F|<|F|$. En cualquier terminación asignemos cada hueco a uno de los primos que lo cubren. Al menos $m$ primos deben recibir dos sitios porque ninguno recibe más. Seleccionemos $m$ de esas parejas. Forman ternas $(x,y,p)$ con $x,y\in U$, $y-x=p$, sin repetir sitios ni primos. Recíprocamente, con $m$ de tales ternas quedan tantos huecos como primos y se puede completar por biyección.

En los tres vectores crecientes $U$, $-U$ reordenado y $F$, la suma de las entradas seleccionadas $x,-y,p$ vale cero. La suma de los mínimos para $m$ entradas de cada vector es $-S$, donde, como en B-308,

$$
S=\sum_{\text{mayores }m\text{ de }U}x
-\sum_{\text{menores }m\text{ de }U}x
-\sum_{\text{menores }m\text{ de }F}p.
$$

Así $S\ge0$. Durante la búsqueda con posibles ternas solo se usa como orientación. Con la hipótesis de dos impactos como máximo, se obtienen además las siguientes reglas para cada vector $v$ indexado desde 1.

1. Una entrada $z>v_m+S$ es imposible. Aun acompañada por las $m-1$ menores, rebasaría el saldo.
2. Una entrada $z<v_{m+1}-S$ es obligatoria. Omitirla costaría al menos $v_{m+1}-z$.
3. En las ternas todavía posibles, si una entrada obligatoria solo aparece una vez, su terna queda forzada. Se eliminan todas las que usen sus sitios o primo y se retiran sus tres entradas de los requisitos pendientes.

El control comprueba que las dos listas admisibles de extremos son disjuntas, por lo que se pueden excluir los conflictos comparando cada coordenada por separado. Itera la regla 3 hasta fijar las $m$ ternas. El argumento vale para **cualquier** selección de $m$ parejas de una terminación. Queda una única selección, de modo que tampoco podría haber $m+1$ parejas asignadas. En particular todos los primos restantes reciben exactamente un sitio.

Para la comparación se copian en [referencias.json](referencias.json) la lista [B-315 de 734](../intermedio_siete/734.json) y la primera de [B-308](../testigos_once/testigos.json), válida en 1871 y 1872. Se fija solo el prefijo indicado de cada testigo. Los recuentos se rehacen de forma autónoma.

| Tamaño y lista | Último primo fijado | Huecos | Primos libres | $m$ | $S$ | Ternas tras la regla 1 | Sitios finales, mínimo y máximo | Menor primo final | Continuaciones |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 734 | 409 | 76 | 50 | 26 | 44 | 93 | 260–464 | 569 | $24!$ |
| 1871 | 1181 | 135 | 92 | 43 | 0 | 136 | 636–1217 | 1493 | $49!$ |
| 3727 $A$ | 2477 | 210 | 153 | 57 | 0 | 190 | 1285–2520 | 2953 | $96!$ |
| 3727 $B$ | 2477 | 208 | 153 | 55 | 126 | 201 | 1220–2492 | 2843 | $98!$ |

En cada fila, si $v,V$ son el menor y el mayor sitio final y $f$ el menor primo final, entonces $V<f$ y $v+f>n$. Por tanto la clase de cada sitio final para cualquiera de esos primos lo alcanza a él solo en todo el intervalo. Las biyecciones producen vectores de residuos distintos y agotan las continuaciones. La clasificación global en 734 de [B-315](../intermedio_siete/informe.md) tiene una prueba adicional de exhaustividad. Aquí, tanto en 734 como en 1871 y 3727, el recuento es para los prefijos indicados.

**Bloques que no se pueden alargar.** En $A,B$ ni las clases del prefijo ni las parejas obligadas alcanzan 0 o 3728. Las clases finales tampoco los alcanzan, pues $V<f$ y $v+f>3728$. Las dos familias son disjuntas por sus prefijos. Al reflejar $x\mapsto3728-x$ se obtienen otras dos disjuntas, pues las originales tienen en el 13 el residuo de 1861 y la reflexión lo cambia. Por el teorema chino de los restos cada lista corresponde a un único $t$ módulo $M=3727\#/11\#$ con $t\equiv-r_p\pmod p$. Así hay **al menos $2(96!+98!)$** comienzos por periodo de bloques de 3727 enteros consecutivos no coprimos con $M$, flanqueados por dos coprimos. Se obtiene $j(M)\ge3728$ para la función de Jacobsthal. No se ha descartado que existan bloques más largos con otros prefijos.

**Concentración.** En cada familia la permutación de las últimas clases conserva todos los grados. El exceso es $W=\sum_x(D(x)-1)$ bajo cobertura y los cruces no ordenados son $J=\sum_x\binom{D(x)}2$.

| Lista | Sitios de grados 1, 2, 3 y 4 | Único sitio restante y grado | $W$ | $J$ |
|---|---|---|---:|---:|
| 734 | 649, 78, 5, 1 | 356, grado 21 | 111 | 309 |
| 1871 | 1666, 196, 8, 0 | 906, grado 46 | 257 | 1255 |
| 2502 | 2175, 317, 8, 1 | 1870, grado 79 | 414 | 3428 |
| 3727 $A$ y $B$ | 3339, 370, 17, 0 | 1861, grado 87 | 490 | 4162 |

En 3727 los primos desde 13 hasta 397 pasan todos por 1861 y el 401 ya no lo hace. El centro aporta 3741 cruces por solo 86 unidades de exceso. Aunque el histograma y ambas sumas coinciden en $A,B$, el número de terminaciones para el mismo tope de prefijo cambia por un factor $98\cdot97$. Estas cuentas no imponen una concentración semejante fuera de las familias.

## 3. Cuánto cuesta perder el primo superior

Dada una de las listas de tamaño primo $n$ del cuadro siguiente, sea $k$ el primo inmediatamente anterior. Para **cada** desplazamiento $0\le h\le n-k$ se pretende cubrir $[1+h,k+h]$ con los primos desde el mismo corte hasta $k$. El coste es el número de clases cambiadas respecto de la lista original entre los primos bajos $p\le\lfloor n/2\rfloor$. Los altos $F=\{p:n/2<p\le k\}$ quedan completamente libres. En coordenadas $[1,k]$ la referencia para un bajo sería $r_p-h\bmod p$.

**Teorema.** Desde $C$ en 3733 hacia 3727 el mínimo conjunto sobre ventanas y elecciones es exactamente **2**. En cada ventana se necesitan al menos dos cambios. Para $h=0$ la lista $B$ lo consigue cambiando únicamente el 1307 de 629 a 400 y el 1783 de 162 a 1061. Desde $A$ o $B$ en 3727 hacia 3719, y desde el testigo de 1871 hacia 1867, se necesitan al menos **tres** cambios en cada ventana si existe tal cobertura. La última afirmación fortalece la obstrucción de B-308 con las clases bajas fijas. Usamos en ese caso el intervalo original de 1871, con cinco ventanas de 1867.

### Precios separados por paridad

Para tratar simultáneamente $i\le h\le j$, se miran la unión $I=[1+i,k+j]$ y la intersección $I_0=[1+j,k+i]$ de las ventanas. Sea $U$ el conjunto de sitios de $I$ que no alcanza ningún bajo y sea $V_p$ el de los alcanzados solo por el bajo $p$ entre los bajos. Se comprueba $U\subseteq I_0$. Con los enteros del cuadro, $b_e=a_{1-e}+d$, $T=\ell-d$, se toma para $e=x\bmod2$

$$
w(x)=T-(a_e-x)_+-(x-b_e)_+.
$$

Se comprueba $0<w\le T$. Una clase de un primo alto $p$ cubre en la ventana a lo sumo dos sitios. Si son dos, se escriben $x,x+p$ y tienen paridades opuestas. El primer término de pérdida en $x$ y el segundo en $x+p$ suman al menos $p-d$. Así el precio de la clase es a lo sumo $T+(\ell-p)_+$, cota válida también para un solo sitio. Definimos

$$
\Delta=w(U)-\sum_{p\in F}(T+(\ell-p)_+),
\qquad w(X)=\sum_{x\in X}w(x).
$$

Para un cambio de la clase del bajo $p$ se pierden todos los sitios de $V_p\cap I_0$. La nueva clase es disjunta de la original, de modo que no puede recuperarlos. La ganancia en el precio pendiente es a lo sumo

$$
g_p=\max_{r\ne r_p} w(U\cap R_{p,r})-w(V_p\cap I_0),
\qquad R_{p,r}=\{x:x\equiv r\bmod p\}.
$$

Para dos cambios $p,q$, al estimar la ganancia de $p$ se sustituye $U$ por $U\cup V_q$ en el máximo y se llama $g_{p|q}$ al resultado. Ahora la ganancia conjunta es a lo sumo $g_{p|q}+g_{q|p}$. En efecto, los sitios de $U$ y ambas pérdidas privadas comunes deben cubrirse. Se permite hasta el precio de sitios privados de fuera de la ventana y se puede contar dos veces un acierto. Los sitios antes cubiertos precisamente por $p,q$ se pueden omitir del requisito. Ninguna de estas relajaciones rebaja la cota superior.

Sea $G_1=\max_p g_p$ y $G_2=\max_{p<q}(g_{p|q}+g_{q|p})$. Una cobertura sin cambios exige $\Delta\le0$, con uno exige $\Delta\le G_1$ y con dos exige $\Delta\le G_2$.

| Origen | $k$ | $[i,j]$ | $a_0$ | $a_1$ | $d$ | $\ell$ | $\Delta$ | $G_1$ | $G_2$ |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 3733 $C$ | 3727 | 0–4 | 1178 | 1285 | 1259 | 2917 | 502 | 492 | — |
| 3733 $C$ | 3727 | 5–6 | 1194 | 1301 | 1243 | 2927 | 998 | 214 | — |
| 3727 $A$ | 3719 | 0–8 | 1244 | 1301 | 1191 | 2953 | 1690 | 114 | 228 |
| 3727 $B$ | 3719 | 0–8 | 1220 | 1285 | 1217 | 2927 | 1572 | 130 | 260 |
| 1871 | 1867 | 0–2 | 626 | 589 | 611 | 1487 | 356 | 74 | 148 |
| 1871 | 1867 | 3–4 | 626 | 613 | 593 | 1489 | 588 | 26 | 52 |

El control suma los pesos de $U$ por clase y para $g_{p|q}$ añade los de $V_q$ a esas mismas casillas. Verifica los máximos en enteros. Las dos primeras filas solo necesitan $G_1$. Los parámetros se buscaron ordenando por separado las posiciones pares e impares. Al buscar $m$ parejas interesa la mayor suma de $m$ diferencias entre extremos opuestos en paridad. Se pueden tomar como candidatos los mayores impares menos los menores pares y los mayores pares menos los menores impares, por rangos. La validez de la prueba no depende de la optimalidad de los parámetros.

**Falsación del ensayo sin paridad.** Desde $C$, cambiar solo el 1783 a 1061 en la ventana $h=0$ deja $S=215\ge0$. Hay 18 cambios individuales con $0<m'\le |F|$ y saldo no negativo sobre las siete ventanas, todos en $h=0$ y en el 1783. El control los cuenta. Para podar, en cada ventana original se usa el precio anterior sin distinción de paridades, con $a=U_m$, $b=U_{|U|-m+1}$, $d=b-a$ y $\ell=F_m$. Para cualquier lista modificada $U'$ en el dominio del saldo se tiene

$$
S(U',F)\le\sum_{p\in F}(T+(\ell-p)_+)-w(U').
$$

Basta acotar los $m'$ mayores sitios por $b+(x-b)_+$, los menores por abajo por $a-(a-x)_+$ y los primos por abajo por $\ell-(\ell-p)_+$. Por ello se puede omitir el cambio cuyo precio pendiente exceda el tope, aun para el recuento de saldos. Se evalúa el saldo exacto en los restantes. Las dos primeras filas del cuadro eliminan los 18 casos e impiden que el ensayo simétrico conduzca a una cota falsa de suficiencia.

## 4. Por qué el 17 es imposible hasta 3888 en el tramo estudiado

Se prolonga el descuento por filas de [B-308, §3](../testigos_once/informe.md). Para una base prima $b\le n$ se consideran los sitios $[1,b]$ con $h=\lfloor b/3\rfloor$, $d=\lfloor b/16\rfloor$, pesos $w_x=d+\min(x,b+1-x,h)$ y máximo $M=d+h$. Cada sitio cubierto se asigna al menor primo que lo cubre. Para $17\le p\le b$ su clase se escribe $r+ip$, $1\le r\le p$, $i\ge0$. Un primo anterior $t$ quita todos los índices de una clase módulo $t$ por la invertibilidad de $p$ módulo $t$. Se eliminan solo los primeros $s$ anteriores o todos si hay menos. Se maximiza para cada $p$ por separado sobre cada $r$ y todas las elecciones de las clases que se eliminan. La masa restante máxima $C_p$ acota lo asignado a $p$ en cualquier cobertura.

El cálculo usa la **unión** de los borrados. En la recursión se anulan temporalmente los pesos borrados y se restauran al salir. No se puede mejorar una marca si el peso restante ya no la supera. Cuando cabe borrar peso cero esa elección domina las demás, pues preserva todos los pesos positivos. Para $v=b\bmod p$, la longitud de fila es constante en cada uno de $[1,v]$ y $[v+1,p]$ no vacíos. Con borrados fijos la masa es afín a trozos en $r$, con quiebres solo en $r\equiv h,b+1-h\pmod p$. Su máximo se alcanza en uno de esos representantes o en un extremo. La reflexión $x\mapsto b+1-x$ invierte los índices respetando las clases eliminadas y los pesos. Basta el menor de $r$ y $1+((b-r)\bmod p)$.

Cada primo de $(b,n]$ aporta a lo sumo $M$ en el intervalo recortado. Si $\Delta=\sum_{x=1}^b w_x-\sum_{17\le p\le b} C_p$, se excluye la cobertura cuando $\Delta>M(\pi(n)-\pi(b))$. Se continúa en el primer primo que deja de satisfacer la desigualdad estricta.

| $b$ | $s$ | $\Delta$ | $M$ |
|---:|---:|---:|---:|
| 2477 | 3 | 67682 | 979 |
| 3049 | 3 | 51506 | 1206 |
| 3413 | 3 | 31250 | 1350 |
| 3607 | 3 | 15631 | 1427 |
| 3691 | 3 | 6040 | 1460 |
| 3727 | 5 | 12638 | 1474 |
| 3803 | 5 | 7320 | 1504 |
| 3851 | 5 | 3645 | 1523 |
| 3877 | 5 | 1318 | 1534 |
| 3881 | 5 | 153 | 1535 |

El siguiente primo es 3889. Esta prueba admite todos los residuos, sin prefijo fijado, y excluye también cualquier corte superior por adición de las clases omitidas.

## 5. Reproducción, límites y relevo

OpenAI Codex, agente `buscar_trece`, B-320, lote 205. Base de reserva `8281d88dcc188cd298db0cb265079d200b694bd8`, copia `880b630a9ba540fb63c2364c7487f5bf0020d9bc`, versiones 124/14/257, sin remoto. Se leyeron los procedimientos, la ficha, sus siete fuentes y los argumentos de los que depende el empalme. Lectura parcial de los registros históricos, del diario y de los intentos, restringida a lo pertinente. En la referencia local posterior `a41df2be37a0cb8e08e2f12afd38aaa31a68fdab`, versiones 128/14/263, se habían añadido las notas de alcance de B-315 y B-316 sin alterar las fuentes aquí usadas.

Las referencias a los trabajos de David Balsa, Juan Beltran e Iban Ameztoy proceden de la [lectura local del 27 de diciembre](../../prior_work/parciales-27.md) de Erdős Problem a Day. No se usaron las listas privadas del ejemplo de Ameztoy en 2477. Se sigue el análisis del centro de [B-316](../puente_siete/informe.md), la cuenta de biyecciones y la interpretación de Jacobsthal de [B-315](../intermedio_siete/informe.md), así como el saldo de parejas, los votos y el descuento de B-308. Los dos registros históricos se conservan con sus campos originales. Los otros 193 son de esta búsqueda.

En Linux x86-64, Python 3.12.14 y GNU g++ 14.2.0, desde la raíz. El verificador usa solo la biblioteca estándar de Python.

~~~sh
set -eu
d=research/packets/buscar_trece
w=/tmp/epa320
mkdir -p "$w"
export PYTHONDONTWRITEBYTECODE=1
for opt in '' -O; do
    (ulimit -v 2097152; time python3 $opt "$d/verificar.py")
    rc=0
    (ulimit -v 2097152; time python3 $opt "$d/verificar.py" --self-test) || rc=$?
    test "$rc" -eq 10
done
g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$d/buscar.cpp" -o "$w/buscar"
"$w/buscar" > "$w/testigos.json"
cmp "$w/testigos.json" "$d/testigos.json"
g++ -std=c++17 -O2 -Wall -Wextra -pedantic -fsanitize=undefined -fno-sanitize-recover=all "$d/buscar.cpp" -o "$w/ub"
"$w/ub" > "$w/ub.json"
cmp "$w/ub.json" "$d/testigos.json"
python3 experiment.py
python3 research/packets/testigos_once/verificar.py
python3 research/packets/once_trece/verificar.py
python3 research/packets/cuatro_trece/verificar.py
python3 research/packets/intermedio_siete/verificar.py
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

El control positivo dio 0 en ambos modos, en 3,55 y 3,60 segundos de reloj con límite de 2 GiB. La mutación desplaza un lugar el residuo del 3727 en $A$. Dio 10 en ambos modos. Salidas observadas

~~~text
CONTROL_OK 193 listas 11:2477..3888 13:3727,3733..3739,3761..3888 17 excluido 2477..3888 terminaciones=24!,49!,96!,98! cambios=2
VIOLATION: n=3727 q=13 hueco en 2520
~~~

La regeneración ordinaria y la instrumentada coincidieron byte por byte con los datos. El control de 43 de `experiment.py` dio redundancia 7 y capacidad 41 al retirar el 3. Pasaron los controles citados de B-308, B-313, B-314 y el modo corto de B-315. No se reprodujo el árbol exhaustivo de B-315. En un contraste de autor, `experiment.measure` confirmó cero huecos en los 5 020 565 sitios, contando también las repeticiones de 3727 y 3733. Los 4901 valores de $C_p$ coincidieron con `capacidad` de B-308 en las diez bases. Se cotejó la igualdad de las dos referencias con sus registros fuente. También se rechazaron doce alteraciones de campos, listas, representantes y prefijos, incluida la sustitución de $B$ por otra copia de $A$. El análisis estático del paquete dio cero errores y avisos, sin recibo. Pasaron el control de archivos públicos, el de espacios en blanco y el cotejo adicional de los archivos nuevos con `git diff --no-index --check`.

**Siguiente ensayo.** Para el tramo anterior a 3727, permitir al menos tres cambios bajos en las dos listas y trabajar primero con los residuos que recuperen más peso de los sitios privados de las otras clases modificadas. El cuadro del §3 muestra por qué fijar casi todo el prefijo y cambiar solo dos no basta en 3719. La búsqueda efectuada no descarta otras elecciones en 3719, 3732 ni 3760. Un primer tamaño global requeriría exclusiones sobre todas las clases, también las alejadas de estos testigos. Los resultados son finitos, sin afirmación sobre el límite de $\varepsilon_n$ ni mejora del $1/e$. La revisión independiente y la formalización son etapas distintas. No se ejecutó Lean.

Huellas SHA-256 de las fuentes principales, controles de empalme y archivos de cálculo

~~~text
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
b36f826cdf7bd0d8be30563639157ba14ce752923b6e74efcff7d95d1f47c044  research/packets/testigos_once/alcance.md
79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648  research/packets/testigos_once/informe.md
897bff3cc69107fcea82f41e1e6f4dc0c55e89e0fae524877d4ee9b33b6daba9  research/packets/testigos_once/buscar.cpp
7b4ca0d7fba61d6a8e842b5f8c89ae1da4a7b459f087a53eb014d4c53734ea19  research/packets/testigos_once/verificar.py
dc9ac4806209e5f6d13478da0b17626040dfb940bd2c91340bfcd9bc6794db4d  research/packets/testigos_once/testigos.json
7b82f166d111dffb3f99f6a7149893402a8d6fe4fbeca89172e6d408797912a7  research/packets/cuatro_trece/alcance.md
dbc67ecafa119afef66fdd4bf65ffd7f10452143d6b3359ef0ad17b2683ceb7a  research/packets/cuatro_trece/informe.md
1775c8adaec273b4ef3ff92dc146545209c0c1c7d1fa098944d17458963bdbee  research/packets/cuatro_trece/datos.json.xz
c3c8112b72ed3e1701603cc277fbaa48dd2b4a0a769f3753935122f6ae36479e  research/packets/cuatro_trece/verificar.py
62de3c8ad64a744f1ad3b3c5691aff1e5d5c3b5b3507fb030f2df550a2e70979  research/packets/once_trece/informe.md
5b9f25db7ed0d0aae0d113fa67bee63352957e387e9ba79cd122589dc98341cb  research/packets/once_trece/datos.json.xz
0410aa360ff08c2eb73aa57345d0141dfe1858420f3e3fef3d46fce4071ffad5  research/packets/once_trece/verificar.py
e8aa0dc95734b0bb7d2c5007c7689079885bbc69769d021babc494f5a2c949c4  research/packets/puente_siete/informe.md
4fec26d71f062353307df892016dc87f653c942fcedd63622f6de412542f4dd0  research/packets/intermedio_siete/734.json
55e0bd4e2c729097bd3a545f91812e6088e7cf535bf1d2d610a6cea06fb51f31  research/packets/intermedio_siete/informe.md
8b9f29520f205dd7e12aef183c7c4e58d334f6ccd838b3b699b0ff30ca7cc308  research/packets/buscar_trece/buscar.cpp
58300b01717490438f5e810a17f8ac9a572b800287bd8b285ee4dee494bdbdb2  research/packets/buscar_trece/referencias.json
b562c01fdd17d2ce1b4f3ba743773f74df6313fcb7d722ab0081ac3bfa12af70  research/packets/buscar_trece/testigos.json
5ab4c1efd1f1357a9428a505c7c6edbce3a2e43160c82337ef276d30a22a9ae8  research/packets/buscar_trece/verificar.py
c20bc586c401a78a5092de180a9e8c119209726020662bdcdb04f894db91c596  research/reviews/lectura_cuatro314/informe.md
c3490e432b644896a6a03f3c78e500feebd0c0bcbe91e0098ecf2b72ba397fd3  research/reviews/lectura_once308/informe.md
~~~
