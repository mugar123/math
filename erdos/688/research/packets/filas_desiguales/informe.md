# B-342 · Dos escalas de progresiones completas en las filas de un primo

Producción de Codex, lote 236. Rama `r20/filas_desiguales`, reserva `9b86c575b92fb3c152a5ba5974ee530717f06cfb`, copia `411fa5608124cb2bc14de88667e6d909c1e90952`, versiones 138/15/295.

**Autoría.** El productor inicial `filas_desiguales` redactó los §§1–4 y el primer verificador. Tras el reinicio del entorno, `cierre_filas342` retomó esos borradores para el mismo encargo, repasó la prueba, ajustó (9)–(10), completó los controles y añadió los §§5–7. Es una producción conjunta pendiente de revisión independiente.

**Resultado.** En una fila de longitud $M$, una lista de $M^{o(1)}$ grupos de hasta $M^{.036}$ etiquetas largas por trayectoria corta solo permite identificar alguna etiqueta en una fracción decreciente de los cruces, bajo el presupuesto común (13). Esto vale para todas las clases, sin hipótesis de pérdida. Con $M^\lambda$ grupos la mejor fracción posible es de orden $\lambda$ para $\lambda>0$ fijo pequeño, con ejemplos en los enteros del #688. Con pérdida sublineal, (15) limita incluso listas de $M^{.010}$ grupos si se sortea la etiqueta entre las presentes. La diferencia entre los dos experimentos importa para el objetivo de margen fijo, que sigue abierto.

## Pregunta y criterio de contraste

En $[1,n]$ se elige una clase por cada primo de tres franjas disjuntas $P,A,B$ de exponentes fijos entre $1/e$ y $1/2$. La pérdida es la suma del exceso sobre una incidencia en cada sitio no vacío. ¿Es posible que sea $o(n)$ en una sucesión $n\to\infty$? Excluirlo para una sola elección de franjas daría un margen fijo en la cota superior de Erdős 688.

Primero se comparan las visitas de $A,B$ en los índices de una fila de $P$, con peso recíproco en las filas. El primer ensayo es cambiar de escala en un sitio de cruce y después recorrer una de las progresiones completas. Hay que comprobar si la ley de los nuevos sitios puede seguir concentrada. Como prueba adversa se considera la dependencia entre la etiqueta de ese recorrido y el sitio de partida. La variación total solo se aplica a funciones acotadas. El objetivo es descartar esa concentración o encontrar una nueva restricción necesaria y delimitar con precisión el paso que falla.

## 1. Qué exige la pérdida sublineal

Escribo $X_r(x)=1_{x\equiv z_r\bmod r}$ en $[1,n]$ y $E=n^{-1}\sum_{x=1}^n$. Sea $Q$ cualquier conjunto de primos entre $n^u$ y $n^v$, con $1/e<u<v<1/2$. Para $C\subset Q$ defino

$$
 D_C=\sum_{r\in C}X_r,\qquad s_C=\sum_{r\in C}1/r,\qquad
 g_C=(D_C-1)_+,\qquad w=E g_Q,\qquad \rho=n^{2v-1}+n^{-u}.
$$

Uso $\pi(x)\ll x/\log x$ y $\sum_{n^a<r\le n^b}1/r=\log(b/a)+O_a(1/\log n)$ para primos, con $0<a<b\le1$ fijos. Recuerdo la prueba elemental de [B-330 §1](../vecinos_fijos/informe.md). Los primos de $(h,2h]$ dividen $\binom{2h}h\le4^h$. Sumar diádicamente da $\sum_{r\le x}\log r\ll x$, y separar en $\sqrt x$ da la estimación de $\pi(x)$. En $\log(\lfloor x\rfloor!)$ las potencias de orden $\ge2$ cuestan $O(x)$ por la convergencia de $\sum_r\log r/(r(r-1))$ y quitar los pisos en las primeras potencias cuesta $O(x)$. Comparar con la integral de $\log t$ y dividir por $x$ da $\sum_{r\le x}(\log r)/r=\log x+O(1)$. La suma parcial contra $1/\log t$ termina la cuenta.

Más precisamente se obtiene $\sum_{r\le x}1/r=\log\log x+c_1+O(1/\log x)$, integrando el resto acotado contra $dt/(t\log^2 t)$. Por tanto la estimación de franjas es uniforme si varían los extremos en un compacto de $(0,1]$. En una sucesión de cortes $c_n\to1/e$ con $o(n)$ huecos, la suma de las longitudes de todas las clases sería $(-\log c_n)n+O(n/\log n)=n+o(n)$, pues los redondeos cuestan a lo sumo $\pi(n)$. Restar el número de sitios cubiertos daría pérdida $o(n)$ y, por monotonía, $w=o(1)$ en todo $Q$ de esta sección.

Tomemos $P,A,B\subset Q$ disjuntos, con $s_P,s_A,s_B\ge c_0>0$. Todas las cotas de esta sección son uniformes para esas elecciones. Por el resto chino y un redondeo por pareja,

$$
 E D_C=s_C+O(\rho),\qquad
 E D_C(D_C-1)=s_C^2+O(\rho),\qquad E D_A D_B=s_A s_B+O(\rho).
$$

En el segundo cálculo se quita la diagonal $\sum_{r\in C}r^{-2}\ll n^{-u}$. Así $E g_C^2=s_C^2+O(w+\rho)$, porque $g_C^2=D_C(D_C-1)-g_C$. El paso de $D_A D_B$ a $g_Ag_B$ pierde exactamente $D_A+D_B-1$ donde las dos familias aciertan y cero en los demás sitios. La pérdida se acota por $g_Q$. Como $E g_C^2\le s_C^2+O(\rho)$, en particular

$$
             E(g_A/s_A-g_B/s_B)^2\le \frac{2w}{s_A s_B}+O\left(\frac\rho{\min(s_A,s_B)^2}\right).                   \tag{1}
$$

Es el equilibrio utilizado en [B-334 §2](../traslado_unico/informe.md), aquí con los excesos. Otra vez $D_P1_{D_C>0}\le g_Q$ para $C=A,B$, incluso si hay muchas incidencias de $P$. Con $E D_P^2\ll 1$, Cauchy da

$$
 E D_P\left|D_A/s_A-D_B/s_B\right|\ll_{c_0}\sqrt{w+\rho},\qquad
 E D_P1_{D_A+D_B>0}\le w.                                             \tag{2}
$$

En la fila de $p\in P$ el primer punto es $r_p\in[1,p]$ y el índice $i=1,\ldots,M_p$, con $x=r_p+(i-1)p$ y $M_p=n/p+O(1)$. Para cada $q\in A\cup B$ se obtiene exactamente la progresión

$$
       i\equiv 1+(z_q-r_p)p^{-1}\pmod q.                               \tag{3}
$$

Sea $d_{C,p}$ la cuenta de visitas en estos índices, $N_{C,p}$ su suma y $\mu_{C,p}=d_{C,p}/N_{C,p}$. Se tiene $N_{C,p}=s_C M_p+O(n^v)$, con error relativo $O_{c_0}(n^{2v-1})$. Al sumar (2) por filas y cambiar de normalizaciones queda

$$
 \sum_{p\in P}\frac{1}{p s_P}\left(
    \|\mu_{A,p}-\mu_{B,p}\|_{\rm TV}
       +\frac{|\operatorname{supp}(d_{A,p}+d_{B,p})|}{M_p}
                  \right)\ll_{c_0}\sqrt{w+\rho}.                      \tag{4}
$$

La variación total es media norma uno. En efecto $1/(p M_p)=(1+O(n^{v-1}))/n$, y cambiar cada medida de masa $1+O_{c_0}(n^{2v-1})$ a probabilidad cuesta ese mismo orden en norma uno. Con $w=o(1)$ se pueden imponer a la vez las conclusiones de (4) en las mismas filas salvo masa recíproca $o(1)$ para cualquier número fijo de particiones. La uniformidad permite elegirlas después de las clases, antes del sorteo de $p$. No autoriza una partición distinta para cada $p$ ni un observable de norma creciente.

