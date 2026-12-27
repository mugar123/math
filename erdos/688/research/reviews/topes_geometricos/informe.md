# B-205 · El promedio de topes y los grados por celda

Codex, lectura_topes, 26 de diciembre de 2026. Revisión independiente del [§6 de lectura_borde](../borde_sufijos/informe.md) sobre (R2)–(R3) de B-202.

**Pregunta y ensayo inicial.** Para la banda alta fija con ofertas condicionalmente escasas y todo $C$ antes de $B$, quiero comprobar (S) uniformemente en todas las elecciones finales. Parto del defecto de (R2) para cada tope y lo comparo con un único minimizador por celda fijado al observar el perfil original. Un fallo posible sería que al cambiar de tope, el óptimo o el corte en grados impidieran esta comparación. Probaré además la frontera de los grupos, las cargas en bloques omitidos y una celda con $k+1$ escalas muy separadas. El criterio de parada es un dictamen sobre (S), el caso de $k$ grados repetidos bajo el umbral y el primer obstáculo a una extensión, con control de fallo exacto. El efecto buscado en el 688 es la recuperación del cargo $M$ en el modelo de ofertas.

**Dictamen favorable como prueba escrita.** Para cada tolerancia $\epsilon>0$ se puede fijar el número de topes antes de $n$ y acotar el defecto medio por $\Psi+\epsilon$ para todo $n$ suficientemente grande. Con hasta $k$ valores de grado $\ge2$ por celda bajo el umbral, se recupera $M\ge(e^T-1-T)v-o_{\mathbb P}(1)$. Fuera de ese umbral caben grados arbitrarios. Todo grado de una misma celda se evalúa con el mismo polinomio. El ejemplo de $k+1$ escalas conserva un defecto positivo en el modelo de medidas. El §5 contiene dos propuestas propias y una mejora de constante, separadas del dictamen.

## 1. Dominio exacto

En $I=\{1,\ldots,n\}$ escribo $E$ para media uniforme y $X_{p,z}$ para una clase módulo $p$ restringida a $I$. Se fijan $1/2<a<b<1$. En $(n^a,n^b]$ se revelan menús de clases en un orden fijo arbitrario con
$$
 \Pr(z\in\mathcal M_p\mid\text{ofertas anteriores})\le\beta_n n/p^2
 \quad\text{casi seguramente para cada }p,z,
 \qquad 0<\beta_n\longrightarrow0
$$
determinista. Tras la revelación se eligen familias disjuntas $H$ de primos hasta $n^a$ y $C,B$ en la banda, con $p<q$ para todo $p\in C,q\in B$. Cada primo usado lleva una clase, ofrecida en $C$ y libre en $H,B$. Caben omisiones y menús vacíos. El orden de tamaños asigna los primeros aciertos.

Sea $s_A=\sum_{p\in A}1/p$, $D_A=\sum_{p\in A}1_{X_p}$, $T=s_C$, $D=D_B$, $Y_0=\{D_H=0\}$, $Y_*=Y_0\cap\{D_C=0\}$ y $v=E1_{Y_*}1_{D>0}$. En $Y_0$ atribuyo cada punto tocado por $C$ al primer primo que lo toca. Escribo $F(p)$ por la parte de $p$, $F=\bigcup_{p\in C}F(p)$ y
$$
 M=\sum_{q\in C}\left(\sum_{p\in C,\ p<q}1/p\right)E1_{F(q)}1_{D>0}.
$$
Son los pagos del [§8 de B-193](../variacion/dictamen.md) a altura uno, pues al sumar en las filas de $B$ aparece $D/\max(1,D)=1_{D>0}$.

Pongo $L=\log(2n)$, $\ell=\frac12\min(L,\log(1/\beta_n))$, $V=\exp(L/\ell^{1/4})=n^{o(1)}$. Las filas de $B$ se parten íntegramente en segmentos etiquetados de términos consecutivos. El tope determinista de su número total cumple, para un entero $k\ge1$ fijo,
$$
 n^b\le N\le n^{\delta_*+o(1)},\qquad
 \delta_*=a+\frac{1-a}{R},\qquad
 R=\max(2k+1,4k-3). \tag{R3}
$$
En particular $R=3$ a una raíz, $b\le\delta_*<1$ y $N\le n/V^2$ eventualmente. Uso todos los segmentos, así el grado siempre es $D$.

Los bloques $(P_i,\min(2P_i,n^b)]$ parten de $P_i=2^{i-1}n^a<n^b$, $1\le i\le m$. Sean $C_i$ las filas de $C$ del bloque, $s_i=s_{C_i}$, $F_i=\bigcup_{p\in C_i}F(p)$, $w_i=\prod_{j<i}(1+s_j)$, $z_i=w_i-1$ y $\omega_i=P_i/(NL^2)$. El índice en $F_i$ es $i=i(x)$. Abrevio
$$
 Q_i=E1_{F_i}(D-1)_+,\qquad
 \mu(x)=\frac{z_i(D(x)-1)_+}{n}\quad(x\in F_i),\qquad
 Q=\sum_i z_iQ_i=\sum_{x\in F}\mu(x).
$$
Por Chebyshev y Mertens, $\max_i s_i\ll_a1/L$ y $T+s_B\le\log(b/a)+o(1)<\log 2$ eventualmente. Cada fila redondea una vez, $|ED-s_B|\le |B|/n\le n^{b-1}$. Así $Q\le(e^T-1)ED\le2$ para $n$ grande, incluso con elecciones posteriores.

