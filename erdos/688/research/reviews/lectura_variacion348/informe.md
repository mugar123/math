# B-348 · Revisión de la variación, los detectores y la suma cúbica

**Dictamen favorable como prueba escrita en las franjas declaradas.** Reconstruí los §§1–8 del [informe de autor](../../packets/variacion_filas/informe.md) y cotejé su [programa](../../packets/variacion_filas/verificar.py). Hay dos precisiones de alcance. En §1.3 la recuperación asintótica usa la masa de visitas de (2), y el signo exacto requiere los dos totales de la fila. En §6.3 el recuento por clases de $P$ presupone una regla fijada para el filtro. Doy por separado un argumento que permite variar también ese filtro. El factor tres de (7d) ya estaba en B-210 y B-275.

En (7e), los mínimos de la variación media y de la pérdida en las tres franjas tienen límite inferior positivo en las mismas condiciones. **La positividad de esos límites sigue abierta.** El ejemplo que oculta la variación a las pruebas de (10) tiene pérdida positiva. En (32) queda una diferencia de factor $(1-\pi_0)/s_0>1$ entre la cota superior disponible y el umbral. Se mantiene la cota general $\limsup\varepsilon_n\le 1/e$ del #688.

## Encargo y ediciones

Codex, revisión matemática independiente `lectura_variacion348`, lote 253 del 28 de diciembre de 2026 UTC. La producción es de Codex `variacion_filas`, lote 247. Numeración del informe de autor.

| Referencia | Revisión de Git o SHA-256 |
|---|---|
| Reserva de lectura, versiones 148/15/314 | `67f492539a6f04773be9bb6894ee9ee46420d2e3` |
| Copia `r20/lectura_variacion348`, mismas versiones | `ce96ab449bc5e8505c8a5cb16cd6c9f6c5955def` |
| Clave del encargo | `4131b33253562f7c7b2c0a0613aaf31f974a90a00cbe0a95f84116363a08917d` |
| Edición de producción integrada | `43870f92dac4be510cc8fd36f06625357d7a3e16` |
| `research/packets/variacion_filas/informe.md` | `f4fb3bece1bc3449cab4d7edd16dfe15ac269ec590b54ab0f202569e121cc7ff` |
| `research/packets/variacion_filas/verificar.py` | `ef4ed53859e0cea1f2a1d3d4ce77598c6d99a25d7ab0be74c7961bdf4a532936` |

Entre reserva y copia solo cambia la asignación del catálogo. La versión integrada y la copia de revisión coinciden en los dos ficheros de autor. Se añadió el recibo del control. Al principio contrasté la regla de una sola clase por primo con la relajación de elegirla en cada fila. Busqué después una pérdida de uniformidad al elegir frecuencias próximas, un fallo de los recortes y un término no despreciable al retirar diagonales. El criterio de cierre fue localizar una falsación o reconstruir las implicaciones con los errores y el orden exacto de las elecciones.

## 1. De los sitios del intervalo a las visitas y vuelta

### 1.1. Hipótesis y margen condicional

Fijo tres franjas completas disjuntas $C=P,A,B$ de primos $n^{u_C}<q\le n^{v_C}$ con $1/e<u_C<v_C<1/2$ y $v_A<u_B$. Pongo $u=\min u_C$, $v=\max v_C$, $Q=P\cup A\cup B$, $R=A\cup B$. Se elige **una clase por primo en $[1,n]$**, con indicador $X_q$. Uso $D_C=\sum_{q\in C}X_q$, $g_C=(D_C-1)_+$, $s_C=\sum_{q\in C}1/q$, la media $E$ en el intervalo y $w=E g_Q$. Las estimaciones deterministas de este apartado son uniformes en esas clases, haya o no cobertura.

La suma de los logaritmos de primos hasta $x$ es $O(x)$ por el binomio central en $(h,2h]$ y la suma sobre $h$ potencia de dos. Separar en $\sqrt x$ da $O(x/\log x)$ primos. En $\log(\lfloor x\rfloor!)$, reemplazar las primeras potencias por $x/q$ y retirar las demás cuesta $O(x)$ por la primera cota y $\sum_{j\ge2}\log(j)/(j(j-1))<\infty$. La integral de $\log t$ da entonces $\sum_{q\le x}\log(q)/q=\log x+O(1)$. Al sumar por partes contra $1/\log x$ la cola del error integrado es $O(1/\log x)$. Así la masa en $(n^a,n^b]$ es $\log(b/a)+O_{a_0}(1/\log n)$ para $a_0\le a\le b\le1$ con $a_0>0$ fijo. Escribo $\pi_0,\alpha,\beta$ para los tres límites de $s_P,s_A,s_B$. Son positivos y su suma es inferior a $1-\log 2<1$.

Para $p\in P$, $1\le r\le p$, la posición $x=r+pi$ se recorre en $0\le i<M=1+\lfloor(n-r)/p\rfloor$. La clase de $q\in R$ se induce por la biyección $z\mapsto (z-r)p^{-1}\pmod q$. Se incluye $r=p$. La media $U$ en la fila da a cada índice peso $1/M$. Para las restricciones $d_C$ de $D_C$, $C=A,B$, se tienen
$$
 N_C=\sum_i d_C(i)=M s_C+O(|C|),\qquad |C|/M,\ q/M\ll n^{2v-1}.
$$
Además $M/n^{2u}\ll n^{1-3u}=o(1)$, luego dos etiquetas distintas se cortan a lo sumo una vez en la fila. El cociente mínimo entre una longitud de $A$ y una de $B$ es al menos $(1-o(1))n^{u_B-v_A}$. Uso $\mu_C=d_C/N_C$, $\Delta=\tfrac12\sum_i|\mu_A(i)-\mu_B(i)|$ y $\delta=U(d_A+d_B>0)$. En la media con barra se toman los orígenes verdaderos $r_p$ y pesos $1/(p s_P)$.

El resto chino con error de una unidad por pareja en el intervalo original da $E D_C(D_C-1)=s_C^2+O(n^{2v-1}+n^{-u})$ y $E D_A D_B=s_As_B+O(n^{2v-1})$. En la estimación superior de los términos cuadrados ayudan tanto la diagonal retirada como $g_C^2=D_C(D_C-1)-g_C$. El coste $D_A D_B-g_Ag_B$ es $(D_A+D_B-1)1_{D_AD_B>0}\le g_Q$. Así recupero la versión finita de [B-342, lectura §1](../lectura_filas342/informe.md)
$$
 E(g_A/s_A-g_B/s_B)^2
 \le 2w/(s_As_B)+n^{-1}(|A|/s_A+|B|/s_B)^2.
