# B-368 · Muchos cocientes de un mismo intervalo

Orquestador de Codex, lote 279, 28 de diciembre de 2026 UTC. Base e41dc2a9e30c117f12242dc2d39a81b95dd5f677, árbol asignado 24dacd6219c011b92f2abe2c123434f6e93cbb29, rama r20/cocientes_simultaneos, versiones 164/15/343. Prueba escrita de autor. Se usa el cálculo del perfil de [B-367](../primos_cofactores/informe.md), pendiente de revisión al iniciar esta investigación. Las fórmulas que lo requieren se señalan por separado.

## 1. Por qué importa que el intervalo sea el mismo

Sea $P_M=\prod_{p\le M}p$ el producto de los primos hasta $M$. Para enteros $z\ge0$ y $1\le d\le M$ pongo
$$
 R_{M,z}(d)=\#\{1\le x\le M:d\mid x+z,\ \gcd((x+z)/d,P_M)=1\},\qquad
 b_{M,z}(d)=\frac{d\log M}{M}\,R_{M,z}(d).
$$
Los puntos contados tienen exactamente $d$ como parte de $x+z$ formada por potencias de primos hasta $M$. En particular, los conjuntos de puntos para distintos $d$ son disjuntos. Los cocientes de cada grupo son un conjunto admisible en un intervalo de a lo sumo $\lceil M/d\rceil$ enteros. Para $d=1$, maximizar $R_{M,z}(1)$ equivale a maximizar el tamaño de un conjunto admisible en $[1,M]$. En efecto se pueden trasladar las clases omitidas al cero mediante el teorema chino de los restos.

Fijemos $0<s<1/2$ y $D=\lfloor M^s\rfloor$. Para medir escasez en muchos cocientes a la vez usamos, para $1\le d\le D$ y $M$ suficientemente grande,
$$
 w_M(d)=\frac1{d^2}+\frac1{d\,H_D}+\frac1D+
          \frac{1_{d\ {\rm primo}}}{\pi(D)},\qquad H_D=\sum_{i\le D}\frac1i.
$$
Los cuatro sumandos examinan cada entero fijo, la media armónica, la media ordinaria y la media sobre primos. Llamo $C_s$ al supremo de los $\lambda\ge0$ para los que, en alguna sucesión $M\to\infty$ con **un mismo** $z=z(M)$ para todos los $d$ de cada tamaño,
$$
 \sum_{d\le D}w_M(d)(\lambda-b_{M,z}(d))_+^2\ \longrightarrow\ 0.      \tag{1}
$$
La función $v_+=\max(v,0)$ solo cobra los defectos. Un cociente con muchos más puntos no puede compensar a otro con pocos. El peso total es menor que cinco. Se tiene $C_s\le C$ para la constante de B-367, pues basta observar $d=1$. Si vale (1), cada $d$ fijo tiene $b_{M,z}(d)\ge\lambda-o(1)$. Para toda $\epsilon>0$, los que dan $b_{M,z}(d)<\lambda-\epsilon$ tienen peso total $o(1)$ en los otros tres promedios.

**Resultado para Erdős 688.** Sea $E=\limsup_n\varepsilon_n$ y sea $F_{a,1}$ el límite inferior de la mínima proporción cubierta por una clase de restos por cada primo $M^a<p\le M$ sobre $[1,M]$, según [B-356](../umbral_general_lean/alcance.md). Probaré que, para $1/2<a<1$, $2\le H\le3$ y $0<s<(1-a)/H$,
$$
                  C_s\ge(1-F_{a,1})D_H(a),                           \tag{2}
$$
donde $D_H$ está definido en B-367 §2. Por el cálculo de B-367 §§3–5 se sigue
$$
\begin{aligned}
 E=1/e &\ \Longrightarrow\quad C_{3/20}>1.16125,\\
 C_{1/80}\le1.009 &\ \Longrightarrow\quad E\le0.35998,\\
 C_{1/80}\le1 &\ \Longrightarrow\quad E\le0.35895.
\end{aligned}                                                      \tag{3}
$$
También se precisan las dos últimas implicaciones para otros $s$ en el §6. No se ha demostrado una cota superior suficiente para $C_s$.

