# B-108 · Rigidez conjunta y redondeo de las clases breves

Codex, Orca, 26 de diciembre de 2026. Argumento del autor pendiente de revisión.

Sea $L=\log n$, $N=n/L$, $c_n=1/e+\xi/L$ con $\xi$ fijo. En $[1,n]$ se elige una clase completa por primo $n^{c_n}<p\le n$. Sean $d_i$ la multiplicidad, $R_i=(d_i-1)_+$, $W=\sum R_i$, $H_i=1_{d_i=0}$ y $h=\sum H_i$.

**Resultado.** Con el perfil de la ronda 5 y una corrección en el 2,05 % central del intervalo obtengo

$$
 e\xi+\frac{114W-1426h}{994.8769625\,N}\le 0.149446+o(1).
 \tag{1}
$$

En particular si $h=o(N)$ se exige $e\xi\le 0.149446$. La constante también acota $C$ por arriba. La mejora es de reparto y vale para mezclas de clases. En §4 pruebo que para las filas altas se puede mantener **cada marginal exactamente**, eliminar todos los cruces y satisfacer simultáneamente pruebas de reparto en todas las progresiones aritméticas mediante un conjunto residual auxiliar. Queda abierta la realización de ese residual por las clases bajas. No supongo igualdad entre $C$ y ningún certificado superior.

## 1. Holgura y geometría

Uso el perfil $f$ de [verificar_perfil.py](../../../concentracion/ronda5/verificar_perfil.py), de integral $A=50047/50$, reflejado en $1/2$. Escribo $f_r=f-r$ para $r=0,6$, $A_r=A-r$. Denoto por $S_k(t)$ la suma centrada de $f_r$ de longitud $k$, por $M_r$ el máximo de todas las configuraciones y por $J_r=\int_0^1(M_r-A_r/t)\,dt$ su coste sin normalizar. Para una fila $P$ con posiciones normalizadas $i/n$, paso $t=p/n$, pongo $D_r(P)=M_r(t)-\sum_P f_r$.

Por concavidad y simetría el máximo de longitud dada es el centrado. Si $1/m<t<1/(m-1)$ las clases completas tienen longitudes $m,m-1$ y ambas centradas son admisibles. Las más cortas se pueden ampliar de dos en dos para el máximo continuo. Los recíprocos usan los máximos efectivos y no influyen en las integrales. Por el TNP con resto $O(x/\log^3 x)$ y suma parcial, $\sum 1/p=1-e\xi/L+O(L^{-2})$, y $N^{-1}\sum\delta_{p/n}$ converge a $dt$ en cada $[\delta,1]$. Para un peso de variación acotada, cualquier suma de clase completa difiere de su integral dividida por $t$ en $O(1)$ por comparación con rectángulos, incluyendo los extremos. Por tanto podemos truncar en $\delta$ con error $O(\delta)$ en el límite. En particular

$$
 \sum_P D_r(P)+\sum_i f_r(i/n)(R_i-H_i)
 =N(J_r-A_r e\xi+o(1)).
 \tag{2}
$$

En el perfil original sea $\kappa=J_0/A-e\xi$. Con $h=o(N)$ se tiene $120W+\sum D_0\le (A\kappa+o(1))N$.

Sean $z=1-2x$ en cada nudo interior de la mitad izquierda y $c_z>0$ la caída de pendiente allí. Si la fila tiene longitud $k$ y su centro dista $d$ de $1/2$, la pérdida de traslación es exactamente
$$
 S_k-\sum_P f_r=\frac12\sum_{a\in K}\sum_{y\in P^0} c(a)(d-|a-y|)_+ .
 \tag{3}
$$
Aquí $K$ incluye los nudos de ambos lados, $c(a)$ es la caída de pendiente y $P^0$ la fila centrada. Basta promediar las dos traslaciones opuestas en la representación afín menos rampas. El radio de la zona óptima para esa longitud es el mínimo entre $(1-(k-1)t)/2$ y las distancias $|a-y|$. La pérdida es al menos la mitad de la caída mínima por lo que exceda $d$ ese radio. El otro sumando de $D_r$ es la pérdida de longitud $M_r-S_k$.

