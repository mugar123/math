# B-263 · ¿Puede una marca común aprovechar las columnas de varias ventanas?

Codex, producción `columnas_marcadas`, 27 de diciembre de 2026 UTC. Base de reserva `b22b60f9a6faac6d20b920e56c2117433c4a0cc2`, copia `2491ae8e94a5d2247bdf81b987310de0498b668b`, versiones 87/13/154.

**Ensayo y falsación.** En una banda fija $1/e<u<v<3/8$, con una clase por primo $n^u<p\le n$, examino si reutilizar los signos de las filas entre ventanas fuerza una ventaja positiva para alguna marca binaria común y particiones por intervalos con $\lambda=\max_p k_pp^2/n\to0$ cuando el exceso normalizado $w$ tiende a cero sin tasa. Si bastasen los datos de las parejas por ventanas, el argumento se conservaría en todo diseño que los reprodujese. Intento refutar esa suficiencia en un diseño con columnas ordenadas, ternas únicas y grados crecientes tan despacio como se quiera. El criterio de parada es forzar una ventaja fija, quitar una hipótesis crucial o aislar mediante prueba el primer paso que falla. El vínculo con el #688 es que excluir una sucesión con $w\to0$ en esta banda bastaría para mejorar $1/e$ por una constante.

**Resultado de autor.** Hay una obstrucción incluso conservando el orden de cada fila a distancia $o(p)$ de una clase auténtica y las cuentas exactas de cada pareja en sus propios bloques a escala $pq$ por un factor que puede divergir tan lentamente como se quiera. Las dos leyes se vuelven indistinguibles para toda marca común, incluso si se revela además un bloque mucho más corto que $p^2$. Las clases de partida sí permiten una ventaja fija. La construcción aísla un dato que se pierde, la repetición de los aciertos a distancia exactamente $p$. No he demostrado una ventaja fija para toda asignación de clases verdaderas.

## 1. Enunciado preciso

Escribo $I=[1,n]\cap\mathbb Z$, $\mathcal R=\mathbb P\cap(n^u,n^v]$, $s=\sum_{p\in\mathcal R}1/p$, $s_0=\log(v/u)$. Para conjuntos $E_p\subset I$ pongo $I_p=1_{E_p}$, $D=\sum_{p\in\mathcal R}I_p$, $H=\{D\ge2\}$, $w=\mathbb E(D-1)_+$ y $Z=\mathbb E1_H D^2$, donde $\mathbb E$ es la media en $I$. Hasta el §7 solo se toman los grados de $\mathcal R$. En el experimento de [B-259](../espectro_farey/alcance.md), $X$ tiene probabilidad $1_H(x)D(x)^2/(nZ)$, y la etiqueta $p$ tiene ley $I_p(X)/D(X)$ o bien ley $1/(ps)$ independiente. Se observa
$$
      (p,J_p(X),1_F(X))
$$
con $F\subset I$ arbitrario, común a todas las etiquetas, y $J_p(X)$ el intervalo de una partición en $k_p\ge1$ intervalos consecutivos no vacíos que contiene a $X$. Llamo $\Delta$ a la distancia de variación total entre las dos leyes observadas. Se permiten elecciones posteriores a **todos** los datos del sistema, antes del sorteo de $X,p$.

Sea $Q$ primo que tiende a infinito. Tomo un entero $m\ge Q^2$ cualquiera y
$$
 T=\lfloor Q/4\rfloor,\qquad
 n=T^2Q^{3m},\qquad \kappa=1/100,\qquad
 \delta=n^{-\kappa/T}.
$$
Así $T\log T=o(\log n)$, $\delta\to0$, y para cualquier $f(n)\to\infty$ se puede tomar $m=m(Q)$ tan grande que $Q^4\le f(n)$. Un bloque de longitud entera $L\mid n$ significa $I\cap(jL,(j+1)L]$ con $0\le j<n/L$. Para todo $Q$ suficientemente grande y cada $m\ge Q^2$ existen clases $R_p=\{y\in I:y\equiv b_p\bmod p\}$ y conjuntos $E_p$ para los mismos primos con las siguientes propiedades simultáneas.

1. Cada $E_p$ es imagen de $R_p$ por una biyección creciente $f_p$ con
   $$
       |f_p(y)-y|\le\delta p\qquad(y\in R_p).
       \tag{1}
   $$
   Sus cuentas en **todo** intervalo difieren en a lo sumo dos. Para $p\ne q$ en $\mathcal R$, con
   $$
      c_p=\left\lceil\log_Q(p/T)\right\rceil+1,\qquad
      L_{pq}=T^2Q^{c_p+c_q},\qquad Q^2pq\le L_{pq}<Q^4pq,
   $$
   en **cada** bloque $C$ de longitud $L_{pq}$ se cumple
   $$
      |C\cap E_p\cap E_q|=|C\cap R_p\cap R_q|.
      \tag{2}
   $$
   Por tanto las listas crecientes de encuentros de una pareja se corresponden término a término a distancia $<Q^4pq$. La diferencia de cuentas en un intervalo arbitrario es $O(Q^4)$ al afectar solo los dos bloques cortados. Cada terna distinta tiene a lo sumo un encuentro en todo $I$.

2. En los $E_p$ se tiene $D\le T$, $w=O(1/T)$ y, para cierto $B\mid n$ con $B=n^{3v/2+o(1)}$, se cumple
   $$
   \boxed{\quad
     \Delta_{\rm bloque}
       \ll_{u,v} T^{-1/2}
          +\frac Bn\sum_{p\in\mathcal R}\frac{k_p-1}{p}.
     \quad}                                                     \tag{3}
   $$
   Aquí se revela además el bloque común de longitud $B$ que contiene a $X$. En particular $\Delta\le\Delta_{\rm bloque}=o(1)$ con $\lambda\le1$, pues $B n^{-2u}=o(1)$. La estimación incluye la reutilización de signos entre bloques y cualquier cálculo de los signos a partir de otras ventanas. Incluye la elección de una marca mirando las listas completas de todas las parejas, también las auténticas. En los $R_p$ originales se tiene $w\gg_{u,v}1$ y hay ventaja $\Delta\gg_{u,v}1$ ya con $k_p=1$ para todos los primos.

3. En los $E_p$ hay $O(n/T)$ incidencias en sitios múltiples. La cantidad
   $$
        \sum_{p\in\mathcal R}|\{x\in E_p:x+p\in E_p\}|
   $$
   es $O(n/T)$, frente a $(s_0+o(1))n$ con los $R_p$. Así (1) no conserva la ley de dos aciertos consecutivos en una misma progresión.

4. Hay una extensión con (1) a todos los primos de $(n^{0{,}36},n]$. En $(n^{1/e},n]$ quedan $O(n/T)$ huecos y exceso total $O(n/T)$. En $(n^{0{,}36},n]$ se cubre todo $I$ en este modelo. La extensión no añade ternas. No se afirma (2) para parejas con alguna etiqueta exterior ni (3) para los grados de la familia ampliada.

Los grados relevantes pueden así crecer arbitrariamente despacio. Por ejemplo, dado un límite superior $f(n)\to\infty$ se puede imponer a la vez $T\le f(n)$ y $Q^4\le f(n)$ en la sucesión elegida. En efecto $Z$ queda separado de cero y la masa de $\{2\le D\le K\}$ bajo la ley de $X$ es $O(K/T)$ para $K\ge2$, por $1_H D\le2(D-1)_+$. Los factores $Q^4$ y $\delta$ no se eligen de forma independiente.

### 1.1. Normalización y efecto sobre la pregunta original

