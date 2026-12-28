# B-348 · Qué pueden distinguir las proyecciones en filas de primos

Codex, producción matemática `variacion_filas`, lote 247 del 28 de diciembre de 2026 UTC. Base de reserva `17c8f9b3acad5615bd582e6d39d0826160dc8e1e`, copia `b12e69646181d57f713ef7c5dd5fdf7613961d01` de la rama `r20/variacion_filas`. Versiones 146/15/308. Prueba escrita de autor.

**Pregunta y contraste.** En tres franjas fijas disjuntas $P,A,B$ entre $1/e$ y $1/2$, con las progresiones de $A$ más largas que las de $B$, se elige una clase por primo. Se busca una separación fija, en la fila media de $P$, por variación total o por densidad del soporte de las visitas de $A,B$. La deducción para el exponente del #688 se detalla en §1. El primer ensayo fue proyectar las visitas en pocas frecuencias, permitiendo elegirlas después de ver las clases y recortar los picos. Para falsar esa vía hace falta distinguir una distancia grande de la ventaja de los detectores y contrastar el supuesto de pérdida pequeña con las clases efectivas de la construcción. El criterio de cierre es conseguir el margen o localizar un fallo cuantitativo con progresiones completas en los enteros.

**Resultado.** No he obtenido el margen incondicional. Obtengo una recíproca cuantitativa en el régimen crítico y una obstrucción con un umbral exacto para la información previa.

* Para **todas** las franjas fijas, la pérdida por sitio $w$ queda entre dos múltiplos de la densidad media del soporte, salvo $o(1)$. Para (7e) los factores son $\pi_0$ y $3\pi_0$, con $\pi_0$ la masa recíproca límite de $P$. Aquí incluso se puede quitar el soporte del objetivo y pedir la variación media sola por (7f). El §1.5 da una prueba de coste comparable a $w$ construida **solo con las clases de $P$**, sin conocer ninguna de $A,B$. La respuesta de las dos distribuciones frente a la misma prueba, junto con el coste de ésta bajo la uniforme, da un criterio en ambos sentidos con constantes. No se ha acotado su mínimo por debajo por una constante positiva.
* Fijados los extremos de las franjas, hay clases auténticas para las que la variación total es al menos $e^{-s_A}-o(1)$ en **todas** las filas, para todo origen de cada fila. Ninguna función de prueba acotada que sea suma de $o(M)$ ondas en una fila de longitud $M$ consigue una ventaja separada de cero. Las frecuencias son reales, incluso arbitrariamente próximas, se pueden tomar de los denominadores largos o cortos y se eligen **al final**, con sus coeficientes. No se presupone que los coeficientes en esa representación estén acotados. El §2 da la ley exacta al permitir además elegir una transformación unitaria en una lista y el §6 cubre proyecciones de los grados centrados con recorte antes y después.
* La obstrucción también se da para toda proporción de frecuencias que tienda a cero por lenta que sea. Con cualquier proporción fija positiva se puede obtener una ventaja fija en el ejemplo al permitir el recorte de la salida. La proyección sobre **todas** las ondas exactas de la franja larga es la identidad en estas filas.
* Si la densidad media del soporte tiende a cero, (7b) recupera la variación con una proporción decreciente de modos mediante dos recortes y una máscara independiente de las clases. Con pérdida relativa $w=o(1)$ ocurriría algo más fuerte que el acuerdo de las dos distribuciones frente a estas últimas proyecciones. **Sin optimizar las frecuencias** y sin leer los nombres de las etiquetas, una media de Fejér de los grados largos con recortes capturaría a la vez $1-o(1)$ de ambas medidas y $o(1)$ de la uniforme. Bastaría una proporción decreciente de modos, para cualquier paso invertible. El §1 da las desigualdades con constantes. La construcción de §2 no cumple las cuotas de concentración exigidas bajo pérdida decreciente. La separación de las visitas respecto de la uniforme en ese régimen no separa a las dos franjas entre sí. El §7 reduce el siguiente ensayo a una suma cúbica con tres sitios y tres etiquetas diferentes.

## 1. La fila real y una prueba de soporte con frecuencias fijas

### 1.1. Hipótesis y margen

Sean $C=P,A,B$ las tres franjas completas de primos $n^{u_C}<q\le n^{v_C}$, disjuntas, con $1/e<u_C<v_C<1/2$ y $v_A<u_B$. Se puede usar por ejemplo la elección (12) de [B-342](../filas_desiguales/informe.md). Escribo
$$
 u=\min u_C,\qquad v=\max v_C,\qquad s_C=\sum_{q\in C}1/q,
 \qquad (\pi_0,\alpha,\beta)=\lim_{n\to\infty}(s_P,s_A,s_B).
$$
Los tres límites son positivos, cada uno igual a $\log(v_C/u_C)$. Sean $X_q$ los indicadores de las clases, $D_C=\sum_{q\in C}X_q$ en $[1,n]$ y $g_C=(D_C-1)_+$. También uso este convenio para $Q=P\cup A\cup B$. Pongo $E=n^{-1}\sum_{x=1}^n$ y $w=E g_Q$.

Reproduzco las entradas de [B-342 §1](../filas_desiguales/informe.md) y [su lectura §1](../../reviews/lectura_filas342/informe.md). De $\prod_{h<q\le 2h}q\le\binom{2h}h\le4^h$ se obtiene por suma diádica $\sum_{q\le x}\log q=O(x)$ sobre primos y, separando en $\sqrt x$, $\#\{q\le x\}=O(x/\log x)$. En la factorización de $\lfloor x\rfloor!$, cambiar las primeras potencias por $x/q$ y suprimir las superiores cuesta en el logaritmo a lo sumo
$$
 \sum_{q\le x}\log q+x\sum_{j\ge2}\frac{\log j}{j(j-1)}=O(x).
$$
Comparar con la integral de $\log t$ da $\sum_{q\le x}(\log q)/q=\log x+O(1)$. Por sumación parcial contra $1/\log x$ se obtiene $\sum_{q\le x}1/q=\log\log x+c_1+O(1/\log x)$, pues la integral del resto tiene cola $O(1/\log x)$. Esto justifica los límites y los recortes de franjas de abajo.

En la fila de $p\in P$ elijo cualquier $r\in[1,p]$ y uso índices desde cero,
$$
 x=r+pi,\quad 0\le i<M=1+\lfloor(n-r)/p\rfloor,\quad
 i\equiv(z_q-r)p^{-1}\pmod q\quad(q\in A\cup B).                    \tag{1}
$$
La última clase es la inducida por el resto $z_q$ verdadero. Para $C=A,B$, sean $d_C(i)=D_C(r+pi)$, $N_C=\sum_i d_C(i)$ y $\mu_C=d_C/N_C$. Escribo $U$ para la probabilidad uniforme en los índices, $\delta_C=U(d_C>0)$, $\delta=U(d_A+d_B>0)$ y $\Delta=\|\mu_A-\mu_B\|_{\rm TV}$, media norma uno. Todas las cantidades de fila pueden variar con $p,r$. Por una unidad de error por clase,
$$
 N_C/M=s_C+O(n^{2v-1}),\qquad
 q/M\ll n^{2v-1},\qquad M/n^{2u}\ll n^{1-3u}=o(1).                  \tag{2}
$$
En particular, dos progresiones de etiquetas distintas tienen a lo sumo un sitio común en la fila. Hay $n^{u_B-v_A+o(1)}$ o más términos largos por cada término corto si se compara la longitud mínima larga con la máxima corta.

Al promediar filas, $r$ es el origen elegido por la clase de $p$. Denoto con una barra la media en $p$ con pesos $1/(p s_P)$. Se cumple
$$
 \bar\delta\le w/\pi_0+o(1),\qquad
 \bar\Delta\le L\sqrt w+Jw+o(1),                                   \tag{3}
$$
donde
$$
 L=\frac1{2\pi_0}\sqrt{\frac{2(\pi_0+\pi_0^2)}{\alpha\beta}},
 \qquad J=\frac1{2\pi_0}\left(\frac1\alpha+\frac1\beta\right).
$$
En efecto, en todo $[1,n]$ el recuento por parejas distintas da una clase módulo el producto, con error de una unidad. Así $E D_P^2=s_P+s_P^2+o(1)$ y $E D_A D_B=s_As_B+o(1)$. Se tiene $g_C^2=D_C(D_C-1)-g_C$ y $0\le D_A D_B-g_Ag_B\le g_Q$, luego
$$
 E(g_A/s_A-g_B/s_B)^2\le 2w/(s_As_B)+o(1).
$$
Se aplica Cauchy con $D_P$. Reponer los indicadores de los soportes cuesta a lo sumo $w(1/s_A+1/s_B)$ porque $D_P1_{D_A+D_B>0}\le g_Q$. La discrepancia sin normalizar de las filas completa precisamente $E D_P|D_A/s_A-D_B/s_B|$ al sumar con pesos $M/n$. Cambiarlos por $1/p$ cuesta $o(1)$ por $pM=n+O(p)$ y la acotación de dicha media. El cambio de $s_C M$ a $N_C$ cuesta $O(n^{2v-1})$ en norma uno por (2). Dividiendo por $2s_P$ sale la segunda cota de (3). La primera sigue directamente de la desigualdad de indicadores.

Si para toda elección en $Q$ y todo $n$ grande se obtuviese $\bar\delta+\bar\Delta\ge\gamma-o(1)$ con $\gamma>0$ fijo, (3) daría, con $H=J+1/\pi_0$,
$$
 w\ge \omega-o(1),\qquad
 \omega=\left(\frac{2\gamma}{\sqrt{L^2+4H\gamma}+L}\right)^2>0.        \tag{4}
$$
Para todo corte fijo $\exp(-1-\omega)<c<1/e$ están incluidas las tres franjas. La suma de todas las longitudes de clase es $(-\log c+o(1))n$ por la cuenta de primos, con $O(n/\log n)$ de redondeos. Añadir clases no disminuye el exceso. Restarlo deja al menos $(1+\log c+\omega-o(1))n$ huecos. Una cobertura en un corte mayor se extendería a éste. Por el supremo estricto del #688 y haciendo bajar $c$ resultaría $\limsup\varepsilon_n\le \exp(-1-\omega)$. Asimismo, con $c_n\to1/e$ y $o(n)$ huecos la misma identidad obligaría a $w=o(1)$.

