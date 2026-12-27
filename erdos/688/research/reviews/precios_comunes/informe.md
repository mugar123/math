# B-199 · Revisión de las dos reglas con precio de coincidencia

Codex, `lectura_precios`, 26 de diciembre de 2026. Revisión independiente del [informe de `comun_precio`](../../packets/comun_precio/informe.md) y de su [control](../../packets/comun_precio/verificar.py). Copia `a4c0c3495ad7dc93fa323e291001d5e78e48337c` sobre `b7313e75ca641855a847215120801de4dc27ae9b`, versiones 42/6/73. Reserva de revisión `9cfe9c13b3a7933a07ad1a4503932f7474fb10bccbd33fb61e0fc5260953d228`.

## Pregunta y pruebas de refutación

Para cada asignación $D$ de una clase por primo de un conjunto no vacío $P$ con $n^{1/3}<\min P\le Q=\max P\le\sqrt n$, $s=\sum_P 1/p\le1$ y cada $\delta\in(0,1]$ racional, se trata de comprobar que, en el dominio de cada regla, existe una palabra extraída de $D$ que da la garantía enunciada sin revelar $D$ al algoritmo. El efecto buscado en el 688 es condicional a acotar por abajo el mínimo de todas las salidas.

El primer ensayo es recalcular los momentos y las derivadas en la tabla de B-197 y en la propuesta alternativa. Busco una cola que pueda absorber el defecto de la primera, una dirección que deshaga la segunda y valores extremos de los grados o de la masa común que anulen los márgenes de los dos certificados. Distingo la mezcla arbitraria de una ley producto y el redondeo de una elección coordinada. El criterio de parada es aislar el primer fallo irreparable o reconstruir las dos pruebas para grados ilimitados, incluidos los errores, el algoritmo y la aplicación numérica.

## Dictamen

**Sin objeción matemática a las dos garantías escritas.** En $I=\{1,\ldots,n\}$, $E$ es la media en posiciones, $d=D(i)$, $g(j)=(j-1)_+$, $w=E g(d)$, $C_D=E d(d-1)$, $N=|P|$ y $U=N^2/n$. La prueba cubre lo siguiente.

* Si $w\le(14s/27)^2$, se obtiene (1). Los dos precios de (9a) valen incluso sin esa condición, en un único estado de la primera regla.
* Si $s\le1/3$, (2) vale para todo $D$, tomando la mejor salida de la segunda regla. La comparación analiza un solo índice de su barrido.
* En $(n^u,n^v]$ con $1/3<u<v\le1/2$ fijos y $s_\infty=\log(v/u)<1/3$, el mínimo $R_n$ de las salidas satisface
$$
 w_*\le R_n\le \left(\frac{39}{25}-\frac{11}{1600}s_\infty(5-4s_\infty)\right)w_*+o(1),
 \qquad w_*=\min_D w_D .
$$
En $(0{,}36,0{,}48]$ esto da un factor menor que $1{,}55239$. El argumento aditivo con (9b) da un criterio suficiente distinto. Si $\liminf R_n\ge0{,}031542$, se obtiene $\limsup\varepsilon_n<0{,}35999993$. Sigue abierta la hipótesis sobre **todas** las palabras. La cota general verificada continúa en $1/e$.

La palabra puede depender de $D$ y de la regla. La salida por palabra se fija antes de conocer $D$. La prueba permite escoger la mejor de las dos salidas donde ambas reglas son aplicables. La comparación con B-197 atañe a las garantías de algoritmos distintos. No implica una mejora en cada palabra particular.

**Precisión local.** En §5.1 del autor, para $d=2,b=1,c=1$, el incremento que interviene es $h_2-h_1=1/2$. El texto menciona $h_3-h_2=17/100$, que corresponde a $b=2$. La holgura verdadera en el primer caso es $0{,}06+0{,}50=0{,}56$, suficiente. En cambio, para $(d,b,c)=(1,2,1)$ la holgura de B-197 es exactamente cero, de acuerdo con B-199 y la [aclaración de B-197](../penalizacion/precision.md).

## 1. Qué excluyen las dos tablas

Escribo $b=B(i)$ y $c=\sum_p X^D_p X^B_p$. Se tiene $c=D_T(i)$ con $T=\{p:D_p=B_p\}$, porque las dos clases de un mismo primo son idénticas o disjuntas. Pongo $t_B=\sum_{p\in T}1/p$, $x=d-c$, $y=b-c$. El resto chino da $1/(pr)$ con error $\le1/n$ por pareja de etiquetas distintas. En los seis productos de §2.1, los centros valen, por orden,
$$
 t_B^2,\quad t_B(s-t_B),\quad t_B(s-t_B),\quad (s-t_B)^2,\quad
 (s-t_B)^2,\quad(s-t_B)^2
$$
con error absoluto $\le U+\sum_{p\in P}p^{-2}$. La diagonal se omite también en $xy$.

Reproduje la columna alternativa sustituyendo cada unidad de $(1,2,1)$ por una de cada fila $(1,1,0),(1,0,0),(0,2,0)$. Los pesos totales son 114 y 170. Las sumas de cada grado son 158 y 186 respectivamente. En las dos columnas las tres sumas $d(d-1),b(b-1),db-c$ valen 266 y los costes son 50 y 78. Los coeficientes de $h_j$ se cancelan en la suma, y
$$
 (d-c)(d-1)(d-2)-(b-c)d(d-1)=0
$$
en cada fila. Este es el coeficiente de $k_d$. Las holguras con los pesos originales de B-197 son nulas fila a fila. El defecto $\sum c(b-d)$ baja de 28 a cero.

### La primera columna no se repara con una cola arbitraria

Para $u_0=1-t_B/s$ el centro de $Q_0=u_0^2b(b-1)+x(x-1)-2u_0bx$ tras quitar la diagonal es
$$
 -\sum_{p\in P}(u_0-1_{p\notin T})^2/p^2\le0 .
$$
Por ello $E Q_0\le(1+u_0)^2 U\le4U$. En la primera columna $\sum bx=238$, de donde la forma cuesta $266(u_0-17/19)^2+1008/19$ por unidad de tabla. Para la parte negativa escribo
$$
 Q_0+2x=(x-u_0b)^2+x-u_0^2 b .
