# B-324 · El descuento por fila en franjas completas

Codex, producción matemática `descuento_general`, lote 209 del 27 de diciembre de 2026 UTC. Base de reserva `70a3e6216c8b665d8028212172b59d458c6e6dce`, copia `e60936d631136672300f2f85dce23893a72f1102`, rama `r20/descuento_general`, versiones 126/14/260. Prueba escrita de autor. Pendientes el dictamen independiente y la decisión sobre el estado.

**Resultado.** Pruebo una minoración de **densidad positiva**, uniforme sobre todas las escalas a la vez, si se puede dar cuenta de una parte de masa recíproca fija de las elecciones con los intervalos, centros racionales y congruencias de §2. Se permiten elecciones distintas en cada primo, orden libre, solapamientos, un reparto fraccionario y la elección de las listas al final. No se presupone que un centro explique una proporción fija de los primos. En $(M^{0{,}584},M^{0{,}590}]$ se puede cambiar de lista en cada bloque de $M^{0{,}417}$ enteros, o usar una lista independiente por cada resto invertible de un mismo módulo de hasta $M^{0{,}167}$. En esta última prueba el módulo puede ser compuesto. Los tamaños de lista pueden variar con el presupuesto de (5). Los ahorros de la criba se conservan incluso si las diferencias de centros acumulan muchos factores pequeños.

En §§7–8 quito la restricción de altura en las **pendientes**. Una opción puede ser $\lfloor c+\theta p\rfloor\bmod p$ con $c,\theta$ reales, más un error entero acotado que puede cambiar en cada primo. En §8 se permiten parámetros diferentes por bloques y restos, con $|c|=O(M)$ y sin hipótesis de aproximación sobre $\theta$. La extensión de §8.4 alcanza toda franja fija $1/2<a<b<1$. El caso de parámetros independientes en cada primo sigue fuera de la prueba.

Para las elecciones **sin ninguna restricción** demuestro otra propiedad en §6. Un solo primo fijado, con una sola fila fijada, fuerza la expansión de sumas desde cualquier colección suficientemente grande de filas que la cortan. Se conserva la fracción de términos elegidos en promedio aunque la colección sea una parte de tamaño relativo decreciente como potencia. Se demuestra con los mismos cuantificadores que la versión con un representante por bloque, inspirada en B-260, falla aquí incluso con bloques logarítmicos. El contraste usa primos reales y progresiones completas en el intervalo.

**Límite.** Ninguno de los argumentos excluye todas las uniones de tamaño $o(M)$. En §5 doy una elección en la que todo el presupuesto de (5) explica masa decreciente. También doy un fallo de la estimación de parejas si se cobra solo por los primos que usaron efectivamente cada centro. La cota general del #688 sigue en $1/e$.

**Ensayo y parada.** La hipótesis inicial fue que se podía forzar densidad positiva en una franja inmediatamente por encima de $1/(e-1)$, usando otras posiciones de las mismas progresiones y las intersecciones de dos filas. Intenté refutarla con centros comunes, con centros dependientes del primo y con selecciones que destruyen la expansión por sumas. El criterio era encontrar el margen fijo, eliminar una hipótesis crucial o aislar un impedimento nuevo. El primer avance fue separar en la cuenta de parejas el tamaño de la lista del número de veces que cambia en el orden de los primos. El segundo fue evitar por completo el promedio en la fila de partida para las sumas. No uso una cota con pérdida de potencia para deducir una densidad fija.

## 1. Qué bastaría para los certificados

Pongo $a_*=1/(e-1)$. Para $a_*<a<b<1$ fijos defino
$$
 \mathcal P_M=\{q\text{ primo}: M^a<q\le M^b\},\qquad
 X_q=\{x\in I:x\equiv z_q\bmod q\},\quad I=[1,M]\cap\mathbb Z,
 \qquad
 f_{a,b}(M)=\min_{(z_q)}\frac{|\bigcup_{\mathcal P_M} X_q|}{M}.
$$
Se toma una clase por primo. Cambiar la inclusión de un extremo cuesta a lo sumo $M^{-a}+1/M$ en densidad. La suma de los tamaños de las clases dividida por $M$ vale $\log(b/a)+o(1)$ uniformemente por (1).

Para fijar la entrada sobre primos, si $j$ es entero positivo, el producto de los primos de $(j,2j]$ divide $\binom{2j}j\le4^j$. Sumando en potencias de dos da $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ se obtiene $\pi(x)\ll x/\log x$. En la cuenta de factores de $\lfloor x\rfloor!$ se pueden quitar los suelos de $\lfloor x/p\rfloor$ con coste $O(x)$, y las potencias de orden mayor aportan $O(x)$ por convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$. Comparando la suma de logaritmos con la integral y sumando por partes se sigue
$$
 \sum_{p\le x}\frac{\log p}{p}=\log x+O(1),\qquad
 \sum_{n^u<p\le n^v}\frac1p=\log(v/u)+O_u(1/\log n)
 \quad(0<u<v\le1\text{ fijos}).                                      \tag{1}
$$

En el intervalo original $[1,n]$ ordeno los primos disponibles como quiera y asigno cada sitio ocupado al primero que lo cubre. Si $D(x)$ es el grado total y $W=\sum(D(x)-1)_+$, entonces $W$ es la suma de los sitios descontados **una vez en cada fila posterior**, aunque en esa fila los alcancen varios anteriores. En el primo $p$, con primer sitio $r_p\in[1,p]$ y longitud $M_p=1+\lfloor(n-r_p)/p\rfloor=n/p+O(1)$, el sitio de índice $i$ es $r_p+(i-1)p$. Un anterior $q$ con clase $a_q$ quita todos los índices de
$$
 i\equiv 1+(a_q-r_p)p^{-1}\pmod q .
$$
Es exactamente el descuento de [B-308 §3](../testigos_once/informe.md) con peso uno y cualquier orden.

Elijo $1/e<c<d<a/(1+a)$, posible por $a>a_*$. Se puede ordenar en sentido decreciente. También sirve poner al final los anclajes $n^c<p\le n^d$. Para $n$ grande, $M_p^a>n^d$ uniformemente por $(1-d)a>d$. Así todos los $q$ de $\mathcal P_{M_p}$ preceden a $p$ y están disponibles en todo corte fijo $t<1/e$, e incluso si $t\to1/e$. La banda de índices se forma con **la longitud que realmente tiene la fila**. Escribo $U_p$ para la unión que quitan esos $q$. Se tiene
$$
 \frac Wn\ge \sum_{n^c<p\le n^d}\frac{M_p}{n}\frac{|U_p|}{M_p}
 \ge \sum_{n^c<p\le n^d}\frac{f_{a,b}(M_p)}p-O(n^{d-1}).              \tag{2}
$$
La segunda desigualdad relaja la compatibilidad de las clases entre filas. El orden numérico creciente de los primos no aseguraría la inclusión que acabamos de usar.

En particular $\liminf_{M\to\infty}f_{a,b}(M)\ge\delta>0$ en **una** franja da $W/n\ge\omega-o(1)$ con $\omega=\delta\log(d/c)$. La capacidad total en $n^t<p\le n$ es $(-\log t+o(1))n$ por (1) y el error $\le\pi(n)$ de los extremos. Para $\exp(-1-\omega)<t<1/e$ se tendrían huecos de proporción positiva. Por extensión a todo corte mayor y paso al supremo estricto,
$$
 \limsup_n \varepsilon_n\le \exp(-1-\omega)<1/e.                     \tag{3}
$$
La misma deducción sirve con cualquier minoración uniforme $W/n\ge\omega-o(1)$ en los cortes indicados. En particular, si se excluyese toda sucesión de casi coberturas con $t\to1/e$ y $o(n)$ huecos se obtendría alguna mejora estricta. En efecto, una sucesión de supremos tendiendo a $1/e$ permitiría, por la definición de supremo, tomar cortes que admiten cobertura y tienden a ese número. La cota superior $1/e$ ya se deduce de la capacidad.

### 1.1. Escalas y recíprocos lógicos

* Si para cada franja el límite inferior del mínimo fuese cero, habría una **misma** sucesión de tamaños y elecciones con unión de densidad decreciente en **toda** franja fija. Basta tomar franjas anidadas que agoten $(a_*,1)$ y en la $j$-ésima elegir $M_j>M_{j-1}$ y unión de densidad $<1/j$. Se completan las clases que falten. Recíprocamente tal sucesión anula todos los límites inferiores.
* Si hubiera casi coberturas como arriba, la capacidad daría $W=o(n)$. Para cada franja y cada par $c,d$ admisible, (2) obliga a $|U_p|/M_p\to0$ salvo masa recíproca $o(1)$ de anclajes, en el sentido de convergencia en probabilidad. El argumento diagonal anterior se puede hacer con filas reales, haciendo $c,d\to1/e$ y eligiendo $n$ suficientemente grande en cada paso para el ancho de la banda de anclajes. El sentido inverso hacia las coberturas no se ha probado.
* Ni siquiera hace falta controlar todos los tamaños para usar (3). Si para todo $M$ grande se tiene algún entero $m\in[M^\sigma,M]$ con $f_{a,b}(m)\ge\delta$, donde $0<\sigma\le1$ y $\sigma a>a_*$, entonces $f_{\sigma a,b}(M)\ge\delta/2$. En efecto, en cada bloque completo de longitud $m$ se trasladan las clases de los primos de $(m^a,m^b]$, incluidos en la franja grande. Los $\lfloor M/m\rfloor$ bloques cubren al menos $M/2$ sitios. Esto también precisa qué se hereda de una sucesión de ejemplos pequeños por restricción a subintervalos.

## 2. Una minoración fija para listas elegidas al final

Formulo el resultado en el intervalo de índices. Para la criba de §§2–5 basta $1/2<a<b<1$, además de (4). Para aplicarla en (2) mantengo $a>a_*$. Fijo $\eta,\gamma,\lambda,\xi\ge0$, $\kappa>0$ y $B_0\ge1$ constantes, con
$$
 \boxed{\quad
   \max(2\xi,\eta+\xi)+\gamma+\lambda<2a-1,\qquad
   2(\eta+b-a+\lambda)+\kappa<1-b .
 \quad}                                                               \tag{4}
$$
Cada entrada $j$ de una lista finita tiene los siguientes datos.

* Un intervalo real $I_j\subset[P_j,2P_j]$, con $M^a/2\le P_j\le M^b$, y $\rho_j=\max(|I_j|, M^{a-\eta})/P_j$. Aquí $|I_j|$ es longitud real. Se permiten extremos abiertos o cerrados y también intervalos de longitud cero.
* Una clase invertible $u_j\bmod r_j$ con $r_j\ge1$ entero. Se admite $r_j=1$.
* Un centro racional $c_j$ con $|c_j|\le B_0 M^{1+\xi}$ y denominador positivo $T_j$ en forma reducida. Para cada pareja $i,j$, incluida la diagonal, exijo
$$
 G=[T_i,T_j]\le M^\gamma,\qquad L=[G,r_i,r_j]\le M^\lambda ,
