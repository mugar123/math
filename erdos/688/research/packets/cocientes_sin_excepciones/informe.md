# B-372 · Tuplas simultáneas sin excepciones en los cocientes primos

Producción de Codex, lote 289, 28 de diciembre de 2026 UTC. Base b21ca0c008fecb3d661a82652a9d1633f2b9d25f, rama r20/cocientes_sin_excepciones en 3fbbbe8bc6edd0fa608a8b956d7931ce1ecdbdaa, versiones 169/15/353 de estado, prioridad y catálogo. Prueba escrita de autor, para revisión independiente.

## 1. Resultado

Para un intervalo $z+[1,M]$ de enteros positivos, escribimos $P_y=\prod_{p\le y}p$ y
$$
 b_z(d)=\frac{d\log M}{M}\#\{1\le x\le M:d\mid z+x,\quad
          \gcd((z+x)/d,P_M)=1\}.
$$
Los cocientes de cada grupo son una tupla admisible, contenida en un intervalo de a lo sumo $\lceil M/d\rceil$ enteros. Cada grupo exige la parte **exacta** $d$ formada por factores primos hasta $M$. Escribimos $\Omega(d)$ para el número de factores primos con multiplicidad, con $\Omega(1)=0$.

Sea $E=\limsup_n\varepsilon_n$ para el #688. La siguiente es una condición necesaria.

**Si $E=1/e$, para cada entero fijo $J\ge1$ existen $\sigma>0$ y una sucesión de intervalos de longitudes $M\to\infty$ con las tres propiedades siguientes a la vez.**

1. $b_z(p)\ge1.16125$ para **todo** primo $p\le M^{3/20}$.
2. $b_z(d)\ge1.16125$ para **todo** $d\le M^\sigma$ con $\Omega(d)\le J$ y para **toda** potencia de primo hasta $M^\sigma$, cualquiera que sea el exponente.
3. Valen también las cuatro condiciones de media de [B-368, §1](../cocientes_simultaneos/informe.md) y el peso ampliado de su §8 para $s=3/20$ y $\lambda=1.16125$.

Se puede tomar una constante estrictamente mayor que $1.16125$ en las tres propiedades. El traslado $z$ es el mismo dentro de cada intervalo. Se permite que $\sigma$ dependa de $J$. En el primer punto no hay que reducir el exponente $3/20$ al aumentar $J$.

La diferencia con una afirmación de media es relevante para usar este criterio. Para excluir $E=1/e$ bastaría que, para todo $M$ suficientemente grande y todo $z$, **un solo** primo $p\le M^{3/20}$ incumpliera el punto 1. En §10 se indican versiones para $0.36$. No se prueba que tenga que existir tal primo.

## 2. El enunciado general y la elección de las clases altas

Sea $S(a)=1-F_{a,1}$ con la notación de [B-356](../umbral_general_lean/alcance.md), es decir, el límite superior de la máxima proporción de sitios que se dejan libres en $[1,M]$ eligiendo una clase de restos por cada primo $M^a<p\le M$. Usaremos
$$
 K(a)=e^{-\gamma_{\rm E}}S(a)/a,\qquad K_*=\sup_{0<a<1}K(a).
$$
Fijamos $0<a<1$, $0<s<\min(a,1/2)$, $0<\lambda<K(a)$ y $J\ge1$ entero. Demostraremos los tres puntos de §1 con $s,\lambda$ en lugar de $3/20,1.16125$ y con algún $0<\sigma<s$. Se incluirán además todas las potencias $p^i\le M^s$ salvo, posiblemente, las de una lista fija de primos pequeños cuando $p^i>M^\sigma$.

Tomamos una sucesión que alcanza el límite superior de $S(a)$. Sea $A=A_M$ el conjunto de sitios libres, $\alpha=S(a)$, $\alpha_M=|A|/M\to\alpha$. Escribimos $Y=M^a$, $D=\lfloor M^s\rfloor$. Impongamos para $Y<p\le M$ que $-z$ sea la clase elegida. Para $p\le Y$ elegimos las coordenadas de $z$ de forma uniforme e independiente módulo $p^{1+\lfloor\log M/\log p\rfloor}$. El teorema chino de los restos da un entero no negativo $z$ para cada realización. No hay restricción de altura.

Vamos a probar que una **proporción acotada inferiormente por una constante positiva** de esas elecciones bajas satisface los puntos 1 y 2, con un margen fijo. Las condiciones del punto 3 se podrán imponer a la vez porque la esperanza del error cuadrático correspondiente tiende a cero. La constante positiva podría ser muy pequeña.

## 3. Una cota superior para cada progresión corta en el espacio de residuos

Para $0<v<u<1$ se cumple
$$
          S(v)\le S(u)\le (u/v) S(v).                               \tag{1}
$$
La primera desigualdad se obtiene suprimiendo requisitos. Para la segunda se eligen uniformemente las clases adicionales de $M^v<p\le M^u$. Por Mertens se conserva en media la proporción $v/u+o(1)$ de los sitios inicialmente libres. Se toma una elección al menos tan buena como la media y luego los límites superiores. En particular $K$ no aumenta y es continua.

Pongamos
$$
                   L_q(r)=\frac qM |A\cap(r+q\mathbb Z)|.
