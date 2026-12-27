# Varios bloques y candidatos que sirven en todas las filas

Codex, lectura_anclaje, 26 de diciembre de 2026. Ampliación propia, pendiente de otra revisión, separada del [dictamen sobre B-216](informe.md). Mantengo sus bandas y notación. Distingo dos conjuntos de residuos. El de [equilibrio](../equilibrio/traslados.md) usa un solo tramo de $BY$ índices. El del §3 usa las filas de todos los primos de $P$ y exige un único residuo de $h$ en coordenadas de $[1,n]$.

* En un tramo, la fracción media de candidatos $\sum_h|M_h|/h^2$ admite el tope $\ll \min(\delta_X,\tau)n^{-0{,}006}\log\log n/\log n$. No se ha eliminado el primer residuo. Se pueden incluso imponer aciertos en todos los bloques para un número de primos de masa recíproca pequeña que se cuantifica en §2.
* Al exigir coherencia en todas las filas, para $U_1\to0$ la media ponderada del **número** de candidatos de tolerancia $1/100$ es eventualmente inferior a $39{,}599$, aun añadiendo el minimizante propio si falta. En más del $1\,\%$ de la masa de $D$ hay de una a 39 opciones. El criterio de coste conjunto es equivalente al de pérdida pequeña con un error de potencia. Todo esto todavía admite una opción en cada primo.

## 1. Sumar varios bloques antes de contar residuos

Fijo $N=BY$ y cualquier vector de clases de $Q$ con grados $X$ y cualquier conjunto admisible $J$. En el tramo $[0,N)$ pongo
$$
 E_0=\{u\in\bigcup_{i\in J} I_i:(1+X(u))^{-1}\le2\tau\},\qquad 0<\tau\le1/4 .
$$
El umbral implica $X(u)\ge1/(4\tau)$ en $E_0$. Con $M_h=\{z:c_h(z)\le\tau\}$, sostengo
$$
 \boxed{\quad\sum_{h\in D}\frac{|M_h|}{h^2}
 \ll \min(\delta_X,\tau)\frac{H}{N}\frac{\log\log n}{\log n}.\quad} \tag{N1}
$$
La estimación se puede combinar con (6) tomando la mejor de las dos cotas. En la aplicación $\eta\ge n^{-0{,}001}$ y $\tau\asymp\eta$, el techo pasa de $O(\eta^2)$ a $O(\eta n^{-0{,}006}\log\log n/\log n)$.

**Un solo conjunto de prueba.** Al sumar $X$ en las envolventes disjuntas, se obtiene
$$
 \frac{|E_0|}{|J|Y}
 \le \min\left(\delta_X,\ 4\tau\left[(1+H/Y)s_Q+|Q|/Y\right]\right).
$$
El corchete es menor que $1/4$ eventualmente por $\log(47/39)<8/39$. Para $z\in M_h$, al menos la mitad de los $|J|m_h(z)$ índices de la media están en $E_0$. Son distintos en coordenadas absolutas y todos son $z\bmod h$. Con $m_h(z)\ge 3Y/(4h)$ eventualmente,
$$
 N_h(z)-|E_0|/h\ge |J|Y/(8h),\qquad
 N_h(z)=\#\{u\in E_0:u\equiv z\bmod h\}.                              \tag{N2}
$$
La ganancia de sumar **antes** es que la desviación que se eleva al cuadrado es del orden de $N/h$, incluso si los fallos se concentran en algunos bloques.

**Estimación de muestreo.** Para $R\le h<2R$ en una de las bandas diádicas del dictamen,
$$
 \sum_{h}h\sum_{z\bmod h}(N_h(z)-|E_0|/h)^2
 \ll R^2\,\frac{\log\log n}{\log n}\,|E_0|.                            \tag{N3}
