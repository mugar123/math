# B-292 · Qué información sobre un cruce conservan los residuos del sitio

Orquestador, producción `entropia_p`, lote 162, 27 de diciembre de 2026 UTC. Base de reserva `6cef25b6fc81d55dada33f5318b2503c04dd4ba4`, copia `1835c7200189522823a06de0828686c3b826e30f`, versiones 104/13/211. Prueba escrita de autor.

**Pregunta.** En una franja baja de primos, si las parejas se acumulasen en pocos sitios, ¿cuánta información podría extraerse de los restos de esos sitios? Intento forzar una pérdida de proporción positiva mediante la suma de las entropías relativas o mediante el coste condicional de ocultar el sitio dentro de una fila. La [cota de B-266](../operador_filas/alcance.md) es lineal en las medias de fila. La [observación de B-259](../espectro_farey/alcance.md) permite una marca binaria, además del intervalo que contiene al sitio. Aquí el dato del segundo experimento es un residuo, con un número de valores comparable con la longitud de la fila o menor en una potencia de $n$. El objetivo es decidir si se puede recuperar **el sitio** con ese dato y un primo que pasa por él. No se piden sus demás etiquetas.

**Resultado.** En §1 calculo el umbral exacto al que habría que llegar en la prueba de entropía binaria. Para la ley de los cruces doy en §§2–5 una estimación con error de cola exponencial, en todas las escalas indicadas. En ventanas de exponentes fijos recupero además la entropía con error absoluto medio $o(1)$, incluido el término de mezcla. No se necesita una escala de multiplicidad que contenga una proporción fija de los cruces. En §6 se obtiene un contraste en primos grandes. Si el exceso tendiera a cero, bastaría conocer el primo de una fila y un residuo del sitio para localizarlo, con probabilidad tendiendo a uno, incluso dejando un número creciente de posiciones compatibles. El dato residual para un módulo prescrito al margen de la fila tiene por sí solo una distribución casi uniforme, en media sobre módulos. Un límite inferior fijo para la probabilidad de dos sitios con el mismo dato, en el ensayo acotado de §6, daría el margen buscado. Falta ese límite. La cota del #688 no cambia.

## 1. La información de una opción en cada primo pequeño

Fijo $1/e<u<v<3/8$, $I=[1,n]\cap\mathbb Z$, $E=n^{-1}\sum_{x\in I}$ y $\mathcal P=(n^u,n^v]\cap\mathbb P$. Sea $s=\sum_{p\in\mathcal P}1/p=\log(v/u)+o(1)$ y $\rho=n^{2v-1}+n^{-u}$. Todos los logaritmos son naturales. Sea $a_p$ una clase por primo, $X_p$ su indicadora, $D=\sum X_p$, $U=1_{D>0}$, $g=D-U$, $w=E g$. Por el teorema chino del resto, una pareja distinta se cuenta con error $\le1$ y lo mismo vale para una sola clase. En particular
$$
 E D=s+O(\rho),\qquad Z=E D(D-1)=s^2+O(\rho),\qquad E g^2=Z-w.                 \tag{1}
$$
La última identidad es puntual antes de sumar. Estas fórmulas valen con la misma cota de error al sustituir la franja por **cualquier** subconjunto y recalcular su masa.

Dada una densidad $f\ge0$, $Ef=1$, escribo
$$
 T_p f(b)=pE f1_{x\equiv b\bmod p},\quad
 h_p=\max_b T_p f(b)-1\ge0,\quad \Phi(t)=t\log t-t+1 ,
$$
con $0\log0=0$. Mido la ganancia al preguntar si se ocupa una clase de probabilidad máxima bajo $f$, comparada con la referencia uniforme módulo $p$. Es la divergencia entre dos leyes de Bernoulli, con total
$$
 B(f)=\sum_{p\in\mathcal P}
 \left(\frac{1+h_p}{p}\log(1+h_p)
       +\left(1-\frac{1+h_p}{p}\right)\log\left(1-\frac{h_p}{p-1}\right)\right).
$$

**Umbral.** Para $\sigma>0$ fijo, supongamos $E\Phi(f)=o(1)$ y $\|f-1\|_2\le\sigma+o(1)$, con norma para $E$. Entonces
$$
                        B(f)\le s\,\Phi(1+\sigma)+o(1).                     \tag{2}
$$
La existencia de una sucesión que alcance la igualdad asintótica es equivalente a la de una sucesión de elecciones con $w\to0$. En el extremo, **toda** selección de máximos tiene $w\to0$ y
$$
                     f=1+\sigma g/s+o_{L^2}(1).                            \tag{3}
$$
Los extremos de los primos usados en este párrafo pueden satisfacer solo $1/e<u<v<1/2$.

**Prueba.** La condición de entropía da $E|f-1|=o(1)$, pues $\Phi(t)\ge(\sqrt t-1)^2$ por $z\log z-z+1\ge0$ con $z=\sqrt t$, y se aplica Cauchy. Fijo las clases de máximo. En cada subconjunto $A\subseteq\mathcal P$, poniendo subíndice $A$ en los grados y masas correspondientes,
$$
 \sum_{p\in A} h_p/p
 = E(f-1)D_A+O(\rho)
 \le E|f-1|+\|f-1\|_2\sqrt{s_A^2-w_A+O(\rho)}+O(\rho)
 \le \sigma s_A+o(1).                                                      \tag{4}
