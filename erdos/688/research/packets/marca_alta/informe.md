# B-231 · Qué distingue una tercera familia en los cruces

Codex, producción `marca_alta`, 26 de diciembre de 2026. Base `aabd0dbbd7db06d9d6ca693ae0bdbea6e9b7d228`, copia `83459a3856e55d4c83e29c9d3518f68541edfb3d`, versiones 66/9/106. Rama local `r20/marca_alta`, reserva `ef691191d9736fdb64c2b25dd2b1de0a523c68cc08555e0e0033c6ffd0b7410b`.

**Pregunta y prueba inicial.** Para $1/e\le u<v<1/2$ fijos tomo una clase libre por primo de $(n^u,n^v]$ en $[1,n]$ y tres familias disjuntas de masa recíproca separada de cero. Ensayo la marca $1_{D_C\ge T}$ a escala $1/w$ o mayor en el doble centrado de [B-227, §8.1](../energia_espectral/informe.md). Busco forzar una correlación de tamaño fijo que excluya $w=o(1)$, o demostrar una obstrucción nueva para este ensayo. Empezaré por contrastar el grado de una tercera familia aleatoria con el del conjunto del que se extrae, permitiendo signos elegidos después de conocer la marca. Pruebas adversarias con grado constante en el soporte, escalones en un átomo del grado, celdas que se adaptan al recorte y el modelo sobre cuerpo finito. Una obstrucción cuantificada o una condición aritmética que excluya una familia concreta también darían un resultado delimitado.

## 1. Resultado

La cota general $1/e$ queda abierta. Obtengo dos reducciones distintas a pruebas que solo ven el **grado total**.

* **Cualquier tercera familia, también elegida al final.** En (6) un solo recorte $\{D\ge T\}$ controla incluso la norma uno del producto en todo ese recorte. Basta probar correlaciones con signo sobre el recorte completo, permitiendo repartir de nuevo las dos familias. El coste adicional es a lo sumo $(1/2+o(1))\mathbb E 1_{D\ge T}D$ para $T\to\infty$. Vale para marcas arbitrarias soportadas en ese recorte. Para marcas de valores en $[0,1]$ el coeficiente baja a $1/4$. Así se cubren todos los umbrales de una tercera familia mayores o iguales a $T$, incluidos $Tw\asymp1$ y $Tw\to\infty$. No se supone pequeña la pérdida. Las variantes (9a) y (9b) usan solo la matriz del intervalo entero y cobran la diagonal de todos los cruces. En §2.4 se incluyen matrices con factorización vectorial.
* **Tercera familia aleatoria.** Con probabilidad tendente a uno y un error de potencia, se puede sustituir su marca por la cola de una binomial de $D-2$ ensayos, **a la vez** para todos los umbrales, las familias restantes, las particiones en celdas y las máscaras. Aquí se conservan exactamente las dos pruebas elegidas, también si se adaptaron al resultado. La estimación (10) se prueba sin hipótesis de pérdida, hasta $\lfloor n/p^2\rfloor$ celdas por primo. Para los dos extremos en la franja de exponentes $(0{,}368,0{,}3685]$, (14b) logra $o(w_0^2)$ con $w_0$ la pérdida de esa franja, permitiendo incluso toda la malla, al usar el resultado previo B-218. El sentido inverso de (16) permite buscar una correlación de orden uno con una muestra aleatoria, bajando el umbral por un factor fijo. Vale incluso si la correlación inicial usaba una marca arbitraria.
* **Límite del argumento.** En §6 doy un modelo de grado constante en el soporte de grado alto. Una tercera familia elegida específicamente produce una correlación de orden $w$ en un cuantil de masa fija, con $Tw\asymp1$. El ensayo aleatorio da $o(w)$ incluso adaptando los dos extremos. Los coeficientes $1/2$ y $1/4$ anteriores se alcanzan en el modelo, tomando en el segundo la masa de los dos extremos. Se conservan tamaños y parejas exactas, ternas únicas y mallas. Faltan las progresiones y los primos distintos del problema.

Las pruebas de (1)–(16) no presuponen los resultados en revisión de B-227. Se especifica por separado dónde servirían para aplicar el criterio al problema.

### 1.1. Notación

Tomo $P=(n^u,n^v]\cap\mathbb P$, $1/e\le u<v<1/2$ fijos. Para cada $p\in P$ elijo **una** clase, con representante $1\le a_p\le p$. Sea $I_p=1_{x\equiv a_p\bmod p}$ en $[1,n]$ entero, con media $\mathbb E=n^{-1}\sum_{x=1}^n$. En la fila de $p$ uso $j_p=(x-a_p)/p\bmod p$. Para $S\subset P$ escribo $D_S=\sum_{p\in S} I_p$, $s_S=\sum_{p\in S}1/p$, y $D=D_P$, $s=s_P$, $w=\mathbb E(D-1)_+$. Sean
$$
 E=\{D\ge2\},\qquad H_T=\{D\ge T\},\qquad
 \Delta(H)=\mathbb E1_H D,\qquad \Delta_{A,B}(H)=\mathbb E1_H(D_A+D_B).
$$
Los umbrales se toman enteros, redondeando hacia arriba si hace falta.

Fijo presupuestos $1\le H_p\le n/p^2$ enteros. Cada $f_p$ es real, de módulo a lo sumo uno, constante en las celdas de una partición de la malla de $p$ residuos en a lo sumo $H_p$ intervalos cíclicos no vacíos. Escribo
$$
 m_p(f)=\frac1p\sum_{j\bmod p} f_p(j),\qquad
 b_S(f)=\frac1{s_S}\sum_{p\in S}\frac{m_p(f)}p,\qquad
 X_S(f)=\sum_{p\in S} I_p\big(f_p(j_p)-b_S(f)\big)
 \quad(s_S>0).
$$
Al escoger $A,B$ disjuntos uso máscaras $f,g$ separadas y abrevio $X_A,X_B$. Sea $\gamma>0$ fija. Para una función real acotada $\phi$ y un conjunto $H$ pongo
$$
 G_\gamma(\phi)=\sup|\mathbb E\phi X_A X_B|,\qquad
 L_\gamma(H)=\sup \mathbb E1_H|X_A X_B|.
$$
Los supremos se toman sobre $A,B$ disjuntos con $s_A,s_B\ge\gamma$ y sobre todas las máscaras y particiones permitidas. Son máximos si hay pruebas, y se definen como cero si no las hay. $G^C_\gamma$ exige además $A,B\subset P\setminus C$. Los presupuestos se conservan al restringir las máscaras a una subfamilia. Todas las constantes pueden depender de $u,v$ y las de recorte también de $\gamma$.

Son las pruebas escalares de [B-227, §§6.3 y 8.1](../energia_espectral/informe.md). Para $i=(p,J)$, $p\in A$, $I_i=I_p1_{j_p\in J}$ y $\alpha_i=|J|/(p^2s_A)$, y análogamente $j,\beta_j$ en $B$, pongo $R_{ij}=\mathbb E \phi I_i I_j$. Escribo un punto en el subíndice para sumar esa coordenada. Desarrollar las dos restas da
$$
 \mathbb E\phi X_A X_B=
 \sum_{ij} f_i g_j
 (R_{ij}-\beta_j R_{i\cdot}-\alpha_i R_{\cdot j}
                      +\alpha_i\beta_j R_{\cdot\cdot}).                         \tag{1}
$$
Para $g$ fijo los mejores signos $f$ dan la suma de valores absolutos de las respuestas de las filas. Por linealidad separada basta tomar signos en ambos lados. También en $L_\gamma$ bastan signos, por convexidad separada. Fijados los dos lados, la norma uno es exactamente el máximo sobre $|\phi|\le1_H$, usando el signo del producto en cada punto. Si $0\le\phi\le1_H$, el máximo en módulo es
$$
 \tfrac12\left(\mathbb E1_H|X_A X_B|+|\mathbb E1_H X_A X_B|\right).             \tag{2}
$$
En (2) se prueba la parte positiva o la negativa entera, según cuál sea mayor.

### 1.2. El umbral anterior

Cada clase de módulo $d$ tiene $n/d+O(1)$ posiciones con error absoluto $\le1$. Para dos primos distintos hay una clase común de paso $pq$ por coprimalidad. Con $\rho=n^{2v-1}+n^{-u}$, uniformemente en todas las clases,
$$
 \mathbb E D=s+O(|P|/n),\quad
 \mathbb E D(D-1)=s^2+O(\rho),\quad
 \mathbb E D_A D_B=s_As_B+O(n^{2v-1}) .                                      \tag{3}
$$
Aquí y en adelante $A,B$ son disjuntos. Se pagó $\sum_P p^{-2}\le n^{-u}s$ al quitar la diagonal.

Recuerdo el cálculo de masas de B-227, §2.1. Al valorar $\binom{2m}m$, cada potencia prima $p^j\in(m,2m]$ aporta un $\log p$ y los demás sumandos son no negativos, por las diferencias de suelos. La cota $2m\log2$ y la suma diádica dan $\sum_{p^j\le X}\log p=O(X)$ y $\pi(X)=O(X/\log X)$ al separar en $\sqrt X$. En el logaritmo de $\lfloor X\rfloor!$ sustituir los suelos por $X/p^j$ cuesta $O(X)$. Comparar con la integral de $\log t$ y retirar las potencias superiores por convergencia de $\sum_{m\ge2}\log(m)/(m(m-1))$ da $\sum_{p\le X}\log(p)/p=\log X+O(1)$. Por sumación parcial contra $1/\log t$ resulta $s=\log(v/u)+O(1/\log n)$, también para todo par fijo $0<u<v\le1$. En particular $\mathbb E D^2=O(1)$ y
$$
 \Delta(H_T)\le\min\left(2w,\frac{s^2+O(\rho)}{T-1}\right)\quad(T\ge2).
                                                                                \tag{4}
$$
La primera cota usa $D\le2(D-1)$ en $E$, y la segunda cuenta parejas ordenadas.

Para reconstruir la limitación $Tw=o(1)$, sea $C$ de masa $\ge\gamma$. En el cuadrado de $D_S/s_S-D_C/s_C$, para $S=A,B$, los coeficientes $c_p$ son acotados y $\sum c_p/p=0$. En $E$ la diagonal cuesta $O_\gamma(w)$. Fuera de la diagonal se puede quitar la restricción a $E$ exactamente. Por (3) término a término queda $-\sum c_p^2/p^2+O_\gamma(n^{2v-1})$. Así
$$
 \mathbb E1_E|D_S/s_S-D_C/s_C|^2\ll_\gamma w+\rho,\qquad
 \mathbb E1_{\{D_C<T\}}D_A D_B\ll_\gamma Tw+\rho\quad(T\ge1).                 \tag{5}
