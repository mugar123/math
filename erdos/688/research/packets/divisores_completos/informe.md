# B-374 · El exponente completo para los productos y un perfil para primos prefijados

Producción de Codex, lote 291 de 28 de diciembre de 2026 UTC. Base c6298c4704087d152ac78a4b8bb8cd63e73fc3c3, copia b392f174c92cc755aa28d773cf6b69276e5d7e43, rama r20/divisores_completos, versiones de estado, prioridad y catálogo 170/15/356. Prueba escrita de autor para revisión independiente. El punto de partida es la condición sobre las franjas de B-356. Pruebo aquí los pasos que se parecen a [B-372](../cocientes_sin_excepciones/informe.md), pendiente de revisión al empezar.

## 1. Dos condiciones necesarias

Sea $P_M=\prod_{p\le M}p$, con $p$ primo, y pongamos para enteros $z\ge0$
$$
 b_z(d)=\frac{d\log M}{M}\#\{1\le x\le M:d\mid x+z,\quad
                               \gcd((x+z)/d,P_M)=1\}.
$$
Es la normalización de [B-368](../cocientes_simultaneos/alcance.md), siempre con $\log M$ aunque el intervalo de cocientes sea más corto. Escribimos $\Omega(d)$ para el número de factores primos **con multiplicidad**, con $\Omega(1)=0$.

**Teorema.** Si $\limsup_n\varepsilon_n=1/e$, para cada $J\ge1$ fijo hay intervalos $z+[1,M]$ de longitud $M\to\infty$ con las dos propiedades siguientes a la vez.

* Para **todo** $d\le M^{3/20}$ con $\Omega(d)\le J$ vale $b_z(d)>1.16125$.
* Para **todo** primo $p$ con $M^{0.08}\le p\le2M^{0.08}$ vale $b_z(p)>1.203$.

El primer punto incluye, por ejemplo, todos los semiprimos, cuadrados de primos incluidos, hasta el mismo límite que para los primos en B-372. No se toma un exponente menor al aumentar $J$. En el segundo se permite sustituir la banda indicada por cualquier conjunto de primos de suma recíproca tendente a cero en $[M^{0.08},M^{0.09}]$. Ambos puntos siguen de una afirmación que describe **los valores** de muchos $b_z(d)$, no solo un mínimo.

Un criterio suficiente para bajar de $1/e$ es que para algún $J$ fijo en cada intervalo suficientemente largo haya un solo fallo de uno de los dos requisitos. No se prueba la existencia de tal fallo. Los niveles numéricos de los dos requisitos se refieren a denominadores de tamaños diferentes y no deben compararse como si se normalizara en ambos por el logaritmo de la longitud del intervalo de los cocientes.

## 2. Un perfil que se puede prescribir

Tomemos
$$
 a=0.582,\qquad c=(1-a)/(8/3)=0.15675,\qquad s=3/20,\qquad
 Y=M^c,\qquad Z=M^a,\qquad L=\log M .
$$
En las fórmulas que siguen $p$ recorre los primos. Sean $0\le v\le0.151$ y
$$
 \begin{split}
 j(v)&=\sum_{k=0}^6\frac{(-1)^k}{k!}
     \int_{\substack{c\le t_i\le a\\\sum t_i\le 1-v}}
                         \prod_{i=1}^k\frac{dt_i}{t_i},\\
 \Lambda(v)&=\frac{e^{-\gamma_{\rm E}}}{c}j(v).
 \end{split}                                                       \tag{1}
$$
La integral vacía vale uno. Ambas funciones son Lipschitz, como se ve dejando la última variable en un intervalo de longitud a lo sumo la variación de $v$ en cada sumando no constante. La constante $\gamma_{\rm E}$ es la de Euler.

La hipótesis aritmética que usaré es que existe una sucesión de longitudes y, en cada una, una clase por primo de $(Z,M]$ cuya unión $U$ en $[1,M]$ cumple $|U|=o(M)$. No supongo ninguna velocidad. La hipótesis se sigue de $\limsup_n\varepsilon_n=1/e$ por [B-356](../umbral_general_lean/alcance.md) dado que $0.582>1/(e-1)$.

Sea ahora $\mathcal B=\mathcal B_M$ cualquier conjunto prefijado de primos en $((\log M)^8,Y]$ con $\sum_{p\in\mathcal B}1/p=o(1)$. Hay otro conjunto $\mathcal E$ de primos en ese intervalo, que depende solo de $M$ y satisface
$$
                     |\mathcal E|=M^{o(1)}\ \text{como cota superior},
              \qquad \sum_{p\in\mathcal E}1/p=o(1).
