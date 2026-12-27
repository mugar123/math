# B-299 · Mezclar los planos conserva las parejas por consulta y pierde el paso común

Codex, producción `mezcla_planos`, lote 173, 27 de diciembre de 2026 UTC. Base de reserva `3c75a9094cdb36ee01251699baf28aa0f0273a8e`, copia `9467d8b5b98c97725a0109690447a3b16d69800a` en `r20/mezcla_planos`, versiones 110/13/223. Prueba escrita de autor.

**Resultado.** En la misma tabla inicial del [§7 de B-295, edición corregida](../rango_producto/corregido.md) se puede satisfacer la precisión por etiqueta del §6.2. Más aún, cada consulta puede ver, con error relativo que tiende a cero uniformemente, los aciertos simples y múltiples de cada etiqueta, su segundo momento y **todas las parejas**. Se mantiene la cota absoluta de fila de (9) incluso sumando los errores por etiqueta. Siguen valiendo el exceso decreciente, la unicidad de ternas y la igualdad asintótica en (6) de B-295.

Hay una prueba que separa estas tablas de las clases enteras. Para una pareja y dos posiciones distintas de consulta, con la misma semilla, la proporción de las filas que conservan el doble acierto entre las que lo tenían es $O(1/q)$ en la construcción principal, incluso para la mejor segunda posición. En los enteros, con el paso $pp'$ de la pareja, esa proporción es uno en el interior. El §7 prueba además una estimación simultánea de las frecuencias por consulta para **todas** las clases reales. Con pérdida decreciente, (29)–(30) obligarían a encontrar numerosas representaciones del mismo desplazamiento mediante trayectorias que cambian de pareja en los sitios de llegada.

**Alcance.** Son resultados de separación entre hipótesis. No se construyen clases de primos con pérdida sublineal ni se demuestra una pérdida lineal para ellas. En particular, queda abierta la mejora de $1/e$ para el #688.

## 1. Objetivo, parámetros y tamaño del primer ensayo

En el intervalo se fija una clase por cada primo $n^u<p\le n^v$, con
$$
 u=0{,}368,\qquad v=0{,}369,\qquad \sigma=\log(v/u),\qquad P=n^v.
$$
La construcción admite cualquier constante $0<\sigma<1$. Se mantienen los exponentes de B-295, en particular $u<7/19<v<3/8$. El número de filas de la matriz es $N=H^4$ con $H=\lfloor n^{0{,}48}\rfloor$. La medida en las filas es uniforme. Una **consulta** fija una posición $j$ y una semilla común a todas las filas. Cada fila permuta las posiciones, para cada semilla. Cada etiqueta tiene un resto fijo de la fila. Su acierto debe poder decidirse con el resto y la consulta.

En la [revisión de B-295, §1](../../reviews/lectura_matriz/informe.md), para una consulta del modelo original solo podían activarse $k$ de $q^7$ etiquetas. La suma de los errores absolutos de las masas simples respecto de $1/P_0$ por etiqueta era al menos $(q^7-k)/P_0\to\sigma$. La pregunta es si imponer esas masas y las de parejas impide mantener (9) de B-295 y $w\to0$. El ensayo de falsación consiste en contar primero cuántas parejas se pueden activar en **una sola** consulta, y luego en comprobar el segundo momento tras permitirles a todas intervenir.

La idea del orquestador es usar una inyección lineal en $\mathbb F_{q^9}$, la potencia de Frobenius y tres coordenadas para trasladar los planos, con una permutación previa por grupo de filas. Si las tres coordenadas recorren el cuerpo entero, hay $O(q^{9{,}48})$ grupos, pues $N\sim q^{36{,}48}$. Se pueden activar a lo sumo $O(q^{11{,}48})$ parejas de las $\asymp q^{14}$ en una consulta. Es insuficiente incluso en variación total. Para superar este límite proyecto la tercera coordenada a dimensión cinco, muevo las dos coordenadas del plano con formas relacionadas y uso una parte del cuerpo para la primera coordenada de las filas. El criterio de cierre es probar la compatibilidad simultánea o identificar la primera condición incompatible. Al obtener la compatibilidad examino el transporte de la pareja antes de promediar en $j$.

## 2. La tabla que se conserva

### 2.1. Incidencias

Sea $q$ primo creciente, $3\le k\le q$, $k/q\to\sigma$ y $K\subset\mathbb F_q$ de tamaño $k$. Las $v_0=q^7$ etiquetas son las palabras $i\in\mathbb F_q^7$. Reproduzco (21)–(24) de B-295 para fijar todos los recuentos. Un bloque se especifica por un nivel $\ell=1,\ldots,7$, un prefijo de $\ell-1$ letras, y
$$
 J=(d,b,r)\in\mathbb F_q^*\times\mathbb F_q\times\mathbb F_q^3,
 \qquad U_0,V\in\mathbb F_q^{7-\ell}.
$$
Para $\ell=1,2$ uso, en cada nivel, una inyección $J\mapsto C_J$ en los vectores **no nulos** de $\mathbb F_q^{7-\ell}$. Caben porque $(q-1)q^4\le q^5-1$. Para $\ell\ge3$ pongo $C_J=0$. El bloque tiene $q^2$ sitios $z=(z_1,z_2)$ y $k$ etiquetas activas. La etiqueta de parámetro $t$ y su recta de acierto son
$$
 i(t)=(\text{prefijo},t,U_0+tV+t^2 C_J),\qquad t\in dK+b,\qquad
 z_2-tz_1=\begin{cases}0&\ell\le2,\\ t^2&\ell\ge3.\end{cases}              \tag{1}
$$
Dos etiquetas se activan juntas solo en el nivel de su primera diferencia. Hay $k(k-1)$ elecciones de $d,b$ que contienen los dos parámetros al elegir sus preimágenes ordenadas. Para cada $r$, los dos sufijos determinan $U_0,V$ porque los parámetros difieren. Las rectas se cortan una vez. Por tanto cada pareja tiene $\lambda=k(k-1)q^3$ encuentros. En nivel $\ell\ge3$ el grado es a lo sumo dos por la ecuación cuadrática en $t$. En los otros niveles las tres etiquetas de una terna concurrente determinan por interpolación $U_0,V,C_J$, luego $J$ y el centro. Cada terna se encuentra a lo sumo una vez.

Cada etiqueta se activa en $b_0=\lambda(v_0-1)/(k-1)$ bloques, contando sus compañeros. El número en nivel $\ell$ es $k(q-1)q^3 q^{7-\ell}$ por la libertad de $V$ y la elección de una preimagen de $t$. Sean
$$
 P_0=\frac{q(v_0-1)}{k-1},\quad
 n=\left\lceil\lambda P_0^2\right\rceil,\quad
 \rho=\lambda P_0^2/n,\quad s=v_0/P_0 .                                  \tag{2}
$$
El tamaño total de los planos es $q^2v_0 b_0/k\le\lambda P_0^2$, por $v_0(k-1)\le k(v_0-1)$. Completo con huecos hasta $n$. Así $n=q^{19}(1+O(1/q))$, $P_0\sim q^7/\sigma$, $s\to\sigma$. El peso efectivo $1/P_0$ es común a todas las etiquetas. Es posible que $P_0$ sea racional no entero.