$$
Si $x\ge b$ basta esta expresión. Si $x<b$, o bien $x=0$ y $Q_0\ge0$, o bien $1\le x\le b-1$ y al minimizar en $u_0$ queda $x-x^2/(b-1)\ge0$. Esto incluye $b=0,1$.

Retirada una submedida de $q\ge0$ veces la tabla, en la parte negativa residual $J$ se exige $E_J x\ge m_0=(504q/19-2U)_+$. Si toda esa parte tiene $d\ge L\ge2$, se sigue
$$
 E_J g(d)\ge (1-1/L)m_0,\qquad
 (L-1)m_0\le E_J d(d-1)\le s^2+U-266q .
$$
Por Cauchy, $m_0^2\le\Pr(J)\,E_J d^2\le\Pr(J)(s^2+U-266q)/(1-1/L)$. Las integrales se toman sin renormalizar. Con $m_0>0$ la cota superior del segundo momento residual debe ser positiva. Para $q$ fijo positivo y $U=o(1)$ se impiden tanto $L\to\infty$ como una masa de compensación $o(1)$. Si $q$ decrece hay que conservar las fórmulas finitas.

### La segunda columna resiste las pruebas por parejas

Tomo $0<s\le1/3$, $a=s^2/266$. Con la segunda columna a escala $a$ y dos átomos simples de peso $s-186a$ cada uno, la masa no vacía es $2s-202a<1$, las medias valen $s$ y los tres momentos valen $s^2$. No hay acierto compartido. El coste sigue en proporción $78/50$.

La versión etiquetada sirve en franjas fijas de masa límite positiva. En cada fila elijo los $d+b\le10$ puestos con ley $\mu_p=1/(sp)$ y descarto las repeticiones sin reescalar. Distinguiendo dos símbolos por primo, cada probabilidad conjunta de símbolos señalados en $p\ne r$ está acotada por $266a\mu_p\mu_r=1/(pr)$, por los tres segundos momentos. Añadir la masa que falta como par aislado no afecta a otra pareja. El marginal de un símbolo queda a lo sumo en $(186/266+2)s/p<1/p$. Se completa con átomos simples y luego con el vacío porque la masa no vacía queda $\le2s$. Al rellenar independientemente los primos sin acierto entre los otros $p-2$ símbolos, los complementos de las dos filas y columnas señaladas tienen las masas exigidas. Toda pareja de símbolos en primos distintos tiene probabilidad $1/(pr)$.

Incluso condicionando uno o dos puestos a etiquetas prescritas distintas, la probabilidad de repetición es $\le45\eta$, $\eta=\max_p\mu_p$. Se aplican como máximo $\binom{10}{2}$ comparaciones, y dos puestos ya prescritos nunca coinciden. Así, la corrección por pareja cuesta $O(\eta/(pr))$, la de cada marginal cambia respecto del relleno ideal en $O(\eta\mu_p)$ y ambos costes cambian en $O(\eta)$. Se preserva cualquier suma de recuentos por parejas con sus diagonales correctas.

Contrasté también la derivada **ideal** de B-197 en el vértice $B$ con todas las direcciones. Donde existen anclas se tiene $b=d-2$ y ninguno de los aciertos de $B$ es ancla, incluso en las correcciones con $d=2$. El símbolo verdadero en $p$ tiene puntuación por acierto $(d-1)(d-2)k_d^0-h_{b+1}$ y el de $B$ tiene $d(d-1)k_d^0-h_b$. Al sumar sobre la tabla multiplicando respectivamente por $d,b$, obtengo $3823/300$ en ambos casos. Los átomos simples no contribuyen a esas dos puntuaciones. Para cada primo resultan
$$
 G_{p,D_p}=a\mu_p\,3823/300+O(\eta\mu_p),\qquad
 G_{p,B_p}=a\mu_p\,3823/300+O(\eta\mu_p).
$$
Un símbolo de relleno usa $d(d-1)k_d^0-h_{b+1}$ sin incidencia señalada en $p$. La suma en la tabla vale $-5483/150$. Solo el átomo simple de $B$ resta $1/2$ por unidad de peso adicional. Omitir los casos señalados cuesta $O(1/p)$ en la media y repartir el resto entre $p-2$ opciones da
$$
 G_{p,\mathrm{otro}}=\frac1p\left(-\frac{5483}{150}a-\frac{s-186a}{2}+O_s(\eta)\right).
$$
Los errores agregados para cualquier selección son $O_s(\eta)$, ya que solo se compara una clase por primo. El mejor cambio ideal tiene derivada $o(1)$. En el nuevo potencial se añade $\lambda s$ en dirección verdadera porque $V=s$ y $t=0$. Este modelo obstruye la mejora basada en las identidades de parejas y la **antigua** parada ideal. No realiza la medida uniforme del intervalo de enteros, una palabra concreta ni una trayectoria desde cero.

## 2. Reconstrucción del algoritmo y de (4)

### Muestreo

Tomo las dos listas independientes de B-197, cada una de longitud $m=\lceil256\sqrt R\,L/\delta^2\rceil$ con $R=Q^3/n>1$ y $L=\lceil10\log_2(2n)\rceil$. Con la etiqueta $p$ se registra la clase verdadera $D_p$ y las repeticiones son coherentes. Al elegir con ley $1/(sp)$, el peso $F_\iota=s^2prX_pX_r/m^2$ cancela ambas probabilidades. Se omiten $p=r$. La media del peso total es $d(d-1)$ punto a punto y al excluir también $q$ en ambas listas es $(d-X_q)(d-X_q-1)$. Para toda palabra $E\sum F_\iota\le s^2(1+Q^2/n)\le2$. Donde el peso es positivo en la palabra extraída aciertan **ambas** anclas de $D$.

Los sumandos antes de promediar en los $m^2$ pares para la primera consulta de (3) están entre cero y dos porque $0\le(d-2)k_d\le1$ en el soporte. Cada celda solo comparte extracción con $2m-1$ celdas, incluida ella misma. Las demás son independientes aun si en cierta realización coinciden sus etiquetas. La varianza es $\le8/m$ y el coste de fallo $\le8/(m\delta^2)$.