$$
Pongamos $\mathcal H=\mathcal B\cup\mathcal E$ y $d_{\mathcal H}=\prod_{p\in\mathcal H}p^{v_p(d)}$. Afirmo que, para cada entero $J\ge1$ fijo, se pueden elegir traslados $z$ con las clases altas prescritas $-z\bmod p$ y
$$
       \boxed{\quad \max_{\substack{d\le M^s\\\Omega(d)\le J}}
        \left| b_z(d)-\Lambda\left(\frac{\log d_{\mathcal H}}L\right)\right|
                    \longrightarrow0 .\quad}                       \tag{2}
$$
El conjunto adicional $\mathcal E$ sirve para concentrar en un centro natural los primos de ciertos conductores. En particular, el perfil puede cambiar en múltiplos de esos primos. El mínimo uniforme que resulta de (2) no tiene esa salvedad.

### Resumen de la prueba

1. Imponemos en la franja intermedia $(Y,Z]$ un mismo centro con $x+h\in(M,3M]$. Los caracteres con suma larga excepcionalmente grande se gestionan fijando ese mismo centro en los primos de $\mathcal E$. Los de $\mathcal B$ reciben el centro por elección.
2. En las progresiones módulo $q$ que se necesitan, si $g$ es la parte común del resto de $x+h$ y $q$, la densidad de supervivencia en la franja intermedia es $j(\log g/L)+o(1)$. Esta estimación se prueba en §§3–4 con un error que admite la criba del §5.
3. Los primos restantes hasta $Y$ se sortean. La criba hasta $(\log M)^8$ se controla por inclusión y exclusión. Las elecciones posteriores se concentran simultáneamente.
4. Se resta la unión $U$ en una estimación separada que admite densidad decreciente sin tasa. El azar en $h$ conserva la uniformidad necesaria para los productos de primos fijados.
5. En §9 se certifica que $\Lambda(v)>1.16125$ en todo $[0,0.15]$ y $\Lambda(v)>1.203$ en $[0.08,0.09]$.

## 3. Qué conductores hay que apartar

En lo que sigue basta tomar $M$ suficientemente grande en función de $J$. Definimos
$$
 \ell=\log L,\quad \eta=\ell^{-12},\quad K=L^8,\quad
 W=\exp(\ell^{30}),\quad Q=M^{0.151}.
$$
Se tendrá $K<W<Y$. Fijamos como excepcionales los caracteres de Dirichlet primitivos no principales $\chi$ de conductor $r\le Q$ para los que
$$
     \left|\sum_{n\le T}\chi(n)\right|>T L^{-100}
              \quad\text{para algún }M^{\eta/2}\le T\le 4M.         \tag{3}
$$
Hay a lo sumo $\exp(O(\ell^{25}))$ caracteres excepcionales. En efecto, sea $b=\lceil2/\eta\rceil$. Podemos restringir $T$ a una malla geométrica de razón $1+L^{-102}$ en $[M^{\eta/2},5M]$, con umbral $\tfrac12 T L^{-100}$, pues los términos tienen módulo a lo sumo uno. Hay $O(L^{103})$ ensayos. Para cada uno elevamos la suma a $b$, obteniendo coeficientes $c_m$ en $m\le X=T^b$ que cuentan productos ordenados de $b$ enteros hasta $T$. La gran criba da
$$
 \sum_{r\le Q}\sum_{\chi\bmod r}^{*}\left|\sum_{m\le X}c_m\chi(m)\right|^2
       \ll X\sum_{m\le X}c_m^2\le X^2(1+\log X)^{b^2-1}\cdot O(1).   \tag{4}
$$
La estrella representa caracteres primitivos y $Q^2<X$. Para la primera desigualdad se puede aplicar la identidad de la suma de Gauss de un carácter primitivo, de módulo $\sqrt r$, y luego ortogonalidad sobre los caracteres módulo $r$. En el lado derecho aparecen las sumas aditivas en fracciones reducidas $h/r$ con peso $\varphi(r)/r\le1$. En cada arco de longitud $1/X$ alrededor de una de esas fracciones se acota el cuadrado del módulo del polinomio trigonométrico por su media más la integral del valor absoluto de la derivada de dicho cuadrado. Estos arcos son disjuntos, así que Parseval y Cauchy dan el factor $(1+4\pi)X$, como en [B-368, §4](../cocientes_simultaneos/informe.md).

Para la segunda desigualdad usamos $c_m^2\le\tau_b(m)^2\le\tau_{b^2}(m)$, donde $\tau_i$ cuenta productos ordenados sin límite en los factores. En cada primo dos repartos de su exponente entre $b$ casillas son sumas por filas y columnas de alguna matriz entera no negativa de orden $b$. Distintas parejas de repartos dan matrices distintas. Sumando $\tau_{b^2}$ hasta $X$ y estimando el último factor por la longitud queda $X(1+\log X)^{b^2-1}$. Dividimos (4) por $X^2(2L^{100})^{-2b}$ y sumamos sobre la malla. Esto prueba la cota, pues $b=O(\ell^{12})$ y $\log(1+\log X)=O(\ell)$.