$$
Para la última se acota el producto por los dos cuadrados, reemplazando ambos grados por los múltiplos correspondientes de $D_C$ más sus errores. Se usa $\mathbb E1_{E\cap\{D_C<T\}}D_C^2\le2Tw$. Por $|X_S|\le2D_S$ esto justifica la comparación con la prueba sin marca del antecedente. Una estimación independiente útil en el otro extremo es $\mathbb E 1_{\{D_C\ge T\}}D_A D_B\le\mathbb E D^2 1_{H_T}$, cuyo lado derecho puede ser de orden uno por las solas cuentas de (3).


## 2. Un solo recorte para todos los umbrales altos

Sea $H\subset H_T$, $T\ge2$. Para $T\to\infty$ se cumple
$$
 \boxed{L_\gamma(H)\le (4+o(1))G_{\gamma/3}(1_H)
                   +(1/2+o(1))\Delta(H).}                                      \tag{6}
$$
Para dos extremos fijos $A,B$ se puede poner $\Delta_{A,B}(H)$ en vez de $\Delta(H)$ si en el error se conserva además $o(1)\Delta(H)$. Los $o(1)$ son $O_\gamma(1/\log(2n)+T^{-1/2})$. En particular, para cualquier $C$ disjunta de $A,B$ y $t\ge T$, con $H=H_T$,
$$
 |\mathbb E1_{\{D_C\ge t\}}X_A X_B|
 \le(5/2+o(1))G_{\gamma/3}(1_{H_T})+
             \tfrac14\Delta_{A,B}(H_T)+o(1)\Delta(H_T).                         \tag{7}
$$
Basta (2), pues el soporte de la marca está contenido en $H_T$. El control de (7) vale también para cualquier $0\le\phi\le1_{H_T}$. Con $H=\{D_C\ge t\}$ en (6) se puede exigir que las dos familias de la derecha sigan evitando $C$ si lo hacían las de la izquierda. Se trata de un control del máximo tras elegir de nuevo las dos familias, no de un control por el valor firmado de dos máscaras fijas.

### 2.1. Reparto con control de las medias

Fijo una familia $S$ de masa $\ge\gamma$ y su máscara $f$. Pongo $c_p=m_p(f)-b_S(f)$, $y_p=I_p(f_p(j_p)-b_S(f))$, $X=\sum_S y_p$, $d=D_S$ y $V=\sum_S y_p^2$, estos últimos en un punto $x$. Elijo un entero par $k\asymp\log(2n)$.

Agrupo los primos por intervalos consecutivos de razón $3/2$ desde $n^u$. En cada intervalo de extremo izquierdo $P_0$ ordeno los $p$ por $c_p/p$ y hago bloques consecutivos de $k$, completando el último con etiquetas de peso y valor cero. En cada bloque mando una mitad uniforme a $S_1$ y la otra a $S_2$, independientemente entre bloques. Quito después los rellenos.

En cada bloque completo cada mitad recibe al menos $2/5$ de la masa del bloque por la razón de los extremos. Se pierde como máximo $O(k\sum P_0^{-1})=O(k n^{-u})$ al ignorar los incompletos. Así $s_{S_i}\ge\gamma/3$ para todo resultado y $n$ suficientemente grande. Además
$$
 |b_{S_i}(f)-b_S(f)|\ll_\gamma k n^{-u}.
$$
En efecto, la diferencia de la suma $c_p/p$ de un semibloque respecto de la mitad de la suma del bloque está acotada por $k$ veces la oscilación. En cada intervalo las oscilaciones de los bloques completos suman a lo sumo $4/P_0$ por el orden. El último bloque cuesta $O(k/P_0)$. Ahora $\sum_S c_p/p=0$ y se divide por $s_{S_i}$.

Antes de recentrar, las dos sumas son $X/2+Z$ y $X/2-Z$. Dentro de cada bloque los signos de mitad tienen media cero, cuadrado uno y producto esperado $-1/(k-1)$ entre dos índices distintos por simetría y suma nula. Por tanto
$$
 \mathbf E Z^2=
 \frac1{4(k-1)}\sum_{\text{bloques }B_0}
 \left(k\sum_{B_0} y_p^2-\left(\sum_{B_0}y_p\right)^2\right)
 \le\frac{k}{4(k-1)}V .                                                        \tag{8}
$$
En cada suma recentrada se ha añadido un término de módulo
$O_\gamma(k n^{-u}d)\le O_\gamma(k n^{v/2-u})\sqrt d$ por $d\le n^v$. Como $V\le4d$, la variación esperada del producto en módulo es $O_\gamma(k n^{v/2-u})(X^2+d)$ por Cauchy. Por otro lado, con $b=b_S(f)$,
$$
 V\le(1-b^2)d-2bX\le d+2|X| .
$$
Se deduce la cota puntual
$$
 4\,\mathbf E\big[X_{S_1}(f)X_{S_2}(f)\big]
 \ge X^2-d-2|X|-O_\gamma(1/\log(2n))(X^2+d).                                  \tag{9}
$$
Esto evita pagar un error de tamaño fijo al recortar a un conjunto diminuto.

### 2.2. Aplicación y coste de la diagonal

Sumo (9) con $S=A,B$ y las máscaras correspondientes. En $H$ se tiene $2|X|\le (X^2+D)/\sqrt T$, pues $D\ge T$. Al promediar en $H$ sin renormalizar, el lado izquierdo es a lo sumo $8G_{\gamma/3}(1_H)$. El derecho es al menos
$$
 (1-O_\gamma(e_n))\mathbb E1_H(X_A^2+X_B^2)
  -\Delta_{A,B}(H)-O_\gamma(e_n)\Delta(H),\qquad
 e_n=1/\log(2n)+1/\sqrt T .
$$
Usar $2|X_A X_B|\le X_A^2+X_B^2$ prueba (6) con el refinamiento anunciado.

La diagonal no es un artificio de la cota. Para $H_p\ge2$ y $\gamma<\log(v/u)/2$, el ensayo de signos de B-227, §6.6 se puede aplicar en cualquier $H\subset E$. Doy la cuenta para la norma uno. En cada fila elijo $1$ en $(p-1)/2$ residuos consecutivos y $-(p-1)/(p+1)$ en los demás. Para $n$ grande los primos son impares, la media es cero y los módulos son $\ge1-O(n^{-u})$. Lanzo por primo una moneda para repartirlo entre $A,B$ y un signo independiente para multiplicar su máscara. Fijada la partición y $x$, para cada suma de signos con varianza $V_0$ el cuarto momento es $\le3V_0^2$ por desarrollo y su primer momento absoluto es $\ge\sqrt{V_0/3}$ por Hölder entre los momentos uno y cuatro. Las dos sumas son independientes. Si $D(x)=d_0\ge2$ y $D_A=m$, el primer momento del producto en módulo está entre $(1-O(n^{-u}))\sqrt{m(d_0-m)}/3$ y $d_0/2$. Como $\sqrt{m(d_0-m)}\ge 2m(d_0-m)/d_0$ y $\mathbf E m(d_0-m)=d_0(d_0-1)/4$, resulta una cota inferior $(1-O(n^{-u}))(d_0-1)/6$. Las particiones que fallan la masa tienen probabilidad $O_\gamma(n^{-u})$ por la varianza $\sum_Pp^{-2}/4$ y cuestan en promedio $O_\gamma(d_0 n^{-u})$. En particular $L_\gamma(H)\ge (1/6-o(1))\Delta(H)$ si $H\subset H_T$, $T\to\infty$. Junto con (6) esto identifica el orden del máximo mediante $G$ y $\Delta$, con cambio de masa mínima. En §6 se contrasta el coeficiente superior.


### 2.3. Usar solo la matriz del intervalo entero

Se puede prescindir también del recorte en la matriz de referencia, pagando por las incidencias de **todo** $E$. Para $H\subset H_T$ y $T\to\infty$ se tiene
$$
 L_\gamma(H)\le (4+o(1))G_{\gamma/3}(1)+(1/2+o(1))\Delta(E).                     \tag{9a}
$$
Para $0\le\phi\le1_H$ se obtiene
$$
 G_\gamma(\phi)\le (17/5+o(1))G_{\gamma/3}(1)+(2/5+o(1))\Delta(E).               \tag{9b}
$$
Si las dos máscaras tienen $b_A=b_B=0$, los coeficientes de (9b) se pueden reemplazar por $5/2+o(1)$ y $1/4+o(1)$, respectivamente. Para esas máscaras no hace falta $T\to\infty$, basta $H\subset E$. Ambas estimaciones son independientes de B-227. Se pueden usar con una cota disponible para la matriz del intervalo entero, sin necesidad de una para matrices marcadas.

Para probarlo pongo $G=G_{\gamma/3}(1)$, $S=X_A^2+X_B^2$ y $V=V_A+V_B$ con las diagonales de §2.1. La cuenta (8) antes de simplificar $V$ da
$$
 \mathbb E1_E(S-V)\le8G+O_\gamma(1/\log(2n))\mathbb E1_E(S+D).
$$
Los productos entre mitades se anulan fuera de $E$. Como $V\le4D$, resulta primero $\mathbb E1_E S=O_\gamma(G+\Delta(E))$, y por tanto el error es $o(1)(G+\Delta(E))$. En $H$ se cumple $V\le D+2|X_A|+2|X_B|$, así que $\mathbb E1_H(V-D)\le O_\gamma(T^{-1/2})(G+\Delta(E))$ por §2.2.

Para el complemento $U=E\setminus H$ uso la siguiente cota puntual con $Z=\pm X_A X_B$ y $0\le c\le1/4$,
$$
 V-S-2cZ\le D_A+D_B.
$$
En un lado de grado $d\ge1$ se tiene $V_S\le(1-b^2)d-2bX\le d+X^2/d$ al maximizar en $b$, y para $d=1$ se tiene además $V_S=X^2$ exactamente. Si ambos grados son $\ge2$ basta $2c|Z|\le S/2$. Si uno es cero se usa $V_S-X^2\le d$ en el otro. Si ambos son uno se usa $2c|Z|\le8c\le2$. Si uno es uno y el otro $\ge2$, la pérdida en este último lado es a lo sumo $4c|X|-X^2/2\le8c^2\le1$ sobre su grado, y el primero deja libre una unidad. Aquí $V_S$ indica la diagonal de un lado individual.