$$
donde los corchetes son mínimos comunes múltiplos.
* Un peso real $w_j\ge0$. Defino el coste de la lista por
$$
 \mathcal C=\sum_j\frac{w_j\rho_j}{\varphi(r_j)}
 \le C_0\log M                                                         \tag{5}
$$
con $C_0$ fijo y $\varphi$ la función de Euler, $\varphi(1)=1$.

Una entrada explica al primo $q$ si $q\in\mathcal P_M\cap I_j$, $q\equiv u_j\bmod r_j$ y la clase elegida $z_q$ coincide con $c_j\bmod q$. Se reduce el centro multiplicando por el inverso de su denominador. Los denominadores y módulos son menores que los primos de la franja por (4). Escribo
$$
 m_q=\sum_{j\text{ explica }q} w_j,\qquad
 \ell_q=\min(1,m_q),\qquad s=\sum_{q\in\mathcal P_M}\ell_q/q .
$$

**Teorema.** Si $s\ge s_0>0$ entonces $|\bigcup X_q|\gg M$ uniformemente. Más precisamente, para $U=\bigcup X_q$,
$$
 \left(s-O(M^{-\kappa}+M^{b-1})\right)_+^2
 \le \frac{|U|}{M}
    \left(s+O(M^{b-1})+C_1(\mathcal C/\log M)^2\right).                 \tag{6}
$$
Las constantes de (6) dependen solo de $a,b,B_0$ y los parámetros de (4). Al deducir la minoración de $|U|$ se permite depender también de $s_0,C_0$. La lista puede depender de todas las clases. Basta una familia de explicaciones de masa fija para una parte de los primos. Las clases restantes quedan libres.

### 2.1. Tamaños y aplicación

Por ejemplo, con $(a,b)=(0{,}584,0{,}590)$ y $\kappa=0{,}010$, los siguientes parámetros satisfacen (4). Las dos últimas columnas son las holguras de sus desigualdades. Todas las entradas de la tabla son milésimas.

| $\eta$ | $\gamma$ | $\lambda$ | $\xi$ | primera | segunda |
|---:|---:|---:|---:|---:|---:|
|167|0|0|0|1|54|
|0|0|167|0|1|54|
|40|40|80|5|3|148|
|20|70|70|5|3|208|

En la primera línea se permiten listas de centros enteros independientes en bloques de $M^{0{,}417}$ enteros, del orden de la mayor longitud de las progresiones salvo el factor $M^{0{,}001}$. Por cada escala $[P,2P]$ basta cortar en intervalos de esa longitud, con el posible último resto. La suma de $\rho_j$ por escala es $O(1)$ para un centro por bloque y lo mismo vale para un número acotado de opciones por bloque. Hay $O(\log M)$ escalas. En la segunda línea se puede tomar un único módulo $r\le M^{0{,}167}$ y un centro por clase invertible y por escala. La suma de $1/\varphi(r)$ en esas clases vale uno. Ambas formas permiten que cada primo elija por sí mismo en sus opciones. Las dos últimas filas también permiten denominadores crecientes, por ejemplo todos divisores de un mismo entero de hasta $M^{0{,}070}$ en la última si los módulos dividen el mismo entero. Se usa el coste conjunto, sin escoger una escala de masa decreciente.

En (2) sirven $c=0{,}368$ y $d=0{,}3685$ con estos $a,b$. Para cada anclaje se puede elegir su propia lista con las mismas constantes en (4)–(5), y se escribe $s_p$ para $s$ en esa fila. Por (1), (2), (6) y Cauchy con pesos $1/p$,
$$
 \frac Wn\ \gg\ \left(\sum_{n^c<p\le n^d}s_p/p\right)^2-o(1).          \tag{7}
$$
En efecto $s_p=O(1)$, el segundo factor de la derecha de (6) es acotado y todos los $M_p$ crecen uniformemente. Así en una hipotética casi cobertura crítica la masa explicable por las mejores listas tiende a cero en media recíproca, aun eligiéndolas al final. Un mínimo fijo para esa media daría (3). La exigencia de masa explicada con el coste de (5) sigue siendo una restricción real.

### 2.2. Reducción a parejas

Si $m_q>0$ doy a cada entrada que explica $q$ el coeficiente $v_{jq}=w_j\ell_q/m_q$. Pongo cero en todos los demás casos. Suman $\ell_q$ y están acotados por $w_j$. En cada contribución cuento solo $x\in X_q$ con $|x-c_j|\ge M^{1-\kappa}$. La suma $F(x)$ de los coeficientes presentes tiene soporte en $U$. Se tiene
$$
 M^{-1}\sum_I F\ \ge\ s-O(M^{-\kappa}+M^{b-1}),
$$
por perder a lo sumo $2 M^{1-\kappa}/q+1$ sitios por entrada y primo, además del redondeo de la fila. En $M^{-1}\sum_I F^2$ las parejas de un mismo primo cuestan a lo sumo $s+O(M^{b-1})$ porque su contribución puntual se acota por $\ell_q^2\le\ell_q$.

Para las otras parejas basta el lema siguiente. Sumándolo con $w_iw_j$ y usando Cauchy sobre $U$ queda (6). Al calcular la cota superior se olvida la condición de que el centro sea la elección efectiva del primo. **El coste se cobra sobre las opciones ofrecidas.**

**Lema de dos entradas.** Fijadas $i,j$, cuéntense las ternas $(p,q,x)$ con $p\ne q$ primos de $\mathcal P_M$, en los respectivos intervalos y clases invertibles, $x\in I$ en las clases de los respectivos centros y a distancia $\ge M^{1-\kappa}$ de ambos. Su número es
$$
 \ll \frac M{(\log M)^2}
       \frac{\rho_i\rho_j}{\varphi(r_i)\varphi(r_j)} .                  \tag{8}
$$

## 3. Criba de las dos formas lineales

Doy antes la estimación que usaré en el lema. Escribo $\Psi(u)=u/\varphi(u)$ para $u>0$ y $v_{\perp L}$ para la parte positiva de $|v|$ coprima con $L$ tras quitar todos los factores primos de $L$, cuando $v\ne0$.

Sean $A,B,H$ enteros no nulos, $(A,B)=1$ y $(AB,H)=1$. Supongo $A p_0-B q_0=H$. En un intervalo real de longitud $T\ge M^\delta$ con $\delta>0$ fijo, recorro los enteros $t$ y cuento los casos en que
$$
 p_0+B L t,\qquad q_0+A L t
$$
son primos mayores que $M^a$. Entonces la cuenta es
$$
 \ll_\delta \frac{T}{(\log M)^2}\,\Psi(L)^2\Psi((ABH)_{\perp L}).       \tag{9}
$$
Se puede reducir $\delta$ a lo sumo a $a$. Para un primo $\ell\nmid L$ hay $\nu_\ell=1$ clases prohibidas si $\ell\mid A B H$ y dos en otro caso. En efecto una pendiente nula deja la otra no nula y el término constante correspondiente es no nulo por las hipótesis. Si las dos pendientes son unidades, las raíces coinciden exactamente cuando $\ell\mid H$. Si $\nu_\ell=\ell$ para $\ell=2$, la cuenta es cero.

Para comprobar (9) tomo $D=M^{\delta/10}$, $z=D^{1/8}$ y los enteros libres de cuadrados $d\le D$ sobre los primos $\ell\le z$, $\ell\nmid L$. Uso las funciones multiplicativas $g(\ell)=\nu_\ell/\ell$, $h(\ell)=g(\ell)/(1-g(\ell))$, con valor uno en 1, y
$$
 J=\sum_d h(d),\qquad
 \lambda_d g(d)=\mu(d)J^{-1}\sum_{d\mid m}h(m)
$$
en este conjunto, donde $\mu$ es la función de Möbius. Entonces $\lambda_1=1$, $|\lambda_d|\le d$, y
$$
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
 =\sum_r\frac1{h(r)}\left(\sum_{r\mid d}\lambda_d g(d)\right)^2
 =1/J .
$$
La primera igualdad usa $1/g((d,e))=\sum_{r\mid(d,e)}1/h(r)$. En la segunda, la suma interior es $\mu(r)h(r)/J$ por inclusión y exclusión. Al mayorar por el cuadrado de la suma de $\lambda_d$ sobre los divisores del producto de las dos formas, el recuento en las clases por el resto chino da $T/J+O(D^6)$. En efecto para $[d,e]$ el error es a lo sumo el número de clases prohibidas simultáneas, acotado por $[d,e]\le D^2$. Los primos buscados superan $z$.

Para acotar $J$ por abajo, el producto de $1+h(\ell)$ sin corte en $d$ da el normalizador de la ley que incluye cada primo independientemente con probabilidad $g(\ell)$. La esperanza del logaritmo del producto elegido es a lo sumo $2\log z+O(1)$ por (1). Por Markov al menos la mitad de esa masa tiene producto $\le D$ para $M$ grande. El producto de $(1-1/\ell)^{-1}$ sobre **todos** los primos hasta $z$ es al menos la suma armónica hasta $z$. En comparación con su cuadrado, cada primo de $L$ pierde como máximo el factor $(1-1/\ell)^2$, los que tienen $\nu_\ell=1$ pierden un factor $1-1/\ell$ y los demás no pierden nada. Así $J\gg_\delta(\log M)^2/(\Psi(L)^2\Psi((ABH)_{\perp L}))$. El error $D^6$ se absorbe. Esto prueba (9).

## 4. Prueba de (8) con centros racionales y congruencias

Fijo $P=P_i,Q=P_j$, $C=G c_i,D=G c_j$ enteros y $h=D-C$. Si $h=0$ no hay ternas para $M$ grande. En efecto el entero no nulo $Gx-C$ sería divisible por $pq$ y $|Gx-C|\ll M^{1+\xi+\gamma}<M^{2a}$ eventualmente. En lo sucesivo $h\ne0$.

### 4.1. Longitud después de imponer los residuos

Para una terna escribo, con todos los signos,
$$
 Gx-C=u p,\qquad Gx-D=v q,\qquad
 g=(u,v)>0,\quad A=u/g,\quad B=v/g,\quad H=h/g .
$$
En particular $u,v\ne0$, $g\mid h$, $(A,B)=1$ y
$$
 A p-B q=H.                                                           \tag{10}
$$
También $(AB,H)=1$. Si un primo divide por ejemplo a $A,H$, debe ser $q$ porque no divide a $B$. Esto es imposible por $|A|\le |u|\ll M^{1+\gamma+\xi-a}<M^a$ para $M$ grande. Lo mismo vale para $B,H$.