$$
Sin el factor logarítmico basta la gran criba de [B-75 (4)](../../packets/universales/informe.md) pues $R^2\gg N$. Doy la prueba con el factor. La izquierda es la suma de $|F(a/h)|^2$ con $F(\theta)=\sum_{u\in E_0}\exp(2\pi i u\theta)$, $1\le a<h$, por ortogonalidad. Parto el círculo en $N$ intervalos de longitud $1/N$. Si cada uno contiene a lo sumo $L$ fracciones, la suma es $\le L(N+4\pi N)|E_0|$. En cada intervalo la altura se acota por la media de $|F|^2$ más la integral allí de $2|FF'|$. Sumar y aplicar Cauchy y Parseval da lo indicado.

Para contar las fracciones a distancia $\le1/N$ de un centro real $\theta$, por palomar entre los múltiplos $j\theta$ con $0\le j\le\lfloor\sqrt N\rfloor$ existe $b/r$ reducido con $1\le r\le\sqrt N$ y $|\beta|=|r\theta-b|\le2/\sqrt N$. Uso representantes reales de $a/h$ cercanos a $\theta$, permitiendo sumar enteros. Pongo $V_0=\max(r/N,|\beta|)$. En toda fracción contada
$$
 k=ra-bh\ne0,\qquad |k-h\beta|\le2Rr/N,\qquad |k|\le4RV_0.
$$
La no anulación usa $h$ primo mayor que $r$ y $h\nmid a$. Así hay a lo sumo $8RV_0$ valores de $k$, sin término aditivo. Fijado uno, $h$ queda en una única clase módulo $r$, en un intervalo de longitud a lo sumo $4Rr/(NV_0)$. Si $V_0=r/N$ sirve toda la banda, y en el otro caso se despeja $h$ en la segunda desigualdad. El numerador se recupera de $k,h$. Para $r=1$ se usa la clase universal.

La cuenta por clase de primos en ese intervalo es
$$
 \ll \frac{R}{NV_0\log n}\frac{r}{\varphi(r)} .
$$
En efecto, la longitud permitida dividida por $r$ es $\gg R/\sqrt N\gg n^{0{,}237}$ al ampliar a la cota anterior. Se usa el cuadrado de criba del §2.3 del dictamen con corte $Z=\lfloor n^{0{,}02}\rfloor$, restringiendo todos los divisores a coprimos con $r$. El error $O(Z^4)$ cabe en el término indicado. La suma $G(Z;r)=\sum_{m\le Z,(m,r)=1}\mu(m)^2/\varphi(m)$ es al menos $G(Z;1)\varphi(r)/r$ al separar la parte que divide $r$ de los enteros libres de cuadrados y acotar su suma por $\prod_{p\mid r}(1+1/(p-1))=r/\varphi(r)$. Las clases no coprimas no contienen ningún $h>r$. Finalmente $r/\varphi(r)\ll\log\log n$. Para los primos hasta $\log n$ se usa $\sum_{p\le x}1/p=\log\log x+O(1)$ por la sumación parcial del dictamen y la convergencia de $\sum p^{-2}$. Los demás divisores primos de $r$ son a lo sumo $\log_2 r$ y su suma de recíprocos es acotada. Esto prueba $L\ll (R^2/N)\log\log n/\log n$ y por ello (N3).

Cada término marcado en (N3) cuesta $\gg N^2/h$ por (N2). Por tanto la contribución a (N1) de una banda diádica es $\ll R |E_0|N^{-2}\log\log n/\log n$. Sumar la serie geométrica hasta $H$ demuestra (N1). Si se aplicase la cuenta a cada bloque por separado se perdería el factor $1/B$.

## 2. Qué permite aún la escasez en una fila

**Asignaciones reales con testigos reservados.** Para $K\ge1$ entero fijo hay un conjunto de $h\in D$ de masa recíproca $\asymp n^{-0{,}035}/(K\log n)$ para el que, dados de antemano un residuo por $h$ y cualquier perfil inicial de $Q$, se pueden cambiar clases de $Q$ de masa $O(1/\log n)$ y conseguir $X(u)\ge K$ en **todos** los puntos de esos residuos en $[0,N)$. Así todos estos $h$ tienen un candidato de coste $\le1/(1+K)$ para cualquier $J$. Si el perfil inicial tuviera $\delta_X=o(1)$ para algún $J$, se conservaría esa condición, sin asegurar la misma tasa ni la procedencia de un minimizante global.

