# B-336 · ¿Basta una séptima parte en un intervalo más corto?

Orquestador de Codex, lote 227, 27 de diciembre de 2026 UTC. Base de reserva 8677b6f9adc365ab83c96e293f057f5da13054c9, copia b3b4176176551793c04e6df02b0e63e9af6bede7 en la rama r20/umbral_filas, versiones 135/15/285. Prueba escrita de autor.

## 1. La reducción corta

Para un entero $M$ y $0<a<1$, llámese $f_M(a)$ a la **mínima fracción de $[1,M]$ ocupada** al elegir una clase para cada primo $M^a<q\le M$. Aquí y en todo el texto los sitios son enteros. Pongo $f(a)=\liminf_{M\to\infty} f_M(a)$.

**Proposición.**
$$
 \boxed{\quad f(2/3)\ge \frac17\quad\Longrightarrow\quad
            \limsup_{n\to\infty}\varepsilon_n<0.36 .\quad}              \tag{1}
$$
La hipótesis pide una unión de tamaño al menos $(1/7-o(1))M$ para clases arbitrarias. No impone que acierten todos los sitios ni ninguna compatibilidad entre intervalos. **No se ha demostrado la hipótesis.** En particular el $1/7$ es un umbral suficiente. El §3.1 obtiene otro umbral algo menor con un cambio de orden.

**Prueba.** En $[1,n]$ ordeno de mayor a menor los primos $n^c<p\le n$, con $c=9/25$. Para cada primo cuento cuántos de los puntos de su clase estaban ya cubiertos. Si $D(x)$ es el grado, la suma de las cuentas es exactamente $W=\sum_x(D(x)-1)_+$, pues solo el primer acierto de un sitio no se paga.

En la fila de $p=n^t$ hay $M=n/p+O(1)$ sitios. Un primo anterior $q$ ocupa una clase entera de **índices** de esa fila, porque el paso $p$ es invertible módulo $q$. Para $c<t\le2/5$, la franja $M^{2/3}<q\le M$ está disponible, salvo un error de masa recíproca $o(1)$ en el borde. Por tanto se paga al menos $1/7-o(1)$ de la fila. Para $2/5<t\le7/16$ faltan los primos de esa franja hasta $p$.

Sea $u$ la fracción de la fila que han ocupado los primos disponibles de la franja. Completo los que faltan con clases uniformes independientes, **solo como prueba auxiliar de la cota mínima en $M$**. Si $A$ es el conjunto que falta, la fracción media que queda sin cubrir es $(1-u)\prod_{q\in A}(1-1/q)$. No puede superar $6/7+o(1)$ por la hipótesis. El producto vale $(2/3)(1-t)/t+o(1)$ en el segundo tramo. Luego la fracción pagada en él es al menos
$$
                 1-\frac{9t}{7(1-t)}-o(1).
$$
Este es el motivo por el que se puede seguir sumando más allá de $2/5$.

Al sumar las filas con peso $M/n=1/p+O(1/n)$, los recíprocos de los primos aportan la medida $dt/t$. Así
$$
 \begin{split}
 \frac Wn&\ge\frac17\log\frac{10}{9}+
       \int_{2/5}^{7/16}\left(1-\frac{9t}{7(1-t)}\right)\frac{dt}t-o(1)\\
 &=\frac17\log\frac{10}{9}+\log\frac{35}{32}
                  +\frac97\log\frac{15}{16}-o(1)\\
 &=0.021685562321\ldots-o(1).
 \end{split}                                                           \tag{2}
$$
La capacidad total dividida por $n$ es $\log(25/9)+o(1)=1.021651247531\ldots+o(1)$. Faltarían al menos $(0.00003431478-o(1))n$ enteros. Incluso manteniendo solo las mismas filas de (2), para el corte $c'=0.35999$ se perdería a lo sumo $\log(c/c')<0.000027779$ del margen, por los primos añadidos. Por monotonía $\limsup\varepsilon_n\le0.35999$. Esto prueba (1), sin suponer que el supremo finito se alcance.

### 1.1. Justificación de los límites

Cada fila de un primo $p$ consiste en $r_p+(i-1)p$, $1\le i\le M$, con $1\le r_p\le p$ y $M=1+\lfloor(n-r_p)/p\rfloor$. La clase de $q\ne p$ de resto $a_q$ induce $i\equiv 1+(a_q-r_p)p^{-1}\pmod q$. Si hubiese que completar también el índice correspondiente al propio $p$, se hace en el intervalo auxiliar, cuya definición admite cualquier clase módulo $p$. No se afirma que esas clases auxiliares puedan elegirse de manera consistente entre filas. Los primos que ya están disponibles siempre conservan sus clases verdaderas.

Para $0<\alpha\le u\le v\le1$ se usan, uniformemente,
$$
 \pi(n)\ll n/\log n,\quad
 \sum_{n^u<q\le n^v}\frac1q=\log(v/u)+O_\alpha(1/\log n),\quad
 \prod_{n^u<q\le n^v}\left(1-\frac1q\right)=u/v+O_\alpha(1/\log n).     \tag{3}
