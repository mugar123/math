# D · Dos saltos con el mismo primo alto y la elección del tercero

**B-383, quinta sesión.** D, Codex. Base 2b01329c7f35657ca8dfefb637ff585ea6e7baf6, versiones iniciales 179/16/376. Reserva compartida 1b1542245f5d6f8db1987da85793dd2dec110593. Prueba escrita con [tres pasos finitos en Lean](lean.md). Parto del [criterio (D4)](../../compatibilidad_listas/d/informe.md), de [B-382 C](../../paso_exacto/c/informe.md) y de [B-382 D, (D7)](../../paso_exacto/d/informe.md).

**Resultado.** En una clase de $r$, desde cualquier origen y aun con el primer primo $p$ fijado, dos saltos por primos distintos de $P$ dispersan la masa en al menos el orden de $n^{.267}$ posiciones si sobrevive una fracción fija. Tras esos dos saltos, una tercera elección de primo que solo recibe un mensaje corto y no se concentra demasiado conduce a una posición casi uniforme en toda la fila. El error en norma uno es $O(L\sqrt{B}\,n^{-.01575}\log n)$, con $B$ mensajes y factor $L$ respecto al peso recíproco. El control es uniforme en los mensajes, el punto inicial, $p$ y $r$.

Bajo fallo de la cota positiva de (D4), para casi todas las visitas la elección auténtica del tercer primo da una distribución casi totalmente separada de esa posición uniforme. En casi todo origen se puede exigir esto simultáneamente para casi todos sus $p$ manteniendo el mismo $r$. El control permite escoger $r$ según el origen. Falta excluir la dependencia de la elección auténtica con el sitio de llegada.

## 1. La fila y la ley de dos saltos

En $n=5^j\to\infty$ sean $P,T,S$ las familias de primos de $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$ y $(n^{.4975},2n^{.4975}]$. Sea $a=\sum_P1/p\to\log(369/368)>0$, $b=\sum_T1/q=O(1)$. Fijamos una clase por primo de $P$, un $r\in S$ y cualquier clase suya en $[1,n]$. Sus sitios son $x_i=x_*+ir$ para $i\in I=\{0,\ldots,N-1\}$, donde $1\le x_*\le r$ y $N\asymp n^{.5025}$. Sean $Q=n^{.369}$ y $H=\lfloor N/Q\rfloor\gg n^{.1335}$.

Sea $I_p$ el conjunto de índices cuyos sitios aciertan la clase elegida de $p$. Es una clase módulo $p$ en $I$ porque $r$ es invertible módulo $p$. Escribo $P_i=\{p:i\in I_p\}$ y $d_i=|P_i|$. Toda columna módulo $p$, elegida o no, tiene al menos $H$ posiciones y longitud $N/p+O(1)$. Dos columnas de primos diferentes comparten a lo sumo un índice, pues $pp'>N$.

Fijamos $i_0$ y $p_0\in P_{i_0}$. Sorteamos $y$ uniformemente en $I_{p_0}$. En $y$ escogemos $p_1\in P_y\setminus\{p_0\}$, permitiendo cualquier ley e incluso descartar parte o toda la masa antes de sortear el destino. Si el conjunto es vacío se descarta la masa. El segundo destino $z$ se elige uniformemente en $I_{p_1}$. Los dos saltos se hacen con el mismo $r$ y se admiten saltos nulos. Sea $\eta(z)$ la masa resultante sin renormalizar, de total $\rho\le1$.

## 2. Coincidencias

Sean $f_y$ las masas del segundo destino condicionadas al primer índice $y$. Con las normas de conteo,
$$
 \sum_z f_y(z)^2\le 1/H,\qquad
 \sum_z f_y(z) f_{y'}(z)\le 1/H^2\quad(y\ne y').
$$
La primera desigualdad usa $f_y(z)\le1/H$. Para la segunda, ningún $p_1$ admisible en $y$ lo es en $y'$ porque ya comparten $p_0$. Cada par de columnas distintas del segundo salto tiene como máximo un índice común, de peso producto a lo sumo $H^{-2}$. Se promedia en las decisiones de ambas ramas. Con $M=|I_{p_0}|\ge H$ resulta
$$
 \|\eta\|_2^2\le \frac{M/H+M(M-1)/H^2}{M^2}\le\frac{2}{H^2}.
 \tag{D11}
$$
La misma cota vale al promediar en cualquier elección inicial de $p_0$ en el mismo sitio. Por Cauchy, un conjunto de masa $c$ contiene al menos $c^2H^2/2$ índices. La exclusión de $p_0$ importa. Si se permite volver a elegirlo siempre, se obtiene la ley uniforme en una única columna, con cuadrado de norma $1/M$.

