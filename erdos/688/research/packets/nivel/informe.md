# C-19 · Cribar los productos de un primo y un liso

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Enunciado

Sean $L=\log n$, $u\to\infty$ con $u\asymp(\log L)/\log\log L$, $r=1/u$, $y=n^r$ y $X=n/3$. Para cualquier subconjunto $\mathcal P$ de los primos en $(y,n^{3/10}]$ pongamos
$$
 \mathcal B=\{pm\le X:\ p\in\mathcal P,\quad m\ge1,\quad P^+(m)\le y\}.
$$
Aquí $P^+$ es el mayor factor primo, con $P^+(1)=1$. Cada producto aparece una sola vez. Las conclusiones son uniformes en el subconjunto.

1. Dado $B>0$, existe $C=C(B)$ tal que para los módulos libres de cuadrados con todos sus factores primos mayores que $y$ se cumple
$$
 \sum_{1<d\le\sqrt n/L^C}^{*}\max_{(a,d)=1}
 \left|\#\{b\in\mathcal B:b\equiv a\bmod d\}-\frac{|\mathcal B|}{\varphi(d)}\right|
 \ll_B nL^{-B}. \tag{1}
$$
La misma cota con $\sqrt X/L^C$ y error $O_B(X L^{-B})$ se cumple para el conjunto de los lisos hasta $X$, sin el factor $p$, uniformemente en $n^{7/10}\le X\le n$.
2. Sea $Z=n^{1/4}y^{3/4}$. Para cada primo $q$ en $(y,Z]$ se prohíbe una clase no nula elegida arbitrariamente. Quedan en $\mathcal B$ al menos
$$
 c\,|\mathcal B|/u^2-O_B(nL^{-B}) \tag{2}
$$
enteros que evitan todas las prohibiciones, donde $c>0$ es una constante absoluta. El mismo resultado vale prohibiendo solo parte de esas clases. Se pueden añadir las demás.

El punto de comparación es la [prueba del extremo anterior](../../../concentracion/ronda8/extremo_cuarto.md), que alcanza $Z=n^{1/4}$. La ganancia en $Z$ es un factor $y^{3/4}$, que supera cualquier potencia fija de $L$. El exponente de $n$ en $Z$ sigue tendiendo a $1/4$. La segunda parte se aplica a cualquier conjunto con (1). Usa Mertens para primos, con error $O(1/\log x)$ en la suma de recíprocos hasta $x$. Damos los demás detalles de criba. No se afirma novedad bibliográfica de estas variantes.

## 2. Distribución sin sumar sobre el primo de cruce

Usamos la criba grande multiplicativa
$$
 \sum_{Q<d\le2Q}\sum_{\chi\bmod d}^{*}
 \left|\sum_m c_m\chi(m)\right|^2
 \ll (Q^2+R)\sum_m|c_m|^2, \tag{3}
$$
donde los coeficientes están en un intervalo de longitud $R$ y solo se necesitan conductores libres de cuadrados y caracteres primitivos. Para estos, la suma de Gauss de $\bar\chi$ transformada en un entero $m$ es $\tau(\bar\chi)\chi(m)$, con $|\tau|=\sqrt d$. En efecto, por el teorema chino de los restos las componentes primas son no triviales, la transformada se anula en las no unidades y Parseval da el módulo. Tras la transformación, ampliando a todos los caracteres y aplicando ortogonalidad, la contribución de $d$ está acotada por $\varphi(d)/d$ veces la suma de los cuadrados de $|S(a/d)|$ en las fracciones reducidas, donde $S(t)=\sum_m c_m e^{2\pi i mt}$. Se pueden trasladar las frecuencias $m$ a $[0,R]$ sin cambiar el módulo. Las fracciones están separadas por $1/(4Q^2)$. En los intervalos disjuntos de esa longitud centrados en ellas se acota el valor central de $|S|^2$ por su media más la integral de $2|S S'|$. Cauchy y Parseval dan (3).

