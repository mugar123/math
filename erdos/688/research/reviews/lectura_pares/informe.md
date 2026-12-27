# B-222 · Revisión de las parejas de huecos en la mitad superior

**Dictamen de `lectura_pares`, 26 de diciembre de 2026.** Sin objeción matemática a (1), (2), (3), a las dos filas simultáneas ni al desplazamiento del corte del [informe de B-222](../../packets/paresfinales/informe.md). Revisé la prueba escrita y el [certificado](../../packets/paresfinales/verificar.py) del orquestador. El [control independiente](control.py) vuelve a acotar ambas integrales con enteros y racionales. Es una segunda lectura por otro agente de IA de la misma familia. No ejecuté Lean.

## 1. Qué se ha comprobado

La pregunta inicial era si los pesos de posición obligaban a usar **parejas disjuntas de huecos con pasos primos distintos** y si una asignación de testigos elegida de antemano podía eludir alguna de las dos cotas. Busqué primero un reparto que se rompiera al restringir las bandas. Después reconstruí la cuenta de pesos y rehice las dos integrales sin usar las rutinas del autor. Fijé como criterio de cierre la comprobación de las dos desigualdades uniformes y los umbrales estrictos, o aislar el primer fallo mediante un contraejemplo.

En `Erdos688Prop` de [RealBridge.lean](../../../RealBridge.lean) se elige una única función de residuos y, para cada entero $1\le i\le n$, se permite cualquier primo testigo con $n^c<p\le n$. El [cotejo del enunciado](../../statement_checks/parte-II.md) precisa los cuantificadores y el supremo. Para B-222,
$$
L=\log n,\qquad Q=n/L,\qquad c=1/e+\xi/L,\qquad y=n^c=e^\xi n^{1/e},
$$
con $\xi$ fijo y $n$ tan grande que $y<n/2$. La banda inferior es $y<p\le n/2$. El primo $n/2$, si existe, queda allí. El primo $n$, si existe, se conserva en la banda superior y puede aportar un punto. La elección de todas las clases puede ser conjunta y depender de $n$.

| Afirmación de B-222 | Dictamen y alcance |
|---|---|
| (2) y (3) | Válidas para cada $\xi$ real fijo, $1/2<\beta\le1$ fijo y perfil fijo como en §2, uniformemente en todas las clases y repartos indicados. Se conservan $mW_T^-$ y $N_0$ con signo positivo. |
| (1) y sus dos variantes | Para $\xi=0$ y todo $n$ suficientemente grande, las cantidades de huecos en unidades $Q$ superan respectivamente $0{,}53728$, $0{,}45728$, $0{,}25357$ con los complementos de banda indicados en §6. |
| Tabla de parejas | Para toda sucesión $n\to\infty$ con $\xi=0$ y $V/Q\to0$, a partir de cierto índice **cada** reparto completo de los puntos cubiertos de $H$ contiene a la vez más de $0{,}03728Q$ y $0{,}00357Q$ parejas respectivamente. Se puede imponer la condición de peso. En cobertura exacta hay un umbral de $n$ común. |
| Localización y porcentajes | Válidos con los extremos publicados. Más del $8{,}87$ % y del $1{,}42$ % en cada banda y más del $7{,}45$ % respecto de toda la mitad superior para la primera cuenta. Las dos cuentas pueden anidarse. |
| $\xi=-0{,}0417/e$ | Aún se deduce una cantidad positiva en escala $Q$ de parejas para el primer perfil con $V=o(Q)$. El cambio de exponente es de orden $1/L$. |
| Efecto sobre el #688 | Condiciones necesarias en el corte crítico y sus desplazamientos indicados. Quedan abiertas la existencia de las coberturas, el orden del supremo y su límite. |

## 2. Peso, solapamiento y restricción de un mismo reparto

Sea $P$ el conjunto de primos de $(y,n]$, $T=P\cap(n/2,\beta n]$ y $H_T$ el complemento en $I=\{1,\ldots,n\}$ de las clases elegidas para $P\setminus T$. Para $i\in I$ escribo $d_i$ para el número de esas clases que contienen a $i$, $w_i=f(i/n)$, $w(S)=\sum_{i\in S}w_i$ y $W_T^-=\sum_i(d_i-1)_+$. Con $0\le m=\min f\le f\le1=\max f$, $f$ continua lineal por tramos y $A=\int_0^1f$, hay una identidad finita
$$
 w(H_T)=w(I)-\sum_i d_iw_i+\sum_i(d_i-1)_+w_i.
