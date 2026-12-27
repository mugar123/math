# Dos pesos espaciales para las clases de un centro

Combinamos el recuento de [distancias impares](impares.md), el [peso cóncavo](impar_curvo.md) y el método de [pesos por tramos](coste.md). El [certificado](doble.py) usa 25 valores enteros para cada paridad. La prueba es escrita. Solo necesita la ley de los lisos para un intervalo y el teorema de los números primos como resultados de teoría de números.

Sea $L=\log n$, $y=n^{1/\rho^{-1}(\kappa/L)}$ para $\kappa>0$ fijo y $1\le J\le y$. Elegimos la clase de un centro común $b\in[0,n]\cap\mathbb Z$ para cada primo $y<p\le n/J$, dejando los demás primos admisibles libres. Si existen coberturas para infinitos $n$, incluso variando $J$ y $b$ con $n$, entonces
$$\boxed{\kappa\le \frac{4499094293730186489}{3630000037812500000}<1.23942.}$$

## 1. Demanda uniforme en el centro

Ponemos $a=b/n$. Sean $w_0,w_1$ funciones no negativas, lineales a trozos y simétricas respecto de $1/2$ en $[0,1]$. Las prolongamos por cero al exterior, conservando el valor en los extremos. Solo exigimos que $w=(w_0+w_1)/2$ decrezca en sentido amplio al alejarse de $1/2$. Escribimos $\mu=\int_0^1 w(x)\,dx>0$ y en los subíndices entendemos siempre reducción módulo 2.

Cada punto $m$ recibe peso $w_{m-b}(m/n)$. Como en [impares](impares.md), la demanda de lisos no nulos, normalizada por $n/L$, vale $\kappa\mu+o(1)$ uniformemente en $b$. La ley de los lisos pares se obtiene dividiendo las distancias por dos. Para un primo libre $p$, con $t=p/n$, su capacidad y el peso de sus obligaciones de distancia no nula múltiplo de $p$ son, salvo el borde en 0,
$$M(t)=\sup_{z\in\mathbb R,\ r\in\{0,1\}}\sum_{k\in\mathbb Z}w_{r+k}(z+kt),
\qquad D_a(t)=\sum_{k\in\mathbb Z\setminus\{0\}}w_k(a+kt).$$
El borde afecta a $O(\log n)$ primos. Todas las obligaciones son disjuntas por $J\le y$. La diferencia $M-D_a$ es no negativa y acotada uniformemente, ya que las sumas sobre dos retículas de paso $2t$ para una misma función de variación acotada difieren a lo sumo en su variación total. La omisión de $k=0$ añade a lo sumo $\|w_0\|_\infty$. El paso a la integral es uniforme en $a$ por el mismo recorte de [impar_curvo](impar_curvo.md) y por la descripción finita de $M$ fuera de un entorno de cero. Podemos extender todos los intervalos de integración a $(0,1]$ antes de optimizar el centro. Así
$$\kappa\mu\le\int_0^1 (M(t)-D_a(t))\,dt+o(1).$$

Aunque cada peso por separado puede tener un valle central, el peor centro sigue siendo el medio. En efecto, por cambios de variable,
$$\int_\delta^1(D_a-D_{1/2})\,dt
=\int_0^1\sum_{k\ge1}\frac{w_k(x)}k
\left(1_{k\delta\le|x-a|}-1_{k\delta\le|x-1/2|}\right)dx.$$
Al enviar $\delta$ a cero el límite es
$$\int_0^1 w(x)\log\frac{|x-a|}{|x-1/2|}\,dx\ge0.$$
Para justificarlo, las sumas alternadas de los recíprocos convergen y se cancelan al tomar la diferencia de dos prefijos crecientes hasta infinito. La parte de peso medio da el logaritmo por la fórmula de los números armónicos. Un mayorante integrable para $a$ fijo es una constante por $1+|\log|x-a||+|\log|x-1/2||$, también si uno de los prefijos está vacío. El signo se obtiene al integrar en los radios de intervalos de centro $a$ y $1/2$ con medida $dr/r$, pues la masa de $w$ en un intervalo de radio dado es máxima en el centro medio. La comparación vale para todo $a$ y no introduce error en el paso uniforme previo.

