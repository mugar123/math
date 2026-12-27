# B-62 · Cierres no colineales simultáneos

Codex, determinantes. 26 de diciembre de 2026. Argumento en prosa para revisión.

**Resultado.** Con residuos aleatorios, con probabilidad tendente a uno, una sola tabla de tamaño $\gg n$, con a lo sumo un registro por entero, admite más de $n^{0.028}$ cierres no colineales por consulta, simultáneamente para todas las ternas y orientaciones, incluso prescribiendo tres segmentos de llegada independientes de longitud $n^{0.9965}$. Se pueden plantar además $ \lfloor n^{0.05}\rfloor^2$ filas completas que comparten los dos conjuntos de etiquetas. Dentro de una cuadrícula de una de esas filas pueden exigirse alternativas diferentes para todas las ternas y una malla de segmentos a la vez.

Si existiese un perfil con $W=o(n)$, una modificación de coste $o(n)$ permitiría lo mismo para los aciertos aritméticos de todas las ternas, conservando una tabla que cubre casi todas las parejas. Para exigir que los propios cierres pertenezcan a esa tabla doy una condición adicional de grado en §6. **Queda abierta la pérdida lineal.** El ejemplo aleatorio tiene pérdida lineal y el bloque plantado pesa $o(n)$.

## 1. Qué se cuenta

Escribo $u=0.369$, $v=0.370$, $\ell=0.9965$, $\delta=0.00025$. Hay cuatro conjuntos disjuntos de primos entre $n^u$ y $n^v$, cada uno de suma recíproca acotada superior e inferiormente por constantes positivas. Basta esta hipótesis de tamaño, que cumplen las cuatro franjas de exponentes fijos y anchura positiva por Mertens. Los llamo A,Q,R,S en cualquier permutación. Cada primo tiene un residuo, acertar en x significa tener ese residuo módulo el primo. Una tabla consiste en registros $(P,q,r,s;y)$ de cuatro aciertos en $1\le y\le n$, sin repetir una pareja de etiquetas en un mismo entero. Tres etiquetas determinan a lo sumo un registro porque $3u>1$.

Una consulta fija q, tres $r_i$ distintos, tres enteros $x_i$ distintos y tres intervalos enteros de longitud $\lceil n^\ell\rceil$ dentro de $[1,n]$. Busca P distintos y registros $(P,q,r_i,s_i;y_i)$ en los intervalos respectivos. No hacen falta hipótesis de acierto en $x_i$ para el recuento probabilístico. Al aplicarlo a una esquina tomamos sus verdaderas etiquetas, excluimos el p inicial y podemos evitar los tres enteros iniciales. El determinante que imponemos es
$$
 |\Delta|=|(x_1-x_0)(y_2-y_0)-(x_2-x_0)(y_1-y_0)|
 \gg n^\ell \max_{i,j}|x_i-x_j|.
$$
En efecto, en la forma lineal en y, desplazamos el punto medio de la coordenada con mayor coeficiente absoluto un $30\%$ de la longitud en el sentido que aumenta el valor absoluto. Un error de hasta el $3\%$ en cada coordenada deja margen del $21\%$. Dentro de estas tres cajas se pueden elegir tres subintervalos disjuntos de longitud $\lfloor n^\ell/200\rfloor$ que eviten los tres x. Por ejemplo se escogen sucesivamente, descartando los puntos prohibidos y los intervalos ya usados, cuyos complementos tienen a lo sumo seis componentes. Los redondeos son inocuos al crecer n.

Para $x_i=x_0+pq k_i$ con $(k_0,k_1,k_2)=(0,h,k)$, el entero
$$
 d=\Delta/(p q^2)=P\left(h\frac{y_2-y_0}{qP}-k\frac{y_1-y_0}{qP}\right)
