# B-273 · Un obstáculo para las proyecciones sobre primos y dos formas de evitarlo

Orquestador, 27 de diciembre de 2026 UTC. Lote 133. Base de reserva `f4e3f3a5aed2d6baba02c2e263c05fa11ccc1c0b`, copia `309bc4e85b492e3c53d2b7d4e9631b44fc3cc8eb`, versiones 92/13/173. Demostración de autor pendiente de revisión.

**Qué se investiga.** En [B-270, (17)–(18)](../multiplicador_primos/informe.md) bastaba controlar la suma de módulos de una convolución aplicada a una señal de norma dos unitaria y soporte muy pequeño en $[1,n]$. Ensayé primero con señales **no negativas**. La falsación fue buscar una señal de ese tipo donde una proyección sobre denominadores primos tuviera una salida demasiado grande. Una proyección ortogonal abstracta no bastaba para esta prueba.

**Resultados.** Para los núcleos triangulares de B-270, el máximo sobre esas señales, con media de cuadrados uno y soporte de proporción arbitrariamente pequeña, es al menos $1/(4\sqrt2)-o(1)>0{,}1767$. Vale para **cualquier** selección de primos de masa recíproca separada de cero en la franja. Esto supera el umbral que podía servir en (17), incluso al optimizar las dos masas de las bandas. La demostración realiza **cualquier patrón de esquinas de un cubo** en primos cercanos y enteros compuestos. El orden es esencial. Se fija la selección antes de construir la señal.

Para el #688 basta un máximo menor que $0{,}148$ en un conjunto de señales más restringido. Basta incluso que para cada una de ellas se encuentre **alguna mitad de los primos**, elegida al final, donde se cumpla la cota. Las señales pueden exigirse positivas o nulas, con el espectro de su cuadrado uniforme con error $n^{-0{,}264}$. Probaré que ambas restricciones evitan por separado los ejemplos de esta nota en la escala que se indica en §6. Queda abierta la cota superior con esas restricciones.

El origen de la idea fue una discusión en paralelo con el agente de Codex de B-272. Él propuso usar primos próximos, linealizar los recíprocos y ensayar el polinomio de Rudin y Shapiro. Ambos propusimos independientemente cubos de primos por promedio y criba. La eliminación de cualquier subconjunto de las esquinas por una criba con Cauchy–Schwarz, su aplicación al máximo positivo y el criterio de las mitades se desarrollan aquí sin suponer los resultados de B-272.

## 1. Notación y el orden de elección

Sean $1/e<u<d<1/2$, $\mathcal P=\mathbb P\cap(n^u,n^d]$, $s_L=\sum_{p\in L}1/p$, $s=s_{\mathcal P}$. En esta nota $s\to s_0=\log(d/u)$, $0<s_0<\log(e/2)$. Fijo $2d<\alpha<1$ y $N=\lfloor n^\alpha\rfloor$. Para **cada** subconjunto $A\subseteq\mathcal P$ uso
$$
 K_A(j)=\frac{(N-|j|)_+}{N^2}\sum_{p\in A}(p1_{p\mid j}-1),\qquad
 T_A g(x)=\sum_{j\in\mathbb Z} K_A(j)g(x-j).                            \tag{1}
$$
En $I=[1,n]\cap\mathbb Z$ escribo $E=n^{-1}\sum_{x\in I}$ y $\|g\|_2^2=E|g|^2$. Las señales de $I$ se prolongan por cero, salvo indicación de periodicidad. Pongo $J=I\cap[N,n+1-N]$. Hago la siguiente definición para $0<h<1$.
$$
 \begin{split}
 \mathcal G_n(h)&=\{g\ge0:\|g\|_2=1,\ \operatorname{supp}g\subseteq J,\
                              |\operatorname{supp}g|\le hn\},\\
 \Delta(g)&=\sup_{\theta\in\mathbb T}
       |E(g^2-1)e(\theta x)|,\qquad e(t)=\exp(2\pi i t),\\
 \mathcal G_n(h,\delta)&=\{g\in\mathcal G_n(h):\Delta(g)\le n^{-\delta}\},\\
 \mathcal A_n&=\{A\subseteq\mathcal P:|s_A-s/2|\le n^{-u}\}.
 \end{split}
$$
$\mathcal A_n$ no es vacío. Se pueden agregar primos en cualquier orden hasta alcanzar $s/2$. Sea $L_A(g)=E|T_A g|$. Por la simetría real del núcleo, el máximo de $L_A$ sobre $\mathcal G_n(h)$ toma la forma dual de B-270 (18) con la restricción de signo y el cambio de $g$ a $g/\sqrt n$ allí.

**Proposición 1.** Para todo $h>0$ fijo y $0<\zeta<s_0$ fijo, con $h<1$,
$$
  \liminf_n\ \inf_{\substack{A\subseteq\mathcal P\\s_A\ge\zeta}}
                     \sup_{g\in\mathcal G_n(h)} L_A(g)
                            \ \ge\ \frac{1}{4\sqrt2}.                   \tag{2}
$$
Si se omite la condición de signo, para señales complejas vale $1/(2\sqrt2)$. La estimación vale también con $T_A$ sustituido por $T_A^2$ y $J$ reducido en otros $N$ sitios por lado. La prueba ocupa §§3–5.

**Proposición 2.** Fijemos además $1/e<b_0<b_1<u$ y
$$
          0<\delta<\min(1-2b_1,\,1-\alpha)
