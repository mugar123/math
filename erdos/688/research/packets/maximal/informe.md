# B-81 · Máximos de sumas cortas

Codex, asiento maximal, 26 de diciembre de 2026. Argumentos escritos para revisión. El máximo con origen completamente libre sigue abierto aquí.

## Qué se obtiene

* En el promedio modular sin máscara se pueden elegir, para **cada** p, hasta $K\le P^{1/k-\delta}$ centros cualesquiera después de ver la función. Cada paso elige su propio centro y puede mover el inicio hasta $O(H)$ lugares a ambos lados de él a lo largo de la progresión. El promedio de los máximos absolutos tiende a cero. Aquí $H\asymp P^\eta$, $0<\eta<1$, $k=\lceil 2/\eta\rceil$ y $\delta>0$ es fijo. Vale también con pasos primos $q\asymp Q$ si $Q$ es una potencia fija de P mayor que P. Para $H\asymp P$ se da abajo una cota incluso con origen libre.
* Con una máscara arbitraria común a los módulos, y aun con signos por pareja $(p,q)$, se pueden elegir $K\le P^{1/(2k)-\delta}$ centros por p si los índices se cuentan desde el centro, con $Q\ge 4P^2$. Se detalla la variante con índices desplazados. Ambas estimaciones usan los productos de enteros cortos y la criba en el promedio sobre p.
* Para las clases enteras se obtiene un criterio diferente que admite listas mucho mayores. Sea $P=n^\theta$, $Q=n^b$, $H=n/Q$, $2\theta<b<1$, $R=\#\{P<p\le 2P\}$. Para cada p márquense hasta K residuos, sin relación exigida entre módulos. Basta que en cada fila considerada haya una fracción fija positiva de módulos en los que **algún** término esté marcado. El índice puede variar con el módulo. Si $KH^2=o(R)$, esas filas aportan discrepancia despreciable incluso con máscara común arbitraria. En $\theta=0.36$, $b>0.89$ se admite $K=n^{0.14}$ y, para b fijo, todo exponente menor que $2b-1.64$. Este criterio no presupone una lista global de enteros. La deduce para las filas cubiertas por el criterio.

Las dos primeras conclusiones no imponen compatibilidad entre orígenes para módulos distintos. La tercera aprovecha una clase por q y controla la discrepancia tras sumar en q, sin signos libres por pareja. Ninguna usa como premisa un resultado de B-76.

## 1. Criba de dilataciones con pesos

Usamos promedios uniformes. Las letras p y r recorren los primos en $(P,2P]$ y d recorre las unidades módulo p. Se usa $R\asymp P/\log P$ por el teorema de los números primos. Tomamos H entero, redondeando si hace falta. Para $|w_j|\le1$, $1\le j\le H$, y $|t|\le CH$ entero, sea
$$
 B_p(t,w)=\max_{\chi\ne 1}\left|H^{-1}\sum_{j=1}^H w_j\chi(j+t)\right|
$$
con caracteres multiplicativos extendidos por cero. Para una lista común no vacía de J desplazamientos de este rango,
$$
 \mathbb E_p\max_t B_p(t,w)^2\le (J/P)^{1/k}P^{o(1)}. \tag{1}
$$
La estimación es uniforme en los pesos, que deben ser los mismos al promediar en p.

En efecto, para cada t se eleva la suma sin normalizar a k y se recogen los productos enteros no nulos m con su signo. Los coeficientes $b_m$ tienen suma de módulos a lo sumo $H^k$ y máximo $P^{o(1)}$ por la cota elemental del divisor de orden fijo, pues cada factorización positiva admite a lo sumo $2^k$ signos. Para recordar esa cota, $\binom{a+k-1}{k-1}\le k^a$ para cada exponente a, absorbible por $\ell^{\epsilon a}$ para primos $\ell$ grandes, y para los finitos restantes el crecimiento polinómico en a deja un factor constante. Todos los factores no nulos son unidades para P grande y $|m|\le N=((C+1)H)^k$. Si $M_u=\sum_{m\equiv u\bmod p}b_m$, la ortogonalidad da
$$
 \sum_{\chi\ne1}\left|\sum_m b_m\chi(m)\right|^2
 =(p-1)\sum_u|M_u|^2-|\sum_m b_m|^2
 \le \sum_{a=1}^{p-1}\left|\sum_m b_m e(am/p)\right|^2,
