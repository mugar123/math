# B-274 · Una selección de numeradores de masa fija no evita la obstrucción

Orquestador, 27 de diciembre de 2026 UTC. Lote 135. Base `f110048714e404cc6a4a13ab2e571174c249201e`, copia `deaa58a5c79078dc2c7eb1dbc0d65146b86bfee7`, versiones 93/13/175. Prueba escrita de autor.

**Pregunta.** En [B-273](../energia_breve/informe.md) se encontraron señales positivas escasas que contradicen la estimación deseada para un núcleo de picos triangulares elegido de antemano. Cada primo contribuía allí con todos sus numeradores. Como [B-270, (3)](../multiplicador_primos/informe.md) solo exige detectar una fracción de la masa, parecía posible retirar todos los numeradores que admitían el patrón. El §2 confirma esa posibilidad para las configuraciones pequeñas del primer ejemplo. Se buscaron después configuraciones con **pasos grandes que comparten un factor**. Este segundo ensayo da una respuesta negativa al recorte para la familia de operadores indicada en §1, incluso si se escogen fases complejas independientes en todas las fracciones.

La prueba aplica al #688 en un sentido preciso. **La familia de §1 no puede proporcionar la mejora mediante las hipótesis de norma de B-270.** Se identifican además dos exigencias nuevas para cualquier intento por un núcleo más general. No se excluyen esos otros núcleos, ni el test adaptativo de B-273, ni se ha refutado la pérdida sublineal. Las señales usadas para demostrar la obstrucción no son grados de un sistema de clases.

## 1. Operadores y enunciados

Fijo $1/e<u<d<1/2$, $\mathcal P=\mathbb P\cap(n^u,n^d]$, $s=\sum_{p\in\mathcal P}1/p$, $2d<\alpha<1$, $N=\lfloor n^\alpha\rfloor$. Para **cualquier** tabla de complejos $|\beta_{p,a}|\le1$ en los primos $p\in\mathcal P$ y sus $1\le a<p$ pongo
$$
 \begin{split}
 W(j)&=(N-|j|)_+/N^2,\qquad
 T f=K*f,\qquad K(j)=W(j)\sum_{p,a}\beta_{p,a}\,e(aj/p),\\
 e(t)&=\exp(2\pi i t),\qquad
 F_N(\xi)=N^{-2}\left|\sum_{j=0}^{N-1}e(j\xi)\right|^2,\qquad
 m(\xi)=\sum_{p,a}\beta_{p,a}F_N(\xi-a/p).
 \end{split}                                                           \tag{1}
$$
La tabla y el operador pueden cambiar con $n$. El símbolo es $m(\xi)=\sum_j K(j)e(-j\xi)$. Para cada familia de números $z_{p,a}\in[0,1]$ defino la media
$$
     \mu_n(z)=\frac1s\sum_{p\in\mathcal P}\frac1p
                                   \frac1p\sum_{a=1}^{p-1}z_{p,a}.       \tag{2}
$$
Supongo $\mu=\liminf_n\mu_n(|\beta|^2)>0$. Si solo se sabe en una subsucesión, los resultados valen a lo largo de ella. El caso de retirada de numeradores es el de una tabla de ceros y unos.

Para $I=[1,n]\cap\mathbb Z$ escribo $E=n^{-1}\sum_{x\in I}$, $\|f\|_{2,I}^2=E|f|^2$ y $J_R=[1+R,n-R]\cap\mathbb Z$. Las entradas y las señales duales se prolongan por cero fuera de $I$. Para un operador $S$ de convolución defino
$$
 \begin{split}
 U(S,R,h)&=\sup_{|f|\le1,\ H\subseteq J_R,\ |H|\le hn}
                                 \|1_H Sf\|_{2,I},\\
 L^+(S,R,h)&=\sup_{\substack{g\ge0,\ \|g\|_{2,I}=1\\
           \operatorname{supp}g\subseteq J_R,\ |\operatorname{supp}g|\le hn}}
                                   E|S^*g|.
 \end{split}
$$
Se admiten entradas complejas. Por dualidad $U$ es el mismo máximo de $E|S^*g|$ sin la condición de signo, y $L^+\le U$. Para $0<h<1$ fijo se tiene
$$
 \boxed{\quad
   \liminf_n U(T^*T,2N,h)\ge\frac{\mu}{2\sqrt2},
      \qquad
   \liminf_n L^+(T^*T,2N,h)\ge\frac{\mu}{4\sqrt2}.
     \quad}                                                             \tag{3}
$$
Si $\beta$ es no negativa real, las mismas cotas se cumplen con $T,N$ en lugar de $T^*T,2N$ y $\liminf\mu_n(\beta)$ en lugar de $\mu$. En particular,
$$
       \lim_{n\to\infty}\|T\|_{\ell^r(\mathbb Z)\to\ell^r(\mathbb Z)}
                   =+\infty                  \qquad(2<r<\infty).        \tag{4}
$$
Tampoco puede haber integrabilidad uniforme de los cuadrados de $Tf$ en $J_N$ sobre todas las entradas acotadas por uno. Se demuestra en §7. Una cota de norma uniforme para todos los operadores y una cota después de fijar la entrada son cuantificadores diferentes.

