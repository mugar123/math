# B-152 · Frecuencias comunes y masa residual en una parte de los cruces

Codex, estructura_filas, 26 de diciembre de 2026. Argumento de autor para revisión independiente. Las dos preguntas de Erdős 688 siguen abiertas.

**Resultado.** Si la pérdida es sublineal, una marca arbitraria de los puntos de cruce tiene prácticamente el mismo máximo de Fourier en las filas que en todo el intervalo, al sumar con los pesos correctos. Las frecuencias pueden elegirse por fila después de conocer la marca. Se obtiene incluso una comparación para **cada frecuencia**, con el máximo del error dentro de la suma sobre filas. El error es $O(\sqrt{W/N}+N^{-\eta})$ con $\eta>0$ explícito. Para una parte de los cruces de grado alto equilibrada globalmente frente a fases lineales, su masa residual determina la del conjunto entero, con un error controlado en §1. El §7 admite cualquier parte para pruebas que miden el índice de cada fila módulo su propio primo. Falta forzar una ventaja de detección en alguna parte de masa positiva.

**Hipótesis inicial y prueba de esfuerzo.** Una partición de las incidencias en filas disjuntas permite orientar sus marcas de manera independiente. En cambio, ante un núcleo común de alta multiplicidad, conjeturé que toda ventaja fija de las frecuencias locales sobre las globales fuerza pérdida lineal. El ensayo básico usa la marca $(-1)^x$. En una fila de paso primo impar tiene frecuencia $1/2$ en el índice, pero levantarla al intervalo como $1/(2p)$ puede borrar casi todo el coeficiente global. El §8 comprueba ese fallo. La refutación decisiva de la vía sería una familia densa de compatibilidades locales que exigiese levantamientos contradictorios en muchas filas. La regla de parada era excluirla y obtener una desigualdad cuantitativa del residual, o bien exhibirla.

## 1. Enunciado y efecto sobre la pérdida

Fijemos $0<u<v<1/2$. Sean $A,B$ conjuntos disjuntos de primos de $(N^u,N^v]$ con $A$ no vacío. En la aplicación se toman dos franjas completas de anchura fija con $1/e<u$. Se elige una clase arbitraria por primo, con representante $1\le b_p\le p$. Escribo $I_p$ para su indicadora en $[1,N]$, $t_p(x)=(x-b_p)/p$ en la fila, $D_A=\sum_{p\in A}I_p$, $s_A=\sum_{p\in A}1/p$, y análogamente para $B$. Sean
$$
 D=D_A+D_B,\qquad W=\sum_{x=1}^N(D(x)-1)_+,\qquad w=W/N,\qquad
 a_p=1/(p s_A).
$$
Uso $\mathbb E=N^{-1}\sum_{x=1}^N$, $e(y)=\exp(2\pi i y)$, $\mathbb T=\mathbb R/\mathbb Z$ y $\|\cdot\|$ para distancia al entero. Para **cualquier función común** $|F(x)|\le1$, definimos
$$
 M(\alpha)=\mathbb E D_A D_B F(x)e(-\alpha x),\qquad
 M_p(\beta)=\mathbb E I_p D_B F(x)e(-\beta t_p(x)).
$$
Las expresiones con $I_p$ se evalúan solo en la fila. Todos los máximos en frecuencia son sobre $\mathbb T$. El conjunto $\{\alpha:p\alpha=\beta\}$ tiene $p$ elementos. Los candidatos difieren entre sí en múltiplos de $1/p$, que solo alteran la fase constante en la fila.

**Teorema.** Sean $m=\min(u,1-2v)$, $a=m/16$, $k=\lceil v/a\rceil+2$, $\sigma=m/(128k)$ y $\eta=\sigma/2$. Uniformemente en las clases, las subfamilias y $F$,
$$
 \boxed{\quad \sum_{p\in A}\max_\beta
 \left|\, |M_p(\beta)|-a_p\max_{p\alpha=\beta}|M(\alpha)|\,\right|
 \ll_{u,v}\sqrt w+N^{-\eta}.\quad}                                      \tag{1}
$$
En particular
$$
 0\le \sum_{p\in A}\max_\beta |M_p(\beta)|-\max_\alpha |M(\alpha)|
 \ll_{u,v}\sqrt w+N^{-\eta}.
$$
La primera desigualdad se obtiene restringiendo una frecuencia global a todas las filas y usando el triángulo. La segunda usa (1) y $\sum_p a_p=1$. Al invertir las franjas se obtiene la misma comparación con las filas de $B$ si $B$ es no vacío.

**Reducción a un residual parcial.** Sean $T\ge2$, $H=\{x:D(x)>T\}$, $E\subset H$, $0<\lambda\le1$ y
$$
 \zeta=\max_\alpha|\mathbb E D_A D_B(1_E-\lambda1_H)e(-\alpha x)|.
$$
Es una condición sobre **posiciones con su multiplicidad de cruces**. Se puede seleccionar $E$ después de ver las clases. Sean $0\le\Psi_p(t)\le1$ pruebas comunes a todos los primos de $B$ en la fila de $p$. Supongamos que en esa fila
$$
 1-\Psi_p(t)=\sum_j c_{pj}e(-\beta_{pj}t),\qquad \sum_j|c_{pj}|\le L.
$$
Bastan sumas finitas, sin restricción sobre el número de frecuencias. Por ejemplo, $[1+\cos(2\pi\beta_p t+\gamma_p)]/2$ sirve con $L=1$. Definimos
$$
 C=\sum_{p\in A,x} I_p(x)\Psi_p(t_p(x)),\qquad
 R_J=\sum_{p\in A,x} I_p(x)D_B(x)1_J(x)(1-\Psi_p(t_p(x))),\qquad R=R_H.
$$
Al aplicar (1) a $F=1_E-\lambda1_H$ y abrir $1-\Psi_p$ se obtiene
$$
 \boxed{\quad |R_E-\lambda R|/N\le L\big[\zeta+O_{u,v}(\sqrt w+N^{-\eta})\big].\quad}        \tag{2}
$$
En particular se puede **mayorar** $R$ mediante $R_E$ y la condición global. Con el coste de [RowMass](../../../RowMass.lean) resulta
$$
 \lambda s_A s_B-\frac{\lambda s_B C+R_E}{N}-L\zeta
 \le \lambda\frac{T^2}{4(T-1)}w+
 O_{u,v}\big((1+L)(\sqrt w+N^{-\eta})\big).                              \tag{3}
$$
Para $T,L$ acotados, un margen positivo fijo a la izquierda implica $W\gg N$. Por ejemplo bastaría una parte $E$ con $\lambda=1/2$, $\zeta=o(1)$, $C\le(3/4)\sum_{p\in A}|I_p|$ y $R_E\le N s_A s_B/16$ en franjas completas. Aquí $|I_p|$ denota el número de posiciones de la fila. El margen es al menos $s_A s_B/16-o(1)$. El recuento de toda la masa por sí solo permite que la otra mitad escape enteramente al detector. No hay tal libertad en (2). El supuesto pendiente consiste en **captar con poco coste una parte equilibrada**, sin requerir de entrada una cota para el resto. Tomar $E=H$ y $\lambda=1$ recupera el problema del residual completo.

