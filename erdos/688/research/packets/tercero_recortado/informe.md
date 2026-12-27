# B-281 · El tercer momento factorial después del recorte de sitios

Codex, producción `tercero_recortado`, lote 146, 27 de diciembre de 2026 UTC. Base de reserva `0d818b4b6cfb6d738fd8ea737d72ddcd6de2eb1c`. Copia `8e2c5d59dffe41b4c1389f006868ecf57d38d764`, versiones 98/13/190.

**Pregunta.** Fijados $1/e<u<v<3/8$, para cada primo $n^u<p\le n^v$ elegimos una clase. ¿En cada asignación y todo $n$ grande, existe en $[1,n]$ un recorte de sitios en que se conserve una fracción positiva fija de las parejas y el tercer momento factorial, normalizado por $n$, quede acotado por una constante fija? El objetivo es una pérdida de proporción positiva en la franja, que basta para $\limsup\varepsilon_n<1/e$. Empiezo por B-277 §8 y el recorte de B-266. El primer ensayo busca amplificar el desplazamiento excepcional de las ternas mediante filas de paso producto. La falsación contempla centros completos y parciales y el diseño abstracto del dictamen de B-253. Para detener el ensayo se pide un margen fijo o aislar el primer fallo con prueba o construcción que distinga los enunciados.

**Resultado.** No he obtenido el margen. He encontrado una obstrucción aritmética a la amplificación que separa tres observaciones distintas.

* Si se mueve una de las tres familias por un entero común $t$ con $0<|t|\le n$, en cada fila de la pareja fija sobreviven a lo sumo $4+o(1)$ etiquetas antiguas por sitio en promedio, salvo en una posible fila. Bajo pérdida sublineal la media original recortada divergiría en casi todas las filas. La fila exceptuada se puede reconocer solo a partir del desplazamiento. Para un desplazamiento uniforme tendría probabilidad positiva de existir y en ella se conservaría la divergencia.
* En (8) acoto la suma de cuadrados sobre cualquier lista de desplazamientos no nulos, con coeficientes sobre las **ternas antiguas** de masa cuadrática acotada. El coste es subpolinómico en el número de desplazamientos hasta la escala indicada allí. Reemplazarlo por una constante es falso incluso en los sitios de grado a lo sumo cuatro. En (11) se obtiene una pérdida al menos de orden $\log\log n$ en esa pretendida cota de suma de cuadrados.
* Los desplazamientos por primo de (14) tienen marginales uniformes exactas y dos a dos casi uniformes en cada par de residuos. Desde todas las clases cero se puede producir una única fila de media creciente con grado global $O(\log n)$ y con tercer momento global acotado en esperanza. Las ternas de esa fila son nuevas. Bajo pérdida sublineal, otra elección de la ley transportaría a una fila elegida al azar muchas **ternas antiguas** del recorte, con recorte también a la llegada. El §7.3 distingue costes de entropía de orden $\lambda(n/M)\log\lambda$ para las ternas nuevas y $\lambda(n/M)\log n$ al exigir etiquetas antiguas, con media objetivo $\lambda$ en la fila $M$. También se calcula el coste medio respecto del producto uniforme.

En particular, no se puede tratar la fila observada después de los traslados como una fila independiente de estos. La separación entre etiquetas antiguas y nuevas es indispensable. Las construcciones no refutan la pregunta del encabezado ni (22) de [B-277](../cuadrado_uniforme/informe.md). Ese manuscrito de autor está pendiente de revisión en la copia. No uso sus estimaciones de traza como premisas.

## 1. Qué bastaría en la asignación original

Trabajo en $I=[1,n]\cap\mathbb Z$ con la franja $\mathcal P=(n^u,n^v]\cap\mathbb P$. Sea $X_p$ la indicadora de $a_p\bmod p$, $D=\sum_{\mathcal P}X_p$, $E=n^{-1}\sum_I$ y $w=E(D-1)_+$. Para $S\subseteq I$ uso $E_S f=E1_S f$. Sean $D_J,s_J$ el grado y la masa $\sum_{p\in J}1/p$ de una familia $J$ y $s=\log(v/u)$. Cuento ternas y parejas ordenadas. Uniformemente en las clases,
$$
 ED=s+o(1),\qquad ED(D-1)=s^2+o(1).                                      \tag{1}
$$
En efecto, cada par de primos distintos fija una clase del producto, con error de recuento a lo sumo uno. El error conjunto en la media es $O(n^{2v-1})$ y el de suprimir la diagonal en el principal es $O(n^{-u})$.

Recuerdo la entrada de primos de B-277 §2. Los primos de $(m,2m]$ dividen $\binom{2m}m\le4^m$. Sumando en potencias de dos da $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$, $\pi(x)=O(x/\log x)$. En la cuenta de factores de $\lfloor x\rfloor!$, sustituir los pisos por $x/p^j$ en las potencias $p^j\le x$ cuesta $O(x)$, pues para $j\ge2$ cuesta a lo sumo $O(\sqrt x\log x)$. El aporte principal de $j\ge2$ es $O(x)$ por la convergencia de $\sum_{m\ge2}(\log m)/(m(m-1))$. Comparar el logaritmo del factorial con una integral da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por partes contra $1/\log x$, para $0<b<c\le1$ fijos se obtiene $\sum_{n^b<p\le n^c}1/p=\log(c/b)+O_b(1/\log n)$.

Si en cada asignación y para $n$ grande hubiera sitios $S$ con $E_S D(D-1)\ge\eta>0$ y $E_S D(D-1)(D-2)\le L<\infty$ con las mismas constantes, Cauchy daría
$$
 \eta^2\le w E_S D^2(D-1)_+\le w(L+2s^2+o(1)).
$$
Por tanto $\liminf_n\min w\ge \delta=\eta^2/(L+2s^2)>0$. Para todo corte fijo $e^{-1-\delta}<c<1/e$ están presentes los primos de la franja. El exceso es monótono al agregar clases y la capacidad total por sitio es $\le-\log c+o(1)$ porque el redondeo cuesta $\pi(n)/n$. Quedarían huecos para ese corte y cualquier corte mayor. Luego $\limsup\varepsilon_n\le e^{-1-\delta}$. No hace falta alcanzar el supremo.

Recíprocamente, para la **franja** la existencia de $S$ con las propiedades anteriores equivale a $\liminf_n\min w>0$. Si $w\ge c_0>0$, donde $D>R$ se gasta a lo sumo $ED(D-1)/R$ en la media del exceso. Con $R$ fijo grande y $S=\{D\le R\}$, el exceso conservado es al menos $c_0/2$, el segundo factorial al menos $c_0$ y el tercero a lo sumo $R^3$. Así se precisa el alcance de permitir un recorte arbitrario. Para probar una separación estricta basta excluir toda sucesión con $w\to0$, aunque no se conozca de antemano su velocidad.

## 2. Qué tendrían que ver las parejas

Uso el recorte
$$
 T=n^\gamma,\qquad (3v-1)/2<\gamma<(1-2v)/4 .
$$
Se puede escoger tal $\gamma$ porque $v<3/8$. La prueba finita revisada de [B-253, (1)](../copias_filas/informe.md) y el argumento de [B-266, §3](../operador_filas/informe.md) dan
$$
 ED^2 1_{D>T/2}=o(1).                                                   \tag{2}
$$
Detallo el uso. En cada uno de $J=O(\log n)$ bloques $(P,2P]$ de la franja, el último posiblemente cortado, tenemos $P\ge n^u$, $P\le n^v$, $n<P^3$, $l\le P$ primos y $K=\lceil n/P^2\rceil\gg n^{1-2v}$. Al grado $d_P$ le corresponde
$$
 E d_P(d_P-1)\min((d_P-2)_+,2K)\le 24 l^2\sqrt{lK}/n\ll n^{(3v-1)/2}.