$$
donde $e(x)=\exp(2\pi i x)$. El lado derecho sumado en p es $\ll(P^2+N)\sum_m|b_m|^2$. En efecto, los puntos están separados por $1/(4P^2)$ en el círculo. En cada intervalo disjunto de esa longitud centrado en uno de ellos, $|S|^2$ en el centro se acota por su media más la integral de $2|SS'|$, para $S(x)=\sum b_m e(mx)$. Sumar y aplicar Cauchy y Parseval da la cota. Como $H^k\gg P^2$, al dividir por $H^{2k}$ queda $P^{o(1)}$ para la suma de las potencias $2k$ en p y caracteres no principales. Sumar en t, dividir por R y usar la concavidad da (1).

Para cualquier centro $c\in\mathbb F_p$ y f de media cero, $|f|\le1$, escribimos
$$
 A_{p,c,t}(d,w)=H^{-1}\sum_{j=1}^H w_j f(c+(j+t)d).
$$
Entonces
$$
 \mathbb E_d |A_{p,c,t}(d,w)|^2\ll B_p(t,w)^2+H^{-2}+p^{-2}. \tag{2}
$$
En las unidades la función $x\mapsto f(c+x)$ tiene media $-f(c)/(p-1)$ y norma cuadrática a lo sumo uno. Desarrollarla en caracteres multiplica cada componente no principal por su suma ponderada normalizada. Parseval da (2) al añadir la media y el posible término $j+t=0$. En particular la cota no depende de c.

Se puede tomar un máximo sobre intervalos de índices I dentro de la suma, con divisor H fijo. La expansión aditiva de $1_I$ en el ciclo de longitud H tiene coeficientes acotados por $u_l=2/(1+\min(l,H-l))$ para $0\le l<H$, por suma geométrica. Así el máximo es a lo sumo $\sum_l u_l|A(d,w e(l\cdot/H))|$. Cauchy ponderada cuesta $O(\log^2(2H))$ en el segundo momento tras usar (1) y (2). En consecuencia, dadas hasta K parejas $(c,t)$ por p con t en la lista común,
$$
 \mathbb E_{p,d}\max_{(c,t),I}|A_{p,c,t}(d,w1_I)|^2
 \le K (J/P)^{1/k}P^{o(1)}. \tag{3}
$$
Se ha sumado sobre las K opciones después de elevar al cuadrado. El máximo en t de (1) se usa sobre las cotas espectrales después de promediar en d.

## 2. Máximo sin máscara y longitudes

Si no hay pesos, los intervalos en $[-CH,CH]$ se dividen en parte positiva, negativa y cero. Para las negativas se cambia d por $-d$. Aplicamos (3) con $t=0$, $J=1$, longitud $\lceil CH\rceil$ y los K centros, absorbiendo los cocientes constantes de longitudes. El cero cuesta $1/H$. Esto prueba la primera afirmación por Cauchy, incluido el máximo sobre todos los desplazamientos indicados. Al pasar a primos $Q<q\le2Q$ se pierde como mucho $O(\log Q)$ en la media cuadrática porque cada clase se repite a lo sumo $Q/p+1$ veces y hay $\asymp Q/\log Q$ primos. Se admiten elecciones distintas incluso para q congruentes.

El divisor H controla sumas parciales en la escala de la fila. Para dividir por la longitud real L comparable a H basta un factor constante. Para todas las longitudes $P^{\eta_0}\le L\le P^{\eta_1}$ con $0<\eta_0\le\eta_1<1$, se suman los controles de los máximos en bandas diádicas con $k=\lceil 2/\eta_0\rceil$ y el mismo margen fijo en K, exigiendo desplazamientos $O(L)$ en cada banda. La pérdida logarítmica es absorbible. No se puede pedir cancelación normalizada para $L=1$.

Para origen libre hay además un argumento elemental cuando $H\gg\sqrt p$. Si $U(a,d)$ es la media de H términos, $\mathbb E_{a,d}|U|^2\le 1/H$ porque dos términos distintos son uniformes sin reemplazo. Para un d con máximo M, desplazar el inicio hasta $\lfloor MH/4\rfloor$ pasos deja módulo al menos $M/2$. Luego $\mathbb E_d M^3\le16p/H^2$. Esto da convergencia si $H/\sqrt p\to\infty$, también para pasos primos si $p\log Q/H^2\to0$ en el régimen anterior.

## 3. Una máscara por fila con elecciones modulares independientes

Para cada q y p se elige una de las parejas de (3), un intervalo $I_{p,q}$ y un escalar $|s_{p,q}|\le1$. Sea
$$
 G_q(j)=\mathbb E_p s_{p,q}1_{I_{p,q}}(j) f_p(c_{p,q}+(j+t_{p,q})q).
