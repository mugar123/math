# B-137 · Reparar con saltos de uno o varios múltiplos de un primo

Codex, agente sesgoreparar, 26 de diciembre de 2026. Argumento de autor para revisión. Se usan [UR](../reparar/informe.md) y [UY](../doblereparacion/informe.md) con sus precisiones de [UR](../reparar/alcance.md) y [UY](../doblereparacion/alcance.md).

## 1. Garantía para dos paridades

Fijemos $0<b<a<1$, $L=\log n$, $Q=n/L$, $\alpha=b/a$, $t=1-\alpha$, $R=t+\alpha\log\alpha=\alpha\Phi(\alpha)$. Para una sucesión de asignaciones de una clase por primo $n^a<p\le n$, sean $H$ los huecos en $[1,n]$ y $|H|/Q\to c<\infty$. Sea $h_n(b)$ el mínimo al permitir $n^b<p\le n$. El caso $c=0$ ya lo resuelve UR. Supongamos $c>0$ y proporciones límite de las dos paridades con menor proporción $q\in[0,1/2]$. Imponemos la condición sectorial (S) del §2 con $m=2$.

Definamos
$$
 u=\alpha c,\quad v=qu,\quad G=t^2,\quad J=t^4/2,
 \quad T=t^4(1+2\alpha),\quad \rho=J/T.
$$
Se obtiene, escribiendo $[x]_+=\max(x,0)$,
$$
 \frac{h_n(b)}Q\le [u-R-\beta]_++o(1),\qquad
 \beta=\min\{u/2,G,v+J,(1-\rho)v+\rho G\}.
$$
Con margen estricto $u<R+\beta$ hay cobertura completa eventualmente. Como $G>R$, basta
$$
 \boxed{\displaystyle
 c<C(q)=\frac1\alpha\min\left\{2R,\frac{R+J}{1-q},
 \frac{R+\rho G}{1-(1-\rho)q}\right\}.}
$$
La función es continua y no decreciente. Como $J<t^2/2<R<G$ (serie de UR y $-\log\alpha>t$), se tiene $C(0)=\Phi(\alpha)+J/\alpha$ y $C(1/2)=2\Phi(\alpha)$. En particular, incluso con una sola paridad hay mejora estricta. Para $\alpha=1/2$ el incremento mínimo es $1/16$. La pérdida frente a la duplicación es exactamente $2\Phi-C(q)$ para esta garantía, sin pretensión de optimalidad. La igualdad en el umbral garantiza solo $o(Q)$ huecos por este argumento.

## 2. Autocorrelación por sectores

Sea $m\ge2$ fijo, $H_i=H\cap B_i$, $B_i=\{1\le x\le n:x\equiv i\pmod m\}$, $|H_i|/Q\to c_i$, $u_i=\alpha c_i$. Para los sectores activos $c_i>0$ y todo intervalo racional fijo $I\subset[0,1]$ semiabierto, definamos $I_n=\{x\in[1,n]:x/n\in I\}$ en enteros,
$$
 d_i=|H_i|/|B_i|,\quad g_{i,I}=(1_{H_i}-d_i1_{B_i})1_{I_n},\qquad
 \mathcal E(g)=\sum_z\left(\sum_x g(x)g(x+z)\right)^2.
$$
Pedimos, extendiendo por cero,
$$
 \mathcal E(g_{i,I})=o(n^3/L^6). \tag{S}
$$
Los sectores inactivos aportan $o(Q)$ huecos y se omiten en las parejas. Para un margen fijo bastan los intervalos de una malla fija suficientemente fina. Por $|\sum g|^4\le 2n\mathcal E(g)$ se tiene $|H_i\cap I_n|=(c_i|I|+o(1))Q$. También $\mathcal E(1_{H_i\cap I_n})=O(n^3/L^4)$ por expansión de la suma de media y error, aplicando a cada término la desigualdad de UY
$$
 \sum_z |\mathrm{corr}(A,B)(z)|^2\le
 \sqrt{\mathcal E(A)\mathcal E(B)},\qquad
 \mathrm{corr}(A,B)(z)=\sum_x A(x)B(x+z).
$$
La media tiene energía $O(d_i^4 n^3)$.

