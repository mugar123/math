# B-343 · Concentración en cubos mediante divisibilidad y mezcla de escalas

Producción de Codex, `patrones_cubos`, lote 237, 28 de diciembre de 2026 UTC. Base de reserva `f60eded12a530b67cc7f1439d224e820c42389ad`, copia `eef13a270c75eb5921e1555cdbc53f9336654cd4`, rama `r20/patrones_cubos`. Versiones 141/15/296. El productor inicial dejó los §§1–7 y el primer verificador. Tras reiniciarse el entorno, `cierre_cubos343` relevó al productor en el mismo encargo, comprobó y completó los borradores y añadió el §8 y sus controles. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado principal (§8).** En los cubos diádicos se pueden ofrecer al menos $\lfloor10^{-9}M/p\rfloor$ clases distintas por primo y vincular las opciones de muchos primos mediante los mismos centros. En el modelo de dos periodos de §8.4, con probabilidad tendente a uno sobre los centros iniciales, **toda** elección posterior de una de las clases ofrecidas en cada primo ocupa más de $9/50$ de los sitios. Los menús incumplen el control condicional primo a primo de B-163 en casi toda la masa y las listas de B-324 explican masa decreciente. Con un factor que tiende lentamente a cero en lugar de la constante también se obtiene la ley de Poisson simultánea. Son resultados sobre sistemas típicos. En el intervalo original, el §8.5 fuerza más de seis huecos por mil en el corte $1/4$ si las elecciones por encima de $n^{2/3}$ pertenecen a los menús de ese modelo, dejando libres todas las inferiores. La séptima parte de B-336 para clases libres sigue abierta.

Los §§2–3 excluyen de forma determinista tres centros interiores arbitrarios y los centros racionales de las alturas indicadas. Los §§4–5 dan otras familias de grupos, con menos opciones y periodos mucho menores. El modelo de conjuntos de §6 pierde la séptima parte con siete propuestas. El §7 supera esa barrera utilizando muchas escalas. En todas las construcciones aritméticas se conserva la clase entera elegida por cada primo.

## 1. Pregunta y ensayo inicial

En $I=[1,M]\cap\mathbb Z$, $M=N^3$, $N=2^j\to\infty$, se fija una clase $z_p$ por cada primo $N^2<p\le M$. Denoto sus puntos por $X_p$ y la unión por $U$. [B-336](../umbral_filas/informe.md) pide $|U|/M\ge1/7-o(1)$ uniformemente, lo que daría $\limsup\varepsilon_n\le0.35999$. Una refutación requiere una sucesión infinita con déficit fijo respecto a $1/7$ y solo refutaría esta hipótesis auxiliar. El objetivo del ensayo es construirla o excluir con demostración algún mecanismo amplio de concentración. La suma de las longitudes de las filas de cualquier bloque de primos de razón fija es $O(M/\log M)$. Hay que conservar un conjunto de escalas de masa recíproca fija.

El ensayo inicial explota que las clases de muchos primos pueden encontrarse en un punto $x$ haciendo que dividan una expresión entera dependiente de $x$. Por ejemplo se pueden fijar enteros $A,B$ y exigir $p\mid A+Bx$ en la clase de $p$. Es importante permitir alturas mucho mayores que $M$, pues para $0<|A+Bx|<M^{4/3}$ el entero solo admite un primo de la franja. Un posible ataque empieza por encima de $|A+Bx|=M^2$, cuando ya no se descarta un producto de tres primos por su tamaño. El criterio de parada es refutar la séptima parte con un déficit constante o demostrar la minoración en una familia nueva con una separación comprobable de las hipótesis anteriores.

### 1.1. Relación con el problema

Explicito la reducción de B-336 §§1 y 5.1. Al sumar sobre primos se usará la medida $dt/t$ para $t=\log_M p$ en cualquier subintervalo de $[a,1]$ con $a>0$ fijo. El error es $O_a(1/\log M)$ para la suma de $1/p$, uniforme en los extremos. En efecto el producto de los primos en $(m,2m]$ divide $\binom{2m}m\le4^m$. Por suma diádica, $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ sale $\pi(x)\ll x/\log x$. En la descomposición de $\log(\lfloor x\rfloor!)$ los redondeos de las primeras potencias cuestan $O(x)$ y todas las potencias superiores $O(x\sum_{j\ge2}\log j/(j(j-1)))=O(x)$. La comparación con la integral de $\log t$ da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Basta sumar por partes contra $1/\log x$. La aproximación por escalones permite pesos continuos fijos.

Sea $f_m(2/3)$ la mínima fracción ocupada en el intervalo de longitud $m$ con la franja $(m^{2/3},m]$, y $f(2/3)$ su límite inferior. Para un tamaño grande $m$ uso el último cubo diádico $M$ no superior a $m/\log m$. Parto en bloques de longitud $M$, con resto $o(m)$. En cada bloque las clases disponibles se trasladan libremente. Faltan como mucho los primos entre $M^{2/3}$ y $m^{2/3}$, cuya masa recíproca es $o(1)$ pues $\log m/\log M\to1$. Los redondeos por bloque cuestan $O(\pi(M))=o(M)$. Así se conserva el límite inferior al restringir a esos cubos.

Supuesto $f(2/3)\ge1/7$, ordeno de mayor a menor los primos $n^{9/25}<p\le n$. En cada fila de $p=n^t$ con $m=n/p+O(1)$ sitios, cada primo anterior fija una clase de índices porque el paso es invertible. Para $9/25<t\le2/5$ se dispone de $(m^{2/3},m]$ salvo $o(1)$ de masa, luego una fracción al menos $1/7-o(1)$ está ya cubierta. Para $2/5<t\le7/16$ completo en índices los primos que faltan hasta $p$ con clases uniformes independientes, incluso el propio $p$. La fracción descubierta se multiplica en media por $(2/3)(1-t)/t+o(1)$ al usar la estimación anterior en el logaritmo del producto $\prod(1-1/q)$. La suma de los cuadrados de los recíprocos es $o(1)$. Como la fracción descubierta tras completar no supera $6/7+o(1)$, la pagada antes era al menos $1-9t/(7(1-t))-o(1)$. El exceso de incidencias sobre la unión, dividido por $n$, está pues minorado por
$$
 \frac17\log(10/9)+\log(35/32)+\frac97\log(15/16)-o(1).
$$
Este número supera $-1-\log(0.35999)$ por más de $0.0000065$ en el límite. Al añadir los primos hasta bajar el corte a $0.35999$ se conserva el exceso y la capacidad total es $-n\log(0.35999)+o(n)$. Quedan huecos, lo que daría la indicada cota del límite superior del supremo de cortes admisibles. Los resultados parciales de este informe no justifican usar la hipótesis en todas las filas.

## 2. Tres centros dentro del intervalo

Sea $P_1,P_2,P_3$ una partición arbitraria de los primos y sean $A_i\in I$ enteros. Cada $p\in P_i$ usa $z_p=A_i\bmod p$. Con $s=\log(3/2)$ se cumple
$$
             |U|/M\ge 13s/36-o(1)>1/7-o(1).                         \tag{1}
$$
Dos centros dan directamente $s/2-o(1)$ como en B-336 §5.2. Con tres, la cuenta directa $s/3$ queda por debajo de $1/7$.

En efecto, sea $V_i$ la unión de las filas de $P_i$ quitando el sitio $A_i$. Para cada combinación fija de intervalos y paridades $E\subseteq I$ de complejidad acotada,
$$
      |V_i\cap E|/M=s_i |E|/M+o(1),\qquad s_i=\sum_{p\in P_i}1/p .
$$
Se usa que los pasos son impares, que cada fila cuesta $O(1)$ de redondeos por intervalo y paridad y que dos filas de un mismo grupo no se cortan fuera del centro, por $pq>M$. La suma de los errores es $O(\pi(M)/M)$ uniformemente. Pongo $m=\max_i s_i$, $d=|U|/M$. Entonces en toda prueba $E$ de esa clase,
$$
         m|E|/M-o(1)\le |U\cap E|/M\le m|E|/M+d-m+o(1)                \tag{2}
$$
por aplicar la primera cota al complemento. Elijo dos centros $A_i,A_j$ distintos en índice y a distancia $\le M/2$, posibles por los dos huecos consecutivos al ordenarlos. Sea $J$ el conjunto de $x\in I$ tales que $y=2x-A_i,z=2x-A_j$ pertenecen a $I$. Es un intervalo de tamaño $\lambda M$ con $\lambda=(1-|A_i-A_j|/M)/2+O(1/M)\ge 1/4-O(1/M)$. Sus imágenes $Y,Z$ son intervalos restringidos a una paridad, de ese mismo tamaño.

Si $x\in J\cap V_i\cap V_j$, entonces $y\in V_i$ y $z\in V_j$. No pueden cumplirse simultáneamente $y\in V_j$ y $z\in V_i$. De lo contrario el mismo entero no nulo
$$
                  y-A_j=2x-A_i-A_j=z-A_i
$$
sería divisible por primos de ambos grupos y tendría módulo menor que $M$. Las dos imágenes son inyectivas. En consecuencia
$$
    |J\cap V_i\cap V_j|\le |Y\cap (U\setminus V_j)|+
                              |Z\cap (U\setminus V_i)| .               \tag{3}
$$
La izquierda dividida por $M$ es al menos $\lambda(s_i+s_j-m)-(d-m)-o(1)$, por (2) e inclusión y exclusión. La derecha dividida por $M$ es a lo sumo $\lambda(2m-s_i-s_j)+2(d-m)+o(1)$. Así
$$
 3(d-m)\ge \lambda(2s_i+2s_j-3m)-o(1)
              \ge\lambda(2s-5m)-o(1).
$$
Si $m\ge 2s/5$ se tiene (1) directamente. En otro caso, usando $m\ge s/3-o(1)$,
$3d\ge s/2+7m/4-o(1)\ge13s/12-o(1)$. La demostración conserva las longitudes verdaderas. No requiere que cada grupo forme una sola escala o que los intervalos de las tres clases de primos estén separados.

## 3. Un centro racional de altura grande

Sean $A,B$ enteros, $B\ne0$, $\max_{x\in I}|A+Bx|\le M^{h+o(1)}$ con $h$ fijo. Exijo $p\mid A+Bx$ en cada punto de la fila de $p$. Basta que $(B,p)=1$ para poder prescribirla de ese modo. Con $h\ge1$ fijo obtengo para cualquier entero $T\ge1$
$$
   |U|/M\ge \frac{2Ts-(h-1)/2}{T(T+1)}-o(1).                         \tag{4}
$$
Con $T=2$ alcanza la séptima parte para $h\le 1+8\log(3/2)-12/7$, cuyo extremo supera $2.529$. El centro puede estar muy fuera del intervalo y el denominador puede ser mucho mayor que el paso de las filas largas.

Pruebo la cota. Se quita el único posible cero de $A+Bx$, con a lo sumo $\pi(M)$ incidencias. Para $t_p=\log p/\log M$ defino en cada incidencia restante
$$
 R_p(x)=\sum_{\substack{\ell\le M/p\ \mathrm{prima}\\
                     \ell\nmid B,\ \ell\mid A+Bx}} \log_M\ell .
$$
En la fila de $p$ cada una de esas condiciones con $\ell\nmid B$ es una clase de índices módulo $\ell$, pues $M/p<p$. Al contarla se comete un error de a lo sumo dos términos, incluyendo el sitio suprimido. Las estimaciones elementales $\sum_{\ell\le v}\log\ell=O(v)$ y $\sum_{\ell\le v}(\log\ell)/\ell=\log v+O(1)$ para primos dan, con $K_p=M/p$,
$$
    \sum_{x\in X_p,\ A+Bx\ne0} R_p(x)=K_p(1-t_p)+o(K_p)               \tag{5}
$$
uniformemente. Para suprimir los divisores de $B$ se separa en $\log M$, con coste antes de dividir por $\log M$ de $O(\log\log M)+O(\log|B|/\log M)$. Se tiene $|B|\le M^{O(1)}$ por restar dos valores. En $1\le K_p<2$ el error de $\log K_p$ es acotado y la suma es vacía.

En un sitio $x$ con $r$ incidencias restantes, escribo $t_i$ para sus exponentes y $R_i$ para los correspondientes $R_p(x)$. Todos los primos de esos $R_i$ están fuera de la franja. Por divisibilidad $R_i\le h+o(1)-\sum_j t_j$ para cada $i$. Si $h_M=h+o(1)$ mayora el logaritmo en base $M$ de la altura,
$$
 \sum_{i=1}^r\left(2T+1-\frac{h_M-R_i}{t_i}\right)
       \le (2T+1)r-\Big(\sum_i t_i\Big)\Big(\sum_i1/t_i\Big)
       \le (2T+1)r-r^2\le T(T+1)1_{r>0}.                               \tag{6}
$$
La última desigualdad usa $(r-T)(r-T-1)\ge0$ para $r$ entero. Se suman (5) y (6), aprovechando $\sum_p1/(pt_p)=\int_{2/3}^1dt/t^2+o(1)=1/2+o(1)$. Da (4). Para $h=5/2$ el argumento que solo suma el logaritmo de los primos grandes daría $2/15$, y el de a lo sumo tres primos por sitio daría $s/3$. Ambos números están por debajo de $1/7$.

### 3.1. Dos formas a la vez