$$
por el momento si se quiere conservar el soporte en $J$. En §2 se retira la condición $\delta<1-\alpha$ permitiendo soporte en **todo $I$**. Para distinguir los dos casos escribo $\mathcal G_n^I(h,\delta)$ para las mismas condiciones sustituyendo $J$ por $I$. Para este último conjunto basta $0<\delta<1-2b_1$. Si hubiera una sucesión de elecciones con exceso $o(n)$ en los primos de $(n^{b_0},n^{b_1}]\cup(n^u,n^d]$, en esa sucesión se tendría para todo $h\in(0,1)$ fijo
$$
   \sup_{g\in\mathcal G_n^I(h,\delta)}
        \ \min_{A\in\mathcal A_n} L_A(g)\ \ge\ s_0/2-o(1).             \tag{3}
$$
En (3) se puede tomar $L_A(g)=E1_J |T_A g|$ sin cambiar la conclusión. El test en (2) es de sentido contrario en sus cuantificadores y no impone $\Delta$. Vacíos en (3) se entienden con supremo cero. La variante con soporte en $J$ vale en el rango reducido de $\delta$ anterior.

En particular una cota superior eventual $0{,}148$ en (3) con
$$
  (b_0,b_1,u,d,\alpha,\delta)
       =(0{,}36790,\,0{,}36795,\,0{,}368,\,0{,}498,\,0{,}999,\,0{,}264)
                                                                         \tag{4}
$$
y algún $h$ fijo bastaría para mejorar $1/e$. En efecto $2d<\alpha$ y $1-2b_1=0{,}2641$. Se usa el soporte $I$. Usando $\log t\ge 2(t-1)/(t+1)$ para $t\ge1$ se ve que $\log(498/368)/2\ge130/866>0{,}148$. La desigualdad $1/e<0{,}36790$ se sigue de sumar la serie de $e$ hasta el término de índice ocho. El exceso es monótono al agregar clases. La inexistencia de esa sucesión daría $\epsilon>0$ tal que el exceso es $\ge\epsilon n$ para todas las elecciones y todo $n$ grande en esas dos franjas. Para un corte fijo $t<1/e$ suficientemente próximo a $1/e$, las incidencias totales son $(-\log t+o(1))n<(1+\epsilon)n$ por Mertens y $\pi(n)=o(n)$. Ambas franjas están disponibles. La unión no podría cubrir el intervalo. Por monotonía $\limsup\varepsilon_n\le t<1/e$.

## 2. Cómo extraer una sola señal de las clases para todas las mitades

### 2.1. La señal positiva y el control del cuadrado

Pongo $B=\mathbb P\cap(n^{b_0},n^{b_1}]$, $\mathcal R=B\cup\mathcal P$. Cada $p$ tiene una clase $a_p$ e indicador $X_p$. Escribo $D_L=\sum_{p\in L}X_p$, $H=\{D_{\mathcal R}\ge2\}$, $w=E(D_{\mathcal R}-1)_+$. Supongo $w=o(1)$. Entonces $|H|\le wn$ y $E1_H D_{\mathcal R}\le2w$. Defino
$$
          V=D_B(D_B-1),\qquad G=\sqrt{V/(EV)}.                         \tag{5}
$$
Dos primos distintos se cruzan en una clase de su producto por el teorema chino de los restos, por lo que $EV=s_B^2+O(n^{-b_0}+n^{2b_1-1})$. El límite es positivo. Así $G$ está bien definida para $n$ grande, es no negativa, solo vive en $H$ y tiene norma dos uno.

El argumento de frecuencias de [B-266, §3](../operador_filas/informe.md) da aquí
$$
        \sup_{\theta\in\mathbb T}|E(V-EV)e(\theta x)|
                 \ll n^{-b_0}+n^{2b_1-1}\log n.                        \tag{6}
$$
Doy los detalles porque el exponente del error se usará sin imponer velocidad de convergencia a $w$. Al desarrollar cada $X_pX_q$, los coeficientes en los $pq$ numeradores tienen módulo $1/(pq)$. Para denominador reducido $p$ cada coeficiente agrupado tiene módulo $\le2s_B/p$. Para denominador reducido $pq$ tiene módulo $\le2/(pq)$. En una escala $L\le r<2L$ de denominadores reducidos las fracciones distintas están separadas por $1/(4L^2)$ en el círculo. Trasladar por $\theta$ no cambia esto. La primera cuesta $O(1/L)$ y la $j$-ésima siguiente, ordenando por distancia a cero, $O(L/(jn))$, por la suma geométrica en $I$. Sumar y después recorrer las escalas diádicas de $n^{b_0}$ a $n^{2b_1}$ da (6) con la contribución constante retirada. Sustituir ese término constante por $EV$ cuesta $O(n^{2b_1-1})$. En particular $\Delta(G)\le n^{-\delta}$ eventualmente siempre que $\delta<1-2b_1$, pues $b_0>1/3$. Para restringir $G$ a $J$ basta notar que $E1_{I\setminus J} G^2=O(N/n+n^{2b_1-1})$ por la cuenta de parejas en los dos extremos. La renormalización de la señal restringida mantiene $\Delta\le n^{-\delta}$ si además $\delta<1-\alpha$.

### 2.2. Una entrada acotada produce la misma salida grande en el soporte

