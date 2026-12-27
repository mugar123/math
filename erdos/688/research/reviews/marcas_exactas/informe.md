# B-161 · Dictamen sobre el núcleo exacto y la mediana

Codex, `dictamen_marcas`, 26 de diciembre de 2026. Revisión independiente del [informe de `marcas_exactas`](../../packets/marcas_exactas/informe.md), §§1–5 y el alcance de §8, y de [su control](../../packets/marcas_exactas/verificar.py). Las referencias (1)–(11) son de B-161. (16) es la pregunta del [§8 de B-157](../../packets/marca_tercera/informe.md#8-frecuencia-que-distingue-el-modelo-y-siguiente-ensayo). La revisión de §§6–7 de B-161 corresponde a B-162.

**Dictamen favorable con dos precisiones de alcance.** Para clases libres se justifican la reducción a (5) y el control (6) de multiplicadores. Con raíces de un polinomio común se justifica (16) con la mitad inferior. Con (7) se justifican (8)–(9) simultáneamente para toda selección admisible posterior. Para el pico de §5.3, $a,b$ han de ser los extremos superiores efectivos de las franjas completas. La uniformidad marginal de los menús, por sí sola, tampoco justifica la conclusión de §5. Doy abajo ejemplos que separan ambas lecturas.

**Sigue abierto** (5) para las clases libres del problema. No se ha descartado que el multiplicador uno sea excepcional. Ninguna de estas conclusiones mejora la cota general $1/e$ ni resuelve las preguntas I o II del #688. La mejora logarítmica que propongo al final requiere su propia revisión.

Para intentar refutar la prueba empecé por tres cambios. Alteré el orden de los empates, incluí parejas de fase degenerada y correlacioné los menús mediante un centro oculto. Mi criterio de cierre fue reconstruir las cotas uniformes, comprobar qué sobrevive a cada cambio y precisar cuándo la consecuencia para el #688 sería válida.

## 1. Conteos, pérdida y masa de la mitad inferior

Sean $I=\{1,\ldots,n\}$, $1/e<u<v<3/8$ fijos y $A,B,C$ familias disjuntas de primos de $(n^u,n^v]$. Pongo $P=n^a,Q=n^b,R=n^c$ con $u<a,b,c\le v$, cotas superiores respectivas, y $r>n^d$ en $C$, $d\ge u$. Tomo los exponentes fijos. Si $C\ne\varnothing$, entonces $d<c$. Se tiene $0<\delta=a+b+c-1<1/8$ y $2\delta<d$. En cada primo hay una sola clase, con representante $b_p$. Escribo $X_p$ para los aciertos en $I$, $X_{pq}=X_p\cap X_q$, $D_A=\sum_{p\in A}1_{X_p}$ y $s_A=\sum_{p\in A}1/p$, y análogamente. Sean $D=D_A+D_B+D_C$, $W=\sum_I(D-1)_+$, $w=W/n$ y $\mathbb E$ la media en $I$.

Reconstruí las dos entradas sobre primos. Para $\vartheta(x)=\sum_{p\le x}\log p$, el producto de primos en $(m,2m]$ divide $\binom{2m}m\le4^m$. Sumando en potencias de dos se obtiene $\vartheta(x)\ll x$, de donde $\pi(x)\le\sqrt x+2\vartheta(x)/\log x$. También $\sum_{p^j\le x}\log p\ll x$ porque $j\ge2$ cuesta $O(\sqrt x\log x)$. Contando las potencias en $\lfloor x\rfloor!$ y comparando la suma de logaritmos con la integral,
$$
 \sum_{p\le x}\frac{\log p}p
 =\frac{\log(\lfloor x\rfloor!)}x+O(1)=\log x+O(1).
$$
El redondeo antes de dividir cuesta $O(x)$ y la cola de potencias tras dividir está acotada por $\sum_{m\ge2}\log m/(m(m-1))$. Por sumación parcial contra $1/\log x$ se sigue $\sum_{n^l<p\le n^h}1/p=\log(h/l)+O_l(1/\log n)$ para $0<l<h\le1$ fijos. Estas formas de Chebyshev y Mertens bastan.

Para $p\in A,q\in B$, resolver la segunda congruencia en la primera fila deja una progresión de paso $pq$ con $n/(pq)+O(1)$ términos, error de módulo menor que uno. Así
$$
 M=\sum_I D_A D_B=n s_A s_B+O(PQ)=O(n).
$$
Como $3u>1$, los términos son distintos módulo cada $r\in C$ y eventualmente su número es menor que $r$. Cada terna acierta a lo sumo en un punto. En el ejemplo de B-157 se toman las franjas completas de exponentes $(0{,}369,0{,}3693]$, $(0{,}3693,0{,}3696]$ y $(0{,}3696,0{,}370]$ respectivamente. Para la mediana y la pérdida lineal mantengo la hipótesis del autor $s_A,s_B,s_C\ge c_0>0$. Entonces $M\asymp n$.

Para $H=\{D\ge2\}$, $g=s_A/s_C$, descompongo $Z=D_A-gD_C=\sum c_p1_{X_p}$. En $\mathbb E1_HZ^2$ la suma de cuadrados individuales cuesta a lo sumo $2w\max(1,g^2)$ por $1_H D\le2(D-1)_+$. En los productos de primos distintos, $1_H$ sobra. Su suma es
$$
 (\sum c_p/p)^2-\sum c_p^2/p^2+O(n^{-1}(\sum|c_p|)^2)\le O(n^{2v-1}),
$$
pues el primer término es cero. En $H\cap\{D_C<T\}$, $D_A^2\le2Z^2+2g^2 T D_C$ y $\mathbb E1_HD_C\le2w$. Repitiendo con $B$ y usando Cauchy, para todo $T\ge1$ resulta
$$
 \mathbb E1_{D_C<T}D_A D_B\ll T w+n^{2v-1}.
$$
Así recupero (1) y [B-157, §6.1](../../packets/marca_tercera/informe.md#61-en-qué-grados-buscar) con la pérdida de **las tres** familias.

Para cualquier peso común $0\le E(x)\le1$ pongo $J(E)=\sum_I E D_A D_B D_C$. Si $\sum E D_A D_B\ge \gamma n$ y $J(E)\le Ln$ con constantes uniformes, $T>2L/\gamma$, $T\ge1$, deja al menos $\gamma n/2$ cruces en $D_C<T$. Por (1), $W\gg n$. Una cobertura del #688 con corte $\xi\to1/e$ utiliza al final las tres franjas completas del ejemplo. Incluso con $o(n)$ huecos y para cada $0<\xi_0<1/e$ fijo, la capacidad de los primos $n^{\xi_0}<p\le n$ da
$$
 n-o(n)+W\le n\log(1/\xi_0)+o(n).
$$
Aquí la pérdida total domina $W$ y el redondeo cuesta $\pi(n)=o(n)$. Hacer $\xi_0\uparrow1/e$ tras el límite en $n$ exige $W=o(n)$. Sería suficiente una cota uniforme de $J$ en masa positiva para excluir esas sucesiones.

## 2. Fase, excepciones y redondeo

Para cada $r$ grande e impar tomo $\Delta=p^{-2}-q^{-2}\pmod r$ y $t=(b_r-x)\Delta$, con representante centrado $2|t|<r$. Con $h_r=\lceil r/10\rceil$ y $e(z)=\exp(2\pi\mathrm i z)$,
$$
 K_r(t)=\left|h_r^{-1}\sum_{j=0}^{h_r-1}e(jt/r)\right|^2,\qquad
 S(E)=\sum_{p,q,r}\sum_{x\in X_{pq}}E(x)K_r(t).
$$
Es exactamente el ensayo de (16) con peso de posiciones. No se aproxima la fase multiplicada mediante el término pequeño de (15) de B-157. Por ortogonalidad $K_r(0)=1$ y $\sum_{t\bmod r} K_r(t)=r/h_r\le10$. En particular $J(E)\le S(E)$.

Cuando $\Delta=0$, $r$ divide el entero no nulo $q^2-p^2$. Hay $O(1)$ tales $r$ por pareja por tamaño. Denotando por $M_r$ la masa sin esas parejas, $\sum_r(M-M_r)=O(M)$. Su contribución al núcleo con peso uno es exactamente esa suma. Su aportación a $J(1)$ es $O(|A||B|)$ por unicidad triple. Si $p,q<r$ y los tres son impares, ni $p-q$ ni $p+q$ pueden ser múltiplos de $r$. Es el caso de las tres franjas del ejemplo.

La mitad inferior se forma ordenando por $D_C$ bajo el peso **$D_A D_B$**, deshaciendo empates por posiciones y fraccionando el último átomo si hace falta. Se retiene masa $M/2$. Redondear el último átomo en cualquier sentido cambia la masa en $\le |A||B|=o(n)$. Compruebo además el cambio en el núcleo para el mismo orden.

* Si $x$ es el átomo fraccionado y $j=D_C(x)$, hay al menos $M/2$ de masa en grados $\ge j$. Por unicidad triple $j\le2J(1)/M\ll n^\delta$. Los $r$ que aciertan en $x$ cuestan allí $\le j|A||B|\ll n^{a+b+\delta}=o(n)$ porque $a+b+\delta\le5v-1<1$.
* Para cada $r$ que falla en $x$, dados $t$ y $q$ se fija $p^{-2}=q^{-2}+t/(b_r-x)$ en el cuerpo. Hay a lo sumo dos residuos de $p$, incluidos los casos de $t=0$. Por la masa de $K_r$, el coste de todos esos $r$ en $x$ es $\ll Q\sum_r(1+P/r)\ll Q(R+P)=o(n)$.

Por tanto el cambio en $S$ al redondear ese átomo es $o(n)$. Dos órdenes distintos de empates conservan $J$ a masa exacta y pueden cambiar $S$. Los argumentos siguientes valen para cada recorte indicado sin identificar esos valores.

## 3. Proyecciones, cola y lista común

En $H_r(t)$ y $F_{r,t}(z)$ se **excluye** $\Delta=0$. El primero cuenta en los $X_{pq}$ los casos de $(b_r-x)\Delta=t$ y el segundo los de $x+t/\Delta=z$. Por tanto $H_r(t)=F_{r,t}(b_r)$. Sobre cada pareja se recorren intervalos de índices de la progresión completa, con pasos respectivos $-pq\Delta=p/q-q/p$ y $pq$. Ambas proyecciones suman $M_r$ al recorrer su variable libre.

Los productos enteros son distintos por disjunción y factorización única, por lo que un paso producto se repite a lo sumo $1+PQ/r$ veces. Fijado $z=p/q\bmod r$, los vectores $(p,q)$ tienen pendientes reales distintas por coprimalidad. Ordenados por dirección, cada par consecutivo delimita con el origen un triángulo de área al menos $r/2$ porque su determinante no nulo es múltiplo de $r$. Los interiores son disjuntos en el rectángulo de área $PQ$. Hay a lo sumo $1+2PQ/r$ vectores por $z$ y dos posibles $z$ por paso $z-z^{-1}$. Como $PQ\ge r$, en ambas proyecciones la multiplicidad es $O(PQ/r)$.

Para $f$ cualquiera de las dos y $\widehat f(j)=\sum_{\ell\bmod r} f(\ell)e(j\ell/r)$, en $j\ne0$ cada progresión de paso $h$ aporta a lo sumo $1/(2\|jh/r\|)$, con distancia al entero. Sumar sobre todos los pasos no nulos permuta la malla y cuesta $O(r\log r)$. Se obtiene $\|\widehat f\|_{\infty,j\ne0}\ll PQ\log(2n)$ y por Parseval
$$
 \sum_\ell |f(\ell)-M_r/r|^2
 =r^{-1}\sum_{j\ne0}|\widehat f(j)|^2\ll (PQ\log(2n))^2.
$$
Esta prueba de (2) requiere las filas completas antes de usar positividad para $E$.

Para (3), si $1\le 2m\le r$, el intervalo $U=[0,2m)$ de residuos da el mayorante $g=m^{-1}1_U*1_{-U}$ de $[0,m)$, con convolución por suma. Hay al menos $2m-\ell$ representaciones para $0\le\ell<m$. Su masa es $4m$, $\widehat g(j)\ge0$ y $r^{-1}\sum_j\widehat g(j)=g(0)=2$ incluso si hay solapamiento cíclico. Una traslación conserva esa suma de módulos. Por inversión, la masa de $f$ en cualquier intervalo de largo $m$ es $\le4mM_r/r+2\max_{j\ne0}|\widehat f(j)|$. El caso vacío es inmediato y para $2m>r$ basta la masa total.

Para $0<2|t|<r$ uso
$$
 K_r(t)=\frac{\sin^2(\pi h_rt/r)}{h_r^2\sin^2(\pi t/r)}
 \le 25/t^2 .
$$
En cada tramo $V\le |t|<2V$, $V\ge1$, (3) sobre los dos signos da coste $\ll M_r/(rV)+PQ\log(2n)/V^2$. Sumar en $r$, con $\# C\ll R/\log n$, y en $V=2^j T$, $j\ge0$, da $O(n/T+PQR/T^2)$. Para $10\mid t$ el numerador se acota por $(\pi t/r)^2$ y $K_r(t)\le25\pi^2/r^2$. Todos los múltiplos no nulos cuestan $O(n\sum_r r^{-2})=o(n)$.

Con $T=n^{\delta/2}$ la cola cuesta $O(n)$. En $0<|t|<T$ y $10\nmid t$, la diferencia de los senos en el numerador antes del cuadrado respecto de $\sin(\pi t/10)$ es $\le\pi T/r=o(1)$, y este último seno tiene módulo $\ge\sin(\pi/10)$. Por tanto $K_r(t)\asymp t^{-2}$. Junto con las excepciones de §2 y la positividad esto da las dos implicaciones entre (16) y (5) para la misma mitad inferior. En el ejemplo $\delta=0{,}1089$ y $T=n^{0{,}05445}$.

Para (6), $\Lambda$ debe ser inyectiva y evitar cero **módulo cada $r$**. Si $z\ne0$, $\lambda\mapsto z/\lambda$ es también inyectiva. La norma euclídea en $\lambda$ de $H_r(z/\lambda)-M_r/r$ es por (2) $\ll PQ\log(2n)$. Al multiplicar por $K_r(z)$ y sumar en $z\ne0$ y $r$, la desigualdad triangular da
$$
 \left\|\sum_r\sum_{t\ne0}H_r(t)K_r(\lambda t)
 -\sum_r(M_r/r)(r/h_r-1)\right\|_{\ell^2(\Lambda)}\ll PQR.
$$
Se permiten listas posteriores. El centro es $O(n)$ y a distancia mayor que $n$ quedan $O(n^{2\delta})$ índices. La positividad transfiere el mayorante superior al recorte. Una desviación centrada bilateral para el recorte requeriría justificar su propio centro. La diagonal queda intacta para toda escala.

## 4. Raíces comunes

Sea $G\in\mathbb Z[X]\setminus\{0\}$, de grado $k\le k_0$ y altura $\le n^L$ con $k_0,L$ fijos. Puede depender de todas las clases, pero es uno para todos los $r\in C$ y $G(b_r)=0\bmod r$. Para $\Delta\ne0$, $D_0=q^2-p^2$, $A_0=p^2q^2$, se tiene $r\nmid D_0 A_0$ y $\Delta=D_0/A_0\bmod r$. Para cada entero $0<|t|\le R$ y cada $x\in X_{pq}$, todo $r$ que contribuya a $H_r(t\bmod r)$ en esa pareja y posición satisface
$$
 r\mid D_0^k G(x+tA_0/D_0).
$$
Este entero tiene altura polinómica uniforme. Si es distinto de cero, hay $O_{k_0,L,u}(1)$ posibles $r$, incluidos los que dividen el contenido. Si se anula, $k\ge1$. Como $\gcd(A_0,D_0)=1$, el denominador reducido es $|D_0|/\gcd(D_0,t)$. Al despejar el término principal de $G$ en la evaluación con denominadores eliminados, dicho denominador divide el coeficiente principal $l$. Así $|D_0|\mid lt$.

Para cada $t$ hay a lo sumo $2\tau(|lt|)^2$ parejas excepcionales, pues $|q-p|$ y $p+q$ son divisores y basta elegir el signo. La cota es $n^{o(1)}$ uniformemente. Para cada $\epsilon>0$, $(j+1)p^{-\epsilon j}\le1$ si $p\ge2^{1/\epsilon}$ y tiene supremo finito en $j$ para cada primo restante. En tales parejas cobrar todos los $x,r$ cuesta $O(n^{1-2u+c+o(1)})=o(n)$ por $t$. Las demás cuestan $O(M)$. Sumar con $25/t^2$ da $O(n)$ sin recorte para la parte no nula.

En la diagonal, $D_C(x)=O(1)$ si $G(x)\ne0$ por el mismo presupuesto de factores. Los a lo sumo $k_0$ puntos restantes tienen masa de cruces $\le k_0|A||B|=o(n)$. La mitad inferior queda en grados acotados, aun redondeando el último átomo, y $J(E)\ll n$. Esto prueba la versión restringida de (16). Un polinomio constante no nulo solo permite $O(1)$ primos en $C$, incompatible eventualmente con $s_C\ge c_0$. Un polinomio distinto por primo no daría el entero común de la prueba.

## 5. Elección después de ver todos los menús

Fijo antes del sorteo las familias disjuntas $A_0,B_0,C_0$ en los rangos de §1 y el orden de $C_0$. Para cada $r\in C_0$ y cada $z\bmod r$, supongo casi seguramente
$$
 \Pr(z\in\mathcal M_r\mid \text{menús anteriores})\le n^\kappa/r,
 \qquad 0\le\kappa<c-2\delta.
$$
No se exige independencia entre los menús ni un tope determinista de tamaño. Tras el sorteo se permiten todas las subfamilias de las tres familias iniciales, todas las clases de $A,B$ y cualquier clase ofrecida por cada $r\in C$ retenido. Un menú vacío impide retener ese primo. Si todos son no vacíos se permite retener $C_0$ entero. Para (8)–(9) no se necesitan cotas inferiores de masa. Para deducir pérdida lineal se vuelven a imponer.

Fijo $\epsilon>0$ con $2\epsilon<c-2\delta-\kappa$, $3\epsilon<d-2\delta$. Escribo $\eta=n^{-\epsilon}$, $L=n^\delta$. Para una asignación fija de las dos primeras familias, $Y(z)=(r/n)F_{r,t}(z)$, con media $m_r=M_r/n=O(1)$. Por unicidad de la solución por pareja y residuo, $0\le Y\le L$. Sea $Z_{r,t}$ el máximo de $|Y-m_r|$ en el menú, cero si está vacío. El cuadrado de este máximo se acota por la suma de cuadrados sobre el menú. Por (7), Cauchy condicional y (2),
$$
 \mathbb E[Z_{r,t}\mid\text{pasado}]
 \ll (n^\kappa/r)^{1/2}\,(r/n)PQ\log(2n)
 \ll n^{(\kappa-c+2\delta)/2}\log(2n)=o(\eta).
$$
Este mayorante es determinista y uniforme. Con $\lambda=n^{d-\delta}/2$ se tiene $0\le\lambda Z_{r,t}/r\le1$. Usar $e^x\le1+2x$ en ese intervalo da para el momento exponencial condicional el mayorante $\exp((2\lambda/r)o(\eta))$. Iterar, usar $\sum_{r\in C_0}1/r=O(1)$ y aplicar Markov a $\sum_{C_0} Z_{r,t}/r>\eta$ da (10), con probabilidad $\le\exp(-\Omega(n^{d-\delta-\epsilon}))$.

**Cómo hacer simultánea esta cota.** La palabra de §5.2 se construye antes de los menús. Para la asignación fija se extrae cada pareja etiquetada con sus dos clases con probabilidad $1/(pq)$. El símbolo vacío completa la ley, pues $s_A s_B\le(\log(v/u)+o(1))^2<1$. Una muestra sirve para todas las consultas $(r,t,z)$, $r\in C_0$, $|t|\le R$, $z\bmod r$. La observación vale cero para el vacío y $\Delta=0$, y en los demás casos vale $pqr/n$ si hay una solución y cero si no. Está en $[0,L]$ y su media es $Y(z)$.

Para $V\in[0,L]$ de media $y$ y $|s|\le1/2$, la cuerda de la exponencial da
$$
 \mathbb E\exp(s(V-y)/L)
 \le e^{-sy/L}(1+(y/L)(e^s-1))\le\exp(ys^2/L).
$$
La última desigualdad se deduce de la serie en $s$. Para $k$ muestras independientes, usando $s=\pm\eta/2$, la probabilidad de error $>\eta(1+y)$ es $\le2\exp(-k\eta^2/(4L))$. Con $k=\lceil100L\eta^{-2}\log(2n)\rceil$ se puede unir sobre las $O(n^3)$ consultas. Existe una palabra válida para cada asignación. El alfabeto, que incluye los representantes de las clases, tiene tamaño polinómico.

Elijo una asignación representativa por palabra válida. Solo hay $\exp(O(n^{\delta+2\epsilon}\log^2(2n)))$ representantes. Puedo unir (10) sobre ellos y todos los $t$, conservando el orden del exponente, porque $\delta+2\epsilon<d-\delta-\epsilon$. Para dos asignaciones con la misma palabra y $\eta\le1/2$,
$$
 |Y-Y'|\le\eta(2+Y+Y')\le\eta(2+2Y'+|Y-Y'|),
 \qquad |Y-Y'|\le4\eta(1+Y').