$$
En efecto, el producto de los primos de $(m,2m]$ divide $\binom{2m}m\le4^m$. Sumando en potencias de dos da $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ da la primera cota. En $\log(\lfloor x\rfloor!)$ los pisos de la primera potencia cuestan $O(x)$ y todas las potencias superiores $O(x\sum_{j\ge2}\log j/(j(j-1)))=O(x)$. La comparación con la integral de $\log t$ da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La segunda estimación de (3) se obtiene sumando por partes contra $1/\log x$. La tercera sigue por logaritmos, pues la suma de cuadrados de los recíprocos es $o(1/\log n)$. Se puede incluir o excluir cada extremo pagando a lo sumo $n^{-\alpha}$ en la masa.

Las filas usadas en (2) tienen $\log M/\log n=1-t+o(1)$ uniformemente, de modo que (3) da los productos anunciados, también cuando el intervalo de primos se contrae. Para sumar una función continua de $t$ basta aproximarla uniformemente por escalones y aplicar (3). La definición de límite inferior da $f_M(2/3)\ge 1/7-o(1)$ uniformemente porque el menor $M$ usado tiende a infinito. Por último, para todo $0<c<1$ fijo y toda elección, el número de huecos dividido por $n$ es $1+W/n+\log c+o(1)$ por la primera y la segunda estimaciones de (3).

### 1.2. Otras dos lecturas del mismo obstáculo

* Para **cualquier mejora estricta** basta demostrar $f(2/3)>0$. En efecto, para $1/e<t\le2/5$ se conserva el primer tramo. Su masa es $\log(2e/5)>0$. Si $f(2/3)\ge d>0$, basta excluir el corte $\exp(-1-d\log(2e/5)/2)$ con esas filas. La desigualdad $1/e<2/5$ sale de la serie de $e$.
* Para medir directamente los cruces a $c=9/25$, sea $B_p(x)$ la cantidad de primos $p<q\le n/p$ que aciertan en $x$ y sea $X_p$ la indicadora de la clase. La cuenta **sin repeticiones dentro de la fila** da
$$
 W\ge\sum_{p\le\sqrt n}\sum_x X_p(x)1_{\{B_p(x)>0\}},\qquad
 \frac1n\sum_{p\le\sqrt n}\sum_x X_p(x)B_p(x)\longrightarrow
 U_c=\int_c^{1/2}\log\frac{1-t}{t}\,\frac{dt}{t}.                         \tag{4}
$$
Aquí y en adelante se restringe $p$ a los primos admitidos. Cada pareja aporta $n/(pq)+O(1)$ por el resto chino y hay $O(\sum_{p\le\sqrt n} n/(p\log n))=O_c(n/\log n)$ errores. El resto se sigue de (3). En la notación de B-332, $U_c=J_c-\log^2(1/(2c))/2$ pues se quita una orientación de cada pareja baja. Con $H_c=-1-\log c$,
$$
 U_c=0.098376869711\ldots,\qquad H_c/U_c=0.22008473735\ldots .
$$
Por tanto basta conservar al menos el $22.1\%$ del segundo sumatorio de (4) en el primero para todas las elecciones y todo $n$ grande. El margen en los huecos supera $0.0000900$ en el límite. Basta también en toda hipotética sucesión de coberturas en ese corte para excluirlas eventualmente. La fracción es un requisito global, no uno por fila.

El $22.1\%$ de (4) se refiere a cruces **con su multiplicidad**. El $1/7$ de (1) se refiere a la fracción de **todos los sitios** de un intervalo de tamaño $M$ que debe alcanzar una unión de clases. Son dos condiciones suficientes distintas.

## 2. El perfil de la unión y el coste de completar lo que falta

Para $z\ge0$ defino
$$
 F(z)=f(e^{-z}),\qquad L(z)=-\log(1-F(z)).
$$
Para $z=0$ ambas funciones valen cero. El ensayo de completar de §1 demuestra que, para $0\le v\le z$,
$$
 0\le F(z)\le 1-e^{-z},\qquad 0\le L(z)-L(v)\le z-v.                       \tag{5}
$$
La primera cota superior se obtiene eligiendo todas las clases uniformes independientes. La monotonía es por inclusión. Para la otra cota, partiendo de una configuración mínima en $M$ para $e^{-v}$, al añadir clases uniformes independientes para los primos faltantes se obtiene
$$
 f_M(e^{-z})\le 1-(1-f_M(e^{-v}))\prod_{M^{e^{-z}}<q\le M^{e^{-v}}}(1-1/q).
$$
Tomar límites inferiores usando (3) da (5). En particular $F$ es continua. Este argumento es más fuerte que descontar solo la suma de las longitudes de las clases que faltan.

### 2.1. Descontar todas las filas a la vez