$$
Tomando $A=\{p:h_p>\sigma\}$ se obtiene $\sum(h_p-\sigma)_+/p=o(1)$. Hay además control cuadrático. Para $c_p\ge0$,
$$
 E\left(\sum c_pX_p\right)^2
 \le (1+n^{v-1})\sum c_p^2/p + (\sum c_p/p)^2+n^{-1}(\sum c_p)^2
 \le (1+s+o(1))\sum c_p^2/p .
$$
En la última cuenta uso $\sum p\le n^{2v}$. Poniendo $c_p=h_p$ y aplicando Cauchy a $E f\sum c_p X_p$ resulta $\sum h_p^2/p=O(1)$. En particular $h_p/(p-1)=o(1)$ uniformemente. La expansión del segundo logaritmo en $B$ da
$$
 B(f)=\sum_p p^{-1}\Phi(1+h_p)+O\left(\sum_p h_p^2/p^2\right).
$$
El error es $o(1)$. El trozo $h_p>M$ de la suma principal cuesta $O(\log M/M)$ para $M\ge2$ por el control cuadrático. En $[0,M]$ se puede recortar $h_p$ por arriba en $\sigma$ con error $o_M(1)$ usando (4). Se deduce (2), y por crecimiento estricto de $\Phi$ en $[1,\infty)$ la igualdad asintótica exige $\sum|h_p-\sigma|/p=o(1)$. Así $E(f-1)g=\sigma s+o(1)$. Por (1) y Cauchy, $w=o(1)$ y se da (3).

Recíprocamente, con $w\to0$ tómese $f=1+(\sigma/s)(g-w)$ para las clases dadas. Es positiva eventualmente. La cota de norma se deduce de (1) y $E\Phi(f)\to0$ por $E|f-1|\to0$ y $E f^2=O(1)$, separando la cola como antes. En la clase elegida $g=D-1$, así que $T_pg(a_p)=s+O(\rho)$ uniformemente. Luego $h_p\ge\sigma-o(1)$ y se alcanza (2). El uso de la referencia uniforme en $I$ para las probabilidades de las mismas preguntas en lugar de $1/p$ modifica la suma en $o(1)$. Cada probabilidad de referencia cambia en $\le1/n$ y basta sumar $O((2+h_p)/n)$ por primo.

Para $\sigma=1$ el umbral por unidad de masa es $2\log 2-1$. El hecho de que $E\Phi(f)$ tienda a cero no permite sin prueba reemplazar (2) por $o(1)$. La comparación lineal con una sola opción de [B-266, (2)](../operador_filas/informe.md) explica la rigidez. El paso al coste logarítmico exige controlar también los subconjuntos y la cola. Ver §7 para los ensayos de falsación.

## 2. Sorteo de una pareja y ocultación del sitio

Sea $(P,Q,X)$ uniforme en las ternas $(p,q,x)$ con $p\ne q$ y $X_p(x)X_q(x)=1$. Son parejas **ordenadas**. Escribo $I_p$ para la fila de $p$, $M_p=n/p$ para su longitud antes de redondear, $d(x)=D(x)-1$ dentro de una fila, y
$$
 \begin{split}
 K_p&=\sum_{x\in I_p}d(x)=M_p\big(s+O(\rho)\big),\\
 \pi_p&=\Pr(P=p)=K_p/(nZ),\\
 h^{(p)}(x)&=\Pr(X=x\mid P=p)=1_{I_p}(x)(D(x)-1)/K_p,\\
 \mu(x)&=\Pr(X=x)=D(x)(D(x)-1)/(nZ).
 \end{split}                                                              \tag{5}
$$
La primera estimación sigue de sumar los tamaños de las intersecciones. En particular $\pi_p=(1+O(\rho))/(ps)$. En toda fórmula que usa $X$ aleatorio se tiene $d(X)\ge1$ casi seguramente. La identidad
$$
                       \mathbf E\,D(X)^{-1}=w/Z                             \tag{6}
$$
se obtiene sumando sobre $D\ge2$. Por ello $w\to0$ equivale a $D(X)\to\infty$ en probabilidad. El conocimiento de $X$ deja una entropía $\mathbf E\log D(X)$ sobre $P$, por uniformidad de los aciertos. La cota de Jensen $\mathbf E\log D(X)\ge\log(Z/w)$ solo da una implicación. No sustituyo la esperanza del logaritmo por el logaritmo del grado medio.

Dada una ley $h$ de sitios, sea $h_r$ su proyección por $Y_r=X\bmod r$, y $u_r$ la ley uniforme de los $r$ residuos. Para cualesquiera $p$ y $R$ permito
$$
   n^{v+\theta}\le R\le M_p,\qquad 0<\theta<1-2v,\qquad L_p=M_p/R ,
                                                                            \tag{7}
$$
con $\theta$ fijo. Dado $P=p$, se toma $r$ entre los primos de $(R,2R]$, independientemente de $X$. Se puede usar cualquier ley con masa por primo a lo sumo $C\log n/R$ con $C$ fijo. Se incluye el sorteo uniforme por el teorema de los números primos. $R=R_p$ y la ley se pueden elegir según $p$ y todas las clases, antes de sortear el sitio de la fila. Si el sorteo depende de $p$, $\mu_r$ siempre designa la proyección por ese módulo fijo de la **ley original** $\mu$.

Abrevio $h=h^{(p)}$ dentro de una fila y defino
$$
 B_{p,r}(x)=r h_r(x\bmod r),\qquad A_{p,r}(x)=r h(x).
