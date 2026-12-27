# B-149 · Revisión independiente de las pruebas por cifras

26 de diciembre de 2026. Revisor de Codex `dictamen_cifras`, ajeno a la autoría de [B-149](../../packets/cifraslibres/informe.md), que corresponde al orquestador. Revisión escrita y controles exactos en Python. La integración y el estado del problema quedan a cargo del orquestador.

## Pregunta y posibles fallos

Parto de [(3) y el lema escalar de B-146](../../packets/medidafilas/informe.md), con las [restricciones revisadas](../../packets/medidafilas/alcance.md). Para $H$ entero grande, $0<\delta<1/2$ fijo y módulos distintos $2\le d\le H^{1-\delta}$ con cada divisor primo $>H^\delta$, se estudia el ahorro de una potencia en la suma de las discrepancias absolutas máximas por clase frente a $e(Q(\lfloor P_1\rfloor,\ldots,\lfloor P_m\rfloor))$. La prueba es común a los módulos. Se fijan $m$ y las cotas $k,r\ge1$ de los grados de los $P_i$ y de $Q$, permitiendo coeficientes reales libres.

El primer ensayo consiste en trasladar el observable por un elemento próximo a la identidad con coeficientes de órbita arbitrariamente grandes. Una dependencia Lipschitz en esos coeficientes o una frontera que pierda masa después de la partición invalidaría la deducción. El criterio de cierre exige verificar el ahorro uniforme, su aplicación a una clase por primo en dos franjas y la comparación con el modelo de dimensión 19, o localizar el primer paso injustificado. Para el problema 688 interesa la masa de pares en puntos de grado alto.

**Dictamen favorable condicionado.** Bajo los insumos de B-146 quedan justificados el lema (1), los pasos (2)–(4), las consecuencias (5)–(8) y la exclusión de la concentración del modelo con las codificaciones indicadas. Para (5) hace falta el recuento de puntos de la superficie además de la distribución. Para (7) la carta de una fila debe ser común a todos los primos de la segunda franja. Abajo doy un contraejemplo si se elige por pareja. La conclusión sobre el modelo compara masas de cruces. Sigue abierta la posibilidad de concentración en otros soportes.

## 1. Fuentes cotejadas

Rama `r19/dictamen_cifras`, versión de estado, prioridad y catálogo `3/1/5`. Clave de reserva `2f6ee9ebe7f15608371ad8c0bddd737f0aebeb020347b7f5cbdb13795cebe9e4`. Base científica `2b6bfa0507ed06b427f810dd6dfb25dba9b5da6e`, cabeza inicial y `main` en `a78fa663ac38ba1d94ce30b3110bf8aeced0dc17`. Desde la base solo cambiaron las reservas del catálogo. Copia inicialmente limpia, sin remoto configurado.

| Documento | SHA-256 |
|---|---|
| [B-149](../../packets/cifraslibres/informe.md) | `73ec14ecbf9062482051ac02bc79372191fbc4a2ca4e589385b97da2a7d50500` |
| [Control del autor](../../packets/cifraslibres/verificar.py) | `9f40a3bcc8e2690fdab7d4cfe569329f47d1dc5c841b4e908aaa91cc7b208d6c` |
| [Recibo](../../packets/cifraslibres/gate0_receipt.json) | `104558702d3125733dbbe30adf931106fe98f5479f401b9f5581d2ff0786e9cd` |
| [B-146](../../packets/medidafilas/informe.md) | `fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d` |
| [Alcance de B-146](../../packets/medidafilas/alcance.md) | `7bb24587977b768c951f149479fa98bce39dbd67427ed6dae0ef1d9924f73d93` |
| [Dictamen de B-146](../fibraslibres/informe.md) | `06cc81f1d4bd5e0526d7d79f5ec5c614f719dfcd5eb5921b72e0ab6ba9cf4fe4` |
| [Modelo de dimensión 19](../../../concentracion/ronda8/campoTernas.md) | `5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504` |
| Teräväinen, arXiv:2610.03707v2, `/workspace/scratch/round3/global/uniform.txt` | `8b771a714e4273c1de08f1092af80eaca4f04bf2a93ff94134f8b481cf0428f7` |

