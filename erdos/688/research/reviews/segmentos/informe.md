# B-185 · Dictamen independiente sobre primer acierto, pesos y segmentos

Codex, lectura_segmentos, 26 de diciembre de 2026. Revisión de primer_libre sobre la base `1191949a01962bd67e77adfaac8651d4f5e1fd43` y la cabeza `51e44119ea6a306809b8ede0927fb99162f61296`, versiones 29/6/50. La única diferencia al recibir el encargo era la reserva en el catálogo, con clave `b82c49a45bc90c3759d141788c4eb1d76bef2abbf548f4f727e943ab153cc0e3`. Referencia local sin remoto.

**Planteamiento inicial.** Comprobar si, bajo (1), con un solo residuo por primo, todos los perfiles posteriores a las ofertas, todos los cortes comunes de las etiquetas y todas las particiones permitidas por §4 satisfacen (19) con un único error que tiende a cero en probabilidad. Comprobar también las mejoras por orden y por recortes de §§1–3, su aplicación numérica en el corte 9/25 y el límite de esas mejoras para el #688. Primer ensayo, deducir la variación a partir del peor defecto de (20) y reconstruir la estimación de ese defecto antes de la suma por bloques. Falsación, ensayar primeras etiquetas que cambian al recortar extremos, grados altos con un solo primer acierto, pesos distintos y elecciones que dependan de cada segmento. Cerrar al verificar las implicaciones por separado o aislar y corregir el primer paso inválido en cada una.

**Dictamen favorable como prueba escrita en el dominio declarado.** He leído íntegros el [informe de B-185](../../packets/primer_libre/informe.md), su [control](../../packets/primer_libre/verificar.py) y las trece fuentes enumeradas por el autor. Reconstruí las pruebas de (2)–(4), (7)–(9), incluida (8a), y (16)–(21), con los pasos auxiliares que se detallan abajo. No encuentro una implicación inválida en estas afirmaciones. En (17)–(18) se necesita la igualdad asintótica en la banda fija. (19)–(20) se prueban sin ella. El ejemplo de §3.3 del autor solo comprueba una obstrucción en un sistema de masas. En §§7–8 de este dictamen separo las propuestas nuevas que requieren otra revisión.

## 1. Enunciado que he revisado

En $I=\{1,\ldots,n\}$ uso $E$ para media uniforme y $X_{p,z}$ para la clase $z$ dentro de $I$. Se elige una clase por primo usado. Escribo $X_p$ para la elegida, $s_A=\sum_{p\in A}p^{-1}$ y $D_A=\sum_{p\in A}1_{X_p}$. En la franja completa $H$ usa primos $\le\sqrt n$ y $B,C$ usan primos de $(\sqrt n,n]$. En la banda fija se sustituye $\sqrt n$ por $n^a$ y el extremo superior de $B,C$ por $n^b$, con $1/2<a<b<1$ fijos. Los tres conjuntos son disjuntos.

Se revelan los menús $\mathcal M_p$ en un orden fijo. Se exige casi seguramente y para toda clase de cada primo en la banda fija
$$
 \mathbb P(z\in\mathcal M_p\mid\text{historia anterior})
 \le \beta_n(a,b)n/p^2,\qquad 0<\beta_n(a,b)\longrightarrow0
$$
con cota determinista. En la franja completa se exige esto en cada banda interior fija. Restringir el historial a una subbanda determinista conserva la cota por esperanza iterada. Se permiten menús vacíos y omisiones. Después de ver todas las ofertas se eligen $H,B,C$ y sus clases, libres en $H,B$ y ofrecidas en $C$. En particular $B$ puede usar clases ofrecidas. Los errores son uniformes para esas elecciones y las demás indicadas en cada fórmula, en probabilidad para cada sucesión admisible. No se toma un supremo sobre las velocidades de $\beta_n$.

Pongo $b_q=E1_{Y_0}1_{X_q}$ para $q\in B$. Abrevio $D=D_B$, $T=s_C$, $Y_0=\{D_H=0\}$, $Y_*=Y_0\cap\{D_C=0\}$, $v=E1_{Y_*}1_{D>0}$ y $h/n=E1_{Y_*}-v$. El primer acierto en $Y_0$ es siempre el menor primo de $C$ que acierta. Sus posiciones se denotan por $F(p)$ y $F(P)=\bigcup_{p\in P}F(p)$ para $P\subseteq C$. El orden de revelación no interviene en esta definición. Reservo
$$
 \Gamma=E1_{I\setminus Y_0}D,\quad
 \Delta=E1_{Y_*}(D-1)_+,\quad G=s_B-(1+T)v.
$$
El peso $W$ de §2 del autor es específico de los supervivientes finales. En el #688 el exceso de incidencias se computa para toda la asignación. Ofrecer sistemáticamente todas las clases contradice la hipótesis. Las cotas sobre $T$ no acotan el exponente general de Erdős ni resuelven sus dos preguntas.

## 2. Reconstrucción de las entradas

Por fila $|E1_{X_p}-1/p|\le1/n$. La cota elemental $\psi(x)\ll x$ se obtiene sumando sobre intervalos diádicos la contribución de las potencias primas en $(m,2m]$ a $\log\binom{2m}m$. Da $\pi(x)\ll x/\log x$. En $\log(\lfloor x\rfloor!)$ el error al cambiar los pisos de las contribuciones de las potencias por sus argumentos es $\le\psi(x)$ y las potencias propias cuestan $O(x)$ por sumabilidad de $\log j/(j(j-1))$. Así $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Por sumación parcial, en $(n^u,n^w]$ la masa es $\log(w/u)+O_u(1/\log n)$ para $0<u<w\le1$. En particular $ED=s_B+o(1)$ y $s_B+T\le\log 2+o(1)$.

### La criba global

Reconstruí (4) de [B-163](../../packets/poisson_altos/informe.md) usando solo el margen $a>1/2$. Sea $T_{p,z}f=pE1_{X_{p,z}}f$. Para $F(t)=\sum_{x\le n} f(x)e^{2\pi ixt}$ la ortogonalidad da
$$
 \sum_{p}\frac n{p^3}\sum_z|T_{p,z}f-Ef|^2
  =n^{-2}\sum_{p}\sum_{j=1}^{p-1}\frac n{p^2}|F(j/p)|^2 .
$$
En arcos centrados de longitud $\delta$, cada valor central del cuadrado se acota por su media más la integral de $2|FF'|$. Si la multiplicidad ponderada es $\le A$, Cauchy y Parseval dan para la suma ponderada la cota $A(\delta^{-1}+4\pi n)\sum_x f(x)^2$.

Para justificar $A\ll_a1$ con $\delta=1/n$, en cada $t$ uso una sola aproximación $(h,d)=1$, $d\le\sqrt n$, $\lambda_0=\max(d,n|dt-h|)\le2\sqrt n$ por el palomar. Levantando las frecuencias del arco, en $P<p\le2P$ se tiene $v_0=dj-hp\ne0$, $(v_0,d)=1$, $|v_0|\le4\lambda_0P/n$ y $|v_0-p(dt-h)|\le2dP/n$. Un $v_0$ fija la progresión coprima de paso $d$ y los índices caben en $N=\lceil4P/\lambda_0\rceil+2$ consecutivos. Si $\lambda_0=d$ basta el bloque entero. Se tiene $p>\sqrt N$ y $\log N\gg_a\log n$.

El número $m$ de primos $>\sqrt N$ en esa progresión es $\ll d N/(\varphi(d)\log(2N))$. En efecto, para cada módulo libre de cuadrados $r\le\sqrt N$ coprimo con $d$, se traslada por la raíz de la progresión módulo $r$. Cada índice de primo da suma de Ramanujan $\mu(r)$ por el resto chino. Cauchy da energía $\ge m^2/\varphi(r)$ en las frecuencias reducidas, y por separación $1/N$ la energía total es $\ll Nm$ por el argumento de arcos. La suma de $1/\varphi(r)$ domina la suma armónica de los coprimos con $d$ hasta $\sqrt N$ al agrupar por radical. Esta última es al menos $\varphi(d)/d$ veces la suma completa, separando la parte soportada en los primos de $d$.

Sumando primero los pesos por $P\ge |v_0|n/(4\lambda_0)$ se obtiene $\ll_a d/(\varphi(d)|v_0|\log n)$. Al sumar sobre $|v_0|\le n$ se cancela $d/\varphi(d)$, pues $(l,w)\mapsto lw$ es inyectiva para $l\mid d$, $(w,d)=1$ y $\sum_{l\mid d}1/l\ge d/(2\varphi(d))$ por el producto de $1-p^{-2}$. Esto justifica el control de arcos. La desigualdad resultante
$$
 \sum_p\frac n{p^3}\sum_z |T_{p,z}f-Ef|^2\ll_a Ef^2
$$
vale para cada función real común, aun elegida después de las ofertas. La cota constante por bloque, sumada directamente, no justificaría el paso (14) de B-185.

### La ley empleada

De (3) de B-163 se usa aquí solo el átomo cero de las dos coordenadas, esto es
$$
 E1_{Y_*}=e^{-T}E1_{Y_0}+o_{\mathbb P}(1).