Por Mertens las masas de franjas completas $(N^{u_i},N^{v_i}]$ tienen límites positivos $\log(v_i/u_i)$ y las de toda subfamilia están acotadas en función de $u,v$. Para cortes tendentes a $1/e$, las dos franjas por encima de $1/e$ están disponibles eventualmente. Una cobertura tendría $N+W_{\rm total}\le (1+o(1))N$ por la suma de las longitudes de todas las clases, con error de redondeo $O(\pi(N))=o(N)$. Como $W\le W_{\rm total}$, una construcción uniforme del ejemplo anterior excluiría esas coberturas y mejoraría estrictamente el límite superior. No doy una construcción así.

## 2. Reconstrucción del antecedente y alcance de la ampliación

Para $d=j+l\le T$, $j,l$ naturales, vale $jl\le K(T)(d-1)_+$ con $K(T)=T^2/(4(T-1))$. Si ambos son positivos, $4jl\le d^2$ y
$$
 T^2(d-1)-d^2(T-1)=(T-d)(Td-T-d)\ge0.
$$
Los casos con cero son inmediatos. El teorema chino del resto da $\sum D_A D_B=N s_A s_B+O(|A||B|)$. En grado alto la masa no captada es $R$ y en grado bajo cuesta como máximo $K(T)W$. Para estimar la captada basta la versión lineal de [B-146, (13)](../medidafilas/informe.md), que reconstruyo aquí y usaré varias veces. No hace falta la parte de nilsecuencias del antecedente.

Para un intervalo de $J$ enteros, clases $r_q$ libres de primos $N^u<q\le N^v$ y una frecuencia $\theta$ común a los $q$,
$$
 \sum_q\left|\sum_t(1_{t\equiv r_q\bmod q}-1/q)e(\theta t)\right|
 \ll (J N^{-u}+N^v)\log(2N).                                           \tag{4}
$$
En un bloque $Q<q\le2Q$ se expande cada clase menos su media en los caracteres $h/q$, $1\le h<q$, de coeficientes de módulo $1/q$. Las frecuencias son distintas y distan al menos $1/(4Q^2)$ en el círculo. Ordenándolas por distancia a $-\theta$, la más próxima cuesta a lo sumo $J/Q$ y las siguientes juntas $O(Q\log(2Q))$ por la suma geométrica. Sumar los bloques da (4). Es la separación de [triples, §2](../../../concentracion/ronda5/triples.md).

En la fila de $p$, la clase de $q\ne p$ equivale exactamente a $t_p\equiv(b_q-b_p)p^{-1}\pmod q$. Hay $J=N/p+O(1)$ índices consecutivos. Sumando (4) en $p$, dividiendo por $N$ y admitiendo una frecuencia diferente por $p$, el error es $O_{u,v}(N^{-m}\log(2N))$. Abrir $\Psi_p$ cuesta a lo sumo $1+L$. Esto demuestra
$$
 N s_A s_B\le K(T)W+s_B C+R+O_{u,v}((1+L)N^{1-m}\log(2N)),
$$
absorbiendo el redondeo $|A||B|$. Multiplicar por $\lambda$ y usar (2) da (3).

Esta cuenta ya permite variar la fase por fila cuando **no** se marca el cruce. Una marca común arbitraria $F$ podría ocupar un conjunto minúsculo y correlacionar con las clases. La idea de [B-101, §1](../operadores/informe.md) es estimar el cuadrado de una suma centrada sobre los puntos múltiples. Allí se cubren máscaras periódicas cuyos períodos conjuntos permiten contar por el teorema chino. Aquí el producto de dos fases de fila puede tener frecuencia real arbitraria y media grande precisamente en la intersección. Los §§3–5 resuelven ese problema seleccionando simultáneamente las frecuencias del intervalo que representan a las de las filas.

## 3. De muchas compatibilidades a una frecuencia común

Fijemos una frecuencia $\beta_p\in\mathbb T$ por cada $p\in A$ y llamemos
$$
 \mathcal L_p=\{\alpha\in\mathbb T:p\alpha=\beta_p\},\qquad R_0=N^\sigma.
$$
Para $p\ne q$ llamamos compatibles a las filas si hay $\alpha\in\mathcal L_p$, $\alpha'\in\mathcal L_q$ con $\|\alpha-\alpha'\|\le R_0/N$. Esto equivale a
$$
 \|q\beta_p-p\beta_q\|\le R_0pq/N.                                      \tag{5}
$$
En efecto las $pq$ diferencias posibles forman una malla de paso $1/(pq)$, sin repeticiones por coprimalidad. Como $2 R_0pq<N$ hay a lo sumo una pareja compatible de levantamientos. Llamamos a estos dos valores los levantamientos usados por la arista $(p,q)$.

**Lema.** Dado cualquier conjunto dirigido de aristas compatibles de masa $\sum_{(p,q)}1/(pq)\ge N^{-\sigma}$, para $N$ suficientemente grande en función de $u,v$ hay $k$ filas distintas $p_i$ de un mismo bloque $P<p_i\le2P$ con vecinos comunes $q$ de masa $\sum_q1/q\gg_{u,v} N^{-k\sigma}$. Existe $\theta\in\mathbb T$ tal que, para **todas** las aristas de esas filas a esos vecinos, los dos levantamientos usados están a distancia $O_{u,v}(R_0/N)$ de $\theta$.

### 3.1. Elección de las filas y relaciones cortas

Hay un bloque diádico en el lado izquierdo con masa $\ell=\sum_{p\in A\cap(P,2P]}1/p\gg N^{-\sigma}/\log(2N)$ y grado medio ponderado $\gg N^{-\sigma}$. En efecto, el grado de $p$ es la suma de $1/q$ en sus vecinos y está acotado por $s_A\ll_{u,v}1$. Se descartan los bloques de grado medio menor que $N^{-\sigma}/(2s_A)$, perdiendo menos de la mitad de la masa de aristas, y se elige uno de los restantes por palomar. Tomamos independientemente $k$ filas con probabilidades $1/(p\ell)$ en ese bloque. La masa esperada de vecinos comunes es $\sum_q \rho_q^k/q$, con $\rho_q$ la probabilidad de ser vecino de una sola muestra. Por convexidad es $\gg N^{-k\sigma}$.

Pongo $U=\lfloor N^a\rfloor$, $H_0=\lceil N^{2a}\rceil$. Con coste de probabilidad $o(N^{-k\sigma})$ podemos exigir filas distintas y la propiedad siguiente. Para cada $0\le y<p_k$ habrá $h_y\in\mathbb Z^k$ con
$$
 h_y\cdot\mathbf p=y,\qquad |h_y|_\infty\ll_k H_0,\qquad \mathbf p=(p_1,\ldots,p_k).       \tag{6}
$$
Para probarlo, consideremos las $M=U^{k-1}\gg P$ sumas $\sum_{i<k} z_i p_i\bmod p_k$ con $0\le z_i<U$. Sumando sobre todas las tuplas del bloque, las colisiones ordenadas, incluida la diagonal, son
$$
 O_k(P^k M+P^{k-1}M^2).