Leí los informes completos, el código y el recibo de B-149. En Teräväinen cotejé los convenios, en particular las definiciones 3.1 y 3.2, líneas 354–395. Lectura parcial de ese artículo. Admito los insumos externos en los términos del dictamen de B-146, sin consultar los originales de Leng y de Leng–Sah–Sawhney.

## 2. Grupo, red y coste del observable

Escribo $T_v=(v,0)$ y $L_A=(0,A)$ en la ley de B-149. Toda pareja se factoriza como $T_v L_A$. La conjugación $T_vL_AT_{-v}=L_{\tau_{-v}A}$ da el corchete $[T_i,L_{z^\alpha}]=-\alpha_i L_{z^{\alpha-e_i}}$ en los generadores infinitesimales, nulo si $\alpha_i=0$. Los otros corchetes son cero. El grupo tiene por espacio subyacente $\mathbb R^{m+\binom{m+r}{r}}$. La serie central desde la segunda capa está formada por los grupos aditivos de polinomios de grado a lo sumo $r+1-j$ en la capa $j$. En efecto, cada conmutador mixto toma una diferencia que baja el grado. La diferencia en la primera variable de $z^{\alpha+e_1}$ tiene término superior $(\alpha_1+1)z^\alpha$ y términos de menor grado. Por inducción y escalares reales se obtiene cada monomio permitido. El paso es $r+1$.

Las rectas coordenadas son subgrupos a un parámetro. Tomando las traslaciones primero y los monomios en grado decreciente, las coordenadas del producto de exponenciales son $(v,A)$ y los corchetes quedan estrictamente después de los dos índices, con altura $\le r$. Las coordenadas enteras forman un subgrupo discreto porque $\tau_a$ preserva los coeficientes enteros para $a$ entero, también con $-a$. Por la derecha se resta primero la parte entera de $v$ y después la de los coeficientes ya trasladados. Esto da representantes en un cubo acotado. En las capas de polinomios basta la segunda operación. La filtración $G_0=G$, $G_i=G^{(\lceil i/k\rceil)}$ para $i>0$ está adaptada a la misma base, con grupos cerrados y conexos y grado $\le k(r+1)$. La desigualdad de techos justifica la condición del conmutador para índices positivos. Con índice cero sirve la normalidad de cada capa.

Escribo $v(t)=(P_1(t),\ldots,P_m(t))$. Para $g(t)=T_{v(t)} L_{Q(-\,\cdot)}$, el primer cociente $g(t+h)g(t)^{-1}$ es $T_{\Delta_h v(t)}$. Todas las diferencias siguientes son de traslaciones y la de orden $k+1$ es trivial. Hasta el orden $k$ se admite todo el grupo. La órbita satisface, por tanto, la definición por diferencias sin condición de altura sobre $Q$ ni sobre $v$.

Para $x=(w,B)$, $n=\lfloor w\rfloor$ y $0<\tau<1/8$, tomo el observable de B-149 $F_\tau(x)=e(B(-n))\prod_i\min(1,\|w_i\|_{\mathbb R/\mathbb Z}/\tau)$, con $e(y)=\exp(2\pi i y)$. Es de módulo a lo sumo uno. La fase en $x(a,L)$ es $B(-n)+L(-n-a)$, congruente con $B(-n)$ si $(a,L)$ es de la red. Los cortes son periódicos. En $g(t)$ se obtiene exactamente $Q(\lfloor v(t)\rfloor)$ antes de aplicar $e$. Si $y=(u,S)x$ y los pisos se conservan, la diferencia de argumentos es $S(w-n)$. Poniendo $M_0=\binom{m+r}{r}$, resulta
$$
 |F_\tau(y)-F_\tau(x)|
 \le 2\pi M_0\|S\|_\infty + m\|u\|_\infty/\tau ,
$$
con norma de coeficientes para $S$. Si cambia un piso, la coordenada que lo atraviesa deja ambos cortes $\le\|u\|_\infty/\tau$ para desplazamiento menor que $1/2$. En otro caso basta la cota trivial dos. Intercambiando los puntos se obtiene el mismo control en las coordenadas de $xy^{-1}$ que en las de $yx^{-1}$. Se puede tomar el mínimo de ambas normas por enlace, sumar e infimar sobre cadenas para la métrica de Mal'cev invariante a derecha. La invariancia en la red permite infimar también sobre representantes. Incluido el supremo, la norma es $O_{m,r}(\tau^{-1})$.

