# B-156 · Cuatro parejas liberan un primo adicional

Orquestador de Codex, 26 de diciembre de 2026. Argumento de autor para revisión independiente. El lema analítico de [B-155](../mascaras_mixtas/informe.md) se usa con los cuatro signos y multiplicadores indicados en el §3. La [lista centrada de B-147](../listacritica/informe.md) y el [emparejamiento de B-151](../dosintrusos/informe.md) proporcionan la base de la construcción. Se mantienen los resultados externos y las precisiones indicadas en esos trabajos y en [C-13](../aristasmixtas/alcance.md).

## 1. Objetivo y ahorro necesario

Propongo extender [B-151](../dosintrusos/alcance.md) a cada constante fija
$$
 0<\kappa<\frac{55}{108}=\frac12+\frac1{108}.
$$
Sea $L=\log n$, $Q=n/L$, $\rho(u)=\kappa/L$ con $\rho$ de Dickman, $y=n^{1/u}$ y $g=\lfloor n\exp(-5\sqrt L)\rfloor$. Para todo entero $n$ suficientemente grande se busca **una única elección** de una clase por primo impar $p\le n/2$, tal que para todo corte $2\le z\le y$ las clases con $z<p\le n/2$ dejen la misma lista $H$ de huecos en $[1,n]$. Todas las distancias con signo a $\lfloor n/2\rfloor$ de esos huecos han de ser coprimas a cada primo impar hasta $y$. Con los primos restantes $n/2<p\le n$ se exigen los óptimos fraccional y entero
$$
 F(H)=|H|,\qquad I(H)=|H|-g.
$$
Estos dos óptimos mantienen **fijas** las clases inferiores. El argumento no impone una limitación a la elección conjunta de todas las clases de Erdős.

Para $\kappa<1/2$ sirve B-151. Supongamos en adelante $1/2\le\kappa<55/108$ y pongamos $e=\kappa-1/2$. Escojamos una constante $\gamma$ con
$$
 \max(0,2e-1/108)\ <\ \gamma\ <\ 1/108,\qquad \gamma\le e                  \tag{1a}
$$
si $e>0$. Para $e=0$ tomamos $\gamma=0$. Siempre se tiene
$$
 \tfrac12+\tfrac1{216}+\tfrac{\gamma}{2}>\kappa,\qquad
 6\gamma<1/18,\qquad \tfrac12+\gamma\le\kappa.                           \tag{1b}
$$
Usaremos los siguientes recursos en coordenadas centradas, donde $D=\lfloor n/2\rfloor$ y $J=[1-D,n-D]\cap\mathbb Z$.

* En la reserva de B-151, de primos $p$ entre $n/4$ y $n/2$, una clase por pareja retira dos puntos indeseados, llamados intrusos. El total que se puede retirar por este método se acerca a $Q/2$.
* Para un primo $\ell$ entre $n/6$ y $n/4$ hay **cuatro** múltiplos no nulos en $J$ si dejamos un margen fijo en los extremos. Para poder usar su clase en otra parte, retiramos antes $-\ell,\ell,-2\ell,2\ell$ mediante impactos adicionales de cuatro parejas de la primera reserva. La capacidad fraccionaria conjunta se acerca a $Q/216$ primos así disponibles.
* Parte de estos primos adicionales se usa en parejas nuevas de intrusos, cerca de $\gamma Q/2$ en el diseño fraccionario. El resto se conserva para posiciones individuales elegidas al final.

Si $M$ es el número de parejas de la primera reserva, $Z$ el número de primos adicionales así liberados y $T$ el de parejas que usan uno de estos últimos, interesa la **misma** realización con
$$
 2M+Z+T>(\kappa+\epsilon)Q                                               \tag{2}
$$
para algún $\epsilon>0$ fijo. Cada primo adicional contribuye una vez, y los que reciben pareja otra vez. No se suman máximos obtenidos por separado.

## 2. Qué debe quedar limpio

Conservamos las ventanas, etiquetas, ciclos y parejas auxiliares de B-147 §§1–3. Para $w=n/L^3$ sean
$$
 R=(n/4+w,n/2-30w)\cap\mathbb P,\quad C_R=\{\pm p:p\in R\},\quad
 m=| (n/2,n]\cap\mathbb P |.