## 3. Una tercera elección con información limitada

Sea $U$ la ley uniforme en $I$. Para $p\in P$ sea $A_p$ la transición que, dado $z$, devuelve un índice uniforme **en su clase módulo $p$**, aunque esa clase no sea $I_p$. Esta última salvedad distingue el ensayo de la elección auténtica. Se permite que, después de ver todo el recorrido hasta $z$, un mecanismo produzca uno de $B$ mensajes. Puede ser aleatorio. Escribamos $\eta_c(z)$ para la masa conjunta de $z$ y el mensaje $c$, así que $\sum_c\eta_c=\eta$. Para cada mensaje se fija una ley de primos $\lambda_c$ con
$$
 0\le \lambda_c(p)\le L/(ap),\qquad \sum_p\lambda_c(p)=1 .
$$
Se puede diseñar el mecanismo conociendo todos los datos, incluido el origen, $r$ y $p_0$. Solo la elección del nuevo primo ha de depender del recorrido adicional a través del mensaje. La salida tiene masa
$$
 \nu=\sum_c \sum_p \lambda_c(p) A_p\eta_c .
$$
Afirmo que, uniformemente en todas las opciones,
$$
 \|\nu-\rho U\|_1\ll \frac QN+
       \frac{L\sqrt B\,Q\log n}{\sqrt N\,H}
   \ll L\sqrt B\,n^{-.01575}\log n.                                  \tag{D12}
$$
En particular se admite $B=\lfloor n^{.03}\rfloor$ con $L$ fijo. También se admite $B=1$ con $L\le n^{.015}$.

Para cada $p$ la sustitución de $A_p(j,z)$ por $(p/N)1_{p\mid j-z}$ pierde a lo sumo $p/N$ en norma uno por columna. Pagamos $Q/N$ en total. Restando la media, el operador restante para cada mensaje es la convolución restringida a $I$ con
$$
 K_c(t)=\frac1N 1_{|t|<N} \sum_{p\in P}\lambda_c(p)p\left(1_{p\mid t}-1/p\right).
$$
La estimación de Fourier necesaria es
$$
 \sup_{\theta\in\mathbb R}
 \sum_{p\in P}\left|\sum_{|t|<N}(1_{p\mid t}-1/p)e^{2\pi i t\theta}\right|
 \ll Q\log n.                                                         \tag{D13}
$$
Detallo la versión con valores absolutos de (D7) de B-382. Por el principio del palomar hay $c'/\ell$ reducida con $1\le\ell\le D=\lceil2Q\rceil$ y $|\theta-c'/\ell|\le1/(\ell D)$. Si $\ell>1$, para $\ell\nmid p$ la distancia de $p\theta$ a los enteros es al menos la mitad de la de $pc'/\ell$. La progresión geométrica cuesta a lo sumo el recíproco de esta última distancia. Sumando incluso sobre los enteros positivos hasta $Q$ que no son múltiplos de $\ell$ se paga $O((Q/\ell+1)\ell\log(2\ell))$ por permutación de los residuos. Hay a lo sumo un primo con $\ell\mid p$ y cuesta $O(N/n^{.368}+1)=O(Q)$. Los términos de las medias juntos cuestan $O(a\ell)$.

Si $\ell=1$, escribimos $\alpha=\theta-c'$, $|\alpha|\le1/D$. Comparamos la suma de la clase cero con la de cada clase módulo $p$ en el mismo intervalo. La diferencia de longitud cuesta a lo sumo un término. A igual longitud, los primeros índices distan menos de $p$, lo que cuesta a lo sumo $2\pi p|\alpha|$ por el cambio de fase inicial, multiplicado por una suma geométrica de módulo $\le1/(2p|\alpha|)$ cuando $\alpha\ne0$. El coste es $O(1)$ por primo tras promediar en las clases, también en cero. Esto da (D13).

Por tanto $\|\widehat K_c\|_\infty\ll LQ\log n/N$. Extendiendo por cero, Plancherel en los enteros y Cauchy en la salida de longitud $N$ dan
$$
 \|\nu-\rho U\|_1
 \le Q/N + \sqrt N\sum_c \|\widehat K_c\|_\infty\|\eta_c\|_2 .
$$
Como $\sum_c\|\eta_c\|_2^2\le\|\eta\|_2^2$, se concluye por (D11) y Cauchy en los mensajes. El margen es $.5025/2+.1335-.369=.01575$. Usando solo la dispersión de una columna de longitud comparable con $H$, el mismo cálculo no da ahorro.