$$
Si $Q\ge4P^2$ es de crecimiento polinómico en P,
$$
 \mathbb E_{q,j}|G_q(j)|^2\le 1/R+ K(J/P)^{1/(2k)}P^{o(1)}. \tag{4}
$$
En particular se puede insertar cualquier máscara $|m(q,j)|\le1$ en la media de G. Para J fijo basta $K\le P^{1/(2k)-\delta}$. Si las K parejas por p tienen desplazamientos arbitrarios en $[-CH,CH]$, basta $K\le P^{(1-\eta)/(2k)-\delta}$ usando $J=O(H)$. Aquí cada desplazamiento cuenta como parte de una pareja.

Para probarlo expandimos el cuadrado y cobramos la diagonal por $1/R$. Para $p\ne r$, acotamos la correlación en j en módulo por el máximo sobre las dos listas y un único intervalo, la intersección. Llamemos Z a ese máximo. El promedio en q de $Z^2$ se acota por $O(\log Q)$ veces el promedio sobre dos unidades independientes d y e módulo p y r por el teorema chino y $Q/(pr)+1\le2Q/(pr)$. Para r, e y una opción de r fijos, la función conjugada de esa opción en j es un peso w independiente de p y d. Al sumar sobre p distintos de r se puede mayorar por la suma sobre todos los p de (3), añadiendo un término no negativo. Sumar sobre las K opciones de r da $\mathbb E_{p,r,q}1_{p\ne r} Z^2\le K^2(J/P)^{1/k}P^{o(1)}$. Cauchy demuestra (4). Esta prueba permite que las elecciones dependan de q entero y de todos los datos. El intervalo común de índices puede comenzar en cero al cambiar la convención de t en una unidad.

## 4. Clases enteras que encuentran listas pequeñas

Sea $\mathcal Q$ cualquier subconjunto de los primos de la banda, cada uno con una clase $a_q\bmod q$. Escribimos $N_Q$ para el número de primos de la banda completa y $D(x)=\sum_{q\in\mathcal Q}1_{x\equiv a_q\bmod q}$ en $[1,n]$. Para cada p se da $C_p\subset\mathbb F_p$, $|C_p|\le K$. Para cada q considerado se permite una lista $X_q$ de a lo sumo T enteros de módulo $\le n^A$, con A fijo, todos congruentes con $a_q$ módulo q. Se supone que
$$
 \#\{p:\exists x\in X_q,\ x\bmod p\in C_p\}\ge\rho R \qquad(q\in\mathcal Q) \tag{5}
$$
para $0<\rho\le1$ fijo. Se pueden usar todos los términos de la clase con $T=\lceil H\rceil$, o incluso prolongaciones. En lo sucesivo $T\ge H$, $KT^2=o(R)$ y $2\theta<b<1$. Si $0\le w\le D$ es cualquier máscara, con $S=\sum_x w(x)$,
$$
 V(w)=\sum_p\sum_{u\bmod p}\left|\sum_{x\equiv u\bmod p}w(x)-S/p\right|
 =o(R N_Q H). \tag{6}
$$
Todas las cotas son uniformes en listas, filas y máscara. En particular la hipótesis solo tiene que valer salvo $o(N_Q)$ filas, ya que cada fila cuesta $O(RH)$ en V. Si interesa el promedio de una selección de densidad positiva, la normalización por su propio número de filas es equivalente.

**Recuento de centros.** Dos enteros distintos en el rango ampliado coinciden a lo sumo en B módulos p y en B módulos q, con B constante, pues el producto de los primos correspondientes divide una diferencia no nula de módulo $\le 2n^A$ (aumentamos A a uno si hace falta). Sea Y el conjunto de enteros del rango que aciertan al menos t módulos, $L=|Y|$ y U el número total de aciertos de Y. Sumar los cuadrados de las ocupaciones de las casillas $(p,u)$ con $u\in C_p$ da
$$
 U^2\le RK\big(U+B L(L-1)\big),\qquad U\ge tL.
$$
Para $t^2\ge2BRK$ se deduce $L\le2RK/t$, absorbiendo el término cuadrático.

Con $t=\rho R/(2T)$ se cumple esa condición para n grande. Cada $X_q$ contiene al menos un punto de Y, pues los demás juntos cubren menos de $\rho R/2$ módulos si hay alguno y cero si no hay ninguno. A lo sumo $B\binom L2=O_\rho((KT)^2)$ filas contienen dos puntos distintos de Y, contando solo los que están en $X_q$. Esto es $o(N_Q)$ porque $KT\le R$ para n grande y $2\theta<b$. En cada fila restante el único punto de Y en la lista acierta al menos $\rho R/2$ módulos. Repetir el recuento con ese umbral deja un conjunto Z de a lo sumo $4K/\rho$ enteros que sirve para todas las filas restantes.

