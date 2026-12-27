# B-221 · Revisión de las consultas en bloques y en todas las filas

Codex, lectura_global, 26 de diciembre de 2026. Revisión independiente de la [nota de lectura_anclaje](../anclaje_bloques/nota.md) posterior al [dictamen B-216](../anclaje_bloques/informe.md). Lote 77, revisor `a00bfa1dc5d19f2ac820ec3c88f38bcbbab11681e3cd8a2af92d69523740b22c`. Base `890587b5249a3492ad54805909450cdc5c27183f`, rama `r20/lectura_global`, copia `d72d0486e8a8ce119f53ffce937433b1ca201409`, versiones **56/8/91**. Al empezar, copia limpia, main local en la misma revisión y sin remoto. La reserva en el catálogo distingue la copia de la base.

## 1. Qué podría fallar

Estudio las afirmaciones (N1)–(N9) y las conclusiones de §§1–3. Para $n$ entero grande escribo $(a,b]$ para los primos $n^a<p\le n^b$ y $s_L=\sum_{p\in L}1/p$. Mantengo
$$
 A=(0{,}368,0{,}390],\quad T=(0{,}390,0{,}499],\quad
 Q=(0{,}390,0{,}470],\quad P=(0{,}485,0{,}490],\quad D=(0{,}490,0{,}499].
$$
En $[1,n]$ la medida $E$ da peso $1/n$ a cada entero. Para una clase por primo, $D_L$ cuenta aciertos, $U_L=1_{D_L>0}$. Dadas las clases inferiores, $U_1=\sum_{r\in T}\min_z E[X_{r,z}U_A]$ con $X_{r,z}=1_{u\equiv z\bmod r}$. Se pueden elegir simultáneamente cualesquiera minimizantes $b_r$. La condición $U_1\to0$ se refiere a una sucesión de tales perfiles.

Primero reconstruyo los pasos de la varianza al coste de una fila y de la pérdida de la banda a la lista con varias clases por primo. Intento falsarlos con celdas que cortan el origen, listas vacías o completas, cambios posteriores de cortes y redondeos con ambos signos. Cierro al decidir si el 1 % en masa recíproca sobrevive a la unión de todos los cortes, y al identificar qué estimación seguiría faltando para excluir la primera clase en el #688. Separo cualquier ampliación en otra nota.

**Dictamen favorable** como prueba escrita en los dominios declarados. En (N1) se cuenta una fracción y en (N7) se acota un cardinal medio. Confirmo para $\tau=1/100$ la afirmación simultánea sobre unión e intersección, incluso con una garantía de más del $1{,}02849179\,\%$ de la masa relativa de $D$, eventualmente sobre cualquier sucesión del §3.3 de la nota. La frase de §3.4 sobre una sola fila delimita la prueba. No veo allí un ejemplo que refute el mismo límite **medio** en una sola fila. Distingo este punto en §5. La [ampliación propia](nota.md) queda fuera del dictamen.

## 2. Un tramo de índices

### 2.1. Masas, transferencia y escalas

Uso la estimación de [B-72 §1](../../packets/adversaria/informe.md) también con extremos dependientes de $n$. El binomial $\binom{2m}{m}$ recibe para cada potencia de primo $p^k\in(m,2m]$ un término $\log p$ en su logaritmo y los restantes términos por potencias son no negativos, por la diferencia de pisos. Sumando en potencias de dos resulta $\sum_{d\le x}\Lambda(d)\ll x$, donde $\Lambda(p^k)=\log p$ y $\Lambda(d)=0$ fuera de potencias primas. La expansión de $\log(\lfloor x\rfloor!)$ paga $O(x)$ al quitar pisos. La integral del logaritmo y $\sum_{m\ge2}\log(m)/(m(m-1))<\infty$ dan $A(x)=\sum_{p\le x}(\log p)/p=\log x+O(1)$. Entonces para $2\le X\le Z$,
$$
 \sum_{X<p\le Z}\frac1p
 =\frac{A(Z)}{\log Z}-\frac{A(X)}{\log X}
   +\int_X^Z\frac{A(t)}{t\log^2t}\,dt
 =\log\frac{\log Z}{\log X}+O(1/\log X).
$$
Vale al coincidir los extremos y al reducir el intervalo a distancia multiplicativa constante. El signo del principal por sí solo no da en este último caso una cota inferior. También sale $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En todas las cancelaciones algebraicas mantengo las masas finitas.

Para recordar la conexión con [B-196 §1](../../packets/choque_entre_bandas/informe.md), pongo $d=D_{A\cup T}$, $l_0=D_A$, $m_0=D_T$, $g_0=(l_0-1)_+$, $F_0=(d-1)_+-g_0$, $a_0=s_T/s_A$ y $W=E(d-1)_+$. En §3.2 compruebo la identidad puntual de cuadrados. Para este par de grados da
$$
 E(F_0-a_0g_0)^2+E F_0+a_0^2 E g_0
 =2(1+a_0)U_1 + O(\rho),\qquad \rho=n^{-0{,}002}.
$$
En efecto, $E U_A m_0=U_1$ por la minimización. Para primos distintos el resto chino da error $\le1/n$ por pareja en la media. En los términos factoriales se sustrae la diagonal, de tamaño $\le s_{A\cup T}n^{-0{,}368}$. El término principal restante es $(s_T-a_0s_A)^2=0$. Luego $W\ll U_1+\rho$ y $U_1\le W$. No se supone cobertura.

En [B-214 §2.3](../equilibrio/informe.md) la transferencia precisa que en el intervalo original, con $v=D_Q+D_D$, $f=D_Q-\alpha v$, $\alpha=s_Q/(s_Q+s_D)$ y $b=D_P$, se tiene
$$
 E b(1_{v>0}+f^2/v)\ll W+\rho ,
$$
usando $0/0=0$. Para comprobarlo, si $bv>0$, entonces $d\ge2$, $b\le d-1$ y, con $\gamma=s_P/(s_Q+s_D)$,
$$
 bf^2/v\le \gamma f^2+|b-\gamma v|\,|f|.
$$
Los dos contrastes $f,b-\gamma v$ están centrados y tienen coeficientes acotados. El argumento de cuadrados de §4.1 en dimensión uno da el coste $O(W+\rho)$ sobre $d\ge2$. Para $Y=\lfloor\sqrt n\rfloor$, $B=\lfloor n^{0{,}005}\rfloor$, $H=\lfloor n^{0{,}499}\rfloor$ y $N=BY$ se retienen en cada fila $p\in P$ exactamente $\lfloor n/(pN)\rfloor$ tramos de $N$ índices. Su peso agregado $N\sum_p\lfloor n/(pN)\rfloor/n\ge s_P-|P|N/n$ está separado de cero. La suma cuenta cada incidencia y permite escoger un tramo con ese mismo orden de coste. En él las congruencias para $Q,D$ son simultáneas mediante la transformación del §3.1.

