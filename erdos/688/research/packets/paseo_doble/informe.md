# B-258 · Cuándo dos extremos determinan el paseo

Codex, producción `paseo_doble`, 27 de diciembre de 2026 UTC. Base de asignación `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, copia `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, rama `r20/paseo_doble`, versiones 82/13/143, reserva `6d270b9a0bbc035b17a8f747d155cdbe9fe1e98a480718da62740a1906b0154c`.

**Resultado de autor.** Hay una transición de orden uno. Con las celdas del §1 de tamaño intermedio y $w\to0$, a los **dos** pasos los extremos enteros permiten reconstruir casi siempre el orden de los primos y el sitio intermedio. A los **tres** pasos su ley está a distancia $o(1)$ del producto de las marginales, incluso con un orden de tres colores prescrito. Estos dos resultados valen en todo recorte de masa positiva para $D^2$, también en el de [B-237](../flujo_real/informe.md). Para celdas más gruesas ya hay mezcla en dos pasos. En el conjunto completo de sitios múltiples el umbral depende del **producto de los dos grados**. El §7 trata, simultáneamente, todos los cambios de sitio intermedio por un múltiplo de $pq$.

La transición y la imposibilidad de cambiar de primo sobre esa misma progresión son compatibles con pérdida decreciente en un diseño aditivo del §8. El detector por conmutación tiene así una obstrucción concreta. **Sigue abierta la mejora de $1/e$.** En el §9 doy la implicación con margen constante desde una discrepancia a escala fija y el siguiente ensayo aritmético. El §10 calcula directamente el perfil del cambio de orden de dos colores en los sitios múltiples.

**Ensayo y falsación.** Partí de la posibilidad de reconocer el orden $A,B$ frente a $B,A$ de dos bandas disjuntas usando solo los extremos. Quería combinar una separación impuesta por los saltos con una ley de mezcla derivada de $w\to0$ a la misma escala. Ensayé primero una sola etiqueta por primo y después las celdas. La prueba adversaria consistió en contar los caminos que conservan uno o ambos primos antes de contar circuitos de cuatro etiquetas. Para dar por separado el caso negativo exigí una distinción de orden uno con $w\to0$ arbitrariamente lento y un contraste que conserve tamaños, encuentros por parejas y unicidad de ternas.

## 1. Escalas, leyes y afirmaciones precisas

Sean $u=0{,}368$, $v=0{,}3685$, $P=(n^u,n^v]\cap\mathbb P$, $I=[1,n]\cap\mathbb Z$. La banda está estrictamente por encima de $1/e$, como se comprueba por la suma de $\sum_{j=0}^6 1/j!$. Se elige una única clase $a_p\bmod p$ por $p\in P$, con $1\le a_p\le p$. Escribo $I_p$ para su indicadora, $S_x$ para los primos que aciertan en $x$, $D(x)=|S_x|$, $E=\{D\ge2\}$,
$$
 s=\sum_{p\in P}p^{-1},\qquad w=n^{-1}\sum_{x\in I}(D(x)-1)_+,\qquad
 Z=\sum_x D(x)(D(x)-1),\qquad \mu(x)=D(x)(D(x)-1)/Z .
$$

Tomo un parámetro **real** $1\le L\le n^{0{,}06}$. Parto los $p$ residuos de $j_p=(x-a_p)/p\bmod p$ en
$$
 K_p=\lfloor L\sqrt n/p\rfloor
$$
intervalos cíclicos, iguales salvo redondeo, con giros y orden de las longitudes arbitrarios por fila. Caben en el presupuesto de B-237, pues $L p/\sqrt n\le n^{-0{,}0715}$. Una etiqueta $i=(p,J)$ se activa en la clase de $p$ para $j_p\in J$. Sean $I_i$ su indicadora, $p_i=p$ y $m=\sum_p K_p$. Todas las cotas son uniformes en las clases, $L$ y estas particiones. Para los promedios en $L$ basta usar una regla medible, por ejemplo ordenar desde cero con los intervalos largos primero.

**Paseo original en $H$.** Sea $H\subset E$, $Z_H=\sum_H D^2\ge cn$ con $c>0$ fijo. Empiezo con ley $\mu_H=1_HD^2/Z_H$. En cada paso elijo uniformemente una etiqueta activa $i$ del sitio y con ella un nuevo sitio de ley $1_HD I_i/\sum_H D I_i$. Este es el paseo de B-237, incluida cada vuelta al punto anterior. La marginal de todos los sitios es $\mu_H$. Una trayectoria de dos pasos se escribe $X,i,Y,j,U$, y puede leerse desde $Y$ en ambas direcciones. En particular
$$
 \Pr(Y=y,i,j)=1_H(y)I_i(y)I_j(y)/Z_H.
 \tag{1}
$$
La independencia de las dos ramas dado $Y$ resulta de esta definición estacionaria y la simetría de cada paso. No se suponen independientes los primos de $S_Y$. Las probabilidades condicionales solo se usan para etiquetas de masa positiva.

**Paseo auxiliar.** Empiezo con $\mu$, elijo la primera etiqueta uniformemente entre las $D$ activas, y cada nueva etiqueta uniformemente entre las activas **salvo la de llegada**. Por una etiqueta $i$ siempre muestreo un sitio con pesos $(D-1)I_i$ en $E$. Pongo
$$
 A_{ij}=1_{\{p_i\ne p_j\}}\sum_x I_i(x) I_j(x),\qquad
 S_i^*=\sum_j A_{ij}=\sum_x (D(x)-1)_+ I_i(x).
$$
Las etiquetas forman una cadena estacionaria de marginal $S_i^*/Z$ y transición $A_{ij}/S_i^*$. Para dos pasos la ley del centro y las etiquetas es $1_{p_i\ne p_j}I_i(y) I_j(y)/Z$. Dados $i,j$, el centro es uniforme en la intersección y los dos extremos son muestras independientes de las leyes indicadas para sus etiquetas. Se deduce multiplicando las probabilidades, pues el factor $D(y)-1$ se cancela. La misma cancelación da, para cualquier longitud, independencia de los extremos dadas las etiquetas del trayecto, con las leyes por la primera y la última. Escribo $C_L$ para la ley de los dos extremos del paseo auxiliar de dos pasos.