**Control del lado de la acción.** Con $w=1/2$, $B(z)=Lz$, $u=1/(2L)$ y $L\ge8$, el desplazamiento $T_u x$ deja fija la fase. En $xT_u$ esta cambia en $1/2$ aunque $u\to0$, sin tocar los cortes. En este segundo caso $xT_u x^{-1}$ tiene coeficiente constante $1/2$. Usar el lado equivocado ocultaría una dependencia en $L$.

Para multiplicar por $e(\alpha t)$ se incorpora un círculo de grado uno, colocando primero su generador en la base. El observable conjunto añade a la estimación anterior a lo sumo $2\pi$ veces el desplazamiento del círculo. Un círculo con filtración constante hasta $k$ permite asimismo cualquier fase polinómica de grado $\le k$. Se puede tomar en B-146
$$
 d_0=k(r+1),\qquad D=m+M_0+1,\qquad K_0=(D+2)^{C_{d_0}},\qquad
 \nu=\delta/(400K_0).
$$
Con $M=H^\nu$ y $\lambda=H^{-\nu}$, la condición (1) de B-146 vale finalmente porque $2\nu K_0=\delta/200$ y $K_0\log\log(2H)=o(\log H)$. Así su (3), al multiplicar por $H$, da un error $O(H^{1-\nu})$ simultáneamente para estos grupos y normas admisibles. Las frecuencias y las bases de numeración no entran en $K_0$.

## 3. Coordenadas excepcionales y discontinuidades

Sigo $\rho=H^{-\kappa}$ y $\tau=\rho^2$. Si más de $\rho H$ valores satisfacen $\|P(t)\|\le2\tau$, fijo $L=\lceil 8/\rho\rceil$. En esa vecindad todos los términos de la suma de Fejér antes de elevar al cuadrado tienen parte real $\ge1/\sqrt2$ para $H$ grande, pues $L\tau\to0$. El núcleo vale $\ge L/2$. La media del núcleo es $\ge4$, su término constante es uno y el resto de sus coeficientes tiene suma $L-1$. Por simetría existe $1\le h<L$ con
$$
 \left|\sum_{t=1}^H e(hP(t))\right|\ge 3H/(L-1)>3\rho H/8.
$$

**Pérdidas del lema escalar.** Verifiqué que la segunda regla de B-146 permite aquí $K$ con $2\le K\le H^{c_j}$ y longitud de referencia $H$ incluso en subintervalos. Una forma de seguir las potencias es la siguiente. En grado uno la serie geométrica da $\|\theta_1\|\le K/(2H)$. En grado $j>1$, al cuadrar una suma de módulo $\ge H/K$, la diagonal es $\le H$ y quedan al menos $H/(8K^2)$ diferencias positivas cuyas sumas tienen módulo $\ge H/(8K^2)$, si $H\ge 2K^2$. Se aplica la inducción en las intersecciones de intervalos con $M=8K^2$. Si el multiplicador y el numerador del error de la etapa anterior se acotan por $M^a$, fijar un multiplicador $b_0$ deja al menos $H/T$ diferencias $s$ con
$$
 \|s b_0 j\theta_j\|\le E,\qquad T=M^{a+1},\qquad E=M^a/H^{j-1}.
$$
Dos de ellas dan $1\le b\le2T$ con $\beta=\|b b_0 j\theta_j\|\le2E$. Si $\beta>0$, el recuento en clases módulo $b$ de B-146 acota las visitas por $(2b+H\beta)(1+2E/\beta)$. Para $H\ge32T^2$ y $E\le 1/(32T)$, los términos distintos de $4bE/\beta$ suman a lo sumo $H/(4T)$. Se deduce $\beta\le16T^2 E/H$, válido también si $\beta=0$. El multiplicador $b b_0 j$ y el factor frente a $H^{-j}$ cuestan potencias de $K$ dependientes solo de $j$. Todas esas exigencias y la de la inducción se satisfacen escogiendo $c_j>0$ suficientemente pequeño.

