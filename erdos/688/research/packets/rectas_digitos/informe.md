# B-333 · Cuántas progresiones admiten una representación por rectas

Producción de Codex, `rectas_digitos`, lote 223 del 27 de diciembre de 2026 UTC. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado principal, §8.** Para $1/(e-1)<a<b\le 2/3$, una unión de densidad decreciente forzaría una partición de casi toda la masa en familias con una propiedad geométrica interna. Se conservaría casi toda cada progresión de la familia y cada sitio conservado estaría en un número creciente de filas. Aun borrando cualesquiera $\lfloor\sqrt n\rfloor$ sitios, donde $n$ es el número de filas de la familia, solo habría espacio para **una función independiente más**, aparte de la constante y de $x$, que sea afín por separado en todas esas filas. Para obtenerlo uso el plano tangente de un polinomio de grado mínimo, una cuenta de puntos triples y una selección por inclusión. No hay hipótesis de que las rectas tengan direcciones distintas. Se puede leer §8 inmediatamente después de §1.

**Otros resultados.** El §8.6 da una restricción simultánea sobre los factores primos comunes a los menores de orden $2n-3$, incluso para los propios primos de las filas. El §8.5 permite borrar el tamaño de la fila más corta dividido por un factor que tiende lentamente a infinito. El §7 da un criterio de rango en los propios sitios de los enteros para toda franja. Encuentro además tres obstáculos a trasladar a los enteros el argumento polinómico del [§7 de B-304](../cuatro_saltos/informe.md). Los tres valen para **toda elección de las clases**, incluso cuando estas ya son disjuntas.

1. Con $d$ cifras ordinarias de base prima $q$, $M\le q^d\le M^{C_2}$, o tras una permutación afín, salvo un conjunto de primos de masa recíproca $O(M^{-a/2})$, la parte de cada recta ocupada por imágenes de una fila es $O_{a,d,C_2}(M^{-a/(4d)}\sqrt{\log M})$. Vale incluso para cualquier trozo de la fila con al menos dos imágenes distintas, y para las cartas de §2 pagando su constante $L$. Se puede escoger la recta o carta después de ver la fila. El §3 explica qué se paga por los acarreos.
2. Quitando por completo la exigencia de usar cifras, una representación que permita recuperar la etiqueta desde la diferencia de dos puntos de la carta obliga a que la longitud de la fila esté cerca de una potencia de la característica. Con dimensión, tamaño relativo de las cartas, constante $L$ y listas acotados y un solo cuerpo de volumen comparable a $M$, cualquier codificación de §4 recupera a lo sumo $O(\log\log M/\log M)$ de la masa por este método. El §4 permite varios cuerpos, mapas parciales arbitrarios e incluso un mapa distinto por fila.
3. Al fragmentar las filas en subprogresiones se puede elegir su longitud. Si se conservan **ambos** reconocimientos de la subprogresión, por diferencia de imágenes y por diferencia entera, sigue perdiéndose toda proporción fija. En §5 uso una cota para divisores en intervalos de exponentes decrecientes. En §6 doy una permutación con éxito asintótico completo para clases disjuntas si se quita la segunda exigencia.

Estos obstáculos precisan cuándo fallaría el traslado **antes** de interpolar sobre la unión, incluso si se admiten multiplicidades en esa interpolación. No excluyen otros usos de polinomios. No dan una unión escasa ni una cota general menor que $1/e$ para el #688.

## 1. La magnitud necesaria

Sean $1/(e-1)<a<b<1$ fijos, $M$ un entero creciente, $I=\{1,\ldots,M\}$ y $\mathcal P=\{p\text{ primo}:M^a<p\le M^b\}$. Se elige una clase $z_p\bmod p$ por primo y se pone
\[
 X_p=I\cap(z_p+p\mathbb Z),\qquad K_p=|X_p|=M/p+O(1),\qquad U=\bigcup_p X_p .
\]
En particular, entre dos puntos distintos de una fila, **la diferencia entera identifica el primo**. Dos primos diferentes de la franja tienen producto mayor que $M$. La masa total es
\[
 S=\sum_p K_p=(\log(b/a)+o(1))M.                                      \tag{1}
\]
El objetivo inicial fue conseguir $|U|\ge \delta M$ para alguna franja y alguna $\delta>0$ fija. El primer ensayo fue representar todas las filas por rectas permitiendo los acarreos al leer las diferencias. Los ensayos de refutación fueron cambiar de base, borrar de la prueba la regla de codificación y subdividir las filas. El criterio de parada era una ganancia fija o determinar con prueba el coste de esos pasos y distinguirlo de una obstrucción a la unión misma.

**Entrada elemental de primos.** El binomial $\binom{2m}{m}\le4^m$ contiene todos los primos de $(m,2m]$. Sumando en escalas diádicas se tiene $\sum_{p\le x}\log p=O(x)$ y también $\sum_{p^j\le x,\ j\ge1}\log p=O(x)$, pues los términos con $j\ge2$ cuestan $O(\sqrt x\log x)$. Separando en $\sqrt x$ se obtiene $\pi(x)\ll x/\log x$. En la factorización de $\lfloor x\rfloor!$, las potencias de orden $\ge2$ aportan $O(x)$ por convergencia de $\sum_{k\ge2}\log k/(k(k-1))$ y quitar los suelos de las primeras potencias cuesta $O(x)$. Comparando con la integral de $\log t$ y sumando por partes se sigue
\[
 \sum_{p\le x}\frac{\log p}p=\log x+O(1),\qquad
 \sum_{p\le x}\frac1p=\log\log x+c_1+O(1/\log x),\quad x\ge2.          \tag{2}
\]
En la segunda fórmula el término constante incluye la integral convergente del resto de la primera contra $dt/(t\log^2t)$. Esto prueba (1) y permite intervalos móviles en §4.

**Traslado de B-324, §1.** En el intervalo original $[1,n]$ y un corte fijo $0<t<1/e$, elijo $1/e<c<d<a/(1+a)$ y pongo los primos $n^c<r\le n^d$ al final de la ordenación. En cada fila de estos primos, de longitud real $M_r=n/r+O(1)$ y primer término $s_r$, un primo anterior $p$ descuenta los índices
\[
 i\equiv 1+(z_p-s_r)r^{-1}\pmod p,\qquad 1\le i\le M_r .
\]
Aquí $z_p$ es la clase original. Todos los primos de $(M_r^a,M_r^b]$ están disponibles y preceden a $r$, ya que $(1-d)a>d$. Si $D(x)$ es el número de clases asignadas de primos de $(n^t,n]$ que cubren $x$, el desperdicio es $W=\sum_{1\le x\le n}\max(D(x)-1,0)$. Un sitio cubierto $j>0$ veces se descuenta una vez en cada una de sus $j-1$ filas posteriores. Si en los índices se probase $|U|/M\ge\delta-o(1)$ uniformemente, entonces por (2)
\[
 \frac Wn\ge \delta\log(d/c)-o(1)=\omega-o(1).
\]
La capacidad de todas las clases es $(-\log t+o(1))n$, incluido el redondeo $O(\pi(n))$. Quedarían huecos de proporción positiva para $\exp(-1-\omega)<t<1/e$. Toda cobertura a un corte mayor se extendería a este, luego $\limsup\varepsilon_n\le \exp(-1-\omega)$ con el extremo inferior estricto del #688.

Por ejemplo, para $(a,b,c,d)=(3/4,99/100,37/100,42/100)$ bastaría $\delta=1/5$. Se tiene $(1-d)a=87/200>d$, $e>100/37$ por la serie hasta grado cinco y $\log(b/a)\ge8/33>1/5$. Entonces $\omega\ge (1/5)(5/42)=1/42$ y $\sum_{j=0}^5(43/42)^j/j!>25/9$, dando una cota estrictamente menor que $0{,}36$. Ese $\delta$ queda sin demostrar.

## 2. Qué necesitaría el argumento de rectas

Una **carta** $A\subseteq G=\mathbb F_q^d$ cumple, para todo polinomio de grado total $s$ que no se anula en todo $A$,
\[
                  |\{x\in A:F(x)=0\}|\le (Ls/q)|A|.                  \tag{3}
\]
Se incluyen todas las rectas y subespacios afines con $L=1$, y las imágenes de aplicaciones polinómicas de grado acotado $L$ con todas sus fibras no vacías del mismo tamaño. En efecto se compone con la aplicación. Para un polinomio no nulo en $j$ variables hay a lo sumo $s q^{j-1}$ ceros. Si el grado en la última variable es $r$, fuera de los ceros de su coeficiente principal hay a lo sumo $r$ raíces, y el coeficiente se trata por inducción con grado $\le s-r$.

