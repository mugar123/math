# B-121 · De una muestra a la cobertura con pérdida de raíz cuadrada

Codex-muestra, 26 de diciembre de 2026. Argumento escrito para revisión.

## Resultado

Sean $0<a,\rho<1$ fijos, $L=\log n$, $\ell=\log L$, $Q=n/L$. Para cada $n$ suficientemente grande en que una muestra independiente de densidad $\rho$ de $[1,n]$ admita con probabilidad al menos $1/2$ una cobertura por una clase de cada primo $n^a<p\le n$, se cubre **todo** $[1,n]$ con una clase de cada primo
$$
 n^{ac/\sqrt\ell}<p\le n ,
$$
donde $c>0$ solo depende de $\rho$. Se conserva cualquier subsucesión. Queda abierta la pérdida constante. No se presupone que los huecos de una criba formen una muestra independiente.

Se usan únicamente estas estimaciones externas, para $x$ real tendiendo a infinito y todos los primos ordinarios, sin restricciones de progresión ni de intervalo corto. El teorema de los números primos da $\pi(x)\sim x/\log x$. El teorema del producto de Mertens da $\prod_{p\le x}(1-1/p)\sim e^{-\gamma}/\log x$. El resto se demuestra abajo.

## 1. Separación de las decisiones adaptativas

Escribimos
$$
 r=\rho/4,\quad T=64/r,\quad C=16(1+T^2),\quad
 c=\sqrt{\rho/(1000C)},\quad u=c/\sqrt\ell .
$$
Para $n$ grande, reservamos $p>n/2$ para el remate. Llamaremos cortos a todos los primos $p>n/\ell^3$, incluidos los reservados. Los intermedios son $n/L<p\le n/\ell^3$ y tienen longitud máxima $k_p=\lceil n/p\rceil$ entre $\ell^3$ y $L+1$. Usaremos
$$
 \sum_{\rm cortos} k_p=O(Q\log\ell),\qquad
 \sum_{\rm intermedios} k_p\le 10 Q\ell .
$$
En efecto, para $n/L\le z\le n$ se tiene $\pi(z)\le 2z/L$ uniformemente para $n$ grande. Sumar $n/p$ por partes desde $z$ da a lo sumo $2Q(1+\log(n/z))$, y los redondeos cuestan como máximo $2Q$.

En cada muestra admisible elegimos de forma determinista una solución, por ejemplo la primera lexicográfica. Condicionamos al éxito y luego a un valor más probable del vector de clases para $n^a<p\le n/L$. Su número de valores es a lo sumo $\exp(2Q)$ por $\pi(n/L)\log n\le2Q$. Mientras quede un primo intermedio con una clase de probabilidad condicional mayor que $\exp(-Cu k_p)$, fijamos esa elección y condicionamos a ella. Al terminar el suceso $F$ tiene coste
$$
 D=-\log\Pr(F)\le \log 2+2Q+10Cu Q\ell.
$$
Para los intermedios que siguen libres las probabilidades finales $w_{p,R}$ de elegir la clase $R$ satisfacen
$$
 \sum_R w_{p,R}=1,\qquad w_{p,R}\le e^{-Cu k_p}. \tag{1}
$$
La lista de primos fijados se construye siguiendo una sola rama de probabilidades condicionales. No se cuenta el número de ramas ni se aplica una concentración para una elección fija a la elección aleatoria.

En las posiciones sin cubrir por las clases fijadas ponemos $d_x=\sum_p w_{p,R_p(x)}$, con suma sobre los intermedios libres y $R_p(x)$ la clase que contiene $x$. Sea $B$ el conjunto de estas posiciones con $d_x<r$, y $V$ las demás. Entonces $|V|\le10Q\ell/r$. Para la muestra original $S$,
$$
 \mathbb E(|S\cap B|\mid F)\le r|B|+\sum_{\rm cortos} k_p.
