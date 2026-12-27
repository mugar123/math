# B-227 · Energía de una clase por primo

Codex, producción `energia_espectral`, 26-12-2026. Base `6e02369d28643183060cdfb0d4c8e48c5249b28a`, copia `be79fd9f837794d0e2cd4ca16f82d551df317b60`, versiones 62/8/99, sin remoto.

## Pregunta y ensayo inicial

Para una banda fija de primos $n^u<p\le n^v$, $1/e\le u<v<1/2$, y una clase $a_p\pmod p$ por primo, escribir $s=\sum_p1/p$, $D(x)=\sum_p1_{p\mid x-a_p}$ y $F=D-s$ en $[1,n]$ entero. ¿Hay banda y constante $\eta>0$ tales que para toda sucesión de elecciones y $|E|=o(n)$ se cumpla $\sum_{x\in E}F(x)^2/n\le s^2-\eta+o(1)$? Se excluiría la pérdida sublineal en la banda y se mejoraría $1/e$ para el problema 688. Ensayo primero el núcleo de los caracteres y las restricciones por denominador y por bandas. Busco falsar los pasos con clases alineadas, apoyos periódicos, fases libres y el modelo sobre cuerpo finito. Si la cota escapa, exijo una condición necesaria nueva para las clases o una barrera matemática precisa para el método.

## 1. Resultado

La brecha uniforme queda abierta. Obtengo una condición sobre **la suma de las energías** de las marcas comunes a muchas filas, con una escala en cada primo. En particular una unión de $o(n/p^2)$ arcos en la fila $p$, con el cociente pequeño uniformemente y elegida después de ver las marcas, sigue dando el mismo reparto de los cruces dentro de cualquier subconjunto común si la pérdida es sublineal. La suma de los errores absolutos no lleva el número de arcos multiplicando a la pérdida. Los §§6.3–6.5 combinan estas pruebas en los dos extremos del cruce. Una matriz de productos escalares de vectores unitarios no puede detectar el soporte escaso de los cruces sin marca, incluso con bandas separadas y sin hipótesis de pérdida. El doble centrado sí da una restricción de orden lineal en la pérdida frente a cualquier marca común. Una elección aleatoria de signos y una marca de dos valores recuperan esa pérdida a factores absolutos en (23). La hipótesis permite una holgura que tienda a cero arbitrariamente despacio. También doy un límite al método de proyección cuando solo se controla la norma cuadrática de la máscara. El ejemplo del §7.2 tiene todas las filas presentes, coste cuadrático uno por fila y fases de clase.

### 1.1. Notación e hipótesis

Uso incluso $1/3<u<v<1/2$ fijos para el cálculo, y $u\ge1/e$ al aplicarlo al #688. Sea $I=\{1,\ldots,n\}$, $\mathbb E=n^{-1}\sum_{x\in I}$, $P$ el conjunto de primos de $(n^u,n^v]$ y $A,B\subset P$ disjuntos, con $A\ne\varnothing$. Las subfamilias pueden depender de $n$ y de todas las clases. Pongo
$$
 I_p(x)=1_{p\mid x-a_p},\quad 1\le a_p\le p,\quad
 t_p(x)=(x-a_p)/p,\quad z_p(x)=t_p(x)/p\bmod1
 \quad\text{en la fila } I_p=1 .
$$
En cada término con factor $I_p$ se evalúan las expresiones de la fila solo allí. Escribo $D_A=\sum_{p\in A}I_p$, $s_A=\sum_{p\in A}1/p$, $w_A=\mathbb E(D_A-1)_+$, análogamente para cualquier subfamilia. Sin subíndice uso $P$. Sean $e(t)=\exp(2\pi i t)$, $\|t\|$ la distancia al entero y
$$
 \omega=\min(3u-1,1-2v)>0,\qquad
 \theta=\omega/1000,\quad R=n^{2v-1},\quad \rho=R+n^{-u}.
$$
Elijo libremente enteros $1\le H_p\le n/p^2$ para $p\in A$ y pongo
$$
 \lambda=\max\left(n^{-\theta},\ \max_{p\in A}H_p p^2/n\right),\qquad
 L=\log(2/\lambda).
$$
Se tiene $H_p=o(p)$ uniformemente, pues $3u>1$. Las constantes pueden depender de $u,v$. Las estimaciones son uniformes en subfamilias, clases y pruebas. Los $O$ y $\ll$ se refieren a $n$ suficientemente grande.

### 1.2. Proyección restringida

Para $E\subset I$ defino
$$
 \mathcal L_A(E)=
 \mathbb E1_E D_A+\mathbb E1_{I\setminus E}D_A(D_A-1).
$$
Para cada $p\in A$ se permite un polinomio trigonométrico $\psi_p(z)$ de grado $\le2H_p$, acotado por uno en la malla de paso $1/p$. Sean $c_{p,0}$ su media en esa malla, $b=s_A^{-1}\sum_{p\in A}c_{p,0}/p$. Entonces
$$
 \boxed{\quad
 \mathbb E1_E
 \left|\sum_{p\in A}I_p\big(\psi_p(z_p)-b\big)\right|^2
 \ll \mathcal L_A(E)+\lambda L .
 \quad} \tag{1}
$$
En particular, cuando casi toda la masa de parejas de $A$ cae en $E$ de densidad decreciente y $\lambda=o(1)$, la aplicación $\psi\mapsto 1_E\sum I_p\psi_p(z_p)$ se aproxima en norma dos, sobre estas máscaras acotadas, por $\psi\mapsto b1_E D_A$, de rango a lo sumo uno. La clase propia aporta la dirección constante en cada fila. No se afirma convergencia en norma de operador de $\ell^2$ sin la cota de las máscaras.

### 1.3. Muchas frecuencias de una misma marca

Para cualquier $\phi:I\to\mathbb C$, $|\phi|\le1$, común a todas las filas, sean
$$
 \nu_p(J)=p\,\mathbb E I_p D_B\phi\,1_{z_p\in J},\qquad
 \widehat\nu_p(h)=p\,\mathbb E I_p D_B\phi\,e(-h z_p),\qquad
 \bar\nu=\frac{\mathbb E D_A D_B\phi}{s_A}.
$$
La medida $\nu_p$ vive en la malla de la fila. Con $w_*=w_{A\cup B}$ se cumple
$$
 \boxed{\quad
 \sum_{p\in A}\frac1p
 \left(|\widehat\nu_p(0)-\bar\nu|^2+
       \sum_{1\le |h|\le H_p}|\widehat\nu_p(h)|^2\right)
 \ll \sqrt{w_*}+\sqrt{\lambda L}.
 \quad} \tag{2}
$$
Además, si para cada $p$ se parte su malla en a lo sumo $H_p$ intervalos cíclicos $\mathcal J_p$, se tiene
$$
 \boxed{\quad
 \sum_{p\in A}\frac1p\sum_{J\in\mathcal J_p}
 \left|\nu_p(J)-\frac{|J|}{p}\bar\nu\right|
 \ll\sqrt{w_*}+\sqrt{\lambda L^3}.
 \quad} \tag{3}
$$
Aquí $|J|$ es el número de residuos de la celda. Las particiones se pueden elegir por fila tras conocer $\phi$. Una unión de $H_p$ arcos puede exigir $2H_p$ cortes. El argumento del §6 con $2H_p+1$ celdas conserva la estimación indicada. La aplicación es a arcos de $t_p/p$ sin permutación. [B-152, §7](../estructura_filas/informe.md) admite un multiplicador arbitrario por fila para un arco. El §7.4 de esta nota separa esos controles en el nivel de medidas de fila.

Para $\phi=1_S$ la referencia de (3) usa la masa real de los cruces marcados en $S$ y permite comparar subconjuntos incluso elegidos al final. No se divide por su masa. Otra elección es el corte por el grado de una tercera familia. El §6 extiende (3) a cualquier función de norma dos a lo sumo uno soportada en la zona de concentración, y (19b) al exceso trasladado con un máximo simultáneo sobre las consultas. El [trabajo B-157](../marca_tercera/informe.md) estudia diferencias de índices con destinos de un mismo tercer primo. Aquí se estima el índice de origen y se permiten todas las celdas de cada fila a la vez. Por ejemplo si $u=0{,}368$, $v=0{,}3685$, se pueden tomar $\lfloor n^{0{,}263}/\log\log n\rfloor$ celdas en **cada** fila y se tiene $\lambda=o(1)$. El detector no necesita conocer una tercera familia de primos.

## 2. El umbral y el operador de partida

### 2.1. Masas, pérdida y huecos

Una clase de módulo $d$ tiene $n/d$ posiciones en $I$ con error absoluto $\le1$. Para dos primos distintos el resto chino da exactamente una clase módulo $pq$ para la intersección, incluidas las elecciones con representantes $a_p=p$ o $a_q=q$. De aquí
$$
 \mathbb E D_A=s_A+O(|A|/n),\qquad
 \mathbb E D_A(D_A-1)=s_A^2+O(\rho),\qquad
 \mathbb E D_A D_B=s_A s_B+O(R). \tag{4}
$$
Se cuentan las parejas ordenadas en el segundo miembro, se retiran $\sum_Ap^{-2}\le n^{-u}s_A$ y se paga $|A|^2/n$. Es el recuento de [B-188, (5)](../restriccion/informe.md). Para el grado bajo, si $2\le d=j+k\le T$, $j,k$ enteros no negativos, $4jk\le d^2$ y $d^2/(d-1)$ crece desde dos. Resulta $jk\le T^2(d-1)_+/(4(T-1))$, también para $d=0,1$. Esto recupera el paso de [RowMass](../../../RowMass.lean) y el coeficiente $4/3$ de [CrossCut](../../../CrossCut.lean) para $T=4$. No usaré la hipótesis de abundancia de cruces de grado bajo.

Recuerdo la entrada de masa. Las potencias $p^j$ en $(m,2m]$ aportan cada una al menos $\log p$ a $\log\binom{2m}m$, pues en la valoración de los factoriales la diferencia de suelos correspondiente vale uno y las demás son no negativas. La cota superior $2m\log2$ y la suma diádica dan $\sum_{p^j\le X}\log p=O(X)$ y $\pi(X)=O(X/\log X)$ al separar en $\sqrt X$. Factorizar $\lfloor X\rfloor!$ y cambiar cada suelo por $X/p^j$ cuesta $O(X)$ en el logaritmo. La comparación con la integral de $\log t$ y la convergencia de $\sum_{m\ge2}\log(m)/(m(m-1))$ para las potencias superiores dan $\sum_{p\le X}\log(p)/p=\log X+O(1)$. Por sumación parcial contra $1/\log t$, $s=\log(v/u)+O(1/\log n)$. La misma fórmula vale para bandas con extremos positivos fijos hasta uno, incluido el extremo derecho.

Pongo $\delta=|E|/n$ y $r=\mathbb E1_{I\setminus E}D(D-1)$. Entonces
$$
 \mathbb E1_E F^2=s^2-r+O(\sqrt\delta+\rho),\qquad
 w\le\mathbb E1_E D+r/2\ll\sqrt\delta+r. \tag{5}
$$
En efecto $F^2=D(D-1)+(1-2s)D+s^2$, $\mathbb E D^2=O(1)$ y $(D-1)_+\le D(D-1)/2$. Para el recíproco, si $w=o(1)$ se toma $E=\{D\ge2\}$, con $\delta\le w$, $r=0$ y $\mathbb E1_E D\le2w$. Así la concentración en $s^2$ sobre conjuntos de densidad decreciente y la pérdida sublineal son equivalentes a nivel de sucesiones y subsucesiones, con las mismas clases. La diferencia entre centrar en $s$ y en $\mathbb E D$ es $O(|P|/n)$ y cambia en $o(1)$ cualquier energía normalizada.

Una brecha como la preguntada para alguna banda, o un margen inferior positivo fijo para el miembro izquierdo de (2), (3) o (19b) con $K$ fijo en la última y $\lambda=o(1)$ uniformemente, admitiendo una prueba elegida en cada perfil, implicaría $w\ge c>0$ eventualmente por contradicción en una subsucesión. Con $u\ge1/e$ esto da $\limsup\varepsilon_n\le \exp(-1-c)$. En efecto, para todo $\xi$ fijo entre $\exp(-1-c)$ y $1/e$ la banda entera está permitida. La suma de las longitudes de todas las clases a corte $\xi$ es $(-\log\xi+o(1))n$ por la cuenta de masa y un redondeo por primo. Para cubrir harían falta al menos $(1+c)n$, pues la pérdida no disminuye al añadir clases. Por monotonía se excluye también todo corte mayor y se deja bajar $\xi$. En el caso $u=1/e$ no se pide que las clases de la banda estén disponibles para un corte que se aproxime por arriba. La escala de (5) es $n$ y no se obtiene una cota en la escala de reparación $n/\log n$.

### 2.2. Fases por primo y por frecuencia

Con la medida uniforme en $I$ y la norma usual en los coeficientes, sea
$$
 (Tc)(x)=\sum_{p\in P}\sum_{a=1}^{p-1} c_{p,a}e(ax/p).
$$
Por la suma geométrica, $F=Tc$ para $c_{p,a}=e(-a a_p/p)/p$. En la expresión $TT^*f(x)=n^{-1}\sum_{y\in I}K(x-y)f(y)$ se tiene
$$
 K(d)=\sum_{p\in P}p\,1_{p\mid d}-|P| .
$$
La restricción a un conjunto $E$ comprime este núcleo en las dos variables. El operador $TT^*$ no es exactamente una proyección ortogonal. Las fracciones están a distancia circular mutua al menos $n^{-2v}$. Al ordenar las demás fracciones en cada sentido desde una fija, la suma de módulos fuera de la diagonal en la fila de $T^*T$ es $\ll R\log(2n)$ por $|\mathbb E e(t x)|\le \min(1,(2n\|t\|)^{-1})$. Así $T^*T=1+O(R\log(2n))$ en norma de operador, usando $2|a b|\le |a|^2+|b|^2$. La proyección ortogonal $T(T^*T)^{-1}T^*$ difiere de $TT^*$ en $O(R\log(2n))$ por la serie geométrica. Todo esto se calcula sobre $I$ sin convertir los $n$ puntos en un período común de los primos.