Por tanto
$$
 \mathbb E1_H(S+2cZ)
 \le(8+2c+o(1))G+(1+o(1))\Delta(E),
$$
pues $|\mathbb E1_E Z|\le G$. Con $c=0$ sale (9a). Para (9b) elijo el signo de $Z$ de modo que $\mathbb E\phi Z\ge0$. Uso $2(1+c)\phi Z\le1_H(S+2cZ)$ y tomo $c=1/4$. Con centros nulos se tiene $V\le D$ y $S+2cZ\ge0$ para todo $0\le c\le1$, de modo que se puede tomar $c=1$ sin error de truncamiento. En general para $T$ fijo aún sale $L_\gamma(E)\ll_\gamma G+\Delta(E)$ por la primera cota de $\mathbb E1_E S$. La ventaja de (6) es que $\Delta(H)$ puede ser mucho menor que $\Delta(E)$.

### 2.4. Matrices con factorización por vectores

Para situar la reducción en todo el enunciado de (19c), se pueden usar vectores reales de norma a lo sumo uno como valores de las máscaras y $\langle X_A,X_B\rangle$ como producto. El lado derecho de (6), (7), (9a) y (9b) sigue siendo válido con el mismo coste de la diagonal, multiplicando solo el término escalar $G$ por
$$
 K_*=\frac{\pi}{2\log(1+\sqrt2)} .
$$
En (9b) se incluye la mejora con centros nulos. Para una matriz $M$ factorizada por vectores de normas máximas $a,b'$ se multiplica toda la cota por $ab'$, normalizando los dos lados. Uso tres ingredientes, el redondeo de Krivine, la proyección aleatoria de Johnson y Lindenstrauss y un reparto que conserva varias medias con varianza casi óptima. Incluyo las cuentas.

**De productos cruzados a signos.** Para cualesquiera dos familias disjuntas y una marca fija, la expresión vectorial es (1) con $\langle f_i,g_j\rangle$ en lugar de $f_i g_j$. Su módulo es a lo sumo $K_*$ veces el máximo escalar para esa marca. En efecto, completo los vectores a norma uno en direcciones nuevas ortogonales entre sí y al espacio inicial sin cambiar los productos cruzados. Con $a_*=\log(1+\sqrt2)$ sustituyo cada vector $u$ por la suma directa de sus potencias tensoriales $u^{\otimes(2k+1)}$ con factores $\sqrt{a_*^{2k+1}/(2k+1)!}$, $k\ge0$. En el segundo lado añado el signo $(-1)^k$ a cada factor. El resultado tiene norma uno por $\sinh(a_*)=1$ y los nuevos productos son $\sin(a_*\langle f_i,g_j\rangle)$. Tomo los signos de los productos con un vector gaussiano estándar en el espacio generado por esta lista finita. Por simetría circular en el plano de dos vectores unitarios, la probabilidad de signos distintos es su ángulo dividido por $\pi$, también en los casos colineales. La media del producto de signos es por tanto $2a_*\langle f_i,g_j\rangle/\pi$, pues $a_*<\pi/2$. Basta promediar en (1). Este argumento solo ya daría un factor $K_*$ sobre la cota entera.

