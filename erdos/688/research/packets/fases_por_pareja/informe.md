# B-298 · Las fases de las parejas cuando se conservan los pasos exactos

Orquestador, producción `fases_por_pareja`, lote 170 del 27 de diciembre de 2026 UTC. Base `3c57ef63378d9b73c26c87995dd76f3564828e58`, copia `d3823fe74d5663cc216faf248f0e1eb75a4efa2e`, versiones 108/13/220. Prueba escrita de autor.

**Pregunta.** ¿Impide la evolución aritmética de las parejas que la pérdida tienda a cero? Parto de la fase $e(h(x-a_{pq})/(pq))$ de cada pareja y la sigo cuando $x$ se mueve por la fila de $p$. El ensayo es separar muchos productos mediante los mismos desplazamientos para todas las filas. El control de un único valor propio falla si se toma un centro común. El criterio de parada es obtener una pérdida fija o aislar una propiedad que discrimine ese ejemplo y que no se siga de la prueba matricial del §7 de [B-295](../rango_producto/informe.md).

**Resultado.** Una pérdida que tiende a cero exige muchos valores singulares que crecen, incluso al **conservar cualquier proporción fija de las filas elegida al final**. La matriz se calcula con las clases de las parejas y su paso exacto. No exige conocer de antemano los puntos de gran multiplicidad.

* Con todos los desplazamientos consecutivos, (4) exige muchos valores grandes y da además una cota para la suma que queda después de descartar los mayores. La prueba cabe en los §§1–3.
* Hay una lista más corta en la que se puede exigir lo mismo para una proporción de valores tan próxima a uno como se desee. En (5) la **misma lista** sirve para todas las maneras de conservar filas, incluso mirando la matriz entera. Los §§4–6 demuestran la simultaneidad.
* En (20) uso una sola matriz de fases, sin lista elegida. Sin retiradas su Gram tiene las entradas explícitas de (21), que se anulan salvo en intervalos cortos de frecuencias. El ejemplo del centro común del §8 justifica ensayar las retiradas.

La cota superior necesaria en una fracción del espectro sigue abierta. Los resultados son condiciones necesarias y criterios suficientes separados. No se ha rebajado $1/e$.

## 1. Clases, desplazamientos y enunciados

Fijo
$$
 u=0{,}368,\quad v=0{,}369,\quad R=n^u,\quad P=n^v,\quad
 M=\lfloor n/P\rfloor,\quad L=n/P^2,\quad T=P^3/n,\quad \ell=\log n .
$$
Así $L^2=n^{0{,}524}$, $M\sim L^2 T$ y $T=n^{0{,}107}$. Sean $\mathcal P,\mathcal Q$ cualesquiera dos conjuntos disjuntos de primos de $(R,P]$, con $s_{\mathcal P}=\sum_{\mathcal P}1/p\ge s_0$ y $s=\sum_{\mathcal Q}1/q\ge s_0$ para una constante fija $s_0>0$. Se pueden tomar, por ejemplo, las dos mitades en los exponentes. En cada primo se elige una clase. Se definen en **todos** los enteros
$$
 X_p(x)=1_{x\equiv a_p\bmod p},\quad
 D_{\mathcal P}=\sum_{\mathcal P}X_p,\quad D_{\mathcal Q}=\sum_{\mathcal Q}X_q,\quad
 D=D_{\mathcal P}+D_{\mathcal Q},\qquad w=\frac1n\sum_{x\in I}(D(x)-1)_+
$$
con $I=[1,n]\cap\mathbb Z$. Elegimos $1\le a_p\le p$. Las constantes implícitas pueden depender de $s_0$ y, donde se especifique, de las proporciones fijas. Para el límite en (5) tomamos una sucesión cualquiera con $w\to0$.

Una fila es **una incidencia de $\mathcal P$**, es decir, un par $(p,k)$ con $p\in\mathcal P$, $k\in\mathbb Z$ y $x=a_p+pk\in I$. Un mismo entero puede dar varias filas. Para $p$ fijo el conjunto de índices $k$ es $I_p=[0,m_p-1]\cap\mathbb Z$, con $m_p=M_p+O(1)$, $M_p=n/p$. Usaré
$$
 d_p(l)=D_{\mathcal Q}(a_p+pl)
       =\sum_{q\in\mathcal Q}1_{l\equiv c_{pq}\bmod q},\qquad
 c_{pq}\equiv(a_q-a_p)\overline p \pmod q.                              \tag{1}
$$
La barra es el inverso en el módulo indicado. Dada una lista $\mathcal J$ de $J$ desplazamientos $t_i\in[0,M-1]\cap\mathbb Z$, considero la matriz
$$
 Y_{\mathcal J}((p,k),i)=n^{-1/2}(d_p(k-t_i)-s).                          \tag{2}
$$
En (2) se mantiene la extensión de las clases aunque $k-t_i\notin I_p$. Se usa la norma euclídea con medida de conteo. Sea $A$ una matriz diagonal de pesos $0\le A_{p,k}\le1$ y sea
$$
                   \rho(A)=\frac1n\sum_{p,k}A_{p,k}\ge\eta>0 .           \tag{3}
$$
La masa disponible es $s_{\mathcal P}+o(1)$. Fijo $0<\eta<s_0$. Escribo $\sigma_j$ para el valor singular de índice $j$ en orden **decreciente**, con primer índice uno y ceros al final.

### Todas las columnas