Aumento cada intervalo $I_i,I_j$ a ambos lados en $\rho_i P/8,\rho_j Q/8$, respectivamente, y llamo $I_i^*,I_j^*$ a los nuevos intervalos cerrados. Están dentro de $[3P/4,9P/4]$ y $[3Q/4,9Q/4]$ porque $\rho_i,\rho_j\le2$. Parto solo de parejas $u,v$ que tienen al menos una terna válida. Considero el intervalo real
$$
 J_{uv}=\{X\in[-M,2M]:(G X-C)/u\in I_i^*,\ (G X-D)/v\in I_j^*\}.
$$
Alrededor de la terna inicial hay margen a ambos lados. En particular
$$
 |J_{uv}|\gg\min(M,\ |u|\rho_i P/G,\ |v|\rho_j Q/G).
$$
Todas las soluciones enteras de (10) se parametrizan desde una por traslaciones $(B t,A t)$, $t\in\mathbb Z$. La coordenada $X=(C+u p)/G$ cambia en valor absoluto $|uv|/(gG)$ por unidad de parámetro. Para cada clase de $t$ módulo $L$ la longitud en el nuevo parámetro es
$$
 T=\frac{gG|J_{uv}|}{L|uv|}
 \gg M^{2a-1-\gamma-\lambda-\max(2\xi,\eta+\xi)} .                    \tag{11}
$$
Para el término de $M$ en el mínimo se usa $|u|\ll GM^{1+\xi}/P$, $|v|\ll GM^{1+\xi}/Q$. Para los otros dos se usa además $\rho_i P,\rho_j Q\ge M^{a-\eta}$. El exponente es estrictamente positivo. El ensanchamiento permite pagar los extremos incluso cuando la intersección inicial era una sola posición.

Para cualquier $A,B$ defino $R_g(A,B)$ como cero si $(A,B,L)>1$. En otro caso es $1/L$ por el número de parejas $p,q\bmod L$ que cumplen
$$
 \begin{gathered}
 A p-B q\equiv H\bmod L,\qquad (p q,L)=1,\qquad
 g A p+C\equiv0\bmod G,\\
 p\equiv u_i\bmod r_i,\qquad q\equiv u_j\bmod r_j .
 \end{gathered}                                                       \tag{12}
$$
Cuando $(A,B)=1$ es la fracción de clases de parámetro admisibles. En efecto la aplicación $t\mapsto(B t,A t)$ es inyectiva módulo $L$, y el núcleo de la forma $(p,q)\mapsto Ap-Bq$ tiene $L$ elementos porque es sobreyectiva. La congruencia módulo $G$ impone que $X$ sea entero.

Sobre cada clase admitida aplico (9) con el intervalo de (11). Por tanto la contribución de $u,v$ es a lo sumo una constante por
$$
 \frac{|J_{uv}|}{(\log M)^2}\,
 \frac{gG}{|uv|}\,
 R_g(A,B)\Psi(L)^2\Psi((ABH)_{\perp L}).                              \tag{13}
$$

### 4.2. Dos identidades locales que evitan la pérdida de un factor creciente

Para $g\mid h$ defino
$$
 \Theta_g=\frac1L\#\{z\bmod L:g z+C\equiv0\bmod G,\ (z,z-H,L)=1\}.
$$
Por cuenta exacta,
$$
 \frac1{L^2}\sum_{A,B\bmod L} R_g(A,B)
 =\frac{\varphi(L)^2}{L^2\varphi(r_i)\varphi(r_j)}\,\Theta_g .           \tag{14}
$$
Para demostrarlo se eligen primero dos unidades $p,q$ en las clases prescritas. Hay $\varphi(L)^2/(\varphi(r_i)\varphi(r_j))$ posibilidades por el resto chino y la reducción sobreyectiva en las unidades de cada potencia prima. Se cambia después de variables a $z=A p$, $z-H=B q$. La condición $(A,B,L)=1$ pasa justamente a la de $\Theta_g$. Es importante conservar esta parte de la coprimalidad.

La segunda identidad es
$$
 \boxed{\quad
 \sum_{g\mid |h|}\frac{\Theta_g}{g}
    \frac{\varphi(H_{\perp L})}{H_{\perp L}}=\frac1G,\qquad H=h/g .
 \quad}                                                               \tag{15}
$$
Para verla, separo factores por el resto chino. En un primo $\ell\nmid L$ de exponente $e$ en $h$ la suma local es $\sum_{i=0}^e\ell^{-i}\varphi(\ell^{e-i})/\ell^{e-i}=1$. Para $\ell\mid L$ escribo $m=\nu_\ell(G)$ e $i=\nu_\ell(g)$, $e=\nu_\ell(h)$. Si $i<e$ la condición de coprimalidad en $\Theta_g$ exige $\ell\nmid z$, y para $i=e$ no exige nada. En la congruencia de $g z$ se absorbe la parte unidad de $g$ permutando los $z$. En consecuencia el término de índice $i$ es la fracción de $y\bmod\ell^{m+e+1}$ que cumplen $y\equiv-C\bmod\ell^m$ y tienen valoración exactamente $i$ si $i<e$, o son divisibles por $\ell^e$ si $i=e$. En efecto la fracción de múltiplos de $\ell^i$ es $\ell^{-i}$ y, tras dividir, se observa un resto uniforme para las condiciones sobre $z$. Estas alternativas particionan la congruencia y suman $\ell^{-m}$, también cuando $e=0$ o $m=0$. El producto da (15). Para $G=L=1$ queda la identidad $\sum_{d\mid |h|}\varphi(d)=|h|$.

### 4.3. Suma de (13) sin escoger una escala de primos

Sustituyo $|J_{uv}|$ por su integral en $X$. Para un $X$ del intervalo escribo
$$
 U=\frac{|G X-C|}{P},\qquad V=\frac{|G X-D|}{Q}.
$$
En este apartado $U$ es un número. En todo $J_{uv}$ se tiene $|u|\asymp U$, $|v|\asymp V$. Además $U,V\gg G M^{1-\kappa-b}$ por la distancia al centro en la terna inicial. En cada $g$ los posibles $A,B$ están en intervalos de longitudes $O(\rho_i U/g), O(\rho_j V/g)$, respectivamente, por las condiciones de $I_i^*,I_j^*$. Por ejemplo se transforma $p$ en $(G X-C)/(g p)$ en un intervalo de tamaño $O(\rho_i P)$ separado de cero por $3P/4$. Se tiene $g\ll\min(U,V)$.

