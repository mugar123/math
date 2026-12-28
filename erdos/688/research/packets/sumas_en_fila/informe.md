# B-352 · Qué se puede saber de una suma viendo los dos primos que la generan

Codex, producción sumas_en_fila del lote 255, 28 de diciembre de 2026 UTC. Base 234d1f23a2aca98e30c5fe70e51e6fd52897f448, copia 094c35dd86516336b31e07ae6644e82da85d51dc, rama r20/sumas_en_fila, versiones 150/15/317. Prueba escrita de autor.

## 1. Pregunta y resultados

Trabajo primero en **un intervalo auxiliar de tamaño $M$**. Cada primo tiene una sola progresión dada por su clase. Sean $x,y$ dos sitios sorteados de las progresiones de dos primos distintos $p,q$. Formo $z=x+y+t$ módulo $M$. ¿Cuánto cambia la muestra si doy peso a los aciertos de una tercera familia en $z$? Elijo $t$ después de conocer las clases, $p$ y $q$, pero antes de sortear $x,y$.

* En [B-351](../sumas_conjuntas/informe.md) los sumandos son puntos de cruce en el intervalo original. Aquí ambos pertenecen a una **misma fila** de ese intervalo. Se revelan los dos primos visitantes además del primo de la fila. Todos los filtros pueden cambiar libremente con esas tres etiquetas.
* Para cualquier elección local con primos hasta $M^b$, $b<2/3$, la masa conjunta sin marcas se predice con error que tiende a cero **en cada pareja de primos distintos**, incluso con traslaciones, pesos y elección de la tercera familia por pareja. Para $b<3/5$ se puede ver además todo el primer sitio y admitir una onda en el segundo. Se dan las estimaciones en §§2–3.
* El paso principal de §§4–6 permite ver **ambos** sitios mediante una matriz de rango creciente elegida para cada pareja. Se usa una cota local de segundo momento. Se prueba esa cota para clases libres, tras una retirada de coste decreciente que se restituye al final. Al aplicarla al #688 con los exponentes originales en $[u,v]$, $1/e<u<v\le.37$, en los sorteos de §6.2 una diferencia fija de probabilidades requiere rango
$$
                     r\gg n^{(3-8v)/2}\log n.                 \tag{1}
$$
Aquí $n$ es el tamaño original. En $v=.37$ la potencia es $.02$. Se conservan las leyes con todos sus aciertos, incluso los de grado excepcional.
* Si la pérdida por solapamiento tendiese a cero, la pertenencia de $z$ a la unión de la tercera familia en la fila distinguiría ambos sorteos con error decreciente. Bastaría construir para las clases de pérdida pequeña un buen detector por debajo de (1) para ganar una constante en $1/e$. No se obtiene ese detector. En §7 se examinan las tentativas que usan una etiqueta real del resultado.

El primer cálculo planteado fue controlar el solapamiento de dos familias de frecuencias, fijando los dos primos. Su extensión directa a dos marcas libres es insuficiente. Tras Cauchy, la diferencia de dos puntos distintos de una progresión identifica su primo. Esto permite promediar las correlaciones de una misma mayorante. Si se permite repetir el primo, el ensayo con las dos progresiones idénticas refuta ya la formulación uniforme sin marcas.

## 2. Intervalo auxiliar y frecuencias

### 2.1. Notación

Tomo $I=[1,M]\cap\mathbb Z$ identificado con el grupo $\mathbb Z/M\mathbb Z$, y uso medidas uniformes $E$ en él, transformada $\widehat f(j)=E_x f(x)e(-jx/M)$, $e(t)=\exp(2\pi i t)$. Para una familia de primos $C$ escribo
$$
 X_c=I\cap(a_c+c\mathbb Z),\qquad k_c=|X_c|=M/c+O(1),\qquad
 D_C=\sum_{c\in C}1_{X_c},\qquad s_C=\sum_{c\in C}1/c.
$$
Las clases son arbitrarias. Llamo $U_C$ a la unión de esos conjuntos. $E_{x|p}$ denota media en $X_p$ y $E_{x|p,y|q}$ media producto. Todos los primos que intervienen están en $(M^a,Q]$ con
$$
 1/2<a<b<1,\quad Q\le M^b,\qquad K=M/Q,\quad R=Q^2/M,\quad L=\log M.
$$
Las familias que se usan para sortear etiquetas tendrán masas recíprocas acotadas inferiormente por una constante positiva. Las constantes en las estimaciones pueden depender de estos límites y de $a,b$. No se presupone que los primos se repartan uniformemente en un arco corto. Se usan cotas de conteo elemental y la separación de fracciones de [B-339 §2](../union_escalas/informe.md).

Sea $\lambda_p(j)=E_{x|p}e(-jx/M)$. Para toda fase real $\beta$ defino
$$
 W_{p,\beta}(j)=\min\left(1,\frac{p}{M\|pj/M-\beta\|_{\mathbb R/\mathbb Z}}\right).
$$
Se toma uno al anularse el denominador y se omite $\beta$ si vale cero. Por la suma geométrica, $|\lambda_p(j)|\le W_p(j)$ pues $k_p\ge M/(2p)$. Al modular los índices de $X_p$ por una onda de frecuencia $\beta$, se tiene la cota con el desplazamiento correspondiente.

Para $p\ne q$ y fases arbitrarias se tiene
$$
 \sum_{j\bmod M} W_{p,\beta}(j)\ll pL,\qquad
 \sum_{j\bmod M} W_{p,\beta}(j)W_{q,\gamma}(j)
             \ll (1+pq/M)L^2\ll R L^2 .                           \tag{2}