$$
Cada clase de $p\le n$ da una progresión de paso $p/n$ en $[0,1]$. El máximo continuo $M_f(p/n)$ permite incluso empezar en cero y por ello sirve de mayorante. Con $C_\beta=1$ en $(1/2,\beta]$ y $C_\beta=M_f$ fuera,
$$
 |H_T|\ge w(H_T)
 \ge w(I)-\sum_{p\in P} C_\beta(p/n)+|T|+mW_T^-.                     \tag{a}
$$
El pago de una unidad por cada primo de $T$ se cancela exactamente al sumar $|T|$. No se supone que una clase de dos puntos pese a lo sumo uno.

Si $E_p\subset H_T$ son fibras de puntos asignados sin repetición a sus testigos $p\in T$, cada una tiene tamaño a lo sumo dos, pues $2p>n$. Si hay dos puntos su diferencia positiva es $p$. Así, con $V_T$ puntos sin asignar y $N_0$ fibras vacías,
$$
 w(H_T)\le V_T+|T|-N_0+
      \sum_{p\in T,\ |E_p|=2}\big(w(E_p)-1\big)_+.                    \tag{b}
$$
Una fibra no vacía aporta como máximo una unidad más ese sumando, y cada sumando pertenece a $[0,1]$. Si se omiten testigos voluntariamente, los omitidos se cargan a $V_T$. La suma, llamada $B_T(f)$, queda acotada por el número de parejas que superan uno. Las diferencias no se repiten porque hay una sola fibra por primo. Que un punto reciba un testigo no implica que ninguna otra clase lo cubra.

En adelante, $H_{\beta}$ abrevia $H_T$ con $T=P\cap(n/2,\beta n]$. Para la aplicación simultánea tomo $H=H_1$ y fijo **cualquier** reparto completo de los cubiertos de $H$. Al pasar a $H_T\subset H$, cada punto cubierto de $H_T$ tiene todos sus testigos en $T$. Se intersecta cada fibra con $H_T$ y se conserva $V_T=V$. Una pareja de la restricción ya era pareja en el reparto original por la cota de tamaño dos. El argumento vale en paralelo para ambos $T$ y no necesita ninguna independencia entre clases.

El sentido inverso fallaría. En $n=13$ elijo residuos $0,0,1,1,2$ en los primos $3,5,7,11,13$. Los cubiertos de $H$ son $1,2,8$. Asigno $1,8$ al 7 y $2$ al 13. Para $\beta=3/4$, el 11 cubre el 1 fuera de $T$ y en la fibra del 7 solo queda el 8. Este ejemplo impide sustituir la restricción por la mera eliminación de los primos exteriores. El modo alterado del control ensaya precisamente esa sustitución.

El [criterio de B-109, §4](../../packets/huecosaltos/informe.md) se recupera directamente. Si $\nu$ es la máxima cantidad de parejas disjuntas con colores primos diferentes en $H$ usando la mitad superior $P'$, una cobertura implica $|H|\le |P'|+\nu$ por contar las fibras dobles. Recíprocamente, tras elegir $\nu$ parejas quedan $|H|-2\nu\le |P'|-\nu$ puntos, cubribles uno a uno. B-222 fuerza cuotas dentro del propio reparto. No usa el modelo aleatorio de B-109.

## 3. Del intervalo discreto a la integral

Uso el teorema clásico de los números primos en la forma $\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)$, la misma entrada externa que en [B-106, §2](../../packets/perfil/informe.md). Para $y=e^\xi n^{1/e}$ se cumple $\log y\asymp L$ y $y/n\to0$. La suma parcial entre $y$ y $n$ da
$$
 \sum_{y<p\le n}\frac1p
 =\int_y^n\frac{du}{u\log u}+O_\xi(L^{-2})
 =1-\log(1+e\xi/L)+O_\xi(L^{-2})
 =1-e\xi/L+O_\xi(L^{-2}).
$$
Los extremos del resto cuestan $O_\xi(L^{-3})$ y su integral se acota por una constante por $\int_y^\infty du/(u\log^3u)$. Este cálculo respeta el corte inferior estricto.