### 1.2. Un detector común sin ajuste por primo

Fijo $3\le T\le M$ entero, $m=\lceil M/T\rceil$ y $S\subset\mathbb Z/M$ de $m$ elementos. Pongo $e(t)=\exp(2\pi\mathrm i t)$ y
$$
 K_S(i)=\frac1m\left|\sum_{j\in S}e(ji/M)\right|^2,\quad
 F_S(i)=\min\left(1,\frac1M\sum_{l=0}^{M-1}
                      K_S(i-l)\min(d_A(l),T)\right).                 \tag{5}
$$
La media cíclica es solo una operación sobre la señal de los $M$ índices. Las clases de (1) siguen recortadas en los extremos reales. Antes del último recorte el operador tiene multiplicadores $|S\cap(S+h)|/m$ en las frecuencias $h/M$, nulos fuera de $S-S$. Con $S$ progresión de paso invertible hay a lo sumo $2m-1$ modos. El último recorte sí puede producir otros modos.

Por ortogonalidad $UK_S=1$, y $K_S(0)=m$. Como $K_S\ge0$, el sitio con $d_A(i)\ge T$ tiene $F_S(i)=1$. Por tanto, para **cada** fila y **todo** $S$ permitido,
$$
 UF_S\le T\delta_A,\qquad
 \mu_A F_S\ge 1-\frac{T\delta_A}{N_A/M},\qquad
 \mu_B F_S\ge 1-\frac{T\delta_A}{N_A/M}-\Delta.                       \tag{6}
$$
Escribo $\mu F=\sum_i\mu(i)F(i)$. No se ha usado la variación con un observable de norma creciente. Con $T$ fijo y $S$ cualquiera en cada fila, (3) implica
$$
 \overline{(\mu_B-U)F_S}
 \ge 1-L\sqrt w-\left(J+\frac{T(1+1/\alpha)}{\pi_0}\right)w-o(1).     \tag{7}
$$
Luego un tope $1-\gamma+o(1)$ del miembro izquierdo para alguna elección de $S$ en cada asignación y un mismo $T$ daría (4) con el coeficiente de $w$ en (7) por $H$. No he demostrado ese tope.

Con $w\to0$, incluso $T=T_n\to\infty$ con $T_n w\to0$ y $T_n\le\min M$ sirve en (6). Para verlo se usa directamente $\bar\delta\le (1+O(n^{v-1}))w/s_P$, sin multiplicar un error aditivo no controlado por $T_n$. Entonces $\overline{\mu_A F_S},\overline{\mu_B F_S}\to1$ y $\overline{UF_S}\to0$ simultáneamente para todas las elecciones. Basta con las primeras $m$ frecuencias, sin conocer las etiquetas acertadas. El coste en modos antes de recortar es $o(M)$.

Este ensayo detectaría concentración por el propio sumando $l=i$ de (5). No justificaría tratar las demás posiciones como independientes ni deducir una discrepancia entre $\mu_A$ y $\mu_B$.

### 1.3. Si el soporte es pequeño se recupera la propia variación

Hay una diferencia de régimen para las pruebas con recorte final. Se pueden usar **proyecciones ortogonales genuinas** de rango $\le\lceil M/T\rceil$ para recuperar la variación total con error $O(T\delta)$ en cualquier fila, sin usar los nombres de las etiquetas. Las frecuencias se sortean independientemente de las clases y los dos recortes solo usan el sitio y sus dos grados.

Sea $a_i=1_{\mu_A(i)>\mu_B(i)}$. Pongo $G(i)=a_i\min(T,d_A(i)+d_B(i))$. Divido los $M$ modos de Fourier en bloques de $T$ consecutivos, completando el último con posiciones vacías. Selecciono una posición uniforme por bloque, con independencia de dos en dos, y si es vacía no tomo modo. Sea $\Pi$ la proyección sobre los modos seleccionados. Finalmente uso la prueba
$$
          f(i)=\max(0,\min(1,2\Re(\Pi G)(i)-1/2)).
$$
Para todo sitio $i$, por la media y la varianza de la contribución de cada bloque y por Parseval,
$$
  \mathbb E_\Pi(\Pi G)(i)=G(i)/T,\qquad
  \mathbb E_\Pi|(\Pi G)(i)-G(i)/T|^2
       \le T^{-1}\sum_{h\bmod M}|\widehat G(h)|^2
       =T^{-1}U|G|^2\le T\delta.                                     \tag{7a}
$$
Aquí $\widehat G(h)=M^{-1}\sum_i G(i)e(-hi/M)$. La varianza de un bloque se acota por su segundo momento sin centrar. Las contribuciones de distintos bloques no tienen covarianza. Si $a_i=0$ o si el grado total es al menos $T$, el objetivo $G(i)/T$ vale exactamente $a_i$. Para $a=0,1$ el error en el recorte de $2\Re z-1/2$ respecto de $a$ es a lo sumo $4|z-a|^2$, comprobando las tres partes lineales. En los demás sitios solo puede perderse ventaja si $a_i=1$, y su masa $\mu_A$ es $\le T\delta/(N_A/M)$. Como $a$ alcanza la variación, resulta
$$
    0\le \Delta-\mathbb E_\Pi(\mu_A-\mu_B)f
                   \le \left(8+\frac1{N_A/M}\right)T\delta.           \tag{7b}
$$
Se puede prescindir de la frecuencia cero en la proyección si se repone aparte su contribución constante cuando resulte seleccionada.

Para $T$ primo basta una lista previa corta, común a todas las filas. Numero sus bloques desde cero y represento el número de bloque $j$ en base $T$ mediante un vector $v_j$ de $d$ cifras, con $d$ mínimo no negativo tal que $T^d$ cubra el máximo número de bloques de cualquier fila. Se eligen uniformes un vector $u\in\mathbb F_T^d$ y un escalar $b$ independientes. La posición del bloque es $b+u\cdot v_j$ en $\mathbb F_T$. Para dos bloques distintos su diferencia es uniforme por una coordenada con coeficiente no nulo, y el primer valor es uniforme dado $u$. Con los mismos $T^{d+1}$ sorteos posibles se obtiene (7b) en media ponderada, aunque los resultados entre filas estén ligados. Algún sorteo da al menos la ventaja media.

Así, si $\bar\delta\to0$, se puede elegir $T\to\infty$ tan despacio que $T\bar\delta\to0$ y retener $\bar\Delta-o(1)$ con una proporción decreciente de modos. Este argumento vale para grados arbitrarios por fila sin exigir una realización simultánea. Para las clases simultáneas, el apartado siguiente muestra que $\bar\delta\to0$ ya fuerza $w\to0$ y la ventaja recuperada sería ella misma $o(1)$ por (3). El contraste de §2 muestra que, al retirar la condición sobre el soporte, puede desaparecer toda la ventaja de las proyecciones incluso cuando la variación está cerca de uno.

### 1.4. La recíproca con las clases verdaderas. Bastan el soporte solo o la variación sola

En lo que sigue importa sumar sobre las filas **de una misma elección en $[1,n]$**. Sea $R=A\cup B$. Pongo $d=D_P$, $y=D_R$ en el intervalo original, $a=(\alpha+\beta)/\pi_0$, y
$$
 h_0=E d1_{y>0}=s_P\bar\delta+o(1),\qquad
 Z_a=a^2 d(d-1)+y(y-1)-2ady .
$$
Por el mismo recuento de parejas de §1.1, $E Z_a=(a s_P-s_R)^2+o(1)=o(1)$. Entonces para todas las franjas fijas de §1.1
$$
 h_0\le w\le \max(1,1/(2a^2))(1+a)^2 h_0+o(1).                      \tag{7c}
$$
La primera desigualdad es puntual. Para la segunda, si $d,y>0$ se tiene la identidad
$$
 (1+a)^2d+ Z_a-(d+y-1)=(ad-y+1)^2.
$$
Si $dy=0$, entonces $Z_a\ge 2\min(1,a^2)(d+y-1)_+$. Multiplico $(1+a)^2d1_{y>0}+Z_a$ por el máximo de (7c) y tomo medias. Esto elimina cualquier hipótesis sobre la pérdida interna de las dos familias. Por ejemplo, **el soporte medio pequeño obliga a la variación media pequeña** en (3), incluso sin haberla supuesto al principio.

Para $\pi_0=\alpha+\beta$ se obtiene la constante mejor
$$
                         h_0\le w\le3h_0+o(1).                       \tag{7d}
$$
En efecto $3d1_{y>0}+Z_1/2-(d+y-1)_+$ vale
* $(y-d-1)(y-d-2)/2$ si $dy>0$,
* $(d+y-1)(d+y-2)/2$ si $dy=0$ y $d+y>0$,
* cero en el origen.

Los tres residuos son no negativos para grados enteros. Despreciar la integralidad empeoraría el factor de este cálculo.

**Nitidez con los datos de pares.** Para ver por qué se pierde algo en (7d), construyo un modelo que cumple exactamente las marginales de todas las etiquetas y cada probabilidad de dos aciertos, con $w/h_0\to3$. Solo para este ensayo $E$ será la esperanza en un espacio de probabilidad. No es una construcción aritmética. Escribo $p_i=1/i$ para $i\in P$, $r_j=1/j$ para $j\in R$, $s=\sum_i p_i$, $b=\sum_j r_j$ y $\lambda=\min(1,s/b)$. Doy las siguientes masas a los conjuntos exactos de aciertos.

* A cada pareja de $P$ doy el producto de sus dos pesos.
* Para cada pareja $j<k$ de $R$, doy $(1-\lambda)r_jr_k$ a la pareja sola y $\lambda r_jr_k p_i/s$ a cada terna con $i\in P$.
* Para cada $i,j$ de familias distintas doy a la pareja sola $p_i r_j(1-\lambda(b-r_j)/s)$.