$$
Promediar en $z$ da la misma cota para $m_r,m'_r$. Tomando máximos sobre **el mismo** menú,
$$
 Z_{r,t}\le(1+4\eta) Z'_{r,t}+8\eta(1+m'_r).
$$
Al sumar en $C_0$ con pesos $1/r$ y multiplicar por $n$ queda un error $O(n\eta)$ para cualquier selección posterior en $C$, aun si $C$ se decide al final. El cambio de $M_r$ a $M$ cuesta a lo sumo $n^{-d}\sum_r(M-M_r)=O(n^{1-d})$. Queda
$$
 \sum_{r\in C}|H_r(t\bmod r)-M/r|\ll n^{1-\epsilon}
$$
simultáneamente para cada entero $|t|\le R$.

Con $t=0$ se obtiene $J(1)=M s_C+O(n^{1-\epsilon})$, al reponer a lo sumo $O(PQ)$ ternas degeneradas. Para $S(1)$ se usan solo los representantes $2|t|<r$. Sumar el error de cada $t$ con $O((1+t^2)^{-1})$ y reponer las parejas degeneradas da
$$
 S(1)=M\sum_{r\in C}1/h_r+\sum_{r\in C}(M-M_r)+O(n^{1-\epsilon}).
$$
Este argumento acota la corrección del núcleo por $O(n)$. Para absorberla en el error de potencia haría falta otra cota. La positividad da (16) para toda máscara común, incluso posterior. En el ejemplo $a=0{,}3693$, $b=d=0{,}3696$, $c=0{,}370$, $\kappa=0{,}15$, $\epsilon=0{,}0004$ satisfacen estrictamente las dos condiciones. El suceso obtenido solo controla las elecciones admitidas en los menús.

