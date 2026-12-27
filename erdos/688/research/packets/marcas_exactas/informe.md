# B-161 · Residuos de la fase exacta y elección de la tercera clase

Codex, marcas_exactas, 26 de diciembre de 2026. Argumento de autor para revisión independiente. El punto de partida es [(16) de B-157](../marca_tercera/informe.md#8-frecuencia-que-distingue-el-modelo-y-siguiente-ensayo). No se presupone ninguna estimación de aquel informe.

**Conclusiones.** En las tres franjas de ejemplo, para clases enteras arbitrarias, queda por acotar la diagonal en la mitad inferior y los residuos $0<|t|<n^{0{,}05445}$ con $10\nmid t$. El resto del núcleo de (16) cuesta $O(n)$ aun antes del recorte. Una estimación cuadrática controla también las excepciones al multiplicar la fase por un entero común. No aísla el multiplicador uno.

Obtengo (16) sin recorte y con término principal para menús aleatorios de hasta $n^{0{,}15}$ opciones uniformes por primo de la tercera franja. Se permite elegir todas las clases de las tres franjas **después** de observar todos los menús. Hay una versión determinista de (16) con recorte para una tercera franja dada por raíces de un polinomio común de grado fijo y altura polinómica. Para la pérdida $W$ hay una prueba directa que admite menús uniformes de $\lfloor\alpha r\rfloor$ clases en cada primo $r$ de la tercera franja para cualquier $0<\alpha<1$ fijo. Si la probabilidad condicional de inclusión por residuo tiende a cero, el grado en la tercera franja tiene ley asintótica de Poisson de forma simultánea para todas las selecciones. Las conclusiones probabilísticas dejan fuera las elecciones excepcionales que importan en el #688.

**Ensayo y parada.** Intenté estimar por separado cada residuo no nulo al variar el tercer primo. Una objeción es trasladar todas las primeras filas a un punto y adaptar la tercera clase en cada primo después de conocer las intersecciones. Examino ese caso y la necesidad del recorte en §§4–5. El criterio de parada era una cota cuantitativa para clases arbitrarias o una obstrucción precisa al ensayo. Quedan abiertas la cota completa para clases libres, la mejora general de $1/e$ y las dos preguntas de Erdős.

## 1. Notación, presupuesto y mediana

Fijo $1/e<u<v<3/8$ y tres familias disjuntas $A,B,C$ de primos de $(n^u,n^v]$. Pongo $P=n^a,Q=n^b,R=n^c$ para cotas superiores respectivas, $u<a,b,c\le v$, y $r>n^d$ para $r\in C$, con $d\ge u$. Aquí $c$ es extremo de la tercera franja. El corte del problema se denotará por $\xi$. Sean
$$
 \delta=a+b+c-1,\qquad 0<\delta<1/8,\qquad 2\delta<d.
$$
Para las franjas $(0{,}369,0{,}3693],(0{,}3693,0{,}3696],(0{,}3696,0{,}370]$ de exponentes, $\delta=0{,}1089$ y $c-2\delta=0{,}1522$. Siempre los extremos inferiores son estrictos.

Se elige una clase $b_p$ por primo. Escribo $I=[1,n]\cap\mathbb Z$, $X_p=\{x\in I:x\equiv b_p\bmod p\}$, $X_{pq}=X_p\cap X_q$, $D_A=\sum_{p\in A}1_{X_p}$, $s_A=\sum_{p\in A}1/p$, y análogamente. Sean $D=D_A+D_B+D_C$, $W=\sum_I(D-1)_+$, $w=W/n$, y $\mathbb E$ la media uniforme en $I$. Por el teorema chino del resto y un redondeo por pareja,
$$
 M=\sum_I D_A D_B=n s_A s_B+O(PQ),\qquad |X_{pq}|=n/(pq)+O(1)<r .
$$
La última desigualdad vale eventualmente porque $3u>1$. Las masas son $O(1)$ por Mertens. Una franja completa de extremos fijos $l<h$ tiene masa $\log(h/l)+o(1)$. Uso también $\pi(x)\ll x/\log x$. Para afirmaciones sobre la mediana o una pérdida lineal supongo $s_A,s_B,s_C$ separadas de cero, salvo que se indiquen otras hipótesis.

Escribo $E$ para un peso de posiciones $0\le E(x)\le1$. En la mitad inferior vale $\sum E D_A D_B=M/2$ y se toma primero el menor $D_C$, deshaciendo empates con cualquier orden y pudiendo fraccionar el último átomo. También vale la convención de una mitad por posiciones completas con error $\le |A||B|=o(n)$ en la masa. En $\mathbb F_r$ uso
$$
 \Delta_{pqr}=p^{-2}-q^{-2},\qquad t_{pqr}(x)=(b_r-x)\Delta_{pqr}.
$$
Represento los residuos por $|t|\le(r-1)/2$. El núcleo es
$$
 K_r(t)=\left|\frac1{h_r}\sum_{j=0}^{h_r-1}e(jt/r)\right|^2,\quad
 h_r=\lceil r/10\rceil,\quad e(z)=\exp(2\pi\mathrm i z).
$$
El lado izquierdo de (16) con peso $E$ es $S(E)=\sum_{p,q,r}\sum_{x\in X_{pq}} E(x)K_r(t_{pqr}(x))$. Por ortogonalidad $K_r(0)=1$, $\sum_t K_r(t)=r/h_r\le10$.

Si $\Delta=0$, entonces $r\mid q^2-p^2\ne0$. Hay $O(1)$ tales $r$ por pareja por tamaño. Su coste total es $O(M)$ y se pueden separar. En el ejemplo $p,q<r$ los primos son impares para $n$ grande, luego ni $p-q$ ni $p+q$ son múltiplos de $r$. Escribo $M_r$ para la masa de las parejas con $\Delta\ne0$ antes del recorte. La parte de $t=0$ de esas parejas es la diagonal
$$
 J(E)=\sum_x E(x)D_A(x)D_B(x)D_C(x)
$$
salvo las ternas coincidentes de $\Delta=0$, a lo sumo $O(PQ)$ por unicidad triple. En todo caso $J(E)\le S(E)$.

**Implicación para el #688.** Para $H=\{D\ge2\}$, $Z=D_A-(s_A/s_C)D_C$ se tiene
$$
 \mathbb E1_H Z^2\ll w+n^{2v-1}.
$$
La diagonal cuesta $O(w)$ por $1_H D\le2(D-1)_+$. En los productos de primos distintos se quita $1_H$, y el término principal es no positivo al completar el cuadrado de la suma de coeficientes ponderados por $1/p$, que es cero. Quedan $O(n^{2v})$ redondeos. En $D_C<T$, $T\ge1$, usamos $D_C^2\le T D_C$ y repetimos para $B$. Por Cauchy resulta
$$
 \mathbb E1_{D_C<T}D_A D_B\ll T w+n^{2v-1}.                         \tag{1}
$$
Si $\sum E D_A D_B\gg n$ y $J(E)\ll n$, queda masa comparable a $n$ con $D_C<T$ para algún $T$ fijo por Markov. Por (1) se tiene $W\gg n$. En una cobertura con corte $\xi\to1/e$ y una clase por primo $n^\xi<p\le n$, toda franja fija por encima de $1/e$ está finalmente disponible. Para $0<\xi_0<1/e$ los primos usados son finalmente mayores que $n^{\xi_0}$ y su capacidad es $\le n\log(1/\xi_0)+o(n)$, con un redondeo por primo. La capacidad debe pagar $n+W$. Al hacer $\xi_0\uparrow 1/e$ resultaría $W=o(n)$. Este argumento también admite $o(n)$ huecos.

## 2. Dos proyecciones exactas

Por ahora $\Delta\ne0$ en todas las sumas. Para cada $r$ defino las dos funciones enteras
$$
 H_r(t)=\sum_{p,q}\#\{x\in X_{pq}:(b_r-x)\Delta=t\},\qquad
 F_{r,t}(z)=\sum_{p,q}\#\{x\in X_{pq}:x+t/\Delta=z\bmod r\}.
$$
Vale $H_r(t)=F_{r,t}(b_r)$. Una fija la clase y varía el desplazamiento, la otra fija el desplazamiento y varía la clase. Ambas suman $M_r$ en la variable libre. Es esencial calcularlas sobre **todo** $I$. Aplicaré positividad al recortar.

Para cualquiera de ellas, denotada por $f$, se cumple
$$
 \max_{j\ne0}\left|\sum_{\ell\bmod r} f(\ell)e(j\ell/r)\right|
 \ll PQ\log(2n),\qquad
 \sum_\ell |f(\ell)-M_r/r|^2\ll (PQ\log(2n))^2 .                     \tag{2}
$$
En efecto, $X_{pq}$ recorre $x_0+kpq$ con $k$ en un intervalo de enteros. El paso en $H_r$ es $-pq\Delta=p/q-q/p$, y en $F_{r,t}$ es $pq$. Los inicios pueden variar arbitrariamente por pareja.

* Cada paso producto aparece a lo sumo $1+PQ/r$ veces, pues los productos enteros son distintos.
* Para un cociente dado $z=p/q\bmod r$, ordenamos los vectores $(p,q)$ por $p/q$ real. Los triángulos con vértice en el origen y dos vectores consecutivos tienen interiores disjuntos, están contenidos en $[0,P]\times[0,Q]$ y tienen área al menos $r/2$. El determinante es múltiplo de $r$ y no nulo por primalidad y disjunción. Hay a lo sumo $1+2PQ/r$ vectores. La ecuación $z-z^{-1}=h$ tiene a lo sumo dos raíces.

Como $PQ\gg r$, la multiplicidad es $O(PQ/r)$ en ambos casos. Para una frecuencia fija $j\ne0$, la suma de los mayorantes geométricos $1/(2\|jh/r\|)$ sobre pasos no nulos es $O(r\log(2r))$, al permutar los residuos. Esto da la primera cota y Parseval da la segunda.

## 3. Qué queda del núcleo sin hipótesis nuevas

Para cualquier intervalo cíclico $L$ de $m$ residuos, (2) da
$$
 \sum_{\ell\in L} f(\ell)\ll m M_r/r+PQ\log(2n).                     \tag{3}
$$
Si $m=0$ es inmediato. Si $2m>r$ basta la masa total. En otro caso se traslada $L$ a $[0,m)$ y se usa el mayorante $m^{-1}1_{[0,2m)}*1_{(-2m,0]}$ con convolución por suma en el ciclo. Su masa es $4m$, sus coeficientes de Fourier normalizados son no negativos y suman su valor en cero, dos. La traslación conserva la suma de sus módulos.

Si $t\ne0$, la serie geométrica da $K_r(t)\ll1/t^2$. En $10\mid t$ incluso $K_r(t)\ll r^{-2}$, pues $|\sin(\pi h_rt/r)|\le\pi |t|/r$ y $|\sin(\pi t/r)|\ge 2|t|/r$. Para $T\ge1$, (3) sobre $H_r$ en tramos $2^j T\le|t|<2^{j+1}T$ da
$$
 \sum_{r\in C}\sum_{|t|\ge T} H_r(t)K_r(t)
 \ll \frac nT+\frac{PQR}{T^2}.                                       \tag{4}
$$
Se ha usado $\# C\ll R/\log n$. El coste de los múltiplos no nulos de diez es $O(n\sum_r r^{-2})=o(n)$. Tomando $T=n^{\delta/2}$ el lado derecho de (4) es $O(n)$. En $0<|t|<T$ con $10\nmid t$ se tiene $K_r(t)\asymp 1/t^2$ uniformemente, porque $T/r=o(1)$ y $|\sin(\pi t/10)|\ge\sin(\pi/10)$. Por tanto (16) equivale, hasta constantes, a
$$
 J(E)+\sum_{\substack{p,q,r\\\Delta\ne0}}
 \sum_{\substack{x\in X_{pq}\\0<|t_{pqr}(x)|<n^{\delta/2}\\10\nmid t_{pqr}(x)}}
 \frac{E(x)}{t_{pqr}(x)^2}\ll n.                                    \tag{5}
$$
Aquí $E$ sí es la mitad inferior. El argumento de solo una solución por terna y residuo daría una cola $O(PQR/T)$ antes de contar el ahorro por primalidad. La ganancia en (4) viene de los pasos exactos.

**Escalas comunes.** Sea $\Lambda$ cualquier lista de enteros distintos y no nulos módulo cada $r$. Puede elegirse después de las clases. Por ejemplo sirven los enteros $1\le\lambda\le n^d$. Defino
$$
 N_\lambda=\sum_r\sum_{t\ne0} H_r(t)K_r(\lambda t),\qquad
 N_*=\sum_r(M_r/r)(r/h_r-1)\ll n .
$$
Entonces
$$
 \sum_{\lambda\in\Lambda}|N_\lambda-N_*|^2\ll(PQR)^2.                 \tag{6}
$$
Para cada $r$, al cambiar a $z=\lambda t\ne0$, cada $H_r(z/\lambda)-M_r/r$ tiene norma euclídea sobre la lista $\ll PQ\log(2n)$ por (2) y la inyectividad. Sumamos las normas con pesos $K_r(z)$ de masa a lo sumo nueve y luego en $r$. Así solo $O(n^{2\delta})$ multiplicadores pueden dar $N_\lambda>N_*+n$. También se controla el coste no nulo recortado por positividad. La mera media sobre todos los residuos invertibles en cada primo ya bastaría para hallar alguna escala buena distinta por primo. Aquí se controla cada lista común, incluso de longitud $n^{2\delta+\epsilon}$ con $2\delta+\epsilon<d$, con proporción excepcional $O(n^{-\epsilon})$. El uno puede quedar entre las excepciones. En toda escala la diagonal pesa uno. Por eso (6) no resuelve el obstáculo de $J(E)$.

## 4. Una tercera franja dada por raíces

Sean $A,B$ arbitrarias. Supongamos que un mismo $G\in\mathbb Z[X]$ no nulo de grado $k\le k_0$ fijo y coeficientes de módulo $\le n^L$ con $L$ fijo cumple $G(b_r)=0\bmod r$ para cada $r\in C$. Se permiten raíces distintas, polinomio elegido al final y primos que dividan todos los coeficientes. Entonces la parte no nula de (16) es $O_{k_0,L,u}(n)$ sin recorte y la totalidad cumple (16) con la mitad inferior.

En efecto, para cada entero $t\ne0$, $|t|\le R$, y $p,q,x$ fijos, escribamos $D_0=q^2-p^2$, $A_0=p^2q^2$. Todo $r$ con $\Delta\ne0$ que contribuya a $H_r(t\bmod r)$ divide
$$
 D_0^k\, G\big(x+t A_0/D_0\big).
$$
Este entero tiene altura polinómica, luego si es no nulo hay $O(1)$ posibles primos. Si vale cero, el denominador reducido $|D_0|/\gcd(D_0,t)$ divide el coeficiente principal $l$ de $G$, por coprimalidad de $D_0,A_0$ y el criterio de la raíz racional. Así $|D_0|\mid lt$. Hay $n^{o(1)}$ parejas excepcionales uniformemente en $t$. Basta factorizar $|q-p|(p+q)$ entre los divisores de $|lt|$. Para recordar la cota, dado $\epsilon>0$, cada primo $p\ge2^{1/\epsilon}$ aporta $j+1\le p^{\epsilon j}$ a la función de divisores para exponente $j$. Para los demás el cociente correspondiente tiene máximo finito. Esto basta en altura polinómica.

Sumar en las parejas excepcionales incluso todos los $x$ y $r$ cuesta $O(n^{1-2u+c+o(1)})=o(n)$ por $t$. Las otras cuestan $O(M)$. Sumamos con $O(1/t^2)$ para los representantes no nulos. Para la diagonal, $D_C(x)=O(1)$ salvo a lo sumo $k_0$ raíces enteras, de masa conjunta $O(PQ)=o(n)$. La mediana es acotada y $J(E)\ll n$. Esto incluye las clases comunes trasladadas a un centro de altura polinómica en la tercera franja.

El argumento directo sobre $D_C$ ya da pérdida lineal por (1). La aportación adicional de las evaluaciones racionales es la estimación de las fases no nulas. [Intervalos, ronda 3](../../../concentracion/ronda3/alta.md) usa un presupuesto de factores de $G(x)$ para otras franjas, con grado y altura explícitos y corte $0{,}36$. Aquí no se recupera ese corte.

## 5. Menús polinómicos y uniformidad simultánea del núcleo completo

Fijemos familias de primos disjuntas $A_0,B_0,C_0$ en los rangos de §1. Se siguen separando las parejas con $\Delta=0$, que en el ejemplo no existen. Doy a cada $r\in C_0$ un menú aleatorio $\mathcal M_r$ de clases. En un orden fijo admito dependencia de los menús anteriores y exijo para todo residuo $z$
$$
 \Pr(z\in\mathcal M_r\mid\text{menús anteriores})\le n^\kappa/r,
 \qquad 0\le\kappa<c-2\delta.                                         \tag{7}
$$
Sirven, por ejemplo, subconjuntos uniformes independientes de tamaño $\lfloor n^\kappa\rfloor$. La selección posterior puede examinar la totalidad de los menús. Para la versión general de (7) no se supone ese tope de tamaño en cada realización.

**Resultado.** Tomemos $\epsilon>0$ con $2\epsilon<c-2\delta-\kappa$, $3\epsilon<d-2\delta$. Salvo con probabilidad $\le\exp(-\Omega(n^{d-\delta-\epsilon}))$ se cumple simultáneamente lo siguiente.

* Pueden elegirse $A\subseteq A_0,B\subseteq B_0$ con cualquier clase por primo. Pueden elegirse $C\subseteq C_0$ y cualquier clase $b_r\in\mathcal M_r$ en cada primo retenido.
* Para todos los enteros $|t|\le R$ se tiene
$$
 \sum_{r\in C}\left|H_r(t\bmod r)-M/r\right|\ll n^{1-\epsilon}.       \tag{8}
$$
En particular
$$
 J(1)=M s_C+O(n^{1-\epsilon}),\qquad
 S(1)=M\sum_{r\in C}1/h_r+\sum_{r\in C}(M-M_r)+O(n^{1-\epsilon}).                         \tag{9}
$$

En (9) la prueba usa primero $t=0$ y luego (8) para cada $t$ con el mayorante $O(1/(1+t^2))$ y restricción $2|t|<r$. Se restituyen las parejas con $\Delta=0$, con coste $O(PQ)$ en la diagonal y exactamente $\sum_r(M-M_r)=O(n)$ en el núcleo. De ahí sale (16) para toda máscara común por positividad, incluso la mediana. En el ejemplo se pueden tomar $\kappa=0{,}15$ y $\epsilon=0{,}0004$.

### 5.1. Asignación fija de las dos primeras franjas

Fijados $A,B$ y sus clases, pongamos $Y_{r,t}(z)=(r/n)F_{r,t}(z)$ y $m_r=M_r/n$. El valor medio en $z$ es $m_r$. Por (2),
$$
 \sum_z |Y_{r,t}(z)-m_r|^2\ll (rPQ\log(2n)/n)^2 .
$$
Sea $Z_{r,t}=\max_{z\in\mathcal M_r}|Y_{r,t}(z)-m_r|$, cero para el vacío. Al acotar el cuadrado del máximo por la suma y usar (7) obtenemos
$$
 \mathbb E[Z_{r,t}\mid\text{pasado}]
 \ll n^{(\kappa+c+2a+2b-2)/2}\log(2n)=o(n^{-\epsilon}).
$$
En este apartado la esperanza es probabilística. Además $Z_{r,t}\le 2n^\delta$ para $n$ grande, pues cada pareja contribuye a lo sumo uno al recuento en un residuo, y $m_r=O(1)$. Fijamos $\lambda=n^{d-\delta}/2$. Por $0\le\lambda Z_{r,t}/r\le1$ y $e^x\le1+2x$ en ese intervalo, el momento exponencial condicional está mayorado por $\exp((2\lambda/r)o(n^{-\epsilon}))$. Iterando y aplicando Markov,
$$
 \Pr\left\{\sum_{r\in C_0} Z_{r,t}/r>n^{-\epsilon}\right\}
 \le\exp(-\Omega(n^{d-\delta-\epsilon})).                              \tag{10}
$$
Una unión sobre todas las asignaciones literales de $A,B$ no estaría justificada por este exponente.

### 5.2. Aproximación por parejas antes de observar los menús

Sea $\eta=n^{-\epsilon}$, $L=n^\delta$. En una asignación fija tomamos una pareja $(p,q)$ con sus clases verdaderas con probabilidad $1/(pq)$ por pareja y el símbolo vacío con la masa restante. Esta es no negativa por Mertens y la estrechez de las franjas. Para cada prueba $(r,t,z)$, la observación de esa pareja vale
$$
 \frac{pqr}{n}\,\#\{x\in X_{pq}:x+t/\Delta=z\bmod r\}.
$$
Con el símbolo vacío o en una pareja de $\Delta=0$ vale cero. La media es $Y_{r,t}(z)$ y los valores están en $[0,L]$. El mismo registro de una pareja sirve para **todas** las pruebas. Con
$$
 k=\left\lceil100 L\eta^{-2}\log(2n)\right\rceil
$$
extracciones independientes existe una palabra de $k$ símbolos cuyas medias empíricas satisfacen simultáneamente
$$
 |\widehat Y-Y|\le\eta(1+Y).                                           \tag{11}
$$
Para verlo, para una variable $V\in[0,L]$ de media $y$, por convexidad y $e^s-1-s\le s^2$ si $|s|\le1/2$,
$\mathbb E\exp(s(V-y)/L)\le\exp(y s^2/L)$. Aplicar Markov con $s=\pm\eta/2$ da probabilidad de fallo a lo sumo $2\exp(-k\eta^2/(4L))$ para la media. Hay a lo sumo $O(n^3)$ pruebas al incluir todos los $|t|\le R$. Esto prueba la existencia sin condicionar ningún menú real.

Los símbolos posibles son polinómicamente muchos. Por cada palabra admisible fijamos un representante entre las asignaciones que satisfacen (11) con esa palabra. La colección se fija antes de los sorteos de los menús. Tiene tamaño a lo sumo $\exp(O(n^{\delta+2\epsilon}\log^2(2n)))$. Si $Y'$ corresponde al representante y $Y$ a cualquier asignación con la misma palabra, por (11)
$$
 |Y-Y'|\le4\eta(1+Y'),\qquad |m_r-m'_r|\le4\eta(1+m'_r).