**Reducir la dimensión de un lado.** El punto donde el orden escalar de §2.1 no se aplica es el reparto previo al recentrado. Para un lado $S$ fijo y su máscara vectorial pongo $\varepsilon=1/\log(2n)$, $m=\lceil\log^4(2n)\rceil$. Hay una aplicación lineal al espacio euclídeo de dimensión $m$ que, simultáneamente para cada valor de la máscara, cada $y_p$ posible y los $X(x)$ de ese lado, conserva las normas cuadradas entre los factores $1-O(\varepsilon)$ y uno. En efecto la lista tiene tamaño polinómico. Uso una matriz de entradas gaussianas independientes de varianza $1/m$ en una base ortonormal de la envolvente. En un vector fijo no nulo el cociente de cuadrados tiene la ley de $m^{-1}\sum_{h=1}^m Z_h^2$ con $Z_h$ normales estándar independientes. La identidad $\mathbf E e^{t(Z_h^2-1)}=e^{-t}/\sqrt{1-2t}\le e^{O(t^2)}$ para $|t|\le1/4$ se obtiene integrando la gaussiana. Usando $t=\pm c\varepsilon$ con $c$ pequeño y Markov, la probabilidad de error $>\varepsilon$ es $\le2e^{-c' m\varepsilon^2}$. Se toma la unión y se divide la matriz por $\sqrt{1+\varepsilon}$. Basta construir el reparto para las máscaras proyectadas, pues en la cota inferior solo se recuperarán $\|X\|^2$ y $V=\sum_p\|y_p\|^2$.

**Reparto finito.** Para una matriz real $A_0$ de $h$ filas y $N$ columnas, con $0<\varepsilon<1$, hay signos aleatorios $\sigma\in\{-1,1\}^N$ con
$$
 \mathbf E\sigma=0,\quad \mathbf E\sigma\sigma^{\mathsf t}\preceq(1+\varepsilon)I,
 \qquad
 \|A_0\sigma\|\le 2h(1+\varepsilon)\varepsilon^{-1}
                  \max_i\|(A_0)_{\cdot i}\|.                                   \tag{9c}
$$
La última cota vale para todo resultado. El orden $\preceq$ es el de formas cuadráticas. Para probarlo empiezo en el origen del cubo. En cada etapa quedan $k$ coordenadas estrictamente interiores, las activas. Mientras $k>h(1+\varepsilon)/\varepsilon$, sea $U$ el núcleo de la matriz restringida a ellas. Existe una matriz semidefinida positiva $V_0$ de traza uno con imagen en $U$ tal que
$$
 V_0\preceq(1+\varepsilon)\operatorname{diag}(V_0).
$$
Aquí $\operatorname{diag}$ conserva solo la diagonal. En caso contrario, el conjunto compacto convexo de $(1+\varepsilon)\operatorname{diag}(V_0)-V_0$ sería disjunto del cono semidefinido positivo. La separación estricta daría una matriz $Y$ semidefinida positiva con producto de traza estrictamente negativo con todo el conjunto. En efecto, una funcional acotada inferiormente en el cono es no negativa en él y probarla en las matrices de rango uno da $Y\succeq0$. Por tanto $(1+\varepsilon)\operatorname{diag}(Y)-Y$ sería definida negativa en $U$, probando en las proyecciones de rango uno sobre sus rectas. Pero los índices de diagonal nula tienen fila nula en $Y$ por positividad. En los demás se escala a diagonal uno por congruencia. La matriz escalada de $Y$ es positiva semidefinida y tiene traza a lo sumo $k$, luego tiene a lo sumo $k/(1+\varepsilon)$ autovalores mayores que $1+\varepsilon$. Ese es un tope para la dimensión de un subespacio negativo de la diferencia, mientras que $\dim U\ge k-h>k/(1+\varepsilon)$.

Escribo $V_0=\sum_i\lambda_i v_i v_i^{\mathsf t}$ con $v_i$ unitarios y $\lambda_i>0$. En la dirección $v_i$ las distancias al borde del cubo activo son $a_i,b_i>0$ en sentido positivo y negativo. Elijo $i$ con probabilidad proporcional a $\lambda_i/(a_i b_i)$ y doy el paso $a_i v_i$ o $-b_i v_i$ con probabilidades $b_i/(a_i+b_i)$, $a_i/(a_i+b_i)$. Así se fija al menos una coordenada, se conserva la imagen por $A_0$, el paso tiene media condicional cero y su segundo momento matricial condicional es múltiplo de $V_0$. Cuando quedan a lo sumo $h(1+\varepsilon)/\varepsilon$ activas, las llevo independientemente a signos con sus medias actuales. Esta última corrección tiene covarianza condicional diagonal y da el error de (9c). Los pasos de tiempos distintos tienen producto cruzado medio cero al condicionar al pasado. Sumando sus segundos momentos se conserva la comparación con $1+\varepsilon$ veces la diagonal, que al final tiene entradas uno. Esto prueba (9c).

Aplico (9c) con columnas $(1,m_p-b)/p$ en la dimensión reducida, $h=m+1$. Cada mitad de signos tiene masa $s_S/2+O(\log^5(2n)n^{-u})$ y centro a distancia $O_\gamma(\log^5(2n)n^{-u})$ del centro proyectado. Para $Z=\sum_p\sigma_p y_p/2$ proyectado se obtiene $4\mathbf E\|Z\|^2\le(1+\varepsilon)V$ proyectado, sumando por coordenadas. El recentrado cuesta $O_\gamma(\log^5(2n)n^{v/2-u})(\|X\|^2+d)$ en el producto esperado como en §2.1. Tras deshacer la comparación de normas, cuatro veces el producto escalar medio entre las dos sumas finales proyectadas es al menos
$$
 \|X\|^2-V-O_\gamma(\varepsilon)(\|X\|^2+d)
$$
con las cantidades originales en la derecha. Queda el mismo argumento de §§2.2–2.3. La cota de $V$ se obtiene completando el cuadrado vectorial en $b$ y se usa Cauchy para los productos. Los productos firmados de familias disjuntas, incluidas las dos mitades proyectadas, se acotan con el primer ingrediente. Así solo $G$ paga el factor anunciado. La estimación (10) se extiende directamente a estos vectores sumando por coordenadas en la forma del operador y usando Cauchy en la suma de las normas ponderadas.

## 3. Una muestra aleatoria, con las pruebas elegidas al final

Elijo una reserva $R\subset P$ **después** de fijar las clases. Se permite $R=P$. Selecciono sus primos independientemente con probabilidad $\delta$ fija en $(0,1)$ para formar $C$. Para $t\ge1$ sea
$$
 h_t(m)=\Pr\{\operatorname{Bin}(m,\delta)\ge t\}\quad(m\ge0),\qquad h_t(m)=0\quad(m<0).
$$
Fijo
$$
 a=\frac{u-v/2}{8},\qquad \kappa=\tfrac12\min(a,1-2v)>0 .
$$
Con probabilidad $1-O_J(n^{-J})$ para cada $J>0$, simultáneamente para $t\ge1$ entero, $A,B\subset P\setminus C$ disjuntos y todas las máscaras del §1, se cumple
$$
 \boxed{\left|\mathbb E 1_{\{D_C\ge t\}}X_A X_B
 -\mathbb E\sum_{p\in A,\,q\in B}y_p y'_q\,
 h_t\big(D_R-1_{p\in R}-1_{q\in R}\big)\right|
 \ll n^{-\kappa}.}                                                             \tag{10}
$$
Aquí $y_p=I_p(f_p-b_A)$, $y'_q=I_q(g_q-b_B)$ con las máscaras evaluadas en sus índices. Las constantes pueden depender de $\delta$. Basta que $s_A,s_B>0$. Si $R=P$, el segundo término es $\mathbb E h_t(D-2) X_A X_B$. Si $A,B$ evitan toda la reserva, es $\mathbb E h_t(D_R) X_A X_B$. Los umbrales mayores que $|P|$ son triviales. La estimación vale también sin los dos centrados, para cualesquiera máscaras acotadas por uno. Se puede imponer a la vez para una lista prefijada de un número polinómico de reservas, con cualquier acoplamiento que conserve la ley indicada en cada una.

La referencia de (10) se obtiene omitiendo los extremos antes de hacer el sorteo. Para una pareja que finalmente se usa, sus dos primos están fuera de $C$. Sería erróneo suponer que, tras seleccionar adaptativamente toda la pareja de familias, las demás monedas de cada cruce aún son independientes. La prueba estima una matriz definida antes de eliminar los extremos que caigan en $C$.

### 3.1. Lema de matrices con monedas compartidas

Considero un grafo bipartito finito con aristas múltiples. Cada arista $e=ij$ lleva un sitio $x(e)$, un conjunto $R_e$ de monedas, y un peso $b_e\ge0$. Hay $N_0$ vértices en total. Las monedas son Bernoulli independientes de parámetro $\delta$. Para algún entero $d\ge1$ supongo
$$
 d\le |R_e|<2d,\qquad
 |R_e\cap R_f|\le 2\quad\text{si }x(e)\ne x(f).
$$
Las probabilidades en esta sección son sobre las monedas. Pongo
$$
 g_e=1_{\{\sum_{r\in R_e}\xi_r\ge t\}}-h_t(|R_e|).
$$
Elijo pesos de vértice $m_i>0$ tales que $\sum_{e\ni i} b_e\le m_i$. Un paso desde $i$ toma la arista $e$ con probabilidad $b_e/m_i$, perdiendo la masa restante. Para cada $i$ y cada sitio fijo, y para cada $i$ y cada moneda fija, supongo que la probabilidad de tomar una arista del sitio, respectivamente una que use la moneda, es a lo sumo $\eta$.

Sea $B$ la matriz simétrica, nula dentro de cada parte, con entradas cruzadas $\sum_{e=ij}b_eg_e/\sqrt{m_i m_j}$. Afirmo que, para entero $l\ge1$,
$$
 \mathbf E\,\|B\|_{\rm op}^{2l}
 \le\mathbf E\operatorname{tr} B^{2l}
 \le N_0(C_\delta l)^{3l}\eta^l.                                               \tag{11}
$$
La primera desigualdad se deduce de los autovalores. Al desarrollar la traza, cada paseo cerrado con aristas especificadas contribuye el producto de las probabilidades de sus pasos por la esperanza del producto de los $g_e$. Los pesos de salida coinciden en el producto con los pesos de entrada por ser cerrado. En particular el peso de un paseo es el de su inverso.

Llamo simple a una aparición cuyo sitio se visita en una sola de las $2l$ aristas. Si su conjunto de monedas es disjunto de los demás, la esperanza es cero. En los otros casos, para $b$ apariciones simples,
$$
 \left|\mathbf E\prod_e g_e\right|\le (C_\delta l/\sqrt d)^b                    \tag{12}
$$
con producto sobre apariciones. En efecto, cada una de esas aristas comparte a lo sumo $4l$ de sus monedas con las demás. Condiciono a todas las monedas salvo las privadas de estas aristas. Si $d\ge8l$, quedan por lo menos $d/2$ monedas privadas en cada una y los grupos privados son independientes. Cambiar las compartidas cambia la probabilidad de una cola en a lo sumo $4l$ veces el máximo átomo de esa binomial privada. Para $m\ge1$ el máximo átomo es $O_\delta(m^{-1/2})$. Por extracción del coeficiente en el círculo se acota por
$$
 \int_0^1 |1-\delta+\delta e^{2\pi i x}|^m\,dx
 \le\int_0^1\exp(-2m\delta(1-\delta)\sin^2(\pi x))\,dx\ll_\delta m^{-1/2}.
$$
Aquí se usa $\sin(\pi x)\ge2\min(x,1-x)$ y el cambio de variable por $\sqrt m$. Comparar con el promedio sobre las compartidas prueba (12). Para $d<8l$ basta $|g_e|\le1$.

Para que la contribución no sea nula, en por lo menos uno de los dos sentidos del paseo, al menos $b/2$ de las apariciones simples han de compartir una moneda con alguna arista **anterior**. En efecto, cada simple ha de compartir y en uno de los sentidos tiene un vecino anterior. En ese mismo sentido hay al menos $(2l-b)/2$ apariciones de sitios ya vistos, pues cada sitio no simple se usa al menos dos veces. Estas dos clases de pasos son disjuntas.

Señalo los pasos de ambos tipos y dejo libres los demás. Hay a lo sumo $2\cdot3^{2l}$ elecciones incluyendo el sentido. Desde cualquier historia, el coste en probabilidad de repetir un sitio es $\le\min(1,2l\eta)$ y el de usar una moneda anterior es $\le\min(1,4ld\eta)$, por la unión de las condiciones. Sumando desde un vértice, una vez escogido el sentido se puede olvidar la condición de cierre para esta cota superior. Por consiguiente para cada $b$ el producto de (12) y los costes de los pasos es a lo sumo
$$
 (C_\delta l/\sqrt d)^b(2l\eta)^{(2l-b)/2}(4ld\eta)^{b/2}
 \le (C'_\delta l)^{3l}\eta^l .
$$
Los mínimos justifican usar las cantidades de pasos indicadas aun si alguna base sin mínimo excede uno. Absorber los patrones y la suma en $b$ en la constante y sumar sobre el vértice inicial da (11). La cancelación de $d$ permite umbrales arbitrariamente altos.

En particular, tomando $l=\lceil\log n\rceil$ y $N_0\le n^{O(1)}$, se tiene
$$
 \|B\|_{\rm op}\le \sqrt\eta\,(\log n)^2                                        \tag{13}
$$
salvo probabilidad $O_J(n^{-J})$ para todo $J$, por (11) y Markov. Se puede hacer la unión sobre un número polinómico de matrices. Esto no exige un número polinómico de máscaras.


## 4. Aplicación del lema a los primos verdaderos

### 4.1. Recorte de grados por primo incidente

Voy a quitar algunas incidencias $(p,x)$, solo en una matriz auxiliar. Cobro por cada una $D(x)/n$, lo que cubre cualquier cruce perdido en un extremo. La versión de la poda de [B-218, §1](../incidencias_altas/informe.md) que necesito se prueba como sigue. En una familia de $M$ primos, si hay $J$ sitios con grado $d>2\sqrt M$ y $V$ incidencias en ellos, entonces
$$
 V^2/M\le V+2J^2\le V+V^2/(2M).
$$
En efecto, se aplica Cauchy a los tamaños de las clases recortadas. Dos sitios distintos comparten como mucho dos primos, pues su diferencia tiene módulo menor que $n<n^{3u}$. Así $V\le2M$ y la suma de $d^2$ en esos sitios es $\le2M^2$. No se usa el determinante de B-218.

Quito primero los sitios de grado total $>2\sqrt{|P|}$, con coste $O(n^{2v-1})$. Dentro de cada intervalo diádico $P_0<p\le2P_0$ considero el grado $d$ de sus primos y aplico la misma cuenta. Las incidencias del bloque con $d>2\sqrt M$ cuestan ahora $O(Mn^{v/2-1})$ por la primera poda. Sumando en los bloques se paga $O(n^{3v/2-1})$. Descarto finalmente las incidencias de $p$ donde
$$
 D(x)>\sqrt p\,n^a .
$$
En un sitio restante para el bloque hay como mucho $2\sqrt{2P_0}$ incidencias de ese bloque. Si hay que descartar alguna, $2\sqrt{2P_0}\ll n^{-a}D(x)$. El coste es $O(n^{-a})$ por bloque por (3), en total $O(n^{-a}\log(2n))$.

### 4.2. Retornos de un compañero en una celda

Fijo $p\in P$. Considero **todos** los intervalos ordinarios de la malla de $p$ de longitud en residuos a lo sumo $p^3/n$. Llamo excepcional a $r\in P\setminus\{p\}$ si en alguno de esos intervalos la fila de $p$ recibe más de
$$
 K_p=\sqrt p\,n^{-3a}
$$
encuentros con la clase de $r$. Afirmo que
$$
 \#\{r\text{ excepcionales para }p\}\ll p/K_p^2=n^{6a}.                         \tag{14}
$$

Los encuentros en el intervalo entero tienen el paso prescrito $pr$. En la fila de $p$, sus índices reducidos son $j_0+hr\bmod p$ con $h$ en un intervalo de enteros de diámetro a lo sumo $n/(pr)$. Los $k>K_p$ puntos $(h,j)$ de la celda se encuentran en un rectángulo de área a lo sumo $p^2/r$, y los determinantes de dos diferencias son múltiplos de $p$ porque $j\equiv j_0+hr\bmod p$. Si no son colineales, su envolvente tiene área al menos $(k-2)p/2$. Basta empezar con tres no alineados y añadir cada nuevo punto a la triangulación. Dentro de un triángulo se subdivide, sobre una arista se dividen los triángulos incidentes y fuera se unen las aristas visibles con el nuevo punto. En cada caso aumenta al menos en uno el número de triángulos no degenerados y cada uno tiene área $\ge p/2$. Pero $K_p\to\infty$ y
$$
 p/(r K_p)\le n^{v/2-u+3a}=n^{-5a}.
$$
Se impone la colinealidad.

Elijo una diferencia consecutiva de abscisas positiva y mínima $h'$. La ordenada correspondiente $z$ satisface, por la misma pendiente en todas las diferencias,
$$
 1\le h'\le\frac{2n}{prK_p},\qquad |z|\le\frac{2p^3}{nK_p},\qquad
 h'r=mp+z
$$
con $m$ entero. Se tiene $h'<p$ por $p^2r>n$ y $K_p\to\infty$, luego $z\ne0$. También $|z|\le2p/K_p=o(r)$, de modo que $m\ge1$ y $m\ll n/(p^2 K_p)$, usando $mp\le 2h'r$. Hay $O(p/K_p^2)$ pares $m,z$ porque ambos son enteros **no nulos**. Cada $mp+z>0$ obtenido es $O(n)$ y divisible por $r>n^u$, lo que da $O(1)$ posibilidades de $r$ por par. Esto prueba (14), incluso si la celda se elige por separado para cada compañero.

Quito una incidencia restante $(p,x)$ si en $x$ aparece algún $r$ excepcional para $p$. Por (14) y el recuento de la progresión, el coste es
$$
 \sum_{p\in P}\sqrt p\, n^a
 \sum_{r\ {\rm excepcional}}\left(\frac1{pr}+\frac1n\right)
 \ll s n^{v/2+7a-u}=O(n^{-a}).
$$
Se ha usado $pr<n$. Nunca se han cambiado las clases ni la marca. Incluso las monedas de los primos retirados de la matriz intervienen en el grado de la marca.

### 4.3. Simultaneidad de las particiones

Primero parto cada malla en intervalos consecutivos de longitud $\lfloor p^3/n\rfloor$ salvo el último. Hay $O(n/p^2)$ intervalos porque $p^3/n\to\infty$ uniformemente. Corto las celdas también en estos extremos y en cero. En total quedan $O(n/p^2)$ piezas por primo. Cada una se descompone en intervalos diádicos ordinarios maximales contenidos en ella, con a lo sumo dos de cada longitud $2^h$. En efecto, el padre de cada maximal cruza uno de los dos extremos. Estos intervalos son los de enteros en $[b2^h,(b+1)2^h)$ con $b\ge0$. Hay $O(\log(2n))$ longitudes.

Fijo una longitud a cada lado. Los vértices son todas las parejas $(p,J)$ de cada lado para los intervalos diádicos de esa longitud contenidos en la malla y con longitud $\le p^3/n$, sin conocer las particiones. Cada primo puede aparecer en las dos partes. Para cada sitio $x$ y cada par ordenado $p\ne q$ incidente y conservado en ambos extremos, pongo una arista de peso $1/n$ entre los dos vértices que contienen sus índices, si existen. Hay a lo sumo una posibilidad de vértice por cada primo y lado en $x$.

Las monedas de la arista son
$$
 R_e=\{r\in R:I_r(x)=1\}\setminus\{p,q\}.
$$
Si el conjunto es vacío, $g_e=0$ para toda elección. Separo las demás aristas en $O(\log(2n))$ grupos por $d\le |R_e|<2d$, $d$ potencia de dos. Para cada grafo así obtenido y cada vértice $i=(p,J)$ pongo
$$
 m_i=p/n+\sum_{e\ni i} b_e .
$$
En cada sitio el peso de las aristas incidentes en $i$ es $\le \sqrt p\,n^a/n$. Para una moneda $r$, si $r=p$ no hay contribución. En otro caso los sitios contribuyentes pertenecen a los encuentros con $r$ dentro de $J$. No hay ninguno conservado si $r$ es excepcional, y quedan a lo sumo $K_p$ en caso contrario. La probabilidad de usar esa moneda en un paso es a lo sumo
$$
 K_p\frac{\sqrt p\,n^a}{n\,m_i}\le n^{-2a}.
$$
Esta cota sirve también para un solo sitio pues $K_p\ge1$ eventualmente. Las aristas de dos sitios distintos comparten a lo sumo dos monedas, por la misma diferencia entera del §4.1. Todo lo anterior se determina antes de lanzar las monedas.

Aplico (13) con $\eta=n^{-2a}$ y $N_0\le2\sum_P p\le2n^{2v}$. La estimación simultánea para todos los grafos y todos los umbrales cuesta solo la unión de un número polinómico de sucesos. Para pasar a las máscaras, en cada lado pongo el valor de la máscara en las piezas seleccionadas de la longitud correspondiente y cero en los demás vértices. Después de multiplicar cada valor por $\sqrt{m_i}$ la norma euclídea es $O(1)$, también para los centrados de módulo $\le2$. En efecto, las sumas de pesos de aristas cuestan a lo sumo $\mathbb E D^2$. Para el suelo $p/n$ se cobran solo $O(n/p^2)$ piezas activas por primo, con coste total $O(s)$. Cobrar todas las piezas diádicas posibles podría ser demasiado caro.

La forma bilineal entre los dos vectores queda acotada por $O(n^{-a}\log^2(2n))$ por grafo. Al sumar se reconstruye el producto de las máscaras sobre los cruces conservados. Para $p,q\notin C$, el primer término de $g_e$ usa exactamente $D_C(x)$. Restituir las incidencias retiradas cuesta como mucho una constante por los costes de §§4.1–4.2 contando los dos sentidos, pues $|g_e|\le1$. El error total es
$$
 O\big(n^{-a}\log^5(2n)+n^{2v-1}+n^{3v/2-1}\big)=O(n^{-\kappa}),
$$
lo que prueba (10). No se ha usado uniformidad de frecuencias ni un período común de los primos.


### 4.4. Un valor por residuo y un error menor que el cuadrado de la pérdida

Se puede prescindir de la restricción de intervalos en una franja interior corta. Sean $P_0=(n^\alpha,n^\beta]\cap\mathbb P\subset P$ con $u\le\alpha<\beta\le v$ fijos, $D_0=D_{P_0}$ y $w_0=\mathbb E(D_0-1)_+$. Supongo $A,B\subset P_0\setminus C$. Se mantiene la reserva $R$ en **toda** la banda $P$. Para cualquier $F_0\subset[1,n]$ fijado antes del sorteo se cumple (10), con las mismas probabilidades y elecciones simultáneas, para cualquier máscara acotada por uno en cada residuo de la malla, reemplazando el error por
$$
 O\left(\mathbb E1_{F_0^c}D_0^2+
       \log^3(2n)\sqrt{n^{2\beta-1}\mathbb E1_{F_0}D_0^3}\right).               \tag{14a}
$$
También se pueden restringir ambos promedios en (10) a $F_0$ y omitir el primer sumando.

Para probarlo uso en §4.3 directamente los vértices $(p,j)$ con un solo índice cada uno, sin las retiradas de §§4.1–4.2 y usando solo los sitios de $F_0$. Hay $L_0=\sum_{P_0}p\le n^{2\beta}$ vértices por lado. Además de separar por $d$ separo por $M\le D_0<2M$ con $M$ potencia de dos. Para cada grafo no vacío, con $\mu=\sum_e b_e$ y $b_e=1/n$, pongo
$$
 m_i=\mu/L_0+\sum_{e\ni i} b_e .
$$
En cada lado $\sum_i m_i=2\mu$. Desde cada vértice, un sitio aporta a lo sumo $2M$ aristas. Una moneda $r\ne p$ aparece a lo sumo en **un** sitio desde ese vértice, pues el índice fija la clase módulo $p^2$ y $p^2r>n$. La de $p$ queda excluida. Vale entonces $\eta=2M L_0/(n\mu)$ en (13), incluso si supera uno. Los dos vectores tienen norma a lo sumo $2\sqrt{2\mu}$ cada uno. El error por grafo es $O(\log^2(2n)\sqrt{M\mu L_0/n})$. Como $\sum M\mu\le\mathbb E1_{F_0}D_0^3$, Cauchy en los $O(\log^2(2n))$ grafos da (14a). Fuera de $F_0$ se pagó como máximo cuatro por pareja ordenada.

Por sí sola, la unicidad de ternas da $\mathbb E D_0^3\ll1+n^{3\beta-1}$ por desarrollo y (3). Con $F_0=[1,n]$ ya resulta un error $O(n^{-(2-5\beta)/2}\log^3(2n))$ de potencia para $\beta<2/5$.

**Aplicación de B-218.** Usando además [B-218, (1) y (8)](../incidencias_altas/informe.md), con [revisión, §§4 y 7](../../reviews/lectura_incidencias/informe.md), para $\beta\le0{,}37$ se obtiene el error
$$
 O\left(n^{-(3-7\beta)/4}\log^5(2n)\right).
                                                                                \tag{14b}
$$
En particular con $\alpha=0{,}368$, $\beta=0{,}3685$ vale $o(w_0^2)$ para **toda** elección de clases. Este refuerzo usa un resultado previo del proyecto, mientras que (14a) no lo necesita.

En detalle, cubro $P_0$ con $O(\log(2n))$ bloques completos $(Q,2Q]$ empezando por $Q=n^\alpha$ y duplicando. Si el último rebasaría $n^\beta$, uso $(n^\beta/2,n^\beta]$ como último, permitiendo solapamiento. Para $n$ grande, $n^\beta/2\ge n^\alpha$. Para cada bloque de $N_Q$ primos, de grado $d_Q$, pongo $g_Q=d_Q1_{\{d_Q\le 2\sqrt{N_Q}\}}$. La entrada de B-218 es
$$
 \sum_{x=1}^n g_Q^3\ll n+N_Q^2\sqrt{N_Q\lceil n/Q^2\rceil}
 \ll n^{(1+3\beta)/2}.
$$
Se aplica (8) con todas las parejas, pesos uno y $b=2$, y se traduce la potencia factorial por (1) de allí. Los dos momentos menores cuestan $O(n)$ por (3). Los exponentes $\log_n Q$ permanecen en el intervalo uniforme $[1/e,0{,}37]$. Se usa aquí el mismo recuento de primos por bloque de B-218, $N_Q\sim Q/\log Q$. Además $\sum_x(d_Q-g_Q)^2\le2N_Q^2$ por §4.1.

Pongo $F_0=\{D_0\le 2\sum_Q g_Q\}$. En su complemento $D_0\le2\sum_Q(d_Q-g_Q)$, ya que los bloques cubren la franja. Por Hölder,
$$
 \mathbb E1_{F_0}D_0^3\ll n^{(3\beta-1)/2}\log^3(2n),\qquad
 \mathbb E1_{F_0^c}D_0^2\ll n^{2\beta-1}\log^2(2n).
$$
Sustituir en (14a) da (14b). Para precisar la comparación con $w_0$, en cualquier subfranja fija con el mismo extremo inferior y extremo superior $\beta'\le\beta$ se repite la cuenta con su propio grado $D'$ y conjunto bueno $F'$. Allí $\mathbb E1_{F'}D'(D'-1)=\log^2(\beta'/\alpha)+o(1)$ por (3). Por Cauchy el cuadrado de este promedio es a lo sumo $w_0\,\mathbb E1_{F'}(D')^3$. Con $\beta'=0{,}3682$ se tiene $w_0\gg n^{-0{,}0523}/\log^3(2n)$. El exponente de ahorro en (14b) es $0{,}105125>2\cdot0{,}0523$ para $\beta=0{,}3685$.

## 5. Qué queda de los cuantiles y qué daría una mejora de $1/e$

### 5.1. El grado total y las monedas

Tomo $R=P$. La función $h_t(D-2)$ es una combinación no negativa de los $1_{H_j}$, $j\ge t+2$, con suma de coeficientes $\le1$ al telescopar sus incrementos. La estimación (10) da, simultáneamente,
$$
 G^C_\gamma(1_{\{D_C\ge t\}})
 \le \max_{j\ge t+2}G_\gamma(1_{H_j})+O(n^{-\kappa}).                          \tag{15}
$$
También se conserva la referencia binomial más precisa de (10). Si todos los cruces de interés tienen el mismo grado $d_*$, la referencia se reduce a multiplicar la matriz sin marca por $h_t(d_*-2)$. Si se exceptúa una masa de cruces $\epsilon=\mathbb E1_{\{D\ne d_*\}}D_A D_B$, el coste adicional es $\le4\epsilon$. En particular, dividir los empates del grado mediante la fluctuación de una muestra aleatoria no da por sí mismo una correlación de tamaño fijo. Más generalmente, en $|D-d_*|\le h$ con $0\le h\le d_*/2$ y $d_*\to\infty$ se paga además $O_\delta(h/\sqrt{d_*})$ por la variación de la cola, ya que cada ensayo nuevo cambia la probabilidad en a lo sumo el máximo átomo anterior por §3.1 y $\mathbb E D^2\ll1$. Aquí $\epsilon$ pasa a ser la masa fuera del intervalo. Se pueden usar dos umbrales consecutivos y su combinación convexa para marcar una proporción común en el empate. Una regla que elija individualmente los puntos del empate no está cubierta por (10).

En la escala de la ficha se necesita una tercera familia de masa fija. Se tiene $s_C=\delta s+o(1)$ con probabilidad tendente a uno por la varianza $\delta(1-\delta)\sum p^{-2}$. Si $\delta=1/3$ y $0<\gamma<\log(v/u)/4$, con probabilidad tendente a uno $s_C\ge\gamma$ y además para todo entero $T\ge12$ a la vez se cumple
$$
 \boxed{L_\gamma(H_T)\le
   9\,G^C_{\gamma/4}\left(1_{\{D_C\ge \lfloor T/4\rfloor\}}\right)
   +O_\gamma(1/T+n^{-\kappa}).}                                                \tag{16}
$$
Así, a la escala de una constante fija y ajustando la masa mínima y el umbral por factores fijos, ni una tercera familia elegida al final ni una marca que conozca los signos en cada punto del recorte pueden superar lo detectable por una muestra aleatoria. Aquí la comparación admite optimizar los signos de nuevo. El término $1/T$ es relevante en la escala $w$ si $Tw$ permanece acotado.

**Prueba.** Para cada $T\le |P|$ con pruebas, fijo antes del sorteo un par que alcanza $L_\gamma(H_T)$. Elijo el lado $S$ de mayor $\mathbb E1_{H_T}X_S^2$ y su máscara $f$, de modo que esa energía es al menos $L_\gamma(H_T)$. Doy a los primos independientemente tres colores equiprobables. El tercer color es $C$ en toda la banda. Uso solo los primos de $S$ del primer color para $A'$ y los del segundo para $B'$. Abrevio $h=h_{\lfloor T/4\rfloor}(D-2)$. Al principio mantengo el centro de $S$ y escribo $Y_i$ para la suma de los $y_p$ del color $i$ de §2.1 en $S$. Entonces
$$
 \mathbf E\,\mathbb E hY_1Y_2=\tfrac19\mathbb E h(X_S^2-V).
$$
Esto cuenta cada pareja ordenada distinta con probabilidad $1/9$. Se tiene $\mathbb E h V\le4\Delta(H_{\lfloor T/4\rfloor+2})\ll1/T$. En $H_T$ se cumple $h\ge1-O(1/T)$ por Chebyshev para la binomial con $T-2$ ensayos y monotonía. En efecto su media excede $T/4$ en $(T-8)/12$ y su varianza es $O(T)$. Por tanto la esperanza es $\ge L_\gamma(H_T)/9-O(1/T)$.

Para un primo $p$, cambiar su color varía $\mathbb E hY_1Y_2$ en $O(\mathbb E I_p D)=O(1/p)$ por (3) fila a fila, pues $p|P|/n\le n^{2v-1}$. La misma sensibilidad rige en las masas de cada grupo y los numeradores de sus medias. Para recordar la concentración que se usa aquí, al revelar los colores de uno en uno las diferencias de esperanzas condicionadas tienen media condicional cero y módulo $\le K/p$ para cierta constante $K$. Por convexidad, el momento exponencial a parámetro $z$ está acotado condicionalmente por $\cosh(zK/p)\le\exp(z^2 K^2/(2p^2))$. Iterar, aplicar Markov y optimizar $z$ en cada cola da probabilidad $\le 2\exp(-c b^2 n^u)$ de desviación $>b$, pues $\sum p^{-2}\ll n^{-u}$. Con $b=n^{-u/4}$ se cubren todos los $T$ simultáneamente. En particular las masas son $\ge\gamma/4$ y el recentrado cambia la expresión en $O_\gamma(b)$ por $\mathbb E D^2\ll1$. Ahora (10) sustituye $h$ por la marca real con los mismos $A',B'$. Se tiene $\kappa<u/4$. La conclusión sobre el máximo depende solo de $C$, por lo que su probabilidad bajo la ley marginal es al menos la del suceso anterior. Para $T>|P|$ el lado izquierdo es cero. Esto demuestra (16).

### 5.2. Aplicación y límite

La pregunta por una cota positiva uniforme en alguna banda se puede formular con un único recorte por el grado total. Sea $s_0=\log(v/u)$ y, por ejemplo, $T=\max(12,\lceil s_0^2/(2w)\rceil)$ para cada asignación. Para $n$ grande, $w>0$ por (3). A lo largo de toda sucesión con $w\to0$, entonces $Tw\to s_0^2/2$ y
$$
 \mathbb E1_{H_T}D(D-1)\ge s_0^2/2-o(1),
$$
pues el complemento cuesta a lo sumo $(T-1)w$ en (3). Se retiene así una masa fija de parejas ordenadas. Si se forzara $L_\gamma(H_T)\ge c>0$ en todos los perfiles con $w$ suficientemente pequeño, (6) y (4) darían un margen fijo en $G_{\gamma/3}(1_{H_T})$ en cualquier sucesión con $w\to0$. El mismo razonamiento vale si se parte de cualquier correlación con una marca soportada en $H_T$, o si $T$ es otro umbral tendente a infinito en tales sucesiones. No se ha probado ese margen.

Para máscaras constantes por primo se comprueba directamente que $G_{\gamma/3}(1_{H_T})\ll w+n^{2v-1}$, incluso con cualquier marca de módulo $\le1$ en el recorte. En la prueba de (5) se aplican los cuadrados en $E$ con $c_p=f_p-b_A$ y con los del otro lado, y después Cauchy. Para las celdas generales la siguiente implicación está **condicionada** a [B-227, (19c)](../energia_espectral/informe.md), pendiente de revisión al encargo. Con $\lambda=\max(n^{-\theta},\max_p H_p p^2/n)$, $\theta=\min(3u-1,1-2v)/1000$, esa estimación aplicada a productos de signos da $G_{\gamma/3}(1_{H_T})\ll w+\lambda\log^3(2/\lambda)$. Su obstrucción sin marca adicional en el intervalo entero, (19f), sería $G_{\gamma/3}(1)\ll\lambda\log^3(2/\lambda)$ incluso sin pérdida pequeña. Las diferencias de (6), (7) y (10) frente a esas dos premisas son el recorte total **fijado**, el coste diagonal en ese recorte y la comparación con la muestra aun si $w$ no es pequeño. Para aplicar (19c) o (19f) con error decreciente se exige $\lambda=o(1)$, por ejemplo $H_p=\lfloor n^{1-\theta}/p^2\rfloor$.

Con esas hipótesis, el margen anterior excluiría toda sucesión con $w\to0$. Daría algún $c_0>0$ con $w\ge c_0$ para toda elección y todo $n$ grande. En una cobertura a cualquier corte fijo $\xi\in(\exp(-1-c_0),1/e)$, los primos de la banda están disponibles, incluso si $u=1/e$. La suma de los tamaños de las clases es $(-\log\xi+o(1))n$ por el cálculo de masas y un redondeo por primo. Tendría que ser al menos $(1+c_0)n$ porque la pérdida no disminuye al añadir clases. Por monotonía de la cobertura y dejando bajar $\xi$ resultaría $\limsup\varepsilon_n\le\exp(-1-c_0)$. El argumento es sobre todas las asignaciones, sin exigir al comienzo una cobertura ni introducir varias clases por primo.


## 6. Prueba de esfuerzo con grado constante y una marca en un cuantil

Es un modelo de incidencia. Se basa en [campoTernas, §§1–2](../../../concentracion/ronda8/campoTernas.md), con tres cambios. Uso característica dos para tener caracteres reales, reparo casi todas las parejas ausentes con grupos del mismo grado que el soporte y elijo la tercera familia por la última coordenada de las etiquetas. La malla de cada fila tendrá el tamaño formal del módulo. En esta sección $q$ es el tamaño de un cuerpo y no un primo de la banda.

### 6.1. El soporte y la reparación

Tomo $q=2^{8m}$ con $m\to\infty$, $F=\mathbb F_q$, $r=\sqrt q$, $K=\mathbb F_{16}\subset F_r=\mathbb F_r\subset F$, $n=q^{19}$ y módulo formal $P_*=q^7$. Los cuerpos se pueden tomar como las raíces de $X^{2^j}-X$ en un cierre algebraico de $\mathbb F_2$ para $j=4,4m,8m$. Son cuerpos por la potencia de Frobenius, tienen las cardinalidades indicadas por separabilidad y se anidan por divisibilidad de los exponentes $j$. El exponente formal $7/19$ está entre $1/e$ y la raíz.

Sea $\mathcal T\subset F\setminus\{0\}$ de tamaño $\ell=q/4$, que especificaré en §6.3. Hay una fila por etiqueta $(t,z)\in\mathcal T\times F^6$ y la masa formal por fila es $1/P_*$. Las posiciones son
$$
 (U,V,W,Y,Z)\in(F^6)^3\times F^2,\qquad U_6=0 .
$$
Con $J$ alternante invertible, por ejemplo tres bloques que intercambian coordenadas consecutivas, la incidencia exige
$$
 z=U+tV+t^2W,\qquad Y+tZ=z^{\mathsf t}JW .
$$
En cada fila se eligen libremente $V_1,\ldots,V_5,W,Z$, luego hay $q^{12}=n/P_*$ posiciones. Dos etiquetas con parámetros distintos $t,s$ fijan $U,V$ en función de $W$ con coeficiente $ts$ de $W$ en $U$, por interpolación de las dos primeras ecuaciones. Así $U_6=0$ fija $W_6$ y las segundas ecuaciones fijan $Y,Z$. Quedan $q^5=n/P_*^2$ sitios. Tres parámetros distintos determinan $U,V,W$ por interpolación cuadrática, luego también $Y,Z$. Dentro de cada parámetro las etiquetas son disjuntas.

Por alternancia la condición para $t$ es
$(Y-U^{\mathsf t}JW)+t(Z-V^{\mathsf t}JW)=0$. Donde ambos coeficientes se anulan, en un conjunto $H_0$ de $q^{17}$ sitios, el grado vale $\ell$. En el resto vale cero o uno. Cada fila toca $H_0$ en $q^{11}$ sitios al imponer el valor de $Z$.

Reparo las parejas del mismo $t$ usando solo huecos exclusivos y retirando el mismo número de incidencias simples de cada fila. No se toca $H_0$. Para cada $t$ identifico las $q^6$ etiquetas con pares $(x,y)$ donde $y$ recorre un cuerpo $L_0$ de tamaño $M=4q^5$ y $x$ recorre $\ell$ elementos distintos de ese cuerpo. La identificación es una biyección arbitraria. Elijo $q^5$ valores de $a$ en $L_0$ y todos los $b,c\in L_0$. En un nuevo sitio por cada triple coloco las $\ell$ etiquetas del gráfico
$$
 y=ax^2+bx+c.
$$
Para dos etiquetas con $x$ distintos, dados $a$ y las dos ordenadas, $b,c$ están determinados. Así se obtienen $q^5$ encuentros por pareja. Tres etiquetas determinan a lo sumo un gráfico por interpolación. Cada pareja de abscisa igual se coloca en otros $q^5$ huecos exclusivos con grado dos.

Se necesitan $\ell q^5 M^2=O(q^{16})$ sitios de gráficos y $\ell^2\binom M2 q^5=O(q^{17})$ sitios de grado dos, frente a por lo menos $3n/4$ huecos iniciales por masa. Por etiqueta hay $q^5 M+(M-1)q^5=O(q^{10})$ incidencias nuevas frente a $q^{12}-q^{11}$ simples distintas disponibles. La reparación es por tanto posible, conserva los tamaños y la unicidad de ternas y deja exactamente $q^5$ encuentros por cada pareja distinta. En $H=H_T$ para cualquier $3\le T\le\ell$, el grado es constante $\ell$ y
$$
 H=H_0\ \cup\ \{\text{sitios de gráficos}\},\qquad
 \Delta(H)=\frac{\ell}{q^2}+O(q^{-2}),\qquad
 w=\frac1{4q}+O(q^{-2}).                                                      \tag{17}
$$

### 6.2. Todas las máscaras sin marca y con muestra

Asigno a cada fila $P_*$ índices posibles, cada uno usado exactamente $q^5$ veces. Puedo elegirlos de modo que simultáneamente
$$
 G_\gamma(1_H)=o(q^{-1})\quad\text{para cualquier masa mínima y todas las máscaras},
 \qquad
 G^C_\gamma(1_{\{D_C\ge t\}})=o(q^{-1})\quad(t\ge3)                             \tag{18}
$$
en la segunda conclusión con probabilidad tendente a uno sobre una muestra de parámetro fijo $\delta\in(0,1)$ tomada en todas las etiquetas. Se permiten incluso todos los valores de máscara en cada malla sin restricción de intervalos.

En efecto, sorteo independientemente un índice uniforme para cada incidencia en $H$. Por fila e índice el número de usos tiene media $O(q^4)$ por §6.1. La probabilidad de exceder $q^5$ es $\le (O(1)/q)^{q^5}$ por unión sobre los subconjuntos de $q^5$ incidencias y $\binom{N}{b}\le(eN/b)^b$ (por la integral de $\log t$). Para dos etiquetas distintas, en los $\le q^5$ encuentros de $H$ se emplea un mismo índice fijado del primer extremo doce o más veces con probabilidad $\le q^{-24}$ por la misma unión. Hay $O(q^{14})$ pares de fila e índice y $O(q^{21})$ consultas de dos etiquetas y un índice. Con probabilidad tendente a uno no ocurre ninguna de esas excepciones. En ese caso se puede rellenar el resto de cada fila con las multiplicidades exigidas.

Para máscaras y familias fijas, la esperanza de $\mathbb E1_H X_A X_B$ es el valor con las medias de las máscaras en cada fila. Para las medias, el valor en el intervalo entero es cero por los encuentros exactos y los dos centrados. Quitar el complemento de $H$ cuesta $O(q^{-2})$ por los sitios de grado dos. Las contribuciones sorteadas de los $O(q^{17})$ sitios de $H$ son independientes, cada una de módulo $O(q^{-17})$ incluyendo su peso $1/n$. Por la prueba exponencial de §5.1 la probabilidad de una desviación $>q^{-5/4}$ es $\le 2\exp(-c q^{29/2})$. Por (1) bastan signos. El total de elecciones de familias y signos es $\exp(O(q^{14}))$ contando $O(q^7)$ filas y $q^7$ valores por fila. Esto demuestra la existencia de una asignación de índices con la primera conclusión de (18) y los dos controles de multiplicidad. La fijo antes de elegir $C$.

Para la segunda aplico (11) a $H$ con vértices de fila e índice individual, pesos de arista $1/n$ y suelo de peso por vértice $q^{-14}$, sumado a sus pesos de salida. Los pasos desde un vértice que utilizan una moneda concreta solo visitan a lo sumo once sitios por la multiplicidad anterior. Al excluir los dos extremos del conjunto de monedas, cada arista usa $\ell-2$ monedas. Dos sitios distintos comparten a lo sumo dos por la unicidad de ternas. Así basta $\eta=11\ell q^{-19}q^{14}=O(q^{-4})$ y las normas de los vectores ponderados son acotadas porque el suelo suma $O(1)$ y $\mathbb E D^2=O(1)$. Por (13) con parámetro $q$ la comparación con $h_t(\ell-2)$ veces la matriz de $H$ cuesta $O(q^{-2}\log^2 q)$ para todos los umbrales a la vez. Ningún sitio fuera de $H$ alcanza $t\ge3$. Esto termina (18).


### 6.3. Igualdad asintótica en los dos coeficientes

Fijo una forma lineal no nula sobre $\mathbb F_2$ en $F$ que se anule en $F_r$ y sea $\chi$ su carácter con valores $\pm1$. Para un subespacio binario $J_0$ denoto
$$
 J_0^\perp=\{z:\chi(zy)=1\text{ para todo }y\in J_0\}.
$$
El emparejamiento es no degenerado por la invertibilidad de multiplicar por un escalar no nulo. Por álgebra lineal $|J_0^\perp|=q/|J_0|$ y $(J_0^\perp)^\perp=J_0$. Elijo subespacios binarios
$$
 F_r\subset U_0=K^\perp\subset U_1\subset U_2,\qquad
 |U_0|=q/16,\quad |U_1|=q/8,\quad |U_2|=q/4.
$$
La primera inclusión usa $K\subset F_r$. Tomo $\mathcal T=t_0+U_2$ con $t_0\notin U_2$.

Para un subespacio $U_i$, $i=0,1$, uso dos clases laterales de parámetros $t_0+U_i$ y $t_0+\tau+U_i$ con $\tau\in U_{i+1}\setminus U_i$, incluyendo todas sus etiquetas en $A,B$ respectivamente. Doy a cada etiqueta el signo constante por fila $\chi(z_6/t)$. La media es cero en cada familia. En $H_0$ son uniformes independientes $V_6=v_0,W_6=w_0$ y en el parámetro $t$ se tiene $z_6/t=v_0+tw_0$. La suma de un carácter sobre un subespacio es cero si no es trivial allí, por traslación. Así, con $k_i=|U_i|$,
$$
 X_A X_B=k_i^2\,1_{\{w_0\in U_i^\perp\}}\chi(\tau w_0)\quad\text{en }H_0 .       \tag{19}
$$
Fuera de $H_0$ el producto siempre es cero por la disjunción de los parámetros. Para $i=1$ se obtiene $\mathbb E1_H |X_A X_B|=k_1/q^2=\Delta(H)/2+O(q^{-2})$. Por (18) esto alcanza el coeficiente $1/2$ de (6) con, por ejemplo, $\gamma=1/16$.

Para $i=0$ hay ocho valores $\omega$ de $K$ con $\chi(\tau\omega)=-1$ y otros ocho con signo positivo, pues $\tau\notin K^\perp$. Construyo $C$ de la forma siguiente.

* Para cada uno de los ocho valores negativos elijo una clase lateral $t_\omega+F_r$ de parámetros, disjuntas entre ellas y contenidas en $\mathcal T$ fuera de los parámetros de $A,B$. Fijo $b\in F\setminus F_r$. En esos parámetros incorporo a $C$ solo las etiquetas con $z_6/t-t\omega\in bF_r$.
* Elijo otros dos parámetros disponibles $t_*,t_*+a_*$ en una nueva clase lateral de $F_r$, con $a_*\in F_r\setminus\{0\}$. Elijo $\omega_*$ con $\chi(a_*\omega_*)=-1$ e incorporo de esos dos parámetros solo las etiquetas con $\chi(z_6/t-t\omega_*)=1$.
* Incorporo todas las etiquetas de los $m_0=q/8-8r-2$ parámetros restantes fuera de $A,B$. Hay espacio para las elecciones anteriores porque $q/8$ es múltiplo de $r$ y $q/(8r)\to\infty$.

Pongo $T=m_0+9$. Las masas son $s_A=s_B=1/16$, $s_C=(m_0+9)/q\to1/8$ por las proporciones $1/r$ y $1/2$ de las selecciones parciales. Se tiene $T w\to1/32$ por (17).

En $H_0$, si $w_0-\omega\notin bF_r$, el grupo de $\omega$ aporta exactamente una etiqueta a $D_C$. En efecto $F_r(w_0-\omega)$ y $bF_r$ son rectas distintas en el espacio de dimensión dos sobre $F_r$ y se exige $v_0+t(w_0-\omega)\in bF_r$. Para $w_0=\omega$ aporta $r1_{\{v_0\in bF_r\}}$. En particular, cuando $w_0\in K$, todos los grupos salvo el del posible valor igual aportan uno. Los dos parámetros extra aportan entonces uno entre los dos porque $\chi(a_* w_0)=1$.

Por tanto para los ocho $w_0\in K$ positivos la marca $D_C\ge T$ siempre vale uno, y para los ocho negativos solo vale uno si $v_0\in bF_r$, con probabilidad $1/r$. Fuera de $K$ el producto (19) vale cero. Con $k_0=q/16$ se obtiene
$$
 \mathbb E1_{\{D_C\ge T\}}X_A X_B
 =\frac{k_0^2}{q^2}\frac8q(1-1/r)
 =\frac{k_0}{2q^2}(1-1/r)
 =\tfrac14\Delta_{A,B}(H)+o(q^{-1}).                                          \tag{20}
$$
Los sitios de gráficos contribuyen $O(q^{-2})$ a $\Delta_{A,B}(H)$. Así (18) y (20) alcanzan el coeficiente $1/4$ de (7) en su versión para los dos extremos. La masa de cruces de $A,B$ que pasa el umbral tiende al **75 %**. En efecto todos esos cruces están en $H_0$ con multiplicidad constante $k_0^2$. Exceptuando $O(r)$ valores de $w_0$ pertenecientes a los ocho conjuntos $\omega+bF_r$, cada grupo de $\omega$ aporta uno. Para la mitad de los valores de $w_0$, con $\chi(a_*w_0)=1$, los dos parámetros finales aportan uno. Para la otra mitad, sus signos coinciden y aportan dos o cero con igual probabilidad en $v_0$. Retirar las excepciones afecta la proporción en $O(1/r)$.

Este contraste muestra por qué (10) no se puede atribuir a cualquier $C$ en este modelo a escala $o(w)$. También muestra el peligro de identificar una marca por grado parcial con una marca por el grado total en un átomo. Los resultados de la banda verdadera en §§2–5 no dependen de realizar aquí las progresiones aritméticas.

## 7. Relevo y comprobación

### 7.1. Primer obstáculo y siguiente ensayo

La comparación aleatoria conserva una función del grado total. La versión optimizada de (6) elimina de la parte principal toda distinción entre umbrales de una tercera familia y marcas arbitrarias, a costa de cambiar las pruebas y fijar un recorte total. Ninguna de las dos cuentas produce un sesgo de orden uno en ese recorte. Incluso las cuotas y las mallas del modelo de §6 permiten el término de la diagonal. Que exista tal concentración en clases reales, o que se pueda excluir, sigue abierto. No cambia la cota general de Erdős 688.

**Ensayo siguiente.** En la franja de §4.4 con el $T$ de §5.2, tomar $H=H_T$, una sola familia de partida $P$ y las mallas de $H_p=\lfloor n^{1-\theta}/p^2\rfloor$ celdas iguales salvo redondeo de §5.2. Sobre los sitios de $H$ tomar probabilidad proporcional a $D(x)^2$ y desde $x$ elegir una de las $D(x)$ etiquetas $i=(p,J)$ activas al azar. Sea $m$ la marginal de las etiquetas y $\alpha_i=|J|/(p^2s)$. El primer test es buscar un conjunto $U\subset H$ de probabilidad entre $1/4$ y $3/4$ para el cual el paso de sitio a etiqueta y vuelta a sitio por la ley condicional cruce de $U$ a su complemento con probabilidad conjunta $\le1/16$.

En efecto, sea $a_i=\Pr(U\mid i)$, con valor cero cuando $m_i=0$. El flujo dirigido pedido es $\sum_i m_i a_i(1-a_i)$. Entonces $\operatorname{Var}_m(a_i)\ge1/8$. Eligiendo como máscara $f_i=a_i$, la covarianza entre $1_U(x)$ y $X_P(x)/D(x)$ bajo la ley de sitios es esa misma varianza, porque restar la media según $\alpha$ no afecta a la covarianza. Por Cauchy y la masa de parejas de §5.2, $\mathbb E1_H X_P^2\gg1$. El solo reparto de §2.1 aplicado a $P$ obligaría al margen de §5.2 en $G_{s_0/3}$ para $w\to0$, usando, por ejemplo, $s_P\ge(9/10)s_0$ y la cota $2/5$ allí. Queda por demostrar la existencia de ese corte.

Para discriminar entre el modelo y las clases, estudiaría primero cortes $U$ por intervalos de posiciones de masa cercana a la mitad, luego uniones de intervalos. Dos sitios distintos enlazados por la etiqueta $(p,J)$ deben satisfacer $x-y=p(hp+r)$ con $|r|<|J|$ para celdas ordinarias, y la contribución dirigida del camino $x,i,y$ es exactamente
$$
 \frac{D(x)D(y)}{\big(\sum_{z\in H}D(z)^2\big)
                    \big(\sum_{z\in H:I_i(z)=1}D(z)\big)} .
$$
Habría que controlar **simultáneamente** esos saltos en todos los primos para demostrar algún corte de poco flujo o descartar esta familia de cortes. (14) solo controla los retornos de un compañero, sin el peso del grado en los dos sitios. El sorteo libre de índices de §6 tampoco conserva esos saltos.

### 7.2. Procedencia y alcance del control

Leí las seis fuentes de B-231 y consulté además el informe de B-218 y la revisión de sus ingredientes usados en §4.4. El planteamiento del §8.1 de B-227 se ha utilizado como motivación, y (19c) y (19f) en las implicaciones condicionales indicadas. Los antecedentes de la fila y del modelo y los argumentos clásicos aparecen acreditados en sus secciones. El reparto de vectores usa la idea de matrices de covarianza subisotrópicas en el redondeo aleatorio. Se ha incluido la prueba completa para (9c). Las consultas de navegación a estado, mapa, diario e intentos no constituyen una revisión global de esas líneas. Sin remoto configurado. La referencia local `main` comprobada en `86ddcedb111eab914541e8be1f171428cd4d0a8b`, versiones 68/10/109, conserva las fuentes usadas en la copia de cabecera.

Huellas SHA-256, las seis primeras de la ficha.

```text
8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03  research/packets/energia_espectral/informe.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
f257fe51dc0af9a703b07baf494dadfb9a9f64c5e0998f709c16f42d2b8a2fb9  research/packets/ecos_traslados/alcance.md
286ed9a869cd813f829bc31fe0eb90d87f3be911b0a53dd4d822fa36074b8832  research/packets/restriccion/alcance.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4  research/packets/incidencias_altas/alcance.md
f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d  research/packets/incidencias_altas/informe.md
c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec  research/reviews/lectura_incidencias/informe.md
70e8df110926784f3d1123392dbcc2877cc2814d28a00258f8f1548c93dfb743  research/packets/energia_espectral/verificar.py
a9735229967bfdcaae66649e0b9b37b591c5d8c5e724b9cf9d5a36d87d50f689  research/packets/marca_alta/verificar.py
```

Linux x86_64, Python 3.12.14 y Git 2.56.1. Comandos desde la raíz de la copia.

```sh
for opt in '' '-O'; do
  for name in energia_espectral marca_alta; do
    python3 -B $opt research/packets/$name/verificar.py
    echo codigo=$?
    python3 -B $opt research/packets/$name/verificar.py --self-test
    echo codigo=$?
  done
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/marca_alta/verificar.py
git diff --check
for f in research/packets/marca_alta/{informe.md,verificar.py}; do
  git diff --no-index --check /dev/null "$f"
  echo codigo=$?
done
python3 -B tools/check_public.py
```

El control de ambos paquetes dio las mismas salidas con y sin optimización.

```text
CONTROL_OK aritmética (60, 1650, 834, 360) criba 20 frecuencias (320, 114, 186) perfiles (144, 432, 166, 129, 56) marcas 60
codigo=0
VIOLATION: normalización de (9) 2 1 -2 traza 4
codigo=10
CONTROL_OK umbrales (9, 273, 1536, 91) bloques (708, 70) cuadrados (18225, 4, 132) retornos (14274, 17719, 2569) mallas (33, 8004, 258252) trazas (4, 9700, 3280, 604) gráficos (1024, 8128, 57344) modelo (65536, 6144, 6151, '24067/32768', '255/536870912')
codigo=0
VIOLATION: descuento de los extremos 397 4 1 -4700/81 -17860/243
codigo=10
RESULT: PASS (0 error(s), 0 warning(s))
2201 archivos, 406 módulos, 221 lemas y objetivos, 90 investigaciones y 6 reservas. Control local OK.
```

El verificador propio solo usa enteros y fracciones de la biblioteca estándar. Contrasta nueve asignaciones en $n=397,523,640$ con exponentes $0{,}37$, $0{,}499$. La primera versión de este ensayo usaba $0{,}49$ y no había cuatro primos en $397$. Se corrigió el extremo para poder probar dos familias de dos primos. En 273 recuentos por colores y umbral se compara la esperanza exacta con el descuento de los dos extremos. La mutación obligatoria descuenta uno y fracasa ya en el centro de grado cuatro. En los mismos perfiles se cotejan 1536 pares de signos y el doble centrado, incluidas marcas vacías. Hay 708 elecciones de semibloque, 70 perfiles de varianza y 18225 pruebas puntuales del complemento de (9b), entre las que cuatro con producto no nulo saturan el paso y 132 fallarían con $c=1/2$.

Los retornos usan 14274 parejas ordenadas de primos de la banda $0{,}37$, $0{,}49$ con centro común, 17719 ventanas y 2569 casos de colinealidad forzada por área. El ensayo de (14a) comprueba 33 grafos con 8004 aristas y 258252 consultas de moneda, incluyendo reservas parcialmente exteriores. La prueba de (11) compara las trazas cuarta y sexta por multiplicación y por enumeración de 9700 paseos para dos umbrales, con 3280 anulaciones por aparición aislada y 604 casos de contribución no nula en que se necesita invertir el sentido para cumplir el recuento. El modelo contrasta 1024 parábolas sobre el cuerpo de 16 elementos y el cálculo de §6.3 para $q=65536$, agrupando los valores de $V_6$ según sus dos coordenadas. Se obtiene la proporción $24067/32768$ y la correlación $255/536870912$ de (20). No se enumeran los $q^{19}$ sitios.

El lint estricto y el control público pasaron. La comparación de espacios en los dos ficheros nuevos se hizo también contra el fichero vacío, sin diagnóstico, con código uno por la diferencia de contenido. Es una entrega de prueba escrita y controles de identidades finitas. No se ha ejecutado Lean. Los controles no certifican la prueba asintótica ni la separación convexa de (9c). Pendiente la lectura independiente sobre las huellas finales.
