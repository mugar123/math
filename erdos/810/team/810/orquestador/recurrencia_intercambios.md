# Una máscara común a las potencias del intercambio doble

28 de diciembre de 2026. Argumento candidato para Erdős 810. El operador doble y la estimación por dos Cauchy proceden de [los caminos de intercambios simultáneos](../../../notes/two-swap-paths.md). El objetivo es aislar la dificultad para las tablas arbitrarias. Se permite una ley cualquiera de inyecciones parciales y una selección de marcas sin restricciones de definibilidad.

## La conclusión necesaria

Sean $X,Y$ de tamaño $n$, $V=X\times Y$. Un índice aleatorio $z$ con ley finita determina una inyección parcial $p_z:X\to Y$ y un subconjunto $D_z$ de su dominio. Escribamos $d_z=1_{D_z}$. Supongamos
$$
   \mathbb E_z |D_z|/n\ge\delta>0,\qquad
   \Pr_z[x\in D_z,\ p_z x=y]\le C/n                              \tag{1}
$$
para todo $(x,y)$, con $C\ge1$ fijo. Sea $A:V\to\{0,1\}$ la máscara de las marcas, igual a uno en todas las posiciones marcadas. Puede incluir otras posiciones. Definimos
$$
   \Lambda(B,H)=\mathbb E_{z,x,u}
       d_z(x)d_z(u) B(x,p_z u)H(u,p_z x),
$$
con valor cero cuando falte una imagen. Las variables de filas y columnas son uniformes independientes. Si los emparejamientos son clases de colores de un tablero propio y todos los rectángulos completos son arcoíris, se tiene $\Lambda(A,A)\le1/n$ para la máscara del tablero.

**Proposición.** Si a lo largo de una sucesión con $n\to\infty$ se verifica (1) y $\Lambda(A,A)=o(1)$, en una subsucesión existen un $a>0$ fijo y máscaras reales $B=B_n$ con
$$
     |B|\le1,\qquad \|B\|_\square=o(1),\qquad \Lambda(B,B)\le-a .     \tag{2}
$$
Aquí $\|B\|_\square=\sup_{|f|,|g|\le1}|\mathbb E_{x,y}B(x,y)f(x)g(y)|$. Se puede tomar $B=A-W$, donde $0\le W\le1$ es aproximable en $L^2$ a cualquier precisión fija por matrices constantes en cada bloque de una partición de las filas de tamaño acotado. Las cotas de los tamaños y $a$ pueden depender de la subsucesión.

Definimos el intercambio parcial $R_z(x,y)=(p_z^{-1}y,p_zx)$ y prolongamos por cero al actuar sobre funciones. Sea $T=\mathbb E_z(R_z\otimes R_z)$ sobre $V^2$, construido con todo $p_z$, incluso sobre las filas sin marcar. Para
$$
    F_B((x,y),(x',y'))=B(x,y)B(x,y')B(x',y)B(x',y')
$$
la **misma** máscara de (2) cumple para todo entero $l\ge1$
$$
           \langle F_B,T^{2l}F_B\rangle\ \ge\ a^{8l}.              \tag{3}
$$
Todas las normas e integrales usan medidas uniformes de probabilidad fuera de la variable $z$. Si $L_D$ es el promedio de intercambios simples con $p_z$ restringida a $D_z$, también $\langle B,L_D B\rangle\le-a$ y $\langle B,L_D^{2l}B\rangle\ge a^{2l}$.

La proposición no exige que los caminos se dispersen. Más abajo se da un criterio que excluye (3) bajo una condición verificable sobre los caminos, sin geometría de los alfabetos.

## Demostración de la extracción

Para una partición $\mathcal P$ de $X$ escribamos $A_{\mathcal P}(x,y)=|I|^{-1}\sum_{u\in I}A(u,y)$ cuando $x\in I\in\mathcal P$. Construimos particiones encajadas $\mathcal P_j$, con número de partes acotado sólo en función de $j$, tales que
$$
          \|A-A_{\mathcal P_j}\|_\square\le 1/j .