Para $t\ge\delta$ se descartan con coste de recuento $O_\delta(\eta N)+o(N)$ entornos de radio $\eta$ de todos los cortes y ceros aislados de $S_m-S_{m-1}$, incluyendo los extremos de tramos de empate. Fuera, una longitud incorrecta cuesta $\gg_\delta\eta$ por afinidad a trozos. Así, salvo $O_\delta((\eta+\kappa/\eta)N)+o(N)$ filas para $0<\eta<1$, la longitud es óptima y el centro dista a lo sumo $\eta$ del intervalo óptimo. Se permiten empates. Esta afirmación es condicional y no exige que $\kappa$ pueda tender a cero.

## 2. Un coste común de las longitudes impares

Sea $u=41/4000$, $b=600$, $T(x)=b(u-|x-1/2|)_+$, $B=bu^2=0.0630375$. El peso final es $g_r=f_r-T$, de mínimo $120-r$ y máximo $1432-r$. El peso triangular T mide la masa que todas las filas depositan en la misma franja central.

En la red infinita de paso $t$ la suma mínima de $T$ es
$$
 Q(t)=2b\sum_{j\ge0}(u-(j+1/2)t)_+ .
$$
En efecto si el centro queda entre dos términos a distancias $v,t-v$, se emparejan los términos a distancias $jt+v,jt+t-v$ y se aplica convexidad. La clase finita recoge todo el soporte. Para longitud impar, el término central se desvía $d$ y el exceso sobre $Q$ es al menos $b(w(t)-d)_+$ con $w(t)=\operatorname{dist}(u,t\mathbb Z)$. Si $d\ge t/2$ es trivial. Para $d\le t/2$ se emparejan $jt+d,(j+1)t-d$. Sólo el par con $j=\lfloor u/t\rfloor$ puede aportar exceso, que vale exactamente la expresión indicada.

Para $1/120\le t\le1$ tenemos $w=\min(u,|u-t|)$. En la banda $m$ sea $k$ la longitud impar de las dos y $l$ la par. Por (3), cada par simétrico a distancia $jt/2$, $j=2,4,\ldots,k-1$, y cada pareja de nudos a distancia $z/2$ contribuyen al menos $c_z(d-|z-jt|/2)_+$. Añadimos como opción la restricción $d\le(1-(k-1)t)/2$, que permite el par ficticio $(z,j)=(1,k-1)$ con capacidad $b$. Seleccionemos coeficientes $0\le a_{zj}\le c_z$ (capacidad $b$ para el ficticio) de suma a lo sumo $b$. Entonces, para **ambas** longitudes,
$$
 D_r(P)+\sum_P T-Q(t)\ \ge \left[\min\left(S_k-S_l,\ \sum_{z,j} a_{zj}(w-|z-jt|/2)\right)\right]_+ .
 \tag{4}
$$
Para la impar se suma el coste de salir de cada nudo al exceso central, usando $(d-v)_++(w-d)_+\ge w-v$. Para la par basta el coste de longitud. Fuera de las bandas usadas tomamos cero a la derecha.

El verificador corta por los recíprocos, por los nudos de ambas sumas centradas y por $u,2u$. En cada una de doce subdivisiones iguales fija los coeficientes atendiendo a las distancias más cortas en el punto medio, hasta agotar $b$ o llegar a $w$. El mínimo interior de (4) es cóncavo en el subintervalo, pues $w$ y la diferencia de longitudes son afines. Se integra su cuerda y se toma el máximo de la integral con cero. No se interpola la parte positiva por arriba. Resultan cotas inferiores $I_0>0.4017078$, $I_6>0.3986158$ para el aporte adicional integrado. Así se agregan en particular filas impares que tocan distintos nudos con distintos índices.