Para $t>0$ fijo, la red de fase $x$ completa todos los términos de una progresión sin reducir el peso. Al promediar en $0\le x<t$, las sumas tienen media $A/t$. Al comparar la muestra de cada celda de longitud $t$ con la media en ella, el error total está acotado por la variación de $f$ extendida por cero. En particular $M_f(t)-A/t$ está acotado hasta cero. En $[\delta,1]$ hay un número finito de longitudes posibles. Para $k$ términos se puede parametrizar el inicio como $s(1-(k-1)t)$ con $s\in[0,1]$. El máximo sobre $s$ es continuo mientras la longitud sea posible. Por tanto $E(t)=C_\beta(t)-A/t$ es acotada y Riemann integrable en esos compactos, con posibles cortes en recíprocos de enteros y en los extremos de la tarifa.

Para cada $\delta>0$ fijo, por el mismo teorema aplicado en intervalos, $Q^{-1}\sum_{p\in P,\ p/n\ge\delta} E(p/n)\to\int_\delta^1 E(t)\,dt$. Una igualdad de borde aporta a lo sumo $O_f(1/Q)$. Para $\delta<1/2$ el resto de la suma está acotado en valor absoluto por $O_f(\pi(\delta n)/Q)$, de límite superior $O_f(\delta)$. Ahora se hace $\delta\downarrow0$. Definiendo $D_\beta(f)=-\int_0^1 E(t)\,dt$ resulta
$$
 \sum_{p\in P}C_\beta(p/n)
 = A n\sum_{p\in P}1/p + Q\left(\int_0^1 E+o(1)\right)
 = nA-Q(D_\beta(f)+e\xi A+o(1)).
$$
Por variación acotada $w(I)=nA+O_f(1)$, incluso con $0\notin I$. Insertando en (a) y (b) se obtienen (2) y (3). Todos los errores proceden del perfil, la banda y el corte fijados. Se puede tomar un único error para las tres aplicaciones a la vez. B-106 normaliza por el área. En esta adaptación el máximo de cada perfil es uno. El desplazamiento multiplica a $A$.

El recuento por techos se comprueba por la misma transferencia para $\lceil1/t\rceil-1/t$. Su integral de $1/N$ a 1 es $H_N-1/N-\log N$ con $H_N=\sum_{k\le N}1/k$, de límite $\gamma$. Con $\xi=0$ la capacidad de todos los primos es $n+(\gamma+o(1))Q$. Por encima de la mitad se sustrae $(1+o(1))Q$ al retirar los techos de dos, con error a lo sumo uno si $p=n$. Así la cuenta inferior antigua era $(1-\gamma-o(1))Q< (1/2+o(1))Q$ y dejaba sin forzar las parejas de B-109.

## 4. Certificado del autor

**Anclaje y eventos.** Para longitud factible fija, la suma al trasladar una progresión es lineal por tramos. En un máximo se puede escoger un extremo de tramo incluso si hay una meseta. Un término cae entonces en un nudo, incluidos 0 y 1. Completar en ambos sentidos solo añade valores no negativos. La simetría permite reflejar la fase y usar únicamente las anclas izquierdas. La extensión por cero puede saltar en los bordes. El razonamiento por longitud fija evita suponer continuidad de esa extensión.

En coordenadas $T'=Rt$, con alturas $g(X)=DYf(X/R)$ y $D$ el mínimo común múltiplo de los anchos como en §3 del autor, las pendientes son enteras. Para el ancla $X_i$ y el nudo $X_j$ sea $a=|X_j-X_i|>0$. El término correspondiente de índice con valor absoluto $d$ cruza $X_j$ al bajar por $a/d$. Si el nudo está a la derecha, el valor nuevo menos el prolongado es $(s_+-s_-)(a-dT')$, donde $s_\pm$ son las pendientes laterales. A la izquierda cambian ambos signos y resulta lo mismo. Si se entra por un extremo hay que añadir $g(X_j)$ al cambio. El código aplica ambos sumandos. Con $d\le aM/R\le M$, dos fracciones diferentes distan al menos $1/M^2$ en estas coordenadas, por lo que la clave entera preserva el orden. Se comprueba cada empate. Los eventos $R$ y $R/M$ existen gracias a los dos extremos. Las dos fronteras de la tarifa se insertan antes de integrar. Los valores en los puntos aislados no contribuyen a la integral.

