# B-184 · Dictamen sobre las estrellas y las clases centrales

Revisor independiente de Codex, `lectura_estrellas`, lote 42, 26 de diciembre de 2026. Autor de [B-184](../../packets/emparejadas/informe.md) · `emparejadas`.

**Dictamen favorable como prueba escrita, con el alcance que detallo por secciones.** Reconstruí (5) para los dos máximos y la implicación condicional (6). Acepto la determinación del centro por al menos el 99 % de las cuaternas de cada estrella obtenida en la poda. El §8 permite añadir restricciones al máximo de (5) si se conservan (10) y (17). Su test admite varias soluciones centrales aun con los mismos datos exteriores. Doy un [ejemplo independiente](control.py) que las distingue.

**Sigue abierto** demostrar un máximo $O(n^{0{,}243})$ en las selecciones del problema restringido. No se deduce aún una mejora de $1/e$ para el #688. Tampoco se transfiere un tope hipotético de $J_*$ a todo $J$.

| Sección de B-184 | Qué queda justificado |
|---|---|
| §§1–2 | En la subbanda, versión de (5) para $J$ sin coste fijo. El paso a (6) para $J_*$ usa además §§3–7. |
| §§3–5 | Control de todos los desplazamientos sobre las parejas retenidas. Control de (17) solo sobre las estrellas finales. De ambos salen (4) y la lista corta de tres parejas de §8. Dos parejas conservan muchas opciones. |
| §6 | Dadas las ternas, un conjunto de $\le n^{0{,}062}$ etiquetas con sus clases determina el perfil activo. La existencia del conjunto usa la realización. |
| §7 | Sin las ternas, dos muestras distintas dan los tamaños de listas indicados, simultáneamente en todos los centros. La cuenta de perfiles se refiere a un soporte activo fijo. |
| §8 | Para $\ge n^{0{,}243}$ registros de la construcción reforzada se fuerzan los ciclos y sus extensiones. Fijadas las etiquetas de la extensión y sus 28 clases exteriores, quedan a lo sumo $n^{0{,}05}$ vectores centrales. |
| §§9–10 | La construcción de ciclos y estrellas con etiquetas privadas es válida. Deja etiquetas de grado uno. La cota superior de ciclos sugerida en §10 queda como pregunta. |

**Ensayo y criterio de parada.** Busqué un fallo de uniformidad al imponer las podas simultáneamente, una dependencia del parámetro $A$ respecto de $L$ y una sobreestimación de la rigidez al cerrar un ciclo. El primer contraste fue rehacer la transferencia y cobrar las parejas con extremos comunes según las monedas que realmente requieren. El criterio fue reconstruir cada implicación o aislar su primer fallo, y someter el paso local a global a un caso con clases exteriores fijas.

## 1. Subbanda, traslado y selección de registros

Fijo $u=0{,}38$, $v=0{,}3801$, $Q=n^v$, $P=(n^u,Q]\cap\mathbb P$, $I=[1,n]\cap\mathbb Z$, $s=\log(v/u)$ y $s_C=\sum_{p\in C}1/p$. Escribo $a=1/300$, $\tau=0{,}249$, $b=a+\tau=757/3000$, $\alpha=n^{-a}$, $t=n^{-\tau}$, $\beta=n^{-b}$, $K=n^{0{,}24}$ y $U_r=n\beta^2/r$. Se tiene
$$
 n\beta^3=n^{0{,}243},\qquad U_r\ge n^\delta,\quad \delta=3457/30000,\qquad
 |C|\le0{,}3Q\beta=0{,}3n^\mu,\quad\mu=3833/30000 .
$$
En los máximos hay una clase $c_p+z_p\bmod p$ por primo de $C\subseteq P$, con las rotaciones prefijadas, $0\le z_p<\lfloor\alpha p\rfloor$ entero y $s_C\le0{,}3\beta$. Las distancias entre primos y coordenadas son al menos $n^{0{,}248}$ y $1/t$ respectivamente. Se excluyen en (1) las relaciones $a'p\equiv\pm b'q\pmod r$ y $a'pq\equiv\pm b'\pmod r$ en **todos** los órdenes de tres etiquetas de $C$, para enteros $1\le a',b'\le n^{1/2000}$ y ambos signos. En el subconjunto elegido de sitios de grado exactamente tres se exige una aparición por pareja como máximo y grado $\ge U_r/\log n$ para cada etiqueta que figure. Escribo $d_r$ para este grado. La estrella de $r$ consta de las parejas acompañantes, disjuntas por la unicidad de la pareja que forman $r$ y cada acompañante. Esta exigencia de uso único es la especialización de (8)–(11) de [B-176](../../packets/listas_intervalo/informe.md) porque $t(K+1)\log n=o(1)$. Un sitio de grado tres que queda fuera de ese subconjunto no cuenta para estas dos restricciones.

**Entradas.** Cada potencia prima de $(m,2m]$ aporta al menos un factor de su primo al binomial central. Sumando diádicamente da $\sum_{p^j\le x}\log p=O(x)$ y $\pi(x)\ll x/\log x$ al separar en $\sqrt x$. Factorizar $\lfloor x\rfloor!$ cuesta $O(x)$ en suelos. Dividir por $x$ y restar la contribución acotada de $j\ge2$ da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La suma parcial contra $1/\log x$ en la banda da $s_P=s+O(1/\log n)$, también para cualquier banda de exponentes positivos fijos. En particular $0<s<1/3800<0{,}3$.

Para un perfil libre de todo $P$, escribo $D$ para el grado y $B(d)=\binom d2-(d-1)_+$. Por el resto chino, cada pareja en un tramo de $m$ enteros da $m/(pq)+O(1)$ con error absoluto $\le1$. Cada terna acierta a lo sumo una vez por $3u>1$. Se pueden quitar los $\lceil2n^{0{,}999}\rceil$ enteros de cada extremo con coste $O(n^{0{,}999}+Q^2)$ en parejas. Para los $m$ sitios de grado $\ge T=n^{0{,}2}$, sean $V$ sus incidencias y $v_p$ la cantidad de estos sitios en la clase de $p$. Dos sitios comparten a lo sumo dos etiquetas, de donde
$$
 V^2\le Q\sum v_p^2\le Q(V+2m(m-1)),\quad m\le V/T .
$$
Como $2Q/T^2=o(1)$, $V\le 2Q$ eventualmente y el coste en parejas es $\le QV/2=o(n)$. Es suficiente el recorte de [B-182, §1](../separadas/informe.md). Así se evita depender del umbral más fino de B-176, §3.

