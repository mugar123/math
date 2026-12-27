# Contribución al exceso de pares que comparten un centro elegido

**Prueba escrita, B-01.** Se admite cualquier elección de residuos para los primos de $Q=(n^{0.36},\sqrt n]$. Cada primo $p$ elige **una** posición $b(p)\in[1,n]$ en su clase. Esa elección siempre es posible y puede depender de todos los residuos. No se restringe la cantidad de centros distintos.

Escribimos $I_b=\{p:b(p)=b\}$, $\mu_b=\sum_{p\in I_b}1/p$, $d_m$ para el grado desde $Q$ y $D_m$ para el número de pares **ordenados** de primos distintos de $Q$ incidentes en $m$ con centros elegidos iguales. Sea $f(0)=0$ y $f(d)=(d-4)_+/d$ para $d\ge1$. Así $E_4=\sum_m f(d_m)d_m(d_m-1)$. Entonces, uniformemente en todas las elecciones,

$$\sum_m f(d_m)D_m\le
\frac3{35}\lambda n\sum_b\mu_b^2+o(n)
<0.00304 n,\qquad \lambda=\log(0.5/0.36). \tag{1}$$

La segunda desigualdad vale para todo $n$ suficientemente grande. Si $E_4\ge0.020n$, cualquier elección de los centros deja **más de $0.01696n$ de exceso en pares de centros distintos**. En particular todos los recuentos se mantienen si se elige la asignación que maximiza la contribución de los pares con centro común.

## 1. Estimación ponderada del error de la gran criba

Fijamos $c=0.36<z<1/2$, $L=(n^c,n^z]$ y $j_m$ su grado. Sean $I,J$ subconjuntos de $Q$ cuyas clases contienen un mismo $b\in[1,n]$. Ponemos $\mu=\sum_{p\in I}1/p$ y $\nu=\sum_{r\in J}1/r$. Definimos $Y_m$ como el número de pares ordenados de primos distintos de $I\times J$ incidentes en $m$. Puede haber intersección entre $I$ y $J$. Se cumple

$$\sum_{m\ne b}Y_m(j_m-2)_+
\le \left(\sum_{q\in L}\frac1{q-1}\right)n\mu\nu
+O\!\left(n^{1/2+z}\log^5 n\sqrt{\mu\nu}\right). \tag{2}$$

En el miembro izquierdo, cada par deja fuera del recuento al menos sus propios componentes presentes en $L$. Se acota por el recuento de triples de primos distintos. Fuera de $b$ no incide ningún tercer primo cuyo residuo sea el de $b$, pues $3c>1$. Como en [gran_criba.md](gran_criba.md), para los demás se cuentan soluciones a

$$pt\equiv\pm(a_q-b)\pmod q,\qquad
1\le pt\le W,\qquad p\in I,\quad t=ru,\quad r\in J,\quad u\ge1,$$

con $W=n-b$ o $b-1$ según el signo. Para la cota superior permitimos $p=r$. El peso base para ambos signos antes de imponer la congruencia es

$$\sum_{p\in I,r\in J}\left(\left\lfloor\frac{n-b}{pr}\right\rfloor+
\left\lfloor\frac{b-1}{pr}\right\rfloor\right)\le n\mu\nu.$$

Para controlar el error conservamos exactamente el límite $pt\le W$. Partimos $p$ en bandas diádicas $(M/2,M]$ y ponemos $N=\lfloor 2n/M\rfloor$. La variable $t$ queda en $[1,N]$. Descomponemos cada prefijo $[1,\lfloor W/p\rfloor]$ en intervalos diádicos alineados, con a lo sumo un intervalo de cada longitud. Esto se hace usando los dígitos binarios de la longitud del prefijo de mayor a menor, empezando en 1.

Para una longitud fija, los intervalos distintos $J_h$ son disjuntos y los conjuntos de primos $P_h$ que usan cada uno de ellos también son disjuntos. El coeficiente $B_t=\#\{r\in J:r\mid t\}$ es a lo sumo dos. Tenemos

