# B-277 · Cuánto cuarto momento se necesitaría en un conjunto pequeño

Codex, producción de la tarjeta `cuadrado_uniforme`, lote 139, 27 de diciembre de 2026 UTC. Base de reserva `21bc8b0141577a5f334467b1d0c62d202d6c7375`, copia `75b083117bb6c20d70986cda7e28643364895dbe`, versiones 94/13/181. Prueba escrita de autor.

**Pregunta.** ¿Se puede forzar un margen fijo bajo $1/e$ mediante [B-272, §14.1 (49)](../signos_primos/informe.md)? El primer ensayo fue buscar una cota de momento de orden mayor que cuatro. Para refutarlo se permitían centros y varias clases por primo en las entradas disjuntas, distinguiendo el caso de una sola clase. La regla de parada pedía un margen uniforme, eliminar una hipótesis crucial o aislar el primer fallo mediante un ejemplo.

**Resultado principal.** En la prueba por contradicción de (49) se puede multiplicar el umbral $s^2$ por $1/[1-(1-s)^4]$. Esto permite un umbral de orden $s/4$ en franjas estrechas. La mejora se obtiene asignando realmente los sitios de varias copias trasladadas a entradas disjuntas. Bajo pérdida sublineal calculo el óptimo asintótico para dos copias elegidas al azar, incluso frente a asignaciones posteriores al sorteo. En la franja de prueba el cálculo vale hasta para cien copias. Uso un recuento de ternas con un solo traslado aleatorio que vale sin hipótesis de pérdida y una versión ponderada para dos familias disjuntas. Esta última permite condicionar en las demás copias completas. Si cada entrada está limitada a **una** clase, la brecha de (49) equivale exactamente a una pérdida positiva en la franja. El caso libre admite además una caracterización de la integrabilidad uniforme mediante un problema de segundo momento sin operadores, pesos ni recorte de las clases para hacerlas disjuntas. Ninguna de las cotas superiores aquí demostradas da todavía $\limsup\varepsilon_n<1/e$.

## 1. Definiciones y umbrales

Fijo $1/e<u<v<1/2$, $2v<\alpha<1$, $N=\lfloor n^\alpha\rfloor$, $I=[1,n]$ y $J=[N,n+1-N]$, tomando los enteros. Los primos usados son $A=\mathbb P\cap(n^u,n^v]$. Pongo $s_n=\sum_{p\in A}1/p$, $s=\log(v/u)$. Para $E\subset I$ escribo $E_E f=n^{-1}\sum_{x\in E}f(x)$, incluso si $|E|\ll n$. Prolongo las entradas por cero y uso
$$
 W(t)=\frac{(N-|t|)_+}{N^2},\qquad
 T_p f(x)=p\sum_{y\equiv x\ (p)}W(x-y)f(y)-\sum_y W(x-y)f(y).
$$
Sean $B_n(h),C_n(h),C_n^{(1)}(h)$ los supremos de
$$
 E_E\left(\sum_{p\in A}|T_p f_p|^2\right)^2,\qquad
 E\subseteq J,\quad |E|\le hn,
$$
con las respectivas entradas siguientes.

* Para $B_n$, $f_p=f$ común, real, $|f|\le1$ en $I$.
* Para $C_n$, $f_p=F_p$ son indicadores en $I$ de conjuntos disjuntos dos a dos. Se admite el conjunto vacío.
* Para $C_n^{(1)}$ se exige además $F_p\le X_p$, donde $X_p=1_{x\equiv b_p\bmod p}$ es una clase por primo. También se optimizan las clases.

Para las clases $X_p$ escribo
$$
 D=\sum_p X_p,\qquad H=I\cap\{D\ge2\},\qquad
 w=E_I(D-1)_+,\qquad w_*=\liminf_n\min_{(b_p)} w.
$$
Defino $Z_n(h)=\sup E_E D^2$ con las mismas libertades en $E$ y las clases. Denoto por $\mathcal B,\mathcal C,\mathcal C_1,\mathcal Z$ los límites al hacer $h\downarrow0$ de los límites superiores en $n$ correspondientes. Por monotonía, $\mathcal C<c$ equivale a la existencia de $h_0>0$ con $\limsup_n C_n(h_0)<c$. También se pueden calcular estas cantidades tomando el supremo de los límites superiores de las expresiones en sucesiones $n\to\infty$ con $|E|=o(n)$, permitiendo subsucesiones. En efecto para recuperar el valor se toma $h=1/j$ y después un tamaño arbitrariamente grande que aproxime el límite superior con error $1/j$.

Probaré las siguientes relaciones.
$$
 \frac{\mathcal Z}{(1+s)^4}\le\mathcal C_1\le\mathcal Z\le s^2-2w_*,
 \qquad w_*=0\iff\mathcal C_1=s^2\iff\mathcal Z=s^2.                       \tag{1}
$$
$$
 \mathcal C\ge\frac{\mathcal C_1}{1-(1-s)^4},
 \qquad \mathcal B\ge 16 k(1-s)^{4k}\mathcal Z\quad(k=1,2,\ldots).          \tag{2}
$$

De hecho, con $k\ge1$ fijo, $S_k=\sum_{j=0}^{k-1}(1-s)^{4j}$ y $0\le h\le1/k$,
$$
 C_n(kh)\ge S_k C_n^{(1)}(h)-o(1),\qquad
 B_n(kh)\ge16k(1-s)^{4k}Z_n(h)-o(1).                                   \tag{2a}
$$
Los errores son uniformes en $h$.

Para otra comparación tomo un **solo intervalo de longitud $N$**, con los mismos primos de $A$. Elijo conjuntos arbitrarios de residuos $R_p\bmod p$ y escribo
$$
 d(x)=\sum_p 1_{x\bmod p\in R_p},\qquad t=\sum_p |R_p|/p .
$$
Sea $U_n(c,h)$ el supremo de $N^{-1}\sum_{x\in S}d(x)^2$ para $S\subseteq [1,N]$, $|S|\le hN$ y $t\le c$. Denoto por $\mathcal U(c)$ la misma operación de límite que antes, con $c$ fijo. Entonces
$$
 \frac{\mathcal U(1)}{27}\le\mathcal C\le\mathcal B\le 2\mathcal U(1),
 \qquad \mathcal C\le\mathcal U(1)\le1 .                               \tag{3}
$$
En particular, las tres propiedades de integrabilidad uniforme son equivalentes. Para $m=\lfloor1/s\rfloor$, $\theta=1/s-m$, se obtiene también
$$
                 \mathcal U(1)\ge(m+\theta^2)\mathcal Z .                \tag{4}
$$
La comparación usa límites de colas, sin afirmar las mismas constantes para cada $h$ fijo.

**Consecuencia para el #688.** Cualquiera de las cotas
$$
 \mathcal C < \frac{s^2}{1-(1-s)^4},\qquad
 \mathcal B <16k(1-s)^{4k}s^2\quad\text{para algún } k,\qquad
 \mathcal U(1)<m s^2+(1-ms)^2                                           \tag{5}
$$
basta para mejorar $1/e$. En efecto (1), (2) y (4) darían $w_*>0$. Entonces, para $0<\delta<w_*$, toda asignación de una clase por primo en la franja paga al menos $\delta n$ incidencias de exceso para todo $n$ grande. El exceso es monótono al agregar clases. Para cualquier corte fijo $\exp(-1-\delta)<a<1/e$, las incidencias totales disponibles por sitio para $n^a<p\le n$ son a lo sumo $-\log a+o(1)<1+\delta$. No se cubriría $I$, y tampoco para un corte mayor por inclusión de las familias de primos. Se deduce $\limsup\varepsilon_n\le \exp(-1-\delta)<1/e$. Durante esta deducción solo se exige una clase por primo en el problema original.

**Margen explícito a densidad fija.** Sean $k\ge1$ fijo y $0<h_0\le1$. En cada uno de los tres casos
$$
 \begin{aligned}
      &s\le1/8,\qquad &&\limsup_n C_n(h_0)< S_k s^2,\\
      &\text{cualquier }s,\qquad &&\limsup_n B_n(h_0)< 16k(1-s)^{4k}s^2,\\
      &k=\lceil 1/s\rceil,\qquad &&\limsup_n U_n(1,h_0)<m s^2+(1-ms)^2
 \end{aligned}
$$
resultaría $w_*\ge h_0/k$, luego $\limsup\varepsilon_n\le \exp(-1-h_0/k)$. Lo pruebo en §§2–4. Para el primer umbral de (5) en una franja estrecha se puede elegir $k$ finito tan pronto como se conozcan $h_0$ y una separación estricta en ese nivel.

Con $u=0{,}368$, $v=0{,}370$, $\alpha=0{,}96$, los tres umbrales de (5) superan respectivamente $0{,}001366$, $0{,}007954$ con $k=46$ y $0{,}005412$. Aquí $s^2<0{,}00002938$. Son números suficientes para el lado derecho de una **cota superior pendiente**. No se ha obtenido esa cota.

## 2. Cuentas básicas y una sola clase

La estimación $s_n\to s$ y la de capacidad se obtienen como en [B-272, §4.1](../signos_primos/informe.md). Los primos de $(l,2l]$ dividen $\binom{2l}l\le4^l$. Sumando en potencias de dos da $\sum_{p\le x}\log p\le4x\log2$, luego $\pi(x)\le(8\log2+o(1))x/\log x$ al separar en $\sqrt x$. En la cuenta de los factores de $\lfloor x\rfloor!$, las potencias de orden $\ge2$ suman $O(\sqrt x\log x)$ en el error de redondeo y su serie $\sum_p\sum_{j\ge2}\log(p)/p^j$ converge. Como $\log(\lfloor x\rfloor!)=x\log x+O(x)$ por comparación con una integral, resulta $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Por sumación parcial contra $1/\log x$, la suma de $1/p$ en $(x,y]$, $y\ge x>2$, difiere de $\log(\log y/\log x)$ en $O(1/\log x)$. El redondeo por primo al contar sitios cuesta $\pi(n)/n=o(1)$.

Para cualquier intervalo $L$ de enteros, con las clases extendidas a toda la recta, el teorema chino de los restos da
$$
 \sum_{x\in L}d(x)=|L|t+O(n^v t),\qquad
 \sum_{x\in L}d(x)(d(x)-1)
   =|L|\left(t^2-\sum_p (|R_p|/p)^2\right)+O(n^{2v}t^2).                 \tag{6}
$$
Hay a lo sumo $n^v t$ clases, cada pareja de primos distintos fija un resto del producto, y se cuentan pares ordenados. Para una sola clase por primo en $A$, $t=s_n$ y el sumatorio restado vale $O(n^{-u})$. También
$$
 \sum_{y\equiv a\ (r)} W(x-y)=1/r+O(1/N)                               \tag{7}
$$
para cualquier $r\ge1$. Basta escribir $W(x-y)$ como $1/N^2$ veces el número de intervalos de $N$ enteros que contienen a $x,y$. Hay $N$ que contienen a $x$. La estimación sirve para los productos $r=pq$. El error tras multiplicar por $p$ y sumar en las clases de otros primos es $O(n^{2v}t/N)=o(1)$ si $t=O(1)$.

**Extremo superior de (1).** Como $E_I D^2=O(1)$, en $|E|=o(n)$ se tiene $E_E D=o(1)$. Fuera de $E$ se paga al menos $2 E_{I\setminus E}(D-1)_+$ en el segundo momento factorial. Aplicar (6) da $\mathcal Z\le s^2-2w_*$. Para $F_p\le X_p$ escribo
$$
 P_p(x)=p\sum_{y\equiv x\ (p)} W(x-y)F_p(y),\qquad
 L_p(x)=\sum_y W(x-y)F_p(y).
$$
Entonces $0\le P_p\le(1+O(n^v/N))X_p$ y $0\le L_p\ll1/p$. Por $(P_p-L_p)^2\le P_p^2+L_p^2$ resulta $\sum_p|T_p F_p|^2\le (1+o(1))D+o(1)$, lo cual prueba $\mathcal C_1\le\mathcal Z$. También, en todo $E\subset J$, sustituir $T_p F_p$ por $P_p$ en la expresión de cuarto momento cuesta $o(1)$. En efecto la diferencia en la suma de cuadrados se acota por $2\sup_p L_p\sum P_p+\sum L_p^2=O(n^{-u})(D+1)$ y se integra el error contra $D+1$.

