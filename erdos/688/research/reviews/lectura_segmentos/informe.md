# B-260 · Revisión independiente de las sumas de segmentos

Codex, revisión `lectura_segmentos`, lote 127, 27 de diciembre de 2026 UTC. Base de reserva `a5809bcf0019927fe53bcae1cbfb79dbc21b004d`, copia `3a572174b952c2d9e6a4bde3dec5b5c811cf74f8`, rama `r20/lectura_segmentos_260`, versiones 89/13/163.

**Dictamen favorable a (1)–(18) y a la deducción condicional del §8** del [informe de Codex, `segmentos_crt`](../../packets/segmentos_crt/informe.md). Reconstruí las pruebas y revisé el [verificador](../../packets/segmentos_crt/verificar.py). No encontré una implicación inválida en el dominio declarado. La potencia de (4) en la banda completa requiere $v<7/19$ en esta prueba. En (18) la dirección prescrita es la primera y el término de esa dirección puede quedar fuera de $A$. La omisión común de una proporción fija de sumas sigue abierta. El anexo A es una propuesta aparte de este lector.

| Archivo de producción | SHA-256 comprobado |
|---|---|
| `informe.md` | `9689132968ba93d2984f281783fdf28f3b4d6dc93ebd15aa108002f1535fd1b8` |
| `verificar.py` | `facdc97f16f8eb5849a3eadbddc7b11dc561c880fa872d6659cfb04d23a79c47` |

**Pregunta y falsación.** ¿Se conserva la cota de tamaño de la unión si el emparejamiento, las dos selecciones y la marca se escogen del modo más desfavorable tras conocer las clases? Mi primer ensayo fue reconstruir (6) con una matriz de residuos. Incluir indebidamente los caracteres de un solo factor, sumar la multiplicidad máxima en vez de su cuadrado medio, perder una potencia de $\alpha$ o necesitar una tasa en $w$ invalidaría el paso correspondiente. El criterio de cierre fue obtener la cadena completa con los dos órdenes de elección o dar un contraejemplo en la primera implicación que fallase.

## 1. Marco, normalización y antecedentes

Fijo $1/e<u<v<7/19$, $P=n^u$, $\delta=(7-19v)/5$, $I=[1,n]\cap\mathbb Z$ y una clase por cada primo de $(P,n^v]$. Son $S_x$ las etiquetas de $x$, $D(x)=|S_x|$, $H_T=\{D\ge T\}$, $H=H_2$, $W=\sum_I(D-1)_+$ y $w=W/n$. Una dirección $e$ consta de dos etiquetas distintas sin orden. El producto $m_e$ identifica la dirección. El conjunto $X_e$ de aciertos dobles es una progresión completa en $I$ de longitud $N_e=n/m_e+O(1)$. Un cruce con posición, $(x,e)$, cuenta una unidad. Dos posiciones distintas no pueden compartir tres primos, pues $P^3>n$.

Con $s=\sum 1/p$ y $Z=\sum_e N_e$, se obtiene
$$
 s=\log(v/u)+O(1/\log n),\qquad
 2Z=ns^2+O(n^{2v}+n^{1-u}),\qquad
 \sum_I D^2=2Z+ns+O(n^v).
$$
En efecto, al contar pares ordenados se quita $n\sum 1/p^2=O(n/P)$ y se redondea una vez por par. Al contar en un intervalo $J$ se sustituye $n$ en los términos principales por $|J|$ con los mismos errores máximos. Así $Z\asymp n$ y $\mu(J)=|J|/n+o(1)$ para $\mu(x)=\binom{D(x)}2/Z$.

Para comprobar la entrada de primos, $\psi(2j)-\psi(j)\le j\log4$ para $\psi(t)=\sum_{p^a\le t}\log p$ por las valoraciones del binomial central. Sumar en potencias de dos da $\psi(t)=O(t)$ y separar los primos en $\sqrt t$ da $\pi(t)\ll t/\log t$. En $\log(\lfloor t\rfloor!)$ sustituir los pisos por $t/p^a$ cuesta $O(\psi(t))$, y $a\ge2$ cuesta a lo sumo $t\sum_{j\ge2}\log(j)/(j(j-1))$. Comparar con la integral de $\log$ da $\sum_{p\le t}(\log p)/p=\log t+O(1)$. Sumación parcial por $1/\log t$ en los dos extremos reales prueba la fórmula de $s$.

El [antecedente B-105, §§1–3](../../packets/intercaladas/informe.md) usa un sexto momento y acota el peso máximo por $O(T^{-2})$ en las raíces recortadas. El [alcance](../../packets/intercaladas/alcance.md) mantiene ese recorte en la desigualdad principal, incluso sin suponer una cota de pérdida. El décimo momento de B-260 permite peso individual uno al cambiar la banda. En [B-99](../../packets/paseos/informe.md) se comparte $p$, por lo que $y+z-x$ permanece en su clase. Aquí las parejas son disjuntas. El argumento de [B-81 §1](../../packets/maximal/informe.md) para primos requiere distinguir dos tipos de conductores al pasar a productos.

## 2. Reconstrucción de las dos cribas

### 2.1. La proyección en (6)

Para $m=pr$ con primos distintos agrupo los coeficientes coprimos en una matriz $V$ con filas módulo $p$ y columnas módulo $r$. La fila y la columna cero se rellenan con ceros. Sean $S$ la suma de cuadrados de módulos, $A,B'$ las sumas de cuadrados de módulos de las respectivas sumas de fila y columna y $C'$ el cuadrado del módulo de la suma total. La ortogonalidad da para las energías sin dividir
$$
 E_{\rm prim}=(p-1)(r-1)S-(p-1)A-(r-1)B'+C',\qquad
 E_{\rm ad}=prS-pA-rB'+C'.