## 4. Qué obliga a hacer una excepción

Supongamos $\mathcal D_n(P)\to0$ en una sucesión. Tomamos por cada $r$ una clase minimizadora. Llamamos $s(x)$ al grado de esas clases y $d(x)$ al de $P$. Sean $L_q$ las listas de (D4), $m(x)=\sum_{q\in T:L_q\ne\varnothing}1_{x\bmod q\in L_q}/|L_q|$ y $\sigma=\sum_S1/r$. Para la ley uniforme de visitas $(x,r,p_0)$ con ambas clases acertadas,
$$
 V=\sum_x d(x)s(x)\sim na\sigma,\qquad
 \mathbf E_{\rm visitas}(1+m(x))^{-1}=o(1).
$$
Esto usa solo el segundo sumando de (D4) y el resto chino. Como $\sum_x s(x)m(x)\le n\sigma b+\#S\,\#T=O(n\sigma)$ se deduce también $d\to\infty$ en probabilidad de visitas. Para $d\le A$ y $m>R$ la masa es a lo sumo $A\sum sm/(RV)$ y para $m\le R$ se usa la última esperanza, tomando primero $n\to\infty$ y luego $R\to\infty$. Hay pues $K=K_n\to\infty$ tal que $d,m\ge K$ con probabilidad $1-o(1)$.

En el recorrido auténtico, dado $r$ y el primo incidente, resorteamos el sitio en su columna. Dado el nuevo sitio y $r$, resorteamos el primo uniformemente entre los incidentes. Ambas operaciones preservan la ley de visitas porque usan exactamente sus leyes condicionales. Al segundo salto descartamos si el primo coincide con el anterior. Esta pérdida es $\mathbf E_{\rm visitas}(1/d)=o(1)$. Al tercer salto se puede descartar de nuevo la repetición inmediata con el mismo coste. Se llega por tanto con masa $1-o(1)$ al conjunto
$$
 F_r=\{i\in I:d_i\ge K,\ m(x_i)\ge K\},
 \qquad |F_r|/N\le (a+\#P/N)/K=o(1).
$$
El tamaño es uniforme por recuento en la fila. Si se retiran los saltos nulos se paga a lo sumo $3/H$.

Por Markov, para casi todo $(x,r)$ en la marginal de las visitas, una proporción $1-o(1)$ de sus $p_0$ conserva probabilidad $1-o(1)$ de llegar a $F_r$ tanto tras dos como tras tres saltos, con el mismo $r$. En el segundo destino esto exige al menos $\gg H^2$ sitios por (D11). Las marcas de esos sitios requieren $\gg K H^2 n^{-.0125}\gg K n^{.2545}$ primos distintos de $T$ por cada origen y primo inicial buenos. Cada uno aporta en toda la fila a lo sumo $N/q+1\ll n^{.0125}$ por la normalización de su lista.

En cambio, para cada origen y primer primo, si cambiamos solo la tercera elección por cualquier procedimiento del §3 con $L\sqrt B\log n=o(n^{.01575})$, la masa final en $F_r$ es $o(1)$ uniformemente, incluso si se escoge el procedimiento después de conocer la fila completa. Esto es una separación de las leyes finales por un conjunto explícito. No es una cota sobre la entropía de una variable sin la restricción de concentración del §3.

## 5. Qué queda pendiente

Retener siempre el primo incidente anterior al tercer salto mantendría la ley de visitas antes de los descartes. Así una elección muy concentrada puede conservar la masa alta. El tercer primo auténtico puede además consultar todas las incidencias del punto de llegada, algo que no se justifica reemplazar por un mensaje corto y una ley acotada. Para probar (D4) haría falta controlar ese caso. La posición que se obtiene sorteando un primo ajeno puede caer en otra clase de ese primo. No se aplica (D12) a la elección auténtica.

El [control racional](control.py) comprueba intersecciones, la dispersión de dos saltos, la suma sobre mensajes y el núcleo con redondeo en un ejemplo reducido. Cambiar el segundo primo por el primero debe provocar un fallo, también con Python optimizado. El [bloque de Lean](lean.md) cubre el argumento de sumación de las coincidencias y el de los mensajes, sin automatizar Fourier ni la aritmética. Como antecedentes de recorridos se consultaron parcialmente [B-258](../../paseo_doble/informe.md) y [B-304](../../cuatro_saltos/informe.md). Aquí se mantiene un único primo alto y la estimación de (D12) es por origen y en toda la fila.