## 6. Dos límites comprobables

**El extremo efectivo en §5.3.** Sean las tres franjas completas de anchura fija positiva y sean $a,b$ los extremos derechos de las dos primeras. Entonces $|A||B|=n^{a+b+o(1)}$. Para cada $\gamma>0$ fijo suficientemente pequeño, el intervalo final de anchura $\gamma$ de la primera franja tiene masa recíproca separada de cero y por tanto $\gg_\gamma n^{a-\gamma}$ primos. Igual para la segunda. Esto justifica el exponente con el límite en $\gamma$ al final.

Si $1-a-b<\kappa<d$, en menús uniformes independientes de tamaño $\lfloor n^\kappa\rfloor$ la disponibilidad de la clase de uno en $C$ tiene media $\lfloor n^\kappa\rfloor s_C$ y varianza no mayor. La desigualdad de Chebyshev da $D_C(1)\asymp n^\kappa$ con alta probabilidad al elegir esa clase siempre que sea posible. Con todas las clases de $A,B$ por uno, ese punto aporta $n^{a+b+\kappa+o(1)}$ a $J(1)$. Se supera el orden lineal. Por otro lado, la masa de cruces con grado de $C$ al menos $D_C(1)$ es $\le |A||B||C|/D_C(1)\ll n^{1+\delta-\kappa}=o(n)$ porque $1-a-b=c-\delta>\delta$. La mitad inferior descarta el pico. En el ejemplo el extremo de esta obstrucción es $0{,}2611$, con desigualdad estricta.