$$
es no nulo, de módulo a lo sumo $2n^{2-3u}< n^{3u}$. Cada valor absoluto identifica a lo sumo dos P, incluso comparando distintas ternas con esta normalización. Para m alternativas distintas de una terna hay al menos $m/2$ valores absolutos y su mínimo común múltiplo es al menos $n^{um}$. La coprimalidad y el tamaño especial de h,k de la ficha no hacen falta.

## 2. Media para una orientación con datos arbitrarios

Se fijan arbitrariamente las clases de q y de los tres $r_i$. En cada subintervalo del §1 los candidatos forman una progresión
$$
 y_i=b_i+q r_i t_i,\qquad 0\le t_i<L_i,\qquad
 n^{a}\ll L_i\ll n^b,\quad a=\ell-2v=0.2565,\quad b=\ell-2u=0.2585.
$$
Llamo $C_P$ al número de ternas con las tres y iguales módulo P. Como $L_i<P$, cada residuo favorable corresponde a una única terna. Para cualquier conjunto $\mathcal P\subseteq A$ vale uniformemente
$$
 \sum_{P\in\mathcal P}\left|C_P-\frac{L_0L_1L_2}{P^2}\right|
 \ll n^{3v-2u}\log^3 n. \tag{1}
$$

En efecto, sea $f_i$ el indicador de la progresión reducida módulo P y $\widehat f_i(m)=\sum_z f_i(z)e^{-2\pi imz/P}$. Por ortogonalidad $C_P=P^{-2}\sum_{m_0+m_1+m_2=0}\prod_i\widehat f_i(m_i)$. Centramos $j_i=m_i q r_i\bmod P$ en $[-P/2,P/2]$. El término cero es el principal y la suma geométrica da para los restantes factores la cota $L_i$ si $j_i=0$ y $\min(L_i,P/(2|j_i|))$ en otro caso. Toda frecuencia admitida cumple
$$
 P\mid J=j_0 r_1r_2+j_1r_0r_2+j_2r_0r_1.
$$
Para evitar el posible cero entero de J cuando $P>r_i$, separamos dos casos.

* Si $J\ne0$, cada vector aparece para $O(1)$ primos, por $|J|\le 3 n^{3v}$ y $P\ge n^u$. La suma de los mayorantes por coordenada sobre todos los índices posibles es $O(n^v\log n)$. Dividiendo por $n^{2u}$ resulta (1) para esta parte.
* Si $J=0$, por reducción módulo $r_i$ se tiene $j_i=r_i z_i$ y $\sum z_i=0$. Hay al menos dos coordenadas no nulas, cada una con suma de mayorantes $O(n^{v-u}\log n)$ sobre los múltiplos no nulos. Para la tercera se puede usar $O(n^b+n^{v-u}\log n)$ incluyendo el cero. Incluso sumando sobre $n^v$ primos y olvidando la ecuación entre los z, la contribución es $O(n^{v-2u+2(v-u)+b}\log^3 n)$, menor que (1).

Con residuos independientes uniformes de P, el número de éxitos tiene media
$$
 \mu=L_0L_1L_2\sum_{P\in\mathcal P}P^{-3}+O(n^{3v-3u}\log^3 n). \tag{2}
$$
Para suma recíproca $\gg n^{-\delta}$ el principal es $\gg n^{3a-2v-\delta}=n^{0.02925}$ en orden inferior y el error tiene exponente $0.003$. Para la familia completa el principal está entre constantes por $n^{0.0295}$ y $n^{0.0375}$ respectivamente. Los indicadores son independientes al condicionar las cuatro clases iniciales. La cota de Chernoff da error relativo $o(1)$ con probabilidad $1-o(1)$ simultáneamente para las consultas, pues hay solo un número polinómico de ellas y se puede tomar error relativo $1/\log n$. También se aplica a intervalos originales sin recorte. Para la cota inferior con determinante grande usamos los recortados.