$$
En cada fallo del test, uno de los multiplicadores extremos en las filas puede tomarse de valores $\pm1$ por linealidad. Refínese por sus signos. La proyección gana más de $1/j^2$ en energía cuadrática por Cauchy, ya que el producto de los dos multiplicadores queda medible en la nueva proyección. Para cada $j$ se parte de la partición anterior y la energía no supera uno.

Pasando a una subsucesión se puede suponer que todas las energías $\|A_{\mathcal P_j}\|_2^2$ tienen límites $e_j$, crecientes en sentido amplio, con supremo $e$. Elegimos $j(n)\to\infty$ bastante despacio para que $W=A_{\mathcal P_{j(n)}}$ tenga energía tendente a $e$. Entonces $B=A-W$ tiene norma de corte tendente a cero y, para cada $j$ fijo,
$$
            \|W-A_{\mathcal P_j}\|_2^2\longrightarrow e-e_j .        \tag{4}
$$
La desigualdad $|\Lambda(B,H)|\le\|H\|_1$ para $|B|\le1$ se sigue de la inyectividad. Si $H=A_{\mathcal P_j}$, para cada $z$ se separan las partes de $u$ y se cambia a $y=p_z u$. Cada sumando es una prueba de corte de $B$ con un factor en $x$ y otro en $y$. Por tanto
$$
    |\Lambda(B,W)|\le |\mathcal P_j|\|B\|_\square+\|W-A_{\mathcal P_j}\|_2=o(1)
$$
en el sentido de tomar primero el límite superior en $n$ y luego $j\to\infty$. Por simetría también se anula la correlación inversa.

Falta una cota positiva para $\Lambda(W,W)$. Para una partición fija en la sucesión, $\mathcal P=\mathcal P_j$ con $|\mathcal P|\le k$, consideremos
$$
     \Psi(B,H)=\mathbb E_z\frac1n\sum_{I\in\mathcal P}\frac1{|I|}
           \sum_{x,u\in I}d_z(x)d_z(u)B(x,p_z u)H(u,p_z x).
$$
Por dos aplicaciones de Cauchy, $\Psi(1,1)\ge\delta^2$. El peso con que se prueba una celda cualquiera $(x,y)$ en el primer argumento de $\Psi$, para $|H|\le1$, es a lo sumo
$$
    \frac1{n|I|}\sum_{u\in I}\Pr_z[u\in D_z,\ p_z u=y]\le C/n^2.
$$
Esta cota **no depende de $k$**. Si $A_{\mathcal P}(x,p_z u)<t$ y $x,u\in I$, lo mismo se cumple en la marca $(u,p_z u)$. La fracción de marcas de este tipo en $\Psi$ es a lo sumo
$$
   \mathbb E_z\frac1n\sum_{u\in D_z}1_{A_{\mathcal P}(u,p_z u)<t}
       \le C\mathbb E_{u,y} A(u,y)1_{A_{\mathcal P}(u,y)<t}
       \le Ct ,
$$
usando (1) y el promedio por bloques. En consecuencia
$$
   \Psi(A_{\mathcal P},A_{\mathcal P})\ge b=t^2(\delta^2-2Ct)>0,
        \qquad t=\delta^2/(4C).
$$
Por (4) podemos fijar $j$ tan grande que $2C\|W-A_{\mathcal P_j}\|_2\le b/2$ para $n$ grande, y obtenemos $\Psi(W,W)\ge b/2$. Las partes de tamaño menor que $\alpha n$ aportan a lo sumo $k\alpha$ a este promedio. Tomando $\alpha=b/(4k)$, en las demás partes se puede retirar la ponderación y deducir
$$
             \Lambda(W,W)\ge \alpha b/4 .
$$
Como $\Lambda(A,A)=o(1)$ y los dos términos mixtos son $o(1)$, se obtiene (2), por ejemplo con $a=\alpha b/8$. La elección de $j$ se hizo antes de necesitar $\alpha$.