(S) permite el sesgo que excluye (E) de UY. Si $c_0\ne c_1$ para $m=2$, la suma alternada del indicador centrado global en todo el intervalo es $(c_0-c_1+o(1))Q$. Su cuarta potencia está acotada por $2n$ veces la energía global, por Cauchy aplicado a las correlaciones con signo $(-1)^z$. Así falla (E). Como ejemplo abstracto compatible con (S), seleccionar independientemente cada punto de $B_i$ con probabilidad $mc_i/L$ para $n$ grande. El cálculo de UY §3 da energía esperada $O(n^2)$ centrando en esa probabilidad y error de media empírica $O(n^{-1/3})$ con alta probabilidad. Para cada familia finita vale (S) en probabilidad, y una diagonalización da sucesiones deterministas para todos los intervalos racionales. Esto no construye una asignación. En el caso de un solo sector sin subdividir ($m=1$), la misma prueba de transferencia de abajo relaja el exponente 7 de (E) a 6.

## 3. Transferencia con saltos $dp$

Usamos la reserva finita de UY §§1–2. Para $s=p/n\in(1/(k+1),1/k]$, $1\le k\le K$, la probabilidad asintótica de utilización es $f(s)=f_k=t^k(1+k\alpha)$ y la de libertad es $t^{k+1}$. La masa libre $R_K=\sum_{k=1}^K t^{k+1}/(k(k+1))$ tiende a $R$. Las aristas admitidas son $(x,y,p)$ con $x<y$ en $H$ y $y-x=dp$ para un conjunto fijo finito de enteros $d\ge1$. Los extremos pertenecen a la misma clase módulo $p$. El recuento de UY deja a lo sumo $[|H'|-F-M]_+$ huecos tras un emparejamiento de tamaño $M$, con $H'$ los supervivientes de la criba nueva y $F$ las filas libres. El criterio (C) de UY sigue sirviendo. Dos vértices determinan a lo sumo dos aristas por cada $d$, de modo que la carga de pares es $O(\max w_e)=o(1)$ para pesos pequeños. No cambia la independencia asintótica de sucesos disjuntos ni el redondeo de UY.

Para $m=2$ solo hay una clase unitaria $r=1$ para $p$ y usamos el teorema de los números primos como UY. Para el módulo general usaremos además el **teorema de los números primos en progresiones de módulo fijo**, en la forma
$\#\{p\le X:p\equiv r\bmod m\}\sim X/(\varphi(m)\log X)$ para $(r,m)=1$. No se necesita uniformidad en $m$. Es el único insumo aritmético adicional. Escribamos $\theta=1/\varphi(m)$.

Un tipo $(i,j,r,d)$ exige $x\in H_i$, $y\in H_j$, $p\equiv r\bmod m$, $j-i\equiv dr\pmod m$ y $u_i u_j>0$. En cada tipo damos peso $A(X,Y)/D$ con $D=n/L^2$, $X=x/n$, $Y=y/n$, $A$ no negativa, continua a trozos por bandas como en UY, con soporte interior en $0<X<1/2<Y<1$ y $s=(Y-X)/d$ reservado. Para una celda rectangular y una banda, las cargas de (C) quedan, con error absoluto total $o(Q)$ en cada lista,
 
| Vértice | Contribución del tipo |
|---|---|
| $x$ | $\theta m u_j\int A(X,X+ds) f(s)\,ds$ |
| $y$ | $\theta m u_i\int A(Y-ds,Y) f(s)\,ds$ |
| $p$ de clase $r$ | $m u_i u_j\int A(X,X+ds)\,dX$ |

En efecto, para el error al fijar $x$ sumamos los valores absolutos de $\sum_{p\in P}g_{j,J'}(x+dp)$ sobre $x\in H_i\cap I_n$, donde $P$ restringe banda y clase y $J'$ es la celda del otro extremo. Absorber los signos de estas sumas en un indicador firmado $B$ de los $x$. Por Cauchy en $p$, inyectividad de $p\mapsto dp$ y $\mathcal E(B)\le\mathcal E(1_{H_i\cap I_n})$, el error antes de dividir por $D$ es a lo sumo
$$
 |P|^{1/2}\big(\mathcal E(B)\mathcal E(g_{j,J'})\big)^{1/4}
 =o(n^2/L^3)=o(QD).
$$
Para $y$ se usa $-dp$. Para $p$ reemplazar sucesivamente ambos indicadores de huecos por sus medias sectoriales. Cada error es una correlación de un $g$ con el otro indicador o su media, sumada en valor absoluto en $dp$. La misma cota sirve. Las medias cuentan, para $p$ fijo, la longitud de intersección en enteros dividida por $m$ con error $O(1)$ en el número de puntos de la progresión. Para $x$ o $y$ fijo la congruencia del compañero se cumple automáticamente, y los primos se cuentan en intervalos trasladados con error uniforme $o(Q)$ por malla fija y monotonía. Como $d_i=(mc_i+o(1))/L$, resultan las tres líneas. Las aproximaciones continuas siguen por escalones como en UY §3, pues el peso bruto en cada banda es $O(Q)$ para $A=1$.

Por tanto podemos prescribir para cada tipo una densidad de masa de parejas
$$
 M_{ijrd}(X,Y)=\theta m u_i u_j f((Y-X)/d) A(X,Y)/d.
$$
Basta que las marginales totales de cada sector en sus respectivas mitades sean a lo sumo $u_i$ por unidad de longitud, y para cada $r$ que
$$
 \sum_{i,j,d} d\int M_{ijrd}(X,X+ds)\,dX\le \theta f(s). \tag{P}
$$
En efecto, la primera condición divide las cargas de los extremos por su capacidad, y la segunda corresponde a la tercera línea. La masa $B/Q$ de (C) tiende a la suma de integrales de $M$ por cambio $Y=X+ds$ y recuento de primos. En soporte de reserva fija se despeja $A$ con denominadores acotados lejos de cero. Se obtiene la cota con $R_K$ y la masa realizada, pasando luego a aproximaciones arbitrariamente próximas con parámetros fijos antes de $n$.

## 4. Capas y reparto de primos

Una capa de altura $h$ en $\ell<s<1/d-\ell$, $0<\ell<1/(2d)$, consume esa altura en (P) y aporta masa $h(1/d-2\ell)$ con marginales uniformes en ambas mitades. En efecto, por la construcción esférica de UY §4 tomar $X,Y$ uniformes en sus mitades con diferencia uniforme en $(d\ell,1-d\ell)$ y multiplicar la ley por esa masa. La variable $s=(Y-X)/d$ tiene la densidad pedida. Para rigor con densidades continuas se truncan primero las sumas de capas a un número finito, se contrae cada intervalo de diferencias en $3\eta$ por extremo ajustando su masa a la misma altura, se añaden ruidos independientes de soporte $[-\eta,\eta]$ y se recorta continuamente al interior de las mitades como en UY. La densidad en $s$ queda por debajo de la capa original y cada marginal por debajo de dos veces la masa original. La pérdida tiende a cero. Se elige $K$ con $1/(K+1)$ inferior a todos los extremos izquierdos retenidos. Las desigualdades entre perfiles se entienden casi por doquier, usando intervalos abiertos para las capas.

Para un salto $d$ sin otros competidores se puede usar el perfil
$$
 P_d(s)= f(\min(s,1/d-s))\quad(0<s<1/d),
$$
cero fuera. Es suma de capas con $\ell=1/(k+1)$ y altura $f_k-f_{k+1}>0$ para $k\ge 2d$, por telescopado. Su masa es
$$
 G_d=2\int_0^{1/(2d)}f(s)\,ds=t^{2d}/d,
 \qquad \frac{f_k}{k(k+1)}=\frac{t^k}k-\frac{t^{k+1}}{k+1}.
$$
Así $G_1=G$ y $G_2=J$.

Para paridad, el salto 1 cruza sectores y el 2 permanece en su sector. Sea $A_4$ la cola de capas de $P_1$ con $k\ge4$. En $(0,1/2)$ vale $f(\min(s,1/4))$, y en la otra mitad se refleja. En particular $P_2\le A_4$ y la masa de $A_4$ es $J+f_4/2=T$. Para $0\le\lambda\le1$ usar simultáneamente
$$
 P_1-\lambda A_4,\qquad \lambda P_2.
$$
Son sumas positivas de capas y juntas no exceden $P_1\le f$. Así se conservan las dos capas iniciales del salto 1 al introducir el salto 2.

Tomar masa cruzada $z=\min(v,G-\lambda T)$ repartida por igual entre orientaciones, reduciendo el perfil proporcionalmente. Cada sector gasta $z$ de su capacidad por unidad de longitud en cada mitad. Restan capacidades $u_i-z$ y se puede tomar masa interna $\min(\lambda J,u/2-z)$ repartida en proporción a esas capacidades, omitiéndola si suman cero. Cada unidad de masa interna cuesta dos unidades de densidad marginal en cada mitad del sector elegido. El total alcanzable se aproxima por debajo a
$$
 \min\{u/2,\min(v,G-\lambda T)+\lambda J\}.
$$
Como $0<J<T<G$, la parte variable crece y después decrece, con máximo en $(G-v)/T$ proyectado a $[0,1]$. Sustituir ese valor da exactamente $\beta$ del §1. El paso al umbral usa $u<2R$, $u<R+G$ (redundante), $(1-q)u<R+J$ y $(1-(1-\rho)q)u<R+\rho G$. Con margen se fijan las aproximaciones para que ya $R_K$ más la masa retenida supere $u$ y se aplica la conclusión entera de UY.

## 5. Otros módulos y alcance

He aquí un programa lineal suficiente para $m$ fijo. Para cada clase unitaria $r$ y cada par ordenado de sectores activos escoger el único $1\le d=d(i,j,r)\le m$ que cumple $dr\equiv j-i\pmod m$. Maximizar $\sum_{ijr} z_{ijr}$ con $z_{ijr}\ge0$ y
$$
 2\sum_{jr}z_{ijr}\le u_i,\qquad
 2\sum_{ir}z_{ijr}\le u_j,\qquad
 \sum_{ij}z_{ijr}/G_{d(i,j,r)}\le\theta\quad(\text{cada }r).
$$
Las dos primeras condiciones se imponen para cada sector de salida y llegada respectivamente. Usar $(z_{ijr}/G_d)P_d$ da (P) y las marginales requeridas, luego el valor óptimo sustituye a $\beta$. El programa puede perder frente a capas compartidas del §4. Sin usar primos en progresiones, basta tomar solo $d=m$ y todo primo de la reserva junto, pues la congruencia es automática en el propio sector. Repartir $P_m$ proporcionalmente a $u_i$ y reducir si hace falta da $\beta=\min(u/2,t^{2m}/m)$, con umbral $\min(2R,R+t^{2m}/m)/\alpha>\Phi(\alpha)$. Para $m=1$ este mismo razonamiento recupera la duplicación.

Falta probar que existan asignaciones con $O(Q)$ huecos a exponente positivo fijo en tamaños ilimitados. Incluso suponiéndolas, la optimalidad por sí sola no se ha conectado aquí con (S) ni con las cargas de (C). Extraer una subsucesión da límites sectoriales para módulo fijo pero no controla la autocorrelación dentro de cada sector. Si falta ese control queda UR o un examen directo de las aristas. La propuesta no resuelve I ni II, no ha recibido revisión entre familias y no incluye prueba Lean.

## 6. Control reproducible

Ejecutar en este directorio `python3 verificar.py` y `python3 verificar.py --self-test`. El primero termina con `CONTROL_OK` y código 0. El segundo duplica la demanda del salto 2 con $\alpha=1/2$, $s=2/9$, $\lambda=1$ y detecta $3/8>3/16$ con `VIOLATION:` y código 10.

Se prueban racionalmente las identidades de capas para $\alpha=i/20$, $1\le i\le19$, telescopado hasta 30, módulos 2 a 12, los puntos interiores de denominadores 29, 61 y 127 salvo los dos más próximos a los extremos y tres repartos. Se compara el máximo con la malla de paso $1/40$ y el candidato exacto para $v/G=0,1/40,\dots,50/40$ y los puntos de cambio. Se ensaya la desigualdad de correlaciones de extremo para todos los subconjuntos de longitudes 3 a 9, saltos 1 a 3 y primos hasta 7. Para $11\le n\le16$ se recorren todas las clases de los primos de 5 a $n$ y una clase nueva de 3, con atribución creciente y elección voraz de parejas. Se contrasta la cota con la unión real en 62 370 casos, con 3 120 usos del salto doble. Son controles finitos de la propuesta.
