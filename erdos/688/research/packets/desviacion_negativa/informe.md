# B-375 · Cuánto cuesta detectar una fila deficiente con momentos de las visitas

Codex, producción `desviacion_negativa` del lote 294. 28 de diciembre de 2026 UTC. Base `4834047a9d6127af106e449a28f04b40070a92d3`, cabeza `740358332fa2ace269e9e1e510b9126ea64d8f9a` en `r20/desviacion_negativa`, versiones 170/16/361. Clave `ff00ec319adfc98e0f0912321532cd33024e9bcd43e8a9c4f6830ae965dd668f`.

**Resultado para el problema.** No he demostrado una pérdida de proporción fija. La cota general sigue en $1/e$. Obtuve las siguientes estimaciones incondicionales en las franjas de la ficha.

* La potencia óptima del grado de un polinomio que detecta solo la cola **inferior** de las visitas, contadas con multiplicidad, es $1/3$ en el cociente entre número de primos bajos y longitud de la fila. En el extremo superior de las franjas corresponde a $n^{0{,}001+o(1)}$. Se permiten momentos de órdenes pares e impares y coeficientes de ambos signos escogidos después de conocer las clases. La obstrucción se da incluso cuando **toda fila tiene ocupación al menos $\sigma/2$**, con $\sigma$ la masa límite de la banda baja.
* Se pueden localizar los picos mayores que la escala de la raíz cuadrada de ese cociente, con una cota de cuarta potencia para las excepciones. Basta descontar un sitio por fila, o corregir globalmente $O(n^{0{,}0015}/\sqrt{\log n})$ enteros. Salvo masa recíproca pequeña, cada fila afectada contiene exactamente un entero corregido. Tras esa corrección la potencia suficiente para la misma aproximación polinómica baja a $1/4$. La corrección conserva los sitios ocupados, incluso en las filas elegidas después.

* En la cola negativa, el §6 da una varianza asintótica en todos los módulos y la cota $O((m+1)^4 n^{0{,}008})$ para el número de clases con a lo sumo $m$ sitios ocupados, sumado sobre los primos altos con peso recíproco.

## 1. Pregunta, hipótesis y unidades

Uso $I=\{1,\ldots,n\}$ y dos bandas completas de primos
$$
 P=(n^u,n^v],\quad Q=(n^a,n^b],\qquad
 (u,v,a,b)=(368,369,633,634)/1000 .
$$
En cada $p\in P$ se escoge una sola clase $a_p$, sin restricción. Cuando se eligen clases altas, escribo $b_q$ para la de $q\in Q$. Sea $D_C$ el número de aciertos en un sitio de las clases de $C$, $U_C=1_{D_C>0}$ y $w_C=n^{-1}\sum_I(D_C-U_C)$. Abrevio $D=D_P$, $U=U_P$. Pongo
$$
 N=|P|,\quad K_q=n/q,\quad R_q=N/K_q,\quad
 T_q f(z)=K_q^{-1}\!\!\sum_{\substack{x\in I\\x\equiv z\bmod q}} f(x),
 \qquad V_q=T_qD,\quad L_q=T_q U .
$$
Se cuentan todos los $z\bmod q$, usando el representante de $1$ a $q$. En $z=q$ el primer sitio es $q$. El número de sitios es $K_q+O(1)$. Un primo bajo visita a lo sumo uno porque $pq>n$. Varios primos pueden visitar el mismo sitio. El coste relevante de las clases altas satisface
$$
 \sum_{q\in Q}\frac{L_q(b_q)}q
   =\frac1n\sum_I U D_Q\le w_{P\cup Q}.                                  \tag{1}
$$
La desigualdad se comprueba por sitio con $D=0$ y con $D\ge1$. En particular, para excluir $w_{P\cup Q}\to0$ importan los mínimos de $L_q$. Un mínimo pequeño de $L_q$ puede coexistir con un valor muy grande de $V_q$ en el mismo residuo.

Escribo $\lambda=\log n$ y $\sigma=\log(v/u)$. Uso
$$
 N\asymp n^v/\lambda,\qquad
 \sum_{n^\alpha<p\le n^\beta}\frac1p=\log(\beta/\alpha)+O_\alpha(1/\lambda)
 \quad (0<\alpha<\beta\le1\text{ fijos}).                               \tag{2}
$$
En efecto, $\prod_{m<p\le2m}p\mid\binom{2m}m\le4^m$, de donde $\sum_{p\le x}\log p=O(x)$ por suma diádica, y $\pi(x)\ll x/\log x$ separando en $\sqrt x$. Para el otro sentido, la valoración en cada primo de $\binom{2m}m$ es $\le\log(2m)/\log p$ por las diferencias de pisos en cada potencia. Así $(2m)^{\pi(2m)}\ge\binom{2m}m\ge4^m/(2m+1)$, suficiente por monotonía. En $\log(\lfloor x\rfloor!)$ las potencias $p^j$, $j\ge2$, cuestan $O(x)$ por convergencia de $\sum_{h\ge2}(\log h)/(h(h-1))$, y quitar los pisos en $j=1$ cuesta $O(x)$. Por la integral del logaritmo queda $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La sumación por partes contra $1/\log x$ da (2).

**Ensayo y falsación.** En [B-291, §8](../pendiente_alta/informe.md) se pueden introducir muchos picos que arruinan el cuarto momento ordinario. La primera hipótesis que ensayé fue que bastaría una combinación de momentos de grado fijo, con signos, para mayorar la parte negativa de $V_q-\sigma$ sin pagar esos picos. Hay que permitir anular el polinomio en las alturas observadas, cambiarlo según $q$ y retirar filas. También hay que probar de nuevo la estimación al descontar los aciertos coincidentes. En ese segundo intento adapté el argumento de [B-253, §§3–6](../copias_filas/informe.md) al máximo sobre todas las clases de cada primo alto. Busqué una contradicción en (1). El cierre parcial consiste en resolver la cuestión del grado con precisión de potencias, identificar las visitas que producen la obstrucción y determinar hasta dónde se consigue controlar el máximo una vez retiradas.

## 2. Enunciados precisos

Fijo $0<\delta<\Delta<\sigma$, constantes. Llamaré detector para una tabla de valores $W(z)\ge0$ a un polinomio real $F$ con las propiedades
$$
 F\ge0\text{ en }\mathbb R,\qquad F\ge1\text{ en }[0,\delta],\qquad
 F(W(z))\le2,\qquad
 W(z)\ge\Delta\ \Longrightarrow\ F(W(z))\le n^{-3}.                    \tag{3}
$$
La separación entre $\delta$ y $\Delta$ evita pedir una aproximación uniforme de un salto. Las dos últimas cotas solo se exigen sobre los datos. Así $\sum_z F(W(z))$ está entre $\#\{W\le\delta\}$ y $2\#\{W<\Delta\}+q n^{-3}$. El factor $q$ es esencial para controlar la existencia de una sola fila vacía. Un cambio afín de variable permite usar momentos centrados. También se permiten combinaciones de momentos factoriales del número de primos visitantes, pues $K_q V_q$ es ese número.

**A. Grado suficiente y obstrucción.** Para toda elección en $P$ y cada $q\in Q$ hay un detector para $V_q$ de grado $O_{\delta,\Delta}(R_q^{1/3}\lambda)$.

En sentido inverso, dada **cualquier** elección en $P$, se pueden cambiar clases de masa recíproca $O(\lambda^{-2})$ para que simultáneamente en **todo** $q\in Q$ valga lo siguiente. Para toda potencia de dos $M=1,2,4,\ldots$ con $M\le R_q/(2\lambda^{12})$, pongo $B_0=M\lceil\lambda^2\rceil$. Para todo conjunto $E_q$ de hasta $B_0/4$ residuos y todo polinomio real $F$ con
$$
 F(0)\ge1,\qquad \deg F\le (R_q/M)^{1/3}/(4\lambda^3),
$$
se cumple, en la elección modificada,
$$
 \sum_{\substack{z\notin E_q\\ V_q(z)\ge\Delta}}
        |F(V_q(z))|\ \ge\ B_0/6 .                                      \tag{4}
