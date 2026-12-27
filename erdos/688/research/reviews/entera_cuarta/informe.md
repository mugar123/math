# B-204 · La cuarta clase y el soporte de las ternas

Codex, revisión matemática independiente de `lectura_entera`, 26 de diciembre de 2026. Reviso los [§§5–6 de B-201](../todos_residuos/informe.md) de `todos_residuos`, que amplían el [trabajo de B-196](../../packets/choque_entre_bandas/informe.md) de `choque_entre_bandas`. Uso su numeración (16)–(22).

## 1. Pregunta y alcance

Rama `r20/lectura_entera`, base `8ec808bfcb5dcf9ca166417e96e60db54d9934d9`, copia `6f10a3b862465bd7fd79981361f3207955817de0`, versiones **44/6/74**. La reserva de revisor `418bd67c729c439c68e8d9bb86c649ea6fd8ce2337fa5c9bdb193a56e1d73654` ya consta en esta copia. Al comenzar, `main` local coincidía con ella y no había remoto.

Mi primer ensayo es reconstruir (21) con todos los restos y tratar de invalidar el óptimo en el parámetro libre. Para la afirmación de optimalidad busco una probabilidad negativa, una pareja de residuos que pierda independencia o una terna que incumpla la cota declarada. Cierro el examen al decidir las cifras de la cuarta clase, las masas de opciones y los ejemplos, distinguiendo lo que aún requiere excluir la tercera o la primera para el #688.

**Dictamen favorable para los §§5–6 de B-201.** Confirmo (19)–(22), las dos masas de §6.2 y la optimalidad asintótica de las dos constantes límite en particiones uniformes independientes por parejas. El §5.2 se limita a estas parejas. Su ejemplo infringe incluso la cota superior de una terna. Los ejemplos de §§5.1 y 6.3 cumplen esa cota, pero no la dicotomía aritmética. Los apartados 2–5 de este dictamen justifican la lectura. El §6 contiene una ampliación propia, separada y pendiente de otra revisión.

En $I=[1,n]\cap\mathbb Z$, $E=n^{-1}\sum_I$, tomo las bandas de primos
$$
 A=(n^u,n^a],\quad T=(n^a,n^v],\quad 1/e<u<a<v<1/2
$$
con exponentes fijos. Pongo $s=\sum_A1/p$, $b=\sum_T1/q$ y $\rho=n^{2v-1}+n^{-u}$. Hay **una** clase elegida por cada primo inferior y $X_{q,z}$ indica un residuo alto. Para cualquier familia $J$ de clases distintas, $D_J$ cuenta incidencias, $U_J=1_{D_J>0}$, $g_J=D_J-U_J$, $w_J=E g_J$ y $C(J)=E D_J(D_J-1)$. Escribo $w=w_A$, $\mu=E U_A$. Los valores $u_{q,z}=q E X_{q,z}U_A$ se ordenan de menor a mayor por cada $q$, contando residuos distintos en los empates. Conservo la notación de la fuente
$$
 U_i=\sum_{q\in T}u_{q,(i)}/q,\qquad M_0=U_1.
$$
No se divide por $b$. Una lista auxiliar $B$ con $k_q$ clases por $q$ cuesta $M_B=E U_A D_B$. Las asignaciones del problema siguen usando una clase por primo. Todos los errores de las desigualdades son uniformes en esas asignaciones y en las listas del tamaño indicado, incluso elegidas después de observar $A$.

Para las masas recupero el argumento de [B-72 §1](../../packets/adversaria/informe.md). Cada potencia prima $p^j\in(m,2m]$ aporta al menos $\log p$ a $\log\binom{2m}m$, con las demás contribuciones no negativas por las diferencias de pisos. Sumar en intervalos diádicos da $\sum_{d\le x}\Lambda(d)=O(x)$, donde $\Lambda(p^j)=\log p$ y $\Lambda$ es cero en el resto. Así, en $\log(\lfloor x\rfloor!)=\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor$ los pisos cuestan $O(x)$. Por la integral del logaritmo y $\sum_{m\ge2}\log(m)/(m(m-1))<\infty$ para retirar las potencias de grado mayor, queda $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Sumación parcial contra $1/\log x$ da $s=s_0+O(1/\log n)$, $b=b_0+O(1/\log n)$ con $s_0=\log(a/u)$ y $b_0=\log(v/a)$. Para errores de potencia se usan $s,b$ finitos.

## 2. Reconstrucción de (20)–(22)

Sea $B$ cualquier selección con $0\le k_q\le4$. Pongo $\beta=\sum k_q/q$, $d=\sum(k_q/q)^2$, $d_A=\sum_A1/p^2$, $N_B=\sum k_q$, $N_A=|A|$, $c=s+\beta$ y $\delta=c-1$. En cada punto pongo $D_A=l$, $D_B=m$, $g=(l-1)_+$ y $F=(l+m-1)_+-g$. Con $\alpha\ge0$ defino
$$
 r=m(m-1)+\alpha^2l(l-1)-2\alpha lm,\qquad
 L=(F-\alpha g)^2-F+(\alpha+1/4)g .
$$

Si $l=0$, $F=(m-1)_+$. Si $l>0$, $F=m$ y $g=l-1$. En ambos casos
$$
 (F-\alpha g)^2+F+\alpha^2g=2(1+\alpha)1_{l>0}m+r .