Para la segunda escala de §2 de la nota basta partir de un bloque libre de longitud $Y$ con grados $X,Z$ de $Q,D$, $V=X+Z$ y coste $\Phi$ igual a la media de $G=1_{V>0}+(X-\alpha V)^2/V$. Los enteros $B'=\lfloor n^{0{,}0005}\rfloor$, $Y'=\lfloor n^{0{,}4995}\rfloor$ satisfacen $N'=B'Y'\le Y$ y $N'/Y\to1$. La media de $G$ en los primeros $N'$ índices es $\le(Y/N')\Phi$. Para ambas escalas, escojo los bloques ordinarios de coste a lo sumo dos veces la media y luego su paridad mayoritaria. Hay $\ge B/4$ bloques, con la correspondiente versión primada, incluso si la media es nula. Es un mismo conjunto $J$ para todos los $h$.

Preciso los bordes de [(5) de B-216](../equilibrio/traslados.md). Para $i\in J$ la envolvente es $I_i=[\max(0,iY-H),(i+1)Y)$ en enteros. Al añadir la parte izquierda se paga como máximo $2H(s_Q+s_D)+2(|Q|+|D|)$ por $G\le2V$. El inicio $s_i(h)=h\lfloor iY/h\rfloor$ añade a lo sumo un punto de cada clase, y $m_h(z)=\#\{0\le t<Y:t\equiv z\bmod h\}\ge Y/(2h)$ eventualmente. Para la clase propia $a_h$ en índices absolutos del tramo, se obtiene
$$
 \sum_{h\in D}\frac1{h\,m_h(a_h)}
 \sum_{\substack{0\le t<Y\\ t\equiv a_h\bmod h}}
 \frac1{1+X(s_i(h)+t)}
 \le\frac2Y\left(|D|+\sum_{iY\le u<(i+1)Y}\frac{Z(u)}{1+X(u)}\right).
$$
Donde $X\ge\alpha V/2$, el cociente cuesta $\le 2\,1_{V>0}/\alpha$. En el resto $Z\le 4(X-\alpha V)^2/(\alpha^2 V)$. Así (5) tiene coste $O(U_1+n^{-0{,}001})$ en el tramo transferido y $O(\Phi+n^{-0{,}0005})$ en el nuevo tramo libre. En la segunda escala $R^2/N'\ge n^{0{,}480}$ para $R\ge n^{0{,}490}$, de modo que $(R^2/N')/q\ge n^{0{,}010}$ y la criba del traslado mantiene margen. También $H/N'\ll n^{-0{,}001}$. Es correcta la implicación condicional para un solo bloque de (R).

### 2.2. Desviación y muestreo, (N2) y (N3)

En (N1)–(N3) tomo **cualquier** perfil de $Q$ y $J$ admisible, $|J|\ge B/4$ sin índices consecutivos. Pongo
$$
 \delta_X=\frac{\sum_{i\in J}|\{u\in I_i:X(u)>0\}|}{|J|Y},
 \qquad
 c_h(z)=\frac{\sum_{i\in J}\sum_{0\le t<Y,\ t\equiv z\bmod h}
                      (1+X(s_i(h)+t))^{-1}}{|J|m_h(z)} .
$$
El denominador depende de $z$ y es el mismo en cada bloque de ese $h$. Sea $0<\tau\le1/4$. En $E_0$ de la nota $X\ge1/(2\tau)-1\ge1/(4\tau)$. Como $H<Y$, las envolventes son disjuntas y
$$
 |E_0|\le |J|Y\min\{\delta_X,4\tau[(1+H/Y)s_Q+|Q|/Y]\}
 \le |J|Y\min(\delta_X,\tau)
$$
eventualmente, por $\log(47/39)<8/39<1/4$. Si $c_h(z)\le\tau$, al menos la mitad de los puntos pertenece a $E_0$. Se cuentan sin repetición en la clase absoluta $z$ porque $h\mid s_i(h)$. Para $Y/h\ge4$, $m_h(z)\ge 3Y/(4h)$. La desviación de (N2) resulta de $3/8-1/4=1/8$. Si $E_0$ es vacío no hay marcados.

Reconstruyo (N3) para una función real $f$ en $[0,N)$, en particular $1_{E_0}$. Si $T_h(z)=\sum_{u\equiv z\bmod h}f(u)$ y $F(\theta)=\sum_{u<N}f(u)e^{2\pi iu\theta}$, la ortogonalidad da
$$
 h\sum_z\left(T_h(z)-F(0)/h\right)^2=\sum_{a=1}^{h-1}|F(a/h)|^2.
$$
Para $R\le h<2R$ en $D$ tomo $L$ máximo número de fracciones de la derecha por celda semiabierta de longitud $1/N$ en el círculo. La media en cada celda más la variación total de $|F|^2$ allí domina su máximo. Sumando como en [B-75 (4)](../../packets/universales/informe.md), se obtiene
$$
 L\left(N\|F\|_2^2+2\|F\|_2\|F'\|_2\right)
 \le (1+4\pi)LN\sum_u f(u)^2
$$
como mayorante de la energía por Parseval.

Sea $\theta$ el centro y elija un representante de cada $a/h$ a distancia $\le1/N$. Por palomar con $\lfloor\sqrt N\rfloor+1$ múltiplos y posterior reducción, hay $1\le r\le\sqrt N$, $(b,r)=1$ y $\beta=r\theta-b$ con $|\beta|\le 2/\sqrt N$. Para $V=\max(r/N,|\beta|)$ se tiene
$$
 0\ne k=ra-bh,\qquad |k-h\beta|\le2Rr/N,\qquad |k|\le4RV .
$$
La primera afirmación usa $h>r$, $h$ primo y $h\nmid a$. Por tanto hay $\le2\lfloor4RV\rfloor$ valores, incluso cero valores si $4RV<1$. Fijado $k$, $bh\equiv-k\bmod r$ y $a$ queda determinado por $h$. Si $r=1$, todas las clases se reducen a una. Si $|\beta|\le r/N$, incluido $\beta=0$, cabe toda la banda en longitud $4Rr/(NV)=4R$. De lo contrario el intervalo que se obtiene despejando $h$ tiene precisamente longitud $4Rr/(NV)$. No se divide por cero ni se exige que el intervalo efectivo tenga esa longitud.

Para la criba de [B-208 §3.3](../../packets/una_opcion/informe.md) amplío hasta esa longitud $\Delta$. Entonces $\Delta/r\ge2R/\sqrt N\ge2n^{0{,}2375}$. Sean $Z=\lfloor n^{0{,}02}\rfloor$, $\mathcal D=\{m\le Z:(m,r)=1\}$ y
$$
 G_r=\sum_{\mathcal D}\mu(m)^2/\varphi(m),\qquad
 y_m=\frac{\mu(m)}{\varphi(m)G_r},\qquad
 \lambda_d=d\sum_{m\in\mathcal D,\ d\mid m}\mu(m/d)y_m .
$$
Aquí $\mu(m)$ denota Möbius. Se tiene $\lambda_1=1$, $|\lambda_d|\le d$ por $\sum|y_m|=1$, e inversión $\sum_{m\mid d,\ d\in\mathcal D}\lambda_d/d=y_m$ en el conjunto cerrado por divisores. Para los primos contados $h>Z$, el cuadrado de $\sum_{d\mid h,\ d\in\mathcal D}\lambda_d$ vale uno. Al sumar ese cuadrado en la clase se obtiene
$$
 \frac{\Delta}{r}\sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}
 +O(Z^4)=\frac{\Delta}{r}\sum_{m\in\mathcal D}\varphi(m)y_m^2+O(Z^4)
 =\frac{\Delta}{rG_r}+O(Z^4).