Escribo $N=H_{\perp L}$. En un intervalo real $J'$ de enteros no nulos con módulos acotados por una potencia fija de $M$ y en cualquier clase $a_0\bmod L$,
$$
 \sum_{\substack{A\in J'\cap\mathbb Z,\ A\equiv a_0\bmod L\\(A,N)=1}}
 \Psi(A_{\perp L})
 \ll \frac{|J'|}{L}\frac{\varphi(N)}{N}+M^{o(1)} .                     \tag{16}
$$
En efecto $\Psi(t)=\sum_{d\mid t}\mu(d)^2/\varphi(d)$ por el producto de Euler. Se conservan $d$ coprimos con $LN$. Para esos $d$ se cuentan los múltiplos en la clase mediante inclusión y exclusión sobre $N$ y se obtiene $|J'|\varphi(N)/(LdN)+O(\tau(N))$, con $\tau$ el número de divisores. La suma de $1/(d\varphi(d))$ converge y $\sum_{d\le M^{O(1)}}1/\varphi(d)=M^{o(1)}$ como cota superior. Basta $\Psi(d)\le\tau(d)=O_\epsilon(d^\epsilon)$ para cada $\epsilon>0$, comparando $j+1$ con $\ell^{j\epsilon}$ en cada potencia prima y pagando una constante en los finitos primos pequeños. Esto justifica también $\tau(N),\Psi(N)\le M^{o(1)}$ uniformemente. La unión de las dos partes de un intervalo a ambos lados del cero se trata por separado.

En (13) conservo $(AB,N)=1$ y la condición de (12), y olvido la coprimalidad restante de $A,B$. Mayoro la última $\Psi$ por $\Psi(A_{\perp L})\Psi(B_{\perp L})\Psi(N)$. Aplico (16) en cada pareja de clases módulo $L$ y sumo los $R_g$ por (14). El integrando de (13) para este $g$, omitiendo $1/(\log M)^2$ y constantes, queda acotado por
$$
 \frac{gG}{UV}\frac{\Theta_g}{\varphi(r_i)\varphi(r_j)}
 \left\{
   \frac{\rho_i U\rho_j V}{g^2}\frac{\varphi(N)}{N}
   + M^{o(1)}\left[L\frac{\rho_i U+\rho_j V}{g}+L^2\right]
 \right\}.                                                            \tag{17}
$$
Aquí $\Psi(L)^2$ cancela el numerador relativo de (14), y los dos factores de coprimalidad de (16) pagan $\Psi(N)$ dejando aún uno. Descartarlos al principio daría en general un factor creciente de divisores de la diferencia de centros.

La parte principal sumada sobre $g$ es a lo sumo $\rho_i\rho_j/(\varphi(r_i)\varphi(r_j))$ por (15). Para el error, después de quitar $1/(\varphi(r_i)\varphi(r_j))$, se usa $g\ll\min(U,V)$ y $\rho_i,\rho_j\le2$. Al sumar los $\tau(|h|)\le M^{o(1)}$ términos da
$$
 \ll M^{o(1)} G L^2 (1/U+1/V)
 \ll M^{2\lambda+b+\kappa-1+o(1)}
 =o(\rho_i\rho_j)
$$
por (4) y $\rho_i,\rho_j\ge M^{a-b-\eta}$. La integración solo se extiende a $[-M,2M]$, incluso en el caso de altura mayor que $M$. Esto termina (8).

## 5. Qué hipótesis queda y dos pruebas adversas

Las clases de centros comunes dentro de cada bloque o de cada resto pueden hacer que el segundo momento ordinario sea enorme por el propio centro. El recorte proporcional a $M^{1-\kappa}$ de §2.2 evita ese problema sin contar aparte cuántos centros hay. La estimación no cobra el número de veces que se pasa de una opción a otra dentro de un bloque y un resto, y permite escoger las opciones después de conocer los primos del bloque.

**Una lista que se cobra solo por los usos efectivos.** La condición de (5) no se puede sustituir en la prueba de (6) por $O(1)$ para la suma de las masas recíprocas efectivamente asignadas. Tome cualquier $0<\theta<2a-1$, $R=\lfloor M^\theta\rfloor$ y puntos $x_1,\ldots,x_R$ consecutivos desde $\lfloor M/4\rfloor$. Reparta los primos de la franja entre esos puntos en grupos de cardinales tan iguales como sea posible. Hay $\gg M^a$ primos por (1). Para cada primo $p$ del grupo $j$ dé como centro entero
$$
 c(p)=x_j+\lfloor M/(4p)\rfloor p .
$$
Se puede ofrecer en su propia entrada dentro de una escala que contiene a $p$. El centro es de altura $\le M$ y el punto $x_j$ no se quita en el recorte de esa entrada para $M$ grande. Así la suma de cuadrados de las contribuciones reales después de ese recorte sigue siendo $\gg M^{2a-\theta}$, aun retirando cualquier conjunto de $o(R)$ sitios. Las masas efectivas suman $\log(b/a)+o(1)$. Esta prueba refuta la extensión de la **cota de segundo momento con ese recorte**. No es un ejemplo de unión pequeña. Se podrían representar las mismas clases por sus centros $x_j$ y perder esos picos en otro recorte.

**Un perfil que ninguna lista del presupuesto explica.** En el otro sentido, sea $\xi<\zeta<2a-1$, y elíjase para todo primo la clase de $B=\lceil M^{1+\zeta}\rceil$. Dos clases distintas no se encuentran en $I$, pues $0<|B-x|<M^{2a}$. Tienen por tanto unión de densidad $\log(b/a)+o(1)$. Una entrada de §2 puede explicar a lo sumo $O(1)$ primos, por ser todos divisores de $T_j(B-c_j)$, entero no nulo de altura polinómica. Y
$$
 \sum_j w_j\ll M^{\eta+b-a+\lambda}\log M,\qquad
 s\ll M^{-a+\eta+b-a+\lambda}\log M=o(1)
$$
por (4)–(5). El ejemplo muestra que no se puede deducir una masa explicable positiva de los solos cuantificadores de la franja, ni siquiera usando un único centro exterior común de altura polinómica. No prueba la existencia de un perfil con esa propiedad en una casi cobertura crítica.


## 6. Sumas desde una sola fila fijada, con todas las clases libres

Elijo ahora $a_*<a<b<3/5$, sin (4)–(5). Elijo un primo $p\in\mathcal P_M$, su clase $X_p$ y una familia $\mathcal Q\subseteq\mathcal P_M\setminus\{p\}$ de $J$ primos, cada uno con su clase completa $X_q$ en $I$. Supongo
$$
 0<\epsilon<3-5b,\qquad J\ge M^{4b-2+\epsilon}.
$$
Se puede exigir que cada $X_q$ corte a $X_p$ y elegir una sola $q=q(x)$ en cada una de $J$ posiciones de $X_p$. Las elegidas serán distintas porque $p q>M$. La conclusión no usa que las clases se encuentren y por eso vale también bajo todas esas restricciones.

Elijo $Y_q\subseteq X_q$ y $Z\subseteq X_p$, con
$$
 \alpha=J^{-1}\sum_{q\in\mathcal Q}\frac{|Y_q|}{|X_q|},
 \qquad \beta=1-\frac{|Z|}{|X_p|}.
$$
Entonces para **todo** entero $k$ con $1\le |k|\le M^{\epsilon/16}$ se tiene
$$
 \boxed{\quad
 \frac{\left|\bigcup_{q\in\mathcal Q}(kY_q+Z)\right|}{(1+|k|)M}
 \ \ge\ \alpha-2\beta-O(M^{-\epsilon/16}).
 \quad}                                                               \tag{18}
$$
La constante es uniforme en todos los datos. Importa que el paso $p$ y la clase completa de partida son los mismos en toda la suma. No se promedia sobre $p$. El caso $k=-1$ proporciona diferencias y $k=1$ sumas.

### 6.1. Reparto simultáneo de los primeros términos

Tomo $d=\lfloor M^{\epsilon/8}\rfloor$, $h=\lfloor M^{1-b-\epsilon/4}\rfloor$ y los $d$ intervalos $H_j=((j-1)M/d,jM/d]$. Para cada $H_j$ tomo un conjunto arbitrario $B_j$ de residuos módulo $p$, aunque sea elegido después de los $Y_q$. Afirmo que
$$
 \frac1J\sum_{q\in\mathcal Q}\frac1{|X_q|}
     \sum_{j=1}^d\#\{y\in X_q\cap H_j:y\bmod p\in B_j\}
 =\frac1d\sum_{j=1}^d\frac{|B_j|}p+O(M^{-\epsilon/8}).                 \tag{19}
$$

Para un $B_j$ fijo sea $f=1_{B_j}-|B_j|/p$ sobre $\mathbb F_p$. Para $\Delta\ne0$ pongo $A(z,\Delta)=\sum_{t=0}^{h-1}f(z+t\Delta)$, $m_\Delta=\max_z|A(z,\Delta)|$. Se tiene $h<p$ para $M$ grande. Al mover el inicio $i$ posiciones sobre la recta el cambio en la suma es a lo sumo $i$. Desde un máximo, los desplazamientos $0\le i\le\lfloor m_\Delta/2\rfloor$ dan sitios distintos con valor absoluto $\ge m_\Delta/2$. Luego
$$
 m_\Delta^3\le16\sum_z|A(z,\Delta)|^2,\qquad
 \sum_{\Delta\ne0,z}|A(z,\Delta)|^2
   =p h(p-h)\frac{|B_j|}{p}\left(1-\frac{|B_j|}p\right).
$$
La igualdad sale al separar la diagonal. Dos coordenadas distintas, al variar $z,\Delta$, recorren una vez cada pareja de residuos distintos. Esta es la prueba para origen libre de [B-81 §2](../maximal/informe.md) en la normalización de esta fila.

Cada resto de $q\bmod p$ se repite a lo sumo $1+M^b/p$ veces. Por la cota cúbica,
$$
 \frac1J\sum_{q\in\mathcal Q}\frac{m_{q\bmod p}}h
 \ll\left(\frac{M^{2b}}{J h^2}\right)^{1/3}\ll M^{-\epsilon/6}.         \tag{20}
$$
En cada $H_j$ se divide $X_q$ en bloques consecutivos de $h$ términos y un posible resto. Al dividir por $|X_q|$, el peso de los términos de ese intervalo es $1/d+O(M^{b-1})$. El resto cuesta $O(h M^{b-1})$. Por tanto se usa (20) para cada $j$ con factor $O(1/d)$, pues $M^{b-1}=o(1/d)$. El error total de los restos y redondeos es $O(d h M^{b-1})=O(M^{-\epsilon/8})$. Esto da (19).

### 6.2. Paso del reparto al intervalo de sumas

Elijo en (19) como $B_j$ los residuos alcanzados por $\bigcup_q Y_q$ en $H_j$. Para cada $r\bmod p$ sea $V_r$ la proporción de intervalos con $r\in B_j$. Así
$$
 p^{-1}\sum_r V_r\ge\alpha-O(M^{-\epsilon/8}).
$$
Para cada $r$ activo, es decir con $V_r>0$, tomo un $y\in\bigcup_qY_q$ de ese residuo por cada intervalo activo, y llamo $E_r$ a la unión real de esos intervalos. Los intervalos $k y+[1,M]$ para los representantes elegidos cubren
$$
 k E_r+[1+\delta,M-\delta],\qquad \delta=|k| M/d ,
$$
pues el cambio de $k y$ dentro de un bloque tiene módulo $\le\delta$. Su unión tiene por tanto longitud al menos $|k|M V_r+M-1-2\delta$. Para ver la desigualdad de longitudes basta ordenar las componentes de $k E_r$. Al sumarle un intervalo de longitud $M-1-2\delta$ gana esa longitud en el último extremo y no se pierde ninguna de las longitudes iniciales.

En cada uno de $k y+[1,M]$ se toman los enteros del residuo $kr+z_p\bmod p$. Todos vienen de $k y+X_p$. La cuenta es al menos la longitud total dividida por $p$ menos $d$, por el número de componentes. Los residuos de llegada son distintos para distintos $r$, porque $0<|k|<p$.

Para descontar $X_p\setminus Z$ se puede cubrir la misma unión en cada $r$ con a lo sumo $2(1+|k|)$ de los intervalos $k y+[1,M]$. En efecto, se suprimen intervalos mientras no cambie la unión. Ningún punto puede estar en tres de los restantes porque entre tres intervalos iguales en longitud y con un punto común, el intermedio está cubierto por los otros dos. La suma de longitudes es a lo sumo el doble de la del intervalo ambiente, $(|k|+1)(M-1)$ antes de duplicar. Cada intervalo retenido pierde como mucho $\beta |X_p|$ enteros de la clase contada.

Se suma sobre $r$ usando $\#\{r:V_r>0\}\ge\sum_r V_r$ y $p|X_p|=M+O(p)$. Tras dividir por $(1+|k|)M$ el coste de los extremos y redondeos es $O(d^{-1}+pd/M+1/M)$ y el de $Z$ a lo sumo $2\beta(1+p/M)$. Esto prueba (18), con holgura en el exponente.

### 6.3. Qué impondría una concentración

Si $|U|=o(M)$, el número total de sitios con exactamente una etiqueta es $o(M)$. Por tanto, salvo masa recíproca $o(1)$ de $p$, al menos la mitad de los puntos de $X_p$ admiten un compañero distinto. En cada uno se puede tomar cualquier compañero. Así hay $\gg M^{1-b}$ compañeros distintos en **cada** fila retenida. Como $4b-2+\epsilon<1-b$, podemos quedarnos con cualesquiera $\lceil M^{4b-2+\epsilon}\rceil$ de esas incidencias. Incluso tras exigir grado creciente en casi todos los términos, (18) impone suma de densidad uno en su intervalo natural si la fracción de términos perdidos es $o(1)$ en el sentido de $\alpha,\beta$. Para la existencia de selecciones así, elija $T\to\infty$ con $T|U|=o(M)$. Los sitios de grado menor que $T$ aportan en total $o(M)$ incidencias, por lo que, salvo masa recíproca $o(1)$ de primos, cada clase tiene $o(1)$ de términos por debajo de $T$ uniformemente, por Markov. Se retiran esos primos excepcionales. En la familia que queda la suma de los sitios con una sola etiqueta sigue siendo $o(M)$, de modo que la selección se hace entre compañeros retenidos.

En la franja numérica de §2.1, con $\epsilon=0{,}040$ basta elegir $\lceil M^{0{,}400}\rceil$ compañeros, frente a una longitud mínima de orden $M^{0{,}410}$. La unión de las filas de los compañeros elegidos tiene a lo sumo $O(M^{0{,}816})$ sitios. Se puede obligar a que cada suma use un compañero que **realmente corta** a la fila fijada, y a no usar el sitio de cruce como primer término, pues ese borrado cuesta a lo sumo $1/|X_q|$. Con $Z=X_p$ también puede quitarse el sitio de cruce en la segunda fila por separado para cada compañero. En §6.2 basta quitar un segundo término en cada uno de los intervalos de la subfamilia retenida, conservando el compañero que facilitó su representante. El mismo argumento funciona si ya se había restringido $Z$. La pérdida adicional después de normalizar es $O(p/M)$.

El orden de la conclusión difiere de [B-260 (1)](../segmentos_crt/informe.md), que exige muchas aristas en el agregado y cuatro etiquetas disjuntas en las dos direcciones de cada arista. Aquí se fija una sola dirección $p$ y se permiten todas las demás por separado entre sus visitantes. Al volver al intervalo del #688 mediante una fila ancla de primo $p_0$, los pasos de las dos direcciones son $p_0 p$ y $p_0 q$, con un primo común. La expansión se mide en los índices de esa fila. No se deduce una densidad uno en el intervalo original.

### 6.4. Un fallo concreto al conservar un solo término por bloque

La conclusión análoga a [B-260 (18)](../segmentos_crt/informe.md) con una sola fila de partida y un representante arbitrario por bloque de la otra sería falsa. Para cualquier elección de las clases, fijo $p$ y tomo $h_0=\lceil 5\log_2 M\rceil$. Hay un conjunto $B\subset\mathbb F_p$ de $\lfloor p/2\rfloor$ residuos tal que **todo** bloque de $h_0$ términos consecutivos de **toda** $X_q$, $q\ne p$, admite un término cuyo resto no está en $B$. En efecto son $h_0$ residuos distintos para $M$ grande. Con $B$ uniforme de ese cardinal, la probabilidad de contenerlos todos es $\le 2^{-h_0}$. Hay a lo sumo $M^2$ bloques. Fijada una elección válida, conservo en cada bloque completo de una partición de $X_q$ un representante permitido, omitiendo el resto. Al sumar con todo $X_p$ faltan las clases $z_p+B\bmod p$ y la fracción de sumas es $\le1/2+o(1)$. La obstrucción sirve incluso con una familia de visitantes que corta en sitios distintos de $X_p$. Para realizarla desde cero se asigna un primo diferente a cada sitio de $X_p$, posible por (1), $M^a\gg M^{1-a}$ y la libertad de elegir su clase.

En sentido contrario, en (18) con $k=1$, $Z=X_p$, la constante $\alpha$ es ajustada. Se toma un conjunto $R$ de $\lfloor\alpha p\rfloor$ residuos y en cada $X_q$ todos los términos con resto en $R$. Su proporción media es $\alpha+o(1)$ por (19) con la misma marca en todos los bloques y las sumas solo pueden ocupar $z_p+R$. El intervalo de sumas grande de §6.3 es compatible por sí mismo con conjuntos pequeños de sumandos.

## 7. Perfiles de fase real sin restricción de denominador

El ensayo de añadir $\lfloor\theta q\rfloor$ al centro ha dado otro resultado. Aquí se fija un **mismo** origen real $c$, $|c|\le B_0 M$. En una entrada de la lista se permite una escala $[P,2P]$, $M^a/2\le P\le M^b$, y un número real arbitrario $\theta$. La entrada explica a $p$ si está en la escala y en la franja, y
$$
 z_p\equiv \lfloor c+\theta p\rfloor+d_p\pmod p,\qquad
 d_p\in\mathbb Z,\quad |d_p|\le D_0
$$
con $D_0$ fijo. No hay hipótesis diofántica sobre las fases. Se pueden usar desvíos diferentes en cada primo y en cada explicación. Defino $m_p,\ell_p,s$ con los pesos de las explicaciones como en §2, ahora con $\sum_j w_j\le C_0\log M$. Se admite $1/2<a<b<1$ sin (4). Por ejemplo se pueden elegir unas pocas fases por escala diádica con independencia entre escalas y cambiar de fase entre esas opciones en cada primo.

**Teorema.** En este modelo $s\ge s_0>0$ implica $|U|\gg M$. Aquí se ha eliminado la necesidad de acotar la altura de los racionales que describen las pendientes, al precio de usar escalas completas, un origen común y un presupuesto sin el divisor $\varphi(r_j)$. Una fase real puede producir un residuo diferente en cada primo. La deducción de (7) sigue siendo válida para estas listas con constantes fijas si $a>a_*$.

Para la prueba restrinjo las incidencias a $x\in I$ con $|x-c|\ge M/4$. Quedan al menos $M/(2p)-O(1)$ términos de cada clase, por la cuenta en dos intervalos. Uso el reparto de §2.2. Para dos entradas y primos distintos $p,q$ en sus escalas $[P,2P],[Q,2Q]$ respectivamente, me basta acotar por $O(M/\log^2 M)$ la cuenta de sus encuentros. Trato los dos signos de $x-c$ por separado y reduzco las fases con el signo correspondiente a $\theta,\theta'\in[0,1)$. Cada encuentro produce dos enteros $u,v$ tales que
$$
 \begin{gathered}
 U_0=M/P,\quad V_0=M/Q,\quad H=PQ/M,\qquad
 A=u+\theta\asymp U_0,\quad B=v+\theta'\asymp V_0,\\
 |A p-B q|\le C,\qquad C=2(D_0+1).                                    \tag{21}
 \end{gathered}
$$
En efecto $|x-c|$ dista a lo sumo $D_0+1$ de cada producto. Para unos $p,q,u,v$ dados hay $O_{D_0}(1)$ posibilidades de $x$. Los recorridos de $u,v$ se encierran en intervalos de enteros positivos de longitudes $O(U_0),O(V_0)$ por las cotas de $|x-c|$. Como $U_0 V_0 H=M$, queremos una media $O(H/\log^2 M)$ por pareja de cofactores, permitiendo excepciones.

### 7.1. Coordenadas para la franja entre dos rectas

Fijo $\sigma>0$ con $40\sigma<\min(1-b,2a-1)$. Así $H,U_0,V_0\gg M^{40\sigma}$. Para cada pareja de cofactores escojo enteros coprimos $r,s'>0$ tales que
$$
 r\le V_0 M^{2\sigma},\quad
 s'\asymp U_0 r/V_0,\quad
 E=A r-B s',\quad |E|\ll M^{-2\sigma}.
$$
Basta aplicar el principio del palomar a los múltiplos de $A/B$ hasta $\lfloor V_0 M^{2\sigma}\rfloor$ y dividir por el máximo común divisor. El tamaño de $A$ impide $s'=0$. Los dos enteros son menores que los primos buscados, pues $1-a+2\sigma<a$. Pongo
$$
 R=\max(r/V_0,H|E|),\qquad m=r q-s' p .
$$
Al completar la forma primitiva $m$ con otra coordenada entera $j$ se tiene una biyección de las retículas de determinante de módulo uno. En concreto, si $r q_*-s' p_*=1$, se usa $p=m p_*+r j$, $q=m q_*+s' j$. En la región $P\le p\le2P$, $|A p-B q|\le C$, sin exigir ya los extremos para $q$, se cumple
$$
 |E p-B m|\le C r,\qquad |m|\ll R.
$$
Para cada $m$ real la longitud $W(m)$ del intervalo admisible de $j$ es $O(H/R)$. Se divide por $r$ la longitud de los $p$ en la intersección de $[P,2P]$ con la franja, acotada por $P$ y además por $2Cr/|E|$ si $E\ne0$. Como función de $m$ es de variación total $O(H/R)$, por ser la longitud de intersección de dos intervalos, uno que se traslada, dividida por $r$. Para $E=0$ es una función constante en un intervalo y cero fuera. Su integral es el área $2 C P/B\asymp H$.

**Caso $R\ge M^\sigma$.** También $H/R\gg M^{2\sigma}$ por la elección de $r,s'$. Para una clase de la pareja $(p,q)$ módulo un entero $l$ hay una sola clase de $(m,j)$ por la biyección. Por tanto su cuenta en la región es
$$
 \frac{2 C P}{B l^2}
   +O\left(\frac{R+H/R}{l}+1\right).
$$
En cada $m$ de la clase se cuenta $W(m)/l+O(1)$ y se compara la suma en $m$ con la integral usando la variación total. Para justificar el error, en cada bloque de longitud $l$ el valor en el punto de la malla difiere de la media del bloque a lo sumo en la variación en ese bloque.

Aplico la misma criba de §3 a los divisores libres de cuadrados de $p q$. Ahora $g(\ell)=(2\ell-1)/\ell^2$ por las dos coordenadas, sin excepciones. En cada $l$ el error tras sumar las clases es $O(l^2 H M^{-\sigma})$, y con $D=M^{\sigma/20}$ el de la suma doble es $O(D^8 H M^{-\sigma})$. La misma estimación de $J$ vale porque $g(\ell)\le2/\ell$ y $1-g(\ell)=(1-1/\ell)^2$. El resultado por pareja $u,v$ es $O(H/\log^2 M)$.

**Caso $R<M^\sigma$.** Para un encuentro de primos distintos $m\ne0$, pues si $r q=s' p$ se tendría $p\mid r$. Se cumple $(m,r s')=1$ por coprimalidad y por el tamaño de los primos. En particular solo hay que considerar $R\gg1$. Para cada $m$ uso un intervalo de $j$ de longitud $C' H/R$ que contenga al original, con $C'$ constante suficientemente grande. Es de longitud polinómica. Para aplicar (9) se intercambian las dos coordenadas si hace falta y se toman la forma $r q-s' p=m$ y $L=1$. Sumando sobre los $m$ se obtiene la cota
$$
 \ll \frac H{\log^2 M}\Psi(r s')\,
        \frac1R\sum_{\substack{1\le m\le C'R\\(m,r s')=1}}\Psi(m)
 \ll \frac H{\log^2 M}\Psi(r s').                                    \tag{22}
$$
Se aumentó $C'$ para los dos signos. La última media es acotada por la expansión de $\Psi$ en (16). Hay que evitar que el factor restante crezca en media. Para algunos denominadores hará falta conservar la primera forma de (22).

### 7.2. Cuándo puede haber muchas direcciones con $R<M^\sigma$

Para $r\le V_0$ y $s'\ll U_0 r/V_0$ coprimos, la desigualdad $|E|\le M^\sigma/H$ fija a lo sumo un valor entero de $u r-v s'$. Por ello admite $O(1+V_0/r)$ parejas $u,v$. El factor $\Psi(r s')$ de (22) suma sobre ellas
$$
 \ll\sum_{r\le V_0}(1+V_0/r)\Psi(r)
           \sum_{s'\ll U_0 r/V_0}\Psi(s')
 \ll U_0 V_0,
$$
de nuevo por $\sum_{j\le t}\Psi(j)\ll t$.

Para $r>V_0$ solo hay $O(1)$ parejas por dirección. Si hay a lo sumo $U_0 V_0 M^{-\sigma}$ direcciones usadas, basta $\Psi(r s')\le M^{o(1)}$. En el otro caso hay más de ese número de parejas $r,s'$ en el rectángulo
$$
 1\le r\ll V_0 M^\sigma,\qquad 1\le s'\ll U_0 M^\sigma,
 \qquad \|\theta r-\theta's'\|\le \Delta=M^\sigma/H ,
$$
donde $\|\cdot\|$ es distancia al entero más cercano. Esto obliga a aproximaciones reducidas
$$
 \left|\theta-\frac{a_1}{d_1}\right|\ll\frac{M^{3\sigma}}{V_0 H},
 \qquad
 \left|\theta'-\frac{a_2}{d_2}\right|\ll\frac{M^{3\sigma}}{U_0 H},
 \qquad 1\le d_1,d_2\le M^{4\sigma}.                                  \tag{23}
$$
Pruebo la primera. Para algún $s'$ fijo se tienen $\gg V_0 M^{-2\sigma}$ aciertos en $r$. Entre dos consecutivos hay una distancia $d\ll M^{3\sigma}$ con $\nu=\|d\theta\|\le2\Delta$. Si $\nu=0$ ya está. En otro caso, en cada resto módulo $d$ se tiene una progresión de paso $\pm\nu$ en el círculo. En $N$ pasos acierta en un arco de longitud $2\Delta$ a lo sumo $O((N\nu+1)(1+\Delta/\nu))$ veces, por levantar el arco a la recta. Sumando en los restos se obtiene
$$
 V_0 M^{-2\sigma}
 \ll \Delta V_0 M^\sigma+d+d\Delta/\nu .
$$
Los primeros dos términos del segundo miembro son $o(V_0 M^{-2\sigma})$. Resulta $\nu/d\ll \Delta M^{2\sigma}/V_0$, como se quería antes de reducir la fracción. Para la segunda se intercambian las coordenadas.

### 7.3. Cancelación en los denominadores comunes

Sustituyendo (23) en $E$, para todas las direcciones con $R<M^\sigma$ queda
$$
 \left|\left(u+\frac{a_1}{d_1}\right)r
          -\left(v+\frac{a_2}{d_2}\right)s'\right|
 \ll M^{4\sigma}/H < 1/(d_1 d_2).
$$
Luego hay igualdad exacta de los dos productos. Sean $U_1=u d_1+a_1$, $V_1=v d_2+a_2$, $g=(U_1,V_1)$, $d=(d_1,d_2)$, $D_i=d_i/d$, $L=[d_1,d_2]$. En particular $U_1\asymp d_1 U_0$, $V_1\asymp d_2 V_0$. Como $(U_1,d_1)=(V_1,d_2)=1$,
$$
 r=D_1 V_1/g,\qquad s'=D_2 U_1/g,\qquad r/V_0\asymp L/g .            \tag{24}
$$
En efecto $(D_1 V_1,D_2 U_1)=g$. La reducción de las fracciones y el uso de una dirección primitiva son necesarios en este paso.

Si $g\le\sqrt L$, entonces $R\gg\sqrt L$ y todos los $m$ de (22) son coprimos con $D_1D_2$. Para $N=D_1D_2\le L$,
$$
 \sum_{m\le C'R,\ (m,N)=1}\Psi(m)
 \ll R/\Psi(N)+\tau(N)\log(2+C'R)
 \ll R/\Psi(N).
$$
En efecto se expande $\Psi$ como en (16), con error sumado $\ll\tau(N)\sum_{l\le C'R}1/\varphi(l)\ll\tau(N)\log(2+C'R)$ por sumación parcial del valor medio de $\Psi$. El último paso usa $N\ll R^2$ y $\tau(N)\Psi(N)\ll N^{1/8}$, aumentando la constante en el rango acotado. Este factor cancela el coste de $D_1D_2$ en (22), pues $\Psi(rs')\le\Psi(N)\Psi(U_1)\Psi(V_1)$.

Para sumar los otros factores se tiene
$$
 \sum_u\Psi(U_1)^2\ll U_0,\qquad \sum_v\Psi(V_1)^2\ll V_0 .           \tag{25}
$$
En efecto $\Psi(t)^2=\sum_{l\mid t} f(l)$ con $f$ multiplicativa sobre libres de cuadrados y $f(\ell)=(1-1/\ell)^{-2}-1\le6/\ell$ en primos, y cero en potencias de orden mayor. Solo hay divisores coprimos con $d_1$ en el primer caso, cada uno en una clase de $u$. Se usa $\sum f(l)/l<\infty$ por producto de Euler y $\sum_{l\le M^{O(1)}}f(l)\le M^{o(1)}$, dado que $f(l)\ll_\epsilon l^{-1+\epsilon}$ para cada $\epsilon>0$. Con esto la parte $g\le\sqrt L$ suma $O(U_0 V_0)$ en los factores de (22) tras retirar $H/\log^2 M$.

Para $g>\sqrt L$, todo posible $g$ es coprimo con $d_1d_2$ y acota a $u,v$ a sendas clases módulo $g$. Hay a lo sumo
$$
 \ll\sum_{\sqrt L<j\ll M^{4\sigma}\min(U_0,V_0)}
       (1+U_0/j)(1+V_0/j)
 \ll U_0 V_0/\sqrt L
$$
parejas, porque $L\le M^{8\sigma}$ y $U_0,V_0\gg M^{40\sigma}$. Por Cauchy y (25), los factores de la segunda cota de (22) suman en esta parte a lo sumo $O(\Psi(N) U_0 V_0 L^{-1/4})=O(U_0 V_0)$. Esto cierra la cuenta de encuentros de (21) con la constante requerida. La prueba no lleva un factor creciente por los divisores de los denominadores ni exige que las fases se elijan antes de conocer las clases.

### 7.4. Por qué las dos pruebas no bastan en conjunto

En el ejemplo del centro exterior $B$ de §5, también queda sin explicar toda masa fija por las listas de §7. Para cada entrada y cada primo explicado hay un entero $u$ con
$$
 |B-c-(u+\theta)p|\le D_0+1 .
$$
En una escala $[P,2P]$ hay $O(M^{1+\zeta}/P)$ valores de $u$ y cada uno permite $O(1)$ primos, pues $|u+\theta|\gg M^\zeta$. Por (5) para las listas racionales y por $\sum w_j\ll\log M$ aquí, incluso combinando los dos tipos la masa explicada sigue siendo $o(1)$, ya que $M^{1+\zeta-2a}\log M=o(1)$. Es una limitación de las dos clases de explicaciones, compatible con la gran unión de ese ejemplo.

## 8. Primera extensión a orígenes diferentes y bloques más cortos

En la banda útil para (2) se pueden **quitar también el origen común y la escala completa** de §7. Doy los detalles porque el argumento de (22) por sí solo perdería el margen cuando la recta está desplazada.

Fijo $1/2<a<b<2/3$ y
$$
 0<1000\sigma<\min(2a-1,1-b,2-3b,1-b-2(b-a)),\qquad \delta=\sigma/10.
$$
Para cada entrada $i$ tomo un intervalo arbitrario $I_i\subseteq[P_i,2P_i]$, $M^a/2\le P_i\le M^b$, una clase invertible $u_i\bmod t_i$ con $1\le t_i\le M^{\sigma/20}$ y dos reales arbitrarios $c_i,\theta_i$ con $|c_i|\le B_0 M$. La entrada explica a $p\in I_i\cap\mathcal P_M$ si $p\equiv u_i\bmod t_i$ y
$$
 z_p\equiv \lfloor c_i+\theta_i p\rfloor+d_p\bmod p,\qquad
 |d_p|\le D_0,\quad d_p\in\mathbb Z .
$$
Tomo los pesos y $s$ como en §2, ahora con
$$
 \rho_i=\max(|I_i|/P_i,M^{-\delta}),\qquad \sum_i \frac{w_i\rho_i}{\varphi(t_i)}\le C_0\log M.
$$
**Afirmación.** Si $s\ge s_0>0$ entonces $|U|\gg M$. Así también vale (7) para estos datos cuando $a>a_*$. En particular se permiten $M^\delta$ bloques disjuntos de longitud $P M^{-\delta}$ en cada escala con sus propias listas de tamaño acotado por cada clase invertible de un mismo módulo admisible. También se permiten módulos distintos si se mantiene el presupuesto.

Como en §7, en cada contribución quito los sitios con $|x-c_i|<M/4$. Demostraré para cada pareja de entradas una cota $O(M\rho_i\rho_j/(\varphi(t_i)\varphi(t_j)\log^2 M))$ para los encuentros de primos distintos después de esas retiradas. Se termina por el mismo segundo momento que en §2.2, con primer momento al menos $s/2-O(M^{b-1})$. En §7.4 el ejemplo de perfiles que eluden las explicaciones sigue funcionando porque ahora el coste sin $\rho_i$ es a lo sumo $O(M^{\delta+\sigma/20}\log M)$ y se puede elegir $\zeta<2a-1-\delta-\sigma/20$ para el ejemplo que usa estos parámetros.

### 8.1. Traslación de la franja

Conservo $P,Q,U_0,V_0,H$ de (21). Ahora $\theta,\theta'$ son las dos fases reducidas a $[0,1)$ sin cambiar de signo y $h=c_j-c_i$. Se tiene
$$
 |u+\theta|=|A|\asymp U_0,\quad |v+\theta'|=|B|\asymp V_0,
 \qquad |A p-B q-h|\le C .                                           \tag{26}
$$
Los cofactores pueden ser negativos. Se repite la aproximación de §7.1 con $r>0$, $s'\ne0$ de cualquier signo, $|s'|\asymp U_0 r/V_0$. Con $E=A r-B s'$, $R=\max(r/V_0,H|E|)$ y $m=r q-s'p$ se obtiene
$$
 |E p-B m-r h|\le C r,\qquad |m+r h/B|\ll R .                         \tag{27}
$$

Si $R\ge M^\sigma$, la cuenta de §7.1 en el polígono $p\in I_i,\ q\in I_j$ de (26) da
$$
 \ll \frac{\operatorname{area}_{u,v}}{\varphi(t_i)\varphi(t_j)\log^2 M} + O(H M^{-2\sigma/5}).
$$
En efecto la proyección sobre $m$ tiene longitud $O(R)$ y cada sección tiene longitud $O(H/R)$ como antes. La longitud de las secciones es cóncava en su soporte por convexidad, ya que cada sección contiene las combinaciones convexas de las otras dos a la altura correspondiente. La variación total incluyendo los extremos es $O(H/R)$, también para intervalos degenerados, tomando extremos cerrados en la mayoración. Para justificar los módulos adicionales, pongo $L=[t_i,t_j]\le M^{\sigma/10}$ e impongo las clases prescritas y que $p,q$ sean unidades módulo $L$. Hay $\varphi(L)^2/(\varphi(t_i)\varphi(t_j))$ parejas de restos permitidas. En la criba se omiten los primos de $L$. Por el resto chino, para cada $l=[d,e]$ de la criba se suman como mucho $(L l)^2$ clases de parejas módulo $L l$, con error total $O((L l)^2 H M^{-\sigma})$. La proporción de las clases es el producto de $g(l)$ de §7.1 y $\varphi(L)^2/(L^2\varphi(t_i)\varphi(t_j))$. Al omitir los primos de $L$ la estimación de $1/J$ de la criba pierde a lo sumo $\Psi(L)^2$, que cancela el numerador relativo. El error final es $O(D^8 L^2 H M^{-\sigma})=O(H M^{-2\sigma/5})$ con $D=M^{\sigma/20}$.

La suma de áreas es $O(M\rho_i\rho_j)$. Para verlo hago $x'=A p+c_i,\ y'=B q+c_j$. Ambos tienen módulo $O(M)$ y $|x'-y'|\le C$. En cada $x'$ hay $O(1+\rho_i U_0)=O(\rho_i U_0)$ posibilidades para $u$, por el intervalo recorrido por $(x'-c_i)/p$ sobre $I_i$. Lo mismo vale para $v$. Se integra con $1/|A B|\ll1/(U_0 V_0)$. El error al sumar en las parejas también se absorbe, pues $\rho_i\rho_j/(\varphi(t_i)\varphi(t_j))\ge M^{-3\sigma/10}$.

Si $R<M^\sigma$, se puede contar sin criba en cada $(u,v)$ pagando
$$
 \ll H\max(1,1/R) .                                                    \tag{28}
$$
En efecto hay $O(1+R)$ enteros $m$ en (27), y la sección correspondiente cuesta $O(H/R)$ por su longitud. El desplazamiento impide deducir $R\gg1$ de $m\ne0$. La prueba siguiente controla esa pérdida.

### 8.2. Recuento según el tamaño de la dirección

Agrupo $T<r/V_0\le 2T$ en potencias de dos. Hay $O(\log M)$ valores de $T$ y $T<M^\sigma$. Son $O(U_0V_0 T^2)$ direcciones porque $|s'|\asymp U_0 T$. Cada una admite $O(1+1/T)$ parejas $u,v$ como en §7.2.

* Si $T<M^{-4\sigma}$ y $R>M^{4\sigma}T$, (28) suma $O(H U_0 V_0 M^{-4\sigma})$ en el grupo.
* En todos los casos restantes se tiene $R\le M^{5\sigma}T$. En particular,
$$
 \|\theta r-\theta' s'\|\le \Delta=M^{5\sigma}T/H .                    \tag{29}
$$
Si hay a lo sumo $U_0 V_0 T^2 M^{-5\sigma}$ direcciones usadas, su contribución es $O(H U_0 V_0 M^{-3\sigma})$ por (28), $R>T$ y $T<M^\sigma$.

Consideremos un grupo restante con más direcciones y con $\min(U_0T,V_0T)\ge M^{15\sigma}$. La prueba de (23) da en este caso
$$
 d_1,d_2\le M^{6\sigma},\qquad
 \left|\theta-\frac{a_1}{d_1}\right|\ll M^{10\sigma}/P,\qquad
 \left|\theta'-\frac{a_2}{d_2}\right|\ll M^{10\sigma}/Q.                \tag{30}
$$
En efecto, para cierto $s'$ hay $\gg V_0 T M^{-5\sigma}$ aciertos en un intervalo de tamaño $O(V_0 T)$. Se elige una distancia $d\ll M^{5\sigma}$ entre dos consecutivos y $\nu=\|d\theta\|\le2\Delta$. Si $\nu>0$ se obtiene $V_0T M^{-5\sigma}\ll\Delta V_0T+d+d\Delta/\nu$. Los dos primeros términos son despreciables por los tamaños en este grupo. Luego $\nu/d\ll \Delta M^{5\sigma}/(V_0T)=M^{10\sigma}/P$, usando $V_0 H=P$. Para $\theta'$ se usa $U_0 H=Q$.

En cuanto sucede (30) puedo acotar **todos los encuentros de las dos entradas** por (8), una sola vez. Subdivido $I_i$ en intervalos de longitud $P M^{-11\sigma}$ salvo el último. En cada uno, y en cada resto invertible de $p\bmod [t_i,d_1]$ que levanta el resto prescrito módulo $t_i$, el resto $r_0$ de $a_1 p$ módulo $d_1$ es fijo y
$$
 \lfloor c_i+\theta p\rfloor+d_p
 \equiv
 \left\lfloor c_i+\frac{r_0}{d_1}
        +\left(\theta-\frac{a_1}{d_1}\right)p\right\rfloor
          -\frac{r_0}{d_1}+d_p \pmod p .
$$
A la derecha hay $O_{D_0}(1)$ centros racionales posibles con denominador divisor de $d_1$, porque el término variable en el suelo oscila $o(1)$ en el intervalo. Están a distancia $O(M^{10\sigma})$ de $c_i$. Así el recorte de $M/4$ respeta el de (8) para $M$ grande. Lo mismo vale en la otra entrada. Se aplica (8) con $\eta=11\sigma,\gamma=12\sigma,\lambda=13\sigma,\xi=0,\kappa=\sigma$. Se satisfacen (4) y las condiciones sobre los mínimos comunes múltiplos. La suma de los costes de los subintervalos y residuos es $O(\rho_i/\varphi(t_i))$ para la primera entrada y $O(\rho_j/\varphi(t_j))$ para la segunda. Esto se sigue de $M^{a-11\sigma}/P\le2M^{-11\sigma}$ y de que los $\varphi([t_i,d_1])/\varphi(t_i)$ restos pagan $1/\varphi([t_i,d_1])$ cada uno en la primera, y análogamente en la segunda. Por tanto su contribución cumple la cota buscada.

### 8.3. Direcciones cortas y puntos enteros cerca de una hipérbola

Solo resta $R\le M^{5\sigma}T$ con $\min(U_0 T,V_0 T)<M^{15\sigma}$. Escribo $N=1/T\gg M^{1-b-15\sigma}$. Para cada dirección, $u r-v s'$ está fijado y por tanto $v=v_0+r j$ para enteros $j$. Pongo $\alpha=(v_0+\theta')/r$. La condición (27) y $m\ne0$ imponen
$$
 |j+\alpha|\asymp N,\qquad
 \left|m+\frac h{j+\alpha}\right|\le W_0=C' M^{5\sigma}/N,\qquad
 m\in\mathbb Z\setminus\{0\}.                                        \tag{31}
$$
La exclusión de $m=0$ usa aquí exactamente los dos primos distintos y el tamaño de $r$. Hay $O(N M^{-5\sigma})$ valores posibles de $j$ en (31), uniformemente en la traslación. Pruebo la cuenta separando los dos signos del denominador.

Es preciso $|h|\gg N$, pues $W_0=o(1)$. Si $|h|\le N^2 M^{-5\sigma}$ se tienen $O(|h|/N)$ enteros $m$ posibles y para cada uno el intervalo de $j$ tiene longitud $O(W_0 N^2/|h|)$ por la derivada. Se obtienen $O(|h|/N+M^{5\sigma})=O(N M^{-5\sigma})$ enteros.

Si $|h|>N^2 M^{-5\sigma}$, divido en bloques de longitud $M^{20\sigma}$. Los puntos enteros $(j,m)$ de cada bloque son colineales. En efecto el doble del área de un triángulo cualquiera de ellos se acota, restando una tangente a la curva, por
$$
 O\left(W_0 M^{20\sigma}+ |h| M^{60\sigma}/N^3\right)=o(1).
$$
Se usa $|h|\ll M$, de modo que el segundo sumando es $O(M^{3b-2+105\sigma})$. El determinante es entero. Si $j_1<j_2<j_3$ son tres de los índices, la diferencia en $j_2$ entre la curva y la cuerda de los otros dos tiene módulo
$$
 \frac{|h|(j_2-j_1)(j_3-j_2)}
 {|(j_1+\alpha)(j_2+\alpha)(j_3+\alpha)|}\le 2 W_0
$$
por (31) y la colinealidad. Se sigue $(j_2-j_1)(j_3-j_2)\ll M^{10\sigma}$. Usando los extremos y una mediana se obtienen $O(M^{5\sigma})$ índices en cada bloque. En total son $O(N M^{-15\sigma})$. Esto prueba la cuenta anunciada.

Cada $v$ determina $u$ y por (28) cada pareja cuesta $O(HN)$. El número de direcciones es $O(U_0 V_0/N^2)$, así que el total del grupo es $O(H U_0 V_0 M^{-5\sigma})$. Junto con §8.2 esto absorbe todos los grupos con ahorro de potencia, incluidos los $O(\log M)$ valores de $T$. Queda la cota de parejas $O(M\rho_i\rho_j/(\varphi(t_i)\varphi(t_j)\log^2 M))$ y se prueba la afirmación de §8.

### 8.4. Extensión a todas las franjas fijas por diferencias divididas

Para **cualesquiera** $1/2<a<b<1$ la afirmación de §8 sigue siendo válida con algún $\sigma=\sigma(a,b)>0$, conservando $\delta=\sigma/10$. Los exponentes explícitos de §8 son mejores donde sirve la prueba corta. Para la extensión, parto la franja en un número fijo de franjas de ancho $\le (1-b)/4$ y tomo una con masa $\ge s_0$ dividida por ese número. Descarto las entradas que no explican ningún primo de la franja elegida. Las escalas de las restantes satisfacen los extremos exigidos para esa franja y el coste no aumenta. Así se puede imponer $1-b-2(b-a)>0$ en cada aplicación, con margen $\ge (1-b_{\rm inicial})/2$. Basta tomar un exponente positivo suficientemente pequeño en todas ellas.

En §§8.1–8.2 solo hacen falta las tres restricciones sobre $1000\sigma$ distintas de $2-3b$. El único paso donde se usa $2-3b$ es la cota del determinante en §8.3. Rehago la cuenta desde (31). Fijo
$$
 K=\lceil4/(1-b)\rceil,\quad A_1=5,\qquad
 B_k=A_k+20,\qquad A_{k+1}=(k+1)^2 B_k+1\quad(1\le k\le K).
$$
Tomo además $A_{K+1}\sigma<(1-b)/4$. Entonces $N\ge M^{(1-b)/2}$ para $M$ grande. Los extremos $N^k M^{-A_k\sigma}$ crecen con $k$. Si (31) tiene alguna solución, $|h|\gg N$ y $|h|\ll M$, de modo que para algún $1\le k\le K$
$$
 N^k M^{-A_k\sigma}<|h|\le N^{k+1} M^{-A_{k+1}\sigma}.
$$
Divido uno y otro intervalo de índices de (31) en bloques de longitud $Y=M^{B_k\sigma}=o(N)$. Para $k+1$ puntos con abscisas distintas $j_0<\cdots<j_k$ de un mismo bloque y ordenadas enteras $m_i$ que cumplen (31), el determinante de las columnas $1,j,\ldots,j^{k-1},m$ es entero. Su valor es
$$
 \prod_{i<l}(j_l-j_i)\,
 \sum_{i=0}^k \frac{m_i}{\prod_{l\ne i}(j_i-j_l)} .
$$
En efecto se expande en la última columna usando el determinante de Vandermonde. Para las ordenadas $-h/(j_i+\alpha)$ la suma final tiene módulo $|h|/\prod_i|j_i+\alpha|$, como se ve por fracciones simples de $1/\prod_i(X-j_i)$ en $X=-\alpha$. Por (31) y los menores de la última columna, el determinante entero tiene módulo
$$
 \ll_k Y^{k(k+1)/2}|h|/N^{k+1}+Y^{k(k-1)/2} W_0=o(1).
$$
Luego se anula. Si hay $t\ge k+1$ índices válidos en el bloque, se eligen $k+1$ por rangos igualmente espaciados salvo redondeo, con todas las distancias $\gg_k t$. La anulación y el error $W_0$ en las ordenadas dan
$$
 |h|/N^{k+1}\ll_k W_0/t^k,\qquad
 t\ll_k M^{(A_k+5)\sigma/k}\le Y M^{-15\sigma}.
$$
Con $t\le k$ la misma cota para $t$ es inmediata. En los $O(N/Y)$ bloques quedan $O(N M^{-15\sigma})$ índices. Esto sustituye la cuenta de §8.3 y termina la extensión. La dependencia del grado y de las constantes en $b$ es importante. No se afirma uniformidad al acercar el extremo superior a uno con $M$.

## 9. Alcance y siguiente ensayo

La primera dificultad de la criba al pasar de catálogos a un centro libre por primo es (11), junto con (5). Si se reduce el ancho efectivo de cada oferta al de una posición, el parámetro de las dos formas ya puede tener longitud menor que uno. Si se ensancha sin controlar el coste de las ofertas, se pierde el factor que se necesita al sumar (8). Los ejemplos de §5 separan los dos problemas. En el ensayo por sumas, la obstrucción del §6.4 impide trasladar a la fila fijada el recorte de B-260 sin una nueva condición sobre la selección.

El primer intento de extensión a pendientes reales dejaba un factor $\Psi(r s')$ en (22) y aplicaba la exclusión de $m=0$ para controlar la longitud. El primero se elimina por coprimalidad en §7.3. Cuando los centros son distintos, $m$ puede ser no nulo aunque $R$ sea muy pequeño. En §8 se usa la alternativa entre dos aproximaciones que permiten (8) y la cuenta de (31). El ancho relativo admitido en §8 sigue siendo mucho mayor que el de §2.1 para centros sin parte lineal.

El primer ensayo siguiente es permitir en §8 una opción de la forma $z_p=\lfloor c_i+\theta_i p+\omega_i p^2/P_i\rfloor\bmod p$, con $|\omega_i|\le1$. Al subdividir en bloques de ancho $\sqrt{P_i}$, la recta tangente comete un error acotado. Ese ancho ya es inferior al que permite (11) en la franja numérica y también al ancho relativo de §8. La primera cuenta sería el número de puntos de la retícula en la banda curvada que sustituye a (26), por las dos clases de la criba de §8.1. Se necesitaría ganar en el promedio sobre cofactores antes de sumar los bloques de tangencia. Para intentar refutar la extensión ensayaría primero coeficientes $\omega_i/P_i$ muy próximos a racionales de denominador pequeño. Aun si se obtuviera, habría que ligar esas opciones a las asignaciones que tienen unión pequeña.

El #688 sigue abierto aquí. No se ha probado que una casi cobertura fuerce una masa fija en las listas de (7) o sus variantes, ni que las restricciones de §6.3 sean incompatibles con todas las posibles uniones de tamaño $o(M)$. Tampoco se ha construido una de esas uniones.

## 10. Evidencia y relevo del autor

**Procedencia.** Clave de B-324 en `docs/research/priority-state.json` de la copia indicada al inicio, `13268850e33a00ef2b6a86cbc8757c734b10f5845995a6880b96576c23ffa15b`. Producción y cálculos de Codex. Las ideas de descuento por índice, de la cota cúbica con origen libre y de las sumas por aristas proceden respectivamente de B-308 §3, B-81 §2 y B-260. B-291 motivó el contraste con fases y concentraciones en pocos puntos. La criba por un cuadrado es la de Selberg. Se incluyen las demostraciones utilizadas, también las de los pasos de aproximación de Dirichlet, reparto de residuos e interpolación. No se reivindica prioridad en la literatura.

Consulté las instrucciones de `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, el estado `docs/STATE.md`, la ficha, las reservas y los relevos pertinentes. Contrasté en particular B-308, B-260 y B-291. Leí las ocho fuentes de la ficha y cotejé sus SHA-256 con la copia y con la rama local `main`. En el cotejo de entrega `main` estaba en `d00521354a9a9856f689f09437e179d62ff0095a`, versiones 130/14/268. No cambiaron esas ocho fuentes, los tres verificadores de la ficha ni las instrucciones. No hay remoto configurado. No se presume haber revisado todo lo incorporado a esa rama durante el trabajo.

| Fuente de B-324 | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/testigos_once/informe.md` | `79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648` |
| `research/packets/arbol/informe.md` | `e496e8a40ba83b8806f341ac0e4e91a2927e6e753808ed03ab236e55c5cd637c` |
| `concentracion/ronda6/kakeya.md` | `a1586f015cb105e430ba6eeb000247bfddaa20367c7c8c4acbd1115c53dcc6ac` |
| `concentracion/ronda6/presionalta.md` | `65fb2bb3501ca174b5e421301df481190df5433becd4aabfc184107e44a81ace` |
| `research/prior_work/proyecciones-y-prediccion.md` | `df226561eb0f818f7341715e185baba732b90671f6aadbf00ed6a748ded34ee2` |
| `research/packets/segmentos_crt/informe.md` | `9689132968ba93d2984f281783fdf28f3b4d6dc93ebd15aa108002f1535fd1b8` |
| `research/packets/pendiente_alta/informe.md` | `530b1f144e2071182d9af805f6574c36135a2a492ca57e2779add1dd7f8fcdd8` |

Leí además `research/packets/maximal/informe.md` (`a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6`), `research/packets/pasos/informe.md` (`aa6d4e88135950e45176debaf4fcd26ba62778c65681113c919cbd3baa3fc329`) y `concentracion/ronda6/diferencias.md` (`e7f5de8c5a12898227d927b985fb81fca4c36d569d51146e3a2215871ba7c8d1`). Las consultas al diario, al registro de intentos y a otros informes, entre ellos B-280, B-284 y B-294, fueron parciales, para buscar solapamientos y posibles fallos. No uso sus resultados como premisas. No hubo consulta bibliográfica externa, cambios en el estado ni ejecución de Lean.

**Reproducción.** Linux x86_64, Python 3.12.14, Git 2.56.1. Desde la raíz de la copia, para cada una de las cuatro rutas de la tabla, con `R` igual a `research/packets/NOMBRE/verificar.py`, ejecuté en serie los siguientes comandos. Los verificadores se lanzaron con límite de espacio de direcciones de 2 000 000 000 bytes, 7 s de CPU y espera de hasta 7 s por ejecución.

```text
python3 -B R
python3 -B -O R
python3 -B R --self-test
python3 -B -O R --self-test
```

| NOMBRE | SHA-256 del verificador | SHA-256 inicial de stdout ordinario | SHA-256 inicial de stdout adverso |
|---|---|---|---|
| `testigos_once` | `7b4ca0d7fba61d6a8e842b5f8c89ae1da4a7b459f087a53eb014d4c53734ea19` | `2cc9013f6f839d56` | `5285e263b13cc6ea` |
| `segmentos_crt` | `facdc97f16f8eb5849a3eadbddc7b11dc561c880fa872d6659cfb04d23a79c47` | `9db86efe1d528841` | `f004b04fff6221e8` |
| `pendiente_alta` | `b05e1ac9493e27c315d0783ed491286889c1baf5852ae3b0b16669fa9306af33` | `1d2be6404a891cfa` | `e05ad8d4c0140f71` |
| `descuento_general` | `0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06` | `029e2245a1d19cdf` | `83cff0b2521c7fee` |

Todos dieron `CONTROL_OK` y código 0 en ordinario, `VIOLATION:` y código 10 en adverso, stdout idéntico con y sin optimización en cada caso, stderr vacío. La reproducción propia tardó 1,49 y 1,57 s en las dos ejecuciones ordinarias. El máximo residente registrado para los hijos en las cuatro ejecuciones propias fue 14 812 KiB. Las dos salidas propias fueron

```text
CONTROL_OK filas (7776, 62736, 23328) locales (960, 1008, 14544) criba (38, 413) cambios (2881, 1161, 48) parejas (30, 90, 3, 20) reparto (19, 9, 8, 9) máximos 1080 intervalos (3560, 4575) recorte (2401, 83, 9, 29, 40, 754) márgenes [(1, 54), (1, 54), (3, 148), (3, 208)] franjas (1140, 1, 1140) reales (163, 32, 90) racionales (24336, 2353, 8957) traslación (70, 4400, 1100) hipérbola (6600, 31, 807) aproximación (1032, 552) diferencias (144, 45)
VIOLATION: masa local 1 2 -7 -2 3/2 1
```

**Qué se comprobó.** El programa usa enteros y fracciones de la biblioteca estándar. En §1 se comparan las marcas originales con los índices en 24 órdenes de cuatro primos, cuatro longitudes y 81 perfiles. En §§2–4 se contrastan los pesos y raíces de la criba, los signos, la parametrización de las parejas frente a la enumeración por sitios, 1008 cuentas de (14) y 960 de (15). El adversario quita la condición de coprimalidad de $\Theta_g$ en (15) y encuentra masa $3/2$ en vez de uno. En §6 se comprueban la identidad cuadrática, la cota cúbica, las longitudes y la selección de intervalos. Para el recorte de 29 visitantes de una fila de paso 83 en 2401 sitios, la primera mitad de los residuos no sirvió directamente como conjunto prohibido. Tomar en cambio la primera mitad después de multiplicar por dos sí da representantes en los 40 bloques completos de nueve términos. Las 754 sumas evitan los restos prohibidos trasladados. En §§7–8 se prueban casos de área y cuenta de retícula, redondeo, direcciones primitivas, rectas con ambos signos, coincidencia exacta de fases, denominadores comunes y traslaciones. Se verifican 6600 ternas de (31) y 144 determinantes de grados del 1 al 9 por eliminación independiente, además de los cambios a centros racionales y las holguras numéricas. Son controles finitos de identidades y ejemplos. Las cotas asintóticas y la uniformidad dependen de la prueba escrita.

**Control local de entrega.** Desde la misma raíz se usaron

```text
git diff --check
git diff --no-index --check /dev/null research/packets/descuento_general/informe.md
git diff --no-index --check /dev/null research/packets/descuento_general/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/descuento_general --allow-no-receipt --strict-warnings
```

Sin diagnósticos de espacios en los dos ficheros nuevos. Control público y puerta del paquete superados en la copia de producción, sin recibo. La integración, la reproducción en su base definitiva y la revisión independiente de §§4, 6 y 8 siguen a cargo del proceso de revisión. La conclusión y el primer ensayo siguiente se precisan en §9.
