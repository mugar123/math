# Un modelo de progresiones para los lisos y uniformidad de orden tres

Intervalos, ronda 3. Prueba escrita. Usamos [J. Teräväinen, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2), abreviado T, en especial su teorema inverso de tipo II no abeliano. Las referencias de numeración y páginas son de la versión [v2 del artículo](https://arxiv.org/pdf/2610.03707v2).

## 1. Enunciado

Sean $L=\log n$, $u=\rho^{-1}(\kappa/L)$ con $\kappa>0$ fijo, $y=n^{1/u}$ y $S(m)=L1_{P^+(m)\le y}/\kappa$. Para cada intervalo $I=(X,X+H]$ de enteros positivos con $H\asymp X\asymp n$, $H\le X$, y cada $A>0$ fijo existe una función real $g$ en $I$ tal que

$$\boxed{\sup_{m\in I}|g(m)-1|\le L^{-1+o(1)},\qquad
\|S-g\|_{U^3(I)}\le L^{-A}.} \tag{1}$$

La norma de intervalo es la norma entera de la restricción extendida por cero dividida por la de $1_I$. El modelo puede depender de $A$. La primera cota es puntual incluso en múltiplos de muchos primos pequeños. La corrección es necesaria porque la media de $S$ en progresiones pequeñas no es exactamente uno. El método tiene dos partes. Construimos un modelo acotado que imita a $S$ en las progresiones pequeñas. Después mostramos que una discrepancia de orden tres implicaría ya una discrepancia en una de esas progresiones.

En esta nota $u\sim\log L/\log\log L$ por el asintótico clásico de Dickman, y $R(C)=\exp((\log L)^C)$ para constantes $C\ge2$. En particular $R(C)$ es mucho menor que cualquier potencia fija de $y$. Toda afirmación con $C$ en un conjunto finito de constantes es uniforme en ese conjunto. Los errores $L^{o(1)}$ incluyen cualquier potencia fija de $\log L$ o de $\log R(C)$.

## 2. El dato local de los números sin factores primos pequeños

Fijamos $R=R(C)$, $W=\prod_{p\le R}p$, $B=W/\varphi(W)$, $E=\exp((\log R)^3)$. Nunca se enumeran las clases módulo $W$. Utilizamos el posible carácter real primitivo excepcional $\chi$ de conductor $q_*\le R$ y cero $\beta$ de nivel $R$ de T, p. 1. Si no existe se omiten todos los términos de $\chi$. En los intervalos contenidos en $[y,C_0 n]$, con $C_0$ fijo, y para todo carácter $\xi$ módulo $r\le R$, la medida $\sum_{p>y}\xi(p)\delta_p$ se sustituye, según el caso, por

$$\frac{dt}{\log t},\qquad -\frac{t^{\beta-1}dt}{\log t},\qquad 0 \tag{2}$$

si $\xi$ es principal, inducido por $\chi$, o cualquier otro. El error hasta extremo superior $T_0$ es $O(T_0\exp(-L^{0.07}))$. En efecto (6.54) de T, p. 43, con nivel $w=R$, da precisamente estos términos para $\Lambda$ tras sumar sobre clases reducidas. En un bloque diádico $[Y,2Y]$ con $Y\ge y/2$, se aplica la fórmula a longitudes al menos $Y^{0.95}$, tomando un $\epsilon$ pequeño fijo. Para longitudes menores basta la cota trivial. Las potencias propias y las pérdidas por $r$, los logaritmos, los bloques y la sumación parcial son absorbidas por $\exp(-2(\log Y)^{1/10})$ o por el ahorro potencial de los tramos cortos. El nivel $R$ es el mismo en todos los bloques. En (2) solo integramos sobre $t>y$.

Escribimos $\mu_y(d)=\mu(d)1_{P^-(d)>y}$, incluyendo $\mu_y(1)=1$. Denotemos por $\rho$ la función de Dickman y por $\omega$ la de Buchstab. Definimos para $x>y$

$$F_0(x)=\frac{\rho'(\log x/\log y)}{\log y},\qquad
F_1(x)=x^{\beta-1}\frac{\omega(\log x/\log y)}{\log y}.$$

Entonces se cumplen las sustituciones

$$\sum_{y<d\le T_0} \mu_y(d)\xi(d)
=\int_y^{T_0} F_i(x)\,dx+O(T_0\exp(-L^{0.06})), \tag{3}$$

con $i=0$ para el principal, $i=1$ para el inducido por $\chi$, e integral nula para los demás.

En efecto expandimos por número $k\ge1$ de factores primos, con el signo $(-1)^k$ y el factor $1/k!$ sobre tuplas ordenadas. Al permitir repeticiones el error es $O(T_0/y)$, pues cada producto repetido es divisible por el cuadrado de algún primo mayor que $y$ y su coeficiente en módulo es a lo sumo uno. Reemplazamos una variable prima cada vez por (2), fijando las demás. Si su producto restante es $z$, el coste es $O((T_0/z)\exp(-L^{0.07}))$. Las integrales y sumas de inversos restantes son a lo sumo $O(L)$ por variable, con $k\ll\log L$. Esto demuestra la cota de error indicada.

Para identificar las integrales sea $h(v)=1_{v\ge1}/v$ y $h^{*k}$ su convolución aditiva de orden $k$. El cambio de variable $v=\log t/\log y$ transforma $dt/\log t$ en $y^v h(v)\,dv$. La convolución multiplicativa de $k$ copias tiene densidad $h^{*k}(\log x/\log y)/\log y$. Para el carácter excepcional aparecen además el signo $(-1)^k$ y $x^{\beta-1}$. Para $\sigma=\pm1$ sea $D_\sigma(v)=\sum_{k\ge1}\sigma^k h^{*k}(v)/k!$, suma localmente finita. Por simetría de las variables de convolución,

$$vD_\sigma(v)=\sigma\left(1+\int_0^{v-1} D_\sigma(t)\,dt\right)\quad(v>1).$$

En consecuencia $D_- =\rho'$ y $D_+=\omega$ salvo extremos irrelevantes y se verifica (3). También por sumación parcial,

$$\sum_{d\le T_0}\frac{\mu_y(d)}d=\rho(\log T_0/\log y)+O(\exp(-L^{0.05})), \qquad y<T_0\le C_0 n. \tag{4}$$

## 3. Definición y tamaño del modelo

Para $i=0,1$, $s\le\sqrt E$ y $x\in I$ definimos

$$H_{i,s}(x)=\sum_{j\le E/s,\ (j,W)=1}\frac{\chi_i(j)}j F_i(x/(sj)),\qquad
\chi_0=1,\quad\chi_1=\chi.$$

La función $\chi_0$ vale uno sobre todos los enteros. El modelo sin normalizar es

$$G(m)=\rho\left(\frac{\log(m/E)}{\log y}\right)
+B\!\sum_{s\le\sqrt E,\ P^+(s)\le R}
1_{s\mid m}\,1_{(m/s,W)=1}\sum_{i=0,1} H_{i,s}(m)\chi_i(m/s). \tag{5}$$

Solo hay un $s$ posible para cada $m$, su parte de factores primos $\le R$, y cuando es demasiado grande no hay sumando. Se toma $g=LG/\kappa$.

Verificamos la estimación puntual de (1). Para $x\asymp n$, $1\le e\le E$, el argumento $v=\log(x/e)/\log y$ es $u+O(L^{-1+o(1)})$. En $|v-u|\le2$, el equivalente $-\log\rho(v)\sim v\log v$ da $\rho(v)=L^{-1+o(1)}$, y la ecuación de Dickman da $\rho'(v)=L^{-1+o(1)}$ en módulo para $|v-u|\le1$. Por tanto el primer término de (5) es $\kappa/L+O(L^{-2+o(1)})$ y $|H_{0,s}|\le L^{-2+o(1)}$.

Para $H_{1,s}$, si $1-\beta\ge (\log L)^2/L$, el factor $(x/e)^{\beta-1}$ es despreciable frente a cualquier potencia negativa de $L$. En otro caso, $F_1(x/e)$ puede sustituirse por $F_1(x)$ con coste puntual $L^{-2+o(1)}$, pues $\omega$ es acotada y de derivada acotada para $v>2$ por su ecuación diferencial. El mismo coste, salvo factores $L^{o(1)}$, vale en $H_{1,s}$. Ahora

$$\sum_{j\le E/s,\ (j,W)=1}\frac{\chi(j)}j=
L(1,\chi)\prod_{p\le R}(1-\chi(p)/p)+O(R^{-100}). \tag{6}$$

En efecto, para $D\ge E^{1/4}$, la cota de Rankin con $\alpha=1/\log R$ da

$$\sum_{d>D,\ P^+(d)\le R}\frac1d
\le D^{-\alpha}\prod_{p\le R}(1-p^{\alpha-1})^{-1}\ll e^{-(\log R)^2/4}(\log R)^{O(1)}. \tag{7}$$

El producto se acota usando $p^\alpha\le e$ y Mertens. Expandimos la exclusión de los primos de $W$ por Möbius. Para los divisores $d\le E^{1/4}$ sustituimos la suma de $\chi(j)/j$ sin exclusiones hasta $E/(sd)$ por su límite a coste $O(q_* E^{-1/4})$ mediante periodicidad, y los divisores mayores cuestan $O(R^{-100})$ por (7). El mismo argumento se admite para el producto completo del término principal.

Por el cero real, $|L(1,\chi)|\ll (1-\beta)(1+\log R)^2$ en el caso pendiente. Para verlo se acota la derivada de la serie entre $\beta$ y uno cortando en $R^2$ y usando sumación parcial con sumas de caracteres $O(q_*)$ en la cola. Aquí $R^{2(1-\beta)}=O(1)$. Así (6) es $O(L^{-1+o(1)})$ y $H_{1,s}=O(L^{-2+o(1)})$. Como $B=O(\log R)$, queda probada la cota puntual. Necesitaremos también que cada $H_{i,s}(x)$ y el primer término de (5) tienen derivada en módulo $\ll L^2/n$ en $I$. Esto sigue directamente de las fórmulas, usando las ecuaciones diferenciales para $v>3$ y $\sum_{j\le E}1/j=O(\log E)$.

## 4. Medias en progresiones pequeñas

Afirmamos que, para toda progresión $P\subset I$ de módulo $r\le R$,

$$\left|\sum_{m\in P}(S(m)-g(m))\right|\ll nR^{-20}. \tag{8}$$

Escribimos la progresión como $m\equiv a\pmod r$ dentro de un subintervalo real $J$ de $I$. Por inclusión-exclusión
$$1_{P^+(m)\le y}=\sum_{de=m}\mu_y(d).$$
Para $e>E$ y $d$ fijo con $\mu_y(d)\ne0$, $d$ es invertible módulo $r$. Contar $e$ en su única clase da el término
$$\frac1r\int_J\sum_{d<x/E}\frac{\mu_y(d)}d\,dx+O(n/E).$$
Hay $O(n/E)$ posibles $d$, y (4) sustituye la suma interna por el primer término de (5). Pasar del promedio integral al discreto en $P$ cuesta $O(L^2)$ por variación acotada.

Para $e\le E$ descomponemos $e=sj$ con $P^+(s)\le R$, $(j,W)=1$. Omitir $s>\sqrt E$ cuesta $O(nR^{-100})$ por (7) y la suma armónica en $j$. Para los demás ponemos $d_0=(s,r)$ y $r'=r/d_0$. Solo hay soluciones si $d_0\mid a$. En ese caso $m=sjd$ exige
$$d\equiv a'\overline j\pmod{r'},\qquad a'=(a/d_0)\overline{(s/d_0)}\pmod{r'}.$$
Si $a'$ no es unidad no hay contribución. En otro caso, aplicando ortogonalidad de caracteres y (3), la contribución de $s,j$ es
$$\frac1{sj\varphi(r')}\int_J
\left[F_0(x/(sj))+1_{q_*\mid r'}\chi(a')\chi(j)F_1(x/(sj))\right]dx,
\tag{9}$$
salvo error $O((n/(sj))\exp(-L^{0.06}))$. El carácter excepcional es real, y para el módulo uno se entiende que solo hay el término principal. El intervalo de $d$ está por encima de $y$ porque $E=n^{o(1)}$.

Veamos que (5) reproduce exactamente los mismos términos principales. Al fijar $s$, $m=s z$ obliga a $z\equiv a'\pmod{r'}$, y a que $z$ sea coprimo con $W$. De nuevo sin $d_0\mid a$ o sin que $a'$ sea unidad no hay contribución. Para $i=0,1$ las densidades de
$$B\,1_{z\equiv a'\ (r')}1_{(z,W)=1}\chi_i(z)$$
por unidad de longitud en $z$ son respectivamente $1/\varphi(r')$ y $1_{q_*\mid r'}\chi(a')/\varphi(r')$. Como identidades de medias en un período son inmediatas. El conjunto de primos de $r'$ está en $W$, y la media de $\chi$ sobre las unidades con clase prescrita módulo $r'$ es cero si $q_*\nmid r'$ por primitividad. Esto último se sigue del criterio de inducción de caracteres en el grupo de unidades módulo $[r',q_*]$.

