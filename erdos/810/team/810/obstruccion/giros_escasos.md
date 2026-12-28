# Giros con restricciones aleatorias de probabilidad del orden de $1/n$

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. El
[emparejamiento fraccionario](giros_equilibrados.md) permite conservar las
coberturas de los cuatro papeles al imponer restricciones en tres diferencias
aleatorias a la vez. Se incluyen clases de suma modular y se explica una
dificultad para reemplazarlas por sumas reales.

## 1. Enunciado

Sea $A\subseteq X\times Y$ la máscara de una tabla propia $T$ con $n$ filas,
$n$ columnas y paleta $I$ de a lo sumo $Cn$ colores. Todo rectángulo completo
no degenerado tiene cuatro colores distintos. Llamaremos giro a
$$
      e=(x,v),\quad f=(u,y),\quad h=(x,y),\quad h'=(u,v),
            \qquad T(e)=T(f)=i,\quad T(h)=j,\quad i\ne j.
$$
Así $x\ne u$, $y\ne v$ y $h'$ es un hueco. En una familia exigimos que
no se repita ninguna casilla en un mismo papel de los cuatro $e,f,h,h'$.

Elegimos tres grupos abelianos finitos $G_X,G_Y,G_I$ y un subconjunto
$D\subseteq G_X\times G_Y\times G_I$ de densidad $\theta$. Pueden variar
con $n$. Asignamos etiquetas $a_x,b_y,c_i$ en sus respectivos grupos,
independientes y uniformes para todos los índices de las tres partes.
Para el giro $\omega$ definimos
$$
        \Delta(\omega)=(a_x-a_u,b_y-b_v,c_i-c_j).                 \tag{1}
$$

**Teorema.** Sean $C\ge 1$, $k\ge1$ y $\epsilon>0$ fijos. Existen
$K,c,\gamma>0$, dependientes sólo de estos parámetros, tales que si
$\theta n\ge K$, con probabilidad tendente a uno existen al menos $c\theta n$
familias de giros con las siguientes propiedades.

1. Cada familia tiene por lo menos $|A|-\epsilon n^2$ giros.
2. Todos los giros satisfacen $\Delta(\omega)\in D$. Se puede exigir
   $\chi(e)=\chi(f)$ para tipos $\chi:A\to[k]$, y evitar en total una lista
   de a lo sumo $\gamma n^3$ giros prohibidos. Los tipos y la lista se fijan
   de antemano. Entre familias no se repite ningún giro.
3. Dada de antemano una partición de $D$ en $s=o(n)$ clases $D_\alpha$,
   en cada familia se puede imponer, escribiendo $m_\alpha$ para el número
   de sus giros en la clase correspondiente,
   $$
              \sum_\alpha\left|m_\alpha-
                     |A|\frac{|D_\alpha|}{|D|}\right|\le\epsilon n^2.
                                                                    \tag{2}
   $$

Las familias pueden indexarse aunque sean vacías si $|A|\le\epsilon n^2$.
La independencia de las etiquetas se exige antes de seleccionar las familias.
La conclusión no se aplica a una asignación arbitraria de esas etiquetas.

## 2. Cómo se comparten las seis coordenadas

A cada giro le corresponden tres parejas no ordenadas
$$
                      \{x,u\},\quad \{y,v\},\quad \{i,j\}.        \tag{3}
$$
Dos giros cuyas parejas difieran en las tres partes tienen vectores (1)
independientes y uniformes. En cada parte, aun cuando las dos parejas
compartan una letra, basta condicionar esa letra para obtener dos diferencias
uniformes independientes.

Entre giros incidentes en un mismo vértice del hipergrafo de los cuatro
papeles, cada pareja de (3) se repite a lo sumo dos veces. Para las filas y
columnas no hay repeticiones. En efecto, conocida una casilla en su papel y
la otra fila, las dos posiciones de la columna conocida determinan la marca
diagonal en esa columna, y por su color y la otra fila se recupera la
segunda marca diagonal. Lo mismo vale para la otra columna. En el caso de
la pareja de colores, dada una posición en cualquiera de los papeles y el
par **ordenado** $(i,j)$, se conoce el color de la diagonal y una de sus
marcas o bien se conocen las dos coordenadas que las identifican en ese
color. Sólo quedan las dos ordenaciones del par. En particular para cada
giro en esa suma local hay a lo sumo un giro distinto con el que no se ha
probado la independencia.