$$
Estos símbolos no son $B(f)$ ni los máximos $h_p$ del §1. El primer resultado es uniforme en $p,R$ y todas las clases. Con $\log^+ a=\max(\log a,0)$ para $a>0$, se tiene
$$
 \Pr_{r,X\mid p}\left(
   \left|\log B_{p,r}(X)-\log^+ A_{p,r}(X)\right|>t
             \right)\ll e^{-t}\qquad(t\ge0).                              \tag{8}
$$
En particular, en divergencia relativa y en entropía de Shannon,
$$
 \begin{split}
 \mathbf E_r\left|
 {\rm KL}(h_r\|u_r)-\sum_{x:h(x)>0}h(x)\log^+(r h(x))\right|&\ll1,\\
 H(X\mid P=p,r,Y_r)
    &=\mathbf E_{X\mid p}\log^+(L_p/d(X))+O(1).
 \end{split}                                                              \tag{9}
$$
En la segunda línea se promedia también en $r$ al condicionar en la variable aleatoria. Las constantes pueden depender de $u,v,\theta,C$. El lado derecho barre todas las escalas a la vez. No se asigna un grado típico a $X$.

**Prueba de (8).** La entrada aritmética es el siguiente control sin término diagonal, incluso empezando en un $x$ prescrito de $I_p$,
$$
        \mathbf E_r\big(B_{p,r}(x)-A_{p,r}(x)\big)\ll 1.                   \tag{10}
$$
En efecto, para otro sitio $y$ de esa suma se necesita $y=x+kpr$ con $0<|k|\le M_p/R$. Se cumple $M_p/R\le n^{1-u-v-\theta}<n^u$ pues $2u+v>1$. Para $q\ne p$ el suceso $y\equiv a_q\bmod q$ exige una clase concreta de $r\bmod q$. Hay $O_\theta(R/(q\log n))$ primos así en $(R,2R]$, pues $R/q\ge n^\theta$ y se aplica Brun–Titchmarsh. Para la clase cero no hay ninguno. Incluyo una prueba de la mayoración más abajo. El número esperado de aciertos distintos del de $p$ para cada $k$ es $\ll s$. El prefactor de la suma está acotado por $2R/K_p$, lo que da (10).

Ahora $B\ge A$. Si $\log B-\log^+ A>t$ con $t\ge1$, necesariamente $B-A>e^t-1$. Sirve Markov y (10). Para el otro signo hace falta $B<e^{-t}$, cuya probabilidad para $r$ fijo es a lo sumo $r(e^{-t}/r)$. Esto prueba (8). Integro en $t$ y uso $\operatorname{KL}(h_r\|u_r)=\mathbf E_{X\mid p}\log B_{p,r}(X)$ y la fórmula de entropía condicional con $\log(B/A)$. Se obtiene (9), pues $A\asymp d(x)/L_p$. También, por concavidad para $r$ aleatorio y (10),
$$
 H(X\mid P=p,r,Y_r)
 \le\mathbf E_{X\mid p}\log\big(1+C_1L_p/d(X)\big)                         \tag{11}
$$
con $C_1$ fijo. Este control conserva la aproximación a cero.

**Mayoración usada en (10).** Sea $Y=R/q$ y $z=\lfloor n^{\theta/8}\rfloor$. Entonces $z<q$. En los índices consecutivos $j$ con $b+qj\in(R,2R]$ cada condición $l\mid b+qj$ para $l$ compuesto de primos $\le z$ ocupa $Y/l+O(1)$ posiciones. Tomo $\mathcal D$ formada por los enteros libres de cuadrados $\le z$, incluido uno, $\mathfrak m$ la función de Möbius, $\varphi$ la de Euler y $G=\sum_{l\in\mathcal D}1/\varphi(l)$. Elijo $\lambda_d$ por
$$
 \sum_{d\in\mathcal D:\,l\mid d}\frac{\lambda_d}{d}
    = y_l=\frac{\mathfrak m(l)}{\varphi(l)G}.
$$
Por inversión, $\lambda_1=\sum_l\mathfrak m(l)y_l=1$ y $|\lambda_d|\le d\sum_l|y_l|=d$. La suma de los cuadrados de $\sum_{d\in\mathcal D:\,d\mid b+qj}\lambda_d$ mayoriza los primos, de tamaño $>z$. El término principal vale
$$
 Y\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}
   =Y\sum_l\varphi(l)y_l^2=Y/G
$$
por la identidad de divisores para el máximo común divisor. El error es $O(z^4)$. Además $G\gg\log z$ porque la suma de $1/l$ hasta $z$ en los enteros no libres de cuadrados es a lo sumo $(\sum_{j\ge2}j^{-2})\sum_{l\le z}1/l$ y $\sum_{j\ge2}j^{-2}<1$. Esto da $O_\theta(Y/\log n)$, como se necesitaba.

## 3. Cuánta masa sigue siendo difícil de distinguir

Escribo $\operatorname{ov}(\lambda,\nu)=\sum_z\min(\lambda(z),\nu(z))=1-\|\lambda-\nu\|_{\rm TV}$ para el solapamiento entre dos probabilidades. Para toda fila y escala de (7),
$$
 \boxed{\quad
 \mathbf E_r\,{\rm ov}(h^{(p)}_r,u_r)
        \asymp \mathbf E_{X\mid p}\min(1,L_p/d(X)).
 \quad}                                                                    \tag{12}
$$
En efecto el primer miembro es $\mathbf E_{r,X\mid p}\min(1,1/B)$. La cota superior usa $B\ge A\gg d(X)/L_p$. Para la inferior fijo $X=x$. Por (10) con probabilidad al menos $1/2$ en $r$ se tiene $B\le A+O(1)\ll 1+d(x)/L_p$. Se concluye integrando. Aquí el solapamiento se toma **antes** de hacer la media en primos.

