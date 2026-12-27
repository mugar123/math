# B-295 · Revisión de la aproximación acotada y del modelo por planos

Codex, `lectura_matriz`, revisión independiente del [informe de `rango_producto`](../../packets/rango_producto/informe.md) y su [programa](../../packets/rango_producto/verificar.py). Lote 172, 27 de diciembre de 2026 UTC. Base de reserva `a879bae70031b3e1b20c6fa2c51ca14eff86f7f1`, copia `268fe375eddb8c41c61670add8b9be2eb622770f`, versiones 108/13/221.

**Dictamen.** El §7 funciona como construcción abstracta. Las dos líneas que normalizan la prueba de (18) y la fórmula impresa en (20) necesitan corrección. La cota (18) sobrevive. Con la escala de fila $H_p/h_*\to1$ el resultado correcto de (20) es
$$
                 \mathcal E(m)=\frac{s h_*}{\delta+h_*}+o(1),
                 \qquad \delta=m/N,\quad 0\le m\le N.                 \tag{20R}
$$
La distinción importa incluso en la escala principal. Con $\delta/h_*\to1$ se obtiene $s/2+o(1)$ y la expresión impresa daría $s/(1+s)+o(1)$. Faltan la existencia del aproximante de correlación fija a coste bajo en (5) y la mejora de $1/e$ para el #688.

| Afirmación | Veredicto sobre la versión examinada |
|---|---|
| (21)–(23) | Favorable. Cada pareja tiene exactamente $\lambda$ posiciones y cada terna a lo sumo una. El tamaño efectivo $P_0$ puede ser racional. |
| (24) | Favorable. Las incidencias en planos no concurrentes cuestan $O(q^{-2})$ en proporción por etiqueta. |
| (25)–(26) | Favorable. Una misma tabla y los mismos restos dan las decisiones y el segundo momento. Se incluye la forma lineal cero. |
| (1)–(4), (7)–(8) | Favorable con la ley proporcional a $D1_{D\ge2}$ en (7), bajo $w\to0$. El rango de (4) corresponde a la matriz sin recortar. |
| (9)–(13) | Favorable, incluida la cota absoluta de fila y la elección posterior de la proyección. |
| (5), (14) | Favorable para todas las clases. El paso al exponente es condicional. |
| (6), (15)–(17) | Favorable bajo $w\to0$. Los errores son uniformes en el rango. Una matriz aleatoria basta para todas las consultas de la tabla fijada. |
| (18) | Enunciado válido. En líneas 303 y 308 se deben usar $s r_p$ y $s/(s^2+\delta C_p)$, respectivamente. |
| (19) | Favorable para radio dos. El ajuste se decide por consulta y etiqueta antes del sorteo gaussiano. |
| (20) | Válida la concentración común. Rechazo la fracción impresa en línea 348 con la definición de línea 346. Demuestro (20R) en §5. |
| §8 | Se reproducen las salidas. Las pruebas del programa original dejan pasar los dos errores de normalización. |

## 1. Prueba de estrés del §7

Mi primer ensayo fue fijar dos filas de igual resto y condicionar además por el bloque y por el primer acierto. Si esto sesgaba la forma lineal, el cálculo de (26) podía fallar. También probé la posibilidad de repetir una terna cambiando el nivel o los parámetros auxiliares. El criterio de cierre fue reconstruir conjuntamente todas las propiedades en una tabla o aislar el primer fallo, y después comprobar qué se transfiere al intervalo.

### Parejas, ternas y tamaño

Sean $q$ primo grande, $3\le k\le q$, $k/q\to\sigma\in(0,1)$, $K\subset\mathbb F_q$ de tamaño $k$ y $v_0=q^7$. Los bloques de (21) se cuentan con todos sus parámetros. Si dos etiquetas están activas, tienen igual prefijo y distintos valores de $t$ porque el sufijo está fijado por $t$. El nivel es la primera diferencia de sus siete letras. Dados $t\ne t'$ y dos preimágenes ordenadas distintas en $K$, se obtienen $d\ne0,b$ únicos. Para cada uno de los $q^3$ vectores $r$, se restan $t^2 C_J$ y $(t')^2 C_J$ a los sufijos. El determinante $t'-t$ fija $U,V$, incluso cuando los sufijos están vacíos. Las dos rectas no son paralelas. Hay exactamente $\lambda=k(k-1)q^3$ posiciones comunes.

En los niveles $a\ge3$ el polinomio $t^2+z_1t-z_2$ es mónico de grado dos, de modo que no hay tres aciertos. En los dos niveles iniciales las tres etiquetas de una terna concurrente determinan por interpolación cuadrática los vectores $C_J,V,U$. Hay espacio para la inyección de $J$ porque $(q-1)q^4\le q^{7-a}$. Luego la terna determina el bloque y su centro. En niveles $a\ge3$ pueden repetirse listas activas, pero ninguna produce una terna concurrente.

Contando compañeros de una etiqueta, su número de bloques es $b_0=\lambda(v_0-1)/(k-1)$. Cada línea aporta $q$ incidencias. Con $P_0=q(v_0-1)/(k-1)$ y $n=\lceil\lambda P_0^2\rceil$ se obtiene
$$
 \frac{q^2 v_0 b_0/k}{\lambda P_0^2}
 =\frac{v_0(k-1)}{k(v_0-1)}\le1,\qquad
 \lambda P_0^2=q^{19}(1-q^{-7})^2\,\frac{k}{k-1}.
