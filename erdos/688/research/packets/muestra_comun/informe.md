# B-276 · Una muestra común que pone precio a todas las opciones

Codex, producción `muestra_comun`, lote 138, 27 de diciembre de 2026 UTC. Base `9c11807b1273c1b1710b0a31f945da5c274780ff`, copia `64bb5d91d2cdbbbd8e30ed78ab8432e6fc8d9c19`, versiones 94/13/179. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado.** En la prueba de [B-271, (13b)](../vecinos_altos/informe.md) se puede pasar de pedir **una** opción con densidad muy alta a pedir que funcionen **todas** las opciones que evitan simultáneamente las dos bandas inferiores. Se mantienen los mismos primos altos y se calcula la multiplicidad con la lista entera de la segunda banda. Una misma asignación de las clases altas genera todas las palabras. Las visitas en cada palabra se pueden repartir con presupuesto uno por sitio y masa por primo próxima a su peso recíproco normalizado. Se pueden prohibir condiciones polinómicas en **los tres pares** de cada terna, incluso después de ver la palabra, en la prueba de reparto para las filas elegidas.

Este resultado usa borrados adicionales comunes, especificados en §1, y permite prescindir de la hipótesis de pérdida pequeña dentro de las bandas. En §6 doy la versión para las filas originales, con los borrados de B-271 tal cual. Los dos ejemplos de §7 distinguen los momentos, la repetición y la exigencia de masas. En el segundo se pasa (13b) con muchos conjuntos de sitios disjuntos y una opción común por primo, mientras que **toda** elección de pérdida pequeña falla. Las listas del ejemplo se imponen como sublistas y la banda baja pierde masa. El criterio (24a) de §6.2 solo cuenta los sitios de dos filas en el conjunto $M\ge\rho^{-8}$ y ya no consulta a los terceros primos. En esas mismas sublistas se prueba el déficit para el criterio nuevo en §7.3. La exclusión uniforme para los datos del problema **sigue abierta**.

**Ensayo y falsación.** En la ficha B-276 empecé por el momento cuadrático y los de orden mayor de los histogramas módulo $q$. Buscaba excluir la concentración de (13b) en una masa recíproca fija, o sustituir una hipótesis crucial para conseguirlo. Una fila privilegiada podía falsear la cota de momentos. Para la vía siguiente exigí que cada posición proviniese de una pareja de la misma palabra y pregunté si un solo residuo por primo podía satisfacer el aumento respecto de la densidad de la muestra en muchas palabras a la vez. La barrera logarítmica del §3 hace pagar a todos los primos su cuota en la misma minimización y permite probar la necesidad para opciones de peso cero.

## 1. Dos pruebas sobre la misma familia de palabras

En $I=[1,n]\cap\mathbb Z$ uso $\mathbb E$ para la media. Tomo **todos** los primos de
$$
 S=(n^{0{,}368},n^{0{,}369}],\qquad
 P=(n^{0{,}4992},n^{0{,}4998}],\qquad
 Q=(n^a,n^b],\qquad a=0{,}501,\quad b=0{,}502 .
$$
Para una familia $C$ escribo $s_C=\sum_{p\in C}1/p$, $D_C$ para el número de sus aciertos en un sitio, $U_C=1_{D_C>0}$ y $w_C=\mathbb E(D_C-1)_+$. Escribo $s=s_Q$, $N=|Q|$, $\kappa=2b-1=0{,}004$, $L=n^{0{,}064}$, $\alpha=n^{-(1-b)/2}=n^{-0{,}249}$. En todo el informe las masas de primos se miden con $1/q$. Para $1\le z\le q$ pongo
$$
 X_{qz}=\{z+jq: j\ge0,\ z+jq\le n\},\quad
 K_q=n/q,\qquad T_q f(z)=K_q^{-1}\sum_{x\in X_{qz}} f(x).
$$
Una opción $z$ siempre fija la clase completa antes de los borrados.

Dadas una clase por primo de $S,P$ y una sucesión $\rho\to0$, $\rho\ge(\log n)^{-1/100}$, defino
$$
 \mathcal A_q=\{z:T_qU_P(z)\le\rho\},\quad
 M(x)=\sum_{q\in Q}1_{\{x\bmod q\in\mathcal A_q\}},\quad
 \mathcal B_q=\{z\in\mathcal A_q:T_qU_S(z)\le\rho^{10}\}.
 \tag{1}
$$
Se usa el representante positivo. El único supuesto de la primera versión es
$$
 G=\{q\in Q:\mathcal B_q\ne\varnothing\},\qquad s_G=s-o(1).
 \tag{2}
$$
Por ejemplo basta $\sum_q q^{-1}\min_z T_q 1_{\{D_S+D_P>0\}}(z)=o(\rho^{10})$ por Markov. Se puede reducir cada $\mathcal B_q$ a cualquier sublista no vacía, o quitar primos de masa $o(1)$ de $G$, siempre manteniendo **todo** $M$.

Se prescriben $H\subset I$ con $|H|\le n^{0{,}880}/4$ y $E_{qz}\subset X_{qz}$ con $|E_{qz}|\le n^{-0{,}061}K_q/2$. El resultado permite agregar a cada $E_{qz}$ hasta $n^{-0{,}100}K_q$ sitios, con un mismo resultado $E^*_{qz}$ para todas las palabras. Así se respeta el tope de [B-271, (2)](../vecinos_altos/informe.md). Escribo $X^*_{qz}=X_{qz}\setminus E^*_{qz}$ y $\gamma=\alpha\sqrt{\rho s}$.

**Teorema.** Bajo (2) existen una elección $z_q\in\mathcal B_q$ por cada $q\in G$, los borrados suplementarios indicados y una sucesión de palabras $T_i\subset G$ que usan **siempre** esa elección. Pongo
$$
 H_i=H\cup\bigcup_{j<i}V_j,\qquad
 V_i=\{x\notin H_i:1/\rho\le M(x)\le L,\quad
                         \sum_{r\in T_i}1_{X^*_{r z_r}}(x)=2\}.
 \tag{3}
$$
Los $V_i$ son disjuntos, $|H_i|\le n^{0{,}880}$ y $\sum_i|V_i|\ge n^{0{,}880}/2$. Se tiene uniformemente
$$
 |T_i|\le\lceil4\alpha N\rceil,\quad s_{T_i}\le(1+o(1))\gamma,\qquad
 |V_i|=(1+o(1))\frac{\rho s}2 n^b,\qquad V_i\subset\{D_S>0\}.
 \tag{4}
$$
En particular hay $\gg n^{0{,}378}/\rho$ palabras. No se restringe $M$ a las filas elegidas ni a las opciones de $\mathcal B_q$.

1. Hay pesos $0<u_q\le1$ comunes a todas las palabras y precios $0\le\lambda_i(x)\le\rho^8$ para $x\in V_i$, nulos en $M(x)<\rho^{-8}$, tales que
$$
 \sum_{q\in G} u_q\lambda_i(x)1_{X^*_{qz_q}}(x)\le 1.
 \tag{5}
$$
Para cada $i$, salvo primos de masa $o(1)$, se tiene $q\in G\setminus T_i$ y **simultáneamente para todo** $z\in\mathcal B_q$
$$
 u_q \sum_{x\in V_i\cap X^*_{qz}}\lambda_i(x)
        \ge(1-o(1))\frac{|V_i|}{s q}.
 \tag{6}
$$
Por tanto el número de sitios es al menos $(1-o(1))n^b/(2\rho^7 q)$. Se alcanza en particular
$$
 \max\left(\frac{n^b}{\rho q},\frac{|V_i|}{256\rho^4 q}\right)
 \tag{7}
$$
para $n$ grande, con dos compañeros distintos de $T_i$ en cada sitio. En (6) se comprueban las incidencias sin exclusiones polinómicas. El conjunto excepcional puede depender de $i$ y las cotas de su masa son uniformes.

2. Para la elección común se conservan (5) y (6), esta última solo en $z_q$, al retirar de la suma todas las ternas prohibidas de la manera siguiente. Para cada palabra se pueden escoger **después** hasta $n^{1-b}$ polinomios enteros primitivos irreducibles distintos salvo signo, de grado positivo $\le d$ y altura $\le n^h$, con $d,h$ fijos de antemano. Se prohíbe la terna si en alguna de sus tres parejas $p,r$ ocurre $pr\mid f(x)$ para un polinomio de la lista. También se pueden retirar otros $o(|V_i|)$ sitios arbitrarios. Se permite ampliar en masa $o(1)$ la excepción de primos. En efecto, sea $m_i(q,x)$ el pago $u_q\lambda_i(x)1_{X^*_{qz_q}}(x)$ para $q\in G\setminus T_i$ cuando se admite la terna y cero en los demás casos. Probaré
$$
 \sum_{q\in Q}\left|\frac{1}{|V_i|}\sum_{x\in V_i}m_i(q,x)
                     -\frac1{s q}\right|=o(1).
 \tag{8}
$$
Por (5), (8) obliga a usar casi toda la capacidad de los sitios. Más generalmente, para cualquier $F\subset Q$ y $J\subset V_i$, si $d_F(x)$ cuenta las filas elegidas de $F\setminus T_i$ que en $x$ producen ternas admitidas, se obtiene
$$
 \sum_{x\in V_i\setminus J}\min(1,\rho^8 d_F(x))
       \ge |V_i|(s_F/s-o(1))-|J|.
 \tag{9}
