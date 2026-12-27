# B-163 · La ley del grado por encima de la raíz

Codex, poisson_altos, 26 de diciembre de 2026. Prueba escrita de autor, pendiente de revisión independiente.

**Ensayo y posible fallo.** Se busca la ley simultánea de [B-161, §7](../marcas_exactas/informe.md) para $1/2<a<b<1$, con una clase por primo elegido tras observar todos los menús. El primer ensayo fue aplicar [B-79, §2](../menus/informe.md) a cada conjunto de niveles del grado anterior. Hay dos riesgos. Al sumar la criba en bloques diádicos se puede perder un logaritmo y, en un solo bloque, las clases por un centro común pueden dar demasiadas parejas. La prueba debe resistir menús dependientes, incluso concentrados en las primeras clases, sin imponer que la tasa de la hipótesis compense un logaritmo. El criterio de parada era obtener esa ley, una mejora cuantificada sobre B-79 o una obstrucción precisa.

## 1. Resultado

Sean $I=\{1,\ldots,n\}$, $\mathcal P=\{p\text{ primo}:n^a<p\le n^b\}$. En cualquier orden fijo se sortean menús $\mathcal M_p\subseteq\mathbb Z/p\mathbb Z$. Supongo, casi seguramente para todo $p,z$ y una cota determinista común $\beta_n\to0$,
$$
 \Pr(z\in\mathcal M_p\mid\text{menús anteriores})\le\beta_n\,n/p^2.       \tag{1}
$$
Se permiten menús vacíos, dependencia entre sus elementos y dependencia de toda la historia en (1). La esperanza condicional del tamaño es a lo sumo $\beta_n n/p$. Una mera cota de tamaño sin (1) no basta.

Tras ver todos los menús se eligen $C\subseteq\mathcal P$ y una clase $X_p=\{x\in I:x\equiv b_p\pmod p\}$, con $b_p\in\mathcal M_p$, por cada $p\in C$. Para cualquier perfil $A$ de una clase por primo escribo $D_A=\sum_{q\in A}1_{X_q}$, $s_A=\sum_{q\in A}1/q$. Los perfiles pueden tener clases distintas entre sí. Denoto por $E$ la media uniforme en $I$, por $\mathcal L$ la ley para esa media y por $\pi_s$ la ley de Poisson de media $s$. La norma uno suma los módulos de las masas.

**Ley y segundo momento.** Con probabilidad tendente a uno, simultáneamente para todas las elecciones,
$$
 \begin{split}
 \|\mathcal L(D_C)-\pi_{s_C}\|_1&=o(1),\qquad
 E D_C^2=s_C+s_C^2+o(1),\\
 E(D_C-1)_+&=s_C-1+e^{-s_C}+o(1).
 \end{split}                                                        \tag{2}
$$
Se puede escoger además cualquier perfil $H$ de primos $\le n^a$, con sus clases libres, después del sorteo. Uniformemente,
$$
 \|\mathcal L(D_H,D_C)-\mathcal L(D_H)\otimes\pi_{s_C}\|_1=o(1).      \tag{3}
$$
Los errores uniformes tienden a cero en probabilidad. Equivale a poder elegir errores deterministas que tiendan a cero, fuera de sucesos de probabilidad tendente a cero, por diagonalización. Usaré la cota $s_{\mathcal P}=\log(b/a)+o(1)$ de Mertens para primos. En particular $E D_A=s_A+O(n^{b-1})\le2$ para $A\subseteq\mathcal P$ y $n$ grande, por un redondeo por primo. No se necesita un teorema externo de distribución de primos en progresiones.

Los dos pasos nuevos son una criba ponderada sobre el intervalo completo y una estimación del segundo momento que se cierra usando representantes de segundo momento mínimo. Incluyo una aplicación a las extensiones libres con una hipótesis adicional en §6.

## 2. Una criba ponderada sin pérdida logarítmica

Si $f$ es real sobre $I$, pongo $T_{p,z}f=(p/n)\sum_{x\in I,\ x\equiv z\ (p)}f(x)$. Probaré
$$
 \sum_{p\in\mathcal P}\frac{n}{p^2}\frac1p
        \sum_{z\bmod p}|T_{p,z}f-Ef|^2\ll_a E f^2.                  \tag{4}
$$
Para un bloque $P<p\le 2P$ se recupera la estimación de B-79, §2 y [B-75, (4)](../universales/informe.md). Escribamos $F(t)=\sum_{x\in I}f(x)e^{2\pi ixt}$. Para puntos del círculo separados por $\Delta$, el valor de $|F|^2$ en cada punto es a lo sumo su promedio en el arco centrado de largo $\Delta$ más la integral allí de $2|FF'|$. Cauchy y Parseval dan
$$
 \sum_j|F(t_j)|^2\le(\Delta^{-1}+4\pi n)\sum_x f(x)^2 .
$$
Las fracciones $j/p$, $1\le j<p$, del bloque tienen separación $1/(4P^2)$. Por ortogonalidad
$$
 \sum_{1\le j<p}|F(j/p)|^2=\frac{n^2}p\sum_z |T_{p,z}f-Ef|^2.
$$
Así (4) vale en cada bloque por $P\gg\sqrt n$. La suma directa daría $O(\log n)$ en vez de $O(1)$.

### 2.1. Criba elemental de una progresión

Supongamos que en un intervalo de $N$ enteros consecutivos tomamos los $u$ para los que $r+du$ es primo mayor que $\sqrt N$, con $d\ge1$ y $(d,r)=1$. Su número $m$ cumple
$$
 m\ll\frac d{\varphi(d)}\frac{N}{\log(2N)} .                       \tag{5}