**Cota inferior general.** En cada sitio con $D>0$ reparto el sitio uniformemente entre sus $D$ etiquetas, asignándolo a una de ellas. Para $x\in J$ con $X_p(x)=1$, Cauchy con pesos $pW(x-y)X_p(y)$ da
$$
 \mathbb E P_p(x)
   = p\sum_{X_p(y)=1}W(x-y)/D(y)
   \ \ge\ \frac{(1+O(p/N))^2}{p\sum_y W(x-y) X_p(y)D(y)}
   \ \ge\ \frac1{1+s}-o(1).                                             \tag{8}
$$
La última desigualdad usa (7), sumando por los demás primos. Por Jensen dos veces, la esperanza de $(\sum P_p^2)^2$ es al menos $(1/(1+s)^4-o(1))D^2$. Se elige una realización que alcance la media integrada. Esto prueba la primera desigualdad de (1).

**Saturación.** En una sucesión con $w\to0$, $|H|/n\le w$, $E_H D\le2w$ y $E_{H\cap J}D^2=s^2+o(1)$ por (6) aplicado también a los extremos descartados. Escojo $F_p=1_{I\setminus H}X_p$ y pongo
$$
 \Delta_p(x)=p\sum_{y\in H}W(x-y)X_p(y)1_{y\equiv x\ (p)}.
$$
En $J$ se tiene $P_p=(1+O(p/N))X_p-\Delta_p$. El coste relevante es
$$
 E_{H\cap J} D\sum_p\Delta_p
 \le \frac1n\sum_{y\in H}\sum_{p:X_p(y)=1}
           p\sum_{x\in\mathbb Z} W(y-x)X_p(x)D(x)
 \le (1+s+o(1))E_H D=o(1).                                             \tag{9}
$$
Es el mismo cálculo de (7) que en (8). En el lado derecho se han extendido las clases, manteniendo el origen $y$ en $H$. La diferencia entre $\sum P_p^2$ y $D$ es $O((n^v/N)D+\sum_p\Delta_p)$ punto a punto y ambas cantidades son $O(D)$. Por (9) sus cuadrados difieren en media absoluta en $H\cap J$ en $o(1)$. Por tanto $\mathcal C_1=s^2$. Esto reconstruye la implicación de B-272 §14.1 sin usar allí la estimación dual del operador ni suponer revisado ese trabajo. Queda (1).

**Mejora para $H$ de densidad fija.** Aun sin $w\to0$, en (9) se puede usar $D(x)\le 2(D(x)-1)$ a la izquierda para $x\in H$. Cuando $X_p(x)=1$, $D(x)-1$ cuenta solo los otros primos. Al extender la suma en $x$ con el factor $X_p(x)(D(x)-1)\ge0$, desaparece el término propio de (7) y queda
$$
 E_{H\cap J}D\sum_p\Delta_p\le(2s+o(1))E_H D.
$$
Para $S=\sum P_p^2$ se tiene $S\ge D-2\sum\Delta_p-o(1)D$ en $J$, usando $z^2\ge2z-1$ en cada primo activo. Así $S^2\ge2DS-D^2\ge D^2-4D\sum\Delta_p-o(1)D^2$. Como el momento factorial de orden dos está íntegro en $H$ y los bordes cuestan $o(1)$ por (6),
$$
 E_{H\cap J}S^2\ge s^2+(1-8s)E_H D-o(1).                               \tag{9a}
$$
Por tanto, si $w\le h$ y $s\le1/8$, entonces $C_n^{(1)}(h)\ge s^2-o(1)$ con las mismas entradas recortadas. Y para todo $s$, $w\le h$ implica $Z_n(h)\ge s^2-o(1)$ por el segundo momento en $H\cap J$. Se usa $|H|/n\le w$.

## 3. Copias de la asignación y aumento del umbral