Hay una versión útil al prohibir hasta $n^{0.1}$ candidatos individuales por coordenada. Cada candidato prohibido se compara con cada candidato de otra coordenada. La diferencia es no nula por separación y tiene a lo sumo dos divisores primos de la banda. Se eliminan así a lo sumo $O(n^{0.1+b})$ primos, con $0.1+b=0.3585<u-\delta$. Los restantes conservan la suma recíproca exigida. Las prohibiciones deben estar fijadas antes de sortear las clases P.

## 3. Una tabla para todas las consultas

Demuestro primero la afirmación con todos los residuos independientes uniformes. En cada familia se puede reservar un subconjunto para P de suma recíproca $\gg n^{-\delta}$ y tres subconjuntos disjuntos para el papel de S con esa misma cota, reutilizables entre consultas. Al cambiar papeles solo se requiere independencia entre familias distintas. En el caso completamente aleatorio se pueden usar proporciones constantes. Para cada entero se elige independientemente una etiqueta uniforme entre sus aciertos en cada familia, y se escribe el registro si están las cuatro. Con probabilidad $1-o(1)$ todos los grados por familia son $\le B=\lceil 10\log n\rceil$, por la cota $(eC/B)^B$ para suma de Bernoulli de media acotada por C y unión sobre los enteros.

Fijada una consulta, tras §2 tomamos una colección de éxitos P con todos los y distintos. Cada entero aparece a lo sumo B veces por el grado en A, así que basta la selección codiciosa que pierde un factor $3B$. Conservamos exactamente $m=\lfloor n^{0.02925}/\log^2 n\rfloor$ éxitos. Hasta aquí solo se han usado Q,R,A. No condicionamos la familia S a la cota de grado al hacer su sorteo.

Para cada $i=0,1,2$ en orden, con la reserva i de S se pide un acierto en la coordenada i de las ternas aún vivas. Se excluyen de la reserva los primos divisores de alguna diferencia entre los $3m$ enteros originales. Cuestan $O(m^2 n^{-u})=o(n^{-\delta})$ de suma recíproca. Quedan etiquetas que solo pueden acertar en uno de esos enteros. Con t ternas vivas cada primo s de la reserva útil acierta en la lista de t posiciones con probabilidad $t/s$, y condicionado al acierto elige una posición uniforme, independientemente de los otros primos. Con probabilidad de fallo $\exp(-\Omega(t n^{-\delta}))$ hay al menos $\lfloor c t n^{-\delta}\rfloor$ aciertos para cierta constante pequeña $c>0$. Entre esos primeros lanzamientos, mientras no se alcance la mitad de t posiciones ocupadas, la probabilidad condicional de posición nueva es al menos $1/2$. Por comparación con ensayos independientes de parámetro $1/2$ (usar uniformes independientes para cada decisión) y Chernoff quedan $\gg t n^{-\delta}$ posiciones distintas salvo el mismo tipo de error. Se escoge una etiqueta testigo por posición. Las tres reservas dan testigos todos diferentes. Quedan $\gg n^{0.0285}/\log^2 n$ ternas.

Condicionados ahora todos los residuos con grados acotados, la elección de tabla conserva los tres registros de una de esas ternas con probabilidad al menos $B^{-12}$, independientemente entre ternas por disjunción de enteros. Otra aplicación de Chernoff da más de $n^{0.028}$ éxitos, incluso descontando cualquier p inicial. En cada fase los fallos para una consulta son menores que cualquier potencia inversa, además del único evento global de grados. La unión sobre todas las consultas prueba simultaneidad. No se supone independencia entre consultas.

La tabla tiene $\gg n$ registros con alta probabilidad. En cada entero las cuatro probabilidades de acierto son al menos $1-\exp(-\sum 1/p)$ en su familia y se multiplican. Cambiar una clase cambia el tamaño de la tabla a lo sumo en $2(n/p+1)$. La suma de cuadrados de esas cotas es $O(n^{2-u})$ por la suma recíproca acotada, de modo que basta la desigualdad de diferencias acotadas. En particular $W\gg n$, pues cada registro requiere cuatro aciertos.