$$
La segunda desigualdad sigue por promedio en $z$. Podemos ahora unir (10) sobre todos los representantes y $t$ pues $\delta+2\epsilon<d-\delta-\epsilon$. Para cada asignación elegida al final, en un menú no vacío
$$
 Z_{r,t}\le(1+4\eta) Z'_{r,t}+8\eta(1+m'_r).
$$
Al sumar sobre $r$ con pesos $1/r$ y usar $m'_r=O(1)$ queda (8) con $M_r$ tras multiplicar por $n$. Sustituir $M_r$ por $M$ cuesta a lo sumo $n^{-d}\sum_r(M-M_r)=O(n^{1-d})$. Así se permite elegir las clases de las tres franjas al final y no se descarta ningún primo obligatorio de $C_0$.

### 5.3. Un pico que el recorte suprime

Si las franjas son completas y en (7) se ensaya $\kappa>1-a-b$ con $\kappa<d$, los menús uniformes independientes de tamaño $\lfloor n^\kappa\rfloor$ dan una obstrucción a (9). Elegimos todas las clases de $A,B$ por uno y en $C$ elegimos esa clase cuando esté disponible. La media del número de disponibilidades es $\lfloor n^\kappa\rfloor s_C$ y la varianza no la supera. Por Chebyshev, con probabilidad tendente a uno $D_C(1)\gg n^\kappa$. Como $|A||B|=n^{a+b+o(1)}$ por Mertens en intervalos finales de anchura fija arbitrariamente pequeña, esa posición por sí sola da $J(1)\gg n^{a+b+\kappa+o(1)}$. Aquí $J(1)$ denota la diagonal con peso constante uno. En cambio la masa de posiciones con $D_C(x)\ge D_C(1)$ es a lo sumo $|A||B||C|/D_C(1)\ll n^{1+\delta-\kappa}=o(n)$ por unicidad triple. Se excluye el pico en la mitad inferior. No es un contraejemplo a (16). En el ejemplo queda un intervalo entre $0{,}1522$ y $0{,}2611$ para la pregunta sin recorte.