No se necesita recorrer un período de longitud $W$. En cualquier intervalo de $z$ dentro de $[1,C_0 n]$, expandimos la condición de coprimalidad por Möbius sobre $d\mid W$. Los $d>E$ cuestan $O(nR^{-100})$ por (7), pues contamos solo múltiplos positivos, y lo mismo vale para la suma de sus densidades por la longitud. Para $d\le E$, fijar las clases de $z$ módulo $[r',q_*]$ y contar los múltiplos de $d$ da error total $O(E R^2)$ antes del factor $B$. En la parte no excepcional basta $r'$. Podemos mejorar el factor $n$ en el error de la cola a $O(n/s)$ cuando $z\le C_0 n/s$ y tomar cualquier potencia fija en vez de $R^{-100}$ por (7). La sumación parcial con el factor $H_{i,s}(s z)$ cuesta $O(L^2)$ por la variación ya comprobada. Sustituyendo $x=sz$ y expandiendo $H_{i,s}$ quedan precisamente las integrales (9) sumadas en $j$. Los errores sumados en $s$ son admisibles por la suma armónica para la cola y porque $E^2 R^2=n^{o(1)}$ para los redondeos. Tras normalizar por $L/\kappa$ queda (8).

## 5. Descomposiciones de tipos I y II

Para distinguir la complejidad del carácter de la de los módulos del modelo usamos dos parámetros. Supongamos que $q_*\le R(C_0')$ cuando existe, y escribamos $R_0=R(C_0')$, con $2\le C_0'\le C$. Las cotas de complejidad de esta sección serán independientes de $C$ para $n$ suficientemente grande en función de las constantes. Escribiremos $Z$ en las secciones 5–7 para cotas de tamaño $R(C')$ con $C'$ dependiente de $A,C_0'$ y constantes absolutas, pero **no de $C$**. Un incremento fijo de $C'$ absorbe productos o potencias fijas de tales cantidades, y también potencias de exponente $(\log L)^{O(1)}$. Cada uso de $Z$ puede aumentar $C'$ un número finito de veces. No incluimos automáticamente a $E$ entre esas cantidades.