$$
En efecto, en $F$ cada punto solicitado de $B$ debe quedar cubierto por un intermedio libre o un corto. Por otro lado, $B$ ya es un conjunto determinista. La convexidad de la exponencial y la independencia en la ley sin condicionar dan
$$
 e^{-D-\mathbb E(|S\cap B|\mid F)}
 \le\mathbb E e^{-|S\cap B|}
 \le e^{-\rho(1-e^{-1})|B|}.
$$
En particular $|B|\le (4/\rho)(D+\sum_{\rm cortos} k_p)$. Para $x\in V$ anotamos $b_{p,x}=w_{p,R_p(x)}r/d_x$, de modo que $0\le b_{p,x}\le w_{p,R_p(x)}$ y $\sum_p b_{p,x}=r$.

## 2. Criba nueva y plan de rondas

Escogemos independientemente una clase uniforme para cada $n^{au}<q\le n^a$. Cada punto sobrevive con probabilidad
$$
 s=\prod_q(1-1/q)=(1+o(1))u .
$$
Por tanto el número esperado de supervivientes de $B$ es a lo sumo
$$
 (40Cc^2/\rho+o(1))Q=(0.04+o(1))Q. \tag{2}
$$
Mostraremos que se puede cubrir salvo $o(Q)$ en esperanza a los supervivientes de $V$ usando los intermedios libres.

Sea $J=\lceil2\log_2\ell\rceil$. Cada primo libre recibe independientemente una etiqueta $j=0,\ldots,J-1$ con probabilidad $\lambda_j=2^{-j/3}/8$ por etiqueta, o queda sin usar con la probabilidad restante. La suma es menor que uno por la serie geométrica. Estas etiquetas son independientes de la criba. Sea $U_0$ el conjunto de supervivientes de $V$. Construiremos $U_{j+1}\subseteq U_j$ borrando puntos cubiertos en la ronda $j$ y algunos puntos auxiliares que se pagarán aparte. Fijamos
$$
 s_j=s\,2^{-j},\qquad t_j=T2^{j/3}.
$$
Diremos que un error es despreciable si es $O_A(L^{-A})$ para cada constante fija $A>0$. Esta convención admite factores polinómicos en $L$. En particular $\exp(-\Omega(u\ell^3))$ es despreciable. Todas las cotas se entienden uniformes en la ronda.

La propiedad que mantendremos, **para cada vector fijo de etiquetas**, es
$$
 \Pr(A\subseteq U_j\mid\text{etiquetas})=(1+\text{error despreciable})s_j^{|A|}
 \qquad(A\subseteq V,\ |A|\le 2(L+1)). \tag{3}
$$
Es cierta al inicio. Si $A$ tiene $m$ puntos y ocupa $\nu_q$ residuos módulo $q$, la probabilidad es $\prod_q(1-\nu_q/q)$. El logaritmo del cociente respecto a $s^m$ es
$$
 O\left(\sum_q(m-\nu_q)/q+m^2\sum_q q^{-2}\right)
 =O\left(m^2(1+1/(au))n^{-au}\right).
$$
Cada coincidencia se carga a una pareja cuya diferencia positiva menor que $n$ admite a lo sumo $1/(au)$ factores primos distintos mayores que $n^{au}$. La suma de cuadrados inversos se acota por la de todos los enteros mayores que ese límite. La cota es despreciable incluso con el corte móvil.

## 3. Regla de una ronda y conservación de (3)

En la ronda $j$ solo intervienen sus primos etiquetados. Para cada clase $R$ de uno de ellos calculamos
$$
 Z_{p,R}=\prod_{y\in R\cap V}\frac{1+t_j\,1_{y\in U_j}}{1+t_j s_j},
 \qquad M_p=e^{Cu k_p/2},\qquad Z'_{p,R}=\min(Z_{p,R},M_p).
