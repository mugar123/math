# B-285 · Cómo se reparte la masa de parejas entre los niveles de una suma de cotangentes

Orquestador, producción `ley_cotangente`, lote 153. 27 de diciembre de 2026 UTC. Base de reserva `accdd1bbd6ee57de55855856eee2910ce3b940f1`, copia `7cee50954024c6d7ff1ff976b1b5998e8852e354`, versiones 101/13/198. Prueba escrita de autor.

**Pregunta.** ¿Se puede forzar una pérdida de proporción fija por encima de $1/e$ al interpolar las incidencias de las clases entre los enteros? Uso las posiciones exactas de los polos, sus pesos y los niveles de la suma meromorfa. Comparo los datos aritméticos con una partición y con un proceso coloreado estacionario. También examino qué sucede al cambiar los centros por una cantidad arbitrariamente pequeña. La regla de parada es forzar una separación fija, eliminar una premisa necesaria o identificar la primera inferencia falsa por un ejemplo que discrimine entre las dos formulaciones.

## 1. Enunciados

Sea $I=\{1,\ldots,n\}$ e $I^\circ=[1/2,n+1/2]$. Sea $L$ una lista no vacía de $m$ etiquetas. A cada etiqueta $p$ le asigno un período entero $d_p\ge1$ y una clase entera $b_p\bmod d_p$. Pongo
$$
   \tau_p=1/d_p,\quad s=\sum_{p\in L}\tau_p,\quad P=\max_p d_p,
   \qquad X_p(j)=1_{j\equiv b_p\ (d_p)},\quad D=\sum_p X_p .
$$
En la aplicación principal $p$ es primo y $d_p=p$. Primero se admiten períodos repetidos. Defino $w=n^{-1}\sum_{j\in I}(D(j)-1)_+$ y la matriz
$$
           R_{pq}=\frac1n\sum_{j\in I:D(j)>0}
                              \frac{X_p(j)X_q(j)}{D(j)} .
$$
La suma de las entradas fuera de la diagonal es **exactamente** $w$. En efecto cada sitio de grado $d>0$ aporta $d(d-1)/d=d-1$, contando las parejas con orden. La suma de la fila $p$ es $\tau_p+O(1/n)$. La traza es la densidad de la unión. Ninguna de estas identidades requiere calcular un período común.

Para $z$ en el semiplano superior y por continuación fuera de los polos escribo
$$
 C_p(z)=\frac{1}{d_p}\cot\frac{\pi(z-b_p)}{d_p},\qquad S(z)=\sum_p C_p(z).
$$
En la recta, $S$ es estrictamente decreciente entre dos polos consecutivos, desde $+\infty$ hasta $-\infty$. Todos los polos son enteros, con residuo $D(j)/\pi$. Para $\alpha$ real fuera de los polos defino
$$
    B(\alpha)=\sum_p\left(C_p(\alpha)^2+\tau_p^2\right)
          =-S'(\alpha)/\pi>0,\qquad
    V_p(\alpha)=C_p(\alpha)/\sqrt{B(\alpha)} .
$$
Para cada $y\in\mathbb R$ hay un único punto $\alpha$ de nivel $S(\alpha)=y$ en cada intervalo entre polos consecutivos. Conservo los de $I^\circ$ y doy peso $1/2$ a los que están en uno de sus dos extremos. La suma con estos pesos se indica por una prima. Formo la matriz de Gram real
$$
         K_{pq}(y)=\frac1n\sum_{\alpha\in I^\circ:S(\alpha)=y}'
                                       V_p(\alpha)V_q(\alpha).
$$
El número de raíces en el intervalo difiere del número de enteros cubiertos en a lo sumo dos. En todas las raíces se tiene $\sum_p V_p^2\le1$.

**Teorema de comparación simultánea.** Con constante absoluta, para cualquier lista,
$$
 \boxed{\quad
   \sum_{p,q\in L}\ \sup_{y\in\mathbb R}
    \left| K_{pq}(y)-R_{pq}+\frac{s}{s^2+y^2}\tau_p\tau_q\right|
                   \ll \frac{m\log(2P)+sP}{n}.
 \quad}                                                               \tag{1}
$$
La estimación permite un nivel y un signo de prueba distintos por pareja, **escogidos después** de fijar las clases. El mismo control se conserva en cualquier intervalo de $n$ enteros desplazado por un entero, conservando el desplazamiento del intervalo real. En particular para primos $n^u<p\le n^v$, $0<u<v<1$ fijos, se tiene un error total $O_{u,v}(n^{v-1})$. El control en la variable $y$ no requiere una cota para $|y|$.

Para $a>0$, $y\in\mathbb R$ se puede usar la integral
$$
 K_{pq}^{(a)}(y)=
       \frac1n\int_{I^\circ}\frac{a C_p(x) C_q(x)}
                                   {a^2+(S(x)-y)^2}\,dx .
$$
Incluso incluyendo estos anchos en el supremo, se cumple
$$
 \boxed{\quad \sum_{p,q\in L}\sup_{a\ge0,\ y\in\mathbb R}
    \left| K_{pq}^{(a)}(y)-R_{pq}
                 +\frac{s+a}{(s+a)^2+y^2}\tau_p\tau_q\right|
                  \ll \frac{m\log(2P)+sP}{n} ,
 \quad}                                                               \tag{2}
$$
con $K_{pq}^{(0)}=K_{pq}$. En ningún caso se incluyen muestras en los propios polos en la definición de $K$. Así se pueden estudiar los solapamientos solo a través de puntos que **no son un sitio de cruce**. La relación es con el coste real $w$, y no con el número de pares sin dividir por el grado.

**Consecuencia aritmética.** Sean ahora $d_p=p$ todos los primos en $n^u<p\le n^v$, $1/e<u<v<1$ fijos. Por ejemplo se pueden combinar la mitad inferior y la superior de esta franja aunque $pq>n$ para ciertas parejas. Elijo $p,q$ independientemente con probabilidades $\tau_p/s$ y $\tau_q/s$. Sea $s_0=\log(v/u)$. Para toda elección de clases,
$$
 \left|\mathbb E_{p,q}1_{p\ne q}
   \sup_{a\ge0,\,y\in\mathbb R}
   \left|pq K_{pq}^{(a)}(y)+\frac{s+a}{(s+a)^2+y^2}\right|
                     -\frac w{s^2}\right|\ll_{u,v} n^{v-1}.            \tag{3}
$$
Esto se sigue de (2) porque $R_{pq}\ge0$ y el factor $pq$ cancela el peso de la pareja. Basta en realidad un valor de $a,y$ por pareja, incluso si se toman idénticos en todas. Para $w\to0$, sobre parejas distintas salvo una masa $o(1)$ para cada tolerancia fija, el perfil completo $pq K_{pq}^{(a)}(y)$ sería **negativo y prescrito** en cada conjunto compacto de parámetros. En particular en $a=y=0$ se requeriría $pqK_{pq}(0)=-1/s+o(1)$ en media absoluta sobre las parejas distintas. La coincidencia $p=q$ tiene probabilidad $O_{u,v}(n^{-u})$ y está excluida del promedio del lado izquierdo de (3).

Si se probara que en toda asignación y todo $n$ grande, en un conjunto de parejas distintas de probabilidad al menos $\eta>0$, el supremo de (3) fuese al menos $\epsilon>0$, se tendría $\liminf_n\min w\ge\eta\epsilon s_0^2$. Entonces
$$
                \limsup_n\varepsilon_n
                      \le \exp(-1-\eta\epsilon s_0^2)<1/e .            \tag{4}
$$
En efecto, para cada $\exp(-1-\eta\epsilon s_0^2)<c<1/e$ la franja está entre los primos disponibles y la pérdida no decrece al agregar clases. La capacidad total en ese corte es a lo sumo $n(-\log c+o(1))$ por Mertens y $\pi(n)=o(n)$. Queda una proporción positiva de huecos para cualquier elección. El mismo argumento excluye todo corte mayor por inclusión de las familias. No se presupone que el supremo sea alcanzable. La hipótesis de (4) está pendiente.

Para las dos entradas de primos basta la prueba elemental siguiente. Los primos entre $l$ y $2l$ con $l$ entero dividen $\binom{2l}l\le4^l$. La suma por potencias de dos da $\sum_{p\le x}\log p=O(x)$ y se obtiene $\pi(x)=O(x/\log x)$ separando en $\sqrt x$. En la factorización de $\lfloor x\rfloor!$ se sustituyen los pisos de $x/p^j$ por los cocientes. Para $j=1$ el error logarítmico es $O(x)$ por lo anterior, y para $j\ge2$ cuesta a lo sumo $O(\sqrt x\log x)$ porque cada primo $\le\sqrt x$ aporta a lo sumo $\log x$ al error total. Los principales de $j\ge2$ suman $O(x)$ por convergencia de $\sum_{d\ge2}\log d/d^2$. Comparar el logaritmo del factorial con su integral da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por partes con $1/\log x$ se obtiene $s=s_0+O_{u,v}(1/\log n)$.