$$
Verifiqué también cómo se llega a esa ley en la fuente. En un grupo $(n^u,n^w]$ de anchura $w-u<1-b$ la longitud de las palabras de §4.1 de B-163 da coste logarítmico $O_\eta(n^{b+w-1}\log^2(2n)/t)$ para $t\ge\eta$ hasta $n^{b+w-1}$. El exponente de control $n^{u-\kappa}/(2t)$ lo domina para $0<\kappa<1-b-w+u$. La supresión de la fila consultada permite muestrear con tope $n^{b+w-1}$. Una misma palabra aproxima las consultas del perfil y de su representante. La diferencia es $\le4(\eta/100)(t+y')$ para la consulta representativa $y'$, y las medias difieren en $\le\eta/16$. Una desviación $>t$ se transmite al umbral $t/2$ del representante. La clase propia adicional cuesta $O(\beta_n n^{1-2a})$ para $t<4$. Para $t\ge4$ solo es posible una desviación estricta positiva en el representante y reponer la fila la conserva. El mínimo del segundo momento en la fibra hace que el coste de cada lista sea $\ll_a\beta_n(1+M)/t^2$ con $M$ del perfil real. Sumar los niveles diádicos con peso $2t$ y tomar el propio $C$ como perfil da, con $M=ED_C^2$,
$$
 |M-(1+T)ED_C|\le o_{\mathbb P}(1)(1+M).
$$
El recuento usa parejas ordenadas. Absorber primero acota $M$ y luego da $M=T+T^2+o_{\mathbb P}(1)$, también en subgrupos elegidos al final.

Con $m$ grupos finos se deja un margen inicial de ancho $(b-a)/m^2$ en cada grupo. Para un grupo retenido que empieza en $n^u$ los supervivientes anteriores se describen con $O(n^w\log n)$ bits, $w<u$ fijo. La lista de discrepancias para cada máscara fija tiene coste $O_a(\beta_n/\eta^2)$ por la criba. La unión sobre máscaras en B-163 (9) es admisible por el margen. Si $d$ es el grado nuevo de masa $s$ se reemplaza el borrado en los supervivientes por la cuenta de sus incidencias con error $\le E d(d-1)=s^2+o_{\mathbb P}(1)$. Así se multiplica la masa anterior por $1-s$ salvo esos errores y el de (9). Para $m$ fijo los errores aleatorios se suman, $\sum s^2=O_a(1/m)+o_m(1)$ y reponer las franjas descartadas cuesta $O_a(1/m)+o_m(1)$. Esto basta para el átomo cero, también con un perfil bajo cualquiera en la hipótesis. A la franja completa se pasa por capacidad de los extremos. No hace falta extender allí el segundo momento. En §3 doy otro contraste del átomo cero por las dos caras de la consulta.

## 3. Núcleo, registros y comparación simultánea

Uso la notación de (5)–(6) del autor. Sean $L=\log(2n)$, $Q=n^b$, $P_i=2^{i-1}n^a<Q$ y $C_i=C\cap(P_i,\min(2P_i,Q)]$. Pongo $t_i=s_{C_i}$, $Y_1=Y_0$, $Y_{i+1}=Y_i\cap\{D_{C_i}=0\}$, $F_i=Y_i\setminus Y_{i+1}$, y $m$ el último índice. Las cotas $\beta_i$ de la hipótesis por bloque y las alturas $K_i\ge1$ no crecientes están prefijadas, $\lambda=\max_i\beta_i K_i>0$ tiende a cero. No se afirma simultaneidad sobre todas las sucesiones de alturas. Entonces
$$
 \ell=\tfrac12\min(L,\log(1/\lambda)),\quad
 \theta=\sqrt\ell/L,\quad \omega_i=\theta P_i/Q,\quad
 G_i(d)=\sum_{j=0}^{d-1}(1-\omega_i)^j,\quad f_i=\min(G_i,K_i).
$$
En particular $\ell\to\infty$, $1/\theta=o(L)$ y $\lambda e^\ell\le\sqrt\lambda$. Los $G_i,f_i$ no aumentan con $i$ y $1_{d>0}\le f_i(d)\le G_i(d)\le d$ para $n$ grande.

**Reconstrucción de (10).** Fijo $\eta\in(0,1/10)$ recíproco de un entero. Repito la inversión de [B-180](../../packets/primer_acierto/informe.md). Para $h_A(y)=\int_0^1e^{-Aty}\,dt$, $F(z)=1-h_A(1/(1-z))$ y $F_0=F(0)>1-1/A$, en el disco se tiene $|1-F|\le4/A$ por $\Re(1/(1-z))>1/2$. Aplicar Parseval a $(1-F)/F_0$ en radios crecientes a uno y omitir la constante prueba, con $q_d=[z^d]F/F_0$,
$$
 q_0=1,\qquad \sum_{d\ge1}q_d^2\le16/(A^2F_0^2)\le\eta
$$
para $A$ grande fijo. Se conserva el 16, tal como se aclaró en el [alcance de B-180](../../packets/primer_acierto/alcance.md).

Para $y=(1/(1-w)-(1-\theta))/\theta$ el producto
$$
 U(w)=(\theta+(1-\theta)/y)(1-h_A(y))/F_0
$$
es holomorfo en el disco al eliminar la singularidad en $y=0$. El cociente $(1-h_A(y))/y$ es una integral doble de $At e^{-Asty}$ en $[0,1]^2$. Como $\Re y>1-1/(2\theta)$, el producto está acotado por $M=\exp(O_\eta(1)/\theta)=n^{o(1)}$, elegido $\ge1$. Cauchy da esa cota para cada $u_j=[w^j]U$. Al sustituir $w=\theta z/(1-(1-\theta)z)$ resulta $y=1/(1-z)$ y el primer factor vale $1-(1-\theta)z$. Por el binomio,
$$
 q_d=\sum_{j\le d}\binom dj\theta^j(1-\theta)^{d-j}u_j.
$$

Con $m_0=(1-2\theta)/(1-\theta)$ y $r_0=m_0/2$, multiplicar por $r_0^j$ en la binomial de tasa $2\theta$ da $m_0^d$ veces la binomial de tasa $\theta$. Para $N_1,N_2,N_3$ independientes de tasas $2\theta,2\theta,\theta$ sobre las mismas $d$ filas se sigue
$$
 \begin{split}
 Z&=r_0^{N_1+N_2}u_{N_1}u_{N_2}+\eta\theta 1_{N_3=0},\\
 k_d=\mathbb E Z&=m_0^{2d}q_d^2+\eta\theta(1-\theta)^d,\qquad
 k_0\ge1,\quad k_d\ge0,\quad\sum k_d\le1+2\eta.
 \end{split}
$$
La segunda muestra convierte la suma de cuadrados en el presupuesto total. Con $m_0\le1-\theta$ se tiene $\mathbb E r_0^{2N_1}\le m_0^d$, $|Z|\le2M^2$ y $\mathbb E Z^2\le4M^4(1-\theta)^d\le 4M^4 k_d/(\eta\theta)$. La tercera muestra permite la última comparación aun si $q_d$ es pequeño. No se usa un signo del valor observado.

**Quién recibe la unión probabilística.** Para listas fijas $\mathcal L_p$, $H_p=1_{\mathcal M_p\cap\mathcal L_p\ne\varnothing}$ y $U_i=\sum n|\mathcal L_p|/p^3$ en el bloque, la secante de la exponencial da
$$
 \mathbb E(e^{\ell P_iH_p/p}\mid\text{pasado})
 \le 1+(P_i/p)(e^\ell-1)\beta_i n|\mathcal L_p|/p^2 .
$$
Al iterar y aplicar Markov el coste de exceder $\beta_i e^\ell U_i/\ell+\tau/L$ en $\sum H_p/p$ es $\le\exp(-\ell P_i\tau/L)$, para $\tau>0$ fijo. No hay condicionamiento en perfiles elegidos al final.

En $P_i\ge n^aL^2$ se registran $H$ completo, la muestra de $B$ de tasa $\omega_i$, las tres muestras de $C$ hasta el final de ese bloque y una media redondeada de $[0,2]$. Hay $O_a(Q/L)$ filas posibles de $B$ en un perfil y $O_a(P_i/L)$ de $C$ hasta allí. Cada muestra tiene tamaño esperado $O_a(\theta P_i/L)$, luego con probabilidad auxiliar $>1/2$ las cuatro cumplen los techos prefijados por Markov y unión. El logaritmo del número de palabras vale
$$
 O_a((n^a+1)L+\theta P_i)+O_\eta(1)=o(\ell P_i/L).
$$
En efecto $n^aL\le P_i/L$ y $\sqrt\ell=o(\ell)$. Cada palabra determina sus listas por completo. La unión sobre palabras y bloques en (11) es lícita incluso si $\beta_n$ baja muy despacio. Los bloques iniciales excluidos tienen masa total $O_a((\log L)/L)$ por Chebyshev. Sus filas permanecen en los prefijos y en la prueba de primer acierto.

**Existencia de la palabra.** Fijado el perfil, $D_{-p}$ suprime $p$ de $B$ y $d_p$ solo cuenta $q<p$ de $C$. Para $x\in Y_0$, sea $V_x=Z$ por el indicador de tocar alguna fila muestreada de $B\setminus\{p\}$, dividido por $\omega_i$. Fuera de $Y_0$ vale cero. Las dos partes son independientes. Su media es $1_{Y_0}G_i(D_{-p})k_{d_p}$, con $|V_x|\le2M^2/\omega_i$ y $\mathbb E V_x^2\le4M^4\mathbb E V_x/(\eta\theta\omega_i)$. En una misma consulta de clase $X_{p,z}$ ningún $q\ne p$ usa dos veces su moneda ya que $pq>n$. Se incluyen monedas independientes para las distintas muestras. En consecuencia la varianza de $(p/n)\sum V_x$ es $\le c_n y_{p,z}$ y los sumandos centrados se acotan por $c_n$, con
$$
 y_{p,z}=T_{p,z}(1_{Y_0}G_i(D_{-p}) k_{d_p}),\qquad
 c_n\ll pM^4/(n\eta\theta\omega_i)\le n^{b-1+o(1)}.
$$
Bernstein con umbral $\eta(1+y_{p,z})$ cuesta $\le2\exp(-c_\eta/c_n)$, pues $(1+y)^2\ge1+2y$. Se unen menos de $n^2$ consultas y se interseca con el suceso de los tamaños. Así existe la palabra de (12) para ese perfil. El suceso de las ofertas cubre todas las palabras y la existencia anterior sirve para cualquier perfil. Son dos usos distintos del azar.

**Una función común por grupo.** Sean $g_i=1_{Y_{i+1}} f_i(D)$, $m_i=\eta\lfloor Eg_i/\eta\rfloor$. Agrupo los índices tratados con el mismo $m_i$, y tomo el último $j$ en cada grupo. Entonces
$$
 g_j\le g_i,\qquad m_i\le Eg_j,\qquad T_{p,z}g_j\le y_{p,z}
$$
salvo la propia clase de $p\in B$, porque en $Y_{i+1}$ el índice $d_p=0$ y en el resto la media es no negativa. Con (12), una marca $\widehat y<m_i-5\eta$ implica $y<m_i-\eta$ y fuera de la lista $y\ge(m_i-6\eta)/(1+\eta)\ge Eg_i-10\eta$. Las marcas ajenas dan por tanto discrepancia $>\eta$ respecto de $g_j$. No se necesita transmitir $j$. El redondeo basta.

Por la criba, la suma de $U_i$ de ese grupo, excluidas las propias, es $\ll_a Eg_j^2/\eta^2\le2 c_a K_j/\eta^2$. El producto $(\max_{i\text{ del grupo}}\beta_i)K_j$ está acotado por $\lambda$ porque $K_j\le K_i$ para todos esos $i$, sin requerir monotonía de las $\beta_i$. Hay $\le1+2/\eta$ grupos, y las propias cuestan en total $\le n\sum_{k>n^a}k^{-3}\ll n^{1-2a}$. Con $\beta_i\le\lambda$ se deduce (14). El control independiente detecta que invertir la elección del representante puede destruir la dominación para el núcleo minorante.

**Primer cargo.** Para cada $p\in C$ se tiene $D_{-p}=D$. En un punto de $Y_0$ con $d$ aciertos de $C$, los $d_p$ de los aciertos recorren $0,\ldots,d-1$, también si varios están en el mismo bloque. Hay una sola $\theta$ y una sola sucesión de $k_j$ para todos los bloques. Aunque los $G_i$ varíen, tras pagar $G_i(D)$ en el primer acierto, el sobrante y todos los demás pagos están entre cero y $2\eta D$ en total. Usando $T_{p,z_p}/p$ al sumar se obtiene la media en los puntos, sin redondear el tamaño de las clases. El coste de las listas excepcionales y los bloques iniciales suma $O_a(\tau)+o(1)$ en masa. Con $Eg_i\le2$, $ED\le2$, (12) y la no negatividad de $y$ se sigue
$$
 t_i Eg_i\le E1_{F_i}G_i(D)+e_i,\qquad
 e_i\ge0,\quad\sum_i e_i\le O_a(\eta+\tau)+o(1)
$$
en el suceso simultáneo. Es exactamente (15).

**Contraste independiente del átomo cero.** También se puede omitir el factor de $B$ en la consulta y usar solo $y=T_{p,z}(1_{Y_0}k_{d_p})$. Las tres muestras y (12) siguen siendo válidas, ahora con factor de normalización $p/n\le n^{b-1}$ en la estimación de Bernstein. Como $k_d\le1_{d=0}+2\eta$, para cada $p$ del bloque
$$
 T_{p,z}1_{Y_{i+1}}\le y\le T_{p,z}1_{Y_i}+4\eta .
$$
El último sumando usa $T_{p,z}1_I\le2$. Las listas bajas se tratan como antes con $1_{Y_{i+1}}$. Para las altas se redondea hacia abajo $E1_{Y_i}$ en múltiplos de $\eta$, obteniendo $m_i'$, y se toma el **primer** índice $j$ de igual redondeo entre los tratados. Marco $\widehat y>m_i'+10\eta$. Si $y\le m_i'+6\eta$, la cota superior de (12) implicaría $\widehat y\le m_i'+(8+6\eta)\eta$. Por tanto la marca fuerza $T_{p,z}1_{Y_j}\ge T_{p,z}1_{Y_i}>m_i'+2\eta>E1_{Y_j}+\eta$. Fuera de la lista, $y\le(m_i'+11\eta)/(1-\eta)\le E1_{Y_i}+14\eta$. Ambas listas se prefijan con sus palabras. Las consultas son acotadas por $2+4\eta$, así que las excepciones cuestan poco también por arriba. Repitiendo el primer cargo con peso uno y escribiendo $b_i=E1_{Y_i}$ se obtiene
$$
 t_i b_{i+1}-e_i\le E1_{F_i}\le t_i b_i+e_i,\qquad
 \sum_i e_i\le O_a(\eta+\tau)+o(1).