En la expansión por caracteres la discrepancia del término principal cuesta a lo sumo
$$
 X\sum_{p\in\mathcal P}\frac1p\sum_{p\mid d,\ d\le\sqrt n}\frac1{\varphi(d)}
 \ll XL\sum_{p>y}\frac1{p(p-1)}\ll XL/y.
$$
Usamos $\sum_{e\le R}1/\varphi(e)\ll1+\log R$, por ejemplo expandiendo $e/\varphi(e)=\sum_{h\mid e}\mu^2(h)/\varphi(h)$. Para una suma de lisos solos el coste es cero. En los términos no principales escribimos $d=f e$ con $f>y$ el conductor del carácter primitivo, $(f,e)=1$. El carácter primitivo anula automáticamente los factores comunes con $f$. Se mantiene la condición $(p,e)=1$ **antes** de acotar cada suma en módulo. Se fija $e$ y se agrupan los $f$ en franjas $Q<f\le2Q$ con $Q>y/2$. El peso $1/\varphi(f)$ es $\ll1/Q$ porque $f$ tiene a lo sumo $u$ factores, todos mayores que $y$. Después de tomar módulos se amplía la suma a todos los conductores libres de cuadrados de la franja. Al final se paga $\sum1/\varphi(e)\ll L$. Para $b\le X^{9/10}$ basta (3) con el indicador del conjunto recortado y Cauchy sobre $O(Q^2)$ caracteres. El coste con el factor $1/Q$ es $O(X^{9/10}+Q X^{9/20})$.

Para $X^{9/10}<b\le X$ empezamos por $p$ y anexamos los factores de $m$ en orden creciente hasta que el producto $a$ alcanza o supera $\sqrt X$. En el caso de lisos solos empezamos por 1. Siempre hace falta anexar algún factor. Si $j$ es el último, $k=b/a$ y $P^-(1)=+\infty$, la descripción exacta es la siguiente.

* $a$ tiene el único factor $p>y$, contando multiplicidades, de $\mathcal P$ coprimo con $e$, o es liso en la otra aplicación. La parte lisa de $a$ tiene mayor factor primo $j=j(a)>1$ y $a/j<\sqrt X\le a$.
* $k$ es liso, $j(a)\le P^-(k)$ y $X^{9/10}<ak\le X$.

Un factor repetido a ambos lados preserva la unicidad. En particular $\sqrt X\le a<y\sqrt X$ y $X^{2/5}/y<k\le\sqrt X$. La variable $j$ se incorpora a $a$. La condición de orden entre $j(a)$ y $P^-(k)$ se separa a continuación sin un coste por cada $j$.

Usamos cajas diádicas $R<a\le2R$, $S<k\le2S$ que puedan contribuir, por lo que $RS\le X$. La desigualdad entre los primos extremos es una unión disjunta de productos de conjuntos de $a$ y de $k$, en $O(L)$ niveles. Para verlo, se ordenan los posibles valores de ambos extremos en un árbol binario equilibrado. Cada comparación estricta se clasifica por el primer nodo donde el valor izquierdo cae en el hijo izquierdo y el derecho en el otro. Se incluyen las igualdades en las hojas. En cada nivel las proyecciones de esos productos son disjuntas en cada eje. Aplicamos la misma construcción para $a\le U/k$ con $U=X$ y $U=X^{9/10}$ por separado y restamos. Al intersectar las dos descomposiciones las proyecciones siguen siendo disjuntas en ambos ejes **para cada pareja de niveles**. Por tanto, si $R_i,S_i$ son los números de elementos de las dos proyecciones del producto $i$, tenemos $\sum_i\sqrt{R_i S_i}\ll\sqrt{RS}$ por Cauchy.

Para un producto $i$ se aplica Cauchy en los caracteres y (3) en cada lado, con intervalos de longitud $O(R)$ y $O(S)$ y masas cuadráticas $R_i,S_i$. Al sumar sobre la pareja de niveles, la cota con el factor $1/Q$ es
$$
 \ll \frac{\sqrt{(Q^2+R)(Q^2+S)RS}}{Q}
 \ll RS\left(\frac1Q+\frac1{\sqrt R}+\frac1{\sqrt S}\right)+ Q\sqrt{RS}.