$$
Se usan $\gcd(d,e)=\sum_{m\mid d,e}\varphi(m)$, el resto chino con $r$ y $O(1)$ por par de pisos, incluso con extremos reales. Al ampliar el intervalo solo se necesita que el cuadrado sea no negativo fuera de la banda original.

Descontar de la suma armónica múltiplos de cuadrados cuesta una fracción $\le\sum_{k\ge2}1/k^2\le3/4$, luego $G_1\gg\log n$. Separar en un libre de cuadrados su parte que divide $r$ da $G_1\le(r/\varphi(r))G_r$. En el producto para $r/\varphi(r)$, la parte hasta $\log n$ cuesta $O(\log\log n)$ por la fórmula de §2.1 y $\sum p^{-2}<\infty$. El resto cuesta $O(1)$ porque hay $\le\log_2 r$ divisores primos y cada recíproco es $\le1/\log n$. El error $Z^4\le n^{0{,}08}$ cabe en $\Delta/(r\log n)$. Multiplico el coste por clase por $8RV$ y obtengo $L\ll (R^2/N)\log\log n/\log n$. Esto prueba (N3), con $\sum f^2$ en lugar de $|E_0|$ en la variante ponderada.

### 2.3. La cola, (N1), y los testigos

Para cada marcado la contribución a la energía es $\ge N^2/(1024h)$ por $|J|\ge B/4$. Por tanto
$$
 \sum_{R\le h<2R,\ h\in D}\frac{|M_h|}{h^2}
 \le\frac{1024}{R N^2}\sum_{R\le h<2R,\ h\in D}h\sum_z
      (N_h(z)-|E_0|/h)^2
 \ll \frac{R |E_0|}{N^2}\frac{\log\log n}{\log n}.
$$
Sumar las bandas geométricas da (N1). El factor $H/N$ es $O(n^{-0{,}006})$. El promedio normalizado de la **fracción** de residuos lleva además $1/s_D$, acotado. La comparación con (6) de B-216 es válida en la aplicación con $\tau\asymp\eta=U_1+n^{-0{,}001}$ y $\delta_X\ll\eta$. Las dos estimaciones pueden tomarse por mínimo.

Para los testigos de §2 de la nota, la fórmula de §2.1 da masa $\gg1/\log n$ en $(n^{0{,}470}/C,n^{0{,}470}]$ y en $(n^{0{,}490},C n^{0{,}490}]$ al escoger primero $\log C$ fijo mayor que una constante absoluta suficiente. En efecto el principal es asintótico a $\log C/(a\log n)$ en cada extremo $a$ y el error es uniforme para exponentes $\ge0{,}38$. La primera franja contiene $\gg n^{0{,}470}/\log n$ primos. En la segunda se rebasa $\lambda n^{-0{,}035}/(K\log n)$ con un exceso $\le n^{-0{,}490}$. Por clase prescrita hay entre $N/(2h)$ y $2N/h$ índices eventualmente. El coste total de reservar $K$ testigos nuevos por demanda es a lo sumo
$$
 2KN\left(\lambda n^{-0{,}035}/(K\log n)+n^{-0{,}490}\right),
$$
que cabe para $\lambda$ pequeña, $K$ entero fijo y $n$ grande en ese orden. El cambio de soporte por $|J|Y$ es a lo sumo $(1+H/Y)$ veces la masa cambiada más $|Q|/Y=o(1)$. El recuento inverso usa la misma cota inferior de longitud y $\pi(n^{0{,}470})\ll n^{0{,}470}/\log n$. La optimalidad es para reservas sin reutilización entre demandas. No garantiza la conservación de una tasa ni de una procedencia minimizante.


## 3. Todas las filas en las coordenadas del intervalo

### 3.1. La consulta y su denominador

En lo que sigue $R=(A\cup T)\setminus D$ es un conjunto de primos, $s=s_R$, $S=s+s_D$, $l=D_R$, $g=(l-1)_+$, $w_R=E g$, $b=D_P$, $x=D_Q$ y $\epsilon=w_R+\rho$. Sobre una clase $X_{h,z}$ la consulta es
$$
 C_h(z)=\frac{h}{s_P}E X_{h,z}\frac b{1+x}.
$$
Se suma una vez por cada $p$ que acierta. Para $1\le b_p\le p$ y $u=b_p+p(j_0+t)$ el residuo local es $t\equiv(z-b_p)p^{-1}-j_0\bmod h$. El numerador global $z$ se fija **antes** de sumar en $p$. El número de incidencias para esa clase es $n s_P/h+O(|P|)$, por parejas de primos distintos. El denominador de $C_h$ es $n s_P/h$ exactamente, aunque el número efectivo no coincida.

Al cortar filas completas en tramos de $h\lfloor Y/h\rfloor$ índices, cada cola omite $\le Y/h+1$ posiciones de la clase. Multiplicar por $h/(n s_P)$ da un error total $\le |P|(Y+h)/(n s_P)=O(n^{-0{,}01})$. El mismo cálculo con integrando uno prueba la afirmación de los pesos en §3 de la nota. La pérdida de redondeo previa al corte es aún menor, $h|P|/(n s_P)=O(n^{-0{,}011})$.