$$
Los productos de $1-t_i$ y de $(1+t_i)^{-1}$ tienden a $e^{-T}$ salvo $o(1)$ por $\sum t_i^2=O_a(1/L)$. Las dos caras dan el mismo átomo cero. Este contraste rehace solo la entrada utilizada de B-163.

## 4. Potencial y orden de las familias

### Integración de los cargos

Pongo $W=E1_{Y_*}f_m(D)$, $A_i=E1_{F_i}f_i(D)$, $R_i=E1_{F_i}(G_i(D)-K_i)_+$, $S=W+\sum A_i$, $R=\sum R_i$. Entonces $v\le W\le S$ y $S+R\le E1_{Y_0}D$. Con $u_i=W+\sum_{j\ge i}A_j$ se tiene
$$
 Eg_i =E1_{Y_*}f_i(D)+\sum_{j>i}E1_{F_j}f_i(D)\ge u_{i+1},
 \qquad (1+t_i)u_{i+1}\le u_i+R_i+e_i.
$$
Esta es la dirección precisa en que influye la variación de pesos. La suma de $t_i u_{i+1}$ contiene $TW$ y el término $\sum_j A_j\sum_{i<j}t_i$, dando la segunda desigualdad de (8). Si $W>0$, por $W/u_i\le1$,
$$
 W\log(1+t_i)\le W\log(u_i/u_{i+1})+R_i+e_i.
$$
Se suma y se usa $\log(1+t_i)\ge t_i-t_i^2/2$. Como $W\le2$ y $\sum_i t_i^2=O_a(1/L)$, queda $TW\le W\log(S/W)+R+o_{\mathbb P}(1)$. Fijamos $\eta,\tau$ pequeños antes de $n$. El control de errores se mantiene incluso para $W$ positivo arbitrariamente pequeño. En $W=0$ la convención del autor es válida por continuidad con $0\le W\le S\le2$.

La tangente en $e^z$ acota $\log x$ por $z-1+xe^{-z}$ para todo $x>0$. El error ya no depende de $z$, de modo que (7) vale a la vez en $[0,T]$,
$$
 (1+T-z)W\le e^{-z}S+R+o_{\mathbb P}(1).
$$
Al integrar $1-W/x\ge (x-W)/S$ de $W$ a $S$ se obtiene $S-W-W\log(S/W)\ge(S-W)^2/(2S)$, también en $W=0$ con las convenciones del informe. Sumando
$$
 ED-S-R=\Gamma+E1_{Y_*}(D-f_m(D))+\sum_i E1_{F_i}(D-G_i(D))
$$
y $(1+T)(W-v)$ se recupera (8a), pues el término en los supervivientes produce $\Delta+T(W-v)$. En $z=T$, (7) da $v\le e^{-T}(S+R)+(1-e^{-T})R+o_{\mathbb P}(1)$. Restar del átomo cero da (9),
$$
 h/n\ge e^{-T}(E1_{Y_0}-s_B)-(1-e^{-T})R-o_{\mathbb P}(1).
$$

### De una banda fija a (2)–(3)

Divido $(a,b]$ en $M$ tramos iguales fijos. Para el tramo de $B_j$ con extremo superior $u$, sean $C^-$ los primos de $C$ hasta $n^u$ y $C^+$ los posteriores. El átomo cero sobre $C^+$ con perfil inferior $H\cup C^-$, y luego con $H\cup C^-\cup B_j$, da por diferencia
$$
 E1_{Y_*}1_{D_{B_j}>0}
 =e^{-s_{C^+}}E1_{Y_0}1_{D_{C^-}=0}1_{D_{B_j}>0}+o_{\mathbb P}(1).
$$
La identidad es directa en el último tramo. En la banda original, (7) con $z=0$, o (18) de B-180, acota la media de la derecha por $\sum_{q\in B_j} b_q/(1+s_{C^-})+o_{\mathbb P}(1)$, con $b_q=E1_{Y_0}1_{X_q}$. Se han conservado tanto la masa de cada fila en $Y_0$ como el exponente $-T+s_{C^-}$.

