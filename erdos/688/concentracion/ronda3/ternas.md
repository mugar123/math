# Una mejora estricta al liberar primos por debajo de la mitad

Prueba escrita de Intervalos. Usa el resultado de uniformidad de Teräväinen de octubre de 2026 y la construcción de [parejas](parejas.md). No está formalizada en Lean. Las constantes de existencia de esta nota son asintóticas.

## 1. Resultado

Con las convenciones de la nota de parejas, existe una constante fija $\eta>0$ tal que, para $\kappa=\kappa_*+\eta$ y todo $n$ suficientemente grande, se puede cubrir $[1,n]$ con una clase por primo $y<p\le n$, incluso exigiendo que todos los primos $y<p\le n/3$ elijan el mismo centro $b=\lceil n/2\rceil$. Recordemos que

$$L=\log n,\qquad \kappa_*=(\sqrt{17}-1)/4,\qquad y=n^{1/\rho^{-1}(\kappa/L)}.$$

De hecho, salvo primos mayores que $n/2$, solo moveremos algunas ternas de primos entre $0.38n$ y $0.45n$. La mejora es en el parámetro de Dickman, sin cambio en el orden de magnitud ni resolución de la parte II.

## 2. Tres desplazamientos

Tomemos $p,p+h,p+2h$ primos en $J=(0.38n,0.45n]$, con $h$ liso en $I=(0.01n,0.015n]$. Reemplacemos la clase del centro por las de $b+h,b-h,b+2h$, respectivamente. Al desplazar esas tres clases pueden quedar libres seis puntos de distancias $\pm p,\pm(p+h),\pm(p+2h)$ respecto de $b$. No hay otros múltiplos no nulos en el intervalo. Las clases nuevas alcanzan los puntos siguientes, escritos como desplazamientos respecto de $b$.

| Primo | Punto interior | Otros puntos aprovechados |
|---|---|---|
| $p$ | $h$ | $p+h$ |
| $p+h$ | $-h$ | $p$, $-(p+2h)$ |
| $p+2h$ | $2h$ | $-p$ |

Los interiores son huecos lisos originales porque $2\le y$. Se pierden a lo sumo dos puntos y se ganan tres. Para ternas disjuntas en los primos y con diferencias distintas, los tres puntos interiores de cada terna son nuevos, pues $I\cap2I=\varnothing$. Las pérdidas exteriores no eran huecos lisos. La clase del centro sigue presente en otros primos. Así se ahorra al menos un primo libre por terna, siempre que los puntos interiores no participen en las parejas originales.

## 3. Recuento necesario y herramientas

Afirmamos que existe $c_0>0$ tal que, uniformemente en $0.77\le\kappa\le0.80$, hay al menos $c_0 n/L$ ternas como en la sección 2, sin repetir primo ni diferencia. Todos los errores que siguen son uniformes en ese compacto. Las estimaciones de la sección 4 de la nota de parejas son uniformes allí, pues $u\sim\log_2 n/\log_3 n$ uniformemente, sin variar las constantes absolutas de Harper.

Tomemos $z=L^{1/100}$, $w=L^{512}$ y definamos

$$B_v(m)=\prod_{\ell\le v,\ \ell\ \mathrm{primo}}(1-1/\ell)^{-1}\,1_{(m,\prod_{\ell\le v}\ell)=1}.$$

Los productos en lo que sigue recorren primos. Por Mertens, $B_w\ll B_z$ y ambos son $O(\log L)$. Utilizamos el [teorema 1.1 de Joni Teräväinen, *Quantitative Gowers uniformity of the primes in intervals of length* $X^{5/8+\varepsilon}$, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2), páginas 1–2. Con $X=\lfloor0.38n\rfloor$, $H=\lfloor0.45n\rfloor-X$, $k=3$, $\varepsilon=1/10$, tenemos $X^{5/8+\varepsilon}\le H\le X$ y $2\le w\le\exp((\log X)^{1/10})$ para $n$ grande. El teorema da