Uso $\mathrm{TV}(\nu,\nu')=\frac12\sum|\nu-\nu'|$ para probabilidades. Un color es una parte de una partición de $P$, con masa $\sum_{p\text{ del color}}1/p$ separada de cero. Puedo usar colores escogidos tras las clases. Condicionar a un orden de colores significa condicionar al suceso para las etiquetas sucesivas. En todo resultado condicionado las constantes pueden depender de la cota inferior de esas masas.

### 1.1. Resultado para todo $H$ de la masa indicada, con $w\to0$

1. En **tres pasos**, para todo el rango de $L$, la distancia en variación total entre la ley de los extremos y $\mu_H\otimes\mu_H$ es $o(1)$. En **dos pasos** vale lo mismo para $L$ acotado. Ambas afirmaciones admiten cualquier orden prescrito de colores, incluidas repeticiones de color.
2. En **dos pasos** con $L=n^{0{,}06}$, con probabilidad $1-o(1)$, $X,U$ admiten una sola terna $(i,Y,j)$ con $p_i\ne p_j$ tal que $I_i(X)I_i(Y)I_j(Y)I_j(U)=1$, incluso buscando $Y$ en todo $I$. Es la terna recorrida. Para $X,U$ independientes de ley $\mu_H$ la probabilidad de admitir alguna es $o(1)$. En particular la distancia al producto tiende a uno. Para dos colores distintos la distancia entre las leyes de extremos en los órdenes $A,B$ y $B,A$ también tiende a uno.
3. En dos pasos, para **todo** $L$, salvo probabilidad $o(1)$ se usan $p=p_i\ne q=p_j$ y vale a la vez para todos los enteros $h$ tales que $y'=Y+hpq\in I$
$$
 S_X\cap S_{y'}=\{p\},\qquad S_U\cap S_{y'}=\{q\}.
 \tag{2}
$$
En (2) se permite olvidar las celdas de los saltos alternativos. Si se conservan ambos primos y las celdas, la probabilidad de que exista otro centro en esa progresión es $O_c(L^{-2})+o(1)$. El nuevo sitio no tiene por qué estar en $H$.

### 1.2. Resultado fino para el paseo auxiliar, sin hipótesis de pérdida

Sea $B\ge1$ y sea $d_{x z}=D(x)D(z)$. Se cumple
$$
 \boxed{\begin{aligned}
 (\mu\otimes\mu)\{d_{x z}\le L^2/B\}-O(B^{-1})-o(1)
 &\le \mathrm{TV}(C_L,\mu\otimes\mu)\\
 &\le (\mu\otimes\mu)\{d_{x z}<B L^2\}+O(B^{-1/2})+o(1).
 \end{aligned}} \tag{3}
$$
En la zona $d_{XU}\le L^2/B$, la probabilidad conjunta de estar en esa zona y tener más de un camino con primos distintos es $O(1/B)+o(1)$. Las constantes son independientes de $B$, que puede crecer. Además,
$$
 \mathrm{TV}(C_L,\mu\otimes\mu)\ll Lw+o(1),\qquad
 \int_{1/2}^1\mathrm{TV}(C_{1/\sqrt t},\mu\otimes\mu)\,dt
 \ \ge\ c_1 w^2-o(1)
 \tag{4}
$$
con $c_1>0$ absoluto. Los términos $o(1)$ de (3) y (4) no necesitan una tasa previa para $w$. El §5 da también un segundo momento a la escala de la media. En $H=E$ y $w\to0$, cambiar al paseo original altera en $o(1)$ la probabilidad de cualquier suceso de longitud acotada, como se demuestra en §6. Esto permite usar (3) en ese caso. No se ha reemplazado así un $H$ que descarte una fracción positiva de la masa.

## 2. Cuentas de partida y concentración de las parejas de celdas

La cuenta elemental de [B-237 §1.1](../flujo_real/informe.md) da
$$
 s=\log(v/u)+O(1/\log n),\quad Z=n(s^2+O(n^{-u}+n^{2v-1})),\quad
 m=(1+o(1))sL\sqrt n,\qquad \ell=m/\sqrt Z=(1+o(1))L .
 \tag{5}
$$
Para $s$, las potencias primas en $(k,2k]$ contribuyen cada una al menos el logaritmo de su primo a $\log\binom{2k}k$. Sumando por duplicación se obtiene $\sum_{p^j\le t}\log p=O(t)$ y $\pi(t)\ll t/\log t$. En $\log(\lfloor t\rfloor!)$ quitar los suelos cuesta $O(t)$ y las potencias superiores también por convergencia de $\sum_{a\ge2}\log(a)/(a(a-1))$. Comparar con la integral de $\log x$ da $\sum_{p\le t}\log(p)/p=\log t+O(1)$. Basta sumación parcial, válida también para bandas de exponentes positivos fijos hasta uno. Para $Z$ se cuenta $n/(pq)+O(1)$ por el resto chino en primos distintos y se resta $\sum p^{-2}\le n^{-u}s$. Para $m$ se paga un redondeo por primo. La desigualdad $\sum_E D\le2nw$ implica que en el recorte de B-237 con $T=\max(12,\lceil\log^2(v/u)/(2w)\rceil)$ y $w\to0$ se cumple $Z_{H_T}/n\ge \log^2(v/u)/2-o(1)$, pues fuera de él el segundo factorial cuesta a lo sumo $(T-1)nw$. Por (5) se tiene $w>0$ eventualmente.

El primer lema nuevo mantiene constantes incluso para $L$ fijo o de crecimiento arbitrariamente lento.
$$
 \boxed{\sum_{i,j} A_{ij}(A_{ij}-1)\ll n/L^2.}
 \tag{6}
$$
Vale también para los recuentos con las celdas ensanchadas a intervalos de longitud $\le 2p/K_p$ y solapamiento acotado por una constante. En esta versión la constante puede depender de la multiplicidad. La parte de pares de sitios iguales, $\sum A_{ij}$, cuesta $O(n)$ por (5) en ambas versiones.

### 2.1. Una cuenta de enteros próximos al cono

Para $A_0,R\ge1$ se tiene
$$
 \sum_{a\le A_0}\sum_{|r|\le R}
   \#\{h\bmod a:h^2\equiv r\bmod a\}
 \ll A_0\big(R+\sqrt R\log(2A_0)\big)
 \tag{7}
$$
con $a$ positivo. Para $r=0$ basta $O(A_0\log(2A_0))$, porque el número de raíces es $\prod_{p^k\parallel a}p^{\lfloor k/2\rfloor}\le\sum_{d^2\mid a}d$.

Para $r\ne0$, usando el símbolo de Jacobi, el número de raíces es a lo sumo
$$
 4\sum_{d^2\mid(a,r)} d
    \sum_{\substack{b\mid a/d^2\\b\ {\rm impar}}}
       \left(\frac{r/d^2}{b}\right).
$$
Cada suma interior es no negativa por factorización. En $p^k$ con $p$ impar, si $p^k\mid r$ sirve extraer el cuadrado de $p^{\lfloor k/2\rfloor}$. En otro caso una raíz exige valoración par $2j<k$ de $r$. Sacar $p^{2j}$ deja $p^j$ levantamientos por raíz de una unidad y hay cero o dos de éstas por levantamiento simple desde módulo $p$. Si hay dos, la suma local de caracteres es al menos dos. En potencias de dos basta el factor cuatro, pues para unidades dos raíces $x,y$ tienen $x-y,x+y$ pares y al menos uno con valoración exactamente uno, salvo el caso trivial de módulo dos que ya cumple la cota. De ahí que $x\equiv\pm y\bmod 2^{k-1}$ si ambas dan la misma unidad módulo $2^k$.

Para $A',R'\ge1$ sumo primero la expresión sin el cuadrado extraído. Es
$$
 \sum_{b\le A',\ b\ {\rm impar}}\lfloor A'/b\rfloor
 \sum_{1\le|z|\le R'}\left(\frac z b\right)
 \ll A'\big(R'+\sqrt{R'}\log(2A')\big).
$$
Para $b\le R'$ los cuadrados cuestan $O(A'R')$ y en los demás el carácter es no principal de período $b$, con suma incompleta $O(b)$. Para $b>R'$ se suma primero en $b$. Por reciprocidad cuadrática y sus suplementos, anulado en los pares, $(z/b)$ es periódico de período $4|z|$ para $b$ impar y es no principal salvo si $z$ es cuadrado positivo. En efecto un factor impar con exponente impar da una unidad con signo negativo por el resto chino fijando $b\equiv1\bmod 8$, y en los casos restantes sin cuadrado positivo se usa uno de los tres caracteres no triviales de las unidades módulo ocho. Para cada $z$ no excepcional la suma con el peso decreciente cuesta $O(|z| A'/R')$ por sumación parcial. Los cuadrados positivos cuestan $O(\sqrt{R'}A'\log(2A'))$ en total. Aplicando esto con $A'=A_0/d^2$, $R'=R/d^2$ y sumando con peso $d$ se obtiene (7).

En particular, para $h\asymp J$, $a\asymp J Q/P_0$, $b\asymp J P_0/Q$ positivos y $P_0\ge Q$, las ternas con $|ab-h^2|\le R$ son
$$
 \ll J\big(R+\sqrt R\log(2n)\big),\qquad
 \ll J\log(2n)\quad\text{si }ab=h^2 .
 \tag{8}
$$
Se aplica (7) hasta un múltiplo de $J Q/P_0$. Cada raíz da $O(P_0/Q)$ posibles $h$ y luego $b$ está determinado. Si el rango de $a$ no llega a uno no hay contribución. Las escalas aquí y en adelante son a lo sumo polinómicas en $n$.

### 2.2. Dos primos en la ventana de una razón

Agrupo $p\asymp P_0$, $q\asymp Q$ en bloques $(P_0,2P_0]$, $(Q,2Q]$ por duplicación desde $n^u$, truncando el último. Intercambiando los dos lados supongo $n^u\le Q\le P_0\le n^v$. Si dos puntos distintos de una misma pareja de celdas están a distancia $hpq$, $1\le h\le M=n/(P_0Q)$, entonces
$$
 |h q/p-a|\ll P_0/(L\sqrt n),\qquad
 |h p/q-b|\ll Q/(L\sqrt n).
 \tag{9}
$$
Se levantan los residuos a un mismo intervalo, también si cruza cero. Los enteros $a,b$ son positivos pues $Q/P_0\ge n^{-0{,}0005}$. Para $J\le h<2J$ cumplen los tamaños de (8), y con constantes absolutas suficientemente grandes
$$
 |ab-h^2|\le R_J=C J P_0^2/(Q L\sqrt n),\qquad
 |hp-bq|\le F=C Q^2/(L\sqrt n).
$$
Fijados $h,b$, pongo $g=(h,b)$. Si $ab\ne h^2$ se tiene $g\le R_J$ y
$$
 g/F\ll nP_0/Q^4\le n^{-0{,}1035},\qquad h/Q\le n^{-0{,}104}.
$$
Afirmo que, olvidando la condición sobre el tamaño de $p$ pero manteniendo los dos primos mayores que $n^u$, la ventana $Q<q\le2Q$, $|hp-bq|\le F$ admite
$$
 O\big(QF/(h\log^2 n)\big)
 \tag{10}
$$
parejas. En el caso $ab=h^2$ usaré la cota sin el logaritmo.

Para probar (10) cuento primero **enteros** en una pareja de clases fijas módulo $k\le n^{0{,}016}$. El entero $j=(hp-bq)/g$ recorre en $[-F/g,F/g]$ una sola clase posible módulo $k$. Para cada $j$ de ella, escribiendo $p=p_0+kv$, $q=q_0+kw$ se obtiene una ecuación lineal de coeficientes coprimos $h/g,-b/g$. Los $q$ forman exactamente una clase de paso $kh/g$. La cuenta vale por tanto
$$
 \left(\frac{2F}{gk}+O(1)\right)\frac{Qg}{hk}
 +O\left(\frac F{gk}+1\right)
 =\frac{2QF}{hk^2}\left(1+O(k n^{-0{,}102})\right).
$$
El término principal es el mismo en todas las clases. Por consiguiente para $d\mid p,e\mid q$, $d,e\mid k$, se obtiene el factor $1/(de)$ en vez de $1/k^2$ sumando las clases.

Uso dos copias de la criba elemental de [B-227 §3.4](../energia_espectral/informe.md). Para $z=n^{0{,}004}$, con $\mu_{\rm M}$ la función de Möbius, tomo
$$
 G=\sum_{l\le z}\frac{\mu_{\rm M}(l)^2}{\varphi(l)},\qquad
 b_d=d\sum_{d\mid l,\ l\le z}
 \frac{\mu_{\rm M}(l/d)\mu_{\rm M}(l)}{\varphi(l)G}.
$$
Se tiene $b_1=1$, $|b_d|\le d$, $G\gg\log z$ por sumación parcial y la proporción de libres de cuadrados, al menos $1-\sum_{j\ge2}j^{-2}>0$ entre los primeros $m'$ enteros para todo $m'$. Además
$$
 \sum_{d,e\le z} b_d b_e/[d,e]=1/G .
$$
En efecto, $\sum_{l\mid d} b_d/d=\mu_{\rm M}(l)/(\varphi(l)G)$ por inversión para $l\le z$ y se desarrolla $(d,e)=\sum_{l\mid d,e}\varphi(l)$. Multiplico el recuento por $(\sum_{d\mid p}b_d)^2(\sum_{e\mid q}b_e)^2$, no negativo e igual a uno en los primos considerados. En la expansión basta $k$ igual al producto de los cuatro índices, $\le z^4$. El factor principal es $1/G^2$ y el error relativo a $2QF/h$ es $O(z^{12} n^{-0{,}102})$ por la suma de módulos de los pesos. Esto da (10).

Si $ab=h^2$ el caso $hp=bq$ sería imposible por $q\nmid h$ y $q\ne p$. Por tanto $g\le F$ si hay soluciones. El recuento de enteros con $k=1$ todavía da la cota superior $O(QF/h)$, suficiente sin criba.

### 2.3. Suma de las ventanas

Para $ab\ne h^2$ solo interesan $R_J\ge1$. Por (8) y (10) el número de $(p,q,h)$ de ese bloque es
$$
 \ll \frac{QF}{\log^2 n}
      \left(R_J+\sqrt{R_J}\log(2n)\right).
$$
Para $ab=h^2$ obtenemos $O(QF\log(2n))$. Al sumar por duplicación en $J\le M$ ambos errores se absorben, pues
$$
 R_M=C\sqrt n\,P_0/(Q^2 L)\ge C n^{0{,}0715}.
$$
Queda $O(QF R_M/\log^2 n)=O(P_0 Q/(L^2\log^2 n))$. Cada terna permite $O(M)$ puntos de partida por el resto chino y un número acotado de celdas por punto. Al admitir los dos signos y sumar los $O(\log^2 n)$ bloques de primos se obtiene (6). Esta cuenta no ha supuesto que los intervalos de celdas se elijan antes de las clases.

## 3. La matriz de encuentros

Escribo $B_0=m A/Z$ y $P_1$ para la matriz de entradas $1/m$. Las normas de matrices son la operatorial euclídea $\|\cdot\|$, la de Hilbert y Schmidt $\|\cdot\|_2$ y $\|V\|_4=(\operatorname{tr}((V^*V)^2))^{1/4}$. Los operadores sobre etiquetas usan la probabilidad uniforme $1/m$, que deja invariantes estas normas de matrices cuadradas. Construyo matrices simétricas no negativas $B_-,B_+$ y matrices $P_\pm$ de rango uno tales que, entrada a entrada en las comparaciones de orden,
$$
 \begin{gathered}
  B_-\le B_0\le B_+,\qquad
  (P_\pm)_{ij}=(1+o(1))/m,\qquad
  \|B_\pm\|_2\ll L,\\
  \|B_\pm-P_\pm\|\ll e_n,\qquad
  e_n=n^{-0{,}126} L+n^{-0{,}114}\sqrt L.
 \end{gathered}
 \tag{11}
$$
En particular $e_n L=o(1)$. Esta estimación se usa sobre toda la matriz de las parejas distintas. La diagonal de la matriz de incidencias en los sitios múltiples requiere otra cuenta.

### 3.1. Mayoración y minoración suaves

Pongo $r_p=\lfloor n^{-0{,}0005}p/K_p\rfloor$, $b_*=20000$. A cada intervalo $J$ le añado o le retiro $b_* r_p$ residuos en cada lado y convoluciono en $\mathbb Z/p\mathbb Z$ con $b_*$ copias de la probabilidad uniforme en $[-r_p,r_p]$. El resultado $\psi_i^\pm$ está entre cero y uno y cumple $\psi_i^-\le 1_J\le\psi_i^+$. Para $n$ suficientemente grande todos los intervalos menores son no vacíos y los soportes mayores tienen longitud $\le 2p/K_p$ y solapamiento acotado. La media $b_i^\pm$ vale $(1+o(1))/K_p$ uniformemente, pues $p/K_p\gg n^{0{,}176}$. Sustituyo $I_i$ por $I_p\psi_i^\pm(j_p)$ en $A$, manteniendo el cero para primos iguales, y obtengo $A^\pm$ y $B_\pm=m A^\pm/Z$. Por (6) con los soportes mayores,
$$
 \sum_{i,j}(A^\pm_{ij})^2\ll n,\qquad \|B_\pm\|_2\ll L.
$$

Fijo una de las dos elecciones y omito el signo. Para un vector $v_i'$ de las etiquetas, la función $f_p=\sum_{i:p_i=p}v_i'\psi_i$ en la malla tiene coeficientes de Fourier $c_{ph}$ normalizados por la media, con $|h|\le p/2$. Entonces
$$
 \sum_h |c_{ph}|^2\ll K_p^{-1}\sum_{p_i=p}|v_i'|^2
$$
por Parseval y solapamiento acotado. Para $|h|>H_*=\lceil L n^{0{,}133}\rceil$ el multiplicador del alisado tiene módulo a lo sumo $(p/(2(2r_p+1)|h|))^{b_*}\le n^{-8}$ eventualmente, por la suma geométrica. Podemos desarrollar el producto de dos máscaras individuales ignorando esas frecuencias a coste $O(n^{-5})$ en norma de matriz tras la normalización, pues por máscara hay $\le n$ coeficientes, $\le n$ sitios y $m\le n$ eventualmente. Para los dos modos cero uso la matriz
$$
 (P_\pm)_{ij}=\frac{mn}{Z}\frac{b_i^\pm b_j^\pm}{p_i p_j}.
$$
Cumple (11) por (5). Los primos iguales se deben retirar con coste $O(\max_p K_p/m)$ en norma. El redondeo del resto chino en los demás cuesta $O((m/Z)|P|/\min K_p)$ por la suma máxima de fila, $O(n^{2v-1})$. Estimo ahora las frecuencias restantes.

### 3.2. Recuento de frecuencias sin perder el margen del paseo

La demostración adapta la permutación del residuo de [B-237 §§3.1–3.2](../flujo_real/informe.md). Para cada $p$ y $0\le |h|\le H_*$, para $l\ge1$, con $\|\cdot\|_{\mathbb T}$ la distancia al entero, cuento
$$
 N_{ph}(l)=\#\{(q,k): q\in P,\ q\ne p,\ |k|\le H_*,
 (h,k)\ne(0,0),\ \|h q/p-k p/q\|_{\mathbb T}\le l p q/n\}.
$$
Si $\delta=l n^{2v-1}\ge1/8$, basta la cuenta trivial $O(n^v H_*)$. Para $\delta<1/8$ y $h=0$ cada $q$ divide $kp-a$ con $|a|\le l n^{3v-1}$. Para $l n^{3v-1}<p$ son enteros no nulos de tamaño polinómico con $O(1)$ divisores primos de la banda, dando $O(H_* l n^{3v-1})$. En otro caso la cuenta trivial es $O(H_* l n^{3v-1+v-u})$.

Supongo ahora $0<|h|\le H_*$ y $\delta<1/8$. Sea $J_*=\lceil L n^{0{,}134}\rceil$, $T=\lfloor 1/(2\delta)\rfloor$. Si $j$ es el entero más próximo a $h q/p-k p/q$, entonces
$$
 |j-\lfloor hq/p\rfloor|\le J_*/2,\qquad
 |h(q/p)^2-j q/p-k|\le\delta .
$$
En efecto $|k|p/q\le H_*n^{v-u}=o(J_*)$. Dado $q,j$ hay a lo sumo un $k$. Escribo $e(t)=\exp(2\pi\mathrm i t)$ y
$\Phi_a(x)=a^{-1}|\sum_{j=0}^{a-1}e(jx)|^2=\sum_{|j|<a}(1-|j|/a)e(jx)$.
Mayoro por una constante veces el peso triangular $(1-|j-\lfloor hq/p\rfloor|/J_*)_+$ multiplicado por $\Phi_T(h(q/p)^2-jq/p)/T$, que en los candidatos es $\gg1$ por el cociente de senos. Extiendo entonces a $q=b p+t$, $0\le b\le\lfloor n^{v-u}\rfloor$, $0\le t<p$, incluso $q=0$. El mayorante ya no divide por $q$.

Para cada $b$, abrir $\Phi_T$ y sumar en $j$ cuesta
$$
 \ll pJ_*/T+\frac1T\sum_{a=1}^{T-1}|S_a|,\qquad
 S_a=\sum_{t=0}^{p-1}
 \Phi_{J_*}(a q/p)\,e((a q/p)\{h q/p\}) ,
 \tag{12}
$$
porque el peso triangular está centrado en un **entero**. Las llaves denotan parte fraccionaria. El modo negativo es el conjugado. Tanto $T$ como $J_*$ son menores que $p$ eventualmente.

Escribo $at=rp+z$, $|z|\le p/2$. Para $a$ fijo, $z$ permuta la malla. Con $\bar p$ el inverso de $p\bmod a$, tomado cero para $a=1$, vale
$$
 (a q/p)\{h q/p\}\equiv
 h\bar p^2 z^2/a+h(z/p)(b+r/a)+(z/p)\{h q/p\}\pmod1 .
 \tag{13}
$$
Para comprobarlo, la parte $ab+r$ de $a q/p$ permite eliminar las llaves en su producto. Se sustituye $t/p=r/a+z/(ap)$ y se usa $r\equiv-\bar p z\bmod a$ solo en el cuadrado. En el término lineal $r$ está en $[0,a-1]$ si $z\ge0$ y en $[1,a]$ si $z<0$. Quitar la última fase de (13) cuesta $O((p/J_*)\log(2p))$ en $S_a$, por $\Phi_{J_*}(z/p)\ll\min(J_*,p^2/(J_* z^2))$.

Para mantener el margen de potencia no redondeo $r/a$. Para cada signo de $z$, en la lista correspondiente de $a$ enteros $r$, desarrollo
$$
 e(\tau r/a)=\sum_{j\bmod a}\gamma_j(\tau)e(jr/a),\qquad
 \tau=hz/p.
$$
Uniformemente en $\tau$,
$$
 \sum_{j\bmod a}(|\gamma_j(\tau)|+|\gamma_j'(\tau)|)\ll\log(2a).
$$
En efecto los coeficientes de la función y de su derivada son sumas geométricas normalizadas, las segundas con peso $2\pi\mathrm i r/a$ de variación acotada. Por sumación parcial cada uno cuesta $O(\min(1,(a\|(\tau-j)/a\|_{\mathbb T})^{-1}))$, interpretando la cota por uno en distancia cero. Ordenar por distancia da la suma. El carácter de $r$ aporta solo una fase lineal en $z$.

Para $p/J_*\le R\le p$ defino
$$
 \mathcal B_R(a)=\max_{J,\beta}
 \left|\sum_{z\in J} e(h\bar p^2 z^2/a+\beta z)\right|
$$
sobre intervalos enteros de longitud $\le 3R$ y $\beta$ real. Para toda $\epsilon>0$ vale
$$
 \frac1T\sum_{1\le a<T}\mathcal B_R(a)^2
 \ll_\epsilon n^\epsilon(R+R^2/T).
 \tag{14}
$$
Al cuadrar y agrupar por diferencias $1\le d\le 3R$, la suma geométrica deja, además de $O(R)$, mínimos de $R$ y el inverso de $\|2dh\bar p^2/a\|_{\mathbb T}$. Para distancia $\le y\le1/2$ hay $|j|\le Ty$ con $a\mid 2dh-p^2j$. Se trata de un entero no nulo, pues $0<|2dh|\le6pH_*<p^2$, y de tamaño polinómico. Su número de divisores es $O_\epsilon(n^\epsilon)$, ajustando el exponente, por multiplicar $k+1\le l^{\eta k}$ en primos $l$ suficientemente grandes y pagar constantes para los restantes. Agrupando las distancias desde las $\le1/R$ por duplicación se obtiene un coste $O_\epsilon(n^\epsilon(R+T))$ por diferencia al sumar sobre $a$, absorbiendo los logaritmos. Esto prueba (14).

En la zona central $|z|\le p/J_*$ y las coronas $R/2<|z|\le R$, $R=2^j p/J_*$ hasta alcanzar $p/2$, el máximo del peso $\Phi_{J_*}(z/p)$ es $O(J_*2^{-2j})$, interpretando $j=0$ para la central. La variación por zona es $O(J_*2^{-j})$. En la central basta la derivada $O(J_*^2)$ respecto de $z/p$. En las demás se deriva $\sin^2(\pi J_* t)/(J_*\sin^2(\pi t))$ y se integra $O(t^{-2}+J_*^{-1}|t|^{-3})$. Tras multiplicar por $\gamma_j(\tau)$ y sumar **en las frecuencias** del desarrollo en $r$, la suma de máximos y variaciones cuesta $O(J_*2^{-j}\log(2a))$ por corona. En efecto el máximo por frecuencia se controla por un extremo más la variación, y la derivada de sus coeficientes suma $O((|h|/p)\log(2a))$ respecto de $z$. Se usa $|h|\le J_*$. Los índices de corona y de frecuencia se suman por separado.

Aplicar sumación parcial en cada zona y Cauchy con (14) da
$$
 T^{-1}\sum_{a<T,\ a\ge1}|S_a|
 \ll_\epsilon n^\epsilon\big(p/J_*+\sqrt{pJ_*}+p/\sqrt T\big).
$$
Aquí se suman $J_*2^{-j}(\sqrt R+R/\sqrt T)$ y los logaritmos se absorben reajustando $\epsilon$. Así, en el caso $h\ne0$, (12) prueba
$$
 N_{ph}(l)\ll_\epsilon p n^{v-u+\epsilon}
   \big(J_*\delta+1/J_*+\sqrt{J_*/p}+\sqrt\delta\big).
 \tag{15}
$$
La cota trivial para $\delta\ge1/8$ cabe también en esta fórmula.

### 3.3. Normas y etiquetas que se pueden retirar

En un cruce de $p\ne q$ la fase $e(h j_p/p-k j_q/q)$ avanza de $h q/p-k p/q$ en $h q/p-k p/q$ al dar pasos $pq$. La suma geométrica cuesta
$$
 O\left(n^{0{,}264}\min\big(1,(n\|h q/p-k p/q\|_{\mathbb T}/(pq))^{-1}\big)\right).
$$
Para los modos que no son ambos cero aplico (15) y la cuenta de $h=0$ a la suma de estos módulos en cada fila $(p,h)$, separando las distancias normalizadas $\le1$ y luego por duplicación hasta $n$. Se paga la cuenta con $l$ extremo superior dividida por $l$, a factor constante. La matriz de módulos es simétrica. La desigualdad $2|a b|\le |a|^2+|b|^2$ y Parseval del §3.1 introducen el factor $(m/Z)/\min K_p$ al pasar al operador en las etiquetas.

Para precisar los márgenes, incluido $n^{0{,}264}$ el prefactor es $O(n^{-0{,}3675})$. Para $h\ne0$ se multiplica por $p n^{v-u+\epsilon}\le n^{0{,}369+\epsilon}$. Los cuatro términos entre paréntesis en (15), tras dividir por $l$, cuestan respectivamente
$$
 O(L n^{-0{,}129}),\quad O(n^{-0{,}134}/L),\quad
 O(\sqrt L n^{-0{,}117}),\quad O(n^{-0{,}1315}).
$$
Para $h=0$ basta multiplicar el prefactor por $O(L n^{0{,}239})$ por corona. Con $\epsilon$ suficientemente pequeño y absorbiendo los logaritmos resulta (11).

Escribo $R_-=B_--P_-$. De $\|R_-\|_4^2\le\|R_-\|\|R_-\|_2$ y lo mismo para el signo más se obtiene
$$
 \|R_-\|_4^2\ll e_n L,\qquad
 \operatorname{tr} B_0^4\ll1,\qquad
 0\le\operatorname{tr} B_0^3\ll1+e_n L^2.
 \tag{16}
$$
Para las trazas se domina entrada a entrada por las cuentas con $B_+$, que son sumas de productos no negativos. Se usa la desigualdad triangular de la norma de orden cuatro y, para el cubo, se desarrolla con $P_+$ de rango uno y el resto de norma operatorial $O(e_n)$ y suma de cuadrados $O(L^2)$.

La suma de las entradas de $B_0$ es $m$ y la de $B_-$ es $(1+o(1))m$ por (11). Por ello
$$
 \sum_{ij}(A_{ij}-A^-_{ij})=o(Z),\qquad
 \frac1m\sum_i |m S_i^*/Z-1|=o(1).
 \tag{17}
$$
Para la segunda fórmula aplico $B_-$ al vector constante y uso la primera. En particular las etiquetas con $S_i^*=0$ se pueden retirar a coste $o(1)$ en la referencia uniforme. Las de masa muy pequeña tampoco se usan como si tuviesen la masa de referencia.

## 4. Grados que se pueden cortar

Necesito dos cotas de [B-218, (1) y (8)](../incidencias_altas/informe.md), recogidas en [B-237, (19)](../flujo_real/informe.md). Doy la deducción y el alcance del uso del determinante. En cada bloque completo $(Q,2Q]$ de exponentes entre $u$ y $v$, con $s_Q$ primos y grado $d_Q$, sea $g_Q=d_Q1_{\{d_Q\le2\sqrt{s_Q}\}}$. Entonces
$$
 \sum_x(d_Q-g_Q)^2\ll Q^2,\qquad
 \sum_x g_Q^3\ll n^{1/2} Q^{3/2}.
 \tag{18}
$$
En la primera, si hay $J$ sitios excluidos con $V$ incidencias, se tienen $V^2/s_Q\le V+2J^2\le V+V^2/(2s_Q)$. Dos sitios distintos no comparten tres primos por $3u>1$. En la segunda se usan todas las $\binom{s_Q}2=Q^{2+o(1)}$ filas de pareja, la carta $(p q:z_{pq}:1)$ con $1\le z_{pq}\le pq$ el representante común, pesos uno y las marcas **tras** ese corte. La altura es $\le n$, los puntos son distintos por la primera coordenada y $2\log_n Q>1-\log_n Q$ con margen fijo. La estimación de $s_Q$ usa el teorema de los números primos, uniforme por $Q\ge n^u$. Por (8) de B-218 la media de marcas es $O(\sqrt{s_Q\lceil n/Q^2\rceil})$. El tercer factorial recortado suma dos veces el total de marcas contando el primo distinguido y las dos orientaciones de los demás. Los momentos menores cuestan $O(n)$ por (5) y dan (18).

El paso delicado del antecedente es conservar la escala de la media. En los grupos de evaluación de sus §§2–4 el número $v_{r,t}$ de filas de una recta $Y+t X-a_r Z'=0\bmod r$ gana en el determinante al menos $v_{r,t}^2/(2D_*)-v_{r,t}$ factores $r$ por esa recta. En grado $R$ se pierden por nivel de divisibilidad a lo sumo $D_*=R+1$ dimensiones, o el grado de la componente en el cociente, donde se retiran los factores lineales excepcionales. En una base adaptada cada menor de esas filas gana $\sum_{j<v_{r,t}}\lfloor j/D_*\rfloor$ factores. La expansión por grupos disjuntos permite bases distintas. Para las rectas excepcionales el posible sitio de igualdad cuesta a lo sumo $2\sqrt{s_Q}$ marcas por fila. Con $N=\binom{s_Q}2$, $B_*=\sqrt{s_Q\lceil n/Q^2\rceil}$ y $\bar m$ la media antes de esas supresiones, la comparación de altura de (7) allí y Cauchy en los $s_Q\lceil n/Q^2\rceil$ índices dan
$$
 \bar m\ll B_*\left(1+\sqrt{\bar m\,n^\epsilon/\sqrt N}\right)
              +\lceil n/Q^2\rceil .
$$
Aquí $B_* n^\epsilon/\sqrt N=o(1)$ para $\epsilon$ pequeño y $\lceil n/Q^2\rceil=o(B_*)$, de modo que se absorbe la raíz sin suponer de antemano la estimación de $\bar m$. Se usa (18) con la [revisión de B-218 §§1–4](../../reviews/lectura_incidencias/informe.md), incluido el control de componentes en el apéndice del autor. No se usa un tercer momento sin corte.

Fijo $d=0{,}053$, $T_*=\{2\le D\le n^d\}$. Incondicionalmente,
$$
 \mu(E\setminus T_*)=o(1),\qquad
 n^{2d} e_n/L=o(1),\qquad n^d e_n=o(1).
 \tag{19}
$$
Para la primera cubro la banda por $O(\log n)$ bloques completos como en (18), permitiendo solapamiento con el último bloque que termina en $n^v$. Si $G_*=\sum g_Q$, Cauchy y Hölder dan
$$
 n^{-1}\sum(D-G_*)_+^2\ll n^{2v-1}\log^2(2n),\qquad
 n^{-1}\sum G_*^3\ll n^{(3v-1)/2}\log^3(2n).
$$
En $D>2G_*$ se usa la primera cota y en el resto de la cola se usa $D^2\le 8G_*^3/n^d$, pues $(3v-1)/2=0{,}05275<d$. Las otras dos relaciones de (19) siguen de (11), con $2d=0{,}106$ y $L\le n^{0{,}06}$.

Si $w\to0$, para todo $\epsilon>0$ fijo también vale
$$
 n^{-1}\sum_{D>n^{d_0+\epsilon}}D^2=o(1),\qquad d_0=(3u-1)/2=0{,}052.
 \tag{20}
$$
Para ver el extremo **inferior** tomo $D'$ en $(n^u,n^b]$ con $u<b<v$, $3(b-u)/2<\epsilon$, y su masa $s'$. En $E$ la diagonal del cuadrado de $D-(s/s')D'$ cuesta $O_b(nw)$ al sumar. Los términos de distintos primos se anulan fuera de $E$ y por (5) la suma principal es no positiva al retirar la diagonal de los coeficientes centrados. Así $n^{-1}\sum_E|D-(s/s')D'|^2\ll_b w+n^{2v-1}$. Aplicar ahora el argumento anterior a $D'$ y comparar con $D$ por esa desigualdad prueba (20), como en B-237 (18).

## 5. La ley en dos pasos

Por (17), (19) y la desigualdad de Markov podemos fijar un conjunto de etiquetas $\mathcal G$ que ocupa $1-o(1)$ de la masa uniforme y de la masa $S_i^*/Z$, con
$$
 S_i^*=(1+o(1))Z/m,\qquad
 \sum_{x\in T_*}(D(x)-1)I_i(x)=(1+o(1))Z/m
 \quad(i\in\mathcal G)
 \tag{21}
$$
uniformemente. Para la segunda condición la suma de los déficits respecto a la primera es $Z\mu(E\setminus T_*)$. Se pueden tomar tolerancias iguales a la raíz del error medio total más $1/n$.

Para un sitio de $E$, defino el operador de etiquetas a sitios
$$
 Tf(x)=\frac{1_{T_*}(x)}{D(x)}\sum_{i\in\mathcal G} I_i(x) f_i
$$
con medida uniforme en las etiquetas y $\mu$ en los sitios. El adjunto siempre se refiere a esas medidas. Uso núcleos **respecto a $\mu$**, es decir, $Vf(x)=\sum_z\mu(z)V(x,z)f(z)$. Sea
$$
 N(x,z)=\sum_{i,j\in\mathcal G}I_i(x) A_{ij} I_j(z)
$$
el número de caminos de primos distintos con esas etiquetas, permitiendo cualquier centro en $I$. Defino $N^-$ con $A^-$ en su lugar. Por la ley auxiliar la densidad de $C_L$ respecto de $\mu\otimes\mu$ es exactamente
$$
 \frac{Z}{D(x)D(z)}
 \sum_{i,j:S_i^* S_j^*>0}
 \frac{I_i(x)A_{ij} I_j(z)}{S_i^* S_j^*}.
 \tag{22}
$$
Por (19), (21), en norma uno esta densidad dista $o(1)$ de cada uno de
$$
 (T B_0 T^*)(x,z)=1_{T_*}(x)1_{T_*}(z)\frac{\ell^2 N(x,z)}{d_{x z}},
 \qquad
 (T B_- T^*)(x,z)=1_{T_*}(x)1_{T_*}(z)\frac{\ell^2 N^-(x,z)}{d_{x z}}.
 \tag{23}
$$
En efecto retirar sitios o etiquetas cuesta su masa en la ley real, los dos denominadores restantes tienen error relativo $o(1)$ y la última sustitución cuesta a lo sumo $(1+o(1))\sum(A_{ij}-A^-_{ij})/Z$ por positividad. La referencia $\Phi=T P_- T^*$ dista $o(1)$ de la constante uno en norma uno. Sigue de (11) y de que el peso medio de etiquetas retiradas en $\mu$ es $o(1)$. Esta forma de proceder evita dividir por la masa de etiquetas excepcionales.

### 5.1. Segundo momento con los grados de los dos extremos

Pruebo
$$
 \boxed{\quad \mathbf E_{\mu\otimes\mu}
   d_{x z}\big((T B_- T^*)(x,z)-\Phi(x,z)\big)^2\ll L^2 .\quad}
 \tag{24}
$$
Si $L\to\infty$ la izquierda es $(1+o(1))L^2$. Esta última igualdad se refiere al **recuento alisado** de (23) con (21), centrado en $\Phi$. A escala $\nu=d_{x z}/\ell^2$ dice que
$\mathbf E_{\mu\otimes\mu}(1_{T_*}(x)1_{T_*}(z)N^-(x,z)-\nu\Phi(x,z))^2/\nu\to1$.
Es un momento normalizado de la forma que tendría una cuenta de Poisson centrada en su media. No afirmo una ley de Poisson ni retiro el alisado dentro de este segundo momento.

Sea $\mathcal D$ multiplicación por $D$, y escribamos $T^*\mathcal D T=\Delta+V$ con $\Delta$ diagonal. Por (21) sus entradas diagonales en $\mathcal G$ son $1+o(1)$ y cero en las restantes. En efecto la contribución del sitio es
$$
 \frac mZ 1_{T_*}(x)(D(x)-1) I_i(x) I_j(x)
 \quad(i,j\in\mathcal G).
$$
Por tanto $0\le V\le n^d B_0$ entrada a entrada. En particular $\|V\|_2\ll n^d L$ y $\|V\|_4\ll n^d$ por (16), expandiendo la traza cuarta con términos no negativos.

La izquierda de (24) es $\operatorname{tr}(R_-(\Delta+V)R_-(\Delta+V))$. El término con dos diagonales cuesta $O(L^2)$. El valor absoluto de cada término mixto cuesta a lo sumo
$$
 \|R_-\|\,\|\Delta\|\,\|R_-\|_2\,\|V\|_2
 \ll e_n n^d L^2=o(L^2).
$$
Para dos $V$, Cauchy en las entradas da
$$
 |\operatorname{tr}(R_- V R_- V)|
 \le\|R_- V\|_2^2=\operatorname{tr}(R_-^2 V^2)
 \le\|R_-\|_4^2\|V\|_4^2\ll e_n L n^{2d}=o(L^2).
$$
Aquí se usan los dos márgenes de (19). Si $L\to\infty$, (6) y (17) dan $\sum_{i,j\in\mathcal G}(A^-_{ij})^2=(1+o(1))Z$. Para la inferior se usa $(A^-_{ij})^2\ge 2A^-_{ij}-1_{A_{ij}>0}$ y la cuenta de masa retirada. Para la superior basta $A^-_{ij}\le A_{ij}$. Al pasar a $B_-$ y retirar $P_-$ de norma cuadrática acotada, queda $(1+o(1))\ell^2$ en el término de dos diagonales.

### 5.2. Del momento a la discrepancia

Cauchy con (24) y los errores de (23) dan en toda la ley
$$
 \mathrm{TV}(C_L,\mu\otimes\mu)\ll
 L\,\mathbf E_\mu(1/D)+o(1),\qquad \mathbf E_\mu(1/D)=nw/Z.
$$
Para las parejas de $d_{x z}\ge B L^2$ el error en norma uno es $O(B^{-1/2})+o(1)$. Cobrando la parte positiva de la diferencia del producto menos $C_L$ en las demás parejas se obtiene la superior de (3). En $d_{x z}\le L^2/B$ la primera densidad de (23), si no es cero, vale al menos $(1-o(1))B$. Por su integral acotada el soporte allí tiene medida de producto $O(1/B)$. Fuera de él $C_L$ cuesta $o(1)$, lo que prueba la inferior de (3).

Finalmente para $L=1/\sqrt t$, $1/2\le t\le1$, se puede reemplazar $\ell^2$ por $1/t$ a coste $o(1)$ en la primera densidad de (23), uniformemente. Como el recuento en ella es entero incluso tras retirar extremos,
$$
 \mathrm{TV}(C_{1/\sqrt t},\mu\otimes\mu)
 \ \ge\ \frac12\mathbf E_{\mu\otimes\mu}
       \frac{\operatorname{dist}(t d_{x z},\mathbb Z)}{d_{x z}}-o(1).
$$
Para todo entero $k\ge1$ la integral de $\operatorname{dist}(tk,\mathbb Z)$ en ese intervalo vale $1/8$ por medias de semiperíodos. Queda $(nw/Z)^2/16-o(1)$ como cota inferior de la integral de (4). El término inferior se obtiene aun prohibiendo las repeticiones de primo.

### 5.3. Unicidad sin retirar las etiquetas de los competidores

La primera densidad de (23) descarta etiquetas al contar caminos. Para la **existencia de cualquier rival** las conservo todas. Incluso si se usa $\mu_H$ en vez de $\mu$, en el producto la contribución de $\{d_{x z}\le L^2/B\}$ donde exista algún camino es $O_c(1/B)$. En efecto $D\le2(D-1)$ en $E$, y sumando con multiplicidad se paga a lo sumo
$$
 \frac{4 L^2}{B Z_H^2}\sum_{ij}S_i^* A_{ij} S_j^*
 =\frac{4 L^2 Z^3}{B Z_H^2 m^2}\,
   \frac{\mathbf 1^t B_0^3\mathbf 1}{m}\ll_c 1/B .
 \tag{25}
$$
La última media está acotada por (11) y la dominación por $B_+$, con $\mathbf 1$ el vector de unos. Para $\mu$ basta usar $Z$ en el denominador.

En el paseo auxiliar solo exijo $X,U\in T_*$ e $i,j\in\mathcal G$ al camino realmente recorrido. La excepción cuesta $o(1)$. La probabilidad de cada quíntupla admisible restante se acota por
$$
 \frac{(D(X)-1)(D(U)-1)}{Z S_i^*S_j^*}
 \ll \frac{m^2}{Z^3}d_{XU}.
 \tag{26}
$$
Distingo tres cuentas de rivales, con extremos comunes y primos consecutivos distintos en cada camino.

* **Las mismas etiquetas** y dos centros diferentes. La masa de estas parejas de etiquetas en la trayectoria es a lo sumo $\sum A_{ij}(A_{ij}-1)/Z\ll L^{-2}$ por (6). Si la zona de interés es no vacía, $4\le L^2/B$, lo que basta.
* **Una sola etiqueta diferente**, por ejemplo $i,j$ y $i,k$ con $j\ne k$. Como $j,k$ están activas en $U$, sus primos son distintos. Los centros y $U$ tienen a lo sumo $A_{ij}A_{ik}A_{jk}$ elecciones. Para $X\in E$ la suma de $D(X) I_i(X)$ es a lo sumo $2 S_i^*\ll Z/m$ por (21). Usando $D(U)\le\min(n^d,L^2/B)$ y (16), la cota total de (26) es
$$
 \ll\frac{\min(n^d,L^2/B)}{\ell^2}
       \operatorname{tr} B_0^3
 \ll B^{-1}+e_n n^d .
$$
Por simetría vale lo mismo al conservar la otra etiqueta. Esta cuenta admite que coincidan los dos centros.
* **Cambian ambas etiquetas**, digamos de $i,j$ a $l,k$. Los índices $i,j,k,l$ se leen en ese orden cíclico, y las aristas corresponden respectivamente a $Y,U,Y',X$. Cada arista une primos distintos. No hace falta que lo sean los opuestos. El número de elecciones es a lo sumo $\operatorname{tr} A^4$. Por (26) se paga
$$
 \ll\frac{m^2 L^2}{B Z^3}\operatorname{tr} A^4
 \ll B^{-1}
$$
por (16), incluso si coinciden vértices o sitios opuestos.

Todo centro admisible ya pertenece a $E$. En ninguna de las tres cuentas se exigió que el competidor llevase etiquetas de $\mathcal G$ ni que su centro perteneciera a un recorte. Estas estimaciones dan la afirmación de unicidad que acompaña a (3). No se ha dividido por la probabilidad de la zona de interés.

## 6. Pasos originales, recortes y colores

Supongo $w\to0$. Pongo $Z_H'=\sum_H D(D-1)$, $\nu_H=1_HD(D-1)/Z_H'$ y $A_H,S^*_{i,H}$ definidos como $A,S_i^*$ restringiendo los sitios a $H$. Entonces $0\le Z_H-Z_H'\le2nw$ y $Z_H'\gg_c n$. La ley auxiliar restringida a $H$ se obtiene usando estas masas en los mismos sorteos. Las dos leyes de trayectoria, original y auxiliar restringida, distan $O_c(w)$ en variación total para longitud fija. En efecto las probabilidades estacionarias del par sitio, etiqueta de salida son proporcionales a $1_HD I_i$ y $1_H(D-1)I_i$ y distan $O_c(w)$. Esto acota también la distancia entre las marginales de sitio y, con el doble de la cota, la distancia media entre las leyes de regreso al sitio desde una etiqueta. Para esta última afirmación se inserta entre las dos leyes conjuntas una con la primera marginal de etiqueta y el segundo núcleo condicional. Excluir en la salida la etiqueta de llegada cuesta en media $\mathbf E_{\mu_H}1/D=O_c(w)$. Se suman los costes sustituyendo desde el último sorteo al primero, con el prefijo todavía de la ley original estacionaria.

### 6.1. Control en norma aun si $H$ se escoge después de las clases

En las etiquetas con referencia uniforme sean $P_1$ la proyección a constantes y $Q_1=1-P_1$ la complementaria, donde $1$ como operador denota la identidad. Reduzco $\mathcal G$ de (21) con coste $o(1)$ en ambas masas para exigir además
$$
 \frac mZ\sum_E I_i=o(1),\qquad \sum_j(B_0-B_-)_{ij}=o(1)
 \quad(i\in\mathcal G)
$$
uniformemente. Basta $\sum_E D\le2nw$ y (17). Escribo $G$ para la proyección diagonal al conjunto restante. Por (11) y la cota de filas para la diferencia no negativa y simétrica,
$$
 G B_0 G=G P_1 G+o_{\rm op}(1).
$$
También $\|Q_1 G P_1 G Q_1\|=o(1)$ por la masa uniforme de $\mathcal G$. En consecuencia para $f$ de media cero, con $\|f\|_{2,{\rm unif}}^2=m^{-1}\sum_i|f_i|^2$,
$$
 \frac1{Z_H'}\sum_{x\in E}\left|\sum_i I_i(x)(G f)_i\right|^2
       \le o(1)\,\|f\|_{2,{\rm unif}}^2 .
 \tag{27}
$$
En efecto los cruces de primos distintos los da $G B_0 G$ hasta el factor $Z/Z_H'$, los de distintas etiquetas del mismo primo son cero, y la diagonal restante es $o(1)$.

Esto da directamente la regularidad de las masas por etiqueta en el recorte, en línea con [B-237 (7)](../flujo_real/informe.md). Para $f$ centrado,
$$
 \left|\sum_i (G f)_i S^*_{i,H}/Z_H'\right|
 \le
 \left(\frac1{Z_H'}\sum_H (D-1)^2\right)^{1/2}
 \left(\frac1{Z_H'}\sum_E\left|\sum_i I_i(G f)_i\right|^2\right)^{1/2}.
$$
Así el vector $G(mS^*_{\cdot,H}/Z_H')$ dista $o(1)$ de su media en norma cuadrática uniforme. Su media es $1-o(1)$ por $S^*_{i,H}\le S_i^*$ y el coste anterior de etiquetas. Podemos reducir una vez más $\mathcal G$ para tener uniformemente
$$
 S^*_{i,H}=(1+o(1))Z_H'/m\qquad(i\in\mathcal G).
 \tag{28}
$$
La retirada cuesta $o(1)$ en las tres masas y (27) sigue siendo válida por la misma prueba.

Con esta elección final de $G$ defino la matriz y el operador de etiquetas a sitios de $H$ con ley $\nu_H$
$$
 C=G(m A_H/Z_H')G,\qquad
 (U_0 f)(x)=D(x)^{-1}\sum_i I_i(x)(G f)_i .
$$
Se cumplen
$$
 \|U_0 Q_1\|=o(1),\qquad U_0\mathbf 1=\mathbf 1+o_{L^2(\nu_H)}(1),\qquad
 \|C-P_1\|=o(1),\quad\|C\|_4\ll_c1,\quad \|C\|_2\ll_c L.
 \tag{29}
$$
La primera cota sigue de (27) con factor $(D-1)/D\le1$ en el sumando y la segunda por el coste de las etiquetas retiradas. Para la tercera, (27) aplicada al subconjunto $H$ y retirando la diagonal $o(1)$ da $\|Q_1 C Q_1\|=o(1)$. Por (28), $C\mathbf 1$ es no negativo y $\le1+o(1)$, y su media es $1-o(1)$ por el coste de retirar cualquiera de las dos etiquetas en $A_H/Z_H'$. Así $C\mathbf 1\to\mathbf 1$ en norma cuadrática. Las dos últimas cotas de (29) siguen de (16), (11) y dominación entrada a entrada.

### 6.2. Mezcla y separación

Sea $F_j$ la proyección diagonal a las etiquetas del color prescrito en la posición $j$, incluida la posibilidad de todos los primos. Para $r=2,3$ la densidad de extremos junto con el suceso de los colores en la ley auxiliar restringida, **sin dividir por su probabilidad**, dista $o(1)$ en norma uno del núcleo, respecto a $\nu_H$ en ambos lados,
$$
 U_0 M_r U_0^*,\qquad
 M_2=F_1 C F_2,\qquad M_3=F_1 C F_2 C F_3 .
 \tag{30}
$$
Es el mismo cálculo que en (22)–(23). Se retiran todas las trayectorias que tocan una etiqueta excluida y se usa (28) en cada denominador de etiqueta. Para tres etiquetas $i,j,k$ el peso de los centros sumados incluye $A_{H,ij}A_{H,jk}$ y se divide una sola vez por $S^*_{j,H}$, además de los dos denominadores de los extremos. El coste sigue siendo relativo $o(1)$ en cada trayectoria conservada.

Integrar (30) y aplicar (29) da como probabilidad del suceso el producto de las proporciones uniformes de cada color más $o(1)$. En efecto $U_0^*\mathbf 1= \mathbf 1+o_{L^2({\rm unif})}(1)$ por (28). Cada proporción es $\sum_{p\text{ del color}}1/p$ dividida por $s$ más $o(1)$, por la misma cuenta que (5). En particular condicionar cuesta un factor acotado.

Si $r=3$ se tiene $\|M_r\|_2\le\|C\|_4^2=O_c(1)$ por Cauchy en la traza de $C^2 F_2 C^2 F_2$. Si $r=2$ y $L$ es acotado, $\|M_r\|_2=O_c(L)$. En ambos casos sustituir $U_0$ por $U_0 P_1$ en los dos lados de (30) cuesta $o(1)$ en norma de Hilbert y Schmidt por (29), y por tanto en norma uno del núcleo. Queda el producto de las proporciones más $o(1)$ en norma uno, por (29). Se obtiene la mezcla del §1.1 al dividir y volver a la ley original. Una sola etiqueta por primo también da mezcla en dos pasos bajo $w\to0$. En efecto en esa versión se usa la referencia $\alpha_p=1/(sp)$, y por (5) la matriz de encuentros normalizada $A_{pq}/(Z\alpha_p\alpha_q)$, como núcleo respecto a $\alpha$, dista $o(1)$ de uno incluso en norma cuadrática. La prueba de (27)–(30) funciona entonces con $1/m$ sustituido por $\alpha_p$, retirando los $p$ con $\sum_E I_p/(Z\alpha_p)$ grande.

Para la separación con $L=n^{0{,}06}$, por (19) los dos extremos están en $T_*$ salvo coste $o(1)$, también en $H$ por dominación. Se cumple allí $d_{XU}\le L^2/B$ con $B=n^{0{,}014}$. Por (28), (26) se mantiene con constante dependiente de $c$. La primera cuenta de §5.3 cuesta como mucho $Z/Z_H'$ veces su valor anterior y las otras dos valen con la nueva constante. Para el producto se aplica (25). Esto demuestra el §1.1, punto 2, por la comparación de trayectorias y la probabilidad de cada orden de colores. El suceso de que exista un solo camino con primos distintos y sea del orden $A,B$ distingue los dos órdenes con error $o(1)$. Para todo $L$ la cuenta de dos centros con las mismas etiquetas sigue costando $O_c(L^{-2})+o(1)$.


## 7. Cambiar el centro conservando las dos clases

Sean $p\ne q$ y $X_{pq}=\{z:I_p(z)I_q(z)=1\}$. Con los primos $p,q$ del paseo, el conjunto es exactamente $\{Y+hpq:h\in\mathbb Z\}\cap I$. Pruebo (2) para la ley (1). Las repeticiones de primo cuestan $O_c(w)$. La probabilidad de cada pareja ordenada de primos distintos es a lo sumo $C_c/(pq)$ por (1) y el resto chino.

Escribo $f_a(x)=\sum_{p\in S_x,\ p>n^a}1/p$, $t_x=f_u(x)$. Primero,
$$
 \max_x t_x=o(1),\qquad \sum_{\{D>n^{0{,}19}\}}t_x=O(1).
 \tag{31}
$$
Para la primera cota tomo la subfamilia de todos los primos de $S_x$. Fuera de $x$ su grado es a lo sumo dos por la unicidad de las ternas. Su segundo factorial total dividido por $n$ es $t_x^2+o(1)$ por el resto chino, y la contribución de $x$ es $O(n^{2v-1})$. Fuera de $x$ el segundo factorial es el doble de la pérdida de esa subfamilia. Por tanto $t_x^2\le2w+o(1)$. Para la segunda, si hay $J$ sitios en el corte superior y $V$ es la suma indicada, por Cauchy con pesos $1/p$ y la misma unicidad
$$
 V^2\le s(V+2n^{-u} J^2),\qquad J\le n^{v-0{,}19} V .
$$
Se absorbe el cuadrado por $2(v-0{,}19)-u<0$. Por (31) la probabilidad de los $p,q$ con **algún** sitio de ese corte en $X_{pq}$ es $O_c(\sum_{D>n^{0{,}19}}t_x^2)=o(1)$.

Fijo $0<\delta<v-u$ y retiro parejas donde al menos uno de los primos sea $\le n^{u+\delta}$, a coste $O_c(\delta)+o(1)$ por (5). Por (20) puedo exigir $D(X),D(U)\le n^{d_0+\delta/2}$ y por (28) que las dos etiquetas tengan $\sum_H D I_i\gg_c\sqrt n/L$ y lo mismo para $j$. Para $p,q$ restantes pongo
$$
 R_{pq}=\bigcup_{z\in X_{pq}}(S_z\setminus\{p\}).
$$
Este conjunto incluye $q$. Dados $Y,i,j$, el primer extremo sale de la fila de $p$ con pesos $1_H D I_i$. Para el número de aciertos de $R=R_{pq}$, contando solo extremos que cumplan el corte indicado, se tiene
$$
 \mathbf E\!\left[1_{D(X)\le n^{d_0+\delta/2}}
                    |S_X\cap R|\mid Y,i,j\right]
 \ll_c n^{d_0+\delta/2}
 \left(\sum_{r\in R}1/r+n^{v-0{,}44}\log^2(2n)\right).
 \tag{32}
$$
En efecto escribo la fila como $a_p+p k$ con $N_p=n/p+O(1)$ enteros consecutivos $k$. El tamaño de la celda es $O(\sqrt n/L)$ contando los períodos completos e incompletos. Para cada $r\in R$ hay una clase de $k\bmod r$. Por [B-237 (9)](../flujo_real/informe.md), para cualquier frecuencia $\beta$, la suma en $r$ de los módulos del error al sustituir la clase por $1/r$ en las sumas de $e(\beta k)$ es $O((N_p n^{-u}+n^v)\log(2n))$. Basta abrir los caracteres no constantes $h/r$ con peso $1/r$. En cada bloque $Q<r\le2Q$ sus frecuencias distan al menos $1/(4Q^2)$, por lo que la más cercana a $-\beta$ cuesta $O(N_p/Q)$ y las demás $O(Q\log(2n))$ por la suma geométrica. Para restringir $k\bmod p$ al intervalo de la celda basta multiplicar el error por $O(\log(2n))$, suma de módulos de los coeficientes del intervalo. Dividiendo por el denominador de la etiqueta, $\gg_c n^{0{,}44}$, resulta (32). El término de error después de multiplicar tiende a cero por $d_0+\delta/2+v<0{,}44$.

Al promediar el primer término entre las parejas restantes basta acotar
$$
 \sum_{p,q}\frac1{pq}\sum_{r\in R_{pq}}\frac1r
 \ \le\ \sum_{D(z)\le n^{0{,}19}}f_{u+\delta}(z)^2 f_u(z).
 \tag{33}
$$
A la izquierda se suma solo sobre las parejas permitidas. Para $a=u,u+\delta$,
$$
 \sum_{D\le n^{0{,}19}} f_a^3
 \ll n^{(1-3a)/2}\log^3(2n).
$$
En cada bloque completo de (18), el tercer momento en este corte cuesta $O(n^{1/2} Q^{3/2}+n^{0{,}19} Q^2)$ pues el residuo $d_Q-g_Q$ allí es $\le n^{0{,}19}$. El segundo término cabe en el primero. Se multiplica por $Q^{-3}$, se cubre desde $n^a$ como en (19) y se usa Hölder. De nuevo por Hölder, (33) es $O(n^{-d_0-\delta}\log^3(2n))$. Queda un margen $\delta/2$ tras multiplicar en (32). La misma cuenta en el otro extremo y luego $\delta\downarrow0$ prueban (2). Eliminar aquí la franja de masa $O(\delta)$ fue importante para ganar una potencia **sin** imponer una tasa de descenso a $w$.

En concreto, si los desplazamientos son $Y-X$ y $U-Y$, sustituirlos por $Y-X+hpq$ y $U-Y-hpq$ conserva ambos extremos y ambas clases en el nuevo centro cuando está en $I$. Para que siga siendo un camino de $H$ se necesita todavía $Y+hpq\in H$ y que $j_p(Y)+h q$ y $j_q(Y)+h p$ sigan en sus respectivos intervalos módulo $p,q$. Con $L\to\infty$ la cuenta (6) impide, salvo probabilidad $o(1)$, incluso otro centro con esas dos celdas en todo $I$. Si se abandonan las celdas, el resto chino sí da muchos centros en $I$, pero por (2) no se puede **cambiar la etiqueta de primo** en ninguno de los brazos. Tampoco se pueden permutar los dos primos, pues exigiría $q\in S_X$, $p\in S_U$, excluidos ya para $h=0$. El centro geométrico de los desplazamientos conmutados $X+U-Y$ podría incluso quedar fuera de $I$. Los cambios en ese otro orden que usen dos primos completamente nuevos y salgan de $X_{pq}$ los excluye el §5.3 solo en la zona de reconstrucción indicada.


### 7.1. Diagonales y retornos

La fórmula (1) cobra exactamente $\sum_H D/Z_H$ por repetir el primo consecutivo. También para tres pasos la probabilidad de repetir el primero como tercero es $o(1)$. En la ley auxiliar restringida se descartan etiquetas y sustituyen denominadores con error total $o(1)$ como en (30). Si $e_p$ es la indicadora de todas las etiquetas de $p$, la masa restante se calcula entonces, salvo $o(1)$, por
$$
 \sum_p\langle e_p,C^2 e_p\rangle_{\rm unif}
 \le \max_p K_p/m+\|C^2-P_1\|=o(1)
$$
por (29) y $\sum_p\|e_p\|^2_{2,{\rm unif}}=1$. Finalmente, llegar desde una etiqueta conservada a un punto **determinado** de $T_*$ cuesta a lo sumo $O_c(n^d m/n)=o(1)$, incluso dado todo el pasado antes de elegir ese punto. Por (19) y (28) las repeticiones de sitio, incluidos los retornos de desplazamiento total cero $a p+b q=0$ con coeficientes enteros, tienen probabilidad $o(1)$ para longitudes acotadas. Esto no controla los $a p+b q$ con un **extremo completo** fijado de antemano y condicionado a que se llegue allí.

## 8. Un contraste que sí reproduce la transición

Doy un ejemplo de pérdida decreciente donde se dan a la vez la mezcla a escala gruesa, el paso de reconstrucción a mezcla al pasar de dos a tres etiquetas en la escala fina y el análogo de (2). Los **dos** tamaños de partición en este ejemplo se realizan con una misma numeración de cada fila. No se asignan las posiciones de un intervalo entero por restos primos. Este contraste distingue lo que daría la ley de los recorridos de lo que podría dar la geometría adicional de las progresiones.

Uso [campoTernas §§1–2](../../../concentracion/ronda8/campoTernas.md) con una fracción fija de sus parámetros. Sea $q$ un primo impar que tiende a infinito, $n=q^{19}$, tamaño formal de módulo $Q=q^7$ con $u<7/19<v$. Elijo $a=\lfloor q\log(v/u)\rfloor$ parámetros distintos $t\in\mathbb F_q^*$. Para cada parámetro hay una fila por vector $b\in\mathbb F_q^6$. Los sitios son $(U',V',W',Y',Z')$ con tres vectores de dimensión seis, dos escalares y $U'_6=0$. En la fila $(t,b)$ se pide
$$
 U'+t V'+t^2 W'=b,\qquad Y'+t Z'=b^t J W',
$$
con $J$ alternante invertible. Al sustituir $b$ queda un polinomio de grado a lo sumo uno en $t$ en la segunda ecuación. Por tanto los $q^{17}$ sitios con $Y'=(U')^t J W'$, $Z'=(V')^t J W'$ forman un conjunto $H$ de grado $a$ y fuera de él el grado es a lo sumo uno.

Hay $q^{12}$ sitios por fila, $q^{11}$ de ellos en $H$, por libre elección de las cinco primeras coordenadas de $V'$, de $W'$ y, fuera del requisito de estar en $H$, de $Z'$. Dos filas de parámetros distintos fijan $U',V'$ en función de $W'$ y fijan $W'_6$ por $U'_6=0$ y el producto no nulo de los dos parámetros. Se obtienen $q^5$ encuentros en $H$. Tres filas se encuentran a lo sumo una vez por interpolación. Las parejas de filas diferentes con el mismo parámetro se reparan dando a cada pareja $q^5$ huecos privados de grado dos, y retirando $q^5(q^6-1)$ sitios de grado uno en cada fila. Hay huecos suficientes por $a/q\le\log(v/u)<1$ y se cambian $O(n/q)$ incidencias. Se conservan tamaños y unicidad de ternas. Así todas las parejas distintas se encuentran $q^5$ veces. La pérdida total es $O(n/q)$ y $Z\asymp n$, con $Z_H'/Z\to1$.

### 8.1. Numeración y momentos en dos escalas

Numero ahora cada incidencia de grado al menos dos mediante un residuo **independiente** uniforme en $[0,Q-1]$. Tomo $L=1$ y $L=q^{1{,}1}$, y para cada uno $K=\lfloor L q^{2{,}5}\rfloor$ intervalos de residuos iguales salvo redondeo, desde cero. Aquí $m=a q^6 K$ y
$$
 S=Z/m=(a q^6-1)q^5/K\asymp q^{9{,}5}/L.
$$
Con probabilidad $1-o(1)$ cada residuo de cada fila se ha usado a lo sumo $q^5$ veces, pues su esperanza es $O(q^4)$. Se completa la numeración con los sitios de grado uno hasta tener $q^5$ por residuo. También, simultáneamente para cada etiqueta y en ambas particiones, los sitios de $H$ en ella son $(1+o(1))q^{11}/K$ y los de $H$ con $W'_6$ prescrito son $(1+o(1))q^{10}/K$. En efecto $W'_6$ era libre en cada fila en $H$. Para estas concentraciones basta la cota $2\exp(-\eta^2 M/3)$ para sumas de indicadoras independientes con media $M$ y error relativo $0<\eta<1$, obtenida aplicando Markov a la exponencial con parámetros $\log(1\pm\eta)$. Se puede tomar $\eta=1/q$ en las dos últimas cuentas y sumar sobre un número polinómico de sucesos. Para la primera se puede usar directamente el parámetro uno. Las diferencias respecto a las medias debidas al redondeo de $Q/K$ son relativas $O(K/Q)$.

Con todas las incidencias de grado múltiple defino la matriz $A$ como antes, leyendo filas en lugar de primos. Cada sitio $y$ da una matriz $A_y$ completa sin diagonal en sus etiquetas, cero fuera de ellas. Son independientes, $A=\sum A_y$. La esperanza de $A/S$ tiene entradas $(1+o(1))/m$ entre filas diferentes, cero en una misma fila, por el recuento de parejas y la independencia de los residuos. Por tanto dista $o(1)$ de $P_1$ en norma de Hilbert y Schmidt. Para $X_y=A_y-\mathbf E A_y$ y $V=\sum_y\mathbf E X_y^2$ se tiene
$$
 \|X_y\|\le 2a,\qquad \operatorname{tr} V\le Z,\qquad \|V\|\ll a S .
$$
En efecto $0\le V\le\sum\mathbf E A_y^2$ en orden de formas cuadráticas, y $A_y^2=(D(y)-2)A_y+(D(y)-1)\operatorname{diag}(I_i(y))$ en los sitios múltiples. La suma de cada fila de la esperanza de $A$ es $(1+o(1)) S$. Al expandir la traza cuarta, los índices que aparecen una sola vez se anulan. Para índices alternados se usa $|\operatorname{tr}(X_y X_z X_y X_z)|\le\operatorname{tr}(X_y^2 X_z^2)$ por Cauchy. Resulta
$$
 \mathbf E\,\operatorname{tr}\bigg(\sum_y X_y\bigg)^4
 \le 4 a^2 Z+3\operatorname{tr} V^2\ll a S Z,
 \qquad a Z/S^3=O(q^{-5{,}2}).
$$
Por otra parte $\mathbf E\sum A_{ij}(A_{ij}-1)\ll Z/L^2$, pues para cada pareja de filas y dos sitios distintos entre sus $q^5$ encuentros, la coincidencia de las dos celdas cuesta $O(K^{-2})$. Por Markov se puede fijar una numeración que cumpla todas las condiciones anteriores, esta última cota con constante absoluta y, para $B_0=A/S$, en ambas escalas
$$
 \|B_0-P_1\|_4=o(1),\quad \|B_0\|_2=O(L),\quad
 \operatorname{tr} B_0^4=O(1),\quad
 \operatorname{tr} B_0^3=O(1)+o(L).
$$
Para el cubo basta $\sum|\lambda|^3\le(\sum\lambda^2)^{1/2}(\sum\lambda^4)^{1/2}$ para los autovalores del resto y desarrollar con $P_1$. La elección simultánea usa una constante suficientemente grande en las dos cotas de coincidencias y margen de potencia en el momento cuarto.

### 8.2. Lo que sucede en el ejemplo

En $H$ todas las masas $S^*_{i,H}$ son ya $(1+o(1))Z_H'/m$ por las ocupaciones de las celdas. La prueba (27)–(30) aplica con las cotas recién dadas. Para (27) se puede sumar directamente en $H$, donde la diagonal después de normalizar cuesta $O(1/a)$. Para controlar la forma fuera de las constantes se usa la matriz completa de Gram en $E$, con diagonal pequeña tras retirar las etiquetas de coste excesivo como en §6.1. Así para $L=1$ hay mezcla a dos pasos, y para ambos tamaños hay mezcla a tres, incluso con colores de masa positiva. Para la escala fina el argumento de §5.3 sigue válido con $D(X)=D(U)=a$, $B=L^2/a^2\to\infty$ y $S^*_{i,H}$ en (26). La suma en $X$ se toma en $H$, por lo que también vale la cota $2S^*_{i,H}$ en la cuenta con etiqueta compartida. Ésta cuesta $O(a/L^2)(O(1)+o(L))=o(1)$. Las otras cuentas y (25) cuestan $o(1)$. Se reconstruye el camino buscando rivales incluso entre los sitios reparados.

Finalmente dos filas distintas del centro en $H$ tienen parámetros distintos y todos sus encuentros fijan $W'_6$. En cada extremo, salvo probabilidad $(1+o(1))/q$, esta coordenada es diferente de la del centro, por la cuenta de ocupaciones condicionada a la etiqueta. El polinomio de diferencias de la sexta coordenada entre el primer extremo y **cualquier** encuentro de las dos filas es entonces un múltiplo no nulo de $T(T-t)$, siendo $t$ el parámetro del primer brazo. Por ello solo se comparte esa fila. Lo mismo vale en el otro brazo, que prueba el análogo de (2). El ejemplo reproduce así la exclusión incluso en todo el conjunto de encuentros. No reproduce el paso exacto $pq$ de una progresión aritmética ni el orden entero de las posiciones.


## 9. Qué implican estas pruebas para una mejora de primer orden

### 9.1. Una escala fija y la caracterización de los dos regímenes

Para la ley auxiliar, **sin hipótesis de pérdida**, hay un detector en una sola escala fija, con cualesquiera giros y redondeos permitidos. Sea $L=2^{1/4}$. Entonces
$$
 \boxed{\quad \frac18(nw/Z)^4-o(1)
 \ \le\ \mathrm{TV}(C_{2^{1/4}},\mu\otimes\mu)
 \ \le\ C_* w+o(1).\quad} \tag{34}
$$
La superior es (4) con una constante absoluta $C_*>0$ de la banda elegida. Para la inferior tomo $t=1/\sqrt2$ en §5.2. Si $k$ es un entero positivo y $b$ el más próximo a $k/\sqrt2$, $|k^2-2b^2|\ge1$, luego $\operatorname{dist}(k/\sqrt2,\mathbb Z)\ge1/(4k)$ por factorización. La desigualdad de §5.2 da al menos $\mathbf E d_{x z}^{-2}/8-o(1)$, y por independencia y Cauchy basta $\mathbf E_\mu 1/D=nw/Z$. El redondeo de $K_p$ solo introduce el $o(1)$ de (23) en norma uno. No se usa un control de redondeos relativo al espaciado de dos valores de densidad consecutivos.

En particular el siguiente ensayo de mezcla es equivalente a $w\to0$. Se muestrean los extremos por la cadena sin repetición inmediata de primo, se borran las etiquetas y el centro, y se compara con dos muestras independientes de la marginal $\mu$ en la escala $L=2^{1/4}$. El detector admite la ley óptima sobre **todos** los subconjuntos de pares de extremos y su coste de prueba es uno en norma supremo. El resultado más sencillo para el paseo original a escala fija bajo $w\to0$ solo da la dirección de mezcla. La inversa (34) usa la elección justificada de ley auxiliar.

Más generalmente para $1\le L\le n^{0{,}06}/\sqrt2$ defino
$$
 M_L=\mathbf E_{\mu\otimes\mu}\min(1,L^2/d_{x z}).
$$
Entonces
$$
 \frac1{64} M_L-o(1)
 \le\int_{1/2}^1\mathrm{TV}(C_{L/\sqrt t},\mu\otimes\mu)\,dt
 \ll\sqrt{M_L}+o(1).
 \tag{35}
$$
Para la superior cobro la parte positiva del producto menos la ley en $d_{x z}\le L^2$ por la masa de producto y en el resto aplico Cauchy con (24). Para la inferior la prueba de §5.2 con $r=d_{x z}/L^2$ da el integrando $\operatorname{dist}(tr,\mathbb Z)/(2tr)$ en la esperanza. Si $r\le1/2$ es $1/2$, y si $1/2<r\le1$ basta integrar en $[1/2,3/4]$ donde la distancia es al menos $1/4$. Si $r\ge1$, en $[r/2,r]$ caben $\lfloor r\rfloor$ intervalos de longitud $1/2$, en cada uno de los cuales la integral de la distancia es al menos $1/16$ por la forma triangular. El cambio de variable, $t\le1$ y $\lfloor r\rfloor\ge r/2$ dan la cota.

Así la **media** de discrepancia en (35) tiende a cero si y solo si $\mu(D\le A L)\to0$ para toda constante $A>0$. Es inmediato por independencia, separando las dos colas de $D/L$. En el otro extremo, para todo $1\le L\le n^{0{,}06}$,
$$
 \mathrm{TV}(C_L,\mu\otimes\mu)\to1
 \quad\Longleftrightarrow\quad
 \mu(D\ge a L)\to0\ \ \text{para toda constante }a>0.
 \tag{36}
$$
La suficiencia se lee en (3), primero con $B$ fijo y luego arbitrariamente grande. Para la necesidad, para cualquier conjunto $F$ de sitios se tiene $C_L(F\times F)=\mu(F)^2+o(1)$. En efecto, sea $b_i$ la probabilidad condicional de extremo en $F$ dada la etiqueta $i$, puesta cero para etiquetas de masa nula. El lado izquierdo es $m^{-1}b^t B_0 b$. Por $0\le b_i\le1$, (11) y (17) se puede reemplazar $B_0$ por $P_1$ a coste $o(1)$, y la media de $b$ es $\mu(F)+o(1)$. Si $F=\{D\ge aL\}$ tiene masa separada de cero en una subsucesión, el núcleo no negativo $g=T B_- T^*$ tiene en $F\times F$ integral separada de cero por (23) y segundo momento $O_a(1)$ por (24) y la cota uniforme de $\Phi$. Allí Cauchy da $(\int g)^2\le\int\min(1,g)\int(g+g^2)$. El solapamiento con la ley producto no puede tender a cero, por (23). Esto prueba (36) sin una tasa previa para $w$.

### 9.2. Efecto, primer fallo y siguiente ensayo

Si se forzara $\mathrm{TV}(C_{2^{1/4}},\mu\otimes\mu)\ge\tau>0$ para **toda** elección de clases de la banda y todo $n$ suficientemente grande, (34) daría $w\ge c_0=\tau/(2C_*)>0$. Lo mismo se seguiría cualitativamente de excluir que la discrepancia tienda a cero en una sucesión, por extracción. La pérdida de cualquier familia que incluya la banda es al menos la de ésta. Para cada $\xi$ fijo con $\exp(-1-c_0)<\xi<1/e$ la capacidad de los primos en $(n^\xi,n]$ dividida por $n$ es a lo sumo $\log(1/\xi)+o(1)$ por la cuenta de (5), con coste de redondeo $\pi(n)/n=o(1)$. Aun eligiendo las clases óptimamente quedaría una proporción de huecos al menos $1+c_0-\log(1/\xi)-o(1)>0$. Por monotonía y paso al extremo se obtendría $\limsup\varepsilon_n\le \exp(-1-c_0)<1/e$. No se ha probado esa hipótesis.

El fallo de la propuesta de conmutación es preciso. Cuando el orden de colores se puede distinguir con probabilidad próxima a uno a escala fina, el producto de las marginales también queda separado a esa escala. En la escala de (34) los dos órdenes mezclan bajo pérdida pequeña, mientras que la conmutación mediante el **mismo** par de primos falla por (2). Los caminos del orden contrario que la mezcla obliga a encontrar pueden cambiar los dos primos y salir de $X_{pq}$. El §8 realiza esa alternativa. Eliminar las vueltas, los centros múltiples de una misma pareja de celdas o los recorridos con un solo primo cambiado no ha producido una contradicción.

Como siguiente ensayo separaría el paseo que **conserva dos primos en cada salto**. Desde $x$ de ley $\mu$ se elige uniformemente un par ordenado distinto de $S_x$ y se salta uniformemente en todo $X_{pq}$. La ley de partida es estacionaria por simetría. Para $0\le f\le1$ de media $\bar f$ en $\mu$, su covarianza de un paso es exactamente
$$
 \frac1Z\sum_{p\ne q}\frac1{|X_{pq}|}
    \left(\sum_{z\in X_{pq}}(f(z)-\bar f)\right)^2 .
 \tag{37}
$$
El contraste del §8 tiene una partición de masa próxima a la mitad con covarianza $1/4-o(1)$, tomando en $H$ la sexta coordenada de $W'$ en la mitad de los residuos, pues todos los encuentros de dos filas de distinto parámetro la conservan. Se puede definir la función arbitrariamente en la reparación, de masa $o(1)$. Un ensayo aritmético que distinguiría ese contraste sería separar (37) de $1/4$ por una constante para indicadoras en los enteros bajo $w\to0$. En la fila $x=a_p+p k$ consiste en controlar simultáneamente las medias en $k\equiv(a_q-a_p)p^{-1}\bmod q$ de la **misma** partición de sitios, signos comunes en las diferentes filas de $p$. El primer obstáculo a aplicar (32) es que $f$ puede ser una función arbitraria en $k$ y que $q>\sqrt{n/p}$. La separación circular de frecuencias paga aquí $q^2>n/p$ en la estimación cuadrática usual. Un primer caso concreto sería restringir los colores en cada fila de $p$ a sumas de pocos intervalos en $k$ y luego calcular el coste de permitir los cambios de color en cada intersección con otra fila. Excluir esa partición separaría un modelo, por sí solo no demostraría la hipótesis de (34).


### 9.3. Primer caso de (37) y prueba que quedaría por hacer

El caso de pocas piezas admite un control incluso si las aproximaciones de fila se hacen **solo en los sitios múltiples** y se eligen por separado. Sean $0\le g_p(k)\le1$ en los $N_p$ índices de la fila y sean $A_p$ cotas para la suma de módulos de los coeficientes de una representación de $g_p$ como suma finita de exponenciales lineales en $k$. Pongo
$$
 \mathcal E=\frac1Z\sum_{p\ne q}\sum_{x\in X_{pq}}
       |f(x)-g_p((x-a_p)/p)|,\qquad
 \overline A=\sum_p A_p/(sp).
$$
Entonces el valor de (37) es
$$
 \ll \mathcal E+(1+\overline A)n^{2v-1}\log(2n).
 \tag{38}
$$
En efecto, sea $m_{pq}$ la media de $f$ en $X_{pq}$ y $\rho_p$ la media de $g_p$ en toda la fila. Con la probabilidad $\omega_{pq}=|X_{pq}|/Z$ en parejas distintas, la prueba de (32) aplicada a $g_p-\rho_p$ da
$$
 \mathbf E_\omega |m_{pq}-\rho_p|
 \le\mathcal E+O\left(
 Z^{-1}\sum_p(1+A_p)(N_p n^{-u}+n^v)\log(2n)\right).
$$
Es el error de (38) pues $N_p\asymp n/p$. Por simetría se controla también $\mathbf E_\omega|\rho_p-\rho_q|$. Por (5) la distancia entre $\omega$ y el producto de las marginales de referencia $1/(sp)$ es $O(n^{-u}+n^{2v-1})$. Así la distancia media de $\rho_p$ a su media de referencia se acota por el mismo error de (38), por Jensen. Volviendo a $m_{pq}$ y usando que su media es $\bar f$, queda acotada $\mathbf E_\omega|m_{pq}-\bar f|$, que domina (37).

En particular bastan $o(n^{1-2v}/\log^2(2n))$ intervalos por fila y error medio $o(1)$ para que (37) tienda a cero, por la suma geométrica de cada intervalo en la malla de longitud $N_p$. Para intervalos se puede incluso omitir la pérdida logarítmica contando directamente con error uno por intervalo y por pareja. La condición $\mathcal E=o(1)$ solo mira la aproximación en los encuentros con sus multiplicidades. Un testigo del tipo del §8 no la admite a ese precio en los enteros.

El siguiente ensayo más exigente es **probar o refutar** esa aproximabilidad para una indicadora de masa $1/2+o(1)$ con (37) igual a $1/4-o(1)$, bajo $w\to0$, usando la casi constancia de $f$ en cada $X_{pq}$ en media. La extensión directa por cero de $f$ desde $E$ solo da por Parseval $A_p\le\sqrt{|E\cap\{I_p=1\}|}$. Aun usando $\sum_E D\le2nw$ y Cauchy, esto da $\overline A\ll n^{(1-u)/2}\sqrt w$ con $(1-u)/2=0{,}316>1-2v=0{,}263$. No alcanza en el régimen sin tasa. La prueba necesitaría aprovechar que en una misma fila el valor se ve simultáneamente en muchas progresiones con diferentes pasos. (38) por sí sola no acredita esa aproximación.


## 10. Perfil del cambio de orden con dos colores

Vuelvo al ensayo de B-258. Se puede medir el **cambio de orden mismo**, aun entre las escalas fijas y la escala de reconstrucción. Supongo $w\to0$, dos colores disjuntos $A,B$ de masas separadas de cero y el recorte completo $H=E$. Sean $C^{AB}_L,C^{BA}_L$ las leyes de extremos del paseo original condicionando al orden indicado y sea $\Delta_L=\mathrm{TV}(C^{AB}_L,C^{BA}_L)$. Para no confundir el segundo color con el parámetro de corte, llamo $b\ge1$ a este último. Con $d_{x z}=D(x)D(z)$,
$$
 \boxed{\quad
 (\mu\otimes\mu)\{d_{x z}\le L^2/b\}-O(b^{-1})-o(1)
 \ \le\ \Delta_L\ \le\
 (\mu\otimes\mu)\{d_{x z}<b L^2\}+O(b^{-1/2})+o(1).
 \quad} \tag{39}
$$
La inferior se mantiene para cualquier $H$ de §1.1 sustituyendo $\mu$ por $\mu_H$. Con esa generalidad aquí solo se afirma la superior en los regímenes ya decididos en §1.1. En particular para $H=E$ y $L=n^{\lambda+o(1)}$ con $\lambda\in[0,0{,}06]$, si $\log_n D$ bajo $\mu$ converge en ley a $V$ y para dos copias independientes $\Pr(V_1+V_2=2\lambda)=0$, resulta
$$
 \lim\Delta_L=\Pr(V_1+V_2<2\lambda).
$$
Basta aplicar (39) con $b=n^\eta$ y después tomar $\eta\downarrow0$ por puntos de continuidad. La hipótesis de ausencia de átomo solo se ha usado en esta última lectura. La desigualdad (39) no exige convergencia.

**Cortes por producto en el paseo condicionado.** Para todo $H$ admitido, la probabilidad de cualquier rectángulo de sitios bajo cualquiera de los dos órdenes difiere en $o(1)$ de la del producto $\mu_H\otimes\mu_H$. Se usa (30) para $r=2$, probándolo contra dos indicadoras. En esta prueba basta $\|C-P_1\|=o(1)$ y $\|U_0 Q_1\|=o(1)$ de (29) para todo $L$, ya que se evalúa una sola forma bilineal. La comparación con el paseo original y la división por la probabilidad del orden cuestan lo ya probado en §6.2. La cota es uniforme en los dos conjuntos de sitios.

También vale la comparación para $d_{x z}\le t$ o $d_{x z}<t$ con cualquier $t$ real. En efecto al variar $x$, los conjuntos de $z$ son anidados. Agrupo los $x$ según el entero $\lfloor J\mu_H\{z:d_{x z}\le t\}\rfloor$, con $J$ fijo. Cada grupo se aproxima por dentro y por fuera con sus secciones mínima y máxima, que difieren en masa a lo sumo $1/J$. El coste en la ley producto de la diferencia de las dos uniones disjuntas de rectángulos es a lo sumo $1/J$. Se aplica la comparación para $J+1$ rectángulos y luego se deja crecer $J$. El caso estricto es idéntico.

Para la inferior de (39) tomo el suceso $d_{x z}\le L^2/b$ con camino único de primos distintos en todo $I$ y orden $A,B$. La unicidad de §5.3 para la ley auxiliar restringida, con el cálculo de (26) y (28), falla dentro del corte con probabilidad conjunta $O_c(1/b)+o(1)$. La comparación de trayectorias, la disjunción de los colores y la cota inferior de las probabilidades de los dos órdenes permiten restarlo de la masa del corte bajo $A,B$. El suceso tiene probabilidad cero bajo $B,A$.

**Mezcla en la parte alta para $E$.** Para el orden $A,B$ escribo $F_A,F_B$ para sus proyecciones y $\alpha_A,\alpha_B$ para sus proporciones de etiquetas entre las $m$. En la ley auxiliar antes de dividir por la probabilidad del orden, se puede sustituir la densidad de extremos junto con ese orden por
$$
 T F_A B_- F_B T^*
$$
en norma uno con error $o(1)$, exactamente como en (23) por positividad. La referencia $T F_A P_- F_B T^*$ dista $o(1)$ de la constante $\alpha_A\alpha_B$ en norma uno. En efecto la fracción de primos activos de color $A$ en un sitio de ley $\mu$ difiere en norma cuadrática en $o(1)$ de $\alpha_A$. Se aplica la cuenta de (20) a la diferencia centrada $D_A-(s_A/s)D$, donde $s_A=\sum_{p\in A}1/p$, y luego (5), con $D_A$ el grado de ese color. Vale lo mismo para $B$, y los cortes de $T$ solo cuestan $o(1)$ en norma uno.

La prueba de (24) se mantiene con $R_-$ sustituido por $R=F_A R_- F_B$. Ahora la traza es
$\operatorname{tr}(R^*(\Delta+V)R(\Delta+V))$.
Las normas operatorial, de orden dos y de orden cuatro no aumentan al comprimir por proyecciones. Para dos $V$ se usa
$$
 |\operatorname{tr}(R^* V R V)|
 \le\|V R\|_2\|R V\|_2\le\|V\|_4^2\|R\|_4^2 .
$$
Así, sobre $d_{x z}\ge b L^2$ el error en norma uno frente a $\mu\otimes\mu$ después de condicionar es $O(b^{-1/2})+o(1)$. Lo mismo vale en el orden contrario y al volver al paseo original por §6. En el resto se cobra la parte positiva de la diferencia de las leyes por la masa de ese corte en una de ellas, ya calculada con rectángulos. Esto prueba (39). La restricción $H=E$ en este paso permite conservar la pequeña norma con potencia de (11) en la matriz que cuenta el centro.


## 11. Relevo, versiones y reproducción

**Alcance de la entrega.** Prueba escrita de autor. La mejora de $1/e$ queda abierta. Las afirmaciones principales son (2), (3), (24), (34) y (39) junto con la comparación de §6. La ley de §1.1 en el recorte real usa $w\to0$, mientras que la evaluación que da (34) es para el paseo auxiliar completo sin esa hipótesis. No se ha construido una asignación de pérdida decreciente en los enteros. El siguiente ensayo y su obstáculo preciso quedan en §§9.2–9.3. No hay cambios en Lean ni en el estado del proyecto. Falta la revisión independiente de esta versión. Recomendaría revisar en primer lugar la criba simultánea de (10), la suma de variaciones en (13)–(15), la separación entre la ausencia de rivales y la retirada de etiquetas en §5.3, el paso de (32) a (33) y el dominio del recorte en (39).

**Fuentes.** Las siete huellas de `sources` de la ficha B-258 en `docs/research/priority-state.json` corresponden a los bytes leídos en la copia de cabecera. La diferencia de la base de asignación a esta copia afecta solo a ese registro. Al contrastar con `main` en `c8e7ca262dd15d0ca84796ab6048cb68de97f4b6` tampoco había cambio en las siete fuentes. Usé el relevo de B-231 para el recorte, los de B-227 y B-237 para la criba y las frecuencias y el dictamen de lector de B-237 para el alcance de sus cotas. Las huellas SHA-256 son las siguientes, con rutas desde la raíz.

| Archivo | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/flujo_real/informe.md` | `903e6275f9dc87393df8b742907cd42f730ae9617ebae754f6c4229dc99a85ba` |
| `research/packets/flujo_real/alcance.md` | `5a65e2dcc6319c0740b1c63fadc8c8caebfdaf98e036789f4df42b07092a4ab9` |
| `research/reviews/lectura_flujo/informe.md` | `8d21020be782c84a098e3be7fa92720b992e6f887a2922b07d909336814d4860` |
| `research/packets/energia_espectral/informe.md` | `8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03` |
| `research/packets/marca_alta/alcance.md` | `3aa2be76e1f896be78d6021819a66d022f24ec0c162be24ecc4d5cd088cdd9e5` |
| `concentracion/ronda8/campoTernas.md` | `5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504` |
| `research/packets/incidencias_altas/informe.md` | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| `research/reviews/lectura_incidencias/informe.md` | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| `research/packets/estructura_filas/informe.md` | `22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21` |

**Control exacto.** [verificar.py](verificar.py), Python 3.12.14, solo biblioteca estándar. SHA-256 del programa `ba3a12bbbb76ede4260d8ccecc861e739f8d59cb96f14c6ea93e3d3551fe50a6`. Desde la raíz de la copia ejecuté

```sh
python3 -B research/packets/paseo_doble/verificar.py
python3 -B research/packets/paseo_doble/verificar.py --self-test
python3 -B -O research/packets/paseo_doble/verificar.py
python3 -B -O research/packets/paseo_doble/verificar.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/paseo_doble/verificar.py
git diff --check
python3 tools/check_public.py
```

El control normal terminó con `CONTROL_OK` y código 0, SHA-256 de la salida `bb339ebf2b34716ac8b5b4a4dd3eca62cb7436bc433e4b1efc4aee005d795393`. El mutante de `--self-test` permite repetir el primo de llegada en el segundo paso de la ley auxiliar y ajusta la normalización. Pasa las comprobaciones de masa total y ambas marginales. Se detectó por la ley conjunta, código 10 y salida

```text
VIOLATION: ley conjunta 2 1 1 esperado 42493/1269866 observado 8603017/203178560
```

Su SHA-256 es `6527c5bca52457b558fc50c92126910ad078367355a72027ca192f1862e7ae7b`. Ambas salidas y códigos se reprodujeron byte por byte con `-O`. El análisis estricto dio cero errores y cero avisos. El control de espacios no dio diagnósticos, también comparando cada archivo nuevo con el archivo vacío. El control público de la copia dio `Control local OK`.

* Se verifican 28 610 pares de extremos en cuatro perfiles con $n=2401$ y primos $17,19,23,29,31$, con giros, centros comunes, recortes propios y tres etiquetas vacías en total. Es un ensayo de las identidades finitas, con primos de $n^{1/3}<p<\sqrt n$ y celdas también más finas que las del enunciado asintótico. Se contrastan las composiciones de dos y tres pasos con las matrices sobre etiquetas, incluidos 16 órdenes de colores. Los cuatro perfiles distinguen los dos órdenes a ese tamaño. Se comprueba la identidad de traza de (24) sin alisado ni cortes, y la de (25) antes de aplicar la desigualdad.
* Las cuentas de rivales por enumeración y por matrices coinciden en 44 412 pares ordenados de caminos con cambio de centro solo, 106 160 con cambio de una etiqueta y 65 898 con cambio de ambas. Hay 221 apariciones de centros fuera de $H$ y 109 que conservan las dos celdas. La búsqueda en $Y+hpq$ registra ejemplos con y sin posibilidad de cambiar algún primo. El resultado (2) es asintótico con hipótesis de pérdida.
* Se contrastan 11 592 cotas de raíces del cono, 420 cuentas de clases en las ventanas, 39 identidades de la criba, 10 560 fases en (13) con los dos signos y cero, 242 verificaciones de márgenes y 500 casos del espaciado de (34). En un análogo de dimensión dos sobre $\mathbb F_5$ se verifican 3 750 parejas y 375 000 exclusiones de etiqueta alternativa. Un ensayo independiente recorre todas las 128 numeraciones binarias de tres sitios de grados $3,2,2$ y contrasta la cuenta de términos alternados del cuarto momento.
* Estos cálculos distinguen errores discretos y de normalización. No certifican los límites, las cotas uniformes de la criba o del operador, ni la hipótesis aritmética que sigue pendiente.
