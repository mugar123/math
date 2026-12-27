# B-325 · Hasta dónde pueden concordar las ramas de una cobertura

Codex, producción `consistencia_local`, lote 210, 27 de diciembre de 2026 UTC. Prueba escrita de autor. La [ficha](../../../docs/research/priority-state.json) pregunta por el efecto de exigir un responsable por sitio y consistencia de todas las ramas. Las variables de la construcción corresponden a **las clases de los primos en el intervalo real del problema 688**.

## 1. Resultado

Escribo $L=\log n$, $\rho=3/e-1$. Para cualquier constante
$$
 0<\alpha<\rho/2=0{,}05181916\ldots,\qquad
 k=\left\lfloor\alpha L/\log L\right\rfloor,\qquad
 c_n=1/e-20/L,                                                       \tag{1}
$$
y para todo $n$ suficientemente grande, pruebo las siguientes afirmaciones.

* **Hay marginales compatibles de anchura $k$** para cubrir $[1,n]$ con una clase por primo $n^{c_n}<p\le n$, incluyendo la adjudicación a un único responsable. Admiten todas las restricciones mixtas de clases y responsables de §2. Cualquier observación local compatible tiene masa estrictamente positiva. Incluso se pueden añadir, por separado en cada sitio, leyes auténticas sobre **todos** sus primos incidentes y su responsable. Estas leyes concuerdan exactamente con las proyecciones observables en anchura $k$ (§6).
* Si se exige además $\sum_xY(x,p)\ge1$ para cada primo, también en las ramas, se obtiene la versión de §5 con $c'_n=1/e-(\log L)/L$ y dos observaciones reservadas para comprobar la desigualdad. En esa versión una cola de primos tiene clases y responsables determinados.
* **Un momento positivo global de grado cuatro distingue al primer testigo.** En dos bandas bajo la raíz, el exceso normalizado $\omega$ y la energía $V$ de las parejas satisfacen una desigualdad explícita en (21) para toda cobertura y también para los marginales con esa positividad. Si $\omega\to0$, exige $V\gg1/\omega^2$. En los marginales del primer punto se tiene $V=o(1)$, aun con las leyes enteras de cada sitio. El §7.2 da un cuadrado negativo explícito para cada fila de la primera banda. En el caso de clases enteras, incluso con huecos, (25) aísla un sumatorio con cuatro etiquetas distintas, dos sitios distintos y grados recortados. Una cota superior constante allí daría un margen fijo.

Por tanto, el sistema lineal de §2 no puede certificar una mejora fija de $1/e$ en las anchuras de (1). Esto vale también en cualquier corte fijo inferior, añadiendo los primos extra con clases arbitrarias y sin adjudicarles sitios. Para la variante que exige usar cada primo se aplica directamente §5. Queda abierta la cota superior de (25). **No se ha probado una mejora de $1/e$ ni una cobertura entera asintótica.**

El ensayo inicial fue conservar clases independientes y completar las variables de responsable. Falla ya en anchura cuatro. La prueba siguiente modifica la probabilidad de las coincidencias triples y restaura exactamente las dos familias de sumas marginales. Una falsación relevante sería perder positividad en una observación compatible muy rara, cambiar una proyección al corregir otra o tratar dos usos del mismo primo como sucesos independientes. El criterio de cierre ha sido construir la familia completa con holgura tendente a cero o demostrar una pérdida fija.

## 2. Qué se impone

Sean $I\subseteq[1,n]\cap\mathbb Z$ no vacío y $\mathcal P$ un conjunto de primos de $[P,n]$, con $P>1$ real. Una variable $a_p$ elige un resto y una variable $b_x$ elige un primo. Sean $X(p,a)=1_{a_p=a}$, $Y(x,p)=1_{b_x=p}$, $I_p(x)=X(p,x\bmod p)$ y $U(x,p)=I_p(x)-Y(x,p)$. Se piden las leyes en todos los conjuntos de variables
$$
 A\subseteq\mathcal P,\quad T\subseteq I,\quad |A|+|T|\le k.
$$
Escribo $\mu_{A,T}(a,b)$ para la masa de una observación. Debe ser no negativa, con $\mu_{\varnothing,\varnothing}=1$. Se exige la igualdad exacta al sumar sobre cualquier variable y retirarla, en las dos direcciones de consulta, primos y sitios. El soporte exige que todo $b_x=p$ fije el resto $x\bmod p$. Si dos sitios asignan el mismo primo, deben coincidir en este resto aunque $p\notin A$. Llamo compatible a la observación que cumple estas reglas.

Se obtienen las ecuaciones
$$
 \sum_a X(p,a)=1,\qquad \sum_pY(x,p)=1,\qquad
 Y(x,p)\le I_p(x),\qquad U(x,p)\in\{0,1\}.
$$
También se obtienen las igualdades de uso por clase y por primo. Por ejemplo para $C_{p,a}=\{x\in I:x\bmod p=a\}$,
$$
 \sum_{x\in C_{p,a}}(Y(x,p)+U(x,p))=|C_{p,a}|X(p,a).               \tag{2}
$$
Cada igualdad se conserva tras multiplicar por observaciones y sumar mientras quepan los términos. Para la desigualdad bastan dos plazas libres. Un producto de indicadores y complementos se desarrolla en una suma de celdas disjuntas de sus variables categóricas. Se cubren así las restricciones de Sherali–Adams de la formulación binaria $X,Y$ con hasta $k-2$ factores de condicionamiento. Esta convención evita ambigüedades sobre el número de la ronda. Si se incorporan $U$ como variables consultables, cada consulta cuesta a lo sumo dos plazas por sustitución. No se presupone una distribución simultánea sobre todas las variables.

**Relación con los certificados de precios.** Condicionado en cualquier rama positiva de hasta $k-2$ observaciones, cada primo libre conserva una distribución de probabilidad. En un sitio que no cubren las clases fijadas, los responsables suman uno entre los libres y sus probabilidades están acotadas por las de sus clases. Al multiplicar por precios no negativos y sumar, el peso de los sitios libres queda a lo sumo en la suma de los mayores precios por primo. También vale en cualquier ventana, extendiendo sus precios por cero. Es el paso de [B-309, (3)](../ramas_cortas/informe.md), [B-312, §§3 y 5](../arbol_grande/informe.md), [B-313, §§3–4](../once_trece/informe.md) y [B-315, §2](../intermedio_siete/informe.md). Aquí todas las ramas proceden de una sola familia coherente, incluso al cambiar el orden y las variables de la consulta. La afirmación no limita un algoritmo que utilice desigualdades adicionales.

**Fallo de la productoria.** En un sitio sea $d=\sum_p I_p(x)$ y $(z)_j=z(z-1)\cdots(z-j+1)$. Denoto por $\langle\cdot\rangle$ la evaluación lineal por los marginales. Sea $B_j$ la suma, sobre $p$, de $\langle Y(x,p)(\sum_{q\ne p}I_q(x))_j\rangle$. Es no negativa por expansión en etiquetas distintas. Separar las tuplas que contienen al responsable da
$$
 B_0=1,\qquad \langle(d)_j\rangle=B_j+jB_{j-1}.
$$
Se usan $j+1$ plazas. Con clases independientes uniformes, $\lambda=\sum_p1/p\to1$ y $P\to\infty$, los tres primeros momentos factoriales tienden a uno. Resultaría $B_3\to-2$. Esta obstrucción usa la coherencia de las adjudicaciones.

## 3. Una familia casi coherente