$$
En la primera identidad se eliminan por inclusión y exclusión los caracteres principales en al menos una coordenada. En la otra se eliminan las frecuencias aditivas nulas en al menos una. El cambio de coordenadas del resto chino permuta las frecuencias no nulas. Las traslaciones del grupo de unidades son unitarias y conmutan. En una base simultánea de autovectores, el valor en la identidad determina cada autovector por una constante multiplicada por un carácter. Esto justifica la ortogonalidad y las normalizaciones. En particular
$$
 E_{\rm ad}-E_{\rm prim}=(p+r-1)S-A-B'\ge S
$$
por Cauchy con $r-1$ y $p-1$ entradas. También se recupera $m E_{\rm prim}\le\varphi(m)E_{\rm ad}$ como en el informe. Restar las medias en ambos ejes de la matriz de unidades proyecta sobre un subespacio que, prolongado por cero, aún tiene todas las sumas de línea nulas en la matriz completa.

**Dos intentos de refutación.** Con $m=35$ y los productos de cinco enteros de $[1,3]$ resulta $E_{\rm prim}=56811$ y $E_{\rm ad}=85908$. El total multiplicativo sería 117912. Incluso retirar solo el principal falla en general. En la misma matriz pongo uno en las seis unidades de la fila 1 y cero en las demás. La energía primitiva es cero, la de todos los no principales es $24\cdot6-6^2=108$ y la aditiva reducida es 24. Los dos ejemplos confirman la necesidad de aislar los conductores que (6) deja fuera.

Para (5), traslado los índices a $1,\ldots,N$, lo que conserva los módulos del polinomio $S_0$. En cada arco de longitud $1/L$ se domina el valor central de $|S_0|^2$ por su media más la variación total. Los interiores no se solapan. Así la suma cuesta a lo sumo
$L\|S_0\|_2^2+2\|S_0\|_2\|S'_0\|_2\le(L+4\pi N)\sum|c_j|^2$.

### 2.2. Multiplicidad del primer salto

En los bloques $m_e\in[E,2E)$, $m_b\in[B,2B)$ del autor pongo $K=n/E$, $L=n/B$, $C=\max(1,E/B)$. Ambos largos son menores que $P$ y tienden a infinito uniformemente. Se tiene $N_e-1\asymp K$, $N_b\asymp L$. Fijado $b$, para $e$ disjunta de $b$ cada $m_e$ admisible identifica a $x$, pues compartir $e,b$ en dos sitios repetiría una terna. Los pesos son no negativos, con $0\le\omega_x(e,b)\le1$. Se exige $\sum_e\omega_x(e,b)\le1$ por cada $(x,b)$. La función $a_b$ obtenida al agrupar por residuo módulo $m_b$ tiene masa $O(L)$, máximo $O(1+E/m_b)=O(C)$ y suma de cuadrados $O(LC)$.

Sean $k,l$ enteros, $1\le |k|\le |k|+|l|\le n^{\delta/4}$. Si $y=x+t m_e\ne x$, $z\in X_b$ y $c_b$ es la fase de $X_b$, entonces
$$
 ky+lx+z\equiv(k+l+1)c_b+ktm_e\pmod {m_b}.
$$
Aquí $0<|t|\le K$, $\gcd(t m_e,m_b)=1$ y $1\le |k|\le n^{\delta/4}<P$. La aplicación afín permuta **todos** los residuos. Antes de aplicarla domina la convolución multiplicativa de $a_b$ con $U=1_{[1,\lfloor K\rfloor]}$ y su reflejo. Los dos signos cuestan a lo sumo cuatro en energía.

Al elevar $\widehat U$ a la quinta potencia los coeficientes enteros son los mismos para todos los $b$ de estos dos bloques. Sus índices son $\le K^5$ y coprimos con cada $m_b$ donde el coeficiente es no nulo. La suma de cuadrados de los coeficientes es $\le K^5 n^{o(1)}$. En efecto $\prod_{p^d\Vert j}\binom{d+4}4\ll_\epsilon j^\epsilon$ usando $5^d\le p^{\epsilon d}$ salvo finitos primos, donde basta el crecimiento polinómico en $d$. Las fracciones reducidas de denominador $m_b$ están separadas en el círculo por $1/(4B^2)$. Por (5), (6) y $\varphi(m_b)\gg B$,
$$
 \sum_b T_b\ll B^{-1}(B^2+K^5)K^5 n^{o(1)}\ll BK^5 n^{o(1)}
$$
para $T_b$ el décimo momento primitivo dividido por $\varphi(m_b)$. Se usa $5(1-2u)<4u$, pues $u>5/14$. No se necesita promediar los $a_b$ como coeficientes comunes.

En la media de $|\widehat a_b|^2 |\widehat U|^2$, Hölder con $5/4,5$ y Parseval acotan la parte primitiva por
$(\|a_b\|_1^{1/2}\|a_b\|_2^2)^{4/5} T_b^{1/5}\ll L^{6/5} C^{4/5} T_b^{1/5}$.
Sumar usa $\sum_b T_b^{1/5}\le (2B)^{4/5}(\sum_b T_b)^{1/5}$. Para caracteres que proceden de $p\mid m_b$, la suma de $|\widehat U|^2$ es $(p-1)\lfloor K\rfloor$ por inyectividad. Queda por módulo un coste de ambos conductores $O(L^2K/P)\ll L^{6/5}K$ al contar dos veces el principal. Esto demuestra (9) con $B L^{6/5}C^{4/5}K n^{o(1)}$.

### 2.3. Segundo salto y potencias

