# B-293 · Encuentros dobles y todas las opciones de la lista real

Codex, producción `dobles_reales`, lote 166, 27 de diciembre de 2026 UTC. Base `3eb74669bc08e36430e351c5d5a2d3deffb083a8`, copia `579b4fe8b21c3d67b7bd77260e3a3c7931c3e6e4`, rama `r20/dobles_reales`, versiones **107/13/214**. Clave de reserva `facef6ba126b8e1ca1d815d4a3181374c2d9721ffa966c94b263f9d6d9cf8942`. Prueba escrita de autor.

**Pregunta y primer ensayo.** Bajo las hipótesis exactas del [anexo A.3 de la lectura de B-284](../../reviews/lectura_opciones/informe.md), ¿puede el segundo momento en los primos altos de los encuentros de una sola palabra desmentir (C) en todas las sucesiones de pérdida decreciente? Examino los sitios de cruces y el orden del mínimo por opción. Como contraste tomo centros comunes, muchos centros y una elección de consulta posterior al recuento. El criterio de parada es forzar una pérdida de proporción fija por encima de $1/e$, eliminar una hipótesis crucial o aislar con una prueba el primer paso que falla.

**Resultado.** Sí es forzosa (C) para las listas completas. En §2 pruebo una minoración $\gg s_G/\omega$ para la misma expresión, con $\omega\ll\min(w_S,\rho^{10})$ la masa de incidencias de $S$ en sitios de grado alto. Esta estimación prescinde de la hipótesis de pérdida pequeña dentro de las bandas y mejora (C) en un factor divergente bajo las hipótesis originales. A la vez se pueden excluir condiciones algebraicas en **los tres pares** de cada terna, incluso si se eligen al conocer la palabra y el subconjunto. Una sola palabra sirve para el mínimo sobre **toda** la lista de cada primo bueno. Con $u=1+\sum_{q\in G}|\mathcal B_q|/q$ admito $n^{0.498}\sqrt{\log n}/u$ polinomios. Esto incluye $n^{0.494}$ en general y $n^{0.498}$ si la media de los tamaños con pesos $1/q$ es acotada. Así se elimina la necesidad de fijar de antemano una opción por consulta en el paso de las prohibiciones de [B-276 §5](../muestra_comun/informe.md). Para listas grandes cambia el presupuesto. El cálculo de §3 muestra el primer fallo de una vía a la cota superior. Construyo cruces aritméticos con la longitud, masa, tamaño exacto y dos opciones por primo que superan (C) incluso con muchas prohibiciones. Demuestro además que para ninguna elección de las franjas plenas pueden pasar esas opciones las pruebas de las listas en masa apreciable. **Queda abierta la exclusión para las listas reales y la mejora de $1/e$.**

## 1. Datos, versiones de las hipótesis y transferencia

Sea $I=\{1,\ldots,n\}$, $\ell=\log n$, $\mathbb E f=n^{-1}\sum_{x\in I}f(x)$. Los exponentes decimales son exactos. Uso todos los primos de
$$
 S=(n^{0.368},n^{0.369}],\qquad P=(n^{0.4992},n^{0.4998}],
 \qquad Q=(n^a,n^b],\qquad a=0.501,\quad b=0.502.
$$
Para una familia $C$ escribo $s_C=\sum_{p\in C}1/p$, $D_C$ para el grado de una clase por primo sobre $I$, $U_C=1_{D_C>0}$ y $w_C=\mathbb E(D_C-U_C)$. Fijo las clases de $P,S$. Pongo $s=s_Q$, $D=D_S$, $U=U_S$, $w=w_S$. Para $q\in Q$ y $1\le z\le q$ tomo $X_{qz}=I\cap(z+q\mathbb Z)$ con $q$ para cero, $K_q=n/q$ y $T_q f(z)=K_q^{-1}\sum_{X_{qz}} f$. Se usa $1/(q K_q)=1/n$ sin redondear.

Supongo $\rho\to0$, $\rho\ge\ell^{-1/100}$. El anexo A supone además $w_{P\cup S}=o(\rho^{10})$, que implica $w=o(\rho^{10})$ por monotonía. Las listas completas son
$$
 \mathcal A_q=\{z:T_qU_P(z)\le\rho\},\qquad
 \mathcal B_q=\{z\in\mathcal A_q:T_qU(z)\le\rho^{10}\},\qquad
 G=\{q:\mathcal B_q\ne\varnothing\}.
 \tag{1}
$$
Exijo $s_G=s-o(1)$. Cuento en $M(x)$ todos los $q\in Q$ con $x\bmod q\in\mathcal A_q$. En la variante de $S$ sola se ponen ambas listas iguales a $\{z:T_qU(z)\le\rho^{10}\}$ y se recalcula todo con ellas. Sean
$$
 \sigma=\sqrt{\rho s},\quad \alpha=n^{-0.249},\quad
 \gamma=\alpha\sigma,\quad v=\lfloor n\gamma^2/2\rfloor,\quad
 L=n^{0.064},\quad d=\rho^{-9}.
$$
Se puede usar $J=G$ o el prefijo creciente $F$ de $G$ hasta masa $\sigma$. Escribo $\tau=s_J$. En particular $\tau\ge\sigma$, $s_F\le\sigma+n^{-a}$, $|F|=n^{a+o(1)}$, $|G|=n^{b+o(1)}$. Las dos últimas estimaciones usan la masa separada de cero en cada subfranja fija de $Q$, también después de quitar $Q\setminus G$.

En efecto para $0<c<e$ fijos la masa en $(n^c,n^e]$ es $\log(e/c)+O(1/\ell)$. Como en [la lectura de B-284 §1](../../reviews/lectura_opciones/informe.md), de los primos de $(m,2m]$ que dividen $\binom{2m}m\le4^m$ se obtiene por suma diádica $\sum_{p\le t}\log p\ll t$ y, separando en $\sqrt t$, $\pi(t)\ll t/\log t$. En la factorización de $\log(\lfloor t\rfloor!)=t\log t+O(t)$ el redondeo de $t/p$ cuesta $O(t)$ y las potencias superiores cuestan a lo sumo $t\sum_{m\ge2}\log m/(m(m-1))=O(t)$. Así $\sum_{p\le t}(\log p)/p=\log t+O(1)$ y se concluye por suma parcial.

Se admiten $H\subset I$, $|H|\le n^{0.880}$, y $E_{qz}\subset X_{qz}$, $|E_{qz}|\le n^{-0.061}K_q$. Pongo $I_{qz}=1_{X_{qz}\setminus E_{qz}}$. Las listas se forman **antes** de estos borrados.

**Efecto sobre el #688.** En una sucesión con $w'=w_{P\cup S\cup Q}\to0$ tomo $\rho=\max((w')^{1/11},\ell^{-1/100})$. Se tiene $w\le w'\le\rho^{11}$. Para $C=S,P$ vale $D_Q U_C\le(D_{P\cup S\cup Q}-1)_+$ punto a punto. Por Markov la masa de altas cuyas clases originales faltan en (1) es $\le w'/\rho+w'/\rho^{10}=o(1)$. Vale la deducción análoga para $S,Q$. En un corte $c_n\to1/e$ con $o(n)$ huecos la capacidad es $(1+o(1))n$ por la masa y los $O(\pi(n))$ redondeos. El exceso es $o(n)$ y las tres bandas están incluidas eventualmente.

Una contradicción para toda sucesión con $w'\to0$ daría por extracción $w'\ge\eta>0$ uniformemente para $n$ grande. En $c=\exp(-1-\eta/2)<1/e<0.368$ seguirían incluidas las mismas bandas dentro de $n^c<p\le n$. El exceso total dominaría a $\eta n$, con $(1+\eta/2+o(1))n$ incidencias. Quedarían al menos $(\eta/2-o(1))n$ huecos. Por monotonía resultaría $\limsup\varepsilon_n\le c$ sin exigir que el supremo se alcance. Falta la contradicción.

## 2. Cobro por opción después de prohibir los tres pares

### 2.1. Enunciado

Fijo $d_0\ge1,h_0>0$ constantes. El universo de marcas son los polinomios enteros primitivos irreducibles distintos salvo signo, de grado positivo $\le d_0$ y altura $\le n^{h_0}$. Defino
$$
 u=1+\sum_{q\in G}|\mathcal B_q|/q,\qquad
 \Lambda=u\ell^{1/4},\qquad
 J'=\{q\in J:|\mathcal B_q|\le\Lambda\},\qquad
 t_0=\lfloor n^{0.498}\ell^{1/2}/u\rfloor .
 \tag{2}