**Descenso de coeficientes.** Partiendo de $hP$ con $K=8/(3\rho)$, la regla da en grado $j\ge2$ un coeficiente $a/c+\sigma$ con $c,\,1+|\sigma|H^j\le K^{O_j(1)}$. La serie finita de $e(at^j/c)$ cuesta a lo sumo $c$ en suma de módulos. Alguna frecuencia lineal añadida deja una suma de módulo $\ge H/(Kc)$. Retirar $e(\sigma t^j)$ por sumación por partes conserva en un prefijo al menos esa cantidad dividida por $1+2\pi|\sigma|H^j$. Se mantiene la referencia $H$ en el paso siguiente. Solo el coeficiente lineal recibe desplazamientos racionales. Al final se restan estos desplazamientos de la aproximación por un entero dada por la suma geométrica. Si el grado baja más de una unidad se pueden tomar cero los coeficientes omitidos.

Hay a lo sumo $k$ etapas. Cada nuevo $K$ está acotado por $\rho^{-O_k(1)}$, de modo que basta una condición $\kappa<\kappa_0(k)$ para todas las aplicaciones. Para cada $j\ge1$ el coeficiente de $hP$ en grado $j$ es un racional de denominador $c_j'$ acotado por $\rho^{-O_k(1)}$ más un error $\ll\rho^{-O_k(1)}H^{-j}$. Multiplicando los denominadores y $h$ se obtiene $b$. Al pasar las partes racionales de $P$ a $U/b$, el resto $V$ satisface
$$
 \sup_{0\le x\le H}|V(x)-V(0)|\ll_k \rho^{-O_k(1)}.
$$
No se aproxima el término constante. Para $P$ constante basta $U=0$, $b=1$. Esto justifica (3) de B-149 sobre un intervalo real, con $U,V$ de grado $\le k$.

**Partición.** En cada clase módulo $b$, $\alpha=\{U(t)/b\}$ es fija. Si $V$ varía, hay $O_k(\rho^{-O_k(1)})$ niveles enteros en la imagen de $\alpha+V$ y cada uno tiene a lo sumo $k$ raíces reales. Se cortan los intervalos en todas las raíces, aislando las enteras pertinentes incluso en los extremos y en contactos tangentes. Si $V$ es constante, también cuando $\alpha+V$ es entero, basta la clase entera. En una pieza con $\lfloor\alpha+V\rfloor=j_0$ se usa el polinomio
$$
 U(t)/b-\alpha+j_0+1/2.
$$
Su piso coincide con el original en la pieza y su corte vale uno. El producto de los números de piezas para las coordenadas excepcionales da $O(\rho^{-C})$ con $C=C(m,k)$. Al intersectar clases compatibles queda una clase de módulo el mínimo común múltiplo, aun si los módulos tienen factores comunes.

## 4. Suma de errores y elección de la potencia

Para $I=[1,H]\cap\mathbb Z$ uso
$$
 \mathcal E_H(f)=\sum_d\max_{a\bmod d}
 \left|\sum_{t\in I,\ t\equiv a\bmod d} f(t)-d^{-1}\sum_{t\in I}f(t)\right|.
$$
Es subaditiva y homogénea en módulo. Antes de dividir $I$ uso el mayorante $B$ del §4 de B-149, formado solo con coordenadas no excepcionales. Si $f$ es la fase del lema (1), multiplico $f$ por los cortes de esas mismas coordenadas para obtener $\widetilde f$. El error $u=f-\widetilde f$ satisface $|u|\le B$, $\sum_I B\le m\rho H$. La función trapezoidal de cada sumando, uno hasta distancia $\tau$ de los enteros y cero desde distancia $2\tau$, tiene norma $\le1+\tau^{-1}$ sobre el círculo. Por (3) de B-146 y $2\kappa<\nu$ se obtiene $\mathcal E_H(B)\ll_m H^{1-\nu}$. Para una clase $X$ de módulo $d$,
$$
 \left|\sum_X u-d^{-1}\sum_I u\right|
 \le\sum_X B+d^{-1}\sum_I B
 \le\left|\sum_X B-d^{-1}\sum_I B\right|+2d^{-1}\sum_I B.
