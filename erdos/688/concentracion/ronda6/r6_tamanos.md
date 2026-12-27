# Sexta ronda. Ocho primos pequeños y coincidencias sin repetir etiquetas

Tomamos $c=9/25$, una clase por primo $n^c<p\le n$, y $U\le 0,00002n$ huecos. Escribimos $t$ para el grado conjunto. Los resultados valen para $n$ suficientemente grande. Se usan el [segundo momento de primos altos](presionalta.md), el [tercer momento de banda](momentobanda.md) y el argumento de [presión con pesos](../ronda3/soporte.md). La comprobación de constantes se ejecuta con `python3 r6_tamanos.py`.

## 1. Número de aciertos hasta la raíz cuadrada

En cada fila de la tabla hay **más de $n^\gamma$ posiciones distintas** con al menos $m+1$ aciertos de primos hasta $\sqrt n$. La cuarta fila exige ocho primos, y la primera mejora la presión de cinco aciertos.

| $m+1$ | $X$ | $A$ | $B$ | $\gamma=2-3X$ |
|---:|---:|---:|---:|---:|
|5|0,4102|1/3|2/3|0,7694|
|6|0,4334|1/3|1/2|0,6998|
|7|0,4656|3/10|2/5|0,6032|
|8|0,4990|2/7|2/7|0,5030|

Fijamos provisionalmente un corte $c<X<1/2$. Llamemos $j,k$ a los grados de los exponentes en $(c,X]$ y $(X,1/2]$. Sea $Z$ el número de pares de aciertos con exponentes $x\in(c,X]$, $1/2<y\le1/2+X-x$. A cada posición asignamos peso
$$
 F=A\binom j2+Bjk+Z/m.
$$
Para $j+k\le m$ la tabla satisface $A\binom j2+Bjk\le(j+k-1)_+$, por enumeración de todos los pares de enteros del triángulo en el verificador. Cada primo superior a $\sqrt n$ participa en a lo sumo $j\le m$ cruces. Así $F\le(t-1)_+$ si $j+k\le m$, incluso si $j+k=0$, caso en que $F=0$.

Para todo $|E|\le n^b$ con $b<2-3X$ tenemos $\sum_E F=o(n)$ uniformemente. En efecto $\sum_E j^2=o(n)$ por momentobanda (1) y $\sum k^2=O(n)$ por CRT, lo que trata los términos pequeños por Cauchy. Para $Z$ se usa [r6_cuadros (1)](r6_cuadros.md) con $a=c$, exponente alto inferior $1/2$ y $z=1/2+X$. En esa prueba $u\le X<1/2$, $v\le1/2+X-c<0,64$ y los márgenes de exponentes son fijos.

Pongamos
$$
 C(a,b,z)=\int_a^{z-b}\log((z-x)/b)\,dx/x,\quad
 W_*=\log(1/c)-1,\quad l=\log(X/c).
$$
Por CRT y Mertens, uniformemente en todas las clases,
$$
 \frac1n\sum_{i=1}^{n} F(i)-W_*=
 A l^2/2+B l\log(1/(2X))+C(c,1/2,1/2+X)/m-W_*+o(1).
$$
En los cuatro casos el término constante excede $21\cdot10^{-6}$ por el certificado. Al restar $\sum(t-1)_+=W_*n+U+o(n)$ queda un margen lineal positivo fuera de cualquier $E$ como arriba. Para alcanzar **exactamente** el exponente de la tabla sin afirmar una estimación en el extremo de Hölder, reducimos ligeramente $X$ manteniendo las ponderaciones. Por continuidad se conserva el margen estricto $>21\cdot10^{-6}$ y ahora el exponente de la tabla es estrictamente inferior al nuevo umbral. Tomar como $E$ todas las posiciones con $j+k\ge m+1$ daría una contradicción si fueran a lo sumo $n^\gamma$.

## 2. Familias con producto de cada par inferior a $n^{0,99995}$ o igual