Pongo $\kappa=|k|$, $R=1+\kappa+|l|$, $\kappa+|l|\le n^{\delta/4}$. Para una marca real común $f$ en $[-Rn,Rn]$, $\sum f^2=nF^2$. En un intervalo fijo la suma por residuos de la discrepancia cuadrática de (11) dividida por $m_b$ es la suma de cuadrados de Fourier de la restricción a ese intervalo en las frecuencias no nulas. Una fracción de denominador reducido $p$ se repite a lo sumo $2B/P$ veces y $p\le 2B/P$. Las de denominador compuesto aparecen una vez. Al reponer $m_b$, el coste de (5) es
$$
 O\big(B[B^2+Rn+(B/P)^3+(B/P)Rn]\big)=O(B^3).
$$
Basta $B\le P^3$, $Rn\ll BP$, $P\le B$. Las dos primeras siguen de $2v<3u$ y $1+\delta/4<3u$. Para cada residuo usamos $M_{m_b}$, el máximo sobre intervalos de la diferencia absoluta entre $m_b$ veces la suma en esa clase y la suma sin restricción. En la descomposición diádica del intervalo que maximiza hay dos bloques por nivel como máximo. Cauchy cuesta un logaritmo y sumar las normas por niveles cuesta otro. Con ceros hasta la siguiente potencia de dos queda (11), con $B^3\log^2(2n)n F^2$.

Para $h=ky+lx$ sea $d$ el máximo en intervalos $J\subseteq I$ de la diferencia absoluta entre la suma de $f(h+z)$ en $X_b\cap J$ dividida por $N_b$ y en $J$ dividida por $n$. El intervalo $h+J$ está dentro del soporte permitido. Insertar el divisor $m_bN_b$ para la suma completa cuesta $O(F/L)$ porque $|m_bN_b-n|\le m_b$ y $\sum_{h+J}|f|\le nF$. La otra diferencia se acota por $2M_{m_b}(h+c_b)/n$ con el máximo de (11). Esta vez se incluye $z=x$.

Escribo $\Delta$ para la media de $d$ en $X_e\setminus\{x\}$. Para $n^{-1}\sum\omega\Delta$ el error de divisor cuesta $O(F/L)$ por bloque al haber peso a lo sumo $Z$. El término restante cuesta, por Cauchy,
$$
 \frac{n^{o(1)}}{nK}(B L^{6/5} C^{4/5} K)^{1/2}(B^3/n)^{1/2}F .
$$
Con $\xi=\log_n E$, $\eta=\log_n B$, el exponente es
$$
 g(\xi,\eta)=\frac{14\eta+5\xi+4(\xi-\eta)_+-14}{10}.
$$
Las pendientes en $\xi$ son $1/2,9/10$ y en $\eta$ son $7/5,1$. El máximo es $g(2v,2v)=-\delta$. Además $1/L\le n^{2v-1}=o(n^{-\delta})$. Absorber los $O(\log^2 n)$ pares de bloques prueba (4), $n^{-1}\sum_{x,e,b}\omega_x(e,b)\Delta(x,e,b)\le n^{-\delta+o(1)}F$, sin tasa en $w$. Los pesos se eligen con la marca y antes de sortear $y$. En $v=0{,}3684$ resulta $\delta=1/12500$. En $v=7/19$ el máximo sería cero.

## 3. Selección posterior y unión de las sumas

Para $F\ll n^{\delta/8}$ puedo elegir, para cada $(x,b)$ con algún $\Delta>n^{-\delta/2}$, una primera dirección que lo atestigüe y darle peso uno. Se retiran $O(n^{1-3\delta/8+o(1)})$ segundas incidencias por (4). Para cada superviviente y **cada** $e$ disjunta en $x$, Markov da $d\le\tau=n^{-\delta/4}$ salvo en una fracción $\le\tau$ de los primeros términos distintos de $x$. El conjunto excepcional de primeros términos puede cambiar con $b$. La retirada puede cambiar con $k,l,f$. La uniformidad de la cota permite hacerlo después de construir la unión y tomar su indicadora, pues $F^2\le 2R+1/n$. No se necesita una lista excepcional simultánea para todas las uniones.

Para $k=1,l=-1$, las marcas $1_H$ y $(D-1)_+$ prolongadas por cero tienen $F=O(1)$ y media de referencia en cada trasladado $\le w$. Unir las dos retiradas da en ambas medias sobre $y,z$ el tope $(w+n^{-\delta/2})N_b/(N_b-1)$. Fuera de las dos excepciones en $y$ se sustituye $n^{-\delta/2}$ por $\tau$. El factor por quitar $z=x$ usa la no negatividad. La prueba acotó también la media de $M_{m_b}/n$ antes del cambio de divisor. En el residuo $y\bmod m_b$ esto permite tomar la clase paralela **completa** en $I$, de longitud $n/m_b+O(1)$. Usando $D$ y el exceso se recuperan las medias $s+o(1)$ y $o(1)$ si $w\to0$. Ninguna etiqueta de $b$ acierta allí, porque $t m_e$ es coprimo con $m_b$.

### 3.1. De una arista buena a (1)

Se emparejan direcciones incidentes disjuntas, sin reutilizar una incidencia en la misma raíz. Para cada arista se eligen $Y\subseteq X_e$, $U\subseteq X_b$ de proporción $\ge\alpha$, $0\le\alpha\le1$. Sea $\Sigma$ la unión de $ky+z+lx$ y $kz+y+lx$ con $y,z$ elegidos, ambos distintos de $x$. Si hay al menos $n^{1-\delta/4}$ aristas, la retirada para $1_\Sigma$ no las toca todas, pues $3\delta/8>\delta/4$. Fijada una con ambos extremos buenos, quitar de cada lado la raíz y las excepciones en su orientación deja $Y',U'$ de proporción $\ge\alpha-\tau-O(n^{2v-1})$. Si alguna queda vacía basta esta desigualdad.

