# Ventanas de W y consultas aproximadas por fases reales

Codex, síntesis V′, ronda 9. Prueba escrita pendiente de arbitraje. Se obtiene V′ para un subconjunto adaptativo de consultas y una condición necesaria cuantitativa sobre las demás. Sigue sin demostrarse la cota para las consultas arbitrarias.

## 1. Resultado

Usamos la premisa V′ de global/ventanas.md, con las franjas de exponentes
$$ A=(0.369,0.3692],\quad B=(0.3693,0.3695],\quad T=(0.3698,0.370]. $$
A, B y T denotarán también las familias de primos correspondientes. Ordenar T por encima de B es importante. Sean $P,R$ extremos inferiores de dos celdas diádicas completas de A y B. Las consultas de T se agrupan por celdas $(Q,2Q]$, incluso en las fronteras. Con $\epsilon=10^{-5}$ tenemos $Q/r\ge n^{24\epsilon}$ para todo r de la celda R y todo n suficientemente grande.

Los primos de cada celda de A y B tienen residuos arbitrarios, representados por $1\le a_p\le p$, $1\le a_r\le r$. Para $e=(p,r)$, la fila $X_e$ se escribe
$$ x=a_p+p(h+rj),\qquad 0\le h<r,\quad 0\le j<K_e,\quad K_e=n/(pr)+O(1). $$
Aquí h depende de e y es el primer índice no negativo de la clase de r sobre la fila de p. Todos los índices de $X_e$ son consecutivos en j. Usamos los bloques I,J de m primos descritos en la nota de ventanas y $X=\bigcup_{e\in I\times J}X_e$.

Se fijan dos constantes $C\ge1$ y $E\ge0$. Para cada p y Q elegimos una lista de a lo sumo $n^\epsilon$ fases reales en $[0,1)$, común a todos los r de la celda R. Para cada e y Q elegimos libremente una fase $\theta_{e,Q}$ de esa lista y un entero $c_{e,Q}$ con $|c_{e,Q}|\le Cn/p$. Los datos pueden depender de ambas celdas y de los residuos, incluso de eventuales residuos en T. Para $q\in T\cap(Q,2Q]$ la consulta b está **admitida en e** si
$$ b\equiv a_p+p(c_{e,Q}+\lfloor\theta_{e,Q}q\rfloor+d)\pmod q,\qquad d\in\mathbb Z,\quad |d|\le E.\tag{1} $$
Basta una de las elecciones de d. También se permiten un número fijo de fórmulas (1) por fila y celda.

Para $Z\subset X$ sea $M_q^{\rm adm}(Z)$ el máximo sobre b del número de $x\in Z$ congruentes con b módulo q que están en alguna fila e del bloque que admite b. La elección de b en el máximo se realiza después de fijar todos los datos. En el caso de varias representaciones de x se cuenta **una** posición.

**Teorema.** Para todo $\eta>0$ fijo, en una proporción $\ge1-\eta$ de las parejas de bloques retenidos en cada pareja de celdas, existe $Z\subset X$ con
$$ |Z|\ge(1-o(1))|X|,\qquad
 \sum_{q\in T}M_q^{\rm adm}(Z)\ll_{C,E,\eta}|X|. \tag{2} $$
De hecho se controla la suma sobre q **y sobre todas las b admitidas**, no solo los máximos. La excepción de bloques es uniforme en tamaño y puede depender de los datos. El recorte Z no depende de la elección de las consultas posteriores.

Para la aplicación a W no hace falta que un mismo conjunto de clases globales en T esté descrito por (1) en todas las filas. Solo se mira si en los encuentros efectivos se pueden aproximar las etiquetas por estas fórmulas. En particular, son admisibles centros ordinarios con $\theta=0$ que, para cada fila y celda, estén en la clase de p y tengan altura $O(n)$. No se pide que el centro sea de la clase de r. La fase no nula permite desplazamientos dependientes del primo y las decisiones pueden ser distintas para cada una de las $\asymp\log n$ celdas de T.

## 2. Cota de la suma para p fijo

Fijamos p y Q, y escribimos $H=n/(pQ)$ y $K=n/(pR)$. Se tiene $H\le n^{0.262}$ para n grande y $K\gg n^{0.26}$. Los factores implícitos en las cotas pueden depender de C y E. El objetivo, con r recorriendo los primos de la celda R, es
$$ \sum_r\#\{(j,q):0\le j<K_e,\ q\in T\cap(Q,2Q],\ x\bmod q\text{ admitido en }e,\ j\notin Z^0_{e,Q}\}
 \ll \frac{K R}{\log^2 n}.\tag{3} $$