Supongo $k\ge2$, $n<P^3$ y $1<\lambda\le2$. Defino
$$
 D=\frac{\lambda^2}{\lambda-1},\qquad H=D+8k,\qquad
 \eta=\frac n{P^3}+\frac1P,\qquad
 \epsilon=120 k^2(150H^2)^k\eta .                                  \tag{3}
$$

**Teorema finito.** Si $\epsilon\le1/4$, existen los marginales de §2 y en toda celda compatible tienen error relativo a lo sumo $\epsilon$ respecto a (6). Los marginales de clases solas de una o dos etiquetas son exactamente uniformes en el producto.

### 3.1. El saldo en cada sitio

Hay un único $\theta\in(D/2,D)$ con
$$
 \int_0^1 t e^{\theta(t-1)}\,dt
   =(\theta-1+e^{-\theta})/\theta^2=1/D .
$$
En efecto $D\ge4$, la integral decrece estrictamente y en $D/2$ supera $2/D-4/D^2\ge1/D$. En $D$ es menor que $1/D$. Pongo $\sigma=\theta/\lambda>1$, $h_0=0$, $h_1=1/\lambda$ y $h_j=\int_0^1 t^{j-1}e^{\theta(t-1)}\,dt$ para $j\ge2$. Para $1\le j\le k$ se tiene $1/H\le h_j\le1$, pues $t^\theta\le e^{\theta(t-1)}$. Las dos identidades iniciales y la integral de la derivada de $t^j e^{\theta(t-1)}$ dan
$$
 j h_j+\lambda\sigma^{1_{j\ge2}}h_{j+1}=1
                 \qquad(0\le j<k).                                \tag{4}
$$
Para ensayos racionales con $k\le D/2$ también sirven $\theta=D$, $h_2=1/D$ y la recurrencia (4). Para $j\ge2$ resulta por inducción $(1-k/D)/D\le h_j\le 1/D$ y el extremo inferior es al menos $1/H$. En §6 uso la elección integral.

### 3.2. Contar dependencias en lugar de todas las ternas

En una celda compatible sea $B=\operatorname{im} b$, $R=A\cup B$. Se conocen las clases de $R$, incluidas las forzadas. Denoto por $S_y\subseteq R$ las que aciertan en $y\in I$ y por $d_y$ su número. En $\mathbb Q^R$ tomo
$$
 K_y=\left\{v:\operatorname{supp}v\subseteq S_y,\quad
           \sum v_p=\sum p v_p=0\right\},\qquad
 r=\dim\sum_{y\in I}K_y .                                           \tag{5}
$$
Vale $\dim K_y=(d_y-2)_+$. Al añadir una clase de un primo nuevo que no toca ningún sitio de grado previo al menos dos, el rango se conserva. Si toca exactamente uno, aumenta en uno. En efecto el espacio viejo tiene la nueva coordenada nula. El espacio ampliado del único sitio afectado corta ese hiperplano exactamente en su espacio anterior y gana una dimensión. Si se tocan varios de esos sitios, no uso esta regla. Basta $r\le |R|$. Contar todas las ternas daría ya un incremento erróneo al añadir una cuarta etiqueta en un solo centro.

La masa provisional es cero en las celdas incompatibles. En las demás es
$$
 q_{A,T}(a,b)=
     \left(\prod_{p\in R}\frac1p\right)\sigma^r
                 \prod_{x\in T}h_{d_x}.                             \tag{6}
$$
Consultar explícitamente una clase forzada por $b$ no cambia la masa. Dos etiquetas distintas aún tienen la ley producto. En particular el modelo respeta las intersecciones aritméticas en toda la longitud de las filas.

### 3.3. Errores uniformes

Para toda celda, incluso incompatible, uso el peso y la norma
$$
 W_{A,T}(b)=\frac{H^{|A|} k^{-j}}{\prod_{p\in R}p},\qquad
 j=|A|+|T|-|R|,\qquad \|f\|=\max |f|/W.                            \tag{7}
$$
Cada repetición de una etiqueta ya contada en $R$ incrementa $j$. Por (6) en el soporte
$$
 H^{-k}\le q/W\le H^k.
$$
Denoto por $\partial_i$ la suma sobre los valores de la variable $i$ y por $\Delta_i f$ la masa de la cara sin $i$ menos esa suma en la tabla con $i$. En las normas de la cara de llegada,
$$
 \|\Delta_i q\|\le e_0:=10 k^2\eta H^k .                            \tag{8}
$$

Para una clase nueva $p\notin R$ el cociente sería $1/p$ si no se tocara ningún sitio de $T$ o de grado al menos dos. Hay a lo sumo
$$
 N=k+\binom k2(n/P^2+1)
$$
sitios que comprobar, por el resto chino. Entre los $p$ restos a lo sumo $N$ son excepcionales. En cada uno, la masa nueva dividida por el peso viejo es a lo sumo $H^k/p$ directamente por (6), ya que $|R|+1+j\le k$. La masa prevista tiene la misma cota. Si $p\in B$, la suma es exacta.

Al añadir un responsable en $x\notin T$, los $d=d_x$ primos incidentes de $R$ dan exactamente $d h_d q$ en total. Para $p\notin R$ se añade la clase de $x$. El valor previsto es $\sigma^{1_{d\ge2}}h_{d+1}q/p$. Es exacto si no toca otro de los sitios señalados. Si $y\ne x$ es uno de ellos, a lo sumo dos primos permitidos dividen $x-y$ ya que $P^3>n$. El peso $\sum 1/p$ de excepciones es a lo sumo $2N/P$. Tanto el valor real como el previsto están acotados por $H^k W/p$, por (6) y (4). Al aplicar (4) se paga además el peso de los primos de $R$ excluidos de la suma libre, a lo sumo $k/P$. Esto prueba (8), también en las caras incompatibles, cuyas extensiones tienen masa cero. El control es anterior a cualquier división por la probabilidad de una rama.

## 4. Reparar las dos familias de ecuaciones

Uso tablas reales con signo hasta terminar la reparación. En las operaciones sobre una lista de sitios $T$ están siempre disponibles todas las $A$ con $|A|\le k-|T|$. Si se añade un sitio se restringe la entrada al nuevo límite antes de operar. Todas las fórmulas que no suman una variable consultan solo la misma $A$ o subconjuntos, así que conmutan con esta restricción.

### 4.1. Soporte y clases

Sea $F$ la operación siguiente. En las celdas incompatibles pone cero. En las compatibles toma el valor con las observaciones de clases de $A\cap B$ suprimidas y con el mismo $b$. Entonces $F^2=F$, $\|F\|\le1$ porque suprimir una observación redundante de clase multiplica $W$ por $k/H$, y $Fq=q$. La operación conserva la consistencia en clases de cualquier familia que ya la tenga. Para sumar en un primo impuesto por $b$ solo hay un resto posible, y en los demás la supresión conmuta con la suma.

Fijados $T,b$ compatibles entre sí, empiezo por las $A$ disjuntas de $B$. Para cada primo $p\notin B$, en toda tabla que lo consulte añado a cada uno de sus restos el defecto de la cara dividido por $p$. Se consigue la igualdad al sumar sobre $p$. Las igualdades en otros primos se conservan, porque la extensión uniforme y la suma en una variable distinta conmutan. El operador tiene norma a lo sumo $1+(1+H)/H\le3$ en (7), ya que el peso del hijo es $H/p$ veces el del padre. Una salida de $a$ clases solo usa los $a$ operadores de ese conjunto, pues ninguna corrección introduce consultas nuevas en su entrada. Al restar el producto de operadores a la identidad por telescopado, (8) acota el cambio por $k3^{k-1}e_0/H$. Extiendo a las demás celdas con $F$. Obtengo una familia $M$ coherente en clases con
$$
 FM=M,\qquad \|M-q\|\le3^k e_0.                                    \tag{9}