$$
La misma asignación admite todos los presupuestos de borrado indicados, desde el logarítmico hasta los de tamaño potencia. En particular falla (3) incluso si solo se busca coste total acotado en los valores $\ge\Delta$ y se exige positividad únicamente en ellos. Más generalmente, si se admiten valores negativos de masa total $e_q$ en esa suma, la suma **con signo** es al menos $B_0/6-2e_q$. Las desigualdades con grandes cancelaciones sin control de esa masa quedan fuera del resultado.

El cambio en cualquier $w_C$ que incluya las clases modificadas es $o(1)$, también dejando fijas las altas. Por tanto (4) se puede forzar conservando una hipotética pérdida decreciente. **No se presupone que exista tal sucesión.** Por separado, hay elecciones que cumplen (4) y $\min_{q,z}L_q(z)\ge \sigma/2$. En estas últimas el coste polinómico es espurio incluso si se preguntaba por la cola de $L_q$ por debajo de $\sigma/2$.

Como $R_q=n^{v-1}q\cdot\Theta(1/\lambda)$, las potencias de A con $M=1$ coinciden punto por punto. En particular, para toda $\eta>0$ pequeña, en la franja $n^{b-\eta}<q\le n^b$ de masa recíproca tendente a $\log(b/(b-\eta))$ el exponente inferior es al menos $0{,}001-\eta/3-o(1)$. Aquí se pide $\eta<b-a$.

**B. Picos después de descontar un sitio.** Para este enunciado defino $K_q,V_q,L_q$ igual que antes en **todos los módulos enteros** $n^a<q\le n^b$. Para toda elección en $P$ y todo $t\ge1000$,
$$
 \boxed{\quad
 \#\left\{(q,z):
    K_q V_q(z)-\max_{\substack{x\in I\\x\equiv z\bmod q}}D(x)
                   >t\sqrt{N K_q}\right\}
           \ll n^{0{,}372}/t^4.
 \quad}                                                               \tag{5}
$$
La cuenta incluye todos los residuos de cada módulo. En particular, en los primos de $Q$, salvo masa recíproca $O(n^{-0{,}261}/t^4)$, cualquier pico $V_q(z)>2t\sqrt{R_q}$ recibe más de la mitad de sus aciertos en un solo sitio. La selección de la clase alta es libre.

También se puede hacer un recorte **global** que conserva la ocupación. Sean
$$
 J=\left\lfloor\sqrt{N n^{1-b}}\right\rfloor,\quad
 H=\{x\in I:D(x)>J\},\quad
 D^\circ=D-(D-1)1_H,\qquad V_q^\circ=T_qD^\circ .
$$
Se tiene $|H|\le 2N/J\ll n^{0{,}0015}/\sqrt\lambda$, $U=1_{D^\circ>0}$ y, salvo $q\in Q$ de masa recíproca $O(n^{-0{,}630})$, a lo sumo un $x\in H$ en cada fila. Más aún, sin pedir separación, al reponer a lo sumo $J\le\sqrt{N K_q}$ aciertos del máximo en (5),
$$
 \#\{(q,z): V_q^\circ(z)>(t+1)\sqrt{R_q}\}\ll n^{0{,}372}/t^4 .
$$
En particular, salvo primos de masa $O(n^{-0{,}261})$, se obtiene un detector para $V_q^\circ$ de grado $O_{\delta,\Delta}(R_q^{1/4}\lambda)$. No afirmo que este último grado sea necesario. Para $L_q$ mismo, acotado por $1+1/K_q$, el argumento de aproximación da grado $O_{\delta,\Delta}(\lambda)$ sin excepciones. En ninguno de los dos casos la existencia del polinomio estima por sí sola el valor de su suma.

## 3. La cota superior del grado

### 3.1. Las etiquetas compartidas por dos filas

Fijo $q$ y escribo $K=K_q$, $R=R_q$. Para dos residuos distintos $z,z'$ que visita el mismo $p$, la diferencia de los sitios es $z-z'+hq$, de módulo estrictamente entre $0$ y $n$ y múltiplo de $p$. Hay a lo sumo $2K+1$ diferencias posibles y en cada una a lo sumo dos primos de $P$, puesto que $3u>1$. Las dos filas comparten a lo sumo $6K$ etiquetas.

En $m$ residuos distintos, sea $r_p$ el número de filas visitadas por $p$ y $I_0=\sum_p r_p$. Por Cauchy y la cuenta de parejas ordenadas,
$$
 I_0^2\le N\sum_p r_p^2\le N(I_0+6K m^2),\qquad
 \sum_{z\text{ elegido}} V_q(z)=I_0/K\le R+\sqrt{6R}\,m .               \tag{6}
$$
He usado que una misma etiqueta no visita dos veces una fila. Con $A=R^{2/3}$ se tiene $A>2\sqrt{6R}$ eventualmente porque $R\gg n^{u+a-1}/\lambda$. Aplicando (6) a los valores $>A$ quedan a lo sumo $2R/A$ de ellos. El tope trivial de todos los valores era $R$, que daría grado de orden $\sqrt R$ salvo logaritmos.

### 3.2. Aproximación unilateral y ceros adaptados

He aquí la construcción para cualquier tabla con valores en $[0,A]$ salvo $h$ valores $t_i>A$, con $A\ge 2\Delta$ y $h/A=o(1)$. Tomo $m=\lceil\sqrt{A/\Delta}\rceil$ y el polinomio de Chebyshev $C_m$ dado por $C_0=1$, $C_1=X$, $C_{j+1}=2X C_j-C_{j-1}$. Defino
$$
 z(x)=\frac{A+\Delta-2x}{A-\Delta},\qquad
 B(x)=\left(\frac{C_m(z(x))}{C_m(z(0))}\right)^2,\quad
 a_0=C_m(z(0))^{-2},\quad b_0=B(\delta).
$$
Por la recurrencia, $C_m(\cos\theta)=\cos(m\theta)$ y $C_m(\cosh y)=\cosh(my)$. Luego $0\le B\le1$ en $[0,A]$, $B\le a_0$ en $[\Delta,A]$ y $B\ge b_0$ en $[0,\delta]$. La diferencia $b_0-a_0$ tiene cota inferior positiva independiente de $A$. En efecto, para $r\ge0$,
$$
 1+m^2r\le C_m(1+r)\le \exp(m\sqrt{2r}) .
$$
La primera desigualdad sale de la serie de $\cosh(my)-1$ frente a $m^2(\cosh y-1)$ y la segunda de $y^2\le2(\cosh y-1)$. El numerador $C_m(z(\delta))$ supera o iguala $1+2(\Delta-\delta)/\Delta$ y el denominador está acotado.

Sea $S_r(y)$ la probabilidad de que $r$ Bernoulli independientes de parámetro $y$ sumen al menos $r(a_0+b_0)/2$, prolongada como polinomio por la fórmula binomial. Tomo $r=\lceil C_{\delta,\Delta}\lambda\rceil$. Uniformemente para $y\in[0,1]$ se tiene $S_r(y)\le n^{-4}$ si $y\le a_0$ y $S_r(y)\ge1-n^{-4}$ si $y\ge b_0$, con la constante suficientemente grande. Para verlo, si $X$ está centrada y $|X|\le1$, entonces $\mathbb E e^{\theta X}\le e^{\theta^2}$ para $|\theta|\le1$ por la serie exponencial. Se multiplica la cota y se aplica Markov con los dos signos de $\theta=(b_0-a_0)/4$. La monotonía de $S_r$ en $[0,1]$ se obtiene usando los mismos uniformes para todos los parámetros.

El detector es
$$
 F(x)=\left(\frac{S_r(B(x))}{S_r(b_0)}\right)^2
                  \prod_{i=1}^{h}\left(\frac{t_i-x}{t_i-\delta}\right)^2 .   \tag{7}
