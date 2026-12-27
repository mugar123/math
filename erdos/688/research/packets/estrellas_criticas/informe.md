# B-192 · Estrellas a densidad crítica

Codex, `estrellas_criticas`, lote 45, 26 de diciembre de 2026. Argumento de autor para revisión. El §7.2 depende además de B-190. La contribución es una reducción. **No se ha demostrado una mejora de $1/e$.**

## 1. Pregunta y resultado

¿Se puede exigir en [B-189](../soporte_critico/informe.md) que cuatro parejas determinen la clase de su centro como en [B-184](../emparejadas/informe.md)? Sí, con una fracción de fallos que tiende a cero **en cada estrella activa**. También se puede exigir casi saturación **en cada primo activo**, incluso al pedir que las dos etiquetas acompañantes pertenezcan a un prefijo. La masa de los primos descartados es despreciable. Esta última afirmación no se refiere a su cardinal.

**Primer ensayo y falsación.** En el tramo $0{,}368$–$0{,}3681$, el segundo momento análogo a (17) de B-184 tendría un término del orden de $K^2/r$, hasta $n^{0{,}16}$ para $K=n^{0{,}264}$. Para aplicar (21) allí se tropieza ya con el término $K/r$ de tamaño $n^{-0{,}104}$. Las escalas no dan margen para el mismo corte de niveles. Además en la muestra crítica las capacidades superiores pueden ser constantes o menores que uno. Intenté primero contar los desplazamientos antes del muestreo y luego contrastar el borrado de las estrellas costosas, las ocho hojas distintas y el efecto de los traslados. El criterio de parada era una transferencia a la densidad crítica con recuento de clases, o identificar la primera desigualdad que la impidiera. El §8 contrasta también el doble conteo propuesto con un modelo que admite cada estrella por separado.

### 1.1. Parámetros

Para enteros $n\to\infty$ pongo
$$
 1/e<u<v<1/2,\qquad 4u\ge 1+v,\qquad u<b<v,\qquad \kappa>0.
$$
Son constantes fijas. Uso las notaciones
$$
 I=\{1,\ldots,n\},\quad \ell=\log n,\quad H=\lfloor n/\ell\rfloor,\quad
 P=(n^u,n^v]\cap\mathbb P,\quad L=P\cap (n^u,n^b],
$$
$$
 s_J=\sum_{p\in J}1/p,\quad s=\log(v/u),\quad t=\log(b/u)/s,\quad
 Q=n^v,\quad \tau=(1-v)/2,\quad \beta=n^{-\tau},\quad
 m=n\beta^3=Q\beta=n^a,\quad a=v-\tau,
$$
$$
 U_r=\kappa sQ/r,\qquad V_r=t^2 U_r,\qquad n\beta^2=Q.
$$
En particular $0<t<1$. Cada primo de $P$ se incluye en $C$ de forma independiente con probabilidad $\beta$. En un perfil de $P$ se elige una clase por primo. Sea $D(y)$ el número de aciertos en $y$ y
$$
 w=n^{-1}\sum_{y\in I}(D(y)-1)_+,\qquad w_*=\min w .
$$

Trabajaré en **cualquier sucesión** en la que $w_*\to0$. Se puede partir de cualquier perfil de pérdida $w=o(1)$ fijado antes del sorteo por cada tamaño. Puede depender de $n$. El perfil de la conclusión se obtiene restringiéndolo y trasladándolo por un solo entero $0\le j<H$.

### 1.2. Conclusión simultánea

Con probabilidad al menos $1-\exp(-n^{u-\tau}\sqrt{\log\log n})$ para $n$ suficientemente grande en la sucesión, para **cada** familia de exclusiones del §5.2 hay una parte activa $A\subseteq C$, una clase $b_p$ por $p\in A$ y unos registros en $I$ que cumplen lo siguiente. Los errores $o(1)$ se pueden tomar deterministas a lo largo de la sucesión y uniformes sobre las exclusiones y la realización en el suceso favorable.

1. Se tiene $s_C=(s+o(1))\beta$, $s_{C\setminus A}=o(\beta)$, $p\le Q/\ell^3$ para todo $p\in A$ y $|A|=n^{a+o(1)}$. Cada registro está en $H<y\le n-H$, tiene exactamente tres aciertos entre las clases de $A$ y se etiqueta por esos primos. Toda pareja de primos se usa a lo sumo una vez y cada pareja usada tiene producto mayor que $n^{1-\tau}\ell$.
2. En la estrella de $r\in A$ tomo las parejas $e=\{p,q\}$ de acompañantes de $r$ en los registros. Sus extremos son disjuntos. Escribo $d_r$ para el número de parejas y $d_r^L$ para el de las contenidas en $L$. Uniformemente para **todos** los $r\in A$,
   $$
       (1-o(1))U_r\le d_r\le U_r,\qquad
       (1-o(1))V_r\le d_r^L\le V_r.                                      \tag{1}
   $$
   Por tanto hay $(\kappa s^2/3+o(1))m$ registros. Si $M(S,T)$ cuenta parejas ordenadas de etiquetas distintas de un mismo registro con la primera en $S$ y la segunda en $T$, simultáneamente para $S,T\subseteq A$ se tiene
   $$
        M(S,T)=2\kappa n\beta\,s_Ss_T+o(m).                               \tag{2}
   $$
   Más aún, si $N(S,T,W)$ cuenta las ternas ordenadas de etiquetas de un mismo registro en $S\times T\times W$, simultáneamente para $S,T,W\subseteq A$,
   $$
        N(S,T,W)=\frac{2\kappa n}{s}s_Ss_Ts_W+o(m).                       \tag{2a}
   $$
   Las partes pueden solaparse y elegirse tras observar todos los datos. Se puede exigir además $M(S,S)\le\frac12\sum_{p\in S} U_p$ para toda parte de masa $s_S\le s\beta/16$.
3. Para $e=\{p,q\}$ defino
   $$
      T_{r,e}=\{kpq\bmod r:0<|k|\le n/(pq)\},\qquad
      \mathcal V_r(e)=\{x\bmod r:x\in I,\ x\equiv b_p\bmod p,\ x\equiv b_q\bmod q\}.
   $$
   Ningún $T_{r,e}$ contiene el cero. Salvo una proporción $o(1)$ de las cuaternas de parejas distintas de la estrella,
   $$
      \bigcap_{i=1}^{4} T_{r,e_i}=\varnothing,\qquad
      \bigcap_{i=1}^{4}\mathcal V_r(e_i)=\{b_r\}.                          \tag{3}
   $$
   Vale también entre las cuaternas contenidas en $L$. La segunda conclusión usa solo las ocho clases exteriores. No hay que conocer las posiciones. Una alternativa en cualquier clase módulo $r$, incluso con nuevos testigos, produciría por resta el mismo desplazamiento no nulo en los cuatro conjuntos de la primera intersección.

En la primera probabilidad se puede sustituir $\sqrt{\log\log n}$ por cualquier función positiva $o(\log\log n)$. Si se mide la saturación respecto de la capacidad determinista $\kappa s^2m$ sin exigir $s_C$ ni $s_{C\setminus A}$, la probabilidad de fallo se puede bajar a $\exp(-n^{u-\tau}\exp(\sqrt{\log n}))$, conservando $s_A=(s+o(1))\beta$. El §5.1 explica los dos regímenes y un margen de potencia para tolerancias fijas.

### 1.3. Qué información basta

Pongo $d_0=(3u-1)/2$. Para cada $\epsilon>0$ fijo se puede tomar $b$ suficientemente cercano a $u$ y obtener las siguientes cotas, cada una con su propio procedimiento.

* **Con las ternas dadas, sin posiciones**, bastan las identidades y los residuos de a lo sumo $n^{d_0-(v-u)/14+\epsilon}$ etiquetas activas de $L$. Se recuperan exactamente todas las clases de $A$. También sirve **cualquier** semilla cuya masa sea al menos $\delta\beta$ con $\delta>0$ fijo. Esto vale para cada realización que cumpla las condiciones indicadas en §6 y descarta otra solución que conserve sus ternas y esa semilla.
* **Sin las ternas, partiendo de un perfil libre arbitrario con $w=o(1)$**, si $\kappa\ge1$ se puede exigir el filtro del §7.1. A partir de $A\cap L$ y sus clases, con $|A\cap L|=O(n^{b-\tau})$, quedan listas de tamaño $\ll n^{4b-2} r^2\ell^2$ en cada $r\in A$. Hay ahorro de potencia simultáneo si $4b+v<2$.
* **Sin las ternas, para el perfil preseleccionado mediante B-190 (17)**, bastan $\le n^{d_0+\epsilon}$ etiquetas realmente activas de $A$ con sus residuos. La reconstrucción del §7.2 permite recorrer un diccionario, sin datos de primos inactivos. La cota depende de dicha entrada, aceptada como prueba escrita en la versión 37 y ausente en la copia de asignación. No hace falta que las etiquetas de la palabra de B-190 sobrevivan, ni que estén en $C$. Este caso se puede imponer junto con (1)–(3) y la primera compresión.

En ambas reconstrucciones exactas la identidad de la semilla es parte del dato. En la segunda se recupera una predicción en $P$ correcta en $A$. Para saber cuáles son los activos se da su soporte o se fija de antemano al contar. En particular las cotas no pagan por enumerar los sistemas de ternas ni por escoger $A$.

| $(u,v]$ | $a$ | $u-\tau$ | $d_0$ | Exponente suficiente con ternas |
|---|---:|---:|---:|---:|
| $(0{,}368,0{,}3681]$ | 0,05215 | 0,05205 | 0,052 | 0,051993 |
| $(0{,}38,0{,}3801]$ | 0,07015 | 0,07005 | 0,070 | 0,069993 |
| $(0{,}368,0{,}472]$ | 0,208 | 0,104 | 0,052 | 0,044572 |
| $(0{,}38,0{,}499]$ | 0,2485 | 0,1295 | 0,070 | 0,061501 |

La tercera fila incluye el extremo $4u=1+v$. En las dos columnas de semillas el exponente límite queda por debajo de $u-\tau$ pues $u-\tau=d_0+(v-u)/2$. Para la columna final se puede tomar $b=u+10^{-8}$, profundidad ocho y $\sigma=10^{-8}$ en §6.2. La última banda ilustra una limitación distinta. Allí $4b+v>2$ para todo $b>u$, por lo que la cota de listas del §7.1 carece de ahorro uniforme. Esto no afecta a las dos reconstrucciones.

## 2. Intersecciones antes de elegir las etiquetas

Este lema admite la banda completa $1/e<u<v<1/2$ sin la condición $4u\ge1+v$. Fijado $r\in P$, doy a cada pareja $e\subset P\setminus\{r\}$ un peso $0\le g_e\le G\le1$ con
$$
 R=n/r,\qquad \sum_e g_e\le C_0 R,\qquad
 y_z=R^{-1}\sum_{e:\,z\in T_{r,e}}g_e\quad(z\in\mathbb F_r^\times).
$$
Para $C_0$ fijo, uniformemente en $r$ y en los pesos, afirmo
$$
                 \sum_{z\ne0} y_z^4\ll_{C_0} G^{3/2}+r^{-0{,}004}.          \tag{4}