$$
Al maximizar y sumar sale (4) pues $\sum_d1/d\le1+\log H$. Esto controla incluso las clases que sobreponderan la frontera. Si se aplicara el corte a $P(t)=t$, se perderían todos los valores. Esa coordenada se trata por partición.

En cada pieza se prolongan los polinomios sustituidos a toda la recta. La nilsecuencia resultante coincide con $\widetilde f$ en esa pieza. Para un intervalo $J$ los coeficientes de $1_J$ en $\mathbb Z/H\mathbb Z$ tienen módulo $\le1$ en cero y $\le1/(2\min(j,H-j))$ para $0<j<H$, por suma geométrica. Una clase módulo $b$ tiene expansión con $b$ coeficientes de módulo $1/b$. La frecuencia combinada usa un solo círculo. Así cada pieza cuesta $O(H^{1-\nu}\log(2H))$ sobre el intervalo original. No se aplica el teorema a una pieza corta ni se exige coprimalidad de $b$ con $d$. Si la longitud inicial fuese real se podría usar $\lfloor H\rfloor$ con un margen $\delta$ ligeramente menor.

En conjunto,
$$
 \mathcal E_H(f)\ll H^{1-\nu}+H^{1-\kappa}\log(2H)+H^{1-\nu+C\kappa}\log(2H).
$$
El segundo término se pagó una sola vez. Tras fijar $\nu,C,\kappa_0$ se elige $0<\kappa<\min(\kappa_0,\nu/2,\nu/(2(C+1)))$. Sirve $\eta=\min(\kappa,\nu/2)/2$. La uniformidad en los coeficientes permite promediar caracteres de congruencias simultáneas, pues la fase sumada sigue teniendo grado acotado en los mismos pisos. La suma de los pesos del promedio es uno. Para una igualdad real, el promedio integral en $[0,L]$ converge punto a punto al indicador, y para $H$ fijo hay solo un número finito de sumas y máximos. Así se conservan las conclusiones de §1.

## 5. Cifras, cruces y filas

Si $q$ es primo, $q^m\asymp H$ y $q\nmid a$, en un período de $q^m$ se ve cada vector de cifras de $at+b$ exactamente una vez. Restar un múltiplo de $q^m$ cambia el piso de índice $i<m$ en un múltiplo de $q^{m-i}$, incluso con entradas negativas. Para $R\ne0$ formal de grado total $\le r$ sobre $\mathbb F_q$, el límite $rq^{m-1}$ de ceros se obtiene por inducción en $m$. Si el grado en la última variable es $s$, el coeficiente principal tiene grado $\le r-s$ en las anteriores. Las especializaciones donde se anula cuestan a lo sumo $(r-s)q^{m-1}$ puntos y las demás a lo sumo $s q^{m-1}$. Para $m=1$ basta la cota de raíces. Por períodos resulta $|S|\le\lceil H/q^m\rceil rq^{m-1}\ll H/q$.

Al levantar $R$ a coeficientes enteros y usar los pisos antes de reducir módulo $q$, se aplica (1) a cada carácter del indicador. Así (5) queda acotada por
$$
 O(H^{1-1/m}\log(2H)+H^{1-\eta}).