Si se liberan los $c_{p,a}$, hasta un único denominador normalizado concentra casi toda su energía en una sola clase, de densidad $o(1)$. El §7.1 elimina también el atajo de exigir solo que cada denominador individual tenga energía pequeña. Si se fijan las amplitudes $1/p$ y se liberan las fases, la misma estimación de la energía global sigue valiendo. Se pierde la identidad por filas de (4)–(5). El §7.3 recuerda una prueba concreta de la diferencia.

## 3. El recuento de frecuencias próximas

La escala de (1) depende de un recuento uniforme. Doy los detalles porque contar solo por la separación $1/(pq)$ de las diferencias de frecuencias de una clase no da la estimación que se necesita al añadir $h/p^2$.

### 3.1. Lema de recuento

Sea $p\in P$ y $Q$ una potencia de dos tal que para algún $\alpha\in[u,v]$ se cumple
$$
 n^\alpha\le p\le n^{\alpha+\theta},\qquad
 n^\alpha/2\le Q\le\min(n^{\alpha+\theta},n^v).
$$
Fijo un entero $1\le |h|\le 2 n/p^2$. Para $1\le s_0\le n^{2\theta}$ y cualquier $\lambda\le \sigma\le1$ afirmo que
$$
 \boxed{\quad
 \#\left\{(q,k):Q<q\le2Q,\ q\text{ primo},\
 k\in\mathbb Z,\ |k|\le 2\sigma n/q^2,\
 \|h q/p-k p/q\|\le s_0 pQ/n\right\}
 \ll \sigma s_0 p/\log n+p n^{-\omega/4}.
 \quad} \tag{6}
$$
La escala local es importante. Tras sumar los bloques $Q$ el término dividido por $\log n$ permitirá una holgura arbitrariamente lenta en $H_p$. Incluyo $k=0$ y permito $q=p$ en esta cota.

Pongo
$$
 c=Q/p,\quad J=2\sigma n p/Q^3,\quad
 t=2s_0 Q^2/n,\quad T=\lfloor1/(2t)\rfloor .
$$
Se tiene $n^{-2\theta}\le c\le n^{2\theta}$, $1/p\le t\le 1/8$, $1\le T\le p/2$, $cJ\ge1$ y $1\le J\le p$ para $n$ grande. En efecto $pQ^2/n\gg n^{3u-1}$, $Q^2/n\le n^{-\omega}$, $J/p\le16 n^{-\omega}$, $cJ\ge 2n^{\omega-\theta}$ y $J\ge 2n^{\omega-3\theta}$. Además $|h|c/J\le c^4/\sigma\le n^\theta c^4$.

Cada pareja en (6) da un entero $m$ con
$$
 |h q/p-m|\le 2J,\qquad
 |h(q/p)^2-m q/p-k|\le t .
$$
Se toma el entero más cercano a $h q/p-k p/q$ y se multiplica el error por $q/p$. La primera cota usa $|k|p/q\le J$ y $s_0 pQ/n=o(1)$. Fijados $q,m$ hay a lo sumo un $k$. El primer intervalo está centrado en $h q/p$ y este centro varía con $q$.

Fijo funciones suaves $W,V$ con valores en $[0,1]$, iguales a uno en $[1,2]$ y $[-2,2]$ respectivamente, apoyadas en $[1/2,3]$ y $[-3,3]$. Para entero $1\le D_0\le n^{2\theta}$ defino
$$
 S_a(D_0)=\sum_{q\in D_0\mathbb Z,\ m\in\mathbb Z}
 W(q/Q)V\left(\frac{m-h q/p}{J}\right)
 e\big(a h(q/p)^2-a m q/p\big).
$$
Por suma de Riemann en $m$ con error acotado por la variación de $V$, después en $q$ con la de $W$,
$$
 S_0(D_0)=\frac{QJ}{D_0}\left(\int W\right)\left(\int V\right)
      +O(Q/D_0+J+1).
$$
Para todo $\kappa>0$ probaré
$$
 \sum_{1\le a\le T}|S_a(D_0)|
 \ll_\kappa n^\kappa D_0(c+D_0)(1+n^\theta c^4)^6
           \big(p\sqrt T+\sqrt{pJ}\,T\big).
 \tag{7}
$$

### 3.2. Dos inversiones y una suma completa

Uso $\widehat V(y)=\int_{\mathbb R}V(x)e(-xy)\,dx$. Para funciones suaves de descenso rápido con todas sus derivadas, $\sum_{j\in\mathbb Z} f(j)=\sum_{k\in\mathbb Z}\widehat f(k)$. En efecto, la periodización $\sum_j f(x+j)$ es suave con los coeficientes del lado derecho, absolutamente sumables por dos integraciones por partes. Su serie da la función al aproximar primero por las sumas de Fejér con núcleo
$$
 K_T(z)=T^{-1}\left|\sum_{j=0}^{T-1}e(jz)\right|^2
       =\sum_{|j|<T}(1-|j|/T)e(jz).
$$
Convergen uniformemente por continuidad y la cota $K_T(z)\le1/(4T\|z\|^2)$ fuera de cero. Se evalúa en $x=0$. El mismo argumento con una traslación permite completar las sumas en progresiones.

Primero se suma en $m$. Con $x=q/p$ se obtiene $J\sum_r\widehat V(J(ax-r))e(r h x)$, pues la fase $ahx^2$ se cancela al trasladar la variable de integración en $hx$. Después se aplica la fórmula en $q/D_0$ y se pone $x=q/p$ en la integral de Fourier. Para $a\ge1$ resulta
$$
 S_a(D_0)=\frac{pJ}{D_0}
 \sum_{r,b\in\mathbb Z}\int_{\mathbb R}
 W(x/c)\widehat V(J(ax-r))e(rhx-bp x/D_0)\,dx .
$$
Al cambiar $y=J(ax-r)$ se obtiene
$$
 S_a(D_0)=\frac p {D_0a}\sum_{r,b\in\mathbb Z}
 e\left(\frac{D_0hr^2-bpr}{D_0a}\right)
 K\left(\frac r a,\frac{bp}{D_0aJ}\right),
 \quad K(z,w)=\int_{\mathbb R}
 W\left(\frac{z+y/(aJ)}{c}\right)\widehat V(y)
 e\left(\left(\frac{hz}J-w\right)y\right)dy.
$$
Para la transformada $\widetilde K$ en la primera variable y $i=0,1$ vale
$$
 |\partial_w^i\widetilde K(\xi,w)|
 \ll c(1+n^\theta c^4)^6 (1+c|\xi|+|w|)^{-6}. \tag{8}
$$
En efecto, al escribir $z=cz'$ se transforma en las dos variables $(z',y)$ con frecuencias $(c\xi,w)$ y factor $c$ de cambio de variable. El soporte de $W$ exige $|z'|\le3+|y|$, $1/(acJ)\le1$, y $|h|c/J\le n^\theta c^4$. Las derivadas hasta orden seis en cada variable por separado tienen integral de módulo $O((1+n^\theta c^4)^6)$, porque $\widehat V$ con todas sus derivadas decrece más que cualquier potencia por integración por partes. Derivar en $w$ solo añade el factor $-2\pi i y$. Se integra por partes seis veces en la variable de mayor frecuencia cuando esta supera uno. Esto demuestra (8). Las sumas se justifican por convergencia absoluta para los parámetros fijos, usando también el descenso en $z$ que da la restricción anterior sobre $z'$.

Agrupando $r$ por su residuo módulo $D_0a$ y periodizando $K$ con período $D_0$ en la primera variable llegamos a
$$
 S_a(D_0)=\frac p {D_0^2 a}\sum_{b,j\in\mathbb Z}
       \widetilde K(j/D_0,bp/(D_0aJ))\,G(D_0a,D_0h,j-bp),\qquad
 G(m,h,k)=\sum_{r\bmod m} e((h r^2+kr)/m).
 \tag{9}
$$
El segundo factor $1/D_0$ en el prefactor procede de la normalización de la serie de Fourier. Para cada resto $r_0$ se ha usado
$$
 \sum_{l\in\mathbb Z}K(r_0/a+D_0l,w)
   =D_0^{-1}\sum_{j\in\mathbb Z}
        \widetilde K(j/D_0,w)e(jr_0/(D_0a)).