$$
La masa vacía sigue siendo uno y las clases solas hasta dos primos conservan su ley, que ya sumaba bien.

### 4.2. Una extensión que conserva la suma y la coherencia en clases

Añado el sitio $x$ a una tabla $f$ que no lo consulta. Pongo $\pi_p=1/(\lambda p)$ y defino la sustitución
$$
 (R_{x,p}f)_{A,T}(a,b)=
 \begin{cases}
 f_{A,T}(a,b)&p\notin A,\\
 1_{a_p=x\bmod p} f_{A\setminus\{p\},T}(a|_{A\setminus\{p\}},b)&p\in A .
 \end{cases}
$$
Escribo $L_x f$ para la tabla ampliada cuya entrada $b_x=p$ es $\pi_p R_{x,p}f$. Su suma es
$$
 U_x=\partial_x L_x=\sum_p\pi_p R_{x,p},\qquad
 J_x=L_x U_x^{-1},\qquad \partial_x J_x=1 .                        \tag{10}
$$
Aquí $U_x$ es un operador, distinto del indicador de (2). La inversa es indispensable. Si la cara ya consulta $p$, imponer la clase de $x$ modifica esa cara. Los operadores de (10) preservan la consistencia en clases. Para $R_{x,p}$ esto se ve sumando la clase impuesta o conmutando con la suma de otra. Para la inversa se sigue también de la serie convergente de potencias de $1-U_x$. Todos estos operadores conmutan con la marginalización de cualquier otro responsable, pues las fórmulas no usan los valores de $b$.

Compruebo las normas. De (3) y $\epsilon\le1/4$ se deduce $P\ge96 k 50^k$, en particular $P\ge8k$. Si $p\in A$, la razón de pesos al retirar su clase es $p/H$ cuando $p\notin B$ y $k/H$ cuando $p\in B$. Por tanto
$$
 \|U_x-1\|\le k/P+k/H\le1/4,\qquad
 \|U_x^{-1}\|\le2,\qquad \|L_x\|\le1,\qquad \|J_x\|\le2 .           \tag{11}
$$
Para $L_x$, un primo nuevo multiplica el peso por $1/p$ y uno ya usado lo multiplica por $1/k$. En el segundo caso con $p\in A\setminus B$ el coste es a lo sumo $k/H$. Para $p\in B$ el coste es a lo sumo $k/P$, esté o no en $A$. También $\|\partial_x\|\le\lambda+|R|/k\le3$ por esas dos razones de pesos.

### 4.3. Repeticiones y corrección simultánea

En las fórmulas con $F$ se usa el soporte del dominio correspondiente, antes o después de añadir $x$. Para $p\notin B$, $R_{x,p}$ conmuta con la supresión de las clases de $B$ y el nuevo valor de $L_x$ ya impone la clase de $p$. Las únicas diferencias entre $F L_x$ y $L_x F$ están en $p\in B$. Para tales $p$ acabamos de obtener la cota $k/P$ y la supresión no crece en norma. Del mismo modo en $F U_x-U_x F$ solo cuentan $p\in B$, cada uno con peso $\pi_p$ y sustitución de norma a lo sumo uno en esas entradas. Por ello
$$
 \|F L_x-L_x F\|\le2k/P,\quad
 \|F U_x-U_x F\|\le2k/P,\quad
 \|F J_x-J_x F\|\le12k/P.                                          \tag{12}
$$
La última usa $[F,U_x^{-1}]=-U_x^{-1}[F,U_x]U_x^{-1}$. No estamos prohibiendo que dos sitios elijan al mismo primo. Solo se acota el cambio necesario al respetar sus valores previos.

Para una familia defino
$$
 \|f\|_+=\|f\|+\frac P{12k}\|(1-F)f\| .
$$
Por (11)–(12), $\|J_x f\|_+\le3\|f\|_+$. Para el defecto $\Delta_x$ la norma ordinaria es a lo sumo cuatro. Además $(1-F)\Delta_x F=0$, pues sumar al retirar un responsable conserva todas las implicaciones de los demás. Así $\|\Delta_x f\|_+\le8\|f\|_+$.

En toda tabla con $x\in T$ aplico
$$
 (Q_x f)_T=f_T+J_x(f_{T\setminus\{x\}}-\partial_x f_T) ,
                                                                         \tag{13}
$$
dejando las demás intactas. En (13) el subíndice $T$ agrupa todas las clases y todos los valores de los responsables. Se anula el defecto en $x$. Si otro sitio $y$ sumaba bien, al sumar la corrección sobre $y$ se obtiene exactamente la corrección de la cara sin $y$ por la conmutación de (10). Se mantienen las ecuaciones de clases y $\|Q_x\|_+\le25$.

Sea $G$ el producto de (13) en cualquier orden que visite todos los sitios una vez. Para $FM=M$ y $b(M)=\max_x\|\Delta_x M\|$ se tiene
$$
 \|G M-M\|_+\le50^k b(M).                                          \tag{14}
$$
En efecto, para una salida de índice $T$ se restringe todo el cálculo a sus subconjuntos. Los operadores de sitios ajenos actúan allí por la identidad. Al telescopar $G-1$, cada término empieza por $(Q_x-1)M$ de norma ampliada a lo sumo $3b(M)$, pues $\Delta_x M$ ya respeta el soporte. Le siguen a lo sumo $k-1$ operadores de norma $25$. Basta $3k25^{k-1}\le50^k$.