**Máximo e integral.** En cada celda abierta se usan las rectas laterales de dentro. El desempate en `top` escoge el primer índice. Si la misma recta maximiza en los dos extremos, domina en la celda. Dos ganadoras diferentes no pueden ser paralelas por el desempate fijo, y se cruzan dentro del intervalo cerrado. Si una tercera las supera en el cruce, las comparaciones en ambos extremos fuerzan una pendiente estrictamente intermedia. Las dos recursiones separan los intervalos de pendientes y terminan. Si ninguna supera a las otras basta la comparación afín en las dos mitades determinadas por el cruce, aun cuando una sea de longitud cero. Para $a/b>c/d$ y valores $m/b,\ell/d$ el trapecio normalizado es
$$
 \frac{(md+\ell b)(ad-bc)}{2R DY\,(bd)^2}.
$$
El programa añade una unidad a la parte entera de $10^{16}$ veces esa fracción. El coste aumenta en $0<\Delta\le10^{-16}$ incluso si la fracción ya estaba en la malla. La banda de coste uno se integra exactamente por su longitud.

**Cola.** Escribo $f=f(0)+F$ en el intervalo cerrado. La simetría da $F(0)=F(1)=0$, así que $F$ se extiende continuamente por cero. Para la parte constante, salvo en $1/t$ entero, el número máximo de términos es $\lceil1/t\rceil$. Al cambiar a $z=1/t$ se obtiene una integral del exceso acotada por
$$
 f(0)\sum_{j\ge M}\int_j^{j+1}(j+1-z)z^{-2}\,dz
 \le \frac{f(0)}{2}\sum_{j\ge M}j^{-2}
 \le \frac{f(0)}{2(M-1)} .
$$
En $t=1/k$, la progresión cerrada puede contener $k+1$ puntos. Esta salvedad afecta al valor puntual, sin alterar la integral.

Para $F$, una rampa de cambio de pendiente $h$ a distancia $s$ del inicio de una celda de anchura $t$ tiene exceso de trapecio $h\,s(t-s)/2$. Se sigue restando $h(t-s)^2/2$ de $ht(t-s)/2$. Las partes afines tienen exceso cero. Los saltos positivos de pendiente de $F$ en coordenadas unitarias suman $R\sum_j|c_j|/(2DY)$ al incluir las pendientes exteriores nulas. Sumando las celdas, dividiendo por $t$ e integrando se obtiene la otra contribución $R\sum_j|c_j|/(32M^2 DY)$. Ambas cotas son superiores para el exceso $M_f-A/t$, de modo que se restan al minorar $D_\beta$. Los 21 términos de `log_lower` tienen el signo adecuado para minorar $A\log M$.

## 5. Reconstrucción independiente del cálculo

Leí las dos tablas literales mediante `ast` tras validar el SHA-256 del programa. La reconstrucción comparte la reducción matemática a fases de nudos. Rehace el cálculo en sentido creciente sin importar funciones del certificado.

1. Se refleja cada tabla, se calcula el área en la mitad izquierda por simetría y se toma como escala $D'$ el mínimo común múltiplo de los denominadores **reducidos** de las pendientes en coordenadas enteras. Para la cola se suman directamente los saltos positivos.
2. En cada semirrecta desde el nudo $X_i$, recorremos los segmentos entre distancias $a<b$. Si las alturas escaladas de un tramo se interpolan por $u+vz$ en la distancia $z$, el término de índice absoluto $d\ge1$ aporta $u+vdT'$ precisamente en $(a/d,b/d)$. Se recorta por $[R/M,R]$ y se dan de alta y de baja los dos coeficientes en los extremos. Solo hay que recorrer $d$ con $dR<bM$. La altura propia está siempre presente. Las fracciones se reducen por máximo común divisor y se ordenan exactamente por un denominador común múltiplo de $1,\ldots,M$ y el denominador de $\beta$. Al final se comprueba que solo queda la altura propia. Se contrastan además 2 100 sumas de fase de A y 378 de B contra la interpolación punto por punto.
3. En una celda normalizada a $[0,1]$ se eligen máximos $i,j$ en el extremo izquierdo y derecho. Si una recta sirve para ambos, su trapecio es exacto. En otro caso se retienen $i,j$ y solo aquellas otras rectas que superan a $j$ en el extremo izquierdo y a $i$ en el derecho. Las descartadas están dominadas en ambos extremos por una misma recta. Si solo quedan dos, y sus diferencias $i-j$ a la izquierda y $j-i$ a la derecha son $u,v$, a la primera recta se le añade un triángulo de área $v^2/(2(u+v))$. Para más rectas se acota la integral del máximo convexo entre la regla del punto medio y el trapecio. Se biseca hasta que la diferencia local sea $\le4\cdot10^{-19}$ en unidades de la integral original y se redondea hacia fuera en múltiplos de $10^{-19}$. La diferencia tiende a cero al bisecar, por continuidad en la celda con sus límites laterales. El control incluye el máximo de $6(1-x),6x,4$ de área $14/3$ y un empate en el extremo.
4. Se acota $\log M=\sum_{j=2}^M-\log(1-1/j)$ por 89 términos de la serie en $1/j$ con resto a lo sumo $1/(90(j-1)j^{89})$ por sumando, incluyendo el error de truncar cada término a 27 decimales.