$$
Para dos vectores distintos, fijar $p_k$ primo y todas las coordenadas salvo una con diferencia no nula determina la restante módulo $p_k$, pues $U<p_k$. Hay a lo sumo dos posibilidades en el bloque. Por Cauchy, en una tupla en que el conjunto $S$ de sumas tiene menos de $P N^{-a}$ elementos hay más de $M^2 N^a/P$ colisiones. Así hay $O_k(P^k N^{-a})$ tuplas malas, incluyendo las repeticiones de filas que cuestan $O_k(P^{k-1})$. Su probabilidad es $\ll_k N^{-a}\ell^{-k}=o(N^{-k\sigma})$ dado que $2k\sigma<a$. Como la masa de vecinos nunca supera $s_A$, se puede fijar una tupla buena que conserva la cota de masa anterior.

El conjunto $S-S$ genera $\mathbb Z/p_k\mathbb Z$ por primalidad y $|S|>1$. En un camino mínimo de cero a $y$ con pasos en $S-S$, las traslaciones de $S$ por dos vértices no consecutivos son disjuntas, pues una intersección permitiría acortar el camino. Considerando los vértices pares se necesitan $O(p_k/|S|)=O(N^a)$ pasos. Al sumar sus representantes se obtiene (6) en las primeras $k-1$ coordenadas módulo $p_k$. La última corrige la igualdad en enteros y es $O_k(H_0)$ por la comparabilidad de los $p_i$.

### 3.2. Eliminar un denominador pequeño

Usaremos lo siguiente. Si $Q\gg N^u$, $0<E_0\le N^{-m/2}$ y
$$
 \|q\xi\|\le E_0 \quad\text{para al menos } Q N^{-2k\sigma}
 \text{ primos distintos de }(Q,2Q],
$$
entonces $\|\xi\|\le E_0/Q$ para $N$ suficientemente grande.

Dos primos consecutivos de esa lista dan una diferencia $1\le d\le 2N^{2k\sigma}$ con $d\xi=b+\omega$, $b$ entero, $|\omega|\le2E_0$. Si $\omega\ne0$, al recorrer cada clase módulo $d$ el argumento se mueve con paso $\omega$ en un levantamiento real. Visita $O(1+Q|\omega|/d)$ intervalos de radio $E_0$ centrados en enteros, con $O(1+E_0/|\omega|)$ visitas en cada uno. En total el número de éxitos es
$$
 O(d+Q|\omega|+QE_0+dE_0/|\omega|).
$$
Los tres primeros términos son $o(Q N^{-2k\sigma})$. Por ello $|\omega|\ll d E_0 N^{2k\sigma}/Q$, válido también con $\omega=0$. En cualquier primo de la lista $\|qb/d\|\ll E_0 N^{2k\sigma}<1/d$, así que $d\mid qb$. Como $q>d$ es primo, $d\mid b$. Ahora $q|\omega|/d=o(1)$, luego $q|\omega|/d=\|q\xi\|\le E_0$. Este último paso quita totalmente el factor $N^{2k\sigma}$.

### 3.3. Resolver todas las congruencias con el mismo ángulo

Algún bloque $Q<q\le2Q$ contiene al menos $Q N^{-2k\sigma}$ vecinos comunes, por su masa total y el número $O(\log N)$ de bloques. Escribamos $\boldsymbol\beta=(\beta_{p_i})_{i\le k}$. Para todo vector entero $h$ con $h\cdot\mathbf p=0$ y $|h|_\infty\le C_k H_0$, (5) implica
$$
 \|q(h\cdot\boldsymbol\beta)\|\le E_0=4k C_k H_0 R_0 P Q/N \le N^{-m/2}
$$
en ese bloque. Elegimos $C_k$ fijo suficientemente grande para las combinaciones de (6) que siguen. La última desigualdad usa $2a+\sigma<m/2$. El §3.2 da, para todas esas relaciones,
$$
 \|h\cdot\boldsymbol\beta\|\le \delta_0=E_0/Q\ll_k H_0 R_0 P/N.             \tag{7}
$$

Fijemos un representante real $b$ de $\beta_{p_k}$ y definamos en $\mathbb Z/p_k\mathbb Z$
$$
 f_0(y)=h_y\cdot\boldsymbol\beta-yb/p_k\pmod1,\qquad 0\le y<p_k.
$$
El defecto $f_0(y)+f_0(z)-f_0(y+z)$ tiene distancia al entero $\le\delta_0$ por (7), aplicado a
$h_y+h_z-h_{(y+z)\bmod p_k}-\lfloor(y+z)/p_k\rfloor e_k$,
donde $e_k$ es el vector unitario. Sea $d(y,z)$ el representante real de ese defecto de módulo $\le\delta_0$. Se cumple
$$
 d(y,z)+d(y+z,t)=d(y,z+t)+d(z,t).
$$
La igualdad vale módulo uno y la diferencia de los dos lados tiene módulo $\le4\delta_0<1$. Promediar en $t$ da $d(y,z)=g(y)+g(z)-g(y+z)$ con $g(y)$ la media de $d(y,t)$. Así $f_0-g$ es un carácter $jy/p_k$ y, para $\theta=(b+j)/p_k$,
$$
 p_k\theta=\beta_{p_k}\pmod1,\qquad \|h_y\cdot\boldsymbol\beta-y\theta\|\le\delta_0.
$$

Fijemos $1\le t\le H_0$ y escribamos $t p_i=l p_k+y$, $0\le y<p_k$. La relación $t e_i-l e_k-h_y$ cumple (7), luego $\|t(\beta_{p_i}-p_i\theta)\|\le2\delta_0$. Si $\|t\xi\|\le b_0<1/3$ para $1\le t\le J$, se tiene $\|\xi\|\le b_0/J$ porque los representantes pequeños de dos múltiplos consecutivos difieren en el representante pequeño de $\xi$ (el error entero tiene módulo $\le3b_0$). Resulta
$$
 \|\beta_{p_i}-p_i\theta\|\le2\delta_0/H_0\ll_k R_0 P/N.                 \tag{8}
$$

Volvemos a **todos** los vecinos comunes $q$. Para $\xi_q=\beta_q-q\theta$, (5) y (8) dan $\|p_i\xi_q\|\ll_k R_0 P q/N$. Por (6) se sigue $\|y\xi_q\|\ll_k H_0 R_0 P q/N=o(1)$ para cada $0\le y<p_k$. El argumento de los múltiplos consecutivos da $\|\xi_q\|\ll_k H_0 R_0 q/N$. Ahora $p_k\|\xi_q\|=o(1)$, por lo que $\|p_k\xi_q\|=p_k\|\xi_q\|$ y la cota anterior para $p_k\xi_q$ mejora esto a $\|\xi_q\|\ll_k R_0 q/N$.

Cada $\mathcal L_{p_i}$ y cada $\mathcal L_q$ contiene así un levantamiento a distancia $O_k(R_0/N)$ de $\theta$. Su diferencia en cada arista coincide con la de los levantamientos usados. En efecto dos diferencias distintas distan al menos $1/(p_i q)\gg N^{-2v}$ y $(R_0/N)N^{2v}=o(1)$. Por la unicidad de la malla, los levantamientos mismos coinciden. Esto prueba el lema.

## 4. Elección simultánea de un levantamiento por fila