Cada conductor excepcional supera $M^{\eta/3}$ porque una suma inicial de un carácter no principal tiene módulo a lo sumo su periodo. Definimos $\mathcal E$ como el conjunto de todos los primos en $(W,Y]$ que dividen alguno de estos conductores. Por (4),
$$
     |\mathcal E|\le L\exp(O(\ell^{25})),\qquad
             \sum_{p\in\mathcal E}1/p\le|\mathcal E|/W=o(1).         \tag{5}
$$
No se requiere que cada conductor de (3) tenga tal factor. Solo necesitamos la siguiente consecuencia.

**Módulos permitidos.** Sea $q'\le Q$ con todos los factores primos hasta $Y$, ninguno de $\mathcal E$, y
$$
                          \Omega(q')\le J+4\ell^2 .
$$
Ningún conductor no principal que divida a $q'$ es excepcional. En caso contrario todos sus primos serían $\le W$ y el conductor sería a lo sumo $W^{J+4\ell^2}<M^{\eta/3}$. Para todo carácter no principal $\psi$ módulo $q'$ tenemos
$$
               \left|\sum_{n\le T}\psi(n)\right|\ll T L^{-99}
                          \qquad(M^\eta\le T\le4M).                \tag{6}
$$
En efecto, si $\psi$ procede del carácter primitivo $\chi$ módulo $r$, se impone la coprimalidad adicional por inclusión y exclusión sobre $d\mid q'$ con $(d,r)=1$. Para $d\le M^{\eta/2}$ basta (3) con signo opuesto y $\sum_{d\mid q'}1/d\ll\ell$ por Mertens. Para $d>M^{\eta/2}$ basta la cota trivial de la suma de $\chi$, ya que $2^{J+4\ell^2}M^{-\eta/2}=o(L^{-100})$. Aquí y abajo $q'/\varphi(q')\ll\ell$ para $q'\le Q$, incluyendo $q'=1$. Basta aplicar Mertens hasta $L$ y usar $\log q'/\log L$ como cota para el número de factores mayores.

En particular no se presupone que los primos se repartan uniformemente en todas las clases de todos esos módulos. La estimación que usaremos en (6) es para la suma sobre **enteros consecutivos**.

## 4. Una estimación uniforme antes de cribar los primos pequeños

Sean $M\le h<2M$ entero, $f(m)=1_{\gcd(m,\prod_{Y<p\le Z}p)=1}$ y
$$
     q\le Q,\quad g=(r,q),\quad v=\log g/L,\quad q'=q/g,\quad N=M/g .
$$
Si todos los factores primos de $q$ son a lo sumo $Y$ y $q'$ es un módulo permitido del §3, entonces para **todo** $r\bmod q$ que dé esos parámetros,
$$
      \frac qM\sum_{\substack{h<m\le h+M\\m\equiv r\bmod q}} f(m)
                 =j(v)+O_J(\ell^{-10}).                             \tag{7}
$$
En efecto $f(gn)=f(n)$. Tras dividir por $g$ trabajamos con $n$ en $(h/g,(h+M)/g]\subseteq(N,3N]$ y $n\equiv r/g\bmod q'$ con resto invertible. El factor que multiplica la suma es $q'/N$.

### 4.1. Una mayoración para los términos con cofactor muy pequeño