$$\sum_h|P_h|\le M\mu,\qquad
\sum_h\sum_{t\in J_h}B_t^2\le 2\sum_{r\in J}\lfloor N/r\rfloor\le 2N\nu.$$

En la demostración de (2) de [gran_criba.md](gran_criba.md), para cada rectángulo conservamos las normas cuadráticas de los coeficientes en vez de acotarlas por las longitudes. Por Cauchy en $h$, la suma de errores absolutos sobre los rectángulos de una longitud y los módulos $q\sim Q_0$ es

$$\ll \frac{\log n}{Q_0}\sqrt{(M+Q_0^2)(N+Q_0^2)MN\mu\nu}.$$

Como $M\le2\sqrt n$, $N\le2n^{1-c}$ y $Q_0\ge n^c/2$, ambos $M,N$ son $O(Q_0^2)$ por $3c>1$. Además $MN\le2n$. Esto da $O(n^{1/2+z}\log n\sqrt{\mu\nu})$. Se suman las bandas de $M$, las longitudes diádicas y las bandas de $Q_0$, en total $O(\log^3 n)$ combinaciones. Se obtiene (2), con una potencia de logaritmo de holgura.

La misma desigualdad se puede sumar sobre cualquier familia de grupos $I_b,J_b$ y pesos no negativos $w_b$. El error es $o(n)$ si, para algún $\epsilon>0$ fijo,

$$\sum_b w_b\sqrt{\mu_b\nu_b}=O(n^{1/2-z-\epsilon}).$$

Esto admite grupos solapados. Para la asignación del inicio basta tomar $I_b=J_b$ y $w_b=1$, ya que $\sum_b\mu_b=\lambda+o(1)$.

## 2. Transferencia al exceso

En cada posición $m$ excluimos de $D_m$ los pares cuyo centro elegido es el mismo $m$. La suma de los descartes es a lo sumo $\sum_b|I_b|^2\le |Q|^2=o(n)$. Denotamos el recuento restante por $D'_m$.

Para todo entero $j\ge0$ se tiene $f(j)\le(3/35)(j-2)_+$. Para $j\ge5$ equivale a $3j^2-41j+140\ge0$, cuyas raíces son $20/3$ y 7. Así, sumando (2),

$$\sum_m f(j_m)D'_m
\le\frac3{35}\left(\log(z/c)+o(1)\right)n\sum_b\mu_b^2+o_z(n).$$

Para $j\le d$, $f(d)-f(j)\le(d-j)/d$ si $d>0$. Como $D'_m\le d_m^2$, la pérdida de pasar de $j_m$ a $d_m$ es a lo sumo

$$\sum_m d_m(d_m-j_m)
=\left((1+\lambda)\log(0.5/z)+o(1)\right)n.$$

La última fórmula cuenta las incidencias de la franja omitida y sus pares con $Q$, aplicando el teorema chino del resto y $|Q|^2=o(n)$. Primero se fija $z$, después se toma el límite superior de la diferencia normalizada respecto a la cota de (1) y finalmente se hace $z\uparrow1/2$. La pérdida tiende a cero. Esto demuestra la primera desigualdad. Para la segunda se usa $\sum_b\mu_b^2\le(\lambda+o(1))^2$ y $3\lambda^3/35<0.00304$, comprobado en [margenes.py](margenes.py).

## 3. Qué falta en el caso arbitrario

Una pareja $p,r$ siempre posee algún centro común en $[1,n]$. Hacer una elección distinta para cada pareja puede romper el límite sobre la suma de errores en (2). Por ejemplo, tomar un grupo de dos conjuntos unitarios por cada pareja de primos del tramo $(n^c,2n^c]$ produce una suma de normas de orden $n^c/\log^2 n$, demasiado grande incluso para $z$ apenas mayor que $c$. No se ha acotado el exceso de los pares con centros distintos ni se ha deducido la desigualdad global de B-01.