Se puede elegir libremente en cada primo una de dos formas enteras $A_i+B_i x$, $B_i\ne0$, ambas de altura a lo sumo $M^{19/12}$. Cada clase elegida debe anular módulo $p$ la forma que elige. Entonces
$$
 |U|/M\ge \frac12\left(s-\frac{21}{176}\right)-o(1)>1/7-o(1).
$$
En cada grupo se quita el único posible cero. Una incidencia con $t_p>11/12$ no admite otra del mismo grupo pues los dos primos tendrían producto mayor que $M^{19/12}$. Se cuenta entera. Para las demás se aplica (6) con $T=1$ en el grupo y (5) en cada fila. Tras sumar los dos grupos se pierde como máximo
$$
 \frac{19/12-1}{2}\sum_{2/3<t_p\le11/12}\frac1{pt_p}
   =\frac7{24}\left(\frac32-\frac{12}{11}\right)+o(1)
   =\frac{21}{176}+o(1)
$$
de la masa $s$. La unión alcanza al menos la mitad de la suma obtenida. No se presupone que los dos grupos tengan tamaños parecidos.

## 4. Grupos de primos con opciones correlacionadas

**Un solo conjunto de escalas.** En cada uno de seis repartos se dividen los primos en tantos grupos como se quiera. Dentro de cada grupo se permite una fuerte dependencia entre las clases propuestas, hasta compartir un único centro o un desplazamiento de una familia entera. Se muestra todo el sistema. Después se elige **por separado en cada primo** uno de sus seis repartos y se conserva la clase entera propuesta en él. Bajo las condiciones que se detallan abajo, salvo una proporción decreciente de los sistemas iniciales, toda elección cumple
$$
     \frac{|U|}{M}\ge \frac{1-(2/3)^6}{6}-o(1)=\frac{665}{4374}-o(1)>\frac17-o(1).
                                                                         \tag{7}
$$
La excepción corresponde al sistema de propuestas. El error es simultáneo para todos los repartos finales de las etiquetas en cada sistema conservado. El §5 da un ejemplo de periodos no comunes de mínimo común múltiplo mucho mayor que el intervalo. En §4.1 se demuestra primero una cota determinista, también para sistemas sin hipótesis probabilística.

La posibilidad de aprovechar las coincidencias ya presentes entre opciones de distintos repartos motiva el ensayo. Con seis repartos la cuenta de parejas sobre todas las propuestas pagaría hasta 36 elecciones por pareja de primos. Para aprovechar la decisión posterior se integra una función de los otros grupos que repartirá a lo sumo una unidad en cada sitio. El paso delicado es controlar con la misma criba todos esos ensayos diferentes, omitiendo **el grupo entero** de la etiqueta consultada.

### 4.1. Desigualdad finita

Puede usarse cualquier subconjunto $\mathcal Q$ de los primos de la franja. Sean $P_i\subseteq\mathcal Q$ grupos finitos no vacíos que lo cubren, admitiendo solapamientos. En el grupo $i$ se ofrece a $p\in P_i$ una clase $X_{ip}$ en $I$, con resto $z_{ip}$ y peso $0\le \alpha_{ip}\le1$. Los pesos son para el cálculo, siempre se conserva la clase entera. Sea $E$ la media uniforme sobre $I$. Defino
$$
 D_i=\sum_{p\in P_i}\alpha_{ip}1_{X_{ip}},\qquad
 H_i=\min(1,D_i),\qquad W_i=E(D_i-H_i),\qquad W=\sum_i W_i,
$$
$$
 a_i=\sum_{p\in P_i}\alpha_{ip}/p,\quad B=\sum_i a_i,\quad
 c_i=\sum_{p\ \mathrm{que\ eligen}\ i}\alpha_{ip}/p,\qquad C=\sum_i c_i .
$$
Se puede omitir cualquier número de primos en la elección final. Cada uno de los demás elige un solo grupo que lo ofrece. Sea $d$ la fracción de $I$ alcanzada por los elegidos. Para $0\le u\le1$ pongo
$$
 v_i(u)=\int_0^u e^{-a_i t}\,dt,\qquad F=\prod_j(1-v_j H_j),\qquad
 F_{-i}=\prod_{j\ne i}(1-v_j H_j),\quad P=EF,\quad P_i^*=EF_{-i}.
$$
Aquí $v_i\in[0,u]$ y $1-a_i v_i=e^{-a_i u}$ incluso para $a_i=0$. La cantidad que se necesita comprobar antes de elegir es
$$
 \Delta_i(u)=\sum_{p\in P_i}\alpha_{ip}
       \left|E(1_{X_{ip}} F_{-i})-P_i^*/p\right|,\qquad
       \Delta=\int_0^1\sum_i\Delta_i(u)\,du .
$$
Con $g(B)=\int_0^1 e^{-B u}\,du$ y $c_*=\max_i c_i$, se cumple
$$
     \boxed{\quad d\ge C g(B)-(1+c_*/2) W -(1+C+c_*)\Delta .\quad}       \tag{8}
$$

**Prueba.** Escribo $m_i=E(H_i F_{-i})$, $R_i=a_iP_i^*-m_i$. Como $0\le F_{-i}\le1$,
$$
      -\Delta_i\le R_i\le W_i+\Delta_i,\qquad
      P=P_i^*-v_i m_i=e^{-a_i u}P_i^*+v_i R_i.
$$
Derivando se obtiene la identidad exacta
$$
       P'=-\sum_i e^{-a_i u}m_i=-B P+\sum_i R_i,\qquad P(0)=1.           \tag{9}
$$
En efecto $e^{-a_i u}m_i=(1-a_i v_i)m_i=a_i P-R_i$. Integrando con el factor $e^{Bu}$ sale $P(u)\ge e^{-Bu}-\Delta$.

Restrinjo $D_i,H_i$ a los primos que eligen $i$, y denoto los resultados por $D_i',H_i'$. El exceso $E(D_i'-H_i')$ es a lo sumo $W_i$. En cada sitio el peso total que reciben las opciones elegidas satisface
$$
 \int_0^1\sum_i e^{-a_i u}H_i' F_{-i}\,du
       \le \int_0^1-\partial_u F\,du=1-F(1)\le1.
$$
El integrando es no negativo y se anula fuera de la unión elegida. Al tomar la media y usar primero $D_i'$ y luego las discrepancias, resulta
$$
 d\ge\int_0^1\sum_i c_i e^{-a_i u}P_i^*\,du-W-\Delta
   =C\int_0^1 P\,du -\int_0^1\sum_i c_i v_i R_i\,du-W-\Delta.
$$
Basta usar $\int_0^1 v_i\le1/2$ y $R_i\le W_i+\Delta_i$ para obtener (8).

Dos variantes se usarán después.

* Para cualquier $0\le f\le1$ fijo se puede insertar $f$ en todas las medias, sin renormalizar. Se escribe $d_f=E(f1_U)$, $\Delta_f$ para la discrepancia con esas medias y se conserva $W$ como cota del exceso restringido. Ahora $P(0)=Ef$, con lo que
$$
          d_f\ge (Ef) C g(B)-(1+c_*/2) W -(1+C+c_*)\Delta_f .          \tag{8a}
$$
* Con pesos uno, escribo $r=\sum H_i$, $r'=\sum H_i'$, $a_*=\max_i a_i$. Se puede sumar al lado derecho de (8)
$$
              e^{-a_*}E\left[1_{r'>0}\frac{r-r'}r\right] ,            \tag{8b}
$$
tomando cero cuando $r=0$. En cada sitio con $r'>0$ hay $r-r'$ grupos activos sin acierto elegido. Cada uno aporta a la integral no cobrada al menos $e^{-a_*}\int_0^1(1-u)^{r-1}du=e^{-a_*}/r$. Esta cantidad mide la mezcla entre aciertos elegidos y los demás.

### 4.2. Una criba para las pruebas que omiten un grupo

En el cálculo probabilístico se fijan previamente $P_i$. Supongo que cada $p$ figura en a lo sumo $L$ grupos, con $L$ fijo. Cada grupo recibe un dato aleatorio que determina todas sus ofertas y pesos. Puede haber dependencias entre los datos, sujetas a la condición siguiente. Para cada $p\in P_i$ y resto $z$, exijo
$$
 \Pr(z_{ip}=z\mid\text{datos de todos los grupos salvo }i)
                  \le \beta M/p^2                                             \tag{10}
$$
casi seguramente, con $\beta$ determinista. No se condiciona en los demás primos del grupo. La hipótesis se usará primero en $p\le M^b$ con $b<1$. Si las propuestas tienen ley condicional a lo sumo $K/p$ para $K$ fijo, se puede tomar $\beta=K M^{b-1}$. Para acotar las probabilidades llamo $\mathbb E$ a la esperanza sobre esos datos, reservando $E$ para los sitios.

Demuestro uniformemente, sin hipótesis sobre el exceso interno,
$$
                        \mathbb E\Delta^2\ll_L \beta\log(2M).             \tag{11}
$$
Recordemos la criba aditiva elemental. Para $f:I\to\mathbb R$ y $T_{p,z}f=p E(1_{x\equiv z\ (p)}f)$,
$$
      \sum_{p\in\mathcal Q}\frac M{p^3}
             \sum_{z\bmod p}|T_{p,z}f-Ef|^2
                      \ll \log(2M) E f^2 .                             \tag{12}
$$
Para verlo, la contribución de $p$ es $\sum_{k=1}^{p-1}|S(k/p)|^2/(Mp^2)$, con $S(t)=\sum_{x\in I}f(x)e^{2\pi\mathrm i xt}$, por ortogonalidad aditiva. Para $P_0<p\le2P_0$ las frecuencias distintas distan al menos $1/(4P_0^2)$ en el círculo. Tomando intervalos disjuntos de esa longitud alrededor de ellas se mayora cada $|S|^2$ en el centro por su promedio en el intervalo más la integral allí de $2|S'||S|$. Al sumar, Parseval y Cauchy dan $(4P_0^2+4\pi M)\sum_x f(x)^2$. Como $P_0\ge M^{2/3}$ al empezar los bloques en ese extremo, esto da (12) por suma diádica. Se podría quitar el logaritmo usando [B-163 §2](../poisson_altos/informe.md), pero aquí basta la cuenta directa.

Por Cauchy con pesos $1/p$, usando $\sum_i\sum_{p\in P_i}1/p\le L(s+o(1))$, el cuadrado de $\sum_i \Delta_i$ está acotado, salvo constante, por
$$
                  \sum_i\sum_{p\in P_i}p^{-1}
                  |T_{p,z_{ip}}F_{-i}-E F_{-i}|^2 .
$$
Se descartaron los pesos $\alpha_{ip}\le1$. Para cada término $F_{-i}$ está fijada por el condicionamiento de (10), de modo que la esperanza de esta cuenta se mayora por $\beta$ veces la esperanza de
$$
             \sum_i\sum_{p\in P_i}\frac M{p^3}
                    \sum_z|T_{p,z} F_{-i}-E F_{-i}|^2 .                 \tag{13}
$$
La aplicación directa de (12) a cada grupo por separado perdería un factor igual al número de grupos. En (13), **una vez sumado sobre todos los restos**, sustituyo $F_{-i}=F+(F_{-i}-F)$ y pago el doble de los cuadrados. La prueba común $F$ cuesta $O(L\log(2M))$. Las demás pruebas juntas cuestan
$$
  \ll\log(2M)\sum_i E|F_{-i}-F|^2
    \le \log(2M)\,O\left(\sum_i E D_i\right)\ll_L \log(2M).
$$
En efecto $F_{-i}-F=v_i H_i F_{-i}\in[0,H_i]$, y $\sum_i E D_i\le L\sum_{p\in\mathcal Q}(1/p+1/M)$. Esta estimación se hace para cada realización y $u$. Cauchy al integrar en $0\le u\le1$ da (11). No se habría podido condicionar de entrada en una prueba que incluyera las propias ofertas del grupo.

### 4.3. Usar todas las escalas

Supongo que hay exactamente $L$ opciones por primo y que todos los pesos son $1/k$, $k\ge1$ fijo. Sea $W=o(1)$ en probabilidad. Basta que cada grupo tenga a lo sumo $k$ filas por sitio salvo un conjunto de incidencias sobrantes que en total sea $o(M)$. No se restringe la intersección entre grupos distintos. Exijo (10) con $\beta\log M\to0$ solo en cada franja interior fija $p\le M^b$, $b<1$. Entonces, con probabilidad tendente a uno y uniformemente en todas las elecciones enteras finales,
$$
       |U|/M\ge \frac{1-e^{-Ls/k}}L-o(1).                              \tag{14}
$$
En efecto se descarta la cola $p>M^b$ en todas las opciones. El exceso interno no crece, la suma de los pesos recíprocos elegidos es $C=\log(3b/2)/k+o(1)$ y $B=LC$. Al aplicar (8) y (11) a la restricción se obtiene la cota con $\log(3b/2)$ en lugar de $s$. Se manda $b\uparrow1$ después del límite, o se elige una diagonal suficientemente lenta. Todo $o(1)$ en probabilidad en la minoración puede tomarse determinista fuera de un suceso de probabilidad decreciente por diagonalización. El orden de elección final no está restringido.