$$
Con $d=D_P$, $y=D_R$, $h_0=Ed1_{y>0}$, tenemos $h_0\le w$ y $E d^2=\pi_0+\pi_0^2+o(1)$. Por Cauchy, $E d|D_A/s_A-D_B/s_B|$ queda acotado por la raíz del producto de las dos cotas cuadráticas más $h_0(1/s_A+1/s_B)$. Esta media se obtiene sumando las discrepancias en las filas con pesos $M/n$. Cambiarlos por $1/p$ cuesta un error relativo $O(n^{v-1})$. Cada normalización de medida cuesta en norma uno $|N_C/(Ms_C)-1|=O(n^{2v-1})$. Al dividir por $2s_P$ salen exactamente los coeficientes $L,J$ de (3). También
$$
 s_P\bar\delta=(1+O(n^{v-1}))h_0.
$$
Esto recupera [B-342 (4)](../../packets/filas_desiguales/informe.md). Los grupos de etiquetas en sus (13)–(20) se consultan por trayectoria. Aquí la prueba se evalúa en el sitio y puede ignorar las etiquetas. La cercanía de medidas no garantiza la predicción de B-342.

Si uniformemente $\bar\delta+\bar\Delta\ge\gamma-o(1)$, se resuelve $L\sqrt w+(J+1/\pi_0)w\ge\gamma-o(1)$ en $\sqrt w\ge0$. La raíz positiva al cuadrado es (4). En general, si $w\ge\omega-o(1)$ con $\omega>0$, para todo corte fijo $e^{-1-\omega}<c<1/e$ se incluyen eventualmente las tres franjas. La capacidad de todas las clases de $(n^c,n]$ es $(-\log c+o(1))n$ con redondeos por $O(n/\log n)$. El exceso solo crece al añadir clases. Quedan al menos $(1+\log c+\omega-o(1))n$ huecos. Una cobertura en un corte mayor se extendería a este corte. Hacer descender $c$ da la cota condicional $e^{-1-\omega}$ sin presuponer que se alcance el supremo. En una sucesión con $c_n\to1/e$ y $o(n)$ huecos la misma identidad impondría $w=o(1)$.

### 1.2. Núcleo positivo y máscara ortogonal

Para $3\le T\le M$, $m=\lceil M/T\rceil$ y $|S|=m$, el cuadrado de (5) tiene media uno, valor $m$ en cero y multiplicador $|S\cap(S+h)|/m$ por expansión. Si $S$ es una progresión de paso invertible se usan a lo sumo $2m-1$ modos antes del recorte final. El término diagonal ya hace $F_S=1$ donde $d_A\ge T$. La entrada recortada tiene media a lo sumo $T U(d_A>0)$, y la masa perdida bajo $\mu_A$ está acotada por esa cantidad dividida por $N_A/M$. Como $0\le F_S\le1$, pasar a $\mu_B$ cuesta a lo sumo $\Delta$. Esto prueba (6) y al promediar con $T$ fijo da (7). Para $T\to\infty$ con $Tw\to0$, uso la fórmula relativa de $s_P\bar\delta$ de arriba y $N_A/M\ge\alpha/2$ eventualmente. Así se evita multiplicar un $o(1)$ aditivo por $T$. Ambas medidas responderían cerca de uno en media, frente a una respuesta uniforme decreciente.

En (7a) cada modo tiene probabilidad $1/T$ de seleccionarse, incluso en el bloque final incompleto. La independencia por pares entre bloques anula los términos cruzados de la varianza centrada. Cada varianza de bloque se mayoriza por su segundo momento, con suma $\|G\|_2^2/T\le T\delta$ por Parseval. Para $T$ primo la forma afín común de §1.3 sirve porque dos vectores de cifras distintos tienen diferencia no nula y el término independiente es uniforme. El promedio entre filas solo usa linealidad.

Para $\chi(z)=\max(0,\min(1,2\Re z-1/2))$ se cumple $\chi(z)\le4|z|^2$ por $(2\Re z-1/2)\le4(\Re z)^2$ y el caso de saturación. Por simetría $1-\chi(z)\le4|1-z|^2$. En los sitios donde $G/T$ es el bit óptimo, integrar el error contra $\mu_A+\mu_B$ cuesta $8T\delta$. En el resto solo se cobra la masa de $\mu_A$ de grado total bajo. Esto da (7b).

**Precisión para §1.3.** La parte finita de (7b) vale para grados no negativos de totales positivos. Para deducir recuperación se elige $T\to\infty$ con $T\bar\delta\to0$ y $T\le\min M$. Basta conservar $N_A/M$ separado de cero uniformemente, como garantiza (2), o exigir además $T\overline{\delta M/N_A}\to0$. La frase sobre grados arbitrarios, leída sin control de masa, sería falsa. Tómense dos visitas solitarias en posiciones distintas, una por familia, en cada fila. Entonces $\delta=2/M$, $\Delta=1$ y $G$ es un impulso de altura uno. Incluso se puede tomar $M=T^2$ con $T$ primo creciente, de modo que $T\delta=2/T\to0$. Toda proyección en $k=o(M)$ modos de Fourier tiene módulo a lo sumo $k/M$ en cada sitio. El recorte de §1.3 vale cero eventualmente. El término $M/N_A$ de (7b) impide la deducción espuria.

El bit $1_{\mu_A(i)>\mu_B(i)}$ requiere $N_A,N_B$ además de los dos grados locales. Para usar exclusivamente esos grados y constantes conocidas se puede tomar $1_{d_A(i)/\alpha>d_B(i)/\beta}$. La pérdida inicial es a lo sumo la norma uno de la diferencia entre las dos discrepancias de densidades, $o(1)$ por (2). El mismo cálculo de recorte conserva (7b) con ese error adicional. No se requieren los nombres de las etiquetas.

### 1.3. La recíproca, la constante y la atribución

Con $a=(\alpha+\beta)/\pi_0$, $Z_a=(ad-y)^2-a^2d-y$, los momentos de parejas dan $E Z_a=(a s_P-s_R)^2+o(1)=o(1)$. Si $dy>0$, el exceso de $(1+a)^2 d+Z_a$ sobre $d+y-1$ es $(ad-y+1)^2$. Si $dy=0$, $Z_a\ge2\min(1,a^2)g_Q$. Multiplicar la expresión $(1+a)^2d1_{y>0}+Z_a$ por $\max(1,1/(2a^2))$ cubre ambos casos. Para $a=1$, la holgura de $3d1_{y>0}+Z_1/2$ sobre $g_Q$ es $(j-1)(j-2)/2$, con $j=y-d$ en el caso mixto y $j=y+d$ en los ejes salvo el origen, donde vale cero. Es no negativa por integralidad.