Los bloques se parten en hasta $g_n$ grupos consecutivos, $g_n\log L/L\to0$, $g_n$ determinista. Cada grupo $J$ tiene un diccionario prefijado de hasta $\exp(R_J)$ particiones de $I$ en hasta $R_J/L^3$ celdas, con $R_J=\min_{i\in J}P_i$. Se eligen al final los perfiles, segmentos, grupos y particiones permitidas. Para cada celda $S$ uso $U=S\cap\bigcup_{i\in J} F_i$ y
$$
 P_t(d)=\prod_{\nu=1}^k(1-t_\nu d),\qquad
 t\in\mathcal T_k=
 \begin{cases}
 [0,1/2]&k=1,\\
 [0,1]^k&k\ge2.
 \end{cases}
$$
Estas son las restricciones de [B-202](../borde_sufijos/alcance.md), incluido el tope ampliado a una raíz. Un error uniforme tiende a cero en probabilidad si, para cada sucesión admisible y cada tolerancia positiva fija, la probabilidad de que alguna elección permitida la exceda tiende a cero. Ni el diccionario ni la cota condicional se eligen tras ver las ofertas.

## 2. Qué permite reutilizar (R2)

Reconstruí el paso desde [B-195 (15)](../../packets/cargos_tardios/informe.md) con los cortes del [§8 de lectura_tardios](../tardios/informe.md). Fijo $0<\eta<1/10$ recíproco de un entero. Para un tope $N'$ admisible, denoto su tasa en el bloque por $\sigma_i=P_i/(N'L^2)$, $s=1-\sigma_i$ y $G_{\sigma_i}(d)=\sum_{j=0}^{d-1}s^j$. La corrección es $b_{\sigma_i}(d)(1-P_t(d)^2)$, con $b_{\sigma_i}(d)=(d-1)_+s^d$.