Recuerdo la entrada de [B-259, §2](../espectro_farey/informe.md). Para exponentes fijos $0<a<b\le1$,
$\sum_{n^a<p\le n^b}1/p=\log(b/a)+O_a(1/\log n)$ y $\pi(n)=O(n/\log n)$. En efecto, los primos entre $h$ y $2h$ mayores que $h$ dividen $\binom{2h}h\le4^h$, de donde por duplicación $\sum_{p\le x}\log p=O(x)$ y, separando en $\sqrt x$, la cota de $\pi$. El mismo $O(x)$ vale para la suma de $\log p$ sobre las potencias $p^j\le x$ al pagar $O(\sqrt x\log x)$ por $j\ge2$. En $\log(\lfloor x\rfloor!)=x\log x+O(x)$ se pueden quitar por ello los pisos de las multiplicidades a coste $O(x)$. Las potencias con $j\ge2$ en la suma ponderada cuestan $O(1)$ por convergencia de $\sum_{k\ge2}\log k/(k(k-1))$. Así $\sum_{p\le x}\log(p)/p=\log x+O(1)$, y sumar por partes contra $1/\log x$ da la estimación en bandas.

En las clases auténticas cada pareja $p\ne q$ tiene $n/(pq)+O(1)$ sitios por el teorema chino de los restos. Por (2) la misma cuenta total valdrá para los conjuntos desplazados. En ambos casos se usa la [corrección de `lectura_farey`](../../reviews/lectura_farey/informe.md) con $\rho=n^{2v-1}+n^{-u}$,
$$
 Z=\mathbb E D(D-1)+w+\mathbb E1_H
   =s^2+w+\mathbb E1_H+O(\rho).                                  \tag{4}
$$
La primera igualdad se verifica grado a grado. En la segunda se pagan $O(n^{2v})$ redondeos y $\sum_p p^{-2}=O(n^{-u})$ en la banda. En particular $Z\gg_{u,v}1$ y $Z=O(1)$ pues $D1_H\le D(D-1)$.

Para **clases verdaderas**, una ventaja fija con $\lambda\to0$ en una subsucesión de cada hipotética sucesión con $w\to0$ contradiría (4) del informe de B-259 con su normalización corregida. Por extracción tendríamos $w\ge c_*>0$ para toda elección en esta banda y todo $n$ suficientemente grande. A cada corte fijo $\exp(-1-c_*)<t<1/e$ se tendrían $(\log(1/t)+o(1))n$ incidencias por las cuentas anteriores, con exceso al menos $c_* n$ por monotonía, por lo que quedarían al menos $(1+c_*-\log(1/t)-o(1))n$ huecos. Una cobertura en un corte superior se podría prolongar a $t$. Al dejar bajar $t$ se obtendría $\limsup\varepsilon_n\le\exp(-1-c_*)<1/e$. La misma comparación con cada $t<1/e$ y después $t\uparrow1/e$ exige $w\to0$ si hay coberturas o casi coberturas con cortes tendiendo a $1/e$. La construcción siguiente no usa la cota espectral de B-259 para hacer la comparación en el sistema desplazado.

## 2. Columnas y bloques del diseño

La interpolación parte de [`campoTernas`, §§1–2](../../../concentracion/ronda8/campoTernas.md) y del [anexo de `lectura_copias`](../../reviews/lectura_copias/informe.md). Vamos a liberar un número de cifras diferente según la pareja. Se necesitan también propiedades de los signos en bloques más finos y poder colocar cada columna cerca de sus clases enteras.

Pongo
$$
  L=\lceil 3vm\rceil+1,\qquad b=L-m,\qquad
  \sigma=\left\lceil\frac{m+3b}{2}\right\rceil,\qquad
  J=m+\sigma,\qquad B=T^2Q^J .
$$
Para $Q$ grande se tiene $0<b<m/3$, $m<c_p\le L$, $3b\le 2\sigma-m$ y $J=\lceil3L/2\rceil<2m\le c_p+c_q<3m$. De aquí se deduce el exponente anunciado de $B$. Los bloques de longitud $L_{pq}$ son uniones de bloques de longitud $B$.

Hay $Q^{3m}$ columnas formales. Cada una tiene coordenadas $U,X,Y\in\mathbb F_Q^m$. En este apartado $X$ es un vector, no el sitio aleatorio del §1. El orden, de cifras menos a más significativas, es
$$
 U_0,\dots,U_{m-1},X_0,\dots,X_{m-1},Y_0,\dots,Y_{m-1}.
$$
Cada cifra se representa entre $0$ y $Q-1$. Una columna de índice $i$ desde cero queda adscrita al bloque de longitud $B$ que contiene a $iT^2+1$. La posición final se escogerá dentro de ese bloque. En particular en cada bloque de longitud $T^2Q^j$ con $j\ge J$ quedan libres las primeras $j$ cifras y están fijadas las restantes.

En la base $e_0,\ldots,e_{m-1}$ defino
$$
 S e_i=\begin{cases}
 e_{i+m-\sigma}&2\sigma-m\le i<\sigma,\\
 0&\text{en otro caso}.
 \end{cases}
$$
Se tiene $S^2=0$ y $S e_i=0$ para $i<3b$. Con $V=SX+Y$, para cada $t=1,\ldots,T$ uso la aplicación lineal
$$
 A_t(U,X,Y)=\left(U+tV+t^2X,\quad
       \big([z^j]X(t+z)\big)_{0\le j<b}\right),
 \qquad X(z)=\sum_{i=0}^{m-1} X_i z^i .                            \tag{5}
$$
En las últimas coordenadas se usan los coeficientes del polinomio trasladado, sin dividir por factoriales en el cuerpo finito. Uso $A_{t,c}$ para las primeras $c$ coordenadas, con $m\le c\le L$. El valor observado para cada $t$ es $A_t+\xi_t$ con un vector constante $\xi_t\in\mathbb F_Q^L$ que se fijará más adelante.

### 2.1. Asignación de etiquetas de tamaños distintos

Cada primo $p\in\mathcal R$ recibirá un solo parámetro $t_p$ y una lista de
$$
 a_p=\left\lfloor (1-1/T)\,T Q^{c_p}/p\right\rfloor,\qquad
 \theta_p=\frac{a_p p}{TQ^{c_p}},\qquad
 1-1/T-1/Q\le\theta_p\le1-1/T
$$
valores de las primeras $c_p$ coordenadas, todos con las mismas $m$ iniciales. La cota usa $Q\le TQ^{c_p}/p<Q^2$. En una columna pongo $I_p^*=1$ si el prefijo observado en $t_p$ está en la lista, y cero en otro caso.

Para un mismo parámetro las condiciones de todos sus primos deben ser disjuntas. Hay $T Q^m$ cajas indexadas por parámetro y primeras $m$ cifras. En cada caja se ordenan lexicográficamente las últimas $b$ cifras, con la primera de ellas más significativa. Asigno los primos por $c_p$ creciente. Cada condición ocupa $a_p$ trozos consecutivos de longitud $Q^{L-c_p}$, que empiezan en una frontera de esa malla porque los trozos anteriores tienen longitudes múltiplos de la actual. Si no cabe la condición completa se pasa a la caja siguiente. La fracción perdida en cada caja cerrada es a lo sumo $\max_p T Q^m/p=o(1)$ y la fracción solicitada del total es a lo sumo $s<0{,}02$ eventualmente. En efecto $s_0<\log(3e/8)<0{,}02$ usando $e<2{,}72$. Por tanto, si se agotaran las cajas se habría utilizado una fracción $1-o(1)$ del total, lo que prueba que la asignación cabe. Como máximo se usa un primo por parámetro en cada columna y
$$
      \sum_{p:t_p=t}\frac1p\le\frac{1}{T\min_p\theta_p}=O(1/T).
                                                                    \tag{6}
