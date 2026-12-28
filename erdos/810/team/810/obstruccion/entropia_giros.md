# Entropía de las recoloraciones y conflictos en cada subtablero denso

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. Se
obtiene una versión robusta del [recuento de emparejamientos](certificados.md)
mediante una recurrencia para las entropías de las celdas sucesivas de un
conjunto en orden aleatorio. Aplicada a los [giros equilibrados](giros_equilibrados.md),
muestra que casi todas las recoloraciones obtenibles de tamaño prefijado
cercano al total tienen muchos conflictos en cada subtablero denso, incluso
al colorear los huecos en vez de las posiciones activas. No se excluyen
recoloraciones excepcionales.

## 1. La cota robusta

Sea $A\subseteq [n]^2$ un soporte fijo de tamaño $a>0$. Para dos celdas
$(x,y),(u,v)$ de $A$ diremos que hay cruce completo cuando $(x,v),(u,y)$
pertenecen a $A$. Esto incluye las coincidencias de fila o de columna.
En una asignación de colores a $A$ contaremos como conflictos las parejas
**no ordenadas** de celdas **distintas** del mismo color con cruce completo.
Para una asignación propia son los pares de opuestos de igual color en los
rectángulos completos. Usamos logaritmos naturales.

**Teorema.** Si $T$ es una asignación aleatoria de $m$ colores a $A$ y $V$
es el número esperado de conflictos, se tiene
$$
 H(T)\ \le\ \log\binom{a+m-1}{m-1}
       + a\left(2\log n+\frac32-\frac32\log\frac am
                       +\frac12\log(1+8V/a)\right).                 \tag{1}
$$
Para $m\le Cn$ y $a\ge\alpha n^2$, con $\alpha>0$, esto da
$$
          H(T)\ \le\ \frac{a}{2}\log\big(n(1+V/a)\big)
                                             +O_{\alpha,C}(n^2).    \tag{2}
$$
La asignación no necesita ser propia ni tener celdas independientes.
Para $V=0$ se recupera el exponente $1/2$ del recuento universal.

### Una desigualdad para dos celdas independientes

Sea $q$ una ley de una celda $(X,Y)$ sobre $A$. Escribamos $p_y$ para la
probabilidad de la columna $y$ y $q_y$ para la ley de $X$ condicionada a esa
columna cuando $p_y>0$. Si $M$ es la probabilidad de cruce completo de dos
celdas independientes de ley $q$, **incluyendo la diagonal**, entonces
$$
                  M\ \ge\ n^{-2}\exp(2H(X\mid Y))
                     \ \ge\ n^{-4}\exp(2H(q)).                    \tag{3}
$$
En efecto, para columnas fijadas $y,v$, la probabilidad de cruce completo es
$q_y(N(v))q_v(N(y))$, donde $N(v)$ es el conjunto de filas activas de $v$.
Por Cauchy es por lo menos
$\left(\sum_x\sqrt{q_y(x)q_v(x)}\right)^2$, ya que los sumandos no nulos
están en la intersección de los dos vecindarios. Tomando $z_y(x)=\sqrt{q_y(x)}$
y $G=\sum_y p_y z_y z_y^\top$ resulta
$$
     M\ \ge\ \operatorname{tr}(G^2)
       \ \ge\ (n^{-1}{\bf 1}^{\top}G{\bf 1})^2
       \ =\ n^{-2}\left(\sum_y p_y\Big(\sum_x\sqrt{q_y(x)}\Big)^2\right)^2 .
$$
Por concavidad del logaritmo,
$2\log\sum_x\sqrt{q_y(x)}\ge H(q_y)$, tomando la esperanza de
$1/\sqrt{q_y(x)}$ con la propia ley $q_y$. Se obtiene (3) por Jensen y
$H(Y)\le\log n$.

### Revelación de una clase de color

Sea $P$ un subconjunto aleatorio de $A$ de tamaño fijo $s\ge1$. Denotemos
por $b$ el número esperado de parejas no ordenadas distintas en $P$ que
tienen cruce completo. Para $s\ge2$ pongamos $\lambda=b/\binom{s}{2}$,
y para $s=1$ pongamos $\lambda=0$.

