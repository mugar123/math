# B-278 · Revisión de ambos contrastes de muestreo

Codex, `lectura_denominadores`, lote 145, 27 de diciembre de 2026 UTC. Base de reserva `82ab22bf1a261b7344055173e77035e2e7d82d4e`. Copia `cb4b2541e3895b175c7da7ce35a044f4deb80366`, versiones 97/13/188.

**Dictamen favorable como prueba escrita.** Revisé íntegros el [informe de todos_denominadores](../../packets/todos_denominadores/informe.md) y su [programa](../../packets/todos_denominadores/verificar.py), con estas huellas SHA-256 en ese orden.

~~~text
95c556cc05fcf897d31a5d1d46cfa362ea44e81b9193288f8f12bae61ed3192b
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9
~~~

Se sostienen (1)–(29), con los dominios de cada sección, y por separado el ejemplo (30)–(33) **en los grupos cíclicos**. Los anexos A, B y C de esta lectura son consecuencias adicionales pendientes de otra revisión. Ninguno interviene en el dictamen.

**Pregunta y falsación.** Intenté conservar una media en los primos y apagarla en productos de muchos factores auxiliares. El primer ensayo fue fijar el factor común igual al retardo positivo de una traslación y elegir auxiliares que no lo dividan. Da un coeficiente extremo de tamaño uno y todos los interiores nulos, de modo que no bastaría prolongar desde el extremo. Examiné después las pérdidas posibles al hacer variable ese factor, las colisiones en la criba, la distribución tras fijar una esquina y una confusión entre norma fuerte e integrabilidad uniforme. El criterio de cierre fue aislar el primer paso inválido o reconstruir las dos contradicciones, incluida la dependencia de todas las constantes relevantes.

## 1. Qué excluye el teorema

Sean $C>0$, $2<r<\infty$ y $1/3<u<v<1/2$ fijos. En cada entero $n$ se admite cualquier $K$ complejo en $\mathbb Z$ soportado en $[-Cn,Cn]$ con $\|T_K\|_{r\to r}\le1$, donde $T_K f(x)=\sum_hK(h)f(x-h)$. El radio se mide desde el origen. Con $e(t)=\exp(2\pi i t)$, $m(\xi)=\sum_hK(h)e(-h\xi)$ y $B_q(g)=q^{-1}\sum_{a\bmod q}g(a/q)-\int_{\mathbb T}g$, resulta
$$
 \sup_K\sum_{n^u<p\le n^v}\frac{|B_p(m)|+|B_p(|m|^2)|}{p}\longrightarrow0
 \qquad(p\text{ primo}).
$$
La prueba resiste una elección del núcleo que dependa de las clases y una cota fija distinta de uno, por homogeneidad. En particular elimina el intervalo $2<r<1/u$ que dejaba [B-270, (12)–(13)](../../packets/multiplicador_primos/informe.md), para todo el soporte solicitado allí y aun de radio lineal. Si $\int|m|^2=o(1)$, la suma en B-270 (3) se acota superiormente por el segundo contraste más $(\sum 1/p)\int|m|^2=o(1)$. Esta deducción usa el peso $1/p^2$ por numerador y la positividad de la energía.

**Efecto sobre el #688.** En B-270 el exceso normalizado $w$ de dos franjas disjuntas sobre $1/e$ se cuenta en $[1,n]$ con una clase por primo. Sus (1)–(2) harían necesario $w\ge c_0>0$ si alguno de los contrastes se mantuviera positivo para cada tamaño grande con radio $o(n)$ y norma acotada. Al agregar clases el exceso no decrece. Para $\exp(-1-c_0)<c<1/e$ la capacidad de los primos en $(n^c,n]$ sería $(-\log c+o(1))n$, contando multiplicidad, con error de redondeo $\le\pi(n)$. Restar el exceso impediría cubrir. Aquí se descarta la hipótesis de contraste en esa implicación, incluso en una subsucesión. No se obtiene ni se contradice por ello una pérdida lineal, ni se construyen clases. Siguen abiertas ambas preguntas y se conserva la cota $1/e$.

## 2. Reconstrucción de (2)–(9)

**Cuerpo, periodo y adjunto.** El promedio aditivo de $m$ recoge los retardos divisibles por $q$ y $\int m=K(0)$. Luego $B_q$ omite el retardo cero y se anula para $q>Cn$. Probar la onda de frecuencia $\xi$ en $L>2\lfloor Cn\rfloor$ enteros da $(L-2\lfloor Cn\rfloor)|m(\xi)|^r\le L$. El centrado $(m-K(0))/2$ conserva la contracción e introduce solo el factor $1/2$ en las diferencias. En lo sucesivo uso esta versión, con $\int m=0$ y $|B_q|\le1$.

La periodización $k_Q(a)=\sum_{h\equiv a\bmod Q}K(h)$ actúa por suma en cada grupo. Si se repiten $L$ periodos de la entrada, quedan al menos $L-2\lceil Cn/Q\rceil$ periodos completos de salida interiores. Pasar $L\to\infty$ con $n,Q$ fijos da norma a lo sumo uno tanto en conteo como en probabilidad. El operador antilineal $\mathcal J f(x)=\overline{f(-x)}$ es isométrico y $\mathcal J T_K\mathcal J=T_{\widetilde K}$, $\widetilde K(h)=\overline{K(-h)}$, en la recta y en cada periodo. Así el adjunto conserva la norma **en el mismo exponente**. La composición en la recta, aplicada al núcleo original antes de centrar, tiene símbolo $|m|^2$ y radio $\le2Cn$. Esto reduce el segundo contraste al primero. La prueba usa la bola compleja. Incluso una cota en entradas reales con salida compleja se extendería perdiendo a lo sumo un factor dos al separar las partes de la entrada.

En el cuadrado del grupo, aplicar por fibras el operador en una coordenada y el adjunto en la otra da otra contracción en $r$, con símbolo $m(a/Q)\overline{m(b/Q)}$. Una mera transposición sin conjugar dejaría el factor $m(-b/Q)$, que en general es distinto. El mutante del §8 aísla ese cambio.

**Producto de las parejas de Hölder.** Para $Q=R\prod_{i=1}^k p_i$, supongo primos distintos, ajenos a $R$. Uso caracteres sobre los factores del resto chino. Las frecuencias se suman como fracciones de denominadores $R,p_1,\ldots,p_k$, permitiendo las permutaciones de numeradores por unidades del cambio de coordenadas. El promedio de los conjugados por $\prod_i\mathrm{GL}_2(\mathbb F_{p_i})$ conserva la contracción. En el dual actúan las inversas transpuestas, que también recorren el grupo. El promedio es constante en cada patrón $F$ de pares no nulos, para cada par de frecuencias de la base $R$.

Con probabilidad uniforme, $h^\#=|h|^{r-2}h$ es la pareja unitaria de $h$ de norma $r$ uno. El producto de estas parejas es la pareja del producto. En la base, $R^{2/r}1_{\{0\}}$ y su pareja aportan conjuntamente $R^{-2}$ a cada frecuencia por Parseval. En cada factor primo el peso del par cero es $(\mathbb E h)\overline{\mathbb E h^\#}$. Los demás pesos suman el complemento $z_i$, aunque cada uno pueda ser complejo. Con proporción $\alpha$ del primer valor $1$ y $1-\alpha$ del valor $te^{i\theta}$, antes de normalizar, resulta
$$
 1-z_i=
 \frac{(\alpha+(1-\alpha)te^{i\theta})
       (\alpha+(1-\alpha)t^{r-1}e^{-i\theta})}
      {\alpha+(1-\alpha)t^r}.