**Dos cautelas.** La separación entre los centros de (1) es al menos $n^{-2d}$. De $F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$ y la suma sobre distancias ordenadas se deduce $\sup|m|\le1+O(n^{4d}/N^2)$, $m(a/p)=\beta_{p,a}+O(n^{4d}/N^2)$. También $\int|m|^2\le\sup|m|\sum_{p,a}1/N=o(1)$. Así estos símbolos sí cumplirían el criterio de energía de B-270 si la norma fuese uniformemente acotada. En cambio si solo la media de $|\beta|^2$ tiende a cero, el criterio (3) de B-270 deja de servir para (1) con estos coeficientes. El fallo de integrabilidad uniforme no cuantifica por sí solo el máximo de $T$ a un umbral positivo cuando hay fases. La afirmación cuantitativa general (3) trata el producto.

## 2. Un recorte que sí elimina los cubos pequeños

Antes de la prueba de (3), detallo la aparente mejora y su escala. Sean $P\le q\le 2P$ primo y $q_\omega=q+\sum_{i=1}^3\omega_i h_i$ con $0<|h_i|\le H\le P/10$ enteros. Supongamos que en los ocho vértices hay puntos $\xi_\omega=\xi+\sum_i \omega_i t_i\bmod1$ a distancia $\le\rho$ de alguna fracción con denominador $q_\omega$. Sea $a/q$ la de la esquina de base, $1\le a<q$. Entonces
$$
             \|2h_1h_2h_3 a/q\|_{\mathbb T}\ll H P^2\rho.                \tag{5}
$$
No importa que se desconozcan los demás numeradores. En efecto $q_\omega \xi_\omega$ es entero salvo error $O(P\rho)$. Tomar segundas diferencias con $i\ne j$ da $\|h_i t_j+h_j t_i\|_{\mathbb T}\ll P\rho$. Sumando las relaciones $(1,3)$ y $(2,3)$ con multiplicadores $h_2,h_1$ y restando la de $(1,2)$ con multiplicador $h_3$, resulta $\|2h_1h_2t_3\|_{\mathbb T}\ll HP\rho$. La primera diferencia en dirección tres da $\|(q+h_3)t_3+h_3\xi\|_{\mathbb T}\ll P\rho$. Se multiplica por $2h_1h_2$, se aplica la relación anterior y se sustituye $\xi$ por $a/q$ con coste $O(H^3\rho)$. Esto prueba (5).

Para $q$ grande no divide $2h_1h_2h_3$. Cada elección de los tres pasos deja por (5) una proporción $O(HP^2\rho)$ de los $a$ no nulos, ya que el residuo cero no está presente. La unión cuesta $O(H^4 P^2\rho)$. Con $\rho=1/N$ y $H=C(P^3/N)^{1/2}\ge1$, para $C$ fijo esto es
$$
                              O_C(P^8/N^3).                              \tag{6}
$$
Si $H<1$ no hay tales pasos. Para $d<3/8$ y $8d/3<\alpha<1$ se pierde solo una proporción que tiende a cero. Se puede aplicar el recorte por cada $q$ en su escala diádica. El patrón positivo de Rudin y Shapiro usado en B-273 contiene para $k\ge5$ un cubo completo con los tres bits 1, 3 y 5 libres y los demás nulos, pues el signo es $(-1)^{\sum_{i<k}\omega_i\omega_{i+1}}$. Así se impide mantener **todos** esos centros mediante los pasos cortos de B-273. Esto solo impide el cubo completo en esa escala. No da una estimación de norma, ni basta para descartar una correlación con parte de las esquinas.

## 3. Un promedio corto de numeradores válido para casi todos los primos

En §§3–5 $P\to\infty$ es el tamaño de un bloque de primos de $[P,2P]$. Fijo
$$
      X=P^{999/1000},\quad T_0=P^{1/20},\quad
      \mathcal T=\{t\text{ primo}:T_0<t\le2T_0\},\quad
      \gamma=3/1000 .
$$
Se usan $\#\mathcal T\gg T_0/\log P$ y $\#(\mathbb P\cap[X,2X])\gg X/\log P$ por el teorema de los números primos. También bastan las cotas clásicas para esos bloques. Todas las medias sobre conjuntos finitos en §§3–5, salvo la $E$ sobre $I$, son probabilidades uniformes.

### 3.1. Una excepción pequeña de denominadores

Para todos salvo $O(P^{0{,}24}(\log P)^{40})$ primos $P\le p\le2P$,
$$
       \max_{\chi\bmod p,\ \chi\ne1}
                 |\mathbb E_{t\in\mathcal T}\chi(t)|\le P^{-\gamma}.    \tag{7}
$$
Los caracteres son los del grupo multiplicativo de los residuos no nulos, prolongados por cero. Para justificar esta cuenta sin cotas puntuales de sumas cortas observo que, para coeficientes $c_l$ soportados en $1\le l\le L$,
$$
 \sum_{P\le p\le2P}\ \sum_{\chi\ne1\bmod p}
           \left|\sum_l c_l\chi(l)\right|^2
       \le (4P^2+4\pi L)\sum_l |c_l|^2 .                               \tag{8}