Llamo **etiqueta** $i$ a una fila o, en §5, a una subprogresión $S_i$ elegida en ella. Escribo $k_i=|S_i|\ge2$ y exijo $\sum_i k_i\le C_0 M$ con $C_0$ fijo. Cada etiqueta dispone de una aplicación inyectiva, posiblemente parcial, a $G$, una carta $A_i$ con $|A_i|\le B k_i$ y constante $L$, y un conjunto de desplazamientos aceptados $D_i\subseteq G$. Un par ordenado $x\ne y$ de $S_i$ cuenta si ambas imágenes están definidas, pertenecen a la carta y su diferencia está en $D_i$. Se pide
\[
 \#\{i:h\in D_i\}\le R \quad(h\in G),\qquad
        T=\sum_i \frac{\#\{\text{pares que cuentan para }i\}}{k_i-1}.  \tag{4}
\]
Así la masa de una etiqueta perfectamente recuperable es $k_i$. No se necesita reconocer el par de partida al ver el desplazamiento. Los datos pueden escogerse tras conocer todas las clases.

### 2.1. Por qué el ensayo merecía la pena

Reconstruyo el paso de [B-304, §7.1](../cuatro_saltos/informe.md) para esta ley, inspirado en [Dvir, *On the size of Kakeya sets in finite fields*](https://arxiv.org/abs/0803.2336). Si $q$ es primo, $q^d\asymp M$, $d,B,L,R,C_0$ acotados y $T\gg M$, la unión $Y$ de las imágenes que se usan tiene tamaño $\gg M$. Si además un entero de $U$ usa solo un número acotado de imágenes globalmente, se deduciría $|U|\gg M$.

En efecto, si $|Y|=o(M)$, hay un polinomio formal no nulo $F$ de grado $s\le d\lfloor |Y|^{1/d}\rfloor=o(q)$ que se anula en $Y$. Basta tomar monomios de exponente $\le\lfloor|Y|^{1/d}\rfloor$ en cada variable y resolver las ecuaciones homogéneas. Las cartas donde $F$ no se anula por completo aportan a $T$ a lo sumo $(Ls/q)\sum_i|A_i|=o(M)$ contando el primer punto.

Para las demás cartas defino $r_A(h)=|\{u\in A:u+h\in A\}|$. Si $r_A(h)> Ls |A|/q$ y $F$ se anula en $A$, entonces $F(\,\cdot+h)$ se anula en $A$ por (3). Iterando se anula en $A+\mathbb F_q h$ porque $q$ es primo. El coeficiente de grado $s$ de $F(u+t h)$ es la parte homogénea superior $F_s(h)$, que debe anularse pues $s<q$. Hay a lo sumo $s q^{d-1}$ de estos desplazamientos y su coste en (4) es $\le 2R s q^{d-1}=o(M)$. Los demás desplazamientos aceptados cuestan a lo sumo $2RBL(s/q)q^d=o(M)$. Esto contradice la hipótesis.

En las cifras de base prima $q$, con $q^d\ge M$, la diferencia de imágenes determina a lo sumo $2^d$ diferencias enteras, levantando cada coordenada a $[-q+1,q-1]$. Así el reconocimiento por sí solo ya se tiene con $R=2^d$ para filas enteras. El primer problema es llevar una fracción de sus puntos a las cartas.

## 3. Un acarreo que bloquea toda una fila

Sea $\phi:I\to G=\mathbb F_q^d$ inyectiva, $M\le q^d\le M^{C_2}$ con $C_2$ fijo. Aquí la característica $\ell$ puede ser menor que $q$. Para $m\ge2$ defino el conjunto de diferencias enteras
\[
 V_m=\left\{\sum_{j=1}^m(x_j-y_j):
       x_j,y_j\in I,\ \sum_{j=1}^m(\phi(x_j)-\phi(y_j))=0\right\}.       \tag{5}
\]
Se admiten repeticiones. Es la lista de posibles errores al interpretar en los enteros una igualdad de dos sumas de imágenes. Un primo es excepcional si divide un elemento no nulo de $V_m$.

**Lema.** Si $2\le m\le M$ y $p\in\mathcal P$ no es excepcional, para cualquier carta $A$ con $E=A\cap\phi(X_p)$ de al menos dos puntos se cumple
\[
         \frac{|E|}{|A|}\ll_{C_2} L\left(\frac1\ell+
                                      \sqrt{\frac{\log M}{m}}\right).
                                                                            \tag{6}
\]
Hay a lo sumo $(2/a)|V_m|$ primos excepcionales en la franja. Tanto la carta como el subconjunto al que se pretenda aplicar la interpolación pueden depender de $p$. No se usa un tope para el número de cartas ensayadas ni una cota para $B$.

**Prueba.** La cuenta de primos sale de $|v|\le m M$ para $v\in V_m$. Tomo el menor entero $x_0$ de la preimagen de $E$, $S_0=E-\phi(x_0)$ y el subgrupo aditivo $H$ generado por $S_0$. Con $k=m-1$ se tiene
\[
                            k S_0\ne H,                                \tag{7}
\]
donde $k S_0$ es la suma de $k$ copias del conjunto. En efecto, de lo contrario, para un $s\ne0$ de $S_0$ se escribiría $-s$ como suma de $k$ elementos. Los $m$ enteros originales menos $x_0$ serían todos múltiplos no negativos de $p$ y al menos uno positivo. Su suma daría un elemento no nulo de $V_m$ divisible por $p$. Esta es la utilidad del orden de los enteros.

Pongo $\alpha=|E|/|A|$ y tomo la medida uniforme $\mu$ en $S_0$. Todo carácter aditivo no trivial de $H$ es de la forma $\exp(2\pi i f(x)/\ell)$, con $f$ lineal sobre $\mathbb F_\ell$, no nula en $H$. Se extiende $f$ linealmente a $G$ completando una base. Cada nivel de $f$ en $G$ es unión de $q/\ell$ hiperplanos afines sobre $\mathbb F_q$ paralelos entre sí. Para verlo, fije cualquier aplicación $\mathbb F_\ell$-lineal no nula $g:\mathbb F_q\to\mathbb F_\ell$. Las $q$ aplicaciones $z\mapsto g(tz)$ son distintas por invertibilidad de los escalares no nulos, y son todas las formas lineales por dimensión. Por coordenadas $f(x)=g(\sum_j t_j x_j)$.

Ninguno de los hiperplanos en cuestión, trasladado por $\phi(x_0)$, contiene $E$ entero, pues $S_0$ contiene cero y genera $H$. Por (3) cada fase tiene probabilidad a lo sumo $L/(\alpha\ell)$. Si $\ell<8L/\alpha$ ya tenemos (6). En otro caso, en cualquier arco de radio $\alpha/(8L)$ medido en vueltas hay a lo sumo $1+\ell\alpha/(4L)$ fases posibles y por tanto masa $\le3/8$. Proyectando sobre el argumento de la media y usando $1-\cos(2\pi t)\ge8t^2$ para $|t|\le1/2$ resulta
\[
 \left|\sum_{s\in S_0}\mu(s)\chi(s)\right|\le 1-\alpha^2/(16L^2)
                          \quad (\chi\ne1).                            \tag{8}
\]
En un punto ausente de $k S_0$, la fórmula de inversión para la suma de $k$ sorteos independientes da
$1\le (|H|-1)\exp(-k\alpha^2/(16 L^2))$.
En efecto al sumar todos los caracteres sobre la diferencia con el punto, se obtiene cero para toda realización. La identidad se sigue multiplicando las sumas geométricas en una base de $H$ sobre $\mathbb F_\ell$, y el término trivial es uno. Ahora $|H|\le M^{C_2}$ prueba (6).

### 3.1. El coste para cifras y para bases elegidas después

Sea $q$ primo, $Q=q^d\ge M$, y represéntese $u x+v\bmod Q$ por sus $d$ cifras de base $q$, con $u$ unidad módulo $Q$. Si las dos sumas de imágenes de (5) son iguales, las diferencias de sumas de cifras son $q e_j$ con $|e_j|\le m$, luego
\[
          u\,t\equiv q\sum_{j=0}^{d-2} e_j q^j\pmod Q,\qquad
          t=\sum_j(x_j-y_j),\qquad |V_m|\le (2m+1)^d .                \tag{9}
\]
El último acarreo se pierde al reducir módulo $Q$. Para cada una de las $(2m+1)^{d-1}$ clases quedan a lo sumo $2m+1$ representantes en $[-mM,mM]$. El razonamiento es invariante al cambiar finalmente las cifras por una transformación afín invertible sobre el cuerpo.

Con $d$ fijo, $Q\le M^{C_2}$ y $m=\lfloor M^{a/(2d)}\rfloor$, salvo $O_{a,d}(M^{a/2})$ primos, (6) da
\[
       |A\cap\phi(X_p)|\ \le\
       \max\{1,\ C_{a,d,C_2} L M^{-a/(4d)}\sqrt{\log M}\,|A|\}.         \tag{10}
\]
Así ni siquiera partir una fila en muchos trozos, con una carta propia comparable al tamaño de cada trozo y con $L$ acotado, permite representar una proporción fija por carta de tamaño creciente. El conjunto de primos excepcionales es común a todas las cartas. La forma de (10) se conserva para el mejor de $J$ mapas de cifras, pagando $J$ en el número de excepciones. En particular con $d\ge2$ se pueden ofrecer **todas** las bases primas $q$ con $M\le q^d\le 2^d M$ y una permutación afín por base. Basta tomar $m=\lfloor M^{(a-1/d)/(2d)}\rfloor$, pues $a>1/d$. En este caso la fracción de (10), cuando hay al menos dos imágenes, es $O_{a,d}(L M^{-(a-1/d)/(4d)}\sqrt{\log M})$. Las excepciones en conjunto tienen masa recíproca $O_{a,d}(M^{-(a-1/d)/2})$.

Hay que controlar los cambios de mapa. Si para cada $p$ se permite multiplicar por su propio inverso módulo $Q$ tras restar su primer punto, la fila de $p\ne q$ pasa a los enteros de $0$ a $K_p-1$. Si $K_p\ge q$, sus primeros $q$ puntos ya dan una recta completa. El mapa depende aquí de la etiqueta, y habría que acotar cuántas imágenes recibe cada punto de la unión.

### 3.2. Sin exigir una fórmula de cifras

El tamaño polinómico en $m$ de (9) es suficiente y se conserva en una familia más amplia. Sea $\Gamma=\{(x,\phi(x)):x\in I\}\subseteq\mathbb Z\oplus G$, $D_0=\Gamma-\Gamma$. Si $|D_0|\le C M$ con $C$ fijo, entonces
\[
                         |V_m|\le C^4 m^{C^8}.                         \tag{11}
\]
Por ejemplo, vale la hipótesis si de toda diferencia de imágenes de dos elementos del intervalo se pueden extraer a lo sumo $R_1$ diferencias enteras posibles y $R_1|G|\le C M$. Se refiere a todas las parejas del intervalo, no solo a las que proceden de una misma fila.

Incluyo la prueba de crecimiento de sumas, mediante el argumento de Petridis para las desigualdades de Plünnecke y los de Ruzsa para diferencias y cubrimiento. Elija $X\subseteq\Gamma$ no vacío que minimice $C'=|X-\Gamma|/|X|\le C$. Para $Y$ finito,
\[
                 |X-\Gamma+Y|\le C' |X+Y|.
\]
Al añadir en orden los $y\in Y$, llámese $X_y$ al subconjunto de $X$ que aporta puntos nuevos de $X+y$. El número nuevo en $X-\Gamma+y$ es a lo sumo $|X-\Gamma|-|(X\setminus X_y)-\Gamma|\le C'|X_y|$, por la elección de $X$. Iterando, $|X-j\Gamma|\le C^j|X|$. Representar cada $t\in jD_0$ una vez como $u-v$, con $u,v\in j\Gamma$, e inyectar $(t,x)\mapsto(x-v,x-u)$ da $|jD_0|\le C^{2j} M$.

Tómese $Y\subseteq3D_0$ maximal con las traslaciones $y+D_0$ disjuntas. Caben a lo sumo $C^8$ en $4D_0$, ya que $|D_0|\ge M$. Por maximalidad $3D_0\subseteq Y+2D_0$. Por tanto $(m+1)D_0\subseteq (m-1)Y+2D_0$, cuyo tamaño es $\le m^{|Y|} C^4 M$ contando las multiplicidades de cada sumando de $Y$. Para cualquier $\gamma_0\in\Gamma$, el conjunto $(V_m\times\{0\})+\Gamma-\gamma_0$ está en $(m+1)D_0$ y tiene $|V_m|M$ elementos por inyectividad. Esto prueba (11).

Con $m=\lfloor M^{a/(2C^8)}\rfloor$ la característica es $>m$ para $M$ grande. En caso contrario, repitiendo $\ell$ veces la misma diferencia de imágenes y rellenando con ceros tendríamos $|V_m|\ge M$, contra (11). Así se obtiene de nuevo una cota de potencia en (6) para todas las cartas a la vez, con $O_{a,C}(M^{a/2})$ primos excepcionales. El ensayo siguiente quita incluso esta hipótesis de pocas diferencias en la gráfica.

## 4. Quitando toda condición aritmética a los mapas

Se ofrecen $J$ espacios $G_j=\mathbb F_{q_j}^{d_j}$ con $q_j=\ell_j^{e_j}$, $\ell_j$ primo, $m_j=d_j e_j\le D$ y $Q_j=q_j^{d_j}\le C M$. Solo $D$ será necesariamente fijo entre estos parámetros. En cada uno se admiten para **cada** etiqueta los datos de (4) con las mismas cotas $B,L,R$. Si un par cuenta en varios espacios, basta que cuente en uno y solo se cobra una vez. Llamo $T$ a la masa así recuperada. Para $M\ge3$ defino
\[
        w=\frac{1+\log(JRCBL\log M)}{\log M},\qquad
        \Theta_D=\{r/m:1\le r\le m\le D\}.                            \tag{12}
\]
Todos los parámetros de coste son $\ge1$. No hace falta que los mapas de etiquetas distintas coincidan ni siquiera en los puntos comunes.

**Teorema para filas enteras.** Con una etiqueta por primo y $S_p=X_p$,
\[
                              T/M\ll_{a,b,D} w .                      \tag{13}
\]
En particular, ni un número $M^{o(1)}$ de espacios y mapas por fila ni costes $R,C,B,L=M^{o(1)}$ permiten recuperar una proporción fija por este procedimiento. Se permiten cambios de espacio según la pareja. Basta en la prueba el presupuesto $\sum_i |D_{i,j}|\le R Q_j$ en cada espacio. La versión puntual de (4) es la que permite la deducción del §2.1.

### 4.1. El paso de los desplazamientos a la longitud

Se puede suponer $w$ pequeño. Sea $\epsilon=1/\log M$. Distribuyo los éxitos entre espacios que los autorizan, eligiendo uno por par. Salvo masa $O_{C_0}(\epsilon M)$ de (4), para todo éxito retenido de etiqueta $i$ en el espacio $j$ se puede exigir
\[
 \begin{split}
 &Q_j\ge\epsilon M/(JR),\qquad |D_{i,j}|\le (JRC/\epsilon) k_i,\\
 &N_{i,j}\ge(\epsilon/J) k_i(k_i-1),
 \end{split}                                                          \tag{14}
\]
siendo $N_{i,j}$ el número de éxitos asignados. En efecto un desplazamiento y una etiqueta cuestan a lo sumo dos unidades, por la inyectividad dentro de la etiqueta, de modo que todos los espacios demasiado pequeños cuestan $\le2\epsilon M$. Para el segundo descarte sumo $k_i$ en las parejas $i,j$ infractoras y uso $\sum_{i,j}|D_{i,j}|\le JRCM$. El último cuesta $\le\epsilon\sum_i k_i$.

Fijada una pareja de (14), abrevio $A=A_{i,j}$, $k=k_i$, $q=q_j$, $d=d_j$. Pongo $\tau=\epsilon^2/(4J^2 RC)$. Los desplazamientos con $r_A(h)\le\tau k$ dan a lo sumo $\tau k|D_{i,j}|\le\epsilon k^2/(4J)$ éxitos, frente a los $\ge\epsilon k^2/(2J)$ de (14). Hay por tanto al menos $\epsilon k/(4J)$ desplazamientos no nulos con $r_A(h)>\tau k$ usados en los éxitos, porque cada uno sirve a lo sumo para $k$ pares. Sea $H$ el subgrupo aditivo que generan. Afirmo que
\[
          \frac{\epsilon k}{4J}\le |H|\le
                    B k\left(1+\frac{2dBL}{\tau}\right)^d .           \tag{15}
\]

La desigualdad derecha es el paso decisivo. Sea $s=\lfloor\tau q/(2BL)\rfloor$. Todo polinomio de grado $\le s$ que se anula en $A$ se anula también en $A+H$. En efecto (3) propaga la anulación a cada traslado generador, como en §2.1, y esto se aplica al polinomio ya trasladado tantas veces como se quiera. Las sumas no negativas de los generadores recorren $H$ por finitud. En campos de extensión aquí se usa el subgrupo aditivo, sin suponer que un único desplazamiento genere una recta sobre el cuerpo entero.

Fijo $x\in A$. El rango de evaluación en $x+H$ de los polinomios de grado $\le s$ es a lo sumo $|A|$, por inclusión de los núcleos. En cambio, todos los monomios con exponentes de $0$ a $q-1$ en cada variable tienen juntos rango $|H|$. Basta restringir a $x+H$ los indicadores puntuales del espacio, productos de los factores $1-(X_i-y_i)^{q-1}$. Divido los exponentes por coordenada en tramos de ancho $v=1+\lfloor s/d\rfloor$. Cada caja es parte de un monomio fijo multiplicado por los monomios de exponentes $<v$ en cada variable, de grado total $\le s$. Su rango es por tanto $\le |A|$. Hay a lo sumo $\lceil q/v\rceil^d\le(1+2dBL/\tau)^d$ cajas. Queda (15), también si $s=0$.

Como $H$ es un subespacio sobre el cuerpo primo de dimensión entre uno y $m_j$,
\[
          |H|=Q_j^\theta,\quad \theta\in\Theta_D,\qquad
              |\log_M k_i-\theta|\le C_D w.                           \tag{16}
\]
La última cota se obtiene tomando logaritmos en (14)–(15) y usando $Q_j\le CM$. Es uniforme en la etiqueta y en el espacio.

### 4.2. Suma de la masa y variante para parejas

En las filas completas $\log_M K_p=1-\log_M p+O(1/\log M)$ uniformemente, de modo que (16) encierra los exponentes de los primos en un número acotado de intervalos de ancho $O_D(w)$. Por (2), para cada uno la suma de $K_p/M$ es $O_{a,b,D}(w)$, ya que el redondeo en toda la franja cuesta $O(M^{b-1})$. Al sumar solo una vez la masa de cada etiqueta y reponer los descartes de (14) se obtiene (13).

También vale esta obstrucción directamente para las parejas de [B-304, §1](../cuatro_saltos/informe.md). Para dos primos distintos $n^u<p,r\le n^v$, con $1/3<u<v<1/2$ fijos, la etiqueta $\{p,r\}$ tiene longitud $n/(pr)+O(1)$ por el resto chino. La diferencia entera de dos puntos distintos del mismo conjunto de aciertos recupera la pareja de primos, pues el producto de tres primos excede $n$. Al reemplazar $M$ por $n$ en (12)–(16), fijar $p$ encierra $\log_n r$ en intervalos de ancho $O_D(w)$. Se suma primero en $r$ por (2) y luego con $1/p$, con error total de redondeo $O(n^{2v-1})$. La masa inicial es $(\tfrac12\log^2(v/u)+o(1))n$ por (2), pero $T=O_{u,v,D}(nw)$.

Esta última conclusión ya vale para cualquier valor de la pérdida en el intervalo. En §7 de B-304 la incompatibilidad se deducía de una pérdida pequeña en el modelo finito. Aquí la variación de las longitudes verdaderas impide esa representación aunque no se pida una pérdida pequeña.

## 5. Subprogresiones de longitud libre

Ahora para cada $p$ se pueden usar tantas etiquetas como se quiera. Cada $S_i$ es una progresión aritmética de $k_i\ge2$ términos en $X_p$, con paso $p r_i$ y $r_i$ entero positivo. Las etiquetas pueden solaparse y se mantiene $\sum_i k_i\le C_0 M$. Además de las reglas de §4, exijo que al ver una diferencia entera $h=y-x$ se pueda proponer una lista de a lo sumo $R_0$ etiquetas, con $R_0$ fijo. Solo cuentan los pares que superan ambos filtros, el de (4) en algún espacio y el de esta lista en los enteros. Esta última condición se da automáticamente cuando de cada diferencia entera se obtienen a lo sumo $R'$ desplazamientos con su espacio, y $R'R\le R_0$.

**Teorema para subprogresiones.** Con (12),
\[
                 \frac TM\ll_{a,b,D,C_0,R_0} w^{1/80}.                \tag{17}
\]
La hipótesis adicional permite pagar cada diferencia entera con coste a lo sumo $2R_0$ en (4). El efecto de elegir $r_i$ después de ver las clases requiere controlar todos los productos posibles de dos intervalos de enteros. Pruebo primero la estimación necesaria.

### 5.1. Divisores en ventanas de exponentes

Para $\theta\in[\theta_0,1]$ con $\theta_0>0$ fijo, $0<\eta\le1$, $1/\log M\le t\le t_0(\theta_0)$ suficientemente pequeño y $N\le M$ entero con $N\ge M^{\theta+t+\eta}$,
\[
 \frac1N\#\{1\le n\le N:\exists d\mid n,\ |\log_M d-\theta|\le t\}
                    \ll_{\theta_0} t^{1/40}/\sqrt\eta .               \tag{18}
\]
Esta es una variante de la cuenta de productos de Erdős. Incluyo el argumento por factores primos, sin usar estimaciones externas de la tabla de multiplicar.

Pongo $y=M^t\ge e$. Sea $n$ uniforme de $1$ a $N$, $s_y(n)$ su parte con todos los factores primos $\le y$ y $\Omega_y(n)$ el número de factores primos $>y$ con multiplicidades. Por (2),
\[
 \mathbf E\log s_y(n)\le\sum_{\ell\le y\ {\rm prima}}\frac{\log\ell}{\ell-1}
                      \le\log y+O(1).
\]
Luego $\log_M s_y(n)>t^{9/10}$ cuesta $O(t^{1/10})$ en probabilidad. Para $z=5/4$ se tiene
\[
 \mathbf E z^{\Omega_y(n)}
  \le \prod_{y<\ell\le N\ {\rm prima}}\left(1+\frac{z-1}{\ell-z}\right)
  \ll t^{-(z-1)} .
\]
En efecto, para cada $\ell>y$ se desarrolla $z^{\nu_\ell(n)}$ como $1+\sum_{j\ge1}(z^j-z^{j-1})1_{\ell^j\mid n}$ y se usa $\Pr(d\mid n)\le 1/d$ en el producto de coeficientes positivos. La última cota viene de (2), pues $\log N/\log y\le1/t$. Por Markov la excepción $\Omega_y(n)>z\log(1/t)$ tiene probabilidad $O(t^{z\log z-z+1})=O(t^{1/40})$.

En lo que queda, si existe el divisor, su parte $e$ formada por factores $>y$ cumple
\[
        M^{\theta-t-t^{9/10}}\le e\le M^{\theta+t},\qquad
        n=e f .
\]
La ventana empieza al menos en $M^{\theta_0/2}$ tomando $t_0$ pequeño. Sean
\[
   g(j)=2^{-\Omega_y(j)},\qquad
   g_1(j)=g(j)\,1_{\{s_y(j)=1\}},\qquad \lambda=z\log 2 .
\]
En toda representación válida $1\le t^{-\lambda}g_1(e)g(f)$. No se exige unicidad de la representación. Las dos funciones son completamente multiplicativas y toman valores entre cero y uno.

Para cualquiera de ellas, que denoto por $v$, y $Y\ge2$ se tiene
\[
   \sum_{j\le Y}v(j)
       \ll \frac Y{\log Y}\prod_{\ell\le Y\ {\rm prima}}
                                      (1-v(\ell)/\ell)^{-1}.           \tag{19}
\]
En la suma con $\log j$ se escribe $\log j=\sum_{\ell^k\mid j}\log\ell$ con $\ell$ primo y $k\ge1$. Al agrupar por $m=j/\ell^k$, el factor restante cuesta $O(Y/m)$ por la cota de potencias primas de §1. Se usa después $\sum v(m)/m$ menor o igual que el producto de (19). Los $j\le\sqrt Y$ se acotan directamente y en el resto se divide por $\tfrac12\log Y$.

Para $M^\eta\le Y\le M$ la media de $g$ es $\ll\sqrt{t/\eta}$, pues para $Y\ge y$ el producto en (19) es $\ll\sqrt{\log Y\log y}$ por (2). Si $Y<y$ basta la cota uno. Para $Y\ge M^{\theta_0/2}$ y $Y\le M$ el producto para $g_1$ es $\ll t^{-1/2}$, usando solamente los primos mayores que $y$. Por (19), en la ventana de $e$ se sigue
\[
       \sum_e g_1(e)/e
             \ll_{\theta_0} t^{-1/2}(2t+t^{9/10}+1/\log M).
\]
Basta dividir desde el extremo superior en tramos de razón dos y aplicar (19) en el extremo alto de cada uno. Al sumar primero en $f\le N/e$ se puede usar la cota para $g$ porque $N/e\ge M^\eta$. La probabilidad buscada, fuera de las excepciones, es por tanto
\[
   \le \frac{t^{-\lambda}}{N}\sum_e g_1(e)\sum_{f\le N/e}g(f)
           \ll_{\theta_0} t^{9/10-\lambda}/\sqrt\eta.
\]
Se tiene $9/10-\lambda>1/40$ por $\log 2<7/10$ y $z\log z-z+1>1/40$ por los primeros cuatro términos de la serie alternada de $\log(1+1/4)$. Esto prueba (18).

### 5.2. Aplicación a todos los trozos de una fila

Descarto primero la masa $O_{C_0}(M/\log M)$ de (14), que sigue siendo válida al añadir una condición a los éxitos. Escribo $s=C'_D w\ge (\log\log M)/\log M$ con $C'_D\ge1$ suficientemente grande en (16), y $\eta=s^{1/80}$. Se puede suponer $s$ tan pequeño como haga falta. Para cada $\theta\in\Theta_D$ considero las etiquetas con
\[
                    M^{\theta-s}\le k_i\le M^{\theta+s}.
\]
En cualquier fila, el coste de todas las etiquetas consideradas es $\le4R_0 K_p$ porque hay menos de $2K_p$ diferencias enteras con signo. Como $k_i\le K_p$, los primos con $K_p<M^{\theta+2\eta}$ que aportan algo tienen $\log_M K_p\in[\theta-s,\theta+2\eta]$. Por (2) cuestan en total $O_{a,b,R_0}(\eta M)$.

Para cada una de las otras filas pongo $N=K_p$. La magnitud de la diferencia de índices tiene la forma $m=r_i l$, con $1\le l<k_i$ y $r_i(k_i-1)\le N-1$. Los $m<N M^{-s}$ cuestan $O(R_0 N M^{-s})$. Para todos los demás
\[
                  k_i M^{-s}/2\le l<k_i,\qquad
                            |\log_M l-\theta|\le3s .
\]
Así $m$ tiene un divisor en la ventana de (18) con $t=3s$, $\theta_0=1/D$ y $N\ge M^{\theta+2\eta}\ge M^{\theta+t+\eta}$ para $s$ pequeño. La cuenta simultánea de diferencias admisibles en esa fila es $O_D(N s^{1/40}/\sqrt\eta)$, y por cada una de las dos orientaciones se paga a lo sumo $2R_0$. Con $\sum K_p=O(M)$, $M^{-s}\le1/\log M$ y el número acotado de exponentes, se obtiene
\[
                  T/M\ll \eta+s^{1/40}/\sqrt\eta+1/\log M
                       \ll w^{1/80}.
\]
La pérdida de proporción de (17) se refiere a las diferencias que el método puede conservar. No es una cota para el tamaño de $U$.

## 6. Qué hipótesis son sustanciales

**Clases con y sin intersecciones.** Las cotas anteriores son uniformes en los inicios. En particular para $z_p=0$ todas las filas son disjuntas, ya que el intervalo empieza en uno y $pr>M$ para primos distintos. Tienen densidad de unión $\log(b/a)+o(1)$. Si se centran en $1$, solo comparten ese punto y la densidad es la misma con error $o(1)$. Para clases independientes uniformes la esperanza de la densidad es $1-\prod_p(1-1/p)=1-a/b+o(1)$ por (2). En todos estos casos la masa susceptible de recuperación sigue sujeta a (13) y, con el filtro entero, a (17).

**Una codificación que sí recupera los trozos mediante diferencias en el cuerpo.** Quito el filtro de diferencias enteras del §5. Tomo un entero impar $d\ge3$ con $1/d<1-b$ y $M=q^d$ con $q$ primo impar creciente. En las filas disjuntas de clase cero, divido cada una en bloques consecutivos de $q$ términos y descarto el último resto. Se pierden a lo sumo $q M^b=o(M)$ incidencias. Hay menos de $q^{d-1}$ bloques porque son disjuntos y (1) tiene coeficiente $<1$.

En $\mathbb F_q^{d-1}$ sea $B_0$ la transformación con bloques $(x,y)\mapsto(\nu y,x)$ para un no cuadrado $\nu$. Existe un no cuadrado porque los cuadrados no nulos tienen dos preimágenes. Las rectas
\[
             L_u=\{(t,B_0 u+t u):t\in\mathbb F_q\},
                       \qquad u\in\mathbb F_q^{d-1}                    \tag{20}
\]
son disjuntas y cubren el espacio. En efecto $B_0+t\,{\rm Id}$ es invertible para todo $t$ por $t^2\ne\nu$. Asigno una $u$ distinta a cada bloque y envío sus términos en orden a $L_u$. Se extiende a una permutación global del intervalo sobre $\mathbb F_q^d$ completando las dos partes no usadas de igual cardinal. Una diferencia de imágenes del mismo bloque tiene primera coordenada $r\ne0$ y el resto $ru$, por lo que recupera el bloque. Las cartas son rectas con $B=L=R=1$, un solo espacio, y $T=(\log(b/a)+o(1))M$.

Por el contrario, en cada fila las diferencias enteras son las mismas $2(q-1)$ para todos sus bloques. Con la lista entera de tamaño $R_0$ el coste recuperable sería a lo sumo $4R_0 q M^b=o(M)$ en total. Esto prueba que ese filtro introduce una restricción real, incluso con una sola permutación y rectas completas. También explica por qué (13) para filas enteras no se aplica sin cambios al reconocimiento de fragmentos.

### 6.1. Límite y siguiente ensayo

La primera vía falla en (7), que fuerza concentración en caracteres aun al ofrecer muchas cartas. El segundo ensayo evita la aritmética del mapa, pero la propagación de **todos** los polinomios de un mismo grado impone (16). El tercero retira la obligación de conservar el tamaño de cada fila y encuentra (18) si la diferencia entera debe identificar también el trozo. Los tres argumentos son previos a cualquier ganancia en el grado de interpolación sobre $U$ que se pudiera obtener con multiplicidades.

Queda una vía que sobrevive a los tres, ilustrada por (20). Para $q$ primo, $d$ fijo, $q^d\asymp M$ y $1/d<1-b$, cortar en bloques de $q$ términos y buscar una sola aplicación de los sitios a $\mathbb F_q^d$ que sea afín en los índices dentro de muchos bloques y proporcione $\gg M/q$ direcciones distintas. El filtro por diferencia entera se omitiría. Se necesitan pocas imágenes por sitio común. El primer paso comprobable es estudiar el espacio de funciones escalares con segunda diferencia nula en cada bloque elegido. Dos bloques con vectores de pendientes proporcionales para **toda** elección de coordenadas no pueden dar direcciones distintas. La función $x\bmod q$ por sí sola tiene pendiente $p\bmod q$ en todos los bloques de $p\ne q$. Habría que separar muchas de las formas lineales de pendiente simultáneamente, permitiendo retirar bloques de poca masa. Si en un sistema de masa fija se consiguen $\gg M/q$ formas no proporcionales, coordenadas lineales aleatorias dan la separación necesaria como se demuestra a continuación.

Sea $V$ ese espacio de funciones escalares. De una colección de formas de pendiente no nulas, dos a dos no proporcionales, conservo $N\asymp q^{d-1}$ de ellas con $N\le q^{d-1}/4$. Elijo $d$ funciones independientes uniformes de $V$. Cada vector de pendientes es uniforme en $\mathbb F_q^d$ y cada par es independiente por sobreyectividad de la aplicación a dos formas. El número esperado de ceros es $N/q^d$ y el de pares no nulos con la misma dirección es $\le\binom N2(q-1)/q^d$. Se pueden conservar $\ge N/2$ vectores no nulos de direcciones distintas retirando a lo sumo uno por conflicto. La aplicación de los sitios dada por las funciones lleva los bloques correspondientes a rectas completas de direcciones distintas. Un desplazamiento no nulo determina su bloque, y §2.1 aplicado a ellos daría $|U|\gg M$. Falta probar que las coincidencias verdaderas dejan suficientes formas no proporcionales para alguna selección de bloques. No se ha deducido la separación ni una mejora de la cota general.

### 6.2. Una restricción aritmética para ese siguiente ensayo

La proporcionalidad tiene una prueba dual exacta. Tomo $q$ primo, $q^d\asymp M$, $1/d<1-b$ y bloques de $q$ términos consecutivos, disjuntos dentro de cada fila. Escribo los puntos del bloque $i$ como $x=b_i+p_i t$ con $0\le t<q$. En lugar de la pendiente en $t$ uso la pendiente en $x\bmod q$, dividiendo por $p_i$ invertible. Las funciones de §6.1 son exactamente las dadas en cada bloque por $A_i+x B_i$ con los valores iguales en las intersecciones. Todas las formas $B_i$ valen uno en la función $x\bmod q$, luego dos son proporcionales si y solo si son iguales como formas.

Para dos bloques $i,j$, esa igualdad equivale a que existan pesos $\rho_{k,x}\in\mathbb F_q$ para las incidencias, que cumplan
\[
  \sum_{k\ni x}\rho_{k,x}=0,\qquad
  \sum_{x\in k}\rho_{k,x}=0,\qquad
  \sum_{x\in k}x\rho_{k,x}=1_{k=i}-1_{k=j}.                           \tag{21}
\]
En efecto, se añaden incógnitas $Y_x$ y se escriben las ecuaciones $A_k+x B_k-Y_x=0$. La combinación con esos pesos es $B_i-B_j$. El recíproco se sigue porque las formas que anulan el núcleo de una matriz son el espacio generado por sus filas, por eliminación de Gauss. En el soporte de un certificado, cada sitio necesita al menos dos incidencias. Cada bloque distinto de los dos señalados necesita al menos tres si participa, ya que las abscisas son distintas módulo $q$ en un bloque.

Hay una condición adicional si en una subfamilia conexa de $h\ge2$ bloques **todas** las pendientes normalizadas están forzadas a coincidir por sus intersecciones internas. La conexión es por puntos comunes. Entonces
\[
                            M^a < (2h-2)!\,q^{h-1}.                   \tag{22}
\]
Para probarlo uso incógnitas de intercepto $u_i$ y pendiente $v_i$ ahora en el índice $t$. Las ecuaciones de intersección son
\[
                         u_i+t_i v_i=u_j+t_j v_j
\]
con $0\le t_i,t_j<q$ enteros. Sobre el cuerpo, con todas las pendientes normalizadas iguales, solo hay las dos libertades del intercepto común y la pendiente común en $x$. Fijo $u_1=0$ restando una constante. En las $2h-1$ columnas restantes hay $2h-2$ filas de rango completo módulo $q$. Sus menores máximos con los signos alternos forman un vector entero no nulo del núcleo de esas filas por desarrollo del determinante. Sobre los racionales el núcleo de las filas elegidas tiene dimensión uno y contiene el vector de interceptos $b_i-b_1$ y pendientes $p_i$. Este último vector es primitivo porque hay al menos dos primos distintos entre las pendientes, al existir una intersección y ser disjuntos los bloques de una misma fila. Por Bézout, el vector de menores es un múltiplo entero no nulo del vector primitivo. Cada menor correspondiente a una pendiente elimina una columna de pendiente y solo conserva $h-1$ columnas con entradas de módulo hasta $q$ y $h-1$ de módulo hasta uno. El desarrollo por permutaciones da (22).

En particular, para cualquier $h$ fijo con $h-1<ad$ esa coincidencia total es imposible cuando $M$ es suficientemente grande. Es importante exigir la igualdad por las ecuaciones **internas**. (22) no impide que dos pendientes se igualen por (21) usando muchos otros bloques que no compartan esa pendiente. La siguiente pregunta es si se pueden escoger $\gg M/q$ bloques de modo que no haya (21) para ningún par de ellos con pesos en los bloques elegidos. Esto bastaría por §6.1. En ese enfoque interesan los certificados de soporte mínimo en que hay al menos dos clases distintas de pendientes normalizadas entre los bloques auxiliares.

## 7. Una salida sin campo finito común ni cortes de longitud

Hay una alternativa al cambio de espacio. Se puede aplicar el argumento de la parte homogénea **directamente con funciones de los sitios con valores en $\mathbb Q$**. Ningún número de coordenadas, cota de altura, lista ni reconocimiento por desplazamientos figura en el siguiente criterio.

Para una fila $X_p$ pongo $K_p=|X_p|$ como antes. Para cada entero $l\ge1$ sea
\[
  \mathcal P_l=\{p: K_p>l\},\qquad
  V_l=\{f:U\to\mathbb Q:\ \forall p\in\mathcal P_l,\
              f(x)=a_p(f)+b_p(f)x\ \text{en } X_p\}.
\]
En la definición de $V_l$ se pueden incluso elegir subfamilias decrecientes de $\mathcal P_l$. La versión que enuncio conserva todas las filas largas. Las formas lineales de pendiente $b_p$ están bien definidas porque $K_p\ge2$ y todas valen uno en la función identidad. Sea $R_l$ el rango de los vectores
\[
          \left(\prod_{\nu=1}^l b_p(f_\nu)\right)_{p\in\mathcal P_l},
                   \qquad f_1,\ldots,f_l\in V_l .
\]
Es cero para una familia vacía. Se pueden usar menos de $l$ factores completando con la identidad. El criterio es
\[
                        \boxed{\quad |U|\ \ge\ 1+\sum_{l\ge1} R_l .\quad}     \tag{23}
\]
Aquí $M$ es bastante grande para que $U\ne\varnothing$.

**Prueba.** Para cada $l$ se eligen $R_l$ productos de funciones cuyas pendientes multiplicadas dan vectores independientes. Tomo los productos puntuales como funciones sobre $U$, junto con la constante uno. En una supuesta relación lineal no nula considero el mayor grado $l$ que participa. Si es positivo, en cualquier $X_p$ con $K_p>l$ todas las funciones elegidas que aparecen en la relación son polinomios en $x$ de grado acotado por su propio grado de producto. Esto usa la inclusión de las familias de filas. El polinomio resultante tiene más de $l$ raíces distintas y por tanto coeficiente superior nulo. Al recorrer esas filas se obtiene una relación entre los $R_l$ vectores independientes. El caso de la constante sola es inmediato. Se cuentan así funciones independientes en un espacio de dimensión $|U|$.

Se tiene $\sum_{l\ge1}|\mathcal P_l|=S-|\mathcal P|=S-o(M)$. Por tanto bastaría, para **alguna** franja y toda asignación, un promedio separado de cero de $R_l/|\mathcal P_l|$ con pesos $|\mathcal P_l|$. En la franja numérica de §1 bastaría un promedio de $3/4-o(1)$, pues
\[
                  \frac34\log(33/25)\ge \frac34\frac8{29}>\frac15 .
\]
Se usó $\log t\ge 2(t-1)/(t+1)$ para $t\ge1$, por derivación. Si $|U|=o(M)$ la conclusión inversa de (23) es obligatoria **también para toda elección decreciente de subfamilias**, al medir el rango total por $M$. El resultado no exige independencia de las propias formas de pendiente. Incluso con dos coordenadas que den pendientes $1$ y $b_p$, los productos de grado $l$ ya tienen rango igual al mínimo de $l+1$ y el número de valores distintos de $b_p$, por Vandermonde.

### 7.1. Dónde puede caer el rango

En cualquier familia concreta, si se consiguen $N$ formas de pendiente distintas, la coordenada identidad permite separarlas dos a dos por una sola función racional. En efecto un número finito de hiperplanos propios no cubre un espacio vectorial sobre $\mathbb Q$, como se ve multiplicando sus formas definitorias y evaluando el polinomio no nulo en una cuadrícula suficientemente grande. Pero el argumento de Vandermonde anterior por sí solo no alcanza la proporción. En las franjas de este informe $\sum_{l\le\max K_p}(l+1)=O(M^{2-2a})=o(M)$. Hay que aprovechar más coordenadas efectivas o una geometría distinta.

En el criterio racional sí puedo excluir algunas igualdades de dos pendientes sin exigir la coincidencia global de (22). Considérese cualquier sistema de igualdades entre las representaciones afines de bloques en puntos comunes, ahora **sobre $\mathbb Q$**, con $h$ bloques que participan. Para cada bloque $k$ usemos como origen el menor sitio de ese bloque que se usa en las ecuaciones, y sea $L_k$ el máximo entre uno y el diámetro de los índices usados en el bloque. Se escribe el sitio como $c_k+p_k t_k$ con $0\le t_k\le L_k$ y la función como $u_k+v_k t_k$. Si dos pendientes normalizadas $v_i/p_i$ y $v_j/p_j$, con $p_i\ne p_j$, son iguales en toda solución por estas ecuaciones, entonces
\[
                        p_i\ \le\ 4^{h-1}\prod_{k\ne i} L_k .         \tag{24}
\]
Vale también al intercambiar $i,j$ y con filas enteras como bloques.

En efecto, la matriz de igualdades tiene rango $r\le2h-2$ porque admite constantes y la función identidad. La columna de $v_i$ está en el espacio generado por las demás, pues en la identidad $v_i=p_i\ne0$. Selecciono una base de $r$ columnas que no la incluya y $r$ filas que den un menor no nulo $D$ en esa base. Doy a $v_i$ el valor $D$ y a las demás variables libres el valor cero. Por Cramer las variables básicas son enteras y la solución vale en todas las filas. Por la igualdad forzada, $p_j D=p_i v_j$ y por tanto $p_i\mid D$. Dividiendo cada columna básica de pendiente por el correspondiente $L_k$ se obtiene una matriz cuyas filas tienen norma euclídea $\le2$, al haber a lo sumo cuatro entradas de módulo $\le1$. El valor absoluto del determinante es a lo sumo el producto de las normas, por ortogonalización. Luego $|D|\le2^r\prod_{k\ne i} L_k$, lo que prueba (24).

Por ejemplo, si los índices que intervienen en cada bloque tienen diámetro $\le L$ con $L\ge1$, se requieren más de $1+a\log M/\log(4L)$ bloques. Una igualdad solo módulo $q$ puede deberse a la anulación de un menor al reducir y no permite concluir (24). Esto explica las distintas hipótesis de (22) y (24).

## 8. Reducción a familias en las que solo cabe una función afín adicional

Esta es la conclusión geométrica principal. Es independiente de §§2–7. Retira por completo la exigencia de dibujar rectas con direcciones distintas. Tampoco se necesita suponer que la representación evite planos grandes. Se obtiene una condición interna de cada familia que habría que tratar todavía, **incluso después de borrar sitios**. La prueba usa el argumento polinómico para incidencias de rectas en característica cero, en especial las ideas de gradientes y puntos planos de Guth y Katz, y de Elekes, Kaplan y Sharir. Doy la demostración elemental que necesito, sin invocar un teorema de incidencias.

Sea $\mathcal A$ una familia de $N\ge1$ filas de §1. También se permiten conjuntos finitos de números racionales $X_i$ cualesquiera si dos filas distintas comparten a lo sumo un punto. Escribo $K_i=|X_i|$ y $S(\mathcal A)=\sum_{i\in\mathcal A}K_i$. Se pueden marcar algunas incidencias $E\subseteq\{(i,x):i\in\mathcal A,\ x\in X_i\}$. Sean $U_E$ los sitios marcados al menos una vez y
\[
 V(E)=\left\{(A_i,B_i)_{i\in\mathcal A}\in\mathbb Q^{2N}:
   A_i+x B_i=A_j+x B_j\quad
      \text{si } (i,x),(j,x)\in E\right\}.                           \tag{25}
\]
Aquí se cuentan pares de coeficientes aun cuando una fila quede con menos de dos sitios. Siempre hay dos soluciones independientes dadas por la constante uno y por $x$.

**Teorema.** Sean $0<\eta<1$, $L\ge2$ reales, y en este apartado $L$ es un umbral de incidencia. Se puede extraer una colección de familias de filas que no repitan ninguna fila entre ellas, dejando fuera una masa a lo sumo
\[
            \frac{L}{\eta}\left(\left|\bigcup_{\mathcal A}X_i\right|
                                           +40 N^{3/2}\right).        \tag{26}
\]
Cada familia separada $\mathcal B$ de $n$ filas lleva unas marcas $E$, con las siguientes propiedades a la vez.

* En cada fila se marcan más de $(1-\eta)K_i$ sitios, y en cada sitio de $U_E$ se marcan más de $L$ filas.
* $L(|U_E|+40n^{3/2})<\eta S(\mathcal B)$. Para toda partición de las filas en dos partes no vacías de $h$ y $m=n-h$ filas, el número de sitios marcados en ambas es mayor que $40(n^{3/2}-h^{3/2}-m^{3/2})$.
* Para cualquier $Z\subseteq U_E$ con $|Z|\le\sqrt n$, al quitar todas las marcas sobre $Z$ se tiene
\[
             \boxed{\quad \dim_{\mathbb Q} V(E\setminus Z)\le3 .\quad}        \tag{27}
\]
Escribo $E\setminus Z$ por las marcas de los sitios que quedan. Solo intervienen las ecuaciones de $\mathcal B$.

La cota (26) permite la familia vacía de grupos si su miembro derecho es grande. Lo que importa es que en la franja de §8.3, una unión de densidad decreciente **forzaría** (27) y las otras propiedades en grupos que reúnen casi toda la masa.

### 8.1. Una cuenta de puntos triples mediante el plano tangente

Sean $\mathcal L$ a lo sumo $n$ rectas afines distintas en $\mathbb Q^3$. Supóngase que ningún plano contiene más de $\sqrt n$ de ellas. Para una selección finita de puntos marcados en cada recta, sea $\nu(y)$ el número de rectas que marcan $y$. Entonces
\[
                         \sum_y(\nu(y)-2)_+\le13 n^{3/2}.             \tag{28}
\]
Elijo un polinomio no nulo $F$ de grado total mínimo $D$ que se anule idénticamente en todas las rectas. Si hay alguna recta, $1\le D\le \lceil 3\sqrt n\rceil\le4\sqrt n$, pues en grado $d=\lceil 3\sqrt n\rceil$ hay $\binom{d+3}3>n(d+1)$ coeficientes y a lo sumo $d+1$ condiciones lineales por recta. En alguna recta $\lambda(t)=u+tv$ el gradiente $G(t)=\nabla F(\lambda(t))$ no es idénticamente nulo. De lo contrario una derivada parcial no nula en característica cero contradiría la minimalidad.

Llamo triple a un punto marcado por esta recta y al menos dos más. Hay a lo sumo $D-1$ valores de $t$ con $G(t)=0$. En un punto triple donde $G(t)\ne0$, las tres direcciones están en el plano vectorial perpendicular a $G(t)$ y anulan la forma cuadrática de la matriz hessiana de $F$ en ese punto. Esto se obtiene derivando dos veces a lo largo de las rectas. La forma restringida a ese plano es cero, pues una forma binaria cuadrática no nula tiene a lo sumo dos raíces proyectivas. Por polarización, la matriz hessiana aplicada a $v$ es perpendicular al plano. O sea, $G'(t)$ es proporcional a $G(t)$.

Si hay más de $3D$ puntos triples se anulan todos los polinomios
\[
                         G_i G'_j-G_jG'_i
\]
idénticamente, pues tienen grado a lo sumo $2D$ y se anulan en más de $2D$ puntos. Tomando un $G_i$ no idénticamente nulo, los cocientes $G_j/G_i$ son constantes. En característica cero una fracción reducida de derivada cero es constante, pues cada término no nulo de la fracción reducida divide a su propia derivada. Así, en todos los puntos lisos de la recta el plano tangente es un mismo plano afín, pues su normal es fija y contiene a $\lambda$. Las rectas que aportan los triples en estos puntos yacen en ese plano. Cada una corta a $\lambda$ una sola vez. Por tanto hay a lo sumo $\sqrt n$ de estos puntos, aparte de los $D-1$ singulares.

En los dos casos la recta escogida tiene a lo sumo $13\sqrt n$ puntos triples. Al retirarla la suma de (28) baja en el número de esos puntos. Repitiendo, manteniendo el mismo tope $\sqrt n$ incluso cuando quedan menos rectas, se prueba (28).

### 8.2. Selección de la familia y prueba de (27)

Para una colección de marcas $E$ tomo por filas activas aquellas con al menos una marca, de número $n$, y defino
\[
  \Phi(E)=|E|-(1-\eta)\sum_{i\ \mathrm{activa}}K_i
                           -L|U_E|-40 L n^{3/2}.
\]
Si la colección completa de las filas restantes tiene $\Phi>0$, escojo una subcolección de marcas **mínima por inclusión** con $\Phi>0$. Sus filas activas forman el siguiente grupo $\mathcal B$. Si se pudiese borrar una fila de $\le(1-\eta)K_i$ marcas o un sitio de $\le L$ marcas, $\Phi$ no disminuiría. Esto prueba la primera propiedad. La positividad da la primera cota de la segunda propiedad por $|E|\le S(\mathcal B)$. Para una partición en dos partes no vacías $\mathcal C,\mathcal D$, las marcas de cada una por separado tienen $\Phi\le0$. Si $J$ es el número de sitios compartidos,
\[
   0<\Phi(E)=\Phi(E_{\mathcal C})+\Phi(E_{\mathcal D})
                   +LJ-40L(n^{3/2}-h^{3/2}-m^{3/2}) .
\]
En particular
\[
                J>20\min(h,m)\sqrt n .                                \tag{29}
\]
En efecto $1-u^{3/2}-(1-u)^{3/2}$ es cóncava, se anula en los extremos y en $1/2$ vale $1-1/\sqrt2>1/4$.

Borro las marcas de $Z$ como en (27). Si la dimensión fuera al menos cuatro, habría dos soluciones $f,g$ de las ecuaciones que, junto con $1,x$, serían linealmente independientes en el espacio de pares de coeficientes. Dibujo la recta de cada etiqueta
\[
            \lambda_i(t)=(t,A_i(f)+t B_i(f), A_i(g)+t B_i(g)).
\]
En cada sitio restante $x$ las etiquetas marcadas dan el mismo punto al poner $t=x$. No hay un plano afín que contenga todas las rectas porque daría una dependencia entre las cuatro soluciones. No hacen falta una elección genérica ni direcciones distintas.

Ningún plano puede contener $h\ge\sqrt n$ etiquetas, contando las repeticiones. De contenerlas tomo **todas** las etiquetas de ese plano, que dejan $m>0$ fuera. En los sitios fuera de $Z$ las rectas de fuera solo pueden estar presentes junto a las del plano en $m$ sitios en total, por corte de una recta con un plano. Así $J\le m+\sqrt n$, contra (29). Si $h\le m$ se usa $h\sqrt n\ge n$, y si $m<h$ se usa $m\ge1$.

En particular una recta repetida tiene menos de $\sqrt n$ etiquetas. Sustituyo las rectas iguales por una sola con la unión de las marcas. El coste es $\le n^{3/2}/2$, porque dos etiquetas tienen a lo sumo un sitio común y en cada grupo de $r$ iguales se pierden a lo sumo $\binom r2$ incidencias. Las marcas borradas sobre $Z$ costaron a lo sumo $n^{3/2}$. Aplicando (28), y recordando que la primera coordenada recupera el sitio, se obtiene
\[
                        |E|\le2|U_E|+15 n^{3/2}.
\]
Esto contradice $\Phi(E)>0$ con $L\ge2$. Queda (27). Para terminar la construcción se retiran **todas** las filas de $\mathcal B$ y se repite en las demás, volviendo a marcar todos sus sitios. Cuando $\Phi\le0$ para la colección completa restante, se obtiene (26).

### 8.3. Consecuencia para todas las clases de §1

Fijo
\[
                     1/(e-1)<a<b\le 2/3 .
\]
Se tiene $N=|\mathcal P|\ll M^b/\log M$ por (2) y $N^{3/2}=o(M)$ aun en el extremo. Si $|U|=o(M)$, pongo $v=(|U|+40N^{3/2})/M$, $L=v^{-1/4}$, $\eta=v^{1/4}$. Para $M$ grande (26) deja fuera a lo sumo $v^{1/2}M=o(M)$ de masa. Se pierden además a lo sumo $\eta S=o(M)$ marcas. **Casi toda la masa** estaría en grupos donde (25) tiene, aparte de la constante y de $x$, a lo sumo una libertad más después de quitar cualesquiera $\lfloor\sqrt n\rfloor$ sitios. El tamaño de cada grupo crece, pues cada uno tiene más de $L$ filas por sitio. También
\[
              \sum_{\mathcal B}|U_{E(\mathcal B)}|
                     <\frac{\eta}{L}\sum_{\mathcal B} S(\mathcal B)=o(M).
\]
Los sitios de dos grupos pueden solaparse en los enteros. Esta última suma los cobra por separado.

Se puede precisar la estabilidad de la dimensión. Si ya hay tres libertades en una familia, ningún borrado permitido agrega otra. Si hay dos y algún borrado de hasta $\lfloor\sqrt n/2\rfloor$ sitios agrega una tercera, se realiza ese borrado. Todo borrado adicional del mismo tamaño deja intacto el espacio ampliado. En el caso restante el espacio de dimensión dos ya es estable frente a todo borrado de hasta $\lfloor\sqrt n/2\rfloor$ sitios. Esta precisión no requiere que se mantenga el umbral de marcas después de borrar.

Así, para probar una mejora estricta en §1 bastaría descartar esa descomposición en una franja. Cuantitativamente, si para $\eta,L$ fijos ninguna colección disjunta en filas de esos grupos llega a masa $S-\kappa M$, se obtiene $|U|\ge(\eta\kappa/L-o(1))M$ por (26). La reducción sola no da esa exclusión. Las igualdades de pendientes de §7.1 sí se aplican si se fuerzan con las intersecciones conservadas. En dimensión dos todas las pendientes normalizadas son iguales en toda solución. En dimensión tres hay una realización en el plano por rectas que pueden coincidir.

La franja aquí es más corta que la usada en el ejemplo de $0{,}36$ de §1. Incluso dando toda la masa de una sola franja con $b\le2/3$ como densidad, la versión rectangular de ese traslado no daría $0{,}36$. En efecto $\log(b/a)<\log(7/6)$ y $\log(d/c)<\log(11/10)$ por $e<11/4$, así que su producto es menor que $1/60$. Se tiene $\exp(1+1/60)<(68/25)(60/59)<25/9$, usando $e<68/25$ por la serie geométricamente mayorada desde $1/6!$. No se debe trasladar sin más (26) a $b=99/100$, donde el término $N^{3/2}$ deja de ser despreciable.

### 8.4. Qué se conserva hasta exponentes cercanos a uno

Sí queda una condición en todo $b<1$. Fijo $d\ge3$ con $b\le1-1/d$. Uso el espacio $V(E)$ de (25) de una selección de marcas completamente arbitraria, con $N$ filas. Llamo $B_i$ a la forma lineal que extrae el coeficiente $B_i$ en ese espacio. Se pueden suprimir
\[
                        O_d(N^{d/(d-1)})                              \tag{30}
\]
marcas y conseguir que en **cada** sitio restante las formas $B_i$ de todas las filas que lo marcan generen un espacio de dimensión a lo sumo $d-1$. El espacio de soluciones se sigue midiendo **antes** de las supresiones. La misma conclusión vale para cualquier subespacio prefijado de $V(E)$ que contenga la función $x$. El coste es $o(M)$ en la franja, incluso con $d=100$ para $b=99/100$.

Para verlo dibujo las rectas en $\mathbb Q^d$ usando $x$ y otras $d-1$ soluciones. Se pueden elegir de manera que cada conjunto de $d$ formas de pendiente independientes dé $d$ vectores de dirección independientes. Para un solo conjunto se puede completar la columna de unos a una base, pues la aplicación dada por las $d$ formas es sobreyectiva. Los determinantes simultáneos se tratan multiplicándolos como en §7.1. Elijo de nuevo un polinomio de grado mínimo que contenga todas las rectas restantes. Tiene grado $O_d(N^{1/(d-1)})$ por la cuenta $\binom{D+d}d>N(D+1)$ al tomar $D$ suficientemente grande en esa escala. En alguna recta el gradiente no es idénticamente nulo. Si en un sitio de ella las formas restantes tienen rango $\ge d$, el gradiente en el punto correspondiente es cero, por anular las $d$ direcciones. Hay a lo sumo $D$ sitios así en esta recta.

Retiro la etiqueta de la recta. Solo suprimo definitivamente sus marcas en los sitios de rango $\ge d$ en ese momento. Repito hasta retirar todas las etiquetas. En un mismo sitio las marcas no suprimidas forman una cola de la ordenación, desde el momento en que su rango es $\le d-1$. Es válido aun con rectas repetidas. Así se obtiene (30). Por ejemplo, si en cada sitio todo conjunto de $d$ pendientes fuese independiente, se tendría $S\le(d-1)|U|+o(M)$ para las marcas completas. Cuando ya de entrada (25) tiene dimensión dos, (30) no da información. Es la razón para distinguir las dos conclusiones según la franja.

### 8.5. Borrados de tamaño casi igual a la longitud mínima

Puede ser útil disponer de más borrados que en (27), sobre todo al elegir $b$ próximo a $1/(e-1)$. Sea $K_* =\min_{i\in\mathcal B} K_i$ en cada grupo y $R=\max(2,S(\mathcal A))$ en la familia inicial. Si $0<\eta\le1/2$, al **duplicar** la cota (26) se puede reforzar (27) permitiendo
\[
       |Z|\le z_{\mathcal B}:=\sqrt n+
                    \frac{\eta K_*\log n}{4L\log R}.                  \tag{31}
\]
En la prueba de §8.2 basta usar en lugar de $\Phi$ la función
\[
       \widetilde\Phi(E)=\Phi(E)-\frac{\eta}{2\log R}T\log T,
             \qquad T=\sum_{i\ \mathrm{activa}}K_i,
\]
con el término añadido nulo para $T=0$. El coste es creciente en $T$ entero y no pasa de $\eta T/2$. Luego las condiciones de marcas siguen valiendo y la cota al detenerse se duplica. Para la partición de (29) llamo $t$ y $T-t$ a las masas de las dos partes. El miembro derecho de (29) se incrementa en
\[
 \frac{\eta}{2L\log R}
       \big(T\log T-t\log t-(T-t)\log(T-t)\big)
                 \ \ge\ \frac{\eta K_*\log n}{2L\log R}.
\]
En efecto, la expresión entre paréntesis es cóncava y simétrica en $t$, y en el extremo $t=K_*$ de la zona posible es al menos $K_*\log(T/K_*)$. Así sigue siendo imposible $J\le m+|Z|$ con $h\ge\sqrt n$. Por encima del coste anterior, se pierden al borrar marcas a lo sumo $n\eta K_*\log n/(4L\log R)\le S(\mathcal B)/8$, pues $n\le T\le R$ en un grupo activo. El nuevo miembro derecho de la última cota de §8.2 se incrementa a lo sumo en esa cantidad. Sigue contradiciendo $\Phi(E)>0$ por el término $(1-\eta)S(\mathcal B)$.

Para usarlo en §8.3 se pueden escoger $L=w^{-1/4}$, $\eta=w^{1/4}$, con $w=\max(v,1/\log M)$. Se dejan fuera a lo sumo $2v^{1/2}M$ de masa. En un grupo activo, los sitios marcados de cualquier fila necesitan todos vecinos distintos de otras filas, pues dos filas solo comparten un sitio. Así $n>(1-\eta)K_*\gg M^{1-b}$ y $\log n/\log R$ está separado de cero. Por tanto (31) permite quitar al menos $c_b K_*/\sqrt{\log M}$ sitios **a elección** con $c_b>0$ fijo. Para la estabilidad de §8.3 se puede igualmente reemplazar $\sqrt n$ por $z_{\mathcal B}$. Si se quiere cualquier otro factor creciente en vez de $\sqrt{\log M}$, se cambia $1/\log M$ por el inverso de su cuadrado en la elección de $w$. El grupo puede depender del factor elegido.

### 8.6. Una restricción simultánea sobre los determinantes enteros

Vuelvo a las progresiones de §1. En cada grupo que da §8.5 escribo $x=c_i+p_i t_i(x)$, donde $c_i$ es el primer sitio de la fila completa y $0\le t_i<K_i$. Para los sitios marcados que quedan después de quitar un $Z$ permitido en (31), formo la matriz entera $D_Z$ en las $2n$ incógnitas $u_i,v_i$ con filas
\[
                 u_i+t_i(x)v_i-u_j-t_j(x)v_j=0
\]
por los pares que comparten un sitio marcado $x$. El máximo común divisor positivo de sus menores de orden $2n-3$ está definido por (27), cambiando de coordenadas sobre $\mathbb Q$. Afirmo que
\[
      \boxed{\quad \text{todo factor primo de ese máximo común divisor es }
             \ \le\max(4\sqrt n,\max_i K_i).\quad}                  \tag{32}
\]
En particular, dentro de la franja, para $M$ grande ninguno de los $p_i$ puede dividirlo. Es importante usar los **índices** de las filas para esta última conclusión. El grupo y las marcas son comunes a todos los cuerpos y borrados.

Sea $q$ un primo mayor que el máximo de (32). Si el núcleo módulo $q$ tuviera dimensión al menos cuatro, tomo dos soluciones $f,g$ que junto con la constante y la solución $(c_i,p_i)$ sean independientes. Estas dos últimas son independientes porque hay al menos dos primos distintos. Proyecto la etiqueta $i$ como
\[
       t\longmapsto(c_i+p_i t,\ u_i(f)+v_i(f)t,\ u_i(g)+v_i(g)t)
                                     \quad\text{en }\mathbb F_q^3.
\]
Las imágenes completas no caben todas en un plano por independencia. Salvo a lo sumo la etiqueta de $p_i=q$, cada imagen es una recta con sitios distintos por $K_i<q$. La excepción puede ser una recta vertical, también con sitios distintos, o un solo punto. Si hubiera un plano que contuviera $\ge\sqrt n$ etiquetas, se toman todas las que contenga, incluido el punto si pertenece al plano. Cada etiqueta exterior produce a lo sumo un cruce en sitios no borrados. Si es un punto exterior no produce ninguno. Esto contradice (29) reforzada, como en §8.2.

Para el paso de los triples retiro la posible etiqueta puntual, de coste $\le n$, pues cada sitio marcado suyo tenía una fila vecina distinta antes del borrado. Para cada sitio **entero** con varias etiquetas marcadas de la misma recta imagen dejo solo una de ellas en ese sitio. Por el mismo argumento de parejas que en §8.2 cuesta a lo sumo $n^{3/2}/2$. Conservo todas las etiquetas de rectas, incluso las que tengan rectas imagen iguales. En esta cuenta no se están identificando los sitios distintos que colapsan al reducir módulo $q$.

El argumento de (28) se aplica retirando una etiqueta cada vez, con los triples contados por sitios enteros. En efecto, el polinomio de grado mínimo se exige idénticamente nulo en los parámetros de las rectas. Tiene grado $D\le4\sqrt n<q$, así que alguna derivada parcial es no nula y los cocientes de polinomios de grado $<q$ con derivada cero son constantes, por la misma prueba de divisibilidad. La característica es impar y el producto bilineal usual es no degenerado, lo que basta para la polarización y la perpendicularidad. Los sitios de la etiqueta que se retira dan parámetros distintos. En cada sitio triple hay tres direcciones distintas por la supresión anterior y porque esas rectas pasan por un mismo punto. La cuenta de vecinos en el plano tangente solo usa que cada recta distinta de la elegida la corta en a lo sumo un punto y que la etiqueta elegida no repite imágenes. Por tanto el coste extra es a lo sumo $13n^{3/2}$, como en (28).

Se obtiene la misma contradicción de §8.5 con el sumando adicional $n$ en la cota superior de $|E|$, todavía absorbido por $40Ln^{3/2}$. Luego el rango de $D_Z$ módulo $q$ es al menos $2n-3$, que prueba (32). La cota es simultánea, pues solo se usaron las propiedades de marcas y cortes elegidas antes de fijar $q$. En la franja se tiene $\max K_i\le M^{1-a}+1$ y $4\sqrt n\ll M^{b/2}$, ambas cantidades $o(M^a)$. No se afirma que un menor individual carezca de factores grandes, ni se impone la misma cota para los menores de orden $2n-2$.

## 9. Límite y siguiente acción

Ni la desaparición de las cartas de cifras ni la reducción geométrica implican que exista una unión de densidad decreciente. Tampoco he descartado las familias de §8. La cota general permanece en $1/e$. La intervención de la aritmética en §§8.1–8.5 se limita a que las filas de §1 se cortan dos a dos a lo sumo una vez, y a los tamaños de las filas y de la familia. En particular, el paso del plano tangente no detecta que las abscisas deban ser congruentes módulo primos distintos.

**Relevo único.** Estudiaría primero el caso de dimensión dos estable del §8.3. Hay que usar la condición de casi totalidad en cada progresión junto con la libertad de borrar hasta $\lfloor z_{\mathcal B}/2\rfloor$ sitios comunes a voluntad, con (31). En particular cada par de pendientes debe admitir (21) sobre $\mathbb Q$ evitando cualquier conjunto prohibido de ese tamaño. A toda realización de ese certificado en filas de primos distintos se le aplica (24). La pregunta concreta es si, para toda familia de ese tipo, se puede escoger un par y un conjunto de hasta $\lfloor z_{\mathcal B}/2\rfloor$ sitios que corte todos sus certificados de igualdad, o bien demostrar densidad directamente en la unión de las filas que fuerzan la igualdad. Conviene imponer simultáneamente (32) a cada sistema tras los borrados. Descartar solo los soportes pequeños por (24) no basta. En el caso de tres libertades queda además la representación plana. El procedimiento de §8.2 sí asegura que, después de quitar los sitios de §8.3, una misma recta del plano no puede llevar $\ge\sqrt n$ etiquetas si hay otra recta distinta. Para verlo se toma una recta con todas sus repeticiones y se usa (29) con el refuerzo de §8.5, pues cada recta diferente solo la corta en un punto.


## 10. Procedencia y controles

Pregunta B-333 de `docs/research/priority-state.json`. Se investiga si la interpolación de rectas con acarreo o los polinomios con multiplicidades dan densidad positiva para las uniones de B-324, §1, sin restringir las clases ni suponer la conjetura de Kakeya aritmética. Producción `rectas_digitos`. Rama `r20/rectas_digitos`. Base reservada `691021acb0a641b812206c505706feb5490ad682`, versiones 134/15/274. Copia `d141fa4e517302a981fe6c4ef715a26b4b456bfe`. Sin remoto configurado. Cotejo posterior con `main` en `fedf7179d40bc786006fe3328128a8c2dc78cb62`, versiones 135/15/283. Permanecían iguales la ficha, reserva, fuentes y controles de esta investigación. El cambio de estado registra la revisión de B-332 sobre tramos separados y mantiene el límite general en $1/e$.

Leí las instrucciones de `AGENTS.md`, `autoresearch.md` y `docs/research/agent-procedure.md`, el estado, el obstáculo y la ficha con sus antecedentes. Lectura dirigida de los relevos, diario e intentos anteriores, sin auditar el catálogo entero. Reconstruí las implicaciones usadas de B-324, §1, y B-304, §7.1. La lectura del resto de los trabajos históricos fue parcial. Los antecedentes sobre proyecciones y Kakeya motivan los ensayos, sin suponerse una conjetura de esas fuentes. Las atribuciones del §8 se refieren a los métodos de *Algebraic methods in discrete analogs of the Kakeya problem*, de Guth y Katz, y *On lines, joints, and incidences in three dimensions*, de Elekes, Kaplan y Sharir. No se consultaron fuentes en red ni se usa un teorema externo sin prueba para ese paso.

SHA-256 de las siete fuentes contrastadas con la ficha.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed  research/packets/descuento_general/alcance.md
f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349  research/packets/descuento_general/informe.md
e496e8a40ba83b8806f341ac0e4e91a2927e6e753808ed03ab236e55c5cd637c  research/packets/arbol/informe.md
a1586f015cb105e430ba6eeb000247bfddaa20367c7c8c4acbd1115c53dcc6ac  concentracion/ronda6/kakeya.md
df226561eb0f818f7341715e185baba732b90671f6aadbf00ed6a748ded34ee2  research/prior_work/proyecciones-y-prediccion.md
3472198abebf29e0f1eba01962b574f9022155e5e35efaf6cad203aec40266e6  research/packets/cuatro_saltos/informe.md
```

Entorno Linux x86-64, Python 3.12.14 y Git 2.56.1. Ejecuté para los dos verificadores las órdenes del bucle siguiente con `PYTHONDONTWRITEBYTECODE=1`. En las mediciones se acotó cada proceso a siete segundos de pared y CPU y 2 000 000 000 bytes de espacio de direcciones con `subprocess.run` y `resource.setrlimit`. Las ocho ejecuciones duraron individualmente menos de 1,5 segundos, sin diagnósticos en la salida de errores. Sin optimización y con `-O` se obtuvo exactamente la misma salida en bytes y el mismo código en cada prueba.

```sh
for archivo in research/packets/{rectas_digitos,descuento_general}/verificar.py
do
  python3 "$archivo"
  python3 -O "$archivo"
  python3 "$archivo" --self-test
  python3 -O "$archivo" --self-test
done
```

El verificador propio `verificar.py` tiene SHA-256 `210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f`. Las dos salidas, con códigos 0 y 10 respectivamente, fueron

```text
CONTROL_OK márgenes 1/42 64841533/15682947840 acarreos ((33, 129), 0, 0) ((11, 27), 10, 30) rango (42, 49, 6, 49) pesos 552 rectas (3125, 125, 500, 5) pendientes (17, 5, 0) (23, 6, 6) grados ((3, 6, 9, 11, 13), 43) tangentes (8, 125) cortes OK
VIOLATION: acarreo 5 3 2 -210 105
```

El control adverso suprime el primer acarreo de (9) y se detecta el resto $105$ módulo $125$. Se comprueban también la ortogonalidad de caracteres de §3, la propagación y rangos por cajas de §4, los coeficientes del momento y el peso logarítmico de §5, la partición de rectas de (20), los menores de (22), la independencia triangular de (23) en un ejemplo reducido módulo $1019$, las direcciones tangentes en un triple aislado de una cúbica y en triples coplanarios, los signos de las pérdidas por corte de §§8.2 y 8.5 y el rango modular en los cuatro primos de las etiquetas del ejemplo de (22). Ese ejemplo distingue la parametrización vertical de §8.6, sin reunir las hipótesis asintóticas del teorema. En desarrollo apareció una ventana de divisores $[3,11]$ sin factores admisibles para $y=11$. Se corrigió el ensayo para exigir masa positiva exactamente cuando hay soporte y admitir el caso vacío. Los cálculos son controles finitos de identidades. No deciden las cuestiones asintóticas.

El control previo de B-324, SHA-256 `0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06`, dio `CONTROL_OK filas (7776, 62736, 23328)` al inicio de su salida de código 0, SHA-256 completo de la salida `029e2245a1d19cdf01dbaf14f1978092e464a62a02dfca01e9a888928ef060fd`. El adverso dio `VIOLATION: masa local 1 2 -7 -2 3/2 1` y código 10.

Controles de entrega desde la raíz de la copia.

```sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/rectas_digitos --allow-no-receipt --strict-warnings
```

El control público dio `Control local OK` con 2936 archivos y la compuerta de paquete dio `PASS`, cero errores y cero advertencias. Se comprobó también el blanco en los dos ficheros nuevos con `git diff --no-index --check` frente al fichero vacío. No se generó recibo ni se ejecutó Lean. El estado permanece intacto. Falta la revisión matemática independiente del texto.
