# B-377 · Cuánta información sobre los máximos se conserva al agrupar los primos

Codex, producción independiente *entropia_maximo*, lote 296, 28 de diciembre de 2026 UTC. Base de reserva 7544d8ae1dba75a019936b1a55fa75cf6eecad40, copia 37ccb9431ec780075d6c22312473ca510f6db765 en r20/entropia_maximo, versiones 171/16/362. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado.** No he obtenido el margen incondicional en $1/e$. La principal mejora de este trabajo, en §8, recupera una clase casi entera por primo en media recíproca con **solo $8M$ controles de dos frecuencias**. Todos los coeficientes pueden fijarse antes de saber el soporte y las probabilidades. El error en el mínimo de densidad de la unión es $O(M^{-0.1679}\sqrt{\log M})$ en la variante (31)–(33). Con un solo nodo común por prueba doy en §9 una variante de $O(M^{1.0821}\log^2 M)$ controles.

Los §§3–7 dan, para otra familia de ensayos, una reconstrucción y una obstrucción con los mismos núcleos y **todas las frecuencias reales**.

- Si se conservan todas las partes de $r$ primos, con $r\le M^{0.336-\epsilon}$, la prueba de Fourier de (5) ya obliga a $u_p=1-o(1)$ para cada primo, aun sin postular una progresión en ninguno. El mínimo de la densidad de soporte de las probabilidades admisibles difiere en $o(1)$ del mínimo para las clases auténticas. Bastan las frecuencias discretas de §4.
- Si se conservan todos los intervalos de al menos $M^{0.45905+\epsilon}$ primos en su orden natural y todos los de al menos $M^{0.336+\epsilon}$ en un orden mezclado del §6, hay una **misma** probabilidad que se puede poner en cada etiqueta y que pasa todas las pruebas. Se soporta en un conjunto de densidad decreciente donde $\max_p u_p=o(1)$. Por tanto falla incluso la inferencia de una sola clase de densidad fija a partir de esas pruebas.

Los dos exponentes próximos a $0.336$ corresponden a reglas distintas para seleccionar los primos. No afirmo una transición exacta. La separación impide demostrar una cota inferior $\log M-O(1)$ de entropía de la distribución de sitios a partir de la sola mayoración agregada, incluso con las subdivisiones indicadas. Tampoco da un contraejemplo a la desigualdad de entropía de la ficha.

## 1. La cola que hay que controlar

Fijo
\[
 a=291/500,\qquad b=5821/10000,\qquad
 I=\{1,\ldots,M\},\qquad \mathcal P=\{p\text{ primo}:M^a<p\le M^b\}.
\]
En cada primo se elige una clase completa $X_p=I\cap(z_p+p\mathbb Z)$. Denoto $K_p=\lfloor M/p\rfloor$, $D_z=\sum_p1_{X_p}$, $s=\sum_p1/p$. Para $U\subset I$ no vacío, $\delta=|U|/M$, escribo
\[
 u_p=\max_{z_p}|U\cap X_p|/|X_p|,\qquad
 A(U)=\sum_p u_p/p,\qquad E(U)=\sum_p (u_p/p)\log^+(u_p/\delta).
\]
Los logaritmos son naturales. Se tiene
\[
 0\le A(U)\log(1/\delta)-E(U)\le s/e,\qquad
 \left|A(U)-\max_z M^{-1}\sum_{x\in U}D_z(x)\right|
 \le |\mathcal P|/M.                                                    \tag{1}
\]
En efecto, al multiplicar la primera diferencia por primo por $p$ queda $u_p\log(1/\max(u_p,\delta))\le1/e$. En la segunda se elige cada clase por separado y su longitud difiere de $M/p$ en menos de uno.

Como $s=O(1)$, la cota $E(U)=O(1)$ uniforme equivale a
\[
 \sup_{M,z,\,T\ge2}\ \frac{\log T}M
                     \sum_{x:D_z(x)\ge T}D_z(x)<\infty .                \tag{2}
\]
Para deducir (2) se toma la propia cola como $U$, omitiendo la vacía. Tiene densidad $\le (s+|\mathcal P|/M)/T$ y $T\le M$ cuando contribuye. En sentido contrario se corta a $T=\delta^{-1/2}$ y la parte baja aporta $\le\sqrt\delta$ antes de multiplicar por el logaritmo. El error de (1) por $\log M$ es $o(1)$. Para $\delta\ge1/4$ basta $A\le s$. Del mismo modo la cota más débil $E=o(\log(1/\delta))$ cuando $\delta\to0$ equivale a que la cola de (2), **sin** el factor $\log T$, tienda uniformemente a cero al crecer $T$.

Si se sortea una incidencia $(p,x)$ uniformemente, dado $x$ el primo se distribuye uniformemente entre sus $D_z(x)$ aciertos. Su entropía condicional es $\sum_x D_z(x)\log D_z(x)/\sum_x D_z(x)$, tomando $0\log 0=0$ y suponiendo que hay incidencias. Acotarla bastaría para (2). El segundo momento sin recorte puede ser enorme incluso con entropía condicional acotada. Si todas las clases pasan por el sitio 1, este es el único de grado mayor que uno, pues $pq>M$ para primos distintos de la franja. Su contribución al segundo momento dividido por $M$ es $|\mathcal P|^2/M\to\infty$ y al numerador de la entropía dividido por $M$ es $o(1)$.

## 2. Cómo daría un margen y qué se prueba aquí

Pongo $f(M)=\min_z|\bigcup_p X_p|/M$ y $F_{a,b}=\liminf f(M)$. Uso las estimaciones elementales
\[
 \pi(X)\asymp X/\log X,\qquad
 \sum_{M^u<p\le M^v}1/p=\log(v/u)+O_u(1/\log M)
 \quad(0<u<v\le1).                                                     \tag{3}
\]
La cota superior para $\sum_{p\le X}\log p$ se obtiene sumando en escalas de razón dos la divisibilidad del binomial central por los primos del semintervalo superior. Es $O(X)$ y separar en $\sqrt X$ da la cota superior para $\pi$. Para la inferior se usa $\binom{2m}m\ge4^m/(2m+1)$ y se observa por los pisos de Legendre que cada primo aporta a lo sumo $\log(2m)$ al logaritmo. Tomar $m=\lfloor X/2\rfloor$ basta. En el logaritmo de $\lfloor X\rfloor!$ quitar los pisos de las primeras potencias cuesta $O(X)$ y las potencias superiores cuestan $O(X\sum_{j\ge2}\log j/(j(j-1)))$. Comparando con la integral de $\log t$ se obtiene $\sum_{p\le X}(\log p)/p=\log X+O(1)$. La suma por partes con $1/\log X$ da (3).

Si $f(M)\to0$ por una subsucesión, en las uniones correspondientes se tiene $u_p=1$ para todos los primos y $E/\log(1/\delta)=s\to\log(b/a)>0$. Por ello bastaría la cota débil del §1 para dar $F_{a,b}>0$.

Reconstruyo la primera transferencia de [B-356](../umbral_general_lean/informe.md), §§1–2. Sea $0<d<F_{a,b}$ y $v=a/(1+a)$. Se cumple $v>1/e$, pues la suma de $1/k!$ de $k=0$ a 7 ya supera $791/291$. En el problema original a corte fijo $0<c\le1/e$ se recorren los primos $n^c<q\le n$ en orden decreciente. Para $n^{1/e}<q\le n^v$ se enumeran los sitios de su clase como $r+q(i-1)$ con $1\le r\le q$ y $1\le i\le M_q=\lfloor n/q\rfloor+1$. Solo puede sobrar el último índice. Como $q\le M_q^a$, todos los primos en $(M_q^a,M_q^b]$ son anteriores y cada uno marca una clase de índices por invertibilidad de $q$. Por tanto se repiten al menos $d M_q-1$ sitios en esa fila para todo $n$ grande, uniformemente en la elección. La suma de repeticiones por filas cuenta exactamente todos los aciertos salvo el primero en cada sitio. De (3) y la capacidad total $(-\log c+o(1))n$ se sigue por monotonía en el corte
\[
                 \limsup_n\varepsilon_n
             \le \exp(-1-d\log(ev))<1/e .                              \tag{4}
\]
En efecto, para cada corte fijo estrictamente entre esa cota y $1/e$ queda una proporción positiva de huecos. Falta la premisa de (4).

