# Cambiar los bloques, consultar todos los primos y contrastar el límite de las listas

Codex, lectura_global, 26 de diciembre de 2026. Ampliación propia de la [nota de lectura_anclaje](../anclaje_bloques/nota.md), separada del [dictamen sobre B-221](informe.md) y pendiente de revisión independiente. Conservo la notación de ese dictamen, en especial las bandas fijas $A,T,Q,P,D$ y las medidas $s_L=\sum_{p\in L}1/p$, $E=n^{-1}\sum_{u=1}^n$ en los enteros. Las secciones 1 y 2 tratan las progresiones aritméticas del problema. Desde §3 construyo **modelos de particiones** para probar el alcance de las cuentas.

* En un tramo, (N1) sobrevive al elegir $J$ después de ver $(h,z)$ con un mismo techo para $\delta_X(J)$.
* En las coordenadas originales, bajo pérdida $o(1)$ hay un presupuesto para **todos** los primos de $A\cup T$ juntos. Los dos intervalos que se consultan pueden cambiar por clase y recorrer esa banda omitiendo el primo consultado. A tolerancia $1/100$ hay de una a tres opciones en más del $23{,}10087138\,\%$ de la masa, simultáneamente para la unión y la intersección en el sentido de §2.
* Para $D$ son óptimas en el modelo ponderado de §3 las constantes límite de media y proporción garantizada para 1–39 opciones de la nota original. También lo son las de 1–3 de §2. Ese modelo conserva los productos de todas las parejas. Una segunda construcción alcanza las mismas cifras en $n$ sitios, realiza las cuotas del intervalo para **toda pareja con al menos una clase activa** y no repite ninguna terna con al menos dos activas. Las limitaciones se detallan en §7.

## 1. Selección de bloques adaptada a cada clase

En $[0,N)$ fijo un perfil de $Q$, de grado $X$, $0<\tau\le1/4$ y $\delta\ge0$. Uso la geometría del [dictamen, §2](informe.md) con $Y,B,H,N,I_i,s_i(h),m_h(z)$ y la misma definición de $c_h(z)$ para cada $J$. Marco $z$ en $M_h^*$ si **existe** $J\subseteq\{0,\dots,B-1\}$ sin consecutivos, $|J|\ge B/4$, con $\delta_X(J)\le\delta$ y $c_h(z)\le\tau$. Afirmo
$$
 \sum_{h\in D}\frac{|M_h^*|}{h^2}
 \ll \min(\delta,\tau)\frac{H}{N}\frac{\log\log n}{\log n}.
 \tag{1}
$$
También vale con los tamaños primados de §2.1 del dictamen.

Para cada $i$ pongo $d_i=|\{u\in I_i:X(u)>0\}|/Y$ y formo la unión $V$ de los $I_i$ con $d_i\le8\delta$. Uso el único vector
$$
 f(u)=1_{u\in V}\min(1,\tau X(u)).
$$
Aunque las envolventes de $V$ se solapen, la suma del tamaño de sus soportes es $\le 8\delta N$. Como $\sum_{u<N} X(u)\le Ns_Q+|Q|$, se tiene
$$
 \sum f^2\le\sum f\le N\min\{8\delta,\tau(s_Q+|Q|/N)\}.
$$

En cualquier testigo $J$ a lo sumo $|J|/8$ bloques infringen la condición sobre $d_i$. Para $\delta=0$ ninguno la infringe. En todos los enteros $x\ge0$,
$$
 \min(1,\tau x)\ge 1-\frac1{2\tau(1+x)} .
$$
En la rama lineal basta $\tau x+1/(2\tau(1+x))\ge\sqrt 2-\tau>1$. La media del mínimo sin el indicador en los $|J|m_h(z)$ índices es así $\ge1/2$. Al retirar los bloques descartados queda al menos $3/8$ de la masa de índices. Todos esos índices son distintos y congruentes a $z$ módulo $h$. Por $m_h(z)\ge 3Y/(4h)$, como en la prueba de (N2),
$$
 \sum_{u\equiv z\bmod h} f(u)\ge\frac38 |J|m_h(z)\ge\frac9{128}\frac Nh,
 \qquad
 \frac1h\sum f\le\left(\frac14\log(47/39)+o(1)\right)\frac Nh.
$$
Hay margen porque $2/39<9/128$. La varianza ponderada de §2.2 del dictamen aplicada a este $f$, seguida de la misma suma diádica, da (1). El perfil de $Q$ sigue siendo común a todas las clases. El cambio de bloques no elimina el primer residuo.

## 2. Un solo presupuesto de adicionales en toda la banda

### 2.1. Consultas que omiten el propio primo

Escribo $\mathcal R=A\cup T$, $u=0{,}368$, $v=0{,}499$, $S=s_{\mathcal R}$, $\rho=n^{2v-1}$. Para cualquier perfil de una clase $b_p$ por primo de $\mathcal R$, sean $d=D_{\mathcal R}$, $W=E(d-1)_+$, $\epsilon=W+\rho$. Supongo $\epsilon\to0$, en particular vale para los minimizantes con $U_1\to0$ del dictamen. Para $h\in\mathcal R$ escribo $\mathcal R_h=\mathcal R\setminus\{h\}$ y considero **todos** los pares de intervalos disjuntos $I,J$ en el orden de $\mathcal R_h$, de masas $\ge\mu$, donde
$$
 0<\mu\le S/4,\qquad L_\mu=\sqrt\epsilon\log(2/\epsilon)/\mu=o(1).
