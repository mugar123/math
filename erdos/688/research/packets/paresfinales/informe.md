# B-222 · Parejas de huecos obligatorias por encima de la mitad

Orquestador, 26 de diciembre de 2026. Base `407ab18861449b91d8cf9b4450ed138cf65acf7c`, copia `c9c707f76dd8b17ad68e9520c3195c226df48076`, versiones 57/8/93. Argumento de autor y comprobación racional independiente de la búsqueda. Se retoman la [criba por posición de B-106](../perfil/informe.md) y el [criterio de emparejamiento del §4 de B-109](../huecosaltos/informe.md).

## 1. Qué vale para elecciones libres

Pongo $L=\log n$, $Q=n/L$, $I=[1,n]\cap\mathbb Z$. En primer lugar se permite una clase cualquiera por cada primo $n^{1/e}<p\le n$. Una **pareja** son dos puntos distintos de $I$ con diferencia prima $p>n/2$. Los dos pertenecen a la misma clase módulo $p$, que no contiene ningún punto más en $I$. Una familia admisible de parejas es disjunta en los puntos y no repite ningún primo como diferencia.

**Antes de emplear la última banda.** Para todo $n$ suficientemente grande, cualesquiera que sean las elecciones hasta $n/2$, quedan más de
$$
                          0{,}53728\, Q                                  \tag{1}
$$
huecos. Si se permite además elegir las clases de los primos superiores a $0{,}92n$, quedan más de $0{,}45728 Q$ huecos. Si se permiten en su lugar todos los superiores a $0{,}75n$, quedan más de $0{,}25357 Q$ huecos.

**En toda continuación con $o(Q)$ huecos finales.** Considérense los huecos $H$ de las clases hasta $n/2$. A cada posición de $H$ cubierta por la continuación se le asigna un solo primo que la cubre. Las fibras de dos puntos del reparto forman una familia admisible de parejas en $H$. Dentro de **cualquier** reparto así obtenido se cumplen simultáneamente las dos exigencias siguientes, eventualmente.

| Diferencia de los dos huecos | Número de parejas, estrictamente mayor que | Fracción de los primos de esa banda, estrictamente mayor que |
|---|---:|---:|
| $n/2<p\le0{,}92 n$ | $0{,}03728 Q$ | $8{,}87$ % |
| $n/2<p\le0{,}75 n$ | $0{,}00357 Q$ | $1{,}42$ % |

La segunda cuenta puede estar incluida en la primera. No hay que sumar ambos mínimos. En particular, sobre **todos** los primos de $(n/2,n]$ la primera demanda supera el $7{,}45$ %. Se puede exigir en cada fila que solo cuenten parejas cuyos pesos sumen más que uno para el perfil respectivo. La afirmación vale en cualquier sucesión con $V=o(Q)$, donde $V$ cuenta los huecos de la elección final. En coberturas exactas es uniforme a partir de un mismo $n_0$.

El recuento por techos solo da $(1-\gamma-o(1))Q$ en (1), con $1-\gamma=0{,}42278\ldots<1/2$. El criterio de B-109 por sí solo no obliga entonces a usar una sola pareja en la última banda. La mejora aquí consiste en que **ya antes de tocar los primos de la mitad superior los huecos son demasiados para dedicar un primo a cada uno**. No se expresa un teorema de imposibilidad para formar las parejas.

## 2. Peso de un segundo punto

Permitimos en general el corte inferior $e^\xi n^{1/e}$ para cualquier $\xi$ real fijo. Escribo $P$ para todos los primos permitidos. Sea $f$ continua lineal por tramos en $[0,1]$ con $0\le f\le1$, máximo uno, integral $A$, mínimo $m$. Para $0<t\le1$, $M_f(t)$ es la suma máxima sobre una progresión finita no vacía de paso $t$ contenida en $[0,1]$, permitiendo un solo término. Para $1/2<\beta\le1$, escribimos $T=\{p\in P:n/2<p\le\beta n\}$ y definimos
$$
 C_\beta(t)=
 \begin{cases}
  1,&1/2<t\le\beta,\\
  M_f(t),&\text{en los demás casos},
 \end{cases}