$$
Para verlo se cubre cada mayorante por una suma de indicadores de arcos de radio $2^h/M$ centrados en $(d+\beta)/p$, con coste $O(2^{-h})$ por nivel, $h\ge0$. Basta llegar al primer nivel con $2^h\ge M/p$. El primer resultado sigue de contar $O(1+2^h)$ puntos de la malla por arco. Con radios $H/M,J/M$ para los dos primos, las diferencias entre centros forman una traslación de la malla de paso $1/(pq)$, sin repeticiones por coprimalidad. Por tanto hay $O(1+pq(H+J)/M)$ pares de arcos que se tocan, y en cada intersección caben $O(\min(H,J))$ puntos. Se divide por $HJ$ y se suman los niveles. La condición $pq>M$ se usa en la última cota. Traslaciones y reflexiones de los argumentos de las mayorantes no cambian (2).

### 2.2. Una estimación media en el otro primo

Si $\omega_c$ son coeficientes complejos de módulo a lo sumo uno, defino
$$
 h_\omega(z)=\sum_{c\in C}\omega_c(1_{X_c}(z)-1/c).
$$
Entonces
$$
 \|\widehat h_\omega\|_\infty\ll L/K,\qquad
 \sum_{q\in B}\frac1q|\lambda_q(j)|\ll L/K\quad(j\ne0),\qquad
 E D_C^2\ll R .                                                    \tag{3}
$$
Aquí $B$ es cualquier familia de los primos indicados. Para la primera se desarrolla cada indicadora en los caracteres de su primo. El término constante se cancela. Para $H<c\le2H$ los caracteres no constantes $d/c$ tienen coeficiente de módulo $\le1/H$ y están separados en el círculo por al menos $1/(4H^2)$. El promedio en $I$ contra $e(-jz/M)$ cuesta a lo sumo $\min(1,1/(2M\|d/c-j/M\|))$. Sumando en orden de distancia a ambos lados, el coste del bloque es $O(1/H+HL/M)$. La suma diádica desde $M^a$ es $O(M^{-a}+QL/M)=O(L/K)$, pues $Q\ge M^a$ en las aplicaciones. La cuenta vale también en cero. Para la segunda se eligen las fases en $B$ para que las transformadas se sumen en módulo y se usa $k_q/M\ge 1/(2q)$. Aquí es esencial el índice no nulo para quitar la constante. Para la última, dos progresiones distintas se encuentran a lo sumo una vez, y se usa $E D_C=O(1)$.

### 2.3. Pesos de los sumandos y traslaciones libres

Si $p\in A,q\in B$ se sortean independientemente, con probabilidades $\alpha_p\ll1/p,\ \beta_q\ll1/q$, y los sitios son uniformes independientes dadas las etiquetas, para **cualquier** $f$ se cumple
$$
 \sum_{p,q}\alpha_p\beta_q
 \sup_{t\in I}\left| E_{x|p,y|q}f(x+y+t)-E f\right|
   \ll \frac{\sqrt M L^2}{K^2}\|f\|_2 .                            \tag{4}
$$
Por Fourier cada frecuencia $j\ne0$ contribuye en la media a lo sumo $|\widehat f(j)|$ veces el producto de las dos cotas medias de (3). Cauchy y Parseval dan (4). Sirven también signos elegidos por pareja en los dos sumandos. Así, incluso con un desplazamiento propio por pareja, la probabilidad de que $z$ esté en un conjunto común de densidad $\delta$ difiere de $\delta$ en $O(M^{2b-3/2}L^2\sqrt\delta)$. No se afirma esta conclusión para un conjunto distinto en cada pareja.

## 3. Una pareja fija

### 3.1. Sin marcas y con una entrada libre

Sea $h$ cualquier función con $\|\widehat h\|_\infty\le\Delta$. Sea $z=\epsilon x+\epsilon' y+t$ en el grupo, con $\epsilon,\epsilon'\in\{-1,1\}$. Si $p\ne q$, la inversión y (2) dan
$$
     \left|E_{x|p,y|q} h(z)\right|\ll \Delta R L^2 .                \tag{5}
$$
También se pueden multiplicar ambas entradas por ondas, cada una de frecuencia arbitraria en su propio índice. Para $h=h_\omega$ el error es $O(M^{3b-2}L^3)$, que tiende a cero si $b<2/3$. La estimación permite que $C$, sus clases y sus pesos cambien con $p,q$. Tomando fases después de ver las cuentas, se obtiene en particular
$$
 \sum_{c\in C}\left| E_{x|p,y|q}1_{X_c}(z)-1/c\right|
                   \ll M^{3b-2}L^3 .                                \tag{6}
$$
Es una suma de errores absolutos **con** los dos primos fijados.

Si $\chi$ es una onda de módulo uno en el índice de $y$, se tiene
$$
 E_{x|p}\left|E_{y|q}\chi(y) h(z)\right|^2
                 \ll \Delta^2 q R L^3.                              \tag{7}
$$
En efecto, al desarrollar el cuadrado aparece una suma en $j,k$ con coeficientes $\widehat h(j)\overline{\widehat h(k)}$, acotada en módulo por
$$
   \Delta^2\sum_{j,k}W_{q,\gamma}(j)W_{q,\gamma}(k) W_p(j-k)