Sea $Y$ la matriz de (2) para $0,\ldots,M-1$. Existen constantes $c_1,c_2>0$ tales que para todo $n$ grande, toda asignación y todo $A$ de (3), con $r=\lfloor c_1 L^2\ell/w\rfloor$,
$$
 1\le r<M,\qquad
 \sum_{j>r}\sigma_j(\sqrt A\,Y)^2\ \ge\ c_2\,M/w,\qquad
 \sigma_{r+1}(\sqrt A\,Y)^2\ \ge\ c_2/w .                               \tag{4}
$$
El mismo resultado vale al imponer en las filas $k\ge M-1$, para lo que basta suprimir la parte inicial de cada $I_p$ al aplicar el argumento. En total se suprimen $o(n)$ filas. Así, en esta última versión solo se evalúan las clases dentro de $I$.

### Sublistas con casi todo el espectro grande

Si $w\to0$, para todo $0<\theta<1$ fijo hay constantes $c_3,c_4>0$ tales que, dado **cualquier** entero
$$
 \lceil L^2\rceil\le J\le c_3 L^2/w,
$$
se puede elegir una lista de $J$ desplazamientos **distintos**, conociendo las clases pero antes de $A$, que da para todo $A$ de (3)
$$
             \sigma_{\lfloor\theta J\rfloor+1}(\sqrt A\,Y_{\mathcal J})^2
                         \ \ge\ c_4/w .                                 \tag{5}
$$
También aquí se pueden conservar solo los índices $k\ge M-1$. La distinción entre (4) y (5) es cuantitativa y de orden de elección. En (4) el número garantizado de valores es mayor. En (5) la matriz tiene menos columnas y se puede exigir que casi todas las direcciones tengan coste alto, con la lista ya fijada al elegir los pesos.

**Paso al problema.** En particular, si para cada asignación y todo $n$ grande en dos bandas fijas se hallase un $A$ de (3) con $\sigma_{\lceil L^2\ell\rceil}(\sqrt A\,Y)$ uniformemente acotado, (4) excluiría toda sucesión con $w\to0$. En (5) bastaría, por ejemplo, acotar la mediana para toda lista de tamaño $\lceil L^2\rceil$, con permiso para elegir $A$ mirando la lista. En cualquiera de los casos existiría $\epsilon>0$ con $w\ge\epsilon$ uniformemente. Si la cota solo se obtiene con libertad para decidir las dos familias viendo las clases en toda la banda, se aplica a la pérdida de la banda entera, que domina la de las dos familias. Por encima del corte $\exp(-1-\epsilon/2)$ la capacidad dividida por $n$ es $\le 1+\epsilon/2+o(1)$. Toda asignación dejaría al menos $(\epsilon/2-o(1))n$ huecos, lo que da $\limsup\varepsilon_n\le \exp(-1-\epsilon/2)<1/e$. La contradicción que falta sería de primer orden.

## 2. Tamaños y norma de la convolución

Se tiene $|\mathcal P|,|\mathcal Q|\ll P/\ell$ y $s+s_{\mathcal P}\le\log(v/u)+o(1)<1/10$. En efecto, los primos en $(m,2m]$ dividen $\binom{2m}m\le4^m$, de donde $\sum_{p\le x}\log p\ll x$ por escalas y $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En $\log(\lfloor x\rfloor!)$, las potencias de orden $\ge2$ cuestan $O(x\sum_{j\ge2}\log j/(j(j-1)))$ y la sustitución de las partes enteras del orden uno por las razones cuesta $O(x)$. Comparando con la integral de $\log t$ se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por sumación parcial, $\sum_{n^a<p\le n^b}1/p=\log(b/a)+O(1/\ell)$ para $a,b$ fijos positivos, y el error por redondeo de los tamaños de las clases en la estimación de la capacidad es $O(n/\ell)$.

Sea
$$
 v_p(l)=1_{I_p}(l)1_{d_p(l)>0},\qquad w_p=M_p^{-1}\sum_l v_p(l).
$$
Las siguientes estimaciones serán útiles.
$$
 \sum_{p\in\mathcal P} w_p/p\le w,\qquad
 w_p\gg\ell^2/T,\qquad w\gg\ell^3/T.                                   \tag{6}
$$
La primera desigualdad cuenta $D_{\mathcal P}$ en puntos con $D_{\mathcal Q}>0$. En la fila de $p$, $\sum_{I_p} d_p=M_p s+O(1+|\mathcal Q|)$ y $\sum_{I_p} d_p^2\ll M_p+|\mathcal Q|^2$. Dos primos distintos de $\mathcal Q$ no pueden coincidir dos veces allí pues $p q r>n$. Cauchy da la segunda estimación. Al sumar las dos cuentas sobre $p$, las incidencias ponderadas por $d_p$ suman $(s_{\mathcal P}s+o(1))n$ y las ponderadas por $d_p^2$ suman $O(n+P^3/\ell^3)$. Cauchy y la primera estimación prueban la tercera.

Tomo $\psi_p(l)=1$ para $|l|\le2\lceil M_p\rceil$, cero para $|l|\ge3\lceil M_p\rceil$ y lineal en cada tramo intermedio. Con $e(t)=\exp(2\pi i t)$ y $\widehat f(\alpha)=\sum_l f(l)e(-\alpha l)$, se cumple
$$
 \sup_{p,\alpha}|\widehat{\psi_p(d_p-s)}(\alpha)|\ll P,\qquad
 \sup_{p,\alpha}|\widehat{1_{I_p}(d_p-s)}(\alpha)|\ll P\ell .            \tag{7}