En efecto, hay $\gg n^{0{,}470}/\log n$ primos disponibles en $(n^{0{,}470}/C,n^{0{,}470}]$ para una constante $C$ grande. Basta usar $s_{(a,b]}=\log(b/a)+O(1/\log n)$ con error uniforme para $0{,}38\le a<b\le0{,}5$ por la misma sumación parcial, y tomar $\log C$ fijo suficientemente grande. Lo mismo da masa $\gg1/\log n$ de $h$ en $(n^{0{,}490},C n^{0{,}490}]$. Escojo allí una masa hasta rebasar $\lambda n^{-0{,}035}/(K\log n)$ con $\lambda>0$ fija suficientemente pequeña. El exceso es $\le n^{-0{,}490}$. Cada fila necesita a lo sumo $2KN/h$ primos distintos de $Q$, reservando $K$ nuevos por índice y dando a cada uno su clase por ese índice. Caben por $0{,}505-0{,}035=0{,}470$. Los cambios añaden a $\delta_X$ a lo sumo $(1+H/Y)$ veces su masa más $|Q|/Y$. A la inversa, con testigos reservados sin reutilizar primos entre demandas, cada fila completa necesita $\ge KN/(2h)$ testigos. La masa alcanzada es del orden máximo con esa restricción por $\pi(n^{0{,}470})\ll n^{0{,}470}/\log n$.

**Tamaño de un solo bloque de (R).** En una hipotética sucesión de elecciones libres de $Q,D$ con $\Phi=o(1)$ en $Y$ índices, se pueden tomar $Y'=\lfloor n^{0{,}4995}\rfloor$, $B'=\lfloor n^{0{,}0005}\rfloor$. Cabe $N'=B'Y'\le Y$ por integralidad y $N'/Y\to1$. El tramo inicial tiene coste medio $o(1)$, luego la misma selección por media y paridad y los mismos bordes dan (5) en esta nueva escala con lado derecho $O(\Phi+n^{-0{,}0005})$. En la criba del traslado $R^2/N'\ge n^{0{,}480}$, y en (N1) el cociente $H/N'$ es $O(n^{-0{,}001})$. Una separación uniforme del primer residuo para esta escala sí excluiría $\min\Phi=o(1)$ en un solo bloque original. Queda abierta para ambas escalas.

## 3. Conservar todas las filas de anclaje en coordenadas originales

Pongo $R=(A\cup T)\setminus D$, $s=s_R$, $S=s+s_D$, $\rho=n^{-0{,}002}$. En $[1,n]$ uso $E$ para la media uniforme. Fijo cualquier clase por primo de $R$, sin suponer de momento que las superiores sean minimizantes. Escribo
$$
 l=D_R,\quad b=D_P,\quad x=D_Q,\quad g=(l-1)_+,\quad
 w_R=E g,\qquad
 C_h(z)=\frac{h}{s_P} E\left[1_{u\equiv z\bmod h}\frac b{1+x}\right]
 \quad(h\in D).
$$
Esta consulta solo usa las clases de $P,Q$. En una fila $u=b_p+p j$ el residuo de $j$ debe ser $(z-b_p)p^{-1}\bmod h$, **con el mismo $z$ para todos los $p$**. Si se empieza el tramo en $j_0$ se resta además $j_0$. Cada bloque que se desplace por un múltiplo de $h$ mantiene ese residuo local.

Para ver directamente los bloques en $C_h$, se puede dividir cada fila completa en intervalos consecutivos de $h\lfloor Y/h\rfloor$ índices, todos alineados por $h$, admitiendo una cola. La fila tiene $\lfloor n/p\rfloor$ o $\lceil n/p\rceil$ sitios. La cola aporta a cada consulta, sumando todos los $p$, a lo sumo
$$
 \frac{h |P|}{n s_P}(Y/h+1)=O(n^{-0{,}01}).
$$
Así queda una media de consultas por bloques ponderadas por su número de índices de la clase y normalizadas por $n s_P/h$. Su peso total es $1+O(n^{-0{,}01})$ por la cuenta de parejas y la misma cola. Ya no se escoge una parte $J$ de una sola fila.