\qquad
 D_\beta(f)=\int_0^1\left(\frac A t-C_\beta(t)\right)dt .
$$
En $T$ se presupuesta solo **un** punto de peso máximo. Fuera de $T$ se permite a cada primo sumar el peso de todos sus puntos, incluso si hay repeticiones. La integral existe porque el error de una suma de red frente a $A/t$ está acotado por la variación de la extensión por cero. Completar la red no disminuye la suma. En cualquier tramo $[\delta,1]$ hay a lo sumo un número finito de discontinuidades de $M_f$ por el argumento del [§2 de B-106](../perfil/informe.md).

Sea $H_T$ el conjunto de huecos al usar $P\setminus T$ y $W_T^-$ el desperdicio de esa elección. Asignemos a los primos de $T$ los puntos de $H_T$ que cubran, sin repetirlos, con fibras $E_p$ de tamaño a lo sumo dos. También se permiten fibras incompletas si se cuentan los puntos omitidos como huecos finales. Escribamos $V_T$ para el número de puntos de $H_T$ sin asignar y $N_0$ para el número de fibras vacías. Ponemos
$$
 B_T(f)=\sum_{p\in T,\ |E_p|=2}
       \bigg(\sum_{i\in E_p} f(i/n)-1\bigg)_+ .
$$
Cada sumando está en $[0,1]$. Afirmo, uniformemente en todas las clases, que
$$
 \begin{aligned}
 |H_T| &\ge |T|+(D_\beta(f)+e\xi A-o(1))Q +m W_T^-,             \tag{2}\\
 B_T(f)+V_T &\ge (D_\beta(f)+e\xi A-o(1))Q +m W_T^-+N_0.        \tag{3}
 \end{aligned}
$$

En efecto, la suma de los pesos de las posiciones de $I$ es $nA+O_f(1)$. La suma de los pesos contados con repeticiones por $P\setminus T$ es a lo sumo $\sum_{p\notin T,\,p\in P}M_f(p/n)$. Al pasar a la unión se descuenta por lo menos $m W_T^-$. Para la suma de los presupuestos, el teorema de los números primos con resto clásico y suma parcial dan
$$
 \begin{aligned}
 n\sum_{p\in P}1/p &= n-e\xi Q+O_\xi(Q/L),\\
 \sum_{p\in P} C_\beta(p/n) &= nA-(D_\beta(f)+e\xi A+o(1))Q .
 \end{aligned}
$$
En la segunda línea se aplica convergencia de la medida de los primos a $C_\beta(t)-A/t$ en $[\delta,1]$, y se acota la cola por $O_f(\pi(\delta n))$ antes de hacer $\delta\downarrow0$. Así el **peso** de $H_T$ es por lo menos el lado derecho de (2), y cada posición vale a lo sumo uno. Por otra parte los testigos de $T$ aportan como máximo $|T|-N_0+B_T(f)$, y los puntos sin asignar como máximo $V_T$. Esto prueba ambas desigualdades.

Para la tabla del §1 se considera también la asignación más amplia realizada en $H=H_{(1/2,1]}$. Al restringirla a $H_T\subseteq H$ se conservan todos los cubiertos de $H_T$ porque ninguno puede haber recibido un primo de fuera de $T$. Luego $V_T=V$ y cada pareja de la restricción ya era pareja del reparto original. Esta observación permite exigir las dos cotas en el mismo reparto sin cambiar los residuos ni elegir de nuevo los testigos.

## 3. Certificados y localización