## 4. Filas completas que se cruzan y cuadrículas

Elegimos $A_0\subset A,Q_0\subset Q$ de tamaño $\lfloor n^{0.05}\rfloor$ cada uno y les damos clase cero. Plantamos **todos** los múltiplos de $pq$ para $p\in A_0,q\in Q_0$ en $[1,n]$. Son disjuntos entre filas por $3u>1$. En cada entero plantado se asignan un r y un s nuevos de sus respectivas familias, con el residuo de ese entero. Hay $O(n^{0.1+1-2u})=O(n^{0.362})$ enteros plantados, por lo que sobran etiquetas. En R,S apartamos previamente una fracción de suma recíproca positiva para estas asignaciones, dejando otra fracción positiva libre. Las asignaciones son inyecciones uniformes en los conjuntos apartados, independientemente para R y S. Todas las clases sin asignar se sortean independientemente como en §3.

La cota de grados sigue valiendo aumentando B a $40\lceil\log n\rceil$. En A,Q hay a lo sumo dos divisores primos de cada entero. Para un entero fijo y en R o S hay a lo sumo una asignación plantada en y. En cualquier otro paso hay a lo sumo dos primos que dividen la diferencia con y entre $\gg n^u$ opciones restantes. La probabilidad condicional de acierto es $O(n^{-u})$ y hay $O(n^{0.362})$ pasos, de modo que basta comparación binomial. Las reservas para §3 se toman solo de los conjuntos libres previamente separados de los plantados.

En enteros plantados se obliga al registro designado. Para cada consulta en que **ninguna** pareja fija $(q,r_i)$ sea una pareja de $A_0\times Q_0$ en algún orden, cada progresión candidata encuentra a lo sumo un entero por fila plantada, por tres etiquetas distintas. Usamos las prohibiciones de §2 y el resto de §3 sin cambios. Al condicionar las plantaciones y las clases de las familias fijas, las reservas de las otras dos familias siguen independientes. El tamaño de la tabla sigue siendo $\gg n$ por los aciertos de las cuatro familias libres fuera de los enteros plantados. La excepción de parejas es necesaria para este argumento porque una fila completa ya tiene sus dos etiquetas restantes fijadas. En las cuatro orientaciones solicitadas de **cualquier terna de una fila plantada**, la pareja fija contiene una etiqueta de R o S y no hay excepción. Las etiquetas vecinas de posiciones distintas son distintas.

En particular, en cada intervalo completo de longitud $F=\lceil n^{0.997}\rceil$ de esas filas están todas las $T=F/(pq)+O(1)$ posiciones. Para $N=\lfloor n^{0.001}\rfloor$, $H=\lfloor T/(4N)\rfloor$ y h,k coprimos en $[H/2,H]$ (por ejemplo dos consecutivos), los índices $b'+ih+jk$ con $0\le i,j<N$ y $0\le b'<T/2$ caben y son distintos, ya que $H/2>N$ para n grande. Se tiene esto para **todas** las elecciones admisibles.

Dentro del intervalo caben $J_*=\lfloor n^{0.0004}\rfloor$ segmentos disjuntos de longitud $\lceil n^\ell\rceil$, que pueden repartirse de forma regular. Fijada una cuadrícula, para todas sus ternas ordenadas distintas, las cuatro orientaciones y todos los triples de segmentos se pueden elegir $\lceil n^{0.020}\rceil$ alternativas por consulta sin repetir ninguna etiqueta alternativa, testigo de la cuarta familia ni entero de llegada en toda esta selección. Son $O(N^6 J_*^3 n^{0.020})=O(n^{0.0272})$ elecciones. En la lista de una consulta cada etiqueta libre y cada entero aparece una sola vez, así que los usos previos excluyen $O(n^{0.0272})$ opciones de más de $n^{0.028}$. Las etiquetas libres son de reservas ajenas a las plantaciones. También se puede evitar la repetición de $|d|$ por §1. El mismo argumento funciona para una colección de hasta $\lfloor n^{0.0005}\rfloor$ cuadrículas, incluso en distintas filas, pues $0.0272+0.0005<0.028$. La tabla es la misma para todas las colecciones. La elección sin repeticiones se hace de nuevo para cada colección.