### 3.1. Comparación lineal

Para una lista auxiliar $\mathcal B$ de residuos distintos en cada $h\in D$, incluidas listas vacías, sean $k_h$ las cantidades, $m$ su grado y
$$
 \beta=\sum_h k_h/h\le3,\qquad
 J_{\mathcal B}=\sum_{(h,z)\in\mathcal B} C_h(z)/h,\qquad
 M=E1_{l>0}m,\qquad W_{\mathcal B}=E(l+m-1)_+ .
$$
La lista permite comparar muchas alternativas. El problema original sigue exigiendo una por primo. Afirmo
$$
 \boxed{\quad W_{\mathcal B}+\rho\asymp w_R+J_{\mathcal B}+\rho,\qquad
 J_{\mathcal B}\ge c-\sqrt{1+(c-1)^2}-O(w_R+\rho),\quad c=s+\beta.\quad} \tag{N4}
$$
La segunda usa la integralidad de [B-204 §2](../entera_cuarta/informe.md). Hay que justificar el cambio de la unión a la media recíproca antes de aplicar esa cuenta.

Defino
$$
 e=\frac{b x}{s_P(1+x)}-\frac{g}{s},\qquad \epsilon=w_R+\rho.
$$
Esta función se anula en $l\le1$ porque $P,Q$ son disjuntos. Valen uniformemente
$$
 E|e|+E e^2+|E e g|\ll\epsilon,\qquad
 M/s=J_{\mathcal B}+E e m+O(\rho).                                      \tag{N5}
$$
Para el primer momento basta $|e|\ll l1_{l\ge2}$. Para el segundo, en $l\ge2$,
$$
 e=\frac{b-(s_P/s)l}{s_P}+\frac1s-\frac{b}{s_P(1+x)}.
$$
Los cuadrados de $b-(s_P/s)l$ y $x-(s_Q/s)l$ recortados a $l\ge2$ tienen media $O(\epsilon)$ por §2.1 del dictamen con $R$ en lugar de $A\cup T$. También
$$
 E1_{l\ge2}\frac{l^2}{1+x}\ll\epsilon,
$$
pues $(s_Q/s)^2 l^2\le2(x-(s_Q/s)l)^2+2x^2$ y $x^2/(1+x)\le l$. Esto controla el cuadrado pendiente, y permite retirar el denominador en $E e g$ con error $O(\epsilon)$, en el sentido de sustituir $x/(1+x)$ por uno. Se tiene $E b g=s_Ps+O(\rho)$ por los pares distintos, pues $b g=b(l-1)$. Además $E g^2=s^2-w_R+O(\rho)$. Las dos contribuciones principales a $E e g$ se cancelan. Por último,
$$
 E e m= E b m/s_P-J_{\mathcal B}-E l m/s+ M/s .
$$
Los dos recuentos de pares dan $\beta+O(\rho)$ tras dividir por sus respectivas masas. Se usan $\sum k_h\le n^{0{,}499}\beta$ y un error de $1/n$ por pareja. Así sale (N5).

Pongo $F=(l+m-1)_+-g$, de modo que $F=m$ en el soporte de $e$. Para $a\ge0$ acotado y $d_0=\sum_h(k_h/h)^2$, la identidad puntual de §2.1 del dictamen y la cuenta de clases distintas dan
$$
 2(1+a)M= E(F-ag)^2+E F+a^2w_R-(\beta-as)^2+d_0+O(\rho).
 \tag{N6}
$$
En cada módulo las clases distintas son disjuntas, lo que descuenta $k_h^2/h^2$ del segundo momento factorial. La diagonal de $R$ es $O(\rho)$. Con $a=\beta/s$ y (N5), el término $2s(1+a)E e m$ es a lo sumo
$$
 \tfrac12 E(F-ag)^2+O(\epsilon)