## El paso a dos intercambios

Para cada $z$ se elimina $d_z(x)d_z(u)$ mediante dos aplicaciones de Cauchy en $x,u$ sobre la función $B(x,p_z u)B(u,p_z x)$, con el dominio de $p_z$ impuesto en ambas variables. Se obtiene la media de los productos en las cuatro combinaciones de $x,x'$ con $u,u'$. Al cambiar $y=p_z u$, $y'=p_z u'$ y aplicar Jensen en $z$ resulta
$$
    |\Lambda(B,B)|^4\le \langle F_B,T F_B\rangle\le \|T F_B\|_2.
$$
Esto usa las imágenes de $p_z$, sin extenderlas artificialmente a biyecciones. Puesto que $T$ es autoadjunto y $\|F_B\|_2\le1$, Hölder en la medida espectral da (3). La estimación simple para $L_D$ se obtiene del mismo modo a partir de $\langle B,L_D B\rangle=\Lambda(B,B)$.

## Un criterio de recurrencia sin geometría

Escribimos $k(x,y,w)$ para el núcleo de $T^{2l}$ relativo a la medida de probabilidad uniforme, con $w=(x',y',v,v')$, $v,v'\in V$. Así
$$
    k(x,y,w)=n^4\Pr[\text{la palabra de }2l\text{ intercambios lleva }
              ((x,y),(x',y'))\text{ a }(v,v')] .
$$
Se usan índices independientes con la ley inicial. Un paso indefinido invalida la palabra.

Para una función $r(x,y,w)$ sea
$$
   \|r\|_{\triangle}=\sup_{|b|,|g|,|h|\le1}
      |\mathbb E_{x,y,w} r(x,y,w)b(x,y)g(x,w)h(y,w)|.
$$
Esta cantidad está acotada por $\|r\|_1$ y por la norma de caja en tres variables, por tres aplicaciones de Cauchy. Supongamos que para algún $l$ fijo y cada $\epsilon>0$ existe $M$ independiente de $n$ tal que, para $n$ grande,
$$
    k(x,y,w)=\sum_{j=1}^M g_j(x,w) h_j(y,w)+r(x,y,w),\qquad
    |g_j|,|h_j|\le M,\qquad \|r\|_{\triangle}\le\epsilon .            \tag{5}
$$
Entonces para **toda** elección de marcas que satisfaga (1), $\Lambda(A,A)$ está acotado inferiormente por una constante positiva para $n$ suficientemente grande en la sucesión. En efecto, en caso contrario se toma una subsucesión con $\Lambda(A,A)\to0$. El integrando de (3) es $k$ por
$$
        B(x,y)\cdot [ B(x,y') B(x',y') F_B(v,v') ]\cdot B(x',y).
$$
Cada término separado de (5) aporta a lo sumo $M^2\|B\|_\square$ en valor absoluto, fijando $w$. El error aporta a lo sumo $\epsilon$. Esto contradice (3) al tomar $\epsilon<a^{8l}$.

Por ejemplo, (5) vale si los enlaces $k_w(x,y)=k(x,y,w)$ son uniformemente acotados y la energía de su cola singular tras los primeros $m$ valores se hace pequeña en promedio sobre $w$ al crecer $m$, uniformemente para $n$ grande. En efecto se pueden retener sólo los valores singulares por encima de un umbral fijo pequeño en $L^2$ de probabilidad. El número de valores retenidos es acotado por la norma de Hilbert-Schmidt. Las funciones singulares de norma uno asociadas a un valor $s>0$ tienen cota puntual $\|k\|_\infty/s$ por la propia ecuación singular. La cola de los $m$ primeros valores perdidos cuesta a lo sumo $m$ por el cuadrado del umbral en energía.

## Una prueba por momentos de los enlaces

Para separar la hipótesis de (5) del mero número de caminos supongamos por ahora
$$
          0\le K(x,y,w)\le C_0,\quad C_0\ge1,\qquad \|k-K\|_1=o(1) . \tag{6}
$$
Se puede tomar $K=\min(k,C_0)$ cuando los caminos excepcionales en la [hipótesis de dispersión](../../../notes/two-swap-paths.md) tienen masa tendente a cero para longitud $2l$. Para cada $w$ veamos $K_w$ como operador de $L^2(Y)$ a $L^2(X)$ con las medidas de probabilidad y formemos los núcleos
$$
       U_{m,w}=K_w (1-K_w^*K_w/C_0^2)^m,\qquad m\ge1 .
$$
En cada enlace
$$
      \|U_{m,w}\|_\square\le\|U_{m,w}\|_{\rm op}\le C_0/\sqrt{2m+1}
$$
por la cota escalar para $s(1-s^2/C_0^2)^m$. Para $m$ fijo, la diferencia $K_w-U_{m,w}$ es una combinación finita de términos $K_w(K_w^*K_w)^j$ con $j\ge1$. Cada uno es un promedio de productos de $2j+1$ factores $K_w$ a lo largo de un camino entre $x$ e $y$ con vértices interiores independientes. Fijados dichos vértices y $w$, se separa en un factor de $x$ y otro de $y$, con producto de cotas a lo sumo $C_0^{2j+1}$.

Si se dan (1) y $\Lambda(A,A)=o(1)$, en la subsucesión anterior para **todo** $m$ fijo se tiene por (3)
$$
    \liminf_n \mathbb E_{w,w'}
        \|U_{m,w}\,U_{m,w'}\|_\square\ \ge\ a^{16l}.                 \tag{7}
$$
El producto en (7) es puntual y $w,w'$ son independientes. En efecto al sustituir $k$ por $U_m$ en (3) se pierde a lo sumo $o(1)+C_0(2^m-1)\|B\|_\square$. Para eliminar el factor $B(x,y)$ aplicamos Cauchy en $x,y$ y expandimos el cuadrado de la media en $w$. Los otros multiplicadores se separan por $x,y$ para cada pareja $w,w'$, dando (7).

En particular, el criterio
$$
      \liminf_{m\to\infty}\limsup_{n\to\infty}
                \mathbb E_{w,w'}\|U_{m,w}U_{m,w'}\|_\square=0          \tag{8}
$$
junto con (6) excluye selecciones densas con $o(1)$ infracciones normalizadas. Basta incluso comprobar que el doble límite de la media de la cuarta potencia de la norma de Schatten $4$ del núcleo puntual en (8) es cero, por dominación y Hölder. Esta última media es la octava potencia de la norma de caja tridimensional de $U_m$. Para $K=k$ uniformemente acotado, cada uno de estos momentos es un polinomio en recuentos normalizados de configuraciones de caminos de longitud fija para cada $l,m$.

Queda abierto descartar la persistencia de (7) en el caso arcoíris exacto. Una cota de dispersión como (6) sola no prueba (8) mediante estimaciones generales para núcleos. Si todos los enlaces fueran la misma matriz binaria de signos cuasialeatorios trasladada a $[0,1]$, la parte de signos subsistiría para todo $m$ fijo tras retirar la componente constante. Su producto consigo misma tendría media positiva. Este ejemplo abstracto no afirma que esos enlaces sean núcleos de caminos de una tabla.

## Comprobación finita

Con Python 3, `python3 -B verifica_intercambios.py` reproduce la [salida racional](verifica_intercambios.out). El [programa](verifica_intercambios.py) enumera todos los caminos para dos leyes de orden tres, una de ellas con mapas parciales y gráficos solapados. Comprueba las dos aplicaciones de Cauchy, las potencias pares de longitud dos y cuatro, el error del filtro y el producto puntual de enlaces para $m=1,2$. Los valores de las dos últimas columnas están normalizados por $C_0$ y $C_0^2$ respectivamente. Se trata de comprobaciones de las identidades y desigualdades finitas, independientes de la extracción de subsucesiones.
