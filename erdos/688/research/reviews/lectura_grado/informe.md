# B-288 · Dictamen independiente sobre los saltos de altura y la concentración

Revisor de IA `lectura_grado` de la producción `grado_frec` del orquestador. Lote 163, 27 de diciembre de 2026 UTC. Base `d81cecd92c0b5445c342c4827d6b94930736cb64`, copia `a2e8df986dc967f176ebedc11bd4af46c1ecf976`, versiones 104/13/211. Fuente principal [informe de autor](../../packets/grado_frec/informe.md) y [control de autor](../../packets/grado_frec/verificar.py).

**Pregunta de revisión.** Para pesos no crecientes de denominadores, y separadamente para perfiles fijos continuos por la derecha y con límites izquierdos, ¿se obtiene exactamente la mitad del salto en las cinco pruebas de (4) y en la ampliación (25) bajo sus hipótesis? ¿Se conserva el orden de los límites en el paso de (8) al #688? Ensayo inicial con una portadora cuyo denominador comparte solo algunos primos con la malla, y con frecuencias sin centro en la lista. Un contraejemplo sería una pérdida duplicada al cortar en tramos, un orden adicional en (18), o una traslación sin mayorante común en (28). Cierro la lectura al reconstruir el resultado con sus restricciones o localizar el primer paso inválido, dejando aparte las extensiones.

**Dictamen favorable como prueba escrita de (1)–(30) con los dominios que preciso a continuación.** Se obtiene $U=\Delta/2$ en las cinco pruebas y en (25) con su perfil fijo, con $\Delta$ definido en §1. No encontré un paso falso en esos dominios. Recomiendo conservar juntas la clasificación y sus restricciones. En particular, la igualdad de (4) no se ha probado para las dos pruebas libres de (5) salvo el caso de salto máximo. El punto de (8) es una condición necesaria si la pérdida tiende a cero. No se demuestra la desigualdad estricta que permitiría mejorar $1/e$. Los anexos A–C de esta lectura son propuestas nuevas del revisor, pendientes de otra lectura y ajenas al dictamen.

| Punto | Precisión de alcance |
|---|---|
| (4) | Los dos modelos exactos admiten cualquier $b>0$. En los tres efectivos se fija $0<\eta<\alpha-2b$, $\alpha<1$. El conjunto se elige con la entrada. La densidad decrece después del límite superior en $n$. |
| (5) | Norma máxima $1/2$, energía $1/4$ si el salto es uno. En el intervalo con indicadoras son $1/4$ y $1/16$, respectivamente. La prueba 4 acota el período de la modulación. El ejemplo real general de la 5 usa un período de entrada más largo. |
| (8) | Solo se requiere el criterio matricial con las circulantes de las clases y una proyección concreta. El grado que define $H$ se toma en las dos franjas. Con un conjunto mayor hay que justificar de nuevo el coste de la diagonal. |
| (9)–(14) | La tabla de potencias aproxima en todos los enteros. Al construir el símbolo en el círculo se usa el soporte del paso intermedio. El error del salto se paga en todo el intervalo antes del corte por tramos. |
| (21)–(29) | Perfil fijo, continuo por la derecha y con límites izquierdos. (25) conserva (23), incluido su coste con multiplicidades, y (24) con constantes fijas. El radio de (29) es único para todos los períodos. |
| (30) y relevo | (30) vale sin (24). La matriz ortogonal propuesta solo daría una obstrucción libre si se hallasen las frecuencias y las alturas a todos los tamaños necesarios. |

## 1. Normalizaciones, modelos y relación con el problema

