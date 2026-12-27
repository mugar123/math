# B-70 · Qué distingue la posición de los armónicos

Codex, armonicosp, 26 de diciembre de 2026. Argumento escrito para revisión. Sin Lean ni revisión independiente.

**Resultado.** En el ciclo ordinario construyo indicadores con parejas exactas, ternas únicas y pérdida de orden \(n^{213/230}\). Todas las combinaciones de pesos acotados admiten a la vez aproximación cuadrática por polinomios con bloques de frecuencias disjuntos por etiqueta, separados entre sí e internamente por \(n^{-2v}\), con coeficientes no constantes de módulo a lo sumo \(1/P\). Sirve cualquier \(1/e<u<17/46<v<1/2\), en particular 0,369 y 0,370. Los productos de los polinomios equilibrados cumplen las relaciones en media absoluta, uniformemente en los pesos y al trasladar conjuntamente los factores. Las frecuencias pueden incluso evitar todos los arcos donde necesariamente viven, salvo error pequeño, las señales de primos.

Esto delimita una barrera para el uso de separación y productos con error que tiende a cero. La aproximación afecta al soporte de Fourier de los indicadores. Los polinomios tienen soporte exacto y los indicadores tienen recuentos exactos. No afirmo ambas propiedades para las mismas funciones. El exponente del modelo es estrictamente inferior a \(3(1-17/46)/2=87/92\), y también a \(3(1-0,369)/2\). No mejoro la cota entera ni resuelvo W. El ejemplo usa una sola escala y no reproduce la distribución de tamaños de los primos.

## 1. Comprobar el sentido contrario

Pongo \(\mathbb E=n^{-1}\sum_x\), con normas de probabilidad. Para indicadores \(I_i\), sean \(D=\sum I_i\), \(F_w=\sum w_i I_i\), \(C=\{D\ge2\}\), \(W=\sum (D-1)_+\). En el intervalo primo tomo \(r_i=1/p_i\) y \(M\) etiquetas. El número de enteros en una clase de módulo \(l\) difiere de \(n/l\) en a lo sumo uno, por bloques completos. Dos clases dan una clase módulo el producto pues al parametrizar la primera el paso es invertible en la segunda. Así, con \(|w_i|\le1\) y \(\sum r_i w_i=0\),
\[
 \mathbb E 1_C |F_w|^2
 =\mathbb E 1_C \sum_i |w_i|^2 I_i-\sum_i r_i^2|w_i|^2+O(M^2/n)
 \le 2W/n+M^2/n.
\]
Se expanden solo los términos cruzados, que se anulan fuera de C. El mismo cálculo sirve con marginales y parejas exactas, sin redondeo. Para dos pesos equilibrados, Cauchy en C da
\[
 \|F_w F_z-F_{wz}\|_1\le 4W/n+M^2/n.
\]
Aquí \(wz\) es componente a componente, sin exigirle equilibrio. Incluye cuadrados e interacciones entre bloques disjuntos. Los recuentos se mantienen bajo traslación común en el ciclo. En cualquier intervalo interior trasladado, restringir la suma de módulos solo la disminuye con denominador n.

Estas condiciones tienen un converso. Si \(s=\sum r_i>0\), \(\max r_i/s\le1/8\), sean \(\epsilon_i\) signos independientes uniformes, \(m=\sum r_i\epsilon_i/s\) y \(w_i=(\epsilon_i-m)/2\). Para una posición de grado d,
\[
 4\mathbb E_\epsilon |F_w|^2=\sum_i(I_i-d r_i/s)^2
 \ge d-2d^2\max r_i/s.
\]
La suma de los errores tras promediar en x es \(o(1)\) si \(\mathbb E D^2=O(1)\) y \(\rho=\max r_i/s=o(1)\). Por tanto la pequeñez uniforme de la energía en C ya equivale a pérdida sublineal bajo esas hipótesis.

