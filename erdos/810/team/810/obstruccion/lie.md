# Cuadrados en modelos de grupos de Lie con errores de discretización

27 de diciembre de 2026. Argumento independiente de la estimación en grupos cuasialeatorios. Se refiere a una clase de operaciones aproximadas y no resuelve el caso arbitrario de Erdős 810.

## Proposición

Sea $G$ un grupo de Lie compacto fijo de dimensión positiva $d$, con métrica riemanniana biinvariante. Sean $X,Y,Z\subset G$ conjuntos finitos, cada uno $r$-separado con $r\to0$. Para $E\subset X\times Y$ y $\ell:E\to Z$, supóngase que

$$|E|\ge c r^{-2d},\qquad d_G(xy,\ell(x,y))\le\theta r\quad\text{en }E,$$

con $c>0$ y $0\le\theta<1/2$ fijos. Entonces hay $\Omega_{G,c,\theta}(r^{-3d})$ rectángulos distintos de celdas ocupadas con igual etiqueta en una diagonal. El orden de magnitud es óptimo, pues se trata de una coloración propia y $|X|,|Y|,|Z|=O_G(r^{-d})$.

Se incluyen así las selecciones densas de multiplicaciones discretizadas en $SO(3)$ del ejemplo 1.1 de [Gowers y Long](https://arxiv.org/abs/1904.08732). La prueba sólo necesita una carta de potencias y volumen a escala $r$. No presupone un modelo exacto de multiplicación para las etiquetas.

## Prueba

Sea $\mu$ la probabilidad de Haar. Fíjese $0<\eta<1/2$ tal que $2\theta+4\eta<1$. Por las coordenadas locales hay constantes positivas $a,b$ tales que $a r^d\le\mu(B(e,\eta r))\le b r^d$ para $r$ pequeño. El mismo tipo de cota superior vale para $B(e,2\eta r)$.

Elija $L$ suficientemente grande en función de $\rho=c a^2$ para que todo subconjunto de densidad al menos $\rho/2$ de $\{0,\ldots,L-1\}^2$ contenga cuatro vértices de un cuadrado paralelo a los ejes. Se puede usar [Solymosi, teorema 5](https://arxiv.org/abs/1309.0133) en $\mathbb Z/(2L)\mathbb Z$ con parámetros $(i,-j)$. De este modo se obtienen índices distintos $i,i'$ y $j,j'$ con $i-j=i'-j'$, ya que la congruencia es exacta.

Tómese un abierto no vacío $W$ con clausura compacta en una carta exponencial cerca de la identidad, sin contener la identidad en su clausura, de tal manera que para $1\le |k|<L$ los mapas $h\mapsto h^k$ sean inyectivos en $W$, con inversas de jacobiano uniformemente acotado y con imagen separada de la identidad. Se obtiene eligiendo una bola pequeña del álgebra de Lie, apartada del origen y con todos sus múltiplos de orden $|k|<L$ dentro de una carta de inyectividad. Las constantes pueden depender de $L$.

Elíjanse $h$ con distribución de Haar condicionada a $W$ y $u,v$ de Haar en $G$, los tres independientes. En un cuadro $L\times L$ se marca $(i,j)$ si $(u h^i,h^{-j}v)$ queda a distancia menor que $\eta r$ en cada coordenada de algún $(x,y)\in E$. Para $h$ fijo, la probabilidad de marcar cada celda es $|E|\mu(B(e,\eta r))^2\ge\rho$, por la separación. Por promedio, con probabilidad al menos $\rho/2$ el cuadro tiene densidad al menos $\rho/2$ y por tanto hay un cuadrado marcado de los indicados.

Las coordenadas $x,y$ correspondientes a cada parámetro están determinadas de manera única por la separación. Los dos índices de fila producen filas distintas y lo mismo vale para las columnas, por el alejamiento uniforme de $h^k$ respecto de la identidad. Para la diagonal escogida se tiene la identidad exacta

$$
 (u h^i)(h^{-j}v)=u h^{i-j}v=u h^{i'-j'}v=(u h^{i'})(h^{-j'}v).
$$

Sus dos etiquetas correspondientes están a distancia a lo sumo $(2\theta+4\eta)r<r$ por biinvariancia, luego coinciden.

Para contar las posibilidades distintas fije un rectángulo de $E$ con ordenación de las filas y columnas y unos índices testigo. Si ocurre, necesariamente $h^{i'-i}$ está a distancia a lo sumo $2\eta r$ de $x^{-1}x'$. Por el control del jacobiano esto tiene probabilidad $O(r^d)$. Dado $h$, exigir la primera fila y la primera columna cuesta en conjunto $O(r^{2d})$ por la independencia de $u,v$. Hay $O_L(1)$ ordenaciones e índices para un rectángulo. La probabilidad de que un rectángulo fijo sea testigo es por tanto $O(r^{3d})$. Como algún rectángulo aparece con probabilidad acotada inferiormente, la cota anunciada se sigue por la desigualdad de la unión.

## Límite del argumento

El teorema 1.9 de Gowers y Long proporciona a partir de muchos cuboctaedros grupos métricos generales y un modelo sobre una subfamilia de densidad positiva dependiente de la tolerancia. No proporciona el control de volumen y de cartas usado en la proposición. Por ello no se deduce aún que las coloraciones de 810 tengan $o(n^5)$ cuboctaedros.