$$
Se está usando la desigualdad con el mínimo, que en B-253 cuenta una sola vez cada tercer primo de la fila y al final conserva una sola copia por producto. El [dictamen sobre los factores del máximo común divisor](../../reviews/lectura_copias/informe.md) respeta esa restricción. En $D>T/2$ el máximo de los $d_P$ supera $T/(2J)$, su cuadrado domina $D^2/J^2$ y el mínimo de **ese** bloque es $\gg T/J$. Sumando sobre los bloques posibles sale $O(J^4 n^{(3v-1)/2-\gamma})=o(1)$. Aquí no se pierde la masa de una franja fija por usar una sola escala. Las conclusiones (3) y (4) sirven asimismo con el corte mayor $n^{v/2}$ de B-277 §8. Para ese corte basta incluso la siguiente cuenta. Con $m=|\mathcal P|=O(n^v/\log n)$, dos sitios distintos comparten a lo sumo dos etiquetas pues $3u>1$. Si $L$ es la suma de grados en los $h$ sitios de grado $>n^{v/2}/2$, Cauchy y la cuenta por etiqueta dan $L^2/m-L\le2h(h-1)\le8L^2/n^v$. Así $L\le2m$ eventualmente y el segundo momento retirado es $\le2m^2/n=o(1)$.

Fijo
$$
  u<a<b<v,\quad A=(n^u,n^a],\quad B=(n^a,n^b],\quad C=(n^b,n^v]
$$
tomando solo primos. Reservo $p\in A$, $q\in B$, $r\in C$, $M=qr$, $\mathcal M=\{qr\}$ y $K_M=n/M$ real. La fila $L_M$ es la intersección en $I$ de las clases de $q,r$. La ley de filas será
$$
 \pi_M=\frac1{M s_B s_C}, \qquad |L_M|=K_M+O(1).
$$
Cada producto aparece una sola vez. En particular $E D_BD_C=s_Bs_C+o(1)$ y $\inf_{n\ {\rm grande}} s_Bs_C>0$.

Supongamos $w\to0$. Si $d=d(n)\to\infty$ y $dw\to0$, se tiene
$$
 E D_B D_C\,1_{\{D>T/2\ \text{o}\ D_A<d\}}=o(1).                        \tag{3}
$$
En efecto, para $\alpha=s_A/s_{\mathcal P}$, $H=\{D\ge2\}$,
$$
 E_H(D_A-\alpha D)^2\le 2w+O(n^{2v-1}).
$$
En la expansión con $c_p=1_A(p)-\alpha$ la diagonal cuesta $E_H D\le2w$. Los pares distintos ya están en $H$ y su principal es $-\sum c_p^2/p^2\le0$. Esta es la cuenta centrada usada en B-266 §7. En $D_A<\alpha D/2$ se controla $D^2$ por $4(D_A-\alpha D)^2/\alpha^2$. En el resto con $D_A<d$ basta $D<2d/\alpha$ y $E_H D\le2w$. Se aplica (2) a la otra cola.

Para cualquier intervalo de extremos fijos en escala $n$ y longitud $n/4$, por ejemplo $I_1=[n/4,n/2]$, quedan en él $K_M/4+o(K_M)$ sitios de la fila con $D_A\ge d$ y $D\le T/2$, salvo en filas de masa $\pi$ tendente a cero. La razón es que la media con ley $\pi$ del número de fallos dividido por $K_M$ es el lado izquierdo de (3) dividido por $s_Bs_C$. Se aplica Markov con una tolerancia que tienda a cero suficientemente despacio. En particular
$$
 \frac1{K_M}\sum_{x\in L_M\cap I_1} D_A(x)1_{D(x)\le T/2}
 \ \ge (1/4-o(1))d                                                     \tag{4}
$$
en las filas restantes. En la fila ningún $p$ puede repetirse, porque $pM>n$. Así, incluso en cualquier subfamilia de filas de masa separada de cero escogida después de las clases, la media de (4) divergiría. Una cota uniforme solo en tal subfamilia, con las ternas originales y sin mover clases, bastaría para excluir la sucesión. Por ejemplo, si existe una cota $L$ para $E_S D_A D_B D_C$ con $E_S D_BD_C\ge\eta>0$ para cada asignación, (3) ya da la contradicción. En este último criterio incluso se puede explicitar el margen. La misma división en $D_A<\alpha D/2$ y su complemento da
$$
 E\frac{D_B D_C}{1+D_A}\le\left(2/\alpha^2+1/\alpha\right)w+O(n^{2v-1}).
$$
En la primera parte uso $D_BD_C\le D^2/4$ y el cuadrado centrado. En la segunda uso $D_BD_C/(1+D_A)\le D/(2\alpha)$ sobre $H$. Por Cauchy, $\eta^2$ no excede el producto de ese miembro izquierdo por $L+s_Bs_C+o(1)$. Así vale el margen del §1 con
$$
 \delta=\frac{\eta^2}{(L+\lim s_Bs_C)(2/\alpha_0^2+1/\alpha_0)},\qquad
 \alpha_0=\lim\alpha>0 .
$$
En particular se permite filtrar parejas antes de cobrar el tercer primo, siempre que se conserven sus masas y que la cota superior cuente a **todos** los terceros primos de $A$ en las parejas conservadas. Para un filtro que depende de la pareja y del sitio, el mismo Cauchy se aplica a la cantidad de parejas conservadas en cada sitio, acotada por $D_BD_C$.

## 3. Qué sobrevive a un desplazamiento común

Muevo solo las clases de $A$, de $a_p$ a $a_p+t$. En la notación de B-277 §7.1 esto cambia el signo de su variable. Sea $V_t$ el conjunto de ternas $\lambda=(p,q,r)$ que concurren en algún $y\in I$ con estas clases. El sitio $y$ es único si existe. Puedo reducir $V_0$ a cualquier conjunto $\mathcal E$ de ternas originales, por ejemplo las que cumplen el recorte de grado. La supervivencia de una etiqueta triple significa pertenecer a $\mathcal E\cap V_t$. No exijo que el sitio sea el original.

### 3.1. La única fila que puede transportar una cantidad creciente por sitio

Para $0<|t|\le n$ se tiene
$$
 \#\{p:(p,q,r)\in V_0\cap V_t\}\le 4\lceil K_M\rceil
 \qquad\text{si }M\nmid t.                                             \tag{5}
$$
En efecto, para los sitios $x,y$ de origen y llegada hay un entero $j$ con
$$
 y-x=jM,\quad |j|<K_M,\quad p\mid jM-t .
$$
Hay a lo sumo $2\lceil K_M\rceil$ valores de $j$. Cada $jM-t$ es no nulo, de módulo menor que $2n$, por lo que admite a lo sumo dos primos de la franja para $n$ grande, pues $n^{3u}>2n$. Esto prueba (5). Sirve incluso si $t$ se fija **por fila** y tras observar sus marcas, con $M\nmid t$ en esa fila. Si en cambio se modifica el residuo de la fila de $z$ a $z'\ne z\bmod M$ dejando las clases de $A$ fijas, las diferencias $y-x$ son no nulas, congruentes con $z'-z$ módulo $M$ y de módulo menor que $n$. El mismo argumento da (5) para las etiquetas comunes a las dos filas.

A lo sumo un $M$ divide $t$, pues el mínimo común múltiplo de dos productos diferentes es $>n$. Esa fila cuesta a lo sumo $|A|=o(n)$ etiquetas. En particular $|V_0\cap V_t|=O(n)$ uniformemente, sumando (5) con $\sum_M K_M=ns_Bs_C$ y $|\mathcal M|\le n^{2v}$. Incluso con un cambio arbitrario $a_p\mapsto a_p+t_p$ por primo de $A$, si solo se cuentan los $p$ que cambian de clase se obtiene
$$
  \#\{\text{ternas comunes con }t_p\ne0\bmod p\}\le 2n s_A+|A|.           \tag{6}
$$
Fijado $p$, la diferencia $y-x$ es no nula y pertenece a una sola clase módulo $p$. Cada diferencia designa a lo sumo un $M$ que la divide. Las ternas con clase intacta se tendrían que añadir aparte.

