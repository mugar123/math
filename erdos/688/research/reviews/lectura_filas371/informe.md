# B-371 · Lectura de las proyecciones en una fila elegida

Codex, revisión matemática independiente `lectura_filas371`, lote 298 del 28 de diciembre de 2026 UTC. Los apartados y fórmulas sin otra atribución remiten al [informe de filas_modulo_q](../../packets/filas_modulo_q/informe.md) del lote 288. Revisé de principio a fin ese informe y su [programa](../../packets/filas_modulo_q/verificar.py).

**Dictamen favorable como prueba escrita en sus dominios.** Considero demostrados los §§1–6, incluidas las versiones (12a), (13a), (15), (22), (23), (28a) y (29). En §7 acepto la implicación desde (30) y la comprobación en el ejemplo. La estimación general (30) queda pendiente. La cota del #688 sigue en $1/e$.

Hay tres distinciones decisivas.

1. El paso de seis vecinos a cuatro conserva las dos hipótesis de selección de [B-362](../../packets/rango_sin_segmentos/alcance.md) por separado. Tras elegir el arco es imprescindible en esta prueba el recorte de B-362 (11). Se dan las parejas del grafo. El número cuatro es óptimo en la pregunta local de §3.2 con encuentros interiores. Otras preguntas de reconstrucción pueden tener distinto coste.
2. En (13a) se filtran **todos los divisores** del índice del desplazamiento, incluidos los compuestos. El testigo de una diferencia es único en cada etiqueta. Se puede cobrar solo una vez por sitio. Se conserva el tope de (9) sobre la familia disponible para todos los desplazamientos.
3. En (23) fijo $A$ antes de construir el ejemplo. Puede cambiar la construcción al cambiar $A$. Las consultas de los §§5–6 tienen masa recíproca decreciente. La familia del §5 admite cualquier exponente fijo $\lambda\in(0,0.1642)$. Para (29) el §6 usa $0.01$ y un tope mucho mayor que el de §1.1.

## 1. Datos, objetivo y primer orden

Tomo $M\to\infty$ entero, $a=0.582$, $b=0.5821$ exactos y una clase $X_p=[1,M]\cap(c_p+p\mathbb Z)$ para cada primo $M^a<p\le M^b$. Uso $K_p=M/p$, $K=M^{1-a}$, $K_-=M^{1-b}$, $U=\bigcup X_p$ y $D(x)=\sum_p1_{X_p}(x)$. Para una consulta $q$ pongo $k=K_q$. Cada $X_p$ tiene longitud $\lfloor K_p\rfloor$ o $\lceil K_p\rceil$. Para $p\ne q$ esta longitud está estrictamente entre $q^{0.70}$ y $q$ eventualmente, por $1-b>0.70b$ y $1-a<a$. La multiplicación por $p$ es inyectiva módulo $q$. Dos clases de etiquetas distintas tienen a lo sumo un cruce en el intervalo porque $pq>M$.

Busqué fallos de uniformidad en la suma de las diferencias sobre todos los restos, la elección a posteriori de máscaras y la reutilización de visitantes después de condicionar su posición. En particular, comprobé si una cota sobre los demás desplazamientos incluye el resto elegido en alguna aplicación y si el ejemplo permite prolongar los turnos hasta cubrir una masa fija. El criterio de cierre fue reconstruir estas implicaciones o dar una primera objeción con dominio precisado.

### 1.1. Las masas y la reducción

La suma diádica del logaritmo de $\binom{2m}{m}$ da $\sum_{p^j\le X}\log p=O(X)$ porque cada potencia en $(m,2m]$ aporta al menos un factor $p$ en la fórmula de los pisos. Sigue $\pi(X)\ll X/\log X$ separando en $\sqrt X$. En $\log(\lfloor X\rfloor!)$ eliminar los pisos de las contribuciones de todas las potencias cuesta $O(X)$ y las potencias de exponente $\ge2$ suman $O(X)$ por convergencia de $\sum_{m\ge2}\log(m)/(m(m-1))$.
Así $\sum_{p\le X}\log(p)/p=\log X+O(1)$. Por sumación parcial la masa recíproca de la franja es $s+o(1)$ con $s=\log(b/a)>0$. Por diferencia de la suma ponderada en $X$ y $X/C$, un $C$ fijo suficientemente grande garantiza $\gg X/\log X$ primos en ese intervalo. Esto justifica también los suministros de primos de §§5–6.

Si $|U|=o(M)$ en una sucesión, $L=\lfloor\min(M^{0.0001},\sqrt{M/|U|})\rfloor$ diverge y $L|U|=o(M)$. Un tramo de longitud $\tau M+O(1)$ aporta $(\tau s+o(1))M$ incidencias por los errores de redondeo. Fuera de los sitios de grado $\ge2L$ se pierden a lo sumo $2L|U|$ de ellas. Esto da (1) con $C_L\sim sLM$. En el tramo central, cada enlace circular con los siguientes $\lfloor L/2\rfloor$ vecinos da grado $\le L$ por etiqueta y sitio. Las dos orientaciones no duplican la misma arista porque $2\lfloor L/2\rfloor<2L$. Tampoco hay repeticiones entre sitios. La retirada de vértices con grado $<cLK_p$ cuesta a lo sumo $cL\sum_p K_p$. Para $c>0$ pequeño quedan $\asymp LM$ aristas con los grados previos al arco del §3.3. Si, por el contrario, todos los primos pasan por un solo centro, las únicas contribuciones no nulas a (1) vienen de allí. En ese caso el tope cambia el coste de $N(N-1)$ a $\le TN$ para $N$ primos.

Excluir todas esas sucesiones daría por extracción $\delta>0$ con $|U|\ge\delta M$ uniformemente para $M$ grande. En el intervalo original $[1,n]$ y corte fijo $z<1/e$ positivo, se colocan al final las clases de los primos $\ell\in(n^u,n^v]$ para $u=0.367880$, $v=0.367882$. Verifiqué
\[
 u\sum_{j=0}^9 1/j!-1=1277/907200000,\qquad
 a(1-v)-v=2669/250000000 .
\]
Si la fila de $\ell$ empieza en $r_\ell$, su longitud $M_\ell=n/\ell+O(1)$ tiende a infinito uniformemente. Todo primo local $p$ excede $n^v$ y ocupa en ella la clase completa $1+(c_p-r_\ell)\ell^{-1}\pmod p$ de índices. Cada una de esas incorporaciones finales gasta $\ge\delta M_\ell$ incidencias en sitios ya ocupados. En la pérdida se paga toda incorporación salvo la primera en cada sitio. Así $W/n\ge\delta\log(v/u)+o(1)$, frente a una capacidad $-\log z+o(1)$ tras dividir por $n$. Quedarían excluidos los cortes $\exp(-1-\delta\log(v/u))<z<1/e$ y la monotonía daría el límite superior de §1.1. He comprobado el razonamiento en [B-365 §12.1](../../packets/segmentos_propios/informe.md) y el dominio del [umbral general](../../packets/umbral_general_lean/alcance.md). La hipótesis de densidad sigue sin demostración.