Para integrar la base, sea $s$ el número de semienteros positivos menores que $u/\epsilon$. La suma de los primeros $s$ semienteros es $s^2/2$, de donde
$$
 \int_\epsilon^1 Q(t)\,dt
 = B(2H_{2s}-H_s)-2bu\epsilon s+b\epsilon^2s^2/2,
 \qquad
 \int_0^1(Q-B/t)=B(\log(4u)+\gamma-3/2).
$$
Aquí $H_j$ es el número armónico. Por (2), (4) y el TNP, con $G_r=A_r-B$,
$$
 G_r e\xi+N^{-1}\sum_i g_r(i/n)(R_i-H_i)
 \le J_r-I_r+B(3/2-\gamma-\log(4u))+o(1).
 \tag{5}
$$
En particular, respecto al dual **sin cambiar la constante del perfil** se exige
$$
 G_0\kappa\ge I_0-B(3/2-\gamma-\log(4u)+J_0/A)+120W/N-o(1)
 >0.132+120W/N-o(1)
$$
si $h=o(N)$. Se puede conservar además en el lado izquierdo de (5) todo el excedente de (4) sobre la cota integrada, dividido por $N$.

### Cálculo del coste y alcance

En los nudos, $f((1-z')/2)=1432-\sum_z c_z(z'-z)_+/2$ para $0\le z'\le1$. Los índices positivos $j=k-1,k-3,\ldots$ con $jt>z$ son $a=\max(0,\lfloor(k-\lfloor z/t\rfloor)/2\rfloor)$ y suman $a(k-a)$. Esto da las dos evaluaciones de la suma centrada del programa. Los cortes posibles interiores son $z/j$ con $(m-1)z<j<mz$. En cada tramo se integra el máximo de dos afines por trapecio, descontando si se cruzan el área media $|gh|/(2|g-h|)$ para diferencias extremas $g,h$. El redondeo es por exceso a paso $10^{-14}$ antes de normalizar.

Para $t<1/M$, $M=820$, la parte constante $120-r$ aporta exceso integrado a lo sumo $(120-r)(1+1/M)/(2M)$. En $j<1/t<j+1$ se integra $(j+1-y)/y^2$ en $y=1/t$, a lo sumo $1/(2j^2)$, y se compara con el ancho $1/(j(j+1))$. Para el resto extendido por cero la variación de la pendiente es $4f'(0+)$, y cada salto unitario de pendiente causa error trapezoidal a lo sumo $t^2/8$ por la fórmula de una rampa. Tras dividir por $t$ e integrar se añade $f'(0+)/(4M^2)$. Los logaritmos se encierran por la serie de arctangente hiperbólica con cola geométrica. Se usa $\gamma\ge H_{100}-\log100-1/200$, pues $1/x$ es convexa y el trapecio sobrestima la integral en cada intervalo entero.

El programa obtiene $J_0/A<0.149594$, $J_6/A_6<0.149576$ y, al dividir el lado derecho de (5) sin el error por $G_r$, menos de $0.149462$ y $0.149446$ respectivamente. El segundo da (1). Para $C$ se integra la misma desigualdad contra cualquier plan continuo truncado que domine una densidad constante. Una subfila se puede completar porque $g_r\ge0$. Así el máximo de suma de $g_r$ está acotado por $M_r-Q$ menos el aporte de (4). Restar $G_r/t$, integrar y pasar al límite demuestra la cota sin identificar $C$ con el coste de ningún perfil.

## 3. Otra obstrucción en los dos extremos

Ningún peso continuo, simétrico, no negativo y lineal a trozos con un número finito de nudos y $f(0)=a>0$ puede alcanzar el ínfimo $C$. Para este párrafo normalícese su integral a uno y llámese $J$ a su coste. Como $f-a$ se extiende por cero con variación finita de la pendiente, cualquier suma completa de esa parte vale $(1-a)/t+O_f(t)$ por el mismo argumento de trapecios. Para $t<1/M$ con $M$ fijo suficientemente grande, cada longitud corta pierde al menos $a/2$ frente a cualquier larga.

Sea $E=[0,v]\cup[1-v,1]$ y $s=a/4$, con $v$ suficientemente pequeño para que $f-s1_E\ge0$. Para $M\le j\le\lfloor1/(2v)\rfloor-1$, en $1/(j+1)<t<1/j$ una larga tiene separaciones de los extremos de suma $1-jt$. Si esa suma es menor que $v$ aporta dos términos en $E$, y si es menor que $2v$ aporta al menos uno. En ambos casos la corta paga en pérdida al menos lo mismo que la penalización. Las dos franjas anidadas dan en conjunto $3sv/j$ de disminución integrada del máximo. Para $t<2v$ toda clase da al menos $2v/t-2$ visitas. Las bandas anteriores quedan fuera de ese tramo. En consecuencia el coste del peso corregido, normalizado, es a lo sumo
$$
 \frac{J-3sv\sum_{j=M}^{\lfloor1/(2v)\rfloor-1}1/j
       +2sv\log(1/(2v))+4sv}{1-2sv}<J
$$
para $v$ pequeño. Se puede integrar directamente contra los planes truncados como en §2, incluso con discontinuidades. El coeficiente dominante procede del reparto conjunto entre muchas longitudes. Esta prueba cualitativa no afirma nada sobre el valor en el borde de un eventual minimizador sin regularidad.

## 4. Barrera discreta al proyectar a filas altas

Fijemos $0<\delta<1/2$. Llamo altas a las clases con $p\ge\delta n$, de tamaño a lo sumo $K=\lceil1/\delta\rceil$. Demuestro dos hechos distintos.

* Para cualquier $e\xi<C$, tomando $\delta$ suficientemente pequeño, hay una ley sobre asignaciones enteras de las altas, todas disjuntas, con probabilidad de cubrir **cada** entero al menos $\beta_n=1-\sum_{n^{c_n}<p<\delta n}1/p$. Se conservan una por una las distribuciones suavizadas del plan fraccionario. Así, incluso el juego de pesos discretos arbitrarios contra asignaciones altas sin cruces y bajas uniformes tiene el mismo umbral de segundo orden al hacer $\delta\downarrow0$.
* Hay también una realización concreta en sentido existencial, con un subconjunto $R$ de la unión alta tal que simultáneamente para toda progresión aritmética $F\subset[1,n]$,
$$
 \big||F\cap R|-\beta_n|F|\big|
 \ll_{\delta,\xi} \sqrt{\beta_n|F|\log n}+\log n .
 \tag{6}
$$
La multiplicidad baja auxiliar $1-1_R$ es entera. Junto con las altas cubre todo y sólo repite en los puntos altos sin marca. Este reparto supera las pruebas siguientes de discrepancia por progresiones, pero falta factorizar la multiplicidad baja en las clases prescritas.

### 4.1. Acoplamiento exacto

Sean $r'$ filas con distribuciones $\mu_i$ sobre clases, cada átomo de masa a lo sumo $D/n$. Para una posición dada hay sólo una clase de cada fila que la contiene. Si $\epsilon=2DK(r'-1)/n\le1/4$, hay un acoplamiento sin cruces con esas mismas marginales. Se pueden adjuntar marcas aleatorias a cada clase, manteniendo la cota sobre su probabilidad total.