## 2. Pocas progresiones largas y muchas visitas de las cortas

Cambio los exponentes para separar más las longitudes dentro de la fila. El siguiente lema es incondicional en el intervalo de índices. Las clases son libres, incluidas las de todos los primos que no estén en el grupo que se estudia. No necesito una hipótesis sobre centros.

Sea $I=[1,M]\cap\mathbb Z$. En este apartado $X_r\subset I$ denota el conjunto de una clase completa de primo $r$, con primer término $z_r\in[1,r]$. Sean $A,B$ conjuntos cualesquiera de primos de las franjas

$$
 M^{.729}<a\le M^{.7292},\qquad M^{.970}<b\le M^{.971}.                \tag{5}
$$

Los decimales designan racionales exactos. Para $S\subset A$ denoto
$$
 V_S=\bigcup_{a\in S}X_a,\qquad
 T=\lceil M^{.0185}\rceil,\qquad
 R_S=\{b\in B:|X_b\cap V_S|\ge T\}.
$$

**Lema.** Si $m=|S|\le M^{.036}$, entonces uniformemente en todas las clases, $A,B,S$,

$$
 \boxed{\quad
   \sum_{b\in R_S}\sum_{a\in S}|X_b\cap X_a|
     \le (1+o(1))\sum_{a\in S}|X_a|.\quad}                            \tag{6}
$$

Se puede decir más. Al quitar $o(\sum_{a\in S}|X_a|)$ contactos de la izquierda, **los sitios de los restantes son todos distintos**. En el régimen de (5), las longitudes cortas están entre $M^{.029}-1$ y $M^{.030}+1$. El número de etiquetas largas del grupo puede superar por una potencia de $M$ la longitud máxima de las progresiones cortas. Solo se piden $T$ sitios distintos, una fracción decreciente incluso de la longitud corta mínima. La condición de $T$ recae sobre cada corta por separado.

### 2.1. Tres contactos con sus índices

Escribo $J=\lceil M^{.030}\rceil$. El punto de parámetro del primo $b$ es $(b,z_b)$. Para una terna de etiquetas $a_i\in S$ distintas y tres índices $0\le j_i<J$ distintos, considero los puntos que satisfacen

$$
                 z_b+j_i b\in X_{a_i}\qquad(i=1,2,3).                 \tag{7}
$$

Los índices de (7) comienzan en cero. Como $a b>M$, una etiqueta larga no puede repetirse en sitios distintos de una corta. Hay a lo sumo $N=(mJ)^3$ pruebas ordenadas. Todos los puntos de una prueba están en una recta si hay al menos dos. En efecto el determinante de tres puntos, con una columna de unos, es divisible por cada $a_i$, pues la combinación $z_b+j_i b$ es constante módulo $a_i$. Su módulo es a lo sumo $2M^2$, menor que $a_1a_2a_3$ para $M$ grande.

Sean $(b,z_b),(b',z_{b'})$ dos puntos distintos de una prueba. Toda recta así tiene pendiente $u/v$ con $v>0$ y $(|u|,v)=1$. Cambiando el orden, la diferencia es $g(v,u)$ con $g>0$ entero. El entero $g$ no es divisible por ninguno de los $a_i$. En efecto, a lo sumo uno lo divide por $a_i a_k>M$ para $i\ne k$ y $g\le M$. Si lo dividiera uno, los otros dos deberían dividir respectivamente a $u+j_kv$, de módulo $< M/g<a_k$ por la **diferencia de los sitios**. Dos índices distintos darían entonces $u+j_kv=0$, imposible. Por tanto
$$
              a_i\mid u+j_i v,\qquad a_i\nmid v.                     \tag{8}
$$

El centro racional $c=d/v$ de la recta, $d=v z_b-u b=(b'z_b-b z_{b'})/g$, satisface
$$
 |d|\le M^{1.942}\le M^2,\quad 1\le v\le M^{.971},\quad
    v z_{a_i}\equiv d\pmod {a_i},\quad v z_b\equiv d\pmod b.          \tag{9}
$$
La cota de $|d|$ usa que los dos productos del numerador son positivos y no superan $M^{1.942}$. También $b\nmid v$, pues $v$ divide la diferencia de dos primos distintos de la prueba, uno de ellos $b$. La fracción está reducida, pues $\gcd(d,v)=\gcd(b,v)=1$. Se puede emplear la misma recta para todos los puntos y todas las ternas que la produzcan.

### 2.2. Un centro por progresión y disjunción en cada centro

Descarto los puntos de pruebas con un solo punto y los encuentros de dos rectas **distintas** producidas por dos pruebas que coinciden en dos de los tres contactos $(a_i,j_i)$. Hay a lo sumo $N$ descartes del primer tipo y $O((mJ)^4)$ del segundo, pues los cuatro contactos determinan las dos pruebas salvo un número acotado de posibilidades y dos rectas distintas se encuentran a lo sumo una vez. El coste en (6) es a lo sumo $O(m(mJ)^4)$, que es $o(m M^{.2708})$ por $4(.036+.030)=.264$. Para $m=0$ la conclusión es inmediata y en lo que sigue basta considerar $m>0$.

En cada $b\in R_S$ restante, cada contacto con cualquier $a\in S$ se completa a una prueba (7) con otros dos sitios, por $T\ge3$. Todas las pruebas de ese $b$ dan la misma recta. En efecto dos ternas de sitios distintos se conectan reemplazando un sitio cada vez por otro de la terna objetivo. Tras coincidir los sitios se cambia la etiqueta de uno en uno en los sitios que lo requieran. Los contactos en sitios distintos siempre emplean etiquetas distintas. Permutar los tres contactos no cambia la recta. Por construcción, en cada sustitución la recta permanece igual. Así todos sus contactos satisfacen (9) con un único centro $c$. Este paso impone el centro **después** de observar todas las clases y todos los contactos.

Agrupo los $b$ restantes por centro, sin exigir que sus rectas tengan la misma pendiente. Sea $S_c$ la unión de las etiquetas largas con que tienen contactos los de centro $c$. Cada $S_c$ tiene al menos $T$ miembros. Para cada contacto en $x$ del grupo vale
$$
                         a b\mid v x-d,\qquad v x-d\ne0.              \tag{10}
$$
Si $x=c$ fuese entero en $I$, todos los $a'\in S_c$ tendrían su clase por $x$, y cualquier $b$ del grupo que pasase por $x$ solo podría encontrarlos allí, contra las visitas en $T$ sitios distintos. Se tiene $|v x-d|\le 2M^{1.971}\le2M^2$. No puede haber dos contactos distintos de un mismo grupo en $x$. El entero no nulo sería divisible por al menos tres primos de (5) y el producto supera $2M^2$. Cada grupo cuesta por tanto a lo sumo $\sum_{a\in S_c}|X_a|$.

### 2.3. Reunir todos los centros

Dos centros diferentes tienen a lo sumo cuatro etiquetas largas comunes. Cada una divide el entero no nulo $d v'-d'v$, de módulo $\le4M^3$. Cinco de ellas tendrían producto $>M^{3.645}$. Escribo $l$ para el número de centros y $F=\sum_c|S_c|$. Al contar la multiplicidad de cada etiqueta larga y aplicar Cauchy,

$$
 F^2\le m(F+4l^2),\qquad l\le F/T,\qquad
 F\le\frac{m}{1-4m/T^2}\le 2m.                                       \tag{11}
$$

