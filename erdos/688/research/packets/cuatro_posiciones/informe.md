# B-355 · Cuatro posiciones distintas en una fila

Codex, producción `cuatro_posiciones`, lote 257, 28 de diciembre de 2026 UTC. Base `70353a5e2da5198a0eebf759e484f8c6bdd8e2d5`, copia `ac7a56be30b236c4bec604d8f030e42d49816c45` de `r20/cuatro_posiciones`. Estado, prioridad y catálogo 153/15/319.

**Ensayo y falsación.** En las clases verdaderas del #688 con los parámetros de [B-350](../filas_compartidas/informe.md), quiero controlar uniformemente la cuenta de cuatro sitios de (L2) para algún umbral fijo, o para primeras marcas elegidas de modo que subsista (L1) con masa fija. Bastaría para una ganancia constante en el exponente. Empiezo por la diagonal de llegadas, luego uso la ecuación de los cuatro desplazamientos. Pruebo si los cupos y una selección común en cada raíz permiten pasar de la unicidad del divisor a un segundo momento sumable. El caso adverso que busco es un agrupamiento de muchas consultas por los mismos auxiliares. Pararé con un margen, una nueva restricción necesaria que elimine una hipótesis crucial o un fallo demostrado y cuantificado en los enteros.

## 1. Resultado y alcance

La reconstrucción de [(L1)–(L3)](../../reviews/lectura_compartidas350/informe.md) es favorable. Uso una sola pasada en orden creciente, con los mismos testigos en los dos extremos de cada camino. Distingo tres resultados nuevos.

* **Selección.** Una sucesión con $\mathcal U\to0$ ha de conservar la divergencia de (L3) aun después de podas decididas viendo la configuración. Se pueden retirar $O(M_p/r)$ etiquetas arbitrarias por auxiliar y **otras tantas por cada salida**, incluso distintas para cada una. Se admite además una prueba en el producto $pr$ de rango común hasta $O(n^{0.254122})$, descrita en §4. La prueba puede cambiar en cada salida. Para las llegadas cabe incluso rango $O(n^{0.140221})$ por etiqueta inicial, y con la regla de §4.4, $O(n^{0.026320})$ por par de etiquetas iniciales. La cota es simultánea.
* **Cota superior parcial en el dominio exacto.** Aun para $Z=1$, en cualquier familia admisible cuesta $o(1)$ **toda la parte de la cuenta que toca una progresión con alguna posición en una familia de hasta $n^{0.140}$ curvas de grado $\le18$**. Las coordenadas son el producto $pr$ y el entero de la posición. Se permiten coeficientes racionales arbitrarios y elección posterior de las curvas. Basta que uno de los dos auxiliares esté así cubierto. También valen hasta $n^{0.026}$ curvas **distintas por cada etiqueta inicial**. En la selección del punto anterior se pueden suprimir por completo las progresiones cubiertas hasta con $O(n^{0.254122}/\log n)$ curvas de cualquier grado fijo. Una masa fija de progresiones cubiertas en este segundo rango daría por sí sola la ganancia constante.
* **Impedimento en una extensión precisa.** El intento de usar solo desplazamientos, cupos, sitios distintos y separación, relajando el corte inferior de (28), falla en las clases verdaderas. Al bajar ese corte a cualquier constante menor que $\frac12\log(b/a)$ aparecen asignaciones con masa fija disponible en que **toda** selección de masa fija da cuenta $\gg n^{0.0694124}$, aun tomando solo segundas marcas de la selección y permitiendo vetos por consulta. No hay centros de grado alto. Estas progresiones caen en el sector de rectas del segundo punto y *todas* desaparecen con el corte original.

No he acotado la parte restante de (L2) para (28), ni obtenido el margen incondicional del #688. La distinción entre el corte original y el relajado es esencial en lo demostrado.

### 1.1. Escalas y cobro

Trabajo con una única clase verdadera por primo, completa en $[1,n]$ y común a todas las filas. Escribo $s_I=\sum_{q\in I}1/q$. Uso las bandas de B-350 §§1–2,
$$
\begin{gathered}
u=0.3679,\quad v=0.3682,\quad a=0.583,\quad b=0.590,\qquad
P=(n^u,n^v]\cap\mathbb P,\\
M_p=|L_p|=n/p+O(1),\qquad F_p=(M_p^a,M_p^b]\cap\mathbb P,\\
\ell=a(1-v)=0.3683394,\qquad h=b(1-u)=0.372939,\qquad
R_0=(n^\ell/2,2n^h]\cap\mathbb P .
\end{gathered}
$$
$L_p$ es la clase de $p\in P$. Para $q\in R_0$ denoto por $X_q$ la clase de origen $z_q$. Eventualmente $F_p\subset R_0$ y $\min R_0>\max P$. Por Mertens para primos,
$$
s_{R_0}=\tau+o(1),\quad \tau=\log(h/\ell)<0.0125,\quad
s_{F_p}=s_0+o(1),\quad s_0=\log(b/a),\qquad
T=\sum_p s_{F_p}/p\to T_*=s_0\log(v/u)>0 .
$$
Entiendo $p\in P$ en estas sumas. Los errores en $p$ son uniformes. La cantidad que interesa es
$$
\mathcal U=\frac1n\sum_p\left|L_p\cap\bigcup_{q\in F_p} X_q\right|.
$$
En cualquier corte fijo $c<u$ los sitios contados ya estaban cubiertos cuando se incorporó $p$ en orden decreciente. Hay un cargo de pérdida por cada nueva incidencia de ese tipo, aunque se repita un entero para varios $p$. Así $\mathcal U\le W/n$ en [la fórmula de huecos](../../../docs/research/bottleneck-brief.md). Al sustraer del total de incidencias las pérdidas, los redondeos cuestan $O(\pi(n))=o(n)$ y queda proporción de huecos $1+\log c+W/n+o(1)$. Si se fuerza $\mathcal U\ge d>0$ para toda asignación eventualmente, tomando $c=\exp(-1-d/2)<1/e<u$ quedan al menos $(d/2-o(1))n$ huecos. Por monotonía, $\limsup\varepsilon_n\le c$, sin exigir que se alcance un supremo.

### 1.2. Progresiones y marcas

Para $e=(p,r)$, $r\in F_p$, sea $N_e=pr$, $1\le z_e\le N_e$ el primer entero de $L_p\cap X_r$ y $K_e=M_p/r$ (el $K_e^*$ de B-350). Para una consulta $p,q$, $q\in F_p$, pongo $\Lambda=\Lambda_{pq}=M_p/q$. Tendré a mano
$$
\begin{gathered}
 n^{\kappa_-}\ll K_e,\Lambda\ll n^{\kappa_+},\qquad
 \kappa_-=(1-b)(1-v)=0.259038,\quad
 \kappa_+=1-u-\ell=0.2637606,\\
 \gamma=(2b-1)(1-u)=0.113778,\quad
 \rho=1-2h=0.254122,\quad \xi=\rho-\gamma=0.140344,\\
 \frac1n\sum_e K_e=\frac1n\sum_{p,q}\Lambda_{pq}=T+o(1).
\end{gathered}
$$
Aquí $\rho$ es local a este informe. Las etiquetas distintas compartidas por dos enteros distintos suman a lo sumo dos en número, pues sus primos dividen la diferencia y $3u>1$.

Sea $H$ el conjunto de enteros con más de $n^{0.190}$ etiquetas de $R_0$. Solo cuento
$$
 \mathcal T_e=\{(q,t):q\in F_p\setminus\{r\},\ t\in\mathbb Z_{\ge0},
 \quad z_e+tN_e\in [1,n]\cap X_q\setminus H\},\qquad m_e=|\mathcal T_e|.
$$
Hay a lo sumo una marca por $q$ en $\mathcal T_e$. Para $Z\ge1$ fijo rigen los cortes
$$
                  ZK_e<m_e\le C_2 B .                              \tag{28}
$$
En el bloque diádico $P_1<p\le2P_1$, $R_1<r\le2R_1$, se usa $K=\lceil n/(P_1R_1)\rceil$, $B^2=C_1 K(n/P_1)^b/\log n$ y las constantes fijas de B-350 §3. La longitud real de la progresión es $K_e+O(1)$ con error menor que uno.