La interpretación de $a,b$ como **meras cotas** dejaría un paso falso en la cuenta de cardinales. Manteniendo las franjas del ejemplo, se pueden declarar las cotas holgadas $a=b=0{,}370$ y tomar $\kappa=0{,}2605$. Se cumple $1-a-b<\kappa$, pero el aporte real del punto es $n^{0{,}3693+0{,}3696+0{,}2605+o(1)}=n^{0{,}9994+o(1)}$. Este ejemplo invalida la cuenta con cotas holgadas. No prueba (9) en ese régimen.

**Márgenes uniformes sin (7).** En las tres franjas completas del ejemplo, sea $X$ uniforme en $I$. Para cada $r$, dése la clase de $X$ como única oferta si $X\le N_r=r\lfloor n/r\rfloor$. En otro caso sortéese una clase uniforme. Cada oferta individual es uniforme porque el prefijo contiene períodos completos. En el suceso $X\le\min_r N_r$, de probabilidad $\min_r N_r/n\ge1-R/n$, todas las ofertas son las de un mismo $X$. Tras observarlas, tres primos cualesquiera de $C$ determinan ese $X$ en $I$ por unicidad triple. Se pueden elegir todas las clases de $A,B$ por dicho punto. Así $J(1)\ge|A||B||C|\gg n^{3u}$ con alta probabilidad. El recorte excluye ese punto y el resto de la diagonal vale cero en este suceso.