Los índices retirados se explican enseguida. En toda la demostración se puede contar con multiplicidad si hay varios posibles d.

Una coincidencia en (1) exige para algún $k\in\mathbb Z$, $|k|\ll H$,
$$ |(k+\theta)q-rj-(h-c)|\le E+1=:C_1.\tag{4} $$
Hemos suprimido los subíndices de c y $\theta$. Eliminamos los índices j que satisfacen $|rj+h-c|\le2Q+C_1$, llamados $Z^0_{e,Q}$. Son $O(1+Q/r)$ índices, y cubren todos los casos $|k+\theta|\le1$. Sumados en Q cuestan $O(n^{0.001}\log n)=o(K_e)$. Este paso evita concentrar muchos q sobre una sola posición del centro.

Para cada k restante aproximamos $\alpha=(k+\theta)/r$ por $a/b$ reducido, con
$$ 1\le b\le Y=\lfloor R n^{12\epsilon}\rfloor,\qquad |b\alpha-a|\le1/Y. $$
Lo permite el palomar de Dirichlet. Tenemos $a\ne0$ porque $|k+\theta|>1$ y $r<Y$. También $b<q$. Ponemos
$$ U=b/r+Q|b\alpha-a|,\qquad
 V=\min(Q/b,1/(r|b\alpha-a|)), $$
con segundo argumento infinito si la aproximación es exacta. Entonces $V\ge n^{10\epsilon}$ para n grande y $UV\le2Q/r$.

Para un acierto el entero $m=aq-bj$ es coprimo con b y cumple
$$ |m-b(h-c)/r|\le C_1 b/r+2Q|b\alpha-a|\ll U. $$
Fijado m, los q posibles están en una sola clase coprima módulo b. En la parametrización de esa clase el intervalo tiene longitud $O(V)$, porque $Q<q\le2Q$ y $|(b\alpha-a)q+m-b(h-c)/r|\le C_1 b/r$. Cada q determina j. Por la criba elemental (2) de union/CRIBA.md sobre la forma lineal de pendiente b, el número de soluciones para cada m es
$$ \ll Vg(b)/\log n,\qquad g(b)=b/\varphi(b).\tag{5} $$
En efecto se amplía cualquier intervalo más corto hasta longitud comparable a V. Los primos q superan la raíz de la longitud ampliada y $\log V\gg\log n$. No es necesario que el intervalo empiece cerca del origen.

Si $U\ge n^\epsilon$, la cantidad de m admisibles es $O(U/g(b)+\tau(b))=O(U/g(b))$ por inclusión-exclusión y las cotas uniformes $\tau(b)g(b)=n^{o(1)}$. Así cada k cuesta $O(Q/(r\log n))$. Es el coste regular también en los casos identificados en el siguiente apartado. Sumado sobre los $O(H)$ índices k y los $O(R/\log n)$ primos r da (3).

## 3. Pocos determinantes y promedio por la segunda etiqueta

Queda $U<n^\epsilon$. Se tiene
$$ |b(k+\theta)-ar|\le n^{-23\epsilon},\qquad n^{0.1}\le b\le 2R n^\epsilon.\tag{6} $$
La primera desigualdad se sigue de $Q/r\ge n^{24\epsilon}$. La cota inferior de b usa $a\ne0$ y $|k+\theta|\ll H\le n^{0.262}$. La superior viene del sumando $b/r$ de U.

Dividimos b en intervalos $(D,2D]$. A fase fija tomamos por Dirichlet $A/B$ reducido, $B\le Z_0=\lfloor n^{0.05}\rfloor$, $\Delta=\theta-A/B$ con $|\Delta|\le1/(B Z_0)$. Distinguimos tres casos.