Sea $1\le L\le n^{1-2v-\theta}$ y en cada fila $R_p=M_p/L$. Sumando (12) según (5),
$$
 \sum_p\pi_p\mathbf E_{r\mid p}\,{\rm ov}(h^{(p)}_r,u_r)
  \asymp \frac1Z E\, D\min(g,L).                                          \tag{13}
$$
Para $L=1$ esto mide, salvo factores constantes, $w$, porque $g\le D1_{D\ge2}\le2g$. En general el segundo miembro está entre $w/Z$ y $2Lw/Z$. El cálculo con $L$ continuo incluye por ejemplo la situación en que casi toda la masa de las parejas ocupa muchos niveles de $D$, cada uno de masa pequeña.

Para $L=1$, en cambio, no se puede atribuir a (13) una mejora automática sobre (1). En cada fila el módulo $r>M_p$ da una proyección **inyectiva**. La información de (10) se necesita al dejar crecer el número de sitios compatibles. En §5 se puede reemplazar la referencia uniforme por el propio dato residual de la ley de los cruces.

## 4. Entropía con error decreciente al recorrer los módulos

Doy una precisión para una banda completa. En ella el error absoluto tiende a cero **después** de tomar valor absoluto dentro de la suma en $r$. Hay una corrección por mezcla. Se ve ya en una distribución uniforme sobre muchos sitios junto con un átomo de masa fija.

Sean $v+\theta\le a<b\le1-u$ fijos con $a<b$. Tomo los primos $n^a<r\le n^b$ y doy a cada uno peso $1/r$. No impongo $r\le M_p$. Sea $h$ **cualquier** probabilidad en la fila $I_p$. Pongo
$$
 \lambda_r=\sum_{x:\, r h(x)\le 1}h(x),\qquad
 \Psi_r(h)=\sum_{x:h(x)>0}h(x)\log^+(r h(x))+\lambda_r\log\lambda_r.
$$
Uniformemente en $p$ y $h$,
$$
     \sum_{n^a<r\le n^b}\frac1r\left|
        {\rm KL}(h_r\|u_r)-\Psi_r(h)\right|=o(1).                          \tag{14}
$$
La suma se entiende sobre primos. Se puede tomar cualquier subconjunto con los mismos pesos. El segundo término de $\Psi$ es no positivo. No afirmo que la aproximación sea siempre no negativa.

**Prueba auxiliar.** Para pesos $b_x$ en una progresión de $m$ posiciones de paso $p$ y $R>p$, con $b_r(z)=\sum_{x\equiv z\bmod r} b_x$, se tiene
$$
 \sum_{R<r\le2R} r\sum_z |b_r(z)-r^{-1}\textstyle\sum b_x|^2
       \ll (m+R^2)\sum_x|b_x|^2.                                          \tag{15}
$$
También vale con paso uno. Por Parseval el lado izquierdo es la suma de $|F(j/r)|^2$ para $1\le j<r$ tras permutar por el paso, siendo $F$ la suma exponencial de los pesos indexados de $0$ a $m-1$. Las fracciones de primos distintos son todas diferentes y la separación en el círculo es $\ge 1/(4R^2)$. En el intervalo de esa longitud centrado en cada punto, el valor de $|F|^2$ es a lo sumo su media más la integral de $2|F F'|$. Los intervalos son disjuntos salvo bordes. Cauchy y Parseval con $\|F'\|_2\le2\pi m\|F\|_2$ concluyen la cuenta.

**Demostración de (14).** Parto el recorrido en bloques $(R,2R]$, desde $R=n^a$, admitiendo el último bloque completo. Escribo $\ell=\log n$, $\delta=\ell^{-8}$. Uso medias uniformes en los primos del bloque. Cada masa recíproca es $O(1/\ell)$, hay $O(\ell)$ bloques, y los primos de cada uno son $\asymp R/\ell$ por el teorema de los números primos. No se requiere uniformidad en la elección de las clases para este último hecho.

En cada bloque separo los sitios de masa positiva en pequeños $h(x)\le\delta/R$, grandes $h(x)\ge1/(\delta R)$ e intermedios. Llamo $\lambda,m_0$ a las masas totales pequeña e intermedia. Para una subprobabilidad $c$ uso el funcional $J_r(c)=\sum_z c_r(z)\log(r c_r(z))$.

1. Para la parte pequeña $c$, (15) y $M_p+1\ll R^2$ dan
$$
 \mathbf E_r\,r\sum_z |c_r(z)-\lambda/r|^2\ll \delta\ell\lambda .
$$
Se tiene $J_r(c)\ge\lambda\log\lambda$ por convexidad, y la diferencia está acotada superiormente por el cuadrado de la izquierda antes de promediar dividido por $\lambda$, usando $\log t\le t-1$ y sumando con los pesos. Si $\lambda=0$ la diferencia vale cero. El coste medio es $O(\delta\ell)$.
2. En la fila, dos sitios distintos coinciden en la proyección para a lo sumo un primo del bloque, pues sus índices difieren en menos que $R^2$. Así, para toda subprobabilidad $c$ y cada $x$,
$$
                  \mathbf E_r\, r(c_r(x\bmod r)-c(x))\ll\ell.             \tag{16}