Para $V\ge Y/3$ y cualquier clase invertible módulo $q'$ el número de primos de esa clase entre $\max(Y,V)$ y $3V$ es
$$
                              \ll V/(\varphi(q')L).
$$
Al escribir los números de la clase como $r_0+q'u$, los índices $u$ pertenecen a un intervalo de longitud $\ll V/q'$. Para cada primo $p\le H=M^{0.001}$ que no divida a $q'$, omiten el resto que anula $r_0+q'u$ módulo $p$, pues los primos contados superan $H$. Sea $B$ el conjunto de estos índices y $S(\theta)=\sum_{u\in B}e^{2\pi i u\theta}$. Para todo entero libre de cuadrados $d\le H$ coprimo con $q'$, sea $u_0$ el resto que recoge las prohibiciones en los primos de $d$. La suma de Ramanujan de orden $d$ en $u-u_0$ vale $\mu(d)$ para todo $u\in B$. Sumando y aplicando Cauchy,
$$
     \sum_{b\bmod d}^{*}|S(b/d)|^2\ge |B|^2/\varphi(d).
$$
La estrella representa aquí residuos invertibles. Los denominadores $d$ cumplen $H^2\ll V/q'$ con ahorro de potencia porque $0.002<c-0.151$. La gran criba aditiva de §3, trasladando los índices al origen, da un total $\ll(V/q')|B|$. Por otro lado
$$
 \sum_{\substack{d\le H\\(d,q')=1}}\frac{\mu^2(d)}{\varphi(d)}
     \ \ge\ \frac{\varphi(q')}{q'}\sum_{n\le H}\frac1n .
$$
En la suma armónica se pueden separar primero todos los factores de $q'$ y después agrupar lo restante por su radical, extendiendo las potencias a infinito. Resulta la desigualdad y de aquí la mayoración anunciada.

### 4.2. Productos ordenados

Desarrollamos $f(n)$ por inclusión y exclusión, con enteros
$$
                 n=t p_1\cdots p_k,\qquad Y<p_i\le Z .
$$
Los términos de orden $k$ se toman con factor $(-1)^k/k!$. Basta $k\le6$ porque $Y^7>3M$. Se pueden incluir repeticiones de primos con coste normalizado $O(q'/Y)$, pues cada $n\le3N$ admite un número acotado de representaciones y los $n$ con un factor cuadrado de primo mayor que $Y$ son $O(N/Y)$. Para $k=0,1$ contamos directamente los posibles $t$, dado el primo cuando $k=1$. Como $(p_i,q')=1$, el coste normalizado de los redondeos es $O((1+Z)q'/N)=o(L^{-20})$.

Para $k\ge2$ podemos descartar $t\le M^\eta$ con coste normalizado $O(\eta\ell)$. Dado $t,p_2,\ldots,p_k$, si el producto de esos factores no es invertible módulo $q'$ no hay contribución. En otro caso el primo $p_1$ debe pertenecer a una clase invertible en $(V,3V]$, con $V=N/(t p_2\cdots p_k)$ y $V\ge Y/3$ si el tramo contribuye. Por §4.1 el coste es a lo sumo una constante por
$$
 \frac{q'}{\varphi(q')L}
       \sum_{t\le M^\eta}\frac1t
       \left(\sum_{Y<p\le Z}\frac1p\right)^{k-1} \ll \eta\ell .
$$
La misma cota sirve si se promedia sobre las clases invertibles.

### 4.3. El cofactor en las cajas restantes

Para $k\ge2$ y $t>M^\eta$ dividimos cada variable en intervalos semiabiertos de razón $1+L^{-4}$, recortados a los límites respectivos. Al excluir las cajas que cruzan los dos extremos del intervalo del producto, se pierden solo valores $n$ en dos bandas de longitud $O(N L^{-4})$. Cada entero tiene multiplicidad acotada. El coste normalizado en la clase dada y en la media sobre las invertibles es $O(L^{-4}+q'/N)$. Hay $O(L^{35})$ cajas.

En una de las cajas interiores sean $T,P_1,\ldots,P_k$ los extremos superiores, de modo que $T P_1\cdots P_k\le 3N$. Comparar el recuento en la clase dada con la media sobre las clases invertibles equivale a retener solo los caracteres no principales al aplicar ortogonalidad. Para $t$ usamos (6) en ambos extremos. Para los dos primeros primos, si $A_i(\psi)$ es la suma de $\psi$ sobre los primos de la caja en la coordenada $i$, tenemos
$$
      \sum_{\psi\bmod q'}|A_i(\psi)|^2
       \le\varphi(q')P_i(1+P_i/q')\le 2P_i^2 ,
$$
porque $P_i\ge Y>q'$. Para los demás usamos $|A_i(\psi)|\le P_i$. Cauchy da independientemente del resto un error por caja
$$
 \ll\frac{L^{-99}}{\varphi(q')}T\prod_i P_i
 \ll\frac{N L^{-99}}{\varphi(q')}.
$$
El coste normalizado total es $O(\ell L^{-64})$. Si $q'=1$ la comparación es exacta.

### 4.4. Cálculo de la media

Para cada $k$ se puede reponer $t\le M^\eta$ en la media con el error de §4.2 para $k\ge2$. Para $k=0,1$ se podía tomar la media ya desde el comienzo por el cálculo directo. En dicha media, dado $D=p_1\cdots p_k$, se cuentan los enteros $t$ del intervalo correspondiente con $(t,q')=1$, cobrando $1/\varphi(q')$ por cada uno. Si $D\le N M^{-\eta}$, su número antes de dividir por $\varphi(q')$ es
$$
                       \frac{N\varphi(q')}{D q'}+O(2^{J+4\ell^2})
$$
por inversión de Möbius. Al normalizar y sumar el error es $O(\ell M^{-\eta}2^{J+4\ell^2})$ pues cada $D$ tiene a lo sumo $6!$ representaciones para un orden dado. Los productos $D>N M^{-\eta}$ que aportan algo tienen $t\le3M^\eta$. Se pueden quitar por §4.2 con el mismo error cambiando el extremo por un factor tres. Para $k=0,1$ no hay tales productos.

Queda la suma de $1/D$ con $D\le M^{1-v-\eta}$. Por la fórmula de Mertens para los primos, en todo intervalo de exponentes contenido en $[c,a]$ la masa de $\sum_p p^{-1}\delta_{\log p/L}$ difiere de la integral de $dt/t$ en $O(1/L)$. Sustituimos de una en una las $k$ medidas dejando las demás variables fijas, pues cada sección del dominio en una coordenada es un intervalo. El error es $O_k(1/L)$ dado que todas las masas son acotadas. Mover el corte $1-v-\eta$ a $1-v$ cuesta $O(\eta)$. Se obtiene (1) con el error de (7). La uniformidad en $h$ usa únicamente $N\le h/g<2N$ en todos los pasos.

## 5. Elección del traslado y primeras clases

Elegimos $h$ uniforme en $\{M,\ldots,2M-1\}$. Se especifica $z$ por el teorema chino de los restos, de forma simultánea para todos los $d$. Para cada primo hasta $M$ basta tomar $1+\lfloor L/\log p\rfloor$ dígitos en base $p$.

* En $(Z,M]$ imponemos como primer resto $-z$ la clase alta que da la unión $U$.
* Para $Y<p\le Z$ y para $p\in\mathcal H$ ponemos $z=h$ en todos los dígitos.
* Para los demás primos ponemos dígitos uniformes independientes entre sí y de $h$.

Cualquier representante no negativo sirve. Dado $d\le M^s$ con $\Omega(d)\le J$ escribimos
$$
      v_d=\log (h-z,d)/L,\qquad
      \Pi(B)=\prod_{p\le B}(1-1/p).
$$
La cantidad dentro del logaritmo es el máximo común divisor positivo de $h-z$ y $d$, incluso si $z=h$. Para un conjunto de sitios $A\subseteq[1,M]$ sea
$$
 V_K(A,d)=\frac{d}{M\Pi(K)}
   \sum_{\substack{x\in A\\d\mid x+z}}
      1_{\gcd((x+z)/d,P_K)=1}.
$$
Sea $A_h=\{x\in[1,M]:f(x+h)=1\}$. Antes de restar $U$ se tiene la estimación determinista
$$
                   V_K(A_h,d)=j(v_d)+o(1)                             \tag{8}
$$
uniforme en $h,d$ y en todos los dígitos no fijados.

En efecto, para cada entero $e$ libre de cuadrados con primos hasta $K$ y $\Omega(e)\le 3\ell^2$, se aplica (7) con $q=de$, $r=h-z$. Tenemos $q\le M^s K^{3\ell^2}\le Q$. Todos los factores primos de $q$ pertenecientes a $\mathcal E$ dividen a $(r,q)$ con su exponente completo, pues $z=h$ en los dígitos correspondientes. Por tanto $q'$ está permitido. La variación de $\log (r,q)/L$ respecto a $v_d$ es a lo sumo $\log e/L\ll\ell^3/L$. Resulta
$$
       \frac dM\#\{x\in A_h:de\mid x+z\}
           =\frac{j(v_d)+O_J(\ell^{-10})}e.
$$
Esta fórmula conserva las multiplicidades aunque $d$ y $e$ tengan factores comunes. Acotamos por Bonferroni hasta los dos órdenes sucesivos $\lfloor\ell^2\rfloor$ y $\lfloor\ell^2\rfloor+1$. La suma de los pesos $1/e$ es a lo sumo $\prod_{p\le K}(1+1/p)\ll\ell$. Para el término principal, la diferencia respecto al producto $\Pi(K)$ queda acotada por la cola de la serie exponencial de parámetro $\sum_{p\le K}1/p=O(\log\ell)$, que es $o(\ell^{-10})$ al truncar en esos órdenes. Como $1/\Pi(K)=O(\ell)$, el error total al normalizar tiende a cero.

### 5.1. El coste de los primos fijados en la parte baja

Al exigir también que $(x+z)/d$ no tenga factores en $\mathcal H$, la variación de (8) es $o(1)$ uniforme. Para cada $p\in\mathcal H$ se cuentan las pérdidas dentro de $dp\mid x+z$, sin imponer $x\in A_h$. En esta clase el entero $(x+z)/(dp)$ recorre un intervalo de longitud $M/(dp)+O(1)$, y ser coprimo con $P_K$ equivale a que lo sea $(x+z)/d$ dado que $p>K$. El mismo argumento de Bonferroni sobre este intervalo da
$$
 \#\{1\le x\le M:dp\mid x+z,\ ((x+z)/d,P_K)=1\}
                  \le 2\Pi(K)\frac{M}{dp}.
$$
En este caso las fórmulas para los recuentos hasta los dos órdenes tienen solo error de redondeo $O(1)$ por término. Hay a lo sumo $K^{3\ell^2}=M^{o(1)}$ términos y $M/(dp)\ge M^{1-s-c}$. Sumando y normalizando, la pérdida es a lo sumo $2\sum_{p\in\mathcal H}1/p=o(1)$, como se quería.

## 6. La unión alta de densidad decreciente

En este paso la afirmación probabilística es
$$
          \max_{d\le M^s,\ \Omega(d)\le J} V_K(U,d)
                                  =o_{\mathbb P}(1).                \tag{9}
$$
La notación significa convergencia a cero en probabilidad. El conjunto $U$ es fijo antes de elegir $h$ y los dígitos bajos. No serviría cobrar a cada $d$ el error $|U|$ sin estudiar cómo cae dentro de las progresiones.

Primero consideremos para $z$ la ley uniforme auxiliar, con todos los dígitos hasta $Y$ independientes, sin fijar los de $\mathcal H$. Escribimos $D=\lfloor M^s\rfloor$, $\delta=|U|/M$, $T(\theta)=M^{-1}\sum_{x\in U}e^{2\pi i x\theta}$ y
$$
                    \Delta(d)=\sum_{e\mid d}\mu(d/e)V_K(U,e).
$$
Afirmo que, con esa ley,
$$
                   \sum_{\substack{d\le D\\\Omega(d)\le J}}
                          \mathbb E|\Delta(d)|^2\ll_J\delta .         \tag{10}
$$
La comparación con la ley real se hará después.

Para una frecuencia $b/q$ en forma reducida, incluido $0/1$, el coeficiente de Fourier en $z$ de $V_K(U,d)$ es $T(b/q)c_K(q/(q,d))$ con $c_K(r)=1_{r\mid P_K}\mu(r)/\varphi(r)$. En efecto el núcleo de periodo $dP_K$ tiene media uno y está soportado sobre $z+x=du$ con $u$ unidad módulo $P_K$. La frecuencia residual en $u$ da la media de Ramanujan y las frecuencias ajenas al periodo dan cero. En la diferencia $\Delta(d)$ se anula el coeficiente salvo si $q=dt$ con $t\mid P_K$, en cuyo caso vale
$$
             T(b/q)\frac{\mu(t)}{\varphi(t)}
               \prod_{\substack{p\mid d,\ p\le K\\p\nmid t}}
                     (1-1/p)^{-1}.                                 \tag{11}
$$
En cada $p^i\Vert d$ se resta el factor para el exponente $i-1$ al del exponente $i$. Si $p\le K$ solo quedan los exponentes $i,i+1$ del denominador, con factores $p/(p-1),-1/(p-1)$. Si $p>K$ solo queda el exponente $i$ con factor uno. Esto demuestra (11).

Por Parseval el coste de cada término está acotado por $4^J |T(b/q)|^2/\varphi(t)^2$. Para $q\le\sqrt M$ sumamos primero sobre $t$ usando $\prod_p(1+1/(p-1)^2)<\infty$ y aplicamos la gran criba aditiva. Para cualquier $R\ge1$ esta da
$$
     \sum_{q\le R}\ \sum_{b\bmod q}^{*}|T(b/q)|^2
                         \ll (1+R^2/M)\delta .
$$
Se usan arcos de longitud $\min(M^{-1},R^{-2})$ en la prueba de §3. Para $\sqrt M<q\le M$ agrupamos en bloques $R<q\le2R$ con $R\ge\sqrt M$. Ahora $t>R/D$, hay a lo sumo $\tau(q)$ elecciones y $1/\varphi(t)^2\le t^{-2} M^{o(1)}$. Cada bloque cuesta a lo sumo
$$
             O_J\big(M^{o(1)}(D/R)^2(R^2/M)\delta\big).
$$
La suma es $o(\delta)$ en el sentido de una cota por $\delta$ multiplicada por un factor que tiende a cero. Usamos aquí la cota elemental $\tau(q)=q^{o(1)}$ al crecer $q$.

Para $q>M$, Parseval sin restringir las fracciones da $\sum_{b\bmod q}|T(b/q)|^2=q\delta/M$. Sumando directamente sobre $q=dt$ el coste queda acotado por
$$
     \ll_J \frac{D^2\delta}{M}
         \prod_{p\le K}\left(1+\frac{p}{(p-1)^2}\right)
              \ll_J \frac{D^2\delta\log K}{M}.
$$
Esto prueba (10).

Volvemos a la ley de §5. Cada $\Delta(d)$ depende únicamente de $z\bmod dP_K$. Las coordenadas de este módulo fijadas en $\mathcal H$ corresponden exactamente a $d_{\mathcal H}$, porque $\mathcal H$ está por encima de $K$. Su ley conjunta es la de $h\bmod d_{\mathcal H}$, dominada por $1+D/M$ veces la uniforme, y las restantes son independientes uniformes. Así cada sumando de (10) aumenta a lo sumo en ese factor. No se afirma dominación para la ley conjunta de todos los $d$. Como $V_K(U,d)=\sum_{e\mid d}\Delta(e)$ y $\tau(d)\le2^J$, el cuadrado del máximo de (9) tiene esperanza $O_J(\delta)$, lo que prueba (9).

## 7. El resto de los primos y una sola elección

Para cada $d$ de la lista, condicionemos en $h$ y en $z\bmod dP_K$. Los puntos disponibles son los de $A_h\setminus U$ en la clase $d\mid x+z$ para los que $(x+z)/d$ evita todos los primos hasta $K$ y los de $\mathcal H$. Los de $\mathcal H$ se pueden comprobar con $h$ porque todos sus dígitos están fijados. Sea $N_d$ el cardinal de estos puntos. Por (8), §5.1 y (9),
$$
       \max_d\left|\frac{d N_d}{M\Pi(K)}-j(v_d)\right|
                      =o_{\mathbb P}(1).
$$
Faltan solo los primos $K<p\le Y$ fuera de $\mathcal H$. En cada uno importa el dígito número $v_p(d)+1$, empezando en uno. Estos dígitos son uniformes independientes bajo el condicionamiento para este $d$. El cálculo incluye los $p$ que ya dividen a $d$. Por tanto la media condicional de $b_z(d)$ es
$$
     \frac{L d N_d}M
       \frac{\Pi(Y)}{\Pi(K)}
       \prod_{p\in\mathcal H}(1-1/p)^{-1}
           =\Lambda(v_d)+o_{\mathbb P}(1)
$$
con error uniforme por Mertens y la suma recíproca de $\mathcal H$.

El cambio de un dígito de $p$ altera $b_z(d)$ en valor absoluto a lo sumo en $2L(1/p+d/M)$, por la cuenta de dos clases módulo $dp$. La suma de los cuadrados de estos límites es
$$
      O\big(L^2(K^{-1}+Y M^{2s-2})\big)=O(L^{-6}).
$$
La desigualdad de diferencias acotadas da probabilidad $\le 2\exp(-c_1 L^4)$ de separarse de la media condicional en más de $1/L$, para alguna constante $c_1>0$. La cota es uniforme en las condiciones. Se descondiciona **antes** de sumar sobre $d$, pues los datos condicionados cambian con el divisor. Hay a lo sumo $M^s$ divisores en la lista. Así,
$$
                     \max_d|b_z(d)-\Lambda(v_d)|=o_{\mathbb P}(1).  \tag{12}
$$

## 8. Cómo imponer los valores del perfil

Si $p\in\mathcal H$ entonces $v_p((h-z,d))=v_p(d)$. Para controlar los demás factores fijamos $0<\epsilon<c$. La probabilidad de que ningún primo $M^\epsilon<p\le Y$ fuera de $\mathcal H$ divida a $h-z$ es al menos
$$
           \Pi(Y)/\Pi(M^\epsilon)\longrightarrow \epsilon/c>0.
$$
Bajo esta restricción, **para todos** los $d$ considerados,
$$
        0\le v_d-\frac{\log d_{\mathcal H}}L\le J\epsilon.
$$
Como el error de (12) supera $\epsilon$ con probabilidad tendente a cero, podemos exigir el suceso anterior y que ese error sea a lo sumo $\epsilon$. El máximo de (2) es entonces a lo sumo $(1+J\,\mathrm{Lip}(\Lambda))\epsilon$. Hacer tender $\epsilon$ a cero tras pasar al límite superior para el mínimo sobre traslados da (2). Los mínimos existen por periodicidad.

La prueba permite $J$ fijo arbitrariamente grande. No promete una velocidad uniforme en $J$. Se puede tomar $J=J(M)$ que tienda a infinito suficientemente despacio por diagonalización. Tampoco se requiere que las condiciones para dos familias prefijadas distintas den los mismos $z$ si una impone un valor del perfil que la otra cambia.

## 9. Certificar las dos cifras

Para $0\le v\le0.15$ ponemos $u=1-v$, $R=(u-a)/c$, de modo que $1.70<R\le8/3$. Con la función de Dickman $\rho$ se tiene
$$
     \Lambda(v)\ \ge\ H(u)=e^{-\gamma_{\rm E}}
                     \int_0^R\frac{\rho(y)}{u-cy}\,dy .             \tag{13}
$$
Para verlo tomamos un intervalo $(M^u,2M^u]$. El mismo cálculo por productos de §4.4 con módulo uno da $j(v)$ como densidad límite de los enteros sin primos en $(Y,Z]$. Entre ellos están los de la forma $b p$ con $b\le M^{u-a}$ sin factores mayores que $Y$ y $p$ primo. Se tiene $p>Z$ y la escritura es única. El teorema de los números primos cuenta $(1+o(1))M^u/(b\log(M^u/b))$ posibilidades para $p$, uniformemente. La suma armónica sobre $b$ se evalúa como en [B-367, §3](../primos_cofactores/informe.md), ahora con peso $1/(u-cy)$ sobre $[0,R]$. El límite de la densidad es $c\int_0^R\rho(y)/(u-cy)\,dy$. Esto prueba (13) para cada $v$. Al ser una desigualdad entre funciones ya definidas, no es necesario un paso al límite con $v$ variable.

### 9.1. Basta comprobar cuatro extremos

La función $H$ es estrictamente cóncava en $0.85\le u\le1$. En efecto,
$$
 e^{\gamma_{\rm E}} H''(u)=
     \frac{\rho'(R)}{c^2 a}-\frac{\rho(R)}{c a^2}
                   +2\int_0^R\frac{\rho(y)}{(u-cy)^3}\,dy.
$$
Para $1<R\le8/3$ vale $-\rho'(R)=\rho(R-1)/R\ge(3/8)(1-\log(5/3))$. La integral con el factor dos es a lo sumo $(a^{-2}-u^{-2})/c\le (a^{-2}-1)/c$. El primer término ya domina esta cota en valor absoluto, como comprueba el programa. El segundo es no positivo.

Para cada extremo, usamos $0.561459<e^{-\gamma_{\rm E}}$ y la suma geométrica hasta grado 15, cuyos términos son positivos. Los momentos $J_i(R)=\int_0^R y^i\rho(y)\,dy$ se calculan con los intervalos racionales de [B-367, §4](../primos_cofactores/informe.md). Para $1\le R<2$ basta la fórmula de ese apartado para $I_i$ con extremo $R$. Se obtienen las minoraciones estrictas redondeadas hacia abajo
$$
  H(1-v)>0.561459\sum_{i=0}^{15}\frac{c^i J_i(R)}{(1-v)^{i+1}}
       \ \ge\
   \begin{cases}
     1.161263838 & v=0,\\
     1.203621726 & v=0.08,\\
     1.204103088 & v=0.09,\\
     1.168892211 & v=0.15 .
   \end{cases}
$$
Se aplica la concavidad en el intervalo completo y en el intervalo más corto por separado. Esto prueba los márgenes de §2. Para §1 elegimos como $\mathcal B$ todos los primos de $[M^{0.08},2M^{0.08}]$, cuya suma recíproca es $o(1)$ por Mertens. Para ellos $d_{\mathcal H}=p$ y $0.08\le\log p/L\le0.09$ para todo $M$ suficientemente grande. Así (2) da las dos afirmaciones.

## 10. Alcance y reproducción

La conclusión depende de la hipótesis de densidad decreciente **solo** para restar $U$ en §6. La estimación de progresiones de §4 es incondicional. La afirmación general (2) requiere que $\Omega$ esté acotada y el exponente sea a lo sumo $0.15$. No incluye todas las potencias de un primo de exponente creciente ni se está afirmando aquí la simultaneidad con los otros requisitos de B-372. No deduzco de estas condiciones una mejora incondicional de $1/e$.

El primer problema para usar este perfil es refutar que una asignación de las clases altas admita la familia de traslaciones requerida. Por ejemplo, con las clases altas fijas, (2) permite elegir por separado el perfil de una subfamilia prefijada **arbitraria** dentro de la banda del segundo punto de §1, salvo los factores de $\mathcal E$ que son los mismos en todos los ensayos. Una cota que solo controle el tamaño de una tupla por separado no utiliza este requisito.

Desde la raíz, repetir también con la opción `-O`.

```bash
python3 research/packets/divisores_completos/verificar.py
python3 research/packets/divisores_completos/verificar.py --self-test
```

La primera orden debe dar código 0 y la segunda código 10 tras detectar ocho perturbaciones. El programa comprueba con fracciones los márgenes de §9, la desigualdad sobre repartos del §3 en 105 ejemplos, la separación del máximo común divisor en 372 clases, la ortogonalidad con tres variables, los dígitos siguientes en 716 condiciones y la dominación de las leyes marginales. Se han repetido los controles y las falsaciones de B-356, B-366, B-367, B-368 y B-372. Los ejemplos no validan por sí mismos los límites, que se tratan mediante la prueba escrita. Este paquete no añade módulos de Lean.

Fuentes locales consultadas, con SHA-256 en la copia del lote 291.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
a98e42c83a8438d3fb62dbe3545795dd0b4d852be10ab73fb36a95781b5e8c48  research/packets/cocientes_sin_excepciones/informe.md
7b21165a98a6b1837def264e2daa8b265a17adf5c96e69f0d70d5ac216ec3f5f  research/packets/cocientes_simultaneos/alcance.md
99c4d2b209f6000e6b7974cb5d32ed64882d04234b594903712254c1585df2d0  research/packets/cocientes_simultaneos/informe.md
8b1004efa1e5018c8d96f5d26928978358e20dc3f75e95ef5d95bf520177a8e3  research/packets/primos_cofactores/alcance.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
d5aee19452b6f84ab06650268ccf6cb45cbb627d293ffb17931a139c47db7d9a  research/packets/cola_logaritmica/alcance.md
```