$$
La cuarta potencia permite repeticiones. Más adelante solo usaremos su cota superior para cuaternas con ocho extremos distintos. El ahorro en $G$ sirve para **cualquier** $\kappa>0$ fijo.

### 2.1. Dos cuentas auxiliares

Reproduzco el argumento de alturas de [B-184 §§3–4](../emparejadas/informe.md) y [su revisión §2](../../reviews/estrellas/informe.md). Para $z,z'\ne0$ defino $\nu(z,z')$ como el mínimo de $\max(|a'|,|b'|)$ con $a',b'$ enteros no nulos y $a'z'=b'z\bmod r$. En $|k|,|l|\le K<r$ hay
$$
             O(K^2/r+K/\nu)                                               \tag{5}
$$
soluciones con $kl\ne0$ a $kz'=lz\bmod r$. Si $\nu>K$ no hay ninguna. En otro caso un vector mínimo $(a',b')$ es primitivo por división del máximo común divisor, invertible módulo $r$. El determinante $a'l-b'k$ es múltiplo de $r$ de módulo $\le2K\nu$. Cada valor permite $O(K/\nu)$ soluciones pues difieren en múltiplos del vector. Si $2K\nu<r$ solo queda $(k,l)=h(a',b')$.

Para un conjunto $Z\subseteq\mathbb F_r^\times$ de tamaño $N$ y un conjunto de enteros $J$ en $0<|h|\le B<r$ escribo $E(J,Z)$ para el número de $hz=h'z'\bmod r$ entre las dos copias de $J\times Z$. Para todo $\eta>0$ fijo,
$$
 E(J,Z)\ll_\eta N^{4/3}B^{1+\eta}(1+B^3/r)^{1/3}.                         \tag{6}
$$
En efecto, para $F=\sum_{z\in Z}\chi(z)$ y $G_J=\sum_{h\in J}\chi(h)$ con media uniforme sobre los caracteres multiplicativos, la ortogonalidad da $E(J,Z)=\mathbb E_\chi |FG_J|^2$ y $\mathbb E_\chi |F|^3\le N^2$. El sexto momento de $G_J$ cuenta dos productos de tres enteros con el mismo resto. Dada la primera terna, hay $O(1+B^3/r)$ valores del segundo producto y $O_\eta(B^{3\eta})$ representaciones por valor. Para verlo se distribuyen los exponentes primos $j$ en tres factores, con $\binom{j+2}{2}\le3^j$, absorbible por $p^{\eta j}$ para los primos grandes, y con una constante por cada primo pequeño. Los signos dan un factor acotado. Hölder con $3/2,3$ prueba (6). Tomar en (6) todos los enteros no nulos hasta cada altura y sumar diádicamente desde $B$ hacia abajo da
$$
 \sum_{z,z'\in Z:\,\nu(z,z')\le B}\nu(z,z')^{-1}
   \ll_\eta N^{4/3}B^\eta(1+B^3/r)^{1/3}.                                \tag{7}
$$
Aquí el factor $B^\eta$ permite también alturas acotadas sin pérdida logarítmica.

### 2.2. Niveles altos en dos grupos de productos

En bloques diádicos $p\in[Y,2Y)$, $q\in[Z_0,2Z_0)$ con $p<q$ escribo $K=n/(YZ_0)$. Hay $O(\ell^2)$ bloques. Se tiene $K\le4n^{1-2u}\le r^{0{,}72}$ eventualmente porque $1/u-2<e-2<0{,}72$. Un producto $pq$ en una clase dada módulo $r$ tiene $O(YZ_0/r)$ posibilidades, ya que el entero está en un intervalo de tamaño $\le4YZ_0$, $YZ_0/r\gg n^{2u-v}\to\infty$ y la factorización determina la pareja.

Divido los bloques en dos grupos, **grande** si $K\ge r^{0{,}59}$ y **pequeño** en otro caso. En un grupo fijo uso $y_z$ para la suma restringida. Para $z,z'\ne0$ se tiene
$$
 R^{-1}\sum_{e:\,z,z'\in T_{r,e}}g_e\ll G\left(\nu(z,z')^{-1}
                       +\ell^2 r^{-h_0}\right),                         \tag{8}
$$
con $h_0=0{,}28$ en el grande y $0{,}41$ en el pequeño. Si $2K\nu\ge r$, (5) permite $O(K^2/r)$ multiplicadores dobles. Cada uno fija $pq\bmod r$. La cuenta normalizada por $R$ da $O(K/r)$ por bloque antes del factor $G$.

En los demás bloques, **contados juntos**, $z=a'hpq\bmod r$ y $0<|hpq|\le n/\nu$ por la recta de (5) y el rango verdadero de los multiplicadores. Hay $\le 2n/(r\nu)+1$ enteros posibles, y cada uno determina su pareja porque $3u>1$. Si hay alguna posibilidad entonces $\nu\le n^{1-2u}$ y $r\nu=o(n)$. Sale el término sin logaritmo en (8).

Sea $Z=\{z:y_z\ge\lambda\}$, $N=|Z|$, donde $r^{-c}\le\lambda\le C_0$. Tomo $c=0{,}12$ en el grupo grande y $c=0{,}20$ en el pequeño. Por Cauchy con la medida $g_e/R$, como en (21) de B-184,
$$
 \lambda^2N^2\le C_0\sum_{z,z'\in Z} R^{-1}\sum_{e:\,z,z'\in T_{r,e}}g_e.
$$
En (8) el error se absorbe porque $2c<h_0$. Las alturas mayores que $B=C_1\lambda^{-2}$ se absorben eligiendo $C_1$ suficientemente grande en función de $C_0$, con $1\le B<r$ eventualmente. Aplico (7) con $\eta=1/12$. Resulta
$$
 N\ll G^{3/2}\lambda^{-13/4}(1+\lambda^{-6}/r)^{1/2}.                    \tag{9}
$$
Sumando por niveles diádicos en el tramo indicado se paga en la cuarta potencia
$$
 \ll G^{3/2}\sum_{\lambda}
          (\lambda^{3/4}+r^{-1/2}\lambda^{-9/4})\ll G^{3/2}
$$
pues $9c/4<1/2$. En el grupo pequeño basta ya $\sum_z y_z\le 2C_0 r^{0{,}59}$ para el resto, de coste $O(r^{0{,}59-0{,}60})$.

### 2.3. Frecuencias aditivas del grupo grande

Para **un** bloque grande, agrupo $g_e/R$ según $x=(pq)^{-1}\bmod r$, obteniendo $f_x$ con $\sum f_x\le C_0$ y $\max f_x\ll 1/K$. Sea $F(a)=\sum_x f_x\exp(2\pi i ax/r)$ y $D_0=r/K$. Parseval da
$$
 \sum_{a\bmod r}|F(a)|^2=r\sum_x f_x^2\ll D_0,\qquad
 r^{0{,}28}\le D_0\le r^{0{,}41}.
$$
Alargo el rango de multiplicadores del bloque a todos los $0<|k|\le K$. Su indicadora en el cuerpo tiene coeficiente constante $O(1/D_0)$ y coeficiente de frecuencia $h$, $0<|h|\le(r-1)/2$, de módulo $O(\min(1/D_0,1/|h|))$ por la suma geométrica, con normalización $1/r$. En efecto la condición alargada de pertenencia de $z$ es que $zx$ caiga en esa indicadora, lo que produce $F(hz)$ al sumar en $x$. El alargamiento sirve para mayorar la masa positiva antes de expandir en Fourier.

Para **cualquier** conjunto $Z$ de $N$ desplazamientos, el término constante cuesta $O(N/D_0)$ al sumar en $Z$ el peso del bloque. En una banda $J$ de frecuencias hasta $B$, primero hasta $D_0$ y después por duplicaciones truncadas en $(r-1)/2$, la contribución en valor absoluto es a lo sumo
$$
 \begin{aligned}
 \frac{O(1)}{B}\sum_{h\in J,\,z\in Z}|F(hz)|
 &\ll \frac{\sqrt{D_0}}{B}\sqrt{E(J,Z)}\\
 &\ll_\eta N^{2/3} B^{\eta/2}
       (D_0/B)^{1/2}(1+B^3/r)^{1/6}.
 \end{aligned}                                                            \tag{10}
$$
En la primera línea se agrupan los productos $hz$ y se aplica Cauchy. La segunda usa (6). Como $B\ge D_0$, el factor final, sin $B^{\eta/2}$, es $O(1+D_0^{1/2}r^{-1/6})$.

Sumando frecuencias y bloques, para el grupo grande se obtiene
$$
 \sum_{z\in Z}y_z\ll N\ell^2 r^{-0{,}28}
           +N^{2/3} r^{\,0{,}41/2-1/6+o(1)} .
$$
El $o(1)$ significa que se admite cualquier pérdida de potencia positiva, por (6). En el conjunto de nivel $y_z\ge\lambda\ge r^{-0{,}26}$ el primer sumando se absorbe y
$$
                 N\le r^{0{,}115+o(1)}\lambda^{-3}.
$$
Entre $r^{-0{,}26}$ y $r^{-0{,}12}$ la suma de las cuartas potencias es $\ll r^{-0{,}005+o(1)}$ por niveles. Por debajo cuesta $\le r^{1-4(0{,}26)}$. Esto termina (4) usando $(x+y)^4\le8(x^4+y^4)$ para combinar los dos grupos.

## 3. De los perfiles a los registros marcados

### 3.1. Tabla previa

Uso la cuenta de [B-189 §2](../soporte_critico/informe.md) con dos recortes adicionales. Por Chebyshev y Mertens, $|P|\ll Q/\ell$, $s_P=s+O(1/\ell)$, $s_L=ts+O(1/\ell)$. Basta la prueba de [B-166 §1](../poisson_minimo/informe.md). Para recordarla, las potencias primas en $(j,2j]$ contribuyen sus logaritmos de primo a $\log\binom{2j}{j}\le 2j\log2$. Por descomposición diádica, $\sum_{p^k\le x}\log p=O(x)$ y separando en $\sqrt x$ sale $\pi(x)\ll x/\log x$. La factorización de $\lfloor x\rfloor!$ paga $O(x)$ en redondeos. Se divide por $x$, se quitan las potencias superiores de contribución acotada y se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por suma parcial la estimación de masa es uniforme para extremos de exponentes en $[u,v]$.

Escribo $d=D(y)$, $h=D_L(y)$ en el perfil inicial. Por el resto chino cada pareja de etiquetas tiene $n/(pq)+O(1)$ aciertos comunes, y cada terna a lo sumo uno porque $3u>1$. En particular,
$$
 \sum_y d(d-1)=(s^2+o(1))n,\qquad
 \sum_{y\in X_r}(d-1)=(s+o(1))n/r,                                      \tag{11}
$$
uniformemente para las filas $X_r$ elegidas, ya que el error por fila es $O(|P|)=o(n/Q)$. Hay además homogeneidad en las posiciones de varios aciertos,
$$
                       \sum_{d\ge2}(h-td)^2=o(n).                         \tag{12}
