# B-157 · Dictamen independiente sobre los cruces con un tercer primo

Codex, `dictamen_tercera`, 26 de diciembre de 2026. Revisión del [informe de `marca_tercera`](../../packets/marca_tercera/informe.md) y de [su control](../../packets/marca_tercera/verificar.py). Los números entre paréntesis remiten al informe del autor.

**Dictamen favorable con el alcance siguiente.**

* En clases enteras, (1) y (2) son cotas uniformes de error. Se puede usar la pérdida de solo $A\cup B$. La marca $F_r$ es común a las filas, los arcos pueden depender de $p,r$ y su multiplicador se fija por $p$. En (2) se mantiene la separación $r/p\ge n^\delta$.
* Para (11) y (13) uso la pérdida de las tres franjas. En (13) conservo la separación también para subfamilias de masas positivas uniformes. La conclusión es en media con el peso de cruces y el peso $1/r$. Los destinos pueden repetirse entre dos filas.
* En §7.2 se construye un sistema de subconjuntos para las tres franjas de ejemplo. Satisface a la vez los recuentos indicados, el control de arcos de [B-152, §7](../../packets/estructura_filas/informe.md) y (1), (2), (13). La numeración interna es libre. El contraste de §8 distingue este modelo de las clases reales cuando se permite una marca por pareja.
* **(16) queda como hipótesis.** Confirmo la implicación condicional hacia una pérdida lineal y el fallo sin recorte. Ninguno de los pasos revisados mejora por sí solo $1/e$ ni resuelve una parte de Erdős 688.

Mi primera prueba de refutación fue permitir que las dos estadísticas de §7.2 compartieran información tras fijar los destinos. También probé los bordes de las cajas de §3 y la posibilidad de asignar el mismo destino a varias filas de (13). El criterio de cierre fue reconstruir las leyes, separar la concentración válida de un condicionamiento que falla y comprobar qué hipótesis faltaría para mejorar el corte. No encontré un paso inválido en las afirmaciones con las restricciones anteriores.

## 1. Hipótesis y cuentas elementales

Para $1/e<u<v<3/8$ fijos, $A,B,C$ son familias disjuntas de primos de $(n^u,n^v]$. Cada primo tiene una sola clase, de representante $1\le b_p\le p$, en $I=\{1,\ldots,n\}$. Se admiten huecos. Conservo la notación del autor para filas $X_p$, índices $t_p=(x-b_p)/p$, indicadoras $I_p$, grados $D_A,D_B,D_C$, masas $s_A,s_B,s_C$ y media $\mathbb E$ en $I$. Para $D$ el grado conjunto, $H=\{D\ge2\}$, $W=\sum_I(D-1)_+$ y $w=W/n$, se tiene $\mathbb E1_H D\le2w$.

El recuento en una clase simple da $J_p=|X_p|=n/p+O(1)$. Resolver la segunda congruencia en la primera fila deja una clase de índices módulo el otro primo, luego $K_{pq}=|X_p\cap X_q|=n/(pq)+O(1)$. Ambos errores son de módulo menor que uno. Una terna de primos distintos tiene producto mayor que $n$, por lo que su intersección tiene a lo sumo un punto. Además $K_{pr}\gg n^{1-2v}$ y $K_{pr}/p\ll n^{1-3u}$. Así los $K_{pr}$ índices de los destinos en $p$, en progresión de paso $r$, son distintos módulo $p$. En particular $N_{pr}(x,i)\in\{0,1\}$ e incluye $y=x$ si procede.

Para fijar las entradas asintóticas, $\vartheta(X)=\sum_{p\le X}\log p\ll X$ por $\prod_{m<p\le2m}p\le\binom{2m}m\le4^m$ y suma diádica. De ahí $\sum_{p^k\le X}\log p=O(X)$ al sumar también sobre $k\ge2$, que cuesta $O(\sqrt X\log X)$. Contando las potencias en $\lfloor X\rfloor!$ y comparando la suma de logaritmos con su integral resulta
$$
 \log X+O(1)=\sum_{p^k\le X}\frac{\log p}{p^k}
           =\sum_{p\le X}\frac{\log p}p+O(1),
$$
pues el redondeo cuesta $O(X)$ antes de dividir y $\sum_{m\ge2}\log m/(m(m-1))$ converge. Por sumación parcial, $\sum_{n^a<p\le n^b}1/p=\log(b/a)+O_a(1/\log n)$ para exponentes fijos $0<a<b\le1$. También $\pi(n)\le\sqrt n+2\vartheta(n)/\log n=o(n)$. En particular $\mathbb E D_B^2\ll1$ por filas y parejas, con error de redondeo $O(n^{2v-1})$. No se necesita uniformidad de nilsecuencias.

## 2. Reconstrucción de (1) y (2) para filas reales

Sea $N_{pr}(x,i)$ el número de destinos $y\in X_{pr}$ con $t_p(y)-t_p(x)\equiv i\bmod p$. La primera ley acota
$$
 \sum_{r\in C}\frac1r\sum_{p\in A}\sum_{i\bmod p}
 \left|\mathbb E I_p D_B F_r\left(\frac{N_{pr}(x,i)}{K_{pr}}-\frac1p\right)\right|
 \ll_{u,v}\sqrt w+n^{-\eta},\qquad \eta=(3-8v)/8 .
$$
En la segunda se cuenta $U_{pr}$ con multiplicidad cuando $\ell_p i\bmod p$ pertenece a un arco de $L_{pr}\le\rho p/K_{pr}$ residuos consecutivos, $0<\rho\le1/4$. Bajo $r/p\ge n^\delta$ con $\delta>0$ fijo se tiene
$$
 \sum_{r\in C}\frac1r\sum_{p\in A}
 \left|\mathbb E I_p D_B F_r(U_{pr}-K_{pr}L_{pr}/p)\right|
 \ll_{u,v,\delta}\sqrt\rho\,(\sqrt w+n^{-\eta}).
$$
En ambas, $F_r:I\to[-1,1]$ puede depender de todas las clases. Los arcos, incluso vacíos y los que cruzan el cero, se pueden optimizar después de ver las marcas. El multiplicador es una unidad módulo $p$ común a los $r$. Si una familia está vacía las dos sumas se anulan.