Tomo $k\ge1$ fijo y $M=\lfloor n^{(1+\alpha)/2}\rfloor$. Para $j=1,\ldots,k$ sorteo $t_j$ independientes y uniformes en $[1,M]$. Escribo $X_{p,j}(x)=X_p(x+t_j)$, $D_j(x)=D(x+t_j)$. Para cada $p$ las $k$ clases son distintas salvo un suceso de probabilidad que **no** se puede descartar sumando $O(1/p)$ en toda la banda. En cambio se pueden retirar, en cada copia, los primos para los cuales hay alguna repetición con otra copia. Sea $A'$ la lista común que queda. Entonces
$$
 \mathbb E \sum_{p\notin A'}1/p
 \le \binom k2\sum_{p\in A}\frac1p(1/p+1/M)=o(1),                       \tag{10}
$$
donde $p\notin A'$ se restringe a $A$. Por (6) el grado de las clases retiradas en cualquier copia tiene cuadrado de norma media $o(1)$ en esperanza. Así, en expresiones de cuarto momento de la forma $(\sum_p X_{p,j} V_p^2)^2$ con $|V_p|\le 3$, el coste de retirarlas es $o(1)$ en esperanza integrada por Cauchy contra $D_j$. Se pueden hacer los cálculos de cada copia antes de este descuento.

Considero un conjunto testigo $E\subset J$ con $|E|\le hn$ y lo recorto a $E_0=E\cap[N+M,n+1-N-M]$. El coste en $E_E D^2$ es $o(1)$ por (6) en los bordes. Sea $E_j=E_0-t_j$. Su unión tiene tamaño $\le khn$ y en cada $x\in E_j$ las consultas trasladadas de todas las copias permanecen en $I$.

**Indicadores disjuntos.** Parto de una elección $F_p\le X_p$ disjunta. Formo $\widetilde F_p$ dando cada sitio a la primera copia en que $F_p(x+t_j)=1$ para algún primo, y dentro de ella a ese primo. En cada sitio de $I$ hay a lo sumo un ganador, también cuando se repite algún resto. Fuera de $I$ dejo las entradas en cero. Defino $\widetilde P_p,\widetilde L_p$ como en §2, ahora con $\widetilde F_p$. Se tiene $\widetilde L_p\ll_k1/p$ y $\widetilde P_p\le1+o(1)$. Sobre cada $E_j$ defino
$$
 V_j(x)=\sum_p X_{p,j}(x)\widetilde P_p(x)^2.
$$
En la unión de los $E_j$, la integral de $(\sum_p |T_p\widetilde F_p|^2)^2$ mayoriza $\sum_j E_{E_j}V_j^2$ salvo $o(1)$ en esperanza. En efecto se restringe $V_j$ a $A'$ según (10). Para cada $x$ los sumatorios restringidos de las distintas copias usan conjuntos disjuntos de primos. Sustituir $\widetilde P_p$ por $T_p\widetilde F_p$ en cada sumatorio altera $V_j$ en $O_k(n^{-u}D_j)$ pues solo se usan primos activos en la copia. El coste tras cuadrar es $o(1)$ por (6), incluso para $h$ fijo.

Fijado $t_j$ y $x=y-t_j$, $y\in E_0$, en cada sitio de entrada de la copia $j$ la probabilidad de que una copia anterior concreta lo reclame es a lo sumo $s_n+O(n^v/M)$ por el recuento en un intervalo de $M$ enteros. Por independencia, la probabilidad de conservarlo frente a **todas** las anteriores es al menos $(1-s)^{j-1}-o(1)$. Por positividad,
$$
 \mathbb E[\widetilde P_p(y-t_j)\mid t_j]
       \ge ((1-s)^{j-1}-o(1))P_p(y).
$$
Usando Jensen dos veces en $V_j^2$ y sumando, alguna elección de traslaciones da al menos
$$
 \left(\sum_{j=1}^{k}(1-s)^{4(j-1)}\right)
           E_E\left(\sum_p |T_p F_p|^2\right)^2-o(1).
$$
Aquí se usaron el recorte de $E$ y la sustitución justificada en §2. Resulta la primera cota de (2a). Para cada $k$ bastan $k$ clases por primo, con los mismos desplazamientos para todos. El paso $k\to\infty$ se hace **después** de los límites de colas.

**Una función común.** Para la segunda parte de (2a), uso $E$ de la definición de $Z_n(h)$ y $f=2\,1_{\{\sum D_j>0\}}-1$ en $I$. En $x\in E_j$ y para $X_{p,j}(x)=1$,
$$
 T_p f(x)=2\sum_z W(x-z)1_{\{\sum D_i(z)=0\}}+O(n^v/N).
$$
Sobre su propia clase $f$ vale uno. Condicionalmente en $t_j$, los demás traslados dejan libre cada sitio con probabilidad al menos $(1-s)^{k-1}-o(1)$. La masa con peso $W$ que la copia $j$ deja libre es al menos $1-s-o(1)$ por (7) y la cota de la unión por la suma. Luego la esperanza condicional de $T_p f(x)$ es al menos $2(1-s)^k-o(1)$. El mismo argumento con Jensen, (10) y la disjunción en $p$ de los sumatorios restringidos prueba la segunda cota de (2a). En estas copias no se ha supuesto independencia de los sitios vecinos.

Se obtiene (2) tomando límites en (2a). Para los dos primeros casos del margen explícito de §1, si $w_*<h_0/k$ habría infinitos tamaños con una elección de $w\le h_0/k$. Aplicar (9a) y la cota para $Z_n$ en ese nivel, y después (2a), contradice la hipótesis correspondiente de §1. En el paso al exponente se toma $\delta\uparrow h_0/k$.

### 3.1. Optimalidad de la regla de prioridad con dos copias

Supongo $w\to0$, $k=2$ y el mismo sorteo. Para cada resultado del sorteo se permite maximizar la expresión de $C_n(h)$ con cualquier $F_p\le1_{\{X_{p,1}+X_{p,2}>0\}}$ disjuntos y cualquier $E$ admisible. Denoto este máximo por $V_n(h)$. En la sucesión dada,
$$
 \lim_{h\downarrow0}\liminf_n\mathbb E V_n(h)
 =\lim_{h\downarrow0}\limsup_n\mathbb E V_n(h)
 =s^2(1+(1-s)^4).                                                       \tag{11}
$$
La cota inferior ya se probó en media en §3 sobre los indicadores de §2. Pruebo la superior. Todas las cotas usadas para la asignación y para $E$ son simultáneas.

Retiro las repeticiones según (10). Para la cota superior esto cuesta $o(1)$ en esperanza, pues la suma de cuadrados retirada se acota por una constante por el grado retirado más $O(\sum p^{-2})$, y la suma total por $O(1+D_1+D_2)$. Para cada primo restante separo $F_p=F_{p,1}+F_{p,2}$ según la clase que lo contiene, y pongo
$$
 a_{p,j}(x)=p\sum_y W(x-y)F_{p,j}(y),\qquad
 Y_j(x)=\sum_{p\in A'}X_{p,j}(x)a_{p,j}(x)^2.
$$
Se tiene $0\le a_{p,j}\le1+o(1)$ y $\sum_p |T_p F_p|^2\le Y_1+Y_2+o(1)$ para la familia restante. El producto $Y_1Y_2$ sobre $E$ cuesta $O(h)+o(1)$ en esperanza integrada. En efecto fuera de $\{D_1\ge2\}\cup\{D_2\ge2\}$ está acotado, y
$$
 R_0(x)=D_1(x)D_2(x)\left(1_{D_1(x)\ge2}+1_{D_2(x)\ge2}\right)
$$
tiene media esperada $o(1)$ incluso en $[1-N,n+N]$ con divisor $n$. Para cada sitio los desplazamientos son independientes y $\mathbb E D_j(x)\le s_n+O(n^v/M)$. La media del otro grado multiplicado por el indicador de su parte múltiple es $\le 2w+O((M+N+n^v)/n)$ al incluir los bordes por (6).

En $Y_j^2$ la diagonal cuesta $O(\sqrt h)$ por (6) y Cauchy. Extiendo fuera de $E$ hasta $I$ los términos positivos con dos primos distintos. Para cada producto $a_{p,j}^2 a_{q,j}^2$ se puede reemplazar $X_{p,j}X_{q,j}$ por $1/(pq)$ en la media con error $O(1/n+1/N)$. En efecto la variación de cada $a_{p,j}$ en un paso es $O(1/N)$ al sumar la diferencia de $W$ sobre un solo resto, y las sumas parciales del indicador de la pareja menos su media tienen módulo a lo sumo uno. Se aplica sumación por partes. La suma de los errores es $o(1)$. Así basta mayorar
$$
 E_I\sum_j\left(\sum_{p\in A'} a_{p,j}^2/p\right)^2
 \le s_n E_I\sum_{p\in A',j}a_{p,j}^4/p .
$$

En cada sitio $x$ tomo un subconjunto cualquiera de las parejas $(p,j)$ restantes, con masas $b_1,b_2$ por copia, $z=b_1+b_2$, y grados correspondientes $d_1,d_2$. La suma parcial de $a_{p,j}(x)/p$ no supera la masa con peso $W(x-\cdot)$ de la unión de esas clases, por la disjunción de las entradas. El indicador de esa unión es a lo sumo $d_1+d_2-d_1d_2+R_0$. Con (7), omitiendo en el producto las clases distintas de un mismo primo, la suma parcial es por tanto
$$
 \le z-b_1b_2+R(x)+o(1)
 \le z-s_n(z-s_n)_+ +R(x)+o(1),\qquad R=W*R_0.
$$
La diagonal omitida cuesta $O(\sum p^{-2})$ y el error de $o(1)$ es uniforme. Se ha usado $(s_n-b_1)(s_n-b_2)\ge0$. Además $\mathbb E E_I R=o(1)$ por el control de $R_0$.

Eligiendo los $a_{p,j}>\lambda$ para $0\le\lambda\le2$, restando $\lambda z$ y maximizando en $0\le z\le2s_n$, queda
$$
 \sum_{p\in A',j}(a_{p,j}-\lambda)_+/p
 \le s_n\left((1-\lambda)_++(1-s_n-\lambda)_+\right)+R(x)+o(1).
$$
Integrar con $12\lambda^2\,d\lambda$ recupera las cuartas potencias, pues $12\int_0^a\lambda^2(a-\lambda)\,d\lambda=a^4$. El coste es $s_n[1+(1-s_n)^4]+O(R(x))+o(1)$. Esto prueba (11). Para tres copias no se ha supuesto que un recuento en parejas controle la unión de todas las subfamilias.

## 4. Eliminar las entradas en el problema de integrabilidad uniforme

### 4.1. Operaciones con conjuntos de residuos

En un intervalo de longitud $N$, (6) da
$$
 \frac1N\sum d^2\le(1+o(1))(t+t^2)
$$
con error relativo uniforme incluso para $t$ grande. En una parte de densidad nula la diagonal cuesta $o(1)$ si $t=O(1)$, por Cauchy. Así $\mathcal U(c)\le c^2$.

Se puede permitir $t\le c+o(1)$ en la definición de $\mathcal U(c)$. Si $c>0$, fijo $0<r<1$ y conservo cada resto con probabilidad $r$ independientemente. La nueva masa tiene varianza $\le n^{-u}t$, por lo que supera $c$ con probabilidad $o(1)$. El coste de ese suceso en la media cuadrática es $o(1)$, por la cota anterior para la familia entera. La media esperada del cuadrado en la parte escogida es al menos $r^2$ veces la inicial por Jensen. Tomo $r\uparrow1$. El caso $c=0$ se obtiene directamente de (6).

Hay una operación inversa útil. Para $\ell\ge1$ entero y $0\le b<1$ se cumple
$$
                  \mathcal U((\ell+b)c)\ge(\ell+b^2)\mathcal U(c).        \tag{12}
$$
Elijo máscaras en una sucesión de intervalos de longitud $N$ y conjuntos $S$ de densidad nula que se acerquen al extremo de $\mathcal U(c)$. Puedo suponer $\max_p |R_p|/p=o(1)$. Al retirar los primos con $|R_p|/p>\eta$ el grado eliminado es a lo sumo $c/\eta$, de modo que su norma cuadrática en $S$ con divisor $N$ tiende a cero eligiendo $\eta\downarrow0$ suficientemente despacio.

Tomo $\ell$ copias completas y una en la que conservo cada resto con probabilidad $b$. Esta última puede elegirse con masa $\le bc+o(1)$ y al menos $b^2$ veces la media cuadrática original en $S$ salvo $o(1)$, por el mismo argumento de varianza. Traslado independientemente cada copia y su $S$ por un entero uniforme de $[1,L]$, $L=\lfloor n^{(v+\alpha)/2}\rfloor$. La pérdida por salirse del intervalo es $o(1)$ por (6) en los $L$ últimos sitios originales. Entre dos copias la masa esperada de residuos coincidentes es a lo sumo
$$
       \sum_p\frac{|R_p|^2}{p}(1/p+1/L)
        \le (1+n^v/L)c\max_p |R_p|/p=o(1).
$$
Elijo traslaciones con masa total de repeticiones $o(1)$. Retirar todos los residuos repetidos cuesta $o(1)$ en norma cuadrática en cada copia por (6). Los grados que quedan se suman sin repetición de ningún resto del mismo primo. El cuadrado de la suma mayoriza la suma de los cuadrados sobre la unión de los $S$ trasladados y recortados. Esto prueba (12).

Para pasar de $I$ a ventanas de longitud $N$, cada $x\in J$ pertenece a $N$ ventanas completas $B\subset I$. Así, promediar $N^{-1}\sum_{x\in E\cap B}D(x)^2$ sobre todos sus inicios, con divisor $n$, recupera $E_E D^2$. Si $|E|\le hn$, las ventanas con $|E\cap B|>\sqrt h\,N$ son a lo sumo $\sqrt h\,n$ por doble cuenta, y cada media está acotada por (6). Las restantes se trasladan a $[1,N]$ trasladando también los residuos. En consecuencia $\mathcal U(s)\ge\mathcal Z$, pues $t=s_n=s+o(1)$. Con $\ell=m$ y $b=\theta$ en (12) esto da (4).

**El caso de densidad fija para $U_n$.** Pruebo la tercera afirmación sobre el margen explícito de §1. Si $w_*<h_0/k$, en una subsucesión tendríamos $|H|/n\le w\le h_0/k-\eta$ para algún $\eta>0$. Hay una ventana completa $B$ con $|H\cap B|\le h_0N/k$ por el promedio sobre las $\lfloor n/N\rfloor$ ventanas disjuntas iniciales, pues $N=o(n)$. En **cada** ventana (6) da
$$
 \frac1N\sum_{x\in H\cap B}D_F(x)^2\ \ge\
                 \left(\sum_{p\in F}1/p\right)^2-o(1)
                 \qquad(F\subseteq A),
$$
donde $D_F=\sum_{p\in F}X_p$. En efecto fuera de $H$ se anula el segundo momento factorial incluso tras limitar los primos.

Traslado la ventana a $[1,N]$. Uso $m$ copias de la lista completa y, si $\theta>0$, otra de una sublista de masa $(1-ms)+o(1)$. Si la masa total de las copias superase uno, reduzco la última lista hasta entrar en el presupuesto. Las masas objetivo se alcanzan con error $o(1)$ agregando o quitando primos de uno en uno, porque $s_n\to s$ y cada paso es $\le n^{-u}$. Esto incluye $\theta=0$ con $k=m$. Desplazo las $k$ copias y su parte $H\cap B$ por $0,1,\ldots,k-1$ respectivamente. No se repite ningún residuo de un mismo primo, pues $p>k$ para $n$ grande. El borde perdido cuesta $o(1)$ por (6). Sobre la unión trasladada, de tamaño $\le h_0N$, el cuadrado del grado conjunto domina la suma de los cuadrados de cada copia en su parte. Luego $U_n(1,h_0)\ge m s^2+(1-ms)^2-o(1)$ en esa subsucesión. Esto prueba el margen por contradicción.

### 4.2. Cotas superiores en (3)

Para una ventana completa $B$ de $N$ sitios fijo
$$
 m_p=\frac1N\sum_{y\in B} f_p(y),\qquad
 P_{p,B}(a)=\frac pN\sum_{\substack{y\in B\\y\equiv a\ (p)}} f_p(y)-m_p.
$$
En $J$ se tiene la identidad exacta
$$
              T_p f_p(x)=\frac1N\sum_{B\ni x}P_{p,B}(x\bmod p).
$$
La cuarta potencia de la norma euclídea es convexa. Basta pues controlar las medias de $(\sum_p |P_{p,B}(x\bmod p)|^2)^2$ en las ventanas como en §4.1.

Para entradas disjuntas, $|P_{p,B}|\le1+O(n^v/N)$ y
$$
 \sum_p\frac1p\sum_a |P_{p,B}(a)|^2\le(1+O(n^v/N))\sum_p m_p\le1+o(1).
$$
En efecto, antes de restar su media, cada perfil está entre cero y $1+p/N$. Para una entrada común $f$ y $a_0=|N^{-1}\sum_B f|$ se tiene
$$
 |P_{p,B}|\le 1+a_0+O(n^v/N),\qquad
 \sum_p\frac1p\sum_a |P_{p,B}(a)|^2\le 1-a_0^2+o(1).                     \tag{13}
$$
Por Parseval en cada grupo de residuos, la última suma es la energía de las muestras $N^{-1}\sum_{x\in B}f(x)e(-x\xi)$ en las fracciones $\xi=l/p$, $1\le l<p$, donde $e(z)=\exp(2\pi i z)$. Agrego la muestra cero una sola vez. Las ondas correspondientes, con medida uniforme en $B$, tienen matriz de Gram con diagonal uno y sumas de módulos fuera de la diagonal $O(n^{2v}\log n/N)=o(1)$ por la separación circular $n^{-2v}$ y la serie geométrica. Aplicando $2|zw|\le |z|^2+|w|^2$ y dualidad, la energía total es $\le(1+o(1))N^{-1}\sum_B|f|^2$. Resto la muestra cero, de energía $a_0^2$. Se obtiene (13).

Normalizo los cuadrados de los perfiles por un divisor $D_0=(1+n^v/N)^2$ para las entradas disjuntas o $D_0=(1+a_0+n^v/N)^2$ para la común. Incluyo cada resto independientemente en la máscara de su primo con probabilidad $|P_{p,B}(a)|^2/D_0$. En cada sitio el cuadrado de la suma de los cuadrados está acotado por $D_0^2\mathbb E d(x)^2$ por Jensen. La masa $t$ de las máscaras tiene media $\le1+o(1)$ y varianza $O(n^{-u})$ en ambos casos. Por tanto todas las medias de cuarta potencia en ventanas completas son $O(1)$ por (6). Esto permite descartar las ventanas con exceso de sitios de $E$ como en §4.1.

En una sucesión de las demás ventanas, extraigo si hace falta una subsucesión con $a_0\to a$. Salvo probabilidad $o(1)$ se tiene $t\le1+o(1)$ en el caso disjunto y $t\le c+o(1)$ en el común, $c=(1-a)/(1+a)$, por (13). Se puede tomar el margen sobre la media igual a $n^{-u/4}$. En el suceso excepcional la esperanza restringida de $t+t^2$ es $o(1)$ por la varianza y la media acotada, de modo que el coste en (6) es despreciable. El §4.1 muestra así que
$$
       \mathcal C\le\mathcal U(1),\qquad
       \mathcal B\le\sup_{0\le a\le1}(1+a)^4\mathcal U((1-a)/(1+a)).
$$
Para justificar la uniformidad, se puede escoger en cada tamaño la ventana admisible que dé la mayor media restringida y aplicar allí el argumento de subsucesiones.

Para $a<1$, sea $r=1/c=\ell+b$ con $\ell\ge1$ entero y $b\in[0,1)$. Entonces $\ell+b^2\ge r-1/4$. Aplicando (12) y usando $1+a=2r/(1+r)$, la contribución es a lo sumo $2\mathcal U(1)$, pues
$$
 (1+r)^4(r-1/4)-8r^4
 =r^3(r^2-17r/4+5)+5r^2/2-1/4>0\quad(r\ge1).
$$
La cuadrática tiene discriminante negativo. Para $a=1$ se usa $\mathcal U(0)=0$.

Finalmente $\mathcal C\le\mathcal B$ ya en las cantidades finitas. Para indicadores disjuntos elijo $f=\sum_q \sigma_q F_q$ con signos independientes equiprobables. Entonces $|f|\le1$ y $\mathbb E\sum_p |T_p f|^2=\sum_{p,q}|T_p F_q|^2\ge\sum_p |T_p F_p|^2$. Jensen y el máximo para cada $E$ fijo dan la afirmación de B-272.

### 4.3. Construir de nuevo entradas disjuntas

Tomo máscaras de masa $t\le1$ en $[1,N]$ con el conjunto $S$ de densidad nula. Relleno $I$ con bloques completos de $3N$ sitios y omito el resto. Pego en el tercio central de cada bloque una copia de $S$. Traslado las máscaras por la misma cantidad y uso sus clases completas en todo ese bloque. Para convertirlas en indicadores disjuntos doy a cada primo una prioridad uniforme en $[0,1]$, independiente de las demás, y cada sitio alcanzado se asigna al primo incidente de menor prioridad.

Fijo $x$ en el tercio central, $p$ activo en $x$ y su prioridad $\lambda$. Para cada $y\equiv x\bmod p$ del bloque, la probabilidad condicional de conservarlo es al menos uno menos $\lambda$ veces el número de los otros primos activos en $y$. Por (7), para $P_p$ definido en §2,
$$
 \mathbb E[P_p(x)\mid\lambda]\ge1-\lambda\sum_{q\ne p}|R_q|/q-o(1)
                              \ge1-\lambda-o(1).
$$
Toda la ventana triangular está en el bloque. Como $P_p\ge0$, por Jensen e integración $\mathbb E P_p(x)^2\ge1/3-o(1)$ en cada primo activo. Otra aplicación de Jensen da $\mathbb E(\sum P_p^2)^2\ge(1/9-o(1))d(x)^2$. El término de centrado cuesta $o(1)$ en la media restringida. En efecto $\sum L_p\le1$ por disjunción, $0\le P_p\le1+o(1)$ y $P_p=0$ en cada primo inactivo en ese tercio. El error tras elevar al cuadrado es $O(d(x)+1)$ y la media restringida de esta cantidad tiende a cero por (6). Alguna asignación alcanza la esperanza integrada. Los tercios centrales suman $(1/3+o(1))n$ sitios y están en $J$. Se prueba $\mathcal C\ge\mathcal U(1)/27$, cerrando (3).

El mismo reparto por prioridad en una sola lista de clases en $I$, sin dividirlo en bloques, mejora también la primera cota de (1) a $\mathcal C_1\ge(1-s+s^2/3)^2\mathcal Z$. En efecto en $x\in J$ y un primo activo la media condicional anterior es entonces $\ge1-\lambda s-o(1)$, y $\int_0^1(1-\lambda s)^2\,d\lambda=1-s+s^2/3$. Se aplica Jensen y el control del centrado de §2.

**Qué queda de la multiplicidad.** En $\mathcal U(1)$ la alternativa siguiente es exacta para detectar si el límite es positivo. Basta que haya cola positiva con una sola clase por primo en $[1,N]$, o que la haya con máscaras limitadas a una colección de primos de masa recíproca $o(1)$. A la inversa, si fracasa lo primero, en cualquier sucesión con cola positiva se pueden descartar las máscaras con $|R_p|\le K$ para cada $K$ fijo. En efecto se separan en $K$ capas de una clase por primo, completando los huecos arbitrariamente, y se aplica la desigualdad triangular a las normas cuadráticas en $S$. Al tomar $K\to\infty$ con suficiente lentitud, los primos restantes tienen masa $\le1/K$. Esta distinción usa $[1,N]$ y no identifica el primer caso con el problema de una clase en $[1,n]$.

## 5. Qué cotas fuertes fallan

### 5.1. Un único centro y la diagonal en (49)

Para toda la franja, elijo como clase de cada primo la de $z=\lfloor n/2\rfloor$. Doy cada sitio alcanzado al menor primo que lo toca. Fuera de $z$ el grado es a lo sumo dos, porque tres primos dividirían un entero no nulo de módulo $<n$ y su producto es $>n$. El sitio $z$ aporta $O(n^{2v-1})$ al segundo momento. Sea $E_2=J\cap\{D=2\}$. Se tiene $|E_2|/n\to s^2/2$ por (6). Para $x\in J$ activo en $p$, (7) da
$$
          T_p F_p(x)\ge 1-a_p-o(1),\qquad a_p=\sum_{q\in A,\ q<p}1/q .
$$
En efecto los recortes de la clase por los primos anteriores cuestan a lo sumo $a_p+O(n^{2v}/N)$, y el centrado cuesta $O(1/p)$.

En $E_2$ hay exactamente dos primos activos en las clases originales. Por (6) aplicado a cada pareja, retirando $z$ y los dos bordes,
$$
 E_{E_2}\sum_p |T_p F_p|^2
   \ \ge\ s_n\sum_p(1-a_p)^2/p-o(1)
   =s^2(1-s+s^2/3)+o(1).
$$
La suma es la de Riemann de $\int_0^s(1-t)^2\,dt$ con paso máximo tendente a cero. Cauchy da una cota inferior $2s^2(1-s+s^2/3)^2-o(1)$ para el cuarto momento restringido a $E_2$. Escojo las $\lfloor0{,}48s^2 n\rfloor$ posiciones de mayor valor en ese conjunto. Conservan al menos una fracción $0{,}96-o(1)$ del momento. En particular
$$
 \liminf_n C_n^{(1)}(0{,}48s^2)
      \ge \frac{48}{25}s^2(1-s+s^2/3)^2 > s^2,                           \tag{14}
$$
pues $s<1-\log 2<0{,}307$. Así (49) falla para todos los $h_0\ge0{,}48s^2$ incluso con una sola clase. Este perfil tiene $w\to s^2/2$ y cola de densidad nula igual a cero. El ejemplo obliga a conservar el orden de los límites.

### 5.2. Momentos superiores

Para las entradas disjuntas libres y para $Qf=(\sum_p |T_p f|^2)^{1/2}$ con una función real acotada, ninguna cota uniforme de la media de la potencia $r$ es posible si $r>2\alpha/v$. Para las disjuntas de una sola clase falla al menos si $r>2/v$. En particular no se puede escoger un único $r>4$ que sirva en el primer caso para todos los $\alpha>2v$ de una misma franja.

En el primer caso escojo $\rho\in(u,v)$ con $\rho r/2>\alpha$. En $(P,32P]$, $P=n^\rho$, hay $\gg P/\log P$ primos y su masa es $o(1)$. Para la cota inferior basta observar que cada primo aporta $\le\log(2l)$ al logaritmo de $\binom{2l}l$, por la fórmula de los suelos para los factoriales. Como el binomial es al menos $4^l/(2l+1)$, se tiene $\pi(x)\ge(\log 2-o(1))x/\log x$. Se usa también el extremo superior de §2.

En cada bloque completo de longitud $2N$ asigno los sitios de las clases que pasan por el sitio número $N$ del bloque, usando solo estos primos y dando prioridad a los menores. Se obtienen indicadores globalmente disjuntos, con entradas vacías para el resto. En cada uno de los $\gg n/N$ centros de $J$, el mismo cálculo de (7) da $T_p F_p\ge1-o(1)$ para todos los primos retenidos. Para una sola función común tomo el indicador de la unión. Pasa lo mismo, pues en la clase propia vale uno en toda la ventana, y la media global en ella cuesta $o(1)$. Así la media de la potencia $r$ es $\gg (P/\log P)^{r/2}/N$, que diverge. Para una sola clase por primo tomo un centro en todo $I$ y $\rho r/2>1$. Basta entonces el término $(P/\log P)^{r/2}/n$. Las cotas dejan abierta una parte del intervalo $r>4$ cuando se fijan las escalas.

## 6. Una obstrucción con muchas clases, en densidad fija arbitrariamente pequeña

Esta sección usa una entrada externa adicional, separable de (1)–(14). Uso la forma cuantitativa del teorema de Ben Green y Terence Tao, *The primes contain arbitrarily long arithmetic progressions*, Annals of Mathematics **167** (2008), 481–547. Basta la consecuencia siguiente de la cota inferior de su prueba. Para $k\ge3$ fijo y todo $\eta>0$ fijo hay al menos $P^{2-\eta}$ progresiones $q,q+d,\ldots,q+(k-1)d\le P$ de primos, $d>0$, para todo $P$ suficientemente grande. Es más débil que la cuenta de orden inferior $P^2/(\log P)^k$ con constante dependiente de $k$. No se ha consultado una copia externa en este trabajo. No se usa un teorema de primos en intervalos cortos.

### 6.1. Dos variables independientes a partir de progresiones ordinarias de primos

Para $u<\rho<v$ fijo tomo $P=n^\rho$ y $\delta>0$ tan pequeño que $\rho(1-\delta)>u$. Las parejas de enteros $q,d$ con uno de ellos menor que $P^{1-\delta}$ cuestan $O(P^{2-\delta})$, de modo que puedo elegir una progresión como arriba con ambos parámetros al menos $P^{1-\delta}$ usando $\eta=\delta/2$. Escribo $p_i=q+i d$, $0\le i<k$. Todos pertenecen a la franja y $(q,d)=1$ por la primalidad de $q,q+d$.

Elijo $a$ inverso de $d^2$ módulo $q$, $b$ inverso de $q^2$ módulo $d$ y
$$
 c=\frac{a d^2+b q^2-1}{qd}\in\mathbb Z,\qquad
 l_i=a+c i+b i^2.
$$
La igualdad esencial es
$$
       \frac aq+i\frac bd-\frac{l_i}{p_i}
                =\frac{i}{q d p_i}.                                    \tag{15}
$$
Se obtiene multiplicando por $qdp_i$. El numerador $l_i$ es no nulo módulo $p_i$ porque $p_i>i$, salvo que para $i=0$ se usa directamente $l_0=a$. En todo $I$ el error de fase es $O_k(n/P^{3(1-\delta)})=o(1)$ por $u>1/3$. Así se pueden tomar pasos $d$ incluso de orden comparable con los primos. Esta elección de numeradores difiere de la linealización de recíprocos de [B-273, (18)](../energia_breve/informe.md) para cubos con incrementos pequeños.

Para $x$ uniforme en $I$, o en $[1,N]$, las variables
$$
        X=\{a x/q\},\qquad Y=\{b x/d\}
$$
convergen conjuntamente a la medida de probabilidad del toro $\mathbb T^2$. En un periodo de $qd$ posiciones visitan la malla producto exactamente una vez por el teorema chino de los restos. El periodo es $o(N)$ y ambos denominadores divergen. Eliminar $I\setminus J$ no afecta a la conclusión en $I$. Todos estos pasos se hacen con $k$ fijo.

Esto permite trasladar a $\mathcal U(1)$ cualquier lista finita de máscaras $1_{X+iY\in B_i}$ en el toro, donde los $B_i$ son uniones finitas de intervalos de longitud total $\sum_i |B_i|\le1$. Se usa $R_{p_i}=\{z:l_i z/p_i\bmod 1\in B_i\}$, y vacíos en los demás primos. La masa difiere de $\sum_i |B_i|$ en $o(1)$. Para cualquier parte del toro con frontera de medida cero, tomando los puntos de la malla que caen en ella, el segundo momento restringido converge al correspondiente del toro. En efecto fuera de una vecindad arbitrariamente pequeña de las fronteras de las franjas, (15) recupera los indicadores. Luego se aplica la regla de las sumas de Riemann y se reduce la vecindad. Para una sucesión de tales ensayos del toro con densidades tendiendo a cero se puede escoger $n$ creciente en cada ensayo de forma que ambos errores tiendan a cero, y usar §4.1. Por tanto una cola positiva en ese modelo ya refutaría la integrabilidad uniforme de (3).

### 6.2. Un ejemplo disjunto explícito

Para cada $p_i$ uso todas las clases con $\|l_i z/p_i\|_{\mathbb T}\le 1/(2k)$, con distancia al entero más próximo. En todo $I$ doy cada sitio alcanzado al menor $i$ incidente. Son entradas admisibles para $C_n$. En un sitio $x\in J$ de una clase de $p_i$, se tiene por (7)
$$
             T_{p_i} F_{p_i}(x)\ge 1-\frac{i+1}{k}-o(1).
$$
La pérdida de la parte sobre su clase por los conjuntos anteriores cuesta a lo sumo $i/k+o(1)$ y la media restada a lo sumo $1/k+o(1)$. El error uniforme $O(n^{2v}/N)$ admite también estas máscaras de masa total acotada.

En el cuadrado de representantes $[-1/2,1/2)^2$ el paralelogramo
$$
        |X|\le1/(2k),\qquad |X+(k-1)Y|\le1/(2k)
$$
tiene área $A_k=1/[k^2(k-1)]$. Cada valor intermedio $X+iY$ se controla en los reales por convexidad, sin reducir módulo uno. En su interior, retirando si hace falta una capa de grosor $o(1)$ por (15), se activan los $k$ primos. La convergencia de las mallas se puede aplicar primero a cada paralelogramo reducido por un margen fijo, haciendo tender luego ese margen a cero. En estos sitios la suma de cuadrados es al menos
$$
   M_k-o(1),\qquad M_k=\sum_{i=1}^{k}(1-i/k)^2
                  =\frac{(k-1)(2k-1)}{6k}.
$$
Así, para todo $h>0$ fijo,
$$
                \liminf_n C_n(h)\ \ge\ M_k^2\min(h,A_k) \quad(k\ge3).     \tag{16}
$$
Se escogen como máximo $\lfloor hn\rfloor$ sitios del paralelogramo. En particular $\liminf_n C_n(h)\gg h^{1/3}$ cuando $h\downarrow0$, tomando por ejemplo $k=\lceil h^{-1/3}\rceil$ para cada $h$ antes de hacer crecer $n$.

En la franja numérica de §1, $k=3700$ ya da más de $s^2$ con $h=2\cdot10^{-11}$. Con $k=64$ se supera incluso el umbral amplificado de $\mathcal C$ en (5) para $h=4\cdot10^{-6}$. Estas son obstrucciones en los primos y las entradas de la pregunta libre. Los primos usados por cada ejemplo fijo tienen masa recíproca $o(1)$, compensada por el número de residuos en cada uno. En (16) el lado derecho optimizado en $k$ todavía tiende a cero al decrecer $h$, por lo que este ejemplo no refuta (49) para **todo** $h_0>0$.

## 7. El óptimo con tres o más copias por una ley de ternas trasladadas

La dificultad para extender (11) es contar la unión de tres subfamilias **escogidas después** de ver los desplazamientos. Se necesitaría información de ternas. Para ello sirve una matriz rectangular con índices $(p,q)$ y $r$. La idea de estimar la traza de cuarto orden procede de B-275 §§2–3, `research/packets/ondas_exactas/informe.md` en `4a7fd50a09318445e03f6f317983f91fcd9d46b8` de `main`. Allí se mueve la ventana común de dos clases. Aquí se traslada una familia respecto de las otras dos. El recuento y la aplicación siguientes se demuestran aparte.

### 7.1. Solo hace falta aleatorizar una de las tres familias

Supongo $5v/2<a<1$, $L=\lfloor n^a\rfloor$ y $M\ge1$ entero. Tomo tres listas de clases $X_p,Y_p,Z_p$ fijadas en todos los enteros, una clase por primo y por lista. Pueden coincidir todas. Fijo un intervalo $B$ cualquiera de longitud $L$ y escribo
$$
 A_{pqr}(t)=\frac{pqr}{L}\sum_{x\in B}X_p(x+t)Y_q(x)Z_r(x)-1
$$
para primos distintos dos a dos. Para $t$ uniforme en $\{1,\ldots,M\}$ se tiene
$$
 \mathbb E_t\left[
  \sup_{|c_{pq}|,|d_r|\le1}
  \left|\sum_{p,q,r\ {\rm distintos}}
       \frac{c_{pq}d_r}{pqr} A_{pqr}(t)\right|^4\right]
              \ll (1+n^{2v}/M)\,n^{5v-2a}(\log n)^4 .                                 \tag{17}
$$
Los coeficientes pueden ser complejos. Se puede usar en su lugar $c_{pr}d_q$ o **$c_{qr}d_p$**, con tabla libre sobre las dos familias que permanecen quietas. También se puede elegir $t$ uniforme en cualquier intervalo de $M$ enteros. En particular para una ventana fija basta $M\ge n^{7v-2a+\epsilon}$ con $\epsilon>0$ fijo para obtener un ahorro de potencia.

La estimación es uniforme en las clases fijadas **antes** de $t$ y en el intervalo fijo. Por tanto se pueden trasladar antes las otras dos listas por sendas cantidades arbitrarias, o condicionar en ellas cuando sus desplazamientos son independientes de $t$. No se afirma que tras observar $t$ se puedan cambiar los residuos, pues se podría deshacer el traslado.

Más generalmente, se admite un traslado $t_p\bmod p$ por primo de la primera lista, sustituyendo $X_p(x+t)$ por $X_p(x+t_p)$ y $1+n^{2v}/M$ por $\Lambda$ en (17), si
$$
 \mathbb P(t_p=i)\le \Lambda/p,\qquad
 \mathbb P(t_p=i,t_{p'}=j)\le \Lambda/(pp')\quad(p\ne p')
$$
para todos los residuos. Para un solo traslado en un intervalo se cumplen ambas cotas por el recuento de una clase y el teorema chino de los restos. No hace falta independencia conjunta en todos los primos.

**Reducción a tres conjuntos disjuntos.** Coloreo cada primo de manera independiente y uniforme con uno de tres colores. La suma para primos distintos es 27 veces la media de la suma restringida a $p,q,r$ de los colores primero, segundo y tercero respectivamente. Jensen permite fijar esos tres conjuntos disjuntos para la prueba, pagando $27^4$. Formo entonces
$$
 T_{(p,q),r}(t)=A_{pqr}(t)/\sqrt{p q r}.
$$
El supremo en la suma restringida es a lo sumo $s_n^{3/2}\|T\|_{\rm op}$ por las normas euclídeas de $(c_{pq}/\sqrt{pq})$ y $(d_r/\sqrt r)$. La cuarta potencia de la norma de operador es a lo sumo $\operatorname{tr}((T^*T)^2)$, por los valores singulares. Es una cantidad no negativa.

**Reducción a promedios completos.** Agrupo las filas de $T$ por el primo $p$, llamo $T^{[p]}$ a la correspondiente submatriz y $G_p=(T^{[p]})^*T^{[p]}$. Entonces
$$
 \operatorname{tr}((T^*T)^2)
 =\sum_{p,p'}\operatorname{tr}(G_pG_{p'}),\qquad
 \operatorname{tr}(G_pG_{p'})
 =\sum_{q,q'}\left|\sum_r T_{(p,q),r}\overline{T_{(p',q'),r}}\right|^2\ge0.
$$
Cada sumando en $p,p'$ solo depende de las dos variables correspondientes. Se puede por tanto pagar el factor $\Lambda$ y calcular la media suponiendo residuos independientes uniformes en todos los primos. En $p=p'$ se usa una sola variable uniforme. Es importante hacer la comparación **antes** de desarrollar los cuadrados.

**Frecuencias.** Cada producto de tres clases fija un residuo $z(t)$ módulo $pqr$. Si se incrementa $t$ en uno, la diferencia del residuo es $-qr\,\overline{qr}$ módulo $pqr$, donde la barra es la inversa módulo $p$. Por expansión del indicador y sustracción de la frecuencia cero, cada $A_{pqr}$ es suma de ondas de $t_p$ con
$$
 0<|h|\le(pqr-1)/2,\qquad
 \xi=\frac{h\overline{qr}}p \pmod 1,\qquad
 |\text{coeficiente}|\le b_{pqr}(h):=\min(1,pqr/(L|h|)).
$$
La última cota vuelve a usar la serie geométrica, esta vez en $B$. La suma de los $b_{pqr}(h)$ es $O((pqr/L)\log n)$. Podemos usar la cota hasta $0<|h|\le n^{3v}$ al ampliar sumas positivas.

En el desarrollo de la traza, al ser las entradas reales, aparecen las cuatro ternas
$$
     (p,q,r),\quad (p,q,r'),\quad (p',q',r'),\quad (p',q',r)              \tag{18}
$$
con peso $1/(p p' q q' r r')$. Tras promediar en las variables uniformes solo se conserva la frecuencia entera en cada una de ellas.

**Una suma por divisibilidad.** Fijo $q,r,r'$ con $r\ne r'$. Para $D=h_1r'+h_2r$ afirmo que
$$
       \sum_p\frac1p
        \sum_{\substack{h_1,h_2\\p\mid D}}
                   b_{pqr}(h_1)b_{pqr'}(h_2)
              \ll \frac{n^{5v}}{L^2}(\log n)^2 .                       \tag{19}
$$
Si $D\ne0$, tiene $O_{u,v}(1)$ divisores primos de la franja, pues $|D|\le2n^{4v}$. En un intervalo diádico $P<p\le2P$, mayorando los coeficientes por $\min(1,2P n^{2v}/(L|h|))$ y sumando primero en esos divisores, el coste es
$$
            \ll P^{-1}(P n^{2v}\log n/L)^2 .
$$
Se suma geométricamente en $P\le n^v$. Si $D=0$, por coprimalidad $h_1=l r$, $h_2=-l r'$ con $l\ne0$. El producto se acota por $(pq/(L|l|))^2$. La serie de cuadrados recíprocos y $\sum_p1/p=O(1)$ dan $O(n^{4v}/L^2)$. Esto prueba (19).

**Frecuencia total entera.** Pongo $D'=h_3 r+h_4 r'$ y $R=n^{5v}/L^2=o(1)$. Todas las sumas se mayoran por los módulos, y se mantienen los pesos de (18).

1. Si $p\ne p'$, la frecuencia total entera exige $p\mid D$ y $p'\mid D'$ al reducir por separado en esos dos primos. Para $r\ne r'$ aplico (19) dos veces y sumo los restantes pesos. El coste es $O(R^2(\log n)^4)$.
2. Si $p\ne p'$ y $r=r'$, se exige $h_1+h_2\equiv0\bmod p$ y la condición análoga para $p'$. En una sola clase de $h_2$ módulo $p$ la suma de $b_{pqr}(h_2)$ es $O(1+qr\log n/L)=O(1)$, separando el término más próximo a cero y usando el espaciado $p$. Por tanto la suma de las cuatro amplitudes multiplicadas, con las dos congruencias, cuesta $\ll (pqr)(p'q'r)(\log n)^2/L^2$. Tras aplicar el peso, cada elección de los cinco índices cuesta $O((\log n)^2/L^2)$ y el total $O(R(\log n)^2)$.
3. Si $p=p'$ y además $q=q'$ o $r=r'$, basta pagar las cuatro sumas completas. En el caso $q=q'$ el producto con el peso cuesta $\ll p^2q^2rr'(\log n)^4/L^4$ por elección. En el otro caso cuesta $\ll p^2q q'r^2(\log n)^4/L^4$. En cada uno hay a lo sumo $n^{4v}$ elecciones. En total resulta $O(R^2(\log n)^4)$.
4. Si $p=p'$, $q\ne q'$ y $r\ne r'$, la condición es $p\mid q'D+qD'$. Cuando este entero es no nulo, tiene $O_{u,v}(1)$ divisores primos en la banda por su tamaño $O(n^{5v})$. Para $P<p\le 2P$ y los demás primos fijos el coste de la suma en $p$ y las cuatro frecuencias, incluido el peso $1/p^2$, es $\ll P^{-2}(P n^{2v}\log n/L)^4$. Al sumar las escalas y los demás pesos resulta $O(R^2(\log n)^4)$. Si el entero se anula, es necesario que $q\mid D$ y $q'\mid D'$. Aplico (19) en $q,q'$ en lugar de $p,p'$, con $p$ fijo, y sumo los demás pesos. Se conserva esa última cota.

Las cuatro posibilidades agotan los casos gracias a la separación inicial por colores. Esto prueba (17) sin hipótesis alguna sobre $w$. El caso $c_{pr}d_q$ se obtiene permutando las dos familias fijas.

**Tabla sobre las dos familias fijas.** Para $c_{qr}d_p$ empleo la matriz $T_{p,(q,r)}=A_{pqr}/\sqrt{pqr}$. Su traza admite la misma comparación con las medias uniformes, agrupando ahora una sola fila por $p$. Escribo $Q=qr$ y $S=q'r'$ para dos columnas y enumero las cuatro entradas $(p,Q),(p,S),(p',S),(p',Q)$. El peso es $1/(pp'QS)$.

* Si $p\ne p'$ y $Q\ne S$, se exige $p\mid h_1 S+h_2 Q$, $p'\mid h_3 Q+h_4 S$. La prueba de (19) se aplica con $Q,S$ en lugar de $r,r'$ para el entero no nulo, usando la misma envolvente de amplitudes. Cuando se anula el primero, $h_1=l Q/g$, $h_2=-l S/g$, $g=(Q,S)$. Las columnas distintas tienen $g\le n^v$ por la separación de colores. El producto de amplitudes cuesta $\le (p g/(L|l|))^2$, exactamente el ahorro usado en (19). Lo mismo vale en la otra fila. El total es $O(R^2(\log n)^4)$.
* Si $p\ne p'$ y $Q=S$, las condiciones son $p\mid h_1+h_2$ y $p'\mid h_3+h_4$. Como en el caso 2 anterior la suma de las amplitudes con su peso es $O((\log n)^2/L^2)$ por elección de $p,p',q,r$. El total es $O(n^{4v}(\log n)^2/L^2)$.
* Si $p=p'$ y $Q=S$, aun pagando las cuatro sumas completas se obtiene $O(n^{9v}(\log n)^4/L^4)$, pues por elección cuesta $O(p^2 Q^2(\log n)^4/L^4)$.
* Si $p=p'$ y $Q\ne S$, el primo $p$ debe dividir $(h_1+h_4)S+(h_2+h_3)Q$. Para el entero no nulo se usa el mismo coste de los divisores que en el caso 4 anterior. Si es cero, $Q/g$ divide $h_1+h_4$ y $S/g$ divide $h_2+h_3$. En cualquier resto módulo $Q/g$ la suma de las amplitudes de la columna $Q$ es $O(1+p g\log n/L)=O(1)$ por el espaciado. La pareja de esa columna cuesta por tanto $O(p Q\log n/L)$, y la otra $O(p S\log n/L)$. El peso $1/(p^2QS)$ deja $O((\log n)^2/L^2)$ por elección de $p,q,r,q',r'$, con total $O(R(\log n)^2)$.

Así se obtiene (17) con la tercera posición de la tabla. El mismo argumento del supremo con vectores se aplica ahora con las normas de $(c_{qr}/\sqrt{qr})$ y $(d_p/\sqrt p)$.

En particular, hay convergencia **cuadrática sobre las parejas fijas**. Para $q\ne r$ elijo cualquier $d_p$, $|d_p|\le1$, y pongo $H_{qr}=\sum_{p\ne q,r}d_p A_{pqr}(t)/p$. Se obtiene
$$
 \mathbb E_t\sup_{|d_p|\le1}
      \left(\sum_{q\ne r}\frac{|H_{qr}|^2}{qr}\right)^2
                  \ll \Lambda\,n^{5v-2a}(\log n)^4 .                     \tag{19a}
$$
Para una coloración fija, restringiendo cada índice a su color, el vector $H_{qr}/\sqrt{qr}$ se obtiene de la traspuesta de la última matriz aplicada a $d_p/\sqrt p$. Su norma es a lo sumo $\sqrt{s_n}\|T\|_{\rm op}$. Se recupera el vector general por media de los restringidos con factor 27, completando con ceros. Se aplica otra vez Jensen. Aquí $d_p$ se puede escoger conociendo todos los traslados, manteniendo una sola elección para cada primo a través de todas las parejas.

### 7.2. Intervalos elegidos después de la traslación

Para $5v/2<\alpha<1$ y $M\ge N$, (17) sirve también en la convolución triangular $W$ de ese tamaño, para un centro fijo, por la representación en ventanas de longitud $N$ de (7) y Jensen. El máximo de los coeficientes se puede tomar antes de promediar en los centros. Si
$$
                  (1+5v)/3<\alpha<1,                                   \tag{20}
$$
también se puede tomar simultáneamente el máximo sobre **todos** los intervalos $B\subseteq I$ de longitud $\ge N$, con divisor $|B|$ en $A_{pqr}$, y el lado izquierdo de (17) es entonces $o(1)$.

En efecto fijo $(1+5v)/3<a<\alpha$ y divido $I$ en bloques consecutivos de $L=\lfloor n^a\rfloor$ enteros, prolongando el último si hace falta. Por $v<2/5$, implicado por (20), $a>5v/2$. Llamo $\Delta(t)$ a la mayor discrepancia en valor absoluto de (17) sobre esos bloques y todos los coeficientes. Sumando las cuartas potencias se obtiene
$$
 \mathbb E_t \Delta(t)^4\ll n^{1+5v-3a}(\log n)^4=o(1).
$$
Los bloques completos de cualquier intervalo pedido cuestan a lo sumo $\Delta$ al promediar. En cada uno de los dos fragmentos extremos la cuenta sin centrar y en valor absoluto se mayoriza por la de todo su bloque con todos los coeficientes uno, de media $\le s_n^3+\Delta$. El término principal del fragmento cuesta a lo sumo $L s_n^3$ antes de dividir. En consecuencia el error adicional es $O((L/N)(1+\Delta))$, que tiende a cero en cuarta media. En la franja de §1 se tiene $(1+5v)/3=0{,}95<0{,}96$. La elección de $B$ y de la tabla de parejas puede depender del desplazamiento. Los residuos han de quedar fijos antes de él.

### 7.3. Extensión de (11)

Bajo $w\to0$, para $k=3$ y $2\alpha>5v$, defino $V_n^{[3]}(h)$ como en (11) con la unión de las tres clases trasladadas por primo. Entonces
$$
 \lim_{h\downarrow0}\liminf_n\mathbb E V_n^{[3]}(h)
 =\lim_{h\downarrow0}\limsup_n\mathbb E V_n^{[3]}(h)
 =s^2\left(1+(1-s)^4+(1-s)^8\right).                                   \tag{21}
$$
Para la cota inferior aplico §3 con $k=3$. En la superior retiro las repeticiones por (10), y las tres partes dobles y las diagonales se tratan como en §3.1. Queda acotar $s_n E_I\sum_{p\in A',j}a_{p,j}^4/p$, con $a_{p,j}$ de ese apartado.

En la estimación de la unión para un conjunto cualquiera de $(p,j)$ uso ahora $1-\prod_{j=1}^3(1-d_j)$ con los tres grados parciales. El error puntual en el indicador de la unión es a lo sumo
$$
     R_3(x)=\sum_{j=1}^3 D_j(x)1_{\{D_j(x)\ge2\}}
                         \prod_{i\ne j}(1+D_i(x)).
$$
En efecto hay igualdad si todos los $d_j\le1$ y en otro caso basta acotar el producto en módulo. Como en §3.1, por independencia de los desplazamientos, $\mathbb E E_I (W*R_3)=o(1)$. Las medias con peso $W$ de los términos de grado uno y dos se calculan como allí.

En el término de grado tres solo pueden aparecer primos distintos, pues en $A'$ las clases de las tres copias de un mismo primo son disjuntas. Condiciono en $t_2,t_3$. Por (17) y §7.2 en cada sitio $x$, el promedio triangular del producto $d_1d_2d_3$ difiere de $b_1b_2b_3$ en módulo a lo sumo $\Delta_x+O(n^{-u})$ con $\mathbb E\Delta_x=o(1)$ uniformemente. Aquí $\Delta_x$ es el supremo de la discrepancia en las tres subfamilias, que admite seleccionar $A'$ tras el sorteo. Para el término principal los índices repetidos cuestan $O(s_n\sum p^{-2})$. No se requiere (20) para promediar en $x$.

Así toda suma parcial de $a_{p,j}(x)/p$ está acotada por
$$
      1-\prod_{j=1}^3(1-b_j) + (W*R_3)(x)+\Delta_x+o(1).
$$
Para $z=b_1+b_2+b_3$ fijo, $0\le b_j\le s_n$, el primer término se maximiza llenando sucesivamente las tres masas hasta $s_n$. Para dos masas de suma fija el producto de sus complementos es mínimo en un extremo, lo que permite dejar a lo sumo una masa interior. El máximo como función de $z$ es lineal en cada tramo de longitud $s_n$, con pendientes $1,1-s_n,(1-s_n)^2$. Resto $\lambda z$ y maximizo como en §3.1. Al integrar contra $12\lambda^2$ se obtiene la cota $s_n\sum_{j=0}^2(1-s_n)^{4j}$ más un error de media esperada $o(1)$. Esto completa (21).

**Por qué importa el sorteo.** Con las tres listas iguales a la clase cero en todos los primos y con $t=0$, toda terna cruza en cero en una ventana que lo contenga. La suma de (17) con coeficientes uno es al menos $|A|(|A|-1)(|A|-2)/L-O(1)$, que diverge porque $|A|\ge n^u s_n$ y $3u>1>a$. La misma obstrucción sirve en una ventana interior eligiendo otra clase común. Si se escogiera la primera lista después de ver $t$, bastaría cambiar sus clases a las del centro más $t$. Por tanto (17) no vale uniformemente para todos los desplazamientos ni permite elegir la lista trasladada al final. Para (21) basta la afirmación en media demostrada aquí.

Hay una dificultad cuantitativa incluso si se intenta sortear los residuos conservando una parte de los originales. Sea $V=\sum_p 1_{\{t_p=0\bmod p\}}/p$. Bajo la dominación de §7.1,
$$
 \mathbb E V^2\le\Lambda\left(\sum_p1/p^3+\left(\sum_p1/p^2\right)^2\right)
                    \ll \Lambda n^{-2u}.
$$
Así, conservar una masa fija con probabilidad separada de cero exigiría $\Lambda\gg n^{2u}$. Esto excede el alcance de (17), ya que $2u+5v>2>2a$. Si se elige el traslado **después** de observar las clases mediante una ley condicional que todavía cumple las dos cotas de §7.1, sí se conserva (17) condicionando en ellas. La posibilidad de escoger libremente un único traslado excepcional es la que no queda cubierta.

### 7.4. Tras condicionar en todas las otras copias completas

Doy una extensión de (21) con un ingrediente diferente que aprovecha la disjunción. Defino $V_n^{[k]}(h)$ como en §7.3 con $k$ copias. Siempre bajo $w\to0$, probaré
$$
 \lim_{h\downarrow0}\liminf_n\mathbb E V_n^{[k]}(h)
 =\lim_{h\downarrow0}\limsup_n\mathbb E V_n^{[k]}(h)=s^2 S_k .           \tag{21a}
$$
Para $k\ge3$ fijo escribo $c_k=k/4$ si $k\ge7$ y $c_k=k/2$ si $3\le k\le6$. Basta **una** de las dos condiciones
$$
 \begin{aligned}
 &2v<\alpha,\qquad &&\frac{2c_k(k-2)s}{3}\le(1-s)^{k-2},\\
 &5v/2<\alpha,\qquad &&\frac{c_k(k-2)(k-3)s^2}{12}\le(1-s)^{k-2}.
 \end{aligned}                                                          \tag{21b}
$$
Con $u=0{,}368$, $v=0{,}370$ la primera sirve hasta $k=31$ y la segunda hasta $k=100$. Son cotas suficientes. En la segunda, $k=3$ funciona sin condición sobre $s$, como en §7.3.

**Lema con peso arbitrario previo al sorteo.** En una ventana fija $B$ de longitud $N$ denoto por $\langle\cdot\rangle$ la media con divisor $N$. Elijo cualquier función $|F|\le1$ en $B$. En la primera lista tengo las clases completas $X_p$ y las traslado por $t$ como en §7.1. Las columnas $\lambda$ se forman con $d=0,1,2$ etiquetas adicionales. Para $d=0$ hay una columna, de módulo $Q_\lambda=1$. Para $d=1$ son primos $q$ con $Q_\lambda=q$. Para $d=2$ son parejas ordenadas de primos distintos $q,r$ con $Q_\lambda=qr$. En cada columna tomo un indicador $Y_\lambda$ soportado en un solo residuo módulo $Q_\lambda$. Los $Y_\lambda$ son disjuntos como conjuntos de sitios en $B$. Todo esto queda fijado antes del sorteo. Las columnas de dos etiquetas se obtendrán multiplicando indicadores de dos listas, disjuntas **dentro de cada una**.

Si $d\le1$ basta $2v<\alpha$, y para $d=2$ pido $5v/2<\alpha$. Con $M\ge N$ y $t$ uniforme en un intervalo de $M$ enteros, se cumple
$$
 \mathbb E_t\sup_{|a_p|,|b_\lambda|\le1}
 \left|\sum_{p\nmid Q_\lambda}a_p b_\lambda
       \big\langle(X_p(\cdot+t)-1/p)Y_\lambda F\big\rangle\right|^4=o(1).   \tag{21c}
$$
Se suma sobre $p,\lambda$ con la condición indicada. La estimación es uniforme en todos los datos previos. En particular $F$ puede depender de todas las traslaciones de las otras listas.

Para separar $p$ de los primos de las columnas sorteo para cada primo, independientemente, uno de dos colores con probabilidad $1/2$ por color. Pido el primero para $p$ y el segundo para todos los primos de $Q_\lambda$, y recupero la suma por media de las restringidas con factor $2^{d+1}$. Para los conjuntos separados uso la matriz
$$
 T_{p,\lambda}=\sqrt{pQ_\lambda}
              \big\langle(X_p(\cdot+t)-1/p)Y_\lambda F\big\rangle.
$$
Basta acotar la media de la traza como en §7.1, pues $\sum_\lambda1/Q_\lambda\le1+s_n+s_n^2$. La misma comparación por pares de filas reduce con factor $\Lambda=1+n^{2v}/M$ al sorteo de residuos uniformes independientes $t_p$.

Sea $G_p$ la matriz de Gram de la fila $p$ y $\Sigma=\sum_p\mathbb E G_p$ para los residuos independientes. Se necesitan las dos estimaciones siguientes.
$$
 \operatorname{tr}G_p\ll \rho_d,\qquad \|\Sigma\|_{\rm op}\ll n^{-u},
 \qquad
 \rho_0=\rho_1=n^{-u},\qquad \rho_2=n^{-u}+n^{2v}/N.
$$

* Si $d\le1$, cada término de la norma cuadrática de la fila cuesta $O(1/(pQ_\lambda))$ por el recuento de una clase del producto y $pQ_\lambda=o(N)$. Para $d=2$ la parte de $1/p$ cuesta en total $O(1/p)$ por el mismo recuento de las columnas solas. Para la parte con $X_p$, cada cruce con una columna ocurre a lo sumo una vez, pues $pqr>N$. La suma de los números de cruces es $\le N/p+1$ por disjunción. La suma de sus cuadrados coincide con la suma misma. El coste es $\ll p n^{2v}(N/p+1)/N^2$. Se usa $|a+b|^2\le2(|a|^2+|b|^2)$ para combinar ambas partes.
* Para cualquier vector $z$, pongo $g=F\sum_\lambda\sqrt{Q_\lambda}z_\lambda Y_\lambda$. La disjunción y $\langle Y_\lambda\rangle\le1/Q_\lambda+1/N$ dan $\langle|g|^2\rangle\ll\|z\|_2^2$. Con los perfiles centrados $P_{p,B}$ de §4.2, ahora formados con $g$, resulta
$$
 z^*\Sigma z
   =\sum_p\frac1p\left(\frac1p\sum_{a\bmod p}|P_{p,B}(a)|^2\right)
   \ll n^{-u}\langle|g|^2\rangle .
$$
En efecto $t_p$ uniforme recorre exactamente los restos y la separación de frecuencias de (13) vale para cualquier entrada de norma dos finita, también compleja.

Para $p\ne p'$ la independencia da $\mathbb E\operatorname{tr}(G_pG_{p'})=\operatorname{tr}((\mathbb E G_p)(\mathbb E G_{p'}))$. La suma se acota por $\operatorname{tr}(\Sigma^2)\le\|\Sigma\|_{\rm op}\operatorname{tr}\Sigma$. Para $p=p'$ basta $(\operatorname{tr}G_p)^2$. El total, incluido el paso al traslado común, es
$$
            \ll\Lambda n^v(n^{-u}\rho_d+\rho_d^2)=o(1).
$$
Aquí $v<2u$, y para dos etiquetas $n^{5v}/N^2=o(1)$. Esta prueba admite indicadores de columna recortados arbitrariamente antes de $t$ y permite un peso en cada sitio. La de (17) trata las clases enteras sin disjunción en las columnas y admite también las otras dos posiciones de la tabla.

**Aplicación a patrones de actividad.** En las $k$ copias de §3, distingo la actividad simple
$$
 I_j(y)=1_{\{D_j(y)=1\}},\qquad
 U_{p,j}(y)=I_j(y)X_{p,j}(y),\qquad
 B_j(y)=\sum_{p\in A_j}U_{p,j}(y),\qquad
 \lambda_j=\frac1{s_n}\sum_{p\in A_j}1/p ,
$$
con $A_j\subseteq A'$ arbitrarios y elegibles después del sorteo. En la franja siempre $s_n>0$ para $n$ grande. Tanto $I_j$ como $B_j$ son bits y $B_j\le I_j$. Escribo $\mu_x$ para la medida en $y$ con pesos $W(x-y)$ y $P(y)=\{j:I_j(y)=1\}$. Tomo $r_0=2$ en la primera línea de (21b) y $r_0=3$ en la segunda. Para cada patrón $P_0\subseteq\{1,\ldots,k\}$ y $R\subseteq P_0$ con $|R|\le r_0$ se obtiene
$$
 \int 1_{\{P=P_0\}}\prod_{j\in R}B_j\,d\mu_x
 =s^{|P_0|}(1-s)^{k-|P_0|}\prod_{j\in R}\lambda_j
      +O(\epsilon_x),\qquad \mathbb E E_I\epsilon_x=o(1).               \tag{21d}
$$
El error puede tomarse simultáneo en todas las selecciones, patrones y $R$. Es decir, para cada patrón se conocen los momentos hasta el orden $r_0$ de los bits seleccionados, como para ensayos independientes.

Para probarlo, si $R$ no es vacío, multiplico los $B_j$ de $R$ por el indicador $F$ del patrón pedido **fuera** de $R$. Ya se exige actividad en $R$ al multiplicar por los $B_j$. Elijo $i\in R$ y condiciono en todos los desplazamientos salvo $t_i$. Al sustituir $B_i$ por $\sum_{p\in A_i}X_{p,i}$ el error en módulo se domina por el promedio de $D_i1_{\{D_i\ge2\}}$, de media integrada esperada $o(1)$ como en §3.1. No se toca el resto del producto, acotado por uno.

Aplico (21c) a la primera lista $i$ y las columnas formadas por el producto de los $U_{q,j}$ correspondientes a $j\in R\setminus\{i\}$. Para cero etiquetas adicionales se usa la columna constante uno. Se consideran desde el principio todas las columnas posibles con primos distintos. Son disjuntas, y las selecciones y el recorte a $A'$ se realizan **solo en los coeficientes**. En la suma no centrada las repeticiones de un primo entre dos listas dan cero, por las clases distintas en $A'$. Al reponer las repeticiones en el término de $1/p$ entre $i$ y una columna, se pierde a lo sumo $2n^{-u}$, pues en cada sitio hay a lo sumo una columna activa y en ella como máximo dos primos. Entre las dos etiquetas de la columna la repetición sigue dando cero. Por tanto podemos sustituir el factor $B_i$ por $s_n\lambda_i$ con el error de (21d). Se usa (7) para escribir $\mu_x$ como media de ventanas completas de longitud $N$ en la recta, y la cota de cuarta media implica la de primera media. El supremo de (21c) permite que los coeficientes dependan también del centro.

Se repite para cada factor seleccionado. Queda promediar el patrón en las demás copias. Para retirar un factor $I_j$ de un producto se puede usar la misma prueba con la lista entera de primos, sin ningún recorte a $A'$ y con $d=0$. Los demás bits de actividad son el peso fijo al condicionar en sus traslaciones. Así $I_j$ se reemplaza por $s_n$, y $1-I_j$ por $1-s_n$. Esto da también el patrón sin factores seleccionados. Todos los errores se suman un número acotado de veces porque $k$ es fijo. Se reemplaza $s_n$ por $s$ al final. Queda probado (21d).

### 7.5. De unos pocos momentos de los selectores al óptimo de prioridad

Pongo $h_i=\lambda_i(1-\lambda_i)$, $z=\sum_i\lambda_i=m_0+b$, $m_0=\lfloor z\rfloor$, $0\le b<1$, y
$$
          \delta=\tfrac12\left(\sum_i h_i-b(1-b)\right).
$$
Afirmo que, bajo (21b),
$$
 \int\prod_{i=1}^k(1-B_i)\,d\mu_x
                  \ge (1-s)^{m_0}(1-sb)-O_k(\epsilon_x).               \tag{21e}
$$

**Coste de las masas fraccionarias.** Dadas dos fracciones interiores $a,c$, las sustituyo por $0,a+c$ si $a+c\le1$ y por $1,a+c-1$ en caso contrario. Con $d=\min(ac,(1-a)(1-c))$, la suma de los $h_i$ disminuye en $2d$ y el producto $\prod(1-s\lambda_i)$ disminuye en al menos $s^2(1-s)^{k-2}d$. Itero hasta dejar a lo sumo una fracción interior. La suma de los $d$ es $\delta\ge0$, por lo que
$$
       \prod_i(1-s\lambda_i)\ge(1-s)^{m_0}(1-sb)+s^2(1-s)^{k-2}\delta.
$$
Además
$$
     \sum_{i<j} h_i h_j\le c_k\delta,\qquad
     \sum_{i<j<l}h_i h_j h_l\le \frac{k-2}{12}c_k\delta .                \tag{21f}
$$
Para la primera cota, en cada sustitución la disminución de la suma de parejas es
$a(1-a)c(1-c)+2d\sum_{\rm otros}h_i\le d(1+(k-2)/2)$, pues $a(1-a)c(1-c)\le d$ y $h_i\le1/4$. Esto da la constante $k/2$. Para $k\ge7$ escribo $A_0=\sum_i h_i$. Si $A_0<k/(4(k-1))$, la misma disminución es $\le d(1+2A_0)\le dk/4$. Si $k/(4(k-1))\le A_0\le k/4$, Cauchy da
$$
 \sum_{i<j}h_i h_j\le\frac{k-1}{2k}A_0^2\le\frac{k}{8}(A_0-1/4)\le\frac{k}{4}\delta .
$$
La desigualdad central equivale a estar entre las dos raíces indicadas. Para las ternas sumo sobre el tercer índice, usando $h_l\le1/4$ y dividiendo por tres.

**Coste de la falta de independencia.** Trabajo primero en cada patrón $P_0$. Solo cuentan sus índices activos. Sea $r=r_0$ y elijo un orden cualquiera de los $k$ índices. Dentro de $P_0$ expando
$$
          \prod_{i\in P_0} (1-B_i),\qquad 1-B_i=(1-\lambda_i)+(\lambda_i-B_i),
$$
siguiendo el orden y **parando** un término cuando se haya tomado la diferencia en $r$ factores. El término constante integrado vale $\pi(P_0)\prod_{i\in P_0}(1-\lambda_i)$ salvo $O_k(\epsilon_x)$, donde $\pi(P_0)=s^{|P_0|}(1-s)^{k-|P_0|}$. Los términos con entre una y $r-1$ diferencias promedian cero salvo el mismo error por (21d). En un término parado con diferencias en $R$ de tamaño $r$, los demás factores anteriores al último de $R$ son constantes de $[0,1]$. Los posteriores forman el producto de los $1-B_i$, también en $[0,1]$. Si no queda ningún activo posterior, el término promedia cero salvo error. Si queda alguno, el valor absoluto de la integral se acota por
$$
           2^{r-1}\pi(P_0)\prod_{i\in R}h_i + O_k(\epsilon_x).
$$
En efecto $Z=\prod_{i\in R}(\lambda_i-B_i)$ tiene integral en el patrón $O_k(\epsilon_x)$, y la de $|Z|$ vale $\pi(P_0)\prod_{i\in R}2h_i+O_k(\epsilon_x)$. Ambas funciones de los bits se escriben como polinomios multilineales con coeficientes acotados, pues $|\lambda_i-B_i|=\lambda_i+(1-2\lambda_i)B_i$. Para el producto con un factor arbitrario de $[0,1]$ basta tomar el mayor de las integrales de las partes positiva y negativa de $Z$.

Sumando sobre patrones, el término constante da $\prod_i(1-s\lambda_i)$. Para cada $R$ de tamaño $r$, si $L_R$ cuenta los índices posteriores al último de $R$, la probabilidad según $\pi$ de que estén activos todos los de $R$ y alguno posterior es $s^r(1-(1-s)^{L_R})\le s^{r+1}L_R$. Promedio la cota sobre órdenes uniformes. Cada índice ajeno a $R$ queda después de todos ellos con probabilidad $1/(r+1)$. Así la pérdida respecto del producto independiente es a lo sumo
$$
          2^{r-1}s^{r+1}\frac{k-r}{r+1}
                   \sum_{|R|=r}\prod_{i\in R}h_i +O_k(\epsilon_x).
$$
Por (21f) y la línea correspondiente de (21b), el término principal no supera $s^2(1-s)^{k-2}\delta$. Esto prueba (21e).

Para terminar, las copias con actividad múltiple omitidas en (21e) pueden añadir a la unión a lo sumo $\sum_i D_i1_{\{D_i\ge2\}}$ en cada sitio. Su coste con $\mu_x$ es de media integrada esperada $o(1)$. Por tanto la suma parcial de los $a_{p,j}(x)/p$ de §3.1, para los primos escogidos con masa total $s_n z$, no supera $1-(1-s)^{m_0}(1-sb)$ salvo un error uniforme en la elección, de media integrada esperada $o(1)$. Cambiar $s$ por $s_n$ en esta última expresión cuesta $o(1)$ uniformemente. Como función de $s_n z$ la cota tiene las pendientes sucesivas $(1-s_n)^j$ para $0\le j<k$, en intervalos de longitud $s_n$. Para cada umbral $\lambda$ del argumento de §3.1, el máximo tras restar $\lambda s_n z$ es $s_n\sum_{j=0}^{k-1}((1-s_n)^j-\lambda)_+$. La integración contra $12\lambda^2$ da $s_n\sum_{j=0}^{k-1}(1-s_n)^{4j}$. Los productos entre copias y las diagonales se tratan como en §3.1 con un número fijo de parejas. Esto da la cota superior de (21a). La inferior procede del sorteo de §3.

**Falsación del paso a todo $k$ usando solo (21d).** En el modelo de bits elijo $P_0$ con la ley $\pi$ y pongo $\lambda_i=1/2$. Fuera de $P_0$ los bits son cero. Si hay menos de cuatro activos sorteo los activos como bits independientes equiprobables. En otro caso sorteo los cuatro primeros uniformemente entre las ocho cadenas de paridad impar y los demás de forma independiente, también equiprobables. Cualesquiera tres de los cuatro primeros son independientes, pues cada terna de valores admite una única prolongación de paridad impar. Así (21d) vale exactamente hasta orden tres para estos selectores y cualquier patrón. Pero la probabilidad de que todos los bits sean cero vale
$$
             \sum_{j=0}^{3}\binom kj(s/2)^j(1-s)^{k-j}.
$$
En la franja numérica y para $k=150$ es estrictamente menor que $(1-s)^{75}$, en contra de (21e). Este modelo refuta la implicación abstracta con solo los momentos indicados para la elección dada. No realiza las clases primas ni refuta (21a) para $k=150$.

## 8. El siguiente paso hacia el margen

El primer fallo del uso de (17) para forzar una pérdida es la elección excepcional $t=0$. En la franja de §1 el siguiente ensayo sería acotar las ternas **tras retirar los sitios de grado muy alto** en esa elección excepcional. Precisamente, con $T=n^{v/2}$, preguntar si existe $K<\infty$ tal que, para todas las listas de una sola clase por primo y $n$ grande,
$$
          E_{I\cap\{D\le T\}} D(D-1)(D-2)\le K .                         \tag{22}
$$
El centro común de §5.1 no lo impide. Sin el corte sí lo impediría, pues su contribución sola es $\gg n^{3u-1}$.

Para comprobar el coste del corte reconstruyo la cuenta de [B-259, §6, punto 2](../espectro_farey/informe.md) con este $T$. Sean $m=|A|=O(n^v/\log n)$, $h$ el número de sitios de grado $>T$ y $L$ la suma de sus grados. Dos sitios distintos de $I$ comparten a lo sumo dos primos, por $3u>1$. Contando las parejas ordenadas de sitios distintos por primo y usando Cauchy, para $m>0$ se obtiene
$$
       L^2/m-L\le 2h(h-1)\le 2L^2/T^2.
$$
Como $m/T^2=o(1)$ se deduce $L\le2m$ para $n$ grande. El segundo momento retirado es a lo sumo $2m^2/n=o(1)$. Así (6) y Cauchy darían bajo (22)
$$
 \big(s^2+o(1)\big)^2
 =\left(E_{I\cap\{D\le T\}} D(D-1)\right)^2
 \le w E_{I\cap\{D\le T\}} D^2(D-1)
 \le w\left(K+2s^2+o(1)\right).
$$
Esto impondría $w_*\ge s^4/(K+2s^2)>0$ y daría la mejora de §1. Es una condición suficiente más fuerte que controlar el segundo momento en conjuntos pequeños. No se ha deducido (22) de la estimación trasladada. En particular, en (19a) el coeficiente $d_p$ puede depender de los traslados, pero no de la posición del cruce. Una prueba por esa vía tendría que justificar el recorte de sitios y el paso del promedio al traslado excepcional. Quedan abiertas (22), (49) y la mejora de $1/e$.

## 9. Fuentes, controles y relevo

Trabajé en la copia y la reserva del encabezado, sin remoto de Git. Cotejé con `git show` la referencia local `main` en `5e0efc2685b4be1d86b47e75ee6907b2b36bc8f1`, versiones 98/13/188. Coinciden la ficha, la reserva, las cinco fuentes y los tres verificadores indicados. La lectura del diario y de los informes largos fue parcial, centrada en los pasos relacionados con la tarjeta. De B-272 interesaban en particular §§1–4 y 14.1. Las comparaciones con B-270 y B-273 conciernen al núcleo y a la construcción por frecuencias. Para (22) se reconstruye el recuento de B-259 §6. El orquestador indicó el antecedente de la traza en B-275 §§2–3 para el ensayo con tres copias. Sus dos archivos se consultaron en `main` y coinciden con la revisión de §7. No uso como premisa ningún resultado sin revisar de B-272 o B-275. El único insumo aritmético profundo adicional está identificado en §6 y pendiente de cotejo externo.

En el cotejo final consulté parcialmente los dictámenes ya incorporados a esa referencia. El anexo A de `research/reviews/lectura_signos/informe.md`, SHA-256 `58fd197b551095cb2b028ce05c966c1088bb96cfe81a0f9b390638301150e624`, obtiene en paralelo la equivalencia de la brecha con una sola clase y la pérdida positiva de (1), con un error explícito para $h$ fijo. No cuento esa equivalencia como avance exclusivo. En `research/reviews/lectura_ondas/informe.md`, SHA-256 `b43ea5d5955678ccf9fd5092a3d66d084ab62f835bfad8df039ca8615d49382e`, comprobé el alcance del dictamen de B-275.

Huellas SHA-256 de las fuentes y verificadores. Salvo la primera, las rutas son relativas a `research/packets/`.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2  signos_primos/informe.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  multiplicador_primos/alcance.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  energia_breve/informe.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  espectro_farey/alcance.md
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  multiplicador_primos/informe.md
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2  espectro_farey/informe.md
cca08c0fc65dd11fc288619f20ce4701558764f8eae26e974c5322ed51259553  ondas_exactas/informe.md
c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe  signos_primos/verificar.py
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  multiplicador_primos/verificar.py
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  espectro_farey/verificar.py
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  ondas_exactas/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  cuadrado_uniforme/verificar.py
```

**Control exacto.** [El programa](verificar.py) usa enteros y fracciones racionales. Se ejecutó en Python 3.12.14 con máximo de 8 segundos y 2 000 000 000 bytes de espacio de direcciones por proceso. Desde la carpeta del paquete se reproduce con

```sh
python3 -B verificar.py
python3 -B -O verificar.py
python3 -B verificar.py --self-test
python3 -B -O verificar.py --self-test
```

Las dos ejecuciones positivas devolvieron código 0 y la primera línea siguiente. Las dos negativas devolvieron código 10 y la segunda. En ambos casos las salidas fueron idénticas con y sin optimización, sin mensajes por el canal de errores. Las cuatro duraron individualmente menos de un segundo en la última comprobación.

```text
CONTROL_OK copias (1575, 960) ventanas (1764, 588) recorte (20677, 81, 163, 166, 488785) máscaras (4096, 51, 2656, 0) progresión (144, 1, 24, 10770, 49, 59) márgenes (136606, 795401, 541267) traza (64, 124, 82944, [2880, 2880, 9096, 2952, 32], [3744, 1440, 3056, 8144, 880], 1960) selectores (2982, 8, 16380) peso (162, [3, 2, 1, 1])
VIOLATION: doble cobro de la misma clase t 0 x 0 total 142086400 copias 284172800
```

* Con dos traslaciones se cotejan 1575 posiciones y 960 selecciones de subfamilias. El mutante permite que las dos copias usen **la misma clase** y trata de cobrar dos veces la misma contribución. La desigualdad falla en $x=t=0$ con los primos $3,5,7$. No basta decir que cada copia era disjunta.
* En las ventanas se comparan las sumas directa y rectangular y la convexidad de §4.2. El recorte de (9a) se comprueba sobre un período de $23,29,31$, con el triángulo de esa misma longitud. En la prueba de máscaras se enumeran el redondeo ponderado y las prioridades de primos, con 51 elecciones no vacías de masa $\le1$.
* Para (15) se usan $q=359,d=30,k=6$ y la malla entera de 10 770 puntos. Los 49 puntos de la zona interior certificada cumplen las seis condiciones de clase. El total que las cumple es 59. El programa comprueba también (14), los dos niveles de (16) y los márgenes de §1. Para estos últimos usa $2/369<s<(2/369)/(1-1/369^2)$ por la serie de $\log((1+z)/(1-z))$.
* En la traza hay 64 comparaciones de promedios completos, 124 estimaciones para intervalos incompletos y 82 944 cuádruplas de frecuencias con sus etiquetas, en cada una de las dos disposiciones de la matriz. Se comprueba la equivalencia entre la frecuencia entera y las divisibilidades con las dos filas iguales o distintas, incluidas las anulaciones enteras. Hay 1960 pruebas de la cota por prioridades con dos y tres copias.
* Para §§7.4–7.5 se comprueban 162 identidades de la matriz de Gram con un peso de signo variable y 2982 ensayos de masas en cuartos para (21f), incluidos los extremos 0 y 1. Se comprueba (21b) para $3\le k\le31$ o $3\le k\le100$ según el caso. Las ocho cadenas impares dan las ocho proyecciones en cualquier terna de sus cuatro coordenadas. Para $k=150$ la separación certificada en el ejemplo final de §7.5 supera $1/10000$.

Repetí los cuatro modos para `signos_primos`, `multiplicador_primos` y `espectro_farey`. También para `ondas_exactas`, leyendo el programa de `git show main:research/packets/ondas_exactas/verificar.py` por la entrada estándar de Python. Los cuatro dieron `CONTROL_OK` y código 0 en positivo y `VIOLATION:` y código 10 en negativo, sin cambios con `-O`. En la raíz de la copia ejecuté además

```sh
python3 tools/verification/packet_gate.py check --packet-dir research/packets/cuadrado_uniforme --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
git diff --no-index --check /dev/null research/packets/cuadrado_uniforme/informe.md
git diff --no-index --check /dev/null research/packets/cuadrado_uniforme/verificar.py
```

La puerta revisó el verificador con cero errores y cero avisos, sin recibo ni manifiesto de constantes. El control local dio `Control local OK` sobre 2552 archivos. Las comprobaciones de espacios terminaron sin diagnóstico, con código 1 por diferencia de contenido en los dos cotejos contra `/dev/null`.

**Alcance del relevo.** Los controles finitos no demuestran las afirmaciones asintóticas. No hay formalización en Lean ni revisión matemática independiente de esta prueba escrita. En una revisión conviene comprobar en especial (9a), la retirada de repeticiones en (2a), el orden de los límites en (3), la entrada externa separable de (16), el agrupamiento positivo antes de abrir la traza de (17) y el paso de (21c) a (21e) para selecciones posteriores al sorteo. El primer paso pendiente para mejorar el exponente es el ensayo (22) de §8.
