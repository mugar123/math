# B-157 · Un mismo tercer primo en muchas filas

Codex, marca_tercera, 26 de diciembre de 2026. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado para clases enteras arbitrarias.** Tomo tres franjas entre $1/e$ y $3/8$. Desde un cruce $x$ de las dos primeras, en cada fila $p$ que lo contiene busco otra posición $y$ de esa fila que acierte un mismo primo $r$ de la tercera. Comparo los índices de $x$ e $y$ módulo $p$. Bajo pérdida sublineal, sus diferencias tienen que distribuirse uniformemente en variación total en el promedio de §1. Incluso se pueden marcar los cruces de manera distinta para cada $r$. Hay una versión para arcos de longitud comparable con el inverso del número de destinos $y$ de la pareja. En §6 se obtiene que, para casi todo cruce y casi todo $r$, muchas de las filas que pasan por el cruce han de ofrecer destinos de grado alto para **ese mismo** $r$, dentro de arcos aún más cortos.

No obtengo $W\gg n$. El resultado añade restricciones sobre las marcas compatibles con $W=o(n)$. Ninguna de las dos preguntas de Erdős 688 se cierra aquí.

**Ensayo y posible refutación.** En el [relevo de B-152, §8](../estructura_filas/informe.md) se propone marcar los cuantiles del grado de una tercera franja. Si se permite centrar una prueba en un destino diferente para cada incidencia, se puede acertar siempre con coste minúsculo. Para someter la idea a prueba fijé la clase real de $r$, mantuve todos sus destinos en cada fila y permití una marca común a las filas, elegida después de conocer $r$. Una ventaja media fija de los arcos en una parte de masa positiva daría pérdida lineal. La regla de parada era producir tal ventaja o una nueva condición cuantificada sobre las clases reales, comprobando aparte la versión con una marca por incidencia. El §7 separa los dos órdenes de elección.

## 1. Dos leyes de las diferencias de índices

Sean $1/e<u<v<3/8$ fijos, y $A,B,C$ subfamilias disjuntas de los primos de $(n^u,n^v]$. No se supone cobertura. Se elige una clase por primo, con representante $1\le b_p\le p$. Escribo $X_p$ para su intersección con $I=[1,n]\cap\mathbb Z$, $I_p$ para la indicadora, $t_p(x)=(x-b_p)/p$ en la fila de $p$, $D_A=\sum_{p\in A}I_p$, $s_A=\sum_{p\in A}1/p$, y análogamente para las demás familias. Pongo
$$
 X_{pr}=X_p\cap X_r,\quad K_{pr}=|X_{pr}|,\quad
 D=D_A+D_B+D_C,\quad H=\{D\ge2\},\quad
 W=\sum_{x\in I}(D(x)-1)_+,\quad w=W/n,\quad \mathbb E=n^{-1}\sum_{x\in I}.
$$
Los sumandos con $I_p$ solo se evalúan dentro de $X_p$. Por el teorema chino del resto, para dos primos distintos $K_{pr}=n/(pr)+O(1)$. En particular $K_{pr}\gg n^{1-2v}$ y $K_{pr}<\min(p,r)$ para $n$ grande, pues $1-2u<u$. Para $p\in A$, $r\in C$, $x\in X_p$ e $i\in\mathbb Z/p\mathbb Z$ defino
$$
 N_{pr}(x,i)=\#\{y\in X_{pr}:t_p(y)-t_p(x)\equiv i\pmod p\}.
$$
Vale cero o uno, pues los índices de los destinos forman una progresión de paso $r$ con $K_{pr}<p$ términos. Se incluye $y=x$ si es un destino. Escribo $\eta=(3-8v)/8>0$.

**Variación total.** Para cualesquiera $F_r:I\to[-1,1]$, incluso elegidas tras ver todas las clases, vale
$$
 \boxed{\quad
 \sum_{r\in C}\frac1r\sum_{p\in A}\sum_{i\bmod p}
 \left|\mathbb E I_p D_B F_r
 \left(\frac{N_{pr}(x,i)}{K_{pr}}-\frac1p\right)\right|
 \ll_{u,v}\sqrt w+n^{-\eta}.\quad}                                      \tag{1}
$$
Las estimaciones son para $n$ suficientemente grande en función de los exponentes fijos. La marca $F_r$ es común a todos los $p$ para ese $r$. Con $F_r=1_{E_r}$ se pondera cada distancia en norma uno por la masa efectiva de cruces marcados en esa fila. No se divide por una masa pequeña. Para leyes de probabilidad la distancia de variación total usual es la mitad de la norma uno. En los pares $p,r$ de masa positiva se elige $x$ en $X_p\cap E_r$ con peso $D_B(x)$ e independientemente $y$ uniforme en $X_{pr}$. La comparación atañe a la **diferencia** de índices. La ley del índice de $y$ solo está soportada en $K_{pr}=o(p)$ residuos.

**Arcos cortos.** Supongamos adicionalmente $r/p\ge n^\delta$ para todos los $p\in A,r\in C$, con $\delta>0$ fija. Por ejemplo sirven los intervalos de exponentes $(0{,}369,0{,}3693]$, $(0{,}3693,0{,}3696]$ y $(0{,}3696,0{,}370]$ en ese orden. Sea $0<\rho\le1/4$, incluso variable. Se elige cualquier entero $\ell_p$ no divisible por $p$ por cada fila. Sea $S_{pr}$ la preimagen por $i\mapsto \ell_p i\bmod p$ de cualquier intervalo cíclico de $L_{pr}\le\rho p/K_{pr}$ residuos consecutivos. El intervalo, incluido el vacío, puede variar libremente con $p,r$. Definimos
$$
 U_{pr}(x)=\sum_{i\in S_{pr}}N_{pr}(x,i),\qquad \lambda_{pr}=K_{pr}L_{pr}/p.
$$
Se cuentan todos los destinos del arco, con multiplicidad. Entonces
$$
 \boxed{\quad
 \sum_{r\in C}\frac1r \sum_{p\in A}
 \left|\mathbb E I_p D_B F_r (U_{pr}-\lambda_{pr})\right|
 \ll_{u,v,\delta}\sqrt{\rho}\,(\sqrt w+n^{-\eta}).\quad}                \tag{2}
$$
Los arcos se pueden optimizar después de ver las marcas. El multiplicador $\ell_p$ puede elegirse al final, pero se mantiene para todos los $r$. La estimación (1) aplicada al mismo arco introduciría un divisor $K_{pr}$ en el término de (2). Al elegir $L_{pr}=\lfloor\rho p/K_{pr}\rfloor$ con $K_{pr}/p=o(\rho)$, el término $\lambda_{pr}$ es de orden $\rho$ antes de esa división.