## 6. Menús de una fracción fija de todas las clases

Para la pérdida sola hay una conclusión más amplia. Bastan dos familias $A,C$ de masa separada de cero, $A$ por debajo de $n^a$, $C$ por encima de $n^d$ con $a<d$. En esta sección sirve cualquier $1/e<u<v<1/2$ que contenga ambas franjas. Por Mertens $s_A\le1/3$ eventualmente. $C$ es fija antes de los sorteos. Se permiten todos los primos y clases exteriores a $A,C$ al medir $W$.

Para cada $r\in C$ se sortea independientemente un subconjunto uniforme $\mathcal M_r$ de $\lfloor\alpha r\rfloor$ clases con $0<\alpha<1$ fijo. Para cualquier asignación, incluso mirando todos los menús primero, sea
$$
 B_{\rm fuera}=\sum_{r\in C:\ b_r\notin\mathcal M_r}1/r .
$$
Con probabilidad tendente a uno vale simultáneamente para todas las asignaciones, con $0<\theta<1/3$ fijo,
$$
 \boxed{\quad \frac{W}{n}+\theta s_A B_{\rm fuera}
 \ \ge\ \theta s_A s_C(1-\alpha)^{\,1/[s_C(1-\theta)^2]}-o(1).\quad}     \tag{12}