Para $r(q)=s_{\{p\in C:p\le q\}}$ y $d_T(t)=e^{-T+t}/(1+t)$, la aproximación $s_{C^-}-r(q)=O_a(1/M)+o_M(1)$ cuesta esa misma magnitud al sumar, por derivada acotada y $\sum b_q\le2$. Se usa la unión de los soportes, con posible sobrecuenta. Elegir $M$ grande antes de $n$ da (2),
$$
 h/n\ge e^{-T} E1_{Y_0}-\sum_{q\in B}b_q d_T(r(q))-o_{\mathbb P}(1).
$$
Eliminar ambos extremos de anchura fija $\epsilon$ en exponentes de $B,C$ cambia la capacidad normalizada, $T$, $r(q)$ y el término sumado en (2) en $O(\epsilon)+o(1)$. Así se obtiene la franja completa sin uniformidad en la criba al acercarse a la raíz.

Finalmente $d_T'(t)=te^{-T+t}/(1+t)^2\ge t/(1+T)^2$ para $0\le t\le T<1$ porque $e^t/(1+t)^2$ decrece en ese intervalo. Integrando queda una ganancia por fila $\ge T(T-r(q))/(2(1+T)^2)$ sobre el coeficiente $1/(1+T)$. Se aplica a $1/q$, usando aparte $b_q=1/q-E1_{I\setminus Y_0}1_{X_q}+O(1/n)$ y $d_T(r(q))\ge e^{-T}$. Así (3) lleva $TJ/(2(1+T)^2)+e^{-T}\Gamma$, con $J=\sum_{q\in B}(T-r(q))/q$. El término $J$ mide el orden de las parejas por masa recíproca. La mejora asintótica uniforme es estricta si $\liminf J>0$, pues $J\le T s_B$. Un único par de orden favorable no da ese margen.

### Umbrales del autor

En $9/25$ se utilizan **todos** los primos de $(n^{9/25},n]$. Así $s_B+T=\log 2+o(1)$ y $E1_{Y_0}\ge1-\log(25/18)-o(1)$. Escribo
$$
 f(t)=(1-\log(25/18))e^{-t}-(\log 2-t)/(1+t),\qquad z_0=1/50000.
$$
Esta función es creciente hasta $\log 2$ y en un entorno por la derecha. En efecto $(1+t)^2e^{-t}$ es creciente hasta uno y en $\log2$ vale $(1+\log2)^2/2<1+\log2$. Por (3) y $f(0{,}021829366)>z_0+230\cdot10^{-12}$, con $h/n\le z_0$ se obtiene $T<0{,}022$ en el suceso favorable.

Para $x=s_{\{p\in C:p>n^{3/4}\}}$ hay al menos $0{,}383$ de masa de $B$ hasta $n^{3/4}$, pues $\log(3/2)-0{,}022>0{,}383$. En estas filas $r(q)\le T-x$. Reemplazar $b_q$ por $1/q+O(1/n)$ en (2) es lícito como cota superior. Se gana al menos $0{,}383\delta(T,x)$ frente a $f(T)$, con
$$
 \delta(T,x)=\frac{1}{1+T}-\frac{e^{-x}}{1+T-x}.
$$
La ganancia crece en $x$ por la derivada de $d_T$. Crece en $T$ por $e^{-x}\ge(1-x/(1+T))^2$ para $0\le x\le T<1$. El control da $f(0{,}02182)<z_0$, pero
$$
 f(0{,}02182)+0{,}383\delta(0{,}02182,0{,}0012)>z_0+311805\cdot10^{-12}.
$$
Se confirma (4). La conclusión solo restringe la masa posterior si $T\ge0{,}02182$.

## 5. Recorte, igualdad en la racional y límites del modelo

* En (16) el exceso es cero para $D\le K_i$, y para $D>A/\omega_i$ vale a lo sumo $1/\omega_i<D/A$. Los $F_i$ son disjuntos, así que la cola extrema cuesta $\le ED/A$. Si la masa intermedia indicada en (16) es despreciable para cada $A>1$ fijo basta elegir $A$ grande y después $n$ grande. En particular $K_i=\beta_n^{-1/2}$ y $\beta_i=\beta_n$ son admisibles para $n$ grande. La conclusión $R=o_{\mathbb P}(1)$ sigue siendo una hipótesis sobre el exceso, que puede imponerse por envolvente común o control del supremo.
* Para restituir extremos en (9) basta la hipótesis en cada banda interior fija para el perfil restringido. Se estiman los huecos por capacidad y no se comparan los primeros aciertos de bandas distintas. El factor exponencial en $s_B$ da en $9/25$ la función $e^{-t}(1+t-\log(25/9))$, creciente hasta $\log(25/9)>\log2$. En $t=0{,}021671686$ el margen comprobado sobre $z_0$ supera $297\cdot10^{-12}$. Esta segunda cifra exige el criterio adicional.
* En las bandas de §3.1 del autor el tamaño $\lfloor n/(p\log\log n)\rfloor$ es eventualmente positivo y menor que $p$ y cumple (1) con sorteos uniformes independientes. Si precede una masa positiva de $B$, el coeficiente $e^{-T}$ en ella da una mejora fija al mayorar $b_q$ por la capacidad. Con $H$ vacío y todas las clases de $B$ por un centro común, $D\le1$ fuera del centro por $pq>n$. Así $R\le |B|/n=o(1)$ y el promedio del centro uniforme da $v\ge s_BE1_{Y_*}-O(|B|/n)$ para algún centro. La cota es ajustada ahí aun con $J=0$.

**Igualdad asintótica en banda fija.** Supongo ahora $s_B\to s>0$, $T\to t>0$, $v=s_B/(1+T)+o(1)$ en los sucesos simultáneos de las pruebas, o en probabilidad si los supuestos se dan así. Por el átomo cero y (3), $J=o(1)$. La cadena $v\le W\le(S+R+o(1))/(1+T)\le(s_B+o(1))/(1+T)$ fuerza $W-v=o(1)$ y $ED-S-R=o(1)$. En (8a) todos los términos de la derecha salvo el error son no negativos. Como $S\le2$, resultan $\Gamma,\Delta,\sum_i E1_{F_i}(D-G_i(D)),S-W=o(1)$. En particular $R=Tv+o(1)$.

En $D\le A K_i$ vale $D\le D-G_i+A f_i$, y para $\omega_iD\ge\epsilon$ se tiene $D\ge2$ eventualmente, uniformemente en $i$. Los últimos $\lfloor D/2\rfloor\ge D/3$ sumandos de $G_i$ son $\le e^{-\epsilon/2}$. La diferencia $D-G_i$ domina entonces $(1-e^{-\epsilon/2})D/3$. Así se obtiene (17), incluyendo la masa $Tv+o(1)$ por $ED=\Gamma+v+\Delta+\sum E1_{F_i}D$. El enunciado controla incidencias, incluso si se concentran en una proporción pequeña de posiciones. No obliga a que existan perfiles de igualdad.

Para $B'\subseteq B$ con las mismas clases en las filas conservadas se tiene $v'\le s_{B'}/(1+T)+o(1)$ por (7). La cota para el complemento y $v\le v'+v_{B\setminus B'}$ fuerzan igualdad salvo $o(1)$ uniforme. Antes de sumar (15) por bloques, fuera de las excepciones cada elección paga al menos $(v'-10\eta)/p$ porque $Eg_i\ge v'$. Descontando todos los cargos que superan la primera unidad de núcleo, de coste total $\le 2\eta ED_{B'}$, se obtiene
$$
 \sum_{p\in C}\left(v'/p-E1_{F(p)}D_{B'}\right)_+=o(1).
$$
Por otra parte $\sum_{p\in C}E1_{F(p)}D_{B'}\le ED_{B'}-v'=Tv'+o(1)$. El exceso de signo opuesto también es $o(1)$, lo que prueba (18). La uniformidad se hereda de las palabras de todos los perfiles.

**Obstrucción de §3.3.** Las masas $T=1/5$ en $(0{,}51,0{,}64]$ y $s_B=3/10$ en $(0{,}65,0{,}98]$ caben por Mertens. Para $v=1/4$ se cumple $v<e^{-T}$, de modo que caben tanto el átomo de grado uno en los supervivientes como las fracciones $v t_i/D_0$ de los átomos de acierto único de masa $t_i e^{-T}$. Se obtiene $ED=(1+T)v$ y $e^{-T}ED<v$. Si $\beta_i=\beta_n$, $\log(1/\beta_n)=o(\log n)$ y $D_0=\lceil\beta_n^{-2}\rceil$, entonces $\max K_i/D_0=o(1)$ y $\omega_iD_0=o(1)$ en el soporte de las ofertas, por la separación en potencias de $n$. El exceso positivo de $t_iEg_i$ sobre el primer pago está acotado por
$$
 v t_i\left(T\max_j K_j/D_0+\omega_i(D_0-1)/2\right).
$$
En efecto $D_0-G_i(D_0)\le\omega_i D_0(D_0-1)/2$ por Bernoulli. La suma tiende a cero y la cota sigue sirviendo al retirar bloques de $C$. Las leyes, el primer momento y (15) en este modelo no fuerzan el exponencial. Aquí las masas deben caber, como en el ejemplo concreto. No se ha construido un perfil de congruencias que cumpla (1), (18) y (19) con esa saturación.

## 6. Segmentos y prueba de (19)–(21)