$$
por $E e m=E e(F-ag)+a E e g$. Absorber el cuadrado en (N6) da $W_{\mathcal B}\ll J_{\mathcal B}+\epsilon$. En sentido contrario $M\le W_{\mathcal B}$ y $w_R\le W_{\mathcal B}$, por lo que (N6) controla el cuadrado y (N5) da $J_{\mathcal B}\ll W_{\mathcal B}+\rho$. Esto prueba la primera parte de (N4).

Para la segunda, mantengo $a$ libre y uso
$$
 L=(F-ag)^2-F+(a+1/4)g.
$$
Si $g=0$ vale $F(F-1)\ge0$. Si $g\ge1$ vale $(F-ag-1/2)^2+(g-1)/4\ge0$. Como $E F\ge c-1-w_R-O(\rho)$, (N6) implica
$$
 2(1+a) M\ge 2(c-1)-(\beta-as)^2+E L-O(\epsilon).
$$
En (N5) ahora se escribe $E e m=E e(F-ag-1/2)+O(\epsilon)$. El primer término multiplicado por $2s(1+a)$ queda acotado por $E L+O(\epsilon)$, porque $g\ge1$ en el soporte de $e$. Esta absorción conserva el error **lineal** en $\epsilon$. Resulta
$$
 J_{\mathcal B}\ge c-\frac{t^2+1+(c-1)^2}{2t}-O(\epsilon),\qquad t=s(1+a).
$$
Tomo $t=\sqrt{1+(c-1)^2}$, admisible porque $s<1$ eventualmente y $s\asymp1$. Así se verifica (N4) para listas de hasta la masa declarada, sin tope en cada $k_h$.

### 3.2. Un número acotado en media

Vuelvo a todas las elecciones minimizantes de B-216, con $U_1\to0$. Se tiene $w_R\ll U_1+\rho$ y, para la lista de las clases propias $b_h$, la primera mitad de (N4) da $\sum_h C_h(b_h)/h\ll U_1+\rho$. En cada $h$ tomo como candidatos adicionales los $z\ne b_h$ con $C_h(z)\le\tau$, para $0\le\tau\le1/4$. Denoto por $r$ su masa recíproca conjunta. Con
$$
 B_\tau(S)=
 \frac{2(1-S)}
 {1-\tau S+\sqrt{(1-\tau S)^2-2\tau(2-\tau)(1-S)}}
$$
sostengo
$$
 r\le B_\tau(S)+O(U_1+\rho).                                           \tag{N7}
$$
Para cada sublista de adicionales de masa $y\le 2+o(1)$, adjunto las clases propias. En (N4) se tiene $c=S+y$ y $J_{\mathcal B}\le\tau y+O(U_1+\rho)$. Reordenar y elevar al cuadrado, con ambos lados no negativos y acotados, da
$$
 p(y)=\tau(2-\tau)y^2-2(1-\tau S)y+2(1-S)\ge-O(U_1+\rho).
$$
Si $r\ge2$ se puede rebasar o alcanzar dos con exceso $\le n^{-0{,}490}$, contra $p(2)\le-1/4-S$. Así $r<2$ y se toma $y=r$. En $[0,2]$ la derivada está acotada por una constante negativa uniforme porque $S<0{,}4$ eventualmente y $\tau\le1/4$. El cero en este intervalo es precisamente $B_\tau(S)$, también para $\tau=0$. Esto da (N7).

Se obtiene la media de candidatos contando el propio aun si no cumple el umbral, con pesos $1/(h s_D)$, en forma $1+r/s_D$. Tomando $S\to\log(499/368)$ y $s_D\to\log(499/490)$ resulta un límite superior estrictamente menor que $39{,}212$ para $\tau\to0$, y menor que $39{,}599$ para $\tau=1/100$. Para este último umbral, tener 40 o más requiere al menos 39 adicionales. El límite superior de la fracción correspondiente es menor que $38{,}599/39<0{,}99$. Por Markov la clase propia pasa el umbral salvo en masa $o(1)$. El [control](control.py) contrasta las cifras con racionales.

### 3.3. Variar las bandas incluso después de ver el residuo

