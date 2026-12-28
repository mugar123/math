# Emparejar también los huecos que sobran

28 de diciembre de 2026. Extensión del argumento de [giros equilibrados](giros_equilibrados.md) para el problema 810. El objeto nuevo es una involución sin puntos fijos sobre casi todo un tablero. Entre dos celdas que se intercambian se conserva la etiqueta del color de las otras dos esquinas. Las frecuencias de esas etiquetas en cada fila y cada columna se controlan simultáneamente.

## 1. Enunciado

Consideramos una sucesión de tablas propias de lado $n$ con a lo sumo $Cn$ colores, $C\ge 1$ fijo, y con cuatro colores distintos en todo rectángulo lleno no degenerado. Escribimos $A_n$ para la máscara de las marcas, vistas como posiciones. Para dos marcas distintas $e=(x,v),f=(u,y)$ de igual color, escribimos $h(e,f)=(x,y)$ y $h(f,e)=(u,v)$. Llamamos **cruces** a estas dos posiciones. La pareja de marcas es no ordenada. Si uno de los cruces está ocupado la llamamos mixta y la orientamos $e\to f$ cuando $h(e,f)$ es el ocupado. El otro cruce es un hueco. En las parejas restantes los dos cruces son huecos.

Supongamos primero que $A_n$ tiende en norma de corte normalizada a una constante $p>0$. Se sabe que $p\le 1/2$ por la [cota local](../orquestador/graphon.md).

**Teorema, caso de densidad constante en el límite.** Dados $\epsilon>0$ y un número fijo $k$ de tipos, para todo $n$ suficientemente grande hay al menos $cn$ familias de parejas de marcas, con $c>0$ independiente de $n$, con las siguientes propiedades.

1. No se repite pareja, ni siquiera entre familias. Se pueden prescribir tipos arbitrarios $\chi:A_n\to [k]$ y exigir $\chi(e)=\chi(f)$ en cada pareja. Se pueden prohibir previamente hasta $\gamma n^3$ parejas arbitrarias, con $\gamma>0$ independiente de $n$.
2. En cada familia todas las posiciones de los cruces son distintas. Salvo a lo sumo $\epsilon n^2$ posiciones del tablero, cada posición es un cruce.
3. En cada familia cada marca sale en a lo sumo una pareja mixta y entra en a lo sumo una pareja mixta. Interviene además en a lo sumo $\lceil 1/p\rceil-2$ parejas de dos huecos.
4. Por familia, salvo a lo sumo $\epsilon n^2$ marcas, cada marca sale y entra una vez en parejas mixtas e interviene en $\lfloor 1/p\rfloor-2$ o $\lceil 1/p\rceil-2$ parejas de dos huecos.

El caso $p=1/d$ con $d$ entero merece atención. Asignemos a cada cruce el color común de las dos marcas. Una marca $(x,v)$ del color $i$ contribuye cada vez con una aparición de $i$ en la fila $x$ y otra en la columna $v$. Por tanto la tabla de los cruces tiene, en cada línea, a lo sumo $d$ apariciones de cada color originalmente presente y ninguna de cualquier otro. Salvo a lo sumo $\epsilon n^2$ incidencias originales fila-color y otras tantas incidencias columna-color, la multiplicidad es exactamente $d$. La tabla cubre al menos $(1-\epsilon)n^2$ posiciones. Sobre las marcas de cada color, las parejas mixtas forman un grafo dirigido con grados de entrada y salida uno salvo excepciones, y las de dos huecos un grafo simple no dirigido de grado $d-2$ salvo excepciones. En $d=3$ este último es un emparejamiento.

### Forma local

Identificamos las máscaras con funciones en la cuadrícula uniforme del cuadrado unidad y suponemos que $A_n$ converge en norma de corte a $W$, con $0\le W\le 1/2$ casi en todas partes. Se permite reordenar antes las filas y columnas. Sea $W_n$ el promedio de $W$ en las celdas de la cuadrícula. Fijemos $\tau>0$ con $\tau<1/2$ y $\mu\{W=\tau\}=0$, donde $\mu$ es la medida de Lebesgue. Definimos
$$
      D=\{W_n\ge\tau\},\qquad \lambda=W_n1_D,\qquad A=A_n1_D .