Cada clase elegida en $B$ se parte íntegramente en progresiones de términos consecutivos de esa fila. Los segmentos son objetos etiquetados por la fila. Pueden coincidir en posiciones de otras filas. La partición $\mathcal D$, cualquier subfamilia $\mathcal A$ y el conjunto **común** de etiquetas $P\subseteq C$ pueden elegirse al final. No hay longitud mínima individual en la prueba. Sí se necesita la cota total sobre el número de segmentos, y que un segmento se describa con su primo, su primer término y su longitud. La muestra por segmentos procede de [B-79](../../packets/menus/informe.md).

### Banda fija y extensión

Con $K_i=1$ y $\beta_i=\beta_n$ tomo $\ell,\theta$ de §3 y $V_n=\exp(L/\ell^{1/4})$. Entonces $V_n=n^{o(1)}$, $\log V_n\gg L^{3/4}$. Si $|\mathcal D|\le n/V_n^2$, muestrear cada segmento de $\mathcal A$ con probabilidad $\omega_i'=P_i V_n/n$ requiere en media $\le P_i/V_n$ segmentos. Vale $0<\omega_i'<1$ eventualmente por $b<1$. Con el techo de diez veces la cota de la media, el coste logarítmico es $O((1+P_i/V_n)L)=o(\ell P_i/L)$. Las otras muestras y $H$ se mantienen. El registro no necesita comunicar $\mathcal D$ ni $\mathcal A$ completas.

Pongo $D_{\mathcal A}=\sum_{\sigma\in\mathcal A}1_\sigma$ y $v_{\mathcal A}=E1_{Y_*}1_{D_{\mathcal A}>0}$. La consulta suprime todos los segmentos de la propia fila $p$, si existe. En cualquier otra fila $q$, el producto $pq>n$ garantiza que aun la clase entera corta $X_{p,z}$ en a lo sumo un punto. En particular las variables en posiciones distintas de una consulta siguen siendo independientes. En la única clase propia que puede fallar la dominación se paga la excepción de la criba. Con $G'_i$ de tasa $\omega'_i$ se repite (12), pues
$$
 \frac{p}{n\omega'_i}\frac{4M^4}{\eta\theta}
 \le 2\exp(-L/\ell^{1/4}+O_\eta(L/\sqrt\ell))\le V_n^{-1/2}
$$
eventualmente. La unión sobre $n^2$ consultas cabe en la cola de Bernstein. El coste sigue siendo válido con una tasa $\beta_n$ arbitrariamente lenta.

La función común es $1_{Y_*}1_{D_{\mathcal A}>0}$, menor que el peso medio de consulta fuera de la clase propia. Su media redondeada basta para las listas. Para un subconjunto $P$ se descartan sus propias excepciones, de masa a lo sumo la ya acotada para todo $C$. Cada primer cargo de los primos de $P$ cuesta a lo sumo $D_{\mathcal A}$ antes del sobrante. Los demás, incluso cuando había un primer acierto fuera de $P$, cuestan en total $\le2\eta ED_{\mathcal A}\le4\eta$. Así queda
$$
 s_Pv_{\mathcal A}\le E1_{F(P)}D_{\mathcal A}+o_{\mathbb P}(1)
 \tag{20}
$$
simultáneamente. El primer acierto se sigue asignando respecto de todo $C$. La existencia de palabras para todos los perfiles ya incluye todas las particiones en el tope de (21).

En la franja completa $|\mathcal D|\le |B|+n^{1-\kappa}$, para $0<\kappa<1$ fijo. Al retener solo las filas de $B$ en $(n^a,n^b]$ quedan a lo sumo $n^b+n^{1-\kappa}$ segmentos, pues cada fila retirada ahorra al menos uno. Esto satisface (21) para $a=1/2+\epsilon$, $b=1-\epsilon$ fijos. Se pasan a $H$ las clases **reales** de los primos de $C$ hasta $n^a$ y se quitan las de $C$ por encima de $n^b$. Así para cada primo retenido $F(p)$ permanece idéntico. En (20) la derecha solo disminuye al restringir $P$ y $\mathcal A$. La pérdida de $v_{\mathcal A}$ es a lo sumo la capacidad de las filas de $B$ retiradas, pues retirar las últimas clases de $C$ agranda los supervivientes. Esa capacidad normalizada y la variación de $s_P$ son $O(\epsilon)+o(1)$. Elegir $\epsilon$ antes de $n$ termina el paso. Partir en segmentos de $\lceil n^\kappa\rceil$ o, en la banda fija, de $\lceil2V_n^2\rceil$ términos con un resto final por fila satisface los topes por $ED<1$ eventualmente y $|B|\le n^b$ en la banda fija.

### La variación, incluidos los extremos del parámetro

Sean $a_\sigma=E1_{Y_*}1_\sigma$, $l_\sigma(P)=E1_{F(P)}1_\sigma$ y $u=s_P$. Denoto por $e$ el supremo de la parte positiva del defecto de (20) para todas las subfamilias y etiquetas, de orden $o_{\mathbb P}(1)$. Con $\mathcal A=\{\sigma:u a_\sigma>l_\sigma(P)\}$,
$$
 \sum_\sigma(ua_\sigma-l_\sigma(P))_+
 \le u\left(\sum_{\sigma\in\mathcal A}a_\sigma-v_{\mathcal A}\right)+e
 \le u\Delta+e .
$$
Además $\sum a_\sigma=v+\Delta$ y $\sum l_\sigma(C)=ED-\Gamma-v-\Delta$. Usar (20) en toda $\mathcal D$ con $C\setminus P$ da $\sum l_\sigma(P)\le ED-\Gamma-v-\Delta-(T-u)v+e$. Duplicando las partes positivas y restando la suma algebraica resulta
$$
 \Gamma+(1-u)\Delta+\sum_\sigma|ua_\sigma-l_\sigma(P)|
 \le ED-(1+T)v+3e .
$$
Sustituir $ED$ por $s_B$ solo cuesta $|B|/n$. El cálculo incluye $P=\varnothing$, $P=C$, $B=\varnothing$ y segmentos con $a_\sigma=0$. El error finito $3e$ explica por qué en tamaños pequeños no debe exigirse una cota asintótica sin defecto.

### Dos falsaciones de ampliaciones

1. Si se aceptaran particiones arbitrarias en puntos, en el ejemplo de ajuste por centro de §5 elijo $\mathcal A$ formada por todos los puntos supervivientes etiquetados en las filas de $B$ y $P=C$. Entonces $v_{\mathcal A}=v$ queda separado de cero y $E1_{F(P)}D_{\mathcal A}=0$. Falla la versión ampliada de (20).
2. Aun con un segmento por fila, no se puede dejar que cada segmento quite de $C$ las etiquetas de sus propios primeros aciertos. En la banda fija del ejemplo de ajuste, sea $P_\sigma$ el complemento de esas etiquetas para $\sigma$. Se tiene $l_\sigma(P_\sigma)=0$ y $s_{P_\sigma}=T+o(1)$ uniformemente, porque se quitan a lo sumo $n^{1-a}+1$ etiquetas, cada una de masa $<n^{-a}$. Con $H$ vacío y el centro común elegido en §5 se tiene $\Delta=o(1)$ y $v=s_Be^{-T}+o_{\mathbb P}(1)$. La suma de variaciones con el cambio propuesto sería $Tv+o(1)$, estrictamente superior en el límite a $G$, pues $1+2t>e^t$ si $0<t<\log2$. Esto refuta incluso la variante que solo exige esa suma $\le G+o_{\mathbb P}(1)$.

El control adversario independiente trata otra posible confusión. En $n=121$, $H$ con $x\equiv3\bmod 5$ y las clases de $C=\{13,19,29,43,53\}$ por uno, al conservar los tres primos centrales y descartar el 13 sin incorporarlo a $H$, el punto uno pasa indebidamente del 13 al 19. Está en todas las filas de $B=\{17,23,31,59\}$ del caso adversario y cada una corta la del 19 únicamente allí. La suma restringida de la derecha de (20) para $P=\{19\}$ puede así aumentar.

## 7. Propuesta del revisor, pendiente de otra lectura. Afinar (4)

En §4 se puede retener la masa real de $B$ hasta $n^{3/4}$, que es $\log(3/2)-T+x+o(1)$ al usar todos los primos. Propongo reemplazar el umbral $0{,}0012$ de (4) por **$0{,}0011533$**, con las mismas hipótesis y $T\ge0{,}02182$. Para
$$
 \Phi(T,x)=f(T)+(\log(3/2)-T+x)\delta(T,x)
$$
se obtiene $h/n\ge\Phi(T,x)-o_{\mathbb P}(1)$. Esta función crece en $x$ en $0\le x\le T\le0{,}022$. En ese triángulo $\partial_T\Phi\ge f'(T)-\delta(T,x)>0$, pues $f'(T)>(1+0{,}69)/(1{,}022)^2-1>0{,}6$ y $\delta(T,x)\le1-e^{-T}\le T$. Mantener el coeficiente variable exige esta última comprobación.

En $T=0{,}02182$ el [control](control.py) certifica
$$
 \Phi(T,0{,}0011532998)<z_0-70\cdot10^{-14},\qquad
 \Phi(T,0{,}0011533)>z_0+82\cdot10^{-14}.
$$
Así queda delimitado el cruce **de esta función**. El margen estricto da la conclusión en probabilidad, sin tamaño efectivo y sin afirmar optimalidad aritmética.

## 8. Propuesta del revisor, pendiente de otra lectura. Orden y variación en una desigualdad

El autor no suma sus mejoras. La siguiente propuesta permite combinarlas después de cambiar el valor de referencia en cada segmento. Mantengo los dominios de §6 y fijo $K\ge1$. Defino
$$
 \rho(x)=\min(1,K/D(x)),\qquad
 \bar a_\sigma=E1_{Y_*}1_\sigma\rho,\qquad
 \bar l_\sigma(r')=E1_{F(r')}1_\sigma\rho ,