En toda la tabla cada pareja de (3) interviene en a lo sumo $2n$ giros.
Dadas las filas en su orden se puede elegir $h$ de a lo sumo $n$ maneras y
$f$ queda determinada, con lo cual también $e$. El argumento para las
columnas es simétrico. Dados $(i,j)$ en su orden se elige $h$ entre las
marcas de $j$ y sus dos coordenadas fijan $e,f$ en el color $i$.
Hay a lo sumo $n^3$ giros en total y los que usan una letra determinada
son $O_C(n^2)$, por la misma cuenta. Estas cotas también valen para
cualquier subfamilia prefijada.

## 3. Las cargas después de la restricción

Fijemos una precisión auxiliar $0<\eta<1/10$. Por el
[apartado 3 de giros equilibrados](giros_equilibrados.md) disponemos de
pesos $0\le w_\omega\le B/n$ sobre los giros permitidos por los tipos y la
lista, con cargas $\lambda_z\le1$ en los vértices de los cuatro papeles y
masa total $M\ge |A|-\eta n^2$. Basta escoger el parámetro $\nu$ de esa
nota con $11\nu\le\eta$ y tomar $\gamma=\nu/B$, con $B$ la cota constante
de esa sección. No se usa un grafo límite.

Sustituimos los pesos por
$$
             w'_\omega=\theta^{-1}w_\omega
                            1_{\{\Delta(\omega)\in D\}} .