$$
Se recupera (16) al promediar, pues $E F=w_B+E U_AU_B$. Si $g=0$, $L=F(F-1)\ge0$ por integralidad. Si $g\ge1$, $L=(F-\alpha g-1/2)^2+(g-1)/4\ge0$. Es (20) y el coeficiente $1/4$ no se puede rebajar uniformemente. Hay igualdad con $(l,m,\alpha)=(2,1,1/2)$.

Para comprobar el doble uso de $E F$ y el signo de cada corrección, sean $z=E1_{l+m=0}$, $\xi=E(l+m)-c$, $\omega=E r-(\beta-\alpha s)^2+d+\alpha^2d_A$. Se tiene $E F=\delta+\xi+z-w$ exactamente. Sustituyendo el cuadrado por $F-(\alpha+1/4)g+L$ obtengo
$$
\begin{aligned}
 2(1+\alpha)M_B
 ={}&2\delta+(\alpha^2-\alpha-9/4)w-(\beta-\alpha s)^2\\
    &+2z+E L+d+\alpha^2d_A+2\xi-\omega. \tag{A}
\end{aligned}
$$
La media de una clase difiere de $1/p$ en a lo sumo $1/n$. Dos de primos distintos fijan una clase módulo su producto con el mismo error. Las del mismo primo son disjuntas y en $C(B)$ tampoco entran los términos de una clase consigo misma. Así, al comparar con $\beta^2$, se restan $k_q^2/q^2$ por cada primo, incluidos los $k_q$ términos idénticos y los $k_q(k_q-1)$ restantes. El signo del término mixto exige conservar su error por valor absoluto. Esto prueba (17) y
$$
 |\xi|\le (N_A+N_B)/n,\qquad |\omega|\le (N_B+\alpha N_A)^2/n .
$$
Para $\alpha$ acotado las dos correcciones son $O(n^{2v-1})$. Suprimir $2z+E L+d+\alpha^2 d_A$ da (21), incluso con este error. En particiones uniformes independientes por parejas $\xi=\omega=0$.

Para las cifras fijo aquí y en §3 los exponentes $(0{,}368,0{,}390,0{,}499)$. Al escribir $x=1+\alpha$, $H_c=\sqrt{1+\delta^2}$, el término en (21) sin $w$ ni error, dividido por $2x$, es
$$
 sc-\frac{xs^2+H_c^2/x}{2}
 =s(c-H_c)-\frac{(xs-H_c)^2}{2x}.
$$
Se **maximiza** en $x=H_c/s$. Esto optimiza la expresión después de omitir $w$. La omisión es válida en ese punto, pues $s\to s_0<1/4$ implica $\alpha>3$ eventualmente y entonces $\alpha^2-\alpha-9/4>0$. El parámetro permanece acotado uniformemente para $0\le\beta\le4b$, incluso en la lista vacía. Esto da (22). El miembro principal es positivo exactamente cuando $c>1$ porque $c^2-H_c^2=2(c-1)$.

## 3. Conversión a la cuarta clase y a masa

En las cuatro primeras clases de cada primo $\beta=4b$, $c=s+4b$ y $M_B=\sum_{i=1}^4 U_i\le jM_0+(4-j)U_4$ para $j=0,1$. En particular
$$
 U_4\ge\frac{s(c-H_c)-jM_0}{4-j}-O(\rho).
$$
Para el umbral $s/100$, sea $y$ la masa recíproca de primos con al menos cuatro opciones. Con $k=4-j$ elijo cuatro allí y $j$ en el resto, siempre por orden. Entonces $\beta=jb+ky$ y $M_B\le jM_0+ksy/100$. Al dividir por $s$ se requiere
$$
 f_j(y)=c-H_c-ky/100\le jM_0/s+O(\rho),\qquad c=s+jb+ky .
$$
Para $0\le y\le b$, $f_j'(y)/k=0{,}99-(c-1)/H_c>0$ pues $c\le s+4b<1{,}044$ eventualmente. La raíz límite en la variable $t=b_0-y$ determina una **cota inferior** para $b-y$. Escribo $c_0=s_0+4b_0$. Con $s,b$ sustituidos por $s_0,b_0$ solo al tomar los límites, el [control](control.py) da los intervalos abiertos siguientes.

| $j$ | $s_0(c_0-H_{c_0})/(4-j)$ | Raíz de $f_j(b_0-t)$ |
|---|---|---|
| 0 | $(0{,}00062328634241863,\ 0{,}00062328634241864)$ | $(0{,}00858513914938,\ 0{,}00858513914939)$ |
| 1 | $(0{,}00083104845655817,\ 0{,}00083104845655818)$ | $(0{,}01228370201007,\ 0{,}01228370201008)$ |

Para $\log x$ uso $r=(x-1)/(x+1)$ y los 22 primeros términos de $2\sum_{m\ge0}r^{2m+1}/(2m+1)$, con cola acotada por $2r^{45}/(45(1-r^2))$. Comparo cuadrados de cantidades positivas, evitando redondear las raíces. El control verifica además $1/e<0{,}368$ con la serie de $e$ hasta grado ocho y $1<c_0<1{,}044$, $4b_0<1$, $16<H_{c_0}/s_0-1<17$.