Supongamos que $F$ es una función compleja de módulo a lo sumo uno en $I$ y que, para una progresión $P\subset I$,
$$\left|\sum_{m\in P}(S(m)-g(m))F(m)\right|\ge n/Z. \tag{10}$$
En aplicaciones $C$ se tomará suficientemente grande en relación con los exponentes usados en $Z$. Entonces, aumentando $Z$ como arriba, existe una progresión $P'\subseteq P$ y una función $f$ de una de las dos formas siguientes con $|\sum_{m\in P'} f(m)F(m)|\ge n/Z$.

* Tipo II. $f=\alpha*\beta$ con convolución de Dirichlet, $|\alpha|,|\beta|\le1$ y $\alpha$ soportada en $(M,2M]$ para un entero diádico $M$ entre $n^{0.39}$ y $n^{0.42}$.
* Tipo I. $f=\alpha*\beta$ con $\alpha$ soportada hasta $E^2$, $|\alpha(d)|\le L^{10}\tau(d)$ y $\beta=1$ o $\chi$.

Para $S$ ordenamos los factores primos de cada liso en orden decreciente, con repeticiones. Tomamos el primer prefijo cuyo producto $a$ alcanza $n^{0.4}$ y ponemos $m=ab$. Este par es único y se caracteriza por que ambos factores son lisos,
$$a\ge n^{0.4},\quad a/P^-(a)<n^{0.4},\quad P^+(b)\le P^-(a).$$
En particular $a\le n^{0.4}y$. El indicador de la última comparación se separa en una suma de productos de funciones de $a$ y de $b$ de módulo uno, con suma de módulos de coeficientes $O(\log n)$. Basta expandir el indicador de diferencias no negativas de estos dos primos en un ciclo de tamaño mayor que $2y+2$ y menor que $10y$, por la cota geométrica. Descomponemos $a$ además en bloques diádicos. Esto da el caso II, incluidos el coste de la escala $L/\kappa$ y la elección de un sumando por desigualdad triangular. No hay pérdida proporcional al número de términos de la expansión de Fourier.