Primero damos una consecuencia de (4). Para toda frecuencia común $\alpha$,
$$
 \begin{aligned}
 \mathbb E\sum_{p\ne q\in A} I_p I_q e(\alpha x)
   &=\sum_{p\ne q\in A}\frac1{pq}\mathbb E e(\alpha x)+O_{u,v}(N^{-m}\log(2N)),\\
 \mathbb E D_A^2 e(\alpha x)
   &=\left(s_A+\sum_{p\ne q\in A}\frac1{pq}\right)\mathbb E e(\alpha x)+O_{u,v}(N^{-m}\log(2N)).
 \end{aligned}                                                         \tag{9}
$$
Se suman parejas ordenadas. Primero se sustituye $I_q$ por $1/q$ dentro de la fila de $p$ por (4) y §2. Luego se sustituye $I_p$ por $1/p$ aplicando (4) sobre el intervalo entero con pesos $s_A-1/p$ acotados. La diagonal se trata por esta última estimación. En particular $\mathbb E D_A^2\ll_{u,v}1$ y lo mismo vale para $B$.

Fijemos una función compleja $f$ con $\mathbb E|f|^2\le1$ y sea $M_f(\alpha)=\mathbb E D_A f(x)e(-\alpha x)$. Para toda elección de $\beta_p$ elegiremos $\alpha_p\in\mathcal L_p$ con estas propiedades.

1. Salvo aristas compatibles de masa $O_{u,v}(N^{-\sigma})$, ambos levantamientos usados son exactamente $\alpha_p,\alpha_q$.
2. Salvo filas de masa $\sum 1/p\ll_{u,v}N^{-\sigma}$, **todo** $\alpha\in\mathcal L_p$ con $|M_f(\alpha)|\ge N^{-\sigma}$ es $\alpha_p$.

Para ello pongamos $r=N^{2\sigma}/N$, $r'=N^{4\sigma}/N$. Llamemos populares a los puntos $\theta$ con
$$
 \sum_{q\in A:\ \operatorname{dist}(\theta,\mathcal L_q)\le r}1/q
 \ge N^{-2k\sigma}.
$$
El levantamiento usado en el extremo derecho de una arista es popular salvo en una familia de masa $<N^{-\sigma}$. De lo contrario el lema del §3 aplicado a las aristas infractoras daría vecinos comunes con masa $\gg N^{-k\sigma}$ cuyos levantamientos usados distan entre sí $O_{u,v}(R_0/N)<r$, contradicción. La inversión de los pares da la misma cota para el extremo izquierdo.

Los puntos populares se cubren con $O_{u,v}(N^{2k\sigma})$ bolas de radio $4r$. En efecto, dos centros populares separados más de $4r$ solo pueden compartir un primo en las sumas que los definen. Las dos aproximaciones en ese primo son distintas, luego la diferencia de centros está a distancia $\le2r$ de una fracción no nula módulo uno de denominador ese primo. Dos primos distintos darían fracciones separadas por al menos $N^{-2v}>4r$. Si se eligen $J$ centros separados más de $4r$, la unión de sus listas tiene masa al menos
$$
 J N^{-2k\sigma}-\binom J2 N^{-u}.
$$
Esto superaría $s_A$ al tomar $J=\lceil C_{u,v}N^{2k\sigma}\rceil$ con constante grande, pues $4k\sigma<u$. Basta elegir centros hasta que las bolas cubran.

Añadimos centros para cubrir $\{\theta:|M_f(\theta)|\ge N^{-\sigma}\}$ con bolas de radio $r'$. Si $\theta_1,\ldots,\theta_J$ de ese conjunto distan entre sí más de $r'$, la matriz de Gram de $D_A e(\theta_j x)$ en $L^2(\mathbb E)$ tiene diagonal acotada y términos fuera de la diagonal $O_{u,v}(N^{-4\sigma})$ por (9) y la suma geométrica. Por tanto
$$
 JN^{-2\sigma}\le\sum_{j=1}^J |M_f(\theta_j)|^2\ll_{u,v}1+JN^{-4\sigma}.
$$
La última desigualdad se obtiene por dualidad al expandir el cuadrado de una combinación lineal con suma de cuadrados de coeficientes uno. Bastan $O_{u,v}(N^{2\sigma})$ centros.

Consideremos la lista conjunta y el radio $5r'$. Las filas que tengan **dos levantamientos distintos** cerca de la lista tienen masa $\ll_{u,v}N^{4k\sigma-u}$. En efecto para cada par de centros puede haber a lo sumo un primo con esa propiedad, ahora usando $20r'<N^{-2v}$. Un centro solo tampoco admite dos levantamientos del mismo primo. Fuera de esas filas elegimos el levantamiento único si existe y en cualquier otro caso uno arbitrario. Se obtiene la propiedad 2 y, por popularidad en ambos extremos, la 1. Las aristas incidentes en una fila descartada $p$ cuestan en total a lo sumo $2s_A/p$ contando ambos sentidos.

## 5. Cancelación en los puntos múltiples

Probamos una forma que separa qué se usa de cada familia. Sea $\mathcal C$ cualquier conjunto que contenga $\{D_A\ge2\}$, y mantengamos $\mathbb E|f|^2\le1$, ahora con $f$ nula fuera de $\mathcal C$. Afirmo que
$$
 \sum_{p\in A}\max_\beta
 \left|\,|\mathbb E I_p f(x)e(-\beta t_p(x))|
            -a_p\max_{p\alpha=\beta}|M_f(\alpha)|\,\right|
 \ll_{u,v}\sqrt{\mathbb E1_{\mathcal C}D_A}+N^{-\sigma/2}.                 \tag{10}
$$

Tomamos $\beta_p$ arbitrarias, los levantamientos del §4 y, con $|c_p|\le1$,
$$
 h_p(x)=c_p e(-\alpha_p x),\qquad h_*(x)=\sum_{j\in A}a_j h_j(x),\qquad
 Z(x)=\sum_{p\in A} I_p(x)(h_p(x)-h_*(x)).
$$
El punto crucial es
$$
 \mathbb E1_{\mathcal C}|Z|^2\le4\mathbb E1_{\mathcal C}D_A+O_{u,v}(N^{-\sigma}).            \tag{11}
$$
La diagonal cuesta el primer término. En los términos cruzados se puede retirar $1_{\mathcal C}$ porque $I_pI_q$ se anula fuera. Probaremos que se puede sustituir simultáneamente $I_pI_q$ por $1/(pq)$ en la suma de esos términos con el error de (11). La suma resultante es no positiva, pues $\sum_p(h_p-h_*)/p=0$ y se ha quitado una diagonal no negativa.

Para una clase de módulo $d$ y una frecuencia $\xi$ tales que $\|\xi+l/d\|>R_0/N$ para $1\le l<d$, se tiene
$$
 \left|\mathbb E(1_{x\equiv b\bmod d}-1/d)e(\xi x)\right|
 \ll (dR_0)^{-1}+\log(2d)/N.                                            \tag{12}
$$
Al expandir en caracteres se cobra al más próximo por la hipótesis, y a los demás por la separación $1/d$. Sin hipótesis basta $2/d+1/N$.