Una selección $S_e\subset\mathcal T_e$ está vacía fuera de (28). Para cada $p,q$ se señalan en total a lo sumo $\lfloor\epsilon \Lambda\rfloor$ marcas de $q$, $\epsilon=1/16$, con sitios $x_r$ distintos. Es **un** cupo al sumar sobre todos los $r$. Un camino parte de una de estas marcas y llega a una marca $(s,t')\in\mathcal T_e$ en $y=z_e+t'N_e$, con
$$
 |t'-t|>h_*,\qquad h_*=\lfloor(\lfloor n^\omega\rfloor-1)/2\rfloor,
 \qquad\omega=(2-3b)(1-v)=0.145314 .
$$
Su peso es $1/K_e$. Por unicidad de la marca inicial, $s\ne q$ y $y\notin X_q$.

## 2. Reconstrucción de la diagonal y de (L2)

Para la selección fijada admito cualquier subconjunto de sus caminos. La flexibilidad será útil al podar. En cada consulta $p,q$ pongo $M=M_p$ y denoto por $a_{ys}$ la suma de pesos de los caminos retenidos que llegan a $(y,s)$. Escribo
$$
\begin{aligned}
 P_{pq}&=\sum_{y,s}a_{ys},& \sigma_{pq}&=s_{F_p\setminus\{q\}},\\
 C_{pq}&=\sigma_{pq}\sum_{s\in F_p\setminus\{q\}}s
                  \sum_{y\ne y'} a_{ys}a_{y's},&
 D&=\frac1n\sum_{p,q}P_{pq},\qquad
 E=\frac1n\sum_{p,q}\frac{C_{pq}}{\Lambda_{pq}} .
\end{aligned}
$$
Los pares son ordenados. En la familia sin podas, los máximos respectivos son $\mathcal D_n^\circ(Z),\mathcal E_n(Z)$ del anexo. Separar la diagonal tras Cauchy con pesos $1/s$ da
$$
 P_{pq}^2\le C_{pq}+\sigma_{pq}\sum_s s\sum_y a_{ys}^2 .
$$
Sea $k\le\epsilon\Lambda$ el número de auxiliares iniciales de la consulta y $b_y$ el número de ellos con $y\in X_r$, $|y-x_r|>h_*pr$, para $y\in L_p\setminus H$. Esta cuenta incluye las opciones suprimidas. Si $b_y\le M^{0.22}$, entonces $a_{ys}\le M^{0.22+b-1}$. La parte correspondiente de la diagonal cuesta a lo sumo $M^{0.40}P_{pq}\le M^{-0.01}\Lambda P_{pq}$, ya que $\sigma_{pq}\le1$ eventualmente y $\Lambda\ge M^{0.41}$.

Para los otros $j$ sitios sea $d=\sum b_y$ en ese nivel. Si $k>0$, contar por auxiliar el cuadrado de su número de apariciones da
$$
 d^2/k\le d+j(j-1)\le d+d^2M^{-0.44}.
$$
En efecto, dos sitios comparten ya $p$ y a lo sumo un auxiliar. Como $k\le M^{1-a}=M^{0.417}$ se obtiene $d\le2k$ eventualmente, también si $k=0$. El grado $D_y$ en $F_p$ cumple $b_y\le D_y\le n^{0.190}$. Esta segunda parte cuesta
$$
 \le M^{3b-2}\sum_{b_y>M^{0.22}} D_y b_y^2
 \le 2 M^{-0.23}n^{0.380} k
 \ll n^{-0.024352}\Lambda^2 ,
$$
usando $0.64(1-v)-0.380=0.024352$. Sumo tras dividir por $\Lambda$ y aplico otra vez Cauchy. Resulta
$$
          D^2\le(T_*+o(1))\big(E+o(1)(1+D)\big).                    \tag{1}
$$
Vale para el mismo conjunto de caminos en los dos lados. Maximizar $D$ sin podas y después mayorar el $E$ asociado por su máximo prueba (L2).

En $C_{pq}$ las dos llegadas distintas comparten $p,s$. No pueden compartir auxiliar. Se tienen cinco primos distintos $p,q,r,r',s$, dos salidas distintas en $X_q$ y dos llegadas distintas fuera de $X_q$. Con $x=x_r$, $x'=x_{r'}$, se obtiene
$$
 x'-x=ipq,\quad y'-y=jps,\quad y-x=dpr,\quad y'-x'=d'pr',
 \qquad js=iq+d'r'-dr,\quad ij\ne0,\quad |d|,|d'|>h_* .           \tag{2}
$$
Para $y,y'$ fijados solo cabe un $s$. Esto no controla cuántas parejas $(y,y')$ sirven para distintas salidas de la misma consulta. En §7 doy una prueba cuantitativa del problema que surge si se omite la densidad de (28).

## 3. Una selección creciente para (L1) y (L3)

En cada $p$ recorro $F_p$ de menor a mayor una sola vez. Compro $r$ si la parte de $L_p\cap X_r$ cubierta por los comprados anteriores tiene a lo sumo $\epsilon K_e$ sitios. Llamo $C_p$ al conjunto comprado. Cada adquisición añade al menos $(1-\epsilon)K_e-1\ge K_e/2$ sitios nuevos. Luego
$$
                     \sum_{p,\ r\in C_p} K_e\le2n\mathcal U.         \tag{3}
$$
Cuando se rechaza $q$ hay ya más de $\epsilon\Lambda$ sitios suyos cubiertos. Tomo exactamente $\lfloor\epsilon\Lambda\rfloor$ de esos sitios con un testigo anterior por sitio, por ejemplo los primeros sitios y el menor testigo disponible en cada uno. Los testigos son distintos por $prq>n$ y cumplen $r<q$. No se vuelve a comprar un rechazado, pues la cobertura solo aumenta.

Excluyo consultas que tocan $H$. Para recordar el coste de B-350 §2.2, si $D_H$ es la suma de grados en $H$, entonces $D_H^2/|R_0|\le D_H+2|H|^2$. De $|H|\le n^{-0.190} D_H$ resulta $D_H\le2|R_0|$ y $|H|\ll n^{0.182939}$. Las filas que tocan dos de esos sitios cuestan $O(|H|^2 n^{-u})=o(1)$ en masa recíproca. En una fila que toca uno solo, las clases de $F_p$ por ese sitio son disjuntas fuera de él. Sumar sus longitudes y pagar $O(|F_p|)$ de redondeos por fila da en conjunto a lo sumo $n\mathcal U+o(n)$ en suma de $\Lambda$ para las consultas que tocan $H$. El coste de excluir compras es $\le2n\mathcal U$ por (3). Los pisos cuestan $O(n^{v+h})=o(n)$.

Descarto las marcas fuera de (28). La cola alta de B-350 (9) resta $O(n^{0.95478705}/(\log n)^{3/2})=o(n)$ marcas entre todos los bloques, con $w_q=z_q$ verdaderos. La baja cuesta a lo sumo $2Zn\mathcal U$ por (3). En lo que queda, $S_e$, defino $b_e$ como el mínimo de primeras marcas restantes al borrar un intervalo de $\lfloor n^\omega\rfloor$ índices consecutivos $t$ de esa progresión. Se permite recortarlo en los bordes. Por B-350 §6.5 (26)–(27), con una ventana por pareja y multiplicador uno, $\sum_e(|S_e|-b_e)=o(n)$. En detalle, las partes pesadas de la partición regular cuestan $O((\log n)^2 n^{0.8958261})$. En las otras se pagan a lo sumo dos partes por auxiliar, $O(K_e/\sqrt{\log n})$ marcas. Se cobra antes de mirar qué primeras marcas se señalaron. Por tanto
$$
  \frac1n\sum_e b_e\ \ge\
 A_n=\big(\epsilon T-(3\epsilon+2Z)\mathcal U-o(1)\big)_+.           \tag{4}
$$
Los errores restados se pueden tomar no negativos.

Me quedo ahora **solo con segundas marcas de $S_e$**. Cada primera marca tiene al menos $b_e$ de ellas fuera del intervalo centrado de radio $h_*$. La peor ventana de cada $e$ ya se pagó una vez en (4). Por Cauchy y (3),
$$
       n^2 A_n^2\le\left(\sum_e b_e\right)^2
            \le 2n\mathcal U\sum_e b_e^2/K_e
            \le 2n^2\mathcal U D.                                   \tag{5}
$$
Esto da (L1) por monotonía. En una sucesión con $\mathcal U\to0$, para cada $Z\ge1$ fijo, $D\to\infty$ y, al dividir (1) por $D^2$,
$$
       \liminf \mathcal U^2 E\ \ge\ \epsilon^4T_*^3/4 .              \tag{6}
$$
Se obtiene (L3) incluso para la familia de caminos recién fijada. En particular, una cota $E=O(1)$ en esta elección para un solo $Z$ fijo impediría toda sucesión con $\mathcal U\to0$. Si no hubiese $d>0$ eventual, tomando sucesivamente $n$ mayores con $\mathcal U<1/j$ se produciría tal sucesión. Esto verifica los cuantificadores del cobro en §1.1.

## 4. Podas que conservan la divergencia

### 4.1. Una prueba simultánea en los productos

Una prueba es una tabla $f(s,a)$ con valores en $[0,1]$, donde $s\in R_0$, $a\in\mathbb Z/s\mathbb Z$. En una progresión $e$ señala la marca de etiqueta $s$ si $f(s,N_e\bmod s)=1$. Uso
$$
 \bar f_s=\frac1s\sum_a f(s,a),\qquad \mu(f)=\sum_s\bar f_s,\qquad
 f^0(s,a)=f(s,a)-\bar f_s.
$$
Para una colección arbitraria de tablas, el rango $R$ es la dimensión real del espacio común $V$ generado por las filas $f^0$. Puede haber muchas más filas que el rango. El peso de la columna $(s,a)$ en el producto escalar es $1/s$. Sean
$$
 v_X(s,a)=s\,1_{a=X\bmod s}-1,\qquad
 \Delta_e=\|\operatorname{proj}_V v_{N_e}\|.
$$
Entonces
$$
 \begin{split}
 \#\{\text{marcas de }\mathcal T_e\text{ señaladas por }f\}
    &\le \mu(f)+\sqrt{\mu(f)}\,\Delta_e,\\
                 \sum_e\Delta_e^2&\ll R n^{2h}.                     \tag{7}
 \end{split}
$$
La primera desigualdad usa la unicidad por etiqueta, $\sum_s f(s,N_e)=\mu(f)+\langle f^0,v_{N_e}\rangle$ y $\|f^0\|^2\le\mu(f)$.

Para la segunda, tomo un vector unitario de una base ortonormal de $V$. Su producto con $v_X$ es una suma de exponenciales de frecuencias $j/s$ con $1\le j<s$, cuyos coeficientes tienen suma de cuadrados de módulos uno por Parseval en cada $s$. Estas frecuencias tienen separación circular $\delta\ge1/(4n^{2h})$. Los productos $N_e$ son todos distintos por factorización única y la separación de las bandas. Están entre uno y $N=\lceil 2n^{v+h}\rceil$.

Doy el paso de criba para conservar el exponente límite sin perder un logaritmo. Para $G(t)=\sum_{1\le X\le N} c_X \exp(2\pi iXt)$, en el arco $I$ centrado en una frecuencia $\theta$ y de longitud $\delta$,
$$
 |G(\theta)|^2\le\delta^{-1}\int_I |G|^2+\int_I\big|(|G|^2)'\big|.
$$
Sumando sobre arcos disjuntos, la segunda integral total es $\le 2\|G\|_2\|G'\|_2\le4\pi N\sum_X|c_X|^2$. Así la norma al cuadrado de la matriz de evaluación es $\le\delta^{-1}+4\pi N\ll n^{2h}$. Su adjunta tiene igual norma. Aplicada al vector de coeficientes anterior da $\ll n^{2h}$ al sumar los cuadrados en todos los $X$. Restringir a los $N_e$ y sumar en la base prueba (7). No hay condición de independencia ni de elección previa de $V$.

### 4.2. Una prueba por salida, sin pagar el número de salidas

Sobre $S_e$ de §3 se puede hacer lo siguiente con constantes fijas $A,C$.

1. En cada $e$ se retiran las primeras marcas señaladas por una prueba $f_{e,*}$.
2. En cada primera marca restante de $e$ se elige otra prueba $f_{e,q}$ para retirar segundas marcas. Estas deben pertenecer ya a las primeras restantes y cumplir la separación. La prueba es una tabla para toda la salida, evaluada en las etiquetas de sus posibles llegadas.

Cada tabla de $e$ cumple $\mu(f)\le A K_e$. **Todas juntas** tienen rango centrado $R\le Cn^\rho$, sin renovar el rango por fila, bloque ni consulta. Se pueden elegir tras ver los datos. Una lista arbitraria de hasta $A K_e$ etiquetas da una tabla constante en $a$, de rango centrado cero. En particular, como $r<q$, caben $O(\Lambda_{pq})$ vetos distintos por cada salida de la consulta. También se permiten decisiones dependientes del producto por medio de las tablas de rango positivo.

Por (7), cualquier prueba de $e$ retira como mucho
$$
 u_e=A K_e+\sqrt{A K_e}\,\Delta_e,\qquad
 \frac1n\sum_{p,\ r\in C_p}u_e
        \le2A\mathcal U+O\big(\sqrt{AC\mathcal U}\big).              \tag{8}
$$
La suma usa Cauchy, (3) y $\rho+2h=1$. Toda primera marca superviviente tiene al menos $b'_e=(b_e-2u_e)_+$ llegadas permitidas. Hay al menos $b'_e$ primeras supervivientes en $e$. Se resta una vez el peor coste de la prueba de llegada al grado mínimo de las salidas. En ningún paso se suma ese coste sobre las salidas. Sustituir $b_e$ por $b'_e$ en (5) prueba la misma desigualdad con $A_n$ reemplazado por
$$
 \big(A_n-4A\mathcal U-O(\sqrt{AC\mathcal U})\big)_+ .
$$
En particular, si $\mathcal U\to0$, quedan al menos $(\epsilon T_*-o(1))n$ primeras marcas y sigue valiendo (6) **para todo este conjunto de podas**. Basta por ello encontrar una elección de tales podas que deje $E$ acotado. Ni la elección ni el control de $E$ tienen que funcionar para otros conjuntos de primeras marcas.

### 4.3. Ganar un factor $n^{\kappa_-}$ al distinguir la etiqueta inicial

Para las **segundas** marcas se puede ampliar el rango. Para cada $q\in R_0$ tomo un espacio propio $V_q$ de pruebas centradas en las columnas $(s,a)$, de dimensión $R_q$. Cada salida por $e$ con etiqueta $q$ puede usar una prueba distinta de media $\le A K_e$ con parte centrada en $V_q$. La puedo aplicar además de las podas anteriores. Ahora basta
$$
           \sum_{q\in R_0}R_q\le C n^{\rho+\kappa_-}
                              = C n^{0.513160}.                     \tag{8a}
$$
Por ejemplo cabe rango $O(n^{0.140221})$ **por etiqueta inicial**. Los espacios de etiquetas distintas son independientes en la elección. La condición de rango en cada uno incluye todas las filas $p$ y todos los testigos de ese $q$.

En efecto, sea $\mathcal I$ el conjunto de primeras marcas supervivientes, que identifico con pares $(e,q)$ por unicidad. Pongo $\Delta_{e,q}=\|\operatorname{proj}_{V_q}v_{N_e}\|$. Aplicando (7) por separado y usando que cada par aparece a lo sumo una vez,
$$
          \sum_{(e,q)\in\mathcal I}\frac{\Delta_{e,q}^2}{K_e}
            \ll n^{2h-\kappa_-}\sum_q R_q .                         \tag{8b}
$$
Una salida pierde peso de caminos $\le A+\sqrt{A}\Delta_{e,q}/\sqrt{K_e}$. Como $|\mathcal I|\ll n$ por los cupos, la pérdida en $D$ es por Cauchy
$$
       O\left(A+\sqrt{A n^{-(\rho+\kappa_-)}\sum_q R_q}\right).
$$
Bajo (8a) esta pérdida es acotada. En (5) basta por tanto poner $D+O_{A,C}(1)$ en lugar de $D$, con los recortes anteriores en $A_n$. La pérdida adicional multiplicada por $\mathcal U$ tiende a cero, y (1) para los caminos finalmente retenidos vuelve a dar (6). Esta vez se estima el pago total de las salidas y se conserva la constante de (6) sin necesidad de una cota por el peor caso en cada $e$.

Un ejemplo verificable de la libertad que se gana consiste en dar, para cada $q$, hasta $n^{0.140}$ tablas de conjuntos de residuos $A_{q,i,s}\subseteq\mathbb Z/s\mathbb Z$, arbitrarias incluso tras ver los orígenes. Cada salida elige un índice $i$ y prohíbe las llegadas con $pr\bmod s\in A_{q,i,s}$. Basta $\sum_s |A_{q,i,s}|/s\le A K_e$ para el índice elegido. Los residuos varían conjuntamente con $q$ **y** $s$. Se pueden combinar las prohibiciones con retirar $O(K_e)$ etiquetas cualesquiera por salida en §4.2.

### 4.4. Consultar otra primera marca de la progresión

Incluso se puede consultar una segunda etiqueta inicial $w$ de la misma progresión para decidir la poda. Para cada par ordenado $q,w$ se permite un espacio propio de rango $R_{q,w}$, total
$$
     \sum_{q,w} R_{q,w}\le C n^{\rho+2\kappa_-}=C n^{0.772198}.
$$
Cabe rango $O(n^{0.026320})$ para **cada** par. En una progresión con $l_e>0$ primeras marcas restantes, por cada una de etiqueta $q$ uso una prueba de media $\le A K_e$ por cada una de las $l_e$ etiquetas $w$ de esas marcas. Puedo poner la prueba nula en $w=q$. Retiro una llegada si la señalan al menos $\alpha l_e$ de estas pruebas, $\alpha>0$ fijo. Las tablas pueden depender de $e$ dentro del espacio permitido por $q,w$.

En efecto, el peso retirado antes de dividir por $n$ es a lo sumo
$$
 \frac1\alpha\sum_{e:\,l_e>0}
     \left(A l_e+\sqrt A\sum_{q,w\ {\rm en}\ e}
                  \frac{\Delta_{e,q,w}}{l_e\sqrt{K_e}}\right),
$$
con las proyecciones correspondientes. El sumatorio doble de las proyecciones con esos pesos es por Cauchy
$$
 \ll \left(n^{2h}\sum_{q,w}R_{q,w}\right)^{1/2}
      \left(\sum_{e:\,l_e>0}1/K_e\right)^{1/2}.
$$
El primer factor usa de nuevo la unicidad por $(e,q,w)$, el segundo usa $l_e^2$ pares por progresión. Como $\sum_e 1/K_e\ll n^{1-2\kappa_-}$, la pérdida en $D$ es $O_{A,C,\alpha}(1)$ y se conserva (6). Es importante exigir una fracción de aciertos entre las etiquetas $w$, pues una sola elección favorable por salida no da el divisor $l_e$.

## 5. Una cota sobre la parte de la cuenta que toca auxiliares predecibles

Vuelvo a cualquier selección con (28) y cupos, incluso con las segundas marcas completas. Dado un conjunto $\mathcal A$ de parejas $e$, sea $E_{\rm toca}(\mathcal A)$ la suma en $E$ de los términos que usan al menos un auxiliar de $\mathcal A$ en su fila. Se tiene
$$
        E_{\rm toca}(\mathcal A)
        \ll \frac{n^\gamma}{n}
           \sum_{e\in\mathcal A,\ (28)} \frac{m_e^2}{K_e}.           \tag{9}
$$
En efecto, fijada una llegada de un camino en $p,q,s$, para cada auxiliar inicial cabe a lo sumo una marca de $s$. Sumando todos los posibles segundos caminos, incluso sin exigir llegadas distintas, se paga
$$
 \frac{\sigma_{pq}s}{\Lambda}\sum_{y'}a_{y's}
       \le \frac{M_p^b}{\Lambda}\,\epsilon\Lambda M_p^{b-1}
       \ll n^\gamma .
$$
El peso total de primeros caminos por $e$ es a lo sumo $m_e^2/K_e$. El factor dos por el orden cabe en la constante. Este uso de la unicidad requiere cobrar el cupo **una sola vez** entre todos los auxiliares al recorrer el otro camino.

Por ejemplo, dadas tablas como en §4.1, incluyo en $\mathcal A$ los $e$ para los que alguna de coste $\le A K_e$ señala al menos $\theta m_e$ marcas, con $\theta>A/Z$ fijo. Por (7) y (28),
$$
 (\theta-A/Z)m_e\le\sqrt{A K_e}\,\Delta_e,\qquad
 E_{\rm toca}(\mathcal A)\ll_{A,\theta,Z} R n^{-\xi}.                \tag{10}
$$
La desigualdad puntual se usa solo en $\mathcal A$ y bajo (28). En (10) aún se admite cualquier otro auxiliar, aunque no sea predecible. La escala de rango que da una parte acotada de $E$ es menor que la de §4.2, que solo preserva la necesidad de divergencia.

### 5.1. La versión por etiqueta inicial

Sea $\mathcal J$ un conjunto de salidas $(e,q)$ con sus pruebas en los $V_q$ de §4.3. Supongo de nuevo que cada una señala $\ge\theta m_e$ marcas de $\mathcal T_e$, con media $\le A K_e$ y $\theta>A/Z$. Llamo $E_{\rm toca}(\mathcal J)$ a la parte en que al menos uno de los dos caminos parte de esas salidas. En la prueba de (9) ahora se paga a lo sumo $m_e/K_e$ por salida y se usa
$$
 \frac{m_e}{K_e}\le\frac{m_e^2}{K_e^2}
       \ll_{A,\theta,Z}\frac{\Delta_{e,q}^2}{K_e}.
$$
Por tanto, sin suponer (8a), vale
$$
     E_{\rm toca}(\mathcal J)
       \ll_{A,\theta,Z} n^{-(\xi+\kappa_-)}\sum_q R_q
       = n^{-0.399382}\,O_{A,\theta,Z}\left(\sum_q R_q\right).      \tag{10a}
$$
Así basta rango $O(n^{0.026443})$ por etiqueta inicial para acotar esta parte de la cuenta en el dominio completo de (28). La unicidad de la primera visita por $(e,q)$ se usa en (8b), y el cupo entre auxiliares en el segundo camino, sin reutilizar el cupo al cambiar de prueba.

## 6. El caso de curvas que contienen alguna posición

Sea $\mathcal A$ el conjunto de $e$ para los cuales **algún** $y\in L_p\cap X_r$ tiene $(N_e,y)$ en una de $J$ curvas planas, ceros de polinomios no nulos sobre $\mathbb Q$ de grado total a lo sumo $d$ fijo. Se permite $y\in H$ y no se exige que sea ni el origen ni una de las cuatro posiciones. Las curvas pueden depender de todas las clases, de $n$ y de la selección. No impongo cota a sus coeficientes.

**Proposición.** Uniformemente en esas decisiones se tiene
$$
 \sum_{e\in\mathcal A}\frac{m_e^2}{K_e}
       \ll_d \sum_{e\in\mathcal A} K_e+J(\log n)n^{2h}.             \tag{11}
$$
Para $d\le18$ y $Z\ge1$ fijo se tiene además
$$
 \sum_{e\in\mathcal A,\ (28)}\frac{m_e^2}{K_e}
       \ll_d J(\log n)n^{2h}+J n^{0.44+\kappa_+}.                  \tag{12}
$$
Por (9), (12) da $E_{\rm toca}(\mathcal A)\ll_d J(\log n)n^{-0.140344}$, en particular $o(1)$ si $J\le n^{0.140}$. La diferencia entre (11) y (12) es el ahorro de la masa propia de las curvas largas. Para $Z=1$ hace falta atender al tamaño de la constante.

### 6.1. Reducción a ecuaciones de altura controlada

Asigno a cada $e\in\mathcal A$ un solo punto $(N_e,y)$ y un factor irreducible racional que se anula en él. Hay $O_d(J)$ factores. Los puntos asignados tienen abscisas distintas. Reemplazo cada factor vertical por una recta horizontal por su punto, pues si tiene puntos enteros es una recta vertical con una sola abscisa. Para un factor no lineal $G$ de grado $d'$ con a lo sumo $(d')^2$ puntos asignados hago lo mismo por separado en cada punto.

