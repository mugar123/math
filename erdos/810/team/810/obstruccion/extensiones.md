# Dos principios de extensión para la abundancia cúbica en grupos finitos

Nota interna del 27 de diciembre de 2026. Usamos el lema (4) de [mezcla.md](mezcla.md).

Para un grupo finito $G$ escribamos

$$
 S_G(f)=\mathbb E_{x,x',z\in G}
 f(x,zx) f(x',zx') f(x,zx') f(x',zx)
$$

con variables independientes. Una familia de grupos tiene la propiedad considerada si para todo $d>0$ existe $c(d)>0$ tal que $S_G(1_E)\ge c(d)$ para todo miembro y toda parte $E\subset G^2$ de densidad al menos $d$. Se permiten los casos degenerados $x=x'$. Su contribución es a lo sumo $1/|G|$, de modo que desaparece para órdenes crecientes. La propiedad siempre se puede extender a los miembros de orden acotado de una familia usando $S_G(1_E)\ge d/|G|$.

Son ejemplos todas las familias abelianas, por el teorema 6 de [Solymosi](https://arxiv.org/abs/1309.0133), y las sucesiones cuya dimensión mínima de representación no trivial tiende a infinito, por [mezcla.md](mezcla.md).

## 1. Extensiones escindidas

**Proposición.** Si $G=N\rtimes Q$ y las familias de $N$ y de $Q$ tienen la propiedad, también la tiene la familia de $G$. No se impone condición a la acción de $Q$ sobre $N$.

Tomemos representantes de $Q$ dentro de $G$ mediante la escisión. Para $a,b\in N$ consideremos en $Q^2$ el conjunto de $(r,u)$ con $(ar,bu)\in E$. Su densidad esperada es al menos $d$, y con probabilidad al menos $d/2$ tiene densidad al menos $d/2$. Aplicando la hipótesis en $Q$ y promediando se sigue que para un triple uniforme $(r,s,t)\in Q^3$ el conjunto

$$
 F_{r,s,t}=\{(a,b)\in N^2: (av,bw)\in E\text{ para todos }v\in\{r,s\},\ w\in\{tr,ts\}\}
$$

tiene densidad media al menos $\rho=(d/2)c_Q(d/2)$. En una proporción al menos $\rho/2$ de los triples esa densidad es al menos $\rho/2$.

Para tales triples apliquemos la hipótesis de $N$ al conjunto

$$\{(a,t^{-1}bt):(a,b)\in F_{r,s,t}\}\subset N^2.$$

Se obtiene una proporción al menos $c_N(\rho/2)$ de triples $(a,a',k)\in N^3$ con las cuatro parejas de filas $a,a'$ y columnas $ka,ka'$ en este último conjunto. En el grafo original esto aporta las cuatro celdas con filas $ar,a's$ y columnas $tka r,tka's$. La diagonal lleva el mismo producto $tk$ en ambas celdas. La aplicación

$$
 (r,s,t,a,a',k)\longmapsto (ar,a's,tk)
$$

es una biyección de $Q^3\times N^3$ sobre $G^3$. Por tanto $S_G(1_E)\ge (\rho/2)c_N(\rho/2)$, como se quería.

## 2. Núcleo de dimensión de representación creciente, sin exigir escisión

**Proposición.** Sean $N\trianglelefteq G$ y $Q=G/N$ en una sucesión de grupos finitos. Si $D_N\to\infty$ y los cocientes $Q$ tienen la propiedad de abundancia cúbica, también la tienen los grupos $G$.

Si los cocientes tienen orden acotado, basta elegir una pareja de clases laterales que soporte densidad $d$ y aplicar [mezcla.md](mezcla.md) en el núcleo. Una comprobación directa usa un par $r,u$ de clases laterales, representantes $R,U$ y celdas $(R x,U y)$ con $x,y\in N$. La etiqueta de grupo de la celda es $U y x^{-1}R^{-1}$, y el peso de los tres parámetros en las clases laterales fijadas se pierde por un factor $|Q|^{-3}$. Por subsucesiones basta tratar el caso $|Q|\to\infty$.

Para $r,u\in Q$ escribiremos $X_r,Y_u,Z_{u r^{-1}}$ para las fibras de la proyección a $Q$ en filas, columnas y colores. Todas tienen tamaño $|N|$. Escribiremos $f=1_E$ y $f_{ru}$ para su restricción a $X_r\times Y_u$.

**Dos aproximaciones finitas.** Fijemos primero $\eta>0$. Para cada $(r,u)$ elija una aproximación $H_{ru}$ de $f_{ru}$ por el promedio sobre un producto de dos particiones, con a lo sumo $K(\eta)$ partes por lado y error en norma de corte a lo sumo $\eta$. Se usa la medida de probabilidad uniforme en cada fibra.

A continuación, fijado $\tau>0$, elíjase un promedio por particiones $J_{ru}$ en $X_r\times Y_u\times Z_{u r^{-1}}$ respecto de la medida uniforme en las ternas $(x,y,z)$ con $y=zx$. Se aproxima la función $f_{ru}(x,y)$ en esas ternas. Las particiones refinan las de $H_{ru}$ en los dos primeros factores y satisfacen

$$
 \left|\mathbb E_{x,y}
 (f_{ru}(x,y)-J_{ru}(x,y,y x^{-1}))\,
 1_A(x)1_B(y)1_C(y x^{-1})\right|\le\tau
 \tag{2}
$$

para cualesquiera subconjuntos de las tres fibras. Se puede poner cero en los bloques de medida nula. Hay $O_{\eta,\tau}(1)$ partes por factor, pues el mismo argumento de incremento de energía usado en la regularidad débil funciona con cualquier medida conjunta. Los valores de $J_{ru}$ pertenecen a $[0,1]$. Por descomposición en niveles la cota (2) vale también con $1_C$ sustituido por una función de $[0,1]$.

**Estimación de cada cuadrado del cociente.** Fijemos $r,s,t\in Q$ y pongamos $u=tr$, $w=ts$. Condicionalmente a esas clases, la expresión a estimar es

$$
 L=\mathbb E_{x\in X_r, x'\in X_s, z\in Z_t}
 f_{ru}(x,zx) f_{sw}(x',zx')
 f_{rw}(x,zx') f_{su}(x',zx).
$$

Al elegir representantes $R,S,T$ de $r,s,t$, se pueden utilizar coordenadas $x=aR$, $x'=a'S$, $z=Tk$ con $a,a',k\in N$. Las columnas tienen coordenadas $T b R$, $T b' S$ con $b=ka$, $b'=ka'$. Es exactamente el modelo de mezcla del núcleo. Por (4) de [mezcla.md](mezcla.md) se pueden sustituir los dos factores cruzados por $H_{rw},H_{su}$ con error total a lo sumo $2(4\eta+D_N^{-1/2}+D_N^{-1})^{1/4}$, pues las reetiquetaciones de filas y columnas preservan la norma de corte.

Expandiendo los dos promedios escalonados cruzados en sus rectángulos se obtienen a lo sumo $K(\eta)^4$ sumandos, con coeficientes en $[0,1]$. En cada sumando se pueden reemplazar las dos diagonales por $J_{ru}(x,zx,z)$ y $J_{sw}(x',zx',z)$ con error a lo sumo $2\tau$ en total. En efecto, para la primera diagonal se integra en $x'$ y el otro factor se vuelve una función acotada de $z$, multiplicada por indicadores de $x,zx$. Ahora se aplica (2). El otro reemplazo es idéntico.

Por último se pueden sustituir las columnas $zx,zx'$ por columnas independientes uniformes $y\in Y_u,y'\in Y_w$, también independientes de $x,x',z$. Para cada uno de los $O_{\eta,\tau}(1)$ sumandos al expandir las cuatro funciones por bloques, condicionalmente a $z$ la dependencia es el producto de dos expresiones del tipo

$$\mathbb E_{x\in X_r} 1_A(x)1_B(zx).$$

Por (2) de [mezcla.md](mezcla.md), el promedio en $z$ del error absoluto al pasar cada una a la medida producto es a lo sumo $D_N^{-1/2}$. La diferencia de productos se acota por la suma de las diferencias. En consecuencia $L$ difiere de

$$
 \mathbb E_{x,x',y,y',z}
 J_{ru}(x,y,z)J_{sw}(x',y',z)
 H_{rw}(x,y')H_{su}(x',y)
 \tag{3}
$$

con las cinco variables independientes uniformes en sus respectivas fibras, en a lo sumo

$$2(4\eta+D_N^{-1/2}+D_N^{-1})^{1/4}+2K(\eta)^4\tau+O_{\eta,\tau}(D_N^{-1/2}).$$

Esta cota es uniforme en $r,s,t$.

**Aplicación de la propiedad de $Q$.** Escojamos independientemente un elemento $x_r\in X_r$ por cada fila del cociente, un elemento $y_u\in Y_u$ por cada columna y un elemento $z_t\in Z_t$ por cada color. Aceptemos cada celda $(r,u)$ con probabilidad

$$
 1_{H_{ru}(x_r,y_u)\ge d/4}\ J_{ru}(x_r,y_u,z_{u r^{-1}})
$$

usando monedas condicionalmente independientes. La densidad esperada es al menos $3d/4-o(1)$. Para verlo, en las ternas con $z=y x^{-1}$, conservar el promedio por bloques de $J_{ru}$ y el refinamiento de las particiones significa que la masa perdida por la restricción $H_{ru}\ge d/4$ es a lo sumo $d/4$. Al pasar a tres coordenadas independientes sólo se pierde $O_{\eta,\tau}(D_N^{-1/2})$, como en el párrafo anterior. Para $N$ grande hay probabilidad al menos $d/4$ de obtener densidad $\ge d/4$.

Por la propiedad de $Q$ la proporción esperada de cuadrados aceptados es al menos $(d/4)c_Q(d/4)$. Los casos $r=s$ cuestan a lo sumo $1/|Q|$. Para $r\ne s$, en un cuadrado aceptado ambos factores cruzados de $H$ son al menos $d/4$. Las probabilidades de aceptación de las diagonales están acotadas por los dos $J$ correspondientes de (3). Condicionando en los representantes se obtiene, por tanto, que (3) es al menos $(d/4)^2$ veces la probabilidad de aceptación del cuadrado. No se requiere que los colores de los dos cruces en $Q$ sean distintos. Aquí se usa que los representantes de las dos filas y los de las dos columnas son independientes porque $r\ne s$.

El promedio de (3) está acotado inferiormente por una constante positiva que depende sólo de $d$ y $c_Q(d/4)$. Elíjase primero $\eta$ suficientemente pequeño respecto de esa constante y luego $\tau$ pequeño respecto de ella y de $K(\eta)$. Para $D_N$ y $|Q|$ grandes, los errores anteriores son menores que la mitad de la constante. Esto prueba la proposición.

## Alcance

Estos principios incluyen sucesiones con cociente abeliano y núcleo muy cuasialeatorio, así como productos semidirectos e iteraciones de longitud acotada de las familias admitidas. La segunda proposición usa la dimensión mínima de representación de $N$ como grupo en sí mismo. Un núcleo que es un producto de grupos pequeños puede no cumplir esta condición aunque sea invisible para todas las representaciones pequeñas de $G$. La prueba no da por sí sola el resultado para grupos finitos arbitrarios.
