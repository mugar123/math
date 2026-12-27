# B-215 · Prueba revisada por el orquestador y ley para todo tamaño del mensaje

26 de diciembre de 2026. Argumento conjunto con el productor Opus de [la primera versión](informe.md). **Esta versión sustituye a la primera para el examen matemático.** Conservo aquella para que queden claros tanto los intentos como las correcciones. El contraste independiente debe juzgar este texto completo.

## 1. Modelo y resultado

Para $0<u<1$ fijo, $L=\log n$, $\ell=\log L$, tomamos los primos $P=(n^u,n/L]$ y $Q=(n/L,n]$. Todas las etiquetas de $P$ se eligen de modo independiente y uniforme y se congelan. Cada palabra $\sigma$ da una clase por cada $q\in Q$. Se cuenta el valor $V(\sigma)$, número de sitios de $[1,n]$ en la unión de esas clases que no están ya cubiertos por $P$. Fijamos antes del sorteo un conjunto de hasta $2^b$ palabras. Después del sorteo se puede elegir la mejor. Los bits $b=b_n\ge0$ son enteros, sin limitación de cálculo. Usamos logaritmos naturales salvo indicación.

Para $0<c\le1$ y $0<w\le1$ sea $r(c,w)=1$ si $c\log(1/w)\le1$. En otro caso es la única raíz $r\in(w,1)$ de
$$
 D(r\Vert w)=r\log(r/w)+(1-r)\log((1-r)/(1-w))=1/c.
$$
Usamos continuidad en los extremos. La raíz existe por monotonía estricta en ese intervalo. Si $w$ está separado de cero, $r$ es continua en ambos argumentos, incluso en la transición, y vale uno en un entorno uniforme de $c=0$. Definimos
$$
 J(w)=\int_0^1(1-r(c,w))\,dc/c,\quad
 d=\min\{1,\max\{u,\log(\max(1,b))/L\}\},\qquad S=n/L.
$$

**Teorema.** El máximo esperado óptimo con $b$ bits es
$$
  \left[d\{\ell+\gamma-J(u/d)\}+o(1)\right]S.                             \tag{1}
$$
La misma fórmula sirve con alta probabilidad en el sentido siguiente. La cota superior vale para cualquier sucesión de libros predeterminados y la inferior para una sucesión explícitamente especificada, admitiendo empates resueltos por orden léxico. El error y la probabilidad de fallo se pueden elegir uniformes en el tamaño y el libro. No se toma un suceso común a todos los libros. $\gamma$ es la constante de Euler. El resultado con acceso a todas las etiquetas se obtiene tomando $d=1$.

En particular para $b=\lfloor n^{1-a/\ell}\rfloor$, $a>0$ fijo, se pierden $(a+o(1))S$ frente al óptimo del mismo prefijo congelado. En el régimen $d$ fijo entre $u$ y $1$ hay que conservar $J(u/d)$ en (1). Para $b=0$ la fórmula da $u(\ell+\gamma+o(1))S$.

## 2. Un prefijo parcial y una o dos filas

Permitimos revelar cualquier conjunto fijo $R\subseteq P$. Escribo $w=\prod_{p\in R}(1-1/p)\ge u/2$ para $n$ grande, por Mertens. Los sitios libres se refieren por ahora solo a $R$. Sea $B_R$ el máximo de la unión nueva con acceso a todas esas etiquetas. Probaré uniformemente
$$
 E B_R=(\ell+\gamma-J(w)+o(1)) S.                                      \tag{2}
$$

En un conjunto de hasta $2(L+1)$ sitios distintos, cualquier suceso creciente en los indicadores de estar libre tiene probabilidad igual a la del modelo de sitios independientes de parámetro $w$, multiplicada por $1+O_u(L^3n^{-u})$. Para probarlo, sean $k$ los sitios. Cada diferencia no nula tiene a lo sumo $1/u$ divisores primos mayores que $n^u$. Para los $O_u(k^2)$ primos excepcionales, condicionando todos los demás, tanto el proceso real como el independiente tienen probabilidad de dejar intactos todos los sitios al menos $1-k/p$. El valor del indicador en ausencia de impactos es máximo. Si es cero, las dos medias son cero. En otro caso ambas están entre $1-k/p$ y uno. La comparación relativa por sustitución cuesta $1+O(k/p)$.