### 3.2. Listas, restos y las dos direcciones de (N4)

Fijo cualquier lista $\mathcal B$ de $k_h$ residuos distintos por $h\in D$, con $\beta=\sum k_h/h\le3$, grado $m$ y $K=\sum k_h\le n^{0{,}499}\beta$. Es válida con $K=0$, con algún $k_h=h$ y después de consultar todas las clases. Pongo $J=J_{\mathcal B}=E mb/[s_P(1+x)]$, $M=E m1_{l>0}$, $F=(l+m-1)_+-g$ y $W_{\mathcal B}=w_R+E F$. La notación $J$ ya no designa bloques.

El contraste $e=bx/[s_P(1+x)]-g/s$ se anula en $l\le1$ por disjunción de $P,Q$. En $l\ge2$ vale
$$
 e=\frac{d_P}{s_P}+\frac1s-\frac{b}{s_P(1+x)},\qquad
 d_I=D_I-s_I l/s .
$$
Al centrar y recortar, §4.1 da $E1_{l\ge2}(d_P^2+d_Q^2)\ll\epsilon$. Puesto que $E l1_{l\ge2}\le2w_R$ y $(s_Ql/s)^2\le2d_Q^2+2x^2$, se deduce
$$
 E1_{l\ge2}\frac{l^2}{1+x}\ll\epsilon,\qquad
 E|e|+E e^2\ll\epsilon .
$$
En particular el denominador de la primera expresión absorbe $bg/(1+x)$ y $b^2/(1+x)^2$ en el soporte recortado. Falta un término con signo. Como $bg=b(l-1)$ y $g^2=l(l-1)-g$, resulta
$$
 E eg=\frac{s_P s-\sum_{p\in P}p^{-2}}{s_P}
       -\frac{s^2-\sum_{p\in R}p^{-2}-w_R}{s}
       -E\frac{bg}{s_P(1+x)}+O(\rho)
       =O(\epsilon).
$$
Finalmente $E em=M/s-J+\Delta$ con $\Delta=E m(b/s_P-l/s)$ y $|\Delta|\le K(|P|/s_P+|R|/s)/n=O(\rho)$. Esto verifica (N5). Usar solo Cauchy para $E eg$ perdería la tasa lineal.

Escribo $d_0=\sum_h(k_h/h)^2$, $d_R=\sum_R p^{-2}$. Para todo $a\ge0$, el polinomio $r=m(m-1)+a^2 l(l-1)-2alm$ verifica
$$
 (F-ag)^2+F+a^2g=2(1+a)m1_{l>0}+r .
$$
Cuando $l=0$ se obtiene $F(F+1)=m(m-1)$ tanto para $m=0$ como para $m\ge1$. Cuando $l>0$ basta poner $F=m$, $g=l-1$. Al promediar, queda
$$
 E r=(\beta-as)^2-d_0-a^2d_R+\omega,\qquad
 |\omega|\le (K+a|R|)^2/n .
$$
En $m(m-1)$ hay pares **ordenados** de clases distintas. De $\beta^2$ se retiran los $k_h$ términos idénticos y además los $k_h(k_h-1)$ disjuntos del mismo primo. Así, incluso si $d_0$ es de orden uno, su signo es positivo al despejar $2(1+a)M$. Esto es (N6) con $+a^2d_R-\omega$ como resto explícito.

Para la primera parte de (N4) tomo $a=\beta/s$, $t=s(1+a)$, $V=E(F-ag)^2$. Son uniformemente acotados $a,t$ y $t$ está separado de cero. Como $F=m$ en el soporte de $e$,
$$
 2t|E em|\le2t|E e(F-ag)|+2ta|E eg|
 \le V/2+O(\epsilon).
$$
Por (N5) y (N6), $V/2+E F+a^2 w_R+d_0\le 2tJ+O(\epsilon)$. Así $W_{\mathcal B}\ll J+\epsilon$, también para $a=0$. En sentido inverso $M\le W_{\mathcal B}$ porque $m1_{l>0}\le F$. Entonces $V\le 2(1+a)M+O(\rho)$ por el signo de las diagonales. El mismo control del término con $e$ y (N5) dan $J\ll W_{\mathcal B}+\rho$. El sumando $w_R$ de (N4) se absorbe porque $w_R\le W_{\mathcal B}$.

### 3.3. La minoración de (N4)

Retengo $a\ge0$ libre y acotado, $t=s(1+a)$, $c=s+\beta$, $\xi=E(l+m)-c$, $z_0=E1_{l+m=0}$. Así $|\xi|\le (K+|R|)/n$, $E F=c-1+z_0+\xi-w_R$. Al usar dos veces $E F$ y el defecto entero de [B-204 §2](../entera_cuarta/informe.md),
$$
 L=(F-ag)^2-F+(a+1/4)g
 =\begin{cases}
 F(F-1) & g=0,\\
 (F-ag-1/2)^2+(g-1)/4 & g\ge1,
 \end{cases}
$$
resulta la igualdad
$$
\begin{aligned}
 2tJ={}&2(c-1)-(\beta-as)^2+2z_0+d_0+a^2 d_R\\
 &+(a^2-a-9/4)w_R+2\xi-\omega+2t\Delta+E L-2t E em .
\end{aligned}
$$
Por integralidad $L\ge0$. En el soporte de $e$ se puede restar el medio, pues
$$
 2tE em=2tE e(F-ag-1/2)+2ta E eg+tE e
 \le E L+t^2 E e^2+O(\epsilon).
$$
La última línea de la igualdad es entonces $\ge-O(\epsilon)$ sin necesitar signo favorable del coeficiente de $w_R$. Al dividir por $2t$ y usar $\beta-as=c-t$ se obtiene $J\ge c-[t^2+1+(c-1)^2]/(2t)-O(\epsilon)$. El óptimo $t=\sqrt{1+(c-1)^2}$ es admisible ya que $0<s<1$ eventualmente y $s\asymp1$. Confirmo la segunda parte de (N4) sin cota individual adicional sobre $k_h$.

### 3.4. Adjuntar las clases propias y usar la raíz correcta

Desde aquí las clases de $T$ minimizan frente a $A$, $U_1\to0$. Se tiene $w_R\le W\ll U_1+\rho$. La lista propia de $D$ tiene $W_{\mathcal B}=W$, luego por (N4) $J_{\rm propia}\ll U_1+\rho$. Para cualquier sublista de adicionales $z\ne b_h$ con $C_h(z)\le\tau$ y masa $y\le2+o(1)$ se paga **una vez** la lista propia completa. El nuevo valor de $\beta$ es $y+s_D<3$ eventualmente, $c=S+y$ y $J\le\tau y+O(U_1+\rho)$.