$$
El producto es $\ge1$ en $[0,\delta]$, $\le1$ en $[\delta,A]$, y $\le\exp(2\delta h/(A-\delta))=1+o(1)$ en $[0,A]$. Los valores que exceden $A$ son raíces. Esto da (3) con grado $O_{\delta,\Delta}(\sqrt A\,\lambda+h)$. Con los parámetros del §3.1, $h/A\le2R^{-1/3}$ y se obtiene la primera parte de A. La conclusión sobre $V_q^\circ$ en B se deduce tomando $A=1001\sqrt{R_q}$ y $h=0$ en los primos admitidos por (5). Para $L_q$ bastan $A=2$ y $h=0$.

## 4. La obstrucción en todos los primos altos

### 4.1. Interpolación en alturas cuadráticas

Si $m$ nodos positivos distintos tienen forma $t_j=c(j^2+\varepsilon_j)$ para $1\le j\le m$, $c>0$, $m\le n$ y $0\le\varepsilon_j\le j/\lambda^2$, todo polinomio de grado $<m$ satisface
$$
 F(0)=\sum_{j=1}^m w_j F(t_j),\qquad
 w_j=\prod_{k\ne j}\frac{t_k}{t_k-t_j},\qquad |w_j|\le3                  \tag{8}
$$
para $n$ grande, uniformemente en todo lo demás. La identidad resulta de interpolar por las bases que valen uno en un nodo y cero en los otros. Si todos los errores son cero, al factorizar $k^2-j^2$ se obtiene
$$
 w_j=(-1)^{j-1}\frac{2(m!)^2}{(m-j)!(m+j)!},
$$
de módulo a lo sumo dos. En el caso perturbado el cambio relativo de cada numerador es $\le1/(k\lambda^2)$ y el de cada denominador es $\le1/(|k-j|\lambda^2)$. En particular los denominadores siguen teniendo el mismo signo. El cambio de $\log |w_j|$ es $O((1+\log m)/\lambda^2)=o(1)$ por $|\log(1+y)|\le2|y|$ para $|y|\le1/2$. Esto prueba (8). Una progresión geométrica de alturas no daría el mismo grado por el coste de sus últimos nodos.

### 4.2. Elección de las etiquetas y de los centros

Parto de cualquier asignación. Divido $Q$ en bandas $(Y,2Y]$ con $Y=2^i n^a$, $i\ge0$ y $Y<n^b$, recortando la última. En cada banda de $Y$ pongo $K_Y=n/Y$ y recorro todas las potencias de dos $M\le N/(K_Y\lambda^{12})$. Esto incluye las requeridas en cada $q$ de la banda, porque $R_q\le 2N/K_Y$. Para cada pareja $(Y,M)$ uso
$$
 B_0=M\lceil\lambda^2\rceil,\quad A_0=\lambda^4,\qquad
 d=\left\lfloor (N/(M K_Y))^{1/3}/\lambda^3\right\rfloor .
$$
Tanto $K_Y$ como $d$ tienden a infinito uniformemente, ya que $d\ge\lfloor\lambda\rfloor$. Preparo $B_0$ bloques, cada uno con $d+1$ grupos de primos bajos. El grupo $j$ de cada bloque lleva
$$
 m_j=\lceil K_Y A_0 j^2\rceil,\qquad 1\le j\le d+1 ,
$$
primos distintos y propios. No se repite ningún primo en la construcción, tampoco entre bandas ni entre valores de $M$. El coste por pareja $(Y,M)$ es $O(B_0 K_Y A_0 d^3)=O(N/\lambda^3)$ etiquetas. Hay $O(\lambda^2)$ parejas, así que en total basta $O(N/\lambda)$. Se pueden tomar de $p>c_0 n^v$, con $c_0>0$ constante suficientemente pequeña, ya que las dos cotas de $\pi$ del §1 aseguran $\pi(c_0 n^v)\le N/2$ eventualmente. La masa cambiada es $O(N/(\lambda n^v))=O(\lambda^{-2})$ por (2). El exceso cambia a lo sumo en la suma de las longitudes de las clases antiguas y nuevas, dividida por $n$. Así la perturbación de $w_C$ es $O(\lambda^{-2})$ uniformemente incluso si hay otras clases fijas.

Cada grupo elige un entero $x_i$ uniforme entre $1$ y $\lfloor Y\rfloor$, con independencia entre todos los grupos. Aquí $i$ identifica el grupo entero, incluidos $Y,M$ y el bloque. Doy a todos sus primos la clase de $x_i$. Para los $q$ de la banda la fila de $x_i$ recibe en ese sitio exactamente una visita de cada primo del grupo. Con probabilidad $1-o(1)$, dentro de cada pareja $(Y,M)$ son distintos todos sus centros. De hecho $B_0(d+1)\ll N/K_Y\ll n^{0{,}003}$ por el tope de $M$. La suma de las probabilidades de coincidencia es $O(\lambda^2 n^{0{,}006-a})$. En ese suceso son distintos también como residuos de cada $q$ de la banda, para $M$ fijo.

Falta controlar las demás visitas en los nodos. Una cota por el número total de grupos arruinaría (8) cerca del primer nodo. Separo dos fuentes.

**Grupos de la misma pareja $(Y,M)$.** Fijo $q$ de la banda, un grupo $i$ de la pareja y su centro $x_i$. Para cada otro grupo $k$ de esa pareja, $Z_k$ es el número de sus visitas en la fila $x_i$ dividido por $K_q$, poniendo $Z_k=0$ si $x_k=x_i$. Son independientes bajo este condicionamiento. Si $x_k\ne x_i$, el primo de cada visita divide una diferencia no nula $x_i+jq-x_k$ de módulo $<n$. Hay a lo sumo $K_q+1$ diferencias y a lo sumo dos primos por diferencia, luego $0\le Z_k\le4$. Para cualquier primo del grupo, la probabilidad de acertar en un sitio dado de la fila es $\le1/p+1/\lfloor Y\rfloor\le2/p$ eventualmente. Así $\sum_{k\ne i}\mathbb E Z_k\ll\sum_{p\in P}1/p\ll1$. Por convexidad en $[0,4]$, $\exp(Z_k/4)\le 1+(e-1)Z_k/4$. Multiplicando y aplicando Markov,
$$
 \Pr\left(\sum_{k\ne i} Z_k>20\lambda\right)\ll n^{-5}.
$$
Se puede exigir la cota simultáneamente para todas las parejas $(q,i)$, menos de $n^2$. No se condicionó en la ausencia de coincidencias al usar independencia.

**Resto de la asignación.** Para la pareja $(Y,M)$ actual fijo todo lo de fuera de sus grupos, incluidas las elecciones de las demás parejas. Sea $D_0$ la contribución de ese resto. Para cada $q$ de la banda y cada centro,
$$
 \mathbb E_{x_i} T_qD_0(x_i)
 \le\frac{q}{\lfloor Y\rfloor}\frac1n\sum_I D_0\ll1 .
$$
Se usó que $1\le x_i\le\lfloor Y\rfloor<q\le2Y$. En un bloque, la probabilidad de que alguna de las desigualdades
$$
 T_qD_0(x_i)\le\lambda^2 j/3\qquad(1\le j\le d+1)
$$
falle es $O(\sum_{j\le d+1}1/(j\lambda^2))=O(1/\lambda)$. Los ensayos de bloques son independientes con el exterior fijado. Para cada $q$, fallan al menos $B_0/4$ bloques con probabilidad $\le 2^{B_0}(C/\lambda)^{B_0/4}=o(n^{-2})$. La cota uniforme se mantiene al descondicionar. Basta sumar sobre los $q$ y los $M$, sin independencia entre parejas.

Fijo una realización con los tres éxitos simultáneos. Para cada $q$ y cada $M$ admisible hay al menos $3B_0/4$ bloques buenos. En ellos,
$$
 V_q(x_i)=\frac{K_Y A_0}{K_q}(j^2+\varepsilon_j),\qquad
 0\le\varepsilon_j\le
 \frac{1/K_q+20\lambda+\lambda^2 j/3}{A_0}\le j/\lambda^2 .              \tag{9}
$$
Esto incluye el redondeo de $m_j$ y usa $K_q\le K_Y$. Todos los nodos están por encima de $\Delta$. Borrar $B_0/4$ residuos afecta a lo sumo a ese número de bloques, por la separación para $(Y,M)$ fijo. En cada uno de los al menos $B_0/2$ bloques intactos, (8) da $\sum |F(V_q(x_i))|\ge1/3$. Como $R_q\le2N/K_Y$, el grado de (4) es $\le d$. Queda probado (4).