En el producto de los símplices restringidos por $q_i\le2\mu_i$ considérense elecciones independientes de leyes $q_i$ condicionadas a no cruzarse. La condición tiene probabilidad positiva incluso en subfamilias por construcción sucesiva, ya que el resto prohíbe masa a lo sumo $\epsilon$ de cada fila. Sea $b_i(a)$ la probabilidad de que la opción $a$ esté libre cuando las otras filas se condicionan a ser disjuntas entre ellas. En esa ley, fijadas las demás, cada fila $j$ tiene su distribución $q_j$ restringida a las opciones libres y renormalizada por un factor a lo sumo $1/(1-\epsilon)$. Por unión,
$$
 1\ge b_i(a)\ge1-\epsilon/(1-\epsilon)\ge2/3.
$$
El mapa que en cada fila normaliza $\mu_i(a)/b_i(a)$ es continuo y preserva el compacto convexo anterior. En un punto fijo de Brouwer la marginal condicionada, proporcional a $q_i(a)b_i(a)$, es exactamente $\mu_i(a)$. Para las altas $r'=O(N)$ y $D,K$ son fijos.

### 4.2. Disponibilidad de distribuciones suaves

Por definición del programa continuo de [capacidad geométrica](../../../concentracion/ronda5/capacidad_geometrica.md), elíjase $\delta$ con $C_\delta>e\xi$ y $\log(1/\delta)+e\xi>0$. Hay un plan de marginal $dt$ que deposita al menos $b_0\,dx$ con $b_0>\log(1/\delta)+e\xi$. En particular $L\beta_n=\log(1/\delta)+e\xi+o(1)$.

