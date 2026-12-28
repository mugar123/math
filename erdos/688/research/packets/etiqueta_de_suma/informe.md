# B-354 · Cuánta información del primo de la suma se puede aprovechar

Orquestador de Codex, lote 257, 28 de diciembre de 2026 UTC. Base de reserva 70353a5e2da5198a0eebf759e484f8c6bdd8e2d5, rama r20/etiqueta_de_suma en ac7a56be30b236c4bec604d8f030e42d49816c45, versiones 153/15/319. Prueba escrita de autor.

## 1. Pregunta y respuesta

En un intervalo de tamaño $M$ tomo dos progresiones de primos $p$ y $q$. Elijo independientemente un sitio $x$ en la primera y otro $y$ en la segunda. En un segundo experimento doy peso a los aciertos de una tercera familia de primos en su suma. El observador ve **solo $y$ y un mensaje sobre el primo del acierto**. Puede conocer de antemano todas las clases, $p,q$, los signos y el desplazamiento de la suma. En el primer experimento se le da un mensaje de un primo independiente. Se busca la máxima diferencia de probabilidades de aceptación entre ambos.

El ensayo inicial era comunicar el grupo del primo en una partición al azar y contar qué primeros sitios eran posibles. Una posible refutación de su optimalidad era usar un grupo que preservase una frecuencia muy concreta de $y$. En efecto, se obtienen umbrales distintos.

* Para $p=M^{i+o(1)}, q=M^{j+o(1)}$ y una franja intermedia completa de primos $M^u<c\le M^v$, con
$$
                 \tfrac12<i<u<v<j<\tfrac35,
$$
sea $J=M^{\lambda+o(1)}$ el número de valores del mensaje. Entre **todas** las reglas que asocian un valor a cada primo $c$ antes de conocer los sitios, la diferencia óptima de probabilidades converge a
$$
 \boxed{\quad \frac{\log(v/d)}{\log(v/u)},\qquad
                d=\min(v,\max(u,\,2-i-j-\lambda)).\quad}              \tag{1}
$$
La convergencia es uniforme en las clases, los signos y la traslación. Vale también en los extremos $\lambda=2-i-j-v,2-i-j-u$. Para una ventaja fija positiva hay que superar en el exponente $2-i-j-v$. El límite es uno a partir de $2-i-j-u$.
* Para una partición al azar independiente de las clases, comunicando únicamente el grupo a que pertenece $c$, el exponente de transición es $1-i$. En esta parte se permite además que quien ve $x$ envíe un segundo mensaje a quien ve $y$, **sin conocer el valor comunicado sobre $c$**. Si dispone de $r$ opciones, el umbral del efecto del grupo aleatorio es el producto $rJ$ del orden de $|X_p|$. El segundo mensaje por sí solo puede permitir ya una distinción. Se especifica en §5 qué se controla en ese caso.
* En las filas del #688 con los exponentes respectivos $t_0,t_1,t_2,t_3$ del primo de la fila, los dos primos visitantes y el extremo superior de la franja intermedia, el primer umbral en potencias de $n$ es $2-2t_0-t_1-t_2-t_3$. El del grupo al azar con $r=1$ es $1-t_0-t_1$. El §6 examina qué se puede probar cuando **nadie recibe el primo del acierto**.

Se llega al criterio de (1) usando que, a igualdad de $c$, las posiciones del segundo sitio se concentran en una sucesión de arcos modulares. Se puede comunicar **cuál de una lista pequeña de ondas** toma valores previsibles en casi todas ellas. Para la necesidad del mismo exponente se estima una suma de dilataciones de la transformada de Fourier del observador, después de quitar su media. Este argumento permite observadores arbitrarios de $y$, no solo ondas.

El problema de las clases libres sigue abierto. Comunicar algo del acierto añade una entrada que no suministra una cobertura. Los resultados describen la magnitud de este añadido. No demuestran por sí solos que una proporción fija del intervalo se pierda en solapamientos.

## 2. Sorteos y estimaciones de base

### 2.1. Notación

Tomo $I=\{1,\ldots,M\}$ identificado con los representantes de $\mathbb Z/M\mathbb Z$. Fijo $1/2<a<b<3/5$ y primos distintos $p,q$ en $(M^a,M^b]$. Sean $C$ otros primos en ese intervalo, con
$$
       s=\sum_{c\in C}1/c\asymp1 .
$$
En (1) se toma $a<i$ y $b>j$. Para cada primo $d$ se elige una clase y se escribe
$$
 X_d=I\cap(a_d+d\mathbb Z),\qquad
 X_p=\{x_0+p l:0\le l<k\},\quad X_q=\{y_0+q m:0\le m<L\}.
$$
Aquí $k=M/p+O(1)$, $L=M/q+O(1)$. En este informe $L$ es una longitud. Se usa $\mathcal L=\log M$ para el logaritmo. Fijados $\epsilon,\epsilon'\in\{-1,1\},t\in\mathbb Z$ pongo
$$
     z=\epsilon x+\epsilon' y+t\bmod M,\quad
     B_c(x,y)=1_{X_c}(z),\quad D(z)=\sum_{c\in C}1_{X_c}(z).
$$
Cada celda $(x,y)$ se representa por sus índices $l,m$. Uso $E$ para media uniforme de celdas, y $E_x,E_y$ para las respectivas medias. Sean
$$
 S_c=\sum_{x,y} B_c(x,y),\quad S=\sum_c S_c,\quad w_c=S_c/S,\quad
 w'_c=1/(cs).
$$

* Ley 0. Se sortean $x,y$ independientemente y uniformemente. Se saca un $c$ independiente con distribución $w$.
* Ley 1. Se elige una de las $S$ ternas $(x,y,c)$ con $B_c(x,y)=1$, uniformemente. Equivale a dar peso $D(z)$ a la celda y sortear después entre los primos activos.

En ambas leyes $c$ tiene la misma distribución. Se fija un código $g:C\to[J]$ con $[J]=\{1,\ldots,J\}$. Cada receptor puede escoger cualquier función de aceptación $F_{g(c)}(y)\in[0,1]$. La ventaja es la diferencia absoluta de probabilidades de aceptación. Su máximo es la distancia de variación total, mitad de la suma de las diferencias absolutas entre masas. También se permiten monedas comunes independientes de la muestra. Para acotar una ventaja máxima basta fijarlas. En (1) se maximiza tanto sobre $g$ como sobre los $F_h$.

### 2.2. Error de las masas por primo

Escribo $R=M^{2b-1}$, $K=M^{1-b}$. Para todo rectángulo de intervalos de índices $V$ se cumple
$$
   \sum_{c\in C}\left| E1_V(B_c-1/c)\right|
           \ll R\mathcal L^3/K=\rho,\qquad
        S/(kL)=s+O(\rho),\qquad \sum_c|w_c-w'_c|\ll\rho .           \tag{2}
$$
La primera es la versión por intervalos de [B-352 (5)–(6)](../sumas_en_fila/informe.md). Doy la justificación para no depender de una estimación con retirada de clases ni de la revisión de sus otros resultados.