$$
Basta sumar los pagos para $F$ fuera de $J$. Se puede aumentar $d_F$ a todas las filas ofrecidas por (1) para obtener una condición que no requiere elegir los terceros residuos. Esta desigualdad detecta que, aunque muchas filas pasen (7), sus sitios útiles podrían estar todos en el mismo subconjunto pequeño.

## 2. Qué queda tras los recortes

Reconstruyo las entradas necesarias de [B-268](../rectas_altas/informe.md) y [B-271](../vecinos_altos/informe.md). No uso como premisa sus conclusiones pendientes de revisión. Para una banda de exponentes fijos $0<u<v\le1$ se tiene $s_C=\log(v/u)+O(1/\log n)$. En efecto $\sum_{m<p^j\le 2m}\log p\le\log\binom{2m}m\le m\log 4$ por la valuación del binomial. Sumando en intervalos diádicos se obtiene $\sum_{p^j\le X}\log p\ll X$ y, separando en $\sqrt X$, $\pi(X)\ll X/\log X$. En $\log(\lfloor X\rfloor!)$ se sustituyen los suelos a coste $O(X)$ y las potencias $j\ge2$ cuentan $O(X)$ por convergencia de $\sum_{m\ge2}\log(m)/(m(m-1))$. Por comparación con la integral de $\log t$ se sigue $\sum_{p\le X}\log(p)/p=\log X+O(1)$ y por suma parcial la fórmula de masa. Restando la suma ponderada en $X$ y $X/C$ con $C$ fijo suficientemente grande se obtienen $\asymp X/\log X$ primos en $(X/C,X]$. En particular $N\asymp n^b/\log n$.

Sea $D=D_S$. El recuento por clases y por parejas de clases distintas da
$$
 \mathbb ED_C=s_C+O(|C|/n),\qquad
 \mathbb ED_C(D_C-1)=s_C^2+o(1)\qquad(C=S,P),
$$
pues el resto chino da $n/(pr)+O(1)$ por pareja y $|C|^2=o(n)$. También $T_qD(z)=s_S+O(|S|/K_q)=s_S+o(1)$ con error de potencia, uniformemente en todas las filas. El grado $Y$ de **cualquier** elección alta parcial tiene $\mathbb E Y^2\ll n^\kappa$ porque $qr>n$ para dos primos altos distintos. Lo mismo vale para combinaciones de filas con pesos no negativos de suma por primo $\le1$, por convexidad, sorteando una o ninguna clase por primo con esas probabilidades.

Para cualquier $f$ en $I$ la criba aditiva da
$$
 \sum_q\frac1q\sum_{z=1}^q |T_q f(z)-\mathbb E f|^2
       \le (n^\kappa+13)\mathbb E|f|^2 .
$$
Las fracciones $j/q$ con $1\le j<q$ se separan circularmente en al menos $n^{-2b}$. Para $F(t)=\sum_{x\in I}f(x)e^{2\pi ixt}$ se mayora $|F|^2$ en cada fracción por su media en el arco centrado de longitud $n^{-2b}$ más la integral allí de $2|FF'|$. Por disjunción, Cauchy y Parseval, la suma es $\le(n^{2b}+4\pi n)\sum |f(x)|^2$. Basta dividir por $n^2$ y aplicar Parseval en cada grupo de residuos. Aplicando la desigualdad a $U_P$, cuya media es $\ge s_P-s_P^2+o(1)>c>0$, se obtiene $v=\sum_q|\mathcal A_q|/q\ll n^\kappa$. Por dualidad de la cota para $F$, la media del cuadrado del módulo de una combinación de esas exponenciales se acota por $(n^\kappa+13)$ veces la suma de cuadrados de coeficientes. Basta tomar producto escalar con una función unitaria y aplicar Cauchy. Al expandir $M-v$ esa suma de cuadrados es $\le v$ por Parseval. Por ello
$$
 \mathbb EM^2\ll n^{2\kappa},\qquad
 |\{M>L\}|\ll n^{1+2\kappa-0{,}128}=O(n^{0{,}880}).
 \tag{10}
$$

Utilizo la cota truncada de [B-253, (1)](../copias_filas/informe.md), con su [alcance](../copias_filas/alcance.md) y [dictamen](../../reviews/lectura_copias/informe.md). En $m$ primos de $(U,2U]$, $U\ge2$, $n<U^3$, una clase por primo, para el grado $d_x$ y $k=\lceil n/U^2\rceil$ da
$$
 \sum_x d_x(d_x-1)\min((d_x-2)_+,2k)\le24m^2\sqrt{mk}.
$$
Divido $S$ en $O(\log n)$ franjas diádicas desde $n^{0{,}368}$, con la última recortada. En todas $n<U^3$, $k\ge n^{0{,}262}$ y la derecha es $O(n^{1/2}U^{3/2})\ll n^{1{,}0535}$. Para $D_*=D1_{D\le n^{0{,}0576}}$ se sigue
$$
 \mathbb E D_*^3\le n^{0{,}0535+o(1)},\qquad
 \mathbb E(D-D_*)^2\le n^{-0{,}0041+o(1)}.
 \tag{11}
$$
En la primera suma se aplica la cota del cubo de una suma por el número de franjas al cuadrado por la suma de cubos. Para grados de franja bajo el corte el cubo se controla con el sumando truncado más el grado, salvo una constante. En la segunda, si $D$ excede el corte, una franja tiene grado $\gg D/\log n$ y su sumando truncado es $\gg D^2n^{0{,}0576}/(\log n)^3$.

Sea $I_{qz}=1_{X_{qz}\setminus E_{qz}}$ y
$$
 W=\{x\notin H:1/\rho\le M(x)\le L,\ D(x)>0\}.
$$
Para $v_{qz}\ge0$ en $q\in G,z\in\mathcal B_q$, con $u_q=\sum_z v_{qz}\le1$, sea $Z=\sum v_{qz}I_{qz}$. Entonces
$$
 \mathbb E1_W DZ=s_S\sum_{q\in G}u_q/q+o(\sqrt\rho).
 \tag{12}
$$
En efecto, la cola de (11) por Cauchy cuesta $n^{(-0{,}0041+\kappa)/2+o(1)}$. En $H\cup\{M>L\}$ el coste con $D_*$ por Hölder de exponentes $3,2,6$ es
$n^{(2\cdot0{,}0535+3\kappa-0{,}120)/6+o(1)}$. En los borrados locales cuesta $O(n^{0{,}0576-0{,}061})$. Los tres errores ahorran una potencia. Para $M<1/\rho$ uso $Z\le M$, $\mathbb E U_SZ\le s\rho^{10}$ y Cauchy, que dan coste $O(\rho^{9/2})$. Donde $D=0$ no se pierde nada. Queda el recuento uniforme de $T_qD$. En particular, el supuesto (2) ha servido para controlar cualquier distribución sobre las opciones por separado.

## 3. Equilibrar antes de elegir una clase

Pongo $R=n^{0{,}05775}$, $h_R(y)=\min(y,R)$ para $y\ge0$, y $\Phi_R(y)=2\int_0^y h_R(t)\,dt$. Minimizo
$$
 \mathbb E 1_W\Phi_R(Z)-2\rho\sum_{q\in G}\frac{\log u_q}q
 \tag{13}
$$
en las variables de (12), con $u_q>0$. Existe mínimo, pues el dominio con los ceros añadidos es compacto, hay un punto de valor finito y el coste diverge al aproximarse a una cara $u_q=0$ para este $n$ fijo. Escribo
$$
 P_{qz}=K_q^{-1}\sum_x I_{qz}(x)1_W(x)h_R(Z(x)),\qquad
 B=\mathbb E 1_W Z h_R(Z).
$$
La derivada en $v_{qz}$ es $2(P_{qz}-\rho/u_q)/q$. Si $u_q<1$, aumentar esa coordenada es posible, luego $u_qP_{qz}\ge\rho$ para **todo** $z$. Hay igualdad en cada coordenada positiva por la variación inversa. Si $u_q=1$ solo necesito $u_qP_{qz}\le\rho$ en las coordenadas positivas, por la misma variación inversa. Denotando por $F$ los primos saturados,
$$
 \rho(s_G-s_F)\le B=\sum_{q,z}v_{qz}P_{qz}/q\le\rho s_G.
 \tag{14}
$$

En (12) se puede cambiar $D$ por $D-U_S$ pagando $\le s\rho^{10}$ por (1). Como $(D-U_S)^2\le D(D-1)$, el trozo con $Z\le R$ es $\le(s_S+o(1))\sqrt B$ por Cauchy. Para $Z>R$, después de retirar la cola de $D$ por (11), cuesta a lo sumo $n^{0{,}0576}B/R$. De aquí
$$
 s_F\le\sum_{q\in G}u_q/q\le (1+o(1))\sqrt{\rho s},\qquad
 B=(1+o(1))\rho s.
 \tag{15}
$$
El corte en $R$ deja margen en dos direcciones. Debe exceder el de $D_*$ y en (17) se necesitará $R n^{-0{,}060+\kappa/2}=o(1)$.

### 3.1. Redondeo simultáneo