Para $g$ reemplazamos $1_{(m/s,W)=1}$ en (5) por $\sum_{d\mid(m/s,W),d\le E}\mu(d)$. En norma uno el error es $O(nR^{-100})$ por (7), contando múltiplos de $sd$ y sumando $1/s$. Es despreciable frente a $n/Z$ una vez elegido $C$. Para cada $i$ se separa la variación de $H_{i,s}(m)$ mediante
$$H_{i,s}(m)=H_{i,s}(X)+\int_0^1 H\,H_{i,s}'(X+Ht)1_{m\ge X+Ht}\,dt.$$
El corte solo recorta la progresión. Para cada valor del parámetro, con $h_s$ el coeficiente fijo o la derivada multiplicada por $H$, la convolución que queda tiene coeficiente en $l$ igual a
$$\frac{LB}{\kappa}\sum_{sd=l}h_s\mu(d)\chi_i(d),$$
con las restricciones anteriores sobre $s,d$. El factor en $m/l$ es $\chi_i(m/l)$. Se cumple la cota anunciada para $\alpha$, también para el primer término de (5) mediante la misma separación y el divisor uno. Con esto queda probada la alternativa. En particular, el grado de libertad de los cortes de los divisores no aumenta el exponente de complejidad en $Z$.

En el sentido de la definición 4.1 de T estas funciones son de los tipos indicados con parámetro $\delta=1/Z$ suficientemente pequeño. Para el tipo I usamos $\sum_{l\le Y}\tau(l)^2\ll Y\log^3(2Y)$ hasta $E^2$ y la periodicidad de $\beta$ con período a lo sumo $R_0$, que controla la variación en sus clases. Se puede reducir $\delta$ para tener a la vez la correlación $\ge\delta H$.