$$
Se usa el cálculo por fila de [B-295, (10)](../rango_producto/informe.md), aquí con el detalle del suavizado. Por dos diferencias finitas, la transformada de $\psi_p$ está acotada por $C M_p(1+M_p\|\alpha\|)^{-2}$ con distancia al entero más próximo. Para el intervalo se usa el exponente uno por una diferencia. Por (1), $d_p-s$ tiene por frecuencias las $h/q$, $1\le h<q$, con coeficientes de módulo $1/q$. En el bloque $B_0<q\le 2B_0$ esos puntos distan al menos $1/(4B_0^2)$ en el círculo. Ordenando por distancia a $\alpha$, el coste de los dos primeros es $O(M_p/B_0)$. El de los demás es
$$
 \ll \frac{M_p}{B_0}\sum_{a=1}^{4\lceil B_0\rceil^2}
       \big(1+c M_p a/B_0^2\big)^{-b}
 \ll \begin{cases} B_0& b=2,\\ B_0\ell& b=1.\end{cases}
$$
Las sumas diádicas dan (7) porque $M_p/R\le n/R^2<P$.

## 3. Prueba para todos los desplazamientos

Para $k\in I_p$ y $0\le t<M$ se tiene $\psi_p(k-t)=1$. La norma de operador del bloque de $Y$ de filas de $p$ es a lo sumo $C P/\sqrt n$ por (7) y Parseval para la convolución. Sumando cuadrados sobre $p$,
$$
                        \|Y\|_{\rm op}^2\ll T/\ell .                    \tag{8}
$$
Pongo $V((p,k),t)=n^{-1/2}v_p(k-t)$ para $k\ge M-1$ y cero en las otras filas. La primera parte de (6) da $\|V\|_F^2\le Mw$, con $\|\cdot\|_F$ la norma de Frobenius. En la traza de $V^*AY$, cada fila con $k\ge M-1$ aporta, antes del peso $A_{p,k}/n$,
$$
 \sum_{0\le t<M} v_p(k-t)(d_p(k-t)-s)
 \ \ge\ (1-s)\sum_{0\le t<M}d_p(k-t)
 \ \ge\ (1-s)(Ms-|\mathcal Q|).
$$
La primera desigualdad vale término a término. Por (3) y $M|\mathcal P|/n\ll1/\ell$, se concluye
$$
                  \operatorname{tr}(V^*AY)\ge c\,M                    \tag{9}
$$
con $c>0$ independiente de los pesos. Se puede poner a cero en $Y$ la parte que no usa $V$.

Por Cauchy, $\|\sqrt A\,Y\|_F^2\ge c^2 M/w$. Cada valor singular al cuadrado es $\le C T/\ell$ por (8). Descontar $r$ de ellos cuesta $\le c_1 C M/w$ salvo un factor $1+o(1)$. Así se obtiene (4) con $c_1$ suficientemente pequeño. Que $1\le r<M$ para $n$ grande resulta de (6) y la cota trivial $w\le s+s_{\mathcal P}+o(1)$.

La estimación de la energía total también se podría demostrar por los recuentos en cada tramo de $M$ columnas. Para una lista corta y el índice $\lfloor\theta J\rfloor+1$ hace falta controlar lo que ocurre **entre** columnas. Es el propósito de los tres apartados siguientes.

## 4. Elección de las columnas cortas y de los vectores de prueba

Trabajaré inicialmente con $N=2J$ desplazamientos $t_i$ independientes y uniformes en $\{0,\ldots,M-1\}$. Se eliminarán las repeticiones al final. De (6),
$$
        2L^2\le N\le 2c_3 L^2/w\ll M/\ell^3 .
$$
En los §§4–6 se conservan solo $K_p=\{k\in I_p:k\ge M-1\}$. Poner cero en otras filas solo baja las normas de imágenes. Las matrices por bloque de primo de §§4–5 se definen **sin** normalizar por $\sqrt n$.

**Concentración elemental de sumas de matrices.** Para matrices hermitianas positivas semidefinidas aleatorias independientes $H_i$ de orden $d$, $\|H_i\|_{\rm op}\le b$ casi seguramente, $b>0$, escribo $\mu=\sum_i\|\mathbf E H_i\|_{\rm op}$. Para todo $a>0$,
$$
 \Pr\!\left(\left\|\sum_i H_i\right\|_{\rm op}>
                       (e-1)\mu+ba\right)\le d\,e^{-a}.                 \tag{10}
$$
Aquí $e$ sin argumento es el número de Euler. En efecto $e^{H_i/b}\le I+(e-1)H_i/b$ en el orden de formas, por convexidad escalar y el teorema espectral. La desigualdad de Golden–Thompson en dimensión finita, $\operatorname{tr}e^{U+V}\le\operatorname{tr}(e^U e^V)$ para $U,V$ hermitianas, permite condicionar al pasado y mayorar la esperanza de la traza exponencial en cada paso por la anterior multiplicada por $\exp((e-1)\|\mathbf E H_i\|_{\rm op}/b)$. Partiendo de $d$ y aplicando Markov se obtiene (10). Se trabajará con $a=40\ell$ y órdenes menores que $n^2$.

Para completar esta aplicación de Golden–Thompson, para $X,Y$ positivas definidas y $j$ entero positivo,
$$
 \operatorname{tr}(XY)^{2j}\le\operatorname{tr}((XY)^*(XY))^j
                         =\operatorname{tr}(X^2Y^2)^j.