Bajo $w\to0$, considérese en cada sitio bueno de (3) y en cada pareja $q,r$ que pasa por él un primo $p$ sorteado uniformemente entre las $D_A(x)$ etiquetas de $A$. El peso por terna es $1/D_A(x)\le 1/d$. Para cada $0<|t|\le n$ fijado antes del sorteo sobrevive en esperanza $O(n/d)$ de la masa inicial $\asymp n$. Vale lo mismo en (6) para las etiquetas trasladadas a una clase distinta. Otra ponderación útil es $1/\sqrt{D_A(x)}$. Su masa cuadrática sobre las ternas buenas es $\asymp n$ y su suma es al menos de orden $n\sqrt d$, pero para cualquier $0<|t|\le n$ común la suma superviviente es $O(n/\sqrt d)$. En los dos casos el recorte de la llegada solo puede disminuir la cota superior.

### 3.2. La fila exceptuada se observa con probabilidad positiva

Para $2v<\beta<1$, tome $t$ uniforme de 1 a $N=\lfloor n^\beta\rfloor$. La probabilidad de que exista $M\mid t$ en $\mathcal M$ es
$$
 \sum_{M\in\mathcal M}\frac{\lfloor N/M\rfloor}{N}
 =s_Bs_C+O(n^{2v}/N).
$$
Condicionando en que exista, su ley está a distancia en variación total $o(1)$ de $\pi$. La elección de la fila usa únicamente la factorización de $t$ y las franjas fijas.

Si $w\to0$, en esa fila se mantendría (4) en probabilidad condicional, ahora contando las etiquetas anteriores en sus nuevos sitios con grado de llegada a lo sumo $T$. En efecto para $x\in I_1\cap L_M$ tomamos $y=x+t\in L_M$, dentro de $I$ para $n$ grande. Todo primo de $A$ que pasa por $x$ pasa por $y$ tras el traslado. En las filas buenas a lo sumo $o(K_M)$ de los $y$ tienen $D(y)>T/2$ en las clases originales, por (3) sobre todo $I$. Como el cambio de variable es inyectivo, se pueden retirar esos orígenes antes de cobrar $d$ en cada uno de los demás sitios buenos. En ellos el grado nuevo $D_A(x)+D_B(y)+D_C(y)$ es $\le T$.

Así, para esa elección posterior al sorteo la media por fila de las ternas recortadas antiguas divergiría con probabilidad condicional tendente a uno. En una media independiente de filas con pesos $\pi_M$, incluso cobrando todas las etiquetas de la fila exceptuada, el aporte es $\le |A|/(n s_Bs_C)=o(1)$. Un argumento que mayorase la selección posterior por la media presupondría precisamente una exclusión nueva.

## 4. Dos desplazamientos simultáneos y una cota cuadrática para cualquier lista

