# B-320 · Dictamen sobre el corte 13 en 3727

**Favorable a los §§1–4 del [informe de buscar_trece](../../packets/buscar_trece/informe.md) y a sus certificados enteros.** Con una sola clase por cada primo del corte inclusivo hasta el tamaño del intervalo, mis comprobaciones dan

$$
\begin{aligned}
11\le L(n)\le13 &\qquad (2477\le n\le3888),\\
L(n)=13 &\qquad (n=3727,\ 3733\le n\le3739\ \text{o}\ 3761\le n\le3888).
\end{aligned}
$$

Son **136 tamaños con valor 13**. Al incorporar las premisas ya revisadas de B-308, B-313 y B-314 se obtienen $L(n)=11$ en los 632 tamaños de 1871 a 2502 y $2503\le N_{13}\le3727$. En 3727 los prefijos $A,B$ hasta 2477 admiten exactamente $96!$ y $98!$ continuaciones. Al perder el 3733, el mínimo de cambios bajos desde $C$ para llegar a 3727 es dos. El §3 contiene un resultado adicional del lector sobre qué ventanas permiten alcanzar ese mínimo. El §5 señala dos límites del control de autor que no afectan a las conclusiones sobre los archivos examinados.

Revisión independiente de IA por OpenAI Codex `lectura_trece320`, lote 212, 27 de diciembre de 2026 UTC. Empecé por las fronteras entre listas y el descuento del 17. Un sitio sin marcar, la aparición de un primo sin cobrar o un margen nulo invalidarían la igualdad correspondiente. Para las continuaciones probé a suprimir parejas del testigo. Para el coste busqué si una sustitución permitía pagar los huecos al liberar por completo los primos altos. El criterio de cierre fue comprobar todas las listas, cada extremo de los descuentos, los cuatro prefijos y las seis filas del precio.

## 1. Listas, tramos y empalme

El [control independiente](control.py) lee [las listas](../../packets/buscar_trece/testigos.json), [las dos copias](../../packets/buscar_trece/referencias.json) y los registros originales de [734](../../packets/intermedio_siete/734.json) y [1872](../../packets/testigos_once/testigos.json). No importa verificadores ni generadores. Formé por criba los primos hasta 3889. Exigí los campos exactos, índices y representantes enteros, sin claves duplicadas, y un resto $0\le r_p<p$ por primo en orden creciente.

El bit $x-1$ representa el sitio $x$. Traslado el patrón de bits $0,p,2p,\ldots$ por $(r_p-1)\bmod p$ y tomo la unión. Compruebo en **cada** tamaño la lista de primos y la presencia de todos los bits exigidos. Para medir grados sumo los patrones en base $2^{16}$, sin acarreo porque cada primo contribuye a lo sumo uno a una cifra. Como segundo cálculo usé `experiment.measure` con umbral $q-1$ y comparé el exceso con el de las sumas por cifras. La tabla incluye en las últimas cuatro columnas las repeticiones de 3727 y 3733.

| Corte | Listas | Residuos | Tamaños distintos | Sitios | Incidencias | Exceso $W$ | Cruces $J$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 11 | 172 | 77 142 | 1412 | 4 493 690 | 5 363 141 | 869 451 | 5 944 040 |
| 13 | 21 | 10 987 | 136 | 526 875 | 596 893 | 70 018 | 564 969 |

En total son 88 129 residuos y 5 020 565 sitios, con cero huecos. Sin repeticiones el 13 da 519 415 sitios. Escribo $D(x)$ para el número de clases que contienen a $x$. Uso $W=\sum_x(D(x)-1)$ bajo cobertura y $J=\sum_x\binom{D(x)}2$ sobre todos los primos elegidos. El campo `pares` de `experiment.py` solo usa los primos hasta la raíz y cuenta pares ordenados. Calculé $J$ aparte.