Para cada consulta $(q,a)$, la matriz con entradas $s^2prq E(X_pX_r X_{q,a} k_d)$ y repeticiones anuladas está en $[0,R]$ porque $prq>n$ fuerza a lo sumo un punto. Al promediar en $r$ queda como máximo $spq E(X_pX_{q,a})\le2$ cuando $p\ne q$, ya que $d k_d\le1$. La simetría da lo mismo por columnas. Para una variable de media $b_0$ en $[0,M_0]$, con $\beta=y/(2M_0(b_0+y))$, el segundo momento $\le M_0 b_0$ da $E e^{\beta X}\le e^{\beta b_0+\beta^2 M_0b_0}$. Aplicando Markov a $m$ copias, el exponente de fallo para un incremento $y>0$ es $\le-my^2/(4M_0(b_0+y))$.

1. En la primera lista, las medias de fila tienen rango $[0,2]$. Suben en promedio a lo sumo $\delta$ salvo coste $e^{-L}$, pues $m\delta^2\ge24L$.
2. En cada columna el incremento permitido $y=2+8RL/m\ge b_0$ da exponente de módulo $\ge my/(8R)\ge L$. La columna promediada tiene tope $M'=4+8RL/m$ salvo ese coste.
3. Tras condicionar en la primera lista satisfactoria, la siguiente sigue siendo independiente. La media a comparar es $\le2+\delta$ y el incremento es $\delta$. Basta $16LM'=64L+128RL^2/m\le64L+\sqrt R\,L/2\le m\delta^2$.

Hay $\sum q\le NQ\le n$ consultas y $N$ columnas de **etiquetas** por consulta. En total el fallo cuesta a lo sumo $1/(32L)+n(N+2)/(2n)^{10}<1$. Las consultas valen simultáneamente para cada $D$ fijado, incluso si luego se seleccionan clases en función de las listas.

### Ascenso y comparación

En cada primo el estado es una probabilidad $z_{p,a}$. Pongo $f_p(i)=z_{p,i\bmod p}$, $f=\sum f_p$, $f^\iota=f-f_p-f_r$, $V=\sum_{p,a}z_{p,a}^2/p$, $t=\sum_p z_{p,D_p}/p$. Por Cauchy $t^2\le sV\le s^2$. El potencial es
$$
 E\sum_\iota F_\iota\phi(f^\iota)-E\mathbb E_z H(b)-\lambda V/2
$$
con $H(b)=\sum_{j=1}^b h_j$ y $\phi(0)=0$, $\phi'(j)=k_{j+2}$ interpolada linealmente. La ley $\mathbb E_z$ elige **una clase por primo de forma independiente**.

El máximo de la derivada hacia un vértice se separa por primo. En un segmento admisible, la constante de Lipschitz de la derivada está acotada por
$$
 2N^2+N(N-1)+2\lambda s\le4N^2 .
$$
El primer término usa la pendiente de $f^\iota$ de módulo $\le N$ y la interpolación de constante $\le1$. En el segundo, las segundas derivadas puras se anulan y las mixtas antes del signo son medias de $h_{2+j}-h_{1+j}\in[0,1]$. Para el tercero, dos probabilidades difieren en norma cuadrática al cuadrado a lo sumo dos. La cota vale también con una sola etiqueta. Si la brecha supera $\delta$, el paso $\gamma=\delta/(4N^2)$ gana al menos $\gamma\delta/2$ por integración. Los pasos diádicos mayores se aceptan al comprobar la ganancia en el potencial. Su recorrido es $\le2N+N+1/2\le4N$, con lo que bastan $32N^3/\delta^2$ actualizaciones.

Los coeficientes del producto $\prod_{q\ne p}(1-f_q+f_q Z)$ se calculan sucesivamente, con grados $\le N$ y denominadores divisores del producto de los denominadores. Los trapecios para $\phi$ y las comparaciones de ganancia son racionales. Tras $j$ pasos un denominador común del estado puede ser $(2^{\lceil\log_2(1/\gamma)\rceil}\operatorname{den}(\gamma))^j$. Su longitud crece linealmente en $j$ para $\gamma$ fija. Las evaluaciones no se arrastran al estado. El tiempo es polinómico en $n,1/\delta$ y la longitud binaria de $\delta$ por palabra, con los primos dados o calculables y los parámetros de las reglas.

