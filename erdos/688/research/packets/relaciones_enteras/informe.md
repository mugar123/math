# B-376 · Reconstrucción de progresiones a partir de sumas en ventanas largas

Codex, 28 de diciembre de 2026. Aportación de autor en la rama de relaciones enteras, lote 294. Base común 4834047a9d6127af106e449a28f04b40070a92d3, revisión de trabajo 740358332fa2ace269e9e1e510b9126ea64d8f9a, versiones 170/16/361. El argumento de las ventanas nació al comparar los polinomios de esta investigación con las pruebas de Fourier de B-377. El par de B-373 encontró los dos órdenes del §3. Quedan registrados los [intercambios de los cuatro participantes](https://github.com/mugar123/math/tree/72303d0442fa1b1cc1ccbdc17710eefb13a3d2e0/erdos/688/research/pares). La prueba que sigue incluye los pasos que necesitamos de ambos intercambios.

## 1. Objetivo y primera obstrucción

Fijemos $1/2<a<b<1$. Sean $I=[1,M]\cap\mathbb Z$, $\mathcal P=\{p\text{ primo}:M^a<p\le M^b\}$, $P=M^b$, $K=M/P$, $\ell=\log M$ y $K_p=\lfloor M/p\rfloor$. Para $U\subset I$ escribo
$$
 u_p(U)=\max_{1\le c\le p}
 \frac{\#(U\cap I_{p,c})}{|I_{p,c}|},\qquad
 I_{p,c}=\{x\in I:x\equiv c\bmod p\}.
$$
Cada clase tiene $K_p$ o $K_p+1$ puntos. Por el teorema de los números primos y sumación parcial,
$$
 |\mathcal P|\sim P/(b\ell),\qquad \sum_{\mathcal P}\frac1p=\log(b/a)+o(1).
$$
Sea $f(M)$ el mínimo de $|U|/M$ sujeto a $u_p(U)=1$ para cada $p$. Es la magnitud de [B-356](../umbral_general_lean/alcance.md) antes de tomar el límite inferior $F_{a,b}$. En todo este informe se pueden tomar $a=0.582$, $b=0.5821$. Para ellos $a>1/(e-1)$, así que demostrar $F_{a,b}>0$ bastaría para una mejora estricta en $1/e$. No obtengo esa positividad.

### 1.1. Relaciones simultáneas de altura uno

Supongamos que $U$ contiene clases enteras $I_{p,c_p}$ de longitud $L_p$ y que $|U|=o(M)$. Para un entero fijo $d\ge0$, sean $a_{p,j}$ variables binarias con $0\le j<L_p-d$. Las columnas del operador de coeficientes del polinomio
$$
 \sum_{p\in\mathcal P} X^{c_p}(1-X^p)^d
                   \sum_{j=0}^{L_p-d-1}a_{p,j} X^{jp}
 \tag{1}
$$
tienen soporte en $U$. Hay $N=(\log(b/a)+o(1))M$ variables. Para cada $x\in U$ sea $D_x$ el número de las clases que lo contienen. El rango de enteros posibles para el coeficiente de $X^x$ tiene amplitud a lo sumo $2^d D_x$, por la suma de los valores absolutos de los coeficientes de cada diferencia. La cantidad de imágenes tiene logaritmo a lo sumo
$$
 \sum_{x\in U}\log(1+2^d D_x)
 \le |U|\log\left(1+2^d\frac{\sum_p L_p}{|U|}\right)=o(M).
$$
La misma conclusión vale imponiendo (1) **por separado** en cada bloque de cada una de un número fijo de particiones de $\mathcal P$ en un número fijo de partes. Se permite elegir las particiones conociendo las clases. Basta multiplicar las cotas del número de imágenes para cada bloque. También se permiten varios órdenes $d$ de una lista fija si se recorta la longitud de cada lista de variables usando el mayor de ellos.

Una fibra contiene al menos $2^{N-o(N)}$ entradas. La bola de radio $\lfloor N/4\rfloor$ centrada en una entrada tiene a lo sumo $3^{N/4}(1+1/3)^N$ elementos, al ponderar el número de cambios de bit con las potencias de $1/3$. La base es estrictamente menor que 2. Restando dos elementos de la misma fibra se obtiene una relación conjunta con entradas en $\{-1,0,1\}$ y más de $N/4$ entradas no nulas. No he conseguido excluir estas relaciones.

El peligro de mirar solo una evaluación se ve ya en $d=0$. Dos filas que se cortan tienen un par de columnas iguales. También para $d>0$ puede haber relaciones que valen en todo $X$. En el §7 doy una construcción para todos los órdenes positivos hasta una cota creciente, con clases que cubren una proporción positiva del intervalo.

### 1.2. Cambio del ensayo

En cada clase completa se puede elegir una ley de probabilidad cuyo polinomio generador tenga coeficientes no negativos. Se pueden usar ceros exactos de un factor y pequeño módulo de los restantes. Esto lleva a un problema diferente de la existencia de vectores enteros en un núcleo. Se pierde la igualdad polinómica, se conserva la positividad de las leyes y se formulan pruebas sobre sumas de muchas etiquetas sin determinar los coeficientes de antemano.

## 2. Qué sumas se comprueban

Sea $1\le r\le K/\ell^6$ un entero. Usaremos
$$
 X_0=K/r,\quad s=\left\lceil\frac{28\ell}{\log X_0}\right\rceil,\quad
 M'=M(1-1/\ell),\quad R_p=\lfloor M'/p\rfloor,\quad
 T_p=\lfloor M/(2s p\ell)\rfloor,\quad N_p=pR_p.
$$
Estos índices son positivos para $M$ suficientemente grande. Escribamos $e(t)=\exp(2\pi i t)$,
$$
 B_m(t)=\frac{1}{m}\sum_{j=0}^{m-1}e(jt),\qquad
 \Phi_p(t)=|B_{R_p}(pt)|\,|B_{T_p}(pt)|^s.
$$
Para cada $p$ se permite una probabilidad $\mu_p$ cualquiera en el mismo $U$. Su transformada es $\widehat\mu_p(t)=\sum_{x\in U}\mu_p(x)e(xt)$. Se mantiene la misma probabilidad en todos los ensayos. Solo pedimos
$$
 \left|\sum_{q\in W}\widehat\mu_q(t)\right|\le\sum_{q\in W}\Phi_q(t)
 \tag{2}
$$
cuando $W$ es un intervalo de **exactamente** $r$ etiquetas consecutivas de uno de los órdenes especificados y
$$
 t=h/N_p,\qquad -N_p/2<h\le N_p/2,\quad h\in\mathbb Z,\quad R_p\nmid h,\qquad p\in\mathcal P .
 \tag{3}
$$
En particular son sumas sin pesos de las transformadas, en una sola frecuencia por prueba. Los órdenes se fijan en función de $M,a,b,r$ antes de conocer $U$. No pedimos (2) en todas las partes de tamaño $r$ y no es preciso que el centro $p$ de (3) esté en $W$.

**Resultado.** Se pueden escoger a lo sumo $2\lceil12\ell/\log X_0\rceil$ órdenes de manera que, para todo $U$ que admita esas leyes,
$$
 \min_p u_p(U)\ge1-O(1/\ell).
 \tag{4}
$$
A la inversa, toda unión de clases completas admite esas leyes. En consecuencia el mínimo de $|U|/M$ con (2)–(3) está entre $f(M)-O(1/\ell)$ y $f(M)$. Si $r\le K M^{-\varepsilon}$ con $\varepsilon>0$ fijo, bastan $O_\varepsilon(1)$ órdenes y un cambio en $M',T_p$ permite mejorar el error a $O_\varepsilon(M^{-\varepsilon/16})$. En la franja indicada arriba cabe $r=\lfloor M^{0.417}\rfloor$, por ejemplo.

Para la dirección inmediata, en la clase de representante $c_p$ usemos la ley de
$$
 c_p+p\big(J+\sum_{i=1}^{s}J_i\big)
$$
con índices independientes y uniformes desde cero, de longitudes $R_p$ y $T_p$ respectivamente. El número de posiciones necesarias $R_p+s(T_p-1)$ no excede $K_p$ porque $R_p+sT_p\le (1-1/(2\ell))M/p$. La transformada tiene módulo $\Phi_p$, lo que da (2).

## 3. Dos órdenes por partición

En cada partición usaremos bloques de $3r$ etiquetas, con un posible resto menor. En un bloque nombremos las etiquetas $a_i$, $0\le i<2r$, y $b_i$, $0\le i<r$. En el primer orden concatenemos las tres listas
$$
 (a_i)_{i<r},\quad (b_i)_{i<r},\quad (a_{i+r})_{i<r},
$$
y en el segundo
$$
 (a_{2i})_{i<r},\quad (b_i)_{i<r},\quad (a_{2i+1})_{i<r}.
$$
Se concatenan los bloques completos y después el resto. Sea $E$ el máximo de $\Phi_q(t)$ en un bloque. Al restar dos ventanas consecutivas de $r$ elementos del mismo bloque, (2) da
$$
 |\widehat\mu_u(t)-\widehat\mu_v(t)|\le 2rE
$$
entre etiquetas a distancia $r$ en cualquiera de ambos órdenes. En el grafo de esas comparaciones hay caminos de longitud dos
$$
 b_i\longleftrightarrow a_{2i+j}
 \longleftrightarrow b_{(2i+j)\bmod r},\qquad j=0,1 .
$$
Tras $k=\lceil\log_2 r\rceil$ pasos binarios desde $i$ se alcanzan todos los centros porque los enteros $2^k i+[0,2^k-1]$ representan todos los restos módulo $r$. Cada $a_i$ es adyacente a un centro. Así el diámetro es a lo sumo $2k+2$, también si $r=1$. Por (2) la media en cualquier ventana del bloque tiene módulo a lo sumo $E$. Comparando cada entrada con dicha media,
$$
 |\widehat\mu_p(t)|\le (1+4r(k+1)) E\qquad(p\text{ en el bloque}).
 \tag{5}
$$
Esto evita depender de una permutación elegida después de conocer la fase o la medida.

## 4. Elección simultánea de los bloques

Fijemos una pareja $(p,h)$ de (3). Se tiene $\Phi_p(t)=0$ por el factor de longitud $R_p$. Escribo $H=X_0^{49/100}$, $Y=X_0^{12/25}$ y $\|v\|$ para la distancia a los enteros. La progresión geométrica da
$$
 |B_m(v)|\le\min(1,1/(2m\|v\|))\qquad (\|v\|>0).
$$

**Frecuencias bajas, $|h|\le H$.** Para todo $q$ vale $|qt|\le 2H/K=o(1)$, $N_q/N_p=1+O(1/K)$ y por tanto
$$
 |B_{R_q}(qt)|
 =\frac{|\sin(\pi h N_q/N_p)|}{R_q|\sin(\pi qt)|}
 \ll \frac{|h|/K}{|h|}\ll 1/K.
 \tag{6}
$$
Basta que $p$ esté en un bloque completo.

**Frecuencias altas, $|h|>H$.** Llamo excepcional a $q\ne p$ si $\|qt\|\le qY/M$. Para un excepcional, el entero $j$ más próximo a $qt$ satisface $0<|j|<q$. En efecto $|t|>H/M>Y/M$ y $|t|\le1/2$. Las fracciones $j/q$ son reducidas, distan de $t$ a lo sumo $Y/M$ y están separadas entre sí por al menos $P^{-2}$. Luego el número de estos primos es a lo sumo
$$
 1+2P^2Y/M .
 \tag{7}
$$
Si $q\ne p$ no es excepcional, se tiene $T_q\ge M/(4s q\ell)$ para todo $M$ suficientemente grande y
$$
 |B_{T_q}(qt)|\le 2s\ell/Y\le X_0^{-1/7}.
 \tag{8}
$$
En la última desigualdad se usa $s=O(\ell/\log X_0)$, $\ell^2\le X_0^{1/3}$ y $12/25-1/3=11/75>1/7$. Separar las dos potencias $49/100$ y $12/25$ permite conservar (8) incluso cuando $X_0$ es solo una potencia del logaritmo. Se sigue $\Phi_q(t)\le M^{-4}$. Ahora pedimos que $p$ esté en un bloque completo sin excepcionales.

**Una misma elección para todas las parejas.** Permutemos uniformemente $\mathcal P$, formemos bloques de $3r$ a partir del primer puesto y dejemos fuera el resto. Para la pareja fijada, la probabilidad de fracaso es como máximo
$$
 \frac{3r}{|\mathcal P|}+
 \frac{3r}{|\mathcal P|-1}(1+2P^2Y/M)
 \ll \frac{r\ell}{P}+\frac{\ell Y}{X_0}
 \le X_0^{-1/4}
 \tag{9}
$$
para $M$ suficientemente grande, absorbiendo la constante de la cota intermedia en el último paso. En efecto $r/P=M^{1-2b}/X_0\le 1/X_0$ y $1/6+12/25-1<-1/4$. La primera cota de (9) usa solo la probabilidad de que $p$ caiga en el resto y una unión sobre los compañeros prohibidos. Como $|\mathcal P|/r\to\infty$ se pueden usar los bloques anteriores. Con $\lceil12\ell/\log X_0\rceil$ permutaciones independientes la probabilidad de que todas fallen en esa pareja es a lo sumo $M^{-3}$. Hay a lo sumo $M|\mathcal P|<M^2$ parejas. Existe por tanto una elección en la que para **cada** pareja se dispone de un bloque adecuado. Los dos órdenes se forman dentro de cada bloque como en el §3. La colección de órdenes es la misma para todas las parejas.

## 5. Reconstrucción

Fijado $p$, para cada $h$ usamos el bloque adecuado ya elegido. Por (5)–(8) se obtiene
$$
 \sum_{h\bmod N_p:\ R_p\nmid h}|\widehat\mu_p(h/N_p)|^2
 \ll H\left(\frac{r\ell}{K}\right)^2+
         M(r\ell M^{-4})^2
 \ll \ell^2 X_0^{-3/2}+M^{-4}\ll\ell^{-7}.
 \tag{10}
$$
En la segunda desigualdad bastan $H\le X_0^{1/2}$ y $r\le K\le\sqrt M$.

Sea $\nu$ la imagen de $\mu_p$ en $\mathbb Z/N_p\mathbb Z$ y sea $\bar\nu$ la media de sus $R_p$ traslaciones por múltiplos de $p$. La transformada de $\bar\nu$ coincide con la de $\nu$ para $R_p\mid h$ y se anula en los restantes índices. Con nuestra convención de Fourier, Parseval y Cauchy dan
$$
 \|\nu-\bar\nu\|_1
 \le\sqrt{N_p}\|\nu-\bar\nu\|_2
 =\left(\sum_{R_p\nmid h}|\widehat\mu_p(h/N_p)|^2\right)^{1/2}
 \ll\ell^{-7/2}.
$$
Sea $m_c$ la masa de cada resto $c$ módulo $p$ y $n_c$ el número de puntos de ese resto en el soporte de $\nu$. Entonces $\bar\nu$ da masa $m_c/R_p$ a cada punto, de donde
$$
 \sum_{c=1}^p m_c(1-n_c/R_p)\le\|\nu-\bar\nu\|_1.
 \tag{11}
$$
Hay un resto de masa positiva con $n_c\ge (1-O(\ell^{-7/2}))R_p$. La reducción de $U$ módulo $N_p$ no aumenta el número de sus puntos en un resto de $p$. Se obtiene (4) porque $|I_{p,c}|\le K_p+1$ y $R_p/(K_p+1)=1-O(1/\ell)$. Completar la clase elegida para cada $p$ cuesta a lo sumo
$$
 O(1/\ell)\sum_p(K_p+1)=O(M/\ell)
$$
puntos, incluso contando por separado los añadidos repetidos.

**Margen de una potencia.** Si $X_0\ge M^\varepsilon$, reemplacemos $1/\ell$ en $M'$ y el factor $1/\ell$ en $T_p$ por $M^{-\varepsilon/16}$. Así $T_p=\lfloor M^{1-\varepsilon/16}/(2s p)\rfloor$. La cabida de los índices y (6) siguen siendo válidas. En (8) se usa $2s M^{\varepsilon/16}/Y\le X_0^{-1/7}$, pues $s=O_\varepsilon(1)$ y $12/25-1/16>1/7$. (7) y (9) no cambian. El coste de (10) tras extraer la raíz es $O(\ell X_0^{-3/4}+M^{-2})=O_\varepsilon(M^{-\varepsilon/16})$. Esta es también una cota para $1-R_p/(K_p+1)$, que da el resultado anunciado.

## 6. Una sola suma por frecuencia baja

Se puede conservar el límite inferior del mínimo pidiendo menos controles si se acepta la recuperación en media. Mantengamos (2) solo para $|h|>H$ en (3), con exactamente los mismos órdenes. Para las frecuencias bajas solo exigimos
$$
 \left|\sum_p\frac1p\widehat\mu_p(h/M')\right|
 \le\sum_p\frac1p\Phi_p(h/M'),\qquad 0<|h|\le H,\quad h\in\mathbb Z .
 \tag{12}
$$
La ley de §2 sigue pasando todos los controles. Voy a demostrar
$$
 \sum_p(1-u_p(U))/p\ll 1/\ell .
 \tag{13}
$$

Para cada $p$ vuelvo a escribir $\nu_p,\bar\nu_p$ para las leyes del §5. En el representante entero $y$ de un resto módulo $N_p$, la inversión de Fourier da
$$
 \nu_p(y)-\bar\nu_p(y)
  = \frac1{N_p}\sum_{0<|h|\le H}\widehat\mu_p(h/N_p)e(-hy/N_p)+E_p(y).
$$
Aquí $H<R_p$ para todo $p$ si $M$ es grande. Por la parte de frecuencias altas de (10), $\sum_{y\bmod N_p}|E_p(y)|\ll M^{-2}$. Para $1\le y\le M$ se tiene
$$
 \frac{\widehat\mu_p(h/N_p)e(-hy/N_p)}{N_p}
 =
 \frac{\widehat\mu_p(h/M')e(-hy/M')}{M'}+
 O\left(\frac{1+|h|}{MK}\right).
$$
En efecto $|M'-N_p|\le P$ y $|x-y|\le M$ para cada $x$ en el soporte de la ley. Como en (6), $\Phi_p(h/M')\ll1/K$. Al sumar con peso $1/p$, (12) da por tanto
$$
 \sum_{y\in I}\left|\sum_p\frac{\nu_p(y)-\bar\nu_p(y)}p\right|
 \ll H^2/K+M^{-2}\ll K^{-1/50}.
 \tag{14}
$$
Para el resto se usó que cada residuo módulo $N_p$ aparece a lo sumo dos veces en $I$. En el último paso basta $X_0\le K$.

Pongo $N_*=\min_p N_p$ y $I_*=\{y\in I:M-N_*<y\le N_*\}$. Para $y\in I_*\setminus U$ ninguna $\nu_p(y)$ tiene masa. Aquí todos los términos de la suma interior de (14) tienen el mismo signo, de modo que
$$
 \sum_p\frac1p\sum_{y\in I_*\setminus U}\bar\nu_p(y)\ll K^{-1/50}.
$$
Sea $m_{p,c}$ la masa de $\mu_p$ en la clase $c$. En todo $I$ las clases tienen por lo menos $K_p(1-u_p(U))$ huecos. Fuera de $I_*$ se pierden por clase a lo sumo $2(M-N_*)/p+2$. Como $\bar\nu_p(y)=m_{p,c}/R_p$ en esa clase y $\sum_c m_{p,c}=1$, la suma de $\bar\nu_p$ sobre los huecos interiores es al menos
$$
 \frac{K_p}{R_p}(1-u_p(U))-\frac{2(M-N_*)/p+2}{R_p}
 \ge 1-u_p(U)-O(1/\ell).
$$
Esto prueba (13). Al completar una clase por primo se añaden a lo sumo $O(M/\ell)$ sitios como antes. Para el cambio del §5 con una potencia en $M'$ sale un error $O_\varepsilon(M^{-\varepsilon/16}+K^{-1/50})$ en (13). La estimación no da la conclusión simultánea (4) en esta variante.

El papel de la malla común es reunir los términos de frecuencia baja antes de estimar su módulo. La positividad se utiliza en el conjunto de huecos interiores. Si se tomaran valores absolutos por primo en (14) no se podría aplicar (12).

## 7. El obstáculo para las diferencias positivas es real

La existencia de una relación de altura uno para (1) puede ser muy poco restrictiva, aun pidiendo un soporte casi completo y varias diferencias a la vez. A continuación doy clases de **unión grande** con todas esas propiedades. No incluyo el orden cero en la cancelación.

### 7.1. Enunciado

Sean $\eta=1/\ell$, $1\le D\le\tfrac14\log_2\ell$ entero y $\chi$ una coloración prefijada de los primos de la franja en a lo sumo $\ell^C$ colores, con $C$ fijo. Existen representantes $c_p$, longitudes $L_p=|I_{p,c_p}|$ y polinomios $A_p\in\mathbb Z[Y]$ de grado menor que $L_p-D$ con las propiedades siguientes.

* Cada $A_p$ es cero o una suma de monomios consecutivos con coeficientes todos iguales a $1$ o todos iguales a $-1$. Entre las $\sum_p(L_p-D)$ posiciones de los polinomios hay $o(M)$ ceros en total.
* Para **cada** color $c$ y para $1\le d\le D$ se cumple con los mismos $A_p$
$$
 \sum_{p:\chi(p)=c} X^{c_p}(1-X^p)^d A_p(X^p)=0.
 \tag{15}
$$
* La unión de las clases tiene al menos $(1-a/b-o(1))M$ sitios.

Pueden tomarse como colores las partes de un refinamiento común de varias particiones. La elección de las clases se hace **después** de conocer la coloración. El resultado no garantiza que esas clases funcionen contra todas las particiones posibles.

### 7.2. Cubos en los primos de una ventana

Divido la franja en $O(\ell^2)$ intervalos multiplicativos $[Q,(1+\eta)Q)$, recortados donde corresponda. En uno de ellos fijo un color. Pongo $m=2D$ y $N=4\lceil Q\rceil$. Si el conjunto $S$ de primos de ese color que queda sin usar tiene tamaño al menos $Q\ell^{-C-6}$, contiene un cubo
$$
 p_\omega=p_0+\sum_{j=1}^m \omega_j h_j,\qquad
 \omega\in\{0,1\}^m,\qquad h_j>0,
 \tag{16}
$$
con todos los $2^m$ valores distintos.

En efecto, sea $\delta=|S|/N$ en $\mathbb Z/N\mathbb Z$. La proporción de las $(m+1)$-tuplas $(x,h_1,\ldots,h_m)$ con todos los vértices en $S$ es al menos $\delta^{2^m}$. Para pasar de dimensión $j$ a $j+1$, fijadas las primeras $j$ direcciones, los orígenes $x$ y $x+h_{j+1}$ son independientes y uniformes al promediar en $x,h_{j+1}$. La nueva media es por tanto la media de los cuadrados de la proporción de orígenes buenos. Se concluye por Cauchy e inducción desde dimensión cero.

Dos vértices distintos del cubo abstracto tienen el mismo valor con probabilidad $1/N$, pues su diferencia contiene alguna dirección con coeficiente $\pm1$. El coste total de las coincidencias es a lo sumo $4^m/N$. Como $2^m\le\sqrt\ell$, se tiene
$$
 \delta^{2^m}\ge\exp(-O_C(\sqrt\ell\log\ell))>4^m/N
$$
para $M$ suficientemente grande, uniformemente en $Q$. Queda un cubo sin colisiones. Todos sus valores como enteros están en un intervalo de longitud $\eta Q<N/2$. Los incrementos de aristas paralelas, congruentes módulo $N$, coinciden como enteros. Al invertir las coordenadas de incremento negativo se obtiene (16) y $\sum_j h_j\le\eta Q$.

Extraigo cubos disjuntos hasta que el conjunto residual sea menor que $Q\ell^{-C-6}$, por cada color e intervalo. La masa recíproca sin usar es $O(\ell^2\ell^C\ell^{-C-6})=O(\ell^{-4})$. No se necesita un teorema sobre primos en intervalos cortos.

### 7.3. Cancelación en los extremos

Para un cubo de la ventana $Q$ pongo $k=\lfloor(1-8\eta)M/Q\rfloor$. Enumero como $b_1,\ldots,b_{2D}$ los enteros
$$
 0,\ldots,D-1,\qquad k,\ldots,k+D-1 .
$$
Elijo un entero $t$ de $[2\eta M,3\eta M]$ para ese cubo, y para $p=p_\omega$ fijo
$$
 x_\omega=t-\sum_{j=1}^{2D} b_j\omega_j h_j,\qquad
 c_p\equiv x_\omega\bmod p,\qquad 1\le c_p\le p .
$$
Se cumple $x_\omega\ge\eta M$ y $x_\omega+(k+D-1)p\le M$ cuando $M$ es grande. Basta usar $k+D\le (1-7\eta)M/Q$, $\sum h_j\le\eta Q$ y $p\le (1+\eta)Q$. Escribo
$$
 A_p(Y)=(-1)^{|\omega|} Y^{(x_\omega-c_p)/p}
                   \sum_{i=0}^{k-1}Y^i .
$$
La cabida da $\deg A_p\le L_p-D-1$. Para los primos restantes tomo $c_p=1$ y $A_p=0$. En cada fila usada se tiene $k\ge (1-8\eta)M/p-1$. Por las estimaciones del §1 y la masa residual, el total de coeficientes nulos es $o(M)$.

Para $d\ge1$ la contribución de un vértice a (15) es
$$
 (-1)^{|\omega|} X^{x_\omega}(1-X^{kp_\omega})(1-X^{p_\omega})^{d-1}.
$$
Cada extremo que aparece al desarrollar tiene exponente $x_\omega+b_jp_\omega$ para algún $j$. El coeficiente binomial con su signo, antes de multiplicar por $(-1)^{|\omega|}$, es independiente de $\omega$. El exponente es independiente del bit $\omega_j$. Al cambiar ese bit se cancela el término. Esto vale en cada cubo por separado y para cada orden $1\le d\le D$. Es la razón por la que basta un número de direcciones doble del número de órdenes.

### 7.4. Tamaño de la unión

Elijo ahora los valores de $t$ independientemente entre cubos y uniformemente en el intervalo indicado. Escribo $L$ para el número de opciones de $t$, de orden $\eta M$. Para cada sitio fijo $y\in I$, el requisito $y\equiv x_\omega\bmod p_\omega$ tiene probabilidad $1/p_\omega+O(1/L)$. Las condiciones de dos etiquetas de un mismo cubo prescriben un solo valor de $t$ módulo su producto. Como este es mayor que $M$, la probabilidad conjunta es a lo sumo $1/L$.

Sea $\pi_{\mathcal C}(y)$ la probabilidad de que el cubo $\mathcal C$ alcance $y$. Por inclusión y exclusión hasta las parejas,
$$
 \sum_{\mathcal C}\pi_{\mathcal C}(y)
 \ge \sum_{p\ \mathrm{usado}}1/p-
 O\left(\frac{2^{2D}|\mathcal P|}{L}\right)
 =\log(b/a)-o(1).
$$
El error tiende a cero porque $b<1$. Por independencia entre cubos la probabilidad de no alcanzar $y$ con ninguna de sus filas es a lo sumo $\exp(-\sum_{\mathcal C}\pi_{\mathcal C}(y))\le a/b+o(1)$, uniformemente en $y$. Al sumar en $y$ existe una elección que da el tercer punto de §7.1. No se pierde ninguna cancelación de §7.3 al elegir las traslaciones.

La construcción impide refutar la hipótesis escasa por el mero hecho de obtener (15) con esas condiciones. Bajo la hipótesis escasa la cuenta de §1 produciría muchísimas relaciones para listas fijas de órdenes. La presente construcción no garantiza ese número de relaciones independientes. Tampoco produce una unión de densidad decreciente ni una objeción al criterio de [B-356](../umbral_general_lean/alcance.md).

## 8. Lo que cuesta el intento con puntos medios

El lema 2.1 de [Chen y Korsky](https://arxiv.org/abs/2607.26450v2) propone estudiar caminos de tres aristas mediante el punto medio de dos visitas de igual paridad en una misma progresión. Explicito qué ocurre al cambiar la cuenta por una suma con signos para retener solo las parejas de una misma fila.

Dentro de una franja $Q/2<p\le Q$ de $\mathcal P$, sea $m$ el número de etiquetas. Tomo en cada clase una progresión de longitud par $L\asymp M/Q$. Para $p$ fijo y $q\ne p$ llámese $b_{p,q}(c)$ el número de términos de la progresión de $q$ en el resto $c$ de $p$. Como $L<p$, los valores son cero o uno y $\sum_c b_{p,q}(c)^2=L$. Si $\epsilon_q$ son signos independientes y equilibrados, para $B_p(c)=\sum_{q\ne p}\epsilon_q b_{p,q}(c)$ se tiene
$$
 \mathbb E\sum_{p,c}B_p(c) B_p(2c-c_p)
   =\sum_{p\ne q,c}b_{p,q}(c)b_{p,q}(2c-c_p).
$$
Una pareja $x,w$ de la clase de $q$ que cumple $2x-w\equiv c_p\bmod p$ aporta al lado derecho. En particular, si $p$ y $q$ se encuentran en $y$ de las progresiones elegidas, se puede tomar cada $w\ne y$ de la progresión de $q$ de igual paridad de índice que $y$, con $x=(y+w)/2$. Se obtienen $L/2-1$ contribuciones por encuentro ordenado.

Como $c\mapsto 2c-c_p$ permuta los restos para cada primo impar, la cota superior por Cauchy es
$$
 \mathbb E\sum_{p,c}|B_p(c)|^2=m(m-1)L.
$$
Esta cuenta ya permite **todas** las parejas de etiquetas como encuentros. En particular cancelando los términos cruzados entre etiquetas distintas todavía queda la norma de las $m(m-1)$ filas, sin ganancia respecto de esa cota trivial. En la franja diádica $m/L\to\infty$ para $a>1/2$. Haría falta controlar el sumando con argumento $2c-c_p$ a una escala menor sin reemplazarlo por la norma completa. La cuenta no excluye una mejora usando la posición de los sitios.

## 9. Verificación y límites

Leí en la reserva el estado, el protocolo, las siete fuentes de la ficha y los antecedentes citados en ellas que uso directamente. Rehice los controles de B-356, B-357, B-364, B-360, B-362 y B-365 tanto en ejecución normal como con optimización y en sus modos de falsación. Coincidieron las salidas y los códigos 0 y 10. En la copia común cotejé las hojas de los pares y el cambio del procedimiento. El diario y el archivo de intentos se consultaron en las entradas pertinentes, no exhaustivamente. El artículo externo solo interviene como origen del ensayo de §8. Los §§1–7 son autocontenidos salvo la distribución de los primos y la aplicación a Erdős del §1.

El [control de autor](verificar.py) usa aritmética exacta en los puntos siguientes.

1. Construye el grafo de las diferencias de ventanas para 41 longitudes, incluidas las potencias de dos y sus vecinos, y calcula el diámetro por todos los orígenes. Repetir el primer orden puede desconectarlo.
2. Contrasta los arcos excepcionales con fracciones reducidas en una malla pequeña y los márgenes de exponentes en (8)–(10) y (14). El exponente $1/3$ en $Y$ no alcanza para (8) en todo el rango de $r$. El intervalo entre $12/25$ y $49/100$ en el §4 evita esa pérdida.
3. Cuenta directamente las sumas de tres índices, pliega los átomos en el grupo de tamaño $pR_p$, calcula la proyección en cada clase y coteja Parseval con la suma de caracteres por parejas de átomos. Una masa añadida en otra clase activa energía fuera de la proyección. Verifica también la precaución de los extremos del §6.
4. Usa el cubo de 16 primos de origen $1009361$ e incrementos $2310,1050,1020,6042$. En $[1,200000000]$ desarrolla (15) término a término con $k=162$, $t=9000000$. Son no nulos 2592 de los 3118 coeficientes posibles. Se cancelan exactamente los órdenes 1 y 2, pero el orden cero no se cancela. Se verifica la cabida directamente. No se presupone que los umbrales asintóticos del §7 en función de $\log\log M$ sean efectivos a ese tamaño.

Los ensayos comprueban identidades y fallos concretos. Los mínimos y límites del informe son resultados escritos de autor, a la espera de lectura independiente. No hay formalización de estos resultados en Lean. En los §§2–6 falta excluir que las probabilidades satisfagan todos los ensayos concentrándose a la vez en pocos sitios. En §7 falta investigar el régimen en que el **número** de relaciones tenga logaritmo de orden $M$. Mi siguiente ensayo toma las parejas de franjas en las que los encuentros son obligatorios por el teorema chino del resto y compara cuántas de esas parejas pueden contribuir a los mismos ciclos de cuatro visitas. No se ha logrado la pérdida de proporción fija necesaria para mejorar la cota general.