Ahora $G M$ ya suma bien en todas las direcciones. Repongo el soporte con $M'=FG M$. Se conservan las ecuaciones de clases, y
$$
 \|M'-M\|\le50^k b(M),\qquad
 b(M')\le\frac{48 k}P50^k b(M)\le\tfrac12 b(M).                     \tag{15}
$$
En la segunda desigualdad se aplica $\Delta_x$ al cambio $(F-1)GM=(F-1)(GM-M)$ y se usa (14). Las tablas con $T$ vacío nunca se alteran.

Iterando (15) desde (9) se obtiene un límite $\mu$ en dimensión finita, con las dos familias de sumas exactas y $F\mu=\mu$. El defecto inicial es a lo sumo $e_0+4\cdot3^ke_0\le5\cdot3^ke_0$. Resulta
$$
 \|\mu-q\|\le 11\cdot150^k e_0,\qquad
             |\mu/q-1|\le\epsilon\quad\text{en todo el soporte}.
$$
Se usó $q/W\ge H^{-k}$. Esto prueba la positividad de las masas, incluso al condicionar en coincidencias con muchos primos especificados. El límite de las correcciones solo da leyes locales. No hay un paso de pegado global en esta prueba.

## 5. Parámetros aritméticos y uso de cada primo

Para claridad reconstruyo la estimación de [B-244](../suma_prima/informe.md) y [B-245](../abel_primos/informe.md) que emplearé. Para $1<X\le Z$,
$$
 \left|\sum_{X<p\le Z}\frac1p-\log\frac{\log Z}{\log X}\right|
       \le 6/\log X.                                                 \tag{16}
$$
En efecto $\sum_{p\le t}\log p\le t\log4$ por inducción en enteros. En $2m$ los primos de $(m,2m]$ dividen $\binom{2m}m$, y en $2m+1$ los de $(m+1,2m+1]$ dividen $\binom{2m+1}m\le 4^m$ por los dos términos centrales iguales. Para $m=\lfloor t\rfloor\ge1$ la valoración de $m!$ en $p$ queda entre $m/p-1$ y $m/(p-1)$. Además $\sum_{j=2}^m(\log j)/(j(j-1))\le2$, telescopando $(\log(j-1)+2)/(j-1)-(\log j+2)/j$ y usando $j\log(j/(j-1))\le2$. Con $m(\log(m+1)-1)\le\log(m!)\le m\log m$ por integración y $\log(1+1/m)\le1/m$, queda $|\sum_{p\le t}(\log p)/p-\log t|\le3$. La sumación parcial contra $1/\log t$ da (16), pues los extremos cuestan $3/\log X+3/\log Z$ y la integral del error $3/\log X-3/\log Z$.

En (1), $I=[1,n]\cap\mathbb Z$, $P=n^{c_n}$ y $\mathcal P=(P,n]$ en primos. Entonces $\lambda-1=\Theta(1/L)$, pues $\log(1/c_n)=1+20 e/L+O(L^{-2})$ y el error de (16) es a lo sumo $(6e+o(1))/L$. Así $H=\Theta(L)$ y
$$
 \epsilon=n^{-\rho+2\alpha+o(1)}=o(1).
$$
El mismo cálculo sirve con $k+1$ en lugar de $k$, que usaré para la extensión de §6. El exceso local medio, definido por (2) sumando $U$ y dividiendo por $n$, vale exactamente $\lambda-1$ por la uniformidad de cada clase. Para un corte fijo $1/3<c<1/e$ se puede tomar directamente cualquier $\alpha<(3c-1)/2$ con todas las observaciones compatibles positivas. En particular esto incluye $c=0{,}36$.

### Variante con al menos un sitio adjudicado a cada primo

Exigir que se use cada primo es una condición legítima para buscar una cobertura. Dada una cobertura, adjudicar cada sitio a un incidente. Si queda un primo sin usar, hay otro con al menos dos adjudicaciones, pues hay a lo sumo $n$ primos. Cambiar la clase del primero para asumir una de ellas conserva la cobertura. Se repite.

Para $c'_n$ de §1, a los primos de $(n/(8k),n]$ les asigno, uno por uno, los primeros $r$ sitios, siendo $r$ su número. Sus clases y esas adjudicaciones se fijan. Eventualmente $r\le n/2$ porque son impares. Trabajo en $I=[r+1,n]\cap\mathbb Z$ con los primos de $(n^{c'_n},n/(8k)]$. En (16) se obtiene
$$
 \lambda-1=(e-1+o(1))\log L/L,\qquad H=\Theta(L/\log L).
$$
De nuevo (3) tiende a cero. Las variables determinadas se adjuntan por sustitución. Los aciertos adicionales en ambos sentidos se cuentan como incidencias sin adjudicar.

En una rama de hasta $k-2$ observaciones fijo, si aún hace falta, la clase de un primo de la parte inferior y después promedio sobre ella. Su fila residual tiene $m\ge\lfloor n/(2p)\rfloor\ge4k$ posiciones. Cada otra clase de la franja principal conocida en la rama toca a lo sumo $m/P+1$ posiciones por coprimalidad. Las clases determinadas de la cola no intervienen en (6). Excluidos esos aciertos de la franja principal y los sitios ya consultados, quedan al menos $m(1-k/P)-2k\ge3k/2$ sitios. En cada uno, (6) da razón $h_1$ al adjudicarlo al primo, pues ya se conoce la clase y el grado previo es uno. La probabilidad condicional real en los marginales es al menos $h_1(1-\epsilon)/(1+\epsilon)\ge3/10$. Para $k\ge3$ esto prueba $\sum_x\langle Y(x,p)\mid\text{rama}\rangle\ge1$. Los primos de la cola cumplen la desigualdad directamente. Se han verificado las desigualdades levantadas, sin postular simultaneidad de los sitios adjudicados. Para cualquier corte fijo inferior a $1/e$ se puede elegir la misma franja principal con extremo inferior en $1/e-(\log L)/L$ y tratar los primos adicionales también como determinados en sitios iniciales distintos. La cota $r\le n/2$ se conserva para todo corte fijo positivo.

**Ejemplo finito.** Con $n=2^{1\,000\,000}$, $P=2^{367\,850}$ y $k=2600$ se obtiene por (16), tanto con extremo superior $n$ como con $n/2^{15}$, $1+4\cdot10^{-5}<\lambda<1+11\cdot10^{-5}$. Luego $D\le26000$ y $\epsilon<2^{-4000}$. Como $2^{15}\ge8k$, vale asimismo la prueba con la cola determinada al usar ese extremo menor. El control de parámetros es aritmético. No se generaron las tablas de ese tamaño.

## 6. Una ley completa de aciertos y responsable en cada sitio

En (1) construyo primero los marginales de anchura $k+1$ con la elección integral de $\theta$. Retengo los de anchura $k$. Voy a construir, **para cada $x$ por separado**, una distribución sobre $b_x$ y el conjunto completo de etiquetas que aciertan en $x$. El conjunto contendrá a $b_x$. Las masas de todos los sucesos que consultan hasta $k$ de estas variables coincidirán exactamente con los marginales. Se pueden usar por tanto todas las desigualdades válidas sobre las incidencias de un sitio y su responsable que dependan de esos momentos. La ley de §6 no especifica los restos de las etiquetas que fallan, ni una correlación de dos listas completas en posiciones distintas.

### 6.1. El número de aciertos

Sea $\pi(S)=\prod_{q\in S}\pi_q$, con $\pi_q=1/(\lambda q)$. Para $p\notin S$, $j=|S|\le k$, se pide realizar
$$
 m_{p,S}=\left\langle Y(x,p)\prod_{q\in S} I_q(x)\right\rangle .
$$
En (6) todas las clases pasan por $x$, y el rango es exactamente $(j-1)_+$, pues $K_x$ ya contiene todas las relaciones posibles. Sea $Z\ge1$ entero con probabilidades
$$
 \nu_d=\frac{\lambda^2}{\theta^2}e^{-\theta}\frac{\theta^d}{d!}
   \quad(d\ge2),\qquad
 \nu_1=\lambda-\frac{\lambda^2}{\theta}(1-e^{-\theta}).
$$
Son positivas por $\theta>\lambda$ y suman uno por la ecuación de $\theta$. Se tiene $\mathbf E Z=\lambda$ y $\mathbf E(Z)_j=\lambda^2\theta^{j-2}$ para $j\ge2$. Por la recurrencia de §2 y (4),
$$
 \mathbf E(Z-1)_j=\lambda^2\theta^{j-1}h_{j+1}\qquad(j\ge1).
$$
Sustituyendo en (6) se obtiene
$$
 m_{p,S}=\pi_p\pi(S)\,\mathbf E(Z-1)_j(1+O(\epsilon)),                \tag{17}
$$
también para $j=0$ con momento uno. Aquí y en el resto de §6, $\epsilon$ es el error de (3) con $k+1$.