Mi primer ensayo fue usar para la distribución de sitios el producto de dos medias sobre índices, sustituir cada fase libre por su módulo y conservar las desigualdades después de agrupar. El criterio de parada era obtener el margen, eliminar la hipótesis de clases individuales o separar con una construcción el primer paso inválido. El centro único prueba la dificultad de (2) por segundo momento. El §7 da la falsación para las propias mayorantes de Fourier.

## 3. Prueba sobre probabilidades positivas

Escribo $e(t)=\exp(2\pi i t)$, $\widehat\mu(t)=\sum_x\mu(x)e(xt)$ para masas de probabilidad y
\[
 B_m(t)=m^{-1}\sum_{j=0}^{m-1}e(jt),\qquad
 \Phi_p(t)=|B_{R_p}(pt) B_{L_p}(pt)|.
\]
Las dos longitudes fijadas en §3.1 tienen suma $(1-o(1))M/p$, sin pasar de $K_p$. La prueba pide probabilidades $\mu_p$ en un **mismo** $U\subset I$ con
\[
 \left|\sum_{p\in S}\widehat\mu_p(t)\right|\ \le\
               \sum_{p\in S}\Phi_p(t).                                \tag{5}
\]
Se especificará qué familias de $S$ se ensayan. Las probabilidades se eligen antes de $S$ y $t$. Toda unión auténtica las admite para cualesquiera $S,t$. En la fila de $p$ se toma el primer sitio más $p$ veces la suma de dos índices independientes uniformes desde cero de longitudes $R_p,L_p$. El traslado solo da una fase. Los pesos de las etiquetas en (5) son iguales, sin reemplazar por ello los pesos recíprocos de (1).

### 3.1. Elección de las longitudes

Sea $\ell=\log M$, $Y=M(1-1/\ell)$, $\alpha=\sqrt2/(1+\sqrt2)$, $R_0=\lfloor\alpha Y\rfloor$, $L_0=\lfloor(1-\alpha)Y\rfloor$. Pareo los primos contiguos en orden creciente desde el primero y dejo libre el último si sobra. Elijo $H=M^{o(1)}$ de forma que
\[
 \begin{split}
 \Delta_p=pR_p-R_0,\quad \Lambda_p=pL_p-L_0,\quad
 &p\le |\Delta_p|,|\Lambda_p|\le Hp,\\
 \left|\sum_{p\in J}\Delta_p\right|,\quad
 \left|\sum_{p\in J}\Lambda_p\right|&\le 2H M^b
                  \quad(J\text{ intervalo de primos}),\\
 \gcd(pR_p L_p,q R_q L_q)&=1
                  \quad(p,q\text{ de una pareja}).
 \end{split}                                                           \tag{6}
\]
Para cada longitud por separado se elige en orden el signo contrario a la suma acumulada, el positivo en caso de empate. En el segundo primo de una pareja se pide que las longitudes sean coprimas con el producto de las dos primeras. Sirve tomar la longitud admisible más próxima al objetivo con el signo y la separación indicados. En efecto, en un intervalo de $h$ enteros la cuenta de coprimos con $m$ es $h\varphi(m)/m+O(\tau(m))$ por inclusión y exclusión, y $m/\varphi(m)\le\tau(m)$. Para $m\le M^2$, $\tau(m)=M^{o(1)}$ uniformemente, absorbiendo para cada $\xi>0$ los factores $j+1\le p^{\xi j}$ en primos grandes y el supremo finito de $(j+1)p^{-\xi j}$ en cada primo restante. Basta, por ejemplo, $H=10+4\max_{m\le M^2}\tau(m)^2$. Además toda longitud es menor que cualquier primo de la franja. La regla de signos deja cada suma de prefijo de módulo $\le H M^b$. Esto prueba (6), y el margen $M/\ell$ asegura la suma de longitudes requerida.

## 4. Al poder escoger todas las partes se recupera una clase en cada primo

Sea $g=3/2-2a=0.336$. Fijo $\epsilon>0$ y un entero $1\le r\le M^{g-\epsilon}$. Si (5) vale para **toda** parte de cardinal $r$ y todo $t$, entonces
\[
               \min_{p\in\mathcal P}u_p=1-o(1).                       \tag{7}
\]
El error es uniforme en $U$, las probabilidades y $r$. Solo se usará (5) para los caracteres $t=h/(pR_p)$ con $R_p\nmid h$ y los análogos para $L_p$, con representantes en $(-1/2,1/2]$. En cada frecuencia y para cada primo señalado se usan a lo sumo $r+1$ partes, fijables sin conocer $U$ ni las probabilidades.

### 4.1. Aislar el máximo que una suma puede ocultar

Sea $Q=C M^a$ con $C$ fijo suficientemente grande para que haya $\gg Q/\ell$ primos en $(M^a,Q]$ por (3). Este intervalo está eventualmente en la franja. Escribo $\|t\|$ para la distancia a $\mathbb Z$. Para $1/(4Q)<|t|\le1/2$ hay $\gg Q/\ell$ primos $q$ de ese intervalo con
\[
                         \|qt\|\ge\ell^{-4}.                           \tag{8}
\]
De haber más de $2 Q/\ell^2$ primos malos, dos tendrían diferencia $1\le d\le\ell^2$. Entonces $\Delta=\|dt\|\le2\ell^{-4}$. Si $\Delta\le1/(8Q)$, tomando enteros $c,k$ más próximos a $dt,qt$ para un primo malo se tendría $|cq-kd|\le Q\Delta+d\ell^{-4}<1$. Luego $d\mid c$ porque $q>d$ es primo, lo cual contradice $|t|>1/(4Q)$. En el otro caso cada malo satisface $\|q\Delta\|\le d\ell^{-4}$ y por intervalos hay a lo sumo
\[
              O((Q\Delta+1)(1+d\ell^{-4}/\Delta))=O(Q/\ell^2)
\]
enteros posibles. En ambos casos los malos son $O(Q/\ell^2)$, lo que basta.

Fijado $p$, tomo $t=h/(pR_p)$ de los indicados arriba. En particular $\Phi_p(t)=0$. Elijo una parte auxiliar $T$ de $r$ primos de $(M^a,Q]$ distintos de $p$, con (8) cuando sea aplicable. Poniendo $v_j=\widehat\mu_j(t)$,
\[
 r v_p=\sum_{q\in T}\sum_{j\in(T\setminus\{q\})\cup\{p\}}v_j
                       -(r-1)\sum_{j\in T}v_j .
\]
Por (5), $|v_p|\le 2(r-1)\max_{q\in T}\Phi_q(t)$. La identidad incluye $r=1$.

Cuando (8) es aplicable, la fórmula del seno en los dos factores da $\Phi_q(t)\ll \ell^8 (Q/M)^2$. En cambio, para $0<|t|\le 1/(4Q)$ se tiene
\[
 |\sin(\pi qR_qt)|\le\pi |t||qR_q-pR_p|\ll H M^b |t|,\qquad
 R_q|\sin(\pi qt)|\gg M|t| .
\]
El otro factor es $O(1/|h|)$ pues $M|t|\asymp|h|$. En total, para cualquiera de $N=R_p,L_p$, intercambiando los factores si hace falta,
\[
 \sum_{\substack{ -pN/2<h\le pN/2\\N\nmid h}}
   |\widehat\mu_p(h/(pN))|^2
  \ll r^2\big(H^2 M^{2b-2}+M\ell^{16}(Q/M)^4\big)=o(1).                 \tag{9}
\]
El primer término usa la suma convergente de $1/h^2$. Para el segundo importa $2g+4a-3=0$, mientras que $g+b<1$ deja un margen en el primero. El grupo auxiliar puede depender del carácter.

### 4.2. Dos proyecciones en el mismo resto

Fijo $p$. Escribo $m_c$ para la masa de $\mu_p$ en cada resto $0\le c<p$ y $V^N_{cj}$ para su masa en $c+pj\bmod pN$, $0\le j<N$. Por Parseval en el ciclo de longitud $pN$ y Cauchy,
\[
 \sum_{c,j}|V^N_{cj}-m_c/N|
 \le\left(\sum_{\substack{h\bmod pN\\N\nmid h}}|\widehat\mu_p(h/(pN))|^2\right)^{1/2}.
                                                                            \tag{10}
\]
El promedio sobre $j$ conserva exactamente las frecuencias múltiplos de $N$, por suma geométrica. El factor $\sqrt{pN}$ de Cauchy cancela el de Parseval. Sumando (10) para los dos valores y promediando con pesos $m_c$, hay un **mismo** $c$ de masa positiva donde las dos distribuciones condicionales distan en norma uno $o(1)$ de sus uniformes respectivas. De (9) se obtiene incluso $O(M^{-\tau})$ para algún $\tau>0$ en función de $\epsilon$.