$$
En adelante se identifican máscaras y conjuntos de posiciones.

**Teorema local.** Valen las cuatro conclusiones con los cambios siguientes. Todas las marcas utilizadas son de $A$ y todos los cruces están en $D$. En el punto 2 se cubre $D$ salvo a lo sumo $\epsilon n^2$ posiciones. En los puntos 3 y 4 las marcas son las de $A$ y en las cotas para $e$ se sustituye $p$ por $\lambda(e)$. Se permiten familias vacías indexadas si $|D|\le\epsilon n^2$.

Las constantes positivas $c,\gamma$ del enunciado local pueden depender de $W,\tau,C,k,\epsilon$. En el caso constante se toma $\tau=p/2$. Es posible escoger $\tau$ tan pequeño como se desee entre los que cumplen la hipótesis, pues sólo hay una cantidad numerable de niveles de medida positiva. Entonces la parte de las marcas originales que se deja fuera tiene tamaño a lo sumo $(\tau+o(1))n^2$, por la convergencia de corte y de los indicadores de los niveles.

## 2. Pesos simétricos con cuatro marginales prefijadas

Para cada pareja admisible asignaremos un peso $w_{ef}=w_{fe}$ entre cero y $B/n$, con $B$ constante. De momento no imponemos las prohibiciones adicionales. Escribimos $w=0$ fuera de las parejas distintas del mismo color y tipo. Definimos los siguientes cuatro vectores, usando parejas **ordenadas** en las sumas
$$
 \begin{split}
   q_z &= \sum_{e,f:\ h(e,f)=z} w_{ef}, \\
   t_e &= \sum_{f} w_{ef},\\
   r_e &= \sum_f w_{ef}\,A(h(e,f)),\\
   s_e &= \sum_f w_{ef}\,A(h(f,e)).
 \end{split}
$$
El vector $q$ está en todo el tablero y los otros tres en $A$. Las normas $\ell^1$ de la nota son sumas sin normalizar.

**Lema.** Dado $\eta>0$ se puede tomar $B$ fijo de forma que, para todo $n$ suficientemente grande, existan pesos con
$$
  \|q-1_D\|_1+
  \|t-1/\lambda\|_1+
  \|r-\mathbf1\|_1+
  \|s-\mathbf1\|_1\le\eta n^2.                                  \tag{1}
$$
En el segundo sumando el recíproco sólo se toma sobre las marcas de $A$.

**Prueba.** La suma de normas es el máximo del producto escalar del vector de errores contra una prueba $(F,a,b,c)$ con todas las entradas en $[-1,1]$. El conjunto permitido de pesos es un producto de intervalos sobre parejas no ordenadas y los errores son afines en los pesos. Por el teorema minimax finito basta, para cada prueba dada, lograr que el producto escalar sea a lo sumo $\eta n^2$, con una misma cota $B$ fijada de antemano.

Sea $0<\theta<\min(\tau/2,1/10)$, que haremos suficientemente pequeño en función de $\eta,\tau$. Al promediar una matriz $H$ por clases de una partición $\mathcal P$ de las filas, para cada columna por separado, escribimos $H_{\mathcal P}$. Podemos tomar una partición inicial $\mathcal P_0$ de tamaño acotado tal que, para cualquier refinamiento $\mathcal P$ de tamaño acotado independientemente de $n$,
$$
                    \|A_{\mathcal P}-\lambda\|_1\le\theta^3 n^2    \tag{2}
$$
para $n$ suficientemente grande en función de la cota del tamaño. En efecto $W_n\to W$ en $L^1$, luego $1_D\to1_{\{W\ge \tau\}}$ en $L^1$ por la condición sobre $\tau$. Por aproximación del indicador límite mediante combinaciones finitas de indicadores de rectángulos se sigue $\|A-\lambda\|_{\square}=o(1)$ en norma de corte normalizada. Para $K=|\mathcal P|$ se tiene
$$
     n^{-2}\|(A-\lambda)_{\mathcal P}\|_1\le 2K\|A-\lambda\|_\square