$$
Hay pares admisibles para todo $h$ eventualmente, por el tamaño $o(1)$ de cada átomo. También se puede restringir a cualquier familia no vacía de tales pares por primo. La clase que se interroga no interviene en las dos tablas de grados. Defino
$$
 C_h^{I,J}(z)=\frac{h}{s_I}E X_{h,z}\frac{D_I}{1+D_J},
 \qquad V_h(z)=\frac h{s_{\mathcal R_h}}E X_{h,z}U_{\mathcal R_h}.
$$
Para toda lista $\mathcal B$ de residuos distintos por primo de masa $\beta=\sum_{(h,z)\in\mathcal B}1/h\le3$,
$$
 \sum_{(h,z)\in\mathcal B}\frac1h
   \sup_{I,J}|C_h^{I,J}(z)-V_h(z)|\ll L_\mu .
 \tag{2}
$$

En efecto, para $K\subseteq\mathcal R$ pongo $r_K=D_K-s_Kd/S$. El máximo de $|r_K|$ sobre intervalos de $\mathcal R$ recortado a $d\ge2$ tiene norma dos $\ll\sqrt\epsilon\log(2/\epsilon)$ por §4.1 del dictamen. Un intervalo de $\mathcal R_h$ es unión de a lo sumo dos de $\mathcal R$. Esto cubre también $K=\mathcal R_h$. El término
$$
 e_{h,I,J}=\frac{D_ID_J}{s_I(1+D_J)}-\frac{(D_{\mathcal R_h}-1)_+}{s_{\mathcal R_h}}
$$
se anula en $d\le1$. En $d\ge2$ vale
$$
 e_{h,I,J}=\frac{r_I D_J}{s_I(1+D_J)}
 -\frac{D_J-r_J}{s_J(1+D_J)}
 -\frac{r_{\mathcal R_h}}{s_{\mathcal R_h}}
 +\frac{U_{\mathcal R_h}}{s_{\mathcal R_h}} .
$$
La norma dos del supremo en valor absoluto sobre todos los $h,I,J$ es, pues, $\ll L_\mu$. Para el término lineal $D_I/s_I-D_{\mathcal R_h}/s_{\mathcal R_h}$, la consulta $h E X_{h,z}$ cuesta $\le2\rho$ porque ninguno contiene $h$. Se agrega como en (N8) por Cauchy con el grado $m$ de la lista, $E m^2\le\beta+\beta^2+O(\rho)$. Esto prueba (2), aun cuando el propio $h$ sea uno de los primos del perfil. Dejar $h$ en el numerador introduciría una contribución de la propia clase que el recuento de primos distintos no contempla.

### 2.2. Adjuntar las propias a la base

Para $0\le\tau\le1/4$, sea $\mathcal C_h$ la unión de las listas $\{z:C_h^{I,J}(z)\le\tau\}$ sobre los cortes admitidos. Entonces, con $B_\tau(S)$ de (N7),
$$
 \sum_{h\in\mathcal R}\frac{|\mathcal C_h\setminus\{b_h\}|}{h}
 \le B_\tau(S)+O(L_\mu).
 \tag{3}
$$
También
$$
 \sum_{h\in\mathcal R}\frac1h\sup_{I,J}C_h^{I,J}(b_h)\ll L_\mu .
 \tag{4}
$$
Para (4), la suma de las referencias propias está acotada por $2E d1_{d\ge2}/S\le4W/S$. Se aplica (2) con $\beta=S$. Para (3) cuento en la base $d$ todas las propias. Elijo de los adicionales una sublista de masa $y\le2+o(1)$ y grado $m$. En los sitios de una de estas clases $X_{h,z}$, $U_{\mathcal R_h}=1_{d>0}$ porque $z\ne b_h$. Como $s_{\mathcal R_h}\le S$, al elegir el mejor corte por clase en (2) se deduce
$$
 M/S\le \tau y+O(L_\mu),\qquad M=E m1_{d>0}.
$$

El paso que cambia en (N6) es la pareja cruzada. Si hay $k_h$ adicionales de $h$, $E dm=Sy-\theta+O(\rho)$, donde $\theta=\sum k_h/h^2\le n^{-u}y$. Cada adicional es disjunto de la clase propia del mismo primo. Las parejas de $m$ siguen descontando $d_0=\sum(k_h/h)^2$. Con $g=(d-1)_+$, $F=(d+m-1)_+-g$ y $a\ge0$ acotado,
$$
 2(1+a)M=E(F-ag)^2+E F+a^2 W-(y-aS)^2
 +d_0+a^2\sum_{\mathcal R}p^{-2}-2a\theta+O(\rho).
$$
El término $-2a\theta$ es $O(\rho)$ por $u>1-2v$. El recuento de pares distintos paga $O((|\mathcal R|+\sum k_h)^2/n)=O(\rho)$, sin restricción individual en $k_h$ más allá de ser distintos los residuos. La desigualdad entera de §3.3 del dictamen se aplica directamente a $M/S$ sin cambio de función. Con $c=S+y$ y $S(1+a)=\sqrt{1+(c-1)^2}$ se obtiene
$$
 M/S\ge c-\sqrt{1+(c-1)^2}-O(\epsilon).