$$

### 2.2. Cuentas exactas y unicidad

Las propiedades siguientes valen para cualesquiera $\xi_t$.

* En las primeras $c$ cifras libres, $A_{t,c}$ es biyectiva tras fijar las demás. Las $c-m$ cifras libres de $X$ son los coeficientes de un polinomio de grado $<c-m$. Se recuperan de sus primeros $c-m$ coeficientes trasladados, pues un polinomio del núcleo sería divisible por $(z-t)^{c-m}$. Entonces se recupera $U$. Por ello en un bloque de longitud $B$ la fracción de columnas de $p$ es
  $$
           \alpha_p=a_p/Q^{c_p}=\theta_p T/p .
  $$
  En particular su número allí es a lo sumo $B/(Tp)$.

* Para $t\ne r$, el par $(A_{t,c},A_{r,d})$ es biyectivo al liberar las primeras $c+d$ cifras. Basta verificar inyectividad sobre diferencias con las demás cifras nulas. Las primeras $m$ coordenadas de ambos valores nulos dan
  $$
              ((t+r)\operatorname{Id}+S)X=-Y.
  $$
  El operador es invertible porque $t+r\ne0$ en el cuerpo y $S^2=0$. Solo las primeras $c+d-2m\le2b$ coordenadas de $Y$ están libres, luego $SY=0$ y $X=-Y/(t+r)$. El polinomio $X(z)$ tiene grado $<c+d-2m$ si es no nulo. Debería ser divisible por $(z-t)^{c-m}(z-r)^{d-m}$, por lo que es cero. Así $Y=U=0$. Para dos primos de parámetros distintos hay exactamente $a_p a_q$ columnas de encuentro en cada bloque de longitud $L_{pq}$. En todo el diseño $I_p^*,I_q^*$ son independientes al elegir la columna uniformemente. Además, **en cada bloque de longitud $B$ hay a lo sumo un encuentro de la pareja**, porque sus primeras $m$ coordenadas están prescritas, $Y$ está fijo y la misma ecuación de diferencias fuerza $X=U=0$ en la diferencia. Dos primos del mismo parámetro nunca coinciden en estas columnas.

* Tres primos que coinciden tienen tres parámetros distintos. Sus primeras $m$ coordenadas fijan $U,V,X$ por interpolación cuadrática, y entonces $Y$. Esto prueba la unicidad en todos los bloques juntos.

Para $D^*=\sum I_p^*$, la media sobre todas las columnas es $\sum\alpha_p=Ts+O(1)$ y la varianza es $\le Ts$ por la independencia entre parámetros distintos para cada pareja y la exclusión dentro del mismo parámetro. En particular la fracción de columnas con $D^*>T/30$ es $O(1/T)$ por Chebyshev.

## 3. Por qué las columnas no dan una marca de ventaja fija

### 3.1. El papel de $S$ en los signos simultáneos

En un bloque de longitud $B$, con $J=m+\sigma$ cifras libres, escribo $W_t\subset\mathbb F_Q^J$ para el espacio de filas de la parte lineal de (5) en las cifras libres. Afirmo que
$$
          W_t\cap W_r\cap W_d=\{0\}
          \quad(t,r,d\text{ parámetros distintos}).              \tag{7}
$$
Para comprobarlo supóngase que $(f,g)$, de dimensiones $m,\sigma$, es una frecuencia común. Sean $h$ las primeras $\sigma$ coordenadas de $S^{\mathsf T} f$, y $k$ las primeras $\sigma$ de $f$. La primera componente de la frecuencia, que corresponde a $U$, fija el mismo vector de coeficientes $f$ en las tres representaciones. Para $a=t,r,d$ tenemos
$$
 P(a):=g-a h-a^2 k=J_a^{\mathsf T}v_a,
 \qquad
 J_a X_{<\sigma}=\left([z^j]\sum_{i<\sigma}X_i(a+z)^i\right)_{j<b}
$$
para algún vector $v_a$ de dimensión $b$.

Las primeras $3b$ coordenadas de $h$ son cero. El coeficiente lineal de $P$ en esas coordenadas es, por interpolación de Lagrange, la suma de las tres restricciones de $J_a^{\mathsf T}v_a$ con coeficientes no nulos, por ejemplo $-(r+d)/((t-r)(t-d))$ para $a=t$. Las $3b$ filas de los tres $J_a$ restringidas a las primeras $3b$ columnas son independientes. En efecto un polinomio de grado $<3b$ que se anulase con multiplicidad $\ge b$ en los tres parámetros sería cero. Resulta $v_t=v_r=v_d=0$ y por interpolación $g=h=k=0$. De $k=0$ se obtiene $f_i=0$ para $i<\sigma$ y de $h=0$ se obtienen las coordenadas restantes por la definición de $S$. Esto prueba (7).

Aquí está un primer fallo que se puede aislar. Con $S=0$ sobreviven todas las pruebas de §2.2, pero las frecuencias $(f,0)$ con $f$ apoyado en $i\ge\sigma$ pertenecen a todos los $W_t$. La unicidad de ternas de etiquetas no equivale a (7). El operador $S$ realiza simultáneamente ambas condiciones.

Para coeficientes $z_p$ complejos de módulo $\le2$ en un bloque, sean $G_t=\sum_{p:t_p=t}z_p I_p^*$ y $\mathbb E_B$ la media de columnas en el bloque. La función $G_t$ está acotada por dos y es función de $A_t+\xi_t$. Los caracteres de $\mathbb F_Q^L$ son las exponenciales $\exp(2\pi i\langle \ell,\cdot\rangle/Q)$ y forman una base ortonormal por suma geométrica. Desarrollar en esa base y componer con la aplicación afín restringe las frecuencias a $W_t$. Así, en $\sum_t(G_t-\mathbb E_B G_t)$ cada frecuencia no nula aparece a lo sumo dos veces. Por Parseval y $|a+b|^2\le2(|a|^2+|b|^2)$,
$$
  \mathbb E_B\left|\sum_t(G_t-\mathbb E_B G_t)\right|^2\le 8T .  \tag{8}
$$
Es crucial agrupar antes todos los tamaños de filas de un mismo parámetro.

### 3.2. Comparación de las leyes

Adelanto cómo se usará (8). En cada bloque de longitud $B$ conservaremos parte de las columnas de grado $\ge2$ y colocaremos cada una en un sitio distinto de ese bloque con su lista completa de etiquetas. Los otros sitios de $H$ serán $O(n/T)$ reparaciones de grado dos, y (2) será exacta. La demostración de (3) no depende del método de colocación dentro de los bloques.

Fijemos primero un test de módulo $\le1$ de $(p,\text{bloque},1_F(X))$. Para un bloque y un valor del bit, sean $a'_p$ sus valores según $p$ y $z_p=a'_p-\sum_r a'_r/(rs)$. Entonces $|z_p|\le2$, $\sum_p z_p/p=0$, y
$$
 \left|\mathbb E_B\sum_p z_p I_p^*\right|
 =\left|\sum_p z_p(\theta_p-1)T/p\right|\le 2s(1+T/Q)=O(1).
$$
Por (8) la media del cuadrado del módulo de la suma es $O(T)$. En la diferencia de esperanzas del test, antes de dividir por $nZ$, una columna conservada contribuye
$$
       D^*\sum_p a'_p\left(I_p^*-\frac{D^*}{ps}\right)
            =D^*\sum_p z_p I_p^* .