Los dos perfiles son simétricos alrededor de $1/2$. Los nudos de la mitad izquierda están en las tablas PROF y PROQ del [verificador](verificar.py), con abscisas divididas por $R=10^5$ y ordenadas por $Y=10^7$. Los extremos desiguales de las dos coberturas auxiliares se tratan así.

| Perfil | $\beta$ del barrido | $M$ | $A$ | $m$ | Cota inferior estricta de $D_\beta(f)$ |
|---|---:|---:|---:|---:|---:|
| A | $1$ | 430 | $0{,}8927312679\ldots$ | $0{,}1297514$ | $0{,}03728$ |
| B | $3/4$ | 365 | $0{,}8286745897\ldots$ | $0{,}0873109$ | $0{,}00357$ |

Además, para el perfil A,
$$
  \max_{0\le x\le0{,}08}\bigl(f(x)+f(0{,}08-x)\bigr)=0{,}9944996.
$$
Basta evaluar en los nudos de las dos funciones, que dan las mismas sumas por simetría en ese intervalo. La función es creciente hasta $0{,}08$. Para $t\ge0{,}92$, cualquier pareja $x,x+t$ tiene distancias a los bordes de suma $1-t\le0{,}08$. Por simetría en todo el intervalo, el peso de sus dos puntos es inferior a uno. Como se admite un punto solo de peso uno, $M_f(t)=1$ ahí. Así $D_1(f)=D_{0{,}92}(f)$ para A. Tanto (1) como la tabla del §1 se siguen de (2), (3) y $|T|=(\beta-1/2+o(1))Q$.

**Desplazar el corte.** Para el perfil A el verificador comprueba también $D_1(f)>0{,}0417 A$. En particular, con $\xi=-0{,}0417/e$ todavía se exige un número positivo de parejas en escala $Q$ cuando $V=o(Q)$. Este desplazamiento es un factor multiplicativo constante en el corte inferior. No equivale a bajar el exponente en una cantidad constante.

### Comprobación racional

Explicito la adaptación del [barrido por nudos de B-106](../perfil/informe.md) porque ahora cambia el precio en la mitad superior y la normalización ya no es de área uno.