La equivalencia con $h_0$ ya resulta de [B-210 §§1–3](../../packets/primera_lean/informe.md) al poner $(A,T)_{\rm allí}=(R,P)$, $r=1/a$ y dividir por $n$. El coste es exactamente $nh_0$. El error normalizado se anula por $s_P-rs_R\to0$ y $2v<1$. El [enunciado de comparación](../../../FirstRatio.lean) tiene coeficiente
$$
 C_{\rm anterior}(a)=
 \begin{cases}
  1+1/a & a\le1/2,\\
  3 & 1/2\le a\le1,\\
  1+a+a^2 & a\ge1 .
 \end{cases}
$$
También [B-275 §4.2](../../packets/ondas_exactas/informe.md) da la desigualdad puntual de (7d). Comparando los coeficientes escritos, (7c) mejora el anterior precisamente si $1/(\sqrt6-1)<a<\sqrt3-1$. En $a=7/10$ da $289/98$ frente a $3$. En $a=1$ lo iguala (7d). Conviene atribuir a B-348 la aplicación a las filas, la prueba de nitidez con los datos de pares y el enlace con la variación y el detector.

En el modelo de §1.4, $p_i=1/i$ para $i\in P$, $r_j=1/j$ para $j\in R$, $s=s_P$, $b=s_R$ y $\lambda=\min(1,s/b)$. La masa de cada pareja mixta $i,j$ se completa a $p_i r_j$ porque las ternas con esas etiquetas suman $\lambda p_i r_j(b-r_j)/s$. El factor descontado es a lo sumo uno. Cada pareja de $R$ se reparte entre su masa sola y las ternas según $\sum_i p_i/s=1$. Las parejas de $P$ quedan solas. Las probabilidades de incidencias ya asignadas a una etiqueta de peso $z$ son a lo sumo $z(s+b)$ por suma de parejas. Se completan las marginales con masas solitarias y luego la probabilidad total con la vacía, pues $s+b<1$ eventualmente. Cuando $s,b\to\pi_0$, las diagonales de pesos cuadrados tienden a cero, $\lambda\to1$ y la masa mixta de pares solos es $sb-\lambda(b^2-\sum_j r_j^2)=o(1)$. Quedan masas límites $\pi_0^2/2$ en las parejas de $P$ y en las ternas. Así $h_0\to\pi_0^2/2$ y $w\to3\pi_0^2/2$. Es nitidez para datos de parejas en un espacio de probabilidad. El modelo no realiza las clases del intervalo.

Para (7e), $1/e<.37$ por la serie hasta grado seis, y $e^x\le1/(1-x)$ para $0\le x<1$ da $v_P<.40$, $v_A<.47$, $v_B<.50$ usando $\sqrt2<3/2$. Se tiene $\alpha=\sqrt2\,\beta$ y $\pi_0=\alpha+\beta$. Cada sitio con visitas verifica $|D_A^2-2D_B^2|\ge1$. Cauchy con peso $d$ da
$$
 h_0^2\le E[d(D_A+\sqrt2D_B)]\,E[d|D_A-\sqrt2D_B|]
 =(2\pi_0\alpha)^2\bar\Delta+o(1).
$$
El primer factor se calcula por parejas, el segundo por los cambios de normalización de §1.1 en esta lectura. Dividir por $\pi_0^2$ prueba la primera cota de (7f) tras extraer raíz. Como $w\le3h_0+o(1)$, se obtiene la segunda. En conjunto,
$$
 \bar\delta\le2\alpha\sqrt{\bar\Delta}+o(1),\qquad
 w^2/(36\pi_0^2\alpha^2)\le\bar\Delta+o(1).
$$
El mismo argumento con $U$ en vez de $Ed$ da la primera fila a fila. La recíproca con $w$ requiere orígenes simultáneos. Junto con (3) se obtienen las equivalencias de positividad de los límites inferiores de mínimos, sin requerir un minimizador común.

### 1.4. Un detector fijado por $P$

Para cualesquiera $0\le f_p\le1$, su suma $H$ sobre las filas incidentes cumple $0\le H\le d$. Defino $\Phi=E[H+(d-H)y]$. En $y>0$, $H+(d-H)y=d+(d-H)(y-1)\ge d$. En $y=0$ vale $H$. El mínimo puntual se alcanza tomando $f_p=1_{y>0}$, con acceso a los visitantes. El desarrollo de $\Phi$ por filas usa los tres pesos exactos $M/n,N_A/n,N_B/n$ para $Uf_p,1-\mu_Af_p,1-\mu_Bf_p$, respectivamente. Reemplazarlos por $1/p,s_A/p,s_B/p$ cuesta $o(1)$ uniformemente por (2). Esto da (7g).

Para el bit de cruce con otro primo de $P$ y el filtro de §1.5, el término diagonal da $f_p\ge b_p$ y la positividad da $Uf_p\le T U b_p$. En particular $H=d$ donde $d\ge2$. Por tanto
$$
 EH\le T E d1_{d\ge2}\le2T E g_P,\qquad
 E(d-H)y\le E1_{d=1}y,\qquad g_P+1_{d=1}y\le g_Q.
$$
Salen $h_0\le\Phi\le2Tw$ y, para masas iguales, $w\le3\Phi+o(1)$. El bit solo tiene las mismas consecuencias con $T=1$. Para (7i) hay que fijar el detector antes de minimizar en $R$. Entonces $E(d-H)y$ es suma de funciones de un resto por primo, cada una ya sumada en todas las filas. Los mínimos simultáneos existen por finitud. Si $\Phi_*\ge c-o(1)$ para $T$ fijo, la cota condicional sería $\limsup\varepsilon_n\le e^{-1-c/(2T)}$. Los ejemplos de §2 dejan abierta esa hipótesis.

[B-190 §§5–7](../../packets/recuperacion/informe.md) ya optimiza por primo una vez fijada una palabra, de menor coste de descripción. [B-268 §1](../../packets/rectas_altas/informe.md) contempla la evasión del grado uno con primos visitantes por encima de la raíz. Aquí las parejas tienen producto $o(n)$ y el bit se usa en las propias filas de $P$.

## 2. Sorteo original y ley de los grados

En §§2–6 la asignación aleatoria elige un resto uniforme independiente por $q\in R$, una sola vez. Para cada par fijo $p,r$, las clases inducidas son independientes y uniformes por la biyección de (1). Hay a lo sumo $n^2$ pares. Basta unir los fallos por fila, sin independencia entre filas. Los orígenes verdaderos de $P$ pueden decidirse al final.