Hay margen fijo sobre las cifras de la fuente. Para todo $n$ suficientemente grande y todo perfil, $U_4>0{,}00062328$ y la masa con a lo sumo tres opciones supera $0{,}00858513$. En cualquier sucesión con $M_0\to0$, eventualmente $U_4>0{,}00083104$ y la masa con **una a tres** opciones supera $0{,}01228370$. En este último paso he restado la masa sin opciones, acotada por $100M_0/s=o(1)$. La segunda fila no da por sí sola el umbral incondicional.

## 4. Contraste de las particiones de B-201

### 4.1. Tres clases y cuatro clases

Doy una comprobación conjunta de §§5.1 y 6.3. Una etiqueta es un residuo activo $e$ de un primo $p(e)$ y $h_e=1/p(e)$. Hay una etiqueta por primo inferior y $k$ por primo superior. Cada primo puede activar a lo sumo una. Uso $c=\sum h_e=s+kb$ y $H=\sum\lambda_e h_e$, donde $\lambda_e$ es la tasa de la etiqueta.

* Para $k=3$ valen todas las bandas fijas de §1. Tomo $\lambda_e=1$. Entonces $H=c$ y $s_0+3b_0<3\log(v/u)<3(1-\log 2)<0{,}92056$. En las bandas de §3 incluso $s_0+3b_0<0{,}79745$. Por ello el presupuesto de pesos de §3 de B-201 no llega a uno con tres clases y pesos en $[0,1]$.
* Para $k=4$ uso las bandas de §3 de este dictamen. Fijo $j=0$ o $1$. Las inferiores y las $j$ primeras altas por primo tienen tasa uno. En las demás tomo $\lambda=(H_c-s-jb)/((4-j)b)$, luego $H=H_c$. Como $0<c-H_c<c-1<0{,}044$ y $(4-j)b>0{,}7$ eventualmente, $0{,}9<\lambda<1$.

Sea $\epsilon=n^{-(3u-1)/2}$. En un suceso de masa $\epsilon^2$ cada primo elige entre sus activas con probabilidades $\lambda_e h_e/\epsilon$ por etiqueta y el estado sin activas con la masa restante. La suma por primo es $\le4n^{-u}/\epsilon=o(1)$ porque $0<(3u-1)/2<u$. Se usa independencia entre primos en este suceso. Fuera hay resultados con exactamente dos activas de primos diferentes, de masa absoluta $h_e h_f(1-\lambda_e\lambda_f)$ por pareja no ordenada. Son nulos para $k=3$. Para el resultado con una sola activa $e$, la masa necesaria después de restar sus parejas es
$$
 h_e\left[1-\epsilon\lambda_e-\sum_{p(f)\ne p(e)}h_f(1-\lambda_e\lambda_f)\right]
 \ \ge\ h_e[1-c+\lambda_e(H-\epsilon)].
$$
Esta cota sustrae también las parejas prohibidas. Es positiva en ambos casos. Para comprobar cuánto queda libre pongo $h_p^*=\sum_{p(e)=p}h_e$, $\ell_p=\sum_{p(e)=p}\lambda_e h_e$ y $D_0=\sum_p((h_p^*)^2-\ell_p^2)$. El total de parejas exteriores es
$$
 P_2=\tfrac12(c^2-H^2-D_0).
$$
Se excluye el cuadrado completo dentro de cada primo. Como $0\le D_0\le4cn^{-u}$, en $k=4$ se tiene $P_2=c-1-D_0/2$ y la masa aún libre es
$$
 1-\epsilon^2-c+\epsilon H+P_2=\epsilon H-\epsilon^2-D_0/2>0 .
$$
En $k=3$ la masa libre es $1-\epsilon^2-(1-\epsilon)c>0$. Se asigna al vacío.

La masa de $e$ es exactamente $h_e$, y dos activas de primos distintos se encuentran con masa $\lambda_e\lambda_f h_e h_f+h_e h_f(1-\lambda_e\lambda_f)=h_e h_f$. Las probabilidades de activa y estado sin activas, y de dos estados sin activas, quedan determinadas por diferencia. Por ejemplo, para un primo $r\ne p(e)$ se obtiene $h_e(1-h_r^*)$. Al repartir cada estado sin activas uniformemente entre sus demás residuos con aleatoriedad nueva independiente, cada residuo de $r$ pesa $1/r$ y toda pareja de residuos de primos distintos pesa $1/(pr)$. Esto comprueba las **particiones completas**. Las funciones centradas de primos distintos son ortogonales. En particular, aplicar la desigualdad de Bessel a las proyecciones de $U_A-\mu$ sobre las funciones centradas de cada primo da (R1) sin borde, al descontar en cada primo inferior al menos $(1-\mu)^2/(p-1)$ por Cauchy sobre los demás residuos.

Dentro del suceso reservado la probabilidad condicional de la unión inferior es $P=1-\prod_A(1-h_p^*/\epsilon)$. Dos inferiores nunca forman una pareja exterior. De ahí
$$
 \mu=s(1-\epsilon)+\epsilon^2P,\qquad
 u_e=s(1-\lambda_e)+\epsilon\lambda_e P
$$
para cada activa alta $e$. La segunda fórmula suma las parejas con una inferior y la coincidencia dentro del suceso reservado, sin multiplicar esta última por el grado inferior. Como $\epsilon P<s$ eventualmente, la tasa mayor da coste menor. Los residuos inactivos de cada $q$ cuestan $(q\mu-\sum_{p(e)=q}u_e)/(q-k)=s+o(1)$ uniformemente, mientras todas las activas cuestan $\le s/10+o(1)$.