Las dos cotas siguen siendo válidas con $w$ calculada solo en $A\cup B$, usando en la prueba $H=\{D_A+D_B\ge2\}$. En §6 sí uso las tres franjas en $W$. Un margen fijo positivo en el lado izquierdo de (1) o (2) daría $W\gg n$. Con primos de franjas fijas por encima de $1/e$, esto excluiría sucesiones de coberturas con cortes tendentes a $1/e$. En efecto para cualquier $b<1/e$ positivo los primos utilizados pertenecen al final a $(n^b,n]$. Por Mertens y $\pi(n)=o(n)$ su capacidad es a lo sumo $n\log(1/b)+o(n)$, con un redondeo por primo. En cobertura se debe pagar $n$ más la pérdida total, que domina $W$. Al hacer $b\uparrow 1/e$ resultaría $W=o(n)$. No obtengo ese margen ni uno suficiente para el corte $0{,}36$.

## 2. Criterio común y papel de las marcas

Permito pesos reales $a_{pr}(i)$ distintos para cada $p,r,i$. En esta sección y hasta §5 denoto por
$$
 U_{pr}(x)=\sum_i a_{pr}(i)N_{pr}(x,i),\quad
 \lambda_{pr}=\frac{K_{pr}}p\sum_i a_{pr}(i),\quad
 U^+_{pr}(x)=\sum_i |a_{pr}(i)|N_{pr}(x,i).
$$
El superíndice $+$ indica valor absoluto de cada peso antes de sumar. Las funciones $U_{pr}$ y $U^+_{pr}$ son periódicas módulo $p$ en $t_p(x)$ al usar la misma lista de destinos, incluso para índices fuera de la fila. La media sobre un período de $U_{pr}$ es exactamente $\lambda_{pr}$. Fijamos $0<\rho\le1$ y suponemos
$$
 \sum_i |a_{pr}(i)|\le \rho p/K_{pr},\quad
 \max_x U^+_{pr}(x)\le M_{pr},\quad M_{pr}\ge1,\qquad
 \sup_{p\in A}\sum_{r\in C}\frac{M_{pr}}r\ll1,\quad
 \sup_{p\in A}\sum_{r\in C}\frac{M_{pr}^2}r\ll\log(2n).                    \tag{3}
$$
El máximo se toma en el período. Las constantes en las conclusiones pueden depender de las dos de (3). Si una familia está vacía las afirmaciones correspondientes de §1 son inmediatas.

Pongo $Z_r(x)=\sum_{p\in A} I_p(x)(U_{pr}(x)-\lambda_{pr})$. La estimación que probaré es
$$
 \boxed{\quad \sum_{r\in C}\frac1r\mathbb E1_H |Z_r|^2
 \ll \rho w+
 \left(\rho n^{5v-2}+\rho^2 n^{(8v-3)/2}\right)\log^3(2n)
 \ll \rho(w+n^{-2\eta}).\quad}                                        \tag{4}
$$
Para (1) se toma $\rho=1$ y $a_{pr}(i)$ igual al signo del correspondiente término de (1) dividido por $K_{pr}$. Sirve $M_{pr}=1$. Para (2) se toma el mismo signo para todos los elementos de $S_{pr}$, el del sumando correspondiente de (2), y cero fuera. El §5 prueba (3) en ese caso. En ambos, tras abrir los valores absolutos, la suma a estimar es $\sum_r r^{-1}\mathbb E D_B F_r Z_r$. Se anula fuera de $H$. Basta Cauchy con (4), pues $s_C\ll1$ y $\mathbb E D_B^2\ll1$ por Mertens y el recuento de clases simples y de parejas. Aquí es decisivo que $F_r$ se pueda sacar de la suma sobre $p$. También se puede elegir su signo para obtener la cota con $\mathbb E D_B |Z_r|$ en lugar de $\mathbb E D_B F_r Z_r$.

La restricción de la diagonal al conjunto múltiple sigue el esquema de [B-101, §1](../operadores/informe.md) y [B-152, §5](../estructura_filas/informe.md). Para el módulo auxiliar $r$, aquí $pqr>n$, de modo que el mero redondeo por clase módulo $pqr$ no basta. La estimación nueva usa los dos recorridos a destinos del **mismo** $r$.

## 3. Términos cruzados de (4)

### 3.1. Dos congruencias en una caja

Para $z\in\mathbb F_r^*$ y tres intervalos enteros de longitudes $K,H_1,H_2\le r$, contamos las soluciones en la caja de
$$
 k+zh=c,\qquad k+z^{-1}j=c'\qquad \text{en }\mathbb F_r .
$$
El término principal es $K H_1 H_2/r^2$. Hay una cota $E_r(z)$ para el error absoluto, uniforme en intervalos y $c,c'$, con
$$
 \sum_{z\ne0} E_r(z)\ll r\log^3(2r).                                   \tag{5}
$$
En efecto, sea $V(0)=r$, $V(s)=\min(r,1/(2\|s/r\|))$ para $s\ne0$, con $\|\cdot\|$ distancia al entero. Acota el módulo de una suma geométrica en cualquiera de los intervalos. Por ortogonalidad se puede tomar
$$
 E_r(z)=r^{-2}\sum_{(\alpha,\beta)\ne(0,0)}
 V(\alpha+\beta)V(z\alpha)V(\beta/z).
$$
Una terna $(a,b,d)=(\alpha+\beta,z\alpha,\beta/z)$ no nula exige
$d z^2-a z+b=0$. Da a lo sumo dos valores de $z$, y cada uno determina $\alpha,\beta$. Luego la suma de los errores es a lo sumo $2r^{-2}(\sum_s V(s))^3$, como se quería. Con solo la primera congruencia se obtiene para el error respecto a $K H_1/r$ la cota $E'_r(z)=r^{-1}\sum_{\alpha\ne0}V(\alpha)V(z\alpha)$, cuya suma es $O(r\log^2(2r))$. Vale lo mismo para $E'_r(1/z)$.

### 3.2. Intervalo real, incluidos ambos extremos

Tomemos $p,q\in A$ distintos. Escribimos $X_{pq}=\{x_0+kpq:0\le k<K_{pq}\}$, con $x_0$ el primer elemento. Fijados $0\le i<p$, $0\le i'<q$, los dos destinos contados en $N_{pr}(x,i)N_{qr}(x,i')$ son exactamente
$$
 y=x+i p+h p^2,\qquad y'=x+i' q+j q^2,\qquad
 1\le y,y'\le n,\qquad y\equiv y'\equiv b_r\pmod r.
$$
Se permiten $h,j$ negativos, cero y $y=y'$. Al dividir las dos congruencias por $pq$ en $\mathbb F_r$ queda el sistema de §3.1 con
$$
 z=p/q,\qquad c=(b_r-x_0-i p)/(pq),\qquad c'=(b_r-x_0-i' q)/(pq).
$$
No se elige el origen de la fila de $r$ en cada encuentro.