Con $(L,k)=(6,1)$ se obtiene (7), y con $(3,2)$ queda $(1-(2/3)^{3/2})/3>1/7$. Un grupo puede tener toda su masa en una franja fija o estar repartido sobre muchas escalas. También se permiten grupos minúsculos. Por ejemplo, con desplazamientos comunes independientes y perfiles arbitrarios dentro de cada grupo, un tamaño $o(M/p)$ uniformemente para todos sus primos basta para $k=1$ por la cuenta de parejas y $pq>M$. Con grupos de tamaño mayor puede comprobarse directamente la condición de exceso. Para $k=2$ sirven grupos cuyas filas sean de un centro racional propio con $0<|A_i+B_i x|<M^2$ fuera del cero de la forma y centros independientes entre grupos. La condición (10) se obtiene, por ejemplo, sumando a cada centro un entero uniforme independiente en $[1,M]$. Se debe exigir la altura después de sumar el desplazamiento y la invertibilidad de $B_i$ en los primos del grupo. Los posibles ceros cuestan $O(L\pi(M))$ incidencias.

Si se toma $b=14/15$ y $\beta\le 2 M^{-1/15}$ en ese recorte, el ejemplo de seis opciones con $W=0$ da una estimación con error de potencia para el **número de sistemas descartados**. La cota límite en el recorte es $(1-(5/7)^6)/6>1/7$. Tomando una tolerancia constante menor que el margen en (8) y usando (11), la probabilidad de que exista una elección con $|U|<M/7$ es $O(M^{-1/15}\log M)$ para todo $M$ suficientemente grande. Lo mismo vale si $W$ se acota uniformemente por una cantidad determinista que tienda a cero.

### 4.4. Por qué importa la dependencia

La cantidad $W$ de (8) es interna a las propuestas. El exceso de las clases que se eligen al final puede ser de orden $M$ sin perjudicar (14). La hipótesis (10) se refiere al grupo y admite conocer todas las demás propuestas del mismo grupo una vez revelados dos primos. En [B-163](../poisson_altos/alcance.md) se impone el control condicional primo a primo. A cambio se permiten menús mucho más grandes y se obtiene una ley de Poisson para la selección. Aquí se controla la unión de las filas elegidas permitiendo una dependencia distinta. La construcción del §5 separa ambos regímenes.

Tampoco se puede sustituir (10) por marginales al usar (11). Si cada grupo dispone de una sola etiqueta con una opción, y todas las opciones pasan por un mismo centro uniforme en $I$, se tiene $W=0$. Fuera de ese centro todas las filas son disjuntas. Para $p$ en una franja fija $M^{2/3}<p\le M^b$, $2/3<b<1$, se tiene $E(1_{X_p}F_{-p})=1/p+O(1/M)$ uniformemente en $u$, pues $F_{-p}=1$ fuera del centro sobre $X_p$. Por disjunción exterior,
$E F_{-p}=1-u\log(3b/2)+o(1)$ uniformemente, usando $v_j=u+O(1/j)$ para el grupo del primo $j$ y el redondeo total $O(\pi(M^b)/M)$. En este recorte $\Delta\to\tfrac12\log^2(3b/2)>0$. La unión misma es grande. Lo que falla es la estimación de la discrepancia con solo las marginales.

### 4.5. Cuántos sistemas pueden tener discrepancia fija

Cuando ningún grupo lleva mucha masa, la probabilidad excepcional real admite una cota mucho menor que la de (11). Esta mejora permitirá **dar una lista de tamaño potencia a cada grupo y dejar también la elección en esa lista para el final**. Pongo
$$
      w=\max_i\sum_{p\in P_i}(2/p+1/M).
$$
Supongo (10) con $\beta\le M^{-\kappa}$, para $\kappa>0$ fijo. Para todo $\delta>0$ fijo hay $c=c(L,\delta,\kappa)>0$ tal que, para $M$ suficientemente grande,
$$
                     \Pr(\Delta\ge\delta)\le M^{-c/w}.                 \tag{15}
$$
Se pueden usar todos los primos para los que rija la hipótesis a la vez. No se presupone que los $P_i$ sean disjuntos, ni se impone una cota al número de grupos.

**Retirar varios grupos a la vez.** Fijo primero las propuestas sin hipótesis alguna. Para un conjunto $S$ de índices escribo $F_{-S}=\prod_{j\notin S}(1-v_j H_j)$ y
$$
 \Lambda_S=\sum_{i\in S}Y_i,\qquad
 Y_i=\int_0^1\sum_{p\in P_i}\alpha_{ip}
       |E(1_{X_{ip}}F_{-S})-(EF_{-S})/p|\,du .
$$
Se tiene $0\le Y_i\le\sum_{p\in P_i}(2/p+1/M)$ y $0\le\Lambda_S\le A=3L$ para $M$ grande. Sortéense los índices de $S$ de modo independiente con probabilidad $\tau$. Para $i\in S$ la diferencia $F_{-S}-F_{-i}$ es no negativa. Poniendo $b_j=v_jH_j\in[0,1]$ punto por punto, su esperanza condicional es a lo sumo $\tau$ pues
$$
 \prod_{j\ne i}(1-b_j+\tau b_j)-\prod_{j\ne i}(1-b_j)\le\tau .
$$
Al expandir el primer producto quedan los términos con al menos un factor $\tau b_j$, acotados por $\tau$ tras sacar una de las potencias de $\tau$ y reemplazar las demás por uno. El error en cada valor absoluto se estima por triangular con $E(D_i(F_{-S}-F_{-i}))+a_i E(F_{-S}-F_{-i})$ al sumar sobre $p$. Por tanto
$$
                   \mathbb E_S\Lambda_S\ge \tau\Delta-A\tau^2.         \tag{16}
$$
Para $0<\delta\le A$ tomo $\tau=\delta/(2A)$ y $h=\delta^2/(8A)$. Si $\Delta\ge\delta$, una fracción de probabilidad al menos $h/A$ de los $S$ da $\Lambda_S\ge h$. Para $\delta>A$ basta la cota trivial de $\Delta$.

**Control para un conjunto fijo.** Ahora fijo $S$ y condiciono en los datos de su complemento. En $Y_i$ la función $f=F_{-S}$ es común y queda fijada para todo $u$. Con todos los grupos salvo $i$ revelados, aun descartando $\alpha_{ip}\le1$, su esperanza condicional no supera
$$
  b_i^*=\int_0^1\sum_{p\in P_i}\frac1p
       \left(\frac{\beta M}{p^2}\sum_z|T_{p,z}f-E f|^2\right)^{1/2}du.
$$
Esta cota depende solo del complemento de $S$. La suma $\sum_{i\in S}b_i^*\ll_L\sqrt{\beta\log(2M)}$ sale de (12) y Cauchy con pesos $1/p$. Para $\lambda>0$, la cuerda en $[0,w]$ acota $e^{\lambda Y_i/w}$ por $1+(e^\lambda-1)Y_i/w$. Como los $Y_j$ con $j\in S$, $j\ne i$, no usan el dato de $i$, se puede integrar un factor tras otro con la cota condicional. No hace falta independencia adicional. Se obtiene
$$
       \Pr(\Lambda_S\ge h)\le
       \exp\left(\frac{-\lambda h+
                   O_L((e^\lambda-1)\sqrt{\beta\log(2M)})}w\right).
