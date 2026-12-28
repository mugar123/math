# B-349 · Cuándo bastan pocos productos para forzar una pérdida

Codex, autor de «muestras_forzadas», lote 248, 28 de diciembre de 2026 UTC. Base de reserva 7f25d299ec49690ae43c450bbdf8ec6cab8d90fa, copia 06b174aab2d3ba0a21a0b798e5f66e494070f4bb en r20/muestras_forzadas, versiones 147/15/309. Prueba escrita de autor. La mejora incondicional de $1/e$ sigue abierta.

## 1. Resultado

Sea $P$ el conjunto de primos de $(n^u,n^v]$ para $1/e<u<v\le1/2$ fijos. Pongo
$$
 I=\{1,\ldots,n\},\quad N=|P|,\quad Q=\max P,\quad
 s=\sum_{q\in P}1/q,\quad s_0=\log(v/u),\quad
 L=\lceil\log_2 n\rceil,\quad m=\left\lceil\sqrt{Q^3/n}\right\rceil,\quad
 T=L^3,\quad M=mT .
$$
El perfil $D$ fija una clase $D_q$ por primo de $P$. Con $E$ la media en $I$, escribo $X_{q,j}=1_{x\equiv j\bmod q}$, $X_q=X_{q,D_q}$, $d=D(x)=\sum X_q$, $g(d)=(d-1)_+$, $w_D=Eg(d)$ y $w_*=\min_D w_D$. Una muestra $\omega$ contiene dos listas de $M$ etiquetas cada una. Se cruzan todos los puestos de la izquierda con todos los de la derecha. Cada producto distinto $e=pr$, $p\ne r$, tiene frecuencia $a_e$ entre las $M^2$ parejas, sumadas ambas orientaciones. Las diagonales tienen pago nulo. Defino dos cantidades de la muestra **sin mirar resto alguno**.
$$
 K(\omega)=\sum_{e:\,a_e>0}\left\lceil n/e\right\rceil,\qquad
 B(\omega)=\sum_{e:\,a_e>0}\min\left(a_e,\frac{(4+s)n}{e(N-2)}\right).
 \tag{1}
$$
La definición de $B$ presupone $N>2$, condición eventual. El primer ensayo fue aumentar el número de productos del anexo B de la [lectura de B-346](../../reviews/lectura_previas346/informe.md) permitiendo productos efectivos, de primos distintos. La posible refutación era que las repeticiones ayudasen al aprendizaje, pese a la escasez de los sitios observados. Busqué como criterio de cierre una pérdida fija utilizable con la cola de B-346, o una barrera cuantitativa del propio pago con clases aritméticas. Obtengo lo segundo.

1. **Muestras que sí fuerzan.** En la variante de §§3–4, si $v<1/2$ y $K^2\le N/L^2$, la pérdida de salida para **todo** relleno coherente es $s_0-1+e^{-s_0}+o(1)>0$. Por ejemplo, en $(u,v]=(0.42,0.43]$ se admiten hasta $\lfloor n^{0.05}\rfloor$ productos efectivos arbitrarios. Se prueba el resultado partiendo de la distribución de los sitios observados. La regla solo se detiene allí si pasa una prueba de derivada frente a todas las elecciones enteras.
2. **Por qué no se pueden usar así.** El pago acotado de §4, suficiente para comparar con cualquier perfil previo, tiene una obstrucción incluso para leyes dependientes. Si se conservase la comparación fuera de una excepción de probabilidad $\beta_n$ por perfil, las muestras con $B\le1/4$ tendrían probabilidad a lo sumo $4\beta_n$ para $n$ grande. En realidad se puede usar cualquier constante estrictamente inferior a $3/8$ ajustando el factor. Esto descarta incluso $K=o(N)$ y ciertas muestras con muchísimos productos pero con el peso concentrado en pocos de ellos. El test de §6 utiliza **la primera evaluación** de la regla y perfiles enteros sobre el intervalo verdadero. No presupone la existencia de perfiles de pérdida pequeña. Con todos los estados disponibles, el perfil fijo de clases cero da la cota más fuerte (19b). Excluye concentrar fracción positiva de las parejas en una familia de productos con pocos sitios, aunque las demás parejas estén repartidas.
3. **Bloques y cambios posteriores.** La nueva regla conserva el factor $39/25$ de [B-197](../penalizacion/informe.md). Usa las mismas $2mT$ posiciones de [B-346](../etiquetas_previas/informe.md) y permite de una vez $o(mT)$ cambios arbitrarios después de verlas, en lugar de $o(mL^2)$ del anexo A. Se puede imponer que en cada lado las etiquetas estén agrupadas por residuos módulo un entero grande y por intervalos cortos. Con grupos de longitud $b\le L$ se conserva el criterio con probabilidad $\exp(-o(M/b))$ bajo esa ley. Un ejemplo de §7 tiene todos los primos distintos y coste $\exp(-\Theta(M\log n))$ en la ley producto original.
4. **Límite de la agrupación.** En §7 pruebo que el orden $M/b$ del exponente de fallo para una tolerancia fija pequeña es óptimo para ese pago y la ley agrupada. Una prueba con todos los primos de una parte en la clase cero y los demás repartidos da el límite incluso para el estado uniforme, con clases verdaderas. Al mantener una cola $\exp(-cM)$ para cada perfil, una ley arbitraria tampoco puede concentrar casi todas las entradas en $o(M)$ celdas de masa individual $o(1/M)$ salvo probabilidad exponencialmente pequeña.
5. **Obstáculo para la regla de B-346 sin cambiar su aprendizaje.** En §8 considero sus rondas de tamaño $m$, variantes A y B. Si casi todas las parejas pertenecen a una familia de $o(L^2)$ productos efectivos, la desviación del observable de B-346 respecto de su predicción bajo la ley producto tiene una separación positiva para un perfil previo. En $v<1/2$ basta siempre el mismo perfil de clases cero. Esto sucede en los estados efectivamente alcanzados, con el pasado completo de la regla original. En el caso de un solo producto, para A se obtiene además una pérdida positiva para cada relleno usando el redondeo de §3 en la mejor ronda.

El primer punto es sobre las salidas de la regla nueva. Los puntos segundo y cuarto limitan la comparación que la justifica. Queda abierta la posibilidad de explotar la escasez de productos con otra prueba de recuperación. En particular no se deduce una cota sobre el mínimo libre por tener un ejemplo aislado del primer punto.

## 2. Contraste de los dos anexos de B-346

Las afirmaciones de los anexos A y B del [dictamen](../../reviews/lectura_previas346/informe.md) son correctas en sus respectivos dominios.