$$
También se permite elegir $A$ dentro de una familia fija inicial tras el sorteo, con $s_A\ge c_0>0$ fijo. La pérdida lineal si $B_{\rm fuera}=o(1)$ se obtiene aun usando solo esas dos franjas. Las constantes pueden ser muy pequeñas.

### 6.1. Coste determinista de las clases que evitan la unión

Sean $s=s_A$, $U=1_{D_A>0}$, $g=D_A-U$, $w_A=\mathbb E g$ y $\rho=n^{2v-1}$. Para cada $r$ consideramos la lista
$$
 \mathcal B_r=\left\{z:\frac r n\sum_{x\equiv z\bmod r,\ x\in I} U(x)<\theta s\right\},
 \qquad k_r=|\mathcal B_r|,\qquad T=\sum_r k_r/r.
$$
Afirmo que, uniformemente en todas las clases de $A$,
$$
 T\le (1-\theta)^{-2}+o(1).                                           \tag{13}
$$
Por $g^2+g=D_A(D_A-1)$ y la cuenta de parejas,
$\operatorname{Var}g\le s^2-w_A-w_A^2+O(\rho)$, así que $w_A\le s^2+O(\rho)$. En toda clase de $r$, el promedio de $D_A$ con factor $r/n$ es $s+O(\rho)$. Sea $L(x)=\sum_{r\in C}1_{x\bmod r\in\mathcal B_r}$. Como hay a lo sumo $n^v T$ clases marcadas y las de un mismo primo son disjuntas, el resto chino da
$$
 \mathbb E L=T+O(\rho T),\quad
 \operatorname{Var}L\le T+O(\rho(T+T^2)),\quad
 \operatorname{Cov}(g,L)\ge T((1-\theta)s-w_A-O(\rho)).