Para $k=3$ resulta $U_3=b\epsilon P\to0$, también $M_0\to0$. Para $k=4$ resulta
$$
 U_4=b[s(1-\lambda)+\epsilon\lambda P]
     =\frac{s(c-H_c)}{4-j}+o(1),
$$
y con $j=1$ además $M_0=b\epsilon P\to0$. Como (A) se aplica en este modelo, esto alcanza los **límites** inferiores correspondientes, sin pretender igualdad de los umbrales decimales truncados ni alcanzar un mínimo finito. No se ha afirmado la optimalidad de las dos masas de §3.

Una terna de activas de primos distintos pesa exactamente $\lambda_e\lambda_f\lambda_g h_e h_f h_g/\epsilon$, positiva y $\le n^{-3u}/\epsilon=o(1/n)$. Para una terna con al menos una inactiva, las activas prescritas son a lo sumo dos, con probabilidad conjunta igual al producto. Condicionando en todos los estados de activación, cada inactiva prescrita cuesta a lo sumo $1/(p-4)\le2/p$. Así el total es $\le8n^{-3u}=o(1/n)$. Esta prueba usa la independencia de la aleatoriedad nueva, sin presuponer independencia triple.

### 4.2. Una sola opción en §5.2

El primo $q>n^{(a+v)/2}$ en $T$ existe para $n$ grande por la masa de esa subbanda. Sobre su etiqueta de masa $1/q$, el uso de una variable común $Y$ uniforme hace que para $p<h$ en $A$ la coincidencia de las dos inferiores cueste $1/(qh)$ en masa absoluta. Fuera, $m_{ph}=(1-p/q)/(ph)>0$ completa la pareja. El resultado individual de $p$ tiene masa al menos $(1-1/q-s)/p>0$. La ocupación total es a lo sumo $1/q+s<1$, pues las masas de pares exteriores se contarían dos veces al sumar marginales. Se completa el vacío y los residuos como en §4.1, tomando los demás primos altos independientes. Se recupera el producto en toda pareja y
$$
 \left(1-\frac{\max A}{q}\right)\sum_{p<h}\frac1{ph}
 \le\sum_{p<h}m_{ph}\le w\le\frac{C(A)}2=\frac{s^2-d_A}2 .
$$
Aquí $\max A/q\to0$, así que $w\to s_0^2/2>0$. La unión inferior condicional en la activa alta tiene masa $1/\min A$. Es menor que $\mu=s-w$ eventualmente. El resto de ese primo cuesta $(q\mu-1/\min A)/(q-1)>\mu$ y las demás particiones altas cuestan $\mu$. La lista para $\theta=1/(s\min A)$ consta exactamente de esa etiqueta y pesa $1/q$.

Este ejemplo **sí viola la cota superior de ternas**. La activa de $q$ con las de $p<h$ pesa $1/(qh)>1/n$ ya que $qh\le n^{v+a}<n$. El §5.2 solo exige independencia por parejas. No da el contraejemplo en los enteros para una lista de masa positiva pequeña.

## 5. Qué falta en los enteros

Para tres primos distintos $p,h,r$ del dominio y residuos $a_p,a_h,z$, sea $x_0\in[1,ph]$ el representante común de los dos primeros, $L=1+\lfloor(n-x_0)/(ph)\rfloor$. Entonces
$$
 nE X_{p,a_p}X_{h,a_h}X_{r,z}
 =1_{\{((z-x_0)(ph)^{-1}\bmod r)<L\}}, \tag{B}
$$
con resto en $[0,r-1]$. En efecto, los puntos comunes son $x_0+ph\,i$, $0\le i<L$, y $phr>n$ garantiza $L\le r$. Para toda la banda se tiene $L/r\to0$ uniformemente. La identidad tiene tres contenidos distintos.

1. Cada masa es exactamente cero o $1/n$. Bajo la mera cota por $1/n$, esto equivale a que la suma de cuadrados sobre $z$ sea la masa de la pareja dividida por $n$. Los §§5.1 y 6.3 de B-201 incumplen ya este requisito, incluso en las ternas activas. La razón entre los dos miembros del criterio cuadrático tiende a cero por las cotas uniformes de §4.1. Imponer la dicotomía a toda la partición requiere también redondear las masas de parejas, pues $1/(ph)$ solo es múltiplo de $1/n$ cuando $ph\mid n$.
2. El soporte en la tercera coordenada es una progresión de paso **prescrito** $ph\bmod r$, longitud $L$ y origen $x_0\bmod r$. Incluso una permutación que mantenga los $L$ pesos indivisibles puede perder (B).
3. El índice $i$ de un sitio común es el mismo al interrogar todos los terceros primos. Y para una etiqueta fijada de $r$ se usa el mismo $z$ contra todas las parejas. No se pueden escoger soportes o alineaciones por separado.