## 5. Qué se conserva al perturbar residuos arbitrarios

Separamos en cada familia reservas de suma recíproca $\asymp n^{-\delta}$, cada una dividida en tres partes comparables. Esto es posible acumulando primos porque cada sumando es $\le n^{-u}$. Solo se vuelven a sortear los residuos de las reservas. Para toda consulta, incluso con etiquetas fijas de reserva, condicionamos las dos familias fijas y aplicamos §§2–3 hasta antes de elegir registros, con P y los tres s de las reservas correspondientes. La cota logarítmica solo se necesita para los grados de reserva. Resultan simultáneamente más de $n^{0.028}$ alternativas de **aciertos**, con todos los testigos y enteros diferentes en cada lista. También se aplica la selección conjunta del §4 para pequeños conjuntos de cuadrículas, evitando sus etiquetas iniciales por descarte. Aquí no se afirma que las distintas listas hayan sido inscritas en una tabla común.

El total de incidencias movidas, contando las antiguas y las nuevas, es $O(n^{1-\delta}+n^v)$, luego W cambia en $o(n)$ por la desigualdad triangular. Por tanto, si existiera una sucesión con $W=o(n)$, existiría otra con esa propiedad y los cierres aritméticos universales anteriores. Una cota $o(n^{0.020})$ para casi todas las esquinas de esa sucesión no puede deducirse solo para los aciertos brutos salvo que se excluya ya la propia sucesión.

## 6. Compatibilidad con una tabla casi completa

Doy aquí los detalles de la hipótesis de densidad. Supongamos $W=o(n)$ para el perfil original, donde W cuenta el exceso de la banda, y que las cuatro sumas recíprocas tienden a una misma constante positiva. Podemos trabajar solo con las cuatro familias porque al quitar etiquetas W no aumenta. Sean D su grado conjunto, $d_U$ los grados por familia, $g_U=(d_U-1)_+$ y $a_U=\sum_{p\in U}1/p$. Por CRT cada pareja distinta tiene $n/(pq)+O(1)$ posiciones. Así $\sum D^2=O(n)$, $\sum g_U^2\le n a_U^2+O(n^{2v})$, y $\sum g_U g_V\ge n a_Ua_V-O(n^{2v})-W$ para familias distintas, pues $d_Ud_V-g_Ug_V\le(D-1)_+$. Por expansión $\sum(g_U-g_V)^2=o(n)$. En $D\ge2$ hay $o(n)$ puntos, por lo que también $\sum_{D\ge2}(d_U-d_V)^2=o(n)$.

En cada entero retenemos en cada familia tantas etiquetas como el mayor impar k que quepa en los cuatro grados, o cero si falta alguna. Para k positivo emitimos los índices $(i,j,i+j,i+2j)$ módulo k para todos i,j. Los seis determinantes de pares son unidades por imparidad, así que se usa cada pareja retenida una vez. En $D\ge2$ cada $d_U-k$ se acota por uno más la suma de diferencias absolutas entre grados, y su suma de cuadrados allí es $o(n)$. Por Cauchy con D, el déficit de cada pareja de familias $\sum(d_U d_V-k^2)$ es $o(n)$. Este argumento se aplica al perfil perturbado. En intervalos completos de tamaño F, ponderando por número de posiciones de fila, el déficit relativo medio es $o(1)$ porque el último intervalo cuesta $O(F+n^{2v})$. Al elegir b' uniformemente como en §4, cada posición de una cuadrícula tiene probabilidad $O(1/T)$ de caer en cualquier índice dado, incluso con h,k fijos. Por tanto en casi toda fila ponderada hay cuadrículas de densidad $1-o(1)$ con la esquina inicial ocupada. Los cierres de §5 valen para sus ternas ocupadas.