### 4.3. Comprobación frente a la cola verdadera

Se puede elegir el resto inicial, antes de sortear los centros, de modo que **toda** fila tenga alta ocupación independientemente de los centros. Tomo en los primos que no se van a cambiar clases uniformes independientes. La probabilidad de cubrir un sitio es
$$
 1-\prod_{p\text{ fijo}}(1-1/p)=1-e^{-\sigma}+o(1)>\tfrac34\sigma
$$
eventualmente, por (2), la masa omitida y $0<\sigma<1/10$. En una fila de $q$, cambiar una clase altera en a lo sumo dos el número de sitios ocupados, porque $pq>n$. Al revelar las clases sucesivamente, los incrementos de la esperanza condicionada tienen media condicional cero y módulo $\le2$ por acoplamiento con los mismos valores futuros. Como en §3.2 sus exponenciales dan, para una desviación $\epsilon K_q$ con $\epsilon>0$ fija pequeña, probabilidad $\le2\exp(-c_\epsilon K_q^2/N)$ en los dos sentidos, tomando $\theta=\epsilon K_q/(8N)$ y usando $|\theta|\le1/2$. Aquí $K_q^2/N\gg n^{0{,}363}$ y hay menos de $n^2$ filas. Existe por tanto un resto fijo con ocupación normalizada $\ge\sigma/2$ en todas, usando también que hay $K_q+O(1)$ sitios. Es el argumento de exposición de [B-268, §7.1](../rectas_altas/informe.md), para la unión y con la cota de incrementos que basta aquí.

Añadir los grupos solo aumenta $L_q$. Cada grupo aporta en su propio nodo **como máximo $1/K_q$ de ocupación nueva**, aunque aporte $m_j/K_q$ a $V_q$. Sus alturas en (9) vienen del mismo entero. La construcción no refuta una estimación de la parte negativa de $L_q$ y no demuestra que esa parte sea grande para ninguna sucesión de pérdida decreciente.

## 5. Qué queda al descontar el sitio de mayor grado

### 5.1. Coste y separación del conjunto retirado

Sean $s_H=\sum_H D$ y $r_p$ el número de sitios de $H$ de la clase $a_p$. Dos sitios distintos de $I$ comparten a lo sumo dos primos bajos por $3u>1$. La cuenta por sitio usada por ejemplo en [B-281, §2](../tercero_recortado/informe.md) da
$$
 s_H^2/N-s_H\le \sum_p r_p(r_p-1)\le 2|H|^2\le 2s_H^2/J^2 .
$$
Como $J^2\ge4N$ eventualmente, $s_H\le2N$ y $|H|\le2N/J$. El conjunto se elige con $P$ solamente. Cada diferencia no nula de dos sitios en $H$ es divisible por a lo sumo un $q\in Q$ porque $2a>1$. La masa recíproca de primos con dos sitios en una fila es por tanto $\ll n^{-a}(N/J)^2\ll n^{-0{,}630}$.

En particular el término $T_q1_H$ es $\le |H|/K_q=o(1)$ aun en los primos excepcionales. En $D^\circ$ se ha conservado exactamente un acierto por cada sitio de $H$. Para (5) hace falta controlar también la suma de las multiplicidades restantes en **todas** las filas.

### 5.2. Criba de listas de residuos

En una banda $(Y,2Y]$, para conjuntos cualesquiera $C_p\subseteq\mathbf F_p$ pongo
$$
 \mu=\sum_{p\in P}|C_p|/p,\qquad
 A(q)=\sum_{p\in P}1_{q\bmod p\in C_p}.
$$
Se tiene, sumando sobre **todos los enteros** $q$ de la banda,
$$
 \sum_{Y<q\le2Y}|A(q)-\mu|^2\ll (Y+n^{2v})\mu.                         \tag{10}
$$
Para recordarlo, escribo $e(x)=\exp(2\pi i x)$. Las fracciones $h/p$, $1\le h<p$, distan en el círculo al menos $n^{-2v}$. Si $f(\theta)=\sum_{Y<q\le2Y} c_q e(q\theta)$, el valor de $|f|^2$ en cada fracción está acotado por su media en el arco centrado de longitud $n^{-2v}$ más la integral allí de $2|f f'|$. Los interiores son disjuntos. Por ortogonalidad y Cauchy la suma es $\le(n^{2v}+8\pi Y)\sum|c_q|^2$. Esta es la prueba de muestreo de [B-284, §2](../ley_opciones/informe.md). Por dualidad de la matriz, la misma cota para el cuadrado de la norma vale al sintetizar en $q$. En $1_{C_p}-|C_p|/p$ el coeficiente constante se anula y la suma de cuadrados de los demás es $\le |C_p|/p$ por ortogonalidad con la media en $\mathbf F_p$. Se obtiene (10).

### 5.3. Las filas que superan la raíz cuadrada

Para (5) permito cualquier entero $n^a<q\le n^b$ y todo $z\bmod q$. Escribo
$$
 B_q(z)=\sum_{x\in I,\ x\equiv z\bmod q}D(x)
          -\max_{x\in I,\ x\equiv z\bmod q}D(x).
$$
Fijo una banda $(Y,2Y]$ y escribo
$$
 k=\lceil n/Y\rceil,\quad B=\sqrt{Nk},\quad k/4\le K_q\le k .
$$
Sea $t\ge1000$. Uso **todas** las filas con $B_q(z)>t\sqrt{N K_q}$. Si $q$ es divisible por algún primo de $P$, suprimo ese primo en esa fila. Hay a lo sumo uno porque $2u>b$, y cuesta a lo sumo $K_q+1\le 2k$ aciertos. Conservo todas las marcas restantes $(p,i)$ dadas por sitios $z+iq\in I$, $1\le z\le q$, $0\le i<k$, con visita del primo $p$. Cada $p$ tiene a lo sumo una marca porque $p>K_q$ y $p\nmid q$. La cantidad $m_{qz}$ de marcas cumple
$$
 N\ge m_{qz}\ge m_{qz}-\max_i\#\{\text{marcas en }i\}
              >tB/2-2k\ge tB/3.                                       \tag{11}
$$
En particular, si hay alguna fila, $t\le3B/k$. Además, para $q$ fijo hay
$$
                 O\left(\frac{B}{tk}\right)
$$
filas elegidas. Basta (6) con los primos que no dividen a $q$ y el umbral $tB/3$ para el número de visitas. En detalle, si hay $m$ filas el número de aciertos entre todas es $\le N+\sqrt{6Nk}\,m$, y por (11) excede $tBm/3$.

El argumento de dos tramos de traslaciones de [B-301, §2.1](../diagonal_fija/informe.md) comprime el grado del polinomio auxiliar de B-253 y divide por $k$ el número de excepciones al quitar el máximo común divisor. El paso nuevo aquí es usar la raíz en cada dirección para formar listas simultáneas $C_p$ en (10). Si un factor da una recta entera de raíces módulo muchos primos, basta cargar **un solo sitio** de la fila. Esto exige comprobar cuáles de los factores pueden anularse en la copia elegida.

### 5.4. La primera relación