1. Si $B\ge n^{4\epsilon}$, hay $O(D n^{-4\epsilon})$ enteros b que cumplen $\|b\theta\|\le n^{-23\epsilon}$. Al dividir en bloques de B enteros consecutivos, las posiciones en el círculo son las de un múltiplo completo de $1/B$ con una traslación común y error $\le1/Z_0$ en cada punto. La cuenta es $O((D/B+1)(1+B(n^{-23\epsilon}+1/Z_0)))$ y $D\gg n^{0.1}$.
2. Si $B<n^{4\epsilon}$ pero $D|\Delta|>n^{-6\epsilon}$, la misma cantidad es $O(D n^{-4\epsilon})$. En cada clase de b módulo B, la parte racional es fija y el desplazamiento varía a paso $B|\Delta|$. El número es a lo sumo
$$ O\big(B(1+D|\Delta|)(1+n^{-23\epsilon}/(B|\Delta|))\big). $$
Dividiendo por D se obtiene la cota anunciada porque $B|\Delta|\le1/Z_0$.
3. En el caso restante $|b\Delta|\le2n^{-6\epsilon}$. Por (6) y $B<n^{4\epsilon}$ se debe tener $b(k+A/B)=ar$ exactamente. Como $0<|Bk+A|<r$ y $(Bk+A,B)=1$, la fracción reducida fuerza $b=Br$. Ahora $U\ge B$. En el intervalo de m de longitud $O(U)$ hay $O(U/g(B))$ enteros coprimos con B por partición en períodos completos y a lo sumo uno incompleto. Además $g(Br)\le2g(B)$. Esto da el coste regular de §2 por k. No se pierde un factor $\log\log n$ en los denominadores racionales.

Para los dos primeros casos, fijados $b,k,\theta$, el primo r divide el entero más cercano a $b(k+\theta)$, no nulo por (6) y de magnitud a lo sumo una potencia fija de n. Por tanto hay solo $O(1)$ posibles r. Este es el uso de una fase compartida, y no depende de la traslación c ni de los residuos de r. Por (5), con $V\le Q/b$ y $U<n^\epsilon$, cada terna $b,k,r$ cuesta $O(n^\epsilon Qg(b)/(D\log n))$. El numerador a ya lo determina (6). Para una fase y un D, el total es
$$ \ll H\,(Dn^{-4\epsilon})\,n^\epsilon Q n^{o(1)}/(D\log n). $$
Incluso multiplicando por $n^\epsilon$ fases y $O(\log n)$ intervalos diádicos es $o(HQ/\log^2 n)=o(KR/\log^2 n)$. En el coste regular **no** se multiplica por la lista de fases porque se elige una sola por r y Q. Esto prueba (3).

## 4. Paso a los bloques y a W

Sumamos (3) sobre las $O(\log n)$ celdas de T y sobre p en la celda P. El coste es $O(\pi_P\pi_R n/(PR))$ donde $\pi_P,\pi_R$ cuentan primos en las respectivas celdas. Se usa el teorema de los números primos. Para la criba de §2 no bastaría un coste uniforme por fila de orden K por cada Q.

En cada bloque retiramos de X la unión de los puntos correspondientes a $Z^0_{e,Q}$ en todas sus filas y celdas. El coste es $o(m^2 n/(PR))$. El conjunto original tiene cardinal comparable a $m^2 n/(PR)$ porque dos filas se solapan a lo sumo en un punto y $m^4=o(m^2 n/(PR))$. La suma de esos tamaños sobre los bloques retenidos es $\gg\pi_P\pi_R n/(PR)$ por el recuento elemental de ventanas. Cada aparición en una consulta admitida del conjunto restante Z se carga a una pareja $(e,j)$ distinta dentro de esa consulta, y para una misma posición y q solo hay un b posible. Puesto que cada e pertenece a un único bloque, Markov prueba (2).

**Qué queda para V′.** En el bloque original, digamos que una aparición de $x\in X$ en una consulta $(q,b)$ escapa si ninguna de sus representaciones la admite. Sean $M_q^{\rm esc}$ los máximos tras contar solo esas apariciones. Basta hallar alguna elección de listas y fórmulas para la que una fracción positiva fija de las parejas de bloques de cada pareja de celdas tenga un subconjunto $Z'$ de tamaño comparable a X con $\sum_{q\in T}M_q^{\rm esc}(Z')\ll|X|$. En efecto, se aplica (2) con una excepción de bloques menor que la mitad de esa fracción y se intersecta con Z. Los máximos ordinarios se acotan por la suma de ambos tipos. La necesidad recíproca es trivial. Este paso separa una parte de las consultas ya controlada y deja un problema abierto que puede conservar toda la dificultad de V′.

**Condición necesaria en el problema W.** Tomemos ahora clases arbitrarias en toda la banda $n^{0.369}<p\le n^{0.370}$. Sobre las filas de las celdas completas de A y B, sin necesidad de descartar bloques, usemos la medida que da peso $1/n$ a cada $(p,r,x)$ con $x\in X_e$. Su masa se mantiene separada de cero por Mertens. Denotemos por $d_T(x)$ el grado en T y por $d_e^{\rm adm}(x)$ la parte que admite (1) en esa fila. Para $x$ fuera del recorte de su fila, (3) sumada sobre las celdas da $\int d_e^{\rm adm}\ll1$. El recorte tiene masa $o(1)$ aun sumando todas las celdas.