Formo el grafo bipartito con $R_p$ y $L_p$ vértices a cada lado respectivamente. Cada sitio $x$ del soporte en esa clase da una arista entre los restos de $(x-c)/p$ módulo $R_p$ y módulo $L_p$, de peso $\mu_p(x)/m_c$. Conservo los vértices aislados y admito aristas repetidas. Si una componente $C$ tiene $i_C,j_C$ vértices a cada lado, sus dos masas son iguales, así que
\[
                    \sum_C |i_C/R_p-j_C/L_p|=o(1).                    \tag{11}
\]
Para cada $B$ fijo, la condición $1\le i_C+j_C\le B$ exige $|i_C/R_p-j_C/L_p|\gg_B1/K_p$ porque $R_p/L_p\to\sqrt2$ uniformemente y hay un número finito de pares. Solo hay $o(K_p)$ componentes así. Las mayores son a lo sumo $(R_p+L_p)/B$. Haciendo crecer $B$ después del límite en $M$ resultan $o(K_p)$ componentes. Cada una necesita al menos tantos sitios como vértices menos uno. Hay por tanto $R_p+L_p-o(K_p)=K_p-o(K_p)$ sitios de $U$ en esa clase, lo que demuestra (7). Usar dos longitudes iguales permitiría componentes de dos vértices con márgenes exactos.

Para ventanas de los índices, la cota de (10) controla simultáneamente las probabilidades de todos los subconjuntos de cada ciclo para ese resto $c$. En ventanas de longitud $\asymp K_p/B$ con $B=M^{o(1)}$ da error relativo $o(1)$. Esta afirmación se refiere a la masa de los índices reducidos. No uniformiza los contactos con una segunda fila elegida a partir de esos índices.

En particular, sea $f_r(M)$ la mínima densidad de $U$ admitiendo (5) en las partes y frecuencias aquí usadas. Entonces
\[
                       f_r(M)\le f(M)\le f_r(M)+o(1).                  \tag{12}
\]
La primera desigualdad procede de la construcción del §3. La segunda se obtiene rellenando una clase por primo al coste total $o(\sum_p M/p)=o(M)$ por (3). Es una reconstrucción simultánea aunque los dos módulos no tengan por qué ser coprimos. No se ha acotado inferiormente $f_r$ por una constante positiva.

## 5. Qué ocurre cuando solo se prueban intervalos

Fijo $0<\epsilon<1/100$ y $d=\epsilon/100$. Voy a construir, para todo $M$ suficientemente grande, un orden de $\mathcal P$, una probabilidad $\mu$ y un soporte $U\subset I$ con
\[
 \frac{|U|}{M}+\max_p u_p\ll_\epsilon M^{-4d},\qquad
 |\widehat\mu(t)|\le \Phi_S(t):=\frac{1}{|S|}\sum_{p\in S}\Phi_p(t)
                 \quad(t\in\mathbb R).                               \tag{13}
\]
En (13) se admiten **simultáneamente** todos los intervalos en orden natural de cardinal al menos $M^{(b+g)/2+\epsilon}$ y todos los intervalos en el orden del §6 de cardinal al menos $M^{g+\epsilon}$. Se podrá elegir el orden antes de construir $\mu$. Así (5) con $\mu_p=\mu$ se cumple en todas estas partes. Por ejemplo, sirven $0.46$ y $0.338$ como exponentes de los respectivos tamaños mínimos tomando $\epsilon=0.0009$.

Para que una distribución dispersa en frecuencia y con soporte pequeño respete (13), separo las pocas celdas donde puede haber mínimos muy bajos. Fuera de ellas obtendré una cota por debajo de $\Phi_S$ mayor que $M^{-1/2}$ por una potencia. En las celdas excepcionales conservaré con mayor precisión la transformada de una medida de referencia.

### 5.1. Una minoración compartida por los intervalos largos

Tomo $h=\lfloor M^{g+10d}\rfloor$. En particular $h<\min(R_p,L_p,|R_p-L_p|)$ y $(R_p+L_p+h)p\le2M$ para todo $p$ y $M$ grande. Defino
\[
 W_p(t)=|B_h(pt)|^2\sin^2(\pi R_p p t)\sin^2(\pi L_p p t),
 \qquad 0\le W_p\le1,\qquad
 \Phi_p(t)\ge\frac{h^2}{R_p L_p} W_p(t).                              \tag{14}
\]
La última cota usa la fórmula geométrica y $|\sin|\ge\sin^2$, también en los puntos removibles por continuidad. La frecuencia constante de $W_p$ es $1/(4h)$. En efecto, las frecuencias no nulas del producto de senos cuadrados son $p$ por elementos entre $\pm R_p,\pm L_p,\pm(R_p+L_p),\pm(R_p-L_p)$, alejados del soporte de $|B_h|^2$ en las unidades de $p$. El grado de $W_p$ en el círculo es a lo sumo $2M$, y la suma de módulos de sus coeficientes es a lo sumo uno por multiplicación. Como $pq>2M$ eventualmente, sus frecuencias no nulas son disjuntas entre primos. Para cualquier parte $J$ no vacía, con $F_J=|J|^{-1}\sum_{p\in J}W_p-1/(4h)$, Parseval da
\[
 \int_0^1|F_J|^2\le\frac{1}{4h|J|},\qquad
 \int_0^1|F'_J|^2\le (4\pi M)^2\int_0^1|F_J|^2 .                       \tag{15}
\]
Aquí $\int W_p^2\le\int W_p$.

Parto el círculo en $M$ celdas iguales y uso sus cierres para los supremos. En cada celda $C$,
\[
 \sup_C |F_J|^2\le M\int_C |F_J|^2+2\int_C |F_J F'_J|.
\]
Por (15) y Cauchy, en a lo sumo $O(M h/|J|)$ celdas el promedio de $W_p$ en $J$ baja alguna vez de $1/(8h)$.

Divido la lista natural en bloques de $B=\lfloor M^{(b+g)/2+\epsilon}/4\rfloor$ primos, con un posible resto. Declaro malas las celdas excepcionales anteriores para cualquiera de los bloques completos, y las que tocan el origen. Su número es
\[
              O(1+M h|\mathcal P|/B^2)=O(M^{1-190d}).                 \tag{16}
\]
Fuera de ellas, cada intervalo natural del tamaño pedido contiene al menos la mitad de sus etiquetas en bloques completos, luego su promedio de $W_p$ es $\ge1/(16h)$. Por (3) esto vale en particular para la lista entera. Se mantiene una cota $\gg 1/h$ al excluir el último primo, pues $h=o(|\mathcal P|)$.

## 6. El otro orden y las frecuencias cerca de cero

Permuto las parejas de (6) uniformemente, sin cambiar el orden interno, y añado al final el primo suelto si lo había. Para $m$ extracciones sin reemplazo de $n$ números $v_i$ de media $\bar v$ se tiene
\[
 \mathbb E\exp\!\left(t\sum_{j=1}^m v_{i_j}\right)
                 \le \left(n^{-1}\sum_{i=1}^n e^{t v_i}\right)^m.       \tag{17}
\]
En efecto, el promedio de los productos de $m$ términos distintos de la lista positiva $e^{t v_i}$ no disminuye al sustituir dos términos por su media. Solo puede aumentar la parte que usa ambos. Repitiendo con el mayor y el menor se converge a la lista constante porque la suma de cuadrados baja en la mitad del cuadrado del rango.

Si $0\le v_i\le1$, tomar $t=-1$ y usar $e^{-v}\le1-(1-1/e)v$ en (17) limita la probabilidad de media $<\bar v/2$ por $\exp(-(1/2-1/e)m\bar v)$. Si $|v_i|\le A$, la probabilidad de desviación de la media superior a $A u$, con $0<u<1$, es $\le2\exp(-c m u^2)$ para cierta constante absoluta $c>0$. Basta centrar, dividir por $A$, usar $e^x\le1+x+2x^2$ para $|x|\le1$ y tomar el parámetro $\pm u/16$.