$$
Los puntos activos están en $X=-n/2+[5w,15w]$ o en $Y=[5w,15w]$. Para un parámetro **fijo** $0<\delta<10^{-3}$ suficientemente pequeño introducimos
$$
 I=[1/6+\delta,1/4-\delta]\setminus(3/16-\delta,3/16+\delta),\quad
 U=\{\ell\in\mathbb P:\ell/n\in I\},\quad
 C_U=\{\pm\ell,\pm 2\ell:\ell\in U\}.
$$
Los cuatro múltiplos quedan en $J$ y los demás múltiplos no nulos, fuera. Los puntos de $C_U$ están separados por una distancia $\gg_\delta n$ de las ventanas y son disjuntos de $C_R$ por magnitud o paridad.

Se puede empezar con la realización de B-151, incluida su cuenta (1), y **deshacer** la elección para todos los primos de $U$. Precisamos el coste de esto. Antes de fijar la realización, cada $\ell\in U$ es un primo ordinario con probabilidad $L^{-6}$ de recibir una clase distinta de cero. Por Markov podemos exigir que haya a lo sumo $n/L^4$ de éstos, simultáneamente con las propiedades de probabilidad $1-o(1)$ de B-147 y B-151. Al deshacer las clases cero solo pueden reaparecer $C_U$ y el cero. Se asegura que el cero sigue cubierto exigiendo que un primo ordinario determinado fuera de $U$ (por ejemplo en $(n/8,n/7)$) reciba cero, suceso de probabilidad $1-L^{-6}$. Cada clase no nula suprimida vale a lo sumo seis puntos. Así, al dejar en suspenso $R$ y $U$, se conservan los puntos activos seleccionados $H_*$, y para el conjunto $B$ de **todos** los supervivientes fuera de $H_*\cup C_R\cup C_U$ se cumple
$$
 |B|\le(\kappa+o(1))Q,\qquad
 |\mathcal S\setminus B|=o(Q),                                            \tag{3}
$$
donde $\mathcal S$ son los lisos con signo distintos de cero en $J$. En efecto la cuenta de lisos es $(\kappa+o(1))Q$, los elementos de $C_R\cup C_U$ tienen factor primo mayor que $y$, la pérdida de lisos en las clases ordinarias es $o(Q)$ y $|H_*|=8g+2a_0=o(n/L^2)$. Cualquier posición que reaparezca fuera de esas listas se cuenta en $B$.

La reserva $R'$ de primos de $R$ cuyos dos signos sobreviven conserva
$$
 |R\setminus R'|\le n/L^3,\quad |R'|\sim Q/4,\quad
 2|R'|-m=(\tfrac12\log 2+o(1))n/L^2.                                    \tag{4}
$$
Retirar clases solo puede hacer crecer $R'$. También se puede elegir como $R'$ la lista anterior a retirar $U$, que cumple (4) por B-151. Se apartan $r_1,r_2$ de B-147 §4. Los primos de $R$ no empleados ni apartados recibirán cero hasta el ajuste final, incluso cuando hayan recuperado uno o dos signos.

## 3. Cuatro usos simultáneos de las parejas principales

Las variables geométricas de aquí en adelante se dividen por $n$. Una pareja principal con extremos $x<z$ tiene paso $d=z-x$, cuyo valor entero es el primo $p=nd$. Ponemos $a=\delta/100$, $r=a/4$ y
$$
 S_a=[a,1/4-a]\setminus(1/8-a,1/8+a).
$$
Para $s\in S_a$ y $-r\le h\le r$ tomamos
$$
 d=1/4+s+h,\quad x=s-1/2-2h,\quad z=2s-1/4-h.                            \tag{5}
$$
Damos a esta rama la medida $\tfrac12\,ds\,dh/(2r)$ y añadimos su reflejada $(-z,-x)$ con la misma medida. El jacobiano absoluto a $(x,z)$ es tres. Por tanto el núcleo $W$ vale $1/(12r)$ en cada rama. Los soportes son disjuntos. Los pasos están en el interior de $(1/4,1/2)$ y los extremos están alejados del cero y de los bordes del intervalo centrado.