Para cualquier familia real $|\lambda_p|\le1$ en $\mathcal R$, escribo $D_\lambda=\sum\lambda_pX_p$, $s_\lambda=\sum\lambda_p/p$. Sobre todo $I$ y también sobre cada subintervalo $J'$,
$$
  E1_{J'\cap H}|D_\lambda|^2
     =\frac{|J'|}{n}s_\lambda^2 + O(w+n^{-b_0}+n^{2d-1}).              \tag{7}
$$
La diagonal cuesta $\le2w$, lo que falta al completar el cuadrado es $O(n^{-b_0})$ y los términos cruzados se cuentan con un redondeo por pareja. Por homogeneidad también vale para familias uniformemente acotadas con constantes ajustadas. En $H$ se tiene $|D_B-\sqrt V|\le1$. Por (5) y (7),
$$
       \|G-1_H D_A/s_A\|_2=o(1)
                          \qquad(A\in\mathcal A_n) .                    \tag{8}
$$
Para ello se toma la diferencia de los coeficientes de $D_B/s_B$ y $D_A/s_A$, de masa cero, y se usa $EV=s_B^2+o(1)$. La estimación es uniforme y se conserva tras el recorte de $G$ al interior. También vale con $A$ sustituido por $C=\mathcal P\setminus A$.

El símbolo de (1) es
$$
 m_A(\xi)=\sum_{p\in A}\sum_{a=1}^{p-1} F_N(\xi-a/p),\qquad
 F_N(\xi)=N^{-2}\left|\sum_{j=0}^{N-1}e(j\xi)\right|^2 .
$$
En la recta, $T_A$ es autoadjunto real y por Parseval su norma de exponente dos es $\le1+O(n^{4d}/N^2)$. En cada centro no nulo $a/p$ para $p\in\mathcal P$ se tiene
$$
 m_A(a/p)=1_{p\in A}+O(n^{4d}/N^2).                                   \tag{9}
$$
En efecto los centros están separados por $n^{-2d}$. Aparte del primero a distancia mínima, el término en posición $j$ cuesta $O(n^{4d}/(Nj)^2)$, por la suma geométrica. Este razonamiento también muestra que si un punto está a distancia $\gg n^{-2d}$ de todos los centros, el símbolo allí es $O(n^{4d}/N^2)$.

Fijo $A\in\mathcal A_n$, pongo $a=\min(1,s_C/s_A)$ y tomo
$$
 D_\lambda=aD_A-a(s_A/s_C)D_C,\qquad
                       f=1_{I\setminus H}D_\lambda .
$$
Cumple $|f|\le1$ y $s_\lambda=0$. En el interior $J$,
$$
      \big\|1_J(T_A f-a(D_A-s_A))\big\|_2=o(1).                         \tag{10}
$$
En efecto (7) y Parseval permiten reponer $1_H D_\lambda$ con coste $o(1)$ en norma dos. Al calcular en $J$ ya se puede usar toda la función periódica de cada primo sobre la recta. Los indicadores centrados $X_p-1/p$ solo tienen frecuencias $j/p$ no nulas, cada una con coeficiente de módulo $1/p$. La suma de los módulos al cuadrado de todos los coeficientes con error de (9) es $O(s(n^{4d}/N^2)^2)$. La media del cuadrado en $I$ cuesta a lo sumo un factor $n^{2d}/n+4\pi$ por separación. Para esta última desigualdad se aplica dualidad y se promedia el cuadrado de un polinomio de grado $\le n$ en arcos disjuntos de longitud $n^{-2d}$, agregando la integral de la derivada del cuadrado del módulo, acotada por $4\pi n$ veces la energía por Parseval, como en [B-270, §3](../multiplicador_primos/informe.md).

Se tiene $E G\le\sqrt w$. Usando (8), (10) y la masa despreciable de $G^2$ en los bordes,
$$
                     E G\,T_A f=a s_A+o(1)=s_0/2+o(1).
$$
También aquí se usa que $\|T_A f\|_2=O(1)$. Por simetría esto implica $E|T_A G|\ge s_0/2-o(1)$. Excluir los bordes de la salida cuesta $O(\sqrt{N/n})$ por Cauchy y la cota de norma dos. Las estimaciones son uniformes en todas las mitades y usan siempre el mismo $G$. Queda probada (3). En particular para cada $n$ se puede elegir la mitad **tras** examinar $G$. Se puede hacer la prueba con $T_A^2$ reemplazando el interior por el recortado en $2N$ sitios por lado, usando el cuadrado de (9).

## 3. Cubos arbitrarios en un conjunto denso de primos

El siguiente resultado no presupone una conjetura de tuplas de primos. Todas las dimensiones y exponentes se fijan **antes** de hacer crecer el tamaño. Los umbrales de tamaño pueden depender de ellos.

**Lema de las esquinas.** Fijemos $k\ge1$, $0<\tau<1$, $c_*>0$ y un subconjunto $S\subseteq\{0,1\}^k$. Si $Q$ es suficientemente grande y $P$ contiene al menos $c_*Q/\log Q$ primos de $[Q,2Q]$, existen enteros $q,h_1,\ldots,h_k$, con $|h_i|\le Q^\tau$, tales que, para cada $\omega\in\{0,1\}^k$,
$$
  q_\omega=q+\sum_i \omega_i h_i\in[Q,2Q],
  \qquad
  \begin{cases}
     q_\omega\in P\text{ y primo} &\omega\in S,\\
     q_\omega\text{ compuesto} &\omega\notin S.
  \end{cases}                                                         \tag{11}
$$
Además
$$
          \sum_i l_i h_i\ne0 \quad
       (l\in\mathbb Z^k,\ 0<\|l\|_\infty\le Q^{\tau/(3k)}).             \tag{12}
$$
La prueba utiliza el promedio de cubos por Cauchy–Schwarz y la idea de una mayorante casi independiente en formas lineales de la criba relativa. Detallo el argumento. En particular, una cota inferior para cubos **completos** sin el paso de retirar esquinas no probaría (11).

### 3.1. Una criba suficientemente corta

Escribo $w_0=\sqrt{\log Q}$, $W=\prod_{p\le w_0}p$, $D=\log\log Q$, $z=\exp((\log Q)/D^2)$, $M=\lfloor Q^\tau/W\rfloor$. Entonces $W=Q^{o(1)}$, incluso por el producto de todos los enteros hasta $w_0$. Conservo solo los primos de $P$ en $[Q+2kQ^\tau,2Q-2kQ^\tau]$, perdiendo $O_k(Q^\tau+1)$. Hay una clase $b\bmod W$ coprima con $W$ con $\gg_{c_*} Q/(\varphi(W)\log Q)$ de esos primos. Sea $P'$ el conjunto retenido en esa clase y
$$
     U=\prod_{w_0<p\le z}(1-1/p),\qquad
     \nu(t)=U^{-1}1_{\{p\nmid t\ \forall w_0<p\le z\}},\qquad
     f(t)=U^{-1}1_{P'}(t).
$$
Se tiene $0\le f\le\nu$, $U\asymp\log w_0/\log z$, y $W/\varphi(W)\asymp\log w_0$. Para estas comparaciones basta tomar logaritmos, usar $\log(1-1/p)=-1/p+O(1/p^2)$ y la estimación de Mertens para la suma de recíprocos de primos.

Sea $j$ uniforme en el intervalo entero dado por $Q\le b+Wj\le 2Q-k Q^\tau$. Todas las variables $x_i^a$, con $1\le i\le k$ y $a\in\{0,1,2\}$, son independientes entre sí y de $j$, uniformes en $[1,M]\cap\mathbb Z$. Defino
$$
                  L_a=b+W(j+\textstyle\sum_i x_i^{a_i})
                       \qquad(a\in\{0,1,2\}^k).
$$
Todas las formas toman valores en $[Q,2Q]$. Para cada elección de las $x_i^a$ la variable $j$ recorre todos los candidatos de $P'$ exactamente una vez cada uno en $L_a$. De aquí
$$
              \mathbb E f(L_a)\gg_{c_*} D^{-2}.                        \tag{13}
$$

Para **cualquier** subconjunto $\mathcal F$ de esas $3^k$ formas se cumple
$$
           \mathbb E\prod_{a\in\mathcal F}\nu(L_a)
                            =1+O_k(1/w_0).                              \tag{14}
$$
En efecto, sea $m=|\mathcal F|>0$. Para $p>w_0$ y variables uniformes módulo $p$, la probabilidad $\beta_p$ de que $p$ divida alguna de las formas verifica
$$
             m/p-\binom m2/p^2\le\beta_p\le m/p.
$$
El coeficiente de $j$ es $W$, invertible, y para dos formas diferentes existe una coordenada usada en una de ellas y omitida en la otra. Así cada pareja se anula con probabilidad $1/p^2$. Para un producto $r$ de primos distintos de la criba, la probabilidad de que cada uno divida alguna forma es $\prod_{p\mid r}\beta_p+O_k(r/M)$ en la caja de enteros. Se usa el teorema chino y que la distancia total de la ley de cada variable módulo $r$ a la uniforme es $O(r/M)$.

Trunco inclusión y exclusión por arriba y por abajo con dos índices consecutivos $J_0,J_0+1$ del orden de $C_kD$, con $C_k$ suficientemente grande. Es la desigualdad de Bonferroni, que se obtiene evaluando las sumas parciales de $(1-1)^t$ en el número $t$ de sucesos que ocurren. Los errores de caja suman $O_k(z^{2(J_0+1)}/M)=Q^{-\tau+o(1)}$, pues cada producto se cuenta una vez. La diferencia entre los dos truncamientos con pesos $\beta_p$ es a lo sumo
$$
   \frac{(\sum_{w_0<p\le z}\beta_p)^{J_0+1}}{(J_0+1)!}
       \le \left(\frac{O_k(D)}{J_0+1}\right)^{J_0+1}
       \le (\log Q)^{-m-3}
$$
eligiendo $C_k$ para todos los $m\le3^k$. Por tanto la probabilidad buscada, antes de dividir por $U^m$, es $\prod_p(1-\beta_p)$ más los dos errores indicados, con producto sobre los primos de la criba. Tras dividir se obtiene (14) porque $U^{-m}\ll_k(\log Q)^m$ y $(1-\beta_p)/(1-1/p)^m=1+O_k(p^{-2})$. La suma de $p^{-2}$ para $p>w_0$ es $O(1/w_0)$. El producto vacío también cumple (14).

### 3.2. Retirada de esquinas

Para cualquier esquina $a_0\in\{0,1\}^k$ y cualquier conjunto $\mathcal E$ de las demás, afirmo que
$$
 \left|\mathbb E(\nu(L_{a_0})-1)
                        \prod_{a\in\mathcal E} f(L_a)\right|
                    \ll_k w_0^{-1/2^k}.                                \tag{15}
$$
Intercambiando las dos variables correspondientes en cada dirección se puede tomar $a_0=0$. El procedimiento siguiente solo usa (14).

En el paso $i$ se va a duplicar la variable $x_i^0$, llamando $x_i^2$ a la copia. Los factores de esquinas distintas de la distinguida que usan $x_i^1$ forman un producto no negativo $A$ independiente de $x_i^0$. Se separan del resto $B$ y se aplica
$$
    |\mathbb E A B|^2
       \le (\mathbb E A)\,
            \mathbb E_{\rm resto} A\,|\mathbb E_{x_i^0}B|^2
       \le O_k(1)\,
            \mathbb E_{\rm resto} A_\nu\,|\mathbb E_{x_i^0}B|^2 .
$$
Aquí $A_\nu$ reemplaza por $\nu$ los factores $f$ que haya en $A$. El acotamiento de su media es (14). El cuadrado de la derecha se abre con las dos variables independientes. Los factores de $A_\nu$ aparecen solo una vez, los otros con cada una de las dos copias. Los índices de todos los factores siguen siendo distintos. Un índice con $1$ en la dirección recién tratada aparece sin duplicar, los demás con $0$ y $2$. El producto que viene de la esquina distinguida solo usa $0$ y $2$ en las direcciones tratadas y aún usa $0$ en las otras.

Tras $k$ pasos todo factor $f$ ha sido reemplazado por $\nu$ al menos una vez en su historial, porque su índice original tenía algún $1$. El producto de los $2^k$ factores distinguidos es $\prod_{a\in\{0,2\}^k}(\nu(L_a)-1)$. Al expandirlo, cada media resultante es $1+O_k(1/w_0)$ por (14) y las unidades se cancelan. Esto prueba (15) al tomar raíces. La presencia de variables comunes como $j$ no requiere promediarlas en ningún paso interno.

Para el cubo completo se tiene
$$
  \mathbb E\prod_{a\in\{0,1\}^k}f(L_a)
        \ge (\mathbb E f(L_0))^{2^k}\gg_{k,c_*} D^{-2\cdot2^k}.         \tag{16}
$$
Para verlo se fija $j$, se abren las dos elecciones en la última coordenada como el cuadrado de una media condicionada y se usa Jensen. El resultado es el cuadrado de la media, incluyendo la variable de la última coordenada, del producto de un cubo de dimensión $k-1$. Se aplica inducción condicionando esa variable y se usa Jensen de nuevo, también al promediar en $j$. El caso de dimensión uno para $j$ fijo es una igualdad.

Retiro una esquina de un producto de $f$ acotándola primero por $\nu$ y usando (15) para sustituir esa $\nu$ por uno. Se pierde como máximo $O_k(w_0^{-1/2^k})$ en la cota inferior. El número de pasos es fijo y esta pérdida es $o_k(D^{-2\cdot2^k})$. De (16) se obtiene que la probabilidad de que todas las esquinas de $S$ pertenezcan a $P'$ es
$$
                  \gg_{k,c_*} U^{|S|}D^{-2\cdot2^k}.                    \tag{17}
$$
Una esquina adicional prima, pertenezca o no a $P'$, obliga a que pasen la criba $|S|+1$ formas. Su probabilidad junto con las condiciones anteriores es $O_k(U^{|S|+1})$ por (14). Como $U D^{2\cdot2^k}\to0$, se excluyen a la vez todas las adicionales.

Se toma $q=L_0$, $h_i=W(x_i^1-x_i^0)$. Cada relación no trivial de (12) tiene probabilidad a lo sumo $1/M$ condicionando todas las variables menos una con coeficiente no nulo. La unión cuesta $O_k(Q^{\tau/3}/M)=Q^{-2\tau/3+o(1)}$, menor que (17). Sobrevive al menos una elección. Con esto queda probado el lema.

## 4. Transferir el patrón a las frecuencias del problema

Fijo $k,S$ y una selección $A$ con $s_A\ge\zeta$ en §1. Algún intervalo diádico $[Q,2Q]$, $n^u/2\le Q\le n^d$, contiene $\gg_{\zeta,u,d} Q/\log Q$ primos de $A$. Hay $O(\log n)$ intervalos y en al menos uno la masa recíproca es $\gg1/\log n$. Elijo $\tau>0$ con $u(3-2\tau)>1$, posible porque $3u>1$, y aplico (11) a $P=A$ en ese intervalo.

Para $\omega\in\{0,1\}^k$ pongo
$$
     \theta_\omega=\frac1q-\frac{\sum_i\omega_i h_i}{q^2}.
$$
Se tiene
$$
    \left|\theta_\omega-\frac1{q_\omega}\right|
         =\frac{(\sum_i\omega_i h_i)^2}{q^2 q_\omega}
         \ll_k Q^{2\tau-3}=o(1/n).                                    \tag{18}
$$
En los vértices de $S$ el centro $1/q_\omega$ pertenece al símbolo $m_A$. En los restantes, $q_\omega>1$ es compuesto, luego la fracción reducida $1/q_\omega$ está a distancia al menos $1/(2n^{2d})$ de cada centro, por diferencia de fracciones y $q_\omega\le2n^d$. Usando (9), (18) y $F_N(t)=1+o(1)$ para $Nt=o(1)$,
$$
            m_A(\theta_\omega)=1_S(\omega)+o(1).                         \tag{19}
$$
Lo mismo vale con $m_A^2$. No se requiere aproximación por fracciones de denominador compuesto en el propio símbolo.

Para $x$ uniforme de $I$ las variables
$$
        z_0=e(x/q),\qquad z_i=e(-h_i x/q^2),\quad 1\le i\le k
$$
convergen conjuntamente en ley a la medida de Haar producto en $k+1$ círculos. En efecto para cualquier monomio fijo no constante de exponentes enteros $l_0,l_1,\ldots,l_k$, la frecuencia es $(l_0q-\sum_i l_i h_i)/q^2$. Si $l_0\ne0$, su numerador no se anula eventualmente porque $Q^\tau=o(Q)$. Si $l_0=0$ lo impide (12). El numerador es de módulo $<q^2/2$ para $n$ suficientemente grande. La media del monomio es $O(q^2/n)=o(1)$. Por aproximación trigonométrica vale la afirmación para funciones continuas y también para funciones acotadas con discontinuidades en un conjunto nulo. La uniformidad para cada $k$ fijo se deduce de las mismas cotas, que no dependen de la selección de primos. Excluir $O(N)$ sitios de borde no altera el límite.

Para un polinomio con monomios $z_0 z^\omega$ y coeficientes fijos, al aplicar $T_A$ en $J$ se obtiene el polinomio que solo conserva las esquinas de $S$, con error uniforme $o(1)$ por (19). Para $T_A^2$ se corta el borde en $2N$ en vez de $N$. El truncamiento de la entrada a $I$ carece allí de efecto, pues el cálculo de las ondas no consulta sitios exteriores.

## 5. Por qué el máximo en señales positivas excede el umbral

Tomo las dos sucesiones de polinomios
$$
 R_0=V_0=1,\quad R_i=R_{i-1}+z_iV_{i-1},\quad
                    V_i=R_{i-1}-z_i V_{i-1}
$$
de Rudin y Shapiro en variables separadas. Sus coeficientes sobre el cubo son signos. En el toro $|R_k|^2+|V_k|^2=2^{k+1}$ por el paralelogramo. En (11) escojo $S$ igual al conjunto de coeficientes positivos de $R_k$. Defino
$$
     f(x)=2^{-(k+1)/2}z_0 R_k(z),\qquad
     Y(x)=2^{-k/2} z_0\prod_{i=1}^k(1+z_i).
$$
Como $|f|\le1$ y la parte positiva de los coeficientes de $R_k$ es la semisuma de $R_k$ y el producto completo, en $J$ se tiene
$$
                  T_A f=f/2+Y/(2\sqrt2)+o(1).                           \tag{20}
$$
Es una igualdad compleja con error uniforme para cada $k$ fijo.

Pongo $Z=\operatorname{Re}Y$ y $\lambda=2\sqrt2/\pi<1$. Por §4 y las integrales en un círculo,
$$
 E|Y|^2=1+o(1),\qquad E|Y|=\lambda^k+o(1),\qquad
                       E(Z_+)^2=1/4+o(1).                               \tag{21}
$$
Aquí $\int|1+z|=4/\pi$ y $\int |1+z|^2=2$. La portadora $z_0$ da fase uniforme independiente del módulo, de modo que el cuadrado de la parte real positiva tiene la cuarta parte de la masa cuadrática. Para hacer la señal no negativa pongo
$$
        H_+=J\cap\{Z\ge1\},\qquad
                  g=\frac{Z1_{H_+}}{\|Z1_{H_+}\|_2}.
$$
Se tiene $|H_+|/n\le\lambda^k+o(1)$ y $\|Z1_{H_+}\|_2^2\ge1/4-\lambda^k-o(1)$ porque para $0\le Z<1$ el cuadrado es a lo sumo $|Y|$. En particular $g\in\mathcal G_n(h)$ para $k$ suficientemente grande en función de $h$ y luego $n$ grande en función de $k,h$. Por simetría y (20),
$$
 \begin{split}
 L_A(g)&\ge E(T_A g)\operatorname{Re}f=E g\,\operatorname{Re}(T_A f)\\
       &\ge\frac{\sqrt{1/4-\lambda^k-o(1)}}{2\sqrt2}
                                 -\tfrac12\sqrt{\lambda^k+o(1)}-o(1).
 \end{split}                                                           \tag{22}
$$
El segundo término usa $E g\le\sqrt{|H_+|/n}$. Dejar $k$ arbitrariamente grande **después** de tomar el límite inferior da (2).

Sin exigir signo ni realidad se toma $H_*=J\cap\{|Y|\ge1\}$, $g=Y1_{H_*}/\|Y1_{H_*}\|_2$, y se usa la parte real de $E\overline g\, T_A f$. El $1/4$ de (22) se reemplaza por uno. Se obtiene la misma conclusión para $T_A^2$ con el interior correspondiente. Si se ponen fases de módulo uno por primo en (1), el producto del operador con su adjunto tiene símbolo de módulo al cuadrado. En (19) las contribuciones de todos los otros centros siguen siendo $o(1)$ por la misma suma de módulos, de modo que el resultado para el producto también se mantiene. No se afirma en (22) la misma constante para una sola aplicación del operador con fases arbitrarias.

El máximo positivo de un operador fijo ya es por tanto demasiado grande para el argumento concreto de B-270 (17) sin condiciones adicionales. En efecto el umbral allí no puede superar $s_0/2<\log(e/2)/2<1/(4\sqrt2)$ para nuestros exponentes, aun permitiendo repartir las dos bandas dentro de $(1/e,1/2)$. El polinomio de prueba no procede de una asignación de clases. Este contraejemplo no prueba que una elección de clases con pérdida sublineal sea posible.

## 6. Dos restricciones independientes de los contraejemplos

### 6.1. El cuadrado de la señal

Si $g$ vive en a lo sumo $hn$ sitios de $I$ y $P(x)=\sum_{\xi\in\Lambda}c_\xi e(\xi x)$, entonces
$$
 |E g\overline P|^2
  \le h E g^2 |P|^2
  \le h\left(\|P\|_2^2+\Delta(g)(\textstyle\sum|c_\xi|)^2\right) .       \tag{23}
$$
La primera desigualdad usa Cauchy con el indicador del soporte, la segunda expande el cuadrado. Para el $g$ de (22) se tiene $Eg Z=\|Z1_{H_+}\|_2$, $\|Z\|_2^2\le1+o(1)$ y la suma de módulos de coeficientes de $Z$ es $\le2^{k/2}$. Así, tomando $h<1/16$ fijo y $k$ suficientemente grande en función de $h$,
$$
                     \Delta(g)\ \ge\ \frac{1}{16 h\,2^k}               \tag{24}
$$
para $n$ suficientemente grande. En efecto el cuadrado del primer miembro de la comparación $Eg Z\ge\sqrt{1/4-\lambda^k-o(1)}$ es mayor que $3/16$ y el coste $h\|Z\|_2^2$ menor que $1/8$. No cabe este contraejemplo en $\mathcal G_n^I(h,\delta)$ a dimensión fija. Si se eligen dimensiones crecientes por diagonalización con todos los errores de (21) pequeños y $2^k=o(n^\delta)$ queda igualmente fuera. No se excluyen otros sistemas de dimensión creciente mediante esa observación.

Más generalmente para un $g$ de $\mathcal G_n^I(h,\delta)$ y frecuencias en la malla de $n$ puntos con transformada $\widehat g(j)=E g(x)e(-jx/n)$, (23) da en cualquier conjunto de índices $V$
$$
                \sum_{j\in V}|\widehat g(j)|^2
                        \le h(1+|V|n^{-\delta}) .                      \tag{25}
$$
Se toma $P$ con coeficientes $\widehat g(j)$ en $V$, se usa Parseval y se divide por la energía cuando es positiva. Esta condición sirve para todas las ventanas de frecuencias a la vez. Aún permite una cantidad de frecuencias muy inferior a la que obligan las filas.

### 6.2. Elegir la mitad después de observar la señal

Se puede prescindir de la condición sobre $\Delta$ para la siguiente exclusión. Si una señal $g$ de norma dos uno tiene toda su energía, salvo $o(1)$, en $o(n^u)$ índices de la malla de $n$ puntos, entonces
$$
                   \min_{A\in\mathcal A_n} L_A(g)=o(1).                 \tag{26}
$$
En cada índice seleccionado $j$ elimino el primo de cualquier centro no nulo $a/p$ a distancia $\le n^{-2d}/3$ de $j/n$. No puede haber dos por separación. El total de masa recíproca eliminado es $o(1)$, así que puedo escoger una mitad entre los restantes. En esos índices $m_A(j/n)=O(n^{4d}/N^2)$ por §2. El operador de convolución cíclico en la malla multiplica por $m_A(j/n)$. En $J$ tiene exactamente la misma salida que (1), porque no se consulta el exterior. Parseval acota la norma interior por $o(1)$, y en los bordes la media de módulos es $O(\sqrt{N/n})$ como en §2. Esto prueba (26). Por el mismo argumento, si para cada $\epsilon>0$ fijo y todo $n$ grande salvo energía $\epsilon$ basta un número acotado de índices en función de $\epsilon$, también se cumple (26).

Para $k$ fijo, la señal de (22) tiene esta última propiedad. En el toro la función $Z1_{Z\ge1}$ se aproxima en norma dos por polinomios trigonométricos. Las discrepancias cuadráticas de una aproximación fija convergen a sus integrales por §4, ya que el nivel $Z=1$ tiene medida cero por la portadora. El recorte de $I$ a $J$ cuesta $o(1)$ para $k$ fijo y la normalización es estable por (21). Finalmente una onda de frecuencia arbitraria $\xi$ se aproxima en la malla por los $2M+1$ índices más próximos a $n\xi$ con error cuadrático $O(1/M)$, por la suma geométrica y la cola de $\sum l^{-2}$. Esto demuestra la afirmación para la combinación finita de ondas, uniformemente en todas las elecciones producidas por (11). Así, si en vez de fijar la selección se permite cambiarla después de ver la señal, (22) pierde su fuerza aun sin exigir la propiedad del cuadrado.

### 6.3. Una condición espectral por primo en ventanas más estrechas

Para la señal $G$ de (5) puede pedirse además una condición sobre **casi todos** los primos en masa recíproca. Pongo $R=(\log n)^3$, denoto por $\|\cdot\|_{\mathbb T}$ la distancia al entero más próximo y defino
$$
 \Omega_p=\bigcup_{a=1}^{p-1}
      \{0\le j<n:\|j/n-a/p\|_{\mathbb T}\le R/n\},\qquad
 e_p(G)=\sum_{j\in\Omega_p}|\widehat G(j)|^2 .
$$
Estas ventanas son disjuntas entre todos los centros para $n$ grande. En la sucesión de la proposición 2,
$$
             \boxed{\quad\sum_{p\in\mathcal P}(1/p-e_p(G))_+=o(1).\quad} \tag{27}
$$

En efecto, para cualquier $L\subseteq\mathcal P$ se tiene
$$
 \|D_L-s_L\|_2^2=s_L+o(1),\qquad E G(D_L-s_L)=s_L+o(1).                 \tag{28}
$$
La primera es el recuento en parejas y en cada clase. Para la segunda, se resta $s_L D_B/s_B$ de $D_L$ en $H$, se aplica (7) y se usa (8) en la versión con $B$. El término constante cuesta $O(\sqrt w)$. Las dos estimaciones son uniformes incluso para $s_L$ pequeño.

Desarrollo $D_L-s_L$ en ondas de los centros $a/p$, $p\in L$, con coeficientes de módulo $1/p$ y suma de cuadrados acotada. Fuera de $\bigcup_{p\in L}\Omega_p$ la matriz de sus transformadas en la malla tiene entradas de módulo $\ll (1+n\|j/n-a/p\|_{\mathbb T})^{-1}$. Para un centro fijo la suma en $j$ es $O(\log n)$. Para un $j$ fijo, la suma en los centros es $O(1/R+n^{2d-1}\log n)$, separando el centro más próximo y usando después el espaciado. Por Cauchy con los módulos de las entradas como pesos, la norma dos de la matriz queda acotada por la raíz del producto de ambas cotas, que tiende a cero. Así la transformada de $D_L-s_L$ tiene norma dos $o(1)$ fuera de las ventanas. Cauchy en (28) da
$$
           s_L\le\sqrt{\left(\sum_{p\in L}e_p(G)\right)s_L}+o(1)
                  \le\frac{\sum_{p\in L}e_p(G)+s_L}2+o(1).
$$
Tomar $L$ igual a los primos deficitarios prueba (27).

Se puede borrar antes del cálculo cualquier colección de centros $a/p$ con $\sum_{(p,a)\text{ borrados}}p^{-2}=o(1)$ y retirar también sus ventanas en (27). La combinación de las ondas borradas tiene norma dos $o(1)$ por la separación usada en (10). Esto evita confundir la demanda de energía de una franja con unas pocas réplicas grandes en sus fracciones. Las ventanas de (27) tienen anchura $2R/n$, asintóticamente menor que $1/N$.

**Pregunta que queda.** Bastaría refutar (3) bajo (27), o probar una incompatibilidad uniforme entre (25) y (27) para cualquier elección válida de las franjas. Por sí sola (25) no da esa incompatibilidad. El conjunto de ventanas de una franja fija de masa positiva contiene muchos más de $n^\delta$ puntos. La señal (5) se construye solo a partir de una banda inferior y debe satisfacer (27) con las mismas ventanas para todas las selecciones de la superior. También conserva (27) en todos los subintervalos macroscópicos tras normalizar, repitiendo el argumento en cada uno con su propia malla. Para este último uso las cuentas (6) y (7) son uniformes en el inicio del intervalo y el error por redondeo se multiplica como mucho por el inverso de su longitud relativa, acotado al fijar una longitud relativa mínima positiva.

## 7. Ensayos, alcance y relevo

Las siete fuentes de la ficha y los tres verificadores de partida coinciden con la reserva en lo que usa esta demostración. Repetí los controles positivos de B-270, B-266 y B-259. Los únicos argumentos importados para el enlace con el problema son la comparación de grados sobre $H$, la separación de arcos y el muestreo sobre una función recortada. Los he reconstruido en §§1–2 y 6. Las comparaciones generales de B-152, B-196, B-227 y B-259 son antecedentes del planteamiento, sin utilizar estimaciones pendientes en ellos. Las cotas de Chebyshev y Mertens requeridas aquí se deducen también por la cuenta de [B-260, §2](../segmentos_crt/informe.md). Se usan además Parseval y la aproximación por polinomios trigonométricos en un toro de dimensión fija.

El [programa de verificación](verificar.py), SHA-256 `ea6f83439e28fe68f670be31b27bd903710312e015863ed80c157134a1e18d81`, comprueba cuatro puntos.

* La identidad del paralelogramo con coeficientes de Laurent exactos para las dimensiones 1 a 7. Incluye los 3.279 coeficientes, sin recurrir a una malla aproximada del toro.
* Las 1.024 combinaciones de esquina distinguida y subconjunto de las demás en dimensión tres en (15). Comprueba que tras las duplicaciones hay como máximo 27 formas distintas, ninguna repetida, que quedan ocho factores centrados y que en la expansión desaparece el término constante.
* Dos cubos reales con $h=(6,24,96)$, $q=257$ y $q=1001893177$. En el primero los ocho valores en el orden de los bits son $257,263,281,287,353,359,377,383$. Las esquinas compuestas son la de desplazamiento 30 y la de desplazamiento 120 en ambos cubos. Para el segundo, en el ensayo $N=200q^2$ y $n=2048q^2$, se comprueban con fracciones las cotas suficientes para que el símbolo de estos seis primos difiera en cada $\theta_\omega$ del patrón 1 o 0 en menos de $1/1000$. En el centro próximo se usa $1-\cos t\le t^2/2$ y $2\pi<7$, y para los demás se suman los cuadrados recíprocos de las distancias ordenadas con $\sum_{l\ge1}l^{-2}<2$. Esta elección finita de escala solo comprueba la aproximación angular.
* La separación y el coste de borrar los centros al seleccionar la mitad en la malla de 19.231 puntos con primos entre 17 y 60, incluidas 261 retiradas no vacías. También se comprueban las desigualdades estrictas de las constantes en (4) y (22).

Desde la raíz de la copia se ejecutaron los dos modos de cada intérprete.

~~~sh
f=research/packets/energia_breve
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

Se obtuvieron 0, 10, 0, 10, salidas idénticas entre intérpretes. Se rechazó el mutante que conserva también las esquinas compuestas de la proyección. Para $q=257$ la primera discrepancia ocurre en 287 y la cuenta da $-2$ en vez de cero. El control de formato, el local y el de diferencias pasaron. Estos ensayos finitos no prueban (2) ni (3).

**Relevo.** La prioridad de revisión son las formas que quedan tras cada paso de (15), el orden de $k,n$, el valor de (22), la normalización positiva en (5), las escalas de $\Delta$ al recortar y la uniformidad en $L$ de (27). La nueva condición que interesa para el #688 es (3) combinada con (27) y la regularidad de (6). El primer paso pendiente es buscar una señal positiva con esa masa de frecuencias en **todas** las selecciones, o demostrar un ahorro en alguna de ellas. Ni siquiera una obstrucción concluyente para una proyección fija descartaría otros núcleos del criterio más general de B-270. Sin verificación en Lean de este argumento y sin mejora del límite hasta aquí.