* En A se sigue leyendo el perfil fijado **antes** del sorteo. Para el observable recortado de B-346, sustituir un dato cambia la suma de logaritmos ponderados a lo sumo en $16/m$ y la predicción a lo sumo en $2/m$. En efecto cada pareja retirada y repuesta aporta como máximo cuatro por lado antes del factor de Lipschitz dos del logaritmo, y la predicción está en $[0,2]$. En cada ronda se condiciona en el pasado y se exponen los $2m$ datos nuevos. Para un recorrido de longitud $a$ el coste logarítmico de la exponencial centrada a parámetro $h$ es $\le h^2a^2/8$, integrando dos veces la varianza bajo inclinación, acotada por $a^2/4$. Así se obtiene $81h^2/m$ por ronda. Tomar $h=m\eta/162$ cuesta en probabilidad $\exp(-mT\eta^2/324)$ para la desviación media $\eta$. Con $H$ sustituciones hay a lo sumo $(1+2mT\sum q)^H\le e^{4HL}$ guiones, cada uno fijado antes del sorteo. El cálculo de los logaritmos de B-346 §§3–4 deja $66/L$ por segundo momento y pisos, $1/L$ por el peso inicial y $10H/M$ por los cambios. La elección $\eta=18\sqrt{(4HL+\log(2/p))/M}$ da fallo a lo sumo $p/2$ tras la unión. Por tanto $H=o(mL^2)$ y $\log(1/p)=o(M)$ bastan. Solo se cambia un error $o(1)$ en (9) de B-346, común a B y C. Quedan intactos (12) y los dos umbrales estrictos de (13) con ese cambio de error. En C los dos precios se aplican antes de promediar las rondas, según [B-199 §4.4](../comun_precio/informe.md) y §4 de la lectura. Los umbrales de esa variante son $0.031542$ en $v=0.48$ y $0.030693$ en $v=0.4665$, ambos con $u=0.36$. Allí se usa el dominio más general $1/3<u$ de B-346 y el exceso permisible para excluir el corte $0.36$. El resto de este trabajo usa el dominio de §1.
* En B el procedimiento es **A de B-346** con su salida preferente. Si todas las etiquetas son $Q$, no hay pago de parejas ni precio. Cada estado es uniforme y el exceso esperado vale $s-1+\prod_q(1-1/q)>0$ en todos los sitios cuando $N\ge2$. El máximo por primo lo da una clase de cardinal máximo, luego con el desempate salen 1 para $q\nmid n$ y 0 para $q\mid n$. Estos últimos son a lo sumo dos por $3u>1$ y retirarlos cuesta $o(1)$. Fuera de 1 nunca coinciden tres de las clases restantes. En 1 se paga $(N'-1)/n$, con $N'$ su número. En los demás sitios se pagan las parejas, que suman $\sum_{p<q}\lfloor(n-1)/(pq)\rfloor/n=s_0^2/2+o(1)$ en ese subconjunto. El coste $(sQ)^{-2M}$ tiene logaritmo de orden $-M\log n$. Para el criterio en A basta el argumento del anexo. En una supuesta subsucesión con $w_*=o(1)$ se intersecta el suceso con una lectura buena del minimizante. Su media $\Phi$ de excesos satisface $E\Phi=o(1)$ y $\|\Phi-g_D\|_2=o(1)$ por (11) de B-346. Entonces $\langle\Phi,D\rangle=s^2+o(1)$ y $\|\Phi\|_2^2=s^2+o(1)$ por el recuento de parejas. La elección preferente $C$ mejora ese producto escalar. Desarrollar $w_C+\|g_C-\Phi\|_2^2=E[C(C-1)]+\|\Phi\|_2^2-2\langle \Phi,C\rangle+2\langle\Phi,1_{C>0}\rangle$ lo hace $o(1)$.

Para precisar las escalas usadas aquí, $\psi(x)=\sum_{p^j\le x}\log p\asymp x$ resulta de $\psi(2a)-\psi(a)\le\log\binom{2a}a\le\psi(2a)$ por los pisos, $4^a/(2a+1)\le\binom{2a}a\le4^a$ y suma diádica. Las potencias con $j\ge2$ cuestan $O(\sqrt x\log^2 x)$. De aquí se deducen $\pi(x)\asymp x/\log x$ separando en $\sqrt x$ y un primo en $(x/C,x]$ con $C$ fijo suficientemente grande. Factorizar $\lfloor x\rfloor!$ da $x\sum_{p^j\le x}(\log p)/p^j=x\log x+O(x)$ por el coste de los pisos y la comparación con la integral. Los términos $j\ge2$ tras dividir por $x$ son acotados por $\sum_{\ell\ge2}(\log\ell)/(\ell(\ell-1))$. Por sumación parcial contra $1/\log x$, $\sum_{A<p\le B}1/p=\log(\log B/\log A)+O(1/\log A)$ para $B\ge A\ge2$. En particular
$$
 s=s_0+O(1/L)<1/2,\quad Q\asymp n^v,\quad N\asymp n^v/L,\quad
 U=N^2/n=O(L^{-2}),\quad
 M\asymp n^\gamma L^3,\qquad \gamma=(3v-1)/2.
$$
Las desigualdades eventuales son para bandas fijas. El resto chino da $E X_{q,j}=1/q+O(1/n)$, $E X_{q,j}X_{p,k}=1/(pq)+O(1/n)$ para $p\ne q$, con constantes uno. Tres etiquetas distintas tienen a lo sumo un sitio común. En particular, si $S_2=\sum_{p\ne q}1/(pq)$ y $C_D=E[d(d-1)]$, entonces $|C_D-S_2|\le U$, $0\le s^2-S_2\le s n^{-u}$.

## 3. Regla con las dos listas completas

Mantengo la idea de las consultas de [B-190 §§3–4](../recuperacion/informe.md) y el precio de B-197. Se reúnen primero las listas de todas las rondas en su lado respectivo. La optimización usa la **misma** media de las $M^2$ parejas en todos los pasos. Cambiar solo el orden dentro de cada lado no altera nada. No se supone que un bloque ya leído vuelva a ser independiente del pasado.

### 3.1. Potencial

Para una palabra equipada con restos, $\overline{\cdot}$ denota media en los pares de puestos. La pareja $\iota$ con datos $(p,j),(r,k)$ tiene
$$
 F_\iota=s^2pr\,1_{p\ne r}X_{p,j}X_{r,k},\quad
 P_\iota=P\setminus\{p,r\},\quad F=\overline{F_\iota},\qquad A=E F .
$$
Siempre $E F_\iota\le s^2(1+pr/n)\le2s^2$. Un estado $z$ da una distribución $z_{q,j}$ en los residuos de cada primo. Escribo $f_q(x)=z_{q,x\bmod q}$, $Y=\sum_q f_q$, $y_\iota=\sum_{q\in P_\iota} f_q$. La ley de $B$ toma **independientemente** una clase por primo según esas distribuciones, con grado $b'=B(x)$ y esperanza de perfil $\mathbb E_z$. Uso $b'$ para distinguirlo del tamaño de grupo de §4.

Tomo $h_0=h_1=0$, $h_j=1-1/j$ para $j\ge2$ salvo $h_3=67/100$, $H(j)=\sum_{i=1}^j h_i$. Pongo $k_0=k_1=0$ y
$$
 k_d=\begin{cases}
 1/(2d),&d=2,3,\\
 1/(2(d-1))-1/(d-1)^3,&d\ge4 .
 \end{cases}
$$
La pendiente $a(y)$ vale $k_{j+2}$ en $[j,j+1/2]$ y se interpola linealmente hasta $k_{j+3}$ en $[j+1/2,j+1]$ para $j\ge0$ entero. La meseta conserva el pago de B-346 en el estado uniforme. Esta función es continua, no creciente y de constante de Lipschitz a lo sumo uno. En efecto $1/6>7/54$ y $1/(2j)-1/j^3$ decrece para $j\ge3$. Se tiene
$$
 a(y)\ge\frac1{2(2+y)},\qquad y a(y)\le\frac12,\qquad
 (d-2)k_d\le\frac12\quad(d\ge2).
 \tag{2}
$$
Para la primera cota, $k_d\ge1/(2d)$ por $(d-1)^2\ge 2d$ desde cuatro, y la interpolación sobre todo el intervalo da una cuerda por encima de la función convexa. Para la segunda, $k_{j+2}\le1/(2(j+1))$.

Sea $\phi(0)=0$, $\phi'=a$. El potencial y el estado inicial son
$$
 \mathcal L(z)=E\overline{F_\iota\phi(y_\iota)}-E\mathbb E_z H(b'),\qquad
 \nu(x)=\frac{F(x)}{nA},\qquad
 z^\nu_{q,j}=\sum_{x\equiv j\bmod q}\nu(x).
 \tag{3}
$$
Si $A=0$ inicio en las distribuciones uniformes por primo. En (3) cada primo se proyecta desde la misma medida $\nu$ pero en $\mathbb E_z$ usa su propio sorteo. Para un perfil entero $D$, la derivada hacia él es
$$
 \begin{split}
 \partial_D\mathcal L(z)&=G(z,D)+P(z,D),\\
 G(z,D)&=E\overline{F_\iota a(y_\iota)
                     \left(\sum_{q\in P_\iota}X_q-y_\iota\right)},\\
 P(z,D)&=E\sum_q(f_q-X_q)\mathbb E_z h_{1+B_{-q}}\\
 &=E\mathbb E_z[(b'-c)h_{b'}-(d-c)h_{b'+1}].
 \end{split} \tag{4}
$$
Aquí $B_{-q}$ es el grado sin $q$, y $c$ el número de aciertos en la misma clase y etiqueta de $D,B$. Al derivar la función multiafín del grado, variar un parámetro produce el incremento con los demás fijos. En la primera suma del precio se puede sustituir $f_q$ por el acierto de $B$ dentro de la esperanza por independencia. Los $c$ comunes se cancelan. La fórmula vale aunque la pareja recibida no pertenezca a $D$.

### 3.2. Parada y redondeo

Se maximiza (4) en todos los perfiles, por separado en cada primo. Se para si la derivada máxima es a lo sumo $1/L$. Si la supera se avanza hacia un maximizador con paso $1/(3LN^2)$. En el segmento la derivada del primer término tiene constante de Lipschitz $\le2N^2$ por $A\le2$ y la pendiente de $y_\iota$ de módulo $\le N$. En el segundo, las segundas derivadas puras son nulas y las mixtas están acotadas por uno por los incrementos de $h$. Así cada paso gana al menos $1/(6L^2 N^2)$ integrando la derivada. El recorrido del potencial es $\le3N$ porque $H(j)\le j$ y $0\le\phi(y)\le y$. Bastan $18L^2 N^3$ actualizaciones.

Al parar, sea $\bar w=\mathbb E_z w_B$. La regla **conserva esa pérdida salvo el coste de una clase**. En dos recorridos se fijan las clases primo a primo por mínimo y por máximo de la esperanza condicional, entre las de peso positivo. Se obtienen perfiles de pérdidas $\le\bar w$ y $\ge\bar w$. Desde el primero se cambia una clase por vez hasta el segundo. Se devuelve el primero con igualdad o el predecesor del primer exceso. Un reemplazo sube la pérdida a lo sumo en el número de incidencias añadidas por sitio. Por tanto
$$
                 \bar w-n^{-u}-1/n\le w_{\rm sal}\le\bar w .            \tag{5}
$$
Los recorridos y desempates son crecientes en primos y en restos. La segunda dirección de redondeo importa en §5. El mínimo condicional solo puede garantizar la cota superior.

El tiempo es polinómico en $n$ por palabra con los primos dados o calculables, por ejemplo con exponentes racionales fijos. Se recorre $I$ y los coeficientes del producto de $1-f_q+f_q Z$ dan las leyes de los grados. Las derivadas son racionales. A los denominadores comunes iniciales de (3), de longitud polinómica por suma de $M^2$ parejas, basta multiplicar en cada paso por $3LN^2$. Los denominadores de las evaluaciones de la derivada no pasan al paso siguiente. No se afirma tiempo polinómico para el mínimo de todas las palabras.

## 4. Comparación simultánea en todos los estados

### 4.1. El pago que se concentra

Fijo antes del sorteo un perfil $D$. En esta sección los datos originales son las respuestas literales de $D$. Para las dos listas originales defino
$$
 \begin{split}
 H_\omega(z,D)&=E\overline{F_\iota\left(\frac12+
       \min\left(\frac12,(d-2-y_\iota)a(y_\iota)\right)\right)},\\
 J_D(z)&=E\mathbb E_z\left[g(d)k_d\{d(d-2-b')+2c\}\right],\qquad
 V_D(z)=\tfrac12 C_D+J_D(z),\\
 R_\omega&=\overline{pr/n},\qquad
 Z_D(\omega)=\max\left(0,\sup_z\{V_D(z)-H_\omega(z,D)\}\right)
                      +\frac{s^2}2 R_\omega .
 \end{split} \tag{6}
$$
La $H$ con subíndice es un pago de prueba. En el soporte de una pareja se tiene $d\ge2$. Por (2) el paréntesis pertenece a $[0,1]$ y, para $d\ge2$ e $y\ge0$, se tiene
$$
 \min\left(\tfrac12,(d-2-y)a(y)\right)\ge(d-2-y)k_d.                     \tag{7}
$$
Para el segundo argumento se usa monotonía a ambos lados de $y=d-2$. El primer argumento domina por (2). El recorte de toda la diferencia y el sumando $1/2$ permiten conservar un pago **no negativo** incluso si un dato se retira. En la ley de dos etiquetas independientes de distribución $\mu(p)=1/(sp)$, tras cancelar $s^2pr$ y usar (7) la esperanza es al menos $V_D(z)$. En efecto hay $d(d-1)$ parejas ordenadas. En la suma de $y_\iota$ se descuenta cada acierto común $2(d-1)$ veces. Esto da el $2c$ de (6).

### 4.2. Ley de etiquetas y desviación en esperanza

Para un entero $1\le b\le L$ formo en cada lado $\ell=\lfloor M/b\rfloor$ grupos de $b$ entradas, seguidos de un resto de menos de $b$. Los $2\ell$ grupos son independientes, y cada coordenada dentro de un grupo tiene marginal $\mu$. **La dependencia dentro de cada grupo es libre**. Para el resto uso entradas independientes de ley $\mu$, también independientes de los grupos. La prueba admite que se modifiquen después. En particular $b=1$ recupera los sorteos de B-346. Entonces, uniformemente en el perfil previo y las leyes indicadas,
$$
 \mathbb E Z_D=O(1/L),\qquad
 \Pr\{Z_D>C/L+\eta\}\le\exp(-\ell\eta^2/10)\qquad(\eta>0).
 \tag{8}
$$

Primero considero solo los grupos completos. La aportación de los restos al pasar a las listas completas cambia el pago en $\le4b/M$ y $R_\omega$ en $\le2b/M$. Además $\mathbb E[s^2R_\omega]=U$. Para la esperanza del supremo uso (7). El término positivo
$$
       E\overline{F_\iota(1/2+(d-2)k_d)}
$$
es la media de cantidades entre 0 y $2s^2$. Su media teórica es $C_D/2+E[d(d-1)(d-2)k_d]$, y su desviación absoluta media es $O(\ell^{-1/2})$. En efecto al considerar cada pareja de grupos como una unidad solo intervienen covarianzas entre celdas que comparten un grupo, a lo sumo $2\ell^3$ pares ordenados. Esto no sería cierto tomando los $M^2$ puestos cruzados como independientes.

El término negativo de (7) es lineal en el estado. Para cada $q,j$ se requiere solo el exceso sobre su media teórica de la media empírica de
$$
 W_{q,j}(p,r)=q\,1_{q\notin\{p,r\}}E[F_\iota X_{q,j} k_d].
$$
Es cero con etiquetas iguales y pertenece a $[0,Q^3/n]\subset[0,m^2]$ por unicidad triple. Fijado $p\ne q$, la media en $r$ es $\le sqp E[X_pX_{q,j}]\le2$, pues $d k_d\le1$ al sumar las indicadoras permitidas. Lo mismo al fijar $r$. No se supone que la clase consultada de $q$ sea la verdadera.

Doy los detalles del paso de [B-190 §3](../recuperacion/informe.md) para esta ley. Separadas las $b^2$ parejas de coordenadas dentro de los grupos, cada media en una de ellas corresponde a dos listas independientes de $\ell$ extracciones independientes. No se pide independencia entre esas $b^2$ pruebas. Para una variable en $[0,B_0]$ de media $a_0$, el fallo superior por $x>0$ en $\ell$ copias tiene probabilidad a lo sumo
$$
             \exp\left(-\frac{\ell x^2}{4B_0(a_0+x)}\right).
$$
Basta $e^y\le1+y+y^2$ para $0\le y\le1$, segundo momento $\le B_0a_0$ y Markov a parámetro $x/(2B_0(a_0+x))$. Con $A_0=8L$ y $\delta=256/L\le1$ eventualmente, la primera lista aumenta la media de las medias de fila en $\le\delta$ y deja cada media de columna en
$$
 B_1=4+8m^2 A_0/\ell
$$
salvo fallo $\le e^{-A_0}$ por prueba. Para las columnas se usa $x=2+8m^2 A_0/\ell\ge a_0$. Condicionada la primera lista satisfactoria, la segunda aumenta su media en $\le\delta$ salvo el mismo fallo. Para ambos incrementos por $\delta$ basta $\ell\delta^2\ge16A_0 B_1$, cierto eventualmente por $\ell\ge mL^2/2$ y $m/L\to\infty$. De hecho la izquierda es $\ge32768m$ y la derecha $\le512L+16384m$. Hay $\le b^2 n(N+2)$ pruebas, ya que $\sum_q q\le n$. El fallo conjunto es $o(1/L)$.

Tras multiplicar las cotas por $z_{q,j}/q$ y sumar, el exceso negativo cobrado es $\le2s\delta$ para **todos** los estados, incluso elegidos al final. Las medias teóricas combinan exactamente en $V_D(z)$. En el fallo basta $0\le V_D(z)\le C_D\le 2$ por (7) para la cota superior y por §6 para la inferior cuando $n$ es grande. Así se obtiene la primera parte de (8), usando la cota de la desviación absoluta del término positivo.

Para la segunda, al sustituir un grupo completo o el grupo de resto en las listas originales se toca a lo sumo una fracción $b/M\le1/\ell$ de las parejas. Para un mismo $z$ los pagos por pareja están en $[0,2s^2]$ y el otro término de (6) cuesta $\le s^2/(2\ell)$. Tomar supremo y parte positiva conserva el recorrido, así que $Z_D$ varía a lo sumo en $5/(2\ell)$. Hay a lo sumo $2(\ell+1)$ variables independientes. Exponerlas sucesivamente como en §2 y optimizar el parámetro da la cota $\exp(-2\eta^2/\sum a_i^2)$ con esos recorridos $a_i$. Para $\ell\ge2$ implica (8). No se ha aplicado concentración a un estado aleatorio como si fuera fijo. Las consultas servían para la **esperanza** y el supremo del pago acotado sirve para la **cola**.

### 4.3. Usar la misma muestra incluso después de cambios

Si se cambian $r$ de las $2M$ entradas por otros pares válidos, se toca a lo sumo una fracción $r/M$ de las parejas. Denoto la palabra nueva por una prima. Para cada estado,
$$
 H_\omega(z,D)\le G'(z,D)+A'/2+2s^2r/M,\quad
 A'\le s^2(1+R_{\omega'}),\quad R_{\omega'}\le R_\omega+r/M .
$$
En las parejas intactas basta retirar el recorte superior y ambas anclas aciertan. En las tocadas, el pago viejo vale a lo sumo $2s^2$ por pareja, y la contribución nueva a $G'+A'/2$ sigue siendo no negativa por (2), pues $\sum_{q\in P_\iota'}X_q\ge0$. Esto vale también con repeticiones incoherentes.

En el estado de parada de la palabra recibida se tiene $G'(z,D)+P(z,D)\le 1/L$. Por (6) resulta
$$
 J_D(z)+P(z,D)
    \le 1/L+Z_D(\omega)+(s^2-C_D)/2+(5/2)s^2r/M .                       \tag{9}
$$
La desigualdad puntual de [B-197 §2](../penalizacion/informe.md) dice
$$
 g(d)k_d[d(d-2-b')+2c]+(b'-c)h_{b'}-(d-c)h_{b'+1}
   +\frac{db'-c-d(d-1)}2\ge g(b')-\frac{39}{25}g(d).
 \tag{10}
$$
Para recordar su prueba, con $u_{b'}=1_{\{b'=3\}}/100$ la holgura en $d=0$ es $u_{b'}$. En $d=1$ es $b'/2+u_{b'}-h_{b'+1}$ si $c=0$ y $(b'-1)(h_{b'}-1/2)$ si $c=1$, ambas no negativas, con la [igualdad corregida](../../reviews/penalizacion/precision.md) en $(1,2,1)$. En $d\ge2$ el coeficiente $2(d-1)k_d-1/2+h_{b'+1}-h_{b'}$ de $c$ es no negativo. Basta $c=0$. Poniendo $j=d-1$, $t=b'+1$, la holgura menos $u_{b'}-(d/300)1_{b'=2}$ es
$$
 \begin{cases}
 (t-j)/2+d/t+3d/50-39/25,&d=2,3,\\
 d(t-j)^2/(j^2t)+1/j+3j/50-1/2,&d\ge4 .
 \end{cases}
$$
En la primera fila $t/2+d/t\ge\sqrt{2d}$ basta aun pagando $d/300$. En la segunda, el término tras el cuadrado vale $1/75,-1/100,0$ para $j=3,4,5$ y crece después. En $b'=2$ el caso $j=3$ es igualdad, y desde $j=4$ el cuadrado aporta $\ge d/48$. En $j=4$ para $t=4$ compensa $u_{b'}$, y para $t\ne4$ el cuadrado aporta $\ge1/16$.

Por el resto chino $E\mathbb E_z(db'-c)$ está a distancia $\le U$ de $S_2$ porque se retiró toda la diagonal de etiquetas. Por (5), (8)–(10), fuera de un suceso de probabilidad $\le\exp(-\ell\eta^2/10)$ se cumple simultáneamente para todas las modificaciones
$$
             w_{\rm sal}\le (39/25)w_D+O(1/L)+\eta+(5/2)s^2r/M .
 \tag{11}
$$
El control vale por perfil fijado previamente. No se multiplicó la probabilidad por el número de modificaciones, ni se requirió que el estado de una iteración fuera independiente de los datos.

Sea $R^{[r]}$ el máximo sobre muestras a distancia de Hamming a lo sumo $r$ de la original, del mínimo de $w_{\rm sal}$ sobre **todos** sus rellenos coherentes. En (11) basta usar la lectura literal de un minimizante de $w_*$ en cada una de las muestras modificadas. Con $r=o(M)$ basta por tanto
$$
          \Pr\{R^{[r]}\ge d_0\}=p_n>0,\qquad
          \log(1/p_n)=o(\ell),\qquad d_0>0\ \text{fijo}.                  \tag{12}
$$
En efecto $\eta=\sqrt{10\log(2/p_n)/\ell}=o(1)$ deja fallo $\le p_n/2$. Si (12) vale para todo $n$ grande, $\liminf w_*\ge 25d_0/39$. Para todo corte fijo $0<c\le u$, las clases de $P$ se incluyen por el extremo inferior estricto. Con $H_{\rm huecos}$ posiciones libres la pérdida total es el número de incidencias menos $n-H_{\rm huecos}$ y domina la de $P$. Como las incidencias por sitio son $\le-\log c+o(1)$, incluido el redondeo $\pi(n)/n$, se obtiene
$$
 H_{\rm huecos}/n\ge1+\log c+w_*-o(1),\qquad
             \limsup_n\varepsilon_n\le \exp(-1-25d_0/39)<1/e .
$$
La segunda conclusión bajo (12) excluye primero cada $c$ estrictamente entre la cota y $u$. Una cobertura para un corte más alto se extendería hasta ese $c$. Este paso no necesita que el supremo finito se alcance.

## 5. Qué muestras fuerzan por sí solas una pérdida

En esta sección $v<1/2$. Considero **cualquier** palabra, con los restos elegidos después de conocer las etiquetas y coherentes en las repeticiones. Sea $S$ el soporte de $F$ en (3), $k=|S|\le K(\omega)$. El recuento en (1) usa aquí la coherencia. Cada producto distinto aporta una sola progresión en $I$. Supongo primero $A>0$.

### 5.1. La primera derivada de la parte de parejas

Para todo perfil de prueba $D$ se cumple
$$
                  \sum_{x\in S} D(x)\le N+k(k-1).                      \tag{13}
$$
En efecto a cada etiqueta se le permite su primer sitio. Cada sitio adicional se paga con una pareja entre sus sitios. Un par distinto $x,y$ solo puede cobrarse en los primos que dividen $x-y$, a lo sumo dos por $3u>1$. En el estado inicial de (3), $y_\iota(x)\ge(N-2)\nu(x)$, pues para **cada** primo la probabilidad de esa clase domina el átomo $\nu(x)$. Para $y>0$ se obtiene de (2)
$$
             a(y)(d-y)\le \frac{d}{2y}-\frac12+\frac1{2+y}.
$$
Sustituyendo en (4) y usando $F(x)/n=A\nu(x)$ resulta
$$
 \begin{split}
 \sup_D G(z^\nu,D)&\le
 \frac A2\left(\frac{N+k(k-1)+2k}{N-2}-1\right)
     =\frac{A(k^2+k+2)}{2(N-2)} .                                      \tag{14}
 \end{split}
$$
Esta cota permite que $D$ cambie con todos los restos de la muestra. Si no hay pareja efectiva se tiene directamente $G=0$.

### 5.2. La pérdida de la misma ley y el coste del precio

Para cualquier probabilidad $\nu$ en $I$ el estado proyectado satisface
$$
 \begin{split}
 V&=\sum_q q^{-1}\sum_j(z^\nu_{q,j})^2
   =\sum_{x,y}\nu(x)\nu(y)\sum_{\substack{q\in P\\q\mid x-y}}\frac1q
   \le s\|\nu\|_\infty+2n^{-u},\\
 E\sum_q f_q^2&\le V+N/n,\qquad E(Y-s)^2\le V+U+2sN/n .                \tag{15}
 \end{split}
$$
La diagonal $x=y$ da $s\sum_x\nu(x)^2$. El segundo momento fuera de la diagonal de primos usa el resto chino con pesos de suma uno en cada primo, y $|EY-s|\le N/n$. Para (3), si la fracción de parejas no diagonales es $\alpha>0$, entonces $A\ge s^2\alpha(1-Q^2/n)$ y $F(x)/n\le s^2\alpha Q^2/n$. Por ello $\|\nu\|_\infty\le Q^2/(n-Q^2)=O(n^{2v-1})$. Si $A=0$, el estado uniforme da $V=\sum_q q^{-2}$ y la segunda línea de (15) sigue siendo válida. Los errores en esa línea se acotan así por una potencia negativa de $n$.

En cada sitio la distancia en variación total entre la ley de $b'$ y una Poisson de media $s$ es a lo sumo $\sum_q f_q^2+|Y-s|$. Para verlo, una Bernoulli de parámetro $t$ y una Poisson de media $t$ difieren en variación total en $t(1-e^{-t})\le t^2$, por la masa en uno. Convolucionar con una ley de probabilidad no aumenta la distancia. Se suman los errores y se añade una Poisson independiente de media $|Y-s|$ a la menor de las dos medias. Para $B_{-q}$ se puede añadir $f_q$ a esa cota. En particular, con $\lambda_s$ la media de $h_{1+\mathrm{Poisson}(s)}$,
$$
 \left\|\max_q|\mathbb E_z h_{1+B_{-q}}-\lambda_s|\right\|_2
 \le \left\|\min\left(1,\sum_q f_q^2\right)\right\|_2+
       \|Y-s\|_2+\left\|\max_q f_q\right\|_2=o(1/L).
$$
Los términos primero y tercero tienen cuadrados de norma a lo sumo $E\sum_q f_q^2$. Como $\|Y\|_2+\|D\|_2=O(1)$ y $|E(Y-D)|\le2N/n$, (4) da $|P(z,D)|=o(1/L)$ uniformemente. La probabilidad de cero aciertos y el primer momento dan a la vez
$$
           \mathbb E_z w_B=E[Y-1+\Pr_z(b'=0)]
                    =s_0-1+e^{-s_0}+o(1).
 \tag{16}
$$

Si $K^2\le N/L^2$, por (14) la regla se detiene en la primera prueba para todo $n$ grande. De (5) y (16) se obtiene la afirmación para todos los rellenos. El límite es positivo por la desigualdad estricta de la tangente de la exponencial. En $u=0.42,v=0.43$, cada progresión cuesta $\le1+n^{0.16}$ sitios. Hasta $n^{0.05}$ productos dan $K^2\ll n^{0.42}=o(N/L^2)$. Hay ejemplos con primos distintos en las parejas y con ese orden de productos, tomando una lista constante y la otra con $\lfloor n^{0.05}\rfloor$ primos distintos ajenos al primero, repetidos hasta completar $M$.

El caso de un solo producto efectivo ilustra el mecanismo. Todos los sitios de una progresión son distintos módulo cada tercer primo. La gran multiplicidad de la pareja obliga a que en la distribución inicial se cubra la progresión con grado fraccionario grande, aunque el grado fraccionario típico de todo $I$ esté muy cerca de $s$. En (14) las coincidencias entre progresiones diferentes también están pagadas.

## 6. Una barrera incondicional para los productos y sus repeticiones

Vuelvo a permitir $v=1/2$. Sea $\mathcal P$ **cualquier** ley sobre las etiquetas de las dos listas, independiente del perfil previo. Escribo
$$
 \beta_n(t)=\sup_D\Pr_{\omega\sim\mathcal P}\{Z_D(\omega)>t\}.
$$
Aquí el supremo se toma **fuera** de la probabilidad. Probaré que para $n$ grande
$$
 \boxed{\quad\Pr_\omega\{B(\omega)\le1/4\}
                       \le 4\beta_n(s^2/32).\quad}                      \tag{17}
$$
También se puede sustituir el supremo en estados de (6) por la sola evaluación en el estado inicial de la propia palabra literal. No hay requisito de independencia entre los puestos de la muestra.

### 6.1. El contraste con clases reales

Primero, para todos los perfiles y estados,
$$
                 V_D(z)\ge(3S_2-5U)/8=(3/8)s^2-o(1).                   \tag{18}
$$
En efecto $g(d)k_d/d\le1/8$ para $d\ge2$ por las dos primeras pendientes y $(d-1)k_d\le1/2$ desde cuatro. Como $db'-2c\ge0$ para $d\ge2$, el integrando de $J_D$ es $\ge-(db'-c)/8$. Para $d=0,1$ también vale. Se concluye por los dos recuentos de parejas.

Fijo ahora $\omega$ y **solo para exhibir un perfil adverso previo** doy a cada primo de $P$ una clase uniforme independiente. Se usa la misma clase si reaparece en $\omega$. Formo $z^\nu$ de la lectura de ese perfil, con la convención uniforme si $A=0$. Entonces
$$
                   \mathbb E_D H_\omega(z^\nu,D)\le s^2 B(\omega).       \tag{19}
$$
Para cada producto efectivo $e=pr$ escribo $S_e$ para el conjunto de sus sitios. Se tiene $F(x)/n=s^2\sum_e a_e(e/n)1_{S_e}(x)$. El paréntesis en (6) es a lo sumo uno. Como $\mathbb E_D |S_e|=n/e$ exactamente, su contribución media es a lo sumo $s^2a_e$.

La otra cota para **el mismo** producto usa (2) en todo $x\in S_e$.
$$
 \frac12+\min\left(\frac12,(d-2-y_\iota)a(y_\iota)\right)
      \le \frac{D(x)+2}{2(N-2)\nu(x)}.
$$
En efecto $y_\iota\ge(N-2)\nu(x)>0$ y se aplica el cálculo anterior a (14). El peso $s^2a_e e/n$ en $x$ es a lo sumo $A\nu(x)\le 2s^2\nu(x)$. Condicionando en los dos aciertos de $x\in S_e$, la media de $D(x)+2$ es $4+s-1/p-1/r\le4+s$, también si las otras etiquetas aparecen en las listas. Ya se ha eliminado la dependencia en $\nu$ **antes** de condicionar. Se obtiene la cota $s^2(4+s)n/(e(N-2))$. Tomando el mejor de los dos topes producto a producto se prueba (19).

En particular, en $\{B\le1/4\}$, si $Z_D\le s^2/32$, (18) da $H_\omega(z^\nu,D)\ge s^2/3$ para todo $n$ grande. Por Markov y (19), esto cuesta probabilidad $\le3/4$ en el perfil de prueba. Integrando la desigualdad contraria sobre las muestras y permutando las dos esperanzas queda (17). Para cada $a<3/8$ el mismo argumento funciona con $B\le a$, una tolerancia $t=\epsilon s^2$ tal que $a<3/8-2\epsilon$ y factor $1/(1-a/(3/8-2\epsilon))$. En ningún punto se sortean residuos al tomar el mínimo de (12).

### 6.2. Consecuencia cuantitativa

En cualquier conjunto de productos que lleve todas las parejas salvo una fracción $\lambda$ y las diagonales, la suma $K'$ de sus longitudes redondeadas cumple
$$
               B(\omega)\le\lambda+\frac{(4+s)K'}{N-2}.
$$
Así (17) trata también muestras con una cola de productos poco usados. En particular las de §5, y aun las de $K=o(N)$, necesitan una excepción de probabilidad al menos un cuarto de la suya. Si la ley da (8) con un exponente $a_n$ en lugar de $\ell$ que tiende a infinito, su probabilidad es $\le4\exp(-c a_n)$ para cierta constante $c>0$. No alcanza $\exp(-o(a_n))$. Tampoco basta alterar $o(M)$ puestos para llegar a ellas, ya que el multiconjunto de parejas pierde una fracción $o(1)$ y se aplica la versión con $\lambda=o(1)$ a la muestra inicial. En concreto, si el grueso de los productos efectivos tiene $e\ge n^\sigma$, basta $o(n^{v+\sigma-1}/L)$ productos para caer en la barrera cuando $\lambda=o(1)$. Cerca del extremo $2v$ la potencia límite es $3v-1$, la del cuadrado de $m$.

La obstrucción mide directamente la falta de visitas útiles para el pago. No supone una restricción de entropía. Una muestra puede usar muchos primos y cumplir todavía $B\le1/4$ al repetir desproporcionadamente unos pocos productos. El recíproco no se ha probado. Por ejemplo, con las dos listas formadas por el mismo único primo, (19) da cero y (18) sigue separado de cero.

Hay además una variante determinista de la prueba en la primera evaluación. Con el perfil $\mathbf 0$ se tiene $d=2$ en las parejas efectivas. Así el pago de cada sitio es $\le\min(1/2,1/(2+y_\iota))$ por (2), y $A\le s^2$ por los pisos. La cuenta de (19), ahora sin tomar media en los perfiles, da
$$
 H_\omega(z^\nu,\mathbf 0)\le s^2\sum_e
        \min\left(\frac{a_e}2,\frac{\lfloor n/e\rfloor}{N-2}\right).
$$
En particular con $K=o(N)$ la discrepancia está separada de cero para **ese solo perfil**. El cálculo con perfiles aleatorios en §6.1 proporciona adicionalmente una proporción positiva de perfiles de prueba en cada muestra con $B\le1/4$.

### 6.3. Un solo perfil fijo y una cota por el peso sobrante

Si se necesita (6) **en todos los estados**, hay una barrera más precisa. Para cada producto efectivo $e$ escribo $\ell_e=\lfloor n/e\rfloor$ y pongo
$$
 \alpha_\Delta=1-\sum_e a_e,\qquad
 \mathcal D(\omega)=\alpha_\Delta+
       \sum_e\left(a_e-\frac{s \ell_e}{N-2}\right)_+,\qquad
 \lambda=\min\{s,1/2-s\}.
 \tag{19a}
$$
Se tiene $\lambda\to\min\{s_0,1/2-s_0\}>0$. Sea $\mathbf 0$ el perfil que elige cero en todos los primos. Entonces, **para cada muestra**,
$$
            Z_{\mathbf 0}(\omega)\ \ge\
                 \frac{s^2\lambda}4\,\mathcal D(\omega)-O(1/L) .
 \tag{19b}
$$
En particular, si se conserva la comparación de (6) para ese solo perfil con fallo exponencialmente pequeño para cada tolerancia fija, el mismo tipo de cota de probabilidad alcanza a $\mathcal D\ge\epsilon$ para cada $\epsilon>0$. El efecto del cambio de $r$ puestos en $\mathcal D$ es $\le r/M$, porque es el máximo de la masa de una familia de productos y las diagonales menos un coste fijo de la familia.

En efecto, en $I$ el grado $d$ de $\mathbf 0$ nunca supera dos. Las progresiones $S_e$ de sus múltiplos de $e$ tienen $\ell_e$ sitios y son disjuntas, también entre productos que compartan un primo. Sean $\mathcal F$ los productos que aportan término positivo en (19a), $S$ la unión de sus progresiones y $k=|S|=\sum_{\mathcal F}\ell_e$. Pongo $\tau=\lambda k/(N-2)\le1$ por $\sum_{\mathcal F}a_e\le1$. Pruebo (6) en el estado $z$ que mezcla con pesos $1-\tau,\tau$ el uniforme por primo y las proyecciones de la probabilidad uniforme sobre $S$. Si $k=0$ solo uso el primero.

Se tiene $\|Y-s\|_2=O(1/L)$ uniformemente, incluso si $k$ es pequeño. Para el segundo estado (15) da el cuadrado de la norma $\le s/k+2n^{-u}+U+2sN/n$. Al multiplicar por $\tau^2$ se usa $\tau^2/k\le 1/(N-2)$. El primer estado aporta cero. Por tanto
$$
 V_{\mathbf 0}(z)\ge C_{\mathbf 0}/2-\tfrac12 E[1_{d=2}Y]
                   \ge s^2(1/2-s/4)-O(1/L).
$$
La primera desigualdad usa $k_2=1/4$ de §3 y omite el término común favorable.

Para estimar $H_\omega$ observo que $y a(y)\ge\min(y,1/2)/4$. En $[0,1/2]$ hay igualdad, en $[1/2,1]$ se tiene $y a(y)=y(2-y)/6\ge1/8$ y para $y\ge1$ basta (2). En todos los sitios de una pareja efectiva,
$$
 y_\iota\ \ge\ (1-\tau)(s-2n^{-u})+\lambda\,1_{e\in\mathcal F}.
$$
El lado derecho es $\le1/2$ y el pago en el paréntesis de (6) es exactamente $1/2-y_\iota a(y_\iota)$. Además $E F_\iota\le s^2$ por los pisos y las diagonales no pagan. De aquí
$$
 \frac{H_\omega(z,\mathbf 0)}{s^2}
 \le (1-\alpha_\Delta)(1/2-s/4)
              +\frac{s\tau}4-\frac\lambda4\sum_{\mathcal F} a_e+O(n^{-u}) .
$$
Al restar se obtiene (19b) por $1/2-s/4\ge\lambda/4$. Así se excluye, por ejemplo, que una fracción fija $\alpha>0$ de las parejas esté en una familia con $\sum_{\mathcal F'}\ell_e\le(\alpha-\epsilon)(N-2)/s$ en sucesos que cumplan el presupuesto de probabilidad de (12). Vale también con una fracción arbitraria en las diagonales incluida en $\alpha$. El resto de los productos puede ser tan diverso como se quiera. El test depende de la muestra solo a través del estado. El perfil $\mathbf 0$ se fijó antes de ella.

## 7. Cuánto cuesta agrupar por una relación aritmética

El otro límite mide la capacidad de fijar muchas etiquetas en pocas partes de una partición. Puede aplicarse cuando $B(\omega)$ no da una obstrucción.

### 7.1. Cota inferior del fallo para cualquier ley

Fijo antes del sorteo una partición de $P$ en celdas, de masa recíproca máxima $\xi$. Sean $\xi=o(1)$, $k\xi=o(1)$, y $\mathcal A_k$ el suceso de que todas las entradas salvo $o(M)$ estén en la unión de a lo sumo $k$ celdas. La tolerancia de omisiones es una sucesión determinista prefijada. Las celdas que se usan pueden elegirse **después** de observar la muestra. Para toda ley de etiquetas independiente del perfil y todo $n$ grande se tiene, con $\theta=17/20$,
$$
 \boxed{\qquad
 \beta_n(s_0^3/500)\ \ge\ \frac{s_0^3}{2000}\,
             \theta^k\Pr_\omega(\mathcal A_k).
 \qquad}                                                               \tag{20}
$$
Aquí basta el estado uniforme por primo en (6), sin optimización de estado. La prueba se aplica incluso a listas obtenidas intercambiando etiquetas y ordenándolas bajo una regla dependiente de sus valores, si se fija esa ley antes del perfil.

Marco independientemente cada celda con probabilidad $\theta$. En la unión $C$ de las marcadas elijo para todos los primos la clase **cero**. En el complemento elijo las clases uniforme e independientemente. Es una distribución de prueba prefijada sobre perfiles verdaderos. Sea $\omega\in\mathcal A_k$ y fíjese para ella una unión testigo. Con probabilidad $\ge\theta^k$ se marcan todas las celdas testigo. Condicionada esta marca, la masa $c_0$ de $C$ tiene media $\theta s+O(k\xi)$ y varianza $\le \xi s$ por independencia fuera del testigo. Luego con probabilidad condicional $1-o(1)$ se cumple $4s/5\le c_0\le9s/10$. Estimo en lo sucesivo con tal $C$ fijo, $t=s-c_0$, grados $J$ en las clases cero de $C$ y $R$ en las restantes. Denoto la esperanza en esas clases restantes por $\mathbb E_R$.

En $I$ vale $J\le2$ por $3u>1$ y por estar el centro cero fuera de $I$. En el estado uniforme $z^0$ se tiene $\mathbb E_{z^0} b'=s$. Dado que $(d-2)k_d\ge1/6$ para $d\ge3$ y $k_d\le1/4$, resulta
$$
 J_D(z^0)\ge\frac16 E[d(d-1)1_{d\ge3}]-\frac s4 C_D .
$$
Puntualmente $d(d-1)1_{d\ge3}\ge3J(J-1)R$. La única verificación con lado derecho positivo tiene $J=2,R\ge1$ y se reduce a $(R-1)(R-2)\ge0$. En cada sitio $\mathbb E_R R=t$ y $E J(J-1)=c_0^2+o(1)$. Por tanto
$$
       \mathbb E_R V_D(z^0)\ge s^2/2+c_0^2t/2-s^3/4-o(1).               \tag{21}
$$

En las parejas de dos etiquetas marcadas distintas, los cruces son múltiplos de $pr$, luego $E F_\iota\le s^2$ sin error de redondeo por arriba, incluso para $v=1/2$. Allí $J=2$, $d-2=R$, $y_\iota=s-1/p-1/r\in[0,1/2]$, y $a(y_\iota)=1/4$. Retiro el mínimo superior para obtener
$$
       \mathbb E_R H_\omega(z^0,D)
             \le s^2\big(1/2+(t-s)/4\big)+o(1).
 \tag{22}
$$
Las diagonales aportan cero y las parejas con alguna entrada fuera del testigo cuestan $o(1)$ por el recorte. Restando (22) de (21) se gana
$$
        t\left(c_0^2/2-s^2/4\right)-o(1)
                  \ \ge\ 7s^3/1000-o(1).
$$
Para $n$ grande la media de la diferencia es al menos $s_0^3/200$. La diferencia es $\le C_D\le2$. Por consiguiente la probabilidad de superar $s_0^3/500$ es al menos $3s_0^3/2000$. Al incluir el suceso de masa condicional $1-o(1)$ y las marcas del testigo queda la cota de (20) para cada muestra en $\mathcal A_k$. Se promedia en las muestras y se elige un perfil previo que alcance al menos la media. Este es el orden de los cuantificadores de (20).

Como ejemplo, con la partición en etiquetas individuales se tiene $\xi\le n^{-u}$ y $M\xi=o(1)$. Con una cota $\beta_n(s_0^3/500)\le e^{-cM}$ para $c>0$ fijo queda excluido un suceso de probabilidad $\exp(-o(M))$ en que basten $o(M)$ etiquetas diferentes para casi todas las entradas. Esto vale aun con pesos de muestreo dependientes. Con celdas de residuos módulo $h=\lfloor n^\beta\rfloor$, $\gamma<\beta<u$, se tiene $\xi\ll n^{-u}+L/h$ por suma de una progresión armónica. Se excluye de la misma manera que casi todos los productos cruzados, **incluidas las diagonales en este recuento modular**, se concentren en $o(M)$ residuos. En efecto una fila con fracción $1-o(1)$ dentro de esos residuos obliga a que casi todas las etiquetas derechas estén en sus traslaciones multiplicativas por la inversa de la etiqueta izquierda módulo $h$. Una columna da lo mismo en el otro lado. Todos los primos de $P$ son invertibles módulo $h$.

### 7.2. Un ejemplo que conserva la cola en una ley dependiente

En la banda $u=0.368,v=0.369$ se tiene $\gamma=0.0535$. Pongo $h=\lfloor n^{0.28}\rfloor$, $W=\lfloor n^{0.35}\rfloor$. La celda de un primo $p$ es la pareja
$$
                  \big(\lfloor p/W\rfloor,\ p\bmod h\big).
$$
En cada grupo completo de §4 sorteo una celda con su masa $\mu$ y luego las $b$ etiquetas independientemente según $\mu$ condicionada a ella. Los grupos de ambos lados se sortean independientemente. Se conserva la marginal $\mu$ de cada coordenada, como requiere (8). En un rectángulo de dos grupos, los $b^2$ productos son congruentes módulo $h$ y los cocientes entre ellos son $1+O(n^{-0.018})$. El módulo excede la longitud $\le1+n^{0.264}$ de cada progresión de cruces. Se permite que $b$ vaya de 2 a $L$.

Incluso se pueden exigir etiquetas distintas en todos los puestos con probabilidad $1-o(1)$ en esta ley. Dos de grupos diferentes coinciden con probabilidad $\le \max\mu=O(n^{-u})$ y bastan $O(M^2)$ pruebas. Para dos del mismo grupo la probabilidad es a lo sumo $\sum_B\max_{p\in B}\mu(p)$, sumando las celdas no vacías, pues en cada una la suma de cuadrados no supera el máximo por su masa. Por cada intervalo de índice $j\ge1$ se usan a lo sumo $h$ celdas con máximo $\le1/(sjW)$. La suma es $O(hL/W)$ y hay $O(Mb)$ pruebas. Se tiene $Mb hL/W=o(1)$. El evento de estructura con etiquetas distintas tiene, bajo la ley producto original, probabilidad $\exp(-\Theta(M\log n))$. Para la cota superior, cada celda tiene masa $\mu$ a lo sumo $(1+W/h)/(s n^u)$, una potencia negativa. Tras el primero del grupo, se exigen $2\ell(b-1)$ coincidencias de celda. La inferior sigue de cualquier realización posible, pues cada puesto tiene probabilidad al menos $1/(sQ)$.

En esta misma partición $\xi\ll n^{-0.298}$, luego $\mathcal A_{2\ell}$ es seguro en la ley por grupos dejando los restos de lado y $2\ell\xi=o(1)$. Por (20) el fallo de la comparación a la tolerancia fija indicada es al menos $\exp(-O(\ell))$, y (8) da $\le\exp(-\Omega(\ell))$. Así la dependencia permite imponer una relación de coste inaccesible por el anexo A sin perder el orden de la cola si $b$ es fijo. Si $b$ crece, la pérdida del factor $b$ en ese orden para esta comparación es necesaria. No se garantiza el mismo límite inferior de fallo para el valor final redondeado.

En el evento de etiquetas distintas $B(\omega)=1$ para $n$ grande. Cada producto pesa $1/M^2$ y $(4+s)n/(e(N-2))\ge (4+s)n/(Q^2 N)\gg 1/M^2$. Esta familia escapa de (17) pero no se dispone de una cota positiva sobre los rellenos. La propiedad de que coincidan los pasos módulo $h$ no fija los orígenes de las progresiones módulo $h$.

### 7.3. Si se agrupan también las respuestas

Una variante reduce el conjunto de **palabras completas** que habría que estudiar. Tomo $u=0.45$, $v=0.451$, $b=L$, $h=\lfloor n^{0.21}\rfloor$, $W=\lfloor n^{0.44}\rfloor$. Considero palabras con las $2M$ etiquetas distintas y, dentro de cada grupo, constantes las cuatro cantidades
$$
      \lfloor p/W\rfloor,\quad p\bmod h,\quad
      \lfloor j_p/W\rfloor,\quad j_p\bmod h,\qquad 0\le j_p<p.
$$
Sea $R_{\rm grupos}$ el mínimo de la pérdida de salida de §3 entre todas estas palabras. Entonces
$$
                 w_*\le R_{\rm grupos}\le(39/25)w_*+O(1/L).
$$

En efecto, para cada perfil previo fijo particiono $P$ por esas cantidades con sus respuestas literales. Hay $O(h^2(1+n^v/W)^2)=O(n^{0.442})$ celdas. Uso dentro de cada grupo la ley de §7.2 con esta partición. Se conserva (8) para este perfil porque siguen siendo exactas las marginales de todas las coordenadas y los grupos son independientes. No se propone aquí una misma ley de etiquetas para todos los perfiles.

Con $\gamma=0.1765$ la probabilidad de coincidencia entre grupos es $O(M^2 n^{-u})=o(1)$. Dentro de cada grupo la probabilidad de alguna repetición es $O(b^2 n^{0.442-u})$ por la suma de máximos de §7.2. Con probabilidad $1-o(1)$ bastará sustituir a lo sumo la fracción $L^{-2}$ de los grupos, por Markov. Se sustituyen enteros los grupos defectuosos, tomando grupos nuevos sin reposición y con sus respuestas literales. Quedan disponibles al menos $N-2M-O(b n^{0.442})\gg M$ etiquetas agrupables, aun tras descartar los sobrantes de menos de $b$ por celda. Aplicar (11) con $\eta=1/L$, $r\le 2M/L^2$ y el perfil minimizante da la afirmación.

Aquí dos observaciones cualesquiera $(p,j_p),(p',j_{p'})$ de un grupo tienen un representante racional común de forma especial. Con $a=(p'-p)/h\ne0$, $c=(j_{p'}-j_p)/h$ se tiene
$$
 a j_p-cp=a j_{p'}-cp',\qquad |a|,|c|\le W/h.
$$
Dividir por $a$ da las dos clases módulo sus primos, con denominador $\ll n^{0.23}$ y numerador $\ll n^{0.681}$. Si $x=j_p+ip$ e $y=j_{p'}+i'p'$ aciertan también una misma clase de otro primo $r$, e $i\equiv i'\pmod h$, entonces $hr\mid x-y$. Cuando $x\ne y$ no pueden además acertar una misma clase de ningún cuarto primo $q$, pues $hrq>n$. Esto impone una restricción aritmética para todos los rellenos de esta familia. Falta controlar los índices que no cumplen esa congruencia, que pueden ser la mayoría.

## 8. La separación en las rondas originales de B-346

Las barreras de §§6–7 son para una comparación nueva. Ahora conservo exactamente el aprendizaje de [B-346 §§2–4](../etiquetas_previas/informe.md), sin cambios de datos y con $\rho=1/L$, variantes A y B. Aquí se usan las parejas **dentro de cada ronda**, con las dos listas de $m$ posiciones de esa ronda. Los promedios de §1 sobre $M^2$ parejas no intervienen en esta sección.

### 8.1. Enunciado sobre el pago observado

Sean $a_{t,e}$ la frecuencia del producto efectivo $e$ entre las $m^2$ parejas de la ronda $t$ y $\operatorname{av}$ la media en $1\le t\le T$. Fijo
$$
 d_0=3u-1,\qquad \Delta=\frac{s_0^2}{(2+2/s_0)^2},\qquad
 \sigma=\frac{d_0s_0\log 2}{16},\qquad c_*=\frac{\sigma\Delta}{512}.
$$
Sea $\mathcal E$ el suceso de que exista una familia $\mathcal F$ de productos efectivos, elegida incluso a posteriori, tal que
$$
          |\mathcal F|\le c_*L^2,\qquad
      \operatorname{av}\sum_{e\in\mathcal F} a_{t,e}\ge1-\Delta/16.       \tag{23}
$$
La segunda condición cuenta las diagonales entre las parejas no cubiertas.

Para el observable $Z_t$ de B-346 §3.2 denoto por $\mathbb E_\mu Z_t$ la predicción con dos listas frescas independientes de ley producto $\mu$, conservando el estado **real** al entrar en la ronda. Es la predicción que interviene en (6) de B-346. Defino
$$
          W_D=\operatorname{av}(\mathbb E_\mu Z_t-Z_t).
$$
Para cualquier ley de las etiquetas fijada con independencia del perfil y para $n$ grande, en cada una de las variantes A y B se cumple
$$
       \boxed{\qquad
       \sup_D\Pr\{W_D>\Delta/2\}\ \ge\ (\Delta/8)\Pr(\mathcal E).
       \qquad}                                                          \tag{24}
$$
Cuando $v<1/2$, el perfil $\mathbf 0$ satisface $W_{\mathbf 0}>\Delta/2$ en **cada** realización de $\mathcal E$. La generalidad en la ley permite ordenar previamente los lotes de etiquetas mediante cualquier regla que las mire todas. En una ley dependiente $\mathbb E_\mu$ puede ser distinta de la esperanza condicional real. La prueba identifica el coste de seguir usando la predicción de B-346, aunque se encuentre otra manera de demostrar concentración.

### 8.2. Prueba usando las clases efectivamente entrenadas

Para $0\le a\le\lfloor n^{1+d_0/2}\rfloor$ tomo el perfil previo $D_a$ de clases $-a\bmod q$. En $I$ se tiene $1\le x+a<n^{3u}$ eventualmente. Por tanto $D_a(x)\le2$. Todas las parejas efectivas $e=pr$ aciertan en
$$
             S_e(a)=\{x\in I:e\mid x+a\},\qquad
             c_e(a)=e|S_e(a)|/n\le2 .
$$
En tales sitios ninguna tercera clase verdadera acierta. En particular $B_q^*=0$ en (3) de B-346 para todas las posibles listas frescas y reales. Los precios, incluidos los recortes, son los mismos en ambos cálculos de $Z_t$ por estar fijados por el pasado. Así, con $P_t$ el $P^*$ de esa fórmula,
$$
               W_{D_a}=\operatorname{av}(P_t-\mathbb E_\mu P_t).
 \tag{25}
$$

En lo que sigue la pendiente se denota por $a_{\rm ant}(y)=k_{2+\lfloor y\rfloor}$ con las tablas respectivas de B-346, sin interpolar. Para A pongo $\kappa=1$ y para B $\kappa=1/2$. En ambos casos
$$
       0\le y a_{\rm ant}(y)\le\kappa-(2+y)^{-2},\qquad
       \lim_{y\to\infty}y a_{\rm ant}(y)=\kappa .
$$
En A basta $1-y/(2+\lfloor y\rfloor)\ge1/(2+y)$. En B la diferencia con $1/2$ es al menos $1/4$ para $0\le y<1$ y $1/6$ para $1\le y<2$. Desde $j=\lfloor y\rfloor\ge2$ es al menos $1/(j+1)^2$. El límite se sigue de las mismas fórmulas.

Al cancelar $s^2pr$ en la predicción fresca, cada sitio de grado dos aporta dos veces $y a_{\rm ant}(y)$, con $y\le Y$. Escribo $C=C_{D_a}=s^2+o(1)$ y recuerdo que $EY\le s+N/n$. Por convexidad de $(2+Y)^{-2}$, condicionando al conjunto de medida $C/2$ de tales sitios,
$$
        \mathbb E_\mu P_t
             \le \kappa C-\frac{C}{(2+2(s+N/n)/C)^2}
             =\kappa s^2-\Delta+o(1).
 \tag{26}
$$
Esta cota vale para **todo** estado, incluso si se llega a él con muestras sesgadas.

El hecho clave es que en los sitios de productos repetidos el aprendizaje obliga a que $y$ sea grande gran parte del tiempo. Fijados $e=pr$, $x\in S_e(a)$, sea $y_{t,e}(x)$ la suma de las probabilidades en las clases de $x$ para los primos ajenos a $e$ al entrar en la ronda $t$. Para cada constante $H>0$ se cumple
$$
 \frac1T\#\{t:\ a_{t,e}\ge n^{-d_0/2},\ y_{t,e}(x)\le H\}
                                      \le \frac{8}{\sigma L^2}.         \tag{27}
$$

Para probarlo uso la trayectoria de los pesos de **las clases de $x$** en cada primo, sean verdaderas o no. Sean $A_{q,j,t}$ y $\widehat C_{q,j,t}$ los pagos y precios calculados por la regla en (2) de B-346. Se tiene $0\le \widehat C_{q,j,t}\le3$. Con $l_c(z)=L\log(1+(z-c)/L)$, la suma
$$
             B_t(x)=\sum_q q^{-1}l_{\widehat C_{q,j,t}}(A_{q,j,t}),
                       \qquad j=x\bmod q
$$
es siempre $\ge-6s$. Además $\operatorname{av}B_t(x)\le1/L+\operatorname{av}P_t\le2$ para $n$ grande. En efecto el peso final de la clase de $x$ en cada primo queda acotado por la suma final de sus pesos, de valor inicial $q$. Tomando logaritmos, el peso inicial cuesta $\sum_q(\log q)/q\cdot L/T\le1/L$. Cada factor de aumento de la suma usa la media en el estado de entrada. Por $\log(1+t)\le t$, descartar los precios en esta media da la predicción $P_t$ en las listas **reales**, acotada por $2s^2$. Esta comparación determinista sirve simultáneamente para cada $x$ sin gasto de probabilidad.

En toda ronda contada en (27), para $q\notin\{p,r\}$ se tiene
$$
  A_{q,x\bmod q,t}\ \ge\
       q s^2 a_{t,e}(e/n)a_{\rm ant}(y_{t,e}(x))\ \gg_{H,u,v}\ n^{d_0/2}.
$$
La suma en los sitios del pago real incluye a $x$, y las dos orientaciones de $e$ dan el mismo sumando. Se usó $qpr/n>n^{d_0}$. Así $l_c(A_{q,x\bmod q,t})\ge L(d_0/4)\log n\ge (d_0\log2)L^2/8$ para $n$ grande. La suma de los recíprocos de esos $q$ es $\ge s_0/2$. Por tanto $B_t(x)\ge\sigma L^2-6s$ en esas rondas, y las dos cotas anteriores prueban (27).

Tomo $H$ de modo que $y a_{\rm ant}(y)\ge\kappa-\Delta/64$ para $y>H$. Para una familia de (23) el coste en $\operatorname{av}P_t$ de los sitios con $y\le H$, comparando con el tope $\kappa$, es a lo sumo
$$
    2s^2 |\mathcal F|\left(n^{-d_0/2}+\frac8{\sigma L^2}\right)
                        \le \Delta/32+o(1).
$$
Se aplica (27) **a cada sitio** antes de sumar con peso $e/n$, usando $c_e(a)\le2$. Esto evita un factor del tamaño de la progresión. El coste en los restantes sitios es $\le 2s^2\Delta/64$. Los productos no seleccionados pagan una cantidad no negativa. Por consiguiente
$$
  \operatorname{av}P_t\ \ge\
        \kappa s^2\operatorname{av}\sum_{e\in\mathcal F}a_{t,e}c_e(a)
                         -\Delta/16-o(1).                               \tag{28}
$$

Para $v<1/2$ todos los $c_e(0)$ son $1+o(1)$ uniformemente, de modo que (23), (25), (26) y (28) dan $W_{\mathbf 0}\ge7\Delta/8-o(1)$. En todo el dominio, para $a$ uniforme en el rango elegido se tiene $\mathbb E_a c_e(a)=1+O(n^{-d_0/2})$ contando los valores posibles de $a$ para cada $x\in I$. Esta media se usa **después** de (27) y (28), que eran uniformes en el aprendizaje con cada perfil. La familia de (23) se elige mirando solo las etiquetas. Para cada muestra de $\mathcal E$ resulta $\mathbb E_a W_{D_a}\ge3\Delta/4$ para $n$ grande. Como $W_{D_a}\le2$, la probabilidad en $a$ de superar $\Delta/2$ es al menos $\Delta/8$. Integrar en las muestras y seleccionar un solo $a$ previo da (24).

En consecuencia, si se conserva la cola de B-346 para la desviación respecto de esa predicción a tolerancia fija, la probabilidad de (23) es $\le\exp(-\Omega(M))$. Incluso lograr que $1-o(1)$ de las parejas sean de una familia de ese tamaño tras $o(M)$ cambios arbitrarios implica ya (23) en la muestra original. Cambiar una posición afecta a lo sumo $m$ de las $Tm^2$ parejas. La conclusión es sobre el pago en las trayectorias reales. Para este ensayo no hace falta tomar supremo en los estados. Una cota por otra vía que emplease directamente la pérdida de la salida queda abierta.

### 8.3. Una familia que fuerza en A cambiando solo la salida

En $v<1/2$, supóngase ahora que, entre todas las rondas, hay a lo sumo **un** producto efectivo. Para cualquier relleno coherente, la pérdida esperada del estado de entrada en cada ronda de A es $s_0-1+e^{-s_0}+o(1)$ uniformemente. Además hay una **salida entera determinista** con ese mismo límite, que sigue dando la garantía $w_{\rm sal}\le5w_D+o(1)$ en las lecturas buenas de A del anexo A.

En efecto si el producto es $e=pr$, sea $S$ su progresión de cruces, de longitud $k=n/e+O(1)\to\infty$. Los sitios de $S$ son distintos módulo cada tercer primo $q$ por unicidad triple. Las clases de $p,r$ se mantienen uniformes en A, pues no cobran en ese producto y no hay precios. En cada $q$ restante, las $k$ clases de $S$ reciben todas el mismo multiplicador y el resto conserva el peso inicial. Por inducción, al empezar cada ronda las $k$ clases de $S$ son equiprobables entre sí en cada $q$. Esto hace constante $y$ sobre $S$ y por ello también lo es el nuevo multiplicador en esas clases, ya que cada una se encuentra con $S$ en un solo sitio. Todas las otras parejas son diagonales. Como los multiplicadores son $\ge1$, el máximo en $q$ es $\le1/k$. Con ningún producto efectivo todas las clases se mantienen uniformes.

Por tanto $V$ de (15), calculado con estos estados, es $O(s/k+n^{-u})$ si hay producto, y $O(n^{-u})$ en el caso vacío. La segunda línea de (15) solo usa $V$ y el resto chino y se aplica sin exigir la misma proyección para todos los primos. La prueba de (16) da la pérdida anunciada. Como modificación de la salida se toma la ronda de menor pérdida esperada y se usa (5). En A la cota superior por la media de esas pérdidas es suficiente para aplicar (11) de B-346, aun con los cambios del anexo A. Este redondeo conserva la pérdida aquí hasta $o(1)$ y evita deducir una cota inferior para un perfil de una mera esperanza. La salida preferente del anexo B conserva su propio análisis de §2.

## 9. Fuentes, comprobaciones y relevo

### 9.1. Dependencias

Cotejé los dos anexos de la lectura de B-346 con sus demostraciones, el alcance de ese trabajo y las versiones de la actualización, precios y salida que realmente usan. Para el precio C de §2 son relevantes la ley producto de B-199 §§4.1–4.4 y sus dos certificados. La regla de §§3–7 emplea solamente el certificado B, reconstruido en (10) con la precisión de la revisión de B-197. Reconstruí las pruebas de las estimaciones de primos, de las consultas de B-190 que uso y de los cambios en el pago de B-346. B-345 contextualiza la estimación en esperanza. Las lecturas de los demás antecedentes se limitaron a los relevos, la evidencia y las partes pertinentes. Consulté de forma selectiva el diario y la tabla histórica. Las primeras siete filas son las fuentes de la ficha B-349. Las huellas se tomaron en la copia asignada, sin remoto Git.

| Archivo | SHA-256 |
|---|---|
| [docs/research/bottleneck-brief.md](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [research/packets/etiquetas_previas/alcance.md](../../../research/packets/etiquetas_previas/alcance.md) | `52998f147b7fa215baf875b6409e09af91ceb1e0ee31978a0bd4e4d6afdf41a3` |
| [research/packets/etiquetas_previas/informe.md](../../../research/packets/etiquetas_previas/informe.md) | `fb0a9ba79268a44099650767059fcedd39232e7741ee4616274d6e69dc7acda0` |
| [research/reviews/lectura_previas346/informe.md](../../../research/reviews/lectura_previas346/informe.md) | `d65af2e2e15b134b88f3b7b4ef6ef506248284c56cbfaa741236e420c566b2ef` |
| [research/packets/semilla_global/alcance.md](../../../research/packets/semilla_global/alcance.md) | `82c8a3e062574b107c7984039f26b81e519fb13e005bb925f1f0b720bb2a9a93` |
| [research/packets/recuperacion/alcance.md](../../../research/packets/recuperacion/alcance.md) | `a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0` |
| [research/packets/penalizacion/alcance.md](../../../research/packets/penalizacion/alcance.md) | `18471051003fbb4bd2087fe6bfec5b42cee03c86ca419698a74ed52054746277` |
| [research/packets/semilla_global/informe.md](../../../research/packets/semilla_global/informe.md) | `38e0da39773461a4211e630dbd5eca7643c7b69d8d22198a8076680c8f072d02` |
| [research/packets/recuperacion/informe.md](../../../research/packets/recuperacion/informe.md) | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| [research/packets/penalizacion/informe.md](../../../research/packets/penalizacion/informe.md) | `40e289824d774c18b8393d0caf386fe15dc535fe3f1cf02456d581c67f4aa71b` |
| [research/packets/comun_precio/informe.md](../../../research/packets/comun_precio/informe.md) | `b24c465e3c84252ff6dc64d4c35ca1decc51d8972c6cf91bec87f2aff92bb4c0` |
| [research/reviews/penalizacion/precision.md](../../../research/reviews/penalizacion/precision.md) | `f37bd34a2e82dbd997487dea1dc15785a21b6da0fd97bcea73a70a37822d196c` |
| [research/packets/comun_precio/alcance.md](../../../research/packets/comun_precio/alcance.md) | `cfb9b6231989808e632a3c4a0f685d860e40bca04c733a4e123e3a352bff63ab` |
| [docs/STATE.md](../../../docs/STATE.md) | `c2ba07993a19fbf3cf3e7876d3d667d3925202eca2defa5e0ccdeb9f5f367780` |
| [docs/research/priority-state.json](../../../docs/research/priority-state.json) | `2b3254a68983390e16ba52c14655e346fcf9837586a17ac02cdd2839b0d6eb1e` |
| [research/packets/etiquetas_previas/verificar.py](../../../research/packets/etiquetas_previas/verificar.py) | `1358dcc1af4cd8ed66a8530a1c60febdbbb90d5ce9a486c60e8fb4d0419efff4` |
| [research/packets/semilla_global/verificar.py](../../../research/packets/semilla_global/verificar.py) | `c3da34bf5cd25568d76f33c07ba622de6e6d8c1dabc8c04bdbdaff632478713b` |
| [research/packets/recuperacion/verificar.py](../../../research/packets/recuperacion/verificar.py) | `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e` |
| [research/packets/penalizacion/verificar.py](../../../research/packets/penalizacion/verificar.py) | `19119b951d12f30fea59b450741ac4ceb4fa5f2c78f1e86a3e1c68f93aad8af6` |
| [research/packets/comun_precio/verificar.py](../../../research/packets/comun_precio/verificar.py) | `b8afe1e9e886223452c74f489906f547758d7809e00965c49197d828c23c44d6` |
| [research/packets/muestras_forzadas/verificar.py](../../../research/packets/muestras_forzadas/verificar.py) | `dbbfe085652627cc7dce8fa9195919f591a7791471c60c73e7dd24e1b332ade8` |
| [research/reviews/lectura_previas346/control.py](../../../research/reviews/lectura_previas346/control.py) | `42359e8612f38b7ce85c53ace3a47b40e63ef045da0b1fc3f619d5aef9e43105` |

### 9.2. Controles

Ejecuté los siete controles de la tabla con Python 3.12.14 y Git 2.56.1, en modo ordinario y optimizado, con y sin la alteración deliberada. Con límites por ejecución de siete segundos de pared, siete de CPU y $2\,000\,000\,000$ bytes de espacio de direcciones, las 28 ejecuciones dieron códigos 0 y 10 según correspondía y la misma salida byte a byte entre ambos modos, sin texto por la salida de errores. Las dos ejecuciones positivas de este paquete tardaron 3.625 y 4.262 segundos en la última comprobación. Para reproducir las comprobaciones sin los límites locales se puede usar

~~~sh
for f in research/packets/{etiquetas_previas,semilla_global,recuperacion,penalizacion,comun_precio,muestras_forzadas}/verificar.py research/reviews/lectura_previas346/control.py
do
  python3 -B "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f"
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/muestras_forzadas/verificar.py
git diff --check
python3 tools/check_public.py
~~~

El control nuevo trabaja con enteros y racionales. Con $n=997$ y seis primos revisa los $29\cdot31$ rellenos de un producto efectivo. Para cada uno enumera el soporte de la ley de perfiles, ejecuta el redondeo en ambos sentidos y calcula la derivada máxima con su precio. De los 899 casos, 801 tienen un sitio y 98 tienen dos. La salida pierde al menos $24/997$ y la derivada máxima es $142/74775$. Además se comprueban el recorte, la media en clases reales de (19) con repeticiones y diagonales, un ejemplo de 131 primos con tope no trivial, los 625 resultados de cuatro grupos dependientes en su interior, el contraste de las celdas marcadas, una evaluación de (19b) conservando el error exacto en $V$, y doce rondas de la actualización A con dos sitios, verificando el pago agregado, la simetría de las clases y una separación observada en (25). En esas rondas se suman los pisos de $10^7$ veces cada diferencia. La prueba negativa deliberada reduce de dos a uno los divisores admisibles de cada diferencia en (13). Las salidas son

~~~text
CONTROL_OK (((1, 801), (2, 98)), 24, '142/74775') 1569 [('1', 432055), ('3/4', 330868), ('0', 0)] (131, 50768, 337261) (625, '483605/13026013') 99284813407397/20017115726689302 (39900, 9802) (12, 1101191)
VIOLATION: un divisor por diferencia en (1, 900), 8 visitas > 7
~~~

SHA-256 de la primera salida con salto de línea final, ffeb5085238879d734b6dd941a9164988b482a9e27bf5ad8cfda7ab1938d737b. De la segunda, a82c114acd54055039ccb3a90648ffd6d2dbabd9e94210ad9417f580c6abb104. Son controles finitos de mecanismos de la prueba. Las desigualdades asintóticas requieren la demostración escrita. Quedan pendientes el dictamen independiente y cualquier verificación formal. El trabajo se hizo sobre la copia indicada en la cabecera. La referencia de integración local avanzó durante el trabajo y corresponde al orquestador cotejarla al integrar.

### 9.3. Primer paso siguiente

La separación está localizada. Se puede obligar a perder para **todos** los rellenos cuando hay pocos productos, pero en ese régimen fallan tanto la comparación uniforme nueva como la predicción original de A y B bajo las condiciones de (23). La ley con grupos de §7.2 ofrece una familia de coste accesible con productos repartidos y una relación aritmética que persiste en bloques completos. Falta una cota sobre su mínimo. La prueba no da margen incondicional para el #688.

Un ensayo discriminante es tomar dos etiquetas de un grupo de §7.3 y una tercera exterior. En las dos progresiones de cruces con la tercera, sumar con los pesos de (4) las parejas de sitios distintos que caen en una misma clase de una cuarta etiqueta. La parte de índices congruentes módulo $h$ es exactamente cero por §7.3. El primer término sin controlar es el de índices incongruentes, en especial cuando se suman todas las parejas interiores a un grupo y la cuarta clase se elige tras mirar todas las progresiones. Una estimación útil tendría que valer para esos máximos y todas las palabras agrupadas. La mera media en la cuarta clase o en los orígenes libres deja pendiente precisamente esa elección.