$$
Para la parte grande la diferencia de $J_r(c)$ respecto de la suma individual de $h(x)\log(r h(x))$ es no negativa y de media $\ll\delta\ell$, aplicando $\log(1+t)\le t$ a cada sitio. En la parte intermedia $J_r(c)\ge m_0\log m_0$ y su media está acotada superiormente por $m_0\log(2/\delta+O(\ell))$, por (16) y Jensen. La suma individual con $\log^+$ en esa parte cuesta a lo sumo $m_0\log(2/\delta)$. Por tanto el coste en media absoluta de esta comparación es $O(m_0\log\ell+|m_0\log m_0|)$.
3. Al sumar los tres funcionales falta el término $H(\text{parte}\mid Y_r)$ para obtener $J_r(h)$, como se ve expandiendo el logaritmo en cada residuo. Se puede predecir la parte declarando grande si hay un sitio grande en el residuo y pequeña si no lo hay. Hay a lo sumo $\delta R$ sitios grandes. La probabilidad media de error está acotada por $m_0+O(\delta\ell)$, por la misma cuenta de coincidencias de (16). Dado el dato, comunicar el indicador de error y, en caso de error, una de las otras dos partes cuesta a lo sumo $H_2(e)+e\log2$ en entropía, con $e$ la probabilidad de error y $H_2$ la entropía binaria. Esta cota promedia a cero cuando el error medio lo hace, por concavidad. Por último, $|\lambda_r-\lambda|\le m_0$, y $t\log t$ es uniformemente continua en $[0,1]$.
4. Cada sitio es intermedio en $O(1+\log(1/\delta))=O(\log\ell)$ bloques, con independencia de $h(x)$. La suma de los $m_0$ sin ponderar es $O(\log\ell)$. Con peso $O(1/\ell)$ por bloque los costes anteriores tienden a cero, incluso los que llevan $\log\ell$ y los de entropía binaria. Esto da (14).

La aplicación a (5) no requiere que los sitios de multiplicidad grande tengan masas comparables. Al condicionar en $p$, la frontera entre partes está en $d(x)=K_p/r$. Por ejemplo, si la ley $h$ tiene un átomo de masa $1/2$ y reparte la otra mitad uniformemente en el resto de la fila, en cualquier subbanda con $b<1-v$ el segundo término de $\Psi$ es $-(\log2)/2$ para todo $r$ grande. Omitirlo en (14) daría un error fijo. Este ejemplo es una ley de fila, sin pretensión de realizarla como ley de cruces.

## 5. Distribución del dato cuando no se conoce la fila

Regreso a la ley (5). En (7), incluso eligiendo $R_p$ y el sorteo de cada fila al final según las clases,
$$
 \sum_{p}\pi_p \mathbf E_{r\mid p}\|\mu_r-u_r\|_{\rm TV}\ll n^{-7/100}=o(w).
                                                                            \tag{17}
$$
También se cumple en un solo bloque $n^{v+\theta}\le R\le n^{1-u}$ sin condicionar en $p$, aunque $R>M_p$ para algunas filas. En (12) esto da una sustitución después de promediar en $p$. En particular se conserva (13) con $\mu_r$ en lugar de $u_r$. La media sobre filas **no** da una cota para cada $p$ individual al sustituir la referencia.

**Prueba.** Escribo $\beta=(3v-1)/2<1/16$, $H=n^{1/7}$. Uso la [estimación truncada de B-253, (1)](../copias_filas/informe.md) con sus [precisiones](../copias_filas/alcance.md). Se obtiene
$$
                 E D^2\min(D,H)\ll n^\beta.                               \tag{18}
$$
En efecto, en cada bloque $(P_0,2P_0]$ de la partición hacia abajo desde $n^v$ hay a lo sumo $2P_0$ primos, $P_0\ge n^u/2$, $n<P_0^3$ para $n$ grande, y $K=\lceil n/P_0^2\rceil\ge H$. Si $d_0$ es su grado, la contribución $E d_0^2\min(d_0,H)$ es $\ll 1+P_0^{3/2}/\sqrt n$ por la citada cota $24(2P_0)^2\sqrt{2P_0 K}/n$. Para grados $\le3$ basta la constante y desde cuatro el truncado de (1) de B-253 controla el sumando salvo un factor absoluto. La función $F(t)=(t^2\min(t,H))^{1/3}$ es subaditiva para $t\ge0$ porque $F(t)/t$ es no creciente en $t>0$. Aplico la desigualdad triangular a $F(D)$ en $L^3$. La suma de las raíces cúbicas está acotada por $O(\log n+n^{\beta/3})$ mediante la serie geométrica. Esto prueba (18). Como $\log(v/u)>0$, (18) con un múltiplo fijo suficientemente grande de $n^\beta$ como umbral por debajo de $H$ retiene al menos la mitad de $\mu$ en grados inferiores al umbral. De (6),
$$
                              w\gg n^{-\beta}.                              \tag{19}
$$

Descompongo $\mu$ en la parte $c$ con $D\le H$ y la cola. Esta cuesta en masa $O(n^{\beta-1/7})$ por (18) y
$$
                       \sum_x c(x)^2\ll n^{-1+1/7+\beta}.
$$
En efecto la cuarta potencia por debajo de $H$ se controla por $H$ veces el cubo. Por (15) con $m=n$ y Cauchy, en cualquier bloque $(R,2R]$ admitido,
$$
 \mathbf E_r\|\mu_r-u_r\|_{\rm TV}
 \ll n^{\beta-1/7}
         +\left(\ell(1/R+R/n)n^{1/7+\beta}\right)^{1/2}
 \ll n^{-0{,}078}.