$$
Aquí $\alpha=1/2+O(p_i^{-2})\ge1/2$. Se obtiene (7), incluido el signo negativo de la parte imaginaria de $z$, con error uniforme $O_r(p_i^{-2})$.

Al promediar también la base, si se admitieran todos los pares en los factores de $F$, cada coordenada sería uniforme de denominador $q_F=R\prod_{i\in F}p_i$, independientemente de la otra. El valor medio sería $|B_{q_F}|^2$. La órbita usada excluye el par cero en cada factor activo. Condicionar una variable de módulo $\le1$ a un suceso de probabilidad $1-\epsilon$ desplaza su media en módulo a lo sumo $2\epsilon$. Sirve $\epsilon\le\sum_{i\in F}p_i^{-2}$. La condición admite pares con exactamente una coordenada nula. Sumando el producto interno sobre los patrones y sustituyendo los pesos por (7) obtengo (8) con error $O_{k,r}(\sum_i p_i^{-2})$. No se necesita que este error sea uniforme en $k$.

**Reposición y límites.** Si $N_j(q)$ es el número de listas ordenadas de $j$ primos distintos de $\mathcal L$ cuyo producto divide a $q$, se escribe $V_j(q)=H^{-j}N_j(q)$, con $V_0=1$. En la notación de (3) y (5),
$$
 a_{n,k,j}=\frac1{\log n}\sum_{R=1}^n\frac1R
    \sum_{(p_1,\ldots,p_j)}\frac{|B_{R p_1\cdots p_j}(m)|^2}{H^j p_1\cdots p_j},
 \qquad
 P_{n,k}(z)=\sum_{j=0}^k\binom{k}{j}z^j(1-z)^{k-j}a_{n,k,j},
$$
donde el sumatorio interior recorre todas las listas ordenadas de primos distintos de la franja. El factor común $R$ es un entero positivo y puede compartir factores con la lista.

Para $\mathcal L=(n^{4/k},n^{8/k}]\cap\mathbb P$, $H=\sum_{\mathcal L}1/p=\log 2+o_k(1)$. En $k$ extracciones independientes con probabilidad $1/(Hp)$, la probabilidad de repetición o de tocar un divisor de $R\le n$ es $\le(\binom k2+k\lfloor k/4\rfloor)n^{-4/k}/H$. En la parte buena se aplica (8). En el término de $F$ se pueden reponer todas las elecciones excluidas salvo las repeticiones entre las propias posiciones de $F$. El coste es $o_k(1)$ aun sumando los $2^k$ términos, pues $|z|,|1-z|$ están acotados. Esto repone también los casos $p_i\mid R$. La media con pesos $1/(R\log n)$ tiene masa $1+O(1/\log n)$. La agrupación por $|F|$ da exactamente (3) y (9) con ese error. En (4) cada lista ordenada de primos distintos con producto $d\mid q\le n$ tiene $R=q/d$ admisible, aunque $(R,d)>1$. El resto de (3) es no negativo.

Para $j\ge k/2$, el denominador de cada término supera $n^2$ y (3) es eventualmente cero. Los demás coeficientes están entre cero y $1+O(1/\log n)$. Para cada $x$ fijo interior y cada $k$ fijo se extrae una subsucesión en $n$ que alcanza el límite superior en $x$ y da límite a todos los coeficientes. No hace falta que coincidan las subsucesiones para distintos $k$. El abierto $\Omega$ de (7) contiene $(0,1)$, pues $D(t)>0$ en $0<t<1$ y $A(t)\to1/2$ al acercarse a uno. La unión de interiores es conexa por el centro común. Cada punto distinto del centro se realiza sobre alguna frontera disminuyendo $t$ hasta salir del interior, por continuidad, y el centro corresponde a $t=0$. Así el polinomio límite $P_k$ está acotado por uno en el mismo abierto para todos los $k$.

Para $1/2<y<1$, $0\le P_k(y)\le\Pr(\operatorname{Bin}(k,y)<k/2)\to0$ por la varianza. Montel e identidad dan que todo límite local uniforme de una subsucesión es cero, y la compacidad normal fuerza $P_k(x)\to0$. Esto prueba (5). Una cota inferior $c_0>0$ en $0\le j\le\lambda k$ independiente de $k$ lo contradice al tomar $0<x<\min(1,\lambda)$. **El paso a $k$ creciente es posterior al límite en $n$**. Tomar $r=2$ anularía el semieje imaginario.

## 3. Lo que enseña el perfil (10)

Con todos los centros reducidos hasta $n^d$, $0<d<1/2$, $N_*\le N_{q,a}\le Cn$ enteros y $N_*/n^{2d}\to\infty$, la separación circular es $\ge n^{-2d}$. Aparte del primero, las distancias ordenadas son $\ge i n^{-2d}/2$. La serie geométrica da la cola $O(n^{4d}/N_*^2)$ para pesos uniformemente acotados. Como $\int F_N=1/N$, se obtienen máximo acotado e integral del módulo $O(n^{2d}/N_*)=o(1)$, también si los anchos varían. Al ser común $N$, contar pares de diferencia $h$ da el factor triangular y sumar sobre las unidades da $c_q(h)$ con el signo de (10).

Con $R=1$ y primos distintos de $(n^{4/k},2n^{4/k}]$, para $0<4j/k<d$ la proporción de numeradores no coprimos es $\le\sum_{i\in F}1/p_i=o_k(1)$. El coeficiente promedio converge a $|w(4j/k)|^2/M^2$ tras centrar y dividir por una constante de norma $M$ en una hipotética subsucesión acotada. Los coeficientes fuera de ese tramo están acotados, y los de $j\ge k/2$ se anulan. Para $0<x<d/4$ la concentración binomial da límite $|w(4x)|^2/M^2$, contradictorio con §2 al elegir un punto no nulo por continuidad. El argumento incluye $d\le1/3$.

El recorte por factor primo grande sí desactiva este test de $R=1$ para $k$ grande. Todos los divisores de esos productos quedan entonces ausentes. Para la traslación de retardo $q_0\ne0$, $R=|q_0|$ y auxiliares ajenos al retardo, el polinomio de las medias completas es $(1-z)^k$. Al mismo tiempo la familia de enteros con al menos $j$ factores distintos de $\mathcal L$ tiene densidad $\le H^j/j!$ hasta $n$, por las $j!$ ordenaciones y la cuenta de múltiplos. Si $8j/k<1$, la media de $V_j$ sobre todos los enteros hasta $n$ es $1+o_k(1)$, pues la suma de redondeos cuesta $O_k(n^{8j/k-1})$. Así una cota por número ordinario de excepciones no da automáticamente una cota uniforme de su masa bajo $V_j$.

## 4. Bloques y numeradores en (11)–(15)

Si falla el primer contraste para una subsucesión ya centrada, Mertens y $|B_p|\le1$ dan una masa recíproca fija con $|B_p|$ sobre un umbral positivo. Una de las cuatro rotaciones por potencias de $i$ deja proyección real $\ge b>0$ en una parte de masa fija. Puede elegirse por $n$. De los $O(\log n)$ bloques diádicos disjuntos $[P,2P)$ con $n^u/2\le P\le n^v$, los de menos de $\kappa P/\log P$ elegidos suman masa $O_{u,v}(\kappa)$. Por Chebyshev cada bloque aporta $O(1/\log n)$. Al fijar $\kappa$ pequeño quedan $\ge c_*\log n$ bloques buenos con $c_*>0$.

Conservo las definiciones del autor
$$
 \delta_r=1/2-1/r,\quad
 \beta=\min(1/20,(3-1/u)/4),\quad
 \zeta=\beta/5,\quad \gamma=\zeta\delta_r/10,\quad T=\lfloor P^\beta\rfloor.