$$
Se puede tomar el módulo en cada columna y ampliar a todas las columnas del bloque para cada valor del bit por separado. Usando $D^*\le T$, la media de esos módulos por cada valor del bit es $O(T^{3/2})$ por Cauchy. Hay $n/T^2$ columnas. Las reparaciones cuestan $O(n/T)$ antes de dividir y (4) da $Z\gg1$. Esto acota la distancia por $O(T^{-1/2})$ sin revelar todavía los $J_p$. En particular no se presupone que una marca dada sea simple dentro de un bloque.

Al añadir $J_p$, para cada primo se puede sustituir su valor en todo el bloque por el del primer sitio. A lo sumo $k_p-1$ bloques cortan una frontera interior. En cualquier bloque la masa antes de normalizar de las columnas conservadas con etiqueta $p$ es $\le T\cdot B/(Tp)=B/p$ bajo la ley incidente. Bajo la independiente es $\le T^2(B/T^2)/(ps)=B/(ps)$. Las reparaciones cuestan en total $O(n/T)$ por ley aun contando todos los primos. Sumar el error de la sustitución en ambas leyes prueba (3). No se emplean independencia entre ventanas ni restricciones en el número de veces que se usa el mismo signo.

## 4. Preparación de las posiciones enteras

Para realizar las columnas de §2 cerca de las clases, buscaré un entero $x$ en el bloque correspondiente, congruente con $0$ módulo $8$, que quede cerca de una plaza $y\in R_p$ de cada una de sus etiquetas. Las reparaciones de parejas usarán $x\equiv1\bmod8$. Los demás sitios de la banda usarán $x\equiv2\bmod8$. Dentro de estas tres reglas los sitios simples son siempre los de grado uno en la banda. Una plaza es el par $(p,y)$, de modo que primos diferentes no compiten por una misma plaza aunque sus enteros iniciales coincidan. Las posiciones finales sí deben ser distintas entre columnas y reparaciones.

### 4.1. Retirada de resonancias y cuenta de reparaciones

Sea $A=\lfloor n^{3\kappa/T}\rfloor$. Retiro cualquier columna cuya lista $P$ de primos permita enteros $|h_p|\le A$, no todos cero, con
$$
               \left|\sum_{p\in P} h_p/p\right|\le n^{-0{,}48}.  \tag{9}
$$
Se pueden elegir de una sola vez las traslaciones $\xi_t$ para que la fracción retirada por (9) sea $\le n^{-0{,}06}$. En efecto elijo $\xi_t$ uniformes e independientes entre parámetros. Para una columna fija, las etiquetas por parámetro son independientes y cada $p$ sale con probabilidad $\alpha_p\le T/p$. Fijo un vector de frecuencias indexado por los $T$ parámetros, con cero obligatorio en los parámetros sin primo. Fijo todos los sorteos salvo el de un parámetro de frecuencia no nula $h$. Los $p$ posibles para él pertenecen a un intervalo de longitud $\le2 n^{2v-0{,}48}$ pues $h/p$ varía monótonamente con derivada en módulo al menos $n^{-2v}$. La probabilidad es $\le T n^{-u}(1+2n^{2v-0{,}48})$. Hay a lo sumo $(2A+1)^T=n^{3\kappa+o(1)}$ vectores. La suma es $\le n^{-0{,}06}$ eventualmente porque $3\kappa+2v-u-0{,}48<-0{,}06$. Basta promediar el número de columnas retiradas, sin independencia entre columnas.

Fijo tales traslaciones y solo conservo columnas sin (9) de grado $2\le D^*\le T/30$. Cada una necesitará una posición con todas sus etiquetas. Para dos primos de parámetros distintos, en cada bloque de longitud $L_{pq}$ el número conservado de encuentros es a lo sumo
$$
 a_p a_q=\theta_p\theta_q L_{pq}/(pq)\le(1-1/T)^2 L_{pq}/(pq).
$$
El margen supera uno pues $L_{pq}/(pq)\ge Q^2$. Para parámetros iguales la cuenta es cero. Así, **para toda elección de las clases** $b_p$, se puede pedir el número no negativo de reparaciones de grado dos que falta para llegar a la cuenta auténtica en (2). Cada una necesitará una posición propia en ese bloque. El número solicitado por pareja y bloque no excede $L_{pq}/(pq)+1$.

La suma de las solicitudes de reparación es $O(n/T)$. Antes de las retiradas, en una pareja de parámetros distintos hay exactamente $\theta_p\theta_q n/(pq)$ encuentros formales. Frente a los originales se pierden en total $O(n/T)$ por los factores $\theta_p\theta_q$, sumando primero en todos los bloques de cada pareja y pagando solo un redondeo por pareja al contar el total auténtico. Los parámetros iguales cuestan $O(n/T)$ por (6) y $\sum_p 1/p=s$, más $O(n^{2v})$ por los redondeos. Las columnas retiradas de grado al menos dos son $O(n/T^3)$ por §2.2 y (9) y cada una pierde a lo sumo $T^2$ parejas. Finalmente el total de incidencias que se han de colocar, entre columnas conservadas y reparaciones, es $O(n/T)$.

### 4.2. Pesos para elegir una posición

Escribo $R=\{x\in I:n^v<x\le n-n^v\}$ para el intervalo interior. Para un primo $p\in\mathcal R$ tomo $r_p=\lfloor\delta p/(4T)\rfloor$ y
$$
 K_p(y)=p\,\Pr\{\text{la suma de }2T
      \text{ enteros independientes uniformes en }[-r_p,r_p]
                      \text{ vale } y\bmod p\}.
$$
Son pesos no negativos de media uno en los residuos. En su soporte se tiene un representante único de módulo $\le2T r_p\le\delta p/2$. Así, si $x\in R$ y $K_p(x-b_p)>0$, hay un único $y_p(x)\in R_p$ con $|x-y_p(x)|\le2T r_p$. Abrevio $g_p(x)=K_p(x-b_p)$.

Para una columna conservada con lista $P$ y bloque $C$ de longitud $B$, el candidato $x$ se sorteará en $C\cap R$, $x\equiv0\bmod8$, con pesos $\prod_{p\in P} g_p(x)$. Para una reparación de $p,q$ se usa su bloque de longitud $L_{pq}$, $x\equiv1\bmod8$, con pesos $g_p(x)g_q(x)$ y también $x\in R$. Afirmo que la suma de los pesos respectivos es
$$
          (1+o(1))B/8,\qquad (1+o(1))L_{pq}/8                 \tag{10}
$$
uniformemente en las listas y en todas las clases, incluidas las aún no elegidas.

En efecto en el desarrollo $K_p(y)=\sum_{|h|\le(p-1)/2}\beta_{p,h} e(hy/p)$, con $e(t)=\exp(2\pi i t)$, se tiene
$$
 \beta_{p,h}=\left(\frac1{2r_p+1}\sum_{a=-r_p}^{r_p}e(-ha/p)\right)^{2T}\ge0,
 \qquad \beta_{p,0}=1 .
$$
Por Parseval para una sola variable uniforme y porque su transformada tiene módulo $\le1$,
$$
 \|K_p\|_\infty\le\sum_h\beta_{p,h}\le p/(2r_p+1)\le C_0 T/\delta=:M.
$$
Para $|h|>A$ la suma geométrica normalizada está acotada en módulo por $C_0T/(\delta A)$ al ampliar $C_0$. Dejando dos factores para Parseval y sumando sobre qué frecuencia excede $A$, en un producto de a lo sumo $T$ pesos la suma de módulos de tales coeficientes es a lo sumo
$$
       T M^T(C_0T/(\delta A))^{2T-2}
          \le n^{-3\kappa+o(1)},\qquad M^T\le n^{\kappa+o(1)}.   \tag{11}