## 6. El tipo II frente a una fase cuadrática en un intervalo largo

Probamos el paso abeliano sin estimaciones de polinomios de Dirichlet a alta frecuencia. Sea $P_2(m)=\theta_2 m^2+\theta_1m+\theta_0$. Si se da (10) con $F=e(P_2)$ y en la sección 5 se obtiene el tipo II, entonces para un entero $1\le l\le Z$, aumentando el exponente de complejidad,
$$\|l\theta_2\|_{\mathbb R/\mathbb Z}\le Z/n^2,\qquad
\|l\theta_1\|_{\mathbb R/\mathbb Z}\le Z/n. \tag{11}$$

Usaremos dos hechos elementales. Si hay al menos $Y/Z$ enteros $1\le h\le Y$ con $\|h\alpha\|\le\epsilon$, donde $Y$ crece como potencia positiva de $n$ y $\epsilon$ es a lo sumo una potencia negativa fija, hay un $1\le l\le Z$ con $\|l\alpha\|\le Z\epsilon/Y$ tras aumentar $Z$. En efecto por dos soluciones próximas existe $l\le 2Z$ con $\delta=\|l\alpha\|\le2\epsilon$. Si $\delta>0$, cada clase módulo $l$ recorre tramos monótonos de paso $\pm\delta$ en el círculo y el número total de aciertos es
$$\ll(l+Y\delta)(1+\epsilon/\delta).$$
Salvo $l\epsilon/\delta$, los términos son $o(Y/Z)$, lo que basta. Segundo, si una suma de $e(\alpha m^2+\beta_1m)$ sobre un intervalo de longitud a lo sumo $Y$ supera $Y/Z$ en módulo, entonces $\|l\alpha\|\le Z/Y^2$ para algún $l\le Z$. Al cuadrar y agrupar por diferencias positivas resulta
$$Y^2/Z^2\ll Y+\sum_{h\le Y}\min(Y,1/\|2h\alpha\|).$$
Hay $\gg Y/Z^2$ valores con $\|2h\alpha\|\ll Z^2/Y$ y se aplica el hecho anterior.