Fijo $a_0(x)=1_W(x)\min(1,R/Z(x))$, usando uno dentro del mínimo si $Z=0$. Elijo independientemente una sola clase $z_q$ por primo con probabilidades $v_{qz}/u_q$ y pongo $Z_0=\sum u_q I_{qz_q}$. Se puede conseguir a la vez
$$
 a_0 Z_0\le 2R,\qquad
 \max_{q,z}\left|K_q^{-1}\sum_x I_{qz}a_0 Z_0-P_{qz}\right|
       \le \rho^2 .
 \tag{16}
$$
El máximo recorre $G$ y todas sus opciones. En un sitio $Z_0$ es una suma de variables independientes entre cero y uno y de media total $Z$. Con probabilidad de fallo $\le \exp(-cR)$ no llega a más de $2\max(R,Z)$. Para una fila fija, cada primo $r\ne q$ aporta a la suma sin normalizar una variable entre cero y uno, porque su fila encuentra la del primero a lo sumo una vez. El error propio es $\le \rho^{10}K_q$ por (1) y $W\subset\{D>0\}$. Las otras variables tienen media total $\le N$ y la probabilidad de un error $>\rho^2 K_q/2$ es $\le 2\exp(-c\rho^4 K_q^2/N)$ para $n$ grande, pues $K_q\le N$. En ambos cálculos se usa que para una suma de independientes en $[0,1]$ de media $m$, el logaritmo del momento exponencial centrado es $\le m t^2$ si $|t|\le1$. Se sigue por convexidad de la exponencial, $\log(1+y)\le y$ y $e^t\le1+t+t^2$ en ese rango. Se aplica Markov con $t$ de signo apropiado y módulo una constante pequeña o $\rho^2 K_q/(4N)$, respectivamente. Dado que $2(1-b)-b=0{,}494$, la unión sobre todas las pruebas cuesta $o(1)$. Fijo para siempre el resultado del redondeo en el soporte de sus probabilidades.

### 3.2. Después del redondeo