$$
Para todo $\eta>0$ existe $\gamma>0$ tal que, para $M$ suficientemente grande en nuestra sucesión,
$$
             L_q(r)\le\alpha+\eta
              \quad (q\le M^\gamma,\ r\bmod q).                      \tag{2}
$$
En efecto, elegimos $\gamma<a$, $a'=a/(1-2\gamma)<1$ y $S(a')<\alpha+\eta/2$ usando (1). Renumeremos una clase de paso $q$ en el intervalo como $1,\ldots,N$, donde $|N-M/q|\le1$. Se cumple $N^{a'}\ge M^a$ para $M$ grande. El paso $q$ es invertible para todos los primos $N^{a'}<p\le N$. Por tanto los puntos de $A$ en esa clase omiten un resto para cada uno de ellos. El límite superior que define $S(a')$ acota la densidad en toda longitud $N$ suficientemente grande. Como $Nq/M\to1$ uniformemente, obtenemos (2).

Para cada $q$ fijo, $L_q(r)\to\alpha$ en todos los residuos. En efecto la media es $\alpha_M$ y la cota superior vale para todo $\eta>0$. Para módulos crecientes **solo** tenemos el control unilateral (2). Esta distinción se usa al elegir los restos en §7.

## 4. Diferencias de los recuentos en los divisores

Sea $\Pi(W)=\prod_{p\le W}(1-1/p)$. Para $2\le W\le Y$ y $d\le D$ definimos
$$
 \begin{split}
 V_W(d)&=\frac d{M\Pi(W)}
  \#\{x\in A:d\mid z+x,\quad \gcd((z+x)/d,P_W)=1\},\\
 \Delta_W(d)&=\sum_{e\mid d}\mu(d/e)V_W(e),\qquad
 V_W(d)=\sum_{e\mid d}\Delta_W(e).
 \end{split}                                                       \tag{3}
$$
Aquí $\mu$ es la función de Möbius. Siempre
$$
              b_z(d)\ge \Pi(Y)\log M\ V_Y(d),                       \tag{4}
$$
porque ningún $x\in A$ da un factor primo de $z+x$ en $(Y,M]$ y $d\le D<Y$.

La prueba necesita un presupuesto de errores **sin el peso $1/d$**. Tomemos $K\ge2$ entero fijo como corte de los primeros primos, distinto de la función $K(a)$. Sea
$$
 \mathcal D=\{d\le D:\Omega(d)\le J\}
             \cup\{p^i\le D:i\ge1,\ p\text{ primo}\}.
$$
Probaremos
$$
 \begin{aligned}
 \sum_{d\in\mathcal D}\mathbb E|\Delta_W(d)|^2&\ll_J 1+o(1)
                 &&(W=K,Y),\\
 \sum_{d\in\mathcal D}\mathbb E|\Delta_Y(d)-\Delta_K(d)|^2
             &\ll_J K^{-1/2}+o(1).                                 \tag{5}
 \end{aligned}
$$
Los términos $o(1)$ se entienden con $K$ fijo. Las constantes principales son independientes de $K$. No se usa aún la optimalidad de $A$.

### 4.1. Coeficientes exactos

El grupo de los restos bajos de $z$ es cíclico por el teorema chino de los restos. Tomamos caracteres $e^{2\pi i h z/q}$ en forma irreducible, incluido el carácter constante de denominador uno. Escribamos $T(\theta)=M^{-1}\sum_{x\in A} e^{2\pi i x\theta}$. El coeficiente de $V_W(d)$ es
$$
 T(h/q)\,c_W(q/(q,d)),\qquad
 c_W(b)=1_{b\mid P_W}\frac{\mu(b)}{\varphi(b)} .
$$
En efecto el núcleo de (3) se obtiene muestreando $z+x=dv$ con $v$ unitario módulo $P_W$, con media uno en el grupo de periodos $dP_W$. Los caracteres ajenos al periodo no contribuyen. Los caracteres de denominador residual $b$ dan la media de Ramanujan indicada, por separado en cada primo.

Al tomar la diferencia de (3), el coeficiente se anula salvo si $q=db$ con $b\mid P_W$. En este caso vale
$$
 T(h/q)\,c_W(b)
      \prod_{\substack{p\mid d,\ p\le W\\p\nmid b}}
                (1-1/p)^{-1}.                                     \tag{6}
$$
Para verlo basta calcular en cada primo $p$ que divide a $d$. Si $p^i\Vert d$, se resta el factor correspondiente a $i-1$ del correspondiente a $i$. Si $p\le W$ quedan únicamente los exponentes $i,i+1$ del denominador, con factores $p/(p-1)$ y $-1/(p-1)$. Si $p>W$ queda solo el exponente $i$ con factor uno. Esto vale también si se fijan las demás coordenadas y se mira la descomposición respecto de $z\bmod p^{1+\lfloor\log M/\log p\rfloor}$.

### 4.2. Suma de las energías

El producto de (6) es a lo sumo $2^J$. Para un denominador $q$ fijo, la suma sobre $d$ de los cuadrados de los factores que acompañan a $T(h/q)$ está acotada por
$$
                4^J\sum_{b\ge1}\frac{\mu(b)^2}{\varphi(b)^2}\ll_J 1.
$$
Para la diferencia de los dos cortes, si $b$ tiene un factor mayor que $K$ usamos la cola con $b>K$. Si $b\mid P_K$, los dos productos solo difieren en factores $p/(p-1)$ con $p>K$ y $p\mid d$, y la diferencia es $O_J(1/K)$. En total el coste pasa a ser $O_J(K^{-1/2})$, ya que
$$
 \sum_{b\ge1}\frac{\mu(b)^2 b^{1/2}}{\varphi(b)^2}
       =\prod_p\left(1+\frac{\sqrt p}{(p-1)^2}\right)<\infty .
$$
Por la gran criba en la forma elemental de [B-368, §4](../cocientes_simultaneos/informe.md), la suma de $|T(h/q)|^2$ sobre todas las fracciones reducidas de denominador $q\le Q$ es $O(1+Q^2/M)$. Basta usar arcos disjuntos de longitud $\min(1/M,1/Q^2)$ y acotar cada valor central por la media y la integral del valor absoluto de la derivada de $|T|^2$. Esto demuestra lo requerido para $q\le\sqrt M$.

Para $\sqrt M<q\le M$ agrupamos en bloques $Q<q\le2Q$ con $Q\ge\sqrt M$. Cada $b=q/d$ es mayor que $Q/D$. Hay a lo sumo $\tau(q)$ elecciones de $b$, donde $\tau$ cuenta divisores positivos. Como $\tau(q)=M^{o(1)}$ en este rango y $b/\varphi(b)\le\tau(b)$, la suma de cuadrados de los factores para cada $q$ es $\ll_J M^{o(1)}D^2/Q^2$. Con la misma gran criba y $O(\log M)$ bloques se obtiene un coste $M^{o(1)}D^2/M=o(1)$.

Para $q>M$, Parseval en los restos módulo $q$ da
$$
              \sum_{0\le h<q}|T(h/q)|^2=\frac{q|A|}{M^2}\le q/M .
$$
Ya no importa la reducción de las fracciones al mayorar. El coste total de este rango es
$$
 \ll_J\frac1M\sum_{d\le D}d\sum_{b\mid P_Y}\frac b{\varphi(b)^2}
     \ll_J \frac{D^2\log M}{M}=o(1).
$$
En la última suma se usa el producto de $1+p/(p-1)^2=1+1/p+O(1/p^2)$ y Mertens. Por Parseval en $z$ esto concluye (5).

### 4.3. Todos los exponentes de un mismo primo

Sea $Z(d)=\Delta_K(d)$ o $Z(d)=\Delta_Y(d)-\Delta_K(d)$. Se cumple
$$
 \sum_{p\le D}\mathbb E
     \max_{j\ge1,\ p^j\le D}
        \left|\sum_{i=1}^{j} Z(p^i)\right|^2
       \le 8\sum_{p^i\le D,\ i\ge1}\mathbb E|Z(p^i)|^2 .               \tag{7}
$$
Fijemos todas las coordenadas distintas de $p$. Según (6), $Z(p^i)$ solo usa los primeros $i+1$ dígitos en base $p$ y tiene media cero al condicionar en los primeros $i-1$. Separando los $i$ pares de los impares, cada sucesión da diferencias de martingala para las filtraciones correspondientes. La desigualdad maximal cuadrática de Doob da el factor 4 en cada una. Se suman usando $|u+v|^2\le2|u|^2+2|v|^2$ y la ortogonalidad dentro de cada sucesión. Integrar en las restantes coordenadas prueba (7).

En particular, para cualquier $\epsilon>0$ fijo, la probabilidad de que
$$
          |V_Y(d)-V_K(d)|\le\epsilon
                      \qquad(d\in\mathcal D)                        \tag{8}
$$
falle es $\ll_{J,\epsilon} K^{-1/2}+o(1)$. Para $\Omega(d)\le J$ basta que **cada** diferencia de (5) esté acotada en valor absoluto por $\epsilon/2^J$, pues hay a lo sumo $2^J$ divisores. Para todas las potencias usamos (7), sumando aparte el término de $d=1$.

## 5. Qué se elegirá antes de restituir los primos grandes de la criba

Fijamos $0<\epsilon<\alpha/5$ de modo que
$$
                 (\alpha-4\epsilon)e^{-\gamma_{\rm E}}/a>\lambda .
$$
Escribamos $D'=\lfloor M^\sigma\rfloor$ con $0<\sigma<s$ a elegir. Para el corte fijo $K$ queremos
$$
 \begin{aligned}
 V_K(d)&\ge\alpha-\epsilon
        &&(d\le D',\ \Omega(d)\le J\ \text{o }d\text{ potencia de primo}),\\
 V_K(p^j)&\ge\alpha-2\epsilon
        &&(p>K,\ p^j\le D,\ j\ge1).                                \tag{9}
 \end{aligned}
$$
La primera condición se impondrá con probabilidad $\ge c_0>0$ independiente de $K$. La segunda se añadirá con coste a lo sumo una potencia de $\log(2K)$ en la probabilidad. Solo después se usará (8). Esto evita elegir $K$ en función de una probabilidad que se podría perder completamente al aumentarlo.

Para la primera condición, pongamos $t=\epsilon/2^{J+1}$. Los sucesos indeseados son
$$
 \begin{array}{ll}
 |\Delta_K(d)|>t
     & (2\le d\le D',\ \Omega(d)\le J),\\
 \min_{j\ge1,\ p^j\le D'} V_K(p^j)<\alpha-\epsilon
     & (p\le D'\text{ primo}).
 \end{array}                                                       \tag{10}
$$
El recuento $V_K(1)$ converge a $\alpha$ uniformemente en todas las elecciones de las primeras clases, por (2) para módulo fijo. Evitar los sucesos basta por (3). La suma de sus probabilidades está acotada por una constante que depende solo de $J,\epsilon$, por (5) y (7). No se está suponiendo que esta suma sea menor que uno.

En lo que sigue un **soporte** es el conjunto de primos de los que depende un suceso entre los que aún no se han fijado. Se permiten soportes mayores que el conjunto mínimo de variables necesarias. Una vez fijadas todas las coordenadas hasta $K$, en la primera línea de (10) basta tomar los divisores primos de $d$ mayores que $K$ y en la segunda basta $p$ si es mayor que $K$. El cardinal de cada soporte no supera $J$. En estas coordenadas $p>K$ solo se mira el resto módulo $p^{\lfloor\log D'/\log p\rfloor}$.

## 6. El control de las primeras coordenadas

Sea $B=P_K^{J+1}$, fijo durante el límite en $M$. Elegimos una tolerancia $u>0$ con $2^{J+1}u<t$ y $4u<\epsilon$. En virtud de (2), para $q$ hasta una pequeña potencia de $M$ todas las cantidades $L_q(r)$ tienen un techo $\alpha+\eta$. Escogeremos $\eta$ más pequeño que $u$ y $\sigma$ suficientemente pequeño después de fijar $K$.

Los sucesos de la primera línea de (10) con todos los factores de $d$ hasta $K$ son imposibles para $M$ grande. En efecto $dP_K$ divide a $B$, y todos los restos de ese módulo fijo tienen densidad $\alpha+o(1)$. Así $V_K(e)=\alpha+o(1)$ para cada $e\mid d$, uniformemente. Se usa $\sum_{e\mid d}\mu(d/e)=0$.

Para un primo $p\le K$ se deben considerar también potencias de exponente creciente. Sean $B_p=P_K/p$ y $r$ un resto cualquiera módulo $B_p$. Las densidades
$$
        L_{p^j B_p}(-z\bmod p^j,\ r\bmod B_p),\qquad
          0\le j\le 1+\lfloor\log D'/\log p\rfloor
$$
son una martingala en los dígitos de $z$ en base $p$. Escribimos dos restos compatibles dentro de $L$ para indicar el resto que determinan. La propiedad de martingala es exacta porque cada término es la media de los $p$ refinamientos. El primer término es al menos $\alpha-\eta$ y todos son a lo sumo $\alpha+\eta$ por (2) si $M$ es grande y $K B D'\le M^\gamma$. La probabilidad de que alguno caiga por debajo de $\alpha-u$ es a lo sumo $2\eta/u$. Basta detener la martingala no negativa obtenida al restarla de $\alpha+\eta$ en su primer valor mayor que $u$.

Cada $V_K(p^j)$ es una media de densidades en los restos módulo $p^{j+1}B_p$. De hecho son los restos $-z+p^j v\bmod p^jP_K$ con $(v,P_K)=1$. Para la coordenada $p$ se toman los $p-1$ hijos que no siguen el siguiente dígito de $-z$. Para cada resto permitido en $B_p$ la media de esos hijos es al menos
$$
          \frac{p(\alpha-u)-(\alpha+\eta)}{p-1}\ge\alpha-3u,
$$
si el padre cumple la cota inferior. Basta controlar los padres para todos los $r\bmod B_p$. Por la unión finita, eligiendo $2\eta\sum_{p\le K}B_p/u<1/8$, la probabilidad de un suceso de la segunda línea con $p\le K$ es a lo sumo $1/8$.

## 7. Elección de las coordenadas con mucha probabilidad de fallo

Después de fijar los primos hasta $K$ y, en su caso, algunos más, escribamos $\mathcal E$ para la lista de (10), $S_E$ para el soporte restante de $E$ y $\mathbb P_F$ para la probabilidad condicional a los valores fijados. Usamos el potencial
$$
                 \Phi=\sum_{E\in\mathcal E}2^{|S_E|}\mathbb P_F(E).
$$
Por §5, en el primer paso su esperanza sobre las coordenadas hasta $K$ está acotada independientemente de $K$. Fijamos $C\ge1$ suficientemente grande en función de $J,\epsilon$ para que $\Phi\le C$ tenga probabilidad al menos $7/8$ en ese paso. Junto con §6, en una proporción al menos $3/4$ de las asignaciones iniciales tenemos $\Phi\le C$ y ningún suceso de soporte vacío ocurre. Esto es para $M$ suficientemente grande en función de los parámetros fijos.

Pongamos
$$
       g=\frac1{8J},\qquad \rho=\frac g{2C},\qquad
       H=\lceil 2C/g\rceil+1 .
$$
Mientras haya una coordenada $p>K$ todavía sin fijar con $\sum_{E:p\in S_E}\mathbb P_F(E)\ge g$, tomamos la menor de ellas. Al sortearla y quitarla de los soportes, la esperanza del nuevo potencial es a lo sumo $\Phi-g$, pues cada peso de un suceso que la usa se reduce a la mitad. Como es no negativo y $\Phi\le C$, con probabilidad al menos $\rho$ el nuevo potencial no supera $\Phi-g/2$. En efecto, si la probabilidad de esta última condición es $v$, la esperanza es al menos $(1-v)(\Phi-g/2)$.

También queremos que ningún suceso se haga inevitable al fijar esta coordenada. He aquí el control que permite compatibilizar ambas operaciones. Tras $i$ de estas elecciones guardamos
$$
       L_{Be}(r\bmod B,-z\bmod e)\ \ge\ \alpha-u_i                 \tag{11}
$$
para todos los $r\bmod B$ y todos los $e\le D'$ con $\Omega(e)\le J$ formados por los $i$ primos elegidos después de $K$, incluido $e=1$. Usamos $u_i=\eta R^i$. Basta tomar
$$
     R> \max(2,\,4 B(H+1)^J/\rho),\qquad
     0<\eta<u/R^{H}
$$
y reducir $\eta$ si hace falta para §6. Elegida $\gamma$ de (2), tomamos $0<\sigma<\min(s,\gamma/3)$. Así todos los módulos de §§6–7, de tamaño a lo sumo $K B(D')^2$, entran en (2) para $M$ grande. El caso $i=0$ de (11) vale por la convergencia para el módulo fijo $B$.

Al revelar un nuevo $p$, para cada $e,r$ de (11) observamos la martingala
$$
 L_{Bep^j}(r\bmod B,-z\bmod e,-z\bmod p^j),\qquad
              0\le j\le\lfloor\log D'/\log p\rfloor .
$$
Partimos de un valor al menos $\alpha-u_i$ y usamos el techo $\alpha+\eta$. La probabilidad de alguna caída por debajo de $\alpha-u_{i+1}$ es a lo sumo $(\eta+u_i)/u_{i+1}\le2/R$. Hay a lo sumo $B(H+1)^J$ pares $e,r$, puesto que $J$ factores ordenados, permitiendo el uno, bastan para escribir todo $e$. Esta unión de fallos cuesta menos de $\rho/2$. Se conservan (11) para el siguiente paso y la cota inferior para todas las potencias del nuevo primo con $e=1$.

Con esas garantías, para todo $d$ de la primera línea de (10) que acaba de quedar determinado y todo divisor $f\mid d$, tenemos $|V_K(f)-\alpha|\le u$. En efecto, escribir $f=f_0 e$ con $f_0$ formado por primos hasta $K$ permite expresar el recuento como una media de densidades en los restos de (11). Se usa que $f_0 P_K$ divide a $B$, y que, para las coordenadas mayores que $K$ en $f$, solo se exige la divisibilidad por $e$. La cota superior es (2). Así $|\Delta_K(d)|\le 2^J u<t$. Para las potencias del nuevo primo usamos el mismo argumento con $e=1$ en la martingala de este paso y sin restricción de exponente dentro de $D'$. Ningún suceso de soporte vacío ocurre.

En cada paso tenemos por tanto probabilidad condicional al menos $\rho/2$ de mantener las garantías y reducir el potencial en $g/2$. No puede haber $H$ de estos pasos. La elección del primo siguiente se hace solo con la información ya revelada. Al parar, las coordenadas todavía libres mantienen su ley producto al condicionar en el historial exacto de las elecciones reveladas.

### 7.1. Las coordenadas restantes

Dos sucesos se consideran vecinos cuando sus soportes restantes se cortan. Para $v_E=\mathbb P_F(E)$ tenemos $v_E\le g$ y $\sum_{E'\sim E}v_{E'}\le Jg$. Así
$$
            2v_E\prod_{E'\sim E}(1-2v_{E'})\ge v_E .
$$
Por el lema local de Lovász, la probabilidad condicional de evitar todas las prohibiciones es al menos $\prod_E(1-2v_E)\ge\exp(-4C)$. Para precisar la versión usada, por inducción en el número de sucesos que se pide evitar se acota la probabilidad de $E$ bajo ese condicionamiento por $2v_E$. Se quitan primero los vecinos del condicionamiento, conservando el numerador a lo sumo $v_E$ por independencia respecto de la familia de no vecinos. En el denominador las evitaciones de los vecinos cuestan como mínimo el producto de $1-2v_{E'}$ por la inducción. La regla de la cadena da la cota indicada. Los sucesos ya descartados de soporte vacío se pueden omitir.

La probabilidad de la primera línea de (9) es por tanto al menos
$$
                 c_0=\tfrac34(\rho/2)^H\exp(-4C)>0,                 \tag{12}
$$
independiente de $K$. Al pedir una precisión inicial menor para los módulos que ya se han revelado, se ha reducido $\sigma$, sin reducir la probabilidad de (12).

## 8. Recuperar el exponente completo para los primos

Revelamos solo las coordenadas hasta $K$ y los dígitos en las coordenadas $p>K$ hasta $p^j\le D'$. El éxito de la primera línea de (9) ya está decidido. Para cada $p>K$ con $p\le D$ escribamos $q_p$ para la probabilidad condicional de que falle la segunda línea de (9) en ese primo. Por (5), (7) y la convergencia uniforme de $V_K(1)$,
$$
            \mathbb E\sum_{K<p\le D}q_p\le C'
$$
con $C'\ge1$ fijo independiente de $K$. Así, con probabilidad al menos $c_0/2$ tenemos éxito en la primera línea y $\sum_p q_p\le 2C'/c_0$.

En cualquier prefijo así elegido, la sucesión $V_K(p^j)$, incluidos $j=0$ y los dígitos restantes, es una martingala para cada $p>K$. Solo se miran los puntos que sobreviven en los primos hasta $K$, ahora fijos, y se toma una clase de paso $p^j$ con el factor normalizador $p^j$. El último valor revelado es al menos $\alpha-\epsilon$, incluido el caso de $j=0$ cuando $p>D'$. Hay una cota superior $2/\Pi(K)$ en toda la sucesión, porque se cuentan a lo sumo $M/p^j+1$ puntos antes de cualquier eliminación. Al detener en la primera caída por debajo de $\alpha-2\epsilon$ o en el último exponente, obtenemos
$$
     \alpha-\epsilon\le q_p(\alpha-2\epsilon)+(1-q_p)\frac2{\Pi(K)},
     \qquad 1-q_p\ge \epsilon\Pi(K)/2 .
$$
Como los dígitos restantes son independientes entre primos, la probabilidad condicional de éxito simultáneo es $\prod_p(1-q_p)$. Para $q_p\le1/2$ usamos $1-q_p\ge\exp(-2q_p)$. Los demás son a lo sumo $4C'/c_0$. Concluimos que la probabilidad de (9) es al menos
$$
 \frac{c_0}2\exp(-4C'/c_0)\big(\epsilon\Pi(K)/2\big)^{4C'/c_0}.       \tag{13}
$$
Todos los parámetros de esta expresión, salvo $\Pi(K)$, están fijados con independencia de $K$. Por Mertens, (13) domina una potencia inversa de $\log(2K)$ por un factor positivo fijo. Ahora sí podemos elegir $K$ suficientemente grande para que el término principal del error de (8) sea menor que un cuarto de (13). Se fijan después $R,\eta,\gamma,\sigma$ según §§6–7. Con $M$ suficientemente grande el error total es menor que la mitad de (13).

Por (4), (8), (9) y $\Pi(Y)\log M\to e^{-\gamma_{\rm E}}/a$ se obtiene $b_z(d)\ge\lambda$ en los dos dominios exigidos, con un margen fijo. Los primos $p\le K$ se incluyen todos cuando $M^\sigma\ge K$. Las potencias $p^j$ con $p>K$ se incluyen hasta $D$, aunque $p\le D'$.

## 9. Compatibilidad con los promedios

Tomamos los pesos de [B-368, §§1 y 8](../cocientes_simultaneos/informe.md) con $D=\lfloor M^s\rfloor$ y escribimos explícitamente su suma
$$
 \nu_M(d)=1_{d\le D}\left(\frac1{d^2}+\frac1{dH_D}+\frac1D+
                         \frac{1_{d\ {\rm primo}}}{\pi(D)}\right)
          +\frac{1_{d\le M/(\log M)^2,\ p\mid d\Rightarrow p\le M^s}}{d\log M},
        \qquad H_D=\sum_{d\le D}1/d .
$$
El soporte ampliado incluye $d>D$. Aunque (5) no se ha usado allí, para cada uno la definición de $V_Y(d)$ de (3) sigue siendo válida y se cumple (4). Las condiciones de B-368 (7) valen para $A$ por §3. La prueba de (11) de aquel trabajo con $c=a$ y su ampliación de §8.1 dan
$$
         \mathbb E\sum_d\nu_M(d)\big(V_Y(d)-\alpha_M\big)^2=o(1).
$$
La expectativa se toma en el mismo espacio de elecciones bajas. Como el suceso obtenido en §8 tiene probabilidad acotada inferiormente por una constante positiva, el promedio condicional del error sigue siendo $o(1)$. Por tanto se pueden elegir en él los traslados con
$$
                     \sum_d\nu_M(d)(\lambda-b_z(d))_+^2=o(1).        \tag{14}
$$
No se cambia el intervalo después de examinar un divisor. También se conserva esta conclusión al añadir cualquier familia finita de pesos permitida por el argumento de B-368 que satisfaga la misma estimación de la esperanza.

## 10. Aplicación a los cortes del #688

Definamos la cantidad más sencilla
$$
      P(s)=\limsup_{M\to\infty}\ \max_{z\ge0}\
                         \min_{p\le M^s,\ p\ {\rm primo}} b_z(p).
$$
Este símbolo se usa solo en la presente sección. El máximo existe por periodicidad, pues los requisitos individuales dependen de $z$ módulo $pP_M$. No se pide ninguna media en su definición. Para $0<s<1/2$ el resultado anterior da
$$
           K(s)\le P(s)\le C,                                       \tag{15}
$$
donde $C$ es el coeficiente máximo de tuplas admisibles de B-367. La primera desigualdad se obtiene con $a>s$ y $\lambda<K(a)$, usando continuidad al bajar $a$ hasta $s$. Para la segunda basta $p=2$, con un intervalo de a lo sumo $\lceil M/2\rceil$ enteros para los cocientes admisibles.

También podemos definir $P_J^+(s)$ como el supremo de los $\lambda$ para los que en una sucesión se satisfacen conjuntamente (14), la cota $b_z(d)\ge\lambda$ de la primera línea de (9) en el dominio allí indicado y esa misma cota para todas las potencias de la segunda línea. Se permiten algún $0<\sigma<s$ y algún $K$ fijo en la descripción de esos dominios. Por el mismo argumento y [B-368, (19)](../cocientes_simultaneos/informe.md),
$$
       K(s)\le P_J^+(s)\le\min\{P(s),\widehat C_s\}\le K_*,
       \qquad\lim_{s\downarrow0}P_J^+(s)=K_* .                      \tag{16}
$$
En particular, ambos criterios pueden usarse como **cotas superiores suficientes**, aun si se permiten valores grandes de $C$ para tuplas aisladas. La igualdad límite se refiere a $P_J^+(s)$. No se ha deducido esa igualdad para $P(s)$ solo con el mínimo sobre primos.

Para $1/2<u<1$ y $2\le H\le3$ ponemos $a=(1-u)/H$. Recordemos de [B-367, §§2–3](../primos_cofactores/informe.md)
$$
      D_H(u)=e^{-\gamma_{\rm E}}\int_0^H\frac{\rho_{\rm D}(v)}{1-av}\,dv,
$$
donde $\rho_{\rm D}$ es la función de Dickman. En la selección de B-367 se parte de la parte libre de los primos mayores que $M^u$. Se retienen los puntos cuyo trasladado es el producto de un primo mayor que $M^u$ y un cofactor a lo sumo $M^{1-u}$ de factores hasta $M^a$. **Antes de cribar los primos hasta $M^a$**, los puntos seleccionados ya omiten una clase por primo de $(M^a,M]$. El recuento uniforme de B-367 (o B-368 (5)–(6) y la media de la traslación) da una proporción al menos $S(u)e^{\gamma_{\rm E}}aD_H(u)-o(1)$ en una sucesión. Por tanto
$$
      S(u) D_H(u)\le K(a)\le P_J^+(s)\le P(s)
        \qquad(0<s<a).                                              \tag{17}
$$

Si $E=1/e$, entonces $S(0.582)=1$ por B-356. Para $H=8/3$ obtenemos $a=0.15675$, de modo que sirven $s=3/20$ y cualquier otro $0<s<0.15675$. El certificado de B-367 (7) da $D_{8/3}(0.582)>1.16125$. De (17) y de la construcción con $\lambda$ estrictamente entre $1.16125$ y $K(a)$ se sigue §1.

Para los cortes inferiores usamos de nuevo (17), ahora con $H=3$. En los intervalos de integración de [B-367, §5](../primos_cofactores/informe.md) se tiene $u=x/(1-x)$ y $x\le0.489$, por lo que $a\ge(1-2\cdot0.489)/(3(1-0.489))>1/80$. Si $P_J^+(1/80)\le C_0$, entonces $F_{u,1}\ge1-C_0/D_3(u)$. Aplicando los dos mayorantes afines de B-367 (8) y la misma integración de (9)–(10) de dicho informe se obtienen las implicaciones
$$
 \begin{aligned}
 P_J^+(1/80)\le1.009 &\quad\Longrightarrow\quad E\le0.35998,\\
 P_J^+(1/80)\le1     &\quad\Longrightarrow\quad E\le0.35895.
 \end{aligned}                                                      \tag{18}
$$
En cualquier fila se puede sustituir $P_J^+$ por $P$ en la hipótesis. Si se demuestra $P(1/80)\le1.009$, el cálculo para $0.36$ de B-368 §6 garantiza también una fracción de huecos en el límite inferior mayor que $91/10^6$.

Estos resultados no demuestran las premisas de (18), ni que $P(3/20)\le1.16125$. Tampoco prueban que $P_J^+(s)<\widehat C_s$ para algún $s$. Se ha demostrado que se puede exigir la nueva propiedad, y que bastaría refutarla.

## 11. El mínimo no sale de la media por un cambio de pesos

### 11.1. El caso de los primos por separado

Para obtener solo la primera desigualdad de (15) se puede prescindir de la elección adaptativa y del lema local. Tomemos $a>s$ y $A$ como en §2, conservando el argumento de §3 para los módulos fijos. Para $K$ fijo, las cantidades $V_K(1)$ y $V_K(p)$ con $p\le K$ son $\alpha+o(1)$ uniformemente, pues intervienen solo módulos fijos. Condicionados los restos hasta $K$, los sucesos
$$
             V_K(p)<\alpha-\epsilon,\qquad K<p\le D,
$$
dependen de coordenadas independientes. La suma de sus probabilidades condicionales tiene esperanza $O_\epsilon(1)$ por (5) para $J=1$, ya que $\Delta_K(p)=V_K(p)-V_K(1)$. En una proporción al menos $1/2$ de las asignaciones iniciales esa suma es acotada. Cada cantidad está entre cero y $2/\Pi(K)$ y tiene media condicional $V_K(1)\ge\alpha-\epsilon/2$. La probabilidad condicional de superar o alcanzar $\alpha-\epsilon$ es al menos $\epsilon\Pi(K)/4$. Separando probabilidades de fallo mayores o menores que $1/2$ como en §8, la probabilidad de éxito simultáneo es al menos una potencia inversa de $\log(2K)$ por una constante positiva. Entonces (8) para $d=1$ y los primos, que solo usa (5), permite volver a $Y$. Así se prueba el criterio de un solo primo sin (7) ni las elecciones de §§6–7.

### 11.2. Intervalos genuinos con excepciones artificialmente introducidas

Supongamos que en una sucesión se cumple (14) con $\lambda>0$. Para cada $M$ tomemos una lista $\mathcal B$ de primos hasta $D$ con
$$
               \sum_{p\in\mathcal B}1/p=o(1/\log^2 M).
$$
Podemos conservar (14) cambiando el intervalo de modo que **todos** esos primos den $b_{z'}(p)=0$. En particular sirve cualquier primo de $(D/2,D]$ y hasta cualquier selección de $\lfloor D/(\log M)^3\rfloor$ primos de esa franja, que existen para $M$ grande por el teorema de los números primos.

En efecto, para cada sitio $x$ con $p\mid z+x$ para algún $p\in\mathcal B$ elegimos un primo distinto $q_x$ entre $M/2$ y $M$, extremo inferior excluido. Hay a lo sumo $2M\sum_{p\in\mathcal B}1/p=o(M/\log^2 M)$ sitios, de modo que sobran primos. Fijamos $z'\equiv-x\bmod q_x$ y conservamos $z$ en todas las demás coordenadas hasta las potencias necesarias en §2. El teorema chino de los restos da $z'\ge0$. Se mantiene la lista de sitios divisibles por los primos de $\mathcal B$, pero cada uno tiene un factor adicional $q_x$ incluso después de dividir por su primo prescrito. Esto da los ceros.

Para todos los $d$ del soporte de $\nu_M$ se tiene $d<M/2$ para $M$ suficientemente grande. Se puede perder un sitio del grupo $d$ solo si queda en una de las clases nuevas. Cada clase nueva toca a lo sumo dos sitios. Contando únicamente pérdidas de los grupos originales, por disyunción de esos grupos se pierden en total $o(M/\log^2 M)$ sitios. Por otra parte
$$
                 \sup_{d:\nu_M(d)>0} d\nu_M(d)\ll\log M .
$$
Se deduce $\sum_d\nu_M(d)(b_z(d)-b_{z'}(d))_+=o(1)$. La función $b\mapsto(\lambda-b)_+^2$ en $b\ge0$ es decreciente y $2\lambda$-Lipschitz. Por tanto (14) se conserva.

Hay ejemplos incondicionales para todo $0<\lambda<e^{-\gamma_{\rm E}}$, porque $S(a)\ge a$ al elegir todas las clases uniformemente, de modo que sirve la construcción de §2. La modificación anterior se aplica a cualquier nivel para el que existan intervalos que cumplan (14). Esta operación distingue las propiedades **en el mismo intervalo**. No prueba una desigualdad estricta entre sus valores extremos al optimizar sobre todos los intervalos.

## 12. Reproducción y alcance

En la raíz del proyecto, ejecutar en modo ordinario y repetir con `python3 -O`.

```bash
python3 research/packets/cocientes_sin_excepciones/verificar.py
python3 research/packets/cocientes_sin_excepciones/verificar.py --self-test
```

La primera llamada debe terminar con código 0 y la segunda con 10 tras detectar las doce perturbaciones. El control racional comprueba la expansión en sumas de Ramanujan en 2280 entradas, 30 pruebas de Parseval, 238 medias condicionales, las desigualdades maximales en 708 casos base, la parada en árboles y un ejemplo ponderado del lema local. Comprueba los cortes racionales de §10 y dos modificaciones de §11.2 con rangos reducidos de prueba. En la primera se cambian siete clases y se pierden cuatro sitios de los grupos de índice menor que la mitad de la longitud. En la segunda se cambian quince y se pierden nueve. Son pruebas finitas de los pasos indicados. La demostración asintótica es la de §§2–11. No hay un resultado de Lean nuevo en este paquete.

Se han repetido los mismos dos modos y las opciones de falsación para los verificadores de B-356, B-366, B-367, B-368 y el control independiente de B-368. Fuentes locales consultadas, con SHA-256 en la rama de partida del lote 289.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
7b21165a98a6b1837def264e2daa8b265a17adf5c96e69f0d70d5ac216ec3f5f  research/packets/cocientes_simultaneos/alcance.md
99c4d2b209f6000e6b7974cb5d32ed64882d04234b594903712254c1585df2d0  research/packets/cocientes_simultaneos/informe.md
a1e386f278ca845237a1c317fe8a79e6974448d9206cdaad8695e84e1fb36052  research/reviews/lectura_cocientes368/informe.md
d5aee19452b6f84ab06650268ccf6cb45cbb627d293ffb17931a139c47db7d9a  research/packets/cola_logaritmica/alcance.md
77cfa1636031b49c120a0b6b36430dc046ab986db8b065874f670939823527fc  research/packets/cola_logaritmica/informe.md
8b1004efa1e5018c8d96f5d26928978358e20dc3f75e95ef5d95bf520177a8e3  research/packets/primos_cofactores/alcance.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
```