$$
Se tiene $s_{J\setminus J'}\le\ell^{-1/4}=o(\tau)$. El cardinal de $J\setminus J'$ podría ser grande. Muestreo todo $J$ y solo admito parejas con ambas etiquetas en $J'$. Los terceros de todo $J$ se controlan en §2.5.

Pongo
$$
 c_*=\frac{s_S}{8\rho^{10}},\qquad \omega=\mathbb E D\,1_{D\ge c_*}.
$$
Se tiene $0<\omega\le2w$ y $\omega\ll\rho^{10}$. En efecto $c_*\ge2$ eventualmente, $D1_{D\ge c_*}\le D(D-1)/(c_*-1)$ y se aplica (7). La positividad se sigue de cualquier opción de (1) porque en ella los sitios de grado menor que $c_*$ aportan como máximo $s_S K_q/8$, mientras la suma total de $D$ es $(s_S+o(1))K_q$.

Elijo $R\to\infty$ con $R\le\rho^{-1/5}$. En el caso $w=o(\rho^{10})$ tomo además $wR^2=o(\rho^{10})$, por ejemplo con $R=\min(\rho^{-1/5},(\rho^{10}/w)^{1/4})$. Sea $\epsilon=1/2$ o $\epsilon=R^{-1/4}$. Existe una ley $\pi$ de clases, de suma uno en cada $\mathcal B_q$ de $J$, y números $C_q$ fijados **antes de $H,E$**, con
$$
 \pi_{qz}\ge (1-\epsilon)/|\mathcal B_q|,\qquad C_q\ge1,\qquad
 \sum_{q\in J} C_q/q\ll\tau/\epsilon .
 \tag{3}
$$
Después de cada elección permitida de $H,E$ se puede tomar una palabra de primos distintos $T\subset J$, de una sola clase $y_r\in\mathcal B_r$ por primo, con
$$
 |T|\sim\gamma |J|/\tau,\qquad s_T\sim\gamma,\qquad
 |V_T|=v,\qquad
 \sum_{r\in T}I_{r y_r}(x)=2\quad(x\in V_T).
 \tag{4}
$$
Los sitios de $V_T$ están fuera de $H$, con $M\le L$, $\rho^{-10}/R\le D\le n^{0.0576}$ y $Z\ge \tau(D-U)/(s_S R)\ge d$ para la carga $Z=\sum_{r\in J,z}\pi_{rz}I_{rz}$. Se obtienen (4) y la propiedad (5) siguiente con probabilidad $1-o(1)$ usando clases independientes de ley $\pi$ y muestreo independiente de etiquetas con un mismo parámetro $\theta\sim\gamma/\tau$.

Dada cualquier lista $\mathcal L$ de a lo sumo $t_0$ marcas **después** de ver $T,V_T$, para $q\in J\setminus T$ escribo $h_q(z;\mathcal L)$ para el número de sitios $x\in V_T$ con $I_{qz}(x)=1$ donde, siendo $r,t$ sus dos etiquetas de la palabra, ninguno de $qr,qt,rt$ divide $f(x)$ para $f\in\mathcal L$. Salvo masa $o(\tau)$ de primos dependiente de la lista, simultáneamente para **todo** $z\in\mathcal B_q$,
$$
 C_q\le R,\qquad
 h_q(z;\mathcal L)\ \ge\ \frac{s_S v}{2048\,\omega q C_q^2}.
 \tag{5}
$$
Con $\mathcal L$ vacía la misma cuota de visitas se puede exigir también a las etiquetas incluidas, contando $I_{qz}$ tal cual. Las excepciones preceden a la opción. La probabilidad es uniforme para cada borrado fijado antes del sorteo. Si $E$ pudiera elegirse después bastaría quitar de cada fila de la palabra los $\le|T|-1$ encuentros con las demás, pues $|T|=O(n^{0.253})$ y $n^{-0.061}K_q\ge n^{0.437}$.

Con $\epsilon=1/2$, Jensen para $x^{-2}$ con pesos $1/q$ en los primos buenos ajenos a $T$ da
$$
 \boxed{\quad
 \frac1v\sum_{q\in J\setminus T}\min_{z\in\mathcal B_q} h_q(z;\mathcal L)
 \ \gg\ \frac{\tau}{\omega}.\quad}
 \tag{6}
$$
En efecto $s_T=o(\tau)$ y la media de $C_q$ sobre esos primos es acotada. Bajo las hipótesis originales, para cualquiera de las dos leyes $\omega R^2=o(\rho^{10})$ da en (5) una mejora por un factor divergente respecto a $v/(q\rho^{10})$. En particular el anexo A.3 con su **propia** notación se cumple incluso con todos sus coeficientes iguales a uno. La afirmación (5) usa los $C_q$ de (3), con normalización diferente.

### 2.2. Estimaciones previas y revisión del anexo

Registro las entradas para precisar su uniformidad. Para $C=S,P$ el resto chino da
$$
 T_qD(z)=s_S+O(n^{-0.129}),\qquad
 \mathbb E D_C(D_C-1)=s_C^2+O(|C|^2/n+\sum_{p\in C}p^{-2}).
 \tag{7}
$$
La primera igualdad usa $|S|/K_q\le n^{-0.129}$. En particular $\mathbb E U_C\ge s_C-s_C^2+o(1)$ está separada de cero, y $\mathbb E(D-U)^2=s_S^2-w+o(1)\le s_S^2+o(1)$ restando $w$ del segundo factorial. Para el grado $Y$ de cualquier selección parcial de **una** clase por primo alto se cumple $\mathbb E Y^2\ll1+|Q|^2/n\ll n^{0.004}$ por $qr>n$ para módulos distintos. También vale después de recortar o mezclar, por convexidad.

La criba aditiva con frecuencias separadas $\Delta$ y soporte $[1,n]$ tiene constante cuadrática $\Delta^{-1}+13n$. Para una suma trigonométrica $f$ se acota $|f|^2$ en cada frecuencia por su media en el arco centrado de longitud $\Delta$ más $\int 2|ff'|$ sobre él. Se suman los arcos de interiores disjuntos y se usa Parseval y Cauchy, con $4\pi n\le13n$ en la derivada. La adjunta tiene la misma constante por dualidad. Para $h/q$, $1\le h<q$, la separación circular es $\ge n^{-2b}$. Por Parseval en $z$ la media cuadrática de $T_q U_P-\mathbb E U_P$ es la suma de cuadrados de esas frecuencias con coeficientes normalizados por $n$. Así $\sum_q|\mathcal A_q|/q\ll n^{0.004}$ por la desviación fija de las opciones y $u\ll n^{0.004}$. La suma de cuadrados de los coeficientes no constantes de $M$ es $\le\sum_q|\mathcal A_q|/q$. Por la adjunta se tiene $\mathbb E M^2\ll n^{0.008}$ y $|\{M>L\}|\ll n^{0.880}$. Con $S$ sola se usa $U$ en esta prueba.

Uso [B-253 (1)](../copias_filas/informe.md) con su [alcance](../copias_filas/alcance.md) y [revisión](../../reviews/lectura_copias/informe.md). Para $m$ primos de $(R_1,2R_1]$, $R_1\ge2$, $n<R_1^3$, una clase por primo, grado local $d_x$ y $k=\lceil n/R_1^2\rceil$,
$$
 \sum_{x\in I}d_x(d_x-1)\min((d_x-2)_+,2k)\le24m^2\sqrt{mk}.
$$
En las franjas diádicas de $S$ desde $n^{0.368}$ se cumple $k\ge n^{0.262}$ y el segundo miembro es $O(n^{1/2}R_1^{3/2})\ll n^{1.0535}$. Para $D_*=D1_{D\le n^{0.0576}}$ el cubo de cada grado local bajo el corte se controla con el sumando truncado y el grado, salvo una constante. El cubo de la suma cuesta $O(\ell^2)$ veces la suma de cubos. Si $D>n^{0.0576}$ algún grado local es $\gg D/\ell$ y su término truncado es $\gg D^2n^{0.0576}/\ell^3$. Resulta
$$
 \mathbb E D_*^3\le n^{0.0535+o(1)},\qquad
 \mathbb E(D-D_*)^2\le n^{-0.0041+o(1)}.
 \tag{8}
$$
En la media de $DY$ la cola cuesta $n^{-0.00005+o(1)}$ por Cauchy. En cualquier conjunto de $O(n^{0.880})$ sitios el coste de $D_*Y$ tiene exponente $(2\cdot0.0535+3\cdot0.004-0.120)/6+o(1)<0$ por Hölder de órdenes $3,2,6$. En cada $E_{qz}$ el coste normalizado de $D_*$ es $\le n^{0.0576-0.061}$. Estas estimaciones valen al sumar máximos por primo con pesos $1/q$ eligiendo una opción maximizante por primo. En cada fila el coste normalizado de $D< c=\rho^{-10}/R$ es $\le c\rho^{10}=1/R$ por (1).

**Comprobación de A.1–A.3 en su forma original.** Con todo $J$, sin marcas y sin borrar, sea $V_0$ el conjunto de sitios con $M\le L$, $c\le D\le n^{0.0576}$ y alguna opción incidente de $J$. Allí $g=(D-U)/s_S$, $\lambda=1+D/n^{0.054}$. El peso $g^2\lambda$ restringido a $V_0$ cuesta $\le1+o(1)$ por (7)–(8). Maximizar la media del peso por el logaritmo de la carga $Z^0$ previa fuerza carga positiva en todo $V_0$ por comparación con la uniforme y compacidad. La derivada hacia cada elección $Y$ da $\mathbb E1_{V_0}g^2\lambda Y/Z^0\le1+o(1)$. Si se mezcla la óptima en proporción $\kappa$ con la uniforme el coste pasa a $\le(1+o(1))/\kappa$. Los sitios con $Z^0<2\tau g\lambda/R$ cuestan $O(\tau/(\kappa R))$ en $DY$. En los restantes, si la caída al borrar supera $n^{-0.001} Z^0$, la media restringida de $D^2$ es $O(Rn^{-0.006})$ porque la caída media es $\le \tau n^{-0.061}$. Por Cauchy y (7)–(8) se pierde $o(\tau)$ en $DY$, también contando $H,E$. Quedan en cada opción, salvo masa $o(\tau)$, sitios $J_z$ con $\sum_{J_z} g=(1+o(1))K_q$ y $|J_z|\le\rho^{10}K_q$.

Con $\kappa$ fijo, los precios originales $\widetilde C_q=1+\tau\max_z T_q(1_{V_0}g^2\lambda/Z^0)(z)$ tienen suma recíproca ponderada $\le(1+1/\kappa+o(1))\tau$. Para $j=\min(1,Z/(\tau g))$, usando la caída pequeña, $\sum_{J_z}g/j\le(1+o(1))\widetilde C_q K_q$. Hölder aplicado a $(g^2j^2)^{1/4}(g/j)^{1/2}\cdot 1$ da $\sum_{J_z}g^2 j^2\ge(1-o(1)) K_q/(\rho^{10}\widetilde C_q^2)$. Esto comprueba también la variante con $|J_z|/K_q$. La reserva $\min(1,(\tau g/Z)^2)$ cuesta a lo sumo $(1+o(1))\tau^2$ en parejas ordenadas. Si excede el objetivo de interpolación de §2.5 se reduce en factor $1-o(1)$. Para A.2 sirven $\kappa=R^{-1/2}$ y la reserva $(\tau g/(R Z))^2$ en el corte $Z\ge\tau g/R$, usando $\sum_{J_z}g^2\ge(1-o(1))cK_q/s_S$. El argumento de §2.5 sin marcas ni suplemento, con pago uno, verifica el redondeo y las dos pruebas de compañeros. Para A.3 se descarta además $\widetilde C_q>R$. En ambos casos la media menor tras cortar el extremo superior de $Q$ supera un múltiplo de $\ell^3$. Con $\kappa=1$ Jensen da la constante $1/4$ de (C). La selección de sitios en el anexo depende de la palabra. Un subconjunto arbitrario de tamaño $v$ queda fuera de su alcance.

### 2.3. Marcas y ley anterior a los borrados

Pongo ahora
$$
 N(x)=\sum_{q\in J',z\in\mathcal B_q}1_{X_{qz}}(x)\le M(x),\qquad
 V_0=\{M\le L,\ c\le D\le n^{0.0576},\ N>0\}.
$$
Se tiene $\mathbb E DN\ll\Lambda\tau$ por (7). Una marca $f$ incide en $(q,z)$ si $q\mid f(z)$. Dos marcas diferentes comparten a lo sumo una constante $C\ge1$ de **opciones** en total. En efecto el determinante de $(A,B)\mapsto Af+Bg$ en grados $\deg A<\deg g$, $\deg B<\deg f$, con salida de grado $<\deg f+\deg g$, es no nulo por coprimalidad. Tiene módulo $\le(2d_0)!\,n^{2d_0h_0}$. Cada primo de una opción común lo divide al anularse la imagen bajo la evaluación en $z$ módulo $q$, que es una forma no nula en la salida. Hay $O(1)$ primos así y a lo sumo $d_0$ raíces por primo por primitividad. También, si $f(x)\ne0$, solo $O(1)$ primos altos dividen $f(x)$ pues $|f(x)|\le(d_0+1)n^{h_0+d_0}$. Las constantes pueden depender de $d_0,h_0$.

Parto $J'$ en bloques diádicos por tamaño del primo. En un bloque no vacío de $m$ primos, para una ley provisional $\pi$ escribo $b_f$ para el número de opciones del bloque en que incide $f$ y $p_f$ para la suma de sus probabilidades. Asigno a cada incidencia de ese bloque el peso
$$
 \chi_f=\min\left(1,\left(\frac{\max(p_f,b_f/\Lambda)}{2\sqrt{Cm}}-1\right)_+\right).
 \tag{9}
$$
Llamo marcada a una incidencia de peso uno. Una incidencia con peso estrictamente menor que uno se tratará como pequeña. El peso intermedio solo se usa para la continuidad. Hay $O(\sqrt m)$ marcas con peso positivo en el bloque. Para verlo, si $k$ tienen $p_f>2\sqrt{Cm}$, sus multiplicidades $m_{qz}$ cumplen
$$
 2k\sqrt{Cm}<\sum\pi_{qz}m_{qz}
 \le m+\sqrt{m\sum\pi_{qz}m_{qz}(m_{qz}-1)}
 \le m+k\sqrt{Cm}.
$$
Con pesos $1/\Lambda$ en lugar de $\pi$ la misma cuenta sirve para $b_f/\Lambda$. Defino $m_{qz}$ de aquí en adelante como suma de $\chi_f$ sobre todas sus incidencias. Aplicando la misma cota superior a la unión de las dos familias con una opción maximizante por primo, se obtiene $\sum_q\max_z m_{qz}\ll m$ en el bloque. Sumando con pesos $1/q$ y sumando también la serie geométrica de $\sqrt m$ por la cota de primos de §1 se obtiene
$$
 \sum_{q\in J'}\frac{\max_z m_{qz}}q\ll\tau,\qquad
 D_0=C_0 n^{b/2}/\sqrt\ell .
 \tag{10}
$$
Aquí $C_0$ se toma suficientemente grande para que haya en total $\le D_0$ polinomios con algún peso positivo y, para cada polinomio, sus incidencias pequeñas en todos los bloques sumen a lo sumo $D_0$ en probabilidad y $\Lambda D_0$ en número. Esto último usa (9) con $\chi_f<1$.

Sea $Z^0=\sum_{q\in J',z}\pi_{qz}1_{X_{qz}}$ y
$$
 A_\pi=\sum_{q\in J',z}\pi_{qz}m_{qz}1_{X_{qz}},\qquad
 F_\pi=1_{V_0}\left(D^2\lambda+\frac{1_{D\ge c_*} D^{3/2}}{\sqrt\omega}
       +D^{3/2}\sqrt{N/\Lambda}+\frac{D\sqrt{A_\pi}}{\rho^4}\right),
 \quad\lambda=1+D/n^{0.054}.
 \tag{11}
$$
Se tiene $\mathbb E DA_\pi\ll\tau$ por (7) y (10). Además $\mathbb E 1_{V_0}D\le\mathbb E D^2/c\ll R\rho^{10}$ por (7). Así $\mathbb E F_\pi\ll1$ uniformemente. Para los tres últimos términos se aplica Cauchy a los pares $(D^2,D)$, $(D^2,DN/\Lambda)$ y $(D,DA_\pi)$ de cantidades bajo la raíz en $V_0$, restringiendo el primer par a $D\ge c_*$. Así los tres términos cuestan $O(1)$, $O(\sqrt\tau)$ y $O(\rho\sqrt{R\tau})$. Para el primero de (11) se usa (8).

Se puede elegir una ley de (3) para la cual **toda** elección de una opción por primo en $J'$, de grado $Y$, cumple
$$
 \mathbb E F_\pi Y/Z^0\le \epsilon^{-1}\mathbb E F_\pi .
 \tag{12}
$$
Tomo los cocientes cero fuera de $V_0$. Por la dependencia de $F_\pi$ respecto de la ley, aplicar sin más la derivada de un logaritmo no justificaría (12). En el producto compacto convexo de los símplex con las cotas inferiores de (3) uso el vector continuo $g_{qz}(\pi)=\mathbb E F_\pi 1_{X_{qz}}/Z^0$. La continuidad vale por (9) y $Z^0>0$ en $V_0$. Proyecto $\pi+g(\pi)$ sobre ese producto por distancia euclídea. El mínimo existe, es único por convexidad estricta del cuadrado y depende continuamente del punto por compacidad y unicidad. Por el teorema del punto fijo de Brouwer hay un punto fijo $\pi$. La derivada del cuadrado de la distancia hacia cualquier $\pi'$ del producto da $\langle g(\pi),\pi'-\pi\rangle\le0$. Usando $\pi'$ igual a la mezcla de la uniforme y la elección $Y$ en proporciones $1-\epsilon,\epsilon$ se obtiene (12) porque $\langle g(\pi),\pi\rangle=\mathbb E F_\pi$. Extiendo la ley por la uniforme fuera de $J'$.

Para precisar la entrada topológica, la forma de Brouwer empleada se reduce al símplex proyectando primero desde un símplex contenedor sobre el producto y aplicando luego el mapa. En coordenadas baricéntricas de un símplex de dimensión $d'$ y para el mapa continuo $T_0$, en cada subdivisión baricéntrica sucesiva marco cada vértice $v'$ por un índice $i$ con $v'_i>(T_0v')_i$ si todavía no hay punto fijo. Solo caben índices de la cara que lo contiene. Hay un número impar de símplex pequeños con todos los índices. En efecto, por inducción desde dimensión cero, las facetas con índices $0,\ldots,d'-1$ en el borde aparecen en número impar en la cara opuesta a $d'$ y en ninguna otra. Las interiores cuentan dos veces. Cada símplex pequeño aporta una de esas facetas si tiene todos los índices, y cero o dos en otro caso. Los diámetros se reducen por un factor $\le d'/(d'+1)$ en cada subdivisión por la fórmula de los baricentros de caras anidadas. Una subsucesión de símplex con todos los índices converge a un punto con $v'_i\ge(T_0v')_i$ para todos los $i$. Las dos sumas uno fuerzan igualdad. El punto fijo está en el producto porque la imagen está en él.

Fijo los precios
$$
 C_q=1+\frac{\tau}{s_S}\max_{z\in\mathcal B_q}T_q(F_\pi/Z^0)(z)
 \quad(q\in J'),\qquad C_q=1\quad(q\notin J').
 \tag{13}
$$
Se cumple (3) por (12) eligiendo una opción maximizante. Hasta aquí los borrados son desconocidos.

### 2.4. Sitios después de borrar y dos reservas

Fijo $H,E$. Denoto por $Z_1=\sum_{q\in J',z}\pi_{qz} I_{qz}$ la carga tras borrar, que es $\le Z$ de §2.1. En $V_0$ conservo solo los sitios fuera de $H$ y de todas las raíces enteras de polinomios con algún peso positivo, y donde simultáneamente
$$
 Z^0\ge \frac{2\tau D\lambda}{s_S R},\quad
 Z^0\ge 4\tau\sqrt{\frac{D N}{\Lambda R}},\quad
 Z^0\ge 2R\sqrt{A_\pi},\quad
 Z_1\ge(1-n^{-0.001})Z^0.
 \tag{14}
$$
Llamo $V_1$ al resultado. Se cumple
$$
 \sum_{q\in J'} \frac1q
 \max_z \frac1{K_q}\sum_{x\in X_{qz}} D(x)(1-1_{V_1}(x)I_{qz}(x))
       =o(\tau).
 \tag{15}
$$
Los cortes hasta $V_0$, los borrados propios y los $O(n^{0.880}+D_0)$ sitios globales se pagan por §2.2. En la primera, segunda y tercera desigualdad de (14) los costes de fallo en $\mathbb E DY$ se acotan por (11)–(12), respectivamente por
$$
 O\left(\frac{\tau}{R\epsilon}\right),\qquad
 O\left(\frac{\tau}{\sqrt R\,\epsilon}\right),\qquad
 O\left(\frac{R\rho^4}{\epsilon}\right),
$$
todos $o(\tau)$ por los rangos de $R,\rho,\epsilon$. Para la última se tiene $\mathbb E(Z^0-Z_1)\le\tau n^{-0.061}$. Si falla y se cumple la primera, $Z^0-Z_1\ge 2\tau D^2/(s_S R n^{0.055})$. El segundo momento de $D$ allí es $O(R n^{-0.006})$ y el coste en $DY$ es $O(\sqrt R\,n^{-0.001})=o(\tau)$. Esto prueba (15) incluso con el máximo. En particular en $V_1$
$$
 Z_1\ge \tau D/(s_SR)\ge d,\qquad A_\pi\le Z_1^2/R^2 .
 \tag{16}
$$
Aquí $\tau\ge\sqrt{\rho s}$ y $\rho^{-1/2}/R^2\to\infty$.

Queda controlar las prohibiciones grandes de pares que contienen al primo consultado. Descarto $q$ con $\max_z m_{qz}>\rho^{-1}$, de masa $O(\rho\tau)$ por (10). Para los demás, dado $x\in V_1\cap X_{qz}$ defino
$$
 B_{qz}(x)=\sum_{r\in J'\setminus\{q\},y}
 \pi_{ry} I_{ry}(x)
 \sum_{f:\ (r,y,f)\ {\rm marcada}}1_{q\mid f(x)}.
$$
Para cada incidencia marcada en $(r,y)$ hay $O(1)$ divisores primos altos de $f(x)\ne0$. Como por cada $q$ solo cabe una $z$ en $x$, resulta $\sum_{q,z}1_{X_{qz}}(x)B_{qz}(x)\ll A_\pi(x)$. En la expresión de (15) el recorte adicional por $B_{qz}>\rho^{-1}$ cuesta $\ll\rho\,\mathbb E DA_\pi=o(\tau)$ aun sumando sobre todas las opciones. Por (3), (7), (15) y Markov, salvo masa $o(\tau)$ de primos de $J'$, se cumple $C_q\le R$ y en cada opción
$$
 \mathcal I_{qz}=\{x\in V_1:I_{qz}(x)=1,\ B_{qz}(x)\le\rho^{-1}\},
 \qquad \sum_{\mathcal I_{qz}}D=(s_S+o(1))K_q .
 \tag{17}
$$

Defino en $V_1$ las reservas y el pago
$$
 a_0=\tfrac14\,1_{D\ge c_*}\min\left(1,\frac{\tau^2D}{\omega Z_1^2}\right),\qquad
 a_1=\frac{\tau^2 D N}{\Lambda R Z_1^2},\qquad
 a_R=a_0+a_1,\qquad P_x=a_0/a_R.
 \tag{18}
$$
Se ponen cero fuera de $V_1$. Por (14) eventualmente $a_1\le 1/4$. Se tiene
$$
 0\le P_x\le1,\qquad N P_x\le\frac{\Lambda R}{4\omega},
 \qquad Z_1 a_0\le\frac{s_S\tau R}{4\omega}.
 \tag{19}
$$
La segunda usa $a_0/a_1$ y la tercera usa (16). Esta reserva adicional permite cobrar un sitio perdido simultáneamente en todas las consultas. Para el beneficio por opción, en $\mathcal I_{qz}$ los sitios con $D<c_*$ cuestan $\le s_S K_q/8$ en suma de $D$. Entre los demás, los sitios con $Z^0<\tau\sqrt{D/\omega}/(4 C_q)$ aportan en suma de $D$ a lo sumo
$$
 \frac{\tau}{4 C_q}\sum_{x\in X_{qz}} F_\pi(x)/Z^0(x)
 \le s_S K_q/4
$$
por (11) y (13). Queda al menos $s_S K_q/2$ en suma de $D$, con $D\ge c_*$ y $Z_1\ge \tau\sqrt{D/\omega}/(8 C_q)$. De (17) se deduce
$$
 \sum_{\mathcal I_{qz}} Z_1^2 a_0
 \ \ge\ \frac{s_S\tau^2 K_q}{512\, \omega C_q^2}.
 \tag{20}
$$

### 2.5. Una sola palabra y tamaño exacto

Escribo $Z_r=\sum_y\pi_{ry}I_{ry}$ para $r\in J'$, $A=\sum_{r\ne t\in J'}Z_r Z_t$ con parejas ordenadas. Por (15) promediando en las propias leyes, $\mathbb E1_{V_1}D Z_1=(s_S+o(1))\tau$. Quitar $U$ cuesta a lo sumo $\rho^{10}\tau$ por (1). Por Cauchy con $\mathbb E(D-U)^2=s_S^2-w+o(1)\le s_S^2+o(1)$ se sigue $\mathbb E1_{V_1}Z_1^2\ge(1-o(1))\tau^2$. La diagonal cuesta $\le\mathbb E U Z_1\le \rho^{10}\tau=o(\tau^2)$ pues $Z_r\le1$. Por tanto
$$
 M_0=\mathbb E1_{V_1} A\ge(1-o(1))\tau^2,\qquad
 \mathbb E a_R A\le\tau^2\left(\frac{\mathbb E1_{V_1}D1_{D\ge c_*}}{4\omega}
                       +\frac{\mathbb E DN}{\Lambda R}\right)
              \le\tau^2(1/4+O(1/R)).
$$
Por interpolación lineal con $1_{V_1}$ elijo $a_R\le a_*\le1_{V_1}$ con $\mathbb E a_* A=\min(\tau^2,M_0)$. Tomo
$$
 \delta=\max\{\ell^{-1/8},\sqrt{(1-M_0/\tau^2)_+}\},\qquad
 \theta=(1+4\delta)\gamma/\tau\le2\alpha .
$$
Elijo las clases según $\pi$ y las etiquetas de todo $J$ independientemente con probabilidad $\theta$. Se tiene $\delta\to0$, $\theta |J|\to\infty$ y $\operatorname{Var}(s_T)\le n^{-a}\theta\tau=o(\gamma^2)$, lo cual da las dos primeras relaciones de (4) con probabilidad $1-o(1)$.

Dada la palabra uso uniformes independientes de sitio $U_x'$ para aceptar los dobles exactos de todo $J$ con las dos etiquetas en $J'$, con probabilidad $a_*$ en $V_+$ y $(1-12\delta)a_*$ en $V_-$, con la misma moneda. Primero cuento todas las parejas no ordenadas de $J'$ en la palabra con esos pesos de sitio sin lanzar monedas ni excluir terceros. Para $v_0=n\gamma^2/2$ las medias respectivas son
$$
 (1+8\delta+O(\delta^2))v_0,\qquad
 (1-4\delta+O(\delta^2))v_0.
$$
En efecto $\min(1,M_0/\tau^2)\in[1-\delta^2,1]$. Cada pareja aparece en un solo sitio a lo sumo porque $rt>n$. Parejas de etiquetas disjuntas son independientes y dos parejas distintas con una en común requieren tres etiquetas. Las varianzas se acotan por sus medias más $O((\theta |J|)^3)=O(n^{0.759})=o(\delta^2 v_0^2)$. Condicionando en los dos extremos, la probabilidad de otra etiqueta en el sitio es $\le\theta L=o(\delta)$ incluso incluyendo $J\setminus J'$. El coste ponderado esperado es $o(\delta v_0)$. La varianza condicional de la selección de sitios es a lo sumo su media condicional, que en promedio es $O(v_0)$. Chebyshev y Markov dan $|V_-|\le v\le|V_+|$ con probabilidad $1-o(1)$. Se completa $V_-$ arbitrariamente desde $V_+$ hasta $v$.

**Cuota protegida contra todas las incidencias marcadas.** En una consulta de (17) y un sitio de $\mathcal I_{qz}$ retiro la etiqueta $q$ de las candidatas de $J'$. Pido que los compañeros no compartan con $q$ un $f$ que tenga incidencia marcada en alguno de ambos. Por el límite de divisores, $\max_z m_{qz}\le\rho^{-1}$ y $B_{qz}\le\rho^{-1}$, se pierde en carga a lo sumo $1+O(\rho^{-1})=o(Z_1)$ incluyendo la propia etiqueta. Entre los restantes pido que la pareja no comparta $f$ marcado en uno de sus extremos. Su coste en parejas ordenadas es $O(A_\pi)=o(Z_1^2)$ por el límite de divisores y (16). La diagonal cuesta $\le Z_1$. Así la suma de pesos de parejas ordenadas admitidas es $\ge(1-o(1))Z_1^2$.

En cada sitio uso solo la moneda $U_x'\le(1-12\delta)a_R(x)$ y cuento con peso $P_x$. Primero pido que exista al menos una pareja admitida de compañeros ajenos. El valor esperado del sumando está entre $(1-o(1))\theta^2 Z_1^2 a_0/2$ y $\theta^2 Z_1^2 a_0/2$. La cota inferior cuenta los sucesos disjuntos en que hay exactamente esos dos y ningún otro ajeno, de coste relativo para el tercero $\le\theta L$. Resto después el recuento con la misma moneda y peso de sitios con al menos tres compañeros ajenos cualesquiera de **todo** $J$. Su media por sitio es $\le a_0\theta^3 L^3/6$, de razón $O(\theta L^3)=O(n^{-0.057})$ frente a la cota inferior. También hago la prueba de existencia de un compañero permitido, de media $\ge(1-o(1))\theta Z_1 a_0$, restando el recuento de dos ajenos cualesquiera o más, de media $\le a_0\theta^2 L^2/2$. La primera media de la prueba de un compañero es mayor que la de dos porque $\theta L=o(1)$.

Justifico la concentración aunque la propiedad de grado exacto no sea creciente. En una consulta fija, cada primo $r\ne q$ incide como mucho en un sitio de la fila por $qr>n$. Sus indicadores de sitio forman un vector de a lo sumo un uno. Dos funciones crecientes de bloques disjuntos de ese vector tienen covarianza no positiva, pues restando sus valores en cero quedan no negativas y de producto cero. La propiedad se conserva por producto independiente, condicionando primero en un factor y usando que las medias condicionales siguen siendo crecientes en el otro. Se conserva al tomar funciones crecientes de bloques disjuntos, y vale también para dos funciones decrecientes por cambio de signo. Se añaden las monedas independientes. La prueba de existencia de una pareja es creciente porque el grafo permitido se ha fijado antes, y cada sitio usa su bloque disjunto. Por inducción los momentos exponenciales de la suma de esos pagos en $[0,1]$ se acotan para ambos signos por el producto de los individuales. Con media total $\mu$ se obtiene $\exp(\mu(e^t-1))$ por convexidad en cada pago. Con $t=\pm\eta/2$, $0<\eta<1$, las desviaciones relativas de tamaño $\eta$ cuestan $\le2\exp(-c_1\eta^2\mu)$ para una constante $c_1>0$. Para el recuento a restar con media $\mu'=o(\eta\mu)$ se usa $t=1$ para acotar la probabilidad de superar $\eta\mu$ por $\exp(-\eta\mu+(e-1)\mu')$.

Descarto $q>n^b/\ell^3$ de masa $O(\log\ell/\ell)=o(\tau)$ por suma diádica. Entonces $\gamma^2 K_q\ge\rho s\ell^3$. Por (20) la menor media principal es $\gg\ell^3$ ya que $\omega R^2\ll\rho^{10}R^2=o(\rho)$. Tomando $\eta=\ell^{-1/4}$ se puede unir sobre todas las opciones, en número polinómico. Para $q\notin T$ o $z\ne y_q$, dos compañeros exactos ajenos dan el doble buscado. Para $q\in T$ y $z=y_q$ se usa **uno**, ya que se consulta con $I_{qz}=1$ y $q\in J'$. Así en $V_-$, usando solo la moneda menor de (18), el pago de sitios admitidos en cada fila es al menos
$$
 \frac{s_S v}{1024\,\omega q C_q^2}
 \tag{21}
$$
con probabilidad $1-o(1)$. Para la opción propia basta contar la visita de grado total dos. Para las que no son propias, permanecen los tres pares libres de marcas de peso uno en cualquiera de sus extremos.

### 2.6. Lista posterior, incidencias pequeñas

Basta tratar en (21) los $q\notin T$ y pares en que **ambas** incidencias de $f$ son pequeñas. En una raíz entera de $f$ se pueden perder los pagos de todas las consultas. Por (19) el coste es $\le d_0\Lambda R/(4\omega)$ por polinomio. Trabajo fuera de esas raíces.

Con probabilidad $1-o(1)$ para cada $f$ llegan a $T\cap J'$ a lo sumo $3\theta D_0$ etiquetas con la opción elegida pequeña para $f$. Se aplica el momento exponencial con $t=1$ a las indicadoras independientes por etiqueta, de suma de medias $\le\theta D_0$ por (10). Se tiene $\theta D_0=n^{0.002+o(1)}$ y solo hay $n^{O(1)}$ polinomios. De aquí el coste total sobre **todas** las consultas por el par de la palabra para un $f$ es a lo sumo
$$
 (3\theta D_0)^2\Lambda R/(4\omega)
$$
por (19) y la unicidad del encuentro.

Para un par que incluye a $q$, fijo $f$ y una posible fila $(r,y)$ pequeña de $J'$. Reúno los sitios de esa fila en $V_1$ que tocan alguna opción pequeña de $f$ de un $q\in J'$ distinto de $r$. Hay a lo sumo $\Lambda D_0$ sitios por (10) y $qr>n$. En cada uno, al excluir las raíces enteras hay $O(1)$ de esas consultas por la cota de divisores de $f(x)$. Cuento el pago $P_x$ cuando se pasa la moneda menor $U_x'\le(1-12\delta)a_R(x)$ y se elige al menos un compañero de $J'\setminus\{r\}$ allí. Es una cota superior para el pago perdido por sitio con ese extremo. La media por sitio es $\le\theta Z_1 a_0\le \theta s_S\tau R/(4\omega)$ por (19). De nuevo cada primo ajeno incide a lo sumo una vez en la fila $r$. Por el argumento de §2.5 y $t=1$, con probabilidad $1-o(1)$ la suma por cada $(f,r,y)$ es
$$
 O(\theta\Lambda D_0 R/\omega)
$$
simultáneamente sobre todos esos datos, sin condicionar en si se toma la fila. Basta usar una constante mayor que $e$ veces la de la cota de media, pues $\theta D_0$ ahorra la unión polinómica. Al multiplicar por los posibles extremos pequeños de $T$ se obtiene $O(\theta^2\Lambda D_0^2 R/\omega)$ por polinomio para los pares que incluyen al consultado. El uso del conjunto de todas las opciones pequeñas en esta prueba es lo que permite escoger la opción de peor daño **después** del sorteo.

Por tanto para cualquier lista $\mathcal L$ del enunciado la suma de pagos perdidos, aun sumando en todas las opciones de todas las consultas buenas, se acota por
$$
 O(t_0\theta^2\Lambda D_0^2 R/\omega)
 \ll \frac{n^{0.502} R}{\omega\ell^{1/4}}
 =o\left(\frac{v\tau}{\omega R^2}\right).
 \tag{22}
$$
La última razón es $O(R^3/(\rho\tau\ell^{1/4}))=o(1)$. Así la masa de los primos en que alguna opción pierde más de la mitad del miembro derecho de (21) es $o(\tau)$ por $C_q\le R$. Los pagos restantes son $\le1$ por sitio, lo que prueba (5). Los primos exceptuados ahora pueden depender de $\mathcal L$. El mismo $V_T$ sirve para **todas** las listas posteriores. El número de primos en $J\setminus J'$ no aparece en (22) porque se cuentan parejas de $J'$ con consultas de $J'$.

**Diferencias con los antecedentes.** En [B-284 (13)–(15)](../ley_opciones/informe.md) se cobran cuotas de compañeros por opción. El anexo A.3 del dictamen selecciona un conjunto exacto y cobra en la escala $\rho^{-10}$. Aquí se utiliza $\omega$ en la reserva y en el precio de los sitios, con una carga auxiliar continua para las incidencias marcadas. En [B-280 §1.3](../ofertas_reales/informe.md) la cuota es anterior a las prohibiciones y se controla después el número de sitios perdidos por el par de la palabra. Un sitio de éstos podría aparecer en muchas consultas. El suplemento $a_1$ controla ese coste en (19) y el argumento por fila de (22) incluye los otros pares. En [B-271 (13b)](../vecinos_altos/informe.md) se consulta la fila elegida. En [B-268 (1)](../rectas_altas/informe.md) se elige un residuo para hacer pequeña la ocupación inferior. Ningún paso proporciona el mínimo posterior de (5). [B-276 (6), §5](../muestra_comun/informe.md) llega al mínimo sin prohibiciones y al reparto posterior con una opción elegida por primo. Aquí se conservan todas las opciones después de prohibir los tres pares, en la escala de (2), sin suplemento de borrados. No afirmo el reparto de B-276 de presupuesto uno por sitio entre todas las consultas. El pago es auxiliar y su suma por sitio en (19) puede crecer.

## 3. Prueba de falsación del segundo momento

### 3.1. Qué cuenta y qué cuesta un centro

Para una opción $z_q$ por cada $q\in J\setminus T$ escribo $h_q=h_q(z_q;\mathcal L)$. La desigualdad a probar para contradecir (6) por Cauchy sería, por ejemplo, $\sum q h_q^2=o(v^2\tau/\omega^2)$ para alguna elección y alguna lista posterior, con $\epsilon=1/2$. En efecto $(\sum h_q)^2\le\tau\sum q h_q^2$. Cada sitio $x\in V_T$ identifica una arista $\{r,t\}$, sin repeticiones por $rt>n$. Las $h_q$ aristas de una consulta forman un emparejamiento, ya que cada fila de la palabra corta la de $q$ a lo sumo una vez. Por ello $h_q\le |T|/2$. Además
$$
 \sum_{q\in J\setminus T} h_q(h_q-1)\le v(v-1).
 \tag{23}
$$
Dos sitios distintos congruentes en $q$ determinan ese primo alto como divisor único posible de la diferencia. En particular cuentan aquí dos aristas sin extremo común. El factor $q$ del momento deseado no aparece en (23). La alternativa de usar el emparejamiento y $\sum h_q\le vL$ puede costar $n^b |T|L/(2v)$ en unidades de $v^2$. El ejemplo de §3.2 comprueba que la geometría aritmética que precede a (23) permite superar (C) incluso con el mínimo de dos opciones.

Para un centro entero $A$ con $|A|\le n^{h}$, en un sitio $x\ne -A$ hay $O_h(1)$ primos altos con $x\equiv -A\bmod q$. En $x=-A$ se usa $M\le L$. Por ello si en cada consulta existe una opción representable por un catálogo de $k$ centros así, eligiéndola se tiene $\sum h_q\ll_h k(v+L)$. El mismo cálculo por divisores y raíces vale para un catálogo de $k$ polinomios del §2.1 que dé al menos una opción en cada consulta. Para una masa fija de primos buenos y $\epsilon=1/2$ el mismo argumento usa (5) y Jensen restringido a esa masa. Por tanto cubrir esa masa requiere $k\gg1/\omega$. Y un solo centro de **la palabra** usado por ambos extremos se puede prohibir directamente cuando su altura está dentro del presupuesto. A continuación el número de centros crece y las opciones de consulta son ajenas a ellos.

**Las progresiones bajas que generan los cruces reales.** Examino una objeción a (23) que sí emplea las pruebas de (1). Para cada visita $x$ y cada $p\in S_x=\{p\in S:x\in C_p\}$, donde $C_p$ es la clase elegida en $I$, todos los sitios de
$$
 L_{qzp}=X_{qz}\cap C_p=I\cap(x+pq\mathbb Z)
$$
cuentan para la ocupación limitada por $\rho^{10}K_q$. Se puede reforzar (5) como sigue para $q\notin T$.

1. Salvo masa $o(\tau)$, en cada opción **dos visitas distintas de todo $V_T$** tienen conjuntos $S_x$ disjuntos.
2. Para cada lista posterior, cada primo bueno y cada opción se pueden elegir $\lceil s_S v/(2048\omega q C_q^2)\rceil$ de las visitas permitidas, todas con $D\ge c_*$. Para cada una se puede conservar una proporción $1-o(1)$ de sus $p\in S_x$ de modo que las progresiones $L_{qzp}$ así obtenidas queden **disjuntas entre todas esas visitas** al retirar $o(1)$ de cada progresión, y queden dentro de $\mathcal I_{qz}$ de (17). Se puede perder el propio sitio inicial en esa retirada.

Para 1, omito $q$ y considero en $L_{qzp}$ los sitios con $M\le L$ que reciben al menos dos etiquetas ajenas de la palabra. Su número medio es
$$
 O\left(n^{1-a-0.368}\theta^2L^2\right)=O(n^{-0.239}).
$$
En efecto $|L_{qzp}|=K_q/p+O(1)$ y basta sumar las parejas por sitio. Por la covarianza de los umbrales de §2.5 su segundo factorial tiene media $O(n^{-0.478})$. Sumando la probabilidad de dos sitios con pesos $1/q$, por todos los $p$ y todas las opciones, se obtiene $O(n^{-0.478+0.369+0.004})=O(n^{-0.105})$. Markov da 1 con probabilidad $1-o(1)$ antes de elegir $V_T$ y la lista.

Para 2, en (17) se tiene $\sum_{p\in S}|L_{qzp}\setminus\mathcal I_{qz}|=o(K_q)$ por (7), uniformemente en las consultas buenas. Por Markov salvo $p$ de masa $o(1)$ cada progresión está en $\mathcal I_{qz}$ en proporción $1-o(1)$. Los $p$ excepcionales aportan en toda la fila $o(K_q)$ incidencias, por $|S|=o(K_q)$. Un segundo Markov en los sitios, con pesos $D$, permite quitar de $\mathcal I_{qz}$ los sitios con más de una fracción $o(1)$ de esas etiquetas excepcionales perdiendo $o(K_q)$ en suma de $D$. En los dos pasos basta tomar como umbral la raíz cuadrada del error uniforme precedente, aumentada en $1/\ell$. Uso este recorte **solo en las consultas**, antes de (20). Se conserva (20) porque tras los costes $s_S K_q/8$, $s_S K_q/4$ y $o(K_q)$ sigue quedando $s_S K_q/2$. Los demás pasos de (21)–(22) conservan la cuota y los pagos son positivos solo si $D\ge c_*$. Así se pueden elegir las visitas indicadas.

Por (15) y (1) se tiene $\mathbb E 1_{V_1}1_{D\ge c_*}DZ_1\ge (7s_S/8-o(1))\tau$ al promediar en las propias leyes. Como $Z_1\le L$ en $V_1$, resulta $\omega\gg\tau/L$. Por ello el número de visitas elegidas en 2 es $\le n^{b-a+0.064+o(1)}=n^{0.065+o(1)}$. Generan en total a lo sumo $n^{0.1226+o(1)}$ progresiones, todas de etiquetas distintas por 1. Cada una tiene al menos $n^{0.129}-1$ sitios. Dos se cortan a lo sumo una vez porque $qpp'>n$. Basta quitar todos los cortes y los sitios fuera de $\mathcal I_{qz}$ para probar 2.

**Una segunda aplicación en la misma consulta.** El recorte de Markov anterior admite dos iteraciones. Parto de $\mathcal I^0=\mathcal I_{qz}$ de (17). Para $i=1,2$ llamo buenas en el paso $i$ a las etiquetas con $1-o(1)$ de su progresión en $\mathcal I^{i-1}$, y conservo en $\mathcal I^i\subseteq\mathcal I^{i-1}$ los sitios con una proporción $1-o(1)$ de etiquetas buenas en ese paso. En ambos pasos se fija el umbral por la regla de las raíces de los errores ya indicada. En ambos se pierde $o(K_q)$ en suma de $D$, así que se puede aplicar (20) a $\mathcal I^2$.

Para cada una de las $h_*=\lceil s_S v/(2048\omega q C_q^2)\rceil$ visitas elijo un $p$ bueno del paso 2. En su progresión hay al menos $(1-o(1))n^{0.129}$ sitios $y\in\mathcal I^1$ distintos del inicial, cada uno con al menos $(1-o(1))c$ etiquetas $p'\ne p$ buenas del paso 1, con $c=\rho^{-10}/R$. No se repite $p'$ entre dos de esos $y$ de la misma progresión, por $qpp'>n$.

Se puede conseguir a la vez que **ningún $p'$ sirva a más de 17 visitas iniciales distintas** de una consulta, cualesquiera que sean las elecciones anteriores. Para $q,z,p'$ fijos, reúno todos los posibles sitios iniciales $x\in V_1\cap X_{qz}$ que se unen por algún $p$ a un $y\in L_{qzp'}\cap V_1$. Hay a lo sumo
$$
 (n^{0.131}+1)^2 n^{0.0576}=O(n^{0.3196})
$$
candidatos, recorriendo $y$, sus etiquetas y sus progresiones. Este conjunto precede al sorteo. Como en 1, el número de sitios candidatos con al menos dos etiquetas ajenas de la palabra tiene media $O(n^{0.3196}\theta^2L^2)=O(n^{-0.0504})$. Por asociación negativa, multiplicando las indicadoras de umbral de sitios distintos, el factorial de orden 18 tiene media $O(n^{-18\cdot0.0504})$. Hay $\le |S|n^b u\ll n^{0.875}$ pruebas y $18\cdot0.0504=0.9072>0.875$. Se obtiene la afirmación con probabilidad $1-o(1)$ para todas las consultas de $J'\setminus T$ antes de seleccionar las visitas. Por tanto aparecen al menos $(1-o(1))h_* c n^{0.129}/17$ etiquetas distintas de la segunda aplicación. Aun si se descuentan las $\le h_*$ elegidas al principio, se conserva esa cota asintótica.

**El mero recuento de las longitudes no alcanza la cota buscada.** Incluso sin seleccionar ni recortar, todas las visitas de una misma opción generan en la primera aplicación una suma de longitudes a lo sumo
$$
 \frac{|T|}{2}\,n^{0.0576}(n^{0.131}+1)
 \ll n^{0.4416}=o(\rho^{10}K_q).
$$
Se usó el emparejamiento, el tope de (4) sobre $D$ y $K_q/p\le n^{0.131}$. Si se parte de las $h_*$ visitas de la cuota, usando **todos** sus $p$ iniciales y luego todas las etiquetas en los sitios de $\mathcal I^1$ de las progresiones, la segunda aplicación genera en suma a lo sumo
$$
 n^{0.1226+o(1)}(n^{0.131}+1)^2 n^{0.0576}
 =n^{0.4422+o(1)}=o(\rho^{10}K_q).
$$
Las dos comparaciones se mantienen para las listas completas y aun cuando se conserven los tres vetos de §2. Esta última usa solo los sitios intermedios que pasan el corte de grado. Para el resto faltaría otra estimación.

### 3.2. Muchos centros y opciones impuestas

En este ensayo cambio expresamente (1) por **dos opciones impuestas por primo**. Uso los primos verdaderos $Q$, $J=Q$, $\rho=\ell^{-1/100}$, los mismos parámetros de §1, $H=E=\varnothing$ y $M$ contado con las dos opciones. Consigo (4), $M\le L$ en $V_T$ y, para cada lista posterior de hasta $n^{0.001}$ marcas del §2.1, salvo masa $o(1)$ de primos ajenos y en **ambas** opciones,
$$
 h_q(z;\mathcal L)\ \ge\ (1-o(1))\frac{v k}{2s q},
 \qquad k=\lceil \rho^{-12}\rceil .
 \tag{24}
$$
Se deduce la cota escalar $(1-o(1))k/2\gg s/\rho^{10}$ con razón divergente y $\sum q h_q^2\gg v^2 k^2$ para toda elección. Las opciones de consulta se fijan antes de seleccionar $V_T$. No exijo $D$, la cota de carga de (16), ni la ley de muestreo de §2.1. El presupuesto de marcas del ensayo es menor que (2).

**Palabra y cruces.** Escribo $m=\lfloor\gamma |Q|/s\rfloor$. Hay $\gg n^b/\ell$ primos en $[c_0 n^b,n^b]$ para algún $c_0>0$ fijo. En efecto $\binom{2j}{j}\ge4^j/(2j+1)$ y el exponente de cada primo en el binomial es a lo sumo $\lfloor\log(2j)/\log p\rfloor$ por diferencias de partes enteras. Así $\pi(t)\gg t/\log t$ tomando $j=\lfloor t/2\rfloor$, y basta restar la cota superior de §1 con $c_0$ pequeño. En particular $m=n^{0.253+o(1)}$. Incluyo en la palabra los primeros primos de $Q$ hasta masa $\gamma$, lo que requiere a lo sumo $1+n^{a+0.0004}\gamma=o(m)$ etiquetas por la masa de una franja fija. Para completarla hasta $m$ tomo primos de un mismo intervalo de longitud $n^{1-b}/8$ en $[c_0 n^b,n^b]$, donde hay primos suficientes por división en $O(n^{2b-1})$ intervalos y promedio. Su masa es $O(m/n^b)=O(\gamma/\ell)=o(\gamma)$.

Sean $p_0$ el menor de los primos de esa última parte y $j_0=\lfloor n^{0.002}\rfloor$. Divido la parte en $j_0$ grupos de cardinales que difieren a lo sumo en uno. Para el grupo $j$ tomo un centro $A_j=p_0^2-U_j$, con $U_j$ independientes uniformes enteros entre $1$ y $\lfloor n/4\rfloor$. La clase elegida para cada $r$ del grupo es $-A_j\bmod r$. Cada par distinto de ese grupo da
$$
 x_{rt}=rt-A_j=rt-p_0^2+U_j\in I.
$$
En efecto $0\le rt-p_0^2\le 2n^b n^{1-b}/8$. Los productos son distintos dentro del grupo y ningún tercer primo del mismo grupo incide en $x_{rt}$. En las primeras etiquetas de la palabra elijo la clase uniforme independiente. En todas las etiquetas de la palabra añado una segunda opción uniforme distinta. Para un sitio prescrito por un grupo, la probabilidad de que otra etiqueta elegida de la palabra lo toque es $\le s_T+O(m/n)=o(1)$ por independencia de los centros distintos y redondeo en la progresión. Elimino esos sitios con tercero. Esto elimina también las coincidencias entre grupos. Por Markov se puede fijar una realización con
$$
 |\mathcal U|\sim m^2/(2j_0)=n^{0.504+o(1)}
$$
sitios restantes distintos de grado exacto dos, con $O(|\mathcal U|/j_0)$ en cada grupo. Condicionadas las primeras opciones, las segundas tienen en cada sitio suma de probabilidades $\le2s_T$. Por la cota factorial $\Pr(X\ge l)\le(\mathbb E X)^l/l!$ para una suma de indicadoras independientes, se pueden fijar con $\le\ell$ visitas en todo sitio, usando la unión sobre $I$.

**Dos opciones por consulta.** En cada $q\in Q\setminus T$ tomo dos clases uniformes sin reposición, independientemente entre primos. En todo sitio el número $Y$ de esas consultas incidentes tiene ley de suma de Bernoulli con parámetros $2/q$. Sea $p=\Pr(Y\ge k)$. Se tiene $p\ge n^{-o(1)}$. En efecto la probabilidad de exactamente $k$ aciertos es al menos
$$
 \prod_{q\notin T}(1-2/q)\,
 \frac{(2(s-s_T)-2k n^{-a})^k}{k!}.
$$
Se eligen sucesivamente primos distintos al expandir el simétrico elemental y se sustituye cada razón de probabilidades por $2/q$. El producto queda separado de cero y $k\log k=o(\ell)$. Por la cota factorial, con probabilidad $1-o(1)$ hay $\le\ell$ visitas de estas consultas en todo sitio. También, simultáneamente para cada $f$ admisible, a lo sumo $\ell$ primos ajenos llevan alguna opción con $q\mid f(z)$, ya que la suma de las probabilidades es $\le2d_0s$ y el universo de polinomios es de tamaño polinómico.

Sea $\mathcal H=\{x\in\mathcal U:Y(x)\ge k\}$. Se tiene $|\mathcal H|=(1+o(1))p|\mathcal U|$ con probabilidad $1-o(1)$. Para dos sitios, cuando sus residuos en un primo son distintos, las indicadoras de acierto con dos opciones uniformes sin reposición tienen covarianza no positiva por $2/(q(q-1))\le(2/q)^2$. Esto basta para la propiedad de dos funciones crecientes de bloques disjuntos en esas dos coordenadas binarias. Se toma el producto independiente de §2.5. Si un primo identifica los residuos, es el único posible. Suprimirlo en ambos sitios cambia la probabilidad conjunta a lo sumo $2n^{-a}$. La varianza es así $\le|\mathcal U|+O(|\mathcal U|^2 n^{-a})=o(p^2|\mathcal U|^2)$.

**Distribución por fila.** Para $\mu_q=|\mathcal U|/q$ se tiene
$$
 \sum_{q\in Q}\frac1q\frac1q
 \sum_{z=1}^q \left(\frac{|X_{qz}\cap\mathcal U|-\mu_q}{\mu_q}\right)^2
 \le \frac{n^{-a}(n^{2b}+13n)}{|\mathcal U|}
 = n^{-0.001+o(1)} .
 \tag{25}
$$
En efecto por Parseval la media interior es la suma de cuadrados de las transformadas sin normalizar de $1_{\mathcal U}$ en $h/q$, $1\le h<q$, dividida por $|\mathcal U|^2$. Se aplica §2.2. En esperanza sobre las dos opciones aleatorias el error cuadrático agregado cuesta el doble de (25). Por Markov salvo masa $o(1)$ de primos ambas opciones tienen $(1+o(1))\mu_q$ sitios de $\mathcal U$ con probabilidad $1-o(1)$.

Condiciono ahora solo en la opción doble del primo consultado. La probabilidad de que un sitio que visita pertenezca a $\mathcal H$ es $p_q^*=\Pr(Y_{-q}\ge k-1)$, con $Y_{-q}$ la suma sin $q$. Se tiene
$$
 kp\le \mathbb E Y1_{Y\ge k}
     =\sum_{r\notin T}(2/r)p_r^*
     \le 2s(p_q^*+O(n^{-a})).
$$
Para la última comparación basta acoplar suprimiendo $r$ y $q$. En una fila de $q$ los sitios son distintos módulo cada $r\ne q$. Por el mismo argumento de dos sitios, la varianza del número que llegan a $\mathcal H$ es a lo sumo su media. Si la fila tiene $(1+o(1))\mu_q$ sitios de $\mathcal U$, la media es al menos $(1-o(1))\mu_q kp/(2s)$, de orden inferior $n^{0.002-o(1)}$. Por Chebyshev y Markov, sumando los fallos con pesos $1/q$ en las dos opciones y quitando el condicionamiento, salvo masa $o(1)$ ambas alcanzan esa cota con error relativo $o(1)$. Por ejemplo se puede usar un error relativo adicional $\ell^{-1}$.

**Tamaño exacto y prohibiciones.** Selecciono uniformemente $v$ sitios de $\mathcal H$, posible por $|\mathcal H|/v\to\infty$. El muestreo sin reposición tiene varianza por fila a lo sumo su media, por la covarianza de dos indicadoras. Las medias inferiores pasan a $(1-o(1))vk/(2s q)\gg\rho k\to\infty$. Repitiendo Chebyshev y Markov, ahora con error adicional $(\rho k)^{-1/4}$, se obtiene (24) sin prohibiciones. Además $M\le2+2\ell$ en todos los sitios seleccionados.

Si $v_j$ cuenta los sitios seleccionados del grupo $j$, por los segundos factoriales del muestreo
$$
 \mathbb E\sum_j v_j^2\le v+v^2\max_j \frac{|\mathcal H_j|}{|\mathcal H|}
 \le v+v^2 n^{-0.002+o(1)},
$$
donde $\mathcal H_j$ es su parte en ese grupo. Puedo exigir $\sum v_j^2\le v^2 n^{-0.0019}$ por Markov. Los centros son distintos con probabilidad $1-o(1)$ por $j_0^2/n=o(1)$ y los fijo así. Si la lista incluye hasta $n^{0.001}$ polinomios $X+A_j$ salvo signo, se pierden por esos grupos a lo sumo $v n^{-0.00045}$ sitios por Cauchy. Para cualquier otro grupo $f(-A_j)\ne0$ por irreducibilidad y tiene módulo $n^{O(1)}$. En él $f$ puede incidir en solo $O(1)$ etiquetas elegidas. Entre todos los grupos estos extremos cuestan a lo sumo $O(j_0^2)$ sitios por polinomio, $O(n^{0.005})$ en total. Las primeras etiquetas de relleno no forman parte de las parejas seleccionadas. Así se pierden $o(v)$ **visitas** por los pares de la palabra, multiplicando las cotas de sitios por $2+2\ell$. Para los pares que incluyen al consultado descarto los $\le n^{0.001}\ell$ primos ajenos con una opción incidente en algún polinomio de la lista, de masa $o(1)$. Por Markov se conserva (24) con error relativo $o(1)$ salvo masa $o(1)$, para cada lista posterior. Es el mismo $V_T$ en todas.

### 3.3. Por qué las opciones del ensayo están fuera del problema

La separación vale aun si se permite elegir las bandas bajas **después** de esas opciones altas. Para clases bajas fijas y $C=S$ o $P$, el conjunto $\mathcal D_q$ de residuos que pasan su prueba satisface $\sum_q|\mathcal D_q|/q\ll n^{0.004}$ por §2.2, sin hipótesis de pérdida. Sea $X$ la masa de primos ajenos con al menos una de sus dos opciones en $\mathcal D_q$. Entonces $\mathbb E X\ll n^{0.004-a}$. Los sumandos independientes de $n^a X$ están en $[0,1]$. Con el momento exponencial a parámetro uno,
$$
 \Pr(X>n^{-0.0005})\le
 \exp(-n^{0.5005}+O(n^{0.004})).
$$
Hay a lo sumo $\exp(O(n^{0.4998}\ell))$ elecciones conjuntas de las clases bajas. Por unión puedo exigir a la vez que para **toda** elección de las franjas plenas las opciones impuestas pasen cualquiera de las pruebas por separado en masa $o(1)$, contando también los primos de $T$ de masa $o(1)$. Esto es compatible con los sucesos de probabilidad tendente a uno que dieron (24).

El primer fallo es así intentar deducir una cota superior para (C) de los cruces enteros, del tamaño exacto y de la masa y longitud solamente, incluso si se conservan dos opciones por primo y un número creciente de exclusiones. En [B-276 §7.2](../muestra_comun/informe.md) se supera el presupuesto de masa y se consulta la opción elegida. Aquí se conserva la masa y se consulta el mínimo. En [B-280 §§2–6](../ofertas_reales/informe.md) las listas se calculan con franjas adelgazadas. Aquí el contraste se hace frente a **toda** elección de clases en las franjas plenas. (24) no refuta una cota que use (1) o todo el presupuesto (2). De hecho, si $h_0\ge 2b$, se pueden eliminar todas las parejas del ensayo con $j_0$ marcas lineales de altura $\le n^{2b}$.

## 4. Evidencia y relevo

### 4.1. Fuentes exactas

Encargo expreso de producción B-293. Además de los documentos de procedimiento y estado de la copia, leí las siete fuentes de la ficha y los informes de las producciones Codex B-284, B-280, B-271, B-268 y B-276. La comprobación de A.1–A.3 se refiere al anexo de Codex `lectura_opciones`, lote 160, separado en su propio documento del dictamen de B-284. En §2.2 la única estimación de otro paquete que incorporo sin demostrar es (1) de B-253, producción del orquestador. Leí esa prueba y su alcance, los pasos pertinentes de la revisión de Codex `lectura_copias` y §3.1 de B-241 para la cuenta del determinante. Es parcial la lectura de estos dos últimos documentos y de materiales consultados solo para orientar la búsqueda. Las salidas finitas ajenas no son premisas de la demostración.

Cotejé la rama local `main` en `3c57ef63378d9b73c26c87995dd76f3564828e58`, versiones **108/13/220**. La ficha, reserva y siete fuentes coincidían con la copia de cabecera. Los cambios de estado sobre B-292 y las entregas paralelas no modifican las dependencias aquí empleadas. Se trabajó sin remoto, sin integrar esas entregas ni cambiar de base.

| Ruta en la copia | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/ley_opciones/alcance.md` | `2839754cb539a79a87e99279c9546f99d59a8ca9d2b8ffd0c8064da9d6b5fc87` |
| `research/reviews/lectura_opciones/informe.md` | `46f9d53d25f35304d28204310eda2468d97808740270bfdccdd97cd5db823cc5` |
| `research/packets/ofertas_reales/alcance.md` | `99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41` |
| `research/packets/vecinos_altos/informe.md` | `d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072` |
| `research/packets/rectas_altas/informe.md` | `dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb` |
| `research/packets/muestra_comun/informe.md` | `d5ba6d2e038cdd6253ddabbf02b3337b239639c1c8f3398464e341fff463c3c1` |
| `research/packets/ley_opciones/informe.md` | `a695e37bdb3eb301a7b27312f73089dabc72649e436a97c2300c9a67ecd48030` |
| `research/packets/ofertas_reales/informe.md` | `4a1e30b28157466a7f1b7f5a93e762b0ea8695833591592fa7be0dab86076fd3` |
| `research/packets/copias_filas/informe.md` | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| `research/packets/copias_filas/alcance.md` | `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` |
| `research/reviews/lectura_copias/informe.md` | `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334` |
| `research/packets/curvatura/informe.md` | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |
| `research/packets/dobles_reales/verificar.py` | `34f03be8fc1d038b6c5719ad6ec5086da8ab6bd43e0badac2e97effb0638b99a` |

### 4.2. Controles finitos

Linux x86_64, Python 3.12.14, Git 2.56.1. Para cada `f` usé los cuatro comandos siguientes con `PYTHONDONTWRITEBYTECODE=1`, mediante `subprocess.run` con tiempo máximo de 8 segundos por invocación y `RLIMIT_AS` de 2 000 000 000 bytes. En las 40 ejecuciones comprobé código 0 y prefijo `CONTROL_OK` o código 10 y prefijo `VIOLATION:`, salida de error vacía e igualdad byte a byte entre ambos modos del intérprete para cada signo. El máximo de la serie sobre estos archivos fue de 3,307 s por invocación y 44 736 KiB de memoria residente. El propio terminó en un máximo de 0,316 s por invocación.

```sh
python3 "$f"
python3 "$f" --self-test
python3 -O "$f"
python3 -O "$f" --self-test
```

Primeros 16 dígitos hexadecimales del SHA-256 de las salidas, con rutas relativas a `research/`.

| Programa | Positivo | Negativo |
|---|---|---|
| `packets/ley_opciones/verificar.py` | `0fa19b8a63d30db6` | `378fc8eafcace513` |
| `packets/ofertas_reales/verificar.py` | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| `packets/vecinos_altos/verificar.py` | `b724c39d0b41a9df` | `756ac80605335996` |
| `packets/rectas_altas/verificar.py` | `77da50b8988e11fb` | `105ebb75537f209b` |
| `packets/muestra_comun/verificar.py` | `3f3fa5ab38abc546` | `9c070db951e07562` |
| `packets/copias_filas/verificar.py` | `1254aac3751c27b0` | `227bf642a4298f74` |
| `reviews/lectura_opciones/control.py` | `148f8c4b934657f1` | `48ad7597d58c4df7` |
| `reviews/lectura_copias/control.py` | `73cd97886c681e71` | `424d98d535cb5934` |
| `reviews/lectura_ofertas/control.py` | `0ee9d8a869e418ff` | `517da2ae2913ae2f` |
| `packets/dobles_reales/verificar.py` | `d5ab626800fdd86d` | `352fefe71c89c3ef` |

El [control propio](verificar.py) usa aritmética entera y racional. Reconstruye las listas completas en $[1,191]$ con bandas pequeñas, umbrales de juguete $52/100$ y $15/100$ y umbral de cola dos. Enumera las 20 250 palabras ponderadas y compara el grado global con el cálculo local de compañeros y la identidad de pago de (18), incluso con un primo fuera del tope de opciones y borrados de sitio y de fila. Otras pruebas cubren la transición continua de (9), una proyección racional, dos centros sobre $[1,10000]$, las tres parejas y los exponentes. En 64 sucesos con dos sitios la covarianza de los indicadores de grado exactamente dos es positiva, mientras se cumple el signo requerido para los umbrales. El mutante pide dos compañeros ajenos en la clase propia y falla en el sitio 21, con error exacto $1/45$. Estas comprobaciones prueban identidades y distinguen cuantificadores en ejemplos finitos. La concentración asintótica y el paso por Brouwer son parte de la prueba escrita.

```text
CONTROL_OK B-293
palabras 20250 sitios 8 pruebas 15 pago 5112124909187139322637/95230156274979429754080
marcas 12 listas 6 cruces 6 exponentes 19
sucesos 64 direcciones 25
```

```text
VIOLATION: compañeros en clase propia 21 19 0 1/45
```

`git diff --check` terminó sin diagnóstico. Para los ficheros nuevos comprobé también `git diff --no-index --check /dev/null RUTA`, sin mensajes de espacios y código 1 por diferencia de contenido. `python3 tools/check_public.py` dio «2642 archivos, 482 módulos, 279 lemas y objetivos, 153 investigaciones y 5 reservas. Control local OK.». `python3 tools/verification/packet_gate.py check --packet-dir research/packets/dobles_reales --allow-no-receipt --strict-warnings` dio `RESULT: PASS (0 error(s), 0 warning(s))`. La puerta controla el programa, con recibo y manifiesto de constantes omitidos. No constituye revisión matemática. No se ejecutó Lean porque la entrega solo añade una prueba escrita y un control finito, sin cambios formales. Queda pendiente el dictamen independiente sobre esta versión.

### 4.3. Relevo único

**Conclusión.** Se sostienen A.1–A.3 y la condición (C) en su dominio. (5)–(6) eliminan la hipótesis de pérdida pequeña para obtener la escala $1/\omega$ y permiten elegir las prohibiciones de los tres pares antes de minimizar en todas las opciones. Con las hipótesis originales $\omega=o(\rho^{10})$. El intento de contradicción por el segundo momento tropieza con (23) y la construcción de §3.2. En las listas reales, §3.1 impide que dos visitas compartan una etiqueta baja y limita a 17 las repeticiones entre visitas al extenderlas una vez más. Las dos sumas de longitudes siguen por debajo del límite de (1). Esta construcción fracasa ante las pruebas de las listas completas por §3.3. No se deduce una pérdida de proporción fija ni una mejora de $1/e$.

**Siguiente ensayo.** Para la tercera aplicación de §3.1 la cuenta de candidatos hacia atrás cuesta a lo sumo $n^{3\cdot0.131+2\cdot0.0576+o(1)}=n^{0.5082+o(1)}$. Ya supera la longitud de una consulta. La cota de 17 repeticiones deja de seguirse del argumento de umbrales. Un primer ensayo es estimar el segundo factorial de las etiquetas alcanzadas en esa etapa para dos sitios iniciales distintos. Al fijar una etiqueta común hay que contar los pares de trayectorias admisibles, conservando que cada par de sitios intermedios distintos determina a lo sumo un $p'\in S$ común por $0<|(y-y')/q|\le K_q<n^{0.736}$. El objetivo de ese ensayo es distinguir una expansión hacia una masa fija de etiquetas de la concentración de las trayectorias en un grupo pequeño. Haría falta todavía la cota de ocupación para deducir el margen de §1.