Para $c=lx$, $y\in Y'$ y un intervalo entero $J$, se tiene
$$
 |\Sigma\cap(ky+c+J)|/n\ge |U'\cap J|/N_b-\tau .
$$
En efecto, para $J\cap I$ la fila prueba la cota por inclusión de las sumas autorizadas y (13). Ensanchar $J$ solo puede aumentar la izquierda. Se dispone de la otra orientación a la vez.

Para $1\le r\le L\le n$ uso ahora $L$ como largo de alisado. Sean $g_0(h)=|\Sigma\cap[h,h+L)|/L$, $f_U(z)=n|U'\cap[z,z+L)|/(L N_b)$ y $M_U=\max f_U$. Escribo $V_j=V+[-j,j]$ en enteros. El cambio de $g_0$ al mover el origen $d_0$ cuesta $\le |d_0|/L$. Por tanto, con $\rho=(n\tau+\kappa(r+1))/L$,
$$
 c+\big(kY'_r+[0,\kappa-1]\big)+\{z:f_U(z)>t+\rho\}
 \subseteq\{h:g_0(h)>t\}.
$$
Los bloques de $\kappa$ enteros no se solapan para ninguno de los signos de $k$. El último conjunto del lado izquierdo no es vacío para $0\le t<M_U-\rho$. Dos conjuntos de enteros finitos no vacíos dan al menos la suma de cardinales menos uno al sumar el mínimo de uno con todos los del otro y luego el resto con el máximo. Integrando los niveles,
$$
 |\Sigma|\ge (\kappa|Y'_r|-1)(M_U-\rho)_++\sum_z(f_U(z)-\rho)_+
 \ge \kappa|Y'_r|M_U+n|U'|/N_b-O((\kappa+1)n\rho+1).
$$
La segunda cota usa soportes de longitud a lo sumo $3n$ para las vecindades y $M_U\le2$ cuando $L/n^{2v}\to\infty$, por recuento en una progresión. El cálculo incluye los bordes de $I$.

Para $\kappa+|l|\le n^{o(1)}$ con envolvente fijada, cada uno de los $\lceil6/\epsilon\rceil$ pasos $L\mapsto r=\lfloor\epsilon L/\kappa\rfloor$ desde $n$ deja largo $n^{1-o(1)}$ a $\epsilon>0$ fijo pequeño. La suma inicial de ambos tamaños de vecindad es $\le6n$. En algún paso la disminución conjunta es $\le\epsilon n$. Entonces $\rho\le\epsilon+o(1)$ y
$$
 M_U|U'_r|/n,\ M_Y|Y'_r|/n\ge\alpha-2\epsilon-o(1),
$$
por masa y soporte de cada media. Intercambiar los máximos deja igual el producto, luego uno de los dos términos cruzados alcanza la misma cota, trivial si es negativa. En esa orientación (16) da $|\Sigma|/((\kappa+1)n)\ge\alpha-O(\epsilon)-o(1)$. Primero se pasa al límite inferior y después a $\epsilon\downarrow0$.

Para $\alpha\to1$ y $\kappa+|l|\le n^{\delta/4}$, con $L=\lfloor n^{1-\delta/8}\rfloor$, $r=\lfloor n^{1-\delta/4}/\kappa\rfloor$, se tiene $\rho=o(1)$ y $r/m_e\to\infty$. Los intervalos de $m_e$ enteros desde cada $y\in Y'$ son disjuntos y quedan cubiertos por $Y'_r$, aun en el extremo superior. Así $|Y'_r|\ge(1-o(1))n$. Por el soporte de largo $\le n+2L$, $M_U\ge1-o(1)$. Se obtiene (1) sin multiplicar la tasa de $1-\alpha$ por $\kappa$. Cuando $l=0$ el intervalo natural tiene $(\kappa+1)(n-1)+1$ enteros. Para $l\ne0$ la cota es de cardinal, sin asegurar esa proporción dentro de un intervalo fijo concreto.

## 4. Del coste de la pérdida a (17) y (18)

En cada raíz las direcciones libres tras un emparejamiento maximal se cortan dos a dos. Si no tienen un elemento común, dos de ellas $pq,pr$ obligan a que exista $qr$, y ninguna cuarta corta a las tres. De ahí que en cualquier subfamilia con raíces en $A$ queden a lo sumo
$$
 C_A=\sum_{x\in A}(D(x)-1)_++|A\cap\{D=3\}|\le\min(Z,3W/2).
$$
El término de grado tres es necesario, pues las tres parejas de una terna quedan libres. Si $w\to0$, toda selección de $\gg n$ incidencias admite así $\gg n$ aristas. Con $T\to\infty$ y $Tw\to0$, la masa fuera de $H_T$ es $\le TW/(2Z)=o(1)$. La media con pesos $N_e/Z$ de las fracciones bajas de cada dirección es esa misma masa. Desechar fracciones superiores a su raíz cuadrada pierde $o(n)$ incidencias, incluso si la media vale cero, caso en que no se desecha nada. Tras retirar aparte las raíces de grado bajo quedan $Z-o(n)$ incidencias, con raíces y casi todos los términos de grado alto. Esto basta en la segunda forma de (1).

En (2) se impone $\kappa=n^{o(1)}$, $x,y,z\in A$, las dos direcciones disjuntas en $x$, $y,z\ne x$ y $l=0$. Llámese $\beta_A$ al número de valores de $ky+z$ dividido por $(\kappa+1)n$, y sea $\lambda_e=|A\cap X_e|/N_e$. Fijo $\epsilon>0$ y $t=\beta_A+\epsilon<1$, pues si $t\ge1$ basta un error $\epsilon$. Las incidencias en $A$ con $\lambda_e\ge t$ no pueden dar $n^{1-\delta/4}$ aristas para $n$ grande, por (1) con $\alpha=t$. Se usan las dos orientaciones, lícitas por la simetría en la definición de $\Sigma_A(k)$. Al sumar $\lambda_e\le t+(1-t)\lambda_e1_{\lambda_e\ge t}$ con pesos $N_e/Z$ se obtiene
$$
 \mu(A)\le t+(1-t)(C_A+2n^{1-\delta/4})/Z .
$$
Vale sin pérdida pequeña. Hacer tender $\epsilon$ a cero tras el límite prueba (17), $\mu(A)\le\beta_A+(1-\beta_A)C_A/Z+o(1)$ uniformemente en $A$. Esto da (2), $\beta_A\ge\mu(A)-o(1)$, si $w\to0$, también al reemplazar $A$ por $A\cap H_T$ en el numerador. Si $A\subseteq H_T$ y $T\ge4$ se tiene directamente $C_A\le 2Z\mu(A)/T$. El ejemplo $A=H\cap[1,\lfloor an\rfloor]$ tiene masa $a+o(1)$ y las sumas caben en $(\kappa+1)an+1$ posiciones.

**Elección dirigida.** Se mantiene $w\to0$, $T\to\infty$, $Tw\to0$ y se permite $1\le\kappa\le\kappa+|l|\le n^{\delta/4}$. En cada fila se elige un representante alto por bloque completo de $q=\lfloor n^{\delta/8}\rfloor$ términos que contenga alguno. La unión $Y_*$ cuesta a lo sumo $Z/q$. Por cada raíz de $H_T$ con dirección buena se prescribe una sola $e_x$ buena, con la condición de fracción baja anterior. En $\Gamma_A$ se pide $x,z\in A'=A\cap H_T$, $x,z\in X_b$, $b\cap e_x=\varnothing$, $y$ representante de $e_x$, $y,z\ne x$. La suma se toma solo en el orden $ky+z+lx$.

Si $\mu(A)>2\epsilon$, hay al menos $(\epsilon-o(1))Z$ incidencias $(x,b)$ con $x\in A'$ y $|X_b\cap A'|/N_b\ge\mu(A)-\epsilon$. Las de fracción menor aportan a lo sumo $(\mu(A)-\epsilon)Z$ dentro de $A'$. Las raíces sin dirección buena pierden $o(n)$ incidencias. Las incompatibilidades con la elegida cuestan $2D(x)-3$ por raíz, a lo sumo $2W$ en total. Aplicando la retirada a $1_{\Gamma_A}$ queda al menos una incidencia útil. No importa cuántas veces se eligió la misma primera dirección.

En $X_{e_x}$ los bloques completos sin representante útil son a lo sumo
$$
 |X_{e_x}\setminus H_T|/q+\tau N_{e_x}+1=o(N_{e_x}/q).
$$
El segundo sumando permite que todas las excepciones sean representantes. Lo absorbe $q\tau=o(1)$. El último paga la raíz. El trozo final tiene menos de $q=o(N_{e_x})$ términos. En las escalas del caso casi completo, $r/(qm_{e_x})\to\infty$ porque $1-\delta/2>2v+\delta/8$. El representante cubre en su vecindad los $q m_{e_x}$ enteros a partir del primero del bloque. Por tanto $|Y'_r|\ge(1-o(1))n$. La masa y el soporte de la segunda media dan $M_U\ge\mu(A)-\epsilon-o(1)$ incluso quitando $x$. Una sola orientación de (16) da la cota $\mu(A)-\epsilon-o(1)$ tras dividir por $(\kappa+1)n$. Si $\mu(A)\le2\epsilon$ basta la no negatividad. Al enviar $\epsilon$ a cero queda (18), $|\Gamma_A|/((\kappa+1)n)\ge\mu(A)-o(1)$. Para $l=0$ se obtiene en particular la cota para $kY_*+A$ con el mismo $Y_*$ para todos los $A,k$ admitidos.

En el §6.3 del autor, si hay $\ge n^{1-\delta/4}$ ternas $(x,e,b)$ con direcciones disjuntas en $x$ sin repetir $(x,b)$, la retirada deja alguna. El mismo cálculo con un representante de cada bloque completo y todos los segundos términos, excluida la raíz en ambos lados, da $2n-o(n)$ sumas $y+z$. Basta una fase fija por producto, pues dos productos disjuntos tienen mínimo común múltiplo mayor que $n$. El paso anterior a $D$, $C_A$ y las masas de grado alto sí emplea una clase simultánea por primo.

## 5. Contrastes, una raíz y alcance para Erdős 688

**Grado cuatro y marca común.** Con clases independientes uniformes, en cada sitio la probabilidad de cuatro aciertos es
$\prod_p(1-1/p)\sum_{|J|=4}\prod_{p\in J}(p-1)^{-1}=e^{-s}s^4/24+o(1)$.
Tomar logaritmos en el producto y descartar repeticiones en la cuarta potencia cuestan $O(\sum p^{-2})$. Por esperanza hay, para cada $n$ grande, una asignación con $\gg n$ sitios de grado cuatro. En cada uno se puede tomar una arista disjunta. Cortar ambos segmentos a una misma fracción inicial $a$ del intervalo da $\alpha=a+o(1)$ uniformemente por redondeo, y la cota superior de cardinal del §4 acredita la constante. En cambio, permitiendo un primo común $p$, sus sumas $y+z$ caerían en la unión de las clases $2a_p\bmod p$, de tamaño $\le2ns+O(n^v)$ en $[2,2n]$.

Este mismo ensayo refuta ampliar (4) a una marca por arista. En la asignación de grado cuatro anterior, para $k=1,l=0$ úsese $f_{x,e,b}=1_{X_e+X_b}$. Esta marca puede fijarse incluso antes de ver $y$. Su soporte tiene tamaño $O(n^{2-4u})=o(n)$ y con $J=I$ da $d\ge1-o(1)$ para cada $y$. Orientar una arista por raíz y darle peso uno hace que la media de (4) quede separada de cero aun si se admitiera el tope $F\le1$.

**Pasos enteros libres.** Con $D_0=2\lfloor n^{2u}\rfloor$, las parejas par-impar en $(D_0/2,D_0]$ son $D_0^2/16+O(D_0)$. Para cada divisor impar $j\ge3$ hay a lo sumo $D_0/(4j)+1$ múltiplos de cada paridad. Se suman los cuadrados y se amplía la suma de mayorantes a todos los $j\ge3$, con $\sum_{j\ge3} j^{-2}\le 1/2$. Quedan al menos $D_0^2/32-O(D_0\log D_0)$ parejas coprimas. Como cada paso par admite a lo sumo $D_0$ parejas, hay $\gg D_0$ pasos pares $b$ con $\gg D_0$ impares coprimos cada uno. Fijada la clase cero de esos $b$, cada $(x,b)$ tiene probabilidad acotada inferiormente de encontrar alguno de los impares con fases independientes, por $1-(1-1/D_0)^{c D_0}$ con $c>0$ fijo. Por linealidad hay $\gg n$ incidencias distintas para alguna elección. Elegir representantes pares en la primera progresión da solo sumas pares. Para $q\ge4$ incluso puede evitarse la raíz al elegir en cada bloque. La escala $D_0^{1/2}(n/D_0)^{3/2}\asymp n^{3/2-2u}$ de la [comparación de Kakeya](../../../concentracion/ronda6/kakeya.md) es sublineal y concierne a la unión original. Los recuentos en ventanas del [anexo de B-253](../lectura_copias/informe.md) tampoco prescriben los saltos de (7).

**Una raíz.** Para un solo centro de todas las clases, fuera del centro hay grado a lo sumo dos y en él hay $O(n^{2v})$ pares. Así $W=Z+o(n)$. Para la construcción reforzada del §7, tomo $0<\gamma<u-1/3$, $d=\lfloor n^\gamma\rfloor$, $K_0=n^{1-2u}<P$, $x_0$ potencia de dos en $[n/4,n/2]$. Hay $M\ge Ps\gg n^u$ primos disponibles. Asignar $d$ de ellos a $x_0$ genera $O(d^2 K_0)$ sitios $Y_0$ en sus filas dobles fuera de la raíz, todos distintos por unicidad triple.

Para $h=t m_e+t' m_b$ con $e,b$ disjuntas y $0<|t|,|t'|\le K_0$, ninguno de los cuatro primos divide $h$, luego $h\ne0$. Si $x_0+h\in I$, solo puede caer en $Y_0$ por otros dos primos, determinados por $h$ si existen, pues $|h|<n$. Al elegir los $d$ primos sin reemplazo, fijados seis índices del sorteo y los valores de los cuatro primeros, la probabilidad para los otros dos es $O(M^{-2})$. La unión cuesta $O(d^6 K_0^2/M^2)\ll n^{6\gamma+2-6u}=o(1)$.

Elijo una realización sin esas colisiones. Añado $d$ etiquetas nuevas por sitio de $Y_0$ mediante una inyección aleatoria. Son $N\ll d^3K_0$ puestos, con $N/M\ll n^{-\sigma}$, $\sigma=3u-1-3\gamma>0$. Ninguna etiqueta nueva toca $x_0$ porque la diferencia es $t m_e$ con $0<|t|<P$. En cualquier sitio exterior hay a lo sumo dos opciones por puesto que lo alcanzan. Para $j>1/\sigma$ entero fijo, la unión sobre sitios y grupos de puestos cuesta a lo sumo
$n\binom Nj(2/(M-d-N))^j=o(1)$.
Asignar a cero las etiquetas restantes evita $x_0$ porque son primos impares y aporta a lo sumo dos aciertos por sitio. Fuera de $Y_0\cup\{x_0\}$ se suman como mucho $j-1$ nuevos, uno de la raíz y esos dos. El grado opuesto es $\le j+2$, con grado $d$ en la raíz y al menos $d$ en todos sus segmentos. La masa recíproca cambiada es $O((N+d)/P)=o(1)$, así que las incidencias cambiadas y las parejas que las usan cuestan $o(n)$ por redondeo y (3). Los de clase cero aportan como máximo una pareja por sitio del conjunto excepcional, de tamaño $o(n)$. Se confirma $W/n=s^2/2+o(1)$ y masa de parejas en $H_d$ despreciable. Esta construcción impide la deducción local desde una raíz, sin producir pérdida sublineal.

**Corte crítico.** Si $c_n\to1/e$ y una asignación total deja $o(n)$ huecos, su media de incidencias por sitio tiende a uno por la misma suma parcial, uniforme cuando $c_n$ está en un entorno compacto de $1/e$ contenido en $(0,1)$, con error de redondeo $O(\pi(n)/n)$. El exceso total por sitio tiende a cero. La banda fija está incluida eventualmente y su exceso es menor o igual, así que (2) y (18) son condiciones necesarias. En particular esto vale para coberturas. No requiere que el supremo se alcance.

Si $\mu(A)-\beta_A\ge\eta>0$ para alguna prueba admitida en cada asignación y todo $n$ suficientemente grande, (17) impondría $W/n\ge\eta\log^2(v/u)/3-o(1)$. Excluir cualquier sucesión con $w\to0$ daría también una cota $W/n\ge\epsilon_0>0$ eventual y uniforme, por extracción. Para un corte fijo $\exp(-1-\epsilon_0)<t<1/e$ los huecos por sitio serían al menos $1-\log(1/t)+\epsilon_0-o(1)>0$. Por extensión de las clases a cortes inferiores y paso al extremo se obtendría $\limsup\varepsilon_n\le\exp(-1-\epsilon_0)$. El antecedente no está demostrado. Además, $W\le Z$ y $\log(v/u)<\log(7e/19)<1/475$ por $e<68/25$ (serie hasta $1/6!$ y cola $\le8/(7\cdot7!)$). Esta banda sola aporta a lo sumo $1/(2\cdot475^2)+o(1)$ de pérdida por sitio, insuficiente para el [coste de $0{,}36$](../../../docs/research/bottleneck-brief.md).

**Primer paso pendiente.** Para $k=1,l=0$, fijar las $e_x$ y juntar para cada $e$ en $Z_e$ los segundos términos altos autorizados por las raíces con $e_x=e$, quitando cada raíz de su lista. Buscar un mismo $B_0\subseteq[2,2n]$ de tamaño $\gg n$ tal que cada bloque completo con algún alto tenga un alto fuera de $B_0-Z_e$. Elegirlo evitaría $B_0$ en $\Gamma_I$, contradiciendo (18). La cota $|Z_e|=o(n)$ no garantiza tal elección. Una omisión distinta por arista existe trivialmente por $N_eN_b=o(n)$.

## Anexo A · Dos extremos de la banda

Propuesta propia del lector, separada del dictamen de B-260 y pendiente de revisión independiente.

**A.1. Borde cualitativo.** Para $v=7/19$, (1) se mantiene con $|\mathcal M|\ge cn$ para $c>0$ fijo y $\kappa+|l|$ subpolinómico. En efecto, quitar los primos superiores a $n^{v-\lambda}$ elimina a lo sumo $O(\lambda)n+o(n)$ incidencias por (3), con $0<\lambda<(v-u)/2$ fijo. Cada una toca a lo sumo una arista. Elegir $\lambda$ pequeño en función de $c$ deja $\ge cn/2$ aristas en una banda interior, con las mismas filas y selecciones. Esto basta en (1). En la prueba de (17), para cada $\epsilon>0$ fijo, el máximo número de aristas del subproblema de umbral $t$ es entonces $o(n)$ por contradicción en una subsucesión. Se obtiene (17) y, con pérdida sublineal, (2) en el borde. Este paso no da una potencia uniforme en (4).

**A.2. Una sola orientación con margen.** Bajo $w\to0$, la conclusión de (18) admite incluso $1/e<u<a<v<1/2$ fijos con
$$
 \delta'=7/5-2a-9v/5>0.
$$
Se sustituye $\delta$ por $\delta'$ en $q$ y la cota de $\kappa+|l|$. Las primeras direcciones buenas se pueden prescribir en la banda completa. En la definición de $\Gamma_A$ basta permitir como segundas las parejas de primos de $C=(n^u,n^a]$. Por ejemplo, $u=0{,}36788$, $a=0{,}36789$, $v=0{,}369$ dan $\delta'=1/50000$. Para el extremo inferior basta $u\sum_{j=0}^9 1/j!>1$.

En efecto, en (4) se acotan $\xi\le 2v$ y $\eta\le 2a$. El máximo de $g$ es $g(2v,2a)=-\delta'$. Se mantienen $K,L<P$, $K^5<B^2$, $B<P^3$, $1+\delta'/4<3u$ y $1-\delta'/2>2v+\delta'/8$. Para las dos últimas cotas basta observar que $u>9/25$, $\delta'<4/125$ y $v<(7-10u)/9<17/45$. Es válido el descarte de §3 para los segundos productos restringidos. Falta asegurar suficiente masa en $A'$ para ese descarte.

Con medias sobre $I$ escribo $D_C$ para el grado de $C$, $s_C$ para la masa recíproca y $\mu_C$ para la medida análoga por parejas. Rehago el paso de equilibrio de [B-259 §5](../../packets/espectro_farey/informe.md), teniendo en cuenta [su corrección](../../packets/espectro_farey/alcance.md). Sean $b_p=1_{p\in C}/s_C-1/s$ y $I_p$ las indicadoras de las clases. Los $b_p$ están acotados, $\sum b_p/p=0$ y con $\rho_0=n^{2v-1}+n^{-u}$,
$$
 \mathbb E\left(\sum b_p I_p\right)^2=\sum b_p^2/p+O(\rho_0).
$$
Los términos cruzados se cuentan con error $O(n^{2v-1})$ y retirar la diagonal de $(\sum b_p/p)^2$ cuesta $O(n^{-u})$. Fuera de $H$ solo hay diagonal, y dentro de $H$ la diagonal cuesta $O(\mathbb E1_H D)=O(w)$. Por tanto
$$
 \mathbb E1_H(D_C/s_C-D/s)^2\ll w+\rho_0.
$$
Cauchy y los segundos momentos acotados dan $\mathbb E1_H|(D_C/s_C)^2-(D/s)^2|\ll\sqrt{w+\rho_0}$. En $H$ pasar a los productos factoriales cuesta $O(w)$ en media. Fuera se anulan ambos productos factoriales. Sus medias tras dividir por las masas recíprocas al cuadrado son $1+O(\rho_0)$. Se concluye $\sup_A|\mu_C(A)-\mu(A)|=o(1)$.

Ahora $\mu_C(A')\ge\mu(A)-o(1)$. El recuento de §4 con $Z_C\asymp n$ deja al menos $(\epsilon-o(1))Z_C$ incidencias de $C$ con fracción $\ge\mu(A)-\epsilon$ si $\mu(A)>2\epsilon$. Las raíces sin dirección buena y las incompatibilidades siguen costando $o(n)$ en la banda completa. El resto de (18) usa solo la orientación con esos segundos productos. Esto prueba la variante. No extiende (4) a todos los segundos productos de la banda mayor ni excluye $w\to0$.

## Reproducción y cobertura

Leí íntegramente los dos archivos de producción, las nueve fuentes de la [ficha B-260](../../../docs/research/priority-state.json), los informes de B-81, B-99 y B-105 y el alcance de B-105. Coinciden los 14 SHA-256 del §9 del autor. El [alcance corregido de B-259](../../packets/espectro_farey/alcance.md) tiene huella `d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d`. La revisión es completa para B-260. La lectura de las dependencias históricas indirectas es parcial. No se toma como premisa ningún teorema externo de Kakeya ni la construcción del anexo de B-253.

La copia empezó limpia, sin remoto. El cambio entre reserva y copia solo registra asignaciones. Al inicio `main` estaba en `6c9cddd8b840934b9d8718529a4464da9f549a7b`, versiones 89/13/164. En el cotejo con `8a484ce23afef676cc28d6e2ef3c1adbecf4a040`, versiones 90/13/166, se conservaban la ficha, reserva y relevo de B-260, las dos fuentes de producción y las catorce huellas del §9. El cambio en el estado se refiere a B-265.

El [control independiente](control.py), SHA-256 `a14ce20c233be8554e4ce36c2ffa1bec93acfa68e349f7c938f417f5df40b28b`, usa solo enteros y fracciones. Para una matriz de $a$ por $b$, la suma de cuadrados de los contrastes de cada rectángulo de dos filas y dos columnas es $ab$ veces la suma de cuadrados de las entradas tras quitar las medias por fila y por columna y reponer la global. Se deduce aplicando dos veces $\sum_{i<j}(u_i-u_j)^2=d\sum_i u_i^2-(\sum_i u_i)^2$ para $d$ entradas. Así se comparan las energías del §2 sin programar la inclusión y exclusión del verificador del autor. El mutante incorpora todos los caracteres al lado izquierdo de (6) en el producto de cinco términos.

~~~text
CONTROL_OK criba (39, 9, 4) escalas (9, '-1/50000') elección (236, 12, 3, 35, 1104, 22) niveles (48, 34, 48)
VIOLATION: momento 5 7 3 117912 > 85908 primitivo 56811
~~~

* Hay 39 pruebas de Hölder y conductores, nueve productos de cinco términos que refutan incluir todos los caracteres y cuatro filas que refutan usar todos los no principales. Las nueve pruebas de exponentes incluyen el borde en un dominio ampliado desde $9/25$. Se calculan aparte los cuatro vértices del rectángulo de A.2.
* En $n=10000$ se prescriben tres raíces en la clase de 150 módulo $23\cdot29$. Se forma primero la unión con $k=-2,l=1$ y un representante por bloque de dos. Hay 236 valores para doce ternas, con una segunda dirección utilizada tres veces. Para su indicadora, en 35 incidencias se busca el máximo sobre la primera dirección probando 1104 primeros saltos. En 22 el máximo supera el valor de la primera opción enumerada. Se cotejan la unicidad, las multiplicidades de residuos y el cambio de divisor con discrepancias exactas por intervalos.
* En 48 ensayos independientes de (14)–(16) se calcula el menor error de (14) por enumeración de intervalos y se comparan las inclusiones de niveles y la integral. Los 48 errores son positivos y 34 cotas integradas son positivas. Las filas de este ensayo solo verifican la implicación local.

Reproduje en Python 3.12.14 los siete programas del §9 y el control nuevo, con límite individual de ocho segundos de tiempo real y CPU y 2 000 000 000 bytes de espacio de direcciones mediante `subprocess.run` y `resource.setrlimit`. Las salidas estándar de cada caso coinciden byte a byte con y sin optimización, sin salida de error. Códigos 0 con `CONTROL_OK` y 10 con `VIOLATION:` para los mutantes. Los controles históricos pueden escribir otras líneas antes del marcador. En la repetición final de los dos controles de B-260 el máximo de tiempo fue 1,453 segundos y el máximo residente registrado para los hijos fue 28 720 KiB. La salida normal de producción coincide con el [recibo](../../packets/segmentos_crt/gate0_receipt.json), SHA-256 de la salida `9db86efe1d5288413c4a01d7e2e19298bf2ed55d4edbb9505f55b3ccc50ac39e`. El mutante del autor dio `VIOLATION: fase 1999 (17, 19) (23, 29) 1 0 61 665 59 61`.

Comandos equivalentes desde la raíz de la copia para las salidas y los controles estáticos.

~~~sh
sed -n '421,434p' research/packets/segmentos_crt/informe.md | sha256sum --check
for f in research/packets/{segmentos_crt,intercaladas,paseos,maximal,flujo_real,listas_dobles,espectro_farey}/verificar.py research/reviews/lectura_segmentos/control.py
do
  python3 -B "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f"
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/segmentos_crt --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_segmentos --allow-no-receipt --strict-warnings
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Los controles estáticos dieron cero errores y cero avisos. Se comprobó también el espaciado de los dos archivos nuevos frente a `/dev/null`. El control público de esta copia registró 2507 archivos, 482 módulos, 261 lemas y objetivos, 126 investigaciones y seis reservas, con `Control local OK`. Los cálculos comprueban casos finitos. El dictamen sobre los límites es una revisión matemática escrita. No ejecuté Lean ni integré cambios. El estado matemático queda en manos del orquestador.