## 2. Integración en los pasos que no son pequeños

Sea $N=48$, $H=220$. Cada lista del certificado da los valores de $w_i(1/2+j/N)$ para $0\le j\le N/2$. La etiqueta 1 es la lista impar y la 2 es la par. Para $1/H<t<1$, ponemos $T=Nt$. Partimos $[N/H,N]$ por todos los cocientes $j/i$ del intervalo con $1\le i<H$, $1\le j\le N$. Se admiten subdivisiones adicionales.

A paso fijo se puede anclar una posición en un nudo entero $j$ en unidades de $1/N$. En efecto, al variar el origen la suma es afín por tramos. En un borde del intervalo se conserva todo término que caiga exactamente en el extremo, con peso no negativo. Por simetría basta $j\le N/2$. Los posibles sumandos de una cadena anclada y su trozo de interpolación son fijos en cada tramo abierto, porque una transición requiere $j+iT$ entero. La capacidad es por tanto el máximo de funciones afines. La demanda del centro medio es afín en cada tramo por el mismo argumento, omitiendo el término central.

En cada extremo de un tramo se calculan los límites desde el interior usando los índices válidos en el punto medio del tramo. La convexidad de la diferencia permite acotar cada integral por el trapecio superior. Se redondea únicamente por exceso, al múltiplo siguiente de $10^{-10}$. El código hace los cálculos antes de dividir por $\mu$.

## 3. Cola en los pasos pequeños

Escribimos $c_r=w_r(0)=w_r(1)$ y separamos el peso de borde $c_r 1_{[0,1]}$ de la parte continua $f_r$ que se anula en los extremos. Sea $V=\sum_r\operatorname{Var}(f_r')$ tras prolongar por cero. En esta fórmula $r=0,1$ y se suman los valores absolutos de los saltos de las derivadas, incluidos los extremos.

Para una retícula de paso $u$ y una función lineal por tramos continua de soporte compacto, la diferencia entre su suma y su integral dividida por $u$ es
$$\frac u2\sum_\xi \alpha_\xi(1-\alpha_\xi)\Delta f'(\xi),$$
donde $\alpha_\xi$ es la fracción de la celda que precede al nudo $\xi$. En cada celda esto es el error de integrar la interpolación en vez de la función. La identidad se verifica en la rampa $(x-\xi)_+$ y se suma por linealidad. Dos traslaciones difieren por tanto a lo sumo en $u\operatorname{Var}(f')/8$. Aplicando el resultado con paso $u=2t$ a cada paridad se obtiene un coste integrado de a lo sumo $V/(8H^2)$ para la parte continua.

Para los bordes constantes $c_1\ge c_0$, sea $h=\lfloor1/t\rfloor$ salvo extremos. El máximo usa $h+1$ posiciones alternando paridades y empezando por la de mayor peso. La retícula centrada completa usa las posiciones $k=-\lfloor h/2\rfloor,\ldots,\lfloor h/2\rfloor$. La diferencia de pesos según $h$ módulo 4 es, por orden,
$$c_1-c_0,\qquad c_1,\qquad 0,\qquad c_0.$$
Cada cuarteto suma $2c_1$. Cada intervalo de índice $h$ mide $1/(h(h+1))$. Como $4\mid H$, la integral de esta parte es a lo sumo
$$2c_1\sum_{m\ge0}\frac1{(H+4m)^2}\le\frac{2c_1}{H^2}+\frac{c_1}{2H}.$$
Finalmente, el centro omitido añade $w_0(1/2)/H$. El verificador suma estas tres cotas y la integral certificada de la sección 2 y divide por $\mu$. Para $y<J\le y\exp(C\sqrt{\log y})$ la misma prueba admite el término adicional $\log^2(J/y)/(2\log y)+o(1)$ en la cota para $\kappa$, por el argumento de [impares](impares.md) aplicado a las dos paridades por separado.
