# Un modelo algebraico con la brecha de rango en los exponentes críticos

Los fenómenos de [cubico](cubico.md) y [rango](rango.md) son realizables en un grupo abeliano finito, con clases afines, independencia exacta por parejas y redundancia sublineal. La construcción que sigue no utiliza clases de primos enteros. Las ternas sí se pueden repetir. Esta última diferencia y el hecho de que los factores cíclicos no tengan períodos coprimos son relevantes para una eventual prueba aritmética.

## 1. Perfil de clases

Sea $q$ un primo grande, $P=q^7$, $E=\mathbb F_P$, $V\subset E$ cualquier subespacio de dimensión cinco sobre $\mathbb F_q$ y $c\in E\setminus V$. Ponemos
$$
 K=|V|=q^5,\qquad G=E\times E\times V,\qquad n=|G|=P^2 K=q^{19}.
$$
Hay una etiqueta por cada $a\in E$, con clase
$$
 R_a=\{(X,Y,z)\in G:X+aY+(z+c)a^q=0\}.
$$
Cada clase es un trasladado de un subgrupo de índice $P=n^{7/19}$, y dos clases distintas tienen exactamente $K=n/P^2$ puntos comunes. En efecto para cada $z$ las dos ecuaciones determinan $X,Y$. En particular las variables de acierto son independientes por pares y los anuladores de los distintos subgrupos solo comparten el carácter trivial. Las frecuencias no constantes de la clase de $a$ están en su anulador de orden $P$ y tienen coeficiente de módulo $1/P$.

Sea $d$ el grado de todas las etiquetas. Para $Y,z$ fijos la aplicación $a\mapsto Ya+(z+c)a^q$ es lineal sobre $\mathbb F_q$. Su núcleo es trivial o tiene exactamente $q$ elementos porque $z+c\ne0$ y el polinomio tiene grado $q$. Por tanto
$$
 d\in\{0,1,q\},\qquad
 \mathbb E d=1,\quad \mathbb E d(d-1)=1-1/P=:s_0,\qquad
 \frac Wn=\frac{s_0}q.
$$
La última igualdad usa $d(d-1)=q(d-1)_+$. También queda sin cubrir exactamente la fracción $s_0/q$. El soporte de los encuentros es de tamaño $ns_0/(q(q-1))\asymp n^{17/19}$.

Los exponentes coinciden con los del método de determinante evaluados en $v=7/19=0.368421\ldots$. Aquí $(3v-1)/2=1/19$, $(3-3v)/2=18/19$ y $2-3v=17/19$. No se pretende reproducir las potencias logarítmicas de la abundancia de primos. Se puede además restringir la familia a cualquier $S\subseteq E$ de cardinal $sP$ con $s$ separado de cero, incluso $s$ pequeño fijo. La redundancia solo disminuye y las parejas conservan su independencia exacta. La concordancia cuadrática de los excesos se deduce con el mismo argumento de segundo momento que en el caso entero.

## 2. Un testigo del defecto cúbico

Escribimos $I_a=1_{R_a}$ y ponemos, aún con el grado de la familia **completa**,
$$
 G_a=I_a(d-1-s_0).
$$
Sobre $R_a$, parametrizada por $Y,z$, el valor de $G_a$ es
$$
 g(Y,z)=(q-1)1_{-Y/(z+c)\in H}-s_0,\qquad
 H=\{t^{q-1}:t\in E^*\}.
$$
En efecto la condición detecta un elemento no nulo del núcleo y $|H|=(P-1)/(q-1)$. Así la media de $g$ en $Y$ es cero para cada $z$ y $\|g\|_2^2\le q$ en medida de probabilidad.

Afirmamos que en $E\times V$,
$$
 \sup_\chi |\widehat g(\chi)|\le q/K.
$$
Si el carácter es trivial en $Y$ esto es inmediato. En otro caso, escribiendo su componente en $Y$ como $\psi(\beta Y)$ para un carácter aditivo no trivial $\psi$ de $E$ y $\beta\ne0$, se sustituye $Y=-(z+c)t$ con $t\in H$. La suma en $z$ se anula salvo cuando la restricción de $\psi(\beta t\,\cdot)$ a $V$ iguala un carácter fijado o su inverso según el convenio de signos. Hay $P/K$ elementos posibles $t$ en todo $E$, pues $t\mapsto\psi(\beta t\,\cdot)$ es una biyección hacia el dual de $E$ y la restricción al dual de $V$ es sobreyectiva. La cota es entonces $(q-1)(P/K)/P$.

