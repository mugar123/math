# Rareza uniforme al acercarse a 1/e

Intervalos, ronda 3. Complemento a [revelacion.md](revelacion.md), con sumas recíprocas como masas. Demostración escrita. La sección final desarrolla una observación de Unión para el caso de huecos positivos.

## 1. Cobertura exacta, corte variable

Sea $L=\log n$, $0.36\le c\le1/e$, $\alpha=ec$, $\beta=1-\alpha$. El corte puede variar con $n$. Entre las elecciones de clases de los primos $n^{0.97}<q\le n$, la proporción que admite alguna extensión a una cobertura completa por primos $n^c<p\le n$ es

$$\boxed{\le\exp\left(-c_0 n^\alpha\left(\beta+\frac{\log L}{L}\right)\right)} \tag{1}$$

para una constante absoluta $c_0>0$ y $n$ suficientemente grande, uniforme en el corte. Para $c\ge1/e$ se puede usar el resultado con $c=1/e$ por monotonía, al añadir clases arbitrarias de los primos que falten. En particular en $1/e$ la cota es $\exp(-\Omega(n\log\log n/\log n))$.

Tomamos una constante grande $D$ y
$$z=e^{-D}n^\alpha,\qquad b=\beta+1/L,\qquad y=z b^2.$$
Para $n$ grande, $n^{0.97}<y<z\le n$. Fijamos como semilla las clases elegidas hasta $y$, con unión de complemento $H$ de densidad $h$ y redundancia normalizada $u$. Las clases de $y<p\le z$ quedan libres. Si $X$ es la suma de las incidencias de las clases de $q>z$ en $H$ dividida por $n$, entonces una cobertura exige
$$X\ge u+1-\frac1n\sum_{n^c<p\le z}\lceil n/p\rceil\ge u+\frac{D-C}{L},\tag{2}$$
donde $C$ es absoluto. En efecto, contando solo el complemento de la semilla se debe restar de la capacidad hasta $z$ el gasto ya perdido en la semilla. Además la masa hasta $z$ es $1+\log(1-D/(\alpha L))+O(1/L)$ por Mertens. Los redondeos cuestan $O(1/L)$. Del mismo modo la masa hasta $y$ y la de $q>z$ dan
$$0\le h-u\le\frac{2(D+2\log(1/b))+C}{L},\qquad
v=\sum_{q>z}1/q\le 2\beta+\frac{3D+C}{L}.$$
Para la primera cota usamos además la capacidad hasta $y$ y $D>C$. Al elegir uniformemente las clases de $q>z$ se tiene $\mathbb E X=hv$. Como $\beta<0.022$ y $\beta\log(1/b)\le1$, de (2) se deduce, para $D$ grande y luego $n$ grande,
$$X-\mathbb E X\ge u/2+D/(2L).$$

Si $\beta\ge 20\log L/L$, tomamos $\theta=\beta z L/3$. La cota de la función generadora de [revelacion.md, §5](revelacion.md) con los signos invertidos y $1_H$ en lugar de $1_A$ da
$$\log\mathbb E e^{\theta(X-\mathbb EX)}\ll \theta^2 e^{2\theta/z}/n=o(\beta z).$$
El dos cubre el redondeo de $n/q$. Se usa $\beta L\ge20\log L$ y el cociente $O(\beta L^2e^{-\beta L/3})$ para el último límite. Así la probabilidad para la semilla fija está acotada por $\exp((-D/6+o(1))\beta z)$.

Si $\beta<20\log L/L$ tomamos $\theta=z\log L/10$. Cada sumando de $X$ es no negativo y a lo sumo $2/q$. Usando independencia y $e^t-1\le te^t$ para $t\ge0$, se obtiene
$$\log\mathbb E e^{\theta X}\le \theta L^{0.2} hv=o(\theta(u+1/L))$$
porque $v=O_D(\log L/L)$ y $h\le u+O_D(\log L/L)$. Por (2), para $D$ grande la probabilidad es a lo sumo $\exp(-Dz\log L/(20L))$. En el intervalo restante $\beta+\log L/L\le21\log L/L$.