$$
En efecto, para cada primo se agrupan los $c_l$ en las clases módulo $p$. Por Parseval multiplicativo la suma interior es $p-1$ veces la energía tras retirar la media de las $p-1$ clases no nulas. Es a lo sumo $p$ veces la energía después de retirar la media de todas las clases, por la propiedad de mínimos cuadrados de la media. Esto último es $\sum_{a=1}^{p-1}|\sum_l c_l e(al/p)|^2$ por Parseval aditivo. Las fracciones están separadas por $1/(4P^2)$ y se procede como en [B-273, (10)](../energia_breve/informe.md), aplicando directamente la cota de muestreo a ese polinomio. Es la versión para primos de la cuenta de [B-260, §2](../segmentos_crt/informe.md).

Tomo $c_l$ igual al número de representaciones de $l$ como producto ordenado de 40 elementos de $\mathcal T$. El soporte llega a lo sumo a $2^{40}P^2$ y por factorización única $c_l\le40!$. Por tanto $\sum |c_l|^2\le40!\,|\mathcal T|^{40}$. Dividiendo (8) por $|\mathcal T|^{80}$ se obtiene
$$
        \sum_{p,\chi\ne1}
             |\mathbb E_{t\in\mathcal T}\chi(t)|^{80}
                    \ll (\log P)^{40}.
$$
Aquí y en (8) la suma en $p$ se limita a los primos del bloque. La afirmación (7) sigue porque $80\gamma=0{,}24$. Las constantes grandes no crecen con $P$.

### 3.2. Un solo factor común para todos los vértices

Para $0\le z_{p,a}\le1$ dejo $z_p$ igual a la media en los $p-1$ numeradores no nulos. Sea $P'$ cualquier conjunto de $\gg P/\log P$ primos del bloque. Para $P$ suficientemente grande existe un **primo** $\ell\in[X,2X]$ y un subconjunto $P''\subseteq P'$ de tamaño $(1-o(1))|P'|$ tales que simultáneamente
$$
      \left|\mathbb E_{t\in\mathcal T}
             z_{p,\,t/\ell^2\bmod p}-z_p\right|\le P^{-\gamma/2}
                \qquad(p\in P'').                                     \tag{9}