$$
Los primeros términos ahorran cualquier potencia de $L$. El último es a lo sumo $Q\sqrt X$. En conjunto se paga a lo sumo $O(L^6)$ por los niveles, las cajas, las franjas y la suma en $e$. Con $C=B+10$ en (1) resulta la primera afirmación, también en la variante sin $p$.

## 3. Funciones de criba y una estimación auxiliar

Para $0<s\le2$ ponemos $F_0(s)=1/s$, $f_0(s)=0$. Extendemos por intervalos de longitud uno con
$$
 (s F_0(s))'=f_0(s-1),\qquad (s f_0(s))'=F_0(s-1)\quad(s>2).
$$
Entonces $s(F_0-f_0)=\rho(s-1)>0$ para $s\ge1$, por la ecuación de Dickman con valor inicial 1. La positividad también se deduce de $v\rho(v)=\int_{v-1}^v\rho(x)\,dx$ para $v>1$. La identidad de la diferencia y las ecuaciones prolongan la monotonía de $F_0$ decreciente y $f_0$ creciente desde 2. En un primer fallo, los valores retrasados seguirían dando los signos estrictos de las derivadas. Sus límites son comunes e iguales a $\ell>0$ pues $f_0(3)>0$. Escribimos $F=F_0/\ell$, $f=f_0/\ell$. En particular $F\ge1$, $0\le f\le1$, y $F(s)\ge1/(\ell s)$.

Para $x\ge0$ definimos
$$
 B_0(x)=\sum_{k\ge0}\frac1{k!}
 \int_{\substack{t_i\ge1\\ \sum t_i\le x}}\prod_{i=1}^k\frac{dt_i}{t_i}.
$$
El término vacío vale 1. Se cumple $xB_0'(x)=B_0(x-1)$ para $x>1$. En la derivada de cada integral sobre la cara $\sum t_i=x$, se multiplica por $\sum t_i$ y se cancela cada denominador por turno, integrando las otras variables con suma a lo sumo $x-1$. Por las ecuaciones de arriba y el dato en $[0,1]$ resulta
$$
 B_0(x)=(x+1)(F_0(x+1)+f_0(x+1)).
$$
Necesitamos la desigualdad uniforme, con $\lambda=301/200$,
$$
 B_0(x)\ \ge\ 2\ell(x+\lambda/2)\qquad(x\ge0). \tag{4}
$$
Para probarla ponemos $b(x)=B_0(x)/(x+1)$. Entonces $b(x)\to2\ell$, y para $x>1$,
$$
 b'(x)=\frac{b(x-1)-b(x)}{x+1}.
$$
En $[1,2]$ vale $1/2\le b(x)=(1+\log x)/(x+1)\le57/100$. Para la cota superior usamos $\log x\le0,57 x-1-\log(0,57)$ y $0,57\exp(0,57)>1$ por la serie exponencial. Para la inferior basta la concavidad de $\log x$. En cada intervalo entero posterior los valores permanecen entre el máximo y el mínimo del anterior, como se ve integrando $((x+1)b(x))'=b(x-1)$. En particular $1/2\le2\ell\le0,57$. En $[0,1]$ la cota (4) se deduce de $0,57(1+\lambda/2)<1$ y en $[1,2]$ de concavidad y los extremos. Para $j\ge2$ entero, la oscilación $\omega_j$ de $b$ en $[j,j+1]$ es a lo sumo $\omega_{j-1}/(j+1)$ por la fórmula de $b'$. El límite pertenece al intervalo de valores de cada tramo. Por tanto
$$
 |B_0(x)-2\ell(x+1)|\le(j+2)\omega_j\le(4/3)\,0,07
 < (1-\lambda/2)/2\qquad(j\le x\le j+1,\quad j\ge2).
$$
Esto prueba (4).


## 4. Una cota superior para los prefijos de poco nivel