Pongo $\ell=\lceil128B/t\rceil$. Entonces $40k\le\ell\le129 B/t$. Uso los $2k-1$ puntos por fila
$$
 (X,Y')=(q,z+s q),\quad 0\le s\le 2k-2.
$$
Son todos distintos y tienen coordenadas $\le n^2$ eventualmente. Cada marca de índice $i$ y primo $p$ da una recta
$$
 Y'+\tau X\equiv a_p\bmod p,\qquad \tau=i-s,\qquad -2k<\tau<k .          \tag{12}
$$
Existe un polinomio racional no nulo $G$ de grado total $\le\ell$ que se anula en todos los puntos. En efecto, de no existir, para $M=(\ell+1)(\ell+2)/2$ se podrían extraer $M$ puntos con determinante entero $\mathcal D\ne0$ de evaluación en los monomios de grado $\le\ell$. Se cumple $M\le n$ para $n$ grande, pues $Nk\ll n^{0{,}736}$, de modo que
$$
 \log_n|\mathcal D|/M\le2\ell+1\le3\ell .
$$
Si $v_p$ puntos extraídos llevan la marca de $p$, sus filas módulo $p$ tienen rango $\le 3k(\ell+1)$ por (12) y sustitución en cada recta. El defecto de rango total es al menos $v_p-3k(\ell+1)$. Si el rango es $r_p$, se resta de cada fila fuera de una base una combinación entera de las de la base que la reproduzca módulo $p$. Así $p^{M-r_p}$ divide al determinante. Multiplicando sobre primos distintos y usando (11),
$$
 \log_n|\mathcal D|/M
 \ge u\left(\frac{\sum_p v_p}{M}-\frac{3Nk(\ell+1)}{M}\right)
 >u\left(tB/3-6Nk/(\ell+2)\right)>3\ell .
$$
En el último paso basta $u(1/3-6/128)t^2>3\cdot129$. Es la contradicción buscada.

### 5.5. Cobrar las excepciones por grupos de $k$ puntos

Sea $T^jG(X,Y')=G(X,Y'+jX)$ y sea $G_*$ el máximo común divisor sobre $\mathbb Q$ de los $T^jG$, $0\le j<k$. Para cada fila, los $k$ puntos
$$
 (q,z+hq),\qquad 0\le h<k
$$
anulan todos los $T^jG$, pues $h+j\le2k-2$. Entre todos estos puntos hay a lo sumo $\ell^2$ que no anulan $G_*$.

Para justificar la última afirmación, en esos puntos se anulan todos los cocientes $Q_j=T^jG/G_*$. Si $Q_0$ es constante no hay tales puntos. De lo contrario tomo una combinación $\sum_j c^j Q_j$ coprima con $Q_0$. Cada factor irreducible de $Q_0$ deja algún $Q_j$ no nulo en el cociente por ese factor y excluye solo finitos enteros $c$. Dos polinomios coprimos de grados positivos $r,s$ tienen a lo sumo $rs$ puntos racionales comunes. En efecto, para $rs+1$ puntos supuestos cambiar $X$ por $X+c'Y'$ en las coordenadas separaría sus abscisas y haría constantes no nulos los coeficientes líderes en $Y'$, evitando finitos $c'$. El determinante del mapa $(U_1,U_2)\mapsto U_1 f+U_2 g$ en grados en $Y'$ menores que $s,r$ no es cero por coprimalidad sobre el cuerpo de funciones de la nueva abscisa. Esto último sigue al quitar contenidos, por el lema de Gauss. El determinante se anula en cada abscisa con raíz común porque allí la imagen se anula en esa raíz. Su grado no supera $rs$, pues en la fila $i$ y columna $(Y')^j f$ el grado es $\le r+j-i$ si la entrada es no nula, y análogamente para $g$. En cada término las cotas suman $2rs+\binom s2+\binom r2-\binom{r+s}2=rs$. Una constante no nula no da puntos comunes. Esto reconstruye la cuenta de Bézout usada en B-253.

Por tanto las filas sin **ningún** punto que anule $G_*$ son a lo sumo $\ell^2/k$. Las que anulan un factor de $G_*$ dependiente solo de $X$ tienen a lo sumo $\ell$ abscisas posibles y en cada una hay a lo sumo $O(B/(tk))$ filas por §5.3. En total se retiran
$$
       O(\ell^2/k+\ell B/(tk))=O(N/t^2)                                  \tag{13}
$$
filas. Es aquí donde importa cobrar los $k$ puntos distintos de una fila descartada. Para cada fila restante fijo uno de los valores $h$ que sirve.

### 5.6. Una sola copia por fila y altura controlada

Agrupo los factores irreducibles distintos de $G$ dependientes de $Y'$ en órbitas por $T$, salvo escala racional. Cada órbita es libre. Si $T^j f=\mu f$ y el grado en $Y'$ es $m>0$, el coeficiente superior da $\mu=1$ y el siguiente da $mjX f_m(X)=0$, con $f_m$ el coeficiente superior. Luego $j=0$. Para cada representante $f$ pongo
$$
 A_f=\{i\in\mathbb Z:T^i f\mid G\},\qquad
 \sum_f |A_f|\deg f\le\ell.
$$
Si $T^i f\mid G_*$, entonces $[i-k+1,i]\cap\mathbb Z\subset A_f$. La implicación se exige solo para factores **del máximo común divisor**, como precisa el [dictamen sobre B-253, §2](../../reviews/lectura_copias/informe.md).

Por cada $f$ elijo una clase de ocupación mínima en $A_f$ módulo $k$. El producto $F_0$ de los factores de $G$ así escogidos, sin repetirlos, tiene grado $d\le\ell/k$. En el punto de índice $h$ retenido se anula algún $T^i f\mid G_*$. Sea $i-j$ el índice de la clase elegida entre $i-k+1$ e $i$. Entonces $T^{i-j} f$ se anula en $(q,z+(h+j)q)$. Así $F_0$ se anula en una copia que elijo por fila. Si no quedan filas ya basta (13). En otro caso $d\ge1$.

En los monomios de grado $\le2d$ hay $M'=(2d+1)(2d+2)/2\le n$ columnas. El núcleo de evaluación en las copias elegidas contiene los múltiplos de $F_0$ por los monomios de grado $\le d$, linealmente independientes. El rango $r$ verifica $r/(M'-r)\le3d/(d+2)<3$. Pongo $L=n^{20d}$. Los polinomios con coeficientes enteros entre $0$ y $L$ dan en $r$ filas independientes a lo sumo
$$
 (2M' L n^{4d}+1)^r\le ((L+1)n^{6d})^r<(L+1)^{M'}
$$
listas de valores. Restando dos se obtiene un polinomio entero no nulo $F$ de altura $\le L$ y grado $1\le D_0\le2d$ que se anula en todas las copias retenidas, por linealidad racional. No se necesita que contenga a $F_0$ como factor.

### 5.7. Una sola dirección puede cobrar una fila completa

Para cada entero $-2k<\tau<k$ formo el polinomio
$$
 F(X,T-\tau X)=\sum_{i=0}^{D_0} c_i(T)X^i .
$$
Los $c_i$ dependen de $\tau$. Sea $g_\tau(T)$ su máximo común divisor sobre $\mathbb Q[T]$, tomado entero primitivo, y escribo
$$
 h_i(T)=c_i(T)/g_\tau(T),\qquad
 R_\tau(X,Y')=\sum_i h_i(Y'+\tau X)X^i .
$$
Son polinomios enteros por el lema de Gauss y
$$
 F(X,Y')=g_\tau(Y'+\tau X)\,R_\tau(X,Y').
$$
Fijada una copia seleccionada $(q,y)$ donde $F(q,y)=0$, hay a lo sumo **una** dirección $\tau$ con $R_\tau(q,y)\ne0$. En efecto, dos factores $g_\tau(Y'+\tau X)$ y $g_{\tau'}(Y'+\tau'X)$ con $\tau\ne\tau'$ son coprimos. Se ve usando sus dos argumentos como coordenadas lineales independientes. Así el segundo factor divide a $R_\tau$. Si $R_\tau(q,y)\ne0$, el segundo factor no se anula y se fuerza $R_{\tau'}(q,y)=0$. Una dirección fija determina a lo sumo un sitio de la fila por (12). Puedo perder todas sus marcas por (11).

Para cada $p\in P$ defino $C_p$ como la unión, sobre las $-2k<\tau<k$, de las raíces módulo $p$ de
$$
                 \sum_i h_i(a_p)X^i \pmod p ,
$$
**omitiendo** cada polinomio que se reduce al polinomio cero. Luego $|C_p|\le 3kD_0\le6\ell$. En las direcciones con $R_\tau(q,y)=0$, (12) hace a $q\bmod p$ una de esas raíces, salvo si el polinomio se omitió. Estimo ahora las omisiones para una fila fija.

El coeficiente $c_{D_0}=F_{D_0}(1,-\tau)=Z_\tau$ es una constante, donde $F_{D_0}$ es la parte de grado máximo. El polinomio en $\tau$ es no nulo.