Fijo $0\le t\le1/2$. En cada fila se ofrece antes del sorteo una lista no vacía de unitarias $V$ con logaritmo del tamaño $\le n^{t+o(1)}$ uniformemente. Después se eligen la unitaria, las frecuencias reales, los coeficientes complejos y una prueba real $0\le f\le1$ con
$$
 (Vf)(i)=\sum_{j=1}^k c_j e(\theta_j i),\qquad e(x)=\exp(2\pi\mathrm i x),
 \qquad k\ge1,\quad \max_{p,r}k/M\to0.
$$
El objetivo de (11) es acotar el supremo de $|(\mu_A-\mu_B)f|$ por $\mathcal V(t)+o(1)$ simultáneamente en todas las filas, con probabilidad tendente a uno. Para cada tolerancia fija se requiere que la probabilidad de rebasarla en alguna fila tienda a cero.

Para (13), la entropía $\mathbb E(Y\log Y)-\mathbb E Y\log\mathbb E Y$ es convexa por Cauchy aplicado a su segunda derivada. Descomponerla condicionando en una coordenada y usar esa convexidad para las demás da por inducción la suma de las entropías condicionales como mayorante. Para $Y=\exp(\lambda F)$, $\lambda>0$, Jensen acota cada una por $\operatorname{Cov}_q(Y,\lambda F)$. Con copia independiente la covarianza es la mitad de la esperanza del producto de las diferencias. Los dos órdenes contribuyen igual. En $F>F^{(q)}$, se tiene $Y-Y^{(q)}\le Y\lambda(F-F^{(q)})$. Resulta $\operatorname{Ent}Y\le\lambda^2 V_0\mathbb EY$. Para $\psi=\log\mathbb E Y$ esto da $(\psi/\lambda)'\le V_0$, luego $\psi\le\lambda\mathbb EF+\lambda^2V_0$. Con $\lambda=h/(2V_0)$ sale el exponente $-h^2/(4V_0)$.

En un sitio, la distancia de una Bernoulli de parámetro $x$ a una Poisson de media $x$ se obtiene de la única masa positiva de la diferencia, en uno. Es $x(1-e^{-x})\le x^2$. El error total por productos es $\le\sum_q q^{-2}=O(n^{-u})$ y las sumas por tramos disjuntos conservan la independencia. La cota $\mathbb E e^{d_A+d_B}\le\exp((e-1)s_R)$ controla los momentos y permite truncar. Para una función de crecimiento de grado $D$, anularla por encima de $5\log n$ da cambio por coordenada $O((1+\log n)^D/q)$ en su media de fila. Aplicar (13) a ambos signos paga los $n^2$ pares para cada tolerancia fija. La probabilidad de truncar en algún sitio original es $O(n^{-4})$. Esto da (14), incluso para tramos vacíos y para las colas polinómicas de umbral fijo.

En particular, en todas las filas, la densidad de soporte tiende a $1-e^{-\alpha-\beta}$ y $\Delta$ tiende a $\mathcal V(v_B)$ de (8). Probar con ausencia de una familia da las minoraciones $e^{-\alpha},e^{-\beta}$. Promediar todas las clases de un mismo $p$ con pesos $M/n$ reproduce la media en $[1,n]$. Ya en $R$ la pérdida tiende a $\alpha+\beta-1+e^{-\alpha-\beta}>0$. Este ejemplo no tiene la pérdida decreciente exigida por una casi cobertura crítica.

## 3. Bases ortogonales y tamaño de las listas

Considero $q\in\mathcal Q\subseteq R$ con $Y\le q\le M$, $M/Y^2=o(1)$, $s=\sum1/q=O(1)$. La base ortonormal y $W$ con $|W|\le1$ son fijos antes de elegir esos restos. El producto escalar usa $U$. Llamo $Z_k$ a la raíz de la suma de las $k$ mayores energías de coeficientes en esa base. Para $G=W\sum_q(X_q-1/q)$ la covarianza en $i,l$ es
$$
 W(i)\overline{W(l)}
 \sum_q(1_{q\mid i-l}/q-1/q^2).
$$
La diagonal tiene módulo $\le s$. Fuera de ella hay a lo sumo un divisor de $\mathcal Q$ y el módulo es $\le(1+s)/Y$. Para $v_j=\mathbb E|\langle G,e_j\rangle|^2$, Parseval doble da $\sum v_j^2\le s^2/M+(1+s)^2/Y^2=O(1/M)$ y la traza es $\le s$.

Para un eje $j$, marco toda clase cuya correlación sin centrar con $\overline W e_j$ excede $2/\sqrt M$ en módulo. Si hay $l$ marcas, la matriz de Gram tiene diagonal acotada por $2/Y$ y términos restantes por $1/M$ en módulo. Su norma es a lo sumo $2/Y+l/M$. Por dualidad $4l/M\le2/Y+l/M$, luego $l\le2M/(3Y)$. Cada clase sale con probabilidad $\le1/Y$. La contribución al segundo momento de los coeficientes centrados en las marcas es a lo sumo
$$
 \frac2Y(2/Y+l/M+l/Y^2)=O(Y^{-2}).
$$
Esto prueba (18)–(19) incluyendo las clases que no hayan salido. Centrar las dos partes por separado no aumenta sus varianzas. En el resto, cada sumando queda acotado por $6/\sqrt M$ y las varianzas suman a lo sumo $v_j$. En el cuarto momento complejo los índices únicos se anulan. Las cuatro repeticiones cuestan $36v_j/M$ y los tres emparejamientos a lo sumo $3v_j^2$ por Cauchy. Sumando en $j$ y usando Cauchy sobre cualquier conjunto final de $k$ ejes se obtiene (16), con coste $O(M/Y^2+\sqrt{k/M})$ para la esperanza del cuadrado.

Para (21), fijo $R_0$ grupos por familia, con masa de cada uno $a_j\le s/R_0+1/Y$. La extensión multilineal de una función $H$ de módulo $\le B$ coincide con ella salvo colisión de algún grado de grupo $Z_j\ge2$, de probabilidad $O(\sum a_j^2)$. El cuadrado de la suma de módulos de los pesos de interpolación es $\prod_j(1+4Z_j(Z_j-1))$. Su esperanza es $\le\exp(4\sum a_j^2)$ por independencia y el producto vale uno fuera de las colisiones. Así el error cuadrático medio, también al centrar, es $O(B^2/R_0)$ para $R_0$ fijo y $n$ grande. En la expansión centrada en $Z_j-a_j$ desaparece el término vacío. En cada monomio se condiciona en todos los grupos salvo uno. El producto de los demás, recortado a módulo $\le L_0$, sirve en (16) al dividir por $L_0$. La parte descartada cuesta $O_{R_0}(L_0^{-2})$ en segundo momento por los cuartos momentos de un sitio. Se toma primero el límite en $n$, luego en $L_0$ y finalmente en $R_0$. No se necesita independencia espacial.