Para el corte fijo $1/3<c<1/2$ pongo $Z_c=\log((1-c)/c)$, $g(t)=\log((1-t)/t)$ en $[c,1/2]$. En el orden descendente,
$$
 \boxed{\quad\frac Wn\ge
    \int_c^{1/2} F(g(t))\,\frac{dt}t-o(1)
      =\int_0^{Z_c}\frac{F(z)}{1+e^{-z}}\,dz-o(1).\quad}                    \tag{6}
$$
Para $p=n^t$ el conjunto de primos mayores que $p$ y a lo sumo $M$ difiere de $(M^{t/(1-t)},M]$ en masa recíproca $o(1)$, uniformemente por (3). Se pueden añadir los que falten con coste $o(M)$ en esa fila, pues el redondeo cuesta $\pi(M)=o(M)$. Para usar el límite inferior con exponente variable, tomar una malla fija de $z$ en $[0,Z_c]$. En todos sus extremos se tiene la cota inferior uniforme para todo $M$ grande. Entre extremos se usa monotonía y (5). Al refinar se obtiene (6) por (3). El cambio de variable es $t=(1+e^z)^{-1}$.

Si solo se conoce $f(a)\ge d$, con $c/(1-c)\le a<1$, $0\le d\le 1-a$, pongo
$$
 z=\log(1/a),\qquad \tau=z+\log(1-d),\qquad
 t_0=\frac a{1+a},\qquad s=\frac a{1+a-d}.
$$
Se cumple $0\le\tau\le z$ y $c\le t_0\le s\le1/2$. El menor perfil permitido por (5) y ese dato es
$$
            F_*(v)=\big(1-\exp(\tau-\min(v,z))\big)_+ .                 \tag{7}
$$
En efecto $-\log(1-F_*(v))$ sube con pendiente uno entre $\tau$ y $z$ y es constante fuera. Esta afirmación se refiere solo a (5). No implica que haya clases reales con ese perfil. El término constante de (6) que así se obtiene es
$$
 B_c(a,d)= d\log(t_0/c)+\log(s/t_0)
                 +\frac{1-d}{a}\log\frac{1-s}{1-t_0}.                      \tag{8}
$$
El tramo hasta $t_0$ viene de la franja completa, en $[t_0,s]$ se integra $1-(1-d)t/(a(1-t))$ y más allá se usa cero. La cota es uniforme en las asignaciones. Si $B_c(a,d)>H_c$, hay una cantidad lineal de huecos para el corte $c$ y por capacidad sigue habiéndolos para un corte algo menor.

Ejemplos en $c=9/25$, con márgenes redondeados hacia abajo.

| Exponente $a$ | Hipótesis $f(a)\ge d$ | $B_c(a,d)-H_c$ supera |
|---|---|---|
| $2/3$ | $3/20$ | $0.0014979$ |
| $2/3$ | $1/7$ | $0.0000343$ |
| $7/10$ | $1/8$ | $0.0000672$ |
| $4/5$ | $1/10$ | $0.002$ |

Con $a=2/3$ la igualdad $B_c(a,d)=H_c$ ocurre entre $0.14268$ y $0.14269$. La función es creciente estricta en $d$ en ese intervalo por la parte de (6) correspondiente a $[c,t_0]$.

### 2.2. Comparar franjas por fracción de capacidad

Se puede preguntar qué exponente exige menos en relación con su capacidad $z=\log(1/a)$, si se usa **una única franja** y (8). No es la optimización del problema original. Escribo $d=\theta z$, $a=e^{-z}$. Para $0<\theta\le0.36$ se cumple $d\le 1-a$ en $[0,Z_c]$, porque $1-e^{-z}\ge ze^{-z}$ y $e^{-Z_c}=9/16$. El caso $z=0$ se toma por continuidad.

Pongo $w(z)=-\log(c(1+e^z))$, $h(z)=1/(1+e^{-z})$, $K(z)=B_c(e^{-z},\theta z)$. Al derivar (8), o integrar (7) contra $h$, resulta
$$
 K'(z)=\theta w(z)-(1-d-\theta)J(z),\qquad
 J(z)=\frac1a\log\frac{1+a-d}{(1-d)(1+a)}
     =\int_0^d\frac{dr}{(1-r)(1+a-r)} .                                   \tag{9}
$$
$J$ crece con $z$. En este rango $d<0.21$, $1-d-\theta>0$ y $J<1/2$ por la integral. Por ello
$K''=-\theta h+\theta J-(1-d-\theta)J'<0$.
La derivada es positiva en cero y negativa en $Z_c$. Hay un único máximo interior. Para un exponente fuera de la franja, $a<9/16$, solo se usa el perfil hasta $Z_c$. La cantidad $\tau=z+\log(1-\theta z)$ no decrece en el tramo $[Z_c,1]$ si $\theta\le0.36$, pero puede decrecer más allá. Por eso **restrinjo la optimización a $9/16\le a\le1$**. Un dato sobre primos mucho menores aportaría información adicional sobre una familia distinta. Tampoco se optimiza aquí una colección de datos a la vez.