Si hay más puntos, el espacio de polinomios de grado $\le d'$ que se anulan en todos ellos tiene dimensión uno. En efecto, por Bézout dos polinomios sin componente común tendrían a lo sumo $(d')^2$ puntos de intersección. Un componente común sobre la clausura algebraica con un segundo polinomio racional arrastra todos los conjugados del componente de $G$ y, por irreducibilidad racional, todo $G$. Es el argumento de [B-350 §3.1](../filas_compartidas/informe.md). Los menores de una matriz de evaluación de monomios de rango máximo menos uno dan entonces una ecuación primitiva entera $G$ de altura $n^{O_d(1)}$, pues las coordenadas son enteras de tamaño $O(n)$ y el número de monomios es acotado.

Como en B-350 §3.3 considero
$$
 \mathcal K=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}.
$$
$G_Y$ no es idénticamente nulo y Bézout deja algún punto racional asignado con $G_Y\ne0$. Si $G$ dividiese $\mathcal K$, en una gráfica real local por ese punto la segunda derivada $-\mathcal K/G_Y^3$ sería idénticamente cero. La recta tangente, racional, sería un factor de $G$, imposible. Por tanto hay a lo sumo $3(d')^2$ puntos asignados con $\mathcal K=0$. Los paso también a rectas horizontales. Quedan $O_d(J)$ ecuaciones entre factores no lineales y rectas.

### 6.2. Pruebas para las posiciones desplazadas

Parto ahora según $T_1/2<K_e\le T_1$ con $T_1$ potencia de dos. Desde el punto asignado, las demás posiciones son $y+jN_e$ en un intervalo de $L_e=K_e+O(1)$ valores consecutivos de $j$ que contiene cero. Se tiene $|j|\le T_1$. Para cada ecuación entera primitiva $G$ y cada $T_1$, pongo $f(s,a)=1$ si para algún $|j|\le T_1$ el polinomio
$$
                 G(X,z_s-jX)\pmod s                               \tag{13}
$$
es **no nulo como polinomio** y tiene raíz $a$. En los demás casos pongo cero. Es una sola prueba para todos esos puntos. Tiene a lo sumo $d'(2T_1+1)$ residuos por $s$ para $d'=\deg G$. Por tanto, eventualmente
$$
 \mu(f)\le d'(2T_1+1)s_{R_0}\le 4.1d'\tau K_e .
$$
En particular es menor que $0.95K_e$ si $d'\le18$ y menor que $0.052K_e$ para una recta. Hay $O_d(J\log n)$ filas en total. Las elecciones de punto y ecuación no se replican en el rango.

Cada marca de $s$ cuya (13) no es nula se detecta, por $y+jN_e\equiv z_s\bmod s$. Si (13) es nula, $Y+jX-z_s$ divide $G$ módulo $s$. Entonces en el punto reducido la primera y segunda derivadas direccionales en $(1,-j)$ se anulan. Así $G_X=jG_Y$ y $G_{XX}-2jG_{XY}+j^2G_{YY}=0$ allí, lo que implica $s\mid\mathcal K(N_e,y)$, aun en una singularidad. Para los factores no lineales que quedaron, este entero es no nulo de tamaño $n^{O_d(1)}$. Caben solo $O_d(1)$ primos de $R_0$ así y cada uno cuesta una marca como máximo. Falta el caso de las rectas.

### 6.3. Las rectas en el umbral uno

Escribo la recta como $D Y=A+B' X$ con enteros, $D>0$ y $\gcd(B',D)=1$. Esto es posible por la existencia de un punto entero. Si hay un solo punto asignado uso la horizontal por él. Si hay $m\ge2$ puntos, las diferencias son múltiplos enteros de $(D,B')$ y los parámetros enteros distintos tienen amplitud al menos $m-1$. De aquí
$$
             |B'|\le n/(m-1),\qquad D\le 2n^{v+h}/(m-1).
$$
Una (13) nula exige $s\mid B'+jD$. Cuando $B'+jD=0$ se trata de una sola posición, de coste a lo sumo $n^{0.190}=o(K_e)$ fuera de $H$. En las otras se tiene
$$
         0<|B'+jD|\ll n^{v+h+\kappa_+}<n^{1.005},\qquad
                  1.005<3\ell.
$$
Cada valor admite como máximo dos primos de $R_0$. Con esto y (7) ya se tiene en todos los casos $m_e\ll_d K_e+\sqrt{K_e}\,\Delta_e$, que prueba (11).

Para mejorar el factor dos, llamo larga a la recta con $m\ge n^{0.44}$. En ella $|B'+jD|\le n^{0.566}$ eventualmente, por $v+h+\kappa_+-0.44<0.566$. En el producto de los valores absolutos no nulos, tomados en el **intervalo real de $L_e$ índices**, la contribución logarítmica de los primos $\lambda\le L_e$ es al menos
$$
                         (\kappa_--o(1))K_e\log n .                 \tag{14}
$$
Si no hay cero, cada potencia $\lambda^i$ con $\lambda\nmid D$ divide al menos $\lfloor L_e/\lambda^i\rfloor$ términos. Esto da como cota inferior
$$
       \log(L_e!)-L_e\sum_{\lambda\mid D,\ \lambda\ {\rm primo}}
                      \frac{\log\lambda}{\lambda-1}.
$$
La suma es $o(\log n)$ uniformemente, sumando hasta $\sqrt{\log n}$ sobre todos los enteros desde dos y usando $\log D/(\sqrt{\log n}-1)$ para el resto. Si hay un cero, necesariamente $D=1$. Al omitirlo queda $i!(L_e-1-i)!$ para algún $0\le i<L_e$. Su logaritmo es al menos $\log((L_e-1)!)-(L_e-1)\log 2$, todo de primos pequeños. Ambos casos prueban (14).

Como $\min R_0>L_e$, queda espacio para a lo sumo
$$
          \left(\frac{0.566-\kappa_-}{\ell}+o(1)\right)K_e
                      <0.84 K_e
$$
marcas degeneradas en las posiciones de valor no nulo. Se usa una vez más la unicidad por etiqueta. Al añadir el posible cero y la media de la prueba de recta, el coste sigue por debajo de $0.90K_e$. Para una curva no lineal de grado $\le18$ los términos correspondientes suman a lo sumo $0.96K_e$. En ambos casos, si $m_e>K_e$, (7) fuerza
$$
                   0.04m_e\le\sqrt{K_e}\,\Delta_e .
$$
Las rectas cortas tienen en total $O_d(J n^{0.44})$ puntos asignados. En ellas se usa la estimación anterior a (14), conservando el término $K_e$ de cada una. Sumar y aplicar (7) da (12). En esta prueba solo fue necesario el corte inferior de (28).

### 6.4. Qué da la escala mayor de (11)

Tomemos $J\le Cn^\rho/\log n$. Entonces (11) es $O_{d,C}(n)$. Por Cauchy y (3), todas las primeras marcas en parejas cubiertas de la selección creciente suman a lo sumo
$$
          \sum_{e\in\mathcal A,\ r\in C_p}m_e\ll_{d,C} n\sqrt{\mathcal U}.
$$
Se pueden suprimir por completo esas parejas en §4.2 a la vez que las demás podas, restando $O_{d,C}(\sqrt{\mathcal U})$ adicional en (4). Sigue valiendo (6) cuando $\mathcal U\to0$.

Incluso sin selección, si $\sum_{e\in\mathcal A}K_e\ge\delta n$ con $\delta>0$ fijo, se fuerza $\mathcal U\gg_{d,C,\delta}1$. En cada fila considero el grado $D_p(x)$ de las clases $r$ cubiertas por las curvas en esa fila, fuera de $H$. Las incidencias perdidas en $H$ son a lo sumo $|P|D_H=O(n^{v+h})=o(n)$, y vale la misma cota para los redondeos. Por tanto
$$
 \sum_{p,\ x\in L_p\setminus H}D_p(x)\ge\delta n-o(n),\qquad
 \sum_{p,\ x\in L_p\setminus H}D_p(x)^2
 \le\sum_{p,\ x\in L_p\setminus H}D_p(x)+\sum_{e\in\mathcal A}m_e
 \ll_{d,C} n .
$$
La última desigualdad usa (11) y Cauchy con $\sum K_e=O(n)$. El soporte en pares $(p,x)$ tiene tamaño a lo sumo $n\mathcal U$, así que basta otra aplicación de Cauchy. Esto verifica el cobro de §1.1 en ese caso. No he probado que alguna familia de ese tamaño cubra una masa fija en toda asignación.

### 6.5. Curvas distintas para cada etiqueta inicial

Para cada $q$ se pueden elegir ahora $J_q$ curvas propias de grado $\le18$. Una salida $(e,q)$ está cubierta cuando **alguna** posición de $e$ está en una curva de la lista de $q$. Se admite en particular el propio punto de salida $(N_e,x_r)$. El punto y la curva elegidos para $e$ pueden variar con $q$.

Si $\mathcal J$ son las salidas así cubiertas, se tiene
$$
 E_{\rm toca}(\mathcal J)
    \ll\left(n^{-(\xi+\kappa_-)}\log n+n^{0.44+\gamma-1}\right)
                 \sum_q J_q.                                      \tag{12a}
$$
En particular, $J_q\le n^{0.026}$ para cada $q$ da $o(1)$ aun en $Z=1$, y con el otro camino libre. Para probarlo aplico §§6.1–6.3 separadamente en cada $q$, asignando puntos solo a esos $e$ con salida de $q$. El rango de sus pruebas es $O(J_q\log n)$. Salvo las rectas cortas,
$$
            m_e/K_e\le m_e^2/K_e^2\ll \Delta_{e,q}^2/K_e
$$
por la prueba de (12). En las rectas cortas se tiene $m_e/K_e\ll 1+\Delta_{e,q}^2/K_e$, y hay $O(J_q n^{0.44})$ salidas de $q$ en ellas. La suma de los términos con $\Delta_{e,q}$ se paga por (8b). La estimación del otro camino en (9) da (12a).

También se pueden suprimir por completo estas salidas en la necesidad de divergencia para
$$
             \sum_q J_q=O(n^{\rho+\kappa_-}/\log n),
$$
por ejemplo $J_q\le n^{0.140}$ cada una. En efecto, por la misma prueba, el pago perdido en $D$ como **primeras** salidas es $O(1)$, pues $0.44+\rho+\kappa_-<1$. Si además se quiere una única selección para ambas funciones, se quitan de los dos extremos. Cada marca de $S_e$ sirve como llegada a lo sumo $m_e$ veces en $e$ y da el mismo tope $m_e/K_e$ para la pérdida en sentido inverso. De hecho se pierden $o(n)$ marcas en una sucesión con $\mathcal U\to0$. Si $u_e$ es el número de retiradas de $S_e$ por esta regla, $\sum_e u_e^2/K_e\le\sum_e u_e m_e/K_e=O(n)$ y (3) da $\sum_e u_e=O(n\sqrt{\mathcal U})$. Sigue disponible la masa fija, además de (6).

## 7. Falsación de la extensión que relaja la densidad

Ensayé estimar (2) manteniendo los cupos y la unicidad en los cinco primos, sin usar la cota inferior de (28). También permití elegir las salidas conjuntamente para evitar cocientes repetidos. El siguiente ejemplo fuerza su repetición incluso ante una elección posterior de las salidas.

**Proposición.** Sustitúyase únicamente la condición inferior de (28) por $m_e>Z_0 K_e$, con $0\le Z_0<s_0/2$ fijo. Para todo $n$ suficientemente grande hay clases verdaderas que admiten una selección con $\gg_{Z_0} n$ primeras marcas, incluso con $r<q$. En ellas, para cada $\eta>0$ fijo y **toda** selección de al menos $\eta n$ primeras marcas que respete los cupos y los sitios distintos, se tiene
$$
                       E\gg_{\eta,C} n^{0.0694124}.                 \tag{15}
$$
Se permiten simultáneamente las siguientes restricciones al contar.

* Solo se usan segundas marcas pertenecientes a $S_e$, con la separación requerida.
* Se puede prohibir para cada $p,q$ cualquier lista $\mathcal B_{pq}$ de hasta $C n^{0.001}\Lambda_{pq}$ etiquetas finales, elegida después de ver las marcas. La lista se comparte entre todos los $r$ de la consulta.
* Solo se cuentan pares de caminos con $r\equiv r'\pmod{B_0}$, para un $B_0\asymp n^{0.130}$ común a todo el ejemplo.

Aquí $D=O(1)$ aun con todas las segundas. Las listas de esta proposición no tienen la libertad de depender de la salida individual como en §4.2.

### 7.1. Clases y masa disponible

Sea $\beta=0.130$, $B_0=2^{\lfloor\beta\log_2 n\rfloor}$ y $A$ impar, $1\le A<B_0$. Para **todos** los primos $t\in P\cup R_0$ fijo la clase
$$
                         B_0x+A\equiv0\pmod t .
$$
Como $0<B_0x+A\ll n^{1+\beta}$ y $1+\beta<4u$, cada sitio tiene a lo sumo tres etiquetas en total. En particular $H=\varnothing$, cada posición de una progresión $e$ tiene a lo sumo una marca y cada sitio de $L_p$ lleva a lo sumo dos etiquetas de $F_p$. Se tiene $\mathcal U\ge T_*/2-o(1)$.

El primer sitio de $e$ es
$$
             z_e=\frac{cpr-A}{B_0},\qquad
           1\le c<B_0,\qquad cpr\equiv A\bmod B_0 .
$$
Es positivo, menor que $pr$, y no tiene marca porque $c<\min R_0$. La longitud real de la progresión es menor que $K_e+1$, luego $m_e\le K_e$. Esto explica simultáneamente $D=O(1)$ por los cupos, la satisfacción del corte alto por (8) de B-350 y la exclusión de **todo** el ejemplo por el corte bajo original. Los puntos $(pr,z_e)$ están en las $B_0/2$ rectas $B_0Y=cX-A$ para $c$ impar.

Para encontrar muchas salidas tomo $A$ uniforme entre los impares del intervalo. Uso la franja independiente de $A$
$$
           \widetilde F_p=((n/p+1)^a,(n/p-1)^b]\cap\mathbb P
                   \subseteq F_p .
$$
Para cada $r<q$ de ella y cada impar $1\le j\le B_0n/(prq)$ hay un único $A\equiv jprq\bmod B_0$ que da el sitio $x=(jprq-A)/B_0$ en $[1,n]$. Distintos $j$ aquí producen distintos $A$ pues $prq>n$. El tope de $j$ crece uniformemente como mínimo en una potencia positiva, por $\beta>v+2h-1$. La probabilidad de encuentro es al menos $(1-o(1))n/(prq)$. Por Mertens, $s_{\widetilde F_p}=s_0+o(1)$ uniformemente, y los cuadrados de los recíprocos en una franja suman $o(1)$. Hay pues algún $A$ con al menos
$$
                  (s_0 T_*/2-o(1))n
$$
primeras marcas candidatas de esta orientación. Las progresiones con $m_e\le Z_0 K_e$ restan a lo sumo $(Z_0 T_*+o(1))n$ por §1.2. En cada $p,q$ hay a lo sumo $\Lambda+1$ candidatos, todos de sitios distintos, por el límite de tres etiquetas. Al recortar al cupo se conserva al menos una fracción $\epsilon/2$ eventualmente. Esto da la masa fija afirmada.

### 7.2. Caminos inevitables incluso con vetos

Fijo cualquier selección de tamaño $\ge\eta n$, sin exigir ya la orientación creciente. El total de posibles $e$ es $O(n^{1-\kappa_-})$ por la suma de $K_e$. Luego
$$
                   \sum_e |S_e|^2\gg_\eta n^{1+\kappa_-}.           \tag{16}
$$
Los pares de marcas a distancia de índices $\le h_*$ cuestan $O(n^{1+\omega})$ por haber una marca como máximo por posición y $O(n)$ primeras en total. Quedan caminos de $q$ a $s$ por $r$ con
$$
           B_0x+A=jprq,\qquad B_0y+A=kprs,\qquad
           jq\equiv ks\bmod B_0,\quad
           1\le j,k\ll n^{\beta+1-u-2\ell}=n^{0.0254212}.          \tag{17}
$$
Ambos multiplicadores son impares. Para $q,s$ dados, dos parejas $(j,k)$ que cumplan (17) tienen determinante divisible por $B_0$ y de módulo menor que $B_0$ eventualmente, por $2(\beta+1-u-2\ell)<\beta$. Son proporcionales. Escribo $j=ct$, $k=dt$ con $c,d$ coprimos. Se cumple $cq\equiv ds\bmod B_0$ pues $t$ es impar.

Si $\max(c,d)\le n^{0.006}$, para cada $q$ hay a lo sumo
$$
          O\big(n^{0.012}(1+n^h/B_0)\big)
             =O(n^{0.254939})=o(n^{\kappa_-})
$$
etiquetas $s$ posibles, contando los valores impares de $c,d$ y usando que $d$ es invertible módulo $B_0$. Cada una aparece a lo sumo una vez por salida. Puedo perder todos estos caminos con coste $o(n^{1+\kappa_-})$.

En el resto, fijo $p,q,s$ y un bloque $R<r\le2R$. Si $c>n^{0.006}$, hay a lo sumo $O(B_0n/(p q R n^{0.006}))$ enteros $t$ posibles, por $j=ct$ y el tamaño de $x$. Cada uno determina $r\bmod B_0$ por (17), dando $O(R/B_0)$ posibilidades ya que $R\gg n^\ell$. Si $d>n^{0.006}$ uso $y,s$ en la misma cuenta. En los dos casos, tras sumar bloques, hay a lo sumo
$$
                        O(n^{\kappa_+-0.006}\log n)
$$
caminos para $p,q,s$. Por el cupo de vetos $\sum_{p,q}|\mathcal B_{pq}|=O_C(n^{1.001})$. El coste es $O_C(n^{1+0.2577606}\log n)=o(n^{1+\kappa_-})$. Por (16) sobreviven $\gg_\eta n^{1+\kappa_-}$ caminos.

### 7.3. Muchas soluciones de los cuatro desplazamientos

Agrupo estos caminos por $(p,r\bmod B_0,q,s)$. Para $p$ y $r\bmod B_0$ fijos, el entero $jq$ de (17) cumple
$$
          jq\equiv A(pr)^{-1}\pmod{B_0},\qquad
          jq\ll B_0 n^{\kappa_+}.
$$
Hay $O(n^{\kappa_+})$ valores posibles y cada uno tiene a lo sumo un divisor primo en $R_0$, pues $\beta+\kappa_+<2\ell$. Igual para $ks$. El número de grupos es por tanto $O(n^{v+\beta+2\kappa_+})$, con exponente menor que $1+\kappa_-$. Por Cauchy, si hay $V$ caminos y $G$ grupos no vacíos, la cuenta de pares distintos es al menos $V^2/G-V$. Esto deja
$$
             \gg_\eta n^{2+2\kappa_--v-\beta-2\kappa_+}
$$
pares ordenados de caminos distintos dentro de los grupos. En un grupo cada $r$ da como máximo un camino por unicidad de marcas. Para $r\ne r'$ ni las salidas ni las llegadas coinciden por el límite de tres etiquetas. Ninguna llegada está en $X_q$. Son soluciones de (2) de cuatro posiciones distintas y cinco primos, con el mismo origen verdadero en cada uso de un primo.

Cada término vale
$$
           \frac{\sigma_{pq}s r r'}{n\Lambda M_p^2}
                   \gg n^{-1+\ell-3\kappa_+},
$$
pues $\sigma_{pq}=s_0+o(1)$. Al multiplicar las dos estimaciones el exponente total es
$$
             1+2\kappa_-+\ell-5\kappa_+-v-\beta=0.0694124 ,
$$
lo que prueba (15). El ejemplo separa el control del primer pago $D$ del de su segundo momento por visitante. El exceso de este último persiste después de exigir sitios distintos y podar por consulta, pero precisamente en las progresiones que el umbral uno y el lema de rectas distinguen.

## 8. Primera barrera en el dominio original y ensayo siguiente

Hay una prueba barata para cada fila por separado. Fijada la selección creciente y un bloque $R<r\le2R$, escribo
$$
 A_{p,R,s}=\{pr\bmod s:\ R<r\le2R,\ (s,t)\in S_{pr}
                                  \text{ para algún }t\}.
$$
Se toma el conjunto vacío si $s\notin F_p$. El indicador de estos conjuntos señala todas las primeras de esa fila y bloque. Como $r<s$ en las marcas propias y el cupo se suma sobre $r$,
$$
       \sum_s\frac{|A_{p,R,s}|}{s}
       \le\epsilon M_p\sum_{s\in F_p,\ s>R} \frac1{s^2}
       \le 2\epsilon s_{F_p} K_e
$$
para cada $e$ de ese bloque en la fila. El número de pruebas es $O(n^v\log n)$, frente a la escala $n^\rho$ de (8), con $v-\rho=0.114078$. De hecho, si $\mathcal U\to0$, el rango centrado de **estas** pruebas ha de ser $\gg n^\rho/\mathcal U$, por (4), (7) y Cauchy como en (8) sin acotar de antemano el rango. Es una condición sobre la matriz de la selección misma.

El intento de aplicar la criba a una prueba separada por fila tiene una pérdida demostrable aun con (28). Tomo cualquier subconjunto de parejas $e$ distintas y una prueba común $f$. Cuento en cada una $c_e$ marcas señaladas de $S_e$, incluso restringidas a las llegadas desde una etiqueta inicial fijada. Sea $D_0$ la máxima multiplicidad de una casilla $(s,pr\bmod s)$ en esas marcas. Es a lo sumo el número de filas diferentes, porque, dados $p,s$, los $r<s$ distintos dan residuos distintos. Con $B_{\max}\ll n^{0.31826235}/\sqrt{\log n}$ de B-350 (8),
$$
 \sum_e c_e^2\le C_2 B_{\max}\sum_e c_e
     \le 2 C_2 B_{\max} n^h D_0\mu(f).                               \tag{18}
$$
Aplicar (7) a una sola prueba daría $\sum_e(c_e-\mu(f))_+^2\ll n^{2h}\mu(f)$. Si $D_0\le n^{0.05467665}$, (18) ya es más fuerte incluso sin centrar, por $h-0.31826235=0.05467665$. Esto localiza un fallo del argumento que mantendría las filas separadas. Tampoco basta agrupar pocas filas si las coincidencias de residuos entre ellas son escasas.

**Paso siguiente.** En cada bloque doble $P_1,R$ ensayaría elegir conjuntamente los testigos admisibles al rechazar las consultas, partiendo las filas en grupos y minimizando
$$
             \sum_s\frac1s\left|\bigcup_{p\in G} A_{p,R,s}\right|
$$
por grupo $G$ de filas del bloque. Se pueden usar sublistas de las marcas para medir esta cantidad. Cada pareja $e$ solo se acredita a un grupo, con una única prueba para todas sus primeras marcas acreditadas. El objetivo concreto sería cubrir una fracción fija de las primeras marcas con $O(n^\rho)$ grupos en total y coste $O(n/(P_1R))$ por grupo. Aquí $K_e\asymp n/(P_1R)$. Si se logra bajo $\mathcal U\to0$, los indicadores de esas uniones contradicen (8) y dan el cobro de §1.1. La elección de testigo sigue exigiendo uno por sitio entre los comprados anteriores, con un único cupo por consulta.

Una prueba inicial para discriminar esta idea es contar por pares de filas las coincidencias $pr\equiv p'r'\bmod s$ cuando ambos tienen la marca propia de $s$. Una pareja de productos distintos no puede coincidir así para dos $s,s'$, pues en ese caso ambos productos son menores que $ss'$ por la orientación creciente. Esto limita las coincidencias por pareja. Falta saber si existen suficientes parejas distintas con coincidencias **en los mismos grupos** para amortizar las uniones. La suma directa de los costes separados crece con el tamaño del grupo. No deduzco de (18) que deba haber una compresión así. Esta es la parte abierta del ensayo.

## 9. Fuentes, comprobaciones y relevo

### 9.1. Versión y dependencias

Producción de autor de Codex, B-355. La ficha y las siete fuentes fijadas se leyeron en la copia del encabezamiento. Huellas SHA-256 completas, relativas a la raíz del proyecto.

| Fichero | SHA-256 |
| --- | --- |
| `docs/research/priority-state.json` | `8956cb7d8c0163d9c7afdd0d5c3e959278bf5a0b718302966ef983104247fbcd` |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/filas_compartidas/alcance.md` | `e1cdc97cde1ef7f0f283dba0db5be006958c97b0e4cba6543eeec289bc381eb9` |
| `research/packets/filas_compartidas/informe.md` | `f1d27be6682dbdff28ff1332208b26805d0373b51e4859824f4a04ed62c03eba` |
| `research/reviews/lectura_compartidas350/informe.md` | `2e38a872829203a5833a8cfdc53123aaadc596bf89b4af14a98015f273a459e2` |
| `research/packets/ternas_bidireccionales/alcance.md` | `4cdc4ae0d88dbabe335ee366fbbeb11ad0d385cbdd44d3be41035421d1864005` |
| `research/packets/filas_desiguales/alcance.md` | `fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897` |
| `research/packets/sumas_en_fila/informe.md` | `5594750a1099f26cad28b1d1aea62128b0b024f5cb56de80b47dd0189f81494f` |

El anexo de `lectura_compartidas350` aporta (L1)–(L3), la separación de llegadas y la propuesta de (2). El informe de `filas_compartidas` aporta las bandas, el cobro, los centros, la cola y la ventana. Uso directamente §§1–3, §6.5 y §7, incluidas las pruebas de (7)–(9) y (26)–(27), con clases verdaderas y sin sorteo. Para las curvas explicité los pasos de Bézout y curvatura que adapto de §3. La ampliación de las podas, las cotas sobre la parte de $E$ que toca las curvas y la construcción de §7 son resultados de este paquete.

Los alcances de B-344 y B-342 son antecedentes. No uso una hipótesis de ofertas ni una independencia entre filas. En B-352 el rango se mide sobre los sitios sumados con los dos primos conocidos. En (7) de aquí se mide sobre funciones centradas del producto de dos primos, evaluadas módulo los visitantes, y se incluyen en el mismo espacio todas las filas que se especifican en cada versión. No uso la cota de B-352 como lema. Las consultas de contexto a otros informes, bitácora y catálogo general fueron parciales. El cotejo de versiones se hizo sin remoto. En `main` local `a1be87997d110dff04791b6c8919f98d3bea5866`, versiones 154/15/324, se había incorporado el alcance de B-352. La ficha B-355 y las siete huellas fijadas coincidían en base, copia y esa referencia.

### 9.2. Control propio

[verificar.py](verificar.py) usa la biblioteca estándar de Python. Su SHA-256 es `fd13f1c612544df4a81e048d777cf40453f33897038e3d6023de52306e978ebc`. Ejecuté desde la raíz, con Python 3.12.14, estas cuatro variantes.

```sh
python3 -B research/packets/cuatro_posiciones/verificar.py
python3 -B -O research/packets/cuatro_posiciones/verificar.py
python3 -B research/packets/cuatro_posiciones/verificar.py --self-test
python3 -B -O research/packets/cuatro_posiciones/verificar.py --self-test
```

El positivo devolvió código 0 y el negativo código 10. En cada pareja hubo coincidencia byte a byte de la salida y el canal de error estaba vacío.

```text
CONTROL_OK ('127061/500000', '17543/125000', '173531/2500000') ((78, 31, 11, 18, 2), 74) (5005, 3, 16, '1775300550676/129852327605', 9, (214, 10, 2)) (1521, 64, 1) (9, 553, 2448, 528, 3064, 3064, (553, 0, 1))
VIOLATION: cupo compartido 719 5 > 4
```

* Se comprueban con fracciones los exponentes y los extremos de las bandas. En la instancia finita del anexo se reconstruyen las clases por restos simultáneos. Para reproducir la instancia se compran primero 607 y 613, mientras que la regla general de §3 es creciente. De 78 primeras marcas, se eliminan 47 por los cortes de la prueba, sobreviven 31 y la suma de mínimos tras las ventanas es 11. Hay 18 pares ordenados de caminos con llegada repetida y auxiliares distintos, y dos con llegadas distintas. Se contrastan (2), los cuatro sitios y cinco etiquetas, el cuadrado agrupado frente al recuento directo, los pagos con segundas propias y 74 proyecciones en rectas por posiciones interiores.
* En un periodo completo de 5005 se contrasta la traza por ortogonalización racional, incluidas filas dependientes y nueve pares de etiquetas. Una matriz sintética con 214 casillas y diez coincidencias entre filas comprueba (18) y la unicidad por par de productos. Hay 1521 intervalos de formas lineales, 64 con cero, y un ejemplo de especialización idénticamente nula en una parábola módulo 17. Contarla como polinomio de grado dos con a lo sumo dos raíces invalidaría la prueba.
* En las bandas finitas del ejemplo racional, con $B_0=16$, se recorren los ocho impares. Para $A=9$ se señalan 553 primeras marcas y hay 2448 caminos alejados, de los que se vetan 528 al quitar por consulta la etiqueta de mayor cuenta. Quedan 3064 pares ordenados de llegadas distintas, todos con auxiliares congruentes. Se contrasta el cálculo por agrupación con el de (2). La mutación del negativo vuelve a cobrar el cupo para cada auxiliar y se detecta en 719. Los dos modelos finitos usan bandas de prueba y verifican identidades y casos de frontera. Los exponentes asintóticos se justifican en la prueba escrita.

### 9.3. Reproducciones y límites

Repetí las mismas cuatro invocaciones sustituyendo la ruta por los controles de los cuatro antecedentes de la ficha y el del anexo. En cada fila se verificaron los códigos 0 y 10, los prefijos `CONTROL_OK` y `VIOLATION:`, la igualdad de las salidas normales y con `-O` y la ausencia de errores en el canal secundario. Se dan los primeros 16 dígitos hexadecimales del SHA-256 del programa y de cada salida completa, incluido el salto de línea final.

| Control relativo a `research/` | Programa | Positivo | Negativo |
| --- | --- | --- | --- |
| `packets/filas_compartidas/verificar.py` | `215187ca898cd364` | `71b83147470af576` | `5c0a6caeeb90002f` |
| `packets/ternas_bidireccionales/verificar.py` | `8c19cb61706a7c68` | `8c086814db6f12fa` | `eed7543a6bbe45ca` |
| `packets/filas_desiguales/verificar.py` | `72c17537d2d20e59` | `741b59da1d7a0e44` | `7ccfef3df95917db` |
| `packets/sumas_en_fila/verificar.py` | `a229a7db4a27b16c` | `a65710c6da4e1877` | `e6bf7916893e0166` |
| `reviews/lectura_compartidas350/control.py` | `435c4a221130cbd8` | `17527db62612b0ab` | `68311f7ccdb3a20c` |
| `packets/cuatro_posiciones/verificar.py` | `fd13f1c612544df4` | `27364c1fbdf25c19` | `154f0a329b0b1bd9` |

Para estas 24 ejecuciones se limitó cada proceso a siete segundos de CPU, siete de reloj y 2 000 000 000 de bytes de espacio de direcciones. En la tanda registrada cada uno tardó menos de 1.3 segundos, y la residencia máxima fue de 35 152 KiB. Se ejecutaron `git diff --check` y `python3 tools/check_public.py` en la copia asignada, con control local favorable. Se cotejaron también los dos ficheros nuevos por separado y la comprobación estática del paquete con `python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/cuatro_posiciones --allow-no-receipt --strict-warnings`. Esta última no incluye recibo externo ni evaluación de validez matemática.

**Alcance del relevo.** Es una prueba escrita de autor con controles reproducibles. Quedan pendientes la revisión independiente de los pasos nuevos y la cota de la parte no cubierta de (L2) para (28). No se ha ejecutado Lean ni se cambia el estado matemático del proyecto. El contraejemplo relaja explícitamente el corte inferior. La conclusión sobre el exponente general sigue condicionada al paso pendiente de §8 o a otro argumento que fuerce la masa fija.
