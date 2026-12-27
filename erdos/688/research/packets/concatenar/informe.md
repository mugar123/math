# B-145 · Progresiones con paso primo y un multiplicador variable

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión independiente.

## 1. Objetivo y entradas externas

Damos una segunda demostración de la estimación (5) de [B-139](../centrodil/informe.md). Usa tres teoremas publicados y solo exige uniformidad cualitativa del indicador de supervivencia. No presupone el resultado (U) de B-140. El precio es que se aprovecha la multiplicatividad del indicador. El argumento no demuestra (U) para coeficientes arbitrarios.

Sean $C\ge1$ fijo, $T=\lfloor n^{C-1}\rfloor$, $N=\lfloor n^C\rfloor$. Entonces $nT\le N$ y $nT\sim N$. Fijamos enteros $k\ge1$, $A\ge2$ y escribimos $I=(AN,2AN]\cap\mathbb Z$. Para cada $n$ sea $f=f_n$ multiplicativa sobre enteros positivos, real, con $0\le f\le1$. Suponemos que existe $S\in[0,1]$ tal que, para cada entero $d\ge1$ y cada $B_0>0$ fijos,
$$
 \max_{\substack{P\subset [1,B_0N]\\ P\ \text{progresión de paso }d}}
 \left|\sum_{x\in P}(f(x)-S)\right|=o(N).                                 \tag{1}
$$
La progresión puede empezar en cualquier clase, incluidas las no reducidas. Sea $\mathcal T\subseteq[1,T]\cap\mathbb Z$ con $|\mathcal T|\gg T$ y $J\subseteq\{0,\ldots,k\}$.

**Proposición.** Para $\mathbb E_z$ uniforme en $I$, se tiene
$$
 \frac{\log n}{n}\sum_{\substack{q\le n\\ q\ \mathrm{primo}}}
 \mathbb E_{t\in\mathcal T}
 \left|\mathbb E_z\prod_{j\in J}f(z+jtq)-S^{|J|}\right|^2=o(1).             \tag{2}
$$
En particular se admite el valor absoluto antes de promediar en $t$. El término $o(1)$ puede depender de los parámetros fijos y de la velocidad en (1). No se afirma una cota efectiva.

Las referencias se usan con los números de las versiones indicadas.

