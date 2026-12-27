# Límite de las construcciones con un centro y primos finales libres

Prueba escrita de Intervalos. El parámetro $J$ controla desde dónde se permite modificar las clases del centro. El centro puede depender de $n$ y no necesita estar a mitad de camino.

## 1. Techo universal en esta familia

Sea $1< y<n$, $L=\log n$, $b\in[0,n]$ entero y $1\le J\le n/y$. Usamos un solo centro $b$ para $y<p\le n/J$, y clases arbitrarias para $n/J<p\le n$. Denotemos por $S_b$ la cantidad de $m\in[1,n]$ con $m\ne b$ y $|m-b|$ liso hasta $y$. Sea $a=b/n$ y $\mathcal H(a)=-a\log a-(1-a)\log(1-a)$, con $0\log0=0$.

Para $J\le y$ cualquier cobertura exige, uniformemente en el centro y en $J$,

$$\boxed{S_b\le(1+\mathcal H(a)+o(1))\, n/L\le(1+\log2+o(1))\,n/L.} \tag{16}$$

En particular, aun dejando crecer $J$ con $n$ hasta $y$, la estrategia no permite que $\kappa$ sea arbitrariamente grande en $y=n^{1/\rho^{-1}(\kappa/L)}$. Más precisamente, si $\kappa>1+\log2$ es fijo, para ese corte no hay cobertura de esta familia para $n$ grande, pues $S_b=(\kappa+o(1))n/L$ uniformemente por (1) de parejas. La uniformidad en los extremos se deduce por encaje en una malla y monotonía en la longitud. Para un centro extremo el coeficiente de (16) se reduce a 1.

Para verlo, un primo libre $p$ tiene en la clase del centro

$$B_p=\lfloor (b-1)_+/p\rfloor+\lfloor(n-b)/p\rfloor$$

puntos distintos de $b$. Todos son de la forma $b\pm kp$, $1\le k\le n/p<J\le y$, así que no alcanzan ninguna de las clases obligatorias del centro. Tampoco se repiten entre dos primos libres, pues cada uno tiene un único factor primo mayor que $y$ en su distancia al centro. En una cobertura las clases libres deben absorber todos esos puntos y los $S_b$ lisos. La capacidad de cada clase libre es a lo sumo $\lceil n/p\rceil$. En consecuencia,

$$S_b\le \sum_{p>n/J}^{p\le n}(\lceil n/p\rceil-B_p). \tag{17}$$

Todos los sumandos son no negativos, por lo que podemos extender la suma a todos los primos hasta $n$. Cambiar $(b-1)_+$ por $b$ en las partes enteras cuesta como máximo el número de primos que dividen $b$ si este es positivo, esto es $O(\log n)$. Dividiendo por $n/L$ el límite de la suma extendida es

$$\int_0^1 \left(\lceil 1/s\rceil-\lfloor a/s\rfloor-\lfloor(1-a)/s\rfloor\right)ds=1+\mathcal H(a).$$

En efecto, el integrando está entre cero y dos. La contribución de $p\le\delta n$ tiene límite superior $2\delta$ por el teorema de los números primos. En $[\delta,1]$ se trata de funciones escalonadas con $O_\delta(1)$ saltos, así que la aproximación integral es uniforme en $a$. Para evaluar la integral observamos que $\lceil1/s\rceil=1+\lfloor1/s\rfloor$ salvo un conjunto nulo. Con $F(t)=\int_t^1\lfloor1/s\rfloor ds$ se tiene $F(t)=\log(1/t)+C+o(1)$ al tender $t$ a cero, porque el error del suelo está acotado. Para $0<a<1$ la diferencia de los tres suelos integrada de $t$ a 1 vale $F(t)-aF(t/a)-(1-a)F(t/(1-a))$ si $t$ es suficientemente pequeño. Al pasar al límite queda $\mathcal H(a)$. Los extremos se comprueban directamente.

Para $J$ fijo el mismo argumento da exactamente el techo de capacidad con integral sobre $[1/J,1]$. Con $a=1/2$ el integrando vale 2 si $\lfloor 1/s\rfloor$ es impar y 1 si es par, salvo puntos aislados. Así se obtienen los techos 1 para $J=2$, $7/6$ para $J=3$ y $4/3$ para $J=4$. El resultado de parejas muestra que el techo de capacidad puede ser estricto.

## 2. Cuánto hay que avanzar hacia primos menores

Supongamos ahora que $\log y\to\infty$, $\log y=o(L)$ y

$$y<J\le y\exp(C\sqrt{\log y})$$

para una constante fija $C$. Entonces $J=n^{o(1)}$, de modo que no hay puntos comunes de dos clases del centro correspondientes a primos libres, salvo el propio centro. Para $b\pm kp$, la posibilidad nueva es que $k$ tenga un primo $r>y$, dejando ya cubierto el punto por una clase obligatoria. La suma de los puntos que se pueden perder de este modo es a lo sumo

$$n\sum_{y<r\le J,\ r\ \mathrm{primo}}\frac1r\sum_{n/J<p\le n/r,\ p\ \mathrm{primo}}\frac1p.$$

La cota se obtiene sumando los múltiplos de $rp$ en ambas direcciones, que en conjunto no superan $n/(rp)$. Escribimos $v=\log y$ y $D=\log(J/y)$. Por la forma clásica de Mertens con error $O(1/\log x)$, la suma interior es

$$\log\frac{L-\log r}{L-\log J}+O(1/L)\le\frac{\log(J/r)}{L-\log J}+O(1/L).$$

Además

$$\sum_{y<r\le J}\frac{\log(J/r)}r=\int_y^J\left(\sum_{y<r\le s}\frac1r\right)\frac{ds}s
\le\frac{D^2}{2v}+O(D/v),$$

por $\log(\log s/v)\le\log(s/y)/v$. Se suma sobre primos. Como $D=O(\sqrt v)$, el término de error de la suma interior contribuye $o(1/L)$ y obtenemos

$$S_b\le\left(1+\mathcal H(a)+\frac{D^2}{2\log y}+o(1)\right)n/L. \tag{18}$$

En particular $J=y\exp(o(\sqrt{\log y}))$ no mejora el techo de (16). Incluso con $C$ arbitrario pero fijo, (18) impide cambiar el orden de magnitud con este esquema. Si $S_bL/n\to\infty$ entonces necesariamente $\log(J/y)/\sqrt{\log y}\to\infty$ para una sucesión de coberturas en este régimen de $y$. Para mejorar asintóticamente el orden clásico del corte hace falta precisamente $S_bL/n\to\infty$, por comparación con los cortes $n^{1/\rho^{-1}(K/L)}$ para cada $K$ fijo.

## 3. Alcance

La pérdida en (16) se debe al número de posiciones de la clase original que hay que volver a cubrir al mover un primo. El límite $1+\log 2$ es un techo, sin afirmación de que sea alcanzable. La estimación deja abierta la posibilidad de ganancias mayores si se modifican también clases de primos mucho menores o si se usan desde el principio varios centros.