* Si $Z_\tau\ne0$, $g_\tau$ es una unidad y la omisión requiere $p\mid Z_\tau$. Como $|Z_\tau|\le(2d+1)n^{20d}(2k)^{2d}\le n^{24d}$, esto cuesta a lo sumo $24d/u<66d$ primos en la dirección.
* Hay a lo sumo $2d$ direcciones con $Z_\tau=0$. En cada una hay $O(d^3)$ primos en que los $h_i$ tienen una raíz común módulo $p$, aunque la raíz cambie con $p$.

Para justificar la segunda cota, los $c_i$ tienen altura $\le n^{O(d)}$ por expansión. Cada $h_i$ tiene altura $\le n^{O(d^2)}$. Si $c_i\ne0$, el coeficiente principal de $h_i$ divide al de $c_i$, y todas las raíces tienen módulo a lo sumo uno más la altura de $c_i$, por suma geométrica. Basta expandir el producto de a lo sumo $2d$ factores. Tomo un $h_i$ no nulo. Si es constante, sus divisores primos de $P$ ya dan la cota. En otro caso elijo $\sum_j c^j h_j$ coprimo con él, con $0\le c\le D_0^2$ entero. Como los $h_j$ no tienen factor común, cada factor irreducible del primero excluye a lo sumo $D_0$ valores de $c$ y hay a lo sumo $D_0$ factores. La altura de la combinación sigue siendo $\le n^{O(d^2)}$. El determinante de Sylvester de ambos es un entero no nulo de módulo $\le n^{O(d^3)}$ por el tamaño $O(d)$ de la matriz. Toda raíz común módulo $p$ lo anula módulo $p$, pues la evaluación en la raíz anula la imagen del mapa del §5.5, incluso si cae un grado. Si la combinación es constante no nula basta mirar sus divisores. Como $p>n^u$, en todos los casos hay $O(d^3)$ primos.

Por tanto el total de marcas perdidas por omisión en cada fila es
$$
       \le 198dk+O(d^4)\le 200\ell\le tB/12
$$
eventualmente. Cada primo se usa a lo sumo una vez, $d\le\ell/k\ll\sqrt{N/k}\ll n^{0{,}0015}$ y $\ell\ge 40k\gg n^{0{,}366}$. La última desigualdad se deduce de $t\ge1000$ y $\ell\le129 B/t$. La dirección que se pagó como sitio en (11) no se ha vuelto a necesitar.

### 5.8. Sumar primero sobre el módulo

Para cada copia superviviente, por (11) y §5.7 quedan $>tB/4$ primos distintos con $q\bmod p\in C_p$. Estas listas se fijan para la familia entera de copias. Por (2),
$$
 \mu\le6\ell\sum_{p\in P}1/p\le6\ell\le tB/8
$$
para $n$ grande, y $\mu\ll B/t$. Las listas pueden haberse elegido observando todos los módulos, pues (10) vale para cualquier elección. Aplicándola se obtiene
$$
 \#\{q\text{ supervivientes}\}\ll
     \frac{(Y+n^{2v})\mu}{t^2B^2}
       \ll \frac{n^{2v}}{t^3 B}.
$$
Esta vez se han contado solo módulos distintos. Por §5.3 hay a lo sumo $O(B/(tk))$ filas elegidas en cada uno. Sumando (13), la cuenta de pares en la banda es
$$
 O\left(\frac{N}{t^2}+\frac{n^{2v}}{t^4k}\right).
$$
A lo largo de las bandas $\sum 1/k\ll n^{b-1}$ por suma geométrica. Para que haya alguna fila se requiere $t^2\ll N n^{b-1}$ por (11). Por tanto
$$
 \#\{(q,z):B_q(z)>t\sqrt{NK_q}\}
 \ll \frac{N\lambda}{t^2}+\frac{n^{2v+b-1}}{t^4}
 \ll \frac{n^{0{,}372}}{t^4}.
$$
Esto prueba (5). En concreto, sobre una fila solo se ha cobrado una dirección completa. Para comparar, [pendientes de la ronda 5, §1](../../../concentracion/ronda5/pendientes.md) retira un conjunto de sitios en una banda diádica de primos menores y obtiene $O_{\epsilon}(n^{(x+b)/2+\epsilon})$ pares excepcionales a su umbral, usando estimaciones externas de puntos en curvas. Con $x=0{,}369$ y $b=0{,}634$ la potencia de esa fórmula sería $0{,}5015+\epsilon$. Los recortes y las bandas no son idénticos. En (5) se trata la banda de exponentes completa, la excepción local es el sitio de mayor grado y no se invoca una estimación externa de puntos en curvas.

## 6. Dos cuentas directas de la parte negativa

La corrección del §5 trata sobre todo los picos de signo contrario al buscado. En este apartado doy cotas para las filas con pocos **sitios**, sin imponer una elección previa de $b_q$. Vuelvo a $q$ primo salvo indicación expresa.

### 6.1. Varianza en todos los módulos

Sea $s_P=\sum_P1/p$. Uniformemente en las clases,
$$
 \frac1q\sum_z |V_q(z)-s_P|^2
             =\frac{\sigma+o(1)}{K_q}.                                 \tag{14}
$$
También vale para todos los enteros $n^a<q\le n^b$ si se omite de $P$ el posible primo que divide a $q$, tanto en $V_q$ como en $s_P$. En particular la fracción de clases de cada módulo con $L_q=0$ es $\le(1+o(1))/(\sigma K_q)$, ya que el vacío implica cero visitas incluso al omitir un primo. Más generalmente se pueden contar así las clases con $V_q\le\delta$ usando la constante $\sigma/(\sigma-\delta)^2$.

Para la prueba, $K=K_q$ y $A_p(z)$ es el indicador de la visita de $p$. Su media es $\alpha_p=K/p+O(1/q)$ pues hay $n/p+O(1)$ sitios de $p$, todos distintos módulo $q$. Se tiene
$$
 \sum_p\alpha_p(1-\alpha_p)=(\sigma+o(1))K,
$$
por (2), $\max_p\alpha_p=o(1)$ y $N/q=o(K)$. Para asegurar que las covarianzas no cambian ese principal, uso coeficientes de Fourier con la media en $\mathbb Z/q\mathbb Z$. En una frecuencia $0<\ell<q$, sea $h$ el representante centrado de $\ell p\bmod q$, con cualquiera de los signos en caso de empate. Es no nulo por coprimalidad. Por la suma geométrica a lo largo de los sitios de $p$,
$$
 |\widehat A_p(\ell)|\ll 1/|h| .
$$
En la parte $|h|<q/(4n^v)$ hay **a lo sumo un** $p$ por frecuencia. Si hubiera dos, con índices $h,h'$, se tendría $hp'-h'p\equiv0\bmod q$ y el módulo del entero sería $<q/2$. La igualdad entera con primos distintos forzaría $p\mid h$. Pero $|h|<p$ al ser $b-v<u$.

Voy a acotar la norma euclídea de los coeficientes que quedan, sumados sobre $p$. Si $h$ es múltiplo de $p$, saldrá $h/p=\ell$ o $\ell-q$. El módulo total en esa frecuencia es $\ll s_P/\min(\ell,q-\ell)$, con norma $O(1)$. Para los demás, agrupo $H_0\le |h|<2H_0$ diádicamente desde $q/(4n^v)$ hasta $q/2$. A frecuencia fija los aproximantes
$$
              \frac{\ell p-h}{qp}
$$
son fracciones reducidas de denominador $p$ en un intervalo de longitud $\le4H_0/(q n^u)$, porque $p\nmid h$. Están separados por $n^{-2v}$. La multiplicidad es $\le1+4H_0 n^{2v-u}/q$. Por Cauchy, la suma de cuadrados sobre $\ell$ de la suma de este grupo es
$$
 \ll (1+4H_0 n^{2v-u}/q)\, N/H_0\ll N n^{2v-u}/q.
