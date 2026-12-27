# El límite por paridad con un centro arbitrario

Esta prueba escrita extiende el cálculo finito de [coste](coste.md) y refuerza el recuento de [barrera](barrera.md). Usamos logaritmos naturales, $L=\log n$, $a=b/n$ y $\mathcal H(a)=-a\log a-(1-a)\log(1-a)$, con $0\log0=0$.

Sea $y=n^{1/\rho^{-1}(\kappa/L)}$ para $\kappa>0$ fijo. Sea $b$ cualquier entero de $[0,n]$. Para cada primo $y<p\le n/J$ exigimos la clase de $b$ y para $n/J<p\le n$ admitimos cualquier clase. Tanto $b$ como $J\ge1$ pueden variar con $n$. Una cobertura exige, para $1\le J\le y$,
$$
\boxed{\kappa\le 2-2\log 2+\mathcal H(a)+o(1)\le2-\log 2+o(1).}
$$
La segunda constante vale $1.306852819\ldots$. Para los centros de los extremos la primera vale $0.613705638\ldots$. En particular, el rango permitido de centros se reduce si $\kappa$ es grande.

## 1. Capacidad impar

El número de enteros con distancia impar al centro, lisa hasta $y$, es $(\kappa/2+o(1))n/L$ uniformemente en $b$. En efecto, para cada $t\in[0,1]$ fijo el recuento en un lado del centro es $\Psi(tn,y)-\Psi(tn/2,y)$, salvo a lo sumo un punto, y se aplica la ley de los lisos de [parejas](parejas.md). El límite normalizado $\kappa t/2$ es continuo. La monotonía y una malla finita dan la uniformidad en $t$.

Para un primo libre $p>n/J$ añadimos todas las posiciones de distancia impar de la forma $kp$ en cualquiera de los dos lados. Son obligaciones diferentes para primos diferentes. En efecto $1\le k\le n/p<J\le y$ y $p>y$ para $n$ grande, de modo que la distancia tiene a $p$ como único factor primo mayor que $y$. Ninguna de las clases obligatorias cubre estas posiciones.

Una clase arbitraria de $p$ alcanza como máximo $\lceil n/(2p)\rceil$ puntos de distancia impar, separados por $2p$. El número de múltiplos impares de $p$ en $[1,X]$ es $\lfloor X/(2p)+1/2\rfloor$. Así obtenemos
$$
\left(\frac\kappa2+o(1)\right)\frac nL
\le\sum_{n/J<p\le n} F_a(p/n)+O(\log n),\qquad
F_a(t)=\left\lceil\frac1{2t}\right\rceil-
\left\lfloor\frac{a}{2t}+\frac12\right\rfloor-
\left\lfloor\frac{1-a}{2t}+\frac12\right\rfloor .
$$
La corrección se debe a usar $b$ en vez de $(b-1)_+$ por la izquierda. Solo afecta a divisores primos de $b$ si $b>0$. Para $b=0$ no se necesita.

El integrando vale siempre 0 o 1, salvo posiblemente cuando $1/(2t)$ es entero y las dos cantidades redondeadas hacia abajo también son enteras. En ese caso vale $-1$. Para la suma sobre primos se trata únicamente de divisores de $n$, por lo que podemos extenderla a todos los primos hasta $n$ con un error $O(\log n)$. En $[\delta,1]$ hay $O_\delta(1)$ saltos uniformemente en $a$ y el teorema de los números primos controla el error de todos los extremos de intervalos a la vez. La contribución total en $(0,\delta)$ tras normalizar está acotada por $\delta+o(1)$, también uniformemente. Se sigue que
$$
\kappa/2\le\int_{1/J}^1 F_a(t)\,dt+o(1)\le\int_0^1 F_a(t)\,dt+o(1).
$$
En particular, en el centro medio el primer límite da $\kappa\le1+o(1)$ para $J=4$ y $\kappa\le7/6+o(1)$ para $J=6$. Los pesos de [coste](coste.md) mejoran el segundo resultado.

## 2. Cálculo de la integral

Para $a=0$, el integrando vale uno en la unión de los intervalos $(1/(2j+1),1/(2j))$ para $j\ge1$, salvo extremos. La suma de sus longitudes es $1-\log 2$. Para comparar con $0<a<1$, escribimos
$$
R(u)=\int_u^1\left\lfloor\frac1{2t}+\frac12\right\rfloor dt
=\tfrac12\log(1/u)+C+O(u)
$$
porque el error de redondeo está acotado y posee integral impropia absolutamente convergente. Cuando $u$ es pequeño, la integral de $F_a-F_0$ en $[u,1]$ es
$$R(u)-aR(u/a)-(1-a)R(u/(1-a)).$$
Para el cambio de variable se usa que el integrando de $R$ se anula por encima de 1. Al pasar al límite queda $\mathcal H(a)/2$. Es una identidad de funciones para todo $a$ y los dos extremos se siguen directamente. Esto prueba la cota.

## 3. Cuánto cuesta dejar más primos libres

La misma conclusión se extiende a $y<J\le y\exp(C\sqrt{\log y})$ con el sumando adicional
$$\frac{\log^2(J/y)}{2\log y}$$
en la cota superior para $\kappa$. En particular, $J=y\exp(o(\sqrt{\log y}))$ conserva el techo $2-\log2$.

En efecto, $J=n^{o(1)}$, de modo que dos primos libres distintos siguen sin dividir una misma distancia no nula. Una obligación $kp$ podría estar ya cubierta por un primo $r>y$ que divide $k$. Para cada pareja $p,r$, las distancias impares múltiplos de $pr$ suman a lo sumo $n/(2pr)+1$ puntos en ambos lados del centro juntos. La parte principal se acota por la mitad de la suma doble de la sección 2 de [barrera](barrera.md), que da $\log^2(J/y)/(4\log y)+o(1)$ en unidades de $n/L$. La corrección por el uno está acotada por
$$
\sum_{y<r\le J}\pi(n/r)\ll \frac nL\sum_{y<r\le J}\frac1r=o(n/L)
$$
por Mertens y $\log J/\log y\to1$. Al multiplicar por dos recuperamos el sumando anunciado.