**Versión con cierres inscritos bajo una condición adicional.** Si en el perfil inicial $D(y)\le n^{0.0013}$ en todo entero, la perturbación puede hacerse de modo que una tabla con esos mismos déficits $o(n)$ tenga más de $n^{0.020}$ cierres inscritos por consulta con q y los $r_i$ fuera de las reservas.

En efecto, partimos de la tabla inicial y retiramos los registros que usan alguna reserva. Cuestan $o(n)$ contando parejas por CRT con una etiqueta en la reserva. Retiramos luego todos los registros en enteros con algún acierto nuevo de reserva. El coste esperado de este segundo paso es $O(n^{1-\delta})$ por la probabilidad en cada entero, ya que la tabla inicial estaba fijada. Por Markov es $o(n)$ con alta probabilidad. En esos enteros liberados se sortea independientemente una de las 24 permutaciones de familias. Para los puestos Q,R se elige uniformemente un acierto fuera de la reserva por familia y para A,S uno de reserva por familia. Si falta alguno se deja vacío. La tabla respeta la unicidad de parejas y el total de apariciones CRT de cada pareja de familias solo ha cambiado en $O(n^{2v})$ por el término de redondeo, luego el déficit sigue siendo $o(n)$.

En cada lista del §3 antes de la selección de registros, con $\gg n^{0.0285}/\log^2 n$ ternas disjuntas, la probabilidad de conservar las tres filas de llegada es al menos
$$
 (24 B^2 n^{2\cdot 0.0013})^{-3}.
$$
Aquí B acota solo los grados nuevos de reserva. La media tiene exponente $0.0285-6\cdot0.0013=0.0207$ salvo logaritmos. Chernoff y unión dan el resultado. Casi todas las posiciones de la tabla inicial sobreviven y sus etiquetas son externas a las reservas. No se afirma que una poda posterior conserve estas listas.

La hipótesis del máximo no se deduce del segundo momento anterior. En general la elección simultánea de q y r en un entero con muchas etiquetas puede costar demasiado. Tampoco se ha probado que todas las filas de la tabla aleatoria de §3 tengan densidad cercana a uno. Estos son los límites de la transferencia. La cantidad de determinantes, su separación de cero, la distribución en segmentos y el uso de una tabla común en bloques de filas por sí solos admiten el modelo construido.

## 7. Control

Ejecutar por separado con Python 3 en este directorio.

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El negativo obliga al error de Fourier a ser cero ante la primera caja con media no entera. Se espera VIOLATION: y código 10. El normal debe terminar con CONTROL_OK y código 0. Las decisiones son enteras o racionales. Se comprueban los márgenes de exponentes, 3888 comparaciones de intersecciones literales con el mayorante de Fourier para las seis permutaciones de 7,11,13, ocho primos de 17 a 43, tres juegos de longitudes y 27 traslaciones. Se prueban la divisibilidad de frecuencias, incluidos ceros enteros, y la multiplicidad para ternas de primos de 17 a 37 e índices entre −8 y 8. Se recorren 19440 extremos de cajas para los determinantes, las distribuciones de ocupación hasta cinco posiciones y seis lanzamientos y los 256 subgrafos de triples binarios para la selección codiciosa.

Son controles locales. No certifican las conclusiones asintóticas. No he efectuado auditoría global, lean_gate ni revisión entre familias. Las dos preguntas originales siguen abiertas.

En la ejecución local el negativo devolvió 10 con diferencia $265/289$, el normal devolvió 0 con CONTROL_OK y se recorrieron 756 apariciones de frecuencia no nula con numerador entero cero. Tanto packet_gate run (1,371 s con límite de 2 GB) como packet_gate check dieron PASS para el control local y su recibo.