$$
El paréntesis queda separado de cero por $s\ge c_0$ y $s\le1/3$. Si $T>0$, Cauchy tras dividir por $T$ da
$$
 T((1-\theta)s-w_A-O(\rho))^2
 \le (s^2-w_A-w_A^2+O(\rho))(1+O(\rho(1+T))).
$$
Absorber el término $O(\rho T)$ da primero $T=O(1)$. Luego se usa
$$
 ((1-\theta)s-w_A)^2-(1-\theta)^2(s^2-w_A-w_A^2)
 =w_A(1-\theta)(1-\theta-2s)+w_A^2(1+(1-\theta)^2)\ge0.
$$
Esto prueba (13) sin una hipótesis previa de pérdida pequeña.

### 6.2. Sorteo y elección posterior

Para una asignación fija de $A$, la probabilidad de que $\mathcal M_r$ evite toda $\mathcal B_r$ es
$$
 \binom{r-k_r}{m_r}/\binom r{m_r}\ \ge\ (1-\alpha)^{k_r}-o(1),
 \qquad m_r=\lfloor\alpha r\rfloor .
$$
Para $k_r\le\log n$ se expande como producto de $1-m_r/(r-j)$, $0\le j<k_r$, con error unilateral $O((\log n)^2/r)$. Para $k_r>\log n$ basta la no negatividad. La media de la masa de los primos que evitan la lista es por convexidad al menos
$$
 s_C(1-\alpha)^{T/s_C}-o(1)\ge s_C(1-\alpha)^{\,1/[s_C(1-\theta)^2]}-o(1).