Escribo $e(t)=\exp(2\pi i t)$, $\|t\|$ para distancia al entero, $d(t)$ para el orden de un racional módulo uno, $d(0)=1$. Sea $0\le W_n(q)\le1$ nulo para $q>n^b$, $b>0$ fijo. En el primer teorema es no creciente y
$$
 \Omega_n(\delta)=\sup_{2\le q\le q'\le q^{1+\delta}}
     (W_n(q)-W_n(q')),\qquad
 \omega=\inf_{\delta>0}\limsup_n\Omega_n(\delta).
$$
Los índices son enteros. El segundo teorema usa $W_n(q)=F(\log_n q)$, con $F:[0,\infty)\to[0,1]$ fijo, continuo por la derecha, con límites izquierdos y nulo para $t>b$. Entonces $F(b)=0$. Se sustituye $\omega$ por $\omega_F=\sup_{t>0}|F(t)-F(t-)|$, que ve también los ascensos. Uso $\Delta$ para la cantidad que corresponda.

En cada modelo $U=\inf_{0<h<1}\limsup_n U_n(h)$, donde $U_n(h)$ es el supremo de la norma dos de la salida restringida. Los grupos usan promedio y las matrices usan suma de cuadrados dividida por la dimensión $d$ antes de sacar la raíz. En la recta el divisor es $n$, incluso para un solo sitio. La energía límite es el cuadrado de $U$ por monotonía y continuidad.

1. En $\mathbb Z/Q$, $Q$ arbitrario, se aplica a una función de módulo $\le1$ la tabla de Fourier $W_n(d(\lambda+l/Q))$ con $\lambda$ racional, y se mide en $\le hQ$ sitios.
2. En tamaño $d$ arbitrario se multiplica entrada a entrada una contracción $X$ por $W_n(d(\xi_i-\zeta_j))$ con listas racionales. Se mide $\|PY\|_{2,d}$ para la salida $Y$ y una proyección ortogonal $P$ de rango $\le hd$. En base propia de $YY^*$ los pesos de $\operatorname{tr}(PYY^*)$ están entre cero y uno y suman el rango entero, de modo que sirven los $\lfloor hd\rfloor$ mayores valores singulares al cuadrado. Se permiten repeticiones.

En 3–5 fijo $2b<\alpha<1$, $0<\eta<\alpha-2b$, $N=\lfloor n^\alpha\rfloor$, $I=[1,n]$ y $J=[N,n+1-N]$ en enteros. En el círculo se usa
$$
 m(\theta)=\sum_{d(\lambda)\le n^b}W_n(d(\lambda))F_N(\theta-\lambda),
 \qquad F_N(t)=N^{-2}\Big|\sum_{j=1}^N e(jt)\Big|^2
$$
contando cada fracción una vez. Su convolución $T$ tiene radio $N-1$ por diferencias de índices. Las entradas se extienden por cero fuera de $I$.

3. Producto matricial de Schur por $m(\xi_i-\zeta_j)$ como en 2, con todas las diferencias en $\xi+Q^{-1}\mathbb Z$ módulo uno, $\xi$ real y $1\le Q\le n^\eta$ entero.
4. En $I$ se usa $f(x)=e(\xi x)g(x\bmod Q)$, $|g|\le1$, con el mismo presupuesto de $Q$. Se mide $Tf$ en $E\subset J$, $|E|\le hn$.
5. Se usa $|f|\le1_I$. Para una partición de $I$ en tramos consecutivos $I_l$ de longitud $L_l\ge N$, se exige que $E\subset J$ quede en cada tramo dentro de clases $B_l$ módulo $Q_l\le n^\eta$, con $\sum_l L_l |B_l|/Q_l\le hn$. Así $|E|\le hn(1+n^\eta/N)$ por redondeo.

Si se quita la malla en 3, o la restricción de entrada en 4, se obtiene $\Delta/2\le U\le1/2$. En efecto, con una lista de denominadores $\le D$ la separación es $\ge D^{-2}$. Quitando un centro más próximo, la distancia del restante de índice $j\ge1$ es al menos $j/(2D^2)$ por empaquetamiento circular. La cota geométrica $F_N(t)\le\min(1,(2N\|t\|)^{-2})$ da suma restante $O(D^4/N^2)$, luego $0\le m\le1+o(1)$ para $D=n^b$. Al restar $1/2$ el resto cuesta $\le1/2+o(1)$ por Plancherel o por suma de cuadrados y $\|X\|_{2,d}\le1$. El término constante cuesta $\sqrt h/2$ porque $\operatorname{tr}(PXX^*)\le\operatorname{tr}P$. Si $f=1_A$ se escribe $2f=1_I+f_\pm$ con $f_\pm=\pm1$ en $I$. En $J$, $T1_I=m(0)$, que cuesta $O(\sqrt h)$. Las minoraciones se justifican en §4.

**Circulantes.** Para la Fourier unitaria $U_d=(d^{-1/2}e(-ij/d))_{i,j}$, tomando $i$ como índice de frecuencia y $j$ de posición, la matriz $X=U_d\operatorname{diag}(f)U_d^*$ tiene entrada $(i,k)$ igual a $d^{-1}\sum_j f(j)e(-(i-k)j/d)$. El producto por la tabla de las diferencias $m((i-k)/d)$ equivale a sustituir $f$ por la convolución cíclica con el núcleo periodizado. Con $P=U_d\operatorname{diag}(1_E)U_d^*$ se obtiene el cuadrado $\sum_E|Tf|^2/d$ en los sitios sin envolvimiento. Para $d=n$ lo son ambos extremos de $J$ y todo su interior. Para $d=2n$ lo es $I$ tras prolongar por cero y la norma queda dividida por $\sqrt2$. Del mismo modo la prueba 1 entra en 2 usando listas $\lambda+i/Q$ y $j/Q$.

## 2. Reconstrucción de (7), (8) y (30)

Sean $1/e<u<v<b<c<d_0<\alpha/2<1/2$, $A,C$ los conjuntos completos de primos de $(n^u,n^v]$ y $(n^c,n^{d_0}]$. Basta exigir $0\le W_n\le1$, su soporte de §1 y $W_n(p)=1$ para $p\in A$. Para una clase $X_p$ por primo escribo $D_B=\sum_{p\in B}X_p$, $s_B=\sum_{p\in B}1/p$, $D=D_{A\cup C}$, $H=\{D\ge2\}\cap I$, $w=n^{-1}\sum_I(D-1)_+$. Entonces $|H|\le nw$ y $\sum_H D\le2nw$.

Los insumos sobre primos se obtienen directamente. Los primos de $(l,2l]$ dividen $\binom{2l}l\le4^l$ para $l$ entero. La suma diádica da $\sum_{p\le x}\log p=O(x)$ y separar en $\sqrt x$ da $\pi(x)=O(x/\log x)$. En $\log(\lfloor x\rfloor!)$ el redondeo de los cocientes por primos cuesta $O(x)$ y todas las potencias superiores juntas $O(x\sum_{m\ge2}\log m/m^2)$. Comparar con la integral da $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Por partes con $1/\log x$, la masa en $(n^a,n^{a'}]$ es $\log(a'/a)+O_a(1/\log n)$ para exponentes fijos $0<a<a'$. Así $a_n=\min(s_A,s_C)$ tiene límite $a>0$.

En todo subintervalo $J'\subset I$ y para $|\beta_p|\le1$ reales se cumple
$$
 \left|\frac1n\sum_{J'\cap H}\left(\sum\beta_p X_p\right)^2
   -\frac{|J'|}{n}\left(\sum\frac{\beta_p}p\right)^2\right|
 \le 2w+\frac{|A\cup C|^2}{n}+\sum_{p\in A\cup C}p^{-2}.
$$
En efecto, cada producto de índices distintos ya se anula fuera de $H$ y se cuenta con error $\le1$ en $J'$ por el resto chino. Para la diagonal real uso $\sum_H D$, y para la repuesta en el principal uso $\sum p^{-2}=O(n^{-u})$. Es (7). La cuenta requiere que $H$ contenga todos esos cruces y que su coste diagonal sea pequeño.

Si $w\to0$, aplico la fórmula a $f_0=a_n(D_A/s_A-D_C/s_C)$, cuyo promedio periódico formal es cero. Así $\|f_0-f\|_{2,I}=o(1)$ para $f=1_{I\setminus H}f_0$ y $|f|\le1_I$. En $J$ se pueden usar las clases completas para aplicar $T$ a $f_0 1_I$. La frecuencia cero se cancela exactamente. En $l/p$ con $0<l<p$, el peso es $1+O(n^{4d_0}/N^2)$ para $p\in A$, $O(n^{4d_0}/N^2)$ para $p\in C$, por separación al añadir esos puntos. Para pasar a la norma, las ondas tienen coeficientes de módulo $\le1/p$ y suma de cuadrados $\le s_A+s_C$. La matriz de Gram de la síntesis, promediada en $I$, tiene suma fuera de la diagonal por fila $O(n^{2d_0-1}\log n)$ por la suma geométrica, ordenando las distancias. La desigualdad $2|uv|\le |u|^2+|v|^2$ da coste $o(1)$ para la síntesis del error. Plancherel paga el recorte de $f_0$. Queda
$$
 \|Tf-a_n(D_A/s_A-1)\|_{2,J}=o(1),\qquad \|Tf\|_{2,H\cap J}=a+o(1).
$$
La última igualdad usa (7) con $J'=J$, $\beta=1_A$, $|J|/n\to1$ y $|H|/n\to0$. Todos los errores son uniformes en la elección de las clases.

Por tanto $U<a$ en cualquiera de las versiones libres, o la misma cota para las circulantes y proyecciones concretas, excluiría cualquier subsucesión con $w\to0$. Para cada $h>0$ fijo esas proyecciones tendrían rango $\le hn$ finalmente. Se obtendría $w\ge\epsilon>0$ para todas las elecciones y todo $n$ grande. En el corte $c_*=\exp(-1-\epsilon/2)$ se dispone de las dos franjas y la capacidad total por sitio es $\le-\log c_*+o(1)$, incluido el redondeo $\pi(n)/n$. Al agregar clases el exceso no decrece. Por tanto quedarían al menos $(\epsilon/2-o(1))n$ huecos. Por inclusión tampoco se cubriría a un corte mayor, así que $\limsup\varepsilon_n\le c_*$. Además, si se cubre salvo $o(n)$ huecos con todos los primos de un corte tendente a $1/e$, el mismo balance da exceso total $o(n)$ y fuerza $w=o(1)$ en las dos franjas. La implicación es condicional. En particular $2a\le\log(e/2)$ y el salto unidad no da el criterio libre.

**Prueba de (30).** Para cada tramo de longitud $L$ y cada pareja $(Q,B)$ permitida con $Q\le n^\eta$, $Q$ es coprimo con los primos de $A$ por $\eta<1-2/e<u$. En una clase módulo $Q$ se cuentan las diagonales por $L/(Qp)+1$ y los pares ordenados por $L/(Qpp')+1$. Tras multiplicar por $|B|$, se obtiene a lo sumo
$$
 L\frac{|B|}{Q}\left(s_A+s_A^2+\frac{Q|A|^2}{L}\right)
$$
para la suma de $D_A^2$. Sumar y dividir por $n$ da (30) también en la unión de (23), sin (24), porque $\eta+2v<\alpha$. En particular $H\cap J$ no tendría tal recubrimiento con coste $o(n)$ bajo la hipótesis $w\to0$, pues su masa de $D_A^2/n$ tiende a $\log^2(v/u)>0$. No se deduce con esto una contradicción para las clases libres.

## 3. Cota superior restringida y lugar exacto de cada error

### 3.1. De los enteros a una suma de potencias

Fijo $\epsilon>0$. En el intervalo elijo $b'>b$ con $\eta+2b'<\alpha$. En los dos modelos exactos basta cualquier $b'>b$. Para pesos decrecientes elijo $\delta>0$ con $b(1+\delta)<b'$ y $\Omega_n(\delta)\le\omega+\epsilon$ finalmente. Es posible por el orden del límite y la monotonía de $\Omega_n$ en $\delta$.

Sea $d_m=W_n(m)-W_n(m+1)$. Entonces $W_n=\sum_m d_m1_{q\le m}$ y $\sum d_m\le1$. En la escala $x_q=\log\log q$ para $q\ge2$, el salto $m$ queda entre los enteros de coordenadas $x_m,x_{m+1}$. Para $m\ge M\ge2$ interpolo por una rampa lineal de centro $z_m=(x_m+x_{m+1})/2$, extremos $z_m\pm l$ y valores uno y cero. Escojo $l>0$ y después $M$ con
$$
 2l+\sup_{m\ge M}(x_{m+1}-x_m)<\log(1+\delta).
$$
En $q=1$ doy valor uno a cada escalón, y para $m<M$ lo conservo exacto. En un entero $q\ge2$ los índices que cambian están en un intervalo $[a,c]$ de centros a distancia $<l$. Si no es vacío, $x_{c+1}-x_a<\log(1+\delta)$ por las dos medias separaciones extremas. El coste es $\le\frac12\sum_{m=a}^c d_m\le(\omega+\epsilon)/2$, ya que cada cambio individual es a lo sumo medio salto. La suma resultante $V_n$ está en $[0,1]$ y queda nula para $q>n^{b'}$. En efecto $z_m+l\le x_m+\log(1+\delta)$ para toda rampa.

La rampa es una función continua fija de $q^{-\exp(-z_m)}$ en $[0,1]$, pues $\log(-\log(q^{-\exp(-z_m)}))=x_q-z_m$ y los dos extremos se completan con los valores constantes. Los escalones pequeños se interpolan linealmente en $1/q$. Aproximo esas finitísimas funciones por polinomios con error $\le\epsilon/2$. Basta el promedio de Bernstein de grado $m$ por continuidad uniforme y varianza $\le1/(4m)$. Al desarrollar, la suma ponderada por $d_m$ cumple
$$
 P_n(q)=\sum_j a_j q^{-t_j},\qquad t_j\ge0,\quad
 \sum_j|a_j|\le C_\epsilon,\quad
 \sup_{q\ge1}|P_n(q)-V_n(q)|\le\epsilon/2.
$$
La suma de módulos está acotada por el máximo de las sumas de módulos de los polinomios fijos. El número de exponentes y los exponentes mismos pueden variar. El supremo es sobre enteros, incluidos los que exceden el soporte. Esta última condición evita un error en las entradas ausentes de (13).

Los ejemplos de (1) respetan esta escala. Un corte fijo en un entero acotado queda invisible para $\delta$ pequeño. En un corte $X_n\to\infty$ se comparan $\lfloor X_n\rfloor$ y su sucesor. Para una transición entre $n^{c-\epsilon_n}$ y $n^{c+\epsilon_n}$ con $c>0$ y $\epsilon_n\to0$, se toma el suelo del primero y el suelo más uno del segundo. En ambos casos la razón de logaritmos tiende a uno y un descenso unitario da $\omega=1$. En la transición lineal de $X_n^\lambda$ a $X_n$ el cambio es $\le\delta/(1-\lambda)$ cuando $q\le X_n$, incluso si $\log X_n=o(\log n)$. Para un perfil fijo continuo se puede aproximar directamente $F(-\log x)$, completado por cero en $x=0$.

**Perfiles con saltos de ambos signos.** Una función $F$ del §1 se aproxima en supremo con error $\epsilon$ por un escalonado finito $G$ en intervalos $[a,c)$ con el valor $F(a)$, y cero desde $b$. En efecto, el supremo alcanzable por particiones finitas de oscilación $\le\epsilon$ es positivo por continuidad a derecha en cero. El límite izquierdo permite alcanzarlo añadiendo un último intervalo abierto en su extremo superior. La continuidad a derecha permite avanzar salvo en $b$. Se obtiene $|G(t)-G(t-)|\le\omega_F+2\epsilon$ también en $b$. Prolongo $G$ por la izquierda de cero con la constante inicial y convoluciono en el exponente con una densidad par positiva de soporte tan corto que cada punto vea como máximo un salto y las transiciones queden dentro de $(0,b')$. En el salto mismo la masa del lado opuesto es $1/2$. Así
$$
 0\le V\le1,\quad V=0\text{ desde }b',\quad
 \|V-F\|_\infty\le\omega_F/2+2\epsilon .
$$
Con $V_n(q)=V(\log_n q)$ se aproxima $V(-\log x)$ como antes. En esta versión la continuidad a la derecha determina el peso en la altura exacta del salto.

### 3.2. Contracciones y mallas

Para $p^a$ la media espacial uniforme en los múltiplos de $p^i$ conserva exactamente los caracteres de orden divisor de $p^i$. Al ponderarla por $r^i-r^{i+1}$ para $i<a$ y $r^a$ en $i=a$, $r=p^{-t}$, se obtiene una probabilidad con transformada $p^{-jt}$ en el orden $p^j$. Por producto en coordenadas chinas se obtiene $\nu_{Q,t}$ con transformada $d(l/Q)^{-t}$, también para $Q=1$ y $t=0$. Uso la transformada sin divisor para medidas. Si $Q\mid L$, la proyección espacial de $\nu_{L,t}$ es $\nu_{Q,t}$ por los coeficientes de Fourier. Para un múltiplo común $L$ de $Q,d(\lambda)$ proyecto $e(-\lambda x)\nu_{L,t}(x)$. El núcleo de la tabla trasladada está dominado en **cada** residuo por $\nu_{Q,t}$, independientemente de $\lambda$. Para $P_n$ sirve $\rho_Q=\sum|a_j|\nu_{Q,t_j}$ de masa $\le C_\epsilon$.

En 1 esta parte paga $C_\epsilon\sqrt h$. En 2, con $L$ común a las listas, cada potencia promedia las matrices $\operatorname{diag}(e(-x\xi_i))X\operatorname{diag}(e(x\zeta_j))$ por $\nu_{L,t}$. La norma de operador del aproximante es $\le C_\epsilon$ y el rango da el mismo coste. El error uniforme de tabla se paga por Parseval en 1 y por $\|X\|_{2,d}\le1$ en 2. Resulta $U\le\Delta/2$ al tomar los límites de §1 y después $\epsilon\downarrow0$.

Para 3–5 formo $m^V$ con $V_n$ hasta $D=n^{b'}$. Por la misma separación de §1,
$$
 \|m-m^V\|_\infty\le(\Delta/2+2\epsilon)(1+O(D^4/N^2)).
$$
El coste se paga **una vez en todo el intervalo** o en toda la matriz. No extiendo una suma de picos con $P_n$ a una lista infinita de racionales. El polinomio se usará solo en las tablas de una malla.

Proyecto la lista completa de centros módulo $1/Q$. Dos clases distintas distan al menos $1/(QD^2)$ al llevar la diferencia a denominador común. Ajusto una fracción de la clase más próxima por un múltiplo de $1/Q$, obteniendo $\lambda$ y $\delta'=\xi-\lambda$ con $\|\delta'\|\le1/(2Q)$. En toda la malla,
$$
 m^V(\xi+j/Q)=F_N(\delta')V_n(d(\lambda+j/Q))
                   +O((QD^2/N)^2).
$$
Otro centro de la clase elegida dista $\ge1/(2Q)$ y uno de otra clase $\ge1/(2QD^2)$ por el triángulo, aun en empate. Quito el primer centro restante por esa cota y sumo los demás por separación ordinaria. Si falta el centro ajustado se tiene $d(\lambda+j/Q)>D$ y su peso es cero. El error es $o(1)$ uniforme. La elección es medible por una regla fija en empates.

En 3, restando una misma fila y una misma columna se escriben todas las diferencias como $\xi+(r_i-s_j)/Q$. Para el principal se aplica 2 con $\lambda+r_i/Q,s_j/Q$ y un escalar entre cero y uno. En 4, desarrollar $g$ en su serie de Fourier da la tabla anterior modulada por $e(\xi x)$ sin borde en $J$. El paso del grupo al intervalo multiplica el error de norma por $\le\sqrt{1+Q/n}$, contando visitas por residuo. Se paga $C_\epsilon\sqrt h$ por la parte de $P_n$ y $O(\epsilon)+o(1)$ adicional en ambos modelos.

### 3.3. El corte en tramos

En cada fibra $\xi+j/Q$, $0\le\xi<1/Q$, tomo la tabla anterior con $P_n$ y sin el resto. Su operador $R_Q$ en la recta difiere del de $m^V$ en norma dos por $\le\epsilon/2+o(1)$ y satisface
$$
 V_{R_Qg}\le\rho_Q*V_g,\qquad V_g(y)=\left(\sum_z |g(y+Qz)|^2\right)^{1/2}.
$$
En efecto, para cada $\theta\in[0,1)$ la transformada en $y$ de $\sum_z g(y+Qz)e(-\theta(y/Q+z))$ da $\widehat g((\theta+j)/Q)$. En esa fibra el núcleo se domina por $\rho_Q$. La norma $L^2(d\theta)$ del vector en cada coordenada es $V_g(y)$ por Parseval. Aplico el triángulo, primero a las traslaciones y después en $\theta$. La identidad de las fibras pasa de soporte finito a $\ell^2$ por densidad. Una cota de masa por fibra sin el mayorante puntual común no daría esta inferencia.

Para cada $I_l$ recorto la entrada al ampliado de longitud $M_l=L_l+2N$. La salida de $m^V$ es la misma en $I_l$ porque su radio sigue siendo $N-1$. Solo ahora aplico $R_{Q_l}$ a la entrada cortada. En ese tramo el error sin normalizar es $\le(\epsilon/2+o(1))\sqrt{M_l}$ y la parte aproximada cuesta $\le C_\epsilon\sqrt{|B_l|(1+M_l/Q_l)}$. La suma de $M_l$ es $\le3n$. El triángulo en las normas de los tramos da
$$
 \|Tf\|_{2,E}\le(\Delta/2+2\epsilon)(1+o(1))+
       \sqrt3\,(\epsilon/2+o(1))+C_\epsilon\sqrt{(3+n^\eta/N)h}.
$$
La pérdida por el salto no lleva el factor $\sqrt3$. Se toma primero el límite superior en $n$, después $h\downarrow0$ y finalmente $\epsilon\downarrow0$. Esto prueba la cota superior de 5.

## 4. Falsación de una cota menor y precisión sobre entradas reales

Si $\omega>0$, fijo una subsucesión con $2\le q<q'$, $q\to\infty$, $\log q'/\log q\to1$ y $W_n(q)-W_n(q')\to\omega$. Para ello tomo $\delta\downarrow0$, aproximando el límite superior de cada $\Omega_n(\delta)$ en tamaños crecientes. La positividad permite $q\le n^b$ y la condición entre enteros obliga a $q\to\infty$. Para perfiles fijos elijo un salto en $t>0$, necesariamente $t\le b$, y tomo los enteros
$$
 q=\lfloor n^t e^{-\sqrt{\log n}}\rfloor,\qquad
 q'=\lceil n^t e^{\sqrt{\log n}}\rceil .
$$
En este caso no hace falta subsucesión.

Fijo $r\ge2$ y $k=2^r-1$. Sea $R=\max(\log(2q),(q'/q)^4)=q^{o(1)}\to\infty$. La masa recíproca en $[R,R^{11/10}]$ tiende a $\log(11/10)>0$ por §2. Elijo $k$ primos distintos $p_i$ allí, todos impares para tamaños grandes. Sea $M=\prod p_i^2=q^{o(1)}$. Existe una potencia de dos $L$ tal que $B=LM\in[qR^{8/5},2qR^{8/5})$ por redondeo hacia arriba entre potencias consecutivas. $L\to\infty$ y, con $B_i=B/p_i^2$,
$$
 B_i<2qR^{-2/5}<q,\qquad p_iB_i\ge q R^{1/2}>q',\qquad B\le n^{b+o(1)} .
$$
En particular, en el caso monótono $\liminf (W_n(B_i)-W_n(p_iB_i))\ge\omega$ en la subsucesión. En el caso fijo se acercan a $t$ los dos exponentes por lados opuestos, y las diferencias tienden a $F(t-)-F(t)$. La estimación funciona con muchos índices porque $k$ se fija antes de elegir $n$.

En $x\bmod M$ uniforme, por resto chino son independientes todos los dígitos $y_i,z_i$ definidos por $x=y_i+p_i z_i\bmod p_i^2$, $0\le y_i,z_i<p_i$. Pongo $b_i=1_{2y_i<p_i}$ y elijo $\sigma_i(z_i)$ con igual número de signos de cada tipo y un cero. Enumero los no nulos $h_i\in\mathbb F_2^r$ y escribo
$$
 S=\sum b_i h_i,\quad E_0=\{S=0\},\quad f_i=1_{\{S=h_i\}},
 \quad \chi_i=\prod_{j\ne i}\sigma_j,\quad g=\sum_i\chi_i f_i .
$$
Los $f_i$ son disjuntos, $|g|\le1$ y $g$ se anula en $E_0$. Para $k$ fijo, la ley de los bits tiende a la uniforme. La aplicación lineal del síndrome es sobreyectiva porque contiene una base. Así $\mathbb P(E_0)\to1/(k+1)$. En $E_0$ se llega a $h_i$ cambiando el bit $i$, de modo que el promedio $\mathbb E_i f_i$ en $y_i$ es $1/2+O(1/p_i)$ en cada punto de $E_0$.

En la coordenada $j\ne i$ la media de $\chi_i f_i$ en $z_j$ para $y_j$ fijo es cero. Solo queda orden $p_j^2$ ya que los caracteres de orden divisor de $p_j$ ven únicamente $y_j$. En $i$ no se usa $z_i$, por lo que la media $\mathbb E_i f_i$ y su complemento tienen órdenes $1,p_i$, respectivamente. Modular por $1/L$ multiplica todos los órdenes por $L$ al ser coprimo con $M$. De aquí se recupera sin hipótesis sobre los pesos
$$
 Y=\sum_i\chi_i\left[W_n(p_iB_i) f_i+
    (W_n(B_i)-W_n(p_iB_i))\mathbb E_i f_i\right].
$$
Condicionando en todos los $y_i$, los productos $\chi_i\chi_j$ para $i\ne j$ promedian cero por los signos en $i,j$, y $\mathbb E(\chi_i^2\mid y)=\prod_{j\ne i}(1-1/p_j)$. En $E_0$ queda solo el término de diferencias. Para $D_*$ igual a $\omega$ o al módulo del salto elegido,
$$
 \liminf \mathbb E(1_{E_0}|Y|^2)\ \ge\ \frac{kD_*^2}{4(k+1)}
$$
en los tamaños elegidos. Elijo primero $h>0$ y cualquier $r$ con $2^{-r}<h$. Tras el límite en $n$ se puede tomar $r$ arbitrariamente grande manteniendo ese $h$. Luego se hace decrecer $h$ y en el caso fijo se toma el supremo de los saltos. El salto cero da la minoración trivial. Si cada tamaño admite una caída $\ge a-o(1)$ en la misma escala de (15), se obtiene el límite inferior correspondiente con $D_*=a$.

**Realidad y período.** En el grupo de orden $B$ tomo $c(x)=1$ en la primera mitad de los residuos módulo $L$, $-1$ en la segunda. Entonces $c(x+L/2)=-c(x)$ fuerza índices impares, todos de orden $L$. Por tanto la entrada real $cg$ sin portadora externa da $cY$, con la misma energía de prueba. Esto verifica 1 también con $\lambda=0$. En 2 la inserción circulante y la representación real de una matriz compleja mediante los bloques $(\Re X,-\Im X)$ y $(\Im X,\Re X)$ preservan la contracción, duplican la dimensión y el rango y conservan la norma normalizada. Las dos listas se repiten y los pesos son reales.

**Paso al intervalo.** Para $\theta$ de orden divisor de $B$, un centro distinto dista al menos $1/(Bn^b)$. Si falta el centro propio, su peso es cero. Así, quitando un primer centro ajeno por esa distancia y usando la separación en los restantes,
$$
 |m(\theta)-W_n(d(\theta))|\ll (Bn^b/N)^2+n^{4b}/N^2=o(1).
$$
Este error uniforme paga la norma dos por Parseval o suma de cuadrados, sin sumar módulos de coeficientes. En 3 uso listas $1/L+i/M$, $j/M$ con $M=n^{o(1)}$. En 4 uso $e(x/L)g(x)$ en $I$ y los sitios de $J$ con residuo en $E_0$. La salida ideal es $e(x/L)Y(x)$. En 5 la entrada real es $cg$, la salida ideal $cY$ y el conjunto de prueba sigue siendo de período $M$. Se aplica Parseval en $M$ o $B$ respectivamente. Para transferir la energía de cualquier tabla periódica no negativa de período $P$ a $J$, los factores respecto de la media del período quedan entre $|J|/n-P/n$ y $|J|/n+P/n$. Aquí $B=o(n)$ y esos factores tienden a uno. La entrada compleja de 4 con ese mismo objetivo satisface a la vez 4 y 5 con un tramo. Esta construcción no depende de la malla de tamaño $n$ de §2.

En 5 los ceros de $cg$ tienen proporción $\le1/(k+1)+o(1)+\sum_i1/p_i$. Rellenarlos por unos cuesta en norma de salida $\le(1+o(1))(1/(k+1)+o(1))^{1/2}$ para $k$ fijo. Al aumentar $k$ el coste desaparece. La indicadora de los unos divide la norma límite por dos según §1. La aplicación de este paso a 4 no está justificada en general.

**Contraejemplo a juntar los dos requisitos.** Si $e(\xi x)g(x\bmod Q)$ es real y no idénticamente nula en $I$, para $n\ge2Q$ hay dos sitios no nulos a distancia $Q$ en una misma clase. Su cociente $e(Q\xi)$ es real. La entrada sin truncar tiene entonces período $2Q$. Elijo $\eta<t\le b$ y $W_n(q)=1_{q\le n^t}$ en un régimen con $\eta<b$. Todos los órdenes de la entrada son $\le2n^\eta<n^t$ finalmente. La comparación anterior vale con $B=2Q$ por $\eta+b<\alpha$. En $J$ la salida difiere de la entrada en $o(1)$ en norma, uniformemente en todas esas elecciones, luego en 4 con entrada total real $U=0$ frente a $1/2$ en 4 sin esa restricción. Esto aclara por qué el texto de (4) separa las afirmaciones de realidad y portadora.

## 5. Reconstrucción de (23)–(29)

Mantengo las hipótesis del perfil fijo. En cada tramo se admiten **muchas** parejas $(Q,B)$, $Q\le n^\eta$, $B\subset\mathbb Z/Q$, cubriendo $E\cap I_l$ por su unión y con
$$
 \sum_l L_l\sum_{(Q,B)\text{ del tramo }l}|B|/Q\le hn.
$$
Para cada $Q=\prod p_i^{a_i}$ se exige $\sum_i v_i^\gamma\le C$ con $v_i=a_i u_i$, $u_i=\log_n p_i$, $0<\gamma<1$, $C>0$ fijos. El período $M$ de §4 lo cumple finalmente porque hay $k$ fijo y $v_i=o(1)$ para cada factor. Esto conserva la minoración aun si $C$ es pequeño.

**Suavizado.** Elijo $1<r<1/\gamma$ y un entero $m$ con $1+1/m\le r$. Para $\phi(t)=\exp(-t^{-m})$ en $t>0$, cero en el resto, se puede tomar un círculo complejo de radio $c_m t$ centrado en $t$ con $\Re z^{-m}\ge t^{-m}/2$, por continuidad tras dividir la variable por $t$. Cauchy da
$$
 |\phi^{(s)}(t)|\le s!(c_m t)^{-s}\exp(-t^{-m}/2).
$$
Cada derivada tiende a cero en cero y el máximo de $t^{-s}\exp(-t^{-m}/2)$ para $s\ge1$ es $(2s/(me))^{s/m}$. Por $s!\ge(s/e)^s$ resulta una cota $C_0 C_1^s(s!)^r$. El producto $\phi(1+t)\phi(1-t)$ la conserva al modificar las constantes por Leibniz, ya que $j!(s-j)!\le s!$. Normalizo y escalo ese producto para obtener la densidad de §3.1. Al derivar la convolución con $G$ se gana la misma cota para $\|V^{(s)}\|_\infty$ por la norma integral en soporte fijo.

**Diferencias mixtas.** Para la tabla trasladada de $V(\log_n d(\lambda+j/Q))$ descompongo el carácter de $\lambda$ y el de $j/Q$ en órdenes de potencias primas en un múltiplo común. Si el orden de la componente en $p_i$ de $\lambda$ supera $p_i^{a_i}$, no cambia al sumar el carácter de la malla. Esa coordenada y todos los primos exteriores aportan un sumando fijo $t_0$ al argumento de $V$. En las otras coordenadas se traslada el carácter y el orden local resultante es $p_i^{j_i}$, $0\le j_i\le a_i$.

Para $S$ un conjunto de coordenadas activas y $0\le b_i<a_i$ en $S$, el término de la expansión de Newton sobre los indicadores $\prod_{i\in S}1_{j_i\le b_i}$ tiene coeficiente
$$
 \sum_{T\subseteq S}(-1)^{|T|}V\left(x+\sum_{i\in T}u_i\right),
 \quad x=t_0+\sum_{i\text{ activa fuera de }S}v_i+\sum_{i\in S}b_i u_i .
$$
Aquí y en la suma se incluyen los dos extremos $\varnothing,S$. Basta telescopar una coordenada a la vez desde $a_i$. Repetir el teorema fundamental del cálculo da cota $\|V^{(|S|)}\|_\infty\prod_{i\in S}u_i$. Cada indicador tiene por núcleo una uniforme sobre múltiplos de $p_i^{b_i}$ multiplicada por un carácter de módulo uno. En todas las coordenadas restantes, incluso las inactivas, se usa una masa en cero. Sustituyo los coeficientes por sus cotas y las fases por uno y sumo sobre **todos** los subconjuntos de los primos de $Q$, estén activos o no. Resulta un mayorante puntual $\rho_Q$ único frente a toda $\lambda$.

La masa está acotada por $\sum_s \|V^{(s)}\|_\infty e_s(v)$, donde $e_s(v)=\sum_{|S|=s}\prod_{i\in S}v_i$ y $e_0=1$, al contar $a_i$ opciones de $b_i$. Por subaditividad de la potencia $\gamma$,
$$
 e_s(v)^\gamma\le e_s(v^\gamma)\le \frac{(\sum_i v_i^\gamma)^s}{s!}.
$$
Así la masa es $\le C_0\sum_{s\ge0}(C_1 C^{1/\gamma})^s(s!)^{r-1/\gamma}<\infty$ uniformemente, incluso si $Q=1$. No se puede deducir esta convergencia poniendo $\gamma=1$.

**Mismo operador para todos los períodos.** Para $D=n^{b'}$ con $\eta+2b'<\alpha$ conservo de cada pico en $m^V$ solo la distancia estrictamente menor que $R=1/(4n^\eta D^2)$. El símbolo resultante $m^*$ difiere de $m^V$ en supremo por
$$
 O((NR)^{-2}+D^4/N^2)=o(1).
$$
En cada malla módulo $1/Q$ la separación de las clases es $\ge4R$. Si alguna coordenada de la malla encuentra un centro a distancia $<R$, toda la malla usa el mismo ajuste $\lambda$ y el mismo desplazamiento. Un término ausente de la lista tiene peso nulo. Si no se alcanza ninguna distancia estrictamente inferior, toda la tabla es cero, también en el borde. Así la tabla recortada es exactamente la de (27) por un único escalar entre cero y uno, o es cero. Se obtiene (14) para el mismo operador $T^*$ a todos los $Q$ de (24).

El orden del corte es esencial. Primero pago (22) globalmente. Para cada tramo corto la entrada al ampliado usando el radio del núcleo de $m^V$ y pago la diferencia con $m^*$ **por tramo**, en total $o(1)$ por $\sum_l M_l\le3n$. Solo entonces cobro las energías de $T^*$ en todas las parejas. Con $C_2$ la cota anterior de las masas, el coste cuadrático dividido por $n$ es
$$
 \frac{C_2^2}{n}\sum_l\sum_{(Q,B)\text{ del tramo }l}
 |B|(1+M_l/Q)\le C_2^2(3+n^\eta/N)h .
$$
Los errores nunca se multiplican por el número de parejas. Los límites de §3.3 dan exactamente (25). Ni el operador recortado ni el de las tablas de potencias necesitan tener radio finito.

## 6. Relevo matricial y primer intento pendiente

Si $H_{ij}=\pm1$ y $HH^{\mathsf T}=dI$, entonces $X=H/\sqrt d$ es una contracción. Para $v=\mathbf 1/\sqrt d$ y $P=vv^*$ se cumple
$$
 \|PY\|_{2,d}\ge |v^*Yv|/\sqrt d
   =d^{-2}\left|\sum_{ij} H_{ij}m(\xi_i-\zeta_j)\right|.
$$
Si la tabla aproxima $1_{H_{ij}=+1}$ en supremo con error $\epsilon$, esto es al menos $1/2-1/(2\sqrt d)-\epsilon$ porque $|\sum H_{ij}|\le d^{3/2}$. Se verifica el factor del relevo. Basta una sucesión de tamaños $d\to\infty$ con $\epsilon\to0$, y para cada uno frecuencias admisibles en tamaños $n$ arbitrariamente grandes. La hipótesis se contradice con (4) en las tablas exactas y en mallas cortas para un perfil continuo fijo. Una tabla abstracta de ceros y unos no proporciona esas frecuencias.

Propongo como primer ensayo tomar la matriz de Walsh con índices binarios de longitud $r$ y signos $(-1)^{i\cdot j}$. Su primera fila y columna son positivas. Para error tendente a cero la condición positiva fuerza que cada diferencia de esas dos listas sea una fracción de peso tendente a uno más $o(1/N)$. En efecto (6) exige $F_N(t)\to1$, lo que obliga $N\|t\|\to0$ por la suma geométrica y el límite de $\sin(\pi y)/(\pi y)$. Escribiendo $a_i,b_j,c$ para las fracciones de la primera columna, primera fila y esquina, basta entonces empezar buscando los residuos de $a_i+b_j-c$ frente a la lista completa, exigiendo los aciertos y los rechazos **en la misma matriz**. Un error $o(1/N)$ al cambiar una diferencia conserva el valor del símbolo salvo $o(1)$, pues el pico propio tiene derivada $O(N)$ por su suma triangular y los demás son $o(1)$ por separación, o bien todos son $o(1)$ si no hay pico a distancia $O(1/N)$. Es un ensayo de existencia restringido a esos signos. El hecho de tener un denominador común para las fracciones redondeadas no permite transferir los pesos exactos, pues el error al sustituir fracciones distintas exige controlar también sus denominadores. Incluso una realización libre no sería el testigo de clases de (8).

## Anexo A · Entrada total real en 4

Propuesta del revisor, independiente del dictamen. Para $F$ fijo del §1, la prueba 4 con entrada **total** real, permitiendo portadora y tabla moduladora complejas, tiene
$$
 U_{\mathbb R,4}=\tfrac12\sup_{0<t\le\eta}|F(t)-F(t-)|.
$$
En esta variante se mantiene $Q\le n^\eta$. La fórmula no exige $Q=n^{o(1)}$.

Por el argumento final de §4 basta el período $2Q$. Sus frecuencias difieren de las tablas exactas en $o(1)$ por $2Qn^b/N=o(1)$ y $n^{2b}/N=o(1)$. Sustituyo $F$ desde $\eta$ por su valor $F(\eta)$ hasta $\eta+1$, y luego lo hago bajar linealmente a cero hasta $\eta+2$. El cambio en la tabla de órdenes $\le2Q$ es $o(1)$ por continuidad a derecha en $\eta$. La cota superior de 1 se aplica a este perfil nuevo. En efecto, en un conjunto $E$ de $\le hn$ sitios asigno a cada residuo de $2Q$ el número de visitas de $E$ dividido por $n$. Estas masas suman $\le h$ y cada una es $\le1/(2Q)+1/n$. La parte acotada de §3.2 paga $C_\epsilon\sqrt h$ y el error de norma dos paga a lo sumo su norma en el grupo por $\sqrt{1+2Q/n}$. Así no se presupone que los residuos visitados por $E$ sean escasos.

Para $t<\eta$ sirve la entrada $cg$ de §4, con período $B=n^{t+o(1)}\le n^\eta$. Para un salto exactamente en $\eta$ tomo $k$ fijo como en §4 y primos impares distintos $p_i$ entre $\log n$ y $(\log n)^{11/10}$. Ahora $M=\prod p_i$. Tomo una potencia de dos $L$ con $Q=LM\le n^\eta<2Q=B$ y defino $c$ de período $2L$ por signos opuestos en las dos mitades. Se tiene $c(x+Q)=-c(x)$ pues $M$ es impar.

Para cada $y_i=x\bmod p_i$ mantengo el bit de §4. Dentro de **cada** valor del bit reparto los signos $\sigma_i(y_i)$ en igual número de positivos y negativos, con un cero si hace falta. Condicionados a los bits, los signos son independientes, centrados y de segundo momento $1+O(1/p_i)$. Formo $S,E_0,g$ como en §4. En $\chi_i f_i$, cada coordenada $j\ne i$ promedia cero incluso si se fija el bit, por lo que su orden es $p_j$. La media en $i$ y su complemento tienen órdenes $1,p_i$. Multiplicar por $c$ da ahora órdenes $B/p_i$ y $B$. Son estrictamente menores y estrictamente mayores que $n^\eta$, respectivamente, y sus exponentes tienden a $\eta$. El cálculo condicionado de §4 da la misma minoración para este salto. La entrada real $cg$ cambia de signo por $Q$ y por ello $e(-x/(2Q))c(x)g(x)$ es una tabla de período $Q$. Es admisible en 4. El caso de borde muestra por qué se incluye $\eta$ en el supremo.

## Anexo B · Una condición más amplia para muchos períodos

Propuesta del revisor. En (25) se puede sustituir (24) por la siguiente condición para dos constantes fijas $C,\delta>0$ en todos los períodos. Se mantienen el presupuesto de (23) y $Q\le n^\eta$.
$$
 \sum_i v_i(\log(e/v_i))^{1+\delta}\le C,\qquad v_i=a_i\log_n p_i .
$$
En efecto $0<v_i\le\eta<1$, $\sum v_i\le\eta$. Sea $\sigma=1+\delta/2$. Uso en §3.1 una densidad par obtenida como convolución de uniformes centradas en intervalos de longitudes
$$
 l_j=c/(j(\log(j+2))^\sigma),\quad j\ge1 .
$$
La suma es finita y elijo $c>0$ para el soporte deseado. La suma de variables independientes de esas leyes converge absolutamente. Su ley tiene densidad continua al reservar las dos primeras cajas y convolucionar con la ley del resto. Para la derivada de orden $s$ se deriva una vez cada una de las $s$ primeras uniformes, lo que da una diferencia de masas de variación total $2/l_j$ en la coordenada $j$. El resto tiene otra vez densidad continua por dos cajas más. Esto se justifica directamente por la derivada de un promedio móvil de una función continua. Por tanto el suavizado de $G$ satisface
$$
 \|V^{(s)}\|_\infty\le\prod_{j=1}^s(2/l_j)
        \le (2/c)^s s!(\log(s+2))^{\sigma s}.
$$

En cualquier conjunto de $s$ índices, a lo sumo $\sqrt s$ de ellos tienen $v_i>s^{-1/2}$ por $\sum v_i<1$. Para los demás $\log(e/v_i)\ge1+(\log s)/2$. Para todo $s\ge1$ se obtiene
$$
 \prod_{i\in S}\log(e/v_i)\ \ge\ (c_0\log(s+2))^s
$$
con $c_0>0$ absoluto, pues $(1+(\log s)/2)^{1/\sqrt s}$ está acotado y los restantes factores son $\ge1$. Aplicando la expansión de la potencia $s$ a la suma de la hipótesis se deduce
$$
 e_s(v)\le\frac{C^s}{s!(c_0\log(s+2))^{(1+\delta)s}} .
$$
Al multiplicar ambas cotas queda una serie convergente por la raíz en (28). El resto de §5 se aplica sin cambios y $M$ de §4 satisface la hipótesis finalmente para cada $k$ fijo.

La nueva condición admite la anterior con ajuste de constantes, dado que $v^{1-\gamma}\log(e/v)^{1+\delta}$ está acotada en $(0,1]$. Para distinguirlas, para cada entero $d$ grande escojo $d$ primos en $[P,P^2]$ con $P$ suficientemente grande en función de $d$ por §2. Sea $Q$ su producto y $n=\lceil P^{d(\log d)^{1+\delta}}\rceil$. Se cumple $Q\le n^\eta$ finalmente y cada $v_i$ está entre dos múltiplos fijos de $1/(d(\log d)^{1+\delta})$. La suma nueva queda acotada, mientras que $\sum v_i^\gamma\to\infty$ para cada $0<\gamma<1$ fijo. No se retira la condición sobre los factores del período.

## Anexo C · Restricción necesaria en el ensayo ortogonal

Primer lema adicional del revisor. Supongo una sucesión del ensayo de §6 con $d,n\to\infty$, $F$ fijo continuo, $2b<\alpha<1$ y error uniforme $\epsilon\to0$. Para cada signo positivo sea $a_{ij}$ el centro racional más próximo a $\xi_i-\zeta_j$. Por (6) y la observación de §6,
$$
 F(\log_n d(a_{ij}))=1-o(1),\qquad
 \|a_{ij}-(\xi_i-\zeta_j)\|\le\rho/N,\qquad 0<\rho=o(1),
$$
uniformemente. Aquí $d(a)$ sigue indicando el orden racional.

**Casi todos los rectángulos de cuatro signos positivos tienen suma alternada no nula módulo uno.** En particular el mínimo común múltiplo de los cuatro órdenes es $\ge N/(4\rho)$ en esos rectángulos. La conclusión es necesaria, no excluye que los órdenes individuales estén en la banda relevante para el problema.

Fijo una fila $k$ y sus columnas positivas $J_k$. Para cada fila $i$ con algún positivo en $J_k$ elijo la moda $A_i$ de $a_{ij}-a_{kj}$ en las positivas comunes, de multiplicidad $m_{ik}$. Omito las demás filas, con $m_{ik}=0$. Tomo $B_j=a_{kj}$ en $J_k$. En toda la submatriz retenida,
$$
 \|A_i+B_j-(\xi_i-\zeta_j)\|\le 3\rho/N .
$$
En los signos negativos el peso exacto $W_n(d(A_i+B_j))$ es $o(1)$. Si hay pico, su contribución a $m$ es ese peso por $1-o(1)$, y todas las contribuciones son no negativas. En los aciertos de la moda el peso es $1-o(1)$.

Anulo las demás filas y columnas de $H/\sqrt d$, conservando una contracción. Uso las listas racionales $A_i,-B_j$ de la prueba 2, completadas arbitrariamente fuera de la submatriz. Como $\omega_F=0$, (4) en rango uno y el vector constante de §6 dan, uniformemente en $k$,
$$
 (1-o(1))d^{-2}\sum_i m_{ik}\le o(1).
$$
El orden de límites vale porque $1/d\le h$ finalmente para cada $h>0$ fijo. Para el par $i,k$ la cuenta de rectángulos ordenados de suma alternada cero es la suma de los cuadrados de las multiplicidades de esas diferencias, a lo sumo $d m_{ik}$. En total son $o(d^4)$. Si $r_i$ es la suma de la fila $i$ de $H$, entonces $\sum_i r_i^2=d^2$ por ortogonalidad. Para $i\ne k$ hay $(d+r_i+r_k)/4$ columnas positivas comunes. Sumando sus cuadrados se obtienen $(1/16+o(1))d^4$ rectángulos positivos, incluidos los degenerados de coste $O(d^3)$. Toda suma alternada no nula está a distancia $\le4\rho/N$ de cero, lo que fuerza la cota del mínimo común múltiplo.

**Contraste con relaciones fijas.** Para un patrón fijo de entradas positivas y cualquier relación lineal entera fija no trivial entre sus centros módulo uno, la proporción de incrustaciones que la satisfacen entre todas las elecciones de filas y columnas tiende a cero. En efecto, si la densidad es $\delta'>0$, duplico una fila que toque un coeficiente no nulo $c$, dejando las otras variables fijas y exigiendo las dos copias del suceso. Cauchy–Schwarz da densidad $\ge(\delta')^2$ por muestreo independiente. Duplico igualmente la columna de ese coeficiente y obtengo $\ge(\delta')^4$. La diferencia doble de las cuatro ecuaciones da $c$ veces la suma alternada de un rectángulo positivo igual a cero. Para $n$ grande, $4|c|\rho/N<1$ y esa suma debe ser cero, contradicción. Los índices repetidos aportan $o(1)$.

En cambio, para un cuadrado de $r\times r$ signos positivos con $r$ fijo suficientemente grande existe una relación **polinómica** no trivial con coeficientes enteros fijos y grado a lo sumo uno en cada variable. Se toman representantes reales de sus centros ajustados a distancia $\le\rho/N$ de las diferencias de representantes de $\xi_i,\zeta_j$ en $[0,1)$. Para verlo, sea $m=r^2$ y escojo $b/\alpha<\tau<1/2$, $s=\lceil\tau m\rceil$. Entre los $2^m$ monomios multiafines impongo que todas las derivadas de orden $<s$ se anulen idénticamente sobre la tabla $x_{ij}=u_i-v_j$. Hay a lo sumo
$$
 \binom{m+2r}{2r}\sum_{l<s}\binom ml
$$
ecuaciones lineales enteras por los coeficientes en las $2r$ variables. La primera cantidad crece como máximo $\exp(O(r\log r))$ y la suma es $\le (1+z)^m z^{-\tau m}$ con $z=\tau/(1-\tau)<1$. Aquí $(1+z)z^{-\tau}<2$ por el máximo estricto de la entropía binaria en $1/2$. Por tanto existe un polinomio no nulo entero en el núcleo para $r$ fijo grande. Al evaluar en los representantes racionales ajustados, Taylor da $O_r(N^{-s})$ y el producto de los denominadores es $\le n^{bm}$. Como $\alpha s>bm$ debe anularse exactamente para $n$ grande. El argumento lineal anterior no descarta esa relación de grado superior. El anexo se detiene aquí.

## 7. Control finito, procedencia y relevo

**Reproducción.** Leí íntegramente el informe y programa de B-288, los alcances de la ficha y el informe de B-285. Consulté los relevos de autores y revisores, los pasajes pertinentes del diario y de los intentos, [B-270](../../packets/multiplicador_primos/informe.md) en particular §§3 y 5.2, [B-278](../../packets/todos_denominadores/informe.md) §9.1, [B-279](../../packets/operador_suave/informe.md) §§1–4 y su [lectura](../lectura_suave/informe.md) §§1–2. La lectura del archivo histórico y de los informes antecedentes fuera de esas secciones fue parcial. El criterio de clases y los resultados de malla quedan reconstruidos en §§1–5. B-285, la exclusión de la norma fuerte de B-278 y las hipótesis de otros problemas de momentos no se necesitan para el dictamen. No consulté servicios externos, ni alteré la coordinación o las fuentes. No hay cambios en Lean ni ejecución de Lean.

El programa del autor calcula proyecciones por inversión de Möbius, con salida multiplicada por $B$, por lo que su energía usa divisor $B^3$. El modo negativo omite el salto de una coordenada. Las 8 640 evaluaciones de diferencias mixtas comprueban la identidad de tablas, no el tamaño del mayorante. Las 11 484 entradas del ensayo de recorte muestrean tres desplazamientos por centro, sin evaluar la función triangular. En la tabla irregular se usan pesos sin dividir por 28, de modo que el valor mayor que uno no contradice (5).

Mi [control independiente](control.py) usa aritmética entera y racional en Python estándar. No importa archivos de producción.

* Separo por medias anidadas en cada potencia prima, restando de un nivel el anterior. Comparo **todas** las proyecciones por orden con (18) en cada sitio y los productos cruzados en $E_0$. En los signos ternarios cambio la posición del cero de cada dígito alto. Se recuperan las energías $856/8575$ y $112136/25725$ para el escalón y la tabla irregular del autor. En el anexo A verifico además el antiperíodo $1540$, con umbral $2500$ y orden alto $3080$.
* Para $Q=360$ verifico las traslaciones de órdenes con los ocho patrones de actividad, una componente externa de orden siete y cuatro cambios de portadora. En una tabla polinómica con pasos enteros obtengo los coeficientes por eliminación triangular y el núcleo por sumas de Ramanujan. Comparo con las cotas de derivadas y el mayorante espacial, incluida la masa. También compruebo la dominación de la tabla de inversos de órdenes. Los pasos enteros ensayan la identidad general de diferencias, sin redondear logaritmos.
* Para centros de orden $\le17$ y $Q\le12$ uso una malla entera que contiene las fronteras de radio $1/(4\cdot12\cdot17^2)$, los centros proyectados, los empates y vecinos de esos puntos. Comparo desplazamiento y orden del centro efectivo con la tabla trasladada, incluidas las ausencias. No pruebo con ello una cota asintótica de la cola.
* Para los primos $5,7,11$ y todas sus 385 asignaciones, $n=79$, $N=13$, compruebo la cota finita del segundo momento, la convolución cíclica frente a la del intervalo en los 21 175 sitios interiores acumulados y la cuenta de clases de (30) en dos tramos. Hay 7 616 discrepancias en el borde, lo que detecta el problema de ampliar $J$ con la misma malla. El ejemplo comprueba identidades finitas, sin suponer que esos parámetros forman las bandas asintóticas.
* En dimensiones 4, 16 y 64 ensayo la normalización de rango uno sobre tablas abstractas y la cuenta de rectángulos del anexo C con centros racionales de prueba. Estos últimos no pretenden realizar el símbolo de (3) ni tienen el carácter de un ejemplo de cobertura.

Con Python 3.12.14 y Git 2.56.1 ejecuté los modos que siguen desde la raíz de la copia. Los cuatro modos del control independiente se sometieron además a límite de 8 segundos por ejecución y 2 000 000 000 bytes por espacio de direcciones. La pasada medida tardó entre 0,526 y 1,518 segundos por modo, con máximo de 28 576 KiB de memoria residente. Los ocho programas dieron 0 en ambos positivos y 10 en ambos negativos, con salidas idénticas con y sin optimización para cada modalidad.

~~~sh
for k in multiplicador_primos ventanas_farey todos_denominadores operador_suave cuadrado_uniforme ley_cotangente grado_frec
do
  f=research/packets/$k/verificar.py
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
f=research/reviews/lectura_grado/control.py
python3 "$f"
python3 -O "$f"
python3 "$f" --self-test
python3 -O "$f" --self-test
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/grado_frec --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_grado --allow-no-receipt --strict-warnings
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El mutante de mi control confunde las dos proyecciones de la primera coordenada sin alterar el cálculo por medias. Estas fueron las salidas de autor y revisor, en ese orden.

~~~text
CONTROL_OK Hamming (44100, 12600, ['856/8575', '856/8575', '856/8575', '112136/25725']) síndromes (1396052, 1023, '1023/4096') diferencias 8640 recorte (58, 11484, 7548)
VIOLATION: altura 0 0 36540 51240
CONTROL_OK órdenes (44100, 12600, [900, 1764, 4900, 6300, 8820, 14700], '856/8575') borde (3080, 816, [280, 440, 616, 3080], '7381728/57066625') tablas (360, 11520, 39598080) mallas (65856, 21680, 1756, 878, 6146) clases (21175, 7616, 7700) Hadamard (4368, 394970, 1204122)
VIOLATION: orden 4900 sitio 0 14700 0
~~~

Pasaron ambos controles de paquete sin errores ni avisos, con recibo del autor y solo revisión estática para la carpeta del dictamen. Pasaron el control de espacios y el público, con 2 632 archivos, 482 módulos, 276 lemas y objetivos, 150 investigaciones y 4 reservas en esta copia. Para los dos archivos nuevos usé además la comparación de Git con el archivo vacío. Estos controles no certifican la validez matemática.

**Referencia.** Sin remoto Git. Comprobé estado, remotos y revisiones al inicio y al entregar. La copia solo añade la reserva frente a la base, y al inicio coincidía con la rama local principal. En el cotejo con `main` en `45c9be4aa638981bdbd6af875fb07c3ff6c22091`, versiones 105/13/211, el cambio de B-284 no afecta a la ficha B-288 ni a los bytes de las 20 fuentes y controles siguientes. Al final figura el SHA-256 del control independiente.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219  research/packets/ventanas_farey/alcance.md
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc  research/packets/todos_denominadores/alcance.md
3f0942e52353f1958ea71a02968033673fa831ffcc8e2f9bb7714a10956b0f2c  research/packets/operador_suave/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1  research/packets/cuadrado_uniforme/alcance.md
4ff8d487a1c80e26dc7b4b067b28f6e9a070d2690f1a4ef3f5f1c3612031127a  research/packets/ley_cotangente/informe.md
996bda7e75baa246e1a6fcbbee98bfaae1f896759f6256e09c3bce453a98d6b7  research/packets/grado_frec/informe.md
0f0430da0396ac37ff316b3578174c240d4f01d94aaf35d151b3cb03fd3a74ad  research/packets/grado_frec/verificar.py
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  research/packets/multiplicador_primos/verificar.py
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b  research/packets/ventanas_farey/verificar.py
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9  research/packets/todos_denominadores/verificar.py
eb172ecd24f4f71fb24eca11b03a08e01d578729b0a9ecd40e510f4d7ae451a7  research/packets/operador_suave/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  research/packets/cuadrado_uniforme/verificar.py
f216c227b524d8e3bc84dca4ded57ff542c7305b4749caa361a5bd2f44dc857b  research/packets/ley_cotangente/verificar.py
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  research/packets/multiplicador_primos/informe.md
95c556cc05fcf897d31a5d1d46cfa362ea44e81b9193288f8f12bae61ed3192b  research/packets/todos_denominadores/informe.md
2d9cb6b9d1093da9857d3ddbffe74399f7211e1ebd028ac37aa76d537fc49ec2  research/packets/operador_suave/informe.md
6b107788669e5cc388b035c6b75b2c3d41982cd1f23e8438467d44d604931901  research/packets/ley_cotangente/alcance.md
3a15c6757b9dd9e02d9b8675139268e96d0185d9c926bfc2d643ec104dfe88a8  research/reviews/lectura_suave/informe.md
5242e5db633be45f20c4f9c2fb33e8d36312eeb23e73b9285a2a5eda7eb53b23  research/reviews/lectura_grado/control.py
~~~

**Relevo.** Recomiendo incorporar (1)–(30) con estas precisiones como resultado escrito y mantener aparte los anexos A–C. Para el siguiente ensayo con clases reales, fijar un perfil continuo igual a uno en la primera franja y medir en la malla $i/n$ el bloque de la circulante de (8) proyectado a $H\cap J$. Contrastar primero el mismo umbral $a$ con todas las clases de centro común y con las listas de pérdida mínima en tamaños pequeños. Cualquier cota uniforme propuesta debe usar una misma entrada recortada para todas las filas y contar cada sitio múltiple una sola vez. Sin esa cota, (30) solo excluye un tipo de soporte y no mejora el exponente.