Cada terna en un sitio de grado $d\ge3$ recibe peso $w_e=\min(1,L/d)$ con $L\ge3$ fijo. El peso total allí es $\min(d,L)B(d)/3$, y por pareja a lo sumo $L$. Se eliminan las ternas de (1) con coste $O(Q^2n^{0{,}001})$, pues fijando $p,q,a',b'$ los enteros $a'p\mp b'q$ y $a'pq\mp b'$ son no nulos, polinómicos y tienen $O(1)$ divisores primos de la banda. Las parejas cercanas cuestan $O_L(n s_P n^{0{,}248-u})$ por la cuenta de parejas. Queda peso
$$
 W=\tfrac13\sum_y\min(D(y),L)B(D(y))+o_L(n)=O_L(n).
$$

**Un traslado común.** Con $H=\lfloor n^{0{,}995}\rfloor$, $0\le h<H$ uniforme, $F_p$ indica que la coordenada $z_p=(b_p^0+h-c_p)\bmod p$ de la clase libre trasladada está en el intervalo ofrecido, y $\theta_p=\lfloor\alpha p\rfloor/p$. El error de $\mathbb EF_pF_q$ respecto de $\theta_p\theta_q$ es $\le\alpha^2pq/H$ para $p\ne q$. La criba (7) sigue de las frecuencias $k/p$ no nulas separadas por $Q^{-2}$. Para $T_f(x)=\sum_h f(h)e^{2\pi ihx}$, en arcos disjuntos de esa longitud se paga como máximo
$$
 Q^2\|T_f\|_2^2+2\|T_f\|_2\|T_f'\|_2\le (Q^2+4\pi H)\sum_h|f(h)|^2
$$
por la suma de módulos al cuadrado en los centros. La energía de Fourier de $F_p-\theta_p$ sobre su período es $\theta_p(1-\theta_p)\le\alpha$. Cauchy por período y división por $H^2$ dan (7). Un solo sumando uniforme basta para esta criba y para el resto chino, aun cuando B-176 §5 usaba dos.

Con un orden por terna, $0\le Y_{pq}\le F_p F_q$ común a los terceros primos, el error de sustituir $F_r$ por $\theta_r$ en (8) es
$$
 \ll\sqrt W\big(\alpha\sum_{p,q}\mathbb E Y_{pq}^2\big)^{1/2}
 \ll_L \sqrt n\,Q\alpha^{3/2}.
$$
Sustituir $\theta_r$ por $\alpha$ cuesta $O_L(n^{1-u}\alpha^2)$. Para (9) tomo $Y_{pq}=G_pF_q$ y agrupo por pareja. Los pesos agrupados suman $W$ y la suma de sus cuadrados es $\le QW$. Otra aplicación de (7) al factor $F_q-\theta_q$ cuesta $\ll_L\alpha^2Q\sqrt n$ incluido el primer factor $\alpha$. Los tres errores son $o_L(n\alpha^3)$. Queda a lo sumo $\alpha^2W\sup_p\mathbb EG_p=o_L(n\alpha^3)$ bajo la hipótesis de (9).

Sea $B_h=\{p:F_p=1\}$. Por dualidad de (7) con pesos $1/p$, el error cuadrático medio de $s_{B_h}$ respecto de $\alpha s_P$ es $O(\alpha n^{-u})$ incluidos los suelos. Se descarta $s_{B_h}>(s+1/\sqrt{\log n})\alpha$ con probabilidad $O(n^{-u}\log n/\alpha)=o(\alpha)$. Se usa (9) con $F_p$ multiplicado por el indicador del fallo. En cada traslado restante se retienen primos con probabilidad $t$ y se marcan ternas con probabilidad $w_e$, todas las monedas independientes. La esperanza inicial es $\beta^3W+o_L(n\beta^3)$ por (8).

**Costes previos a las nuevas podas.** Los tres primeros costes se estiman fijados el traslado admitido y las monedas favorables de una terna ofrecida. Para el último se vuelve a promediar en el traslado.

* El cuarto acierto cuesta $\le tT$. Cada registro rival con una pareja de la terna exige un tercer primo exterior y su propia marca, así que las tres parejas cuestan $\le3tL(K+1)$. Ambos son $o_L(1)$.
* La masa condicional tiene media $\le (s+o(1))\beta+3n^{-u}$ y varianza $\ll n^{-u}\beta$. La probabilidad de exceder $0{,}3\beta$ tiende a cero. En tal caso se toma el vacío.
* Se borran ambos primos próximos y el primer primo de una representación fijada por cada terna prohibida retenida. Por ese primer primo hay $O(Q n^{0{,}001})$ prohibidas. Fijada otra etiqueta, por divisores o congruencia lineal quedan $O(n^{0{,}001}(1+Q/n^u))$. La terna original ya cumple las exclusiones. Se paga $O(t n^{0{,}248}+t^2Q n^{0{,}001}+t n^{0{,}001+v-u})=o(1)$.
* Para las coordenadas se borra el primo mayor. El conflicto interno cuesta en media de pareja $O(\alpha/(tn^u))=o(\alpha^2)$ y se aplica (8). Externamente, tras la unión sobre competidores menores $\ell<p$ con moneda libre, se puede reincorporar a los internos en el mayorante $G_p$ del autor. Por cada $\ell$ hay $O(\alpha\ell/t)$ pares de coordenadas próximos. El resto chino da $\mathbb EG_p\ll\alpha\pi(p)/p=o(\alpha)$. Así (9) cubre el coste externo sin adaptar $G_p$ a los otros dos primos. Aquí y en el conflicto interno se multiplica el coste por $t^3$.

Los registros supervivientes son distintos, las clases son simultáneas y cada sitio conserva exactamente tres aciertos. El recorte deja $y+h$ en el interior exigido. La poda sucesiva de grados positivos inferiores a $U_r/\log n$ cobra cada etiqueta a lo sumo una vez y cuesta $\le n\beta^2s_C/\log n$. Se borran registros, manteniendo las clases. Queda (5) para $J$ sin el sumando $0{,}3A$. Para $J_*$ se vuelve al instante anterior a esta última poda.

## 2. Desplazamientos, estimaciones de parejas y poda de estrellas

Fijado $r\in P$, para $e=\{p,q\}$ fuera de $r$, $V_r(p,q)$ es el conjunto de residuos módulo $r$ de las posiciones en $I$ que aciertan las clases de $p,q$. Sea $T_e$ el conjunto de los $kpq\bmod r$ con $0<|k|\le n/(pq)$. Todos son no nulos, pues $K<r$. Si se cambia solo la clase central de una terna real y se conserva la pareja, el nuevo testigo difiere del anterior en uno de esos múltiplos de $pq$. La pertenencia a $T_e$ es solo necesaria por los extremos de $I$.

