# Qué distinguiría un avance de una reformulación

[Propuesta de las dos franjas](README.md) · [Cálculo condicional](d/informe.md) · [Fuentes](revision.md)

Son controles de diseño. Se refieren a los números y las hipótesis de la propuesta. Ninguno demuestra la cota buscada para las progresiones auténticas.

Usamos la notación de la [propuesta D](d/informe.md). Los grados $d(x),s(x)$ cuentan las clases elegidas de $P,R$ que contienen $x$, respectivamente. La masa $a$ es $\sum_{p\in P}1/p$, el número total de visitas es $V=\sum_x d(x)s(x)$ y $d_r$ es la restricción de $d$ a la fila de $r$.

## 1. Por qué el primer intervalo comienza en .055

Como en [B-382 C](../../research/packets/paso_exacto/c/informe.md) y [B-385 C](../../research/packets/masa_marcas/c/informe.md), para el grado $g$ de un bloque de primos de $P$ en $(X,2X]$ se aplica [B-253, (1)](../../research/packets/copias_filas/alcance.md). Se tiene $n<X^3$ para los bloques usados, con $X$ entre $n^{.368}$ y $n^{.369}$. Con $J=\lceil n/X^2\rceil$ da
$$
 \sum_x g(g-1)\min((g-2)_+,2J)\ll X^2\sqrt{n/X}\le n^{1.0535}.
$$
Hay $m=O(\log n)$ bloques. Si $d(x)>K=n^{.054}$, el mayor $g$ es al menos $d/m>K/m$, y $J\gg K$. Para este bloque el sumando domina una constante por $d^2 K/m^3$. Sumando y dividiendo por $n$ obtenemos
$$
 \mathbb E[d^2 1_{d>K}]\ll (\log n)^4 n^{-.0005}.
$$
Aquí $\mathbb E$ es la media en $[1,n]$. Como $\mathbb E s^2=O(1)$ por los cruces de $R$, Cauchy da $\sum_x ds1_{d>K}=o(V/\log n)$.

En un bloque de la fila, la parte del cuadrado debida a visitas en un mismo sitio es $\sum_I d_r^2\le KD+D\sum_I d_r1_{d_r>K}$. El peso cumple $D e^{-D/(2H)}\le2H$. Contar los inicios que contienen cada visita da un coste por tamaño a lo sumo
$$
 \frac{K V}{2H} + \sum_x ds1_{d>K}.
$$
Al sumar en las potencias de dos $H\ge n^{.055}$ esto es $o(V)$, uniformemente hasta la raíz propuesta. Para $H$ de crecimiento lento la primera fracción deja de servir. Este cálculo separa las coincidencias de sitio, incluidas las de primos distintos. Quitar solo la diagonal de etiquetas sería insuficiente.

## 2. Qué signo hay que conservar

Para dos posiciones en la misma fila, separadas por $\ell\ge0$, usemos $w_H=1_{[0,H)}-1_{[H,2H)}$ sobre los enteros. Al sumar sobre todos los inicios sin borde y con peso constante,
$$
 \sum_{i\in\mathbb Z} w_H(i)w_H(i+\ell)=
 \begin{cases}
 2H-3\ell&0\le\ell\le H,\\
 \ell-2H&H\le\ell\le 2H,\\
 0&\ell>2H.
 \end{cases}
$$
Para $\ell\le H$ hay $2(H-\ell)$ pares en una misma mitad y $\ell$ cruzados. Después solo quedan $2H-\ell$ cruzados. La suma sobre todas las separaciones con ambos signos, incluido cero, se anula.

Para el problema real, fijados $p,p',r,\ell$, la primera posición $i$ de una pareja debe cumplir
$$
 i\equiv (a_p-x_r)r^{-1}\pmod p,\qquad
 i\equiv (a_{p'}-x_r)r^{-1}-\ell\pmod {p'}.
$$
Si $p\ne p'$, hay a lo sumo un $i$ porque $pp'>M_r$. Ese par puede contar en muchos inicios. En cada uno, el peso incluye el [producto sobre las demás clases](d/informe.md). Para el ensayo se propone separar la media de ese producto en los inicios admisibles de la pareja y su desviación respecto de esa media. Haría falta estimar tanto la suma con la media, que cambia entre parejas, como su correlación con los signos, respetando los bordes. La cancelación de la fórmula de peso constante no autoriza a tachar esos dos términos.

## 3. Controles que podrían invalidar un argumento

**Bloques de sitios distintos.** En una fila artificial de longitud $M_r$ tomar $K$ diádico del orden de $n^{.057}$. Poner 64 visitas en cada uno de $K/64$ sitios consecutivos a partir de cada $\lfloor i K/a\rfloor$ con $i$ entero, y cero en los demás. Truncar la sucesión a la fila. Cada grupo completo contiene $K$ visitas. Las separaciones entre comienzos superan $300K$ y la densidad de una raíz completa es $a+O(K/L)$. Incluso la estimación cuadrática de arranque tiene holgura en este ejemplo.

En los tamaños $H=K/4,K/2,K$ de la primera prueba, cada grupo alejado de los extremos admite $2(H-K/64+1)$ inicios que lo contienen entero en una mitad y dejan vacía la otra. Se pierden a lo sumo un número acotado de grupos de borde por fila. Poniendo $z=K/(2H)$, su contribución por visita es al menos
$$
 (1-K/(64H))z e^{-z}.
$$
Los tres términos superan, respectivamente, $5/24$, $31/96$ y $63/256$, usando $e<3$ y $\sqrt e<2$. Su suma supera $199/256>3/4$, con holgura fija. Las coincidencias del mismo sitio cuestan aquí a lo sumo $64/(2H)$ por visita y tamaño. Por tanto, ni siquiera eliminarlas basta para impedir el ejemplo.

**Un solo sitio de grado creciente.** Tomar $H$ diádico que tienda a infinito más despacio que toda potencia de $n$. Una masa aislada de $2H$ visitas en un solo sitio, sin otros aciertos ni bordes en un radio de $4H$, aporta por visita en los tamaños $H/2,H,2H$
$$
 2e^{-2}+e^{-1}+\tfrac12e^{-1/2}>.94.
$$
Basta contar los $2h$ inicios que contienen el sitio a cada tamaño $h$. Repitiendo a distancia aproximada $2H/a$ se conserva la densidad de la raíz. En este ejemplo las coincidencias en el mismo sitio son toda la contribución en esos tres tamaños.

**Interpretación.** En los dos ejemplos hemos prescrito las anotaciones, sin exigir que sean sumas de progresiones con una sola clase por primo. No son contraejemplos a (P). Demuestran que estimar únicamente las medias grandes y acotar los grados elevados no justifica el paso a los tramos menores. Tampoco se ha probado que esos ejemplos representen a todas las obstrucciones posibles.

El primer control se debe a D, contrastado por C. El segundo fue propuesto por A. Las cifras se comprueban con [aritmética racional](comprobar.py).