Para $r\le v\le z=\log_n Z$, un prefijo termina en $n^v$ y comienza después de $y$. Puede ser abierto o cerrado en el extremo superior. En el modelo independiente la clase prohibida de cada $q$ se acierta con probabilidad $g(q)=1/(q-1)$. Escribimos $E_q$ para su indicador y $E_d=\prod_{q\mid d} E_q$ para módulos libres de cuadrados, con $E_1=1$. Un polinomio de nivel $h\ge0$ usa solamente módulos $d\le n^h$ con primos del prefijo. Los indicadores y desigualdades puntuales también se interpretan sobre enteros reales del problema, con los residuos elegidos.

Si $0\le h\le2v$ hay un polinomio de nivel $h$ que mayora el indicador de evitar todas las clases del prefijo y cuya media independiente es a lo sumo
$$
 U_h(v)+O(u^2/L),\qquad
 U_h(v)=\frac rv F((h+\lambda r)/v). \tag{5}
$$
En efecto, sea $\mathcal D$ el conjunto de módulos admisibles $\le n^{h/2}$, incluido 1, con dichos factores. Sea $a(q)=g(q)/(1-g(q))=1/(q-2)$ y extendamos $g,a$ por multiplicatividad en los módulos admitidos. Pongamos $G=\sum_{d\in\mathcal D}a(d)$. La cota de Selberg es
$$
 \left(\sum_{d\in\mathcal D}\lambda_d E_d\right)^2,\quad
 z_j:=\sum_{d\in\mathcal D,\ j\mid d}g(d)\lambda_d=\mu(j)a(j)/G\quad (j\in\mathcal D).
$$
La inversión da $\lambda_1=\sum_j\mu(j)z_j=1$ y $|\lambda_d|\le a(d)/g(d)\le2$ para $n$ grande, por $\omega(d)\le u$ y $q>y$. En efecto, $\sum_{j:d\mid j}a(j)\le a(d)G$. Así es una cota puntual y cada coeficiente tras expandir el cuadrado es a lo sumo $4\cdot3^{\omega(d)}$ en módulo. La media del cuadrado es $\sum_j z_j^2/a(j)=1/G$, pues $g([d,e])=g(d)g(e)\sum_{j\mid(d,e)}1/a(j)$, con $[d,e]$ el mínimo común múltiplo.

Sea $x=h/(2r)$. Entonces
$$
 G=B_0(x)+O(u^2/L).
$$
Si $x<1$ ambas cantidades valen uno. Si $x\ge1$, la medida con masas $1/(q-2)$ en $\log q/\log y$ para $y<q\le y^x$ tiene discrepancia acumulada $O(u/L)$ respecto de $dt/t$ en $[1,x]$, por Mertens. Si el prefijo es abierto y se pierde la igualdad $q=y^x$, su masa cabe en el error. En cada integral de orden $k$ se reemplaza una variable por vez, pues con las otras fijas se integra sobre un prefijo. Al sumar series con los $1/k!$ se paga a lo sumo $O((u/L)\exp(\log x+O(u/L)))=O(u^2/L)$. Las tuplas con un primo repetido cuestan $O(u\sum_{q>y}(q-2)^{-2})=O(u/y)$ por la misma expansión, eligiendo las dos coordenadas iguales. Las demás dan exactamente $G$. Ahora (4) implica
$$
 1/G\le \frac{r}{\ell(h+\lambda r)}+O(u^2/L)\le U_h(v)+O(u^2/L),
$$
lo que prueba (5). En el primer paso se usa $G\ge1$ y $2\ell(x+\lambda/2)$ acotado inferiormente por una constante positiva.

## 5. Recursión hasta el nivel de distribución

Ponemos $D_h(v)=(r/v) f((h+\lambda r)/v)$. Solo pedimos una cota inferior de media $D_h(v)$ cuando $h\ge v$. Una rama superior se evalúa con (5) si $h\le2v$. Para $h>2v$ usamos en cambio la identidad de primer acierto. En una rama inferior se usa cero si $D_h(v)=0$. En el resto también se usa la identidad. El indicador de evitar todo el prefijo es
$$
 1-\sum_{q\text{ en el prefijo}} E_q\;1_{\{\text{se evitan los primos anteriores a }q\}}.