$$
Tomo $\lambda=(\kappa/4)\log M$. El segundo término del numerador tiende a cero. Integrar en $S$ y aplicar (16) da (15), absorbiendo el factor fijo $A/h$ y usando $w\le A$. Se evita así pagar por los $2^{\#\{i\}}$ posibles complementos o por los repartos finales de los primos.

Todo el argumento de (15) vale para $\Delta_f$ de (8a), sustituyendo las pruebas por $f F_{-S}$, con $0\le f\le1$ fijada. Vale asimismo con la discrepancia puntual en $u=0$ en lugar de la integrada. En ambos casos las cotas son uniformes en la prueba fija. Para tratar muchas pruebas a la vez habrá que pagar su número o fijarlas antes de condicionar.

## 5. Una construcción de prueba con periodos no comunes

Para $j=1,\ldots,6$, sea $Q_j$ la primera potencia de $2,3,5,7,11,13$, respectivamente, mayor o igual que $R=M^{1/4}$. Estos seis enteros tienen mínimo común múltiplo $\asymp M^{3/2}$. En el reparto $j$ se agrupan los primos por su residuo $r$ módulo $Q_j$. A cada grupo se le da un centro $A_{j,r}\in[1,M]\cap\mathbb Z$. Así una elección final tiene la forma
$$
        z_p\equiv A_{j(p),\,p\bmod Q_{j(p)}}\pmod p ,
            \qquad j(p)\in\{1,\dots,6\}.                              \tag{17}
$$
Aquí los periodos actúan sobre la **etiqueta**, no sobre los sitios. Cada primo puede escoger su reparto de manera arbitraria viendo todos los demás datos. El presupuesto de grupos es $O(R)$, con $R\to\infty$. No se traslada la unión obtenida.

**Proposición.** Para cada grupo se puede fijar de antemano cualquier conjunto de al menos $M^{29/30}$ centros en $I$. En el producto de esos conjuntos, fuera de una fracción $\le M^{-c_0 R}$ de los vectores, **todas** las elecciones de (17) cumplen $|U|\ge M/7$, con $c_0>0$ absoluto y $M$ suficientemente grande. Es más, existe $\eta>0$ absoluto tal que si en cada grupo se sortean independientemente $\lfloor M^\eta\rfloor$ centros de su conjunto con reposición, con probabilidad tendente a uno se cumple lo siguiente. Se puede seleccionar cualquier centro de cada grupo, y posteriormente cualquier reparto en cada primo, manteniendo $|U|\ge M/7$ en todos los casos.

**Demostración.** En el producto uniforme de los conjuntos, cada resto de $p$ tiene probabilidad condicional a lo sumo $(1+M/p)M^{-29/30}\le 2 M^{1/30}/p$. Recorto en $p\le M^{14/15}$, como en §4.3. Entonces $\beta\le 2 M^{-1/30}$ y puede tomarse $\kappa=1/31$ eventualmente. Uso $\alpha_{ip}=1$. Cada grupo tiene filas disjuntas salvo su propio centro, de coste total $W\le6\pi(M)/M=o(1)$ al sumar. Bastará con (15) y $w\ll1/R$, porque el margen en el recorte es una constante estricta. Al reponer los primos altos la unión solo crece.

Para comprobar $w\ll1/R$ incluyo la estimación de primos en progresiones necesaria. Es el argumento de [B-163 §2.1](../poisson_altos/informe.md) con módulo potencia de primo. En $P_0<p\le2P_0$, $P_0\ge M^{2/3}$, al imponer $p\equiv r\bmod Q_j$ quedan índices en un intervalo de $H\asymp P_0/Q_j$ enteros. Una clase no invertible no aporta primos. Llamo $m$ al número de índices primos y $S(t)$ a la suma de $e^{2\pi\mathrm i l t}$ sobre esos índices $l$, trasladados al intervalo $[1,H]$. Para cada $d\le\sqrt H$ libre de cuadrados y coprimo con $Q_j$ hay un índice $l_0\bmod d$ en que la forma lineal del primo es múltiplo de $d$. Todos los $l-l_0$ contados son coprimos con $d$, pues $p>\sqrt H$. Por el resto chino,
$$
      \sum_{a\bmod d,\ (a,d)=1}S(a/d)e^{-2\pi\mathrm i a l_0/d}
                     =m\,\mu(d),
$$
con $\mu$ la función de Möbius, ya que cada componente prima da $-1$. Cada $d$ aporta al menos $m^2/\varphi(d)$ a la suma de cuadrados, por Cauchy. Todas las fracciones reducidas se separan por $1/H$, luego la misma prueba de Parseval de (12) acota su suma por $(1+4\pi) Hm$. La suma de $1/\varphi(d)$ sobre esos $d$ es al menos la suma de $1/l$ para $l\le\sqrt H$ coprimos con $Q_j$, agrupando por el radical y completando las series geométricas. Esta última suma es $\gg\log H$ porque solo se excluyen los múltiplos de un primo. Resulta $m\ll P_0/(R\log M)$. Al sumar sobre los $O(\log M)$ bloques diádicos se obtiene la cota de $w$.

Esto prueba la primera afirmación. Para la segunda, si hay $r_0\le C_0 R$ grupos, se ensayan a lo sumo $M^{\eta C_0 R}$ vectores de índices de lista. Cada uno tiene ley producto. Basta $\eta<c_0/(2C_0)$ por la cota de la unión. Se puede pedir además $\eta<1/100$ y que no se repita ningún centro en cada lista, con pérdida de probabilidad $O(R M^{2\eta-29/30})$. El centro de un grupo se selecciona una sola vez. No se permiten elecciones distintas de su lista para dos primos que usan ese mismo grupo.

### 5.1. Separación de los antecedentes

* Las filas de B-336 §5.2 con uno o dos centros fijos dan la cota por conteo directo. La prueba de (1) trata el primer caso donde esa cuenta se queda corta. En (17) el número de centros puede crecer como potencia, incluso imponiendo que todos sean diferentes.
* La ley de [B-163](../poisson_altos/alcance.md) no se aplica a los menús de (17), ni exponiéndolos en otro orden fijo. Se pueden mostrar sin etiquetas los restos posibles en cada primo. Tras ver los de dos primos anteriores de un mismo grupo, la lista de posibles centros de este grupo tiene a lo sumo $(6\lfloor M^\eta\rfloor)^2$ elementos, porque el producto de esos dos primos supera $M$ y cada par de restos permite a lo sumo un centro en $I$. Todo menú posterior de ese grupo contiene un resto procedente de la lista. Algún resto tiene entonces probabilidad condicional de inclusión al menos $1/(36M^{2\eta})$. Esto supera $M/p^2\le M^{-1/3}$. Las dos primeras etiquetas de cada grupo del primer reparto solo cuestan $O(R M^{-2/3})$ de masa recíproca. El mismo argumento funciona si hay un solo centro por grupo y $\eta=0$.
* El mecanismo de (17) no da periodos de sitios como los de [B-338](../filas_periodicas/alcance.md). Incluso los periodos de etiquetas tienen producto mayor que $M$. A diferencia del ensayo de [B-339](../union_escalas/alcance.md), el número de clases **conservadas** en cada primo es uno, y en el modelo sin listas el número siquiera ofrecido es seis. En [B-333](../rectas_digitos/informe.md) el rango estable de §8.3 requiere el extremo superior $b\le2/3$. Los tests de [B-330](../vecinos_fijos/informe.md) con filas señaladas son en otra franja y se refieren a los compañeros comunes. Estas comparaciones no usan aquellos resultados como premisas.

### 5.2. Ni las listas de B-324 dan cuenta de esta familia

En el sorteo con listas de §5, con probabilidad tendente a uno y para **toda** selección posterior, la masa explicada por las listas de [B-324 §§2, 7 y 8](../descuento_general/informe.md) con sus parámetros y presupuestos fijos es $o(1)$. Esta afirmación se refiere solo a los primos del cubo. Adopto de [B-330 §6.3](../vecinos_fijos/informe.md) el recuento de patrones de suelos en dos parámetros. Aquí los sorteos independientes están en los grupos y cada uno puede explicar muchas etiquetas.

En efecto, para cubrir las posibles entradas de fase real basta considerar $\lfloor c+\theta p\rfloor\bmod p$ con $|c|\le M^2$, $0\le\theta<1$, admitiendo, a la vez en cada $p$, todos los errores enteros de módulo $\le M^{1/200}$. Hay solo una cantidad polinómica de patrones, pues los suelos son constantes sobre cada cara del arreglo de rectas $c+\theta p=k$, $|k|\le 2M^2+2$, y al añadir cada recta se tienen a lo sumo tantos cortes como rectas anteriores, aparte de los bordes de la región. Se cuentan caras de todas las dimensiones. También hay polinómicamente muchos centros racionales de §2, por (4) de B-324, con numerador de módulo $\le M^3$ y denominador $\le M$ eventualmente. Se omiten los primos para los que la reducción del centro no esté definida. Para un patrón fijo, marco un grupo si en algún primo de ese grupo alguno de sus centros sorteados ofrece alguno de los restos del patrón. Las marcas son independientes entre grupos. La suma de sus esperanzas es, por la cota condicional de §5 y unión,
$$
      \ll M^{\eta+1/30+1/200}\sum_{N^2<p\le M}1/p=o(M^{1/20}).
$$
Como $\eta<1/100$, la desigualdad es estricta en exponentes. Para la cuenta $Z$ de grupos marcados se tiene $\mathbb E e^Z\le\exp((e-1)\mathbb E Z)$ por independencia. Así $Z\le M^{1/20}$ simultáneamente para todos los patrones con probabilidad tendente a uno.

Sea ahora una entrada en una escala $[P,2P]$ con intervalo de longitud a lo sumo $\rho P$ y módulo $r$, con los mínimos de $\rho$ exigidos por B-324. En §7 se toma $r=\rho=1$. Cada grupo marcado permite a lo sumo $1+\rho P/R$ etiquetas de ese intervalo por su periodo, incluso omitiendo la restricción módulo $r$ de la entrada. Se tiene $r\le M^{1/6}$ y $\rho P/r\gg M^{1/3}$ para toda entrada aplicable. En §2 de B-324 la franja $(M^a,M^b]$ tiene que satisfacer $b>2/3$ para tocar el cubo. Por tanto sus parámetros $\eta_0,\lambda$ satisfacen $\eta_0+\lambda<(1-b)/2<1/6$ y $\rho P/r\ge M^{a-\eta_0-\lambda}$ con $a>1/2$. En §§7–8 basta $P>M^{2/3}/2$ y, en §8.4, $r\le M^{\sigma/20}$, $\rho\ge M^{-\sigma/10}$ con los pequeños exponentes de allí. En consecuencia la masa recíproca explicable por la entrada es
$$
      \le M^{1/20}(1/P+\rho/R)
      \ll M^{-1/30}\,\frac{\rho}{\varphi(r)} .
$$
Al multiplicar por los pesos y sumar, el coste $O(\log M)$ deja $o(1)$. Se admiten listas elegidas al final y la truncación de sus masas. La conclusión coexiste con todas las garantías de §5 porque ambas probabilidades tienden a uno. Aquí se separan las hipótesis de las listas, sin recurrir a la criba para los centros de B-324.

## 6. ¿Se puede sustituir seis por siete?

Con $L=7$ la cota de (14) para $k=1$ baja estrictamente de $1/7$. Pruebo que se pierde la séptima parte en un modelo de conjuntos que conserva las longitudes enteras de las clases, una sola selección por primo, la disjunción de opciones del mismo primo, la coincidencia de dos filas de primos distintos a lo sumo una vez, $W=0$ y $\Delta=o(1)$. Más generalmente se alcanza el lado derecho de (14) con $k=1$ para cada $L$ fijo. **Los conjuntos del ejemplo no tienen por qué ser progresiones.** Esto descarta reemplazar el uso aritmético posterior por un argumento basado exclusivamente en esos datos. No refuta la hipótesis auxiliar. En el modelo se usan las definiciones de §4.1 con $1_{X_{ip}}$ para los conjuntos ofrecidos.

Ordeno los primos de la franja y los divido en bloques de $L$ sucesivos, reservando menos de $L$ etiquetas finales. En cada bloque creo $L$ grupos idénticos en etiquetas, con una etiqueta designada distinta $p_i$ en cada grupo $i$. Las opciones que se eligen son exactamente las designadas, de modo que cada primo elige una sola. Pongo $a_i=\sum_{p\in P_i}1/p$ y todos los pesos a uno.

En cada sitio $x$, independientemente de los otros sitios, sorteo una uniforme $T\in[0,1)$ y, con independencia de ella, indicadores $H_i$ independientes de medias $a_i$. Si $H_i=0$ no hay acierto en el grupo. Si $H_i=1$ la etiqueta que acierta se obtiene con la misma $T$ en todos los grupos. Se parte $[0,1)$ en intervalos de longitudes $1/(p a_i)$ para $p\in P_i$, poniendo la designada en primer lugar. Se marca la etiqueta del intervalo que contiene a $T$. Así cada $X_{ip}$ tiene probabilidad $1/p$ por sitio y $D_i=H_i$, de modo que $W=0$. El acierto de $X_{ip}$ es independiente de los indicadores $H_j$ de todos los otros grupos juntos, aunque puede depender de sus etiquetas.

Si la designada se marcara cuando $H_i=1$ y $T<1/L$, la probabilidad de unión de las elegidas sería $(1-\prod_i(1-a_i))/L$. Al usar los umbrales verdaderos la diferencia se acota por
$$
     \sum_i |1/p_i-a_i/L|
        \le L\sum_{\mathrm{bloques}}(1/p_{\min}-1/p_{\max})\le L/N^2
$$
por telescopaje de recíprocos decrecientes. Como $\sum a_i=Ls+o(1)$ y $\max a_i\le L/N^2$, la probabilidad de unión tiende a $(1-e^{-Ls})/L$. Los sitios vacíos de todas las ofertas tienen probabilidad límite $e^{-Ls}>0$. Las dos fracciones reales se concentran por independencia entre sitios y varianza $O(1/M)$.

Para cada $u$ y $i,p$, las variables $(1_{X_{ip}}-1/p)F_{-i}$ de los distintos sitios son independientes, centradas y tienen segundo momento $\le1/p$. Así
$$
      \mathbb E\Delta\le\sum_{i,p}1/\sqrt{M p}=O_L(1/\sqrt{\log M})
$$
por Cauchy, $\pi(M)\ll M/\log M$ y la suma recíproca. La desviación total de los tamaños respecto a $\lfloor M/p\rfloor$ es en esperanza a lo sumo $\sum_{i,p}(1+\sqrt{M/p})=o(M)$. Además el número esperado de pares de sitios con dos grupos distintos que aciertan en ambos, contando por pareja de grupos, no pasa de
$$
          M^2\Big(\sum_i a_i^2\Big)^2=O_L(M^{2/3}) .
$$
Aquí se usa independencia de los $H_i$ y de los sitios. Además, el número esperado de sitios donde aciertan dos grupos de un mismo bloque es $O_L(M\sum_i a_i^2)=O_L(M^{1/3})$, ya que cada grupo tiene a lo sumo $L-1$ compañeros de bloque de igual masa. Finalmente $\mathbb E E(\sum_i H_i)^2\ll_L 1$. Por Markov se puede fijar una realización con las dos fracciones indicadas, $\Delta=o(1)$, desviación total y ambas cuentas de conflictos $o(M)$ y $E(\sum_i H_i)^2=O_L(1)$. Para esta última basta una constante suficientemente grande, pues las demás condiciones tienen probabilidad tendente a uno.

Borro todas las incidencias de los sitios de algún par contado y de todo sitio con dos grupos activos del mismo bloque. Son $o(M)$ sitios y $o(M)$ incidencias por Cauchy y la cota cuadrática. Recorto las filas aún demasiado grandes y relleno las otras hasta $\lfloor M/p\rfloor$ con sitios inicialmente vacíos, uno nuevo por incidencia. Las etiquetas reservadas también reciben $L$ opciones de esos tamaños en grupos de una etiqueta, con sitios privados. Todo cuesta $o(M)$ incidencias y hay sitios de sobra. Quedan exactamente las longitudes indicadas, posibles para clases reales, las opciones de cada primo son disjuntas y ni dos grupos ni dos filas comparten más de un sitio. La unión elegida cambia en $o(M)$ puntos. Sigue valiendo $W=0$ y $\Delta=o(1)$. En efecto, fuera del conjunto de sitios editados las pruebas antiguas y los indicadores se conservan. En los sitios editados la suma de las incidencias antiguas es $o(M)$ por Cauchy, y la de las nuevas también. El término de las medias de las pruebas cuesta a lo sumo la fracción de sitios editados por $\sum a_i=O_L(1)$, y las filas nuevas cuestan $o(1)$ de masa. Se obtiene el ejemplo anunciado.

En particular, en ese ejemplo el término de mezcla de (8b) tiende a cero. Antes de las ediciones, salvo $o(1)$ de los sitios en media, todos los indicadores de designadas coinciden con $H_i1_{T<1/L}$ por la cota telescópica. Las ediciones afectan a $o(M)$ sitios. Para $L=7$, $W+\Delta=o(1)$ y $a_*=o(1)$ bastaría asegurar una media de mezcla al menos $(2/3)^7/7-o(1)$ para recuperar la séptima parte. En el siguiente ensayo se evita esa hipótesis utilizando pruebas que comparan una escala con la unión elegida en las anteriores.

## 7. Muchas escalas y periodos no comunes

Se puede superar la barrera de §6 si los periodos en las etiquetas se ajustan a las escalas. Los certificados de (8a) deben valer en cada escala también al restringir a los sitios que quedaron libres, **cualquiera que fuese la elección anterior**. Esto exige controlar pruebas más numerosas. La estimación exponencial de §4.5 importa aquí aunque la conclusión solo pida probabilidad tendente a uno.

### 7.1. Cualquier número fijo de repartos, con listas de centros de tamaño potencia

Fijo cualquier entero $L\ge 2$. Sean
$$
     t_j=(2/3)e^{js/L}\quad (0\le j\le L),\qquad
     P_j=M^{t_{j-1}}\quad(1\le j\le L).
$$
En la banda $P_j<p\le M^{t_j}$ hago $L$ repartos. En el reparto $\ell$ agrupo por restos de $p$ módulo $Q_{j,\ell}$, la primera potencia del $\ell$-ésimo primo que sea al menos $P_j$. Los grupos de bandas distintas se mantienen separados. En cada grupo no vacío se sortean independientemente $\lfloor M^\eta\rfloor$ centros uniformes en $I$ con reposición, con un $\eta=\eta(L)>0$ suficientemente pequeño. Un centro da una clase en todos los primos del grupo. Después de ver todo se puede escoger **un centro por grupo** y **un reparto por primo**. Los dos repartos de periodos menores ya tienen mínimo común múltiplo mayor que $M$ en cada banda.

**Afirmación.** Fuera de una fracción de sorteos $\le M^{-c_L M^{2/3}}$, toda elección final cumple $|U|\ge M/7$ para $M$ grande. Basta usar solo los primos en las franjas centrales
$$
              t_{j-1}e^{s/(4L)}<\log_M p\le t_j e^{-s/(4L)}.         \tag{18}
$$
La anchura fija omitida ayuda a que el número de centros por grupo pueda crecer como potencia. En (18) casi toda la masa procede de grupos con un número de primos también al menos una potencia de $M$. En efecto hay $O_L(P_j)$ grupos por banda y $p\ge P_j M^{\gamma}$ en ella, con $\gamma=\gamma(L)>0$. Los grupos con menos de $M^{\gamma/2}$ etiquetas cuestan $O_L(M^{-\gamma/2})$ de masa en total.

**Prueba.** En la banda $j$ fijo primero un índice de lista por grupo y pongo los pesos a uno en (18). Sólo se usan estos centros. La cota (10) vale con $\beta\le2M^{-\gamma}$, disminuyendo $\gamma$ para que todos los exponentes usados sean menores que $1-\gamma$. Se tiene $W\le L\pi(M)/M=o(1)$. Como $Q_{j,\ell}\asymp_L P_j$ y los primos retenidos superan el periodo por una potencia de $M$, el argumento de progresiones de §5 da $w\ll_L1/P_j$. La longitud $H$ de aquel argumento cumple ahora $\log H\gg_L\log M$. Se conservan las potencias de un solo primo por periodo.

Condiciono en todos los datos de las bandas anteriores. La indicadora $f$ de los sitios aún libres para una elección anterior fija ya no depende de la banda $j$. Uso (8a) y (15) con una tolerancia constante $\delta>0$. Para esta prueba y los índices de lista fijados la probabilidad de $\Delta_f>\delta$ es $\le M^{-c P_j}$ para cierto $c=c(L,\delta)>0$. Hay a lo sumo $(L M^\eta)^{\pi(P_j)}=\exp(O_L(P_j))$ elecciones anteriores si $\eta\le1$. En la banda actual hay a lo sumo $M^{C_L\eta P_j}$ vectores de índices, pues los módulos son $O_L(P_j)$. No se paga por las elecciones de reparto de los primos de la banda actual. Tomando $\eta<c/(2C_L)$, fuera de una fracción $\le M^{-c_L M^{2/3}}$ de todos los sorteos se tienen a la vez los controles para todas las bandas y elecciones. La estimación condicional permite promediar en las bandas anteriores.

En cada banda, con los primos centrales, $C=s/(2L)+o(1)$ y $B=LC$. Si $u_{j-1}$ es la fracción libre al comenzar, (8a) da
$$
 u_j\le u_{j-1}\left(1-\frac{1-e^{-s/2}}L\right)+O_L(\delta)+o(1).
$$
Así, salvo el error $O_L(\delta)+o(1)$, la unión alcanza al menos
$$
    1-\left(1-\frac{1-\sqrt{2/3}}L\right)^L
        \ge 1-\exp(-(1-\sqrt{2/3}))>1/7 .                              \tag{19}
$$
Para la desigualdad estricta basta $1-\sqrt{2/3}>1/6$ y $e^x\ge1+x$. Se elige primero $\delta$ según el margen, luego $\eta$. Al reponer las demás clases la unión solo crece. Se permite que las elecciones anteriores se hayan tomado viendo todas las bandas futuras.

### 7.2. Un número creciente de repartos

Con una sola propuesta de centro por grupo se puede además utilizar la franja completa y obtener una ley simultánea. Sea
$$
  2\le L=L(M)=o\big(\log M/\log\log M\big).
$$
Escojo un entero $k=k(M)$ con $L=o(k)$ y $k=o(\log M/\log\log M)$, por ejemplo redondeando $\sqrt{L\log M/\log\log M}$. Ahora $t_j=(2/3)e^{js/k}$, $P_j=M^{t_{j-1}}$, $1\le j\le k$. En $P_j<p\le M^{t_j}$ se usan los $L$ periodos
$$
                   Q_{j,\ell}=\lceil P_j\rceil+\ell
                        \qquad (1\le \ell\le L).                      \tag{20}
$$
Dos cualesquiera tienen mínimo común múltiplo $\ge P_j^2/L>M$ al dividir su máximo común divisor la diferencia. Agrupo de nuevo por el resto de $p$ en cada reparto y banda. A cada grupo se le da un centro uniforme e independiente en $I$. Se muestra todo y se permite omitir cualquier número de primos y elegir un reparto arbitrario en cada uno de los demás.

**Proposición.** Para el conjunto elegido $\mathcal C$, sea $D$ el número de aciertos en un sitio uniforme y $s_{\mathcal C}=\sum_{p\in\mathcal C}1/p$. Se cumple
$$
 \max_{\mathcal C,\ \mathrm{elecciones}}
 \big\|\mathcal L(D)-\operatorname{Pois}(s_{\mathcal C})\big\|_1
                      \ \longrightarrow\ 0\quad\text{en probabilidad}. \tag{21}
$$
La norma suma las diferencias absolutas entre masas. En particular para la franja completa **todas** las uniones tienen densidad $1/3+o(1)$ fuera de una fracción decreciente de los sistemas de centros. Es una conclusión sobre el experimento de (20), sin restricción de computabilidad de las decisiones finales.

**Prueba de los controles simultáneos.** Recorto primero en $p\le M^b$, $2/3<b<1$ fijo. Las bandas vacías se omiten. En cada banda $j$ las ofertas son las de la parte recortada, con pesos uno. Escribo $P_0=P_j$ localmente. Para la estimación (15) hay que cuidar la dependencia en $L,k$. La masa recíproca de los primos de la banda es a lo sumo $s/k+O(1/\log M)$. Por tanto
$$
  B=O(L/k),\quad W\le L\pi(M^b)/M,\quad
  \sum_i\sum_{p\in P_i}(2/p+1/M)\le A_0,\quad
  w\ll \frac{\log M}{kP_0},                                         \tag{22}
$$
donde $A_0$ es una constante absoluta grande y $P_i$ en la suma designa los grupos de §4. Para la última cuenta se suman los recíprocos incluso sobre los enteros de una progresión de paso $\ge P_0$ en la banda. El primer término cuesta $1/P_0$ y el resto a lo sumo $\log(M^{t_j}/P_0)/P_0$. También $1/M\le1/p$. Aquí no hace falta que el periodo sea una potencia de primo.

Fijo $0<\epsilon<1$ y tomo $\delta=\epsilon/k$. Para $0\le f\le1$ fijada, ambas discrepancias, la integral $\Delta_f$ y la puntual en $u=0$, superan individualmente $\delta$ con probabilidad a lo sumo
$$
                       \exp(-c_{b,\epsilon}P_0/k).                    \tag{23}
$$
En efecto, en (16) se usa $A=A_0$ y $h=\delta^2/(8A_0)$. En la prueba para un conjunto fijo de grupos, Cauchy y (12) dan ahora $\sum b_i^*\ll\sqrt{A_0 L\beta\log(2M)}$ con $\beta\le2 M^{b-1}$. Para $\lambda=(1-b)(\log M)/4$ el error del numerador es $o(1/k^2)$, pues $k,L\ll\log M$. El término negativo es $-\lambda h$ y al dividir por $w$ tiene módulo al menos una constante positiva por $P_0/k$ según (22). El factor $A_0/h=O_\epsilon(k^2)$ se absorbe en el exponente. Esto prueba (23) sin invocar constantes de (15) para parámetros variables.

Condiciono en todas las bandas anteriores. Para cada elección previa, sea $D_0$ su grado. Uso de pruebas todas las indicadoras $f=1_{\{D_0\in J\}}$ con $J\subseteq\{0,\ldots,\pi(P_0)\}$, incluida la constante uno. Hay a lo sumo
$$
  (L+1)^{\pi(P_0)}\,2^{1+\pi(P_0)}
      = \exp\big(O(P_0\log(2L)/\log M)\big)
      = \exp(o(P_0/k))
$$
pruebas, también contando todas las elecciones previas. En las dos últimas expresiones se usa $P_0\ge M^{2/3}$ y $k\log(2L)=o(\log M)$. Por (23) y unión, con probabilidad tendente a uno ambas discrepancias son $\le\epsilon/k$ simultáneamente en todos los casos y bandas. El número $k$ de bandas se absorbe pues $P_0/k\gg M^{2/3}/\log M$.

**Paso a la ley.** En la banda actual llámese $V$ al grado elegido y $C$ a la masa recíproca elegida de §4.1. Siempre $0\le C=O(1/k)$, incluso con omisiones. La discrepancia puntual implica
$$
           |E(fV)-C Ef|\le \epsilon/k
$$
en todas las pruebas anteriores a la vez, ya que el valor absoluto se sumó por cada oferta. Por (8) para $f=1$, $g(B)\ge1-B/2$ y el redondeo de $EV$, se tiene
$$
       E(V-1)_+= EV-\Pr_I(V>0)
             \ll C B+\epsilon/k+(L+1)\pi(M^b)/M,                       \tag{24}
$$
con $\Pr_I$ referida a los sitios.

Para toda indicadora $h_0$ en los enteros no negativos, reemplazo $h_0(D_0+V)$ por
$$
     h_0(D_0)+V\big(h_0(D_0+1)-h_0(D_0)\big)
$$
con error puntual $\le 2(V-1)_+$. En la media se puede reemplazar $V$ en esta expresión por $C$ con coste $\le2\epsilon/k$ usando dos pruebas. El resultado es la media que se tendría añadiendo al grado anterior una Bernoulli independiente de parámetro $C$. La variación total, supremo de las diferencias sobre conjuntos, está pues acotada en este paso por el lado derecho de (24) con constante absoluta. Añadir una Poisson independiente de media $C$ en lugar de la Bernoulli cuesta $O(C^2)$ en la misma distancia, por comparación de las masas en cero, uno y la cola. Esta distancia no aumenta al convolucionar con una ley de probabilidad, por promedio de traslaciones. Las Poisson independientes suman una Poisson de la media total por producto de sus series generadoras. Al sumar los errores de los pasos se obtiene, simultáneamente,
$$
      O\big(L/k+\epsilon+1/k+k(L+1)\pi(M^b)/M\big)=O(\epsilon)+o(1).
$$
Se usó $\sum_j C=O(1)$, escribiendo $C$ para el valor local de cada paso. Esto vale para cada elección final incluso si usa datos futuros. La norma uno es el doble de la variación total. Reponer los primos de la cola afecta a una fracción de sitios $\le-\log b+o(1)$ y cambia la media de Poisson en no más de esa cantidad, lo que cuesta a lo sumo lo mismo en variación total por acoplamiento con otra Poisson. Mandar $\epsilon\downarrow0$, $b\uparrow1$ demuestra (21).

### 7.3. Alcance de las dependencias

En (20) la obstrucción condicional de §5.1 vuelve a valer para casi toda la masa en cualquier orden de exposición. En una banda solo hay que descontar los dos primeros primos de cada grupo del primer reparto. Hasta $P_j(\log M)^2$ la masa de **todos** los primos de la banda cuesta $O(\log\log M/\log M)$, y por encima los $O(P_j)$ descartados cuestan $O(1/\log^2 M)$. La suma en $k$ es $o(1)$. En los restantes, ver dos menús anteriores del grupo deja a lo sumo $L^2$ centros candidatos a uno de los restos ofrecidos, así que algún resto tiene probabilidad condicional de inclusión al menos $1/L^2\gg M^{-1/3}$ con cociente divergente. Para §7.1 se usa en las franjas centrales $L^2 M^{2\eta}$ en vez de $L^2$, imponiendo también $\eta<1/100$. Retener solo las dos primeras etiquetas de cada grupo del primer reparto pierde casi toda la masa. Así se cubren dependencias para las que el supuesto por primo de B-163 falla.

La elección de las escalas no exige ningún supuesto de distribución de las clases que se conserven al final. Sí depende de que, antes de esa elección, las pruebas de las bandas posteriores se controlen para cualquier máscara construida en las anteriores. Con periodos mucho menores que el extremo inferior de la banda las cuentas de (23) pueden perder frente al número de esas máscaras. Ni el sorteo común de §6 ni las clases libres del problema tienen por qué dar esos controles.

## 8. Menús correlacionados de tamaño proporcional a la longitud de cada fila

Ahora se puede elegir el centro **por primo** incluso dentro del mismo grupo. El procedimiento de (8) cobraría demasiadas propuestas. En cambio se puede predecir la lista de las clases que dan muchas parejas en cada escala mediante una palabra corta. Adapto el método de representantes de [B-163 §§2–5](../poisson_altos/informe.md). Cambian la unidad de exposición, el tamaño de los menús y la comparación entre los representantes de escalas distintas. Para dar una constante fija en la hipótesis probabilística explicito todas las constantes que multiplican al segundo momento.

### 8.1. Hipótesis y conclusión

Sea $H=\log M$, $k=\lfloor H^{1/4}\rfloor$, $t_j=2/3+j/(3k)$ para $0\le j\le k$. Trabajo en las bandas
$$
     P_j=M^{t_{j-1}},\qquad \mathcal B_j=\{p\text{ primo}:P_j H^{20}<p\le M^{t_j}\},
              \quad 1\le j<k,\qquad Q=M^{t_{k-1}} .
$$
Por §1.1 las etiquetas omitidas cuestan $O(k\log H/H+1/k)=o(1)$ de masa recíproca. También cuestan $o(M)$ incidencias, incluso asignándoles clases libres. Si una banda quedara vacía se la omitiría en lo que sigue. Los grupos $G_i$ son fijos, cada uno dentro de una banda, y pueden solaparse. Pido
$$
       w_j=\max_{G_i\subseteq\mathcal B_j}\sum_{p\in G_i}1/p
                  \ \ll\ 1/(P_j H^9).                                      \tag{25}
$$
Se usan familias finitas, con grupos no vacíos que cubren las bandas. Cada grupo recibe un dato aleatorio que por sí solo determina sus menús de restos $\mathcal M_{ip}$ para $p\in G_i$. El menú de $p$ es la unión de todos los que lo ofrecen. Para constantes deterministas $\beta_{ip}\ge0$ exijo casi seguramente para cada $z\bmod p$
$$
 \Pr(z\in\mathcal M_{ip}\mid\text{datos de todos los demás grupos})
      \le\beta_{ip} M/p^2,\qquad
 \max_p\sum_{i:p\in G_i}\beta_{ip}\le\beta .                             \tag{26}
$$
No se condiciona en los demás menús del propio grupo. Distintos grupos pueden usar datos independientes, aunque basta (26).

**Teorema.** Tras ver todos los datos se elige cualquier subconjunto $C$ de las bandas y un resto ofrecido por cada $p\in C$. Sean $D_C$ el grado de las clases completas, $U_C$ su unión y $s_C=\sum_{p\in C}1/p$. Si $\beta\le3\cdot10^{-9}$, con probabilidad tendente a uno sobre los sistemas iniciales valen a la vez para todas las elecciones
$$
       \frac9{10}E D_C^2\le 2s_C+o(1),\qquad
       \boxed{\quad\frac{|U_C|}{M}\ge \frac9{20}s_C-o(1).\quad}         \tag{27}
$$
Si $\beta=o(1)$, también vale (21), permitiendo clases libres en las etiquetas omitidas de la partición. En (27) el segundo momento se refiere solo a las bandas retenidas.

Cuando se elige una clase ofrecida por cada primo retenido, (27) da más de $9/50$ de densidad para $M$ grande porque $s=\log(3/2)>2/5$. Incluso si al final se usan algunas clases fuera de los menús, una unión de densidad $\le1/7$ exigiría una masa recíproca de clases ajenas a las ofertas de al menos $s-20/63-o(1)>0.087$ en un sistema que cumpla (27). Basta aplicarlo a la subfamilia que sí usa clases ofrecidas.

### 8.2. Dos estimaciones uniformes

**Criba con constante.** Para $f:I\to\mathbb R$ y $T_{p,z}$ de (12), para todo $M$ suficientemente grande
$$
  \sum_{M^{2/3}<p\le Q}\frac M{p^3}\sum_z |T_{p,z}f-Ef|^2
                 \le K E f^2,\qquad K=10^6.                           \tag{28}
$$
Reproduzco el argumento sin el factor logarítmico de (12). En la criba de §5 el periodo puede ser un entero $d\ge1$ cualquiera. En un intervalo de $h\ge2$ índices, el número de valores primos mayores que $\sqrt h$ de una forma $r+dl$, con $(r,d)=1$, queda acotado por
$$
       2(1+4\pi)\frac d{\varphi(d)}\frac h{\log h}.
$$
En efecto la suma de $1/\varphi(q)$ sobre los $q\le\sqrt h$ libres de cuadrados coprimos con $d$ incluye al menos la suma de $1/m$ para $m\le\sqrt h$ coprimos con $d$, agrupando por el radical como en §5. Esta última suma es al menos $(\varphi(d)/d)\log\sqrt h$, pues separar de cada entero su parte con primos de $d$ cuesta a lo sumo $d/\varphi(d)$ al sumar recíprocos.

Fijo un punto $\alpha$ del círculo y cuento con peso $M/p^2$ las frecuencias $l/p$ no enteras a distancia $\le1/M$. Por palomar en las primeras $\lfloor\sqrt M\rfloor+1$ partes fraccionarias de múltiplos de $\alpha$, y reduciendo, tomo $a,d$ coprimos con $1\le d\le\sqrt M$ y $e=d\alpha-a$ de módulo $\le2/\sqrt M$. Sean $\lambda=\max(d,M|e|)$ y $P=M^{2/3}2^h$ con $h$ entero no negativo. En $P<p\le2P$ se levanta $l$ de modo que $|l-p\alpha|\le p/M$. Entonces
$$
     v=dl-ap,\qquad 1\le |v|\le4\lambda P/M,\qquad
     (v,d)=1,\qquad |v-pe|\le2dP/M .
$$
Se usa que $d<p$. Cada $v$ fija a $p$ en una clase invertible módulo $d$ y determina $l$ a partir de $p$. El intervalo para $p$ tiene longitud a lo sumo $4dP/\lambda$, por la última desigualdad si $\lambda>d$ y por el bloque si $\lambda=d$. Cabrán en la progresión $h_0=\lceil4P/\lambda\rceil+2\le5P/\lambda$ índices consecutivos que contengan todos los candidatos. Como $\lambda\le2\sqrt M$, se tiene $\log h_0\ge H/6$ y $p>\sqrt{h_0}$ eventualmente. Por la criba anterior y $1+4\pi<14$, el peso para $P,v$ es a lo sumo
$$
                     840\frac d{\varphi(d)H}\frac M{\lambda P}.
$$
Para $v$ fijo, la suma de $M/(\lambda P)$ con $P\ge |v|M/(4\lambda)$ es a lo sumo $8/|v|$. Además
$$
       \sum_{1\le|v|\le M,\ (v,d)=1}\frac1{|v|}
                   \le8\frac{\varphi(d)}d H .
$$
En efecto al multiplicar la suma positiva por $\sum_{l\mid d}1/l$ resulta una subsuma de los recíprocos hasta $Md$ pues $(lv,d)=l$. Vale $\sum_{l\mid d}1/l\ge d/(2\varphi(d))$ por el producto de $1+1/p$ sobre los primos de $d$ y $\prod_{j\ge2}(1-1/j^2)=1/2$. Basta $1+\log(Md)\le2H$. Todos los $|v|$ considerados son $\le M$ para $M$ grande. El peso total es pues $\le840\cdot8^2$. En la prueba de (12) uso ahora intervalos de longitud $1/M$ en cada frecuencia con esos pesos. Por la cota de la multiplicidad ponderada, la media local y la integral de la derivada dan el factor $840\cdot8^2(1+4\pi)< K$ tras Parseval y la misma normalización de (12). Esto prueba (28).

**Exposición por grupos.** Para listas deterministas $L_p$ de restos en $\mathcal B_j$, y $r>0$, se tiene
$$
 \Pr\left(\sum_{p\in\mathcal B_j:\, L_p\text{ toca el menú de }p}\frac1p
        >2\beta\sum_{p\in\mathcal B_j}\frac M{p^3}|L_p|+r\right)
                    \le \exp(-r/w_j).                                \tag{29}
$$
En un grupo $i$ de la banda sea $Y_i$ la suma de $1/p$ de los aciertos de su propio menú en las listas. Es a lo sumo $w_j$. Por (26) y unión, su media condicional dados los otros grupos no supera $\sum_{p\in G_i}\beta_{ip}M|L_p|/p^3$. La suma de los $Y_i$ mayora la cuenta de (29) aunque un mismo primo toque varias veces. Pongo $e^{Y_i/w_j}\le 1+(e-1)Y_i/w_j$ y aplico la cota condicional un factor tras otro como en §4.5. Markov y $e-1<2$ dan (29).

### 8.3. La clase que se intenta sobrecargar se borra al consultar

Un perfil $A$ usa un subconjunto cualquiera de las etiquetas retenidas y una clase **libre** por cada una. Para $p\in\mathcal B_j$ pongo
$$
     y_{p,z}(A)=T_{p,z}D_{A\setminus\{p\}},\qquad
     L_j= Q M^{t_j}/M = P_j .
$$
La última igualdad usa el extremo $t_{k-1}$. Para todo perfil $0\le y_{p,z}\le L_j$ porque cada etiqueta distinta de $p$ corta como máximo una vez a la clase consultada y hay a lo sumo $Q$ etiquetas.

Fijo $\tau_0>0$ constante y los niveles $t=2^l \tau_0$, $l\ge0$, hasta $L_j$ inclusive. Con probabilidad tendente a uno sobre las ofertas se cumple **para todo** perfil $A$ con $E D_A\le0.41\tau_0$, toda unión de bandas retenidas $\mathcal B$ y toda selección posterior $C$ de las ofertas,
$$
  \sum_{\substack{p\in C\cap\mathcal B\\ y_{p,z_p}(A)>t}}\frac1p
        \le \frac{8\beta K}{t^2} E D_A^2+\frac{k}{tH^2}.              \tag{30}
$$
En la suma $z_p$ es la clase elegida en $C$, que no necesita coincidir con la de $A$. Los niveles por encima de $L_j$ no dan aciertos en esa banda.

Para probarlo, fijo $j,t,A$ antes de considerar las ofertas. Muestreo con reposición una etiqueta uniforme entre las retenidas y guardo un símbolo vacío si no está en $A$, o la etiqueta y su clase si lo está. Supongo que el número $n_0$ de etiquetas retenidas es positivo. Para una consulta $p,z$ la observación es cero en el vacío o en el propio $p$. En otro caso es $n_0 p/M$ por el número de puntos de la fila que están en esa clase. Es una variable $V\in[0,L_j]$ de media $y_{p,z}(A)$. Con $\epsilon=1/128$ existe una palabra de
$$
           \left\lceil100\epsilon^{-2}(L_j/t)\log(2M)\right\rceil
$$
símbolos cuya media empírica $\widehat y$ cumple en todas las consultas de la banda
$$
             |\widehat y-y_{p,z}(A)|\le\epsilon(t+y_{p,z}(A)).
$$
Para $y=E_{\rm muestra}V$, la cuerda en $[0,L_j]$ da $\mathbb E\exp(u(V-y)/L_j)\le\exp(yu^2/L_j)$ con $|u|\le1/2$, pues $e^u-1-u\le u^2$. Con $u=\pm\epsilon/2$ el fallo por consulta tiene probabilidad a lo sumo $2\exp(-n_1\epsilon^2 t/(4L_j))$ para la longitud de palabra $n_1$ indicada. Hay a lo sumo $M^2$ consultas.

Para cada palabra realizable elijo previamente un representante $A'$ que cumple esas aproximaciones. No se sortea según los menús. Si tanto $A$ como $A'$ cumplen la aproximación con esa palabra, para $\rho=(1-3\epsilon)/(1+\epsilon)=125/129$ y $\rho_2=((1-\epsilon)\rho-2\epsilon)/(1+\epsilon)=15617/16641$ vale
$$
    y_{p,z}(A)>t\ \Longrightarrow\ y_{p,z}(A')>\rho t
    \ \Longrightarrow\ y_{p,z}(A)>\rho_2t.                            \tag{31}
$$
En efecto, para los dos valores $y,y'$ de la consulta se tiene $(1+\epsilon)y'\ge(1-\epsilon)y-2\epsilon t$ y la misma desigualdad al intercambiarlos. En el retorno se sigue pagando $2\epsilon t$ entero. Por eso $\rho_2<\rho^2$, pero aún $\rho_2>0.91$.

Tomo por $L_p$ las clases que pasan el umbral intermedio para $A'$. El logaritmo del número de palabras en esta banda y nivel es $O((P_j/t)H^2)$, pues el alfabeto tiene tamaño a lo sumo $1+M^2$. En (29) tomo $r=1/(tH^2)$ y el exponente $r/w_j$ es al menos una constante por $(P_j/t)H^7$ según (25). Como $P_j/t\ge1$, con probabilidad tendente a uno el control sirve simultáneamente para todas las palabras, bandas y niveles. Se pagan solo $O(kH)$ pares de banda y nivel.

Ahora escojo una palabra que sirve al perfil real en cada banda y nivel. Todas sus marcas $z\in L_p$ cumplen
$$
             T_{p,z}D_A \ge y_{p,z}(A)>0.91 t\ge E D_A+t/2.
$$
Esta inclusión inversa permite aplicar (28) una sola vez por nivel a la misma función $D_A$, aunque las palabras y representantes cambien de banda. Por (29), sumando sobre las bandas de $\mathcal B$, queda (30). La selección del perfil real puede depender de todas las ofertas. Se ha usado la criba después de escogerlo, amparada por el control simultáneo para las palabras.

Para una selección $A=C$ en $\mathcal B$ la suma de $y_{p,z_p}(C)/p$ sobre ella es precisamente $E D_C(D_C-1)$. Cobro hasta $\tau_0$ en cada primo y por encima uso el coste $2t$ para el nivel $t< y_{p,z_p}\le2t$. Sumando (30), con $\sum_l 1/(2^l \tau_0)=2/\tau_0$ y $O_{\tau_0}(H)$ niveles, se obtiene
$$
      E D_C(D_C-1)\le \tau_0s_C+
                  \frac{32\beta K}{\tau_0}E D_C^2+O_{\tau_0}(k/H) .           \tag{32}
$$
Para $\tau_0=1$, $E D_C\le s+o(1)<0.41$ uniformemente por redondeo, y $32\beta K\le0.096<1/10$. Sumando $E D_C=s_C+o(1)$ se prueba la primera cota de (27). Cauchy da $(E D_C)^2\le(|U_C|/M) E D_C^2$. Si $s_C$ está separado de cero da directamente la segunda cota, y si $s_C\to0$ esta última es trivial. Esto da uniformidad por subsucesiones.

Para cualquier cota fija $\beta\le B$ se obtiene al menos una densidad proporcional. En (32) basta tomar $\tau_0=1+2a$ con $a=32BK$. Se absorbe $a/\tau_0$ y Cauchy da
$$
       |U_C|/M\ge \frac{1-a/\tau_0}{1+\tau_0}s_C-o(1)
                         =\frac{s_C}{2+4a}-o(1).                      \tag{32a}
$$
Así, en §8.4 se puede usar incluso cualquier $c_M$ fijo positivo para esta conclusión más débil, con $B=3c_M$.

**Ley simultánea si $\beta\to0$.** Fijo $m\ge2$ y reúno las $k-1$ bandas consecutivas en $m$ bloques con números de bandas que difieren a lo sumo en uno. Para $M$ suficientemente grande en función de $m$, cada bloque tiene masa recíproca $\le1/(2m)+o_m(1)$ por §1.1 y $dt/t\le(3/2)\,dt$. Para el grado $V$ elegido en un bloque, de masa $s'$ allí, vale (32) con $\tau_0=2/m$. Absorbiendo el término de segundo momento, primero $E V^2=O_m(1)$ y después $E V(V-1)\le(2/m)s'+o_m(1)$. El error tiende a cero con $m$ fijo.

Al comenzar cada bloque tomo como pruebas $f$ todas las indicadoras de sucesos del grado de los bloques anteriores, admitiendo para estos cualquier subconjunto y clases libres. Si la primera banda empieza en $P_j H^{20}$, los primos previos son $\le P_j$. El logaritmo del número de pruebas es $O(P_j)$ por $\pi(P_j)\ll P_j/\log P_j$, contando una clase u omisión por primo y cualquier subconjunto de $\{0,\ldots,\pi(P_j)\}$. Para $\tau=\beta^{1/3}+1/H$ uso en cada banda del bloque las listas $|T_{p,z}f-E f|>\tau$. Por (29) con $r=1/H^2$ se controlan simultáneamente todas las pruebas, ya que el exponente es $\gg P_j H^7$. La suma de $1/p$ sobre las marcas elegidas en el bloque entero es a lo sumo $2\beta K/\tau^2+k/H^2=o(1)$ por (28). Como $0\le T_{p,z}f\le2$, esto implica $|E(fV)-s'Ef|=o(1)$ para todas esas máscaras.

Aplico el paso a la ley de §7.2. El coste en variación total por bloque es a lo sumo $2E(V-1)_++O((s')^2)+o_m(1)$. Al sumar, (32) y $\sum s'\le s+o(1)$ dan $O(1/m)+o_m(1)$ con constante absoluta en el primer término. Restituir las etiquetas inicialmente omitidas altera la ley y la media en $o(1)$ por el número de sus incidencias. Hacer tender $m$ a infinito prueba la conclusión en probabilidad. El argumento de los bloques evita pedir una velocidad concreta a $\beta\to0$.

### 8.4. Dos periodos por banda y una lista compartida

En la banda $j$ tomo las primeras potencias de dos y de tres mayores o iguales a $P_j H^{10}$ como periodos $d_{j,1},d_{j,2}$. Se agrupan las etiquetas $p$ por su resto en cada periodo. Los grupos se mantienen separados por banda y reparto. Cada primo pertenece a dos grupos, y dos primos distintos de una banda no pueden coincidir en ambos, pues los periodos son coprimos y su producto supera a $M$. Al sumar los recíprocos de todos los enteros posibles de una progresión, el primer término cuesta a lo sumo $1/(P_j H^{20})$ y el resto a lo sumo $H/(P_j H^{10})$. Se cumple (25).

Sea $H^{-1}\le c_M\le10^{-9}$ para $M$ suficientemente grande. Puedo tomar $c_M=10^{-9}$ fijo o $c_M\to0$, por ejemplo $1/H$ eventualmente. A cada grupo le doy una lista independiente de centros uniformes en $I$, con reposición, hasta la mayor longitud solicitada en ese grupo. Para cada $p$ se ofrecen los restos de los primeros
$$
                         R_p=\lfloor c_M M/p\rfloor
$$
centros de cada uno de sus dos grupos. Se permite que dos primos del mismo grupo escojan distintos índices. En los primos omitidos de la partición inicial se autorizan todos los restos. En las bandas, un resto tiene probabilidad condicional de inclusión por grupo a lo sumo $R_p(1/p+1/M)$, y por tanto vale (26) con $\beta=3c_M$ para $M$ grande, pues $p/M\le Q/M=o(1)$. Así se aplica (27) y, para $c_M\to0$, la ley de §8.3.

En cada primo retenido hay al menos $R_p$ restos distintos con probabilidad conjunta tendente a uno. En efecto, de los $2R_p$ centros, al menos $R_p$ tendrían que repetir un resto ya visto para que esto fallase. La probabilidad es a lo sumo
$$
      \binom{2R_p}{R_p}(4R_p/p)^{R_p}\le(16R_p/p)^{R_p}.
$$
Se expone en orden dentro de esta cuenta para un solo primo. Basta unir sobre $p$, pues $R_p/p\le M^{-1/3}$ y $\min R_p\to\infty$ en las bandas. Exigir al menos $H^4$ etiquetas por grupo cuesta masa $o(1)$. En cada banda hay $O(P_j H^{10})$ grupos y todos sus primos superan $P_j H^{20}$, así que los grupos más pequeños cuestan en total $O(k/H^6)$.

**Por qué falla la hipótesis por primo de B-163.** Incluso viendo menús sin indicar el reparto ni el centro de origen, con probabilidad tendente a uno la siguiente propiedad se da a la vez para todos los órdenes de exposición. Considérense ocho primos anteriores de un mismo grupo del primer reparto. Los candidatos a centro común son los $x\in I$ cuyos restos aparezcan en los ocho menús. Hay al menos uno, el primer centro. Afirmo que, salvo probabilidad decreciente, todos esos candidatos están en la lista de ese grupo, simultáneamente para todas las óctuplas.

Para un candidato $x$ que no esté en esa lista, ningún índice de la lista puede justificar dos de los ocho restos, pues $pq>M$. Los grupos del segundo reparto de esos primos son distintos entre sí. Por tanto los ocho testigos usan centros independientes. Para $x$ y óctupla fijos, al unir sobre los índices distintos que pudieran justificarlos, la probabilidad es a lo sumo $(4R_*/M^{2/3})^8$ con $R_*=\max_p R_p\le M^{1/3}$. Cada grupo tiene $O(1+M^{1/(3k)})$ etiquetas por su periodo, y hay a lo sumo $M$ grupos del primer reparto. Incluso pagando por los $M$ valores de $x$ la probabilidad total es $O(M^{2+o(1)-8/3})=o(1)$.

Así, tras ver los ocho menús, el número de candidatos **observable** es como máximo $R_*$ en el suceso indicado. Alguno debe dar un resto en el menú de cualquier etiqueta siguiente del mismo grupo, pues el primer centro siempre pertenece a las listas utilizadas. Condicionando solo en el historial, algún resto tiene probabilidad de inclusión $\ge 1/R_*$. No se condiciona en el suceso favorable para las demás óctuplas. Esto excede $M/p^2\le M^{-1/3}H^{-40}$ por un factor que tiende a infinito. Las primeras ocho etiquetas de cada grupo cuestan $O(k/H^{10})$ de masa recíproca. La misma demostración se aplica en cualquier franja interior fija de masa positiva al exponer solo sus menús, descontando sus propias ocho primeras etiquetas por grupo.

**Separación de las listas de B-324.** Repito el argumento de §5.2 en las bandas retenidas. El número esperado de grupos marcados por cualquiera de los patrones allí descritos es ahora
$$
          \ll M^{1+1/200}\sum_{p>M^{2/3}}p^{-2}
                         \ll M^{1/3+1/200}.
$$
Las listas de centros de los grupos se sortean independientemente. La cota exponencial y la cantidad polinómica de patrones dan a la vez a lo sumo $M^{2/5}$ marcas por patrón con probabilidad tendente a uno. Para una entrada de escala $P$, ancho relativo $\rho$ y módulo $r$, se mantiene $r\le M^{1/6}$ y se puede usar $\rho P/r\gg M^{1/2}$. En efecto, en §2 de B-324 se tiene $a-\eta_0-\lambda>b-(1-b)/2>1/2$ si se toca el cubo, por la segunda desigualdad de (4) allí. En §§7–8 basta $P\ge M^{2/3}/2$ y las mismas cotas para $r,\rho$ de §5.2. La masa explicada por una entrada es por tanto
$$
      \le M^{2/5}(1/P+\rho/M^{2/3})
          \ll M^{-1/10}\frac{\rho}{\varphi(r)} .
$$
El presupuesto y el tope de uno por etiqueta en la masa explicada permiten sumar las entradas y reponer los primos omitidos con coste total $o(1)$. Se concluye conjuntamente para todas las elecciones posteriores. Las separaciones de este apartado se refieren a las hipótesis de las dos vías anteriores, sin afirmar que sean necesarias para toda prueba de densidad.

### 8.5. Consecuencia directa en el intervalo original

Todo el §8 vale para $M=n$ entero cualquiera tendiendo a infinito. Solo se usaron los extremos reales de las bandas y el intervalo entero. Considero ahora el #688 con corte fijo $0<c<2/3$, una clase por primo $n^c<p\le n$, menús con (25)–(26) en las bandas superiores y $\beta\le3\cdot10^{-9}$. Todos los primos pueden elegir sus clases libremente. Llamo $C$ al subconjunto de las bandas retenidas en que la clase elegida está ofrecida, $m=s_C$, y $h$ al número final de huecos.

**Afirmación.** Fuera de una proporción decreciente de los sistemas de menús, las siguientes implicaciones valen simultáneamente para todas las asignaciones.

* En $c=1/4$, si se usan clases ofrecidas en todas las bandas retenidas, $h>0.006n$ para $n$ suficientemente grande. Lo mismo vale si la masa recíproca de las excepciones tiende a cero.
* En $c=0.35999$, si $m\ge0.045$, entonces $h>0.0002n$ para $n$ suficientemente grande. En esta afirmación el resto de los primos de la franja alta puede usar clases ajenas a las ofertas.

Para probarlo, sean $f$ la indicadora de los sitios que han dejado libres los primos $\le n^{2/3}$ de la asignación y $u=E f$. Pongo $g=f-u$. Su norma cuadrática satisface $E g^2=u(1-u)$. Hay $\exp(O(n^{2/3}))$ máscaras posibles, admitiendo incluso omisiones entre todos los primos inferiores, por el recuento de §8.3. La cota simultánea que usaré es
$$
     \sum_{p\in C}\frac{|T_{p,z_p} g|^2}p
                 \le \beta K u(1-u)+o(1).                              \tag{33}
$$
Para una máscara fija repito (29) con
$$
     Y_i=\sum_{p\in G_i}\frac1p
                 \max_{z\in\mathcal M_{ip}} |T_{p,z} g|^2
                      \le4w_j ,
$$
con valor cero en menús vacíos. Por (26) la media condicional se acota por $b_i=\sum_{p\in G_i}(\beta_{ip} n/p^3)\sum_z |T_{p,z} g|^2$. Uso la cuerda para $\exp(Y_i/(4w_j H))$ y avanzo por los grupos de la banda $j$. Por Markov la probabilidad del suceso
$$
     \sum_{G_i\subseteq\mathcal B_j}Y_i >
          H(e^{1/H}-1)\sum_{G_i\subseteq\mathcal B_j} b_i+1/H^2
$$
es a lo sumo $\exp(-1/(4w_j H^3))$. Este exponente en módulo es $\gg P_j H^6$, suficiente para todas las máscaras y bandas. Sumando, $k/H^2=o(1)$ y $H(e^{1/H}-1)=1+o(1)$. Por (28), $\sum_i b_i\le\beta K E g^2$ porque $E g=0$. Queda (33) para cualquier selección posterior.

Se tiene $E(fD_C)=u E D_C+E(gD_C)$ y $E D_C=m+o(1)$ con error uniforme. Cauchy con (33) acota el segundo término superiormente por $\sqrt{0.003\,m\,u(1-u)}+o(1)$. Los demás primos altos pueden quitar a lo sumo $s-m+o(1)$ de la longitud. Por la capacidad de los inferiores,
$$
  u\ge 1-\log\!\left(\frac{2}{3c}\right)-o(1),\qquad
  \frac hn\ge (1-m)u-\sqrt{0.003\,m\,u(1-u)}-s+m-o(1).                \tag{34}
$$
No se pide que las máscaras se decidan antes de ver los menús.

Para $c=1/4$ se tiene $u>0.019$ eventualmente y $m=s+o(1)$ bajo la primera hipótesis. Usando $s<0.406$ y $1-u\le1$, basta
$$
         0.594\,u-\sqrt{0.003\cdot0.406\,u}>0.006 .
$$
Se cumple ya en $u=0.019$ y el miembro izquierdo es creciente desde allí por derivación. Para $c=0.35999$ se tiene $u>0.38378$ eventualmente. Uso $s<0.40547$, $m\le s+o(1)<1$, $u(1-u)\le1/4$. Basta
$$
       (1-m)0.38378-0.40547+m-\sqrt{0.003\,m/4}>0.0002 .
$$
Es cierta en $m=0.045$ y la derivada es positiva desde ese punto. Los extremos de los logaritmos y los dos márgenes estrictos se comprueban por racionales en el verificador.

Esta aplicación opera con menús en el intervalo original. No presupone que sus restricciones afines a las filas auxiliares sigan la misma ley. En especial, para exclusión general en el segundo corte faltaría forzar masa ofrecida suficiente en cualquier hipotética cobertura. Una asignación arbitraria fijada antes del sorteo apenas toca los menús en media, pues su masa de coincidencias esperada en las bandas está acotada por $\beta n\sum_{p>n^{2/3}}p^{-3}=O(n^{-1/3})$. Tras el sorteo también se pueden elegir en cada primo clases ajenas a las listas cortas de §8.4. Esto impide deducir una cota general de (34) sin una premisa adicional.

### 8.6. Una condición para las clases libres que distingue el centro común

Se puede aislar el obstáculo que deja (29) sin suponer ningún modelo aleatorio. Fijo $\beta_0=3\cdot10^{-9}$. En las bandas de §8.1 con **una clase arbitraria** por primo, llamo $C$ al conjunto de todas las etiquetas retenidas. Permito borrar de los cómputos cualesquiera $R\subset I$ con $\sum_{x\in R}D_C(x)\le M/1000$. Las clases en sí se mantienen enteras. Para $D=1_{I\setminus R}D_C$ se tiene $s-0.001-o(1)\le E D\le s+o(1)$ uniformemente.

En el muestreo de §8.3, las filas registradas se consultan fuera de $R$, que se anota una sola vez. Para cada $j,t=2^l\le P_j$, $l\ge0$, elíjase cualquier palabra que aproxime el perfil real según §8.3. Se fija de antemano un representante por palabra y $R$, usando el mismo borrado. Sean $L_p(t)$ las listas del umbral intermedio de (31). Defino
$$
 \mathcal E=\sum_{j,t}2t\left(
       \sum_{\substack{p\in\mathcal B_j\\z_p\in L_p(t)}}\frac1p
         -2\beta_0\sum_{p\in\mathcal B_j}\frac M{p^3}|L_p(t)|\right).
$$
Si la unión en el cubo tiene densidad $\le1/7+o(1)$, **para todo** $R$ con ese presupuesto y todas las elecciones de palabras descritas se exige
$$
              \mathcal E\ge (1-32\beta_0 K)7(s-0.001)^2-2s-o(1)>0.22 .          \tag{35}
$$

En efecto, la observación de cada símbolo sigue acotada por $P_j$ y (31) vale con las filas recortadas. El primer término de $\mathcal E$ cuesta al menos $E D(D-1)-s_C$, sumando como en (32) y usando la primera implicación de (31). En el segundo, toda marca exige $T_{p,z}D-E D>t/2$ por la segunda implicación. Sumando con (28) el coste sustraído es a lo sumo $32\beta_0 K E D^2$. Cauchy da $E D^2\ge7(s-0.001)^2-o(1)$ bajo la hipótesis de unión pequeña. Así queda (35).

Para los sistemas de §8.4 se obtiene $\mathcal E<0.10$ con probabilidad tendente a uno, a la vez para todas las elecciones y borrados. En efecto una marca de la clase elegida exige $y_{p,z_p}(C)>\rho_2 t$ **sin borrar**, por (31) y positividad. Aplico la prueba de (30) a la altura $\rho_2 t$ sin borrados. En el retorno se obtiene $T_{p,z}D_C>\rho_2^2t$, cuya diferencia con la media es mayor que $0.47t$ pues $\rho_2^2>0.88$ y $E D_C<0.41$. Así, en lugar del coeficiente $8\beta K/t^2$ en (30) basta $2\beta_0 K/(0.47t)^2$. El coste del error se multiplica a lo sumo por $1/\rho_2$. Sumando y descartando el término sustraído en $\mathcal E$, por (27) se sigue
$$
       \mathcal E \le \frac{8\beta_0 K}{0.47^2} E D_C^2+o(1)
           \le \frac{8\beta_0 K}{0.47^2}\frac{20s}9+o(1)<0.10.          \tag{36}
$$
La comparación con el perfil sin borrar evita pagar por el número de posibles $R$. Aquí $\rho_2^2$ viene de aplicar (31) dos veces a niveles distintos, en cada caso con su propio factor de retorno $\rho_2$.

**Prueba de fallo de un tope por cardinal.** Si las clases pasan por un único centro en $I$, basta borrar ese sitio para tener $\mathcal E\le0$ determinísticamente. Las filas restantes son disjuntas, de modo que cada clase elegida tiene consulta cero y queda fuera de las marcas por (31). En cambio, permitiendo solo $H^4$ sitios borrados en vez del presupuesto de incidencias, incluso con unión de densidad $\ge1/3-o(1)$ puede divergir $\mathcal E$ para toda elección de palabras y borrado. Doy la construcción para precisar el papel del presupuesto.

Divido los primos retenidos en $g=\lceil H^5\rceil$ grupos por rotación en orden creciente y sorteo para cada grupo un centro independiente uniforme en $I$. Todos sus primos usan ese centro. La masa recíproca $s_i$ de cada grupo es $\le s_C/g+M^{-2/3}$ comparando cada vuelta a partir de la segunda con el promedio de la anterior. Para cada $x$ fijo, la probabilidad de que lo alcance el grupo $i$ es $s_i+O(|G_i|/M)$, pues los posibles centros de dos primos que lo alcancen coinciden solo en $x$. Por independencia, la probabilidad de que quede libre tiende uniformemente a $e^{-s}=2/3$. Con probabilidad $1-o(1)$ todos los centros son distintos, luego por promedio existe una elección con centros distintos y unión de densidad $\ge1/3-o(1)$.

Por la masa retenida hay $\gg M^{2/3}$ etiquetas y cada grupo contiene $\gg M^{2/3}/g$. Tras borrar a lo sumo $H^4$ sitios queda $E D^2\gg M^{1/3}/g$, usando solo los centros que sobreviven. Así $\mathcal E\ge(1-32\beta_0 K)E D^2-2s-o(1)$ diverge por la prueba de (35), antes de aplicar Cauchy. En cambio, borrar **todos** los centros cuesta a lo sumo $gQ=o(M)$ incidencias y elimina ese motivo de divergencia. No se afirma que esto controle los demás cruces.

## 9. Límite y siguiente ensayo

La selección de menús de §8.4 deja optimizar un número creciente de opciones por primo, incluida la elección de centros distintos dentro de cada grupo. La hipótesis de (26) y las excepciones sobre los sorteos son sustanciales. Si se ofrecen todos los restos con certeza, la suma de las probabilidades de inclusión por grupo es al menos uno en cada resto. Se necesitaría $\beta\ge p^2/M$, que crece al menos como $M^{1/3}$, y (32a) pierde toda fracción fija. El modelo del §6 solo refuta una inferencia entre parámetros de conjuntos. No se ha refutado la séptima parte mediante clases enteras, no se ha probado para las clases libres y el límite general del #688 se mantiene en $1/e$.

**Relevo.** Estudiaría el coste de (35) tras retirar primero los sitios de mayor grado, exigiendo que las palabras de todas las bandas y niveles procedan de una misma elección de clases. Una pregunta concreta es si, en toda asignación de unión $\le M/7$, se puede elegir un borrado de coste $\le M/1000$ incidencias y palabras admisibles con $\mathcal E\le0.22$ para $M$ suficientemente grande. Un argumento que solo controle el máximo de cada lista por separado pierde la selección de una clase común en todos los niveles. En el ensayo de varios centros del §8.6 conviene empezar por estudiar los cruces **fuera** de todos los centros, permitiendo ahora que sus posiciones se escojan al final. El simple límite al número de sitios retirados falló por una razón que no distingue la concentración real de los cruces gratuitos en el centro de cada grupo.

## 10. Procedencia y reproducción

**Alcance de las lecturas.** Se cotejaron las instrucciones de `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, el estado, el obstáculo, las reservas y la ficha B-343 de `docs/research/priority-state.json` con clave `cadcdb6fb68893267f0dcab3adbb1673ef033c054b81c9d89dc9c2e3efe9ccdc`. Lectura dirigida de los relevos, el diario y los intentos previos. Se leyeron las siete fuentes de la ficha. Las consultas históricas y las de otros informes fueron parciales. Se reconstruyeron los pasos necesarios de B-336 §§1 y 5, la descripción de las listas de B-324 §§2 y 7–8, el recuento de patrones de B-330 §6.3 y los argumentos de criba, palabras y ley de B-163 §§1–5. En particular el control de §8.3 usa la marca de la consulta con la propia fila suprimida, en ambos sentidos de la comparación. La versión con la fila restituida exigiría tratar la marca diagonal del representante.

En la reanudación, los borradores del productor inicial tenían SHA-256 `dd30117e89c6dfb44c9912f34e87006a075c499d779941f2dc4f43547a572725` para el informe y `127ad9fc12c7ba049785c867a90ce95f76e9ca8e88f4454afa78ec4eac739b68` para el verificador. Sin remoto configurado. En el cotejo local con `main` en `526134c2afb120f5d70ed3f5d294d3ccd82a395e`, versiones 143/15/300, seguían idénticas la ficha, la reserva, las instrucciones, las fuentes y los controles indicados. Las decisiones v142 y v143 incorporan respectivamente ciclos de B-340 y la formalización condicional de B-341. La hipótesis de B-336 permanece abierta.

**SHA-256 de las fuentes de la ficha y cuatro lecturas adicionales.**

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22  research/packets/umbral_filas/alcance.md
d2ea062063a2b8c2cbf880b11af98aae12db9fc0f8379618185774c5255a533f  research/packets/filas_periodicas/alcance.md
e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5  research/packets/union_escalas/alcance.md
c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed  research/packets/descuento_general/alcance.md
f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067  research/packets/rectas_digitos/informe.md
08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4  research/packets/vecinos_fijos/informe.md
acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756  research/packets/umbral_filas/informe.md
f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349  research/packets/descuento_general/informe.md
64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0  research/packets/poisson_altos/informe.md
7c93fb698e767679f5ac6887ac1b690f19baf652d9d739d578cad4d83aaf9185  research/packets/poisson_altos/alcance.md
~~~

**Controles.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia se ejecutaron en serie estas cuatro formas para cada ruta `R=research/packets/<carpeta>/verificar.py`. Se usaron `subprocess.run` y `resource.setrlimit` con 7 segundos de pared, 7 de CPU y 2 000 000 000 bytes de espacio de direcciones por ejecución.

~~~sh
python3 -B "$R"
python3 -B -O "$R"
python3 -B "$R" --self-test
python3 -B -O "$R" --self-test
~~~

| Carpeta | SHA-256 del verificador | Prefijo SHA-256 ordinario | Prefijo SHA-256 adverso |
|---|---|---|---|
| `patrones_cubos` | `1bcfb2692108e235ede19bb6c2410b056d0647e3c1978cf7bf05123b6275003e` | `886914f139485b1c` | `79d6e8c2ab1259bc` |
| `umbral_filas` | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` | `5e9399b39b74ef81` | `179a8d123499e3ee` |
| `filas_periodicas` | `a41eaf8a43b88d78d5ea6e64333d3e0cfc9c407b5ef4620fb1faf182d06aac2b` | `1fce7713029aaa79` | `ba36a9614ecb8531` |
| `union_escalas` | `6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793` | `6ac669925184ec61` | `ac050ef74f4cd77a` |
| `poisson_altos` | `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9` | `4daff635718e683a` | `8b0d0268b42e2221` |

En las veinte ejecuciones se obtuvieron `CONTROL_OK` con código 0 en ordinario y `VIOLATION:` con código 10 en adverso, salida de errores vacía y salida normal idéntica en bytes al repetir con optimización. Las cuatro ejecuciones propias tardaron 1.086, 1.223, 1.030 y 1.024 segundos en esa medición. El máximo residente registrado para los hijos en la serie fue de 15 304 KiB. Las dos salidas propias fueron

~~~text
centros=252 cruces=8 grado=3 excluidos=114 ceros=79
potenciales=12 mixtos=1 masas=36 transiciones=1024 requieren_mascara=512
marginal=1/64 posterior=1/7
arcos=(9, 131) palabras=(4152, 4, 40, 89700) candidatos=(64, 3, 2, 2, 2, 2, 2, 2)
mascaras=(648, 382, 640) borrado=(160, 320, 25440)
CONTROL_OK
~~~

~~~text
VIOLATION: condicionamiento en (71,) del mismo grupo, 1/7 > 579/34304
~~~

El fallo deliberado revela el resto del centro en 71 al consultar el 67 del mismo grupo. Cambia la probabilidad máxima de $1/64$ a $1/7$, rebasando $1/67+1/512$. Es una prueba del orden del condicionamiento de (10). Los controles usan enteros y fracciones. Para el logaritmo se suman 32 términos de la serie en $(q-1)/(q+1)$ con una cota geométrica del resto. Se contrastan las dilataciones de (3), la eliminación de ceros y divisores de (5)–(6), las identidades de los potenciales en nodos racionales, los subconjuntos de (16), las masas del modelo abstracto y la transición de la ley sobre todos los sucesos de un ejemplo. Las identidades diferenciales se ensayan con $v_i$ racionales y derivadas prescritas $1-a_i v_i$.

En §8 se comparan las frecuencias del círculo y los determinantes, las dos direcciones de (31) con perfiles distintos, el centrado del cuadrado y los testigos de ocho menús. En las 648 pruebas de máscaras se cotejan directamente los huecos, el signo del error y la cuenta con redondeos. En el ejemplo de borrado, las 160 filas con centro común dan 25 440 parejas ordenadas en un sitio y ninguna fuera. Son ensayos de pasos finitos, sin imponer que los pequeños tamaños del control satisfagan las hipótesis asintóticas del teorema.

**Controles de entrega.** Desde la raíz, con `PYTHONDONTWRITEBYTECODE=1`, se usaron

~~~sh
git diff --check
git diff --no-index --check /dev/null research/packets/patrones_cubos/informe.md
git diff --no-index --check /dev/null research/packets/patrones_cubos/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/patrones_cubos --allow-no-receipt --strict-warnings
~~~

El primer comando dio 0. Los dos cotejos de ficheros nuevos quedaron sin diagnósticos, con código 1 por la diferencia contra el fichero vacío. El control local dio `3017 archivos, 515 módulos, 313 lemas y objetivos, 201 investigaciones y 4 reservas. Control local OK.` La compuerta del paquete dio `RESULT: PASS (0 error(s), 0 warning(s))` para el verificador, sin recibo ni manifiesto de constantes. Quedan pendientes el dictamen matemático independiente y la decisión de integración. No se ejecutó Lean ni se modificó el estado.