Las masas son no negativas. La probabilidad de que acierten dos etiquetas cualesquiera ya es el producto correspondiente. Para cada etiqueta de peso $z$, la suma de las masas ya dadas que la contienen no supera la suma de sus incidencias de parejas, $\le z(s+b)<z$. Se completa su marginal con un acierto solitario y se completa la probabilidad con la configuración vacía, posible por $s+b<1$. Como $s,b\to\pi_0$, las parejas solas mixtas tienen masa total $o(1)$ y las ternas masa $\pi_0^2/2+o(1)$. Por tanto $h_0\to\pi_0^2/2$ y el residuo de (7d) tiende a cero. No se puede mejorar el tres por una desigualdad de esos datos solamente. No afirmo nitidez entre progresiones.

**Eliminar el coste del soporte.** Fijo ahora, por ejemplo,
$$
 (u_P,u_A,u_B)=(.37,.40,.47),\qquad
 (v_P,v_A,v_B)=(.37\exp((1+\sqrt2)/50),\ .40\exp(\sqrt2/50),\ .47\exp(1/50)).
                                                                        \tag{7e}
$$
Son franjas admisibles y $v_P<u_A<v_A<u_B$. Basta usar $\sqrt2<3/2$, $\exp(x)\le(1-x)^{-1}$ para $0\le x<1$ y la suma hasta grado seis de la serie de $\exp(1)$. Así $\pi_0=\alpha+\beta$ y $\alpha=\sqrt2\,\beta$. Para dos grados enteros $z_1,z_2\ge0$,
$$
 1_{z_1+z_2>0}\le |z_1^2-2z_2^2|=(z_1+\sqrt2\,z_2)|z_1-\sqrt2\,z_2|.
$$
En un sitio con visitas, el entero de la derecha es no nulo por irracionalidad de $\sqrt2$. Tomo la raíz cuadrada, aplico Cauchy con peso $d$ a $z_1=D_A,z_2=D_B$ y uso (2). Los dos factores en la cota de $h_0^2$ son $E d(D_A+\sqrt2 D_B)=2\pi_0\alpha+o(1)$ y $E d|D_A-\sqrt2 D_B|=2\pi_0\alpha\,\bar\Delta+o(1)$. Resulta
$$
 \boxed{\quad \bar\delta\le2\alpha\sqrt{\bar\Delta}+o(1),\qquad
   \frac{w^2}{36\pi_0^2\alpha^2}\le\bar\Delta+o(1).\quad}              \tag{7f}
$$
Por tanto en (7e) un margen en la variación sola, uno en el soporte solo, uno en su suma y uno en la pérdida son equivalentes en cuanto a positividad del límite inferior de los respectivos mínimos. Las cotas son por asignación y uniformes. La prueba de (7f) también funciona fila por fila para la primera desigualdad, usando los dos totales de (2). La comparación de (7c) exige todos los orígenes verdaderos elegidos simultáneamente.

### 1.5. Un solo detector de las filas que se calcula sin las clases de los visitantes

Para **cualquier** función $0\le f_p\le1$ en cada fila verdadera de $P$ escribo, en el intervalo original,
$$
 H(x)=\sum_{p\in P\,:\,X_p(x)=1} f_p((x-r_p)/p),\qquad
 \Phi=E H + E(d-H)y .
$$
En $y>0$ el sumando $H+(d-H)y$ es al menos $d$, pues $0\le H\le d$ e $y$ es entero. En los demás sitios es no negativo. Esto da $h_0\le\Phi$, con igualdad para $f_p=1_{y>0}$ en todos los sitios de cada fila. Por (2),
$$
 \Phi=s_P\overline{Uf_p}
  +s_P s_A\overline{1-\mu_A f_p}
  +s_P s_B\overline{1-\mu_B f_p}+o(1).                             \tag{7g}
$$

Construyo ahora $f_p$ solo con $P$. Antes de elegir las clases de $A,B$, tomo en los índices el bit $b_p(i)=1_{D_P(r_p+pi)\ge2}$, que dice si pasa por el sitio alguna otra fila de $P$. Con el mismo núcleo de (5) pongo
$$
 f_p(i)=\min\left(1,\frac{T}{M}\sum_{l=0}^{M-1} K_S(i-l)b_p(l)\right).
$$
Se puede tomar $S$ de las primeras $m$ frecuencias, sin ajuste. Por (5), $f_p\ge b_p$ y $Uf_p\le T U b_p$. En particular $H=d$ si $d\ge2$ y $E H\le T E d1_{d\ge2}\le2T E g_P$. Por otro lado $(d-H)y\le1_{d=1}y$. El sumando $1_{d=1}y$ y $g_P$ tienen soportes disjuntos y cada uno está acotado por $g_Q$. En definitiva,
$$
    \boxed{\quad h_0\le\Phi\le2T w,\qquad
           w\le 3\Phi+o(1)\quad\text{si }\pi_0=\alpha+\beta.\quad}     \tag{7h}
$$
En la última desigualdad se puede usar (7c) para las demás franjas. No se invoca la variación para este detector. En (7g) basta controlar los costes de las dos medidas **contra la misma prueba**. La estimación directa de la pérdida de respuesta de cada una es lineal en $w$ aun antes de sumar con el coste de la uniforme. Bajo $w=o(1)$ basta otra vez $T\to\infty$ con $Tw\to0$, y la prueba emplea $o(M)$ modos antes del recorte final, sin decidirlos a partir de las visitas ni conocer qué etiquetas aciertan en ellas.

Para $T$ fijo y $S$ prefijado según $M$, el mínimo de $\Phi$ sobre todas las clases se escribe exactamente
$$
 \Phi_*=\min_{\text{clases de }P}
       \left(E H+
        \sum_{q\in R}\min_{0\le z<q} E\big[(d-H)1_{x\equiv z\bmod q}\big]\right).
                                                                        \tag{7i}
$$
En efecto los visitantes se eligen por separado, con **una sola clase original** por primo en todas las filas. Si $w_*$ es el mínimo libre en $Q$, en (7e) se tiene $w_*/3-o(1)\le\Phi_*\le2T w_*$. Una minoración $\Phi_*\ge c-o(1)$ daría $\limsup\varepsilon_n\le \exp(-1-c/(2T))$ por la cuenta de §1.1. La recíproca cuantitativa de (7h) impide, por ejemplo, que una elección de prueba acertada fuerce respuestas casi completas con coste uniforme decreciente y a la vez pérdida global separada de cero.

Las minimizaciones por primo ya aparecen en [B-190 §§5–7](../recuperacion/informe.md) con una reconstrucción a partir de palabras más cortas. La evasión de los sitios con una sola etiqueta de $P$ aparece en [B-268 §1](../rectas_altas/informe.md) con otra franja que sobrepasa el exponente $1/2$, donde el redondeo por pareja no da aquí un error total decreciente. Lo específico de (7c)–(7i) es la recíproca a partir de una densidad de soporte media, incluso para detectores acotados arbitrarios en las filas, y su realización con un único filtro fijo de la tabla de $P$ sin datos de los visitantes. No empleo esos resultados como premisas ni mejoro el tamaño de las palabras de B-190.

## 2. Umbral exacto para listas de cambios de base

### 2.1. Clases verdaderas y observaciones posteriores

Para construir el ejemplo sorteo de forma independiente un resto uniforme $z_q$ **una sola vez en el intervalo original** para cada $q\in A\cup B$. No sorteo nuevos restos en los índices. En cada fila fija de (1) los restos inducidos siguen siendo uniformes independientes porque $q\ne p$. Entre filas no se supondrá independencia alguna. Los restos de $P$ se pueden decidir al final.

Uso la norma $\|f\|_j=(U|f|^j)^{1/j}$ y el producto $\langle f,g\rangle=U(f\overline g)$. Para $0\le t\le 1/2$ fijo, denoto
$$
 C_-=\{q\in C:q\le n^t\},\quad C_+=C\setminus C_-,\quad
 \alpha_t=\lim s_{A_-},\qquad \beta_t=\lim s_{B_-}.