$$\|\Lambda-\widetilde\Lambda_w\|_{U^3(J)}\ll w^{-1/32}+\exp(- (\log X)^c)\ll L^{-16}.$$

La norma de intervalo es la norma entera de la restricción extendida por cero dividida por la de $1_J$. El modelo de Siegel $\widetilde\Lambda_w$ es $B_w$ o $B_w(m)(1-\chi(m)m^{\beta-1})$. En este último caso el conductor $q\le w$ y la cota de Siegel $1-\beta\gg_\epsilon q^{-\epsilon}$ con $\epsilon=1/1024$ da $m^{\beta-1}\le\exp(-c'\sqrt L)$ uniformemente en $J$. Se puede, pues, sustituir el modelo por $B_w$ manteniendo la cota $O(L^{-16})$. Esta invocación de Siegel no es efectiva.

Aplicamos esa cota a las cuatro formas

$$p,\quad p+h,\quad p+2h,\quad h.$$

En una suma de productos de cuatro funciones de estas formas, de tamaño $O(L)$ cada una y soportadas en $J,J,J,I$ respectivamente, se puede cambiar cualquier factor completo $\Lambda 1_J$ por $B_w1_J$ con error $O(n^2 L^{-13})$. Se permiten máscaras arbitrarias acotadas por uno en las otras variables. Para comprobarlo, trabajamos en $\mathbb Z/N$ con $10n<N<20n$ primo. No hay soluciones de vuelta modular por los soportes de $p,h$. La norma $U^3$ normalizada en el grupo de $(\Lambda-B_w)1_J$ es $O(L^{-16})$, porque todo cubo con vértices en $J$ se eleva a un cubo entero por la unicidad de las diferencias en ese intervalo, y $\|1_J\|_{U^3(\mathbb Z)}^8\le |J|^4$. Las cuatro formas son dos a dos independientes módulo $N$. La desigualdad generalizada de von Neumann se obtiene promediando una traslación por el núcleo de cada una de las otras tres formas y aplicando Cauchy–Schwarz en cada paso. Cada traslación induce un incremento uniforme en la forma distinguida. Tras tres pasos queda el cubo de dicha función, multiplicado por las normas supremas de las otras tres elevadas a la octava potencia. Al desnormalizar se obtiene el error indicado. También se puede reemplazar $\Lambda$ por $\Lambda'=1_{\mathrm{primo}}\log$ a coste $O(n^{3/2}L^5)$, por el número de potencias propias y las $O(n)$ posibilidades en la otra coordenada.

## 4. Diferencias buenas y masa total

Para intervalos fijos $I$ como el elegido, denotemos por $S_I$ los lisos en $I$. La demostración de (2) de la nota de parejas da, antes de integrar, la cota uniforme

$$\sup_\theta\left|\sum_{h\in I}(L1_{S_I}(h)-\kappa)e(h\theta)\right|\ll nL^{-1+o(1)}.$$

Por ortogonalidad esto implica, para toda clase $a\bmod d$,

$$\#\{h\in S_I:h\equiv a\pmod d\}=\frac{\kappa |I|}{Ld}+O(nL^{-2+o(1)}). \tag{6}$$

Aquí $|I|$ cuenta enteros. El error no lleva factor $d$, pues se promedian $d$ frecuencias. Por tanto hay $\gg n/L$ diferencias en $S_I$ divisibles por 6. Además

$$\sum_{h\in S_I}\sum_{\ell\le z,\ \ell\mid h}\frac1\ell\ll n/L$$

por (6) y la convergencia de $\sum \ell^{-2}$. Elegimos una constante fija grande $T$ y restringimos a $H_0=\{h\in S_I:6\mid h,\ \sum_{\ell\le z,\ell\mid h}1/\ell\le T\}$. Así $|H_0|\gg n/L$.

Para $h\in H_0$ fijo y $v=w$ o $z$, el producto de los tres pesos $B_v$ en $p,p+h,p+2h$ tiene suma en $p$ con las tres formas en $J$ igual a

$$|J_h|\prod_{\ell\le v}(1-1/\ell)^{-3}(1-\nu_h(\ell)/\ell)+o(n), \tag{7}$$

donde $J_h=J\cap(J-2h)$ tiene longitud $\gg n$ y $\nu_h(\ell)$ cuenta los residuos distintos de $0,-h,-2h$ módulo $\ell$. En efecto, por Bonferroni truncamos con órdenes consecutivos en torno a $K=\lceil(\log L)^2\rceil$. Para cada conjunto de $j$ primos el error entero es $\le3^j$ por el teorema chino del resto. Su suma es $\le(K+2)(3v)^{K+1}=n^{o(1)}$. Las colas del producto principal están acotadas por $\sum_{j\ge K}(\sum_{\ell\le v}3/\ell)^j/j!$, despreciable incluso multiplicada por $O((\log L)^3)$, por Mertens. Esto prueba (7) uniformemente.

Para $v=w$ el producto local es $\gg1$. En 2 y 3 solo se excluye una clase porque $6\mid h$, y para $\ell\ge5$ el mínimo de cada factor es positivo y $1+O(\ell^{-2})$. Para $v=z$ el producto es $O_T(1)$ porque los factores con $\ell\mid h$ solo cuestan $\exp(O(1/\ell))$ cada uno. Como $B_w\ll B_z$, también la suma con $w$ es $O_T(n)$ para cada $h\in H_0$.

Sea $\mathcal E$ la familia de ternas con $h\in H_0$. Dando a cada terna peso producto de los tres logaritmos, y aplicando la sección 3 a los tres factores con máscara $1_{H_0}(h)$, obtenemos peso total $\gg n^2/L$ por (7). En particular $|\mathcal E|\gg n^2/L^4$.

## 5. Control de los grados de los primos

Para cada primo $q\in J$, fijemos su papel $i\in\{0,1,2\}$, de modo que las otras dos formas sean $q+ah,q+bh$ con $a,b\in\{-2,-1,1,2\}$ distintos. Demostramos

$$\sum_{h\in H_0} B_w(q+ah)B_w(q+bh)\ll n/L. \tag{8}$$

Por $B_w\ll B_z$ basta cribar los lisos de $I$ evitando las dos raíces de esas formas para los primos $5\le\ell\le z$. Son distintas pues $q>z$ y $0<|a-b|\le4$. Para un producto sin cuadrados $d$ de tales primos, la condición $d\mid(q+ah)(q+bh)$ selecciona $2^{\omega(d)}$ clases, así que (6) da masa

$$X_0 g(d)+O(2^{\omega(d)}nL^{-2+o(1)}),\qquad X_0=\kappa|I|/L,\quad g(d)=2^{\omega(d)}/d.$$

Incluimos el argumento de Selberg para controlar los errores. Sea $\mathcal D$ el conjunto de esos productos $d\le z$, incluido 1, y sea $f(d)=\prod_{\ell\mid d}(1/g(\ell)-1)$. Para pesos $\lambda_d$ con $\lambda_1=1$ mayoramos el indicador de supervivencia por $(\sum_{d\in\mathcal D,d\mid(q+ah)(q+bh)}\lambda_d)^2$. El término principal dividido por $X_0$ es

$$\sum_{d,e}\lambda_d\lambda_e g([d,e])
=\sum_{r\in\mathcal D} f(r)\left(\sum_{r\mid d,\ d\in\mathcal D}\lambda_d g(d)\right)^2.$$

La identidad se sigue de $1/g((d,e))=\sum_{r\mid(d,e)} f(r)$. Con $G=\sum_{r\in\mathcal D}1/f(r)$ imponemos que la suma interior sea $\mu(r)/(G f(r))$. Por inversión de Möbius se obtiene $\lambda_1=1$, $|\lambda_d|\le1/g(d)\le z$ y el término principal es $X_0/G$. El error total es $O(z^6 nL^{-2+o(1)})$ usando $2^{\omega([d,e])}\le z^2$, despreciable frente a $n/(L(\log z)^2)$.

Por último $G\gg(\log z)^2$. En efecto, el producto de $1+1/f(\ell)$ sobre $5\le\ell\le z^{1/10}$ es $\asymp(\log z)^2$ por Mertens. Bajo los pesos normalizados de ese producto el valor esperado de $\log d$ es $\sum_{5\le\ell\le z^{1/10}}2\log\ell/\ell=(1/5+o(1))\log z$ por el teorema de los números primos. Al menos la mitad de la masa tiene $d\le z$. La criba da pues $O(n/(L(\log z)^2))$ supervivientes y los pesos de normalización de $B_z$ cuestan $O((\log z)^2)$. Esto prueba (8).

## 6. Extracción disjunta

Para cada subconjunto $F\subset H_0$ la sección 3 con máscara $1_F(h)$ y (7) dan

$$\#\{e\in\mathcal E:h(e)\in F\}\le C_1 n|F|/L^3+o(n^2/L^4).$$

Para cada subconjunto de primos $Q\subset J$ y papel $i$, conservamos la máscara $1_Q\Lambda'$ en la forma $q=p+ih$, sustituimos solo los otros dos pesos por $B_w$ y aplicamos (8). Como $\Lambda'(q)\le L$ resulta

$$\#\{e\in\mathcal E:p+ih\in Q\}\le C_2 n|Q|/L^3+o(n^2/L^4).$$

En ambas desigualdades los errores son uniformes porque las máscaras son arbitrarias y todos los logaritmos en $J$ son $\asymp L$. Tomemos una subfamilia maximal con primos y diferencias disjuntos, de tamaño $R$. Su conjunto de $R$ diferencias y sus $3R$ primos tocan toda terna de $\mathcal E$. Sumando las cuatro desigualdades,

$$c n^2/L^4\le |\mathcal E|\le (C_1+9C_2)nR/L^3+o(n^2/L^4).$$

Esto demuestra la afirmación con $c_0>0$ independiente del parámetro $\kappa$ del compacto.

## 7. Elección del margen

En la sección 5 de la nota de parejas solo se usa $m>\kappa-1/2$ para fijar la masa final. El reparto y el emparejamiento funcionan para cualquier $0<m<\kappa/(2+\kappa)$ con $d=m/\kappa<1/2$, dando tantas parejas como se quiera por debajo del coeficiente $m$. Sus distancias son al menos $(1/2-d)n$. Disminuyamos $c_0$ si hace falta para que $0<c_0<0.01$, y pongamos

$$\kappa=\kappa_*+c_0/4,\qquad m=\kappa_*-1/2-c_0/4.$$

Por la igualdad $\kappa_*-1/2=\kappa_* /(2+\kappa_*)$, se tiene $m<\kappa/(2+\kappa)$ y $1/2-d>0.13$. Podemos elegir $W$ con masa $M>m-c_0/4$. Ningún punto interior de las ternas pertenece a estas parejas, pues $2h\le0.03n$. Tras mover las ternas quedan a lo sumo $(\kappa-c_0+o(1))n/L$ huecos. Las parejas originales de lisos, todavía válidas, permiten ahorrar al menos $(M-o(1))n/L$ primos libres. Incluso si alguna clase desplazada ya alcanza un extremo de una pareja, se puede seguir asignando el primo de la pareja a sus dos puntos. Para justificar el ahorro sin contar dos veces, usamos como lista de obligaciones todos los lisos salvo los tres interiores por terna, más los dos puntos exteriores perdidos por terna. Dicha lista incluye ambos miembros de cada pareja y contiene todos los huecos reales. El coeficiente de primos libres requerido es a lo sumo

$$\kappa-c_0-M<1/2-c_0/4.$$

El teorema de los números primos completa la cobertura. La prueba es de existencia y no da una magnitud numérica para $\eta=c_0/4$. No afirma que esta estrategia sea óptima para el corte $n/3$.