$$
La truncación al primer prefijo que alcance dos, de exceso $\le n^{-u}$, y la derivada de la cuadrática de §3.4 del dictamen dan (3).

### 2.3. Cifras y cuantificadores

Para $G=D,T$ o $\mathcal R$, escribo $b_G=\lim s_G$, $S_0=\lim S=\log(499/368)$. En $G$ la media con pesos $1/(h s_G)$ de $|\mathcal C_h\cup\{b_h\}|$ tiene límite superior $\le 1+B_\tau(S_0)/b_G$ para $\tau$ fijo, también para $\tau$ variable que converge al valor indicado en el mayorante. Para $\tau=1/100$ y $k$ como en la tabla, la masa relativa de primos donde la unión tiene a lo sumo $k$ opciones **y** la intersección contiene la propia tiene límite inferior
$$
 \ge 1-\frac{B_\tau(S_0)}{k b_G}.
 \tag{5}
$$
El complemento de la primera condición necesita al menos $k$ adicionales, y la segunda condición falla en masa $o(1)$ por (4). Las cifras del [control](control.py) están truncadas hacia abajo con error menor que $10^{-10}$. Se refieren a los valores de las fórmulas, no a una tasa en $n$.

| $G$ | $k$ | Mayorante de media si $\tau\to0$ | Mayorante si $\tau=1/100$ | Garantía (5) |
|---|---|---|---|---|
| $D$ | 39 | 39,2115338890 | 39,5988882015 | 0,0102849179 |
| $T$ | 3 | 3,8218723441 | 3,8504779589 | 0,0498406803 |
| $\mathcal R$ | 3 | 3,2838225110 | 3,3069738585 | 0,2310087138 |

Para $G=D$ esto permite, entre otras, las consultas originales de B-221 con $P',Q'$ en $P,Q$. Para $T$ la cifra de tres es consistente con [B-204 §3](../entera_cuarta/informe.md) y ahora admite el cambio simultáneo de los dos intervalos de cada residuo. Para $\mathcal R$ incluye además las consultas en la banda inferior. La suma de adicionales en conjuntos disjuntos de primos está sujeta al **mismo** presupuesto total (3).


### 2.4. Cuántos primos garantiza la masa

Para $\tau=1/100$ fijo, denoto por $E_G$ el conjunto de primos de $G$ con las dos propiedades de (5). Escribo $G=(n^a,n^v]$ en primos. Entonces
$$
 \liminf_{n\to\infty}\frac{\log|E_G|}{\log n}
 \ge x_*:=v\exp\left(-\frac{B_\tau(S_0)}k\right).
$$
En efecto $s_{E_G}\ge\log(v/a)-B_\tau(S_0)/k-o(1)=\log(x_*/a)-o(1)>0$. Para cada $a<x<x_*$, los primos $\le n^x$ de $G$ suman a lo sumo $\log(x/a)+o(1)$ por §2.1 del dictamen. Queda en $E_G$ una masa $\ge\log(x_*/x)-o(1)$ aportada por pesos $<n^{-x}$. Luego $|E_G|\gg_x n^x$ y se toma $x\uparrow x_*$.

Para $D$ el exponente pertenece a $(0{,}4900917330,\ 0{,}4900917331)$, y para $T$ o $\mathcal R$ a $(0{,}3948201880,\ 0{,}3948201881)$. El control usa la serie alternada de $\exp(-x)$ hasta los grados 17 y 18 en los extremos racionales. La consecuencia para $D$ vale ya para la unión del §3.3 de la nota original. Estos exponentes no implican que haya una proporción positiva por número de primos.

## 3. Construcciones para contrastar (3) y (5)

### 3.1. Qué se realiza

Elijo por separado una fila $(G,k)$ de la tabla y una de las tolerancias
$$
 t=n^{-1/4000},\quad \eta=t^3,\quad\mu=t,\qquad
 \tau=1/100\quad\text{o}\quad \tau=2t .
$$
En cada primo $p\in\mathcal R$ hay una partición en $p$ celdas que llamo residuos. Una **etiqueta** $e=(p,z)$ designa una celda. La propia es activa en cada primo. En un conjunto $G'\subseteq G$ se declaran además $k$ etiquetas activas por primo. Las restantes se llaman inactivas. Los grados de $I,J$ cuentan solo las propias. Construiré dos modelos con estas propiedades comunes para cada $n$ suficientemente grande.