El denominador se separa de cero para $M$ grande por $.036<2\cdot .0185$. El exceso de contar las etiquetas largas con multiplicidad es $\le4\binom l2\ll m^2/T^2$. Cada una cuesta a lo sumo $M^{.271}+1$ y la longitud mínima es $\ge M^{.2708}-1$. El coste relativo es $O(M^{.036-.037+.0002})=o(1)$. Esto prueba (6).

Para la afirmación de sitios distintos, conservo cada etiqueta larga en un solo grupo. Las parejas perdidas están cubiertas por el mismo coste de repeticiones. Entre grupos distintos los sitios comunes cuestan ahora a lo sumo $\binom m2$, al cobrar una pareja de etiquetas largas diferentes por cada repetición de sitio. Cada pareja se encuentra a lo sumo una vez por el tamaño de su producto. También este error es $o(m M^{.2708})$.

El argumento de intersecciones de soportes de centros se relaciona con [B-61 §§2–3](../colineales/informe.md). Allí se separaban cierres colineales y se usaba la unicidad de ciertos registros por pareja y sitio. Aquí el determinante fuerza la colinealidad para los tres índices especificados, se permite usar **todos** los aciertos y el tamaño del grupo $S$ permite absorber todas las pruebas solitarias y todos los cruces de rectas necesarios. En (8) es esencial controlar el factor común de la dirección, incluso si hay dos puntos solamente.

## 3. Predicciones por grupos bajo pérdida sublineal

Las franjas del intervalo original serán

$$
 P:(.495,.49501],\qquad A:(.36817,.36821],\qquad B:(.4899,.4902].   \tag{12}
$$

Cada par denota exponentes de $n$, con extremo inferior estricto. Son disjuntas y su menor exponente supera $1/e$ por la serie de $e$ hasta $1/6!$. En §1 tomo $u=.36817$ y $v=.49501$, distintos de los parámetros locales de las rectas. En la fila de $p\in P$, $\log_n M_p=1-\log_n p+o(1)$ uniformemente. Tenemos
$$
 .729\cdot .505 < .36817 < .36821 < .7292\cdot .50499,\qquad
 .970\cdot .505 < .4899 < .4902 < .971\cdot .50499 .
$$
Por tanto (5) se aplica en todas estas filas a partir de un mismo tamaño. En la notación de (3), $X_{a,p}$ y $X_{b,p}$ serán los conjuntos de índices visitados. Hay $n^{.13678+o(1)}$ o más visitas por $a$ y como máximo $n^{.0151+o(1)}$ por $b$.

### 3.1. Qué información se permite dar

Para cada $p$, con $M=M_p$, se admite **cualquier** familia $\mathcal S_p$ de grupos $S\subset A$ con presupuesto
$$
 |S|\le M^{.036},\qquad
 \sum_{S\in\mathcal S_p}\sum_{a\in S}|X_{a,p}|\le C M                 \tag{13}
$$
para $C$ fijo. En particular sirve cualquier partición de $A$ en grupos de ese tamaño máximo. Se permiten solapamientos, pagados con multiplicidad. Cada pareja $p,b$ puede seleccionar libremente una lista $\mathcal L_{p,b}$ de hasta $K=\lfloor M^{.010}\rfloor$ de esos grupos. Escribo $U_{p,b}=\bigcup_{S\in\mathcal L_{p,b}} S$. Las familias y listas pueden decidirse **a la vez después de conocer todas las clases**, con familias distintas en cada $p$ y listas distintas en cada $(p,b)$. No pueden cambiar en los distintos índices de esa misma pareja.

Doy peso uno a cada cruce $(p,b,x)$, con $X_p(x)=X_b(x)=1$, contabilizando tanto las etiquetas como la posición original. Si hay algún acierto de $A$ en $x$, sorteo uno uniformemente. Se pide adivinarlo con $U_{p,b}$. Si no lo hay se anota fallo. La cantidad de aciertos esperada dividida por $n$ es

$$
 R=\frac1n\sum_{p\in P,b\in B}\sum_{x=1}^n
     X_p(x)X_b(x)\,\frac{D_{U_{p,b}}(x)}{\max(1,D_A(x))}.               \tag{14}
$$

**Teorema.** En (12), con $w$ de §1 para $Q=P\cup A\cup B$, existe una constante $C'$ que depende solo de $C$ y de las franjas, tal que para todo $n$ suficientemente grande, toda asignación y todas las decisiones de (13),
$$
              R\le C'\left(\sqrt{w+\rho}+n^{-.0002}\right).             \tag{15}
$$
En particular con $w=o(1)$ la probabilidad de acierto tiende a cero, pues el número de cruces es $(s_Ps_B+o(1))n$ con $s_P s_B$ separado de cero. En esta situación, por (2) la probabilidad de **no tener etiqueta de $A$ para sortear** es $o(1)$. La capacidad de un solo grupo supera la longitud máxima de las progresiones cortas. Importa que el presupuesto de (13) sea común a todas las elecciones de $b$ en la fila de $p$.

**Prueba de (15).** En cada fila, para cada grupo $S$ uso $R_S$ del lema. Para una pareja $p,b$, los grupos de su lista para los que $b\notin R_S$ cubren en total a lo sumo $KT$ sitios de $X_{b,p}$. Su contribución al sumando de probabilidad en cada uno es a lo sumo uno. En toda la fila cuestan
$$
                  KT |B|\ll M^{.010+.0185+.971}= M^{.9995}.
$$

En los restantes grupos, si $D_A(x)\ge k$ con $k\ge1$ real, se puede pagar $1/k$ por pareja de etiquetas. Sumando (6) sobre **todos** los grupos de la fila, incluso los no usados en cada $b$, se pagan a lo sumo $(1+o(1)) C M/k$ en esa fila. El error relativo es uniforme, así que el número de grupos no lo amplía. En los sitios con $D_A(x)<k$ y en todas las filas juntas se paga a lo sumo
$$
 E D_P D_B 1_{D_A<k}
  \le s_B E D_P |D_A/s_A-D_B/s_B|
       + \frac{s_B}{s_A} k E D_P1_{D_A>0}
   \ll \sqrt{w+\rho}+k w
$$
en las unidades de (14), por (2). Como $\sum_{p\in P}M_p=O(n)$ y $\min M_p\gg n^{.50499}$, tomar $k=\max(1,(w+\rho)^{-1/2})$ prueba (15), usando también $w=O(1)$. No se ha estimado la media de una multiplicidad sin recortar por la variación total.

### 3.2. Una decisión común en un sitio de la fila

Hay un refuerzo para particiones, y más generalmente si cada etiqueta $a$ pertenece a lo sumo a $L_0$ grupos de cada fila. Escojo para cada $p,x$ una colección $F_{p,x}$ de hasta $h$ etiquetas de $A$ que aciertan en $x$. Puede ser vacía. Se admite decidirlo tras ver todas las clases, grupos y listas, con la condición de usar **la misma colección para todos los $b$ que pasan por $x$ en esa fila**. Con $K$ de §3.1,
$$
 \frac1n\sum_{p,b,x} X_p(x)X_b(x)
                1_{F_{p,x}\cap U_{p,b}\ne\varnothing}
      \ \le\ hL_0 w + O_C(n^{-.0002}).                              \tag{15a}
$$
En efecto, descarto los contactos en las cortas fuera de $R_S$ como en (15) y los excepcionales de (6) hasta dejar sitios distintos dentro de cada grupo. El segundo descarte cuesta $O(M^{-.0008})$ veces el presupuesto por (11), el coste relativo $O(M^{-.0068})$ de §2.2 y el de $O(m^2)$ contactos en §2.3. Después cada grupo que contenga una de las etiquetas elegidas puede cobrar a lo sumo un $b$ en ese $p,x$. Quedan a lo sumo $hL_0$ éxitos por $p,x$ con $D_A(x)>0$. Se aplica (2). La constante del error es independiente de $h,L_0$. Con $h=1$ y una partición se obtiene $w+O_C(n^{-.0002})$ para **cualquier** decisión común. También para (14), por esperanza sobre una elección uniforme en cada $p,x$, que tiene las mismas probabilidades marginales que el sorteo por cruce.