Para el sitio uniforme de esta tabla uso $E$, los indicadores $I_i$ y $D=\sum_i I_i$. Entonces $EI_i=\rho/P_0$ y $EI_i I_{i'}=\rho/P_0^2$ para $i\ne i'$. Defino
$$
 A=(D-1)1_{D\le3\sqrt P},\quad
 H_i=P_0 E I_i1_{D\ge2},\quad C_i=P_0 E I_i(A-s)^2,\quad
 h=\sum_i H_i/P_0,\quad C=\sum_i C_i/P_0,\quad w=E(D-1)_+ .
$$
El recorte es inactivo. La fracción de bloques de nivel $\ell\ge3$ entre los que activan una etiqueta es $\theta=(q^5-1)/(q^7-1)$. Sobre cada recta hay un punto con $A=k-1$ en los niveles iniciales y $k-1$ puntos con $A=1$ en los restantes. Los otros aciertos son simples. Luego
$$
 H_i=\rho\,\frac{1+\theta(k-2)}q,\qquad
 C_i=\rho\left(\frac{(1-\theta)(k-1)^2+\theta(k-1)}q
                -2s\,\frac{k-1}q+s^2\right).                            \tag{3}
$$
En particular $H_i\sim1/q$, $C_i\sim\sigma^2q$, $w\le h\sim s/q$ y $Ch=s^4+o(1)$. La fracción de huecos es $1-\rho s+w\to1-\sigma$. La tabla no cubre todo el intervalo.

### 2.2. Permutaciones que equilibran todas las parejas

Al olvidar $r$ y $z$ en los parámetros queda un **bloque base**. El sufijo de una etiqueta en él todavía depende de $r$. Hay
$$
 q(q-1)\sum_{\ell=1}^7 q^{\ell-1+2(7-\ell)}=q^{14}-q^7
$$
bloques base. Para cada uno de los $q^5$ valores de $(r,z)$ formo un lote de posiciones con esos parámetros y todos los bloques base. Añado los huecos a los lotes de modo que cada tamaño sea $G$ o $G+1$, con
$$
                         G=\lfloor n/q^5\rfloor\sim q^{14}.              \tag{4}
$$
Es posible por la cuenta de sitios anterior. Se numeran las posiciones de cada lote de tamaño $m$ por $\mathbb Z/m\mathbb Z$. En el grupo de filas $g=0,\ldots,G-1$, se usa primero la permutación
$$
                  \pi_g(j)=\pi(j+g\bmod m)                             \tag{5}
$$
dentro de ese lote, con una biyección $\pi$ fija por lote. Después se trasladará el punto en el plano de llegada, dejando fijos los huecos añadidos. Esa segunda permutación puede cambiar $z$ y por ello también el lote.

Para cada $j$, al variar $g$, se ven en (5) todos los bloques del lote salvo a lo sumo uno. Con $r$ fijo, la cuenta de (1) da **exactamente** $k(k-1)$ bloques que activan cada pareja. Cada etiqueta se activa en
$$
 B_1=k(q^7-q^5),\qquad B_2=k(q^5-1)                                     \tag{6}
$$
bloques de los dos primeros niveles y del resto respectivamente. Estas cuentas valen para todo $r$, aunque cambien los sufijos. A lo sumo hay que restar una unidad por la posición omitida.

Para cualquier $\sigma$ se puede tomar una subsucesión con $q^5\mid n$ y sin omisiones. Elijo fracciones $a/b\to\sigma$ en $(0,1)$, primos $q\equiv1\bmod ab$ arbitrariamente grandes y $k=1+a(q-1)/b$. Entonces $k-1\mid(q^7-1)^2$ y $\lambda P_0^2=q^5 k(q^7-1)^2/(k-1)$. Para recordar la existencia de esos primos, si $m=ab>1$, tomo un entero $L$ múltiplo de $m$ y de todos los primos hasta una cota dada, tan grande que $\Phi_m(L)>1$. El polinomio ciclotómico es mónico entero con término independiente uno, por inducción en $X^m-1=\prod_{d\mid m}\Phi_d(X)$ y división mónica. Un divisor primo $q$ de su valor no divide $L$ ni $m$. Como $X^m-1$ es separable módulo $q$, el orden de $L$ módulo $q$ es exactamente $m$, de donde $m\mid q-1$. Para $m=1$ basta la infinitud de los primos.

## 3. Restos fijos y desplazamientos

### 3.1. Espacios de las filas

Trabajo en $E_0=\mathbb F_{q^9}$. Las raíces de $x^{q^9}-x$ en un cuerpo de descomposición son distintas y forman ese cuerpo finito por el Frobenius. Escojo una inyección lineal $\iota:\mathbb F_q^7\to E_0$ y una forma no nula $L:E_0\to\mathbb F_q$. La pareja $\langle u,x\rangle=L(ux)$ es no degenerada, ya que multiplicar por $u\ne0$ es una biyección.

Se elegirá un subespacio $U\subset E_0$ de dimensión cinco. Sean $U^*$ su dual, $W=U^\perp$ de dimensión cuatro y $\pi_U:E_0\to U^*$ dada por $\pi_U(z)(u)=L(uz)$. Para $a\in E_0$ escribo
$$
 \mathcal B_a X=(a X,\pi_U(a^q X)),\qquad Q=(Y,Z)\in E_0\times U^*.
$$
Esta aplicación es lineal en cada argumento sobre $\mathbb F_q$. Una fila es $(g,X,Q)$. Su resto de etiqueta $i$ es
$$
                  \xi_i=(g,Q-\mathcal B_{\iota(i)}X).                 \tag{7}
$$
Dos filas distintas con ese resto comparten el grupo y tienen $X$ distintos. No pueden compartir un segundo resto, por la primera coordenada de $\mathcal B_a X$ y la inyectividad de $\iota$.

Reparto $N$ filas entre los $G$ grupos en tamaños $N_g$ que difieren a lo sumo en uno. Elijo en §4 una lista común $\mathcal X$ de
$$
 M=\left\lceil N/(G q^{14})\right\rceil\sim q^{8{,}48}
$$
valores distintos de $X$. Recorro en cada grupo esta lista, con todas las $q^{14}$ elecciones de $Q$ para cada $X$, hasta completar $N_g$. Se tiene $(M-1)q^{14}\le N_g\le Mq^{14}$, así que a lo sumo falta parte de la última capa, o toda ella. Cada fibra de (7) tiene a lo sumo $M$ filas. Hay a lo sumo $Gq^{14}\sim q^{28}$ restos por etiqueta, menor que $P_0^4$ para $q$ grande porque $\sigma<1$. También $M=O(n^{0{,}448})$.

### 3.2. Dos leyes de la semilla

La consulta $\omega$ usa un sitio $j$ uniforme e independiente de una semilla $(\alpha,\tau,\gamma)$ con componentes independientes. En la **ley completa**, $\alpha,\tau$ son uniformes en $U$, y $\gamma$ uniforme en $E_0$. La **ley principal** es la anterior condicionada a $\alpha\ne0$. Probaré (9) de B-295 en las dos, calculando el efecto de condicionar. No se descarta la forma cero durante el cálculo de la ley completa.

Fijado el bloque tras (5), escribo su etiqueta como
$$
               \iota(i(t))=a_0+t a+t^2 B .                              \tag{8}
$$
Aquí $a$ tiene letra uno en el nivel $\ell$ y $B$ tiene allí letra cero, hablando de las preimágenes. Para $\ell\le2$, $B\ne0$ y $a,B$ son independientes. Uso dos formas $m_1,m_2$ sobre $Q$. El par de coeficientes $(v_*,u_*)\in E_0\times U$ representa la forma $m(Q)=L(v_*Y)+Z(u_*)$. Abrevio por $m\mathcal B_c$ la forma sobre $X$ de coeficiente $v_*c+u_*c^q$, vía $L$. Trasladaré el punto del plano por $(L_1,L_2)$, donde
$$
 L_1=m_1(Q-\mathcal B_{a_0}X)+m_2\mathcal B_a X,\qquad
 L_2=m_2(Q-\mathcal B_{a_0}X).                                           \tag{9}
$$

**Niveles uno y dos.** Pongo
$$
 \beta=B^{q-1},\qquad R=a/B,\qquad d_*=a^q-a\beta=B^q(R^q-R)\ne0,
$$
pues $R\notin\mathbb F_q$. Tomo
$$
 m_1=(-\alpha\beta,\alpha),\qquad
 m_2=(\alpha d_*/B-\tau\beta,\tau).                                     \tag{10}
$$
Se cumple $m_1\mathcal B_B=0$ y $m_2\mathcal B_B=m_1\mathcal B_a$ de coeficiente $\alpha d_*$. Sobre la gráfica $Q=\mathcal B_{\iota(i(t))}X$, (9) da
$$
           L_1=L\big(d_*[\tau+(R+t)\alpha]X\big),\qquad L_2=t L_1.        \tag{11}
$$
En efecto $m_2\mathcal B_a$ tiene coeficiente $d_*(R\alpha+\tau)$. Para $\alpha\ne0$ las formas $m_1,m_2$ son independientes por sus restricciones a $\mathcal B_B$ y porque $m_1\ne0$. Si $\alpha=0$, $\tau\ne0$, queda $L_1=L(d_*\tau X)$ y $m_2\ne0$. Con $\alpha=\tau=0$ la traslación es nula.

**Niveles desde tres.** Se tiene $B=0$ y $a\ne0$. Asigno a cada $J$ un subespacio distinto de dimensión dos en $U$, con base ordenada $u_J,v_J$. Hay al menos $q^6$ opciones tomando grafos de aplicaciones de dos a tres coordenadas. Elijo
$$
 m_1=(-u_J a^{q-1},u_J),\qquad
 m_2=(\gamma/a-v_J a^{q-1},v_J).                                        \tag{12}
$$
Siempre son independientes. Ahora $m_1\mathcal B_a=0$, $m_2\mathcal B_a$ tiene coeficiente $\gamma$ y sobre la misma gráfica $L_1=L(\gamma X)$, $L_2=tL_1$. Se incluye $\gamma=0$.

En ambos casos, por linealidad, $L_2-tL_1$ depende solo de $Q-\mathcal B_{\iota(i(t))}X$ dentro del grupo. La consulta y el grupo fijan el bloque y el punto anterior a la traslación. Así (1) se decide por (7) y la consulta, incluso para etiquetas inactivas. Para cada fila y semilla se aplica una sola permutación de sitios, pues las traslaciones en (9) dependen del bloque y no de $z$.

## 4. Segundo momento en las dos leyes

Evalúo las funciones de la tabla en el sitio permutado de la fila $x$ y consulta $\omega$. Como en (3) de B-295, el vector $F_\omega(x)$ da, para cada acierto $i$, un uno en la coordenada $(i,\xi_i(x))$, y ceros en las demás. Pongo $b_\omega(x)=1_{D=1}F_\omega(x)$ y $T_\omega(x)=(A-s)F_\omega(x)$. El bloque de $T$ de etiqueta $i$ se denota por $T_i$. Probaré simultáneamente para cada etiqueta y en ambas leyes que
$$
 \Sigma_i(x,x')=\mathbf E_\omega
       \langle T_{\omega,i}(x),T_{\omega,i}(x')\rangle,\qquad
 \max_x\sum_{x'}\left|\Sigma_i(x,x')-\frac{C_i}{P_0}1_{x=x'}\right|
       \ll \frac{q^{-0{,}52}}{P_0}.                                      \tag{13}
$$
La constante puede depender de $\sigma$. La suma en $i$ da $O(q^{-0{,}52})$ en la norma de suma absoluta por fila y, por simetría, en norma de operador. Es más pequeño que los errores de (9) de B-295. La diagonal es exacta por la permutación. Fuera de la diagonal solo puede contribuir un resto compartido.

### 4.1. La cuenta exacta en una recta

Para filas distintas de igual resto de $i$, sea $\Delta=X'-X\ne0$. Fijando la semilla y el bloque de llegada, el primer sitio es uniforme en el plano por el sorteo de $j$. El bloque y después el primer acierto no sesgan la semilla. Condicionado a ese acierto hay dos puntos de la misma recta, separados en la primera coordenada por (11) aplicada a $\Delta$, o por $L(\gamma\Delta)$ en (12). El primer punto es uniforme aun al fijar ese desplazamiento. Sobre la recta,
$$
 \mu=E_{\rm recta}(A-s)=(k-1)/q-s=-1/P_0,\qquad
 V_{\rm recta}=\operatorname{Var}_{\rm recta}(A-s)\le q ,
$$
por (1). Un desplazamiento uniforme da producto medio $\mu^2$. El desplazamiento cero determinista da $\mu^2+V_{\rm recta}$.

En (12) el desplazamiento es uniforme. Para (11) escribo $w_0=\Delta d_*$ y $z_0=Rw_0$. Se obtiene producto medio $\mu^2+cV_{\rm recta}$ con los coeficientes siguientes.

| Condición | Ley completa | Ley principal |
|---|---:|---:|
| $w_0\notin W$ | $0$ | $0$ |
| $w_0\in W,\ z_0\notin W$ | $0$ | $-1/(q^5-1)$ |
| $w_0,z_0\in W$ | $1$ | $1$ |

En la primera línea $\tau$ da la uniforme. En las otras dos, el sumando de $t$ desaparece y queda $L(\alpha z_0)$. Si $z_0\notin W$, en la ley principal la medida es $q^5/(q^5-1)$ veces la uniforme menos $1/(q^5-1)$ veces el átomo en cero. Esto explica el signo. En la ley completa las entradas fuera de la diagonal son no negativas. En la principal usaré valores absolutos.

### 4.2. Elegir un solo subespacio para todas las etiquetas

Para cada $\Delta\ne0$ defino un mayorante común, con $w_0,z_0$ calculados de nuevo para cada término,
$$
 R_U(\Delta)=\frac{q}{b_0}
 \sum_{\ell=1,2}\ \sum_{J,V}
 \left(1_{\{w_0,z_0\in W\}}+
          \frac{1_{\{w_0\in W\}}}{q^5-1}\right),\qquad R_U(0)=0.            \tag{14}
$$
Para una etiqueta fija y cada $\ell,J,V$ hay a lo sumo un bloque que la activa, pues determina el prefijo y $U_0$. Los parámetros $a,B$ no dependen de estos dos datos. El indicador doble tampoco depende de $t$. Como la probabilidad de acierto es $\rho/P_0$ y distribuye el bloque uniformemente entre sus $b_0$ bloques, el módulo de la entrada fuera de la diagonal está acotado por
$$
                  \frac{\rho}{P_0}\left(P_0^{-2}+R_U(\Delta)\right).   \tag{15}
$$

Escojo primero $W$ uniforme de dimensión cuatro y $U=W^\perp$. Para cada término $w_0,z_0$ son linealmente independientes sobre $\mathbb F_q$, por $R\notin\mathbb F_q$. La probabilidad de que ambos caigan en $W$ es
$$
       \frac{(q^4-1)(q^4-q)}{(q^9-1)(q^9-q)}=O(q^{-10})
$$
al contar pares ordenados independientes y extenderlos a bases. La de $w_0\in W$ es $(q^4-1)/(q^9-1)$. Hay $O(q^{11})$ términos en (14) y $b_0\asymp q^{11}$. Resulta $\mathbf E_U\sum_\Delta R_U(\Delta)=O(1)$. Fijo un $U$ con esa suma $O(1)$.

También se tiene $\max_\Delta R_U(\Delta)\ll q^{-2}$ para **cualquier** $U$. En efecto, fijada $\Delta\ne0$, cada par en $W^2$ del primer indicador recupera a lo sumo una pareja $(a,B)$ por
$$
        R=z_0/w_0,\qquad B^q=\frac{w_0}{\Delta(R^q-R)},\qquad a=RB.       \tag{16}
$$
El Frobenius es biyectivo. Por nivel la inyección de $J$ y la lectura de $V$ hacen que haya a lo sumo $q^8$ posibilidades. Para el segundo indicador basta el denominador $q^5-1$ y la cuenta de todos los parámetros. Esto da el máximo anunciado.

### 4.3. La primera coordenada de las filas

Elijo una lista sin repeticiones de tamaño $M$ tal que, simultáneamente,
$$
 \begin{aligned}
 \max_{X\in E_0}\sum_{X'\in\mathcal X} R_U(X'-X)&\ll q^{-0{,}52},\\
 |\mathcal X\cap \mathcal H|&=M/q+O(\sqrt{(M/q)\log q})
                \quad\text{para cada hiperplano afín }\mathcal H.
 \end{aligned}                                                          \tag{17}
$$
He aquí una prueba de existencia. Tomo una muestra uniforme sin reemplazo. Para un peso $f$ y un parámetro real $t$, la media de $\exp(t\sum_{X'\in\mathcal X} f(X'))$ es a lo sumo la potencia $M$ de la media de $\exp(tf)$ en todo $E_0$. En efecto, es la media de los productos de $M$ factores con índices distintos. Con su suma fijada el máximo se alcanza cuando todos los números son iguales. Reemplazar dos por su media conserva los términos lineales en la pareja y aumenta o mantiene los de producto. Entre los máximos en el compacto de números no negativos se puede elegir uno de suma de cuadrados mínima, que por ello tiene todos los números iguales.

Para $f=R_U(\cdot-X)$ tomo $B_*=C_0 q^{-2}$ mayorante positivo y $t=1/B_*$. Por convexidad $e^{tf}\le1+(e-1)tf$. Con $p_*=M/q^9$ y $S=\sum R_U$ resulta
$$
 \Pr\left\{\sum f(X')>(e-1)p_* S+20B_*\log q\right\}\le q^{-20}.
$$
Para el indicador de un hiperplano, de media $1/q$, el logaritmo del momento exponencial de la suma centrada es a lo sumo $(M/q)(e^t-1-t)\le(M/q)t^2$ para $|t|\le1$. Con ambos signos de $t$ de módulo $\sqrt{20q\log q/M}$ se obtiene error $\le 2\sqrt{20(M/q)\log q}$ salvo probabilidad $\le 2q^{-20}$. Hay a lo sumo $q^{10}$ hiperplanos y $q^9$ centros $X$. La unión de los fallos tiene probabilidad menor que uno para $q$ grande. Como $p_*\sim q^{-0{,}52}$, se prueba (17).

Sumando (15) en una fibra hay a lo sumo una fila para cada $X'$. El primer término cuesta $M/P_0^2=O(q^{-5{,}52})$ dentro del paréntesis. El otro se suma con (17). Esto prueba (13), también para las filas de la última capa.

## 5. Qué se ve en una sola consulta

Escribo $E_x$ para la media de filas y evalúo en el sitio de la consulta. Para $i\ne i'$ defino
$$
 \begin{aligned}
 F_{\omega,i}^{\,0}&=E_x I_i,& s_{\omega,i}&=E_x I_i1_{D=1},\\
 H_{\omega,i}&=P_0 E_x I_i1_{D\ge2},&
 C_{\omega,i}&=P_0 E_x I_i(A-s)^2,\qquad K_{\omega,ii'}=E_x I_i I_{i'} .
 \end{aligned}
$$
Para **toda** consulta de la ley principal, sean cuales sean las biyecciones de (5), se cumple
$$
 \begin{aligned}
 \left(F_{\omega,i}^{\,0},s_{\omega,i},H_{\omega,i},C_{\omega,i}\right)
   &=\left(\rho/P_0,(\rho-H_i)/P_0,H_i,C_i\right)
                         (1+O(q^{-6{,}48})),\\
 K_{\omega,ii'}&=\frac{\rho}{P_0^2}
       \left(1+O\left(q^{-6{,}48}+q^{-2}1_{q^5\nmid n}\right)\right).
 \end{aligned}                                                          \tag{18}
$$
Los errores relativos de la primera línea se entienden por componente. Las constantes son uniformes en las etiquetas y en la consulta. En la ley completa vale lo mismo reemplazando $q^{-6{,}48}$ por $q^{-3{,}74}\sqrt{\log q}$, salvo las semillas con $\alpha=\tau=0$, de probabilidad $q^{-10}$.

**Prueba.** En cada grupo con bloque de llegada, cada punto de ese plano recibe la fracción
$$
                     q^{-2}(1+O(q^2/M))                                \tag{19}
$$
de las filas del grupo cuando $\alpha\ne0$. Fijado $X$, las dos formas en $Q$ tienen rango dos. Las capas enteras dan la uniforme. La parte que puede faltar de una capa cuesta $O(1/M)$ en error absoluto. Si $\alpha=0,\tau\ne0$, en (10) la primera forma es una forma no nula en $X$ y la segunda es uniforme al variar $Q$ con $X$ fijo. Por la segunda línea de (17) se añade solo $O(\sqrt{q\log q/M})$ al error relativo en (19). En (12) el rango en $Q$ siempre es dos.

Como $N_g/N=G^{-1}(1+O(G/N))$, cada grupo tiene el peso debido salvo error relativo $O(q^{-22{,}48})$. En la cuenta ideal sin omisiones, usando el peso $q^5/n$ por grupo y la fracción exacta $q^{-2}$ por punto, los recuentos de (6) y (1) dan las componentes de (18) sin error. En efecto todos los lotes tienen las mismas cuentas por etiqueta y pareja tras promediar en el plano. Reemplazar $q^5/n$ por $1/G$ cuesta $O(1/G)$ relativo.

Una omisión cuesta a lo sumo una de $k(k-1)$ activaciones para una pareja. Para una etiqueta los totales de aciertos, simples, múltiples y suma de $(A-s)^2$ en sus aciertos, sumando los planos de un lote completo, son respectivamente de órdenes $q^9,q^9,q^8,q^{10}$ por (6). Para los múltiples se usa $B_1+(k-1)B_2$ y para el último total cada uno de los $B_1$ planos aporta $(k-1-s)^2+(q-1)s^2$. Una sola omisión resta a lo sumo $O(q),O(q),O(q),O(q^2)$ respectivamente. Los errores relativos quedan absorbidos en (18). Todas las sumas usan pesos no negativos, por lo que admiten el mismo error relativo de (19). Esto prueba (18), incluida la subsucesión sin omisiones.

**Consecuencias por etiqueta y para el rango.** En ambas leyes, para cada semilla fija, la media en $j$ de cada componente es exactamente la referencia de (18), por la permutación. En la completa, el coste en media de error relativo de las semillas exceptuadas es por tanto a lo sumo $2q^{-10}$ para cada componente. En particular
$$
 \begin{gathered}
 \mathbf E_\omega\sum_i|s_{\omega,i}-1/P_0|=O(1/q),\qquad
 \mathbf E_\omega H_{\omega,i}=H_i,\\
 \mathbf E_\omega\sum_i P_0^{-1}
    \left(\left|\frac{H_{\omega,i}}{H_i}-1\right|
         +\left|\frac{C_{\omega,i}}{C_i}-1\right|\right)=o(1).
 \end{gathered}                                                         \tag{20}
$$
La primera se obtiene sumando el error de (18) y $s(1-\rho)+h$. Esto resuelve en esta tabla la objeción de la revisión a la versión por etiqueta de (15) de B-295. La tercera es relativa incluso cuando $H_i$ tiende a cero.

Aclaro qué implica para el método matricial de B-295. Con todas las consultas y etiquetas a la vez,
$$
 \operatorname{rank}F\le r_0:=v_0G q^{14}=O(q^{35})=o(N/V_n),\qquad
 V_n=n^{(3v-1)/2}/(\log n)^{5/2}.
$$
En efecto las columnas por etiqueta son funciones de (7), $N\sim q^{36{,}48}$ y $19(3v-1)/2=1{,}0165$. Las normas cuadráticas promedian sobre filas y consultas y suman sobre coordenadas. Se tiene $\|F\|^2=\rho s$, $\|F-b\|^2=h$ y $C\ll V_n$. En cada consulta $F-b$ tiene a lo sumo $q$ unos por fila y $M$ por columna. Su norma de operador al cuadrado es a lo sumo $qM=O(n^{0{,}817})$ por Cauchy. Son a lo sumo $nq^{19}$ consultas.

Por ello las pruebas de los §§4–5 de [B-295](../rango_producto/corregido.md) dan, para el error cuadrático mínimo $\mathcal E(m)$ de aproximar $b$ por rango $\le m$ y norma euclídea puntual $\le1$, uniformemente para $0\le m\le N$ con $\delta=m/N$,
$$
 \frac{s^4}{s^3+C\delta}-o(1)\le\mathcal E(m)
 \le\frac{sh}{s\delta+h}+o(1),\qquad
 \mathcal E(m)=\frac{s H_i}{\delta+H_i}+o(1).                              \tag{21}
$$
Explicito la aplicación. Por (13) la energía de cualquier proyección de $T$ de rango $r$ es $(C+o(1))r/N$. El producto de $T+s b$ con un candidato acotado es $O(\sqrt{h E D^2})=o(1)$ por Cauchy en los sitios múltiples. Para la proyección $\Pi$ en las columnas de $F$ y el candidato $M'$ se obtiene
$$
 \|\Pi(T+sF)\|^2\le C\delta+s^3+o(1),\qquad
 \langle T+sF,F-M'\rangle=s^2+o(1),
$$
usando $Cr_0/N=o(1)$ para la proyección en las columnas de $F$. Cauchy con $F-M'$ y $\|F-b\|=o(1)$ da la cota inferior. La cota superior usa (16) del §5 citado. Su prueba gaussiana para una matriz común solo usa las cotas de soporte y norma anteriores, una cantidad polinómica de consultas y $\delta>n^{-0{,}058}$, que da $m-r_0\gg n^{1{,}862}$. La energía media de $F-b$ es $h$ y (20) da la uniformidad de los simples de (15). Por tanto el multiplicador del §5 y su argumento de concavidad dan $sh/(s\delta+h)+o(1)$. Para $\delta\le n^{-0{,}058}$ sirve la matriz nula porque $\delta=o(h)$. Finalmente $Ch=s^4+o(1)$ y $h=sH_i$ por (3), lo que da la igualdad uniforme. En $\delta/H_i\to1$ el límite es $\sigma/2$, conforme a (20R) del dictamen.

## 6. La prueba que distingue el movimiento de las parejas

Sea $S_{e}(j,\eta)$ el conjunto de filas que dan los dos aciertos de $e=\{i,i'\}$ en la posición $j$ y con semilla $\eta=(\alpha,\tau,\gamma)$. Para cada semilla de la ley principal y todas las posiciones distintas $j,j'$,
$$
       \frac{|S_e(j,\eta)\cap S_e(j',\eta)|}{|S_e(j,\eta)|}
                         \ll q^{-1}.                                   \tag{22}
$$
El denominador es positivo por (18). De hecho funciona con cualesquiera permutaciones iniciales por grupo, incluso fuera de (5), siempre que haya algún acierto inicial. La segunda posición puede elegirse conociendo la semilla, la primera posición, la pareja y toda la tabla, y debe ser común a las filas.

### 6.1. Dos sistemas de ecuaciones

Trabajo en un grupo que activa la pareja en ambas posiciones. Los dos puntos de llegada tras la primera permutación son distintos. Si pertenecen al mismo bloque, la misma traslación no puede llevar ambos al único punto común de las rectas. Si son bloques distintos, cada acierto conjunto exige dos ecuaciones afines con partes lineales $L_1,L_2$ sobre $X,Q$. Sus restricciones en $Q$ tienen rango dos. Probaré que los dos espacios de formas lineales son distintos.

Ambos bloques tienen el mismo nivel y los mismos parámetros $t,t'$ de la pareja. Dado $J$, las dos etiquetas fijan el bloque por (1). Por tanto los $J$ son distintos. En niveles $\ell\ge3$ los espacios ya se distinguen al restringir las formas a $Z$, por los subespacios elegidos en (12).

En niveles uno y dos han de ser distintos los vectores $B,B'$ por inyectividad. Como el cociente
$$
 c=\frac{\iota(i(t'))-\iota(i(t))}{t'-t}=a+(t+t')B
$$
es común y $t+t'\in\mathbb F_q$, se tiene $d_*=c^q-c\beta$ en el primer bloque y la fórmula análoga en el segundo. La letra de $c$ en el nivel vale uno. Escribo $d_1=d_*/B$ y uso primas para el segundo bloque. Supongamos iguales los dos espacios de formas. Al restringir a $Q$ también son iguales.

* Si $\alpha,\tau$ son independientes, la proyección de las dos formas sobre los coeficientes de $Z$ da la misma base ordenada $\alpha,\tau$. Así se deben tener $m_1=m_1'$ y $m_2=m_2'$. Por (10) se obtiene $\beta'=\beta$ y $d_1'=d_1$, luego $B'=B$.
* Si $\tau=l\alpha$, $l\in\mathbb F_q$, el espacio restringido a $Q$ tiene base $(-\alpha\beta,\alpha),(\alpha d_1,0)$. Su igualdad con el otro obliga a $d_1'=a_* d_1$ y $\beta'-\beta=e_* d_1$ para $a_*\in\mathbb F_q^*$ y $e_*\in\mathbb F_q$. De $B'd_1'=c^q-c\beta'$ se sigue $a_*B'=B-e_*c$. Leyendo la letra del nivel se obtiene $e_*=0$. Luego $\beta'=\beta$ y $m_1'=m_1$. La restricción a $Q$ es inyectiva en el supuesto espacio común de dimensión dos. Esto exige $L_1'=L_1$ como formas completas. Pero al restringir a la gráfica de $i(t)$, (11) da como diferencia de coeficientes $\alpha d_*(a_*-1)c/B$, no nula salvo $a_*=1$. Otra vez se sigue $B'=B$.

Ambos casos contradicen la distinción de bloques. Es esencial comprobar también la coordenada $X$ en el segundo caso. Las proyecciones a $Q$ sí pueden coincidir.

### 6.2. Qué proporción de las filas sobrevive

El sistema conjunto tiene rango al menos tres. Si la restricción a $Q$ tiene rango al menos tres, para cada $X$ hay a lo sumo $q^{14-3}$ soluciones en $Q$. Si tiene rango dos, la eliminación de $Q$ deja una ecuación afín no trivial en $X$. Por (17) se cumple en $O(M/q)$ capas, y en cada una quedan a lo sumo $q^{14-2}$ soluciones. En ambos casos hay $O(Mq^{11})$ filas comunes, incluso con la última capa incompleta. En cambio el primer acierto tiene $\asymp M q^{12}$ filas por (19) siempre que el grupo lo active. La suma sobre esos grupos prueba (22).

### 6.3. Permitir además un cambio de semilla

Se pueden escoger las biyecciones de (5) para que, para **cada** pareja y **cualesquiera** $j\ne j'$, a lo sumo nueve grupos activen la pareja en ambas posiciones. Entonces para cualquier semilla inicial de la ley principal y cualquier semilla final, incluso de la completa,
$$
     \frac{|S_e(j,\eta)\cap S_e(j',\eta')|}{|S_e(j,\eta)|}
       \ll \begin{cases}
                q^{-3},&\eta=\eta',\\
                q^{-2},&\text{en general}.
            \end{cases}                                                \tag{23}
$$
En efecto, hay $\asymp q^2$ grupos iniciales activos por la cuenta de parejas en §2.2. A lo sumo nueve conservan la activación y con la misma semilla se aplica además §6.2 a cada uno.

Para probar la existencia escojo las biyecciones de los lotes uniformes e independientes. Para una pareja fija en un lote de tamaño $m$, las preimágenes por $\pi$ de los sitios que la activan forman un subconjunto uniforme de tamaño $k(k-1)$. La probabilidad de contener $h_0$ puntos distintos prefijados es a lo sumo $(k(k-1)/m)^{h_0}\ll_{h_0}q^{-12h_0}$.

Para posiciones en lotes distintos, la probabilidad de que seis o más grupos las activen simultáneamente es $O(G^6 q^{-144})=O(q^{-60})$. Se suman $O(q^{52})$ elecciones de pareja y posiciones. Para posiciones en el mismo lote basta considerar la diferencia no nula $d'$ entre ellas. Diez grupos comunes darían diez aristas distintas $z\mapsto z+d'$ con ambos extremos dentro del subconjunto. De cada arista escogida se descartan a lo sumo otras dos por compartir un extremo, también si $2d'=0$. Por tanto hay cuatro aristas con ocho extremos distintos. Para el lote, diferencia y pareja fijos, la probabilidad es $O(m^4 q^{-96})=O(q^{-40})$. Hay $O(q^{5+14+14})$ elecciones. La suma de los fallos tiende a cero. No se requiere independencia entre parejas de un mismo lote.

## 7. El intervalo de enteros

Vuelvo a todas las clases auténticas de la franja del §1. Escribo $I=[1,n]\cap\mathbb Z$, $X_p(t)=1_{t\equiv a_p\bmod p}$ en todos los enteros, $D=\sum_p X_p$, $s=\sum_p1/p\to\log(v/u)$ y $E$ para la media en $I$. Uso la consulta exacta de B-295. La fila $x$ recorre $\{0,\ldots,H-1\}^4$, $Y=\lfloor n^{0{,}46}\rfloor$, $t=j+x\cdot y$, con $j$ uniforme desde $1-4HY$ hasta $n+4HY$. Cada $y_i$ es diferencia de dos uniformes de $\{0,\ldots,Y-1\}$, todos los sorteos independientes.

### 7.1. Una misma consulta distribuye todas las parejas

Fuera de un conjunto de $y$ de probabilidad $O((\log n)^{-3})$, para **todo** $j$, todos los módulos $m=p$ o $pp'$ de la franja con $p\ne p'$, y todos los restos $a$, vale
$$
     \frac1N\#\{x:j+x\cdot y\equiv a\bmod m\}
       =\frac{1+O(n^{-0{,}202}(\log n)^2)}{m}.                          \tag{24}
$$
No hay restricción $t\in I$ en (24). Se puede imponer para todo $x$ a la vez en el interior $1+4HY\le j\le n-4HY$. Esto da la estadística de cada pareja por resto chino, independientemente de las clases y aun si se eligen tras ver $y$.

**Prueba.** Excluyo $y=0$, $\|y\|_\infty<Y/\log n$ y $g=\gcd(y_1,\ldots,y_4)>\log n$. La probabilidad puntual en cada coordenada es $\le1/Y$ y la de cada resto módulo $d\le Y$ es $\le3/d$. Basta sumar $(3/d)^4$ desde $\log n$ hasta $Y$ para el máximo común divisor no nulo.

Excluyo además que exista $z\in\mathbb Z^4$ no nulo con $\|z\|_\infty\le T_*=Y^{1/3}/\log n$ y $z\cdot y=0$. Rehago la cuenta (12) de B-295. Para $z$ primitivo de norma máxima $a_*\le T_*$ reservo una coordenada de módulo $a_*$. La congruencia de las otras tres módulo $a_*$ tiene $a_*^2$ soluciones por primitividad. Pagando $(3/a_*)^3$ por cada una y $1/Y$ para el valor exigido de la reservada sale $27/(Ya_*)$. Hay $O(a_*^3)$ vectores de esa norma. Basta considerar los primitivos, luego el coste es $O(T_*^3/Y)$.

Fijado un $y$ restante, $y_*=y/g$ es primitivo y $\|y_*\|_2\ge Y/(\log n)^2$. El retículo $K_*=\{z\in\mathbb Z^4:z\cdot y_*=0\}$ tiene rango tres y covolumen $\|y_*\|_2$ en su hiperplano. En efecto el algoritmo de Euclides por columnas transforma la fila $y_*$ en $(0,0,0,1)$ mediante una matriz unimodular. Las tres primeras columnas generan $K_*$ y la altura de la última sobre su hiperplano es $1/\|y_*\|_2$. La celda de puntos más próximos al cero en ese hiperplano es convexa y contiene la bola de radio $T_*/2$. Tiene volumen igual al covolumen, pues sus traslaciones teselan salvo las fronteras de empate de medida cero. Si contiene un punto a distancia $r$, contiene el cono con ese vértice y base el disco de radio $T_*/2$ por el origen perpendicular al radio. Su volumen es $\gg r T_*^2$. Así el radio de recubrimiento es $O(Y/T_*^2)$.

Como $g\le\log n<n^u$ es coprimo con $m$, la congruencia del enunciado especifica una clase de $z\cdot y_*$ módulo $m$. Sus soluciones son una traslación de un retículo de índice $m$, por primitividad. En cada hiperplano permitido forman una traslación de $K_*$ y los hiperplanos distan $m/\|y_*\|_2$. Pasando primero al hiperplano más próximo y después al punto reticular más próximo allí, el radio de recubrimiento en dimensión cuatro es a lo sumo
$$
           R_* \ll \frac{m(\log n)^2}Y+\frac Y{T_*^2}.
$$
La unión de celdas de puntos de la traslación en $[0,H)^4$ tiene volumen $m$ veces su número. Está contenida en la caja ensanchada en $R_*$ por cada lado y cubre la contraída en esa cantidad salvo las fronteras. Como $R_*/H\ll (n^{2v-0{,}46-0{,}48}+n^{0{,}46/3-0{,}48})(\log n)^2$, se obtiene (24).

### 7.2. Qué está justificado para los sitios múltiples auténticos

Con la notación de los §§1 y 6 de B-295 pongo $A=(D-1)1_{D\le3\sqrt P}$, $w=E(D-1)_+$, $H_p=p E X_p1_{D\ge2}$, $C_p=p E X_p(A-s)^2$, $C=\sum_p C_p/p$. Para una consulta defino
$$
 \begin{aligned}
 s_{\omega,p}&=E_x 1_I X_p1_{D=1},\\
 H_{\omega,p}^I&=p E_x 1_I X_p1_{D\ge2},\qquad
 H_{\omega,p}=H_{\omega,p}^I+p E_x 1_{I^c}X_p,\\
 C_{\omega,p}&=p E_x 1_I X_p(A-s)^2 .
 \end{aligned}
$$
Todos los indicadores en la consulta se evalúan en $t=j+x\cdot y$. El exterior figura en $H_{\omega,p}$ porque B-295 usa $F-b$ allí. Con $w\to0$, (24) y la media de $H_{\omega,p}$ dan $\mathbf E_\omega\sum_p|s_{\omega,p}-1/p|=o(1)$ como en B-295. En efecto $E_x X_p=s_{\omega,p}+H_{\omega,p}/p$, la suma de las masas simples es a lo sumo uno incluso para $y$ excepcional, y la contribución media del exterior es $O(HY/n+P/n)$.

Para la tercera estimación de (20) hay un análogo real bajo la **hipótesis adicional** de concentración del §6.3 de B-295. Si $w\to0$ y $H_p C_p-s^2\to0$ en medida de pesos $1/p$, entonces
$$
 \mathbf E_\omega\sum_p\frac1p
 \left(\left|\frac{H_{\omega,p}}{H_p}-1\right|
       +\left|\frac{C_{\omega,p}}{C_p}-1\right|\right)=o(1).              \tag{25}
$$
No supongo esta hipótesis para (24) ni para el transporte del §7.3.

En cada fila de $p$, la cuenta por resto chino da $p E X_p(D-1)=s+O(n^{-u}+P^2/n)$. Se puede sustituir $D-1$ por $A$ con coste $O(P^2/n)$. En efecto, sea $J_p$ el conjunto de sitios de esa fila de grado mayor que $3\sqrt P$ y $L_p$ la suma de $D-1$ en ellos. Las cuentas $m_r$ de los demás primos allí cumplen
$$
       L_p^2/P\le\sum_{r\ne p} m_r^2\le L_p+|J_p|^2
                      \le L_p+L_p^2/(4P),
$$
porque dos de esos sitios no comparten dos primos más dado que $n^{3u}>n$. Por tanto $L_p\ll P$. En particular $H_p>0$ para $n$ grande, y $H_p C_p$ está uniformemente separado de cero. Para $H_p\le1/2$ esto se deduce de Cauchy, $H_p C_p\ge s^2(1-H_p)+o(1)$, y en el resto se usa $A^2\ge A$, luego $C_p\ge s-s^2+o(1)$.

Sea $E_p$ la media uniforme en los sitios múltiples de esa fila en $I$, y $Z_p=H_p A$. Se tiene
$$
 E_p Z_p=s+o(1),\qquad E_p Z_p^2=H_p(C_p+s^2+o(1)).
$$
Como $\sum_p H_p/p\le2w$, bajo las hipótesis de (25) se cumple $E_p|Z_p-s|^2\to0$ en medida de pesos $1/p$. También $1/C_p\to0$ en esa medida.

Comparo $H_{\omega,p}^I/H_p$ con $B_{\omega,p}=(p/s)E_x 1_I X_p(D-1)$. Por (24), $B_{\omega,p}=1+o(1)$ para todo $p$ a la vez si $y$ es bueno y $j$ interior. Esto sucede con probabilidad tendente a uno y $\mathbf E_\omega B_{\omega,p}=(n/(n+8HY))(p/s)E X_p(D-1)=1+o(1)$ uniformemente. La no negatividad implica $\mathbf E_\omega|B_{\omega,p}-1|=o(1)$ uniformemente, sumando la diferencia de medias y dos veces la parte negativa de $B_{\omega,p}-1$.

Al variar $j$ cada sitio de $I$ se usa una vez para cada $x,y$. La desigualdad triangular antes de promediar en $x$ da
$$
 \begin{aligned}
 \mathbf E_\omega\left|H_{\omega,p}^I/H_p-B_{\omega,p}\right|
   &\le E_p|1-Z_p/s|+O(P^2/n),\\
 \mathbf E_\omega\left|C_{\omega,p}/C_p-H_{\omega,p}^I/H_p\right|
   &\le E_p\left|\frac{Z_p^2}{H_p C_p}-1\right|+O(1/C_p).
 \end{aligned}
$$
En la segunda línea se reemplaza $(A-s)^2$ por $A^2$ con coste $O(1/C_p)$ por la cota de $pE X_p A$. Ambos lados derechos tienden a cero en medida de pesos por Cauchy y los momentos anteriores. Los lados izquierdos están uniformemente acotados por las medias de los cocientes, que son $n/(n+8HY)$ para los dos con corte en $I$, y la de $B_{\omega,p}$. Se pueden sumar con peso $1/p$.

Finalmente $\mathbf E_\omega (H_{\omega,p}-H_{\omega,p}^I)\ll (HY+P)/n$ contando en los dos extremos. La suma de los errores relativos ponderados es $O(n^{-0{,}06} C)=o(1)$, usando $1/H_p\ll C_p$ y $C\ll V_n$ de (2) de B-295. Para recordar esta última entrada, en cada bloque diádico $(Q,2Q]$ hacia abajo desde $P$, $Q\ge n^u/2$, el grado $d$ cumple
$$
 E d^2\min(d,3\sqrt P)\ll 1+(Q/P)^{3/2} V_n
$$
por [B-253, (1)](../copias_filas/informe.md) con $k_Q\ll Q/\log n$ primos, $n<Q^3$ y $\lceil n/Q^2\rceil\ge3\sqrt P$ para $n$ grande. En efecto desde grado cuatro se paga a lo sumo una constante por $k_Q^2\sqrt{k_Q\lceil n/Q^2\rceil}/n$ en la media, y hasta grado tres basta una constante. La raíz cúbica de $d^2\min(d,3\sqrt P)$ es subaditiva por tener cociente por $d$ decreciente. Se suman las normas tres por el triángulo, y $(\log n)^3=o(V_n)$. Esto domina $C$ salvo una constante y termina (25).

### 7.3. El paso conservado

Para cualquier pareja $e=\{p,p'\}$ y **cada** fila y semilla auténticas, se cumple
$$
       X_p(t)X_{p'}(t)= X_p(t+pp') X_{p'}(t+pp').                      \tag{26}
$$
Con $1+4HY\le j\le n-4HY-P^2$ ambos sitios están dentro de $I$ simultáneamente para todas las parejas y filas. Para todo $y$ de (24) y todo $j$ de este interior cada pareja tiene $(1+o(1))N/(pp')$ filas iniciales. Todas sobreviven al pasar a $j+pp'$. Incluso sin (24), cada acierto inicial sobrevive en el interior.

En (22) falla cualquier correspondencia común sin puntos fijos entre las posiciones de consulta para la pareja dada. Esto usa las ecuaciones que se ven en las mismas filas desde dos consultas y no exige que la permutación inicial preserve la partición en planos. La [propuesta del §6 de la revisión](../../reviews/lectura_matriz/informe.md) observaba que una traslación no nula dentro de un plano destruye un cruce. Aquí se permiten también destinos en otros planos, y en (23) cambios de semilla. La decisión entre (22) y (26) requiere observar el movimiento conjunto. Los recuentos en (18), el rango pequeño de $F$ y el control (13) no lo determinan.

### 7.4. Trasladar las listas de compañeros después de ver la consulta

El paso entero permite exigir algo más que retener los dos aciertos. Para cada pareja no ordenada $e=\{p,p'\}$ elijo una función $f_e$ real o compleja, soportada en $I$, después de las clases y **antes** de la consulta. Defino $M_{\omega,e}(d)=E_x f_e(t+d)$ y $g=\gcd(y_1,\ldots,y_4)$, con $0\mid d$ solo para $d=0$. Para $0\le R\le HY$ valen las dos estimaciones
$$
 \begin{aligned}
 \mathbf E_\omega \sum_e\max_{|d|\le HY} E_x |f_e(t+d)|
    &\ll \sum_e E |f_e|,\\
 \mathbf E_\omega \sum_e\max_{\substack{|d|\le R\\g\mid d}}
      |M_{\omega,e}(d)-M_{\omega,e}(0)|
    &\ll (Y/H+R/(HY))\sum_e E |f_e| .
 \end{aligned}                                                          \tag{27}
$$
Los máximos son sobre enteros, por separado para cada pareja. El primero admite **todos** los desplazamientos. El segundo compara medias con error decreciente para $R=o(HY)$ y conserva la restricción del máximo común divisor. Si todas las coordenadas de $y$ son pares, por ejemplo, un desplazamiento impar puede cambiar por completo una marca de paridad.

Para probarlo basta una función $f$ y sumar. Con $y\ne0$ pongo $A_*=\|y\|_\infty$ y $m_*=A_*/g$. La probabilidad sobre $x$ de un valor fijado de $x\cdot y$ es $\ll1/(H m_*)$. En efecto, se reserva una coordenada de módulo $m_*$ después de dividir por $g$, y la congruencia en las otras tres tiene $m_*^2$ soluciones en restos. Cada resto cuesta a lo sumo $2/m_*$ porque $m_*\le Y\le H$, y la coordenada reservada cuesta $1/H$. Para el máximo con radio $R$ se puede tomar toda la suma de $|f|$ a distancia $\le 4H A_*+R$ de $j$, multiplicada por esa cota puntual. Al promediar en $j$ el coste es
$$
                       \ll \frac{H A_*+R}{H m_*} E |f| .
$$
Se tiene $\mathbf E_y[1_{y\ne0}/m_*]\ll1/Y$ entendiendo el cociente como cero en el origen. En efecto para $g,m_*$ fijos hay $O(m_*^3)$ vectores, cada uno de probabilidad $\le Y^{-4}$, y se suma en $m_*\le Y/g$ y luego en $g$. En $y=0$ el coste medio del primer máximo es $\ll Y^{-4}(1+HY)E|f|$ incluyendo la probabilidad de ese vector. Esto prueba la primera línea.

Para la segunda, dado $g\mid d$ se puede resolver $z\cdot y=d$ con
$$
             \|z\|_\infty\le L_*=\lceil R/A_*+3m_*\rceil.
$$
Basta resolver la congruencia anterior en las otras tres coordenadas con representantes entre cero y $m_*-1$ y despejar la reservada. Si $L_*\le H$, el cambio de variable $x\mapsto x+z$ deja solo la diferencia de dos cajas. Para **todos** esos $d$ está contenida en la caja ensanchada en $L_*$ menos la contraída en $L_*$, interpretando la segunda como vacía si hace falta. Son $O(H^3 L_*)$ puntos. La media en $j$ del máximo de la diferencia cuesta $\ll (L_*/H)E|f|$ usando $|f|$ en toda esa frontera. Su media en $y$ sirve por $1/A_*\le1/m_*$. Si $L_*>H$, para $n$ grande se tiene $R\gg H A_*$ porque $m_*\le Y=o(H)$. Se usa la cota anterior con radio $R$, ahora $\ll R/(Hm_*)$ por $E|f|$. En $y=0$ no hay diferencia porque solo se admite $d=0$. Queda demostrado (27).

**Consecuencia con solo $w\to0$.** Para $T\ge2$ entero, sea $f_e=1_I X_p X_{p'}1_{D\le T}$. Se tiene $\sum_e E f_e\le T w/2$. Elijo, para cada pareja y tras ver $\omega$, hasta $J_*$ enteros $b$ distintos con $|bpp'|\le HY$. Las listas son comunes a las filas, pero pueden ser distintas para cada pareja. Por (26), en el interior $1+5HY\le j\le n-5HY$ el coste en filas de tener los dos aciertos y algún destino de grado $\le T$ se acota por
$$
  \sum_e E_x X_p(t)X_{p'}(t)
      1_{\{\exists b\ \text{en su lista con }D(t+bpp')\le T\}}
     \le J_*\sum_e\max_{|d|\le HY} M_{\omega,e}(d).                      \tag{28}
$$
El lado derecho tiene esperanza $O(J_*T w)$ sin depender de las listas. Cuando $J_*T w\to0$, para una proporción $1-o(1)$ de consultas, **todas** esas selecciones dejan solo $o(1)$ de la masa inicial con algún grado bajo, pues por (24) la masa inicial es $s^2/2+o(1)$ allí y el interior tiene probabilidad $1-o(1)$. En concreto, para cada selección quedan, salvo peso $o(1)$ de parejas con pesos $1/(pp')$, todas salvo proporción $o(1)$ de sus filas iniciales con grado mayor que $T$ en todos los destinos. Se obtiene aplicando Markov a la cota de (28) primero en la consulta y luego por pareja. Para una fila y una pareja fijas los conjuntos de terceros primos de sus destinos distintos son disjuntos, ya que tres primos comunes darían una diferencia divisible por $p p' r>n$. Si se quiere incluir el origen se añade $b=0$ a la lista. Se puede tomar $J_*,T\to\infty$ suficientemente despacio porque $HY/P^2\to\infty$ y $w\to0$.

Así se obtiene una condición necesaria en el intervalo sin la concentración de (25). El máximo de la primera línea de (27) está fuera de $E_x$. No se ha pagado una elección distinta de los desplazamientos para cada fila individual.

### 7.5. Cambiar de pareja en los sitios de llegada

Se puede iterar el transporte sin perder un factor por cada cambio de pareja. Uso los estados
$$
     \mathcal S=\{(t,e):t\in\mathbb Z,\ e=\{p,p'\},\ X_p(t)X_{p'}(t)=1\}
$$
y el peso inicial por estado $w_\omega(t)=N^{-1}\#\{x:j+x\cdot y=t\}$. Se cuenta **cada** pareja del sitio con ese peso. Para una matriz no negativa $K$ con sumas de filas y de columnas uno sobre $\mathcal S$, el peso terminal es
$$
 w_\omega^K(u,f)=\sum_{(t,e)\in\mathcal S}w_\omega(t)K((t,e),(u,f)).
$$
Para $0\le R\le HY$ y $K$ de desplazamiento $\le R$ se exige $|u-t|\le R$ donde $K((t,e),(u,f))>0$. En la segunda de las fórmulas siguientes se exige además $g\mid u-t$. Si $a$ es una marca fija soportada en los estados de $I$ y $\|a\|_1=n^{-1}\sum_{(u,f)\in\mathcal S}|a(u,f)|$, se cumple
$$
 \begin{aligned}
 \mathbf E_\omega\sup_{K:\,|u-t|\le HY}
     \sum_{(u,f)\in\mathcal S}|a(u,f)|\, w_\omega^K(u,f)&\ll\|a\|_1,\\
 \mathbf E_\omega\sup_{\substack{K:\,|u-t|\le R\\g\mid u-t}}
     \sum_{(u,f)\in\mathcal S}|a(u,f)|\, |w_\omega^K(u,f)-w_\omega(u)|
       &\ll (Y/H+R/(HY))\|a\|_1 .
 \end{aligned}                                                          \tag{29}
$$
En particular se puede elegir la dinámica entera después de conocer la consulta.

Para probarlo, por la suma de cada columna basta en el primer caso el máximo de $w_\omega(u-d)$ para $|d|\le HY$, y en el segundo el máximo de $|w_\omega(u-d)-w_\omega(u)|$ para $|d|\le R$, $g\mid d$. Son exactamente los máximos de (27) aplicados a una sola función $1_{\{u\}}$. Sus cotas en esperanza son $O(1/n)$ y $O((Y/H+R/(HY))/n)$. Se multiplica por $|a(u,f)|$ y se suma. Esta demostración pone el máximo incluso dentro de la suma por estado. La marca con la que se paga sigue fijada antes de $\omega$.

Una dinámica permitida alterna dos operaciones.

* Se mueve cada pareja por un múltiplo de $pp'$ fijado para ella en ese turno. Por (26) esto permuta $\mathcal S$. También se puede permutar de otro modo cada progresión completa, con la cota de desplazamiento requerida.
* Fijado el sitio de llegada, se cambia la pareja mediante una matriz doblemente estocástica sobre sus parejas. Por ejemplo se puede elegir uniformemente una pareja disjunta de la anterior si $D\ge4$, manteniendo la anterior en otro caso. La matriz es simétrica con sumas uno, pues para cada pareja hay $\binom{D-2}2$ opciones disjuntas cuando $D\ge4$.

Cada composición finita es doblemente estocástica por suma de términos no negativos. Para (29) importa el desplazamiento del producto. En particular se pueden dar
$$
                 L_0=\lfloor HY/P^2\rfloor\sim n^{0{,}202}
$$
pasos positivos de tamaño $pp'$ con la regla anterior de elección de pareja en cada llegada. Cada prefijo tiene desplazamiento $\le HY$. Si $1+5HY\le j\le n-5HY$, todos los sitios visitados están en $I$. Bajo $w\to0$ elijo $T\ge4$ con $T\to\infty$ y $Tw\to0$. La marca $a(u,f)=1_I(u)1_{D(u)\le T}$ tiene $\|a\|_1\le T w/2$. La primera línea de (29) limita por una sola cantidad de esperanza $O(Tw)$ la masa en sitios de grado bajo en **cada** tiempo, para **toda** dinámica de la clase con ese límite de desplazamiento por prefijo. Dividiendo por la masa inicial $s^2/2+o(1)$ de (24), para una proporción $1-o(1)$ de consultas resulta lo siguiente.

Para cada una de esas dinámicas, una trayectoria sorteada con la ley inicial normalizada y sus transiciones pasa, con probabilidad $1-o(1)$, una fracción $1-o(1)$ de sus $L_0$ tiempos en sitios de grado $>T$. En efecto, la media de la fracción de tiempos malos tiene la misma cota que cada tiempo y se aplica Markov. El error es uniforme en la elección de las matrices y el argumento vale también para cualquier longitud positiva menor que $L_0$. No se garantiza una trayectoria buena para todas las dinámicas a la vez. Con cambios disjuntos y pasos positivos, los sitios son distintos y dos sitios consecutivos comparten exactamente la pareja transportada, por $n^{3u}>n$. No se afirma que todos los tiempos estén libres de fallos, ni que una elección que concentre varias parejas de salida en una sola pareja de llegada conserve las columnas de suma uno.

### 7.6. Sumas de pasos con muchas representaciones distintas

Esta es una consecuencia aritmética que permite formular una prueba suficiente de pérdida. Pongo $L=\lceil\log n\rceil$, con logaritmo natural. Fijada la consulta, se eligen **en cualquier orden** enteros distintos $1\le b_0,\ldots,b_{L-1}\le n^{0{,}1}$, comunes a todas las trayectorias. Dado el estado inicial $(t_0,e_0)$ se cuentan secuencias de parejas $e_0,\ldots,e_{L-1}$, con $e_i=\{p_i,p'_i\}$, que cumplen
$$
 t_{i+1}=t_i+b_i p_i p'_i,\quad
 X_{p_i}(t_i)X_{p'_i}(t_i)=1\quad(0\le i<L),\qquad t_0,\ldots,t_L\in I.
$$
Al llegar a $t_i$, $1\le i<L$, se exige $e_i\cap e_{i-1}=\varnothing$ si $D(t_i)\ge4$ y $e_i=e_{i-1}$ en otro caso.

Sea $\mathcal R_{t_0,e_0,\boldsymbol b}(d,T)$ el número de esas secuencias con $\sum_{i<L} b_i p_i p'_i=d$ y con al menos $L/2$ índices $1\le i<L$ en que $D(t_i)>T$. Si $w\to0$ y $T$ es entero con $T\to\infty$ y $Tw\to0$, entonces para una proporción $1-o(1)$ de consultas, para **cada** elección de esos multiplicadores, salvo probabilidad $o(1)$ en el estado inicial normalizado, existe un entero $d$ con
$$
     \mathcal R_{t_0,e_0,\boldsymbol b}(d,T)
        \ \ge\ \frac{(T/\sqrt 8)^L}{2n}
        \ \ge\ (T/16)^L .                                              \tag{30}
$$
El entero $d$ puede depender del estado y de los multiplicadores. La excepción en el estado inicial puede depender de estos últimos.

En efecto $L n^{0{,}1}P^2=o(HY)$. Se aplica el §7.5 con esos pasos y elección uniforme de pareja disjunta cuando sea posible. Por la cota simultánea para todos los prefijos, la probabilidad de no tener $L/2$ tiempos altos entre los $L-1$ interiores es $o(1)$, uniformemente en la elección. Salvo probabilidad $o(1)$ de estados iniciales, la probabilidad condicional de éxito es al menos $1/2$. En cada tiempo alto hay al menos $\binom{T-1}2\ge T^2/8$ opciones. Cada secuencia exitosa tiene probabilidad condicional a lo sumo $(8/T^2)^{L/2}$, sin necesidad de sortear una pareja al final. Hay a lo sumo $n$ valores del desplazamiento. Esto prueba la primera desigualdad. Para la segunda, $(2n)^{1/L}\le 2\exp(1)$ y $2\exp(1)\sqrt8<16$.

Las representaciones de (30) tienen **distintos multiconjuntos de sumandos enteros**. En cada sumando se recuperan los dos primos mayores que $n^u$ por factorización y queda el multiplicador, que identifica el índice. La mera permutación de los mismos pasos no produce la multiplicidad. Esto no asegura que los sistemas de congruencias de representaciones distintas sean independientes.

Se obtiene así una condición suficiente para mejorar $1/e$. Bastaría un $C_*>0$ y $\eta>0$ fijos tales que, para todas las asignaciones y $n$ grande, en al menos una fracción $\eta$ de las consultas interiores de (24) se pudieran escoger los multiplicadores anteriores y obtener, en masa inicial normalizada al menos $\eta$, a lo sumo $C_*^L$ representaciones para cada $d$, incluso contando todas las trayectorias sin requisito de tiempos altos. También bastaría imponer un umbral fijo de grado $T_0$ y contar solo trayectorias con al menos $L/2$ tiempos interiores por encima de $T_0$. En efecto (30) excluiría toda sucesión $w\to0$. Habría $\epsilon>0$ con $w\ge\epsilon$ uniformemente para $n$ grande. A corte $c=\exp(-1-\epsilon/2)$ la capacidad total contando extremos es a lo sumo $(1+\epsilon/2+o(1))n$ por la suma recíproca de primos y $\pi(n)=o(n)$. Incluye la franja del §1 que desperdicia al menos $\epsilon n$, así que no hay cobertura y $\limsup\varepsilon_n\le c<1/e$. La cota superior de representaciones sigue abierta.

## 8. Fuentes, comprobaciones y relevo

La idea inicial de combinar las dos potencias de las etiquetas y mezclar por grupos es del orquestador. He usado la [tabla de B-295](../rango_producto/corregido.md) y el [alcance adoptado](../rango_producto/alcance.md), tras comparar el original y la edición corregida con el [dictamen independiente de B-295](../../reviews/lectura_matriz/informe.md). Para (21) he leído asimismo la prueba gaussiana y para (25) la [prueba de B-253](../copias_filas/informe.md). En el §6.1 de B-295 los términos corregidos son $s r_p$ y $s/(s^2+\delta C_p)$. El §5 de esta entrega usa las cotas globales coincidentes y la misma escala de (20R).

Leí las fuentes de la ficha, el estado, el obstáculo y el procedimiento. La lectura del catálogo fuera de la ficha, del diario, de los intentos, de otros antecedentes y de los programas ajenos fue parcial. Los modelos de [campoTernas](../../../concentracion/ronda8/campoTernas.md) y de [B-70](../armonicosp/informe.md) sirven de comparación. Aquí no se exige una representación afín original en todas las posiciones ni la separación por armónicos en el ciclo. [B-275](../ondas_exactas/alcance.md) y [B-265](../cuatro_colores/alcance.md) estudian marcas en tramos y sumas desde una raíz. En (30) la regla de qué parejas son admisibles cambia en cada sitio de llegada. No uso sus resultados como premisas.

Git sin remoto. La referencia local `main` coincidía al inicio con la copia. En un cotejo al cierre era `c71ec4c718b01bc7d6eafcaf373335b0d6ad98a0`, versiones 111/13/227, sin cambios de las fuentes, de los controles utilizados ni de B-299. Se comprobó el alcance actualizado de B-294 y se consultó en parte B-298, sobre desplazamientos y espectro de las fases. B-299 conserva las posiciones de consulta de una sola tabla y compara los sistemas de ecuaciones que se ven en las mismas filas. Los nuevos resultados de otros productores no intervienen en la prueba.

Huellas SHA-256 de las entradas principales y del control de autor.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
0b80f880294edfa271ee4789d2b9e29cf5750a331f916791ea8113363a562cff  research/packets/rango_producto/informe.md
a6d5d69f5da0d25699c3b3b88bbb14c0aef4bde68e9b2e133fc2ca5d9e5a1210  research/packets/rango_producto/corregido.md
85d0a87c0a0d9c2157c8207899c0f1aad6ab96b09650cce212130c2f427a2f2f  research/packets/rango_producto/alcance.md
adaec6bedd809ef83842d762359d3019987edc09f3cc5aafd2ecb699975b51cb  research/reviews/lectura_matriz/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
9595169ca337487d43da247c0ab060282e09b2737c6d9c58d27e2c6fd95589d4  research/packets/cuatro_colores/alcance.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
b8ad3d18cb07cdaca45d8ab6f8eb58b0e91cba6116e027c343ef90bbf8932615  research/packets/mezcla_planos/verificar.py
~~~

En Linux x86_64, Python 3.12.14 y Git 2.56.1, ejecuté las órdenes siguientes o sus equivalentes desde la raíz de la copia.

~~~sh
for f in research/packets/{rango_producto,armonicosp,ondas_exactas,cuatro_colores,copias_filas,mezcla_planos}/verificar.py research/reviews/lectura_matriz/control.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/mezcla_planos --allow-no-receipt --strict-warnings
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

En los siete programas los códigos fueron 0, 0, 10, 10 con los respectivos marcadores y salidas idénticas al optimizar. En el [control propio](verificar.py), bajo límite de ocho segundos y 2 000 000 000 bytes por proceso, en una serie se midieron 1,448 y 1,513 segundos para los positivos y 32 220 KiB de memoria residente máxima de las cuatro ejecuciones. La compuerta estática pasó sin errores ni avisos. El control de espacios no dio diagnósticos y se comprobaron aparte los dos archivos nuevos. El control público de la copia contó 2670 archivos, 482 módulos, 282 lemas y objetivos, 157 investigaciones y 4 reservas.

~~~text
CONTROL_OK ((6318, 312), (1872, 192, 16), 1458, (1764, 72)) (702, 1014, 0, 351, 5) (15500, 20501, 9, 7750, 10) (316, 20) (1208, 191, 3) (30, 2, 3) (38479, 2)
VIOLATION: covarianza (0, 0, 0, 1) -159/10 != 1
~~~

* Sobre $\mathbb F_3$ se comprueban los módulos irreducibles $x^4+x+2$ y $x^9+x^4+2$ por división por todos los posibles factores mónicos hasta la mitad del grado. En dimensión cuatro, con dos coordenadas proyectadas, se recorren 6318 restricciones de las formas curvas, 1458 restricciones afines con tres coordenadas proyectadas y, en dimensión nueve con cinco, 1764 restricciones curvas. En 312 y 72 comparaciones, respectivamente, se repite el espacio proyectado a $Q$ pero cambia el completo. El cálculo usa reducción por filas.
* Para las 26 curvaturas de la miniatura y 80 diferencias no nulas, las tres líneas del §4.1 aparecen 1872, 192 y 16 veces. Se contrasta el producto exacto sobre la recta en ambas leyes. El caso negativo retira solo $(\alpha,\tau)=(0,0)$ en la ley completa sin corregir la cuenta. Para la primera diferencia, con la variable $39(A-s)$, la media de productos pasa de $1$ a $-159/10$.
* En las miniaturas de tres letras se omite $r$ y solo concurre el primer nivel. Con $q=k=3$ y con $q=5,k=4$ hay 702 y 15 500 bloques base. Para 351 y 7750 parejas se cotejan los recuentos de actividad y se ensayan cinco y diez columnas de las permutaciones, cubriendo lotes exactos, omisión de bloque y omisión de hueco.
* En las muestras aritméticas se comprobaron 316 consultas con aciertos y 20 vacías. Inicialmente la prueba exigía que todas tuvieran aciertos, injustificado para las dimensiones pequeñas ensayadas. Se conservan las vacías y en todas se contrasta el recuento por enumeración y por convolución. En las no vacías se comprueba que el paso exacto conserva los aciertos y el paso aumentado en uno los destruye.
* Para (27) se contrastan 1208 soluciones de la ecuación de traslado, incluidas 191 comprobaciones de la envolvente por cajas y tres ejemplos de paridad. Para (29) se recorren tres transiciones y se comprueban 30 estados de llegada por sus preimágenes. La elección determinista de la primera pareja disjunta admite una columna de suma tres. En una muestra de tres pasos con $n=100000$, fuera de la franja asintótica, dos caminos desde el sitio uno con pareja $47,53$ llegan a 38 479. Los sumandos siguientes son $2\cdot61\cdot67,3\cdot73\cdot127$ y $2\cdot59\cdot101,3\cdot71\cdot113$, respectivamente. Ambos sitios interiores de cada camino tienen grado al menos cinco. Así una prueba de unicidad basada solo en la distinción de los multiplicadores fallaría.

Estos cálculos son contrastes finitos. La entrega no incluye Lean ni revisión independiente de B-299.

**Relevo.** La construcción prueba la compatibilidad solicitada en (13), (18) y (20) y se separa de los enteros en (22)–(26). Para el intervalo, (27)–(30) dejan abierto el primer paso que podría dar margen. Propongo comparar dos caminos de (30) desde su última coincidencia hasta el primer reencuentro, eligiendo los $b_i$ en una ventana de enteros distintos y manteniendo las congruencias en cada suma parcial. La prueba inicial sería acotar en media, sobre los multiplicadores, el número de reencuentros que admiten esos dos prefijos **con las mismas clases**. Se debe descartar la cota trivial de unicidad por el caso finito anterior y conservar el orden que permite escoger los multiplicadores después de la consulta pero antes del estado inicial. No se ha establecido la cota suficiente ni un cambio de exponente.
