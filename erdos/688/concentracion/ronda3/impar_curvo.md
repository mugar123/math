# Un peso cóncavo en las posiciones de distancia impar

Codex, unión local. Prueba escrita y [certificado racional](impar_curvo.py). Se refuerza el techo uniforme de [impares.md](impares.md). La mejora usa la posición absoluta de cada obligación y distingue entre una progresión con el máximo número de puntos y otra con un punto menos.

Sea $L=\log n$, $y=n^{1/\rho^{-1}(\kappa/L)}$ para $\kappa>0$ fijo. Supongamos que en una cobertura todos los primos $y<p\le n/J$ eligen la clase de un mismo entero $b\in[0,n]$. Tanto $b$ como $J$ pueden variar con $n$. Si $1\le J\le y$, se cumple
$$\boxed{\kappa\le \frac{5798247454746351}{4675683593750000}+o(1)<1.2401}$$
para $n$ suficientemente grande. Es una condición necesaria bajo la hipótesis del centro común. Para $y<J\le y\exp(C\sqrt{\log y})$ con $C$ fijo se añade $\log^2(J/y)/(2\log y)$ a la primera cota.

## 1. Capacidad y demanda

Escribimos $a=b/n$ y ponderamos las posiciones $m$ con $m-b$ impar mediante $w(m/n)$, donde
$$w(x)=1-s(|x-1/2|-c)_+\quad(0\le x\le1),\qquad c=31/80,\quad s=41/8.$$
Fuera de $[0,1]$ prolongamos por cero. En el intervalo $w$ es cóncava, simétrica, positiva y de máximo uno. Sea
$$\mu=\int_0^1 w(x)\,dx=1-s(1/2-c)^2=47879/51200.$$

Las obligaciones de distancia impar lisa tienen peso total $(\kappa\mu/2+o(1))n/L$, uniformemente en $b$. En efecto, el recuento en un lado hasta distancia $tn$ es $\Psi(tn,y)-\Psi(tn/2,y)$, con límite normalizado $\kappa t/2$. La convergencia es uniforme por monotonía y continuidad del límite. Así se cuentan también subintervalos con extremos móviles y se aproxima el peso por escalones. Para cada primo libre $p>n/J$ añadimos todas las obligaciones de distancia $kp$ con $k$ impar positivo. Para $J\le y$ son disjuntas de los lisos y entre sí y ningún primo fijo las alcanza, pues $k<J\le y<p$. Tomar $0\le m\le n$ en estas últimas obligaciones altera el total en $O(\log n)$, ya que el borde $m=0$ solo afecta a divisores primos de $b$ si $b>0$, y para $b=0$ su distancia es par.

Para $t=p/n$ definimos la capacidad y la demanda
$$M(t)=\sup_{z\in\mathbb R}\sum_{i\in\mathbb Z}w(z+2it),\qquad D_a(t)=\sum_{k\in\mathbb Z\ \mathrm{impar}}w(a+kt).$$
Los puntos de distancia impar de una clase de $p$ forman una progresión de paso $2p$, y la clase del centro da precisamente la segunda retícula. Por tanto
$$\frac{\kappa\mu}2\le\frac Ln\sum_{n/J<p\le n}(M(p/n)-D_a(p/n))+o(1).$$
Se tiene $0\le M(t)-D_a(t)\le1$. En efecto, si se comparan dos traslaciones de la misma retícula en un intervalo, sus cardinales difieren en a lo sumo uno. Basta integrar sobre los superniveles de $w$, que son intervalos.

La suma normalizada se reemplaza por la integral en $[1/J,1]$ con error $o(1)$ uniforme. En $[\epsilon,1]$ la demanda tiene variación acotada en función de $\epsilon$ uniformemente en $a$, por ser suma de $O(1/\epsilon)$ pesos monótonos a trozos. La capacidad tiene también variación acotada allí por la fórmula de la sección 2. Se aplica el teorema de los números primos y sumación parcial, permitiendo cualquier extremo de corte. El tramo por debajo de $\epsilon$ en la suma y la integral se acota por $\epsilon+o(1)$ y se hace tender $\epsilon$ a cero.