$$
La división dentro del residuo es en el cuerpo finito. Para demostrarlo quito las excepciones de (7), que son $o(|P'|)$. En cada primo restante desarrollo $a\mapsto z_{p,a}$ en caracteres con coeficientes normalizados $\widehat z_p(\chi)$, de modo que $\sum|\widehat z_p(\chi)|^2\le1$. La diferencia de (9) como función de una variable no nula $y$ en vez de $\ell$ es
$$
      \sum_{\chi\ne1}\widehat z_p(\chi)
                            (\mathbb E_t\chi(t))\,\overline{\chi^2(y)} .
$$
Como a lo sumo dos caracteres tienen el mismo cuadrado, la media de su módulo al cuadrado en $y$ es $\le2P^{-2\gamma}$ por Parseval. Esto incluye el posible carácter cuadrático, cuyo cuadrado es el carácter constante. La afirmación sobre el número de raíces se sigue de que el grupo multiplicativo es cíclico, o de que los cuadrados no nulos tienen índice dos. A lo sumo $2pP^{-\gamma}$ residuos dan un error mayor que $P^{-\gamma/2}$. Los primos de $[X,2X]$ tienen residuos distintos y no nulos para $P$ grande, pues $2X<P$. Por tanto la proporción de malas elecciones de $\ell$ por cada $p$ es $O(P^{-0{,}002}\log P)$. Promediar en $p$ permite elegir $\ell$ y retirar solo $o(|P'|)$ primos adicionales, como se quería.

El uso del índice de potencia 40 y del bloque de $\ell$ de tamaño $P^{0{,}999}$ permite este paso sobre casi todos los primos, sin suponer que una lista concreta de numeradores tenga distribución regular.

## 4. Cubos con pasos que comparten $\ell$

**Lema.** Para $P''$ y $\ell$ como en §3.2, cualesquiera $k\ge1$ fijo y $S\subseteq\{0,1\}^k$ fijo, existen enteros $q$ y $b_1,\ldots,b_k$ con
$$
       q_\omega=q+\ell\sum_i b_i\omega_i\in[P,2P],
   \qquad
   \begin{cases}
     q_\omega\in P'' &\omega\in S,\\
     q_\omega\text{ compuesto} &\omega\notin S,
   \end{cases}                                                         \tag{10}
$$
y con $|b_i|\le P^{1/1000}$ y $\sum_i l_i b_i\ne0$ para cada vector entero $l$ con $0<\|l\|_\infty\le P^{1/(4000 k)}$.

Es una variante de [B-273, (11)–(17)](../energia_breve/informe.md). Para no depender de una uniformidad no demostrada allí, doy el cambio en la criba. Pongo $w_0=\sqrt{\log P}$, $W=\prod_{p\le w_0}p=P^{o(1)}$, $D=\log\log P$, $z=\exp((\log P)/D^2)$ y $M=\lfloor P/(100 k(\log P)^2 W\ell)\rfloor=P^{1/1000+o(1)}$. Con este tamaño de caja la pérdida en los bordes es $O(P/(\log P)^2)=o(|P''|)$. Conservo de $P''$ los primos alejados de ambos bordes al menos $P/(10(\log P)^2)$ y dentro de una clase $c\bmod W$ con $\gg P/(\varphi(W)\log P)$ de ellos. Tomo $j$ uniforme en el intervalo entero $P\le c+Wj\le 2P-kW\ell M$ y los $x_i^a$, $a=0,1,2$, uniformes independientes entre 1 y $M$. Uso las formas
$$
                  L_a=c+W(j+\ell\textstyle\sum_i x_i^{a_i})
                             \qquad(a\in\{0,1,2\}^k).
$$
Sus valores están en el bloque y cada una recorre todos los primos conservados al variar $j$ para variables $x$ fijas. Normalizo por $U=\prod_{w_0<p\le z}(1-1/p)\asymp\log w_0/\log z$ tanto la indicadora de esos primos $f=1_{\rm conservados}/U$ como la de los que pasan la criba $\nu=1_{\{p\nmid L\ \forall w_0<p\le z\}}/U$ en un argumento $L$. Se mantiene $\mathbb E f(L_a)\gg D^{-2}$, $f\le\nu$.

Cada pareja distinta se anula simultáneamente en una proporción $1/p^2$ sobre la caja completa módulo cada primo de la criba. En efecto $p\nmid W\ell$ porque $\ell>z$, de modo que $j$ y una de las variables que aparece en solo una de las formas permiten fijar ambos valores. El mismo truncamiento superior e inferior de inclusión y exclusión en dos índices consecutivos $J,J+1$ del orden de $C_kD$ da para todo subconjunto de formas
$$
              \mathbb E\prod_{a\in\mathcal F}\nu(L_a)
                                      =1+O_k(1/w_0).
$$
Concretamente, si $m=|\mathcal F|$, la densidad local de que alguna forma se anule es $m/p+O_k(p^{-2})$. El producto de los complementos dividido por $U^m$ es $1+O_k(1/w_0)$. El error antes de normalizar es $O_k(z^{2(J+1)}/M)=P^{-1/1000+o(1)}$ por el traslado del promedio modular a la caja y $\le(O_k(D)/(J+1))^{J+1}\le(\log P)^{-m-3}$ por el truncamiento. No se pierde ninguna potencia de $\ell$ en ese error. Se cuentan las variables **antes** de multiplicarlas por $\ell$ en las formas.

La retirada de cualquier esquina se hace como en §3.2 de B-273. Se intercambian variables para que la esquina sea la de ceros, se sustituye su $f$ por la mayorante $\nu$ y se estima el término con $\nu-1$ duplicando sucesivamente las variables $x_i^0$. En cada paso los factores con $x_i^1$ son independientes de la variable que se duplica. Se usan como pesos de Cauchy, reemplazándolos por $\nu$ en la media que contiene un cuadrado. Los restantes aparecen con $x_i^0$ y con $x_i^2$ sin índices repetidos. Tras $k$ pasos quedan $2^k$ factores centrados y solo mayorantes en las otras posiciones, por lo que la expansión cuesta $O_k(1/w_0)$ gracias a la cancelación de las constantes. Antes de elevar a potencias esto es $O_k(w_0^{-1/2^k})$ por retirada. El cubo completo de $f$ tiene media $\ge(\mathbb E f)^{2^k}$ por Jensen sucesiva condicionando $j$. El coste es despreciable frente a $D^{-2\cdot 2^k}$.

Así las esquinas de $S$ son de los primos conservados con probabilidad $\gg U^{|S|}D^{-2\cdot2^k}$. Las que además tienen otra esquina prima cuestan $O_k(U^{|S|+1})$ por la mayorante y la estimación de formas. Esto es de orden menor. Tomo $q=L_0$, $b_i=W(x_i^1-x_i^0)$. Las relaciones prohibidas cuestan a lo sumo $O_k(P^{1/4000}/M)$ por la unión, fijando todas las variables menos una. Como el coste tiende a cero con una potencia, queda una elección que prueba (10).

## 5. Frecuencias afines en que los numeradores se pueden mover

Fijo $S$ no vacío, y considero un cubo (10). Se tiene $(q,\ell)=1$ pues una de las esquinas es un primo mayor que $\ell$. También $(q_\omega,\ell)=1$ para todas. Sea $a_0$ un inverso de $q$ módulo $\ell^2$. Para $t\in\mathcal T$ que no divide a ninguno de los $q_\omega$ defino las siguientes frecuencias en el círculo:
$$
 \xi=-\frac{t a_0}{\ell^2},\qquad
 \xi_i=\frac{t a_0^2 b_i}{\ell},\qquad
                    \xi_\omega=\xi+\sum_i\omega_i\xi_i.                \tag{11}
$$
He usado $\xi$ para la portadora y $\xi_\omega$ para el vértice, de modo que este último vale $\xi$ cuando $\omega=0$. El entero $a_0-\ell a_0^2\sum_i b_i\omega_i$ es inverso de $q_\omega$ módulo $\ell^2$, por multiplicación directa. Sea $a_\omega$ el representante entre 1 y $q_\omega-1$ de $t/\ell^2\bmod q_\omega$. Es coprimo con $q_\omega$. Se tiene la identidad exacta
$$
      \boxed{\quad \frac{a_\omega}{q_\omega}
                  =\xi_\omega+\frac{t}{q_\omega\ell^2}\pmod1 .\quad}     \tag{12}
$$
En efecto $a_\omega\ell^2=t+m q_\omega$ y $m\equiv-t/q_\omega\bmod\ell^2$. El error angular es $\ll P^{1/20-1-2(999/1000)}=P^{-2{,}948}$. En todo bloque con $n^u/2\le P\le n^d$ es $o(1/n)$, pues $2{,}948u>1$ para $u>1/e$. La identidad de la inversa módulo el cuadrado es lo que permite pasos del orden de $P^{0{,}999}$ sin tener que aproximar el recíproco real por una tangente.

Para $x$ uniforme en $I$, las $k+1$ ondas
$$
                 z_0=e(\xi x),\qquad z_i=e(\xi_i x)
$$
convergen en ley a la medida de Haar producto en el toro de dimensión $k+1$. En un monomio fijo no constante de exponentes $l_0,l_1,\ldots,l_k$, la frecuencia tiene denominador que divide $\ell^2$. El numerador con ese denominador es
$$
              -l_0t a_0+\ell t a_0^2\sum_i l_i b_i .
$$
Si $l_0\ne0$, no es múltiplo de $\ell$ eventualmente porque $\ell$ es primo, $t<\ell$ y $a_0$ es una unidad. Cuando $l_0=0$ la combinación $\sum_i l_i b_i$ es no nula por §4 y tiene módulo $\ll_l P^{1/1000}<\ell$. La frecuencia tampoco es entera. La media del monomio es $O(\ell^2/n)=o(1)$ por la suma geométrica. Esto basta por aproximación trigonométrica, uniformemente en todas las elecciones para cada $k$ fijo. También sirve al retirar $o(n)$ sitios. Las funciones acotadas con discontinuidades en un conjunto nulo para Haar admiten el mismo paso al límite.

**Selección ponderada.** Fijo $0<\epsilon<\mu/4$. En (2) tomo $z=|\beta|^2$. Para $n$ grande, hay una masa recíproca separada de cero de primos con $z_p\ge\mu-2\epsilon$ porque $\mu_n(z)\ge\mu-\epsilon$ y $z_p\le1$. Por división diádica hay $n^u/2\le P\le n^d$ donde esos primos forman un $P'$ de tamaño $\gg_{\epsilon,u,d}P/\log P$ en $[P,2P]$. Uso ese $P'$ en (9) y en (10). Se pueden excluir de $\mathcal T$ todos los primos que dividan algún $q_\omega$. Para $k$ fijo hay $O_k(\log P)$ de ellos y el coste en las medias es $o(1)$. Así (9) da algún $t$ admisible con
$$
              \frac1{|S|}\sum_{\omega\in S}
                         z_{q_\omega,a_\omega}\ge\mu-2\epsilon-o(1).    \tag{13}
$$
El mismo $t$ sirve para todo el cubo. Solo se pide la media de los valores en las esquinas de $S$. No se afirma que todas las fracciones de $S$ pertenezcan a la selección si se han retirado numeradores.

### 5.1. Qué hace el símbolo en el cubo

Para $\omega\in S$ la fracción de (12) es un centro del conjunto completo de fracciones de $\mathcal P$, pudiendo tener peso cero. Su propio $F_N$ vale $1+o(1)$ porque el error es $o(1/n)$. Los demás centros contribuyen $O(n^{4d}/N^2)$ en módulo total por separación. Cuando $\omega\notin S$, el denominador reducido $q_\omega$ es compuesto. La fracción está a distancia $\ge1/(2n^{2d})$ de cada centro, incluso si comparte algún factor con un primo del conjunto. Por tanto
$$
      |m(\xi_\omega)|^2
       =
       \begin{cases}
           z_{q_\omega,a_\omega}+o(1)&\omega\in S,\\
           o(1)&\omega\notin S.
       \end{cases}                                                     \tag{14}
$$
Para $T$ con coeficientes reales no negativos se hace toda la selección con $z=\beta$ y (14) vale con $m$ en lugar de su módulo al cuadrado.

## 6. La señal de prueba y su soporte

Uso $k$ variables y $m_0=2^k$. Sean $\sigma_\omega=(-1)^{\sum_{i=1}^{k-1}\omega_i\omega_{i+1}}$, $S=\{\omega:\sigma_\omega=1\}$. El polinomio $R_k(z)=\sum_\omega\sigma_\omega z^\omega$ tiene módulo $\le\sqrt{2m_0}$. En efecto se empieza con $R_0=V_0=1$, se sustituye el par por $R_{i-1}\pm z_i V_{i-1}$, y por inducción el segundo miembro del par tiene los coeficientes del primero con cambio de signo cuando el último bit es uno. Así sale el exponente indicado. La suma de los cuadrados de los módulos del par se duplica. Evaluando en todas las variables uno se obtiene $|S|/m_0=1/2+O(m_0^{-1/2})$.

En $I$ tomo
$$
  f=(2m_0)^{-1/2}z_0R_k(z),\qquad
  Y=m_0^{-1/2}z_0\prod_{i=1}^k(1+z_i),\qquad Z=\operatorname{Re}Y .
$$
Las ondas son las de (11) tras las elecciones de (13). Pongo $S_*=T^*T$ o, en la variante no negativa, $S_*=T$. En $J_{2N}$ por (14),
$$
      S_* f=(2m_0)^{-1/2}z_0
          \sum_{\omega\in S} z_{q_\omega,a_\omega}\,z^\omega+o(1).     \tag{15}
$$
La entrada está acotada por uno. Se calculan las ondas sobre toda la recta porque el soporte de la convolución es de radio a lo sumo $2N$. La letra $z$ sin subíndices representa aquí las variables del toro y $z_{p,a}$ representa los pesos. Los errores son uniformes para cada $k$ fijo.

Pongo $\lambda=2\sqrt2/\pi<1$. Por la medida límite y las integrales en un círculo,
$$
 E|Y|^2=1+o(1),\qquad E|Y|=\lambda^k+o(1),\qquad E Z_+^2=1/4+o(1).
$$
En la última igualdad se usa la portadora de fase uniforme. Por ortogonalidad de los monomios y (13),
$$
   \operatorname{Re} E\overline Y S_*f
      =\frac{\sum_{\omega\in S}z_{q_\omega,a_\omega}}{m_0\sqrt2}+o(1)
      \ge \frac{|S|}{m_0\sqrt2}(\mu-2\epsilon)-o(1).                  \tag{16}
$$
En este cálculo los $O(N)$ sitios de fuera de $J_{2N}$ cuestan $o(1)$, pues $Y$ está acotado para $k$ fijo y $S_*$ tiene norma dos $\le1+o(1)$. También
$$
       \operatorname{Re} E Z_+ S_*f
           =\tfrac14 \operatorname{Re} E\overline Y S_*f +o(1).        \tag{17}
$$
Para ello se integra primero en $z_0$ en el producto de (15). Para cada $A,B\in\mathbb C$,
$\int (\operatorname{Re}(z_0 A))_+\,z_0 B=\bar A B/4$, por rotación y la integral de $\cos^2$ en el semicírculo positivo. La equidistribución es uniforme para la combinación de los $m_0$ monomios con coeficientes acotados, sin requerir que dichos coeficientes converjan.

Recorto $Y$ a $J_{2N}\cap\{|Y|\ge1\}$ y $Z_+$ a $J_{2N}\cap\{Z\ge1\}$. Cada soporte tiene proporción $\le\lambda^k+o(1)$. Cada parte retirada tiene norma dos $\le\lambda^{k/2}+o(1)$, pues en el interior el cuadrado retirado es a lo sumo $|Y|$. Por Cauchy el coste en (16)–(17) es $\le\lambda^{k/2}+o(1)$. Las señales conservadas tienen norma dos a lo sumo $1+o(1)$ y $1/2+o(1)$, respectivamente, y están separadas de cero para $k$ grande. Se normalizan y se usa la dualidad del §1. Para cada $h>0$ se toma primero $k$ fijo suficientemente grande para que $\lambda^k<h$, después el límite inferior en $n$, luego $k\to\infty$ y al final $\epsilon\downarrow0$. Esto da las dos constantes en (3). La variante no negativa usa $J_N$ en los mismos cálculos.

## 7. Norma, integrabilidad y el tratamiento de los bordes

Para una convolución de núcleo $K$ con coeficientes complejos, la reflexión y la conjugación juntas dan el núcleo adjunto $j\mapsto\overline{K(-j)}$. Las dos preservan la norma $\ell^r\to\ell^r$ y $U(T,N,h)$, en este último caso usando la reflexión de $I$ en su centro, que también conserva $J_N$. Por tanto $\|T^*T\|_r\le\|T\|_r^2$ en el mismo exponente. Por Hölder sobre el soporte,
$$
                U(T^*T,2N,h)\le h^{1/2-1/r}\|T\|_r^2 .
$$
Si $\|T\|_r$ permaneciera acotada en alguna subsucesión, (3) impediría tomar $h$ arbitrariamente pequeño. Esto prueba (4).

Sea $B>2$ fijo. Para calcular $T^*Tf$ en $J_{2N}$ basta retener $1_{J_N}Tf$ como entrada de $T^*$. Por Parseval $\|Tf\|_{2,I}\le1+o(1)$ para $|f|\le1$. En $J_N$ la parte con $|Tf|>B$ vive sobre $\le2n/B^2$ sitios, así que tiene norma dos $\le U(T,N,2/B^2)$. Al aplicarle $T^*$ el coste es $\le(1+o(1))U(T,N,2/B^2)$. La parte restante, de módulo $\le B$, cuesta en el conjunto final a lo sumo $B U(T,N,h)$. De donde
$$
     U(T^*T,2N,h)\le B U(T,N,h)+(1+o(1))U(T,N,2/B^2).                    \tag{18}
$$
La integrabilidad uniforme de los cuadrados para entradas acotadas significaría
$\lim_{h\downarrow0}\limsup_n U(T,N,h)=0$. Hacer primero $B$ suficientemente grande y después $h$ suficientemente pequeño contradice (3). Es crucial usar el recorte a $J_{2N}$, para no pedir integrabilidad en una salida exterior o en el borde.

## 8. Dos condiciones para extender la búsqueda

**Primer requisito, evitar un símbolo pequeño en todos los compuestos.** Supongamos que $K$ ya no tiene la forma (1), que tiene soporte en $[-n,n]$ y norma de convolución acotada en $\ell^r$ para un $r>2$ fijo. Escribamos $m$ para su símbolo y $m_0^\circ=\int m=K(0)$. Si para alguna sucesión de bloques $P$ con $n^u/2\le P\le n^d$ hay $\gg P/\log P$ primos en $[P,2P]$ con
$$
       \operatorname{Re}\left[\eta
          \left(\frac1p\sum_{a=0}^{p-1}m(a/p)-m_0^\circ\right)\right]
                  \ge b ,\qquad |\eta|=1,\quad b>0,                     \tag{19}
$$
entonces para todo $b'<b$ en esos bloques, eventualmente **más de $P/(\log P)^{C}$ denominadores compuestos** $q\in[P,2P]$ admiten un numerador coprimo $a$ con
$$
                \operatorname{Re}[\eta(m(a/q)-m_0^\circ)]> b' .        \tag{20}
$$
Aquí $C$ puede depender de $b-b'$, de la norma y de $r$. La fase puede cambiar por bloque. Esto obliga a dar valores grandes también fuera de los primos para intentar el criterio de B-270 (1). En efecto si aquella discrepancia es grande, se separan argumentos en un número finito de sectores y se escoge un bloque diádico como en §5 para obtener (19).

**Segundo requisito, el caso de energía.** Con las mismas hipótesis de norma y soporte, se puede sustituir $\operatorname{Re}[\eta(m-m_0^\circ)]$ en ambos enunciados, antes de promediar, por $|m|^2-\int|m|^2$. Esto se aplica en particular al supuesto (3) de B-270. No se afirma que bajar los valores en unos cuantos compuestos impida esa vía.

Para probar ambas afirmaciones uso el símbolo real
$$
 \psi=\operatorname{Re}[\eta(m-m_0^\circ)]\quad\text{o}\quad
                         \psi=|m|^2-\int|m|^2 .
$$
Su operador tiene soporte de radio $\le2n$ y norma $\ell^r$ acotada por una constante fija $C_0$ porque el adjunto conserva la norma en el mismo exponente. Se tiene $|\psi|\le C_0$, probando en ondas sobre intervalos de longitud creciente. También $\sup|\psi'|\ll C_0 n$. Para ver esto se multiplica el polinomio de Laurent por la potencia $2n$ de la variable en el círculo. El polinomio ordinario de grado a lo sumo $4n$ queda acotado por $C_0\max(1,|z|^{4n})$ por el principio del máximo dentro y fuera del disco, usando en el exterior el polinomio recíproco. En un círculo de radio $1/(4n)$ centrado en cada punto de módulo uno queda acotado por $e C_0$, y la estimación de la derivada de Cauchy da el resultado, incluida la derivada de la potencia retirada.

Elijo $k$ fijo, grande en función del margen. En §§3 y 5 tomo $z=(\psi+C_0)/(2C_0)$ en las fracciones de denominador primo, omitiendo el caso trivial $C_0=0$. El efecto del numerador cero en (19) es $O(C_0/P)$. Elijo $P'$ entre los primos de (19). Para la selección de (10), prohíbo que una esquina de fuera de $S$ esté en un conjunto $E_0$ de a lo sumo $P/(\log P)^C$ enteros, con $C$ suficientemente grande. Justifico este paso a continuación. Tomo como $E_0$ los compuestos que cumplen (20), suponiendo que son tan pocos. El mismo promedio en $t$ de §5 da una elección con media de $\psi$ en las esquinas de $S$ al menos $b-o(1)$. Fuera de $S$ cada fracción es reducida de denominador compuesto y su valor es $\le b'$. La estimación de la derivada y (12) dan un error $o(1)$ al usar las frecuencias afines.

**Coste de las exclusiones adicionales.** En §4 se puede elegir la clase $c\bmod W$ con bastantes primos retenidos y a la vez con pocos elementos de $E_0$. En efecto, en todas las clases que contienen al menos una fracción fija suficientemente pequeña de $P/(\varphi(W)\log P)$ primos de $P''$ ya alejados de los extremos, se reúnen $\gg P/\log P$ de esos primos. Cada clase contiene a lo sumo $2P/W$ enteros del bloque. En consecuencia hay $\gg W/\log P$ clases de las indicadas y alguna contiene $O(|E_0|\log P/W)$ elementos de $E_0$. Para cualquier esquina, condicionando todas las $x_i^a$, el promedio en $j$ da probabilidad $O(|E_0|\log P/P)$. En la unión de las $2^k$ esquinas cuesta $O_k((\log P)^{1-C})$. El éxito del cubo antes de esas exclusiones tiene probabilidad $\gg_k U^{|S|}D^{-2\cdot2^k}$ por §4, salvo factores fijos que pueden depender también de la densidad de $P'$. Como $U\gg1/\log P$, basta por ejemplo $C=2^k+3$. No se ha supuesto independencia condicional de la posición de una esquina y la primalidad de las demás.

**Contradicción de norma.** Uso la misma entrada $f$ que en §6, ahora con las ondas prolongadas a $[1-2n,3n]$ y cero fuera. Sigue acotada por uno, y en $I$ se puede calcular la salida del operador $S_\psi$ de símbolo $\psi$ con las ondas completas. Se tiene
$$
  \operatorname{Re} E \overline Y S_\psi f
   \ \ge\ \frac{b|S|-b'(2^k-|S|)}{2^k\sqrt2}-o(1) .                    \tag{21}
$$
El límite inferior al crecer primero $n$ y después $k$ es $\ge(b-b')/(2\sqrt2)>0$. Por otra parte $\|S_\psi f\|_{r,I}\le 5^{1/r}C_0$ con la media sobre $I$. Para $r'=r/(r-1)\in(1,2)$ la norma $\|Y\|_{r',I}$ tiende para $k$ fijo a
$$
          \left(\int_{\mathbb T}
                  |(1+e(t))/\sqrt2|^{r'}\,dt\right)^{k/r'} .
$$
La base de esta potencia es estrictamente menor que uno por concavidad estricta y media cuadrática uno. Tomar $k$ fijo bastante grande contradice (21) por Hölder, tanto para el primer requisito como para el segundo. La prueba se aplica a cualquier subsucesión en la que se postulase el recuento pequeño de compuestos. Esto termina el argumento.

## 9. Control y relevo

La [comprobación exacta](verificar.py), SHA-256 `50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b`, realiza las siguientes pruebas finitas.

* 108 casos de la identidad de segundas diferencias con tres pasos, incluyendo la estimación de las distancias al entero tras combinar las ecuaciones.
* 44 proyecciones en (8) y 438 ensayos de varianza del promedio sobre numeradores mediante el recuento doble. En 143 casos el factor dos de §3.2 no se puede sustituir por uno para los datos ensayados. Los menús finitos del programa comprueban la identidad y no pretenden verificar el ahorro asintótico de (7).
* Un cubo real de dimensión tres con $q=2000464759$, $\ell=15000017$ y $b=(6,24,96)$. Los vértices compuestos son $2450465269$ y $3800466799$, divisibles por 7 y 4801 respectivamente. Los otros seis son primos, comprobados por división hasta la raíz. Se comprueba (12) en los ocho vértices con cada uno de $t=2,3,5$. Para $Q_*=\max_\omega q_\omega$, $N=50Q_*^2$, $n=10N$, la diferencia angular permite acotar por $1/100$ el error del símbolo frente al peso del centro o cero en el compuesto, si se usan únicamente esos seis denominadores primos. Se usa $1-\cos x\le x^2/2$ en el centro y para los demás la separación $1/Q_*^2$ y $\sum_{j\ge1}j^{-2}<2$. El ejemplo finito comprueba el traslado de los numeradores y la cota angular. No verifica la existencia asintótica ni la conclusión sobre la norma.

Las siete fuentes de la ficha coinciden con la reserva. Se reconstruyeron las partes necesarias de B-270 y B-273 y se repitieron sus controles positivos y el de B-259. Comandos desde la raíz de la copia.

~~~sh
f=research/packets/ventanas_farey
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

Los cuatro modos dieron 0, 10, 0, 10 con salidas idénticas entre intérpretes. El mutante reemplaza el cuadrado de la inversa por la inversa en la pendiente de (11). La primera discrepancia ocurre en $q_\omega=2090464861$, $t=2$, $b_1=6$ y numerador $25743403$. Los controles de formato, de coherencia local y de diferencias pasaron.

**Estado y siguiente ensayo.** Hace falta revisión independiente de (7)–(14), del orden de elección de fases y entrada en (15)–(18), y de las exclusiones adicionales en (20). La construcción amplía el ejemplo de B-273, con la idea del polinomio de prueba discutida con el agente de B-272. No se han utilizado el informe de B-272 ni sus cotas de fases. El próximo ensayo para un operador fijo tendría que incorporar fracciones de denominador compuesto. Por la otra vía interesa la condición adaptativa (3) de B-273 y la obligación de alimentar simultáneamente las ventanas de cada primo en (27) con la misma señal. La prueba de esta nota elige el cubo después de los pesos, de modo que no decide esa vía. Sin Lean. La cota general sigue en $1/e$.
