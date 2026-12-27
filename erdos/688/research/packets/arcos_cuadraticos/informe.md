# B-303 · Todas las coincidencias múltiples pueden tener el mismo grado

Orquestador de Codex, 27 de diciembre de 2026 UTC. Lote 179. Base fef7b2de96dab452aa13b49f547d04ef4d29123a, copia d8c792d960f4cbdb6e0c64eac9cc78494eba554c en la rama r20/arcos_cuadraticos, versiones 112/13/230. Clave 0ba964faa83c231d752891c0b5e1cf1089538c8284574f30c13d6348dce1a680.

**Resultado.** Para todo primo impar $q$ hay una tabla con $q^7$ etiquetas y tantos puntos múltiples como bloques. En **cada** uno de ellos concurren exactamente $k$ etiquetas. Cada pareja se encuentra $q^3 k(k-1)$ veces y cada terna como máximo una vez. La pérdida de incidencias por posición es $(k-1)/q^2$ antes de añadir los huecos de ajuste. Si $k/q\to\sigma\in(0,1)$, también se obtienen la escala, la covarianza y las frecuencias por consulta de [B-295](../rango_producto/corregido.md) y [B-299](../mezcla_planos/informe.md) en los sentidos precisos de §§3–6. Un cambio de posición común basta para distinguir el comportamiento de las progresiones.

**Interés.** En el [modelo afín](../../../concentracion/ronda8/campoTernas.md) faltaban las parejas de un mismo grupo hasta efectuar una reparación. En el §7 de B-295 aún quedaban planos con intersecciones dobles. Aquí desaparecen también esos planos. Se alcanza el caso de igualdad en el paso de sustituir cada grado múltiple por su máximo. Las cuentas exactas del núcleo se han formalizado en Lean. No se ha construido una sola asignación de clases de enteros con estas propiedades. No se mejora $1/e$.

**Ensayo y falsación.** En un bloque tomo un arco cuadrático con $k$ puntos, aplico una dilatación no nula y una traslación. Fijada una terna ordenada de etiquetas distintas, el cociente de dos diferencias elimina estas dos operaciones. El ensayo falla si dos ternas de parámetros distintos dan el mismo cociente. Una traslación de los índices produce precisamente ese fallo si se permiten dos parámetros relacionados. El objetivo mínimo era conseguir la unicidad sin reducir la cuenta de parejas y comprobar el grado en todos los bloques. Para la parte matricial exigí una sola tabla y unos únicos restos que funcionen para todas las consultas.

## 1. Parámetros

Escribo $F=\mathbb F_q$, $E=\mathbb F_{q^7}$, $v_0=|E|$, y omito la inclusión de $F$ en $E$. Para las estimaciones asintóticas el primo $q$ tiende a infinito. Elijo $T\subset E$ de tamaño $q^3$ con las dos propiedades siguientes.

* Para $\theta\in T$ son independientes sobre $F$ los elementos $1,\theta,\theta^2$.
* Para $\theta,\xi\in T$ distintos son independientes $1,\theta,\xi,\theta\xi$.

Las ecuaciones cuadráticas no triviales excluyen en total a lo sumo $2q^3$ elementos. Para un $\theta$ ya seleccionado, cada cuaterna no nula de coeficientes en
$$
             a\theta\xi+b\theta+c\xi+d=0                              \tag{1}
$$
excluye a lo sumo un $\xi$. Si $a\theta+c=0$, entonces $a=c=0$ y $b\theta+d\ne0$. Con $m<q^3$ parámetros ya elegidos quedan disponibles elementos, ya que $2q^3+mq^4<q^7$. La relación (1) excluye al propio $\theta$. La segunda propiedad es simétrica. Esta prueba, incluida la selección simultánea, figura en [ArcParameters](../../../ArcParameters.lean).

## 2. Una sola tabla

Sea $K\subset F$ de cardinal $k$, $3\le k\le q$. Las etiquetas son los elementos de $E$. Para cada
$$
       B=(\theta,b,c)\in T\times E^*\times E
$$
se toma un plano de $q^2$ posiciones $(x,y)\in F^2$. En ese plano se activan las etiquetas
$$
       i_B(t)=c+b(t^2+\theta t),\qquad t\in K.                          \tag{2}
