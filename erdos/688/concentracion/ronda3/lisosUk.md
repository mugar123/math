# Uniformidad de cualquier orden fijo para los lisos en progresiones largas

Codex, unión local, ronda 3. Complemento a [lisosU3.md](lisosU3.md) de Intervalos. Usamos sus secciones 1–5, incluidas la construcción del modelo, la estimación (8) para progresiones y las descomposiciones de tipos I y II. Escribimos T para [J. Teräväinen, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2). Es una prueba escrita.

## 1. Resultado

Sean $\kappa>0$, $L=\log n$, $u=\rho^{-1}(\kappa/L)$ con $\rho$ la función de Dickman, $y=n^{1/u}$ y
$$S(m)=\frac L\kappa 1_{P^+(m)\le y},\qquad R(C)=\exp((\log L)^C).$$
Fijemos $k\ge2$ entero y $A,B\ge2$ reales. Sea $I=(X,X+H]$ con $H\le X$, $X\asymp H\asymp n$, tomando $X,H$ enteros. Existe una misma función real $g$ en $I$ tal que
$$\boxed{\sup_{m\in I}|g(m)-1|\le L^{-1+o(1)},\qquad
\sup_{P\subset I,\ |P|\ge n/R(B)}\|S-g\|_{U^k(P)}\le R(A)^{-1}.}\tag{1}$$
Aquí $P$ recorre progresiones aritméticas y la norma es la de la restricción extendida por cero en $\mathbb Z$ dividida por $\|1_P\|_{U^k(\mathbb Z)}$. Es equivalente exactamente a reenumerar $P$ como un intervalo, porque todos los incrementos de un cubo contenido en $P$ son múltiplos de su paso. El resultado vale también para un intervalo ambiente de longitud comparable a $n$ en un compacto de $(0,\infty)$ tras dividir por $n$, por partición en un número fijo de intervalos como los anteriores. Daremos ese paso al final.