## 3. Varianza sobre las frecuencias del grupo

Para $S$ como en §1 elegimos signos independientes y ponemos
$$
 f=\sum_{a\in S}\epsilon_a I_a,\qquad
 T=\sum_{a\in S}\epsilon_a G_a=f(d-1-s_0),\qquad
 v_\chi=\mathbb E_\epsilon|\widehat T(\chi)|^2.
$$
Con la transformada de Fourier normalizada por la medida uniforme de $G$, los coeficientes inversos de $v_\chi$ son
$$
 C_h=\sum_{a\in S}\mathbb E_x G_a(x)G_a(x+h).
$$
Tenemos $C_0\le q$. Para $h=(h_X,h_Y,h_z)\ne0$, solo intervienen etiquetas con
$$
 h_X+a h_Y+h_z a^q=0.
$$
Hay a lo sumo $q$ de ellas por el grado y porque el polinomio no es cero. Cuando interviene una, el término es $P^{-1}A(h_Y,h_z)$ donde $A$ es la autocorrelación normalizada de $g$ en $E\times V$. Por Cauchy, sumando primero los desplazamientos que corresponden a cada etiqueta,
$$
 \begin{split}
 \sum_{h\ne0}|C_h|^2
 &\le \frac{q|S|}{P^2}\sum_{y,z}|A(y,z)|^2 \\
 &\le \frac qP\,(PK)\sup_\chi|\widehat g(\chi)|^2\|g\|_2^2
 \le q^4/K=1/q.
 \end{split}
$$
La normalización $PK$ en la segunda línea viene de Parseval en el grupo de la fila. Otro Parseval en $G$ da
$$
 \sum_\chi |v_\chi-C_0/n|^2\le 1/(qn).
$$
Esta es la misma estimación clave de cubico §3, aun con hasta $q$ etiquetas comunes a dos posiciones en lugar de dos.

## 4. Brecha de aproximación

Pongamos $b=f1_{d=1}$ con $d$ completo. Tenemos $\mathbb E_\epsilon\|f-b\|_2^2\le s_0/(q-1)$ y $\|b\|_2^2=s+O(1/q)$. Repitiendo literalmente la selección de signos mediante Hoeffding y Jensen de cubico §4 se consigue a la vez
$$
 \|f-b\|_2^2\ll1/q,\qquad
 \sum_{\chi\in\Lambda}|\widehat T(\chi)|^2
 \ll q\frac mn\log\frac{en}m+q^{-1/2}
$$
para todo conjunto $\Lambda$ de $m\ge1$ caracteres. También $\|T+s_0 f\|_1\ll q^{-1/2}$ por Cauchy usando $\|(d-1)_+\|_2\le1$ y la diferencia entre $f$ y $b$.

Sea $M_b=(b(x+y))_{x,y\in G}$. Para cualquier matriz $B$ de dimensión $n$ y rango $m\ge1$ se obtiene, en normas normalizadas como en rango,
$$
 |\langle M_b,B\rangle_n|
 \ll q^{-1/2}\|B\|_{\max}+
 \left(q^{-1/4}+\sqrt{q\frac mn\log\frac{en}m}\right)\|B\|_{2,n}.
$$
Se aplica la proyección sobre el espacio de columnas de $B$ a la matriz de $T(x+y)$, cuyos valores singulares son $n|\widehat T(\chi)|$ por reflexión y Fourier. El resto se estima por la norma máxima de las entradas.

En consecuencia la matriz trivaluada $M_b$ tiene una aproximación entera de rango $\le P^2=n^{14/19}$ y error cuadrático medio $O(n^{-1/19})$, a saber la de $f$. Sin embargo **toda** aproximación de entradas uniformemente acotadas con correlación de módulo separada de cero necesita rango
$$
 \gg n^{18/19}/\log n.
$$
La diferencia de exponentes es por tanto realizable. La sola teoría de aproximación de matrices no basta para descartar el fenómeno de rango de la nota anterior.

## 5. Qué no se ha modelado

Para tres etiquetas $a,b,a+t(b-a)$ con $a\ne b$ y $t\in\mathbb F_q\setminus\{0,1\}$ las intersecciones de las tres clases coinciden con la de las dos primeras, de cardinal $K$. Así falla la unicidad de la intersección triple del problema entero. El conjunto de frecuencias es una unión de subespacios aditivos que tienen solo el cero en común por parejas. No tiene la propiedad de provenir de períodos enteros coprimos. También la matriz de suma se indexa por un grupo no cíclico. Una eventual demostración de rigidez necesita distinguir de algún modo estas estructuras si usa la combinación de casi booleanidad, espectro escaso y concentración cuadrática.