**(10)–(13).** Para $z,z'\ne0$ defino $\nu$ como el mínimo de $\max(|a_0|,|b_0|)$ entre los enteros no nulos que cumplen $a_0z'\equiv b_0z\bmod r$. Si hay una solución de altura $\le K$, un vector mínimo es primitivo por división del máximo común divisor, invertible módulo $r$. Cada solución $(k,l)$ en el cuadrado da $a_0l-b_0k\in r\mathbb Z\cap[-2K\nu,2K\nu]$. Por cada valor hay $\le1+\lfloor 2K/\nu\rfloor$ soluciones al diferir por múltiplos del vector primitivo. Esto da (11) y, para $2K\nu<r$, la recta única. Si $\nu>K$ no hay soluciones.

En $B_h\setminus\{r\}$ hay $O(\alpha Q)$ opciones para $p$ por la masa admitida y $\le1+Q/r$ para $q$ al fijar $p,k$. Dividir la cuenta por $\alpha^2 n/r$ da (12). Escribiendo $w=\log_n r$, las potencias de las dos partes, sin $1/\nu$ en la segunda, son
$$
 2v-w+a+0{,}48-1\le -0{,}136466\ldots,\qquad
 2v+a+0{,}24-1=0{,}003533\ldots .
$$
En particular para $\nu\ge r/(2K)$ ambas partes cuestan $O(n^{-0{,}136})$.

En la recta queda $mpq\equiv z/a_0\bmod r$, donde $a_0$ es la primera coordenada del vector mínimo, y $0<|m|\le n/(\nu pq)$. Se parte en bloques de razón $1+1/\log n$. Para extremos inferiores $Y_1,Y_2$ se amplía a los dos signos hasta $\lfloor n/(\nu Y_1Y_2)\rfloor$, menor que $r$. El principal de caracteres en las unidades da a lo sumo
$$
 (1+1/\log n)^2\frac{n s_{B_h}^2}{(r-1)\nu}
$$
después de incluir la diagonal para mayorar y dividir por dos por los órdenes. Los dos signos cancelan ese factor dos. Para un carácter no principal la suma incompleta en $m$ cuesta $O(\sqrt r\log r)$. En efecto el cuadrado del módulo de la suma de Gauss es $(r-1)-\sum_{t\ne1}\chi(t)=r$ sobre las unidades al poner $x=ty$. Los coeficientes aditivos normalizados tienen módulo $1/\sqrt r$ salvo el cero que se anula, y se suman las geométricas por distancia a cero. La media del cuadrado del módulo de una suma de $m_i$ primos del bloque es $\le m_i(1+Q/r)$ por ortogonalidad. Cauchy y los bloques polilogarítmicos dan en (13), tras normalizar, potencia
$$
 2v+w/2+a-1+o(1)\le -0{,}046416\ldots+o(1)<-0{,}045 .
$$
Con $z=z'$ se tiene $\nu=1$. El coeficiente principal queda por tanto $\le s^2+o(1)$ en esa escala.

**(14) y (15).** En la expansión del momento centrado, una arista aislada de multiplicidad uno da esperanza cero. Para una lista de $j$ aristas que toca $h$ vértices, sustituir $i$ factores por su media deja al menos $h-2i$ vértices y aporta $\lambda^{2i}$, con $\lambda$ la probabilidad de retención. El valor absoluto total por lista está acotado por $2^j\lambda^h$. Al recorrer cada componente en orden conexo se paga $m\lambda^2$ por su inicio, $O_j(\lambda\Delta)$ por un vértice nuevo y $O_j(1)$ por una arista entre vértices ya vistos. Hay $\le j/2$ componentes en la cuenta centrada y $\lambda\Delta\le1$ en (14). Sin centrar, el número total de inicios y adiciones es $\le j$, lo que justifica (15) incluso con $\lambda\Delta>1$.

Para (10), el grafo sobre los ofrecidos fuera de $r$ une $p,q$ cuando $z,z'\in T_{\{p,q\}}$. Su grado máximo es $\Delta\ll K(1+Q/r)$ porque $p,k,z$ fijan $q\bmod r$. Con $\lambda=t$ se tiene $t\Delta=o(1)$. La media $m t^2$ es $O(U_r)$. Con $j=30000$, la desviación $n^{0{,}0005}\sqrt{1+mt^2}$ falla con probabilidad $O(n^{-15})$ por grafo. En $\le Q^3$ grafos se conserva sobradamente $O(n^{-5})$. Respecto de $U_r$, la desviación es $O(n^{0{,}0005-\delta/2})=o(n^{-0{,}045})$. Para el otro término uso $X\ll mt^2+n^{0{,}001}$ y $0{,}001-\delta<-0{,}113$. En conjunto, para todo $r,z,z'$ admisible, el número $X$ de aristas retenidas verifica
$$
 X/U_r\ll\min(1/\nu+n^{-0{,}045},\ n^{0{,}004}/\nu+n^{-0{,}113}) .
$$
Si $z=z'$, además $X/U_r\le s^2+o(1)<1$, que da (3). Se pueden descartar directamente las muestras malas, cobrando $O(Q^3 n^{-5})$ registros en esperanza. Las cotas persisten al quitar etiquetas.

**(16)–(18).** Tomo media uniforme sobre caracteres multiplicativos, con $1\le H\le H_0<r/2$. Para $F=\sum f_x\chi(x)$ con $\sum f_x\le R$, $0\le f_x\le M$, se tiene $\mathbb E|F|^3\le R\sum f_x^2\le R^2 M$. Para $G=\sum_{0<|j|\le H}\chi(j)$ se cuentan pares de productos de tres enteros congruentes. Fijada la primera terna, hay $O(1+H^3/r)$ posibles valores del segundo producto y $O_\epsilon(H^\epsilon)$ representaciones de cada valor no nulo. Esto último usa cuatro patrones de signos y $\prod_{\ell^e\parallel |m|}\binom{e+2}2$, absorbiendo los primos grandes mediante $\binom{e+2}2\le3^e$ y una constante por cada primo pequeño. Por Hölder,
$$
 \sum_{\nu_r(x,y)\le H} f_x f_y
 \le\mathbb E|F G|^2
 \ll_\epsilon R^{4/3}M^{2/3} H^{1+\epsilon}(1+H^3/r)^{1/3}.
$$
Se suma por tramos $(H/2,H]$ desde $H_0$ hacia abajo dividiendo por $H/2$. La serie en $H^\epsilon$ da (16) con dependencia en $H_0$ incluso si es acotado.

En el traslado admitido, para $r\in B_h$, se agrupan por $x=pq\bmod r$ los pesos de las ternas ofrecidas que contienen a $r$. Sean $S_r$ la suma y $R_r=\max(S_r,\alpha^2 n/r)$. La masa máxima por producto es $\ll\alpha Q(1+Q/r)$, por lo que su cociente con $R_r$ es $\ll n^{2v+a-1}\ll n^{-0{,}236}$. Al contar desplazamientos comunes por (11), si $\nu>r/K$ basta $O(K^2/r)$. Para $\nu\le r/K$ uso (16) hasta $H_0=r/K\le n^{0{,}1401}$. Después de dividir por $R_r^2$ el término adicional tiene potencia a lo sumo
$$
 0{,}24-2(0{,}236)/3+(3(0{,}1401)-0{,}38)/3+o(1)=0{,}0961+o(1).