Para (22)–(23) separo los tramos $C_-=\{q\in C:q\le n^t\}$ y $C_+=C\setminus C_-$, con $0\le t\le1/2$ fijo. Las listas de bases del campo alto pueden depender de los tramos bajos, condicionando en ellos. Primero $H$ se anula para grado total $d>L_0$. Para el máximo $F=Z_k$ uso el vector unitario $f$ que lo alcanza en la configuración original y lo pruebo en la copia. El centrado es el mismo. En las salidas basta cobrar $X_q1_{d\le L_0+1}$, en las entradas se cobra $X'_q$. Por Cauchy y $U X_q\le2/q$, el cuadrado de la primera contribución sin $2B$ se acota por $(2/q)U|f|^2 X_q1_{d\le L_0+1}$. Para la segunda, promediar en la copia da $\le2/q^2$. Sumar tras $(a+b)^2\le2(a^2+b^2)$ da $16B^2(L_0+1+s)/Y$. El vector elegido puede depender de los restos originales y es independiente de la copia.

Quitar de los tramos altos $q\le n^{t+\eta}$ cuesta $O(\eta)+o(1)$ en masa recíproca y en densidad de la unión por (2). El campo centrado cambia $O(B\sqrt\eta)+o(1)$ en norma dos, contando también la media de un sitio. Si quedan etiquetas, tomo $Y=\max(n^u,n^{t+\eta})$. Para tolerancia fija, (21) y (13) dan probabilidad de fallo $\le\exp(-c n^{t+\eta})$ con $c>0$ fijo. Absorbe $n^2\exp(n^{t+o(1)})$ para cada $\eta>0$. Si no quedan, el campo es cero. Se escoge $\eta$ según la tolerancia. Para recuperar las funciones dominadas por un polinomio fijo se usa (14) en la cola al cuadrado y los finitos indicadores de pares de grados debajo de $L_0$. Esto admite coeficientes posteriores. La media restada es la del modelo de un sitio con la función ya especificada.

## 4. Frecuencias reales sin separación

Para cada unitaria ofrecida $V$ uso en (22) las bases que lleva a Fourier y a los ejes de coordenadas. El factor dos en el tamaño resulta inocuo. Pongo $g=VG$, $b=Vf$. El rectángulo de Hankel tiene $M-m+1$ filas y $m\le M/2$ columnas. Para $b$ suma de $k$ ondas, separar los dos índices da rango $\le k$ sin invertir un sistema de coeficientes.

Extiendo la proyección sobre las columnas de $\mathcal H(b)$ por cero hasta altura $M$. Reponer en la matriz cíclica de $g$ las columnas omitidas aumenta o conserva la norma de Hilbert-Schmidt. En la matriz completa los vectores $v_h(i)=M^{-1/2}e(hi/M)$ son ortonormales para el conteo. La transpuesta en $v_hv_h^{\mathsf T}$ es correcta, pues el índice es $i+j$. Al cuadrar desaparecen los términos cruzados por ortogonalidad en la segunda coordenada. Los pesos $\|\Pi v_h\|^2$ están en $[0,1]$ y suman $\operatorname{rg}\Pi\le k$. Esto da $M^2 Z_k(g,\mathcal E_{\rm Fourier})^2$ como cota para el cuadrado en (25).

Cada índice $l$ aparece $\min(l+1,M-l,m)$ veces. El producto de matrices dividido por $mM$ reproduce el producto de señales salvo un peso faltante entre cero y uno en los dos bordes de longitud $m-1$. Cauchy en el rectángulo, con $\|\mathcal H(b)\|_{\rm HS}^2\le mM\|b\|_2^2$, da el primer sumando de (26). Cauchy en el borde da el segundo, a cargo de $g$. Elijo $a_n>0$ determinista tendiendo a cero que mayore simultáneamente los $Z_k$ de Fourier con probabilidad tendente a uno, por una diagonal de tolerancias. Con $m=\lceil a_n M\rceil$, el primer factor es $\le\sqrt{a_n}$ y el segundo se controla reaplicando (22) a $2m=o(M)$ ejes de coordenadas. Esto prueba (24) incluso para ondas casi dependientes. Ningún ajuste de la malla de frecuencias es necesario.

## 5. Umbral y orden de las elecciones