Por tanto $S+(1-\tau)y\le\sqrt{1+(S+y-1)^2}+O(U_1+\rho)$. Ambos miembros sin el error son no negativos y acotados. La diferencia de cuadrados en sentido inverso es
$$
 p(y)=2(1-S)-2(1-\tau S)y+\tau(2-\tau)y^2\ge-O(U_1+\rho).
$$
Si la masa total $r$ supera o alcanza dos, se usa un prefijo mínimo de masa $\ge2$ en cualquier orden. El último término pesa $\le n^{-0{,}490}$, contra $p(2)\le-1/4-S$. En consecuencia $r<2$ y se toma la lista entera. Para $0\le y\le2$, $S<2/5$ y $0\le\tau\le1/4$, se verifica $p'(y)\le-1/20$. Por $p(0)>0$, la única raíz en $[0,2]$ es
$$
 B_\tau(S)=\frac{2(1-S)}
 {1-\tau S+\sqrt{(1-\tau S)^2-2\tau(2-\tau)(1-S)}} .
$$
El denominador es positivo. Con $\tau=0$ la expresión da $1-S$ directamente. El margen en la derivada implica (N7), uniforme en el umbral. El argumento evita aplicar (N4) a una lista inicial de masa desconocida.


## 4. Cortes que dependen del residuo

### 4.1. El máximo de los contrastes recortados

Fijo todavía $R$, sin requerir minimización para esta estimación. Para una colección disjunta de subconjuntos $I\subseteq R$, sea $v_p=(1_{p\in I}-s_I/s)_I$. Entonces $\sum_p v_p/p=0$ y $\|v_p\|\le 1+\| (s_I/s)_I\|_1\le2$. Desarrollo
$$
 E1_{l\ge2}\sum_I d_I^2
 =E1_{l\ge2}\left\|\sum_{p\in R}v_p X_{p,b_p}\right\|^2
 \le 8w_R+4|R|^2/n .
$$
En efecto, para primos distintos el producto ya exige $l\ge2$. Su término principal sumado es $-\sum_p\|v_p\|^2/p^2$. El redondeo por pareja tiene coeficiente de módulo $\le4$. Para la diagonal recortada basta $4E l1_{l\ge2}\le8w_R$. El argumento en dimensión uno también sirve para contrastes centrados con coeficientes acotados, como en [B-192 §3.1](../../packets/estrellas_criticas/informe.md).

Parto el orden de $R$ en grupos consecutivos superando la masa $\sqrt\epsilon$ al cerrar cada grupo salvo quizá el último. Las masas individuales son $\le n^{-0{,}368}\le\sqrt\epsilon$, por lo que la masa de cada grupo es $\le2\sqrt\epsilon$ y el número de grupos $\le1+s/\sqrt\epsilon$. Si queda un grupo vacío se omite. Se añaden vacíos a la derecha para formar un árbol binario completo. En cada nivel $j$, por la cota anterior,
$$
 \left\|1_{l\ge2}\max_{I\text{ del nivel }j}|d_I|\right\|_2\ll\sqrt\epsilon .
$$
Un intervalo entre grupos enteros se cubre por nodos diádicos maximales disjuntos, con a lo sumo dos por nivel. En un nivel dado los grupos completos consecutivos se emparejan salvo a lo sumo uno de cada extremo. Para un trozo $I$ de un grupo extremo $J$,
$$
 -s_J l/s\le d_I\le D_J=d_J+s_J l/s .
$$
Esto incluye el intervalo contenido en un solo grupo sin ningún grupo intermedio. Hay $\le2$ trozos parciales y $E l^2=s+s^2+O(\rho)$ por los pares. Sumar las normas por niveles prueba
$$
 \left\|1_{l\ge2}\sup_{I\ \mathrm{intervalo}}|d_I|\right\|_2
 \ll\sqrt\epsilon\log(2/\epsilon).
$$
La colección del primer cálculo admite conjuntos disjuntos arbitrarios. La cota del máximo usa el orden de intervalos.

### 4.2. Supremos dentro de las listas, (N8)–(N9)

Para subintervalos $I=P'\subseteq P$, $K'=Q'\subseteq Q$ de masas $\ge\mu>0$, escribo $b'=D_I$, $x'=D_{K'}$, $e'=b'x'/[s_I(1+x')]-g/s$. La disjunción lo anula en $l\le1$. En el resto,
$$
 e'=\frac{d_I}{s_I}\frac{x'}{1+x'}+\frac1s
       -\frac{x'-d_{K'}}{s_{K'}(1+x')}.