Paso la masa de $Z>\lceil L^3\rceil$ a $Z=1$ y, dado su nuevo valor $d$, extraigo $d$ etiquetas independientes de ley $\pi$ condicionadas a ser distintas. La primera es el responsable $p$, las restantes forman un conjunto $C$. Llamo $M_0(p,C)$ a la ley. Hay suficientes etiquetas, pues $|\mathcal P|\ge\lambda P$. Sea $\mathcal A$ el operador de sumar masas en $p,C$ para $C\supseteq S$, con $p$ fijo. Para el error $\zeta=m-\mathcal A M_0$ uso
$$
 |\zeta|_*=\max_{p,S}\frac{|\zeta_{p,S}|}{\pi_p\pi(S)\theta^{|S|}} .
$$
Afirmo que, con $\gamma=\rho-2\alpha>0$,
$$
 |\zeta|_*\ll\epsilon+L^6/P+\exp(-L^3/2)\le n^{-\gamma+o(1)} .          \tag{18}
$$
En efecto la cola se estima con $\mathbf E e^Z(Z-1)_j\le \mathbf E e^Z(Z)_j$, a lo sumo $O(1)+O((e\theta)^j\exp((e-1)\theta))$ por la serie exponencial. Dado $d$, antes de exigir distinción hay $(d-1)_j$ inyecciones de $S$ en las posiciones posteriores a la primera. Bajo distinción son disjuntas. Cada una aporta $\pi_p\pi(S)$ multiplicado por el cociente entre la probabilidad de que las restantes sean distintas y eviten $\{p\}\cup S$, y la de que las $d$ originales sean distintas. Para $d\le\lceil L^3\rceil$, el cociente es $1+O(L^6/P)$ por unión, pues $\max\pi_q\le1/P$. Si $d\le j$ la contribución es cero. Se obtiene (18) con (17), ya que $\mathbf E(Z-1)_j/\theta^j$ es acotado.

### 6.2. Corregir todas las etiquetas simultáneamente

Para cada columna $p,S$ construiré una medida con signo $B_{p,S}$ sobre los pares $(p,C)$, sin cambiar el responsable. Sea $r_0=\lceil\theta\rceil$ y $d=k-|S|$. En los nodos $r_0,\ldots,r_0+d$ uso los coeficientes $c_r$ de evaluación en cero de la interpolación de Lagrange de grado $d$. Entonces $\sum c_r=1$ y $\sum c_r(r)_i=0$ para $1\le i\le d$. Uniformemente
$$
 \sum |c_r|\le 2^d(r_0+d)^d/d!=n^{o(1)}
$$
en el sentido de cota superior. Los denominadores son $i!(d-i)!$ en el nodo $r_0+i$. Para la tasa basta $r_0=\Theta(L)$, $d\le k=O(L/\log L)$ y $d!\ge(d/e)^d$.

Sea $C_r$ el conjunto de $r$ extracciones de ley $\pi$ condicionadas a ser distintas y a evitar $\{p\}\cup S$. Defino
$$
 B_{p,S}=\sum_{T\subseteq S}(-1)^{|S|-|T|}
                 \sum_r c_r\,\mathcal L(p,T\cup C_r),\qquad
 Bv=\sum_{p,S} v_{p,S}B_{p,S}.                                      \tag{19}
$$
En la fila $p,Q$ de $\mathcal A B_{p,S}$ se obtiene cero si $S\not\subseteq Q$ por cancelación en una etiqueta de $S\setminus Q$. Para $Q=S$ resulta uno. Si $Q\supsetneq S$, solo queda $T=S$ y, para $i=|Q\setminus S|$, la probabilidad de contener $Q\setminus S$ en $C_r$ es
$$
 \pi(Q\setminus S)(r)_i(1+O(L^2/P)).
$$
Se aplica el mismo cociente de probabilidades que en (18), ahora con $O(L)$ extracciones y etiquetas prohibidas. Los términos principales se cancelan. Usando $r/\theta\le2$ eventualmente, $2^k=n^{o(1)}$ y a lo sumo $2^k$ subconjuntos por fila, queda
$$
 \|\mathcal A B-1\|_{*\to *}\le n^{-1/e+o(1)}.
$$
Así, $v=(\mathcal A B)^{-1}\zeta$ existe y $|v|_*\le2|\zeta|_*$. También se puede invertir por tamaño creciente de $S$ porque la matriz es triangular.

Falta impedir que la corrección cambie de signo una masa pequeña. Si $h=|C|$ recibe una corrección, $r_0\le h\le r_0+k$. En ese rango
$$
 M_0(p,C)\ge n^{-o(1)}h!\,\pi_p\pi(C).
$$
En efecto el modo de la Poisson de media $\theta$ tiene masa $\gg1/\theta$ por Markov hasta $2\theta$. Desde el modo $\lfloor\theta\rfloor$ hasta $h+1$ los cocientes sucesivos son al menos $1/2$ para $n$ grande, por $k=o(\theta)$. El factor $\lambda^2/\theta^2$ también es $n^{-o(1)}$. Las $h!$ ordenaciones se cuentan en la ley condicionada.

En el sumando de (19) con $|S|=j$, $|T|=t$, hace falta que $T\subseteq C$ y $r=h-t$. La masa de completar con $C\setminus T$ es a lo sumo $2(h-t)!\pi(C\setminus T)$. Al multiplicar por $\pi(S)$ y dividir por $\pi(C)$ queda el factor $\pi(S\setminus T)$. Su suma en las etiquetas restantes es a lo sumo $1/(j-t)!$. Elegir $T$ aporta $\binom ht$, que multiplicado por $(h-t)!/h!$ da $1/t!$. En consecuencia
$$
 \frac{|(Bv)(p,C)|}{M_0(p,C)}
 \le n^{o(1)} |v|_* \sum_{j=0}^k\theta^j
           \sum_{t=0}^j\frac1{t!(j-t)!}
 =n^{o(1)}|v|_* =o(1).                                             \tag{20}
$$
La suma es $\sum_{j\le k}(2\theta)^j/j!=n^{o(1)}$ como en la interpolación. Se ha obtenido **exactamente** $\mathcal A(M_0+Bv)=m$ con todas las masas no negativas. La suma total es uno por las filas $S=\varnothing$. Para recuperar los momentos de aciertos sin especificar responsable se suma sobre $p$, quitándolo de $S$ si pertenece a él. Se usa una plaza adicional para esa suma, disponible al comenzar §6. Las ausencias se recuperan por inclusión y exclusión. Esto prueba la ampliación prometida.

## 7. Un cuadrado global que descarta estos marginales

En lo que sigue $I=[1,n]\cap\mathbb Z$. Fijo dos bandas disjuntas de primos
$$
 \mathcal R=(n^{0{,}368},n^{0{,}369}],\qquad
 \mathcal Q=(n^{0{,}490},n^{0{,}499}].
$$
Escribo $s_R=\sum_{\mathcal R}1/p$, $s_Q=\sum_{\mathcal Q}1/q$, $d_R(x)=\sum_{\mathcal R}I_p(x)$ y análogamente $d_Q$. Por (16) ambas masas tienen límite positivo. Uso $E$ para media espacial, $\langle\cdot\rangle$ para evaluación de momentos. Defino
$$
 f(x)=(d_Q(x))_2,\quad M_{p,a}=\frac pn\sum_{x\equiv a\bmod p}f(x),
 \qquad
 V(f)=\sum_{p\in\mathcal R}\frac1p\sum_{a\bmod p}
                   \langle(M_{p,a}-Ef)^2\rangle .
$$

### 7.1. Condición necesaria