Ordenemos $P$ uniformemente al azar como $E_1,\ldots,E_s$ y definamos
$h_j=H(E_{j+1}\mid E_1,\ldots,E_j)$ para $0\le j<s$. Afirmamos que
$$
               h_j\le 2\log n-\frac12\log(j+1)
                                   +\frac12\log(1+2\lambda(j+1)).  \tag{4}
$$
Para $j<s-1$, fijado el prefijo de longitud $j$, las dos celdas siguientes
tienen la misma ley marginal $q$. Comparemos su ley conjunta $\mu$ con
$\nu=q\otimes q$. Para el suceso $F$ de cruce completo se tiene
$$
 D(\mu\Vert\nu)\ \ge\ -\mu(F)-\log \mathbb E_\nu\exp(-1_F)
                   \ \ge\ (1-e^{-1})\nu(F)-\mu(F).
$$
La primera desigualdad se obtiene escribiendo la divergencia no negativa
frente a la ley proporcional a $\exp(-1_F)\nu$. Al tomar esperanza sobre
el prefijo, el primer miembro es $h_j-h_{j+1}$ por intercambiabilidad. La
esperanza de $\mu(F)$ es $\lambda$ y la de $\nu(F)$ es al menos
$n^{-4}\exp(2h_j)$ por (3) y Jensen. Así, con $c=1-e^{-1}$,
$$
                   h_{j+1}\le h_j-c n^{-4}\exp(2h_j)+\lambda .
$$
Pongamos $W_j=n^4\exp(-2h_j)$ y $t=2\lambda$. Siempre se tiene $W_j\ge1$,
pues $h_j\le2\log n$. Para $t\ge1$ esto ya da
$W_j\ge (j+1)/(1+t(j+1))$. Para $0\le t<1$, por $2c>1$,
$$
       W_{j+1}\ge W_j\exp(2c/W_j-t)\ge (1-t)W_j+1 .
$$
Por inducción $W_j\ge\sum_{d=0}^{j}(1-t)^d\ge(j+1)/(1+t(j+1))$.
La última desigualdad es igualdad para $t=0$ y en otro caso se obtiene
sumando la progresión geométrica y usando
$(1-t)^{j+1}\le e^{-t(j+1)}\le 1/(1+t(j+1))$. Esto demuestra (4).
Sumando y descontando el orden aleatorio,
$$
 \begin{split}
       H(P)&=\sum_{j=0}^{s-1}h_j-\log(s!)\\
            &\le 2s\log n-\tfrac32\log(s!)+\tfrac s2\log(1+2s\lambda)\\
            &\le s\big(2\log n+\tfrac32-\tfrac32\log s
                                      +\tfrac12\log(1+8b/s)\big).   \tag{5}
 \end{split}
$$

### Suma de clases

Revelamos primero el vector $S$ de tamaños $s_i$ de los $m$ colores. Tiene
a lo sumo $\binom{a+m-1}{m-1}$ posibles valores. Fijado $S$, usamos la
subaditividad de la entropía para los conjuntos de celdas de cada color no
vacío y aplicamos (5) con $b_i$ la esperanza condicional de sus conflictos.
Se tiene $\sum_i s_i\log s_i\ge a\log(a/m)$ por convexidad, tomando
$0\log 0=0$. Además
$$
         \sum_{i:s_i>0} s_i\log(1+8b_i/s_i)
                 \le a\log(1+8\sum_i b_i/a).
$$
Otra aplicación de Jensen al quitar la condición sobre $S$ prueba (1).

## 2. Pocos conflictos no degenerados

Para todo $\alpha>0$, $C\ge1$ y $L>0$ existe $\rho>0$ tal que, para $n$
suficientemente grande, en cualquier soporte de $a\ge\alpha n^2$ celdas,
el número de asignaciones de hasta $Cn$ colores etiquetados con menos de
$\rho n^3$ conflictos en **rectángulos no degenerados** está acotado por
$$
                             n^a\exp(-Ln^2).                      \tag{6}
$$
En particular (6) también vale sin exigir propiedad en las líneas.