$$
Así caben todos los planos y se completan con huecos. Los tamaños son exactamente $\lambda P_0$ y $\lambda$, con errores menores que $1/P_0$ y $1/P_0^2$ respecto de $n/P_0$ y $n/P_0^2$. No hace falta suponer tasa para $k/q\to\sigma$. Con $k=(q+1)/2$ se tiene $P_0$ entero porque $q-1$ divide $q^7-1$. El exponente efectivo $7/19$ cae entre $0{,}368$ y $0{,}369$.

### Concentración y comparación con campoTernas

Para cada etiqueta el número de bloques de nivel $a$ que la contienen es $k(q-1)q^3 q^{7-a}$. Queda libre $V$, con $U$ determinado. Sea $\theta=(q^5-1)/(q^7-1)$ la fracción de sus bloques con $a\ge3$, $\rho=\lambda P_0^2/n$ y $s=v_0/P_0$. Escribo $H_i,C_i$ como en §6 del autor con $P_0$ en el papel de $p$. El recorte es inactivo porque $D\le q<3\sqrt{n^v}$. En cada recta hay un centro con $A=k-1$ o hay $k-1$ puntos distintos con $A=1$. Todos los otros puntos de esa recta son simples. Por tanto
$$
 \begin{split}
 H_i&=\rho\,\frac{1+\theta(k-2)}{q},\\
 C_i&=\rho\left(\frac{(1-\theta)(k-1)^2+\theta(k-1)}q
                 -\frac{2s(k-1)}q+s^2\right).
 \end{split}
$$
Se deducen uniformemente $H_i\sim1/q$, $C_i\sim\sigma^2q$ y $H_i C_i-s^2\to0$. Se tiene $h=sH_i$, $C=sC_i$ y $Ch=s^4+o(1)$. Además $w\le h$ y $V_n/q\to\infty$ porque $19\beta=1{,}0165$. La proporción de huecos es $1-\rho s+w\to1-\sigma$.

En [campoTernas, §§1–2](../../../concentracion/ronda8/campoTernas.md) antes de la reparación faltan las parejas del mismo parámetro $t$. Para comparar a la misma masa límite, en la tabla reparada conservo $T$ grupos **completos** de parámetros $t$ con $T/q\to\sigma$. Cada etiqueta mantiene $q^{11}$ puntos en el núcleo de grado $T$. La reparación añade $(q^6-1)q^5$ puntos de grado dos, retirando ese número de simples. Ambos miembros de toda pareja añadida del grupo siguen presentes. Con $P_0=q^7$, $n=q^{19}$ y $s=T/q$ se obtiene
$$
 H_i=2/q-q^{-7},\qquad C_i=(T-1)^2/q+O(1)\sim\sigma^2q .
$$
En esa restricción $H_i C_i\to2\sigma^2$ y $Ch\to2\sigma^4$. El coste de la reparación es visible en la primera escala de la fracción múltiple. B-295 conserva parejas exactas y alcanza la igualdad asintótica de (7) porque deja solo $O(q^{-2})$ de los bloques de cada etiqueta para las rectas no concurrentes. Este cálculo compara esa elección de grupos completos, sin pretender excluir todas las variantes del modelo anterior. [B-70](../../packets/armonicosp/informe.md) estudia bloques disjuntos de frecuencias en el ciclo con otro exponente, $17/46>0{,}369$. Aquí no se justifica esa separación espectral adicional.

### Restos fijos y movimiento de las consultas

Con $N=\lfloor n^{0{,}48}\rfloor^4\sim q^{36{,}48}$ se usan $O(q^{0{,}48})$ copias del espacio de cuádruplas sobre $E_0=\mathbb F_{q^9}$. La existencia del cuerpo se deduce de las $q^9$ raíces distintas de $Z^{q^9}-Z$ en un cuerpo de descomposición, cerradas bajo las operaciones del cuerpo. El dominio de $\iota$ tiene dimensión cinco. Para una etiqueta, el número de restos está acotado por $O(q^{27{,}98})<P_0^4$ eventualmente. En una fibra, $X$ determina $Y_1,Y_2,Y_3$ y la copia está fijada. La partición equilibrada de $X$ da $O(q^{8{,}5})=o(n^{0{,}448})$ filas. Dos filas distintas en una fibra tienen $X'\ne X$. De hecho si comparten un resto, los cocientes de las tres diferencias de $Y$ por $X'-X$ determinan las siete letras de la etiqueta.

En $a=1,2$ el resto da $W_a-tX=Y_a-i_a X$. En $a\ge3$, las cinco últimas letras incluyen la coordenada $t$ y son afines en ella. Su imagen por $\iota$ es $A_0+tB_0$ con $B_0\ne0$, incluso en $a=7$. Entonces
$$
 W_a-tX=\frac{Y_3-\iota(i_3,\ldots,i_7)X}{B_0}.
$$
La consulta y ese resto fijan el término añadido a $z_2-tz_1$ en (22). Las columnas de $F$ por etiqueta pertenecen al espacio de funciones del resto. Su rango total es $O(q^{35})=o(N/V_n)$, pues $36{,}48-19\beta=35{,}4635$. Los huecos añadidos se dejan fijos y cada traslación de un plano es una permutación.

### El promedio que importa en (26)