Supongo $\mathcal R\cup\mathcal Q\subseteq\mathcal P$, los marginales de §2 hasta anchura cuatro y adicionalmente $\langle g^2\rangle\ge0$ para toda combinación real de monomios de grado a lo sumo dos en los indicadores $X,Y$. Esto permite Cauchy por el discriminante del cuadrado. Sean
$$
 A=\langle E d_R d_Q\rangle,\qquad
 B=\langle E d_R f\rangle,\qquad C=\langle E f\rangle,\qquad
 \omega=\left\langle E\sum_{p\in\mathcal P}U(x,p)\right\rangle .
$$
Entonces
$$
 A\le\omega+\sqrt{\omega(A+B)},\qquad
                 (B-s_R C)^2\le s_R V(f).                            \tag{21}
$$

Para la primera, escribo $d_R=Y_R+\sum_{\mathcal R}U(x,p)$, con $Y_R=\sum_{\mathcal R}Y(x,p)$. Al multiplicar por $d_Q$, el término de $Y_R$ cuesta a lo sumo $\omega$. Para cada $q\in\mathcal Q$ se usa $\langle Y_R I_q\rangle\le\langle(1-Y(x,q))I_q\rangle=\langle U(x,q)\rangle$. Para el resto aplico Cauchy al par de polinomios $U(x,p)$ y $U(x,p)d_Q(x)$, sumando en $x,p$. Como $U^2=U$ en las tablas locales, la primera suma de cuadrados cuesta a lo sumo $\omega$ y la segunda a lo sumo $\langle E d_R d_Q^2\rangle=A+B$. En la segunda cota de (21) uso Cauchy con $X(p,a)$ y $M_{p,a}-Ef$, pesos $1/p$, y $\sum_a X(p,a)=1$. Estos son cuadrados que combinan monomios de muchas ramas. La positividad dentro de cada sitio no los cubre.

Por el resto chino y la suma de las leyes de cada pareja de clases, $A=s_Rs_Q+o(1)$ y $C=s_Q^2+o(1)$, pues los errores no normalizados son a lo sumo $|\mathcal R||\mathcal Q|$ y $|\mathcal Q|^2$ y la diagonal de masas es $o(1)$. Así (21) exige $V(f)\gg1/\omega^2$ si $\omega\to0$. El caso $\omega=0$ ya es imposible para $A>0$.

### 7.2. Cálculo para la construcción de §4

Para los marginales de (1) tengo $\omega=\lambda-1=o(1)$ pero
$$
                         V(f)=o(1).                                 \tag{22}
$$
La estimación requiere más precisión que el error relativo general de (3). Las tablas sin responsables no cambian después de §4.1. En un conjunto de hasta cuatro primos de $\mathcal Q$ solo intervienen sus subconjuntos. Con $P_Q=n^{0{,}490}$ y $\xi=n/P_Q^3+1/P_Q$, para cualquier elección de las clases en ese conjunto la masa es
$$
 \frac{\sigma^r+O(D^4\xi)}{\prod q}.                                 \tag{23}
$$
En efecto la cuenta de sitios excepcionales de §3.3 con estos primos da $O(n/P_Q^2+1)$ en cada paso. En norma dividida solo por $\prod (1/q)$, las masas provisionales son a lo sumo $D^4$, la extensión uniforme y la suma tienen ambas norma uno y se aplican como máximo cuatro correcciones de norma tres. Esto demuestra (23) aun en celdas raras. La proyección de §6 no cambia estos momentos.

Para todo $x,y$, las cuaternas de etiquetas distintas aportan al menos $s_Q^4-O(D^4\xi)$ a $\langle f(x)f(y)\rangle$, pues $\sigma^r\ge1$ y retirar repeticiones de la masa producto cuesta $O(1/P_Q)$. Esto minora $\langle(Ef)^2\rangle$. Además $\langle f(x)^2\rangle\ll D^4$ sumando las posibles identificaciones de las cuatro etiquetas. Para mayorar $p^{-1}\sum_a\langle M_{p,a}^2\rangle$ con $p\in\mathcal R$ se suman los pares $x\equiv y\bmod p$ con factor $p/n^2$.

* La diagonal cuesta $O(D^4 p/n)$. Si $x\ne y$, compartir dos etiquetas $q,q'$ es imposible por $pqq'>n$. Para una etiqueta común $q$, fijado $x$, hay a lo sumo $2n/(pq)$ sitios $y\ne x$. El coste es $O(D^4/P_Q)$ sumando los pesos de las tres etiquetas distintas por (23).
* Para cuatro etiquetas distintas, dos en $x$ y dos en $y$, la parte de rango cero se paga con $s_Q^4(1+p/n)$ más el error de (23). Si hay una terna en algún $z$, dos de sus miembros proceden del mismo sitio. Supongamos que proceden de $x$, intercambiando $x,y$ en la suma si hace falta. Sus clases dan a lo sumo $n/P_Q^2+1$ posibilidades para $z$. El tercer miembro, procedente de $y$, obliga a $y\equiv z$ en su módulo, además de $y\equiv x\bmod p$. Hay a lo sumo $n/(pP_Q)+1$ posibilidades. Multiplicando por $n$ y por $p/n^2$, la proporción cuesta $O(\xi)$ pues $pP_Q\le n$. El peso adicional total es $O(D^4\xi)$ por (23), aun permitiendo todas las demás coincidencias.

Al restar $\langle(Ef)^2\rangle$ en cada primo resulta
$$
  V(f)\le O\big(D^4 n^{0{,}369}(\xi+n^{0{,}369-1})\big)=o(1).
$$
No presupongo $V(f)\ge0$ para estas tablas. Para completar (22) por ambos lados obsérvese que la misma minoración por cuaternas distintas da $p^{-1}\sum_a\langle M_{p,a}^2\rangle\ge s_Q^4-O(D^4\xi)$, ya que el número de parejas en las clases es al menos $n^2/p$. Y la cota superior para $\langle(Ef)^2\rangle$ se obtiene con la cuenta anterior para $p=1$, con una salvedad. Ahora sí se pueden compartir dos etiquetas en sitios distintos. Para la pareja $q,q'$ hay a lo sumo $2n/(qq')$ opciones de $y\ne x$ por $x$, de coste $O(D^4/P_Q^2)$ al sumar. Así $|V(f)|=o(1)$. En particular es imposible completar los mismos momentos con una matriz global semidefinida positiva de orden dos.

**Un cuadrado negativo para cada fila.** Se puede ver el defecto usando solo las clases. Pongo $C_0=\sum_{q\ne q'\in\mathcal Q}1/(qq')$, con orden, y fijo cualquier $p\in\mathcal R$, $a\bmod p$. La cota superior anterior se aplica también a $\langle M_{p,a}^2\rangle$. Se toman ahora $n/p+O(1)$ valores de $x$ en lugar de $n$, con factor $p^2/n^2$ en lugar de $p/n^2$. Las cotas por $x$ siguen iguales, incluido el caso de intercambiar $x,y$ dentro de esa clase. Puesto que $\langle M_{p,a}\rangle=C_0(1+O(p/n))$ por independencia de dos primos, resulta
$$
 \langle(M_{p,a}-C_0)^2\rangle\le O(D^4(\xi+p/n))=o(1/p).
$$
Por otra parte, en cada término de $X(p,a)M_{p,a}$ las tres clases pasan por el sitio sumado, luego $r=1$ en (6). Por el error relativo del teorema,
$$
 \langle X(p,a)M_{p,a}\rangle=\sigma C_0(1+O(\epsilon+p/n))/p.