En un primo restante las dos leyes dan respectivamente $1-k/p$ y $(1-1/p)^k$ a ningún impacto, y $1/p$ y $(1-1/p)^{k-1}/p$ a cada impacto sencillo. El resto de la ley independiente cuesta $\le\binom{k}{2}/p^2$. Así la variación total es $O(k^2/p^2)$ y el mismo argumento del máximo la convierte en error relativo de ese orden. Las sustituciones se multiplican tras descondicionar. Usar $\sum_{m>n^u}m^{-2}\ll n^{-u}$ prueba la afirmación, incluso para sucesos muy raros.

Para filas de un mismo primo, dos clases distintas son disjuntas. Para dos primos de $Q$ diferentes, dos filas se cortan como máximo en un sitio pues su producto supera a $n$. Si lo comparten, en el modelo independiente la probabilidad conjunta de dos umbrales crecientes es a lo sumo $1/w$ veces el producto. En efecto condicionar a que ese sitio esté libre maximiza la probabilidad del segundo umbral, aumentándola a lo sumo por ese factor. Condicionados al indicador común, los otros sitios son independientes. Estos dos resultados se transfieren por la comparación anterior.

## 3. Longitudes y redondeo

Escribo $m=\lfloor n/q\rfloor$, $M=\lceil n/q\rceil$, $s_q=n-mq$. La siguiente identidad descuenta los divisores de $n$ en $Q$, a lo sumo uno para $n$ grande.
$$
 \sum_{q\in Q}M
 =\sum_{1\le j<L}\big(\pi(n/j)-\pi(n/L)\big)+|Q|-\#\{q\in Q:q\mid n\}
 =(\ell+\gamma+o(1))S.                                                 \tag{3}
$$
Para la última igualdad, por el teorema de los números primos con resto clásico,
$\pi(n/j)=S/j\,(1+O((1+\ell)/L))$ uniformemente para $1\le j\le L$. El coste agregado del error es $o(S)$. Los dos términos de orden $S$ fuera de la suma armónica se cancelan.

**Se descartan** los primos con $s_q<\tau q$, donde $\tau=L^{-1/4}$. Para $m$ fijo los descartes están en $(n/(m+\tau),n/m]$. El mismo teorema en ambos extremos, con resto $O_A(x/\log^A x)$ respecto de la integral logarítmica y $A=6$, da como máximo
$$
 O\left(\frac{\tau S}{m^2}+\frac{n}{m L^6}\right)
$$
primos. Multiplicando por $m+1$ y sumando hasta $L$, su coste total es $O(\tau S(1+\ell)+n/L^5)=o(S)$. Para cada primo retenido hay $s_q\ge\tau q$ filas largas de longitud $M=m+1$.

Para $c_q=m/L\in(0,1)$,
$$
 \sum_{q\in Q}M\{1-r(c_q,w)\}=(J(w)+o(1))S.                              \tag{4}
$$
Solo importan los $m\ge c_0L$ para $c_0>0$ fijo suficientemente pequeño. El último intervalo de $q$, posiblemente truncado al extremo $n/L$, cuesta $O(S/L)$ después de ponderar por $M$. En los demás intervalos $(n/(m+1),n/m]$ el conteo es $(1+o(1))S/(m(m+1))$ uniformemente por el mismo resto. Puede sustituirse $M$ por $m+1$ a coste $O(1)$ por el posible divisor. Queda una suma de Riemann uniforme por continuidad en el compacto. En particular no se aplica el teorema de los números primos a intervalos arbitrariamente pequeños.

## 4. Umbrales de éxito y elección conjunta

Sea $A_q$ el máximo número de sitios libres de una fila. Para $m<c_0 L$, escojo $c_0$ fijo en $(0,1)$ con $c_0\log(2/u)<1$. Se pide que una fila larga esté enteramente libre. Su probabilidad binomial $p_q=w^M$ satisface $s_q p_q\ge n^\beta$ para algún $\beta>0$ fijo en todos los primos retenidos. Aquí $r=1$.