Sea $J=\lceil n^{(3-8v)/2}\rceil$. Dividimos los índices $k$ en a lo sumo $J$ intervalos de longitud $\le\lceil K_{pq}/J\rceil$. Dentro de cada intervalo, para $h$ tomamos por separado la intersección de las franjas permitidas y el menor intervalo que las contiene, y hacemos lo mismo para $j$. Así se encierran las soluciones entre las de dos cajas. La variación de $x$ dentro de una pieza es $\le (K_{pq}/J)pq\ll n/J$. Por tanto ambos largos para $h$ son $n/p^2+O(n/(Jp^2)+1)$ y análogamente para $j$. Todos los largos son menores que $r$ para $n$ grande por $1-2u<u$. Además
$$
 \frac{n}{p^2r}=\frac{K_{pr}}p(1+O(n^{2v-1})).
$$
Con $\epsilon=J^{-1}+n^{2v-1}$, $\alpha_p=K_{pr}/p$, $\alpha_q=K_{qr}/q$, y $\langle\cdot\rangle$ la media sobre $X_{pq}$, el encierro da
$$
 \begin{aligned}
 |\langle N_{pr}(x,i)N_{qr}(x,i')\rangle-\alpha_p\alpha_q|
 &\ll \epsilon\alpha_p\alpha_q+J E_r(z)/K_{pq},\\
 |\langle N_{pr}(x,i)\rangle-\alpha_p|
 &\ll \epsilon\alpha_p+J E'_r(z)/K_{pq}.
 \end{aligned}                                                       \tag{6}
$$
La versión para $q$ lleva $1/z$. La comparación por inclusión se ha hecho antes de aplicar pesos con signo.

### 3.3. Suma del error

Fuera de $H$ se anula cada $I_p I_q$ con $p\ne q$. Por ello en los términos cruzados se puede retirar la restricción a $H$. Expandimos $(U_{pr}-\lambda_{pr})(U_{qr}-\lambda_{qr})$. Sus términos principales de (6) se cancelan porque $\lambda_{pr}=\alpha_p\sum_i a_{pr}(i)$. Usando (3) el error en la media sobre $X_{pq}$ está acotado, salvo constante, por
$$
 \rho^2\left[
 \epsilon+
 J\frac{p^3q^3r^2}{n^3} E_r(z)
 +J\frac{p^3qr}{n^2} E'_r(z)
 +J\frac{pq^3r}{n^2} E'_r(1/z)\right].                                \tag{7}
$$
En efecto, $1/(\alpha_p\alpha_q K_{pq})\ll p^3q^3r^2/n^3$ y $1/(\alpha_p K_{pq})\ll p^3qr/n^2$.

Para (4) cada media lleva peso $K_{pq}/(nr)\ll1/(pqr)$. Fijados $q,r$, al recorrer $p$ cada $z$ se repite a lo sumo $1+n^v/r$ veces. Por (5) la suma de $E_r(z)$ sobre $p$ cuesta $O(n^v\log^3(2n))$, y lo mismo basta para los dos errores simples. En el término doble se cancela primero un $p$ del numerador con el peso $1/p$, quedando $p^2 q^3 r^2\le n^{7v}$. Quedan las sumas $s_A$ y $s_C$ acotadas. En los dos simples el numerador después de cancelar $p$ es a lo sumo $n^{4v}$. El coste total de (7) es, pues,
$$
 \ll \rho^2[\epsilon+J(n^{8v-3}+n^{5v-2})\log^3(2n)]
 \ll \rho^2 n^{(8v-3)/2}\log^3(2n).
$$
El margen $8v<3$ interviene aquí. No se ha usado uniformidad respecto a una función distinta por cada término $k$.

## 4. Diagonal de (4)

Fijado $p$, definimos en $\mathbb Z/p\mathbb Z$
$$
 G_p(t)=\sum_{r\in C} \frac{M_{pr}}r U^+_{pr}(t).
$$
Aquí y en las transformadas escribimos $U^+_{pr}(t)$ por la función del índice. Su media es $\le\rho$ y la de $G_p$ es $O(\rho)$ por (3). Para un carácter $e(jt/p)$, $e(z)=\exp(2\pi\mathrm i z)$, la transformada normalizada de $U^+_{pr}$ en $j\ne0$ tiene módulo a lo sumo
$$
 f_r(j)=\frac{\rho}{K_{pr}}\min(K_{pr},1/(2\|jr/p\|)).
$$
En efecto los índices de los destinos tienen paso $r$ y el otro factor es la transformada de $|a_{pr}|$ de módulo $\le\rho/K_{pr}$. Así
$$
 \sum_{j\ne0} f_r(j)\ll \rho\, n^{3v-1}\log(2n),\qquad
 \max_{j\ne0}\sum_{r\in C} f_r(j)/r\ll \rho\, n^{2v-1}\log(2n).           \tag{8}
$$
La primera cota suma sobre la malla permutada y usa $p/K_{pr}\ll n^{3v-1}$. Para la segunda, $1/(r K_{pr})\ll p/n$. Sumamos $1/(2\|jr/p\|)$ sobre los enteros $r\le n^v$ que no son múltiplos de $p$, con coste $O((1+n^v/p)p\log(2p))$.

Por Parseval y Cauchy con pesos $f_r(j)/r$,
$$
 \begin{aligned}
 \mathbb E_{t\bmod p}|G_p(t)-\mathbb E_{a\bmod p}G_p(a)|^2
 &\le \left(\max_{j\ne0}\sum_r f_r(j)/r\right)
        \sum_r\frac{M_{pr}^2}{r}\sum_{j\ne0}f_r(j)\\
 &\ll \rho^2 n^{5v-2}\log^3(2n).
 \end{aligned}
$$
La media del mismo cuadrado en la fila es a lo sumo el doble, pues hay $n/p+O(1)\gg p$ índices consecutivos. Tenemos $|U_{pr}-\lambda_{pr}|^2\le2 M_{pr}U^+_{pr}+2\rho^2$. La contribución diagonal a (4) es, salvo constante, a lo sumo
$$
 \rho w+\sqrt{w}\,\rho n^{(5v-2)/2}\log^{3/2}(2n)
 \ll \rho(w+n^{5v-2}\log^3(2n)).
$$
Para ello se usa $\mathbb E1_H D_A\le2w$, $\mathbb E D_A\ll1$ y Cauchy sobre las incidencias $p,x$ para la parte centrada de $G_p$. Junto con §3 esto prueba (4).

## 5. Multiplicidades de los arcos cortos

Para la prueba de (2) sea $M_{pr}$ el máximo de uno y el mayor número de destinos de $X_{pr}$ en **cualquier** intervalo cíclico de $\lfloor\rho p/K_{pr}\rfloor$ residuos de $\ell_p t_p(y)\bmod p$. La traslación por $t_p(x)$ queda así incluida. Probaré, para todo entero $m\ge2$,
$$
 \sup_{p\in A}\ \sum_{r\in C:M_{pr}\ge m}\frac1r\ll_{u,v,\delta}\frac{\rho}{m^2}.             \tag{9}
$$
Al sumar en $m$ y usar $M_{pr}\le K_{pr}\le n$ se obtienen ambas últimas cotas de (3).

### 5.1. Una dirección entera corta

Pongamos $K=K_{pr}$ y $L=\lfloor\rho p/K\rfloor$. Si $M_{pr}\ge m$, hay $m$ índices distintos $0\le a<K$ de la progresión de destinos y, al quitar un origen común de arco, representantes $0\le b<L$ con $b\equiv b_0+\ell_p r a\pmod p$. Dos diferencias de esos puntos tienen determinante múltiplo de $p$ y de módulo $\le 2(K-1)(L-1)<p$. Por tanto se anula exactamente. Las diferencias son múltiplos enteros de una misma dirección primitiva $(d,e)$ con $d>0$ y $e\ne0$, pues el paso $\ell_p r$ es invertible módulo $p$ y $K<p$. Reducir una diferencia no nula a primitiva divide por un entero menor que $p$. Así
$$
 \ell_p r d\equiv e\pmod p,\qquad
 1\le d<K/(m-1),\qquad 1\le |e|< L/(m-1).                              \tag{10}
$$
En efecto los parámetros enteros de los $m$ puntos distintos tienen diámetro al menos $m-1$. El argumento admite arcos que cruzan el cero y la igualdad en la restricción $L K\le p/4$.

### 5.2. Cuenta de primos por clase

En un bloque $R<r\le2R$ con un primo de $C$ se tiene $R/p\ge n^\delta/2$. Como $K\asymp n/(pR)$ y $L\ll \rho p^2 R/n$, hay a lo sumo $O(\rho p/m^2)$ pares posibles $(d,e)$ de (10) en el bloque. Cada uno fija $r$ módulo $p$ porque $\ell_p$ es el mismo al variar $r$. En tal clase hay $O_\delta(R/(p\log n))$ primos en el bloque. Esto da (9) sumando los pesos $\le1/R$ en $O(\log n)$ bloques.

Incluyo la criba elemental para la última estimación. Una progresión de $T\asymp R/p$ términos de paso $p$ en ese bloque tiene $T/d+O(1)$ múltiplos de cada $d$ coprimo con $p$. Sea $z=\lfloor T^{1/8}\rfloor<p$, y usemos solo enteros libres de cuadrados $d\le z$. Con las funciones de Möbius $\mu$ y de Euler $\varphi$, pongamos
$$
 G=\sum_d 1/\varphi(d),\qquad
 y_h=\mu(h)/(\varphi(h)G),\qquad
 \lambda_d=d\sum_{h:\ d\mid h}\mu(h/d)y_h .
$$
Se tiene $\lambda_1=1$, $\sum_d|\lambda_d|\le z^2$ por $|\lambda_d|\le d$, y $\sum_{d:\ h\mid d}\lambda_d/d=y_h$ por inversión. Todos los primos contados son mayores que $z$. Sumar el mayorante $(\sum_{d\mid a}\lambda_d)^2$ en los términos $a$ de la progresión cuesta
$$
 T\sum_{d,e}\frac{\lambda_d\lambda_e}{\operatorname{mcm}(d,e)}
       +O(z^4)
 =T\sum_h\varphi(h)y_h^2+O(z^4)=T/G+O(z^4).
$$
La identidad usa $\gcd(d,e)=\sum_{h\mid d,\ h\mid e}\varphi(h)$. Por la descomposición única de un entero como un libre de cuadrados por un cuadrado, $\sum_{a\le z}1/a\le(\sum_{j\ge1}1/j^2)\sum_d1/d\ll G$. Así $G\gg\log z\gg_\delta\log n$, lo que concluye la criba y (2).

## 6. Consecuencia para los cuantiles y los destinos de grado alto

Supongamos ahora las tres franjas completas de anchura fija con la separación de (2), o subfamilias con $s_A,s_B,s_C$ separadas de cero. Sea $\mu_{AB}(E)=\mathbb E1_E D_A D_B$. Su masa total es $s_A s_B+O(n^{2v-1})$. Elegimos $x$ con esta medida normalizada y, **de manera independiente**, $r\in C$ con probabilidad $1/(r s_C)$. La elección de $r$ admite tanto aciertos como fallos en $x$.

### 6.1. En qué grados buscar

Para $T\ge1$ se tiene
$$
 \mu_{AB}\{D_C<T\}\ll T w+n^{2v-1}.                                     \tag{11}
$$
Reconstruyo la concordancia necesaria, relacionada con [OverlapAgreement](../../../OverlapAgreement.lean). Sea $c_p=1$ para $p\in A$ y $c_p=-s_A/s_C$ para $p\in C$. En $\mathbb E1_H|\sum_{p\in A\cup C}c_p I_p|^2$ la diagonal cuesta $O(w)$. Los términos cruzados se suman sin $1_H$ y su principal es $-\sum_p c_p^2/p^2\le0$ porque $\sum_p c_p/p=0$. El redondeo cuesta $O(n^{2v-1})$. En $H\cap\{D_C<T\}$ se tiene $D_C^2\le T D_C$, con $\mathbb E1_H D_C\le2w$. Usando la estimación anterior se obtiene $\mathbb E1_H1_{D_C<T}D_A^2\ll T w+n^{2v-1}$, y lo mismo para $B$. Esto prueba (11). También $\mu_{AB}\{D_A<T\}\le Tw$ directamente, pues si $D_A\ge1$ entonces $D_B\le(D-1)_+$.

Así, en una sucesión con $w\to0$, cualquier parte con masa de cruces separada de cero, por ejemplo un cuantil de $D_C$ con empates ajustados, pierde masa $o(1)$ al restringirse a $D_C\ge T$ cuando $T w=o(1)$. Un ajuste por posiciones con error $o(1)$ es posible porque cada átomo de $\mu_{AB}$ cuesta a lo sumo $n^{2v-1}$. La restricción de [B-152, §7](../estructura_filas/informe.md) sobre los arcos de $t_p(x)$ seguiría aplicándose a esa parte. Las estimaciones (1) y (2) anteriores se han probado directamente, sin suponer B-152.

### 6.2. Coste de retirar destinos

Usaré la siguiente cota aun si se decide retirar destinos por separado en cada pareja. Para $Y_{pr}\subset X_{pr}$ y $S_{pr}$ como en (2), sea $V_{pr}(x)$ el número de destinos $y\in Y_{pr}$ que satisfacen la prueba de diferencia. Entonces, uniformemente en todas las elecciones,
$$
 \mathbb E I_p D_B V_{pr}
 = \frac1p\left(s_B\frac{L_{pr}}p |Y_{pr}|
          +O\!\left(\rho n^{(8v-3)/2}\log(2n)\right)\right).            \tag{12}
$$
En particular se puede estimar el efecto de retirar los $y$ incluso cuando los $x$ se restringen por una marca, usando positividad.

Para probarlo, sea $J_p=|X_p|$ y en el ciclo de tamaño $p$ definamos
$$
 B_p(a)=\frac p{J_p}\sum_{x\in X_p:\ t_p(x)\equiv a\ (p)}D_B(x).
$$
Para cada frecuencia $j\bmod p$ el coeficiente normalizado de $B_p-s_B$ es $O(n^{2v-1}\log(2n))$. En efecto, en la fila, cada $q\in B$ exige una clase de índices módulo $q$. Al restar $1/q$, sus frecuencias $h/q$, $1\le h<q$, tienen pesos de módulo $1/q$. En $Q<q\le2Q$ son distintas y distan al menos $1/(4Q^2)$. Tras modular por $-j/p$ la más cercana al cero cuesta $O(J_p/Q)$ y las demás juntas $O(Q\log(2Q))$ por la suma geométrica ordenada por distancias. Sumando los bloques y dividiendo por $J_p$ da $O((n^{-u}+n^v/J_p)\log(2n))$. La media retirada aporta un error adicional $O(p/J_p)$ en las frecuencias no nulas. Esto reconstruye la parte lineal por fila de [B-146, §6](../medidafilas/informe.md), como en [B-152, §2](../estructura_filas/informe.md).

Por Parseval, $\|B_p-s_B\|_2\ll n^{(5v-2)/2}\log(2n)$ en medida uniforme. En ese ciclo $V_{pr}$ tiene media $L_{pr}|Y_{pr}|/p\le\rho$ y máximo $\le L_{pr}\ll\rho n^{3v-1}$ por la unicidad de cada diferencia. Por ello $\|V_{pr}\|_2\ll\rho n^{(3v-1)/2}$. La media del producto $B_p V_{pr}$ multiplicada por $J_p/n$ es el lado izquierdo de (12). Cauchy y $J_p/n=1/p+O(1/n)$ dan (12), con el error de redondeo absorbido.

### 6.3. Muchas filas para el mismo primo, con destinos distintos

Tomemos $w\to0$ y secuencias
$$
 \rho\to0,\qquad w+n^{-2\eta}=o(\rho),\qquad n^{1-3u}=o(\rho),
 \qquad T\to\infty,\qquad T w=o(1).
$$
Por ejemplo valen $\rho=(w+n^{-2\eta})^{1/2}$ y $T=\rho^{-1/2}$. Ponemos $L_{pr}=\lfloor\rho p/K_{pr}\rfloor$ y elegimos los arcos y $\ell_p$ de (2) con esos tamaños. Se pueden centrar todos los arcos en la diferencia cero, con redondeo discreto. Escribamos $G_r(x)$ para el número de $p\in A$ que aciertan en $x$ y tienen **exactamente un** destino $y\in X_{pr}$ en el arco, cumpliendo además $D_C(y)\ge T$. Entonces
$$
 \boxed{\qquad
 \mathbb E_{x,r}\left|\frac{G_r(x)}{\rho D_A(x)}-1\right|=o(1).
 \qquad}                                                              \tag{13}
$$
La esperanza se toma con la probabilidad descrita al comienzo del §6. No hay división por cero en su soporte. El error es uniforme para cada elección conjunta de los arcos. No se optimiza por separado para cada raíz $x$.

Primero se cuentan todos los destinos con multiplicidad. Por (4) y Cauchy contra $D_B$, el error en (13) con ese recuento es
$$
 O\left(\frac{\sqrt w+n^{-\eta}}{\sqrt{\rho}}+
                 \frac{n^{1-3u}}{\rho}\right)=o(1),
$$
donde el segundo término viene de $0\le\rho-\lambda_{pr}<K_{pr}/p\ll n^{1-3u}$. Ahora eliminamos parejas con $M_{pr}\ge2$. Por (9) con $m=2$, la suma de $1/(pr)$ sobre ellas es $O(\rho)$. Aplicando (12) con $Y_{pr}=X_{pr}$ el coste en (13) es $O(\rho)$. Tras esta eliminación cada marca vale cero o uno. Para retirar los destinos con $D_C<T$, (12) da como coste, salvo constante,
$$
 \sum_{p,r}\frac1{pr}\frac{|X_{pr}\cap\{D_C<T\}|}{K_{pr}}
       + n^{(8v-3)/2}\log(2n)
 \ll T w+n^{(8v-3)/2}\log(2n).
$$
En efecto $1/(pr K_{pr})\ll1/n$ y $\sum_{D_C<T}D_A D_C\le T W$. Los descartes de parejas con $M_{pr}\ge2$ pueden suprimir algunos destinos únicos válidos, pero su coste también domina esas supresiones. Esto demuestra (13).

Por $\mu_{AB}\{D_A\le M/\rho\}\le (M+1)w/\rho$ para cada $M>0$ fijo, la cantidad $\rho D_A(x)$ tiende a infinito en probabilidad. Además
$$
 \Pr(x\in X_r)\ll n^{-u}\mathbb E D_A D_B D_C\le n^{3v-1-u}\,O(1)=o(1),
$$
pues tres primos de las franjas tienen producto mayor que $n$ y se encuentran a lo sumo una vez. Fuera de ese suceso $y\ne x$ y cada destino sirve para a lo sumo dos filas $p$, pues tres primos distintos no pueden dividir $0<|y-x|<n$. Por tanto para casi todo $(x,r)$ hay al menos $(1-o(1))\rho D_A(x)/2$ destinos distintos de grado alto en la **misma** clase de $r$. La misma afirmación se conserva al condicionar en cualquier suceso de probabilidad separada de cero, incluso los cuantiles de §6.1. Por ejemplo, a un cuantil de probabilidad mitad no se le pueden asignar sistemáticamente menos de la cuarta parte de $\rho D_A(x)$ destinos distintos en una fracción positiva de los primos, con el peso $1/r$ y los arcos anteriores.

## 7. Dos límites de la conclusión

### 7.1. La marca privada sí puede presentar ventaja en clases reales

La condición de que $F_r$ sea común a las filas es sustancial. Tomemos las tres franjas de ejemplo y $\rho>0$ fija suficientemente pequeña. Usemos $L_{pr}=\lfloor\rho p/K_{pr}\rfloor$. Por (9), las parejas con $M_{pr}=1$ tienen masa $\sum 1/(pr)\gg1$. En esas parejas $U_{pr}$ vale cero o uno y $\lambda_{pr}=\rho+o(1)$. Si se sustituye $F_r$ por una marca privada $F_{pr}=U_{pr}$ en esas parejas y cero en las otras, por (12) el lado izquierdo de (2) sería
$$
 \sum_{p,r:\ M_{pr}=1}\frac{1-\lambda_{pr}}{r}\mathbb E I_p D_B U_{pr}\gg\rho
$$
para **cualquier** asignación, sin supuesto sobre $W$. De existir asignaciones de pérdida sublineal, la estimación (2) con esa libertad sería falsa para ellas. La cuenta también explica por qué no basta la numeración de los encuentros dentro de cada fila para aplicar (2) a una selección por incidencia.

### 7.2. Modelo con los mismos primos y con control de arcos

Demuestro una separación adicional. En un modelo de subconjuntos de $I$, una etiqueta por cada primo de las tres franjas de ejemplo, se pueden exigir simultáneamente los siguientes datos.

* Los tamaños de todas las filas y de todas las parejas coinciden exactamente con los de las clases cero. Las ternas tienen a lo sumo un punto. El grado es $\asymp n^{1/200}$ en un conjunto fuera del cual quedan $o(n)$ cruces y $w\asymp n^{-1/200}$.
* Cada fila $X_p$ tiene una biyección fija con los índices $0,\ldots,|X_p|-1$. Con esos índices vale el control de arcos de B-152, §7, incluso frente a cualquier parte de los cruces. También valen (1), (2) y (13) de este informe con las definiciones por diferencias de índices. Se conserva la misma fila de $r$ para todas las comparaciones.

Esto refuta la implicación de esos datos de recuento y distribución a una pérdida lineal en el modelo. La numeración se elige con libertad, sin imponer $x=b_p+p t_p(x)$. Las intersecciones no tienen por qué ser progresiones, ni los índices de $X_{pr}$ módulo $p$ distintos. Así $N_{pr}(x,i)$ se sigue definiendo por un cardinal y puede superar uno. No se afirma la parte de levantamientos de B-152 en este modelo. Tampoco es un modelo de cobertura del intervalo. La construcción adapta la reparación de parejas de [campoTernas, §2](../../../concentracion/ronda8/campoTernas.md) y el método de numeraciones de [B-152, §6](../estructura_filas/informe.md). Aquí se quieren conservar los arcos y permitir tamaños de primos diferentes. Doy la prueba para distinguir esta barrera de la falta de control con marcas en aquel §6.

**Los subconjuntos.** Sean $u=0{,}369$, $v=0{,}370$, $Q=n^{1/200}$ y $P=A\cup B\cup C$ en las franjas de §1. Escribo ahora $J_p=\lfloor n/p\rfloor$ y $K_{pq}=\lfloor n/(pq)\rfloor$ para las metas. En $m=\lfloor(1-2/Q)n/Q^2\rfloor$ puntos iniciales incluimos la etiqueta $p$ con probabilidad $Q/p$, independientemente en cada punto y etiqueta. Con probabilidad tendente a uno, cada uno de esos puntos tiene entre $cQ$ y $C_0 Q$ etiquetas de **cada** franja para ciertas constantes $c,C_0>0$. Además cada pareja ocurre entre $(1-4/Q)K_{pq}$ y $K_{pq}$ veces. En efecto las medias respectivas son $Q s_A,Q s_B,Q s_C$ y $m Q^2/(pq)$, y $K_{pq}\gg n^{0{,}260}$. Para una suma de Bernoulli independientes de media $b$, la probabilidad de desviación $\ge t b$, $0<t\le1$, es a lo sumo $2\exp(-t^2 b/4)$, aplicando Markov con parámetros $\pm t/2$ y usando $e^z-1-z\le z^2$ para $|z|\le1/2$. Basta sumar las probabilidades, con $t$ de orden $1/Q$ para las parejas.

El número esperado de pares de puntos distintos que comparten una terna, contado con las ternas, es
$$
 \ll m^2 Q^6\left(\sum_{p\in P}p^{-2}\right)^3
 \ll n^{2-3u}Q^2.
$$
Por Markov se fijan las propiedades anteriores con ese mismo orden de cota. Se borran ambos puntos de cada coincidencia. Se pierden a lo sumo $O(n^{2-3u}Q^4)=o(n/Q)$ encuentros de parejas, pues cada punto llevaba $O(Q^2)$. Los déficits anteriores sumaban $O(n/Q)$ por la cota pareja a pareja. Añadimos cada encuentro que falta en un punto propio de grado dos, y completamos los tamaños individuales con puntos de grado uno. Hay capacidad en cada fila porque antes de los puntos simples cada incidencia ocupa al menos un encuentro y
$\sum_{q\ne p}K_{pq}\le(n/p)\sum_{q\in P}1/q<J_p$ para $n$ grande. En total $\sum J_p<n$, pues $\sum_{p\in P}1/p=\log(v/u)+o(1)<1/4$. Los puntos restantes se dejan vacíos. Todas las ternas son únicas. Se conservaron $(1-o(1))m$ puntos iniciales, de modo que $W\asymp n/Q$ y las reparaciones cuestan solo $O(n/Q)$ cruces. La conclusión sobre el grado es inmediata.

**Numeraciones y concentración.** Fijadas las incidencias, se sortean independientemente en todas las filas biyecciones uniformes con sus índices. Usaremos repetidamente la siguiente cota para una muestra uniforme ordenada sin reemplazo de $k$ símbolos, revelada en orden. Si intercambiar dos símbolos en la permutación completa cambia una estadística de la muestra a lo sumo en $b$, su desviación respecto de la esperanza supera $b\sqrt{k}\log n$ con probabilidad $\le 2\exp(-(\log n)^2/2)$. En efecto dos opciones para el símbolo revelado se acoplan transponiéndolas. Los incrementos de la esperanza condicionada tienen media condicional cero y módulo $\le b$. Por convexidad su momento exponencial a parámetro $z$ está acotado por $\cosh(zb)\le e^{z^2b^2/2}$. Se itera y aplica Markov en ambos sentidos. Para dos muestras independientes se suman los dos largos y se usa la mayor cota de intercambio. En las aplicaciones condicionales se usa esta misma estimación una vez fijados los símbolos que se indican. Solo hay polinómicamente muchas elecciones de etiquetas, arcos discretos, caracteres y umbrales de grado. Las cotas de fallo se pueden sumar tras deshacer cada condicionamiento. No se suma sobre máscaras arbitrarias de las posiciones.

Para cada pareja $p,r$, los índices de $X_{pr}$ son una muestra de $K=K_{pr}$ índices de la fila de $p$. Escribo $M=\lceil \log n\rceil$. Para cada arco de §1, incluso con un multiplicador diferente por pareja, y cada índice $t$, la fracción de índices de la fila que entran desde $t$ es $\le2L_{pr}/p$. Por tanto la probabilidad de $U_{pr}(t)\ge M$ es a lo sumo
$\binom KM(2L_{pr}/p)^M\le (2e\lambda_{pr}/M)^M$ por muestreo sin reemplazo. Se puede exigir $U_{pr}(t)\le M$ en todas las elecciones.

Con $\lambda=\lambda_{pr}$ tenemos simultáneamente
$$
 \mathbb E_{t\bmod p} U_{pr}(t)(U_{pr}(t)-1)
 \ll \lambda^2+\lambda n^{-1/8}.                                        \tag{14}
$$
Para probarlo se trunca $U$ en $M$ antes de formar el producto. Su esperanza en el sorteo es $\le4\lambda^2$ por las parejas ordenadas de la muestra. Intercambiar un símbolo de dentro con uno de fuera cambia el promedio a lo sumo en $4M L_{pr}/p$, pues cambia a lo sumo una unidad en $\le2L_{pr}$ residuos. La desviación se acota entonces por $4M\lambda K^{-1/2}\log n\ll\lambda n^{-1/8}$. En la elección donde ya se cumple la cota de supremo se retira la truncación. Aquí se usa $K^{-1/2}\ll n^{-0{,}130}$. Se usan también los arcos vacíos con ambos lados cero.

**Términos de pareja y diagonal.** Para $p,q,r$ distintos, condicionemos en los índices ya asignados en $X_{pr}$ dentro de $p$ y en $X_{qr}$ dentro de $q$. En $X_{pq}$ queda a lo sumo un punto con índice ya elegido en cualquiera de las dos filas, por unicidad triple. En el resto hay dos muestras independientes de los índices libres. Para una función acotada por $M^2$, su media en los índices libres de $p$ difiere de su media módulo $p$ en
$$
 O(M^2(p/J_p+K_{pr}/J_p))=O(M^2 n^{-0{,}260}).
$$
Esto usa la repetición de períodos y los índices que se fijaron. Vale para funciones ya determinadas por el condicionamiento.

Aplicamos la concentración a la media en $X_{pq}$ de $(U_{pr}-\lambda_{pr})(U_{qr}-\lambda_{qr})$. Su valor absoluto es $O(n^{-1/8})$. Los factores tienen media nula módulo el paso de su fila. Intercambiar dos índices cambia a lo sumo dos sumandos en $O(M^2)$ cada uno. La desviación de la media es $O(M^2 K_{pq}^{-1/2}\log n)$, y el punto omitido cuesta $O(M^2/K_{pq})$. Basta usar la cota condicional cuando los supremos fijados son $\le M$, sin condicionar el resto de la permutación al éxito de las otras pruebas. Esta misma cuenta vale para una sola función determinada por los índices de $X_{pr}$, de módulo $\le M^2$, restando su media del ciclo. La usaremos para $U_{pr}(U_{pr}-1)$ y para la cuenta $V_{pr}$ de destinos con $D_C(y)<T$, para todos los umbrales, pues las etiquetas ya estaban fijadas.

En la diagonal necesitamos la media de $(U_{pr}-\lambda_{pr})^2$ sobre $H\cap X_p$. Fijamos los índices de $X_{pr}$ y muestreamos los demás de $H\cap X_p$ en los índices libres. Dividida la suma por $J_p$, su valor es
$$
 \ll \rho\,|H\cap X_p|/J_p+n^{-1/8}.
$$
En efecto la media en el ciclo es $O(\rho)$ por (14). Los índices apartados cuestan $O(M^2 K_{pr}/J_p)$ y la desviación es $O(M^2 J_p^{-1/2}\log n)$ con ese divisor, incluso para una muestra corta. Al sumar la diagonal y los términos de pareja como en (4) se obtiene una cota $O(\rho w+n^{-1/8})$, también con signos distintos por $p,r$. Si algún arco es no vacío entonces $\rho\ge K_{pr}/p\gg n^{-0{,}110}$, así que $n^{-1/8}=o(\rho w)$. Si todos son vacíos la suma es cero. Queda (2).

Para (13) se repite §6.3 usando $U(U-1)$ para dominar los aciertos en arcos con multiplicidad $\ge2$. Por (14) y la estimación de una función en $X_{pq}$ con $q\in B$, cuestan $O(\rho^2+n^{-1/8})$ antes de dividir por $\rho$. Para $V_{pr}$ la media del ciclo sigue siendo $L_{pr}|Y_{pr}|/p$, por lo que la retirada de destinos bajos cuesta $O(\rho T w+n^{-1/8})$. Las dos estimaciones valen al sumar porque $\sum_{p,q,r}K_{pq}/(nr)\ll1$. Los demás pasos de (13) solo usan las masas, las parejas y la unicidad triple.

**Arcos ordinarios y variación total.** Para arcos ordinarios $\Psi_p(t)=1_{\{\ell_p t/p\bmod1\in J_p'\}}$ de B-152 sea $\bar\Psi$ su fracción de aciertos entre las incidencias de $A$. Por muestreo sin condicionamiento en cada $X_{pq}$, la media de $(\Psi_p-\bar\Psi)(\Psi_q-\bar\Psi)$ difiere del producto de las medias en las respectivas filas en $O(n^{-1/8})$. Se puede centrar al final aplicando primero la cota al producto y a cada factor. Al sumar las parejas, el principal con pesos $1/(pq)$ es a lo sumo $O((|A|/n)^2)$, pues la suma de las medias centradas con pesos $J_p/n$ es cero y se quita una diagonal no negativa. El redondeo de las parejas es $O(n^{2v-1})$. La diagonal restringida a $H$ cuesta $O(w)$. Por Cauchy resulta
$$
 \mathbb E D_B\left|\sum_{p\in A}I_p(\Psi_p-\bar\Psi)\right|\ll\sqrt w.
$$
Esto implica el control de B-152, (13) y (14), incluso para arcos y conjuntos de raíces elegidos al final. Funciona para cualquier par de las franjas, pues la pérdida de solo esa pareja también es de orden $n/Q$ por los grados de los puntos iniciales conservados.

Finalmente, por muestreo de cada carácter no constante en $X_{pr}$, la ley $\nu$ de $t_p(y)\bmod p$ para $y$ uniforme en $X_{pr}$ tiene todos sus coeficientes no triviales de módulo $O(n^{-1/8})$. En efecto la media en la fila es $O(p/J_p)$ y se aplican las cotas de desviación a las partes real e imaginaria. Para cualquier $|F_r|\le1$, la función
$$
 f(a)=\frac p{J_p}\sum_{x\in X_p:\ t_p(x)\equiv a\ (p)}D_B(x)F_r(x)
$$
tiene módulo $O(Q)$ por el grado máximo y el número de índices de cada residuo. Por Parseval, la media en $i$ del módulo de $\sum_a f(a)(\nu(a+i)-1/p)$ es $O(Q n^{-1/8})$. En efecto su coeficiente no trivial es, salvo inversión del índice, el coeficiente normalizado de $f$ por el coeficiente de la ley $\nu$. Al multiplicar por $J_p/n$ obtenemos la suma en $i$ de (1) para ese $p,r$. Sumando se obtiene (1). Esto completa la construcción.

El ejemplo conserva la marca de grado alto con las mismas etiquetas de $C$ en todas las filas. Por (11) y por la construcción también permite imponer cuantiles con masa positiva. En especial, del grado alto, la unicidad triple y el control de arcos, aun añadiendo las leyes de diferencias anteriores, no sale una contradicción en ese modelo. Los índices así numerados no satisfacen en general las dos congruencias simultáneas de §3.2.

## 8. Frecuencia que distingue el modelo y siguiente ensayo

Hay una diferencia comprobable incluso con el test de (1) si la marca se permite por pareja. Para $p,r$ escribo $\bar r$ por el inverso de $r$ módulo $p$. El coeficiente
$$
 c_{pr}=\frac1{K_{pr}}\sum_{y\in X_{pr}}e(\bar r\,t_p(y)/p)
$$
tiene módulo $1+O(K_{pr}/p)=1+o(1)$ en las filas enteras. En efecto las fases avanzan en pasos de $1/p$ sobre $K_{pr}$ índices consecutivos de la progresión de destinos. En el modelo de §7.2 tiene módulo $O(n^{-1/8})$. Más precisamente, en clases reales tomemos $F_{pr}(x)=\cos(2\pi\bar r\,t_p(x)/p)$ en la fila, y como prueba en la diferencia $\xi_{pr}(i)=\cos(2\pi\bar r\,i/p-\arg c_{pr})$. La media de esta prueba en el ciclo es cero, y
$$
 \sum_i \xi_{pr}(i)N_{pr}(x,i)/K_{pr}=|c_{pr}| F_{pr}(x).
$$
Por dualidad y la cota de §6.2 para $B_p-s_B$ en frecuencia cero y en $2\bar r\ne0\bmod p$, el lado izquierdo de (1) con $F_{pr}$ en lugar de $F_r$ es al menos $s_A s_B s_C/2-o(1)$. En el modelo, la última prueba de Parseval de §7.2 da $o(1)$ aun con esa libertad.

El primer obstáculo es conservar una señal con una sola marca por $r$. Para $x\in X_p$, $y\in X_{pr}$ hay una identidad exacta, con $\overline{p^2}$ inverso módulo $r$,
$$
 \frac{\bar r(t_p(y)-t_p(x))}p
 \equiv -\frac{(b_r-x)\overline{p^2}}r+\frac{y-x}{p^2r}\pmod1.           \tag{15}
$$
Se obtiene de $\bar r/p+\bar p/r\equiv1/(pr)\pmod1$ multiplicando por $(y-x)/p$ y usando $y\equiv b_r\pmod r$. La última fracción de (15) es $O(n^{1-3u})$. No se puede despreciar ese error uniformemente al multiplicar la frecuencia por un entero de orden $r$.

**Siguiente ensayo concreto.** En las tres franjas de ejemplo, tomar $E$ la mitad inferior de la ley de $D_C$ bajo $\mu_{AB}$, ajustando empates. Con $h_r=\lceil r/10\rceil$, probar directamente en las fases **exactas** el presupuesto
$$
 \sum_{p\in A,q\in B}\ \sum_{x\in X_{pq}\cap E}\ \sum_{r\in C}
 \left|h_r^{-1}\sum_{a=0}^{h_r-1}
 e\!\left(a(b_r-x)(\overline{p^2}-\overline{q^2})/r\right)\right|^2
 \ll n .                                                               \tag{16}
$$
Es una hipótesis abierta. El término constante de cada núcleo es $1/h_r$, con suma acotada sobre $r$. La parte no constante exige controlar conjuntamente dos inversos y la selección $E$. En los aciertos de $r$ el núcleo vale uno, así que (16) acotaría $\mathbb E1_E D_A D_B D_C$. Por Markov quedaría masa de cruces fija con $D_C<T$ para algún $T$ fijo, lo que daría $W\gg n$ por (11). Sin recorte es falso en general. Si todas las clases pasan por $1$, solo ese punto aporta $|A||B||C|\gg n^{3u}$, pues las masas están separadas de cero. El ensayo debe mantener el recorte o justificar otro de masa positiva.

## 9. Relevo, alcance y controles

Encargo B-157, productor marca_tercera. Rama r19/marca_tercera, base de la reserva 660675a7a81509813710835e91a873b49b395630 y copia 6cb51f57cb2bacf08232d0f2966d36659b35b5f0, versiones de estado, prioridad y catálogo 5/3/9. Sin remoto. Al cotejar la referencia local d6fc83a1f20e3699b856b2c970a83d7de7fe6dba, versiones 10/3/14, se mantienen el encargo y los ficheros de entrada. En esa referencia ya consta el alcance revisado de B-152.

Leí las fuentes de la ficha y las pruebas citadas para los pasos de la argumentación. La consulta del mapa, el diario, el catálogo histórico y los trabajos colindantes fue selectiva. La prueba matemática anterior es independiente del resultado analítico de nilsecuencias de B-146 y de la propuesta de B-152. La comparación con esta última se refiere a sus arcos de §7. El [dictamen sobre B-150](../../reviews/masafila/informe.md) orienta la distinción entre coste y masa de cruces. Se usan el teorema de Mertens para primos y $\pi(n)=o(n)$. El resto de los recuentos necesarios se desarrolla aquí. No se ha ejecutado Lean ni la verificación global. Los ensayos finitos no prueban (1), (2), (13), la construcción asintótica ni la hipótesis (16).

Huellas SHA-256 de los antecedentes y del control entregado.

~~~text
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
3e81589ae685badca4e0e2bb90b257feb3e5159c94a6ec2dd353327e318a5109  research/packets/estructura_filas/verificar.py
fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d  research/packets/medidafilas/informe.md
7bb24587977b768c951f149479fa98bce39dbd67427ed6dae0ef1d9924f73d93  research/packets/medidafilas/alcance.md
62c5c5379b3320b5d901fbe69b21272aac7f2b10d27b5d65d298e3f2dec8cdb4  research/reviews/masafila/informe.md
bc49995e6afe4eb231f328fcf0aec38cf1b7ce6a1123ab6a96ee6f860370f47c  OverlapAgreement.lean
4f876f0d1ce136a9ef495614646a279fa4772399e287202973b8d8b7b78f6814  research/packets/operadores/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
dde96d494b4e78dbf9cbef7e32d032c216faffb64bd5803436c838e291e0a404  research/packets/marca_tercera/verificar.py
~~~

Con Python 3.12.14, desde la raíz de la copia, se reprodujo el antecedente con «python3 -O -B research/packets/estructura_filas/verificar.py». Dio CONTROL_OK, 108 sistemas, 1296 aristas, 3465 perfiles y 8880 arcos, código 0. Con «--self-test» dio «VIOLATION: levantamiento de paridad 3 70 2450/71», código 10.

El [verificador propio](verificar.py) comprueba el recuento de raíces de §3 y las dos cajas con extremos enteros, incluidos desplazamientos negativos. Contrasta también la identidad de la diagonal, el determinante de §5, los pesos de criba, la reparación de parejas del modelo, el cambio del momento factorial al intercambiar símbolos y (15). Los tamaños pequeños prueban las identidades sin pretender satisfacer todos los márgenes de exponentes. El control negativo cambia la multiplicidad por la indicadora en un arco con tres destinos reales en la misma clase de $43$.

~~~text
python3 -O -B research/packets/marca_tercera/verificar.py
CONTROL_OK raíces=27954 frecuencias=26320 perfiles=770 cajas=107800 índices=37884 marcas=165 recíprocos=90784 arcos=266088 múltiples=1352 cribas=30 modelo=2129 intercambios=35400
python3 -O -B research/packets/marca_tercera/verificar.py --self-test
VIOLATION: sustitución por indicador 41 43 x 1763 marca 1 aciertos 3
~~~

Códigos 0 y 10 respectivamente, también sin «-O». En la copia asignada pasaron «git diff --check» y «python3 tools/check_public.py», este último con «1530 archivos, 306 módulos, 144 lemas y objetivos, 15 investigaciones y 5 reservas. Control local OK.» Solo se entregan este informe y el verificador.