Para cualesquiera coeficientes $|\omega_c|\le1$ sea
$h=\sum_c\omega_c(1_{X_c}-1/c)$ en el grupo de orden $M$. Escribo $e(\alpha)=\exp(2\pi i\alpha)$ y $\widehat h(\xi)=M^{-1}\sum_{s'=1}^M h(s')e(-\xi s'/M)$. Por la suma geométrica, al desarrollar en los caracteres no constantes $d/c$ de cada primo de $(P,2P]$ el coste en cada frecuencia es a lo sumo
$$
    \frac1P\sum_{c,d}\min\big(1,1/(2M\|d/c-\xi/M\|)\big)
      \ll 1/P+P\mathcal L/M.
$$
Aquí $1\le d<c$ y $\|\cdot\|$ indica distancia al entero más próximo. Las fracciones están separadas por $1/(4P^2)$ y se ha sumado por distancias a ambos lados. Sumando en bloques de razón dos se obtiene $\|\widehat h\|_\infty\ll\mathcal L/K$. Esto vale también en frecuencia cero.

La media en $x$ de una onda de frecuencia $\xi$ restringida a cualquier intervalo de los índices y dividida por $k$ en vez de por la longitud restringida tiene módulo a lo sumo
$W_p(\xi)=\min(1,p/(M\|p\xi/M\|))$. Análogamente para $q$. Se tiene
$$
   \sum_{\xi\bmod M} W_p(\xi)\ll p\mathcal L,\qquad
   \sum_{\xi\bmod M} W_p(\xi)W_q(\xi-\theta)
       \ll (1+pq/M)\mathcal L^2
       \qquad(\theta\in\mathbb R).                                  \tag{3}
$$
En efecto, para cada potencia de dos $H$ de uno al primer valor $\ge M/p$, se usan arcos de radio $H/M$ alrededor de los múltiplos de $1/p$, de coste $O(1/H)$ por nivel. Para $q$ tomo el nivel $H'$ con sus centros trasladados. Las diferencias entre los centros son distintas y equiespaciadas con paso $1/(pq)$. Hay $O(1+pq(H+H')/M)$ parejas de arcos que se tocan y cada intersección contiene $O(\min(H,H'))$ puntos de la malla. Esto prueba (3). La inversión, aun con ambos signos, y la elección de las fases $\omega_c$ para tomar los módulos dan (2).

En particular se puede cambiar en la ley 0 el sorteo de $c$ a $w'$ con error $o(1)$ en cualquier observación. En el resto del informe las constantes de comparación pueden depender de $a,b$ y de las cotas sobre $s$, con uniformidad en los demás datos si no se indica otra dependencia.

### 2.3. Si no se sabe nada sobre $c$

Para cualquier $\omega$ como antes se tiene
$$
       E_y|E_x h(z)|^2\ll (\mathcal L/K)^2 p R\mathcal L^3
                               \ll M^{5b-3}\mathcal L^5=o(1).          \tag{4}
$$
Se expande el cuadrado en frecuencias $\xi,\zeta$ y se suman los módulos. Además del factor $\|\widehat h\|_\infty^2$, se paga $\sum_{\xi,\zeta} W_p(\xi)W_p(\zeta) W_q(\xi-\zeta)$. Se suman primero los dos últimos factores en $\zeta$ por (3) y después el primero. En particular, tomando todos los pesos uno y usando (2), para cada $p,q$ la ventaja de ver $y$ solo es $o(1)$. Intercambiando los primos se obtiene lo mismo al ver solo $x$.

Finalmente
$$
 \sum_x B_c(x,y)\le 2,\qquad \sum_y B_c(x,y)\le 2,\qquad
 k\sum_c w_c^2\ll M^{1-2a}+\rho .                                    \tag{5}
$$
Para la primera, dado $y$, al tomar el representante de la suma hay a lo sumo dos tramos de $x$ y en cada uno se fija $x$ módulo $pc>M$. La segunda se obtiene análogamente. Por ello $\max w_c\le 2L/S\ll1/k$. Para la tercera se usa $\sum w_c^2\le\max w'_c+\max w_c\sum|w_c-w'_c|$ y (2).


## 3. Cuánto se puede detectar con cualquier código

Para este apartado supongo que $p<c<q$ para todo $c\in C$. Empezaré con una subfamilia $C_0$ en $P<c\le2P$, de modo que si no está vacía tenemos $p\le2P$ y $P\le q$. El bloque puede estar incompleto.

### 3.1. Los argumentos de las ondas

Para cada $c$ sea $\bar p$ el inverso de $p$ módulo $c$ y sea
$$
          \theta_c=q\bar p/c\bmod 1,\qquad H_0=P/k .
$$
En cualquier arco de longitud $1/(H L)$, si $H\ge H_0$, hay a lo sumo
$$
              O(q/p) \text{ valores de } c\in C_0
                       \text{ con }\theta_c\text{ en el arco}.          \tag{6}
$$
En efecto, si $b_c$ representa $q\bar p$ módulo $c$ en $[0,c)$, tenemos
$$
       p b_c=q+t_c c,\qquad p\theta_c=q/c+t_c,\qquad
                   t_c c\equiv -q\pmod p .
$$
Se parte el arco si pasa por cero. En cada parte $t_c$ recorre un intervalo de longitud a lo sumo $p/(H L)+q/P\ll q/P$, dado que $pk\asymp qL\asymp M$. Hay $O(q/P)$ enteros posibles y cada uno, al ser no nulo módulo $p$, determina $c$ módulo $p$. Esos $c$ son a lo sumo $1+P/p=O(P/p)$. Queda (6), incluyendo las repeticiones si las hubiese.

### 3.2. Una estimación para dilataciones

Para $|f(m)|\le1$ en $0\le m<L$, con ceros donde se desee, sea
$$
     A(\theta)=L^{-1}\sum_{0\le m<L} f(m)e(m\theta).
$$
Para un conjunto de enteros $\mathcal H\subset\{1,\ldots,H\}$, $H\ge H_0$ entero, $H\le4M$, y cualquier $\eta>0$, existe una constante absoluta $C_1$ tal que
$$
  \sum_{c\in C_0}
     \left(\sum_{h\in\mathcal H}|A(h\theta_c)|
                   - C_1 H/\sqrt L\right)_+^2
             \ll_\eta M^\eta(q/p) H^2 .                              \tag{7}
$$
Se admite también cambiar todas las $\theta_c$ por sus opuestas.

En el círculo con medida de probabilidad sea $\Phi_N(t)=N^{-1}|\sum_{d=0}^{N-1}e(dt)|^2$ el núcleo de Fejér. Sus coeficientes son $(1-|h|/N)_+$. Por ello $2\Phi_{2L}-\Phi_L$ reproduce por convolución todo $A$ anterior. El polinomio trigonométrico
$$
       V=|A|*(2\Phi_{2L}+\Phi_L)
$$
tiene grado $\le2L$, satisface $V\ge|A|$, y $\|V\|_2\le3\|A\|_2\le3/\sqrt L$ por Cauchy o por la desigualdad triangular para las traslaciones. En particular $\widehat V(0)\le3/\sqrt L$. Quito su media **antes de sumar las dilataciones** y escribo
$$
       G(\theta)=\sum_{h\in\mathcal H}
                     (V(h\theta)-\widehat V(0)).
$$
Para cada frecuencia entera $d\ne0$, se tiene
$$
 \widehat G(d)=\sum_{h\in\mathcal H,\,h\mid d}\widehat V(d/h).
$$
Solo aparecen $|d|\le2HL\ll M^2$, con $O_\eta(M^\eta)$ divisores. Para recordar la cota, para cualquier $\delta>0$ en los primos $\ell\ge2^{1/\delta}$ se tiene $m+1\le 2^m\le\ell^{m\delta}$, y para cada primo menor el máximo de $(m+1)/\ell^{m\delta}$ es finito. Basta multiplicar y tomar $\delta$ suficientemente pequeño. Así Cauchy y Parseval dan
$$
       \int |G|^2\ll_\eta M^\eta H\|V\|_2^2
                         \ll_\eta M^\eta H/L.                         \tag{8}
$$

Para cada muestra $\theta_c$ tomo un arco de longitud $1/(HL)$ centrado en ella. Su valor de $|G|^2$ está acotado por la media en el arco más la integral allí de $2|GG'|$. Los arcos tienen multiplicidad $O(q/p)$ por (6). Al sumar se usa $\|G'\|_2\le4\pi H L\|G\|_2$, por el grado. Resulta
$$
          \sum_{c\in C_0}|G(\theta_c)|^2
                   \ll (q/p) HL\int |G|^2 .
$$
Con (8) se obtiene (7) para $C_1=3$. Contar los posibles $h$ sin separar la media perdería el ahorro de los divisores.

### 3.3. De las dilataciones a cualquier decisión sobre $y$

Sea $V_0$ un rectángulo de intervalos de índices en el que el representante de la suma usa siempre la misma corrección $-d M$. Para una sola función $|F(y)|\le1$ se desarrolla la clase en caracteres módulo $c$. Multiplicando la congruencia por $\epsilon\bar p$ se llega a
$$
     l+\epsilon\epsilon' q\bar p\, m
       \equiv \epsilon\bar p(a_c-\epsilon x_0-\epsilon' y_0-t+d M)
                         \pmod c .
$$
El término de frecuencia cero se cancela al restar $1/c$. La media en $l$ de la onda de índice $h$ en el intervalo del rectángulo, dividida por $k$, tiene módulo $\le\min(1,P/(k|h|))$ para $0<|h|\le c/2$. En la otra coordenada tomo $A$ de §3.2 con $f$ dado por $F$ y el corte en $m$. Entonces
$$
 \left|E\,1_{V_0} F(y) (B_c(x,y)-1/c)\right|
 \le\frac1c \sum_{0<|h|\le c/2}\min(1,H_0/|h|)
                     |A(\epsilon\epsilon' h\theta_c)| .              \tag{9}
$$
En el lado derecho se pueden ampliar los índices positivos y negativos, por separado, hasta el primer extremo de la forma $H=2^z\lceil H_0\rceil$, $z\ge0$, con $H\ge P$. Aquí $H_0\to\infty$ por $a>1/2$. Se divide en los correspondientes bloques diádicos, empezando en uno, con peso $\ll H_0/H$ en cada bloque.

Para cada una de las $J$ funciones $F_j$ aplico (7) en un bloque. En cada $c$ sumo primero la parte $3H/\sqrt L$ **una sola vez**, y para el exceso tomo el máximo sobre las $J$ funciones. La suma de los cuadrados de los máximos está acotada por la suma sobre las funciones de las cotas de (7). Como $|C_0|\le2P$, Cauchy da, incluyendo el peso y $1/c$, a lo sumo
$$
   O_\eta\left(\frac{H_0}{\sqrt L}
             + M^{\eta/2} H_0\sqrt{\frac{J q}{P p}}\right).
$$
La segunda parte sin $M^{\eta/2}$ es $\asymp\sqrt{J p q P/M^2}$. La primera está acotada por $O(M^{(5b-3)/2})$. Tras los dos signos y los $O(\mathcal L)$ bloques de frecuencias se obtiene para todo $\eta>0$
$$
  \sum_{c\in C_0}\max_{1\le j'\le J}
       \left| E1_{V_0} F_{j'}(y)(B_c-1/c)\right|
      \ll_\eta M^\eta
          \left(M^{(5b-3)/2}+\sqrt{\frac{J p q P}{M^2}}\right).         \tag{10}
$$
La estimación es uniforme en las clases, en el rectángulo y en las funciones. En particular las funciones pueden elegirse conociendo todos los datos del sistema.

### 3.4. Las vueltas y los bloques que quedan por debajo del umbral

Divido cada intervalo de índices en $B$ partes consecutivas de longitudes que difieren a lo sumo en uno, con $B$ fijo. Los rectángulos con más de una corrección módulo $M$ tienen área relativa conjunta $O(1/B)+o(1)$. En efecto, en un bloque de índices del primer sumando el intervalo de valores cambia en $\le M/B+O(p)$ y en un bloque del segundo en $\le M/B+O(q)$. Los rectángulos que atraviesan una frontera están a distancia $O(M/B+p+q)$ de ella en la suma entera. Para cada primer sitio hay $O(L/B+1)$ segundos sitios allí para $M$ grande con $B$ fijo, y hay un número acotado de fronteras. Por (2) el coste de todos esos rectángulos en la suma de módulos es $O(1/B)+O(B^2\rho)+o(1)$, pues se puede mayorar por $B_c+1/c$.

Supóngase que $C_-$ es cualquier parte de $C$ en la que
$$
                   J p q c/M^2\le M^{-\delta}                       \tag{11}
$$
para un $\delta>0$ fijo. Se divide en $O(\mathcal L)$ bloques como en §3.1. En los rectángulos sin frontera se suma (10) con $\eta$ suficientemente pequeño. Para cada $B$ fijo esto tiende a cero. Dejando crecer después $B$ se concluye
$$
      \sup_{g,F}\sum_{c\in C_-}
             \left|E F_{g(c)}(y)(B_c-1/c)\right|=o(1).               \tag{12}
$$
Por (2), la contribución de $C_-$ a la diferencia entre las leyes es $o(1)$, pues se divide por $S/(kL)$ y se reemplaza $1/c$ por $S_c/(kL)$ en el término de la ley 0. No se presupone que los grupos sean iguales en tamaño ni que los primos de $C_-$ formen grupos por separado.


## 4. Construir un código en el otro lado del umbral

Sea ahora $C_+$ una parte de $C$ en la que para algún $\delta>0$ fijo
$$
                   J p q c/M^2\ge M^\delta .                           \tag{13}
$$
Construyo $g$ y un receptor que anulan la aceptación en los demás primos y dan diferencia de probabilidades
$$
                      \sum_{c\in C_+}w_c-o(1).                         \tag{14}
$$
El extremo inferior es el importante. El valor sin el error es además el máximo posible si solo se cobra en $C_+$.

### 4.1. Muchas frecuencias para cada primo

Fijo un entero $N\ge10$, $\gamma=N^{-3}$, $D=N^2$. Los límites se toman con $N$ fijo antes de dejarlo crecer. En cada bloque $P<c\le2P$ de $C_+$ descarto un primo $c$ si para algún entero
$$
      1\le u'\le 2NP/k\quad\text{se tiene}\quad
                           \|u'\theta_c\|\le 2D/L .                     \tag{15}
$$
Esto implica $c\mid q u'-p v'$ para algún entero $|v'|\le4DP/L$. El entero $q u'-p v'$ no se anula porque $p\nmid q$ y $u'<p$ para $M$ grande. Tiene módulo $O_N(M^2)$ y por ello un número acotado de divisores primos mayores que $M^a$. Se descartan $O_N(P^2/(kL))$ primos en el bloque, ya que $P/k,P/L\to\infty$. Su masa recíproca sumada en todos los bloques es $O_N(M^{3b-2}\mathcal L)=o(1)$. Por (2) el coste en la ley 1 también es $o(1)$.

Para cada $c$ que queda tomo $H_c=\lfloor\gamma c/k\rfloor$ y
$$
            \mathcal A_c=\{1\le h\le H_c:\|h M\bar p/c\|\le\gamma\}.
$$
Entonces $|\mathcal A_c|\gg_N c/k$. En efecto, se reparten las $H_c+1$ partes fraccionarias de $hM\bar p/c$, $0\le h\le H_c$, en $N^3$ intervalos de longitud $\gamma$. Cauchy da al menos $((H_c+1)^2/N^3-(H_c+1))/2$ parejas no ordenadas en un mismo intervalo. Cada diferencia positiva se usa a lo sumo $H_c+1$ veces. Se tiene $H_c\to\infty$ uniformemente para $N$ fijo.

Si $B_c(x,y)=1$, para todo $h\in\mathcal A_c$ vale
$$
      \|\epsilon\epsilon' h\theta_c\,m-\phi_{c,h}\|\le3\gamma,
      \qquad
      \phi_{c,h}=h\epsilon\bar p
               (a_c-\epsilon x_0-\epsilon' y_0-t+d_0 M)/c .             \tag{16}
$$
Aquí $d_0$ es la menor corrección entera de la suma para todas las celdas, de modo que el verdadero $d$ en §3.3 cumple $0\le d-d_0\le2$. Se usa la congruencia del §3.3. El término $h l/c$ cuesta a lo sumo $\gamma$, y la variación de la corrección cuesta a lo sumo $2\gamma$ por la definición de $\mathcal A_c$. La fase no depende de la celda. La condición sobre la corrección es necesaria para que la misma prueba funcione en todas las vueltas.

### 4.2. Una lista común y el receptor

Redondeo cada frecuencia $\epsilon\epsilon' h\theta_c$ al múltiplo más cercano de $1/T$ módulo uno, con $T=\lceil L/\gamma\rceil$, y la fase a la malla de paso $\gamma$. Para un mismo $c$ los puntos de frecuencia redondeados $\beta$ son todos distintos, por (15) aplicado a diferencias de índices. Además
$$
        \|d'\beta\|\ge D/L\qquad (1\le d'<N).                         \tag{17}
$$
En efecto, $d'h\le 2NP/k$ y el coste del redondeo es $\le N\gamma/L$. Se necesitan también los múltiplos de la frecuencia para obtener ventaja próxima a uno.

Tomo una lista de $\lfloor(J-1)/N^3\rfloor$ puntos de la malla de frecuencias sorteados uniformemente con reposición. Un valor del mensaje dice qué elemento de la lista se usa y cuál es la fase redondeada $\psi$ entre las $N^3$ posibilidades. Reservo además un valor para rechazar. Cada $c$ considerado tiene probabilidad de no disponer de frecuencia en la lista a lo sumo
$$
      \exp(-c_N J c/(k L))=o(1)                                      \tag{18}
$$
para alguna constante $c_N>0$, pues el porcentaje de puntos útiles es $\gg_N c/(kL)$ y se cumple (13). La cota es uniforme, e incluso permite una unión de eventos sobre todos los primos. Fijo una lista que sirva para todos los $c$ considerados y para cada uno elijo una de sus frecuencias disponibles y la fase correspondiente. Los primos descartados o exteriores a $C_+$ reciben el valor de rechazo.

Para un mensaje que indique $\beta,\psi$, el receptor, conociendo $m$, acepta con probabilidad
$$
           \left|\frac1N\sum_{d'=0}^{N-1}
                           e\big(d'(\beta m-\psi)\big)\right|^2 .
$$
En la ley 1, por (16) y los redondeos, $\|\beta m-\psi\|\le5\gamma$, de modo que acepta con probabilidad $1-O(N\gamma)$. En la ley 0, dada la etiqueta, $m$ es uniforme. Al desarrollar el cuadrado la diagonal da $1/N$ y las demás frecuencias tienen media de módulo $\le1/(2D)$ por (17). Por tanto la diferencia global es al menos
$$
     \left(1-O(N\gamma+N^{-1}+D^{-1})\right)
                    \sum_{c\in C_+}w_c-o_N(1)
$$
donde el último término tiende a cero con $M$ para cada $N$. Dejando crecer $N$ se obtiene (14). El sorteo de la lista solo se usó para justificar la existencia de un código fijo. Esta lista de frecuencias se elige conociendo los dos primos visitantes.

### 4.3. El límite

Para la franja completa $M^u<c\le M^v$ y $i,u,v,j$ de §1, todo primo con $\log_M c<2-i-j-\lambda-2\delta$ cumple (11) a partir de cierto tamaño, y todo primo con $\log_M c>2-i-j-\lambda+2\delta$ cumple (13). Por (12), la parte baja no aporta una ventaja apreciable. La parte restante aporta como máximo su propia probabilidad, pues la marginal de $c$ es idéntica en los dos sorteos. Por (14) se alcanza la masa de la parte alta salvo $o(1)$. Las masas de los subintervalos con extremos fijos se calculan con (2) y $\sum_{M^\alpha<c\le M^\beta}1/c=\log(\beta/\alpha)+o(1)$ para $\alpha<\beta$ positivos fijos, como en [B-336 (3)](../umbral_filas/informe.md). Al hacer $\delta\downarrow0$ se obtiene (1), incluidos los extremos. Solo se usa que $\log_M p,\log_M q,\log_M J$ tienden a los valores indicados. Las estimaciones anteriores son uniformes para todos los valores separados del umbral por el margen fijo correspondiente.


## 5. Qué ocurre con una agrupación al azar

Mantengo los supuestos de §2.1, sin exigir $p<c<q$. Ahora $g(c)$ se elige independiente y uniforme en $[J]$ para cada $c$. Los observadores conocen la tabla completa de $g$ **antes** de diseñar su estrategia. Las clases y los parámetros del experimento se fijan **antes del sorteo de la tabla**.

Quien ve $x$ puede mandar $f(x)\in[r]$, donde $f$ puede depender de la tabla pero no del valor $g(c)$ de la muestra. Quien ve $y$ recibe ambos mensajes. Sean $A_{r,J}(g)$ la mayor ventaja de este procedimiento y $A_{r,1}$ la mayor ventaja cuando se oculta del todo el mensaje del primo. No hace falta que $f$ sea equilibrada. Se puede tomar $r\le k$ porque solo hay $k$ argumentos posibles. Los resultados son los siguientes.

* Con probabilidad tendiendo a uno,
$$
 0\le A_{r,J}(g)-A_{r,1}\ll\sqrt{rJ/k}+o(1).                         \tag{19}
$$
* Si $r=o(k)$ y $rJ/k\ge\lambda_0>0$, existe $\eta_0>0$ independiente del tamaño tal que, con probabilidad tendiendo a uno,
$$
                  A_{r,J}(g)\ge\eta_0 .                               \tag{20}
$$
Si $r=o(k)$ y $rJ/k\to\infty$ se obtiene $A_{r,J}(g)\to1$ en probabilidad.

Así, cuando $A_{r,1}=o(1)$, la escala del efecto de los dos mensajes juntos es $rJ\asymp k$. En particular para $r=1$ esta premisa siempre se cumple por (4). Para $r>1$ no se puede atribuir a la tabla una ventaja que se consiga ya con el primer mensaje. Las probabilidades anteriores son uniformes en los datos prefijados. Esto no significa que una única tabla deba funcionar para todas las elecciones de las clases después de verla.

### 5.1. Una estimación uniforme sobre los primeros mensajes

Fijada una aplicación $f$, bajo la ley 1 sean $n_{m,y,c}$ los números de sitios $x$ con $f(x)=m$ y $B_c(x,y)=1$. Pongo $n_{m,y}=\sum_c n_{m,y,c}$. Para abreviar, en este apartado $m$ denota el primer mensaje y no el índice de $y$. Por (5) los $n_{m,y,c}$ son a lo sumo dos. La distancia de variación total entre la observación de la ley 1 y su versión con el grupo sustituido por un número uniforme independiente es
$$
      T_f(g)=\frac{1}{2S}\sum_{m,y,h}
            \left|\sum_c n_{m,y,c}(1_{\{g(c)=h\}}-1/J)\right| .
$$
Por independencia, la varianza de la suma interior es a lo sumo $2n_{m,y}/J$. Tomando medias y aplicando Cauchy a la suma de $\sqrt{n_{m,y}}$ queda
$$
        \mathbb E_g T_f(g)\le \sqrt{\frac{r L J}{2S}}
                           \ll\sqrt{rJ/k}.                            \tag{21}
$$

Si cambia una sola entrada $g(c)$, $T_f$ cambia a lo sumo $w_c$. Uso la siguiente forma de la desigualdad de diferencias acotadas. Para una función $T$ de elecciones independientes, cuyos cambios en la coordenada $c$ cuesten a lo sumo $v_c$, se tiene
$$
         \mathbb P(T-\mathbb ET\ge t)
              \le \exp\left(-2t^2/\sum_c v_c^2\right).                 \tag{22}
$$
Para comprobarla se revelan las entradas sucesivamente. Cada incremento de la media condicional tiene media condicional cero y recorrido de longitud a lo sumo $v_c$. Para una variable de media cero en un intervalo de longitud $v$, el logaritmo de su función generatriz exponencial tiene valor y derivada nulos en cero, y segunda derivada a lo sumo $v^2/4$, pues es una varianza bajo una reponderación en el mismo intervalo. Integrando dos veces y multiplicando las cotas condicionales se obtiene $\mathbb E\exp(\lambda(T-\mathbb ET))\le\exp(\lambda^2\sum v_c^2/8)$. La optimización da (22). Lo mismo vale para $-T$.

Hay a lo sumo $r^k$ primeros mensajes como funciones. Por (5) y (22), con $t=M^{-\xi}$ para $0<2\xi<\min(2a-1,2-3b)$, la probabilidad de que algún $f$ supere (21) más $t$ es a lo sumo
$$
       \exp\big(k\log r-2t^2/\sum_c w_c^2\big)=o(1).
$$
Este paso permite que los observadores elijan $f$ después de ver la tabla. Para la ley 0 solo hay que comparar la distribución del grupo de un primo independiente de ley $w$ con la uniforme. La distancia tiene esperanza a lo sumo $\sqrt{J\sum w_c^2}/2$ por el mismo cálculo de varianza. Es $o(1)$ si $J\le k$ por (5). En ese caso la desigualdad triangular entre ambas leyes, pasando por sus versiones de grupo uniforme independiente, da (19) con probabilidad tendiendo a uno. Para $J>k$ la cota es trivial. El receptor puede ignorar siempre el segundo mensaje.

### 5.2. Una prueba por listas que alcanza la escala

Fijo una partición $f$ de $X_p$ en $r$ grupos de cardinal a lo sumo $d'=\lceil k/r\rceil$. Para cada $(m,y)$ defino
$$
   T(m,y)=\{c:\exists x\in X_p,\ f(x)=m,\ B_c(x,y)=1\}.
$$
Escribo $\mathbb E_0$ para la esperanza de $(m,y)$ con $x,y$ uniformes e independientes. Por conteo,
$$
 \mathbb E_0|T(m,y)|\le \frac{d' S}{k L}\ll k/r,\qquad
 \mathbb P_0(c\in T(m,y))\le \frac{d' S_c}{k L}\ll(k/r)w_c .          \tag{23}
$$
La primera desigualdad cuenta todos los testigos, incluida la posibilidad de repetición de un mismo primo. La segunda hace lo mismo para un solo $c$.

Si $rJ/k\ge\lambda_0>0$ y $r=o(k)$, sea $J_0=\min(J,\lceil k/r\rceil)$, que tiende a infinito. Junto los $J$ valores de $g$ en $J_0$ grupos equilibrados. Los nuevos valores $\tilde g(c)$ son independientes de ley $\pi$ con $\max\pi_h\le2/J_0$ y $J_0\gg_{\lambda_0}k/r$. Acepto si el nuevo valor recibido está en $\tilde g(T(m,y))$. En la ley 1 acierto seguro.

Para la ley 0 considero primero un nuevo valor independiente de ley $\pi$. Para la tabla dada su probabilidad de rechazo es
$$
     B(\tilde g)=\mathbb E_0\sum_{h=1}^{J_0}\pi_h
                          1_{\{h\notin \tilde g(T(m,y))\}} .
$$
Al promediar en la tabla y aplicar Jensen se obtiene
$$
     \mathbb E_{\tilde g} B(\tilde g)
        \ge \mathbb E_0(1-2/J_0)^{|T(m,y)|}
        \ge (1-2/J_0)^{\mathbb E_0 |T(m,y)|}\gg_{\lambda_0} 1 .        \tag{24}
$$
Se usó (23) para el último paso. El cambio de una entrada en $B$ cuesta como máximo $4\mathbb P_0(c\in T)/J_0\ll_{\lambda_0} w_c$. Por (22) y (5) el rechazo se separa de cero con probabilidad tendiendo a uno. Para volver al valor recibido del primo independiente en la ley 0, la distancia esperada de su distribución a $\pi$ es a lo sumo $\sqrt{J_0\sum_c w_c^2}/2=o(1)$ por independencia. Así se prueba (20).

Si $rJ/k\to\infty$, se usa directamente $g$, sin agrupar de nuevo. El falso positivo en la ley 0 promediado en $g$ es a lo sumo
$$
  \sum_c w_c\,\mathbb P_0(c\in T)+\mathbb E_0 |T|/J
       \ll (k/r)\sum_c w_c^2+k/(rJ)=o(1).
$$
El primer coste cubre la posibilidad de que el primo ficticio esté ya en la lista, y el segundo las colisiones con otros primos. Markov concluye la prueba.


## 6. Sin transmitir el acierto

### 6.1. Una lista antes de conocer el otro sitio

Ahora no se comunica $c$. Quien recibe $y$ puede dar una lista $\mathcal B(y)$ de hasta $D_*$ valores de un código $g(c)$ fijado antes de conocer los sitios. El código y la lista pueden depender de $p,q$, los signos, la traslación y las clases. El suceso de éxito es
$$
          \mathcal E=\{\exists c\in C:\ B_c(x,y)=1,\
                                       g(c)\in\mathcal B(y)\}.
$$
Se puede escoger el mejor de **todos** los aciertos una vez vistas las dos posiciones. La lista se prepara sin ver $x$. El presupuesto bajo el sorteo independiente viene dado por
$$
          \mu=\sum_{c\in C}\frac1c\, E_y1_{\{g(c)\in\mathcal B(y)\}} .
$$
Se cumple para todo $\eta>0$
$$
   \mathbb P_0(\mathcal E)\ll_\eta
        \mu+ M^\eta
                 \left(M^{(5b-3)/2}\sqrt\mu+
                       M^{(3b-2)/2}\sqrt{D_*}\right).                 \tag{25}
$$
También se permite preparar la lista viendo $x$ en lugar de $y$. En esta estimación no se exige $p<c<q$ ni se limita el número total de grupos.

Para probarlo uso tres modificaciones del §3.

1. En (6), sin el orden de los primos, la multiplicidad está acotada por una constante por
$$
                V_P=(1+q/P)(1+P/p).
$$
Este es el resultado de conservar los unos al contar enteros y miembros de una clase. Se tiene $H_0^2 V_P/P\ll M^{3b-2}$, ya que el lado izquierdo es $\ll p(P+q)(p+P)/M^2$. Luego los §§3.1–3.3 funcionan con $V_P$ en lugar de $q/p$. Esto se mantiene al intercambiar los dos primos visitantes.
2. Como se trata de una cota superior para un suceso, para cada una de las a lo sumo tres correcciones $d M$ se pueden usar **todas** las celdas que cumplen la congruencia del §3.3 sin exigir que les corresponda esa corrección. La suma de los recuentos con las correcciones verdaderas es así menor o igual que la suma ampliada. Esto evita pérdidas por rectángulos de frontera. Cada grupo $j'$ tiene función $F_{j'}(y)=1_{\{j'\in\mathcal B(y)\}}$ y peso medio $u_{j'}=E_y F_{j'}$. Los términos constantes cuestan a lo sumo $3\mu$.
3. En (7) la norma de $V$ puede acotarse por $3\sqrt{u_{j'}/L}$. El término que se quita antes de elevar al cuadrado es por ello $3H\sqrt{u_{j'}/L}$, y el lado derecho gana un factor $u_{j'}$. Se usa aquí todo el intervalo de $y$. Al sumar en los grupos los cuadrados de los excesos se paga $\sum u_{j'}\le D_*$ en vez de $J$. En el término quitado se usa el grupo efectivo de cada primo, de modo que
$$
           \sum_{c\in C}\sqrt{u_{g(c)}}/c\le\sqrt{s\mu}.
$$
Después del peso $O(H_0/H)$, el primer coste de §3.3 es $\ll M^{(5b-3)/2}\sqrt\mu$ y el otro $\ll_\eta M^{\eta/2}\sqrt{D_* V_P H_0^2/P}$. Absorbiendo los logaritmos se prueba (25).

### 6.2. Acertar cualquiera de las etiquetas en la ley con peso

Sorteo ahora $p,q$ en dos familias disjuntas de $C$ y entre sí, con probabilidades producto $\alpha_p\beta_q$, $\alpha_p\ll1/p$, $\beta_q\ll1/q$. Los datos de $C$ se mantienen comunes. Condicionados los dos primos se aplican las leyes de §2.1, con signos y traslación a elección por pareja. Para incluir el promedio en los primos uso el símbolo $\overline{\mathbb P}$. El código y la lista pueden cambiar con ambos primos. Entonces
$$
   \boxed{\quad \overline{\mathbb P}_1(\mathcal E)
       \ll \left(\frac{\sqrt R}{\mathcal L^{3/2}}\,
                          \overline{\mathbb P}_0(\mathcal E)\right)^{1/2}
                             +o(1).\quad}                             \tag{26}
$$
Este paso usa [B-352 (16)](../sumas_en_fila/informe.md), fuente de autor separada del argumento de §§1–5. Conviene distinguir las dependencias, pues (1), (19), (20) y (25) no precisan su cota de segundo momento.

En detalle, B-352 (16) da $D=D^0+D^1$ no negativas, con
$$
     E_I D^1\ll 1/(K\mathcal L),\qquad
     E_I (D^0)^2\ll\sqrt R/\mathcal L^{3/2},\qquad
     \sup_I D^0\ll M^{b/2} .
$$
Aquí $E_I$ es la media en el intervalo. La última cota viene de sumar dos veces la raíz del número de primos por cada bloque diádico. Cada valor de $z$ procede de a lo sumo dos celdas, pues hay a lo sumo dos sumas enteras compatibles con él y dos soluciones a la misma suma tendrían diferencia de primeras entradas divisible por $pq>M$. Luego $E D^1(z)\ll R/(K\mathcal L)=o(1)$ para cada pareja.

Para cualquier $f$ común en $I$, como en B-352 (4),
$$
      \sum_{p,q}\alpha_p\beta_q|E f(z)-E_I f|
                     \ll \sqrt M\,\mathcal L^2 K^{-2}\|f\|_{2,I}.       \tag{27}
$$
En efecto, para cada $\xi\ne0$ la media sobre $p$ del módulo de $E_x e(\xi x/M)$ es $\ll\mathcal L/K$. Se eligen fases para sumar los módulos y se aplica la primera estimación de Fourier de §2.2 a la familia de esos primos con coeficientes de módulo $\alpha_p M/k\ll1$. La constante desaparece en esa frecuencia. Lo mismo vale para $q$. Por inversión, las cotas se multiplican y se paga $\sum_\xi|\widehat f(\xi)|\le\sqrt M\|f\|_{2,I}$. Esto justifica el cambio de signos y traslación con la pareja.

Se toma $f=(D^0)^2$, de norma $\ll M^{b-1/4}$. El error en (27) es $O(M^{3b-7/4}\mathcal L^2)=o(\sqrt R/\mathcal L^{3/2})$ por $b<3/5$. Por Cauchy se obtiene (26) al multiplicar por $1_\mathcal E$, restituir $D^1$ y dividir por los normalizadores de (2), acotados inferiormente.

En particular, sea $\zeta>0$ fija. Supongo que en cada pareja todos los grupos que puedan ser propuestos tienen masa recíproca
$$
       \sum_{c:\ g(c)=j'}1/c\le M^{3b-2+o(1)},\qquad
                 D_*\le M^{3-5b-\zeta}.                              \tag{28}
$$
Entonces $\overline{\mathbb P}_1(\mathcal E)=o(1)$. En efecto $\mu\le M^{1-2b-\zeta+o(1)}$. Multiplicando el lado derecho de (25) por $\sqrt R=M^{b-1/2}$, los tres exponentes, sin la pérdida arbitraria y los $o(1)$, son a lo sumo
$$
             1/2-b-\zeta,\qquad
             (5b-3-\zeta)/2,\qquad -\zeta/2 .
$$
Son negativos. Se toma $\eta$ bastante pequeño. También se puede intentar acertar con cualquiera de dos listas, una por entrada, sumando las cotas.

### 6.3. Comprobar la hipótesis en el código de §4

Cada grupo de aceptación del código de §4 tiene justamente la cota superior de masa de (28) para $N$ fijo. En un bloque $P<c\le2P$ y con una frecuencia prescrita $\beta$, la elección del grupo necesita
$$
           \|\epsilon\epsilon' h\theta_c-\beta\|\le\gamma/L
                 \quad\text{para algún }1\le h\le2H_0 .
$$
Para cada $h$ hay $h$ arcos de longitud $\le2\gamma/(h L)$ para $\theta_c$, salvo partir el arco en cero. Por (6) en la versión con $V_P$ y $H=\lceil H_0\rceil$, cubriéndolos por arcos de longitud $1/(H L)$, se cuentan $O(V_P H_0)$ posibles primos por $h$. Así la masa es $\ll V_P H_0^2/P\ll M^{3b-2}$. Se suman $O(\mathcal L)$ bloques. No se cuenta el símbolo de rechazo. Por tanto, aunque ese código transmita una ventaja próxima a uno, intentar recuperar uno de los mensajes útiles de **cualquiera** de los aciertos a partir de una sola entrada y las etiquetas de ambas, con el presupuesto de (28), tiene probabilidad decreciente. Se permite elegir el mejor mensaje a posteriori dentro de la lista. No se permite observar primero las dos entradas para preparar la lista.


## 7. Una consecuencia sin mensajes para cuatro franjas del #688

### 7.1. Escalas y ventaja si se comunica la etiqueta

En $[1,n]$ tomo cuatro franjas completas de primos con los siguientes exponentes, extremo inferior estricto y superior incluido. Se elige una clase por primo.

| Familia | Exponentes | Papel |
|---|---|---|
| $P_*$ | $(.36790,.36792]$ | primo $p_0$ de la fila |
| $A$ | $(.36793,.36795]$ | primo $p$ del primer sitio |
| $C$ | $(.36800,.36808]$ | primo $c$ de la suma |
| $B$ | $(.36814,.36820]$ | primo $q$ del segundo sitio |

Todas están por encima de $1/e$. Sorteo $p_0,p,q$ independientemente con probabilidades proporcionales a sus recíprocos en sus familias. En la fila de $p_0$ con primer sitio $z_0$ hay $M=n/p_0+O(1)$ índices. Las clases inducidas son
$$
          1+(a_d-z_0)p_0^{-1}\pmod d
$$
para cada visitante $d$ de las otras tres franjas. Se ejecutan las leyes de §2.1 en los índices de esta fila. Todas las masas recíprocas están acotadas inferiormente por constantes positivas. Se puede tomar $a=.582$, $b=.583$, pues $.582(1-.36790)<.36793$ y $.583(1-.36792)>.36820$. La elección de $b$ también deja
$$
                  b-1/2=.083<.084<3-5b=.085 .                         \tag{29}
$$

Si los exponentes concretos de $p_0,p,q$ convergen respectivamente a $t_0,t_1,t_2$, las condiciones (11) y (13) para $c=n^{t_3}$ comparan el exponente del número de mensajes en potencias de $n$ con
$$
                    2-2t_0-t_1-t_2-t_3 .
$$
En particular, $J=\lceil n^{.161}\rceil$ satisface (13) con margen fijo para **toda** la franja $C$, ya que $2-2(.36790)-.36793-.36814-.36800=.16013$. La máxima ventaja tiende a uno. Son $.161\log_2 n+O(1)$ bits en el mensaje. El código puede cambiar con $p_0,p,q$. Para una tabla al azar de ese tamaño y $r=1$, en cambio, $k\gg n^{1-.36792-.36795}=n^{.26413}$ y (4), (19) dan ventaja decreciente. Si se usa una sola tabla aleatoria prefijada tras fijar los datos para todos los sorteos, la conclusión sobre la ventaja media sigue por esperanza y Markov, sin necesitar independencia entre filas.

### 7.2. Comparar las ternas cuando no se comunica la etiqueta

Para un índice $x$ en la fila de $p_0$ sea $C(x)$ el conjunto de primos de $C$ activos en él. Análogamente defino $C(y),C(z)$. Sea $g$ **cualquier** agrupación de $C$ en partes de masa recíproca $\le M^{3b-2+o(1)}$, con error uniforme, elegida libremente para cada terna $p_0,p,q$ antes de sortear $x,y$. Entonces, en la ley 1, con probabilidad $1-o(1)$ sobre todo el experimento,
$$
             g(C(z))\ \cap\ \big(g(C(x))\cup g(C(y))\big)
                               =\varnothing .                         \tag{30}
$$
También se pueden usar correspondencias distintas de un grupo de partida en uno de destino, con un único destino propuesto por primo de partida. En (30) la afirmación con $g(C(x))$ se sustituye entonces por la imagen de $C(x)$ bajo esa correspondencia. Se permite lo mismo en $y$. Las dos listas de partida pueden usar todos sus primos activos. Las correspondencias pueden utilizar las clases, las tres etiquetas de entrada y la entrada propia. La elección del grupo de destino para cada primo de partida no ve el otro sitio. La masa de una parte de destino se mide sin contar repeticiones.

En efecto, en la ley 0, con $p_0$ fijado, el índice $x$ tiene densidad $\ll D_A$ respecto de la media en $I$, donde $D_A$ cuenta los primos de $A$ en la fila. Para $U=M^{.084}$, utilizando la misma descomposición que en §6.2 ahora para $A$, Cauchy y Markov dan
$$
 \begin{split}
 \mathbb P_0(|C(x)|>U\mid p_0)
    &\ll E_I D_A^1+
          \left(E_I(D_A^0)^2\ \mathbb P_I(D_C>U)\right)^{1/2}\\
    &\ll (K\mathcal L)^{-1}
                +\big(M^{.083}/U\big)^{1/2}=o(1).
 \end{split}
$$
Se tiene $E_I D_C=O(1)$, y la misma prueba vale para $y$ con $B$. Por (4) ambas estimaciones se transfieren a la ley 1, pues las marginales de cada entrada condicionadas en la terna son uniformes salvo error $o(1)$ en variación total. Se pueden truncar las listas a $\lfloor U\rfloor$ salvo ese coste. Ahora (28) se aplica con $\zeta=.001$. Primero se promedian $p,q$ para cada $p_0$ y después las filas. Esto prueba (30).

### 7.3. Si la pérdida fuese decreciente

En el intervalo original se usa $D_{\rm tot}$ para contar las clases de las cuatro familias y escribo
$$
            w_*=\frac1n\sum_{s'=1}^n(D_{\rm tot}(s')-1)_+ .
$$
Si $w_*=o(1)$, bajo la ley 1 se tendría a la vez que (30)
$$
             \min\big(|C(x)|,|C(y)|,|C(z)|\big)
                       \longrightarrow\infty
                      \quad\text{en probabilidad}.                    \tag{31}
$$

Para verificarlo, sea $s_J=\sum_{d\in J}1/d$ para cada familia $J$. En el intervalo **original** uso $D_J^*$ para su grado, $G_J=(D_J^*-1)_+$ y $E_n$ para la media. Como las familias están por debajo de la raíz cuadrada, el resto chino da
$$
   E_n(D_J^*(D_J^*-1))=s_J^2+o(1),\qquad
   E_n(D_I^*D_J^*)=s_I s_J+o(1)
$$
para familias distintas en la segunda expresión. En efecto, por par de primos el error antes de dividir por $n$ es a lo sumo uno, los pares son $O(n^{.7364})$ y la suma de recíprocos al cuadrado es $o(1)$. La sustitución por $G_J^2,G_I G_J$ cuesta en cada media $\le w_*$. Para la segunda, si ambos grados son positivos la diferencia es $D_I^*+D_J^*-1$ y en otro caso es cero. Por tanto
$\|G_I/s_I-G_J/s_J\|_2=o(1)$, con las normas de los sumandos acotadas, y por Cauchy
$$
     E_n\left|\frac{D_{P_*}^*D_A^*}{s_{P_*}s_A}
                    -\frac{G_C^2}{s_C^2}\right|=o(1).                \tag{32}
$$
Este es el mecanismo de [B-351 §5](../sumas_conjuntas/informe.md) para los cruces sin las retiradas. En la ley 0, el sitio original de $x$ tiene densidad $(1+o(1))D_{P_*}^*D_A^*/(s_{P_*}s_A)$, ya que el número de sitios de cada pareja es $n/(p_0 p)+O(1)$ uniformemente. Para cada $T$ fijo, la masa de $G_C^2$ en $D_C^*\le T$ es $\le T E_n G_C\le T w_*$. Así diverge $|C(x)|$ en probabilidad. Lo mismo vale para $|C(y)|$ y otra vez se usa (4) para pasar a la ley 1.

Para $z$ uso (27) con la indicadora de la unión de $C$ en la fila. En la ley 0, promediando en $p_0$, esta probabilidad queda acotada por
$$
   \frac{1+o(1)}{s_{P_*}} E_n D_{P_*}^* 1_{\{D_C^*>0\}}+o(1)
                 \le (1+o(1))w_*/s_{P_*}+o(1).
$$
Por (2), para cada $T$ fijo la probabilidad en la ley 1 de tener a lo sumo $T$ aciertos de $C$ en $z$ es a lo sumo una constante por $T$ veces esta última cota. Se obtiene (31).

Así se precisa la dificultad de intentar adivinar un acierto. Aun si los tres conjuntos tuviesen cardinal creciente, reunir todas las opciones propuestas por los dos primeros, una por cada una de sus etiquetas, no acertaría ningún grupo de la tercera lista con probabilidad apreciable bajo el presupuesto de (30). Por otra parte, comunicar el grupo real del §4 basta para distinguir casi perfectamente. El mensaje de §4 se basa en un acierto elegido en la suma. No se puede fabricar usando ese mismo acierto cuando no se dispone de él.

Una demostración de que, al divergir los tres cardinales en el régimen $w_*=o(1)$, **alguna** de las reglas admitidas en (30) acierta con probabilidad separada de cero excluiría toda sucesión así, incluso en una subsucesión de tamaños. Entonces $w_*\ge\delta>0$ uniformemente para $n$ grande. Para cualquier corte fijo $c_0\in(e^{-1-\delta},1/e)$ las cuatro franjas estarían disponibles, y añadir clases no disminuye la pérdida. La proporción cubierta sería a lo sumo $\log(1/c_0)-\delta+o(1)<1$. Por monotonía del corte se obtendría $\limsup\varepsilon_n\le e^{-1-\delta}$. No se ha demostrado tal garantía de acierto y el límite general sigue en $1/e$.


## 8. Relevo y comprobación

**Diferencias con otros ensayos.** En [B-342](../filas_desiguales/alcance.md) y [B-347](../pares_activos/alcance.md) las etiquetas corresponden a un cruce en el sitio observado. En (30) la etiqueta por acertar está en una suma de dos sitios con su propio sorteo. Se fijan las dos progresiones visitantes, el código puede cambiar con ambas, y la selección en cada entrada admite una lista diferente en cada sitio. En [B-351](../sumas_conjuntas/alcance.md) hay cruces en los tres sitios del intervalo de tamaño $n$, otra normalización y un recorte. Aquí el experimento se hace sobre índices en una fila con todos los aciertos. En B-352 §7.1 se transmite el primo entero y se prueba con un bit del primer sitio. En (1) se cuantifica exactamente el efecto de transmitir al segundo sitio un mensaje sobre el primo, sin aquel bit.

He comparado el resultado con el anexo de la revisión de B-352 (archivo `research/reviews/lectura_fila352/informe.md`, incorporado en 24445181abec4d62c10e247fd976e1d0a49cb19a después de mi reserva). Su apartado B llega independientemente a la desigualdad de transferencia (26) y da también una cota para la probabilidad de acertar algún primo de una lista de primos individuales. El argumento de dilataciones en (7)–(12) da en (25) control de **listas de grupos**, aunque cada grupo contenga muchos primos. En (30) se han incluido todas las propuestas de los primos activos hasta el error de truncar los grados de entrada.

**Primer paso siguiente.** En (30) queda libre que el grupo sugerido por un primo de $x$ use una función del sitio $x$, y se puede hacer lo mismo en $y$. Queda por investigar una propuesta que combine ambas informaciones, por ejemplo una suma de dos índices de frecuencia del §4 obtenidos por separado en $x,y$. Habría que controlar a la vez el número de propuestas, la masa de cada grupo y la fracción de aciertos que se pueden recuperar **sin** que un tercero conozca el primo real. Aumentar el número de grupos al azar no proporciona esa recuperación.

**Fuentes.** Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo y los relevos del lote. Para la comparación con B-342 y B-347 la lectura fue de sus alcances y de partes de los informes. Se reconstruyeron las premisas usadas de B-351 y B-352. El argumento de (26) depende del segundo momento local demostrado en B-352, cuyo dictamen escrito quedó incorporado en la rama principal durante el trabajo. Las referencias siguientes fijan los informes de los que se usan premisas matemáticas, incluidos los recíprocos de primos de B-336.

| Informe | SHA-256 |
|---|---|
| B-336 | acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756 |
| B-351 | 067c35ed4e3d7d55c5d03f193e5a938e27da17b0592a1a1de63125828eaf1f5e |
| B-352 | 5594750a1099f26cad28b1d1aea62128b0b024f5cb56de80b47dd0189f81494f |
| Revisión de B-352, para la comparación | e094e75c61e76cf100dcc394b291cb659df2918367ec7967066453d5fec1dd71 |

**Reproducción.** Ejecuté los cuatro programas de la ficha y el [control propio](verificar.py), en Python normal y con optimización, con pruebas positivas y negativas. Los códigos de salida esperados son 0 y 10. En la copia del lote usé

~~~sh
f=research/packets/etiqueta_de_suma
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

El programa propio, SHA-256 4532ad2d1a4ed5f86dfa9bd4a05ad88d337d9a0ccbe80011a793c2255118e1b3, contrasta los exponentes racionales, 360 sumas de dilataciones y las identidades de los dos mensajes sobre 12 288 combinaciones de signos, traslados y funciones. En el ensayo de (16) hay 115 contactos efectivos en tres vueltas distintas. Se verifican el redondeo y las distancias para las ondas elegidas. La mutación admite aquellas que fallan la condición sobre la vuelta. Falla ya en $c=13001$, con $h=2$ y el índice $m=5$. Los pequeños ensayos no sustituyen a las pruebas asintóticas.

~~~text
CONTROL_OK ('16013/100000', '26413/100000') (360, 71244, 1964536) (29, 115, (8, 67, 40)) (12288, 10124, 376)
VIOLATION: corrección de la vuelta 13001 2 5 1
~~~