### Dos destinos del mismo primo

Fijados $p\ne q$ en $A$, $r\in C$ y residuos $i,i'$ entre cero y $p-1,q-1$ respectivamente, escribo $x=x_0+kpq$ en $X_{pq}$ desde el primer punto. Un destino de cada diferencia se escribe de manera única como
$$
 y=x+ip+hp^2,\qquad y'=x+i'q+jq^2 .
$$
Los extremos de $h$ son $\lceil(1-x-ip)/p^2\rceil$ y $\lfloor(n-x-ip)/p^2\rfloor$, análogamente para $j$. El signo de $h,j$ queda libre. Pedir la clase de $r$ para ambos, dividiendo por $pq$ módulo $r$, da $k+zh=c$, $k+z^{-1}j=c'$ con $z=p/q$ y $c=(b_r-x_0-ip)/(pq)$, $c'=(b_r-x_0-i'q)/(pq)$ en el cuerpo de $r$ elementos. Esto explica por qué aparecen pendientes recíprocas. Se conserva incluso el caso de destinos iguales.

Para una caja de longitudes $k_0,h_0,j_0\le r$ el término constante por ortogonalidad es $k_0h_0j_0/r^2$. En frecuencia $(\alpha,\beta)\ne(0,0)$ los tres factores geométricos tienen frecuencias $a=\alpha+\beta$, $b=z\alpha$, $d=\beta/z$. Usando $V$ del §3.1, $\sum V\ll r\log(2r)$. Para una terna dada se exige $dz^2-az+b=0$ y el polinomio no es idénticamente nulo, incluso si una frecuencia se anula. Cada raíz admisible determina $\alpha,\beta$. Por ello el error absoluto sumado sobre pendientes, tomando antes el máximo por caja y desplazamiento, es a lo sumo $2(\sum V)^3/r^2$. Con una congruencia es a lo sumo $(\sum_{a\ne0}V(a))^2/r$. También se puede invertir $z$ en la última suma.

Pongo $J=\lceil n^{(3-8v)/2}\rceil$. En una partición equilibrada de los $K_{pq}$ valores de $k$ en $J$ trozos, el diámetro de $x$ en cada uno es a lo sumo $pq K_{pq}/J$. Tomar la intersección de las franjas permitidas, o su envolvente, altera el largo $n/p^2$ en $O(1+n/(Jp^2))$. Esto da las dos cajas con extremos incluidos. Todos los largos son $o(r)$ por $1-2u<u$. Con $\alpha_p=K_{pr}/p$, $\epsilon=J^{-1}+n^{2v-1}$, se obtiene la media del producto de las dos cuentas sobre $X_{pq}$ con error
$$
 O(\epsilon\alpha_p\alpha_q+JE_r(z)/K_{pq})
$$
respecto de $\alpha_p\alpha_q$. Para una cuenta se suprime el segundo factor principal y se sustituye $E_r$ por el error simple. Aquí se usan $n/(p^2r)=\alpha_p(1+O(n^{2v-1}))$ y su análogo para $q$. El encierro vale antes de aplicar pesos con signo.

### Suma de los cruzados

Para pesos reales $a_{pr}(i)$, ahora con $0<\rho\le1$, tomo $U_{pr}=\sum_i a_{pr}(i)N_{pr}(x,i)$, $U^+_{pr}$ con los pesos en valor absoluto y $\lambda_{pr}$ la media cíclica de $U_{pr}$. Supongo (3), es decir,
$$
 \sum_i|a_{pr}(i)|\le\rho/\alpha_p,\qquad
 \max U^+_{pr}\le M_{pr},\quad M_{pr}\ge1,\qquad
 \sum_r M_{pr}/r\ll1,\quad \sum_r M_{pr}^2/r\ll\log(2n)
$$
uniformemente en $p$. El máximo recorre el ciclo. Expando $\sum_r r^{-1}\mathbb E1_H |Z_r|^2$ con $Z_r=\sum_{p\in A}I_p(U_{pr}-\lambda_{pr})$. La restricción a $H$ desaparece en cada término con $p\ne q$. Como $\lambda_{pr}=\alpha_p\sum_i a_{pr}(i)$, se cancelan los principales al centrar. El peso de la media por pareja es $K_{pq}/(nr)$. Después de cobrar las normas uno $\le\rho/\alpha_p,\rho/\alpha_q$, el coste de los errores geométricos, sin el factor $\rho^2 J$, queda directamente acotado por
$$
 \frac{p^2q^2r}{n^3}E_r(p/q)
 +\frac{p^2}{n^2}E'_r(p/q)+\frac{q^2}{n^2}E'_r(q/p)
$$
salvo constante. Por cada $q,r$ una pendiente tiene a lo sumo $1+n^v/r$ preimágenes. Así la suma sobre $p$ de cada error sin su coeficiente cuesta $O(n^v\log^3(2n))$. Hay a lo sumo $n^{2v}$ elecciones de $q,r$. La parte relativa $\epsilon$ se suma con peso $\ll1/(pqr)$. En total se obtiene
$$
 \ll \rho^2\big[\epsilon+J(n^{8v-3}+n^{5v-2})\log^3(2n)\big]
 \ll\rho^2 n^{(8v-3)/2}\log^3(2n).
$$
Esta cuenta usa $3v>1$ para absorber los errores simples. En $v=3/8$ el argumento ya no da ahorro de potencia.

### Diagonal y dualidad

La media de $U^+_{pr}$ sobre los índices módulo $p$ es a lo sumo $\rho$. La transformada normalizada en $j\ne0$ es el producto de un coeficiente de $|a_{pr}|$ y la suma geométrica sobre destinos, y queda dominada por $f_r(j)$ de (8). Sumar en $j$ cuesta $O(\rho(p/K_{pr})\log(2p))$. Para $j$ fijo, en $\sum_r f_r(j)/r$ uso $1/(r K_{pr})\ll p/n$ y a lo sumo $1+n^v/p$ apariciones de cada residuo no nulo $jr\bmod p$. Así resulta $O(\rho n^{2v-1}\log(2n))$. Aplicando Cauchy con pesos $f_r(j)/r$ y Parseval a $G_p=\sum_r M_{pr}U^+_{pr}/r$ se obtiene
$$
 \bar G_p\ll \rho,\qquad
 \|G_p-\bar G_p\|_2^2\ll\rho^2 n^{5v-2}\log^3(2n)
$$
en el ciclo por (3). El segundo momento alrededor de esa misma media en $X_p$ cuesta a lo sumo el doble, ya que cada residuo aparece a lo sumo $\lceil J_p/p\rceil$ veces y $J_p\ge p$.

Uso $|U-\lambda|^2\le2MU^++2\rho^2$. Cauchy sobre las incidencias, con $\mathbb E1_H D_A\le2w$, da para la diagonal la cota, salvo constante,
$$
 \rho w+\rho\sqrt w\,n^{(5v-2)/2}\log^{3/2}(2n)
 \ll \rho(w+n^{5v-2}\log^3(2n)).
$$
Con los cruzados sale (4) en la forma $\sum_r r^{-1}\mathbb E1_H|Z_r|^2\ll\rho(w+n^{-2\eta})$, pues $5v-2<(8v-3)/2=-4\eta$ y se pueden absorber los logaritmos hasta $-2\eta$, $\eta=(3-8v)/8$.

En (1) se toma el signo de cada media dividido por $K_{pr}$, de modo que $U^+\le1$, $\rho=1$. En (2) se toma un signo por arco en todos sus residuos, con la comprobación de (3) que sigue. La cantidad dual es $\sum_r r^{-1}\mathbb E D_B F_r Z_r$. Su módulo queda acotado por Cauchy usando (4) y $s_C\mathbb E D_B^2\ll1$. Aquí $D_B Z_r=0$ fuera de $H$. Basta en todo este apartado tomar $H$ y $w$ de $A\cup B$. Para pesos fijos se admite $F_r=\operatorname{sgn}Z_r$, lo que controla también la suma con $\mathbb E D_B |Z_r|$.

### Control de multiplicidades

Fijo $\ell_p$ invertible módulo $p$ para todos los $r$, $0<\rho\le1/4$ y $r/p\ge n^\delta$, $\delta>0$ fijo. Si $m\ge2$ destinos caben en un arco de $L=\lfloor\rho p/K_{pr}\rfloor$ residuos, traslado el arco antes de levantar sus puntos a $[0,L-1]$. Con las abscisas $0,\ldots,K_{pr}-1$ de la progresión, todo determinante de diferencias es múltiplo de $p$ y tiene módulo $\le2(K_{pr}-1)(L-1)<p$. Hay una dirección entera primitiva $(d,e)$ de abscisa positiva. Ninguna diferencia no trivial es horizontal y el factor dividido para hacerla primitiva es menor que $p$. Se obtiene (10) por la separación mínima uno de los parámetros enteros de esa recta. Si $L\le1$ no hay tales $m$.

En $R<r\le2R$, los límites para $d$ y $|e|$ son respectivamente $O(n/(pRm))$ y $O(\rho p^2R/(nm))$. Ambos enteros son no nulos, por lo que hay $O(\rho p/m^2)$ direcciones aun si uno de los límites es pequeño. Cada dirección fija $r$ módulo $p$. Para comprobar la criba del autor tomé $T\asymp R/p\gg n^\delta$ y $z=\lfloor T^{1/8}\rfloor<p$. Los enteros libres de cuadrados hasta $z$ forman una familia cerrada por divisores. Para los pesos de §5.2, invertir en ella da $\sum_{d:\,h\mid d}\lambda_d/d=y_h$ donde la suma recorre los múltiplos $d$ de $h$. También $\lambda_1=1$ y $|\lambda_d|\le d$ por $\sum_h|y_h|=1$. Cada primo del bloque supera $z$. Sumar el cuadrado mayorante cuesta
$$
 T\sum_{h}\varphi(h)y_h^2+O\big((\textstyle\sum_d|\lambda_d|)^2\big)
 =T/G+O(z^4)
$$
porque $[d,e]$ es coprimo con $p$ y $(d,e)=\sum_{h\mid d,e}\varphi(h)$. Descomponer cada entero en un libre de cuadrados por un cuadrado da $G\gg\log z\gg_\delta\log n$. El error $z^4\le\sqrt T$ es absorbible. Multiplicar por las direcciones, dividir por $R$ y sumar los bloques da (9). Al sumar las colas con pesos $1$ y $2m-1$ hasta $m\le n$ se obtienen las dos últimas cotas de (3). Este paso deja de contar clases **fijas** si $\ell_p$ varía con $r$.

## 3. Cuantiles y destinos altos en clases enteras

Supongo $s_A,s_B,s_C$ separadas de cero y calculo $W$ con las tres familias. La medida $\mu(E)=\mathbb E1_E D_A D_B$ tiene masa $s_A s_B+O(n^{2v-1})$. En (13) se normaliza por $\mu(I)$ y se escoge $r$ independientemente con probabilidad $1/(r s_C)$. Cada átomo de $\mu$ pesa a lo sumo $n^{2v-1}$, de modo que se pueden ajustar los empates de un cuantil por posiciones enteras con error $o(1)$.

**Concordancia.** Para $S=A,B$ sea $L_S=D_S-(s_S/s_C)D_C$. Escribo sus coeficientes como $c_p$. En $\mathbb E1_H L_S^2$ la diagonal cuesta $O(w)$. Los demás términos se suman sin el indicador y su principal es
$$
 (\textstyle\sum c_p/p)^2-\sum c_p^2/p^2=-\sum c_p^2/p^2.
$$
El error es $O(n^{2v-1})$. En $H\cap\{D_C<T\}$, $T\ge1$, el segundo momento de $D_C$ cuesta a lo sumo $2Tw$. Ahora $D_S^2\le2 L_S^2+2(s_S/s_C)^2 D_C^2$ y $2D_A D_B\le D_A^2+D_B^2$ prueban (11). No se usó la separación entre $C$ y $A$. También $\mu\{D_A<T\}\le Tw$ y $\sum_{D_C<T}D_A D_C\le TW$, por cobrar $D_B$ donde $D_A>0$ o $D_A$ donde $D_C>0$, respectivamente.

**Retirada en una pareja.** Para comprobar (12) tomo la función $B_p$ del §6.2 y una frecuencia $j$ cualquiera. En la fila, cada clase de $q\in B$ menos $1/q$ se expande en $h/q$, $1\le h<q$, con coeficientes de módulo $1/q$. En un bloque $Q<q\le2Q$ dos de esas frecuencias distintas distan al menos $1/(4Q^2)$ en el círculo. Tras restar $j/p$, una frecuencia cuesta a lo sumo $J_p/Q$ y las siguientes juntas $O(Q\log(2Q))$, ordenando por distancia al cero. Al dividir por $J_p$ y sumar los bloques, la cota es $O((n^{-u}+n^v/J_p)\log(2n))$. El término constante $s_B$ da a lo sumo $O(p/J_p)$ de error para $j\ne0$, y para $j=0$ se cancela. Así cada coeficiente normalizado de $B_p-s_B$ es $O(n^{2v-1}\log(2n))$, pues $u+2v>1$.

Para un subconjunto cualquiera $Y_{pr}$ de destinos, $V$ cuenta los de $Y_{pr}$ en el arco. Tiene media $L_{pr}|Y_{pr}|/p\le\rho$ y máximo $\le L_{pr}\ll\rho n^{3v-1}$ por la inyectividad de los índices de destinos módulo $p$. Por Parseval y Cauchy, en el ciclo,
$$
 |\mathbb E_t (B_p-s_B)V|
 \ll n^{(5v-2)/2}\log(2n)\cdot\rho n^{(3v-1)/2}.
$$
Multiplicar por $J_p/n$ da (12), con el error de $J_p/n-1/p$ absorbido. Aquí se usa una función de los destinos en cada pareja. El acierto de $q$ en la primera fila siempre se prueba contra el mismo $V$ al recorrer $q\in B$.

**Descenso a (13).** Mantengo la separación de (2), $w\to0$, $\rho\to0$, $w+n^{-2\eta}=o(\rho)$, $n^{1-3u}=o(\rho)$, $T\to\infty$ y $Tw=o(1)$. Fijo conjuntamente arcos de largo $\lfloor\rho p/K_{pr}\rfloor$ y los multiplicadores permitidos. Para cualquier cuenta $G$ que se anule cuando $D_A=0$ vale exactamente
$$
 \mathbb E_{x,r}\left|\frac{G_r(x)}{\rho D_A(x)}-1\right|
 =\frac{\sum_r r^{-1}\mathbb E D_B|G_r-\rho D_A|}{\rho\,s_C\mu(I)}.
$$
Primero pongo $G_r=\sum_p I_p U_{pr}$. (4), Cauchy y $0\le \rho-\lambda_{pr}<K_{pr}/p$ dan un error $O((\sqrt w+n^{-\eta})/\sqrt\rho+n^{1-3u}/\rho)$. Para pasar a la cuenta de destinos únicos y altos se puede mayorar la disminución por todos los aciertos en parejas con $M_{pr}\ge2$ y todos los aciertos de destinos bajos. Las primeras tienen masa $\sum 1/(pr)=O(\rho)$ por (9). Por (12), el coste normalizado es $O(\rho)$. Para los segundos, $Y_{pr}=X_{pr}\cap\{D_C<T\}$, el coste es a lo sumo una constante por
$$
 \sum_{p,r}\frac{|Y_{pr}|}{prK_{pr}}+n^{(8v-3)/2}\log(2n)
 \ll Tw+n^{(8v-3)/2}\log(2n).
$$
Esto prueba que la esperanza de (13) es $o(1)$ para $G_r$ igual al número de filas de $A$ por $x$ con exactamente un destino en el arco y $D_C(y)\ge T$ en ese destino. Descartar parejas enteras en el mayorante no requiere que todo arco de esas parejas tenga más de un destino.

Se tiene $\Pr(\rho D_A\le M)\ll(M+1)w/\rho$ para cada $M>0$ fijo por el recuento bajo anterior. Por la unicidad triple, $\Pr(x\in X_r)\ll n^{-u}\mathbb E D_A D_B D_C\ll n^{3v-1-u}$. Fuera de ese suceso el destino $y$ difiere de $x$. Tres etiquetas de $A$ comunes a ambos darían dos puntos de una misma terna. Por ello, salvo probabilidad $o(1)$, hay al menos $(1-o(1))\rho D_A(x)/2$ destinos distintos altos. Restringir a un evento de probabilidad uniformemente positiva mantiene el error $o(1)$ dividiendo por esa probabilidad. El resultado es para arcos fijados conjuntamente y raíces elegidas con multiplicidad.

**Frontera del factor dos.** En $n=1053$ elijo $A=\{17,19\}$ y $B=\{23,29\}$ pasando por $1$, $C=\{31,37\}$ pasando por $324$. Para $r=31$, $x=1$ y $\ell_p=1$ tomo los arcos que empiezan en $323/p\bmod p$ con $\rho=1/4$. Ambos tienen largo dos y $K_{pr}=2$. Los otros destinos son $851$ y $913$ respectivamente y quedan fuera. Con $T=2$ las dos filas ofrecen un único destino válido cada una, el mismo $324$, aunque $1\notin X_{31}$. Es una obstrucción al recuento puntual sin el factor dos. Este ejemplo pequeño no prueba optimalidad asintótica en las bandas fijadas.

## 4. Auditoría del modelo de §7.2

### Construcción simultánea de los subconjuntos

Uso exactamente las franjas completas $(0{,}369,0{,}3693]$, $(0{,}3693,0{,}3696]$ y $(0{,}3696,0{,}370]$ de exponentes. Sean $P=A\cup B\cup C$, $u=0{,}369$, $v=0{,}370$, $Q=n^{1/200}$, $J_p=\lfloor n/p\rfloor$ y $K_{pq}=\lfloor n/(pq)\rfloor$. La masa total tiende a $\log(v/u)<1/4$. Los $m=\lfloor(1-2/Q)n/Q^2\rfloor$ puntos iniciales reciben cada etiqueta $p$ con probabilidad $Q/p$ de modo independiente en etiquetas y puntos.

En cada punto las medias por franja son $\asymp Q$. Para cada pareja el recuento sobre los puntos tiene media $(1-2/Q)K_{pq}+O(1)$ y $K_{pq}\gg n^{0{,}260}$. Para una suma de Bernoulli de media $b$, su momento exponencial centrado a parámetro $|z|\le1/2$ es a lo sumo $\exp(bz^2)$ por $1+t\le e^t$ y $e^z-1-z\le z^2$. Usar $z=\pm t/2$ da el coste $2\exp(-bt^2/4)$ para error relativo $\ge t$, $0<t\le1$. Con $t=1/2$ para grados y $t=1/Q$ para parejas se suman solo polinómicamente muchos fallos. Así, con probabilidad $1-o(1)$, todos los grados por franja son $\asymp Q$ en esos puntos y todos los recuentos de pareja están entre $(1-4/Q)K_{pq}$ y $K_{pq}$. Los redondeos son absorbibles porque $K_{pq}/Q\to\infty$ uniformemente.

El valor esperado del número de pares de puntos contados por cada terna repetida es a lo sumo
$$
 \binom m2 Q^6 \left(\sum_{p\in P}p^{-2}\right)^3
 \ll n^{2-3u}Q^2=n^{0{,}903}.
$$
Basta Markov con una constante suficientemente grande para que esta cota se cumpla junto con las anteriores en alguna realización. Al borrar ambos extremos se pierden $o(m)$ puntos y $O(n^{0{,}913})=o(n/Q)$ encuentros de pareja. El déficit anterior era $O(\sum K_{pq}/Q)=O(n/Q)$. Cada reposición ocupa un sitio propio de grado dos, por lo que conserva la unicidad triple. Antes de rellenar los grados uno, la ocupación de $p$ es a lo sumo $\sum_{q\ne p}K_{pq}\le(n/p)s_P<J_p$. Hay espacio porque aun al final el número de sitios ocupados es $\le\sum J_p<n$. Así $W\asymp mQ\asymp n/Q$, también para cada par de franjas completas, y fuera de los sitios iniciales conservados solo hay $O(n/Q)$ cruces. Nada en esta etapa da progresiones de índices.

### Numeraciones, fallos y condicionamiento

Tras fijar todos los subconjuntos se escogen biyecciones aleatorias independientes por fila. Dentro de cada fila el muestreo es sin reemplazo. Para una estadística de $k$ símbolos revelados que cambia a lo sumo $b$ bajo una transposición, acoplar dos opciones del siguiente símbolo mediante su intercambio acota cada incremento de la esperanza condicionada por $b$ en valor absoluto. Es de media condicional cero. Por convexidad el momento exponencial de ese incremento es a lo sumo $\cosh(zb)\le e^{z^2b^2/2}$. Iterar y aplicar Markov muestra que la desviación $b\sqrt{k}\log n$ se excede con probabilidad a lo sumo $2e^{-(\log n)^2/2}$. Para dos muestras independientes se pueden concatenar las revelaciones. Si no queda ninguna extracción, la desviación es cero.

Con $K=K_{pr}$ y $M=\lceil\log n\rceil$, el número de destinos en un arco visto desde $t$ cuenta éxitos en una muestra de $K$ índices. La proporción de éxitos en la población es $\le 2L/p$, ya que $J_p\ge p$. Para $L>0$, la unión sobre $M$ extracciones da $\Pr(U(t)\ge M)\le(2e\lambda/M)^M$, superpolinómicamente pequeña. Para $L=0$ todo es cero. El momento factorial esperado de $U(t)$ está acotado por $K(K-1)(2L/p)^2$. El promedio sobre $t$ de $U(U-1)$ tras truncar $U$ en $M$ cambia bajo un intercambio en a lo sumo $4ML/p$, por afectar a lo sumo $2L$ residuos en una unidad cada uno. Su desviación cuesta
$$
 4M\lambda K^{-1/2}\log n=O(\lambda n^{-1/8})
$$
ya que $K^{-1/2}\ll n^{-0{,}130}$. Se retira la truncación en el éxito conjunto de las pruebas. Queda (14) con una constante absoluta ampliada.

Para $p,q,r$ distintos se fijan **punto por punto** los índices de $X_{pr}$ en $p$ y de $X_{qr}$ en $q$. En $X_{pq}$ queda ya asignada la misma intersección triple en ambas filas, de tamaño $\le1$. Las dos permutaciones de índices libres son condicionalmente independientes porque los datos fijados en cada una solo atañen a esa permutación. En cada fila el resto de $X_{pq}$ recibe una muestra ordenada uniforme de los índices libres. Para una función fijada por estos datos, de módulo $\le M^2$, su media en los índices libres de $p$ difiere de la media del ciclo en
$$
 O(M^2(p/J_p+K_{pr}/J_p))=O(M^2 n^{-0{,}260}).
$$
El primer error proviene del período final incompleto y el segundo de quitar índices ya usados.

Para $(U_{pr}-\lambda_{pr})(U_{qr}-\lambda_{qr})$ el valor esperado en un punto libre es el producto de las dos medias libres. Cada factor de media cíclica cero cuesta $O(M n^{-0{,}260})$ en su media libre. El punto triple cuesta $O(M^2/K_{pq})$ en el promedio de la pareja. Un intercambio afecta a lo sumo dos términos. La desviación de la media es $O(M^2 K_{pq}^{-1/2}\log n)=O(n^{-1/8})$. La misma estimación de error respecto de la media cíclica vale para una sola función local fijada, en particular $U(U-1)$ y $V$ de los destinos bajos. Las etiquetas que determinan $D_C$ se fijaron antes de las permutaciones.

El uso correcto de la cota condicional es sumar, para cada prueba, la probabilidad de que fallen sus conclusiones **y** se cumplan los supremos locales ya fijados. Se integra la probabilidad condicional correspondiente y se añade la del fallo de algún supremo. No se condiciona la ley restante a que triunfen las demás pruebas. Hay polinómicamente muchos primos, pendientes discretas, arcos por fila, pares de arcos, frecuencias y umbrales de un grado fijo. Una vez controlados los términos locales, los signos, arcos y marcas comunes se pueden elegir conjuntamente. No hay una unión sobre todas las máscaras de posiciones ni sobre todas las listas globales de arcos.

**Falsación del condicionamiento excesivo.** En el [control independiente](control.py), $n=520$, se reparan los tamaños de las clases cero para cinco etiquetas tras borrar una terna repetida. Hay $K_{11,13}=3$ y $K_{11,17}=K_{13,17}=2$, con un solo punto triple. En cada fila $p=11,13$ se fija el índice cero para ese punto y el índice $p$ para el otro destino de $17$. Para la diferencia cero, en un punto libre de $X_{11,13}$ hay $3$ índices favorables de $45$ y $2$ de $38$. De las $1710$ parejas de índices, $114$ y $90$ aciertan respectivamente y $6$ aciertan en ambas. Se tiene $6\cdot1710=114\cdot90$. Si se condiciona además a que coincidan las dos indicadoras quedan $1518$ parejas, de las que $6$ aciertan en cada margen y $6$ en ambas. Ya $6\cdot1518\ne6^2$. El primer fallo de esa variante sería factorizar la esperanza tras ese condicionamiento.

### Transferencias en el modelo

**Arcos cortos.** En la diagonal se fijan en $p$ los índices de $X_{pr}$ y se muestrea el resto de $H\cap X_p$. Dividiendo la suma por $J_p$, la media de ciclo de $(U-\lambda)^2$ cuesta $O(\rho)$ por (14) y $\mathbb E_t U=\lambda$. El término fijo cuesta $O(M^2 K_{pr}/J_p)$, el sesgo del período $O(M^2 p/J_p)$ y la desviación $O(M^2 J_p^{-1/2}\log n)$, aun con pocos puntos muestreados. Así resulta $O(\rho |H\cap X_p|/J_p+n^{-1/8})$. Los errores locales en parejas distintas y en la diagonal se suman con pesos $K_{pq}/(nr)$ y $J_p/(nr)$ de suma acotada. Esto prueba una cota $O(\rho w+n^{-1/8})$ para la energía, aun con signos arbitrarios por pareja. Si algún arco es no vacío, $\rho\ge K_{pr}/p\gg n^{-0{,}110}$, luego $n^{-1/8}=o(\rho w)$ dado $w\asymp n^{-0{,}005}$. Para todos vacíos la energía se anula. Cauchy y dualidad dan (2).

**Destinos.** El error de tamaño $0\le \rho-\lambda<K_{pr}/p$ sigue siendo el mismo. En lugar de usar la progresión o (9), se cobra punto a punto la diferencia entre todos los destinos y los únicos altos por $U(U-1)+V$. Para $U\ge2$ vale $U\le U(U-1)$ y para $U=1$ solo se pierde el acierto si es bajo. El primer término cuesta $O(\rho^2+n^{-1/8})$ antes de normalizar, por (14) y la transferencia a $X_{pq}$, $q\in B$. Para el segundo, $\mathbb E_t V=L|Y_{pr}|/p$ sigue siendo exacto aun con índices repetidos módulo $p$. Por $K_{pq}\le n/(pq)$ y el recuento de los destinos bajos del apartado 3, cuesta $O(\rho Tw+n^{-1/8})$ antes de normalizar. Los errores divididos por $\rho$ son $o(1)$. Esta prueba de (13) no traslada al modelo el máximo $V\le L$ de (12), que puede fallar. La cota de dos filas por destino usa solo la unicidad triple.

Hay además una verificación alternativa de la retirada de destinos que evita elegir las funciones de bajo grado de antemano. En la fila $p$ los pesos $D_B$ de los puntos tienen máximo $O(Q)$ y media $\sum_{q\in B}K_{pq}/J_p=O(1)$. Para cada arco no vacío en los residuos de los índices, con cualquier multiplicador invertible, hay $k\asymp J_pL/p\gg n^{0{,}260}$ índices admitidos. Los puntos en ellos son una muestra sin reemplazo. Su peso total se desvía en $O(Q\sqrt k\log n)=o(k)$ simultáneamente para todos los arcos de todas las filas, por la misma estimación de intercambio. Se puede añadir este suceso al éxito conjunto. Fijado ahora cualquier destino $y$, los índices de partida que lo alcanzan forman uno de esos arcos, con traslación e inversión de signo. Sumando por $y$ se obtiene $\mathbb E I_p D_B V\ll (J_p/n)(L/p)|Y_{pr}|$ incluso para retiradas adaptativas. Esto confirma el mayorante que se necesita en (13), sin exigir una unión probabilística sobre todos los subconjuntos de destinos.

**Arcos ordinarios de B-152.** Para $\Psi_p$ de ese resultado, se controlan primero en cada $X_{pq}$ las dos medias y la media del producto para toda pareja de arcos, sin fijar destinos. Dos muestras independientes dan error $O(n^{-1/8})$ respecto de las respectivas medias de fila y su producto. Se centra después por la fracción global de incidencias marcadas $\bar\Psi$. Si $m_p$ es la media en la fila de $\Psi_p-\bar\Psi$, entonces $\sum_p J_p m_p=0$ y
$$
 \sum_{p\ne q}\frac{m_p m_q}{pq}
 \le\left(\sum_p m_p/p\right)^2\le(|A|/n)^2 .
$$
El redondeo de parejas cuesta $O(n^{2v-1})$. La diagonal restringida a puntos múltiples de $A\cup B$ cuesta $O(w_{AB})$ con $w_{AB}\asymp1/Q$. Cauchy con $D_B$ da $O(\sqrt{w_{AB}})$ en el miembro izquierdo de (13) **de B-152**. Se obtiene su (14) por restricción a cualquier conjunto común. Para esta comparación basta el [alcance de B-152](../../packets/estructura_filas/alcance.md) sobre arcos. No se transfieren sus levantamientos de frecuencias.

**Variación total.** Para $y$ uniforme en $X_{pr}$, sea $\nu$ la ley de $t_p(y)\bmod p$ y $\widehat\nu(j)=\sum_a \nu(a)e(-ja/p)$, donde $e(z)=\exp(2\pi\mathrm i z)$. Cada carácter no constante tiene media $O(p/J_p)$ en la fila y desviación $O(K_{pr}^{-1/2}\log n)$ en la muestra, separando las partes real e imaginaria. Así $\max_{j\ne0}|\widehat\nu(j)|\ll n^{-1/8}$ en todas las parejas. Para cualquier marca acotada por uno, incluso privada, pongo
$$
 f(a)=\frac p{J_p}\sum_{\substack{x\in X_p\\t_p(x)\equiv a\bmod p}}D_B(x)F_{pr}(x),
 \qquad g(i)=\sum_a f(a)(\nu(a+i)-1/p).
$$
Entonces $\|f\|_\infty\ll Q$. Con transformada funcional normalizada, $\widehat g(0)=0$ y $\widehat g(j)=\widehat f(-j)\widehat\nu(j)$ para $j\ne0$. La suma en $i$ de (1) para esa pareja es $(J_p/n)\mathbb E_i|g(i)|$. Parseval la acota por $O((J_p/n)Qn^{-1/8})$. Sumando sale $O(n^{-0{,}120})$ aun con marcas privadas. Así se verifican conjuntamente las conclusiones de §7.2 para las bandas del ejemplo. No se ha supuesto independencia entre los sucesos de éxito de las distintas pruebas.

## 5. Qué separa el modelo de la aritmética

En clases reales y las mismas franjas de ejemplo, para $\rho>0$ fija suficientemente pequeña, (9) deja una masa $\sum1/(pr)$ separada de cero de parejas con $M_{pr}=1$. Usando los largos completos, $\lambda_{pr}=\rho+o(1)$. La marca privada $F_{pr}=U_{pr}$ en esas parejas y cero en las demás da en (2) la contribución de $(1-\lambda_{pr})U_{pr}$. (12) prueba una cota inferior $\gg\rho$ para toda asignación. La incompatibilidad con la cota superior para esa variante requeriría una sucesión de pérdida sublineal.

En (1) hay una separación directa. Por la progresión real de paso $r$, los ángulos de $e(\bar r t_p(y)/p)$ avanzan en $1/p$ de vuelta. Luego el módulo de su media $c_{pr}$ dista de uno en $O(K_{pr}/p)$. Para $F_{pr}(x)=\cos(2\pi\bar r t_p(x)/p)$ pruebo la diferencia $i$ con $\cos(2\pi\bar r i/p-\arg c_{pr})$. La media cíclica de esta prueba es cero y la media sobre destinos es $|c_{pr}|F_{pr}(x)$. La contribución en norma uno es al menos $|c_{pr}|\mathbb E I_p D_B F_{pr}^2$. Las frecuencias cero y $2\bar r\ne0\bmod p$ de la estimación de $B_p$ dan al sumar $s_As_Bs_C/2-o(1)$. En el modelo el cálculo anterior da $o(1)$. Esta marca depende de $p$, justo la libertad excluida al extraer $F_r$ en la dualidad.

Con $\bar r$ inverso de $r$ módulo $p$ y $\bar p$ inverso de $p$ módulo $r$, se tiene $r\bar r+p\bar p\equiv1\bmod pr$. Multiplicando la identidad de fracciones correspondiente por $(y-x)/p$ y usando $(y-x)/p\equiv(b_r-x)\bar p\bmod r$ resulta (15), incluido el signo negativo. La última fracción de (15) está acotada en módulo por $n/(p^2r)\le n^{1-3u}$. Multiplicado por frecuencias de tamaño comparable con $r$ ese mayorante pierde el ahorro. Por ello (15) no transfiere automáticamente las leyes de diferencias a (16).

## 6. Implicación condicional y relevo matemático

En (16) el recorte $E$ debe ser una parte de masa $\mu(I)/2+o(1)$ de la mitad inferior de $D_C$ bajo $\mu$, ajustando empates por posiciones. La expansión del cuadrado del promedio de $h_r=\lceil r/10\rceil$ caracteres tiene término constante $1/h_r\le10/r$. La suma de esa contribución es $O(n)$ por el recuento de parejas. Cada núcleo completo es no negativo y vale uno si $x\in X_r$. Si (16) valiera con constante uniforme $C_*$ para todas las asignaciones grandes, se seguiría
$$
 \mathbb E1_E D_A D_B D_C\le C_*,
 \qquad \mu\{D_C<T\}\ge\mu(E)-C_*/T.
$$
Basta elegir un $T$ fijo grande para conservar masa positiva. Por (11) resultaría $W\gg n$. Si se suprime el recorte, las clases por $1$ aportan ya en ese punto $|A||B||C|\gg n^{3u}$, pues las tres masas están separadas de cero. Esto no refuta el ensayo recortado.

En una cobertura con cortes tendentes a $1/e$ están disponibles al final las tres franjas. Para cada $0<b<1/e$ fijo la capacidad de todos los primos usados es a lo sumo $n\log(1/b)+o(n)$ por el apartado 1. La cobertura exige al menos $n+W$ incidencias. Subir $b$ hasta $1/e$ obligaría a $w\to0$. Por ello la estimación uniforme propuesta excluiría tales sucesiones y daría una mejora estricta. No hay aquí una constante para $0{,}36$.

**Siguiente ensayo.** Separar en (16) el desplazamiento nulo $b_r-x\equiv0\bmod r$ de los demás manteniendo el mismo recorte. En las franjas de ejemplo $p,q<r$ y $p,q,r$ son primos impares grandes. Por tanto $p^2\not\equiv q^2\bmod r$, pues $p+q=r$ es imposible por paridad. Si $d$ es la distancia entera de $(b_r-x)(\overline{p^2}-\overline{q^2})$ al múltiplo más cercano de $r$, para desplazamiento no nulo se tiene $d\ge1$ y la suma geométrica da un núcleo $\le\min(1,25/d^2)$. Una cota uniforme $O(nR)$ de las incidencias recortadas con $1\le d\le R$ bastaría para esa parte por suma diádica. Sigue pendiente esa cota, y los aciertos exactos conservan todo su peso. La prueba de (13) no proporciona ninguna de las dos cotas.

## 7. Fuentes, controles y entrega

Rama `r19/dictamen_tercera`, reserva `74628ede0a79514fd8e1bf6db46ef57be0a9fca2`, copia `b61c9805a63a81cd91e72b5522eafed9f4eb200c`, versiones de estado, prioridad y catálogo `10/4/16`. La copia solo añade reservas al catálogo respecto de la base. Al inicio la referencia local `main` coincidía con la copia. Sin remotos. En el cotejo con `main` en `1875771be1a8bba4b74f992e5714f39709f1fe91`, versiones `12/4/16`, las promociones de B-158 y B-156 y los cambios documentales mantienen las fuentes y la reserva de B-157. Clave de revisión `749b6aa6c15012b5bf52d6a63076174afd1c6bf39a123632d3dc13c1a541257b`.

Leí íntegramente el informe y el verificador revisados. Leí las pruebas en [B-152](../../packets/estructura_filas/informe.md), [B-146](../../packets/medidafilas/informe.md) con [su alcance](../../packets/medidafilas/alcance.md), el [dictamen sobre B-150](../masafila/informe.md), [OverlapAgreement](../../../OverlapAgreement.lean), [B-101](../../packets/operadores/informe.md) y [campoTernas](../../../concentracion/ronda8/campoTernas.md) para contrastar la procedencia de los argumentos. La reconstrucción anterior demuestra directamente las entradas de conteo, concordancia, estimación lineal y concentración que usa. La lectura del diario, mapa e historial fue selectiva. No audité las fuentes externas de la parte nilpotente de B-146 ni ejecuté Lean o el control global. El dictamen concierne a la prueba escrita. La integración y la decisión sobre el estado corresponden al orquestador.

Huellas SHA-256 cotejadas desde la raíz con `sha256sum`.

~~~text
700b887eebbe497b6aa5711ff44c96d4c62774f61aa9f11472fb714992796107  research/packets/marca_tercera/informe.md
dde96d494b4e78dbf9cbef7e32d032c216faffb64bd5803436c838e291e0a404  research/packets/marca_tercera/verificar.py
9aa815d32e0ccfb3a81dad7f61f73ec3e4759ea5d19f7684c54f28cce9953df5  research/packets/marca_tercera/gate0_receipt.json
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
3e81589ae685badca4e0e2bb90b257feb3e5159c94a6ec2dd353327e318a5109  research/packets/estructura_filas/verificar.py
fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d  research/packets/medidafilas/informe.md
7bb24587977b768c951f149479fa98bce39dbd67427ed6dae0ef1d9924f73d93  research/packets/medidafilas/alcance.md
62c5c5379b3320b5d901fbe69b21272aac7f2b10d27b5d65d298e3f2dec8cdb4  research/reviews/masafila/informe.md
bc49995e6afe4eb231f328fcf0aec38cf1b7ce6a1123ab6a96ee6f860370f47c  OverlapAgreement.lean
4f876f0d1ce136a9ef495614646a279fa4772399e287202973b8d8b7b78f6814  research/packets/operadores/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
8358e70619872ea2e42d712758a39d9c2eb7a800c0af3c3037f1c4de678680ce  research/reviews/marca_tercera/control.py
~~~

Con Python 3.12.14, desde la raíz de la copia, obtuve los resultados siguientes. Los ordinarios terminaron con código 0 y los negativos con código 10. Los de B-157, tanto del autor como de esta revisión, dieron las mismas salidas también quitando `-O`. Los 183 bytes de salida ordinaria del autor tienen SHA-256 `ef09a9ca31ec1a90918b8484d865d14504e3f850c842e4ec1eca58817c73d53e`, coincidente con el [recibo](../../packets/marca_tercera/gate0_receipt.json).

~~~text
python3 -O -B research/packets/medidafilas/verificar.py
CONTROL_OK traslaciones=621 margen_min=0 margen_max=0.60191543 perfiles=1155 max_diferencia=3
python3 -O -B research/packets/medidafilas/verificar.py --self-test
VIOLATION: traslacion d=5 q=1 a=1 L=100 j=2 B=1 lhs=25350851/126755505 rhs=1050/470403763
python3 -O -B research/packets/estructura_filas/verificar.py
CONTROL_OK sistemas=108 aristas=1296 perfiles=3465 presupuestos=10395 max_residuo_firmado=5 arcos=8880 aciertos=13058 diferencias=13896
python3 -O -B research/packets/estructura_filas/verificar.py --self-test
VIOLATION: levantamiento de paridad 3 70 2450/71
python3 -O -B research/packets/marca_tercera/verificar.py
CONTROL_OK raíces=27954 frecuencias=26320 perfiles=770 cajas=107800 índices=37884 marcas=165 recíprocos=90784 arcos=266088 múltiples=1352 cribas=30 modelo=2129 intercambios=35400
python3 -O -B research/packets/marca_tercera/verificar.py --self-test
VIOLATION: sustitución por indicador 41 43 x 1763 marca 1 aciertos 3
python3 -O -B research/reviews/marca_tercera/control.py
CONTROL_OK libres=1710 cajas=1724370 concordancias=6930 ternas_repetidas=11 perfiles=260 fases=4716 recortes=4680 múltiples=172 vacíos=3312 muestras=18545
python3 -O -B research/reviews/marca_tercera/control.py --self-test
VIOLATION: independencia casos=1518 izquierda=6 derecha=6 ambos=6
~~~

El [control](control.py) cuenta por prefijos las cajas de todos los largos positivos, los dos desplazamientos y las pendientes no nulas para $r=2,3,5,7,11$. Usa los mayorantes racionales exactos. Contrasta la identidad de energía de (11) a ambos lados de $3\cdot5\cdot7$, incluidos once perfiles en que se repite esa terna al superar el producto. En 260 perfiles de seis etiquetas comprueba la normalización de la convolución, las fases del contraste por coeficientes enteros, (15), los descartes de (13) y la frontera de los dos destinos coincidentes. También contrasta por enumeración la esperanza factorial de muestras sin reemplazo, y prueba la dependencia inducida del apartado 4. Los tamaños finitos comprueban identidades y distinciones de hipótesis. Las cotas asintóticas requieren los argumentos escritos.

En esta copia `git diff --check` terminó sin incidencias y `python3 tools/check_public.py` dio «1570 archivos, 307 módulos, 148 lemas y objetivos, 19 investigaciones y 5 reservas. Control local OK.» Solo se entregan este informe y el control independiente.