* **FH.** Frantzikinakis y Host, [Higher order Fourier analysis of multiplicative functions and applications](https://arxiv.org/abs/1403.0945v2), teorema 1.1. La descomposición que se cita en el §2 es uniforme en las funciones multiplicativas de módulo a lo sumo uno.
* **TZ.** Tao y Ziegler, [Concatenation theorems for anti-Gowers-uniform functions and Host-Kra characteristic factors](https://arxiv.org/abs/1603.07815v4), definiciones 1.6 a 1.10 y teorema 1.23. Se aplica a un grupo cíclico finito con probabilidad uniforme y su acción por traslaciones. El precedente de la proposición 1.26 trata una configuración con dos escalas comparables. Aquí el cociente de las escalas puede crecer como una potencia arbitraria fija.
* **TT.** Tao y Teräväinen, [Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions](https://arxiv.org/abs/2107.02158v4), definición 1.1 y teorema 1.4. Solo se usará la consecuencia cualitativa (10) del §5.

## 2. Uniformidad global de la función centrada

Elegimos un primo $M$ entre $(2A+k+3)N$ y $2(2A+k+3)N$, posible por Bertrand. Identificamos $[1,M]$ con $G=\mathbb Z/M\mathbb Z$. En particular $z+jtq$ en (2) no da la vuelta al grupo. Las normas globales $U^s(G)$ usan probabilidad uniforme, con el producto alternado de un cubo de $2^s$ vértices y la raíz de orden $2^s$. Para todo entero fijo $s\ge2$ afirmamos
$$
 \|f-S\|_{U^s(G)}=o(1),\qquad \|1_I(f-S)\|_{U^s(G)}=o(1).                    \tag{3}
$$

En efecto, para $\epsilon>0$ fijo, FH escribe $f=g+u$ en $[1,M]$ con $|g|\le1$, $\|u\|_{U^s(G)}\le\epsilon$ y
$$
 |g(x+d)-g(x)|\le R/M \quad(1\le x\le M-d)
$$
para enteros $d,R$ fijos que solo dependen de $\epsilon,s$. La uniformidad permite variar $f_n$. Tomemos $H=\lfloor\eta M\rfloor$ con $0<\eta<1/(2d)$ fija. Sea $V$ la media de las traslaciones por $hd$, $1\le h\le H$. Como mucho hay una vuelta y (1) se aplica a los dos trozos, de modo que $\|V(f-S)\|_\infty=o(1)$. Por la desigualdad triangular e invariancia, $\|Vu\|_{U^s}\le\epsilon$. Fuera de las últimas $Hd$ posiciones se tiene $|g-Vg|\le R\eta$. En las demás se tiene la cota dos. Para $|b|\le2$, acotando todos salvo un vértice, $\|b\|_{U^s}^{2^s}\le2^{2^s-1}\mathbb E|b|$. Concluimos que
$$
 \|f-S\|_{U^s}\le 2\epsilon + O_s\big(((R+d)\eta)^{1/2^s}\big)+o(1).
$$
Tomamos los límites sucesivos en $n$, $\eta$ y $\epsilon$.

Para insertar $1_I$ se puede usar su media de Fejér de orden fijo $H_0$. Tiene valores en $[0,1]$, pues se obtiene por convolución con un núcleo no negativo de masa uno. En frecuencias representadas por $|\xi|\le M/2$ el multiplicador es $(1-|\xi|/H_0)_+$. Por la suma geométrica, $|\widehat{1_I}(\xi)|\ll 1/(1+|\xi|)$ para la transformada normalizada por $M$. Parseval da error cuadrático medio $O(1/H_0)$. El error multiplicado por $f-S$ tiene norma $U^s$ tendente a cero al crecer $H_0$ por la desigualdad del párrafo anterior. El producto con la media de Fejér tiene norma $o(1)$ para cada $H_0$ fijo, ya que multiplicar por un carácter conserva $U^s$ si $s\ge2$. Esto prueba (3).

## 3. Mezcla de varias progresiones cortas

Para un multiconjunto finito no vacío $P$ de $G$, sea $\mu_P$ su medida de probabilidad contando multiplicidades. Escribimos $\widehat\mu_P(\xi)=\mathbb E_{x\in P} e(-\xi x/M)$, con $e(y)=\exp(2\pi i y)$. En la norma local $U_P^s$ de TZ se promedia el punto base uniformemente en $G$ y cada incremento es una diferencia de dos muestras independientes de $\mu_P$, también independientes entre coordenadas. Las sumas de progresiones cuentan multiplicidades, así que las medidas se convolucionan.

Sea $D$ un entero positivo fijo. Para todo $r>0$ fijo definimos
$$
 P_t(r)=\{Dt h: h\in\mathbb Z,\ |h|\le rn\}\subseteq G,\qquad 1\le t\le T,
$$
como progresión simétrica de rango uno. Hay una potencia de dos $m$, dependiente solo de $C$, tal que para todo $r>0$ fijo,
$$
 \mathbb E_{t_1,\ldots,t_m\in[1,T]}
 \sum_{\xi\in G}\left|\widehat\mu_{P_{t_1}(r)+\cdots+P_{t_m}(r)}(\xi)\right|^2
 \ll_{C,r,A,k,D}1 .                                                        \tag{4}
$$
Para $C=1$ tomamos $m=1$. Los enteros en $[-rn,rn]$ tienen multiplicidad reducida módulo $M$ a lo sumo $1+2rn/M=O_{r,A,k}(1)$, y multiplicar por $D$ es invertible para $n$ grande. Así $\|\mu_{P_1(r)}\|_\infty\ll1/M$ en masa puntual y basta Parseval.

Supongamos $C>1$, fijemos $\kappa=\min(1/4,(C-1)/2)$ y tomemos $m$ potencia de dos mayor que $\max(4,C/\kappa)$. Por independencia el lado izquierdo de (4) es $\sum_\xi V(\xi)^m$, con
$$
 V(\xi)=\mathbb E_{1\le t\le T}\left|\mathbb E_{|h|\le rn} e(t h D\xi/M)\right|^2.
$$
Para $n^{-\kappa}\le\delta\le1$ probaremos
$$
 |\{\xi:V(\xi)\ge\delta\}|\ll_{C,r,A,k,D}\delta^{-7/2}.                    \tag{5}
$$
Sea $\alpha=D\xi/M$. Si $V(\xi)\ge\delta$, al menos $\delta T/2$ enteros $1\le t\le T$ cumplen $\|t\alpha\|_{\mathbb R/\mathbb Z}\le \eta$ con $\eta=c_r/(n\sqrt\delta)$, por la suma geométrica, eligiendo $c_r$ grande. En este rango $\delta T\to\infty$ y $\eta=o(\delta)$ uniformemente. Dos de esos enteros tienen diferencia $1\le q\le 4/\delta$, de donde $\beta=\|q\alpha\|\le 2\eta$. Si $\beta>0$, contamos los aciertos clase a clase módulo $q$. En una clase de longitud $l$ las fases se levantan a una progresión real de paso $\pm\beta$. El número de aciertos está acotado por
$$
 (l\beta+3)(1+2\eta/\beta)\ll \eta l+\eta/\beta.
$$
Al sumar en las clases, $\delta T/2\ll\eta T+q\eta/\beta$, luego $\beta\ll q\eta/(\delta T)\ll_r (n T\delta^{5/2})^{-1}$. También vale si $\beta=0$. Para cada $q$ hay $O(1+M/(nT\delta^{5/2}))$ frecuencias posibles, pues $qD$ es invertible módulo $M$ para $n$ grande. Esto prueba (5). Las frecuencias con $V<n^{-\kappa}$ aportan a lo sumo $M n^{-\kappa m}=o(1)$ y las restantes se suman por niveles diádicos usando $m>7/2$. Queda (4).


## 4. De la uniformidad global a la local

Para $|g|\le1$ con $\|g\|_{U^s(G)}=o(1)$ para cada $s\ge2$ fijo, se tiene para todo $d\ge2$ fijo
$$
 \mathbb E_{1\le t\le T}\|g\|_{U^d_{P_t(1)}}=o(1).                         \tag{6}
$$
Para ello observamos primero que
$$
 \|g\|_{U_P^s}^{2^s}\le
 \left(\sum_{\xi}|\widehat\mu_P(\xi)|^2\right)^s\|g\|_{U^s(G)}^{2^s}.        \tag{7}
$$
En cada incremento, la densidad de la diferencia respecto de la uniforme tiene coeficientes de Fourier $|\widehat\mu_P|^2$. En un término de la expansión, los caracteres de los incrementos se escriben como caracteres en los vértices unitarios y en el vértice origen, pues $h_i=(x+h_i)-x$. La desigualdad de Gowers y Cauchy para el cubo global y la invariancia frente a caracteres en grado $s\ge2$ dan (7).

Para $m$ como en (4) y para cualquier $r>0$ fijo, (7) y (4) dan
$$
 \mathbb E_{t_1,\dots,t_m}\|g\|_{U^s_{P_{t_1}(r)+\cdots+P_{t_m}(r)}}=o(1)
                                                                            \tag{8}
$$
para cada $s\ge2$. En efecto, se extrae raíz de orden $2^s$ en (7) antes del promedio y se usa $s/2^s\le1$. Para pasar de $m$ a $m/2$ si $m>1$, fijemos $s,r$ y apliquemos TZ 1.23 con índice las tuplas de $m/2$ multiplicadores y progresión $P$ igual a la suma de las $m/2$ progresiones con parámetro $r$. Son cosets simétricos con subgrupo trivial y rango acotado por $m/2$. Para todo $\epsilon>0$ fijo la hipótesis
$$
 \mathbb E_{i,j}\|g\|_{U^{2s-1}_{\epsilon P_i+\epsilon P_j}}\le\epsilon
$$
vale eventualmente por (8) para $2s-1$ y $\epsilon r$. Las longitudes de los generadores son reales según TZ 1.10, de modo que achicarlas da exactamente las progresiones requeridas. Por TZ la media de $\|g\|_{U^s_{P_i}}$ queda acotada por una función de $\epsilon$ que tiende a cero y solo depende además del rango y de $s$. Esto prueba (8) con $m/2$ para todo $s,r$ fijos. Tras un número fijo de aplicaciones llegamos a (6). Para $C=1$ no hace falta TZ.

## 5. Dos aplicaciones de Cauchy y Schwarz

En esta sección las funciones de las progresiones están acotadas en módulo por uno. Se permiten funciones constantes. Los pesos en la variable $q$ se anulan fuera de $[1,n]$ y usamos la medida de conteo dividida por $n$ en esa variable.

**Primera desigualdad.** Para un grupo finito abeliano $H$, $v\in H$, $B_\ell:H\to\mathbb C$ y cualquier peso $w$ en $[1,n]$,
$$
 \left|\frac1n\sum_q w(q)\mathbb E_{x\in H}\prod_{\ell=0}^k B_\ell(x+\ell q v)\right|
 \ll_k \|w\|_{U^{k+1}[n]}.                                                  \tag{9}
$$
En la derecha se usa la extensión por cero a $\mathbb Z$ con la normalización de TT. En el paso $\ell$ se cambia $x$ por $x-\ell qv$, se aplica Cauchy y Schwarz a las variables distintas de $q$ y se suprime el factor de índice $\ell$, que ya no depende de $q$. Se desarrollan el cuadrado y su conjugado con $q'=q+h$, $|h|\le n$. Se vuelve a la variable $x$ inicial para que las otras formas tengan el mismo coeficiente de $q$ que antes. A continuación cada función puede incluir traslaciones dependientes de los incrementos ya fijados. Su producto sigue acotado por uno. Más precisamente, tras $\ell$ pasos se tiene, salvo constantes, la cota para la potencia $2^\ell$ del lado izquierdo por el valor absoluto de
$$
 \frac1{n^{1+\ell}}\sum_{q\in\mathbb Z,\ |h_1|,\ldots,|h_\ell|\le n}
 \bigg(\prod_{\omega\in\{0,1\}^\ell}\mathcal C^{|\omega|}w(q+\omega\cdot h)\bigg)
 \mathbb E_x\prod_{i=\ell}^k B_{i,h}(x+i qv),
$$
con $\mathcal C$ conjugación. Los factores de normalización al aplicar Cauchy y Schwarz son acotados porque los incrementos tienen $2n+1$ opciones. Tras $k+1$ pasos solo queda la suma del cubo de $w$ dividida por $n^{k+2}$. La misma suma para $1_{[1,n]}$ es $O_k(n^{k+2})$. Esto da (9), sin necesitar una cota para $\|w\|_\infty$.

Para $W=\prod_{p<w}p$, $\Lambda_w(q)=(W/\varphi(W))1_{(q,W)=1}$ y $\Lambda$ la función de von Mangoldt, TT 1.4 implica, con $k\ge1$ fijo,
$$
 \lim_{w\to\infty}\limsup_{n\to\infty}
 \|\Lambda-\Lambda_w\|_{U^{k+1}[n]}=0.                                      \tag{10}
$$
El parámetro $w\ge2$ se mantiene fijo al tomar el límite interior, por tanto queda por debajo de la cota permitida en el teorema para $n$ suficientemente grande.

**Segunda desigualdad.** Ahora $H=G$, $1\le t\le T$ y
$$
 F_t(q)=\mathbb E_{x\in G}\prod_{\ell=0}^k B_\ell(x+\ell t q).
$$
Para cualquier índice $0\le j\le k$ y $D=k!$ vale
$$
 \mathbb E_{1\le q\le n}|F_t(q)|\ll_k \|B_j\|_{U^{k+1}_{P_t(1)}}.            \tag{11}
$$
Damos detalles para la longitud de los promedios locales. Introducimos un peso $a(q)$ de módulo a lo sumo uno, cero fuera de $[1,n]$, que elimina la fase de $F_t(q)$. Así basta acotar el promedio de $a(q)\prod B_\ell(x+\ell t q)$ sobre $\mathbb Z\times G$, con la medida anterior. Para cada $\ell\ne j$ se usa una vez la traslación
$$
 (q,x)\longmapsto (q+c_\ell h,x-\ell tc_\ell h),\qquad
 c_\ell=D/(j-\ell),\qquad h\in[-n,n]\cap\mathbb Z.
$$
Esta traslación conserva la medida, fija la forma $\ell$ y desplaza la forma $j$ en $Dt h$. En cada paso se promedia la traslación en $h$ y luego se aplica Cauchy y Schwarz en todas las variables exteriores, eliminando el producto de índice $\ell$ que es independiente del nuevo $h$. Al desarrollar, cada factor restante da dos copias con traslaciones correspondientes a $h,h'$ independientes de la misma ley y conjugación en la segunda copia. En particular las copias del peso siguen dependiendo solo de $q$ y los parámetros anteriores. Las copias de cada $B_i$ dependen de $x+i t q$ y los parámetros anteriores. En el paso de Cauchy y Schwarz se restringe $q$ a $[-kDn,(1+kD)n]$, que contiene el soporte por el factor $a$ aun después de todas las traslaciones. El coste en la medida es $O_k(1)$. Tras desarrollar se puede volver a la suma sobre $\mathbb Z$ mientras quede el peso.

Por último se promedia la traslación $(q,x)\mapsto(q,x+Dt h)$ y se aplica Cauchy y Schwarz para eliminar las copias de $a(q)$, con $q$ en el mismo intervalo fijo. Solo quedan las $2^{k+1}$ copias trasladadas de $B_j$ con las conjugaciones de un cubo. Para cada $q$ se absorben $jtq$ y las traslaciones de un vértice en la variable uniforme $x$. Resulta la potencia $2^{k+1}$ de la norma de (11), con $k+1$ incrementos independientes $Dt(h'-h)$. La suma exterior en $q$ cuesta a lo sumo otra constante de $k$. Tomar la raíz correspondiente demuestra (11).

## 6. Demostración de la proposición y aplicación

Expandimos cada $f$ como $S+(f-S)$ en el producto de (2). El término constante se cancela. Hay un número fijo de términos, de modo que por Cauchy y Schwarz basta estimar por separado sus cuadrados. En cada uno, salvo constantes acotadas, el promedio interior es $F_t(q)$ para funciones $B_\ell$ iguales a $f-S$ o a uno, con $B_0$ además multiplicada por $1_I$. El factor por usar la media global es $M/|I|=O_{k,A}(1)$. Hay al menos un índice $j$ en el que aparece $f-S$.

Usamos (9) en $H=G^2$, $v=(t,t)$, con las funciones $(x,y)\mapsto B_\ell(x)\overline{B_\ell(y)}$, para obtener uniformemente en $t$
$$
 \mathbb E_{1\le q\le n} \Lambda(q)|F_t(q)|^2
 \le (W/\varphi(W))\mathbb E_{1\le q\le n}|F_t(q)|
       + O_k(\|\Lambda-\Lambda_w\|_{U^{k+1}[n]}).
$$
Para cada $w$ fijo la media en $t\in\mathcal T$ del primer término tiende a cero por (11), (3) y (6), pues $|\mathcal T|\gg T$. Aplicamos (10) al resto. Los primos $q>\sqrt n$ tienen $\Lambda(q)>\tfrac12\log n$ y los demás aportan $O(n^{-1/2}\log n)$ en (2). La no negatividad permite descartar las potencias de primos. Esto prueba (2).

En [B-139, §3](../centrodil/informe.md) se toma el indicador de evitar factores primos en una banda de exponentes $B\subseteq(b,a]$ con $0<b<a<1$, unión finita de intervalos. Es completamente multiplicativo. La inclusión y exclusión allí dada prueba (1) con $S=S(B,C)$ también en cada paso fijo. En efecto, todos los divisores de la suma son coprimos con el paso para $n$ grande, así que los truncados hasta $N^{1-\delta}$ tienen error de recuento $O(N^{1-\delta})$ en toda progresión. La cola se acota incluso sumando sus valores absolutos sobre **todos** los enteros hasta $B_0N$, a coste $O_{b,C,B_0}(\delta N)+o(N)$ por el argumento de medidas producto. Al tomar $\delta\downarrow0$ resulta (1). El conjunto de multiplicadores coprimos con los primos de la banda tiene tamaño $\gg T$ por el argumento de productos de primos pequeños de ese mismo apartado.

La fórmula (2), Cauchy y Schwarz y el teorema de los números primos dan una suma de errores absolutos $o(n/\log n)$ sobre cada franja $n/(k+1)<q\le n/k$. Trasladar el intervalo de $z$ por $t x_q$ con $1\le x_q\le q$ añade como máximo $2/A$ por término antes de sumar. Se obtiene así (5) de B-139 para **toda** elección de las clases antiguas. Los §§1, 3 y 5 de ese argumento dan la transferencia con $\Phi(s)$ sin (U).

## 7. Qué se comprueba por cálculo

El [control finito](verificar.py) contrasta directamente la identidad de colisiones para las sumas de multiconjuntos, la forma del cubo local con incrementos repetidos y las cuentas de los dos argumentos de Cauchy y Schwarz en grupos pequeños. No prueba los límites, FH, TT ni TZ. El uso de esos teoremas, la demostración de la proposición y su aplicación son escritos. No se afirma que la transferencia esté completamente verificada en Lean.