**Bloques que no se someten a concentración.** Para el tope $N'$, escribo $D'=\max(1,N'/n^{\delta_*})$. Se omiten en ese paso los bloques con $P_i<n^a V(D')^{R/(R-1)}$ y, en cada grupo ya partido $J'$, los de $P_i<R_{J'}L^2$. El primer recorte se hace una vez en la banda. Con a lo sumo un corte adicional, la masa omitida es
$$
 O_a\left(\frac{1+\log V+\log D'+(g_n+1)\log L}{L}\right)=o(1).
$$
En los demás bloques la cota del módulo y del segundo momento relativo de B-195 §§2,5 necesita el factor
$$
 (p/n)\sigma_i^{-R} C_n
 \le 2 L^{2R} C_n (N')^R/(nP_i^{R-1})
 \le 2 L^{2R}C_n V^{1-R}\le V^{-1}
$$
eventualmente, con $C_n=\exp(O_\eta(L/\sqrt\ell))=V^{o(1)}$. Se usa $R\delta_*=1+(R-1)a$. Los momentos proceden de invertir los átomos binomiales de órdenes $2,\ldots,2k+1$ en $(d-1)(1-P_t(d)^2)$. Para $d\ge2$, si algún índice cumple $1/2<t_jd<2$, los coeficientes de los dos órdenes superiores son $O_k(d^{-2})$ y $O_k(d^{-1})$. Al cuadrar y usar $s^d d^{1+h}\ll_h\sigma_i^{-h} G_{\sigma_i}(d)$ dan exponentes $\le R$. Si $d\ge2$ y no hay tal índice, $\prod_j(1+t_jd)^2\le 9^kP_t(d)^2$ y basta el exponente $2k+1$. La media estimada $y=G_{\sigma_i}-(1-\eta)b_{\sigma_i}(1-P_t^2)$ domina $1_{d>0}$ y $\eta G_{\sigma_i}$.

El núcleo de [B-180 §2](../../packets/primer_acierto/informe.md) usa tres muestras de tasas $2\theta,2\theta,\theta$, $\theta=\sqrt\ell/L$, comunes a la banda. Sus medias son no negativas, con una unidad en el primer acierto y sobrantes de suma $\le2\eta$. La muestra de segmentos usa $\sigma_i$. Al suprimir la fila del primo consultado, cada moneda afecta a lo sumo una posición de su clase porque $pq>n$. Bernstein y el control del tamaño de las muestras proporcionan una palabra por bloque y perfil fijos. Tras partir un grupo se conserva la partición de su padre y se registra de nuevo el prefijo completo a la derecha. Identificar padre y corte cuesta $O(\log L)$ bits, con $R_J\le R_{J'}$. El logaritmo del número de palabras en cada bloque tratado es
$$
 O_{a,k}((R_{J'}+1)L+P_i/L+\theta P_i+\log L)+O_\eta(1)=o(\ell P_i/L).
$$
Cabe en la cola $\exp(-\lambda\ell P_i/L)$ de las listas prefijadas para $\lambda>0$ fijo. La [criba global de B-163 (4)](../../packets/poisson_altos/informe.md) se aplica al último indicador de supervivencia con $D>0$ de cada nivel redondeado de medias, en toda la banda. Es menor o igual que los anteriores de su nivel y retiene la media redondeada como minorante. Así se cubren todos los cortes y elecciones en el mismo suceso para cada tope. El error de la suma de las masas marcadas es $O_a(\lambda)+o(1)$ por $\beta_n e^\ell\le\sqrt{\beta_n}$.

Solo se paga la masa omitida en la izquierda de (14). A la derecha se añaden las medias omitidas por su signo. **No se descartan sus $Q_i$ ni sus pagos.** Las filas correspondientes siguen en los prefijos, en los índices de acierto y en $F$. Para los sobrantes, dentro de un grupo se conserva el parámetro y disminuye $1-\sigma_i$. Con pesos planos en el sufijo completo, la suma de $b_{\sigma_i}P_t^2$ en las celdas derechas al optimizar no supera la de $b_{\sigma_i}$ por comparación con $P=1$. Por tanto la suma de los sobrantes cuesta $O(\eta)ED$. Se eligen $\eta,\lambda$ suficientemente pequeños para la tolerancia y después $n$ grande, como en la prueba de (15). El control usa los óptimos de cada sufijo a su propia tasa, antes de introducir otros parámetros.

**Signo del telescopado.** Sean $u_i$ la proporción de supervivientes de $H$ y de los bloques anteriores con $D>0$, $u_{m+1}=v$, $e_i=(1+s_i)u_{i+1}-u_i$. Por disjunción de los $F_i$,
$$
 M\ge M_0=\sum_i s_i(u_{i+1}-v)
 =(w_{m+1}-1-T)v-\sum_i z_i e_i .
$$
En efecto $\sum_i w_i e_i=w_{m+1}v-u_1$ y $\sum_i e_i=M_0+(1+T)v-u_1$. Los pares intrabloque cuestan $\le\max_i s_i$, y $w_{m+1}=e^T+O_a(1/L)$ por $\sum_i s_i^2=O_a(1/L)$.

En el corte antes de $j$ se emplea (15) con pesos planos y la parte de $C$ desde $j$ como conjunto común de etiquetas. La máscara excluye **todo** primer acierto anterior. A la derecha el ahorro local a parámetros dados es
$$
 f_i(d,t)=d-G_{\sigma_i}(d)+b_{\sigma_i}(d)(1-P_t(d)^2).
$$
A la izquierda sirven parámetros cero. Sea $\Lambda_j$ la suma de los máximos planos de la derecha por las celdas heredadas. Con $E1_{F_i}D=u_i-u_{i+1}+Q_i$ queda $\sum_{i\ge j} e_i\le\sum_{i\ge j}Q_i-\Lambda_j+o_{\mathbb P}(1)$ simultáneamente. Los coeficientes $w_j-w_{j-1}$, $2\le j\le m$, son no negativos, de suma $\le e^T-1$. Su suma hasta $i$ es $z_i$. Evaluar todos los máximos derechos con un mismo parámetro por celda original permite sumar los $f_i$ con peso $z_i$, aunque alguno sea negativo. Solo después se maximiza ese valor ponderado. Así se obtiene
$$
 M\ge(e^T-1-T)v-\mathscr D(N')-o_{\mathbb P}(1),\qquad
 \mathscr D(N')=Q-\sum_{J,S}\max_{t\in\mathcal T_k}E1_U z_i f_i(D,t). \tag{R2}
$$
El signo es esencial. Se mayora la suma de deudas. No se aplica el pago de sobrantes de (15) directamente a pesos $z_i$ que pueden valer cero.

## 3. Comparación simultánea de los topes

Fijo $r\ge1$ entero. Para $0\le l<r$ uso $N_l=2^lN$. Cada sucesión cumple (R3) porque su cambio de exponente es $l\log 2/\log n=o_r(1)$. Todas admiten la segmentación original. En la estimación anterior $\log D'$ aumenta a lo sumo en $(r-1)\log 2$, y los bloques omitidos pueden cambiar de una prueba a otra. No cambian $F_i,M,v,w_i,Q_i$, las celdas, los dominios de parámetros ni las clases seleccionadas. La unión finita de los sucesos de fallo proporciona un mismo error $E_{n,r}=o_{\mathbb P,r}(1)$ para las $r$ minoraciones. No se precisa independencia entre ellas.

Para $d\ge2$ y $\sigma=\omega_i/2^l$ el defecto local antes de aplicar el peso $z_i$ en (R2) es
$$
 (d-1)-f_i(d,t)=A_\sigma(d)+(d-1)(1-\sigma)^dP_t(d)^2,\qquad
 A_\sigma(d)=\sum_{j=1}^{d-1}\big((1-\sigma)^j-(1-\sigma)^d\big).
$$
Esta identidad se usa multiplicando por $z_i$, sin dividir cuando se anula. En grados cero y uno el defecto es cero. El máximo de ahorro pasa a un mínimo de este defecto. En particular $0\le\mathscr D(N_l)\le Q$, pues $t=0$ da $G_\sigma(d)-1\le d-1$ en los grados positivos.

El primer sumando es no negativo. Para mayorarlo, por una parte $1-(1-\sigma)^{d-j}\le(d-j)\sigma$ y por otra $G_\sigma(d)\le1/\sigma$. Sale
$$
 \frac{A_\sigma(d)}{d-1}\le\min\left(\frac{\sigma d}{2},\frac2{\sigma d}\right).
$$
Al pasar de $l$ a $l+1$ se divide $\sigma d$ por dos. Hasta el último valor $\ge2$ la suma se acota por dos leyendo hacia atrás desde un término $\le1$. Desde el primer valor $<2$ cuesta a lo sumo dos leyendo hacia delante. Admite cualquiera de los tramos vacío y cuenta la igualdad una vez. Así el coste total geométrico en los $r$ ensayos es $\le4Q$.

Defino una vez, con las tasas **originales**,
$$
 \Psi=\sum_{J,S}\min_{t\in\mathcal T_k}
      \sum_{\substack{x\in U\\ \omega_{i(x)}D(x)<L^2}}
      \mu(x)P_t(D(x))^2.
$$
Los mínimos existen por continuidad y compacidad. Una selección por celda puede depender de todas las ofertas y del perfil final. Para cada $l$ la empleo como candidata tras haber obtenido (R2). El mínimo para esa tasa es a lo sumo el valor del candidato. Este sentido permite el cambio de óptimo, sin exigir que el candidato satisfaga por sí mismo el control probabilístico de sobrantes.

En la parte retenida basta $(1-\sigma)^d\le1$. En la descartada, **incluida la igualdad**, $\sigma d\ge L^2/2^{r-1}$. Para todo parámetro admisible y $2\le d\le n$, $|P_t(d)|\le d^k$. Por tanto la suma cuadrática de esa parte en cada tope cuesta a lo sumo
$$
 Q\,b_{n,r},\qquad b_{n,r}=n^{2k}\exp(-L^2/2^{r-1})=o_{k,r}(1).
$$
La estimación es puntual y se suma con la medida $\mu$. No lleva un factor adicional por el número de celdas. La media de los $r$ defectos queda acotada por $\Psi+4Q/r+Qb_{n,r}$. Así, en el mismo suceso,
$$
 (e^T-1-T)v-M-\Psi\le 4Q/r+Qb_{n,r}+E_{n,r}.
$$
Dada $\epsilon>0$, fijo $r$ con $8/r<\epsilon/3$. Para ese $r$ los parámetros auxiliares de (R2) se pueden fijar antes de $n$. Luego $2b_{n,r}<\epsilon/3$ eventualmente y $\Pr(E_{n,r}>\epsilon/3)\to0$. Se concluye uniformemente
$$
 \boxed{ M\ge(e^T-1-T)v-\Psi-o_{\mathbb P}(1). } \tag{S}
$$
También se puede usar $\min(\Psi,\mathscr D(N))$ intersectando los dos sucesos. No se demuestra una ordenación puntual entre ambos defectos.

## 4. Casos exactos y límites

**Hasta $k$ grados repetidos.** En cada $U$ basta que entre los puntos con $\mu(x)>0$ y $\omega_i D<L^2$ haya a lo sumo $k$ valores de $D$. Elijo sus recíprocos y completo por ceros. Todos los recíprocos son $\le1/2$. Se anula $\Psi$, aunque el mismo grado aparezca en muchos bloques con distintas tasas y por encima del umbral haya otros grados cualesquiera. El criterio de la fuente, que cuenta incluso los grados de peso cero, es suficiente. Para $\Psi=0$ la condición con pesos positivos es además necesaria, pues $P_t(0)=1$ impide tener más de $k$ raíces distintas. Esto no caracteriza la condición asintótica $\Psi=o_{\mathbb P}(1)$. Por ejemplo, si los grados retenidos con masa positiva de cada celda están en $[d_U,d_U+\sqrt{d_U}]$, con $d_U\ge2$ y mínimo de los $d_U$ tendiendo a infinito, una sola raíz $t=1/d_U$ deja $\Psi\le Q/\min_U d_U=o(1)$. El número de grados distintos puede crecer.

La hipótesis previa $\max_{F, D\ge2}\omega_iD=o_{\mathbb P}(1)$ de B-202 §5 desaparece en este caso. Al combinar la nueva cota con (3) de B-195, cuyas ganancias y costes restantes son no negativos, se obtiene $e^Tv\le s_B+o_{\mathbb P}(1)$. Bajo la [ley conjunta de B-163 y B-167](../../packets/poisson_altos/alcance.md), el número $h$ de huecos cumple entonces
$$
 h/n=E1_{Y_*}-v\ge e^{-T}(E1_{Y_0}-s_B)-o_{\mathbb P}(1).
$$
Esta consecuencia vale también si se demuestra que $\Psi$ es uniformemente despreciable. No se deduce su necesidad. Ofrecer sistemáticamente todas las clases incumple la hipótesis condicional. No cambia la cota general $1/e$ ni se resuelve ninguna pregunta del 688.

**Por qué importa fijar $r$.** Incluso preservando (R3) no cabe extrapolar la desaparición media de la cola a cualquier $r=r_n$. Como ensayo de la estimación local, tomo $m'=2^u$, $u\to\infty$, $n=2^{8m'}$, $a=9/16$, $b=11/16$, $k=1$ y $N=n^b\,32(m')^2/L^2$. Entonces $n^b\le N\le 2n^b$ eventualmente. En el último bloque $P_i=n^b/2$ y $\omega_i=1/(64(m')^2)$. Pongo dos masas iguales unitarias en grados $2$ y $d=4096(m')^4$. La masa se puede reescalar. Solo el grado dos queda bajo el umbral, pues $\omega_i d=64(m')^2>L^2$. Se tiene $\Psi=0$.

Para $u$ entero tomo $j_0=7+2u$ y $r=2j_0$. Incluso el tope mayor conserva (R3) con margen, pues $\delta_*-b=1/48$ y $r=o(\log n)$. Pero desde $l=j_0$ se tiene $\sigma d\le1/2$. Ambos factores de amortiguación valen al menos $1/2$ por Bernoulli. El mínimo no amortiguado para los dos grados es $(d-2)^2/(d^2+4)>1/2$ por la parábola. Así la media de la parte cuadrática de los defectos ya optimizados supera $1/8$, frente a $\Psi+4Q/r=8/r\to0$. Este ejemplo invalida la estimación alterada sobre medidas locales. No contradice (S) ni construye filas aritméticas. Muestra un fallo determinista adicional al problema de unir un número creciente de sucesos sin tasa de error.

**Dónde se detiene el paso a muchos grados.** En la comparación del §3 se puede fijar un polinomio por $U$. Sustituir su mínimo por la suma de mínimos separados por grado daría una cota por abajo cuando se necesita una cota por arriba. La malla de B-195 transmite un parámetro por raíz y celda. La consulta en una posición ignora el grado completo. Tampoco se autoriza refinar el diccionario con las clases de nivel del grado elegidas al final.

Se ve la magnitud de la pérdida en [B-195 §6.3](../../packets/cargos_tardios/informe.md). Para no confundirlo con los huecos llamo $H_0>k$ al entero del ejemplo, con $H_0\to\infty$ y $H_0=n^{o(1)}$ y $H_0\ge\beta_n^{-2}$ como en el modelo. Cabe por ejemplo $H_0=\lceil L^4\rceil$ con $\beta_n=1/L$. En cada bloque ocupado pongo masa de puntos $vs_i\nu_j/d_j$ del grado $d_j=H_0^{j+1}$, $0\le j\le k$, con $\nu_0=1-k/H_0$ y $\nu_j=1/H_0$ para $j>0$. Se usa una celda por grupo, $N=n^b$, banda suficientemente estrecha para (R3), $T,v$ de límites positivos y separación fija en exponente entre $C$ y $b$. Con $s_B=(1+T)v$ y $v<e^{-T}$, las masas indicadas caben en el átomo de acierto único de cada bloque, de medida $s_i e^{-T}$. Se coloca grado uno en masa $v$ del átomo sin aciertos, y cero en lo demás. Entonces $\omega_i d_k=o(1)$ en los bloques ocupados. Todos los grados cuentan en $\Psi$.

Para cualquier polinomio real $P$ de grado $\le k$ y $P(0)=1$, interpolar en cero da
$$
 1=\sum_j c_jP(d_j),\qquad c_j=\prod_{s\ne j}\frac{d_s}{d_s-d_j},
 \qquad
 \sum_j \nu_j(1-1/d_j)P(d_j)^2
 \ge \left(\sum_j\frac{c_j^2}{\nu_j(1-1/d_j)}\right)^{-1}
 =1-O_k(1/H_0).
$$
Son Cauchy y los productos $c_0=1+O_k(1/H_0)$, $|c_j|\ll_k H_0^{-j(j+1)/2}$ para $j>0$. El factor $1-1/d_j$ convierte incidencias en exceso. La prueba vale incluso optimizando por bloque. Como $P=1$ da la cota superior uno, $\Psi=v\sum_i z_i s_i+o(1)=(e^T-1-T)v+o(1)$ por $w_{i+1}-w_i=w_i s_i$. La masa de incidencias fuera de la primera escala tiende a cero y, aun así, el defecto persiste. El problema es el crecimiento del cuadrado en los nodos alejados.

La medida anterior por sí sola no incluye todas las particiones adaptativas. En [B-195 §6.4](../../packets/cargos_tardios/informe.md) se conservan simultáneamente ganancias pequeñas para conjuntos ordenados libres, sin exigir congruencias en $B$. En ambos casos sigue faltando un argumento que imponga esa distribución a progresiones o que la excluya usando su paso.

## 5. Propuestas de lectura_topes, pendientes de otra revisión

Los §§1–4 no necesitan estos refinamientos.

### 5.1. Una suma telescópica

Para $d\ge2$ y $s=1-\sigma$ se tiene
$$
 A_\sigma(d)=\sigma\sum_{j=1}^{d-1} j s^j
 \le 2\sum_{j=1}^{d-1}\big((1-\sigma/2)^j-s^j\big).
$$
La identidad se obtiene restando las dos sumas tras multiplicar por $1-s$. Para la desigualdad, cada diferencia de potencias es al menos $(\sigma/2)j s^{j-1}$. El segundo miembro telescopa en los topes de §3 y da una suma de $A_\sigma(d)/(d-1)$ a lo sumo dos. Así se puede reemplazar $4Q/r$ por $2Q/r$ sin tocar el control de la cola.

### 5.2. Un criterio exacto con muchos grados

En cada celda sumo las masas $\mu(x)$ de la parte retenida por grado y llamo $m_d$ al resultado. Uso solo los nodos $d$ de masa positiva. Si hay menos de $k$, el coste de la celda es cero. En los demás casos defino
$$
 V(A)=\prod_{d\in A}m_d\prod_{\substack{d,e\in A\\d<e}}(d-e)^2,\quad
 a_A=V(A)\prod_{d\in A}d^2,\quad
 Z=\sum_{|A|=k}a_A,\qquad W=\sum_{|B'|=k+1}V(B').
$$
Propongo la fórmula $\Psi_U=W/Z$ para la contribución de la celda. Además, con $p_A(x)=\prod_{d\in A}(1-x/d)$,
$$
 \Psi_U\le\min_{|A|=k}\sum_d m_d p_A(d)^2\le(k+1)\Psi_U. \tag{T}
$$
Por tanto se puede comprobar el criterio de defecto despreciable exigiendo que las raíces no triviales se escojan entre los grados presentes, incluso si hay muchos más de $k$.

En efecto, sea $p=Z^{-1}\sum_{|A|=k}a_Ap_A$. Tiene término constante uno y es ortogonal a $x^j$ en la medida $m$ para $1\le j\le k$. Para comprobarlo agrupo por $B'=A\cup\{x\}$ los términos en la suma contra $m_xx^j$ con $x\notin A$. El término de $A=B'\setminus\{x\}$ antes de dividir por $Z$ es
$$
 a_A m_x x^j p_A(x)=
 (-1)^k V(B')\left(\prod_{d\in B'}d\right)
 \frac{x^{j-1}}{\prod_{d\in B'\setminus\{x\}}(x-d)} .
$$
Al sumar en $x\in B'$ el último factor da cero. Es el coeficiente de grado $k$ al interpolar $x^{j-1}$. Así $p$ minimiza el cuadrado en la clase de polinomios normalizados de grado $\le k$, por Pitágoras. Con más de $k$ nodos, sus valores no nulos en los nodos ordenados cambian de signo $k$ veces. De haber menos cambios, multiplicar $x$ por un factor lineal con raíz interior a cada intervalo de cambio produciría un polinomio de grado $\le k$ y término constante cero con producto escalar no nulo con $p$. Por tanto $p$ tiene $k$ raíces reales entre los nodos extremos. Sus recíprocos son admisibles. Con exactamente $k$ nodos solo hay un $A$ y $p=p_A$.

Para calcular el mínimo, la matriz de Gram de $1,x,\ldots,x^k$ tiene determinante $W$ por Cauchy–Binet y Vandermonde. La de $x,\ldots,x^k$ tiene determinante $Z>0$. Sustituir $1$ por $p$ en la primera deja su determinante invariante y separa una fila y columna ortogonales. Luego $W=Z\sum_d m_d p(d)^2$. Finalmente $a_A m_xp_A(x)^2=V(A\cup\{x\})$ para $x\notin A$. Cada conjunto de tamaño $k+1$ se cuenta $k+1$ veces. La media de los costes de los $p_A$ con probabilidades $a_A/Z$ es $(k+1)W/Z$. Esto demuestra (T). La suma por celdas no introduce otro factor. El ejemplo de §4 explica por qué contar solo cuánta masa queda fuera de $A$ perdería la información necesaria.

### 5.3. Un umbral menor mediante el muestreo de filas enteras

Para (S) basta el grado completo. Propongo volver a la tasa de filas enteras de [B-185 §2](../../packets/primer_libre/informe.md), con libertad en un factor. Sea $f_n\to\infty$ determinista con $f_n=o(\ell)$, por ejemplo $f_n=\sqrt\ell$, y sea
$$
 \alpha_i=\frac{P_i f_n}{n^b L},\qquad
 \widetilde\Psi=\sum_{J,S}\min_{t\in\mathcal T_k}
   \sum_{\substack{x\in U\\ \alpha_iD(x)<\log(2/\alpha_i)}}
      \mu(x)P_t(D(x))^2 .
$$
En la misma banda $b\le\delta_*$ y con los mismos diccionarios propongo
$$
 M\ge(e^T-1-T)v-\widetilde\Psi-o_{\mathbb P}(1). \tag{U}
$$
El umbral en grado es $O(n^bL^2/(P_i f_n))$, frente a $NL^4/P_i$ en (S), porque $\log(2/\alpha_i)=O(L)$ uniformemente. Luego $\widetilde\Psi\le\Psi$ eventualmente. Esto atañe a la familia completa de filas. No propongo la misma modificación para subfamilias arbitrarias de segmentos.

**Cambios en la prueba de (R2).** Tomo cada fila de $B$ íntegra como un segmento. Es admisible para el tope $n^b$, y no modifica ninguno de $M,v,D,F_i,\mu$, ni las agrupaciones permitidas. Para $r$ fijo y $0\le l<r$ uso tasas
$$
 \widetilde\sigma_{i,l}= (4k+2)2^{r-1-l}\alpha_i.
$$
No aplico (R3) con un tope ficticio menor que $n^b$. Hay que verificar la consulta con estas tasas.

* Para cada $l$ crecen con $i$, son $o_{k,r}(1)$ uniformemente pues $f_n/L\to0$, y eventualmente dominan $P_i/(n^b L^2)$. Los momentos binomiales de §2 son válidos con la tasa modificada. El coste $(p/n)\widetilde\sigma_{i,l}^{-R}C_n$ solo disminuye. Bastan los recortes de §2 con $N'=n^b$, para los que $D'=1$. Las mismas mallas sirven porque las derivadas en $t$ de la media siguen siendo $O_k(n^{2k+1})$ por coordenada.
* Por Chebyshev hay $O_b(n^b/L)$ filas enteras. El tamaño esperado de la muestra es $O_{b,k,r}(P_i f_n/L^2)$. Con el techo de una constante grande por esa cota, Markov y Bernstein siguen dando una palabra buena. El coste logarítmico de registrar la muestra con sus clases es $O_{b,k,r}(L+P_i f_n/L)=o(\ell P_i/L)$, incluso añadiendo las palabras del núcleo, el prefijo, el corte y los parámetros como en §2.
* La tasa del núcleo de tres muestras no cambia. La consulta en los supervivientes sigue dominando la indicadora de grado positivo fuera de la clase propia. Sirven las mismas funciones en la criba y la misma unión en las listas. El pago de sobrantes usa que $1-\widetilde\sigma_{i,l}$ decrece con $i$ y que el máximo de cada celda derecha es al menos el valor en parámetros cero. El argumento de los sufijos de §2 se conserva y da (R2) para cada una de las tasas.

**Cola.** Si $y=\alpha_i d\ge\log(2/\alpha_i)$, entonces $\log d=\log(1/\alpha_i)+\log y\le2y$. En todo ensayo
$$
 (1-\widetilde\sigma_{i,l})^d P_t(d)^2
 \le \exp\big(-(4k+2)y+2k\log d\big)
 \le e^{-2y}\le(\alpha_i/2)^2=o(1).
$$
El coste geométrico se acota por §3 o §5.1. Elijo $r$ para la tolerancia y después $n$. El mismo argumento con los minimizadores de $\widetilde\Psi$ da (U). El contraste de §4 permanece, pues en sus bloques ocupados $\alpha_i d_k=o(1)$. Esta mejora tampoco resolvería la coexistencia de escalas subpolinómicas separadas.

## 6. Fuentes, comprobaciones y relevo

**Versión.** B-205, rol reviewer, trabajador lectura_topes, clave 1f2c899e1eef25e5a72ad16650e56ebb4818cddeb2fa6db3c1ec18d93ae4ff42. Base 8ec808bfcb5dcf9ca166417e96e60db54d9934d9, rama r20/lectura_topes, cabeza 6f10a3b862465bd7fd79981361f3207955817de0, versiones 44/6/74. Al empezar, la referencia local main coincidía con la cabeza. La diferencia respecto de la base eran las reservas del lote 63. Sin remoto configurado. Al cotejar main en 2e4486e197f1bd8406e4c42511717565a51ad994, versiones 46/6/74, se conservaban la ficha, la reserva y las cinco fuentes. Los cambios de estado correspondían a B-198 y B-199.

Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo y los relevos pertinentes. Consulté selectivamente el diario, el catálogo y los intentos. Leí las cinco fuentes de la ficha y los dos controles de B-195. En los antecedentes cotejé los alcances de B-163, B-180, B-185, B-193 y B-195 y leí las pruebas usadas de poisson_altos §§1–5, primer_acierto §§1–4, primer_libre §§2.1–2.4 y 4, segmentos §8 y variacion §§3–9. La lectura de estos antecedentes externos a la ficha fue parcial. No se usa el comienzo perdido del dictamen histórico de B-180. Verifiqué las 23 huellas del manifiesto de B-195. El bloque de sus líneas 431–453 tiene SHA-256 cac0df62fc26436ad2c19adc692ab613c39bf8b6608f8d9a99619f14bb4c5418 con sus saltos de línea.

La criba y el átomo cero proceden de B-163 y B-167. El núcleo de tres muestras procede de B-180 y el último indicador por nivel de B-185. B-193 motiva el cargo $M$. El corrector polinómico y el ejemplo de escalas son de cargos_tardios. Los sufijos y el borde son de lectura_tardios. (S) y el promedio de topes son de lectura_borde. Esta revisión, el control independiente y las propuestas del §5 corresponden a lectura_topes.

**Huellas SHA-256.** Las cinco primeras coinciden con la ficha, también en la base y en la referencia local cotejada. Las otras tres son los programas adicionales ejecutados.

~~~text
c7b98589bc14b3b574a68302e978f27ecf77ab83c864fae89d1112b0bf064004  research/reviews/borde_sufijos/informe.md
eecbda43ed35257344ffb495ef152360b4640bb1b149ecc46792d43b918262b1  research/reviews/borde_sufijos/alcance.md
5eb9ecd5d42466865d4693ac6759d5df6ee2c9b792f0299760f2cb9e8726546d  research/reviews/borde_sufijos/control.py
7a543300398d027c10b087325e0137c30e51ee4b81de450e56fffbce6b0e0a5d  research/packets/cargos_tardios/informe.md
ef700d8fd691da7aa1d26a951c91eec1e18f0b14d05f58e7860a7a3224da262b  research/reviews/tardios/informe.md
640dff561f79dfb94ca4401564888a606f8a74fa5c0c6b66a34680f0a5479f59  research/packets/cargos_tardios/verificar.py
36408be0c8004468ddcc552493a7dc7781737f996f1a67a4eb007e8ad4c2ea2f  research/reviews/tardios/control.py
4f2c2ab77a1b120127a07251f0117131728ca4ec785770d4ccf3987b708f5856  research/reviews/topes_geometricos/control.py
~~~

Con Python 3.12.14 y Git 2.56.1 ejecuté para cada uno de los cuatro programas anteriores los modos siguientes desde la raíz de la copia.

~~~sh
python3 -B "$programa"
python3 -B "$programa" --self-test
python3 -B -O "$programa"
python3 -B -O "$programa" --self-test
~~~

Los retornos fueron 0, 10, 0, 10, con los marcadores CONTROL_OK y VIOLATION correspondientes, sin salida de error y con salidas idénticas con y sin optimización. Las seis huellas de salida de los tres controles previos coinciden con las indicadas por lectura_borde. Incluyo las huellas de las salidas completas, con salto final.

| Programa | SHA-256 en modo normal | SHA-256 del fallo provocado |
|---|---|---|
| cargos_tardios | d2d30d84e60a559b3fbf26b770c94018da39769709bcc020c977bae8633f2231 | fbf84c837e9659624ef327394af0ba44cb90f4a79276ecb1e56984a3a1ab8816 |
| tardios | 27c7168a404ae2ab87e76e48751fe8966a8a56a331e07ba356be15c00a4d7bb2 | d77faca7ee8c6c4b9775972866f18100c42d364cc2c8b6858dc31cc65907e2c5 |
| borde_sufijos | fd2fe28d17057c90c3df594a6c0de15457ce5f0006506824d2d2b83dda5eabef | c74b3ff20ad106811ac6f66d8eed66de6d2bd183ca69ebe683e2ade331b4912d |
| topes_geometricos | f98cd17f1283a5452dd60a8296972f0c5d00c5046734914231ebcf5ec849b192 | dade4c551b6850d9cb508e220620e21d8dfb2d929a324f466678135f860b3ae2 |

**Pruebas finitas.** Los controles anteriores detectan, respectivamente, perder el átomo tres en la inversión, restringir indebidamente el segundo momento en un acierto fuera del conjunto seleccionado y olvidar el prefijo del sufijo. El [control independiente](control.py) usa enteros y fracciones de la biblioteca estándar.

* Compara la suma geométrica por recurrencia, la identidad triangular de §5.1 y los dos mayorantes en 14 560 casos, incluidos cero, uno y la frontera $\sigma d=2$. Para el ajuste calcula el promedio de polinomios de §5.2 y verifica ortogonalidad, cambios de signo, norma mínima y coste de las raíces en grados presentes. En las celdas mixtas conserva un candidato común, recalcula el óptimo en cada tope y mide por separado la cola con la cota finita $\sum_{\rm altos}\mu(x)(1-\sigma)^d d^{2k}$. Se ensayan barreras racionales, incluida la igualdad. En 400 ensayos el óptimo mejora estrictamente el candidato común. Hay 318 cambios de lado que se producirían al mover el umbral junto con la tasa.
* En $n=2^{24}$ uso $n^a=8192$, $n^b=N=36864$, que cumple $N^5\le n(n^a)^4$. Los primos de $C$ son 8209, 16411, 16417, 32771, 32779 y 32783, con clases por 2, 1, 3, 1, 4 y 5. Las primeras 88 filas primas posteriores pasan por 1, 2, 3, 4 y 5 en cantidades 64, 10, 2, 4 y 8. Antes de dividir por $n$ los excesos por bloque son 9, 64 y 10. Simulo la omisión inicial en dos bloques, conservando el segundo en el peso y en el prefijo. Al cortar antes del tercero se recobrarían indebidamente 63 repeticiones si se olvidase el prefijo. Se contrastan $M$, el telescopado y la suma de excesos por sufijos. El ensayo de tasas sustituye $L^2$ por 300 y usa además una barrera artificial $1/64$. No se afirma concentración en este tamaño.
* En §4 uso los 25 pares $1\le k\le5$ y $H_0=8,16,64,256,2^{16}$. Comparo la norma por volúmenes con la igualdad de Cauchy en $k+1$ nodos y con el coste cero al retirar el último. En los cinco casos finales el mínimo por unidad de masa de incidencias supera 0,999. Para $r$ creciente uso $u=16,32,64,128$ y certifico la cota de Bernoulli sin evaluar las potencias enormes.
* Para $r$ fijo ensayo $n=2^{m'}$, $m'=5R2^r t^{10}$, $t=16,32,64$, $\ell=t^8$ con $\beta_n=e^{-2t^8}$, $a=3/5$, $b=\delta_*$ y $N=n^b 2^{m'/t}$. Con $2/3<\log 2<7/10$ verifico el techo $n/V^2$ para el último tope y que el exponente de la cola es negativo con margen. Para $r\le8$ contrasto también el tamaño relativo de las tasas de §5.3 con $f_n=t^4$.
* El fallo provocado deja que una sola raíz se elija por separado en cada uno de dos grados, 2 y 32, de masa uno cada uno en una celda. La norma mínima real sin amortiguar es $225/257$. La variante la reduce a cero. Con $\omega=1/1024$ y $r=16$ el coste medio de la parte cuadrática amortiguada, aun reoptimizando por tope, excede el presupuesto alterado $4Q/r=1/2$. Es un fallo de la comparación local, con ambos grados retenidos.

~~~text
CONTROL_OK agrupaciones=32 altos=95 anulados=70 cambio_umbral=318 celdas=144 escalas=25 excesos_r=4 fronteras=90 geométricos=14560 igual_dos=24 igual_umbral=15 interpolados=603 intrabloque=8 milésimas_k1=999 milésimas_k2=999 milésimas_k3=999 milésimas_k4=999 milésimas_k5=999 mínimo_milésimas=875 positivos=34 primeros=10 recobros_erróneos=63 tasas_filas=60 topes=780 volúmenes=372 óptimos_distintos=400
VIOLATION: una raíz por grado en la celda (2,32) mínimo_medio_milésimas 875 tope 1/2
~~~

~~~sh
sed -n '431,453p' research/packets/cargos_tardios/informe.md | sha256sum --check
git diff --check
git diff --no-index --check /dev/null research/reviews/topes_geometricos/control.py
git diff --no-index --check /dev/null research/reviews/topes_geometricos/informe.md
python3 -B tools/verification/packet_gate.py check --script research/reviews/topes_geometricos/control.py --doc research/reviews/topes_geometricos/informe.md --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
~~~

Sin diagnósticos de espacios. Los dos usos de --no-index devuelven 1 por diferencia con el vacío. La comprobación técnica sin recibo pasó con cero errores y cero avisos. El control público de esta copia indicó «1938 archivos, 370 módulos, 190 lemas y objetivos, 63 investigaciones y 4 reservas. Control local OK.» Los ensayos contrastan la aritmética. Los límites y la uniformidad se justifican en la prueba escrita. Sin ejecución de Lean. La entrega se limita al informe y al control, sin cambios de fuentes, estado o catálogo.

**Relevo único.** Recomiendo aceptar (S) y su corolario de hasta $k$ grados bajo el umbral, con el dominio y el orden de límites de §§1–4. Queda abierta la minoración general de $M$. El siguiente ensayo es revisar por separado (T) y (U), en especial el cambio de presupuesto al muestrear solo filas enteras. Para la vía aritmética, a una raíz se puede empezar con dos escalas y medir en celdas por residuos admisibles el coste $\sum_{d<e}m_dm_e(d-e)^2/\sum_d m_d d^2$ por celda de masa positiva. Habría que usar la congruencia de las filas para forzar que la suma de esos costes sea pequeña en alguna partición permitida.