$$
para una fase $\gamma$, absorbiendo los signos en las mayorantes. Se suma primero $j$ con la segunda cota de (2), después $k$ con la primera. Para $h_\omega$ la raíz de la cota es $O(M^{(5b-3)/2} L^{5/2})$. Por Cauchy, en la comparación de medias se admite cualquier marca de módulo a lo sumo uno en el primer sitio, sin cambiar esa última estimación. También se puede elegir en función de $x$ una de $J$ pruebas previas de esta clase, con coste $\sqrt J$ por el máximo acotado por la raíz de la suma de cuadrados. Por ejemplo se pueden elegir así el desplazamiento y la tercera familia entre las $J$ alternativas. Para $b=.59$ se admite $J=o(M^{.05}/L^5)$.

Para una tercera familia fija de masa positiva, comparar la ley producto con la ley reponderada por $D_C(z)$ muestra que, para $b<3/5$, la primera entrada entera no permite distinguir los dos sorteos con ventaja fija. Esto sigue siendo cierto para cada $p\ne q$ y cada $t$. La normalización de la segunda ley es $s_C+o(1)$ por (5). En cambio, al observar también el segundo sitio no se puede sustituir directamente las dos ondas en (5) por dos marcas independientes arbitrarias. Pasar por las normas de Fourier de dos marcas genéricas en el grupo solo da la cota $\Delta\sqrt{pq}$ salvo una constante, que para (3) puede crecer como $R L$.

### 3.2. Una estimación cuadrática que conserva la señal

Sin descartar los coeficientes de $h$ en (7), se obtiene para todo $h$ y cada $p\ne q$
$$
 E_{x|p}|E_{y|q} h(z)|^2
       \ll R L^2\sum_j |\widehat h(j)|^2 |\lambda_q(j)| .           \tag{8}
$$
En el desarrollo en $j,k$, se mayoriza el producto de módulos de $\widehat h$ por la semisuma de sus cuadrados. Para el término $|\widehat h(j)|^2$ se usa
$$
       \sum_k |\lambda_q(k)|\,|\lambda_p(j-k)|
          \ll R L^2