Para $t,t'\ne0$ de módulo a lo sumo $n$ defino la altura
$$
 H(t,t')=\frac{\max(|t|,|t'|)}{\gcd(|t|,|t'|)}.
$$
Para todas las clases, incluso sin recorte,
$$
 |V_0\cap V_t\cap V_{t'}|
 \ll n/H(t,t')+n^{2-3u}.                                               \tag{7}
$$
En particular se admite $t=t'$. En lo que sigue la letra $H$ con dos argumentos denota esta altura.

**Demostración.** Las ternas con $p\mid tt'$ cuestan $O(n^{2v})$, pues hay un número acotado de tales primos. En las demás, los dos índices $j,j'$ de §3.1 son no nulos, de módulo menor que $n/M<p$, y $p\mid jt'-j't$.

Si $jt'=j't$ como enteros, con $g=\gcd(|t|,|t'|)$ escribo $(t,t')=g(a_1,a_2)$, $(j,j')=m(a_1,a_2)$. El entero no nulo $z=m M$ satisface $|z|<n/H(t,t')$ y $p\mid z-g$, ya que $p\nmid a_1$. Cada $z$ determina a lo sumo un $M$ y, salvo $z=g$, a lo sumo dos $p$. Para $z=g$ basta el coste $|A|$.

Si $jt'-j't\ne0$, separo $X\le M<2X$ en bloques diádicos desde $X=n^{2u}$. Hay $O((n/X)^2)$ pares de índices. Cada uno fija $O(1)$ posibles primos $p$ por el tamaño $|jt'-j't|\le 2n^2$. Dado $p$, la congruencia $jM\equiv t\bmod p$ fija una clase para $M$ y hay a lo sumo $X/p+1\ll X/n^u$ enteros posibles, pues $X\gg n^v$. Cada producto válido da una sola pareja. Resultan $O(n^{2-u}/X)$ ternas por bloque. La suma geométrica cuesta $O(n^{2-3u})$, que absorbe $O(n^{2v})$ por $v<3/8$. No se usó independencia ni un promedio en las clases.

**Aplicación a las marcas sobre ternas.** Sea $\mathcal T\subset[-n,n]\cap\mathbb Z\setminus\{0\}$ de tamaño $k\ge1$. Para cualquier tabla $c_\lambda$ sobre $\mathcal E\subseteq V_0$ y cualquier elección posterior $|b_{\lambda,t}|\le1$ sea
$$
 L=\frac1n\sum_{\lambda\in\mathcal E}|c_\lambda|^2,\qquad
 Z_t=\frac1n\sum_{\lambda\in\mathcal E} c_\lambda b_{\lambda,t}
                       1_{\lambda\in V_t}.
$$
La tabla $c_\lambda$ es común a toda la lista. El multiplicador $b_{\lambda,t}$ puede imponer cualquier recorte de llegada. Para cada $\epsilon>0$ vale
$$
 \boxed{\quad\sum_{t\in\mathcal T}|Z_t|^2
       \ll_\epsilon L\left(k^\epsilon+k n^{1-3u}\right).\quad}           \tag{8}
$$
Lo mismo vale al reemplazar $1_{\lambda\in V_t}$ por $1_{\lambda\in V_t}-|L_M|/p$ con las mismas libertades, pues
$$
 \frac1n\sum_{p,q,r}(|L_M|/p)^2
 \ll n\left(\sum_{m>n^u}m^{-2}\right)^3\ll n^{1-3u}.
$$
Cauchy controla el cambio en cada suma. La cantidad restada es la probabilidad exacta de aparición para un residuo uniforme de $p$, porque los sitios de la fila tienen residuos distintos módulo $p$. Con una máscara posterior este centrado no implica media nula.

Para (8) sustituyo $c_\lambda$ por $|c_\lambda|$ y $b_{\lambda,t}$ por uno al mayorar cada módulo. La matriz de Gram de los vectores $n^{-1/2}(1_{\lambda\in V_t})_{\lambda\in\mathcal E}$ está acotada entrada a entrada por $C(1/H(t,t')+n^{1-3u})$ por (7). Para la norma de operador se puede usar esa matriz mayorante, aplicando la forma cuadrática a los valores absolutos. El sumando constante cuesta $C k n^{1-3u}$.

Verifico aquí la cota $O_\epsilon(k^\epsilon)$ para la norma del núcleo $1/H$. La parte con altura $>k$ tiene suma por fila a lo sumo uno. Llámese $R$ la matriz simétrica restante. En $\operatorname{tr}R^{2m}$ con $m\ge1$ fijo, cada paseo cerrado tiene un término inicial con $k$ posibilidades y $2m$ cocientes consecutivos reducidos con numeradores y denominadores de valor absoluto $\le k$. Los cocientes y el inicio determinan el paseo. El producto de los numeradores absolutos y el de los denominadores son un mismo entero $N\le k^{2m}$. El peso es $\le 1/N$ por $\max(a,b)\ge\sqrt{ab}$ para $a,b>0$. Con $\tau_j(N)$ el número de factorizaciones ordenadas en $j$ enteros positivos, resulta
$$
 \|R\|^{2m}\le\operatorname{tr}R^{2m}
 \le k\,2^{2m}\sum_{N\le k^{2m}}\frac{\tau_{2m}(N)^2}{N}
 \le k\,2^{2m}(1+2m\log k)^{4m^2}.                                     \tag{9}
$$
En efecto $\tau_j(N)^2\le\tau_{j^2}(N)$. Para cada primo divisor, las dos listas de exponentes son los márgenes de una matriz $j\times j$ de enteros no negativos. Se construye llenando desde la primera fila y la primera columna, agotando siempre la menor capacidad restante. El par de listas se recupera de la matriz. Para la última suma se permiten los $4m^2$ factores hasta $k^{2m}$ independientemente. Elegir $1/(2m)<\epsilon$ basta. Aplicar la norma de Gram al vector $n^{-1/2}(|c_\lambda|)$ da (8).

En particular hasta $k\le n^{3u-1}$, con $L$ acotado, el coste en suma de valores absolutos es $O_\epsilon(k^{1/2+\epsilon})$. La lista puede depender de todas las clases. Esta conclusión se refiere a las etiquetas **que ya tuvieron encuentro en el intervalo original**. La tabla de (17) de B-277 y su orden de elección corresponden a otra estimación. No se sustituye aquí su tabla por una función arbitraria en las ternas nuevas.

## 5. Dilataciones racionales que impiden quitar el coste en (8)

Para la misma partición y $2v<\beta<1$, en cada tamaño grande existen una asignación fija y una lista de $k\asymp\log n$ desplazamientos distintos $0<|t|\le n^\beta$ para los que, con $L=O(1)$, se tiene
$$
 \sum_{t\in\mathcal T} |Z_t|\gg\sqrt k,\qquad
 \sum_{t\in\mathcal T} |Z_t|^2\gg\log\log n.                             \tag{10}
$$
También se cumple con el centrado de (8). En la asignación y en cada llegada se cuentan solo sitios de grado a lo sumo cuatro. Se puede retener cualquier subfamilia común de filas de masa $\pi$ separada de cero, incluso elegida posteriormente.

Tomo $R=\lfloor\sqrt{\log n}\rfloor$, $F=R!=n^{o(1)}$, la clase cero en $B,C$ y la clase de un centro común $c$ en $A$. Sorteo $c$ entre los múltiplos de $F$ en $[n^\beta/3,n^\beta/2]$. Hay $J=n^{\beta-o(1)}$ elecciones. Para cada par de enteros positivos coprimos $i,l\le R$ con $1/2\le i/l\le2$, $i\ne l$, uso
$$
 h=\max(i,l),\qquad t=(i/l-1)c.
$$
Estos desplazamientos son enteros, no nulos, distintos y de módulo a lo sumo $n^\beta$. En cada fila considero los enteros $z$ con
$$
 M\mid z,\quad n/(4h)\le z\le n/(2h),\quad p\mid l z-c .
$$
Cada acierto da la misma etiqueta $(p,q,r)$ en $x=l z$ y en $y=i z$ con las clases trasladadas, pues $p>l$ y $l(y-c-t)=i(lz-c)$. Ambos sitios están en $[n/8,n/2]$. Allí, eventualmente, ni $x=c$ ni $y=c+t$ son posibles. Al haber a lo sumo dos divisores primos de la franja en cada una de las diferencias no nulas y en los sitios, los grados son $\le4$. Por unicidad de la terna, cada etiqueta se cuenta una sola vez por traslado.

Hay $m=K_M/(4h)+O(1)$ candidatos $z$ antes de imponer $p$. Sea $G_p(c)$ el número que satisface la congruencia. Vale cero o uno puesto que $m<p$ y los $z$ avanzan por pasos $M$ coprimos con $p$. Cada residuo de $c$ módulo $p$ y cada par de residuos en primos distintos tienen probabilidad $1/p+O(1/J)$ y $1/(pp')+O(1/J)$ respectivamente, por el resto chino y la coprimalidad de $F$. Por ello
$$
 \mathbb E_c\left|\sum_{p\in A}G_p(c)-m s_A\right|^2
       \ll m + m^2 n^{2v}/J .
$$
La diagonal se acota usando $G_p^2=G_p$ y $\sum_p\mathbb E G_p\ll m$. Fuera de la diagonal el producto centrado tiene esperanza $O(m^2/J)$ por par. Como $m\gg n^{1-2v}/R$, por Chebyshev la probabilidad de no alcanzar $m s_A/2$ es $O(R n^{2v-1}+n^{2v}/J)$. Multiplico por $R^2$ para las fracciones y promedio en las filas con $\pi$. El resultado tiende a cero. Fijo un $c$ para el que, en un conjunto común de filas de masa $1-o(1)$, se alcanza el umbral para **todas** las fracciones.

Elijo $c_\lambda=1$ para las ternas originales de grado $\le4$ y cero en las demás. Por tanto $L\le24$. En la llegada pongo el indicador del mismo recorte en $b_{\lambda,t}$, restringiendo también las filas si se desea. Obtenemos
$$
 Z_t\gg 1/h \qquad\text{simultáneamente para todas las fracciones}.     \tag{11}
$$
Si una etiqueta no aparece a la llegada, se puede prolongar su indicador de recorte por el valor uno. El cambio por el centrado es $O(n^{(1-3u)/2})=o(1/R)$. En cada cuadrado $(U/2,U]^2$ para $U$ diádico grande hasta $R$, hay $\gg U^2$ pares coprimos. En efecto los no coprimos se acotan por $\sum_{j=2}^U(U/(2j)+1)^2\le (3/4)U^2/4+O(U\log U)$ usando $\sum_{j\ge2}j^{-2}\le3/4$. Esos cuadrados son disjuntos y satisfacen la condición sobre el cociente. El último cuadrado da $k\asymp R^2$ y la primera desigualdad de (10). Sumando el aporte constante de cada cuadrado en la segunda se obtiene $\gg\log R$, como se afirmó. Ya $i/l=2$ muestra que $O(n)$ en el recuento global tras (5) no se puede sustituir por $o(n)$ para todas las asignaciones, con recorte de grado cuatro.

Estas clases tienen pérdida separada de cero. En $B\cup C$ todos los aciertos dobles son de grado dos, de modo que el exceso es al menos $s_Bs_C+o(1)$ por sitio al añadir $A$. Tampoco el ejemplo clásico de un solo centro en todas las clases refuta (22). Fuera del centro hay grado a lo sumo dos y en él se excede el corte.

## 6. Mover cada primo por separado conservando marginales uniformes

Ahora los desplazamientos $t_p\bmod p$ pueden diferir. Es importante qué observador conoce $M$. Daré dos leyes. Ambas tienen **marginales exactamente uniformes** y para todas las parejas distintas y todos los residuos
$$
  \mathbb P(t_p=i,t_{p'}=i')=\frac{1+O(\rho^2)}{pp'},\qquad \rho\to0.   \tag{12}
$$
En particular satisfacen las condiciones de dispersión escritas en B-277 §7.1 con $\Lambda=1+o(1)$. No invoco la estimación (17). El parámetro $\rho$ será distinto en cada ejemplo.

### 6.1. Criba de productos en una progresión

Para $P=p$ o $pp'$ con primos distintos de $A$, $X\ge n^{a+b}$ y cualquier residuo $e$, necesito
$$
 \#\{M\in\mathcal M\cap [X,2X): M\equiv e\bmod P\}
           \ll X/(P\log n).                                            \tag{13}
$$
Doy la prueba para no necesitar una entrada externa sobre primos en progresiones. Sea $z=\lfloor n^{(b-a)/8}\rfloor$, sea $\mu$ la función de Möbius y $\varphi$ la función indicatriz de Euler. Los productos de la izquierda no tienen divisor en $(1,z]$ y $P$ es coprimo con los enteros hasta $z$. Tomo
$$
 H_z=\sum_{r\le z}\frac{\mu(r)^2}{\varphi(r)},\quad
 y_r=\frac{\mu(r)}{\varphi(r)H_z},\quad
 \lambda_d=d\sum_{\substack{r\le z\\d\mid r}}\mu(r/d)y_r.
$$
Entonces $\lambda_1=1$, $|\lambda_d|\le d$ y $\sum_{d\le z,\ r\mid d}\lambda_d/d=y_r$ por inversión. Además $H_z\gg\log z$, pues a lo sumo $x\sum_{d\ge2}d^{-2}\le3x/4$ de los enteros hasta $x$ son divisibles por un cuadrado $>1$. Basta sumar por partes $1/r$ en los libres de cuadrados.

Mayoro por la suma de $(\sum_{d\mid M,\ d\le z}\lambda_d)^2$ en **todos** los enteros de esa progresión en el intervalo. En cada pareja de índices se aplica el resto chino y el error del redondeo conjunto es $O(z^4)$. El coeficiente de $X/P$ es
$$
 \sum_{d,e\le z}\frac{\lambda_d\lambda_e}{[d,e]}
   =\sum_{r\le z}\varphi(r)y_r^2=1/H_z,
$$
por $\sum_{r\mid(d,e)}\varphi(r)=(d,e)$, donde $[d,e]$ denota el mínimo común múltiplo. Como $X/P\ge n^{b-a}$ se obtiene (13).

### 6.2. Una ley con corrección exacta de cada marginal

Sorteo $M$ con pesos $\pi$. Para cada $p,M$ sea $W_{p,M}$ una ley en los residuos de $p$, admitiendo las dos posibilidades siguientes o sus mezclas.

* La ley uniforme $U_p$.
* Una ley soportada en $Mj\bmod p$ para $1\le j\le K_M$, de átomos a lo sumo $C_0/K_M$ con $C_0$ fijo. La lista se elige conociendo $p,M$ y el sistema entero.

Los $j$ son menores que $p$ y $p\nmid M$. Entonces
$$
 \bar W_p(i):=\sum_M\pi_M W_{p,M}(i)\ll1/p,\qquad
 \sum_M\pi_M W_{p,M}(i) W_{p',M}(i')\ll1/(pp').
$$
Para comprobarlo, mayorar por la suma de la ley uniforme y $(C_0/K_M)\sum_{j\le K_M}1_{Mj\equiv i\bmod p}$. Con uno o dos factores del segundo tipo, digamos $l$ de ellos, en $X\le M<2X$ hay a lo sumo $(n/X)^l$ listas de índices. Cada una fija un residuo de $M$ módulo el producto $P$ de sus primos, y cada $M$ cuesta $O(X^{-1}(X/n)^l)$ incluidos los pesos $\pi$. Por (13) el bloque cuesta $O(1/(P\log n))$. Se suman $O(\log n)$ bloques. Aquí hace falta la separación de $A$ respecto del tamaño de los productos, asegurada por $a<b$. Los factores uniformes salen directamente de la suma.

Con $0<\rho=o(1)$ elijo para cada $p,M$ una probabilidad de transporte $0\le \theta_{p,M}\le\rho$. Sea $v_{p,M}=\theta_{p,M}W_{p,M}$, con barra para el promedio en $M$. Defino una ley de fondo $B_p^*$ y sorteo los $t_p$ independientemente **condicionando en $M$**, según
$$
 B_p^*=\frac{U_p-\bar v_p}{1-\bar\theta_p},\qquad
 P_{p,M}=(1-\theta_{p,M})B_p^*+v_{p,M}.                                 \tag{14}
$$
Por las dos cotas anteriores $\bar v_p(i)\ll\rho/p$ y $\mathbb E_M v_{p,M}(i)v_{p',M}(i')\ll\rho^2/(pp')$. Así $B_p^*$ es una probabilidad con $B_p^*(i)=(1+O(\rho))/p$ para $n$ grande. El promedio de $P_{p,M}$ es exactamente $U_p$. Para dos primos, la diferencia respecto del producto uniforme es la covarianza de los dos $P_{p,M}$ evaluados en sus residuos. Se puede restar de cada uno su $B_p^*$, constante respecto de $M$. El resto es $v_{p,M}-\theta_{p,M} B_p^*$, luego la cota de su producto en valor absoluto y en media es $O(\rho^2/(pp'))$. Esto prueba (12). Los sorteos sin condicionar en la fila pueden depender entre sí.

Para medir el alcance defino $\chi^2(P,U)=\sum_i(P(i)-U(i))^2/U(i)$ y $d_{p,M}=\chi^2(P_{p,M},U_p)$. Por la cota de átomos en §6.2 y la de $B_p^*$,
$$
 d_{p,M}\ll \rho^2+\theta_{p,M}^2 p/K_M .                              \tag{15}
$$
Para primos distintos, uno más la discrepancia $\chi^2$ de la ley condicional conjunta respecto del producto uniforme es exactamente $\prod_p(1+d_{p,M})$, expandiendo la suma de probabilidades al cuadrado divididas por las de referencia.

## 7. Las dos construcciones de (14)

Escribo $D'_A,D'=D'_A+D_B+D_C$ para los grados después de mover $A$. La puntuación por fila $M'$ será
$$
 F_{M'}=\frac1{K_{M'}}\sum_{y\in L_{M'}}D'_A(y)1_{D'(y)\le T}.          \tag{16}
$$
También se puede cobrar solo la parte en que el mismo $(p,q,r)$ concurrió originalmente en un sitio de grado $\le T$. Llamaré a esa segunda puntuación $F^{\rm ant}_{M'}$.

### 7.1. Si la pérdida tiende a cero, se podrían transportar etiquetas antiguas

Tomo $d=\lfloor\min(w^{-1/2},(\log n)^2)\rfloor$ y $\rho=d^{-2/3}$. Por (1) $w>0$ para $n$ grande, y bajo la hipótesis $w\to0$ se cumple $d\to\infty$ y $dw\to0$. Defino
$$
 U_M=\{x\in L_M\cap[n/4,n/2]:D_A(x)\ge d,\ D(x)\le T/2\},\qquad
 Y_M=\{y\in L_M\cap[3n/4,n]:D(y)\le T/2\}.
$$
Por (3), con probabilidad $1-o(1)$ ambos tamaños son $(1/4+o(1))K_M$. Uso como filas admisibles las que tienen ambos tamaños entre $K_M/8$ y $K_M/2$. En cada $x\in U_M$ selecciono $d$ primos de $A$ que pasan por $x$. Son todos distintos al variar $x$. Para cada uno de esos $p$ tomo $\theta_{p,M}=\rho$ y $W_{p,M}$ uniforme en los desplazamientos $y-x\bmod p$ con $y\in Y_M$. Son residuos diferentes, de la forma $Mj$ indicada en §6.2. Para los primos restantes y para las filas no admisibles tomo $\theta_{p,M}=0$ y $W_{p,M}=U_p$.

En (14), al escoger la componente $W_{p,M}$ en un primo seleccionado se transporta esa misma terna desde el sitio de origen al de llegada. Hay en media $d^{1/3}$ de esos transportes por origen de $U_M$ y al menos $d^{1/3}/4$ por destino de $Y_M$, condicionando en una fila admisible. Para cada sitio por separado son sumas de Bernoulli independientes y la varianza no supera la media. Chebyshev y Markov para la fracción de fallos muestran que, con probabilidad tendente a uno, salvo $o(K_M)$ orígenes y $o(K_M)$ destinos, se alcanza al menos la mitad de las respectivas medias.

La ley $W_{p,M}$ de cada primo seleccionado tiene probabilidad a lo sumo $8/K_M$ de acertar en cualquier sitio dado. La parte de fondo de (14), incluido su peso, está acotada por $2/p$ para todos los primos. Así, condicionalmente en $M$, $\mathbb E D'_A(y)\ll1+d^{1/3}$ en cualquier sitio. Para una suma de Bernoulli independientes de media $m$ se tiene $\mathbb P(S\ge h)\le\exp((e-1)m-h)$ usando $\mathbb E e^S\le\exp((e-1)m)$. Por unión sobre $I$ la cota $D'_A\le(\log n)^2$ vale simultáneamente con probabilidad tendente a uno. Como $D_B+D_C\le T/2$ en $Y_M$, allí se cumple el recorte de llegada. Por tanto
$$
 \mathbb P\{F^{\rm ant}_M\ge d^{1/3}/100\}\longrightarrow1,                \tag{17}
$$
también condicionalmente en cada fila admisible, con error uniforme en ellas. Se conserva una proporción positiva de sitios de la fila elegida y en ellos una cantidad creciente de etiquetas. La fracción de las $d$ etiquetas escogidas en un origen que se transporta puede tender a cero.

Incluso condicionando en cualquier $M$, para cada $j$ fijo, la media de la discrepancia $\chi^2$ en $j$ primos distintos elegidos con pesos proporcionales a $1/(p_1\cdots p_j)$ tiende a cero. Hay a lo sumo $d K_M$ primos seleccionados, y en esos $\sum_i W_{p,M}(i)^2\le8/K_M$. Luego (15) da
$$
 \frac1{s_A}\sum_p\frac{d_{p,M}}p\ll \rho^2(1+d)=o(1).
$$
Se aplica la fórmula de producto al muestrear primero con repeticiones el producto numérico de los $1+d_{p,M}$. La probabilidad de índices distintos es $1-o(1)$, pues la mayor probabilidad individual es $O(n^{-u})$. Al condicionar queda una cota $1+o(1)$ para la media del producto en índices distintos, como se quería. Esto no es una cota relativa en todos los residuos de cada lista de $j$ primos.

### 7.2. Sin hipótesis de pérdida, una fila de ternas nuevas

La sustitución de $F^{\rm ant}$ por $F$ en una cota superior uniforme de máximos para estas leyes introduciría una obstrucción real. Doy a todos los primos la clase cero. No hay ninguna terna original en $I$. En la fila $M$ tomo ahora $Y_M=L_M\cap[3n/4,n]$, de tamaño $m_M=K_M/4+O(1)$. Elijo $h=h(n)\to\infty$ con $h\le100\log n$ y pongo
$$
 \theta_{p,M}=\frac{h m_M}{p s_A},\qquad
 \rho=\max_{p,M}\theta_{p,M}\ll h n^{1-3u}=o(1).
$$
Para todos los $p$ uso $W_{p,M}$ uniforme en los residuos de los sitios de $Y_M$ módulo $p$, todos distintos y de la forma $Mj$.
Por (14) la probabilidad condicional de la clase $i$ es al menos $\theta_{p,M} W_{p,M}(i)$ y a lo sumo $\theta_{p,M} W_{p,M}(i)+2/p$. Por tanto para cada $y\in Y_M$ la media condicional de $D'_A(y)$ es $\ge h$. En todos los sitios es $\le h+2s_A$. Si $y\notin Y_M$ es incluso $\le2\rho+2s_A$. En efecto, cada diferencia de $y$ con un sitio de $Y_M$ es no nula y solo la dividen a lo sumo dos primos de $A$.

Para Bernoulli independientes, $\mathbb P(S\le h/2)\le\exp(h/2-(1-e^{-1})h)\le\exp(-h/8)$ cuando la media es al menos $h$, aplicando Markov a $e^{-S}$. Por tanto con probabilidad tendente a uno $D'_A\ge h/2$ salvo en $o(m_M)$ sitios de $Y_M$, por Markov para la cantidad de fallos. Si $h=100\log n$ vale simultáneamente en todos los sitios de $Y_M$ por unión. Con la otra cola de §7.1 y una unión sobre $I$ también se tiene $D'_A\le400\log n$ en todo $I$ con probabilidad tendente a uno. Como $D_B+D_C\le2$ en $I$, no se pierde nada en el recorte $T$.

Para $M'\ne M$ las filas $L_{M'}$ y $L_M$ son disjuntas, pues un sitio común sería un múltiplo positivo de al menos tres primos de la franja. La suma de $D'_A$ en $L_{M'}$ tiene media $O(K_{M'})$ por la cuenta fuera de $Y_M$. Es suma de Bernoulli independientes por primo, pues cada primo solo puede acertar una vez en la fila. La cola exponencial anterior y una unión sobre los a lo sumo $n^{2v}$ productos, con $K_{M'}\ge n^{1-2v}$, dan
$$
 F_M\ge h/16,\qquad \max_{M'\ne M} F_{M'}=O(1),\qquad
 \max_I D'=O(\log n)                                                     \tag{18}
$$
con probabilidad tendente a uno. La fila puede así identificarse por el máximo tras conocer las clases. Fuera de $Y_M$ el tercer momento de $D'$ es $O(1)$ por sitio en esperanza condicional. Dentro es $O(h^3)$. Para verlo, el factorial de orden $j$ de una suma de Bernoulli independientes tiene esperanza a lo sumo la potencia $j$ de la media. Se usan los tres primeros y se añaden a lo sumo dos unidades. Resulta $\mathbb E[E (D')^3\mid M]\ll1+h^3/M=O(1)$. Por Markov existen incluso asignaciones que satisfacen (18) con tercer momento global acotado por una misma constante.

Además de (12), (15) da para **cada** $p,M$
$$
 d_{p,M}\ll\rho^2+\theta_{p,M}^2 p/m_M \ll h^2 n^{1-3u}=o(1).
$$
Así, para cualquier lista de $o(n^{3u-1}/(\log n)^2)$ primos distintos, incluso fijados en función de $M$ antes de los sorteos condicionales, la discrepancia $\chi^2$ de la ley condicional conjunta tiende a cero. Se usa $1+x\le e^x$ en el producto. Si se fija la lista antes de conocer $M$, la cota pasa también a la ley sin condicionar por convexidad. La construcción no da independencia exacta de dos primos ni uniformidad relativa puntual para listas largas.

### 7.3. Cuánta dependencia de la fila exigen esos efectos

Fijo una fila $M$. Como referencia tomo **cualquier** producto $Q=\bigotimes_{p\in A} Q_p$ con $Q_p(i)\le C_1/p$, $C_1$ fijo. Puede ser uniforme o el producto $B^*=\bigotimes_p B_p^*$ de las leyes de fondo de (14). Esta referencia no conoce el sorteo de $M$. Para una ley conjunta $P$ de desplazamientos, acaso condicional en la fila $M$, escribo
$$
 \mathcal D(P\Vert Q)=\sum_{\mathbf i}P(\mathbf i)
                    \log\frac{P(\mathbf i)}{Q(\mathbf i)}
$$
con contribución cero cuando $P(\mathbf i)=0$ e infinita si $P(\mathbf i)>0=Q(\mathbf i)$. Fijada $c_0>0$, se cumplen
$$
 \begin{aligned}
 P(F_M\ge\lambda)\ge c_0,\quad\lambda\to\infty
      &\ \Longrightarrow\ \mathcal D(P\Vert Q)\gg \lambda K_M\log\lambda,\\
 P(F^{\rm ant}_M\ge\lambda)\ge c_0,\quad \lambda\ge1
      &\ \Longrightarrow\ \mathcal D(P\Vert Q)\gg \lambda K_M\log n .
 \end{aligned}                                                         \tag{18a}
$$
La segunda línea usa el corte original $T=n^\gamma$ del §2, con $\gamma<3u-1$. Las constantes pueden depender de $c_0,C_1$ y la franja. Se exige el mismo $p$ de la terna antigua. La prueba admite que se decida el recorte de llegada después de observar todas las clases.

En efecto bajo $Q$ el conteo sin recorte en $L_M$ es suma de Bernoulli independientes, una por primo, con probabilidad $\le C_1|L_M|/p$ y media total $O(K_M)$. Para una etiqueta antigua solo hace falta considerar $\le T|L_M|$ primos, de modo que la media anterior se reduce a
$$
 O(T K_M^2 n^{-u})\ll K_M n^{-(3u-1-\gamma)}.
$$
Para una suma $S$ de Bernoulli independientes de media $m>0$ y $r\ge m$, aplicar Markov a $(r/m)^S$ da $\mathbb P(S\ge r)\le (em/r)^r$ por $\mathbb E (r/m)^S\le\exp(r-m)$. Si $m=0$ y $r>0$ la probabilidad es cero. Con $r=\lambda K_M$, el logaritmo negativo de la probabilidad bajo $Q$ es al menos del orden del miembro derecho correspondiente de (18a). Finalmente, para cualquier suceso $E_0$,
$$
 \mathcal D(P\Vert Q)\ge P(E_0)\log(1/Q(E_0))-\log 2 .
$$
Se aplica Jensen a $x\log x$ por separado sobre $E_0$ y su complemento, y se usa que la entropía de un bit es $\le\log2$. Esto prueba las dos cotas.

**Ajuste de las escalas.** Las dos construcciones alcanzan los órdenes respectivos tomando $Q=B^*$, que cumple $1/(2p)\le B_p^*(i)\le 2/p$ para $n$ grande. En §7.1 se mantiene la hipótesis $w\to0$. La ley de la fila admisible tiene entropía relativa a lo sumo
$$
 \sum_{p\text{ seleccionado}}\rho\log(2p)
              \ll d^{1/3}K_M\log n .
$$
En efecto la entropía relativa entre productos suma las de cada factor, por el logaritmo del cociente. En el factor correspondiente a (14) se usa convexidad en la primera ley y se acota $\mathcal D(W_{p,M}\Vert B_p^*)$ por $\log(2p)$. Por (17) se alcanza el segundo orden de (18a) con $\lambda=d^{1/3}/100$. Incluso si $d$ crece muy lentamente este coste adicional por etiqueta conservada es de orden $\log n$.

En §7.2, sin hipótesis de pérdida, fuera del soporte de $W_{p,M}$ la densidad respecto de $B_p^*$ es $\le1$. En el soporte es $\le1+2p\theta_{p,M}/m_M=1+2h/s_A$. Su probabilidad bajo $P_{p,M}$ es $\le 2m_M/p+\theta_{p,M}$. Sumando las contribuciones positivas resulta
$$
 \mathcal D\left(\bigotimes_p P_{p,M}\,\Big\Vert\, B^*\right)
       \ll h K_M\log h .
$$
Por (18) esto alcanza el primer orden de (18a) con $\lambda=h/16$. Si se mantiene $w\to0$ para el ejemplo de §7.1, los dos ejemplos se pueden comparar a la **misma** media objetivo $\lambda=d^{1/3}/100$, eligiendo $h=d^{1/3}$ en el otro. Se comparan asignaciones de partida diferentes.

**Coste sin revelar la fila.** Sean $P_M=\bigotimes_p P_{p,M}$, $P_*=\sum_M\pi_M P_M$ y $U=\bigotimes_p U_p$. Sea $\mathcal G$ el conjunto de filas admisibles de §7.1 o bien todas en §7.2. Con $L_*=\sum_{M\in\mathcal G}\pi_M K_M$, se obtiene
$$
 \mathcal D(P_*\Vert U)\asymp
 \begin{cases}
 d^{1/3} L_*\log n &\text{en §7.1 bajo }w\to0,\\
 h L_*\log h &\text{en §7.2}.
 \end{cases}                                                          \tag{18b}
$$
En efecto, para todo producto $Q$ de soporte completo, expandiendo los logaritmos se llega a
$$
 \sum_M\pi_M \mathcal D(P_M\Vert Q)=
 \mathcal D(P_*\Vert Q)+\sum_M\pi_M\mathcal D(P_M\Vert P_*).
$$
El último sumando está entre cero y $\log|\mathcal M|$, por $P_*\ge\pi_M P_M$ y la cota de entropía de la ley $\pi$ por Jensen. Con $Q=U$ las minoraciones de (18a) en $\mathcal G$ prueban la cota inferior de (18b), pues $L_*\gg n^{1-2v}$ y el coste de revelar la fila es $O(\log n)$. Para la cota superior se usa $Q=B^*$, con coste condicional nulo fuera de $\mathcal G$. La exactitud de las marginales de $P_*$ da
$$
 \mathcal D(P_*\Vert B^*)=\mathcal D(P_*\Vert U)
                       +\sum_{p\in A}\mathcal D(U_p\Vert B_p^*).
$$
La última suma es no negativa por Jensen. Esto prueba (18b). Para comparar con el mismo $L_*$ se puede usar en §7.2 cualquier conjunto predeterminado $\mathcal G$ de masa $1-o(1)$, tomando $\theta_{p,M}=0$ fuera de él antes de calcular la ley de fondo. En $\mathcal G$ se mantiene toda la prueba, y fuera de él el coste respecto del fondo es cero. Así la uniformidad de los residuos observados uno o dos a la vez es compatible con un coste global grande, incluso descontando todo lo que revela la identidad de la fila.

## 8. Límite del argumento y siguiente ensayo

La diferencia entre (4) y (18) concierne al número de filas. En (4) la divergencia cubriría masa $1-o(1)$ en las **mismas clases originales**. En (18) una sola fila se vuelve grande, su peso es $o(1)$ y todas las ternas son nuevas. En (17) se exige el antecedente $w\to0$. También allí se sigue una sola fila y no se obtiene divergencia del promedio global en la llegada. Por tanto ni (17) ni (18) contradicen la estimación trasladada propuesta en B-277. No se puede deducir de esta última la cota en la fila designada limitándose a verificar los supremos sobre coeficientes o las probabilidades de residuos en uno y dos primos.

El diseño del [anexo A de la lectura de B-253](../../reviews/lectura_copias/informe.md) preserva cuentas en bloques pero no el paso de las filas. El uso aritmético nuevo en (5) y (7) exige la identidad $y-x=jqr$ para la misma etiqueta de pareja en ambos sitios. La igualdad de tamaños de las clases y la unicidad de la terna solas no dan esa identidad. Por ejemplo, con la fila abstracta $\{1,\ldots,9\}$ y doce primos auxiliares distintos mayores que nueve por cada uno de los centros $1,3,5,7$, doy a cada primo la clase de su centro. Al trasladar las clases auxiliares por uno sobreviven las 48 etiquetas en la misma fila de tamaño nueve, cada una una sola vez. Esto refuta (5) si solo se presupone la longitud y la unicidad para las ternas de esa fila. No se pide que el modelo de nueve sitios satisfaga las demás cuentas del anexo. En el anexo citado tampoco se trata la misma franja de exponentes. No empleo su conclusión como premisa ni la interpreto como contraejemplo aritmético. Las leyes de marcas de [B-259](../espectro_farey/alcance.md) y [B-275](../ondas_exactas/alcance.md) comparan otras observaciones. Aquí revelar $M$ puede distinguir una sola pareja de una masa de orden $1/M$.

### 8.1. El primer término que queda con etiquetas nuevas

Se puede aislar sin invocar B-277. Vuelvo al desplazamiento **común** $t$ uniforme de 1 a $n$. Dejo $\mathcal E$ formada por las ternas originales de grado $\le T$ en todo $I$. Defino
$$
 N_M(t)=\frac1{K_M}\#\{p:(p,q,r)\in V_t\setminus\mathcal E,\quad
                       y\in[3n/4,n],\quad D'(y)\le T\}.
$$
Aquí «nueva» significa ajena a la lista original **recortada**. Uniformemente en las clases,
$$
 \mathbb E_t\sum_M\pi_M |N_M(t)-s_A/4|^2=o(1).                          \tag{19}
$$
Para la versión $G_M(t)$ sin suprimir ninguna etiqueta ni imponer el grado de llegada, cada primo da a lo sumo un acierto. En $m=K_M/4+O(1)$ sitios de llegada sus $m$ residuos de $t$ son distintos. La misma cuenta de residuos de §5, con $J=n$, da
$$
 \mathbb E_t |G_M(t)-s_A/4|^2\ll K_M^{-1}+n^{2v-1}.
$$
La supresión de $\mathcal E$ cuesta en media de valores absolutos $\ll T n^{1-3u}=o(1)$, pues esa lista tiene $\le T(K_M+1)$ etiquetas en la fila, cada una de probabilidad $\le m(1/p+1/n)$. Aquí $\gamma<3u-1$ por los extremos de la franja. El recorte de llegada cuesta a lo sumo
$$
 \frac1{s_Bs_C}\mathbb E_t E D_B D_C D'_A\,1_{D'>T}=o(1).
$$
En efecto $E D_B D_C 1_{D'>T}=o(1)$ uniformemente por (2) en las clases de llegada, y $\mathbb E_t D'_A(y)^2=O(1)$ en todo sitio por la cuenta de parejas sobre $t$. Basta Cauchy con peso $D_B D_C$. Así $\Delta=G_M-N_M\ge0$ tiene media conjunta $o(1)$ y norma dos acotada al estar dominada por $G_M$. La desigualdad $\Delta^2\le\Delta(s_A/4+|G_M-s_A/4|)$ da también media cuadrática $o(1)$.

**Primer ensayo pendiente.** Escribo $R_M$ para la izquierda de (4). Para una proporción fija positiva de $t$ propongo intentar una cota por constante para
$$
                 \sum_M\pi_M R_M N_M(t).                               \tag{20}
$$
Bajo $w\to0$, (4) y (19) obligarían a divergencia para una proporción $1-o(1)$ de los $t$. La novedad del ensayo respecto de cargar la misma etiqueta es que aquí las dos posiciones $x,y$ son distintas, y el primo de llegada $p'$ también difiere del original $p$. Al abrir el producto, comenzar por $z=y-x$ en vez de por las ternas. Cada $z$ admite a lo sumo un producto $M=qr$ de las bandas y la congruencia simultánea de $x$ en $p,p',q$ determina a lo sumo un entero del intervalo, pues $pp'q>n$. Quedan la restricción módulo $r$, los dos recortes y la suma en $p,p',z$. Suprimir la restricción de $r$ perdería información justamente en ese paso. Esta separación identifica dónde tendría que entrar un argumento aritmético nuevo. No he probado la cota de (20), ni he deducido de (19) una ventaja en el traslado excepcional. Las dos preguntas originales siguen abiertas.

## 9. Fuentes, controles y relevo

Trabajé en la copia del encabezado, sin remoto Git, sin cambiar el catálogo ni las fuentes. Entre la base de reserva y esta copia solo varió el registro de coordinación. Cotejé la ficha y su reserva con la referencia local `main` en `0b838081abbba2676f6792108297a12ff19c6afa`, versiones 100/13/192. Coinciden la asignación, la ficha y las siete fuentes. Los cambios de estado de B-278 y B-279 no se usan aquí. El manuscrito y los controles se hicieron sobre la copia 98/13/190.

La lectura del diario, del historial y de B-277 fue parcial, centrada en los pasos pertinentes de §§1–2, 7.1 y 8 de ese manuscrito. De B-253 leí la prueba finita y el dictamen con su anexo, y de B-266 la demostración del recorte de §3 y la cuenta centrada de §7. De B-259 y B-275 se consultaron los alcances indicados en la ficha. Las únicas estimaciones previas utilizadas sin volver a demostrarlas son las de la prueba escrita revisada de B-253 (1) en el paso de (2). En particular no presupongo la identificación de una fila adaptativa con una fila ponderada en promedio, ni uso entradas externas de B-277.

Huellas SHA-256 relativas a la raíz de la copia.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
bd3982f02cc10e8989c21a9f8ef2f03b0914a97c496cb6be6994c3c748161244  docs/research/priority-state.json
15ed1208927166cd9a2afb3b2ffb5324ec3b85e289c3a78fcffbf38a5c19216e  research/packets/cuadrado_uniforme/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  research/packets/cuadrado_uniforme/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  research/packets/ondas_exactas/verificar.py
d65da565e98ef4ea1b78cdb7bcdec9200ab8708cd27e3678e15cf391e1217e35  research/packets/tercero_recortado/verificar.py
~~~

El [verificador](verificar.py) usa la biblioteca estándar de Python 3.12.14. Ejecuté desde la raíz de la copia los siguientes comandos, también para cada uno de los otros cinco programas de la tabla cambiando la ruta. Acoté cada proceso con `subprocess.run` a ocho segundos y con `RLIMIT_AS` a 2 000 000 000 bytes. En los seis programas dieron códigos 0 y 10 para positivo y negativo respectivamente, `CONTROL_OK` y `VIOLATION:` por salida estándar, sin mensajes de error e idénticas salidas con y sin optimización. Las cuatro ejecuciones propias duraron menos de dos segundos cada una en la comprobación conjunta y ninguna de las demás superó los tres segundos.

~~~sh
python3 -B research/packets/tercero_recortado/verificar.py
python3 -B -O research/packets/tercero_recortado/verificar.py
python3 -B research/packets/tercero_recortado/verificar.py --self-test
python3 -B -O research/packets/tercero_recortado/verificar.py --self-test
~~~

~~~text
CONTROL_OK resonancia ([48, 42, 0, 0, 3, 48], 48) sitios [16, 68, 1664, 27444, 23036, 7218, 4, 5] fracciones (146, 32, 211, 32, [189, 4585, 857]) traza (10000, 41979319, 101250) criba 90 leyes (19448, 1102, 212686133, 3657830400, 12, 180) fila [24, 0, 0, 0]
VIOLATION: omitir la excepción qr|t M 10403 t 10403 comunes 48 tope 36
~~~

* El mutante borra $M\nmid t$ de (5). Con $q=101,r=103$, $n=8M+1$, las clases de ambos son las de 1. Se eligen seis primos distintos adicionales por sitio en los primeros ocho de la fila. Tras $t=M$ sobreviven 48 etiquetas y el tope indebido sería 36. Con $t=-M$ se pierden seis por el borde. La última cifra de ese grupo prueba el ejemplo abstracto de §8.
* En $n=10\,000$ se contrastan cuatro asignaciones, incluidos cero, centro común y centros parciales, 16 aplicaciones de Cauchy, la suma de las probabilidades de §3.2 y 1664 recuentos directos de llegada frente a la enumeración por residuos. Los totales 27 444 y 23 036 distinguen el conteo completo del que retira la lista original y las llegadas de grado mayor que tres.
* La prueba de fracciones usa realmente **toda** la franja con $n=10^9$ y $(u,a,b,v)=(184,185,186,187)/500$, extremos comprobados con potencias enteras. Hay 13, 9 y 13 primos. Para este control finito se toma radio diez y el múltiplo común $c=20\,832\,840$ de los denominadores, con $\beta=6/7$. Las 32 fracciones dan al menos un transporte de grado $\le4$ en los dos extremos. Se cuentan 211 transportes por dilatación. En el control de pares de desplazamientos aparecen 189 casos con $p\mid tt'$, 4585 con determinante entero cero entre los restantes y 857 con determinante no nulo divisible por $p$.
* Se reconstruyen 10 000 paseos y la traza de cuarto orden, 90 cálculos de la criba en progresiones, 1102 identidades para pares de residuos y 19 448 términos de la ley conjunta. Para (18a) y (18b) se verifican desigualdades de Jensen y las descomposiciones de los costes. Los logaritmos se encierran con racionales reduciendo por dos a $1\le x\le2$ y sumando doce términos impares en $t=(x-1)/(x+1)$, con resto entre cero y $2t^{25}/(25(1-t^2))$. Se redondea hacia fuera a múltiplos de $10^{-16}$ en los términos ponderados. Se exige anchura final menor que $10^{-10}$ en cada entropía calculada. El último grupo exhibe una fila con 24 ternas nuevas y tres filas sin ellas.
* Los sistemas pequeños prueban identidades algebraicas, hipótesis de unicidad local y controles de fallo. Fuera del ensayo con las tres franjas exactas no se exige realizar los exponentes asintóticos. Ningún barrido finito prueba los límites.

Ejecuté también

~~~sh
git diff --check
git diff --no-index --check /dev/null research/packets/tercero_recortado/informe.md
git diff --no-index --check /dev/null research/packets/tercero_recortado/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/tercero_recortado --allow-no-receipt --strict-warnings
~~~

Las comprobaciones de espacios terminaron sin diagnóstico, con código 1 por diferencia de contenido en los dos cotejos contra `/dev/null`. El control local dio `Control local OK` con 2579 archivos, 482 módulos, 270 lemas y objetivos, 139 investigaciones y cuatro reservas. La puerta estática pasó sin errores ni avisos, sin recibo ni manifiesto de constantes. Es una prueba escrita de autor con controles finitos, pendiente de lectura independiente y sin verificación en Lean. En la revisión conviene reconstruir las dos ramas de (7), las posiciones de ambas dilataciones en (11), el alcance de la criba en (13), la corrección de las marginales en (14) y la diferencia entre coste condicional y coste global en (18b).