$$
En particular $3-\beta-2\gamma>1/u$, $0<\gamma<1/2$ y $\beta<1-\gamma$. Fijo $l\ge6$ según $b,r$ por la desigualdad para $\rho$ de §6, y tomo $s=2^l$, $m_*=3^l$, $\lambda=\gamma u/(1000m_*)$. Ninguna de estas elecciones requiere $k$.

**Otra prueba de (15).** En conteo, evaluar en el origen la contracción periódica da $\|k_q\|_{r'}\le1$, donde $r'=r/(r-1)$. Al dilatar por todos los $t\le T$, el término $a=0$ da $B_q$ por centrado. Para $a\ne0$ de orden $d=q/(a,q)\le P^\zeta$, la media geométrica a unidad $y$ cuesta $O(d/T)$. Hay $\le d$ elementos de cada orden y $|k_q(a)|\le1$, con coste total $O(P^{-2\zeta})$.

En los órdenes mayores, sea $L$ la matriz normalizada del autor, $c=\max L_{h,a}\ll P^{-\zeta}$ y $D_1=\max_h\sum_aL_{h,a}\le T^{-1}\sum_{t\le T}(t,q)\le\tau(q)$. La primera cota cuenta repeticiones a distancia $d$ en la columna, de suma uno. Para la última se mayoran los máximos comunes divisores por la suma de sus divisores y se cuentan múltiplos. Como $\tau(q)\ll_\epsilon q^\epsilon$ para cada $\epsilon>0$ por la descomposición del autor, $D_1=P^{o(1)}$ como cota superior. En la transpuesta, Cauchy por columna da
$$
 \|L^*v\|_\infty\le c^{1/2}\|v\|_2,\qquad
 \|L^*v\|_2^2\le D_1\|v\|_2^2.
$$
Extraer $r-2$ potencias del máximo y dualizar da $\|L\|_{r'\to2}\le c^{\delta_r}D_1^{1/r}$, justo (15). En particular se conserva la fila $h=0$ a la que pueden llegar columnas de orden grande.

Parseval promediando en los $q$ residuos $y$ da el cuadrado $O(P^{-2\zeta\delta_r+o(1)})$ para esa contribución. Restringir a unidades manteniendo divisor $q$ y añadir los órdenes menores conserva la cota. Hay $\le P^{1-2\zeta\delta_r+2\gamma+o(1)}$ unidades malas. La inversa del cuadrado tiene fibras de tamaño $\le2\tau(q)$, por la cuenta de raíces de uno en potencias primas, incluidas las cuatro posibles en la parte par. Por el teorema de los números primos hay $\gg P^{1-\gamma}/\log P$ candidatos a $\ell$ en (14), distintos módulo $q$ eventualmente, y $O(\log P)$ dividen a $q$. La proporción mala queda acotada por
$$
 P^{-17\gamma+o(1)}+P^{-1+\gamma+o(1)}=o(P^{-\gamma}).
$$
Promediar el número de excepciones en $q$ da **un solo** $\ell$ y $|E_0|\le P^{1-\gamma}$. Se promedian todos los $t$, permitiendo no unidades de $q$. No se importa aquí la propuesta sobre caracteres del anexo B de [lectura_ventanas](../lectura_ventanas/informe.md).

## 5. Uniformidad de la criba en (16)–(24)

Fijo $D$ entero y $w$ real grandes en ese orden, según $l,\gamma,\kappa$. Uso $\eta=\gamma/[100(4D+6)]$, $W=\prod_{p\le w}p$, $z=P^\eta$, $U=\prod_{w<p\le z}(1-1/p)$, $M=\lfloor P/(100l(\log P)^2 W\ell)\rfloor=P^{\gamma+o(1)}$. Las variables antes de aplicar las formas son independientes y uniformes en intervalos enteros de longitud $\ge M$. Hay a lo sumo $3l+1$ variables y $m_*$ formas. La ley modular completa de cada forma y de cada pareja distinta es uniforme para los primos usados. En (16) los conjuntos de índices $\mathcal A$ para $\nu$ y $\mathcal B$ para $V_j$ son disjuntos. Escribo $a_0=|\mathcal A|$.

**Criba local y listas sin repetir.** La probabilidad modular $\alpha_p$ de que se anule alguna forma de $\mathcal A$ está entre $a_0/p-\binom{a_0}2/p^2$ y $a_0/p$. Esto implica (17) por comparación de los factores con $(1-1/p)^{a_0}$ y $\sum_{p>w}p^{-2}=O(1/w)$. Al expandir los $V_j$, si todas las posiciones de las listas reciben primos distintos, el suceso $E$ de las divisibilidades exigidas tiene probabilidad $1/d$, con $d$ el producto de esos primos. Puede haber solapamiento con la criba. En tal primo se condiciona **una** forma de $\mathcal B$ a cero. Cada forma de $\mathcal A$ sigue siendo uniforme por independencia de dos, luego $\alpha'_p\le a_0/p$. La unión de las anulaciones puede cambiar. Solo se alteran $\le j m_*$ factores en primos $>n^{4/k}$, con coste relativo $o_k(1)$ para $k$ fijo. Es (18). La independencia entre primos permanece por condicionarse separadamente en cada uno.

**Bonferroni por bloques.** Los bloques de (19) están disjuntos y la masa recíproca en cada uno es acotada absolutamente por Mertens entre una raíz y su cuadrado, aun en el último bloque recortado. Sea $I_i$ el indicador de supervivencia en el bloque y $h_i=2(D+i)$. Sus truncamientos $U_i^+,U_i^-$ de órdenes $h_i,h_i+1$ cumplen $0\le I_i\le U_i^+$ y $I_i\ge U_i^-$. El producto de los inferiores puede ser positivo con dos negativos. Telescopar la diferencia entre el producto de los superiores y el de $I_i$ sí da (19). En la ley modular condicionada,
$$
 \mathbb E I_i\ge c_l>0,\qquad
 \sum_i\frac{\mathbb E(U_i^+-U_i^-)}{\mathbb E I_i}
 \le c_l^{-1}\sum_{i\ge0}\frac{C_l^{2(D+i)+1}}{(2(D+i)+1)!}
 =O_l(e^{-D}).
$$
La primera cota usa $\alpha'_p\le a_0/p\le1/2$ y la masa recíproca acotada. La segunda es la suma de productos de $h_i+1$ probabilidades distintas, y la cola factorial decrece más deprisa que $e^{-D}$. Por independencia de bloques, para el producto superior el error relativo es a lo sumo la exponencial de la suma anterior menos uno. Para la corrección inferior, la razón respecto de ese producto de esperanzas es a lo sumo la misma suma. Es importante que el error sea relativo antes de dividir por $U^{a_0}$.

**Traslado de los truncamientos y repeticiones.** Aun con factores repetidos entre listas, hay $\le n^{8\lambda m_*}$ elecciones ordenadas y el producto $d$ de sus primos distintos satisface la misma cota, porque $j/k\le\lambda$. Un término de truncamiento usa un producto libre de cuadrados
$$
 \le Z=z^{\sum_{i\ge0}2^{-i}(2D+2i+1)}=P^{\gamma/100}.
$$
En cada producto de (19) el entero identifica el conjunto de primos, y cada primo señala el suceso de que alguna forma se anule. No hay un coste por elegir una de las formas. Hay $O((1+\log\log P)Z)$ términos con multiplicidad. El módulo común con $E$ es un mínimo común múltiplo $\le dZ$, también en los solapamientos. En cada intervalo entero la variación total por redondeo es $\le dZ/M$. Se suman estos errores sobre las variables antes de aplicar las formas. Multiplicar los pasos por $\ell$ no los multiplica por $\ell$. Al sumar sobre las listas y dividir por $H^{j|\mathcal B|}U^{a_0}$, se obtiene
$$
 P^{-\gamma+16\lambda m_*/u+2\gamma/100+o(1)}
 =P^{-(241/250)\gamma+o(1)}
$$
como cota en (20). Se usaron $P\ge n^u/2$, $H^{-j|\mathcal B|}=O_{k,l}(1)$ y $U^{-a_0}=P^{o(1)}$ para parámetros fijos.

Para listas que repiten un primo entre formas basta omitir toda la criba en la mayoración conservando $U^{-a_0}$. Esa omisión admite el mismo traslado de $E$ a la caja. Cada grupo de posiciones iguales de tamaño $\ge2$ toca por lo menos dos formas distintas, pues dentro de cada lista no hay repetición. Su coste modular se acota por $p^{-2}$ aun cuando haya más formas dependientes. Cada posición solitaria cuesta $p^{-1}$. Para cada partición con repetición se pueden sumar estas cotas ahora sin exigir distinción entre grupos. Aparece al menos una vez $\sum_{p>n^{4/k}}p^{-2}\ll n^{-4/k}$ y los grupos unitarios cuestan $H$ cada uno. El número de particiones puede crecer con $k$, pero es fijo al tomar este límite. Tras normalizar, las repeticiones cuestan $o_k(1)$ incluso con la pérdida $U^{-a_0}$. Para las listas sin coincidencias la suma de $1/d$ normalizada vale $1+o_k(1)$, por muestreo independiente. Queda (16) con error absoluto
$$
 \Delta\le C_l(e^{-D}+1/w)+o_{k,D,w,l,\gamma,u}(1).
$$
La constante $C_l$ no depende de $k,j,D,w$. La cuenta modular vale para formas de término constante arbitrario, sin usar una cota puntual de $V_j(0)$. El caso $j=0$ requiere solo los primos de la criba.

**Cubo y duplicación.** En el bloque bueno, retirar los extremos cuesta $O(P/(\log P)^2)=o(P/\log P)$. Una clase reducida $c\bmod W$ retiene al menos $\kappa P/(2\varphi(W)\log P)$ candidatos. Los desplazamientos de cada forma en §7 del autor no superan $lW\ell M\le P/(100(\log P)^2)$. Con las $x$ fijas cada candidato aparece exactamente una vez al recorrer el intervalo de $h$, de longitud $\sim P/W$. Con $U\ll W/(\varphi(W)\eta\log P)$ por Mertens se obtiene $\mathbb E f(L_0)\ge c_2\kappa\eta$ con $c_2$ absoluto. Los primos retenidos superan $z$ y por eso $0\le f\le\nu$. En dos formas ternarias distintas hay un menor $\pm W^2\ell$. Los primos de la criba están entre $w$ y $\ell$, y también los auxiliares cuando $j\ge1$, pues entonces $1/k\le\lambda$ y $8\lambda/u<1-\gamma$. Para $k$ fijo los auxiliares superan eventualmente $w$. Quedan verificadas todas las hipótesis de (16).

En (23) sitúo el centrado en cero. Después de $i$ duplicaciones, las copias de un índice inicial tienen sus unos intactos y cada cero de las primeras $i$ coordenadas convertido independientemente en cero o dos. Esto prueba por inducción que nunca se usa dos veces el mismo índice. Para la siguiente dirección el producto $A$ de los factores con uno en ella es no negativo e independiente de la variable nueva $x^0$ que se duplica. El resto $B$ contiene todos los centrados. Si $A'$ sustituye $f$ por $\nu$ dejando $V_j$ y las $\nu$ anteriores intactos, entonces
$$
 |\mathbb E AB|^2
 \le (\mathbb E A)\mathbb E[A|\mathbb E_{x^0}B|^2]
 \le 2\mathbb E[A'|\mathbb E_{x^0}B|^2].
$$
Se acota la media completa de $A'$ por (16), sin fijar $h$. Abrir el cuadrado crea las copias indicadas. Al final todo $f$ se mayoró porque traía algún uno. Los $s$ centrados distintos están en $\{0,2\}^l$. Al expandirlos en $2^s$ términos las constantes suman cero. La cota es $2^s\Delta$ antes de las raíces, con un factor acumulado de Cauchy $\le2^{s-1}$. Sale (23), incluso con $4\Delta^{1/s}$.

En el cubo completo con $f$, fijar $h$ y las primeras parejas deja un cuadrado de una media en una copia de la última variable. Jensen, inducción en el cubo menor con esa copia común y Jensen en ella y en $h$ dan la minoración por $(\mathbb E f(L_0))^s$. En las esquinas de $A$ primero se mayora por $\nu$ y se quita la mayorante por (23), luego se inserta $V_j$ por (23). La pérdida total es $\le8s\Delta^{1/s}$. Se fija $D$ grande y $w\ge e^D$ grande. El error fijo elevado a $1/s$ decrece exponencialmente en $D$ para $l$ fijo, mientras $(c_2\kappa\eta)^s$ decrece como una potencia. Solo después se exige $n$ suficientemente grande en función de $k$. Se obtiene (22) con $c_3=(c_2\kappa\eta)^s/2$ independiente de $k,j$.

**Fijar una esquina.** Con las $x$ y el valor $q$ de la esquina distinguida fijos, hay a lo sumo un $h$ y su probabilidad es $\le2W/P$. Por no negatividad omito la condición de que el $h$ resuelto pertenezca al intervalo. Puedo intercambiar las variables para poner la esquina en cero. Las formas restantes son
$$
 q+W\ell\sum_{i\in J}(x_i^1-x_i^0),
 \qquad \varnothing\ne J\subseteq\{1,\ldots,l\}.
$$
Dos soportes distintos no vacíos dan vectores no proporcionales sobre cualquier cuerpo, incluido el de característica dos. Así (16) vuelve a valer en las variables restantes, uniformemente en $q$. Tras mayorar $f$ por $\nu$ en esas formas, la media cuesta a lo sumo dos. La esquina fijada aporta $V_j(q)$ o a lo sumo $1/U$, obteniéndose exactamente el factor $4W/P$ de (24). Es una cota conjunta. No se aplica una ley uniforme de la esquina condicionada al éxito del resto.

En el bloque $V_j=O_k(1)$ por el número acotado según $k$ de divisores primos mayores que $n^{4/k}$, y $U^{-1}=O_{D,w,\gamma}(\log P)$. Quitar $E_0$ en todos los vértices cuesta $o_k(1)$ por (24). En (25) cada relación determina a lo sumo un valor de una variable con coeficiente no nulo al fijar las demás. El coste ordinario es $O_l(P^{\gamma/4}/M)$ y multiplicarlo por la cota $U^{-s}O_k(1)$ para $X$ lo deja en $o_k(1)$. Estas dos aplicaciones de cotas dependientes de $k$ están dentro del límite en $n$.

## 6. Del cubo a las ondas y cierre de (1)

Si fallara (12), con $c_1=c_3 b^2/(1024sW)$, la suma de $V_j$ en $E_1=\{|B_q|>b/8\}$ del bloque sería menor que $64c_1 P/b^2$. Quitar este conjunto en $A$ cuesta a lo sumo $256sWc_1/b^2=c_3/4$ en (22). Por §5 queda un cubo con $X>0$, todos los vértices fuera de $E_0$, sin las relaciones prohibidas, con $\Re B_{q_\omega}\ge b$ en $S$ y $|B_{q_\omega}|\le b/8$ en $A$.

Para $q=L_0$, $a=q^{-1}\bmod\ell^2$, $B_\omega=W\sum_i b_i\omega_i$ con $b_i=x_i^1-x_i^0$, se tiene
$$
 (q+\ell B_\omega)(a-\ell a^2 B_\omega)
 \equiv qa+\ell a B_\omega(1-qa)\equiv1\pmod{\ell^2}.
$$
Como $\ell^2 a_\omega=t+h q_\omega$, $h\equiv -ta+\ell t a^2B_\omega\bmod\ell^2$. Esto da (26), aun cuando $(t,q_\omega)>1$. El error en frecuencia es $\ll P^{-3+\beta+2\gamma}=o(1/n)$. Al multiplicar por la potencia $B=\lceil Cn\rceil$ de la variable se obtiene un polinomio de grado $\le2B$. El máximo en el disco y en el polinomio recíproco acota su módulo por $\max(1,|z|^{2B})$. En el círculo de Cauchy de radio $1/(2B)$ alrededor de un punto unitario vale la cota $e$. Tras retirar la potencia, $\|m'\|_\infty\ll_C n$. El error del símbolo tiende por tanto a cero, uniformemente para $t\le T$.

La recurrencia de Rudin y Shapiro cambia el signo en el segundo polinomio cuando el último bit es uno. Por inducción los signos del primero son $(-1)^{\sum_{i<l}\omega_i\omega_{i+1}}$. La suma de cuadrados de módulos del par es $2s$ por el paralelogramo. En unos, $|2|S|-s|\le\sqrt{2s}$ y $|S|\ge s/3$ para $l\ge6$. Promediar la suma firmada sobre $t$ usando (14) da al menos $bs/4-o_l(1)$ para su parte real. Un único $t$ alcanza (28) con $bs/6$. No se elige un $t$ por esquina ni se exige un acierto individual para todas bajo el elegido.

En $\mathbb Z/\ell^2\mathbb Z$ con probabilidad uniforme, sean $\xi=-ta/\ell^2$, $\xi_i=t a^2 W b_i/\ell$, $z_i=e(x\xi_i)$. Para cada vector entero fijo no nulo $d$, se cumple eventualmente
$$
 0<|\textstyle\sum_i d_i b_i|\le \|d\|_1 M<\ell .
$$
La primera desigualdad es (25), y $M=o(\ell)$. Como $t<\ell$ y $a,W$ son unidades módulo $\ell$, la media del carácter $z^d$ es cero. Para todo polinomio trigonométrico fijo se obtiene eventualmente la integral de Haar exacta y por aproximación uniforme la convergencia para toda función continua fija, uniformemente en los cubos admitidos. Basta la convergencia en las $l$ pendientes. La portadora se cancela en el módulo y en los productos internos.

Pongo $f_*=e(x\xi)R_l(z)/\sqrt{2s}$ y $Y=e(x\xi)\prod(1+z_i)/\sqrt s$. Entonces $|f_*|\le1$ y $\|Y\|_{r'}\to\rho^l$ con $\rho=\|(1+e(t))/\sqrt2\|_{L^{r'}(\mathbb T)}<1$ por concavidad estricta de la potencia $r'/2$ sobre el cuadrado de módulo de media uno. Los $s$ caracteres de las esquinas son distintos por la misma prueba con diferencias de índices. Por ortogonalidad y (28) la parte real del producto interno de $T_*f_*$ contra $Y$ es
$$
 \frac{\Re\sum_\omega\sigma_\omega m(\xi+\sum_i\omega_i\xi_i)}{\sqrt2\,s}
 \ \ge\ \frac{b}{6\sqrt2}.
$$
Por contracción periódica y Hölder está acotada superiormente por $\rho^l+o(1)$, imposible con $l$ fijado de manera que $\rho^l<b/(10\sqrt2)$. El grupo periódico evita cualquier coste de borde en este paso incluso con radio lineal.

Queda (12) en **cada** bloque bueno. Al sumar en (4) los bloques son disjuntos, $2P\le n$ eventualmente y $1/q\ge1/(2P)$ en cada uno. Resulta $a_{n,k,j}\ge c_* c_1/2$ para $0\le j\le\lambda k$, para cada $k$ fijo y todo $n$ suficientemente grande en la subsucesión. Tanto $\lambda$ como $c_*c_1/2$ se fijaron antes de $k$. Esta es la contradicción a (5) buscada. Dado que se partió de una subsucesión cualquiera que violase la cota uniforme, esto prueba la uniformidad en los núcleos.

## 7. Alcance de §9 y contraste con el modelo periódico

El máximo y la integral del módulo de §3 dan $\int|m_n|^2\ll n^{2d}/N_*=o(1)$ para cualquier tabla acotada de (10). El error uniforme de los centros es $o(1)$ y la masa de los pesos de muestreo es acotada. Una masa cuadrática en los centros primos de la franja separada de cero fuerza divergencia de las normas en cada $r>2$ fijo, pues toda subsucesión acotada contradiría (1). Vale incluso añadiendo todas las fracciones compuestas. Con anchuras fuera del intervalo especificado se tiene (1) para el símbolo efectivo bajo su hipótesis de norma y soporte, sin deducir automáticamente el valor en el centro a partir del peso. El ejemplo de pesos uno da $\ell^2$ acotado por Parseval y $B_p=1+o(1)$ en la franja interior. Para $\ell^\infty$ se verifica el argumento directo, pues $\|T_K\|_\infty=\|K\|_1$ por elección de fases y tres primos $>n^u$ no pueden dividir un mismo retardo no nulo $\le Cn$ en módulo.

**Medias exactas.** En (30) se supone $1/e<u<v<d<1/2$, con $F:[0,\infty)\to[0,1]$ Lipschitz, igual a uno en $[u,v]$ y nula desde $d$. Se escribe $b_q=F(\log q/\log n)$ y, para cada fracción reducida,
$$
 m^\circ(a/q)=\varphi(q)^{-1}\sum_{h\mid q}\mu(q/h)\,h b_h.
$$
Para el modelo $m^\circ$ uso $\varphi(1)=1$ y cuento también la frecuencia cero. Cada divisor $h\mid q$ aporta $\varphi(h)$ fracciones de orden $h$. Multiplicando (30) por $\varphi(h)$ y sumando en $h\mid q$, la suma de Möbius interior vale cero salvo en el término $q b_q$. Esto es (31). La tabla es compatible en todos los grupos. La referencia de contraste es el límite cero de las medias a $n$ fijo.

Al restar $b_q$ en (30) se resta en el numerador $\varphi(q)b_q$. Para $q\le n$, por Lipschitz el resto en módulo es a lo sumo
$$
 \frac{\operatorname{Lip}(F)}{\log n}
 \frac{q}{\varphi(q)}
 \prod_{p\mid q}(1+1/p)
 \sum_{p\mid q}\frac{\log p}{p+1}.
$$
La identidad se comprueba expandiendo $\log c=\sum_{p\mid c}\log p$ en divisores libres de cuadrados. Para $p\le(\log n)^2$, los tres factores aritméticos son $O(\log\log n)$ por Mertens y la suma ponderada. Por encima, $\sum_{p\mid q}(\log p)/p$ restringida a esos grandes es $\le1/\log n$. Para $q>n$ basta $n^d\tau(q)^2/q=o(1)$ uniformemente, tomando un exponente fijo $\epsilon<(1-d)/2$ en la cota de divisores. Se obtiene (32).

**Integrabilidad uniforme.** Para cada potencia $p^m\parallel Q$, promediar traslaciones por múltiplos de $p^j$ conserva exactamente los caracteres de orden $\le p^j$. Las diferencias $r_0^j-r_0^{j+1}$, $0\le j<m$, y $r_0^m$ son pesos no negativos de suma uno para $r_0=p^{-a/\log n}$, $a\ge0$. Su combinación da $r_0^i$ en el orden $p^i$. Por producto chino se obtiene el multiplicador $q^{-a/\log n}$ de norma en infinito $\le1$. Una aproximación polinómica uniforme de $F(-\log x)$, continua con valor cero al prolongar en $x=0$, ofrece entonces una cota $C_\epsilon$ en infinito uniforme en $Q,n$ y, por (32) y Parseval, error $\epsilon+o(1)$ en norma de operador de exponente dos. En medida de probabilidad, $|f|\le1$ implica $\|f\|_2\le1$. En una parte de masa $\le h$ se obtiene $C_\epsilon\sqrt h+\epsilon+o(1)$. Los límites en orden $n\to\infty$, $h\downarrow0$, $\epsilon\downarrow0$ dan (33).

En cambio, para $j/k\le(v-u)/16$ y $n^u<R\le n^{(u+v)/2}$ se tiene $R\prod_{i\le j}p_i\in(n^u,n^v]$ por el exponente máximo $8j/k$. (31) vale uno allí. La suma armónica de esos $R$ dividida por $\log n$ tiende a $(v-u)/2$ y la exclusión de repeticiones cuesta $o_k(1)$. En $j\ge k/2$ las medias son cero. El argumento binomial contradice la conclusión de (5) para esta tabla, aun reescalándola por $1+o(1)$. Para cada $n$ grande, sus valores en fracciones reducidas de denominador tendente a infinito tienden a cero, pero hay medias no nulas. Una extensión continua tendría que ser cero en todo el círculo por densidad. No es el símbolo de un núcleo de soporte finito en la recta.

**Lo que sigue abierto.** (33) no autoriza la prueba tensorial en exponentes conjugados de §2. Tampoco resuelve B-270 (17) para símbolos efectivos en la recta, ni el mínimo sobre mitades elegidas tras la señal en [B-273 (3)](../../packets/energia_breve/informe.md), ni un cuarto momento extremo de la función cuadrada. [B-274](../../packets/ventanas_farey/alcance.md) sí descarta la integrabilidad uniforme para su familia previa solo sobre primos. Extender esa conclusión a toda suma con compuestos no se sigue de B-278. Los cubos de ondas tampoco son perfiles de incidencias de una clase por primo.

## 8. Refutaciones intentadas y comprobaciones

Leí y reproduje los controles del autor. En sus 20 ensayos tensoriales los coeficientes de los núcleos son reales. La exclusión del par cero se comprueba por inclusión y exclusión, y el mutante la omite. En la agrupación de pesos se conservan las 818 coincidencias con el factor común. El contraste de dilataciones para $r=4$ elimina los exponentes fraccionarios introduciendo cubos de enteros. También se ensayan truncamientos inferiores que no pueden multiplicarse, la dependencia de tres formas, fracciones no reducidas en (26) y la diferencia entre dar un valor en órdenes reducidos y dar una media. Las salidas reproducen sus cifras. No encontré una regresión que afecte al enunciado.

**Regresiones frente a antecedentes.** La periodización conserva la convención de radio entero de B-270 y la pareja de Hölder se usa sobre complejos en ambas coordenadas. En B-273 reproduje la malla activa corregida, que detecta 479 retiradas y rechaza el índice 1011 con el primo 19 en el mutante. No se usa el código archivado en la primera versión. El factor dos del ensayo de varianzas de B-274 se refiere a la comparación de medias entre cuadrados y unidades. El paso (14) aquí usa Parseval aditivo y la multiplicidad de la inversa del cuadrado. La prueba de (29) solo exige la afinidad de frecuencias, sin requerir que en (26) cada fracción permanezca reducida.

El [control independiente](control.py) usa enteros y fracciones racionales. No importa funciones de los programas anteriores.

* **Tensor y reposición.** En 16 ensayos con núcleos complejos asimétricos, $r=4$, dos particiones y cuatro descomposiciones de $Q$, calculo la pareja en el espacio físico promediando los cambios invertibles efectivos por el resto chino. Hay 390 cambios sumados sobre las cuatro descomposiciones. En la otra evaluación, para cada patrón $F$, la media de órbita se obtiene como
  $$
  \frac{\sum_{D\subseteq F}(-1)^{|F|-|D|}(\prod_{i\in D}p_i)^2
            |B_{R\prod_{i\in D}p_i}|^2}
       {\prod_{i\in F}(p_i^2-1)} .
  $$
  La fórmula resulta de imponer por inclusión y exclusión que ningún par activo sea cero. Los núcleos del ensayo tienen coeficiente cero en el origen y la correlación física se divide por la suma de las cuartas potencias de los módulos de la entrada para normalizar la pareja. En 14 casos la parte imaginaria de la contracción es no nula. El mutante mantiene la reflexión y omite la conjugación de los coeficientes del segundo retardo. En $Q=6$ cambia incluso el signo de la parte real. Para (9) calculo además las cuatro capas de $k=3$ con $z=(17-6i)/34$, $n=84$ y primos $2,3,5,7$. Tras la reposición de coincidencias, los cuatro resultados coinciden con la cuenta por listas ordenadas de divisores de cada módulo. Omitirla cambia las cuatro capas y su combinación.
* **Dilatación.** En 1440 pruebas de la transpuesta de §4 con $r=3$ verifico la cota entera para $A=TL$, de suma máxima de fila $D$ y entradas $\le B$,
  $$
  \Big(\sum_a|(A^*v)_a|^3\Big)^2
   \le B D^2 T^3\Big(\sum_h|v_h|^2\Big)^3 .
  $$
  En 284 matrices llega una columna al cero. En 32 pruebas falla $\|A^*v\|_2\le T\|v\|_2$. La pérdida por las filas sí es relevante para el argumento dual.
* **Criba.** En 36 ensayos uso el cuadrado de formas $h,h+7x,h+7y,h+7(x+y)$ en residuos completos módulo 30, con $h$ libre o fijado y retirando la primera forma en el segundo caso. Las listas de uno o dos primos se toman de $2,3,5$ y se criba por $3,5$ en otros índices. Comparo la suma directa de los productos con la suma por listas de los recuentos modulares locales multiplicados. Hay 2286 asignaciones de contribución positiva con repetición entre formas y 377 con solapamiento entre listas y criba. En 16 pruebas locales la probabilidad de las divisibilidades supera $p^{-|D|}$ para el conjunto $D$ de índices requeridos. Por ejemplo, con $h=0$ y $p=5$ las tres formas restantes se anulan a la vez con probabilidad $1/25$. En 50 incidencias de la enumeración, exigir una sola divisibilidad cambia la probabilidad de pasar la criba en las demás formas.
* **Copias y marginales.** Compruebo Jensen y 32 pasos de Cauchy con ambos centrados y las ocho distribuciones de $f,V_1$ en los otros tres índices. Los 256 términos expandidos comprueban también la cancelación de los cuatro centrados en cada configuración. Para $X$ con tres pesos $f$ y uno $V_1$, en 28 pares de esquina y valor la masa es positiva. En 50 pares hay desigualdad estricta al mayorar las otras formas y omitir la restricción de existencia de $h$. En 28 pares la masa excede el producto de la media de $X$ y la probabilidad ordinaria del valor. Este ensayo comprueba la eliminación de $h$ antes de invocar (16).
* **Ondas.** Para $\ell=11$, $W=30$, $q=7963$ y $b=(1,2,4)$ los vértices en orden binario son $7963,9283,8623,9943,8293,9613,8953,10273$. Los dos compuestos son precisamente las esquinas de signo negativo. Recupero cada numerador desde el residuo de la frecuencia afín y verifico (26) en 80 casos. En $8953$ con $t=7$ la fracción no está reducida. Para cada $1\le t\le10$ comparo la pareja de (29) para un núcleo asimétrico y la energía de $Y$ con las sumas diagonales. Limpio la normalización y represento las sumas en potencias de una raíz primitiva de orden 121. La diferencia es múltiplo de $1+X^{11}+\cdots+X^{110}$ al ser constantes sus coeficientes en cada clase módulo 11. Con pasos $(1,2,3)$ la energía del producto sin normalizar es 10 en vez de 8 por la coincidencia de dos frecuencias.
* **Tabla y contracciones.** En los grupos de órdenes 1 a 80 calculo (30) para una lista racional de medias con corte en 19. Las 368 restricciones a divisores son compatibles. Usar directamente la media en cada orden reducido da fugas en 42 grupos sobre el corte o en él. Para $a/\log n=0,1,2$ cotejo 9720 valores del núcleo de las contracciones de (33) por dos procedimientos. En uno sumo las medias de traslaciones en cada potencia prima y multiplico por el resto chino. En el otro uso $Q^{-1}\sum_{d\mid Q}d^{-a/\log n} c_d(t)$, con $c_d(t)=\sum_{j\mid(d,t)}j\mu(d/j)$. Este último se obtiene por inversión de la suma de caracteres de todos los órdenes divisores de $d$. Verifico positividad y masa uno.

Son contrastes de identidades y desigualdades finitas. No certifican por cálculo la criba asintótica, la compacidad normal ni el límite del contraste. No hay formalización ni ejecución de Lean en esta revisión.

## 9. Procedencia y reproducción

La asignación explícita de [B-278](../../../docs/research/priority-state.json) corresponde al relevo de productor del lote 142, versiones 96/13/185. Revisión independiente del lote 145 sin sorteo ni cambio del catálogo. La única diferencia de la reserva a esta cabeza es la asignación en el catálogo. La rama local `main` coincidía al inicio con la copia y al cotejar `8e2c5d59dffe41b4c1389f006868ecf57d38d764`, versiones 98/13/190, se había incorporado el alcance de B-272. Por `git show` comprobé las mismas huellas de evidencia, entradas y controles auxiliares en la base, la copia y esa referencia. Sin remoto, acceso a servicios ni uso de cálculos externos.

Leí las seis entradas de la ficha y los informes de B-270, B-273 y B-274 completos, incluido el antecedente de las formas ternarias, el factor común y la identidad de las inversas. El informe de B-272 y los anexos del dictamen de B-274 se usan como antecedentes, sin importar sus propuestas como premisas. El orquestador produjo B-270, B-273 y B-274, el agente de B-272 propuso en la discusión el uso de Rudin y Shapiro y `todos_denominadores` desarrolló la demostración aquí revisada. Consulté adicionalmente los §§1–6 de la lectura de B-270 y la cuenta de primos de [B-260, §2](../../packets/segmentos_crt/informe.md). Para las masas de primos basta contar en $\lfloor x\rfloor!$, usar $\sum_{p^j\le x}\log p=O(x)$ por el binomio central y descontar las potencias $j\ge2$ por convergencia de $\sum_{a\ge2}\log(a)/(a(a-1))$. Así $\sum_{p\le x}(\log p)/p=\log x+O(1)$ y por sumación parcial $\sum_{X<p\le Y}1/p=\log\log Y-\log\log X+O(1/\log X)$, para $Y\ge X>1$. La prueba invoca además el teorema clásico de los números primos entre $X$ y $2X$, Parseval, el máximo y las estimaciones de Cauchy, Montel, el principio de identidad y la aproximación polinómica real y trigonométrica. No se requieren los teoremas de multiplicadores externos comparados en B-270 §6.

Huellas SHA-256 de las entradas de la ficha, los informes auxiliares y todos los controles de antecedentes ejecutados.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219  research/packets/ventanas_farey/alcance.md
d896a1193d93a847a381879f6c5911d661689fcda05040e668fb1c03628dbe98  research/reviews/lectura_ventanas/informe.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2  research/packets/signos_primos/informe.md
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  research/packets/multiplicador_primos/informe.md
ce84edb4d1776f3ca590d52848c2c8b42ebaf87ef2fa2065c15166713ebafdb5  research/packets/ventanas_farey/informe.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  research/packets/energia_breve/informe.md
9689132968ba93d2984f281783fdf28f3b4d6dc93ebd15aa108002f1535fd1b8  research/packets/segmentos_crt/informe.md
8af480f1236f2d9a603da86f3d6a64dddb8b70b277a7acc135cfaaf33df892ec  research/reviews/lectura_multiplicador/informe.md
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  research/packets/multiplicador_primos/verificar.py
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b  research/packets/ventanas_farey/verificar.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe  research/packets/signos_primos/verificar.py
69ebb78122cc62b011a0940f3422eed8adc05b4cc17a2e6dd1137114c69f99e8  research/reviews/lectura_multiplicador/control.py
6123a826fdba4a1e6b377f13b9eb498b5980bc724b4ec8b8905fdff13b9281a8  research/reviews/lectura_ventanas/control.py
d24a481a3b0b12339ebda32558a65b017213987412104112e8d106bf14727a93  research/reviews/lectura_energia_breve/control.py
51fef88802129091fb1b67dd9277ef106c8d47a406083370d613b55ba968ba41  research/reviews/lectura_denominadores/control.py
~~~

En Python 3.12.14 ejecuté estos comandos desde la raíz de la copia. Para cada una de las 36 ejecuciones de controles limité el tiempo a ocho segundos y el espacio de direcciones a 2 000 000 000 bytes. Cada programa dio códigos 0, 10, 0, 10 con salidas idénticas byte a byte entre intérpretes para el mismo modo y sin diagnósticos en stderr. En esa serie el máximo observado por proceso fue inferior a 1,7 segundos, con un máximo de memoria residente de los hijos de 27 012 KiB.

~~~sh
for f in research/packets/{todos_denominadores,multiplicador_primos,ventanas_farey,energia_breve,signos_primos}/verificar.py research/reviews/{lectura_multiplicador,lectura_ventanas,lectura_energia_breve,lectura_denominadores}/control.py
do
    python3 "$f"
    python3 "$f" --self-test
    python3 -O "$f"
    python3 -O "$f" --self-test
done
for d in research/packets/todos_denominadores research/reviews/lectura_denominadores
do
    python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
done
python3 tools/check_public.py
git diff --check
~~~

Ambas puertas de paquete pasaron con cero errores y cero advertencias. El paquete del autor tiene recibo y esta lectura se comprueba sin recibo. Pasaron el control local y el de diferencias. Cotejé también por separado los dos archivos nuevos con `git diff --no-index --check` frente a `/dev/null`, sin diagnóstico.

Salidas del autor y de esta lectura, respectivamente.

~~~text
CONTROL_OK tensor 20 112 46 pesos 14 5316 818 dilataciones 2712 426 8 criba 4394 214 75 17 8 cubo 2 240 10 Möbius 250 238 232
VIOLATION: par nulo 1 (2, 3) (609792, 435456) (302688, 433728)
CONTROL_OK tensor 16 390 14 reposición 4 dual 1440 284 32 criba 36 2286 377 16 50 copias 32 256 28 50 28 ondas 80 1 20 10 grupos 368 42 9720
VIOLATION: adjunto 6 (Fraction(-165953, 107355), Fraction(309974, 107355)) (Fraction(618149, 107355), Fraction(-31024, 35785))
~~~

SHA-256 de las cuatro salidas, con salto final, en ese orden.

~~~text
2f6216e6004b3cf549a406b2ec366fb5c19a0febd968db4f42059fa59ea819ad
76ead1dc340947ed6568ae33b4f6096efce386e648d3488a06571c754011dd52
fbc9f5e3e3ee4d96424072b2dc65f7200c579da31a3fdc7ff4768e0e9725156d
458bd60dc1c6c662f1fc87187195471b0c60fab5f94c4b6d6192a3980f0ecf74
~~~

**Primer ensayo pendiente.** Para la vía de B-279 conviene enfrentar (33) con una suma efectiva de (10), de radio $o(n)$ y perfil Lipschitz que distinga dos franjas. Ensayaría directamente el error cuadrático del recorte de cada salida al disco de radio $B$, al crecer primero $n$ y después $B$, en entradas de módulo a lo sumo uno. El recorte puede depender de la entrada. El anexo C explica la restricción adicional que introduciría exigir una aproximación lineal.

## Anexo A · Retirar el extremo superior de la suma

**Consecuencia propuesta, separada del dictamen.** Con las hipótesis de (1) sobre núcleo, norma y radio, los dos contrastes sumados sobre todos los primos $p>n^{1/3}$ son $o(1)$.

Basta el primero, aplicándolo después al producto con el adjunto. Fijo $\max(1/3,1/r)<b<1/2$. El tramo $p>n^b$ cuesta a lo sumo $2n^{-b}\sum_{h\ne0}|K(h)|\ll_C n^{1/r-b}$, pues cada retardo no nulo admite a lo sumo dos de esos primos y evaluar en cero da $\|K\|_{r'}\le1$. Para $0<\epsilon<b-1/3$, (1) trata $(n^{1/3+\epsilon},n^b]$. En el tramo inicial uso $|B_p(m)|\le2$ y Mertens. El límite superior de la suma total es $\le2\log(1+3\epsilon)$ para todo tal $\epsilon$, luego es cero. La demostración mantiene $r$ fijo y no ofrece tasa al acercarse a dos.

## Anexo B · La distinción de normas ya aparece en grupos pequeños

**Consecuencia propuesta del modelo (30), separada del dictamen.** Para cada $2<r<\infty$ fijo, la familia que satisface (33) cumple asimismo
$$
 \max_{\substack{n^d/2\le Q\le n^d\\Q\ \text{libre de cuadrados}}}
       \|T^\circ_Q\|_{r\to r}\longrightarrow\infty .
$$
Supongo una subsucesión con máximo $\le M$. Para cada $k$ fijo tomo $k$ primos distintos en $[2^{-1/k}n^{d/k},n^{d/k}]$, posibles eventualmente por el teorema de los números primos entre extremos de razón fija mayor que uno. Su producto $Q$ pertenece al rango. Uso el argumento de (6)–(8) con $R=1$ directamente en este grupo. El promedio completo en los factores activos $J$ es ahora $|b_{\prod_{i\in J}p_i}|^2$ por compatibilidad y (31), incluido el producto vacío. El coste del par cero es $o_k(1)$ porque el símbolo está uniformemente acotado y el menor primo tiende a infinito. Por continuidad de $F$, al pasar al límite en $n$ obtengo
$$
 \left|\sum_{j=0}^k\binom{k}{j}z^j(1-z)^{k-j}F(dj/k)^2\right|
 \le M^2\qquad (z\in\Omega).
$$
El abierto de §2 solo depende de $r$. Por Montel una subsucesión en $k$ converge localmente a una función holomorfa. En $(0,1)$ el límite vale $F(dx)^2$ por concentración binomial y continuidad. Vale uno en $[u/d,v/d]$ y tiende a cero al acercarse a uno por la izquierda. Esto contradice el principio de identidad. La conclusión solo concierne al modelo racional periódico. No transfiere (33) a un intervalo de la recta.

## Anexo C · Límite del argumento de aproximación en el intervalo

**Propuesta independiente, pendiente de revisión.** En (33) se aproxima por operadores lineales acotados en infinito. En el intervalo de B-270, incluso una aproximación lineal en una norma más débil impediría ambos contrastes.

Fijo $1/3<u<v<1/2$. Sea $I=[1,n]\cap\mathbb Z$, $K_n$ de radio entero $R_n$ con $2R_n<n$ y $J=[1+R_n,n-R_n]\cap\mathbb Z$. Supongo $\|m_n\|_\infty\le M$ uniformemente, sin hipótesis de norma fuerte. Sea $T_n$ la convolución de entradas de $I$ observada en $J$. Para cada $\epsilon>0$ fijo supongamos que, para todo $n$ suficientemente grande, existe un operador lineal complejo $S_n:\mathbb C^I\to\mathbb C^J$ tal que
$$
 \|S_n\|_{\infty\to\infty}\le C_\epsilon,\qquad
 \sup_{|f|\le1}\frac1{|J|}\sum_{x\in J}|T_n f(x)-S_n f(x)|\le\epsilon .
$$
No exijo que $S_n$ sea una convolución. Entonces se cumplen los dos límites de (1).

En efecto, sean $S_{xy}$ los coeficientes de $S_n$. Considero el núcleo y símbolo
$$
 A(h)=\frac1{|J|}\sum_{\substack{x\in J,\ y\in I\\x-y=h}}S_{xy},
 \qquad a(\xi)=\sum_h A(h)e(-h\xi).
$$
Su radio es $\le n-1$ y $\sum|A(h)|\le\max_x\sum_y|S_{xy}|\le C_\epsilon$, pues la suma de módulos de una fila se alcanza con las fases de la entrada. Para $f_\xi(y)=e(y\xi)$, $T_n f_\xi(x)=m_n(\xi)e(x\xi)$ exactamente en $J$. Multiplicar la diferencia por $e(-x\xi)$ y promediar en $J$ da $|m_n(\xi)-a(\xi)|\le\epsilon$ para toda $\xi$. El núcleo de $|a|^2$ tiene radio $\le2n$ y suma de módulos $\le C_\epsilon^2$. Tres primos de la franja exceden $2n$ en producto eventualmente. Si $D(g)=\sum_{n^u<p\le n^v}|B_p(g)|/p$ y $s_n=\sum_{n^u<p\le n^v}1/p$, resulta
$$
 \begin{aligned}
 D(m_n)&\le 2n^{-u}C_\epsilon+2\epsilon s_n,\\
 D(|m_n|^2)&\le 2n^{-u}C_\epsilon^2+2(2M+\epsilon)\epsilon s_n .
 \end{aligned}
$$
La primera partida de cada fila usa divisibilidad, la segunda cobra el error tanto en la media discreta como en la integral. Como $s_n\to\log(v/u)$ se obtiene la afirmación al pasar primero $n\to\infty$ y luego $\epsilon\downarrow0$.

Así queda descartada para picos con contraste fijo la clase de aproximaciones de (33) aplicada literalmente a la recta o al intervalo interior, incluso permitiendo variar las filas. Cuando $R_n=o(n)$, $|J|/n\to1$ y la elección de uno de esos dos divisores no cambia la condición asintótica de aproximación. La integrabilidad uniforme de los cuadrados para entradas acotadas sí permitiría la aproximación por recorte puntual de las salidas, que en general es no lineal. La prueba anterior necesita un mismo operador lineal para todas las ondas y no contradice esa posibilidad.