Para $m\ge c_0 L$ fijo primero un margen $0<\epsilon<1$. Como umbral inferior tomo $k=\lceil M(r(c_q,w)-\epsilon)\rceil$, con mínimo cero. La probabilidad binomial $p_q$ de alcanzarlo cumple también $s_qp_q\ge n^{\beta_\epsilon}$, $\beta_\epsilon>0$. En detalle, si $k\le Mw$ la cola incluye una moda, con masa $\ge1/(M+1)$. Si $k>Mw$, la cota de un tipo binomial da al menos $\exp(-MD(k/M\Vert w))/(M+1)$, por evaluar la masa del mismo tipo en su propio parámetro. Aquí $w$ está separado de uno, y en el compacto donde $w\le r-\epsilon/2$ el máximo de $cD(r-\epsilon/2\Vert w)$ es estrictamente menor que uno. Eso prueba la potencia uniforme, usando $M/L=c_q+O(1/L)$. Análogamente, en el compacto donde $r+\epsilon\le1$ el mínimo de $cD(r+\epsilon\Vert w)$ es estrictamente mayor que uno, si el compacto no es vacío. Por Chernoff, la comparación de §2, dominación de las filas cortas por las largas en el modelo binomial y unión sobre las $q$ filas, $A_q\le M(r+\epsilon)$ salvo probabilidad $O(n^{-\beta'_\epsilon})$ para algún $\beta'_\epsilon>0$. La esperanza del posible exceso sobre ese tope es a lo sumo $O(Mn^{-\beta'_\epsilon})$. Para las filas pequeñas basta $A_q\le M$. Por (3), (4) y $\sum_{m\ge c_0L}M=O_{c_0}(S)$, con suma sobre los primos, esto prueba la dirección superior de (2) al hacer $\epsilon\downarrow0$.

Sea $N_q$ el número de filas largas exitosas, $\mu_q=E N_q=(1+O_u(L^3n^{-u}))s_qp_q$. La comparación para dos filas disjuntas da
$$
 \Pr(N_q<\mu_q/2)\le4\,\operatorname{Var}(N_q)/\mu_q^2
       \ll 1/\mu_q+L^3 n^{-u}.
$$
Se pierde en esperanza $o(S)$ en total al omitir también esos primos, pues la probabilidad es una potencia negativa para cada $\epsilon$ fijo y rige (3). No se exige éxito simultáneo. Entre las clases exitosas de cada primo restante elijo una uniformemente, de modo independiente dadas las etiquetas reveladas. Para medir solo la contribución garantizada, a los primos omitidos les atribuyo la fila vacía. Luego puedo imponerles cualquier clase, pues la unión solo crece.

Para un sitio $x$ y dos primos retenidos $q,q'$ distintos la probabilidad de que ambas filas contadas lo contengan, tras promediar también las etiquetas, es a lo sumo
$$
 \frac{4\,\Pr(\text{ambas filas de }x\text{ largas y exitosas})}
      {\mu_q\mu_{q'}}
 \ll_u\frac{p_qp_{q'}}{s_qs_{q'}p_qp_{q'}}
 \le\frac{C_u}{\tau^2 q q'} .                                         \tag{5}
$$
La primera desigualdad usa la restricción $N_q\ge\mu_q/2$ solo para el denominador y después olvida la restricción. No hay un supuesto de concentración condicional. Por §2 se puede compartir un punto. Los cruces esperados cuestan a lo sumo
$$
 O_u\left(n\tau^{-2}\Big(\sum_Q 1/q\Big)^2\right)
   =O_u(n\ell^2/L^{3/2})=o(S).
$$
Restar todos los cruces de parejas da una cota inferior para la unión de los sitios libres elegidos. El coste del margen es $O_{c_0}(\epsilon S)$ y el de ambos descartes es $o_\epsilon(S)$. Eso completa (2).

## 5. Libros de palabras

Cambiar una etiqueta $p$ modifica el conjunto libre en a lo sumo $2\lceil n/p\rceil$ sitios. Esa cota de diferencias vale para una palabra, para un máximo sobre cualquier familia fija y para $B_R$. Sobre primos $p>y\ge2$ la suma de los cuadrados es $O(n^2/y)$ incluso sumando sobre enteros hasta $n$. Así, por la desigualdad de diferencias acotadas, la desviación $S/L$ de $B_R$ tiene probabilidad a lo sumo $2\exp(-c n^u/L^4)$ uniformemente. Se puede aplicar también condicionando al prefijo revelado para palabras medibles con respecto a este. No se supone independencia entre sitios después de los borrados.

Tomemos $R(y)=\{p\in P:p\le y\}$ y $v(y)=\prod_{p\in P\setminus R(y)}(1-1/p)$. Para las dos elecciones de $y$ de abajo,
$$
  v(y)=d+O_u(\ell/L),\qquad
  w(y)=\prod_{p\in R(y)}(1-1/p)=u/d+O_u(\ell/L).                          \tag{6}
$$
En efecto, se trunca $y$ a $[n^u,n/L]$ y se aplica Mertens entre los extremos correspondientes. Su logaritmo normalizado por $L$ difiere de $d$ en $O((1+\ell)/L)$. Los errores de (6) multiplicados por $\ell$ son $o(1)$ y basta la continuidad uniforme para el término $J$.

**Construcción.** Con $y_-=\max(1,b)/L^6$ se permite transmitir todas las etiquetas de $R(y_-)$. Si el conjunto no es vacío $b$ tiende a infinito y se requieren como máximo $\lceil y_-\log_2 n\rceil\le b$ bits para enumerar los vectores, usando que su número es a lo sumo $n^{y_-}$. Si es vacío basta una palabra. Para cada vector almacenar de antemano una asignación que maximice $B_{R(y_-)}$ con ese vector. Su valor real esperado condicionado al vector es $v(y_-)B_{R(y_-)}$. Por (2) y (6) su esperanza da (1) como cota inferior, y la concentración para el prefijo y para las etiquetas ocultas da la versión de alta probabilidad. El mejor mensaje puede obtener al menos ese valor.

**Cota superior.** Con $y_+=\max(1,b)L^6$, revelo gratis $R(y_+)$. El valor esperado condicional de cualquier palabra prefijada es a lo sumo $v(y_+)B_{R(y_+)}$. Cuando quedan primos ocultos, la probabilidad condicional de superar esta cota en $S/L$ para alguna palabra del libro es a lo sumo
$$
  2\exp(b\log 2-c\,y_+/L^4)=o(1/L^2).
$$
Si no quedan primos ocultos, la cota sin error vale directamente. Uso (2), (6) y la concentración del máximo revelado. El fallo es despreciable también en esperanza ya que $V\le n$. Se obtiene (1), con las uniformidades declaradas.

## 6. Correcciones, alcance y controles

* En la [primera versión](informe.md) se retiran los pasos 1–6 del teorema 1 como justificación autónoma. $M$ puede superar $L$. Se mantiene $c=m/L$. Las potencias de fallo del segundo momento tienen que incluir el coste de sustituir dos filas. El déficit de las filas pequeñas es $o(S)$ en total. El fallo de la unión superior es $O(n^{-\beta'_\epsilon})$ en vez de $n^{-1}$.
* La preocupación del productor sobre la probabilidad condicional del paso 5 era fundada. Acotar cada probabilidad por $O(1/q)$ sin corregir la escasez de filas largas no está justificado. Los descartes de §3 y la pérdida explícita $\tau^{-2}$ de (5) lo resuelven sin usar esa estimación. La elección uniforme es una construcción suficiente. No se afirma que toda regla determinista fracase.
* Se retira la frase sobre $\delta$ fijo al final del teorema 2 original y la comparación entre $b$ y $\pi(n/L)$ en su intento de refutación. Para $a>0$ fijo, $b=\lfloor n^{1-a/\ell}\rfloor=o(n/L^2)$. Para $d$ fijo la corrección apropiada está en (1). Un libro no puede elegirse después de conocer las etiquetas. De poder hacerlo, una sola palabra bastaría.
* El [control finito](verificar.py) contrasta identidades de conteo, esperanzas condicionadas y optimización de mensajes con recuentos directos. No comprueba un límite. La prueba es escrita. Solo cubre un prefijo **uniforme independiente y congelado**. Quedan fuera los prefijos arbitrarios u optimizados, la reducción de la cota $1/e$ y la elección simultánea del #688. La siguiente prueba natural es estudiar si el paso de $n/L$ a $n/L^2$ en la frontera conserva una fórmula explícita.