La cota anterior persiste para la **unión** de las listas al cambiar las dos subbandas. Para intervalos de primos $P'\subseteq P,Q'\subseteq Q$ con $s_{P'},s_{Q'}\ge\mu>0$, defino $C_h^{P',Q'}(z)$ como $C_h(z)$ usando $P',Q'$ en sus tres apariciones. Supongo $\mu\le\min(s_P,s_Q)$ y $\epsilon=w_R+\rho\to0$. Para toda lista $\mathcal B$ de masa $\beta\le3$,
$$
 \boxed{\quad
 \sum_{(h,z)\in\mathcal B}\frac1h
 \sup_{P',Q'}\left|C_h^{P',Q'}(z)-\frac h s E[1_{u\equiv z\bmod h}1_{l>0}]\right|
 \ll \frac{\sqrt\epsilon\log(2/\epsilon)}{\mu}.\quad}                    \tag{N8}
$$
La estimación sirve para $\mu$ fijo e incluso para $\mu\to0$ si $\sqrt\epsilon\log(2/\epsilon)=o(\mu)$.

**Una estimación máxima sobre los intervalos.** Para $I\subseteq R$ pongo $d_I=D_I-s_I l/s$. En cualquier colección disjunta de tales subconjuntos,
$$
 E1_{l\ge2}\sum_I d_I^2\ll\epsilon.
$$
Para cada primo $p\in R$, el vector $v_p=(1_{p\in I}-s_I/s)_I$ tiene norma euclídea $\le2$ por disjunción. En la expansión del cuadrado el coeficiente cruzado es $\langle v_p,v_q\rangle$, de módulo $\le4$. El término principal fuera de la diagonal es $-\sum_p\|v_p\|^2/p^2$ por centrado, el error de redondeos es $O(|R|^2/n)$ y la diagonal recortada cuesta $\le8w_R$. Esto prueba la afirmación con constante independiente del número de partes.

Divido los primos ordenados de $R$ en grupos consecutivos hasta que cada uno rebase la masa $\sqrt\epsilon$, salvo quizá el último. Cada masa es $\le2\sqrt\epsilon$ pues $1/p\le n^{-0{,}368}<\sqrt\epsilon$. Hay $O(1/\sqrt\epsilon)$ grupos. Añado vacíos hasta una potencia de dos y agrupo en pares, luego en cuartetos y así hasta el total. Un intervalo de grupos completos se descompone en a lo sumo dos grupos por nivel tomando los bloques diádicos maximales que contiene. Tres o más del mismo nivel obligarían a que uno tuviese a su hermano dentro y no fuese maximal. En un trozo $I$ de un grupo extremo $J$ se tiene $|d_I|\le |d_J|+(s_J/s)l$. Por la desigualdad triangular en norma dos sobre $l\ge2$, pagando por el máximo de cada nivel a lo sumo la raíz de la suma de cuadrados, se obtiene
$$
 \left\|1_{l\ge2}\sup_{I\ \mathrm{intervalo}}|d_I|\right\|_2
 \ll \sqrt\epsilon\log(2/\epsilon).
$$
Los dos extremos parciales cuestan $O(\sqrt\epsilon)$ adicional, pues $E l^2=O(1)$ por el recuento de parejas.

Sea $e_{P',Q'}$ la función de (N5) con las dos subbandas. Sigue siendo nula en $l\le1$. En el resto, por $b'x'/(1+x')=(b'-s_{P'}l/s)x'/(1+x')+(s_{P'}l/s)x'/(1+x')$, con $b'=D_{P'},x'=D_{Q'}$, se tiene
$$
 |e_{P',Q'}|\le\frac{|d_{P'}|}{s_{P'}}+\frac1s+
                 \frac{1+|d_{Q'}|}{s_{Q'}} .