Esta conclusión admite todo $A$. Al permitir que $F$ dependa del $b$ a igualdad de $p,x$ se puede estar cobrando un grupo distinto por cada $b$. La cota por $hL_0$ ya no se sigue del argumento. El apartado siguiente trata la elección completamente libre reduciendo el coste de los grupos.

### 3.3. Una etiqueta elegida por separado en cada cruce

Hay una consecuencia que no necesita sortear la etiqueta larga. Elijamos $\delta=\delta_n\to0$ tan despacio que $w+\sqrt\rho=o(\delta)$, suponiendo $w\to0$. Se puede tomar $\delta=(w+\sqrt\rho)^{1/2}$. Considérese **cualquier** $A'\subseteq A$ con $\delta\le s_{A'}\le2\delta$. Existen por adición sucesiva, ya que el coste máximo $1/a$ es $o(\delta)$ y $s_A$ tiene límite positivo. Para cada $p$ se puede repartir $A'$ en grupos de tamaño $\le M_p^{.036}$, y para cada $p,b$ escoger hasta $\lfloor M_p^{.010}\rfloor$ de esos grupos. También se permiten listas de grupos solapados si el coste de (13) es $o(M_p)$ uniformemente, sin otra condición que el tamaño de cada grupo. Sigue siendo posible decidirlo todo después de las clases y **de las etiquetas que se quiera conservar en cada cruce**.

Pongo $h_n=\lfloor\sqrt{\delta/(w+\rho)}\rfloor\to\infty$. Con $U_{p,b}$ como en §3.1,