La progresión $P'$ de la sección 5 tiene módulo $\le Z$ pues $|f(m)|\le\tau(m)$, $\sum_{m\in I}|f(m)|^2\ll nL^3$ y Cauchy da $|P'|\ge n/Z$ aumentando $Z$. Expandimos su condición de clase en fases lineales sobre el intervalo subyacente y retenemos una de correlación al menos tan grande, modificando $\theta_1$ por un racional de denominador $\le Z$. Ponemos $Y\asymp n/M$ suficientemente grande para cubrir todos los posibles segundos factores $b$. Cauchy en $b$ elimina $\beta(b)$ y da

$$\sum_{M<a,a'\le2M}
\left|\sum_{b\in J_{a,a'}} e(\theta_2(a^2-a'^2)b^2+\theta_1(a-a')b)\right|
\ge M^2Y/Z,$$

para intervalos $J_{a,a'}\subset[1,Y]$, intersecciones de los dos intervalos que imponen las condiciones sobre $ab,a'b$. Las constantes y los cambios de $Z$ se entienden como arriba. Hay al menos $M^2/Z$ pares con suma de tamaño $\ge Y/Z$. Podemos descartar la diagonal, tomar $a>a'$ y fijar un mismo $l\le Z$ por el segundo hecho y el principio del palomar. Así $\|l\theta_2(a^2-a'^2)\|\le Z/Y^2$ para $\ge M^2/Z$ pares. Cada diferencia positiva $d=a^2-a'^2$ tiene a lo sumo $\tau(d)$ representaciones por factorización. La suma de $\tau^2$ y Cauchy dan al menos $M^2/Z$ diferencias distintas, y el primer hecho aplicado a $4M^2$ prueba la primera aproximación de (11).

Escribimos $\theta_2=a_0/l+O(Z/n^2)$ con $l\le Z$. La parte de error tiene fase de variación total $O(Z)$ sobre $I$ y se elimina por sumación parcial, reteniendo un subintervalo con correlación $\ge n/Z$. La parte racional es periódica y se expande en $l$ fases lineales de coeficientes acotados, eligiendo de nuevo una. Ahora se repite el argumento de Cauchy con fase lineal de coeficiente $\theta_1'$ que difiere del original en un racional de denominador $\le Z$. La suma geométrica da $\|(a-a')\theta_1'\|\le Z/Y$ para al menos $M^2/Z$ pares. Hay al menos $M/Z$ diferencias, y el primer hecho prueba la segunda aproximación al eliminar el término racional. Multiplicar los dos denominadores proporciona un entero común en (11).

Por (11) la fase original $e(P_2)$ es producto de una función periódica de período $\le Z$ y una de variación total $O(Z)$ sobre $I$. Aplicamos esta conclusión a la correlación **original** (10). Se separan las clases del período y se usa sumación parcial para obtener una progresión con suma de $S-g$ de tamaño $\ge n/Z$. Su módulo es $\le Z$, otra vez por el tamaño de la suma y la cota puntual $O(L)$.

## 7. Descenso y elección de los parámetros

Supongamos que no se cumple la segunda cota de (1). El lema 3.9 de T con $k=3$ y el peso $(S-g)/(C_1 L)$, acotado por uno para $C_1$ fijo grande, da (10) en $P=I$ con una nilsecuencia $F_0(h(m)\Gamma)$ de grado y paso a lo sumo dos, dimensión $D\le(\log L)^{O_A(1)}$, complejidad y constante de Lipschitz $\le Z$, de módulo a lo sumo uno. Aquí $h$ es una sucesión polinómica. Mostramos que necesariamente hay una progresión de módulo $\le Z$ con suma de $S-g$ de tamaño al menos $n/Z$.

Si el paso es cero esto es inmediato. Para paso $j=1,2$ aplicamos el lema 3.10 de T al mismo peso normalizado multiplicado por $1_P$. En su caso de frecuencia cero se obtiene (10) con paso menor, preservando la dimensión máxima y con costes $\le Z$, porque las potencias de tamaño $D^{O(1)}$ están permitidas. En el caso no nulo, tras el cociente, el último grupo central es de dimensión uno y $F_0$ es un nilcarácter vertical de frecuencia no nula de tamaño $\le Z$. Sigue valiendo (10) con esa nueva nilsecuencia.

Aplicamos la sección 5. Para el tipo I usamos la proposición 4.3 de T con $k=3$, $A_I=E^2$ y $\delta=1/Z$ suficientemente pequeño. Para el tipo II con $j=2$ usamos su proposición 5.2 con $d=j=2$, $A=M$ y el mismo convenio de $\delta$. Ambas proposiciones permiten $H\le X$, y la hipótesis de correlación con norma máxima consta por la progresión $P'$ de la sección 5. Las alternativas de intervalo corto quedan excluidas porque
$$E^2=n^{o(1)},\qquad Z\max(M,X/M)\le n^{0.62}$$
para $n$ suficientemente grande. Los límites de los parámetros de las factorizaciones en las dos proposiciones son $\le Z$, subiendo su exponente si es preciso. Resulta una factorización $h=\epsilon h_*\gamma$ en $I$ por un subgrupo de paso $\le j-1$. El factor $\epsilon$ es suave, el racional $\gamma$ es periódico módulo la red con período $\le Z$ y el subgrupo tiene complejidad inducida $\le Z$. En el caso restante, tipo II con $j=1$, el nilcarácter en un grupo abeliano es una fase polinómica de grado a lo sumo dos multiplicada por una constante de módulo a lo sumo uno. Esto se debe a que el grupo vertical es entonces todo el grupo. La sección 6 da directamente la progresión deseada.

Para precisar cómo se usa la factorización, volvemos a (10) para $S-g$ y no al sumando de la descomposición. Seguimos el paso de (7.12) al final de la prueba de la proposición 7.1 de T, pp. 48–49, que solo usa aquí la cota puntual del peso, la factorización y que $H$ excede las potencias fijas de las complejidades. Separamos $P$ según el período de $\gamma$ y en intervalos de longitud $H/B^4$ para $B\le Z$ que domine los parámetros previos, $100\sup_I|S-g|$ y el inverso de la correlación normalizada. Por la suavidad y la métrica invariante a derecha podemos congelar $\epsilon$ en cada pieza, con pérdida menor que la mitad de la correlación al tomar $B$ suficientemente grande. Quedan $O(B^5)$ progresiones, y alguna mantiene correlación $\ge n/Z$. Allí el nuevo test es $F'(z)=F_0(\epsilon_0 z\gamma_0\Gamma)$ en $G_*/(G_*\cap\gamma_0\Gamma\gamma_0^{-1})$. El cambio de red y la cota de Lipschitz en (7.12)–(7.13) y los párrafos siguientes de T tienen coste a lo sumo $B^{(D+2)^{O(1)}}$, admisible. La sucesión $h_*$ sigue siendo polinómica en la filtración inducida. Esto demuestra el descenso. No aplicamos el enunciado de la proposición 7.1, que trata otro peso y otro rango de longitudes. Solo se usa esa parte geométrica de su demostración.

Tras a lo sumo dos descensos se obtiene la progresión anunciada. Como se ha descrito, existe un exponente fijo $D_*(A,C_0')\ge C_0'$ tal que basta $Z=R(D_*)$ al final de esta argumentación. Así, si $C>D_*+1$, (8) lo contradice. No hay dependencia de $D_*$ en $C$: los factores $B$ de (5), las sumas armónicas y las variaciones se acotaron por potencias **fijas** de $L$ para $n$ grande, y el rango $E^2$ solo entra en la alternativa descartada del tipo I. Los errores $O(n R^{-100})$ son despreciables con esta elección.

Finalmente fijamos $C_a>D_*(A,2)+2$ y luego $C_b>D_*(A,C_a)+2$, incrementando las constantes si hace falta. Buscamos el posible par excepcional en el nivel $R(C_b)$. Si existe y su conductor no supera $R(C_a)$ usamos el modelo con $C=C_b$ y $C_0'=C_a$. En caso contrario usamos $C=C_a$ y $C_0'=2$. En este último caso podría haber un cero real al nivel menor que no sea excepcional al mayor. Para evitar ese problema se usa **siempre el nivel mayor en (2)**: el argumento de (6.54) de T vale para todos los módulos menores que ese nivel, y el excepcional mayor no induce ningún carácter de módulo $\le R(C_a)$ en este caso. Se omite entonces el término de carácter en todo el modelo pequeño. El nivel mayor sigue satisfaciendo la hipótesis de (6.54) en $Y\ge y/2$. Así se cumplen las condiciones requeridas y queda demostrado (1).