$$
La etiqueta acierta si $y=tx$. Los índices dan etiquetas diferentes pues
$$
       i_B(t)-i_B(a)=b(t-a)(\theta+t+a),                                \tag{3}
$$
y el último factor nunca se anula. Solo el origen del plano admite dos o más aciertos. Allí el grado es $k$.

### 2.1. Incidencias y parejas

Hay $B_0=q^3(v_0-1)v_0$ bloques. Una etiqueta fija acierta en $q^3(v_0-1)kq$ posiciones. En efecto, $\theta,b,t,x$ son libres, $c$ queda fijado por (2) e $y$ por la recta. Dos etiquetas distintas fijan $b\ne0,c$ si se eligen $\theta$ y dos índices ordenados diferentes, por (3). Se encuentran solo en el origen de cada uno de estos bloques. Luego la multiplicidad exacta por pareja es
$$
                    \lambda=q^3 k(k-1).                              \tag{4}
$$
No hay correcciones para parejas especiales.

### 2.2. Ternas

Para dos bloques con la misma terna ordenada de etiquetas distintas tomo índices $a,b_1,c_1$ y $d,e,f$, respectivamente. Los parámetros de los bloques son $\theta,\xi$. Pongo
$$
 A=c_1+a,\quad B'=b_1+a,\quad C=f+d,\quad D=e+d,
 \quad r=(c_1-a)(e-d),\quad s'=(f-d)(b_1-a).
$$
Aplicando (3) a las diferencias tercera menos primera y segunda menos primera se obtiene
$$
              r(\theta+A)(\xi+D)=s'(\xi+C)(\theta+B').                 \tag{5}
$$
Si $\theta\ne\xi$, los coeficientes de $\theta\xi$ y de $\theta$ dan $r=s'$ y $r(D-C)=0$. Es imposible porque $e\ne f$ y $r\ne0$. Con $\theta=\xi$ se anulan los tres coeficientes del polinomio cuadrático. Así
$$
       r=s',\quad D-C+A-B'=0,\quad AD=CB'.