$$
Valen los mismos exponentes si los extremos del rango de $R$ se multiplican por constantes. Usé $1/R+R/n\ll n^{-u}$, $u>1/e$, $\beta<1/16$. Se puede tomar el máximo sobre todos los bloques admisibles y sus leyes. Para comparar con la media en el mismo módulo bajo la ley por filas también vale cubrir el rango con $O(\ell)$ bloques de razón dos y pagar la suma de las cotas. Esto prueba (17) y su comparación con (19).

Hay una lectura de (14) en términos de información mutua. Para un primo fijo $r$ sea $I_r=I(P;Y_r)$ en el experimento original (5), con el **mismo módulo** en todas las filas. Entonces
$$
     \sum_{n^a<r\le n^b}\frac1r\left|
        I_r-\sum_p\pi_p\Psi_r(h^{(p)})\right|=o(1)                          \tag{20}
$$
en el rango de (14). En efecto $\sum_p\pi_p\operatorname{KL}(h^{(p)}_r\|u_r)=I_r+\operatorname{KL}(\mu_r\|u_r)$ por expansión de las sumas. Para la divergencia final basta $(1+\log r)\|\mu_r-u_r\|_{\rm TV}$, pues se pueden omitir los términos con densidad relativa menor que uno y acotar los demás con la derivada de $t\log t$ en $[1,r]$. Sirven (17) en bloques y (14). Para sorteos dependientes de $p$, (20) no representa sin cambios la información mutua del experimento adaptado.

## 6. Dos sitios con el mismo dato

Fijo $L$ como en (13), incluso variable con $n$. Una vez dados $p,r,Y_r$ y las clases de la franja, son candidatos todos los sitios $y\in I_p$ con $D(y)\ge2$ y $y\bmod r=Y_r$. Se pregunta si hay otro aparte del sitio sorteado $X$. Sea $J_L$ la probabilidad de esa ambigüedad, $e_L$ la mínima probabilidad de error al recuperar $X$ y $H_L=H(X\mid P,r,Y_r)$. Entonces
$$
 \begin{split}
 \frac{w}{Z}-\frac{2s}{L Z}
     &\le e_L\le J_L\ll L w,\\
             e_L&\le H_L\ll L w .                                         \tag{21}
 \end{split}
$$
La segunda línea mide entropía natural. Es esencial el sorteo de $X$ con **sus multiplicidades**, no uniforme en los sitios múltiples.

Para la cota superior de $H_L$ uso (11) y $\mathbf E(1/d(X))\le2w/Z$. El error mínimo, en cada dato, es uno menos la mayor probabilidad posterior, que no supera la entropía porque $-\log t\ge1-t$. Siempre puede acertarse si el sitio compatible es único. Para $J_L$ sumo sobre el posible sitio alternativo $y$. En la fila $p$ sean $A_p=\{y\in I_p:D(y)\ge2\}$ y $m_p=|A_p|$. La contribución condicionada a $p$ es a lo sumo
$$
 \sum_{y\in A_p}\mathbf E_{r\mid p}\sum_{\substack{x\ne y\\x\equiv y\bmod r}}
 h^{(p)}(x)
 \le C_2 m_p/R_p
$$
por (10) comenzando en $y$. Promedio con (5) y uso $\sum_p m_p=\sum_x D(x)1_{D(x)\ge2}\le2nw$.

Para la minoración, una regla de adivinación puede proponer un sitio por residuo. Se deja sin acertar al menos $(m_p-r)_+$ sitios, cada uno de masa condicional al menos $1/K_p$. Sumo con (5) y uso $\sum_p m_p\ge nw$ y $r\le2M_p/L$. Esto da la primera línea de (21).

**Alcance de la recuperación.** Si $w\to0$, toda sucesión $L\to\infty$ con $Lw\to0$ en el rango permitido deja $H_L,J_L\to0$ y un algoritmo determinista por enumeración de los $O(L)$ sitios compatibles con la fila y el residuo acierta con probabilidad $1-o(1)$. Hay $\ge L/2-1$ candidatos aritméticos antes de probar $D$. El algoritmo conoce las clases. Esta afirmación no reconstruye las clases a partir de la lista de primos.

**Ensayo que bastaría.** Es equivalente obtener $w$ separado de cero uniformemente y obtener una cota inferior positiva uniforme para alguna de las tres cantidades de (21) para algún $L$ fijo. Para la vuelta se elige $L$ suficientemente grande en función del margen de $w$. El caso de $J_L$ solo requiere encontrar un segundo sitio. De manera explícita se pide una cota inferior para
$$
 \frac1{nZ}\sum_p\sum_{x\in I_p}d(x)\,
 \mathbf E_{r\mid p}
 1_{\{\exists\, k\ne0:\ x+kpr\in I,\ D(x+kpr)\ge2\}} .                    \tag{22}
$$
El otro compañero es automáticamente distinto de los compañeros originales de $x$, porque $0<|k|<n^u$ y $r>n^v$. La posibilidad de elegir $r$ sin relación con las opciones de ninguna franja alta reduce lo que hay que exigirles. No se puede sumar el grado en el otro sitio sin limitarlo, pues podría cobrar repetidamente el mismo éxito. La cota superior de (21) no se deduce de una cuenta de parejas en un sistema de subconjuntos arbitrarios, ya que (10) usa las progresiones auténticas.