$$
al separar las columnas según el signo en cada clase. Además $\lambda$ tiende en $L^1$ a $W1_{\{W\ge\tau\}}$. Aproximamos esa función por una matriz escalonada fija sobre intervalos con error $<\theta^3/8$, y redondeamos los extremos de sus intervalos al borde de la cuadrícula más cercano. Sus intervalos en filas dan $\mathcal P_0$. Para cualquier refinamiento, por contracción del promedio en $\ell^1$,
$\|\lambda_{\mathcal P}-\lambda\|_1$ es a lo sumo dos veces el error total de la aproximación de $\lambda$. Esto prueba (2).

Usamos ahora el [lema de energía de giros equilibrados, §2](giros_equilibrados.md). Para concretar los parámetros, escribimos $d=A_{\mathcal P}$ y dividimos $[\theta,1]$ en $L$ intervalos de longitud a lo sumo $\theta^2$, con extremo izquierdo $\beta$ en cada uno. Dentro de cada clase $S$ de filas se agrupan las marcas $e$ con $d(e)\ge\theta$ por intervalo, color y tipo. Sea
$$
                  \rho=\theta^2/(CLk).
$$
Para cada grupo $M$ de tamaño $m\ge \rho |S|$ ponemos
$$
                   w_{ef}=1/(\beta m)\qquad(e,f\in M),
$$
incluida provisionalmente la diagonal. Las otras parejas reciben peso cero. Se omiten a lo sumo $\theta n^2$ marcas por baja densidad y $\theta^2 n^2$ por grupos pequeños.

El lema de energía se aplica partiendo de $\mathcal P_0$ con precisión $\theta$ y umbral de densidad $\theta$. Se ha disminuido $\rho$ respecto de la elección de esa nota. En su prueba la cota máxima de la matriz de pesos sigue siendo $1/(\rho\theta)$, el umbral de incremento por ronda es $(\theta^2\rho/2)^2$ y cada color sigue con norma de Frobenius a lo sumo $\sqrt{KLk}/\theta$. Así tanto el nuevo $\rho$ como la partición inicial sólo afectan a la cota fija $K_0$ para el número de clases. Con la forma
$$
   \Phi(H;u,v)=\sum_{e,f} w_{ef}\,H(h(e,f))u(e)v(f)
$$
se obtiene una partición $\mathcal P$ de tamaño a lo sumo $K_0$ que satisface a la vez
$$
 \begin{split}
 |\Phi(F-F_{\mathcal P};1,1)|&\le 2\theta n^2,\\
 |\Phi(A-d;b,1)|,\quad |\Phi(A-d;1,c)|&\le 2\theta n^2 .
 \end{split}                                                     \tag{3}
$$
Se usan las cinco pruebas no negativas con $F$ sustituida por $(1+F)/2$ y con $b,c$ por sus respectivas partes positiva y negativa. Se puede imponer (2) pues $K_0$ no depende de la prueba ni de $n$.

Verificamos las cuatro estimaciones para los pesos provisionales.

* Para $t$ cada marca conservada tiene carga $1/\beta$. Como $1\le d(e)/\beta\le1+\theta$,
$$
 |1/\beta-1/\lambda(e)|
      \le \theta/\tau+|d(e)-\lambda(e)|/(\theta\tau).
$$
En las marcas omitidas se pierde a lo sumo $1/\tau$ por marca. Así $\|t-1/\lambda\|_1\le4\theta n^2/\tau$.
* Para $r$ se tiene $\langle b,r\rangle=\Phi(A;b,1)$. Al reemplazar $A$ por $d$, cada marca conservada $e$ tiene por coeficiente en esta suma un promedio de $d(f)/\beta$ sobre su grupo, entre uno y $1+\theta$. Con (3) y las omisiones, $|\langle b,r-\mathbf1\rangle|\le5\theta n^2$. Para $s$ se intercambian $e,f$ usando simetría y se aplica la otra prueba de (3), con el mismo error para $c$.
* Para $q$ sustituimos $F$ por $F_{\mathcal P}$ en $\Phi(F;1,1)$, con el primer coste de (3). La suma proyectada es $\sum_{f\ \mathrm{conservada}}F_{\mathcal P}(f)/\beta_f$. Agregar las marcas de grupos pequeños cuesta a lo sumo $\theta^2 n^2/\theta$. En cada clase $S$ y columna de densidad $d\ge\theta$ hay $|S|d$ marcas. Su aporte tras la agregación difiere del de $\sum_{d(z)\ge\theta}F(z)$ en a lo sumo $\theta |S|$ por clase y columna. Por (2) la diferencia simétrica de $\{d\ge\theta\}$ y $D$ tiene tamaño a lo sumo $\theta^2 n^2$, pues $\lambda$ es cero o al menos $\tau>2\theta$. Queda $|\langle F,q-1_D\rangle|\le5\theta n^2$.