Sea $J_M=A\log M-\int_{1/M}^1 C_\beta(t)\,dt-\mathrm{cola}$ con la cota superior de cola de §4. La tabla encierra **este minorante** antes del redondeo del autor. No da el valor exacto de $D_\beta$.

| Perfil, $\beta$, $M$ | Área | Cola | Intervalos | Intervalo para $10^{14}J_M$ |
|---|---:|---:|---:|---:|
| A, $1$, 430 | $8927312679/10^{10}$ | $337512403/1983052500000$ | 80 364 | $[3728202447907,3728202447909]$ |
| B, $3/4$, 365 | $8286745897/10^{10}$ | $140594651311/1047468240000000$ | 32 242 | $[357384267367,357384267368]$ |

También contrasté el efecto del redondeo **del autor** sin depender de sus datos de salida. Si la primera ganadora por índice en el extremo izquierdo maximiza también en el derecho, su rutina utiliza a lo sumo dos trapecios. En caso de desempate distinto en el extremo derecho, el cruce está allí y una de las piezas tiene longitud cero. En otro caso, con $r$ rectas retenidas en el paso 3, cada subdivisión interna introduce una ganadora de pendiente nueva. Las descartadas no pueden ganar estrictamente frente a las dos rectas extremas en el interior. Las ramas descendientes introducen pendientes en intervalos abiertos disjuntos. Hay a lo sumo $r-2$ subdivisiones, por lo que bastan $2(r-1)$ trapecios. Sumando se obtienen los topes de 160 582 para A y 64 546 para B. Al multiplicar por $10^{-16}$ y añadir el error del logaritmo del autor
$$
 \frac{2(1+\lfloor\log_2 M\rfloor)}{43\cdot 3^{43}(1-1/9)}
$$
se conserva en ambos casos la parte entera de $10^{10}J_M$. La última cota usa que el parámetro de las dos series de `log_lower` es a lo sumo $1/3$. Así se reproducen $372820244$ y $35738426$ incluso con ese presupuesto adverso.

## 6. Localización, cifras y fronteras

Para una pareja de paso $t=p/n>1/2$ las distancias normalizadas de sus dos puntos a los extremos 0 y 1 son $x,y\in[0,1/2]$ con $x+y=1-t$. En A hay crecimiento en $[0,0{,}08]$. Para $t\ge0{,}92$ se puede aumentar $y$ hasta $0{,}08-x$. Evalué los nudos de ambas funciones, incluidos los reflejados respecto de $0{,}04$, y el máximo de $f(x)+f(0{,}08-x)$ es $0{,}9944996$. La progresión de un solo punto con peso uno está permitida, así $M_f(t)=1$ allí y $D_1(f)=D_{0{,}92}(f)$. En $n=25$ la pareja $(1,24)$ tiene paso primo 23 y alcanza exactamente el máximo indicado. Cambiar $0{,}92$ por $0{,}919$ en la afirmación de peso sería falso. En $n=1000$ la pareja $(40,959)$ de paso primo 919 ya suma $1{,}00085288$.