Así queda identificada una condición que separa los ejemplos originales de la aritmética. No concluyo que la sola indivisibilidad resuelva la tercera. En las bandas fijas $s+3b<1$ eventualmente y (22) pierde su signo positivo. Incluso una cota positiva para $U_3$ dejaría posible una opción barata en cada primo. En cambio $M_0$ es realizable minimizando primo a primo con $A$ fijo y $M_0\le E U_A D_T\le w_{A\cup T}$. Para la segunda desigualdad, en la unión inferior toda incidencia alta es redundante. Si $\liminf_n\min_{\mathcal A} M_0\ge d>0$, cada cobertura en un corte fijo $\xi<u$ necesitaría capacidad al menos $1+d-o(1)$. La capacidad es $\log(1/\xi)+o(1)$ por la masa de primos y un redondeo por primo, con $\pi(n)=O(n/\log n)$ al separar en $\sqrt n$ en §1. Excluir $\exp(-1-d)<\xi<u$ y usar monotonía daría $\limsup\varepsilon_n\le \exp(-1-d)$. El dictamen no demuestra ese antecedente.

## 6. Ampliación propia de lectura_entera, pendiente de otra revisión

### 6.1. La frontera de los cuatro costes

Para las bandas de §3 pongamos $S=s_0(c_0-H_{c_0})>0$. En el modelo de particiones completas uniformes e independientes por parejas, los vectores límite $(y_1,y_2,y_3,y_4)$ de los $U_i$ que son mínimos en el orden coordenada a coordenada forman exactamente el conjunto
$$
 0\le y_1\le y_2\le y_3\le y_4,\qquad \sum_i y_i=S .                \tag{C}
$$
La misma afirmación sigue siendo cierta si además se exige la cota $1/n$ para **toda** terna y el peso exacto $0$ o $1/n$ para las ternas de las etiquetas activas (la elegida abajo y las cuatro de menor coste arriba).

En efecto, la suma límite ha de ser al menos $S$ por (A) con las cuatro primeras. Cualquier vector de suma mayor domina al obtenido por reducir sus coordenadas en la misma proporción hasta suma $S$. Para realizar (C), en cada primo superior doy a su $i$-ésima etiqueta la tasa
$$
 \lambda_i=1-\frac{(c-H_c)y_i}{b S},\qquad c=s+4b .
$$
Se tiene $1\ge\lambda_1\ge\cdots\ge\lambda_4>0{,}8$ eventualmente por $c-H_c<0{,}044$ y $b>0{,}23$. Con todas las inferiores de tasa uno, $H=s+b\sum_i\lambda_i=H_c$. El cálculo de §4.1 sigue válido con $0{,}8$ en lugar de $0{,}9$, y da $U_i\to y_i$. Esto ya prueba la afirmación para particiones sin la dicotomía. Por ejemplo, si $U_3\to0$, el óptimo límite del cuarto coste en ese modelo es $S$. A continuación modifico la construcción para obtener la dicotomía en todas las ternas activas. Incluyo también el caso de tres activas por primo alto de §4.1, con tasas uno y $H=c=s+3b$.

### 6.2. Un conjunto de sitios sin ternas activas repetidas

Aquí cambio $\epsilon$ por $\eta=1/\log n$. Con la notación de §4.1, sean $N=\lfloor(1-\eta)n\eta^2\rfloor$ y $L=\lceil 10/\eta\rceil$. Construyo $N$ sitios de peso $1/n$, algunos vacíos. Escribo $a_e$ y $a_{ef}$ para los números de sitios de una etiqueta y de una pareja de etiquetas de primos distintos. Exijo a lo sumo una etiqueta por primo en cada sitio, grado $\le L$, ninguna terna repetida y simultáneamente
$$
 a_e\le2n\eta h_e,\qquad
 (1-2\eta)n\lambda_e\lambda_f h_e h_f
 \le a_{ef}\le(1-\eta/2)n\lambda_e\lambda_f h_e h_f .            \tag{D}
$$

En cada sitio propongo independientemente un conjunto de etiquetas con las probabilidades $\lambda_e h_e/\eta$ por etiqueta y elecciones independientes entre primos. Son admisibles pues $4n^{-u}/\eta=o(1)$. Si el grado excede $L$ o si se repite una terna de algún sitio anterior conservado, dejo el sitio vacío. Cuento por separado las propuestas originales, aun en esos sitios.

Para precisar la concentración usada aquí, si $X_i\in\{0,1\}$ y sus probabilidades condicionadas al pasado son $\le p$, para $t>0$ vale
$$
 E\exp(t\sum_{i=1}^N X_i)\le\exp(Np(e^t-1)).
$$
Basta condicionar sucesivamente y usar $1+x\le e^x$. Con probabilidades $\ge p$ vale el análogo para $t<0$. Por Markov con $t=\pm d/2$, $0<d\le1$, y $e^t\le1+t+t^2$, se acotan las desviaciones superior a $(1+d)Np$ e inferior a $(1-d)Np$ respectivamente por $\exp(-d^2Np/4)$.

Las medias originales individuales son $\asymp n\eta h_e$ y las de parejas $\asymp n h_e h_f\gg n^{1-2v}$. La cota superior con $d=\eta/3$ y unión sobre $O(n^{2v})$ elecciones da, con probabilidad $1-o(1)$, ambos topes superiores de (D) para las propuestas originales. En particular, en todo prefijo valen entonces los topes más holgados $2n\eta h_e$ y $2n h_e h_f$.

Fijemos una pareja $e,f$ y un pasado que cumple esos topes holgados. Condiciono a que el sitio nuevo proponga ambas etiquetas. Los otros primos siguen independientes. El grado propuesto $D$ satisface
$$
 P(D>L\mid e,f,\text{pasado})\le\exp(2+(\exp(1)-1)H/\eta-L)=o(\eta)