El [control](verificar.py) encierra el umbral óptimo en esa comparación,
$$
                 0.3492507 < \theta_* < 0.3492509.                          \tag{10}
$$
Para el extremo de la izquierda se usa una tangente superior de la función cóncava en $z$ y se comprueba que es menor que $H_c$ en todo el intervalo. En el de la derecha basta un valor de $z$. El máximo es continuo en $\theta$ por compacidad y estrictamente creciente para $\theta>0$ en el rango estudiado, pues se puede retener el máximo interior anterior y mejorar la contribución en $[c,t_0]$. El exponente cerca de $0.6913$ es un buen punto para (8). La diferencia entre este umbral del $34.925\ldots\%$ y el $22.008\ldots\%$ de (4) se debe a que (4) permite usar todas las franjas en sus filas respectivas.

## 3. Qué puede aprovechar un cambio de orden

Fijo de nuevo $c=9/25$, $9/16\le a<1$ y solo el dato $f(a)\ge d$. En cualquier orden, para cada fila $p=n^t$, $c<t\le1-c$, uso los primos anteriores de la franja $(M^a,M]$. Escribiré su masa recíproca como $m_p$. El producto de los que faltan es $\exp(m_p-z)+o(1)$ incluso para subconjuntos arbitrarios, porque en la suma de logaritmos la suma de los cuadrados de los recíprocos es $o(1)$. Así (7) se generaliza a
$$
 \frac Wn\ \ge\
 \sum_{n^c<p\le n^{1-c}}\frac{G(m_p)}p-o(1),\qquad
  G(m)=(1-e^{\tau-m})_+.                                                 \tag{11}
$$
La fórmula usa únicamente las clases contadas con su tamaño garantizado en la fila. El error es uniforme aun al escoger el orden después de verlas. La precisión es aditiva $o(1)$. Se pueden cambiar los extremos de la franja a $n^{a(1-t)},n^{1-t}$ con ese coste por (3). La suma límite de los redondeos es cero.

### 3.1. Un orden que mejora estrictamente el decreciente

Considérese el siguiente conjunto de órdenes.

* Primero van todos los primos altos, de exponente mayor que $1/2$.
* Siguen los de $t_0<t\le1/2$ en cualquier orden.
* Al final van los de $c<t\le t_0$, en orden decreciente.

En el último grupo cada fila tiene toda su franja disponible, salvo $o(1)$ de masa, y recibe $d$. Los altos no reciben nada en (11). En el grupo intermedio se puede aplicar (11) a cualquier subfamilia activa, ignorando las demás. Poner todas las inactivas al principio del grupo intermedio no perjudica a las activas. La franja de cada activa contiene a todo el grupo intermedio salvo la propia etiqueta, porque $a(1-t)\le t_0$ y $1-t\ge1/2$. Si las activas tienen masa total $m$ y la masa de las activas anteriores a un primo es $r$, su masa disponible es por tanto
$$
             \log((1-t)/t_0)-m+r+o(1).
$$
Los primos de exponente hasta $t_0$ se elegirán después de los activos, por lo que su masa no figura en esta cuenta. Para estudiar el óptimo basta quitar el signo positivo en $G$ y maximizar también sobre el subconjunto activo, pues se pueden descartar las contribuciones negativas.

Para $m$ fijado se optimiza tomando la franja activa $t_0<t\le x=t_0e^m$ en **orden creciente**. En efecto, el coste exponencial que hay que minimizar es proporcional a la suma de $(1-t)^{-1}e^{-r}$ con peso $1/p$. En $[0,m]$ los valores de $r$ recorren la longitud ordinaria, con error $o(1)$ al usar una función de Lipschitz acotada, sustituyendo cada átomo por un segmento de longitud $1/p$. Por reordenación conviene emparejar el factor creciente $(1-t)^{-1}$ con el decreciente $e^{-r}$. Se demuestra intercambiando dos trozos de igual longitud en orden inverso y aproximando por funciones escalonadas de malla común. El cuantil de $t$ de masa $r$ entre las activas ordenadas es al menos $t_0 e^r-o(1)$ por (3), uniformemente. La franja inicial activa propuesta alcanza la igualdad asintótica en las dos operaciones. El redondeo de su masa es $o(1)$ y se pueden tomar límites de cualquier sucesión de masas en el intervalo compacto.

Con $E=(1-d)/a$ resulta como mejor certificado de (11) en esta familia de órdenes
$$
 \begin{split}
 \max_{t_0\le x\le1/2} B_c^+(a,d,x),\qquad
 B_c^+(a,d,x)
 &=d\log(t_0/c)+\log(x/t_0)-Y(x),\\
 Y(x)&= E t_0 x\int_{t_0}^x\frac{dt}{t^2(1-t)}
     = E\left(x-t_0+t_0 x\log\frac{x(1-t_0)}{t_0(1-x)}\right).
 \end{split}                                                            \tag{12}