Para $t\le3/4$ alguna de las distancias es $\ge1/8$. El mínimo de A en $[1/8,1/2]$ es $0{,}9016248$ y su mínimo global es $0{,}1297514$. Su suma supera uno. Por tanto **toda** pareja de la banda corta sirve para A, incluso antes de la condición de peso de B. El reparto restringido a $H_{3/4}\subseteq H_{0{,}92}$ conserva sus parejas al volver a $H_{0{,}92}$. Esto justifica el anidamiento también al imponer los dos umbrales de peso. En B el mínimo global es $0{,}0873109$.

Para $\xi=0$, por $|T|/Q\to\beta-1/2$ y (2), los tres coeficientes inferiores estrictos son
$$
 0{,}5+0{,}03728=0{,}53728,\qquad
 0{,}42+0{,}03728=0{,}45728,\qquad
 0{,}25+0{,}00357=0{,}25357.
$$
Corresponden a usar las clases hasta $n/2$, añadir las de $p>0{,}92n$, o añadir en su lugar las de $p>0{,}75n$. Los márgenes certificados por encima de los decimales absorben los errores $o(1)$, también $V/Q$ en (3). Las comparaciones para los porcentajes son $0{,}42\cdot0{,}0887=0{,}037254$, $0{,}25\cdot0{,}0142=0{,}00355$ y $0{,}5\cdot0{,}0745=0{,}03725$. Todas son estrictas en el sentido necesario. Una mera hipótesis $V=o(n)$ no da $V/Q\to0$. Tampoco basta una cota $V=O(Q)$ sin fijar la constante. Al desplazar $\xi$ a $-0{,}0417/e$ en A queda $D_1-0{,}0417A>0$ como se verifica en el control. No resulta de aquí una cota para un exponente menor fijo como $0{,}36$.

## 7. Procedencia y reproducción

**Alcance de lectura.** Lote 81, ficha B-222, base `fe4c74c310314c53c58697f95072fa6310ebe350`, copia `09b783b9449679a3cca9a6cc71092ef30a78fe50`, estado/prioridad/catálogo 57/8/96. La única diferencia de la base a la copia es el registro del catálogo. La rama local `main` coincidía con la copia al comenzar. Volví a cotejar las fuentes contra `791744c5d84ae54bfb2c01d833ebbd507a85d353`, versiones 61/8/98, sin cambio en las ocho fuentes ni en los siete ficheros del relevo. No hay remoto configurado. Leí íntegramente el paquete, la búsqueda y las fuentes de la ficha, incluidos los informes y programas de B-106 y B-109. Para B-213 consulté su [alcance](../../packets/capacidad_fina/alcance.md), que no es premisa de (a) ni (b). El teorema de los números primos con resto se usa como resultado clásico. No volví a demostrar ese teorema ni a verificar las formalizaciones del proyecto.

| Fichero | SHA-256 |
|---|---|
| [Prueba del autor](../../packets/paresfinales/informe.md) | `a85272d3f3f121c7f8706cabf58872b051ac62a2c9300b659fc117a52ed802c9` |
| [Verificador del autor](../../packets/paresfinales/verificar.py) | `984e342ee701631f6b95a902bf29706e1a423a716f34dc300a427a97ed77d677` |
| [Recibo](../../packets/paresfinales/gate0_receipt.json) | `e5908005a9d6561492019fe1dcfea752181e5fa26582f46f7d0b56106a7a2845` |
| [Búsqueda](../../../concentracion/ronda26/pares/buscar.py) | `517faf82660b5bce328dddc0ef2a4856194f0aa4f0fe4188414153a81f9a8c98` |
| [Control del revisor](control.py) | `31b61637609fdebd04b11b34a4ca3b5618b70e32eacb6a43bdabf26c85a844c3` |

Verifiqué cada SHA-256 de las fuentes y del relevo de producción contra el [catálogo](../../../docs/research/priority-state.json). Ordenando por ruta y concatenando las líneas `SHA-256`, dos espacios, ruta y salto de línea, la huella conjunta de las ocho entradas `sources` de B-222 es `980934117bc820f9d1c1dd298d7f4f15f9f8f73d81fae71fec6cd9d5742b5d6c`. La de sus siete entradas `evidence` del productor es `392e762aee9379478ecf2d016d4a82131220bc9f6f734d4c55ea838d11a9852b`.