Fijemos $z=0,99995$. Para cada fila hay más de $n^{0,5}$ posiciones donde se pueden encontrar $r$ primos distintos, todos mayores que $n^a$, con producto de **cada dos** a lo sumo $n^z$. Además se pueden elegir $\gg n^a$ de esas posiciones y sus certificados de $r$ primos sin repetir ninguna etiqueta entre certificados.

| $r$ | $a$ |
|---:|---:|
|3|0,430|
|4|0,410|
|5|0,395|
|6|0,383|
|7|0,372|
|8|0,363|

En una posición sea $j$ el número de aciertos en la franja de exponentes $(a,z/2]$ y para cada acierto $q$ en $(z/2,z-a]$ sea $k_q$ el número de esos $j$ primos con $pq\le n^z$. Usamos
$$
 F'=\frac{j(j-1)}{r-1}+\sum_q\frac{k_q}{r-2}.
$$
Si no existe el certificado buscado, $j\le r-1$ y cada $k_q\le r-2$. El primer término es a lo sumo $(j-1)_+$, y cada sumando posterior a lo sumo uno. Si $j=0$ los sumandos son cero. Por tanto $F'\le(t-1)_+$ cuando falta el certificado.

El margen bruto por CRT y Mertens es
$$
 \frac{\log^2(z/(2a))}{r-1}+\frac{C(a,z/2,z)}{r-2}-W_*>53\cdot10^{-6}
$$
en las seis filas. Además $\sum_E F'=o(n)$ para $|E|\le n^{0,5}$. Para los términos con ambos primos hasta $\sqrt n$ se usa Cauchy con $\sum_E j^2=o(n)$ porque $2-3z/2>0,5$, y la cota global del segundo momento hasta $\sqrt n$. Para los demás se aplica (1) de r6_cuadros con $b=1/2$ y $7/2-3z>0,5$. Como $a\ge0,363$, la parte alta sigue por debajo de $n^{0,64}$. Esto demuestra la afirmación sobre posiciones.

Los pesos por par no exceden uno. Si eliminamos etiquetas de masa recíproca $\le10^{-6}$ y volvemos a contar $F'$ sin ellas, perdemos a lo sumo $4\cdot10^{-6} n$ en total. En efecto cada par permitido que toca una de ellas cuesta a lo sumo $2n/(pq)$ por CRT, y la masa de todos los admisibles es menor que dos. Podemos seguir cobrando el coste original $(t-1)_+$ como cota superior en ausencia del certificado entre las supervivientes. Queda margen positivo, incluso tras el borrado de $n^{0,5}$ posiciones. Elegimos sucesivamente un certificado y eliminamos su posición y sus $r$ etiquetas. Antes de $\lfloor 10^{-6} n^a/r\rfloor$ elecciones se satisfacen ambas condiciones de borrado, lo que da el emparejamiento.

## 3. Productos superiores a cinco

El mismo procedimiento permite reforzar la conclusión de [alta](../ronda3/alta.md) para $U\le10^{-5}n$. En cada paso eliminamos las etiquetas ya escogidas, manteniendo masa recíproca eliminada a lo sumo $10^{-5}$. Por aquella nota siguen existiendo $\gg n^{0,59696}$ posiciones con un subconjunto de etiquetas de producto $>n^{5,005}$. Entre ellas escogemos una posición nueva y un certificado por inclusión mínimo. Tiene a lo sumo 14 etiquetas porque $14\cdot0,36=5,04>5,005$. Así se pueden elegir al menos $\lfloor10^{-5}n^{0,36}/14\rfloor$ posiciones distintas con certificados mutuamente disjuntos. El uso de alta requiere su uniformidad en la familia eliminada, presente en el enunciado y en las cotas del recorte.

## 4. Certificación y límite

El archivo [r6_tamanos.py](r6_tamanos.py) comprueba las desigualdades puntuales finitas y las cotas inferiores racionales. Para $C$ emplea la fórmula de [r6_cuadros](r6_cuadros.md) y acota cada serie por sus primeros 150 términos con el resto geométrico. Las cifras se refieren a subconjuntos de aciertos, sin restricción sobre otros primos incidentes. Estas conclusiones siguen siendo necesarias y no excluyen coberturas arbitrarias.