$$
La derivada respecto a $\log(x/t_0)$ es $1-Y(x)-E t_0/(1-x)$, estrictamente decreciente. Con $0<d<1-a$, para $x=s$ la reordenación estricta mejora a (8), por ser ambos factores estrictamente monótonos en un intervalo no degenerado y porque en el orden decreciente las activas eran exactamente las de $t_0<t<s$. La misma comparación vale para $d=1-a>0$ con $s=1/2$.

Para $a=2/3$, $d=1/7$, $x=7/16$ el margen sube a más de $0.0001142$. Con los mismos $a,x$ basta incluso $d=0.1423$. Así se aprovecha una propiedad que se pierde si para completar se paga simplemente la longitud total de las clases faltantes. El §4 examina **todos** los órdenes para ese coste lineal y da cotas universales también para (11).

## 4. Control de todos los órdenes, incluso los elegidos a posteriori

Hay dos certificados que conviene distinguir. El de (11) completa clases aleatorias. El más simple descuenta la suma de las longitudes faltantes con coste lineal. Probaré un óptimo exacto del segundo en el rango necesario para el objetivo y lo usaré para acotar el primero. En particular, para $a=2/3$, con **solo** el dato de la unión y el procedimiento (11), el valor crítico de $d$ para superar $H_c$ está entre $0.1416$ y $0.1423$ aunque se admitan todos los órdenes. Este intervalo acota el método, no el valor desconocido de $f(2/3)$.

### 4.1. El coste lineal

Mantengo $c=9/25$, $9/16\le a<1$, $z=\log(1/a)$. Para $0\le\kappa\le z$ sustituyo $G(m)$ en (11) por $(m-\kappa)_+$. Llamo $S_n(\kappa)$ al máximo de esta suma sobre todos los órdenes, con los extremos en exponentes indicados al final de (11). No se exige que esta sustitución sea una cota sobre $G$. Si se usa solo el dato $f(a)\ge d$ y se cobra la suma entera de los primos faltantes, el parámetro correspondiente es $\kappa=z-d$.

Pongo
$$
 b=z-\kappa,\qquad r_*=\log((1+e^\kappa)/2),\qquad C=\log(1/(2c)).
$$
**Lema de orden.** Cuando $b\ge r_*$,
$$
 \lim_{n\to\infty} S_n(\kappa)=
     I(z,b)=\int_{\kappa}^{z}-\log(c(1+e^u))\,du .                        \tag{13}
$$
El orden decreciente alcanza el límite. Si $b<r_*$ se tiene $\limsup S_n(\kappa)\le C^2/5 < H_c$. Así en la prueba lineal, para decidir si se puede superar el margen con un solo dato, el orden decreciente basta en todos los casos.

**Interpretación como parejas.** Para el coste lineal se puede elegir un conjunto de filas activas y sumar en ellas $m_p-\kappa$ sin parte positiva. Primero se colocan las inactivas. Una pareja de exponentes $x<y$ con $x+y\le1$ puede cobrarla la fila de $x$ si $y\ge a(1-x)$, y la de $y$ si $x\ge a(1-y)$. El segundo supuesto implica el primero, pues $y-a(1-x)-(x-a(1-y))=(1-a)(y-x)>0$. Por ello, entre las activas basta el orden decreciente. Cuenta una vez cada pareja en que al menos un extremo activo puede cobrarla. Cada pareja pesa el producto de los dos recíprocos. Se resta $\kappa$ por unidad de masa de las activas.

A continuación hago la cuenta con $d\lambda(x)=dx/x$ en $[c,1-c]$, para cualquier subconjunto medible de activos. El paso al límite **uniforme** se justifica así. En cualquier partición fija en intervalos de longitud $\le\epsilon$, la masa de cada celda tiende a su masa $\lambda$ por (3). Se puede representar dentro de cada celda la misma masa de activos que en los primos, con error $o(1)$ total para la partición fija, truncando si hace falta. Se integra entonces el núcleo de parejas con la misma indicadora de actividad en ambas variables. Fuera de los rectángulos que tocan las rectas de frontera $x=y,\ x+y=1,\ x=a(1-y),\ y=a(1-x)$ y el corte $1/2$, las cuentas difieren en $o(1)$ por tratarse de funciones de solo las dos masas de actividad. Los rectángulos afectados están en una unión de franjas de ancho $O(\epsilon)$ de medida producto $O(\epsilon)$, también para los primos con un error $o(1)$ por (3). La diagonal individual pesa $o(1)$. Al enviar $\epsilon$ a cero se obtiene la cota superior deseada sobre todos los órdenes finitos. La inferior de (13) procederá de un orden explícito.

### 4.2. La pérdida de dejar inactivos algunos primos bajos

Como referencia se activan todos los bajos de $[c,1/2]$ y ningún alto. Escribo $I_0\subset[c,1/2]$ para los bajos que se dejan inactivos en la nueva elección. El ahorro de coste es $\kappa\lambda(I_0)$. A cambio pueden perderse parejas o haber que pagar la activación de altos. Para $x\in I_0$ defino
$$
 D(x)=\max(x,a(1-x)),\qquad A(x)=\max(x,1-x/a),\qquad
 r(x)=\lambda(I_0\cap[x,1/2]).