$$
por el momento exponencial a parámetro uno, donde $H<1{,}1$ eventualmente. Pongo $r=n^{-u}/\eta$. Las ternas antiguas que comparten cero, una o dos de las etiquetas fijadas cuestan en probabilidad condicional, por unión, a lo sumo
$$
 NL^3 r^3+2n\eta(h_e+h_f)L^2r^2+2n h_e h_f Lr
 =O(n^{1-3u}\eta^{-4})=o(\eta).
$$
Una etiqueta distinta del mismo primo que una fijada tiene probabilidad cero, lo que solo mejora esta cuenta. Así la probabilidad condicional de conservar la pareja es al menos
$$
 p_-=(1-\eta/8)\lambda_e\lambda_f h_e h_f/\eta^2
$$
para $n$ suficientemente grande en todos esos pasados.

Para aplicar la cota inferior sin condicionar las propuestas futuras a un suceso global, uso como indicador auxiliar el de pareja conservada mientras el pasado cumpla los topes holgados y el de pareja propuesta en caso contrario. En los dos casos la probabilidad condicional es $\ge p_-$. Con $d=\eta/3$ se cumple $(1-d)Np_-\ge(1-2\eta)n\lambda_e\lambda_f h_e h_f$ eventualmente, incluido el piso de $N$, pues $1/(n\eta^2)=o(\eta)$. La probabilidad total de fallo para las parejas es $O(n^{2v}\exp(-C\eta^2 n^{1-2v}))=o(1)$ para algún $C>0$. En el suceso de los topes originales todos los indicadores auxiliares son los reales. Existe por tanto una elección que cumple (D) y la unicidad de ternas. Se han usado los márgenes estrictos $3u>1$ y $2v<1$.

### 6.3. Completar las parejas en el espacio de probabilidad

Doy a cada pareja exterior de primos distintos peso $t_{ef}=h_e h_f-a_{ef}/n\ge0$, y a cada etiqueta aislada peso
$$
 h_e-a_e/n-\sum_{p(f)\ne p(e)}t_{ef}
 \ \ge\ h_e[1-2\eta-c+(1-2\eta)\lambda_e(H-\ell_{p(e)})].
$$
Esta expresión está separada de cero como fracción de $h_e$ pues $\ell_p\le4n^{-u}$, $c<1{,}044$, $\lambda_e>0{,}8$ y $H=H_c\ge1$ en el caso de cuatro. Para tres, $H=c$ y $\lambda_e=1$. Sea $P_2'$ la suma de los $t_{ef}$ no ordenados. Por el tope de (D), descontando los mismos primos como en §4.1,
$$
 P_2'\ge\frac{c^2-H^2}2+\frac{\eta H^2}4-O(n^{-u}).
$$
La masa empleada es $N/n+c-\sum_e a_e/n-P_2'$, a lo sumo
$$
 \eta^2+c-\frac{c^2-H^2}2-\frac{\eta H^2}4+O(n^{-u})<1 .
$$
Para cuatro, $c-(c^2-H^2)/2=1$ y el ahorro lineal en $\eta$ paga $\eta^2$ y la diagonal. Para tres sobra un margen fijo. Completo el vacío y los residuos inactivos como en §4.1. Así todas las parejas de las particiones son exactas, las ternas activas pesan cero o $1/n$ y las que contienen una inactiva siguen costando $\le8n^{-3u}$.

Por (D), $t_{ef}=h_e h_f(1-\lambda_e\lambda_f+O(\eta))$. En particular las parejas exteriores de inferiores cuestan en total $O(\eta)$ y los sitios iniciales contienen masa de incidencias inferiores $\le2\eta s$. Luego $\mu=s+O(\eta)$. En una activa alta $e$, el coste de los sitios iniciales es $\le2\eta$, y el de las parejas exteriores con inferiores es $s(1-\lambda_e)+O(\eta)$. En las inactivas de cada primo el coste es $s+o(1)$ por la media. Las activas siguen siendo las primeras. Ordenar sus costes modifica la aproximación uniforme a la lista ordenada de valores $s(1-\lambda_i)$ en a lo sumo el mismo error. Esto prueba (C) con las restricciones adicionales anunciadas, y $U_3\to0$ para la construcción de tres etiquetas.

### 6.4. Variante en exactamente $n$ sitios

Se puede conservar en cambio la dicotomía para **toda terna con al menos dos activas**, prescribiendo los tamaños de las clases y los de las parejas activas redondeados como en el intervalo. Esta variante ya no impone independencia exacta por parejas en las particiones completas. Para cada primo tomo tamaños enteros de residuos que suman $n$ y difieren de $n/p$ en a lo sumo uno. Para cada pareja activa de primos distintos prescribo un entero que difiera de $n/(ph)$ en a lo sumo uno. En particular caben los valores efectivamente obtenidos en $[1,n]$ con cualquier etiquetado de los residuos.

Uso los mismos $N$ sitios de §6.2, añado tantos sitios de cada pareja sola como falten hasta su recuento prescrito y luego tantos sitios individuales como falten en cada fila. Las cantidades son no negativas. En parejas, la holgura mínima en (D) frente a $nh_eh_f$ es al menos $\eta n^{1-2v}/2\to\infty$. En individuales, la holgura del §6.3 en unidades de sitio es $\gg n^{1-v}$ y el error por etiqueta es $O(n^v)$. En la masa total el redondeo cuesta $O(n^{2v-1})=o(\eta)$. Se completa hasta $n$ con sitios sin activación.