$$
En efecto se expande con coeficientes $1_{p\in L}-t$. Los términos fuera de la diagonal solo aparecen en $d\ge2$ y suman $n(s_L-ts_P)^2+O(n\sum_p p^{-2}+|P|^2)=o(n)$. La diagonal cuesta $\le\sum_{d\ge2}d\le 2nw=o(n)$. La misma prueba, con las mismas cotas de error salvo constantes, vale simultáneamente para todo $J\subseteq P$ sustituyendo $h$ por $D_J(y)$ y $t$ por $s_J/s$. Es importante separar la diagonal de las posiciones con un único acierto. Es el fenómeno de la comparación de excesos de [B-102 §1](../distancia/informe.md).

Sea $B_n\to\infty$ con $B_n\le\ell$, $B_n w=o(1)$, por ejemplo $B_n=(w+\ell^{-2})^{-1/2}$. Se conservan las posiciones
$$
 H< y\le n-2H,\qquad B_n\le d<n^\rho,\qquad v/2<\rho<\tau .
$$
En la suma de $d(d-1)$ los bordes cuestan $O(H+|P|^2)$ y los grados pequeños $\le B_n nw$. Para la cola alta se usa [B-182 §1](../../reviews/separadas/informe.md). Si hay $M$ posiciones y $V$ incidencias en ellas, dos posiciones distintas comparten a lo sumo dos etiquetas. Cauchy sobre las etiquetas da $V^2\le |P|(V+2M^2)$, $M\le V/n^\rho$. Por tanto $V\le 2|P|$ eventualmente. El coste es $O(|P|^2)=o(n)$. La elección de $\rho$ es posible por $v<1/2$.

Cada terna $e$ en una posición conservada recibe peso $g_e=2\kappa/(d-2)$, eventualmente $\le1$ y de máximo $G=o(1)$. La carga de todas las ternas incidentes a una etiqueta de esa posición es $\kappa(d-1)$. La de una pareja es $2\kappa$. Hago dos recortes.

* Solo conservo etiquetas de $P^\circ=P\cap(n^{u+\lambda_n}, Q/\ell^3]$, con $\lambda_n=0$ o $\lambda_n\to0$ no negativa. La masa excluida es $o(1)$ por Mertens. Por (11) el coste en peso es $o(n)$.
* Exijo $pq>n^{1-\tau}\ell$ en cada pareja. El coste es $o(n)$, al sumar $2\kappa(n/(pq)+1)$ por pareja excluida. Si $2u>1-\tau$ no hay tales parejas eventualmente. En la igualdad ambas etiquetas están en $(n^u,n^u\ell]$, de masa $o(1)$.

Pongo $g_e=0$ en lo descartado,
$$
 S_r=\sum_{e\ni r}g_e,\quad S_r^L=\sum_{e\ni r:\,e\setminus\{r\}\subseteq L}g_e,
 \qquad l_{pq}=\sum_{e\supset\{p,q\}}g_e .
$$
Se obtiene, sumando sobre $P^\circ$,
$$
 \begin{split}
 \sum_r\big(|S_r-\kappa sn/r|+|S_r^L-t^2\kappa sn/r|\big)&=o(n),\\
 S_r\le(\kappa s+o(1))n/r,\quad
 l_{pq}\le 2\kappa(n/(pq)+1),\qquad \beta\max l_{pq}&=o(1).
 \end{split}                                                              \tag{13}
$$
En efecto, para la primera carga se aplica (11) antes de retirar peso total $o(n)$, imputable tres veces. Para la segunda, antes de los dos últimos recortes y en un acierto de $r$, su aportación es
$\kappa(h-i)(h-i-1)/(d-2)$ con $i=1_{r\in L}$. Su diferencia de $t^2\kappa(d-1)$ vale $O_\kappa(1+|h-td|)$ por expansión y $h\le d$. Se suma sobre los $d$ aciertos por posición, usando (12), Cauchy, $\sum_{d\ge2}d^2=O(n)$ y $\sum_{d\ge2}d=o(n)$. La última aserción de (13) usa el recorte de los productos.

### 3.2. Marcar y borrar

En $C^\circ=C\cap P^\circ$, retengo cada terna de la tabla si sus tres etiquetas están presentes y tiene una marca de probabilidad $g_e$. Las marcas son independientes entre sí y de las etiquetas. Condicionando en $r\in C^\circ$ para $r\in P^\circ$, los grados iniciales tienen medias $\mu_r=\beta^2 S_r$ y $\mu_r^L=\beta^2 S_r^L$. Por (13) las sumas sobre $r$ de las distancias respecto a las capacidades $U_r,V_r$ son $o(Q)$.