$$
Así $\alpha_t=\max(0,\log(\min(t,v_A)/u_A))$ para $t>0$ y $\alpha_0=0$, con la misma regla en $B$. Sean $Z_a,Z'_b$ independientes de leyes de Poisson con medias $a,b$ respectivamente, incluidas las masas puntuales en cero para media cero. Defino
$$
 \mathcal V(t)=\frac12\mathbb E
     \left|\frac{Z_{\alpha_t}-\alpha_t}{\alpha}
                -\frac{Z'_{\beta_t}-\beta_t}{\beta}\right| .         \tag{8}
$$

Antes del sorteo se fija para cada $p,r$ una lista no vacía de transformaciones unitarias $V$ de $\mathbb C^M$ con
$$
                         \log \#\text{lista}\le n^{t+o(1)}             \tag{9}
$$
uniformemente. Puede usarse solo la identidad. El tamaño $k=k_{n,p,r}\ge1$ satisface $\max_{p,r} k/M\to0$. Tras ver todos los datos se elige $V$ de la lista y una prueba real $0\le f\le1$ en los índices tal que
$$
         (Vf)(i)=\sum_{j=1}^k c_j e(\theta_j i),\quad
                 \theta_j\in\mathbb R,\quad c_j\in\mathbb C.         \tag{10}
$$
Se permiten coeficientes nulos, cualquier separación de frecuencias y cualquier condicionamiento de la representación. Por ejemplo se pueden consultar $k$ armónicos $h/q$ elegidos entre **todos** los de la franja larga. Si se permite un cambio de base, (10) incluye las combinaciones de $k$ ejes de cualquier base ortonormal de la lista, tomando la unitaria que manda esa base a la de Fourier.

**Teorema.** Para cualquier sucesión de esas listas, con probabilidad tendente a uno y a la vez en todas las filas $p,r$,
$$
       \sup_{f\ {\rm de}\ (10)} |(\mu_A-\mu_B)f|
                         \le \mathcal V(t)+o(1).                     \tag{11}
$$
Hay listas deterministas con $\log\#\text{lista}=O(n^t)$ que alcanzan $\mathcal V(t)+o(1)$ en todas las filas con probabilidad tendente a uno, incluso con $k=1$. Las mismas clases satisfacen en todas las filas
$$
 \Delta=\mathcal V(v_B)+o(1)\ge\max(e^{-\alpha},e^{-\beta})-o(1),
 \qquad \delta=1-e^{-\alpha-\beta}+o(1).                            \tag{12}
$$
Los errores en probabilidad se entienden uniformes en las filas. Es decir, para cada tolerancia fija la probabilidad de excederla en alguna fila tiende a cero. Esto permite también fijar una sucesión de elecciones con errores que tienden a cero.

En particular $\mathcal V(u_A)=0$. Cualquier $t>u_A$ da $\mathcal V(t)>0$, por la varianza positiva dentro del valor absoluto. Entre $v_A$ y $u_B$ inclusive vale $\mathcal V(t)=e^{-\alpha}$, pues $\alpha<1$ y solo en cero es negativo $Z_\alpha-\alpha$. No se afirma la existencia de clases que funcionen a la vez contra todas las listas previas posibles. Una base escogida con libertad completa tras ver el ejemplo podría incluir el indicador óptimo como una dirección.

### 2.2. Dos herramientas probabilísticas

Para una función real acotada de variables independientes finitas escribo $F^{(q)}$ para lo que resulta de sustituir la variable $q$ por una copia independiente, manteniendo todas las demás. La esperanza $\mathbb E'_q$ promedia solo la copia. Usaré la implicación
$$
 \sum_q\mathbb E'_q(F-F^{(q)})_+^2\le V_0\quad\text{en todo resultado}
 \quad\Longrightarrow\quad
 \Pr(F-\mathbb E F\ge h)\le \exp(-h^2/(4V_0))\quad(h,V_0>0).           \tag{13}
$$
Doy la prueba del método de entropía. Para $Y>0$ se escribe $\operatorname{Ent}Y=\mathbb E(Y\log Y)-(\mathbb E Y)\log(\mathbb E Y)$. Es una función convexa del vector $Y$, ya que la segunda derivada en dirección $Z$ es $\mathbb E(Z^2/Y)-(\mathbb E Z)^2/\mathbb E Y\ge0$. La identidad de condicionar por todas las variables menos una da
$\operatorname{Ent}Y=\mathbb E\operatorname{Ent}_q Y+\operatorname{Ent}(\mathbb E_qY)$.
Por inducción y convexidad para intercambiar la media $\mathbb E_q$ con las entropías restantes,
$\operatorname{Ent}Y\le\sum_q\mathbb E\operatorname{Ent}_q Y$.
Con $Y=e^{\lambda F}$ aquí en notación exponencial real, $\lambda>0$, Jensen da
$\operatorname{Ent}_q Y\le\operatorname{Cov}_q(Y,\lambda F)$.
Simetrizando la covarianza con la copia y usando $1-\exp(-x)\le x$ para $x\ge0$ queda
$$
 \operatorname{Ent}_q Y\le\lambda^2\mathbb E_q\mathbb E'_q
                                   Y(F-F^{(q)})_+^2.
$$
Por tanto $\psi(\lambda)=\log\mathbb E\exp(\lambda F)$ cumple $(\psi(\lambda)/\lambda)'\le V_0$. Se integra desde cero, donde el cociente tiende a $\mathbb E F$, y se aplica Markov con $\lambda=h/(2V_0)$. Esto prueba (13).

Otra herramienta es la ley empírica de los grados de un número fijo de franjas disjuntas, también tras dividirlas en $C_-,C_+$. Para cada función fija $H$ de estos grados, de crecimiento a lo sumo polinómico, se cumple simultáneamente en todas las filas
$$
               U H(d_1,\ldots,d_l)=
              \mathbb E H(Z_1,\ldots,Z_l)+o(1)                       \tag{14}
$$
en probabilidad, para variables de Poisson independientes de medias iguales a las masas límite. En cada índice fijo se suman Bernoulli independientes de parámetros $1/q$. La distancia de una Bernoulli de parámetro $x$ a una Poisson de media $x$ es $x(1-e^{-x})\le x^2$, por las masas en cero, uno y el resto. Al tomar productos las distancias se suman como mayoración, por telescopar. Para la suma de las Poisson basta multiplicar sus series generatrices. Como $\sum 1/q^2=o(1)$ y $\mathbb E\exp(d_A+d_B)\le \exp((e-1)(s_A+s_B))$, se obtienen las medias de (14) por truncación, incluso para funciones de crecimiento polinómico.

Para la concentración, trunco a grado total $\le 5\log n$ y pongo cero fuera. El máximo absoluto es $O((1+\log n)^D)$ para algún $D$ fijo. Cambiar $z_q$ toca a lo sumo $2(M/q+1)$ sitios de la fila. Para $U H$ truncada y su opuesta, (13) vale con $V_0\ll (1+\log n)^{2D}\sum 1/q^2\ll (1+\log n)^{2D}/n^u$. Se puede unir sobre los $\le n^2$ pares $p,r$. Por la cota exponencial, con probabilidad tendente a uno no se ha truncado en ninguno de los $n$ sitios originales. Este argumento también controla promedios de colas polinómicas con umbral fijo y permite después hacer tender ese umbral a infinito. Las leyes de un solo sitio bastan para la media. No he supuesto independencia entre sitios.

Por (2) y (14), la media norma uno de las densidades de $\mu_A,\mu_B$ restadas da la igualdad de (12). Usando como pruebas la ausencia de $A$ o de $B$ se obtienen las dos desigualdades inferiores. Aplicar (14) al indicador de cualquiera de las dos visitas da el soporte de (12). En el intervalo entero la pérdida de $A\cup B$ dividida por $n$ tiende a
$$
                 \alpha+\beta-1+e^{-\alpha-\beta}>0.                 \tag{15}
$$
En efecto, para cualquier $p$ basta promediar en sus $p$ clases con pesos $M/n$, que suman uno. Luego (15) es cota inferior para $w$ sea cual sea la decisión en $P$. Con los extremos fijos del ejemplo hay soporte macroscópico y pérdida positiva. Se pueden hacer la densidad de (12) y la cota inferior de (15) tan pequeñas como se quiera al fijar franjas estrechas, pero no se anulan al crecer $n$ para unas mismas franjas.

## 3. Cuánta energía recoge una parte pequeña de una base

Para una base ortonormal $\mathcal E=(e_j)_{j<M}$, con la media $U$ en el producto escalar, escribo
$$
 Z_k(G,\mathcal E)=\max_{|J|\le k}
                \left(\sum_{j\in J}|\langle G,e_j\rangle|^2\right)^{1/2}.
$$
Equivale a maximizar la parte real del producto escalar con vectores de norma dos uno que usan a lo sumo $k$ ejes. Es subaditiva y $Z_k(G,\mathcal E)\le\|G\|_2$.

### 3.1. La coherencia de las clases, incluidas las no elegidas

Trabajo primero en una sola fila. Sea $\mathcal Q$ cualquier subconjunto de las etiquetas visitantes con $q\ge Y$, $q\le M$, $M/Y^2=o(1)$ y $\sum 1/q=s=O(1)$. Denoto por $X_{q,z}$ el indicador de la clase $z$ en los índices, y por $X_q$ la elegida uniformemente, de forma independiente para cada $q\in\mathcal Q$. En este apartado esos indicadores se refieren a los índices, no a $[1,n]$. Sea $W$ un peso determinista complejo con $|W|\le1$. Para cualquier base determinista se cumple
$$
 G=W\sum_{q\in\mathcal Q}(X_q-1/q)
 \quad\Longrightarrow\quad
 \mathbb E Z_k(G,\mathcal E)^2\ll M/Y^2+\sqrt{k/M}.                   \tag{16}
$$
La constante solo necesita una cota para $s$.

Para verlo fijo $e_j$, pongo $w_j=\overline W e_j$, $\|w_j\|_2\le1$, y considero
$$
 \xi_{qj}=\langle X_q-1/q,w_j\rangle,\qquad
 v_j=\sum_q\mathbb E|\xi_{qj}|^2=\mathbb E|\langle G,e_j\rangle|^2 .
$$
En la matriz $C_{il}=\mathbb E G(i)\overline{G(l)}$ la diagonal está acotada por $s$. Para $i\ne l$,
$$
 |C_{il}|\le\sum_{q\mid i-l,\ q\in\mathcal Q}\frac1q+\sum_q\frac1{q^2}
                   \le(1+s)/Y.
$$
Solo cabe un divisor de la franja. Parseval en las dos variables, reteniendo la diagonal en la base nueva, y Parseval en una variable, dan
$$
 \sum_j v_j^2\le M^{-2}\sum_{i,l}|C_{il}|^2\ll 1/M,\qquad
 \sum_j v_j\le s.                                                     \tag{17}
$$

El paso delicado es que $v_j$ no controla un cuarto momento si alguna clase es casi paralela al eje. Para cada $j$ marco **todos** los pares $q,z$ con
$|\langle X_{q,z},w_j\rangle|>2/\sqrt M$.
Si hay $l$ marcas, la matriz de Gram de sus indicadores tiene diagonal $\le2/Y$ y módulos fuera de ella $\le1/M$. Dos clases del mismo primo son disjuntas y dos de primos distintos se cortan como máximo una vez. Por Cauchy en la suma de los módulos de los coeficientes, la norma al cuadrado de una combinación lineal de indicadores marcados es $\le(2/Y+l/M)$ veces la suma de los cuadrados de sus coeficientes. Por dualidad
$$
       \frac{4l}{M}\le\sum_{\rm marcas}|\langle X_{q,z},w_j\rangle|^2
             \le 2/Y+l/M,\qquad l\le 2M/(3Y).                         \tag{18}
$$
Como cada marca sale con probabilidad $1/q\le1/Y$ y $|\langle 1/q,w_j\rangle|\le1/Y=o(M^{-1/2})$, se sigue
$$
 \sum_q\mathbb E\big[|\xi_{qj}|^2 1_{\rm marcada}\big]\ll Y^{-2}.      \tag{19}
$$

Divido cada $\xi_{qj}$ en su parte marcada y la restante, centrando ambas por separado. Sus sumas en $q$ se denotan por $L_j$ y $R_j$, de modo que $L_j+R_j=\langle G,e_j\rangle$. Por independencia $\mathbb E|L_j|^2\ll Y^{-2}$. Los sumandos centrados de $R_j$ tienen módulo $\le6/\sqrt M$ para $M$ grande y sus varianzas suman a lo sumo $v_j$. En el cuarto momento solo pueden sobrevivir una etiqueta repetida cuatro veces y los tres emparejamientos de dos etiquetas. Por tanto
$$
 \mathbb E|R_j|^4\le 36v_j/M+3v_j^2,\qquad
 \sum_j\mathbb E |R_j|^4\ll1/M.                                       \tag{20}
$$
Incluso para los $k$ ejes elegidos al final se paga a lo sumo
$2\sum_j|L_j|^2+2\sqrt{k\sum_j|R_j|^4}$. Tomar esperanzas prueba (16). La retirada (18) es distinta de excluir un punto alto en la fila. Permite, por ejemplo, que la base se haya construido con indicadores completos de clases ofrecidas antes del sorteo.

### 3.2. Recortar antes de proyectar

Para dos conjuntos disjuntos de etiquetas que cumplen las mismas cotas, sean $d_1,d_2$ sus grados en la fila y $H:\mathbb N_0^2\to\mathbb C$ una función fija acotada, de módulo a lo sumo $B$. Entonces, uniformemente en la base,
$$
        \mathbb E Z_k(H(d_1,d_2)-\mathbb E H(d_1,d_2),\mathcal E)
                 =o(1)\qquad(k=o(M)).                                \tag{21}
$$
La media restada es la misma en todos los sitios.

Fijo un entero $R$ grande. En cada conjunto separo las etiquetas en a lo sumo $R$ grupos de masa recíproca $O(1/R)$, por ejemplo asignando cada nueva etiqueta al grupo de menor masa entre $R$, pues la carga máxima es $\le s/R+1/Y$. Sea $Z_j$ el grado de cada grupo y $a_j$ su masa. Para no confundirlo con la norma $Z_k(G,\mathcal E)$, aquí $Z_j$ sin argumentos es una función de los sitios. En un sitio fijo los $Z_j$ son independientes. En la caja booleana de los grupos tomo el valor de $H$ de las dos sumas correspondientes. Extiendo multilinealmente a los $Z_j$ enteros, es decir, en cada vértice $\epsilon$ uso el peso
$$
              \prod_{\epsilon_j=1}Z_j\prod_{\epsilon_j=0}(1-Z_j).
$$
Esta extensión $\widetilde H$ coincide con $H$ cuando todos los $Z_j\le1$. La probabilidad de lo contrario es $O(\sum_j a_j^2)=O(1/R)$ por el segundo momento factorial. Además
$$
 |\widetilde H|^2\le B^2\prod_j(1+4Z_j(Z_j-1)),\qquad
 \mathbb E\prod_j(1+4Z_j(Z_j-1))\le\exp(4\sum_j a_j^2)=1+O(1/R).
$$
El producto vale uno fuera del suceso de colisión, así que su media restringida a la colisión también es $O(1/R)$. Queda $\mathbb E\|H-\widetilde H\|_2^2=O(B^2/R)$ y lo mismo al centrar.

Al expandir en $Z_j-a_j$, la extensión centrada es una suma de un número acotado en función de $R$ de productos no vacíos de factores distintos, con coeficientes acotados en función de $R,B,s$. Cada producto se escribe $(Z_j-a_j)W$ con $W$ independiente de los restos del grupo $j$. Para $W1_{|W|\le L_0}$ se condiciona en los demás grupos y se aplica (16) tras dividir por $L_0$. La parte omitida tiene esperanza de norma dos al cuadrado $O_R(L_0^{-2})$, por independencia en cada sitio y los cuartos momentos acotados de los grados de grupo, que se siguen de la cota exponencial de §2.2. Tomo el límite superior con $R,L_0$ fijos, luego $L_0\to\infty$ y al final $R\to\infty$. Esto prueba (21).

### 3.3. Muchas bases y todas las filas a la vez

Usaré (21) con las etiquetas $A_+,B_+$ de §2 para $t$ fijo. Para cualquier función fija $H$ de crecimiento a lo sumo polinómico y $k=o(M)$ uniformemente, con probabilidad tendente a uno
$$
 \boxed{\quad
 \max_{p,r,\mathcal E} Z_k(G,\mathcal E)=o(1),\qquad
 G=H(d_{A_+},d_{B_+})-\mathbb E H(d_{A_+},d_{B_+}).
 \quad}                                                               \tag{22}
$$
La base se elige de una lista como (9) por fila. Estas listas pueden incluso fijarse después de observar todas las clases de $A_-,B_-$, antes de sortear las restantes. En la prueba se condiciona en esas clases si hace falta.

Primero trato $H$ de módulo $\le B$ y nula para grado total $>L_0$ fijo. Para $F=Z_k(G,\mathcal E)$ tomo en cada resultado un vector $f$ que realiza el máximo en su forma lineal real, con $\|f\|_2=1$. Al sustituir un resto por su copia, para acotar $F-F^{(q)}$ por arriba se puede seguir usando ese vector en la copia. Con $d$ el grado total de las etiquetas utilizadas, $X_q$ la clase actual y $X'_q$ la nueva,
$$
 (F-F^{(q)})_+\le2B\left(U |f|X_q1_{d\le L_0+1}+U |f| X'_q\right).
$$
En efecto retirar el antiguo acierto cuando $d>L_0+1$ no cambia el valor nulo. Por Cauchy, $(U |f|X_q1_{d\le L_0+1})^2\le(2/q)U |f|^2X_q1_{d\le L_0+1}$. Para la clase nueva la misma estimación sin el indicador y la media de la copia dan $\le 2/q^2$. Así, cuando $q\ge Y$ en las etiquetas utilizadas,
$$
         \sum_q\mathbb E'_q(F-F^{(q)})_+^2
                 \le 16B^2 (L_0+1+s)/Y.                            \tag{23}
$$
Es importante pagar las salidas **en las clases actuales** y las entradas promediando la nueva. Sumar los peores cambios posibles para ambas partes perdería el exponente.

Fijo $\eta>0$ y retiro de las etiquetas $+$ las que tengan $q\le n^{t+\eta}$. Su masa es $O(\eta)+o(1)$ por §1 y su unión en cada fila cuesta a lo sumo esa proporción más $o(1)$ por (2). Cambiar el campo centrado cuesta $O(B\sqrt{\eta})+o(1)$ en norma dos, determinísticamente. Si quedan etiquetas, (21), (23) y (13) con $Y=\max(n^u,n^{t+\eta})$ dan para cada tolerancia fija $h>0$ un error de probabilidad $\le\exp(-c_{h,B,L_0} n^{t+\eta})$ para superar $h$ en el nuevo $F$, eventualmente. Se paga (9) y un factor $\le n^2$ por las filas. El caso sin etiquetas tiene campo centrado cero. Tomar $\eta$ suficientemente pequeño para cada tolerancia prueba (22) para esta truncación.

Finalmente se elimina $L_0$ por (14) aplicado a la cola al cuadrado, con las cotas exponenciales de un sitio para las medias. El error en $Z_k$ está controlado en todas las bases por la misma norma dos, sin otra unión probabilística. En realidad (22) vale simultáneamente para **toda** función $H$ dominada en módulo por un mismo polinomio fijo de $1+d_1+d_2$. En grado total $\le L_0$ se aplican los controles a los finitos indicadores de cada pareja de grados y se suman con coeficientes acotados, aun elegidos al final. Para la parte restante se usa la misma cola polinómica. Al seleccionar $H$ después del sorteo se resta siempre la media que correspondería a esa función fijada en el modelo independiente de un solo sitio, sin condicionar en su selección.

## 4. Del muestreo ortogonal a cualquier conjunto de frecuencias

Elijo en la lista de (22), por cada $V$ de (9), las bases que $V$ manda a la de Fourier de $M$ puntos y a los ejes de coordenadas, respectivamente. Duplicar el tamaño de la lista no altera (9). Para $G$ como en (22) se tiene en probabilidad
$$
 \max_{p,r,V}\,
 \sup_{\|f\|_2\le1,\ Vf\ {\rm como\ en}\ (10)}
                         |\langle G,f\rangle|=o(1).                   \tag{24}
$$
Aquí $f$ puede ser compleja. No se discretizan las frecuencias $\theta_j$. La clave es pasar a una matriz de Hankel restringida y tratar los bordes aparte.

Pongo $g=VG$, $b=Vf$ y, para $1\le m\le M/2$, tomo las matrices
$$
 \mathcal H(g)=(g(i+j))_{0\le i\le M-m,\ 0\le j<m},
              \qquad \mathcal H(b)\quad\text{análoga}.
$$
Sea $r_l$ el número de representaciones de $l=i+j$ en el rectángulo. Se tiene $r_l=m$ salvo en los dos bordes de longitud $m-1$, denotados en conjunto por $E_m$, y $0\le r_l\le m$. La segunda matriz tiene rango a lo sumo $k$ al separar $e(\theta(i+j))$ como producto. El argumento vale igualmente para toda $b$ que cumpla esa cota de rango en los rectángulos utilizados.

Sea $Z=Z_k(g,\mathcal E_{\rm Fourier})$. Con $\|\cdot\|_{\rm HS}$ la norma de suma de cuadrados de entradas, toda proyección ortogonal $\Pi$ de rango $\le k$ en el espacio de columnas de altura $M-m+1$ satisface
$$
             \|\Pi\mathcal H(g)\|_{\rm HS}\le M Z.                    \tag{25}
$$
En efecto, se añaden ceros a la proyección en las coordenadas restantes de la altura $M$, y se reponen las columnas restantes de $(g(i+j\bmod M))_{i,j<M}$. Reponerlas solo añade cuadrados. Con $\widehat g(h)=M^{-1}\sum_l g(l)e(-hl/M)$, esta matriz completa es la suma de las matrices
$M\widehat g(h) v_h v_h^{\mathsf T}$ con $v_h(i)=M^{-1/2}e(hi/M)$. Son vectores ortonormales para el producto euclídeo de conteo. Tras la proyección la norma al cuadrado es
$M^2\sum_h|\widehat g(h)|^2\|\Pi v_h\|_{\rm eucl}^2$.
Los pesos están entre cero y uno y suman a lo sumo $k$, lo que da (25).

Tomo la proyección sobre las columnas de $\mathcal H(b)$ y observo que $\|\mathcal H(b)\|_{\rm HS}^2\le mM\|b\|_2^2$. El producto escalar de matrices dividido por $mM$ reproduce el de las señales con peso $r_l/m$. Por Cauchy en el producto de matrices y en los bordes,
$$
 |\langle g,b\rangle|
 \le\left(\sqrt{M/m}\,Z+\|g1_{E_m}\|_2\right)\|b\|_2 .                \tag{26}
$$
Si el máximo de $Z$ de todas estas filas y transformaciones está acotado por $a_n\to0$ con probabilidad tendente a uno, tomo $m=\max(1,\lceil a_n M\rceil)$. Se puede suponer $a_n>0$. El primer término es a lo sumo $\sqrt{a_n}$ y el segundo tiende a cero en probabilidad por (22) en los ejes de coordenadas con hasta $2m=o(M)$ de ellos. Esto prueba (24) sin exigir independencia de $V$ y del $f$ elegido al final. El número $a_n$ puede tomarse determinista por la formulación con tolerancias de §2.1.

## 5. Demostración del umbral y de su optimalidad

Uso las densidades de las medidas sobre los índices. Por (2),
$$
 \frac{d_A}{N_A/M}-\frac{d_B}{N_B/M}
     =g_-+g_++o_{L^1(U)}(1),\qquad
 g_\pm=\frac{d_{A_\pm}-s_{A_\pm}}{\alpha}
             -\frac{d_{B_\pm}-s_{B_\pm}}{\beta}.                      \tag{27}
$$
En efecto cada grado tiene media acotada y los dos términos constantes que se restan en total difieren en $o(1)$. Se conserva (27) en norma dos con probabilidad tendente a uno por (14). La parte $g_+$ es de la forma (22). Por (24) da $o(1)$ en todas las pruebas de (11). En $g_-$,
$$
          Ug_-=o(1),\qquad \tfrac12 U|g_-|=\mathcal V(t)+o(1)
$$
por (2), (14) y las masas límite. La mayor contribución en módulo de cualquier $0\le f\le1$ es el máximo de las dos masas de las partes positiva y negativa. Esto demuestra (11).

Para la otra dirección, por cada fila se enumeran antes del sorteo **todas** las elecciones de las clases de $A_-,B_-$. El logaritmo de su número es a lo sumo $\sum_{q\le n^t}\log q=O(n^t)$, incluso sin enumerar de forma económica. Por cada una se forma $f=1_{g_->0}$ usando sus restos y la fila. Si no es nula, basta incluir una unitaria que manda $f/\|f\|_2$ a la constante uno, completando bases ortonormales. Si es nula puede usarse la identidad. Con la opción verdadera se consigue $Ug_- f=\mathcal V(t)+o(1)$ y se conserva $Ug_+ f=o(1)$ por el control simultáneo anterior para esta misma lista. En el caso $\mathcal V(t)=0$ la prueba cero basta. Esto prueba la afirmación con $k=1$.

La obstrucción de (11) a $t=u_A$ se mantiene incluso si los cambios de base se escogen tras leer una palabra con a lo sumo $n^{u_A+o(1)}$ bits arbitrarios de la asignación, pues basta ofrecer de antemano todos los resultados de esa lectura. No se cobra en ese cómputo la selección final de las $k$ frecuencias ni sus coeficientes. En cambio, a $t=v_B$ se puede incluir directamente el mejor indicador de la variación total. La ley (8) mide también los valores intermedios de este coste.

**Elección simultánea frente al rango.** Se puede fijar una misma sucesión de clases frente a **todas** las sucesiones $k=o(M)$ de un ensayo con listas dadas. Detallo el orden de los cuantificadores. Para la parte alta de (24) o el exceso en (11), llámese $D_n(\lambda)$ al supremo no negativo del error sobre las filas con hasta $\max(1,\lfloor\lambda M\rfloor)$ modos en cada una. Para cada $j\ge1$ existe $\lambda_j>0$ con
$$
       \limsup_n\Pr(D_n(\lambda_j)>1/j)<2^{-j-2}.
$$
Si no existiera, tomando $\lambda=1/l$ y una subsucesión creciente en $l$ con probabilidad al menos $2^{-j-3}$ se contradiría lo demostrado para esa sucesión de rangos, completándola con rango uno en los demás tamaños. Para cada $J$ fijo se pueden imponer a la vez los controles $j\le J$ con probabilidad al menos $1/2$ para $n$ grande, y a la vez (12), (14) con error $1/J$ para un número finito de campos, pues estos últimos sucesos tienen probabilidad tendente a uno. Hago crecer $J$ despacio y fijo elecciones favorables. En ellas, si $k/M\to0$ uniformemente, se cumple eventualmente la cota $1/j$ para cada $j$ fijo. El mismo argumento permite un número finito de listas y las cotas polinómicas de §3.3 con parámetros enteros hasta $j$ en el ensayo $j$. La construcción no intercambia con el sorteo una elección arbitraria de las listas.

## 6. Proyección y recorte

### 6.1. Orden de las operaciones

Tomo las mismas clases aleatorias y el nivel $t=u_A$, de modo que no hay etiquetas en $A_-,B_-$. En cada fila considero como entrada $G$ uno de los campos siguientes centrados por su media de un sitio bajo el sorteo,
$$
 d_A,\quad d_B,\quad \min(d_A,T),\quad\min(d_B,T),\quad
                     H(d_A,d_B).                                     \tag{28}
$$
Los techos se eligen al final. Para la última opción se admiten todas las funciones con una misma cota polinómica fija, incluida la entrada de §1.3. También sirve centrar por la propia media en la fila por (14) y el argumento de colas de §3.3.

Se elige una unitaria de la lista (9), después un subespacio engendrado por hasta $k=o(M)$ ondas de frecuencias reales libres en esas coordenadas y se proyecta ortogonalmente la entrada transformada en él. La norma dos de la proyección tiende a cero uniformemente por (24), pues se obtiene maximizando el producto escalar con vectores unitarios del subespacio. Se puede aplicar después cualquier contracción lineal, incluido deshacer la unitaria. En el caso de Fourier ortogonal se admite por tanto cualquier multiplicador de módulo a lo sumo uno en los modos retenidos.

Para una cantidad fija de salidas así obtenidas $R_1,\ldots,R_j$ se permite una función final $f$ con valores en $[0,1]$ que satisfaga, para alguna constante de fila $c$ y una cota $C$ fija,
$$
                 |f(i)-c|\le C\sum_{l=1}^j|R_l(i)|.                  \tag{29}
$$
Esto incluye aplicar una función Lipschitz acotada tras reponer constantes, por ejemplo el recorte de (5) para $S-S$ de tamaño $o(M)$. Su valor sobre las constantes es $c$. En todos estos casos
$$
        |(\mu_A-U)f|+|(\mu_B-U)f|=o(1)                               \tag{30}
$$
en todas las filas. En efecto $\|f-c\|_2=o(1)$ y las densidades de las dos medidas tienen norma dos acotada por (2) y (14). Esto incluye el recorte de los picos **antes** de la selección de frecuencias y el de la suma **después** de proyectar. El límite se conserva ante la mejor selección después de ver el perfil, en contraste con el valor límite uno de cada sumando para (5) bajo las hipótesis de (6) con $\bar\delta,\bar\Delta\to0$ y $T\bar\delta\to0$, esta vez en la media ponderada.

### 6.2. Tres fronteras del enunciado

**Una proporción fija de modos.** En el mismo ejemplo, fijado $0<\lambda\le1$, se puede distinguir a las dos medidas usando $\lceil\lambda M\rceil$ ejes de cualquier base y el recorte final. Escribo $g=d_A/(N_A/M)-d_B/(N_B/M)$. Por (14),
$$
            \|g\|_2^2\to1/\alpha+1/\beta,\qquad \|g\|_4=O(1)
$$
uniformemente con probabilidad tendente a uno. Sea $h$ la proyección de $g$ en los ejes de coeficientes de módulo mayor, en ese número. Entonces $U(g\Re h)=\|h\|_2^2\ge\lambda\|g\|_2^2$. Cambiar $\Re h$ por su recorte a $[-D,D]$ cuesta en ese producto a lo sumo
$$
       \|h\|_2\|g\|_4\,U(|h|>D)^{1/4}
              \le\|h\|_2^{3/2}\|g\|_4 D^{-1/2}.
$$
Basta $D$ fijo suficientemente grande según las franjas y $\lambda$. Sumando $D$ al recorte y dividiendo por $2D$ se obtiene una prueba en $[0,1]$ de ventaja fija. Se puede usar (28) en combinación lineal, ya que las normalizaciones son acotadas y los términos constantes de la combinación centrada difieren en $o(1)$ de los requeridos por (2). El coste $o(1)$ se conserva por contracción. Esta frontera se refiere a proyección con recorte final, no a que el resultado recortado sea de la forma (10).

**Todos los armónicos exactos.** Las fracciones $h/q$, $q\in A$, $1\le h<q$, son distintas módulo uno. Hay $\sum_{q\in A}(q-1)\gg n^{2u_A}$ por $|A|\ge n^{u_A}s_A$, más que $M$ por (2). Cualesquiera $M$ de ellas forman una base de las señales en (1), por el determinante de Vandermonde de los nodos $e(h/q)$. La proyección ortogonal sobre todas ellas no filtra nada. Ni esto ni (24) evalúan operadores que sumen sin control de norma los términos de una expansión redundante.

**Umbrales por etiqueta.** (29) impone un control sobre la salida, sin umbrales de pendiente creciente aplicados por separado a cada onda antes de sumar. Para apreciar la diferencia, sea $r_q$ el origen inducido en (1). Se tiene exactamente
$$
 1_{i\equiv r_q\ (q)}
   =\left(1-q^2\left(1-\Re e((i-r_q)/q)\right)\right)_+ .
$$
En efecto $1-\cos(2\pi y)\ge 8\|y\|_{\mathbb R/\mathbb Z}^2$. Con una onda por etiqueta se reconstruyen así todos los grados y la prueba óptima, en cualquier asignación. Por (2) son $o(M)$ ondas. Este contraensayo descarta extender la conclusión de (30) solo por contar frecuencias si se quitan las condiciones de la proyección y del recorte.

### 6.3. Relación con los ensayos anteriores

[B-273](../energia_breve/alcance.md) y [B-289](../maximo_primos/alcance.md) estudian una señal en el intervalo original y operadores con una selección previa o una lista de mitades. La distinción entre los centros y las ventanas también importa en [B-275](../ondas_exactas/alcance.md). Aquí se evalúan visitas de **clases reales**, la selección final de las frecuencias es libre y el intervalo es el de los índices, donde los productos de dos módulos superan la longitud. No he usado sus cotas de operadores ni trasladado al presente dominio los ejemplos de señales libres. La cuenta de un centro de [B-339 §7](../union_escalas/informe.md) ofrece otro contraste. Con una clase por primo pasando por un sitio común de la fila, ese sitio hace enorme el segundo momento y lleva masa a lo sumo $|C|/N_C=o(1)$ de las visitas. En (12) ni siquiera hay que explotar un pico de ese tipo, pues los cuartos momentos de las dos densidades permanecen acotados.

Para las franjas (7e), se pueden ofrecer de antemano todas las pruebas de §1.5 en cada fila. Su lista tiene logaritmo a lo sumo $\sum_{p\in P}\log p=O(n^{v_P})$ con $v_P<u_A$. Cada prueba no nula se puede hacer corresponder con la constante por una unitaria tras dividir por su norma dos. Aplicar (24) por separado a los dos grados centrados, con $t=u_A$ y $k=1$, da en la construcción del §2
$$
       (\mu_A-U)f_p=o(1),\qquad (\mu_B-U)f_p=o(1)
$$
uniformemente **incluso eligiendo todas las clases de $P$ al final**. También se puede elegir entonces $T$ entre los enteros permitidos, pues solo multiplica el tamaño de la lista por $O(n)$ si $S$ son las primeras $m$ frecuencias. Por tanto las dos distribuciones de prueba del §2 incumplen la concentración común necesaria en §1.5. Por (7g) su $\Phi$ es al menos $\pi_0(\alpha+\beta)-o(1)$, pues $\alpha+\beta<1$. Esta obstrucción para usar solo las ondas como minorante de la variación **no refuta** el ensayo de (7i).

**Qué queda.** El primer fallo de usar una proyección sobre pocas ondas como minorante universal de la variación es (11) con la identidad, incluso anulando la restricción de separación de frecuencias. Para los operadores de §6.1 ocurre lo mismo tras recortar. La obstrucción deja abierta la estrategia conjunta de usar el soporte o explotar la pérdida global pequeña. En ese régimen (6) da respuesta casi máxima para una prueba elegida de antemano, de la misma manera en los dos lados. No da el tope de (7) ni se ha probado que el régimen sea realizable. En (7e) la obstrucción tampoco autoriza a inferir que la variación pueda tender a cero, pues el soporte del ejemplo tiene densidad positiva. No se mejora $1/e$.

## 7. Un paso aritmético sin minimizar en los visitantes

Para el siguiente intento se puede quitar también la elección de las clases que minimizan en (7i). Aquí doy la reducción con el coste de todas las repeticiones. Basta en §1.5 el bit mismo $f_p=b_p$, permitido asimismo por la fórmula con $T=1$, $S$ el grupo entero y el núcleo concentrado en cero. También sirve el detector de ese apartado con $T$ fijo. Uso $R=A\cup B$, $s_0=\alpha+\beta$ y
$$
 L_p(x)=X_p(x)(1-f_p((x-r_p)/p)),\qquad
 L(x)=\sum_p L_p(x)=d(x)-H(x),\qquad
 h=E H,\quad l=E L,\quad t=E Ly.
$$
Se entiende $L_p=0$ fuera de la clase. Las $L_p$ están en $[0,1]$ y son disjuntas, pues en los cruces de $P$ el detector vale uno. Para el bit, $L=1_{D_P=1}$. En todo caso $l=\pi_0-h+o(1)$ y $\Phi=h+t\le2T w$.

Escribo $G_p=E L_p-L_p$ y $G=\sum_p G_p=l-L$. Considero la suma **con signo**
$$
 \mathcal T=
 \sum_{q\in R}\frac{q^2}{n^3}
 \sum_{\substack{x_1,x_2,x_3\in[1,n]\ \text{distintos}\\
             q\mid\gcd(x_1-x_2,x_1-x_3)}}
 \;\sum_{\substack{p_1,p_2,p_3\in P\ \text{distintos}}}
                \prod_{j=1}^3 G_{p_j}(x_j).                         \tag{31}
$$
Las ternas de ambas sumas son ordenadas. No se usa clase alguna de $q$. Aunque cada máximo común divisor es a lo sumo $n$, puede tener dos divisores primos de $R$. Se cuentan ambos. La suma admite el siguiente intervalo de control
$$
 \boxed{\quad \mathcal T\ \ge\
   \pi_0^3 s_0-(1+3\pi_0^2)\Phi-o(1),\qquad
   h=o(1)\ \Longrightarrow\ \mathcal T\le \pi_0^3(1-\pi_0)+o(1).\quad}   \tag{32}
$$
Así bajo pérdida pequeña se necesitan tres sitios y tres etiquetas distintos en la misma prueba, aun quitando todas las diagonales. El término $G_p$ incluye el centrado aun fuera de la clase, de modo que (31) no es un recuento de tres aciertos sin signos.

### 7.1. Energía disponible

Para $q\in R$ uso $T_q F(z)=q E F(x)1_{x\equiv z\bmod q}$ y $C_q=T_q G$. Sea $V=\sum_{q\in R} q^{-1}\sum_{z\bmod q} C_q(z)^2$. Entonces
$$
 V\le l(1-l)-l^2(1-\pi_0)^2/\pi_0+o(1).                            \tag{33}
$$
En efecto, para todas las frecuencias $j/q$ con $q\in P\cup R$ y $1\le j<q$, la suma de los cuadrados de los coeficientes $E G(x)e(-jx/q)$ es $\le(1+o(1)) E G^2$. Para comprobarlo, las frecuencias distintas distan al menos $n^{-2v}$ en el círculo. La matriz de Gram de sus ondas para la media $E$ tiene diagonal uno y, por la suma geométrica, módulos fuera de ella a lo sumo $1/(2n\|\theta-\theta'\|_{\mathbb R/\mathbb Z})$. Cada fila suma fuera de la diagonal $O(n^{2v-1}\log n)=o(1)$ en módulo absoluto, ordenando por distancia en cada sentido. La desigualdad $2|ab|\le |a|^2+|b|^2$ y la dualidad dan la cota. Se aplica $E G^2\le l(1-l)$.

Por Parseval módulo $q$, la parte de $R$ de esta suma es exactamente $V$ ya que $E G=0$. La parte de $P$ es al menos $l^2(1-\pi_0)^2/\pi_0-o(1)$. En efecto $E G D_P=l(E D_P-1)$ pues $D_PL=L$. En la expansión de $D_P-s_P$ en las frecuencias de $P$ la suma de los módulos al cuadrado de los coeficientes es $\sum_{p\in P}(p-1)/p^2\le s_P$, y basta aplicar Cauchy. Esto prueba (33).

### 7.2. Sacar las diagonales

Por (1) y el resto chino, para $q\in R$,
$$
 -h-o(1)\le C_q(z)\le l+o(1),\qquad
 |T_q G_p(z)|\ll 1/p,                                               \tag{34}
$$
uniformemente. Para la primera se usa $T_q L\le T_q D_P=s_P+O(n^{2v-1})$. Para la segunda, $T_q L_p\le1/p+O(q/n)$ y $pq=o(n)$.

Expando $\sum_q q^{-1}\sum_z C_q(z)^3$. Para eliminar los términos con dos etiquetas iguales se estima la suma **tras sumar en la tercera etiqueta**. Cada coincidencia de dos índices de etiqueta cuesta en módulo a lo sumo
$$
 \sum_{q\in R}\frac1q\sum_z |C_q(z)|\sum_{p\in P}|T_q G_p(z)|^2
             \ll n^{-u}\sqrt{|R|V}=o(1)
$$
por (33), (34). Las tres etiquetas iguales, a reponer en inclusión y exclusión, cuestan $O(|R|n^{-2u})=o(1)$. Tras esto, al expandir en sitios se puede tomar valor absoluto para quitar dos o tres sitios iguales. En todo $x$ se tiene $\sum_p |G_p(x)|\le l+L(x)\le 2$. Para cada $q$ hay $O(n^2/q)$ ternas con alguna repetición de sitio y la misma clase módulo $q$. Con el peso de (31) cuestan en total $O(\sum_{q\in R}q/n)=o(1)$. Resulta
$$
                    \mathcal T=\sum_q\frac1q\sum_z C_q(z)^3+o(1).   \tag{35}
$$

### 7.3. Umbral y primer ensayo siguiente

El lado superior de (32) sigue de (33)–(35) porque para $h=o(1)$ se tiene $l=\pi_0+o(1)$ y $V\le\pi_0^2(1-\pi_0)+o(1)$. Para el inferior, la parte negativa de los cubos cuesta a lo sumo $(h+o(1))V\le h+o(1)$. Con las clases verdaderas de los visitantes se tiene
$$
 \sum_{q\in R} C_q(z_q)/q=E G y=l s_R-t+o(1).
$$
Por convexidad de la parte positiva al cubo, la parte positiva en (35) es al menos $s_0(\pi_0-h-t/s_0)_+^3-o(1)$. Usar la tangente en $\pi_0$ y $s_0<1$ prueba (32).

El **siguiente ensayo** sería acotar (31) para el bit $f_p=b_p$ cuando $h\le h_*$, con $h_*>0$ pequeño y fijo. Bastaría un máximo $\le\pi_0^3s_0-\eta$ con $\eta>0$. En efecto, por (32) y (7h) daría
$$
                  w\ge \tfrac12\min(h_*,\eta/(1+3\pi_0^2))-o(1).
$$
Solo intervienen clases de $P$. Ensayaría agrupar los términos por $g=\gcd(x_1-x_2,x_1-x_3)$, escribiendo $(x_2-x_1,x_3-x_1)=g(j,k)$ con $\gcd(|j|,|k|)=1$ y $jk(j-k)\ne0$, conservando el centrado en cada $G_p$. Eliminar por valor absoluto la tercera etiqueta antes de sumar ya pierde el ahorro mostrado en §7.2. El simple control de energía en (33) deja el factor $(1-\pi_0)/s_0>1$ entre la cota disponible y la necesaria. Este paso de cancelación para ternas distintas sigue abierto.

## 8. Procedencia, comprobaciones y relevo

Lectura de las instrucciones, el procedimiento, el estado, la ficha B-348, los relevos y la evidencia pertinente en la copia indicada al principio. Clave de reserva `4131b33253562f7c7b2c0a0613aaf31f974a90a00cbe0a95f84116363a08917d`. En el cotejo local con `main` en `0dd9b4908dba2dd89a449843608f7bb0f11bb881`, versiones 148/15/313, siguen iguales la ficha, la reserva, los relevos de B-348, las ocho fuentes fijadas y los controles anteriores reproducidos abajo. La actualización del estado con las lecturas B-344 y B-346 no cambia las premisas usadas aquí. No se configuró remoto ni se consultaron servicios externos.

### 8.1. Huellas SHA-256

Leí las fuentes fijadas, incluidos los informes de B-342 y B-339. Las secciones de comparación de otros autores, del dictamen de B-342 y de B-190 y B-268 se leyeron parcialmente según las referencias anteriores. Para B-273, B-275 y B-289 el contraste toma el alcance delimitado en las notas fijadas. No se asume una verificación completa de la literatura ni de los demás informes. Las entradas matemáticas necesarias se justifican en el texto.

| Fuente en la copia de trabajo | SHA-256 |
| --- | --- |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/filas_desiguales/alcance.md` | `fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897` |
| `research/packets/filas_desiguales/informe.md` | `c7dd1c713f0f8d1df3308ee5283a77c9daa33a00d8ead0dff81294edb6cc0db8` |
| `research/packets/union_escalas/alcance.md` | `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |
| `research/packets/union_escalas/informe.md` | `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7` |
| `research/packets/energia_breve/alcance.md` | `5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4` |
| `research/packets/ondas_exactas/alcance.md` | `8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a` |
| `research/packets/maximo_primos/alcance.md` | `68fcf82b8d9ffcc5facbe6a581e72faed2f23d93d8235a49ec6416ca9b9704ba` |
| `research/reviews/lectura_filas342/informe.md` | `db492ad7540999be49eae2d57a8325c3f4e76014d6d2fba1b0af04d7037044b1` |
| `research/packets/recuperacion/informe.md` | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| `research/packets/rectas_altas/informe.md` | `dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb` |
| `docs/STATE.md` | `04ee00d2963496c22c002246cbc09570c839803f93a5589d015654d72bdc19ef` |
| `docs/research/priority-state.json` | `52e66f76875c45a504817653ba429775edf7b9cb73da6c13c6edaa30585d49f4` |

| Control reproducido | SHA-256 |
| --- | --- |
| `research/packets/filas_desiguales/verificar.py` | `72c17537d2d20e592c0ef9b82315aa29836a2e9e55cb7606b60afe998ee04b78` |
| `research/packets/union_escalas/verificar.py` | `6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793` |
| `research/packets/maximo_primos/verificar.py` | `c6b0e706edac94ba48c6789e00eb5f88ac8b0d5a781c8c0e0202e67da2916481` |
| `research/packets/energia_breve/verificar.py` | `b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2` |
| `research/packets/ondas_exactas/verificar.py` | `0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79` |
| `research/packets/recuperacion/verificar.py` | `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e` |
| `research/packets/rectas_altas/verificar.py` | `77ba9144bc83ef7ee5a07d387c81838be993063a8c8c20876176589f17c7853d` |
| `research/reviews/lectura_filas342/control.py` | `ac37700b0ff8f793880547719389533866022e80c93896b89e6df8e71d280c3c` |
| `research/packets/variacion_filas/verificar.py` | `ef4ed53859e0cea1f2a1d3d4ce77598c6d99a25d7ab0be74c7961bdf4a532936` |

### 8.2. Alcance de los controles

El programa de autor usa Python 3.12.14 y su biblioteca estándar. Los cálculos son enteros o racionales, incluida la aritmética de pares $a+b\sqrt3$ para senos y cosenos de ángulos múltiplos de $\pi/6$ tras multiplicar por dos. Se comparan signos por cuadrados si los sumandos tienen signos distintos.

* En $n=9109$ calcula todos los orígenes para tres primos de $P$ y cinco perfiles verdaderos de $P,A,B$. Contrasta el paso a índices, los errores de parejas en el intervalo original, Cauchy, las normalizaciones y la suma sobre los orígenes elegidos.
* Prueba los residuos de (7c), (7d) y la desigualdad entera de (7f) en grados de 0 a 41, y el modelo de pares en los dos órdenes de las masas. Con $n=2338$, $P=(29,31)$ y $R=(37,41,43,47)$ toma los 324 pares de orígenes para los que las longitudes son múltiplos de tres, $T=3$ y $S$ el subgrupo de los múltiplos de tres. Contrasta el detector con la suma de mínimos por separado en todas esas elecciones. Las cotas finitas conservan $Z_1$.
* Para $M=12$ recorre los 385 perfiles de los módulos 5, 7 y 11. Comprueba los núcleos, los recortes, la esperanza y la varianza de las máscaras de tres posiciones, la extensión multilineal de una función no lineal de los grados, los reemplazos unilaterales de (23) con cuatro ejes y la contribución del signo de un tramo conocido. Añade un perfil para activar la diagonal de (6). Para $M=216$ examina (7a) en los sitios de visita y (7b) en dos soportes disjuntos de clases de un solo término, con una cota estrictamente menor que uno. Estos tamaños prueban las fórmulas locales, sin simular el crecimiento de las longitudes en (2).
* Con $M=250$ se calculan marcas y momentos en cuatro direcciones reales. En 97 señales de longitud doce se verifica (25) con proyecciones sobre una o dos columnas geométricas, y las dos aplicaciones de Cauchy de (26), en todos los rectángulos admitidos. Con $n=541$, $P=(11,13,17)$ y $R=(19,23)$ se coteja la retirada de etiquetas y sitios repetidos de (35) con la cuenta directa de (31) en dos elecciones de $P$, con denominador $541^6$.
* El fallo provocado usa la misma posición relativa en todos los bloques. Cada posición sigue siendo uniforme en su bloque. En $M=12$, con restos 4 para 5 y 7, el primer grado supera al segundo solo en el índice 9. En el índice 1 la varianza de (7a) pasa a ser $1/9$ frente a la cota $1/36$. El rechazo se produce en la misma desigualdad que comprueba las máscaras correctas.

Ejecuté desde la raíz las cuatro variantes de **cada** control de la tabla con `PYTHONDONTWRITEBYTECODE=1`. La variable `archivo` contiene la ruta del control.
```sh
python3 "$archivo"
python3 -O "$archivo"
python3 "$archivo" --self-test
python3 -O "$archivo" --self-test
```
Los positivos devolvieron `CONTROL_OK` y código 0, los negativos `VIOLATION:` y código 10. Se compararon las salidas byte a byte entre ambos intérpretes para cada modo, siempre iguales, sin salida de error. Se fijaron límites de 7 segundos de CPU, 7 segundos de espera por proceso y 2 000 000 000 bytes de espacio de direcciones. El mayor tiempo individual medido en esa ronda fue inferior a 2 segundos y el máximo de memoria residente de los hijos fue 15 740 KiB. Las mediciones corresponden a esta máquina. Este paquete produjo las dos salidas siguientes.
```text
CONTROL_OK B-348
filas 655 pérdidas [124, 131, 115, 132, 138]
detector, casos y extremos de n·Φ (324, 19, 25)
numeradores de (31) [-2377768763634, -773326692960]
perfiles 385 máscaras 27 núcleos 4
cota de pérdida para M=216 76/99
máximo de reemplazos 136387/1358280 marcas [1, 2, 0, 0] señales de Hankel 97
```
```text
VIOLATION: varianza de (7a), índice 1 numerador (1728, 0) cota 432
```
Las huellas SHA-256 de las salidas son `e74670441401ae281ac68e3c391f1ae1ecb520a9145c76a0a53dba89e6e7be23` y `e9b686a3a809b1fabc26879b88ecbc0c63a6766ee7c96fa0974d20e21f412e72` respectivamente.

Con Git 2.56.1, `git diff --check` terminó sin incidencias. `python3 tools/check_public.py` dio `3067 archivos, 522 módulos, 318 lemas y objetivos, 206 investigaciones y 4 reservas. Control local OK.` Se usó además `python3 tools/verification/packet_gate.py check --packet-dir research/packets/variacion_filas --allow-no-receipt --strict-warnings`, sin errores ni avisos en el análisis estático del programa, sin recibo ni manifiesto de constantes.

**Alcance del relevo.** Los controles comprueban casos finitos. La recíproca, el umbral de las listas, las afirmaciones uniformes y (32) descansan en la prueba escrita. Quedan pendientes el dictamen independiente y la cota superior de §7.3. No se ha usado Lean ni se cambia el estado del problema.