Quitamos las clases de menos de $\sigma n$ filas, con $\sigma=\theta^2/K_0$. Pierden peso ordenado total a lo sumo $K_0\sigma n^2/\theta=\theta n^2$. En las demás clases los pesos cumplen la cota $B/n$ para $B=1/(\theta\rho\sigma)$. Quitamos la diagonal, de peso total a lo sumo $Bn\le\theta n^2$ para $n$ grande. El cambio total en los cuatro productos escalares no supera $8\theta n^2$. Tomando $\theta<\eta\tau/40$ se prueba el lema por minimax. $\square$

## 3. De los pesos a las familias

Suprimimos primero las parejas con algún cruce fuera de $D$, cuyo peso **no ordenado** total es a lo sumo $\eta n^2$ por (1). También suprimimos las prohibidas. Tomando $\gamma=\eta/B$ se pierde en ellas a lo sumo otro $\eta n^2$. Suprimir una pareja de peso $w$ cambia la suma de las cuatro normas en a lo sumo $8w$. Por tanto el error de (1) es ahora a lo sumo $17\eta n^2$.

En las parejas que quedan sólo pueden aparecer los dos tipos descritos en el apartado 1. Para cada marca $e$ definimos
$$
  l_e=1/\lambda(e)-2\ge 0,\qquad a_e=\lfloor l_e\rfloor,
       \quad b_e=\lceil l_e\rceil.
$$
El grado ponderado en parejas de dos huecos es $u_e=t_e-r_e-s_e$. En lugar de (1) tenemos
$$
 \|q-1_D\|_1+\|u-l\|_1+
 \|r-\mathbf1\|_1+\|s-\mathbf1\|_1\le34\eta n^2.                   \tag{4}
$$
Reducimos pesos hasta que $q_z,r_e,s_e\le1$ y $u_e\le b_e$. Basta recorrer sucesivamente las restricciones y retirar el exceso donde lo haya. Las cantidades sólo bajan y el peso total retirado es a lo sumo la suma de los excesos iniciales, que no supera el lado izquierdo de (4). Cada unidad de peso toca cuatro coordenadas en (4). Queda el error de (4) acotado por $170\eta n^2$.

Hacemos un vértice por cada cruce posible en $D$, dos por cada marca para las dos orientaciones mixtas y $b_e$ vértices adicionales por marca para las parejas de dos huecos. En las parejas mixtas los vértices correspondientes son los dos cruces y la salida de una marca y entrada de la otra según su orientación. Para las parejas de dos huecos, para cada marca $e$ repartimos la masa $u_e$ en orden entre sus $b_e$ plazas, llenando hasta uno antes de empezar otra. Se divide un peso si es necesario. Para una pareja de peso positivo, las elecciones de plazas en sus dos extremos se acoplan, por ejemplo, con la ley producto de las proporciones asignadas a esa pareja en cada extremo. Una realización da los dos vértices de cruces y una plaza de cada marca.

Son obligatorios todos los vértices de cruces, las dos plazas mixtas por marca y las primeras $a_e$ plazas de dos huecos. Si su número es $N_0$, la suma de sus cargas es al menos $N_0-170\eta n^2$. En efecto, la pérdida en las primeras $a_e$ plazas de una marca es $(a_e-u_e)_+\le |l_e-u_e|$. Todas las cargas, incluidas las de las plazas no obligatorias, están entre cero y uno.

Sea $Q=n/B$. Independientemente para cada pareja no ordenada se la elige con probabilidad $Qw_{ef}$. Si se elige una de dos huecos se sortea **una sola** realización de sus dos plazas según la ley descrita. Así no se repite ninguna pareja. Obtenemos un hipergrafo 4-uniforme lineal. Dos cruces fijan la pareja y dos marcas también. Conocidos una marca y un cruce de su pareja, éstos comparten una sola coordenada, y la otra coordenada del cruce determina la otra marca por el color. Las plazas separadas de una misma marca nunca están juntas en una arista.