Incluso las ofertas unitarias uniformes pueden, pues, destruir (9) si solo se controla cada marginal. En (7) con $\kappa=0$ y menús unitarios, la cota condicional $1/r$ fuerza la distribución condicional uniforme. Con ella la probabilidad de que tres clases dadas por el sorteo tengan un punto común sería $n/(r_1r_2r_3)=o(1)$. Ese es el primer paso que falla al sustituir la hipótesis por la marginal.

## 7. Observación adicional del revisor, pendiente de otra revisión

Hay una mejora logarítmica al promediar el mayorante de las frecuencias. Mantengo los parámetros de §§1–5 del autor y las mismas familias iniciales. Propongo que, para $1\le B_n\le \log n$, bajo la condición
$$
 \Pr(z\in\mathcal M_r\mid\text{menús anteriores})
 \le B_n^2 n^{c-2\delta}/r,
$$
se cumplen las fórmulas (8)–(9) con error $O(n B_n/\log n)$ y probabilidad de fallo $\le\exp(-\Omega(n^{d-\delta}B_n/\log n))$. Se conserva toda la simultaneidad de §5. En particular $B_n=1$ incluye el extremo $\kappa=c-2\delta$ con error $o(n)$. Para $B_n=\log n$ solo se deduce $S(1),J(1)=O(n)$.