Para $v_i$ promedio de los dos $W_p(t)$ de una pareja uso en cada celda buena una malla de paso $M^{-3}$. Las conclusiones del §5.1 valen en todos sus puntos, incluso en los bordes de la celda si esta es buena. Para $m\ge M^{g+\epsilon}/4$ el exponente de fallo es $\gg M^{90d}$. Por unión sobre los puntos y todos los intervalos de parejas, cuyo número es polinómico, con probabilidad $1-o(1)$ todos cumplen la cota inferior $\gg1/h$. Entre puntos de la malla el error es $O(M^{-2})$ por la norma de coeficientes y el grado de $W_p$. Cada intervalo mezclado admitido contiene esa cantidad de parejas completas y solo quedan como máximo tres etiquetas fuera de ellas.

Aplico la segunda cota de (17) también a los promedios por pareja de $\Delta_p$ y de $\Lambda_p$ con $A=HM^b$ y $u=M^{-0.15}$. Los exponentes de fallo superan una potencia positiva de $M$. La media general es $O(A/|\mathcal P|)$ por (6). Los extremos cuestan $O(A/|S|)$. Fijo una permutación que pasa todas las pruebas. Para cada $S$ de (13), escribiendo $\mathbb E_S$ para la media uniforme sobre sus primos, quedan
\[
 \begin{split}
 \Phi_S(t)&\gg h M^{2a-2}\gg M^{-1/2+10d}
                                &&\text{en las celdas buenas},\\
 |\mathbb E_S \Delta_p|&\le M^{-0.14}\mathbb E_S|\Delta_p|,
 &|\mathbb E_S \Lambda_p|&\le M^{-0.14}\mathbb E_S|\Lambda_p| .        \tag{18}
 \end{split}
\]
La primera línea usa (14). En la segunda se usa $b-a=0.0001$, la separación de (6) y, para el orden natural, directamente las sumas por intervalos de (6).

### 6.1. Minoraciones incluso en las celdas malas

Trabajaré en $|t|\le1/2$, con $u=M|t|$. Primero, para $u\ge1$ se tiene
\[
                               \Phi_S(t)\gg M^{-7}.                    \tag{19}
\]
En efecto, $S$ contiene una pareja completa de (6). Tomando un número entre $pR_p,pL_p$ y otro entre $qR_q,qL_q$, son coprimos y $\le M$. Por Bézout con coeficientes de módulo a lo sumo $M$, sus productos por $t$ no pueden estar ambos a distancia $<|t|/(3M)$ de un entero. Por tanto en una de las etiquetas están los **dos** productos a distancia al menos $|t|/(3M)$. La desigualdad $|\sin(\pi y)|\ge2\|y\|$ en cada numerador y la cota $M$ para cada denominador dan $\Phi_p(t)$ o $\Phi_q(t)\gg M^{-6}$, suficiente para (19).

Para $0\le u\le M^{1/10}$ probaré
\[
       \Phi_S(t)\ge(1-O(M^{-0.12}))|B_{R_0}(t)B_{L_0}(t)| .             \tag{20}
\]
Sean $A=\sin(\pi R_0 t)$, $B'=\sin(\pi L_0 t)$. Para $0<u\le1/2$ los dos módulos son $\gg u$. Para $1/2\le u\le M^{1/10}$ el mayor de ambos es $\gg 1/u$. En efecto, sean $i,j$ enteros próximos a $R_0t,L_0t$. Si ambos son cero se obtiene la cota directamente. En otro caso
\[
 |i-\sqrt2 j|\ge1/(|i|+\sqrt2|j|)\gg1/u,\qquad
 |(R_0-\sqrt2 L_0)t|=O(u/M).
\]
Esto prueba la afirmación por la desigualdad del seno. Por tanto el mayor de $|A|,|B'|$ varía relativamente $O(H M^{b-1}(1+u^2))=O(M^{-0.2})$ al pasar a $pR_p,pL_p$, de manera uniforme.