Escribo $\alpha_t,\beta_t$ para los límites de las masas bajas y $Z,Z'$ para dos Poisson independientes de esas medias. La cantidad del umbral es
$$
 \mathcal V(t)=\tfrac12\mathbb E\left|
 (Z-\alpha_t)/\alpha-(Z'-\beta_t)/\beta\right|.
$$
En (27), reemplazar $N_C/M$ por el límite cuesta $o(1)$ en norma uno por (2), y en norma dos con alta probabilidad por (14). Las constantes totales restadas difieren en $o(1)$. La parte alta $g_+$ se controla por (24) para toda prueba admisible. La parte baja tiene media $o(1)$ y media norma uno $\mathcal V(t)+o(1)$. Su máximo en módulo contra $0\le f\le1$ es la mayor de las masas de los signos. Así sale (11).

Para alcanzar el límite se ofrecen previamente, por fila, las unitarias que mandan a la constante uno el indicador normalizado de $g_->0$ por cada posible elección baja. Si es nulo basta la identidad. El logaritmo del número de opciones está acotado por $\sum_{q\le n^t}\log q=O(n^t)$. Con las clases bajas verdaderas basta un modo. La parte alta sigue siendo despreciable para esa lista. En $t\le u_A$ ambas medias bajas son cero. Para $t>u_A$ la varianza es positiva. En $[v_A,u_B]$ solo el cero de $Z$ da parte negativa, de donde $\mathcal V(t)=e^{-\alpha}$. En $t=v_B$ se alcanza la propia variación. El umbral es en el exponente del **logaritmo** del tamaño de lista. La cota superior vale para cada lista previa, la igualdad para listas adecuadas.

El paso simultáneo para todos los rangos $k=o(M)$ de un ensayo fijo es válido. Si para una tolerancia $1/j$ fallara la cota de probabilidad del §5 para todo $\lambda>0$, se tomarían tamaños crecientes con $\lambda=1/l$ y probabilidad de fallo $\ge2^{-j-3}$. Completando con rango uno se contradice (24) o (11). Se imponen después los primeros $J$ controles por unión y se hace crecer $J$ despacio. Esta extracción no da una sola asignación contra todas las listas posibles. Elegir libremente una unitaria al final permitiría enviar el indicador óptimo normalizado a un solo modo.

## 6. Recortes y alcance de las pruebas por filas

Con $t=u_A$ no hay tramo bajo. Los campos de (28) admiten la misma envolvente polinómica para los techos variables. Cambiar a su media empírica cuesta $o(1)$ por truncación y (14). La norma del vector proyectado ortogonalmente es el supremo del módulo del producto escalar de la entrada con los vectores unitarios del subespacio. Por (24) se anula la norma dos de la salida para toda selección posterior de $o(M)$ ondas en una base ofrecida. Una contracción lineal posterior conserva la cota. Para un número fijo de salidas y constante $C$ uniforme en (29), $\|f-c\|_2=o(1)$. Las densidades de $\mu_A,\mu_B$ tienen norma dos acotada por (2) y (14). Cauchy da (30) en todas las filas. En (5) se requiere $|S-S|=o(M)$ para aplicar este argumento, y al reponer la constante el multiplicador en cero es uno.

Hay tres fronteras distintas en §6.2.

* Con fracción fija $\lambda>0$ de ejes, la proyección $h$ de la diferencia de densidades $g$ en los coeficientes mayores satisface $U(g\Re h)=\|h\|_2^2\ge\lambda\|g\|_2^2$. Esta última norma al cuadrado tiende a $1/\alpha+1/\beta$ por independencia en la ley límite. Por Hölder y Markov, recortar a $[-D,D]$ cuesta a lo sumo $\|g\|_4\|h\|_2^{3/2}/\sqrt D=o_{D\to\infty}(1)$ uniformemente en el ejemplo por (14). Para $D$ fijo grande se obtiene ventaja positiva tras reescalar. La función final puede tener más modos.
* Los armónicos propios de $A$ son fracciones reducidas distintas. Hay $\gg n^{2u_A}>M$ eventualmente por $|A|\ge n^{u_A}s_A$. El determinante de Vandermonde de cualesquiera $M$ nodos no se anula. Proyectar sobre todos conserva la señal.
* $1-\cos(2\pi y)\ge8\|y\|_{\mathbb R/\mathbb Z}^2$ por concavidad del seno en $[0,\pi/2]$. El umbral de pendiente $q^2$ aplicado a una onda por etiqueta recupera cada clase exactamente. La operación por separado con pendiente creciente queda fuera de (29).

[B-273](../../packets/energia_breve/alcance.md) y [B-289](../../packets/maximo_primos/alcance.md) usan señales en el intervalo original con selección o listas previas de primos. [B-275](../../packets/ondas_exactas/alcance.md) distingue centros y ventanas. En las filas de B-348 se eligen al final las ondas y se conserva la clase real de cada visitante. El centro común de [B-339 §7](../../packets/union_escalas/informe.md) aporta $|C|^2/M\to\infty$ al segundo momento de fila pero $|C|/N_C=o(1)$ de la masa. El ejemplo de §2 mantiene incluso los cuartos momentos acotados.

### 6.1. Recuento de §6.3 y complemento independiente

Para (7e), una regla previa para $S,T$ deja a lo sumo $\prod_{p\in P}p$ tablas de pruebas. Si $S$ son las primeras $m$ frecuencias y se permite variar $T$ en una fila, se paga además un factor $\le M$. Por $v_P<u_A$, las unitarias que envían cada prueba no nula normalizada a la constante caben en (9). Aplicar (24) a cada grado centrado da $(\mu_C-U)f_p=o(1)$ para $C=A,B$, aun eligiendo $P$ al final. De (7g) resulta $\Phi\ge\pi_0(\alpha+\beta)-o(1)$ porque el coeficiente límite de la respuesta uniforme es $\pi_0(1-\alpha-\beta)>0$.

**Complemento del revisor.** El recuento por tablas de $P$ por sí solo no cuenta todos los conjuntos $S$ si se deja también libre esa elección. La conclusión de §6.3 para el detector del bit se conserva incluso en esta lectura más amplia. Para $T>\sqrt M$ se pueden ofrecer todos los $S$, pues $m\le\sqrt M+1$. Para $T\le\sqrt M$, escribo la salida como $\chi(x_i)$ con $\chi(x)=\min(1,x)$ y $x_i=T\mathbb E b_p(i-Z)$, donde $Z$ tiene ley $K_S/M$ en el grupo cíclico. Sustituyo la esperanza por la media de $k=\lceil T\log n\rceil$ traslaciones independientes y llamo $Y_i$ al resultado multiplicado por $T$. Entonces
$$
 \operatorname{Var}Y_i\le Tx_i/k,\qquad
 |\chi(y)-\chi(x)|\le |y-x|/\max(1,x)\quad(x,y\ge0).
$$
Para $x>1$ y $y<1$ la última cota es $1-y\le1-y/x$. Los demás casos son inmediatos. Así $\mathbb E|\chi(Y_i)-\chi(x_i)|^2\le T/k$. Alguna tupla de traslaciones da error de norma dos $\le1/\sqrt{\log n}$ en la fila. Basta ofrecer todas las tuplas, que se enumeran sin conocer $S$. El logaritmo del tamaño de lista por fila para ambos regímenes es
$$
 O(n^{v_P}+\sqrt M\log^2 n)=o(n^{u_A})
$$
por $(1-u_P)/2<u_A$ en (7e). Se aplica (24) a las aproximaciones y se vuelve a las pruebas originales por Cauchy y (14). Esto cubre la respuesta de las pruebas en el ejemplo aleatorio. La minimización separada de (7i) sigue requiriendo un detector fijado antes de elegir las clases de $R$.

## 7. Reconstrucción de la reducción cúbica

Uso el bit solo o el detector de §1.5 con $T$ fijo. Las funciones $L_p=X_p(1-f_p)$, prolongadas por cero fuera de la clase, tienen soportes disjuntos porque el filtro vale uno donde $d\ge2$. Por tanto $L=d-H$ está en $[0,1]$ y $dL=L$. Con $h=EH$, $l=EL$, $t=ELy$ y $s_0=\alpha+\beta$ se cumple $l=\pi_0-h+o(1)$ y $\Phi=h+t$. Escribo $G_p=EL_p-L_p$, $G=l-L$, $T_q F(z)=q E F1_{x\equiv z\bmod q}$ y $C_q=T_q G$.

### 7.1. Energía que queda para $R$

Las frecuencias no nulas de denominadores en $P\cup R$ están separadas en el círculo por al menos $n^{-2v}$. La suma geométrica acota el módulo de un término no diagonal de Gram por $1/(2n\|\theta-\theta'\|)$. Enumerar por distancia en cada sentido cuesta por fila $O(n^{2v-1}\log n)=o(1)$. Por dualidad la energía total de esos coeficientes de $G$ es a lo sumo $(1+o(1))EG^2\le l(1-l)+o(1)$.

Por Parseval y $EG=0$ la contribución de $R$ es $V=\sum_{q\in R}q^{-1}\sum_z C_q(z)^2$. En $P$, el producto $EG(d-s_P)=l(Ed-1)$ tiene módulo $l(1-\pi_0)+o(1)$. Los coeficientes conocidos de $d-s_P$ tienen suma de cuadrados $\sum_{p\in P}(p-1)/p^2\le s_P$. Cauchy obliga a gastar al menos $l^2(1-\pi_0)^2/\pi_0-o(1)$ en esas frecuencias. Esto da (33).

### 7.2. Dos retiradas de términos repetidos

En cada clase de $q\in R$, $T_q1=1+O(q/n)$ y $T_q X_p=1/p+O(q/n)$ para $p\in P$. Así $T_q L\le T_q d=s_P+O(n^{2v-1})$. Al restar de $lT_q1$ obtengo $-h-o(1)\le C_q\le l+o(1)$. Además $|A_{pq}(z)|=|T_qG_p(z)|\ll1/p$ por $pq=o(n)$. En particular $\sum_p|A_{pq}|^2\ll n^{-u}$, $\sum_p|A_{pq}|^3\ll n^{-2u}$.

En el cubo $C_q^3$ la parte con etiquetas distintas vale exactamente
$$
 C_q^3-3C_q\sum_p A_{pq}^2+2\sum_p A_{pq}^3.
$$
Bajo la suma $\sum_q q^{-1}\sum_z$, el coste de los dos últimos términos es
$O(n^{-u}\sqrt{|R|V}+|R|n^{-2u})=o(1)$. El factor $C_q$ exige sumar en la tercera etiqueta antes de tomar módulos. Al expandir las tres sumas por sitios queda el peso $q^2/n^3$ de (31). Como $\sum_p|G_p(x)|\le l+L(x)\le2$, las ternas con algún sitio repetido cuestan $O(q/n)$ por $q$ al contar $O(n^2/q)$ posibilidades. Sumar cuesta $O(n^{2v-1})$. Se obtiene (35) para ternas ordenadas de sitios distintos y etiquetas distintas. Los términos de centrado fuera de la clase siguen presentes. Si dos primos de $R$ dividen el máximo común divisor se suman los dos.

### 7.3. Signos y conclusión de (32)

Para $h=o(1)$, (33) implica $V\le\pi_0^2(1-\pi_0)+o(1)$. Punto a punto $C_q^3\le(l+o(1))C_q^2$, también en los valores negativos. Se sigue el lado superior. Para el inferior, el coste negativo es $\le(h+o(1))V\le h+o(1)$. Con las clases verdaderas $z_q$,
$$
 \sum_{q\in R} C_q(z_q)/q=EGy=l s_R-t+o(1).
$$
Retener esos residuos en la parte positiva y aplicar Jensen a $(x_+)^3$ con pesos $1/(q s_R)$ da $s_0(\pi_0-h-t/s_0)_+^3-o(1)$. La tangente en $\pi_0$ y $s_0<1$ dan
$$
 \mathcal T\ge \pi_0^3s_0-3\pi_0^2(s_0h+t)-h-o(1)
 \ge \pi_0^3s_0-(1+3\pi_0^2)\Phi-o(1).
$$
Así queda probado (32). El estadístico se calcula solo con $P$ y los módulos visitantes. Para demostrar la minoración sí se usa que los visitantes tienen una clase cada uno.

**Primer paso pendiente.** Para el bit $T=1$ bastaría encontrar $h_*,\eta>0$ fijos tales que $\mathcal T\le\pi_0^3s_0-\eta$ para todas las clases de $P$ con $h\le h_*$ y todo tamaño grande. Se obtendría $w\ge\tfrac12\min(h_*,\eta/(1+3\pi_0^2))-o(1)$ por (7h), separando $h>h_*$ del resto. Como primer ensayo agruparía $x<x+gj<x+gk$ por $g$ y por $1\le j<k$, $(j,k)=1$, manteniendo el peso $6\sum_{q\in R,\,q\mid g}q^2/n^3$ y la suma con signo completa de etiquetas distintas. El control de abajo contrasta exactamente ese agrupamiento. Para lograr el margen falta acotar su suma con cancelación, incluso en los $g$ con dos divisores admisibles.

## 8. Lectura, controles y reproducibilidad

Cotejé las ocho fuentes fijadas en la ficha y los nueve programas de la tabla de §8.1 con sus SHA-256. Las huellas históricas de estado y catálogo de esa tabla corresponden a `b12e69646181d57f713ef7c5dd5fdf7613961d01`, versiones 146/15/308. En la copia de lectura los SHA-256 de `docs/STATE.md` y `docs/research/priority-state.json` son `b87bf9f9c0658f719c785a0828b44d132360ae6dbdad1a485540a6e50dc38c05` y `337e71f30a6a2cf15a5395722aa74193d45d1571d2d9800ff02aab876b97d273`. Cotejé además las referencias usadas para precisar el crédito.

| Fuente adicional | SHA-256 |
|---|---|
| `research/packets/primera_lean/informe.md` | `8bef954a4971aa9119aeff2bcd6cc90f2e9809be062ca84fe38fef567d03c29f` |
| `FirstRatio.lean` | `94b9785701fa97172dfd48abe55bd066ac78e4bc4fa6fae2016d41cc5b7f0756` |
| `research/packets/ondas_exactas/informe.md` | `cca08c0fc65dd11fc288619f20ce4701558764f8eae26e974c5322ed51259553` |

Leí las instrucciones de entrada y procedimiento, el estado, el obstáculo, la ficha, las asignaciones y los relevos pertinentes. Leí las fuentes fijadas, incluidos los informes de B-342 y B-339, el dictamen de B-342 y el informe de B-210. Para la comparación con B-273, B-275 y B-289 usé sus notas de alcance y en B-275 además §4.2 del informe. Consulté especialmente B-190 §§5–7 y B-268 §§1 y 6.1. La consulta del diario, intentos, catálogo ajeno y antecedentes de comparación fue selectiva. La prueba de B-348 se reconstruye sin presuponer los resultados técnicos de las otras investigaciones.

En el cotejo local con `main` en `7ad08a350e17b39eefbb5d055334c1e11cb937c1`, versiones 148/15/316, seguían sin cambios la ficha, la reserva de lectura, el relevo y los 28 ficheros contrastados entre instrucciones, fuentes, programas y recibo. Sin remoto configurado. No se consultaron servicios ni se ejecutó Lean.

### 8.1. Ensayos independientes

El [control nuevo](control.py), SHA-256 `325098ea571e39ebc950a5e125c5c8a93392cc903913a311cd16ece9322a7192`, comprueba las dos huellas de autor antes de calcular. Usa enteros, racionales y pares de enteros para las partes real e imaginaria. Los tamaños finitos comprueban identidades y distinguen reglas de elección. No estiman por sí mismos los términos asintóticos.

* Se verifican 5103 ternas $(a,d,y)$ en (7c), el caso entero de (7d), 30 pares con $x^2-2y^2=\pm1$ en (7f) y la obstrucción de las visitas solitarias. En (7a)–(7b), $M=512,T=5$ y cuatro sitios de visita en los cuartos del intervalo dan 625 máscaras afines. En 375 la última posición elegida es vacía. La pérdida media de ventaja es $328831/21312000$. La cota es menor que uno.
* Para $n=572$, $P=(11,13)$, $A=(17)$, $B=(19)$, se agotan las 46 189 asignaciones. Los dos filtros de $T=9$ dejan pesos $1-f_p$ de $605/1430$ y $728/1430$ fuera de los cruces de $P$, calculados por sus multiplicadores. Se comprueba (7h) conservando $Z_1$ y se contrasta (7i) con el mínimo directo. En 22 pares de configuración de $P$ y primo visitante, minimizar por fila daría un precio estrictamente menor. Esta es la mutación de la prueba negativa. Para el complemento de §6.1 de esta lectura se evalúa el error cuadrático binomial exacto en 84 casos.
* En $M=64$, $A=(11,13),B=(17)$, se recorren los 2431 perfiles y todos los ejes de una base ortogonal por bloques de clases del 11. Se contrastan la covarianza, las 11 marcas, los cuartos momentos y (16) para $k=1,3,5$. Se comprueba la cancelación en media de la parte alta al retener solo el resto del 11. Para la indicadora de grado uno en la base de Walsh el máximo de la suma de reemplazos de (23) es $151257/9957376$. Para la diferencia de densidades proyectada en los ocho mayores coeficientes de esa base, el recorte a $[-6,6]$ actúa en 2429 perfiles. Tras reescalar, la ventaja mínima es $701/1452$.
* Para $M=16$ se ensayan 144 rectángulos con ondas de nodos $(3+4\mathrm i)/5$ y su producto por $(t+\mathrm i)/(t-\mathrm i)$, $t=2,67,10^6$. Ambos quedan fuera de la malla. Se calculan las potencias del espectro por autocorrelación y la proyección por la matriz de Gram hermítica. Se contrastan (25) y las dos desigualdades de Cauchy de (26) incluso para la diferencia de ondas próximas.
* En $n=1013$, $P=(19,23,29,31)$ y $R=(13,17)$ se usan los restos de $P$ iguales a cero, $(1,2,3,5)$ y $(10,5,6,7)$. Dos cuentas por máximo común divisor y por eliminación de diagonales en los residuos dan, con denominador $1013^6$, los numeradores $-7732637386542,-5192410719810,1869853417122$ de (31). La parte del segundo primo en los divisores dobles vale respectivamente $1297507242582,255856253484,443292832626$ en las mismas unidades. Se contrastan también la energía de (33) con error finito de separación y la convexidad previa al paso al límite.

### 8.2. Ejecuciones

Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz ejecuté para cada ruta `R` de las dos primeras filas de la tabla bajo `research/reviews/NOMBRE/control.py` y de las restantes bajo `research/packets/NOMBRE/verificar.py`

~~~sh
python3 -B "$R"
python3 -B -O "$R"
python3 -B "$R" --self-test
python3 -B -O "$R" --self-test
~~~

Con `subprocess.run` fijé siete segundos de espera, `RLIMIT_CPU` de siete segundos y `RLIMIT_AS` de 2 000 000 000 bytes. En cada pareja comparé la salida completa byte a byte. En los 40 procesos se obtuvieron los códigos y prefijos previstos, sin salida de error ni cambios al optimizar. Ordinario `CONTROL_OK` y código 0, adverso `VIOLATION:` y código 10. Primeros 16 dígitos hexadecimales del SHA-256 de cada salida estándar

| Programa | Ordinario | Adverso |
|---|---|---|
| lectura_variacion348 | `f18f8bec5c8386f3` | `fca78d32abc1f245` |
| lectura_filas342 | `253dae89b6879512` | `5ee03701f0ab836c` |
| variacion_filas | `e74670441401ae28` | `e9b686a3a809b1fa` |
| filas_desiguales | `741b59da1d7a0e44` | `7ccfef3df95917db` |
| union_escalas | `6ac669925184ec61` | `ac050ef74f4cd77a` |
| maximo_primos | `66ddc2a214f2944e` | `83c6c66b01bf5908` |
| energia_breve | `2b093993f7310a80` | `251e4a55e38e7d3b` |
| ondas_exactas | `31a41d7ab239ec85` | `e37a65b6ecce545e` |
| recuperacion | `f228e7ee729f7bc0` | `f24390553b92af2e` |
| rectas_altas | `77da50b8988e11fb` | `105ebb75537f209b` |

Las dos huellas completas de las salidas y los recuentos de B-348 coinciden con §8.2 del autor. La mayor duración individual de los nueve controles previos fue 2,221 s. Para el programa independiente los tiempos en el orden de los comandos fueron 1,507, 1,522, 0,053 y 0,245 s. El máximo residente registrado en los dos lotes fue 19 464 KiB. La mutación independiente se rechaza dentro de la comprobación de (7i)

~~~text
VIOLATION: una sola clase en (7i), P (0, 3) q 17 precio 1938 mínimo realizable 2543
~~~

Desde la raíz se comprobaron también los dos ficheros nuevos y el recibo del autor.

~~~sh
D=research/reviews/lectura_variacion348
git diff --check
git diff --no-index --check /dev/null "$D/informe.md"
git diff --no-index --check /dev/null "$D/control.py"
python3 tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/variacion_filas --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$D/control.py"
~~~

Git no dio diagnósticos de espacios. El primer cotejo devolvió cero y los dos de archivos nuevos devolvieron uno por diferencia con el vacío. El control local dio «3083 archivos, 522 módulos, 320 lemas y objetivos, 209 investigaciones y 5 reservas. Control local OK.» Los dos controles estáticos pasaron sin errores ni avisos. El del autor verificó además el recibo. La decisión de integración y el contraste de la cota superior pendiente de §7.3 quedan separados del dictamen.
