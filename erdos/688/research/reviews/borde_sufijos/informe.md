# B-202 · Los máximos por sufijo y el borde de la tasa

Codex, lectura_borde, 26 de diciembre de 2026. Revisión independiente del [§8 de lectura_tardios](../tardios/informe.md#8-dos-observaciones-del-revisor-pendientes-de-otra-lectura), con las definiciones de [cargos_tardios](../../packets/cargos_tardios/informe.md) y la pregunta del [§8 de B-193](../variacion/dictamen.md).

**Dictamen favorable como prueba escrita para (R1), (R2) y (R3).** En la banda fija, con las ofertas escasas y todo $C$ antes de $B$, se puede minorar el cargo $M$ con el defecto de los sufijos. A una raíz se admite $3b=1+2a$ para filas enteras. Para $k$ fijo se admite el exceso subpolinómico de (R3) en el tope de segmentos. Sigue abierta la minoración sin defecto para todos los perfiles. El §6 de esta lectura contiene una propuesta adicional que requiere otra revisión.

**Pregunta y ensayo inicial.** Quise comprobar si partir el grupo que cruza cada corte permite optimizar los parámetros por separado con un solo error uniforme, incluso al saltar bloques en la concentración. Reconstruí (15) con dos recortes superpuestos. Para falsarla ensayé una primera etiqueta en la zona omitida, otra en el sufijo, el uso de una única parábola sin partir, y un exceso en $N$ mayor que $V_n$. El criterio de parada era reconstruir las tres implicaciones o aislar el primer fallo con su alcance recuperable y un control exacto. Los fallos que encontré afectan a las variantes alteradas.

## 1. Dominio y notación

Fijados $1/2<a<b<1$, pongo $I=\{1,\ldots,n\}$, $E$ la media uniforme sobre $I$ y $X_{p,z}$ la clase de $z$ módulo $p$ en $I$. En $(n^a,n^b]$ las ofertas se revelan en un orden fijo arbitrario y para cada primo y clase se exige casi seguramente
$$
 \mathbb P(z\in\mathcal M_p\mid\text{historia anterior de ofertas})
 \le \beta_n n/p^2,\qquad 0<\beta_n\longrightarrow0
$$
con sucesión determinista. Se eligen al final los primos usados y una clase $X_p$ por primo usado. $H$ usa primos hasta $n^a$, $C,B$ son disjuntos en la banda y $p<q$ para todo $p\in C,q\in B$. La clase de $C$ ha de estar ofrecida. Las de $H,B$ son libres, incluso si hay una oferta coincidente. Se permiten omisiones y menús vacíos.

Para una familia $A$ pongo $s_A=\sum_{p\in A}1/p$, $D_A=\sum_{p\in A}1_{X_p}$. Escribo $D=D_B$, $T=s_C$, $Y_0=\{D_H=0\}$, $Y_*=Y_0\cap\{D_C=0\}$, $v=E1_{Y_*}1_{D>0}$. En $Y_0$ atribuyo cada punto alcanzado por $C$ al **menor primo** que lo alcance. Sean $F(p)$ sus puntos, $F(P)=\bigcup_{p\in P}F(p)$, $F=F(C)$. Entonces
$$
 M=\sum_{r\in C}\left(\sum_{p\in C,\ p<r}\frac1p\right)E1_{F(r)}1_{D>0}.
$$
En la notación de [segmentos §8](../segmentos/informe.md), para $K=1$ y $\rho=1/\max(1,D)$, sumar sobre los segmentos da $\sum_\sigma L_\sigma(C)=M$ y $\sum_\sigma\bar a_\sigma=v$ porque $\rho D=1_{D>0}$ y $C$ antecede a cada fila libre. Solo hace falta la suficiencia de la observación de B-193. La igualdad (F) allí revisada tiene otro orden de los primos.

Sea $L=\log(2n)$, $\ell=\frac12\min(L,\log(1/\beta_n))$, $\theta=\sqrt\ell/L$, $V=V_n=\exp(L/\ell^{1/4})$. Para $P_i=2^{i-1}n^a<n^b$, $1\le i\le m$, los bloques son $(P_i,\min(2P_i,n^b)]$. Sea $C_i$ la parte de $C$ en el bloque, con $s_i=s_{C_i}$ y $F_i=F(C_i)$. Escribo $i(x)$ para el índice de $x\in F_i$. Los supervivientes antes de $i$ son $Y_i$, con $Y_1=Y_0$, $Y_{i+1}=Y_i\setminus F_i$, $Y_{m+1}=Y_*$. Pongo
$$
 Q_i=E1_{F_i}(D-1)_+,\quad w_i=\prod_{l<i}(1+s_l),\qquad Q_z=\sum_i z_iQ_i .
$$
Por Chebyshev $s_i\ll_a1/L$, $m=O(L)$. Por Mertens $T+s_B\le\log(b/a)+o(1)<\log 2$ eventualmente, y $|ED-s_B|\le |B|/n\le n^{b-1}$. En particular $ED\le2$. Estas entradas se obtienen también con $\psi(x)\ll x$ por los coeficientes binomiales centrales, la factorización de $\lfloor x\rfloor!$ que da $\sum_{p\le x}\log(p)/p=\log x+O(1)$ y sumación parcial. El coste de los pisos es $O(\psi(x))$ y el de las potencias propias $O(x\sum_{j\ge2}\log(j)/(j(j-1)))$.

Cada fila libre alta se parte completamente en segmentos de términos consecutivos, etiquetados por la fila. El número total tiene tope determinista $n^b\le N\le n/V^2$. Se permiten una subfamilia $A$ de la partición $\mathcal D$, con grado $d\le D$, y $P\subseteq C$ común a todos los segmentos. Partimos los bloques consecutivos en hasta $g_n$ grupos, con $g_n\log L/L\to0$ determinista. Cada grupo $J$, de inicio $R_J=\min_{i\in J}P_i$, admite un diccionario prefijado de hasta $e^{R_J}$ particiones de $I$ de hasta $R_J/L^3$ celdas. Se eligen después de ver las ofertas los perfiles, segmentos, $A,P$, grupos y particiones permitidas. Para cada sucesión admisible y cada tolerancia fija positiva, la probabilidad de que alguna elección tenga un exceso superior a la tolerancia tiende a cero. Esto expresa la uniformidad de $o_{\mathbb P}(1)$. Ni el diccionario ni la velocidad de $\beta_n$ se optimizan sobre las ofertas vistas.

## 2. La ganancia y el término cuadrático

Sea $\omega_i=P_i/(NL^2)$, $r_i=1-\omega_i$, $G_i(d)=\sum_{h=0}^{d-1}r_i^h$, $b_i(d)=r_i^d(d-1)_+$. En una celda $S$ de $J$ sea $U=S\cap\bigcup_{i\in J}F_i$. Con $z_i\ge0$, la ganancia $\mathcal L_z(A,P)$ contiene la parte geométrica $E1_{F(P)}z_i(d-G_i(d))$ y la suma de los siguientes máximos por celda, usando $i=i(x)$ en $F$.

* Para una raíz se maximiza $2tA_U-t^2B_U$ con $A_U=E1_{U\cap F(P)}z_i b_i(d)d$, $B_U=E1_U z_i b_i(d)d^2$. El dominio original es $0\le t\le\tau_J$ con $\tau_J=\min_{i\in J}\min(1/2,P_i\sqrt n/(N^{3/2}L^3 V))$. El óptimo es $\min(\tau_J,A_U/B_U)$ si $B_U>0$, y sirve cero en caso contrario. En (R3) se permite el tope $1/2$ en todos los grupos.
* Para $k\ge2$ fijo y $0\le t_l\le 1$ se usa $P_t(d)=\prod_{l=1}^k(1-t_ld)$, $\alpha_i=b_i(d)(1-P_t(d)^2)$ y el máximo de $E1_{U\cap F(P)}z_i(\alpha_i)_+-E1_U z_i(-\alpha_i)_+$. Es (17) de B-195. A una raíz también escribo $P_t(d)=1-td$ y $\alpha_i=b_i(d)(2td-t^2d^2)$.

Los máximos existen por compacidad, y los parámetros cero dan valor cero. Para $d\ge1$ se tiene $G_i(d)\ge1+b_i(d)$. Restringir el coste negativo al soporte positivo permitido solo aumenta el valor, por lo que $0\le\mathcal L_z(A,P)\le E1_{F(P)}z_i(d-1)_+$. Si toda una parte $U$ está seleccionada, las dos recetas dan allí el integrando $z_i(d-G_i(d)+\alpha_i)$ con los parámetros correspondientes. Con $P$ parcial, la parábola exige **todo** $U$ en $B_U$ aunque el numerador esté restringido.

## 3. Reconstrucción de (15) con cortes y del borde (R3)

Formulo el paso que hay que conservar. Para $z=\mathbf1$ o $z=w$ y $u_i(d)=E1_{Y_i}1_{d>0}$ se necesita simultáneamente
$$
 \sum_i z_i s_{P\cap C_i} u_{i+1}(d)+\mathcal L_z(A,P)
 \le E1_{F(P)}z_i d+o_{\mathbb P}(1). \tag{15}
$$
Compruebo el argumento también si para cualquier $j$ se parte antes de $j$ el grupo que cruza dicho corte, conservando el diccionario, la partición elegida y el dominio de parámetros de su padre. Cada aplicación añade a lo sumo un grupo. No se parte a la vez en $m$ grupos.

### Los dos estimadores y sus momentos

Fijo $0<\eta<1/10$ recíproco de un entero. En un bloque abrevio $\omega=\omega_i$, $r=r_i$. Al muestrear segmentos independientemente con tasa $\omega$ el recuento en un punto de grado $d$ es $X\sim\operatorname{Bin}(d,\omega)$. El polinomio $(d-1)(1-P_t(d)^2)$ se anula en $0,1$ y tiene desarrollo $\sum_{j=2}^{2k+1}c_j(d)_j$ en factoriales decrecientes. En $d=0$ coincide con la versión con parte positiva. Los coeficientes son $O_k(1)$. Como
$$
 \mathbb E[j!(r/\omega)^j1_{X=j}]=r^d(d)_j,
$$
al restar de $1_{X>0}/\omega$ la combinación de esos átomos con coeficientes $(1-\eta)c_j$ se obtiene un estimador $R_t$ de media
$$
 y^{(i)}_t(d)=G_i(d)-(1-\eta)\alpha_i\ge\max(1_{d>0},\eta G_i(d)).
$$
Para $k=1$ los dos coeficientes $c_j$ son $2t-2t^2,-t^2$. El módulo es $O(H_i)$ con $H_i=\omega_i^{-1}+\tau_i^2\omega_i^{-3}$, donde $\tau_i$ es el tope del bloque. En media, los módulos de los correctores suman a lo sumo $b_i(d)(2td+(td)^2)$. Para $td\le4$ esto es $O(G_i(d))$, para $td>4$ es $O(b_i(d)((td)^2-2td))$. De ahí $\mathbb E R_t^2\ll_\eta H_i y^{(i)}_t(d)$. Con el tope original $(p/n)H_i\le(2L^2+2)/V^2$ para $p$ del bloque. Con el tope $1/2$ basta $H_i\ll\omega_i^{-3}$.

Para $k\ge2$ el módulo es $O_k(\omega^{-(2k+1)})$ y por disjunción de los átomos el segundo momento está acotado, salvo constante de $k$, por
$$
 G_i(d)/\omega+r^d\sum_{j=2}^{2k+1} c_j^2 \omega^{-j}(d)_j .
$$
Los grados cero y uno son inmediatos. Para $d\ge2$ distinguí dos casos.

1. Si cada $t_l d$ está fuera de $(1/2,2)$, entonces $1+t_ld\le3|1-t_ld|$. Desarrollar en potencias y después en factoriales cuesta un factor acotado en función de $k$ en la suma ponderada de módulos, porque el cambio de base es triangular y $d\ge1$. Así $\sum_j|c_j|d^j\ll_k d\prod_l(1+t_ld)^2\ll_k dP_t(d)^2$. Basta el exponente $2k+1$, pues $y^{(i)}_t(d)\ge(1-\eta)b_i(d)P_t(d)^2$.
2. Si algún $t_ld$ está en $(1/2,2)$, los dos grados superiores conservan respectivamente dos y al menos una copia de ese $t_l$ al expandir. Por triangularidad $c_{2k+1}=O_k(d^{-2})$ y $c_{2k}=O_k(d^{-1})$. De $G_i(d)\ge(d/2)r^{d/2}$ y $r^{d/2}\le e^{-\omega d/2}$ se obtiene $r^dd^{1+h}\ll_h\omega^{-h}G_i(d)$ para $h\ge0$ fijo. Tras cuadrar los coeficientes, los exponentes de $1/\omega$ de los grados $2k+1$, $2k$ y los demás son a lo sumo $2k+1+\max(0,2k-4)$, $2k+\max(0,2k-3)$ y $4k-3$.

Por tanto para $R=\max(2k+1,4k-3)$, incluida $R=3$ a una raíz con tope $1/2$, el módulo es $O_k(\omega^{-R})$ y $\mathbb E R_t^2\ll_{k,\eta}\omega^{-R}y^{(i)}_t(d)$. No se supone positividad del valor observado.

Para las filas ofrecidas se usa el núcleo de [B-180 §2](../../packets/primer_acierto/informe.md). Reconstruí su uniformidad en la tasa. Con $h(y)=\int_0^1e^{-Aty}\,dt$, $f(z)=1-h(1/(1-z))$, $A$ grande fijo, vale $|1-f|\le4/A$ en el disco unidad. Para los coeficientes $q_j$ de $f/f(0)$ tenemos $q_0=1$, $\sum_{j>0}q_j^2\le\eta$ por Parseval sobre $(1-f)/f(0)$ omitiendo la constante. Los coeficientes $u_l$ de
$$
 \left(\theta+\frac{1-\theta}{y}\right)\frac{1-h(y)}{f(0)},
 \qquad y=\frac{1/(1-w)-(1-\theta)}{\theta},
$$
son $\exp(O_\eta(1)/\theta)$ en módulo por Cauchy. La singularidad es evitable, pues $(1-h(y))/y=\int_0^1\int_0^t A e^{-Asy}\,ds\,dt$ y $\Re y>1-1/(2\theta)$. Sustituir $w=\theta z/(1-(1-\theta)z)$ y dividir por $1-(1-\theta)z$ da $f(z)/f(0)$, luego $q_j=\mathbb E u_{\operatorname{Bin}(j,\theta)}$.

Con tres recuentos independientes $N_l$ sobre las mismas $j$ filas, de tasas $2\theta,2\theta,\theta$, y $m_0=(1-2\theta)/(1-\theta)$, el núcleo
$$
 Z=(m_0/2)^{N_1+N_2}u_{N_1}u_{N_2}+\eta\theta 1_{N_3=0}
$$
tiene media $k_j=m_0^{2j}q_j^2+\eta\theta(1-\theta)^j$. El peso $(m_0/2)^l$ transforma el átomo $l$ de tasa $2\theta$ en $m_0^j$ veces el de tasa $\theta$. Así $k_j\ge1_{j=0}$, $\sum_{j\ge0}k_j\le1+2\eta$. Como $m_0\le1-\theta$ y el cuadrado del peso no lo supera, $|Z|\le C_n$, $\mathbb E Z^2\le C_n k_j$ con $C_n=\exp(O_\eta(L/\sqrt\ell))=V^{o(1)}$, incluido el factor $1/(\eta\theta)$ debido a la tercera muestra. La sucesión $k_j$ es común a toda la banda.

### Recorte que absorbe el exceso

Para $k$ fijo se propone
$$
 \delta_*=a+\frac{1-a}{R},\qquad n^b\le N\le n^{\delta_*+o(1)} . \tag{R3}
$$
Implica $b\le\delta_*<1$ y $N\le n/V^2$ eventualmente. Pongo $D_n=\max(1,N/n^{\delta_*})$, de modo que $\log D_n=o(L)$ sin comparar su crecimiento con el de $V$. Solo en la concentración se omiten los bloques con
$$
 P_i<R_{J'}L^2 \quad\text{o}\quad P_i<n^a V D_n^{R/(R-1)}
$$
donde $J'$ es el grupo tras el posible corte. El segundo recorte se hace **una sola vez en la banda**. Por el número de bloques diádicos y la cota de $s_i$, la masa total omitida es
$$
 O_a\left(\frac{(g_n+1)\log L+1+\log V+\log D_n}{L}\right)=o(1).
$$
Para todo bloque tratado y $p$ del bloque,
$$
 \frac pn\omega_i^{-R}C_n
 \le 2L^{2R} C_n\,\frac{N^R}{nP_i^{R-1}}
 \le 2L^{2R} C_n\,V^{1-R}\le V^{-1}
$$
eventualmente, aun multiplicando por las constantes fijas de momentos. En efecto $R\delta_*=1+(R-1)a$, el denominador cancela $D_n^R$, $\log V\gg L^{3/4}$ y $\log C_n=o(\log V)$. Para $R=3$ queda $V^{-2}$ antes de los factores menores. Con el umbral incorrecto $n^a V D_n$ quedaría además $D_n$, que puede exceder cualquier potencia fija de $V$. Un exceso fijo en el exponente de $N$ impediría deducir masa despreciable de este recorte. Para la parábola con el tope original fuera de (R3) bastan el primer recorte y la cota anterior de $(p/n)H_i$.

### Consultas, descripción de grupos y listas

En cada $J'$ se registran íntegramente $H$ y los primos usados por $C$ en todos los grupos anteriores con sus clases. Sea $Y^{J'}$ su conjunto de supervivientes. El índice $j_p$ cuenta los aciertos de $C$ en $J'$ de primo estrictamente menor que $p$. En las tres muestras de $C$ se usan filas de $J'$ hasta el fin del bloque y para cada consulta se conservan solo las de primo menor. En la muestra independiente de segmentos de $A$ se suprimen todos los de la propia fila de $p$, si existe. Denoto por $d_{-p}$ el grado tras esa supresión antes del muestreo. Con $T_{p,z}f=pE1_{X_{p,z}}f$, la media de la consulta es
$$
 y_{p,z}=T_{p,z}\left(1_{Y^{J'}}y^{(i)}_{t(x)}(d_{-p}) k_{j_p}\right).
$$
En este subíndice $z$ es un residuo. Se emplea el parámetro en la celda **entera**, redondeado hacia abajo en malla de paso $n^{-12}$ para $k=1$ o $n^{-4k-10}$ para $k\ge2$.

Para un perfil y una consulta fijos, cada moneda usada pertenece a una fila de primo $q\ne p$ y afecta como máximo a una posición de $X_{p,z}$ porque $pq>n$. Así hay independencia entre posiciones. Los momentos y el recorte dan módulo de cada sumando centrado normalizado $\le1/V$ y varianza de la suma $\le y_{p,z}/V$. Bernstein con umbral $\eta(1+y_{p,z})$ cuesta $\le2e^{-c_\eta V}$ por consulta, usando $y_{p,z}\ge0$. Esto absorbe menos de $n^2$ consultas por bloque. Los tamaños esperados de las muestras son $\le P_i/L^2$ para segmentos y $O_a(\theta P_i/L)$ para cada muestra de $C$. Markov con techos de constantes grandes por estas cotas deja probabilidad conjunta mayor que $1/2$. Existe entonces una realización de tamaño permitido con $|\widehat y-y|\le\eta(1+y)$ en toda consulta del bloque. Esta existencia para cada perfil usa monedas auxiliares.

Cada grupo partido hereda a lo sumo $R_J/L^3\le R_{J'}/L^3$ celdas, con $\log$ del tamaño del diccionario $\le R_J\le R_{J'}$. Identificar los extremos del padre y el corte entre $O(L)$ índices cuesta $O(\log L)$ bits. No supongo que la unión de todos los diccionarios heredados siga teniendo literalmente tamaño $\le e^{R_{J'}}$. Se enumera también el padre. Con los prefijos completos, las muestras descritas por pares de enteros para las filas y ternas para los segmentos, las celdas, los parámetros de malla y una media redondeada, el logaritmo del número de palabras vale a lo sumo
$$
 O_{a,k}((R_{J'}+1)L+P_i/L+\theta P_i+\log L)+O_\eta(1)=o(\ell P_i/L).
$$
Se usan $R_{J'}L\le P_i/L$ y $\sqrt{\ell}=o(\ell)$. Tras cortar hay que volver a omitir los bloques iniciales de la mitad derecha para pagar su nuevo prefijo completo.

Las listas $\mathcal B_p$ que corresponden a una palabra se prefijan. Escribo $W_i=\sum_{p\ \mathrm{del\ bloque}} n|\mathcal B_p|/p^3$. Si $H_p$ indica que el menú toca la lista, la unión condicional y la secante $e^{\ell P_i/p}-1\le(P_i/p)(e^\ell-1)$ dan
$$
 \mathbb E(e^{\ell P_iH_p/p}\mid\text{historia})\le
 \exp(P_i e^\ell\beta_n n|\mathcal B_p|/p^3).
$$
Se itera según la revelación, con factores uno en los demás primos. Para $\lambda>0$ fijo, la probabilidad de superar $\beta_n e^\ell W_i/\ell+\lambda/L$ en $\sum H_p/p$ es $\le e^{-\ell P_i\lambda/L}$. La unión cubre todas las palabras y bloques tratados con fallo $o(1)$. Solo ahora se eligen las palabras buenas para el perfil final.

### La criba sigue siendo global

Se usa [B-163 (4)](../../packets/poisson_altos/informe.md) para una función real común $g$,
$$
 \sum_{n^a<p\le n^b}\frac n{p^3}\sum_z|T_{p,z}g-Eg|^2\ll_a Eg^2 .
$$
Comprobé el paso que elimina el factor del número de bloques. Por ortogonalidad la suma es $n^{-2}\sum_{p,1\le j<p}(n/p^2)|\widehat g(j/p)|^2$ con transformada sin normalizar. En arcos de largo $1/n$ la multiplicidad ponderada es acotada. En efecto, para cada centro $t$ fijo por el principio del palomar una aproximación común a todos los bloques, $(h,d_0)=1$, $d_0\le\sqrt n$, $\lambda_0=\max(d_0,n|d_0t-h|)\le2\sqrt n$. Levantando $j$ con $|j-pt|\le p/n$, en $P<p\le2P$ se tiene
$$
 1\le |v_0|=|d_0j-hp|\le4\lambda_0P/n,\quad (v_0,d_0)=1,\quad
 |v_0-p(d_0t-h)|\le2d_0P/n .
$$
Fijar $v_0$ fija la progresión coprima de paso $d_0$, con $U=\lceil4P/\lambda_0\rceil+2$ índices posibles por el bloque o por la última desigualdad. Aquí $p>\sqrt U$ y $\log U\gg_a L$. Para $m'$ índices primos de esa progresión, las frecuencias reducidas de denominador libre de cuadrados $r\le\sqrt U$ coprimo con $d_0$ dan energía $\ge(m')^2/\varphi(r)$ al trasladar por la raíz módulo $r$, sumar por resto chino y aplicar Cauchy. La separación $1/U$ da energía total $O(Um')$ por la media en arcos más la integral del módulo de la derivada del cuadrado, con Cauchy y Parseval. La suma de $1/\varphi(r)$ domina la suma armónica de los coprimos hasta $\sqrt U$ por agrupación según radical, y esta domina $\varphi(d_0)/d_0$ veces la suma completa al separar la parte soportada en primos de $d_0$. Se deduce $m'\ll U d_0/(\varphi(d_0)\log U)$. Sumando primero en $P\ge |v_0|n/(4\lambda_0)$ se obtiene peso $\ll_a d_0/(\varphi(d_0)|v_0|L)$. En la suma sobre $1\le|v_0|\le n$ se cancela el factor aritmético porque los productos $l|v_0|$ con $l\mid d_0$ son distintos para pares distintos de $l,|v_0|$ y $\sum_{l\mid d_0}1/l\ge d_0/(2\varphi(d_0))$. Aplicar ahora el mismo argumento de arcos con la multiplicidad ponderada obtenida prueba la criba.

En los bloques tratados pongo $g_i=1_{Y_{i+1}}1_{d>0}$ y $a'_i=\eta\lfloor u_{i+1}(d)/\eta\rfloor$. En esos supervivientes $j_p=0$ y la máscara del grupo vale uno. Fuera de la única clase propia si $p\in B$, se cumple $T_{p,z}g_i\le y_{p,z}$. Se marca $\widehat y<a'_i-5\eta$. La aproximación anterior implica $y<a'_i-\eta$ en toda marca y $y\ge u_{i+1}(d)-10\eta$ fuera. Para cada valor de $a'_i$ tomo el último índice tratado $l$ con ese valor, **a través de todos los grupos**. Aun con cortes y omisiones, $g_l\le g_i$ y $Eg_l\ge a'_i$. Toda marca ajena exige discrepancia mayor que $\eta$ en $g_l$. La criba para las $O(1/\eta)$ funciones, de segundo momento $\le1$, y el coste propio $n\sum_{p>n^a}p^{-3}=O(n^{1-2a})$ dan $\sum W_i=O_{a,\eta}(1)$ en los bloques tratados.

Como $\beta_n e^\ell\le\sqrt{\beta_n}$, la masa de elecciones marcadas es $O_a(\lambda)+o(1)$. A la izquierda de (15), sin la ganancia, los bloques omitidos cuestan $o(1)$ porque $u_{i+1}(d)\le1$ y $z_i\le e^T$. A la derecha **se añaden todas sus medias** $y_{p,b_p}\ge0$, siendo $b_p$ la clase elegida. No se necesita una cota superior para cada consulta omitida. Al quitar el redondeo el cambio de la media por posición es $O_k(n^{2k+1})$ por unidad de cambio de cada parámetro, por la regla del producto y $d\le n$. Las mallas dan $o(1)$ al usar $k_j\le2$, $T_{p,z}1_I\le2$ y $s_C=O(1)$. Se obtiene (14) del autor con la suma de **todos** los bloques,
$$
 \sum_i z_i s_{P\cap C_i}u_{i+1}(d)\le
 \sum_{p\in P}\frac{z_{i(p)}}p y_{p,b_p}+O_a(\eta+\lambda)+o(1).
$$

### Cobro sobre los primeros aciertos

Al expandir la derecha, $p$ se cancela y ninguna fila de $B$ se suprime para $p\in P$. Una posición solo puede contribuir en el grupo de su primer acierto. Los grupos anteriores no la tocan y los posteriores la excluyen. En su grupo, los índices de **todos** sus aciertos son $0,1,\ldots$, incluidos los de bloques omitidos. Se puede cobrar una unidad en el primero si pertenece a $P$ y los coeficientes restantes suman $\le2\eta$. Aun si el primero queda fuera de $P$, el resto cumple la misma cota.

Si el primero está en $i$, los siguientes del grupo usan el mismo parámetro y $r_l\le r_i$ para $l\ge i$. A una raíz la media posterior queda entre cero y $d+t^2 b_i(d)d^2$. La elección del máximo y Cauchy dan $t^2B_U\le tA_U\le E1_{U\cap F(P)}z_i b_i(d)$, incluido el caso de momento nulo. Con varias raíces $(-\alpha_l)_+\le(-\alpha_i)_+$ y por optimalidad su coste ponderado en $U$ no supera la parte positiva en $U\cap F(P)$. Por $1\le z_i\le e^T$ y $Ed\le2$ los sobrantes cuestan $O(\eta)$. Para la unidad inicial se puede extender el coste negativo a $U$ completo al mayorar el cargo. Sustituir $1-\eta$ por uno en la corrección óptima cuesta $O(\eta)$ por su cota superior. El resultado es $E1_{F(P)}z_i d-\mathcal L_z(A,P)+O(\eta)$, que prueba (15) al elegir $\eta,\lambda$ pequeños antes de $n$.

Queda verificado (R3) para (15), incluidos todos los cortes simples anteriores. Los pasos algebraicos del autor se conservan. Con $z=\mathbf1$ se usa $1_{d>0}\ge\rho d$ y se descompone $Y_{i+1}$ en $Y_*$ y los primeros aciertos posteriores. Reponer pares del mismo bloque cuesta a lo sumo $(\max s_i)Ed=o(1)$, lo que da (5), y con $A=\mathcal D,P=C$ da (3). La aditividad en $P$ de las diferencias $x_\sigma$ de (5) permite elegir los segmentos de signo positivo y luego aplicar (5) al complemento de etiquetas en la familia completa, pues $|x_\sigma(P)|=2(x_\sigma(P))_++x_\sigma(C\setminus P)-x_\sigma(C)$. El conjunto de etiquetas sigue siendo común. Con $z=w$, la identidad ponderada del apartado siguiente y $u_1(D)=ED-\Gamma-\Delta-Q_{\mathbf1}$ dan (4), donde $\Gamma=E1_{I\setminus Y_0}D$, $\Delta=E1_{Y_*}(D-1)_+$. No se vuelve a sumar $M$ en (4).

## 4. Minoración de $M$ por sufijos

Desde aquí $A=\mathcal D$, $d=D$, $u_i=u_i(D)$, $u_{m+1}=v$, $l_i=u_i-u_{i+1}=E1_{F_i}1_{D>0}$. Como $u_{i+1}-v=\sum_{r>i}l_r$, se tiene
$$
 M_0=\sum_i s_i(u_{i+1}-v)=\sum_{i<r}s_i l_r,\qquad
 0\le M-M_0\le(\max_i s_i)\sum_i l_i\le\max_i s_i.
$$
Pongo $d'_i=(1+s_i)u_{i+1}-u_i$. Al sumar sin peso y con peso se obtiene
$$
 \sum_i d'_i=M_0+(1+T)v-u_1,\qquad
 \sum_i w_i d'_i=w_{m+1}v-u_1 .
$$
Por diferencia,
$$
 M_0=(w_{m+1}-1-T)v-\sum_i(w_i-1)d'_i .
$$
El signo menos pide **mayorar** la deuda. Además, $0\le T-\log w_{m+1}\le\frac12\sum_i s_i^2=O_a(1/L)$ y por tanto $w_{m+1}=e^T+O_a(1/L)$.

Para $j=2,\ldots,m$ uso $P^{(j)}=\bigcup_{i\ge j} C_i$ y el corte simple de §3. La ganancia plana $\Lambda_j$ es la suma, sobre la parte derecha, de los máximos de
$$
 E1_{U\cap F(P^{(j)})}\big(D-G_i(D)+b_i(D)(1-P_t(D)^2)\big)
$$
con $U$ de las celdas originales e índices $i=i(x)$. En la parte izquierda son óptimos los parámetros cero. El prefijo de la derecha conserva todos los primeros aciertos anteriores a $j$ en la máscara que los excluye. Así la derecha solo cobra puntos cuya primera etiqueta está seleccionada. Partir no disminuye la ganancia con $P^{(j)}$. En la parábola se conserva el numerador y se quita del denominador la porción ya excluida por la máscara. Para (17) se elimina un coste negativo en la izquierda. Dentro de un grupo sin reinicio no se autoriza recortar el denominador de ese modo.

Como $E1_{F_i}D=l_i+Q_i$, (15) para este sufijo da simultáneamente
$$
 \sum_{i\ge j}d'_i\le \sum_{i\ge j}Q_i-\Lambda_j+o_{\mathbb P}(1).
$$
Sea $\Delta w_j=w_j-w_{j-1}=s_{j-1}w_{j-1}\ge0$. Para cualquier vector $f$ vale $\sum_i(w_i-1)f_i=\sum_{j=2}^m\Delta w_j\sum_{i\ge j} f_i$. La masa de estos multiplicadores, aun aleatorios, es $w_m-1\le e^T-1$. Por tanto se multiplica el supremo de los errores por una constante acotada. Sustituir en la identidad de $M_0$ y usar $M\ge M_0$ da
$$
 M\ge(e^T-1-T)v-Q_{w-\mathbf1}
     +\sum_{j=2}^m\Delta w_j\Lambda_j-o_{\mathbb P}(1). \tag{R1}
$$

Para comparar máximos, fijo un optimizador de $\mathcal L_{w-\mathbf1}(\mathcal D,C)$ por celda original. Sus pesos pueden anularse. En cada sufijo evalúo la función en esos mismos parámetros a la derecha y en cero a la izquierda. El valor obtenido está por debajo de $\Lambda_j$. Cada punto de $F_i$ aparece para $2\le j\le i$, con suma de coeficientes $w_i-1$, también si su contribución polinómica individual es negativa. Primero se suman los valores a parámetros fijos, y solo luego se usa que son óptimos para la expresión ponderada. Se obtiene
$$
 0\le\mathcal L_{w-\mathbf1}(\mathcal D,C)
 \le \sum_{j=2}^m\Delta w_j\Lambda_j\le Q_{w-\mathbf1}.
$$
La última desigualdad se aplica por sufijo usando la cota de §2. En consecuencia
$$
 M\ge(e^T-1-T)v-
 \left[Q_{w-\mathbf1}-\mathcal L_{w-\mathbf1}(\mathcal D,C)\right]
 -o_{\mathbb P}(1). \tag{R2}
$$
La prueba no aplica (15) con $z=w-\mathbf1$. Esa aplicación directa perdería la justificación del pago de sobrantes cuando el primer peso fuese nulo. Los bloques sin selección, los momentos nulos y el caso de suma vacía no requieren divisiones.

## 5. Alcance y ensayos de falsación

Si el corchete de (R2) tiende uniformemente a cero en probabilidad para los perfiles considerados, se obtiene la condición de [B-193 §8](../variacion/dictamen.md) a altura uno. En efecto (3) implica $s_B-(1+T)v\ge M+\Gamma+\Delta+\mathcal L_{\mathbf1}-o_{\mathbb P}(1)$, y por no negatividad $e^Tv\le s_B+o_{\mathbb P}(1)$. La ley del átomo cero de [B-163 y B-167](../../packets/poisson_altos/alcance.md) da entonces para los huecos
$$
 h/n=E1_{Y_*}-v\ge e^{-T}(E1_{Y_0}-s_B)-o_{\mathbb P}(1).
$$
Esta es una condición suficiente. No probé la recíproca. Para recordar la uniformidad de la entrada, en [B-163 §§3–5](../../packets/poisson_altos/informe.md) se divide en tramos de anchura $v'-u<1-b$. Para $U=n^{b+v'-1}$, observar un primo uniforme de la banda para aproximar una consulta de grado sin la fila propia da, tras escalar, un valor en $[0,U]$ porque $pq>n$. Para precisión $\epsilon(t+y)$, a media $y$, bastan $O_\epsilon((U/t)L)$ observaciones por Bernstein en todas las consultas. A cada registro con media redondeada se asigna de antemano un representante de segundo momento mínimo. Una desviación $>t$ se transmite al umbral $t/2$ eligiendo $\epsilon=\eta/100$, paso de media $\eta/16$ y $t\ge\eta$. La clase propia adicional solo se precisa para $t<4$, pues a nivel superior el desvío solo puede ser positivo y reponer la fila lo conserva. Por la criba el coste de listas es $O_a(\beta_n(1+ED_C^2)/t^2)$ al tomar el grado de $C$. La cola $e^{-n^{u-\kappa}/(2t)}$ para $0<\kappa<1-b-v'+u$ cubre la descripción de longitud $O_\eta(UL^2/t)$. Sumar con pesos $2t$ en niveles diádicos y usar las parejas ordenadas da
$$
 |ED_C^2-(1+T)ED_C|\le o_{\mathbb P}(1)(1+ED_C^2).
$$
Se absorbe para obtener $ED_C^2=T+T^2+o_{\mathbb P}(1)$ simultáneamente para cada subfamilia. En $m'$ tramos finos fijos se deja una franja inicial de ancho $(b-a)/(m')^2$ por tramo. Los supervivientes previos se describen con $O(n^w L)$ bits, $w<u$ fijo. Las listas de discrepancia de sus indicadores quedan cubiertas por la cola de B-163 (7) y la criba para cada tolerancia fija. Se sustituye el borrado en un tramo de masa $s$ por sus incidencias con coste a lo sumo $s^2+o_{\mathbb P}(1)$ por el segundo momento. Iterar los factores $1-s$ y reponer los márgenes cuesta $O_a(1/m')+o_{\mathbb P,m'}(1)$. Se fija $m'$ grande antes de $n$. Así se obtiene $E1_{Y_*}=e^{-T}E1_{Y_0}+o_{\mathbb P}(1)$ sin condición sobre el segundo momento libre.

**Centro común.** Si $Q_{\mathbf1}=o_{\mathbb P}(1)$ basta acotar el corchete por $(e^T-1)Q_{\mathbf1}$. Para $H$ vacío y todas las clases libres por un mismo centro de $I$, dos filas libres solo pueden cortarse allí porque $pq>n$. Por tanto $\Delta+Q_{\mathbf1}\le |B|/n=o(1)$. Con las clases de $C$ y los primos de $B$ fijos, promediar un centro uniforme da $s_B E1_{Y_*}+O(|B|/n)$ incidencias normalizadas en $Y_*$. El paso al soporte cuesta $\le |B|/n$. El centro que maximiza $v$ cumple entonces $v=e^{-T}s_B+o_{\mathbb P}(1)$ por las dos cotas. En (3) se deduce $M\le s_B-(1+T)v+o_{\mathbb P}(1)$, que junto con (R2) da $M=(e^T-1-T)v+o_{\mathbb P}(1)$. Esta elección tardía del centro de $B$ conserva la ley de los menús de $C$.

**Un grado y varias raíces.** Para un solo grado repetido $d\ge2$ por celda, de recíproco admisible, la corrección recupera $b_i(d)$ exactamente. Para hasta $k$ grados se pone una raíz en cada uno y las restantes en parámetro cero. El residuo por punto de grado $d\ge2$ es
$$
 0\le G_i(d)-1-b_i(d)=\sum_{h=1}^{d-1}(r_i^h-r_i^d)
 \le (d-1)(1-r_i^d)\le\omega_i d(d-1).
$$
En cero y uno el residuo es nulo. Si $\max_{x\in F,\ D(x)\ge2}\omega_{i(x)}D(x)=o_{\mathbb P}(1)$, tomando cero en el vacío, el corchete es $o_{\mathbb P}(1)$ por $ED\le2$. Esto confirma el caso declarado en la fuente.

**Qué no se deduce.** En el modelo de medidas de §7 de lectura_tardios, las masas de incidencias $v s_i$ se reparten entre $k+1$ grados $d_j=h^{j+1}$ con proporciones $\nu_0=1-k/h$, $\nu_j=1/h$ para $1\le j\le k$, $h\to\infty$ subpolinómico y separación fija entre los bloques ocupados y $b$. Aquí $h$ es el parámetro del modelo. La interpolación en cero para $P(0)=1$, $\deg P\le k$, da
$$
 \sum_j\nu_j P(d_j)^2\ge
 \left(\sum_j \frac{1}{\nu_j}
     \left(\prod_{s\ne j}\frac{d_s}{d_s-d_j}\right)^2\right)^{-1}
 =1-O_k(1/h).
$$
En efecto, el producto en $j=0$ es $1+O_k(1/h)$ y en $j>0$ su módulo es $O_k(h^{-j(j+1)/2})$. Como $\omega_i d_k=o(1)$ en los bloques ocupados, la amortiguación y el factor $1-1/d_j$ modifican los pesos por $1+o(1)$ uniformemente. Aun optimizando por bloque con esa distribución, el ahorro es $o(1)$, mientras $Q_{w-\mathbf1}=(e^T-1-T)v+o(1)$ por $\sum_i(w_i-1)s_i=w_{m+1}-1-T$. El ejemplo con conjuntos ordenados tampoco exige congruencias en $B$. Queda abierta la minoración general de $M$ sin defecto. Ofrecer sistemáticamente todas las clases incumple la hipótesis condicional. No cambia la cota general $1/e$ para Erdős 688 ni se decide ninguna de sus dos preguntas.

## 6. Propuesta adicional de lectura_borde, pendiente de otra revisión

Este apartado queda fuera del dictamen sobre (R1)–(R3). Trabajo **bajo (R3)** y mantengo los diccionarios, las particiones y los topes de parámetros de ese régimen. Propongo sustituir el defecto de (R2) por un mínimo cuadrático sin amortiguación en los grados que cumplen $\omega_iD<L^2$. Defino
$$
 \Psi=\sum_{J,S}\min_{t}\ E1_U (w_i-1)(D-1)_+
                   1_{\{\omega_iD<L^2\}}P_t(D)^2 .
$$
En cada celda el dominio de $t$ es $[0,1/2]$ si $k=1$ o $[0,1]^k$ si $k\ge2$. Entonces propongo
$$
 M\ge(e^T-1-T)v-\Psi-o_{\mathbb P}(1). \tag{S}
$$
También se conserva la cota original y se puede tomar el mejor de los dos defectos. En particular, si en cada celda hay a lo sumo $k$ grados distintos $\ge2$ con $\omega_i D<L^2$, se anula $\Psi$ al elegir sus recíprocos. Se podrían tener más grados por encima del umbral. Para hasta $k$ grados en toda la celda se eliminaría la hipótesis del máximo de $\omega_iD$ de §5.

**Prueba propuesta.** Para un entero $r\ge1$ fijo uso los topes deterministas $N_l=2^lN$, $0\le l<r$. Todos cumplen (R3) y $N_l\le n/V^2$ eventualmente. La misma segmentación cabe en todos y los sucesos simultáneos se intersecan para esos $r$ valores. $M,v,w_i,Q_i$ permanecen idénticos. Sea $\sigma=2^{-l}\omega_i$, $s=1-\sigma$, $G_\sigma(d)=\sum_{j=0}^{d-1}s^j$. Para $d\ge2$ y parámetros de una celda, el residuo en (R2) antes de minimizar y sin el factor $w_i-1$ es
$$
 A_\sigma(d)+(d-1)s^dP_t(d)^2,\qquad
 A_\sigma(d)=\sum_{j=1}^{d-1}(s^j-s^d).
$$
El residuo es cero en cero y uno. Por $1-s^{d-j}\le\sigma(d-j)$ y $G_\sigma(d)\le1/\sigma$,
$$
 0\le\frac{A_\sigma(d)}{d-1}\le\min\left(\frac{\sigma d}{2},\frac2{\sigma d}\right).
$$
La suma de los mínimos para $0\le l<r$ es $\le4$ para todo $d$. Los índices con $\sigma d\ge2$ aportan una serie geométrica creciente de último término $\le1$, y el resto una decreciente de primer término $\le1$.

El indicador de $\Psi$ se fija con la tasa original $\omega_i$ en todos los ensayos. Fijo los minimizadores de $\Psi$ y los uso en cada tope, lo cual mayora el defecto óptimo correspondiente. En $\omega_i d<L^2$ basta $s^d\le1$. En el resto, como $d\le n$ y $|P_t(d)|\le n^k$,
$$
 s^dP_t(d)^2\le n^{2k}\exp(-L^2/2^{r-1})=o_{k,r}(1).
$$
Esta cota es uniforme incluso para los parámetros seleccionados al final. Promediando las $r$ minoraciones de (R2), el coste a restar es a lo sumo
$$
 \Psi+\frac4r Q_{w-\mathbf1}+o_{\mathbb P,k,r}(1).
$$
Como $Q_{w-\mathbf1}\le(e^T-1)ED=O(1)$, se elige $r$ suficientemente grande para la tolerancia y después $n$. Así resulta (S), sin exigir simultaneidad en una familia de topes creciente con $n$. El modelo de las $k+1$ escalas alejadas de §5 sigue dejando un defecto positivo.

## 7. Procedencia y reproducción

**Versión.** Reserva de B-202, rol `reviewer`, trabajador `lectura_borde`, clave `6e183b77b3f02707a546ae7e6d00f9fc25daa436ca99fb856d2fb133035d0408`. Base `ee1ada381c6d1fe6ce5c712aa1008a57fab2d8d1` y copia `66160c738925503013e9e97738a17f68780402c1` en `r20/borde_sufijos`, versiones 42/6/71. Al empezar, `main` coincidía con la copia y la reserva era la única diferencia de la base. Sin remoto configurado. Al cotejar la referencia local `a4c0c3495ad7dc93fa323e291001d5e78e48337c`, versiones 42/6/73, seguían idénticas la ficha, la reserva y las seis fuentes.

Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo, los relevos pertinentes y selectivamente el diario, los intentos y el catálogo. Cotejé y leí las seis fuentes de B-202, incluido el control completo de lectura_tardios. El método de segmentos procede de B-79. La criba global y el átomo cero proceden de B-163 y B-167, la inversión de tres muestras de B-180 y el último representante por nivel de B-185. Los cargos de segmentos se delimitaron en B-193. El estimador polinómico es de cargos_tardios y las propuestas (R1)–(R3) son de lectura_tardios. La lectura independiente y el §6 anterior corresponden a lectura_borde.

Huellas SHA-256 de la ficha y del control independiente, desde la raíz de la copia.

~~~text
29ad80afd08452831dacbf36bbaa4fbdf79cca70a37b9aa54aec219b959eaa51  research/packets/cargos_tardios/alcance.md
7a543300398d027c10b087325e0137c30e51ee4b81de450e56fffbce6b0e0a5d  research/packets/cargos_tardios/informe.md
ef700d8fd691da7aa1d26a951c91eec1e18f0b14d05f58e7860a7a3224da262b  research/reviews/tardios/informe.md
36408be0c8004468ddcc552493a7dc7781737f996f1a67a4eb007e8ad4c2ea2f  research/reviews/tardios/control.py
64bf42b937980044c686423f16a6138e43f4e95bc0e1e11f245dbc0d53fa21d4  research/reviews/variacion/alcance.md
0fc5117266fe0862b0596430d53f07bd2b716b5ac9df52c083cccf5d2a4388f9  research/reviews/variacion/dictamen.md
5eb9ecd5d42466865d4693ac6759d5df6ee2c9b792f0299760f2cb9e8726546d  research/reviews/borde_sufijos/control.py
~~~

Verifiqué también las 23 huellas del manifiesto del productor mediante `sed -n '431,453p' research/packets/cargos_tardios/informe.md | sha256sum --check`. El bloque con sus saltos de línea tiene SHA-256 `cac0df62fc26436ad2c19adc692ab613c39bf8b6608f8d9a99619f14bb4c5418`. De ese manifiesto leí además el control de autor, los informes y alcances de poisson_altos, primer_acierto y primer_libre, y las secciones de segmentos sobre criba, consulta, prefijos y variación. La lectura del dictamen histórico de primer_acierto y de segmentos fue parcial. No usé el comienzo perdido del dictamen ni tomé como premisas las restantes vías del manifiesto. Las pruebas necesarias se reconstruyen en §§2–5.

### Controles

Usé Python 3.12.14 y Git 2.56.1. Ejecuté estos cuatro modos para cada uno de `research/packets/cargos_tardios/verificar.py`, `research/reviews/tardios/control.py` y [mi control](control.py).

~~~sh
python3 -B "$programa"
python3 -B "$programa" --self-test
python3 -B -O "$programa"
python3 -B -O "$programa" --self-test
~~~

Los códigos fueron 0, 10, 0, 10, con idénticas salidas con y sin optimización y sin salida de error. Cotejé los marcadores `CONTROL_OK` y `VIOLATION`. La tabla da las huellas de las salidas positivas y negativas, incluido el salto de línea final.

| Programa | SHA-256 positivo | SHA-256 negativo |
|---|---|---|
| cargos_tardios | `d2d30d84e60a559b3fbf26b770c94018da39769709bcc020c977bae8633f2231` | `fbf84c837e9659624ef327394af0ba44cb90f4a79276ecb1e56984a3a1ab8816` |
| tardios | `27c7168a404ae2ab87e76e48751fe8966a8a56a331e07ba356be15c00a4d7bb2` | `d77faca7ee8c6c4b9775972866f18100c42d364cc2c8b6858dc31cc65907e2c5` |
| borde_sufijos | `fd2fe28d17057c90c3df594a6c0de15457ce5f0006506824d2d2b83dda5eabef` | `c74b3ff20ad106811ac6f66d8eed66de6d2bd183ca69ebe683e2ade331b4912d` |

El control de autor detecta que omitir el átomo tres pierde la minoración puntual de la media. El de lectura_tardios detecta el denominador restringido a $F(P)$ con grado 64 en el primer acierto. También prueba las dos ramas del segundo momento, las ofertas condicionadas y ocho cortes. Mi programa no importa funciones de ninguno de ellos. Usa enteros y fracciones.

* En $n=961$, con $C=(37,41,67,131,257)$ y clases por uno, se usan cuatro bloques desde $32$ que contienen a $C$. Se prescinde de los bloques vacíos posteriores. Las 18 primeras filas primas por encima de 500 se asignan por uno en las primeras 16 y por 68 en las otras dos. En $F$ con grado positivo solo hay $1$ de grado 16 y $68$ de grado 2. Al cortar antes del 67, la celda única permite $t=1/2$ en la derecha. Si se usa la fórmula sin partir, el término $256b_1(16)$ en el denominador impide alcanzar la ganancia con $w-\mathbf1$, pues el peso del primer bloque es cero. El ensayo negativo conserva la raíz de la derecha pero olvida su prefijo en la máscara. El uno vuelve a cobrarse y el presupuesto falla.
* Se usan tasas de ensayo $\omega_i=2^{i-1}/2048$, $\eta=1/40$ y núcleo sintético $k_j=1_{j=0}+\eta/2^{j+1}$. Para un sufijo completo el sobrante cuesta como máximo $2\eta$ veces la suma de grados en los primeros aciertos de ese sufijo. En efecto $y^{(l)}\le d+b_i(d)P_t(d)^2$ y, al optimizar, la suma de $b_iP_t^2$ no supera la de $b_i$. Cambiar $1-\eta$ por uno cuesta otra $\eta$ veces la suma de grados. Las cantidades espaciales van multiplicadas por $n$. En el paso de (14) se suma el defecto positivo medido por bloque tratado y se cobra la izquierda íntegra en los omitidos, manteniendo sus pagos y prefijos. Se ensayan los dos primeros bloques globales y el primero de cada grupo como omisiones de prueba.
* Se comparan seis perfiles, incluidos casos vacíos y una exclusión por $H$, las ocho agrupaciones consecutivas, celdas por residuos módulo $1,2,3$ y cuatro dominios de raíces. Hay 52 desigualdades estrictas entre los máximos por sufijo agregados y el máximo ponderado común. A varias raíces, si sobran nodos de grado, el programa minimiza sobre polinomios de término constante uno resolviendo las ecuaciones de momentos. Comprueba ortogonalidad a $d,\ldots,d^k$ y $k$ cambios de signo en los grados de masa positiva, omitiendo los ceros. Por continuidad hay $k$ raíces reales distintas en el intervalo de los nodos, todos $\ge2$. El mínimo cuadrático es por tanto admisible en el producto de (17). Se prueban aparte todos los centros de $I$ con primos libres entre 258 y 369.
* Para la frontera se computan exponentes en base dos sin redondeo flotante. Tomo $k=1,\ldots,4$, $t=128,256,512$, $m'=5R(R-1)t^{10}$, $n=2^{m'}$, $a=3/5$, $b=\delta_*$, $\beta_n=e^{-2t^8}$, de modo que $\ell=t^8$ y $\log_2 V=(m'+1)/t^2$. Se usa como factor de ensayo $\log_2 C_n=64(m'+1)/t^4$, y se mayora $\log_2 L$ por el número de bits de $m'+1$. Se comparan $N=n^b$ y $N=n^b 2^{m'/t}$, con el primer índice diádico permitido. En los doce ejemplos de exceso el umbral que sustituye $D_n^{R/(R-1)}$ por $D_n$ deja exponente positivo incluso antes de los factores menores. Para el §6 se contrastan por separado 784 residuos relativos y nueve promedios de doce topes en celdas con uno, dos o cuatro grados.

~~~text
CONTROL_OK centros=961 comparaciones=576 cortes=1728 defectos=144 escalas=784 estrictos=52 excesos=12 excluidos=1563 fronteras=24 interpolaciones=1012 mismo_bloque=2 mutante_entero=723 pagos_omitidos=1296 posteriores=74 promedios=9 topes=468 óptimos_interiores=50
VIOLATION: se perdió el prefijo del 67 grado 16 pago_entero 723 presupuesto 6034427/5242880
~~~

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/borde_sufijos/control.py
git diff --no-index --check /dev/null research/reviews/borde_sufijos/informe.md
python3 -B tools/verification/packet_gate.py check --script research/reviews/borde_sufijos/control.py --doc research/reviews/borde_sufijos/informe.md --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
~~~

Los controles de espacios no dieron diagnósticos. Los dos usos de `--no-index` devuelven 1 por la diferencia contra el vacío. El control técnico sin recibo dio cero errores y cero avisos. El control público de la copia dio «1909 archivos, 370 módulos, 187 lemas y objetivos, 60 investigaciones y 5 reservas. Control local OK.» Los ensayos finitos no demuestran la simultaneidad ni los límites. Esta revisión es escrita y no ejecuta Lean. La entrega se limita a este informe y el programa, sin modificar fuentes ni estado.

**Relevo.** Recomiendo aceptar (R1)–(R3) del §8 de lectura_tardios en el dominio de §1. El paso siguiente es revisar por separado (S), en particular el orden de los límites, la admisibilidad simultánea de los topes y el descarte de $\omega_iD\ge L^2$. El obstáculo aritmético posterior es controlar el mínimo cuadrático en celdas permitidas cuando coexisten más de $k$ grados muy separados. El modelo de §5 impide deducirlo solo por las masas de incidencias.