$$
por (2), y por simetría el otro término cuesta lo mismo. De aquí que para $p$ fijo y $h$ común a los $q$ se tenga
$$
 \sum_{q\ne p}\beta_q
    \sup_{\epsilon,\epsilon',t}
       E_{x|p}|E_{y|q} h(\epsilon x+\epsilon' y+t)-E h|^2
            \ll \frac{R L^3}{K}\|h\|_2^2 .                         \tag{9}
$$
Se aplica (8) a $h-Eh$, y la segunda cota de (3) solo a las frecuencias distintas de cero. Las fases de traslación ya han desaparecido al tomar módulos. El supremo en (9) está dentro de la suma en $q$. Se admite también cambiar el origen de la progresión de $p$ en cada prueba, pues (8) usó una mayorante independiente del origen.

## 4. Dos entradas libres y una misma mayorante

### 4.1. Desigualdad para matrices

Sean $A,B$ disjuntas, con pesos de muestreo $\alpha_p,\beta_q$ como en §2.3. Para cada $p$ doy una función compleja $h_p$ en $I$, con
$$
       |\widehat h_p(j)|\le \Delta,\qquad
       |h_p(z)|\le F(z),\qquad EF^2=T,\qquad F\ge0.               \tag{10}
$$
La mayorante $F$ es común. Sean $G_{pq}(x,y)$ matrices de módulo a lo sumo uno y rango complejo a lo sumo $r$ en $X_p\times X_q$. Se permiten signos y traslaciones propios de la pareja en $z=\epsilon_{pq}x+\epsilon'_{pq}y+t_{pq}$. Pongo
$$
          S_{pq}=E_{x|p,y|q}G_{pq}(x,y)h_p(z).
$$
Entonces
$$
 \boxed{\quad \sum_{p,q}\alpha_p\beta_q |S_{pq}|^2
    \ll r\left(\frac{R}{K}T+
                  \sqrt Q\,\Delta\sqrt T+
                    \sqrt{\frac RK}L^{3/2} T\right).\quad}          \tag{11}
$$
Si $h_p$ es la misma función para todos, se puede suprimir el factor $\sqrt Q$ del segundo término separando la diagonal desde el principio.

La dependencia en el rango se puede sustituir por el cuadrado del coste de una factorización como en [B-351 (7)](../sumas_conjuntas/informe.md). Doy los detalles porque se necesitará el coste en dos marcas, sin una pérdida adicional de rango.

### 4.2. Factorización y eliminación de una marca

Para una matriz $G$ de rango $d$ positivo, escríbase $G(x,y)=a_x^* b_y$ en $\mathbb C^d$, con los $a_x$ generadores del espacio. Elíjase la distribución de probabilidad $\theta$ en los índices de fila que maximiza el determinante de $V=\sum_x\theta_x a_x a_x^*$. Por compacidad y por la elección de los generadores, $V$ existe y es definida positiva. Variando en dirección a la masa unidad de cada $x$ resulta $a_x^* V^{-1}a_x\le d$. En efecto la derivada a la derecha del determinante, dividida por $\det V$, es $a_x^*V^{-1}a_x-d$ al desarrollar en primer orden. Además, $b_y^* V b_y=\sum_x\theta_x |G(x,y)|^2\le1$. Así $G$ es el producto interno de vectores $u_x=V^{-1/2}a_x$ y $v_y=V^{1/2}b_y$ con normas a lo sumo $\sqrt r$ y uno. La matriz nula no requiere este paso.

Por Cauchy en $y$ y expansión de la norma cuadrada en $x,x'$,
$$
 |S_{pq}|^2\le r E_{x,x'|p}
       \left| E_{y|q} h_p(\epsilon x+\epsilon' y+t)
                   \overline{h_p(\epsilon x'+\epsilon' y+t)}\right| . \tag{12}
$$
Las dos elecciones en $X_p$ son independientes. En la expansión se usó $|u_x^*u_{x'}|\le r$ después de eliminar la otra marca, que puede depender de $p,q$ arbitrariamente.

### 4.3. Las repeticiones y las diferencias no nulas

La diagonal $x=x'$ en (12) cuesta a lo sumo
$$
          \frac r{k_p} E_{x|p,y|q} F(z)^2\ll r\frac RK T .
$$
En efecto cada sitio $z$ procede de a lo sumo dos parejas, pues hay a lo sumo dos sumas enteras compatibles con el representante y dos soluciones a la misma suma darían una diferencia divisible por $pq>M$ en la primera coordenada. He usado $M/(k_pk_q)\ll R$.

Para $x\ne x'$ dejo fijo $p$ y condiciono en la diferencia **entera** $d=x'-x$. Para un signo $\epsilon$ fijo pongo
$$
 h_{p,d,\epsilon}(z)=h_p(z)\overline{h_p(z+\epsilon d)},\qquad
 W_d=E_z F(z)^2 F(z+d)^2 .
$$
Para ambos signos la norma al cuadrado de la función está acotada por $W_d=W_{-d}$. Al pasar de la media en parejas a la media en $x$ con $x+d\in X_p$ y luego ampliar a todo $X_p$ un sumando no negativo, se paga peso $1/k_p$ por diferencia. Solo se usan $0<|d|<M$ divisibles por $p$. Es legítimo separar los dos signos sumando las cotas correspondientes, aunque se hayan escogido según $q$. La segunda reflexión y el desplazamiento quedan dentro del supremo de (9).

Resto y sumo la media $E h_{p,d,\epsilon}$. Para el término centrado, tras promediar en $q$ y $x$, Cauchy y (9) dan $O(\sqrt{R/K}L^{3/2}\sqrt{W_d})$ por diferencia, antes de su peso. Ahora
$$
       \sum_{p\in A} \frac{\alpha_p}{k_p}
             \sum_{\substack{0<|d|<M\\p\mid d}} W_d
             \ll \frac1M\sum_{d\bmod M} W_d = T^2 .               \tag{13}
$$
Aquí $\alpha_p/k_p\ll1/M$ y cada diferencia entera no nula admite a lo sumo un primo de $A$. Al pasar a residuos hay a lo sumo dos representantes considerados por diferencia. La suma de los pesos de las diferencias es $O(1)$. Al aplicar Cauchy a (13) queda el último término de (11). Esta es la razón para mantener $F$ común y evitar un máximo sobre $p$ tras la suma.

La parte de las medias se estima mediante
$$
 \frac1M \sum_{d\bmod M}|E_z h_p(z)\overline{h_p(z+d)}|^2
       =\sum_j |\widehat h_p(j)|^4\le\Delta^2 T .                   \tag{14}
$$
Para cada $p$, la suma restringida de cuadrados con peso $1/k_p$ por diferencia se acota por $O(p\Delta^2 T)$. Cauchy da el segundo término de (11). Con $h_p$ común se usa la unicidad del primo como en (13), y el coste pasa a ser $O(r\Delta\sqrt T)$. Así se prueba (11).


### 4.4. Ganancia por separar los tamaños de los primos

En (11) se puede **reemplazar $L^{3/2}$ por $L^{1/2}$**. Para $p$ fijo y $B_H=B\cap(H/2,H]$ se sustituye $R$ en (8) por $pH/M$ usando (2). En la media de (9) se mantiene $L/K$, aplicable también a un bloque. Por la cota elemental del número de primos, $\sum_{q\in B_H}\beta_q\ll1/L$ para cada bloque no vacío. Por Cauchy, la media de valores absolutos del término centrado de §4.3 en $q\in B_H$ y $x\in X_p$ cuesta a lo sumo
$$
        O\left(\sqrt{\frac{pH} {M K}}\ L\sqrt{W_d}\right).
$$
Se suma para $H=Q, Q/2,\ldots$, con serie geométrica en $\sqrt{H/Q}$. En la media sobre $p,d$, Cauchy con (13) permite sustituir $\sqrt{p/Q}$ por un coste
$$
 \left(\sum_{p\in A} \frac{\alpha_p}{k_p}
        \sum_{\substack{0<|d|<M\\p\mid d}}\frac pQ\right)^{1/2}
      \ll \left(\sum_{p\in A}\alpha_p p/Q\right)^{1/2}
      \ll L^{-1/2}.
$$
De ahí el ahorro indicado. Este paso usa que son primos, además de la unicidad del divisor de cada diferencia no nula.

## 5. Segundo momento en una fila con clases arbitrarias

Para usar (11) hace falta mejorar el último término de (3). No se puede pedir sin más $E D_C^2\ll\sqrt R$, pues todas las clases pueden pasar por el mismo punto. Se controla por separado la masa en los grados grandes. El argumento adapta [B-253, §§2–6](../copias_filas/informe.md) con dos cambios. Una fila se indexa por **un** primo, y al retirar las copias hay que ganar un factor proporcional al número de ellas también en los puntos excepcionales. Un coste de $l^2$ filas para grado $l$ sería demasiado alto.

### 5.1. Una cola para las marcas

Fijo $P\ge2$ con $M<P^2$. Sean $S\subset(P,2P]$ un bloque de $s$ primos, $x_i=D_S(i)$, $k=\lceil M/P\rceil$. En la progresión de $p\in S$, de representante $z_p$ en $[1,p]$, en cada sitio $i=z_p+t p\le M$, $t\ge0$, elijo
$\min(x_i-1,2k)$ primos distintos de los otros que inciden allí. Cada uno constituye una marca $(r,t)$ de $p$. Se tiene $0\le t<k$, y un mismo $r$ no se repite en la fila $p$, pues $pr>M$. Sean $m_p$ los números de marcas. Para $U\ge300\sqrt{sk}$, $U>0$, se cumple
$$
   \#\{p\in S:m_p>U\}\ll \frac{s^2 k}{U^2},\qquad
   \sum_i x_i\min((x_i-1)_+,2k)=\sum_p m_p\ll s\sqrt{sk}.             \tag{15}
$$
La segunda cota resulta integrando la primera, con la cota trivial $s$ por debajo del umbral. La igualdad cuenta cada fila incidente. Basta probar la primera si $U<s$, pues $m_p\le s$. Entonces $k<s$, $s\le P$ por la separación de los primos impares y
$$
      l=\lfloor64sk/U\rfloor,\qquad
      64 k\le l\le64U/300^2,\qquad l\le\sqrt{sk}.
$$

De cada $p$ con $m_p>U$ se hacen las $k$ copias
$$
   (X,Y)=(p,z_p+j p),\quad 0\le j<k.
$$
Todas tienen coordenadas a lo sumo $2Pk\le P^5$. En la copia $j$ las marcas dan $Y+\tau X\equiv a_r\bmod r$, con $\tau=t-j$, $|\tau|<k$. Hay un polinomio no nulo $G\in\mathbb Q[X,Y]$ de grado total a lo sumo $l$ que se anula en todas las copias. Para verificarlo se toman los $J=(l+1)(l+2)/2\le P^4$ monomios de ese grado o menor. Si hubiera un menor de evaluación no nulo de tamaño $J$, su determinante entero $\mathcal D$ cumpliría $\log_P|\mathcal D|\le(5l+4)J$. Si $v_r$ de esas $J$ filas de evaluación tienen marca $r$, su rango conjunto módulo $r$ es a lo sumo $(2k-1)(l+1)$, por sustitución en las rectas de las marcas. El rango total es a lo sumo $J-v_r+(2k-1)(l+1)$. Restando combinaciones de filas de una base modular de las demás, cada unidad de defecto de rango aporta un factor $r$ al determinante. Por tanto
$$
   \frac{\log_P|\mathcal D|}{J}
      \ge \sum_{r\in S}\frac{v_r-(2k-1)(l+1)}{J}
      > U-\frac{4sk}{l+2}>\frac{15}{16} U .
$$
Contradice $5l+4<15U/16$.

### 5.2. Conservar una copia por primo

Pongo $h=\lceil k/2\rceil$ y $T^jG(X,Y)=G(X,Y+jX)$. Las primeras $k-h+1$ copias de cada fila anulan simultáneamente $T^jG$ para $0\le j<h$. Sea $H$ el máximo común divisor racional de esos $h$ polinomios. De los puntos anteriores, a lo sumo $l^2$ no anulan $H$. En efecto, fuera de $H=0$ se anulan todos los cocientes $T^jG/H$. Si $G/H$ no es constante se escoge una combinación racional de los cocientes coprima con él, evitando para cada uno de sus factores irreducibles el subespacio propio de los coeficientes que lo conservan. Se aplica la cota de Bézout de [B-253 §4](../copias_filas/informe.md). Para cociente constante no hay tales puntos.

Todos los puntos considerados son distintos. Por ello hay a lo sumo $l^2/(k-h+1)\le 2l^2/k$ **primos** sin ninguna de esas copias en $H=0$. Este es el ahorro necesario. Descarto además a lo sumo $l$ primos que anulan factores de $H$ independientes de $Y$. Para cada otro primo con $m_p>U$ elijo una copia $j_0\le k-h$ que anule un factor irreducible de $H$ dependiente de $Y$.

Como en B-253, agrupo los factores irreducibles distintos de $G$ dependientes de $Y$, salvo escala, por órbitas de $T$. En una órbita de representante $g$ la lista de índices es $A_g=\{i:T^ig\mid G\}$. Es finita, pues para grado positivo en $Y$ la igualdad $T^i g=\lambda g$ implica $\lambda=1$ e $i=0$ por los dos coeficientes superiores en $Y$. Además $\sum_g|A_g|\deg g\le l$. Para cada órbita guardo una clase de índices módulo $h$ de cardinal mínimo en $A_g$. El producto $F_0$ de los factores guardados tiene grado $d\le l/h\le2l/k$. Si $T^i g\mid H$ se tiene $[i-h+1,i]\cap\mathbb Z\subset A_g$. Escogiendo el índice guardado $c$ en ese intervalo, el factor $T^c g$ se anula en la copia $j_0+i-c$ del primo correspondiente cuando $T^i g$ se anula en la copia $j_0$. Este nuevo índice sigue entre cero y $k-1$. Se retiene exactamente una de estas copias por primo superviviente. Si hay alguna se tiene $d\ge1$.

### 5.3. Direcciones y raíces

Para poder contar factores primos de los coeficientes, se cambia $F_0$ por una relación de altura controlada. Los $J'=(2d+1)(2d+2)/2$ monomios de grado $\le2d$ evaluados en la selección tienen rango $m$ con
$$
     J'-m\ge (d+1)(d+2)/2,\qquad m/(J'-m)\le3d/(d+2)<3
$$
por los múltiplos de $F_0$. Como $d\le2l/k\le 2\sqrt s$, $J'\le24P$ y $3J'\le P^6$ en el régimen $s>300^2 k$. Con coeficientes enteros entre cero y $N=\lfloor P^{48d}\rfloor$, las listas de valores en $m$ filas independientes son a lo sumo
$$
 (2J' N P^{10d}+1)^m\le ((N+1)P^{16d})^m < (N+1)^{J'} .
$$
Restando dos polinomios se obtiene un polinomio entero no nulo $F_1$ de grado $1\le D\le2d$, coeficientes de módulo a lo sumo $P^{48d}$, que anula toda la selección por linealidad.

Para cada $|\tau|<k$ sea $Z_\tau$ el valor de su parte homogénea superior en $(1,-\tau)$. Como polinomio en $\tau$ es no nulo y $|Z_\tau|\le(2d+1)P^{50d}\le P^{52d}$. Cobro las marcas de una copia seleccionada como sigue.

* Para $Z_\tau=0$ como entero, a lo sumo $2d$ direcciones, cada una cuesta hasta $2k$ marcas **por fila**.
* Si $0\ne Z_\tau\equiv0\bmod r$ se tienen a lo sumo $52d$ posibles primos $r>P$ por dirección. Cada uno aparece a lo sumo una vez por fila. Estas dos partes juntas cuestan $\le108dk\le216l<U/2$ por fila.
* En las demás marcas, $F_1(X,a_r-\tau X)$ módulo $r$ tiene grado $D$ por su coeficiente principal. Tiene a lo sumo $2d$ raíces. Los $p$ de la selección son distintos módulo $r$ por pertenecer a un intervalo de longitud $P<r$. Se pagan así $\le4skd\le8sl$ marcas **en total**, pues hay una sola copia por primo.

Cada primo superviviente cuesta más de $U/2$ en la última cuenta. Reuniendo los descartes, el número de primos con $m_p>U$ no supera
$$
             2l^2/k+l+16sl/U\ll s^2k/U^2 .
$$
Esto prueba (15).


### 5.4. De los bloques a la banda

Supongo $b\le2/3$, y descompongo $C$ en bloques $(P,2P]$ con $2P=Q,Q/2,\ldots$ hasta incluir todos sus primos. Entonces $P\ge M^a/2$, $M<P^2$, $s\ll P/L$ y $s\le k^2$ para $M$ suficientemente grande. Escribo $H_S=\{i:x_i>2\sqrt s\}$, $A_S=\sum_{i\in H_S} x_i$. Para $s>0$ tenemos
$$
     A_S^2/s\le A_S+|H_S|^2\le A_S+A_S^2/(4s),\qquad A_S\le4s/3.
$$
En efecto, al contar pares ordenados de puntos distintos de $H_S$ servidos por el mismo primo, la diferencia tiene a lo sumo un divisor primo en $S$. La diagonal cuesta $A_S$, y Cauchy da el lado izquierdo. Para el bloque vacío la cota final también vale. Pongo $x_i^0=x_i1_{H_S^c}(i)$ y $D^0=\sum_S x^0$, $D^1=D_C-D^0$. Por (15) y la cota $x_i^0\le 2k$,
$$
  E(x^0)^2\ll s/P+s\sqrt{sk}/M
                   \ll L^{-1}+P/(\sqrt M L^{3/2}).
$$
Sumando las normas y usando $Q\ge M^a$ para absorber cualquier potencia fija de $L$ en $R^{1/4}$, queda
$$
    \boxed{\quad E D^1\ll\frac1{K L},\qquad
             E (D^0+1)^2\ll\frac{\sqrt R}{L^{3/2}} .\quad}          \tag{16}
$$
La retirada se hace **por bloque**, y solo para los aciertos del propio bloque. Estas cuentas valen para familias de primos arbitrarias, y los conjuntos de grado alto se determinan antes de elegir pesos.

## 6. El experimento y la consecuencia para el corte

### 6.1. Clases libres

Mantengo $1/2<a<b\le3/5$, con $A,B$ disjuntas y una familia $C$ fija. Dados $p\in A$ y el sistema de clases, dejo elegir $\omega_{p,c}$ de módulo a lo sumo uno. Pongo
$$
       h_p^*(z)=\sum_{c\in C}\omega_{p,c}(1_{X_c}(z)-1/c).
$$
Uso $h_p$ igual a esta expresión retirando solo los aciertos contados por $D^1$. Por (3) y (16), en (10) se puede tomar
$$
  \Delta\ll L/K,\qquad F=D^0+s_C,\qquad T\ll\sqrt R/L^{3/2}.
$$
Por la multiplicidad a lo sumo dos de §4.3 se tiene, para cada pareja distinta y cada desplazamiento,
$$
 E_{x|p,y|q}|h_p^*(z)-h_p(z)|\le E_{x|p,y|q}D^1(z)\ll R/(K L).
$$
Así, para $G_{pq}$, $z$ como en §4.1, $r\ge1$,
$$
 \boxed{\quad
   \sum_{p,q}\alpha_p\beta_q
     \left|E_{x|p,y|q}G_{pq}(x,y)h_p^*(z)\right|^2
       \ll \frac{r R}{\sqrt K L} .\quad}                         \tag{17}
$$
En efecto, en (11) con la ganancia de §4.4 el último término da esa cota. Al dividir los dos primeros por $rR/(\sqrt K L)$ dan respectivamente
$O(\sqrt{R/K}/\sqrt L)$ y $O(L^{5/4}/R^{1/4})$, ambos decrecientes a cero. El cuadrado de la restitución de las marcas retiradas también es de orden menor. Se usó $Q=RK$. El supuesto de que $\omega_{p,c}$ no cambie con $q$ en (17) garantiza que la misma señal se usa en (9). Las matrices $G_{pq}$ sí pueden cambiar arbitrariamente con $q$ dentro de las condiciones indicadas. También se puede elegir la propia matriz para maximizar el miembro izquierdo en cada pareja.

En particular tómese $\omega_{p,c}=1$, $s_C$ acotado inferiormente por una constante positiva. Se sortean $p,q$ independientemente con los pesos de §2.3. Condicionadas las etiquetas hay dos leyes para $x,y$.

1. Sorteo uniforme e independiente en $X_p,X_q$.
2. El mismo sorteo con peso $D_C(z)$, normalizado para **cada** pareja.

Por (5) los normalizadores son $s_C+O(R L^3/K)$ uniformemente, de modo que son positivos para $M$ grande. Un observador ve $p,q$ y elige una prueba entre cero y uno en los dos sitios de rango a lo sumo $r$ para esa pareja. La diferencia absoluta de probabilidades de aceptación, incluso promediando los módulos condicionales, está acotada por
$$
           O\left(\sqrt{\frac{rR}{\sqrt K L}}+
                     \frac{R L^3}{K}\right).                       \tag{18}
$$
En efecto, se resta la media de la primera ley, se aplica (17) por Cauchy y se paga el error de normalización mediante (5). Sirve también con aleatoriedad independiente de los sitios por convexidad, fijando las monedas de los observadores. Un mensaje de la primera entrada con $r$ valores seguido por una decisión que ve la segunda y el mensaje tiene a lo sumo $r$ filas distintas con las monedas fijadas.

En consecuencia, una diferencia fija positiva exige
$$
              r\gg \frac{\sqrt K}{R} L
                  =\frac{M^{3/2}}{Q^{5/2}}L .                    \tag{19}
$$
Esto incluye el extremo $Q=M^{3/5}$, con solo ganancia logarítmica allí. El resultado para la primera entrada sola en cada pareja de §3.1 sigue requiriendo $b<3/5$ en su versión de error decreciente. Con ambos sitios y $G_{pq}$ de rango limitado se ha ganado una cota **en media**.


### 6.2. Filas del intervalo original

Fijo $1/e<u<v\le .37$. En $(n^u,n^v]$ tomo cuatro familias disjuntas de primos $P_*,A,B,C$, cada una con masa recíproca acotada inferiormente por una constante positiva, por ejemplo cuatro subintervalos con extremos potencias fijas de $n$. Elijo una clase de resto $a_p$ para cada primo del sistema en $[1,n]$. Sorteo $p_0\in P_*$ con probabilidad proporcional a $1/p_0$. En su fila
$$
        i\longmapsto z_0+(i-1)p_0,\qquad 1\le i\le M,
        \quad 1\le z_0\le p_0,\quad z_0\equiv a_{p_0}\pmod{p_0},
$$
se emplean las clases inducidas en los índices por $A,B,C$. Cada primo $q$ induce la clase $1+(a_q-z_0)p_0^{-1}\pmod q$. Se tiene $M=n/p_0+O(1)$. Esta es la reducción por filas de [B-336 §1](../umbral_filas/informe.md).

Se toma $Q=n^v$, con $1/2<a<u/(1-u)$ y $v/(1-v)<b<3/5$. Para $n$ grande, $M^a<n^u$ y $Q<M^b$ uniformemente. Condicionado en $p_0$, ejecuto los dos sorteos de §6.1, usando en las otras dos etiquetas pesos proporcionales a $1/p,1/q$. Los observadores conocen también $p_0$ y el sistema de clases, y se permiten signos y traslaciones propios de la terna. Por (18) y $M\gg n^{1-v}$, una ventaja fija en el promedio exige (1). De hecho se puede permitir cualquier $v<3/8$ en este paso escogiendo $b$ como se indica.

### 6.3. Qué demostraría un detector

Para un sistema de clases en el intervalo original, sea $w=n^{-1}\sum_{s=1}^n(D(s)-1)_+$, donde $D$ cuenta las clases de las cuatro familias. La media sobre $p_0$ de la fracción de índices de su fila en $U_C$ es a lo sumo
$$
     \frac{1+o(1)}{n\,s_{P_*}}
        \sum_{s=1}^n D_{P_*}(s)1_{\{D_C(s)>0\}}
           \le (1+o(1)) w/s_{P_*} .                               \tag{20}
$$
En esta fórmula los grados del sumatorio se toman en el intervalo original. El factor procede de $p_0 M=n+O(p_0)$ y la desigualdad puntual usa la disjunción de las familias. En cada fila el sorteo 1 da a $z\in U_C$ probabilidad igual a la fracción ocupada salvo $o(1)$ uniforme por (4) con $f=1_{U_C}$. El sorteo 2 da probabilidad uno.

Por tanto, si $w=o(1)$, la prueba $z\in U_C$ distinguiría las dos leyes con diferencia $1-o(1)$. Bajo la mezcla a partes iguales, cualquier aproximación de ese indicador con error de clasificación $\le 1/2-\eta$ para $\eta>0$ fijo tendría diferencia de probabilidades $\ge2\eta-o(1)$ entre las leyes. Por (1) exigiría rango al menos del orden allí indicado. Una aproximación de rango $o(n^{(3-8v)/2}\log n)$, válida para toda sucesión con $w\to0$, excluiría tales sucesiones. Entonces para las cuatro familias fijas existiría $\delta>0$ con $w\ge\delta$ uniformemente a partir de cierto tamaño, pues en caso contrario se podría tomar una subsucesión contradictoria. Se entiende la hipótesis de aproximación también a lo largo de subsucesiones.

Toda cobertura con corte fijo $c<1/e$ incluye las cuatro familias disponibles y al añadir clases no disminuye la pérdida. Su capacidad por unidad de longitud es $\log(1/c)+o(1)$ al usar una clase por primo disponible, por (3) de B-336. Debería valer $\log(1/c)\ge1+\delta$ en el límite. Por monotonía del problema en el corte, se obtendría $\limsup\varepsilon_n\le \exp(-1-\delta)<1/e$. La aproximación que pondría en marcha esta implicación **no está demostrada**. Las cotas sobre el rango solo expresan lo que costaría distinguir las leyes.


## 7. Ensayos que separan las hipótesis

### 7.1. Si se revela el primo del acierto

Se podría intentar explotar que, para cada primo del resultado, los dos sumandos satisfacen una congruencia. Mantengo disjuntos $A,B,C$ y a $p,q$ conocidos. En la ley 2 revelo además $c$ uniforme entre los $D_C(z)$ aciertos. En la ley 1 doy una etiqueta independiente de $x,y$ en $C$, por ejemplo con peso proporcional a $1/c$. Incluso se permite darle exactamente la marginal de la ley 2 para $p,q$ dados.

Para cada $p,q,c$ y cada $y$ conocido, la lista
$$
      I_c(y)=\{x\in X_p:\epsilon x+\epsilon' y+t\bmod M\in X_c\}
$$
tiene tamaño a lo sumo dos. El representante en $[1,M]$ se obtiene en a lo sumo dos tramos de $x$ y en cada tramo la condición fija $x$ módulo $pc>M$. Elijo signos $\xi_x$ independientes uniformes. Pongo $g(y)$ igual a la media de $\xi_x$ en la lista, cero si está vacía. Con los signos fijados, el producto $\xi_x g(y)$ tiene rango a lo sumo uno. En esperanza sobre los signos, en la ley 2 da al menos $1/2$ porque $x$ pertenece a la lista. En la ley 1 da a lo sumo $1/k_p$, al promediar primero en el $x$ uniforme que ignora la etiqueta. Se pueden fijar los signos con una diferencia al menos igual a la esperada. La prueba $(1+\xi_x g(y))/2$ tiene rango a lo sumo dos y ventaja al menos $1/4-1/(2k_p)$, con un único bit sobre $x$. El acierto comunicado facilita mucho el problema. No se puede presentar esta prueba como una de las de (18), aunque las etiquetas tengan exactamente la misma marginal.

### 7.2. Si se repite el primo de entrada

Tomo $Q=M^b$, $1/2<a<b<2/3$, $p=q\in(Q/2,Q]$, una familia $C$ de masa positiva disjunta de $\{p\}$ que contenga a todos los otros primos de $(Q/2,Q]$, y todas las clases de $C$ pasando por $z_*=1$. Para $z=x-y+z_*$ la diagonal sola da $E_{x|p,y|p} D_C(z)\ge |C|/k_p\gg R/L$, que crece sin cota. Se usó el teorema de los números primos en la franja diádica. Falla (5) con (3) si se omite la distinción de etiquetas. La singularidad puede venir de un único sitio.

### 7.3. Relevo

La cuestión pendiente es si, en una sucesión de pérdida ínfima, es posible aprovechar **información parcial del tercer primo** sin que se comunique el acierto. Un primer paso es comparar (17) para pesos separados en un número pequeño de grupos con la prueba de §7.1 para la unión de las listas dentro de cada grupo. Hay que medir la pérdida de correlación por las listas espurias y conservar el orden de las elecciones. Una prueba que solo funcione con la etiqueta elegida después de observar $z$ no dará la implicación de §6.3.

La prueba es escrita. La comprobación de ejemplos finitos comprueba identidades y detecta usos indebidos de las hipótesis, sin certificar las estimaciones asintóticas. No se ha modificado la cota de primer orden.

### 7.4. Reproducción

Partí de la ficha B-352, el estado, el obstáculo y los relevos del lote. Además de las fuentes fijadas en la ficha usé [B-253](../copias_filas/alcance.md) para el argumento de copias del §5. La identidad de la copia en el encabezado fija los archivos. Huellas SHA-256 principales en esa versión

| Fuente de producción | Informe | Programa |
|---|---|---|
| B-253 | 3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1 | aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4 |
| B-336 | acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756 | 9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692 |
| B-339 | 6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7 | 6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793 |
| B-351 | 067c35ed4e3d7d55c5d03f193e5a938e27da17b0592a1a1de63125828eaf1f5e | 2aa7b686ee699470a291d0529f953113345dc20c3cd90d0863e75b720a05854a |

También se cotejó el alcance de B-342, SHA-256 fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897. Reproduje los programas de estos cinco antecedentes y el propio, con y sin optimización, en modo positivo y con la mutación, códigos 0 y 10. En la copia de trabajo del lote usé

~~~sh
f=research/packets/sumas_en_fila
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

El [programa](verificar.py), SHA-256 a229a7db4a27b16c28b172c990090b5c95df614c8ab92876d7825a9273b3fa74, separa los exponentes, los recuentos en las copias, las correlaciones y las listas. Se probaron 17 760 sumas con signos y traslaciones. La primera batería con primos de salida 23, 29 y 31 nunca daba dos candidatos, por lo que se incluyó también 17 con la pareja 13, 19. En 342 ensayos con aciertos se promediaron todas las tablas de signos. La mutación repite el primo 11 en ambas entradas y el programa la detecta al hallar seis parejas para un mismo resultado con $M=60$.

~~~text
CONTROL_OK 1/50 (754, 4706, 10929, 93386, 40962) (8, 28758) (17760, 2, 342)
VIOLATION: más de dos parejas 11 11 1 1 0 6
~~~