Comparo ahora con el vértice $D$. El término de anclas tiene dirección $d-2-f^\iota$ y
$$
 (d-2-f^\iota)\big(\phi'(f^\iota)-k_d\big)\ge0
$$
por monotonía. Al sumar las consultas por clase con pesos $z_{q,a}/q$, el error total de muestreo es $\le(1+2s)\delta$. El coeficiente de $k_d$ en la minoración es la media en $B$ de
$$
 (d-c)(d-1)(d-2)-(b-c)d(d-1)
 =g(d)\big(d(d-2-b)+2c\big).
$$
Una etiqueta que solo acierta en $D$ deja $d-1$ etiquetas para el par ordenado. Si solo acierta en $B$, quedan $d$. Para $d=0,1$ se anula la expresión.

La derivada de $-E\mathbb E_z H$ es $E\sum_p(f_p-X_p)\mathbb E_z h_{1+B_{-p}}$. En cada punto, por independencia de la elección en $p$ y $B_{-p}$, coincide con la media de $(b-c)h_b-(d-c)h_{b+1}$. La derivada de $-\lambda V/2$ es $\lambda(V-t)$, con el signo indicado. Finalmente, para cada vértice, los dos productos $db-c,d(d-1)$ excluyen toda la diagonal de etiquetas y tienen el mismo centro. La media de su semidiferencia tiene módulo $\le N(N-1)/n$. Sumada a los dos primeros términos define $J=J_{k,h}$ de B-199. Al parar,
$$
 E\mathbb E_z J+\lambda(V-t)\le(2+2s)\delta+N(N-1)/n\le4\delta+U .
$$
Esta es (4), antes de redondear. Por $g(j+1)-g(j)=1_{j>0}$ el suplemento al fijar una clase en $p$ es $1-\prod_{r\ne p}(1-f_r)$ en su soporte. La menor esperanza condicional entre clases de peso positivo no excede la actual. El orden de primos y el desempate fijados por el autor dan una salida calculable de pérdida $\le E\mathbb E_z g(b)$.

## 3. Regla aditiva

### Grados ilimitados en (5)

Uso $M=4/45$, $\lambda=Ms$ y los tres pares $(K,A)$ del autor. Las pendientes empiezan en $1/6,1/6,49/400,111/1000$, luego son $(5d-2)/(10d(d-1))$ hasta 10 y $1/(2d-2)$ desde 11. Son no crecientes, positivas y $\le1/d$. Con $x=d-c$ pongo $S=J+K g(d)-g(b)+A x(x-1)$. En grado cero se anula. En grado uno queda $b/2-h_{b+1}$ si $c=0$ y $(b-1)(h_b-1/2)$ si $c=1$, ambos no negativos. Para $d\ge2$ obtengo
$$
 S=a_d(b-d+2-2c/d)+\frac d{b+1}+K(d-1)-3d/2
    +A x(x-1)+c/2+\frac{c}{b(b+1)},
$$
con la última fracción omitida si $c=0$. Uso $a_d=d/2-d(d-1)k_d$. Esto reproduce (6) para el primer precio y da directamente los otros dos.

Para $d\ge11$, $a_d=0$ y al descartar los dos términos fraccionarios no negativos,
$$
 S-M(d-1)\ge (K-M)(d-1)-d+A x(x-1)-x/2 .
$$
El último polinomio en $x$ tiene incremento $2Ax-1/2$. Los mínimos enteros se alcanzan respectivamente en $5,5,4$. Al sustituir $d=11$ quedan márgenes no negativos para los tres precios. Crecen después con pendiente $K-M-1>0$.

En $2\le d\le10$ reproduje las tres listas de nueve mínimos de (5) desde $J$, sin usar (6) en el cálculo. La suma $\ell_d+\sum_j j r_{dj}/((j+1)^2(j+2))$ cubre $M(d-1)$ en las 27 filas. Los casos con $b\le B$ y $0\le c\le\min(b,d)$ son 474 para $B=10$ en el primer precio y 537 por precio para $B=11$ en los otros. Obtuve los mismos mínimos que el informe.

Para verificar independientemente todos los $b\ge B$ fijé $d,c$ y multipliqué el residuo $S-\ell_d-\sum_j r_{dj}T_j(b)$ por $b(b+1)$. Es un polinomio $P(b)$ de grado a lo sumo tres, por la expresión anterior y $T_j(b)=1/(b+1)-1/(j+1)+(b-j)/((j+1)(j+2))$. En los $3\sum_{d=2}^{10}(d+1)=189$ casos, las primeras cuatro entradas $\Delta^k P(B)$, $0\le k\le3$, son no negativas. La cuarta diferencia se anula. El [control](control.py) las obtiene solo por restas consecutivas. Para cada entero $m\ge0$,
$$
 P(B+m)=\sum_{k=0}^3 \binom mk \Delta^k P(B)\ge0 .
$$
No se extrapola un muestreo de valores lejanos. También funciona el incremento del autor, pues los dos decrementos suman $(d+2c/b)/((b+1)(b+2))\le d/(b(b+1))$ y al restar las tangentes el término recíproco favorece la cota.

### Dónde interviene la ley producto

En una posición fija $v=\sum f_p^2$. Para $0\le r<1$ la serie de $\sum\log(1-rf_p)$ y $\sum f_p^k\le v$ para $k\ge2$ dan
$$
 \log\mathbb E_z(1-r)^b\ge-rf+v(\log(1-r)+r).
$$
La tangente de la exponencial en $j\log(1-r)$ produce la cota integrada del autor. En efecto
$$
 \int_0^1 r(1-r)^j\,dr=\frac1{(j+1)(j+2)},\qquad
 \int_0^1(1-r)^j\log(1-r)\,dr=-\frac1{(j+1)^2}.
$$
El término en $f-j$ se cancela al tomar $\mathbb E_z T_j(b)$ y queda la minoración $(j-v)/((j+1)^2(j+2))$. Además $T_j(b)\ge0$ porque $(b-j)(b-j-1)\ge0$ en enteros. Para $v\le1$ uso $j-v\ge j(1-v)$ y para $v>1$ solo necesito la no negatividad. Así (5) da (7), $\mathbb E_z S\ge M g(d)(1-v)_+$.

Por clase, $g(d)\le d-X_p$ incluso al consultar otro residuo de $p$. El resto chino mayoriza $E g(d) X_{p,a}$ por $s/p+N/n$. Al ponderar por $z_{p,a}^2$ resulta $E[g(d)v]\le sV+U$ porque $\sum_a z_{p,a}^2\le1$. Para (8), las discordancias con $D$ son independientes entre primos. El peso de cada par ordenado $p\ne r$ es $(1-z_{p,D_p})(1-z_{r,D_r})$. Tras el recuento en posiciones, su centro total es
$$
 (s-t)^2-\sum_p(1-z_{p,D_p})^2/p^2 .
$$
El coste de redondeo es $\le U$. No se puede mover la esperanza dentro del cuadrado de $s-t_B$ sin esta cuenta.

Estas dos necesidades de independencia se distinguen con pruebas adversarias. La del autor en $d=3$ vulnera (7) tomando dos aciertos excluyentes de marginal $1/2$. La mía toma $n=4912$, $P=(17,19,23)$ y $D_p=1$ para todos. Se elige $B=D$ o $B_p=2$ para todos, con probabilidades $1/2,1/2$. Los marginales son los mismos que si se sortearan independientemente. Ahora $t=s/2$ y
$$
 E\mathbb E[x(x-1)]=C_D/2=41/4912
 > (s-t)^2+U=2123565997/271093481392 .
$$
Es un fallo de (8) incluso con el error de redondeo del enunciado al suprimir la independencia. El control ordinario verifica la cota con los tres sorteos independientes.

### Los dos regímenes de coincidencias

De (7) se obtiene $E\mathbb E_z S+MsV\ge M\max(w,sV)-MU\ge M\max(w,t^2)-MU$. Con (4) y (8) la pérdida de salida es a lo sumo
$$
 F_{K,A}(w,t)+4\delta+(1+A+M)U,\qquad
 F_{K,A}(w,t)=Kw+A(s-t)^2+Mst-M\max(w,t^2).
$$
En el primer precio $(33/25,3/50)$, si $t\le\sqrt w\le(14/27)s$, el suplemento a $(K-M)w+As^2$ es $At(t-14s/27)\le0$. Para $t\ge\sqrt w$ la derivada en $t$ es $(M-2A)s+2(A-M)t<0$. Esto da (1), incluido $t=0$.

Con $(K_1,A_1)=(4/3,1/18)$ y $t\le2s/5$ se tiene $F_{K_1,A_1}\le(K_1-M)w+A_1s^2$ porque $2-M/A_1=2/5$. Con $(K_2,A_2)=(787/600,33/500)$ y $t\ge2s/5$ se puede subir $w$ a $w_0$ ya que $K_2>M$. Para $2s/5\le\sqrt{w_0}\le s$ la derivada hasta $\sqrt{w_0}$ es $\ge(M-6A_2/5)s>0$ y después es $(M-2A_2)s+2(A_2-M)t<0$. Esto da las dos expresiones de (9b). Los tres cálculos usan la misma palabra y los mismos $k,h,\lambda,z$. El cambio de precios pertenece a la prueba.

## 4. Regla multiplicativa

### Prueba de estabilidad sin corte de grados

Pongo $S_0=J_{k^0,h}+(39/25)g(d)-g(b)$ con los pesos de B-197. Sean $0\le B_0\le\beta=1/100$ y $L_0=11/100$. Para $d=0$ queda la corrección positiva $1_{b=3}/100$, para $d=1,c=0$ se obtiene $b/2+1_{b=3}/100-h_{b+1}\ge0$, y para $d=c=1$ la expresión de grado uno ya comprobada. En todos estos casos se anulan $g(d)$ y el corchete de (10).

Para $d\ge2$ escribo $j=d-1$ y $P_0=S_0+\beta j\min(0,b-2)$. Al desarrollar el corchete, (10) se sigue de
$$
 P_0-\frac6{100}jc+
 \left(\frac{3d}{100}-L_0\right)\tau j+
 \frac{3c(c-1)}{100\tau}\ge0,\qquad 0<\tau\le1 .                 \tag{A}
$$
He comprobado las siguientes minoraciones, que dan una segunda prueba de los casos ilimitados.

* Para $d=2,3$ se cumple $P_0\ge j(6c/100+L_0-3d/100)$. En $b\le3$ basta sustituir $c\le b\le3$ para cada $c\le d$. En $b\ge4$ multiplico la diferencia por $b(b+1)$. Hay siete polinomios cúbicos, uno por $d,c$. A partir de $b=4$ sus coeficientes de Newton son no negativos, calculados como en §3 de esta revisión. La minoración da (A) descartando el último término y usando $\tau\le1$.
* Para $d\ge4$ se cumple $P_0\ge0$ si $c=0$ y $P_0\ge3j/50+(c-1)/4$ si $c\ge1$. En $b\le3$ hay diez pares $b,c$. Compruebo $j=3$ directamente. Para $j\ge4$ multiplico cada diferencia por $j^2$. Es un polinomio de grado $\le3$ porque el coeficiente de $k^0_d$ contiene el factor $j$ y $k^0_d=(j^2-2)/(2j^3)$. Sus coeficientes de Newton en $j=4$ son no negativos en los diez casos. En el [control](control.py), `stability` y `newton` reproducen ambas familias con racionales.

Para el cuadrante restante $d,b\ge4$ escribo $z'=b+1\ge5$. Sustituyendo los pesos da
$$
 P_0=\frac{d(z'-j)^2}{j^2 z'}+\frac1j+\frac{3j}{50}-\frac12
       +c\left(\frac12-\frac2{j^2}+\frac1{b(b+1)}\right).
$$
Con $c=0$ el término sin cuadrado es $(3j-10)(j-5)/(50j)$, no negativo salvo en $j=4$, donde el cuadrado es al menos $1/16>1/100$. Con $c\ge1$ el primero compensa $1/2$ y deja $1/j-2/j^2\ge0$. Cada uno de los demás añade al menos $1/4$. Esto prueba las dos minoraciones para todo $d,b$.

En $d\ge4,c=0$, (A) es inmediata. En $c\ge1$ uso
$$
 (d-4)j\tau+c(c-1)/\tau\ge2(j-3)(c-1)
$$
por media aritmética y geométrica, ya que $d-4=j-3\ge0$. Queda en (A) un margen de al menos $(1/4-18/100)(c-1)+(12/100-L_0)\tau j\ge0$. En $\tau=c=0$ no se toma ningún cociente y basta $P_0\ge0$.

### Error uniforme, perturbación y elección del índice

Para cada vértice, $\tau=t_B/s$, $\xi_p=1_{p\in T}-\tau$. El corchete de (10) es la suma sobre $p\ne r$ de $\xi_p\xi_r X_p X_r$ con $X_p$ las clases verdaderas. Al quitar la diagonal queda centro $-\sum_p\xi_p^2/p^2\le0$. Si $\tau>0$, el error superior tras dividir por $\tau$ es a lo sumo
$$
 \frac{(\sum|\xi_p|)^2}{n\tau}
 \le\frac{2N\cdot2Q\tau(1-\tau)s}{n\tau}
 \le 4QsN/n .
$$
Esto controla también una sola etiqueta común. Para $\tau=0$ tenemos $c=0$ y la prueba separada. Primero se promedia en posiciones y después en vértices. Como $\mathbb E_z\tau=t/s$, queda (12), con coste $3QsN/(25n)$.

Las pendientes de B-197 son no crecientes desde $d=2$, con $dk_d^0\le2/3$ por $d/(2(d-1))\le2/3$ en $d\ge4$. Al sumar $\theta/d$ con $\theta=(9-4s)\lambda/16$ siguen no crecientes y $dk_d\le1$. Escribo $G=E[g(d)f]$. El incremento en $E\mathbb E_z J$ es $\ge\theta(C_D-2w-G)$ porque se descarta $2\theta c g(d)/d\ge0$ para $d\ge2$. Por otro lado,
$$
 E f^2\le V+s^2+U,\qquad E f\ge s-N/n,\qquad
 E(f-s)^2\le V+U+2sN/n\le V+2U .
$$
La diagonal en la primera cota es $\le V+N/n$ por el recuento de clases y los otros términos usan $N(N-1)$ recuentos de parejas con pesos de suma uno en cada etiqueta. Al expandir el cuadrado de $f-s-g(d)/2$ y usar $E g(d)^2=C_D-w$, obtengo (13).

El índice $i=nw$ es entero y pertenece a $[0,n]$ porque $Ed\le s+N/n\le1/3+1/\sqrt n<1$. Le corresponde $\lambda=\min\{11w/(100s),3/160\}$. Con $B_0=\lambda-\theta$ tenemos $0\le B_0\le(25/48)(3/160)<1/100$. Al sumar (12), el pago de $\theta$ y $\lambda(V-t)$ usando (13), los coeficientes son
$$
 \begin{array}{c|c}
 G & -B_0-\theta+\lambda=0\\
 w & 2B_0-2\theta+(1/4-s)\lambda=0\\
 t & 11w/(100s)-\lambda\ge0\\
 C_D & \theta-\lambda/4=(5-4s)\lambda/16 .
 \end{array}
$$
Se resta $2\lambda U+3QsN/(25n)$. Al combinar con (4) y el redondeo condicional resulta exactamente
$$
 w_{\rm sal}\le\frac{39}{25}w-\frac{5-4s}{16}\lambda C_D
 +4\delta+(1+2\lambda)U+\frac3{25}\frac{QsN}{n}.
$$
El algoritmo barre todos los índices sin conocer $w$. El muestreo se necesita solo para el índice de comparación.

## 5. Banda fija y cifras

Reconstruí la entrada de masa usada en B-72 §1 y en la revisión de B-190 §5. Cada potencia de primo en $(m,2m]$ aporta una unidad a la valoración correspondiente de $\binom{2m}m$. Los demás términos de la fórmula de los factoriales son no negativos. Sumando diádicamente se obtiene $\sum_{\ell\le X}\Lambda(\ell)=O(X)$ y separando en $\sqrt X$ resulta $\pi(X)=O(X/\log X)$. Al factorizar $\lfloor X\rfloor!$, el error total de los suelos es $O(X)$, luego $\sum_{\ell\le X}\Lambda(\ell)/\ell=\log X+O(1)$. Las potencias de orden $\ge2$ aportan $O(1)$ por comparación con $\sum_{j\ge2}\log(j)/(j(j-1))$. Sumación parcial contra $1/\log x$ da
$$
 \sum_{Y<p\le Z}1/p=\log(\log Z/\log Y)+O(1/\log Y),\qquad 2\le Y<Z,
$$
incluidos los errores en ambos extremos y en la integral.

Para la banda completa $(n^u,n^v]$ de §1 del autor, $s\to s_\infty$, $U=O(n^{2v-1}/\log^2 n)$ y $QsN/n=O(n^{2v-1}/\log n)$, aun en $v=1/2$. Uniformemente $C_D=s^2+O(U+s n^{-u})$ y $2w\le C_D$. Si $s_\infty<1/3$, eventualmente $11w/(100s)\le11s/200+o(1)<3/160$ para todo $D$. Por tanto (2) en un minimizante da el factor del dictamen. Para $s_\infty=1/3$ la hipótesis finita $s\le1/3$ no se deduce solo de ese límite. La regla aditiva no exige esa restricción.

Con $\delta=L^{-4}$ resulta $m=O(n^{(3v-1)/2}\log^9 n)$ y $\log\#\{\text{palabras}\}\le2m\log\sum_p p=O(n^{(3v-1)/2}\log^{10} n)$. El barrido de $n+1$ parámetros mantiene el coste polinómico por palabra. En $v=12/25$ la potencia es $11/50$. La enumeración completa puede tener coste exponencial.

Para $u=9/25,v=12/25$ puse $S_*=\log(4/3)$, $W=\log(25/9)-1$, $w_0=W+2\cdot10^{-7}$. El control usa sumas alternadas consecutivas de órdenes 160 y 161 para $\log(1+q)$ con $q=1/3,2/3$, usando $\log(25/9)=2\log(5/3)$. Encierro $\sqrt{w_0}$ por cuadrados en una malla de paso $10^{-20}$. La tabla muestra intervalos certificados. El extremo superior es abierto.

| Cantidad | Inferior | Superior |
|---|---:|---:|
| Primer valor de (9b) | 0,03154185552925 | 0,03154185552926 |
| Segundo valor de (9b) | 0,03154120182950 | 0,03154120182951 |
| Factor de B-199 | 1,55238685556674 | 1,55238685556675 |

También se verifican $w_0<(14S_*/27)^2$, $(277/225)w_0+3S_*^2/50<0{,}031621$ y $2S_*/5<\sqrt{w_0}<0{,}147145<S_*$. La separación estricta en ambas ramas de (9b) persiste para $s$ suficientemente próximo a $S_*$. Si $w_*\le w_0$ en una subsucesión infinita, una palabra para un minimizante daría allí un límite superior de $R_n$ estrictamente menor que $0{,}031542$. De ahí que $\liminf R_n\ge0{,}031542$ fuerce eventualmente $w_*>w_0$.

Para un corte fijo $0<c_0\le9/25$, las clases de los primos en $(n^{c_0},n]$ incluyen toda la banda. Añadir clases no disminuye el exceso. Una cobertura exigiría $1+w_*\le-\log c_0+o(1)$ al contar incidencias y pagar hasta una posición por primo. Quedan excluidos todos los cortes fijos en $((9/25)e^{-2\cdot10^{-7}},9/25]$ bajo la hipótesis anterior. Una cobertura para un corte superior se extendería añadiendo clases arbitrarias, así que la conclusión para el supremo vale aunque no se alcance. La cota es
$$
 \limsup\varepsilon_n\le (9/25)e^{-2\cdot10^{-7}}
 \le\frac{9/25}{1+2\cdot10^{-7}}<0{,}35999993 .
$$
En $9/25$ quedan más de $hn$ huecos para cada $h<2\cdot10^{-7}$ fijo en tamaños suficientemente grandes. Estas son implicaciones condicionales. Una media sobre palabras, casos finitos o un resultado para casi todas ellas no justifican la hipótesis.

## 6. Propuesta del revisor, separada del dictamen

**Pendiente de otra revisión.** Para el mismo $R_n$ que escoge la mejor de las dos salidas por palabra propongo, en el dominio asintótico del dictamen,
$$
 R_n\le
 \max\left\{\frac{349}{225},
 \frac{39}{25}-\frac{59s_\infty(315-208s_\infty)}{512000}\right\}w_*+o(1).
 \tag{B}
$$
La segunda expresión en $(0{,}36,0{,}48]$ está entre $1{,}55154115501240$ y $1{,}55154115501241$, por encima de $349/225$. Se aprovechan índices y palabras ya incluidos en B-199. No se afirma (B) para la segunda regla aislada ni una nueva cota inferior.

**Pérdida grande.** Fijo $w_c=3s^2/16$. Para todo $t$, la primera regla de §3 da
$$
 F_{33/25,3/50}(w_c,t)\le (277/225)w_c+3s^2/50=(349/225)w_c
$$
porque $3/16<(14/27)^2$. Como la pendiente en $w$ está acotada por $33/25<349/225$, la misma mayoración proporcional vale para $w\ge w_c$, con el error de (9). Se usa el valor $w_c$ en una función escalar, sin postular un perfil con pérdida exactamente $w_c$.

**Pérdida pequeña.** Para $w\le w_c$, tomo $L_1=59/500$, $i=\lfloor59nw/55\rfloor$ y el $\lambda$ de la segunda regla con ese índice. Se tiene $i\le n$ pues $w\le(3/16)/9$. Además
$$
 L_1w/s-\frac{11}{100ns}\le\lambda\le L_1w/s\le L_1/16<3/160 .
$$
La inclinación de las pendientes sigue siendo $\theta=a\lambda$ con $a=(9-4s)/16$. Elijo $r=3/4$ y $B_0=(r-a)\lambda$, de modo que
$$
 0\le B_0\le\frac{13}{48}\frac{59}{8000}<\frac1{500}.
$$
En (A) se puede tomar $\beta=1/500$ y $L_0=L_1$. En $d\ge4$ la cota anterior mejora al disminuir $\beta$ y el argumento llega hasta $L_0=12/100$. En $d=2,3$ el control repite las siete comprobaciones para los nuevos coeficientes, con igualdad por ejemplo en $d=2,b=1,c=0$. Así se obtiene (12) con $L_1 w t/s$ y el mismo error.

Ahora el cuadrado de $f-s-rg(d)/2$ da
$$
 V\ge rG-rsw-\frac{r^2}{4}(C_D-w)-2U.
$$
Al repetir la suma de §4, desaparece $G$ por $B_0=r\lambda-\theta$ y queda un término $(L_1w/s-\lambda)t\ge0$. La ganancia frente a $(39/25)w$, antes de los errores, es al menos
$$
 \lambda\left[
 \left(a-\frac{r^2}{4}\right)C_D+
 \left((2-s)r+\frac{r^2}{4}-4a\right)w\right]
 =\frac{\lambda}{64}\big[(27-16s)C_D-(39-16s)w\big].
$$
Como $C_D=s^2+o(1)$ uniformemente, $w\le3s^2/16$ y el coeficiente de $w$ es negativo, la última expresión es al menos
$$
 \frac{\lambda s^2}{1024}(315-208s)-o(1)
 \ \ge\ \frac{59s(315-208s)}{512000}w-o(1).
$$
El redondeo del índice cuesta $O(s/n)$ en este paso. Los demás errores son los de B-199. En el minimizante se usa la regla correspondiente en cada tamaño, con palabras posiblemente distintas. Esto da (B) por continuidad del máximo en la masa límite.

## 7. Fuentes, comprobaciones y relevo

La base y la copia difieren solo en la reserva. Se comprobaron la clave, el trabajador, la revisión pendiente, las seis huellas de la ficha y las tres del relevo de autor. Leí íntegramente el informe y el programa de B-199, las seis fuentes de la ficha, los dos controles de partida y los textos de B-52, B-198 y las revisiones citadas de B-190 y B-197. En las fuentes indirectas B-72, B-166 y B-189 la lectura se limita a los pasajes indicados. Consulté selectivamente el diario, los intentos y los relevos. La prueba aquí reconstruye los insumos usados sin asumir los resultados de menús ni de muestreo de ternas. No ejecuté Lean ni usé sus módulos como premisas.

El potencial y los dos certificados nuevos son del autor de B-199. Las listas y la comparación con ley producto siguen B-190 y B-197. La distinción entre aciertos compartidos y cobertura doble procede de B-102. El techo por clase deriva de retirar una etiqueta, como en la revisión de B-190 y B-194. La comprobación por diferencias, el caso adversario de (8), el control independiente y la propuesta de §6 son de esta revisión.

### Huellas SHA-256

Rutas relativas a `research/`. La lectura de los recibos comprueba su correspondencia con los programas y la salida reproducida.

| Fuente | SHA-256 |
|---|---|
| `packets/comun_precio/informe.md` | `b24c465e3c84252ff6dc64d4c35ca1decc51d8972c6cf91bec87f2aff92bb4c0` |
| `packets/comun_precio/verificar.py` | `b8afe1e9e886223452c74f489906f547758d7809e00965c49197d828c23c44d6` |
| `packets/comun_precio/gate0_receipt.json` | `54b1849ca29664455500701314f6a29c05bda12698448552f017092c52bc0aaa` |
| `packets/penalizacion/informe.md` | `40e289824d774c18b8393d0caf386fe15dc535fe3f1cf02456d581c67f4aa71b` |
| `packets/penalizacion/verificar.py` | `19119b951d12f30fea59b450741ac4ceb4fa5f2c78f1e86a3e1c68f93aad8af6` |
| `packets/penalizacion/alcance.md` | `18471051003fbb4bd2087fe6bfec5b42cee03c86ca419698a74ed52054746277` |
| `packets/penalizacion/gate0_receipt.json` | `55bfe017346c55891259b3be5a3170b2993ebe6aa90cd4a2a03f1106489a6208` |
| `packets/recuperacion/informe.md` | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| `packets/recuperacion/alcance.md` | `a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0` |
| `packets/recuperacion/verificar.py` | `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e` |
| `packets/recuperacion/gate0_receipt.json` | `e6d55f33d9c9d6b2afecb49be235686d2a891b21a0a5d6ef990469c662155306` |
| `packets/distancia/informe.md` | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| `packets/recupera_lean/informe.md` | `6d8b8ea2aedaca678f8556d0b7297bd91d09396b56a6d4e6d1df351ef23b992c` |
| `packets/global/logaritmica.md` | `dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390` |
| `packets/penalizacion_lean/informe.md` | `3a009449ea79fac9610130c45514d156d91252825a067fcef67b9252c93534fa` |
| `packets/poisson_minimo/informe.md` §1 y §5 | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `packets/adversaria/informe.md` §1 | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |
| `packets/soporte_critico/alcance.md` | `081045f353743a51bb0d37ae55d07373f83fb16319430f0b2daf956f3210af41` |
| `packets/soporte_critico/informe.md` §6 | `8f9f72932fe03030b313ce84c184f164663a51807f5cc942c5e13ed23e602598` |
| `reviews/puntuacion/informe.md` | `4071ee622e6eafa637e47b713f0dbc628e194d59fe828a4bd59073c56182830d` |
| `reviews/penalizacion/dictamen.md` | `a1ffc694d86722d4383eed34436ec5592ca059ea686475b5859ad53b0a87345e` |
| `reviews/penalizacion/precision.md` | `f37bd34a2e82dbd997487dea1dc15785a21b6da0fd97bcea73a70a37822d196c` |
| `reviews/precios_comunes/control.py` | `b32a3bb9fd91e49520e431a41161e838e24c480c50556619a272efc5c8d3dc17` |

### Ejecuciones y alcance

En Python 3.12.14 y Git 2.56.1, sin remoto, los cuatro programas dieron `CONTROL_OK` y salida 0. Cada `--self-test` dio `VIOLATION:` en la salida ordinaria y código 10. Los modos normal y `-O` produjeron las mismas salidas byte a byte. En los programas de autor, el SHA-256 de la salida positiva coincide con el de cada recibo.

| Programa | SHA-256 de la salida positiva |
|---|---|
| B-197 | `a8ace54633d6392ba9f2917ae7d466895b8942ff0bfd52b88b70f834fb72a9e4` |
| B-190 | `f228e7ee729f7bc03cf3fc5c99d7c634f5c31d969ff914f02a360b4a6fca0b40` |
| B-199 | `9a3a2f4dbe48de28339738bbed5b60a6c8c4c2b1b9ea4c6a8d8102cb75273d8c` |
| Esta revisión | `ce292915c17d0da824698af04a3889ae33a18ec9120fef292998175accdd2055` |

B-197 reproduce 10.951 configuraciones y la violación al rebajar el factor. B-190 recorre 1.001 perfiles y falla al cambiar el desplazamiento del potencial. B-199 reproduce los tres precios, 264 parejas de símbolos, 3.045 pruebas de estabilidad, 1.283 leyes, cuatro comparaciones modulares y el ascenso de la primera regla en siete pasos hasta $6/239$. La falsación de (7) da $0<4/45$. Esos ensayos de B-199 no recorren el barrido de la segunda regla.

El [programa de revisión](control.py) usa solo la biblioteca estándar, sin importar los programas revisados. En el modelo etiquetado recorre pares de subconjuntos disjuntos en diez primos, con 6.333 soportes finales antes de distribuir el relleno, 180 parejas de símbolos señalados, sus complementos y las derivadas del modelo. Reproduce los 1.548 casos finitos, las 189 colas por diferencias, los 17 polinomios de estabilidad en cada versión y 3.840 aplicaciones de la cota de producto.

En $n=169$, $P=(7,11,13)$, $D_p=85\bmod p$ y $\delta=1/1000$, se tiene $Q^2=n$, $s<1/3$ y $w=4/169<(14s/27)^2$. El control usa listas de longitud 78.456.795.755 mediante multiplicidades. Verifica las consultas en todos los residuos. En tres primos la penalización esperada es $h_2 e_2+(h_3-2h_2)e_3$, donde $e_j$ son las funciones simétricas elementales de los tres parámetros. Tras excluir las anclas, $\phi$ se usa en $[0,1]$. El potencial sobre cualquier segmento tiene grado a lo sumo tres. En la parada comparé la derivada hacia $D$ por el gradiente, por los cuatro valores equiespaciados del polinomio y por enumeración de los perfiles completos del soporte. También comprobé el redondeo por las medias condicionadas de esos perfiles.

La primera regla hizo cinco actualizaciones y terminó en $4/169$. En la segunda se recorrieron los 170 índices, reutilizando la salida cuando $\lambda$ se repetía. Hubo diez parámetros distintos y ganó el índice cero con $4/169$. El fallo anunciado en (8) devuelve `VIOLATION: momento de las discrepancias con redondeo 41/4912 2123565997/271093481392`, SHA-256 de salida `4d8de357b64297a4596e42ecd73f559f1b04a963cc0cbbfa59fd887036775c7f`. Los ejemplos no prueban concentración, separación asintótica ni enumeración exhaustiva de palabras.

Comandos reproducibles desde la raíz de la copia, observando por separado el retorno de cada ejecución.

~~~sh
git status --short
git remote -v
git rev-parse HEAD main
f=research/reviews/precios_comunes/control.py
for script in research/packets/{penalizacion,recuperacion,comun_precio}/verificar.py "$f"
do
  python3 -B "$script"
  python3 -B "$script" --self-test
  python3 -B -O "$script"
  python3 -B -O "$script" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/{penalizacion,recuperacion,comun_precio}/verificar.py "$f"
for path in research/packets/{penalizacion,recuperacion,comun_precio}
do
  python3 -B tools/verification/packet_gate.py check-receipt --script "$path/verificar.py" --receipt "$path/gate0_receipt.json"
done
git diff --check
git diff --no-index --check /dev/null "$f"
git diff --no-index --check /dev/null research/reviews/precios_comunes/informe.md
python3 -B tools/check_public.py
~~~

El control estático y los tres recibos dieron cero errores y cero avisos. `git diff --check` terminó en 0. Las dos comparaciones con `/dev/null` terminaron en 1 por los archivos nuevos y no dieron diagnósticos de espacios. `check_public.py` informó de 1.928 archivos, 370 módulos, 187 lemas y objetivos, 60 investigaciones y 4 reservas, con control local correcto. Al comparar con `main` en `5cf812360920b9019d026c50c42cb8ba731ad2bb` (45/6/74), las fuentes mencionadas y la reserva seguían intactas. La aceptación posterior de B-198 se refiere al factor anterior y su margen condicional. Estos cálculos corresponden a la copia de revisión 42/6/73.

**Siguiente ensayo.** Someter (B) a una lectura independiente, en particular la interpolación por diferencias en $d=2,3$ y el redondeo de $i$. En el criterio aditivo el primer valor de (9b) domina por un margen estrecho. Para rebajarlo conviene examinar si con $t\to0$, $w\to w_0$ y el primer precio pueden tender simultáneamente a cero los residuos de (5), (7) y del techo de $E[g(d)v]$. Aun mejorando otra vez el factor, el paso pendiente para el 688 es la separación uniforme de las salidas.