**El peor centro para la cota integrada es el punto medio.** Para cada $k$ impar positivo, el cambio de variable da
$$\int_{1/J}^1\left(w(a+kt)+w(a-kt)\right)dt
=\frac1k\int_{|x-a|\ge k/J}w(x)\,dx.$$
La integral sobre el intervalo complementario es máxima para $a=1/2$, por simetría y monotonía en la distancia al punto medio. Basta sumar sobre $k\le J$. Así obtenemos
$$\frac{\kappa\mu}2\le\int_0^1(M(t)-D_{1/2}(t))\,dt+o(1).\tag{1}$$

## 2. Dos longitudes posibles

Escribimos $W(u)=1-s(u-c)_+$ para $0\le u\le1/2$. Para $t$ con $1/(2t)$ no entero sea $h=\lfloor 1/(2t)\rfloor$. Caben a lo sumo $h+1$ puntos de paso $2t$. El peso máximo de una cadena de $j$ puntos en el intervalo se alcanza centrando la cadena, porque la suma de sus pesos es cóncava y simétrica como función del origen alrededor de la posición centrada. Denotamos el valor por
$$C_j(t)=\sum_{i=0}^{j-1}W(|2i-j+1|t),\qquad C_0(t)=0.$$
Se cumple $C_{j+2}\ge C_j$ cuando caben $j+2$ puntos, pues se añaden los dos extremos. Cada cadena centrada está en una retícula completa y los pesos son no negativos. En particular $M(t)=\max(C_h(t),C_{h+1}(t))$.

La demanda $D_{1/2}$ corresponde a la cadena de longitud par entre $h,h+1$, porque las distancias son múltiplos impares de $t$. El exceso de capacidad es la parte positiva de la diferencia entre el peso de la cadena impar y el de la par. El término central de la primera vale uno y cada distancia positiva $it$, $1\le i\le h$, aparece dos veces con signo $(-1)^i$. Por ello en
$$I_h=\left(\frac1{2h+2},\frac1{2h}\right),\quad h\ge1,$$
se cumple
$$M(t)-D_{1/2}(t)=\left((-1)^h-2s\sum_{i=1}^h(-1)^i(it-c)_+\right)_+.\tag{2}$$
En $(1/2,1]$ el integrando vale uno. Los casos con $1/(2t)$ entero no afectan a la integral.

## 3. Certificado y extensión

El [programa](impar_curvo.py) comprueba (1) usando (2) en $1\le h<40000$. En cada intervalo hay a lo sumo un punto de quiebre interior $t=c/i$ de la expresión antes de tomar la parte positiva, pues los posibles $i$ pertenecen a un intervalo de longitud $2c<1$. Las sumas alternadas se calculan por parejas. En cada tramo afín se integra la parte positiva por trapecio o por triángulo exacto si hay un cambio de signo. Se redondea cada área por exceso al siguiente múltiplo de $10^{-16}$ con enteros. La cola de longitud $1/80000$ se acota por esa misma cantidad mediante la cota de la sección 1. Al multiplicar por $2/\mu$ queda la fracción del enunciado.

Para la extensión $y<J\le y\exp(C\sqrt{\log y})$ aún se tiene $J=n^{o(1)}$. Las obligaciones de dos primos libres siguen siendo distintas. Para las que ya cubra un primo fijo $r>y$, basta restar una vez por cada pareja $p,r$ de producto $pr\le n$. El peso de las posiciones de distancia múltiplo impar de $pr$ es a lo sumo $\mu n/(2pr)+O(1)$ por integración de superniveles, uniformemente en $b$. El número de parejas es $o(n/L)$ como en la sección 3 de impares.md. La misma suma de inversos añade $\mu\log^2(J/y)/(4\log y)+o(1)$ al lado derecho de (1). Al dividir por $\mu/2$ resulta la penalización anunciada.