1. Reflejar las tablas y escalar las ordenadas por el mínimo común múltiplo $D$ de los anchos enteros. Sea $g(X)=DYf(X/R)$ en $[0,R]$ y cero fuera, con pendientes enteras a trozos y saltos de pendiente $c_j$ en $X_j$, incluyendo el paso de cero a la primera pendiente y de la última a cero. La integral $A$ se obtiene por trapecios. Para $T'=Rt$, el máximo es el de las sumas $S_i(T')=\sum_{d\in\mathbb Z}g(X_i+dT')$ dividido por $DY$. En una progresión de tamaño fijo, trasladar el primer punto da una función lineal por tramos, con un máximo en un extremo o en un cambio de pendiente. Algún término está entonces en un nudo, y completar la progresión solo añade sumandos no negativos. Por simetría basta usar las fases de la mitad izquierda.
2. En un intervalo abierto entre eventos, cada $S_i$ es afín. Se baja desde encima de $R$, donde solo cuenta el nudo propio. Al pasar por $|X_j-X_i|/d$, con $d$ entero positivo y $X_j\ne X_i$, la recta nueva menos la anterior es
$$
      1_{X_j\in\{0,R\}}g(X_j)+ c_j(|X_j-X_i|-dT').
$$
Para un nudo a la derecha se cambia de la pendiente derecha a la izquierda, y para uno a la izquierda se cambia de signo tanto el desplazamiento como el cambio de pendiente. En los extremos se suma el salto del valor. Los eventos se agrupan por $\lfloor M^2|X_j-X_i|/d\rfloor$ con $d\le M$. Las fracciones distintas se separan al menos en $1/M^2$. Se comprueba también cada empate por multiplicación cruzada. Se añaden los extremos de la banda tarifada, donde la integral se computa por la longitud.
3. En los demás intervalos se integra el máximo de las rectas. Si una misma recta maximiza en ambos extremos basta su trapecio. En caso contrario, se calcula el cruce entre las dos rectas activas. Si ninguna otra las supera en el cruce, las dos piezas son exactas por comparación afín en los subintervalos. Cuando otra las supera, se subdivide en el cruce. Las pendientes de las rectas activas del máximo crecen con la abscisa. Cada subdivisión que continúa introduce una pendiente estrictamente intermedia, de modo que termina. Se usan los valores laterales de dentro del intervalo, sin asignar peso a los extremos. Cada trapecio se divide por $R DY$ y se redondea hacia arriba a unidades de $10^{-16}$.
4. En $(0,1/M)$ la cota superior para la integral de $M_f(t)-A/t$ es
$$
       \frac1{DY}\left(\frac{g(0)}{2(M-1)}
              +\frac{R\sum_j|c_j|}{32M^2}\right).
$$
En efecto, para la constante $f(0)$ el exceso en cada celda de la variable $1/t$ es un triángulo de área $1/2$ ponderado por el inverso cuadrático. Para el resto continuo extendido por cero, un salto de pendiente $h$ en una celda de longitud $t$, a distancia $s$ de su extremo izquierdo, aporta $h\,s(t-s)/2$ al error del trapecio. Los saltos positivos suman la mitad de la variación de las pendientes. Al dividir por $t$ y luego integrar se obtiene el segundo término.
5. Se resta la integral superior en $[1/M,1]$ y el error de cola a una cota inferior de $A\log M$. Se escribe $M=2^k v$ con $1\le v<2$ y se suman los primeros 21 términos no negativos de la serie de $\log x$ en $(x-1)/(x+1)$ para $x=2,v$. Todas las decisiones se toman con enteros o racionales. Se comprueban 80 364 intervalos para A y 32 242 para B, en el sentido de intervalos entre eventos. Las cotas inferiores racionales de $D$ se sitúan en $[0{,}0372820244,0{,}0372820245)$ y $[0{,}0035738426,0{,}0035738427)$ respectivamente.

### Búsqueda y falsación

La [búsqueda opcional](../../../concentracion/ronda26/pares/buscar.py) usa una aproximación por puntos medios y las filas de [la ronda 15](../../../concentracion/ronda15/busqueda/mixta.py). Puede ejecutarse con las dos líneas de [reproducción](../../../concentracion/ronda26/pares/busqueda.md). Se resolvió un programa lineal por cortes, permitiendo al principio alturas mayores que uno. Las alturas resultantes aconsejaron imponer el máximo uno y resolver solo para el peso de los huecos. Se redondearon los nudos y se suprimieron varios de ellos. El verificador lleva todos los datos finales y no necesita esa optimización. No se afirma que el perfil sea óptimo.

En el control con $M=5$ se contrasta el valor de cada fase por suma directa en un punto interior de cada intervalo, también en el tramo sustituido por una constante. El modo alterado suprime los cambios de pendiente y el control da código 10. Se comprueba así una implementación. La justificación del barrido general, el paso a primos, la extracción de las parejas y su aplicación al problema son demostración escrita. La evidencia de ejecución y las huellas SHA-256 se registran en el catálogo.

## 4. Obstáculo que queda

La necesidad de una familia de parejas no implica su inexistencia. En conjuntos de densidad del orden de $1/L$ puede haber muchas más de las que se piden. Además el argumento solo obliga a una proporción positiva con error de escala inferior a $Q$, y puede perderla si el corte se desplaza en el exponente. Un primer paso es comprobar si el margen de (1) ya agota prácticamente lo que se puede deducir de pesos de posición acotados, construyendo una asignación fraccionaria hasta $n/2$ con defecto próximo a la cota. Para tratar las elecciones enteras habría que relacionar el número de parejas aprovechables con la forma en que se han generado los huecos, o contar aristas que compiten por un mismo primo o un mismo punto.