$$
Aquí y en esta línea la potencia se toma **dentro** de la traza. En una base ortonormal de Schur de $C=XY$, la diagonal contiene los valores propios $\lambda_i$, que son positivos pues $C$ es semejante a $X^{1/2}YX^{1/2}$. Se tiene $|\lambda_i|^{2j}\le\langle e_i,C^*C e_i\rangle^j\le\langle e_i,(C^*C)^j e_i\rangle$ por Cauchy y convexidad sobre la medida espectral. La igualdad sale por ciclicidad. Para $m$ potencia de dos se itera la desigualdad con $X=e^{U/m},Y=e^{V/m}$ hasta llegar a $\operatorname{tr}(e^U e^V)$. El producto inicial elevado a $m$ tiende a $e^{U+V}$, ya que cada factor $e^{U/m}e^{V/m}$ difiere de $e^{(U+V)/m}$ en $O_{U,V}(1/m^2)$ por las series. La suma telescópica de los $m$ cambios es $O_{U,V}(1/m)$ por la cota exponencial de las normas.

**Dos preparaciones.** Uso en cada primo el ciclo de tamaño $m'_p=16\lceil M_p\rceil$. Las funciones de soporte en $[-3\lceil M_p\rceil,3\lceil M_p\rceil]$ se insertan en él con su origen habitual. La transformada en el ciclo se escribe con suma y sin normalizar. Su norma supremo se indica por $\|\widehat f\|_\infty$. Para cualquier función real del ciclo, escribo $f_t=(f(k-t))_{k\in K_p}$. Por la diagonalización de la convolución circular,
$$
 \|\mathbf E_t f_t f_t^*\|_{\rm op}\le \|\widehat f\|_\infty^2/M,\qquad
 \max_k\mathbf E_t |f(k-t)|^2\le\|f\|_2^2/M .                            \tag{11}
$$
La primera desigualdad sale al completar, con matrices positivas, la suma sobre $t$ a todo el ciclo.

Formo
$$
      y_p(l)=\psi_p(l)(d_p(l)-s)1_{d_p(l)\le 3\sqrt P}.