$$
Así, para toda fila fijada,
$$
 p\,\left\langle\big(M_{p,a}-C_0-X(p,a)\big)^2\right\rangle
 \le 1+2C_0-2\sigma C_0(1+o(1))+o(1)\longrightarrow-\infty
$$
porque $\sigma=\Theta(L)$ y $C_0$ tiene límite positivo. Esto localiza la obstrucción en un polinomio cuadrático explícito, sin necesidad de calcular la matriz completa. La afirmación trata el testigo construido, no todos los posibles momentos de cobertura.

## 8. El resto aritmético para clases enteras

Para una elección arbitraria en las dos bandas, permitiendo huecos, escribo $w=E(d_R+d_Q-1)_+$. Mantengo $V$ sin los corchetes de momentos, pues ahora se evalúan funciones ordinarias. Pongo $T=n^{0{,}115}$ y
$$
 f_*(x)=(d_Q(x))_2\,1_{d_Q(x)\le T},\qquad
 \mathcal B_x=\{(q,q')\in\mathcal Q^2:q\ne q',\
             I_q(x)I_{q'}(x)=1,\ d_Q(x)\le T\}.
$$
Así $f_*=|\mathcal B_x|$. Sean $A_*=E d_R d_Q 1_{d_Q\le T}$, $B_*=E d_R f_*$ y $C_*=E f_*$. Se cumple
$$
 A_*=s_R s_Q+o(1),\qquad A_*^2\le w(A_*+B_*),\qquad
 (B_*-s_R C_*)^2\le s_R V(f_*).                                    \tag{24}
$$
Las estimaciones son uniformes en las clases. Por el resto chino $E d_Q^2=O(1)$ y $E d_R^3\ll1+n^{3\cdot0{,}369-1}$, pues las ternas distintas se reúnen a lo sumo una vez. Con $S=n^{0{,}110}$ la pérdida en $A_*$ se acota por
$$
 (S/T)E d_Q^2+\big(E d_Q^2\cdot E d_R^3/S\big)^{1/2}=o(1)
$$
separando $d_R\le S$ del resto. Para la segunda desigualdad de (24) se usa Cauchy con peso $d_R$ sobre $1\le d_Q\le T$. Allí $d_R\le(d_R+d_Q-1)_+$. La tercera es la de (21) aplicada a $f_*$. En concreto $C_*\le s_Q^2+o(1)$.

Para $e,g$ parejas ordenadas escribo $e\cap g=\varnothing$ si no comparten ninguna de las etiquetas indicadas. Entonces
$$
 V(f_*)=\frac1{n^2}\sum_{p\in\mathcal R}
    \sum_{\substack{x,y\in I\\x\ne y}}
    (p\,1_{p\mid x-y}-1)
    \sum_{\substack{e\in\mathcal B_x,\ g\in\mathcal B_y\\
                     e\cap g=\varnothing}}1 + o(1).                 \tag{25}
$$
En efecto, al abrir el cuadrado completo aparece ese núcleo con todas las posiciones y todas las parejas. La diagonal cuesta $O(n^{2\cdot0{,}369-1} T^2)=o(1)$ por $E f_*^2\le T^2 E d_Q^2$. Para dos sitios distintos y una etiqueta compartida $q$ hay a lo sumo $4d_Q(x)T$ elecciones de parejas por sitio doble admitido. Fijados $p,q,x$ con $I_q(x)=1$, el número de $y\ne x$ en la clase de $q$ con $p\mid x-y$ es a lo sumo $2n/(pq)$. Para el término $-1$ se usan $2n/q$. El coste absoluto al sumar es
$$
 \ll \frac Tn\,|\mathcal R|\, n^{-0{,}490}
          \sum_{q\in\mathcal Q}\sum_{x:I_q(x)=1}d_Q(x)
 \ll T n^{0{,}369-0{,}490}=o(1).
$$
Solo se retiran etiquetas repetidas entre las dos parejas concretas. Pueden existir otras etiquetas comunes. El término negativo del núcleo debe conservarse, como advierte la distinción entre momentos de [B-287, §§2–4](../consultas_distintas/informe.md). Aquí se usan parejas completas de la banda inferior a la raíz con un recorte superior. No se sortea una palabra.

**Qué bastaría para avanzar.** Una cota superior absoluta del sumatorio principal de (25), uniforme en las clases de $\mathcal Q$ para todo $n$ grande, daría por (24) un $w\ge\delta>0$ uniforme. En efecto $A_*$ está separado de cero y $C_*,s_R$ son acotados, luego también $B_*$. En el corte $c=\exp(-1-\delta/2)$ la capacidad de todas las clases es a lo sumo $(1+\delta/2+o(1))n$ por (16) y el error de un sitio por primo. Este último es $o(n)$ separando los primos en $\sqrt n$ y usando $\sum_{p\le n}\log p\le n\log4$. Como el corte incluye ambas bandas y añadir clases no disminuye el exceso, quedarían al menos $(\delta/2-o(1))n$ huecos. Por monotonía en el corte, $\limsup\varepsilon_n\le c<1/e$. La dificultad pendiente es la cota superior, incluso sin pedir una constante concreta.

El siguiente ensayo sería separar en (25) dos parejas de productos $qq'$ y $ss'$ y usar sus clases de intersección, de pasos exactamente esos productos. El recorte de $f_*$ excluye un solo centro de grado enorme. Sigue habiendo que acotar la suma con signo cuando se eligen todos los restos de forma conjunta. Un control de marginales por sitio no puede justificar por sí solo el paso de Cauchy global, como muestra §7.

## 9. Control, procedencia y relevo

### 9.1. Alcance y resultados de las pruebas

El [programa](verificar.py) usa Python 3.12.14 y solo la biblioteca estándar. Los controles son enteros o racionales. Se ejecutaron en Linux, Git 2.56.1, con una sola CPU. En los cuatro modos de este programa se aplicaron límites de siete segundos y $2\cdot10^9$ bytes por proceso. Desde la raíz de la copia se usaron las órdenes siguientes.

~~~sh
python3 research/packets/consistencia_local/verificar.py
python3 -O research/packets/consistencia_local/verificar.py
python3 research/packets/consistencia_local/verificar.py --self-test
python3 -O research/packets/consistencia_local/verificar.py --self-test
~~~

~~~text
CONTROL_OK (11986, 8678, ((3016, 3422), (3016, 3422))) (2507, 934, 24) (29, 91, 70) (51, 72, 12, (840, -320, 40)) (2600, 4050, (-132, -2, -3, -5, -32, -6, -101, -121, -262))
VIOLATION: marginal -1 ((2, 0),) 1157625/30138446
~~~

Los positivos dieron 0 y los negativos 10, con la misma salida en ambos intérpretes y sin salida de error. En la primera medición acotada los cuatro tiempos, en el orden de las órdenes, fueron 2,532, 2,418, 0,366 y 0,652 segundos. El máximo de memoria residente de los hijos fue 24 936 KiB.

1. En $n=7$ recorro las 11 986 celdas, incluidas las incompatibles, y 8678 sumas de cara de anchura hasta tres en los cuatro primos y siete sitios. Se usa la variante racional de (4). Se comprueba cada paso de (13) por sumas directas en todas las clases y todos los responsables ya tratados. Después de cada una de dos pasadas se impone el soporte, que cambia 3016 masas y deja 3422 caras de responsables por corregir. En 7 no se cumplen las hipótesis de pequeñez de (3). El ensayo comprueba las identidades de los operadores, sin extrapolar convergencia ni positividad desde este ejemplo. La mutación omite $U_x^{-1}$ en (10) y el mismo control detecta el defecto exacto al sumar el responsable del sitio 1 dada la clase cero del 2.
2. En 3465 ampliaciones de clases con $n=30$ se calcula el rango sobre los racionales usando todas las ternas incidentes. Se verifican los incrementos de cero y uno cuando hay a lo sumo un sitio pertinente. Hay además 24 incrementos de dos. Por ejemplo las clases del 7 y el 11 pasan por 1 y las del 13 y el 17 por 6. Añadir la clase de 1 del 5 toca ambos. En un único centro con cinco etiquetas el rango es tres.
3. En (19) fijo el responsable 19 y uso los otros siete primos menores. Se reconstruyen las 29 columnas de orden hasta dos, con 91 posibles conjuntos de llegada y 70 entradas no nulas fuera de la diagonal. Se comprueba la interpolación, la triangularidad y la inversión exacta para un error con signos alternantes.
4. En $n=517$ y las familias $\{5,7\}$ y $\{11,13,17,19\}$ se verifica la identidad del núcleo en (25) sin recorte. Se desglosan los términos de sitio igual, etiqueta repetida y resto, de valores $840,-320,40$ antes de dividir por $517^2$. También se cotejan los dos usos de Cauchy con las 51 intersecciones, 72 incidencias de exceso y 12 ternas ordenadas de la forma indicada.
5. En el ejemplo grande del §5 se encierra cada logaritmo de cociente $a/b\ge1$ sumando $2\sum_{i=1,3,\ldots,63}z^i/i$, $z=(a-b)/(a+b)$, con cola entre cero y $2z^{65}/(65(1-z^2))$ por la serie geométrica integrada. Se verifican las potencias de dos de la cota de error y de la contracción, y por separado los signos de los exponentes de §§7–8 en milésimas. La prueba general es escrita.

### 9.2. Antecedentes y controles del proyecto

Trabajé en la rama `r20/consistencia_local`, asignación explícita de B-325. Base `6a26364dcf6aed47642c576abf364d8ddf978c27`, copia `d3e27fca6a7ce8c5645f0bbff06fecbe643ed4fd`, estado 128, prioridad 14 y catálogo 261. No hay remoto configurado. Leí las instrucciones de contribución, el estado, la ficha, los relevos pertinentes y las nueve fuentes de la ficha. Las consultas al diario, los intentos y los expedientes distintos de las fuentes indicadas fueron parciales. Se cotejaron los SHA-256 con la ficha y, sin cambiar la copia, con `main` en `6a5ba1ed9b358a9cc705bdde698c094633484e47`, versiones 128/14/264. Coinciden la ficha, las nueve fuentes, los cuatro controles y los dos informes de masa que figuran a continuación.

Los [antecedentes del 27](../../prior_work/parciales-27.md) recogen las contribuciones de Balsa y Beltran sobre precios y las tablas de coberturas. [B-210](../primera_lean/informe.md) aporta el contexto de pérdida por cruce entre bandas. [B-303](../arcos_cuadraticos/informe.md) distingue las restricciones de un modelo finito de las traslaciones en las clases reales. El uso del grado bajo y el contraste de etiquetas repetidas en [B-287](../consultas_distintas/informe.md) motivan el recorte de §8. Las ecuaciones necesarias de precios y de masa se reconstruyen en §§2 y 5. Las conclusiones de tablas pequeñas, la formalización existente y los registros externos no son premisas del teorema finito de §3. La construcción, la prueba de consistencia, la extensión y el contraste global de este informe son de autor, pendientes de revisión independiente.

Repetí con `python3 -B` y `python3 -B -O` los cuatro controles de la ficha, tanto normales como con `--self-test`. Hubo código 0 y `CONTROL_OK` en los positivos y 10 y `VIOLATION:` en los negativos, con salida de error vacía. Se usó un límite de ocho segundos para cada ejecución de los antecedentes. Las huellas de salida, primeros 16 caracteres SHA-256, coincidieron entre los modos. No reconstruí los buscadores ni los árboles completos de B-312 y B-315.

| Programa en `research/packets` | Positivo | Negativo |
|---|---|---|
| `ramas_cortas/verificar.py` | `bb396570bf4f7fdc` | `d7893f4f9f7bb4bd` |
| `once_trece/verificar.py` | `b7eadd956f4e499c` | `5d1f05d8ac23c9f5` |
| `arcos_cuadraticos/verificar.py` | `0cc0959d852f5d99` | `bfacf2bc6020c9e7` |
| `consultas_distintas/verificar.py` | `dc558968cbce039f` | `ba0921662c8142a9` |

Huellas SHA-256 de las fuentes, de los controles y del programa nuevo.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
0c7674bca0a32374696265269f576f999d6dee7687ba8e96037058bddc755c55  research/packets/ramas_cortas/informe.md
8d67c8002a63cb51b4e6b1f7b4e43428af53d13d6f38b082eefdd7f7327d1991  research/packets/arbol_grande/informe.md
62de3c8ad64a744f1ad3b3c5691aff1e5d5c3b5b3507fb030f2df550a2e70979  research/packets/once_trece/informe.md
55e0bd4e2c729097bd3a545f91812e6088e7cf535bf1d2d610a6cea06fb51f31  research/packets/intermedio_siete/informe.md
8bef954a4971aa9119aeff2bcd6cc90f2e9809be062ca84fe38fef567d03c29f  research/packets/primera_lean/informe.md
6484388b233ff68d5f039295244656f7b06ac80c06edf9a50345bd4f6dbf2dcf  research/packets/arcos_cuadraticos/informe.md
7a3e76539c3eec393d70289fbc9d06f149cba536a4481acde2f382e63400570d  research/packets/consultas_distintas/informe.md
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
b5e37dd6493662cc558ec009b4a7ddc247817d16557c0e8816f25f92ab3549a7  research/packets/suma_prima/informe.md
b76be10c744330f10bed3da6492e81067eaa839ed85253ea071862045ba58a7d  research/packets/abel_primos/informe.md
d285e600af96bfc2d309954b086631362a0dd69d615f9da1fc444c838fd2c45e  research/packets/ramas_cortas/verificar.py
0410aa360ff08c2eb73aa57345d0141dfe1858420f3e3fef3d46fce4071ffad5  research/packets/once_trece/verificar.py
f455d6b94d900a6b062c46d581a15e9365fb9e3249f52eee608d5b33b01195a1  research/packets/arcos_cuadraticos/verificar.py
4b7bf7edf8182d4feca800d671cc5a83dcd30da343860105d2ece7608fd3aff6  research/packets/consultas_distintas/verificar.py
0cdf887c4c6dbcd8464f07e1c702b067017af12698a0f739a49ed4a2b2a97faf  research/packets/consistencia_local/verificar.py
~~~

~~~sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/consistencia_local --allow-no-receipt --strict-warnings
~~~

Los tres controles dieron código 0. El control público contó 2875 archivos, 506 módulos y 300 lemas y objetivos en la copia. La compuerta revisó el programa sin errores ni avisos. Se entrega sin recibo y sin ejecutar Lean. El control técnico del código no valida la prueba matemática. Para la revisión conviene empezar por la conmutación aproximada (12), la división por las probabilidades de los conjuntos en (20) y la cancelación del término constante en (22). El primer paso abierto hacia el exponente es el sumatorio de (25).