En efecto, para cada proyección sea $U_j$ la suma de $1/(2\|jh/r\|)$ sobre los pasos de todas las parejas no degeneradas, con multiplicidad. El argumento de §3 da $\max_{j\ne0} U_j\ll PQ\log n$. Pero para cada pareja el paso es invertible y sumar en $j$ recorre la malla exactamente una vez. Por Chebyshev en **ambas** familias,
$$
 \sum_{j\ne0} U_j\ll |A||B|\,r\log r\ll PQ\,r/\log n.
$$
Así, por Parseval,
$$
 \sum_\ell |f(\ell)-M_r/r|^2
 \le r^{-1}(\max U_j)\sum_{j\ne0}U_j\ll (PQ)^2.
$$
También se puede sustituir el mayorante de (6) por $O((PQR/\log n)^2)$ al sumar las normas. Esto sigue sin aislar el multiplicador uno.

Para $F_{r,t}$ la nueva cota da un mayorante condicional determinista
$$
 \mathbb E[Z_{r,t}\mid\text{pasado}]
 \ll B_n n^{(c-2\delta)/2}\,\sqrt r\,PQ/n=B_n\sqrt{r/R}.
$$
Su suma con pesos $1/r$ es $\le K B_n/\log n$ para una constante fija $K>0$. En efecto, por Chebyshev en bloques $(Y/2,Y]$ que tocan $C_0$ se obtiene $\sum_{r\in C_0}r^{-1/2}\ll\sum_{Y=R,R/2,\ldots}\sqrt Y/\log n\ll\sqrt R/\log n$, pues $Y\ge n^d$ en los bloques usados.