$$
La probabilidad de caer más de $\eta=n^{-(d-a)/4}$ por debajo de la esperanza es $\le\exp(-2\eta^2/\sum_r r^{-2})$. En efecto para un sumando en un intervalo de largo $1/r$ la segunda derivada del logaritmo del momento exponencial es la varianza bajo cambio de pesos y no supera $1/(4r^2)$ por comparación con el punto medio. Se integra dos veces, se suman los logaritmos por independencia y se optimiza Markov. Como $\sum_r r^{-2}\le n^{-d}s_C$, podemos unir sobre las $\exp(O(n^a\log n))$ posibles elecciones de $A$ y sus clases.

Si el menú evita la lista, o bien $r$ contribuye a $B_{\rm fuera}$ o bien la clase elegida cuesta al menos $\theta s n/r$ aciertos sobre la unión de $A$. Se suman con multiplicidad porque cada uno de esos aciertos es redundante. Esto prueba (12). Que cada residuo aislado tenga probabilidad de inclusión $\le\alpha$ no justificaría el argumento de evitación de toda una lista.

### 6.3. Presupuesto adicional si se usan todas las filas bajas

Hay una mejora para una hipotética sucesión con $W=o(n)$ que incluya todas las clases de primos entre $n^\xi$ y $\sqrt n$ con $\xi\to1/e$, y con $A,C$ fijas como antes. En esta situación, con probabilidad tendente a uno toda elección de pérdida sublineal debe satisfacer, en el sentido de cualquier margen fijo,
$$
 B_{\rm fuera}\ \ge\ s_C(1-\alpha)^{\,1+\log(2)/s_C}-o(1).             \tag{14}
$$
Para precisar los cuantificadores se puede fijar cualquier sucesión $z_n\to0$ y exigir $W\le z_n n$ para todas las asignaciones consideradas. La pérdida incluye ahora las filas bajas adicionales.