$$
Las letras $A,D$ son locales a este apartado. Se cumple $x\le D(x)\le A(x)\le1-x$. Todas las parejas disponibles con menor extremo $x$ tienen su segundo extremo en $[D(x),1-x]$. Entre $D(x)$ y $A(x)$ solo podía cobrarlas $x$. Por ello se pierde $\log(A(x)/D(x))$ por unidad de masa en $x$. Entre $A(x)$ y $1/2$, cuando el intervalo no sea vacío, se pierde la parte de los bajos inactivos. Su coste es al menos
$$
                     (r(x)-\log(A(x)/x))_+ .                            \tag{14}
$$

Para un alto $1-y$ con $c\le y\le1/2$, las parejas que puede rescatar son exactamente los $x\in I_0\cap[ay,y]$. El coste mínimo conjunto de las parejas sin rescatar y de activar altos es pues
$$
                  \int_c^{1/2}
        \min(\kappa,\lambda(I_0\cap[ay,y]))\frac{dy}{1-y}.                 \tag{15}
$$
Para cargarlo a $x$, tomamos en cada intervalo de (15) los $x$ mayores hasta masa $\kappa$, o todos si no se llega. La medida carece de átomos. Para $x\in I_0$, sea $H(x)$ el coste en $dy/(1-y)$ así asignado. Esta elección se puede escribir con la condición medible $\lambda(I_0\cap[x,y])\le\kappa$ en el intervalo, con empates de masa nula en $x$ para cada $y$. Por Tonelli la integral de $H$ sobre $I_0$ es (15). Si $r(x)\le\kappa$, se cobra todo el intervalo $x\le y\le \min(1/2,x/a)$. Siempre se cobra al menos hasta $y=\min(1/2,xe^\kappa)$, pues $e^\kappa\le1/a$ y $\lambda([x,y])\le\kappa$ allí. En particular
$$
 H(x)\ \begin{cases}
 =\log((1-x)/(1-\min(1/2,x/a)))&\text{si } r(x)\le\kappa,\\
 \ge\log((1-x)/(1-\min(1/2,xe^\kappa)))&\text{si } r(x)>\kappa.
 \end{cases}
$$

### 4.3. La cota puntual que ordena las filas

Escribo $\phi(r)=\log(2e^r-1)$, creciente con $\phi(r_*)=\kappa$, $0\le r_*\le\kappa$. Supongo $b\ge r_*$. Afirmo que, con $r=r(x)$, casi en todo $I_0$,
$$
 \log(A(x)/D(x))+(r-\log(A(x)/x))_++H(x)
                       \ \ge\ \min(\kappa,\phi(r)).                       \tag{16}
$$

* Si $x\ge t_0$, entonces $A=D=x$. Para $r>\kappa$ basta el segundo término. Para $r\le\kappa$ se tiene $x\ge a/2$ y $x\le e^{-r}/2$ por la definición de $r$. Por tanto la izquierda es $r+\log(2(1-x))\ge\phi(r)$.
* Si $x<t_0$, entonces $D=a(1-x)$, $A=1-x/a$. Supongo primero $r\le\kappa$. Para $x\le a/2$ el primer y tercer términos ya suman $z$. Para $x>a/2$ la suma de los tres es
$$
 \log\left(\frac{2\max(1-x/a,xe^r)}a\right)
           \ \ge\ \log\frac{2e^r}{1+ae^r}.
$$
Se minimiza el máximo en la intersección de las dos rectas. Para $r\le r_*$ esta última cota es al menos $\phi(r)$ porque $ae^r(2e^r-1)\le ae^{r_*+\kappa}\le1$ por $b\ge r_*$. Para $r\ge r_*$ se usa la monotonía de la cota.
* Quedan $x<t_0$, $r>\kappa$. Si $x\le a/(1+ae^\kappa)$ entonces $xe^\kappa\le1/2$, y los términos primero y tercero suman al menos $\log(A/(a(1-xe^\kappa)))\ge\kappa$. En efecto $A-ae^\kappa(1-xe^\kappa)=(1-ae^\kappa)(1-(1+ae^\kappa)x/a)\ge0$. Si $x\ge a/(1+ae^\kappa)$, se suma también $\kappa-\log(A/x)$ como cota inferior del segundo término. Se obtiene al menos
$$
 \kappa+\log\!\left(\frac{x}{a(1-\min(1/2,xe^\kappa))}\right)\ge\kappa ,
$$
usando en el caso $xe^\kappa\ge1/2$ que $x\ge a/2$. Así queda (16).

El rango $r(x)$ bajo $1_{I_0}d\lambda$ se distribuye como la longitud en $[0,\lambda(I_0)]$, por continuidad del acumulado. Por (14)–(16) la ventaja sobre la referencia de §4.2 no supera
$$
                  \int_0^{r_*}(\kappa-\phi(r))\,dr .