Se puede añadir cualquier borrado global de tamaño $O(n^{0{,}880})$ al de $a_0$, obteniendo $a'$. Se pueden quitar también de cada $I_{qz}$ hasta $n^{-0{,}100}K_q$ sitios, obteniendo $I'_{qz}$. Pongo $Z'=\sum_q u_q I'_{qz_q}$, $P'_{qz}=K_q^{-1}\sum_x I'_{qz}a' Z'$. La disminución respecto a la nueva suma de (16) satisface
$$
 \sum_{q\in G}\frac1q\max_{z\in\mathcal B_q}
 \left(K_q^{-1}\sum_x I_{qz}a_0 Z_0-P'_{qz}\right)
 \ll R n^{-0{,}060+\kappa/2}+R n^{-0{,}100}
                +n^{(0{,}064-0{,}100+\kappa)/2}.
 \tag{17}
$$
Para verlo escojo en cada primo el máximo y llamo $Y$ al grado de las filas de prueba sin borrar. El borrado global cuesta $\le 2R\,\mathbb E Y1_{\text{borrado}}$, que se acota por Cauchy usando $\mathbb E Y^2\ll n^\kappa$. Las nuevas bajas en las propias filas cuestan $\le 2Rs n^{-0{,}100}$. En las otras se cobra $\mathbb E Y1_W(Z_0-Z')$. La diferencia es no negativa, de media $\le s n^{-0{,}100}$ y en $W$ no supera $M\le L$. Esto da el último término por Cauchy. El primer exponente neto es $-0{,}00025$.

Por (14)–(17), en cualquier estado de los borrados
$$
 \begin{split}
 B'&=\mathbb E a'(Z')^2=\sum_{q\in G}u_q P'_{qz_q}/q
                         =(1+o(1))\rho s,\\
 u_q P'_{qz}&\ge \rho-2\rho^2\quad\text{para todo }z\in\mathcal B_q
                   \quad\text{salvo primos de masa }o(1).
 \end{split}
 \tag{18}
$$
En efecto, la disminución de (17) es $\le\rho^2$ por primo salvo masa $o(1)$ por Markov. Se excluye también $F$ en la segunda línea. En la primera se usa que $z_q$ tenía coordenada positiva, con igualdad antes de redondear fuera de $F$ y cota superior en todos los primos. La uniformidad sobre borrados arbitrarios evita volver a elegir los residuos para cada palabra.

## 4. Una palabra y todas las opciones a la vez

En un estado de (18), incluyo independientemente cada $r\in G$ en $T$ con probabilidad $\alpha u_r$. En cada sitio uso una moneda independiente, de probabilidad $a'(x)$, también independiente de $T$. Sea $V$ el conjunto de sitios aceptados por su moneda donde $Y_T=\sum_{r\in T}I'_{r z_r}$ vale exactamente dos. Por (15), $\mathbb E_T s_T\le(1+o(1))\gamma$, $\operatorname{Var}_T s_T\le n^{-a}\mathbb E_T s_T=o(\gamma^2)$ y $\mathbb E_T |T|\le\alpha N$. Así se consigue el límite de masa de (4) con probabilidad $1-o(1)$ por Chebyshev y el de longitud con probabilidad al menos $3/4$ por Markov.

**Número de sitios.** Para $C_T=\sum_x a'(x)\binom{Y_T(x)}2$,
$$
 \mathbb E_T C_T=\frac{\alpha^2}2
 \left(nB'-\sum_{r\in G}u_r^2\sum_x a'(x)I'_{r z_r}(x)\right)
             =(1+o(1))\frac{\alpha^2 nB'}2.
 \tag{19}
$$
La diagonal cuesta $\le n\rho^{10}s$ por (1). Una pareja de primos se cuenta en un solo sitio a lo sumo. Las parejas de etiquetas disjuntas son independientes en $C_T$ porque aquí aún se usan los valores $a'$ y las parejas distintas que comparten una etiqueta tienen probabilidad conjunta $\le\alpha^3$. Así $\operatorname{Var}_T C_T\le\mathbb E_T C_T+O(\alpha^3 N^3)=o((\mathbb E_T C_T)^2)$, pues $3(0{,}502-0{,}249)=0{,}759<2b$. El coste esperado de las parejas acompañadas de una tercera fila es $\le\alpha L\mathbb E_T C_T$ por independencia, dado que $M\le L$ en el soporte de $a'$. Finalmente, condicionando en $T$, la varianza debida a las monedas de los sitios es a lo sumo la media condicional de $|V|$. Por Chebyshev y Markov, con probabilidad $1-o(1)$
$$
 |V|=(1+o(1))\alpha^2 nB'/2=(1+o(1))\rho s n^b/2.
 \tag{20}
$$

**Un precio independiente de la opción consultada.** En $V$ pongo
$$
 \lambda(x)=
 \begin{cases}
  1/Z'(x)& Z'(x)\ge\rho^{-8},\\
  0&\text{en otro caso}.
 \end{cases}
 \tag{21}
$$
Extiendo esta fórmula a $I$ para calcular esperanzas. En $V$ vale $Z'\le M$ en la notación de (17), de modo que (21) se anula si $M<\rho^{-8}$. La cota (5) es inmediata en este estado del borrado.

Fijados $q,z$ de la segunda línea de (18), condiciono a $q\notin T$. En una posición de la fila sean $Z_-=Z'-u_qI'_{qz_q}$ y $m$ la cantidad de primos ajenos incidentes antes del sorteo. Si $a'(x)>0$, entonces $m\le L$. Sumando la probabilidad de cada pareja y pidiendo ausencia de las demás, la probabilidad de pertenecer a $V$ es al menos
$$
 a'(x)\alpha^2(1-\alpha)^L\,(Z_-^2-Z_-)/2
$$
por $\sum u_r^2 I'_{r z_r}\le Z_-$ en las etiquetas ajenas. En $Z'\ge\rho^{-8}$ se cumple $\lambda(Z_-^2-Z_-)\ge Z'-3$, ya que $Z'-Z_-\in[0,1]$. Omitir los sitios con $Z'<\rho^{-8}$ cuesta a lo sumo $\rho^{-8}\rho^{10}K_q$ en $\sum I'_{qz}a'Z'$. Se deduce
$$
 \mathbb E_T\left[u_q\sum_{x\in V}I'_{qz}(x)\lambda(x)\ \middle|\ q\notin T\right]
    \ \ge\ \frac{\alpha^2 K_q}2\,(\rho-O(\rho^2)).
 \tag{22}
$$
Aquí y en adelante la esperanza incluye las monedas de sitio cuando se usan.

Los sumandos son independientes para la fila consultada. Una vez efectuado el redondeo, cada $r\ne q$ puede intervenir en un solo sitio de esa fila, incluso si su opción consultada $z$ difiere de $z_q$. El primo $q$ está ausente. Cada sumando se acota por $\rho^8$. Aplico la misma estimación exponencial de §3.1 a la suma dividida por $\rho^8$, pidiendo una pérdida relativa de a lo sumo $\rho$. El coste es $\le\exp(-c\rho^{-5} n^b/q)$ porque $\alpha^2 K_q=n^b/q$. Descarto $q>n^b/(\log n)^3$, de masa $o(1)$ por la fórmula de §2. Sumando la probabilidad de fallo **y** ausencia de $q$ sobre todas las demás opciones resulta $o(1)$. Se pueden descartar los propios primos de $T$ por (4). De (20) y (22) se deduce (6) con las filas recortadas en este estado. No se ha condicionado a la vez a que estén ausentes todos los primos consultados.

La suma de la parte positiva de los déficits de la marginal de (8), antes de las prohibiciones, tiende a cero por (6) en la opción elegida y la cota de masa excepcional. El total de los pagos normalizados es $\le1$ por (5), por lo que su exceso total sobre la marginal prescrita está acotado por el déficit total. Así se obtiene (8) sin exclusiones. Será suficiente retirar pagos de suma $o(|V|)$ para admitir las exclusiones.

## 5. Prohibiciones elegidas después de la palabra

En este apartado solo uso los $z_q$ **ya elegidos** en $G$. Para un polinomio admisible $f$ defino $G_f=\{q\in G:q\mid f(z_q)\}$. Trato el universo de todos esos $f$ salvo signo, de tamaño $n^{O_{d,h}(1)}$. Para $f\ne g$, $|G_f\cap G_g|\le C_0$, con $C_0\ge1$ fijo. En efecto el determinante entero de $(U,V)\mapsto Uf+Vg$, con $\deg U<\deg g,\ \deg V<\deg f$ y salida de grado $<\deg f+\deg g$, es no nulo por coprimalidad sobre $\mathbb Q$ y su módulo no supera $(2d)!\,n^{2dh}$. Si hay raíz común en $z_q$ módulo $q$, la evaluación en ese punto anula la imagen y es una forma no nula en la salida. Entonces $q$ divide el determinante, incluso con descenso de grado. Esta es la cuenta de [B-262, §2](../momento_filas/informe.md). Además si $f(x)\ne0$, solo $O_{d,h}(1)$ primos de $G_f$ pueden acertar en $x$, al dividir todos un entero no nulo de módulo $\le(d+1)n^{h+d}$.

**Incidencias grandes.** Divido $G$ en bloques diádicos $J$ y pongo $N_J=|J|$. Marco $(q,f)$ como grande si $q\in J\cap G_f$ y $|J\cap G_f|>2\sqrt{C_0 N_J}$. Si en $J$ hay $k$ polinomios grandes y $m_q$ marcas grandes de $q$, entonces
$$
 \sum_{q\in J}m_q\le N_J+\sqrt{N_J\sum_{q\in J}m_q(m_q-1)}
             \le N_J+k\sqrt{C_0 N_J}.
$$
El umbral implica $\sum_{q\in J}m_q\le2N_J$, y $k\ll\sqrt{N_J}$. En todo $G$ resulta
$$
 \sum_{q\in G}m_q/q\le4s,\qquad
 \sum_J\sqrt{N_J}\ll n^{b/2}/\sqrt{\log n}.
 \tag{23}
$$
La segunda usa $\pi(X)\ll X/\log X$ y una suma geométrica. Pongo $D_0=C n^{b/2}/\sqrt{\log n}$ con $C$ suficiente. Hay a lo sumo $D_0$ polinomios con alguna marca grande y para **cada** $f$ el conjunto $R_f$ de sus incidencias pequeñas tiene tamaño a lo sumo $D_0$.

Primero cobro todas las parejas que comparten un $f$ con marca grande en alguno de sus dos extremos. Las raíces enteras de estos polinomios afectan a lo sumo $dD_0=o(|V|)$ sitios en (20). Fuera de las raíces, la suma sobre $x\in W$ de parejas ordenadas de esta clase incidentes en $x$ es
$$
 \ll\sum_q m_q\rho^{10} K_q\ll n\rho^{10}
$$
por (23), la cuenta de divisores y el número de sitios de cada fila en $W$. Si ambos extremos son de $T$, la esperanza del número de esos encuentros es $O(\alpha^2 n\rho^{10})$. Si son el tercero $q$ y un extremo $r\in T$, en su sitio $x$ la probabilidad de seleccionar $r$ y algún otro compañero es $\le\alpha^2 u_r Z'(x)$ usando las filas recortadas. El pago perdido es a lo sumo $u_q\lambda(x)$ y $\lambda(x)Z'(x)\le1$. Luego la esperanza del coste total es de nuevo $O(\alpha^2 n\rho^{10})$. Por (20) y Markov, ambos costes son $o(|V|)$ con probabilidad $1-o(1)$. Esta estimación se hizo sobre el universo completo de marcas grandes.

**Dos incidencias pequeñas.** Con probabilidad $1-o(1)$ se tienen simultáneamente
$$
 |R_f\cap T|\le 3\alpha D_0,\qquad
 \sum_{\substack{x:I'_{r z_r}(x)=1}}
 \left(\sum_{q\in R_f\setminus\{r\}}
                u_q\lambda(x) I'_{q z_q}(x)\right)
 1_{\{\text{alguna fila recortada de }T\setminus\{r\}\text{ acierta en }x\}}
   \le 3\alpha D_0
 \tag{24}
$$
para todos los $f$ y $r\in G$. La primera media es $\le\alpha D_0$. En la segunda, cada paréntesis es $\le1$ y la probabilidad de la indicadora es $\le\alpha Z'(x)$. Como $\lambda Z'\le1$ y cada $q$ distinto visita la fila de $r$ a lo sumo una vez, la media es también $\le\alpha D_0$. Hay independencia entre sitios de esa fila. La estimación exponencial de §3.1 permite la unión sobre todos los $r,f$ porque $\alpha D_0\gg n^{0{,}002}/\sqrt{\log n}$.

Si la pareja prohibida está en $T$, la primera cota de (24) limita el número de sitios por $f$ a $(3\alpha D_0)^2$. Si contiene al tercero $q$, para cada $r\in T\cap R_f$ se usa la segunda cota, con el mismo coste total por $f$. Incluso tras ver el resultado del sorteo se pierden por toda la lista pagos de suma a lo sumo
$$
 2 n^{1-b}(3\alpha D_0)^2\ll n^b/\log n=o(|V|).
$$
La última comparación usa el límite inferior sobre $\rho$. Así queda (8) para las tres prohibiciones. Cualquier recorte de $o(|V|)$ sitios pierde a lo sumo eso mismo por (5). De (8) se vuelve a (6) en la opción elegida por Markov, con masa excepcional y error relativo tendentes a cero. La argumentación permite que la lista y los recortes sean distintos para cada palabra.

## 6. Repetición con los mismos residuos y el mismo borrado local

Al empezar con una palabra, pongo a cero $a_0$ en todos los $V_j$ anteriores para formar $a'$. Uso como $I'$ las filas con los borrados locales ya acumulados. Los §§3.2–5 sirven condicionalmente a toda la historia permitida. Pido que se cumplan (4)–(8) en la versión de los §§4–5. Los sucesos de probabilidad $1-o(1)$ admiten errores uniformes tendentes a cero en esas fórmulas, por las cotas de los segundos momentos y de Markov. Junto con las dos cotas de tamaño de $T$ se obtiene probabilidad de éxito al menos $1/2$ para $n$ grande. Escojo según la ley condicionada al éxito.

Ahora, en todo sitio fuera de $H_i$ donde hay **al menos dos** filas recortadas de $T_i$ y que quedó fuera del $V_i$ aceptado, borro las incidencias de esas filas en el sitio. Hacerlo también con los sitios de tres o más filas evita que una eliminación posterior cree nuevos sitios dobles para esta palabra. En cada fila de la palabra gasto a lo sumo $|T_i|-1$ borrados, por la unicidad del encuentro por pareja. En las demás no gasto nada. No toco ningún $V_j$ anterior. En consecuencia la definición final de $V_i$ por (3) se cumple exactamente y todos los pagos y consultas en sus sitios quedan inalterados. Las monedas de §4 son solo un método de existencia de un suplemento común de los borrados.

Paro al lograr $\sum_i|V_i|\ge n^{0{,}880}/2$. Mientras no haya parado, $|H_i|\le3n^{0{,}880}/4$. Por (20) hacen falta a lo sumo $J_*=\lceil 4n^{0{,}880-b}/(\rho s)\rceil$ palabras. Para justificar el presupuesto local, congelo la construcción también si algún primo ha aparecido $\lceil n^{0{,}140}\rceil$ veces. Antes de esa alarma, incluso contándola, el gasto adicional por fila es
$$
 O(n^{0{,}140+0{,}253}/\log n)=o(n^{-0{,}100}K_q).
$$
La probabilidad condicional de aparición de un primo antes de parar es $\le 2\alpha$, pues condicioné al éxito. Tomo cero en las etapas congeladas. La probabilidad de al menos $l=\lceil n^{0{,}140}\rceil$ apariciones es $\le(2\alpha J_*)^l/l!$, sumando sobre las etapas posibles y condicionando sucesivamente. Como $\alpha J_*\ll n^{0{,}129}/\rho$ y $l!\ge(l/e)^l$, ni la unión sobre todos los primos alcanza probabilidad uno. Existe pues una realización sin alarma. Se fija una sola familia $E^*$ al terminar. Esto prueba el teorema.

### 6.1. Las filas originales sin suplemento de borrados

Hay otra versión que usa (3) **sin** el nuevo gasto local ni la restricción $V_i\subset\{D_S>0\}$. Supóngase dada una asignación completa con
$w=w_{S\cup P\cup Q}=o(\rho^{10})$. Se permiten los $E_{qz}$ prescritos hasta $n^{-0{,}061}K_q$. Se conservan (4) salvo la inclusión en $U_S$, (5)–(9) para la opción original y la misma cantidad de sitios disjuntos, ahora con $u_q$ posiblemente distintos por palabra.

En efecto, sea $G$ el subconjunto de las filas altas originales cuyas clases pertenecen a $\mathcal B_q$ y tienen a lo sumo $\rho^{10}K_q$ sitios de encuentro con otras filas altas originales. La masa omitida es $o(1)$, pues $\mathbb E D_Q U_S,\mathbb E D_Q U_P\le w$ y la suma de esos números de sitios por primo es $\le2wn$. Uso listas unitarias. Sustituyo $W$ por los sitios fuera de $H_i$ que pasan los cortes de $M$ y reciben al menos dos filas de $G$ tras los borrados prescritos. Ahora (12) sigue por la misma prueba, pues el coste nuevo en los sitios de a lo sumo una fila se acota por $(\mathbb E D^2\,\mathbb E U_S D_Q)^{1/2}$ y cada fila sigue teniendo a lo sumo $\rho^{10}K_q$ sitios en $W$. Tomo $\Phi_R(Z)=Z^2$ en todo el rango. Así (14) vale con $B=\mathbb E1_W Z^2$ y (15) por Cauchy en (12) tras retirar $U_S$ como en §3. No se requiere redondeo, uso $a'=1_W$ y las mismas indicadoras durante el sorteo. Se aplican §§4–5 directamente. Todo sitio doble elegible pertenece a $W$, con lo cual $V$ ya cumple (3). Se repite recalculando los pesos con $H_i$, sin cambiar la elección de las filas. Esto reconstruye la necesidad de (7) para las filas originales con una elección lenta de $\rho$ y añade la ley de reparto. No presupone la validez de la reducción por programas lineales de B-271.

### 6.2. Un criterio de margen fijo

Por ejemplo, bastaría la siguiente cota superior. Para cualquier sucesión de elecciones de $S,P$ con $w_{S\cup P}\to0$ y cualquier $\rho$ del §1 que cumpla (2), poder prescribir $H,E$ como en §1 de forma que, en alguna subsucesión, para **cada** familia de (3)–(4) con los suplementos permitidos, alguna palabra tenga una masa recíproca separada de cero de primos de $G\setminus T_i$ con **alguna** opción $z\in\mathcal B_q$ que no alcance (7). Bastaría usar el mínimo de aciertos entre las opciones, y se puede buscar la obstrucción incluso sin los precios del §5. Otra posibilidad es contradecir (9) con una brecha proporcional fija. Para esta alternativa la versión de §6.1 permite mantener los borrados prescritos sin suplemento. La cota buscada se aplica a palabras con dos incidencias exactas y con el límite de masa de (4).

**Criterio que solo consulta $P$ y dos filas por sitio.** Póngase $D_{T,E}(x)=\sum_{r\in T}1_{X_{r y_r}\setminus E_{r y_r}}(x)$ para una opción $y_r$ de $\mathcal A_r$ por cada $r\in T$. Bastaría que, para toda sucesión de elecciones de $P$ con $w_P\to0$ y $\rho$ del §1 con $w_P=o(\rho^{10})$, se pudieran elegir $H,E$ como en §1 de modo que, en alguna subsucesión, para algún $\epsilon\in(0,1/2)$ fijo,
$$
 \boxed{
 \max_{\substack{T\subset Q,\ |T|\le\lceil4\alpha N\rceil,\ s_T\le(1+\epsilon)\gamma\\
                        y_r\in\mathcal A_r\ (r\in T)}}
 \#\{x\notin H:\rho^{-8}\le M(x)\le L,\ D_{T,E}(x)\ge2\}
 \le (1/2-\epsilon)n\gamma^2 .}
 \tag{24a}
$$
La versión que solo admite las filas de $\mathcal B_r$ en el máximo también bastaría, consultando $S$ y suponiendo (2) y $w_{S\cup P}=o(\rho^{10})$. La constante $1/2$ es la del número esperado de parejas no ordenadas en todos los sitios para una palabra de masa $\gamma$ con residuos independientes, salvo el coste de la diagonal $\le n^{-a}\gamma=o(\gamma^2)$ antes de multiplicar por $n$.

La razón es que en (8) se paga en total $(1-o(1))|V_i|$ y por (5) cada sitio admite a lo sumo uno. El precio se anula en $M<\rho^{-8}$. En consecuencia $(1-o(1))|V_i|$ sitios distintos satisfacen los dos cortes de (24a), y tienen al menos dos filas ya antes del suplemento $E^*\setminus E$. Por (4) esto da $(1/2-o(1))n\gamma^2$ sitios con la masa requerida. El paso a (24a) elimina la elección de las filas que no pertenecen a la palabra y el cálculo de las visitas por tercer primo. La sola cota (7) no da este razonamiento sobre casi todos los sitios.

En efecto, si $w_{S\cup P\cup Q}\to0$, se toma $\rho=\max(w_{S\cup P\cup Q}^{1/11},(\log n)^{-1/100})$. Las filas originales dan (2) por Markov. El teorema contradice la cota superior propuesta. Excluir toda sucesión de este tipo implica, por extracción, que existe $\eta>0$ con $w_{S\cup P\cup Q}\ge\eta$ para toda elección y todo $n$ grande. En el corte $\tau=\exp(-1-\eta/2)<1/e$ están incluidas las tres bandas, pues $1/e<0{,}368$ ya por $\sum_{j=0}^6 1/j!>125/46$. Una clase por cada $n^\tau<p\le n$ da $\log(1/\tau)+o(1)$ incidencias por sitio, por §2 con error de suelos $O(\pi(n)/n)$. El exceso total domina al de las tres bandas, luego quedan al menos $(\eta/2-o(1))n$ huecos. Por monotonía del conjunto de primos se tendría $\limsup\varepsilon_n\le\tau$. Esta última conclusión es condicional.

## 7. Dos falsaciones con progresiones aritméticas

Aquí se mantienen $Q$, el módulo de cada progresión, el límite de longitud de las palabras y una sola elección por primo. Se cambian explícitamente la banda inferior y las listas. Tomo $\rho=(\log n)^{-1/100}$, sustituyo $P$ por $P_0=(n^{0{,}4998}/C,n^{0{,}4998}]$ con la constante grande de §2, y prescindo de $S$. Entonces $s_{P_0}\asymp 1/\log n$ y $w_{P_0}=o(\rho^{10})$. Se usan **sublistas** de las opciones deficientes para $P_0$ y se calcula $M$ con esas sublistas. En efecto, se pueden hacer deficientes todas las clases altas. Eligiendo las clases de $P_0$ independientes uniformes, en una fila $X_{qz}$ cada primo de $P_0$ acierta a lo sumo en un sitio, por $pq>n$. El número de primos que aciertan es una suma de indicadoras independientes con media $\ll K_q/\log n$. Por la cota exponencial de §3.1 la probabilidad de superar $\rho K_q$ es $\le\exp(-c\rho K_q)$, sumable en todas las filas. Fijaré solo resultados con esa propiedad. Si se tomaran las listas enteras de este ejemplo, $M=N>L$ en todo el intervalo y se perdería la prueba. No se está suponiendo que las listas genuinas de (1) tengan la ley de estas sublistas.

### 7.1. Incluso el segundo momento de los máximos puede divergir con pérdida pequeña

Sea $v=\rho s n^b/2$ y $m=\lfloor\alpha N/2\rfloor$. Construyo una palabra $T$ con $|V_T|\sim v$ y $s_T\ll\alpha/\log n$, y una elección común de pérdida $o(\rho^{10})$ tal que, para cada entero fijo $j\ge2$,
$$
 \sum_{q\in Q\setminus T}\frac1q
 \left(\frac{q|V_T\cap X^*_{qz_q}|}{|V_T|}\right)^j\longrightarrow\infty .
 \tag{25}
$$
También se sigue la divergencia para el máximo dentro de las sublistas, o restando uno al cociente y tomando el valor absoluto antes de elevar. Basta una contribución de masa recíproca pequeña.

Tomo $g=\lceil\sqrt{2v}\rceil$ primos en un mismo intervalo de longitud $\lfloor n^{1-b}/10\rfloor$ dentro de $(n^b/C,n^b]$. Existen por partición y promedio, pues se consiguen $\gg n^{1-b}/\log n$ en una pieza. Si $B$ es el menor producto de dos de los $g$ primos menos dos, sus productos $rs$ dan sitios $rs-B\in[2,n]$ distintos, ya que el rango de los productos es $\le 2n^b n^{1-b}/10$. Elijo en esos primos la clase $-B$. Cada pareja encuentra su sitio y no hay más encuentros de esa pareja. En ningún sitio aciertan tres, porque $0<x+B\ll n^{2b}< (n^b/C)^3$ para $n$ grande.

En otro primo $q_*\in(n^b/C,n^b]$ elijo la clase uno. En su fila tomo $m$ sitios distintos, fuera de $1$ y de todas las filas de los $g$ primos. Se puede hacer porque cada una le quita a lo sumo un sitio y $g+m=o(K_{q_*})$. Asigno a cada uno una pareja propia de primos nuevos de la misma banda final, con su clase en el sitio. Ninguno puede acertar en otro de los $m$ sitios. Uso en $T$ los $g+2m$ primos de las dos construcciones, cantidad $\le\lceil4\alpha N\rceil$ para $n$ grande. En el resto de $Q$ uso la clase uno. La pérdida se acota por $s_{P_0}+s_T+O(N/n)$, pues los centrados solo se encuentran en uno.

Se permiten borrados comunes en las filas de $T$. En los sitios $rs-B$ conservo solo la pareja de la primera construcción, y en los $m$ sitios de la segunda, solo su pareja. Quito todos los encuentros restantes de $T$, retirando todas sus incidencias. Cada fila paga a lo sumo $|T|-1=o(n^{-0{,}100}K_q)$. Para tener $1/\rho\le M\le L$ en los sitios conservados, agrego en cada primo de $Q$ una sublista uniforme de $\lceil n^{0{,}002}\rceil$ residuos aleatorios además del elegido, con independencia entre primos. Antes de agregar la clase elegida, el número de ofertas que contienen cada sitio es una suma de indicadoras de media $\lceil n^{0{,}002}\rceil s$, de modo que está entre la mitad y el doble de esa media en todo $I$ con probabilidad $1-o(1)$ por §3.1. En los $m$ sitios el grado original es tres. En los productos $rs-B$ puede haber impactos de los $2m$ primos de $T$ antes de borrar. Para controlarlos tomo los $m$ sitios de la fila de $q_*$ uniformemente sin reposición entre los permitidos, asignándolos en orden a las parejas. En cualquier posición fija, para cada pareja hay a lo sumo dos sitios de la fila de $q_*$ que permitirían algún impacto de sus primos. Aun condicionando a las elecciones anteriores la probabilidad es $\ll1/K_{q_*}$. Por unión, el riesgo de que en algún sitio haya diez parejas que aporten algún impacto es $\ll n(m/K_{q_*})^{10}=o(1)$. Fuera de uno los primos centrados añaden a lo sumo uno. Esto justifica el corte aplicado **antes** de los borrados.

Tomo $H$ y la lista polinómica vacíos. Así $|V_T|=\binom g2+m\sim v$ y la fila de $q_*$ recibe los $m$ sitios de su construcción. Para $j=2$ su término en (25) es
$\gg n^{0{,}004}/(\rho^2\log^2 n)$, y su cociente diverge. El ejemplo por sí solo no afecta a una estimación que admita retirar una masa $o(1)$ de primos.

### 7.2. Todas las palabras usan los mismos residuos, incluso después de quitar los primos excepcionales

En esta segunda construcción hay una masa casi completa de terceros primos en cada palabra. Se consigue la longitud de (4) y $|V_i|\sim v$ en **más de $n^{0{,}880}$ sitios distintos en total**. Se cumplen (7), (8) y la cota $\rho^8$ por pago, incluso al prohibir las tres parejas y retirar $o(|V_i|)$ sitios. Las filas elegidas que pasan la prueba tienen pérdida positiva. Las sublistas ofrecen también una elección de pérdida pequeña que conserva las mismas palabras, pero toda elección de pérdida pequeña falla en (7). Aquí los ensayos usan la opción elegida, no el mínimo en (6). Además se viola el límite para $s_{T_i}$ de (4). A diferencia del ensayo de un solo primo, los máximos locales no explican el resultado porque las visitas se obtienen con una misma elección simultánea.

**Palabras sobre una reserva fija.** Sea $A=Q\cap(n^a,Cn^a]$. Entonces $|A|\asymp n^a/\log n$ y $s_A\asymp 1/\log n$. Tomo $m=\lfloor\alpha N/2\rfloor$ y
$J=\lceil4n^{0{,}880}/v\rceil$. Hay $J$ subconjuntos $T_i\subset A$ de tamaño $m$ cada uno, con cada primo presente en a lo sumo $\lceil n^{0{,}140}\rceil$ subconjuntos y con al menos la mitad de las parejas de cada palabra **exclusivas** de ella. Para verlo tomo $2J$ subconjuntos uniformes independientes. La media del número de usos por primo es $2Jm/|A|\ll n^{0{,}130}/\rho$. La cola en el tope es despreciable aun después de sumar por primo, por el argumento del factorial de §6. La probabilidad de que una pareja de una palabra dada reaparezca es $\ll J(m/|A|)^2\ll n^{-0{,}118}/\rho$. Por Markov se pueden conservar $J$ palabras con la propiedad pedida. Fijo las palabras y sus parejas exclusivas. Se tiene $s_{T_i}\asymp n^{-0{,}248}/\log n$, que supera el límite $O(\alpha\sqrt\rho)$.

**Marcas por sitio.** En todos los primos de $Q$ elijo ahora residuos $z_q$ independientes y uniformes, independientes de los de $P_0$. Ofrezco como sublista en cada uno $\{1,z_q\}$, sin repetir. Sea $Y=D_{Q\setminus A}$ para los residuos $z_q$, y pongo $k=\lceil\rho^{-8}\rceil$, $l=\lceil\rho^{-2}\rceil$. En $x\ne1$, para la palabra $i$ pido simultáneamente

* exactamente dos aciertos de $A$, y que sean una pareja exclusiva de $T_i$,
* $Y(x)=k$ y $D_{P_0}(x)=l$.

El primer suceso tiene probabilidad $c_i\asymp m^2 n^{-2a}\asymp n^{-0{,}496}/\log^2 n$. En efecto se suman los productos de dos recíprocos por las probabilidades de ausencia de los demás, que son $1-o(1)$ uniformemente por $s_A=o(1)$. Los otros dos sucesos son independientes de este y entre sí. Sus probabilidades $p_k,p'_l$ son $n^{-o(1)}$. Para justificarlo, en cualquiera de las dos familias con masa $s_0$ la probabilidad de exactamente $d$ impactos es
$$
 \prod_p (1-1/p)\ \frac{(\sum_p1/(p-1))^d}{d!}\,(1+o(1)).
 \tag{26}
$$
Tras ordenar las etiquetas la única corrección son las repeticiones al muestrear $d$ veces con probabilidades proporcionales a $1/(p-1)$. Su probabilidad es $\le\binom d2\max_p(1/(p-1))/s_0=o(1)$ en ambos casos. Aquí $s_0\gg1/\log n$ y $d\le 2(\log n)^{0{,}08}$. La misma estimación es uniforme al retirar un primo. El logaritmo del producto es acotado y la pérdida logarítmica del otro factor es $O(d\log\log n)=o(\log n)$.

Conservo el sitio, dados esos sucesos, mediante una moneda independiente de probabilidad
$$
 \theta_i=\frac{v}{n c_i p_k p'_l}\le n^{-0{,}002+o(1)}.
$$
Llamo $V_i$ al resultado. Los $V_i$ son disjuntos por la condición de exclusividad. En cada sitio suyo $k+2\le M\le k+3$ porque a lo sumo un primo de $Q$ puede aportar la clase adicional uno fuera de uno. Se respetan ambos cortes, y el peso de sitio de [B-271, (1)](../vecinos_altos/informe.md) calculado en $P_0$ es incluso uno.

**Recuento en una sola opción común.** Para $q\in Q\setminus A$ sea $B_{qi}=|X_{qz_q}\cap V_i|$. Dado $z_q$, en cada sitio de su fila distinto de uno la probabilidad de retención es
$$
 \frac vn\,\frac{\Pr(Y-1_{X_{qz_q}}=k-1\text{ en el sitio})}{p_k}
       =(1+o(1))\frac vn\,\frac{k}{s},
 \tag{27}
$$
donde el numerador se calcula con los otros primos. Se usó (26), $s_{Q\setminus A}=s-o(1)$ y $k/q=o(1)$. La media condicional de $B_{qi}$ es $(1+o(1))kv/(s q)$. Incluso la menor de estas medias tiende a infinito pues $k\rho\to\infty$.

Para sitios distintos en esta fila cada otro primo de $P_0\cup Q$ puede acertar a lo sumo una vez. Al especificar los conjuntos exactos de etiquetas que aciertan en cada uno, si se solapan la probabilidad conjunta es cero. En otro caso, los primos que no aciertan dan factores $1-2/r\le(1-1/r)^2$. Los que aciertan en un sitio dan respecto al producto de probabilidades un factor $1/(1-1/r)$. Hay a lo sumo $2(k+l+2)$ de estos. Por tanto la probabilidad conjunta es $\le(1+o(1))$ veces el producto, uniformemente, sumando sobre las especificaciones y usando la independencia de las monedas. La varianza condicional es a lo sumo la media más $o(1)$ veces su cuadrado. Por Cauchy
$$
 \mathbb E_{\rm azar}\sum_{q\in Q\setminus A}
          \left|B_{qi}/k-v/(s q)\right|=o(v)
 \tag{28}
$$
uniformemente en $i$. Como $\sum_q B_{qi}=k|V_i|$ en esa banda, por Markov se pueden conservar con probabilidad $1-o(1)$ al menos $J/2$ palabras con el error de (28) uniformemente $o(v)$ y $|V_i|=(1+o(1))v$. Para ello basta aplicar Markov a la suma de errores de las palabras y luego descartar las de error mayor que dos veces el promedio. La elección simultánea de $P_0$ hace deficientes todas las filas con probabilidad $1-o(1)$ como se demostró arriba.

Se paga $1/k\le \rho^8$ a cada uno de los $k$ terceros primos en el sitio, con lo que (8) se sigue de (28) y $s_A=o(1)$. Para cada polinomio admisible la cantidad de primos elegidos de $Q$ que satisfacen su condición es una suma de indicadoras independientes de media $\le ds$ por primitividad. Por la cota factorial, con probabilidad $1-o(1)$ es $\le 2\log n$ para todos los polinomios del universo de §5 a la vez. A lo sumo $O(n^{1-b}\log^2 n)=o(v)$ sitios por palabra pueden perder pagos por una lista cualquiera, porque cada pareja se encuentra a lo sumo una vez. Así (8) persiste y se implica (7) salvo masa $o(1)$ incluso tras los otros recortes indicados.

**Realización exacta de (3).** En cada palabra retiro de sus filas las incidencias de todo sitio con al menos dos de ellas salvo en el $V_i$ prescrito. Ninguna otra palabra puede quitar incidencias en $V_i$, pues allí solo hay dos primos de $A$ y su pareja es exclusiva. Nunca se quita una incidencia de $Q\setminus A$. Los borrados son comunes y cuestan por fila a lo sumo $\lceil n^{0{,}140}\rceil m=o(n^{-0{,}100}K_q)$. No se necesita un borrado global, ni siquiera de los conjuntos anteriores. Por eso se puede superar en total $n^{0{,}880}$ sitios. Se obtienen de verdad las intersecciones de las muestras y el mismo conjunto recibe a todos los terceros primos.

**Coste de la elección común.** Con probabilidad $1-o(1)$ la pérdida alta de los $z_q$ converge a $\sigma-1+e^{-\sigma}>0$, $\sigma=\log(b/a)$. Su esperanza se obtiene por sitio restando $1-\prod(1-1/q)$ a $s$. Al revelar los residuos sucesivamente, cambiar el de $q$ altera la pérdida por entero en $O(1/q)$. Las diferencias de esperanzas condicionales sucesivas son ortogonales dos a dos por condicionamiento en el pasado y están acotadas por esas oscilaciones. La varianza es $O(\sum q^{-2})=o(1)$. Se fijan datos con todas las propiedades anteriores. En cambio, conservando $A$ y usando uno en $Q\setminus A$ la pérdida total con $P_0$ es $\le s_A+s_{P_0}+O(N/n)=o(\rho^{10})$.

En cualquier elección que pase (7) en una palabra para masa $s-o(1)$, la masa de los primos que usan uno debe tender a cero. En efecto, si entre los que pasan usan uno los de un conjunto $F$, la segunda cota de (7) exige $|V_i|s_F/(256\rho^4)$ aciertos. Todos juntos tienen a lo sumo $|V_i|$ porque $1\notin V_i$ y $qr>n$. Así $s_F\le256\rho^4$. Cambiar los residuos de una masa $o(1)$ modifica la pérdida en $o(1)$. Toda elección que pasa mantiene por ello pérdida positiva, incluso si se admitiera cambiar los primeros residuos al buscarla para el conjunto fijado. El obstáculo tampoco se concentra en unos pocos sitios, por (8).

### 7.3. El límite de masa descarta el mismo ejemplo aun sin comprobar la pérdida

Pruebo que se pueden cumplir simultáneamente todas las propiedades de §7.2 y el siguiente tope. Escribo $B=\log n$ y $k_0=\rho^{-3}=B^{0{,}03}$. Para todo $C_1>0$ fijo, con probabilidad $1-o(1)$ en los $z_q$ uniformes independientes de §7.2,
$$
 \max_{\substack{T\subset Q,\ s_T\le C_1\gamma\\ y_r\in\{1,z_r\}\ (r\in T)}}
 \sum_{\substack{x\in I\setminus\{1\}\\ M(x)\ge k_0}}
      \binom{\sum_{r\in T}1_{X_{r y_r}}(x)}2
       \le \frac{n\gamma^2}{B^4}.
 \tag{29}
$$
La estimación sirve para todas las palabras, incluso antes de cualquier borrado. El sitio uno tiene $M(1)=N>L$. Así se prueba (24a) en esas sublistas, aun manteniendo la multiplicidad de las parejas del lado izquierdo de (29). Más aún, con probabilidad $1-o(1)$, $M(x)\le 2B$ en todo $x\ne1$, pues allí a lo sumo un primo incide por la clase uno y para las demás ofertas se usa la cota factorial con media $s$. Para un conjunto de sitios dobles de tamaño $\sim v$ de cualquier palabra del máximo, al sumar sobre los sitios la multiplicidad de ofertas se obtiene a lo sumo $k_0 |V|+2n\gamma^2/B^3$, si se mantiene el corte $M\le L$. Esto impide (7) en masa casi completa aun probando **todas** las opciones como terceras filas. La segunda entrada de (7) exigiría al menos $(s-o(1))|V|/(256\rho^4)$ aciertos. La separación respecto a §7.2 viene solo de la masa $s_T$ de la muestra.

**Colores.** Si falla (29), fijo una palabra testigo. Coloreo cada primo independientemente de rojo, azul o verde, con probabilidades $1/3$. En cada pareja contada oriento un extremo $q$ que use $z_q$, ya que fuera de uno dos clases uno no se encuentran. Pido que este extremo sea azul y el otro rojo. Además pido que en su sitio haya al menos $\lceil k_0/8\rceil$ ofertas $z_r$ de primos verdes. Fuera de los dos extremos hay al menos $k_0-3$ ofertas aleatorias que aciertan, pues solo una oferta puede proceder del centro uno. Condicionalmente a los residuos, la probabilidad de las tres condiciones juntas es $\ge 1/12$ para $n$ grande, por la concentración de una binomial. En esperanza se retiene al menos una doceava parte de las parejas. Como la fracción retenida está entre cero y uno, con probabilidad al menos $1/24$ se retiene al menos una parte en 24. Basta descartar con probabilidad $1-o(1)$ este último suceso bajo el sorteo conjunto.

Fijo los colores, revelo solo los $z_r$ verdes y llamo $D_0$ al conjunto de los sitios fuera de uno que pasan la prueba verde. Con $\eta=B^{-100}$ se cumple con probabilidad $1-o(1)$, uniformemente en los colores,
$$
 |X_{qz}\cap D_0|\le\eta K_q
                      \qquad(q\in Q,\ 1\le z\le q).
 \tag{30}
$$
En efecto, para $t$ sitios distintos de una fila, en cada uno se necesitan al menos $l=\lceil k_0/8\rceil-1$ primos verdes distintos del propio. Los testigos de sitios distintos deben ser disjuntos por el producto de los módulos. Sumando sobre las listas disjuntas, su probabilidad conjunta se acota por $(s^l/l!)^t$. Hay a lo sumo $\binom{\lceil K_q\rceil}{t}$ conjuntos de sitios. Con $t=\lceil\eta K_q\rceil$ el coste es $\le(2e s^l/(\eta l!))^t$. La base tiende a cero y el exponente excede $n^{0{,}49}$ para $n$ grande. Se suma sobre todas las filas.

**Reducir la parte roja.** Suponiendo que se retuvieron más de $n\gamma^2/(24B^4)$ parejas, sea $T_R$ la parte roja de la palabra testigo y $D_R$ su grado con las clases que usó. Para los primos azules del testigo que usan $z_q$ pongo $b_q=\sum_{x\in X_{qz_q}\cap D_0}D_R(x)$. Su suma alcanza al menos el número retenido. Descarto $b_q<\gamma K_q/B^6$, lo que cuesta a lo sumo $C_1 n\gamma^2/B^6$ por la masa total de la palabra. Agrupo los demás por bloques diádicos $U<q\le2U$ y $d\le b_q<2d$. Hay $O(B^2)$ celdas, luego en alguna quedan al menos
$$
 h=\left\lceil\frac{n\gamma^2}{d B^7}\right\rceil
 \quad\text{primos},\qquad
 \frac{\gamma n}{4U B^6}\le d\le C_1\gamma n^b .
 \tag{31}
$$
El límite superior usa $b_q\le|T_R|$, pues cada rojo acierta en un solo sitio de la fila azul a lo sumo.

Muestreo cada fila de $T_R$ con probabilidad
$$
 p=\frac{\gamma n}{n^b d B^{14}}\le 4/B^8.
$$
Para cada azul de la celda el recuento nuevo es binomial de parámetros $b_q,p$, por la misma unicidad. Como $p d=n^{1-b}\gamma/B^{14}\ge n^{0{,}24}$ para $n$ grande, se consiguen a la vez al menos $pd/2$ aciertos por azul con probabilidad $1-o(1)$. Por Markov se puede fijar una muestra roja $R'$ de masa $\le4C_1p\gamma$ con esta propiedad. Su longitud es $\le4C_1p\gamma n^b$. En el suceso $M(x)\le 2 B$ fuera de uno, la función $f=1_{D_0}\sum_{r\in R'}1_{X_{r y_r}}$ cumple
$$
 \mathbb E f\le 4C_1\eta p\gamma,\qquad
 \mathbb E f^2\le2B\,\mathbb E f
 \tag{32}
$$
por (30). El muestreo rojo solo demuestra la existencia de una palabra corta si se dio el suceso que queremos descartar.

**Contar las posibles muestras antes de consultar los azules.** Tras fijar los verdes con (30), considero **todas** las palabras rojas de ese límite de longitud, incluso con residuos ajenos a las ofertas, que satisfagan (32). No condiciono los azules al tope de $M$. Para una de estas funciones fija, el suceso de que una fila azul recoja al menos $pd/2$ implica
$$
 T_q f(z_q)-\mathbb E f\ge pd U/(4n)
$$
por (31)–(32). Cuento todos los azules del bloque, pertenezcan o no al testigo. Por uniformidad del residuo independiente en cada uno, la criba aditiva de §2 con denominadores $\le2U$ da para el número esperado de esos azules
$$
 \mu\ll_{C_1}\frac{U^2}{n}\frac{n^2}{p^2d^2 U^2}\eta p\gamma B
       =\frac{\eta n^b B^{15}}d .
 \tag{33}
$$
Se usó $2U>\sqrt n$. Como $\gamma^2 n=\rho s n^b$, se sigue $\mu/h\ll_{C_1}\eta B^{22}/(\rho s)=o(1)$. Por independencia la probabilidad de alcanzar $h$ es $\le\mu^h/h!\le e^{-h}$ para $n$ grande.

El logaritmo del número de palabras rojas que probar es
$$
 O_{C_1}(B+p\gamma n^b B)=
 O_{C_1}\left(B+\frac{n\gamma^2}{dB^{13}}\right)=o(h),
$$
pues $h\ge n^{1-b}\gamma/(C_1 B^7)$ y cada letra tiene a lo sumo $n^2$ posibilidades. La unión sobre todas las palabras y las $O(B^2)$ celdas cuesta $o(1)$. Esto contradice la retención pedida y prueba (29). El uso de una muestra más corta para una desviación más grande en (31) permite pagar la enumeración incluso en las celdas con pocos primos.

**Primer fallo y ensayo siguiente.** En (25) basta un solo primo para hacer divergir los momentos sin descarte. En §7.2 el aumento de densidad puede sobrevivir con masa casi completa, ubicaciones aritméticas y elecciones simultáneas. (29) descarta estas obstrucciones en el segundo modelo al imponer la masa que fuerza la prueba del teorema. Para las listas genuinas la primera inferencia pendiente en esta vía está en (33). La criba cuenta la fracción de todos los residuos de un primo que dan la desviación. Un máximo en una lista determinada por el mismo $P$ no lleva el factor $1/q$ de ese promedio. Tampoco se sabe que (30) valga para las ofertas completas. En la variante con $\mathcal B_q$ se dispone de $T_q U_S\le\rho^{10}$ para **cada** opción de trabajo, y $V_i\subset\{D_S>0\}$. Empezaría con la reducción de (31) en ese conjunto, sin colores verdes, y el recorte de $M$. Buscaría una cota para el número de azules que admiten alguna de las opciones en (32)–(33) cuando la palabra roja también está obligada a tomar sus clases en las listas. Habría que tratar por separado el coste de sustituir $B^{-100}$ por una tolerancia que puede decrecer arbitrariamente despacio. Los ejemplos no alcanzan las hipótesis de (24a) y no prueban una mejora de $1/e$.

## 8. Fuentes, comprobaciones y relevo

Ficha B-276 de `docs/research/priority-state.json`, clave `121508fbbdc7c959366a08ba7d90c034d0dd5bde71052ec302dcfff35eba998f`. Comparé el contenido de la ficha y las fuentes de la tabla en la base y copia citadas al inicio y en `main` local, revisión `4a7fd50a09318445e03f6f317983f91fcd9d46b8`, versiones 96/13/183, mediante `git show`. Coinciden. Sin remoto configurado. Las decisiones incorporadas de B-273 y B-274 no alteran las premisas usadas.

| Fichero | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/vecinos_altos/informe.md` | `d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072` |
| `research/packets/rectas_altas/informe.md` | `dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb` |
| `research/packets/momento_filas/informe.md` | `02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c` |
| `research/packets/proceso_colores/alcance.md` | `affdf9b47e278d3a0dab5620ad07c536365b2520275be3ce0a8a74f7efbcff14` |
| `research/packets/copias_filas/informe.md` | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| `research/packets/copias_filas/alcance.md` | `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` |
| `research/reviews/lectura_copias/informe.md` | `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334` |

Leí las instrucciones de la ronda, el estado, el documento del obstáculo, la ficha, los relevos relacionados y las fuentes matemáticas de esta tabla. El método de la muestra doble y la estimación de la diagonal proceden de B-271 §§3.4–3.5. Los borrados y la criba aditiva parten de B-268 y B-271. Rehice sus estimaciones y la cuenta de resultantes de B-262. La única desigualdad especializada importada es B-253 (1) en el alcance revisado del §2. El redondeo en §3 antecede a todas las palabras. En [B-261](../proceso_colores/alcance.md) el orden de las elecciones también afecta a la conclusión, pero el centro de una palabra tiene allí otro significado. Solo usé su decisión de alcance como comparación. La lectura del diario, los intentos históricos, los archivos de `concentracion/ronda3` y los demás trabajos de la ronda fue parcial. No se usan otras conclusiones de esos materiales.

**Reproducción.** Python 3.12.14, biblioteca estándar, `PYTHONDONTWRITEBYTECODE=1`. Ejecuté desde la raíz de la copia con límite por proceso de 8 segundos y $2\cdot10^9$ bytes de espacio de direcciones. El SHA-256 de [verificar.py](verificar.py) es `89b30adbad11d70287267b011db341ff7607f8242f29cf20202cb626fb23fb00`.

```sh
python3 research/packets/muestra_comun/verificar.py
python3 research/packets/muestra_comun/verificar.py --self-test
python3 -O research/packets/muestra_comun/verificar.py
python3 -O research/packets/muestra_comun/verificar.py --self-test
```

Salida ordinaria, código 0, idéntica con y sin optimización.

```text
CONTROL_OK equilibrio (8, 1, 2, 16, '99835293/3342499081', '4329155709425094108/1594053103680840051971') muestras (5, 12, 1, '67059/292864', '19035/585728', '5/11') borrados (192, 64, 128) dos_sitios (24, '202263127/3742709376') colores (10, 351, 992, 276) potencias ((-100, -150, -500, -32000, 0), (-245000, -185000, -5000, -11000, -248000, -118000), (2000, 2000, 4000))
```

El mutante permite que un primo de la propia muestra cobre como tercero en la comprobación por enumeración de (22), manteniendo la exclusión en el cálculo por etiquetas. Fallo en la salida estándar, código 10 en ambos modos.

```text
VIOLATION: tercero ajeno a la muestra 17 1 1644921/41879552 18765/1610752
```

Se comprueban las derivadas interiores, de borde y de una opción de peso cero para $n=257$, el coste de redondeo en 16 realizaciones de probabilidad positiva y las identidades de la muestra en 64 subconjuntos, con dos posiciones de una misma fila que admiten sendas parejas ajenas. Se contrastan 192 etapas de borrado y una cuenta exacta con dos sitios y ocho etiquetas en el argumento de (28). Hay 729 coloraciones en la prueba de separación. Se compara el histograma de la criba con la suma por pares de sitios. Los exponentes se expresan en millonésimas, duplicando algunos para eliminar raíces.

Repetí en los cuatro modos los seis programas de la tabla siguiente. Los 28 procesos contando el control propio dieron salida ordinaria `CONTROL_OK` y código 0 o ensayo negativo `VIOLATION:` y código 10, según el modo, con igualdad byte a byte entre ejecuciones sin y con `-O`. Sin salida de error. La última serie duró menos de tres segundos por proceso y el máximo de memoria residente registrado para los hijos fue 44 740 KiB.

| Antecedente ejecutado | SHA-256 |
|---|---|
| `research/packets/vecinos_altos/verificar.py` | `aa16b6c0d20b287c11728c1b900313d3f00a1a21f14c390e8ece621e1c96759e` |
| `research/packets/rectas_altas/verificar.py` | `77ba9144bc83ef7ee5a07d387c81838be993063a8c8c20876176589f17c7853d` |
| `research/packets/momento_filas/verificar.py` | `fef3837ef57ee5bdf471eb861d49e40332a1a449db28c6aecb190b6a5f7c18fe` |
| `research/packets/proceso_colores/verificar.py` | `e2686aea3e6e69f68ddbc584dac1fa37bccff910766b88d326124c904fb78cb6` |
| `research/packets/copias_filas/verificar.py` | `aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4` |
| `research/reviews/lectura_copias/control.py` | `a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48` |

```sh
python3 tools/verification/packet_gate.py check --packet-dir research/packets/muestra_comun --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
```

La compuerta local pasó sin avisos ni errores, sin recibo. Pasaron el control público y el de espacios, también comprobando por separado los dos archivos nuevos frente a `/dev/null`. No ejecuté Lean, ni hice integración o revisión independiente. Los ensayos finitos no prueban los límites asintóticos. El paso pendiente para el exponente es (24a), con el primer intento detallado al final de §7.3.