* Los 76 primos de 11 a 409 pasan por 1870 en las 172 listas. Entre primos consecutivos $b,b'$ una lista que cubre $[1,b'-1]$ se restringe a $[1,n]$ para $b\le n<b'$ con los mismos primos. En particular una lista del 11 basta para 2477–2502.
* Para el 13, $A,B$ son las dos listas de 3727 y $C$ la primera de 3733. La de 3738 conserva el desplazamiento de $C$ por cinco hasta 1630. La de 3739 es otra lista. Las 16 restantes cubren 3761–3888. La de 3766 deja libre 3767 y alcanza 3768 solo mediante el 193. La siguiente le añade exactamente el residuo cero del 3767.
* En [B-313](../../packets/once_trece/informe.md) el descuento inicial excluye el 13 hasta 1788. De 1789 a 2410, para cada fase de los dos o tres primos fijados hay una ventana, directa o reflejada, con precios nulos sobre el prefijo y suma mayor que la suma de los máximos de los restantes. En [B-314](../../packets/cuatro_trece/informe.md) las 447 ventanas cubren las 96 577 fases de los cuatro primos hasta el 23, con margen mínimo uno, pagando incluso los primos hasta 2477 para cubrir solo 2411 sitios. Toda supuesta cobertura con corte 13 en 2411–2502 se restringiría a esos sitios y podría completarse hasta 2477, pues el siguiente primo es 2503. Con las [82 listas de B-308](../../packets/testigos_once/informe.md) de 1871 a 2477, B-320 aporta los 25 valores de 2478 a 2502 que faltaban en B-314.

Aquí $L(n)$ es el máximo corte primo admisible y $N_{13}$ el primer tamaño que admite el corte 13. Si $L(n)=q$, todo $0<c<\log q/\log n$ permite los primos desde $q$ y se completan los demás. En el extremo y por encima se pierde $q$. Cualquier cobertura se podría completar hasta el siguiente primo, contradiciendo la maximalidad. Por tanto el supremo $\varepsilon_n=\log q/\log n$ del #688 no se alcanza. Sin la imposibilidad del 17 del §4, las listas del 13 solo darían cotas inferiores.

## 2. Unicidad de las parejas sin usar el filtro inicial

Fijado el prefijo hasta el primo indicado, sean $U$ los huecos, $F$ los primos libres y $m=|U|-|F|$. Se cumple $0<m<|F|$ y $2\min F>n$. Si se asigna cada hueco a uno de sus primos, al menos $m$ primos reciben dos huecos, a distancia exactamente igual al primo. Elijo $m$ de esas parejas. Recíprocamente, tras elegir $m$ parejas sin repetir huecos ni primos quedan tantos huecos como primos y basta una biyección.

Enumeré **todas** las ternas $(x,-y,p)$ con $x,y\in U$ e $y-x=p\in F$. Cada coordenada debe ser distinta entre ternas elegidas. Además los extremos inferiores y superiores son disjuntos, pues $x<n/2<y$. Para demostrar que una terna dada es obligatoria la quité provisionalmente. Si quedan $k$ parejas por fijar, recojo en cada coordenada los valores distintos aún presentes. Si hay menos de $k$ valores en alguna coordenada o si la suma de los $k$ menores de cada una, agregada sobre las tres, es positiva, la omisión es imposible. En efecto, cada terna suma cero. Puedo forzar en una misma ronda todas las ternas así justificadas y retirar las que entren en conflicto con ellas. La lista propuesta solo señala qué omisiones probar. El argumento descarta cualquier selección distinta.

| Caso | Último fijo | $\#U,\#F,m$ | Ternas iniciales | Parejas forzadas por ronda | Saldo inicial | Tras regla 1 |
|---|---:|---|---:|---|---:|---:|
| 734 | 409 | 76, 50, 26 | 103 | 5, 2, 3, 7, 8, 1 | 44 | 93 |
| 1871 | 1181 | 135, 92, 43 | 225 | 11, 12, 13, 7 | 0 | 136 |
| 3727 $A$ | 2477 | 210, 153, 57 | 328 | 5, 7, 6, 8, 12, 15, 4 | 0 | 190 |
| 3727 $B$ | 2477 | 208, 153, 55 | 310 | 10, 7, 7, 10, 12, 9 | 126 | 201 |