$$
Se alcanza asintóticamente en el orden descendente. En efecto el término sin recortar en un bajo es $\min(z,g(x))-\kappa$. Es negativo exactamente para $x>(1+e^\kappa)^{-1}$, salvo el extremo en que $\kappa=z$ y puede anularse en una franja. En esa cola $r=\log(1/(2x))$ varía de cero a $r_*$ y $g(x)=\phi(r)$. Las filas altas no cobran nada. La ventaja de recortar esa cola es la integral anterior. Finalmente la integral de $(\min(z,g(x))-\kappa)_+$ en $d\lambda(x)$ es (13), integrando primero los niveles entre $\kappa$ y $z$.

Para $b<r_*$ se aumenta $b$ hasta la raíz única de $b=\log((1+e^{z-b})/2)$, lo cual no disminuye el certificado. La unicidad y la existencia salen de la monotonía y los extremos. En esa raíz $w(\kappa)=C-b$ y $w'\le-1/2$ para $w$ de §2.2. Por (13) la cota es $\le b(C-b)-b^2/4\le C^2/5$. Para $c=9/25$ se tiene $C^2/5<0.021584<H_c$. Se prueba así el lema.

### 4.4. Un límite del certificado con completado aleatorio

Para $d=0.1416$, $a=2/3$, tomo $\alpha=89/100$ y aplico la tangente de la función cóncava $1-\exp(\tau-m)$ en $m=\tau-\log\alpha$. Tomar partes positivas conserva
$$
 G(m)\le\alpha(m-\kappa)_+,\qquad
 b=z-\kappa=\frac1\alpha-1-\log\frac{1-d}{\alpha}.
$$
Se tiene $0.15974<b<0.15975$ y $r_*<0.131$ con este $\kappa$. Por (13), para **cualquier** orden, la suma del lado derecho de (11) sin el error tiene límite superior a lo sumo $\alpha I(z,b)$. Para $0\le u\le z=\log(3/2)$ se cumple $w''(u)\le-6/25$ por derivación, $w(z)=\log(10/9)$ y $w'(z)=-3/5$. Luego
$$
 \alpha I(z,b)\le
 \alpha\left(b\log(10/9)+\frac3{10}b^2-\frac1{25}b^3\right)
                       <0.021649 < H_c .
$$
Esto prueba el límite inferior sobre el umbral de §4, por monotonía en $d$. El otro extremo está probado por (12). No se deduce que existan asignaciones con esa pérdida ni que el orden usado en (12) sea el mejor de todos para la función no lineal.

La comparación es útil para fijar la prioridad. Cambiar solo el orden en (11) con $a=2/3$ deja un margen de menos de $0.0007$ en el dato de entrada entre el límite de este argumento y una condición ya suficiente. El trabajo central es encontrar una minoración para las uniones libres.

## 5. Qué se sabe sobre la hipótesis, y una forma de atacarla en cubos

### 5.1. Se puede fijar la forma de los tamaños

Si $m_j$ son enteros estrictamente crecientes con $\log m_{j+1}/\log m_j\to1$, se cumple para todo $0<a<1$
$$
                    f(a)=\liminf_{j\to\infty} f_{m_j}(a).               \tag{17}
$$
La desigualdad hacia la derecha es inmediata. En un tamaño $M$ arbitrario grande elijo $m$ el último $m_j$ que no excede $M/\log M$. Se tiene $m/M\to0$, $\log m/\log M\to1$. Divido $[1,M]$ en bloques consecutivos de $m$ enteros, con menos de $m$ sobrantes. En cada bloque uso solo los primos $M^a<q\le m$, trasladando sus clases. Los no disponibles de $(m^a,m]$ tienen masa $\log(\log M/\log m)+o(1)=o(1)$ por (3) y el coste del redondeo es $\pi(m)/m=o(1)$. Así se cubre en cada bloque una fracción al menos $f_m(a)-o(1)$ y se concluye la otra desigualdad. El salto de tamaños en (17) se refiere a los logaritmos. Dado solo un tamaño finito, el argumento no se puede repetir hasta el infinito conservando el exponente.

En particular, para (1) basta el enunciado siguiente, que se escribe sin límites de exponentes irracionales.

> Para $N=2^j$ en toda sucesión con $j\to\infty$, toda unión de una clase por cada primo $N^2<q\le N^3$ ocupa en $[1,N^3]$ al menos $(1/7-o(1))N^3$ sitios.

También se puede usar $N=j!$. En ambos casos $m_j=N^3$ satisface (17), en el segundo por $\log((j+1)!)=\log(j!)+O(\log(j+1))$ y $\log(j!)\gg j\log j$. No se exige que los intervalos auxiliares de distintas filas coincidan exactamente con esos cubos.

### 5.2. Una obstrucción en la franja de los cubos