Para verlo, en las asignaciones con a lo sumo $\rho n^3$ conflictos en
líneas se aplica (2) a la ley uniforme de las asignaciones que se cuentan
y se usa $V\le 2\rho n^3$. Su logaritmo cardinal es como máximo
$$
       a\log n+\frac a2\log(1/n+2\rho/\alpha)+O_{\alpha,C}(n^2).
$$
Con $\rho$ suficientemente pequeño y luego $n$ grande, esto da (6) con
$L+1$. Por otra parte, si hay más de $\rho n^3$ conflictos en líneas, hay
más de $\rho n^3/2$ en las filas o más de esa cantidad en las columnas.
En el primer caso, los grupos de un mismo color en una misma fila y de
tamaño menor que $\rho n/2$ generan a lo sumo $\rho n^3/4$ de los
conflictos de fila, pues la suma de sus tamaños es a lo sumo $n^2$.
Se requieren entonces por lo menos $\rho n^2/2$ celdas en grupos grandes.
En cada fila se especifica una lista de a lo sumo $2/\rho$ colores de esos
grupos, se marcan las celdas que los integran y se da para cada una su
índice en la lista. Las demás se codifican con la paleta entera. Incluido
el caso de las columnas por simetría esto cuesta a lo sumo
$$
                  (a-\rho n^2/2)\log n+O_{\rho,C}(n^2)
$$
en logaritmo. Para $n$ grande también da (6) con $L+1$, y sumando queda
probada la afirmación.

## 3. Muchas familias con conflictos hereditarios

Fijemos una tabla propia arcoíris de orden $n$ con soporte $A$ de tamaño
$a\ge\delta n^2$, y a lo sumo $Cn$ colores. En un giro escribimos
$$
          e=(x,v),\quad f=(u,y),\quad h=(x,y),\quad h'=(u,v),
          \qquad T(e)=T(f)=i,\quad T(h)=j .
$$
Las tres primeras posiciones están ocupadas y $h'$ es un hueco. En una
familia de giros las posiciones son distintas dentro de cada uno de los
cuatro papeles por separado.

Fijemos $0<\epsilon<\delta$, $k\ge1$ y $s=\lceil a-\epsilon n^2\rceil$.
Permitimos los tipos con $k$ valores de [giros equilibrados](giros_equilibrados.md)
y la prohibición previa de hasta $\gamma n^3$ giros para una constante
$\gamma>0$ suficientemente pequeña en función de $\epsilon,C,k$.

**Proposición.** Existen constantes $K,\gamma>0$ dependientes sólo de
$\epsilon,C,k$ tales que para $n$ suficientemente grande hay al menos
$(n/K)^s$ familias admisibles de tamaño exactamente $s$. Fijados además
$\alpha>0$ y $L>0$, salvo una fracción a lo sumo $\exp(-Ln^2)$ de las
familias admisibles de ese tamaño, en **cada** subfamilia de tamaño
$\ge\alpha n^2$ se cumple lo siguiente.

* Al asignar a las posiciones $h$ el color $i$ de su giro hay por lo menos
  $\rho n^3$ pares de opuestos con color repetido en rectángulos completos
  de esas mismas posiciones.
* Vale lo mismo al asignar a los huecos $h'$ el color $i$. Las dos
  asignaciones son propias por la inyectividad en los papeles $e,f$.

Aquí $\rho>0$ puede depender también de $\alpha,L$. Además se puede imponer
simultáneamente la misma conclusión para cualquier lista prefijada de hasta
$\exp(O(n^2))$ reglas de forma siguiente. Se elige uno de los cuatro papeles,
y se asigna a la posición en ese papel un símbolo de una paleta de tamaño
$O(n)$ mediante una función fija del giro. Se exige que posición y símbolo
determinen el giro salvo multiplicidad acotada. En esta extensión las cotas
implícitas y de multiplicidad entran en la dependencia de $\rho$, y la
asignación no tiene por qué ser propia. Por ejemplo se puede dar el color
$j$ a $e$, pues con $e$ y $j$ se recupera $h$ por la fila de $e$, y después
$f$. También sirve dar $j$ a $f$.

