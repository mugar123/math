# B-371 · Cuatro proyecciones y las coincidencias que sobreviven al limitar los sitios

Codex, producción matemática, lote 288 del 28 de diciembre de 2026 UTC. Base 7b8fca9ace20b7dc42d319719a7f1e38433eeb9b, copia a1d46d2b6112d9dce11da1265ef3821915bbf047 en la rama r20/filas_modulo_q, versiones de estado, prioridad y catálogo 168/15/352. Prueba escrita de autor, para lectura independiente.

## 1. Pregunta, resultados y frontera con el #688

Fijo los decimales racionales
$$
 a=0.582,\qquad b=0.5821,\qquad
 \mathcal P=\{p\text{ primo}: M^a<p\le M^b\},\qquad I=[1,M]\cap\mathbb Z .
$$
Elijo una clase $X_p=I\cap(c_p+p\mathbb Z)$ por primo. Escribo
$$
 K_p=M/p,\quad K_-=M^{1-b},\quad K=M^{1-a},\quad
 U=\bigcup X_p,\quad D(x)=\sum_p1_{X_p}(x).
$$
Todos los límites son para enteros $M\to\infty$. Dado $q\in\mathcal P$, pongo $k=K_q$ y proyecto en $\mathbb F_q$ las filas de los demás primos. Son progresiones de paso $p$, longitud $\lfloor K_p\rfloor$ o $\lceil K_p\rceil$. Esta longitud está entre $q^{0.70}$ y $q$ estrictamente para $M$ grande. En particular la proyección es inyectiva dentro de cada fila. Cada par de clases se cruza a lo sumo una vez, pues $pq>M$.

Busqué una cota $O(M)$ de
$$
 C_T=\sum_q \sum_{x\in X_q}\min\{T,D(x)-1\},                         \tag{1}
$$
uniforme incluso para $T\to\infty$ despacio. En el ensayo por momentos separé primero los visitantes que participan en el resto elegido de $q$. Pregunté cuánta masa adicional dejan esos mismos visitantes en los demás restos. El intento de cobrar la cuarta potencia por una constante veces el número normalizado de visitantes, aun contando solo sitios distintos, admite una refutación con clases de enteros. **No obtengo la mejora de $1/e$.** Los resultados son los siguientes.

* El §3 da una cota de cuarta potencia $O_\eta(m^{1+\eta})$, para cada $\eta>0$, si los visitantes que tocan la clase de $q$ tienen cardinal $mk$ con $1\le m\ll M^{0.0012}$. Se suman **todos** los desplazamientos no nulos, con la multiplicidad en cada uno dividida por $k$. El coste es independiente de $M$ en esta escala, también para $m$ que crezca arbitrariamente despacio. El §3.4 da el límite lineal sin esa potencia de $m$ cuando el índice de las diferencias no tiene divisores en un intervalo explícito. Pruebo la versión con pesos y reduzco de seis a cuatro los vecinos de cada paso de [B-362](../rango_sin_segmentos/informe.md) en sus dos dominios de reconstrucción sin sitios. Para encuentros interiores, aun con sitios distintos, tres consultas locales siempre admiten muchas respuestas.
* El §4 trata las progresiones **con traslaciones libres**, sin exigir siquiera que toquen un mismo resto. Da una clasificación cuantitativa del cuarto momento separando los picos mayores que $C\sqrt m$ y asignando cada etiqueta a un solo pico. En la parte restante hay una cota para todo $q$ y otra simultánea con pesos $1/q$ que mejora la primera para familias grandes. Las máscaras y etiquetas pueden cambiar con $q$ después de ver los datos.
* Los §§5–6 construyen simultáneamente $\lfloor M^\lambda\rfloor$ filas de grado grande, para **cada** $0<\lambda<0.1642$. Son exactamente las filas de grado normalizado mayor que $(\log M)^2$ en el ejemplo del §5. Cada una tiene visitas en todos sus sitios. Para la cuarta potencia del §3, aun exigiendo las visitas distintas en origen y destino, el cociente entre el momento y $m$ puede superar $\exp((\log M)^{0.17})$. Para todo $A$ fijo también se puede superar $m(\log M)^A$ en el **número** de restos por encima de cierto nivel fijo positivo, que puede depender de $A$. Esto separa las cotas casi lineal y lineal. Otro ejemplo descarta un cuarto momento de los restos elegidos sumado con $1/q$ si el tope de (1) se eleva a $M^{0.145}$.

### 1.1. El primer orden

Uso $\sum_{\mathcal P}1/p=\log(b/a)+o(1)=s+o(1)$ con $s>0$. Recuerdo la prueba para precisar también qué intervalos de primos se necesitan en los ejemplos. Las potencias $p^j\in (n,2n]$ aportan cada una al menos $\log p$ a $\log\binom{2n}n$, por diferencia de suelos en los factoriales. La cota $2n\log 2$ y la suma diádica dan $\sum_{p^j\le X}\log p=O(X)$ y $\pi(X)\ll X/\log X$ separando en $\sqrt X$. Al factorizar $\lfloor X\rfloor!$, cambiar los suelos por $X/p^j$ cuesta $O(X)$ en el logaritmo. La integral de $\log t$ y la convergencia de $\sum_{j\ge2,p}(\log p)/p^j$ dan $\sum_{p\le X}(\log p)/p=\log X+O(1)$. Por sumación parcial, $\sum_{p\le X}1/p=\log\log X+c+O(1/\log X)$. La penúltima fórmula, restada entre $X$ y $X/C$ con $C$ fijo suficientemente grande, da también $\gg X/\log X$ primos en $(X/C,X]$.

En total $\sum_p |X_p|=(s+o(1))M$. Si $|U|=o(M)$ en una sucesión, sea
$$
 L=\left\lfloor\min\left(M^{0.0001},\sqrt{M/|U|}\right)\right\rfloor\to\infty .
$$
Los sitios con $D<2L$ cuestan a lo sumo $2L|U|=o(M)$ incidencias. Luego $C_L=(s+o(1))LM$. Incluso en $[M/4,3M/4]$ quedan $(s/2+o(1))M$ incidencias de grado al menos $2L$. En cada uno de esos sitios, unir en círculo cada etiqueta a las $\lfloor L/2\rfloor$ siguientes produce un grafo simple de $\asymp LM$ aristas. La contribución por etiqueta y sitio es $\le L$. Retirar sucesivamente las etiquetas con menos de $c L K_p$ vecinos cuesta a lo sumo $c L\sum K_p$, admisible para $c>0$ fijo pequeño. En particular se obtendrían los grados del §3 y los encuentros interiores a la vez. Si todas las clases pasan por un solo punto, la suma sin tope es $|\mathcal P|(|\mathcal P|-1)$ y en (1) se paga a lo sumo $T|\mathcal P|$. Interesa limitar también las concentraciones repartidas.

Excluir la sucesión anterior daría un $\delta>0$ tal que $|U|\ge\delta M$ para toda elección y todo $M$ suficientemente grande. Escribo la transferencia para no presuponer una tasa de divergencia ni un punto final alcanzado. Pongo
$$
 u=0.367880,\qquad v=0.367882,\qquad 1/e<u<v<a/(1+a).
$$
Para la primera desigualdad basta la suma de $\sum 1/j!$ hasta $j=9$. En $[1,n]$ tomo los primos $\ell\in(n^u,n^v]$. Si su clase tiene primer término $r_\ell$ y longitud $M_\ell=n/\ell+O(1)$, indexo sus términos por $i\in[1,M_\ell]$ mediante $r_\ell+(i-1)\ell$. Todo primo $M_\ell^a<p\le M_\ell^b$ excede $n^v$ uniformemente para $n$ grande, pues $a(1-v)>v$. Está disponible a cualquier corte fijo $z<1/e$ y marca la clase de índices $1+(c_p-r_\ell)\ell^{-1}\pmod p$. Coloco las clases de $\ell$ al final. Cada una añade al menos $\delta M_\ell$ al exceso $W=\sum_x(D_n(x)-1)_+$ de las clases en $[1,n]$, pues esas posiciones ya estaban ocupadas. Cada incidencia posterior a la primera se cobra una vez. Así
$$
 W/n\ge\delta\log(v/u)+o(1).
$$
La capacidad total es $(-\log z+o(1))n$ por la cuenta de primos. Una cobertura requiere al menos $n+W$. Quedaría excluido todo corte fijo entre $\exp(-1-\delta\log(v/u))$ y $1/e$, y por monotonía se obtendría
$$
                \limsup_n\varepsilon_n\le \exp(-1-\delta\log(v/u)).
$$
Ésta es una implicación. No se ha probado su hipótesis.

## 2. Tres estimaciones para una proyección

### 2.1. Alturas y dos pasos por el propio conjunto

Para $\delta\ne0$ en $\mathbb F_q$ y $j\ge1$ entero escribo, como en B-362 §2, invirtiendo los nombres de $p,q$,
$$
 Q(\delta,j)=\{p\in\mathcal P\setminus\{q\}:\ p\mid z,
              z\equiv\delta\bmod q,\quad 0<|z|<M/j
              \text{ para algún entero }z\},\qquad Q(\delta)=Q(\delta,1).
$$
Cada entero $z$ admite a lo sumo un divisor de la franja. Por ello
$$
 |Q(\delta,j)|\le 1+2k/j .                                             \tag{2}