$$
En efecto, traslademos el intervalo a $[1,N]$, ajustando $r$, y sea $G$ la suma exponencial de los $u$ tomados. Para cada $q\le\sqrt N$ libre de cuadrados y coprimo con $d$ hay un $u_0$ con $r+du_0=0\pmod q$. Todos los $u-u_0$ correspondientes son coprimos con $q$. Al sumar $G(j/q)e^{-2\pi iju_0/q}$ sobre los residuos invertibles $j$ se obtiene $m\mu(q)$, pues la suma para cada $u$ se factoriza por el resto chino y da $-1$ por cada primo divisor. Aquí $\mu$ es la función de Möbius, y el módulo uno aporta el punto cero. Cauchy da una contribución cuadrática $\ge m^2/\varphi(q)$. La separación entre todas las fracciones reducidas es $\ge1/N$, luego la suma es $O(Nm)$ por la desigualdad anterior. Además
$$
 \sum_{\substack{q\le\sqrt N,\ (q,d)=1\\q\text{ libre de cuadrados}}}
 \frac1{\varphi(q)}
 \ \ge\ \sum_{\substack{j\le\sqrt N\\(j,d)=1}}\frac1j
 \ \ge\ \frac{\varphi(d)}d\sum_{j\le\sqrt N}\frac1j .
$$
Para la primera desigualdad se agrupa por el producto de los primos distintos de $j$. Para la segunda se separa la parte de $j$ formada solo por primos de $d$ y se suman sus series geométricas. Se sigue (5), también si $m=0$.

### 2.2. Peso de un arco

Para todo $t$ real se cumple
$$
 \sum_{p\in\mathcal P}\frac n{p^2}
 \#\{1\le j<p:\|j/p-t\|_{\mathbb R/\mathbb Z}\le1/n\}\ll_a1 .      \tag{6}
$$
Por el principio del palomar aplicado a las $\lfloor\sqrt n\rfloor+1$ partes fraccionarias de $kt$ en el círculo hay enteros coprimos $h,d$, con $1\le d\le\sqrt n$ y $|dt-h|\le 2/\sqrt n$, reduciendo la fracción si hace falta. Pongamos $e=dt-h$ y $\lambda=\max(d,n|e|)\le2\sqrt n$. Se elige una sola aproximación para todos los bloques. En (6) trasladamos $j$ por un múltiplo de $p$ para que $|j-pt|\le p/n$. Para $P<p\le 2P$, el determinante
$$
 v=dj-hp,\qquad (v,d)=1,\qquad 1\le|v|\le4\lambda P/n
$$
es no nulo porque $j/p$ es reducida y $d<p$. Fijado $v$, los $p$ están en una sola clase coprima módulo $d$ y $|v-pe|\le 2dP/n$. Si $\lambda=d$ basta el intervalo original, y si $\lambda=n|e|>d$ la última desigualdad restringe $p$ a un intervalo de largo $\le4dP/\lambda$. Para cada $p,v$ hay a lo sumo un $j$.

Usamos los bloques con $P=n^a 2^k$, $k\ge0$, hasta $n^b$. El parámetro de la progresión recorre a lo sumo $N=\lceil4P/\lambda\rceil+2$ enteros consecutivos. Se tiene $\log N\gg_a\log n$ y $p>\sqrt N$ eventualmente. Así (5) acota el peso para $P,v$ por
$$
 \ll_a \frac d{\varphi(d)\log n}\frac n{\lambda P}.
$$
Para $v$ fijo sumamos primero en $P\ge |v|n/(4\lambda)$, una serie geométrica. Basta ahora la cota
$$
 \sum_{1\le v\le n,\ (v,d)=1}1/v\ll\frac{\varphi(d)}d\log n.
$$
En efecto, multiplicando la suma por $\sum_{l\mid d}1/l$ se obtiene una subsuma de $\sum_{j\le nd}1/j$, pues $(lv,d)=l$. El factor es al menos $(d/\varphi(d))\prod_{p\mid d}(1-1/p^2)\ge d/(2\varphi(d))$, por el producto telescópico sobre todos los enteros desde dos. Esto prueba (6) al incluir ambos signos, pues $4\lambda P/n\le n$ eventualmente.

Por último, repetimos la prueba por arcos de largo $1/n$ con peso $n/p^2$ en cada centro $j/p$. La multiplicidad ponderada en cada punto está acotada por (6). Resulta una suma ponderada de $|F|^2$ a lo sumo $O_a(n\sum_x f(x)^2)$. La identidad de ortogonalidad y la división por $n^2$ dan (4).

## 3. Listas y pruebas fijas

Sea $G=\{p\in\mathcal P:n^u<p\le n^v\}$ con $a\le u<v\le b$. Dadas listas deterministas $L_p$ para $p\in G$, sean $H_p$ el indicador de que el menú de $p$ toca $L_p$ y $A_L=\sum_{p\in G}(\beta_n n/p^2)|L_p|/p$. Por (1) y unión, para $r>0$,
$$
 \Pr\left(\sum_{p\in G}H_p/p>2A_L+r\right)\le e^{-n^u r/2}.          \tag{7}
$$
En efecto, la esperanza del producto de $1+(n^u/p)H_p$ es a lo sumo $\exp(n^u A_L)$ por condicionamiento sucesivo en el orden de los menús, incluyendo factores uno fuera de $G$. Ahora $\log(1+x)\ge x/2$ en $[0,1]$ y basta Markov.

Para una función fija $f$ y $L_p=\{z:|T_{p,z}f-Ef|>t\}$ vale
$$
 A_L\ll_a\beta_n E f^2/t^2                                            \tag{8}