$$
con valor uno en el cociente truncado si $D=0$. Para un segmento de fila $q$ y $P\subseteq C$, sea
$$
 \begin{split}
 d_q &= d_T(r(q)),\qquad
 w_q(P)=\sum_{p\in P}\frac{\exp(T-r(\max(p,q)))}p ,\\
 L_\sigma(P)&=\sum_{\substack{r'\in C\\ r'<q}}
        s_{\{p\in P:p<r'\}}\bar l_\sigma(r'),\qquad
 Z_\sigma(P)= w_q(P)\bar a_\sigma+ L_\sigma(P).
 \end{split}
$$
La nueva afirmación, uniforme en perfiles, particiones y $P$ común, es
$$
 \sum_\sigma \big(Z_\sigma(P)-l_\sigma(P)\big)_+=o_{\mathbb P}(1).       \tag{A}
$$
En particular
$$
 \sum_{q\in B}\sum_{\sigma\text{ de fila }q}
 \left[\bar a_\sigma+
 d_q\{a_\sigma-\bar a_\sigma+L_\sigma(C)+|Z_\sigma(P)-l_\sigma(P)|\}\right]
 \ \le\ \sum_{q\in B}d_q b_q+o_{\mathbb P}(1),                            \tag{B}
$$
donde a la izquierda se suma sobre todos los segmentos de todas las filas. Como $\sum\bar a_\sigma=E1_{Y_*}\min(D,K)\ge v$, esto permite mejorar (2) con la misma función $d_q$. El término $L_\sigma$ usa los cargos de los aciertos anteriores a la fila libre. Si todo $C$ precede a $B$, $w_q(P)=s_P$ y $L_\sigma$ sigue presente.

### Dos estimaciones auxiliares en una banda fija

La primera es (20) con $v_{\mathcal A}$ sustituido por $E1_{Y_*}\min(D_{\mathcal A},K)$. En la prueba de §6 uso para la criba
$$
 (1-\epsilon_n)1_{Y_*}\min(D_{\mathcal A},K),\qquad
 \epsilon_n=\lceil K\rceil\max_i\omega_i'=o(1).
$$
La suma geométrica da $G'_i(d)\ge (1-\epsilon_n)\min(d,K)$, conservando hasta $\lceil K\rceil$ sumandos, o todos si hay menos. La media sigue acotada por dos y el segundo momento por $2K$. La primera unidad de núcleo sigue costando a lo sumo $D_{\mathcal A}$. Así
$$
 s_P E1_{Y_*}\min(D_{\mathcal A},K)\le E1_{F(P)}D_{\mathcal A}+o_{\mathbb P}(1).
 \tag{C}
$$

Para la segunda, tomo $a\le u<w\le b$ fijos. Unos primos libres $B_0$ están en $(n^a,n^u]$ con la partición de §6. Otros primos hasta $n^u$ forman un perfil inferior disjunto cualquiera. En $(n^u,n^w]$ se elige $C_0$ bajo (1). Sea $Y$ el conjunto tras el perfil inferior, $Y'$ el que queda al añadir $C_0$, y $F_0(P)$ las posiciones de $Y$ con primer acierto en $P\subseteq C_0$. Para $\mathcal A$ de segmentos de $B_0$, pongo $\rho_0=\min(1,K/D_{B_0})$ con la misma convención anterior, y $R_{\mathcal A}=\rho_0D_{\mathcal A}\le K$. Afirmo
$$
 s_P E1_{Y'} R_{\mathcal A}\le E1_{F_0(P)}R_{\mathcal A}+o_{\mathbb P}(1).
 \tag{D}
$$

En los bloques de referencia $P_i\ge n^u L^2$ de esta nueva banda se pueden registrar todas las filas del perfil inferior **y de $B_0$**, por coste $O((n^u+1)L)=o(\ell P_i/L)$. Por tanto $\rho_0$ se calcula en cualquier posición. Uso los parámetros de (21) para la banda original, con su cota $\beta_n(a,b)$ válida también en esta subbanda. Muestreo los segmentos de $\mathcal A$ con la misma tasa $\omega_i'=P_i V_n/n$, con el mismo presupuesto por bloque. En cada posición uso la variable
$$
 U_x=\frac{\rho_0(x)}{\omega_i'}
       \sum_{\sigma\in\mathcal A}1_{x\in\sigma}1_{\sigma\text{ muestreado}}.
$$
Su media es $R_{\mathcal A}(x)$ y $0\le U_x\le K/\omega_i'$. La consulta multiplica por $1_Y Z$, donde $Z$ es el núcleo de las tres muestras de $C_0$. Se mantiene la independencia por posiciones porque los pasos de $B_0$ siguen sobre la raíz y ahora son distintos de todo primo consultado. Como $U_x^2\le(K/\omega_i')U_x$, el tope y la cota del segundo momento en §6 aumentan a lo sumo en un factor fijo $K$, absorbido por $V_n$. La media de la función común $1_{Y'}R_{\mathcal A}$ es a lo sumo dos y su segundo momento a lo sumo $2K$. Se tiene la dominación por la consulta media en todas las clases. El mismo argumento de listas da (D), pues el primer cargo es ahora $R_{\mathcal A}$ y el sobrante total $\le 2\eta E R_{\mathcal A}$. Los primeros bloques se incluyen en los prefijos como en §3. La distinción entre el muestreo lineal de (D) y la unión de segmentos de (C) evita suponer que $G_i'(d)$ se parece a $d$ cuando $d$ es grande.

### Iterar solo donde se conoce la multiplicidad libre

Parto $(a,b]$ en $m$ tramos de exponentes iguales, con $m$ fijo. En lo que sigue $B_j,C_k$ se refieren a los tramos, $t_k=s_{C_k}$, $P_k=P\cap C_k$, $Y^{(k)}=Y_0\cap\{D_{C_1\cup\cdots\cup C_k}=0\}$. Tomo $\mathcal A$ arbitraria de segmentos, $\mathcal A_j$ sus segmentos de filas de $B_j$ y $D_j'=D_{\mathcal A_j}$. Sean
$$
 \rho_j=\min(1,K/D_{B_j}),\quad
 U_{j,k}=E1_{Y^{(k)}}\rho_jD_j',\quad
 \alpha_k=\prod_{l>k}(1+t_l).
$$

Para $k>j$ aplico (D) con el perfil inferior $H\cup C_1\cup\cdots\cup C_{k-1}$, $B_0=B_j$ y $C_0=C_k$. Permite tomar tanto $P_k$ como $C_k$. Los primeros aciertos son exactamente los de la definición global. Luego
$$
 \begin{split}
 E1_{F(P_k)}D_j' &\ge s_{P_k}U_{j,k}-o_{\mathbb P}(1),\\
 U_{j,k-1}-U_{j,k}&=E1_{F(C_k)}\rho_j D_j'
                 \ge t_kU_{j,k}-o_{\mathbb P}(1).
 \end{split}
$$
Por iteración hacia atrás,
$$
 U_{j,k}\ge\alpha_k U_{j,m}-o_{\mathbb P,m}(1)
 \ge\alpha_k\sum_{\sigma\in\mathcal A_j}\bar a_\sigma-o_{\mathbb P,m}(1)
 \qquad(k\ge j),
$$
pues $\rho_j\ge\rho$. Los productos no superan $e^T$. Para $k\le j$ aplico (C) en la banda original a $B_j$ y el prefijo de $C$ hasta el tramo $k$, seleccionando $P_k$. Queda
$$
 E1_{F(P_k)}D_j'\ge s_{P_k}E1_{Y^{(k)}}\min(D_j',K)-o_{\mathbb P}(1).
$$
En $Y^{(j)}$ el peso $\min(D_j',K)$ domina $\rho_jD_j'$. En el resto de $Y^{(k)}$, repartido en los primeros aciertos de $k<l\le j$, domina $\rho D_j'$. Por tanto la media de la derecha es al menos
$$
 U_{j,j}+\sum_{\sigma\in\mathcal A_j}\ \sum_{k<l\le j}\ \sum_{r'\in C_l}\bar l_\sigma(r').
$$

Al sumar en $j,k$, el coeficiente de $\bar a_\sigma$ de la fila $q\in B_j$ es $\sum_k s_{P_k}\alpha_{\max(j,k)}$. Difiere de $w_q(P)$ en $O_a(1/m)+o_m(1)$ porque $\max t_k=O_a(1/m)+o_m(1)$ y $\sum t_k^2\le T\max t_k$. Los cargos con $k<l\le j$ incluyen todos los de $L_\sigma(P)$ salvo posibles pares $p,r'$ del mismo tramo. El coste faltante en suma es $\le(\max t_k)ED$, por la disjunción de los $F(r')$ y $0\le\rho\le1$. Algún cargo adicional del tramo $j$ con $r'>q$ se puede descartar. Como $\sum\bar a_\sigma\le ED$, obtenemos
$$
 \sum_{\sigma\in\mathcal A}( Z_\sigma(P)-l_\sigma(P))
 \le O_a(1/m)+o_{\mathbb P,m}(1).
$$
Los $O(m^2)$ usos se hicieron con $m$ fijo. Tomar los segmentos de diferencia positiva, elegir $m$ grande antes de $n$ y usar simultaneidad prueba (A).

Para pasar a la franja completa se recorta como en §6 y se usa $\rho$ de los primos libres retenidos, que solo aumenta. Las masas marginales $a_\sigma$ de los retenidos solo aumentan al retirar los últimos primos ofrecidos. Los primeros aciertos de etiquetas retenidas se conservan. Por $T\le\log 2+o(1)$, quitar las etiquetas extremas en $w_q$ cuesta $O(\epsilon)+o(1)$ uniformemente, incluso en los exponentes. En $L_\sigma$ las etiquetas $r'$ inferiores retiradas tenían coeficiente $\le O(\epsilon)+o(1)$ y las superiores no son $<q$ para las filas conservadas. Para los $r'$ interiores el coeficiente pierde a lo sumo la masa retirada de $P$. Al sumar, $\sum_{\sigma,r'}\bar l_\sigma(r')\le ED$. El coste de los segmentos de las filas de $B$ retiradas es $\ll E D_{B\text{ retirado}}=O(\epsilon)+o(1)$. Así (A) pasa a toda la franja.

### De las partes positivas a (B)

Por una suma de Riemann en la masa recíproca,
$$
 w_q(C)=r(q)e^{T-r(q)}+\int_{r(q)}^T e^{T-s}\,ds+o(1)=d_q^{-1}-1+o(1)
$$
uniformemente, con error $\le e^T\sum_{p\in C}p^{-2}$. Multiplico (A) por coeficientes $c_q\in[0,1]$ por fila, lo que solo disminuye el miembro izquierdo. Sean $x_\sigma(P)=Z_\sigma(P)-l_\sigma(P)$. Por aditividad en el conjunto común de etiquetas,
$$
 |x_\sigma(P)|=2(x_\sigma(P))_+ +x_\sigma(C\setminus P)-x_\sigma(C).
$$
Usar (A) también para el complemento y $\sum_{\sigma\text{ de }q}l_\sigma(C)=b_q-\sum_{\sigma\text{ de }q}a_\sigma$ da
$$
 \sum_\sigma c_q\big(a_\sigma+Z_\sigma(C)+|x_\sigma(P)|\big)
 \le\sum_q c_q b_q+o_{\mathbb P}(1).
$$
Se obtiene (B) con $c_q=d_q$. Con $c_q=1$ se consigue además, para $u=s_P$ y $\Delta_K=E1_{Y_*}(D-K)_+$,
$$
 \Gamma+(1+T)\Delta-(T+u)\Delta_K+
 \sum_\sigma |u a_\sigma-l_\sigma(P)|\le G+o_{\mathbb P}(1).               \tag{E}
$$
En efecto $Z_\sigma(P)\ge u\bar a_\sigma$, $Z_\sigma(C\setminus P)\ge(T-u)\bar a_\sigma$ y por la triangular
$$
 |u a_\sigma-l_\sigma(P)|
 \le |x_\sigma(P)|+Z_\sigma(P)-u\bar a_\sigma+u(a_\sigma-\bar a_\sigma).
$$
Sumar usa $\sum(a_\sigma-\bar a_\sigma)=\Delta_K$ y $\sum a_\sigma=v+\Delta$. Con $K=1$ queda (19). Para $K>1$ se recupera una parte de las repeticiones de grado moderado. Estas afirmaciones admiten $K$ fijo antes de los límites. El argumento no excluye los grados intermedios de (17) cuando todas las ofertas preceden a $B$.

### Dos precisiones sobre el alcance de esta propuesta

**Altura creciente en (A)–(E).** También funciona una altura determinista $1\le K=K_n\le \min(L,\beta_n^{-1/2})$ en banda fija. Basta mantener los parámetros de (21) con $\ell'=\ell/2$ en las listas y $\theta'=\sqrt{\ell'}/L$ en el núcleo, dejando el $V_n$ original en la tasa de segmentos y en el tope de (21). En efecto $\epsilon_n\le(L+1)n^{b-1}V_n=o(1)$ en (C) y
$$
 \frac{\beta_n e^{\ell'}}{\ell'} K_n \le \frac{\beta_n^{1/4}}{\ell'},
 \qquad
 K_n\exp(O_\eta(L/\sqrt{\ell'}))/V_n\le V_n^{-1/2}
$$
eventualmente. Son los dos costes nuevos, en criba y en la concentración lineal. La longitud de las palabras sigue siendo $o(\ell'P_i/L)$. Los pasos posteriores usan la masa total $\le ED$ y $\rho\le1$. En la franja completa esto sirve si la misma $K_n$ cumple el tope eventualmente en cada banda interior de la sucesión fija de recortes hacia ambos extremos. No se afirma un umbral de crecimiento independiente de la ley de ofertas.

**Igualdad con los primos libres primero.** En banda fija, para $K$ fijo y $B$ hasta $n^u$ y $C$ por encima de $n^u$ con $a<u<b$ fijo, la comparación de (D) tiene además esta consecuencia para los pagos ponderados, simultánea en $P$,
$$
 \sum_\sigma \left|\sum_{p\in P}\bar l_\sigma(p)-
                       w_q(P)\bar a_\sigma\right|=o_{\mathbb P}(1).
 \tag{F}
$$
Aquí $w_q(P)$ es el mismo en todas las filas. Uso directamente en (D) $B_0=B$, $C_0=C$. Para las consultas con $R_{\mathcal A}$ y los bloques diádicos desde $n^u$, escribo $b_i=E1_{Y_i}R_{\mathcal A}$. Se tiene
$$
 T_{p,z}(1_{Y_{i+1}}R_{\mathcal A})\le y_{p,z}
 \le T_{p,z}(1_{Y_i}R_{\mathcal A})+4K\eta .
$$
Por abajo se toma el último representante de las medias $b_{i+1}$, como en §3. Por arriba se toma el primero de las medias $b_i$ y se marca $\widehat y>m_i'+(6K+8)\eta$ para $m_i'=\eta\lfloor b_i/\eta\rfloor$. Si $y\le m_i'+(4K+2)\eta$, (12) implica que no hay marca, pues $m_i'\le2$. Una marca exige por tanto discrepancia superior $>\eta$ para el representante. Fuera de la lista $y\le b_i+O_K(\eta)$ por (12). La criba tiene coste acotado para los dos representantes de cada nivel y $y\le 2K(1+2\eta)$ incluso en las excepciones. En consecuencia, sumando por los $p$ elegidos de cualquier $P$ y descontando el sobrante del núcleo,
$$
 \sum_i\left| E1_{F(P\cap C_i)}R_{\mathcal A}-s_{P\cap C_i} b_{i+1}\right|
 \le O_K(\eta+\tau)+o(1)+\sum_i t_i(b_i-b_{i+1}).
$$
El último término es $\le2\max_i t_i=o(1)$. Tomando $P=C$ y haciendo pequeños $\eta,\tau$ se obtiene $\sum_i|b_i-(1+t_i)b_{i+1}|=o_{\mathbb P}(1)$. La iteración hacia atrás da $b_{i+1}=\exp(T-r(p))b_{m+1}+o_{\mathbb P}(1)$ uniformemente para $p\in C_i$, por los productos y la masa del propio bloque. Volver a cualquier $P$ prueba el control de la suma algebraica del interior de (F) sobre cada $\mathcal A$. Tomar por separado los segmentos de cada signo da (F). Los pagos de esta igualdad llevan $\rho$ también en las primeras incidencias, a diferencia de (A).

Estos dos refinamientos dependen solo de la propuesta de este apartado y siguen pendientes de revisión independiente. El segundo no afirma esa igualdad si los primos de $C$ preceden a los de $B$.


## 9. Fuentes, controles y relevo

**Crédito y cobertura.** Las mejoras originales de B-185 corresponden a primer_libre. La inversión y las tres muestras proceden del orquestador en B-180, la criba y la ley de poisson_altos en B-163 con los dictámenes de B-163 y B-167. Los antecedentes de la muestra de segmentos, de las omisiones y de la función en los supervivientes están respectivamente en B-79, [B-170](../../packets/omisiones2/informe.md) y [tapado §7](../tapado/informe.md). No uso las ampliaciones pendientes de esos revisores. El primer dictamen histórico de B-180 solo se conserva en parte. Leí todo el texto conservado, el segundo dictamen y la respuesta a sus reservas.

El dictamen de B-185 no es una lectura parcial. Comprobé los dos ficheros objeto de examen, su recibo y los trece antecedentes del manifiesto del autor que siguen, incluidos los dos documentos de alcance. Huellas SHA-256 desde la raíz de la copia.

~~~text
cf15caa49a1456ef12469a525ee90560ee94f75814e504b5262bbcb37d02692e  research/packets/primer_libre/informe.md
04043b892add02b6627f76a24b04aab4ef080ad5c1178a7ce9d1f20f6f572604  research/packets/primer_libre/verificar.py
026f0689ce14035599dfa7f8933a0e030c4ebed5818392c361eb6246fa30e67c  research/packets/primer_libre/gate0_receipt.json
34bfe2bb3bffb2a0a06ddeec134a19a26103429af689a3a5a480eef33df3e26c  research/packets/primer_acierto/informe.md
9b7bb88a11c033e86e1136c194c4709921a2585218999be69cfa3e81a1df70fc  research/packets/primer_acierto/verificar.py
614dcbd44412aaf79406f4daa4d32c071781cca5f2723a6d07652bd97e49e076  research/packets/omisiones2/informe.md
7c93fb698e767679f5ac6887ac1b690f19baf652d9d739d578cad4d83aaf9185  research/packets/poisson_altos/alcance.md
64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0  research/packets/poisson_altos/informe.md
179bdfa54cc781fa3507c6aa2e66a12adaa600a033be1599788f4ecc59a9eec4  research/reviews/primer_acierto/inicio.md
3d74fc5aa511926cb4208f632bd82c3fcd92c80b703bb76a5abe2b4bc296f8c7  research/reviews/primer_acierto/dictamen.md
1761128d36467ac71406dad644dc08a6bd75bedeb90ba92b612a03a64b74180e  research/reviews/ley_altos/informe.md
02aa403a32e5c28ae17649aad8a0b3e82a7e454c17ace75ee45037e876f56f94  research/reviews/ley_altos/relevo_omisiones.md
dd6f38a31a9653478284b6f108799ff3031c447db6216d6feab2dc66d9bd9dec  research/reviews/criba_altos/informe.md
e09f27d311f5768bf0518aa06bb13d3a8f58bab269455a9c2fdae8bb4df7bb28  research/reviews/tapado/informe.md
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
bec1e7e588972677e70e6cb79749c020160b3e153a4f8c3b7e201c3c563355f0  research/packets/primer_acierto/alcance.md
~~~

Adicionalmente, leí completos el informe de B-75 y los controles indicados abajo. Como antecedentes históricos indirectos consulté B-72 §1, B-102 hasta §2, B-161 §§5 y 7, y B-162 §§4–6. De estos últimos la lectura fue selectiva, igual que la del diario, el catálogo y los intentos. Las entradas matemáticas necesarias para este dictamen se reconstruyeron arriba. No comprobé resultados externos citados solo en ampliaciones ajenas al alcance.

~~~text
b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9  research/packets/universales/informe.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1  research/reviews/ley_grado/informe.md
38c23a3d715957517bb978b49587c03fd92f840154ee9f699c09210b61dac196  research/packets/menus/verificar.py
af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9  research/packets/poisson_altos/verificar.py
c4702ee5cfb8df93f5ee6b19ab85d15cda6f960db3d852e25b2350ae0e2fc011  research/packets/omisiones2/verificar.py
23234667f3496c999e5f1b6eef790448b6989e800666721ecdb5f00652c9b6e1  research/reviews/segmentos/control.py
~~~

**Ejecución.** Con Python 3.12.14 ejecuté desde la raíz para cada programa de la tabla los cuatro modos siguientes. Cada programa dio 0 y CONTROL_OK en modo normal, 10 y VIOLATION en el ensayo adversario, sin salida de error. Las salidas estándar de cada pareja fueron idénticas con y sin optimización.

~~~sh
python3 -B "$programa"
python3 -B "$programa" --self-test
python3 -B -O "$programa"
python3 -B -O "$programa" --self-test
~~~

| Programa | SHA-256 de la salida positiva |
|---|---|
| research/packets/menus/verificar.py | 0a6c3a544bdc86b4e232b9e7ce9c13aca4b7932ffd09c5005647332bef34e787 |
| research/packets/poisson_altos/verificar.py | 4daff635718e683a0b9bf4856d0401c7851cbd01546b1936a483d99c9c95df15 |
| research/packets/omisiones2/verificar.py | 17c41da130f257db0a869e6772a1f41e2cf2d1856d40a5b49edd67eec60b3ab8 |
| research/packets/primer_acierto/verificar.py | 78009cd2aafb5757745bca2c297cac8e60fd96c14b664b3c556c5d4c88377a0a |
| research/packets/primer_libre/verificar.py | 72a8c0b2f135fc1c821b9bdcca4403f1f470c93072e93208702f4e87757ab4fd |
| research/reviews/segmentos/control.py | fc95dacad4df632c0a69cc9f220be9d7aa6500fab0611849930960eddc4dcd27 |

El control de B-180 reprodujo 96 inversiones y el fallo al incluir la fila propia en el prefijo. El de B-185 reprodujo 6 976 consultas y 32 768 cortes, con márgenes 311805 y 297 en unidades de $10^{-12}$. Reproduje la falsación del autor al sustituir el último representante por el primero en el primo 23. La salida positiva de B-185 coincide con el recibo.

El [programa independiente](control.py) usa enteros y fracciones, sin importar otros controles. Sus salidas son las siguientes.

~~~text
CONTROL_OK cambios_sin_H=480 primeros=1536 muestras=23552 covarianzas=31 agrupados=115 consultas=17546 propias=232 tangentes=310 familias=98304 variaciones=16384 defectos=12172 familias_locales=56832 extras=696 combinaciones=147456 defectos_orden=104480 recortes=49152 mejoras=16704 perfiles=512 primero_falla=231 márgenes_1e-14 (23089, 31180579, 29705, 82, 70)
VIOLATION: cambio de primer acierto al recortar p 19 puntos [1]
~~~

* En $n=121$ se recorren los $2^9$ perfiles de residuos cero o uno de §6. Para cada uno se calcula el máximo defecto $e$ de (20) sobre todas las subfamilias de segmentos y etiquetas, maximizando en estas últimas mediante las partes positivas. Se verifica la cota finita con $3e$ para los 32 conjuntos comunes de etiquetas de cada perfil. En 12 172 de las 16 384 comparaciones hace falta un error positivo. El ensayo adversario tiene huella de salida e8d2a6607b51ed17bb15b25cbb437d7fd1b799ed84c7f33b9c86f2b450b5eb12.
* Para los 31 perfiles de índice múltiplo de 17, empezando en cero, se contrastan las esperanzas y segundos momentos de las muestras de segmentos con probabilidad $1/5$, tanto de la unión como de la suma lineal ponderada. Al incluir la fila propia del 17 se observan covarianzas. En las mismas configuraciones se comprueban las alturas $(4,4,4)$ y $(2,3/2,1)$, con tasas de muestreo crecientes y cotas de oferta no monótonas. Se usa $k_0$ exacto y cero como minorante de los demás $k_d$. Las tangentes y (8a) admiten el defecto local positivo de (15) y el coste $W\sum t_i^2/2$ de reemplazar el logaritmo por la masa.
* Para §8 se prueban $K=1,3/2,2$ en tres tramos. En cada $j$ y subfamilia se suman los defectos positivos por primo de (C) para $k\le j$ y de (D) para $k>j$. Al retroceder en los productos, el defecto del tramo $k>j$ tiene coeficiente a lo sumo $(1+\sum_{i\le j}t_i)\prod_{j<i<k}(1+t_i)$. Se toma el peor coste por subfamilia de cada $j$. El programa calcula los pesos por productos exactos y los cargos de los tramos estrictamente anteriores, aún sin el paso a la integral. Comprueba (A), (B) y (E) en esa versión discreta con los costes propagados. La prueba de (F) y todos los pasos de uniformidad asintótica son escritos.
* Para las constantes se encierra $\log r=-\log(1-x)$, $x=1-1/r$, sumando hasta el grado 150 y acotando el resto por $x^{151}/(151(1-x))$. Se invierten las cotas positivas de $e^t$ con suma hasta el grado 20 y cola $\le t^{21}/(21!(1-t/22))$. Al minorar $f$ se mayoran ambos logaritmos. Al minorar $\delta$ se mayora la exponencial sustraída. Se toma la orientación inversa para el extremo inferior del cruce. Las cinco cifras finales son partes enteras de márgenes inferiores para B-180, (4), el exponencial con hipótesis y los dos signos de §7 en unidades de $10^{-14}$.

También ejecuté estos controles locales.

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/segmentos/informe.md
git diff --no-index --check /dev/null research/reviews/segmentos/control.py
python3 -B tools/verification/packet_gate.py check --script research/reviews/segmentos/control.py --doc research/reviews/segmentos/informe.md --allow-no-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/primer_libre --strict-warnings
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El contraste de espacios no dio diagnósticos en la versión entregada. En los dos ficheros nuevos la diferencia contra el vacío devuelve 1. Los dos controles técnicos pasaron sin errores ni avisos, con recibo del autor y sin recibo del revisor. El control público de esta copia indicó 1 804 archivos, 344 módulos, 169 lemas y objetivos, 47 investigaciones y 4 reservas. Estos controles comprueban aspectos técnicos y casos finitos. La justificación asintótica es matemática escrita. No ejecuté Lean, ni hice cambios de estado, commits o publicación.

A las 15:56 UTC la referencia local principal había avanzado a 621b71cd0c6ef81d71eeecf6a9ecb3fc2990f8e6, versiones 31/6/55. El cotejo de diferencias mantiene las fuentes examinadas y la reserva. Se entrega sobre la cabeza asignada 51e44119ea6a306809b8ede0927fb99162f61296.

**Primer paso siguiente.** Revisar por separado §§7–8, sobre todo (D), la selección de los prefijos y los límites de altura. Para avanzar hacia el factor exponencial de B-180, en el caso en que todos los primos de $C$ precedan a $B$, buscar una consecuencia aritmética de (17) que fuerce para algún $P$ común una discrepancia de (19) separada de cero. Esto excluiría la igualdad racional en ese régimen. El ejemplo de §6 impide reemplazar ese paso por elecciones distintas de $P$ según el segmento. Excluir la igualdad por sí solo aún dejaría abierta la cota exponencial. Se mantienen la cota general $1/e$ y las dos preguntas de Erdős.