Si un margen fijo $\eta>0$ en $w$ se obtiene mediante este ensayo, o si se separa (2) de su extremo para todo $n$ grande y alguna $\sigma$, queda $\limsup\varepsilon_n<1/e$. En efecto (2) y su recíproco excluyen una subsucesión con $w\to0$ en el segundo caso. En el corte $\exp(-1-\eta/2)<1/e$ se dispone de las clases de esta franja y se tienen a lo sumo $(1+\eta/2+o(1))n$ aciertos por la suma de recíprocos de primos y el redondeo $O(\pi(n))$. El exceso no disminuye al añadir clases. Quedan huecos, y por monotonía el límite superior es a lo sumo ese corte. La conclusión es condicional. Aquí $w\le Z/2=(s^2+o(1))/2$ y por los exponentes esta franja no basta por sí sola para la meta $0{,}36$.

## 7. Ensayos de falsación y separación de los criterios

### 7.1. El coste binario y la clase única

Con todas las clases cero se tiene $D\le2$ en $I$, ya que $3u>1$. Así $w=Z/2$, y $g$ no da una sucesión de densidades del extremo de §1. Con una medida uniforme en una única fila $I_p$, la entropía relativa respecto de $I$ es $\log p+o(1)$, no tiende a cero. Hay un ensayo más exigente. Pongo $f=1+t_n(X_p-E X_p)$ con $t_n=\sigma/\sqrt{E X_p(1-E X_p)}$. Cumple las dos condiciones de §1 por el argumento de truncado, con norma de $f-1$ exactamente $\sigma$. Pero $h_p\sim\sigma\sqrt p$ y su término binario es $O((\log p)/\sqrt p)$. Para $q\ne p$ el resto chino da $h_q\ll(1+\sqrt p)q/n$, luego la suma de todos los costes es $o(1)$. En la prueba cuadrática $\sum h_q^2/q$ el solo término de $p$ tiende a $\sigma^2$. Esta diferencia impide sustituir en (2) el coste logarítmico por la aproximación de Taylor cuadrática sin controlar la cola.

Para conjuntos sin progresiones sí hay ejemplos de ganancia total grande con coste global pequeño. En la variante afín del [modelo de ternas](../../../concentracion/ronda8/campoTernas.md), §§1–2, el espacio tiene tamaño $q^{19}$. Cada etiqueta tiene probabilidad $q^{-7}$, y el grado es $q-1$ en el conjunto $H$ de medida $q^{-2}$ y a lo sumo uno fuera de él. El contacto con $H$ tiene fracción $1/q$ dentro de cada etiqueta. Se ve directamente en los parámetros libres de la fila, donde se exige un valor de $Z$ y se dispone de $q$ posibilidades uniformes. Doy a los sitios la densidad $f=1+\sigma(q1_H-1/q)$. Tiene media uno, es positiva eventualmente, $E\Phi(f)=O_\sigma((\log q)/q)$ y $\|f-1\|_2^2=\sigma^2(1-q^{-2})$. La probabilidad de cada etiqueta se multiplica por $1+\sigma(1-1/q)$. Con las $(q-1)q^6$ preguntas binarias se obtiene $\Phi(1+\sigma)+o(1)$. Restringiendo las etiquetas a una fracción fija $c$ queda $c\Phi(1+\sigma)+o(1)$ sin cambiar la ley. Estas son preguntas por etiquetas del modelo, no restos de enteros en primos distintos.

### 7.2. Una fila con todos los recuentos por bloques y ambigüedad casi segura

Esta vez mantengo los índices enteros de una **sola** fila $I_p$, sus compañeros, el número de sitios exigido por cada compañero y la unicidad de las ternas que contienen $p$. Se rompe la forma de progresión de los compañeros. Para cualesquiera elecciones iniciales y cualquier $p$ puedo además conservar el número de aciertos de cada compañero en **cada uno** de $\lfloor n^\xi\rfloor$ bloques consecutivos de tamaños lo más iguales posible, para cualquier $0<\xi<3u-1$ fijo. El soporte de $d$ en la nueva fila ocupa proporción $o(1)$, pero para $L=5$ la probabilidad condicional de un segundo sitio tiende a **uno**, para todo primo $M_p/5<r\le2M_p/5$. El error mínimo y la entropía sí tienden a cero. Se pueden distinguir, por tanto, un sitio alternativo y una cantidad apreciable de incertidumbre cuando se dejan de exigir las progresiones.

Numero la fila de $0$ a $m-1$, con $m=M_p+O(1)$. Tomo $B$ producto de los primos $\le\log\log n$. Entonces $B\to\infty$, $B=n^{o(1)}$ y $\varphi(B)/B\to0$, pues el inverso de ese cociente es al menos la suma armónica hasta $\log\log n$. En los índices fijo
$$
                  C=\{i:B\mid i\},\qquad A=\{i:(i,B)=1\}.
$$
En cada bloque de tamaño $m_0\asymp M_p n^{-\xi}$ hay $c_0\sim m_0/B$ sitios de $C$ y $a_0=o(m_0)$ de $A$. Los compañeros $q\ne p$ son las etiquetas. Cada una aporta tantos usos en el bloque como sitios tenía inicialmente allí, $m_0/q+O(1)$ por el paso $q$. Hay un total $k_0=(s+o(1))m_0$ de usos, pues $n^v=o(m_0)$, y en **toda la fila** hay a lo sumo $K=\lceil M_p/n^u\rceil+2$ usos por etiqueta.

En cada bloque coloco una etiqueta en cada sitio de $A$. Para los de $C$ quiero el mismo número
$$
            b_0=\left\lfloor\frac{k_0-a_0-F}{c_0}\right\rfloor,
                 \qquad F=100 K^2 B^2 .