$$
Con $d=(a,|h|)$, $a=dA_0$, $h=d h'$ tenemos $G(D_0a,D_0h,k)=0$ salvo si $D_0d\mid k$, y entonces vale $D_0d\,G(A_0,h',k/(D_0d))$. Basta sumar en los $D_0d$ levantamientos de cada resto módulo $A_0$. Para $(h',A_0)=1$,
$$
 |G(A_0,h',k)|\le\sqrt{2A_0}.
$$
Al desarrollar el cuadrado por diferencias $z$, la suma interior se anula salvo si $A_0\mid 2z$, con a lo sumo dos restos. Esta estimación por sí sola perdería en (9) cuando $A_0J/p$ es grande.

### 3.3. Media sobre los módulos después de completar

Fijo $d\mid |h|$, $j$ y un bloque $X\le A_0<2X$, $X$ potencia de dos, con $dA_0\le T$. Como $p$ es primo mayor que $a$ y $D_0$, los $b$ que quedan en (9) son $b=b_0+D_0 d\ell$, con $0\le b_0<D_0d$ y $p b_0\equiv j\bmod D_0d$. Escribo $\ell=e_0+2m$, $e_0=0,1$, y $k_*=(j-p b_0)/(D_0d)-p e_0$. Para $A_0>1$ trasladar el índice de la suma por $\overline{h'}p m$, donde $\overline{h'}$ es el inverso de $h'$ módulo $A_0$, da
$$
 G(A_0,h',k_*-2pm)=G(A_0,h',k_*)\,
 e\left(\frac{\overline{h'}(k_*p m-p^2m^2)}{A_0}\right). \tag{10}
$$
La separación por paridad evita dividir por dos en módulos pares.

Pongo $M_0=\lceil 2XJ/p\rceil\le 2X$. Sea $B(A_0)$ el supremo, para intervalos de a lo sumo $M_0$ enteros y término lineal real arbitrario $\beta$, del módulo de
$$
 \sum_{m\text{ en el intervalo}} e(-\overline{h'}p^2m^2/A_0+\beta m).
$$
Se usa solo en módulos coprimos con $h'$. Para $A_0=1$ basta $B(1)=M_0\le2$. Afirmo que, para todo $\kappa>0$,
$$
 \sum_{\substack{X\le A_0<2X,\ dA_0\le T\\(A_0,h')=1}} B(A_0)^2
 \ll_\kappa n^\kappa X M_0. \tag{11}
$$
Para $A_0>1$, al cuadrar y agrupar por las diferencias $1\le r<M_0$, la suma geométrica da la cota
$$
 B(A_0)^2\le M_0+
 2\sum_{1\le r<M_0}\min\big(M_0,1/(2\|2r p^2\overline{h'}/A_0\|)\big),
$$
con valor $M_0$ en el mínimo si la distancia es cero. Para $0\le y\le1/2$ la condición de distancia $\le y$ exige un entero $z$, $|z|\le 2Xy$, con
$$
 A_0\mid 2r p^2-h' z .
$$
El entero de la derecha no se anula, pues $|h'|\le p$, $X\le p/2$ y $r\ge1$. Tiene tamaño $O(n^3)$. El número de divisores de cualquier entero positivo $N$ es $O_\xi(N^\xi)$ para todo $\xi>0$. Para verlo, si $l$ primo es suficientemente grande se tiene $k+1\le 2^k\le l^{\xi k}$ y para cada uno de los primos restantes el cociente $(k+1)/l^{\xi k}$ es acotado. Se multiplican estas desigualdades en la factorización. Hay por tanto $\ll_\kappa n^\kappa(1+Xy)$ módulos posibles. Sumando por distancias diádicas desde $1/M_0$, con la primera zona incluyendo cero, se obtiene $\ll_\kappa n^\kappa X$ para la suma de cada mínimo sobre los módulos, absorbiendo los logaritmos al reducir el exponente auxiliar y usando $M_0\le2X$. Esto prueba (11), también para $M_0=1$.

En (9) se suma el peso de (8) por partes en los intervalos consecutivos de longitud $M_0$ de la variable $m$ de (10). En cada intervalo cuesta a lo sumo $B(A_0)$ veces la suma del máximo del módulo y la variación del peso. El argumento $bp/(D_0aJ)$ avanza en pasos $2p/(A_0J)$, y en $M_0$ pasos avanza al menos uno. Los máximos sumados sobre los intervalos están por ello acotados por $O(c(1+n^\theta c^4)^6(1+c|j|/D_0)^{-2})$ por (8). En efecto, en cualquier unidad de la recta del argumento hay máximos elegidos de a lo sumo tres intervalos, puesto que los intervalos alternos tienen sus muestras separadas por más de $M_0$ pasos. La suma de las variaciones se acota por la integral en $w$ de la derivada de (8), del mismo orden. Para $A_0=1$ basta la suma absoluta de los pesos. Así (9)–(10) y la cota de la suma completa dan
$$
 |S_{dA_0}(D_0)|\ll
 \frac{p(c+D_0)(1+n^\theta c^4)^6}{D_0\sqrt{A_0}} B(A_0)
$$
una vez sumados $j$ y las dos paridades. Por Cauchy y (11) la contribución del bloque a (7) es
$$
 \ll_\kappa n^\kappa
 \frac{p(c+D_0)(1+n^\theta c^4)^6}{D_0}\sqrt{X(1+XJ/p)} .
$$
Sumar las potencias de dos hasta $T/d$, luego $d\mid |h|$, cuesta a lo sumo otro factor $O_\kappa(n^\kappa)$ respecto de la cota con $X=T$. Cambiar los exponentes auxiliares prueba (7), incluso con $1/D_0$ en vez de $D_0$ en el primer factor.

### 3.4. Criba en el segundo denominador

Uso la criba cuadrática de Selberg en la siguiente forma elemental. Con $z=n^\theta$ y $\varphi$ la función de Euler, pongo $G_*=\sum_{l\le z}\mu(l)^2/\varphi(l)$, donde aquí $\mu$ es la función de Möbius. Entonces $G_*\gg\log z$, pues se puede sustituir $\varphi(l)$ por $l$ para minorar y la proporción de enteros $1\le l\le m$ que no son libres de cuadrados es a lo sumo $\sum_{j=2}^\infty j^{-2}\le3/4$ por suma de múltiplos. Basta sumación parcial. Con
$$
 y_l=\frac{\mu(l)}{\varphi(l)G_*},\qquad
 b_d=d\sum_{l\le z,\ d\mid l}\mu(l/d)y_l
$$
tenemos $b_1=1$, $|b_d|\le d$ y
$$
 \sum_{d,e\le z}\frac{b_d b_e}{[d,e]}=\frac1{G_*}.
$$
En efecto, $\sum_{d\le z,\ l\mid d} b_d/d=y_l$ por inversión elemental de divisores. Al escribir $(d,e)=\sum_{l\mid d,\ l\mid e}\varphi(l)$ y $[d,e]=de/(d,e)$ la suma se vuelve $\sum_l\varphi(l)y_l^2$. Las identidades de Möbius y de Euler se obtienen respectivamente por inclusión y exclusión sobre los primos y por separar los enteros hasta un módulo según su máximo común divisor con él.

En los primos de (6) $q>z$ y por ello $(\sum_{d\le z,\ d\mid q} b_d)^2=1$. Fuera de esos primos el peso es no negativo. Para $\|\gamma\|\le t$ se tiene $K_T(\gamma)\ge4T/\pi^2$ por el cociente de senos y continuidad en cero. Mayoro el conteo del §3.1 por la suma sobre $q,m$ con los pesos suaves allí fijados, el cuadrado de la criba y $\pi^2 K_T(h(q/p)^2-m q/p)/(4T)$. Se desarrolla el cuadrado antes de separar el modo cero. Este modo cuesta a lo sumo
$$
 O\left(\frac{t QJ}{\log n}
         +t n^{4\theta}(Q+J+1)\right),
$$
usando la fórmula de $S_0([d,e])$ y $\sum_{d,e\le z}|b_d b_e|\ll n^{4\theta}$. En los restantes modos se toman módulos. Con $D_0=[d,e]\le n^{2\theta}$, la cota (7) con $\kappa=\theta$ y la simetría en $a$ pagan en total
$$
 \ll n^{63\theta}\big(p\sqrt t+\sqrt{pJ}\big).
$$
Se han usado $D_0(c+D_0)(1+n^\theta c^4)^6\ll n^{58\theta}$ y $1/T\ll t$. Ahora $t QJ=4 s_0\sigma p$, $t\le 2n^{-\omega+2\theta}$, $Q/p\le n^{2\theta}$ y $J/p\le16n^{-\omega}$. Los dos errores son $O(p n^{-\omega/4})$, lo que demuestra (6). Esta criba solo se usa para la variable $q$. En $p$ se mantiene uniformidad individual.

## 4. Aplicación a los grupos de frecuencias

### 4.1. Una fila de la matriz de coincidencias

Divido $[u,v]$ en un número acotado, en función de $u,v$, de intervalos de longitud $\le\theta$. Trabajo con un bloque de primos de $(n^\alpha,n^\beta]$ de esa división. Pongo
$$
 M=\lceil 12/\theta\rceil,\qquad
 r_{ph,qk}=\frac n{pq}\|h q/p-k p/q\|,\qquad
 L_{ph,qk}=\min(1,r_{ph,qk}^{-1},(\lambda r_{ph,qk})^{-M}),
$$
con valor uno si $r_{ph,qk}=0$. En cada fila $(p,h)$, $1\le |h|\le2 n/p^2$, se cumple
$$
 \boxed{\quad
 \frac1p\sum_{q\ne p}\sum_{1\le |k|\le 2\sigma n/q^2} L_{ph,qk}
 \ll \sigma L,\qquad \lambda\le\sigma\le1 .
 \quad} \tag{12}
$$
La suma se refiere a los demás primos del bloque. Nótese el peso $1/p$, fijo para la fila. Para probarlo considero cada intervalo diádico $Q<q\le2Q$ que encuentre el bloque, con $Q$ potencia de dos. Las distancias $\le pQ/n$ se cuentan por (6) con $s_0=1$. Después, para $s_0=2,4,8,\ldots$ hasta $n^{2\theta}$, se cuentan las distancias entre $s_0pQ/(2n)$ y $s_0pQ/n$ con peso a lo sumo
$$
 \min\big(1,4/s_0,(4/(\lambda s_0))^M\big).
$$
La suma de los pesos multiplicados cada uno por su $s_0$ es $O(L)$. Se pagan $O(1)$ por escala hasta $4/\lambda^2$ y una geométrica de razón $2^{1-M}$ desde allí, con primer término acotado. La suma de los pesos solos es $O(1)$. Las distancias restantes tienen peso $O((\lambda n^{2\theta})^{-M})=O(n^{-12})$, pues $\lambda\ge n^{-\theta}$ y la última potencia de dos excede $n^{2\theta}/2$. Basta la cota trivial de $O(n^2)$ términos para esa parte. Con (6) y $O(\log(2n))$ bloques diádicos el resultado es
$$
 \ll \sigma L+n^{-\omega/4}\log(2n)+n^{-10}\ll\sigma L.
$$

### 4.2. Qué añade una fase de clase

Para $1\le|h|\le2H_p$ la expresión exacta en cada fila es
$$
 I_p(x)e(h z_p(x))
  =\frac1p\sum_{a=0}^{p-1}
       e\big((a/p+h/p^2)(x-a_p)\big). \tag{13}
$$
Para estimar los productos uso temporalmente un peso $U$ suave en la recta, $0\le U\le1$, igual a uno en $[0,1]$ y nulo fuera de $[-\lambda,1+\lambda]$, con derivadas de orden $l$ acotadas por $O_l(\lambda^{-l})$. Se obtiene con dos transiciones suaves monótonas a escala $\lambda$, con variación total dos. Escribo $\mathcal M f=n^{-1}\sum_{x\in\mathbb Z}U(x/n)f(x)$ extendiendo filas y fases a todos los enteros. Para $p\ne q$, la progresión de intersección tiene paso $pq$. La diferencia de fase de las expresiones de (13) avanza en pasos $h q/p-k p/q$ sobre ella. Por tanto
$$
 \left|\mathcal M I_pI_q e(h z_p-k z_q)\right|\ll L_{ph,qk}/(pq).
$$
En efecto la suma sin cancelación cuesta $O(1/(pq))$. Una diferencia de paso uno en el índice cuesta a lo sumo dos en suma de módulos por la variación, dando el segundo término del mínimo al dividir por el factor de Fourier. Al tomar $M$ diferencias de paso uno en el índice de la progresión, el módulo de cada diferencia del peso es $\ll_M (pq/(n\lambda))^M$ por integración de la derivada, y quedan $O_M(n/(pq))$ términos. En la transformada se multiplica por un factor de módulo $\ge(4\|h q/p-k p/q\|)^M$. Tomar la menor de las tres cotas da el resultado, admitiendo una constante que depende de $M$. El peso permite acortar la cola armónica en (12).

Sea $Z_p(x)=\sum_{1\le |h|\le 2H_p}c_{p,h} e(h z_p(x))$ en cada fila, con coeficientes complejos arbitrarios. Se obtiene, **dentro de un bloque** y para cualquier subconjunto de sus primos,
$$
 \sum_{p\ne q}
 \left|\mathcal M I_p I_q Z_p\overline{Z_q}\right|
 \ll \lambda L\sum_{p}\frac1p\sum_h|c_{p,h}|^2 . \tag{14}
$$
Basta desarrollar, usar $2|c_{p,h}c_{q,k}|\le(q/p)|c_{p,h}|^2+(p/q)|c_{q,k}|^2$ y (12) con $\sigma=\lambda$ en ambos sentidos.

De hecho esta última estimación fuera de la diagonal admite aún fases arbitrarias **por frecuencia**. Para precisarlo, en cada término $(p,h)$ de $I_p Z_p$ sustitúyase el carácter de (13) por la suma sobre $a$ de términos en $a/p+h/p^2$ con coeficientes de módulo $\le |c_{p,h}|/p$, incluyendo ya el coeficiente $c_{p,h}$. Para cada $(p,h),(q,k)$ las $pq$ diferencias de frecuencias forman una malla trasladada de paso $1/(pq)$ por coprimalidad. La más próxima a cero está a distancia $\|h q/p-k p/q\|/(pq)$. El término correspondiente tiene la misma cota que antes por los módulos, aplicando las diferencias ahora en $x$. Los demás cuestan juntos
$$
 \ll \frac{|c_{p,h}c_{q,k}|}{pq}\left(\frac{pq}{n\lambda}\right)^M
$$
por la separación y $\sum_{l\ge1}l^{-M}=O(1)$. Esta parte cabe en (14) por $pq/(n\lambda)\le n^{-\omega+\theta}$ y la cota trivial de $O(n^2)$ términos por fila de la matriz.

Necesitaré asimismo la siguiente versión con **frecuencias de tamaños diferentes**. Permito $1\le |h|\le2 n/p^2$ en $Z_p$ y pongo $w_{ph}=\lambda+|h|p^2/n$. Por (12),
$$
 \frac1p\sum_{q\ne p}\sum_{1\le |k|\le2n/q^2}
       \frac{L_{ph,qk}}{w_{qk}}\ll L^2.
$$
Para $|k|\le2\lambda n/q^2$ se usa $w_{qk}\ge\lambda$. Después se duplica $\sigma$ hasta uno, recortando la última escala, y en cada franja nueva $w_{qk}\ge\sigma$ para la cota (12) de esa franja. Hay $O(L)$ pasos. Con
$$
 2|c_{p,h}c_{q,k}|\le
 \frac{q w_{ph}}{p w_{qk}}|c_{p,h}|^2+
 \frac{p w_{qk}}{q w_{ph}}|c_{q,k}|^2
$$
se concluye en el mismo bloque
$$
 \sum_{p\ne q}
 \left|\mathcal M I_p I_q Z_p\overline{Z_q}\right|
 \ll L^2\sum_{p}\frac1p\sum_h w_{ph}|c_{p,h}|^2. \tag{14a}
$$
Se trata de la prueba ponderada de Schur. Es esencial que (6) permita dejar $h$ fijo incluso al disminuir $\sigma$ para la otra coordenada.

Dentro de un solo primo la diagonal se calcula en la clase exacta contando cada índice módulo $p$, que ocurre $n/p^2+O(1)$ veces. Para todo $Z_p$ como arriba,
$$
 \mathbb E I_p|Z_p|^2=(1+O(p^2/n))\frac1p\sum_h |c_{p,h}|^2
 \tag{15}
$$
por Parseval finito y $4n/p^2<p$ eventualmente. Para fases arbitrarias por frecuencia sigue habiendo una cota por arriba $(1+O(R\log(2n)))p^{-1}\sum_h|c_{p,h}|^2$ en $I$, por la separación $1/p^2$ dentro del primo como en §2.2. La ganancia del §5 para las clases usa además **el soporte y la forma en la fila** de (13). Una estimación del operador entero sin esa información no permite retirar la diagonal al restringir.

## 5. Restricción y prueba de (1) y (2)

### 5.1. Cancelación en los puntos múltiples

Primero supongo media cero en cada fila, $|\psi_p|\le1$ en su malla. En un bloque desarrollo el cuadrado de $\sum I_p\psi_p$. Sobre $E$ la diagonal cuesta $\le\mathbb E1_E D_A$. Los restantes términos se estiman con el peso de $\mathcal M$ por (14) y Parseval, con coste $\ll\lambda L$. Al restar los de $I\setminus E$ se paga a lo sumo $\mathbb E1_{I\setminus E}D_A(D_A-1)$.

Para retirar los términos de fuera de $I$ solo hace falta mayorar el negativo de la suma no diagonal, que es a lo sumo la diagonal porque el módulo al cuadrado es no negativo. En los dos tramos de borde de longitud total $\le 2\lambda n+2$ cada resto del índice de una fila se presenta $O(\lambda n/p^2+1)$ veces. Por tanto, para máscaras incluso sin cota puntual pero con media cuadrática $\le C$ en su malla, la diagonal exterior cuesta a lo sumo
$$
 O_C\left(\sum_{p\in A}(\lambda/p+p/n)\right)
 =O_C(\lambda+R).
$$
No se toman valores de la marca fuera del intervalo. Sumando primero las funciones de los bloques y aplicando Cauchy se pierde solo una constante por su número fijo. Así sale (1) para esta parte. No se deduce (14) entre bloques distintos.

Para las constantes $d_p=c_{p,0}-b$ se cumple $\sum d_p/p=0$, $|d_p|\le2$. La parte no diagonal en todo $I$ es
$$
 \mathbb E\sum_{p\ne q\in A} I_p I_q d_p\overline{d_q}
 =-\sum_{p\in A}|d_p|^2/p^2+O(R)\le O(R)
$$
por el recuento individual de las parejas. Restar fuera de $E$ y pagar la diagonal en $E$ cuesta $\le4\mathcal L_A(E)$. Esto y el primer argumento aplicado a $(\psi_p-c_{p,0})/2$ prueban (1). Para dos subfamilias $A,B$ de masas separadas de cero, en el régimen de (5) con $r,\delta\to0$, tomar constantes centradas en $A\cup B$ da en particular
$$
 \mathbb E1_E |D_A/s_A-D_B/s_B|^2=o(1).
$$
Así se recupera el equilibrio de los grados de dos franjas en la parte que cuesta energía. La idea de retirar el complemento en la parte no diagonal procede de [B-101, §1](../operadores/informe.md) y [B-152, §5](../estructura_filas/informe.md). El equilibrio es afín a [B-211, (21)](../ecos_traslados/informe.md).

### 5.2. Media sin marca

Sea $\mu_p$ la medida de §1.3 con $\phi=1$. Entonces
$$
 \widehat\mu_p(0)=s_B+O(p n^v/n),\qquad
 |\widehat\mu_p(h)|\ll (n^{-u}+p n^v/n)\log(2n)\quad(p\nmid h).
 \tag{16}
$$
El cero es (4) fila por fila. Para las demás frecuencias, $t=t_p$ recorre $J_0=n/p+O(1)$ índices consecutivos. La clase de $q\in B$ exige $t\equiv(a_q-a_p)p^{-1}\bmod q$. Resto $1/q$ al indicador de esa clase. En un bloque diádico $Q<q\le2Q$ se tiene una suma en las frecuencias $a/q$, $1\le a<q$, de módulo de coeficiente $\le1/Q$. Las fracciones están a distancia mutua al menos $1/(4Q^2)$. Al ordenar desde $h/p$, la más cercana cuesta $\le J_0/Q$ y las demás juntas $\ll Q\log(2n)$ por la suma geométrica. Sumar los bloques y multiplicar por $p/n$ da la cota. Las medias retiradas cuestan $\ll s_B p^2/n$ por $p\nmid h$. Este es el argumento lineal de [B-152, (4)](../estructura_filas/informe.md).

### 5.3. La prueba dual por fila

Tomo $\phi$ como en (2) y en cada malla uso
$$
 \psi_p(z)=\int K_{2H_p}(z-y)\,d\overline{\nu_p}(y).
$$
Por la positividad del núcleo,
$$
 |\psi_p(z)|\le \int K_{2H_p}(z-y)\,d\mu_p(y)
 \le s_B+O(R)+|e_p(z)|,\qquad
 \frac1p\sum_{z\bmod1,\ pz=0}|e_p(z)|^2
 \ll H_p(n^{-u}+p n^v/n)^2\log^2(2n)\ll n^{-\omega/2}.
 \tag{17}
$$
Aquí $e_p$ es la parte sin constante de la convolución con $\mu_p$. Se usa (16) y Parseval finito. En el último paso, $H_p n^{-2u}\le n^{1-4u}$ y $H_p p^2 n^{2v-2}\le n^{2v-1}$. Se obtiene también $\sum_{h\bmod p}|\widehat\psi_p(h)|^2\ll1$ con la convención de coeficientes de la malla. El uso del cuadrado en (17) deja que los primos de $B$ sean bastante mayores que $p$.

Sea $\mathcal C=\{D_A+D_B\ge2\}$. Se puede repetir §5.1 con $E=\mathcal C$ para estas $\psi_p$, aunque la cota puntual por uno haya cambiado. En efecto, los términos no diagonales en $I\setminus\mathcal C$ se anulan. Basta la cota cuadrática por fila para (14) y para el mismo descuento en los tramos exteriores a $I$, y la cota de las medias para tratar constantes. En la diagonal, $\mathbb E1_{\mathcal C} D_A\le2w_*$ y
$$
 \sum_{p\in A}\mathbb E I_p |e_p(z_p)|^2\ll n^{-\omega/2}
$$
por (15) y (17). Por tanto, con $b=\overline{\bar\nu}$,
$$
 \mathbb E1_{\mathcal C}
 \left|\sum_{p\in A} I_p(\psi_p(z_p)-b)\right|^2
 \ll w_*+\lambda L. \tag{18}
$$
No se ha aplicado (1) a máscaras sin su cota, ni se ha pagado $H_p w_*$ en la diagonal.

Al multiplicar la suma de (18) por $D_B\phi$ y promediar, fuera de $\mathcal C$ no queda ninguna contribución por disjunción. El resultado exacto del producto es
$$
 \sum_{p\in A}\frac1p
 \left(
 |\widehat\nu_p(0)-\bar\nu|^2+
 \sum_{0<|h|<2H_p}(1-|h|/(2H_p))|\widehat\nu_p(h)|^2
 \right).
$$
En efecto, la integral de $\psi_p$ contra $\nu_p$ da los cuadrados ponderados al abrir $K_{2H_p}$, y el descuento de la constante global es $s_A|\bar\nu|^2$. Cada peso para $1\le|h|\le H_p$ es al menos $1/2$. Aplicar Cauchy con (18) y $\mathbb E D_B^2\ll1$ demuestra (2). El mismo argumento funciona para cualquier marca de valores en un espacio de Hilbert de dimensión finita y norma a lo sumo uno, reemplazando los cuadrados por cuadrados de normas. Se usa el producto interno en la dualidad, la desigualdad triangular en (17) y se aplican (14)–(15) por coordenadas sumando ambos miembros.

## 6. Variación total de las celdas

Pruebo (3) directamente con error $\sqrt{w_*}$. Aplicar solo Cauchy a las frecuencias de (2) daría una raíz más. En cada fila elijo una función $a^{(p)}$ constante de módulo a lo sumo uno en cada celda, de forma que
$$
 \int a^{(p)}\,d\nu_p-\bar\nu\,\mathbb E_p a^{(p)}
 =\sum_{J\in\mathcal J_p}\left|\nu_p(J)-\frac{|J|}p\bar\nu\right|.
$$
Aquí $\mathbb E_p$ es la media en la malla de $p$ puntos y se escoge la fase opuesta a la de cada sumando, con valor cero si el sumando se anula. Permito hasta $2H_p+1$ celdas no vacías. Sea $T_p=\lfloor n/p^2\rfloor$ y $\psi_p=K_{T_p}*a^{(p)}$ por convolución con la probabilidad uniforme en la malla. Como $T_p<p$ eventualmente, el núcleo tiene media uno allí. Por tanto $|\psi_p|\le1$ y la media de $a^{(p)}$ se conserva.

La versión directa de (16) con la norma uno de las frecuencias del indicador de las celdas puede costar $O(H_p (n^{-u}+p n^v/n)\log^2(2n))$, pues cada intervalo de la malla tiene norma uno de Fourier $O(\log(2p))$ por la suma geométrica. Este coste no es necesariamente pequeño, en particular si $B$ llega a primos mucho mayores que $p$.

Para evitarlo supongo $\lambda$ suficientemente pequeña, ya que en el resto del rango basta $|\nu_p|\le\mu_p$ y (16). Pongo $g_p=|a^{(p)}-\psi_p|$. Mido en $\mu_p$ los bordes de radio $b\ge 1/T_p$ de la partición. Las fronteras se sitúan a medio camino entre puntos consecutivos de la malla. Ensancho a radio $2b$ y convoluciono el indicador de la unión ensanchada con $K_{T_p}$. En todo borde original el valor está separado de cero por una constante absoluta, pues $K_{T_p}(z)\ge4T_p/\pi^2$ para $\|z\|\le1/(2T_p)$ y $T_p=o(p)$. Su integral contra $\mu_p$ es la del indicador ensanchado contra la densidad $K_{T_p}*\mu_p$ en la malla, por simetría. Esta densidad tiene media $\ll1$ y parte centrada de norma dos $O(n^{-\omega/4})$ por la prueba de (17) con $T_p$ en vez de $2H_p$. La unión ensanchada ocupa $O(H_p(b+1/p))$ de la malla. Por Cauchy para la parte centrada, la masa de los bordes originales es $O(H_p b+n^{-\omega/4})$.

Fuera de esos bordes se tiene $g_p\ll1/(T_p b)$ por la cola del núcleo, sumando $p/(4T_p j^2)$ desde $j\ge p b$. Dentro de los bordes de radio $1/T_p$ uso la cota trivial dos. Para las coronas de distancias entre $2^j/T_p$ y $2^{j+1}/T_p$ uso el coste $O(2^{-j})$ por la masa con radio exterior. Basta tomar estas coronas hasta $2^j$ del orden de $T_p/H_p$, pues para distancias mayores el coste es $O(H_p/T_p)$ contra toda la medida. Se obtiene
$$
 \int g_p\,d\mu_p
 \ll \frac{H_p}{T_p}\log\frac{2T_p}{H_p}+n^{-\omega/4}
 \ll \lambda L,
 \tag{19}
$$
por $H_p/T_p\le2\lambda$ y la monotonía de $x\log(2/x)$ para $x$ suficientemente pequeño. La cuenta admite celdas con un solo punto y cualquier convención de los extremos.

Hay una conclusión de operador útil para estudiar las traslaciones. Permito cualquier $a^{(p)}$ acotada por uno, constante en las celdas de cada fila, y escribo $b_0=s_A^{-1}\sum_{p\in A}(\mathbb E_p a^{(p)})/p$. Con $E\subset I$ arbitrario se tiene
$$
 \boxed{\quad
 \mathbb E1_E
 \left|\sum_{p\in A} I_p \big(a^{(p)}(z_p)-b_0\big)\right|^2
 \ll \mathcal L_A(E)+\lambda L^3.
 \quad} \tag{19a}
$$
Para verlo, (19) sirve con $B=A\setminus\{p\}$ para cada $p$ por separado. También $p\mathbb E I_p g_p(z_p)\ll\lambda L$, pues para la malla uniforme valen las mismas cotas de borde y de cola sin el error de norma dos, y cada resto aparece $n/p^2+O(1)$ veces. Esto trata la propia clase. Por Cauchy puntual y $g_p\le2$,
$$
 \mathbb E\left|\sum_{p\in A} I_p(a^{(p)}(z_p)-\psi_p(z_p))\right|^2
 \le 2\sum_{p\in A}\mathbb E I_p D_A g_p(z_p)\ll\lambda L.
$$

Falta controlar las máscaras alisadas $\psi_p$, que pueden tener frecuencias superiores a $2H_p$. Los coeficientes de $a^{(p)}$ en la malla, normalizados por la media, satisfacen, tomando representantes $|h|\le p/2$,
$$
 \sum_{|h|\ge J}|\widehat a^{(p)}(h)|^2\ll H_p/J
 \qquad(1\le J\le T_p).
$$
En efecto, trasladar $l$ pasos hacia la derecha cambia la función en a lo sumo $(2H_p+1)l$ puntos por los cortes de la partición. Se promedia su diferencia al cuadrado para $1\le l\le\lceil p/J\rceil$. Por Parseval cada coeficiente con $|h|\ge J$ tiene peso medio $2-2\mathbb E_l\cos(2\pi l h/p)\ge1$ por la suma geométrica de módulo $\le p/(2|h|)$ antes de dividir por el número de pasos. La cota superior del promedio es $O(H_p/J)$.

Las frecuencias de $\psi_p$ son las de $a^{(p)}$ multiplicadas por los pesos triangulares del núcleo, sin identificación de dos índices pues $2T_p<p$. Entonces
$$
 \sum_{0<|h|<T_p} w_{ph}|\widehat\psi_p(h)|^2\ll\lambda L.
$$
Para $|h|\le\lambda n/p^2$ se usa $w_{ph}\le2\lambda$ y Parseval. Para cada bloque restante $J\le |h|\le 2J$, duplicando $J$ desde $\lambda n/p^2$, se paga $O((Jp^2/n) H_p/J)=O(\lambda)$. Hay $O(L)$ bloques. Aplicar §5.1 con (14a) en lugar de (14) da $O(\mathcal L_A(E)+\lambda L^3)$ para la media del cuadrado de la suma centrada con estas máscaras. El peso de borde $U$ mantiene el parámetro $\lambda$ original en (14a), y las máscaras siguen acotadas por uno. Esto demuestra (19a). Si $\lambda$ está separado de cero basta la cota trivial de $\mathbb E D_A^2$.

En particular, en (3) se puede medir cualquier función común $G$ con $\mathbb E|G|^2\le1$ soportada en $E$, reemplazando $D_B\phi$ por $G$ tanto en $\nu_p$ como en $\bar\nu$ y $\sqrt{w_*}$ por $\sqrt{\mathcal L_A(E)}$. Basta la identidad inicial del apartado, pues tras sumar con peso $1/p$ el resultado es $\mathbb E G\sum_{p\in A}I_p(a^{(p)}(z_p)-b_0)$ y se aplica Cauchy con (19a). Para (3) se toma $\mathcal C=\{D_A+D_B\ge2\}$, $\mathcal L_A(\mathcal C)\le2w_*$ y $G=1_{\mathcal C}D_B\phi$ dividido por una constante suficiente, ya que $\mathbb E D_B^2\ll1$ y fuera de $\mathcal C$ no hay cruces. Si se presentan los arcos de (3) como intervalos del círculo con longitud ordinaria en vez de contar la malla, el coste adicional por fila es $O((H_p+1)/p)$, pues $|\bar\nu|\ll1$ por (16), y queda dentro del error.

### 6.1. Transformaciones del exceso y muchas consultas

Uso ahora $A=P$, $\mathcal C=\{D\ge2\}$ y la normalización de [B-211](../ecos_traslados/informe.md),
$$
 f=(D-1)_+/s,\qquad C(T)=\mathbb E f(x)f(Tx)
$$
para una permutación $T$ de $I$. En particular $\mathbb E f=w/s$ y $\mathbb E f^2=1-w/s^2+O(\rho)$ por $(D-1)_+^2+(D-1)_+=D(D-1)$. Sea $\mathcal H$ un repertorio común de $K\ge1$ permutaciones, elegidas incluso después de fijar las clases. Con el mismo número de celdas permitido en (3) resulta
$$
 \boxed{\begin{aligned}
 &\sum_{p\in P}\frac1p
  \max_{T\in\mathcal H,\ \mathcal J_p}
  \sum_{J\in\mathcal J_p}
  \left|p\,\mathbb E I_p f(Tx)1_{z_p\in J}
                    -\frac{|J|}p C(T)\right|\\
 &\hspace{35mm}\ll
     \sqrt{K(w+\lambda L^3)}+K w .
 \end{aligned}} \tag{19b}
$$
En particular se conserva la ley a la vez para todas esas consultas fuera de una masa recíproca $o(1)$ de filas si $K(w+\lambda L^3)\to0$. Se permite adaptar la partición de una fila al desplazamiento. Para una sola celda, B-211, (20) da un control de excepciones más fino en su dominio. Aquí el precio adicional permite verificar el reparto interno.

Para probar (19b), elijo en cada fila un maximizador $T_p,\mathcal J_p$ y las fases $a^{(p)}$ que dan las sumas de valores absolutos. Para cada $T$ pongo
$$
 A_T=\{p:T_p=T\},\quad
 m_T=\sum_{p\in A_T}(\mathbb E_p a^{(p)})/p,\quad
 Y_T=\sum_{p\in A_T} I_p a^{(p)}(z_p).
$$
La suma de la izquierda de (19b) es exactamente $\sum_T\mathbb E f(Tx)(Y_T(x)-m_T f(x))$. Sobre $\mathcal C$ aplico (19a) a las máscaras $\varepsilon_{T_p}a^{(p)}$ con signos independientes uniformes. La constante que se resta por fila es $\sum_T\varepsilon_T m_T/s$. En $\mathcal C$ se tiene $D/s=f+1/s$, $|\sum_T\varepsilon_T m_T|\le s$ y $\mathbb E1_{\mathcal C}\le w$. Por tanto la suma con signos tras sustituir $D/s$ por $f$ también tiene media cuadrática sobre $\mathcal C$ de orden $O(w+\lambda L^3)$. Al promediar en los signos queda
$$
 \sum_{T\in\mathcal H}\mathbb E1_{\mathcal C}|Y_T-m_T f|^2
 \ll w+\lambda L^3.
$$
Cauchy con $\sum_T\mathbb E f(Tx)^2\ll K$ da el primer término. Fuera de $\mathcal C$, $f(x)=0$, $|Y_T|\le1$ y basta la media $w/s$ para cada $T$. Esto da el segundo término.

Se puede usar $f_S(Tx)$ en la consulta, con $f_S=(D_S-1)_+/s_S$ para cualquier $S\subset P$ de masa $s_S$ separada de cero, conservando $C(T)$ en la referencia. En efecto, $\mathbb E f_S\le w/s_S$, $\mathbb E f_S^2\ll1$ y $\|f_S-f\|_2^2\ll w+\rho$ por el cálculo de las constantes del §5.1. Explícitamente, en $\mathcal C$ se usa $D_S/s_S-D/s$ con coeficientes cuya media ponderada es cero y se pagan las dos indicadoras de unión en $\mathcal C$ a coste $O(w)$ en el cuadrado. Fuera de $\mathcal C$ ambos excesos son cero. El argumento de los signos da primero la referencia $\mathbb E f(x)f_S(Tx)$, que difiere de $C(T)$ en $O(\sqrt{w+\rho})$ por Cauchy, uniformemente en $T$. El cambio dentro del máximo cuesta ese error multiplicado por $s$ porque las celdas reparten la malla. Queda absorbido en (19b).

Para una traslación cíclica $0\le h<n$, el punto $y=Tx$ usa $x=y-h$ en $y>h$ y $x=y-h+n$ en $y\le h$. Los residuos en $y$ son por tanto $a_p+h$ y $a_p+h-n$, y en la celda se evalúa el índice de $x$ en cada tramo. Para $-n<h<0$, en $y>n+h$ se usa $x=y-h-n$ y en el resto $x=y-h$. Si todos los saltos elegidos admiten representantes con $|h|\le b_n=o(n)$ se puede usar en toda la consulta la clase $a_p+h$ con índice $(y-h-a_p)/p$, añadiendo $O(b_n/n+R)$ a (19b). En efecto para cualquier clase de $p$ y cualquier tramo de $|h|$ enteros la suma de $f$ en ella, multiplicada por $p/n$, es $O(|h|/n+p|P|/n)$ por $f\le D/s$ y el resto chino contra las otras clases, pagando la del propio primo por $|h|/p+1$. La misma cota sirve para $f_S$ con las constantes indicadas. Los dos tramos discrepantes se estiman antes de maximizar, pues las celdas no duplican su masa.

### 6.2. Límite del número de permutaciones libres

Hay una frontera para el requisito sobre $Kw$ incluso con una sola celda. Condicionalmente a una sucesión de perfiles con $w\to0$, en cada uno se puede construir un repertorio de permutaciones con $K w\to\log(v/u)$ para el que el miembro izquierdo de (19b) es al menos $1-o(1)$. Todas tienen $C(T)=0$. Se refiere a permutaciones arbitrarias, no a traslaciones enteras ni a un contraejemplo a (19b) con su error.

Antes compruebo que $n^{-u}=o(w)$. Tomo $u<b<\min(v,(1+u)/3)$ fijo, lo que es posible por $2u<1$. Sea $d$ el grado de $(n^u,n^b]$. El producto de tres primos distintos supera $n$, por lo que la media del tercer factorial es $O(n^{3b-1})$. Así $\mathbb E d^2(d-1)_+=O(1+n^{3b-1})$ por (4), mientras $\mathbb E d(d-1)$ tiene límite positivo. Por Cauchy,
$$
 (\mathbb E d(d-1))^2\le w\,\mathbb E d^2(d-1)_+,
 \qquad w\gg n^{1-3b}.
$$

En cada fila cuento sus posiciones con $D=1$. Son disjuntas entre filas, tienen masa total $s+o(1)$ tras dividir por $n$ y en cada una la masa es a lo sumo $n^{-u}+1/n=o(w)$. Recorro las filas agrupándolas hasta reunir masa al menos $w$ en cada grupo y descarto el sobrante final menor que $w$. Cada grupo completo tiene masa $w+o(w)$ uniformemente, de modo que su número $K$ cumple $Kw=s+o(1)$. Como $|\mathcal C|\le nw$, para cada grupo hay una permutación $T$ que lleva un subconjunto de sus posiciones de grado uno biyectivamente a $\mathcal C$ y el resto al complemento de $\mathcal C$. Son distintas porque $\mathcal C$ no está vacío. Luego $C(T)=0$ y en las filas de ese grupo la suma ponderada de las consultas con una celda vale exactamente $\mathbb E f=w/s$. Elegir la consulta propia en cada grupo da al menos $Kw/s=1+o(1)$ en el máximo. Para esta comparación cabe tomar $H_p=1$ en todas las filas. No se afirma que la condición $K\lambda L^3\to0$ sea necesaria.

### 6.3. Las dos etiquetas de un cruce

Tomo las particiones en $A$ y en $B$ disjuntos, ahora de masas $s_A,s_B$ separadas de cero, con $\lambda$ común tomado sobre $A\cup B$. Se permiten $H_p$ celdas no vacías en la fila $p$ y lo mismo en las filas de $B$. Sean $i=(p,J)$ y $j=(q,J')$ una etiqueta de cada lado. Escribo $I_i=I_p1_{z_p\in J}$ y análogamente $I_j$. Las probabilidades de referencia son
$$
 \alpha_i=\frac{|J|}{s_A p^2},\qquad \beta_j=\frac{|J'|}{s_B q^2}.
$$
Para una matriz $M_{ij}=\langle u_i,v_j\rangle$ de productos escalares reales en dimensión finita arbitraria, llamo $C_M=\max_i\|u_i\|\max_j\|v_j\|$ al coste de **esa representación** y pongo
$$
 r_i=\sum_j\beta_j M_{ij},\quad c_j=\sum_i\alpha_i M_{ij},\quad
 \delta=\sum_i\alpha_i r_i,\quad M^0_{ij}=M_{ij}-r_i-c_j+\delta .
$$
Para cualquier marca común $|\phi|\le1$,
$$
 \left|\mathbb E\,\phi\sum_{i,j} I_i I_j M^0_{ij}\right|
 \ll C_M(w_*+\lambda L^3). \tag{19c}
$$
En efecto $M^0_{ij}=\langle u_i-\sum_k\alpha_k u_k,v_j-\sum_l\beta_l v_l\rangle$. Las dos sumas centradas se estiman por (19a) en $\mathcal C=\{D_A+D_B\ge2\}$ con $\mathcal L_A(\mathcal C),\mathcal L_B(\mathcal C)\le2w_*$. Se aplica Cauchy allí, pues fuera el producto se anula. Para la extensión vectorial de (19a), se normalizan los vectores de cada lado a norma a lo sumo uno, salvo el caso trivial de un máximo cero. En los pasos de Parseval y (14a) se suma por coordenadas. Las cotas de los bordes, la diferencia por traslación, la diagonal y el descuento del complemento se hacen con normas euclídeas y $|\langle a,b\rangle|\le\|a\|\|b\|$. No se suma el error final de (19a) una vez por coordenada. El exponente de $w_*$ en (19c) aprovecha el centrado en **ambos** lados.

Esto limita las pruebas de bajo coste que pueden detectar la relación entre las dos etiquetas. Para concretarlo, supóngase $\lambda=o(1)$ y sea $M$ la indicadora de cualquier conjunto de parejas de etiquetas de probabilidad $\delta=o(1)$ bajo $\alpha\otimes\beta$, pero que cumpla
$$
 \mathbb E\sum_{i,j} I_i I_j M_{ij}\ge c_0>0 .
$$
Entonces toda representación cumple
$$
 C_M\gg_{c_0} (w_*+\lambda L^3)^{-1}. \tag{19d}
$$
Para comprobar el descuento de los márgenes basta notar que para cualquier máscara escalonada $a^{(p)}$ de módulo a lo sumo uno se tiene, sin hipótesis de pérdida,
$$
 p\,\mathbb E I_p D_B a^{(p)}(z_p)=s_B\mathbb E_p a^{(p)}+O(\lambda L)
 \qquad(p\in A).
$$
En efecto, se reemplaza la máscara por su convolución con $K_{T_p}$ al coste de (19). Tras mover el núcleo a $\mu_p$, la parte centrada cuesta $O(n^{-\omega/4})$ por la prueba de (17), y la constante es $s_B+O(R)$. Luego el coste en el promedio de restar $r_i$ es $s_A s_B\delta+O(\lambda L)$, y lo mismo para $c_j$ por simetría. Esto prueba (19d) aplicando (19c) con $\phi=1$.

Hay una aplicación uniforme. Tómese $H_p=\lfloor n^{1-\theta}/p^2\rfloor$ en toda fila, con celdas de tamaños tan iguales como sea posible. Para $M$ se toma la indicadora de las parejas **ocupadas**, es decir, aquellas en que $I_i I_j$ no es idénticamente cero en $I$. Para $p,q$ fijos hay a lo sumo $n/(pq)+1$ parejas ocupadas y su probabilidad condicional de referencia es
$$
 \ll\frac{n/(pq)+1}{H_p H_q}\ll pq\,n^{-1+2\theta}
 \le n^{-\omega+2\theta}.
$$
Por tanto $\delta=o(1)$, mientras la masa real es $\mathbb E D_A D_B=s_A s_B+o(1)$. Así (19d) se exige incluso para cualquier subconjunto de las parejas ocupadas que retenga una masa fija. Al mismo tiempo la distancia en variación total entre la ley de ambas etiquetas en un cruce uniforme y la ley producto de referencia tiende a uno, tomando como suceso el propio soporte. Este hecho vale para **todas** las clases. La discrepancia pequeña en (19c) y la discrepancia máxima para pruebas conjuntas arbitrarias son compatibles. Para obtener una brecha por esta vía bastaría conseguir, para toda elección, un suceso como el de (19d) con coste acotado, o una marca y prueba centrada con correlación de orden uno y coste acotado en (19c). Los dos apartados siguientes excluyen el primer camino en el dominio de interés.

### 6.4. Un límite del criterio conjunto sin marca

Si $A$ y $B$ están dentro de un mismo bloque de anchura $\theta$ en los exponentes, la indicadora del soporte del §6.3 ya requiere coste divergente **sin** suponer pérdida sublineal. En efecto, para toda matriz representada como allí se tiene en ese bloque
$$
 \left|\mathbb E\sum_{i,j} I_i I_j M_{ij}-s_A s_B\delta\right|
 \ll C_M\lambda L^3. \tag{19e}
$$
Para probarlo normalizo las dos familias de vectores por separado a norma a lo sumo uno. Parto cada máscara vectorial en su media de fila y su parte centrada. Las medias $u'_p,v'_q$ contribuyen $s_A s_B\delta+O(R)$ por el recuento individual de pares. En el término mixto con $v'_q$ uso para cada $p$ la medida vectorial
$$
 p\,\mathbb E I_p\left(\sum_{q\in B}I_q v'_q\right)1_{z_p\in J}.
$$
Su variación está dominada por $\mu_p$. Sus coeficientes no constantes verifican (16) en norma por el mismo argumento de separación y desigualdad triangular. Por (19) se puede suavizar la parte centrada de la primera máscara al coste $O(\lambda L)$ por fila antes de poner el peso $1/p$. La constante de la medida suavizada no contribuye, y la parte no constante cuesta $O(n^{-\omega/4})$ por la prueba vectorial de (17). Se intercambian los lados para el otro término mixto.

En el producto de las dos partes centradas se suavizan ambas máscaras a sus escalas $T_p,T_q$ al coste total $O(\lambda L)$ de nuevo por (19) y la cota puntual dos. Pasar de $\mathbb E$ a $\mathcal M$ cuesta $O(\lambda+R)$, pues la suma de $\mathcal M1_{\mathbb Z\setminus I}I_p I_q$ sobre $A\times B$ tiene ese orden por el recuento en los dos bordes. Ahora (14a) y la suma ponderada del §6, aplicadas al conjunto $A\cup B$ por coordenadas, dan $O(\lambda L^3)$ para los términos entre $A$ y $B$, al ser disjuntos y pertenecer al mismo bloque. Esto prueba (19e) al restituir las normas.

Para los sucesos de (19d) dentro de tal bloque, (19e) exige $C_M\gg_{c_0}1/(\lambda L^3)$ sea cual sea el valor de $w_*$. Así queda descartado buscar allí una separación por una relación escasa sin marca y de coste acotado. No se ha eliminado el término $w_*$ de la prueba con una marca arbitraria de (19c). La extensión a todos los pares de primos de la banda sin pérdida en el exponente de $\lambda$ requiere otro recuento.

### 6.5. Extensión sin marca a toda la banda de interés

Para $1/e\le u<v<1/2$ se pueden usar (14) y (14a) **en toda la banda**. En particular, sin restricción de cercanía entre $A$ y $B$ y sin hipótesis de pérdida,
$$
 \boxed{\quad
 \left|\mathbb E\sum_{i,j} I_i I_j M_{ij}-s_A s_B\delta\right|
 \ll C_M\lambda L^3.
 \quad} \tag{19f}
$$
En particular, en el dominio del #688, la estrategia de (19d) con una matriz de coste acotado está descartada aun entre bandas distantes. Queda la condición marcada de (19c), que permite detectar correlaciones de signo cambiante según $x$.

**Recuento para bloques distintos.** Con los parámetros del §3.1 admito ahora $p\in P$, cualquier potencia de dos $Q$ que cumpla $n^u/2\le Q\le n^v$ y cualquier $n^{-20\theta}\le\sigma\le1$, incluso por debajo de $\lambda$. La cantidad de (6) es a lo sumo
$$
 \ll \frac{p(\sigma s_0+\sqrt{\sigma s_0})}{\log n}
                 +p n^{-8\theta}. \tag{20}
$$
Además, para $|h|\ge n^{20\theta}$ se puede omitir $\sqrt{\sigma s_0}$ en esta estimación. Escribo $N_0=n/Q^2$, de modo que $c=Q/p$, $J=2\sigma N_0/c$, $t=2s_0/N_0$, $T=\lfloor1/(2t)\rfloor$. Siguen valiendo $1/p\le t\le1/8$, $cJ\ge1$, $J/p\le16n^{-\omega}$. Para producir $m$ como en §3.1, aun si $J<1$, basta
$$
 \frac{s_0 pQ/n}{J}=\frac{s_0}{2\sigma N_0^2}=o(1).
$$
Pongo $r=h q-m p$. Los candidatos dan $|r|\le U_0=2Jp$, $r\equiv hq\bmod p$ y $\|rq/p^2\|\le t$ con $k$ determinado. Se conserva la criba del §3.4, con $D_0\le n^{2\theta}$, $\sum|b_d b_e|\ll n^{4\theta}$ y $D_0=[d,e]$.

**Primer caso, $Q^3\ge n^{1+20\theta}p$.** Aquí $U_0\le4p n^{-20\theta}$ y $r=0$ no ocurre en los candidatos primos, pues $q>p$ y $0<|h|<p$. Excluyo $r=0$ antes de mayorar por el núcleo de Fejér y el cuadrado de la criba. Para cada $r$ admisible y $D_0$, la condición conjunta $r\equiv hq\bmod p$, $D_0\mid q$ es una progresión de paso $p D_0$. Con el intervalo exacto $Q<q\le2Q$ hay $c/D_0+O(1)$ términos. El modo cero, con el factor $1/T$ incluido, cuesta
$$
 \ll t c U_0/\log n+t U_0n^{4\theta}.
$$
El primer término es $O(\sigma s_0 p/\log n)$.

En el modo $a$ no nulo el paso de la fase es $a rD_0/p$. Para $1\le a\le T$ se usa en cada progresión la cota
$$
 \ll \min\big(2c,1/\|a rD_0/p\|\big).
$$
Se suma primero para $D_0$ fijo. Cada producto $l=a|r|$ tiene $O_\theta(n^\theta)$ representaciones por la cota de divisores de §3.3. Para $1\le l\le TU_0$ los residuos $lD_0\bmod p$ recorren una permutación en cada período de $p$. Por tanto la suma de esos mínimos sobre $a,r$, dividida por $T$, es
$$
 \ll n^\theta (U_0/p+1/T)(p\log(2p)+c)
 \ll n^{2\theta}(U_0+p/T).
$$
Se usó $c\le p$ por $v<2u$. Como $1/T\ll n^{-\omega+2\theta}$, los errores cumplen (20) incluso tras el factor $n^{4\theta}$ de la criba. Los modos negativos dan el mismo coste.

**Segundo caso, $Q^3<n^{1+20\theta}p$.** Vuelvo al peso suave de §3.1. Si $c\le n^{20\theta}$ la fórmula de $S_0(D_0)$ de allí da el error de (20), pues $t n^{4\theta}(Q+J+1)\ll p n^{-8\theta}$. Para $c>n^{20\theta}$ hay que corregir la cuenta cuando la ventana en $m$ es corta. Se suma primero sobre $q$ en la progresión asociada a cada $r$, incluyendo ahora $r=0$, con peso $W(q/Q)$, y después en $r$ con peso $V(-r/(pJ))$. Se obtiene
$$
 S_0(D_0)=\frac{QJ}{D_0}\left(\int W\right)\left(\int V\right)
           +O(c/D_0+pJ+1).
$$
El error multiplicado por $t n^{4\theta}$ cumple la cota indicada, pues $tJ=4s_0\sigma/c$ y $c\le p$.

Para los modos no nulos pongo
$$
 \chi=\max(1,|h|c/J),\qquad Z=J\chi=\max(J,|h|c).
$$
Se cumple $Z/p\ll n^{-40\theta}$. En efecto además de la cota sobre $J/p$ tenemos
$$
 |h|c/p\le2nQ/p^4
 \le 2n^{(4+20\theta-11u)/3}.
$$
Aquí $\theta\le1/5000$ por $\min(3u-1,1-2v)\le1/5$, y $11u-4>1/30$ ya que $1/e>11/30$, por ejemplo sumando la serie de $e$ hasta $1/4!$ y mayorando la cola por $(1/5!)/(1-1/6)$. Este es el uso de $u\ge1/e$ para la extensión.

La identidad (9) sigue valiendo. En lugar de (8), para cierto $\beta(\xi)$ real se tiene
$$
 \widetilde K(\xi,w)=e(\beta(\xi)w)B(\xi,w),\qquad
 |\partial_w^i B(\xi,w)|\ll
 \frac c{\chi^{1+i}}(1+c|\xi|/\chi+|w|/\chi)^{-6}
 \quad(i=0,1).
 \tag{21}
$$
Cuando $\chi=1$ se toma $\beta=0$ en la prueba de (8) con $|h|c/J\le1$. En otro caso, al integrar en $z$ con el cambio $z=cX-y/(aJ)$ se obtiene, con $\gamma=h c/J$,
$$
 \widetilde K(\xi,w)=
 c\int \widehat W(c\xi-\gamma y)\widehat V(y)
             e\left(-wy+\frac{(c\xi-\gamma y)y}{a cJ}\right)\,dy .
$$
Al poner $r=c\xi-\gamma y$, $y=(c\xi-r)/\gamma$, sale $\beta=-c\xi/\gamma$ y queda
$$
 B(\xi,w)=\frac c\chi\int \widehat W(r)\widehat V(y)
            e\left(\frac{wr}{\gamma}+\frac{r y}{a cJ}\right)\,dr .
$$
Derivar en $w$ cuesta $O(|r|/\chi)$ dentro de la integral. Las derivadas en $r$ de la amplitud restante, tras separar $e(wr/\gamma)$, decrecen más que cualquier potencia de $1+|r|+|y|$ porque $|\gamma|>1$ y $acJ\ge1$. Como $|r|+|y|\ge c|\xi|/\chi$, integrar por partes seis veces para $|w|/\chi>1$ prueba (21).

Separo en (9) tres sumas según los índices $j,b$.

* Para $j\ne0$, (10)–(11) y la sumación por partes del §3.3 se aplican con $Z$ en lugar de $J$, pues el argumento de (21) pasa a ser $w/\chi=bp/(D_0aZ)$, y la fase extra solo cambia el término lineal libre de (11). Después de sumar en $j$ el factor de tamaño es
  $$
    (c/\chi)\sum_{j\ne0}(1+c|j|/(D_0\chi))^{-2}\ll D_0 .
  $$
  Por el cálculo anterior a (7), al sumar los módulos sobre $1\le a\le T$ y dividir por $T$, esta parte cuesta $\ll n^\theta(p/\sqrt T+\sqrt{pZ})$.
* Para $j=0$, $b\ne0$, solo quedan $b=D_0 d\ell$ con $\ell\ne0$. En los bloques $X$ de §3.3 con $XZ/p\ge1$, la misma cota de bloque lleva $c/\chi$ en lugar de $c+D_0$ y $\sqrt{X(1+XZ/p)}\ll X\sqrt{Z/p}$. Se usa (11) en intervalos sin $\ell=0$, cortándolos en dos si hace falta. Si $XZ/p<1$, tenemos $A_0 Z/p<2$ y la suma absoluta de los factores de descenso para $\ell\ne0$ es
  $$
   \sum_{\ell\ne0}(1+|\ell|p/(A_0 Z))^{-6}\ll\sqrt{A_0 Z/p}.
  $$
  Por la cota de la suma completa, en este caso se paga por cada $a$ a lo sumo $O((c/\chi)\sqrt{pZ})$. Así la media de módulos de toda esta parte cuesta $\ll n^\theta(c/\chi)\sqrt{pZ}$. Se tiene $(c/\chi)^2Z/p=c^2J/(\chi p)=2\sigma n/(\chi Q p^2)\ll n^{-\omega}$.
* Para $j=b=0$ no se quitan todavía los signos de la criba. La cantidad en (9) vale exactamente
  $$
    \frac1{D_0}\frac p a\,\widetilde K(0,0)\,G(a,h,0).
  $$
  Todo salvo $1/D_0$ es independiente de $D_0$. Al sumar con los pesos de la criba aparece $1/G_*\ll1/\log n$. Como $|G(a,h,0)|\le\sqrt{2a(a,|h|)}$, agrupando por $d=(a,|h|)$,
  $$
   \frac1T\sum_{a=1}^T \frac{|G(a,h,0)|}{a}
      \ll T^{-1/2}\sum_{d\mid |h|}d^{-1/2}
      \ll \sqrt{|h|/T}.
  $$
  Por $\chi\ge |h|c^2/(2\sigma N_0)$ y $\chi\ge1$ se tiene $(c/\chi)\sqrt{|h|/T}\ll\sqrt{\sigma s_0}$. Este es el segundo sumando del término principal de (20). Para $|h|\ge n^{20\theta}$ se usa en cambio $\sum_{d\mid |h|}d^{-1/2}\ll n^\theta$ por la cota de divisores, y entonces $(c/\chi)n^\theta/\sqrt T\ll n^\theta\sqrt{\sigma s_0/|h|}\le n^{-8\theta}$.

En las dos primeras partes el factor $n^\theta$ incluye los divisores y logaritmos como en (7), eligiendo más pequeños los exponentes auxiliares en (11). Incluso al multiplicar por $n^{4\theta}$ de la criba queda $O(p n^{-8\theta})$. Con ello queda probado (20).

**Paso a las máscaras.** Con (20) la prueba de (12) en toda la banda da
$$
 \frac1p\sum_{q\ne p}\sum_{1\le|k|\le 2\sigma n/q^2} L_{ph,qk}
 \ll \sigma L+1_{|h|<n^{20\theta}}\sqrt\sigma+n^{-7\theta}. \tag{22}
$$
En efecto la suma de pesos por $\sqrt{s_0}$ se acota por una geométrica de razón $2^{-1/2}$ tras las primeras escalas, y el error por bloque se absorbe al pasar de $n^{-8\theta}$ a $n^{-7\theta}$. En las parejas donde las dos frecuencias son de módulo $\ge n^{20\theta}$ ya se puede repetir (12)–(14a) con $\sigma\ge\lambda$. Sería incorrecto suprimir el sumando con raíz para todas las filas a partir del recuento anterior.

Para las demás parejas se aprovecha la asimetría. Sumo con $(p,h)$ de frecuencia pequeña y $(q,k)$ sin restricción salvo $1\le|k|\le2 n/q^2$. Las sumas en ese sentido cuestan $O(L)$ por fila, tomando $\sigma=1$. Al invertir el sentido basta $\sigma=n^{-20\theta}$, pues en cada primo $p$ se tiene $n^{20\theta}\le 2n^{-20\theta} n/p^2$. Por (22) el coste por fila inversa es por tanto $O(n^{-7\theta})$. Concretamente, en
$$
 \sum_{(p,h),(q,k)}\frac{L_{ph,qk}}{p q}|c_{p,h}c_{q,k}|,\qquad p\ne q,
$$
sobre esas parejas, se aplica Cauchy a los dos factores $\sqrt{L_{ph,qk}}|c_{p,h}|/p$ y $\sqrt{L_{ph,qk}}|c_{q,k}|/q$. Se obtiene $O(\sqrt{L n^{-7\theta}})$ por la suma $\sum_{p,h}|c_{p,h}|^2/p$. El factor es $O(n^{-3\theta})$ y se absorbe tanto en (14) como en (14a), porque $w_{ph}\ge\lambda\ge n^{-\theta}$. El sentido contrario se cubre por simetría. Con esto se puede repetir la prueba de (19e) sin dividir en bloques de exponentes.

### 6.6. Prueba marcada de dos celdas que mide la pérdida

La separación entre (19c) y (19f) es cuantitativa. Basta una matriz de rango uno y dos celdas por primo. En cada malla uso $a^{(p)}=1$ en los primeros $(p-1)/2$ residuos y $a^{(p)}=-(p-1)/(p+1)$ en los demás. Tiene media cero y módulo entre $1-O(n^{-u})$ y uno. Divido los primos al azar en $A,B$ por monedas independientes y condiciono a $s_A,s_B\ge s/4$. Además tomo signos independientes uniformes $\epsilon_p$ y pongo
$$
 X_A=\sum_{p\in A}\epsilon_p I_p a^{(p)}(z_p),\qquad
 X_B=\sum_{q\in B}\epsilon_q I_q a^{(q)}(z_q),\qquad S=\{X_A X_B>0\}.
$$
Con $\mathbf E$ para la esperanza sobre divisiones y signos se cumple para todas las clases
$$
 (1/12-O(n^{-u}))w\ \le\
 \mathbf E\,\mathbb E 1_S X_A X_B\ \le\ w/2. \tag{23}
$$
La marca $1_S$ depende del resultado de los signos, pero es la misma para todas las filas. El producto procede de una representación real unidimensional con $C_M\le1$, y el doble centrado no la altera. Sin la marca (19f) da $|\mathbb E X_A X_B|\ll n^{-\theta}\log^3(2n)$ en toda elección de las monedas cuando $u\ge1/e$. La esperanza sin marca sobre los signos es exactamente cero.

Para probar (23), fijo $x$ con $D=d\ge2$ y una división con $D_A=m$. La variable $X_A(x)$ de los signos tiene segundo momento $V=\sum_{p\in A}I_p|a^{(p)}(z_p)|^2$ y cuarto momento a lo sumo $3V^2$ al desarrollar por parejas. Por Hölder, $V\le(\mathbf E_\epsilon|X_A|)^{2/3}(\mathbf E_\epsilon X_A^4)^{1/3}$. Su primer momento absoluto está pues entre $\sqrt{V/3}$ y $\sqrt V$, incluso para $V=0$. Por independencia entre los dos lados, la media de $|X_A X_B|$ está entre
$$
 \frac{1-O(n^{-u})}{3}\sqrt{m(d-m)}
       \quad\text{y}\quad \sqrt{m(d-m)}\le d/2 .
$$
Antes de condicionar, $\mathbf E\,m(d-m)=d(d-1)/4$ y $\sqrt{m(d-m)}\ge 2m(d-m)/d$. Se obtiene $(1-O(n^{-u}))(d-1)/6$ como cota inferior. La probabilidad descartada es $O(n^{-u})$ porque la varianza de $s_A$ vale $\sum_p p^{-2}/4$ y $s$ está separado de cero. Recortar y condicionar cuesta a lo sumo $O(d\,n^{-u})$, usando la cota superior para cada división. Finalmente $d/2\le d-1$, la simetría de los signos da la mitad del primer momento absoluto en la parte positiva y para $d=0,1$ el producto siempre se anula. Promediar en $x$ demuestra (23).

Así se puede medir $w$ a factores acotados mediante una marca común y máscaras que ni siquiera usan la media de las filas. Este ensayo impide generalizar la cota sin marca de (19f) a una marca arbitraria con un error $o(1)$ uniforme. Por ejemplo, con todas las clases centradas en uno, fuera de ese punto $D\le2$, y por (4) el único punto de grado mayor consume $O(|P|^2/n)=o(1)$ de la masa factorial, de modo que $w=s^2/2+o(1)$. La media de (23) queda entonces separada de cero. Pero en los perfiles que se intenta excluir, $w=o(1)$, la contribución media del mismo ensayo se anula.

## 7. Qué pruebas se rompen al retirar restricciones

### 7.1. El núcleo con energías individuales pequeñas

Ni siquiera exigir que la mayor energía de un solo denominador tienda a cero basta para la compresión de $TT^*$ del §2.2. Tómense $m=\lfloor n^{u/2}\rfloor$ primos en $(n^u,C n^u]$ con $C>1$ fijo suficientemente grande. Existen para $n$ grande, pues además de la cota superior para $\pi$ del §2.1, $\pi(X)\gg X/\log X$ se obtiene de $\binom{2l}l\ge4^l/(2l+1)$ y del aporte máximo $\log(2l)$ por primo al logaritmo, usando los suelos. Sea $A$ ese conjunto y $\sigma=s_A\asymp n^{-u/2}$. Pongo $E=\{D_A>0\}$, $Y=(D_A-\sigma)/\sqrt\sigma$. Entonces $|E|/n\le\sigma+m/n\to0$, $\mathbb E1_{I\setminus E}|Y|^2\le\sigma$ y $\mathbb E|Y|^2=1+o(1)$ por el cálculo de $T^*T$. La suma de los cuadrados de los coeficientes es $\sum_{p\in A}(p-1)/(p^2\sigma)=1+o(1)$ y el mayor aporte por primo es $O(1/m)$. Se mantienen las fases de clase pero se renormaliza un conjunto de masa recíproca decreciente. No son las amplitudes de $F$.

En sentido contrario, los apoyos de período pequeño no explican el umbral de las clases. Si $E$ está dado en $I$ por $j$ residuos de un módulo $d$ coprimo con los primos de $P$, el redondeo por pareja da
$$
 \mathbb E1_E D(D-1)
   =\frac jd\left(s^2-\sum_{p\in P}p^{-2}\right)
       +O(j |P|^2/n).
$$
Por tanto si $j/d=o(1)$ y $jR=o(1)$ la energía en $E$ tiende a cero, usando $|E|/n\le j/d+j/n$. Esto incluye una sola clase de módulo creciente coprimo. Para una sola clase de un primo de $P$, las parejas que usan ese primo cuestan $O(s/p+|P|/n)$ y para las demás se aplica la fórmula anterior sin él. También en ese caso se obtiene $o(1)$.

### 7.2. Umbral del paso de operador con todas las filas presentes

A continuación se usan de verdad las fases de (13) y la **misma energía de coeficientes por fila** en la variable $t_p$. Se trata del paso auxiliar de (14)–(15) con máscaras sin cota de amplitud, no del grado original. Para todos los primos de la banda elijo $a_p=1$ y, para $b_n\ge1$ con $b_n n^{1-3u}=o(1)$, pongo
$$
 L_p=\left\lfloor b_n n/p^2\right\rfloor,\quad
 Z_p(x)=L_p^{-1/2}\sum_{h=1}^{L_p}e(h z_p(x)),\quad
 Y=\sum_{p\in P} I_p Z_p .
$$
Cada fila tiene media cero, suma de cuadrados de coeficientes uno y $L_p=o(p)$. En la expansión completa de (13) los módulos son exactamente $1/(p\sqrt{L_p})$ y las fases son las del mismo centro. No hay frecuencias comunes entre dos primos, porque se han usado fracciones reducidas de denominador $p^2$. El total de los cuadrados de los coeficientes es $s$. En cambio
$$
 \frac{|Y(1)|^2}{n}
 =\frac1n\left(\sum_{p\in P}\sqrt{L_p}\right)^2
 =(1+o(1))b_n s^2,\qquad
 \mathbb E1_{x\ne1}|Y|^2\le (2+o(1))s .
 \tag{24}
$
La primera igualdad asintótica usa el redondeo relativo uniforme $O(n^{2v-1}/b_n)$. Para la segunda, fuera de uno a lo sumo dos primos de la banda dividen $x-1$ por $3u>1$. Se usa Cauchy puntual y (15), cuya prueba sigue valiendo porque $L_p=o(p)$. En el propio centro la diagonal cuesta $\sum_p L_p/n\le b_n\sum_p p^{-2}=o(1)$, al ser $b_n=o(n^{3u-1})$ y $3u-1<u$. El centro ocupa una fracción $o(1)$ de cada fila, incluso de cada subfila no vacía de período $p^2$.

Para el control de los **términos cruzados de (14)**, la energía en el punto uno por sí sola no excluiría cancelaciones en los demás sitios. Doy un ejemplo a la escala exacta $b_n=1$ que elimina ese riesgo y que funciona para cualquier peso del §4.2, incluso en cualquier subbanda fija de anchura positiva. En cada fila considero
$$
 Z'_p(x)=\frac{K_{L_p+1}(z_p(x))-1}{\sqrt{2L_p}} .
$$
Tiene media cero, energía de coeficientes $\le1$ y se permiten ambos signos de $h$. Es real, acotado por abajo por $-1/\sqrt{2L_p}$ en toda la malla y $Z'_p(1)=\sqrt{L_p/2}$. Sea $a=\max_p 1/\sqrt{2L_p}=o(1)$. Las contribuciones negativas de los productos cruzados fuera de uno cuestan en total a lo sumo
$$
 2a\,\mathcal M\left(1_{x\ne1}D\sum_p I_p|Z'_p|\right)=o(1)
$$
por $D\le2$ allí, pues $n^{3u}>2n+1$ eventualmente en todo el soporte del peso, y $\sum_p\mathcal M I_p|Z'_p|\ll1$ por la cuenta de períodos de (15) y Cauchy. La suma cruzada es por tanto al menos $s^2/2-o(1)$ con $b_n=1$, ya que la diagonal en uno vuelve a ser despreciable.

Incluso se pueden hacer **exactamente iguales los módulos de los coeficientes de cada fila**. En cada primo tomo de modo independiente un resto $j_p$ con probabilidad $K_{L_p+1}(j_p/p)/p$ y uso
$$
 Z''_p(x)=(2L_p)^{-1/2}
 \sum_{1\le |h|\le L_p}e(h(z_p(x)-j_p/p)).
$$
La media sobre $j_p$ es exactamente $Z'_p$, por ortogonalidad y $2L_p<p$. En (13) las fases resultan las de una sola clase levantada $1+p j_p$ módulo $p^2$, pues $a j_p$ es entero para cada índice $a$ de esa fórmula. Por independencia la esperanza de la suma cruzada de los $Z''_p$ es la de los $Z'_p$. Alguna elección da por tanto al menos $s^2/2-o(1)$ de suma cruzada con coste cuadrático uno por fila. En particular no hay una cota $o(1)$ para el factor de (14) al admitir $H_p=\lfloor n/p^2\rfloor$. La misma prueba con $L_p=\lfloor b n/p^2\rfloor$ para $0<b<1$ fijo da $b s^2/2-o(1)$.

En la primera versión, si $b_n\to\infty$ se concentra en el punto uno una fracción tendente a uno de la energía **real** de $Y$. Para $b_n=1$ ese punto da ya $s^2+o(1)$ de masa normalizada por $n$. El grado original con esas clases tiene en cambio $\mathbb E1_{\{1\}}F^2\le |P|^2/n=o(1)$ y fuera del centro $D\le2$. Estas máscaras no verifican la cota puntual del §1.2. No se afirma que el exponente de (2) o (3) sea óptimo para marcas acotadas.

### 7.3. Amplitudes originales y fases arbitrarias

Para $T$ del §2.2 recuerdo el contraste de [B-188, §4](../restriccion/informe.md), ahora como prueba de esfuerzo en cualquier banda del §1. Sea $E$ el conjunto de los cuadrados hasta $n$, $Y_0=\lfloor\sqrt n\rfloor$, $Q=n^v$, $m=|P|$. En clases reales cada congruencia $y^2\equiv a_p\bmod p$ tiene a lo sumo dos raíces. Dos primos fijan a lo sumo cuatro residuos de $y\bmod pq$, y $pq>Y_0$. Por ello $\sum_{x\in E}|F(x)|^2\ll Y_0+m^2$. Con el centro uno hay una contribución $(m-s)^2$ en uno.

Con las mismas amplitudes $1/p$, sea $\chi_p$ el símbolo cuadrático, nulo en cero. El polinomio $\sum_p p^{-1/2}\chi_p(x)$ admite esa expansión. En efecto $1+\chi_p(x)$ cuenta las raíces cuadradas y en cada frecuencia no nula su coeficiente es $p^{-1}\sum_{r\bmod p}e(-a r^2/p)$, de módulo $p^{-1/2}$ por el cambio biyectivo $(r,t)\mapsto(r-t,r+t)$ en el cuadrado de módulo. El término constante de $\chi_p$ es cero. En los cuadrados $x=y^2$ el polinomio vale $\sum_p p^{-1/2}+O(n^{-u/2})$, ya que a lo sumo un primo de $P$ divide $y$. Por los dos órdenes de Chebyshev del §7.1, $m\asymp Q/\log n$ y $\sum_p p^{-1/2}\asymp\sqrt Q/\log n$, sumando bloques diádicos para la cota superior. La energía sobre los cuadrados en esta relajación es $\asymp Y_0 Q/\log^2 n$, mayor en un factor de orden $\sqrt n/Q$ que el máximo de clases. Ambas energías divididas por $n$ tienden a cero. Esto distingue las fases, sin resolver el umbral en la relajación.

### 7.4. Un arco y muchos arcos

Para comparar (2)–(3) con una prueba de una sola frecuencia o un arco por fila, tomo medidas abstractas en cada malla, de referencia uniforme y masa marcada cercana a $1/2$. Para el ejemplo elijo $H_p=\lfloor n^{1-\theta}/p^2\rfloor$. Sea $J$ la mayor potencia de dos $\le H_p/2$ y $d=\lfloor p/J\rfloor$. Hay signos $\sigma_j$, $0\le j<J$, con
$$
 \max_{|z|=1}\left|\sum_{j=0}^{J-1}\sigma_j z^j\right|\le\sqrt{2J}.
$$
En efecto desde los dos polinomios $U=V=1$, al duplicar la longitud $l$ de las listas de coeficientes se usan $U+z^l V,U-z^l V$. Se conservan los signos y se duplica la suma de módulos al cuadrado en el círculo. Es la construcción de Rudin y Shapiro.

Se marcan los bloques de $d$ residuos consecutivos con signo positivo y se deja el resto sin marcar. Por la cota anterior en $z=1$ la masa marcada es $1/2+O(J^{-1/2}+J/p)$. Cada coeficiente no constante de la medida marcada tiene módulo $O(J^{-1/2}+J/p)$, aplicando la misma cota en $z=e(-hd/p)$ al término firmado y pagando el resto de menos de $J$ residuos para el término sin signo. Para un arco tras multiplicar por cualquier unidad módulo $p$ la suma de módulos de coeficientes de su indicador es $O(\log(2p))$ por la suma geométrica, sin cambio al permutar las frecuencias. Se obtiene discrepancia $o(1)$ en todos esos arcos a la vez. Aun así la partición de los $J$ bloques y el resto, de a lo sumo $H_p$ celdas, presenta en la suma de valores absolutos de (3) por fila sin el peso $1/p$ un error $1/2+o(1)$ frente a la proporción $1/2$. Las dos potencias $J^{-1/2}$ y $J/p$ tienden a cero uniformemente incluso tras el factor logarítmico. Estas medidas muestran la diferencia lógica entre los controles de los índices. No se realizan aquí como una marca común de posiciones para clases primas.

### 7.5. El ensayo sobre cuerpo finito

En el [modelo de la ronda 8](../../../concentracion/ronda8/campoTernas.md) con $q$ primo impar, $n=q^{19}$ y módulo formal $q^7$, tómense $l=\lfloor s_0 q\rfloor$ parámetros $t$ distintos y no nulos con todas sus etiquetas, con $0<s_0<1$. Recuerdo el recuento para precisar el alcance de (5). En $\mathbb F_q^6$ se toman $U,V,W$ con $U_6=0$, otros dos escalares $Y,Z$ y una matriz alternante invertible $J$. La etiqueta $(t,z)$ exige $z=U+tV+t^2W$ e $Y+tZ=z^\mathsf t JW$. En una fila son libres $V_1,\ldots,V_5,W,Z$, en total doce coordenadas. Dos parámetros distintos fijan $U,V$ en función de $W$, con coeficiente $tr$ de $W$ en $U$ para los parámetros $t,r$. Por eso $W_6$ queda fijada y las segundas ecuaciones fijan $Y,Z$. Quedan $q^5$ posiciones. Tres parámetros distintos determinan $U,V,W$ por interpolación y $Y,Z$ por dos ecuaciones. Dos etiquetas del mismo parámetro son disjuntas.

Por alternancia la última condición es $(Y-U^\mathsf t JW)+t(Z-V^\mathsf t JW)=0$. En la fracción $1/q^2$ donde se anulan ambos coeficientes el grado es $l$, y fuera es a lo sumo uno. La masa es $l/q$, la pérdida es $O(1/q)$ en media y en esa fracción se concentra $(l/q)^2+o(1)$ de energía centrada. Pueden restaurarse las parejas del mismo parámetro a razón de $q^5$ encuentros por pareja en huecos exclusivos, en $l\binom{q^6}{2}q^5=O(n/q)$ posiciones. Hay al menos $(1-s_0)n$ huecos. A cada fila se le quitan $(q^6-1)q^5$ incidencias simples de las $q^{12}-q^{11}$ disponibles, pues en la fila $Z$ libre da una fracción $1/q$ en el conjunto múltiple. Así se conservan tamaños y unicidad de ternas, y el cambio en la energía fuera de la fracción indicada es $o(1)$. Este modelo sí llega a la saturación de (5). No tiene la progresión de paso $pq$ ni la malla exacta de (13) de dos primos distintos, que entran en (12)–(14).

## 8. Relevo y comprobaciones

### 8.1. Alcance y siguiente ensayo

El umbral original **sigue abierto**. Las nuevas restricciones de (1)–(3), (19a)–(19c) son necesarias para cualquier asignación con $w=o(1)$ en su dominio. Admiten conjuntos elegidos a partir de las clases y particiones por fila con $H_p p^2/n=o(1)$ uniformemente, sin imponer que $w$ sea pequeño frente a una potencia de $1/H_p$. La extensión al alcance global de (14) y (14a) y la barrera sin marca (19f) usan $u\ge1/e$. La prueba de los §§1–6.3 y la versión local (19e) se sostienen sin §6.5. Por separado el ejemplo de §7.2 impide pasar a la escala $H_p\asymp n/p^2$ en las cotas de los términos cruzados con coste solo cuadrático, aun conservando el mismo centro por fila en todas sus frecuencias. Se ha distinguido allí la cota puntual que se pierde. No queda excluida la brecha para fases de clases reales, no se ha construido una sucesión de tales clases con pérdida sublineal y no cambia ninguna de las dos cotas generales del proyecto.

**Primer ensayo siguiente.** Una prueba discriminante sería acotar por abajo, para alguna banda fija, la norma uno del producto de dos sumas centradas en (19c) con una marca adaptada. Hay que ganar sobre el tamaño aleatorio de (23) cuando $w$ es pequeño. Concretamente, tomar dos subbandas de masa fija, dividir cada fila en $\lfloor n^{1-\theta}/p^2\rfloor$ celdas iguales salvo redondeo y ensayar una marca $1_{\{D_C\ge T\}}$ con una tercera banda disjunta $C$ de masa separada de cero, permitiendo $T=T_n$ creciente. Para esta marca formar la matriz de cruces de celdas y centrar a ambos lados con $\alpha,\beta$. Una primera prueba escalar es elegir signos en las columnas y los de las filas por la respuesta al vector de signos. Si se fuerza una suma absoluta de filas $\gg1$ para algún $T$ y algún vector de signos en toda elección, (19c) y §2.1 mejoran $1/e$. El centrado aquí es el dual de $M\mapsto M^0$. Explícitamente, si $R_{ij}=\mathbb E 1_{\{D_C\ge T\}}I_i I_j$, se prueba contra
$$
 R_{ij}-\beta_j\sum_l R_{il}-\alpha_i\sum_k R_{kj}
                             +\alpha_i\beta_j\sum_{k,l}R_{kl}.
$$
Con la marca constante, (19f) garantiza que la prueba falla para todo vector. Marcar solo por $D\ge2$ tampoco cambiaría ningún cruce. Hay otra precaución cuantitativa. En $E=\{D\ge2\}$ el cálculo de las constantes de §5.1 da $\mathbb E1_E|D_A/s_A-D_C/s_C|^2\ll w+\rho$ y lo mismo para $B$. Así, para $T\ge1$,
$$
 \mathbb E1_{\{D_C<T\}}D_A D_B
 \ll w+\rho+\mathbb E1_{E\cap\{D_C<T\}}D_C^2\ll Tw+\rho ,
$$
usando $\mathbb E1_E D_C\le2w$. En particular un umbral con $Tw=o(1)$ deja la prueba asintóticamente igual que sin marca. El primer ensayo útil tiene por tanto que llegar a umbrales de orden $1/w$ o mayores, por ejemplo a los cuantiles altos de $D_C$ bajo la ley de los cruces. Falta demostrar algún sesgo que sobreviva a ese control y a la elección libre de las tres familias. Si la marca por grado no lo consigue, la versión con $S=\{X_A X_B>0\}$ y signos optimizados en vez de independientes sigue siendo una condición necesaria por (19c).

### 8.2. Procedencia y cobertura

Autoría de Codex en la rama local `r20/energia_espectral`, reserva `b19d0a0dd80163a56807635079ebb6e523d132d1376dda8b908e783c8330f18a` de B-227. Base y copia en el encabezado. La única diferencia de la copia respecto de la base al recibirla fue la reserva en el catálogo. En la referencia local `main` comprobada en `fd5ed75f88fdf9a498a61796e626851b66aa0263`, versiones 65/9/103, entraron entre otros los cambios de estado sobre listas globales, cuotas de parejas e incidencias altas. La comprobación posterior en `7e053a7197a222c20694511fd1208bdc589e60e1`, versiones 65/9/104, incluye la incorporación y el relevo de B-229 sobre huecos y parejas. En ambas referencias la ficha de B-227 y los ficheros de entrada siguientes coinciden con la copia. Sin acceso remoto ni inferencia sobre trabajo externo.

Se leyeron los ocho textos de la ficha, incluida la prueba de cada antecedente utilizado. Los primeros ocho SHA-256 de la lista son los de esa ficha. Después figuran el control de B-211 y dos notas complementarias de alcance y revisión. Las dos últimas referencias corresponden a comparaciones parciales con B-101 y B-157. Las consultas de navegación a otros intentos, el mapa y el diario fueron selectivas. Los cálculos de parejas, retirada de la parte simple, coeficientes sin marca y contraste en cuadrados se han reconstruido con los créditos de los §§2, 5 y 7. El recuento en cuerpo finito procede de la ronda 8. La inversión de Poisson, la criba cuadrática de Selberg, la sumación de Schur y las listas de Rudin y Shapiro se usan con las pruebas elementales incluidas. No se toma un resultado asintótico adicional por analogía con otro modelo.

```text
286ed9a869cd813f829bc31fe0eb90d87f3be911b0a53dd4d822fa36074b8832 research/packets/restriccion/alcance.md
8ec3cf194091f19999d0a114beca1b9b9365f3115cb3d2e475353d75ac8c197d research/packets/restriccion/informe.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21 research/packets/estructura_filas/informe.md
f257fe51dc0af9a703b07baf494dadfb9a9f64c5e0998f709c16f42d2b8a2fb9 research/packets/ecos_traslados/alcance.md
95428c349f998ff13d1f2e394fcaa23d93d84d6642956f36428a6ff0746ae80b research/packets/ecos_traslados/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504 concentracion/ronda8/campoTernas.md
c81dc1a77b996c655462831db4fc883a9024deb9c228feea1679582cd8d792ee RowMass.lean
1bcd7d04a2e4d292d77e107b96957eaa6f9a8740fd728f4f282f12ae442ecbd0 CrossCut.lean
1464685e334be69ed2d314d1f1b7d997f2a1953c8a0b5af1993bde523510e5b5 research/packets/ecos_traslados/verificar.py
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21 research/packets/estructura_filas/alcance.md
1147f9b1caf15744f61cc09b8de87e4d6d9ebf35fd01c285fe2e36352506aabb research/reviews/ecos_traslados/nota.md
4f876f0d1ce136a9ef495614646a279fa4772399e287202973b8d8b7b78f6814 research/packets/operadores/informe.md
700b887eebbe497b6aa5711ff44c96d4c62774f61aa9f11472fb714992796107 research/packets/marca_tercera/informe.md
```

### 8.3. Controles de autor

Python 3.12.14, biblioteca estándar, sin archivos de datos ni aleatoriedad en el verificador. SHA-256 de `verificar.py` de esta entrega `70e8df110926784f3d1123392dbcc2877cc2814d28a00258f8f1548c93dfb743`. Comandos desde la raíz de la copia.

```sh
for opt in "" "-O"
do
    for name in energia_espectral ecos_traslados
    do
        python3 -B $opt research/packets/$name/verificar.py
        echo codigo=$?
        python3 -B $opt research/packets/$name/verificar.py --self-test
        echo codigo=$?
    done
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/energia_espectral/verificar.py
git diff --check
git diff --no-index --check /dev/null research/packets/energia_espectral/verificar.py
git diff --no-index --check /dev/null research/packets/energia_espectral/informe.md
python3 -B tools/check_public.py
```

Resultados iguales con y sin optimización en los dos programas, primero el de la entrega y luego el antecedente indicado en la ficha.

```text
CONTROL_OK aritmética (60, 1650, 834, 360) criba 20 frecuencias (320, 114, 186) perfiles (144, 432, 166, 129, 56) marcas 60
codigo=0
VIOLATION: normalización de (9) 2 1 -2 traza 4
codigo=10
CONTROL_OK perfiles (142, 12185, 8983, 1132) afines (186, 52) cajas (16, 35300) ciclos 29403 margen ('15187/20000', 1649, '7448/1649') enteros 2208 modelos [(3, 18, 216, 0), (5, 75, 4500, 3125)] puntas 19 covarianzas (58, 8) emparejamientos 23
codigo=0
VIOLATION: diagonal cíclica 17 [(3, 0), (5, 0)] 5 5 4
codigo=10
```

El control propio compara exactamente enteros y fracciones.

* Para (9) se prueba su normalización en la versión finita, con $m=D_0 a$ y $c_t=1+t^2$ sobre $0\le t<m$. Se contrasta
  $$
    m\sum_r c_r e((D_0h r^2-p r)/m)
     =\sum_{r,j,t} c_t e((D_0h r^2-p r+j(r-t))/m)
  $$
  sumando sobre residuos completos. La diferencia se recoge como lista de coeficientes enteros $b_r$ por exponente. La suma de los cuadrados de módulo sobre los caracteres primitivos del ciclo es $\sum_{d\mid m}d\mu(m/d)\sum_{j\bmod d}(\sum_{r\equiv j\bmod d} b_r)^2$ por ortogonalidad en cada divisor e inversión de Möbius. En particular, cuando la traza es cero la diferencia se anula para el carácter $r\mapsto e(r/m)$. El control de fallo suprime el segundo factor $1/D_0$ de (9), multiplicando por $D_0$ la expansión de la derecha. Se detecta en $D_0=2,a=1,h=-2$ con traza cuatro.
* Además se comprueban 1650 traslaciones de (10), con ambas paridades de módulo y signos de $h$, 834 divisibilidades no nulas de (11), el modo $j=b=0$ de §6.5 en los 60 casos de completado y 360 cambios de fase de (21). La forma de Selberg se reconstruye para los cortes del 1 al 20. Se agotan 320 mallas de diferencias en cinco primos, con 114 coincidencias cercanas para el umbral de prueba y 186 comprobaciones del promedio exacto de las fases levantadas de §7.2.
* Para $5,7,11$ y $n=34,35,36,76,78,123$ se usan representantes uno o el propio primo, atravesando enteros vecinos a productos de dos primos. Se comprueba (5) antes de redondear para tres recortes, el cambio cíclico en los dos signos, la maximización y la dualidad de (19b) con tres celdas y tres desplazamientos, el promedio de signos en 166 posiciones múltiples, 129 grupos con permutaciones de §6.2 y el doble centrado de §6.3 con pesos no uniformes y 56 parejas de celdas ocupadas en total. Los 60 casos de marcas agotan para grados dos a cinco los valores de las máscaras de (23), las divisiones y los signos antes de condicionar. Se usa $|a^{(p)}|\ge2/3$ para los primos de la prueba, dando $(d-1)/27$ como cota inferior. El primer ensayo de este último bucle intercambió los papeles de signo y valor y falló ya con grado dos. Se corrigió ese intercambio y se repitió el lote completo.

El control estricto del verificador dio `PASS (0 error(s), 0 warning(s))`. `git diff --check` terminó con código cero. Las dos comparaciones individuales con `/dev/null` dieron código uno por diferencias de contenido, sin diagnósticos de espacios. El control público de la copia obtuvo `2128 archivos, 398 módulos, 216 lemas y objetivos, 85 investigaciones y 5 reservas. Control local OK.`

Los ensayos finitos cubren identidades y falsaciones concretas. No certifican la criba asintótica, la uniformidad de las constantes, la transferencia al #688 ni un valor de $\limsup$. Esta entrega es una prueba escrita de autor y comprobaciones locales. Pendientes la revisión independiente de la versión exacta y la decisión de integración. No se modificó ni ejecutó Lean, no hay verificación global ni cambio de estado.