Divídase $[\delta,1]$ en intervalos iguales, uno por primo alto en orden, y úsese el plan condicionado al intervalo correspondiente. El TNP y la continuidad estricta de la distribución uniforme dan $|t-p/n|=o(1)$ uniformemente por cuantiles. Para una configuración $(t,x,k)$ se toman $\lfloor nx\rfloor+jp$, $0\le j<k$. La medida esperada de estos puntos divididos por $n$, sumada sobre las filas y dividida por $N$, converge débilmente al depósito del plan, pues $k$ está acotado y $r'/N\to1-\delta$.

Trasládense los puntos de cada fila juntos por un entero uniforme en $[-H,H]$, $H=\lfloor\rho n\rfloor$, $0<\rho<\delta/4$, y tómese la clase completa. En $H<i\le n-H$ el aporte esperado multiplicado por $L$ es al menos $b_0-o(1)$ uniformemente. En efecto la ventana de radio $H$ contiene a lo sumo un punto de la fila antes del traslado. Para cualquier sucesión $i/n\to y$ la ventana normalizada contiene finalmente el abierto de centro $y$ y radio $\rho-\tau$ para $0<\tau<\rho$. Se aplica convergencia débil por abajo y luego $\tau\downarrow0$. Esto cubre también los límites $y=\rho,1-\rho$. Una mezcla de proporción $2\rho b_0/(1-\delta)$ que elige un entero uniforme en los $2H$ puntos de borde y toma su clase aporta allí al menos $b_0-o(1)$ en la misma escala. Se toma $\rho$ fijo tan pequeño que el interior conserva margen estricto. Ambas ramas dan probabilidad por clase $O_\rho(1/n)$, pues $2H<p$. El §4.1 conserva esas marginales, de modo que la probabilidad $P_i$ de estar en la unión es la suma de las probabilidades de incidencia y supera $\beta_n$ para cada $i$.

### 4.3. Reparto simultáneo

Márquese cada punto ocupado $i$ con probabilidad $\beta_n/P_i$ independientemente dadas las filas. El conjunto marcado $R$ tiene marginal constante $\beta_n$. Justifico la concentración necesaria para escoger una única muestra. Para cualesquiera funciones $0\le Y_j\le1$ de las filas marcadas sea $Y=\sum Y_j$. Bajo la ley anterior, inclinada por $\exp(sY)$, $|s|\le1$, sigue habiendo un producto condicionado a disjunción. Antes de condicionar, cada clase tiene masa a lo sumo $D'=2eD/n$ tras normalizar cada factor.