Incluso el defecto de cuadrados por sí solo tiene un converso cuantitativo. Para \(d\ge2\) pongo \(S=\sum I_i\epsilon_i\), \(X=S^2-d\). Por expansión, los productos con algún signo de multiplicidad impar promedian cero. De ahí \(\mathbb E_\epsilon X^2=2d(d-1)\ge d^2\) contando pares iguales en \(X=2\sum_{i<j} I_i I_j\epsilon_i\epsilon_j\). También \(\mathbb E_\epsilon S^8\le105d^4\), pues toda octupla con multiplicidades pares admite al menos uno de los \(7\cdot5\cdot3\) emparejamientos, con d elecciones por pareja. Así \(\mathbb E_\epsilon X^4\le8(105+1)d^4\) por convexidad. Hölder aplicado a \(|X|^{2/3}|X|^{4/3}\) da \(\mathbb E_\epsilon |X|\ge d/30\). Ahora
\[
 4(F_w^2-F_{w^2})=X-2(d-1)m S+d(d-1)m^2 .
\]
Los dos últimos términos cuestan en media absoluta a lo sumo \(2d\sqrt{d\rho}+d^2\rho\) por Cauchy. Como \(2\sqrt y\le1/60+60y\), resulta
\[
 W/n\le 240\sup_w\|F_w^2-F_{w^2}\|_1+3660\rho\,\mathbb E D^2 .
\]
En efecto, se promedia primero sobre signos y luego en C. El supremo solo recorre pesos reales equilibrados. Así, con error aditivo pequeño, obtener ese defecto grande reformula el objetivo.

En la franja prima, la acotación de s se puede ver sin asintótica de primos. Para \(2^j<p\le2^{j+1}\) el producto de esos primos divide el coeficiente binomial central de orden \(2^{j+1}\), a su vez a lo sumo \(2^{2^{j+1}}\). Su masa recíproca es a lo sumo \(2/j\), y se suman \(O(\log n)\) bandas con \(j\gg_u\log n\). Las parejas dan \(\mathbb E D^2\le s+s^2+O((M+M^2)/n)\). Para el converso se puede restringir a subsucesiones con s separada de cero, pues \(W/n\le s+M/n\).

## 2. Construcción de los indicadores

Adapto el esquema de [campoTernas](../../../concentracion/ronda8/campoTernas.md) con una restricción de codimensión variable sobre el cuerpo primo. Rehago los recuentos. Para q primo impar, sean \(B=\mathbb F_{q^b}\), \(Q=q^b\), \(E=B^{2l}\), \(R=Q^{2l}\), \(P=QR\). Este cuerpo se obtiene tomando las raíces de \(X^{q^b}-X\) en un cuerpo de descomposición (se adjuntan raíces por cocientes por factores irreducibles). Son distintas por la derivada y forman un cuerpo por la potencia de Frobenius, también cerradas bajo inversión no nula. Escribo \([a,w]=\sum_{j=1}^l(a_{2j-1}w_{2j}-a_{2j}w_{2j-1})\). Si \(a\ne0\), variar una coordenada adecuada de w recorre B.