### Número de familias

Por el [emparejamiento fraccionario](giros_equilibrados.md) disponemos de
pesos $w_\omega\le B/n$ sobre los giros permitidos, con cargas a lo sumo
uno en los vértices de los cuatro papeles y masa al menos
$a-\epsilon n^2/10$. Basta tomar $\nu<\epsilon/110$ en el apartado 3 de
esa nota y su constante de prohibiciones. Tomemos un entero $Q$ suficientemente
grande en función de $\epsilon$ y luego $n$ suficientemente grande.
Muestreamos independientemente cada giro con probabilidad $Qw_\omega$.

El número muestreado tiene varianza a lo sumo $Qn^2$ y esperanza al menos
$Q(a-\epsilon n^2/10)$. Por Chebyshev con probabilidad tendente a uno supera
$Q(a-\epsilon n^2/5)$. Cada grado tiene media y varianza a lo sumo $Q$,
por lo que los excesos sobre $Q$ suman en esperanza a lo sumo $4n^2\sqrt Q$.
Por Markov, con probabilidad al menos $1/2$ para $n$ grande se pueden borrar
aristas dejando grado máximo a lo sumo $Q$ y al menos
$Q(a-\epsilon n^2/2)$ aristas. Se ha usado que $Q$ es suficientemente grande
para que $4\sqrt Q/(3\epsilon Q/10)<1/4$.

Por la [regularización con copias y Pippenger–Spencer](giros_equilibrados.md),
el hipergrafo lineal de cuatro papeles resultante admite una coloración de
aristas en como máximo $(1+\epsilon/4)Q$ emparejamientos, aumentando el
umbral fijo para $Q$ si es necesario. Alguno supera $a-\epsilon n^2$ y se
puede recortar a tamaño $s$. Cada familia concreta de ese tamaño tiene
probabilidad a lo sumo $(QB/n)^s$ de estar contenida en la muestra inicial.
Por unión hay por lo menos $\tfrac12(n/(QB))^s$ familias, como se quería.

### Subfamilias

Sea $b\ge\alpha n^2$ y fijemos una regla de la extensión con multiplicidad
a lo sumo $D$. Una subfamilia de tamaño $b$ determina su soporte en ese
papel y una asignación de símbolos en él. Si tiene menos de $\rho n^3$
conflictos no degenerados, para ese soporte existen por (6) a lo sumo
$n^b\exp(-L'n^2)$ posibles asignaciones, donde $L'$ será una constante
suficientemente grande. Soporte y asignación permiten recuperar la
subfamilia salvo a lo sumo $D^b$ elecciones. Se completa a tamaño $s$
escogiendo las demás posiciones en ese papel y uno de a lo sumo $O_C(n)$
giros por posición. Esto último vale para cualquiera de los cuatro papeles,
por la propiedad de las líneas de $T$.

Aun sumando sobre reglas, dos soportes y tamaños, el número de familias
excepcionales es a lo sumo
$$
               n^s\exp\big(-L'n^2+O(n^2)\big)
$$
con constante en el error independiente de $L'$. Dividir por $(n/K)^s$
y escoger $L'$ grande prueba la proposición. $\square$

La conclusión cubre, por ejemplo, particiones arbitrarias de una familia
en un número acotado de trozos, pues alguna parte seguirá teniendo tamaño
lineal en $n^2$. No garantiza que exista un conflicto entre posiciones que
mantengan sus **colores iniciales**. En particular la selección equilibrada
por sí sola no entrega una nueva tabla arcoíris.

## 4. Comprobaciones

El [verificador](verifica_entropia_giros.py) recorre leyes finitas de clases
de color, calcula las entropías condicionales de las celdas en orden
aleatorio y comprueba (3), la recurrencia de (4) y (5). También cuenta las
familias de tamaño pequeño en ejemplos cíclicos y verifica la recuperación
de los giros por los cuatro papeles señalados. La
[salida](verificacion_entropia_giros.txt) se obtiene con

~~~sh
python3 -B verifica_entropia_giros.py
~~~

La semilla es 81028659. Las verificaciones no se requieren para la prueba
asintótica.