También repetí las reglas del autor. Si los vectores crecientes son $U,-U,F$ y $-S$ es la suma de los $m$ términos menores de cada vector, agregada sobre los tres, incluir $z>v_m+S$ en uno de ellos cuesta más que el saldo. Lo mismo ocurre al omitir $z<v_{m+1}-S$. Las desigualdades estrictas no eliminan la igualdad en las fronteras. La propagación por apariciones únicas de entradas obligatorias fija las mismas $m$ ternas. Una asignación con más de $m$ parejas permitiría dos selecciones distintas de $m$. Por tanto cada primo restante recibe un solo sitio.

Los extremos finales y el menor primo libre son respectivamente $(260,464,569)$, $(636,1217,1493)$, $(1285,2520,2953)$ y $(1220,2492,2843)$. En cada terna $(v,V,f)$ se cumple $V<f$ y $v+f>n$. Cada clase elegida para un sitio final solo toca ese sitio en todo el intervalo. Cualquier permutación sirve, da un vector distinto y conserva los grados. Resultan exactamente $24!,49!,96!,98!$ continuaciones **de los prefijos dados**. La exhaustividad global de [B-315](../../packets/intermedio_siete/informe.md) en 734 es una prueba separada.

Para ambos prefijos de 3727 también vale $v+f>3728$ y ni las parejas ni el prefijo alcanzan 0 o 3728. Los prefijos difieren ya en el 1307. Su resto del 13 es 2 y tras reflejar en $x\mapsto3728-x$ pasa a 8. Son cuatro familias disjuntas. El teorema chino de los restos identifica cada vector con un único $t\bmod M$ para $M=3727\#/11\#$ y $t\equiv-r_p\bmod p$. Comprobé los dos vecinos coprimos en cada representante y, en el modo completo, $\gcd(t+x,M)>1$ para cada $1\le x\le3727$ en los cuatro. Así hay al menos $2(96!+98!)$ comienzos por periodo de bloques flanqueados por coprimos y $j(M)\ge3728$. Su maximalidad por inclusión permite la existencia de bloques más largos en otro lugar.

| Caso | Sitios de grados 1, 2, 3, 4 | Otro sitio y grado | $W$ | $J$ |
|---|---|---|---:|---:|
| 734 | 649, 78, 5, 1 | 356 de grado 21 | 111 | 309 |
| 1871 | 1666, 196, 8, 0 | 906 de grado 46 | 257 | 1255 |
| 2502 | 2175, 317, 8, 1 | 1870 de grado 79 | 414 | 3428 |
| 3727 $A$ o $B$ | 3339, 370, 17, 0 | 1861 de grado 87 | 490 | 4162 |

En 3727 la alineación inicial llega al 397 y falla en el 401. El centro da 3741 cruces por 86 unidades de exceso. Aunque el perfil coincide, el factor entre los recuentos de continuaciones es $98\cdot97$.

## 3. Coste respecto del prefijo de origen

En cada fila $n$ es primo y $k$ es el anterior. Se pierde **solo $n$**. Se cubre $[1+h,k+h]$ para algún $0\le h\le n-k$ con una clase por primo del mismo corte hasta $k$. El coste es el número de residuos distintos de los de la lista de origen **en estas coordenadas y entre los primos $p\le\lfloor n/2\rfloor$**. Al trasladar a $[1,k]$ la referencia sería $r_p-h\bmod p$. Todos los primos $F$ mayores que $n/2$ hasta $k$ quedan libres. La fila de 1871 usa cinco ventanas. Aunque su lista procede de 1872, no se presupone que una conclusión sobre cinco ventanas se extienda a la sexta de B-308.