$$
En cada vértice $z$ la carga nueva $\lambda'_z$ tiene media $\lambda_z$.
Por el recuento local y la cota $w'_\omega\le B/(n\theta)$ se tiene
$$
               \operatorname{Var}(\lambda'_z)
                   \le \frac{2B}{n\theta}\lambda_z.
$$
En efecto al calcular las covarianzas para cada primer giro sólo cuentan
ese mismo giro y a lo sumo otro. Se mayoran sus segundos factores por la
cota de peso. Así
$$
              \Phi=\sum_z |\lambda'_z-\lambda_z|,\qquad
              \mathbb E\Phi\le4 n^2\sqrt{2B/(n\theta)} .          \tag{4}
$$
Incluso para $n\theta$ constante se tiene $\Phi\le\mathbb E\Phi+o(n^2)$
con probabilidad tendente a uno. Para verlo, sea $N_l$ el número de giros
con diferencia en $D$ que usan una letra fija $l$ de las tres partes. Por
el recuento global y la independencia fuera de las coincidencias de (3),
$$
               \mathbb E N_l^2=O_C(n^4\theta^2+n^3\theta).
$$
Al volver a sortear la etiqueta de $l$, la variación de $\Phi$ es a lo sumo
$4B(N_l+\widetilde N_l)/(n\theta)$, con $\widetilde N_l$ el nuevo recuento.
La esperanza del cuadrado de este cambio es $O_{B,C}(n^2)$ si $n\theta\ge1$.
Sumando sobre las $O_C(n)$ letras, la desigualdad de Efron y Stein da
$\operatorname{Var}\Phi=O_{B,C}(n^3)$ y basta Chebyshev.

Para controlar (2), pongamos $\mu_\alpha=|D_\alpha|/|D|$ y sea
$M'_\alpha$ la masa de los pesos nuevos de esa clase. En todo el sistema
hay $O(n^4)$ parejas de giros, incluidas las diagonales, que compartan al
menos una pareja de (3). La probabilidad de que ambos estén en la clase
está acotada por $\theta\mu_\alpha$. De ahí
$$
      \mathbb E M'_\alpha=M\mu_\alpha,\qquad
      \operatorname{Var} M'_\alpha=O_B(n^2\mu_\alpha/\theta),\qquad
      \mathbb E\sum_\alpha|M'_\alpha-M\mu_\alpha|
                  =O_B(n\sqrt{s/\theta})=o(n^2).                 \tag{5}
$$
La última igualdad usa $s=o(n)$ y $n\theta\ge1$.

Tomando $K$ suficientemente grande en función de $B,\eta$, con probabilidad
tendente a uno tanto $\Phi$ como la suma final de (5) son menores que
$\eta n^2$. Trabajamos en ese suceso. El peso total es al menos
$M-\eta n^2$. Recortamos sucesivamente los excesos sobre uno en los cuatro
papeles y los excesos sobre $|A|\mu_\alpha$ en cada clase. El coste es a lo
sumo $2\eta n^2$ por (4), (5) y $M\le|A|$. Los pesos resultantes, denotados
por $v_\omega$, tienen masa al menos $|A|-4\eta n^2$.

## 4. Redondeo con una quinta parte

Para la clase $\alpha$ creamos
$$
       r_\alpha=\lceil|A|\mu_\alpha\rceil+
                            \lceil n\sqrt{n/s}\rceil
$$
plazas, que forman en conjunto una quinta parte de tamaño $|A|+o(n^2)$.
Cada $r_\alpha/n$ tiende a infinito uniformemente.
Ponemos $Q=n\theta/B$, tomando $B\ge1$. Retenemos cada giro
independientemente con probabilidad $Qv_\omega$ y le asignamos una plaza
uniforme de su clase, con independencia entre giros.

Todos los grados tienen media a lo sumo $Q$ y varianza a lo sumo $Q$.
Para los de la quinta parte se usa el recorte de cada clase y para todo
vértice se tiene una suma de Bernoulli independientes. Se retiran aristas
hasta que ningún grado supere $\Delta_0=\lceil Q\rceil$. El coste esperado
no supera $6n^2\sqrt Q$ para $n$ grande, sumando los excesos esperados
iniciales sobre los vértices de las cinco partes.

El hipergrafo de cuatro papeles era lineal. Para mantener la linealidad al
añadir la quinta parte basta suprimir un giro de cada pareja que comparta
uno de los cuatro primeros vértices y la nueva plaza. El número esperado de
tales parejas es a lo sumo $4n^2 Q^2/\min_\alpha r_\alpha=o(n^2Q)$, pues
$Q\le n$. Aquí se pueden contar todas las parejas anteriores a cualquier
supresión usando la independencia. Hay por tanto una elección de hipergrafo
lineal de grado máximo a lo sumo $\Delta_0$ con al menos
$$
                        Q(|A|-6\eta n^2)                         \tag{6}
$$
aristas, tras aumentar $K$ suficientemente y luego $n$.

Se aplica la [regularización del apartado 4 de giros equilibrados](giros_equilibrados.md)
en uniformidad cinco. Tomando un primo mayor que $\Delta_0+5$, en las copias
de cada vértice se añaden las rectas de tantas pendientes distintas como su
déficit hasta $\Delta_0$, con cinco abscisas fijas. No se supera el
codegrado uno. Por Pippenger y Spencer, para $\Delta_0$ mayor que un umbral
fijo en función de $\eta$, el número de emparejamientos de una coloración de
aristas es a lo sumo $(1+\eta)\Delta_0\le(1+3\eta)Q$. Basta aumentar $K$
una vez más. Restringimos a una copia inicial.

Cada emparejamiento tiene a lo sumo $|A|$ aristas. Por (6) al menos $Q/2$
de ellos tienen a lo menos $|A|-\epsilon n^2/2$ si $\eta<\epsilon/100$ y
$|A|\ge\epsilon n^2$. En efecto, de lo contrario el total no excedería
$(1+3\eta)Q|A|-Q\epsilon n^2/4$, usando la cota anterior del número de
emparejamientos como cantidad de casillas disponibles para la cuenta.
En cada emparejamiento grande se tiene $m_\alpha\le r_\alpha$ y por ello
$$
           \sum_\alpha |m_\alpha-|A|\mu_\alpha|
                \le |A|-\sum_\alpha m_\alpha+
                           2\sum_\alpha(r_\alpha-|A|\mu_\alpha)
                \le \epsilon n^2/2+o(n^2).
$$
Esto prueba (2) y el teorema con $c=1/(3B)$, completando el caso vacío
por separado. $\square$

## 5. Una alineación modular

Tomemos $G_X=G_Y=G_I=\mathbb Z/q$ y
$$
           D=\{(d,d,d):d\ne0\},\qquad \theta=(q-1)/q^3 .
$$
Se puede tomar $q=\lfloor\sqrt{n/(2K)}\rfloor$ para $n$ grande, y una
clase de (2) por cada $d\ne0$. Se define la suma de una marca como
$$
                    s(x,y)=a_x+b_y+c_{T(x,y)} .
$$
Para todos los giros de cada familia se cumple
$$
       s(e)=s(f)=s(h),\qquad a_x+b_y+c_i=s(h)+d\ne s(h).          \tag{7}
$$
Por tanto se puede dividir la familia según la suma común, con a lo sumo
$\epsilon n^2$ pérdidas en cada papel activo al sumar sobre todas las
clases. Al recolorear $h$ con $i$ en vez de $j$, sus proyecciones fila-color
y columna-color pertenecen a la clase inicial de suma $s(h)$ gracias a
$e,f$. En cambio **ninguna de las nuevas ternas tiene la suma de su clase**.
Los incrementos no nulos se reparten casi uniformemente en el sentido de
(2). Los huecos opuestos siguen sin repetirse en el conjunto de clases de
cada familia.

Otra elección toma sólo el grupo de los colores no trivial, de orden
$\lfloor n/K\rfloor$, y exige $c_i=c_j$. En ese caso se obtienen
recoloraciones que respetan una partición aleatoria de la paleta con
tamaño medio de clase acotado. Este último aserto se refiere al tamaño
medio calculado incluyendo las clases vacías.

## 6. Una limitación sobre los reales

Para etiquetas reales acotadas por $L$ en valor absoluto, supongamos que en
una familia de tamaño $|A|-r$ se tiene la primera igualdad de (7) en los
reales. Entonces
$$
             \sum_{\omega}(a_x+b_y+c_i-s(h))^2\le 36 L^2 r .      \tag{8}
$$
En efecto fijado $s=s(h)$ se separa el cuadrado en tres funciones de parejas
$$
 \begin{split}
   P_s(a,b)&=(a+b-s)^2,\\
   Q_s(a,c)&=2ac+c^2-2sc,\\
   R_s(b,c)&=2bc .
 \end{split}
$$
Evaluadas en $(a_x,b_y),(a_x,c_i),(b_y,c_i)$ suman el cuadrado de (8).
Se pueden sumar sobre los papeles $h,e,f$ respectivamente por la primera
igualdad de (7). Las sumas sobre todas las marcas originales de su clase
darían cero en conjunto. Cada papel omite en total $r$ marcas y las tres
funciones están acotadas en valor absoluto por $25L^2,9L^2,2L^2$
respectivamente. Esto demuestra (8).

Si la densidad es positiva y la precisión suficientemente pequeña, una
fracción positiva de los giros del apartado 5 necesariamente incumple la
igualdad real de las tres sumas al elegir representantes $0,\ldots,q-1$.
En efecto, por (2) hay al menos $|A|/3-2\epsilon n^2$ giros cuyo incremento
tiene distancia al cero modular por lo menos $q/4$. Si se descartan los
$r'$ giros en que falla la igualdad real, los que queden de esos incrementos
aportan al menos $q^2/16$ cada uno al lado izquierdo de (8), mientras el
derecho no supera $36q^2(\epsilon n^2+r')$. Esto da la afirmación para
$\epsilon$ suficientemente pequeña en función de la densidad.

La estimación explica una diferencia con las sumas sobre un intervalo. El
teorema no demuestra que la tabla recoloreada sea arcoíris ni que sea una
subtabla de grupo. Sigue abierta la deducción de una contradicción en el
810 general.

## 7. Comprobaciones finitas

En las [tablas de órdenes siete y once](potencias_giros.md) se puede hacer
que **todas** las sumas iniciales sean cero módulo el orden, con etiquetas
respectivas $(a_x,b_y,c_i)=(x,4y,2i)$ y $(x,9y,i)$. Los giros de paso uno
cubren cada papel activo exactamente una vez, y ninguno tiene incremento
cero. Para los representantes en el intervalo $[0,n-1]$ las tres sumas
iniciales son iguales como enteros en 8 de los 21 giros de la primera
tabla y en 26 de los 55 de la segunda. No se afirma (2) para estas
etiquetas deterministas.

El [programa](verifica_giros_escasos.py) comprueba estas familias y otras
dos, las multiplicidades del apartado 2 y los segundos momentos locales
para tres módulos. También verifica la identidad del apartado 6 con 400
elecciones de etiquetas y recortes de las familias. La semilla es 81028634.
La [salida](verificacion_giros_escasos.txt) se obtiene con

~~~sh
python3 -B verifica_giros_escasos.py
~~~

La prueba asintótica no depende de la verificación.