$$
Así, con $\mathcal E=\sup_{I,K'}|e'|$ y $\mu\le\min(s_P,s_Q)$,
$$
 \|\mathcal E\|_2\ll \frac{\sqrt\epsilon\log(2/\epsilon)}{\mu}
 =:L_\mu .
$$
El término constante solo se paga en $l\ge2$, de probabilidad $\le w_R$. Para cada $(h,z)$, incluso al elegir los dos cortes después de ver $z$, el término lineal satisface
$$
 \left|h E X_{h,z}\left(\frac{b'}{s_I}-\frac l s\right)\right|
 \le\frac h n\left(\frac{|I|}{s_I}+\frac{|R|}s\right)\le 2\rho .
$$
La última cota usa $|I|\le n^{0{,}499}s_I$ y análogamente para $R$. Sobra aquí el factor $1/\mu$ del mayorante original. El resto de la diferencia entre la consulta y $h E X_{h,z}1_{l>0}/s$ es $-hE X_{h,z}e'$. Sumando los supremos de los módulos con pesos $1/h$ en cualquier lista, se obtiene
$$
 2\beta\rho+E m\mathcal E
 \le 2\beta\rho+(E m^2)^{1/2}\|\mathcal E\|_2\ll L_\mu ,
$$
pues $E m^2=\beta+\beta^2-d_0+O((K+K^2)/n)=O(1)$. Esta prueba no intercambia indebidamente el máximo y la suma. El mayorante puntual se forma antes de elegir las clases y los cortes. Confirma (N8).

Para la nueva referencia de (N9), tengo $g_A=(D_A-1)_+$ y
$$
 \frac{g_A}{s_A}-\frac gs
 =1_{l\ge2}\left(\frac{d_A}{s_A}+\frac1s-\frac{U_A}{s_A}\right).
$$
Su norma dos es $O(\sqrt\epsilon)$ por §4.1 y $s_A\asymp1$. El contraste $D_A/s_A-l/s$ cuesta $\le2\rho$ por consulta. La misma desigualdad de Cauchy con $m$ permite por tanto usar $u_{h,z}/s_A=h E X_{h,z}U_A/s_A$ en **toda lista**. Para (N9) basta una clase elegida en cada módulo para maximizar el supremo, luego $\beta=s_D$. No se obtiene un pequeño error para cada $h$ sin excepciones.

### 4.3. Unión, intersección y cifras

Sean $U_1\to0$, $\epsilon=w_R+\rho$ y $L_\mu\to0$ con $\mu\le\min(s_P,s_Q)$. Para las clases propias $m=D_D$, $M\le W\ll U_1+\rho$. Así, por (N8),
$$
 \sum_{h\in D}\frac1h\sup_{I,K'} C_h^{I,K'}(b_h)
 \ll U_1+\rho+L_\mu.
$$
Para cualquier lista de adicionales que acierten **al menos una vez** y tengan masa $y\le2+o(1)$, adjunto las propias. El mínimo en cada adicional se alcanza porque hay finitas opciones. Al comparar cada consulta elegida con la referencia mediante (N8), el coste $M/s$ es $\le \tau y+O(U_1+\rho+L_\mu)$. Las bandas completas están admitidas, luego la misma lista satisface $J_{\mathcal B}\le\tau y+O(U_1+\rho+L_\mu)$ usando otra vez (N8). §3.4 da $r\le B_\tau(S)+O(U_1+\rho+L_\mu)$ uniformemente para la **unión**. No atribuyo a esta última cota la tasa más fuerte de (N7) para cortes fijos.

La media del cardinal de la unión con la propia añadida siempre es $1+r/s_D$. Si $S_0=\log(499/368)$ y $b_D=\log(499/490)$, el [control racional](control.py) encierra los valores límite de los mayorantes y la garantía complementaria como sigue. Cada intervalo está abierto en ambos extremos.

| $\tau$ límite | $1+B_\tau(S_0)/b_D$ | $1-B_\tau(S_0)/(39b_D)$ |
|---|---|---|
| $0$ | $(39{,}2115338890,\ 39{,}2115338891)$ | $(0{,}0202170797,\ 0{,}0202170798)$ |
| $1/100$ | $(39{,}5988882015,\ 39{,}5988882016)$ | $(0{,}0102849179,\ 0{,}0102849180)$ |

Para $\log(a/b)$ sumé $\sum_{j=1}^{36}t^j/j$, $t=1-b/a$, con resto $\le t^{37}/(37(1-t))$. La raíz se encierra por bisección racional, usando que $p$ decrece tanto en $y$ como en $S$ en el rectángulo de §3.4. No se redondean los extremos antes del cociente.

El último encabezado corresponde a tener a lo sumo 38 adicionales, ya que el suceso contrario consume al menos 39. La propia puede faltar de la **intersección** en masa relativa a lo sumo $O((U_1+\rho+L_\mu)/(\tau s_D))$ para $\tau>0$. Para $\tau=1/100$ fijo se pierde $o(1)$. Queda la garantía anunciada para tener a la vez la propia en la intersección y de 1 a 39 opciones en la unión. Con $\tau\to0$ sin más hipótesis, la primera fila da la media con la propia añadida y la garantía sobre los adicionales. La inclusión de la propia no se sigue a esa tasa. En particular, para $\tau=0$ y $n$ grande, cada $C_h^{I,K'}(z)$ es estrictamente positivo porque para cualquier $p\in I$ se tiene $ph\le n^{0{,}989}< n$, hay un acierto común y el denominador es finito.

## 5. Qué queda del primer residuo

* Para un tramo, una elección en cada primo pesa $\sum h^{-2}\le n^{-0{,}490}s_D$ en (N1). La estimación usando solo los techos $\delta_X\ll\eta$ y $\tau\asymp\eta\ge c n^{-0{,}001}$ deja margen para esa cantidad. La construcción de testigos incluso permite forzar 40 clases distintas de un $h$ prefijado con $K=99$ en todos los bloques. Basta reservar $O(KN/h)=O_K(n^{0{,}015})$ primos, de masa $o(1)$ si se toman junto a $n^{0{,}470}$. Es una observación puntual. El precio medio de esas 40 clases es despreciable. En la frase de la línea 213 de la nota entiendo que el límite para las consultas conjuntas no se traslada por esta prueba a $c_h$. La lectura más fuerte de que existe una fila aritmética que excede ese **promedio** no queda justificada.
* Para los precios en $[1,n]$ la lista propia se cobra entera y el presupuesto para adicionales sigue siendo positivo, $B_0(S)=1-S$. Tampoco se pueden multiplicar fracciones de clases de cortes distintos como si los sucesos fueran independientes. La escasez del conjunto de candidatos compatible con todos los cortes permite aún una clase en cada primo.
* El paso final es correcto. Para cualquier perfil en $R$, al minimizar (N4) sobre listas con exactamente una clase por $h$, $J$ se minimiza residuo a residuo. Se comparan, tras añadir $\rho$, los mínimos en $D$ de $W$ y de $w_R+\sum_h\min_z C_h(z)/h$. La comparación es uniforme en $R$ y subsiste al minimizar sobre él. Si el primer mínimo fuera eventualmente $\ge d_*>0$, toda cobertura con corte fijo $c<0{,}368$ pagaría al menos $1+d_*$ de capacidad por sitio. Esta vale $\log(1/c)+o(1)$ por §2.1 y el redondeo $O(\pi(n)/n)$. Como $1/e<0{,}368$ por la serie de $e$ hasta grado ocho, la monotonía de los cortes daría $\limsup\varepsilon_n\le \exp(-1-d_*)$. No se ha establecido el antecedente.
* Para los cuatro ensayos de §3.4 de la fuente bastaría exhibir, con masa recíproca separada de cero, primos sin una primera clase común en todo perfil que pudiera tener $U_1\to0$. El máximo de §4.3 contradice tal ausencia bajo esa hipótesis. Es una condición suficiente aún abierta, no una consecuencia de la media de 39 opciones.

## 6. Fuentes, controles y relevo

### 6.1. Cobertura y huellas

Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo y las siete fuentes completas de B-221, incluyendo el control de lectura_anclaje. Consulté los relevos, la ficha y su reserva, el diario y los intentos pertinentes. En antecedentes fuera de esa ficha reconstruí las pruebas usadas de B-72 §1, B-75 (4), B-192 §3.1, B-196 §§1 y 7, B-208 §§3.3, 5.1 y 5.3, el §6.3 de su revisor y B-204 §2. Para la nota adicional usé B-204 §§4 y 6 y el examen de B-207 §§1–6, distinguiendo las ampliaciones de aquel revisor. La lectura de los otros antecedentes es selectiva. Los insumos de criba son el cuadrado de Selberg y el argumento por variación y Parseval de la gran criba. No se requiere aquí el levantamiento de rectángulos ni estimaciones externas de caracteres. No consulté artículos externos.

Cotejé los SHA-256 de las entradas en la copia. Las primeras siete líneas corresponden a B-221.

~~~text
f754660c6a35c1e244e9d094ba008bc4f9ab059f3e9776c81e919576bd81c075  research/reviews/anclaje_bloques/nota.md
8ed10916e62f4cad1cc7e59598b8104973255d4d484bcbb3128e291124c72557  research/reviews/anclaje_bloques/control.py
2bbe9c1e0f7c8f0e18787cbf61960b7149585fa4322f9c8727cccfacbdd1292a  research/reviews/anclaje_bloques/informe.md
df07692677eecffc6153be936e5c002997914af91849afda73a493cca85e7780  research/reviews/anclaje_bloques/alcance.md
918bff572c30394a98b89e3dd3e07305762569d0ac71fd1212a69fe8807de162  research/reviews/equilibrio/traslados.md
c11f20d0d44524638585c8ea060ada13771f44c4fc90e0146f7ef1e7b60b66eb  research/reviews/equilibrio/informe.md
d739e082dd046299eb98e491f9b9b0e39a29ee0a2f8a8b82b563dbe1330e579c  research/packets/una_opcion/alcance.md
74684478cf680e8bd5b7753656765eed80c696ceabcf6aa90227fa52e1b3ebb4  research/reviews/equilibrio/alcance.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9  research/packets/universales/informe.md
663f71d22ecf5940824cf15da5acbfe060d08c1a340eb8d2305ee3dc8716f2b4  research/packets/estrellas_criticas/informe.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
896e291c3d65af45d84cea26b0ac9506319e83f2e4f1e25fca778df82baa4035  research/packets/una_opcion/informe.md
8f707bfd854d9b0e8654c66cfd9abcae9892994e778d19801f43446fc7790759  research/reviews/una_opcion/informe.md
ec8c9c9028ae6dbe8a09f4d385aa17ebbb62fcf77b87f887bb0ea769737dedf9  research/reviews/entera_cuarta/informe.md
bf4eb0aef9c8d76b2d0c9afe20f06a75db40cdb8dba1f180513541689b8ba4ac  research/reviews/frontera_entera/informe.md
4e44542ff64c034d10f249224b513b4aed0965bd7403c83cb1c7a836904b2836  research/reviews/frontera_entera/alcance.md
e807717c56cb266e746336a3656bb20e37ac7a789114aae7600d0071c459659c  research/packets/una_opcion/verificar.py
c217d6e64e6e4114e755888e3410e5be53891bda6939ffac340aeb3216ce9c58  research/reviews/una_opcion/control.py
c54e9328ca21050190a3b95a4817aaf0351e788ddc6f5f29bd34080ac3456fb2  research/reviews/equilibrio/control.py
f2642f4d879f6eefc658998ddd05d2498b4d418e5332de41bfb204d1b5a888b2  research/reviews/entera_cuarta/control.py
94be90cdf573d68908ded7b9b340f73b8232e39f9d0cbd3c7d5e34a0c0c3ed36  research/reviews/frontera_entera/control.py
988fd52fe0ccdb86a9c441c95c1d6e017d42b87dd3011870a2c1e37f0f58e208  docs/STATE.md
48ef97609cab641c9cdcb35f34cd265ed7518eb5d2bd3dfe801c84cc5a4c4629  docs/research/priority-state.json
5c08d99c8eac353946cfdfd5f81966e74d3a5f535f8a3b666bb8d3bd2df32238  tools/verification/packet_gate.py
7cf00230242d94ed66c06ae4c43d780f552eca90ce040c1b84933be84033a7ed  tools/check_public.py
17c3c3ffebe5fca6f0e2c69cda0b0ee3992998f5408e17a2232b6ed14e98b600  research/reviews/lectura_global/control.py
9868ffa1616dc16d3aa8cea481093034b581424bf950cadd55333b01d836b546  research/reviews/lectura_global/nota.md
~~~

### 6.2. Ejecuciones

Desde la raíz de la copia en Linux x86_64, Python 3.12.14 y Git 2.56.1, ejecuté cada programa en los dos modos y comparé códigos, canal de errores, bytes de salida y sus SHA-256. El siguiente bloque reproduce las ejecuciones y los controles de cierre.

~~~sh
for f in research/packets/una_opcion/verificar.py research/reviews/una_opcion/control.py \
         research/reviews/equilibrio/control.py research/reviews/anclaje_bloques/control.py \
         research/reviews/entera_cuarta/control.py research/reviews/frontera_entera/control.py \
         research/reviews/lectura_global/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
d=research/reviews/lectura_global
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$d/control.py"
git diff --check
for f in "$d"/*; do git --no-optional-locks diff --no-index --check /dev/null "$f"; done
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

En cada grupo se obtuvieron 0, 0, 10 y 10. Los dos modos coincidieron byte por byte y todos los canales de error quedaron vacíos. Para cada programa doy primero la huella de la salida positiva y después la de la falsación.

~~~text
a41ee980f719744c8457c68f69b37b64e21f812f78f40a43e038a1b0c506a80d  una_opcion
455f6f58f1b53da133f196db6f382b49917d4df4174970be1787a6be55acd33c  una_opcion
7eb8d6963528426b67d26c59d0c1a313b350bb8481a234ec0e941b55c7934413  revisión una_opcion
db6f39edce380036050f1a4a4352893f22435f28762f42527778f1f4ea1c56e6  revisión una_opcion
ab60d1b7c5d10eefbe8e212c66266d47b45b66ac3ec40148bb6407a2be2baa98  equilibrio
fdb953445ac52b812f69ee6e4c9a0d2d9e11d14efa44395c5dd635f7a986470f  equilibrio
6ff504f6ec9c30a47cf76183b506fabe2cdd632769e5cbf2cd58fc8f353e35c1  anclaje_bloques
ae5b1a000ff8ca2fcfd57e4969a733eb9e10eac55462b790799995fdeb04af9c  anclaje_bloques
0e4c92d7bb4a1477a9c85e51a9189778834b4c98fe2aff65cb6c2d5610528e85  entera_cuarta
885f6b8e8b0474d681560cfa52d49eb3482af1207ab0351c240ecefb9fd58093  entera_cuarta
4ff336637c887cc2a4bf939f1b206309fa79edd09ab8a0e3287374dacb680077  frontera_entera
aabb1e10d8cf910ccf8a719f74c0e24f1a50b428407de7ab6b7e2455a1e7a17d  frontera_entera
2e29e069470a7d179b0d5579ff36887f49c0a2efa6509a7487895b14108599ce  lectura_global
cf6333cbcf1564a45794c1d9c51fb536063cf4eb1dc9a0306537eab83f6992a4  lectura_global
~~~

El control de lectura_anclaje reprodujo las 678 clases de criba, 64.389 consultas de bloque y 42.900 consultas de anclaje, con las dos cifras de la media. La mutación detecta el origen desplazado al consultar la clase 4327 en el bloque 2. Las otras cinco falsaciones previas detectaron el levantamiento fuera de margen, el cupo imposible, el pago insuficiente del anclaje, la penalización entera reducida y la terna repetida. Son controles finitos.

### 6.3. Control independiente

El [programa](control.py) produjo las siguientes salidas. En la primera se abrevia solo la tabla de cifras, dada en §4.3 y en §§2.3–2.4 de la nota adicional.

~~~text
CONTROL_OK listas (76, 312, 37368, 151838, 792, 9, 30) tramo (129, 7, 226849, 16, 25026, 3, 4) frecuencias (92573542, 11, 24017, 116, 5, 1584) criba (376, 187, 189) sitios (125, 1442, 5383, 3, 1108, 884, 10, 1712) pesos (83, 2710, 43490) cifras [...]
VIOLATION: diagonal de N6 tamaños [53] desfase -328172/53
~~~

* En $n=6311$ y tres perfiles, uno minimizante, contrasté 76 combinaciones de listas y parámetros con $a=0,\beta/s,1/2,7/3$. Las listas incluyen masa cero, una clase propia por primo, todos los residuos de uno o varios primos, masa total tres y clases adicionales elegidas con cortes adaptativos. Una segunda cuenta de parejas usa el primer representante común para obtener $\omega$ con signo. La mutación sustituye $k_h^2$ por $k_h$. Con $k_{53}=53$ la diferencia detectada es $-6311(52/53)$, también en el modo optimizado.
* Verifiqué 312 cortes en la descomposición diádica, incluidos un solo grupo y extremos en el mismo grupo. En 37.368 consultas con $P,Q$ y dos referencias, y 151.838 con el primo correspondiente omitido, se evaluó el máximo dentro de cada residuo. En los 30 grupos de prueba el máximo con un corte común fue estrictamente menor que la suma de los máximos individuales. Se omitía peso positivo de las colas en 792 casos. En las nueve comparaciones por primo y perfil la suma de mínimos separados por ancla fue estrictamente menor que el mínimo conjunto.
* En $Y=9001$, $B=5$ reservé 129 testigos para dos clases en todo el tramo y otras dos en subconjuntos distintos de bloques. Probé las siete elecciones admisibles de $J$ y 226.849 consultas, con 16 marcas. En 25.026 pares $(h,z)$ el precio variaba con $J$. En el ensayo de la nota adicional con límite común de soporte, el máximo de marcas con $J$ fijo fue tres y la unión adaptativa tuvo cuatro. La prueba ponderada pasó en cada una.
* El muestreo dio energía 92.573.542, ocupación máxima 11 y 24.017 centros, con 116 casos de $r=1$, cinco de $\beta=0$ y 1.584 grupos de $k$ con varios denominadores. Se probaron representantes que atraviesan el origen. En la criba de extremos racionales y módulos $1,2,6,8,15,30,49,77$ se observaron 187 errores positivos y 189 negativos en la suma de cuadrados.
* Para los modelos separados de la nota adicional usé $n=2430$, primos $11,13,17,19,23$ y $2,2,4,5,4$ activas respectivamente. En 125 sitios evalué todos los polinomios de grado a lo sumo dos sobre cinco elementos. Tras restringir a las etiquetas indicadas, cada pareja activa figura cinco veces y ninguna terna se repite. La versión entera completa los colores codiciosamente en esta miniatura. Hubo 1.442 asignaciones en sitios múltiples, 5.383 exclusiones de color sumadas y al menos tres plazas residuales por pareja activa e inactiva. Se conservaron las 1.108 cuotas de pareja exigidas del intervalo, de ellas 884 mixtas. Las diez ternas de propias cero aparecen en el modelo, ninguna en el intervalo. Cambian 1.712 recuentos de parejas de dos inactivas. En la versión ponderada se verificaron las 83 marginales, 2.710 parejas y 43.490 ternas agrupando inactivas equiprobables. Las miniaturas contrastan identidades y mecanismos de fallo. No certifican por cálculo la concentración asintótica ni la optimalidad de los límites.

El examen estático devolvió cero errores y cero avisos. Al revisar los archivos nuevos se retiraron líneas vacías finales. La comprobación de diferencias quedó sin diagnósticos, con código 0 en el árbol y 1 al comparar cada archivo nuevo con el vacío. El control público de la copia devolvió «2063 archivos, 383 módulos, 209 lemas y objetivos, 79 investigaciones y 5 reservas. Control local OK.». No ejecuté Lean, no integré cambios ni modifiqué el catálogo.

### 6.4. Cotejo y relevo

A las 20:40 UTC la referencia local main era 7dd298c41ed20ca07c1b9785a175c598c7cb688e en 58/8/96. Cotejé en base, copia y esa referencia las siete fichas B-196, B-204, B-207, B-208, B-214, B-216 y B-221, sus ocho relevos existentes y las 40 rutas de fuentes y evidencias incluidas las lecturas adicionales de B-72, B-75 y B-192. Sin cambios en esas fichas, relevos o archivos. La reserva de B-221 coincide en copia y main. La copia permanece en 56/8/91.

**Relevo.** Recomiendo aceptar (N1)–(N9) y las conclusiones de §§1–3 con las dos precisiones de §§4.3 y 5. La masa de 1–39 opciones es recíproca. Para garantizar la propia mediante esta prueba basta un umbral fijo positivo o uno que domine al error. La ausencia de una deducción para el promedio de una sola fila deja abierto ese promedio. La [nota adicional](nota.md) queda para otra revisión. El primer paso pendiente para mejorar el #688 es explotar los orígenes y pasos prescritos de las parejas al exigir el mismo primer residuo frente a los cuatro cortes. Este dictamen no mejora la cota $1/e$.