$$
Usamos como probabilidades preliminares $w_{p,R}Z'_{p,R}$, dividiéndolas por el máximo entre uno y su suma para cada primo. Escribamos $P_{p,R}$ para el resultado. Cada primo elige independientemente a lo sumo una clase con estas probabilidades, con abstención para el resto. Toda probabilidad individual es a lo sumo
$$
 \Delta=e^{-Cu\ell^3/2}
$$
por (1). Para $x\in U_j$ queremos contabilizar un acierto del primo $p$ con probabilidad inicial $P_{p,R_p(x)} b_{p,x}/w_{p,R_p(x)}$, con cociente cero para peso cero. Si la suma $D_x'$ de estas probabilidades excede $h=\log 2$, las reducimos proporcionalmente hasta suma $h$. Las probabilidades finales $v_{p,x}$ se realizan aceptando el acierto con la proporción adecuada al elegir la clase, con monedas independientes. Borramos los aciertos aceptados. Ignorar algunos aciertos solo aumenta el trabajo pendiente.

La probabilidad de escapar de estos borrados es $g_x=\prod_p(1-v_{p,x})$, condicional al estado y etiquetas. Si $g_x>1/2$, borramos además con moneda independiente de probabilidad $1-1/(2g_x)$, incluso si hay acierto, y contamos como coste auxiliar solo el borrado sin acierto. Su probabilidad es
$$
 (g_x-1/2)_+\le (h-D_x')_+ \tag{4}
$$
por $g_x\le e^{-\min(h,D_x')}$ y la derivada de $e^{-t}$ en $t\ge0$. La probabilidad final de supervivencia es $\min(g_x,1/2)=1/2+O(\Delta)$, pues $\log g_x\ge-\sum_p v_{p,x}-2\Delta\sum_p v_{p,x}$.

Para $A\subseteq U_j$ como en (3), comparamos la probabilidad conjunta condicional con el producto de las marginales. Para un primo la diferencia entre escapar conjuntamente y el producto es en valor absoluto a lo sumo
$$
 \sum_{\{x,y\}\subseteq A}
 \big(\Pr(\text{aciertos aceptados en ambos por }p)+v_{p,x}v_{p,y}\big)
$$
por las dos primeras desigualdades de inclusión-exclusión. Para cada pareja la suma sobre $p$ del primer término es a lo sumo $\Delta$, pues dos primos mayores que $n/L$ no pueden dividir la misma diferencia no nula menor que $n$. El segundo suma a lo sumo $\Delta h$. Los factores por primo son al menos $1-|A|\Delta\ge1/2$ en ambas leyes. Al pasar a logaritmos la discrepancia se multiplica a lo sumo por dos, y las monedas auxiliares se cancelan. Por tanto el factor de supervivencia conjunta en cada ronda es $2^{-|A|}\exp(O((|A|+1)^2\Delta))$, uniforme en el estado que contiene $A$. Al iterar se suman los errores logarítmicos de las $J$ rondas al inicial, lo que prueba (3) sin hipótesis sobre el coste auxiliar.

## 4. Coste de las correcciones

En toda esta sección se fijan primero las etiquetas. Para cualquier polinomio con coeficientes no negativos en las indicadoras de $U_j$ que involucre a lo sumo $2(L+1)$ posiciones, su esperanza es la del modelo independiente de densidad $s_j$ con error relativo despreciable. Basta expandir, usar $I^m=I$ para $m\ge1$ y aplicar (3) término a término. También vale condicionando a $x\in U_j$ si el total de posiciones, incluida $x$, está dentro del límite, por división en (3). Los productos de dos factores $Z$ se tratan así antes de truncarlos.

En el modelo independiente la media de $Z_{p,R}$ es uno y su segundo momento es
$$
 \left(1+\frac{t_j^2s_j(1-s_j)}{(1+t_j s_j)^2}\right)^{|R\cap V|}
 \le e^{2T^2 u k_p},
$$
porque $s\le2u$. Condicionando a la supervivencia de un punto de la clase, la media es $H_j=(1+t_j)/(1+t_j s_j)$ y el segundo momento queda acotado por $H_j^2 e^{2T^2u k_p}$. Aquí $H_j=O_\rho(\ell)$ y $H_j\ge t_j/2$ para $n$ suficientemente grande, pues $t_js_j\le 2Tu=o(1)$. Para dos clases disjuntas las medias se multiplican en el modelo independiente. Lo mismo vale para dos clases que comparten solo $x$ bajo la condición de que $x$ sobreviva.

**Por primo.** La suma $W_p=\sum_R w_{p,R}Z_{p,R}$ tiene esperanza uno con error despreciable y varianza despreciable. En el segundo momento los términos cruzados usan disjunción y (3), y la diagonal está acotada por
$$
 2\sum_R w_{p,R}^2 e^{2T^2u k_p}\le 2e^{-(C-2T^2)u k_p}.
$$
Así, por Cauchy–Schwarz y $(z-M)_+\le z^2/M$ para $z\ge0$, el peso medio perdido por truncamiento y normalización es despreciable,
$$
 \mathbb E\sum_R(w_{p,R}Z_{p,R}-P_{p,R})
 \le 2e^{-(C/2-2T^2)u k_p}+\mathbb E|W_p-1| .
$$
En cada realización esta pérdida afecta la suma de las cargas sobre los puntos vivos en a lo sumo $k_p$ veces el peso perdido, porque $b_{p,x}/w_{p,R_p(x)}\le1$. Sumando sobre todos los primos y rondas, el coste esperado es $o(Q)$.

**Por punto.** Antes del truncamiento y la normalización, la carga para $x\in U_j$ es
$$
 Y_x=\sum_{p:\ {\rm etiqueta}\ j} b_{p,x} Z_{p,R_p(x)},\qquad
 A_{j,x}=\sum_{p:\ {\rm etiqueta}\ j} b_{p,x}.
$$
Bajo la condición $x\in U_j$, su esperanza difiere de $H_j A_{j,x}$ en error absoluto despreciable, y su varianza es despreciable. En efecto, dos clases de primos distintos por $x$ solo se cortan en $x$. Por ello los términos cruzados dan $H_j^2$ con error relativo despreciable antes de multiplicar por los pesos. La suma diagonal está acotada por
$$
 2 H_j^2\sum_p b_{p,x}^2 e^{2T^2u k_p}
 \le 2 H_j^2 r e^{-(C-2T^2)u\ell^3}.
$$
Al promediar ahora en las etiquetas iniciales, $\mathbb E A_{j,x}=\lambda_j r$ y $\operatorname{Var} A_{j,x}\le r e^{-Cu\ell^3}$ por independencia. Como $H_j\lambda_j r\ge Tr/16=4$, resulta
$$
 \mathbb E\big[1_{x\in U_j}(h-Y_x)_+\big]
 \le \mathbb E[1_{x\in U_j}|Y_x-H_j A_{j,x}|]
       +H_j\mathbb E|A_{j,x}-\lambda_j r|
$$
despreciable por Cauchy–Schwarz. No hace falta independencia entre la etiqueta de un primo y el estado actual. La primera esperanza usa la cota condicional uniforme y la segunda ha descartado la indicadora.

Por (4), $(h-D_x')_+\le(h-Y_x)_++Y_x-D_x'$ y la estimación por primo, todos los borrados auxiliares sin acierto suman $o(Q)$ en esperanza. En efecto, aun multiplicar un error despreciable por $nJ(L+1)$ da $o(Q)$. Además $\mathbb E|U_J|\le(1+o(1))s2^{-J}|V|=o(Q)$ por (3).

## 5. Remate y alcance

Por (2) y el coste anterior hay una realización con menos de $Q/3$ puntos pendientes, contando todos los borrados auxiliares sin acierto. Los primos mayores que $n/2$ son $(1/2+o(1))Q$ y están intactos. Se asigna un primo diferente a cada punto pendiente y se completan arbitrariamente las elecciones omitidas. En particular la salida es entera.

El equilibrio que limita esta prueba está en (1) y (2). Para dispersar las elecciones se permite un coste de información de orden $uQ\ell$. La criba nueva multiplica por otro factor $u$ el tamaño del conjunto excepcional. Con $u$ fijo la cota resultante de orden $u^2Q\ell$ no cabe en la reserva. No hay una cota inferior que descarte otra estrategia. La prueba tampoco da la existencia de las muestras admisibles de la hipótesis, ni decide el problema original.

## 6. Dos variantes y el obstáculo para el exponente fijo

**Éxito menos frecuente.** En el resultado principal se puede sustituir $1/2$ por $\exp(-Q\sqrt\ell)$. En la cota de $D$ se sustituye $\log 2$ por $Q\sqrt\ell$, lo que añade $4c/\rho$ al coeficiente de (2). Sigue siendo menor que $1/3$ en total, pues $C\ge16(256/\rho)^2$.

**Criterio suficiente de dispersión para exponente fijo.** Supongamos que en un suceso de muestras admisibles de probabilidad al menos $\exp(-KQ)$, para una constante fija $K>0$, se dispone de las siguientes elecciones. Se fijan unas clases comunes a todo el suceso, incluyendo todos los primos de $(n^a,n/L]$ y quizá algunos de $(n/L,n/2]$. Para cada muestra se completa la cobertura con los primos restantes hasta $n$, incluidos los superiores a $n/2$. Se admite aleatoriedad auxiliar en las soluciones, con la ley marginal original de las muestras antes de condicionar. Para todos los primos libres de $(n/L,n/2]$ se pide
$$
 \max_R w_{p,R}\le \exp(-\eta k_p-\ell^2)
$$
con $\eta>0$ fijo y probabilidades condicionadas al suceso anterior. No hay exigencia sobre las clases de los primos mayores que $n/2$. Entonces hay cobertura completa con exponente fijo $au_0$ para
$$
 u_0=\min\{1/(4T),\ \eta/C,\ \rho/(100(K+3))\}.
$$

En efecto, se aplica el argumento con todos los libres hasta $n/2$ como intermedios, reservando solo los superiores a $n/2$. Así $D\le KQ$, la capacidad omitida es a lo sumo $2Q$ para $n$ grande, y $|V|=O_\rho(Q\ell)$ por la misma suma parcial. La esperanza en (2) es a lo sumo $(4u_0(K+2)/\rho+o(1))Q$. Se usa $u=u_0$ desde el §2, de modo que $t_js_j\le 2Tu_0\le 1/2$. En §3 se sustituye $M_p$ por $\exp((Cu_0 k_p+\ell^2)/2)$ y $\Delta$ por $\exp(-\ell^2/2)$. En §4 todas las diagonales y la varianza de las etiquetas ganan $\exp(-\ell^2)$ antes de tomar máximos en $p$, y la pérdida por truncamiento gana $\exp(-\ell^2/2)$. Esto da errores despreciables incluso para las filas más cortas. El remate sigue siendo válido. La hipótesis de dispersión de esta variante queda sin demostrar desde la mera probabilidad de éxito.

## 7. Control local

El programa verificar.py comprueba por enumeración exacta los pasos finitos que se detallan en su cabecera. La ejecución normal debe terminar con CONTROL_OK y código 0. Con --self-test se exige deliberadamente independencia exacta de dos supervivencias en una criba y se espera VIOLATION: con código 10. Los ejemplos no certifican el paso asintótico, la revisión entre familias ni una declaración en Lean.

Ejecución del autor con el límite de diez segundos y 2 GB. El control normal agotó 2187 consultas de ronda y terminó con código 0. El control negativo devolvió código 10 al comparar la probabilidad conjunta $1/5$ con $64/225$ en la pareja $\{1,2\}$. La comprobación de integridad del recibo gate0_receipt.json pasó sin advertencias.