$$
por (4). Si $\mathcal Y$ es una familia determinista de conjuntos de $I$ con $\log(1+|\mathcal Y|)\le n^{u-\gamma}$, $\gamma>0$ fijo, se sigue simultáneamente para $Y\in\mathcal Y$, $J\subseteq G$ y sus elecciones permitidas,
$$
 \sum_{p\in J}\frac1p|T_{p,b_p}1_Y-E1_Y|=o(1).                         \tag{9}
$$
En efecto, fijado $t>0$, aplicamos (7) con $r=t$ y unimos sobre la familia. En los aciertos se usa $T_{p,z}1_Y\le1+p/n\le2$, en el resto el error por prueba es $\le t$. Se toma $t$ arbitrariamente pequeño. No se condiciona en la subfamilia que se acabará usando.

## 4. Pruebas que son grados y pares dentro de un bloque

Sean $A\subseteq\mathcal P$ y sus clases **arbitrarias**, $R\subseteq I$ con $|R|\le1$, $f=1_{I\setminus R}D_A$ y $M=E f^2$. Definimos $f_{-p}$ igual que $f$ suprimiendo la fila de $p$ si está en $A$. La estimación que se necesita bajo las hipótesis de (9) y $v-u<1-b$ es
$$
 \sum_{p\in J}\frac1p
 \left|T_{p,b_p}(1_Y f_{-p})-E(1_Y f)\right|
 \le o(1)(1+M).                                                     \tag{10}
$$
Aquí el error dividido por $1+M$ es uniforme también en $A$, sus clases y $R$. Primero se prueba para $Y=I$ sin restricción de segundo momento. Para las demás máscaras se exige $u>a$ y segundo momento acotado, como se precisa en §4.4. Es importante que solo se suprima la fila en el primer término. En particular se puede poner $A=J$, con las mismas clases. La opción de quitar un punto será útil para comparar con la extensión por un centro de B-79.

### 4.1. Palabras para un nivel de desviación

Primero se toma $Y=I$. Fijamos $0<\eta<1$, $t\ge\eta$, $\epsilon=\eta/100$, $K=|\mathcal P|$ y $L=\max(1,n^{b+v-1})$. Puede suponerse $K\ge1$. Para cada perfil y punto omitido, escribimos $y_{p,z}=T_{p,z}f_{-p}$, $m=Ef\le2$. Hay una palabra de
$$
 k=\lceil100\epsilon^{-2}(L/t)\log(2n)\rceil
$$
símbolos que aproxima todas las consultas mediante
$$
 |\widehat y_{p,z}-y_{p,z}|\le\epsilon(t+y_{p,z}).                      \tag{11}
$$
Para construirla se muestrea con reposición un primo $q$ uniforme en $\mathcal P$ por símbolo. Si está en $A$ se registra $q$ y su clase, en otro caso un símbolo vacío. El valor observado para $p,z$ es cero en el vacío o en $q=p$. En otro caso es $Kp/n$ por el número de puntos de la fila registrada, fuera de $R$, que son $z$ módulo $p$. Es un valor en $[0,L]$ porque $pq>n$ da a lo sumo un punto. Su media es $y_{p,z}$ y $\widehat y$ es la media de la palabra.

Para una observación $V$ de media $y$, por convexidad y $e^s-1-s\le s^2$ para $|s|\le1/2$,
$\mathbb E\exp(s(V-y)/L)\le\exp(ys^2/L)$. Tomando $s=\pm\epsilon/2$ en Markov, la probabilidad de fallar en una consulta es a lo sumo $2\exp(-k\epsilon^2 t/(4L))$. Hay menos de $n^2$ consultas. Así se obtiene (11), con el muestreo auxiliar de [B-161, §5.2](../marcas_exactas/informe.md) adaptado a una fila y al nivel $t$. El muestreo es solo una prueba de existencia.

Registramos también $R$ y el entero $\lfloor16m/\eta\rfloor$. Para cada registro realizable elegimos **antes de sortear los menús** un perfil que cumpla (11) con esa palabra y tenga $M$ mínimo entre los del mismo registro que la cumplen. Llevan prima sus datos. Entonces $M'\le M$, $|m'-m|\le\eta/16$ y
$$
 |y_{p,z}-y'_{p,z}|\le4\epsilon(t+y'_{p,z}).
$$
Si $|y'_{p,z}-m'|\le t/2$, el lado derecho es $\le4\epsilon(3t/2+2)$, por lo que $|y_{p,z}-m|\le t$. En consecuencia todo incumplimiento del umbral $t$ se transmite al representante con umbral $t/2$.

### 4.2. Colas y absorción