## 2. La comparación de niveles

### 2.1. Polos y residuos

Considérese la función
$$
          F_{pq}(z)=\frac{C_p(z) C_q(z)}{S(z)-y},\qquad
          f_{pq}=\frac{\tau_p\tau_q}{y+i s} .
$$
En el semiplano superior cada $C_p$ tiene parte imaginaria negativa, por la fórmula de la cotangente en exponenciales. No hay pues ceros del denominador allí. La constante $f_{pq}$ es el límite de $F_{pq}$ cuando $\Im z\to+\infty$, pues $C_p\to-i\tau_p$. Fuera de las singularidades $F_{pq}$ es real en la recta.

En cada entero $j$ con $D(j)>0$, los coeficientes del polo simple de $C_p,C_q,S$ son respectivamente $X_p(j)/\pi,X_q(j)/\pi,D(j)/\pi$, incluyendo el valor cero si el factor es regular. El residuo de $F_{pq}$ es
$$
              \frac{X_p(j)X_q(j)}{\pi D(j)} .
$$
Es cero si no hay coincidencia. Incluso cuando $p=q$ solo queda un polo simple. En una raíz $\alpha$ real de $S-y$ el residuo es
$$
           \frac{C_p(\alpha)C_q(\alpha)}{S'(\alpha)}
                  =-\frac{V_p(\alpha)V_q(\alpha)}{\pi} .
$$
Son todas las posibilidades. Para cada $p,q,y,n$ fijos se sigue
$$
 \lim_{\epsilon\downarrow0}\Im \frac1n
       \int_{1/2}^{n+1/2}F_{pq}(x+i\epsilon)\,dx
                           =K_{pq}(y)-R_{pq}.                            \tag{5}
$$
En efecto, cada fracción $1/(x-\alpha+i\epsilon)$ aporta $-\pi$ a la integral de la parte imaginaria al pasar al límite si la singularidad es interior, y la mitad en un extremo. El resto, tras retirar las partes principales en un entorno del intervalo, es real en él. Esto explica los dos signos y el convenio de borde.

Por Cauchy en el rectángulo de base $I^\circ+i\epsilon$ y altura superior $H$, la diferencia de la parte imaginaria en (5) y $\Im f_{pq}$ tiene módulo acotado, al pasar $H\to\infty$ y $\epsilon\downarrow0$, por
$$
     \frac1n\sum_{x\in\{1/2,n+1/2\}}\int_0^\infty
                 |\Re(F_{pq}(x+it)-f_{pq})|\,dt .                     \tag{6}
$$
Se aplica la integral al **cambio respecto de la constante**, de modo que el lado superior desaparece. Se toma la parte real en los dos lados verticales, debido al diferencial $i\,dt$. Es importante conservar esta parte real en $0<t<1$, pues el módulo completo podría no ser integrable si un extremo es una raíz.

### 2.2. Error en la vertical

Fijemos un extremo semientero $x$. Para $t>0$ sean $v_p(t)=-\Im C_p(x+it)>0$ y $V(t)=\sum_p v_p(t)$. La estimación elemental
$$
 \begin{split}
 \sum_{p,q}\sup_y |F_{pq}(x+it)|
   &\le\frac{(\sum_p |C_p(x+it)|)^2}{V(t)}
     \le\sum_p\frac{|C_p(x+it)|^2}{v_p(t)}\\
   &\le\sum_p\tau_p\coth(\pi t/d_p)
     \le s+\frac{m}{\pi t}                                             \tag{7}
 \end{split}
$$
proviene de Cauchy con pesos $v_p(t)$. Para ver la penúltima desigualdad, si $a=\pi(x-b_p)/d_p$, $b=\pi t/d_p$ el cociente para la cotangente sin $\tau_p$ es $(\cosh(2b)+\cos(2a))/\sinh(2b)$. Además $\sum_{p,q}\sup_y|f_{pq}|\le s$.

Para $t\ge P$ la serie geométrica de la cotangente da
$$
  |C_p(x+it)+i\tau_p|\ll \tau_p e^{-2\pi t/P},\qquad V(t)\gg s.
$$
La segunda cota también se deduce de $v_p(t)\ge\tau_p\tanh(\pi t/d_p)$. Por diferencia de dos cocientes,
$$
     \sum_{p,q}\sup_y |F_{pq}(x+it)-f_{pq}|\ll s e^{-2\pi t/P}.
$$
Su integral es $O(sP)$. Para cualquier constante fija $0<\delta<1/8$, la integral sobre $[\delta,P]$ se acota por (7) en $O_\delta(sP+m\log(2P))$.

Queda el extremo inferior. Abrevio $c_p=C_p(x)$, $A_p^2=c_p^2+\tau_p^2$ con $A_p>0$, $B=\sum A_p^2$ y $b=S(x)-y$. Los $A_p$ están acotados por una constante absoluta porque $x$ dista al menos $1/2$ de cada polo. En $0\le t\le\delta$,
$$
 \begin{split}
 C_p(x+it)&=c_p-i\pi A_p^2 t+O(A_p^2t^2),\\
 S(x+it)-y&=b-i\pi B t+O(Bt^2).
 \end{split}                                                           \tag{8}
$$
En efecto $|C_p'(x+it)|\le\pi A_p^2$ por $|\sin(a+ib)|^2=\sin^2a+\sinh^2 b$. Además $C_p''=-2\pi C_p C_p'$ y se integra otra vez. Tomando $\delta$ suficientemente pequeño, $|S(x+it)-y|\gg |b|+Bt$. Restar las fracciones da
$$
  \left|F_{pq}(x+it)-\frac{c_p c_q}{b-i\pi B t}\right|
                   \ll \frac{A_p A_q}{B}.                              \tag{9}
$$
Para el cambio del numerador se usa $O(tA_p A_q)$ por (8) y la cota superior absoluta de $A_p,A_q$. Para el del denominador se usa $O(Bt^2)/(|b|+Bt)^2\ll 1/B$. Ahora
$$
      \int_0^\delta \frac{|b|}{b^2+\pi^2 B^2t^2}\,dt
                    \le \frac{1}{2B},
$$
incluido $b=0$ con integrando cero. El integrando es el módulo de la parte real de $1/(b-i\pi Bt)$. Es aquí donde se ha de tomar el supremo en $y$ **después de integrar**. Por (9), la contribución sumada de la región pequeña en (6) antes del divisor $n$ es
$$
           \ll s+\frac{(\sum_p A_p)^2}{B}\le s+m .
$$
Todas las constantes son independientes de $y$, con una mayoración sumable aunque $y$ dependa de la pareja. Como $\Im f_{pq}=-s\tau_p\tau_q/(s^2+y^2)$, (5)–(9) completan (1).

### 2.3. Promediar los niveles sin aumentar el error

Escribo $P_a(t)=a/(\pi(a^2+t^2))$ para la densidad de Cauchy de escala $a>0$. En cada intervalo entre polos, el cambio de variable $z=S(x)$ tiene jacobiano de módulo $\pi B(x)$. Al cortar en los extremos de $I^\circ$ y sumar se obtiene exactamente
$$
                 K_{pq}^{(a)}(y)=\int_\mathbb R P_a(y-z)K_{pq}(z)\,dz .
$$
Los puntos extremos de nivel solo afectan a un conjunto finito de valores y no hay dificultad de convergencia ya que cada producto $|V_p V_q|\le1$ y hay a lo sumo $n+2$ raíces en el intervalo. La constante $R_{pq}$ se conserva y el otro término de (1) es $\pi\tau_p\tau_q P_s$. Se tiene $P_a*P_s=P_{a+s}$ por la transformada $\exp(-2\pi a|\xi|)$ de $P_a$, que se obtiene por inversión de la exponencial integrando las dos semirrectas. Cada error de (1) permanece acotado por su propio supremo. Esto prueba (2).

## 3. Una comparación que incluye todos los primos del corte

La cota (1) es insuficiente si $P=n$ y $m\asymp n/\log n$. Se puede reforzar sin perder el orden de los máximos. Con $H=m/s$ se tiene
$$
 \boxed{\quad \sum_{p,q\in L}\sup_{a\ge0,\ y\in\mathbb R}
    \left| K_{pq}^{(a)}(y)-R_{pq}
                 +\frac{s+a}{(s+a)^2+y^2}\tau_p\tau_q\right|
       \ll \frac1n\left(m+\sum_{p\in L}\log(1+d_p/H)\right).
 \quad}                                                               \tag{10}
$$
La constante es absoluta. Se puede usar en particular el mayorante $O(m(1+\log(1+Ps/m))/n)$. Esta mejora también vale con **centros reales** $b_p$ si se evita que haya polos en los dos extremos. En tal caso en $R_{pq}$ se suma sobre las posiciones reales de los polos, $X_p$ indica los de su etiqueta y $D$ es la multiplicidad. El divisor sigue siendo $n$ y la traza mide el número de polos distintos dividido por $n$. El intervalo puede trasladarse en la recta. No es necesario que tenga extremos semienteros para esta versión.

### 3.1. Un lema para la inversa de la suma

Conservo un extremo real $x$ cualquiera sin polos y $y$ real. Pongo
$$
      G(z)=1/(S(z)-y),\qquad V(t)=-\Im S(x+it)>0 .
$$
Afirmo que, para **todo** $r>0$,
$$
    \int_0^\infty\frac{|\Re G(x+it)|}{t^2+r^2}\,dt
              \ll \frac{|G(x+ir)|}{r}\le\frac{1}{r V(r)} .              \tag{11}
$$
En particular el integrando utiliza la parte real aunque el mayorante de la derecha use el módulo. Aquí se aprovecha la positividad de las masas de la función con parte imaginaria positiva $G$.

En efecto sea $L_0$ un período común entero de la lista. La función $G$ tiene polos simples exclusivamente en las soluciones reales de $S(\alpha)=y$, con residuos $-1/(\pi B(\alpha))$. Para un período completo de esas raíces se obtiene
$$
 G(z)=b_0-\sum_{\alpha\bmod L_0}\frac{1}{B(\alpha)L_0}
                                 \cot\frac{\pi(z-\alpha)}{L_0},
                   \qquad b_0\in\mathbb R .                            \tag{12}
$$
Se retiran los polos por sus residuos. El resto es entero, periódico y acotado hacia ambas alturas infinitas, pues $S$ tiende a $\mp i s$ y $y$ es real. Queda una constante por Liouville y es real por evaluación en la recta. Los límites de tamaño y las estimaciones no usan $L_0$.

Por la expansión en fracciones simples de la cotangente, si $u=\alpha-x$ para las raíces de **todos** los períodos y $\mu_\alpha=1/(\pi B(\alpha))$, entonces
$$
 \begin{split}
 \Im G(x+ir)&=\sum_\alpha\mu_\alpha\frac{r}{u^2+r^2},\\
 \Re G(x+it)-\Re G(x+ir)
   &=\sum_\alpha\mu_\alpha
             \left(\frac{u}{u^2+t^2}-\frac{u}{u^2+r^2}\right).
 \end{split}                                                           \tag{13}
$$
Las dos sumas convergen absolutamente para cada $t,r>0$. Para reconstruir la expansión basta usar
$\pi\cot(\pi z)=1/z+\sum_{k\ge1}2z/(z^2-k^2)$
y escalar. Esta fórmula se obtiene integrando $\pi\cot(\pi w)/(w^2-z^2)$ en los cuadrados $|\Re w|,|\Im w|\le N+1/2$ para $z\notin\mathbb Z$ fijo. La cotangente está uniformemente acotada en el borde y la integral tiende a cero. Las dos singularidades $w=\pm z$ aportan juntas $\pi\cot(\pi z)/z$ y los enteros dan el resto.

En (13) la integral de cada diferencia en módulo, con peso $1/(t^2+r^2)$, se acota por
$$
      \frac{|u|}{u^2+r^2}\int_0^\infty
              \frac{|r^2-t^2|}{(r^2+t^2)(u^2+t^2)}\,dt
                 \le \frac{\pi}{2(u^2+r^2)}
$$
si $u\ne0$, y es cero si $u=0$. Se suman las cotas usando $\mu_\alpha>0$, y se añade $\pi|\Re G(x+ir)|/(2r)$ por el término constante. Esto prueba (11), incluso si $x$ es una raíz. No se ha intercambiado el supremo de $y$ con la integral de la izquierda.

### 3.2. Ordenar las etiquetas por la distancia al extremo

Escribo $R_p(t)=\Re C_p(x+it)$, $v_p(t)=-\Im C_p(x+it)$, $r_p=\operatorname{dist}(x,b_p+d_p\mathbb Z)>0$ en este apartado. De la expansión de la cotangente y su expresión trigonométrica se deduce
$$
 \begin{split}
  |R_p(t)|&\ll\frac{r_p}{r_p^2+t^2},\\
  \frac1\pi\frac{t}{r_p^2+t^2}\le v_p(t)
           &\ll \frac{t}{r_p^2+t^2}+\tau_p,\qquad
    v_p(t)\ll\frac{t}{r_p^2+t^2}\quad(0<t\le d_p).
 \end{split}                                                           \tag{14}
$$
Para la parte real se usa el numerador $\sin(2\pi(x-b_p)/d_p)$ y el denominador $\cosh(2\pi t/d_p)-\cos(2\pi(x-b_p)/d_p)$, con $r_p\le d_p/2$. En la parte imaginaria se toma primero el polo más cercano y se suma en las demás copias a distancias $\ge (j-1/2)d_p$, $j\ge1$, con a lo sumo dos por escalón. Para $t\le d_p$ cuestan $O(t/d_p^2)$. Para $t>d_p$ vale directamente $v_p(t)\le\tau_p\coth(\pi t/d_p)$.

Para estimar (6) hasta altura $H$, el término $f_{pq}$ cuesta en total $sH=m$. En la identidad
$$
 \Re F_{pq}=(R_p R_q-v_p v_q)\Re G
                  +(R_p v_q+v_p R_q)\Im G                              \tag{15}
$$
cada $R_p,v_p$ se evalúa en el mismo $t$. Las dos contribuciones mixtas, tras suma de módulos y supremo incluso interior en $y$, cuestan $O(m)$ al integrar. En efecto $|\Im G|\le 1/V(t)$ y $\int_0^\infty |R_p(t)|\,dt\ll1$ por (14). En el término $v_p v_q$ se pueden cobrar de la misma manera los casos $d_p<t$ o $d_q<t$. En el primero se usa $\sum_{p:d_p<t}v_p(t)\ll s$ y se cancela $\sum_q v_q(t)$ con el denominador, en el segundo se permutan las funciones. El coste hasta $H$ es $O(m)$.

Para el resto agrupo las etiquetas por intervalos diádicos $r\le r_p<2r$, $r=2^k$ con $k\in\mathbb Z$. Denoto sus cardinales por $m_r$ y las acumuladas por $M_r=\sum_{l\le r}m_l$, con $l$ diádico. Por la cota inferior de (14),
$$
                         r V(r)\ge M_r/(5\pi).                           \tag{16}
$$
Para $p$ del bloque $r$ y $q$ del bloque $l\ge r$ se tiene
$$
       |R_p(t)R_q(t)|\ll\frac{r}{l}\frac{1}{t^2+r^2},
       \qquad v_p(t)v_q(t)1_{\{t\le\min(d_p,d_q)\}}
                                         \ll\frac{1}{t^2+l^2}.
$$
El segundo cálculo usa $t^2/(t^2+r^2)\le1$. Por (11) y (16), el coste de la parte real delante de $\Re G$ en (15) para **esta pareja**, ahora con el supremo exterior, es
$$
                   \ll \frac{r}{l M_r}+\frac1{M_l}.
$$
Solo se consideran bloques no vacíos. Al sumar la primera parte con multiplicidad $m_rm_l$ se usa $m_r\le M_r$ y $\sum_{r\le l}r/l\le2$. Para la segunda se usa $\sum_{r\le l}m_r=M_l$. Ambas suman $O(m)$ y se duplica a lo sumo el coste por el orden de las parejas. Así la contribución de $0<t<H$ en (6) es $O(m/n)$, sin coste logarítmico de las distancias al extremo.

### 3.3. Alturas grandes y aplicación al intervalo entero

Para $t\ge H=m/s$ vale
$$
       \sum_p |C_p(x+it)+i\tau_p|
            \le\sum_p\frac{2\tau_p}{e^{2\pi t/d_p}-1}
            \le\frac{m}{\pi t}\le\frac{s}{\pi}.
$$
Así $|S(x+it)-y|\ge (1-1/\pi)s$. Al restar $f_{pq}$ y sumar las cotas absolutas de las diferencias de numeradores y denominadores, con el supremo en $y$ incluso dentro de la integral, queda
$$
      \sum_{p,q}\sup_y |F_{pq}(x+it)-f_{pq}|
                          \ll \sum_p\frac{2\tau_p}{e^{2\pi t/d_p}-1}.
$$
La integral desde $H$ de cada sumando es $-\pi^{-1}\log(1-e^{-2\pi H/d_p})\ll\log(1+d_p/H)$. Esto completa (10) por (5)–(6) y §2.3. Para los centros reales solo se modifica la localización de los residuos de (5), con la misma cuenta y con las distancias estrictamente positivas de §3.2.

**Aplicación.** En el corte completo $n^{c_n}<p\le n$, $c_n\to 1/e$, se tiene $s\to1$, $m\ll n/\log n$. Como $x\mapsto x(1+\log(1+a/x))$ es creciente para $x,a>0$, el lado derecho de (10) es
$$
                 O\left(\frac{\log\log n}{\log n}\right)=o(1).
$$
Vale (3) con ese error y con todos los primos del corte. También vale para todo corte $c_n\to c\in(0,1)$, con $s\to-\log c$. Si los primos cubren todo $I$ en el corte crítico, entonces $1+w=s+O(m/n)$, de modo que se necesitaría la aproximación de (3) **en la misma asignación y con la suma $S$ completa**. La inclusión de pares de producto mayor que $n$ no exige estimar el número de sus aciertos mediante $n/(pq)$. Para parejas sin acierto en común, $R_{pq}=0$ ya de forma exacta.

## 4. Una familia de fases que conserva el coste sin término principal

Hay una mejora cuando se aprovecha la imparidad de todos los primos de la franja. Primero permito períodos enteros cualesquiera y centros incluso reales, con las precauciones de §3. Para $0<\delta\le1/2$ fijo y $t\in[\delta,1-\delta]$ uso la función
$$
 A_{p,t}(z)=
  \frac{e((t-1/2)(z-b_p)/d_p)}{d_p\sin(\pi(z-b_p)/d_p)},\qquad
                   e(v)=\exp(2\pi i v).
$$
En cada polo $j=b_p+k d_p$ tiene residuo $e(tk)/\pi$. En la recta sin los polos, $|A_{p,t}|^2=C_p^2+\tau_p^2$. De este modo los vectores de componentes $A_{p,t_p}(\alpha)/\sqrt{B(\alpha)}$ tienen norma **uno** en cada raíz, con cualesquiera parámetros $t_p$.

Para $t,u\in[\delta,1-\delta]$ defino
$$
 \begin{split}
 R_{pq}(t,u)&=\frac1n
       \sum_{\substack{j\in I^\circ:\\X_p(j)X_q(j)=1}}
              \frac{e(t(j-b_p)/d_p-u(j-b_q)/d_q)}{D(j)},\\
 L_{pq}^{(0)}(y;t,u)&=\frac1n\sum_{\alpha\in I^\circ:S(\alpha)=y}'
         \frac{A_{p,t}(\alpha)\overline{A_{q,u}(\alpha)}}{B(\alpha)},\\
 L_{pq}^{(a)}(y;t,u)&=\frac1n\int_{I^\circ}
     \frac{a A_{p,t}(x)\overline{A_{q,u}(x)}}{a^2+(S(x)-y)^2}\,dx
                                     \qquad(a>0).
 \end{split}
$$
La primera suma es sobre polos simultáneos, sin repetirlos. En particular $|R_{pq}(t,u)|\le R_{pq}$. Se obtiene
$$
 \boxed{\quad\sum_{p,q}\ \sup_{\substack{a\ge0,\ y\in\mathbb R\\
                           \delta\le t,u\le1-\delta}}
           |L_{pq}^{(a)}(y;t,u)-R_{pq}(t,u)|
                                \ll_\delta m/n .\quad}                \tag{17}
$$
Este orden permite **cuatro parámetros distintos por pareja**, no hace falta una lista común para toda la matriz. Incluso la suma de los errores de borde cuesta como el redondeo de contar aproximadamente una vez cada etiqueta.

### 4.1. Demostración

Para tratar por separado las partes real e imaginaria, tomo $N(z)=A_{p,t}(z)A_{q,1-u}(z)$, $N^\#(z)=\overline{N(\bar z)}$, y $J$ igual a $(N+N^\#)/2$ o a $(N-N^\#)/(2i)$. Ambas funciones $J$ son reales en la recta fuera de los polos. Elijo $F=J/(S-y)$ en (5). Los residuos en las posiciones compartidas y en las raíces dan exactamente la parte correspondiente de $R_{pq}(t,u)$ y $L_{pq}^{(0)}(y;t,u)$ con los signos de (5). El valor límite de $F$ para alturas crecientes es cero, pues cada seno domina la exponencial de su numerador con exponente neto al menos $2\pi\delta/d_p$ o $2\pi\delta/d_q$. Por tanto basta estimar la integral de $|\Re(JG)|$ en las dos verticales. En el resto de esta prueba llamo $h$ a la altura vertical y reservo $t,u$ para las fases.

En cada extremo $x$ uso $r_p,V$ de §§3.1–3.2. Uniformemente en la fase
$$
  |A_{p,t}(x+ih)|\ll_\delta (r_p+h)^{-1},\qquad
  |A_{p,t}'(x+ih)|\ll_\delta r_p^{-2}\quad(0\le h\le r_p).                \tag{18}
$$
Por la identidad para el seno de §2.2, la primera cota vale para $h\le d_p$. Cuando $h\ge d_p$ se tiene la cota más precisa $O_\delta(e^{-2\pi\delta h/d_p}/d_p)$. Para la segunda se deriva y se usa además que $|C_p|\ll1/r_p$ en ese rango. Las mismas cotas se aplican al factor reflejado al sustituir $t$ por $1-t$.

Escribo $R= r_p$ y $T=r_q$ localmente en las tres estimaciones siguientes, ordenando de modo que $R\le T$. Mantengo $\Re(JG)=(\Re J)(\Re G)-(\Im J)(\Im G)$.

**Alturas $0<h<R$.** Se tiene $|\Re J|\ll_\delta 1/(RT)$ y $|\Im J|\ll_\delta h/(R^2 T)$ por (18) y $J(x)$ real. El primer término se domina por una constante por $(R/T)|\Re G|/(h^2+R^2)$. Por (11) y (16), para $R,T$ en los bloques $r,l$ respectivamente, el coste integrado por pareja es $O_\delta(r/(lM_r))$, sumable en $O_\delta(m)$ como en §3.2. Si se usa (16) en $R$ en vez de $r$, se conserva $R V(R)\gg M_r$ por (14). En el segundo término,
$$
    \sum_{p:r_p\ge h}\frac h{r_p^2}\ll V(h),\qquad
              \int_0^\infty\sum_{q:r_q\ge h}\frac1{r_q}\,dh=m .
$$
Se aplica $|\Im G|\le1/V(h)$ y el coste sumado es $O_\delta(m)$.

**Alturas $R\le h<T$.** Se tiene $|J|\ll_\delta 1/(h T)$. Ahora $\sum_{p:r_p\le h}1/h\ll V(h)$ por (14), y se concluye con la segunda identidad anterior y $|G|\le 1/V(h)$.

**Alturas $h\ge T$.** Vale $|\Re J|\ll_\delta 1/(h^2+T^2)$, lo cual cuesta $O_\delta(1/M_l)$ por pareja por (11) y (14). Para la parte imaginaria se necesita ahorrar respecto de $1/h^2$. Sea $j_p=b_p+k_p d_p$ un polo más próximo a $x$, deshaciendo libremente los empates. Para $r_p\le h<d_p$ se cumple
$$
 A_{p,t}(x+ih)=\frac{e(t k_p)}{\pi i h}
                 +O_\delta(r_p/h^2+1/d_p).                             \tag{19}
$$
En efecto, para $z=(x+ih-j_p)/d_p$ en el rectángulo $|\Re z|\le1/2$, $0\le\Im z\le1$, la diferencia $e((t-1/2)z)/\sin(\pi z)-1/(\pi z)$ está acotada tras quitar la singularidad. Sustituir $1/(x+ih-j_p)$ por $1/(i h)$ cuesta $O(r_p/h^2)$. En $h\ge d_p$ uso cero como término principal y la cota exponencial posterior a (18) para el error. Denoto por
$$
 e_p(h)=1_{\{r_p\le h<d_p\}}(r_p/h^2+1/d_p)
            +1_{\{h\ge d_p\}} e^{-2\pi\delta h/d_p}/d_p .
$$
En $h\ge T$ el producto de los principales en $N$ es $-e(tk_p-u k_q)/(\pi^2 h^2)$ si $h<d_p,d_q$, cero en otro caso. En $N^\#$ el principal es su conjugado, pues las dos fases son $1-t,u$. En $J$ el principal es por tanto real en ambos casos. Se deduce
$$
             |\Im J|\ll_\delta (e_p(h)+e_q(h))/h .
$$
Como $\int_0^\infty e_p(h)\,dh\ll_\delta1$ y $\sum_{p:r_p\le h}1/h\ll V(h)$, se suma e integra contra $1/V(h)$ con coste $O_\delta(m)$. Las estimaciones de los tres rangos se mantienen al tomar los supremos **por pareja**. Esto completa la cota para $a=0$. El promedio de §2.3 con la misma densidad $P_a$ prueba (17) para todos los $a$ a la vez.

### 4.2. Períodos impares en los enteros

Vuelvo a centros enteros y períodos impares. Para $t=u=1/2$ el signo de cada sumando de $R_{pq}(t,u)$ es $(-1)^{b_p-b_q}$, pues en el polo $j$ se tiene $(j-b_p)/d_p\equiv j-b_p\bmod 2$. Así, tomando
$$
         A_p^*(x)=\frac{(-1)^{b_p}}{d_p\sin(\pi(x-b_p)/d_p)},
$$
todos los residuos en $j$ son $(-1)^j/\pi$ y coinciden sus signos en **cualquier multiplicidad**. Cambiar $b_p$ por otro representante no cambia $A_p^*$. Para todo $a,y$ escribo $L_{pq}^*(y,a)=(-1)^{b_p-b_q}L_{pq}^{(a)}(y;1/2,1/2)$. Se concluye
$$
 \begin{split}
     \sum_{p,q}\sup_{a,y}|L_{pq}^*(y,a)-R_{pq}|&\ll m/n,\\
     \sum_{p\ne q}\sup_{a,y,t,u}|L_{pq}^{(a)}(y;t,u)|
                                            &= w+O_\delta(m/n).
 \end{split}                                                           \tag{20}
$$
El segundo supremo usa los rangos de (17). También para cualesquiera elecciones $a_{pq}\ge0,y_{pq}\in\mathbb R$,
$$
             \sum_{p\ne q} L_{pq}^*(y_{pq},a_{pq})=w+O(m/n).             \tag{21}
$$
La comparación usa los productos con signo, sin sustituir el valor en cada raíz por su módulo. En el corte completo próximo a $1/e$ los errores son $O_\delta(1/\log n)$. La cota es uniforme en las etiquetas y en los parámetros. Para (10) se necesitó el término de rango uno y el coste adicional de las alturas grandes. En (17) ambas dificultades desaparecen al elegir los dos signos de frecuencia mediante la cosecante.

Finalmente, si se fija una sola pareja de parámetros $y,0$ para toda la lista,
$$
  \frac1n\sum_{\alpha\in I^\circ:S(\alpha)=y}'
   \left(\sum_p\frac{A_p^*(\alpha)}{\sqrt{B(\alpha)}}\right)^2
            =\frac{\#\{j\in I:D(j)>0\}}n+w+O(m/n)
            =s+O(m/n).                                                 \tag{22}
$$
La diagonal en la suma de raíces cuenta cada raíz con su peso, pues la norma del vector es uno. La igualdad escalar de (22) por sí sola pierde la distinción entre sitios cubiertos y repeticiones. Es la parte **fuera de la diagonal** de (20) la que hay que acotar por abajo.

## 5. Qué exigirían todas las sumas parciales en una cobertura

La variación de las fases tiene una consecuencia para la lista completa de primos. Sea $n^{c_n}<p\le n$, $c_n\to1/e$, con una clase entera por primo. En este apartado supongo que cubren **todos** los enteros de $I$. Sigo formando $S$ y $B$ únicamente con los primos. No se supone cobertura fuera de $I$. Pongo $\Delta_n=(\log\log n)/\log n$ para $n$ suficientemente grande.

Para una función $f$ evaluada en la recta, escribo
$$
   \mathcal E_y(f)=\frac1n\sum_{\alpha\in I^\circ:S(\alpha)=y}'
                                       \frac{|f(\alpha)|^2}{B(\alpha)}.
$$
Para $0\le\theta<1$ defino la suma parcial compleja de las frecuencias de las clases, desde el origen,
$$
      Q_\theta(x)=\sum_p\frac1p\sum_{k=1}^{\lfloor p\theta\rfloor}
                                         e(-k(x-b_p)/p).
$$
Se tiene el límite uniforme
$$
       \boxed{\quad\sup_{0\le\theta<1}\sup_{y\in\mathbb R}
                         \mathcal E_y(Q_\theta)
                          \le w+O(\Delta_n)=o(1).\quad}                  \tag{23}
$$
También se puede usar en (23) el promedio contra $P_a$ en el nivel $y$ para cualquier $a>0$, es decir, usar $n^{-1}\int_{I^\circ}a |Q_\theta(x)|^2/(a^2+(S(x)-y)^2)\,dx$. Un recorte a una subbanda de **frecuencias** de $[0,1)$ cuesta a lo sumo cuatro veces la cota por el triángulo. No se afirma (23) para cada subfamilia de **primos**. El máximo de $\theta$ se toma fuera de la suma sobre raíces.

### 5.1. Añadir una columna de prueba sin modificar el denominador

A la lista de numeradores agrego una etiqueta $0$ con $d_0=1$, $b_0=0$ y $X_0(j)=1$ para cada entero. $D(j)$ será siempre el grado **sin** esa etiqueta y el denominador en $R_{pq}$ se mantiene igual, incluso cuando $p$ o $q$ es cero. Escribo $\widetilde L$ para esta lista aumentada, con $d_p=p$ salvo para la nueva etiqueta. Defino $k_p=\lfloor d_p\theta\rfloor$, $t_p=d_p\theta-k_p$ y, en la recta fuera de los polos,
$$
 \begin{split}
 Z_{p,\theta}(x)&=e(-\theta(x-b_p))A_{p,t_p}(x)\\
    &=C_p(x)-i\tau_p-2i\tau_p\sum_{l=1}^{k_p}e(-l(x-b_p)/d_p).
 \end{split}                                                           \tag{24}
$$
En la segunda igualdad se multiplica $\cot(\pi z)-i=2i/(e(z)-1)$ por $e(-k_p z)$ con $z=(x-b_p)/d_p$ y se abre la suma geométrica. Aquí se admiten los extremos $t=0,1$ en la fórmula de $A_{p,t}$. El residuo de $Z_{p,\theta}$ en cada uno de sus polos es $1/\pi$. En particular $Z_{0,\theta}(x)=\cot(\pi x)-i$ no depende de $\theta$.

Afirmo que, uniformemente en $\theta$,
$$
  \sum_{p,q\in\widetilde L}\sup_y
  \left|\frac1n\sum_{\alpha\in I^\circ:S(\alpha)=y}'
       \frac{Z_{p,\theta}(\alpha)\overline{Z_{q,\theta}(\alpha)}}{B(\alpha)}
                                     -R_{pq}\right|\ll\Delta_n .         \tag{25}
$$
Por el mismo cambio de variable, se conserva la cota con el supremo adicional en $a\ge0$ y la correspondiente integral. Las fases $t_p$ no quedan separadas de cero y uno. La estimación no se deduce aplicando (17) con una constante que dependa de la menor separación.

### 5.2. La parte de la vertical que no necesita separación de fases

Uso el rectángulo de (5) con lado superior a altura $n$, sin pasar al límite de altura. En §4.1 tomo ahora
$$
       N(z)=e(\theta(b_p-b_q))A_{p,t_p}(z)A_{q,1-t_q}(z).
$$
Los factores en $e(\pm\theta z)$ de (24) se cancelan en el producto. Las partes real e imaginaria se forman como allí. En los polos enteros de $I$ el numerador principal de cada producto tiene el coeficiente $X_p X_q/\pi^2$ por (24). La hipótesis de cobertura impide que la columna adicional introduzca un polo del numerador en $I^\circ$ que no lo sea de $S$. La prueba de (5) conserva pues la matriz $R$ modificada tal como se ha indicado.

En las verticales $x\in\{1/2,n+1/2\}$ se tiene
$$
             V(h)=-\Im S(x+ih)\gg\min(h,1)
                                   \qquad(0<h\le n).
$$
Para $h\le1$ basta el entero cubierto más próximo a $x$, y para $1\le h\le n$ se suman los primeros $\lfloor h\rfloor$ enteros cubiertos desde ese extremo, usando la serie positiva de la cotangente. Como $-\Im C_0(x+ih)=\tanh(\pi h)$, en las cotas del denominador de §4.1 se puede emplear la suma de las partes imaginarias cambiadas de signo **incluida la nueva etiqueta**, a costa de una constante. En (11) se usa todavía la función $G$ original, y (16) para $r$ o $R$ solo se necesita hasta distancias $n/2$.

Tomo $H_1=C n/\log n$ con $C$ fijo suficientemente grande para que $H_1\ge m/s$ por la cuenta de primos de §1. En $0<h\le H_1$ la contribución sumada de las verticales al numerador de (25), antes de dividir por $n$, es $O(m+1+(s+1)H_1)$. Para las parejas con $h<d_p,d_q$ vale la demostración de §4.1 sin separación de fases. En (18) y (19) las partes usadas en ese rango tienen constantes absolutas también en $t=0,1$. Para los demás casos supongamos por simetría $h\ge d_p$. Ahora $|A_{p,t_p}|\ll\tau_p\ll v_p(h)$ y lo mismo vale para la fase reflejada. Cuando $r_q\le h$, se tiene $|A_{q,1-t_q}|\ll v_q(h)$ por (14), (18) para $h<d_q$ o por la cota de altura grande para $h\ge d_q$. Se usa primero $\sum_{q}v_q(h)\ll V(h)$ y después $\sum_{p:h\ge d_p}\tau_p\le s+1$, cobrando $O((s+1)H_1)$. Cuando $r_q>h$, se suman los $v_p(h)$ y se integra el factor $1/r_q$ sobre $0<h<r_q$, con coste $O(m+1)$. En ambos casos basta $|G|\le1/V(h)$.

### 5.3. La coincidencia de las fases en el lado superior

Para $h\ge H_1$ se tiene $|G(x+ih)|\ll1$ para todo $x$ como en §3.3, pues $s\to1$. Por las exponenciales del seno,
$$
 |A_{p,t_p}(x+ih)|\le
 \frac{2\tau_p e^{-2\pi h(\theta-k_p/d_p)}}{1-e^{-2\pi h/d_p}} .
$$
Al sustituir $t_p$ por $1-t_p$ la distancia del exponente se cambia por $(k_p+1)/d_p-\theta$. Al sumar sobre etiquetas, quitar los denominadores $1-e^{-2\pi h/d_p}$ cuesta $O((m+1)/h)$ para cada signo, por §3.3. Ambas sumas están por tanto acotadas. Una de ellas, en el rango $H_1\le h\le n$, es
$$
                       O(\Delta_n+(m+1)/h).                            \tag{26}
$$
Si $\theta\le1/2$ uso las distancias a $(k_p+1)/p$, y si $\theta>1/2$ las distancias a $k_p/p$. Para los primos, las fracciones del lado elegido son todas no nulas, menores que uno y reducidas, pues $p>2$ para $n$ grande. En la columna adicional la distancia de ese lado es al menos $1/2$.

En cada bloque $P'<p\le2P'$ de la franja, las fracciones están separadas por $1/(4P'^2)$. Al ordenar las distancias a $\theta$ y sumar la serie geométrica, su aporte sin los denominadores exponenciales es
$$
            \ll\min(1/\log n,\ 1/P'+P'/h).
$$
La primera cota es la de cantidad de primos y usa $c_n\to1/e$. La suma sobre bloques diádicos $P'\le h/\log n$ cuesta $O(n^{-c_n}+1/\log n)$, y quedan $O(\log\log n)$ bloques en el rango de $h$ indicado. Esto da (26). La cota es para **cada** $\theta$ común. No se elige una $\theta$ distinta por pareja.

Al sumar $|N|$ y $|N^\#|$ se multiplican las dos sumas, una de cada signo. Por (26) el lado superior del rectángulo da $O(n\Delta_n)$ y en las dos verticales queda
$$
              O\left(n\Delta_n+(m+1)\log(n/H_1)\right)=O(n\Delta_n).
$$
Con §5.2 queda probado (25).

### 5.4. Las sumas parciales

En (25) pongo coeficientes uno para las etiquetas primas y $-1$ para la unidad. Por cobertura y por la definición de $R$, uniformemente en $\theta,y$,
$$
 \mathcal E_y\left(\sum_{p\in L} Z_{p,\theta}-Z_{0,\theta}\right)
   =\frac1n\sum_{j\in I}\frac{(D(j)-1)^2}{D(j)}+O(\Delta_n)
   \le w+O(\Delta_n).                                                  \tag{27}
$$
La cantidad del medio, antes del error, está entre $w/2$ y $w$, por la integralidad del grado. La diferencia de las funciones de la izquierda para $\theta$ y para cero es $-2i Q_\theta$ por (24). La desigualdad triangular de la norma cuadrática da (23), y $w=s-1+O(m/n)=o(1)$ por cobertura. Esta demostración utiliza la raíz elegida por $y$ en cada intervalo entre polos, no una malla fija de puntos medios.

## 6. Por qué el promedio de la ley y la continuidad de las fases no bastan

### 6.1. La ley en la recta

Para coeficientes $0\le c_p\le1$ sean $S_c=\sum_p c_p C_p$ y $s_c=\sum_p c_p\tau_p$. Se tienen uniformemente para $t\in\mathbb R$ y para cualquier lista de períodos y centros reales
$$
 \left|\frac1n\int_{I^\circ}\exp(-it S_c(x))\,dx-e^{-s_c|t|}\right|
                         \ll \min(1,\sqrt{|t|m/n}).                    \tag{28}
$$
Para $t\ge0$ la función de la integral es holomorfa y está acotada por uno en el semiplano superior. Se mueve la integral de altura $\epsilon$ a altura $H>0$ con coste $2H/n$, y se toma $\epsilon\downarrow0$ por convergencia dominada. A la altura superior $|S_c+i s_c|\le m/(\pi H)$ y el error de la exponencial cuesta $\le t m/(\pi H)$ por integración en el segmento, donde las partes imaginarias son no positivas. Basta $H=\sqrt{tmn}$ para $t>0$. Para $t<0$ se conjuga y siempre se tiene la cota trivial dos. No se afirma (28) para coeficientes de signos distintos.

Para $m=o(n)$ y $s_c$ con límite positivo, el límite de esa función característica es el de la ley de Cauchy de escala $\lim s_c$. Si la escala tiende a cero se obtiene la masa en cero. Esta medición es por el parámetro **real continuo** $x$, y no por un punto de cada clase. No detecta siquiera la presencia de centros comunes, como muestran los ejemplos siguientes.

### 6.2. Cambio de las matrices al separar polos por una cantidad arbitrariamente pequeña

Parto de centros enteros y períodos enteros, con el mismo $I^\circ$ de §1. Elijo $h_p$ reales distintos en $(-1/4,1/4)$, y en cada etiqueta cambio $b_p$ por $b_p+\epsilon h_p$ para $0<\epsilon<1$. Escribo $S^\epsilon$ y $K^\epsilon$ para las funciones y las matrices nuevas. Ningún par de etiquetas comparte un polo después del cambio, aun cuando sus períodos coincidan. Para $n$ y la lista fijos, y para todo $y\in\mathbb R$ que no sea el nivel de un extremo del intervalo en la lista original,
$$
       \lim_{\epsilon\downarrow0}K^\epsilon(y)-K(y)
         =\frac1n\sum_{j\in I:D(j)>0}
             \left(\operatorname{diag}(X(j))
                         -\frac{X(j)X(j)^{\mathsf T}}{D(j)}\right),
       \qquad X(j)=(X_p(j))_{p\in L}.                                  \tag{29}
$$
El límite se toma antes de que varíe $n$. El mismo resultado vale para $K^{(a)}$ con $a>0$ fijo y sin la excepción de los extremos. La suma de los módulos de las entradas fuera de la diagonal del miembro derecho es $w$, y su traza también es $w$.

En efecto las raíces que permanecen entre dos grupos de polos distintos convergen a las raíces antiguas por monotonía estricta y convergencia uniforme con derivadas en compactos ajenos a los polos. Las situadas en los dos intervalos que cortan los extremos se conservan o se excluyen por la misma razón, gracias a la condición sobre $y$. En un grupo de $d=D(j)$ etiquetas en $j$ aparecen $d-1$ raíces adicionales. En la variable $x=j+\epsilon z$ se tiene, en cada compacto disjunto de los $h_p$ del grupo,
$$
    \pi\epsilon(S^\epsilon(j+\epsilon z)-y)
                     \longrightarrow \sum_{p:X_p(j)=1}\frac1{z-h_p}.
$$
Hay una raíz estricta $\zeta$ de la suma entre cualesquiera dos $h_p$ consecutivos, y las raíces reescaladas convergen a ellas. Los $d-1$ vectores límite de los $V_p$ normalizados están soportados en el grupo y son las normalizaciones a norma uno de
$$
                    \left(\frac1{\zeta-h_p}\right)_{p:X_p(j)=1}.
$$
Todos tienen suma cero. Para dos raíces distintas, el producto interior antes de normalizar es cero por la diferencia de las dos ecuaciones dividida por la diferencia de las raíces. Son una base ortonormal del complemento de la constante. La suma de sus productos exteriores es la proyección $\operatorname{Id}-\mathbf1\mathbf1^{\mathsf T}/d$. Se obtiene (29) al sumar. El paso a $a>0$ se hace por §2.3 y convergencia dominada. A lista fija, el número de raíces de $S^\epsilon$ en el intervalo está acotado por el número total de polos con multiplicidad más dos, uniformemente en el nivel y en $\epsilon$.

En particular el integrando de $K^{(a)}$ puede converger puntualmente fuera de los polos sin que converja su integral al valor sin perturbación. El salto se concentra en las raíces que se pierden entre los polos del mismo sitio. La positividad de las matrices de Gram y la conservación del número total de etiquetas no autorizan la continuidad al hacer coincidir los centros. La matriz del salto tiene suma de filas cero y su signo fuera de la diagonal es negativo.

### 6.3. Contrastes

1. **Partición de una retícula.** Tomo todas las clases de un mismo período impar $d$ una vez. No hay repeticiones, $S(z)=\cot(\pi z)$ por suma de cotangentes y $w=0$. La matriz del salto de (29) es cero. El perfil negativo de (1) fuera de la diagonal es compatible con esta partición. Con el período fijo y $n$ múltiplo de $d$, los cálculos por período de (1) y (17) se pueden hacer exactos en el caso $t=u=1/2$. Basta repetir el intervalo un número creciente de veces y usar la periodicidad de los productos y de las raíces, incluido el convenio de peso mitad.
2. **Primos y clase cero.** Fijo $1/e<u<v<1/2$ y $b_p=0$ para todos los primos en $n^u<p\le n^v$. En $I$ hay a lo sumo dos aciertos en cada sitio por $3u>1$. Cada pareja distinta da $n/(pq)+O(1)$ sitios. Por tanto $w\to s_0^2/2>0$. La cota de (28) vale con los mismos parámetros para cualquier elección alternativa de centros. Si se hacen las perturbaciones de §6.2, sin cambiar ningún período, todos los polos pasan a ser simples. El perfil de la función característica de (28) se conserva en el límite y (29) produce un salto de masa fuera de la diagonal tendente a $s_0^2/2$. Las fases $e(-l b_p/p)$ con $0\le l\le p$ se pueden alterar en cantidades tan pequeñas como se desee. En particular para cada $n$ se puede tomar $\epsilon_n$ tan pequeño que en $K^{(1)}(0)$ la suma de módulos de las diferencias entre el cambio real y la matriz límite de (29) sea $\le1/n$ y que la variación máxima en las fases sea $\le e^{-n}$. Esto demuestra la importancia de exigir que las clases se encuentren en la misma retícula. Después del cambio no se trata de una asignación de residuos permitida.
3. **Mantener los enteros y la repartición por pesos sin los primos.** Con período $n$ repetido, un conjunto de $\lfloor s_0 n\rfloor$ clases distintas tiene el mismo límite de masa y pérdida cero, pero no cumple $m=o(n)$ para aplicar (28). Para evitar esa diferencia se puede sustituir el período común por $d=\lfloor\sqrt n\rfloor$ y usar $\lfloor s_0d\rfloor$ clases distintas. Se cumple ahora (28) con $c_p=1$ y se conserva la pérdida cero. No se obtiene el recuento por parejas por el resto chino. Es una prueba de fallo del dato de una ley, y no una simulación de todas las propiedades de los primos.

Por tanto la existencia de un perfil Cauchy, la cota de norma de cada vector y la cercanía de las fases por separado no implican una separación fija en (3), (20) o (23).

### 6.4. Un modelo estacionario con los segundos momentos de grupos

Divido las etiquetas en un número fijo $b$ de colores de masas deseadas $s_a>0$, $\sum_a s_a=1$. Tomo período común $d$ impar, $d\to\infty$, $d=o(n)$, con $n$ múltiplo de $d$. Sean $K=\lfloor d^{1/4}\rfloor$ y $r=\lfloor d/K^2\rfloor$. En $r$ sitios distintos del período pongo $\lfloor K s_a\rfloor$ etiquetas de cada color $a$ por sitio y en cada uno de los demás sitios una sola etiqueta. En estos últimos el número del color $a$ es $(d-r)s_a+O_b(1)$ por reparto entero. Una traslación uniforme de todo el período hace estacionario al proceso. Para la etiqueta de cada copia individual se usa una sola clase.

Escribiendo $D_a$ para los grados de los colores y promediando en los enteros, se tiene
$$
   \mathbb ED_a=s_a+o(1),\qquad
   \mathbb E D_a(D_c-1_{a=c})=s_as_c+o(1),\qquad
   w=(1+o(1))/K .
$$
En la segunda igualdad solo contribuyen los $r$ sitios, con $r/d\sim K^{-2}$. Se cubren todos los enteros. Esto reproduce incluso el segundo momento conjunto de grupos que se obtendría al contar por el resto chino en franjas con productos menores que $n$. El número de etiquetas es $(1+o(1))d$. Por §3 se cumple (10) con error $O(d/n)$, y en los períodos completos (1) y (20) para las entradas con signos son exactas.

Aquí también se cumple (23) con cota $w$ en vez de $w+O(\Delta_n)$. Para ver esto se repite §5.1 sobre un período. El producto $Z_{p,\theta}Z_{q,\theta}^\#$ es periódico de período $d$ por (24), incluso para la etiqueta adicional. En altura infinita tanto él como el reflejado tienden a cero, pues el factor con fase $1-t_q$ o $1-t_p$ tiene fase estrictamente positiva y el otro tiene fase no negativa. Por tanto las verticales se cancelan y se da (25) con error cero. Se puede entonces aplicar (27). La misma prueba funciona para cualquier cobertura completa periódica y cualquier intervalo de longitud múltiplo de un período común con extremos semienteros, siempre que los residuos de las etiquetas en los enteros sean los prescritos. El ejemplo deja de funcionar al requerir los períodos primos distintos y el recuento en **cada** pareja. Las estimaciones por grupos y la estacionariedad dejan todavía libertad para concentrar.

## 7. Un único conjunto de enteros para las sumas parciales

Bajo las hipótesis de §5, eligiendo una sola vez $J\subset\{1,\ldots,n-1\}$, se tiene
$$
 \boxed{\quad
   \frac{n-|J|}n+
   \sup_{0\le\theta<1}\frac1n
       \sum_{j\in J}
        \sup_{\substack{j\le\Re z\le j+1\\|\Im z|\le1}} |Q_\theta(z)|^2
       \ll w+\Delta_n.\quad}                                            \tag{30}
$$
La anchura fija 1 se puede cambiar por cualquier constante positiva, ajustando la constante implícita. El máximo espacial **puede variar de celda en celda**. El corte $\theta$ es el mismo en cada suma. En particular las evaluaciones se pueden hacer en $j$ o en $j+1$, sin raíz móvil ni peso $1/B$. La selección de las celdas no depende del corte.

**Control de las masas por fuera del intervalo.** Extiendo a toda la recta entera las clases con los mismos residuos. Defino
$$
 g(l)=D(l)-1,\qquad
             H_j=\sum_{l\in\mathbb Z}\frac{|g(l)|}{(1+|l-j|)^2}.
$$
Se cumple
$$
               \sum_{1\le j<n} H_j\ll n w+(s+1)\log(2n)+m .             \tag{31}
$$
Para $l\in I$ se usa $g\ge0$ y el núcleo sumable. Fuera de $I$ el coste de cada entero a distancia $k\ge1$ de $I$ es $\ll\min(1/k,n/k^2)$ por unidad de $|g|$. Sobre $R\le k<2R$, $R$ diádico, hay masa de $|g|$ a lo sumo $2((s+1)R+m)$ por la cuenta de clases. Se suma separando en $n$, lo que prueba (31).

**Derivada exacta.** Con la notación de (24) pongo
$$
       W_\theta(z)=e(\theta z)
             \left(\sum_{p\in L}Z_{p,\theta}(z)-Z_{0,\theta}(z)\right).
$$
Fuera de los enteros se cumple
$$
 W_\theta'(z)=-\frac1\pi
         \sum_{l\in\mathbb Z}\frac{e(\theta l)g(l)}{(z-l)^2}.              \tag{32}
$$
Para comprobarlo, a cada $e(\theta b_p)A_{p,t_p}$ le corresponde la serie de su retícula con los residuos $e(\theta l)/\pi$. Tras derivar, la serie converge absolutamente en compactos ajenos a los polos. La diferencia de las dos expresiones para la derivada es entera y al trasladar por $d_p$ se multiplica por $e(t_p)$. La serie tiende a cero al ir a ambas alturas infinitas, por suma de $((x-l)^2+h^2)^{-1}$ sobre una retícula fija. La derivada del otro miembro también, incluso para $t_p=0$ por la fórmula de la cotangente. El módulo de la diferencia es periódico en la horizontal y acotado. Por Liouville y el límite, la diferencia se anula. Restando la columna adicional se obtiene (32).

En una celda con $H_j<1/5$ se tiene $g(j)=g(j+1)=0$ por integralidad. Entonces $W_\theta$ es holomorfa en un entorno del rectángulo de (30) y por (32)
$$
       \sup_{\theta,z}|W_\theta'(z)|\ll H_j
$$
en él. El mismo cálculo por la cotangente, en el intervalo abierto real, da
$$
              B(x)=1+\cot^2(\pi x)+O(H_j).
$$
Esta última cota no usa el signo de las contribuciones de fuera del intervalo. Para descartar las celdas con $H_j\ge1/5$ basta (31).

**Pasar de la raíz a toda la celda.** Como hay cobertura, en cada $(j,j+1)$ hay una raíz $\alpha_j$ de $S=0$. En ella $|W_0(\alpha_j)|^2=\cot^2(\pi\alpha_j)+(s-1)^2$. Si $H_j<1/5$ y $|\cot(\pi\alpha_j)|>1$, entonces $|W_0(\alpha_j)|^2/B(\alpha_j)\gg1$. El número de esas celdas es $O(n(w+\Delta_n))$ por (27) con $\theta=y=0$. Descartándolas también queda $J$. En él $B(\alpha_j)\ll1$ y, para cada $\theta$,
$$
  \sum_{j\in J}\sup_z |W_\theta(z)|^2
     \ll \sum_{j\in J}\frac{|W_\theta(\alpha_j)|^2}{B(\alpha_j)}
                            +\sum_{j\in J} H_j^2
     \ll n(w+\Delta_n),
$$
por (27), la derivada y (31). Finalmente
$-2i Q_\theta(z)=e(-\theta z)W_\theta(z)-W_0(z)$
por (24), con el factor exponencial acotado en el rectángulo. Esto da (30). También queda $n^{-1}\sum_{j\in J}|\alpha_j-j-1/2|^2\ll w+\Delta_n$ por la cota para $W_0$.

**Dónde atacarlo.** En (30) basta probar que, para algún $\epsilon>0$ fijo y cualesquiera clases del corte crítico, todo conjunto común $J$ con $|J|>(1-\epsilon)n$ viola el lado izquierdo con umbral $\epsilon$ en al menos un corte. También se podría usar que las celdas excluidas pueden localizarse por $H_j$ y la raíz del nivel cero. La condición se ha de contrastar con §6.4, que permite pérdida decreciente incluso con los segundos momentos correctos por grupos. En ese ejemplo el mismo argumento da (30) con límite cero, pues el error de (27) es cero y la suma de $H_j$ se calcula en períodos completos. Un paso que aproveche primos distintos es indispensable. La cota (30) por sí sola no produce el margen fijo.

## 8. Fuentes, comprobaciones y relevo

La derivación anterior usa solo las hipótesis expuestas y las identidades demostradas aquí, además de los teoremas clásicos de análisis indicados en cada paso. No requiere las conclusiones de las otras fichas de investigación. El antecedente [B-282](../producto_analitico/informe.md) estudia un producto con polos desplazados. Aquí se usa la suma y el nivel real, incorporando la multiplicidad exacta. Los antecedentes sobre palabras y fases de las clases, operadores y energía se leyeron con el alcance de las fuentes de la ficha. La consulta del diario, mapa y archivos históricos fue parcial.

En la copia, sin servidor Git, se cotejaron las seis fuentes de la reserva y sus cinco controles con la referencia local en `721183c4db087b5129e940e15d674a699cdb3d02`, estado 102/13/202, sin cambios. Huellas SHA-256 de las fuentes y del control nuevo

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
0cd6b1010f2ca20b315c64549c536ea292ed525e2919cf7a5620c4cdc7326645  research/packets/producto_analitico/informe.md
affdf9b47e278d3a0dab5620ad07c536365b2520275be3ce0a8a74f7efbcff14  research/packets/proceso_colores/alcance.md
25f89ca7852602c530fd12e24c1678b406ec19b1630459d2b32b4a0db6734a2b  research/packets/giros_comunes/alcance.md
81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6  research/packets/energia_espectral/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
f216c227b524d8e3bc84dca4ded57ff542c7305b4749caa361a5bd2f44dc857b  research/packets/ley_cotangente/verificar.py
```

**Método de control.** Para el cálculo por períodos completos de longitud 4 se hace el cambio $Y=\cot(\pi x/4)$ y se multiplica por $H=4(Y^3-Y)$ para obtener $T_p=H C_p$ polinómico para $d_p=1,2,4$. Se cubren los cuatro sitios y el de $0\bmod4$ es un polo, de modo que para cada nivel probado $q=\sum T_p-yH$ tiene grado 4 y cuatro raíces reales simples sin compartir factores con $H$. Para calcular el producto de dos entradas en los cuatro puntos se evalúa la traza de multiplicación en $\mathbb Q[Y]/(q)$, cuyo valor es la suma en las raíces por interpolación. El denominador común para la traza es $\sum T_p^2+H^2\sum\tau_p^2$. Se hace la inversión por eliminación racional. Para la cosecante se usan los períodos 1 y 2, comprobando también cocientes con signos distintos. Para (24) se usa $e(-x/4)=(Y-i)^2/(Y^2+1)$ en el mismo cociente con dos partes racionales. Se comprueba (25) con la columna nueva y los cuatro tramos de $\theta$ que dan todos los valores de sus pisos, en la versión exacta de §6.4.

En (29) se toma el polinomio de raíces $h_p$ y se calculan las trazas en el cociente por su derivada, con dos juegos de alturas distintas para cada grado de 2 a 9. Un cambio afín común de las alturas no modifica las proyecciones y las lleva al intervalo exigido. En §3 se ensaya el cobro de las dos sumas finales con seis niveles de distancias, todos los cardinales de 0 a 3 salvo el caso vacío. Se comprueban además los dos momentos del modelo de §6.4 con tres colores y cinco períodos.

**Comandos y resultados.** Se ejecutaron los cinco controles de la ficha y el nuevo por separado con Python 3 normal y con `-O`, con y sin `--self-test`. Los modos ordinarios dieron código 0 y los negativos código 10, con las mismas salidas en ambos intérpretes. Se mutó el denominador de coincidencias del nuevo control, que falló ya con tres copias de la clase entera, al comparar la suma antes de dividir entre cuatro. Se usaron también las comprobaciones locales de la copia y el análisis estático del paquete sin recibo, sin diagnósticos de fallo.

```sh
python3 research/packets/ley_cotangente/verificar.py
python3 research/packets/ley_cotangente/verificar.py --self-test
python3 -O research/packets/ley_cotangente/verificar.py
python3 -O research/packets/ley_cotangente/verificar.py --self-test
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/ley_cotangente --allow-no-receipt --strict-warnings
```

```text
CONTROL_OK niveles, cot, csc, cortes (32, 396, 124, 2240) saltos (16, 568) bloques 4095 colores 45
VIOLATION: peso 1/D ((1, 0), (1, 0), (1, 0)) 0 0 0 4/3 4
```

Estos ensayos exactos no certifican los resultados de análisis ni sus límites en $n$. Quedan la lectura independiente y, si el avance lo justifica, la formalización. El siguiente ensayo es comparar (30) en dos cortes muy próximos que separen frecuencias de primos distintos, contabilizando también las frecuencias de primos altos. Un recuento en un solo bloque de denominadores no controla el corte de frecuencia de la lista completa. No se ha excluido $w\to0$, ni mejorado $1/e$.