$$
 \boxed{\quad
 \frac1n\sum_{p,b}\sum_{x=1}^n X_p(x)X_b(x)
    1_{D_{A'}(x)\ge h_n}\,1_{D_{U_{p,b}}(x)=0}
                  =s_Ps_B+o(1).\quad}                                  \tag{16}
$$

Así, en casi todos los cruces de $p,b$ hay muchas etiquetas largas de $A'$ para elegir, **sin que las listas recojan siquiera una**. La afirmación es uniforme en $A'$ y en los repartos con un mismo tope de coste relativo tendente a cero. No se dice que los mismos cruces fallen para todas las listas. El paso a casi todas las parejas $(p,b)$ y casi todos los índices de cada una, por masa $1/(pb)$, se sigue por Markov, usando $n/(pb)+O(1)=(1+o(1))n/(pb)$.

**Prueba.** La cuenta de (1) da un error cuadrático $O(w/\delta+\rho/\delta^2)=o(1)$ para $A'$ y $B$. El de (2) sigue siendo $o(1)$, pues reponer los indicadores cuesta $O(w/\delta)$. Por tanto
$$
 E D_P D_B1_{D_{A'}<h_n}\le o(1)+O(h_n w/\delta)=o(1).
$$
También se conserva (4) para $A'$ y $B$, con error $o(1)$ por el mismo cambio y el redondeo relativo $O(\rho/\delta)$. Por otra parte, en cada fila y **sin usar ninguna pérdida**, la cuenta que condujo a (15), sin dividir por el número de etiquetas disponibles, da
$$
 \sum_{b\in B}\left|X_{b,p}\cap\bigcup_{a\in U_{p,b}}X_{a,p}\right|
 \le O(M_p^{.9995})+(1+o(1))
     \sum_{S\in\mathcal S_p}\sum_{a\in S}|X_{a,p}|.                    \tag{17}
$$
Para una partición de $A'$ la última suma es $M_p s_{A'}+O(n^{.36821})=o(M_p)$. En toda familia con el coste admitido se obtiene igualmente $o(M_p)$. Sumando y restando de $E D_P D_B$ se prueba (16). La mezcla de los dos argumentos es importante. El equilibrio se usa para la existencia de las etiquetas y (6) para el fracaso simultáneo de los grupos.

### 3.4. Cuánto margen daría una predicción de proporción fija

Para (14) se puede hacer explícito el coste asintótico. Conviene sumar el peso de los cruces sin etiqueta de $A$,
$$
                       R^+=R+E D_P D_B1_{D_A=0}.
$$
Sin esa corrección, la asignación de resto cero en todos los primos tendría $R=0$ porque el producto de tres etiquetas supera $n$. El ejemplo con el mismo resto tiene $R^+=s_Ps_B+o(1)$. Sean $s_P^*,s_A^*,s_B^*$ los límites positivos de las tres masas de (12) y
$$
 L_C=\sqrt{\frac{2s_B^*(s_P^*+(s_P^*)^2)}{s_A^*}}+
                     2\sqrt{\frac{C s_P^*s_B^*}{s_A^*}} .
$$
En cualquier subsucesión con $w\to w_0$,
$$
                       \limsup R^+\le w_0+L_C\sqrt{w_0}.              \tag{18}
$$
En efecto, para cualquier $k>0$ fijo en la prueba de (15), en $D_A<k$ uso $D_B=g_B+1_{D_B>0}$, $g_A\le k1_{D_A>0}$ y (1). Cauchy da un coste límite de a lo sumo
$$
 w_0+\sqrt{2s_B^*(s_P^*+(s_P^*)^2)w_0/s_A^*}
          +(s_B^*/s_A^*)k w_0 .
$$
Los fallos por falta de etiqueta se han incluido ya en el coste de $D_A<k$. El otro término cuesta a lo sumo $C s_P^*/k$, pues $1/D_A\le1/k$ en $D_A\ge k$, también si $0<k<1$. Tomar el ínfimo en $k$ prueba (18), incluido $w_0=0$.

Por ejemplo, si para todo $n$ grande y toda asignación se pudiera garantizar un reparto de (13) con $R^+\ge\eta>0$ fijo, la pérdida de las tres franjas tendría límite inferior al menos
$$
      \omega=\left((\sqrt{L_C^2+4\eta}-L_C)/2\right)^2>0.              \tag{19}
$$
Se aplica (18) en una subsucesión que alcance el límite inferior de las pérdidas mínimas. En todo corte fijo $\exp(-1-\omega)<c<1/e$ están incluidas las tres franjas y añadir clases no disminuye la pérdida. Por la suma de recíprocos de §1 y el error total $O(\pi(n))$ de los extremos, la proporción de huecos sería $\ge1+\log c+\omega-o(1)>0$. Una cobertura en un corte superior se extendería a este. Por monotonía del supremo estricto se obtendría $\limsup\varepsilon_n\le\exp(-1-\omega)$. La existencia del reparto de éxito fijo es una condición suficiente, no se ha demostrado.

## 4. Dos límites de la predicción

### 4.1. Dar un grupo nuevo por trayectoria

En (16), $h_n$ puede reemplazarse por $k_n=\min(h_n,\lfloor n^{.001}\rfloor)$. Si se suprime el presupuesto común, para cada $(p,b)$ se puede tomar un solo grupo de $A'$ que contenga cualesquiera $k_n$ de las etiquetas en cada sitio con $D_{A'}\ge k_n$. Su tamaño es a lo sumo
$$
 k_n |X_{b,p}|\le n^{.001}(M_p^{.030}+1)<M_p^{.036}
$$
eventualmente, porque $.006\cdot .50499>.001$. Con esta regla se recogerían hasta $k_n$ etiquetas por sitio en una proporción $1-o(1)$ de los cruces, frente a ninguna en (16). Es una afirmación condicional en el mismo régimen hipotético, y explica por qué no basta contar los índices de $b$.

### 4.2. Sustituir todas las parejas por muchas parejas señaladas

Se puede dar un ejemplo en los **enteros del #688**, con las franjas (12), respetando incluso el presupuesto común. Para todo $n$ grande, señalo $\lfloor n^{.17}\rfloor$ etiquetas de $P$ y otras tantas de $B$. Las llamo $P_0,B_0$. Hay clases para las cuales, en cada trayectoria completa de $p\in P_0$, $b\in B_0$ y en todos sus sitios, hay exactamente $k=\lfloor n^{.001}\rfloor$ etiquetas de $A$ que aciertan. **Un solo grupo por trayectoria** contiene todas ellas. Los grupos en la fila de $p$ son disjuntos y se pueden completar a una partición de $A$.

Para verlo, elijo resto cero en $P\cup B$. Los sitios de las parejas señaladas son todos distintos entre parejas, porque cada repetición daría un múltiplo de al menos tres primos, mayor que $n$. Su conjunto $Y$ tiene
$$
          |Y|\le n^{.34} n^{1-.495-.4899}=n^{.3551}.
$$
Cada franja de (12) contiene $\gg n^u$ primos, con $u$ su extremo inferior, por la masa recíproca de §1. Asigno a cada $x\in Y$ exactamente $k$ primos de $A$ nuevos, de clase $x$, evitando a los divisores de $x-y$ para todo $y\in Y\setminus\{x\}$. En cada elección hay a lo sumo $k |Y|$ ya usados y $2|Y|$ prohibidos, pues tres de los divisores distintos tendrían producto mayor que $n$. Sobran primos por $.3561<.36817$. Cada primo de $A$ no usado recibe un resto que no aparezca en $Y$, posible ya que $|Y|<\min A$. No hay otros aciertos de $A$ sobre $Y$.

La unión de las etiquetas asignadas a una pareja tiene tamaño a lo sumo $n^{.0161}<M_p^{.036}$, y estas uniones son disjuntas incluso entre parejas de filas diferentes. Se completa con grupos unitarios. En el sorteo de (14) condicionado a los primos señalados se adivina la etiqueta con probabilidad uno. En cambio toda su masa es $o(n)$ en la suma de (14). El ejemplo también se puede completar en el resto de los primos disponibles del #688, sin ninguna pretensión de cobertura. No tiene pérdida sublineal en las franjas. Por ejemplo, ya en $P\cup B$ las clases de resto cero dan grado a lo sumo dos y pierden al menos $(s_Ps_B+o(1))n$ por CRT.

El contraste se inspira en [B-330 §3](../vecinos_fijos/informe.md), que realiza ternas en filas señaladas con otras longitudes y cuantificadores. Aquí cada trayectoria señalada conserva **todos** sus sitios, las etiquetas de apoyo pueden ser distintas en todos ellos y hay simultaneidad en el producto $P_0\times B_0$. Por ello no se puede esperar la imposibilidad de (16) en una colección pequeña solamente por su cardinal creciente.


## 5. Alcance exacto de las listas sin hipótesis de pérdida

Cuento ahora un éxito si se encuentra **alguna** etiqueta de $A$ en la lista, sin reducir $A$ ni sortear entre aciertos. Conservo (12)–(13) y cambio el tamaño de lista a $K=\lfloor M_p^\lambda\rfloor$. La nueva cuenta normalizada es
$$
 \widetilde R=\frac1n\sum_{p\in P,b\in B}\sum_{x=1}^n
           X_p(x)X_b(x)1_{D_{U_{p,b}}(x)>0}.
$$

**Teorema.** Sean $C\ge1$ fijo y $0<\lambda\le .0001$ fijo. Existen constantes $c_2>0$ y $c_3(C)<\infty$ independientes de $\lambda$ tales que
$$
 c_2\lambda\ \le\ \liminf_{n\to\infty}\max R
      \ \le\ \limsup_{n\to\infty}\max\widetilde R
      \ \le\ c_3(C)\lambda .                                          \tag{20}
$$
Los máximos se toman sobre todas las clases, familias y listas a la vez. Se puede exigir en la primera desigualdad que cada familia sea una partición. En la última basta que el coste respete (13). La fracción de cruces se obtiene dividiendo por $s_Ps_B+o(1)$, cantidad separada de cero. En particular, para cualquier tope $K=M_p^{o(1)}$ uniforme en $p$, $\widetilde R=o(1)$ para **toda** asignación, tomando primero $\lambda$ fijo y luego $\lambda\downarrow0$. La cota inferior de (20) se prueba en §6.

### 5.1. La desigualdad por grupo y el cociente de un contacto

En (5) fijo $S\subset A$ de tamaño $\le M^{.036}$. Para todo $0<\epsilon\le .005$ fijo, con $\lambda=\epsilon/10$, y todo $B'\subseteq B$, probaré
$$
 \sum_{b\in B'}|X_b\cap V_S|
 \ \le\ \big(C_4\epsilon+o_\epsilon(1)\big)\sum_{a\in S}|X_a|
          + o_\epsilon(M^{-\lambda})\sum_{b\in B'} |X_b| ,              \tag{21}
$$
con $C_4$ absoluto y errores uniformes. Es importante poder elegir $B'$ libremente. En cada fila de (12) se toma para cada grupo el conjunto de los $b$ que lo eligieron. Por (13) la primera suma se cobra en total sobre $\le C M_p$ incidencias largas. La segunda se cobra sobre $\le M_p^\lambda\sum_{b\in B}|X_{b,p}|=O(M_p^{1+\lambda})$ visitas. Usando $\sum_p M_p/n=s_P+o(1)$ resulta la cota superior de (20). La suma sobre grupos mayora la unión de los aciertos aunque los grupos se solapen.

Supongo $S$ no vacío. Los $b\notin R_S$ de §2 cuestan una fracción $O(M^{.0185-.029})=o(M^{-\lambda})$ de su propia longitud. En los demás descarto las pruebas solitarias y los cruces de rectas de §2.2, a coste $o(\sum_{a\in S}|X_a|)$. Mantengo los centros de todo $R_S$ antes de restringir a $B'$. Por (11) puedo pagar, sumando sobre centros,
$$
             \sum_c\sum_{a\in S_c}|X_a|
                     \le (1+o(1))\sum_{a\in S}|X_a|.
$$
En cada $c=d/v$ me quedan contactos de la forma
$$
          v x-d=a b t,\qquad
          t\in\mathbb Z\setminus\{0\},\quad (a b t,v)=1,\quad
          |t|\le 2 M^{1.001}/a\le 2M^{.272}.                           \tag{22}
$$
Se usan (9)–(10) y $b>M^{.970}$. Para $a,t$ fijos los $b$ candidatos están en una sola clase módulo $v$ dentro de un intervalo de longitud $\le v M/(a|t|)$. Para cada uno se recupera $x$ de (22). Así su coste es a lo sumo $1+M/(a|t|)$. Se distinguen dos rangos.

### 5.2. Cocientes pequeños

Para $1\le |t|\le 2M^\epsilon$ la primalidad de $b$ permite pagar
$$
                \ll \frac M{a|t|\log M}\frac{v}{\varphi(v)}             \tag{23}
$$
por $a,t$. Doy la criba para que conste la uniformidad en la dirección. La clase de $b$ es invertible porque $d$ lo es. Los parámetros enteros de esa progresión se recorren en un intervalo de longitud $\le Y=M/(a|t|)$, con $Y\gg M^{.2658}$. Pongo $z=M^{.02}$, uso los $j\le z$ libres de cuadrados y coprimos con $v$, y escribo
$$
 G=\sum_j\frac1{\varphi(j)},\qquad y_j=\frac{\mu(j)}{\varphi(j)G},
 \qquad \beta_i=i\sum_{i\mid j}\mu(j/i)y_j.
$$
Aquí $\mu$ es la función de Möbius, $\varphi$ la de Euler y ambas valen uno en 1. Se tiene $\beta_1=1$, $|\beta_i|\le i$ y
$$
 \sum_{i,j}\frac{\beta_i\beta_j}{[i,j]}
  =\sum_l\varphi(l)\left(\sum_{l\mid i}\frac{\beta_i}{i}\right)^2
  =\sum_l\varphi(l)y_l^2=1/G
$$
por $\sum_{l\mid k}\varphi(l)=k$, inversión y el mínimo común múltiplo $[i,j]$. Cada primo $b$ considerado da uno en $(\sum_{i\mid b}\beta_i)^2$. Sumando también sobre los demás valores de la progresión, el recuento en una clase por $[i,j]$ da $\le Y/G+O(z^4)$. Agrupar la suma armónica coprima con $v$ hasta $z$ por el producto de los primos distintos de cada entero la acota por $G$, pues la serie de recíprocos de todos los enteros con ese producto $j$ vale $1/\varphi(j)$. A su vez dicha suma armónica es $\ge(\varphi(v)/v)\log z$ al extraer de cada entero sus factores soportados en los primos de $v$ y sumar toda la serie de esos factores. Esto da (23), incluido $v=1$.

Para $Y_0=2M^\epsilon$ se tiene
$$
 \sum_{\substack{1\le t\le Y_0\\(t,v)=1}}\frac1t
 \le \prod_{\substack{r\le Y_0,\ r\ {\rm primo}\\ r\nmid v}}(1-1/r)^{-1}
 \ll (\varphi(v)/v)\log Y_0 .
$$
En efecto, el producto sin excluir primos es $O(\log Y_0)$ por la suma de recíprocos de §1 y $\sum_{r\ge2}r^{-2}<\infty$. Los primos de $v$ mayores que $Y_0$ aportan $O(\log M/Y_0)=o_\epsilon(1)$ en el logaritmo del factor que falta. Así (23) sumada en ambos signos cuesta $\le (C_4\epsilon+o_\epsilon(1))M/a$. El factor por la coprimalidad de $t$ es necesario para la constante uniforme. Esta parte de la prueba adapta la criba de [B-61 §5](../colineales/informe.md).

### 5.3. Cocientes grandes y caminos entre etiquetas

Parto $a\in S_c$, $|X_b|$ y $|t|$ en intervalos diádicos $[A_0,2A_0)$, $[J,2J)$ y $[H,2H)$ respectivamente. Para los cocientes $|t|>2M^\epsilon$ se tiene $H>M^\epsilon$. El signo de $t$ se fija por separado. Uso $J$ local a esta prueba, con
$$
             M^{.029}/4\le J\le 2M^{.030}.
$$
Sea $m_0\le M^{.036}$ la cuenta de etiquetas de $S_c$ en el intervalo de $a$. Para las que dan algún contacto del bloque, uno cada $a$ con la pareja
$$
             \left(a t\bmod v,\ \left\lfloor\frac{a t}{Jv}\right\rfloor\right)
                                                                        \tag{24}
$$
por una arista etiquetada $t$. **Una sola arista por $(a,t)$**, aunque se use para muchos $b$. De hecho, con $a$ fijo, dos valores de $t$ en el mismo vértice derecho diferirían en un múltiplo de $v$ de módulo $<Jv/a<v$, así que serían iguales. El grafo se construye con los contactos restantes de $B'$ en el centro y bloque indicados.

Para cada $b$ del bloque se ven a lo sumo cinco vértices derechos de (24). El primer componente es $-d b^{-1}\bmod v$ y $a t=(vx-d)/b$ recorre un intervalo de longitud $\le v M/b\le (2J+1)v$. Para ese $b$ los contactos usan aristas distintas. Descarto las aristas de vértices derechos de grado inferior a
$$
                          L=J M^{-\lambda}/(\log M)^4 .
$$
En ese bloque se descartan $\le5L$ contactos de cada $b$. Para un $b$ hay $O(\log^2 M)$ bloques posibles porque el centro y la escala $J$ son únicos dentro de $S$. En total esto cuesta $o(M^{-\lambda})|X_b|$ por $b$.

Sea $E_0$ el número de aristas que quedan en el bloque y supongo $E_0>0$. Para contar caminos extraigo un subgrafo no vacío, borrando sucesivamente los vértices izquierdos de grado $<E_0/(4m_0)$ o los derechos de grado $<L/2$. Se pierden a lo sumo $E_0/4+E_0/2$ aristas, pues hay a lo sumo $E_0/L$ vértices derechos que se conservaron. Este subgrafo solo sirve para acotar $E_0$.

Desde un $a_0$ del subgrafo con aristas, cuento caminos de $k$ pasos de ida y vuelta, permitiendo repeticiones. Hay por lo menos $(E_0 L/(8m_0))^k$ caminos. Si los pasos son
$$
              a_{i-1}\xrightarrow{t_i} \ \cdot
                         \xleftarrow{t_i'}a_i\qquad(1\le i\le k),
$$
se cumple que $a_{i-1}t_i-a_i t_i'$ es múltiplo de $v$ de módulo menor que $J v$. Multiplicando cada diferencia por $\prod_{j<i}t'_j\prod_{j>i}t_j$ y sumando,
$$
 v\mid a_0\prod_{i=1}^k t_i-a_k\prod_{i=1}^k t'_i,\qquad
 \left|a_0\prod_{i=1}^k t_i-a_k\prod_{i=1}^k t'_i\right|
            \le k J v(2H)^{k-1}.                                       \tag{25}
$$
Si $2 k J(2H)^{k-1}<a_0$, dados $a_k$ y todos los $t'_i$ hay a lo sumo un producto $\prod_i t_i$. En efecto (25) fija una clase módulo $v$ por $(a_0,v)=1$ y un intervalo más corto que $v$. Para $k$ acotado y producto de altura polinómica hay $M^{o(1)}$ descomposiciones ordenadas. Para cada primo $r$ de exponente $j$, las maneras de repartirlo son $\binom{j+k-1}{k-1}\le k^j$, absorbibles en $r^{\eta j}$ para cualquier $\eta>0$ en los primos grandes. En los otros se paga una constante por primo por el crecimiento polinómico en $j$. El signo está fijado.

Dados los dos vectores de etiquetas, desde cada $a_{i-1}$ se recupera el vértice derecho y quedan a lo sumo $1+J/H$ opciones para $a_i$, pues $t'_i$ es invertible módulo $v$ y la condición de intervalo en (24) tiene longitud $Jv/|t'_i|$. El último $a_k$ ya está fijado. Para $m_0$ posibles finales y a lo sumo $H^k$ vectores de vuelta se concluye
$$
 \left(\frac{E_0 L}{8m_0}\right)^k
       \le m_0 H^k M^{o(1)}(1+J/H)^{k-1},\qquad
 \frac{E_0}{m_0 H}
       \ll \frac{M^{o(1)}}{L}m_0^{1/k}(1+J/H)^{1-1/k}.                \tag{26}
$$

Pongo $h=\log_M H$ y $k=1+\lceil .020/h\rceil$, acotado en función de $\epsilon$. Entonces
$$
          .020\le(k-1)h\le .020+h\le .292+o(1).
$$
Por $a_0>M^{.729}$ y $J\ll M^{.030}$ se verifica la hipótesis de (25). Si $H\le J$, (26) da
$$
 \frac{E_0}{m_0 H}\ll M^{\lambda+o_\epsilon(1)}
                \left(\frac{m_0}{J H^{k-1}}\right)^{1/k}
       \ll M^{\lambda-.013/k+o_\epsilon(1)} .
$$
Aquí $.013/k\ge .013\epsilon/(2\epsilon+.020)>.4\epsilon$. Si $H>J$, se tiene $k=2$ para $M$ grande y la cota es $O(M^{\lambda-.011+o_\epsilon(1)})$.

Cada arista retenida cuesta a lo sumo $1+M/(A_0 H)$ por (22). En el primer caso $A_0 H=o(M)$. En el segundo se tiene $A_0 H\le 2M^{1.001}$ por la presencia de una arista. En ambos el coste del bloque ahorra una potencia de $M$ respecto de $m_0 M/A_0$, pues $\lambda=\epsilon/10\le.0005$. Las $O(\log^2 M)$ posibilidades de $H,J$ por escala de $a$ y los dos signos quedan absorbidos. Sumando las escalas de $a$ se paga $o_\epsilon(\sum_{a\in S_c}|X_a|)$, ya que cada longitud es $M/a+O(1)$. Así se cierra (21), incluidos los costes de los descartes anteriores. La prueba usa progresiones completas en el intervalo tanto al acotar $J$ como al recuperar las etiquetas a partir de (25).

## 6. Una proporción de orden $\lambda$ es posible en los enteros

Fijo $0<\lambda\le .0001$, $\theta=\lambda/4$, $\sigma=1.35322$ y una potencia de dos $V$ con $n^{\sigma-1}\le V<2 n^{\sigma-1}$. Para todo primo $r$ de las tres franjas de (12) elijo la clase
$$
                         V x\equiv d\pmod r,                           \tag{27}
$$
con un solo $d$ impar de $[1,nV]$. No hay conflicto con el primo dos para $n$ grande. Para cualquier $x\in[1,n]$ se tiene $0<|V x-d|<nV$ y el producto de cuatro primos distintos de las franjas supera $nV$ por $4\cdot .36817>1.35322$. Luego en cada sitio con un acierto de cada franja los tres son únicos.

En todas las filas uso la misma partición de $A$ por restos módulo $V$. Cada grupo tiene tamaño $\le1+n^{.36821}/V\le M_p^{.036}$ para $n$ grande y el coste total por fila es $(s_A+o(1))M_p<M_p$. Para cada $p,b$ elijo los grupos de restos
$$
                       -d\,(p b t)^{-1}\pmod V,\qquad
                  1\le |t|\le 2n^\theta,\quad t\text{ impar}.           \tag{28}
$$
Se permiten ambos signos. Se omiten los restos sin grupo. El número es $\le4n^\theta\le \lfloor M_p^\lambda\rfloor$ para todo $n$ suficientemente grande en función de $\lambda$.

Si $x$ pertenece a las clases de $p,a,b$ y se cumple
$$
                         n^{\sigma-\theta}<p a b
                                \le n^{\sigma-\theta/2},              \tag{29}
$$
el entero $t=(Vx-d)/(p a b)$ es impar, no nulo, y tiene módulo $\le 2 n^\theta$. Al reducir módulo $V$ se obtiene precisamente (28) para $a$. La lista acierta con probabilidad uno.

Para $d$ uniforme en los impares de $[1,nV]$ y $p,a,b$ fijos de (29), la probabilidad de ese cruce en cada $x$ es $1/(pab)+O(1/(nV))=(1+o_\lambda(1))/(pab)$, pues el módulo es impar. La unicidad de la terna en $x$ permite sumar. Para cada $p,a$ el intervalo de exponentes de $b$ dado por (29) está contenido en $(.4899,.4902]$, pues
$$
 .4899 < .49000-\theta
       \le \sigma-\theta-\log_n(pa)
       < \sigma-\theta/2-\log_n(pa)
       \le .49005-\theta/2 < .4902 .
$$
Por §1 su masa recíproca es al menos $\theta/2-o(1)$ uniformemente, integrando $du/u\ge du$ en ese intervalo. Por tanto
$$
        \mathbf E_d R\ \ge\ s_P^*s_A^*\theta/2-o_\lambda(1).
$$
Tomar un $d$ que alcance la media prueba (20) con $c_2=s_P^*s_A^*/8$. Se han mantenido todas las filas a la vez. Se pueden completar libremente los demás primos disponibles del #688. La idea de variar un único numerador impar procede de [B-61 §6](../colineales/informe.md). Aquí se limita el número de grupos **a lo largo de toda una trayectoria** mediante (29) y se usan franjas de tres longitudes distintas.

El ejemplo tiene $w\ge s_P^*s_B^*-o(1)$. En efecto $D_P D_B\le g_Q$ en grado total a lo sumo tres, y se aplica §1. Así no proporciona una casi cobertura. Permite distinguir dos extremos del ensayo. Una lista de tamaño subpolinómico falla sin ninguna condición sobre $w$ por (20). Una lista de tamaño $M^\lambda$ sí puede explicar una fracción fija con pérdida positiva, pero (15) lo impide en pérdida sublineal para el sorteo uniforme. El ejemplo de §4.2 con una sola opción tampoco contradice (20), porque allí solo se exige éxito en una colección de masa decreciente.

### 6.1. Primer obstáculo y siguiente ensayo

La comparación (4) cubre los exponentes sugeridos en la ficha, por ejemplo $P:(.368,.3681]$, $A:(.370,.371]$, $B:(.489,.490]$. Para la prueba aritmética elegí (12). En la primera elección el exponente del paso largo en índices ronda $.585$ y el de la longitud corta ronda $.225$. En ese régimen $3\cdot .585<2$ no alcanza para la cota $2M^2$ del determinante. Incluso si se ajusta esa cota, el descarte de pruebas adyacentes cuesta demasiado por $4(.036+.225)>1-.585$. En (12) el ancla se acerca a la raíz para poder pagar esos descartes. Sigue siendo válida la implicación de margen de §3.4, que solo necesita una elección de franjas.

El paso ausente para el #688 es convertir la cercanía de medidas de sitios en una predicción con gasto común de las **etiquetas** de alguna fracción fija. En §4.1 se puede codificar cada trayectoria por separado, con coste potencialmente excesivo. El §5 muestra que ni un éxito parcial de tamaño fijo se obtiene en general con $M^{o(1)}$ grupos, aun permitiendo adivinar la etiqueta más favorable a posteriori. Para $K=M^{.010}$, demostrar $R^+\ge\eta>0$ en el mejor reparto daría (19). Sigue abierta la posibilidad de que todas las predicciones permitidas fallen a la vez en una sucesión de pérdida decreciente.

Una forma concreta de avanzar es estudiar la reutilización de las etiquetas en (28) con las clases reales, sin suponer (27). Para cada $p$ fijar una potencia de dos $V$ como en §6 y agrupar por $a\bmod V$. Para cada $b$ formar, con todas sus visitas a la fila, la medida sobre residuos impares
$$
 \nu_{p,b}(r)=\sum_{x\in X_p\cap X_b}
    \frac{\#\{a\in A:x\in X_a,\ a\equiv r\bmod V\}}{\max(1,D_A(x))},
$$
donde en esta fórmula $X_i$ es la clase en $[1,n]$. Ensayaría primero restringir $\nu$ a las dos mitades de $[1,n]$ y buscar una sola unidad $u_p$ por fila que deje masa de orden $n$ en ambas mitades al sumar en $p,b$ sobre
$$
                 \|u_p b^{-1} r^{-1}\|_V\le M_p^{.009},
$$
con $\|z\|_V$ la distancia al múltiplo de $V$ más próximo. Es una misma lista de a lo sumo $K$ grupos en ambas mitades y la unidad puede elegirse al final. Para (27), $u_p=-d p^{-1}$ da $u_p b^{-1}r^{-1}\equiv t\bmod V$ en (28). En elecciones libres habría que aprovechar (1) para particiones comunes a ambas mitades o descubrir una obstrucción adicional. La difusión para una asignación de pérdida fija por sí sola solo refutaría la extensión de este ensayo a todas las asignaciones.

El uso del índice real (3) procede también de [B-324 §1](../descuento_general/informe.md) y [B-336](../umbral_filas/alcance.md). En [B-339 §§6–7](../union_escalas/informe.md) se pagan muchas clases distintas en cada primo para garantizar ocupación tras trasladar. Aquí cada corto conserva su única clase y se limita el número de grupos largos que consulta. Los vértices (24) se definen en los enteros una vez forzado el centro de §2. No se presupone que una fila admita una codificación por rectas sobre un cuerpo finito, cuestión tratada en [B-333 §§2–6](../rectas_digitos/informe.md).

## 7. Procedencia, comprobaciones y relevo

Clave de B-342 en la copia de cabecera, lote 236 del 28 de diciembre de 2026 UTC, $\mathtt{c68a7622cf8671e8dd421b5ad3052eb9ccbfcafbdfd14455d988a9c9e4e8a3d7}$. Entre la reserva y la copia solo se añadió la asignación al catálogo. Los dos borradores recuperados tenían SHA-256 7591555980931424e2ba8c4d3fdf88f41c585b1660feac449a68eeb40938a481 y 3a87f74d5b82295f50787937f8c90640b30425e1f404e080d337cce3760878e1 en el orden informe, verificador. Se ha conservado la prueba original con las precisiones indicadas y se añadió (15a) al distinguir las dos formas de elegir una etiqueta.

Se leyeron las instrucciones de AGENTS.md, autoresearch.md y docs/research/agent-procedure.md, el estado, la ficha, las reservas y los relevos pertinentes. La consulta del diario, el registro de intentos y el resto del catálogo fue parcial. Se cotejaron las siete fuentes de la ficha y el antecedente adicional de los centros. Las premisas matemáticas que se utilizan se demuestran en este informe. No se consultaron servicios ni se hizo una búsqueda de prioridad bibliográfica.

| Fuente | SHA-256 |
|---|---|
| docs/research/bottleneck-brief.md | fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194 |
| research/packets/traslado_unico/informe.md | 9ed54811b250193e43644bc80b67e68157d5b1465267c735bd597ae8a30b9a37 |
| research/packets/union_escalas/informe.md | 6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7 |
| research/packets/vecinos_fijos/informe.md | 08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4 |
| research/packets/rectas_digitos/informe.md | f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067 |
| research/packets/umbral_filas/alcance.md | da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22 |
| research/packets/descuento_general/informe.md | f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349 |
| research/packets/colineales/informe.md | df62dd8303e42146f7e043a08d2769e4aa78e4d9eda9c8e0d1fa40339502ab95 |

En el cotejo de entrega la rama local main estaba en 526134c2afb120f5d70ed3f5d294d3ccd82a395e, versiones 143/15/300. Seguían iguales la ficha, la asignación, las tres instrucciones, las ocho fuentes y los tres verificadores de la ficha. Las nuevas decisiones de estado hasta B-341 no alteran la cota general ni las premisas de este paquete. Sin remoto configurado. No se auditó el resto de esa rama.

**Reproducción.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia, para cada ruta R de la forma research/packets/NOMBRE/verificar.py, se ejecutó en serie

~~~sh
python3 -B "$R"
python3 -B -O "$R"
python3 -B "$R" --self-test
python3 -B -O "$R" --self-test
~~~

Cada proceso se limitó a siete segundos de pared y CPU y 2 000 000 000 bytes de espacio de direcciones mediante subprocess.run y resource.setrlimit. Se compararon las salidas completas con y sin optimización. Las columnas finales contienen los primeros 16 dígitos hexadecimales del SHA-256 de la salida estándar.

| NOMBRE | SHA-256 del verificador | Ordinario | Adverso |
|---|---|---|---|
| filas_desiguales | 72c17537d2d20e592c0ef9b82315aa29836a2e9e55cb7606b60afe998ee04b78 | 741b59da1d7a0e44 | 7ccfef3df95917db |
| traslado_unico | ec91c65b1472872bf460a228ac4e1f034ecd46dc118bb41808966db6ef1e3c4e | e7f40e0aa14e0645 | ce08c8bdd0abddcc |
| union_escalas | 6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793 | 6ac669925184ec61 | ac050ef74f4cd77a |
| vecinos_fijos | f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213 | 3441b72c94807a1e | 1ab22e14e88b034a |
| colineales | 69f76d9a88b839f01f7e5aee629f4ab7205fad11550f9b2d24421ea9c4cc6e74 | 56d26ad677f1456f | d75d087f9a12ebdf |

Los veinte procesos dieron el resultado previsto, sin salida de error. CONTROL_OK con código 0 en ordinario y VIOLATION con código 10 en los adversos. Las salidas coincidieron byte por byte al usar la opción de optimización. El verificador propio tardó 0,366 y 0,506 s en las dos ejecuciones ordinarias y menos de 0,15 s en cada adversa. El máximo residente registrado para sus cuatro ejecuciones fue 15 908 KiB. El mayor tiempo individual de toda la serie fue 2,615 s.

**Qué se contrasta.** El [control propio](verificar.py) usa aritmética entera y racional de la biblioteca estándar.

* Se comprueban las holguras de exponentes, los cuatro perfiles de (1)–(4) con extremos distintos y la indexación efectiva por (3). Se examinan tres configuraciones de ternas y 63 subconjuntos, con pruebas solitarias, un cruce de rectas adyacentes, dos centros sobre una etiqueta y un factor común de dirección no trivial.
* En el primer pase por el borrador, el segundo ejemplo con $M=21042$ no cumplía la condición suficiente $3M^2<\min(A)^2\min(B)$. La identidad exacta de (9) da la cota $2M^2$ en (10) y sí se tiene $885531528<951546707$. Se controlan también la identidad de alturas, los productos y la no repetición tras el descarte. El adverso junta ternas olvidando sus índices. La respuesta exacta es
~~~text
VIOLATION: índices incompatibles (409, 421, 223) determinante 31710 producto 5709563
~~~
* El ejemplo señalado usa $n=2\,000\,000\,000$, 24 trayectorias, 144 sitios y 576 etiquetas asignadas de 1174 disponibles, con 20 descartes por interferencia. Se comprueba el resto de las etiquetas y el coste de la partición. En 245 elecciones puntuales de grupos y etiquetas se distingue en tres casos la decisión común de (15a) de una decisión por corta.
* Se contrastan 60 recuentos de criba y 5004 caminos de dos o tres pasos, de ellos 3516 con diferencia no nula en (25). Hay 270 repeticiones de extremo y vector de vuelta que verifican la unicidad del producto. Es un ensayo de (24)–(26) en el grafo de pares, sin exigir un primo $b$ que realice cada arista.
* Para (27)–(29), con $n=10^6$ y $V=128$, se comprueban por separado cinco numeradores impares. Se recuperan respectivamente $9,9,6,9,9$ aciertos de $40,40,40,40,41$ visitas, con cocientes $\pm1,\pm3$. La suma sobre todos los numeradores se verifica contando los intervalos enteros de $x$ para cada cociente. Los ejemplos ensanchan las franjas para probar las identidades finitas. No certifican los límites.

**Comprobaciones de entrega.** Desde la misma raíz y con PYTHONDONTWRITEBYTECODE=1 se ejecutó

~~~sh
git diff --check
git diff --no-index --check /dev/null research/packets/filas_desiguales/informe.md
git diff --no-index --check /dev/null research/packets/filas_desiguales/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/filas_desiguales --allow-no-receipt --strict-warnings
~~~

Git no dio diagnósticos de espacios. El primer cotejo devolvió cero y los dos de archivos nuevos devolvieron uno por la diferencia contra el archivo vacío. El control local dio «3008 archivos, 515 módulos, 310 lemas y objetivos, 200 investigaciones y 6 reservas. Control local OK.» La compuerta del paquete indicó PASS, cero errores y cero advertencias, sin recibo ni manifiesto de constantes. No se ejecutó Lean. Quedan la lectura matemática independiente y la decisión de integración. El contraste siguiente y la hipótesis que falta para un margen fijo constan en §6.1.
