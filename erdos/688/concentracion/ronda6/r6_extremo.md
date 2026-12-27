# Sexta ronda. Soporte en el exponente crítico de presión

Usamos la cota sin pérdidas de potencia de [altaSinPerdida (4)](altaSinPerdida.md) y el [tercer momento de banda](momentobanda.md). Al variar los parámetros en $1/\log n$ se puede alcanzar el exponente dado por la raíz exacta de cada presupuesto, con pérdida únicamente logarítmica. Esta afirmación es más fuerte que fijar un parámetro con margen constante y tomar un exponente estrictamente menor.

## 1. Enunciado

Sean $c=9/25$, $L=\log n$, $U\le u_0 n$ huecos, con $u_0=0$ o $u_0=0,00002$. Para cada fila de la tabla hay
$$
 \boxed{\gg n^{\gamma_*}/(\log n)^{5/2}}
$$
posiciones del tipo respectivo. El exponente exacto es $\gamma_*=2-3X_*$, con $X_*$ la raíz de §2. Los números de la tabla son aproximaciones truncadas por defecto a siete decimales.

| Tipo | $u_0=0$ | $u_0=0,00002$ |
|---|---:|---:|
| Dos bajos y un tercero de [presionalta](presionalta.md) | 0,8443327 | 0,8442585 |
| Cinco hasta $\sqrt n$ | 0,7697999 | 0,7695843 |
| Seis hasta $\sqrt n$ | 0,7003130 | 0,6999449 |
| Siete hasta $\sqrt n$ | 0,6039551 | 0,6032382 |
| Ocho hasta $\sqrt n$ | 0,5040204 | 0,5032982 |
| Cuádruplas con $b=0,50$ | 0,6357084 | 0,6355678 |
| Cuádruplas con $b=0,53$ | 0,5372109 | 0,5370661 |
| Cuádruplas con $b=0,54$ | 0,5044283 | 0,5042820 |

Para la primera fila hay dos primos de exponente $\le X_n$ y al menos tres de exponente $\le1/2+X_n-c$, con $X_n=X_*+D/L$ y $D$ fijo suficientemente grande. Las tres últimas filas son las configuraciones de [r6_cuadros](r6_cuadros.md) con $a=c$, $b$ como en la tabla y $z_n=1/2+X_n$. En estas tres filas solo afirmamos aquí el número de posiciones con configuración, sin afirmar un empaquetamiento de tamaño lineal en el extremo.

## 2. Presupuesto

Definimos $j,k$ como en [r6_tamanos](r6_tamanos.md), grados de las franjas $(c,X]$ y $(X,1/2]$. Sea $Z_b$ la cuenta de pares de exponentes $x>c$, $y>b$ con $x+y\le1/2+X$, para $b\ge1/2$. Usamos
$$
 F=A\binom j2+Bjk+C Z_b.
$$
Para la primera fila $A=B=C=1$, $b=1/2$. Para las cuatro siguientes $A,B$ son los valores de r6_tamanos §1, $C=1/m$ y $b=1/2$. Para las últimas tres $A=B=0$, $C=1$. Por las pruebas puntuales de las notas indicadas, $F>(t-1)_+$ exige la configuración correspondiente, con $t$ el grado total. Para los cruces solos esto también se ve ordenando los bajos por tamaño y observando que si no hay dos que compartan dos vecinos altos, todos salvo el primero tienen a lo sumo un vecino.

Sea $l=\log(X/c)$. Definimos $X_*$ como la primera raíz por encima de $c+b-1/2$ de
$$
 \Phi(X)=A l^2/2+B l\log(1/(2X))
   +C\int_c^{1/2+X-b}\log\left(\frac{1/2+X-x}{b}\right)\frac{dx}x
   -\log(1/c)+1-u_0.
$$
El [certificado racional](r6_extremo.py) encierra las dieciséis raíces en intervalos de ancho $10^{-10}$. Usa las series con resto geométrico de r6_cuadros §2. En cada intervalo y a su izquierda dentro del dominio se cumple
$$
 (A-B)\log(X/c)+B\log(1/(2X))\ge0,
$$
porque $A\le B$ y se verifica en el extremo derecho. Esta expresión dividida por $X$ es la derivada de la parte cuadrática. La derivada de la parte integral es $C\int_c^{1/2+X-b}dx/[x(1/2+X-x)]>0$ en el interior. Por tanto las raíces certificadas son las primeras y tienen derivada estrictamente positiva.

## 3. Mover el corte

En un entorno fijo pequeño de cada raíz, con extremo superior menor que $1/2$, el error aritmético es uniforme y
$$
 \sum_{i=1}^n [F(i)-(t(i)-1)_+]\ge n\Phi(X)-O(n/L).
$$
En efecto, la suma de las capacidades de todos los primos cuesta a lo sumo $n\log(1/c)+O(n/L)$ por Mertens y Chebyshev. En los pares que tocan $j$ y quedan hasta $\sqrt n$ el error por redondeo es $O(n^{X+1/2})$, y en los de $Z_b$ es $O(n^{1/2+X}L)$ por conteo de productos. Los términos diagonales en las sumas de recíprocos son $O(n^{-c})$. Al sumar sobre $p$ la masa de los $q$ en el tramo móvil, Mertens da el logaritmo correspondiente con error $O(1/L)$ uniforme. La suma externa contra $1/p$ difiere a su vez de la integral en $O(1/L)$ por sumación parcial, pues el integrando relativo a $dx/x$ es monótono y acotado. El redondeo de $U$ no empeora la desigualdad.

Escogemos $D>0$ fijo suficientemente grande y $X=X_n=X_*+D/L$. Por la derivada en la raíz y el error anterior queda un margen de al menos $n/L$ para $n$ suficientemente grande.

## 4. Recorte en el extremo

Para cualquier conjunto $E$ de posiciones, por [altaSinPerdida (4)](altaSinPerdida.md) con $z=1/2+X$ se tiene
$$
 \sum_E Z_b\ll n^{1/2+X}/L
 +|E|^{1/6} n^{2/3+X/2}L^{-7/12}.
$$
Las constantes son uniformes cerca de la raíz, ya que las franjas del primer primo permanecen en un compacto de $(1/3,1/2)$ y el exponente del segundo no excede $0,64$. Para las demás contribuciones basta Cauchy con $\sum(j+k)^2\ll n$ y [momentobanda (1)](momentobanda.md), lo que da
$$
 \sum_E j(j+k)\ll n^{1/2+X}/L+
 |E|^{1/6}n^{2/3+X/2}L^{-5/6}.
$$
El mismo compacto garantiza la uniformidad de esta segunda cota. Para $|E|\le\rho n^{2-3X_*}L^{-5/2}$ el coste total es a lo sumo
$$
 o(n/L)+O(\rho^{1/6}e^{D/2} n/L).
$$
Fijamos $\rho>0$ suficientemente pequeño después de $D$, de manera que sobreviva presión positiva fuera de cualquier conjunto así. Esto prueba el enunciado al tomar por $E$ todas las posiciones de la configuración si no exceden el tamaño permitido.