$$
Para cada $p$ hay $O(H_0)$ índices en el grupo. Sumando normas de $O(\lambda)$ grupos, la norma total del resto es $\ll1+\lambda\sqrt{N n^{2v-u}/q}=o(\sqrt K)$ por $3v-u<1$. Si las etiquetas se mantienen separadas la suma de cuadrados del resto es incluso $O(N n^v/q)$ por suma de $1/h^2$. Así la parte con a lo sumo una etiqueta por frecuencia tiene norma al cuadrado $(\sigma+o(1))K$ tanto antes como después de sumar etiquetas, por ortogonalidad. Reponer el resto cambia esa norma al cuadrado en $o(K)$. Dividiendo por $K^2$ resulta (14), pues la media de $V_q$ difiere de $s_P$ en $O(N/n)=o(K^{-1/2})$.

### 6.2. Contar las clases con pocos sitios realmente ocupados

Para todo entero $m\ge0$ obtengo la cota
$$
 \boxed{\quad
 \sum_{q\in Q}\frac1q
    \#\{z:K_q L_q(z)\le m\}\ll (m+1)^4 n^{4(u+b-1)}
                        =(m+1)^4 n^{0{,}008}.
 \quad}                                                               \tag{15}
$$
Ahora se cuentan residuos, sin dividir su número por $q$ antes de la media recíproca. Para $m=0$ y cualquier $\epsilon>0$, salvo masa $O(n^{-\epsilon})$, quedan a lo sumo $n^{0{,}008+\epsilon}$ clases vacías por módulo. A diferencia de la varianza, esto se acerca en potencia a la escala de una clase por módulo. Aún permite una o varias en cada $q$.

Pongo $h_0=2(m+1)$ y $K_*=n^{1-b}$. Si $h_0>n^{0{,}16}$ basta la cota trivial de la izquierda por $|Q|$. En otro caso divido $I$ en $h_0$ intervalos de tamaños que difieren a lo sumo en uno. Una fila con a lo sumo $m$ sitios ocupados está vacía de visitas en al menos $h_0/2$ intervalos. Basta acotar la cuenta ponderada de filas vacías **para cada intervalo** por $O((h_0 n^u/K_*)^4)$, pues luego se suman los intervalos y se divide por $h_0/2$.

Tomo $P_0=(n^u,C n^u]\cap P$ con $C$ fijo suficientemente grande. Por las cotas de $\pi$ del §1 se tiene $N_0=|P_0|\asymp n^u/\lambda$ y $s_0=\sum_{P_0}1/p\asymp1/\lambda$. Dentro de un intervalo dado de longitud $l$ pongo $r=\lfloor l/2\rfloor$ y uso una traslación de
$$
             \psi=r^{-1}1_{\{1,\ldots,r\}}*1_{\{0,\ldots,r-1\}}
$$
con soporte en él. Su suma es $r\asymp n/h_0$. Con $\Psi(\theta)=\sum_x\psi(x)e(-x\theta)$, la suma geométrica da $|\Psi(\theta)|\ll r(1+r\|\theta\|)^{-2}$, usando distancia al entero más próximo. En la frecuencia $0\le\ell<q$ el coeficiente de $T_q(\psi X_p)$, con $X_p$ la indicadora de la clase baja, es exactamente
$$
 \frac1{np}\sum_{j=0}^{p-1} e(-ja_p/p)\Psi(\ell/q-j/p).
$$
Conservo solo el $j/p$ más próximo en el círculo. El resto de cada coeficiente vale $O(p/(nr))$ por suma de cuadrados inversos. Sumando en $p$ y $\ell$ el error uniforme es $\ll q N_0 n^u/(nr)=o(s_0/h_0)$, ya que $b+2u+2\cdot0{,}16<2$. En cero se conserva $r/(np)$.

En $\ell\ne0$, sea $h$ el representante centrado de $\ell p\bmod q$. El término conservado queda acotado por un múltiplo constante de $h_0^{-1}W_{p,h}$, con
$$
 L=K_*/h_0,\qquad
 W_{p,h}=\frac1p(1+L|h|/p)^{-2},\qquad 0<|h|\le n^b/2 .
$$
Se pueden quitar los $p\mid h$ con error uniforme $O(s_0/(h_0 L^2))$ por suma sobre los múltiplos. Llamo $S_q$ a la síntesis restante, multiplicada por $h_0$. Es real por simetría. En una fila vacía en el intervalo se tiene $S_q(z)\le-c s_0$ con $c>0$ absoluto, porque la suma original era cero y $h_0r/n$ queda separado de cero.

Expando $\sum_q q^{-1}\sum_z |S_q(z)|^4$. La suma de frecuencias ha de ser cero módulo $q$, es decir, $q$ divide a
$$
 Z=\sum_{i=1}^4 h_i\prod_{j\ne i} p_j .
$$
Se permiten primos repetidos. Es la retirada de denominadores de [B-291, §2](../pendiente_alta/informe.md). Para $Z\ne0$, una vez fijados los cuatro pares $(p_i,h_i)$ hay $O(1)$ primos $q$ por $|Z|\ll n^{b+3u}$ y $q>n^a$. Cada uno determina las frecuencias y las amplitudes están mayoradas por los mismos pesos salvo constante. Como $\sum_h W_{p,h}\ll1/L$, esta parte cuesta $O((N_0/L)^4)$.

Si $Z=0$, ningún primo aparece una sola vez pues $p_i\nmid h_i$. El caso de un solo primo cuesta $\ll n^b N_0/L^4$. Con dos parejas de primos distintos, los dos índices de cada pareja suman cero módulo su primo, por la igualdad $\sum h_i/p_i=0$. Para cada $p$,
$$
 \sum_{h+h'\equiv0\bmod p} W_{p,h} W_{p,h'}
   \le \sum_{c\bmod p}\left(\sum_{h\equiv c\bmod p}W_{p,h}\right)^2
   \ll \frac1{pL}.
$$
En efecto, para cada resto centro su representante en $[-p/2,p/2]$. La parte de esa progresión que queda fuera del representante tiene peso total $O(1/(pL^2))$ y $\sum_h W_{p,h}^2\ll1/(pL)$. Aquí $1\ll L\le p$. La cuenta de las dos parejas es por tanto $\ll n^b s_0^2/L^2$. Ambas contribuciones de $Z=0$ son $o((N_0/L)^4)$ por $b<3u$ y $b+2(1-b)<4u$. Se concluye dividiendo por $(c s_0)^4$ y aplicando el promedio de intervalos. Cambiar a módulos antes de sumar permite (15), pero [B-291, §6](../pendiente_alta/informe.md) advierte de la pérdida de potencia en el método absoluto. No uso esa advertencia como una cota para la suma con signos.


## 7. Obstáculo restante y efecto en la cota

Para dimensionar la pérdida que falta, en estas bandas bastaría excluir una sucesión con $w_{P\cup Q}=o(1)$. Entonces por extracción habría $\eta>0$ con $w_{P\cup Q}\ge\eta$ para toda elección y todo $n$ suficientemente grande. Para $c=\exp(-1-\eta/2)<1/e<u$, todos los primos de ambas bandas están en $(n^c,n]$. Por (2) y el error total $\le\pi(n)$ de los extremos, la suma de las longitudes de todas las clases de ese corte es $\le(1+\eta/2+o(1))n$. Agregar clases nunca disminuye el exceso. Quedarían al menos $(\eta/2-o(1))n$ huecos, lo que daría $\limsup\varepsilon_n\le c$ por monotonía. La desigualdad $1/e<u$ ya se verifica con la suma de la serie de $e$ hasta $1/6!$.

No he dado ese paso. En (1), pérdida decreciente exigiría $L_q(b_q)=o(1)$ en masa recíproca tendente a la total. (14) deja aún $O(q/K_q)$ clases vacías por módulo y (15) no excluye una por módulo ni siquiera si se exige el vacío completo. El número de sitios $o(K_q)$ que habría que admitir en vez de cero tampoco tiene una tasa dada. En (5) el factor $\sqrt{R_q}$ sigue creciendo, y el exceso de etiquetas en un mismo sitio tiene una influencia distinta sobre $V_q$ y sobre $L_q$. El grado de (4) restringe la mayoración puntual por momentos de $V_q$. No restringe un ensayo con la función de la parte negativa directamente, con ventanas elegidas por la fila, con un reparto disjunto de los sitios o con cancelación global de signo sin mayoración puntual. El poder elegir los ceros de (7) tampoco da una cota sobre el número de valores por debajo de $\Delta$.