$$
Se tiene $F/m_0\ll n^{1-3u+\xi}B^2=o(1)$ y $b_0\sim sB$, uniformemente. Se pueden colocar las etiquetas una a una. Dentro del sitio actual prohíbo repetir una o usar una que ya se haya encontrado con una de las elegidas en este sitio en cualquier punto anterior de la fila. Hay a lo sumo $2B$ ya elegidas para $n$ grande, cada una con a lo sumo $K$ usos y a lo sumo $2B$ compañeras por uso. Las prohibiciones cuestan $\le 2B(1+2BK)K<F$ usos en el bloque. Quedan más de $F$ mientras se está llenando $C$. Al final sobran menos de $F+c_0=o(m_0)$ usos. Los sitúo en índices vacíos distintos. Así ninguna pareja de etiquetas aparece junta dos veces.

Casi todos los usos están en $C$ y se usa un conjunto de índices de densidad decreciente. Desde cada $i\in C$ al menos uno de $i\pm r$ está en la fila y es de $A$, porque $2r<m-1$ para $n$ grande y $r>B$. Da un segundo sitio. A la vez los índices de $C$ son distintos módulo $r$, pues la diferencia de dos de ellos que coincidan debe ser múltiplo de $Br>m$. Se puede adivinar privilegiando el candidato de $C$ cuando exista. La probabilidad de error tiende a cero y, con un número acotado de candidatos, también la entropía por la cuenta del indicador de error de §4.

La obstrucción desaparece para las progresiones verdaderas aun antes de (10). Para cada compañero el número de sus aciertos en $C$ es $\le M_p/(qB)+O(1)$ por coprimalidad, así que entre todos solo se lleva a $C$ una proporción $o(1)$. El ejemplo separa la regularidad en bloques del control de residuos. No pretende construir simultáneamente todas las filas de un modelo alternativo.

## 8. Comprobaciones y relevo

La [ficha de reserva](../../../docs/research/priority-state.json) de B-292 tiene clave de encargo `392c5aa300e999fd97f777c0e7d170e0f0c0d5de46308860d53db592f3a551d8`. En la revisión de base para entrega, la referencia local main era `356731a77d8a54daffe3413bd18ef2424a9fc2db` (106/13/212), sin remoto. Sin cambios en la ficha ni en los archivos de sus fuentes y pruebas frente a la copia. Sin dependencia nueva de Lean. Los antecedentes de enfoque que no se usan como premisas se consultaron parcialmente, en particular las versiones de [B-277](../cuadrado_uniforme/alcance.md), [B-273](../energia_breve/alcance.md) y [B-281](../tercero_recortado/informe.md). Para el §1 se rehace el argumento de [B-266, §1](../operador_filas/informe.md), SHA-256 del informe `f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121`. La premisa especializada para (17) es B-253 (1) con $P$ real, SHA-256 del informe `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1`. No se necesita esa premisa en (2), (8)–(16) ni (21)–(22).

Ejecuté los seis controles de la ficha y [el control nuevo](verificar.py), en Python normal y con `-O`, en cada caso sin opciones y con `--self-test`. Salidas esperadas 0 y 10. En la copia pasaron también la compuerta del paquete sin recibo, `git diff --check` y el control público. El control nuevo dio en ambos intérpretes
~~~text
CONTROL_OK canales (936, 37, 3336) fila (140, 840, 117, 65520, 3710)
VIOLATION: muestreo de parejas 120 240
~~~

* En $n=4789$ se comprueban cuatro elecciones en $17,19,23,29$, incluidas las clases de cero y las de uno. Se consideran $L=2,3,4,5$. Las 936 combinaciones de elección, fila, $L$ y primo de consulta se recorren con multiplicidad. El programa recompone las proyecciones por el teorema chino y por incidencias. Comprueba exactamente la suma sin diagonal, las dos expansiones del solapamiento, la cadena de entropías y el término de mezcla con un corte finito. Las identidades de logaritmos se comparan por exponentes enteros de primos. En 37 casos son estrictas las dos comparaciones entre el recuento de errores, el de ambigüedades y la suma de las masas alternativas por cada sitio posible. El total 3336 cuenta ambigüedades con el peso entero de las parejas. El mutante da a cada sitio con compañero un uso extra por fila, violando (5).
* En la fila modificada de 4200 índices uso los primos entre 67 y 839, cuatro bloques y $B=30$. La disponibilidad se comprueba directamente, con cuatro etiquetas en cada sitio de $C$ en lugar de la elección asintótica de $b_0$. Se conservan las cuentas por bloque y las 840 parejas internas del nuevo núcleo de 140 sitios son distintas. Para los 117 módulos de consulta, todas las $65520$ incidencias del núcleo tienen un candidato de $A$ a distancia de un módulo. El recuento análogo sobre los índices de $C$ en la distribución original es 3710. Estos últimos dos recuentos tienen denominadores potencialmente distintos y no se usan como comparación de probabilidades.

Los tamaños de los ensayos no imponen todos los exponentes del régimen asintótico. Los cálculos contrastan identidades y casos de error. No verifican las estimaciones uniformes ni una cota nueva.

**Siguiente ensayo.** En (22) separar las alternativas según la etiqueta que las ocupa y distinguir la suma de pesos del número de sitios distintos. En particular, el ejemplo de §7.2 prohíbe deducir la misma cota para $J_L$ de recuentos de compañeros por bloques e inyectividad de parejas. Se necesita aprovechar la regularidad residual. Para obtener un margen basta una sola escala fija, sin elegir las clases altas ni pedir que un sitio alternativo lleve una etiqueta de la elección original de otro primo alto.