Queda repartir las inactivas. Los sitios con al menos dos activas son a lo sumo
$$
 N+nP_2'+O(n^{2v})
 \le n((c^2-H^2)/2+O(\eta))<n/10
$$
por la otra mitad de (D). Formo un grafo en que dos sitios son vecinos si comparten al menos dos activas. El grado máximo del grafo es $\le L^2(n^{1-2u}+1)=o(n^u)$, sumando los tamaños prescritos sobre las parejas de un sitio. Para cada primo $r$, coloreo los sitios de dos o más activas sin activa de $r$ con sus residuos inactivos. Evito el color de cada vecino ya coloreado y limito cada color a $\lfloor n/(4r)\rfloor$ usos en esta etapa. Hay a lo sumo $(0{,}4+o(1))r$ colores llenos, $o(r)$ prohibidos por vecinos y a lo sumo cuatro activos. La elección codiciosa es posible. Una terna repetida con dos activas y una inactiva contradiría el coloreado. Con tres activas quedó excluida desde el inicio.

Para controlar también el orden en cada primo alto $q$, quedan suficientes sitios con una sola activa inferior. En efecto suman al menos
$$
 n\left(s-s(c-H)-O(\eta+n^{2v-1})\right) > sn/2 ,
$$
al restar de las incidencias inferiores los sitios iniciales y las parejas exteriores que las tocan. Para estas últimas, las dos inferiores cuestan $O(\eta)$ en masa y las mixtas suman $s(c-H)+O(\eta)$. Reparto entre los colores inactivos de $q$ al menos $\lfloor sn/(3q)\rfloor$ de esos sitios por color. Están libres para $q$, hay capacidad por la cota previa de $n/(4q)$ usos y se emplean $\le sn/3$ sitios en este primo. Pueden reutilizarse en primos distintos. Completo las cuotas restantes arbitrariamente en los sitios de grado activo cero o uno. Los costes inactivos altos son $\ge s/3-o(1)$ y los activos son $\le s/5+o(1)$ por el cálculo de §6.3, con error adicional uniforme $O(n^{2v-1})$ tras multiplicar por $q$. Se alcanzan así los mismos vectores (C) y el mismo ejemplo de tercera, en el sentido de **existencia** para este conjunto de restricciones. No se usa esta variante para una minoración universal en ausencia de control de todas las parejas.

El §6.3 conserva las parejas exactas en un espacio ponderado. El §6.4 conserva las parejas activas redondeadas en $n$ sitios. No se deben combinar ambas listas de propiedades. En particular, en §6.4 no se controlan las ternas con menos de dos activas, ni los recuentos de parejas con alguna inactiva, ni la posición de las coincidencias exigida por (B). Ninguna construcción da clases aritméticas en un intervalo.

## 7. Fuentes, comprobaciones y relevo único

Leí íntegros las instrucciones, el estado, el obstáculo y el procedimiento de la copia, las cinco fuentes de la ficha B-204, el programa y recibo de autor de B-196 y el informe y control de su primer revisor `lectura_choque`. Revisé además los relevos de B-196 y B-201, el §1 de B-72 para las masas y la [construcción de la ronda 8](../../../concentracion/ronda8/campoTernas.md) como contraste. Esta última conserva ternas únicas de etiquetas y repara parejas de filas de igual tamaño. En §6 uso los primos y las multiplicidades de estas bandas. Consulté selectivamente el resto del catálogo, el diario, los intentos y los antecedentes. Las pruebas aquí empleadas no dependen de la estimación de caracteres de B-196 ni de insumos externos de otras vías.

Cotejé los SHA-256 de las cinco fuentes en la base y en la copia. Solo la reserva del lote distingue esos dos árboles. En la consulta posterior de `main` local `2e4486e197f1bd8406e4c42511717565a51ad994` con versiones **46/6/74**, no cambiaron las fichas, reservas, relevos o evidencias de B-196, B-201 y B-204. Los cambios de estado conciernen a B-198 y B-199. Mantuve la copia **44/6/74**. Registro las huellas SHA-256 de sus documentos de referencia, de las entradas y del control independiente.

~~~text
1fd3f22bc33c856da2987def8b528de723f4d8cec64782bfee01267dbf662099  docs/STATE.md
bf97e651de04ae60a968566fa32365f7a8d31199066c1ad66489213651f4ddaa  docs/research/priority-state.json
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
eb034661f5d54af55026be39667a01f17d839a91fc17a167a42cfcb7e93271eb  research/reviews/todos_residuos/informe.md
2c3d22e2a91355019cabc9e519e82174ae2df14658a850de23a58df20ddb8111  research/reviews/todos_residuos/control.py
8ed92acdc11035cbfe29098efc920a8f3dc949d998636718300015adb5f3fc4e  research/reviews/todos_residuos/alcance.md
25152754e7a7128370dc3824890bf58c7b48f07282d67b994e0f503d10892f77  research/packets/choque_entre_bandas/verificar.py
d33a2738429a722bf08f1ad4665bbe397fcae491785ee63214d7ba5efce2b41b  research/packets/choque_entre_bandas/gate0_receipt.json
08e086997a758272e7f88f880a99e0f2fc4bddbc32a5c08715cf11c75bc4ec2c  research/reviews/choque/informe.md
c26bd3356351aa2c416bda662f619ae87ea91cb7c5e6e30a34f8342d94ae8d31  research/reviews/choque/control.py
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
f2642f4d879f6eefc658998ddd05d2498b4d418e5332de41bfb204d1b5a888b2  research/reviews/entera_cuarta/control.py
~~~