$$
En el último término se usó $l/[s(1+x')]=(x'-d_{Q'})/[s_{Q'}(1+x')]$. Así $\|\sup |e_{P',Q'}|\|_2\ll\sqrt\epsilon\log(2/\epsilon)/\mu$. Para cada $(h,z)$, la diferencia dentro de (N8) sin valor absoluto es
$$
 h E 1_{u\equiv z\bmod h}\left(\frac{b'}{s_{P'}}-\frac{l}{s}-e_{P',Q'}\right).
$$
El coste de los dos primeros términos agrupados es $O(\rho/\mu)$ uniforme por el resto chino. Para el último, al sumar con $1/h$ resulta a lo sumo $E m\sup|e_{P',Q'}|$. Basta Cauchy, ya que $E m^2\le\beta+\beta^2+O(\rho)$ incluso con varios residuos en un mismo primo. Esto prueba (N8).

**Comparación con el precio de la primera clase original.** Se puede sustituir el término de referencia de (N8) por $u_{h,z}/s_A$, donde $u_{h,z}=h E1_{u\equiv z\bmod h}U_A$ es el precio de B-196. En efecto, $g_A=(D_A-1)_+$ cumple
$$
 \|g_A/s_A-g/s\|_2\ll\sqrt\epsilon .
$$
En $l\le1$ la diferencia es cero, y en $l\ge2$ basta la estimación de $d_A$ con la cota $E1_{l\ge2}\le w_R$ para los indicadores restados. Los términos $D_A/s_A-l/s$ cuestan $O(\rho)$ por consulta tras multiplicar por $h$ y tomar la media en la clase. Cauchy con $m$ termina el cambio. Escogiendo la peor clase en cada $h$, con $\beta=s_D$, resulta en particular
$$
 \sum_{h\in D}\frac1h \max_{z\bmod h}\sup_{P',Q'}
       |C_h^{P',Q'}(z)-u_{h,z}/s_A|
 \ll \frac{\sqrt\epsilon\log(2/\epsilon)}{\mu}.                         \tag{N9}
$$
La estimación permite la elección posterior de subbandas y residuos, sin pagar su número en el error.

**Conclusión simultánea.** Si $U_1\to0$ y el error de (N8) tiende a cero, en la lista de clases propias la suma de los supremos de $C_h^{P',Q'}(b_h)$ con peso $1/h$ tiende a cero. En efecto $E m1_{l>0}\le W$ para esa lista. En el otro sentido, defino los adicionales por $\min_{P',Q'}C_h^{P',Q'}(z)\le\tau$ con $z\ne b_h$. En cualquier sublista de masa $y\le2+o(1)$, adjuntando las clases propias, (N8) da $M/s\le\tau y+o(1)$. Aplicar otra vez (N8) a las bandas completas da $J_{\mathcal B}\le\tau y+o(1)$. Por el argumento de (N7), la masa de todos esos adicionales es a lo sumo $B_\tau(S)+o(1)$. Así las dos cifras del §3.2 siguen vigentes para la unión. A tolerancia $1/100$ hay más de un $1\,\%$ de masa relativa de $D$ en que simultáneamente la **unión** tiene a lo sumo 39 opciones y la **intersección** contiene la clase propia. La intersección contiene esa clase salvo en masa $o(1)$ en todo $D$.

### 3.4. Primer paso pendiente

Eliminar el primer residuo no se deduce de (N7) ni de (N8). El término constante $1-S$ permanece positivo incluso con $\tau=0$, y la estimación ya incluye una clase por primo. El número medio de candidatos de §3 solo se refiere a consultas comunes en las coordenadas originales. Una fila individual del §1 no tiene por qué cumplir ese tope.

Bastaría separar de cero
$$
 w_R+\sum_{h\in D} \frac1h\min_z C_h(z)
$$
para todas las clases de $R$. Por la primera parte de (N4) esto equivale a separar la pérdida mínima en $A\cup T$, sin suponer cobertura. Un ensayo localizado es dividir tanto $P$ como $Q$ en dos intervalos fijos disjuntos de masa positiva y buscar una masa positiva de $h$ sin ningún residuo que puntúe $\le1/100$ en los cuatro ensayos. (N8) permite retener las cuatro consultas en una misma lista de tamaño acotado en media. La dificultad es obligar por la aritmética a que los cuatro conjuntos dejen de compartir su primera clase en suficientes primos. El producto de sus fracciones de residuos no controla su intersección sin otra hipótesis.