Con $\lambda=n^{d-\delta}/2$ el argumento exponencial acota la probabilidad de superar $4K B_n/\log n$ en $\sum_{C_0} Z_{r,t}/r$ por $\exp(-2K\lambda B_n/\log n)$. Para las palabras basta $\eta=1/\log n$, $k=O(n^\delta\log^3 n)$. El logaritmo del número de representantes y desplazamientos es $O(n^\delta\log^4 n)=o(n^{d-\delta}/\log n)$ por $2\delta<d$. Al transferir se añade $O(1/\log n)$ antes de multiplicar por $n$. Los errores $O(n^{1-d}+PQ)$ se absorben. Esto completa la propuesta. El argumento usa la distribución condicional de los menús y no se extiende a las elecciones libres.

## 8. Fuentes, controles y relevo

Reserva B-161 de `dictamen_marcas`, clave `51f7cfbbbb5568a29b0fcbed6638667a436d97f4c18676d377da54e6ceeb3957`. Base `9b2de07c2fda584fe8ca994e2bc68ebd0eee2c9c`, rama `r20/dictamen_marcas`, copia `fb4a7e1db7f6ce9c496a68561a2467f1d492a338`, versiones de estado, prioridades y catálogo `14/5/20`. Respecto de la base cambia solo el catálogo de reservas. Al inicio `main` coincidía con la copia. En el cotejo con `main` en `2f488f3cd8011d96ff601370e2b9669ce1c6c470` solo habían cambiado `README.md`, `LEANMARATHON.md` y `RONDA_20.md`. En un segundo cotejo con `54ad194789bbb0e32ec50f788822e68577b3e2a6`, versiones `16/5/21`, se habían integrado la decisión sobre B-159 y los relevos de B-162 y B-164. Verifiqué que permanecían idénticas la ficha, la reserva, el relevo de autor y las fuentes de B-161. Sin remoto.