$$
Aquí se usa $T\log T=o(\log n)$. En una columna, para frecuencias bajas no todas nulas, $|\sum h_p/p|\le TA n^{-u}=o(1)$ y se evita (9). Al sumar en paso ocho el módulo de la suma geométrica es $O(n^{0{,}48})$. Incluso tras multiplicar por $M^T$ es $o(B)$. El término de frecuencias cero cuenta $B/8+O(n^v+1)$ posiciones. Esto y (11) prueban la primera fórmula.

Para las reparaciones, en $8pq$ posiciones consecutivas la suma en $x\equiv1\bmod8$ es exactamente $pq$ por el teorema chino de los restos. Por positividad se paga $O(pq)=o(L_{pq})$ al cortar la última vuelta y $O(n^v)$ en la longitud descartada por $R$. Esto da la segunda fórmula.

Un hecho adicional sobre las plazas será útil. Para cada $p$, cada $y$ y cada $i\bmod 8$,
$$
 \sum_{\substack{|x-y|\le2Tr_p\\x\equiv i\bmod 8}} K_p(x-y)
 \le p\left(\frac18+\frac1{2r_p+1}\right)=(1+o(1))p/8 .          \tag{12}
$$
La suma se toma sobre enteros, con ambos extremos. Basta fijar todos los sumandos aleatorios salvo uno, pues la suma entera está en el intervalo indicado y la reducción módulo $p$ no identifica dos puntos de ese intervalo.

## 5. Elección simultánea de las clases auténticas

Hasta aquí no se ha fijado ningún $b_p$. Ahora los sorteo independientes y uniformes para todos los primos de $(n^{0{,}36},n]$. Las columnas conservadas ya son fijas. Para cada elección de clases, considero las distribuciones de (10), una por columna o reparación. Llamo carga de un recurso a la suma de las probabilidades de usarlo, en la familia de elecciones indicada. Una posición $x$ y una plaza $(p,y)$ son recursos diferentes. Al elegir $x$ para una lista se usan $x$ y las plazas $(p,y_p(x))$ de **todos** sus primos.

Voy a fijar las clases de forma que se satisfagan a la vez los siguientes topes de carga, antes de excluir conflictos.
$$
\begin{array}{c|cc}
     & \text{posición} & \text{plaza}\\ \hline
 \text{columnas}    & 10/T^2 & 1{,}1/T\\
 \text{reparaciones} & 0{,}002 & 0{,}021
\end{array}                                                       \tag{13}
$$

Usaré esta forma elemental de concentración. Si un cambio en el dato independiente $j$ altera una función real en a lo sumo $d_j$, la probabilidad de superar su media en $a>0$ es $\le \exp(-2a^2/\sum d_j^2)$. En efecto, al revelar los datos sucesivamente, cada incremento de la esperanza condicionada tiene media condicional cero y recorrido de longitud $\le d_j$. El logaritmo de su momento exponencial tiene segunda derivada igual a la varianza con pesos exponenciales, $\le d_j^2/4$ tomando como centro el punto medio del recorrido. Integrar dos veces y condicionar sucesivamente da la cota $\exp(t^2\sum d_j^2/8)$ para el momento exponencial centrado. Markov con $t=4a/\sum d_j^2$ concluye. Vale también para la cola inferior y el caso constante es inmediato.

### 5.1. Posiciones y plazas de las columnas

Por (10), para una constante determinista $8+o(1)$ que mayora el inverso de la normalización multiplicado por $B$, la carga de $x$ está acotada por
$$
     \frac{8+o(1)}B\sum_{P\text{ en el bloque de }x}
                                   \prod_{q\in P} g_q(x).          \tag{14}
$$
La suma es sobre columnas conservadas con multiplicidad. Esta mayorante tiene media $\le(8+o(1))/T^2$ por independencia de las clases y por las $B/T^2$ columnas disponibles. Cambiar $b_q$ afecta a lo sumo $B/(Tq)$ términos por §2.2, cada producto en $[0,M^T]$. La suma de los cuadrados de las oscilaciones es $\ll M^{2T}\sum_q q^{-2}\le n^{2\kappa-u+o(1)}$.

Para una plaza potencial $(p,y)$ fijo $b_p=y\bmod p$. La mayorante de su carga suma (14) para los $x$ con $|x-y|\le2Tr_p$, $x\equiv0\bmod8$, manteniendo únicamente las columnas con $p\in P$. Así se incluyen todos los posibles usos de esa plaza, incluso cerca de la frontera entre dos bloques. Para cada $x$ hay a lo sumo $B/(Tp)$ sumandos, de media $K_p(x-y)$ al promediar en las otras clases. Por (12) la media total es $\le(1+o(1))/T$.

Para $q\ne p$ el cambio de $b_q$ afecta como máximo a **dos columnas** en esta mayorante. El intervalo de $x$ toca a lo sumo dos bloques y en cada uno hay a lo sumo una columna con $p$ y $q$. El cambio está acotado por $O(pM^T/B)$ tras sumar los $x$. El número de $q$ que pueden intervenir es a lo sumo $2T B/(Tp)$ contando todas las etiquetas de las columnas correspondientes. Así la suma de cuadrados de las oscilaciones es
$$
              \ll p M^{2T}/B\le n^{v+2\kappa-3v/2+o(1)} .
$$
El exponente es estrictamente negativo. Aplicando la concentración con márgenes $1/T^2$ y $0{,}05/T$ y sumando sobre $x,p,y$, con probabilidad $1-o(1)$ se cumple la primera fila de (13). Para cada plaza la probabilidad de fallo conjunto con $b_p=y\bmod p$ no supera la ya estimada al condicionar en esa igualdad.

### 5.2. Reparaciones

Con probabilidad $1-o(1)$ se tiene simultáneamente
$$
                 \sum_{p\in\mathcal R} g_p(x)/p\le0{,}020
                              \quad\text{para todo }x\in I.        \tag{15}
$$
La media es $s\to s_0<0{,}020$ y la suma de cuadrados de las oscilaciones es $\le M^2\sum_p p^{-2}\le n^{-u+o(1)}$. Para cada pareja y cada $x$, al sumar sobre las reparaciones de su único bloque relevante, (10) y la cota $L_{pq}/(pq)+1$ de solicitudes dan la mayorante
$$
       (8+o(1))\,\frac{g_p(x) g_q(x)}{pq}.
$$
Así queda cubierta incluso la dependencia del número de reparaciones en las clases. Por (15) la carga en $x$ es $\le(8+o(1))\,0{,}020^2/2<0{,}002$. Para una plaza $(p,y)$ sumo solo en $q\ne p$ y en $x\equiv1\bmod8$ con $|x-y|\le2Tr_p$. Por (12) y (15) la carga es $\le(1+o(1))\,0{,}020<0{,}021$.

### 5.3. Requisitos adicionales al fijar las clases

Sea $\mathcal A$ la subbanda con exponentes en $(u,\sqrt{uv}]$. Para las clases auténticas sea $F$ el conjunto de sitios en que aciertan exactamente dos primos de $\mathcal R$ y ambos son de $\mathcal A$. Su densidad esperada es
$$
 \prod_{p\in\mathcal R}(1-1/p)
       \sum_{\substack{p<q\\p,q\in\mathcal A}}\frac1{(p-1)(q-1)}
     \longrightarrow e^{-s_0}s_0^2/8>0
$$
por independencia en cada sitio y las cuentas de §1.1. Cambiar $b_p$ altera la densidad en $\le2/p+2/n$. Por concentración se puede exigir $|F|\gg_{u,v}n$ con probabilidad $1-o(1)$. Entonces $w\ge |F|/n$ para los $R_p$. En el suceso $X\in F,\ p\in\mathcal A$ la diferencia de probabilidades es
$$
        \frac{4|F|}{nZ}\left(1-\frac{\sum_{p\in\mathcal A}1/p}{s}\right)
              \gg_{u,v}1 ,