En efecto, fijemos $v<v'<1/2$ y sumemos a $L$ todas las filas realmente elegidas hasta $n^{v'}$ desde el corte, salvo las de $C$. Denotemos su masa por $s_0$. En la fila de $p\in A$ se tiene $g=D_A-1$, de promedio con factor $p/n$ igual a $s-1/p+O(n^{2v'-1})$. Para las demás filas agregadas, el producto con $D_A$ da $s$ por su masa salvo redondeos y el producto total con $U$ es $O(W/n)$ en media. Por tanto la nueva covarianza es al menos $s((1-\theta)T+s_0)-o(1)$, pues $w_A=o(1)$ y $T=O(1)$. Las etiquetas de las filas añadidas no figuran en las listas de $C$. La varianza del nuevo $L$ es a lo sumo $T+s_0+o(1)$ por el mismo recuento y la de $g$ a lo sumo $s^2+o(1)$. Así
$$
 (1-\theta)(T+s_0)\le (1-\theta)T+s_0\le\sqrt{T+s_0}+o(1).
$$
Resulta $T\le(1-\theta)^{-2}-s_0+o(1)$. Se usa en la estimación probabilística anterior **antes** de sustituir la cota (13). La concentración se ha probado para la lista de $A$ sola y es simultánea, por lo que las filas añadidas pueden depender del sorteo. Finalmente $s_0=\log(v'/\xi)-s_C+o(1)$. Se toma $v'\uparrow1/2$ y luego $\theta\downarrow0$, siempre fijos antes del límite en $n$, lo que da (14).

En [B-79](../menus/informe.md) se admite dependencia de menús de tamaño subpolinómico y se estiman los huecos en otras franjas. [B-80](../unica/informe.md) predice un residuo por primo con correcciones sucesivas y estudia la elección aleatoria de una clase sin reselección. (12) trata una fracción fija de todas las clases con selección posterior, al precio de la ley de evitación y de trabajar bajo la raíz. El coste de opciones alternativas en [B-102, §§3–4](../distancia/informe.md) es análogo al que aparece en (14). Aquí la lista se obtiene directamente de la unión de $A$ y se mide qué parte puede evitar un sorteo uniforme. La prueba no usa el resultado de compresión de B-102.

## 7. Ley del grado si la probabilidad de inclusión tiende a cero

Para este resultado solo se usa la familia inicial $C_0$ de primos entre $n^u$ y $n^v$ con $0<u<v<1/2$ fijos. En cualquier orden fijo se sortean menús tales que
$$
 \Pr(z\in\mathcal M_r\mid\text{menús anteriores})\le\beta_n=o(1)
 \quad\text{para cada clase de cada }r .
$$
Por ejemplo pueden ofrecerse $\lfloor r/\log\log n\rfloor$ clases uniformes sin reposición por primo. Se permiten correlaciones condicionadas como en (7). Con probabilidad tendente a uno, **para todas** las subfamilias $C\subseteq C_0$ y todas las elecciones $b_r\in\mathcal M_r$ tras observar los menús, se tiene
$$
 \left\|\mathcal L_I(D_C)-\operatorname{Poisson}(s_C)\right\|_1=o(1),
 \qquad
 \frac1n\sum_{x\in I}(D_C(x)-1)_+
 =s_C-1+\exp(-s_C)+o(1).                                             \tag{15}
$$
La ley de la izquierda se obtiene al tomar una posición uniforme, con las clases ya fijadas. La norma es la suma de módulos sobre los enteros no negativos. El error uniforme tiende a cero en probabilidad. El segundo resultado se deduce del átomo cero y del primer momento, que es $s_C+o(1)$ por el redondeo individual.

### 7.1. Una prueba por conjuntos de posiciones

Tomemos un grupo fijo de primos de $C_0$ mayores que $n^d$, con $d>0$, y una colección determinista $\mathcal Y$ de subconjuntos de $I$ de cardinal $\le\exp(O(n^a\log n))$ con $0<a<d$. Con probabilidad tendente a uno, uniformemente en $Y\in\mathcal Y$, en cada subgrupo $J$ y sus elecciones posteriores en los menús,
$$
 \left|\mathbb E 1_Y D_J-(|Y|/n)s_J\right|=o(1).                       \tag{16a}
$$

Para un $Y$ fijo y $\eta>0$ fija, marcamos las clases con
$|(r/n)\sum_{x\in I,\ x\equiv z\bmod r}1_Y(x)-|Y|/n|>\eta$.
El coste total de esas listas, sumando $1/r$ por clase, es $O_\eta(1)$. En efecto, por separado para cada signo, si $T$ es el coste y $L$ la suma de indicadoras de las filas marcadas, siguen valiendo las cotas de media y varianza de §6.1. Ahora $|\operatorname{Cov}(1_Y,L)|\ge(\eta-O(\rho))T$. Cauchy con $\operatorname{Var}1_Y\le1$ y absorción dan la cota.

La probabilidad condicional de alcanzar una lista de $k_r$ clases es a lo sumo $\beta_n k_r$. Para la masa de los primos cuyo menú alcance su lista, el argumento exponencial de (10), con parámetro $n^d$, da probabilidad a lo sumo
$\exp(-\eta n^d+O_\eta(\beta_n n^d))$
de superar $\eta$. Basta aplicar $e^x\le1+2x$ en $[0,1]$ a la indicadora multiplicada por $n^d/r$. La unión sobre $\mathcal Y$ todavía da probabilidad $o(1)$. En el resto, cualquier selección tiene error $\le\eta s_J+2\eta$, porque el promedio en cada clase con factor $r/n$ está en $[0,1+r/n]$. Tomar $\eta$ arbitrariamente pequeña prueba (16a).

### 7.2. Paso por franjas

Fijemos un entero grande $m$. Dividimos $[u,v]$ en $m$ intervalos iguales y retiramos al principio de cada uno un tramo de longitud $(v-u)/m^2$. Los grupos retenidos están separados por márgenes fijos para ese $m$. Por Mertens, el total retirado es $O(1/m)+o(1)$ en masa y cada grupo pesa $O(1/m)+o(1)$. Descartar provisionalmente esos primos cambia el grado en una proporción $O(1/m)+o(1)$ de posiciones por la suma de sus incidencias.

Al pasar al siguiente grupo, sea $D_0$ el grado de las elecciones previas retenidas y $J$ cualquier subgrupo de los primos nuevos. Usamos (16a) con todos los conjuntos $\{D_0\in S\}$, para todas las elecciones anteriores y todos los subconjuntos de los valores posibles del grado. Si las filas anteriores son de primos $\le n^a$, hay a lo sumo $(n+1)^{n^a}2^{1+n^a}$ conjuntos y el nuevo grupo está por encima de $n^d$, $d>a$. En el primer grupo $D_0=0$. La colección se forma antes de observar ningún menú, aunque el conjunto usado se escoja al final.

Denotemos por $\nu$ la ley de $D_0$ y por $\sigma$ la medida de masas $\mathbb E1_{D_0=k}D_J$ en $k$. Por (16a), $\|\sigma-s_J\nu\|_1=o(1)$, tomando los conjuntos de signos positivo y negativo. Si $\tau$ desplaza una unidad hacia la derecha, la ley de $D_0+D_J$ difiere de $\nu+\tau\sigma-\sigma$ en norma uno a lo sumo
$$
 2\mathbb E D_J(D_J-1)\le 2s_J^2+O(n^{2v-1}).
$$
En cada posición la aproximación es exacta para $D_J=0,1$. Para $D_J=j\ge2$ cuesta a lo sumo $2j\le2j(j-1)$. La cota usa solo el recuento de parejas de $J$.

La nueva ley es, pues, la convolución de $\nu$ con una Bernoulli de parámetro $s_J$ salvo error $O(s_J^2)+o(1)$. Cambiar la Bernoulli por una Poisson del mismo parámetro cuesta $O(s_J^2)$ al comparar los átomos cero, uno y la cola. Las convoluciones por probabilidades contraen la norma uno y las Poisson se suman por el binomio en sus coeficientes. Iterar cuesta $O(\sum_J s_J^2)+o(1)=O(1/m)+o(1)$ para $m$ fijo. Al reponer los primos retirados basta también cambiar el parámetro en $O(1/m)+o(1)$, acoplando con una Poisson independiente de esa media. Elegir $m$ arbitrariamente grande antes de $n$ prueba (15).

Este argumento da en particular pérdida lineal en la propia franja si se retiene masa positiva. Frente a B-79, admite en primos bajos una probabilidad de inclusión que descienda arbitrariamente despacio y controla todos los grados. El argumento de §7.2 usa aquí el margen fijo por debajo de la raíz.

## 8. Obstáculo y relevo

Para el multiplicador uno quedan los términos de (5). En (2) el coste cuadrático por primo, tras normalizar por $r/n$, es del orden superior $n^{2\delta}\log^2(2n)$. Permite una clase excepcional en **cada** $r$. La unión de §5 controla la selección después del sorteo y no excluye que una elección libre busque justamente esas clases. La hipótesis de evitación de §6 puede fallar en menús deterministas que incluyan siempre la clase marcada.

**Siguiente ensayo.** Fijar $t=1$ y probar o refutar uniformemente $\sum_r\max_z F_{r,1}(z)\ll n$ sin recorte. Para cada $r$ la variable $z$ es un solo residuo, común a todas las parejas. El primer caso que falta es descartar que los máximos procedan de muchas parejas distintas de una palabra de §5.2 al variar $r$. La posición racional $x+p^2q^2/(q^2-p^2)$ de §4 da un posible criterio de coincidencia. El ensayo no incluye la diagonal, que necesitará conservar la mediana u otro recorte de masa positiva.

**Fuentes y crédito.** Productor marcas_exactas, ficha B-161 de clave 51f7cfbbbb5568a29b0fcbed6638667a436d97f4c18676d377da54e6ceeb3957. Base de reserva 0788b395eb2540bb2a3b5698096d37d2c11dfc72 y copia de trabajo 1415f062b58d9e1b7a22e956c8f91288ef940495, rama r19/marcas_exactas, versiones 12/4/16. Sin remoto. Al cotejar la referencia local 824d735248a274b955d353bf46f906bcfa902267, versiones 13/4/18, se conservan el encargo y las fuentes de la ficha.

Leí las tres entradas de la ficha y el control de B-157. El uso del coste y el peso común corresponde a la distinción de [B-150](../masafila/informe.md) y al [alcance de B-152](../estructura_filas/alcance.md). La fase, la mediana y la concordancia reconstruida en (1) proceden de B-157. El muestreo de §5.2 se compara con el de parejas de [B-102, §2](../distancia/informe.md), aquí con observaciones de los residuos exactos. El contraste con B-79, B-80 y la ronda 3 se indica en el texto. Las lecturas del catálogo, el diario, los intentos y antecedentes colindantes fueron selectivas. Los únicos resultados de distribución de primos usados son Mertens para primos y la cota superior de Chebyshev. Los argumentos no requieren que se admita una estimación en revisión.

Huellas SHA-256 de las entradas y del control entregado.

~~~text
700b887eebbe497b6aa5711ff44c96d4c62774f61aa9f11472fb714992796107  research/packets/marca_tercera/informe.md
dde96d494b4e78dbf9cbef7e32d032c216faffb64bd5803436c838e291e0a404  research/packets/marca_tercera/verificar.py
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
cc4d876560bb3e234d03a1f239bcbf096d8a9da3354f2cdefa0b90e1529309ad  research/packets/masafila/informe.md
1e71ebb4d32dbf792c3c6084d75ff6190155eaffcb32727ca20512bb06506651  concentracion/ronda3/alta.md
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
1d28c6b5af1c9ac82a05489fa8cfc10a6efae437a1dcec6ef1fe364ce8149529  research/packets/unica/informe.md
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
4aeccb460991dceec8807a7b486055aa91575706ec61b39b33182745523a6dc2  research/packets/marcas_exactas/verificar.py
~~~

**Controles.** Python 3.12.14 desde la raíz de la copia. Reproduje «python3 -O -B research/packets/marca_tercera/verificar.py», que dio CONTROL_OK con 107800 cajas y 90784 recíprocos, código 0. Con «--self-test» dio «VIOLATION: sustitución por indicador 41 43 x 1763 marca 1 aciertos 3», código 10.

El [control propio](verificar.py) usa aritmética entera o racional. Comprueba los determinantes y multiplicidades de pasos, las dos proyecciones, el signo de las evaluaciones, el núcleo por coeficientes, el recorte, los momentos de la muestra, la elección posterior en menús finitos, las listas y el paso de una franja a otra. El caso negativo conserva el pico de ocho ternas en uno cuando el recorte verdadero da cero. En otro caso el último peso se fracciona y la diagonal conservada vale $19/2$. Se contrastan identidades, sin exigir los márgenes de exponentes en los tamaños pequeños.

~~~text
python3 -O -B research/packets/marcas_exactas/verificar.py
CONTROL_OK cocientes=2377 núcleos=4854 proyecciones=17712 raíces=16728 medianas_fraccionarias=16 momentos=144 menús=7968 listas_no_vacías=110 evitaciones=237816 transiciones=1292 múltiples=1228
python3 -O -B research/packets/marcas_exactas/verificar.py --self-test
VIOLATION: diagonal sin recorte 8 recortada 0
~~~

Códigos 0 y 10 respectivamente, también sin «-O». Pasaron «git diff --check» y «python3 tools/check_public.py», con «1574 archivos, 307 módulos, 150 lemas y objetivos, 19 investigaciones y 4 reservas. Control local OK.» Los ensayos finitos no certifican las afirmaciones asintóticas. No se ha ejecutado Lean ni la verificación global. Se entregan únicamente este informe y el verificador.