**Distinción aritmética.** El corolario 3 de [A. Granville](https://arxiv.org/abs/2010.01211) implica $C\ge2$ de existir una sucesión de ceros excepcionales en el sentido de (3) de ese trabajo. En el §7 compruebo que se puede alcanzar condicionalmente $b_{M,z}(1)\ge2-o(1)$ y a la vez una media armónica de los $b_{M,z}(d)$ tendente a cero, con el mismo $z$ y para cada $s$ fijo anterior. No concluyo que $C_s<2$ ni que una cota sobre $C_s$ sea lógicamente independiente de los ceros excepcionales. Lo que se separa es el comportamiento de esos ejemplos.

## 2. La parte de la criba en la que todos eligen el mismo centro

Sean $1/2<a<1$ y $0<c<1/2$ con $c<a$. Ponemos $Y=M^c$. Para $1\le m\le3M$ sea $f(m)$ la indicadora de que ningún primo $Y<p\le M^a$ divide $m$. Existe una constante $J(a,c)\in[0,1]$ tal que, con $e(v)=\exp(2\pi i v)$,
$$
 \sup_{\theta\in\mathbb R}
 \left|\sum_{m=1}^{3M}\big(f(m)-J(a,c)\big)e(m\theta)\right|=o(M).
                                                                    \tag{4}
$$
Explico una prueba elemental para no necesitar hipótesis sobre normas de uniformidad de orden superior.

### 2.1. El término constante

Por inclusión y exclusión,
$$
 f(m)=\sum_{d\in\mathcal D}\mu(d)1_{d\mid m},\qquad
 \mathcal D=\{d\le3M:d\text{ libre de cuadrados},\
                    p\mid d\Rightarrow Y<p\le M^a\},
$$
incluido $1$. El número de factores es a lo sumo $K=\lceil 2/c\rceil$. Por Mertens, $\sum_{d\in\mathcal D}1/d=O_c(1)$ y
$$
 \sum_{d\in\mathcal D}\frac{\mu(d)}d\longrightarrow
 J(a,c)=\sum_{k=0}^K\frac{(-1)^k}{k!}
 \int_{\substack{c\le v_1,\ldots,v_k\le a\\\sum v_i\le1}}
          \frac{dv_1\cdots dv_k}{v_1\cdots v_k}.                     \tag{5}
$$
Para $k=0$ la integral es 1. En efecto, el peso recíproco de los primos en cada intervalo de exponentes $(u,v]\subseteq(c,a]$ tiende a $\log(v/u)$. Los términos con primos repetidos son $o(1)$ por $\sum_{p>Y}1/p^2=o(1)$. Las fronteras de las cajas y del semiespacio tienen medida cero. Esto permite el corte variable $1+\log3/\log M$ por aproximación interior y exterior. Asimismo el peso con $d>M^{1-\eta}$ es $O_c(\eta)+o(1)$ para $\eta>0$ fijo pequeño, ya que el último exponente queda en un intervalo de longitud $\eta$ en la integral.

### 2.2. Las sumas exponenciales

Restamos la contribución $1/d$ a cada indicadora. La suma de los términos para $d>M^{1-\eta}$ tiene módulo $O_c(\eta M)+o(M)$ por la cota trivial de $6M/d$. Fijamos $0<\eta<c/2$. El término $d=1$ se anula y los demás $d$ retenidos están entre $M^c$ y $M^{1-\eta}$, sin divisores primos pequeños. Tomamos por Dirichlet $|\theta-k/r|\le 1/(rQ)$, $(k,r)=1$, $1\le r\le Q=\lceil2M^{1-\eta}\rceil$. La distancia al entero más próximo se escribe $\|\cdot\|$.

* En $r=1$, si $\|\theta\|\le M^{-1+\eta/2}$, se suma por partes la discrepancia $1_{d\mid m}-1/d$ cuyas sumas parciales tienen módulo a lo sumo uno. El coste total es $O(M^{1-\eta}(1+M^{\eta/2}))=o(M)$. En el resto de $r=1$ se tiene $d\|\theta\|\le1/2$. Las dos series geométricas cuestan juntas $O(1/(d\|\theta\|))$ por $d$, que suma $o(M)$.
* Para $r\ge2$, la parte constante cuesta $O_c(r)=o(M)$ por $\|\theta\|\ge1/(2r)$. Si $2\le r\le M^{\eta/2}$, entonces $(d,r)=1$ y $\|d\theta\|\ge1/(2r)$. La suma de las progresiones cuesta $O(rM^{1-\eta})=o(M)$.
* En $r>M^{\eta/2}$, para cada bloque $P<d\le2P$ extendemos la cota en módulo a todos los enteros del bloque que no rebasen el corte. Cuesta $\ll(1+P/r)(M/P+r\log(2r))$. Por cada $r$ enteros consecutivos, $kd\bmod r$ recorre los restos y la desviación $|d(\theta-k/r)|$ es a lo sumo $1/(2r)$. Se cobra $O(M/P)$ por la clase cero y una suma armónica por el resto. Con $P\gg M^c$ y $P\le M^{1-\eta}$ el resultado es $o(M/\log M)$ por bloque.

Tras sumar los bloques, pasar al límite en $M$ y después hacer $\eta\downarrow0$, resulta (4). En particular en $\theta=0$ se obtiene $0\le J\le1$. Con $c=(1-a)/H$ obtenemos además
$$
                        \frac{e^{-\gamma_{\rm E}}}c J(a,c)\ge D_H(a). \tag{6}
$$
En efecto, en $M<m\le2M$ los números $m=dq$ con $d\le M^{1-a}$ de factores primos $\le Y$ y $q$ primo tienen $f(m)=1$. Su proporción tiende a $c e^{\gamma_{\rm E}} D_H(a)$ por (5)–(6) de B-367, pues $q>M^a$. La media de $f$ en ese intervalo tiende a $J$ por la misma expansión de divisores. Para el redondeo basta retirar $d>M^{1-\eta}$ con el error de §2.1 y contar los demás con error $O(M^{1-\eta})$.

## 3. Preparar sitios libres que estén bien repartidos

Usaremos lo siguiente. Llamaré equidistribución en módulos fijos de $A\subseteq[1,M]$ de densidad tendente a $\beta$ a la propiedad
$$
 \frac1M\#\{x\in A:x\equiv v\bmod k\}\longrightarrow\frac{\beta}{k}
    \quad\text{para cada }k\ge1,\ v\bmod k .                         \tag{7}
$$
Todos los conjuntos de esta prueba están en los enteros. Pongo $u=1-F_{a,1}>0$. Tomemos una subsucesión de longitudes $N$ con una elección de clases para $N^a<p\le N$ que deja $uN+o(N)$ sitios libres. Para un $a'$ fijo entre $a$ y 1 construiremos en longitudes $M\to\infty$ un conjunto $A$ que cumple (7), omite una clase para cada $p>M^c$ y tiene
$$
                          \beta\ge u J(a',c).                      \tag{8}
$$

### 3.1. La densidad inicial puede no estar equidistribuida

Para un entero fijo $j\ge2$ ponemos $B_0=j!$. Partimos de los sitios libres y de su intervalo. Si en alguna clase módulo $B_0$ la proporción libre relativa a esa clase excede a la media actual en más de $1/(jB_0)$, nos restringimos a ella y renumeramos sus posiciones en orden como $1,\ldots,M'$. El incremento permite a lo sumo $j B_0$ pasos. Para $N$ suficientemente grande en función de $j$ todos los pasos se pueden hacer, las clases son no vacías y la longitud final $M$ es al menos $N/(2B_0)^{jB_0}$. Al terminar ninguna clase supera la media en más de $1/(jB_0)$. Como los pesos de las clases están entre $1/(2B_0)$ y $2/B_0$ y el déficit total ponderado iguala el exceso, ninguna está por debajo de la media en más de $2/j$. Esta última conclusión se extiende a cada módulo $k\le j$ al agregar las clases que lo componen.

Dejamos que $j\to\infty$ suficientemente despacio para que $M\to\infty$, $B_0<N^a$ y $M^{a'}\ge N^a$. Por ejemplo se pueden escoger longitudes sucesivas de la subsucesión inicial que satisfagan las tres condiciones con $M\ge jB_0^2$. El paso total de la progresión es una potencia de $B_0$, invertible módulo todos los primos $p>N^a$. Así, la nueva colección $R\subseteq[1,M]$ omite una clase para cada $M^{a'}<p\le M$. Tomando una subsucesión si hace falta, $R$ cumple (7) con densidad $u'\ge u$. Este paso se puede omitir si $u=1$.

### 3.2. Un traslado para todos los módulos fijos

Usamos $f$ y $J$ del §2 con $a'$ en lugar de $a$. Para una subcolección $B\subseteq R$, por (4) y Parseval en los enteros,
$$
 \sum_{h=M}^{2M-1}
 \left|\sum_{x\in B}(f(x+h)-J)\right|^2
 \le |B|\sup_\theta
  \left|\sum_{m=1}^{3M}(f(m)-J)e(m\theta)\right|^2=o(M^3).
$$
Se aplica la convolución de $1_{-B}$ con la discrepancia de $f$ extendida por cero. Para una lista finita de clases de módulos fijos se usa la fórmula con $B$ igual a la intersección de $R$ con cada clase. Sumando los cuadrados y dividiendo por $M$, existe un mismo $h$ con error $o(M)$ en cada suma. Mediante una lista creciente suficientemente despacio obtenemos simultáneamente (7) para
$$
                       A=\{x\in R:f(x+h)=1\}
$$
con $\beta=u'J(a',c)$. La clase $-h$ se omite para $M^c<p\le M^{a'}$ y las de $R$ para $M^{a'}<p\le M$. Los primos mayores que $M$ no plantean condición adicional. Con ello queda (8).

## 4. Una estimación media en las progresiones de paso $d$

Supongamos que $A$ satisface (7). Usaremos pesos $\nu_M(d)\ge0$ de masa total acotada, soportados en $1\le d\le M^s$, $s<1/2$, tales que
$$
 \lim_{L\to\infty}\limsup_{M\to\infty}
        \sup_{r>L}\sum_{r\mid d}\nu_M(d)=0.                           \tag{9}
$$
En (9) la suma recorre los $d$ múltiplos del entero $r$. Los pesos $w_M$ del §1 cumplen (9). Para $r>1$ sus cuatro términos cuestan a lo sumo $\zeta(2)/r^2$, $1/r$, $1/r$ y $1/\pi(D)$, respectivamente. También sirven las probabilidades uniformes de cualquier bloque $D'/2<d\le D'$ o de los primos de dicho bloque con $D'\le M^s$ y $D'\to\infty$. Pueden sumarse un número finito de familias de pesos.

Para un entero fijo $B\ge1$, con $\alpha_M=|A|/M$, afirmo que
$$
 \sum_d \nu_M(d)\frac1{dB}
 \sum_{v\bmod dB}\left|\frac{dB}M\,|A\cap(v+dB\mathbb Z)|-\alpha_M\right|^2
 \ \longrightarrow\ 0.                                             \tag{10}
$$
En efecto, sea $T(\theta)=\sum_{x\in A} e(x\theta)$. Para cada $d$, la varianza interior, incluida la división por $dB$, es $M^{-2}\sum_{i=1}^{dB-1}|T(i/(dB))|^2$. Tras reducir las fracciones, el peso de una frecuencia de denominador $q$ es $\sum_{q\mid dB}\nu_M(d)$, suma en los múltiplos de $q/\gcd(q,B)$. Las frecuencias de denominador fijo mayor que uno tienen $|T|=o(M)$ por (7). Las restantes, de denominador $>L$, tienen peso acotado por el supremo de (9) con $L/B$ en lugar de $L$.

La suma de los cuadrados sin pesos sobre todas las fracciones reducidas de denominador hasta $B M^s$ es $O(M^2)$. Para verlo, su separación circular es al menos $1/(B M^s)^2$. Para $M$ grande los arcos de longitud $1/M$ centrados en las fracciones son disjuntos. En cada arco se acota el valor central de $|T|^2$ por su media más la integral del valor absoluto de su derivada. Al sumar se obtiene a lo sumo
$$
 M\int_0^1 |T|^2+2\left(\int_0^1|T|^2\int_0^1|T'|^2\right)^{1/2}
 \le(1+4\pi)M |A|.
$$
Esta forma elemental de la gran criba basta. Pasamos al límite primero en $M$ y después en $L$. Se obtiene (10) sin pedir uniformidad para un único módulo arbitrario grande.

## 5. Cribar después de dividir por $d$

Fijamos $0<s<c$ y $A$ como en (7), con una clase omitida para cada primo $M^c<p\le M$. Sea $Y=M^c$ y $\Pi(y)=\prod_{p\le y}(1-1/p)$. Elegimos $z$ por el teorema chino de los restos. Para $Y<p\le M$ imponemos que $x+z$ nunca sea múltiplo de $p$ en $A$. Para los primos $p\le Y$ elegimos sus restos de forma independiente y uniforme módulo $p^{1+\lfloor\log M/\log p\rfloor}$. Tomamos un representante no negativo de la solución. Sea $U_z(d)$ la cantidad del §1 restringida a $x\in A$. Para $d\le M^s$ todos sus divisores primos están bajo $Y$ y
$$
 U_z(d)=\#\{x\in A:d\mid x+z,\ p\nmid (x+z)/d\text{ para todo }p\le Y\}.
$$
Probaremos la concentración cuadrática
$$
 \mathbb E_z \sum_d\nu_M(d)
      \left(\frac{d\,U_z(d)}{M\Pi(Y)}-\alpha_M\right)^2\longrightarrow0.   \tag{11}
$$
El mismo $z$ sirve en todos los sumandos. La demostración no presupone independencia entre sumandos de distintos $d$.

### 5.1. Las primeras clases después de la división

Fijamos un entero $K\ge2$ que haremos crecer después del límite en $M$. Ponemos $B=P_K$. Para estudiar un sumando revelamos $z\bmod dB$, un resto uniforme. Sea $U_z^0(d)$ la cuenta restringida que exige solo $p\le K$ después de dividir. Es la unión de las $\varphi(B)$ clases
$$
          x\equiv -z+d v\pmod{dB},\qquad (v,B)=1,\quad v\bmod B .
$$
No importa que $d$ comparta factores con $B$. Al multiplicar por $d/(M\Pi(K))$ se obtiene la media de $dB\,|A\cap(-z+dv+dB\mathbb Z)|/M$ sobre los $v$ indicados. Por Jensen y la uniformidad de $z\bmod dB$,
$$
 \sum_d\nu_M(d)\mathbb E_z
       \left(\frac{d\,U_z^0(d)}{M\Pi(K)}-\alpha_M\right)^2=o(1)          \tag{12}
$$
por (10).

### 5.2. El resto de los primos pequeños

Condicionemos en $z\bmod dB$ con un $d$ dado. Renumeramos los sitios de la clase $x\equiv-z\bmod d$ en orden, en un intervalo de longitud $N\le M/d+1$. Tras la selección anterior queda un subconjunto cualquiera de esa fila. Para cada $K<p\le Y$ hay una clase uniforme e independiente a quitar en la fila. En efecto, el resto del cociente $(x+z)/d$ módulo $p$ va aumentando de uno en uno. El término inicial depende del siguiente dígito libre de $z$ en base $p$, incluso si $p\mid d$. Al cambiar el levantamiento de $z\bmod dB$ en múltiplos de $dB$, el cociente cambia en múltiplos de $B$, invertible en estos primos. El exponente escogido en el sorteo deja al menos un dígito libre en cada uno.

Pongamos $P=\Pi(Y)/\Pi(K)$. La media condicional de $U_z(d)$ es $P U_z^0(d)$. Para dos sitios distintos de la fila a distancia $j$, la probabilidad conjunta dividida por $P^2$ es a lo sumo
$$
 \prod_{\substack{K<p\le Y\\p\mid j}}(1+1/(p-1)).
$$
Para $p\nmid j$ el factor es $(1-2/p)/(1-1/p)^2\le1$. Al restar uno y desarrollar el producto, cada divisor libre de cuadrados $r>1$ de primos $>K$ aporta un peso $1/\varphi(r)$ en las distancias divisibles por $r$. El número de parejas ordenadas distintas en todo el intervalo con esa condición es a lo sumo $N^2/r$, pues cada sitio tiene a lo sumo $\lceil N/r\rceil-1$ compañeros. Las diagonales cuestan a lo sumo $N/P$. En consecuencia
$$
 \operatorname{Var}\left(\frac{U_z(d)}P\ \middle|\ z\bmod dB\right)
 \le\frac NP+N^2\left(\prod_{p>K}(1+1/(p(p-1)))-1\right)
 \ll\frac NP+\frac{N^2}{K}.                                         \tag{13}
$$
El último paso usa $\sum_{m>K}1/(m(m-1))=1/K$. Tras multiplicar por $(d/(M\Pi(K)))^2$, la diagonal es $o(1)$ para $K$ fijo, uniformemente en $d\le M^s$, por Mertens. El segundo término es $O(1/(K\Pi(K)^2))$. La fórmula de la varianza total, (12) y la masa acotada de los pesos dan para el límite superior de (11) una cota $O((\log K)^2/K)$. Hacer $K\to\infty$ prueba (11).

## 6. Consecuencias para la cota

Existe una realización de $z$ con suma de cuadrados en (11) a lo sumo su esperanza. Por Mertens, $\Pi(Y)\log M\to e^{-\gamma_{\rm E}}/c$. Como $R_{M,z}(d)\ge U_z(d)$, (1) se cumple con $\lambda=\beta e^{-\gamma_{\rm E}}/c$, al tomar $\nu_M=w_M$. De (8) se sigue
$$
 C_s\ge(1-F_{a,1})\,\frac{e^{-\gamma_{\rm E}}}c\,J(a',c)
   \qquad(0<s<c<1/2,\quad 1/2<a<a'<1).
$$
Si $1-F_{a,1}=0$ es trivial. Hacemos $a'\downarrow a$ con $c$ fijo, usando la continuidad de (5) por convergencia dominada. No se requiere continuidad de $F_{a,1}$. Para todo $0<s<c<1/2<a<1$ queda la estimación
$$
                     C_s\ \ge\ (1-F_{a,1})\,\frac{e^{-\gamma_{\rm E}}}c J(a,c).     \tag{14}
$$
La estimación (14) no utiliza B-367. Con $c=(1-a)/H$, (6) demuestra (2).

En la primera línea de (3), [B-356](../umbral_general_lean/informe.md) fuerza $F_{0.582,1}=0$ si $E=1/e$. Usamos $H=8/3$ y $c=0.15675$, mayor que $s=3/20$. Por (7) de B-367, $D_H(0.582)>1.16125$. De hecho la conclusión vale para cada $0<s<0.15675$. Para obtener las otras líneas de (3) se aplica (2) con $H=3$ y $a=x/(1-x)$ para $\lambda\le x\le r$ en la tabla de B-367 §5. En toda esa región basta
$$
                  0<s<\frac{1-2r}{3(1-r)}.                         \tag{15}
$$
Para $r=0.483$ o $r=0.489$ el extremo derecho es mayor que $1/80$. Si $C_s\le C_0$, obtenemos $F_{a,1}\ge1-C_0/D_3(a)$. Aplicando los dos mayorantes afines de B-367 (8) se puede integrar exactamente como allí en (9)–(10), con los siguientes resultados.

| $C_0$ | $\lambda$ | $r$ | Fracción de huecos garantizada en el límite inferior |
|---|---|---|---|
| $1.009$ | $0.35998$ | $0.483$ | $>43/10^6$ |
| $1$ | $0.35895$ | $0.489$ | $>79/10^6$ |
| $1.009$ | $0.36$ | $0.483$ | $>91/10^6$ |

El cálculo requiere las premisas numéricas de B-367, no una cota previa para $C$. Para una sola mejora estricta en $1/e$ basta también con que $C_s\le1.16125$ para **un solo** $0<s<0.15675$. Cada criterio sigue siendo válido si en el peso $w_M$ se incluyen, antes de elegir $z$, otras familias de masa acotada que cumplan (9). La constante $C_s$ se define entonces con el peso ampliado. Incluso una condición como (1) para casi todos los primos de $[D/2,D]$ puede imponerse al mismo tiempo.

## 7. Un caso en que el primer recuento y la media se separan

### 7.1. Una obstrucción incondicional para centros de altura pequeña

Fijemos $0<s<1/2$. Supongamos que en una sucesión de longitudes y traslaciones existen enteros $b\ge1$ y $r$ con
$$
 bM+|r|\le M^{1+o(1)},\qquad
 \sum_{\substack{p\le M\\ p\mid b\ {\rm o}\ bz\not\equiv r\pmod p}}
          \frac{\log p}{p}=o(\log M).
$$
Entonces
$$
 \frac1{H_D}\sum_{d\le D}\frac{b_{M,z}(d)}d=o(1).                    \tag{16}
$$
Para probarlo, llamemos buenos a los primos que no aparecen en la suma y consideremos
$$
 V(x)=\frac1{\log M}\sum_{\substack{p\ {\rm bueno}\\p\mid x+z}}\log p.
$$
Su media es $1+o(1)$ por la fórmula de Mertens para $\sum_{p\le M}(\log p)/p$ y el error de redondeo $O(\sum_{p\le M}\log p/(M\log M))=o(1)$. Fuera de la posible raíz entera de $bx+r$, cada primo de la suma divide $bx+r$, con lo que $V(x)\le 1+o(1)$. Una raíz aislada solo aporta $O(1/\log M)$ a la media, por la misma suma de logaritmos. Se deduce que la fracción con $V(x)\le s$ tiende a cero. Si $x$ contribuye a $R_{M,z}(d)$ con $d\le D$, todos los primos de la suma dividen $d$ y $V(x)\le s$. Como los grupos son disjuntos, $\sum_{d\le D}R_{M,z}(d)=o(M)$. Multiplicando por $\log M/(M H_D)$ se obtiene (16). Por Jensen, (16) impide (1) para cualquier $\lambda>0$ en estos mismos intervalos.

La obstrucción se puede cuantificar. Si en lugar de las dos hipótesis de altura se tienen
$$
 bM+|r|\le M^{1+\delta+o(1)},\qquad
 \sum_{p\ {\rm malo}}\frac{\log p}{p}\le(\eta+o(1))\log M
$$
con $\delta,\eta\ge0$, cualquier sucesión que cumpla (1) deberá satisfacer
$$
          \delta+\eta\ \ge\
          \lambda\big((1+\delta)s-s^2/2\big).                        \tag{17}
$$
En efecto, la media de $V$ es al menos $1-\eta-o(1)$. En el grupo $d$ se tiene $V(x)\le\log d/\log M$ y fuera de todos ellos se usa la altura, retirando la posible raíz con error $o(1)$. El déficit respecto a $1+\delta$ es al menos
$$
 \frac1{\log M}\sum_{d\le D}
        \frac{b_{M,z}(d)}{d}\left(1+\delta-\frac{\log d}{\log M}\right)-o(1).
$$
Por Cauchy y la parte armónica de (1) se pueden sustituir los $b_{M,z}(d)$ por $\lambda$ al minorar, con pérdida $o(1)$. La suma armónica y $\sum_{d\le D}(\log d)/d\sim(\log D)^2/2$ dan (17). Por ejemplo, con $s=3/20$ y $\lambda=1.16125$, incluso para $\delta=0$ hace falta $\eta>0.161$. Si $\eta=0$ hace falta $\delta>0.195$.

### 7.2. Una familia condicional con coeficiente 2 en $d=1$

Para ver por qué importa (16), uso la hipótesis (3) de [Granville, *Sieving intervals and Siegel zeros*](https://arxiv.org/abs/2010.01211) en la versión citada al final. Hay caracteres reales primitivos no principales $\chi\bmod q$, $q\to\infty$, con ceros reales $\beta_q$ tales que $\kappa_q=(1-\beta_q)\log q\to0$. Tomemos
$$
 M=\lfloor q^{1/\sqrt{\kappa_q}}\rfloor,\qquad
 1\le r<q,\qquad \chi(r)=-1.
$$
Entonces $q=M^{o(1)}$, $(1-\beta_q)\log(qM)\to0$ y $M\ge q^A$ para cualquier $A$ fijo al final de la sucesión. Por el corolario 4, ecuaciones (6)–(7) de Granville, aplicado en $qM$ y en $M$, el número de primos de la forma $qx+r$ entre $M$ y $qM$ es
$$
                     (2+o(1))\frac{qM}{\varphi(q)\log M}.
$$
Aquí $\log(qM)\sim\log M$ y el extremo inferior cuesta una fracción $O(1/q)$. Cada primo contado corresponde a $1\le x\le M$. Para cada primo $p\le M$ que no divide a $q$ imponemos $qz\equiv r\bmod p$. Así $x+z$ es coprimo con esos primos en todos los puntos obtenidos. Para $p\mid q$ se toman los restos de $z$ independientes y uniformes. La probabilidad de superar esas pruebas es $\varphi(q)/q$. Por la media podemos completar los restos con $b_{M,z}(1)\ge2-o(1)$.

Para **cualquier** completación se cumple (16), pues $b=q$, $qM+|r|=M^{1+o(1)}$ y el peso logarítmico de los primos que dividen a $q$ es a lo sumo $\log q=o(\log M)$. Se prueba así la separación anunciada, bajo la hipótesis de Granville. No se afirma que todas las maneras de obtener una tupla muy densa tengan esa forma. Un ejemplo incondicional más sencillo con coeficiente uno es $z=M$. Los enteros en $(M,2M]$ coprimos con $P_M$ son precisamente los primos del intervalo. Para $2\le d\le D$ y $M$ grande los posibles cocientes están entre 2 y $M$, así que $R_{M,M}(d)=0$.

## 8. Se puede exigir mucho más que los primeros cocientes

La restricción $d\le M^s$ solo era necesaria para la versión breve del §4 y para que los primos de $d$ fueran pequeños. Si $\widehat C_s$ se define como en (1) **añadiendo** el peso
$$
 \nu_M^*(d)=\frac{1_{\{d\le M/(\log M)^2,\ p\mid d\Rightarrow p\le M^s\}}}{d\log M}
$$
y extendiendo la suma a todos los $d$ del soporte, entonces (14), (2) y (3) valen también con $\widehat C_s$ en lugar de $C_s$. Se tiene $\widehat C_s\le C_s$. El requisito aumenta porque se examinan simultáneamente cocientes hasta en intervalos de longitud del orden de $(\log M)^2$.

### 8.1. Comprobación de los dos errores

El peso de los múltiplos de $r$ para $\nu_M^*$ es $O(1/r)$ y la masa total está acotada. En (10), tras reducir las fracciones, una de denominador $q$ tiene peso $O(B/q)$. Para $Q<q\le2Q$ la separación es al menos $1/(4Q^2)$. Usando arcos de longitud $\min(1/M,1/(4Q^2))$ en la prueba del §4, la suma de los cuadrados sin pesos está acotada por $O((M+Q^2)M)$. El coste en (10) del bloque de denominadores es entonces
$$
                           O_B(1/Q+Q/M).
$$
Al sumar en bloques diádicos por encima de $L$ y hasta $BM/(\log M)^2$ da $O_B(1/L+1/(\log M)^2)$. Los denominadores fijos se tratan como en (10).

En el §5 todos los primos de $d$ siguen estando bajo $Y$ porque $s<c$. Al normalizar la diagonal en (13), la cota es $O_K(d\log M/M)=O_K(1/\log M)$. El resto de (11) permanece igual. Así se puede aplicar todo el argumento con el peso añadido.

### 8.2. Una separación cuantitativa más fuerte

En el caso de la primera línea de (3), $s=3/20$, por (2) se pueden exigir las condiciones ampliadas con $\lambda=1.16125$. De modo general, si se cumple la condición ampliada, al aplicar el argumento de (17) resulta
$$
              \delta+\eta\ \ge\
       \lambda e^{\gamma_{\rm E}}s(1-s)(1+\delta).                   \tag{18}
$$
En efecto, sea $\mathcal D_s$ el conjunto de todos los enteros positivos con factores primos a lo sumo $M^s$. Se tienen las identidades
$$
 \sum_{d\in\mathcal D_s}\frac1d=\Pi(M^s)^{-1},\qquad
 \sum_{d\in\mathcal D_s}\frac{\log d}d
       =\Pi(M^s)^{-1}\sum_{p\le M^s}\frac{\log p}{p-1}
$$
por las series geométricas de los exponentes. Por Mertens, la suma de $(1-\log d/\log M)/(d\log M)$ sobre todos ellos tiende a $e^{\gamma_{\rm E}}s(1-s)$. Al quitar los $d>M$ solo se elimina una parte no positiva. Los de $M/(\log M)^2<d\le M$ aportan $o(1)$ por la suma armónica en ese intervalo. En los $d$ restantes,
$$
 1+\delta-\log d/\log M\ \ge\ (1+\delta)(1-\log d/\log M).
$$
Al minorar en el cálculo de (17) se aplica Cauchy con $\nu_M^*$ para cobrar los errores de los recuentos. Se obtiene (18).

Con $s=3/20$ y $\lambda=1.16125$ el coeficiente de $1+\delta$ es mayor que $0.263$. De modo que para $\delta=0$ hace falta $\eta>0.263$ y para $\eta=0$ hace falta $\delta>0.356$. Este control se aplica a los intervalos que cumplen el requisito ampliado. En particular sigue siendo posible que otras familias lo cumplan con traslaciones de gran altura. La existencia de traslaciones con esa propiedad queda abierta.

## 9. Identificación del límite cuando $s$ tiende a cero

El §11 del trabajo simultáneo B-366 propone estudiar el supremo
$$
      K_*=\sup_{0<a<1}K(a),\qquad
      K(a)=\frac{e^{-\gamma_{\rm E}}}a(1-F_{a,1}).
$$
Tras conocer esa elección de constante, añado una prueba directa para los dos requisitos de muchos cocientes de este informe. Ningún resultado de B-366 se necesita como premisa. Para $0<s<1/2$ se tiene
$$
 K(s)\le\widehat C_s\le C_s\le K_*\le C,\qquad
 \lim_{s\downarrow0}\widehat C_s=\lim_{s\downarrow0} C_s=K_* .         \tag{19}
$$

Primero $K(a)$ no aumenta con $a$. Al pasar de $a$ a $b<a$ se conservan las clases ya elegidas y se quita una clase uniforme e independiente por cada primo $M^b<p\le M^a$. Cada punto libre sobrevive con probabilidad $b/a+o(1)$ por Mertens. Por la media y pasando al límite superior de las proporciones libres se obtiene la afirmación.

Para la primera desigualdad de (19) aplicamos el §3.1 **sin** el §3.2, empezando en $a=s$, con $a'$ ligeramente mayor. La selección por aumento de densidad solo necesita $a>0$, y suministra $A=R$ equidistribuido en módulos fijos con densidad $\beta\ge1-F_{s,1}$ que omite una clase para cada $p>M^{a'}$. Aplicamos los §§4–5 y 8.1 con $c=a'$, de forma que $\widehat C_s\ge(1-F_{s,1}) e^{-\gamma_{\rm E}}/a'$. Dejamos $a'\downarrow s$. La cota es trivial si la proporción libre es nula.

Para la cota superior sea $0<v<s$ fijo y tomemos todos los $d\le D$ de factores primos a lo sumo $M^v$. Todos los sitios que contribuyen a sus $R_{M,z}(d)$ omiten las clases $-z$ para $M^v<p\le M$. Por disjunción y la parte armónica de (1), a lo largo de la sucesión que da $\lambda$,
$$
 1-F_{v,1}\ge\limsup_M
   \sum_{\substack{d\le D\\p\mid d\Rightarrow p\le M^v}}
     \frac{b_{M,z}(d)}{d\log M}
 \ \ge\ \lambda e^{\gamma_{\rm E}}v(1-v/s).                          \tag{20}
$$
La primera desigualdad usa el límite superior de las máximas proporciones libres a lo largo de **todos** los tamaños. Para la segunda, se pueden sustituir los $b_{M,z}(d)$ por $\lambda$ al minorar con pérdida $o(1)$ por Cauchy. La suma armónica restringida dividida por $\log M$ está minorada por la suma sobre todos los $d$ de factores primos hasta $M^v$ con el peso adicional $1-(\log d)/(s\log M)$, no positivo fuera del corte. La evaluación sale de las dos identidades de §8.2 con $v$ en lugar de $s$.

Así $K(v)\ge\lambda(1-v/s)$. Hacer $v\downarrow0$ da $C_s\le K_*$. Se concluye por encaje y por $C_s\le C$. En particular es equivalente exigir una cota sobre $K_*$ o exigirla para los dos límites de (19), aunque los requisitos punto a punto sobre los cocientes sean más ricos que el recuento en una sola franja. El ejemplo de §7.2 no da una cota inferior positiva para $K_*$ a través de (1).

## 10. Alcance, comprobaciones y relevo

* Los §§2–6 hasta (14) y los argumentos de los §§7.1, 8 y 9 tienen prueba aquí. En (6), (2) y (3) se usan los cálculos indicados de [B-367](../primos_cofactores/informe.md) y, para el corte crítico, la [deducción revisada de B-356](../umbral_general_lean/alcance.md). La analogía con el traslado de [B-139](../centrodil/alcance.md) no exige la norma de Gowers del [B-140](../franjadiv/alcance.md). La notación $K_*$ corresponde a $C_*$ del borrador de B-366 §11, rama r20/cola_logaritmica, lote 276. Se consultó su definición al incorporar el §9, sin utilizar su argumento.
* El único resultado externo sobre ceros excepcionales se usa en el §7.2. Consulté el corolario 3, la condición (3) y el corolario 4, en especial (6) y (7) de A. Granville, [*Sieving intervals and Siegel zeros*, versión 1](https://arxiv.org/abs/2010.01211v1), 2 de octubre de 2020, SHA-256 del PDF 35a6aa6a7dac4b1af9b6c66dd1dc564270649be763253bb9b5a1d0b9a78d79ac. Se usa el corolario citado como resultado externo, sin auditar su demostración. Las demás herramientas asintóticas son los teoremas clásicos de Mertens y del número de primos. La aproximación de Dirichlet y Parseval se aplican en sus formas elementales.
* El [programa](verificar.py) coteja 5.421 indicadoras de la franja, 841 productos con cofactor, 130 traslados de clases y 162 contribuciones de frecuencias agrupadas mediante la inversión de Möbius de la suma de cuadrados. Para el segundo momento reproduce 44.160 levantamientos y 10.738 parejas ordenadas. En 1.000 residuos condicionados aparece un factor de $d$ en la parte de los primos aún no sorteada. También comprueba 2.550 costes multiplicativos enteros, 100 inclusiones entre grupos y franjas y los márgenes de (15), (17), (18). Para $e^{\gamma_{\rm E}}>1.78$ usa la minoración $\sum_{j=1}^{1024}1/j-\log(1025)<\gamma_{\rm E}$, la serie de $\log x$ en $(x-1)/(x+1)$ con resto geométrico y los nueve primeros términos de la exponencial. Se introducen cinco perturbaciones. Pasaron los controles previos de B-367, B-356, B-357 y B-140.
* Los ensayos de enteros pequeños se ocupan de las identidades, sin valor probatorio para los límites. Esta prueba de autor requiere dictamen independiente. No hay formalización en Lean de este informe. Las dos preguntas del 688 siguen abiertas.

**Primer paso siguiente.** En (11) buscaría una desviación detectable a partir de la relación entre las progresiones de módulos $d$ y $rd$ para un solo intervalo. Para descartar el caso crítico serviría demostrar que el defecto cuadrático de (1) tiene límite inferior positivo a $\lambda=1.16125$, incluso añadiendo pesos como los del §8. La opción de que solo un cociente sea excepcional ya no impide formular esa pregunta. Hay que controlar todos los traslados, incluidos los que no admiten una representación de la altura del §7.

Huellas SHA-256 de las fuentes fijadas y del control.

~~~
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d  research/packets/denominadores_intervalos/alcance.md
b850b273c4ef4a5660e9fb3ec1c3a84aaa5e41f9ea84c30dd060e357681665a4  research/packets/franjadiv/alcance.md
cd5241dbdf949786748446d0f9f5890e1e2daefe23c92003c1b5b81f61d693a8  research/packets/centrodil/alcance.md
12dad0d3bd88af78b4c35d1add838ca8332b6ee5547fbb190d697fca823ea140  research/packets/cocientes_simultaneos/verificar.py
~~~