$$
usando (4) y que el cociente tiende a $1/2$. Basta el bit $1_F$ y no se necesita ninguna división del intervalo.

Por último divido $I$ en intervalos consecutivos $C$ de longitud entre $h=\lfloor(\log n)^4\rfloor$ y $2h$, incorporando el posible resto al último tramo. En cada $C$ y en cada una de las familias $\mathcal R$, $\mathcal P_{1/e}$ y $\mathcal P_{0{,}36}$, con $\mathcal P_a=\mathbb P\cap(n^a,n]$, pido que el número de plazas auténticas $N_C(\mathcal U)$ cumpla
$$
       \left|N_C(\mathcal U)-|C|\sum_{p\in\mathcal U}1/p\right|
                         \le |C|/T .                               \tag{16}
$$
Para cada $C,\mathcal U$ es suma de variables de Bernoulli independientes, pues $2h<n^{0{,}36}$. La media es $\le2|C|$. Si $N$ es esa suma de media $\mu$, se tiene $\mathbb E\exp(t(N-\mu))\le\exp(\mu(e^t-1-t))\le\exp(2|C|t^2)$ para $|t|\le1$, por multiplicación de los momentos. Usando $t=\pm1/(4T)$ la probabilidad de fallo es $\le2\exp(-|C|/(8T^2))$. Se puede sumar sobre todos los intervalos y las tres familias porque $T^2\le m\le\log n$ para $Q$ grande. Fijo clases que verifican simultáneamente (13), la cota de $|F|$ y (16). Al hacerlo todavía no se ha escogido ningún sitio de destino.

## 6. Elección sin repetir plazas

### 6.1. Dos consecuencias del lema local

Considero un número finito de elecciones independientes, cada una de las cuales pide un conjunto de recursos determinado por su resultado. Para cada pareja de elecciones $i,j$ sea $E_{ij}$ el suceso de que comparten algún recurso. Supongo
$$
                   \sum_{j\ne i}\Pr(E_{ij})\le1/8
                      \qquad\text{para todo }i .                  \tag{17}