$$
Sirve $\eta'=\tfrac12\min(1/m,\eta)$. Una unión de $\le H^{\eta'/2}$ superficies cuesta $O(H^{1-\eta'/2})$ por positividad, con parámetros uniformes. Para una permutación polinómica de residuos o un polinomio de multiplicidad acotada se conserva el argumento si el grado está uniformemente acotado. La cota de puntos se multiplica por la multiplicidad máxima. En cambios polinómicos de las cifras se exige que la ecuación compuesta siga siendo formalmente no nula y de grado acotado. Por ejemplo, tomar $a=q$, $b=0$, $R=z_0$ daría $S=I$, mostrando dónde se usa la hipótesis de multiplicidad.

Sean $A,B$ subfamilias disjuntas de primos de franjas $(N^{u_i},N^{v_i}]$ con $0<u_i<v_i$ fijos y $v_A+v_B<1$. Se usa una clase por primo. Para (6) sirve $\delta<\min(1/2,u_A,u_B,1-v_A-v_B)$. Cada par determina por el teorema chino del resto una clase del producto y los productos son distintos. Sumando sus indicadores se obtiene $D_A D_B$. Por (1) aplicado al indicador de la superficie, el error frente a $s_As_B|S|$ es $O(N^{1-\eta})$, con $s_i$ las sumas exactas de inversos. El total sin restricción difiere de $Ns_As_B$ en a lo sumo $\#A\#B\le N^{v_A+v_B}$. Se obtiene una fracción con ahorro de potencia cuando ambas masas están separadas de cero. Para una unión como arriba se conserva una potencia reducida por la cota de masa y la de tamaño.

Para $p\in A$ tomo $1\le a_p\le p$ en su clase, $H_p=1+\lfloor(N-a_p)/p\rfloor$ y $x_p(t)=a_p+p(t-1)$. Un acierto de $\ell\in B$ en clase $r_\ell$ equivale a
$$
 t\equiv1+(r_\ell-a_p)p^{-1}\pmod\ell .
$$
Como $N^{1-v_A}/2\le H_p\le N$ eventualmente, basta $0<\delta'<\min(1/2,u_B,1-v_B/(1-v_A))$ para que $H_p^{\delta'}<\ell\le H_p^{1-\delta'}$. Se obtiene (7) por (1), con potencia uniforme en las filas. Se puede elegir $S_p$ tras observar las clases, con cotas fijas de grados y número de variables y congruencias, manteniéndolo común a los $\ell$ de la fila. Para las superficies con comparación $q_p^m\asymp H_p$ uniforme, si $\xi>0$ es la potencia de (5) en fila,
$$
 \sum_{p\in A}H_p^{1-\xi}\ll N^{-\xi(1-v_A)}(Ns_A+O(\#A))\ll N^{1-\xi(1-v_A)}
$$
cuando $s_A=O(1)$. La desigualdad es trivial si no hay filas.

Escribiendo $\Delta_p(T)=\sum_{t\in T}D_B(x_p(t))-s_B|T|$ y $I_p=[1,H_p]\cap\mathbb Z$, se tiene la identidad
$$
 s_B(H_p-|S_p|)
 =\sum_{t\notin S_p,\ t\in I_p}D_B(x_p(t))+\Delta_p(S_p)-\Delta_p(I_p).
$$
Ambos errores se controlan por (7), lo que prueba (8) para $E_p$ que domine la suma con multiplicidad. Si $E_p=0$ y $s_B$ tiene cota inferior positiva, el complemento cuesta $O(H_p^{1-\eta''})$. Con $W=\sum_x(D_A(x)+D_B(x)-1)_+$ y $C_p$ el verdadero soporte de los impactos en la fila, $\sum_p |C_p|=\sum_x D_A(x)1_{D_B(x)>0}\le W$ porque $D_A\le D_A+D_B-1$ cuando $D_B>0$. Si $W=o(N)$ y $s_A$ está separado de cero, las filas con $|C_p|>\epsilon H_p$ representan a lo sumo $W/\epsilon$ incidencias de $A$, frente a $\sum_p H_p\gg N$. Se puede tomar $\epsilon=\sqrt{(W+1)/N}$. Es una mayoría ponderada por $H_p$.

## 6. Regresión adversaria con una sola cifra

Se perdería la conclusión incluso con cartas afines y una ecuación lineal si la carta pudiera elegirse para cada pareja. Sea $H=q^3$ con $q$ primo tendiendo a infinito. Tomo las franjas completas
$$
 H^{1/5}<p\le H^{1/4},\qquad H^{1/3}<\ell\le H^{2/5}
$$
y la clase cero en cada primo. Para $d=p\ell$ se cumple $d>q$ y $q\nmid d$. Pongo $a_d d\equiv1\pmod{q^3}$ y $S_d=\{t:\lfloor a_dt/q^2\rfloor\equiv0\bmod q\}$. Cada $S_d$ solo tiene $q^2$ puntos. Sin embargo, para $t=dj\le H$ se tiene $a_dt\equiv j\bmod H$ y $1\le j<q^2$. Captura, por tanto, toda la clase. La discrepancia sumada sería
$$
 \sum_d(\lfloor H/d\rfloor-q^2/d)
 =(H-q^2)s_As_B+O(H^{13/20})
 =\big(\log(5/4)\log(6/5)+o(1)\big)H,
$$
por Mertens para primos. Este ejemplo conserva la misma base, el mismo hiperplano y una sola clase por primo. Solo cambia la permutación por pareja.

La variante por fila también falla si se cambia la carta con $\ell$. Por el postulado de Bertrand elijo un primo $\sqrt q<p<2\sqrt q$ para $q$ grande. Tomo $N=pq^3$ y las franjas completas $(N^{1/8},N^{1/5}]$ y $(N^{3/10},N^{1/3}]$. La primera contiene $p$ y en la segunda siempre $\ell>q$. Con clases cero, la fila de $p$ es $x_p(t)=pt$ con $H_p=q^3$, y cada acierto de $\ell$ corresponde a $t\equiv0\bmod\ell$. La misma construcción con $d=\ell$ en esta fila da discrepancia sumada $(\log(10/9)+o(1))H_p$.

## 7. El soporte de dimensión 19 y su reparación

En el [modelo](../../../concentracion/ronda8/campoTernas.md) para $q$ primo impar, $N=q^{19}$, escribo $A_0$ para la matriz alternante y $\mathcal H$ para el soporte original de los pares. En un punto, cada parámetro $t\ne0$ determina una etiqueta posible $u=U+tV+t^2W$. Su segunda ecuación equivale a
$$
 (Y-U\cdot A_0W)+t(Z-V\cdot A_0W)=0
$$
porque $W\cdot A_0W=0$. Dos parámetros distintos obligan a anular ambos coeficientes. En $\mathcal H$ todos los $q-1$ parámetros sirven y fuera hay a lo sumo uno. Tras eliminar $U_6$ hay $5+6+6+1+1=19$ cifras libres, de las que $Y,Z$ se fijan en $\mathcal H$. Por tanto $|\mathcal H|=q^{17}$. El polinomio $Y-U\cdot A_0W$ tiene coeficiente de $Y$ igual a uno. Él solo basta para aplicar (5) y (6) con $m=19,k=1,r=2$ en la carta afín.

Para $t\ne r$ no nulos y etiquetas $u,v$, pongo $d=(v-u)/(r-t)$. Las primeras ecuaciones dan $V=d-(r+t)W$ y $U=u-td+trW$. Como $tr\ne0$, queda fijado $W_6$ por $U_6=0$ y hay $q^5$ elecciones restantes. Las dos ecuaciones en $Y,Z$ tienen determinante $r-t\ne0$. Parámetros iguales y etiquetas distintas son incompatibles. En dos subfamilias disjuntas de tamaños $\gg q^7$ se descartan como máximo $(q-1)\binom{q^6}{2}=O(q^{13})$ pares de igual parámetro de un total $\gg q^{14}$. Los restantes ya aportan $\gg q^{19}$ cruces en $\mathcal H$.

La reparación usa $(q-1)\binom{q^6}{2}q^5<N/(2q)$ posiciones de grado cero, disponibles pues inicialmente hay $2(q-1)q^{17}$, contando las formas lineales sin raíz no nula. Cada etiqueta tiene $q^{12}$ incidencias al elegir libremente cinco entradas de $V$, las seis de $W$ y $Z$. De ellas $q^{11}$ están en $\mathcal H$ al fijar $Z=V\cdot A_0W$. Se pueden retirar $(q^6-1)q^5$ incidencias únicas por etiqueta, sin tocar pares previos. Cada posición añadida aporta un par. Permanece la masa $\gg N$ en $\mathcal H$.

En consecuencia, si se codifican los enteros en esas cifras mediante una carta admisible, la medida real de cruces asigna $o(N)$ a la preimagen de $\mathcal H$, con ahorro de potencia. Una distancia $o(N)$ en masa total de cruces modificada entre la medida transportada y la del modelo es imposible, pues basta evaluar en $\mathcal H$. El argumento usa la dirección de la codificación de entero a cifras. No identifica etiquetas con primos. Tampoco asegura nada equivalente para permutaciones arbitrarias.

**Regresión sobre la unidad de error.** Dejar una sola etiqueta en cada punto de $\mathcal H$ cuesta $(q-2)q^{17}<N/q$ eliminaciones de incidencias y destruye $\binom{q-1}{2}q^{17}\sim N/2$ pares de la familia completa, incluidos todos los cruces originales entre las dos subfamilias. Esto explica por qué $o(N)$ cambios de incidencias o de posiciones no bastan para la comparación.

## 8. Reproducción y relevo

En Python 3.12.14 ejecuté desde la raíz los dos controles con `python3 -I -B`, repitiéndolos con `-O`. Para cada modalidad ejecuté también `--self-test`. Los controles normales dieron código 0 y los negativos, código 10. Las salidas coincidieron con y sin optimización.

* `research/packets/cifraslibres/verificar.py`. Los 74 bytes de salida tienen SHA-256 `d3292a0ed6916c78d71aeb957995f4f6ed93d66099d4caa8aab6879a74c0ac76`, idéntico al del recibo. Al invertir el signo del piso, 41 bytes y `2001fd7b9707dc4cc643b09d14b93192a94dfdc26c53f8194d32cdb3867a4d25`. El código comprueba la sustitución de pisos punto a punto, sin enumerar las piezas de (3).
* [Control independiente](control.py), `research/reviews/cifraslibres/control.py`, SHA-256 `f1c54cf668087f9100811a34a42fb361ee8ddaaa8a0cc4ada1202b621d681d16`. Los 98 bytes del control normal tienen huella `0f54e4ced262704179b8eb3a83d7ab39f01d2e80d05c1bf82177f68a37260dc8`. Al omitir las tangencias, 29 bytes y `f37f76e157be390bf71844f0f7d78ae96f1c0bbc500032b20b505b88ffe3ed02`.

```text
CONTROL_OK traslaciones 975 pisos 1341 raíces 308 cartas 138 cruces 2545
VIOLATION: signo del piso en el cociente
CONTROL_OK pisos=58 lados=101 cartas=54 masa=4096 filas=8008 con_repeticiones=7222 puntos19=18993
VIOLATION: tangencia t=9 b=6
```

Mi control intersecta clases de módulos 4 y 6 y distingue dos tangencias. Compara los lados de traslación hasta $L=2^{103}$. En la regresión del §6 detectó los 4096 cruces en 54 cartas para seis bases primas. Para $N=359$, $p=3,5$ y $B=\{7,11,13\}$ recorre por fila todos los residuos de esa fila y de $B$, eligiendo la traslación según los datos. En 7222 de 8008 casos el número de puntos omitidos con impacto fue estrictamente menor que la suma de impactos omitidos. Para $q=3,5$ y cada par de parámetros distintos sin orden, recorre los $q^5$ puntos de una intersección prescrita, verifica los $q-1$ aciertos y decodifica las 19 cifras con una carta de argumento negativo.

Pasaron `python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/cifraslibres --strict-warnings` y `python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/cifraslibres/control.py`, sin errores ni advertencias. Los cálculos comprueban identidades finitas. La prueba asintótica es la reconstrucción escrita bajo B-146. No se ejecutó Lean.

**Integridad.** En esta copia de trabajo, `git diff --check` pasó y `python3 tools/check_public.py` dio «1516 archivos, 306 módulos, 143 lemas y objetivos, 11 investigaciones y 5 reservas. Control local OK.» En el cotejo final de la rama asignada seguía vigente `3/1/5`. La referencia local `main` había pasado a `102c0bd8ffc95567ca5a5ad6f5dc70b242829566`, versiones `3/2/7`. Comprobé que se mantienen la ficha, reserva y relevo de B-149, las fuentes auditadas y el control público. Solo se añaden este dictamen y su control independiente a la copia asignada.

**Límite y siguiente ensayo.** El resultado no fuerza una descripción de las incidencias de alto grado de una cobertura arbitraria. Sigue faltando controlar su masa residual con un ahorro fijo en el coste y una prueba común en cada fila. No cambia $1/e$ ni se resuelve ninguna de las preguntas de Erdős. El siguiente ensayo delimitado es tratar desigualdades polinómicas enteras en cifras de altura polinómica en $H$. Se puede empezar expresando cada cifra como diferencia de dos pisos contiguos con factor $q$ y midiendo el coste de un intervalo de signos en un módulo mayor que el doble del valor absoluto máximo. Al contrastarlo con (8) se debe medir la masa de los impactos omitidos.