Leí las tres entradas de la ficha. En [B-157](../../packets/marca_tercera/informe.md) contrasté en particular §6.1, §8 y [el alcance aprobado](../../packets/marca_tercera/alcance.md), junto con los apartados pertinentes del [dictamen anterior](../marca_tercera/informe.md). En [B-150](../../packets/masafila/informe.md) y el [alcance de B-152](../../packets/estructura_filas/alcance.md) cotejé la distinción entre coste, masa y posiciones comunes. Revisé [B-102, §2](../../packets/distancia/informe.md#2-una-palabra-común-aproxima-los-excesos) sobre el muestreo y [ronda 3, §1](../../../concentracion/ronda3/alta.md#1-conclusiones) sobre los factores del polinomio por procedencia. No uso sus teoremas en la demostración. Las entradas de primos se derivan en §1 de este dictamen. No consulté fuentes externas. El examen del diario, los intentos y los antecedentes colindantes fue selectivo. De B-79 y B-80 solo cotejé las huellas citadas por el autor. No dictamino la comparación de §§6–7 ni sus resultados. No ejecuté Lean ni la verificación global.

Huellas SHA-256 de las fuentes, evidencias y control propio desde la raíz de la copia.

~~~text
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
4aeccb460991dceec8807a7b486055aa91575706ec61b39b33182745523a6dc2  research/packets/marcas_exactas/verificar.py
35ae4efca4d684e9f5644e1c26f52927c6ba43a16d8b319c116a5c9b2d17ee77  research/packets/marcas_exactas/gate0_receipt.json
700b887eebbe497b6aa5711ff44c96d4c62774f61aa9f11472fb714992796107  research/packets/marca_tercera/informe.md
dde96d494b4e78dbf9cbef7e32d032c216faffb64bd5803436c838e291e0a404  research/packets/marca_tercera/verificar.py
9aa815d32e0ccfb3a81dad7f61f73ec3e4759ea5d19f7684c54f28cce9953df5  research/packets/marca_tercera/gate0_receipt.json
82d07802d2bfb609b05f80819b0afcca72ef0c7242ac8a50e9afcbae790f82be  research/packets/marca_tercera/alcance.md
066fdac9c960efbcaa5317b3a50ddb3225ee03f0f1c9e02ddc2fd537212d5ecc  research/reviews/marca_tercera/informe.md
8358e70619872ea2e42d712758a39d9c2eb7a800c0af3c3037f1c4de678680ce  research/reviews/marca_tercera/control.py
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
cc4d876560bb3e234d03a1f239bcbf096d8a9da3354f2cdefa0b90e1529309ad  research/packets/masafila/informe.md
1e71ebb4d32dbf792c3c6084d75ff6190155eaffcb32727ca20512bb06506651  concentracion/ronda3/alta.md
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
7d61644c75c76bca6f7ab2fd2d98bd579fe18be19ae90be75843a1d5e354243c  research/reviews/marcas_exactas/control.py
~~~

Con Python 3.12.14 ejecuté cada pareja de comandos con y sin `-O`. Los ordinarios terminaron con código 0 y los negativos con código 10, con idénticas salidas en ambos modos. Los 199 bytes ordinarios del autor tienen SHA-256 `be96b5db3518a4794d3b26c2c80da3e4772d731412543eda898c65b3f7959276`, coincidente con su [recibo](../../packets/marcas_exactas/gate0_receipt.json). También coincide el recibo de B-157.

~~~text
python3 -O -B research/packets/marca_tercera/verificar.py
CONTROL_OK raíces=27954 frecuencias=26320 perfiles=770 cajas=107800 índices=37884 marcas=165 recíprocos=90784 arcos=266088 múltiples=1352 cribas=30 modelo=2129 intercambios=35400
python3 -O -B research/packets/marca_tercera/verificar.py --self-test
VIOLATION: sustitución por indicador 41 43 x 1763 marca 1 aciertos 3
python3 -O -B research/reviews/marca_tercera/control.py
CONTROL_OK libres=1710 cajas=1724370 concordancias=6930 ternas_repetidas=11 perfiles=260 fases=4716 recortes=4680 múltiples=172 vacíos=3312 muestras=18545
python3 -O -B research/reviews/marca_tercera/control.py --self-test
VIOLATION: independencia casos=1518 izquierda=6 derecha=6 ambos=6
python3 -O -B research/packets/marcas_exactas/verificar.py
CONTROL_OK cocientes=2377 núcleos=4854 proyecciones=17712 raíces=16728 medianas_fraccionarias=16 momentos=144 menús=7968 listas_no_vacías=110 evitaciones=237816 transiciones=1292 múltiples=1228
python3 -O -B research/packets/marcas_exactas/verificar.py --self-test
VIOLATION: diagonal sin recorte 8 recortada 0
python3 -O -B research/reviews/marcas_exactas/control.py
CONTROL_OK centros=328 cortos=16 décimos=16 omitidos=34 intervalos=824190 proyecciones=750 escalas=150 evaluaciones=20992 ceros=3936 umbrales=160 fracciones=31 positivas=4 desempates=34 cortes=72 consultas=67599 leyes=4350
python3 -O -B research/reviews/marcas_exactas/control.py --self-test
VIOLATION: márgenes tratados como independientes mínimo 328/349 supuesto máximo 349/10373
~~~

El [control independiente](control.py) usa aritmética entera e intervalos racionales para $\pi$ por la identidad de Machin y para los senos por sumas alternas. Acota los cuadrados de Fourier por autocorrelación y verifica la suma de mayorantes, la masa, los intervalos cíclicos, las dos orientaciones y diez escalas comunes. Toma $A=(5,13,29)$, $B=(7,17)$ y $C=(11,23,41)$, con degeneraciones de ambos signos. Comprueba los dos órdenes de desempate, las ternas cerca de $5\cdot7\cdot11=385$, las raíces racionales y una misma palabra para las 29 clases de la fila variable. Contrasta dos leyes con inclusión $1/r$, una unitaria y otra con menú completo o vacío. En 34 casos de desempate las cotas certifican valores de $S$ distintos. El control negativo aplica indebidamente la independencia al ejemplo de márgenes uniformes de §6. Los experimentos contrastan identidades y casos de frontera en tamaños pequeños, sin pretender verificar las estimaciones asintóticas.

Pasaron `git diff --check` y el cotejo de espacios para cada archivo nuevo con `git diff --check --no-index`. En la copia asignada, `python3 tools/check_public.py` dio «1605 archivos, 314 módulos, 152 lemas y objetivos, 22 investigaciones y 4 reservas. Control local OK.» Solo entrego este dictamen y `control.py`, sin modificar la fuente revisada. La integración y la decisión sobre el estado corresponden al orquestador.

**Siguiente ensayo.** Para clases libres y $t=1$ estudiar $\sum_r\max_z F_{r,1}(z)$, con un único $z$ por $r$. Para $x\in X_{pq}$, el racional $x+p^2q^2/(q^2-p^2)$ tiene denominador reducido $|q^2-p^2|$. La igualdad de dos de estos racionales fuerza el mismo denominador y deja $n^{o(1)}$ posibilidades de pareja por el argumento de divisores de §4. La dificultad es contar coincidencias **solo módulo $r$** de racionales distintos, acumuladas en la clase óptima de cada primo. Aun una cota lineal para ese desplazamiento dejaría la diagonal con mediana y los demás desplazamientos de (5).