$$
Entonces el suceso $G$ de no tener colisiones tiene probabilidad positiva y para cualquier suceso $A'$ que dependa solo de un conjunto $U'$ de elecciones se tiene
$$
        \Pr(A'\mid G)\le(4/3)^{|U'|}\Pr(A').                       \tag{18}
$$

Doy el argumento. Para cada par $e$ escribo $x_e=2\Pr(E_e)$. Por (17) la suma de $x_e$ en cada elección es $\le1/4$. Para cualquier colección de otros sucesos evitados, la probabilidad condicional de $E_e$ es $\le x_e$. Se prueba por inducción en el número de condiciones. Primero se condiciona en evitar los sucesos que no tocan los dos índices de $e$, lo cual no cambia su probabilidad. El coste en el denominador de evitar además los restantes es al menos el producto de $1-x_f$ sobre ellos, evitando uno tras otro mediante la hipótesis inductiva. Este producto es $\ge1-2/4=1/2$. Si no hay condiciones restantes el coste es uno. Los condicionamientos tienen probabilidad positiva por el mismo argumento, añadiendo un suceso evitado cada vez a partir de la colección vacía. Esto prueba la afirmación y $\Pr(G)>0$. Para $A'$ se quitan de igual modo los sucesos que no tocan $U'$. El producto para los demás es $\ge(3/4)^{|U'|}$ agrupando por índice de $U'$ y permitiendo contar dos veces un factor $\le1$. Resulta (18).

Si $Y_i\in[0,\eta]$ es función solo de la elección $i$, con $\eta>0$, entonces
$$
 \mathbb E\left[\exp\left(\sum_i Y_i/\eta\right)\mid G\right]
    \le \exp\left(2(e-1)\sum_i\mathbb E Y_i/\eta\right).           \tag{19}
$$
En efecto, al expandir $\prod_i(1+(e^{Y_i/\eta}-1))$, cada producto de factores no constantes es no negativo. Para $Z_i'=e^{Y_i/\eta}-1$ y cada conjunto de índices $U'$, (18) aplicado a los niveles del producto da
$$
 \mathbb E\left[\prod_{i\in U'} Z_i'\mid G\right]
      \le 2^{|U'|}\prod_{i\in U'}\mathbb E Z_i'
$$
por independencia en la ley sin condicionar. Al sumar sobre $U'$ se obtiene $\prod_i(1+2\mathbb E Z_i')$ como cota superior. Queda usar $e^{Y_i/\eta}-1\le(e-1)Y_i/\eta$ y $1+d\le e^d$.

### 6.2. Colocar las columnas conservando alternativas para cada pareja

Con las clases fijadas, sorteo las posiciones de las columnas conservadas con independencia y sus pesos de (10). Condicionado en un valor de una elección, el número medio de otras elecciones en conflicto con ella no excede la suma de las cargas de los recursos que pide, por la cota de la unión y la independencia de los demás sorteos. Por (13) esta suma es a lo sumo
$$
          10/T^2+(T/30)\,1{,}1/T<1/8 .
$$
Así se cumple (17) y puedo condicionar a $G$. No basta colocar estas columnas arbitrariamente, puesto que hay que permitir todavía la reparación de cada pareja.

Fijemos una reparación $a$ de $p,q$. En su distribución de (10), aún sin excluir nada, sea $d_{a,r,y}$ la probabilidad de pedir la plaza $(r,y)$, para $r=p,q$. Para cada $r$ suman uno sobre $y$. Por (10) y (12), acotando el peso del otro primo por $M$,
$$
             d_{a,r,y}\ll M r/L_{pq}\le n^{-u+o(1)} .           \tag{20}
$$
Por cada columna $i$ ya sorteada sea $Y_i$ la suma de $d_{a,r,y}$ sobre sus plazas con $r=p,q$. Cada $Y_i$ es función de una sola elección y es $\le\eta=n^{-u/2}$ para $n$ grande, por (20). Antes de condicionar, $\sum_i\mathbb E Y_i\le 2\cdot1{,}1/T$ por (13). Por la unión de los conflictos posibles, la probabilidad bloqueada en la distribución de $a$ por una realización de las columnas es a lo sumo $\sum_iY_i$. Las posiciones físicas usan residuos distintos módulo ocho. De (19) y Markov,
$$
 \Pr\left\{\sum_iY_i\ge1/4\mid G\right\}
    \le\exp\left(\frac{-1/4+2(e-1)\,2{,}2/T}{\eta}\right)
    \le\exp(-1/(8\eta))
$$
eventualmente. Hay $O(n/T)$ reparaciones. Fijo por tanto una colocación sin conflictos que deja al menos $3/4$ de la probabilidad en cada reparación.

Para cada reparación elimino las opciones bloqueadas y renormalizo, aumentando todas las cargas a lo sumo en un factor $4/3$. Ahora sorteo las reparaciones independientemente entre sí conforme a estas nuevas leyes. El coste de los recursos de cualquiera de sus opciones es $\le (4/3)(0{,}002+2\cdot0{,}021)<1/8$. Otra vez por (17) hay una elección sin conflicto. Esto coloca todas las columnas conservadas y todas las reparaciones en sus bloques, sin repetir posiciones ni plazas. Las distribuciones auxiliares han servido solo para demostrar existencia.

## 7. Completar las filas y separar el paso exacto

En cada intervalo $C$ de (16) hay menos de $0{,}025|C|$ plazas originales de $\mathcal R$ para $Q$ grande. De ellas algunas ya se han utilizado, posiblemente en otro intervalo. Asigno las restantes una a una a posiciones distintas $x\equiv2\bmod8$ en el mismo $C$, evitando además el propio $y$ de cada plaza. Hay plazas de destino de sobra, incluso en la última elección. Todas estas posiciones son simples dentro de la banda. Las columnas de §6 dan todas las posiciones de $H$ junto con las reparaciones. Por §4.1 hay $O(n/T)$ incidencias en $H$, luego $w=O(1/T)$. Por la elección de las cantidades de reparación y la unicidad de §2.2 se tienen (2) y la unicidad de ternas. Con ello ya se cumplen las premisas usadas en §3.2 para demostrar (3).

Cada plaza $(p,y)$ tiene ahora un destino $x=f_p(y)$. Para las de §6 el desplazamiento es $\le\delta p/2$, y para las demás es $\le2h<\delta p/2$ eventualmente. Esto da (1), con las mismas clases de §5 para todos los intervalos a la vez. Como los $y$ de una misma clase distan al menos $p$ y $2\delta<1$, las biyecciones respetan el orden. En cada frontera de un intervalo a lo sumo un $y$ de la clase puede haber cambiado de lado. Esto justifica la discrepancia de a lo sumo dos en todo intervalo.

**El paso $p$.** En una clase auténtica $R_p$ todos los $y$ salvo el último satisfacen $y+p\in R_p$. Aquí $f_p(y+p)-f_p(y)=p+O(\delta p)$ cuando ambos existen. La igualdad exacta exigiría que los dos desplazamientos fuesen iguales. Dos destinos simples de la banda son congruentes entre sí módulo ocho y no pueden distar el primo impar $p$. Por tanto cada coincidencia $x,x+p\in E_p$ usa al menos una incidencia en $H$ y cada una de esas incidencias sirve para a lo sumo dos coincidencias. Su total es $O(n/T)$. En los $R_p$ es $\sum_p(|R_p|-1)=(s_0+o(1))n$ por la cuenta de una clase. Además, por haber evitado el propio $y$ en los simples y por (1), $\sum_p|E_p\cap R_p|=O(n/T)$. La pequeña distancia ordenada no significa que se hayan conservado los aciertos en los mismos enteros.

**Etiquetas exteriores.** En cada $C$ de (16), las posiciones de la banda ya ocupadas son a lo sumo $|C|/4+2+0{,}025|C|$, pues las múltiples están en dos residuos módulo ocho. Quedan más de $0{,}7|C|$ posiciones vacías. Asigno allí las plazas de $\mathcal P_{1/e}\setminus\mathcal R$ y luego las de $\mathcal P_{0{,}36}\setminus\mathcal P_{1/e}$ que pertenecen a $C$. Primero lleno los vacíos y solo después uso por segunda vez las posiciones exteriores ya ocupadas. Nunca se pone una etiqueta exterior sobre un sitio de la banda. Hay capacidad, pues por (16) la cantidad de etiquetas exteriores a colocar en $C$ es menor que $1{,}05|C|$ para $n$ grande, al ser $\log(25/9)<1{,}03$. Cada primo tiene a lo sumo una plaza en $C$, y $2h<\delta n^{0{,}36}$ garantiza (1) y el orden para los primos exteriores. Esta ampliación no crea ternas.

En el primer corte, si $l_C$ es el número de plazas originales de $\mathcal R$ en $C$ ya utilizadas en §6 y $a_C$ el de posiciones de §6 colocadas físicamente en $C$, la cantidad de huecos después de añadir las etiquetas exteriores de ese corte es
$$
          \bigl(|C|-N_C(\mathcal P_{1/e})+l_C-a_C\bigr)_+ .
$$
Por (16), §1.1 y $\sum l_C=O(n/T)$, la suma es $O(n/T)$, y la cuenta de incidencias da también exceso total $O(n/T)$. En el segundo corte las etiquetas exteriores solas suman en $C$ más de $|C|$ eventualmente. En efecto
$$
     \log(25/9)-s_0>\log(200/27)-1>1 ,
$$
pues $e^2<2{,}72^2<200/27$. Las cotas $2{,}718<e<2{,}72$ usadas aquí y en §2 se obtienen truncando $\sum 1/j!$ en $j=6$ y acotando la cola por $(1/7!)/(1-1/8)$. Queda la cobertura completa **solo para conjuntos desplazados**. Las propiedades de (2) y (3) siguen refiriéndose exclusivamente a $\mathcal R$.

## 8. Qué ensayo queda descartado y qué sigue pendiente

La prueba contradice la hipótesis inicial de que haya que detectar las columnas por reutilización de signos a partir de las cuentas ordenadas del §1. En un único sistema se pueden fijar primero todas las columnas y permitir después cualquier regla para compararlas. Por ejemplo, sea $F$ una marca elegida con todas las clases. En cada fila elíjanse hasta $r_p$ intervalos disjuntos sin sitios de $E_p\cap H\cap F$, aunque sean los de mayor masa para la referencia independiente. El suceso marcado en esos intervalos es de masa incidente cero, y cabe en una partición con $k_p\le2r_p+1$. Por (3) su masa de referencia es $o(1)$ si $\max_p (2r_p+1)p^2/n\le1$. Esto alcanza el ensayo de los huecos de [`lectura_farey`, §7](../../reviews/lectura_farey/informe.md) para el modelo, sin resolverlo para clases verdaderas. Tampoco distingue una marca obtenida coloreando los encuentros de una pareja y propagando su color a otros bloques, siempre que al final haya un solo bit por sitio.

La limitación decisiva es que el espaciado exacto de una pareja no se deduce de (2). El ejemplo de [B-128](../compatibilidad/informe.md) conserva el orden por desplazamientos polilogarítmicos para su cobertura, sin exigir (2). El [anexo de `lectura_copias`](../../reviews/lectura_copias/informe.md) impone cuentas por parejas en una rejilla común y el ejemplo de [B-258, §8](../paseo_doble/informe.md) estudia dos escalas de numeración por fila. En (1)–(3) se combinan proximidad a las clases, escalas propias de las parejas y una misma colocación en el intervalo para todas las marcas. El desplazamiento permitido en §6 puede ser mucho mayor que el de B-128. La comparación con B-227 y B-152 se limita al alcance de sus fichas. Aquellos índices de fila no son las ventanas del intervalo original. La prueba no usa sus estimaciones ni los resultados pendientes de promoción de B-258 y B-262.

**Siguiente ensayo aritmético.** Fijaría $0<\eta<1$, tres subbandas fijas disjuntas de $q,r,\ell$ por debajo de una cuarta de $p$, todas en $\mathcal R$. En los índices $k$ de $x=b_p+pk$ de una fila verdadera tomaría dos tramos contiguos de longitud $\lfloor p/\eta\rfloor$. Para cada visita conjunta de $q,r$ en el primero, contaría las etiquetas $\ell$ que aparecen en el segundo tanto en un retorno por $q$ como en uno por $r$. Los índices de esos retornos son $k+jq,k+j'r$, con $1\le j,j'\le 2n^{v-u}/\eta$ y
$$
                          \ell\mid jq-j'r .
$$
Cada etiqueta $\ell$ aparece a lo sumo una vez en cada lista por $pq\ell,pr\ell>n$. Además, para $q,r,\ell$ fijos, **incluso al variar $p$**, todos los pares $j,j'$ posibles son múltiplos de una misma dirección primitiva $(a,b)$. El determinante de dos pares es múltiplo de $\ell$ y tiene módulo $\le8 n^{2(v-u)}/\eta^2<\ell$. Si $x=z_{qr}+\tau qr$ con $z_{qr}$ el primer representante positivo común, el multiplicador $d$ de la dirección satisface
$$
                z_{qr}-b_\ell+q(r\tau+adp)\equiv0\bmod\ell .
$$
Empezaría por agrupar los conteos de las dos ventanas por $q,r,\ell,d$ y medir cuántos $p$ y cuántos índices $\tau$ distintos sobreviven a la vez a esta última condición y a $x\equiv b_p\bmod p$. Después se haría disminuir $\eta$ para respetar el presupuesto de B-259. El determinante solo controla la dirección, no el número de éxitos ni un sesgo de las marcas. Este ensayo usa los pasos exactos perdidos en (1)–(2).

## 9. Procedencia, versión y controles

Prueba escrita de autor, pendiente de revisión independiente. El encargo de producción es B-263, lote 122, clave `c860e3fed57ef78bb8d193afe4d2038bdcf5adca242399eed302f4dc7e154efe`. La copia de cabecera es la rama `r20/columnas_marcadas`. La diferencia respecto de la base de reserva solo registra encargos. Sin remoto. Consulté las instrucciones, el estado, las reservas y los relevos, y las entradas pertinentes del diario y de los intentos previos. No repetí el sorteo. El cotejo con `main` en `32f3dfe9b8a46e21c1bfce6a6519d791de3bab23`, versiones 88/13/160, mantuvo idénticas la ficha, la reserva y las ocho fuentes. No se modifican fuentes, mapas ni catálogo, ni se ha ejecutado Lean.

Las ocho primeras entradas son las fuentes de la ficha, con SHA-256 cotejado. Leí las fuentes señaladas completas y la demostración de B-259, incluida la corrección del dictamen. De B-227 y B-152 leí los archivos de alcance para comparación, sin usar sus demostraciones como premisa. Las referencias de contexto de B-258 y B-262 no importan sus dependencias transitivas. El argumento de interpolación, la concentración condicional y la construcción de las posiciones se han desarrollado en este informe. Los tres archivos matemáticos adicionales y los dos programas de antecedentes se distinguen en la tabla.

| Ruta | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/espectro_farey/alcance.md` | `d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d` |
| `research/reviews/lectura_farey/informe.md` | `bd549b6fb192e1923ab648b6ac3940480cb7549493af0677447631e54d66074c` |
| `research/packets/energia_espectral/alcance.md` | `81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6` |
| `research/packets/estructura_filas/alcance.md` | `be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21` |
| `research/packets/paseo_doble/informe.md` | `9936a9fb5c726392609408aa0926c52302cdbe29465c2969ce46f992fb815800` |
| `research/packets/momento_filas/informe.md` | `02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c` |
| `research/reviews/lectura_copias/informe.md` | `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334` |
| `research/packets/espectro_farey/informe.md` | `488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2` |
| `concentracion/ronda8/campoTernas.md` | `5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504` |
| `research/packets/compatibilidad/informe.md` | `b37405d494d7ea612ca403d11ae133a1305537228f9534281f720cbd29be6675` |
| `research/packets/espectro_farey/verificar.py` | `9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db` |
| `research/reviews/lectura_farey/control.py` | `f8e6770a768aea269156bdc1d593430b34445c2ca3e527777d0ca3a6f8c328e4` |
| `research/packets/columnas_marcadas/verificar.py` | `08c8ea323944417008a7de456f331a4162639bd20787979a36b6f7f7e8ef2b59` |

Comandos desde la raíz en Python 3.12.14, únicamente biblioteca estándar.

~~~sh
for f in research/packets/espectro_farey/verificar.py research/reviews/lectura_farey/control.py
do
  python3 -B "$f"
  python3 -B "$f" --self-test
done
d=research/packets/columnas_marcadas
python3 "$d/verificar.py"
python3 "$d/verificar.py" --self-test
python3 -O "$d/verificar.py"
python3 -O "$d/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
git diff --check --no-index /dev/null "$d/informe.md"
git diff --check --no-index /dev/null "$d/verificar.py"
~~~

En B-259 el control de autor reprodujo entre otros los 2.187 casos de marcas, y el de revisión los 48 experimentos de etiquetas y el contraste de masas $468$ y $351$. Ambos dieron códigos 0 y 10. En el [control propio](verificar.py), medido con límite de 8 segundos por ejecución y 2.000.000.000 bytes de espacio de direcciones, los códigos fueron 0, 10, 0 y 10. Las cuatro ejecuciones terminaron en menos de dos segundos cada una, con salida de errores vacía. Las dos salidas se reprodujeron byte por byte bajo `-O`. Sus SHA-256 respectivos son `c2ce24748d5f18f92dcbc4e39bc8e42b5b37a5c90408f21e237b46cdfc8174d4` y `87d36328062ee95e12ed0e293c3fd3912ad0edcac7a5686da981a050a7b5ba65`.

~~~text
CONTROL_OK rangos (48, 222, 21, 13, 13) marcas (145, 585, 127, 290, 8128, '2722/8265') pesos (32, 128, 5939) condición (65087, 15, 84167) pasos (15, 12, 1444, 6, 27)
VIOLATION: frecuencia triple (17, 7, 1, 1, 2, 3) dimensión 2 tras 222 rangos de pareja
~~~

* Las matrices de (5) se comprueban en cuatro tamaños, incluido $b=8$ en característica siete. Se ensayan los rangos simples, dobles y triples, los solapamientos de dos espacios de frecuencias y la intersección de tres. Para esta última el núcleo de la aplicación $(a,b,c)\mapsto(A_t^{\mathsf T}a-A_r^{\mathsf T}b,A_t^{\mathsf T}a-A_d^{\mathsf T}c)$ en las cifras libres tiene la dimensión de la intersección por inyectividad de cada traspuesta. La mutación $S=0$ supera las pruebas de rangos de parejas y de unicidad de ternas. Al comprobar (7) deja una dimensión común dos.
* En otra prueba se enumeran las $7^6$ columnas del caso $m=2$, $b=0$, con tres parámetros. En los 127 bloques con encuentros, se coteja la maximización sobre un bit común por columna con la maximización dual sobre signos de fila y bit. Hay 145 columnas múltiples y masa cuadrática 585. La distancia máxima es $2722/8265$ en ese caso finito, con pesos de referencia proporcionales a los recíprocos de $11,13,17$.
* El control de pesos comprueba las ocho clases de (12) en cuatro núcleos y compara la cuenta directa de (10) para parejas con la reconstrucción por restos, incluidas 5.939 apariciones del extremo de un soporte. El ensayo del condicionamiento tiene cuatro elecciones de 17 opciones, con 65.087 resultados sin conflicto. Se cotejan (18) en las 15 proyecciones no vacías y el paso de expansión de productos no negativos de (19).
* En $n=50\,000$ con los primos $101,103,107$ y centro 1234 se desplazan las incidencias a distancia a lo sumo 12 conservando su orden y los recuentos en 15 bloques de pareja. Hay 27 incidencias múltiples y el número de retornos de paso exacto baja de 1.444 a 6. Esta comprobación local conserva el grado de cada columna y no pretende realizar los límites de la construcción.

El filtro del paquete dio cero errores y cero avisos. El control público de la copia dio `Control local OK` con 2.475 archivos, 482 módulos, 259 lemas y objetivos, 122 investigaciones y siete reservas. `git diff --check` pasó. Las dos comparaciones con `/dev/null` dieron el código 1 por diferencia de contenido, sin diagnósticos de espacios. Se comprobaron también los blancos finales, el salto final de línea, los enlaces locales y las huellas consignadas en la tabla. Los ensayos son contrastes finitos. La prueba escrita, en particular (7), (10) y la compatibilidad simultánea de §§5–6, requiere una lectura matemática independiente.