## 6. Incluso en el ciclo ordinario, a coste polilogarítmico

Fijemos una identificación lineal de $G$ con $\mathbb F_q^{19}$. Denotemos por $\varphi$ la biyección desde los enteros $0\le i<n$ dada por sus 19 dígitos en base $q$ y escribamos $b_*(i)=b(\varphi(i))$, $f_*(i)=f(\varphi(i))$. Usamos ahora las matrices cíclicas ordinarias $B_*(i,j)=b_*((i+j)\bmod n)$ y $F_*$ análoga para $f_*$. Para cada $\delta>0$ fijo y $q$ grande se cumplen simultáneamente estas afirmaciones.

* $B_*$ admite aproximación en norma cuadrática normalizada $o(1)$ por una matriz cíclica de rango $\le n^{14/19+\delta}$.
* Toda matriz, cíclica o no, de entradas acotadas por uno y rango $\le n^{18/19-\delta}$ tiene correlación $o(1)$ con $B_*$.

Para la primera, cada carácter digital $i\mapsto e(\sum_j a_j i_j/q)$ tiene suma absoluta de coeficientes de Fourier ordinarios $O((\log n)^{19})$. En efecto es producto de 19 factores y la norma uno de Fourier es submultiplicativa. El factor del dígito $j$ con numeración desde cero tiene período $q^{j+1}$. Al calcular sus coeficientes, la suma sobre el dígito anula todo índice $k$ salvo $k\equiv a_j\pmod q$. En esos índices queda
$$
 q^{-j}\sum_{y=0}^{q^j-1} e(-ky/q^{j+1}),
$$
cuya suma absoluta sobre índices espaciados por $q$ es $O(1+\log n)$ por la cota geométrica. Ahora $f$ tiene norma uno de Fourier en el grupo original $\le P$, sumando cada clase por separado. Resulta $\|\widehat f_*\|_1\ll P(\log n)^{19}$. La cola en norma dos al retener los $m$ coeficientes mayores es $\le\|\widehat f_*\|_1/\sqrt m$. Se aplica con $m=\lfloor P^2 n^\delta\rfloor$ o el total de frecuencias si es menor, y se usa $\|b_*-f_*\|_2=o(1)$.

Para la segunda, cada vector de llevadas $c'\in\{0,1\}^{18}$ corresponde a una máscara $W_{c'}(i,j)$, y en su soporte
$$
 \varphi((i+j)\bmod n)=\varphi(i)+\varphi(j)+(0,c').
$$
La llevada al dígito $r$ es el indicador de $(i\bmod q^r)+(j\bmod q^r)\ge q^r$. Este indicador y su complemento son funciones de intervalo sobre el ciclo de tamaño $2q^r$, evaluadas en esa suma. Su norma uno de Fourier es $O(1+\log n)$ por suma geométrica. Por lo tanto cada $W_{c'}$ es suma de matrices de rango uno $u(i)v(j)$ con $|u(i)|=|v(j)|=1$ y suma de módulos de los coeficientes $O((\log n)^{18})$. Al multiplicar entrada por entrada una matriz de prueba por uno de estos factores, se conservan el rango y ambas normas de §4. La matriz de $b(\varphi(i)+\varphi(j)+(0,c'))$ difiere de $M_b$ solo por permutación de filas y columnas. Sumamos la estimación de §4 en todos los términos. Para rango $\le n^{18/19-\delta}$ el ahorro de potencia absorbe los logaritmos. Esto prueba la afirmación para la matriz cíclica ordinaria. También vale en una esquina de tamaño comparable a $n$ extendiendo la prueba por cero.

En particular, tomando todas las etiquetas, $b_*^2$ tiene media $1-O(1/q)$. El polinomio trigonométrico truncado de pocas frecuencias se puede tomar real conservando pares conjugados, a coste de un factor dos en el número de frecuencias. Se aproxima en norma dos a esa función trivaluada en el **ciclo ordinario**, pero ningún polinomio uniformemente acotado de $\le n^{18/19-\delta}$ frecuencias cíclicas puede tener correlación separada de cero con ella. El ejemplo deja abierta la importancia de la estructura fina de las frecuencias racionales $k/p$ de primos distintos. La codificación por dígitos no las reproduce.