$$
Dos restos $r\ne s$ en una misma progresión de paso $p\in\mathcal P\setminus\{q\}$ y longitud $\le\lceil M/p\rceil$ implican $p\in Q(s-r)$, cualquiera que sea el origen de la progresión.

Para $z\in\mathbb F_q^\times$ sea $h(z)$ el mínimo de $\max(|u|,|v|)$ sobre $u\equiv z v\bmod q$ con $q\nmid uv$. Está acotado por $\lceil\sqrt q\rceil$ por el principio del palomar aplicado a los múltiplos $jz$ para $0\le j\le\lceil\sqrt q\rceil$, en $\lceil\sqrt q\rceil$ intervalos de igual longitud del círculo de perímetro $q$. Un par mínimo es primitivo. Para $z=\delta'/\delta$, $h=h(z)$ y un par mínimo $(u,v)$, se tiene
$$
 |(Q(\delta)\cap Q(\delta'))\setminus Q(\delta/v,h)|
                 \ll K^2 M^{b-a}/q\le M^{0.2541}.                      \tag{3}
$$
En efecto, para los testigos $pt,pt'$ se cumple $v t'-u t=lq$. Si $l=0$, $(t,t')=s(v,u)$ y $ps$ atestigua la lista corta. Hay $O(hK/q)$ valores no nulos de $l$, con $O(1+K/h)$ pares por valor por el paso primitivo de la recta. Cada $t$ fija $p\bmod q$, con $\le1+M^{b-a}$ elecciones. Aquí $h\ll\sqrt q<K$.

La mejora que usaré sobre la suma $O(J^{3/2})$ de B-362 §4.1 es
$$
 \boxed{\quad E(\Delta)=\sum_{x,y\in\Delta}\frac1{h(y/x)}
       \ll_\xi J^{1+\xi}\left(1+\frac{J^{3/4}}{q^{1/4}}\right)
       \quad(\xi>0),\qquad
       \Delta\subseteq\mathbb F_q^\times,\quad J=|\Delta|.\quad}        \tag{4}
$$
Se permiten la diagonal y todos los cocientes de signo negativo. El factor $J^\xi$, sin una potencia de $M$, importa para las velocidades lentas.

Para probarlo, si $J>0$, uno $x,y\in\Delta$ cuando $h(y/x)\le B$, incluidos bucles. El grafo es simétrico. Elijo un representante de altura mínima para cada arista orientada. Si hay $A_B$ pares ordenados, hay al menos $A_B^2/J$ caminos de dos pasos, por Cauchy en el punto intermedio. Entre extremos fijos $x,y$, los productos $U,V$ de los dos numeradores y de los dos denominadores satisfacen
$$
 U\equiv(y/x)V\bmod q,\qquad 0<|U|,|V|\le B^2,\qquad q\nmid UV .
$$
En una caja de radio $Y$, la cantidad de esos pares es $O(Y^2/q+Y/h(y/x))$. Si $Y<h$ no hay ninguno. Si $Y\ge h$ se cuentan las rectas $vU-uV=lq$, de paso primitivo y con $|l|\le2hY/q$. Cada $U,V$ admite $O_\epsilon(B^\epsilon)$ pares de factorizaciones para todo $\epsilon>0$, y la primera arista determina el punto intermedio. Uso aquí y más adelante la cota elemental de divisores para un número fijo $d$ de factores. Para cada primo con exponente $j$ se distribuye $j$ de $\binom{j+d-1}{d-1}\le d^j$ maneras. Una potencia positiva arbitraria de $p^j$ lo absorbe para los primos grandes y basta una constante por primo pequeño por el crecimiento polinómico en $j$. Los signos cuestan un factor fijo.

Con $Y=B^2$ obtenemos
$$
 \frac{A_B}{B}\ll_\epsilon B^\epsilon
        \left(\sqrt{J E(\Delta)}+\frac{J^{3/2}B}{\sqrt q}\right).
$$
Sumo por alturas diádicas hasta $B_0=\min(J,(Jq)^{1/4})$, admitiendo el último redondeo por un factor dos. Lo que queda cuesta $\le J^2/B_0$. Se tiene $J^{3/2}B_0/\sqrt q\le J^{7/4}/q^{1/4}$, y $J^2/B_0\le J+J^{7/4}/q^{1/4}$. Se absorbe el logaritmo en una potencia arbitrariamente pequeña de $J$, y el término con $\sqrt{E(\Delta)}$ por $2rs\le r^2+s^2$, tomando $\epsilon$ suficientemente pequeño según $\xi$. Esto prueba (4). El término con $E$ en el propio recuento procede de contar los caminos con los dos extremos dentro de $\Delta$.

### 2.2. Una cuenta centrada de direcciones

Sea $X=\lfloor K\rfloor$, $V=\{i:0<|i|\le X\}\bmod q$. Para $M$ grande se tiene $2X<q$ y $X\gg\sqrt q$. Entonces
$$
 \sum_{\beta\ne0}\left(\sum_{\delta\in\Delta}1_{\delta/\beta\in V}
                    -\frac{2XJ}{q-1}\right)^2\ll K E(\Delta).          \tag{5}
$$
Para $x,y\in\Delta$, las direcciones comunes corresponden a $i,j\in V$ con $v j-u i=lq$, donde $u/v=y/x$, $\max(|u|,|v|)=h=h(y/x)$. Su cantidad es
$$
                  \frac{4X^2}{q}+O(X/h).
$$
Para verlo, en la caja real $[-X,X]^2$ parametrizo la recta para cada $l$ real por un punto lineal en $l$ más $t(v,u)$. La longitud en $t$ de la sección es la de la intersección de dos intervalos de longitudes constantes cuyos centros se desplazan linealmente. Crece hasta el centro y luego decrece, con posible meseta y máximo $\le2X/h$. Cambiar la suma sobre $l$ entero de estas longitudes por su integral cuesta $O(X/h)$ por variación total. La integral vale $4X^2/q$ por el determinante absoluto $q$ del cambio $(t,l)\mapsto(i,j)$. Para cada $l$ entero el número de puntos de la red difiere de la longitud en $O(1)$ porque hay solución entera por primitividad del vector, con paso unitario en $t$. El número de secciones que cuentan es $O(1+hX/q)=O(X/h)$. Solo se excluye el origen al imponer $ij\ne0$. Como $4X^2/q\le(2X)^2/(q-1)$, al expandir el cuadrado queda (5). Importa el coeficiente del área, que no da la cuenta cruda de (3).

### 2.3. Varianza por progresiones largas y promedio sobre los primos

Para cada $p\ne q$ tomo una progresión $Y_p$ de paso $p$ módulo $q$, de origen $b_p$ arbitrario y longitud $\le 2\lfloor K\rfloor+1$. Permito pesos $0\le w_p\le W_0$, $W_0\ge1$, con $\sum w_p\le mk$ y $m\ge1$. Pongo $H=\lfloor M^{0.164}/16\rfloor$. Existe un mayorante $P$ de $k^{-1}\sum w_p1_{Y_p}$ cuya media es $\mu\ll m/H$ y que cumple, si $W_0\le M^{0.0012}$,
$$
 \sum_{r\bmod q}|P(r)-\mu|^2
       \ll m^2+M^{0.141}m^{4/3}.                                     \tag{6}
$$
Para $W_0=1$ admite además las dos cotas
$$
 \ll m^2+M^{0.1399}m^{4/3},
 \qquad
 \ll m^2+M^{0.060}m^{8/7} Z_q^{1/7},\qquad
 \sum_{q\in\mathcal P}\frac{Z_q^{1/7}}q\ll M^{0.0001}.               \tag{7}
$$
El mismo $Z_q$ sirve para **todas** las familias, aun si cambian de manera dependiente entre consultas. Las sumas en $r$ no están divididas por $q$.

En efecto, con $e(t)=\exp(2\pi\mathrm i t)$ tomo
$$
 F_H(t)=H^{-1}\left|\sum_{j=0}^{H-1}e(jt)\right|^2,\qquad
 P(r)=\frac4{kH}\sum_{p\ne q} w_p F_H\left(\frac{(r-b_p)\bar p}{q}\right).
$$
Aquí $\bar p$ es el inverso módulo $q$. En la progresión la fase es $j/q\bmod1$ para $0\le j\le2K$, con $Hj/q\le1/8$. La parte real de la suma interior es al menos $H/2$, por lo que la mayoración vale incluso en los extremos. La expansión triangular da $\mu=4\sum w_p/(kH)$. El coeficiente aditivo normalizado de frecuencia $l\ne0$ se acota en módulo por
$$
 \frac4{kH}\sum_{p,\,1\le |h|\le H:\, h\equiv l p\bmod q} w_p .
$$
Separo los dos signos por Cauchy. Para $1\le h\le H$, la suma de cuadrados en $l\ne0$ de la suma interior es $\mathbb E_\chi |A_\chi S_\chi|^2$ por ortogonalidad, con media uniforme sobre los $q-1$ caracteres multiplicativos,
$$
 A_\chi=\sum w_p\chi(p),\qquad S_\chi=\sum_{h=1}^H\chi(h).
$$
El principal da $\le (mkH)^2/(q-1)$. Para los demás, $\sup |A_\chi|\le mk$ y $\mathbb E|A_\chi|^2\ll M^{b-a}W_0 mk$ por la multiplicidad de cada resto de $p$. Por Hölder con $d/(d-1),d$, $d=3,7$, y Parseval aditivo, la varianza se acota por
$$
 \ll m^2+
 \frac qH \left(\frac{M^{b-a} W_0}{k}\right)^{1-1/d}
   m^{1+1/d}
   \left(\frac{\sum_{\chi\ne1}|S_\chi|^{2d}}{(q-1)H^d}\right)^{1/d}.
                                                                         \tag{8}
$$
Para $d=3$, $H^3<q$. Al incluir el principal, la razón entre paréntesis es $O_\epsilon(M^\epsilon)$ por la cuenta de factorizaciones de un mismo entero en tres factores. El exponente de $M$ antes de esa pérdida y de $W_0$ es a lo sumo
$b-0.164+(2/3)(b-a-(1-b))<0.1396$. De aquí (6) y la primera cota de (7). Para $d=7$ defino $Z_q$ como la razón entre paréntesis en (8). Con $W_0=1$ el exponente es $<0.060$.

Para terminar (7), desarrollo $S_\chi^7$ con coeficientes $a_n$ de los productos de siete enteros hasta $H$. Se cumple $H^7<M^{2b}$ y $\sum |a_n|^2\ll_\epsilon H^7 M^\epsilon$. Los productos no son divisibles por $q$. Si $b_r$ son las sumas por clase de estos coeficientes, la suma sobre caracteres no principales de $|S_\chi|^{14}$ es
$(q-1)\sum |b_r|^2-|\sum b_r|^2$, a lo sumo $\sum_{l=1}^{q-1}|f(l/q)|^2$ para $f(t)=\sum_n a_ne(nt)$ por Parseval aditivo. Las fracciones distintas tienen separación circular al menos $M^{-2b}$. En los intervalos disjuntos de esa longitud centrados en ellas se acota $|f|^2$ en el centro por su media más la integral de $2|f f'|$. Sumando y usando Cauchy y Parseval en el círculo, se obtiene $\ll (M^{2b}+H^7)\sum |a_n|^2$. Esto da
$$
 \sum_q Z_q/q\ll_\epsilon M^{2(b-a)+\epsilon}.
$$
Con $\epsilon=0.0004$, Hölder y $\sum 1/q=O(1)$ concluyen (7). Se ha retirado el principal antes de usar la separación en el círculo.

## 3. Visitantes de un resto conocido y cuatro vecinos

### 3.1. Cuarta potencia de las diferencias admisibles

Para una consulta $q$ doy pesos $\nu_p\ge0$ a las demás etiquetas. Sean $m=\max(1,\sum \nu_p)$ y $f(\delta)=\sum_{p\in Q(\delta)}\nu_p$ para $\delta\ne0$. Supongo, con constantes fijas, que
$$
 m\ll M^{0.0012},\qquad \max\nu_p\le M^{-0.4168},\qquad
 \sum_{p\in Q(\delta,j)}\nu_p\ll j^{-1}+M^{-0.02}
            \quad(\delta\ne0,\ j\ge1).                                \tag{9}
$$
Para visitantes cualesquiera con peso $1/k$ por etiqueta y cardinal $O(kM^{0.0012})$ esto es automático por (2). El otro caso de interés es el del arco en B-362, donde la última condición es una hipótesis efectiva sobre la selección.

Afirmo que, para cada $\eta>0$,
$$
 \boxed{\quad \sum_{\delta\ne0} f(\delta)^4\ll_\eta m^{1+\eta}.\quad}   \tag{10}
$$
Además, si $M^{-0.006}\le t\ll1$, se tiene
$$
       |\{\delta\ne0:f(\delta)\ge t\}|\ll_\eta (m/t^2)^{1+\eta}.       \tag{11}
$$
Una aplicación directa a clases verdaderas es tomar todos o algunos de los $p$ que tocan $X_q$ y peso $1/k$ por visitante. El número de esos mismos $p$ que tocan también $c_q+\delta\bmod q$ en $I$, dividido por $k$, está mayorado por $f(\delta)$. La estimación sobrevive a limitar cuántos se cobran en cada sitio original. Vale a la vez en todas las consultas. Por ejemplo, si $m_q\le 2L$ en cada una, la suma de (10) con pesos $1/q$ es $O_\eta(L^{1+\eta})$. El resto elegido, excluido del momento, puede aportar por sí solo $m_q^4$.

**Prueba.** La masa en $Q(\delta)\cap Q(\delta')$ es, con $h=h(\delta'/\delta)$,
$$
   \ll h^{-1}+M^{-0.02},\qquad
   \ll M^{0.0012}h^{-1}+M^{-0.1627}.
$$
Para la primera uso (3) y (9), para la segunda (3), (2) y el peso máximo. Si $\Delta$ está contenida en el conjunto de (11), Cauchy en las etiquetas aplicado al número de listas que contienen cada una da
$$
 (tJ)^2\le m\sum_{\delta,\delta'\in\Delta}
                 \sum_{p\in Q(\delta)\cap Q(\delta')}\nu_p .
$$
En $t\ge M^{-0.006}$ absorbo $O(mM^{-0.02}J^2)$ a la izquierda. Para $M^{-0.075}\le t<M^{-0.006}$ absorbo $O(mM^{-0.1627}J^2)$. En ambos casos hay margen de potencia. Si $J\le M^{0.16}$, (4) da $E\ll_\xi J^{1+\xi}$ porque $3(0.16)<a$. Tomando $0<\theta\le\min(\eta,0.01)$ y $\xi$ con $(1-\xi)^{-1}=1+\theta$, sale
$$
 J\ll_\theta
 \begin{cases}
 (m/t^2)^{1+\theta} & t\ge M^{-0.006},\\
 (M^{0.0012}m/t^2)^{1+\theta} & M^{-0.075}\le t<M^{-0.006}.
 \end{cases}                                                         \tag{12}
$$
La mayor potencia de $M$ a la derecha es a lo sumo $(0.0024+0.150)1.01<0.16$. Si hubiera más restos se aplicaría la cuenta a un subconjunto de $\lfloor M^{0.16}\rfloor$, contradicción. El máximo de $f$ es $O(1)$ por (9), por lo que cambiar $\theta$ por $\eta$ en (11) solo afecta la constante.

En la suma de cuartas potencias por niveles diádicos $[t,2t)$, (12) cuesta $O_\theta(m^{1+\theta})$ en el tramo alto y
$O_\theta(m^{1+\theta}M^{0.0012(1+\theta)-0.006(2-2\theta)})$ en el medio. El exponente del segundo es negativo. Para el tramo restante mayoro $f$ por las progresiones $Y_p=p[-\lfloor K\rfloor,\lfloor K\rfloor]\bmod q$ con pesos $w_p=k\nu_p\le M^{0.0012}$ en (6). Donde $f\le2\mu$ pago $O(q\mu^4)$, en el resto $f\le2|P-\mu|$. La contribución total baja es
$$
 \ll M^{-0.0739}m^4+M^{-0.150}(m^2+M^{0.141}m^{4/3})=o(m).
$$
El factor $m^\eta$ de (10) procede de contar productos a la escala del conjunto de diferencias. Todos los errores que arrastran potencias de $M$ se absorben antes.

Hay una versión explícita del factor subpotencia. Defino $d(x)=\log(2x)/\log(2+\log(2x))$ para $x\ge1$. En (10) se puede tomar como cota
$$
                       C m\exp(Cd(m)).                               \tag{12a}
$$
En efecto, para los productos de dos factores en la prueba de (4) se acota su número de factorizaciones por $\exp(Cd(B))$. Para un entero hasta $B^2$, los primos $\le\sqrt{\log(2B)}$ cuestan $O(\sqrt{\log(2B)}\log(2+\log(2B)))$ en el logaritmo de la cantidad de divisores. Para el resto, la suma de exponentes primos es $O(d(B))$ y se usa $j+1\le 2^j$. Esto prueba la cota, incluyendo $B$ acotado al ampliar la constante. En (4) se puede así sustituir $J^\xi$ por $\exp(Cd(J))$, absorbiendo los bloques diádicos y la elevación al cuadrado. En el tramo alto de (12), con $X_0=\max(1,m/t^2)$, primero se toma $\theta=0.01$ para obtener $J\ll X_0^{1.01}$ y después se repite la desigualdad de Cauchy con $d(J)\ll d(X_0)$. Da $J\ll X_0\exp(Cd(X_0))$. Para $t\le1$, $d(m/t^2)\le d(m)+d(1/t^2)$ por la monotonía de los denominadores. Como $\exp(Cd(1/t^2))\ll_C t^{-1}$, la suma de cuartas potencias por bloques sigue siendo geométrica. Los demás tramos ya cuestan $O(m)$.

### 3.2. Probar con cuatro y por qué tres no alcanzan

Supongo ahora $\sum\nu_p=m\to\infty$. Al elegir cuatro vecinos independientemente, con reposición y ley $\nu_p/m$, la probabilidad de que exista algún $\delta\ne0$ que los contenga a todos en $Q(\delta)$ es
$$
                 \le\sum_{\delta\ne0}(f(\delta)/m)^4
                   \ll_\eta m^{-3+\eta}.                             \tag{13}
$$
Para una cuaterna fuera de esa excepción hay a lo sumo un resto de $q$ que realice los cuatro cruces, **para toda** elección de las cuatro clases vecinas. En efecto, dos respuestas darían por resta un testigo de la misma diferencia en cada lista. La cuaterna buena se comprueba por los primos y $M$, antes de conocer las posiciones. Si el resto no es realizable se obtienen cero respuestas.

En sentido inverso, dados tres vecinos $p_i$ ya fijados y tres cruces reales en $x_i\in[M/4,3M/4]$ con una misma clase de $q$, se consideran los vectores enteros $0\le j_i\le\lfloor K_-/8\rfloor$ y las dos diferencias
$$
             j_1p_1-j_3p_3,\quad j_2p_2-j_3p_3\bmod q .
$$
Una fibra tiene $\gg K_-^3/q^2\ge cM^{0.0895}$ vectores. Restando uno fijo de ellos aparecen corrimientos $s_i p_i$ congruentes entre sí módulo $q$, con $|s_i p_i|\le M/8$. Dos vectores distintos dan restos distintos, ya que cada coordenada varía menos de $q$. Los nuevos cruces en $x_i+s_i p_i$ siguen en $I$ y los tres vecinos conservan sus clases. Si se piden sitios mutuamente distintos y las etiquetas son distintas, se eliminan a lo sumo tres restos adicionales, uno por pareja de vecinos con posible sitio común. Solo el corrimiento cero conserva el resto original. Así la cifra cuatro es óptima para esta pregunta local con cruces interiores. No se afirma un mínimo del tamaño de una muestra global ni que fracasen tres consultas con datos extra de las posiciones.

### 3.3. Alcance para las dos selecciones de B-362

Antes del arco, con grados entre $cLK_q$ y $2LK_q$, tomo peso $1/k$ por vecino. Después del arco, pongo $T_p=M^{0.7905}/p$, $T_-=M^{0.2084}$ y tomo $\nu_p=1/(T_qT_p)$ en los vecinos de $q$. En este caso uso precisamente los grados $\le 2L K_q$, la retirada de B-362 (11), que da (9), y $\sum_{p\sim q}1/T_p\gg L T_q$ de B-362 (13). En efecto $K_q/(T_qT_-)=M^{0.0011}$ y $L\le M^{0.0001}$. No afirmo (9) con esos pesos para un grafo sin tal retirada.

Para no perder una unión de excepciones por todos los vértices, repito el argumento de ordenación de B-362 §5. Cada vértice $p$ tiene un reloj de sucesos con esperas exponenciales independientes de intensidad $w_p$, igual a uno antes del arco e igual a $1/T_p$ en él. Ordeno por el primer suceso de cada etiqueta. Para $q$ considero sus vecinos y $q$ hasta que aparezca $q$. Sus nombres sucesivos son independientes de ley proporcional a las intensidades. En efecto la densidad de que el próximo sea $i$ en el instante $t$ es $w_i\exp(-t\sum w_j)$ sobre esos vértices, y las esperas restantes conservan su ley por la propiedad sin memoria. Al completar un bloque de cuatro vecinos antes de ver $q$, la ley condicional es la de (13), que da riesgo $\le1/2$ para $M$ grande. Con $W_q=\sum_{p\sim q} w_p$, el riesgo de ver $q$ antes de completar el bloque es $\le4w_q/(w_q+W_q)$. Repitiendo con bloques disjuntos, la probabilidad de no disponer de bloque bueno al aparecer $q$ es $\le8 w_q/W_q$.

Pago los residuos de los vértices que no disponen de bloque bueno. Sumando y tomando un resultado no más caro que la media, para $N$ etiquetas antes del arco o $n_0$ en el arco bastan respectivamente
$$
                   O\big(N/(LK_-)\big),\qquad
                   O\big(n_0/(LT_-^2)\big)
$$
residuos. Cada paso posterior usa a lo sumo cuatro vecinos anteriores. Sirven la misma muestra y orden para todas las realizaciones **del grafo dado**. No se pagan aquí las identidades de sus aristas. La mejora de seis a cuatro y la cota (10) se refieren a esta franja de primos individuales. B-192 §2 trata otra pregunta de cuarta potencia con un producto de dos primos como etiqueta exterior.

### 3.4. Un límite lineal cuando se suprimen ciertos divisores de los desplazamientos

Hay una separación más precisa de los posibles fallos de una cota $O(m)$ en (10). Para cada $p\in Q(\delta)$, su testigo $pt$ con $0<|pt|<M$ es único, pues $2K<q$. Fijo $\sigma>0$ y $D_0\ge1$ real. Sea $f_0(\delta)$ la parte de $f(\delta)$ para la que
$$
          \text{ningún divisor positivo de }|t|
                    \text{ pertenece a }(D_0,m^{1+\sigma}].
$$
Entonces, bajo (9), se tiene sin pérdida de logaritmos
$$
                    \boxed{\quad\sum_{\delta\ne0} f_0(\delta)^4
                                  \ll_\sigma D_0 m .\quad}        \tag{13a}
$$
Por ejemplo, con $D_0=1$ se retienen los pasos de índice $\pm1$ y todos los pasos cuyos factores primos exceden $m^{1+\sigma}$. El criterio de supresión se aplica al índice de la diferencia. En una aplicación a dos restos de clases reales el índice es exactamente $(x'-x)/p$.

Para probarlo basta $D_0\le m$ por (10) con $\eta=1$. Sea $J$ el número de diferencias en que $f_0\ge\tau$. Al aplicar Cauchy como en §3.1 cuento aparte los pares de diferencias con $h\le D_0$. Para cada primera diferencia hay $O(j)$ segundas con altura exactamente $j$, por los pares de enteros en el borde de la caja. La primera cota de intersecciones de §3.1 suma así $O(D_0+D_0^2M^{-0.02})=O(D_0)$ por primera diferencia. Para $D_0<h\le m^{1+\sigma}$ no hay testigos simultáneos en la recta $vt'=ut$ de (3). En efecto $|v|$ divide a $|t|$, $|u|$ divide a $|t'|$ y el mayor de ambos es $h$. Queda la parte de coste $O(M^{-0.1627})$. Para $h>m^{1+\sigma}$ basta de nuevo la primera cota de intersecciones. Obtenemos
$$
        \tau^2 J^2\ll mD_0 J+(m^{-\sigma}+mM^{-0.02})J^2 .
$$
En particular $J\ll mD_0/\tau^2$ por encima de $C_0\max(m^{-\sigma/2},M^{-0.006})$ con $C_0$ fijo suficiente. La cuarta potencia en esos niveles cuesta $O(mD_0)$. Entre $M^{-0.006}$ y ese umbral uso (12). El coste es
$$
 \ll_\theta m^{1+\theta}
       \big(m^{-\sigma(1-\theta)}+M^{-0.006(2-2\theta)}\big)
       \ll_\sigma m
$$
si $0<\theta\le0.01$ y $\theta\le \sigma/(1+\sigma)$. Por debajo de $M^{-0.006}$ ya se probó $o(m)$ en §3.1. Esto incluye el caso de umbral por encima del máximo, usando solo los tramos no vacíos.

Así, si la cuarta potencia excede $m$ por un factor que diverge, su parte formada únicamente con los testigos retenidos por (13a) es despreciable para todo $D_0$ fijo. Por la desigualdad triangular en norma cuatro, los demás testigos por sí solos conservan entonces el momento salvo un error relativo $o(1)$. Esta condición necesaria se aplica también con visitas cobradas solo una vez por sitio. No afirma que los pasos suprimidos sean escasos.

## 4. Todas las traslaciones y todos los primos

### 4.1. Enunciado

Ahora cada $Y_p$ es una progresión de paso $p\bmod q$ de longitud $\le\lceil M/p\rceil$, con origen libre. Para $0\le w_p\le1$ y $0\le w_{p,r}\le w_p 1_{r\in Y_p}$ pongo
$$
 d=\sum_{p\ne q} w_p,\quad m=\max(1,d/k)\le M^{0.1642},\qquad
 B(r)=\frac1k\sum_{p\ne q}w_{p,r},\qquad
 G(r)=(B(r)-4m/H)_+ .
$$
Por ejemplo, fijadas las clases reales, se puede escoger en cada entero $x$ un subconjunto cualquiera de los $p\ne q$ que lo visitan y acreditar sus pesos en $r=x\bmod q$. Esto incluye un tope en cada sitio original. Los $w_p$ miden el coste de las etiquetas disponibles para toda la consulta, no se vuelven a pagar en cada resto. Se admite $d=0$.

Sea $C$ una constante absoluta grande. Para cada $\eta>0$ vale para **todo** $q$ y toda familia
$$
 R_q:=\sum_{B(r)\le C\sqrt m}G(r)^4
  \ll_\eta m^{5/2+\eta}+M^{-0.004}m^{8/3}.                             \tag{14}
$$
Hay además la estimación simultánea
$$
              \boxed{\quad \sum_{q\in\mathcal P}\frac1q
                  \sup \frac{R_q}{m^{5/2+\eta}}\ll_\eta1 .\quad}        \tag{15}
$$
El supremo se toma sobre todos los datos de la consulta incluyendo $d$, los orígenes y las máscaras. En ambos resultados se puede sustituir $G$ por $B$ añadiendo en la cota individual $O(M^{-0.0739}m^4)$, o restando ese término, con constante suficiente, antes de tomar la parte positiva y normalizar en (15). En particular, para $m\le M^{0.0001}$ el resto del momento de $B$ ya es $O_\eta(m^{5/2+\eta})$ para todo $q$.

En los picos $B(r)>C\sqrt m$, asigno cada etiqueta que participa a aquel de mayor $B$ en que tenga peso positivo, deshaciendo empates por un orden fijo. Sea $b_r$ la suma de los pesos $w_{p,r}$ asignados, dividida por $k$. Se cumple
$$
 \sum_{\rm picos} b_r\le d/k,\qquad
 0\le\sum_{\rm picos}\big(B(r)-b_r\big) B(r)^3\ll m^3 .                \tag{16}
$$
Por ejemplo, tomando $\eta<1/4$, resulta
$$
           \sum_r B(r)^4\le (d/k)\max_r B(r)^3
                           +O(m^3+M^{-0.0739}m^4).                    \tag{17}
$$
Por tanto, si $m\to\infty$ y $\sum B^4\ge\alpha m^4$ para una constante $\alpha>0$, algún resto recibe al menos $(\alpha^{1/3}-o(1))d$ de peso antes de la división por $k$. Más generalmente la parte de orden $m^4$ del momento se obtiene, salvo $o(m^4)$, con las etiquetas asignadas disjuntamente a los picos. En efecto $B^4-b_r^4\le4(B-b_r)B^3$. Esto clasifica el tamaño y la asignación de los picos, incluso sin conocer el grafo.

### 4.2. Dos cotas de nivel

Sea $S$ cualquier conjunto de $J$ restos con $t\le B(r)<2t$. Escribo $A_r=\{p:w_{p,r}>0\}$, $w_{p,r}=0$ fuera y $a_p=\sum_{r\in S} w_{p,r}$. Por Cauchy, omitiendo los pesos nulos,
$$
  \frac{k t^2 J^2}{m}\le\sum_p\frac{a_p^2}{w_p}
     \le 2ktJ+\sum_{r\in S}
        \sum_{s\in S\setminus\{r\}}
                \sum_{p\in Q(s-r)} w_{p,r}.                           \tag{18}
$$
En la derecha se ha usado $w_{p,s}/w_p\le1$ y la condición de dos restos de §2.1. Se pueden usar por tanto los pesos **locales** de masa $<2kt$ en cada $r$, aunque el coste global sea $d$.

Primero, si $t\ge t_1=M^{-0.05}m^{2/3}$, para todo $0<\theta\le0.01$ se tiene
$$
            J\ll_\theta m/t+(m^2/t^3)^{1+\theta}.                     \tag{19}
$$
Para probarlo supongo al principio $J\le M^{0.155}$. Fijado $r$, pongo $\Delta=(S-r)\setminus\{0\}$. Por Cauchy en $p$ y (2)–(4), la suma interior doble de (18) es
$$
 \ll \sqrt{kt}\,
       \sqrt{k E(\Delta)+ M^{0.2541} J^2}
       \ll_\xi k\sqrt t\, J^{(1+\xi)/2}.
$$
Aquí $3(0.155)<a$ y $M^{0.2541}J\le k$. En (18) o domina la diagonal, con $J\ll m/t$, o se obtiene $J^{1-\xi}\ll_\xi m^2/t^3$. Tomo $(1-\xi)^{-1}=1+\theta$. El segundo término de (19) es $\le M^{0.1515}$ y el primero $\le M^{0.05+0.1642/3}$. Volviendo a un subconjunto de $\lfloor M^{0.155}\rfloor$ elementos si hiciera falta se retira la restricción de tamaño.

Para $t\ge t_2=M^{-0.072}m^{2/3}$ vale también
$$
     J\ll m/t+M^{0.0003}m^2/t^3+M^{-0.5808}m^8/t^{12}.                \tag{20}
$$
Aquí es importante centrar. En la misma suma doble para $r$ fijo, la condición $p\in Q(\delta)$ implica $\delta/p\in V$. Agrupando $w_{p,r}$ por $\beta=p\bmod q$ se obtienen pesos de masa $<2kt$ y máximo $\le 1+M^{b-a}$. Por (5) y Cauchy, la suma doble es
$$
          \ll kt J K/q+\sqrt{kt\, M^{b-a} K E(\Delta)} .
$$
La primera parte, al sumar en $r$ y dividir por la izquierda de (18), cuesta $O((m/t)M^{-0.164})=o(1)$ uniformemente, ya que $0.072+0.1642/3<0.164$. Si la diagonal no basta, queda
$$
 J^2\ll M^{0.0002}(m^2/t^3) E(\Delta),
$$
por $K M^{b-a}/k\le M^{0.0002}$. Aplicando (4) con $\xi=0.0001$ y $J\le q$, se obtiene $J\ll A(1+J^{3/4}/q^{1/4})$, donde $A=M^{0.0003} m^2/t^3$. De $J\ll A+A^4/q$ sale (20). La cuenta también cubre $J=1$ por la diagonal o directamente $t\le m$.

### 4.3. Integración de los niveles

Siempre $t_2\le t_1\le\sqrt m$ pues $m\le M^{0.1642}$. Para $t_1\le B\le C\sqrt m$ sumo (19) por tramos diádicos, recortados si procede. La suma de $B^4$ es
$$
 \ll_\theta m(\sqrt m)^3+
    m^{2+2\theta}(\sqrt m)^{1-3\theta}\ll_\eta m^{5/2+\eta}
$$
con $\theta$ suficientemente pequeño. Desde un límite inferior $T\in[t_2,t_1]$ hasta $t_1$, (20) cuesta
$$
 \ll m^{5/2} + M^{-0.0497}m^{8/3} + M^{-0.5808}m^8/T^8.                \tag{21}
$$
Las potencias de $t$ tras multiplicar por $t^4$ son $3,1,-8$, así que no hay factor de cantidad de escalas.

Con $T=t_2$, el último término es $M^{-0.0048}m^{8/3}$. Para $B<T$ se tiene $G^4\le T^2|P-\mu|^2$ por §2.3, dado que $P\ge B$ y $\mu\le4m/H$. La primera cota de (7) da
$$
 \sum_{B<T} G^4\ll M^{-0.144} m^{10/3}+M^{-0.0041}m^{8/3}
                \ll m^{5/2}+M^{-0.004}m^{8/3}.
$$
Esto prueba (14).

Para (15) uso $T=\min(t_1,m^{1/4})$, que es $\ge t_2$ por $0.1642(5/12)<0.072$. En (21), si $T=t_1$ el tramo está vacío. Si $T=m^{1/4}$, el último término vale $M^{-0.5808}m^6\le m^{5/2}$ por $0.1642(7/2)<0.5808$. El segundo término también es $O(m^{5/2})$. Por debajo de $T$, la segunda cota de (7) da
$$
 \sum_{B<T}G^4\ll m^{5/2}+M^{-0.040}m^{52/21}Z_q^{1/7}.
$$
Aquí he aplicado $T\le m^{1/4}$ al primer término y $T\le t_1$ al segundo. Como $52/21<5/2$, el supremo normalizado es $\ll_\eta 1+M^{-0.040} Z_q^{1/7}$. La última cota de (7) concluye. Para cambiar $G$ por $B$ se usa $B^4\le8G^4+8(4m/H)^4$ y $q/H^4\ll M^{-0.0739}$.

### 4.4. Asignación en los picos altos

Para todo conjunto de $J$ restos, los pesos de las etiquetas activas comunes a dos de ellos suman a lo sumo $3k$ por (2). Si $B\ge t$ en todos, en la expansión de (18) uso $\sum B$ para la diagonal y Cauchy con la suma verdadera. Resulta
$$
         (\sum B)^2\le m(\sum B +3J^2).
$$
Para $t>C\sqrt m$ con $C\ge4$ esto implica $\sum B\le 2m$ y $J\le 2m/t$. Ordeno los picos por $B$ decreciente. El de índice $i$ tiene $B_i\le 2m/i$. Al asignar las etiquetas a la primera aparición, la masa normalizada perdida en él es $\le 3(i-1)$ por las intersecciones con los anteriores. Luego la pérdida ponderada por $B_i^3$ cuesta a lo sumo $24m^3\sum_{i\ge1}i^{-2}$. Esto demuestra (16) y, con el §4.3, (17).

## 5. Familias de restos alternativos con clases verdaderas

### 5.1. Qué falla, aun separando las posiciones

Para clases ya elegidas sea $A_q=\{p\ne q:X_p\cap X_q\ne\varnothing\}$ la **vecindad completa**, y $m_q=|A_q|/K_q$. Para $r\ne c_q$ sea $B_q^*(r)$ el cardinal máximo, dividido por $k$, de un subconjunto de $A_q$ que cumple lo siguiente.

1. Cada $p$ del subconjunto toca también la clase $r\bmod q$ en $I$.
2. Los cruces en $X_q$ se producen en posiciones todas distintas. Los de destino también, y todas las posiciones de ambos grupos están en $[M/4,3M/4]$.

Los dos grupos de posiciones son disjuntos por los restos. El subconjunto puede cambiar con $r$. Este número no supera el de visitas a sitios distintos en destino, dividido por $k$. Se cumple $B_q^*(r)\le f(r-c_q)$ del §3 con peso $1/k$ en $A_q$. La definición plantea alternativas locales al resto de $q$. No se cambian simultáneamente las clases de diferentes consultas.

**Proposición.** Fijado $0<\lambda<0.1642$, para todo $M$ suficientemente grande existen asignaciones y una familia $\mathcal Q$ de $\lfloor M^\lambda\rfloor$ primos tales que

* $\mathcal Q=\{q:m_q>(\log M)^2\}$. En $\mathcal Q$ las filas son disjuntas, $m_q=M^{o(1)}$ supera toda potencia fija de $\log M$ y cada sitio de $X_q$ recibe $(1+o(1))m_q$ visitantes. Fuera de la unión de esas filas, $D=O_\lambda(\log M)$.
* Para cada $q\in\mathcal Q$,
  $$
           \sum_{r\ne c_q} B_q^*(r)^4
                   \ge m_q\exp((\log M)^{0.17}).                     \tag{22}
  $$
* En otra elección con la misma primera propiedad, para cada $A>0$ fijado de antemano existe $c=c(A,\lambda)>0$ tal que, de nuevo para todo $q\in\mathcal Q$,
  $$
                 \#\{r\ne c_q:B_q^*(r)\ge c\}
                          \ge m_q(\log M)^A.                         \tag{23}
  $$

Por tanto ni una pérdida de una potencia logarítmica fija basta en una versión lineal en $m$ de (10), incluso en la suma ponderada sobre estas consultas. El ejemplo utiliza la geometría de dos posiciones por visitante. Una colección de cruces en un único centro común no daría ninguna de esas multiplicidades con la condición 2.

### 5.2. La reserva de primos y los desplazamientos

Elijo $a_*\in(a,b)$ tal que $\lambda<a_*+b-1$ y pongo $\gamma=a_*+b-1-\lambda>0$. Elijo $\mathcal Q$ en $(M^b/C,M^b]$ con $C$ fijo suficientemente grande por §1.1. Puedo elegir sus clases disjuntas sucesivamente porque en todo momento la unión anterior tiene tamaño $O(M^{\lambda+1-b})=o(M^{a_*})$, menor que el siguiente módulo. Pongo $Y=\bigcup_{q\in\mathcal Q}X_q$. Para cada $q\in\mathcal Q$ construiré un grupo de visitantes nuevos, sin reutilizar primos. La reserva $\mathcal R$ en cada turno son los primos de $(M^{a_*},M^b]$ distintos de los marcados y de los visitantes ya usados. En los pasos siguientes se verifica determinísticamente que se excluyen a lo sumo $M^{\lambda+1-b+o(1)}$ primos, de modo que $\sum_{p\in\mathcal R}1/p=\log(b/a_*)+o(1)$ uniformemente.

Sean
$$
 y=(\log M)^{0.9},\quad
 \mathcal L=\{\ell\text{ primo}:y^{0.9}<\ell\le y\},\quad
 P_0=\prod_{\ell\in\mathcal L}\ell,\quad
 \mathcal I=\{i:i\mid P_0,\ i>0\},\quad J=|\mathcal I| .
$$
Por §1.1, $\log P_0=O(y)$, $\log J\asymp y/\log y$ y
$\sum_{\ell\in\mathcal L}1/\ell=\log(10/9)+o(1)$. En particular $P_0=M^{o(1)}<q$ y los $i$ son distintos módulo $q$. Tomo $h=\lfloor y^{0.2}\rfloor$ para (22) o un entero positivo fijo para (23).

En el turno de $q$, para $p\in\mathcal R$ sea $N_p=\lfloor M/(100p)\rfloor$. Con $\beta$ uniforme en $\mathbb F_q^\times$, sea $A_i(\beta)$ el conjunto de $p\in\mathcal R$ para los que existe $1\le t\le N_p$ con
$$
            pt\equiv\beta i\bmod q,\qquad
       \#\{\ell\in\mathcal L:\ell\mid\gcd(t,i)\}\ge h.                 \tag{24}
$$
Ese $t$ es único si existe. Sea $A(\beta)=\bigcup_i A_i(\beta)$ y $m_0=|A(\beta)|/k$. Por (2), o contando solo $pt$ positivos hasta $M/100$, se tiene
$$
                 |A_i(\beta)|\le 1+k/100,\qquad |A(\beta)|\le 2Jk.   \tag{25}
$$
Esto prueba el coste de la reserva anunciado, sin necesidad de una hipótesis sobre el éxito de los pasos aleatorios.

Dos estimaciones explican la elección de (24). Con una constante fija $c_0>0$ suficientemente pequeña y $\rho=(c_0/h)^h$,
$$
  \mathbb E_\beta\sum_{i\in\mathcal I}|A_i(\beta)|/k\gg_\lambda \rho J,
      \qquad
  \mathbb E_\beta m_0\ll J\,y^{-0.9h}.                                 \tag{26}
$$
Para la primera, dado un conjunto $E$ de $h$ primos de $\mathcal L$, pongo $d_E=\prod_{\ell\in E}\ell$. Hay al menos
$$
 \frac{N_p}{d_E}\left(1-\sum_{\ell\in\mathcal L\setminus E}1/\ell\right)-1
                       \gg N_p/d_E
$$
enteros $t$ cuyo conjunto de divisores primos en $\mathcal L$ sea exactamente $E$. En efecto $d_E\le y^h=M^{o(1)}$ y $N_p\gg M^{1-b}$. Estos sucesos son disjuntos al variar $E$ y la fracción de $i\in\mathcal I$ divisibles por $d_E$ es $2^{-h}$. Además $\sum_{|E|=h}1/d_E\ge c_1^h/h!$ para un $c_1>0$. Al elegir los primos en orden, los ya usados eliminan a lo sumo $h/y^{0.9}=o(1)$ de la suma de recíprocos en cada paso. Esto da al menos una fracción constante por $\rho$ de los pares $(t,i)$. Cada par fija una sola $\beta$. La unicidad de $t$ para $p,i,\beta$ y $\sum_{\mathcal R}N_p\asymp_\lambda M$ prueban la primera cota.

Para la segunda, si (24) vale, se cancela un divisor común $d_E>y^{0.9h}$. Se obtiene
$$
          \beta=p(t/d_E)/(i/d_E)\pmod q,
       \qquad i/d_E\in\mathcal I,\quad 1\le t/d_E\le N_p/y^{0.9h}.
$$
Así, para cada $p$, la cantidad de $\beta$ que pueden utilizarlo es $\le J N_p/y^{0.9h}$. Sumando y dividiendo por $(q-1)k$ se obtiene (26). Cancelar solo factores que también dividen el índice de destino permite reutilizar un mismo visitante en muchas consultas de restos de un solo $q$.

### 5.3. Asignación de las posiciones y coincidencias que cuentan

Dado $\beta$, ordeno $A(\beta)$ y lo corto en bloques de tamaño $|X_q|$, salvo quizá el último. Asigno a cada bloque, independientemente, una permutación uniforme de $X_q$ truncada a su tamaño. Si $x_p$ es la posición asignada, fijo de una vez la clase $X_p$ que pasa por $x_p$. Cada posición de $X_q$ tiene $\lfloor |A(\beta)|/|X_q|\rfloor$ o $\lceil |A(\beta)|/|X_q|\rceil$ visitantes del grupo. Para $p\in A_i(\beta)$, $x_p+pt$ será un cruce en $c_q+\beta i$ siempre que quede en $I$.

En cada $A_i(\beta)$ retengo las etiquetas con $x_p\in[M/4,M/2]$ y sin colisión en origen ni en destino con otra de ese mismo $A_i(\beta)$. Para comprobar colisiones permito también las expresiones $x_{p'}+p't'$ fuera de $I$. Una etiqueta satisface el requisito de intervalo con probabilidad $1/4+o(1)$. Condicionando en $x_p$, otra etiqueta tiene probabilidad a lo sumo $2/(|X_q|-1)$ de colisionar en alguna de las dos posiciones, tanto en el mismo bloque como en otro. Por (25) queda probabilidad de retención al menos $1/5$ para $M$ grande. En las retenidas $0<pt\le M/100$, de modo que todas las posiciones exigidas están en el intervalo central. Denoto por $B_i$ la cantidad retenida dividida por $k$ y pongo $S=\sum_i B_i$. Se tiene
$$
          S\le2J,\quad B_i\le B_q^*(c_q+\beta i),\quad
          \mathbb E S\ge c_2\rho J,\qquad
          \mathbb E m_0\le c_3 J y^{-0.9h}                             \tag{27}
$$
con constantes fijas positivas. Elijo $c_4=c_2/(2c_3)$. La variable $S-c_4\rho y^{0.9h}m_0$ tiene media $\ge c_2\rho J/2$ y máximo $\le2J$. Por tanto, con probabilidad $\gg_\lambda\rho$, vale
$$
          S\ge c_2\rho J/4+c_4\rho y^{0.9h}m_0.                        \tag{28}
$$
En cada turno uso la ley descrita **condicionada al suceso (28)**. Todas las cotas son uniformes dada la historia de los turnos anteriores. El tamaño de $m_0$ queda entre un superlogarítmico y $2J$. En efecto, por Hölder y (10) con $\eta=1$ para los visitantes de este grupo,
$$
  \max(1,m_0)^2\gg \sum_i B_i^4\ge S^4/J^3\gg_\lambda \rho^4 J.
$$
Aquí $\log(1/\rho)=O(h\log(2h))=o(\log J)$.

### 5.4. Control de las otras visitas al mismo tiempo

En un turno de $q$ y para un entero fijo $z\in I\setminus X_q$ solo pueden acertar etiquetas de $Q(z-c_q)$, a lo sumo $3k$. En un acierto se exige $x_p\equiv z\bmod p$. Hay a lo sumo una posibilidad en $X_q$ por $pq>M$. Antes de condicionar por (28), la probabilidad de pertenencia de cada $p$ al grupo es
$$
 \le J N_p/(q-1)\ll J M^{1-a_*-b}.
$$
Condicionando en $\beta$ la posición tiene ley uniforme en $X_q$. La probabilidad de al menos un acierto en $z$ por el grupo es así $O(J M^{1-a_*-b})$. Tras condicionar por (28) queda $\le M^{-\lambda-\gamma+o(1)}$. Para cada $z$, considerando solo los turnos con $z\notin X_q$, la probabilidad de que lo alcancen al menos $s_0$ grupos es
$$
       \le \binom{\lfloor M^\lambda\rfloor}{s_0}
                  M^{-s_0(\lambda+\gamma)+o(1)}
       \le M^{-s_0\gamma+o(1)}
$$
para $s_0$ fijo. Se usa la cota condicional sucesivamente en esos turnos. Elijo $s_0\gamma>2$ para sumar en los $M$ sitios.

Falta controlar cuántas etiquetas del mismo grupo llegan a ese $z$. Fijada $\beta$, antes de condicionar por (28), la probabilidad de acierto para $j$ etiquetas especificadas es $\le(e/|X_q|)^j$. Dentro de cada bloque con $s$ exigencias distintas compatibles el denominador de la probabilidad es el producto descendente de $s$ factores desde $N=|X_q|$, que es al menos $(N/e)^s$. En efecto la media geométrica de esos $s$ factores es al menos $(N!)^{1/N}\ge N/e$ por la integral de $\log t$. Para exigencias incompatibles la probabilidad es cero. Se multiplican las probabilidades en bloques distintos. Por (2), para $j=\lceil\log M\rceil$, el riesgo de al menos $j$ aciertos de un grupo en $z$ después de (28) es
$$
         \ll_\lambda \rho^{-1}\binom{\lfloor 3k\rfloor}{j}
                         (e/|X_q|)^j
         \le \rho^{-1}(C'/j)^j .
$$
Su suma sobre grupos y sitios tiende a cero. Ambos controles se cumplen por tanto en una misma realización con (28) para **todas** las consultas.

A los primos no asignados doy la clase cero. Aportan a lo sumo uno en cualquier entero positivo de $I$, ya que el producto de dos excede $M$. En cada $X_q$ marcado se reciben $m_0+O(1+m_0/k)$ visitantes propios por sitio y $O_\lambda(\log M)$ de fuera. Por la unicidad del cruce entre filas, $m_q=(1+o(1))m_0$ y la afirmación sobre todos sus sitios se sigue uniformemente. Fuera de $Y$ hay grado $O_\lambda(\log M)$. Una fila cualquiera de etiqueta $p\notin\mathcal Q$ toca $Y$ en $\le|\mathcal Q|$ sitios, cada uno de grado $\le M^{o(1)}$. La contribución normalizada de éstos a $m_p$ es $O(M^{\lambda-(1-b)+o(1)})=o(1)$. De aquí $m_p=O_\lambda(\log M)$ y la caracterización de $\mathcal Q$.

### 5.5. Tamaño de la obstrucción

Por (28) y las dos cotas inferiores que da para $S$,
$$
 \sum_{r\ne c_q} B_q^*(r)^4\ge S^4/J^3
             \gg_\lambda \rho^4 y^{0.9h} m_q .
$$
Con $h=\lfloor y^{0.2}\rfloor$ el logaritmo del factor es $(0.9-4(0.2)+o(1))h\log y$, mayor que $(\log M)^{0.17}$ con margen. Esto prueba (22). Con $h$ fijo, $\rho$ es constante y $S\gg_{h,\lambda}J$. Como $B_i\le 2$, hay $\gg_{h,\lambda}J$ restos en un nivel positivo fijo. Además (28) da $J\gg_{h,\lambda} y^{0.9h}m_q$. Eligiendo $0.81h>A$ se prueba (23).

En estos ejemplos $\sum_{q\in\mathcal Q}1/q\ll M^{\lambda-b}=o(1)$. Los visitantes y primos marcados tienen masa de recíprocos $O(M^{-\gamma+o(1)})$. Las clases cero de los demás son disjuntas en $I$ y ya ocupan $(s+o(1))M$ sitios. No es una sucesión con unión pequeña. La elección de $\lambda$ alcanza cualquier exponente fijo inferior al límite $0.1642$ de este procedimiento con grupos disjuntos, porque cada grupo requiere al menos $K_-$ etiquetas para $m_0\ge1$ y hay a lo sumo $M^b$ etiquetas en total.

**Variante cuantitativa de (22).** El factor de (22) puede incluso reemplazarse por
$$
                 \exp\big(c(\log M)^{1/4}/\log\log M\big)             \tag{28a}
$$
con $c>0$ fijo. Explico los cambios porque afectan a la densidad de factores disponibles. Tomo $y=c_5\log M$, con $c_5>0$ fijo tan pequeño que $\sum_{\ell\le y}\log\ell\le(a/2)\log M$ por §1.1. Uso $\mathcal L=(y/C_5,y]\cap\{\text{primos}\}$ con $C_5$ fijo suficientemente grande. Se tiene $P_0<q$, $\log J\asymp y/\log y=o(\log M)$ y $\sum_{\mathcal L}1/\ell\asymp1/\log y$. Elijo
$$
                h=\left\lfloor \kappa\, y^{1/4}/\log y\right\rfloor .
$$
En la prueba de (26), $d_E\le y^h=M^{o(1)}$, y al elegir en orden se pierde a lo sumo $C_5 h/y=o(1/\log y)$ en la suma de recíprocos. Así (26) y (27) siguen valiendo con $\rho=(c_6/(h\log y))^h$ para $c_6>0$ fijo pequeño, y con $(y/C_5)^h$ en lugar de $y^{0.9h}$ en todas las cuentas de cancelación. Se mantienen $\log(1/\rho)=o(\log J)$ y $J=M^{o(1)}$, suficientes para §5.4. El factor final $\rho^4(y/C_5)^h$ es al menos $(c_6^4/(C_5\kappa^4))^h$. Fijando $\kappa$ suficientemente pequeño, esto absorbe la constante implícita y da (28a) para un $c>0$ apropiado. La prueba de (23) usa la elección anterior de $\mathcal L$ con masa constante.

## 6. El cuarto momento de los restos elegidos si se permite un tope grande

El efecto de (22) concierne a los otros restos de las filas marcadas. Para los restos **elegidos** defino
$$
     H_q(T)=k^{-1}\sum_{x\in X_q}\min\{T,D(x)-1\}.
$$
Hay asignaciones para las que
$$
             \sum_{q\in\mathcal P}\frac{H_q(T)^4}{q}\to\infty
                    \quad\text{con}\quad T=\lfloor M^{0.145}\rfloor .  \tag{29}
$$
Se puede exigir que fuera de las filas marcadas el grado sea acotado por una constante y que en cada una de ellas el grado esté entre $T+1$ y $T+2$ en **todos** sus sitios.

En efecto, como en §5.2 marco $\lfloor M^{0.01}\rfloor$ filas disjuntas de primos en $(M^b/C,M^b]$. Su unión $Y$ tiene tamaño $O(M^{0.4279})$. Para cada sitio $x\in Y$ tomo $T$ primos visitantes nuevos del mismo intervalo, fuera de los marcados, sin reutilizar ninguno, y les doy la clase por $x$. Son $O(M^{0.5729})$ elecciones. Puedo exigir que no acierten en ningún otro punto de $Y$, pues en cada elección se prohíben a lo sumo $|Y|-1$ primos adicionales, uno por diferencia $x-y$ no nula. Elijo uniformemente entre los restantes, siempre $\gg M^b/\log M$. Para $z\in I\setminus Y$, en cada turno hay a lo sumo un primo que daría en $z$. Por las probabilidades condicionales, el riesgo de al menos $j$ aciertos es
$$
             \ll_j (M^{0.5729-b}\log M)^j.
$$
Para $j=200$ se puede sumar en $z$. Doy la clase cero a los restantes, con a lo sumo una visita adicional por sitio. En los marcados $H_q(T)\ge T(1-1/k)$. La suma de (29) es $\gg M^{0.01+4(0.145)-b}=M^{0.0079}$. Esto impide omitir la escala del recorte en un ensayo de cuarta potencia. En (1) las mismas filas solo aportan $O(M^{0.5729})$, y (29) no refuta una cota para $T\le M^{0.0001}$.

## 7. Lo que queda y siguiente ensayo

La dificultad de (1) persiste después de (10) y (15). Para los vecinos de cada $q$ puede quedar precisamente el pico en el resto elegido. Para el conjunto entero de visitantes disponibles, en cambio, $m$ puede ser de orden $M^{0.1642}/\log M$ y el umbral $C\sqrt m$ de (14) supera ampliamente la señal $L$ que se necesita detectar. La libertad de elegir un grupo distinto de visitantes por $q$ es real en §5. La suma de los pesos $1/q$ de los grupos de ese ejemplo tiende a cero. No se ha descartado que la reutilización de etiquetas en muchos sitios diferentes permita dar masa positiva a las consultas de grado creciente.

En una hipotética sucesión con $|U|=o(M)$ esa reutilización sería muy fuerte. Por ejemplo, en el grafo interior de §1.1 los visitantes usados en menos de $M^{0.4}$ consultas contribuyen a lo sumo $M^{b+0.4}=o(M)$ incidencias dirigidas. La construcción de grupos disjuntos no tiene esta propiedad. Propongo ensayar la condición siguiente, que obliga a visitar **dos posiciones consecutivas** de cada consulta, con visitantes de familias separadas. Tiene una expresión de Fourier en la que el paso entre esas posiciones es exactamente el primo de la consulta.

Sean $A_0,A_1,Q$ tres subfamilias disjuntas de la franja. Solo hacen falta las clases de las dos primeras. Pongo $T\to\infty$, $T\le M^{0.0001}$, $F_i(x)=\min(1,D_{A_i}(x)/T)$ en $I$, cero fuera, y
$$
 V_q(r)=k^{-1}\sum_{x\equiv r\bmod q}F_0(x)F_1(x+q),\qquad
 \bar V_q=q^{-1}\sum_r V_q(r)\le (s+o(1))/T .
$$
Una cota uniforme suficiente, **pendiente**, sería
$$
       \sum_{q\in Q}\frac1q\sum_{r\bmod q}
          (V_q(r)-\bar V_q-1/2)_+^4=o(1).                            \tag{30}
$$
Para ver la conexión, si $|U|=o(M)$ tomo $T=\lfloor L/10\rfloor$ y reparto cada etiqueta al azar, independientemente, entre las tres partes con probabilidad $1/3$. Las incidencias en sitios con $D<2L$ son $o(M)$. Lo mismo vale para las incidencias $(q,x)$ cuyo siguiente sitio en $X_q$ es de ese tipo, pues cada incidencia tiene a lo sumo una predecesora. Perder el último término de cada fila cuesta $o(M)$. En toda otra incidencia, condicionada a $q\in Q$, cada una de las dos cuentas requeridas tiene distribución binomial con al menos $2L-1$ ensayos y probabilidad $1/3$. Por Chebyshev y unión, ambas alcanzan $T$ salvo probabilidad $O(1/L)$. Por consiguiente
$$
                  \mathbb E\sum_{q\in Q} V_q(c_q)/q=s/3+o(1).
$$
Como $\mathbb E\sum_{q\in Q}1/q=s/3+o(1)$ y $V_q\le 1+1/k$, hay una partición con masa $\gg1$ de consultas en que $V_q(c_q)>3/4$. Esto contradice (30). En particular una prueba de (30) no necesitaría conocer las clases de $Q$.

El primer cálculo a investigar es el producto de los coeficientes no constantes
$$
   \widehat V_q(l)=M^{-1}\sum_x F_0(x)F_1(x+q)e(-lx/q),\qquad l\ne0,
$$
agrupando las cuaternas de frecuencias de suma cero con la misma diferencia de posiciones $q$. La fórmula es exacta por $qk=M$. El recorte de (30) permite ignorar la varianza repartida en restos de nivel bajo. En §5, si $T=\lfloor(\log M)^2\rfloor$, fuera de $Y$ cada factor es $O(1/\log M)$. En una progresión de paso $q$ distinta de las filas marcadas se encuentran a lo sumo $|\mathcal Q|$ sitios de $Y$, por intersección única con cada marcada o disyunción de clases del mismo primo. Se tiene por tanto $V_q=o(1)$ allí y las filas marcadas cuestan $o(1)$ por su masa. Esto discrimina (30) de la cota lineal refutada en §5. No se ha verificado (30) en general ni se presume cancelación para las frecuencias restantes.

## 8. Fuentes, comprobaciones y relevo

La clave de la reserva de B-371 es b450dc657901aef1fe2861488cba397f518636d969614f94c271cceb5c2ddc68. Se leyeron las instrucciones del proyecto, el procedimiento, el estado, el obstáculo, la ficha, los relevos pertinentes, los nueve textos fijados y los seis controles. Se cotejaron las huellas SHA-256 de los textos en la copia del encabezamiento. En el cotejo con la referencia local main ca80f3501d232b93f783052dc219243aaa9edb52, versiones 170/15/357, seguían idénticos la ficha, la reserva, esos textos y controles. Los cambios de estado de B-364 y B-365 no modifican las hipótesis usadas aquí. Sin remoto configurado.

Rutas relativas a la raíz del proyecto. En las filas de paquetes se sobreentiende el prefijo research/packets/.

| Fuente | SHA-256 |
|---|---|
| docs/research/bottleneck-brief.md | fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194 |
| umbral_general_lean/alcance.md | 3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02 |
| rango_sin_segmentos/alcance.md | 76a8c49d69912f32fd5ddc974f94a6840ded26e56294f9216cae4aa8c84d9c4f |
| rango_sin_segmentos/informe.md | 533910a3a20dac2f15be1c577f38afd5025a629eb32008d99d65ebd6e0a876c3 |
| energia_espectral/alcance.md | 81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6 |
| energia_espectral/informe.md | 8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03 |
| momento_filas/informe.md | 02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c |
| anclas_rigidas/alcance.md | 57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c |
| segmentos_propios/informe.md | 10dc5bbe2cdc5edcdcee9f4313cc4a1dc9458b69d9fb8b94b9497a25b95ee658 |

Las fórmulas (2)–(3), el uso de (9) en el arco y el orden aleatorio parten de B-362 §§2–5. La separación de frecuencias en §2.3 usa el procedimiento elemental de B-365 §11.4. La transferencia de §1.1 está en la línea de B-356 y B-365 §12.1. El contraste con B-227 y B-262 es que no se supone aquí pérdida sublineal en las franjas de exponentes menores que $1/2$ para las estimaciones modulares. Tampoco se utiliza la hipótesis de selección y rigidez de B-353. En comparaciones adicionales se leyó selectivamente el diario y otros antecedentes, entre ellos B-192 §2, estrellas_criticas/informe.md, SHA-256 663f71d22ecf5940824cf15da5acbfe060d08c1a340eb8d2305ee3dc8716f2b4, y B-330 §§3–7, vecinos_fijos/informe.md, SHA-256 08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4. En B-330 se imponen ternas de filas señaladas por visitante y se estudian compañeros comunes de pares. En §5 se imponen muchos **restos de la misma consulta** por visitante y se cuantifica la obstrucción en la cuarta potencia. Esas comparaciones no son premisas de las pruebas.

### 8.1. Evidencia local

El [verificador](verificar.py), SHA-256 7f48ac7030f4d30e985263d9ff13f46b52574f77a8b72bb7f10b7b192c4e116e, usa solo Python estándar. Con Python 3.12.14 ejecuté desde la raíz, también con la opción de optimización tras la de no escribir caché,

~~~sh
python3 -B research/packets/filas_modulo_q/verificar.py
python3 -B research/packets/filas_modulo_q/verificar.py --self-test
~~~

Con límites de 7 segundos y 2 000 000 000 bytes por ejecución, los códigos fueron 0 y 10, respectivamente, sin salida de error. Las salidas normales y con optimización coincidieron byte por byte en cada caso. Repetí el contraste también sin la opción de no escribir caché. Las ocho ejecuciones del verificador propio tardaron menos de dos segundos cada una.

~~~text
CONTROL_OK margenes=34 caminos=3069 cajas=384 intersecciones=(19096, 30636, 13680) productos=97048 compresion=(33550, 69) ternas=(6, 8, 10, 12)
VIOLATION: la cuarta consulta deja una diferencia
~~~

Se comprueban los márgenes de exponentes por fracciones, los caminos de dos pasos en todos los subconjuntos no vacíos del grupo de unidades módulo 11, las secciones de cajas y la separación de las dos ramas de (3), incluido el corte por divisores de (13a). Se contrastan las cuentas de los productos de tres y siete factores antes y después de retirar el principal. En la prueba de cancelación de (24) se usan los divisores de 210 y se comprueba la pertenencia de las posiciones retenidas en las clases de enteros. Con $q=1000003$, $M=22500q$ y vecinos $976009,1015039,1034729,950527$ hay respectivamente 6, 8, 10 y 12 desplazamientos cortos no nulos comunes a las distintas ternas, realizables por las clases del ensayo. Los cuatro juntos no admiten ninguna diferencia no nula ni siquiera con los pasos completos. La prueba negativa sustituye la cuarta lista de diferencias por la tercera. Los ejemplos finitos ensanchan la franja. Verifican identidades y distinguen fallos, sin certificar las estimaciones asintóticas.

Repetí en idénticos modos los seis programas verificar.py fijados, con los mismos límites. Las 24 ejecuciones devolvieron los prefijos y códigos esperados, sin salida de error y sin cambios de salida por optimización. Las huellas de los programas son

| Paquete | SHA-256 de verificar.py |
|---|---|
| umbral_general_lean | 2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221 |
| rango_sin_segmentos | 8cb7580c0d49869e6f879335a0db9f62a1ee7790cdc1c0ca7b1763242e75af13 |
| energia_espectral | 70e8df110926784f3d1123392dbcc2877cc2814d28a00258f8f1548c93dfb743 |
| momento_filas | fef3837ef57ee5bdf471eb861d49e40332a1a449db28c6aecb190b6a5f7c18fe |
| anclas_rigidas | 08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6 |
| segmentos_propios | 7c05b7d0efa76fd843c999c1d5c75694967c359b98a1bec2d77987c853ce7270 |

También ejecuté las comprobaciones de formato, visibilidad y estructura.

~~~sh
git diff --check
python3 tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/filas_modulo_q --allow-no-receipt --strict-warnings
~~~

Sin errores de espacios, también al contrastar cada archivo nuevo contra el vacío. El control local dio «3241 archivos, 540 módulos, 340 lemas y objetivos, 229 investigaciones y 4 reservas. Control local OK.» La comprobación estática dio cero errores y cero avisos. No incluye recibo de integración, formalización Lean ni revisión matemática independiente. La entrega deja como ensayo (30) y mantiene abierta tanto la hipótesis de §1.1 como la mejora estricta en el #688.