$$
En el soporte de $\psi_p$, dos primos distintos de $\mathcal Q$ no pueden coincidir dos veces, pues $6\lceil M_p\rceil<R^2$ para $n$ grande. En el conjunto de los $b'$ índices de ese soporte con $d_p>3\sqrt P$, llamo $D'$ a la suma de $d_p$ y $r_q$ al número de aciertos de $q$. Dos índices diferentes no comparten más de un $q$. Por Cauchy,
$$
 (D')^2/|\mathcal Q|\le \sum_q r_q^2\le D'+(b')^2,\qquad
 D'\ge3\sqrt P\, b' .
$$
En particular $D'\le2|\mathcal Q|$. La alteración de la transformada de (7) es $\ll|\mathcal Q|$ en toda frecuencia. Entonces
$$
          \|y_p\|_\infty\ll\sqrt P,\qquad
          \|\widehat y_p\|_\infty\ll P.                                \tag{12}
$$

Por otra parte, en $v_p$ retiro las $B=\lceil n^{0{,}42}\rceil$ mayores frecuencias en módulo de la transformada, incluyendo las opuestas para conservar valores reales. Escribo $v_p=v_p^-+v_p^+$ con $v_p^+$ la parte retirada. Parseval y Cauchy dan
$$
 \|v_p^\pm\|_2^2\le M_p w_p,\quad
 \|\widehat v_p^-\|_\infty^2\ll M_p^2 w_p/B,\quad
 (m'_p)^{-1}\sum_\xi|\widehat v_p^+(\xi)|\ll\sqrt{B w_p},\quad
 \|v_p^-\|_\infty\ll1+\sqrt{B w_p}.                                     \tag{13}
$$
Esta retirada solo afecta al testigo de la prueba. Se mantienen los desplazamientos compartidos y la matriz verdadera de (2).

Sea $V_p$ la matriz de columnas $(v_p^-)_{t_i}$ y $Y'_p$ la de columnas $(y_p)_{t_i}$. Con probabilidad $1-o(1)$ se cumplen simultáneamente
$$
 \|V_p\|_{\rm op}^2\ll \frac{N M_p^2 w_p}{B M},\qquad
 \max_k (V_p V_p^*)_{kk}\ll\frac{N M_p w_p}{M}.                          \tag{14}
$$
Aplicamos (10) a los productos columna por su adjunta y, separadamente, a los cuadrados de cada entrada de una fila. Los términos de esperanza son los de (11) y (13). Los términos restantes son $O(\ell M_p w_p)$ y $O(\ell(1+B w_p))$. Caben por $N\gg n^{0{,}524}$, $w_p\gg \ell^2/T$ y $M_p\ge M$. Basta sumar las probabilidades de fallo para todos los $p$ y $k$. También (14) domina las matrices obtenidas conservando cualquier subconjunto de las columnas.

## 5. Comparación simultánea en todos los pesos

Para $\alpha_p=(A_{p,k})_{k\in K_p}$, sea $A_p=\operatorname{diag}\alpha_p$. Considero
$$
             H'=\frac1n\sum_p V_p^* A_p Y'_p,\qquad
             \rho'=\frac1n\sum_p\sum_{k\in K_p} A_{p,k}.
$$
Probaré que, con probabilidad $1-o(1)$, **para todo** $0\le A\le I$ diagonal a la vez,
$$
          \frac1N\|H'-s\rho' I_N\|_F^2\ \le\
                      C\,Nw/L^2+o(1).                                  \tag{15}
$$
La constante y el error se pueden tomar independientes de $c_3\le1$. El error tiende a cero para toda sucesión del enunciado de (5).

### 5.1. Diagonal

En el ciclo defino
$$
 g_p=1_{I_p}(d_p-s)-1_{I_p}d_p1_{d_p>3\sqrt P}-v_p^+y_p.
$$
Así
$$
 v_p^- y_p=s1_{I_p}+g_p-s v_p1_{d_p\le3\sqrt P}.
$$
La última función, con signo menos, afecta a cada entrada diagonal de $H'$ en a lo sumo $s w$, por (6). El primer término da $s\rho'$ pues $k-t_i\in I_p$ si $k\in K_p$. Para la parte restante se tiene
$$
              \|\widehat g_p\|_\infty\ll P\sqrt B,\qquad
              \|g_p\|_2^2\ll P M_p .
$$
En la transformada se usa (7), el coste $D'$ y para el producto la última cota de transformada en (13) con (12). En la norma dos se usa la identidad anterior y (12)–(13).

Por (10)–(11) para los productos de columnas $(g_p)_{t_i}$ por su adjunta, con probabilidad $1-o(1)$ para todo $p$ y todo $\alpha_p$ de entradas en $[0,1]$,
$$
 \frac1N\sum_i|\langle\alpha_p,(g_p)_{t_i}\rangle|^2
       \ll M_p(P^2 B/M+P M_p\ell/N)=o(M_p^2).
$$
En efecto $P^2 B/M^2=O(n^{-0{,}104})$ y $P\ell/N=o(1)$. Al tomar raíces, multiplicar por $1/n$ y sumar por $p$, la desigualdad triangular da $o(1)$ para el error cuadrático medio en raíz. Esto da la contribución diagonal de (15).

### 5.2. Fuera de la diagonal

Hago una partición independiente de los índices en $E,F$ lanzando una moneda por índice. Para $p$ fijo y $V_{p,E}$ las columnas de $V_p$ con índice en $E$, considero
$$
 D_{p,j}=\operatorname{diag}((y_p)_{t_j}),\qquad
 X_{p,j}=D_{p,j} V_{p,E} V_{p,E}^* D_{p,j},\quad j\in F .
$$
Condiciono solo a la partición y a los desplazamientos de $E$. Fuera de un suceso de probabilidad $o(1)$, $V_{p,E}$ tiene las dos cotas de (14) para todo $p$. Esas cotas para $E$ son observables con los datos condicionados. Los $X_{p,j}$ son ahora independientes en $j$ para cada $p$. Por (12) y (14),
$$
 \|X_{p,j}\|_{\rm op}\ll P\,\frac{N M_p^2 w_p}{B M},\qquad
 \|\mathbf E X_{p,j}\|_{\rm op}\ll \frac{P^2}{M}\,\frac{N M_p w_p}{M}.
$$
Para la segunda cota, para cada columna $v$ de $V_{p,E}$ escribo $D_{p,j}v=\operatorname{diag}(v)(y_p)_{t_j}$. Por (11)–(12), la esperanza del producto por su adjunta es a lo sumo $(C P^2/M)\operatorname{diag}(|v|^2)$ en orden de formas. Al sumar se usa la segunda cota de (14).

Así (10) implica, para todos los $p$ a la vez con probabilidad $1-o(1)$,
$$
 \left\|\sum_{j\in F}X_{p,j}\right\|_{\rm op}
 \ll \frac{P^2 N^2 M_p w_p}{M^2}
      +\ell P\,\frac{N M_p^2 w_p}{B M}
 \ll \frac{P^2 N^2 M_p w_p}{M^2}.
$$
El cociente del segundo término por el primero es $\ell M_p M/(B N P)\ll\ell n^{-0{,}05}$. Aplicando la forma a $\alpha_p$, se sigue
$$
 \sum_{i\in E,\ j\in F}\left|(V_p^* A_p Y'_p)_{ij}\right|^2
                 \ll N^2 M_p^2 w_p/L^2 .                               \tag{16}
$$

Se puede suprimir la partición sin pagar un factor logarítmico ni fijar los pesos antes de elegir los desplazamientos. Por Markov, salvo probabilidad $o(1)$ en los desplazamientos, la probabilidad condicional de particiones malas para (16), conjuntamente en $p,\alpha_p$, es $\le1/8$. Fijo tales desplazamientos. Si $S$ es la suma del lado izquierdo sobre **todos** $i\ne j$ para cualesquiera $p,\alpha_p$, la media del lado izquierdo sobre las particiones es $S/4$. Las malas aportan como máximo $S/8$ y las buenas están acotadas por (16). Con un factor ocho se obtiene (16) para $S$. Tras tomar raíces y sumar con factor $1/n$, Cauchy da
$$
 \left(\sum_{i\ne j}|H'_{ij}|^2\right)^{1/2}
 \ll (N/L)\sum_p\sqrt{w_p}/p\ll (N/L)\sqrt w .
$$
Con la diagonal esto prueba (15).

## 6. Reponer todos los puntos y extraer la lista

El número esperado de parejas de índices coincidentes en su desplazamiento es $O(N^2/M)=o(N)$. Se puede fijar una realización con (14)–(16) y al menos $J$ valores distintos. Conservo $J$ de esos índices y renombro las matrices. Se mantiene la cota de (14) con una constante absoluta adicional. El error cuadrático total de (15) no aumenta al tomar la submatriz principal. En particular, el error dividido ahora por $J$ es $\le C' J w/L^2+o(1)$.

Sea $V$ la unión vertical de los $V_p/\sqrt n$ restringidos a la lista, completada con ceros en las filas iniciales. Por (13) y (6), $\|V\|_F^2\le Jw$. Para $H=V^* A Y_{\mathcal J}$ y cualquier proyección ortogonal $\Pi$ en las $J$ coordenadas,
$$
             \frac1J\left|\operatorname{tr}\Pi(H-H')\right|
                       \ll\frac{\sqrt{Jw}}{L\ell^{3/2}}=o(1).            \tag{17}
$$
En efecto, para cada fila y cada columna, la entrada de $V_p\Pi$ queda acotada por la norma de esa fila de $V_p$, que es $O(\sqrt{J M_p w_p/M})$ por (14). En $K_p$ la única diferencia de la señal respecto a $y_p$ proviene de los $d_p>3\sqrt P$. Por columna y primo la suma de los módulos cambiados antes de normalizar es $O(|\mathcal Q|)$, por la cota para $D'$. La traza por columna, después de normalizar, queda por tanto acotada por
$$
 \ll \frac{|\mathcal Q|\sqrt J}{n}
       \sum_{p\in\mathcal P}\sqrt{M_p w_p/M}
 \ll \frac{P\sqrt J}{n\ell}\sqrt{\frac{|\mathcal P| n w}{M}},
$$
que da (17). Esta parte permite conservar la matriz original, incluso si hay centros donde aciertan todos los primos.

Tomo $\Pi$ de rango $\ge(1-\theta)J$. Como $s\rho'\ge s_0\eta/2$ para $n$ grande, por (15), (17) y $\|\Pi\|_F\le\sqrt J$,
$$
 \frac1J\operatorname{Re}\operatorname{tr}(\Pi H)
        \ge (1-\theta)s_0\eta/2-\sqrt{C' Jw/L^2}-o(1)\ge c_5>0           \tag{18}
$$
al elegir $c_3$ suficientemente pequeño. En particular, tomando el complemento de los primeros $\lfloor\theta J\rfloor$ vectores singulares derechos de $\sqrt A\,Y_{\mathcal J}$, resulta
$$
 c_5 J\le\| \sqrt A\,V\Pi\|_F\|\sqrt A\,Y_{\mathcal J}\Pi\|_F
        \le \sqrt{J w}\sqrt J\,\sigma_{\lfloor\theta J\rfloor+1}(\sqrt A\,Y_{\mathcal J}).
$$
Queda probado (5). Importa que (17) se aplica **después** de fijar la proyección y que las cotas de los §§4–5 permitían cualquier peso diagonal. Usar una única partición buena para un peso fijado de antemano no justificaría ese orden.

## 7. Una matriz de fases sin elegir desplazamientos

Pongo $e_q(h)=e(h/q)$ y $W(x)=(\sin(\pi(x-n/2)/n)/(\pi(x-n/2)/n))^2$, con valor uno en el centro. En (1), $e_q(h(k-c_{pq}))$ coincide con $e(h(x-a_{pq})/(pq))$ para $x=a_p+pk$ y $a_{pq}$ cualquier representante común. Se puede definir en **todas** las filas $(p,k)$, $k\in\mathbb Z$, y en las columnas $(q,h)$, $1\le h<q$, la matriz
$$
 U_{(p,k),(q,h)}=n^{-1/2}\sqrt{W(a_p+pk)}\,e_q(h(k-c_{pq})),\qquad
 Z_{(q,h),t}=q^{-1}e_q(-ht),\quad 0\le t<M .                             \tag{19}
$$
Sus columnas son de cuadrado sumable. El peso cumple $4/\pi^2\le W\le1$ en $I$. Sumar en $h$ da allí exactamente $UZ=\sqrt W\,Y$. Se permite extender $A$ con pesos arbitrarios en $[0,1]$ fuera del intervalo, conservando (3) dentro. Con $r$ como en (4) y, si hace falta, reduciendo $c_1$, se cumple
$$
                  \lambda_{r+1}(U^* A U)\gg 1/w.                        \tag{20}
$$

En efecto, la energía restante $\sum_{j>r}\sigma_j(\sqrt A\,UZ)^2$ es $\gg M/w$ por (4), restringiendo primero a $I$ y usando el mínimo de $W$ allí. Esa energía es el mínimo error al cuadrado en norma de Frobenius de un aproximante de rango $\le r$, por descomposición singular. Al tomar como aproximante el producto de la parte de los primeros $r$ valores singulares de $\sqrt A\,U$ por $Z$, el error al cuadrado es a lo sumo $\lambda_{r+1}(U^* A U)\|Z\|_F^2$. Basta $\|Z\|_F^2\le Ms$. No se necesita una cota de norma de operador para $Z$.

**Entradas sin retirada.** Tomo aquí $A=I$ en todas las filas, incluso exteriores. Los bloques de un mismo $q$ en $U^*U$ son $s_{\mathcal P} I_{q-1}$. Para $q\ne r'$ y las columnas $(q,h),(r',j)$, sea $b$ el representante centrado de $j q-h r'$ módulo $q r'$ y $a_{pqr'}$ el representante de las tres clases. La entrada es
$$
 \sum_{p\in\mathcal P}\frac1p
       \left(1-\frac{n|b|}{p q r'}\right)_+
       e\left(\frac{b(n/2-a_{pqr'})}{p q r'}\right).                    \tag{21}
$$
En particular se anula si $|b|\ge T$. No hace falta que $a_{pqr'}$ esté en $I$.

Para verlo, el producto conjugado por la primera fase en la suma sobre $k$ es $e(b(x-a_{pqr'})/(p q r'))$. Se puede centrar $b$ porque $x-a_{pqr'}$ es múltiplo de $p$. Para $|\alpha|\le1/2$ y $m_*=(n/2-a_p)/p$, la suma
$$
       \sum_{k\in\mathbb Z} W(a_p+pk)e(\alpha k)
     = M_p(1-M_p|\alpha|)_+\,e(m_*\alpha)
$$
se obtiene tomando la serie de Fourier de la derecha en ese intervalo. Su coeficiente de índice $k$ es el cuadrado de la función seno cardinal en $(k-m_*)/M_p$, al integrar el triángulo. La serie converge absolutamente y la función es continua incluso en los extremos. Con $\alpha=b/(q r')$ se obtiene (21), incluyendo el signo. En el mismo módulo una diferencia no nula tiene distancia a los enteros al menos $1/q>1/M_p$. Es la razón del bloque escalar.

## 8. El centro común distingue dos pruebas espectrales

Elijo las clases de $x_0=\lfloor n/2\rfloor$ en todos los primos. Escribo $l=(x-x_0)/p$ en la incidencia $(p,k)$. Para $x\ne x_0$ en $I$ solo aciertan a lo sumo dos primos, por $R^3>n$. La pérdida es de proporción positiva. En efecto, los cruces de $\mathcal P$ con $\mathcal Q$ suman $(s_{\mathcal P}s+o(1))n$ por el resto chino y solo $|\mathcal P||\mathcal Q|=o(n)$ se concentran en $x_0$. Cada uno de los demás requiere una unidad de pérdida.

### 8.1. La matriz de fases sola sigue teniendo muchos valores grandes

Para **cualquier** elección de $A$ de (3), incluso poniendo a cero las filas exteriores, se cumple para alguna constante $c>0$
$$
                   \lambda_{\lfloor c M\ell\rfloor}(U^* A U)
                                \gg n^{3u-1}.                          \tag{22}
$$
La potencia $3u-1$ es $0{,}104$. Por tanto no cabe aspirar a una cota universal a índice $\lceil L^2\ell\rceil$ mediante la libertad de retirar filas en (20). Aquí (20) solo pide una cota inferior de orden constante porque la pérdida queda separada de cero. El ejemplo pone a prueba una posible estimación **incondicional** para refutar la divergencia que (20) exigiría si $w$ tendiera a cero.

Para probar (22), en la parte interior de (19) las fases son $e_q(h l)$, sin dependencia adicional de $p$. Agrupo en $\beta_l$ la suma de $A_{p,k}W(x)$ a ese $l$ en $I$. Hay $O(n/R)$ valores de $l$, con $\sum_l\beta_l\gg n$ y $\max_l\beta_l\le|\mathcal P|\ll P/\ell$. Por ello, para una constante $b_0>0$ suficientemente pequeña, $\beta_l\ge b_0 R$ para $\gg M\ell$ valores de $l$. Tomo el conjunto de todos ellos, de cardinal $m$. La matriz $\Phi$ de filas $(e_q(hl))_{(q,h)}$ en ese conjunto tiene
$$
 (\Phi\Phi^*)_{l,l'}=\sum_{q\in\mathcal Q}(q1_{q\mid l-l'}-1),\qquad
 H_0=(\Phi\Phi^*)_{l,l}\gg R^2 .
$$
La última cota usa $|\mathcal Q|\ge R s_0$. Si $l\ne l'$ la diferencia tiene módulo menor que $R^2$, de modo que como mucho contribuye un $q$ al primer término. Por tanto
$$
       \|\Phi\Phi^*-H_0 I_m\|_F^2\ll m^2 P^2=o(m H_0^2),
$$
pues $nP^2/R^5\to0$. Salvo $o(m)$ valores propios, todos son al menos $H_0/2$. Como $U^* A U\ge (b_0 R/n)\Phi^*\Phi$, se obtiene (22).

### 8.2. Conservar los desplazamientos da una prueba distinta

En $Y$ retiro las filas con $l\in\{0,\ldots,M-1\}$. Se pierden a lo sumo $M|\mathcal P|=o(n)$ filas. En lo restante, para todo $t$ de la lista completa, el entero $x-p t-x_0=p(l-t)$ es no nulo de módulo $\le2n$. No pueden dividirlo otros dos primos de la banda pues $R^3>2n$ para $n$ grande. Así $d_p(k-t)\le1$. Con el peso $A$ que da uno a las filas restantes y cero a las retiradas,
$$
             \|\sqrt A\,Y_{\mathcal J}\|_F^2\ll J
                         \quad\text{para toda lista}.                  \tag{23}
$$
La mediana de los valores singulares de (5) queda acotada para **toda lista**. También queda acotada la energía por columna en (4).

Si en cambio se conservan todas las filas, los puntos $x=x_0+p t$ con $0\le t<M$ y $p\le P/3$ aportan en cada columna $(|\mathcal Q|-s)^2/n$ por primo. La masa recíproca de esos $p$ es $\ge s_0-o(1)$ pues la franja restante tiene masa $O(1/\ell)$. Por tanto la energía por columna crece al menos como $R^3/n$ antes de retirar. Este fenómeno da el falso indicio de concentración que se pretendía distinguir. El peso de (23) funciona incluso si se elige antes de ver la lista corta y el mismo peso no impide (22).

### 8.3. Relación con la tabla de planos y siguiente paso

En la tabla del §7 de B-295 los pares de etiquetas fijan las cuentas y el segundo momento matricial (9) de aquella fuente, sin suministrar los enteros $c_{pq}$ de (1) ni los mismos pasos $pq$ para cada nueva observación. En particular, el número de aciertos de $q$ en **cualquier** tramo de $M$ columnas de (1) es $M/q+O(1)$ y la **misma** función se traslada en todas las incidencias de $p$. Esas identidades sustentan (7), (9), (11) y (21). No he probado que todas las imitaciones finitas de la tabla violen la desigualdad espectral. He aislado las hipótesis aritméticas de esta prueba y el caso de las clases auténticas en que olvidar la compresión por $Z$ pierde una distinción.

**Primer ensayo pendiente.** Para la matriz de (2), elegir un conjunto de incidencias de masa fija para el que, en toda lista de tamaño $\lceil L^2\rceil$, se puedan aproximar las columnas en promedio cuadrático con coste acotado después de descontar, por ejemplo, la mitad de sus valores singulares. Se permite que el conjunto dependa de la lista. Por (5) con $\theta=3/4$, eso bastaría. El Gram de (21) sin controlar las direcciones concretas de (19) tropieza con (22).

## 9. Fuentes, controles y relevo

Trabajé en la copia del encabezado sin remoto. Se cotejaron las instrucciones, la ficha, los relevos, el estado, el obstáculo y los ensayos pertinentes. La lectura del historial y de los antecedentes fuera de los pasos necesarios fue parcial. El punto de partida fue [B-295](../rango_producto/informe.md), en particular (10) y la diferencia entre el intervalo y los planos del §7. Los §§2 y 4 rehacen los cálculos por fila. No se usa la fórmula (20) de ese antecedente, corregida después. Los demás expedientes de la ficha sirven de comparación. No se presuponen los criterios condicionales de esas fuentes. Las cuentas de concentración y el descenso a las fases se prueban aquí. En la comprobación final la referencia local era `9467d8b5b98c97725a0109690447a3b16d69800a`, versiones 110/13/223. Las fuentes y controles de la ficha no cambiaron.

Huellas SHA-256 de los antecedentes y del control entregado.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
0b80f880294edfa271ee4789d2b9e29cf5750a331f916791ea8113363a562cff  research/packets/rango_producto/informe.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
6c89c9e1711f588b0f425951605655b4467b808c424f65d41682d78d51b706b5  concentracion/ronda5/propagacion.md
4bb189e5ffb3b6ef13b3f9c35a0852c2c0d1b18eb7cd2f9c3c74f77c8b76733a  research/packets/tercero_recortado/informe.md
dce6ba3ecfa2053d9bfcb6e5aa5ed108ea55bf3af6211fcf1ba95e1a73b154ef  research/packets/paso_primo/informe.md
7bb24587977b768c951f149479fa98bce39dbd67427ed6dae0ef1d9924f73d93  research/packets/medidafilas/alcance.md
855f21b2781232615d6a487a59d001544d2c34e90e60cc2e75bee1c848fb2061  concentracion/ronda8/cubico.md
155ed7d6ae012eab1771de1621c96699abfbb492182377c11b4bd2acc3403723  research/packets/rango_producto/verificar.py
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  research/packets/ondas_exactas/verificar.py
d65da565e98ef4ea1b78cdb7bcdec9200ab8708cd27e3678e15cf391e1217e35  research/packets/tercero_recortado/verificar.py
70d48b57ba1c40c8ad03b30bd70a93b0de467d7f02507870614f5e47cca81e34  research/packets/paso_primo/verificar.py
4a34f11bd3587a6c5152bd22cd2482ebb4be9da746ea1d89cdb4d548a517c140  research/packets/medidafilas/verificar.py
6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269  research/packets/fases_por_pareja/verificar.py
~~~

Se repitieron los cinco programas antecedentes, con y sin optimización, y en los dos modos se comprobó también que las falsaciones se detectaran. En la carpeta del proyecto se usó para el nuevo trabajo

~~~sh
f=research/packets/fases_por_pareja
python3 "$f/verificar.py"
python3 -O "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

El [control](verificar.py) reconstruye (21) con una periodización del peso sobre $qr'$ índices y reducción exacta de raíces de la unidad. La serie del §7, muestreada a paso $1/(qr')$, da el polinomio triangular del programa por la transformada finita inversa. Se comparan 88 entradas dentro del triángulo y 488 fuera, incluidas 96 diferencias con cambio de representante. El recuento en los enteros comprueba 1.244 filas interiores y abarca también 6.930 evaluaciones fuera del intervalo. El control de (16) verifica 3.888 formas de cortes orientados con pesos distintos y desplazamientos que pueden repetirse. En ambas ejecuciones positivas se obtuvo `CONTROL_OK` y salida 0. Al invertir el signo de la fase de (21) se detectó la diferencia en $(n,a,b,c,h,j,z)=(26,1,2,4,1,1,-2)$, con salida 10. Estos cálculos no prueban los enunciados asintóticos. El trabajo no está en Lean. Quedan la lectura independiente y, en lo matemático, la cota superior del §8.3.