## 2. Reconstrucción de las estimaciones modulares

### 2.1. Alturas y direcciones

Para $\delta\ne0$ defino $Q(\delta,j)$ como en §2, con testigo $pt\equiv\delta\bmod q$ y $0<|pt|<M/j$, $p\ne q$. En ese intervalo hay $\le1+2k/j$ enteros del resto dado, cada uno con a lo sumo un divisor de la franja. Esto prueba (2). Si una progresión de paso $p$ y longitud $\le\lceil M/p\rceil$ contiene dos restos, su diferencia satisface el corte estricto porque $\lceil M/p\rceil-1<M/p$.

Para $z=\delta'/\delta$, la altura mínima $h$ de un par $u\equiv zv\bmod q$, $q\nmid uv$, cumple $h\le\lceil\sqrt q\rceil$ por dos de los primeros $\lceil\sqrt q\rceil+1$ múltiplos de $z$ en la misma celda del círculo. Un par mínimo es primitivo. Para un visitante común escribo $vt'-ut=lq$. Si $l=0$ obtengo $(t,t')=s(v,u)$ y $0<|ps|<M/h$. Si $l\ne0$, hay $O(hK/q)$ rectas con $O(K/h)$ puntos cada una, y $t$ fija $p$ módulo $q$. Quedan $O(M^{b-a})$ opciones, dando (3). La magnitud $M^{0.2541}$ corresponde al conjunto de visitantes y sigue siendo válida si se cuentan solo los que satisfacen más restricciones.

Para (4), sean $J=|\Delta|>0$ y $A_B$ los pares ordenados dentro de $\Delta\subset\mathbb F_q^\times$ de altura $\le B$, incluidos bucles. La simetría da $\ge A_B^2/J$ caminos de longitud dos. Para extremos dados, los productos de numeradores y denominadores de los representantes mínimos satisfacen la congruencia del cociente de los extremos en la caja de radio $Y=B^2$.
Hay $O(Y^2/q+Y/h)$ soluciones con coordenadas no nulas módulo $q$, contando rectas para $Y\ge h$ y ninguna para $Y<h$. Un par de factorizaciones con signos fija el vértice intermedio. El número de factorizaciones en una cantidad fija de factores es subpotencia por la distribución de los exponentes primos. Al sumar sobre extremos,
\[
   \frac{A_B^2}{J}\ll_\epsilon B^\epsilon
   \left(\frac{J^2 B^4}{q}+B^2 E(\Delta)\right).
\]
Sumando $A_B/B$ por escalas hasta $\min(J,(Jq)^{1/4})$, el resto y el término de área cuestan $\ll_\epsilon J^\epsilon(J+J^{7/4}q^{-1/4})$. El otro término cuesta $\ll_\epsilon J^\epsilon\sqrt{J E(\Delta)}$ y se absorbe elevando al cuadrado el coeficiente. Se toma $\epsilon$ menor según el $\xi$ final. La pérdida de divisores se toma a escala de $J$, sin tasa de crecimiento mínima.

Para (5) hace falta el coeficiente exacto de área. Pongo $X=\lfloor K\rfloor$. La sección de $v j-u i=lq$ en $[-X,X]^2$, en unidades del paso primitivo $(v,u)$, es la intersección de dos intervalos móviles de longitud fija. Su longitud tiene variación total $\le4X/h$ y la integral en $l$ vale $4X^2/q$ por el jacobiano $q$. En $O(1+hX/q)$ secciones enteras hay un error acotado al reemplazar longitud por puntos, gracias a la primitividad. Como $X\gg\sqrt q$, todo el error es $O(X/h)$. Solo el origen usa una coordenada nula. El recuento de puntos restantes es el de direcciones comunes porque $2X<q$. Al centrar se resta por pareja $(2X)^2/(q-1)\ge4X^2/q$, lo que da (5), también en la diagonal.

### 2.2. Mayorante y media simultánea

Tomo las progresiones $Y_p$ de paso $p$ y origen $b_p$ arbitrario, longitud $\le 2\lfloor K\rfloor+1$, pesos $0\le w_p\le W_0\le M^{0.0012}$ con $W_0\ge1$ y $\sum w_p\le mk$, $m\ge1$. Para $H=\lfloor M^{0.164}/16\rfloor$, las fases $\bar p(r-b_p)/q$ en una progresión son $j/q$ con $Hj/q\le1/8$ módulo uno. Por tanto el núcleo de Fejér $F_H$ del §2.3 satisface $F_H\ge H/4$ allí. El mayorante $P$ de dicho apartado tiene media $4\sum w_p/(kH)$.

En la transformada aditiva normalizada la frecuencia $l\ne0$ de $P$ solo recibe los $h\equiv lp\bmod q$, $1\le |h|\le H$, con coeficiente $\le4w_p/(kH)$ en módulo. Separando signos, la suma en $l\ne0$ de los cuadrados de los pesos acumulados para signo positivo cuenta igualdades $h_1/p_1=h_2/p_2\bmod q$. Es $\mathbb E_\chi |A_\chi S_\chi|^2$ en las notaciones del autor. Invertir el carácter de un factor no cambia el módulo porque los pesos son reales. El principal cuesta $O(m^2)$ tras multiplicar por $q/(kH)^2$ de Parseval. Para los demás uso $\sup|A_\chi|\le mk$ y $\mathbb E|A_\chi|^2\ll M^{b-a}W_0 mk$ por multiplicidad. La interpolación en Hölder con $d/(d-1),d$ da exactamente (8). Para $d=3$ el momento normalizado de $S_\chi$ cuesta $M^{o(1)}$ ya que $H^3<q$.
El exponente exterior con $W_0=1$ es $b-0.164+(1-1/d)(b-a-(1-b))$, menor que $0.1396$ para $d=3$ y que $0.060$ para $d=7$. El primer caso admite sumar $0.0008$ por $W_0$ y quedar bajo $0.141$.

Para $d=7$, sea $a_n$ el número de representaciones de $n$ como producto de siete enteros de $[1,H]$. Se tiene $\sum a_n^2\ll_\epsilon H^7 M^\epsilon$. Los productos no son múltiplos de $q$. Con $b_r=\sum_{n\equiv r(q)}a_n$, quitar el principal deja $(q-1)\sum b_r^2-H^{14}$, menor o igual que $q\sum b_r^2-H^{14}$, la energía aditiva sin el cero. Uso la separación circular $M^{-2b}$ de las fracciones reducidas $l/q$ como en B-365 §11.4. Ahora $H^7<M^{2b}$, por lo que tomo intervalos de longitud $M^{-2b}$. Para $f(t)=\sum a_n e(nt)$ la suma puntual está acotada por
\[
 M^{2b}\int|f|^2+2\|f\|_2\|f'\|_2
 \ll (M^{2b}+H^7)\sum a_n^2 .
\]
La división por $q(q-1)H^7$ en cada sumando cuesta a lo sumo $O(M^{-2a}/H^7)$. Luego $\sum Z_q/q\ll_\epsilon M^{2(b-a)+\epsilon}$ y Hölder con $\epsilon=0.0004$ prueba (7). El $Z_q$ es independiente de los orígenes, pesos y máscaras, incluso si se deciden tras fijar $q$.

## 3. Cuatro vecinos y selección de desplazamientos

### 3.1. La cuarta potencia

Sea $m=\max(1,\sum_{p\ne q}\nu_p)\ll M^{0.0012}$ con $0\le\nu_p\le M^{-0.4168}$ y $\sum_{p\in Q(\delta,j)}\nu_p\ll1/j+M^{-0.02}$ uniformemente. Pongo $f(\delta)=\sum_{p\in Q(\delta,1)}\nu_p$ para $\delta\ne0$. El error de (3) multiplicado por el peso máximo cuesta $M^{-0.1627}$. Para la recta central se puede usar (9), o bien (2) con $k\le M^{0.418}$. Así las masas de intersección se acotan simultáneamente por
\[
 O(1/h+M^{-0.02}),\qquad O(M^{0.0012}/h+M^{-0.1627}).
\]
Cauchy ponderado sobre las etiquetas de $J$ listas de masa al menos $t$ acota $t^2J^2$ por $m$ veces la suma de las masas de intersección. Se absorbe el error de la primera cota para $t\ge M^{-0.006}$, el de la segunda desde $M^{-0.075}$. Para $J\le M^{0.16}$ vale $J^3<q$. Por (4) queda $J^{1-\xi}\ll_\xi m/t^2$ o $\ll_\xi M^{0.0012}m/t^2$ respectivamente. Con $(1-\xi)^{-1}=1+\theta$, $0<\theta\le0.01$, esto da los dos tramos de (12), pues no cabría un subconjunto de $\lfloor M^{0.16}\rfloor$ elementos por $(0.0024+0.15)1.01<0.16$.

Por (9), $f=O(1)$. Al multiplicar por $t^4$ y sumar los niveles diádicos, el tramo alto cuesta $O_\theta(m^{1+\theta})$ y el medio cuesta $o(m)$, dado que $0.0012(1+2\theta)-0.006(2-2\theta)<0$. Abajo se usa (6) con $w_p=k\nu_p$ y las progresiones $p[-\lfloor K\rfloor,\lfloor K\rfloor]$. Donde $f\le2\mu$ se paga $O(q\mu^4)$ y en el resto se usa $f^4\le4 M^{-0.150}|P-\mu|^2$. Ambos costes son $o(m)$ por $b-4(0.164)=-0.0739$ y $0.141+0.0012/3<0.150$. Esto demuestra (10)–(12), incluso con tasas lentas.

Verifiqué (12a) separando en $\sqrt{\log(2B)}$ los primos de cada producto de la caja de radio $B^2$. El logaritmo del número de divisores cuesta $O(\sqrt{\log(2B)}\log(2+\log(2B)))$ para los menores y $O(d(B))$ para los demás, con $d(x)=\log(2x)/\log(2+\log(2x))$. Ambos costes se absorben en $O(d(B))$. Esto permite $\exp(Cd(J))$ en vez de $J^\xi$ en (4). En el tramo alto primero se fija $\theta=0.01$ en (12), con lo que $d(J)\ll d(\max(1,m/t^2))$ para $J\ge1$. Al repetir Cauchy queda $J\ll X\exp(C d(X))$ con $X=\max(1,m/t^2)$. Para $t\le1$ uso $d(m/t^2)\le d(m)+d(1/t^2)$ y $\exp(Cd(1/t^2))\ll_C1/t$. La suma de $t^4 J$ converge geométricamente al bajar $t$.

### 3.2. La selección de B-362 y el orden

Leí [B-362 §§1–5](../../packets/rango_sin_segmentos/informe.md) y reconstruí su entrada mínima de §3.2 para prescindir de las propiedades adicionales de los segmentos. Bajo la hipótesis $|U|=o(M)$ ya se ha obtenido el grafo inicial de B-362 (9). Antes del arco, con $cLK_q\le\deg(q)\le2LK_q$, el peso $1/k$ por vecino da (9) aquí por (2).

En el segundo caso escribo $R=M^{0.7905}$, $D_*=R^2/M$, $H_*=M/R$, $T_p=R/p$, $T_-=M^{0.2084}$. Fijada la lista de vecinos $A_q$ antes del arco, para $\theta$ uniforme en el círculo se llama activa a $p$ si alguna fracción reducida de denominador $pt$, $T_p\le t<2T_p$, está a distancia $\le1/(100M)$ de $\theta$. Su indicador está mayorado por la suma en $t$ de $F_{pt}=1_{\{\|pt\theta\|\le1/H_*\}}$.

* En cualquier sublista $J\subset A_q$ de tamaño $\le3k$, esta suma con pesos $1/(T_qT_p)$ tiene media $\ll |J|/k$. Para dos denominadores $s,s'\in[R,2R)$, condicionar en $s\theta$ deja $s'\theta$ uniforme en una malla de $s/(s,s')$ puntos. La covarianza queda $\ll(s,s')/(H_*R)$. Los multiplicadores son menores que los primos. Sumar sus máximos comunes divisores por divisores comunes cuesta $O(T_pT_{p'}\log M)$, con un factor adicional $p$ para dos denominadores de la misma etiqueta. La varianza es $\ll(|J|^2+M^b|J|)\log M/(M T_q^2)\ll M^{-0.4155}$.
* Para $J=A_q\cap Q(\delta,j)$ solo preocupan los $\delta$ con $|A_q\cap Q(\delta,1)|\ge T_q T_- M^{-0.02}$. La cuenta cuadrática de B-362 (8) se obtiene sumando $F(l p)$ con $F(y)=\sum_{0<|t|\le K} e(yt/q)$. El cero aporta $\ll |A_q|^2K^2/q$ por ortogonalidad. Para los demás se usa $\sum_{y\ne0}|F(y)|\ll q\log q$. El máximo de la suma de módulos sobre los vecinos cuesta $\ll M^{b-a}q\log q$, su suma en $l$ cuesta $\ll |A_q|q\log q$. Tras dividir el producto por $q$ y añadir el cero se obtiene $O(M^{1.0902})$. Hay así $O(M^{0.2966})$ residuos preocupantes. Basta probar $j$ diádicos por inclusión, con media $\ll1/j+1/k$. Chebyshev al nivel $M^{-0.02}$ deja una excepción de medida $O(M^{-0.07})$ por etiqueta. Se retiran todas sus aristas. El coste esperado ponderado es $\ll M^{-0.07}LM/T_-^2=o(LD_*)$.
* Para cada arista original con denominadores $s=pt,s'=qt'$ hay $\gg T_pT_q D_*$ elecciones de $t,t',d$ dos a dos coprimos con $D_*/400\le d\le D_*/200$. Para primos pequeños la proporción se obtiene por el teorema chino de los restos, con producto de factores $1-3/l^2+2/l^3$ acotado inferiormente por una constante positiva. Los primos mayores descartan a lo sumo una constante por la cola de $\sum_l1/l^2$ por cuenta de múltiplos. Como $p,q>D_*$, una solución de $hs'-h's=d$ da dos fracciones reducidas únicas en $(0,1)$ a distancia $\le1/(200M)$.
  Para una misma etiqueta, dos fracciones reducidas se separan por $\ge p/(4R^2)>2/(100M)$. Los intervalos comunes de las elecciones distintas por arista son disjuntos, de longitud $\gg1/M$. Se obtiene peso esperado $\gg D_*/M$ por arista antes de la retirada. Entre etiquetas distintas los denominadores son distintos y la separación $\ge1/(4R^2)$ permite $O(D_*)$ etiquetas activas. La poda sucesiva de etiquetas cuyo peso no alcanza $cL$ cuesta $O(cLD_*)$. Queda la selección mínima con B-362 (11) y (13).

Por tanto el peso $1/(T_qT_p)$ después del arco satisface la hipótesis local de (9) aquí y $\sum\nu_p\gg L$. El grado superior $2L K_q$ y $K_q/(T_qT_-)=M^{0.0011}$ dan $m\ll M^{0.0012}$ y el peso máximo es $M^{-0.4168}$. En ninguno de estos pasos se ha supuesto que todos los grafos de los mismos grados cumplan B-362 (11).

En ambos dominios $m\to\infty$ y (10) acota el riesgo de una diferencia común entre cuatro elecciones independientes de ley $\nu_p/m$ por $O_\eta(m^{-3+\eta})$, por unión sobre $\delta\ne0$. Fijadas cuatro clases, dos soluciones para el resto de $q$ implicarían tal diferencia restando las posiciones de cada cruce. Una buena elección impide dos soluciones simultáneamente para todas las asignaciones de esas cuatro clases. Se preserva la posibilidad de cero soluciones si los datos no son realizables.

Los relojes exponenciales independientes de intensidad $w_p=1$ antes o $1/T_p$ después del arco dan, en $q$ y sus vecinos, nombres sucesivos independientes proporcionales a esas intensidades. Esto se sigue de integrar la densidad del primer mínimo y aplicar la falta de memoria a las esperas restantes.
Condicionado a completar un bloque de cuatro antes de $q$, las elecciones con reposición tienen la ley correcta en ambos casos. Si $W_q=\sum_{p\sim q}w_p$, la probabilidad $P_q$ de no completar un bloque bueno cumple $P_q\le 4w_q/(w_q+W_q)+P_q/2$ cuando $M$ es grande. Las repeticiones de vecinos no requieren más residuos. Ordenar por la primera llegada y sumar sobre vértices da sendas muestras de $O(N/(L K_-))$ y $O(n_0/(L T_-^2))$ sobre los $N$ o $n_0$ vértices respectivos. El orden, la muestra y las aristas consultadas sirven para todas las realizaciones del grafo fijo.

La imposibilidad local con tres vecinos parte de tres cruces en $[M/4,3M/4]$. En la caja de índices $0\le j_i\le K_-/8$, los pares de diferencias relativas a la tercera coordenada toman a lo sumo $q^2$ valores módulo $q$. Restar un elemento de una fibra máxima da $\gg K_-^3/q^2\gg M^{0.0895}$ desplazamientos comunes. Son distintos módulo $q$ por la longitud de cada coordenada y el hecho de que $p_i$ es unidad. Cada posición cambia en $\le M/8$. Se retira el cero y, con etiquetas distintas, a lo sumo un resto por pareja para evitar posiciones compartidas. Nada impone en esta cuenta conservar los restantes encuentros de un grafo.

### 3.3. La retirada de divisores

Como $2K<q$, cada testigo $pt$ con $0<|pt|<M$ es único dados $p,\delta$. Para $f_0$ se conservan solo los testigos con $|t|$ sin divisores en $(D_0,m^{1+\sigma}]$, $\sigma>0$, $D_0\ge1$. Para $D_0>m$ basta (10) con $\eta=1$.
En otro caso, para cada $\delta$ hay $O(j)$ diferencias de altura exactamente $j$ con ella, contando el borde de la caja. Hasta $D_0$ las masas de intersección suman $O(D_0+D_0^2M^{-0.02})=O(D_0)$. Para $D_0<h\le m^{1+\sigma}$ no quedan testigos simultáneos de la forma $s(v,u)$ porque $h$ divide al menos una coordenada. Las demás rectas siguen costando $O(M^{-0.1627})$. Para alturas mayores basta la primera cota de §3.1 de esta lectura. Si $J$ listas conservan masa $\ge\tau$, Cauchy da
\[
  \tau^2J^2\ll mD_0 J+(m^{-\sigma}+mM^{-0.02})J^2 .
\]
Por encima de $C_0\max(m^{-\sigma/2},M^{-0.006})$ con $C_0$ suficiente esto da $J\ll mD_0/\tau^2$. El máximo es $O(1)$ y se suma por niveles. Desde $M^{-0.006}$ hasta ese umbral, (12) cuesta $\ll_\theta m^{1+\theta}(m^{-\sigma(1-\theta)}+ M^{-0.006(2-2\theta)})=O_\sigma(m)$ con $0<\theta\le\min(0.01,\sigma/(1+\sigma))$. Los tramos inferiores ya son $o(m)$. Queda (13a), incluso si el umbral excede el máximo de $f_0$.

Para visitas auténticas entre dos restos distintos, el índice del testigo es la diferencia real entre posiciones dividida por el primo. Cualquier recorte por sitio conservado reduce esas masas. Si se toma un subconjunto óptimo distinto en cada resto, se lo separa en dos partes después de elegirlo. La parte filtrada sigue dominada por $f_0$, y por la desigualdad triangular en norma cuatro la parte suprimida conserva el momento salvo error relativo $o(1)$ si el cociente original entre momento y $m$ diverge y $D_0$ es fijo.

## 4. Orígenes y máscaras libres

Tomo las progresiones $Y_p$ de paso $p$ y longitud $\le\lceil M/p\rceil$, con $0\le w_{p,r}\le w_p1_{r\in Y_p}$ y $0\le w_p\le1$. Pongo $d=\sum w_p$, $m=\max(1,d/k)\le M^{0.1642}$, $B(r)=\sum_p w_{p,r}/k$, $G=(B-4m/H)_+$. Si $d=0$ es inmediato. Para $J$ restos de un nivel $t\le B<2t$, Cauchy da $(ktJ)^2\le d\sum_{p:w_p>0}a_p^2/w_p$ con $a_p$ la suma de las máscaras en el nivel. La diagonal de la suma de cuadrados cuesta $\le 2ktJ$. Fuera de ella, $w_{p,r}w_{p,s}/w_p\le w_{p,r}$ y la presencia de ambos restos exige $p\in Q(s-r,1)$. Así (18) conserva el peso local de masa $<2kt$ en cada $r$.

Para $t_1=M^{-0.05}m^{2/3}$ y $t\ge t_1$ limito inicialmente $J\le M^{0.155}$. Con $\Delta=(S-r)\setminus\{0\}$, Cauchy en los visitantes y (2)–(4) dan por resto
\[
  \ll\sqrt{kt}\,(k E(\Delta)+M^{0.2541}J^2)^{1/2}
      \ll_\xi k\sqrt t\, J^{(1+\xi)/2},
\]
pues $0.2541+0.155<1-b$ y $3(0.155)<a$. Si no domina la diagonal, (18) implica $J^{1-\xi}\ll_\xi m^2/t^3$.
Tomando $(1-\xi)^{-1}=1+\theta\le1.01$ se obtiene (19). Los dos exponentes en $M$ no pasan de $0.05+0.1642/3$ y $0.1515$, por lo que un subconjunto de $\lfloor M^{0.155}\rfloor$ elementos ya daría contradicción.

Desde $t_2=M^{-0.072}m^{2/3}$ agrupo los pesos de un resto por $\beta=p\bmod q$, con masa $\le2kt$ y máximo $O(M^{b-a})$. En (18) uso $\delta/p\in V$ para $p\in Q(\delta,1)$. Por (5) y Cauchy, el coste por resto es
\[
  \ll kt J K/q + (kt M^{b-a}K E(\Delta))^{1/2}.
\]
El primer término se absorbe tras sumar en $r$ porque el cociente es $O(M^{-0.164}m/t)=o(1)$ por $0.072+0.1642/3<0.164$. Si no domina la diagonal, $J^2\ll M^{0.0002}(m^2/t^3)E(\Delta)$. Aplicar (4) con $\xi=0.0001$ y $J\le q$ da $J\ll A(1+J^{3/4}q^{-1/4})$, $A=M^{0.0003}m^2/t^3$. Así se obtiene $O(A+A^4/q)$ y junto a la diagonal queda (20).

Para la integración hasta $C\sqrt m$ uso $t_2\le t_1\le\sqrt m$. Por encima de $t_1$, (19) multiplicada por $t^4$ tiene potencias positivas de $t$ y suma $O_\theta(m^{5/2+\theta/2})$. Desde un corte $T$ entre $t_2$ y $t_1$ hasta $t_1$, los exponentes son $3,1,-8$ y se obtiene (21) sin factor logarítmico.

Por debajo de $T$ se tiene $G^4\le T^2|P-\mu|^2$. Verifiqué cada corte.

* Con $T=t_2$, el último término de (21) es $M^{-0.0048}m^{8/3}$ y el segundo $M^{-0.0497}m^{8/3}$. Del primer control de (7) se añaden $O(M^{-0.144}m^{10/3}+M^{-0.0041}m^{8/3})$. Como $0.1642(5/6)<0.144$, esto da (14).
* Con $T=\min(t_1,m^{1/4})$, se cumple $T\ge t_2$ por $0.1642(5/12)<0.072$. Si $T<t_1$, el último término de (21) es $M^{-0.5808}m^6\le m^{5/2}$ por $0.1642(7/2)<0.5808$. Si $T=t_1$ ese tramo es vacío. Debajo del corte uso la segunda varianza de (7), con $T\le m^{1/4}$ para el término principal y $T\le t_1$ en el otro. Se obtiene $\ll m^{5/2}+M^{-0.040}m^{52/21}Z_q^{1/7}$. Como $52/21<5/2$, al normalizar se puede tomar el supremo en todos los datos antes de aplicar la media de (7). Esto prueba (15).

Cambiar $G$ por $B$ cuesta un factor absoluto y $O(q(m/H)^4)=O(M^{-0.0739}m^4)$. Esta cantidad debe descontarse antes de normalizar en la versión simultánea. Para los picos $B>C\sqrt m$, $C\ge4$, escribo $S=\sum B$ sobre ellos y $J$ para su número.
Cada par distinto comparte peso $\le3k$ por (2). La misma expansión con la masa real da $S^2\le m(S+3J^2)$, así $S\le2m$. Por orden decreciente, $B_i\le2m/i$. Adjudicar al primer pico cada etiqueta activa pierde en el $i$ a lo sumo $3(i-1)$ tras normalizar. La suma de esas pérdidas por $B_i^3$ cuesta a lo sumo $24m^3\sum i^{-2}$, mientras los pesos adjudicados suman $\le d/k$. Quedan (16) y (17). Para el momento de orden $m^4$ con $m\to\infty$ se puede usar $B_i^4-b_i^4\le4 B_i^3(B_i-b_i)$. Aquí cada etiqueta paga una sola vez. No se repite ese descuento al pasar de un módulo a otro.

## 5. Reconstrucción del ejemplo de muchos visitantes

### 5.1. Reserva, listas y ahorro de primos

Fijo $0<\lambda<2b-1$ y escojo $a_*\in(a,b)$ con $\gamma=a_*+b-1-\lambda>0$. Hay suficientes primos en $(M^b/C,M^b]$ para las $\lfloor M^\lambda\rfloor$ filas marcadas. Se pueden elegir disjuntas porque su tamaño total es $O(M^{\lambda+1-b})=o(M^{a_*})$ y cada sitio anterior excluye a lo sumo un resto. La reserva en cada turno usa $(M^{a_*},M^b]$ y omite los marcados y todos los visitantes anteriores. En cada fila el número de nuevos visitantes es a lo sumo $2Jk$ por (25), con $J=M^{o(1)}$. Por ello el coste recíproco total retirado es $O(M^{-\gamma+o(1)})$ de forma determinista. Condicionar después en el éxito no altera la disponibilidad $\log(b/a_*)+o(1)$.

Sea $y=(\log M)^{0.9}$, $\mathcal L$ los primos en $(y^{0.9},y]$, $\mathcal I$ los $J$ divisores del producto de ellos. El producto es $M^{o(1)}<q$ y $\log J\asymp y/\log y$ por §1 de esta lectura. Los desplazamientos $\beta i$ para $i\in\mathcal I$ son distintos y no nulos si $\beta\in\mathbb F_q^\times$. Para cada $p$ pongo $N_p=\lfloor M/(100p)\rfloor$. La condición $pt\equiv\beta i\bmod q$, $1\le t\le N_p$, determina a lo sumo un $t$. Pido además al menos $h$ factores comunes de $i,t$ en $\mathcal L$. Esto define los conjuntos $A_i(\beta)$ y $A(\beta)=\bigcup_i A_i(\beta)$. Para cada $i$ hay $\le1+k/100$ posibilidades de $pt$, cada una con un solo divisor de la franja. Esto prueba el límite (25) empleado antes.

Para verificar las dos medias de (26) tomo $h=\lfloor y^{0.2}\rfloor$ o $h$ fijo. Para cada $E\subset\mathcal L$ de tamaño $h$ sea $d_E=\prod_{\ell\in E}\ell$. Hay $\gg N_p/d_E$ enteros $t$ divisibles por los primos de $E$ y por ningún otro de $\mathcal L$. Se quitan los múltiplos de $d_E\ell$ con $\ell\notin E$ y basta la suma de recíprocos $\log(10/9)+o(1)<1$, pues $d_E\le y^h=M^{o(1)}$. Las elecciones de $E$ quedan disjuntas. Una proporción $2^{-h}$ de los índices $i$ admite $d_E\mid i$. En la elección ordenada de los factores queda en cada paso masa recíproca separada de cero al perder a lo sumo $h/y^{0.9}=o(1)$.
Luego $\sum_{|E|=h}1/d_E\ge c^h/h!$. Cada par $(t,i)$ fija una $\beta$. La unicidad de $t$ y $\sum_p N_p\asymp_\lambda M$ en la reserva prueban
\[
  \mathbb E_\beta\sum_i |A_i(\beta)|/k\gg_\lambda \rho J,\qquad
  \rho=(c_0/h)^h.
\]
En cambio si $p$ participa al menos una vez, $\beta=p(t/d_E)/(i/d_E)$ para algún $E$ común. El denominador sigue en $\mathcal I$ y el nuevo numerador sin $p$ es $\le N_p/y^{0.9h}$. Hay a lo sumo $J N_p/y^{0.9h}$ posibilidades de $\beta$ por $p$. Así $\mathbb E_\beta m_0\ll J y^{-0.9h}$ para $m_0=|A(\beta)|/k$. Esta cancelación solo necesita un testigo por primo y explica por qué las dos medias tienen escalas distintas.

### 5.2. Posiciones reales y condicionamiento

Con $\beta$ elegida, repartir por bloques de $|X_q|$ mediante permutaciones uniformes independientes mantiene la ocupación de los sitios de $X_q$ entre piso y techo de $|A(\beta)|/|X_q|$. A cada etiqueta $p$ se le da la única clase por su posición $x_p$ en ese reparto. Para $p\in A_i$ se usa el destino $x_p+pt$. El mismo $x_p$ sirve en todos los índices en que participa. Condicionado en $x_p$, otra etiqueta de $A_i$ puede colisionar con ella en origen o destino en a lo sumo dos posiciones. La probabilidad es $\le2/(|X_q|-1)$ tanto si comparte bloque como si pertenece a otro. Incluso contando colisiones fuera del intervalo, por (25) y la probabilidad $1/4+o(1)$ de caer en $[M/4,M/2]$ queda una probabilidad de retención $\ge1/5$. El destino dista $\le M/100$ y está en la zona central.

Sea $S=\sum_i B_i$ con $B_i$ las retenciones normalizadas. Se tiene $B_i\le B_q^*(c_q+\beta i)$, $S\le2J$, $\mathbb E S\ge c_2\rho J$, $\mathbb E m_0\le c_3 J y^{-0.9h}$. Restar $(c_2/(2c_3))\rho y^{0.9h}m_0$ a $S$ deja media al menos $c_2\rho J/2$ y máximo $\le2J$. Por tanto (28), que pide al menos $c_2\rho J/4$ de esa diferencia, tiene probabilidad $\gg_\lambda\rho$. Todas las cotas son condicionales a la historia anterior. Se puede imponer ese suceso en cada turno. En él $S^4/J^3\le\sum B_i^4\ll\max(1,m_0)^2$ por Hölder y (10) con $\eta=1$, aplicable por (25) con $J=M^{o(1)}$. Así $m_0$ excede toda potencia fija del logaritmo porque $\log(1/\rho)=o(\log J)$.

### 5.3. Visitas ajenas y tamaño de la obstrucción

Fijo $z\notin X_q$ en un turno. La lista $Q(z-c_q,1)$ admite $\le3k$ visitantes y cada uno tiene a lo sumo una posición de salida que alcance $z$, por $pq>M$. Antes de imponer (28), cada primo entra en el grupo con probabilidad $\le J N_p/(q-1)\ll J M^{1-a_*-b}$. Dada $\beta$, la posición es uniforme en $X_q$ para un visitante. Al sumar sobre la lista y dividir por la probabilidad de (28) queda una probabilidad de acierto del grupo $\le M^{-\lambda-\gamma+o(1)}$. Las cotas son uniformes dada la historia. Para $s_0$ grupos concretos se multiplican sucesivamente, sin suponer independencia. Sumando las elecciones de grupos y sitios queda $O(M^{1-s_0\gamma+o(1)})$ que tiende a cero con $s_0\gamma>2$.

Para $j$ aciertos de etiquetas dadas de un mismo grupo, la ley de permutación en cada bloque de $N=|X_q|$ da como probabilidad cero o el inverso de un producto descendente por bloque. Los primeros $l$ factores de ese producto tienen media geométrica al menos $(N!)^{1/N}\ge N/e$. La probabilidad conjunta antes de (28) es $\le(e/N)^j$. Tras sumar las elecciones en $\le3k$ visitantes y condicionar en (28), queda $\ll\rho^{-1}(C'/j)^j$, sumable en sitios y grupos con $j=\lceil\log M\rceil$. Esto obtiene ambos controles en una misma realización.

Los primos restantes pasan por la clase cero. Aportan a lo sumo uno en cada entero positivo del intervalo. En una fila marcada los visitantes propios por sitio son $m_0+O(1+m_0/k)$ y los ajenos $O_\lambda(\log M)$. Como los cruces son únicos, $m_q=(1+o(1))m_0$. Fuera de la unión $Y$ de filas marcadas el grado es $O_\lambda(\log M)$. Una fila cualquiera sin marcar toca $Y$ en $\le M^\lambda$ posiciones, de grado $M^{o(1)}$ cada una. Su contribución normalizada es $\le M^{\lambda-(1-b)+o(1)}=o(1)$. Así se recupera exactamente la caracterización de las marcadas por $m_q>(\log M)^2$.

En (28) basta aplicar tres veces $S\gg\rho J$ y una vez $S\gg\rho y^{0.9h}m_q$ para obtener $S^4/J^3\gg\rho^4 y^{0.9h}m_q$. Para $h=\lfloor y^{0.2}\rfloor$ el logaritmo del factor es $(0.1+o(1))h\log y$, suficiente para (22). Para $h$ fijo, $S\gg_{h,\lambda} J$ y $B_i\le2$, luego hay $\gg_{h,\lambda}J$ restos de nivel positivo fijo y $J\gg_{h,\lambda}y^{0.9h}m_q$.
Tomar $0.81h>A$ prueba (23). Para (28a), con $y=c_5\log M$ y primos en $(y/C_5,y]$, se tiene producto $<q$ con $c_5$ suficientemente pequeño y masa $\asymp1/\log y$ para $C_5$ grande. En este caso basta que el producto sea $<q$, aunque ya no se asegure que sea $M^{o(1)}$. Sí lo son $J$ y $y^h$ con $h=\lfloor\kappa y^{1/4}/\log y\rfloor$. La pérdida de masa en cada paso es $O(h/y)=o(1/\log y)$. El factor final es al menos $(c_6^4/(C_5\kappa^4))^h$ por la nueva $\rho=(c_6/(h\log y))^h$. Fijando $\kappa$ pequeño se prueba la mejora.

Se mantiene $\sum_{q\ \mathrm{marcado}}1/q\ll M^{\lambda-b}=o(1)$ y la masa retirada de los primos asignados a estas construcciones es $o(1)$. Los demás, con clase cero, ya ocupan $(s+o(1))M$ sitios. Este punto impide interpretar el ejemplo como una familia de unión escasa.

## 6. El otro cuarto momento y la implicación de §7

Para (29) las $M^{0.01}+O(1)$ marcadas disjuntas tienen $O(M^{0.4279})$ sitios. Dotar a cada uno de $T=\lfloor M^{0.145}\rfloor$ visitantes nuevos requiere $O(M^{0.5729})$ primos. En cada elección hay $\gg M^b/\log M$ disponibles incluso excluyendo los que darían otro acierto en $Y$, a lo sumo uno por diferencia no nula. Para $z\notin Y$ cada turno admite a lo sumo un primo que llegue a $z$. Por las probabilidades condicionales y la unión de turnos, la probabilidad de $200$ o más aciertos es $O((M^{0.5729-b}\log M)^{200})=o(M^{-1})$.
Al completar por clases cero, en cada marcado el grado está entre $T+1$ y $T+2$, y fuera queda acotado. Cada marcado aporta a $H_q(T)$ al menos $T(1-1/k)$. Sale $\gg M^{0.01+4(0.145)-b}=M^{0.0079}$ en (29). En (1) las mismas filas cuestan $O(M^{0.5729})$. El tope $T\le M^{0.0001}$ sigue sin resolver.

Para (30) los conjuntos de etiquetas $A_0,A_1,Q$ son disjuntos, $F_i=\min(1,D_{A_i}/T)$ en $I$ y cero fuera, y $V_q$ suma $F_0(x)F_1(x+q)$ sobre un resto, dividido por $k$. La media sobre restos es $\le(s+o(1))/T$ y el factor de Fourier es $1/(qk)=1/M$. Si $|U|=o(M)$, se toma $T=\lfloor L/10\rfloor$ y cada primo elige grupo de forma uniforme e independiente. Las incidencias en sitios con $D<2L$ o cuyo siguiente sitio tiene grado así cuestan $o(M)$ por la inyección de predecesores dentro de cada etiqueta. Se pierde un último sitio por fila a lo sumo. En el resto, dada $q\in Q$, cada una de las dos cuentas requeridas domina una binomial de $2L-1$ ensayos con probabilidad $1/3$. Sus riesgos de no alcanzar $T$ suman $O(1/L)$ por Chebyshev. No hace falta independencia entre ellas. Se obtiene $\mathbb E\sum_{q\in Q} V_q(c_q)/q=s/3+o(1)$. Al restar $(3/4)\mathbb E\sum_{q\in Q}1/q$, la diferencia es $s/12+o(1)$. Como $V_q\le 1+1/k$, alguna partición da masa recíproca separada de cero con $V_q(c_q)>3/4$. Esto contradice (30) si estuviera demostrado.

En el ejemplo de §5, si $T=\lfloor(\log M)^2\rfloor$, fuera de $Y$ los factores son $O(1/\log M)$. En una progresión distinta de las marcadas hay a lo sumo $|\mathcal Q|$ posiciones en $Y$, tanto al contar $x$ como $x+q$ dentro de $I$. Luego $V_q=o(1)$ uniformemente allí. Los únicos restos que podrían contribuir a (30) son los marcados, uno por etiqueta marcada, y su masa es $o(1)$.

**Primer obstáculo y siguiente ensayo.** Los controles de las diferencias excluyen el desplazamiento cero. La suma simultánea de (15) cobra todas las etiquetas disponibles para una consulta, cuyo coste normalizado puede superar al grado buscado por una potencia. Falta limitar la reutilización de etiquetas en una masa fija de filas. En (30) ensayaría primero el peso de los términos de la cuarta potencia con dos posiciones consecutivas compartidas. Para una consulta $q$, si dos de los cuatro pares $(x,x+q)$ comparten posición, los inicios coinciden o difieren en $q$ o $-q$. Al fijar una fila se pierden así tres posibilidades como máximo para un inicio en lugar de $\asymp k$. En el resto elegido por cada $q$ el coste normalizado es $O(1/k)$, por ser los factores $\le1$. Sumado con $1/q$ en esas filas da $o(1)$. Esta estimación no se suma sobre todos los restos de (30) sin controlar antes cuántos son relevantes. Para una mejora de $1/e$ bastaría controlar la masa de **consultas** con algún resto alto mediante los términos con ocho sitios distintos, permitiendo elegir un resto por $q$. No se dispone de esa cota.

## 7. Fuentes, comprobaciones y relevo

### 7.1. Versión y alcance de la lectura

La base de esta lectura es `04bf2f3f1dc64de85db489f0fb910f41ef12e0c8`, la copia `0670c9cadc2766252d2daea6e4e7463cd8db4fe3` en la rama `r20/lectura_filas371`, versiones de estado, prioridad y catálogo 173/16/362. La clave de B-371 es `b450dc657901aef1fe2861488cba397f518636d969614f94c271cceb5c2ddc68`. Revisé instrucciones del proyecto, estado, procedimiento, registro entre pares, ficha y relevo. Consulté el diario y los intentos por alcance. La producción de Codex examinada está integrada en `2a2a5ecb5b66083012c9a102e4a0772d17cfb7cb` y el recibo de programa en `dfb6b2d6eba3504e52d912bf597938ef5f90d7d4`.

| Archivo | SHA-256 |
| --- | --- |
| [Informe de autor](../../packets/filas_modulo_q/informe.md) | `ba42be928dc9c64bf06bb5d2604e398714f8a9901f43fc7328b5088feafa2345` |
| [Programa de autor](../../packets/filas_modulo_q/verificar.py) | `7f48ac7030f4d30e985263d9ff13f46b52574f77a8b72bb7f10b7b192c4e116e` |
| [Control de esta lectura](control.py) | `472a7cfdb623f5c93363f98453f8950a0535a1c0bae1da28e1225dc576c402aa` |

Cotejé los nueve SHA-256 de las fuentes de la ficha y los seis programas indicados. Todos coinciden con las dos tablas del §8 del informe de autor identificado arriba. En `main` local `2478043331936492ce670b915b9bae49d3883e12`, versiones 174/16/365, seguían idénticos la ficha, los textos y los programas, incluido el paquete revisado, y se mantenía esta reserva. No hay remoto configurado.

He usado el [resumen del problema](../../../docs/research/bottleneck-brief.md), el alcance del umbral general y los alcances de [B-362](../../packets/rango_sin_segmentos/alcance.md), [B-227](../../packets/energia_espectral/alcance.md) y [B-353](../../packets/anclas_rigidas/alcance.md). La lectura de los informes anteriores se centra en las dependencias, sin dictamen nuevo sobre ellos. Reconstruí B-362 §§1–5 en lo que concierne a sus dos selecciones sin sitios y B-365 §§11.4 y 12.1 en los pasos usados de separación y transferencia. Para contraste leí las hipótesis y límites en [B-227 §§1 y 8.1](../../packets/energia_espectral/informe.md) y [B-262 §§1 y 7](../../packets/momento_filas/informe.md). Sus restricciones para bandas bajo la raíz o para una pérdida sublineal no intervienen en (2)–(29). Tampoco he utilizado la selección rígida de B-353 ni los antecedentes de comparación B-192 y B-330 como premisas.

### 7.2. Comprobaciones

Con Python 3.12.14 ejecuté desde la raíz los seis `verificar.py` asignados de `umbral_general_lean`, `rango_sin_segmentos`, `energia_espectral`, `momento_filas`, `anclas_rigidas` y `segmentos_propios`, además de los dos controles de esta revisión y del autor. Para cada ruta usé las cuatro variantes siguientes.

~~~sh
ruta=research/reviews/lectura_filas371/control.py
python3 -B "$ruta"
python3 -B -O "$ruta"
python3 -B "$ruta" --self-test
python3 -B -O "$ruta" --self-test
~~~

Con 7 segundos y 2 000 000 000 bytes de espacio de direcciones por ejecución, los 32 procesos dieron `CONTROL_OK` con código 0 o `VIOLATION:` con código 10 en las negativas. No hubo salida de error. Las salidas coincidieron byte por byte al cambiar la optimización. Para el control de esta lectura resultó

~~~text
CONTROL_OK (23, '2669/250000000') [2024, 2640, 1920, 2976, 1440] ['277/101250', '51893063821/26009371304802'] (37, 6603240) (4, 417, 214330532) [(30920, 10570, 29592, 1833), (1752, 230, 80, 1118)]
VIOLATION: sobrevive la recta de altura 4
~~~

El contraste independiente usa fracciones y enteros. Comprueba los márgenes de exponentes, los extremos del filtro, el riesgo de un bloque de cuatro con reposición en las dos leyes de intensidades y la fórmula de reinicio de los relojes. En el caso de Fejér representa las raíces de la unidad por exponentes módulo $47$ y verifica Parseval comprobando que la diferencia entre las dos listas de coeficientes es constante. Incluye traslaciones y multiplicidad de una misma dirección. También ensaya máscaras con dos picos y pérdida estrictamente positiva al asignar etiquetas, la cota local de (18), el recuento de visitantes reutilizados y la selección por la diferencia entre masa retenida y coste de visitantes. La prueba negativa usa solo divisores primos al filtrar $(2,4]$. Sobrevive una recta central de altura cuatro, impedida por el filtro auténtico. Los ejemplos ensanchan la franja. Estos cálculos verifican pasos concretos y carecen por sí solos de fuerza asintótica.

También ejecuté

~~~sh
git diff --check
python3 tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/filas_modulo_q --strict-warnings
~~~

Sin errores de espacios, incluyendo el contraste de los archivos nuevos frente al vacío. El control local dio «3281 archivos, 540 módulos, 345 lemas y objetivos, 235 investigaciones y 6 reservas. Control local OK.» La comprobación estática del programa y el recibo de autor dio cero errores y cero avisos. Esta entrega es una lectura de prueba escrita con recálculo local. No incluye verificación en Lean, decisión de promoción ni cambio de cota del problema.
