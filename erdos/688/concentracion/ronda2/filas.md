# Incremento del exponente al contar por filas

Este complemento a [RESULTADOS.md](RESULTADOS.md) usa las mismas definiciones, el mismo resultado de Katz y Tao para progresiones y el mismo argumento de Szemerédi. Todas las conclusiones de aquí son escritas. Se certifican los redondeos y las desigualdades locales con [margenes.py](margenes.py).

## 1. Lema por filas

Para $c<x\le1/2$ fijo, sean $S=\{p\in Q:p\le n^x\}$, $j_m$ el grado en $S$ y $k_m=d_m-j_m$. Para todo conjunto $H\subset[1,n]$ y $\eta>0$ fijo,

$$\sum_{m\in H} j_m(d_m-1)_+\ge\eta n
\quad\Longrightarrow\quad
\sum_{m\in H} d_m\gg_{x,\eta} n^{1-x(1-\beta)}
\quad\Longrightarrow\quad
|H|\gg_{x,\eta} n^{1-2x(1-\beta)}. \tag{2}$$

Aquí $\beta=0.59696$ y también sirve cualquier $\beta<1/\alpha$ positivo como en el informe. Para probarlo fijamos el segundo primo $q\in Q$. Ordenamos la fila $S_q$ como $m=b_q+qi$ con $i$ en un intervalo de longitud $L_q=n/q+O(1)$. En ella cada $p\in S\setminus\{q\}$ selecciona una progresión de paso $p$ en la variable $i$. Eso se sigue de que $q$ es invertible módulo $p$. El lado izquierdo de (2) cuenta las incidencias de esos pasos sobre los índices que dan posiciones de $H$.

Sea $X=\lfloor n^x\rfloor$. Se tiene $L_q\ge X$. Dividimos cada fila en bloques de entre $X$ y $2X$ índices, fundiendo un resto corto con el último bloque. El número total de bloques es $O(n/X)$ porque $\sum_{q\in Q}L_q=O(n)$. En cada bloque el número de incidencias está acotado por

$$\sum_{p\in S}\left(2X/p+1\right)=O(X).$$

En consecuencia al menos $\gg_\eta n/X$ bloques contienen $\gg_\eta X$ incidencias en $H$. En cualquiera de estos bloques se descartan las progresiones demasiado cortas o de densidad de $H$ demasiado baja como en la sección 2 del informe. Los pasos cortos en número de términos aportan $O_{\eta,\beta}(|S|)=o(X)$. Quedan progresiones con $\gg_\eta X$ términos sumados. Por Szemerédi y el recuento de diferencias allí descrito obtenemos $\gg_{\eta,\beta}X$ diferencias distintas para progresiones de longitud fija dentro de los índices correspondientes a $H$. En efecto, dos primos distintos de $S$ no pueden dividir una misma diferencia de índices menor que $2X$, pues $n^{2c}>2X$ para $n$ grande.

Katz y Tao da $\gg X^\beta$ índices de $H$ en cada bloque bueno. Al sumar contamos cada elemento de $H$ a lo sumo $d_m$ veces. Esto da la primera conclusión de (2). La segunda se deduce de Cauchy y $\sum_m d_m^2=O(n)$.

## 2. B-01 para conjuntos de hasta $n^{0.65}$ posiciones

Si $|H|\le n^{0.650}$, tomamos $x=0.4342$. En (2) el exponente vale $0.650000064>0.650$. Por contraposición, la contribución al recuento en $H$ de pares ordenados de $Q$ con al menos un primo en $S$ es $o(n)$, pues está acotada por el doble del lado izquierdo de (2). Para los demás pares basta el recuento global

$$\sum_{m\in H} e_m\le o(n)+\sum_m k_m(k_m-1)
=\left(\log^2(0.5/x)+o(1)\right)n<0.01992n.$$

Para $|H|\le n^{0.649}$ se puede usar $x=0.435$ y obtener $0.0194n$. La primera cota vale en particular para $H=\{m:d_m\ge n^{0.175}\}$ porque $\sum_m d_m^2<n$ para $n$ suficientemente grande. La contribución desde grados entre 5 y $n^{0.175}$ queda abierta.

## 3. Restricciones adicionales sobre cualquier cobertura

Sean $K,x,a,b$ como en la tabla. Ahora consideramos $H=\{m:d_m\ge K+1,\ j_m\ge K-2\}$. Para todo $n$ suficientemente grande con $U\le0.000009n$ obtenemos

| $K$ | $x$ | $a$ | $b$ | Cota necesaria de $\lvert H\rvert$ |
|---:|---:|---:|---:|---:|
| 4 | 0,419 | $1/6$ | $2/3$ | $\gg n^{0.662}$ |
| 5 | 0,457 | $1/6$ | $1/2$ | $\gg n^{0.631}$ |
| 6 | 0,480 | $1/6$ | $1/3$ | $\gg n^{0.613}$ |

Sea $R_m$ el número de pares incidentes en $m$ con $p\in Q$, $q\in P\setminus Q$ y $pq\le n^{2x}$. En esos pares $p\le n^{2x-1/2}\le n^x$, por lo que $R_m\le j_m(t_m-d_m)$. Para $m\notin H$ tenemos

$$a j_m(j_m-1)+b j_m k_m+\frac{R_m}{K}\le(t_m-1)_+.$$

En efecto, para $j_m+k_m\le K$ se verifica que los dos primeros términos no superan $(d_m-1)_+$ por las posibilidades finitas del programa. Para $j_m\le K-3$ basta que $a j_m\le1$ y $b j_m\le1$. En ambos casos $j_m\le K$ permite absorber el último término.

Sobre todas las posiciones la suma del lado izquierdo es $(F+o(1))n$, donde, con $l=\log(x/c)$ y $u=\log(0.5/x)$,

$$F=a l^2+b l u+\frac{1}{K}\int_c^{2x-1/2}\log\frac{2x-v}{1/2}\,\frac{dv}{v}.$$

Se toma el último término igual a cero cuando el intervalo es vacío. Por la comprobación racional $F-\omega>0.00004$ en los tres casos. Así, la suma sobre $H$ es $\gg n$. Si contribuyen al menos la mitad los dos primeros términos, se usa (2). Si contribuye al menos la mitad el último, se usa (1) del informe con $D=2x$. Ambas vías dan $|H|\gg n^{1-2x(1-\beta)}$.

En concreto, se fuerzan $\gg n^{0.613}$ posiciones con siete incidencias de primos de hasta $\sqrt n$, de las cuales al menos cuatro en cada posición provienen de primos de hasta $n^{0.48}$. Estas cotas de cardinalidad por sí solas no fuerzan una redundancia superior a $\omega n$, porque los exponentes son estrictamente menores que uno.