En cada vértice el grado es una suma de Bernoulli independientes de media igual a $Q$ veces su carga. Las cotas de Chernoff y una unión sobre $O_\tau(n^2)$ vértices dan una realización en que todos los grados distan de su media a lo sumo $Q^{2/3}$. El grado máximo es a lo sumo $\Delta=\lceil Q+Q^{2/3}\rceil$. Por el teorema de Pippenger y Spencer, con la [regularización sobre copias del §4 de giros equilibrados](giros_equilibrados.md), las aristas se dividen en $(1+o(1))Q$ emparejamientos. La regularización no necesita que las aristas respeten un orden fijo de las cuatro posiciones.

Sumando sobre los emparejamientos, el número total de vértices obligatorios sin cubrir, con multiplicidad por emparejamiento, es a lo sumo
$$
              (170\eta+o(1))Q n^2,
$$
ya que $N_0=O_\tau(n^2)$. Fijamos $\eta<\epsilon/1000$. Al menos $Q/2$ emparejamientos tienen como máximo $\epsilon n^2$ faltas. Cada uno cumple los cuatro puntos del teorema local. Esto prueba también la versión constante. $\square$

## 4. Lo que queda al comparar familias

En una posición del tablero el color asignado por la pareja que la cubre no se repite entre familias. En efecto, conocer la posición y ese color determina cada una de las dos marcas por incidencia con su fila y su columna. La [cota de prismas](../orquestador/prismas.md) permite además imponer para una cantidad fija de familias que los colores originales de las posiciones ocupadas intercambiadas con cada hueco sean todos distintos, igual que para las familias únicamente mixtas.

La multiplicidad de un hueco sin distinguir colores puede ser grande. En el caso de límite constante y $b$ familias buenas, el número medio de apariciones de un hueco en una pareja mixta es
$$
               b\left(\frac{p}{1-p}+O(\epsilon)+o(1)\right).
$$
En efecto cada familia usa en parejas mixtas tantos huecos como marcas cubiertas por cruces, entre $|A_n|-\epsilon n^2$ y $|A_n|$. Los demás huecos, salvo los no cubiertos, se emparejan entre sí. Las posiciones repetidas no proporcionan por sí solas una contradicción. La propiedad arcoíris sólo se ha exigido a la tabla inicial, y no está demostrada para una descomposición de la tabla de los cruces en tablas propias.

## 5. Verificación y límite de la recoloración

En orden 18, con índices módulo 18, pongamos
$$
     X=(0,16,12,17,10,14),\qquad Y=(0,9,16,8,6,3).
$$
Para cada $i$ se da ese color a las seis marcas $(X_a+i,Y_a+i)$, con $0\le a\le5$. Es una tabla de densidad $1/3$ del [modelo por traslaciones](../construccion/transversales.md), usando la diferencia de las coordenadas. Para la familia seleccionamos, por cada color $i$, las seis parejas mixtas dadas por las flechas de $a$ a $a+1$ módulo seis y las tres parejas de dos huecos $\{0,3\},\{1,5\},\{2,4\}$ en índices de la misma lista. Esta selección alcanza las conclusiones de cobertura y multiplicidad **sin excepciones**.

Si se da a cada uno de los cruces el color de la pareja, las tres capas de cruces activos, sus huecos opuestos y los huecos restantes dan tablas propias con los mismos conjuntos de colores en todas las líneas que la original. Pero en la primera capa las posiciones $(17,6)$ y $(10,3)$ reciben ambas el color cero, y $(17,3),(10,6)$ también están ocupadas. Así la recoloración de las posiciones activas no conserva necesariamente la condición de rectángulos aunque las multiplicidades sean exactas.

El [verificador](verifica_giros_completos.py) comprueba esta familia y otra de orden 12, en la que sí se conserva la condición de rectángulos en las tres capas. En 80 recortes comprueba además la linealidad, las identidades de las cargas, el coste del recorte de pesos, el reparto de plazas y su acoplamiento producto, mediante aritmética exacta. La semilla es 8102846 y la [salida](verificacion_giros_completos.txt) se obtiene con

~~~sh
python3 -B verifica_giros_completos.py
~~~

El verificador no se usa en la prueba asintótica.