Fijados dos restos iguales de una etiqueta y un plano que la activa, el primer punto es uniforme aun al fijar $\ell$. Al condicionar por el primer acierto, dicho punto es uniforme en la recta y sigue independiente de $\ell$. El desplazamiento es $(L,tL)$, donde $L=\ell(X'-X)$ es uniforme porque se admiten **todas** las formas y $X'-X\ne0$. El segundo punto es uniforme en la misma recta e independiente del primero. Es esencial promediar también en $\ell$. Para una forma fija el desplazamiento es determinista.

La media de $A-s$ en esa recta es $(k-1)/q-s=-1/P_0$ en ambos tipos de plano. La contribución a una entrada fuera de la diagonal por etiqueta compartida es exactamente $(\rho/P_0)P_0^{-2}$. La diagonal vale $C$ por la permutación. Así
$$
 \max_x\sum_{x'\ne x}|\Sigma(x,x')|
 \le O(q^{8{,}5})\,\rho s/P_0^2=O(q^{-5{,}5}).
$$
Este error es incluso menor que el exigido en (9). Las fibras y el grado máximo cumplen también los límites de soporte de (17).

Para (15), en cada copia completa los pares $(X,W_a)$ son uniformes independientes porque al fijar $X$ queda un $Y$ libre y la transformación en él es invertible. Si $\ell\ne0$, las filas dan el plano uniforme. La copia incompleta cuesta $O(q^{-0{,}48})$ en $s_\omega$. En los dos niveles iniciales la fracción de simples es $k(q-1)/q^2=s+o(1)$. Fuera de esos niveles, en los huecos añadidos o con $\ell=0$, basta $s_\omega\le1$ y probabilidad total $o(1)$. Por la permutación se tiene $\mathbf E h_\omega=h$. Hay solo $nq^9$ consultas. Se recuperan §§4–5 y (6) con límites coincidentes.

**Límite de la comparación.** (15) global sí se conserva. Su versión por etiqueta en línea 333 de §6.2 falla en el modelo. Para un sitio de consulta en un plano, solo sus $k$ etiquetas activas pueden tener $s_{\omega,i}>0$, por lo que
$$
 \sum_i |s_{\omega,i}-1/P_0|\ge (v_0-k)/P_0\to\sigma .
$$
El §7 no necesita esta versión para deducir (6). Tampoco realiza denominadores primos distintos, una clase entera por primo ni la misma traslación de un entero a través de todas las filas.

## 2. Cuentas aritméticas y recorte

A partir de aquí se usa el intervalo de enteros del problema $I=\{1,\ldots,n\}$, una clase arbitraria por primo en $(R,P]=(n^{0{,}368},n^{0{,}369}]$ y $E$ uniforme en $I$. Se conservan las definiciones (1) y (3), incluido $X_p$ en todos los enteros, $A=(D-1)1_{D\le3\sqrt P}$ y el factor $1_I$ en $G_p$ y $b$. Para $D=0$, el factor $X_p$ anula el término con $A=-1$. La norma puntual es euclídea en **todas** las coordenadas $(p,\xi)$ de cada consulta. El rango también cuenta juntas todas las columnas.

Escribo $u=0{,}368$, $v=0{,}369$, $D=\sum X_p$, $w=E(D-1)_+$, $h=E D1_{D\ge2}$, $C=E D(A-s)^2$ y $V_n=n^{(3v-1)/2}/(\log n)^{5/2}$. Se usan $H=\lfloor n^{0{,}48}\rfloor$, $Y=\lfloor n^{0{,}46}\rfloor$, $N=H^4$ y filas uniformes en $\{0,\ldots,H-1\}^4$. La consulta $\omega=(j,y)$ elige $j$ uniforme de $1-4HY$ a $n+4HY$ y cada $y_i$ como diferencia de dos uniformes de $0$ a $Y-1$, con sorteos independientes. Las normas cuadráticas promedian sobre filas y consultas y suman sobre etiquetas. No se presupone cobertura.

Como entradas elementales bastan $\pi(y)\ll y/\log y$ y $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Para la primera se acota la suma de $\log p$ en cada intervalo diádico por el logaritmo de un binomial central, redondeando y pagando a lo sumo un primo extra. La suma geométrica da $O(y)$ hasta $y$, y separando $p\le\sqrt y$ se sigue la cuenta. Para la segunda se desarrolla $\log(\lfloor y\rfloor!)$ por divisibilidad. El error de pisos para $p$ es $O(y)$ y las potencias de orden $\ge2$ aportan $O(y)$ por la convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$. La comparación con la integral de $\log$ da la estimación. Por sumación parcial $s=\sum 1/p=\log(v/u)+O(1/\log n)$, con $0<s<1/2$ y separado de cero eventualmente.

El resto chino y los extremos dan $ED=s+O(P/n)$ y $ED(D-1)=s^2+O(P^2/n+1/R)$, al descontar $\sum p^{-2}$. Para (8) usé [B-253, (1)](../../packets/copias_filas/informe.md) con las [precisiones del dictamen](../lectura_copias/informe.md), y rehice la suma de [B-292, (18)](../../packets/entropia_p/informe.md). Para $Q\ge R/2$ en la descomposición diádica descendente, $n<Q^3$ y $K_Q=\lceil n/Q^2\rceil\ge3\sqrt P$ eventualmente, ya que $1-2v>v/2$. Con $k_Q\ll Q/\log n$ primos, la estimación finita es
$$
 \sum_t d(t)(d(t)-1)\min((d(t)-2)_+,2K_Q)
             \le24 k_Q^2\sqrt{k_Q K_Q}.
$$
Se aplica a la subfamilia presente incluso en el último bloque. No hace falta la hipótesis extra sobre $k_Q$ de (2) de B-253. En su prueba, las $K_Q$ copias de una pareja retienen marcas de índice desplazado $t-j$, el ahorro de grado usa solo los factores no verticales del máximo común divisor y al cobrar raíces queda una sola copia por pareja. Para $d\ge4$ el sumando de (8) en el bloque se acota por $8/3$ veces el de esta desigualdad. Para $d\le3$ basta 27. Tras dividir por $n$ resulta $O(1+(Q/P)^{3/2}V_n)$. El cociente por $a$ de $(a^2\min(a,3\sqrt P))^{1/3}$ decrece, lo que da subaditividad. Minkowski en $L^3$ y la serie geométrica dan $O((\log n+V_n^{1/3})^3)=O(V_n)$.

En consecuencia, $E D^2 1_{D>3\sqrt P}\ll V_n/\sqrt P=o(1)$, $C\ll V_n$ y $E DA=s^2+o(1)$. Se tiene
$$
  (E DA)^2\le h E DA^2,\qquad
  C=E DA^2-s^3+o(1),\qquad w\le h\le2w .
$$
Esto prueba (2). Bajo $w\to0$, la varianza de $hA$ con la ley $D1_{D\ge2}/h$ respecto a $E$ es $h E DA^2-(E DA)^2=hC-s^4+o(1)$, como exige (7).

En (4), conocer $x\bmod p$ y $\omega$ decide $X_p(j+x\cdot y)$, por lo que $r_0=\sum p^4\le P^5$ y $V_n r_0/N\ll n^{-0{,}0215}$. Para cada $x,y$ el recorrido de $j$ visita cada entero de $I$ una vez. Los dos extremos suman $8HY$ posiciones y a lo sumo $8HYs+2P$ aciertos. Con $c_n=n/(n+8HY)$,
$$
 \|F\|^2=c_n ED+O(n^{-0{,}06}+P/n),\qquad
 \|F-b\|^2=c_n h+O(n^{-0{,}06}+P/n).
$$
La última perturbación es $o(h)$ por (2). Se tiene $\|b\|_{\max,2}\le1$ directamente.

## 3. Segundo momento, proyecciones y aplicación a la cota

En la fila de $p$, antes de recortar, $D-1-s$ es la suma de las clases de los otros primos centradas por $1/q$, más la constante $-1/p$. Para $Q<q\le2Q$ cada modo no constante tiene coeficiente de módulo $1/q$ y los racionales están separados circularmente por $1/(4Q^2)$. En $M_p=n/p+O(1)$ índices consecutivos dos frecuencias cercanas cuestan $O(M_p/Q)$ y las restantes $O(Q\log n)$, sumando la cota geométrica por orden de distancia. La constante cuesta $O(M_p/p)$. Como $n/R^2<P$, el total cabe en $O(P\log^2 n)$.

Para los sitios recortados $J$ de la fila, sea $L=\sum_{J}(D-1)$ y sean $m_q$ las incidencias en $J$ de los demás primos. Dos sitios distintos no pueden compartir dos de ellos además de $p$, porque $R^3>n$. Así
$$
 L^2/P\le\sum_{q\ne p}m_q^2\le L+|J|^2
             \le L+L^2/(4P).
$$
La última desigualdad usa $D-1\ge2\sqrt P$ en $J$. Se pierden a lo sumo $4P/3$ en cualquier frecuencia. Esto recupera (10) con el corte actual.

Para $x'\ne x$ la contribución por $p$ exige $x'-x=pz$. Variar $j$ con $y$ fijo permite extender la suma a todos los índices de $g_p$ porque el primer factor se anula fuera de $I$. Aplicando la identidad de correlación en los enteros, con $g_p$ prolongada por cero, resulta
$$
 \Sigma_p(x,x')=\frac{c_n}{n}\int_0^1|\widehat g_p(\theta)|^2
              \prod_{i=1}^4 F_Y(z_i\theta)\,d\theta.
$$
La diferencia de dos uniformes independientes da el cuadrado de módulo $F_Y$, así que cada contribución de (11) es real no negativa. La integral sin el factor espectral es la probabilidad de $z\cdot y=0$ como igualdad entera. Para $z=bz_0$ primitivo tras retirar $b$, sea $l=\|z_0\|_\infty\le Z\le Y$. Reservando la coordenada de módulo $l$, la congruencia restante es sobreyectiva sobre $\mathbb Z/l$ por primitividad. Hay $l^2$ soluciones en clases de las tres coordenadas, cada clase de cada una tiene probabilidad $\le3/l$ y la coordenada reservada cuesta $\le1/Y$. Esto da $27/(Yl)$, también para $l=1$. Sumando $O(l^3)$ vectores y $\lfloor Z/l\rfloor$ múltiplos queda $O(Z^3/Y)$, como en (12).

Tomando $Z=H/p$, la suma fuera de la diagonal en una fila se acota por
$$
 O\left(\frac{P^2 H^3\log^4 n}{nY}\sum_{p>R}p^{-3}\right)
   =O(n^{-0{,}018}\log^4 n).
$$
En la diagonal el valor es $c_n C$ con error $O(n^{-0{,}06}V_n)=O(n^{-0{,}0065})$. La simetría da la misma cota para la norma de operador del error de (9). Para cualquier proyección ortogonal $\Pi$ de rango $r$, incluso dependiente de todas las clases, la traza sobre una base ortonormal de su imagen da
$$
 \left|\|\Pi T\|^2-Cr/N\right|
 \le (r/N)\|\Sigma-CI_N\|_{\rm op}.
$$
Así (13) no pierde dimensión. Por (11) y por el signo común de la desviación diagonal, también $\sum_p|\Sigma_p(x,x')-r_p C_p1_{x=x'}|=|\Sigma(x,x')-C1_{x=x'}|$. Esta identidad por entrada permite sumar los errores absolutos de traza del §6.1 con $|\Pi(x,x')|\le1$.

El vector $T+s b$ solo puede contribuir en sitios múltiples del intervalo. Con radio fijo $T_0$,
$$
 |\langle T+s b,M\rangle|
 \le T_0 c_n E\,1_{D\ge2}\sqrt D\,|A-s|
 \ll T_0\sqrt{h E D^2}.
$$
Esto prueba (14). Aplicando (13) a la imagen de $M$ queda (5). Si todas las asignaciones admitiesen correlación $\ge\eta>0$ en módulo con radio fijo y $m=o(N/V_n)$, ninguna sucesión podría satisfacer $w\to0$. También bastaría $mC=o(N)$ en cada sucesión así. Entonces $w\ge\epsilon>0$ uniformemente para $n$ grande. El corte $c=\exp(-1-\epsilon/2)$ incluiría la banda completa, pues $c<1/e<0{,}368$. Todas las clases de $(n^c,n]$ aportarían a lo sumo $(1+\epsilon/2+o(1))n$ incidencias incluyendo $O(\pi(n))$ de extremos. La pérdida de la banda ya costaría $\epsilon n$. Por monotonía, $\limsup\varepsilon_n\le c<1/e$. La existencia del aproximante solicitado sigue abierta. Esta implicación por sí sola tampoco fija $0{,}36$.

Para la parte inferior de (6) supongo $w\to0$. Escribo $B'=T+sF$, $\Pi$ para la proyección sobre la suma de imágenes de $F,M$. Por (4) y (13) sobre la imagen de $F$, $|\langle T,F\rangle|=o(1)$. Luego
$$
 \langle B',F\rangle=s^2+o(1),\qquad \langle B',M\rangle=o(1),\qquad
 \|\Pi B'\|^2\le s^3+\delta C+o(1).
$$
El segundo cálculo usa (14) y $\|F-b\|=o(1)$. El tercero incluye el coste $Cr_0/N=o(1)$. Cauchy con $F-M$ da el numerador $s^4$ al cuadrar. El denominador está separado de cero y cambiar $F$ por $b$ cuesta $o(1)$ en norma, uniformemente en $m$.

## 4. Coste superior, gaussianas y uniformidad

Sea $B=F-b$. Si $\delta\le n^{-0{,}058}$, entonces $\delta/h=o(1)$ por (2) y la matriz nula basta en (6). Para $\delta>n^{-0{,}058}$, $k=m-r_0\gg n^{1{,}862}$, $d=k/N=\delta(1+o(1))$, puesto que $r_0\le n^{1{,}845}$. Para (15), la probabilidad de que algún $p$ divida las cuatro coordenadas de $y$ es $\le\sum_p(1/p+1/Y)^4=o(1)$. Fuera de esa excepción, cada primo tiene una coordenada invertible y por tanto $N^{-1}\sum_x X_p(t)=1/p+O(1/H)$, con todo $j$. Por la disyunción de $b,B$, $s_\omega+h_\omega=s+O(P/H)$ en esas consultas. En las excepciones basta $s_\omega\le1$. Como $\mathbf E h_\omega=h+o(h)$ por (4), resulta $\mathbf E|s_\omega-s|=o(1)$.

Para cada asignación fijada, se elige $L=UU^{\mathsf T}/k$ una sola vez. Las entradas de $U$ son normales reales estándar independientes. Fijo $x,\omega$ y condiciono por la fila $g=U_x$. La parte de $(1-L)B$ debida a otras filas es normal centrada porque los productos escalares con $g$ son independientes, de varianza $\|g\|^2$. Su covarianza es
$$
 Q=\frac{\|g\|^2}{k^2}\sum_{x'\ne x} B_\omega(x')^{\mathsf T}B_\omega(x').
$$
La fila propia lleva el coeficiente $1-\|g\|^2/k$. Para una matriz soportada como $B_\omega$ y con entradas reales de módulo $\le1$, Cauchy por filas y la ocupación de las columnas dan
$\|B_\omega\|_{\rm op}^2\le P(1+H/R)^4\ll n^{0{,}817}$, con $h_\omega\le P$. En el suceso $|\|g\|^2/k-1|\le n^{-0{,}85}$ se obtiene
$$
 \begin{split}
 \|Q\|_{\rm op}&\ll n^{-1{,}045},\\
 \operatorname{tr}Q&=\frac{\|g\|^2}{k}
    \left(\frac{h_\omega}{d}-\frac{\|B_\omega(x)\|^2}{k}\right)
    =h_\omega/d+O(n^{-0{,}85}P/d+P/k),\\
 \operatorname{tr}(Q^2)&\le\|Q\|_{\rm op}\operatorname{tr}Q\ll n^{-0{,}618}.
 \end{split}
$$
La traza es $O(n^{0{,}427})$ y su error absoluto es $o(1)$. Para verificar las colas, si $\lambda_i\ge0$ son los valores propios, el logaritmo del momento exponencial del cuadrado centrado es
$\sum_i[-t\lambda_i-\log(1-2t\lambda_i)/2]$. Para $|t|\max\lambda_i\le1/4$ la serie a partir del segundo término da $O(t^2\sum_i\lambda_i^2)$. Markov con los dos signos y $|t|$ una constante pequeña por $\min(a/\sum\lambda_i^2,1/\max\lambda_i)$ da el exponente de la fuente. Con covarianza cero el vector centrado es cero.

Para la fila $g$ el exponente de cola es $\gg k n^{-1{,}70}\gg n^{0{,}162}$. En la parte de las otras filas, con $a=n^{-0{,}1}$, es $\gg n^{0{,}418}$ para el cuadrado de la norma y $\gg n^{0{,}845}$ para el producto con un vector real determinista de norma $\le1$. La contribución propia tiene norma $\le n^{-0{,}85}\sqrt P$. Al multiplicarla por $1+n^{0{,}427/2}$ el resultado aún tiende a cero. Esto permite reponerla en ambos cálculos de (16). Hay a lo sumo $N(n+8HY)(2Y)^4$ pares de fila y consulta. La unión sobre un número polinómico de sucesos no necesita independencia. Los márgenes son uniformes en el rango en esta región y en las clases, y se puede elegir la matriz tras fijar los datos. No se asigna un subespacio distinto a cada consulta.

La matriz $F-LB=b+Z$ tiene rango $\le m$. Con $\lambda=h_\omega/d$ y $a=s/(s+\lambda)$, $a^2(1+\lambda)\le1$ porque $(s+\lambda)^2-s^2(1+\lambda)=\lambda(2s-s^2+\lambda)\ge0$. Se multiplican columnas, y después se hace un ajuste común por $1-o(1)$ si es necesario por (16). El error cuadrático es
$$
 \mathbf E\left[(1-a)^2s_\omega+a^2\lambda\right]+o(1)
 =\mathbf E\frac{s\lambda}{s+\lambda}+o(1)
 \le\frac{sh}{s\delta+h}+o(1)
$$
por (15) y concavidad. Un cambio relativo de tamaño $o(1)$ en un argumento positivo de $t/(1+t)$ cuesta $o(1)$ uniformemente, pues la derivada respecto a $\log t$ es $\le1/4$. Así se justifican las sustituciones de $h$ y $d$. La coincidencia de las funciones de (6) bajo (7) sigue por el mismo argumento, ya que el cociente de los dos argumentos $\delta C/s^3$ y $s\delta/h$ es $Ch/s^4$ para $\delta>0$. En $\delta=0$ ambas dan $s$.

## 5. Correcciones de la prueba por etiqueta

### (18) con el producto interior correcto

Pongo $r_p=1/p$, $C_p=pE X_p(A-s)^2$, $H_p=pE X_p1_{D\ge2}$. Estas normalizaciones dan $C=\sum r_p C_p$ y $h=\sum r_p H_p$. En toda esta sección $w\to0$, el radio $T_0\ge1$ es fijo y la proyección $\Pi$ contiene las imágenes de $F,M$, con rango $\le m+r_0$. Es esencial que las estimaciones sumen los **módulos** de los errores antes de elegir los coeficientes.

* La suma de $|\|F_p\|^2-r_p|$ es $o(1)$ por el recuento individual de bordes.
* Para $\sum_p|\langle T_p,F_p\rangle|$ basta proyectar sobre la imagen de $F$ completa y aplicar Cauchy en $p$. El coste es $\|\Pi_F T\|\|F\|=o(1)$ por (13).
* Para $\sum_p|\langle B'_p,M_p\rangle|$ se eligen fases por etiqueta que alineen los productos. Mantienen la norma puntual del candidato, y (14) junto con $\|F-b\|=o(1)$ dan $o(1)$.

La igualdad de la línea 303 del informe debe ser
$$
       \sum_p|\langle B'_p,F_p-M_p\rangle-s r_p|=o(1),
       \qquad B'_p=T_p+sF_p.
$$
Con $s^2 r_p$ la suma de los términos principales sería $s^3$, aunque ya en $M=0$ se obtiene $\langle B',F\rangle=s^2+o(1)$ y $\lim s\in(0,1)$. Esta discrepancia es de orden constante. La comprobación con $M=0$ ni siquiera requiere $w\to0$, pues el producto interior global es $c_n E DA$ más el coste $o(1)$ de los extremos.

En la línea 304 el término sí es $r_p(s^2+\delta C_p)$, porque se desarrolla una **norma al cuadrado**. En detalle, al proyectar $T_p$ se usa el error de traza sumable demostrado en §3 de esta revisión y el exceso de rango cuesta $Cr_0/N=o(1)$. El término cruzado se paga con la segunda estimación anterior. Se obtiene
$$
 \sum_p\left(\|\Pi B'_p\|^2-r_p(s^2+\delta C_p)\right)_+=o(1).
$$
Sea $D_p^*=s^2+\delta C_p$. El multiplicador de la línea 308 debe ser $a_p^*=s/D_p^*\in[0,1/s]$. La cota es uniforme porque $\lim s>0$. De $\|F_p-M_p-a_p^*\Pi B'_p\|^2\ge0$, sumando y tomando partes reales,
$$
 \begin{split}
 \|b-M\|^2&\ge\sum_p r_p(2s a_p^*-D_p^*(a_p^*)^2)-o(1)\\
           &=\sum_p r_p\,\frac{s^2}{s^2+\delta C_p}-o(1).
 \end{split}
$$
Esto prueba (18). Aplicar convexidad con pesos $r_p/s$ recupera $s^4/(s^3+\delta C)$.

### (19) con un único espacio de columnas

La cuenta de parejas en la fila de $p$ y el coste de recorte anterior dan $pE X_p A=s+O(1/R+P^2/n)$ uniformemente, de modo que $H_p>0$ eventualmente. Cauchy da
$H_p C_p\ge s^2(1-H_p)+o(1)$. Para $H_p\ge1/2$ se usa además $A^2\ge A$ por integridad y $C_p\ge s-s^2+o(1)$. Así $H_p C_p\ge c_0>0$ en todas las filas. Cuando $\delta\le n^{-0{,}058}$ la diferencia de la suma de (19) respecto a $s$ es $\le\delta C/c_0=o(1)$. Basta la matriz nula.

Para los demás rangos, $H_{\omega,p}=p\|B_{\omega,p}\|_F^2/N$ con Frobenius sin normalizar, $e_{\omega,p}=d/(d+H_{\omega,p})$. Estos números están determinados por los datos antes de elegir $L$. Al aplicar §4 a $B_{\omega,p} e_{\omega,p}$ y comprobar los productos escalares tanto con $b$ como con $b_{\omega,p} e_{\omega,p}$ agrupados en sus vectores, los soportes y los límites de norma siguen sirviendo. La matriz final es $(F-LB)$ multiplicada a la derecha por una diagonal. El cuadrado de la norma de la parte centrada por consulta es, salvo $o(1)$ uniforme,
$$
 V_\omega=\sum_p r_p \frac{H_{\omega,p}/d}{(1+H_{\omega,p}/d)^2}\le s/4 .
$$
En particular el radio dos basta. Para el error se usa el producto con la diferencia entre las dos versiones de $b$.

Para $y$ bueno como en (15), $\sum_p|s_{\omega,p}-r_p|\le O(P/H)+h_\omega$. Si es malo se acota por $1+s$. La media tiende a cero. La suma de los errores absolutos ponderados entre $\mathbf E H_{\omega,p}$ y $H_p$ es $O(n^{-0{,}06}+P/n)$ por los dos extremos y el factor $c_n$. Así el error queda acotado por
$$
 \sum_p r_p\,\mathbf E\frac{H_{\omega,p}}{d+H_{\omega,p}}+o(1)
 \le\sum_p r_p\,\frac{H_p}{\delta+H_p}+o(1).
$$
Se aplica Jensen por separado. El coste de sustituir cada media es a lo sumo su error dividido por $d$, de suma ponderada $o(1)$ porque $0{,}058<0{,}06$. El cambio de $d$ a $\delta$ tiene coste relativo uniforme en el argumento. No se toma una matriz aleatoria por primo.

### Concentración común y prueba de (20R)

Supongo ahora $H_p C_p-s^2\to0$ en medida de pesos $r_p$. Los términos normalizados de (18) y (19) son $1/(1+\delta C_p/s^2)$ y $1/(1+\delta/H_p)$. Su diferencia tiende a cero en esa medida uniformemente en $\delta$ por la estabilidad relativa usada en §4. Al estar acotados, las sumas también coinciden salvo $o(1)$.

Para la ley uniforme de los sitios múltiples de la fila de $p$, la variable $H_p A$ tiene media $pE X_p A=s+o(1)$ y segundo momento $H_p(C_p+s^2+o(1))$. Como $\sum r_pH_p=h\to0$, su varianza tiende a cero en medida de pesos $r_p$.

Tomo ahora uniformemente una terna $(p,q,t)$ con dos primos distintos ordenados y un sitio común. La distancia de la ley de $(p,q)$ a la de dos muestras independientes con pesos $r_p/s$ es $O(P^2/n+1/R)$ en variación total por el resto chino y la diagonal retirada. La ley del sitio dada la primera etiqueta se inclina por $D-1$ en sus sitios múltiples. Sustituir ese factor por $A$ cuesta $O(P^2/n)$ uniformemente, pues el numerador retirado es $O(P)$ y el denominador $\gg n/p$. La distancia de la ley inclinada por $A$ a la uniforme en esos sitios es
$$
 \frac{E_p|H_p A-E_p(H_pA)|}{2E_p(H_pA)}
 \le\frac{\sqrt{\operatorname{Var}_p(H_pA)}}{2E_p(H_pA)},
$$
donde $E_p$ usa la uniforme de sitios múltiples. El denominador está separado de cero y las filas excepcionales tienen probabilidad decreciente. Con la ley de ternas, $H_p A(t)$ y $H_q A(t)$ están simultáneamente a distancia $o_{\Pr}(1)$ de $s$. Por división resulta $H_p/H_q\to1$ en probabilidad. El suceso del cociente depende solo de la pareja, por lo que también vale para las muestras independientes.

Elijo radios $\eta_n\downarrow0$ lentamente para que $\Pr(|H_p/H_q-1|>\eta_n)\to0$. Fijando un $q$ con probabilidad de fallo condicionada no mayor que la media se consigue $h_*=H_q$ y $H_p/h_*\to1$ en la medida requerida. En una subfamilia $\mathcal P'$ de peso $s-o(1)$ ambas convergencias son uniformes, por elección análoga de umbrales. Allí
$$
       C_p=\frac{s^2+o(1)}{h_*},\qquad
       \sum_{\mathcal P'} r_p H_p=(s+o(1))h_*.
$$
Se deducen $h_*\to0$ y $h_*\gg1/V_n$ por las cotas sobre $h,C$. La cota inferior (18), solo en $\mathcal P'$, da $s/(1+\delta/h_*)-o(1)$. Para la superior uso las columnas de $\mathcal P'$ manteniendo $D$ y $b$ de la banda completa. El coste de las columnas omitidas de $b$ es $o(1)$ en norma cuadrática, por el recuento individual. En las retenidas se conserva la segunda estimación de (15), y la primera da energía $(s+o(1))h_*$ porque $n^{-0{,}06}+P/n=o(h_*)$. Aplicando el argumento de §4 a esas columnas se obtiene
$$
  \frac{s\,(s+o(1))h_*}{s\delta+(s+o(1))h_*}+o(1)
      =\frac{s h_*}{\delta+h_*}+o(1).
$$
La igualdad incluye $\delta=0$ y los demás rangos pequeños por la matriz nula. Completar por cero no aumenta el rango. Queda probada (20R) sin tener que suponer que la energía global de las filas excluidas sea pequeña.

**Contraste con la línea 348.** Es lícito tomar $m=\lfloor Nh_*\rfloor$ porque $Nh_*\to\infty$ y $h_*\to0$. En esa escala la diferencia de los términos principales es $s(1-s)/(2(1+s))+o(1)$, separada de cero. Para el modelo del §7 con $k=(q+1)/2$ y $m=\lfloor N/q\rfloor$, (6) y (24) dan $1/4+o(1)$. La línea 348 daría $1/3+o(1)$. Es una comprobación independiente usando las estimaciones globales válidas en el modelo. No se está exhibiendo una sucesión de clases primas con $w\to0$. La corrección en el intervalo se deduce de (18) y §5 del autor bajo la hipótesis declarada.

## 6. Primer paso siguiente para el #688

Conservar la pareja y su paso entero **antes** de promediar en la traslación. Si $S_{pq}=I\cap\{X_p=X_q=1\}$, la progresión entera da exactamente
$$
 \#\{t\in S_{pq}:t+bpq\in S_{pq}\}=(|S_{pq}|-|b|)_+
 \qquad (b\in\mathbb Z).
$$
En cada plano de (21)–(22) una pareja tiene a lo sumo un punto, así que cualquier traslación no nula dentro de ese plano destruye la coincidencia. El ensayo concreto es ponderar el recuento entero de $b=1$ por las dos listas de compañeros de $p,q$ en origen y llegada, manteniendo las clases comunes al variar las parejas. Un límite para una pareja aislada o el promedio matricial de (9) no aportan todavía una pérdida lineal. Sigue abierto controlar esas listas simultáneamente.

## 7. Fuentes, controles y relevo

Leí íntegramente el informe y el programa de B-295, las fuentes de la ficha y la prueba de B-253. Para B-292 usé el argumento de (18) en §5. El resto de ese informe, los dictámenes anteriores, el diario y el registro de intentos se consultaron solo en las partes pertinentes. Verifiqué las once huellas de la ficha y las catorce listadas en el §8 de B-295. La referencia local `main` coincidía al inicio con la copia. En un cotejo al cierre era `bb960b51c570640e6e2503d1f5d1a1c09c21fd9e`, versiones 109/13/222, sin cambios en las fuentes o verificadores usados. Git sin remoto, Linux x86_64, Python 3.12.14 y Git 2.56.1. Huellas SHA-256 de los objetos de revisión, las dos entradas de (8), las comparaciones de modelos y el control independiente.

~~~text
0b80f880294edfa271ee4789d2b9e29cf5750a331f916791ea8113363a562cff  research/packets/rango_producto/informe.md
155ed7d6ae012eab1771de1621c96699abfbb492182377c11b4bd2acc3403723  research/packets/rango_producto/verificar.py
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
bb12bf634b0bbd592351d5f340e7a928edf2c5b0a84b61e1884edf5a7b802b78  research/packets/entropia_p/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
b06a737c4f930136318c36c7cd86e6fc79d21730ac5c6e8f608f6c2994f8175a  research/reviews/lectura_matriz/control.py
~~~

Reproduje los controles con y sin optimización y con cada mutación negativa. Órdenes equivalentes desde la raíz de la copia.

~~~sh
for f in research/packets/{armonicosp,grado_frec,cuadrado_uniforme,ondas_exactas,copias_filas,operador_filas,entropia_p,rango_producto}/verificar.py research/reviews/lectura_matriz/control.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/rango_producto --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Los nueve programas dieron 0, 0, 10 y 10 con los marcadores esperados, sin diferencias de salida al optimizar. En B-295 la salida positiva coincide con el recibo, SHA-256 `2e64baabdf4b37634e14e8bfad505e90424a045b768041f6a3728220975e0a1a`. Su mutación de Fejér distingue `744202881657` y `743886445818`. La compuerta del paquete no dio errores ni avisos. El control de espacios no dio diagnósticos y comprobé además ambos archivos nuevos por separado. El control público de la copia contó 2662 archivos, 482 módulos, 280 lemas y objetivos, 156 investigaciones y 4 reservas.

[Control independiente](control.py), bajo límite de 8 segundos por ejecución y 2 000 000 000 bytes. En una serie las ejecuciones positivas tardaron 1,211 y 1,172 segundos y el máximo de memoria residente de los cuatro procesos fue 47 516 KiB. Salidas de los casos positivo y negativo, respectivamente.

~~~text
CONTROL_OK 30 (625, 195000, 375000, 9360, 1944) (10500, 6000) (72, 72) 2916
VIOLATION: (20) 1/3 != 1/4
~~~

* Las 30 pruebas racionales separan el coeficiente óptimo de (18) del impreso y comparan los costes global y local. El caso negativo reintroduce el denominador impreso en (20). También se cotejan los momentos del §7 en $q=101,1009,10007$ con $k=(q+1)/2$.
* Para cuatro letras, $q=5$, $K=\{0,1,3\}$ y sin $r$, se enumeran 625 etiquetas, todas las 195 000 parejas con seis apariciones y 375 000 ternas concurrentes distintas. Se cuentan 9360 aciertos por etiqueta, 1944 múltiples. En siete letras, con $k=4$, para una pareja por cada nivel se recorren los $r\in\mathbb F_5^3$, dando 10 500 encuentros y 6000 terceros en total, sin repetición dentro de cada pareja fijada.
* En la miniatura se ensayan 72 correlaciones con igual resto sobre $\mathbb F_{25}$ y todas las formas. Al quitar la forma cero cambian las 72 medias. Para la parte normal centrada, una cuadratura de tres nodos con pesos $(1,4,1)/6$ en $(-\sqrt3,0,\sqrt3)$ integra exactamente los momentos hasta grado cuatro. En 2916 términos se contrastan traza, cuarto momento y un producto escalar para filas con pesos de columna. La cuadratura no comprueba la cota de colas.
* Estas comprobaciones son finitas. El dictamen es de prueba escrita, sin ejecución de Lean ni modificación de la fuente. Las dos preguntas del #688 siguen abiertas.