1. Las propias de $T$ minimizan el precio de B-196 frente a las propias de $A$. Se tiene $W=O(\eta)$ y $U_1=O(\eta)$. Por tanto $\sqrt{W+\rho}\log(2/(W+\rho))=o(\mu)$.
2. En **cada** $h\in\mathcal R$ y para **cada** par de intervalos de §2.1 de masas al menos $\mu$, los candidatos de tolerancia $\tau$ son exactamente las etiquetas activas de $h$. Así coinciden unión e intersección. Se tiene $k s_{G'}=B_\tau(S)+o(1)$.
3. En el modelo ponderado, todas las clases tienen masa $1/p$, todas las parejas de primos distintos tienen masa producto y todas las ternas de primos distintos pesan $\le1/n$. Las ternas activas pesan cero o $1/n$.
4. En el modelo de exactamente $n$ sitios equiprobables se pueden prescribir los tamaños de las clases y **todos los recuentos de parejas con al menos una etiqueta activa** como en $[1,n]$. Ninguna terna de primos distintos con al menos dos etiquetas activas se repite. Las parejas de dos inactivas y las ternas con menos de dos activas quedan sin prescribir.

En el primer modelo los argumentos de §2 usan solo esas marginales y parejas, con error cero por redondeo, por lo que las constantes son óptimas en ese dominio. En el segundo modelo no presupongo una cota universal sobre costes de listas que contengan clases inactivas. Se realiza la misma obstrucción a cualquier mejora de las cifras basada solo en sus restricciones. En ninguno se realizan las clases de un intervalo aritmético.

### 3.2. Parámetros

Pongo $\sigma=\tau-t$, $\lambda=1-\sigma$. Eventualmente $t\le\sigma<1/100$. En $G$ tomo el prefijo máximo en orden creciente o, para el contraste de cardinales, en orden decreciente, para el cual $y=k s_{G'}\le B_\sigma(S)$. Cabe alcanzar la raíz salvo $O(k n^{-u})$ porque, en las tres filas, $k b_G$ supera estrictamente $B_{1/100}(S_0)$ y $B_0(S_0)$ por las cifras de §2.3. Así $y=B_\tau(S)+o(1)$ por continuidad. Cada primo tiene $\le 40$ activas.

Escribo $p(e)$ para el primo de una activa, $h_e=1/p(e)$ y $\lambda_e=1$ para propias, $\lambda_e=\lambda$ para adicionales. Sean
$$
 c=\sum_e h_e=S+y,\qquad H_*=\sum_e\lambda_e h_e=S+\lambda y .
$$
En este modelo $H_*$ es una masa, sin relación con el tamaño $H$ de §1. Por la cuadrática de §3.4 del dictamen,
$$
 1+(c-1)^2-H_*^2\ge0,\qquad
 c-\frac{c^2-H_*^2}{2}\le1 .
 \tag{6}
$$
La primera desigualdad queda a distancia $O(n^{-u})$ de la igualdad por el tamaño del último salto. En particular $H_*\ge1-O(n^{-u})$ y $c-H_*=\sigma y\ge t y$. Por las cotas racionales de la tabla, para ambas tolerancias y todo $n$ grande, $1<c<1{,}02$, $0{,}99<H_*<1{,}02$, $\lambda_e\ge0{,}99$.

El método amplía el [núcleo de B-204 §§6.2–6.4](../entera_cuarta/informe.md) contrastado en [B-207 §§3–5](../frontera_entera/informe.md). Cambian el número de etiquetas por primo, su distribución entre primos, la escala, las condiciones simultáneas sobre intervalos y la asignación de colores inactivos. Detallo los márgenes porque la imposición de las parejas mixtas en $n$ sitios usa holguras menores que constantes.

## 4. Sitios iniciales que sirven para todos los intervalos

Pongo $N_0=\lfloor(1-\eta)n\eta^2\rfloor$ y $L=\lceil 10/\eta\rceil$. En cada uno de $N_0$ sitios propongo, independientemente entre sitios y entre primos, a lo sumo una activa por primo, con probabilidad $\lambda_e h_e/\eta$ para cada etiqueta y el resto sin activa. Es admisible pues $40 n^{-u}/\eta=o(1)$. Si se excede $L$ o se repite una terna activa de algún sitio conservado antes, dejo el sitio vacío. Los recuentos conservados $a_e,a_{ef}$ pueden cumplir simultáneamente
$$
 a_e\le2n\eta h_e,\qquad
 1-2\eta\le\frac{a_{ef}}{n\lambda_e\lambda_f h_e h_f}\le1-\eta/2
 \quad(p(e)\ne p(f)).
 \tag{7}
$$
Además puedo exigir en cada sitio inicial conservado y cada intervalo $I$ de $\mathcal R$ o de algún $\mathcal R_h$ con $s_I\ge\mu$ que
$$
 s_I/(2\eta)\le D_I\le 2s_I/\eta .
 \tag{8}
$$

Para verificar la existencia, recuerdo que si los indicadores de un proceso tienen probabilidades condicionadas al pasado $\le p$, el momento exponencial a parámetro $a>0$ de su suma en $N_0$ etapas es $\le\exp(N_0p(e^a-1))$ por iteración. Con cotas inferiores vale lo mismo para $a<0$. Para $0<d\le1$, tomar $a=\pm d/2$ y $e^a\le1+a+a^2$ da por Markov colas respectivas en $(1\pm d)N_0p$ de tamaño $\le\exp(-d^2 N_0p/4)$. La versión con probabilidades distintas deterministas usa su suma en lugar de $N_0p$.

* En cada propuesta original $D_I$ es suma de indicadores independientes de las propias con esperanza $s_I/\eta$. Para (8) el error por consulta es $\le 2\exp(-\mu/(16\eta))$ usando $d=1/2$. Es admisible incluso para todas las propuestas y todos los intervalos, a lo sumo $O(n^{1+3v})$ consultas, pues $\mu/\eta=n^{1/2000}$. Vaciar propuestas no altera las demás.
* Los tamaños individuales y de parejas antes de vaciar tienen esperanzas $\asymp n\eta h_e$ y $\asymp n h_e h_f$ respectivamente. Con $d=\eta/3$ los topes superiores de (7) valen con probabilidad $1-o(1)$ para todas las propuestas originales. En efecto $(1+\eta/3)(1-\eta)\le1-\eta/2$ y la peor escala en el exponente para parejas es $\eta^2 n^{1-2v}=n^{1/2000}$. Hay $O(n^{2v})$ parejas. En el mismo suceso todo prefijo satisface los topes más holgados $2n\eta h_e$, $2n h_e h_f$.
* Para una pareja concreta $e,f$ considero cualquier pasado de propuestas originales que respete esos topes amplios. Al condicionar a que se proponga la pareja, los demás primos siguen independientes. El coste de superar $L$ es a lo sumo $\exp(2+(\exp(1)-1)H_*/\eta-L)=o(\eta)$ por el momento a parámetro uno. Si $r=n^{-u}/\eta$, la probabilidad de repetir alguna terna conservada, según comparta cero, una o dos etiquetas con la pareja, está acotada en total por
$$
 N_0 L^3r^3+2n\eta(h_e+h_f)L^2r^2+2n h_e h_f Lr
 =O(n^{1-3u}\eta^{-4})=o(\eta).
$$
Una etiqueta de un primo fijado diferente de la propuesta no puede aparecer a la vez. No se condiciona en (8) ni en un suceso sobre el futuro.
* Para la cota inferior de (7) tomo como indicador de cada etapa que se conserve la pareja cuando el pasado satisface los topes amplios, y que simplemente se proponga en cualquier otro pasado. La probabilidad condicional es $\ge(1-\eta/8)\lambda_e\lambda_f h_e h_f/\eta^2$ eventualmente. Uso $d=\eta/3$ y
$$
 (1-\eta/3)(1-\eta/8)\big(1-\eta-1/(n\eta^2)\big)
 =1-35\eta/24+o(\eta)>1-2\eta .
$$
Las probabilidades sumadas de fallo son $o(1)$ por la misma potencia $n^{1/2000}$. En el suceso favorable para las propuestas originales, los indicadores auxiliares son los reales. Intersectar los sucesos de probabilidad tendente a uno da (7)–(8).

## 5. Las dos maneras de completar las activas

### 5.1. Pesos exactos

Doy peso $1/n$ a cada sitio inicial, incluidos los vacíos. Para cada pareja no ordenada de activas de primos distintos añado un resultado de solo esas dos activas de peso
$$
 t_{ef}=h_e h_f-a_{ef}/n
       =h_e h_f(1-\lambda_e\lambda_f+O(\eta))\ge\eta h_e h_f/2.
$$
Para cada activa añado un resultado individual de peso
$$
 v_e=h_e-a_e/n-\sum_{p(f)\ne p(e)}t_{ef}
 \ge h_e[1-2\eta-c+(1-2\eta)\lambda_e(H_*-\ell_{p(e)})],
 \qquad \ell_p=\sum_{p(e)=p}\lambda_e h_e .
$$
Como $\ell_p\le40 n^{-u}$, el corchete supera $19/20$ eventualmente. Esto da margen tanto para repartir colores como para separar el coste de inactivas.

Si $P_2$ es la suma de $t_{ef}$ sobre las parejas permitidas no ordenadas, la cota superior de (7) da
$$
 P_2\ge\frac{c^2-H_*^2}2+\frac{\eta H_*^2}4-O(n^{-u}).
$$
La diagonal se refiere a primos completos y cuesta a lo sumo $\sum_p(\sum_{p(e)=p}h_e)^2\le40 c n^{-u}$. Por (6), la masa dispuesta entre sitios iniciales y nuevos resultados es
$$
 N_0/n+c-\sum_e a_e/n-P_2
 \le 1+\eta^2-\eta H_*^2/4+O(n^{-u}) <1-\eta/6
$$
para $n$ grande. El resto queda sin activas.

Cada activa tiene masa $h_e$ y dos de primos distintos, masa producto. Por diferencia se conocen también los productos con la ausencia de activación en uno o ambos primos. En cada primo sin activa reparto uniformemente entre sus inactivas con aleatoriedad nueva independiente. Así se obtienen todas las marginales y parejas exactas. Las ternas activas pesan $0$ o $1/n$ por el núcleo inicial. Para cada terna con al menos una inactiva, las activas prescritas, a lo sumo dos, tienen masa conjunta producto y las inactivas cuestan condicionalmente $\le 1/(p-40)\le2/p$ cada una. La terna pesa $\le8 n^{-3u}=o(1/n)$. Esta subdivisión no exige que los átomos finales pesen $1/n$.

### 5.2. Sitios enteros y holguras al redondear

En la segunda construcción pido para cada etiqueta, activa o no, un tamaño entero $n_e$ a distancia $\le1$ de $n/p(e)$, con suma $n$ en cada primo. Pido para cada activa $e$ y toda etiqueta $f$ de otro primo un entero $n_{ef}$ a distancia $\le1$ de $n/(p(e)p(f))$. Exijo simetría cuando ambas son activas y $\sum_{z\bmod h} n_{e,(h,z)}=n_e$ para $h\ne p(e)$. Sirven los tamaños y cruces del intervalo con cualquier etiquetado fijado.

Primero uso solo los tamaños de activas y las parejas entre activas. Conservo los $N_0$ sitios iniciales. Para dos activas añado $n_{ef}-a_{ef}=n t_{ef}+O(1)$ sitios de esa pareja sola. La cantidad es $\ge\eta n^{1-2v}/2-1>0$. Para cada activa añado los sitios individuales que faltan hasta $n_e$, en número $n v_e+O(n^v)$. Como $n v_e>(19/20)n^{1-v}$ y $v<1/2$, las cuotas siguen siendo positivas. El número total de sitios usado cambia con los redondeos en $O(n^{2v})=o(n\eta)$ por $2v-1=-0{,}002$ y $\eta=n^{-0{,}00075}$. Completo hasta $n$ con sitios sin activación. En particular hay al menos $\eta n/10$ sitios vacíos.

Llamo $d_i^*$ al número de activas del sitio $i$, incluyendo las adicionales. Antes de asignar las inactivas se cumplen
$$
 \sum_i(d_i^*-1)_+\ge n(c-1+\eta/10)-O(n^v),\qquad
 \#\{i:e\text{ aparece en }i,\ d_i^*\ge2\}\le n/(20p(e)).
 \tag{9}
$$
La primera usa los vacíos y $\sum n_e=nc+O(n^v)$ sobre las activas. Para la segunda, se resta de $n_e$ el número de sitios individuales añadidos. El margen estricto $v_e/h_e>19/20$ es uniforme, ya que el límite inferior del corchete en §5.1 es al menos $1-1{,}02+0{,}99^2>19/20$.


## 6. Prescribir también las parejas de una activa y una inactiva

Trabajo solo en los $n$ sitios de §5.2. Para cada primo $h$ debo asignar un color inactivo $z\bmod h$ a cada sitio sin activa de $h$. Los problemas para primos distintos se resuelven por separado. La elección de colores inactivos no cambia las activaciones, y no se requieren parejas de dos inactivas.

### 6.1. Colores en sitios múltiples

Tomo los sitios con $d_i^*\ge2$ sin activa de $h$. Dos son vecinos si comparten al menos dos activas. La cota del grado del grafo es
$$
 \Delta=L^2(n^{1-2u}+1),
$$
por (7), el corte de grado y las cuotas de parejas activas. En particular $\Delta/h=o(1)$ y $L\Delta/h=o(\eta)$ por $3u>1$ con el margen de los exponentes elegidos. Recorro esos sitios en cualquier orden fijo. Elijo en cada uno un color uniforme entre los inactivos que no hayan usado sus vecinos anteriores. Hay $\ge h-40-\Delta$ posibilidades. Sea $I_i$ el indicador de asignación de un color inactivo fijo $z$ y $p_i$ su probabilidad condicionada a la historia anterior. Siempre $p_i\le2/h$ y cuando $z$ esté disponible $p_i\ge1/h$.

Puedo conseguir a la vez para cada $h,z$ y cada activa $e$ de otro primo
$$
 \sum_i I_i\le4n/h,\qquad
 \sum_{i:e\text{ presente}} I_i\le n/(2p(e)h),\qquad
 \sum_i(d_i^*-1) I_i\ge(c-1+\eta/30)n/h .
 \tag{10}
$$
Las sumas son solo sobre los sitios coloreados en esta etapa. Para las dos primeras desigualdades uso el momento exponencial a parámetro uno con la cota $2/h$. Las medias de comparación son $\le 2n/h$ y $\le n/(10p(e)h)$ por (9). Por tanto los fallos respectivos tienen probabilidades $\le\exp(-c_1 n/h)$ y $\le\exp(-c_1 n/(p(e)h))$ para alguna constante $c_1>0$, pues $2(\exp(1)-1)<4$ y $(\exp(1)-1)/10<1/2$.

Para la tercera desigualdad pongo $w_i=d_i^*-1$, $1\le w_i\le L$. El primer total de (9) pierde al excluir los sitios con activación de $h$ a lo sumo $40L(n/h+1)=o(\eta n)$. En toda trayectoria con $\sum I_i\le4n/h$, el color ha estado prohibido en a lo sumo $\Delta\sum I_i$ sitios, porque cada prohibición tiene algún vecino previo de ese color. Descontar esos pesos cuesta $\le4L\Delta n/h=o(\eta n)$. Se sigue en esas trayectorias que
$$
 A_z=\sum_i w_i p_i\ge (c-1+\eta/15)n/h .
$$
No condiciono la ley de los sorteos a que ocurra el suceso favorable. Para $a>0$, la convexidad de $x\mapsto e^{-ax}$ en $[0,1]$ da $1-e^{-aw_i/L}\ge(1-e^{-a})w_i/L$. Por esperanza condicionada sucesiva,
$$
 E\exp\left(-\frac aL\sum_i w_i I_i+\frac{1-e^{-a}}L A_z\right)\le1 .
$$
Aquí $E$ es la esperanza en el sorteo de colores. Si la primera cota de (10) vale y falla la tercera, para $a=\eta/30$ el exponente es al menos
$$
 \frac n{Lh}\left[(1-e^{-a})(c-1+\eta/15)-a(c-1+\eta/30)\right]
 \ge \frac{\eta^2 n}{1800 Lh},
$$
usando $1-e^{-a}\ge a-a^2/2$ y $0<c-1+\eta/15<1$. Así la probabilidad de ese fallo conjunto es $\le\exp(-\eta^2 n/(1800Lh))$. Como $n/(p(e)h)\ge n^{1-2v}$ y $\eta^2 n/(Lh)\gg n^{1-v}\eta^3$, los tres costes admiten unión sobre todas las $O(n^{3v})$ elecciones. Se puede fijar un coloreado con (10).

### 6.2. Completar por diferencias

Para una activa $e$ de primo distinto de $h$, la cuota residual de color $z$ en sus sitios individuales es
$$
 r_{e,z}= n_{e,(h,z)}-\sum_{i:e\text{ presente}} I_i
 \ge \frac{n}{2p(e)h}-1>0 .
$$
Al sumar en todos los colores inactivos, la consistencia de las cuotas resta de $n_e$ los aciertos comunes con activas de $h$, ya realizados. Luego se restan los restantes sitios múltiples de $e$. Quedan exactamente sus sitios individuales. Cada uno tiene una única activa. Por ello todos estos repartos se pueden efectuar sin conflicto. Los sitios individuales de una activa del propio $h$ ya tienen su color activo.

Para cada $z$ inactivo faltan ahora
$$
 r_{0,z}=n_{(h,z)}
          -\sum_{e:\,p(e)\ne h} n_{e,(h,z)}
          +\sum_i w_i I_i
$$
sitios. La suma sobre $e$ es sobre las activas. Un sitio múltiple cuenta $d_i^*$ veces en la resta y $d_i^*-1$ veces en la compensación. La resta cuesta a lo sumo $cn/h+O(n^v)$ por las cuotas. De (10) se deduce
$$
 r_{0,z}\ge \eta n/(30h)-O(n^v)>0 ,
$$
pues $n^v/(\eta n/h)\le \rho/\eta=o(1)$. Esta es la holgura que requiere la concentración **inferior** en (10). El total de los $r_{0,z}$ es el número de sitios vacíos, por el tamaño total de las clases y por el llenado anterior. Basta asignarlos según esas cuotas.

Las activas y todas sus parejas con cualquier etiqueta satisfacen ahora los recuentos prescritos. Si se repitiese una terna con dos activas y una inactiva, dos sitios vecinos habrían tomado el mismo color. Las de tres activas no se repiten por §4. La prueba no da restricciones sobre parejas de dos inactivas además de las forzadas por las marginales.

## 7. Precios, optimalidad y obstrucción aritmética

### 7.1. Listas y clases minimizantes

En ambos modelos la contribución al exceso $W$ de las **propias** en los sitios iniciales es $\le\sum_{e\text{ propia}}a_e/n\le2\eta S$. Las parejas añadidas de dos propias cuestan $O(\eta)h_e h_f$ cada una, con redondeo agregado $O(n^{2v-1})=o(\eta)$ en sitios enteros. Así $W=O(\eta)$.

Fijo cualquier activa $e=(h,z)$ y dos intervalos admitidos $I,J$ de §2. Por (8), en cada sitio inicial conservado
$$
 \frac{D_I}{s_I(1+D_J)}\le \frac4{s_J}\le\frac4\mu.
$$
Estos sitios contribuyen a $C_h^{I,J}(z)$ a lo sumo $8\eta/\mu=8t^2$. Fuera de ellos solo aportan las parejas de $e$ con las propias de $I$. En cada una de esas parejas $D_I=1$ y $D_J=0$. El coste agregado de esa parte es
$$
 \frac h{s_I}\sum_{p\in I} t_{e,(p,b_p)}
 =1-\lambda_e+O(\eta)
$$
con error adicional $\le h|I|/(n s_I)\le\rho$ en la versión entera. Es uniforme para todos los $h,z,I,J$. En consecuencia el coste total es a lo sumo $\sigma+8t^2+O(\eta+\rho)<\tau$ eventualmente.

En una etiqueta inactiva de $h$, basta mirar los sitios individuales de cada propia $(p,b_p)$ con $p\in I$. En la versión ponderada, la fracción de cada resultado individual que recibe ese color es al menos $1/h$. Por $v_e>(19/20)h_e$, la consulta es $\ge19/20$. En la versión entera, $r_{(p,b_p),z}\ge n/(2ph)-1$ da $\ge1/2-\rho$. En esos sitios $D_J=0$. Esto excluye toda inactiva incluso en la unión de todos los cortes.

Para $h\in T$ el precio $u_{h,z}=h E X_{h,z}U_A$ de una activa es $s_A(1-\lambda_e)+O(\eta+\rho)$ por el mismo recuento de parejas exteriores y $h a_e/n\le2\eta$. Las inactivas cuestan $\ge s_A(1/2-\rho)$ por los sitios individuales. Como $\sigma\ge t$ y $s_A\asymp1$, la propia es el único mínimo eventualmente. Por tanto $U_1=O(\eta)$ y las clases utilizadas coinciden con la selección de B-221.

### 7.2. Qué puede y qué no puede mejorar una cuenta de parejas

En el conjunto $G$ quedan $k+1$ candidatos por primo de $G'$ y uno en los demás. Todos ellos sirven a la vez para todos los cortes. La media vale $1+y/s_G$ y la proporción con de una a $k$ opciones vale $1-y/(k s_G)$. Por la elección de $y$, se alcanzan los valores límite de §2.3 para cada fila por separado. La construcción a tolerancia $2t$ se refiere a una sucesión positiva que tiende a cero. No afirma que haya opciones de coste exactamente cero.

Para $\tau=1/100$ los dos órdenes de §3.2 conducen a la misma masa límite de $E_G=G\setminus G'$ y admiten todos los pasos de la prueba. Si las adicionales se concentran al final de $G$, $E_G$ es el prefijo de menor tamaño para esa masa salvo el último salto. Para $x_*<x<v$, el prefijo hasta $n^x$ tiene masa estrictamente mayor que $s_{E_G}$ eventualmente. Por tanto $|E_G|\le n^x$. Junto con §2.4 se obtiene $\log|E_G|/\log n\to x_*$. Como $|G|\gg n^v/\log n$ por el argumento del extremo superior de §2.3 del dictamen, $|E_G|/|G|\to0$. Si se concentran al principio, es $G'$ el prefijo, de masa límite $B_\tau(S_0)/k<b_G$, y el mismo argumento da $|G'|/|G|\to0$, luego $|E_G|/|G|\to1$. Ninguna de estas dos afirmaciones sobre la proporción ordinaria se traslada aquí a perfiles aritméticos.

Para ver directamente que las realizaciones pueden violar la aritmética, designo el residuo cero como propia de cada primo y en la versión entera prescribo incluso las cuotas de parejas de ese etiquetado en $[1,n]$. Por (7), las parejas de propias tienen en los sitios iniciales al menos
$$
 \frac{1-2\eta}{2}n\left(S^2-\sum_{\mathcal R}p^{-2}\right)\gg n
$$
aciertos sumados. En los sitios conservados con aciertos, (8) para $I=\mathcal R$ da $D_{\mathcal R}\ge S/(2\eta)$. Por $\binom{d}{3}=\binom{d}{2}(d-2)/3$, aparecen $\gg n/\eta$ ternas distintas de propias, sin repetición. En $[1,n]$ ninguna terna de residuos cero puede coincidir pues el producto de tres primos excede $n$. Este contraste sigue la idea del [§6.2 de la lectura de B-207](../frontera_entera/informe.md).

La escala de la diferencia también se puede mantener al reetiquetar las clases. Adapto explícitamente el argumento propuesto en §6.3 de esa misma lectura. Sea $\mathcal T$ el soporte de las ternas de propias en los sitios conservados, identificado por ternas de primos. Entonces $c_0 n/\eta\le|\mathcal T|\le N_0L^3$ para algún $c_0>0$. Para cualquier asignación aritmética posterior de un residuo por primo, llamo $\mathcal F$ al soporte correspondiente en $[1,n]$. Si $|\mathcal F|>2N_0 L^3$, la diferencia simétrica ya supera $N_0 L^3\gg n/\eta$. Para cada asignación con $|\mathcal F|\le2N_0 L^3$, una propuesta original de §4 contiene alguna terna de propias de $\mathcal F$ con probabilidad
$$
 \le 2N_0 L^3(n^{-u}/\eta)^3=O(n^{1-3u}\eta^{-4})=o(\eta).
$$
Por el momento exponencial a parámetro uno y la independencia entre sitios, la probabilidad de que $\ge\eta N_0$ propuestas toquen $\mathcal F$ es $\le\exp(-\eta N_0/2)$ eventualmente. Hay a lo sumo $\exp(O(n^v\log n))$ asignaciones, y $\eta N_0\asymp n\eta^3$. Intersectando el suceso favorable con los de §4, se puede escoger un núcleo donde para todas esas asignaciones simultáneamente $|\mathcal T\cap\mathcal F|\le\eta N_0 L^3=O(n)$ tras vaciar. En cualquiera de los dos casos $|\mathcal T\triangle\mathcal F|\gg n/\eta$. Esto demuestra la existencia de ejemplos apartados de las progresiones aun si se reetiqueta. No se afirma que toda realización de los recuentos quede apartada de ellas.

**Primer ensayo pendiente.** Para dos propias de primos $p,q$, los índices de los $m$ puntos de la pareja en los enteros son $x_0+p q j$, $0\le j<m$, $1\le x_0\le pq$. Para un tercer primo $h$ el acierto de $z$ exige $((z-x_0)(p q)^{-1}\bmod h)<m$, con el mismo $z$ frente a muchas parejas. El modelo de §6 impone incluso todos los tamaños de las parejas con una activa, sin fijar esos soportes. Sería útil exigir, en los perfiles de pocas opciones, una discrepancia agregada entre esos índices prescritos y los necesarios para mantener la clase propia en cuatro cortes. Los ejemplos aquí construidos muestran una discrepancia en modelos escogidos, sin probar su obligatoriedad en todas las concentraciones. No se ha eliminado la primera clase en los enteros.