Para un representante marcamos las clases con $|T_{p,z} f'-m'|>t/2$. Añadimos además su clase de $p$ si la tiene, para poder usar $y'_{p,z}$ pese a la supresión. Esta segunda marca solo hace falta para $t<4$. Si $t\ge4$ una desviación estricta mayor que $t/2$ respecto de $m'\le2$ solo puede ser por arriba, y restituir la fila la aumenta o la conserva. Por (8) y $\sum_{p>n^a} n/p^3\ll n^{1-2a}$, estas listas tienen
$$
 A_L\ll_a\beta_n(1+M')/t^2.
$$
Para $\eta\le t\le L$ el logaritmo del número de registros es $O_\eta((L/t)\log^2(2n))$, pues el alfabeto tiene tamaño polinómico. Escojamos $0<\kappa<u-(b+v-1)$ y $r=n^{-\kappa}/t$ en (7). El exponente $n^{u-\kappa}/(2t)$ domina el coste de todos los registros por un factor que crece como una potencia de $n$, incluso para el mayor $t$. Unimos también sobre los $O_\eta(\log n)$ niveles $t=2^j\eta\le L$, $j\ge0$. Por la transmisión anterior, con probabilidad tendente a uno y para todo perfil y elección,
$$
 \sum_{\substack{p\in J\\|y_{p,b_p}-m|>t}}\frac1p
 \ll_a \frac{\beta_n(1+M)}{t^2}+\frac{n^{-\kappa}}t .               \tag{12}
$$
Las discrepancias no superan $L$ para $n$ grande, pues $L\to\infty$, $0\le m\le2$ y $0\le y\le L$. Sumando (12) con peso $2t$ y añadiendo $\eta s_J$ se obtiene
$$
 \sum_{p\in J}p^{-1}|y_{p,b_p}-m|
 \le\eta s_J+O_a\left(\beta_n(1+M)/\eta+n^{-\kappa}\log(2n)\right).
$$
Así queda (10) con $Y=I$. Hacer que la longitud de la palabra decrezca como $1/t$ permite cubrir los valores grandes sin imponer una cota previa a $M$.

### 4.3. Segundo momento

Dividimos $[a,b]$ en un número fijo de intervalos de ancho $<1-b$, usando la convención abierto a la izquierda y cerrado a la derecha para los primos. En (10) tomamos $A=C$, $R=\varnothing$, $Y=I$, $J=C\cap G$ en cada grupo y sumamos. Cada pareja ordenada distinta se cuenta una vez. Resulta
$$
 |E D_C^2-E D_C-s_C E D_C|\le o(1)(1+E D_C^2).
$$
El término de la derecha se absorbe, dando primero $E D_C^2=O(1)$ y enseguida el segundo momento en (2). El suceso es simultáneo para todos los subgrupos, incluidos los que se usarán en §5.

El cálculo determinista por parejas bajo la raíz de B-161, §7.2, fallaría aquí. Para $C=\mathcal P$ con todas las clases por un punto se tiene $E D_C(D_C-1)=|C|(|C|-1)/n$, que tiende a infinito. Basta contar los primos en cualquier franja fija de masa positiva por encima de $n^a$. Con esos menús deterministas de tamaño uno falla incluso la ley. Fuera del centro el grado es a lo sumo uno, frente a una masa positiva a partir de dos en la Poisson límite. Incluso si el centro es uniforme en $I$, cada marginal cumple $\Pr(z\in\mathcal M_p)\le1/p+1/n$ y por tanto $\Pr(z\in\mathcal M_p)p^2/n=o(1)$ uniformemente, pero las dos primeras ofertas ya determinan el centro. Es la versión alta del contraste de B-162, §6, y justifica el condicionamiento de (1). El segundo momento requiere su propia prueba, pues la convergencia en norma uno de las leyes por sí sola no lo garantiza.

### 4.4. Máscaras y omisiones

Tras §4.3 basta controlar un solo nivel para las pruebas de segundo momento acotado. Esto permite registrar muchas más omisiones. Para (10) con $Y\in\mathcal Y$ como en (9) supongamos $u>a$, $Ef^2\le K_0$ fijo y tomemos, con $H_n=\log(2n)$ y $K_1$ fijo,
$$
 f=1_{I\setminus R}\sum_{q\in A}1_{X_q\setminus Z_q},
 \qquad |R|\le n^a,\quad Z_q\subseteq X_q,\quad \sum_{q\in A}|Z_q|\le K_1 n/H_n^4.
$$
Todo se puede escoger al final. La consulta $f_{-p}$ suprime ahora la fila correspondiente con sus omisiones.

Subdividimos $G$ en bloques $P<p\le2P$, a partir de $P=n^u$, truncando el último. Fijamos $t=\eta$ como en §4.1. En cada bloque repetimos (11) con $1_Y f$ y haciendo constar $Y$, $R$ y el intervalo de su nueva media $m=E(1_Y f)$. En cada símbolo de $q\in A$ se registra también $Z_q$. Para la longitud de palabra usamos esta vez el mayorante $L_*=2KP/n$ en lugar de $L$. Tiende a infinito pues $K\gg_{a,b} n^a$ por la masa total. Así $k\ll_\eta K P H_n/n$. El número esperado de puntos registrados en los $Z_q$, con repeticiones, es
$$
 \frac kK\sum_{q\in A}|Z_q|\ll_{\eta,K_1} P/H_n^3.
$$
Por Markov hay una palabra que satisface a la vez (11) y un coste a lo sumo dos veces esa esperanza, pues la probabilidad de fallar en (11) es $o(1)$. Si la esperanza es cero el coste es cero. El logaritmo del número de registros queda acotado por
$$
 O_{\eta,K_1}\big(K P H_n^2/n+P/H_n^2+n^a H_n\big)+\log(1+|\mathcal Y|)
 =o(P/H_n^{3/2}).
$$
Basta codificar la longitud de cada lista y cada punto con $O(H_n)$ bits. Aquí se usa $K\le n^b$ y $u>a$. Para cada registro realizable se fija de antemano un representante admisible que satisface (11) con su palabra. Por tanto (7) con $P$ en lugar de $n^u$ y $r=H_n^{-3/2}$ vale simultáneamente para las listas de todos los representantes de todos los bloques, con probabilidad tendente a uno. Como en §4.2 se marcan las clases con $|T_{p,z}(1_Y f')-m'|>\eta/2$ y la propia clase del representante si existe.

**Cómo sumar las listas.** Los representantes pueden cambiar de bloque. Para cada perfil real fijamos una de sus palabras admisibles por bloque. Toda desviación real $|y_{p,z}-m|>\eta$ queda marcada, escribiendo ahora $y_{p,z}=T_{p,z}(1_Y f_{-p})$. A la inversa, si $|y_{p,z}-m|\le\eta/4$, entonces
$$
 |y'_{p,z}-m'|\le \eta/4+4\epsilon(\eta+2+\eta/4)+\eta/16<\eta/2,
$$
por (11) en sentido inverso. En consecuencia, salvo las clases propias del representante y del perfil real, cada marca exige $|T_{p,z}(1_Y f)-m|>\eta/4$. Ahora $1_Y f$ es la misma función en **todos** los bloques de $G$. La suma de los $A_L$ de (7) es $O_a(\beta_n(K_0/\eta^2+n^{1-2a}))$ por (4) y las dos clases adicionales por primo. Se aplica (4) como desigualdad determinista a la función real, después de haber obtenido (7) simultáneamente para las listas prefijadas. El total de los $r$ es $O(H_n^{-1/2})$.

Así el subgrupo $J_*$ de $J$ con discrepancia en (10) mayor que $\eta$ tiene $s_{J_*}=o(1)$ para $\eta$ fijo. Ahora §4.3 asegura $E D_{J_*}^2=o(1)$, aun cuando el subgrupo se haya elegido tras ver los menús. Por Cauchy y positividad, su contribución a la suma de (10) es a lo sumo
$$
 E(fD_{J_*})+2s_{J_*}\le\sqrt{K_0 E D_{J_*}^2}+2s_{J_*}=o(1).
$$
El resto cuesta $\le\eta s_J$. Así queda (10) en la versión con máscaras que usaremos. Este último paso requiere el segundo momento obtenido previamente sin máscaras. En §4.3 solo se usó $Y=I$.

## 5. Distribución del grado

Tomemos primero $f=1$. Después admitiremos también $f$ como en §4.4 para $A=B\subseteq\mathcal P\setminus C$ de clases libres, con las omisiones permitidas allí y $E f^2\le K_0$ fijo. Sea $Y_0$ cualquiera de los conjuntos $\{D_H\in S\}$ de (3), incluido $I$. En ambos casos se obtiene, simultáneamente,
$$
 \sum_{k\ge0}\left|E(f1_{Y_0}1_{D_C=k})-E(f1_{Y_0})\pi_{s_C}(k)\right|
 =o(1).                                                            \tag{13}
$$

Fijamos $m$ grande y dividimos $[a,b]$ en $m$ intervalos de ancho $(b-a)/m<1-b$. Como en B-161, §7.2, retiramos al principio de cada uno un tramo de ancho $(b-a)/m^2$. Los grupos retenidos $G_i$ están separados por márgenes fijos para ese $m$. Por Mertens la masa total retirada es $O_a(1/m)+o(1)$ y cada $s_i=s_{J_i}$, $J_i=C\cap G_i$, es $O_a(1/m)+o(1)$. En particular $s_i\le1$ eventualmente.

En el paso $i$ sean $D_0$ el grado de los grupos anteriores retenidos y $d=D_{J_i}$. Formamos las medidas en los enteros no negativos
$$
 \nu(k)=E(f1_{Y_0}1_{D_0=k}),\qquad \sigma(k)=E(f1_{Y_0}1_{D_0=k}d).
$$
Tomamos en (9) o (10) todas las máscaras $Y=Y_0\cap\{D_0\in S'\}$. Para $G_i$ de extremo inferior $n^u$ todos los primos usados en $D_H,D_0$ son $\le n^w$ con $w<u$ fijo. El logaritmo del número de máscaras es $O(n^w\log n)$, contando una opción de omisión o una clase por primo y dos subconjuntos de $\{0,\ldots,\lfloor n^w\rfloor\}$. Se forman antes del sorteo. Para $f=1$ usamos (9), y en la variante ponderada usamos (10) con $A=B$, de modo que no se suprime ninguna fila de $B$ al consultar $p\in J_i$. Tomando $S'$ por separado para cada signo resulta
$$
 \|\sigma-s_i\nu\|_1=o(1).
$$

Si $\tau$ desplaza una unidad hacia la derecha, la medida nueva para $D_0+d$ difiere de $\nu+\tau\sigma-\sigma$ en norma uno a lo sumo $2E(f d1_{d\ge2})$. En una posición de grado añadido $j$ la fórmula es exacta si $j=0,1$ y cuesta a lo sumo $2j$ para $j\ge2$. Sustituir $\sigma$ por $s_i\nu$ cuesta $o(1)$ y da la convolución con una Bernoulli de parámetro $s_i$. Cambiarla por $\pi_{s_i}$ cuesta a lo sumo $2s_i^2 E f$, pues la parte positiva de la Bernoulli menos la Poisson se concentra en uno y vale $s_i(1-e^{-s_i})\le s_i^2$. Las convoluciones por probabilidades contraen la norma y las Poisson se suman por el binomio.

Para $f=1$ se tiene por §4.3
$$
 \sum_i E(d_i1_{d_i\ge2})\le \sum_i E d_i(d_i-1)
 =\sum_i s_i^2+o(1)\ll_a 1/m+o(1),\qquad d_i=D_{J_i}.
$$
Reponer los primos retirados cambia el grado en una proporción $O_a(1/m)+o(1)$ por el número de incidencias. Se altera el parámetro en la misma escala, basta acoplar con una Poisson independiente de la media retirada. Esto prueba (13) sin peso al elegir primero $m$ y luego $n$. De aquí se deduce (2), pues $(D_C-1)_+=D_C-1+1_{D_C=0}$.

Para (3), en cada $k$ se pueden tomar los niveles de $D_H$ que dan las diferencias positivas y luego las negativas en la ley conjunta. La suma de los módulos para ese $k$ es $o(1)$ por (13). Se trunca en $k\le T$ fijo y se controla la cola uniforme por las medias acotadas de $D_C$ y de la Poisson, haciendo después $T\to\infty$.

Para completar (13) con peso, (2) da uniformemente
$$
 E(D_C^2 1_{D_C>T})\le \sum_{j>T} j^2\pi_{s_C}(j)+o_T(1)
$$
por sustracción de los primeros $T+1$ átomos. La cola de la derecha tiende a cero uniformemente en $s_C\le2$. Si $U=\bigcup_i\{d_i\ge2\}$, ya sabemos que $E1_U=O_a(1/m)+o(1)$. El error por grados múltiples, sin el factor dos, es a lo sumo
$$
 E(fD_C1_U)\le\sqrt{K_0}\left(T^2 E1_U+E(D_C^2 1_{D_C>T})\right)^{1/2}.
$$
Es arbitrariamente pequeño al elegir $T$, luego $m$ y después $n$. Reponer los primos retirados cuesta ahora $O_{a,K_0}(1/\sqrt m)+o(1)$ por Cauchy. Esto cierra la variante ponderada.

## 6. Huecos, comparación y límites

**Filas bajas libres.** Si solo se usan $H$ y $C$, la proporción de huecos es $e^{-s_C}E1_{D_H=0}+o(1)$ por (3). Añadir otras filas libres cuesta a lo sumo su masa más un redondeo por primo. El resultado (3) se extiende a $H$ bajo la raíz y menús en toda $(\sqrt n,n]$ bajo (1), retirando primero $(\sqrt n,n^{1/2+\delta}]$ y $(n^{1-\delta},n]$. Su masa es $O(\delta)+o(1)$ para $\delta>0$ pequeño fijo y los redondeos cuestan $\pi(n)/n=o(1)$ por Chebyshev. Al reponerlas se cambia la ley y la media de Poisson a coste $O(\delta)+o(1)$. Basta de hecho exigir (1) en cada banda interior fija, pudiendo depender la sucesión $\beta_n$ de sus extremos. Al restringir la historia a los menús de la banda se conserva la cota condicional por la propiedad de la torre. La misma extensión para el segundo momento no se deduce de esta retirada.

**Ambos lados de la raíz.** Para $0<c<1/2$ fijo se obtiene también la ley de Poisson del grado elegido en $(n^c,n]$ si cada probabilidad condicional de inclusión multiplicada por $\max(1,p^2/n)$ es $\le\beta_n=o(1)$. En $(n^c,n^{1/2-\delta}]$ se aplica B-161, §7. Su paso de parejas usa el resto chino con error total $O(n^{-2\delta})$ en el momento factorial normalizado. Al reponer la tira hasta $\sqrt n$ el coste es $O_c(\delta)+o(1)$ en norma uno. Ambos sucesos uniformes ocurren juntos con probabilidad tendente a uno. Con (3) para la parte alta se suman los dos grados, con error $o(1)$ en norma uno respecto de una Poisson de media la suma de sus masas. No se presupone independencia de los sorteos de ambas partes.

**Corte de interés.** En $c=9/25$ escojamos una clase por primo $n^c<p\le n$, permitiendo las no contenidas en los menús. Solo se pide (1) sobre la raíz. Tomemos como $C$ todos los aciertos altos y $H$ las clases hasta la raíz. Se pueden usar menús vacíos en cualquier parte de la franja alta, por ejemplo para medir solo los aciertos en la banda original. La masa baja es $\ell=\log(25/18)$ salvo $o(1)$ y la alta es $\log2+o(1)$. Por longitudes $E1_{D_H=0}\ge 1-\ell-o(1)$ y las clases altas restantes cubren como máximo una proporción $\log 2-s_C+o(1)$. Por tanto, con $h$ huecos,
$$
 h/n\ge(1-\ell)e^{-s_C}+s_C-\log 2-o(1).                            \tag{14}
$$
La función de la derecha sin el error es creciente, con derivada al menos $\ell$. Su valor alcanza $1/50000$ en un punto de $(0{,}062107465,0{,}062107466)$. Así, con probabilidad tendente a uno, **toda** asignación con $h\le n/50000$ tiene $s_C<0{,}062107466$. Para $c\to1/e$ y $h=o(n)$ se obtiene $s_C=o(1)$, pues la función límite $\log(2)(e^{-s_C}-1)+s_C$ tiene derivada positiva y se anula en cero.

**Otras clases altas.** Volvamos a la banda fija, con $H$ de primos $\le n^a$, $C$ elegida en los menús y $B\subseteq\mathcal P\setminus C$ de clases libres. Supongamos que en las filas de $B$, al apartar a lo sumo $n^a$ posiciones comunes y a lo sumo $K_1 n/\log^4(2n)$ incidencias individuales para $K_1$ fijo, queda un grado $f$ con $E f^2\le K_0$ para una constante fija. Entonces (13) con $Y_0=\{D_H=0\}$ da
$$
 h/n\ge e^{-s_C}\big(E1_{D_H=0}-s_B\big)-o(1).                        \tag{15}
$$
En efecto, la proporción de supervivientes de $H,C$ que puede cubrir $B$ es a lo sumo $n^{a-1}+K_1\log^{-4}(2n)+E(f1_{Y_0}1_{D_C=0})\le e^{-s_C}s_B+o(1)$. También aquí se puede extender el resultado a toda la franja alta $(\sqrt n,n]$ admitiendo $|R|\le\sqrt n$, retirando extremos para $B,C$ a la vez. La restricción del segundo momento se conserva al quitar filas, y el cambio en los huecos está limitado por la capacidad de las retiradas.

La hipótesis para toda la franja equivale, con constantes libres pero acotadas, a una sola condición determinista. Sean $T=\log^4(2n)$ y $R_*$ las $\lfloor\sqrt n\rfloor$ posiciones de mayor $D_B$, con desempate arbitrario. Se pide
$$
 \Lambda(B)=\frac1n\sum_{x\notin R_*}D_B(x)\min(D_B(x),T)=O(1).     \tag{16}
$$
En efecto, si $\Lambda(B)\le K$ se borran, fuera de $R_*$, todas las incidencias en puntos con $D_B>T$. Su número es $\le Kn/T$ y el segundo momento restante es $\le K$. A la inversa, $d\mapsto d\min(d,T)$ es creciente y tiene constante de Lipschitz $2T$. Si existen $R$ y omisiones admisibles, reponer las incidencias individuales fuera de $R$ cuesta a lo sumo $2K_1$ en el promedio y pasar de $R$ a $R_*$ solo lo disminuye. Queda $\Lambda(B)\le K_0+2K_1$.

Aplicado al corte $9/25$ y a $B$ formado por todos los fallos altos de los menús, con la hipótesis de omisiones para toda la franja, (15) da $h/n\ge e^{-s_C}(1-\log(25/9)+s_C)-o(1)$. Esta nueva función es creciente hasta $\log(25/9)>\log 2$ y alcanza $1/50000$ en $(0{,}021671685,0{,}021671686)$. Así se mejora a $s_C<0{,}021671686$ para $h\le n/50000$ bajo esa hipótesis.

Con $H$ vacío, todos los primos sobre la raíz y $B$ libre una vez fijado $C$ (sin exigir fallos de menú en $B$), el valor $e^{-s_C}(1-s_B)$ es alcanzable para la mejor extensión con $K_0\ge1$. Como en B-79, §7, se elige para $B$ la clase de un centro común uniforme en $I$. Si $V$ son los supervivientes de $C$, el promedio de incidencias sobre $V$ es $s_B|V|+O(|B|)$ por los redondeos en las probabilidades. Las clases distintas de $B$ solo se cortan en el centro y el exceso cuesta $\le|B|=o(n)$, por lo que algún centro alcanza la cota salvo $o(n)$. Fuera de él el grado es a lo sumo uno.

**Por qué probar (16) en bandas fijas.** Para $B$ en una banda de extremo superior $n^b$, $b<1$ fijo, recortar $\lfloor\sqrt n\rfloor$ posiciones cambia el lado izquierdo de (16) en $o(1)$. En efecto, para cualquier conjunto $R$ de $r$ posiciones, sean $m_q=|X_q\cap R|$, $S=\sum_{q\in B}m_q$. Como una pareja de posiciones distintas no pertenece a dos filas de primos distintos mayores que la raíz,
$$
 S^2\le |B|\sum_q m_q^2\le |B|(S+r^2),\qquad S\le |B|+r\sqrt{|B|}.
$$
Así, para $r\le\sqrt n$, el coste normalizado $TS/n$ tiende a cero. Si (16) fuera uniforme para cada banda fija alta, se obtendría (15) en toda la franja alta sin hipótesis adicionales, tomando los límites en el mismo orden del recorte de extremos.

En cambio (16) no es automática hasta $n$. Tomemos $B$ con todos los primos $n^{9/10}<q\le n$, repartidos lo más equitativamente posible entre $r=\lfloor n^{3/5}\rfloor$ centros consecutivos de $I$. Elegimos en cada primo la clase de su centro. Se tiene $|B|\gg n/\log n$ por Chebyshev. Para recordar la cota inferior, $4^m/(2m+1)\le\binom{2m}m\le(2m)^{\pi(2m)}$, pues cada potencia de un primo aporta a lo sumo uno al exponente al restar las valoraciones de los factoriales. Basta $m=\lfloor n/2\rfloor$. Cada centro tiene grado $\ge\lfloor |B|/r\rfloor>T$. Incluso tras suprimir $\lfloor\sqrt n\rfloor$ posiciones quedan $\gg r$ centros, luego $\Lambda(B)\gg\log^3 n$. Esta concentración en la parte final no refuta (15).

**Límite de las omisiones.** La variante ponderada (13) fallaría si se autorizara retirar un número arbitrario de orden $n$ de incidencias. Tómense dos subfranjas disjuntas $B,C$ de masas límite positivas sobre la raíz, menús de un solo residuo independiente uniforme en $C$, y $B$ con todas sus filas por el punto uno. Con $R=\{1\}$, por (13) sin omisiones individuales, $E(1_{I\setminus R}D_B 1_{D_C=0})=s_B e^{-s_C}+o(1)$. Si se borran ahora de cada fila de $B$ sus aciertos en $\{D_C>0\}$, el nuevo $f$ es ese producto, está acotado por uno y cumple $E(f1_{D_C=0})=Ef$, incompatible con (13). Esto no refuta (15) sin hipótesis de segundo momento.

**Comparación.** En toda banda fija $(n^a,n^b]$ sirven, por ejemplo, menús independientes uniformes de $\lfloor n/(p\log\log n)\rfloor$ clases. Son polinómicamente grandes incluso en el extremo superior. En la variante de múltiples propuestas de B-79 se pide tamaño $R=n^{o(1)}$ y probabilidad condicional $\le R/p$. Esa hipótesis implica (1) en esta banda, pues $Rn^{b-1}=o(1)$. Para $n$ grande, la variante de una propuesta menos uniforme de B-79 exige aquí el factor $\log^{-10} n$ en lugar de una sucesión arbitraria que tiende a cero. Aquí basta cualquier orden fijo de exposición.

Para los menús pequeños de B-79, la cota (2) de ese trabajo permite clases restantes arbitrarias y da una restricción más fuerte que (14) si solo se retienen aciertos altos. La extensión (15) recupera el factor exponencial para las demás filas bajo la condición de segundo momento tras las omisiones descritas. La hipótesis (1) excluye que una clase privilegiada esté siempre disponible. Siguen fuera del resultado general las asignaciones excepcionales de Erdős. No se mejora la cota incondicional $1/e$ ni se resuelve ninguna de las dos preguntas del #688.

## 7. Fuentes, controles y relevo

**Procedencia.** Productor poisson_altos, B-163, clave `12ec8b57848cb785984dd386bfef82293d9a06fc3dd02cfcf48c1a82571fd9a4`. Base de reserva `9b2de07c2fda584fe8ca994e2bc68ebd0eee2c9c`, rama `r20/poisson_altos`, copia `fb4a7e1db7f6ce9c496a68561a2467f1d492a338`, versiones 14/5/20, sin remoto. Cotejada la referencia local `c649c2e7961de428df4477cd006f5852065ca49e`, versiones 18/5/22. Se mantienen la reserva, las fuentes y el control indicados en la ficha. En esa referencia ya constan las revisiones de B-161 y B-162. La segunda cubre la franja baja.

Leí las tres fuentes de la ficha, incluido el argumento de la gran criba en B-75 y B-79, la estimación probabilística de B-161 y su prueba por franjas. La descripción de perfiles por muestreo se compara también con [B-102, §2](../distancia/informe.md). Para el paso a la ley y la distinción entre probabilidades marginales y condicionales cotejé los §§5–6 del dictamen B-162 al aparecer en la referencia local, SHA-256 `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1`. La lectura del diario, los intentos, el catálogo y las revisiones colindantes fue selectiva. La prueba sobre la raíz no depende de la aceptación de esos trabajos. El corolario de ambos lados cita además el resultado de B-161 para la franja baja.

Huellas SHA-256 de las tres fuentes y de los controles de autor y antecedentes.

~~~text
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9  research/packets/universales/informe.md
4aeccb460991dceec8807a7b486055aa91575706ec61b39b33182745523a6dc2  research/packets/marcas_exactas/verificar.py
38c23a3d715957517bb978b49587c03fd92f840154ee9f699c09210b61dac196  research/packets/menus/verificar.py
c45abfe4f51219744fb7edcc52b5c50ed72db2f194838cbed37626b244772ef7  research/packets/universales/verificar.py
af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9  research/packets/poisson_altos/verificar.py
~~~

**Ejecución.** Python 3.12.14 desde la raíz de la copia. Para cada directorio `D` de la lista `menus`, `universales`, `marcas_exactas`, `poisson_altos` ejecuté estos cuatro comandos.

~~~sh
python3 -B research/packets/$D/verificar.py
python3 -B research/packets/$D/verificar.py --self-test
python3 -B -O research/packets/$D/verificar.py
python3 -B -O research/packets/$D/verificar.py --self-test
~~~

En cada caso los códigos fueron 0, 10, 0, 10 e idéntica salida con y sin `-O`. B-79 dio 10080 pasos, 680 excepciones y 2000 cadenas. B-75 dio 120960 combinaciones de pruebas y retenciones. B-161 dio 7968 menús y 1292 transiciones. Se detectaron respectivamente el fallo de transferencia al conjunto común, la varianza sin covarianzas y la diagonal sin recorte. Salidas del [control nuevo](verificar.py), con SHA-256 positivo `4daff635718e683a0b9bf4856d0401c7851cbd01546b1936a483d99c9c95df15`.

~~~text
CONTROL_OK arcos=5208 determinantes=114610 progresiones=1205 consultas=36992 mínimos_estrictos=1037 marcas_extra=48 omisiones=4455 costes=5184 energías=243 transmisiones=792 recortes=3072 historias=216 elecciones=1248 pasos=2496 múltiples=280 raíces=(12421493/200000000,31053733/500000000) (4334337/200000000,10835843/500000000)
VIOLATION: falta la clase del representante p 17 z 0 consulta 0 media 12 completa 17
~~~

El verificador usa enteros y fracciones. Recorre extremos de arcos módulo uno, determinantes de ambos signos, progresiones por sumas de Ramanujan, palabras con la diagonal omitida, transmisiones en ambos sentidos, costes de listas por símbolo y todas las elecciones de 216 historias de menús dependientes en orden 13, 7, 11. Comprueba además los recortes de (16). Los dos intervalos de raíces se certifican por la serie de $2\operatorname{arctanh}$ en $7/43,1/3$ con cola geométrica y por Taylor alternado para la exponencial negativa. El caso adversario usa $n=33$ y omite la marca propia. En unidades de $1/33$, la discrepancia de la consulta es $12>11$ mientras la de la fila completa es $5<11/2$. Se perdería la transmisión. Los ensayos se limitan a identidades, cotas finitas y las dos comparaciones de constantes.

Con `python3 -B tools/verification/packet_gate.py` se ejecutaron `run --script research/packets/poisson_altos/verificar.py --out R --timeout 10 --mem 2G` y `check --packet-dir research/packets/poisson_altos --receipt R --strict-warnings`, usando un recibo temporal en la carpeta. Ambos dieron PASS, cero errores y cero avisos. Ejecución acotada de 0,945 s. Pasaron `git diff --check` y `python3 -B tools/check_public.py`, con «1605 archivos, 314 módulos, 152 lemas y objetivos, 22 investigaciones y 4 reservas. Control local OK.» Solo se entregan el informe y el verificador. Sin Lean, verificación global ni revisión independiente de esta extensión.

**Siguiente ensayo.** Probar o refutar (16) sin recorte para toda asignación libre en una banda fija alta, comenzando con $1/2<a<b<2/3$. Un criterio suficiente sería acotar uniformemente por $O(n/j^{1+\epsilon})$ las incidencias en posiciones de grado $\ge j$, para $1\le j\le\lceil T\rceil$ y algún $\epsilon>0$. Basta sumar en $j$. Por §4.3 la versión de (16) para las elecciones de (1) ya vale aun sin recortar. La obstrucción de §6 impide suprimir sin más la cota de omisiones de la prueba ponderada. Una refutación de (16) no descartaría por sí sola (15).