Para el otro factor, digamos $B'$, sea $z_p=\pi t\Lambda_p$ solo en este cálculo y $w=\pi L_0t$. Si $|B'|\ge \mathbb E_S|z_p|/3$, al promediar el desarrollo $\sin(w+z_p)=B'+z_p\cos w+O(z_p^2)$, (18) y $\max|z_p|\ll H M^{b-0.9}$ acotan el error por $O(M^{-0.14})|B'|$. La media de los módulos es al menos el módulo de la media. En el caso restante $|\cos w|=1-o(1)$ y la media de los módulos es al menos $(1-o(1))\mathbb E_S|z_p|-|B'|\ge |B'|$ para $M$ grande (si $B'=0$ es inmediato). Así se controla también el factor pequeño, aunque una parte de sus senos cambie de signo.

Al dividir, $R_p|\sin(\pi pt)|\le \pi(R_0+HM^b)|t|$ y análogamente para $L_p$. Como $|\sin(\pi t)|/(\pi |t|)=1+O(t^2)$, resulta (20), con igualdad en cero.

### 6.2. Una medida de referencia

Tomo $l=\lceil 300/d\rceil$ fijo y $m=\lfloor M/(2l\ell)\rfloor$. La probabilidad $\sigma$ es la ley de uno más la suma de índices uniformes independientes que empiezan en cero, dos de longitudes $R_0,L_0$ y otros $l$ de longitud $m$. Está en $I$ por el margen de $Y$. Para $j=0,1,2$,
\[
 M^{-j}|\widehat\sigma^{(j)}(t)|\ll_\epsilon
    \min\left(1,\left(\frac{C_\epsilon\ell}{1+u}\right)^{l-2}\right).    \tag{21}
\]
En la regla del producto quedan al menos $l-2$ factores $B_m(t)$ sin derivar. En ellos uso $|B_m(t)|\le\min(1,1/(2m|t|))$ y en el resto las cotas triviales con las derivadas divididas por las potencias de $M$. Afirmo que, para algún $c_\epsilon>0$ independiente de los dos órdenes,
\[
 \Phi_S(t)-|\widehat\sigma(t)|\ge c_\epsilon
 \begin{cases}
     u^2/\ell^2,& 0\le u\le\ell^{-2},\\
     \ell^{-6}\Phi_S(t),& u\ge\ell^{-2}.
 \end{cases}                                                          \tag{22}
\]
En el primer tramo uso la expansión $|B_T(y)|=1-\pi^2(T^2-1)y^2/6+O(T^4y^4)$ para $T|y|$ pequeño, por el seno. En $\Phi_p$, el coeficiente a restar, sin $\pi^2 u^2/6$, es
\[
  \frac{(R_p^2+L_p^2-2)p^2}{M^2}
   =\frac{R_0^2+L_0^2-2}{M^2}+O(H M^{b-1}).
\]
Para $\sigma$ se añade al término principal $l(m^2-1)/M^2\gg_\epsilon\ell^{-2}$. El error $O_\epsilon(u^4)$ queda absorbido. Para $\ell^{-2}\le u\le M^{1/10}$ basta (20) y
$|B_m(t)|\le1-c\min(1,m^2 t^2)\le1-c'_\epsilon\ell^{-6}$. Para la primera desigualdad con $|t|\le1/m$ se promedia $1-\cos(2\pi(i-j)t)$ en el cuadrado de índices de longitud $m$ restringiendo a $m/4\le i-j\le m/2$. Para $|t|\ge1/m$ vale la cota $1/2$. Finalmente, si $u\ge M^{1/10}$, (21) da $o(M^{-10})$ y basta (19). Esto prueba (22).

## 7. Una probabilidad con soporte escaso que respeta todas esas cotas

Construiré una función $w\ge0$ sobre $I$ para multiplicar a $\sigma$ y luego normalizar. Para una función $f$ uso en este apartado los coeficientes discretos **normalizados**
\[
       c_f(k)=M^{-1}\sum_{x\in I} f(x)e(kx/M),\qquad k\bmod M.
\]
Elijo $\mathcal B$ formado por los $k$ cuya frecuencia $k/M$ dista a lo sumo $3M^{2d}/M$ de alguna celda mala, incluyendo sus opuestos. Por (16),
\[
         \beta=|\mathcal B|/M\ll M^{-188d}\le M^{-180d}.
\]
En particular contiene cero. Sea $P$ la proyección sobre esas frecuencias. Sus entradas son reales por la simetría y valen $P_{xy}=M^{-1}\sum_{k\in\mathcal B}e(k(y-x)/M)$. En cada fila el módulo máximo es $\le\beta$ y la suma de cuadrados es $\beta$ por ortogonalidad.

### 7.1. Correcciones sucesivas sin introducir pesos negativos

Tomo $\rho=M^{-4d}$, $J=\lceil 4/d\rceil$ y conjuntos $E_j$ independientes, $1\le j\le J$, seleccionando cada sitio independientemente con probabilidad $\rho$. Sean $\lambda_j$ proporcionales a $M^{-20d(j-1)}$ con suma uno. Pongo $r_0=0$ y defino
\[
 \begin{split}
 v_j&=\lambda_j+r_{j-1},\qquad
 w_j=\rho^{-1}1_{E_j} v_j,\qquad
 f_j=v_j-w_j,\qquad r_j=P f_j,\\
 w&=\sum_{j=1}^J w_j,\qquad U=\bigcup_{j=1}^J E_j .
 \end{split}                                                           \tag{23}
\]
Con probabilidad $1-o(1)$ se cumplen simultáneamente
\[
 \|r_j\|_\infty\le\lambda_j M^{-40d},
 \qquad\max_k |c_{f_j}(k)|\le \lambda_j M^{-1/2+3d},
 \qquad |U|/M,\ \max_p u_p\le2J\rho.                                 \tag{24}
\]

Para justificar las desviaciones, si $Z_i$ son independientes, reales, centradas y $|Z_i|\le A$, con $\sum\mathbb E Z_i^2\le V$, la probabilidad de $|\sum Z_i|>T$ es $\le2\exp(-c\min(T^2/V,T/A))$ para alguna constante absoluta. Se usa $e^x\le1+x+2x^2$ en $|x|\le1$, se multiplican las esperanzas y se aplica la cota exponencial para los dos signos con parámetro $\min(1/A,T/(4V))$. Los casos de varianza cero son inmediatos.

Condiciono por las etapas previas correctas. Entonces $|r_{j-1}|\le\lambda_j M^{-20d}$, así $0<v_j\le2\lambda_j$. Para una fila de la proyección aplicada a $f_j$ se puede tomar $A=2\lambda_j\beta/\rho$, $V=4\lambda_j^2\beta/\rho$. Para las partes real e imaginaria de $c_{f_j}$ se sustituye $\beta$ por $1/M$ en ambas cotas. Con los umbrales de (24), divididos por dos en cada parte del número complejo, los exponentes de fallo superan una potencia positiva de $M$. Sumar sobre las $O(JM)$ pruebas basta. Para la última parte se pide que en cada $E_j$ el intervalo y cada clase de cada primo contengan a lo sumo el doble de su población esperada. La menor de esas esperanzas es $\gg M^{1-b-4d}$, lo que permite de nuevo sumar sobre un número polinómico de sucesos. De aquí (24).

Fijo una realización correcta. La positividad de cada $v_j$ da $w\ge0$. Como $P1=1$ y $P r_{j-1}=r_{j-1}$, se obtiene telescópicamente $P(w-1)=-r_J$. Fuera de $\mathcal B$ solo cuentan los $-f_j$ en $w-1$. Por (24) se tiene
\[
 |c_{w-1}(k)|\le
 \begin{cases}
    M^{-70},&k\in\mathcal B,\\
    M^{-1/2+3d},&k\notin\mathcal B.
 \end{cases}                                                          \tag{25}
\]
En particular, las correcciones conservan la escasez incluso en cada fila. No se resuelve ningún sistema de ecuaciones que pueda dejar un resto denso de pesos pequeños.

### 7.2. De la malla a todas las frecuencias reales

Sea $\nu(x)=\sigma(x)w(x)$. Por inversión en el ciclo,
\[
  \widehat\nu(t)-\widehat\sigma(t)
          =\sum_{k\bmod M} c_{w-1}(k)\widehat\sigma(t-k/M).             \tag{26}
\]
La suma de las cotas (21) con $u=M\|t-k/M\|$ es $O_\epsilon(\ell)$, por la separación de una unidad de la malla reescalada a cada lado. Así (26), también para las derivadas $j\le2$ divididas por $M^j$, tiene módulo $\le M^{-1/2+4d}$ para $M$ grande. En una celda mala o para $u=M\|t\|\le1$ el módulo es $\le M^{-55}$. En efecto, los $k$ a distancia reescalada $\le M^{2d}$ están en $\mathcal B$, y los demás cuestan a lo sumo $O_\epsilon(M(C_\epsilon\ell/M^{2d})^{l-2})$ por (21).

Normalizo $\mu=\nu/\widehat\nu(0)$, con divisor $1+O(M^{-55})$. Se mantienen las dos cotas anteriores con factor dos. Para $u\le\ell^{-2}$ uso que $|\widehat\mu|^2-|\widehat\sigma|^2$ y su primera derivada se anulan en cero. Por (26) y la regla del producto su segunda derivada es $O(M^{2-55})$ en ese tramo. Como $|\widehat\sigma|\ge1/2$ allí, la diferencia de módulos cuesta $O(M^{-55}u^2)$, absorbida por (22).

Para $\ell^{-2}\le u\le1$, $\Phi_S\gg1$ por (20) y los dos cocientes de seno, ya que las longitudes relativas convergen a números estrictamente entre cero y uno. Para $u\ge1$ rige (19). Así, en las celdas malas se absorbe el error por (22) también para $u\ge\ell^{-2}$. En las buenas se usa la primera línea de (18), ya que $M^{-1/2+4d}=o(M^{-1/2+10d}\ell^{-6})$. Esto termina (13) con la misma $\mu$ para todos los intervalos y frecuencias.

### 7.3. Qué discrimina el ejemplo

La entropía de $\mu$ es a lo sumo $\log |U|\le (1-4d)\log M+O_\epsilon(1)$ por concavidad del logaritmo. La ley real de incidencias, si tuviera cola uniformemente pequeña como en §1, daría masa decreciente a todo conjunto de esa densidad. En cambio, (5) en los dos órdenes admite concentrar **toda** la masa en $U$, aun teniendo este $A(U)\ll_\epsilon M^{-4d}$. De (1) resulta incluso $E(U)=o(1)$ en el ejemplo. El paso inválido sería deducir de la mayoración en esos intervalos la existencia de las etiquetas con avance en $U$ que se usó para construirla. En (9) se eligen partes que evitan resonancias de cada carácter por separado. El ejemplo no pasa todas esas pruebas de reemplazo, por (7).


## 8. Dos frecuencias próximas y solo $8M$ controles prefijados

Al contrastar la reconstrucción con quien estudia B-376 surgió la cuestión de agrupar todos los primos en la misma malla. Presento una solución con dos nodos por prueba. El argumento es independiente de los resultados de esa tarea y no depende de la construcción de §§3–7. Cambia la familia de ensayos. La ley auténtica ahora es la uniforme de una clase **entera**, con $K_p$ o $K_p+1$ sitios.

Tomo
\[
 \eta=M^{-1/20},\qquad w(x)=\sin(\pi x/M),\qquad
 a_j(p)=\frac{1}{\eta+jp/M}\quad(0\le j\le K_p).
\]
Cada $\mu_p$ es una probabilidad en el mismo $U\subset I$, prolongada por cero en los enteros. Para $\sigma\in\{1,-1\}$ defino
\[
  g_p^\sigma(x)=\mu_p(x)-\mu_p(x-\sigma p),\qquad
  D_p^\sigma(t)=\sum_{j=0}^{K_p} a_j(p)e(\sigma jpt).
\]
Pido, para $t=k/(4M)$ con $0\le k<4M$ y para ambos signos,
\[
 \left|\sum_p\frac{D_p^\sigma(t)}{p}
                \widehat{(w g_p^\sigma)}(t)\right|
               \le 2\pi\sum_p\frac{|D_p^\sigma(t)|}{p K_p^2}.            \tag{27}
\]
Solo se ensaya una combinación lineal de dos valores por primo. En efecto, $\widehat g_p^\sigma(s)=(1-e(\sigma ps))\widehat\mu_p(s)$ y
\[
 \widehat{(w g_p^\sigma)}(t)=
 \frac{\widehat g_p^\sigma(t+1/(2M))-\widehat g_p^\sigma(t-1/(2M))}{2i}.
\]
Todos los coeficientes están fijados antes de saber $U$ o las probabilidades.

**Proposición.** Toda unión auténtica admite (27). Recíprocamente, para toda familia que cumpla (27),
\[
 \sum_p\frac{1-u_p}{p}
 \ \le\ \sum_p\frac1p\sum_{x\in U}\mu_p(x)
       \frac{|X_p(x)\setminus U|}{|X_p(x)|}\ \ll M^{-1/20},
 \qquad X_p(x)=I\cap(x+p\mathbb Z).                                    \tag{28}
\]
Por consiguiente el mínimo de $|U|/M$ con (27) está en $[f(M)-O(M^{-1/20}),f(M)]$. El error al rellenar una clase por primo es $\le\sum_p (1-u_p)(M/p+1)$ en número de sitios.

Para la primera dirección se toma la uniforme en $X_p$. Su diferencia $g_p^\sigma$ consta de dos masas opuestas de módulo a lo sumo $1/K_p$, situadas a distancia a lo sumo $p$ de $0$ o de $M$. Esto incluye la masa que puede quedar fuera de $I$. Como $|w|\le\pi p/M$ allí y $p/M\le1/K_p$, la norma uno del producto es $\le2\pi/K_p^2$. Basta la desigualdad triangular. Sin multiplicar por $w$ se perdería un factor $K_p$.

### 8.1. El coste de ensayar los huecos

Sea
\[
 A=(I\setminus U)\cap[2\eta M,(1-2\eta)M],\qquad
 \psi_p^\sigma(x)=\sum_{j=0}^{K_p}a_j(p)1_A(x+\sigma jp),\qquad
 T_\sigma=\sum_p\frac1p\sum_{x\in\mathbb Z} w(x)g_p^\sigma(x)\psi_p^\sigma(x).
\]
En el ciclo de longitud $4M$ se tiene exactamente
\[
 T_\sigma=\frac1{4M}\sum_{k=0}^{4M-1}
       \overline{\widehat{1_A}(t)}
       \sum_p\frac{D_p^\sigma(t)}p\widehat{(w g_p^\sigma)}(t),
                    \qquad t=k/(4M).
\]
La media de cada carácter comprueba $x+\sigma jp=y$ sin vueltas, pues $1-p\le x\le M+p$, $jp\le M$ e $y\in I$. Esto explica el signo del factor $D_p^\sigma$.

Por ortogonalidad, la media de $|D_p^\sigma(t)|^2$ en la malla es $\sum_j a_j(p)^2$. El primer sumando es $\eta^{-2}$. Los demás suman a lo sumo la integral desde cero de $(\eta+vp/M)^{-2}$, que da $M/(p\eta)$. Puesto que $\eta K_p\to\infty$ uniformemente, queda $\sum_j a_j(p)^2\ll K_p/\eta$. Para $|\widehat{1_A}(t)|^2$ la media es $|A|\le M$. Por (27), Cauchy y (3),
\[
  |T_\sigma|\ll M^{1/2}\eta^{-1/2}\sum_p\frac{1}{p K_p^{3/2}}
           \ll M^{-0.12685}\eta^{-1/2}.                               \tag{29}
\]
El exponente viene de $1/2-3(1-b)/2$. Esta cota es útil para toda la franja, sin relación de orden ni de proximidad entre etiquetas.

### 8.2. Todos los pares con un hueco contribuyen en el mismo sentido

Al trasladar la segunda parte de $g_p^\sigma$ al factor de prueba se obtiene
\[
 -T_\sigma=\sum_p\frac1p\sum_{x\in U}\mu_p(x)
     \sum_{\substack{1\le j\le K_p\\ y=x+\sigma jp\in A}}
     \big[w(x+\sigma p)a_{j-1}(p)-w(x)a_j(p)\big].                     \tag{30}
\]
En efecto, $j=0$ no contribuye en $x\in U$ y la condición $x,y\in I$ excluye $j=K_p+1$ en el término trasladado.

Para $\sigma=1$ el corchete es el incremento en $p/M$ de
\[
                  \frac{\sin(\pi z)}{v-z},
             \qquad v=y/M+\eta,\quad z\text{ desde }x/M.
\]
En el tramo usado $0<z\le y/M<v\le1-\eta$ y $v\ge3\eta$. La derivada es
\[
      \frac{\sin(\pi z)+\pi(v-z)\cos(\pi z)}{(v-z)^2}
                    \ge\frac{\sin(\pi v)}{(v-z)^2}\ge 2\eta,
\]
pues la tangente de la función cóncava en $[0,1]$ la mayora. Para $\sigma=-1$ se toman $z$ desde $1-x/M$ y $v=1-y/M+\eta$. Se tiene la misma cota ya que $\sin(\pi(1-z))=\sin(\pi z)$. Cada corchete es por tanto al menos $2\eta p/M$.

Sumando las dos orientaciones, cada $x$ encuentra todos los sitios de $X_p(x)\cap A$ una vez. Por (29)–(30),
\[
  \sum_p\frac1p\sum_x \mu_p(x)\frac pM|X_p(x)\cap A|
                       \ll M^{-0.12685}\eta^{-3/2}.
\]
En cada clase hay a lo sumo $4\eta M/p+2$ sitios de los dos bordes quitados, y $|X_p(x)|=M/p+O(1)$. Así se obtiene para el miembro central de (28) una cota
$O(\eta+M^{b-1}+M^{-0.12685}\eta^{-3/2})=O(M^{-1/20})$. No se exige masa apreciable en un resto prefijado. Esto termina la prueba.

### 8.3. Un refinamiento por ortogonalidad de los mayorantes

La primera versión de (27)–(30) quedó compartida entre pares a las 11:01 UTC. Doy una variante más fuerte en la misma malla. Ahora tomo
\[
  \eta=M^{-0.1679}\sqrt{\ell},\qquad
  a_j(p)=\frac{1}{\eta+jp/M}-\frac12.                                  \tag{31}
\]
Los pesos siguen siendo positivos y decrecientes. Se cumple
\[
      \sum_p\frac1p\sum_{x\in U}\mu_p(x)
       \frac{|X_p(x)\setminus U|}{|X_p(x)|}\ll M^{-0.1679}\sqrt{\ell}.  \tag{32}
\]
Exijo (27) con los pesos de (31). La prueba de admisibilidad de la uniforme es idéntica.

Primero, en (30) la derivada a considerar para $s(z)=\sin(\pi z)$ es la de $s(z)/(v-z)-s(z)/2$. Esta derivada vale al menos $1/8$ uniformemente. Si $z\le1/2$, está acotada inferiormente por $s(z)+s'(z)/2\ge1$ al usar $v-z\le1$. Si $s'(z)\le-1/4$, basta la tangente como en §8.2 y el término adicional $-s'(z)/2$. En el resto $z\in(1/2,3/4)$, $s(z)\ge\sqrt2/2$ y $s'(z)\ge-1/4$, de modo que basta el numerador $s(z)+(v-z)s'(z)$. Los corchetes de (30) son ahora $\ge p/(8M)$.

Segundo, sobre la malla de $4M$ nodos, denoto por $\|\cdot\|_2$ la media cuadrática con raíz. Para ambas versiones de los pesos,
\[
 \left\|\sum_p\frac{|D_p^\sigma(t)|}{p K_p^2}\right\|_2
            \ll\frac{\ell}{\eta K_*^2},\qquad K_*=\min_p K_p.          \tag{33}
\]
En efecto, sea $F_H(s)=H|B_H(s)|^2$. Por sumación por partes con pesos decrecientes y la fórmula del seno,
\[
 |D_p^\sigma(t)|\ll \eta^{-1}\min(K_p,1/\|pt\|)
          \ll\eta^{-1}\sum_{H=1,2,4,\ldots\le K_p} F_H(pt).
\]
Para la última desigualdad se elige la mayor potencia de dos que no exceda $\min(K_p,1/(2\|pt\|))$. En ella $F_H(pt)\gg H$, con interpretación por continuidad si $\|pt\|=0$.

Sea $G_p$ la suma de esos núcleos. Cada $F_H(pt)$ tiene media uno, norma uniforme $\le H$ y frecuencias de la forma $jp$, $|j|<H$. En particular $\mathbb E G_p\ll\ell$ y $\|G_p\|_2\ll\sum_H\sqrt H\ll\sqrt{K_p}$. Los $G_p$ centrados son ortogonales en la malla por $pq>M$ y porque no se identifican frecuencias distintas de módulo $\le M$ en el ciclo de longitud $4M$. Así
\[
 \left\|\sum_p G_p/p\right\|_2\ll \ell s+
                   \left(\sum_p K_p/p^2\right)^{1/2}\ll\ell.
\]
En el último término basta $K_p/p\le M^{1-2a}$. Se obtiene (33).

Por (33), en vez de (29) se tiene $|T_\sigma|\ll M^{1/2}\ell/(\eta K_*^2)\ll M^{-0.3358}\ell/\eta$. Por la nueva cota inferior de los corchetes basta sumar $O(\eta+M^{b-1})$ por los bordes para concluir (32). La mejora viene de conservar la disjunción de las frecuencias del mayorante positivo antes de aplicar Cauchy.

### 8.4. Dos consecuencias del contraste entre pares

La primera observación es de Codex, lector de B-373. Para $y\in I$ sea $W(y)=\sum_p\mu_p(X_p(y))$ y $R_\sigma(y)$ la transformada inversa de la suma de la izquierda de (27) antes del módulo. En cada $y\in A$ se puede aplicar (30) con $\{y\}$ en lugar de $A$. Con (31) resulta
\[
 -M(R_+(y)+R_-(y))\ge W(y)/8,\qquad
 \sum_{y\in A} W(y)^2
          \ll M^2\frac{\ell^2}{\eta^2 K_*^4}
          \ll M^{0.3284}\ell^2/\eta^2.                                \tag{34}
\]
La última cota usa (33) y Parseval. Con los parámetros originales de (27) el mismo cálculo desde (29), antes de emparejar con $1_A$, da $\sum_A W^2\ll M^{0.7463}\eta^{-3}=M^{0.8963}$, al conservar $2\eta$ como factor de la minoración.

Sorteando independientemente cada resto según $\mu_p$, sea $D$ el grado de las clases obtenidas. Entonces $\mathbb E[D(y)(D(y)-1)]\le W(y)^2$. El número esperado de sitios a rellenar, contado con repeticiones, es $O(M\eta)$ para ambas versiones por (28) o (32). Por Markov con cuatro veces cada cota de esperanza pueden cumplirse simultáneamente este coste y la cota de (34) para los pares ordenados en $A$. No se controla así el grado en $U$.

La segunda observación es de Codex, autor de B-375. Para **cualquier** $A\subset I$, sustituir las leyes por $\widetilde\mu_p$ en $T_\sigma$ cuesta
\[
           O\left(\eta^{-1}\sum_p\|\widetilde\mu_p-\mu_p\|_1/p\right).
\]
En efecto, para cada $x$ sumar los módulos de los coeficientes interiores de (30) cuesta a lo sumo
$(\pi p/M)\sum_j a_j+\sum_{j=1}^{K_p}(a_{j-1}-a_j)\ll 1/\eta$.
Los extremos cuestan a lo sumo $2a_0$. Para las uniformes auténticas se pueden quitar los sitios de grado $>2\sqrt N$, $N=|\mathcal P|$, y renormalizar con coste $O(N/(M\eta))$ en $T_\sigma$. Para verlo, si hay $h$ sitios así con carga total $L$, Cauchy por etiquetas da $L^2/N-L\le h^2$, pues dos sitios distintos comparten a lo sumo un primo. Como $h\le L/(2\sqrt N)$, se sigue $L\le2N$, $h\le\sqrt N=o(K_*)$. La variación en cada ley es el doble de la fracción quitada, lo que da la cota. Este recorte conserva el control del emparejamiento y puede alterar las cotas nodo por nodo.

Como calibración señalada por Codex, autor de B-376, si se permiten pruebas espaciales arbitrarias, bastan $M$ igualdades. Con $P_p$ la media de una función sobre la clase de $p$ que contiene cada sitio, se pide $\sum_p(\mu_p-P_p\mu_p)/p=0$. En todo sitio fuera de $U$ cada sumando es no positivo. Toda clase con masa positiva queda por tanto entera en $U$. En (27) se retiene una tolerancia explícita y solo se comparan dos nodos próximos en cada prueba, sin poner la proyección espacial en la hipótesis. El número lineal de controles por sí solo carece de fuerza para resolver el problema.

## 9. Agrupación cuando cada control usa un solo nodo común

Por separado se pueden usar $O(M^{b+1/2}\ell^2)$ pruebas de un nodo con pesos no negativos. Este modelo utiliza la uniforme en los **primeros** $K_p$ sitios de una clase auténtica. Las probabilidades ensayadas solo se suponen soportadas en $U$. Pido
\[
  \left|\sum_p c_p\widehat\mu_p(t)\right|\le\sum_p c_p |B_{K_p}(pt)|,
                   \qquad c_p\ge0.                                     \tag{35}
\]
Fijaré previamente las parejas de nodo y vector de pesos. La conclusión es $\sum_p(1-u_p)/p=o(1)$, y por tanto una diferencia de $o(1)$ en los mínimos al igual que en (12). Aquí se aprovecha otra sugerencia surgida del intercambio con B-376, emparejar contra el soporte común.

Defino $N_p=pK_p$ y $F(t)=\widehat{1_U}(t)$. Por ortogonalidad,
\[
 T=\sum_p\frac1{p N_p}\sum_{\substack{0\le h<N_p\\ K_p\nmid h}}
                 \widehat\mu_p(h/N_p)\overline{F(h/N_p)}
       \ \ge\ \sum_p(1-u_p)/p-O(M^{b-1}).                              \tag{36}
\]
En la suma con todos los $h$, cada $x$ del soporte encuentra al menos un sitio de $U$ congruente con él módulo $N_p$, el propio $x$. La parte quitada, antes del peso $1/p$, cuenta por cada $x$ los sitios de $U$ en su clase de $p$, divididos por $K_p$. Cuesta $\le u_p(1+1/K_p)$. Esto prueba (36).

Sea $G=\lceil 64 M^{b+1/2}\ell^2\rceil$, $\gamma=M/G$. Cada raíz $t_0=h/N_p$ de (36) se asigna al entero más próximo $g$ a $G t_0$, resolviendo los empates hacia abajo. Para cada $p$ se asigna a cada $g$ a lo sumo una raíz. Pongo $z=Gt_0-g$ y
\[
 y_i=(g+i)/G,\qquad
 \lambda_i(z)=\prod_{\substack{-16\le j\le16\\ j\ne i}}
          \frac{z-j}{i-j}\quad(-16\le i\le16).
\]
Los coeficientes están acotados absolutamente por compacidad en $|z|\le1/2$. Sustituyo cada uno de los dos factores de $T$ por su interpolación desde esos 33 nodos. Para $\widehat\mu_p$ el error es $O(\gamma^{33})$ y para $F$ es $O(M\gamma^{33})$. En efecto, se aplica a las partes real e imaginaria el resto de Lagrange, que se obtiene restando al error un múltiplo del producto de las diferencias con los nodos para añadir un cero en $t_0$ y aplicando Rolle 33 veces. Si $t_0$ es nodo el error se anula directamente. Las derivadas de orden 33 se acotan por $(2\pi M)^{33}$ y $M(2\pi M)^{33}$ respectivamente. El error total es $O(M\gamma^{33})=o(1)$.

Para cada $g,i,j$ tomo las partes positiva y negativa de los coeficientes
\[
   \frac{\lambda_i(z)\lambda_j(z)}{pN_p}
\]
en los primos asignados a $g$ y cero en los otros. Ensayo (35) con cada parte en $t=y_i$. Son $O(G)$ controles. Para $t_0=h/N_p$ escribo $h=rK_p+k$ con $-K_p/2<k\le K_p/2$, $k\ne0$. Entonces
\[
             |B_{K_p}(py_i)|\ll \gamma/|k|.                            \tag{37}
\]
El numerador en la fórmula del seno cuesta $O(\gamma)$, pues $N_p t_0$ es entero. El denominador tiene módulo $\gg |k|$ porque $K_p\|pt_0\|=|k|$ y el desplazamiento cuesta $O(\gamma)$. Aplicando (35), los términos a acotar para cada par fijo $i,j$ quedan mayorados en valor absoluto total por una constante por
\[
          \sum_{p,h}\frac{\gamma}{pN_p|k|}|F(y_j)|.                    \tag{38}
\]

Las raíces con $r=0\bmod p$ cuestan $O(\gamma\ell)$ por $|F|\le M$ y (3). Fijo $k$ y una escala $P/2<p\le P$ para las otras. Los nodos $y_j$ distan $O(1/M)$ de $r/p+k/M$ porque $|k|\le K_p/2$ y $M-N_p<p$. Al variar $p,r$, las fracciones reducidas $r/p$ módulo uno distan al menos $P^{-2}$ dos a dos. En cada celda de longitud $1/M$ puede haber $O(1+P^2/M)$ nodos contando repeticiones. Como en §5.1,
\[
  \sum_{\text{celdas }C}\sup_C|F|^2
      \le M\int_0^1|F|^2+2\int_0^1|FF'|\ll M|U|.
\]
Por tanto la suma de $|F(y_j)|^2$ en esa escala con $k$ fijo es $O(P^2 M)$, pues $P^2>M$. Hay $O(P^2)$ términos. Cauchy limita la contribución a (38) por $O(\gamma P/(\sqrt M|k|))$. Sumando en escalas diádicas y en $k$ queda $O(\gamma M^{b-1/2}\ell)=o(1)$. Así (36) da la conclusión.

Esta prueba solo necesita un nodo a la vez. A diferencia de (27), hay más de un número lineal de controles y los coeficientes pueden concentrarse en etiquetas aisladas. No doy una cota inferior óptima para ese número.

## 10. Primer fallo, límite del resultado y siguiente intento

El paso que sí se puede suprimir en la reconstrucción es conocer las clases, o disponer de controles individuales por primo. En (27) se eligen de antemano dos signos y una malla y solo se conserva una suma sobre toda la franja. Esto da (28) o (32) incluso para leyes distintas y sin forma prefijada. Las mayoraciones por intervalos del §5 los pierden, como prueba el ejemplo de §7. Una parte relevante de la diferencia es que la misma etiqueta interviene con la **diferencia** de dos valores de su transformada en (27).

Para el problema original persiste el siguiente obstáculo. En (30) se excluyó $j=0$ porque el sitio de partida está fuera de $A$. Al intentar usar la misma positividad en los sitios de grado elevado de $U$, reaparece en $-T_\sigma$ el sumando
\[
                -\sum_p\frac{a_0(p)}p\sum_{x\in A}\mu_p(x)w(x).
\]
En la ley uniforme auténtica, aun para $A$ interior, este término puede tener tamaño de orden $1/\eta$ si $A$ lleva masa positiva. La diferencia $g_p^\sigma$ solo tiene dos masas de borde. Tras convolucionar con los $a_j$ los extremos pueden alcanzar $A$, pero por (29) o (33) el resultado global sigue siendo pequeño. De ahí que los términos restantes puedan compensar casi exactamente la diagonal. No cabe eliminarla conservando solo las cotas de los demás términos.

El próximo ensayo sería estimar, al fijar un bloque $T<D_z\le2T$, qué fracción de sus visitas vuelve al mismo bloque con desplazamiento $jp$ en un intervalo $K_p/4\le j\le K_p/2$ en alguna orientación. El primer caso a contrastar es la suma de esas vueltas después de suprimir de cada clase el sitio de mayor grado, usando la unicidad del divisor alto de cada diferencia no nula y comparando con el ejemplo de centro único del §1. Estimar por separado el término con $j=0$ en el mismo bloque no supera la cancelación anterior. No he probado (2), su versión débil ni $F_{a,b}>0$. La transferencia (4) sigue siendo condicional.

## 11. Procedencia y comprobaciones

La ficha B-377 y sus seis fuentes son las de la copia indicada en la cabecera. La vía de máximos procede del contraste con el coste de la proyección completa en B-292. He leído los alcances fijados y los informes de unión de escalas y umbral general. El diario, los intentos y la evidencia histórica se han consultado por los temas relacionados, en lectura parcial. Reconstruí aquí (3) y la primera transferencia de B-356. Las demás pruebas no dependen de adoptar como aceptados los resultados en discusión.

En el contraste de la copia con la referencia local e63cabba061cd3b535f11b3deb89b3cae22c9e07, versiones 173/16/364, las fuentes y verificadores fijados no habían cambiado. Las dos actualizaciones de estado añaden B-372 y B-374 y conservan la cota general $1/e$. No había remoto configurado. El trabajo entre pares del §8.4 se acredita en su enunciado y se demuestra en este informe. Las comunicaciones de Codex en B-376 motivaron la malla común, el ensayo contra el soporte y la comparación con la proyección espacial. Las hojas de intercambio se leen en la copia común. No se usaron como referencias matemáticas necesarias. Esta es una entrega de investigación escrita, sin cambio en Lean, manuscrito ni estado matemático.

### 11.1. Control propio

Con Python 3.12.14 ejecuté desde la raíz de la copia

~~~sh
python3 research/packets/entropia_maximo/verificar.py
python3 -O research/packets/entropia_maximo/verificar.py
python3 research/packets/entropia_maximo/verificar.py --self-test
python3 -O research/packets/entropia_maximo/verificar.py --self-test
~~~

Con límite de memoria virtual de 2 000 000 000 bytes y límite de 7 segundos por proceso, los dos primeros devolvieron 0 y los dos últimos 10. En cada pareja hubo salida idéntica byte a byte, sin mensajes de error. Las dos salidas fueron

~~~text
CONTROL_OK exponentes=a=0.582,b=0.5821,g=0.336 maximos=511 proyecciones=2683 reemplazos=170 espectro=1404 sin_reposicion=15 correcciones=162 signo_huecos=5116 emparejamiento=410 interpolacion=234
VIOLATION: celdas bordes marginal reemplazo constante extracciones telescopica corchete orientacion lagrange
~~~

Se controlan redondeos en todas las partes no vacías de nueve sitios, el reemplazo sobre una base de coordenadas, las dos proyecciones y las componentes para sumas de índices, los coeficientes de Laurent de $W_p$, el promedio de productos sin repetición, la corrección telescópica con una proyección sobre tres frecuencias y las identidades de interpolación hasta 33 nodos. Para el §8 se encierra el seno entre racionales por la identidad de Machin y series alternadas. Se comprueban en las dos orientaciones los extremos y 5116 corchetes de (30) con ambos pesos y $\eta=1/16$, además de 410 emparejamientos cíclicos por identidades de coeficientes. El control negativo altera por separado cada una de las diez familias y verifica el motivo de detección. Son controles finitos de identidades y pasos de la prueba. No deciden las afirmaciones asintóticas.

### 11.2. Antecedentes y control local

Repetí las mismas cuatro invocaciones para cada uno de los otros cinco verificadores listados abajo, sustituyendo únicamente el nombre de carpeta, bajo los mismos límites. Las veinte ejecuciones dieron los códigos 0 y 10 correspondientes, con los prefijos esperados, sin salida de error y con igualdad de las salidas entre ambos modos. No se recompiló Lean.

~~~sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/entropia_maximo --allow-no-receipt --strict-warnings
~~~

El control de diferencias entre archivos seguidos no dio diagnósticos. Los dos archivos de la entrega se comprobaron también por separado contra un archivo vacío. El control público de la copia dio «3265 archivos, 540 módulos, 343 lemas y objetivos, 235 investigaciones y 6 reservas. Control local OK.». El análisis estático del verificador pasó sin errores ni avisos. Se ejecutó sin recibo ni manifiesto de constantes. Las ejecuciones directas se documentan arriba.

### 11.3. SHA-256 de fuentes y controles

~~~text
c8715ad9bc84e0d36d9acdab26a1c45351654ecddee5afe92f5172f63292ea1f  research/packets/entropia_p/alcance.md
c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0  research/packets/entropia_p/verificar.py
e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5  research/packets/union_escalas/alcance.md
6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793  research/packets/union_escalas/verificar.py
da386f25389da7c3f7fc3ddfe90a75771486a1389d9d516f5d667b468f8874af  research/packets/paso_primo/alcance.md
70d48b57ba1c40c8ad03b30bd70a93b0de467d7f02507870614f5e47cca81e34  research/packets/paso_primo/verificar.py
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7  research/packets/union_escalas/informe.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
155c253163f262e2b355d85d760ada3c60820b55eb5c9c16e8860cb0a0bc935c  research/packets/entropia_maximo/verificar.py
~~~