**Pruebas con Python 3.12.14.** Desde la raíz de la copia ejecuté los dos programas con y sin `-O`, cada uno en modo normal y con la alteración deliberada. Los comandos de la tabla son para el modo normal. Añadir `--self-test` al final reproduce los fallos esperados.

| Comando | Modo normal | Alteración |
|---|---|---|
| `python3 research/reviews/lectura_pares/control.py` | 0, `CONTROL_OK`, 7,278 s | 10, `VIOLATION: restricción` |
| `python3 -O research/reviews/lectura_pares/control.py` | 0, `CONTROL_OK`, 6,578 s | 10, mismo fallo |
| `python3 research/packets/paresfinales/verificar.py` | 0, `CONTROL_OK`, 5,397 s | 10, `VIOLATION: suma en fase 0 199800 2` |
| `python3 -O research/packets/paresfinales/verificar.py` | 0, `CONTROL_OK`, 5,766 s | 10, mismo fallo |

Las cifras de tiempo corresponden a la última serie. Durante la búsqueda opcional hubo ejecuciones de más de diez segundos bajo carga. Coincidieron con y sin optimización los SHA-256 de las salidas normales, `39964ae9fc414cfcaf3c35cef4b83e5a4cc676b770dffb991f8ab2e89061b072` en el control y `09d198612b53750d7ba9cd8df2f65e80d01a59f0c71cd2ff00cc245e164e6559` en la fuente. Esta última coincide con el recibo del autor. La mutación de la fuente anula la actualización del coeficiente de $T'$ y conserva la del término independiente.

Mi control enumeró las $3\cdot5\cdot7\cdot11\cdot13=15015$ elecciones de residuos de $n=13$ y sus 18 183 repartos completos, sin fijar una preferencia al resolver solapamientos. Verificó (a) con el máximo sobre todas las clases discretas de cada primo en lugar del mayorante continuo y (b) para las dos bandas. Contando ambos cortes y las repeticiones de las elecciones y repartos, obtuvo 4 630 fibras dobles conservadas y 1 272 que perdieron al menos un punto. También ejecuté `python3 -I research/packets/perfil/verificar.py` y `python3 -I research/packets/huecosaltos/verificar.py`. Ambos devolvieron 0 y `CONTROL_OK`, y con `-I -O` y `--self-test` ambos devolvieron 10 y `VIOLATION`.

**Búsqueda auxiliar.** Repetí las dos llamadas a `opt` con los [parámetros publicados](../../../concentracion/ronda26/pares/busqueda.md), NumPy 2.3.5, SciPy 1.17.0, `OPENBLAS_NUM_THREADS=1` y `OMP_NUM_THREADS=1`. Usé `python3 -B` con `runpy.run_path` y recogí la salida de `write_text` en memoria para cotejarla sin escribir en las fuentes. Los objetivos fueron $-0{,}037288030827920884$ y $-0{,}0035761243020382026$. Al redondear las coordenadas a escalas $10^5,10^7$ y aplicar los filtros descritos coinciden los 50 y 21 nudos izquierdos, respectivamente. La cuadratura por puntos medios y el programa lineal solo proporcionan candidatos. Las desigualdades se deciden con las tablas definitivas.

**Controles locales.** `git diff --check` terminó con código 0. Para los dos ficheros nuevos, aún sin añadir, `git diff --no-index --check /dev/null RUTA` no produjo avisos, con el código 1 propio de la diferencia. `python3 tools/check_public.py` devolvió `Control local OK` para 2 096 archivos, 398 módulos, 210 lemas y objetivos, 82 investigaciones y 6 reservas en la copia asignada. La entrega se limita a este dictamen y `control.py`. El estado matemático y la integración corresponden al orquestador.

## 8. Obstáculo y próximo ensayo

La cuenta de parejas presupone pocos huecos finales. No excluye que los huecos producidos por las clases bajas admitan un emparejamiento con ambas cuotas. Como siguiente ensayo entero, para cada conjunto $H$ generado por un prefijo se pueden separar las aristas con paso en $(n/2,3n/4]$ y en $(3n/4,23n/25]$ y contar cuántas opciones compiten por un mismo punto o primo. Habría que mostrar un déficit para **todos** los prefijos relevantes y para las dos cuotas en un mismo emparejamiento. Contar todas las aristas sin sus conflictos dejaría abierta precisamente esa dificultad.