Sea \(U_0\subset E\) un subespacio sobre el cuerpo primo de codimensión r, con \(0\le r\le 2lb\). En \(G=U_0\times E^2\times B^2\) de tamaño \(n=Q^2R^3/q^r\), una etiqueta \((t,a)\in B^*\times E\) exige
\[
 U+tV+t^2L=a,\qquad Y+tZ=[a,L].
\]
Cada clase tiene \(n/P\) puntos por elección libre de U,L,Z. Etiquetas del mismo t son disjuntas. Dos parámetros diferentes t y s determinan
\(U=a-t(a'-a)/(s-t)+tsL\).
Quedan \(R/q^r=n/P^2\) elecciones de L y se fijan V,Y,Z. Tres parámetros diferentes fijan U,V,L por interpolación (una diferencia de grado dos con tres raíces es cero), luego Y,Z. No se repite ninguna terna.

Al sustituir a queda \(Y-[U,L]+t(Z-[V,L])=0\), pues \([L,L]=0\). Los dos coeficientes son uniformes independientes al variar Y,Z. En la fracción \(1/Q^2\) donde ambos se anulan hay grado \(Q-1\). Fuera hay grado cero o uno, con exactamente \(2(Q-1)n/Q^2\) huecos (uno solo de los coeficientes se anula). En cada clase la fracción de puntos múltiples es \(1/Q\), por libertad de Z.

Para reparar cada pareja del mismo t se reservan \(n/P^2\) huecos exclusivos donde se añaden ambas etiquetas. El total
\[
 J=(Q-1)\binom R2 n/P^2<n/(2Q)
\]
cabe en los huecos. A cada etiqueta se quitan de entre sus puntos simples tantos como se añadieron, \((R-1)n/P^2<n/(PQ)\). Así hay marginales y parejas exactas, sigue la unicidad de ternas y
\[
 W=(Q-2)n/Q^2+J\asymp n/Q.
\]
El cambio de cualquier suma de etiquetas con coeficientes de módulo a lo sumo uno tiene norma dos al cuadrado a lo sumo \(6J/n\), por los J lugares de grado dos y los 2J simples retirados.

Tomo \(l=2,b=17,r=8\). Entonces \(n=q^{230}, P=q^{85}, Q=q^{17}\), dando los exponentes anunciados. Para obtener masa fija menor que uno se puede tomar cualquier subconjunto de \(\lfloor\sigma P\rfloor\) etiquetas con \(0<\sigma<1\). La pérdida no aumenta y es al menos de orden \(n/Q\) porque \(D(D-1)\le Q(D-1)_+\) y hay parejas exactas. Todo peso en la subfamilia se extiende por cero.

## 3. Separación simultánea en el ciclo

La transformada en un grupo finito usa promedio y conjugado del carácter. Los caracteres lineales sobre el cuerpo primo forman una base ortonormal por la suma geométrica en cada coordenada y el recuento de dimensiones. Usaré la misma observación en el ciclo.

Antes de la reparación, se expande cada indicador por ortogonalidad en las dos ecuaciones. Sus términos tienen coeficiente de módulo \(1/P\), y se indexan por formas lineales \(\alpha:E\to\mathbb F_q\), \(\beta:B\to\mathbb F_q\) aplicadas a los dos lados izquierdos tras restar los derechos. Para \(\beta\ne0\) el carácter determina t por las coordenadas Y,Z, pues \(\beta((t-s)Z)\) no puede ser idénticamente cero con \(s\ne t\). V determina \(\alpha\) porque t es invertible, y L determina a por la sobreyectividad de \([a-a',L]\) si \(a\ne a'\). Por tanto esos caracteres son distintos incluso entre etiquetas.

Los términos con \(\beta=0\), sumados para cada t, dan \(Q^{-1}w_{t,U+tV+t^2L}\). Para t distintos los argumentos son uniformes independientes por parejas, pues dado U el sistema en V,L tiene determinante \(ts(s-t)\ne0\). Tras retirar la media total \(\mu_w=P^{-1}\sum w_i\), su suma tiene norma dos al cuadrado a lo sumo \(1/Q\). Queda una lista de a lo sumo \(P^2\) caracteres distintos no nulos, con coeficientes \(w_i\) multiplicados por fases divididas por P.

### Cambio de base y poda

Pongo \(d=\log_q n\) fijo. Numero el ciclo por las d cifras de x en base q e identifico esas cifras con G mediante una biyección lineal aleatoria uniforme. Cada carácter pasa a una fase digital \(e(\sum a_j x_j/q)\), con \(e(y)=\exp(2\pi i y)\). Sea \(M_{ak}\) su coeficiente cíclico en k. Tanto filas como columnas tienen suma de módulos a lo sumo \(H=(C_d\log(2n))^d\). En efecto
\[
 M_{ak}=\prod_{j=0}^{d-1} q^{-1}\sum_{y=0}^{q-1} e(y(a_j/q-kq^j/n)).
\]
Para k fijo cada factor suma \(O(\log(2q))\) en \(a_j\), por la cota geométrica \(\min(1,1/(2q\|\theta\|))\) y la malla de paso \(1/q\). Para a fijo, cada fase de una cifra tiene período \(q^{j+1}\). En ese período solo sobreviven índices \(l\equiv a_j\pmod q\) por suma en la cifra superior, y la suma restante es \(q^{-j}\sum_{y<q^j} e(-ly/q^{j+1})\). La misma cota sobre esa malla da \(O(\log(2n))\). Multiplicar fases convoluciona coeficientes y multiplica las cotas en norma uno.

Llamo entrada al par (carácter de la lista, k) de peso positivo \(A=|M_{ak}|/P\). Ninguna tiene k cero. Se cumple \(\sum A\le PH\), \(\sum A^2\le1\). El coste esperado de las coincidencias en un mismo k, sumando productos de pesos de entradas distintas, es
\[
 O(P^2H^2/n).
\]
En efecto, dos vectores proporcionales distintos tienen soportes disjuntos. Si j es la cifra más alta no nula, las cifras superiores fuerzan sucesivamente \(q^{d-1-j}\mid k\) y la cifra j exige \(k/q^{d-1-j}\equiv a_j\pmod q\). En cambio dos vectores independientes pasan a ser un par uniforme independiente en sentido lineal, por extensión a bases. Para esos pares la suma de productos de módulos en todas las columnas es a lo sumo \(nH^2\) sumando sobre todos los vectores, y hay \((n-1)(n-q)\) pares posibles. Se divide por \(P^2\) y se suman a lo sumo \(P^4\) pares originales.

Ahora dilato los índices k por una unidad aleatoria uniforme módulo n, lo que solo permuta los puntos del ciclo. Para toda diferencia no nula h la probabilidad de \(\|hk'/n\|<\eta\), con \(k'\) la unidad, es a lo sumo \(4\eta\). Al cancelar la potencia de q común se tiene una unidad uniforme módulo \(q^j\) para algún \(j\ge1\), entre al menos \(q^j/2\) opciones, con a lo sumo \(2\eta q^j\) favorables.

Elimino primero todas las entradas cuyo índice dilatado k cumple
\[
 \|pk/n\|< n^{-1/2}\quad\text{para algún primo } n^u<p\le n^v.
\]
Para n grande estos primos son unidades. La suma esperada de cuadrados de pesos eliminados es a lo sumo \(4n^{v-1/2}\). Se garantiza además distancia al cero al menos \(n^{-2v}\) si se reserva explícitamente el origen, eliminando también \(\|k/n\|<\Delta=n^{-2v}\) con coste esperado \(\le4\Delta\).

Entre las demás entradas recorro pesos decrecientes, reteniendo una entrada si dista al menos \(\Delta\) de todas las retenidas. Cada cuadrado descartado se carga al producto con una retenida de peso mayor o igual. Para índices originalmente distintos el coste esperado es a lo sumo \(4\Delta P^2H^2\). Para índices iguales sirve la estimación anterior. Al evaluar la norma cuadrática de la suma descartada, los términos cruzados del mismo índice se acotan de nuevo por la suma de esos productos, incluyendo las eliminaciones iniciales. Todas las cotas mayoran el error para **todos** los pesos simultáneamente porque se tomaron módulos antes de elegirlos. Existe una sola elección de base y dilatación con coste a lo sumo la media de este mayorante.

Escribiendo \(T_w\) para la media más los términos retenidos, Parseval y la desigualdad triangular dan para los indicadores reparados
\[
 \sup_{|w_i|\le1}\|F_w-T_w\|_2^2
 \ll Q^{-1}+n^{v-1/2}+P^2 n^{-2v}H^2=:\epsilon_n^2=o(1).
\]
El soporte salvo la media se reparte en bloques disjuntos por etiqueta. No se requiere que los polinomios sean reales. Los productos sin conjugación funcionan también para pesos complejos. Por las parejas exactas \(\|F_w\|_2^2\le2\). Cauchy y §1 implican
\[
 \|T_w T_z-T_{wz}\|_1\ll \epsilon_n+1/Q
\]
para ambos pesos equilibrados. También \(\mathbb E 1_C|T_w|^2\ll \epsilon_n^2+1/Q\). En el ciclo las traslaciones preservan todas las normas y solo cambian fases. Para dos traslaciones distintas se aproxima igualmente el producto de los indicadores ponderados trasladados con error \(O(\epsilon_n)\), sin afirmar que ese producto se anule. Para las señales centradas de etiquetas disjuntas en el sentido de soporte de los pesos, los polinomios sin media son exactamente ortogonales bajo cualquier par de traslaciones por disjunción espectral. Con ello también las correlaciones correspondientes de los indicadores centrados son \(O(\epsilon_n)\).

## 4. Prueba que sí separa el modelo de los primos

Sea \(\mathcal A\) el conjunto de índices k del ciclo de longitud n con \(\|pk/n\|<n^{-1/2}\) para algún primo de la franja, añadiendo cero. El modelo tiene, uniformemente en w,
\[
 \|\operatorname{Proj}_{\mathcal A}(F_w-\mu_w)\|_2\ll\epsilon_n.
\]
Para indicadores enteros de primos en cambio, identificando el intervalo con el ciclo por sus restos y poniendo \(\mu_w=\sum w_p/p\), se cumple
\[
 \|\operatorname{Proj}_{\mathcal A^c}(F_w-\mu_w)\|_2^2
 \ll_u (n^{v-1/2}+n^{2v-1}\log(2n))\log(2n).
\]

En efecto, al expandir por suma geométrica cada indicador centrado, las columnas se indexan por \(\theta=h/p\), \(0<h<p\), con coeficiente \(w_p e(-ha_p/p)/p\). La suma de sus módulos al cuadrado es a lo sumo s, acotada en §1. El paso a índices cíclicos fuera de los arcos tiene entradas de módulo a lo sumo
\[
 B_{k\theta}=\min(1,(2n\|k/n-\theta\|)^{-1}).
\]
Cada columna suma \(O(\log(2n))\) por malla uniforme. En cada fila el armónico más próximo dista al menos \(n^{-1/2}/p\ge n^{-1/2-v}\). Los demás, ordenados por distancia a partir del segundo, distan \(\gg j n^{-2v}\) con j comenzando en uno, porque dos fracciones distintas tienen diferencia circular al menos el inverso del producto de denominadores. De ahí la cota de fila \(O(n^{v-1/2}+n^{2v-1}\log(2n))\). Cauchy ponderada en cada fila da \((\sum B_{k\theta}|c_\theta|)^2\le(\sum B_{k\theta})(\sum B_{k\theta}|c_\theta|^2)\), y al sumar en k resulta la afirmación.

Así, por proyección en los dos conjuntos y Cauchy, toda combinación centrada del modelo tiene correlación que tiende a cero con toda combinación centrada de primos, incluso tras traslaciones cíclicas independientes. La diferencia es efectiva en señales de energía positiva. Por ejemplo, en el modelo completo se pueden asignar tantos signos positivos como negativos, y la energía es \((Q-1)R(P^{-1}-P^{-2})\) por las parejas exactas. El detector utiliza las posiciones racionales simultáneas. Aún falta una incompatibilidad **dentro** de esos arcos entre las relaciones de producto y las fases exigidas por una sola clase por primo.

## 5. Alcance y controles

La comparación se refiere a errores que tienden a cero, sin imponer una velocidad mejor que la de §3. Para \(v=0,370\) el término \(P^2n^{-2v}\) es \(n^{-1/1150}\). El factor polilogarítmico no cambia su convergencia, que puede ser muy lenta. La potencia de W en el ejemplo es una propiedad de los indicadores. No se transfiere automáticamente a la precisión de sus polinomios. Tampoco se reproduce un número prescrito de frecuencias por etiqueta ni sus fases lineales en h. No se ha usado una estimación de momentos triples para primos.

En este directorio, `python3 verificar.py` dio `CONTROL_OK`, código 0, con recibo `gate0_receipt.json` bajo límite de 10 segundos y 2 GB. `python3 -O verificar.py --self-test` exigió una coincidencia más por pareja, dio `VIOLATION:` para la primera pareja reparada y código 10. Se comprobaron los momentos de signos independientes por conteo binomial para grados de 2 a 100 (sin usar momentos superiores de las clases). Se enumeraron los perfiles \(l=b=1\), \(q=3,5\), \(r=0,1\), comprobando tamaños, parejas, ternas, pérdida y distinción de caracteres con \(\beta\ne0\). En ciclos de tamaños 9, 27, 81, 25 y 125 se comprobaron soportes proporcionales por el criterio de anulación geométrica, dilataciones a cuatro radios y una poda con pesos enteros. Son controles de identidades finitas. No certifican la estimación asintótica, la elección aleatoria de base ni el problema original.