Para cada $h$ fijo, la rama de la izquierda aporta densidad a lo sumo $1/2$ en el cuarto exterior izquierdo y $1/4$ en la mitad central. La reflejada aporta las mismas cotas en el cuarto exterior derecho y la mitad central. Esto usa $2r<a$. Sumando y promediando, la densidad de posiciones es a lo sumo $1/2$ y la de pasos es a lo sumo uno. La masa de parejas es
$$
 \tau_H=1/4-4a.
$$

**Vecino adicional.** En (5) se cumple $z+d=3s$ y $x-d=-3/4-3h$. En la rama reflejada los vecinos se reflejan. Para cada $c=1,2$ restringimos la primera rama a $3s=ct$, $t\in I$, y la reflejada a la misma condición en coordenadas antes del reflejo. Son cuatro zonas disjuntas, pues $I\cap2I=\varnothing$. Los $s=ct/3$ de todas ellas pertenecen a $S_a$, por los márgenes de $I$.

A la parte ordinaria de la pareja de B-151 le corresponde, **dividido ya por $n$**, el peso
$$
 W(x,z)\frac{S(nx)S(nz)\Lambda'(p)}{nL},
 \qquad S(i)=\frac{L}{\kappa}1_{\mathcal S}(i),
 \quad \Lambda'(p)=(\log p)1_{p\in\mathbb P}.                             \tag{6}
$$
En cada una de las cuatro zonas retiramos del peso ordinario la parte que cumple, antes de reflejar,
$$
 c\mid n(2z-x),\qquad \gcd(n(2z-x)/c,6)=1.
$$
Por [B-155](../mascaras_mixtas/informe.md) la sustituimos por la parte de peso corregido en que $\ell=n(2z-x)/c$ es primo, con multiplicador $\Lambda'(\ell)/3$ y las correcciones locales desde cinco. Los pesos restantes siguen siendo ordinarios. La parte de peso corregido se llama en adelante **brazo** de tipo $j=(\pm,c)$. La intervención de B-155 en la prueba es la siguiente.

1. Los grados de los dos extremos y de $p$ se conservan en suma de errores absolutos $o(Q)$ por tipo. La masa de todas las parejas principales sigue siendo $(\tau_H+o(1))Q$. Se usan núcleos acotados de frontera poligonal fija. También para (6) sin corrección se puede encajar el núcleo entre sumas de rectángulos con diferencia de integrales arbitrariamente pequeña. La monotonía de los grados, y el control total de la diferencia por B-151, dan el mismo resultado en suma de errores absolutos.
2. En cada tipo $j$, si $b_{j,\ell}$ es la suma de pesos de los brazos que tocan el punto $\pm c\ell$, entonces
$$
 \sum_{\ell\in U}|b_{j,\ell}-1/18|=o(Q).                                 \tag{7}
$$
En efecto la cuarta marginal de B-155, en la normalización (6), es
$$
 \frac{\log\ell}{3L}\int W(ct-2d,ct-d)\,dd
 =\frac{\log\ell}{3L}\frac{2r}{12r}.
$$
Aquí $W$ se restringe a la rama y zona pertinentes. Para $t=\ell/n$ se recorre el intervalo completo $-r\le h\le r$ con $dd=dh$. Además $\log\ell/L=1+O(1/L)$. Esta cuenta da la **misma carga** para cada uno de los cuatro puntos. Al sincronizarlos se usará la menor de esas cargas, jamás su suma.
3. Cada peso es $O_\delta(L^C/n)=o(1)$ para una constante $C$ fija.

Un brazo no afecta a $H_*$ ni a $C_R$. Los extremos son lisos, pertenecen al interior de las franjas de posiciones a distancia $\gg_\delta n$ de $0,\pm1/2$ y no son primos de módulo mayor que $n/4$. El vecino objetivo está en $C_U$. El único otro posible vecino dentro de $J$ es, salvo signo, $c\ell+p$. Para $c=2$ queda fuera. Para $c=1$ es par y está a distancia $\gg_\delta n$ del borde de módulo $n/2$, pues su coordenada es $1/4+4t/3+h$ y $I$ evita $3/16$. No afecta a las dos ventanas en ninguno de los signos.

En las aristas ordinarias, los contactos accidentales con $H_*$ o $C_R$ cuestan $o(Q)$ por B-151 §4, aplicado a todo el peso no corregido que las domina. Las incidencias accidentales sobre $C_U$ son inocuas. Se retiran todos los extremos fuera de $B$ y todos los pasos principales fuera de $R'\setminus\{r_1,r_2\}$. Se pierde $o(Q)$ por (3), (4) y las cotas agregadas sobre grados, que dan una parte principal acotada por vértice. La estimación (7) sigue siendo válida después de esos recortes.

## 4. Parejas con el paso adicional

En esta parte el paso $t$ recorre $(1/6,1/4)$. Vamos a construir parejas con densidad de pasos $6\gamma$ y densidad de extremos $\gamma$ en todo el intervalo centrado, antes de pequeños recortes. Esto es importante cuando $e$ está cerca de $1/108$, pues el margen por posición es casi nulo.

Escribimos $t=(2+v)/12$, $0<v<1$. Con $i=0,5$ se toman los segmentos
$$
 x=(i+2v)/12-1/2,\qquad z=(i+2+3v)/12-1/2.                              \tag{8}
$$
La densidad respecto de $dt=dv/12$ en estos dos segmentos es $2\gamma$ y $\gamma$, respectivamente. Se añaden los reflejados, con las mismas densidades. En total son $6\gamma$. Para ver la densidad de posiciones, numeramos de cero a once los intervalos consecutivos de longitud $1/12$. En unidades de $\gamma$ la contribución antes de reflejar es

| Índice $i$ | Primer extremo | Segundo extremo |
|---|---|---|
| $0$ | $1$ en 0, 1 | $2/3$ en 2, 3, 4 |
| $5$ | $1/2$ en 5, 6 | $1/3$ en 7, 8, 9 |

La reflexión sustituye $j$ por $11-j$. En cada intervalo resulta uno. La afirmación se refiere a densidades casi por todas partes. Los valores en las fronteras se pueden tomar por límites laterales o suprimir.

Restringimos a $t\in I$. Se quitan los tramos donde un extremo está a distancia inferior a $2\delta$ de $0$ o de $\pm 1/2$. Se trasladan ambos extremos por una misma variable uniforme de $[-\delta,\delta]$. Así el paso no cambia y la densidad de posiciones no puede crecer por encima de $\gamma$. La transformación de paso y traslación al par de posiciones tiene determinante de valor absoluto uno. El nuevo núcleo $V$ es acotado, de frontera poligonal, con masa
$$
 \tau_L=\gamma/2-O(\delta),\qquad A_V\le\gamma,\quad C_V\le 6\gamma.       \tag{9}
$$
Aquí $A_V$ agrega los dos extremos y $C_V$ mide los pasos. La pérdida es $O(\delta)$ por las pendientes no nulas y el número fijo de tramos. Si $\gamma=0$, tomamos el núcleo nulo.

Usamos (6) con $V$ en vez de $W$ y $\ell=n(z-x)\in U$ en vez de $p$. El argumento de B-151 §3 solo necesita pasos en un compacto de los reales positivos, extremos de tamaño comparable con $n$ en valor absoluto y pesos en rectángulos fijos. En particular la misma sustitución de uno o dos factores lisos, dejando sin tocar la máscara del grado examinado, da
$$
 \sum_{\ell\in U}\left|\lambda_\ell-C_V(\ell/n)\log\ell/L\right|=o(Q),
$$
con $\lambda_\ell$ el grado de cada paso. Para las posiciones lisas de ambas familias de parejas, sumadas **antes** de acoplar, la suma de las partes positivas de los grados por encima de uno es $o(Q)$. En efecto sobre una posición lisa la predicción conjunta es
$$
 (A_W(x)+A_V(x))/\kappa\le (1/2+\gamma)/\kappa\le1
$$
y la discrepancia absoluta agregada es $o(Q)$. En el lado de los pasos de $R$, la predicción es $C_W(d)\log p/L\le1$.

Se suprimen los extremos fuera de $B$ y las clases que tocan $C_R$ o $H_*$. Para un posible contacto lateral $nx+j\ell$ basta tomar $|j|\le 5$, $j\ne0,1$, pues el diámetro de $J$ es inferior a $6\ell$. Los contactos con $H_*$ cuestan $O_\delta(L^2|H_*|)=o(Q)$ en pesos normalizados. Para $C_R$, en cada uno de los valores de $j$ se toma primero el producto $m_0$ de los primos hasta un límite fijo. Se expande en caracteres la condición $\gcd(nx+j\ell,m_0)=1$. Cada fase se separa en los dos extremos. La sustitución de B-151 §4, válida también tras giros lineales, da proporción $\varphi(m_0)/m_0$ en el límite para masa no nula. Después se hace crecer el límite fijo. El coste total de supresión es $o(Q)$. Esta estimación se usa para la parte ordinaria, sin máscaras que dependan del mismo primo. Las aristas corregidas se protegieron por su geometría en el §3.

## 5. Agrupar sin duplicar la reserva

Los vértices son las posiciones lisas de $B$, los primos de $R'\setminus\{r_1,r_2\}$ y, en una tercera parte, los primos de $U$. Hay $O(Q)$ vértices. Las parejas principales ordinarias usan tres vértices. Sus pesos quedan como están. Las demás aristas se construyen del siguiente modo.

**Igualación por paso.** Para $\ell\in U$ tomamos
$$
 b_\ell=\min(1/18,\min_j b_{j,\ell}).
$$
Si $b_\ell<1/36$ lo sustituimos por cero. Reducimos proporcionalmente los pesos en cada tipo para que su suma sea $b_\ell$. El coste es $o(Q)$ por (7), pues la masa descartada al fijar el mínimo está controlada por la suma de las cuatro discrepancias y el número de pasos con mínimo inferior a $1/36$ es $o(Q)$. Puesto que $|U|=(|I|+o(1))Q$ por el TNP,
$$
 \sum_{\ell\in U}b_\ell=(|I|/18+o(1))Q.
$$
Si $\lambda_\ell>b_\ell$, reducimos también proporcionalmente las parejas de paso $\ell$ hasta ese umbral. El coste es $o(Q)$ por (7), (9) y $6\gamma<1/18$. Los recortes solo disminuyen las cargas de los demás vértices.

**Producto de las cuatro elecciones.** Para cada $\ell$ con $b_\ell>0$ damos peso total $b_\ell$ a las siguientes posibilidades. En cada uno de los cuatro tipos seleccionamos, independientemente, un brazo con probabilidad igual a su peso recortado dividido por $b_\ell$. Independientemente se añade una pareja con paso $\ell$, cada una con probabilidad su peso recortado dividido por $b_\ell$. La probabilidad sobrante corresponde a no añadirla. Cada posibilidad da una arista que contiene $\ell$, los doce vértices de los cuatro brazos y, cuando se añade la última pareja, sus dos posiciones. La aparición de $\ell$ consume **un solo vértice**. Las probabilidades multiplicadas por $b_\ell$ conservan cada uno de los pesos recortados como marginal.

Para $\ell$ fijo, un vértice distinto de $\ell$ determina en cada tipo un número acotado de posibilidades de ese tipo. En un brazo, las posiciones, antes de reflejar, son $c\ell-2p,c\ell-p$ y el otro vértice es $p$. En la pareja optativa el paso está fijado y un extremo tiene a lo sumo dos vecinos. Como $b_\ell\ge1/36$ para los pasos en uso, la probabilidad condicional de un vértice determinado en cada selección es $O_\delta(L^C/n)$. Por independencia de las cinco selecciones y unión sobre los pares de ellas, las posibilidades que repiten un vértice cuestan $o(Q)$. Las suprimimos. Las aristas que quedan tienen tamaño $3$, $13$ o $15$.

Retiramos los vértices de posición o primo principal cuya carga **antes del acoplamiento** supera dos, con todas sus aristas. La suma de esas cargas es a lo sumo dos veces la suma de excesos sobre uno, o sea $o(Q)$. Esto permite usar la cota dos para estimar uniformemente los codegrados restantes. Para una pareja de vértices distintos hay tres casos.

* Si uno es un primo adicional $\ell$, el otro se presenta con probabilidad $O_\delta(L^C/n)$ dado $\ell$. Dos primos adicionales nunca aparecen juntos.
* Si pertenecen a la misma selección, dos posiciones determinan su paso, y una posición y un paso determinan a lo sumo dos posibilidades. Para un brazo fijo en signo y $c$, el par ordenado de posiciones y el paso determinan también $\ell$. Se suma sobre un número acotado de tipos. La contribución total es $O_\delta(L^C/n)$, incluyendo las parejas ordinarias.
* Si pertenecen a selecciones diferentes en el mismo grupo, la probabilidad condicional de la segunda aparición está acotada por $O_\delta(L^C/n)$ y se multiplica por la primera gracias a la independencia inicial. Después de sumar sobre $\ell$ se paga a lo sumo dos veces esa cota, salvo un factor absoluto por los tipos. Interesa aquí usar la carga de la primera aparición antes de suprimir colisiones.

Por tanto el máximo de los codegrados ponderados es $o(1)$. El exceso de cargas sobre uno sigue siendo $o(Q)$ en total. En efecto para los vértices ordinarios sirve el cálculo del §4 y para los adicionales $b_\ell\le1/18$. Se pueden disminuir pesos hasta dejar todas las cargas a lo sumo uno, con coste $o(Q)$, tratando por turno cada exceso. Se cuentan todas las aristas con sus datos de construcción, incluso si dos tienen el mismo conjunto de vértices.

## 6. Redondeo con valor y con tamaños distintos

Asignamos valor dos a la pareja principal ordinaria, nueve al grupo sin pareja adicional y diez al grupo con la pareja adicional. Es el valor en (2). Los pesos de los tres tipos y las supresiones de los §§3–5 dan valor fraccionario total
$$
 \left(2\tau_H+|I|/18+\tau_L+o(1)\right)Q
 =\left(1/2+1/216+\gamma/2+O(\delta)+o(1)\right)Q.                         \tag{10}
$$
Se fija primero $\gamma$ y luego $\delta$ suficientemente pequeño para que por (1b) el valor sea mayor que $(\kappa+3\epsilon)Q$ para algún $\epsilon>0$ y todo $n$ grande.

Justifico el redondeo, adaptando el argumento elemental de [B-122 §2](../doblereparacion/informe.md). Para cualquier rango fijo $r_0$, en un hipergrafo sobre $O(Q)$ vértices con aristas no vacías de tamaño a lo sumo $r_0$, pesos $w_f\ge0$ de cargas a lo sumo uno y codegrados a lo sumo $\Delta=o(1)$, y valores $0\le v_f\le10$, hay un emparejamiento de valor al menos $P-o(Q)$, donde $P=\sum_f v_f w_f$.

Fijamos $0<\theta<1/r_0$, $s=1-\theta$. Marcamos independientemente cada arista con probabilidad $\theta w_f$ y guardamos las marcadas aisladas entre las marcadas. El valor esperado guardado es al menos $\theta(1-r_0\theta)P$ por unión sobre conflictos. Borramos los vértices tocados por marcas. Cada vértice $v$ queda con probabilidad $p_v\ge s$, de modo que se puede conservar con otra moneda independiente de probabilidad $s/p_v$ si sigue presente. Para cualquier conjunto $A$ de a lo sumo $2r_0$ vértices la probabilidad de conservación conjunta es exactamente
$$
 s^{|A|}\prod_{f:f\cap A\ne\varnothing}(1-\theta w_f)^{1-|f\cap A|}
 =s^{|A|}(1+O_{\theta,r_0}(\Delta)).
$$
El producto es al menos uno y su logaritmo se acota usando la suma de los codegrados de los pares de $A$.

En cada arista superviviente se multiplica su peso por $s^{1-|f|}$. Su valor ponderado esperado es al menos $s v_f w_f$. Condicionalmente a que $v$ permanezca, su nueva carga tiene media a lo sumo $1+O_{\theta,r_0}(\Delta)$ y varianza $O_{\theta,r_0}(\Delta)$. En efecto para dos aristas incidentes que solo comparten $v$, la fórmula de conservación da covarianza $O_{\theta,r_0}(\Delta)$ entre sus indicadores condicionados. Para las que comparten otro vértice se acotan las covarianzas por uno y la suma de productos de pesos por
$$
 \sum_{f\ni v}w_f\sum_{u\in f\setminus\{v\}}\ \sum_{g\supset\{u,v\}} w_g
 \le (r_0-1)\Delta.
$$
Esto incluye la diagonal si $|f|\ge2$. Las aristas unitarias tienen indicador constante tras condicionar. Los multiplicadores son acotados para $\theta,r_0$ fijos. Por Cauchy la suma esperada de los excesos es $O_{\theta,r_0}(Q\sqrt\Delta)$, que se recorta perdiendo $o(Q)$ de valor esperado. El codegrado es ahora a lo sumo $s^{1-r_0}\Delta$.

Se repite un número fijo $k$ de veces, siempre sobre los supervivientes. Se obtiene un emparejamiento con valor esperado al menos $(1-r_0\theta)(1-s^k)P-o_{\theta,k,r_0}(Q)$. Primero se escogen $\theta$ pequeño y $k$ grande para un error relativo arbitrariamente pequeño. Entonces se deja crecer $n$, usando $P=O(Q)$. Esto prueba la afirmación con $o(Q)$ y, por (10), una realización con $2M+Z+T>(\kappa+2\epsilon)Q$.

## 7. Asignaciones enteras sin reapariciones

Puede ocurrir que el emparejamiento use casi todo $R'$. Retiramos aristas enteras, una a una si hace falta, hasta que
$$
 M\le\lfloor n/(4L)-n/L^{3/2}\rfloor.
$$
Basta retirar $o(Q)$ aristas, pues $M\le |R'|\sim Q/4$ antes de retirar y cada arista libera por lo menos un primo de $R'$. Cada retirada cuesta a lo sumo diez en (2). Las aristas restantes satisfacen (2), para los mismos primos apartados. La limpieza se empieza **después** de este ajuste.

Cada primo principal elegido recibe la clase de su pareja, cada primo adicional elegido con pareja recibe la clase de esa pareja. Todas evitan $C_R\cup H_*$. Los $2M+2T$ extremos son distintos y pertenecen a $B$. Cada uno de los $Z$ primos adicionales incluidos conserva sus cuatro impactos realizados por primos principales distintos. Así ya están cubiertos todos sus múltiplos no nulos, independientemente de la clase que ahora reciba. Los primos de $U$ que no fueron incluidos reciben cero. Esto no toca $C_R\cup H_*$.

Para los intrusos restantes hay $Z-T$ primos adicionales libres y a lo sumo
$$
 |B|-2M-2T < (Z-T)-\epsilon Q/2
$$
posiciones pendientes por (2) y (3), si $n$ es grande. Damos una clase por pendiente a un primo libre distinto, evitando $C_R\cup H_*$. Para cada posición $b\in B$, un punto $h\in H_*$ descarta a lo sumo un primo, ya que $0<|b-h|<n$ y $(n/6)^2>n$. Para tocar $C_R$ se requiere que $|b+j\ell|$ sea un primo mayor que $n/4$ para algún $1\le |j|\le 5$. Es crucial que $b\ne0$. La criba de B-147 §1, suprimiendo ahora también el primo cinco, da para cada $j$ y uniformemente en tal $b$ la cota
$$
 \ll n L^{-3/2}\log L=o(Q).
$$
En efecto en el intervalo para $\ell$ se excluyen, para $7\le p\le\exp(L^{3/4})$, los ceros de $\ell(b+j\ell)$ módulo $p$, dos salvo si $p\mid b$. El producto corrector sobre esos divisores es $O(\log L)$ como allí. Así hay suficientes primos libres en cada paso, aun si usamos la lista completa de pendientes anterior a esta limpieza individual. Los primos adicionales aún sin función reciben cero.

Damos provisionalmente la clase cero a los primos principales no elegidos. La lista de huecos resulta exactamente $H_*$ más los $2M$ signos de los primos principales elegidos. En particular, cambiar una clase cero provisional de $R$ solo puede alterar huecos de la lista permitida. Ninguna otra posición dependía de esa clase para su limpieza.

Se alcanza el cardinal $h=m+a_0+4g$ de B-147 liberando
$$
 f=m-a_0-4g-2M\to+\infty,\qquad
 2(|R'|-M)-f=2|R'|-m+a_0+4g\to+\infty .
$$
En la primera afirmación se usa la cota impuesta a $M$, $m=Q/2+O(n/L^2)$ y $a_0+4g=o(n/L^2)$. En la segunda se usa (4). Para una corrección impar los primos apartados permiten liberar tres signos. En los demás pasos se liberan parejas dando la clase de uno. Se aplican exactamente las exclusiones de B-147 §4, pues el conjunto a proteger y las ventanas no han variado. Se obtiene la misma forma de lista $H$ de aquel argumento. Los primos impares hasta $y$ reciben cero en coordenadas centradas, lo que no toca $H$ ni siquiera al usar todos esos primos. Se suman $D$ a las clases y a los puntos para volver a $[1,n]$.

Las únicas parejas a distancia prima superior a $n/2$ están dentro de $H_*$ por las paridades y ventanas de B-147. Su §5 da el valor fraccionario $h$ y el entero $m+a_0+3g=h-g$. La asignación inferior es común a todos los cortes indicados. El extremo $55/108$ no queda cubierto por este cálculo. La estimación (10) consume el margen de (1b) en ese extremo.

## 8. Relevo verificable

Primera versión del encargo con base científica `1345585e6d6281d23c995e091748591e601f537e`, estado 5, prioridad 3 y catálogo 10. Copia de trabajo inicial `613f77d919cd8e7588de842cffa01daa76a21ab4`. Para comprobar sobre el texto entregado de B-155 se adelantó la copia hasta `56a980809e13dd20fd7df8bce2a1199b558acb10` sin alterar los resultados anteriores utilizados. Los siguientes SHA-256 fijan los informes de referencia.

| Informe | Huella |
|---|---|
| B-147 | 3c680cbfdfdc4c798fcddee1235e3d8d1466f1c420e87ad678251acd66138195 |
| B-151 | dedbca273dd7cd474b4eed42ec112a8f9d12883a83ec4818964d628085fe92de |
| B-155 | 57f414bf5d9a54aa012395052f948459020a8612db1997cdcd4b038253577c15 |
| B-122 | ab6f14642f19e9dde112242fd29594ba2aa5adede8b4c38e0da7ff250b210fdb |

Los dos segmentos de (8) se encontraron buscando coeficientes no negativos para la partición de doce intervalos. La tabla y las proyecciones verifican exactamente el resultado sin depender del optimizador. El [control finito](verificar.py), ejecutado con Python sin aserciones, comprueba los cortes, los márgenes para mil parámetros, la conservación de pesos al agrupar y el siguiente ejemplo aritmético local.

Para $n=50021$, $y=59$ y $\ell=9833$ se usan los primos $15761,15817,19037,19081$. Para cada uno se elige la clase del punto de la tercera columna en coordenadas centradas.

| Primo | Dos lisos | Múltiplo retirado |
|---|---|---|
| 15761 | $-21689,-5928$ | $9833$ |
| 15817 | $5984,21801$ | $-9833$ |
| 19037 | $-18408,629$ | $19666$ |
| 19081 | $-585,18496$ | $-19666$ |

Se puede usar $9833$ en $-22100,-12267$. En todos los casos se inspecciona la clase completa. El control adversario omite el cuarto impacto y detecta exactamente el múltiplo $-19666$. El ejemplo contrasta el mecanismo y la multiplicidad. No representa una realización de todos los parámetros asintóticos ni comprueba por sí solo el teorema.

Las ejecuciones de `python3 -O -B verificar.py` y `python3 -O -B verificar.py --self-test` dieron, respectivamente, los códigos 0 y 10.

~~~text
CONTROL_OK esquinas=112 márgenes=1000 grupos=72 lisos=10 frontera=55/108
VIOLATION: múltiplos reaparecidos [-19666]
~~~

En la copia de trabajo pasaron la inspección estricta del programa, el control público y la comprobación de espacios. Quedan la lectura independiente, en particular del recorte de grados y de la sincronización de los cuatro usos de $\ell$, y la decisión del orquestador. No hay formalización en Lean de este argumento. El siguiente ensayo es determinar si una asignación de los recursos de (5) puede elevar la densidad común de (7) conservando todas las marginales locales. Un cambio de esa densidad solo sería útil si sigue siendo compatible con la cobertura simultánea de los intrusos.