$$
Como $K^2/r\le n^{0{,}1}$, resulta (18) incluso incluyendo la diagonal.

**(19) y (17).** Condiciono en retener $r$ y mantengo la tabla anterior a los fallos. Sea $Y_r$ el número de ternas de $r$ marcadas y retenidas y $Z_r$ la suma de $|T_e\cap T_{e'}|$ entre sus parejas acompañantes ordenadas con extremos disjuntos. Para $Y_r^2$, la diagonal cuesta $t^2 S_r$, las parejas que comparten un extremo $O_L(t^3 S_r(K+1))$ y las disjuntas $\le t^4S_r^2$. Basta $tK=o(1)$ y $t^2R_r\ge U_r$. Para $Z_r$ la disjunción da $\mathbb E Z_r\ll t^4 R_r^2 n^{0{,}1}$ al aplicar (18). El control finito muestra el error de usar dicho factor para las vecinas. El emparejamiento final permite restringir $Z_r$ de este modo.

Markov da fallo $O(n^{-0{,}001})$ para $Z_r\le n^{0{,}101}t^4R_r^2$. Cauchy con $Y_r^2$ limita el coste condicional a $O_L(n^{-0{,}0005}t^2R_r)$. Se quitan sus registros y se poda hasta estabilizar con umbral $\max(AU_r,n^{-0{,}0005}t^2R_r)$. Cada etiqueta se cobra una vez como máximo. El coste del primer término es $\le A n\beta^2s_C\le0{,}3A n\beta^3$. Para los demás se repone $t$ por la retención del centro y se usa
$$
 \mathbb E_h\sum_{r\in B_h}R_r
 \le 3\sum_e w_e\mathbb E_h\prod_{p\in e}F_p+n\alpha^2\mathbb E_h s_{B_h}
 \ll_L n\alpha^3 .
$$
Es (8) junto con la media de la masa. Todos los otros costes son $o_L(n\beta^3)$. Al final $n^{0{,}101}t^4 R_r^2\le n^{0{,}102}d_r^2$ para las estrellas activas, lo que da (17).

## 3. Cuaternas y listas de dos y tres parejas

Dentro de una estrella superviviente de grado $d$ escribo $E_z=\{e:z\in T_e\}$, $y_z=|E_z|/d$ para $z\ne0$. Si una cuaterna acepta una segunda clase, sus cuatro parejas pertenecen al mismo $E_z$. Por unión, la proporción de fallos es a lo sumo $\sum_z (|E_z|)_4/(d)_4$. Los factoriales son descendentes. En particular $\sum_z(|E_z|)_2\le n^{0{,}102}d^2$ por (17), sin diagonal.

* Donde $y_z\le n^{-0{,}054}$ se paga $O(n^{-0{,}006})$ en cuaternas y $O(n^{0{,}048})$ en ternas de parejas.
* Para $Z=\{z:y_z\ge\lambda\}$, $N=|Z|$, Cauchy sobre las $d$ parejas da $\lambda^2N^2d\le\sum_{Z\times Z}|E_z\cap E_{z'}|$. Si $\lambda\ge n^{-0{,}054}$, se aplica el segundo término de (10). Las alturas mayores que $n^{0{,}12}$ y el error cuestan $O(N^2 U_r n^{-0{,}113})$, absorbible por $d\ge A U_r$ y $2(0{,}054)<0{,}113$. Para el resto (16) con la indicadora de $Z$ y $3(0{,}12)<u$ da $\lambda^2N^2 A\ll n^{0{,}004+o(1)}N^{4/3}$. Así $N\ll A^{-3/2}n^{0{,}006+o(1)}\lambda^{-3}$. Por niveles diádicos se paga $O(n^{-0{,}009+o(1)})$ en cuaternas hasta $y_z=n^{-0{,}015}$ y $O(n^{0{,}006+o(1)})$ en ternas hasta uno.
* Para $\lambda\ge n^{-0{,}015}$, uso el primer término de (10). Con $H_0=B_0\lambda^{-2}$ basta $B_0$ fijo suficientemente grande para absorber las alturas mayores. El error $n^{-0{,}045}=o(\lambda^2)$ también se absorbe. En (16) se tiene $H_0^3=o(r)$ y con $\epsilon=1/12$ queda $\lambda^2 N^2 A\ll N^{4/3}\lambda^{-1/6}$. Por tanto $N\ll A^{-3/2}\lambda^{-13/4}$. La suma de los niveles altos para cuaternas converge con cota $O(A^{-3/2})$.

Se pueden truncar los niveles extremos al umbral inferior de su tramo. Todas las constantes del último punto son independientes de $L$. Se fija $A\ge4$ suficientemente grande para dejar el fallo por debajo del 1 % eventualmente. Queda (4) en todas las clases módulo $r$. Para tres parejas el número medio de opciones adicionales es $O(n^{0{,}048})$. Markov, incluyendo la verdadera, da tamaño $\le n^{0{,}05}$ salvo una fracción $o(1)$ de ternas de parejas.

Para dos parejas con productos $m_i$ tomo $J_0=\lfloor n^{0{,}999}/(2Q^2)\rfloor$. Entre $0\le i,j\le J_0$ una fibra de $im_1-jm_2\bmod r$ tiene tamaño $\ge(J_0+1)^2/r$. Restar una solución de la fibra da desplazamientos comunes. Son distintos módulo $r$, pues $J_0<r$ y $m_1,m_2$ son unidades. El margen de los testigos garantiza que permanecen en $I$. Se obtienen $\ge n^{0{,}0975}/4\ge n^{0{,}09}$ opciones eventualmente. Estas opciones pertenecen a la intersección de (2), que permite cambiar los testigos y omite la lista propia del centro.

## 4. Las dos compresiones

### Con ternas, §6

Si no hay activos sirve el vacío. En otro caso se construye desde cada raíz un árbol de profundidad cuatro escogiendo cuatro parejas por nodo. Se puede evitar toda repetición de etiquetas porque en cada estrella las parejas son disjuntas, el tamaño del árbol es fijo y $d_{\min}\ge A n^\delta$. En el nodo $r$ quedan $\gg d_r^4$ cuaternas ordenadas buenas aun tras prohibir las etiquetas ya usadas. Elijo uniformemente entre ellas y fijo el orden de cada pareja. Prescribir un hijo en cada una de $h$ parejas distintas cuesta $O(d_{\min}^{-h})$ en probabilidad condicional, pues ese hijo determina toda la pareja de la estrella. Esta cuenta descansa en la unicidad de la pareja de etiquetas formada por el centro y el hijo.

**Otra prueba de (22).** Fijadas $k$ hojas y sus valores, marco sus nodos y subo una marca cuando una pareja de hijos esté completamente marcada. Los valores así propagados están forzados o son incompatibles por el uso único de la pareja de hijos en las ternas dadas. Sea $m_i$ el número de marcas a profundidad $i$ desde la raíz, $c_i$ el número de parejas a esa profundidad con alguna marca y $b_i$ el de parejas dobles. Se tiene $m_i=c_i+b_i$, $b_i\le c_i$ y $b_i\le4m_{i-1}$. Para $\gamma_0=0$ y $\gamma_i=1/2+\gamma_{i-1}/8$,
$$
 c_i-\gamma_i m_i+\gamma_{i-1}m_{i-1}
 =(1-\gamma_i)(c_i-b_i)+\gamma_{i-1}(m_{i-1}-b_i/4)\ge0 .
$$
Al sumar queda $\sum c_i\ge\gamma_4 k$ con $\gamma_4=585/1024$. Esto cuenta también las restricciones interiores cuando la raíz está fijada de antemano.

Para dos árboles independientes con la misma raíz, fijado el primero, hay un número acotado de maneras de imponer $k$ coincidencias entre hojas por ser fija la profundidad. Al revelar el segundo de arriba abajo se multiplican los costes condicionales de las parejas con al menos un hijo forzado. Por (22) la probabilidad de $\ge k$ hojas comunes es $O(d_{\min}^{-\gamma_4 k})$. No se condiciona en decisiones futuras del árbol.

Sea $X$ la probabilidad sobre el árbol de que sus $m=8^4$ hojas pertenezcan a la muestra ya sorteada con densidad $\xi=n^{-0{,}0658}$. Entonces $\mathbb EX=\xi^m$ porque son distintas. Para árboles con $k$ hojas comunes la probabilidad conjunta sobre la muestra es $\xi^{2m-k}$. Por lo anterior
$$
 \frac{\mathbb EX^2}{(\mathbb EX)^2}\le1+O\left(\sum_{k=1}^m(\xi^{-1}d_{\min}^{-\gamma_4})^k\right)
 =1+o(1),\qquad \delta\gamma_4-0{,}0658=\frac{323}{10240000}>0 .
$$
Cada raíz falla con probabilidad $o(1)$ uniforme por Cauchy. La unión de $\lceil3\log_2 n\rceil$ muestras independientes cubre todas las raíces con probabilidad $1-o(1)$ y tiene tamaño esperado $O(n^{\mu-0{,}0658}\log n)=o(n^{0{,}062})$, con margen de exponente $1/30000$. Existe una unión válida por Markov. Dadas las ternas, se prueban todas las cuaternas cuyos ocho extremos sean conocidos. Cada intersección unitaria recupera la clase verdadera y obliga a cualquier otra realización con testigos para esas ternas. La inducción desde las hojas garantiza que el procedimiento llega a todas las raíces sin conocer los árboles.

### Sin ternas, §7

Para cada $\eta\in\{0{,}04,0{,}01\}$ escribo $\sigma=n^{-\eta}$. Primero cruzo las monedas de retención con las adicionales sobre $B_h$, antes de las podas. Para $r\in P$, $1\le f<r$, $0\le j\le \lceil\log_2 K\rceil$, el grafo de (23) sobre los ofrecidos fuera de $r$ une $p,q$ cuando $\|fpq/r\|\le 2^j/K$, con distancia al entero más próximo. Cada extremo deja $O(2^j r/K)$ residuos para el otro, cada uno con $\le1+Q/r$ opciones. Por tanto $\Delta\ll 2^j Q/K$ y $m\ll 2^j\alpha Q^2/K$. Para $\lambda=t\sigma$ ambos $\lambda\Delta$ y $m\lambda^2$ son $O(2^j)$, incluso para $\eta=0{,}01$ donde $2v-0{,}24-a-2(\tau+\eta)=-0{,}001133\ldots$. Por (15) con orden 10000 el umbral $n^{0{,}001}2^j$ falla con probabilidad $O(n^{-10})$ por grafo. La unión cuesta $O(n^{-8})$.

Descarto las primeras monedas de retención con riesgo condicional de fallo $>1/4$ para algún $\eta$. Markov y la unión de los dos casos cuestan $O(n^{-8})$ en probabilidad, despreciable incluso con $Q^3$ registros. Quitar etiquetas solo puede reducir los recuentos de (23). Por ello, fijadas las primeras monedas buenas, el traslado y las marcas de ternas, la poda a los activos conserva este control al sortear las monedas adicionales. De otro modo sería injustificado tratar el conjunto activo como una muestra independiente.

En cada muestra adicional sobre activos, $\mathbb Es_S\le0{,}3\sigma\beta$, así que $s_S\le\sigma\beta$ salvo probabilidad $\le0{,}3$. Las parejas de una estrella son disjuntas. Sus éxitos tienen ley binomial de media $\sigma^2d_r\ge A n^{\delta-2\eta}$ que tiende a infinito como una potencia. Aplicando Markov a $e^{-X/2}$ se obtiene fallo $\le e^{-\mathbb EX/8}$ para la mitad de la media. La unión sobre centros cuesta $o(1)$. Como $1/4+0{,}3<1$, para cada valor de $\eta$ existe una muestra que cumple todo y conserva $\ge2\sigma^2U_r$ parejas reales en cada centro activo. Se pueden escoger por separado.

Para cualquier elección de las clases de $S$, sea $W_r(z)$ el número de parejas de $S\setminus\{r\}$ con $z\in V_r(p,q)$. La progresión de cada pareja tiene longitud $\le K+1<r$ con paso invertible. Su aportación a la media se suma sin repeticiones dentro de la pareja, dando $\bar W_r\le(1/2+o(1))\sigma^2 U_r$ por $|S|\le Q\sigma\beta$ y $Q^2=o(n)$. En la transformada sin normalizar, la geométrica de cada pareja cuesta $\ll\min(K,\|fpq/r\|^{-1})$. Agrupar por distancia y usar (23) da máximo fuera del cero $\ll K n^{0{,}001}\log n$. Al sumar sobre frecuencias, $pq$ permuta los restos no nulos, dando norma uno $\ll r|S|^2\log n$. Parseval, con divisor $r$, da
$$
 \#\{z:W_r(z)\ge2\sigma^2U_r\}\ll
 \frac{K n^{0{,}001}|S|^2\log^2 n}{\sigma^4 U_r^2}.
$$
Con $|S|\le n^{0{,}088}$ y $n^{0{,}118}$ respectivamente, las potencias antes de logaritmos son $0{,}346533\ldots$ y $0{,}286533\ldots$. Hay margen para los dos topes. El filtro admite parejas nuevas y vale para cada $r\in P$.

Ambas codificaciones cuentan también la identidad de la muestra. Sobre un conjunto activo fijo de $M$ primos, con las ternas dadas hay $\exp(O(n^{0{,}062}\log n))$ perfiles. Sin ellas, si $M\ge n^{0{,}1215}$, el coste $\exp(O(n^{0{,}118}\log n))$ es $n^{o(M)}$ y quedan $\le n^{(0{,}287+o(1))M}$ perfiles. La hipótesis de tamaño se sigue de $6J\le M^2$ si se alcanzan $n^{0{,}243}$ registros. Ninguna de las cuentas limita cuántos registros admite un perfil particular.

## 5. Qué se transfiere al #688

Las podas anteriores son compatibles y dejan en esperanza al menos $\beta^3W-0{,}3A n\beta^3-o_{A,L}(n\beta^3)$ registros. Con los cinco requisitos de §1 del autor ya probados para las realizaciones conservadas, tomar el máximo da (5) para cada $L\ge3$ fijo,
$$
 \max_C \frac{J_*(C)}{n\beta^3}\ge \frac1{3n}\sum_{y\in I}\min(D(y),L)B(D(y))-0{,}3A-o_{A,L}(1).
$$
El error es uniforme para cada perfil libre y cada familia de rotaciones. El caso vacío está incluido.

Para cada $n$ suficientemente grande bastaría **una** familia de rotaciones para la que **toda** selección admisible satisfaga $J_*(C)\le C_0 n^{0{,}243}$ con $C_0$ fijo. Por el recuento libre de parejas y $\sum_{p\in P}p^{-2}=O(n^{-u})$,
$$
 n^{-1}\sum B(D)=s^2/2-w+o(1),\qquad w=n^{-1}\sum(D-1)_+ .
$$
En el perfil minimizante, los grados menores que $L$ cuestan $\le Lw/2$ en esta media. Los demás cuestan $\le 3(C_0+0{,}3A)/L+o_{A,L}(1)$ por (5) y el tope supuesto. Por tanto se obtiene (6),
$$
 \liminf_n\min w\ge \frac{s^2/2-3(C_0+0{,}3A)/L}{1+L/2} .
$$
Primero se fija $A$ suficientemente grande. Con $C_0$ fijo se toma $L>\max(3,6(C_0+0{,}3A)/s^2)$ antes de pasar al límite. Queda una cota inferior $w_0>0$ para $\liminf\min w$ bajo la hipótesis.

Como $1/e<u$, cualquier corte fijo $c\in(\exp(-1-w_0),u)$ incluye toda la banda. En una cobertura la pérdida total normalizada es la media del grado total menos uno, a lo sumo $-1-\log c+o(1)$ por el recuento de primos y un redondeo por primo. Es al menos $\min w$ por monotonía del exceso en cada punto. Así cada tal corte quedaría excluido eventualmente y una cobertura a cualquier corte superior se extendería añadiendo clases hasta ese $c$. Tomando el ínfimo de esos $c$ resulta $\limsup\varepsilon_n\le \exp(-1-w_0)<1/e$. La banda corta y la constante desconocida impiden deducir aquí un umbral numérico como $0{,}36$.

## 6. Ciclos obligatorios y ciclos con privados

**§8.** Para precisar el alcance tomo los registros que salen de la construcción con (10) y (17). Se puede añadir la conclusión de §8 como restricción adicional en (5) cuando el número de registros alcance $n^{0{,}243}$. En cada centro se descartan como enlaces las parejas para las que más de $1/4$ de las ternas de parejas restantes completan una cuaterna mala. Por doble conteo de cuaternas señalando una pareja y (4), se descartan a lo sumo $0{,}04d_r$ enlaces.

En el grafo de las parejas del registro, el color es el tercer primo. Es simple y de coloración propia por el uso único de toda pareja. Un enlace descartado en $r$ puede invalidar dos aristas incidentes. Quedan $\ge3J-0{,}08\sum_r d_r=2{,}76J$ aristas. La traza de la cuarta potencia de la adyacencia es $\gg(J/M)^4$ por el cociente de Rayleigh del vector constante. Los paseos con vértice repetido cuestan $O(M^3)$. Para dos colores opuestos iguales, tres vértices determinan el cuarto por la coloración propia. Si el color es otro vértice, los extremos de la arista lo determinan. Ambas excepciones cuestan también $O(M^3)$. Como $4(0{,}243-\mu)=0{,}460933\ldots>0{,}46>3\mu$, quedan más de $n^{0{,}46}$ ciclos de ocho etiquetas distintas aun dividiendo entre ocho.

En cada centro, el enlace saliente permite $\gg d_r^3$ ternas de parejas que completan (4). Las de lista privada demasiado grande cuestan $o(d_r^3)$ por el apartado 3 de este dictamen. Evitar todas las etiquetas ya usadas cuesta $O(d_r^2)$ porque la estrella es un emparejamiento. Elegir sucesivamente da $\gg d_{\min}^{12}$ extensiones. En una extensión fija, dadas las 28 clases exteriores, la primera lista privada tiene $\le n^{0{,}05}$ valores. Cada uno permite a lo sumo un recorrido en sentido inverso, exigiendo intersección unitaria en cada paso y el cierre en el primero. Las dieciséis posiciones se comprueban por resto chino usando $3u>1$. La identidad $\sum_i r_i h_i=0$ se obtiene telescópicamente con $r_i h_i=x_i-x_{i-1}$, y por sí sola carece del test de listas.

**§9.** Para cualquier grafo simple con vértices más aristas $\le n^g$, $g=0{,}126$, asigno primero los primos de los vértices y después uno privado por arista. Hay $\ge(s+o(1))n^u$ primos disponibles. Al añadir una etiqueta, las exclusiones por distancia y por (1) cuestan $O(n^{g+0{,}248}+n^{2g+0{,}001+v-u})$ por la cuenta de dos etiquetas fijas de §1. Para el privado $r$ de $\{p,q\}$, evitar (24) cuesta además $O(n^{0{,}34})$ por divisores de $a'pq-b'\ne0$ con $1\le a'\le n^{0{,}14}$ y $|b'|\le n^{0{,}20}$. Todas las potencias son menores que $u$. La masa y el espacio para separar las coordenadas de los vértices se justifican por $g+b<u$, con $b=757/3000$.

En $[n/4,n/2]$ quedan $N\asymp n/(pq)\gg n^{1-2v}$ posiciones de la pareja. Sea $H_1=\lfloor n^{0{,}14}\rfloor$. Por (24) las frecuencias $apq/r$ para $0\le a\le H_1$ están separadas en el círculo por $\ge n^{0{,}20}/r$. Ordenar las distancias al cero en ambos sentidos y sumar las geométricas da $\sum_{1\le a\le H_1}|S_a|\ll r n^{-0{,}20}\log n=o(N)$ ya que $v-0{,}20<1-2v$. El corrimiento $c_r$ solo cambia la fase.

El núcleo de Fejér de orden $H_1$ tiene integral uno, coeficientes de módulo $\le1$ y cola puntual $\ll 1/(H_1\|x\|^2)$. Convolucionado con la mitad central del arco ofrecido tiene media $\sim\alpha/2$ y demás coeficientes $O(\alpha)$. Fuera del arco completo vale $O(1/(H_1\alpha))=o(\alpha)$ por $2a<0{,}14$, con $a=1/300$. Quedan $\gg\alpha N$ puntos ofrecidos. En un conflicto de coordenadas la longitud angular es a lo sumo $2/(tr)$. Un núcleo de orden $\lfloor tr/8\rfloor\le H_1$ centrado allí vale $\gg tr$ en todo el intervalo por la razón de senos. Su suma es $O(N)$ por (25), de modo que se pierden $O(n^g N/(t n^u))=o(\alpha N)$ puntos entre todos los conflictos.

Por $N<n^u$ y el paso invertible cada otra etiqueta ya asignada elimina a lo sumo una posición, y cada testigo previo elimina a lo sumo una por la nueva clase. El coste es $O(n^g)=o(\alpha N)$ por $g+a<1-2v$. Se puede continuar sin estropear los aciertos anteriores. Esto mantiene grado exacto y unicidad de la pareja simultáneamente. Permite, por ejemplo, un ciclo con $\lfloor n^{0{,}125}\rfloor$ vecinos privados por centro, pero las etiquetas privadas de grado uno quedan por debajo del mínimo exigido en $J$. [B-116](../../packets/ciclosprimos/informe.md) sirve de comparación. Aquí no se necesita su entrada sobre progresiones de primos.

**Primer ensayo pendiente.** Contar para una sola realización los pares de caminos de longitud dos con los mismos extremos, verificando los enlaces de ambos caminos con las mismas clases exteriores en los primos compartidos. Cumplir una cota $O(n^{4\cdot0{,}243}/M^4)$ para los ciclos admisibles tras la poda en el régimen de §8 bastaría al comparar con $\gg(J/M)^4$. No se debe multiplicar por el número de extensiones en un solo lado de la comparación ni reiniciar las clases en cada ciclo.

## 7. Intento de falsación con cuatro centros y un exterior común

En $n=10^{32}$ fijé las 32 etiquetas de un ciclo con tres parejas privadas por centro. El [control independiente](control.py) solo recibe sus identidades y las clases de los 28 primos exteriores. Verifica la primalidad por divisiones de prueba entre todos los impares desde tres hasta la raíz. Verifica los extremos de la banda por potencias enteras. Hay 48 parejas distintas en las 16 ternas. Con rotaciones cero y testigos en $[n/4,n/2]$ se obtienen **dos soluciones** en el orden de los centros de la tabla.

| Centro | Clase en la primera solución | Clase en la segunda |
|---|---:|---:|
| 1445500000027 | 16800710041 | 407248448210 |
| 1445820000007 | 728627111503 | 990965862144 |
| 1446140000003 | 866101584403 | 256094996884 |
| 1446460000003 | 697009811037 | 799726993397 |

En cada solución hay una clase por primo. Se comprueban masa, listas, separaciones y (1) en todos los órdenes. Aquí $n^{1/2000}<2$. También se satisface (24) por arista usando el último primo de cada terna como privado. Para (3) incluso $\binom{32}2\le n^\delta$ basta.

**Cómo se obtuvo el caso.** En la búsqueda escogí diferencias entre dos testigos de cada arco divisibles por su color y congruentes entre arcos adyacentes módulo el centro compartido, cerrando el último arco por resto chino. Para cada pareja lateral busqué un producto $pq$ con un múltiplo de módulo menor que $n/5$ en la diferencia requerida módulo su centro. De esta forma se pueden mover los dos testigos sin cambiar los residuos exteriores. La búsqueda inicial usó Python y SymPy para localizar primos. La comprobación de los datos conservados es determinista y solo necesita la biblioteca estándar.

**Enumeración completa del test local.** Para intersectar dos listas de (2), con orígenes $x_i$ y pasos $m_i$ de las progresiones, se imponen
$$
 x_1+k m_1\in I,\quad x_2+l m_2\in I,\qquad
 l\equiv (x_1-x_2)m_2^{-1}+k m_1 m_2^{-1}\pmod r .
$$
Al restar a $l$ el término constante queda una retícula con base $(1,m_1m_2^{-1}\bmod r),(0,r)$. El control reduce la base por intercambios y restas de múltiplos enteros, comprueba los residuos y fija determinante $r$. Para la base resultante $u,v$ y el punto $X=A u+B v$ del rectángulo, $B=\det(u,X)/r$ queda entre los extremos dados por las esquinas. Para cada $B$ se intersecan los dos intervalos enteros de $A$. Esto enumera exactamente los desplazamientos comunes. También contrasté el algoritmo con 3352 enumeraciones directas pequeñas.

Se filtra por la tercera pareja mediante resto chino. Las cuatro listas privadas tienen tamaños $11,5,8,7$, todos $\le n^{0{,}05}$. Entre sus 3080 vectores hay cuatro soluciones del test unitario de los arcos. Se recupera el mismo conjunto de soluciones al recorrer el ciclo desde cada una de las cuatro raíces posibles. Las cuatro soluciones tienen dieciséis testigos distintos de grado exacto tres en $I$. Tres caben en las listas sin rotación y dos, las de la tabla, tienen todos sus testigos en $[n/4,n/2]$. En estas dos se comprueba que cada dos parejas de una estrella central conservan al menos $n^{0{,}09}$ opciones y que las **40** cuaternas centrales ensayadas dan intersección unitaria.

Esto refuta deducir unicidad del vector a partir de las intersecciones unitarias locales y los datos exteriores de una extensión. Respeta el tope de §8. Los cuatro centros tienen grado cinco y las demás etiquetas grado uno en los registros. Se incumple el mínimo de grado, y en este tamaño incluso $n^{0{,}999}>n/2$. La prueba finita no satisface la hipótesis de las estrellas finales ni refuta (5). El ejemplo del autor con tres parejas ambiguas tampoco justifica una afirmación asintótica de necesidad de cuatro parejas.

## 8. Procedencia y controles

Revisión de la copia `r20/lectura_estrellas`, base de asignación `7e18ff812690b0572136c484f34e41e5761c8a3e`, cabeza y referencia local inicial `4080dccc45eaec3a4598fc3fb0e0547d0ff746bc`, versiones `29/6/51`, sin remoto. La diferencia entre ambas revisiones solo era la reserva en el catálogo. Clave de alcance `d9da64ff6d8f41309fb25326a3b0141369a12d3c91eec374c4f5d405f4e5fbb3`. Cotejé los siguientes ficheros en ambas y en la instantánea posterior de `main` `7e5ea50206196bb8bca760fc622755c2d1fb2142` (`29/6/52`), sin cambios. Revisé también `51b4afe51506601b39c98c17993b1f8bf3017f05` (`30/6/52`). El cambio de estado añade B-189, ajeno a las premisas de este dictamen. Al entregar, los 17 archivos seguían idénticos en `d73d1575779704ff7b45ef7dc7113986481c765c` (`30/6/53`).

| Fuente desde `research/` | SHA-256 |
|---|---|
| `packets/adversaria/informe.md` | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |
| `packets/ciclosprimos/alcance.md` | `6f58bdb1e60e11eb21b2c5cb51cb9c745fcbbafc772bd8f62fe6fcdf1e70a5f2` |
| `packets/ciclosprimos/informe.md` | `b459799caa176aaa3a1a50154fdccd20bd4ab9995e5716fb2764fa02ed83f334` |
| `packets/emparejadas/gate0_receipt.json` | `80b117ad2ee4767b4dbaab2de301e03318ae7662771f4347848e4bc667c135c0` |
| `packets/emparejadas/informe.md` | `c0d9b3140d50f30bc10238ca6797b41be07dfcc31259f53b6ec009a062e22b07` |
| `packets/emparejadas/verificar.py` | `92c20ee1d589e1c5b4b385c573be53b1c03bf261d397d4af27e5f6d3af83e055` |
| `packets/listas_intervalo/alcance.md` | `2f4a66ab6b8157d92521255014b6bad263a2386b0aef6a1fbb05e0c0b73a1571` |
| `packets/listas_intervalo/gate0_receipt.json` | `79a7418a1bd499d4ffdaf8188b9497ec91a8c9c6f7b34e141670f9923647fff4` |
| `packets/listas_intervalo/informe.md` | `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224` |
| `packets/listas_intervalo/verificar.py` | `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a` |
| `packets/ofertas_fijas/alcance.md` | `dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0` |
| `packets/ofertas_fijas/informe.md` | `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515` |
| `packets/poisson_minimo/informe.md` | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `reviews/doscentros/informe.md` | `1463751ddb9b8c85bbde23115752c16376b649bc1cb7f56200f41207f3f0e1f0` |
| `reviews/ley_grado/informe.md` | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| `reviews/listas_fijas/dictamen.md` | `0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3` |
| `reviews/separadas/informe.md` | `27190f18b7273427c92b5d40536d23c3211ac6cc5fa3fc60815083aaa0792958` |

Leí el informe y el verificador de B-184 completos, así como B-176 y su control. Comprobé los argumentos pertinentes de B-171 §§1–4, B-182 §§1–3 y de los recuentos de primos de la tabla. B-116 aporta contexto al contraste de ciclos. El examen del archivo, mapa, diario, intentos y antecedentes ajenos a esas implicaciones fue parcial. No se usa la ley auxiliar de B-171 §6 ni se revisan aquí las ampliaciones de otros dictámenes.

Ejecuté desde la raíz de la copia con Python 3.12.14 los seis primeros comandos también con `-O`. En las dos modalidades los resultados normales dieron código 0, los fallos intencionados 10, con idénticas salidas por caso y sin salida de error.

~~~sh
python3 -B research/reviews/estrellas/control.py
python3 -B research/reviews/estrellas/control.py --self-test
python3 -B research/packets/emparejadas/verificar.py
python3 -B research/packets/emparejadas/verificar.py --self-test
python3 -B research/packets/listas_intervalo/verificar.py
python3 -B research/packets/listas_intervalo/verificar.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier research/reviews/estrellas/control.py --strict-warnings --json
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/emparejadas --strict-warnings --require-receipt --json
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/listas_intervalo --strict-warnings --require-receipt --json
git diff --check
git diff --no-index --check /dev/null research/reviews/estrellas/control.py
git diff --no-index --check /dev/null research/reviews/estrellas/informe.md
python3 -B tools/check_public.py
~~~

El SHA-256 del control independiente es `31983e9d577ad4b966f1c8a1653d1a4a79e654f2462a6917d9c371057bfcc18e`. Además del ciclo, contrasta márgenes racionales, los 256 patrones de marcas en cada nivel, dos usos de criba, la distinción entre parejas disjuntas y vecinas en (19), las alturas, las energías y el filtro de frecuencias en todas las clases de cuatro primos pequeños. La traza se ilustra en el sistema abstracto de ternas de vectores no nulos de $\mathbb F_2^4$ de suma cero. Los casos reducidos se refieren a las identidades indicadas.

~~~text
CONTROL_OK extremos=2 marcas=1024 cribas=60 muestras=2048 alturas=888 energías=42 perfiles=5005 ciclos=2520 retículas=3352 privados=16 vectores=3080 soluciones=4 ofrecidas=3 cuaternas=40 interiores=2
VIOLATION: unicidad global con 28 clases exteriores [(16800710041, 728627111503, 866101584403, 697009811037), (407248448210, 990965862144, 256094996884, 799726993397)]
~~~

| SHA-256 de la salida estándar con salto final | Normal | `--self-test` |
|---|---|---|
| Este dictamen | `e0ae32571e12d05248eb8c14e262feeac7add0f626256b101793beb9da194268` | `82983ec21f07901afd977e7a716c02fe2052c24fca6406fc57cd09b2c212919a` |
| B-184 | `0743808c52d1fd4a0ab9f65de03acc4b7df178d73681776a7b6b9267a516ce5b` | `a16bb527d201cb87f819e2ee96bb22ee5943f3e64c766a5c986481a5bec35144` |
| B-176 | `efa495957d2025b2e80a07c566b8363b5fed7aa9bd77a3ffafb926a553c7376a` | `06d1e82606a9204b877a906d5b4b631581853a553cff7934a818ace2bfcc91bb` |

Los dos casos adversos de los autores detectaron respectivamente las tres opciones $1$, $140$ y $172$ y el acierto en $2109$. Pasaron el control estático y los dos controles con recibo, sin avisos y sin manifiestos de constantes. Las diferencias no dieron diagnósticos de espacios. En los dos ficheros nuevos el código 1 con `--no-index` indica la diferencia respecto al vacío. El control público de la copia contó 1807 archivos, 344 módulos, 169 lemas y objetivos, 47 investigaciones y 4 reservas. Estos cálculos acompañan a una revisión de prueba escrita. No se ejecutó Lean.