Con Python 3.12.14 ejecuté estos comandos para `f` igual a cada uno de los cuatro programas anteriores.

~~~sh
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
~~~

Los cuatro dieron salidas idénticas byte por byte al cambiar de modo, sin texto de error estándar. Los controles ordinarios dieron `CONTROL_OK` y código 0, los fallos provocados `VIOLATION` y código 10.

| Programa | Bytes ordinarios | SHA-256 de la salida ordinaria | Falsación |
|---|---:|---|---|
| B-196 autor | 173 | `04006afd691268eedcde0d5064e01fc8d9b466f99e99a73f661028936e769b52` | Factores en $x=77$ |
| B-196 revisión | 275 | `5f4fc2fd945b8286ed8e06e2ebe422bfea5f72d3c467c6b72ee4eb8761d74907` | Diagonal errónea $2/361$ |
| B-201 | 265 | `8c7b18095aae5bb86f1cd79f31c56c3859a4cdcedd9246f55732376ee384341e` | Exceso $208/290521$ |
| B-204 | 404 | `0e4c92d7bb4a1477a9c85e51a9189778834b4c98fe2aff65cb6c2d5610528e85` | Omitir el $1/4$ de (20) |

En el control propio las dos salidas distintas fueron

~~~text
CONTROL_OK grados 1794 cotas [('0.00062328634241863', '0.00858513914938'), ('0.00083104845655817', '0.01228370201007')] perfiles 80 fila (53, 59, 67, 15) modelos [(4096, [8589, 280707], 10000), (12500, [8589, 280707], 9401), (12500, [8589, 280707], 9202), (12500, [8589, 280707], 8803), (12500, [8589, 280707], 7607), (12500, [8589, 280707], 9040)] anidada 1/403 discretos [(5, 312, 121), (7, 509, 201)]
VIOLATION: penalización de (20) 2 1 1/2 1/4 < 1/2
~~~

* En $n=45500$ los cortes por potencias enteras dan $A=\{53,59,61\}$ y 29 primos altos desde 67 hasta 211. Los 80 ensayos contrastan la identidad (A) y los restos en cuatro asignaciones, cinco selecciones y cuatro parámetros. Se comprueba (B) en los 15 puntos de la pareja de residuos uno de 53 y 59, y se desplaza su soporte módulo 67 para distinguir cardinalidad y posición.
* Las miniaturas algebraicas usan $n=1111$ y módulos $11,13,17,19,23,29,31$, con los dos primeros abajo. Sirven para las leyes finitas, fuera de las bandas fijas de §3. La zona reservada toma $\epsilon=1/2$. Se enumeran 4096 o 12500 estados de activación y se proyecta por inclusión y exclusión, agrupando solo los residuos equiprobables. Se contrastan las 8589 parejas y 280707 ternas de residuos por modelo. Las tasas se redondean en una malla de paso $10^{-4}$ con la masa total de parejas recalculada. Se ensayan los casos de §4 y tres vectores adicionales de §6.1. El ejemplo anidado da $1/403>1/1111$.
* Con los mismos módulos, dos construcciones discretas conservan los tamaños y las 121 o 201 parejas activas del intervalo. Se rechazan dos repeticiones de terna en cada una. Se comprueba el reparto de inactivas y la unicidad con al menos dos activas. La terna de residuos cero de 11, 13 y 17 aparece una vez, aunque $11\cdot13\cdot17>1111$ la hace imposible en el intervalo. Son pruebas de esos recuentos, sin simular la concentración asintótica de (D) ni las cuotas para el orden de costes de §6.4.

Desde la raíz de la copia ejecuté también

~~~sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/choque_entre_bandas --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/todos_residuos/control.py
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/entera_cuarta/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/entera_cuarta/control.py
git diff --no-index --check /dev/null research/reviews/entera_cuarta/informe.md
python3 -B tools/check_public.py
~~~

Los tres controles estáticos pasaron sin errores ni avisos. `git diff --check` no dio incidencias y las dos comparaciones directas de ficheros nuevos devolvieron 1 por diferencia sin diagnósticos de espacios. El control local dio «1938 archivos, 370 módulos, 190 lemas y objetivos, 63 investigaciones y 4 reservas. Control local OK.». Sin ejecución de Lean ni de la auditoría global. El cálculo finito contrasta la prueba escrita. La gestión del catálogo y la decisión de estado corresponden al orquestador.

**Relevo.** Considero correctos los §§5–6 de B-201 con los alcances de §§1–5 de este dictamen. Mi §6 queda separado. El primer paso que ensayaría en los enteros es fijar cada pareja inferior y representar los terceros aciertos por sus índices exactos de (B). Para contrastar tres opciones altas importa cuándo dos terceros primos distintos escogen el mismo índice y cómo se repite esa coincidencia entre filas usando siempre las mismas etiquetas. La sola cota superior por terna ya la admite el modelo de partida. La tercera y la primera clases en los enteros y ambas preguntas del #688 siguen abiertas.