Para $i\le h\le j$ tomo $I=[1+i,k+j]$ e $I_0=[1+j,k+i]$. Construyo por máscaras los huecos $U$ de los bajos en $I$ y los sitios privados $V_p$ de cada bajo, alcanzados por él solo entre los bajos. Se exige $U\subseteq I_0$. Con los parámetros del §3 del autor, $e=x\bmod2$, $b_e=a_{1-e}+d$ y $T=\ell-d$, calculé
$$
w(x)=T+\min(0,x-a_e,b_e-x).
$$
Verifiqué $a_e\le b_e$ y $0<w(x)\le T$. Los extremos de una pareja de un alto $p$ son $x,x+p$ con paridades opuestas. Las pérdidas de precio en los lados izquierdo y derecho suman al menos $p-d$. Una clase vale a lo sumo $T+(\ell-p)_+$, también si contiene a lo sumo un sitio. El máximo directo sobre todas las parejas y sitios de $I$ coincide con ese tope para cada primo del cálculo.

Sin cambios el precio pendiente es $w(U)$. Si se cambia el bajo $p$ se añaden los sitios $V_p\cap I_0$, que su nueva clase ya no puede alcanzar. Sea $g_p$ el máximo precio de $U$ en una clase nueva de $p$ menos $w(V_p\cap I_0)$. Para dos cambios $p,q$ tomo en ese máximo $U\cup V_q$, dando $g_{p\mid q}$, y hago lo mismo en sentido contrario. La ganancia conjunta no supera $g_{p\mid q}+g_{q\mid p}$. Se han ignorado las pérdidas en sitios cubiertos antes justo por ambos, se han permitido recuperaciones incluso fuera de la ventana y se ha podido contar dos veces un acierto. Todo ello favorece al cambio. Ningún punto de $U\cup V_q$ pertenece al residuo original de $p$.