Si dos entornos de una fila difieren en $a$ filas, la distancia de variación total entre sus leyes condicionales es a lo sumo $a\theta$, con $\theta=KD'/(1-(r'-1)KD')$. En efecto cada conjunto permitido pierde frente al otro a lo sumo $aKD'$ y se compara la masa común con la mayor de las dos masas permitidas. Para $n$ grande, $(r'-1)\theta\le1/2$.

Fijemos una fila $i$ en dos opciones posibles distintas. Acoplemos las leyes de las restantes actualizando en ambas la misma fila libre uniforme según sus condicionales con acoplamiento maximal. Partiendo de las dos marginales estacionarias, cualquier límite de medias de Cesàro da un acoplamiento estacionario con esas marginales por finitud. Si $p_j$ es la probabilidad de desacuerdo, $p_i=1$ y, por estacionariedad en la actualización de $j\ne i$, $p_j\le\theta\sum_l p_l$. Así $\sum p_l\le2$. Por tanto la oscilación de $\mathbb E_s(Y\mid\text{fila }i)$ es a lo sumo dos. Sumando covarianzas con $Y_i\ge0$ resulta
$$
 \operatorname{Var}_s Y\le 2\mathbb E_s Y.
$$
Como la derivada de $\mathbb E_s Y$ es esa varianza, en $|s|\le1/2$ la media es a lo sumo $e\mathbb E_0 Y$. Taylor para el logaritmo de la función generadora da $\log\mathbb E_0 e^{s(Y-\mathbb E_0Y)}\le e s^2\mathbb E_0Y$. La desigualdad exponencial en ambos sentidos con $|s|=\min(1/2,x/(2e\mathbb E_0Y))$ da colas $2\exp[-c\min(x^2/\mathbb E_0Y,x)]$ para desviación $x>0$ y una constante absoluta $c>0$. El caso de media cero es inmediato.

Aplíquese esto con $Y_j$ igual al número de marcas de la fila en $F$ dividido por $K$. La media total es $\beta_n|F|/K$. La unión sobre a lo sumo $n^3$ progresiones da (6) con probabilidad tendente a uno. El mismo argumento permite imponer simultáneamente un número polinómico prefijado de otros recuentos acotados por fila, por ejemplo rangos de longitud y traslación o el coste dual alto.

Para comparar, en una asignación real, si el paso de $F$ es coprimo a los primos bajos, cada fila baja difiere de $|F|/p$ en menos de uno. Así la discrepancia de la suma baja frente a $(1-\beta_n)|F|$ es a lo sumo el número de primos bajos, $(\delta+o(1))N$. Si algún primo bajo divide el paso, $|F|\le1+n^{1-c_n}$ y hay a lo sumo $O(1)$ divisores primos bajos de un paso $\le n$, lo que añade $o(N)$. La discrepancia auxiliar de (6) es $o(N)$ uniformemente. Además $\mathbb E(1-1_R)$ coincide punto a punto con la media uniforme baja. Esto delimita las pruebas que el modelo satisface. No da una elección entera de las bajas, ni controla pruebas que dependan de sus residuos reales.

## 5. Comprobación

Desde este directorio, `python3 verificar.py` usa sólo la biblioteca estándar y decisiones racionales. Además de certificar (5), compara las dos fórmulas centradas con sumas directas y prueba la cota por cuerdas y la base en 29.976 clases, todas las de pasos $1\le p<n$ para $n=37,101$ y una selección de pasos para $503,10007$. Un ejemplo exhaustivo toma $n=2003$, primos $401,503,601,701$ y orígenes $1+((s+i)\bmod 300)$ para $0\le i<4$ y $0\le s<300$. Se comprueban ausencia de cruces y marginales uniformes en esas 300 opciones. La ejecución normal imprime `CONTROL_OK` y sale con 0. Con `--self-test` se estrecha en $10^{-5}$ la cota que debe certificar el mismo cálculo para $r=6$, se imprime `VIOLATION:` y se sale con 10. Detecta el fallo de ese certificado más exigente, sin refutar que otra prueba pudiese alcanzarlo.

El control automático sólo cubre los cálculos indicados. No se ha ejecutado Lean ni una revisión entre familias. Las dos preguntas originales siguen abiertas.