* En $h_p\overline{h_q}$, $p\ne q$, se usa (12) con $d=pq$ y $\xi=\alpha_q-\alpha_p$. La malla de diferencias del §3 garantiza la hipótesis salvo en la masa excepcional de la propiedad 1. En efecto una traslación no nula dentro del radio correspondería a otra pareja de levantamientos. Sumando, el error es $O_{u,v}(R_0^{-1}+N^{2v-1}\log(2N)+N^{-\sigma})$.
* En $h_p\overline{h_*}$, para cada $p$ y cada sumando $a_j\overline{h_j}$ sustituimos primero $I_q$ por $1/q$ en la fila de $p$ mediante (4) con frecuencia $p(\alpha_j-\alpha_p)$. El coste agregado es $O_{u,v}(N^{-m}\log(2N))$ por $\sum a_j=1$. Queda sustituir $I_p$ por $1/p$ con peso $s_A-1/p$. Se usa (12) con $d=p$, $\xi=\alpha_j-\alpha_p$. Si $j=p$ la hipótesis es inmediata. Para $j\ne p$ cualquier traslación infractora también sería una infracción para $d=pj$. El coste excepcional, usando la cota trivial, es $\ll\sum_{\rm excepciones} (s_A-1/p)a_j/p\ll N^{-\sigma}$ por la propiedad 1. Los demás términos cuestan $O_{u,v}(R_0^{-1}+N^{v-1}\log(2N))$. Intercambiar $p,q$ y conjugar trata $h_*\overline{h_q}$.
* Para $|h_*|^2$ se usa (9) en cada frecuencia de la expansión, con suma de módulos de coeficientes $\le1$.

Esto prueba (11). Por Cauchy y elección de los $c_p$ para alinear los números complejos,
$$
 \sum_p|\mathbb E I_p f e(-\alpha_p x)-a_p M_f(\alpha_p)|
 \le\sup_{|c_p|\le1}|\mathbb E fZ|
 \ll_{u,v}\sqrt{\mathbb E1_{\mathcal C}D_A}+N^{-\sigma/2}.
$$
En la fila $e(-\alpha_p x)=e(-\alpha_p b_p)e(-\beta_p t_p(x))$. Al tomar módulos desaparece el primer factor. Reemplazar $|M_f(\alpha_p)|$ por el máximo entre los levantamientos cuesta, tras ponderar por $a_p$, a lo sumo $N^{-\sigma}$ en total fuera de la excepción 2. Para no dividir por una masa $s_A$ pequeña en la excepción, hay dos opciones. Si $s_A\ge N^{-\sigma}$, la masa excepcional más precisa del §4 cuesta $O_{u,v}(N^{4k\sigma-u+\sigma})$, pues $\max|M_f|\ll_{u,v}1$. Si $s_A<N^{-\sigma}$, ambos lados comparados en (10) tienen suma $O_{u,v}(N^{-\sigma/2})$ por $\mathbb E D_A^2\ll_{u,v}s_A+N^{-m}\log(2N)$ y Cauchy. Como se podían elegir las frecuencias arbitrariamente, incluso maximizando por fila, queda (10). Los máximos existen por continuidad, pues localmente los levantamientos son un número finito de ramas continuas.

Se aplica (10) con $\mathcal C=\{D\ge2\}$ y $f=1_{D_A>0}D_B F$ tras dividir por una constante de $u,v$ suficiente por (9) para $B$. En cada fila y en $D_A f$ la restricción $1_{D_A>0}$ es redundante. Como $\mathbb E1_{\mathcal C}D_A\le 2w$, resulta (1). Así se utiliza la misma marca para todas las incidencias de un punto. Una marca independiente por fila impediría aplicar Cauchy a una única función $f$.

## 6. Separación respecto de los recuentos sin marca

Presento un modelo donde (2) falla aunque las versiones **lineales sin marca** de (12) y (13) de B-146 valen con ahorro de potencia, incluso por pareja individual. Se conservan tamaños de clases y pares, unicidad de ternas y una misma marca para todas las incidencias de un punto. Se pierde la parametrización aritmética de las filas. Así se ve que hace falta información adicional como la que da el uso simultáneo de los pasos en §§3–5.

### 6.1. Recuentos del modelo