Para cada una de las dos cuentas con media $\mu$ y las correspondientes cargas parciales $l'_{rq}$,
$$
 \operatorname{Var}(d_{\rm inicial}\mid r\in C^\circ)
 \le \mu+\beta^3\sum_{q\ne r}(l'_{rq})^2\le (1+o(1))\mu.                 \tag{14}
$$
Dos ternas distintas con acompañantes disjuntos son condicionalmente independientes. Las que comparten $q$ tienen covarianza a lo sumo $\beta^3g_eg_f$. Se usa $\sum_q l'_{rq}=2\mu/\beta^2$ y (13).

Si hay un cuarto acierto en la posición de una terna retenida o se repite alguna pareja elimino la terna. Fijada la retención de esa terna, el riesgo del cuarto acierto es $\le\beta n^\rho=o(1)$, y la esperanza de competidoras es $\le3\beta\max l_{pq}=o(1)$ pues cada rival requiere otro primo y su marca. El coste esperado es $o(m)$. Quedan posiciones distintas de grado exactamente tres con las clases de $C^\circ$. Luego elimino registros hasta satisfacer simultáneamente $d_r\le U_r$ y $d_r^L\le V_r$. Basta eliminar, en cada recorte, registros que contribuyan a la cuenta infringida hasta su parte entera permitida. Por (14) el coste esperado para cada tipo de capacidad $W_r$ es a lo sumo
$$
 \beta\sum_{r\in P^\circ}
   (|\mu-W_r|+1+O(\sqrt\mu))=o(m).
$$
Aquí $\beta|P|=O(m/\ell)$ y $\beta\sum_r\mu=O(m)$ permiten aplicar Cauchy. Todos estos son borrados de registros. Se conservan las clases.

### 3.3. Estrellas con muchas cuaternas malas

Sea $Z_r$ el número de cuaternas **ordenadas** de parejas retenidas inicialmente en $r$, con ocho extremos distintos e intersección no vacía de los $T_{r,e}$. Al condicionar **solo** en retener el centro, la probabilidad de cada cuaterna dada con ocho extremos distintos es $\beta^8\prod_{i=1}^4 g_{\{r\}\cup e_i}$. La cota (4) aplicada a las parejas con pesos $g_{\{r,p,q\}}$ de la tabla, con $C_0$ fijo por (13), da
$$
 \mathbb E[Z_r\mid r\in C^\circ]
 \le\beta^8(n/r)^4\sum_{z\ne0} y_z^4
 \le \xi_n U_r^4,\qquad \xi_n=o(1)                                      \tag{15}
$$
uniformemente. Se puede tomar $\xi_n>0$. Al mayorar por la cuarta potencia se han añadido términos no negativos después de aplicar el factor $\beta^8$ a los casos disjuntos.

Si $Z_r>\sqrt{\xi_n}U_r^4$ quito **después de recortar por capacidades** todos los registros que le quedan a $r$. El coste esperado es $\le \sqrt{\xi_n}\,\beta\sum_r U_r=o(m)$ por Markov. En cada estrella restante hay a lo sumo $\sqrt{\xi_n}U_r^4$ cuaternas malas. Es una cota absoluta que sobrevive a los borrados. La proporción se deducirá después de (1).

## 4. Control de todas las partes y prevención de cascadas

El recorte de §5.2 de B-189 fuerza $d_r\ge c_0U_r$ para $c_0<1/3$. Para llegar a (1), necesito controlar las aristas con varios extremos en una parte que se elige tras el muestreo.

### 4.1. Matrices con signos

Considérese un grafo bipartito, con colores en las aristas que forman emparejamientos por color, y con grados $\le U_i$ en cada vértice, donde $U_{\min}\gg\ell^3$. Se permiten aristas paralelas de colores distintos. Doy a cada color $r$ un signo uniforme independiente $\varepsilon_r$. Sea $B$ la matriz simétrica de adyacencia que da a la arista $i,j$ de color $r$ peso $\varepsilon_r/\sqrt{U_iU_j}$, sumando si procede. Con $\le n$ vértices vale
$$
             \mathbb E_\varepsilon\|B\|_{\rm op}\ll
                  \sqrt{\ell/U_{\min}}=o(1).                              \tag{16}
$$
En efecto tomo $j=\lceil\ell\rceil$ y desarrollo $\operatorname{tr} B^{2j}$. Sobreviven los recorridos cerrados con cada color usado un número par de veces. Al menos $j$ pasos repiten un color anterior. Para un recorrido cerrado el producto de los pesos sin signo es el producto de $1/U_i$ en cada vértice de salida. Usando esta última expresión como peso se puede mayorar la suma quitando la condición de cierre.

Fijado el vértice inicial y el patrón binario de colores nuevos o repetidos, la suma de los pesos de salida para un color nuevo cuesta $\le1$ por el grado. En paso repetido cuesta $\le2j/U_{\min}$ por el emparejamiento, independientemente de lo anterior. Como $2j/U_{\min}<1$ eventualmente, la traza esperada es $\le n4^j(2j/U_{\min})^j$. La traza domina la potencia $2j$ de la norma de operador por simetría. Esto prueba (16), también para el grafo vacío tomando su norma cero.

### 4.2. Comparación de tablas completas

En $P^\circ$ uso la tabla de referencia
$$
     g^0_{\{p,q,r\}}=2\kappa n/(s p q r)
$$
para ternas distintas con los productos de parejas permitidos, y cero en los demás casos. Es de máximo $o(1)$ por $3u>1$. Sus cargas por primo son a lo sumo $(\kappa s+o(1))n/r$ y por pareja a lo sumo $(2\kappa+o(1))n/(pq)$ por Mertens. Por ello, si se muestrea y marca con estos pesos, se pueden suprimir conflictos por parejas e imponer $d_r\le U_r$ con coste esperado $o(m)$, por la misma prueba de §3.2. Para esa comparación no hacen falta posiciones ni grados mínimos.

Para los pesos $g$ de §3 y $h=g-g^0$, uniformemente para $S,T,W\subseteq P^\circ$,
$$
            \left|\sum_{p\in S,\,q\in T,\,r\in W} h_{pqr}\right|=o(n).     \tag{17a}
$$
Extiendo simétricamente por cero en etiquetas repetidas. La suma para $g^0$ es $\frac{2\kappa n}{s}s_Ss_Ts_W+o(n)$ por la diagonal y el coste de parejas de producto pequeño. Para $g$ sumo sobre las posiciones conservadas de §3.1. En cada una, antes de retirar los productos pequeños, la contribución es
$$
          \frac{2\kappa}{d-2}(D_S D_T D_W+O(d^2)).
$$
Como $\sum_{d\ge2}d=o(n)$, el error de etiquetas repetidas cuesta $o(n)$, al igual que cambiar $d-2$ por $d$ en el denominador. Reemplazo cada $D_J$ del numerador por $(s_J/s)d$. Cada sustitución cuesta $o(n)$ por Cauchy con (12) uniforme y $\sum_{d\ge2}d^2=O(n)$. En las posiciones conservadas $\sum d^2=(s^2+o(1))n$ por (11) y los recortes de posiciones. Las parejas de producto pequeño cuestan $o(n)$ por §3.1. Esto prueba (17a). Funciona también si se recorta una parte fija del extremo inferior en $P^\circ$, porque $S,T,W$ ya están dentro de $P^\circ$.

### 4.3. La comparación después de sortear los primos

Parto $P^\circ$ en tres grupos disjuntos, con índices respectivos $p,q,r$. Fijo la partición. Escribo $I,J,K$ para las máscaras indicadoras de la muestra en los tres grupos en este apartado. Para cada máscara se admite también el vector constante $\mathbf1$. Defino
$$
 \Phi(I,J,K)=
 \sup_{x,y,z}\sum_{p,q,r} I_pJ_qK_r x_p y_q z_r h_{pqr},
$$
donde cada coordenada de $x,y,z$ puede valer $\pm1$. El supremo domina el valor absoluto de la suma sobre cualquier caja por linealidad, pues los indicadores pertenecen al envolvente convexa de los signos. Por (17a) descomponiendo signos en indicadores positivos y negativos, $\Phi(\mathbf1,\mathbf1,\mathbf1)=o(n)$.

**Una coordenada con signos aleatorios.** Si $\varepsilon_r$ son signos independientes uniformes, independientes de las máscaras, afirmo
$$
  \mathbb E\sup_{x,y}\sum_{p,q,r} I_p J_q K_r x_p y_q \varepsilon_r h_{pqr}
                          =o(m).                                          \tag{17b}
$$
Basta probarlo para cada tabla $g,g^0$ por separado, pues se puede invertir $x$. Por Jensen para el supremo se pueden sustituir los pesos por sus marcas independientes de medias respectivas. Tras esa sustitución hago las supresiones de parejas repetidas y exceso de grados ya justificadas en §3.2 y §4.2, sin mirar los signos. El coste en la esperanza es $o(m)$, pues cada registro eliminado aparece a lo sumo una vez en los tres papeles fijados. No se necesita independencia de las marcas una vez recortadas.

En el grafo bipartito entre los dos primeros grupos queda una arista por registro con color $r$. Cada color forma un emparejamiento por el uso único de cada pareja $r,p$ o $r,q$. Las cotas superiores de los grados dan (16), con $U_{\min}\ge\kappa s\ell^3$. Se aplica a los vectores $\sqrt{U_p}I_px_p$ y $\sqrt{U_q}J_qy_q$ en las dos partes. El producto de sus normas es $\le\sum_{i\in C^\circ}U_i$ simultáneamente para todos los signos deterministas. La esperanza de esta última suma es $O(m)$ y el factor esperado de (16) es $o(1)$ uniforme. Queda (17b), simétricamente para la elección de cualquier grupo como tercero.

**Retirar una máscara.** Fijadas $I,J$, con $L_r(x,y)=\sum_{p,q}I_pJ_qx_py_q h_{pqr}$ se tiene $\Phi(I,J,K)=\sup_{x,y}\sum_r K_r|L_r(x,y)|$. Por tanto
$$
 \mathbb E_K\Phi(I,J,K)\le \beta\Phi(I,J,\mathbf1)
   +2\,\mathbb E_{K,\varepsilon}\sup_{x,y}
       \sum_r\varepsilon_r K_r L_r(x,y).                                 \tag{17c}
$$
Para probarlo, tras apartar la media queda el supremo de la suma con $K_r-\beta$ y $|L_r|$. Por Jensen se mayora sustituyendo $\beta$ por una copia independiente $K'_r$ de las monedas. La ley de la diferencia no cambia al introducir los signos independientes. Separando las dos copias por subaditividad del supremo queda dos veces la esperanza del supremo con $\varepsilon_r K_r |L_r|$.

Para quitar el último valor absoluto se aplica la contracción de signos, que aquí tiene una prueba finita. Al integrar un signo y fijar los demás se tienen dos máximos sobre índices $i=(x,y)$ con términos $a_i+|b_i|$ y $a_i-|b_i|$. Su suma es $\max_{i,j}(a_i+a_j+|b_i|-|b_j|)$. Es a lo sumo $\max_{i,j}(a_i+a_j+|b_i-b_j|)$, igual por simetría a la suma de máximos para $a_i+b_i$ y $a_i-b_i$. Se repite en cada coordenada con $b_i=K_r L_r(x,y)$, dando (17c).

Integro y aplico (17c) sucesivamente en $K,J,I$. Cada término de error viene multiplicado por una potencia de $\beta$ igual al número de máscaras ya retiradas. Para ese término se pueden reponer las máscaras por Jensen, pues por linealidad en las máscaras independientes la suma con una ya retirada y el factor $\beta$ es la esperanza de la suma con la máscara repuesta. Pasar la esperanza fuera del supremo solo aumenta la cota. Se aplica (17b) **con los tres grupos muestreados**. En consecuencia
$$
             \mathbb E\Phi(I,J,K)\le
              \beta^3\Phi(\mathbf1,\mathbf1,\mathbf1)+o(m)=o(m).
$$
Todas las cotas son uniformes en la partición.

Para volver a las ternas ordenadas sin la restricción de grupos, coloreo uniformemente cada primo de forma independiente en tres colores. La esperanza de la suma con papeles $1,2,3$ es $1/27$ de la suma sin partición. Por convexidad queda
$$
  \mathbb E\sup_{S,T,W\subseteq C^\circ}
     \left|\sum_{p\in S,q\in T,r\in W} h_{pqr}\right|=o(m).                \tag{17}
$$

### 4.4. Marcas y condición hereditaria

Fijada $C^\circ$, sustituir $g$ en la cuenta sobre las cajas por sus marcas independientes cuesta en esperanza condicional, para el máximo del valor absoluto del error,
$$
      O\left(\sqrt{(|C^\circ|+1)\sum_{e\subseteq C^\circ}g_e}
                        +|C^\circ|+1\right).
$$
En efecto, para cada caja los coeficientes de las marcas están entre cero y seis, por los órdenes de una terna. El logaritmo del momento exponencial del error con cualquier signo y parámetro $0<z\le1/6$ es $O(z^2\sum g_e)$ por Taylor y la varianza de cada marca. Se suman los momentos sobre $\le 2^{3|C^\circ|+1}$ cajas y signos, se toma logaritmo, se divide por $z$ y se usa Jensen. Basta elegir el menor entre $1/6$ y $\sqrt{(|C^\circ|+1)/(1+\sum g_e)}$. La esperanza sin condicionar es $o(m)$ por Cauchy, ya que las medias de $|C^\circ|$ y de la suma de pesos son $O(m/\ell)$ y $O(m)$.

Por Markov y (17), salvo probabilidad $o(1)$, se cumple entonces con algún $\omega_n=o(1)$ determinista
$$
   N(S,T,W)\le \frac{2\kappa n}{s}s_Ss_Ts_W+\omega_n m
       \quad\text{para todos }S,T,W\subseteq C^\circ .                   \tag{18}
$$
Aquí se usó solo la cota superior por el producto de masas para $g^0$. (18) se conserva al borrar registros y al pasar a partes de las etiquetas. Se puede devolver el vacío en los fallos a coste esperado $o(m)$. En efecto tras recortar el número de registros está acotado por $\sum_{C^\circ}U_i/3$ y $\mathbb E(\sum_{C^\circ}U_i)^2=O(m^2)$ por independencia, la media y $\max U_i=O(m n^{\tau-u})=o(m)$. Se aplica Cauchy.

## 5. Probabilidad, traslación y grado mínimo

### 5.1. El máximo antes de imponer mínimos

Para $C^\circ$ defino $F$ como el máximo de
$$
                       \#\{\text{registros}\}+\sum_r d_r^L
$$
en una parte de $C^\circ$, con las clases originales fijas, las posiciones $H<y\le n-2H$, grado de posición exactamente tres, uso único y producto de las parejas del §1.2, las dos cotas superiores de (1), la cota absoluta de cuaternas malas de §3.3 y (18). Todavía no se exige ningún mínimo. Si se usa el §7.1 se añade su restricción previa. Las etiquetas que no aportan registros pueden quitarse. Un registro tiene valor entre uno y cuatro, según el número de sus parejas de acompañantes en $L$.

El valor permitido por la suma de las capacidades es
$$
   T(C^\circ)=\sum_{r\in C^\circ}(U_r/3+V_r).
$$
Se tiene $F\le T(C^\circ)$, $\mathbb E T(C^\circ)=(\kappa s^2(1/3+t^2)+o(1))m$ y
$$
                        \mathbb E (T(C^\circ)-F)=o(m).                    \tag{19}
$$
La última relación sigue porque los grados iniciales tienen las medias de §3.2 y cada registro perdido en §§3–4 cuesta a lo sumo cuatro. Es suficiente un perfil inicial fijado antes del sorteo.

Añadir $p$ a la muestra aumenta $F$ entre cero y $4U_p$. En un sentido se puede prescindir del primo nuevo. En el otro se quita junto con sus registros. Las posiciones restantes conservan exactamente sus tres aciertos. La cota absoluta de cuaternas malas y (18) se conservan. Para el mínimo sobre exclusiones uso la comparación puntual del §5.2 con este máximo. No se suponen incrementos acotados del mínimo.

Doy los detalles de la concentración para precisar la escala del suceso. El mismo cálculo sirve para $F$, $T(C^\circ)$ y la masa multiplicada por $Q$ de cualquier tramo prefijado. Los incrementos de la esperanza condicionada al revelar sucesivamente las monedas de los primos son $(I_p-\beta)\Delta_p$, con $|\Delta_p|\le c_1 Q/p$ dada la historia. Es la diferencia de las dos esperanzas al decidir la moneda. Pongo $X=n^{u+\lambda_n}$ y $B=c_1 Q/X$. Por suma diádica con $\pi(y)\ll y/\log y$,
$$
  \sum_{p>X}1/p^2\ll (X\ell)^{-1},\qquad
  \sum_p\beta(c_1 Q/p)^2\ll m B/\ell .
$$
Para $z>0$, el momento exponencial del incremento firmado con parámetro $z/B$ es $\le\exp(O(z^2 e^z \beta(c_1 Q/p)^2/B^2))$ por Taylor con resto y media condicional cero. Por iteración y Markov, la probabilidad de desvío de $\alpha m$ en cualquiera de los signos es a lo sumo
$$
             2\exp\left[\frac mB
                   \left(-\alpha z+O(z^2e^z/\ell)\right)\right].           \tag{20}
$$
Con $z=\tfrac12\log\ell$ y $\alpha>0$ fija se obtiene $\exp(-c_\alpha n^{u+\lambda_n-\tau}\log\ell)$. Para $\alpha=\alpha_n\downarrow0$ suficientemente lenta se mantiene con exponente $-c\alpha_n n^{u+\lambda_n-\tau}\log\ell$. Se puede exigir simultáneamente $\alpha_n\gg(\log\ell)^{-1/2}$ y que domine cualquier lista finita prefijada de errores que tiendan a cero. La unión sobre todos los prefijos de la banda cuesta un factor $\le n+1$. Con $\lambda_n=0$ se controla también la masa de todo $C$ por la misma prueba. Tomando $\alpha_n$ suficientemente lenta esto deja cualquier factor $o(\log\ell)$ solicitado en §1.2 delante de $n^{u-\tau}$.

Con $\lambda_n=2/\sqrt\ell$ la ganancia en $m/B$ permite el segundo exponente de §1.2. Con margen **fijo** se puede incluso tomar $\lambda_n=\lambda>0$ fija suficientemente pequeña, menor que $b-u$. En esa variante se tolera un error fijo. Por (11) y Mertens, el tramo inicial retirado cuesta $O_{u,v,\kappa}(\lambda)n+o(n)$ en la tabla y $O_{u,v,\kappa}(\lambda)m+o(m)$ en la esperanza de los déficits y en la suma esperada de capacidades. El resto de cotas superiores y las estimaciones de probabilidad siguen válidas. Las medias condicionales de §3.2 difieren de las capacidades en suma por $O(\lambda)Q+o(Q)$, que se puede añadir al coste de los recortes. En (17b) las supresiones para $d_r\le U_r$ siguen costando $o(m)$ porque solo cuenta el exceso de la media, que sigue siendo $o(Q)$ en suma por la superior de (13). Se elige $\lambda$ y el margen de (20) en función de la tolerancia final del §5.3. Así el fallo es $\le\exp(-c n^{u-\tau+\lambda})$ sin exigir controlar la masa de los primos de $C$ inferiores a $X$. Este refuerzo por corte inicial es una sugerencia del orquestador. No se extrapola a la cola superior de la masa de todo $C$.

### 5.2. Exclusiones y traslado común

Se admiten las exclusiones de [B-189 §4](../soporte_critico/informe.md). Dado $C$, para cada parte no vacía $T\subseteq C$ se pueden vetar tuplas de residuos $\mathcal F_T\subseteq\prod_{p\in T}\mathbb Z/p\mathbb Z$ con
$$
  \sum_{\varnothing\ne T\subseteq C}
       \frac{|\mathcal F_T|}{\max T}
       \left(\frac1{\prod_{p\in T}p}+\frac1H\right)\le\eta_n\beta,
       \qquad 0\le\eta_n=o(1).
$$
También se pueden vetar hasta $\eta_n H$ posiciones por terna. Las listas se fijan después de ver $C$ y antes de responder con las clases y los registros. Las exclusiones sobre las tuplas se exigen en todas las partes del soporte activo.

Parto de una realización de $F$ y elijo $0\le j<H$ uniforme entero. Sumo $j$ a cada clase y posición. La nueva posición conserva exactamente los mismos aciertos entre las etiquetas presentes. Cada tupla de residuos concretos a evitar en un $T$ exige una congruencia de $j$ módulo el producto, de probabilidad $\le 1/\prod_{p\in T}p+1/H$. Si aparece el conflicto elimino $\max T$ y sus registros. En media cuesta a lo sumo $\kappa s\eta_n m$ registros. Elimino además cada registro que caiga en una posición vetada para su terna, a coste medio $\le\eta_n F$. Existe un traslado con pérdida en el objetivo $\le4\eta_n(\kappa s m+F)=o(m)$ en el suceso favorable. Valen estas cuentas para **cada** elección de vetos, sin unión probabilística sobre ellos. Ni los $T_{r,e}$ ni sus intersecciones han cambiado.

### 5.3. Poda con las dos capacidades

En la muestra $C^\circ$ cuento con grado cero a las etiquetas ya ausentes y con los grados tras los vetos a las restantes. De (19), (20) y §5.2,
$$
 D_0'=\sum_{r\in C^\circ}\big((U_r-d_r)+(V_r-d_r^L)\big)=o(m),             \tag{21}
$$
pues basta tres veces el déficit del objetivo. Para $\theta=\theta_n\to0$ suficientemente lenta aplico hasta estabilizar dos tipos de borrado, siempre quitando los registros incidentes.

* Una etiqueta que infrinja $d_r\ge(1-\theta)U_r$ o $d_r^L\ge(1-\theta)V_r$.
* Una parte $B$ del soporte actual de masa $\le s\beta/16$ con $M_{\rm actual}(B,B)>\frac12\sum_{p\in B} U_p$.

Sea $S$ cualquier prefijo de los borrados, donde cada parte del segundo tipo se toma entera. Incluyo en el procedimiento las etiquetas de grado cero que quedaron fuera en pasos anteriores. Si un primo se quita por el primer tipo, su déficit en una de las dos cuentas excede $\theta t^2 U_r$. Además de los déficits iniciales, se puede cargar como máximo un registro por pareja ordenada que lo ligaba a un primo quitado anteriormente. Para una parte del segundo tipo se cargan sus parejas internas, que pagan la suma de $\theta t^2 U_p$ pues $\theta t^2\le1/2$. Esos cargos no se repiten con los anteriores. Con $x=m^{-1}\sum_{p\in S}U_p=\kappa s s_S/\beta$ se obtiene
$$
 \theta t^2 x
 \le (D_0'+M(S,S))/m
 \le D_0'/m+\omega_n+\frac{3}{\kappa s^2}x^2 .                             \tag{22}
$$
Aquí se usa la matriz **antes** de la iteración, que cumple (18) con $W=C^\circ$, pues $M(S,S)=N(S,S,C^\circ)$ y $s_{C^\circ}\le 3s\beta/2$ en el suceso favorable.

Pongo $C_2=3/(\kappa s^2)$. En una parte del segundo tipo con $x_B=\sum_{p\in B}U_p/m\le\kappa s^2/16$ se tiene por (18) $x_B/2\le\omega_n+C_2x_B^2$, luego $x_B\le4\omega_n$. Elijo $\theta$ tal que $D_0'/m+\omega_n=o(\theta^2)$ con los mayorantes deterministas del suceso y $\max U_p/m=o(\theta)$. Cada paso aumenta $x$ en $o(\theta)$. No se puede alcanzar $x=\theta t^2/(4C_2)$ por primera vez o cruzarlo, pues en ese paso $x\le\theta t^2/(2C_2)$ y (22) exigiría $\theta t^2 x/2=o(\theta^2)$, lo que contradice la cota inferior de $x$. El caso de margen fijo funciona de igual manera pidiendo, por ejemplo, $D_0'/m+\omega_n<\theta^2 t^4/(16C_2)$ y $\max(\max U_p/m,4\omega_n)<\theta t^2/(4C_2)$.

Por tanto $s_{C^\circ\setminus A}=o(\beta)$ y rige (1) en el soporte final $A$. Cuando $\lambda_n=0$, (20) también da $s_C-s_{C^\circ}=o(\beta)$ por Mertens. Para ambas elecciones que tienden a cero, $s_A=(s+o(1))\beta$ y lo mismo con su masa correspondiente en cada subbanda fija, por la versión simultánea de (20). Como $|A|\le Q s_A$ y $|A|\ge n^c s_{A\cap(n^c,Q]}$ para cada $u<c<v$, resulta $|A|=n^{a+o(1)}$. La afirmación $s_{C\setminus A}=o(\beta)$ por sí sola no diría cuántos primos se quitan.

Al estabilizar no queda parte que infrinja la condición del segundo tipo. La cota (18) da la superior de (2a). Para la inferior se descompone $A^3$ en la caja $S\times T\times W$ y las otras siete de la partición. La cuenta total es $2\sum_{r\in A}d_r=(2\kappa s^2+o(1))m=(2\kappa n/s)s_A^3+o(m)$ por (1). Basta restar las siete superiores. Tomando $W=A$ se obtiene (2).

Finalmente, los grados mínimos de las dos estrellas, completa y restringida a $L$, son $\gg_{\kappa,s,t}\ell^3$. Sus cuaternas ordenadas reales tienen ocho hojas distintas. Las malas se acotan por $\sqrt{\xi_n}U_r^4$ en ambas, que dividido por cualquiera de los dos factoriales descendentes de orden cuatro tiende uniformemente a cero por (1). Se obtiene (3).

### 5.4. Distribución dentro de cada estrella

En los regímenes con errores que tienden a cero se puede pedir también la siguiente consecuencia de (2a). Para intervalos de exponentes $J_1,J_2\subseteq(u,v]$ de la forma $(c,d]$, pongo $\mu((c,d])=\log(d/c)/s$. Ordeno de ambas maneras cada pareja de la estrella de $r$. La proporción que cae en $J_1\times J_2$, tomando $\log_n p,\log_n q$ en esos órdenes, puede exigirse igual a $\mu(J_1)\mu(J_2)+o(1)$ **uniformemente en $r,J_1,J_2$** tras una poda adicional de masa $o(\beta)$.

En efecto, sea $n_r(J_1,J_2)$ la cuenta local. Para toda parte $S\subseteq A$, (2a) y la masa de los prefijos dan
$$
      \sum_{r\in S}\big(n_r(J_1,J_2)-2U_r\mu(J_1)\mu(J_2)\big)=o(m)
$$
uniformemente. Tomando por separado las partes de error positivo y negativo queda la misma estimación con valores absolutos dentro de la suma sobre $A$. Para una malla fija de extremos se pueden sumar todas estas cotas. Elijo mallas uniformes crecientes por diagonal de modo que la suma total siga siendo $o(m)$, con distancia máxima entre extremos tendiendo a cero. Quito los primos para los que alguna desviación de la malla excede $\eta U_r$, con $\eta\to0$ suficientemente lenta. La suma de sus capacidades es $o(m)$. Las etiquetas y registros eliminados aumentan el déficit inicial del §5.3 en $o(m)$, pues por registro se alteran a lo sumo seis cuentas unitarias. Se puede repetir la poda de ese apartado con tolerancia que tienda a cero suficientemente despacio y considerando los eliminados como de grado cero. La cota (18) sigue vigente. En cada etiqueta final se han perdido a lo sumo $o(U_r)$ registros desde la primera malla por las dos cotas de (1) sobre el grado total. Sale la afirmación para la malla y para todo intervalo por encaje monótono y continuidad de $\mu$. Los filtros hereditarios, las clases supervivientes y los vetos se respetan en ambos pasos.

## 6. Reconstrucción con las ternas

### 6.1. Los residuos forzados y los que aún pueden variar

Dado un conjunto de etiquetas con clases conocidas, en cada estrella con cuatro parejas ya conocidas se ensayan sus intersecciones $\mathcal V_r$. Cuando una es unitaria fija la clase del centro, que debe pertenecer a todas las intersecciones. Repetir hasta estabilizar es determinista y polinómico en $n$ por semilla. No hay que indicar qué cuaternas son buenas, ni las posiciones, ni el orden de los pasos. Toda otra asignación con esas ternas realizables en $I$ y los datos de la semilla tendrá las mismas clases si se alcanza todo $A$.

**Cualquier semilla de masa positiva relativa funciona.** Supóngase que la propagación se estabiliza con un conjunto conocido $X$ de masa $\ge\delta\beta$ para $\delta>0$ fijo y queda $Y=A\setminus X$. En cada $r\in Y$ el número de parejas enteramente en $X$ es $o(d_r)$ uniforme. Si tuviera una fracción positiva, entre ellas habría una cuaterna buena por (3) y $d_r\to\infty$ uniforme. Así $N(Y,X,X)=o(m)$ y (2a) implica $s_Y=o(\beta)$. Si $Y$ fuera no vacío, en cada centro de $Y$ todas las parejas salvo $o(d_r)$ tendrían al menos una etiqueta en $Y$, de donde
$$
       M(Y,Y)\ge (1-o(1))\sum_{r\in Y}d_r
                \ge (1-o(1))\sum_{r\in Y}U_r.
$$
Contradice la cota para partes pequeñas de §5.3. En particular dos soluciones **distintas** sobre las mismas etiquetas que conserven las ternas dadas solo pueden coincidir en masa $o(\beta)$ si la primera cumple la conclusión reforzada. Es suficiente que la segunda conserve un testigo en $I$ por terna. Las posiciones se pueden cambiar. El argumento de propagación no conoce la segunda solución.

En cambio, para $k=2,3$ parejas en un centro, de productos $m_i$ y testigos interiores $x_i$, sea $J=\lfloor H/(2Q^2)\rfloor$. Entre $0\le j_i\le J$ hay una fibra de la aplicación
$$
          (j_i)\longmapsto(j_1m_1-j_im_i\bmod r)_{2\le i\le k}
$$
de cardinal $\ge(J+1)^k/r^{k-1}$. Restar una solución de la fibra da ese número de desplazamientos comunes distintos módulo $r$, incluido cero, porque $J<r$ y los productos son unidades. Todos conservan testigos en $I$ al desplazar cada $x_i$ por el múltiplo correspondiente. Por tanto **cualesquiera tres** parejas en la primera banda de la tabla admiten al menos $n^{0{,}055}$ opciones eventualmente, por $3-8v=0{,}0552$. En la segunda, **cualesquiera dos** admiten al menos $n^{0{,}099}$ por $2-5v=0{,}0995$. No se exige grado exacto a los testigos alternativos. Para la primera banda cuatro es el mínimo en este sentido local.

### 6.2. Primero el prefijo

En el sistema de ternas enteramente contenidas en $A\cap L$ cada etiqueta tiene grado $d_r^L\gg n^{v-b}$ por (1). El número de etiquetas es $\le n^b s_A=O(n^{b-\tau})$. La proporción de cuaternas buenas es $1-o(1)$ uniformemente. Adapto el árbol de [B-184 §6](../emparejadas/informe.md) y la cuenta de marcas de [su revisión §4](../../reviews/estrellas/informe.md).

Para cada raíz en $A\cap L$ genero un árbol de profundidad $j$ fija. En cada nodo elijo uniformemente una cuaterna ordenada buena de parejas en el prefijo, ordenando canónicamente dentro de cada pareja. Prohíbo toda reutilización de etiquetas ya escogidas en el árbol. Si $d$ es el grado en el prefijo, quedan $\gg_j d^4$ elecciones porque se pierden $O_j(1)$ parejas por la propiedad de emparejamiento. Prescribir un hijo concreto en cada una de $i$ parejas de hijos distintas cuesta probabilidad condicional $O_j(d^{-i})$ dado todo lo ya construido.

Si se fijan los valores y lugares de $k$ hojas, marco esas hojas y propago hacia arriba una marca a cada padre de una pareja con ambos hijos marcados. El uso único de esa pareja en las ternas dadas fuerza la etiqueta del padre o impide la prescripción. A profundidad $i$ sean $m_i$ las marcas, $c_i$ las parejas con alguna y $b_i$ las parejas con dos. Escribo
$$
   \gamma_0=0,\qquad \gamma_i=\tfrac12+\gamma_{i-1}/8
                       =\tfrac47(1-8^{-i}).
$$
Se tiene $m_i=c_i+b_i$, $b_i\le c_i$ y $b_i\le4m_{i-1}$. Por tanto
$$
 c_i-\gamma_i m_i+\gamma_{i-1}m_{i-1}
  =(1-\gamma_i)(c_i-b_i)+\gamma_{i-1}(m_{i-1}-b_i/4)\ge0 .
$$
Sumando queda $\sum c_i\ge\gamma_j k$. Al revelar el árbol de arriba abajo se multiplican los costes de los hijos forzados. Para dos árboles independientes de la misma raíz, dado el primero, la probabilidad de que compartan al menos $k$ hojas es $O_j(n^{-(v-b)\gamma_j k})$. Hay un número acotado en función de $j$ de maneras de prescribir esas coincidencias.

Tomo una muestra auxiliar del prefijo activo con probabilidad independiente $\pi=n^{-\gamma_j(v-b)+\sigma}$ por primo, con $0<\sigma<\gamma_j(v-b)$. Sea $Y$ la probabilidad, dado el resultado, de que todas las $h=8^j$ hojas de un árbol caigan en la muestra. Tenemos
$$
       \mathbb E Y=\pi^h,\qquad
       \frac{\mathbb E Y^2}{(\mathbb E Y)^2}
       \le1+O_j\left(\sum_{k=1}^h n^{-\sigma k}\right)=1+o(1).
$$
La segunda cuenta usa $\pi^{2h-k}$ para exactamente $k$ coincidencias. Por Cauchy la probabilidad de que haya un árbol es $1-o(1)$ uniforme por raíz. Hago la unión de $\lceil3\log_2 n\rceil$ muestras independientes. Como el fallo individual es eventualmente $<1/2$, la unión sirve para todas las raíces con probabilidad $1-o(1)$. Por Markov hay una semilla que sirve con
$$
            O\left(n^{b-\tau-\gamma_j(v-b)+\sigma}\ell\right)
$$
etiquetas. Se resuelve el prefijo subiendo desde las hojas. Por (1) y (3), cada etiqueta restante tiene una cuaterna buena enteramente en ese prefijo y se resuelve en un paso.

Haciendo $b$ cercano a $u$, $j$ grande fijo y $\sigma$ pequeño fijo se aproxima por arriba
$$
                 u-\tau-\tfrac47(v-u)=d_0-(v-u)/14 .
$$
Se eligen las constantes antes de pasar al límite. Si se prescribe $b$ de antemano se conserva la fórmula con $b$. Para un sistema de ternas dado se cuentan también las identidades de la semilla. Para todo $\epsilon>0$ fijo se obtiene a lo sumo $\exp(O(n^{d_0-(v-u)/14+\epsilon}\log n))$ perfiles con la elección anterior de parámetros.

## 7. Sin las ternas

### 7.1. Listas que permiten cambiar todas las parejas

Este apartado conserva la elección libre **inicial** arbitraria con $w=o(1)$ y exige $\kappa\ge1$. Pongo $s_0=ts=\log(b/u)$. Dadas solo las etiquetas y clases del prefijo activo $A\cap L$, para cada $r\in A$ conservo $z$ si hay un emparejamiento de al menos
$$
                          \tfrac34 V_r
$$
parejas de $(A\cap L)\setminus\{r\}$ con $z\in\mathcal V_r(e)$. El centro real pasa por (1). Pruebo que se puede exigir simultáneamente
$$
       \#\{\text{opciones en }r\}\ll n^{4b-2} r^2\ell^2 .                  \tag{23}
$$
La selección de la muestra se debe tratar antes de adaptar las clases.

Fijo los residuos originales de todo $L$ y el intervalo ampliado $I^+=[1-H,n]\cap\mathbb Z$. Para cada $r\in P^\circ$ y $z\bmod r$, construyo el grafo de las parejas de $L\setminus\{r\}$ con testigo en $I^+$ para $z$. Sea $W_r(z)$ su número de aristas. Si $W_r(z)<\tfrac34s_0^2 n/r$ y $k_r=\lceil 3 V_r/4\rceil$, la probabilidad de que $C^\circ$ contenga un emparejamiento de $k_r$ aristas del grafo es a lo sumo
$$
       \binom{W_r(z)}{k_r}\beta^{2k_r}
           \le (e\beta^2 W_r(z)/k_r)^{k_r}\le(es/\kappa)^{k_r}.            \tag{24}
$$
Se usan $k_r!\ge(k_r/e)^{k_r}$ por comparación integral y $V_r=\kappa s_0^2 Q/(s r)$. Tenemos $es<1$ pues $s<1-\log 2<1/3$ y $e<3$. El mínimo de $k_r$ es $\gg\ell^3$ por el recorte superior. La unión sobre $r,z$ cuesta $o(1)$.

En §5.1 se añade a las partes admisibles, antes del traslado, la prohibición de todos esos emparejamientos para todos los $r\in P^\circ$, pertenezcan o no a la parte. La cota es hereditaria. Para minorar la esperanza puedo devolver el vacío en los fallos de (24), por Cauchy como en §4.4. La pérdida esperada es $o(m)$. Esto evita confundir la probabilidad de la unión en (24) con la cola exponencial del máximo. Después del traslado, un emparejamiento que admita $z$ en $I$ se retraduce a uno para $z-j$ en $I^+$. Por tanto obliga a $W_r(z-j)\ge\tfrac34s_0^2 n/r$.

Para acotar estas últimas opciones doy la cuenta de Fourier, comparando con [B-184 §7](../emparejadas/informe.md). Para cada pareja, los testigos de las clases originales en $I^+$ forman una progresión de paso $pq$ de longitud $(n+H)/(pq)+O(1)<r$. Cada uno da un residuo distinto. La media de $W_r$ es a lo sumo $(s_0^2/2+o(1))n/r$ por Mertens y $n^{2b}=o(n)$. En la transformada no normalizada, para $a'\ne0$ cada progresión cuesta $\ll\|a'pq/r\|^{-1}$ por la geométrica, con $\|\cdot\|$ la distancia al entero más próximo. Los productos $pq\le n^{2b}$ son distintos y a lo sumo $1+n^{2b}/r$ ocupan el mismo resto. Ninguno es múltiplo de $r$. Por tanto
$$
       \max_{a'\ne0}|\widehat W_r(a')|\ll n^{2b}\ell,\qquad
       \sum_{a'\ne0}|\widehat W_r(a')|\ll n^{2b}r\ell .
$$
En la segunda desigualdad se sumó por pareja, permutando las frecuencias por $pq$. Parseval, con divisor $r$, da varianza sumada $\ll n^{4b}\ell^2$. Cada opción anterior dista de la media $\gg_{s_0} n/r$. Sale (23), uniforme en el traslado elegido.

En un soporte activo **fijo** de cardinal $M$ con las propiedades del §5.3, el prefijo cuesta $\le n^{O(n^{b-\tau})}=n^{o(M)}$ posibilidades. Por (23) hay $\le n^{(4b-2+2v+o(1))M}$ perfiles. Cuando $4b+v<2$ esto ahorra una potencia por etiqueta frente a $n^{(v+o(1))M}$ opciones libres, pues para todo $c<v$ hay a lo sumo $O(n^{c-\tau})$ etiquetas activas por debajo de $n^c$. En las dos bandas estrechas, los exponentes por etiqueta $4u-2+2v$ a los que se puede aproximar por arriba son $0{,}2082$ y $0{,}2802$. No se afirma que todas las asignaciones libres en una muestra pasen (23).

### 7.2. Semilla activa para una familia de perfiles determinada antes de la muestra

Para un diccionario finito no vacío $\mathcal D$ de perfiles de $P$, uno cualquiera de sus perfiles y **cualquier** soporte activo $A$, existe una semilla $S\subseteq A$ con
$$
                 |S|\le\lfloor\log_2|\mathcal D|\rfloor                   \tag{25}
$$
que recupera las clases del perfil en $A$. Se admiten repeticiones en el diccionario y se fija la regla de desempate por menor residuo. Mantengo los perfiles compatibles con los ejemplos conocidos. En cada etiqueta predigo el residuo más frecuente entre ellos. Si fallo en una etiqueta activa, guardo la etiqueta y su clase verdadera y restrinjo el diccionario a los que la aciertan. Sobrevive a lo sumo la mitad, pues la predicción descartada tenía al menos tantas ocurrencias como la clase verdadera. Siempre sobrevive el perfil objetivo. Así se llega a una predicción correcta simultánea con (25). Para decodificar basta restringir una vez por la semilla **sin ordenar** y aplicar la regla. No hay que transmitir el historial.

Es una reconstrucción por predicción. Puede haber perfiles compatibles que no coincidan con la predicción en $A$. Si se da una semilla que se promete elegida por este procedimiento, su salida es única en $A$. La prueba es la del algoritmo de aprendizaje por mayoría y eliminación de hipótesis. No se afirma unicidad entre todas las soluciones que aciertan esos ejemplos.

**Aplicación con la premisa de B-190.** Uso `research/packets/recuperacion/informe.md`, (9)–(11) y (17), de la referencia indicada en §9. En su tramo de entrenamiento $(u,b']$ con $u<b'<v$ fijo, la longitud de las dos listas es $O(n^{(3b'-1)/2}\ell^9)$ con su $\delta=\lceil10\log_2(2n)\rceil^{-4}$. De cada palabra tomo una sola salida, eligiendo por primo el menor maximizador de la puntuación $\langle\Psi,X_{p,z}\rangle$ de (10) de esa fuente. El diccionario lo forman **todas** esas salidas, con todos los $H$ traslados permitidos, sin filtrar por éxito.

Para precisar la entrada, en la notación de B-190 el cociente de masas total y de entrenamiento tiende a $r_0=\log(v/u)/\log(b'/u)$. Para una palabra extraída del minimizante con sus clases verdaderas y que cumpla (4) de B-190, su (9) acota el error cuadrático $\|\Psi-g_D\|^2$ y $r^2 e$ conjuntamente por $6X$, donde $X=(2r-1)w_*+o(1)$, $r\to r_0$ y $\mathbb E\Psi=re$. Su identidad tras (10) compara la puntuación de cualquier perfil $B$ con $w_B$ mediante
$$
 \mathcal V_\Psi(B)-w_B=s_P^2+R-C(B)+\|\Psi-g_B\|^2+2\mathbb E(\Psi\,1_{B=0})\ge0
$$
con su $R=o(1)$ y $C(B)=\mathbb E B(B-1)$. Aplicada al minimizante, el primer sumando cuesta $\le2R$, y los dos últimos $\le6\max(1,2/r)X$. La minimización de la puntuación es separable porque su único término variable es $-2\langle\Psi,B\rangle$. Por (17) resulta una salida sin trasladar con pérdida a lo sumo
$$
          [1+6\max(1,2/r_0)(2r_0-1)]w_*+o(1)=o(1).
$$
Uso esa salida **fijada antes** de muestrear como perfil de §3. La probabilidad solo requiere este perfil. Después de elegir parte, traslado y registros y de terminar todas las podas, el perfil restringido pertenece a las proyecciones del diccionario. Por tanto (25) devuelve la semilla realmente activa anunciada, pues
$$
 \log|\mathcal D|\ll \log H+n^{(3b'-1)/2}\ell^{10}
                     \le n^{d_0+\epsilon}
$$
eventualmente tomando $b'-u$ suficientemente pequeño. La constante de la cota de tamaño de la semilla se absorbe también eligiendo margen estricto en el exponente. Esta prueba admite todos los vetos de §5.2. Los ejemplos se eligen **tras** la poda. No se exige que las dos listas iniciales ni sus residuos pertenezcan a los activos finales.

Con extremos racionales fijos se puede generar cada entrada del diccionario en tiempo polinómico en $n$ por la construcción de B-190. La decodificación por pluralidad cuesta aquí un recorrido del diccionario, potencialmente exponencial. Dado el soporte, el recuento por proyecciones es directamente $\le|\mathcal D|$. Si se codifica en su lugar la semilla con sus identidades y residuos hay $\exp(O(n^{d_0+\epsilon}\ell))$ códigos. Con $\epsilon<(v-u)/2$ el logaritmo de cualquiera de esos recuentos es $o(n^{u-\tau})$. La semilla con ternas de §6 da una potencia aún menor.

## 8. Doble conteo, falsaciones y consecuencia para el 688

### 8.1. Una obstrucción al recuento de estrellas por separado

El recuento de estrellas con grados, sectores, parejas y desplazamientos (3), aun añadiendo (2) y (2a), **admite saturación** cuando las clases de las hojas se pueden elegir de nuevo al pasar de un centro a otro. Esto vale para cada $\kappa>0$ fijo en la misma banda y ley de $C$, sin hipótesis alguna de cobertura ni de pérdida.

En efecto, como tabla previa abstracta tomo todas las ternas distintas con pesos
$$
                        g_{\{p,q,r\}}=\frac{2\kappa n}{s p q r}.
$$
Se tiene $G=O(n^{1-3u})=o(1)$. Antes de los recortes de etiquetas y productos, las cargas de los centros son $(\kappa s+o(1))n/r$ y las de dos acompañantes en $L$ son $(t^2\kappa s+o(1))n/r$ por Mertens, descontando diagonal y centro. La carga de una pareja es $\le(2\kappa+o(1))n/(pq)$ uniformemente. Se hacen los mismos recortes de etiquetas y productos con coste $o(n)$ por estas cargas. Es precisamente la tabla $g^0$ de §4.2, por lo que su comparación (17a) es trivial.

Se aplican (4) y §§3.2–5.3 sin posiciones, sin la prueba de cuarto acierto, sin los vetos y sin el filtro de §7.1. En cada paso solo se usaron las cargas, la independencia de monedas, las propiedades de los emparejamientos y el peso máximo. En particular las cuatro parejas de (15) siguen teniendo ocho hojas distintas. Queda una familia abstracta de ternas con (1), (2), (2a), la condición sobre partes pequeñas y la primera intersección de (3) salvo una proporción $o(1)$ en cada estrella. No hace falta ninguna elección de clases para esos recuentos.

Incluso se puede realizar cada estrella por separado con cualquier residuo del centro. Para fijar una pareja nueva $\{p,q\}$ elijo una posición $H<y\le n-H$ en la clase del centro y le asigno a ambas hojas su clase de $y$. Evito todo acierto de las hojas anteriores en $y$ y todo acierto de las nuevas en los testigos anteriores. En el recorrido de la clase del centro de longitud $\asymp n/r$ cada una de las $O(d_r)$ restricciones excluye a lo sumo $O(n/(r n^u)+1)$ puntos por coprimalidad, también si se evita repetir posiciones. La fracción perdida es $O(d_r(n^{-u}+r/n))=o(1)$ por $d_r\le\kappa sQ/r$ y $v<2u$. Así se consigue grado exactamente tres y la segunda parte de (3) en esa estrella. Si se quieren incluir las demás etiquetas como inactivas en ese ensayo, cada una evita a lo sumo $d_r=o(n^u)$ residuos.

Por tanto contar cuántas estrellas pasan estos requisitos sin comprobar la compatibilidad **entre** ellas no puede producir un déficit. En el modelo las clases que desempeñan el papel de hoja pueden variar con el centro. Este es exactamente el paso que impide usarlo como perfil del problema.

### 8.2. Controles de falsación

* **Ocho hojas.** La cuenta de §3.3 fallaría si se aplicase a cuaternas cualesquiera antes de eliminar conflictos. El [control](verificar.py) integra sobre los $2^8$ subconjuntos de ocho etiquetas y sobre las marcas por sus pesos. Además de una cuaterna disjunta con desplazamiento común, hay catorce con solapamiento. En una con seis hojas la esperanza real es $75/32768$ y la predicción que impone ocho es $75/131072$. El modo adversario cambia la potencia en este mismo cálculo.
* **Trasladar listas.** Con $n=150000$, centro $59$, parejas $(61,109),(97,89),(71,73),(67,127)$ y testigos $95644,83313,40479,26850$, la intersección de $\mathcal V$ es unitaria. Al trasladar las clases y los cuatro testigos en $3999$ aparecen los desplazamientos $0,46$ respecto del nuevo centro. Ambos sistemas conservan grado exacto. Los $T_{r,e}$ del primer sistema ya advertían del riesgo. Esto refuta trasladar sin más la conclusión literal de unicidad local y explica la elección de (3).
* **Dos centros con el mismo exterior.** En $n=90000$ uso la terna común $(59,61,173)$ y las parejas privadas $(67,151),(163,181),(101,191)$ del primero y $(139,179),(73,127),(83,103)$ del segundo. Los residuos exteriores están en el programa. Las tres parejas privadas dejan $\{33,39\}$ y $\{13,20\}$. Al imponer la terna común quedan exactamente $(33,13)$ y $(39,20)$, que pasan los tests unitarios en los dos sentidos. En ambos centros la intersección de los cuatro $T_{r,e}$ es vacía. Las siete posiciones son distintas y de grado exactamente tres en cada solución. Los centros tienen grado cuatro y las demás etiquetas grado uno. Es otra falsación de la unicidad conjunta, complementaria al [ciclo de cuatro centros de la revisión de B-184](../../reviews/estrellas/informe.md). No contradice la existencia de una semilla que permita la propagación. Los casos numéricos controlan pasos finitos, fuera de las condiciones de banda y grados asintóticos.

### 8.3. Criterio y cuestión pendiente

Fijada una banda y las constantes, se puede pedir el tope de registros **solo** para sistemas que cumplan las restricciones demostradas con márgenes fijos positivos, por ejemplo $1-\delta$ en las cotas inferiores de (1), error $\delta m$ en (2) y (2a), proporción buena $\ge1-\delta$ en (3), $s_A/\beta$ a distancia $\le\delta$ de $s$ y, si conviene, las restricciones de §§6–7 en sus respectivos dominios. Para §7.2 se puede exigir la pertenencia a la familia preseleccionada. Se toma el máximo sobre todas las partes y asignaciones permitidas en cada muestra. Para los vetos se puede tomar el mínimo sobre ellos de ese máximo.

Si para **todo** $n$ suficientemente grande, en un suceso de probabilidad al menos $\exp(-o(n^{u-\tau}))$, ese máximo fuera $\le(\kappa s^2/3-\delta')m$ con alguna $\delta'>0$ fija, no podría haber ninguna subsucesión con $w_*\to0$. En efecto, en cualquiera de ellas el suceso favorable de §1.2 obligaría a superar el tope, y la probabilidad de fallo es menor que la probabilidad exigida para el tope. Las mejoras de §5.1 permiten el mismo razonamiento con probabilidades más pequeñas en el régimen indicado allí. Las condiciones de ausencia de relaciones de [B-189 §5.3](../soporte_critico/informe.md) se pueden mantener condicionando en un suceso de probabilidad $1-o(1)$. La probabilidad del tope se debe exigir dentro de esa ley. No basta eliminar de un suceso ya pequeño todas las muestras con relaciones.

Se obtendría así $\liminf w_*>0$. Si $w_0>0$ es una cota inferior de ese límite, toda cobertura con corte fijo $c<u$ contiene la banda y por monotonía exigiría $1+w_*\le\log(1/c)+o(1)$ por Mertens y un redondeo por primo. Se excluyen todos los $c$ estrictamente entre $\exp(-1-w_0)$ y $u$. Añadir primos conserva la cobertura, de modo que $\limsup\varepsilon_n\le \exp(-1-w_0)<1/e$. No he demostrado tal tope.

**Primer ensayo siguiente.** En la familia preseleccionada del §7.2, fijar un perfil completo y contar, para cada primo del tramo superior, el emparejamiento de parejas en el prefijo que admiten **su única clase fijada**. Una prueba suficiente sería que, en una parte de las muestras de la probabilidad indicada, para cada una de las salidas trasladadas hubiera una masa $\gg\beta$ de etiquetas en las que ese número cae por debajo de $(1-\delta)V_r$. En la versión con masa de todo $C$ controlada, no se puede ocultar esa masa al escoger $A$. En efecto $s_{C\setminus A}=o(\beta)$, y en $A$ la condición contradice (1) usando que ampliar los posibles compañeros a $C\cap L$ solo aumenta el emparejamiento. Para una unión sobre el diccionario bastaría una estimación exponencial de que se pasa la prueba, de orden $\exp(-c n^{u-\tau})$ uniforme **en sus salidas** y que deje un margen fijo común. La cuenta (24) solo sirve si el grafo original tiene pocas aristas. El modelo del §8.1 impide sustituir esa prueba por la cuenta de desplazamientos sin las clases compartidas.

## 9. Procedencia, huellas y reproducción

Autor de B-192 en `r20/estrellas_criticas`. Base de reserva `2d63bb3dd4eef28e3119f47b6437bed0c343954e`, cabeza de la copia `cceebc1d98be806acf817232bc335be0696f335c`, versiones de estado, prioridad y catálogo `31/6/54`. La diferencia era la reserva. Clave `96beb73ebc2754b778e004bdf64bf65bfcbeb89b0128c215288d4101dd5dfa09`. Sin remoto. Cotejé después `main` en `3dd29c49cc958f54777b681517776e6750b3143b` y `9914ae3a7ffc5683e65d27f5f3e7286ca56a0815`, versiones `37/6/59`, sin cambios en las fuentes de la ficha ni en la reserva. En `a02ea3722c7d105da29b8231a9ee62c243298173`, versiones `37/6/60`, siguen iguales la reserva y las fuentes citadas. B-190 se añadió después de la asignación. El informe y el programa de su autor se cotejaron en `39193024d0c878bbbb8f28f9a553d09c76182bd6`. Su (17) se aceptó como prueba escrita en la versión 37, con la precisión del revisor sobre palabras extraídas con las clases del minimizante. No empleo la observación adicional del revisor.

Leí las cinco fuentes de la ficha y las demostraciones utilizadas. La propuesta de anticipar la cuenta a la selección proviene del encargo a partir de B-184. De B-189 proceden el muestreo crítico, los pesos por posición, la concentración del máximo previo y las exclusiones. La función de las tres coordenadas de §4, la cota de niveles medios del §2 y la combinación de podas y compresiones se someten aquí a revisión. De B-190 uso en §7.2 la salida por palabra en la banda fija, con el máximo separado en cada primo. Consulté sus antecedentes B-52 y B-102, B-166 §1 y partes de §5 sobre el muestreo y las comparaciones de excesos, y las entradas de conteo elemental de B-176 y B-182. La lectura del archivo histórico, mapa, diario, intentos, programas de terceros y secciones ajenas a las dependencias fue selectiva.

| Fuente desde `research/` | SHA-256 |
|---|---|
| `packets/emparejadas/informe.md` | `c0d9b3140d50f30bc10238ca6797b41be07dfcc31259f53b6ec009a062e22b07` |
| `packets/emparejadas/alcance.md` | `4b44e058af54aa253b81e292e9877735393a005867284df1848927745e9d7513` |
| `packets/emparejadas/verificar.py` | `92c20ee1d589e1c5b4b385c573be53b1c03bf261d397d4af27e5f6d3af83e055` |
| `reviews/estrellas/informe.md` | `046fd8ffead65ac65c3227c26a135f4de20f6ccf93a30371ddce982a21c7cb6a` |
| `reviews/estrellas/control.py` | `31983e9d577ad4b966f1c8a1653d1a4a79e654f2462a6917d9c371057bfcc18e` |
| `packets/soporte_critico/informe.md` | `8f9f72932fe03030b313ce84c184f164663a51807f5cc942c5e13ed23e602598` |
| `packets/soporte_critico/alcance.md` | `081045f353743a51bb0d37ae55d07373f83fb16319430f0b2daf956f3210af41` |
| `packets/soporte_critico/verificar.py` | `6fb77385a6a87cc94860b9e79fe5df3cf62c809a8d5dee531770237414c81cbc` |
| `reviews/soporte/dictamen.md` | `858790b2441a7dfdf5b224529858df13ae9d4c8baea26958aa8a0d6e25acbe80` |
| `packets/recuperacion/informe.md` | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| `packets/recuperacion/verificar.py` | `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e` |
| `packets/recuperacion/alcance.md` | `a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0` |
| `reviews/puntuacion/informe.md` | `4071ee622e6eafa637e47b713f0dbc628e194d59fe828a4bd59073c56182830d` |
| `reviews/puntuacion/control.py` | `7d120423cf119d3713bb56e5e628c430a53b590ac8e37d70f58c8571809ea0a8` |
| `packets/global/logaritmica.md` | `dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390` |
| `packets/global/verificar.py` | `32dd9ffa59c2b4e0b34cdaa94a8f30d34504c960e52f7e9f30d53f60307fbbfa` |
| `packets/distancia/informe.md` | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| `packets/distancia/verificar.py` | `c37caa971a742afcbeccdb7b044b5c145f87c4f3d52c9755dc39cdda9c07c125` |
| `packets/poisson_minimo/informe.md` | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `packets/poisson_minimo/verificar.py` | `07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b` |
| `packets/listas_intervalo/informe.md` | `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224` |
| `packets/listas_intervalo/verificar.py` | `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a` |
| `reviews/separadas/informe.md` | `27190f18b7273427c92b5d40536d23c3211ac6cc5fa3fc60815083aaa0792958` |
| `reviews/separadas/control.py` | `aa0088ae3a33527690409f5a890a01d7d1d067038883dcf679ed192c26c816cd` |

### Comandos y resultados

Con Python 3.12.14, desde la raíz de la copia, estos comandos reproducen las ejecuciones, efectuadas con captura separada de salidas y códigos y diez segundos de límite por modo. Los dos últimos programas ajenos se ejecutaron desde los bytes de Git para no incorporarlos a la copia.

~~~sh
git status --short --branch
git remote -v
git rev-parse HEAD main
f=research/packets/estrellas_criticas
for g in "$f/verificar.py" research/reviews/{estrellas,separadas}/control.py \
    research/packets/{emparejadas,soporte_critico,distancia,global,poisson_minimo,listas_intervalo}/verificar.py
do
  python3 -B "$g"
  python3 -B "$g" --self-test
  python3 -B -O "$g"
  python3 -B -O "$g" --self-test
done
for obj in 39193024d0c878bbbb8f28f9a553d09c76182bd6:research/packets/recuperacion/verificar.py \
           3dd29c49cc958f54777b681517776e6750b3143b:research/reviews/puntuacion/control.py
do
  git show "$obj" | python3 -B -
  git show "$obj" | python3 -B - --self-test
  git show "$obj" | python3 -B -O -
  git show "$obj" | python3 -B -O - --self-test
done
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings "$f/verificar.py"
git diff --check
git diff --no-index --check /dev/null "$f/verificar.py"
git diff --no-index --check /dev/null "$f/informe.md"
python3 tools/check_public.py
~~~

El [verificador](verificar.py) tiene SHA-256 `f9144da7d33ca80c6036d76a15677d8c857988adea02fd6c5676cdd47b2e0564`. Los cuatro modos propios dieron códigos $0,10,0,10$ y tiempos de pared aproximados $0{,}712$, $0{,}039$, $0{,}732$, $0{,}121$ segundos en la ejecución cronometrada. Las salidas respectivas sin y con el fallo provocado, idénticas con y sin optimización, fueron

~~~text
CONTROL_OK bandas= 4 Fourier= 240 alturas= 3364 traslado= [[0], [0, 46]] exterior= [(33, 13), (39, 20)] cuaternas= (1, 14) signos= 64 cajas= 192 aristas= 13 podas= (31652, 1024) perfiles= (344, 3)
VIOLATION: exponente de hojas 6 75/32768 75/131072
~~~

SHA-256 con salto final `df96fba43db0422c8400ccec888022dda627a0bb9fc23ddd3203462527903fe0` y `d57481ed9bc671df5efd47abc873f48048ec97739306b2106856d906e6d34667`. En las fuentes se reprodujeron también $0,10,0,10$, excepto en B-52, donde `--self-test` devuelve cero tras comprobar los fallos de los hijos. Entre los fallos se reprodujeron las dos soluciones del ciclo del revisor de B-184, la ambigüedad de tres parejas de su autor, el incremento negativo por el cuarto acierto en B-189 y los fallos de anclas y de esperanza de B-190 y su dictamen. Pasaron el control estático sin avisos, el control público local de la copia con 1818 archivos, 344 módulos, 171 lemas y objetivos, 50 investigaciones y 5 reservas, y los controles de espacios sin diagnósticos. En `--no-index` el código 1 indica la diferencia respecto del fichero vacío.

El control propio usa enteros y fracciones. Revisa las potencias, las marcas de los árboles, la inversión de Fourier mediante coeficientes enteros de potencias de una raíz de la unidad, las energías de (6), los recuentos de alturas, los testigos de §8.2, la esperanza al muestrear, la simetrización y la contracción de las tres máscaras, los recorridos con colores repetidos, los dos tipos de borrado y la predicción por pluralidad. El ensayo de potencias detectó durante su desarrollo que la cuarta banda no tiene el margen $4b+v<2$ del filtro de listas. Los cálculos finitos acompañan al argumento escrito. No prueban la transferencia asintótica ni la cota abierta de §8.3. No se ejecutó Lean, no hay dictamen independiente de esta aportación y no se modifica el estado del proyecto.