Se permite la pérdida de un factor $R(C')$ con exponente fijo en las correlaciones no normalizadas sobre el intervalo ambiente. Esto permite trabajar con progresiones largas. La prueba no da (1) cuando la longitud mínima se reemplaza por $n^{1-\epsilon}$ con $\epsilon>0$ fijo.

## 2. Inversión elemental de fases polinómicas

Como en lisosU3.md, $Z$ denota en cada uso una cantidad de la forma $R(C')$, cuyo exponente fijo se puede aumentar un número acotado de veces. Se admite dependencia de $k,A,B,\kappa$, de las constantes de comparación del intervalo y del exponente $C_0'$ del límite para el conductor excepcional. Los exponentes de $Z$ serán independientes de la potencia $C$ de la criba del modelo. Los productos de cotas $Z$ y las potencias de exponente $(\log L)^{O(1)}$ se absorben aumentando $C'$. Escribimos $e(t)=\exp(2\pi it)$ y $\|t\|$ para la distancia a los enteros.

**Lema de diferencias.** Si $Y$ es de tamaño al menos una potencia positiva fija de $n$, $\epsilon$ es a lo sumo una potencia negativa fija y $\|h\alpha\|\le\epsilon$ para al menos $Y/Z$ enteros $1\le h\le Y$, existe $1\le l\le Z$ con $\|l\alpha\|\le Z\epsilon/Y$.

En efecto, un hueco entre dos soluciones da $l\le 2Z$ con $\delta=\|l\alpha\|\le2\epsilon$. Si $\delta>0$ contamos por clases módulo $l$. En cada una hay $O(1+Y\delta/l)$ vueltas, con $O(1+\epsilon/\delta)$ soluciones por vuelta. Al multiplicar por $l$, los términos $l$, $Y\delta$ y $Y\epsilon$ son $o(Y/Z)$. El término restante $O(l\epsilon/\delta)$ implica el resultado.

**Lema de fase.** Si un polinomio real $F$ tiene grado a lo sumo $d\ge1$, coeficiente $\theta_d$ en grado $d$ y
$$\left|\sum_{m\in J}e(F(m))\right|\ge Y/Z$$
para un intervalo de a lo sumo $Y$ enteros consecutivos, existe $1\le l\le Z$ con $\|l\theta_d\|\le Z/Y^d$. Suponemos $d$ fijo y $Y$ como en el lema de diferencias.

Para $d=1$ basta la suma geométrica. Para $d\ge2$ cuadramos y agrupamos por diferencias. Como la diagonal aporta a lo sumo $Y$, hay $\ge Y/Z$ enteros positivos $h\le Y$, aumentando $Z$, tales que la suma de $e(F(m+h)-F(m))$ en $J\cap(J-h)$ tiene módulo $\ge Y/Z$. Por inducción y palomar, para $\ge Y/Z$ de esos $h$ hay un mismo $l\le Z$ con $\|l d h\theta_d\|\le Z/Y^{d-1}$. Aplicamos el lema de diferencias y absorbemos los multiplicadores.

**Lema de refinamiento.** Sean $M,Y$ ambos de tamaño al menos una potencia positiva fija de $n$ y $F$ un polinomio de grado a lo sumo $d$ con coeficiente superior $\alpha$. Si
$$\|F(a)\|\le \epsilon\qquad\text{para al menos }M/Z\text{ enteros de un intervalo de longitud }M,$$
con $d\ge1$ fijo y $0<\epsilon\le Z/Y$, entonces hay $1\le l\le Z$ con
$$\|l\alpha\|\le Z\epsilon/M^d.\tag{2}$$

Usamos una simplificación sugerida por Intervalos. Para $d=1$ fijamos la primera solución y restamos su valor a los demás. El lema de diferencias con error $2\epsilon$ da la conclusión. Para $d>1$ hay $\ge M/Z$ diferencias positivas $h\le M$ con $\ge M/Z$ parejas de soluciones $a,a+h$ cada una, aumentando $Z$. Para cada una se tiene $\|F(a+h)-F(a)\|\le2\epsilon$. La inducción para el polinomio diferencia y palomar proporcionan un mismo $l_0\le Z$ con $\|l_0 d h\alpha\|\le Z\epsilon/M^{d-1}$ para $\ge M/Z$ de esos $h$. Aplicando el lema de diferencias se obtiene (2). Este argumento sustituye al uso de la energía de las diferencias de cuadrados y no requiere que los valores de $a^d-a'^d$ tengan densidad apreciable en un intervalo de longitud $M^d$.

## 3. Tipo II abeliano

Sea $f=\alpha*\beta$ del tipo II de la sección 5 de lisosU3.md, con $|\alpha|,|\beta|\le1$ y $\alpha$ soportada en $(M,2M]$, $n^{0.39}\le M\le n^{0.42}$. Si para alguna progresión $P'\subset I$ se tiene
$$\left|\sum_{m\in P'} f(m)e(F(m))\right|\ge n/Z,\qquad F(m)=\sum_{j=0}^d\theta_jm^j,\quad d\le k-1,$$
hay un entero común $1\le l\le Z$ tal que
$$\|l\theta_j\|\le Z/n^j\qquad(1\le j\le d).\tag{3}$$

El paso de $P'$ es $\le Z$ por Cauchy, ya que $|f(m)|\le\tau(m)$ y la suma de los cuadrados de $\tau$ sobre $I$ es $O(n L^3)$. Expandimos su condición de clase en fases lineales en el intervalo subyacente y retenemos una de correlación al menos tan grande, alterando solo $\theta_1$ por un racional de denominador $\le Z$. Para $Y\asymp n/M$ que cubra todos los posibles segundos factores, Cauchy en ese segundo factor da
$$\sum_{M<a,a'\le2M}\left|\sum_{b\in J_{a,a'}} e(F(ab)-F(a'b))\right|\ge M^2Y/Z,$$
donde los $J_{a,a'}\subset[1,Y]$ son intervalos por las condiciones sobre $ab,a'b$. Aquí $F$ ya lleva la modificación lineal. Si $d\ge1$, hay $\ge M^2/Z$ parejas con suma interior de módulo $\ge Y/Z$, aumentando $Z$. Por el lema de fase y palomar podemos fijar un entero $l_0\le Z$ y un $a'$ tales que
$$\|l_0\theta_d a^d-l_0\theta_d a'^d\|\le Z/Y^d$$
para al menos $M/Z$ valores de $a$. El lema de refinamiento prueba (3) para el coeficiente superior. Si $d=1$ se absorbe también el denominador de la modificación lineal y se termina.

Si $d>1$ escribimos $\theta_d=b/l+O(Z/n^d)$ con $l\le Z$. Volvemos a la correlación sobre $P'$ antes de la modificación lineal. La fase racional de grado $d$ se hace constante en cada clase módulo $l$. En el intervalo $I$ la fase de error tiene variación total $O_d(Z)$, de modo que se elimina por sumación parcial en cada clase. Queda una progresión con correlación $\ge n/Z$ para el polinomio de grado a lo sumo $d-1$. Iteramos y multiplicamos los denominadores. Para grado cero no hay nada que demostrar.

En particular, si la fase $e(F)$ también correlacionaba con el peso original $S-g$ en otra progresión $P$ con suma de tamaño $\ge n/Z$, se puede quitar la fase **en esa correlación original**. Basta separar las clases del período de la parte racional y usar sumación parcial para la parte de variación $O_k(Z)$. Se obtiene una progresión de módulo $\le Z$ donde $|\sum(S-g)|\ge n/Z$, porque $|S-g|\ll L$ obliga a que su longitud sea $\ge n/Z$.

## 4. Descenso para todo orden fijo

Sea $g$ el modelo de la sección 3 de lisosU3.md, con la elección jerárquica de constantes que se detalla abajo. Supongamos que en una progresión $P\subset I$ con $|P|\ge n/R(B)$ falla (1). Sobre el intervalo $I$ la función
$$f_0=1_P(S-g)/(C_1 L)$$
está acotada por uno en módulo para $C_1$ fijo grande. Su norma $U^k(I)$ es $\ge1/Z$, pues $\|1_P\|_{U^k(\mathbb Z)}\asymp_k |P|^{(k+1)/2^k}$ por recuento de cubos, y lo mismo vale para $I$. Aplicamos T, lema 3.9, a $f_0$ sobre $I$. Obtenemos
$$\left|\sum_{m\in P}(S(m)-g(m))F(h(m)\Gamma)\right|\ge n/Z.\tag{4}$$
El grado y el paso del nilmanifold son a lo sumo $k-1$, la dimensión es $\le D$ con $D=(\log L)^{O(1)}$, la complejidad y la norma Lipschitz son $\le Z$ y $|F|\le1$. En efecto (3.3) de T eleva $\log(2Z)$ a potencias fijas para controlar la dimensión y los logaritmos de los demás costes.

Si el paso es cero, el test es constante y ya tenemos la suma en progresión requerida. Por la cota puntual del peso, toda progresión de (4) tiene longitud $\ge n/Z$ y módulo $\le Z$. Para paso $s\ge1$ aplicamos T, lema 3.10, al peso normalizado multiplicado por el indicador de la progresión actual en $I$. La frecuencia cero disminuye el paso manteniendo (4). Para frecuencia no nula pasamos al cociente indicado en ese lema, con el mismo paso, último grupo central unidimensional, y $F$ un nilcarácter vertical de frecuencia de tamaño $\le Z$. En ambos casos los costes son $\le Z$ aumentando su exponente porque $D^{O_k(1)}$ es una potencia acotada de $\log L$.

Aplicamos ahora la sección 5 de lisosU3.md a (4). Queda una correlación de tamaño $\ge n/Z$ en una subprogresión $P'$ para un peso de tipo I o II. Las hipótesis que se emplean de T son las siguientes.

* Para tipo I se usa la proposición 4.3 con $A_I=E^2$, donde $E=\exp((\log R(C))^3)=n^{o(1)}$. Las cotas de los coeficientes y de variación verifican la definición 4.1 de T con $\delta=1/Z$ suficientemente pequeño. El caso $H\le Z E^2$ queda excluido por $H\asymp n$.
* Para tipo II y $s\ge2$ se usa la proposición 5.2 con $d=k-1$, $2\le s\le d$, $A_{\rm II}=M$ entero, $\delta=1/Z$ suficientemente pequeño y el intervalo ambiente entero $(X,X+H]$. El primer coeficiente está soportado en $(M,2M]$ y ambos están acotados por uno. Se excluye $H\le Z\max(M,X/M)$ porque el lado derecho es $\le n^{0.62}$ para $n$ grande.
* En las dos aplicaciones la frecuencia vertical se acota por el parámetro de complejidad dividido por $\delta$, aumentando el primero si hace falta. La norma máxima de la correlación es suficiente porque $P'$ es una subprogresión de $I$. Ambos enunciados permiten $H=X$. Los parámetros de salida $(Z\log X/\delta)^{D^{O_k(1)}}$ o $(Z/\delta)^{D^{O_k(1)}}$ se mantienen en el régimen $Z$ tras aumentar la constante.
* Para tipo II y $s=1$, el grupo vertical es el grupo abeliano entero, por lo que el test es una constante de módulo a lo sumo uno por una fase polinómica real de grado a lo sumo $k-1$. Basta aplicar el apartado 3, que proporciona directamente una suma grande de $S-g$ sobre una progresión.

En los dos primeros casos se obtiene una factorización $h=\epsilon h_*\gamma$ en $I$, con $h_*$ polinómica en un subgrupo conectado racional $G_*$ de paso $\le s-1$. El factor racional es periódico módulo $\Gamma$ y $\epsilon$ es suave en el sentido de T, definiciones 3.3, 3.7 y 3.11. Denotamos por $B_0\le Z$ una cota común para los parámetros de factorización, período, racionalidad, norma Lipschitz, complejidad, inverso de la correlación normalizada de (4) y $100\sup_I|S-g|$. Podemos aumentar $B_0$ por una constante fija.

Para conservar la correlación en el descenso volvemos a (4). Dividimos la progresión de esa fórmula por el período y en intervalos de longitud a lo sumo $H/(100B_0^4)$. Son $O(B_0^5)$ progresiones. En cada pieza $\gamma(m)\Gamma$ es constante y por la invariancia a derecha de la métrica se puede congelar $\epsilon$ en un punto $m_0$, con error de test $\le1/(100B_0^2)$. El error total ponderado es menor que media correlación y alguna pieza conserva tamaño $\ge n/Z$. Para el elemento $\gamma_0$ de la clase $\gamma(m_0)\Gamma$ con coordenadas de Mal'cev acotadas por uno usamos
$$G_*/(G_*\cap\gamma_0\Gamma\gamma_0^{-1}),\qquad
F'(z)=F(\epsilon(m_0)z\gamma_0\Gamma).$$
El test está bien definido en ese cociente porque $\lambda\in G_*\cap\gamma_0\Gamma\gamma_0^{-1}$ implica $\lambda\gamma_0\Gamma=\gamma_0\Gamma$. La justificación geométrica de T, desde (7.12) en p. 48 hasta p. 49, da complejidad de la nueva red y norma Lipschitz $\le B_0^{(D+2)^{O_k(1)}}$. En efecto $\gamma_0$ tiene racionalidad controlada al cambiar el representante por la red. Se toma una base adaptada en el subgrupo conjugado $\gamma_0^{-1}G_*\gamma_0$ con la red ambiente, se transporta por conjugación y se usa la comparación de métricas para la restricción del test trasladado a izquierda por $\epsilon(m_0)\gamma_0$. La normalidad de cada grupo de la filtración conserva la adaptación de la base. Estos son los pasos de (7.13) y los párrafos contiguos, independientes del peso aritmético y de cualquier restricción de intervalo corto. No se invoca el enunciado de la proposición 7.1. El grado no aumenta, la dimensión sigue acotada por $D$, y obtenemos (4) con paso menor.

Tras a lo sumo $k-1$ descensos queda una progresión de módulo $\le Z$ con suma de $S-g$ de tamaño $\ge n/Z$. Para cualquier límite $R(C_0')$ del conductor empleado en el modelo, todos los exponentes usados en $Z$ se acotan por un $D_*=D_*(k,A,B,C_0')$ fijo, independiente de $C$. Como en lisosU3.md, §7, se eligen $C_a>D_*(k,A,B,2)+2$ y $C_b>D_*(k,A,B,C_a)+2$, incrementando las constantes de ser necesario. Se busca el carácter excepcional **siempre** al nivel $R(C_b)$. Si existe y su conductor es $\le R(C_a)$ usamos el modelo con $C=C_b$ y $C_0'=C_a$. En otro caso usamos $C=C_a,C_0'=2$ y omitimos la corrección por carácter, pues ningún módulo del modelo pequeño induce al excepcional de nivel grande. La fórmula (8) de lisosU3.md contradice en ambos casos la suma en progresión, y queda (1).

Para un intervalo ambiente más general, particionamos de antemano en un número acotado de intervalos de longitud comparable a $n$ con $H\le X$. Aplicamos (1) en cada uno con los parámetros $A_{nuevo}=A+1$ y $B_{nuevo}=A+B+1$, y definimos $g$ por piezas. Al intersectar una progresión dada con esos intervalos obtenemos subprogresiones. Las de tamaño $<n/R(A+B+1)$ cuestan, al normalizar por $\|1_P\|_{U^k(\mathbb Z)}$, a lo sumo
$$O_k\left(L\left(\frac{R(B)}{R(A+B+1)}\right)^{(k+1)/2^k}\right)=o(R(A)^{-1})$$
por la elección de las constantes. Las demás contribuciones son $O_k(R(A+1)^{-1})$. La desigualdad triangular concluye la extensión. Se puede obtener un único modelo para cualquier lista finita prefijada de órdenes eligiendo las cotas de complejidad máximas en la jerarquía.

## 5. Inclusión del origen y uso con pesos locales

También se puede tomar el intervalo ambiente $[1,n]$. Damos los ajustes para que el mismo modelo funcione sin imponer un extremo inferior fijo. Fijamos $T=A+B+3$ y dividimos desde $n$ en intervalos diádicos $(X,2X]$ hasta que el prefijo restante tenga longitud $\le n/R(T)$. Por redondeo se pueden tomar intervalos $(X,X+H]$ de extremos enteros con $H\le X$, $H\asymp X\gg n/R(T)$, por ejemplo eligiendo como extremo inferior el techo de la mitad del superior. Son $O(1+\log R(T))$ intervalos. En el prefijo sobrante usamos $g=1$.

En cada intervalo mantenemos los parámetros globales $n,L,y,\kappa$ y las mismas dos posibles elecciones de nivel. La verificación de uniformidad en los intervalos requiere los siguientes cambios.

* En lisosU3.md, §§2–4, el intervalo de las variables $x$ del modelo tiene $\log(x/n)=O(1+\log R(T))=L^{o(1)}$. Las aproximaciones de $\rho$ y $\omega$ se mantienen con ese factor, y $x/E>y$. La cota puntual de $g-1$ es la misma. La cota de derivadas es ahora $O(L^2/X)$ y el coste de variación sigue siendo $O(L^2)$ al integrar en un intervalo de longitud $H\le X$. Todos los errores de (8) de aquella nota son absolutos con escala $n$. El coste $O(n/E)$ no aumenta.
* El primer producto de primos de la descomposición que alcanza $n^{0.4}$ existe porque $X\ge n^{1-o(1)}$. Conservamos los mismos límites de $M$. En el tipo II abeliano se puede mantener $Y\asymp n/M$ como cota superior para $b$, pues toda correlación usada es de tamaño $\ge n/Z$ y $X,H\ge n/Z$ aumentando $Z$ en función de $T$. En T los parámetros de salida se siguen controlando por $Z$ y las alternativas de longitud siguen siendo imposibles. Los cortes de los factores de variación cuestan $O(L^2)$ como arriba.
* Al aplicar el descenso de §4 a progresiones de longitud $\ge n/R(T)$ en la pieza se usa el error objetivo $R(A+1)^{-1}$. Para todo paso que originalmente entregaba $H/Z$ basta absorber $n/H\ll R(T)$ en $Z$. Elegimos la jerarquía tras incluir ese coste, con constantes uniformes en todas las piezas diádicas. Para las intersecciones más cortas y el prefijo inicial basta la misma cota trivial de §4. El factor extra $O(1+\log R(T))$ por la desigualdad triangular queda absorbido en ambos casos.

Finalmente, si una forma lisa sin máscara arbitraria lleva factores locales
$$C(m)=\prod_{\ell\le w}(1-c_\ell 1_{\ell\mid m}),\qquad |c_\ell|\ll 1/\ell,\qquad w\le L^{O(1)},$$
con producto sobre primos, la suma de módulos de los coeficientes de una expansión en fases lineales es $\le\prod_{\ell\le w}(1+|c_\ell|)=L^{o(1)}$ por Mertens. Cada divisibilidad tiene esa suma igual a uno. Como las fases lineales preservan las normas enteras $U^k$ para $k\ge2$, se deduce
$$\|(S-g)C\|_{U^k(P)}\le L^{o(1)}R(A)^{-1}$$
en las mismas progresiones. No se restringe el producto de los módulos. Esto permite sustituir cada peso liso completo en un sistema de $m$ formas lineales en dos variables, dos a dos independientes, por su modelo mediante la desigualdad de von Neumann de orden $m-1$ para $m\ge3$, con los mismos cortes y elevación al grupo cíclico de [sexto.md](sexto.md). Se pueden mantener máscaras arbitrarias en las demás formas. Al sustituir luego $g$ por uno mediante su cota puntual se requiere controlar el promedio de los demás factores. Por ejemplo, si ya se han sustituido los pesos primos completos por los de Cramér, quedan solo factores $L^{o(1)}$ y a lo sumo un peso enmascarado de media absoluta acotada, de modo que el coste medio de este último paso es $L^{-1+o(1)}$.