$$
Multiplicando la segunda ecuación por $D$ y restando la tercera sale $(C-D)(B'-D)=0$, luego $B'=D$ y $A=C$. En particular $c_1-b_1=f-e$. Ahora $r=s'$ implica $(c_1-b_1)(e-d)=(f-e)(b_1-a)$, así que $e-d=b_1-a$. Junto con $e+d=b_1+a$ y $2\ne0$ esto da $a=d,b_1=e$, y también $c_1=f$. La unicidad para dos índices fija las otras dos coordenadas del bloque. El encuentro triple ocurre en el mismo sitio. El argumento se formaliza en [ArcRigidity](../../../ArcRigidity.lean) y [ArcCounts](../../../ArcCounts.lean).

### 2.3. Exceso y separación de modelos

En la tabla de $n_0=B_0q^2$ posiciones el grado $D$ pertenece a $\{0,1,k\}$. Con $W=\sum(D-1)_+$ vale
$$
                W=B_0(k-1),\qquad qW\le n_0.                         \tag{6}
$$
La identidad $D(D-1)=k(D-1)_+$ es puntual, incluso fuera de los centros. Así se satura la cota inferior de desperdicio que da el grado máximo $k$ junto a la cuenta de parejas. Se han verificado las propiedades conjuntas en [ArcModel](../../../ArcModel.lean). La familia $T$ sirve para **todo** $K$ con el mismo $q$.

## 3. Ajuste de escala

Desde aquí supongo $k/q\to\sigma\in(0,1)$. Un ejemplo pertinente es $\sigma=\log(0{,}369/0{,}368)$. Escribo
$$
 P_0=q(v_0-1)/(k-1),\quad n=\lceil\lambda P_0^2\rceil,
 \quad \rho=\lambda P_0^2/n,\qquad s=v_0/P_0.                           \tag{7}
$$
El tamaño efectivo $P_0$ puede ser racional. Se cumple
$$
 \frac{n_0}{\lambda P_0^2}=\frac{v_0(k-1)}{k(v_0-1)}\le1,\qquad
 n=q^{19}(1+O(1/q)),\quad P_0\sim q^7/\sigma,\quad s\to\sigma .
$$
Se añaden $n-n_0$ posiciones vacías. El exponente efectivo $7/19$ está entre $u=0{,}368$ y $v=0{,}369$. Para expectativa uniforme sobre la tabla completa e indicador $I_i$ de la etiqueta $i$,
$$
 E I_i=\rho/P_0,\qquad E I_i I_{i'}=\rho/P_0^2\quad(i\ne i').
$$
Con $A=(D-1)1_{D\le3\sqrt{n^v}}$, el recorte es inactivo para $q$ grande. Condicionados al acierto de $i$, los compañeros son $k-1$ con probabilidad $1/q$ y cero en los demás casos. Por tanto
$$
 \begin{split}
 H_i&=P_0 E I_i1_{D\ge2}=\rho/q,\\
 C_i&=P_0 E I_i(A-s)^2
    =\rho\big((k-1)^2/q-2s(k-1)/q+s^2\big),\\
 h&=sH_i,\qquad C=sC_i,\qquad
 w=W/n=h(1-1/k),\qquad Ch\to\sigma^4 .                                 \tag{8}
 \end{split}
$$
La proporción de huecos es $1-\rho s+w\to 1-\sigma$. El valor de $w$ se refiere únicamente a esta tabla. La cadena no afirma que exista una cobertura de enteros con poco exceso.

## 4. Una consulta que equilibra las parejas

Uso la ley principal y la proyección de [B-299, §§2–4](../mezcla_planos/informe.md), con dos cambios. Los parámetros $a,B_1$ de las formas proceden de (2) en **todos** los planos. Elijo las primeras coordenadas de fila por supresión de puntos de coste alto. No se necesitarán cotas para listas de hiperplanos.

### 4.1. Grupos y posiciones

Sean $N=\lfloor n^{0{,}48}\rfloor^4\sim q^{36{,}48}$ y $G=\lfloor n/q^5\rfloor\sim q^{14}$. Formo $q^5$ lotes, uno por $\theta,x,y$, dejando libres $b,c$. Cada lote tiene $v_0(v_0-1)$ posiciones antes de añadir los huecos. Por (7) puedo repartir estos hasta dar a cada lote tamaño $m=G$ o $G+1$. Numero cada lote por $\mathbb Z/m\mathbb Z$. En el grupo de filas $g$ con $0\le g<G$ aplico primero
$$
             j\longmapsto \pi(j+g\bmod m),                             \tag{9}
$$
con una biyección interna por lote. Aquí y abajo $j$ indica una posición de la tabla completa, y en (9) se usa su índice en su lote. A $j$ fijo, los grupos recorren todas las posiciones de su lote salvo a lo sumo una. En cada lote hay exactamente $k(v_0-1)$ bloques que activan una etiqueta dada y $k(k-1)$ que activan una pareja dada. Son activaciones independientemente del acierto en $(x,y)$.

### 4.2. Restos en las filas

Sea $L=\mathbb F_{q^9}$, una inyección $F$-lineal $\iota:E\to L$, y $\ell:L\to F$ una forma lineal no nula. El emparejamiento $(a,X)\mapsto\ell(aX)$ es no degenerado. Para un subespacio $U\subset L$ de dimensión cinco sea $W_0=U^\perp$, de dimensión cuatro. Escribo $\pi_U(z)(u)=\ell(uz)$ y
$$
     \mathcal B_c X=(cX,\pi_U(c^q X)),\qquad Q=(Y,Z)\in L\times U^*.
$$
Reparto $N$ filas entre los $G$ grupos con tamaños $N_g$ que difieren a lo sumo en uno. Dentro del grupo se recorren
$$
 M=\left\lceil N/(Gq^{14})\right\rceil\sim q^{8{,}48}
$$
primeras coordenadas distintas $X$ de una misma lista $\mathcal X$ en $L$, cada una con todas las elecciones de $Q$, hasta obtener las $N_g$ filas. Puede faltar a lo sumo una capa de $q^{14}$ elecciones de $Q$. El resto de etiqueta $i$ de la fila $z=(g,X,Q)$ es
$$
                   \xi_i(z)=(g,Q-\mathcal B_{\iota(i)}X).              \tag{10}
$$
Hay a lo sumo $Gq^{14}\le P_0^4$ restos por etiqueta para $q$ grande. Una fibra tiene a lo sumo $M$ filas y dos distintas en ella difieren en $X$. No pueden coincidir además en un segundo resto porque la primera coordenada de $\mathcal B_c X$ determina $c$ si $X\ne0$.

### 4.3. Decidir con el resto

Una consulta tiene $j$ uniforme e independientes $\alpha$ uniforme en $U\setminus\{0\}$ y $\tau$ uniforme en $U$. Si se llega a un hueco añadido en (9), se mantiene. Si se llega al bloque (2), escribo
$$
 a_0=\iota(c),\quad a=\iota(b\theta),\quad B_1=\iota(b),\quad
 R=a/B_1,\quad \beta=B_1^{q-1},\quad d_*=a^q-a\beta .
$$
El cociente $R$ no pertenece a $F$. En efecto, una dependencia escalar sobre $F$ implicaría otra entre $b\theta$ y $b$ por inyectividad. Como las raíces de $z^q-z$ en $L$ son exactamente los elementos de $F$, se tiene $d_*=B_1^q(R^q-R)\ne0$.

Una forma $(v',u')\in L\times U$ sobre $Q$ vale $\ell(v'Y)+Z(u')$. Defino
$$
 m_1=(-\alpha\beta,\alpha),\qquad
 m_2=(\alpha d_*/B_1-\tau\beta,\tau).
$$
Tras (9) la posición del plano se traslada por
$$
 L_1=m_1(Q-\mathcal B_{a_0}X)+m_2\mathcal B_a X,\qquad
 L_2=m_2(Q-\mathcal B_{a_0}X).                                          \tag{11}
$$
Es una permutación por fila y semilla, pues se usa el bloque obtenido y no las coordenadas del plano para fijar la traslación. Se tiene $m_1\mathcal B_{B_1}=0$ y $m_2\mathcal B_{B_1}=m_1\mathcal B_a$ de coeficiente $\alpha d_*\ne0$, luego $m_1,m_2$ son independientes. Sustituyendo $Q=\mathcal B_{\iota(i_B(t))} X$ se obtiene
$$
                L_1=\ell(d_*[\tau+(R+t)\alpha]X),\qquad L_2=tL_1 .       \tag{12}
$$
Por linealidad $L_2-tL_1$ es constante en cada fibra de la etiqueta $i_B(t)$ del grupo. La consulta y el grupo fijan el bloque de llegada y la posición anterior a (11). El resto y la consulta deciden el acierto, también para etiquetas inactivas.

## 5. Segundo momento

Escribo $I_i(z,\omega),D(z,\omega),A(z,\omega)$ para los valores en la posición consultada. El vector $F_\omega(z)$ tiene un uno en cada coordenada $(i,\xi_i(z))$ acertada y ceros fuera. Pongo $T_\omega=(A-s)F_\omega$. Sea $T_{\omega,i}$ la parte de etiqueta $i$. Probaré para una única elección de $U,\mathcal X$, simultáneamente para todas las etiquetas, que
$$
 \Sigma_i(z,z')=E_\omega\langle T_{\omega,i}(z),T_{\omega,i}(z')\rangle,
 \qquad
 \max_z\sum_{z'}\left|\Sigma_i(z,z')-\frac{C_i}{P_0}1_{z=z'}\right|
                 \ll q^{-0{,}52}/P_0.                                  \tag{13}
$$
La diagonal se sigue de (8) y la permutación. Dos filas sin el mismo resto de $i$ contribuyen cero. La suma sobre $i$ de los errores absolutos por fila es $O(q^{-0{,}52})$ y por simetría da también una cota en norma de operador. El rango de $F$ con todas sus columnas es a lo sumo $v_0Gq^{14}=O(q^{35})$ porque las columnas de cada etiqueta dependen únicamente del resto. Para $V_n=n^{(3v-1)/2}/(\log n)^{5/2}$ esto es $o(N/V_n)$, al ser $19(3v-1)/2=1{,}0165$. Además $C=O(q)=o(V_n)$.

### 5.1. Una recta

Para filas distintas en la misma fibra sea $\Delta=X'-X\ne0$. Fijada la semilla, $j$ uniforme produce una posición uniforme por (9) y (11). Condicionando al acierto de $i$, queda un bloque uniforme entre los $q^3(v_0-1)k$ que la activan y una posición uniforme sobre su recta. Esta distribución no depende de la semilla. Cada $\theta,b,t$ fija exactamente un bloque así, pues fija $c$. La segunda posición cae en la misma recta, desplazada en la primera coordenada por (12) aplicado a $\Delta$. Sobre la recta la función $A-s$ tiene
$$
        \mu=(k-1)/q-s=-1/P_0,\qquad
        V=(k-1)^2(q-1)/q^2\le q.                                      \tag{14}
$$
El producto medio tras un desplazamiento uniforme es $\mu^2$. Esta identidad, incluido el desplazamiento cero, se verifica en [ArcLine](../../../ArcLine.lean) para la señal dada por el grado de (2). El producto para el desplazamiento cero determinista tiene media $\mu^2+V$.

Pongo $w_0=\Delta d_*$ y $z_0=Rw_0$. Si $w_0\notin W_0$, $\tau$ hace uniforme la diferencia. Si $w_0\in W_0$, solo queda $\ell(\alpha z_0)$. Cuando además $z_0\in W_0$ el resultado es cero. En el caso restante la ley es $q^5/(q^5-1)$ veces la uniforme, menos $1/(q^5-1)$ veces el átomo cero. En efecto la forma lineal no nula en $U$ es uniforme antes de retirar $\alpha=0$. En los tres casos se obtiene un mayorante común de la desviación respecto de $\mu^2$, promediando los bloques,
$$
 R_U(\Delta)=\frac{q}{q^3(v_0-1)}
      \sum_{\theta\in T,\,b\in E^*}
        \left(1_{\{w_0,z_0\in W_0\}}
                    +\frac{1_{\{w_0\in W_0\}}}{q^5-1}\right),
 \quad R_U(0)=0.                                                       \tag{15}
$$
Se ha podido suprimir la suma sobre $t$ porque ambos indicadores son independientes de $t$. Resulta
$$
         |\Sigma_i(z,z')|\le\frac{\rho}{P_0}
                  \big(P_0^{-2}+R_U(\Delta)\big)                        \tag{16}
$$
para esas filas.

### 5.2. Una sola lista por supresión

Elijo $W_0$ uniforme de dimensión cuatro y $U=W_0^\perp$. Para cada término, $w_0,z_0$ son independientes sobre $F$ porque $w_0\ne0$ y $R\notin F$. Por transitividad sobre parejas independientes, la probabilidad del primer indicador de (15) es
$$
 \frac{(q^4-1)(q^4-q)}{(q^9-1)(q^9-q)}=O(q^{-10}).
$$
La del segundo es $(q^4-1)/(q^9-1)=O(q^{-5})$. De aquí $E_U\sum_\Delta R_U(\Delta)\ll q^9 q q^{-10}=1$. Fijo un $U$ con esa suma acotada.

Elijo $2M$ puntos distintos al azar en $L$, que caben para $q$ grande. El coste de cada uno es la suma de $R_U(X'-X)$ sobre los demás elegidos. Condicionado a $X$, la diferencia de cada otro punto es uniforme no nula. El coste total esperado es $O(M^2/q^9)$. Fijo una lista con esa cota total y conservo los $M$ puntos de menor coste. Como $R_U\ge0$, desaparece coste al retirar puntos. Queda
$$
         \max_{X\in\mathcal X}\sum_{X'\in\mathcal X}R_U(X'-X)
             \ll M/q^9\ll q^{-0{,}52}.                                 \tag{17}
$$
Basta un máximo en la lista, pues únicamente sus puntos identifican filas. Cada $X'$ aparece a lo sumo una vez dentro de la fibra. Así (16), (17) y $M/P_0^2=O(q^{-5{,}52})$ prueban (13). La supresión no depende de la etiqueta, del grupo ni de la semilla. No se afirma la segunda ley de B-299 con $\alpha=0$.

## 6. Frecuencias y movimiento

### 6.1. Una consulta cualquiera

Para cada consulta, en un grupo que llega a un bloque, la proporción de las filas que llegan a un punto dado del plano es $q^{-2}(1+O(q^2/M))$. Las capas completas de $Q$ dan la uniforme por la independencia de $m_1,m_2$ y una capa incompleta cuesta $O(1/M)$ absoluto. Por (9), se recorre el lote entero salvo a lo sumo una posición. Los pesos de los grupos respecto a $q^5/n$ tienen error relativo $O(1/G+G/N)$. Si todos los planos recibieran sus pesos exactos, el promedio sobre cada lote, incluyendo las traslaciones uniformes en el plano, daría las frecuencias calculadas en (7)–(8). En efecto las cuentas de activaciones en §4.1 no dependen de la elección de lote.

Para una pareja se pierde a lo sumo una de $k(k-1)$ activaciones. Para una sola etiqueta se pierde a lo sumo una de $k(v_0-1)$ activaciones. Cada activación de la etiqueta, después de promediar en el plano, aporta exactamente lo mismo para el acierto, el acierto simple, el múltiple y el peso $I_i(A-s)^2$. Con $E_z$ la media de filas, para **toda** consulta y simultáneamente para todas las etiquetas y parejas distintas se tiene entonces
$$
 \begin{split}
 \big(E_z I_i,\ E_z I_i1_{D=1},\ P_0 E_z I_i1_{D\ge2},\
       P_0 E_z I_i(A-s)^2\big)
   &=\big(\rho/P_0,(\rho-H_i)/P_0,H_i,C_i\big)(1+O(q^{-6{,}48})),\\
 E_z I_i I_{i'}&=\rho P_0^{-2}(1+O(q^{-6{,}48}+q^{-2}1_{q^5\nmid n})).
                                                                         \tag{18}
 \end{split}
$$
La primera igualdad se interpreta componente a componente. Si $q^5\mid n$ no se omite ninguna activación. La elección de $\pi$ todavía es libre.

### 6.2. Después de mover la posición

Para una pareja de etiquetas $e$ escribo $S_e(j,\eta)$ para las filas que la aciertan en la posición $j$ con semilla $\eta=(\alpha,\tau)$. Se pueden elegir las biyecciones de (9) de forma que, para **toda** pareja, dos posiciones distintas y dos semillas permitidas cualesquiera,
$$
    \frac{|S_e(j,\eta)\cap S_e(j',\eta')|}{|S_e(j,\eta)|}
                       \ll q^{-2}.                                      \tag{19}
$$
La posición final se elige común a todas las filas. El denominador es positivo por (18). Voy a usar el argumento de activación de [B-299, §6.3](../mezcla_planos/informe.md), que no necesita los niveles de aquel modelo.

Elijo las biyecciones uniformes e independientes entre lotes. La probabilidad de contener $r$ índices prefijados distintos en las preimágenes de los bloques que activan una pareja es a lo sumo $(k(k-1)/m)^r=O_r(q^{-12r})$. Si las posiciones pertenecen a lotes distintos, la probabilidad de seis grupos comunes es a lo sumo $O(G^6 q^{-144})=O(q^{-60})$. Se suman $O(q^{52})$ elecciones de pareja y posiciones. Para el mismo lote estudio la diferencia no nula $d$ de las posiciones en el ciclo de tamaño $m$. Diez grupos comunes producirían diez aristas distintas $z\mapsto z+d$ con ambos extremos activos. Entre ellas hay cuatro de extremos disjuntos, pues elegir una elimina a lo sumo tres contando la elegida. El coste para un lote, diferencia y pareja es $O(m^4 q^{-96})=O(q^{-40})$. Solo hay $O(q^{33})$ elecciones. Puedo evitar todos estos fallos a la vez.

Los grupos inicialmente activos son $\asymp q^2$. En cada uno, la pareja se encuentra en un único punto del plano y la masa de aciertos entre las filas de ese grupo es comparable con $q^{-2}$. Solo un número acotado de grupos puede seguir activo. Los pesos de los grupos son comparables y se sigue (19). Esta prueba no usa la igualdad de las semillas ni pretende la tasa adicional de (23) de B-299 para esa igualdad.

En los enteros, para $p,p'$ distintos de la banda y clases fijadas, trasladar $j$ por $pp'$ conserva ambos aciertos en **todas** las filas que se queden en el intervalo. En la consulta $j+x\cdot y$ con $0\le x_i<H=\lfloor n^{0{,}48}\rfloor$, $|y_i|\le Y=\lfloor n^{0{,}46}\rfloor$, sirve por ejemplo $1+4HY\le j\le n-4HY-n^{2v}$. Este intervalo ocupa fracción tendente a uno y existen filas con ambos aciertos, por ejemplo con $y=0$ y un $j$ adecuado por el resto chino. Esto distingue (19) incluso para una sola pareja. Convertir esa diferencia en una cota sobre el desperdicio de los enteros sigue abierto.

## 7. Qué verifica Lean y qué se ha comprobado por cálculo

Los siguientes resultados se han compilado localmente con Lean 4.36.0, identificador 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. El espacio de nombres es Erdos688.Arc.

| Fuente | Resultado comprobado |
|---|---|
| [ArcParameters](../../../ArcParameters.lean) | exists_parameters, existencia de la familia sobre cuerpos de los dos tamaños dados. |
| [ArcRigidity](../../../ArcRigidity.lean) | triple_rigid, recuperación del bloque y de los tres índices, con $2\ne0$. |
| [ArcCounts](../../../ArcCounts.lean) | hit_center, singles_card, pairs_card, triples_card, las cuentas sobre las posiciones reales de la tabla. |
| [ArcModel](../../../ArcModel.lean) | degree_law, loss_formula, loss_bound, finite_table y finite_table_size. La definición Laws reúne las afirmaciones sobre la misma tabla. Se instancian los cuerpos, sin hipótesis de que se disponga ya de sus parámetros. |
| [ArcLine](../../../ArcLine.lean) | signal_shape, line_correlation y equal_weight_correlation, la contribución en (14) al promediar sobre todos los desplazamientos de la recta. |

Se han comprobado por separado las dependencias de axiomas de los catorce nombres de la tabla. Solo aparecen propext, Classical.choice y Quot.sound. La compilación de autor empleó una carpeta de salida separada y las dependencias de Mathlib del proyecto, con un único hilo y advertencias elevadas a errores. Para reproducir en el entorno de Lake tras la integración, usar las órdenes siguientes desde la raíz con las dependencias instaladas.

~~~sh
LEAN_NUM_THREADS=1 lake build ArcLine
bash research/lean/compuerta.sh --serial
bash verificar.sh
~~~

El paso al límite, el relleno, la distribución de las semillas, los espacios de restos, (13) como afirmación matricial y (18)–(19) son pruebas escritas. La identidad para una recta en Lean **no** acredita por sí sola la ley del desplazamiento. No se formula una pretensión de haber formalizado el problema de los enteros ni la optimización por rango. La integración completa del proyecto y la revisión independiente se registran aparte.

### 7.1. Contrastes exactos

El [programa](verificar.py) usa Python 3.12.14, solo biblioteca estándar. En los dos modos la ejecución positiva da el mismo resultado. Ambos casos negativos deben devolver 10.

~~~sh
python3 research/packets/arcos_cuadraticos/verificar.py
python3 -O research/packets/arcos_cuadraticos/verificar.py
python3 research/packets/arcos_cuadraticos/verificar.py --self-test
python3 -O research/packets/arcos_cuadraticos/verificar.py --self-test
python3 tools/verification/packet_gate.py check --packet-dir research/packets/arcos_cuadraticos --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK (1, 0, 0, 0, 0, 1, 2, 1) 162 24 (6318, 351, 702, 1404) (468, (468, 156, 52)) (5616, (624, 52, 0)) 1188 133
VIOLATION: terna repetida 1298 (3, 1, 2, 0) (5, 0, 1, 2)
~~~

* Para extensiones de grados tres y siete se comprueba la irreducibilidad del módulo por división por todos los posibles factores mónicos hasta la mitad del grado. Con $q=3$, $[E:F]=7$ se eligen 27 parámetros, se eliminan exhaustivamente las relaciones y se contrastan 162 cocientes distintos de ternas ordenadas. El control adversario admite $\theta$ y $\theta+2$. El cambio de variable $t\mapsto t+1$ traduce la curva en una cantidad constante y vuelve a aparecer el mismo cociente. Con $q=5$ y extensión de grado tres se examina además un subconjunto propio de cuatro índices y un único parámetro.
* Para $q=3$, grado tres y un único parámetro se recorren los 6318 sitios de la miniatura, con 351 parejas y 702 ternas no ordenadas que tienen encuentro. El exceso es 1404. Para la misma miniatura se contrastan las dos formas y las tres leyes condicionales de §5.1 con dos dimensiones de proyección distintas. El número de identidades de la gráfica es 468 y 5616. Para cada diferencia y bloque representado se suma la correlación sobre todas las semillas permitidas y se comprueba como fracción exacta. La dimensión uno permite activar el caso de desplazamiento nulo determinista.
* Se comprueban 1188 ajustes de tamaños en (7) y (8) para $3\le k\le q$ y diez primos explícitos. Hay 133 sin omisión de activaciones. Se verifican el relleno, los huecos, el segundo momento y el exceso. Los ejemplos no acreditan el caso general.

### 7.2. Trazabilidad y relevo

Se consultaron las instrucciones de contribución y los registros correspondientes al alcance. Se usaron el [antecedente de ternas](../../../concentracion/ronda8/campoTernas.md), la [edición corregida del modelo](../rango_producto/corregido.md) y su [dictamen](../../reviews/lectura_matriz/informe.md), la [proyección y los lotes](../mezcla_planos/informe.md) y el [alcance sobre movimientos](../fases_por_pareja/alcance.md). Se reprodujeron los controles de estas tres fichas en los modos normal y optimizado, positivos y adversarios. La revisión de otros paquetes, del diario y de las rutas espectrales no relacionadas fue parcial. Los cambios de estado posteriores a la reserva no cambian el cuerpo de los informes usados. No hay servidor Git asociado al proyecto.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
85d0a87c0a0d9c2157c8207899c0f1aad6ab96b09650cce212130c2f427a2f2f  research/packets/rango_producto/alcance.md
a6d5d69f5da0d25699c3b3b88bbb14c0aef4bde68e9b2e133fc2ca5d9e5a1210  research/packets/rango_producto/corregido.md
adaec6bedd809ef83842d762359d3019987edc09f3cc5aafd2ecb699975b51cb  research/reviews/lectura_matriz/informe.md
cb322303081b68f3dc2f761a93f56712cf1e051573a254a7573a2f93a1546e70  research/packets/mezcla_planos/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
c1ff5fce3a4d08854eba74c42666b9667ca9e254d4ca2c821df5c4c526d7c162  research/packets/fases_por_pareja/alcance.md
e7b299c2be38abf6d2925387b3cc1dd9e117da5e0bc4cd8cfc09ad1de39dd387  ArcCounts.lean
2686590e7ea46a0fa7d7de4ec14e47f473b84b117c63a6215768c2eac5e4452e  ArcLine.lean
8f3b845c4db73a322ab23a37860c93079099b589dab8e4066d92bedfb79ccbbb  ArcModel.lean
3dc52433e3dc8647aa033221bdf53157cda4c3a91c1cf87721c589cfe060696c  ArcParameters.lean
2425ad5fe8aeea3244abab9d16fc9a7aa8e5e274e731d72159fa00785eceacaa  ArcRigidity.lean
f455d6b94d900a6b062c46d581a15e9365fb9e3249f52eee608d5b33b01195a1  research/packets/arcos_cuadraticos/verificar.py
~~~

El siguiente ensayo debe usar la persistencia de los aciertos comunes, que sí separa (19) de las clases de enteros. Las fichas B-304 y B-305 distinguen recorridos con multiplicadores independientes o comunes. Si se trabaja con el grado máximo, en particular hace falta una propiedad adicional que impida saturar (6). No se obtiene aquí un margen uniforme sobre el exceso real.