$$
Para una cota superior se inserta en cada sumando la cota inferior del prefijo abierto en $a=\log_n q$ con nivel $h-a$. Esto es admisible pues $h>2v$ da $h-a\ge a$. Para una cota inferior activa se inserta la superior con nivel $h-a\ge0$. Esta construcción finita da cotas puntuales del signo requerido. No hace falta ninguna cota inferior en un prefijo cuyo último primo exceda su nivel.

En el modelo independiente se comparan las medias con las identidades
$$
 -U_h'(a)=D_{h-a}(a)/a\quad (h>2v),\qquad
 -D_h'(a)=U_{h-a}(a)/a\quad (D_h(v)>0,\ h\ge v)
$$
para $r\le a\le v$, con $h$ fijo. Siguen de las ecuaciones diferenciales pues el argumento inicial $(h+\lambda r)/a$ supera 2 en los casos usados. Los extremos de partida son $U_h(r)\ge1$ y $D_h(r)\le1$. En cada identidad se sustituye la integral por una suma con pesos $g(q)$ en los correspondientes primos. La discrepancia acumulada respecto de $da/a$ es $O(u/L)$ por Mertens. Las funciones a integrar contra esta medida, $D_{h-a}(a)$ y $U_{h-a}(a)$, tienen variación y supremo $O(1)$. La primera es producto de dos factores decrecientes no negativos y acotados, la segunda lo es de dos factores acotados de monotonías opuestas, pues $(h+\lambda r)/a-1>1$. La cota sirve para extremos abiertos y cerrados.

Así, por inducción en el número de primos, la media de un polinomio superior es a lo sumo $U_h(v)$ y la de uno inferior al menos $D_h(v)$ con una pérdida acumulada $O(u^3/L)$. En detalle, cada nodo de la recursión pierde $O(u^2/L)$ a lo sumo, también si se usa Selberg. Esta pérdida local se multiplica por el producto de los $g(q)$ de los ancestros, pues el siguiente prefijo solo usa primos anteriores. Las listas de ancestros son estrictamente decrecientes y una lista determina el nodo. Los errores se suman con factor a lo sumo $\prod_{y<q\le Z}(1+g(q))\ll u$.

En el polinomio final, cada monomio tiene módulo a lo sumo $n^h$ y coeficiente de módulo $O((u+1)3^u)=L^{o(1)}$. En efecto, el desarrollo hasta entrar en una hoja de Selberg usa una lista estrictamente decreciente. Para un monomio fijado, la longitud de esa lista determina su prefijo de primos mayores. Los restantes aparecen en el cuadrado de la hoja si se usa. También se incluyen los términos constantes de los nodos. Las clases simultáneas son clases reducidas por el teorema chino de los restos. Por (1) con $B+2$ en vez de $B$, al sustituir la media independiente por la suma sobre $\mathcal B$ el error total es $O_B(nL^{-B})$, una sola vez. Esto vale para cualquier nivel con $n^h\le\sqrt n/L^{C(B+2)}$. Si un elemento no es coprimo con algún módulo, (1) ya ha cargado la diferencia en el término principal.

Tomemos por fin
$$
 H=\tfrac12-r/400,\qquad z=\tfrac14+3r/4,\qquad
 (H+\lambda r)/z=2+r/(400z).
$$
Se cumple $H\ge z$, $n^H\le\sqrt n/L^{C(B+2)}$ para $n$ grande y $s=(H+\lambda r)/z\in(2,3)$. En este intervalo $f(s)=\log(s-1)/(\ell s)$. La cota inferior $D_H(z)$ es por tanto $\gg r^2$ y el error $O(u^3/L)=o(r^2)$. Aplicando el párrafo anterior se obtiene (2).

## 6. Qué se puede comprobar en familias finitas

El archivo de control prueba la unicidad del producto de cruce con su primo extremo, incluidos los factores iguales, la doble separación por árboles, las igualdades de las constantes racionales y la construcción de los dos polinomios de criba en ejemplos pequeños. En particular compara la media calculada por el polinomio con una enumeración de todas las palabras binarias. No calcula los términos asintóticos del error en (1) o (2).