Escribamos $w=W/n$, con W la redundancia de la banda entera, $v=0.370$. Entonces
$$ \boxed{\int \frac{1+d_e^{\rm adm}(x)}{1+d_T(x)}\ll_{C,E}\sqrt{w+n^{2v-1}}+o(1).} \tag{7} $$
En efecto, si $d_S=d_A+d_B$, $s=\sum_{p\in A\cup B}1/p$, $t=\sum_{q\in T}1/q$, $\lambda=s/t$ y $g_S=(d_S-1)_+$, y análogamente para T, el resto chino da
$$ \|g_S-\lambda g_T\|_2^2\le(1+\lambda)^2 n^{2v-1}+2\lambda w. $$
Se usan las medias sobre posiciones, y que en el producto $d_Sd_T$ se pierde a lo sumo la redundancia de la posición al reemplazar los grados por sus excesos. Como $d_A d_B\le g_S^2+g_S$ y $g_T^2/(1+d_T)\le g_T$, la integral de $1/(1+d_T)$ es $O(w+n^{2v-1})$. Fuera del recorte, Cauchy aplicado a $\sqrt{1+d_e^{\rm adm}}$ y $\sqrt{1+d_e^{\rm adm}}/(1+d_T)$ da (7), pues $d_e^{\rm adm}\le d_T$. En el recorte el integrando no supera uno.

Por consiguiente, si $W=o(n)$ en una sucesión, en casi toda la medida de parejas la multiplicidad T tiende a infinito y la fracción admitida tiende a cero en medida. Esto se aplica a cualquier elección adaptativa del modelo, con cotas uniformes. En sentido positivo, basta que una elección explique una fracción fija del grado en una masa fija de parejas con grado positivo para forzar pérdida lineal. No se ha demostrado que tal elección exista para clases arbitrarias.

## 5. Dos familias independientes por fila

Tanto (2) como (7) se mantienen al añadir un número fijo de fórmulas de los dos tipos siguientes, sin lista compartida. Todas las constantes pueden depender de ese número fijo. Usamos D para denominadores positivos, sin relación con el parámetro diádico del §3.

**Fase racional.** En (1) se puede elegir en cada fila y celda una fase racional $A/D\in[0,1)$ reducida de denominador $D\le n^{20\epsilon}$. Se aplica el §2. Si se llega a (6), se tiene $|b(Dk+A)-arD|\le n^{-3\epsilon}<1$, luego el entero es cero. Como $0<|Dk+A|<r$ y $(Dk+A,D)=1$, se obtiene $b=Dr$. El caso 3 del §3 da la cota regular por k, sin promedio en r.

**Centro racional.** La fórmula, con $(A,D)=1$, $D\le n^{20\epsilon}$ y $|A|\le CDn/p$, es
$$ D(b-a_p)\equiv p A\pmod q. $$
En coordenadas de x, el centro es $a_p+pA/D$. Su tamaño es $O_C(n)$ y su reducción módulo p coincide con la etiqueta de p. Se pueden elegir A y D por fila y celda sin ninguna coherencia adicional. Si $x=a_p+p(h+rj)$ acierta, entonces
$$ m q=D(h+rj)-A,\qquad |m|\ll_C D H<r. $$
Se suprime a lo sumo un índice j por fila y celda, el de $m=0$. En los restantes $(m,Dr)=1$ por reducción módulo D y por el tamaño de m. Dado m, los primos q caen en una clase fija módulo Dr que, si hay soluciones, es coprima porque $q>Dr$. Cada q determina j. Como $Q/(Dr)\ge n^{4\epsilon}$, la misma criba del §2 da $O(Qg(Dr)/(Dr\log n))$ soluciones por m. Hay $O_C(DH/g(D))$ enteros m coprimos con D en el rango por partición en períodos. Se usa $g(Dr)\le2g(D)$ y resulta el coste $O_C(HQ/(r\log n))$ por fila y celda. La suma prueba (3) con el recorte indicado.

En ambas extensiones se puede elegir la fórmula que mejor cubra los encuentros para cada fila y celda, antes de sumar. No se puede invocar esta prueba para un centro que sea arbitrario módulo p, ni permitir una elección distinta por cada primo q dentro de una celda.