**Paso a la discrepancia.** Se quitan las filas excepcionales y una posición por fila restante si su centro elegido coincide con una posición de la fila en $[1,n]$. La masa retirada es $O_\rho(H(KT)^2+N_Q)=o(N_QH)$. Para w se puede truncar a la multiplicidad restante, con un coste en V a lo sumo dos veces R por unidad retirada por la desigualdad triangular, incluido el cambio de media. Para cada posición y que queda, cada centro $z\in Z$ puede explicar a lo sumo B filas porque $q\mid y-z\ne0$. La multiplicidad restante está acotada por $B|Z|$. Para el peso truncado v obtenemos $\sum v^2\ll_\rho K N_Q H$. Cauchy, Parseval en cada p y la misma separación del §1 dan
$$
 V(v)^2\le R\sum_p\sum_{a=1}^{p-1}\left|\sum_x v(x)e(ax/p)\right|^2
 \ll_\rho R(n+P^2)K N_Q H.
$$
Dividiendo por $(RN_Q H)^2$ queda $O_\rho(K\log n/R)=o(1)$ porque $T\ge H=n^{1-b}$. Esto demuestra (6). Para una banda de exponentes compacta con márgenes fijos en las desigualdades de potencias, las estimaciones son uniformes y se pueden sumar sobre los bloques diádicos, pues $N_QH\asymp n/\log n$.

**Lectura del criterio.** Por ejemplo, se pueden repartir los q de forma equilibrada entre K enteros distintos de $[1,Q]$ con $K\to\infty$ en el rango permitido, tomar su clase respectiva y marcar sus residuos solo en la mitad de los p. Se satisface (5) con $\rho=1/3$. Ningún entero de altura polinómica explica una fracción positiva de filas, por la misma cota B de divisores aplicada a los demás centros. Tampoco se exige que casi todos los módulos acierten. La conclusión estructural sí fuerza, salvo pocas filas, que una fracción positiva acierte en un mismo término por fila cuando las listas son tan pequeñas.

Por tanto, si hay discrepancia de orden $RN_QH$, para cualquier elección de las listas permitidas se puede eliminar toda la parte que satisface (5) y conservar el orden de la discrepancia en el resto. Esto usa la subaditividad de V y la descomposición del peso entre las dos multiplicidades. Queda justamente el caso en que se evitan las listas pequeñas en la mayoría de los módulos. Un sesgo sobre conjuntos de densidad constante no suministra (5) con estos tamaños de K. Además, (6) no permite reemplazar V por la media de los máximos absolutos con signos por pareja.

## 5. Control finito y límites de la evidencia

En esta carpeta, `python3 verificar.py` dio `CONTROL_OK` y código 0. La ejecución limitada por packet_gate figura en `gate0_receipt.json`. Con `python3 verificar.py --self-test` se sustituye por cero la cota superior de la energía de las dilataciones y se obtuvo código 10 con `VIOLATION: energía de dilataciones` para p igual a 5, energía 16 y cota restaurada 176. El código decide con enteros. Las impresiones decimales de exponentes son orientativas.

* Para H igual a 3, 8, 31 y 127 se comprobaron los momentos de productos positivos con tres pesos y k de 1 a 3 (hasta 2 para 127), con P igual a 7, 17, 67 y 257 respectivamente. Se contrasta el carácter cuadrático con la suma sobre no principales calculada por clases y se comprueba la cota de separación. Fueron 423 casos de momentos.
* Para p igual a 5 y 7 se recorrieron todas las funciones ternarias equilibradas, pesos de tres signos y desplazamientos de −1 a 1. Se comprobó la versión de (2) para la componente centrada sobre unidades, mayorando el máximo espectral por la suma de cuadrados no principales, en 10656 casos. Se cotejaron 27 identidades de independencia por el teorema chino en períodos completos.
* Se comprobaron 66 ejemplos de la desigualdad de ocupaciones y una familia de 238 filas con tres centros y una fila excepcional. La carga máxima restante fue dos. Se comprobaron los márgenes de exponentes en cuatro valores de b.

Estas comprobaciones prueban solo las instancias ejecutadas. Sin auditoría global, Lean, lean_gate ni revisión entre familias en este encargo. No se resuelve el caso modular libre para potencias pequeñas, la discrepancia general de las clases ni Erdős 688.