Hay a lo sumo $\exp(2y)$ semillas. Para $\beta\ge20\log L/L$ se tiene $y\le4\beta^2 z$, y para $\beta<20\log L/L$ es $o(z\log L/L)$. Por unión de sucesos se obtiene (1), pues $z$ es un múltiplo fijo de $n^\alpha$ y la condición sobre $q>z$ no requiere conocer ninguna clase intermedia.

## 2. Margen para huecos positivos

Para el corte $0.36$, sea $\lambda=\log(25/9)$ y $u_0=10^{-5}$. Se puede mejorar ligeramente la potencia de [revelacion.md, (2)](revelacion.md) usando el argumento adaptativo de Unión. Definimos $r$ como la única raíz en $(\lambda-1,0.022)$ de
$$e^{-r}(r-\lambda+1)=u_0.$$
Entonces la proporción que permite $U\le u_0n$ se acota por $\exp(-\Omega(n^{e^{-r}}))$. El lado izquierdo es estrictamente creciente en este intervalo. Como $e^{-r}>1-r$ para $r>0$, la raíz es estrictamente menor que la de $(1-r)(r-\lambda+1)=u_0$ usada en la otra nota.

Tomamos $y=e^{-D}n^{e^{-r}}$, fijamos las clases hasta $y$ y exponemos las restantes en orden de sus primos $q_1<\dots<q_m$. Sea $h_j$ la densidad de huecos tras $j$ pasos y $H_j$ su conjunto. Con $R_j=\prod_{i\le j}(1-1/q_i)$, $R_0=1$, la sucesión $h_j/R_j$ es una martingala bajo elecciones uniformes independientes. Su caída en el paso $j$ es
$$Y_j=\frac1{q_j R_j}\left(\frac{q_j}n\sum_{x\in H_{j-1},\ x\equiv a_{q_j}\ (q_j)}1-h_{j-1}\right).$$
Estos incrementos están acotados en módulo por $4/y$ para $n$ grande ya que $R_m>1/2$. Escribiendo $v=\sum_{q>y}1/q=r+D e^r/L+O(1/L)+O_D(1/L^2)$, se tiene $R_m=e^{-v}+O(1/y)$ y $h_0\ge 1-\lambda+v-O(1/L)$. Por crecimiento con derivada positiva de la función de la raíz, para $D$ grande, el éxito $h_m\le u_0$ requiere $\sum_j Y_j\ge c_1D/L$ con $c_1>0$ absoluto.

La suma de las varianzas condicionales se acota determinísticamente por $O(L^2/n)$. En efecto, fijada cualquier trayectoria, los $H_{j-1}$ son la unión disjunta de $H_m$ y los conjuntos de puntos que desaparecen en pasos $i\ge j$. Usamos un árbol binario de intervalos diádicos para estos conjuntos, poniendo $H_m$ como último término y completando con vacíos. Cada sufijo es una unión de $O(L)$ nodos. Por Cauchy, el cuadrado de la discrepancia del sufijo es a lo sumo $O(L)$ veces la suma de los cuadrados para sus nodos. Al promediar en la clase de $q_j$, se mantienen los nodos fijados en esa trayectoria. Esto es válido porque el conjunto unido es exactamente $H_{j-1}$ para todas las clases usadas en ese promedio. Para cada nodo se suma la contribución sobre todos los módulos, aplicando [revelacion.md, (4)](revelacion.md) con $\eta=0.4$. Los nodos de un mismo nivel son disjuntos y la suma de sus densidades no supera uno. Hay $O(L)$ niveles y $R_j^{-2}\le4$, lo que prueba la cota.

Con $\theta=c_2 yL$ y $0<4c_2<1-e^{-r}$, la cota exponencial condicional por Taylor da
$$\mathbb E(e^{\theta Y_j}\mid\text{pasado})\le\exp\left(\theta^2 e^{4\theta/y}\mathbb E(Y_j^2\mid\text{pasado})/2\right).$$
Multiplicando las exponenciales compensadas e iterando la esperanza se obtiene $\log\mathbb E\exp(\theta\sum_jY_j)\ll\theta^2 e^{4\theta/y}L^2/n=o(y)$. La probabilidad para una semilla es a lo sumo $\exp((-c_1 c_2 D+o(1))y)$. Al tomar $D$ suficientemente grande, el coste $\exp(2y)$ de todas las semillas queda absorbido.