En $M=N^3$ llamo $D$ al número de aciertos de $N^2<q\le N^3$ y $s=\log(3/2)$. Para toda elección $\sum D=(s+o(1))M$. Con un único centro en $[1,M]$ la unión tiene densidad $s+o(1)$, pues fuera del centro dos primos no dividen la misma diferencia no nula. Con dos centros y elección libre de uno de ellos para cada primo hay densidad al menos $s/2-o(1)>1/7$. La misma cota vale para dos centros enteros de $[-M,M]$, pues el máximo de la distancia es $2M<N^4$ para $N$ grande. En un centro interior se descartan a lo sumo $\pi(M)=o(M)$ aciertos.

Si falla la hipótesis de (1), es decir, si $f(2/3)<1/7$, se puede elegir $\eta>0$ y una sucesión de cubos con unión de tamaño $\le (1/7-\eta)M$ por (17). Para cada uno se tiene
$$
          \sum_x (D(x)-2)_+
            \ge (s-2/7+2\eta-o(1))M .                                   \tag{18}
$$
La cota sigue con el mismo error tras descartar los aciertos explicados en un conjunto de $o(M)$ sitios **si su masa de incidencias es $o(M)$**. No basta el número de sitios sin la segunda condición. Lo que se exige en (18) es más de $0.11975 M$ aciertos por encima de los dos primeros. La desigualdad es directa al pagar a lo sumo dos por punto. Se puede recortar en ambos extremos de la franja con el coste exacto de (3). Por ejemplo al quedarse con $M^{2/3}<q\le M^{9/10}$ el coeficiente $s-2/7$ se reemplaza por $\log(27/20)-2/7>0.01438$.

Hay una versión robusta para esta franja más corta. Sea $U$ la unión inicial. En la lista de aciertos del intervalo recortado retiro repetidamente todo sitio que tenga una o dos incidencias vivas y toda etiqueta que conserve menos de $1/25$ de su fila inicial. Los sitios retirados cuestan a lo sumo $2|U|$ en total. Las etiquetas cuestan a lo sumo una vigesimoquinta parte de las incidencias iniciales. Al detenerse quedan al menos
$$
        \left(\frac{24}{25}\log\frac{27}{20}-\frac27+2\eta-o(1)\right)M
        >0.00238M                                                        \tag{19}
$$
incidencias, cada sitio con al menos tres etiquetas, cada etiqueta aún con al menos $1/25$ de su longitud y dos etiquetas distintas compartiendo como máximo un sitio. Así, para (1) basta impedir esta cantidad de incidencias en esas condiciones y esa franja. Aquí también se necesita respetar el tamaño de la unión $\le(1/7-\eta)M$. En particular no se afirma que la existencia aislada de muchos sitios triples contradiga la cota. Una elección uniforme independiente tiene unión de densidad media $1/3+o(1)$ por (3). Su comportamiento no minoriza el de la elección óptima.

### 5.3. Punto que falta

Cauchy aplicado a $D$ en su soporte daría la hipótesis de (1) si $\sum D^2/M$ no superase $7s^2+o(1)$. Este ensayo falla incluso con **un** centro, que permite grado $\pi(M)-\pi(N^2)\gg M/\log M$ en un punto por la cota inferior elemental para $\pi$. Para verla, $\binom{2m}m\ge 4^m/(2m+1)$ y la potencia de cada primo en el binomial es a lo sumo $2m$ por los pisos de las valoraciones. El punto de grado enorme es barato en (18) y ruinoso en el cuadrado.

La reducción de [B-324](../descuento_general/alcance.md) usaba el descuento en una franja fija íntegramente anterior a cada anclaje, como en la primera parte de (2). El producto del complemento en la segunda parte da un intervalo de anclajes más largo, con coste exacto. [B-332](../reciprocidad_cruces/alcance.md) y [B-238](../opus_superior/alcance.md) motivan la cuenta de parejas y el contraste de (4). Las condiciones de varias filas de [B-330](../vecinos_fijos/informe.md) y las cuotas de [B-331](../dos_aciertos/informe.md) tienen más información sobre los puntos comunes. No las uso como premisas.

El primer paso siguiente es estudiar la lista que sobrevive en (19) con las posiciones en las progresiones **enteras**. Si la cota numérica sigue fuera de alcance, se puede atacar la mejora estricta en una franja inferior usando (6). Para ella basta una fracción positiva, sin imponer $1/7$. La obstrucción de (19) es una condición necesaria de fallo para el problema auxiliar. No se ha deducido la existencia de una cobertura de Erdős de tal fallo.

## 6. Procedencia y control

Revisé el obstáculo de la ronda, los alcances de B-324, B-332 y B-238 y las partes pertinentes de B-330 y B-331 en la copia indicada al principio. La ficha B-336 del catálogo conserva sus huellas. El [control de autor](verificar.py) usa aritmética racional para (1)–(4), (8)–(12), (16) y los márgenes de §§4 y 5. Comprueba el completado con un caso finito, el recuento en un orden y las alternativas de activación en un pequeño sistema ponderado. Contiene falsaciones en modo normal y optimizado. Los límites, los cuantificadores y el argumento de orden requieren comprobación matemática. No se verifican en Lean en esta entrega.