Uso la construcción de [campoTernas, §§1–2](../../../concentracion/ronda8/campoTernas.md). Rehago los datos necesarios. Para $q$ primo impar grande, $P=q^7$, $N=q^{19}$, los puntos son $(U,V,W',Y,Z)$ con $U,V,W'\in\mathbb F_q^6$, $U_6=0$, $Y,Z\in\mathbb F_q$. Sea $J$ una matriz alternante invertible de tamaño seis. La etiqueta $(t,u')$, $t\ne0$, $u'\in\mathbb F_q^6$, exige
$$
 U+tV+t^2W'=u',\qquad Y+tZ=(u')^t J W',
$$
donde el superíndice en $(u')^t$ significa transposición. La fila tiene $L_0=q^{12}$ puntos al elegir las primeras cinco coordenadas de $V$, las seis de $W'$ y $Z$. Dos parámetros $t\ne r$ fijan $U,V$ en función de $W'$, con coeficiente $tr$ en $U$, así que $U_6=0$ fija $W'_6$. Determinan $Y,Z$ y quedan $q^5=N/P^2$ puntos. Tres parámetros distintos determinan a lo sumo un punto por interpolación cuadrática. El mismo parámetro con etiquetas distintas da filas disjuntas.

Al sustituir la primera igualdad en la segunda se obtiene una ecuación lineal en $t$ con coeficientes $Y-U^tJW'$, $Z-V^tJW'$. Por ello el grado es $q-1$ en el conjunto $H_0'$ donde ambos se anulan, de tamaño $N/q^2$, y cero o uno fuera. Cada fila toca $H_0'$ en $q^{11}$ sitios al imponer el valor de $Z$. Hay $2(q-1)N/q^2$ huecos, contando las dos formas de que exactamente uno de los coeficientes se anule.

Reparamos las parejas del mismo parámetro añadiéndolas en huecos nuevos exclusivos, $q^5$ por pareja. Bastan $(q-1)\binom{q^6}{2}q^5<N/(2q)$ huecos. A cada etiqueta se quitan $(q^6-1)q^5$ sitios propios de grado uno para mantener su longitud. La pérdida total es ahora $O(N/q)$ y se conserva la unicidad de ternas. Elegimos dos conjuntos disjuntos de parámetros de tamaños $k_A=\lfloor c_A q\rfloor$, $k_B=\lfloor c_B q\rfloor$, con $c_A,c_B>0$ fijos y $c_A+c_B<1$, y conservamos todas sus etiquetas en $A,B$. La pérdida no aumenta y se pueden ajustar las masas límite a las de dos franjas reales. Se tiene $s_A=k_A/q$, $s_B=k_B/q$ contando $1/P$ por etiqueta. Todos los cruces entre estas dos familias están en $H_0'$, en número $N s_A s_B$, con $D_A=k_A$, $D_B=k_B$ allí. Para $T=2$ los puntos de grado alto son exactamente $H_0'$.

### 6.2. Una marca invisible globalmente y visible en cada fila

Elegimos una biyección uniforme de los puntos con $[1,N]$ y signos independientes equiprobables $F(x)=\pm1$ en $H_0'$, cero fuera. Para cada fila $i$ elegimos cualquier $\beta_i=l_i/P$ con $l_i$ coprimo con $P$. En su numeración propia $0\le t<L_0$ hacemos coincidir, para los puntos de $H_0'$, el signo $F$ con el de $\cos(2\pi\beta_i t)$. Se puede, pues cada signo ocupa $q^5(P\pm1)/2$ índices al recorrer $q^5$ períodos impares de longitud $P$. Se eligen inyecciones uniformes en los índices de cada signo y se completan uniformemente las posiciones libres. Estas numeraciones son independientes entre filas una vez fijados los signos y los puntos.

Existe una realización con las tres propiedades siguientes, simultáneas para frecuencias reales arbitrarias.

* Para cada pareja de etiquetas distintas, la media de $e(\alpha x)$ en su intersección difiere de la media en $[1,N]$ en $O(1/q)$.
* Para cada pareja orientada, la media de $e(\beta t)$ en los índices de su intersección difiere de la media en la fila en $O(1/q)$.
* $\max_\alpha|\mathbb E D_A D_B F e(-\alpha x)|\ll 1/q$.

En efecto, para muestras uniformes sin reemplazo de $b$ valores acotados por uno en módulo, el error de la suma frente a su esperanza supera $b/q$ con probabilidad $\le4\exp(-c b/q^2)$ para cierta constante absoluta $c>0$. Al revelar los elementos en orden, los incrementos de la esperanza condicionada de la suma real tienen media condicionada cero y módulo $\le2$ por intercambio de dos opciones. Su momento exponencial a parámetro $z$ está acotado por $\cosh(2z)\le\exp(2z^2)$ por convexidad. Iterar, aplicar Markov con $z$ proporcional a $1/q$ y separar ambos signos y partes real e imaginaria da la cota. El mismo argumento funciona para signos independientes con coeficientes de módulo $\le1$.

La primera propiedad usa $b=q^5$ y la tercera usa los $q^{17}$ signos de $H_0'$ y su peso constante. En cada pareja contenida en $H_0'$ hay $q^5(1/2+O(1/q))$ puntos de cada signo simultáneamente con probabilidad tendente a uno. Condicionados los signos, en una fila cada grupo de la pareja es una muestra sin reemplazo de los índices correspondientes a ese signo. Por tanto su mezcla reproduce la media de la fila salvo $O(1/q)$. Para una pareja reparada se muestrean los índices libres, cuya media difiere de la de la fila en $O(q^{11}/L_0)=O(1/q)$. Basta usar mallas de paso $\le1/(q^2N)$ en todas las frecuencias y extender por la cota $2\pi N$ de la derivada de un carácter en estos intervalos. Solo se suman polinómicamente muchas probabilidades de orden $\exp(-c' q^3)$ o menor. Esto demuestra la existencia.

Las dos primeras propiedades dan los análogos lineales sin marca mencionados por suma con las longitudes exactas. Sin embargo, para $E=\{F=1\}$, $\lambda=1/2$ y $\Psi_i=(1+\cos(2\pi\beta_i t))/2$, tenemos $\zeta=O(1/q)$, $L=1$, $C=Ns_A/2$. En cada pareja entre las dos familias la media de $F\cos(2\pi\beta_i t)$ es la de $|\cos(2\pi\beta_i t)|$. Es al menos la media del cuadrado, $1/2+O(1/q)$ por la segunda propiedad a frecuencia doble. Por tanto
$$
 \frac{R_E-\lambda R}{N}
 =\frac14\mathbb E D_A D_B F
   -\frac1{4N}\sum_{i\in A,\,x\in I_i}D_B F(x)\cos(2\pi\beta_i t_i(x))
 \le -s_A s_B/8+O(1/q).
$$
Aquí $x\in I_i$ significa pertenencia a la clase abstracta. Esto contradice la conclusión de (2) en el modelo, donde $\sqrt w=O(q^{-1/2})$. No hay contraejemplo entero. Aunque $P=N^{7/19}$ está entre $N^{1/e}$ y la raíz, las etiquetas no son primos distintos y los índices de dos filas en un punto común ya no proceden de $x=b_p+p t_p$. No se afirma que el modelo pase las pruebas nilpotentes generales de B-146.

Incluso la prueba de arcos del §7 con $\Psi_i=1_{\{\cos(2\pi l_i t/P)>0\}}$ coincide exactamente con $1_E$ en los puntos múltiples de grado alto. En el modelo $C/(Ns_A)=1/2+O(1/P)$ y $\mu(E)=s_A s_B/2+O(1/q)$ por la tercera propiedad a frecuencia cero, pero $R_E=0$. Se separa así también (14) del §7 de las hipótesis de conteo y uniformidad sin marca aquí verificadas.

### 6.3. Relación con las otras barreras

La [vía de ventanas](../global/ventanas.md) reduce la pérdida a máximos en conjuntos pequeños. Los [centros de consulta](../contraV/centros/ventanas.md) dejan pendientes muchas consultas simultáneas en posición general. La prueba presente no agrupa los residuos por centros, y la selección se hace sobre frecuencias, sin imponer forma a los residuos. Tampoco resuelve aquellos máximos. La [barrera de separación espectral](../armonicosp/informe.md) conserva frecuencias distintas y productos aproximados. En (5) y (12) se usa además que las diferencias forman la malla **exacta** de denominador $pq$. La comparación de §6.2 muestra por qué no bastaría hacer el cálculo sin marca y después recortar puntos a voluntad.

## 7. Una familia de pruebas que funciona en cualquier subconjunto

La hipótesis sobre $\zeta$ en §1 desaparece si las frecuencias del detector no se concentran al levantarlas. En particular se obtiene una condición necesaria expresada únicamente con las clases reales, los índices de las filas y arcos arbitrarios. En esta sección suponemos $s_A\ge c_0>0$ fijo y permitimos dependencia de las constantes en $u,v,c_0$. Escribo
$$
 \mu(J)=\mathbb E 1_J D_A D_B,\qquad
 I=[1,N]\cap\mathbb Z,\qquad \overline\Psi=C/\sum_{p\in A}|I_p|,\qquad
 \delta=\min(1,\sqrt w+N^{-\eta}).
$$

**Consecuencia aritmética.** Para cada $p\in A$ elíjase un entero $l_p$ no divisible por $p$ y un arco $J_p\subset\mathbb T$, incluso después de ver todas las clases. Para
$$
 \Psi_p(t)=1_{\{l_p t/p\bmod1\in J_p\}}
$$
se cumple, uniformemente en todas las elecciones,
$$
 \boxed{\quad \mathbb E D_B\left|\sum_{p\in A} I_p(\Psi_p(t_p)-\overline\Psi)\right|
 \ll \delta\log(2/\delta).\quad}                                          \tag{13}
$$
En particular, **para cualquier $E\subset I$**,
$$
 \left|R_E/N-(1-\overline\Psi)\mu(E)\right|\ll\delta\log(2/\delta).          \tag{14}
$$
Se permiten arcos con cualquier convención de extremos. Los módulos de las pruebas son los propios primos de las filas. El índice $t_p\bmod p$ distingue las clases módulo $p^2$ dentro de una clase módulo $p$. No hay una base común ni una codificación de los puntos prescrita de antemano.

Por ejemplo, fijemos $T\ge2$ y constantes $\epsilon,c>0$. Si se consiguiera elegir tales arcos y un conjunto $E\subset H$ con $\mu(E)\ge c$ y
$$
 R_E/N\le(1-\overline\Psi-\epsilon)\mu(E),
$$
se tendría $W\gg_{\epsilon,c}N$ aunque no se conozca el peso residual fuera de $E$. Si también $s_B$ está separado de cero, entonces $\mu(I)$ lo está por redondeo de pares. En ese caso, al elegir un punto con probabilidad proporcional a $D_A D_B$, **la fracción de sus etiquetas de $A$ que pasan la prueba** debe acercarse en media al coste relativo ordinario si $w=o(1)$. En efecto el primer miembro de (13) es $\mu(I)$ por la desviación media absoluta en esa probabilidad. La cota es uniforme para pruebas escogidas conjuntamente. No permite maximizar por separado en cada punto.

### 7.1. Frecuencias dispersas

Supongamos primero una representación finita
$$
 \Psi_p(t)=b'_p+\sum_j c_{pj}e(-\beta_{pj}t),\qquad 0\le b'_p\le1,\qquad
 \sum_j|c_{pj}|\le L,\qquad L\ge1.
$$
Basta que las pruebas sean reales y tomen valores en $[0,1]$. Definimos
$$
 \rho=\sup_{\theta\in\mathbb T}
 \sum_{p,j}\frac{a_p|c_{pj}|}{L}1_{\|\beta_{pj}-p\theta\|\le p/N}.
$$
Probaremos (13) con lado derecho $O(L(\delta+\sqrt\rho))$ en esta situación.

Para cualquier $|F|\le1$ usemos las notaciones del §1. Por (1) y triángulo,
$$
 \sum_{p,j}|c_{pj}|\,|M_p(\beta_{pj})|
 \le O(L\delta)+\sum_{p,j}a_p|c_{pj}|\,|M(\alpha_{pj})|,
$$
donde $\alpha_{pj}$ maximiza el coeficiente entre los levantamientos de $\beta_{pj}$. Si $\delta=1$ basta la cota trivial de la masa. Los pesos $u_{pj}=a_p|c_{pj}|/L$ suman a lo sumo uno y asignan masa $\le\rho$ a toda bola de radio $1/N$ en las frecuencias elegidas. Formemos $V(x)=\sum u_{pj} z_{pj} e(-\alpha_{pj}x)$ con $|z_{pj}|=1$ para alinear los coeficientes de $M$. Entonces
$$
 \left(\sum u_{pj}|M(\alpha_{pj})|\right)^2
 \le \mu(I)\mathbb E D_A D_B |V|^2
 \ll \mathbb E|V|^2+N^{-m}\log(2N).
$$
La última desigualdad se obtiene con (9) para el producto mixto, por el mismo argumento de (4) o restando las identidades para $D_A^2,D_B^2$ de la de $D^2$. Se usa que la suma de módulos de coeficientes de $|V|^2$ es $\le1$. Además
$$
 \mathbb E|V|^2\le\frac2N\sum_{x\in\mathbb Z}(1-|x|/(2N))_+ |V(x)|^2\ll\rho.
$$
Al expandir el miembro central el núcleo para una diferencia $\alpha$ es $N^{-2}|\sum_{h=0}^{2N-1}e(\alpha h)|^2\ll(1+N\|\alpha\|)^{-2}$. Se suman coronas de anchura $1/N$ y masa $O(\rho)$ alrededor de cada frecuencia. Esto prueba el control de los términos no constantes para toda marca $F$.

Para $b_*=\sum a_p b'_p$ se tiene
$$
 \mathbb E D_B\left|\sum I_p(b'_p-b_*)\right|\ll\delta.
$$
En efecto el integrando se anula fuera de $\{D\ge2\}$. Se aplica Cauchy con (9) para $B$ y el cálculo de (11) a constantes sobre ese conjunto. Los términos cruzados se sustituyen por sus medias directamente por el teorema chino, con error $O(N^{2v-1})$. Al tomar en la parte no constante como $F$ la fase que alinea la suma de cada punto se concluye
$$
 \mathbb E D_B\left|\sum I_p(\Psi_p(t_p)-b_*)\right|\ll L(\delta+\sqrt\rho).
$$
Para reemplazar $b_*$ por $\overline\Psi$ basta acotar $\mu(I)|b_*-\overline\Psi|$. La masa total captada dividida por $N$ vale $s_B C/N+O(LN^{-m}\log(2N))$ por (4), y $\mu(I)\overline\Psi=s_B C/N+O(N^{2v-1})$ por redondeo de pares y filas. La última estimación con $b_*$ da lo pedido, sin dividir por $\mu(I)$.

### 7.2. Dispersión automática de las frecuencias no nulas módulo el paso

Si para cada $p$ todas las $\beta_{pj}$ son fracciones no nulas módulo uno de denominador $p$, entonces
$$
 \rho\ll N^{-m/64}\log(2N).                                              \tag{15}
$$
Fijemos $\theta$. Una contribución obliga a $\|p^2\theta\|\le p^2/N$ pero también a $\|p\theta\|\ge 1/p-p/N$. Demostraré que para $\tau=m/64$ hay menos de $P N^{-\tau}$ primos así en cada bloque $P<p\le2P$ para $N$ grande. Sumando con los pesos se obtiene (15).

Usamos la parte inicial del §3.2 también para enteros ordinarios. Si en un intervalo de longitud $\le2P$ hay $\gg P N^{-b}$ valores de $r$ con $\|r\xi+\theta_0\|\le E_1$, $P N^{-2b}\to\infty$ y $E_1 N^b=o(1)$, existen
$$
 1\le d\ll N^b,\qquad \|d\xi\|\ll E_1 N^{2b}/P.
$$
En efecto la diferencia de dos sucesivos cuesta $\ll N^b$ y elimina $\theta_0$. El conteo por clases módulo esa diferencia admite el desplazamiento y da la cota antes de usar primalidad. También se admite error cero por la primera diferencia.

Supongamos que en un bloque hay $\ge P N^{-\tau}$ éxitos y pongamos $E_1=4P^2/N$. Por pares de éxitos distintos hay $\gg P N^{-2\tau}$ diferencias positivas $h$, cada una con $\gg P N^{-2\tau}$ valores de $p$ tales que $\|(2hp+h^2)\theta\|\le2E_1$. Esto se deduce descartando diferencias de multiplicidad inferior a una constante pequeña por $P N^{-2\tau}$ y usando que cada una tiene $O(P)$ representaciones. La regla lineal con $b=2\tau$ da $d_h\ll N^{2\tau}$ con $\|2d_h h\theta\|\ll E_1 N^{4\tau}/P$. Un mismo $d$ sirve en $\gg P N^{-4\tau}$ diferencias. Aplicando la regla en $h$ con $b=4\tau$ se obtiene
$$
 1\le D_0\ll N^{6\tau},\qquad |D_0\theta-C_0|\ll E_1 N^{12\tau}/P^2
 \ll N^{-1+12\tau}
$$
para algún entero $C_0$ y un representante real de $\theta$. Las condiciones de la regla se cumplen ya que $P\gg N^u$, $E_1\ll N^{-m}$ y $12\tau<m$.

Para cualquier primo de la lista hay un entero $l$ con $|p^2\theta-l|\le E_1$. Entonces $|p^2 C_0-D_0 l|\ll N^{-m+12\tau}+D_0 E_1=o(1)$, luego $D_0\mid p^2 C_0$. Como $p>D_0$, se tiene $D_0\mid C_0$. Así $p^2\|\theta\|=o(1)$, incompatible con $p\|p\theta\|\ge1-p^2/N$. Esto prueba la dispersión.

### 7.3. Arcos y error de aproximación

Si $\delta\ge1/2$ basta la cota trivial. En otro caso tomemos $K=\lceil\delta^{-2}\rceil$, de modo que $K\ll N^{2\eta}<N^u$. Convolucionamos $1_{J_p}$ en el círculo con el núcleo de Fejér
$$
 K^{-1}\left|\sum_{j=0}^{K-1}e(jt)\right|^2.
$$
La prueba alisada tiene valores en $[0,1]$, término constante en $[0,1]$ y frecuencias no constantes $j l_p/p$, $0<|j|<K$, todas no nulas módulo uno. La suma de módulos de coeficientes es $O(\log(2K))$ al integrar el carácter en el arco. Por §§7.1–7.2 el error en (13) para la prueba alisada es $O(\delta\log(2/\delta))$ ya que $\sqrt\rho\ll N^{-\eta}$.

Fuera de los entornos de radio $K^{-1/2}$ de los extremos del arco la aproximación cuesta $O(K^{-1/2})$ por la integral de la cola del núcleo, acotado por $1/(4K\|t\|^2)$ para $t$ no entero. Para los entornos, al recorrer $p$ índices consecutivos se obtiene una permutación de las fracciones módulo $p$. La proporción de borde en la fila es $O(K^{-1/2}+1/p+p^2/N)$. La masa de cruces en todos esos bordes, dividida por $N$, es $O(K^{-1/2}+N^{-m}\log^2(2N))$ por (4). En efecto la indicadora discreta de cada arco de borde en $\mathbb Z/p\mathbb Z$ tiene suma de módulos de coeficientes $O(\log(2p))$ por la suma geométrica, sin cambio al multiplicar por $l_p$. Esto controla tanto el cambio en la prueba como el de $\overline\Psi$, y demuestra (13). La desigualdad (14) resulta al restringir al conjunto $E$ y sumar.

## 8. Comprobaciones y relevo

**Siguiente ensayo.** Separar una tercera franja fija $C_0$ bajo la raíz y probar en (14) los conjuntos comunes $E_z=\{D>T,\ D_{C_0}\ge z\}$, con $z$ elegido por cuantiles del peso de cruces y ajustando los empates. En cada fila se puede buscar el mejor arco después de fijar $E_z$. Una ventaja media fija de esos arcos en una parte de masa positiva obligaría a pérdida lineal. La primera dificultad es explotar que una misma clase de $C_0$ interviene en muchas filas. La congruencia del índice de una fila módulo $p$ y un acierto de $q\in B$ ya tienen período $p^2q>N$ cuando $u>1/e$. La estimación sin marca de §2 solo controla el conjunto entero. Tampoco basta la mera existencia de una partición de masa mitad. Queda abierta la obtención de una ventaja en esos conjuntos u otros para toda asignación hipotética de pérdida pequeña.

**Base y alcance de la lectura.** Rama r19/estructura_filas. Base científica 7ff65d774f28912c4c6e4b8ff2681586bcd21b82 y copia 002aa3b4609c12f49996a02767f1ccf90d15a429, con el único cambio de reservas en el catálogo, versiones 2/1/3. Al cotejar la referencia local c52f5696845852e7e91940a22d07dd99a1cfc6e2, versiones 4/2/7, no cambian la ficha B-152 ni las fuentes empleadas. Se leyó la prueba de B-146 y el módulo RowMass, y se reconstruyeron sus pasos necesarios en §2. La comparación con el mapa y el diario fue selectiva. Se comprobó el alcance publicado en la referencia local de B-149, que estudia hipersuperficies de cifras. No se usa ese resultado ni la teoría externa de nilsecuencias. Las únicas entradas asintóticas externas para el paso al problema son el teorema de Mertens para primos y $\pi(N)=o(N)$. Sin remoto, sin ejecución de Lean ni verificación global. Las estimaciones asintóticas y la comparación probabilística requieren revisión independiente.

**Controles locales.** Desde la raíz de la copia, Python 3.12.14.

* Con «python3 -B research/packets/medidafilas/verificar.py» se obtuvo CONTROL_OK, 621 traslaciones y 1155 perfiles, código 0. Añadir «--self-test» dio VIOLATION: en la traslación de paso 5 y orden 2, código 10.
* Con «python3 research/packets/estructura_filas/verificar.py» se obtuvo «CONTROL_OK sistemas=108 aristas=1296 perfiles=3465 presupuestos=10395 max_residuo_firmado=5 arcos=8880 aciertos=13058 diferencias=13896», código 0. En 108 sistemas con tres filas de prueba de pasos 37, 41 y 43 se reconstruye el carácter corrigiendo los defectos en aritmética exacta y se comprueba la unicidad de los levantamientos en cuatro vecinos. Es un ensayo del álgebra de §3, sin simular el tamaño asintótico de la tupla. Los perfiles agotan las clases de 3, 5, 7 y 11 para $N=11,71,350$ y verifican el coste para $T=2,3,4$, el centrado cuadrático y la identidad del residual firmado. Se recorren también los arcos discretos, incluidos vacíos, completos y los que cruzan el cero para los seis primos impares hasta 17, y las condiciones aritméticas y diferencias de §7.2 sobre dos mallas de frecuencias. Se verifican identidades finitas, sin certificar las estimaciones en potencias de $N$.
* Con «python3 -BO research/packets/estructura_filas/verificar.py --self-test» se obtuvo «VIOLATION: levantamiento de paridad 3 70 2450/71», código 10. Se usa $A=\{3,5,7\}$, $B=\{11\}$, $N=2310$ y todas las clases cero. Para $F(x)=(-1)^x$ la amplitud local a $1/2$ en la primera fila vale 70 sin dividir por $N$. El coeficiente global a $1/2$ alcanza la masa total por el triángulo. El control negativo elige $1/(2p)$ en su lugar. Entonces los términos de las demás filas se cancelan por el período completo y el valor global ponderado por $a_3$ baja a $2450/71$. Se comprueba aquí la restricción de caracteres en un caso de igualdad exacta, no una infracción asintótica de (1).
* Pasaron «git diff --check» y «python3 tools/check_public.py» en la rama asignada. La copia contiene únicamente los dos ficheros nuevos de este paquete.

**Huellas SHA-256.**

~~~text
fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d  research/packets/medidafilas/informe.md
7bb24587977b768c951f149479fa98bce39dbd67427ed6dae0ef1d9924f73d93  research/packets/medidafilas/alcance.md
c81dc1a77b996c655462831db4fc883a9024deb9c228feea1679582cd8d792ee  RowMass.lean
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
1ba35ab7b58f5911b98ff84851cdb2c1d17272a392b9e492f9fabc442794e0c2  concentracion/ronda5/triples.md
4f876f0d1ce136a9ef495614646a279fa4772399e287202973b8d8b7b78f6814  research/packets/operadores/informe.md
26c7026529c20317217c448826b22d16bfda96d5ea36e091483788145d32c9ab  research/packets/global/ventanas.md
11d3219bb6d80a51118fc819aa503458ca036ba7591a2ceb605367ef4a8d3280  research/packets/contraV/centros/ventanas.md
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
3e81589ae685badca4e0e2bb90b257feb3e5159c94a6ec2dd353327e318a5109  research/packets/estructura_filas/verificar.py
~~~