**Primer paso siguiente.** En el intercambio con quienes trabajan en la lectura de B-373 y en B-376 apareció la cuestión de contar puntos medios en una sola elección alta. Tras quitar el sitio más cargado por fila, se puede retirar a coste $O(N^2)=o(n)$ en visitas totales todo sitio con $D>2\sqrt N$. En efecto, por §5.1 con ese corte hay a lo sumo $\sqrt N$ sitios así. Para que sobreviva uno la fila debía incluir dos antes del recorte, lo que afecta a lo sumo a $N$ primos altos y cada uno cuesta $\le N$ visitas. En un bloque $D\asymp d\le 2\sqrt N$, $D_Q\asymp e$ que conserve $\gg n/\lambda^2$ visitas, basta mirar filas con $\gg K_q/(d\lambda^2)$ sitios distintos del bloque. Las que quedan por debajo de $c K_q/(d\lambda^2)$ aportan $O(cn/\lambda^2)$ porque $\sum_q K_q=O(n)$. El ensayo es fijar un punto medio en una de esas filas y un primo bajo que llegue a un extremo y contar los otros extremos posibles, imponiendo a la vez la clase única del primo alto. Sigue sin estar acotado el coste anterior a retirar el primer sitio.

## 8. Procedencia y comprobaciones

Leí las instrucciones de la copia, el procedimiento, el estado, el resumen del obstáculo, la ficha B-375 y los relevos pertinentes. En la base, la cabeza y la referencia local `main` en `6a9640bb6dfc69692ac8c8ab11ea21636ec0a1cf`, versiones 173/16/362 para esta última, comparé la ficha, las seis huellas de `sources` y los cinco verificadores asignados. Coincidieron. No hay remoto configurado. No se incorporaron cambios de otras ramas.

Fuentes de la ficha leídas, con SHA-256 en la cabeza indicada. Salvo el primer fichero, las rutas de la lista son relativas a `research/packets/`.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
530b1f144e2071182d9af805f6574c36135a2a492ca57e2779add1dd7f8fcdd8  pendiente_alta/informe.md
dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb  rectas_altas/informe.md
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  choque_entre_bandas/alcance.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  ondas_exactas/alcance.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  umbral_general_lean/alcance.md
```

Leí la prueba y el alcance de B-253. De su lectura independiente consulté especialmente §§1–2. La lectura del diario, los intentos históricos y los demás antecedentes fue parcial. Para los pasos específicos de este informe corresponden B-301 §2.1, B-281 §2, B-284 §2 y la comparación con pendientes de la ronda 5, §§1–3. Los archivos se identifican a continuación desde la raíz de la copia. No se dan por supuestas afirmaciones pendientes de otros trabajos. Las pruebas usadas se han incluido aquí. En el intercambio final leí también el lema 2.1 de Chen y Korsky, arXiv:2607.26450v2, en la transcripción local del equipo y las hojas de los pares para formular el siguiente ensayo. No se emplea ese lema en las deducciones anteriores.

```text
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
0d1090cc83e36ba42e52bee0aa559fe6ea11688a52204e8347937a7f285678b9  research/packets/diagonal_fija/informe.md
4bb189e5ffb3b6ef13b3f9c35a0852c2c0d1b18eb7cd2f9c3c74f77c8b76733a  research/packets/tercero_recortado/informe.md
a695e37bdb3eb301a7b27312f73089dabc72649e436a97c2300c9a67ecd48030  research/packets/ley_opciones/informe.md
c6ab564027f058d8281463b956d3f39dbda435ad7f930621739fc864c4376c39  concentracion/ronda5/pendientes.md
```

### Controles ejecutados

Usé CPython 3.12.14 y la biblioteca estándar. Para cada fichero $V$ ejecuté desde la raíz de la copia

```sh
python3 -B "$V"
python3 -B -O "$V"
python3 -B "$V" --self-test
python3 -B -O "$V" --self-test
```

Usé $2\cdot10^9$ bytes de espacio de direcciones y siete segundos de límite por proceso. Todas las pasadas positivas devolvieron `CONTROL_OK` y código 0, todas las mutaciones `VIOLATION:` y código 10. En cada pareja hubo salida estándar idéntica byte por byte al activar `-O` y salida de error vacía. La tabla da los primeros 16 dígitos hexadecimales del SHA-256 de la salida estándar. Cada nombre representa `research/packets/NOMBRE/verificar.py` salvo `lectura_copias`, que representa `research/reviews/lectura_copias/control.py`.

| Nombre | Ordinaria | Mutación |
|---|---|---|
| pendiente_alta | `1d2be6404a891cfa` | `e05ad8d4c0140f71` |
| rectas_altas | `77da50b8988e11fb` | `105ebb75537f209b` |
| choque_entre_bandas | `04006afd691268ee` | `b76fb4702a4dd478` |
| ondas_exactas | `31a41d7ab239ec85` | `e37a65b6ecce545e` |
| umbral_general_lean | `b69e9504936fc31d` | `e88f470a29696a58` |
| copias_filas | `1254aac3751c27b0` | `227bf642a4298f74` |
| lectura_copias | `73cd97886c681e71` | `424d98d535cb5934` |
| diagonal_fija | `4b68c190f7164f2f` | `70fb2a419ea93cb3` |
| tercero_recortado | `ce29631e69589acc` | `311b5b1064b7bb49` |
| ley_opciones | `0fa19b8a63d30db6` | `378fc8eafcace513` |
| desviacion_negativa | `97166ba2c4d2dd57` | `8784a1e0c5b68e8d` |

[Verificador propio](verificar.py), SHA-256 `28cb43c5c831a59994d286246a451e43eb8cd9b9332377996b57a299984546c4`. Tiempos de las cuatro pasadas en el orden de los comandos, 1,395, 1,489, 0,098 y 0,327 segundos.

```text
CONTROL_OK grupos (3714, 2240, 11, 75, 50, 225) filas (214914, 140415, 90, 6006) pesos (448, 448) aproximación (5, 243, 2) anclas (352, 6083, 4719, 2157, 2157, 35840) listas (4, 240, 145, 37, 24, 568) frecuencias (330, 30, 62, 104976, 1014, 11744)
VIOLATION: nodo por sitios q 40009 z 135 observado 2 prometido 32
```

* Para 3714 primos bajos de prueba y 2240 etiquetas reasignadas se contrastan 75 filas con alturas impuestas, 50 recortes efectivos y 225 sumas tras borrado. Se usa el umbral auxiliar $2\sqrt N$ para comprobar la cuenta de sitios grandes. La mutación cobra sitios ocupados como si fueran visitas de etiquetas. Fracasa en un nodo con solo dos sitios ocupados frente a 32 etiquetas prometidas.
* Se comprueban 214914 pares de residuos, 6006 cortes para (6), 448 coeficientes de interpolación y 448 identidades. El control de aproximación en una malla racional usa umbrales 1 y 4, tope 64 y raíces 80 y 128. Prueba los términos de (7) con parámetros finitos.
* Se comprueban 352 selecciones de factores y 6083 cambios de representante, incluidos 4719 de índice negativo. Se distinguen relaciones con factor común y horizontales aisladas. Para las listas del §5.7 se usa un producto de tres rectas por $(Y'-9)^2-11(X-1)$. Se observan 37 omisiones en direcciones ordinarias y 24 en direcciones con coeficiente superior nulo, además del sitio que se paga completo.
* En las frecuencias se comprueban aproximantes únicos y separación de fracciones. Para el cuarto momento se contrastan 104976 extracciones de denominadores con repeticiones, entre ellas 1014 anulaciones enteras.

Los datos finitos contrastan identidades y pasos vulnerables. No son las franjas asintóticas ni certifican las estimaciones universales. Este trabajo es una prueba escrita de autor. Quedan fuera la revisión matemática independiente, la formalización y la verificación Lean.