Para calcular $G_2$ acoté primero cada suma por
$$
g_p+g_q+2T\left\lceil\frac{\# I}{pq}\right\rceil .
$$
En efecto, cada intersección de una clase nueva con la clase antigua del otro primo tiene paso $pq$. Omití las sumas con tope negativo y comprobé que el máximo restante es positivo. En todos los demás pares se verificó $pq\ge\# I$. Así, para $g_{p\mid q}$ basta comparar $g_p$ con los costes netos de las clases que añaden **un** punto de $V_q$. Un cálculo auxiliar sin esa poda, agrupando todos los puntos privados por residuo, dio las mismas cifras.

Escribo $R$ para la suma de topes altos y $\Delta=w(U)-R$. Cada fila exige $\Delta\le0$, $\Delta\le G_1$ o $\Delta\le G_2$ según se cambien cero, uno o dos bajos, donde $G_1=\max_p g_p$ y $G_2=\max_{p<q}(g_{p\mid q}+g_{q\mid p})$.

| Origen y destino | Desplazamientos | $\#U$ | $w(U)$ | $R$ | $\Delta$ | $G_1$ | $G_2$ |
|---|---|---:|---:|---:|---:|---:|---:|
| $C$ a 3727 | 0–4 | 374 | 464572 | 464070 | 502 | 492 | 706 |
| $C$ a 3727 | 5–6 | 375 | 472584 | 471586 | 998 | 214 | 428 |
| $A$ a 3719 | 0–8 | 376 | 493550 | 491860 | 1690 | 114 | 228 |
| $B$ a 3719 | 0–8 | 374 | 477584 | 476012 | 1572 | 130 | 260 |
| 1871 a 1867 | 0–2 | 205 | 133498 | 133142 | 356 | 74 | 148 |
| 1871 a 1867 | 3–4 | 206 | 136426 | 135838 | 588 | 26 | 52 |
| $C$ a 3727, contraste del lector | 1–4 | 374 | 464572 | 464070 | 502 | 214 | 428 |

Se descartan cero y un cambio desde $C$ en las siete ventanas. En $h=0$ la lista $B$ realiza dos, el 1307 de 629 a 400 y el 1783 de 162 a 1061. Desde $A$ o $B$ hacia 3719, y desde el testigo de 1871 hacia 1867, cualquier cobertura en las ventanas indicadas requiere al menos tres cambios. Esto no establece su existencia.

**Consecuencia adicional de la revisión.** Calculé también $G_2$ para las dos primeras filas. Al restringir la primera a $1\le h\le4$ con los mismos precios, el sitio 3728 pasa a estar en la intersección y es privado del 1783. El máximo conjunto baja de 706 a 428. Junto con la segunda fila resulta que **solo la ventana $h=0$ puede alcanzar el mínimo dos desde $C$**. En la primera fila hay 38 781 pares de bajos. Los únicos que pasan $\Delta\le g_{p\mid q}+g_{q\mid p}$ contienen el 1783 y uno de
$$
1123,1201,1249,1277,1307,1487,1579,1609,1613,1657,1669,1709,1777,1787,1801.
$$
Esta es una condición necesaria. El cálculo no clasifica todas las reparaciones de coste dos. Como prueba de frontera, agrupar 0–6 sin comprobar $U\subseteq I_0$ incluiría el hueco 3732, ausente de $[7,3727]$, y cobraría un requisito falso en $h=0$.

**Ensayo sin separar paridades.** Verifiqué directamente las $7\cdot240074=1680518$ sustituciones de un bajo de $C$, agrupando únicamente cálculos idénticos. En cada ventana se parte de $Z=U\cup V_p$ y se quitan de $Z$ los sitios de la nueva clase. Para el conjunto resultante de tamaño $\#F+m'$ con $0<m'\le\#F$, la diferencia de sumas de los $m'$ extremos coincide con la de los $\#F$ extremos por complementación. Así basta corregir esas dos sumas al saltar los sitios retirados. La poda del autor también es válida. Para ese ensayo $a=U_m$, $b=U_{\#U-m+1}$, $d=b-a$ y $\ell=F_m$ en las listas crecientes de la ventana original con $m=\#U-\#F$. Acotar los sitios superiores por $b+(x-b)_+$, los inferiores por $a-(a-x)_+$ y los primos por $\ell-(\ell-p)_+$ da $S\le R-w(U')$ para la lista modificada y el precio simétrico inicial.

Los saldos sin cambio son $-332$ en 0–4 y $-794$ en 5–6. Solo 18 sustituciones dan saldo no negativo, todas del 1783 en $h=0$. El resto 1061 da 215. Para cada una repetí la cota de extremos exigiendo paridades contrarias. Para $i$ de las $m'$ parejas usé los $i$ mayores impares menos los $i$ menores pares, y para las demás intercambié los papeles. Maximicé sobre $0\le i\le m'$ y resté los $m'$ menores primos libres. Incluso la mayor de estas 18 cotas da $-10$, también para 1061. Es otra exclusión de los candidatos que sobrevivían al saldo simple.

## 4. El descuento del 17

Para cada base prima $b$ usé $w_x=\lfloor b/16\rfloor+\min(x,b+1-x,\lfloor b/3\rfloor)$ en $[1,b]$ y $M=\max w_x$. Asignar cada sitio cubierto al menor primo que lo alcanza produce contribuciones disjuntas. En la fila $x=r+ip$ de un primo $17\le p\le b$, un primo anterior $t$ quita los índices de una clase módulo $t$ porque $p$ es invertible módulo $t$. Basta quitar los primeros $s$ anteriores o todos si hay menos. El máximo $C_p$ del peso restante, calculado por separado en cada $p$ sobre todos los residuos y todas esas elecciones, acota desde arriba la contribución con clases comunes. Cada primo adicional hasta $n$ cuesta a lo sumo $M$ sobre $[1,b]$. Con $\Delta=\sum w_x-\sum C_p$ debe quedar un hueco si $\Delta-eM>0$ con $e=\pi(n)-\pi(b)$.

**Recomputación independiente.** Agrupé los primeros sitios de fila por longitud. Para $v=b\bmod p$ son $[1,v]$ y $[v+1,p]$ cuando no están vacíos. El argumento del autor por quiebres es correcto. Con borrados fijos las únicas pendientes que cambian dentro de un tramo corresponden a $h=\lfloor b/3\rfloor$ y $b+1-h$. La reflexión invierte los índices y lleva los patrones de borrado a patrones permitidos. Mi cálculo conserva **todos los primeros sitios** cuando hay borrados necesarios. Cuando todos los primos anteriores elegibles admiten clase vacía, la suma sin borrados es cóncava y simétrica en cada tramo, luego basta su centro redondeado. En `--completo` recorrí también todos los primeros sitios de estos tramos.

Para un tramo de longitud de fila fija empaqueto los pesos de un mismo índice para los distintos primeros sitios como cifras de 20 bits. Una máscara por clase de índices retira solo los índices aún disponibles. En cada cifra la suma nunca supera $229\cdot1535<2^{19}$ y las restas solo quitan sumandos presentes. Si $z$ es la mejor marca actual, añadir $2^{19}-1-z$ en cada cifra permite comprobar por el bit 19 si alguna supera $z$. No hay préstamos ni acarreos. Si ninguna la supera, más borrados no pueden mejorarla. Si cabe borrar solo índices ya borrados, esa opción domina las demás por inclusión.

| $b$ | $s$ | $C_p$ calculados | $\Delta$ | $M$ | Último tamaño | $e$ | Margen final | Margen al entrar el siguiente primo |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2477 | 3 | 361 | 67682 | 979 | 3048 | 69 | 131 | −848 |
| 3049 | 3 | 431 | 51506 | 1206 | 3412 | 42 | 854 | −352 |
| 3413 | 3 | 474 | 31250 | 1350 | 3606 | 23 | 200 | −1150 |
| 3607 | 3 | 498 | 15631 | 1427 | 3690 | 10 | 1361 | −66 |
| 3691 | 3 | 509 | 6040 | 1460 | 3726 | 4 | 200 | −1260 |
| 3727 | 5 | 514 | 12638 | 1474 | 3802 | 8 | 846 | −628 |
| 3803 | 5 | 523 | 7320 | 1504 | 3850 | 4 | 1304 | −200 |
| 3851 | 5 | 528 | 3645 | 1523 | 3876 | 2 | 599 | −924 |
| 3877 | 5 | 531 | 1318 | 1534 | 3880 | 0 | 1318 | −216 |
| 3881 | 5 | 532 | 153 | 1535 | 3888 | 0 | 153 | −1382 |

El recorrido completo abarca 8 217 309 primeros sitios en 4901 máximos. En un contraste exterior al control, comparé cada máximo con `cota` del autor. Coincidieron todos. El 3889 rompe la última desigualdad. En 2477–3888 el 17 y todo corte mayor quedan excluidos, puesto que se podrían completar las clases omitidas hasta el 17.

**Falsación del descuento separado.** Para $b=2477$, $p=23$ y $x=16+23i$, quitar $i\equiv16\bmod17$ e $i\equiv14\bmod19$ borra dos veces en la suma separada el índice 33, sitio 775 de peso 929. El peso restante es $75924-4402-3925+929=68526$, igual a $C_{23}$. Restar las pérdidas mínimas de cada primo por separado, incluso maximizando luego por fila, daría solo 67635. La unión es imprescindible.

## 5. Controles de fallo y límites de la revisión

El control de autor detectó en ambos modos la pérdida del sitio 2520 al variar el último residuo de $A$. Hay dos diferencias entre verificar la prueba y verificar la procedencia o la calibración del programa.

* En memoria permuté los dos últimos residuos de la copia de 1872, de los primos 1867 y 1871. El vector seguía cubriendo y pasó `estructura` del autor. El programa autónomo de ese paquete no coteja el registro histórico con el fichero original. Las copias entregadas sí coinciden exactamente. Mi control compara ambas con sus fuentes y rechaza esa permutación.
* En `coberturas` del autor, si el cambio de la prueba negativa llegara inadvertido al fin del bucle, `require(not negativo, ...)` también terminaría en `VIOLATION:` y código 10. Por sí solos el marcador y el código no distinguirían esa regresión. En las ejecuciones observadas se produjo el rechazo correcto por el hueco en 2520. Mi prueba exige primero datos sanos y después el motivo de cada rechazo. Si falla la calibración, devuelve 1.

Probé 22 alteraciones en el control propio, entre ellas claves repetidas, representantes booleanos o fuera de rango, la omisión de una lista, la sustitución del último residuo de $B$ por cero que descubre 2492, la pérdida de 2254 en 2502, el nuevo primo 3767 mal usado, prefijos duplicados, pérdida de dos primos, una cola que admitiría ternas, una ventana mal agrupada y un descuento duplicado. Las 22 se detectaron por su causa. No alteré archivos del autor.

**Alcance.** Leí las instrucciones de la ronda, el estado v128, el obstáculo, la ficha B-320, su reserva y su relevo. Cotejé sus siete fuentes y las cinco evidencias con el [catálogo](../../../docs/research/priority-state.json), y las 23 huellas del informe con los archivos locales. Leí el informe, el buscador y el verificador de B-320 y procesé los datos completos. Leí los argumentos de B-306, B-308, B-313, B-314, B-315 y B-316 y los dictámenes de [B-308](../lectura_once308/informe.md), [B-313](../lectura_tramos313/informe.md) y [B-314](../lectura_cuatro314/informe.md) para el empalme. Reproduje los controles de los antecedentes indicados abajo sin repetir sus dictámenes. De B-315 usé el control breve y el primer prefijo, sin repetir la exhaustividad global. La lectura del diario, los intentos y el resto de los relevos fue parcial y ceñida al encargo. No ejecuté Lean ni revisé las fuentes privadas de Ameztoy.

**Crédito.** Las 193 listas y las pruebas examinadas son de `buscar_trece`, lote 205. La [nota del 27](../../prior_work/parciales-27.md) es mi fuente indirecta sobre los precios de David Balsa y Juan Beltran, los tramos entre primos de Beltran y el testigo de Iban Ameztoy en 2477. El descuento y el saldo proceden de B-306 y B-308, el análisis de grados de B-316 y la comparación de terminaciones y Jacobsthal de B-315. La prueba por omisión y el refinamiento de ventanas del §3 son contrastes del lector.

**Siguiente ensayo.** Para pasar de 3727 a 3719 desde $A$ o $B$, explorar tríos de bajos y recalcular la pérdida privada en la intersección. En la ganancia de cada clase habría que admitir la recuperación de los privados de las otras dos. Quedan sin determinar aquí los cortes exactos en 2503–3726, 3728–3732 y 3740–3760. Una cota sobre cambios desde un testigo no excluye otros prefijos. Estos certificados finitos no deciden ninguna parte asintótica del #688 ni mejoran la cota $1/e$. La decisión sobre el estado corresponde al orquestador.

## 6. Reproducción y huellas

Base `92af7f04d7ac5a2c4e5701f6a428a2a345a69630`. Rama `r20/lectura_trece320` en `6a5ba1ed9b358a9cc705bdde698c094633484e47`, versiones 128/14/264, sin remoto. Al inicio coincidía con `main`. En el cotejo posterior con `main` en `0ce5f9eadf65664a064bf2c1c2b2a2c31a566273`, versiones 128/14/265, no habían cambiado las fuentes ni el relevo de B-320. Se había incorporado B-326 con una lista distinta para 2502, ajena a este dictamen. Desde la integración de autor `db236db1e005a438eb5d39e5ae449918dbde297c` solo se añadió al paquete el recibo de comprobación. Linux x86-64, Python 3.12.14 y GNU g++ 14.2.0. Comandos desde la raíz.

~~~sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 2097152
g=research/reviews/lectura_trece320/control.py
d=research/packets/buscar_trece
python3 tools/verification/packet_gate.py lint-verifier "$g" --strict-warnings
for extra in '' --completo; do
    for modo in '' -O; do
        time python3 $modo "$g" $extra
        rc=0
        time python3 $modo "$g" $extra --self-test || rc=$?
        test "$rc" -eq 10
    done
done
for modo in '' -O; do
    time python3 $modo "$d/verificar.py"
    rc=0
    python3 $modo "$d/verificar.py" --self-test || rc=$?
    test "$rc" -eq 10
done
python3 experiment.py
python3 research/packets/testigos_once/verificar.py
python3 research/packets/once_trece/verificar.py --detalle
python3 research/packets/cuatro_trece/verificar.py --detalle
python3 research/packets/intermedio_siete/verificar.py
python3 tools/verification/packet_gate.py check --packet-dir "$d" --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

El control independiente usa solo Python estándar. Con límite de 2 GiB y sin optimización o con `-O` tardó 2,630 y 2,884 segundos de reloj, respectivamente. Ambos modos devolvieron 0. La opción `--completo` añade el recorrido de primeros sitios sin descuento y los máximos comunes divisores de los cuatro bloques enteros. Tardó 7,020 y 8,282 segundos. Los cuatro ensayos adversarios terminaron con código 10 y escribieron la línea negativa en la salida estándar.

~~~text
CONTROL_OK B-320 listas=193 tamaños=1412+136 terminaciones=24!,49!,96!,98! cambios=2 solo h=0 saldos=18 descuento=4901 ordinario
CONTROL_OK B-320 listas=193 tamaños=1412+136 terminaciones=24!,49!,96!,98! cambios=2 solo h=0 saldos=18 descuento=4901 completo
VIOLATION: 22 alteraciones rechazadas por su causa
~~~

El control de autor dio 0 en 4,421 y 3,255 segundos y 10 en sus dos mutaciones. Pasaron los controles del empalme, el examen estático y el cotejo del recibo, sin errores ni avisos. Pasaron `git diff --check`, el examen de espacios de cada fichero nuevo frente a `/dev/null` y el control local de archivos públicos. En una comprobación separada regeneré los datos compilando `buscar.cpp` con `g++ -std=c++17 -Wall -Wextra -pedantic`, primero con `-O3` y después con `-O2 -fsanitize=undefined -fno-sanitize-recover=all`. Cada ejecutable temporal produjo exactamente los 359 925 bytes de `testigos.json`. La prueba de existencia usa los residuos y no presupone que los ensayos fallidos del buscador agoten las posibilidades.

SHA-256 de las entradas principales y del control independiente. La última huella corresponde a la lista de diez listas de $C_p$ en el orden de las tablas y de primos crecientes, serializada con `json.dumps(..., separators=(",",":"))` en UTF-8 sin salto final.

~~~text
65d8822844fdf89ae08f9bd99c55a8a238e6367c3baee17ab1593e7bbdcdb17b  research/packets/buscar_trece/informe.md
5ab4c1efd1f1357a9428a505c7c6edbce3a2e43160c82337ef276d30a22a9ae8  research/packets/buscar_trece/verificar.py
8b9f29520f205dd7e12aef183c7c4e58d334f6ccd838b3b699b0ff30ca7cc308  research/packets/buscar_trece/buscar.cpp
b562c01fdd17d2ce1b4f3ba743773f74df6313fcb7d722ab0081ac3bfa12af70  research/packets/buscar_trece/testigos.json
58300b01717490438f5e810a17f8ac9a572b800287bd8b285ee4dee494bdbdb2  research/packets/buscar_trece/referencias.json
7b8448ef7c7728e01c87d1f39f2f34347661c8e96634c7a28085ab4b23129899  research/packets/buscar_trece/gate0_receipt.json
4fec26d71f062353307df892016dc87f653c942fcedd63622f6de412542f4dd0  research/packets/intermedio_siete/734.json
dc9ac4806209e5f6d13478da0b17626040dfb940bd2c91340bfcd9bc6794db4d  research/packets/testigos_once/testigos.json
5b9f25db7ed0d0aae0d113fa67bee63352957e387e9ba79cd122589dc98341cb  research/packets/once_trece/datos.json.xz
1775c8adaec273b4ef3ff92dc146545209c0c1c7d1fa098944d17458963bdbee  research/packets/cuatro_trece/datos.json.xz
307b4c66137c6e3b8c3480e370adee9fb02e74465bccc80cf9f91b0c60d2da3d  research/reviews/lectura_trece320/control.py
db5b63149ae3133eeb721e23028543cf52064e07662cf18f404ee88ead69cc21  máximos de filas
~~~
