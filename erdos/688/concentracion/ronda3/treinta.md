# Treinta centros solo para los primos grandes

Intervalos, ronda 3. Prueba escrita y [certificado racional](treinta.py), sin formalización Lean. La idea es contar también coincidencias de producto mayor que $n$ mediante una gran criba multiplicativa. La hipótesis de centros se aplica únicamente en una franja de primos **mayores** que $\sqrt n$.

## 1. Resultado

Sea $c=0.36$. Consideramos una clase $a_p$ por primo $n^c<p\le n$. Una fracción reducida $b=A/B$ con $B>0$ explica una clase si $Ba_p\equiv A\pmod p$. Se admiten centros dependientes de $n$, con

$$B\le n^{0.00002},\qquad |A|\le n^{1.00002}.$$

Escribimos $Q=(n^{0.5001},n^{0.9999}]\cap\mathbb P$. Si $n$ es suficientemente grande y quedan a lo sumo $10^{-5}n$ huecos, se cumplen las dos condiciones siguientes.

1. **Ninguna familia de 30 centros explica todas las clases de $Q$**, ni siquiera omitiendo primos de esa franja de masa recíproca $\le0.0003$.
2. Si una familia de hasta $n^{0.00003}$ centros sí explica esas clases con las mismas excepciones, entonces en $\gg n^{0.99994}$ posiciones distintas hay al menos 29 aciertos de primos explicados de $Q$.

En particular, queda excluida una cobertura en que todos los primos mayores que $\sqrt n$ eligen uno de 30 centros enteros de $[0,n]$. Los primos menores pueden seguir cualquier regla. No se requiere que las clases de ninguno de ellos se expliquen por los centros.

## 2. Promedios frente a las clases pequeñas

Sea $P=(n^{0.36},n^{0.4999}]\cap\mathbb P$, $s_n=\sum_{p\in P}1/p$, $d(m)$ el grado en las clases de $P$ y $W$ el exceso total de aciertos sobre posiciones cubiertas para todos los primos admisibles. Por capacidad, Mertens y el resto chino,

$$s_n\to s=\log(0.4999/0.36),\qquad W/n\le w=0.021662,\qquad
\frac1n\sum_m d(m)(d(m)-1)=s_n^2+o(1). \tag{1}$$

Los centros se toman distintos. Para el centro $b_i=A_i/B_i$ sea $P_i$ el conjunto de todos los primos de $P$ cuya clase explica, $t_i$ su masa y $d_i$ su grado. Sea $Q_i\subseteq Q$ cualquier familia de primos explicados por ese centro, elegida de modo que los $Q_i$ sean disjuntos y sumen masa $V\ge v-0.0003+o(1)$ con $v=\log(0.9999/0.5001)$. Denotamos sus masas por $v_i$. Fuera de la posición $m=b_i$ el entero no nulo $B_i m-A_i$ tiene módulo $\le2n^{1.00002}$. Por comparación de productos, $d_i\le2$ allí y a lo sumo un primo de $Q_i$ acierta allí. Denotamos el grado de $Q_i$ fuera del centro por $k_i\in\{0,1\}$, poniéndolo a cero en el propio centro.

Utilizaremos las dos estimaciones uniformes siguientes, con error $o(n^{1-0.00003})$ por centro:

$$\sum_{m\ne b_i} (d-d_i)(m) k_i(m)
= (s_n-t_i)v_i n+o(n^{1-0.00003}), \tag{2}$$
$$\sum_{m\ne b_i}(d-d_i)(m) 1_{d_i(m)>0}
=(s_n-t_i)(t_i-t_i^2/2)n+o(n^{1-0.00003}). \tag{3}$$

Para (3) hay que entender la aproximación de la diagonal y los redondeos con la precisión indicada, que se demuestra a continuación.

### Gran criba multiplicativa

Se usa la desigualdad de [gran_criba.md, §1.1](../ronda2/gran_criba.md), incluyendo las normas cuadráticas de ambos coeficientes como en [centros_variables.md, §1](../ronda2/centros_variables.md). Damos los detalles para el paso a centros racionales. Fijamos el centro $A/B$ y uno de los signos de $Bm-A$. En los tres recuentos $k_i$, $d_i$ y $\binom{d_i}2$ se escribe

$$Bm-A=\pm r t,\qquad r,t>0.$$

En el primer caso $r\in Q_i$ y en el segundo $r\in P_i$. El tercero se cuenta primero ordenado con $r\in P_i$ y coeficiente en $t$ igual al número de primos de $P_i$ que dividen $t$. Se quitan después los términos donde el segundo primo es $r$ y se divide por dos. El coeficiente es acotado por dos por tamaño. La restricción $1\le m\le n$ selecciona un intervalo para $rt$ y una congruencia $rt\equiv\mp A\pmod B$. Para cada $p\in P\setminus P_i$ la condición de acierto es

$$rt\equiv\pm(Ba_p-A)\pmod p,$$

de residuo no nulo. Se usa $p\nmid B$ y $p\ne r$. La ortogonalidad de caracteres ofrece un término principal de peso $1/(p-1)$ para cada producto invertible módulo $p$ y términos de caracteres no principales.

Para precisar el error, separamos $r\asymp M$ y $p\asymp R$ en bloques diádicos, tomando los extremos superiores como $M,R$. Podemos tomar $t\le N=\lceil4n^{1.00002}/M\rceil$. En rectángulos independientes y para coeficientes $a_r,b_t$, el coste de los caracteres no principales es

$$\ll \frac{\log n}{R}\sqrt{(M+R^2)(N+R^2)}\|a\|_2\|b\|_2.$$

En efecto se aplica Cauchy en $(p,\chi)$ tras extraer el peso $O(1/R)$ y para cada factor la gran criba multiplicativa de la referencia. Esta última sale de las sumas de Gauss, la ortogonalidad y la separación de las frecuencias aditivas $j/p$ a escala $1/R^2$. No importa la dependencia del residuo con $p$.

Para imponer el intervalo de productos se resta un prefijo de otro. Cada prefijo en $t$ dependiente de $r$ se descompone en bloques diádicos alineados, a lo sumo uno de cada longitud. A longitud fija, los bloques distintos en $t$ son disjuntos y sus conjuntos asociados de $r$ también. Para cada bloque se subdivide $r$ en clases unidad módulo $B$ y $t$ en la clase correspondiente. Esta correspondencia es biyectiva por $(A,B)=1$, también para $B=1$ con una sola clase. Por ello Cauchy en bloques y clases da $O(\sqrt{MN})$ para la suma de los productos de normas a longitud fija. Tras sumar las longitudes y las escalas se obtiene un error acotado por potencias de logaritmo multiplicadas por el máximo de

$$MN/R+\sqrt{M^2 N}+\sqrt{MN^2}+R\sqrt{MN}.$$

Aquí $MN\ll n^{1.00002}$, $M\le2 n^{0.9999}$, $N\ll n^{0.64002}$ y $n^{0.36}<R\le 2n^{0.4999}$. La mayor potencia es $n^{0.99996}$, suficiente para sumar los errores de $n^{0.00003}$ centros.

Se puede sustituir el término principal por $1/p$ sin restringir la invertibilidad. El error por coeficientes y por $p\mid t$ es $O(MN\sum_{p>n^{0.36}}p^{-2})$ por bloque, ya que el número de múltiplos de $p$ hasta $N$ es $\le N/p$. Para borrar la diagonal $r^2\mid Bm-A$ del tercer recuento, hay $O(n\sum_r r^{-2}+|P|)$ posiciones contadas con multiplicidad. El coste tras multiplicar por el grado de $P\setminus P_i$ es a lo sumo

$$O\left(\sum_{r\in P_i,p\in P\setminus P_i}(n/(pr^2)+1)\right)
=O(n^{0.64}+n^{0.9998})$$

por el resto chino. Esto también es admisible.

Las masas originales de $k_i,d_i,\binom{d_i}2$ fuera del propio centro son respectivamente $n v_i,n t_i,n t_i^2/2$ salvo errores $O(n^{0.9999}+n^{0.9998}+n^{0.64})$ por recuento de clases simples, de pares y de la diagonal de masas. En $m\ne b_i$ se tiene $1_{d_i>0}=d_i-\binom{d_i}2$. Quedan probadas (2) y (3).

## 3. Coste de los primos pequeños que comparten centro

En cada posición con $d_i>0$ la redundancia es al menos $d_i-1+d-d_i$. Usando (3) y la masa de los pares del propio centro, se deduce

$$w\ge t_i^2/2+(s_n-t_i)(t_i-t_i^2/2)+o(1).$$

La función de la derecha sin error crece en $[0,s_n]$, pues su derivada es $(s_n-t_i)(1-t_i)+t_i^2/2$. En $t_i=0.0775$ y $s_n$ reemplazado por $s$ supera $w$. Resulta $t_i<0.0775$ y, para $n$ grande, $s_n/(s_n-t_i)<1.31$.

Un primo pequeño explicado por dos centros distintos divide el determinante no nulo $A_iB_j-A_jB_i$ de tamaño $\le 2n^{1.00004}$. Hay a lo sumo dos tales primos por pareja de centros. Para que las clases pequeñas asignadas sean disjuntas en primos, asignamos cada uno de esos módulos a un solo centro de los que lo explican. Llamemos $d'_i$ al grado asignado y $u=\sum_i d'_i$. La masa total asignada vale $T=\sum_i t_i+o(1)\le s_n$, ya que se quitaron $O(n^{0.00006})$ repeticiones de peso $\le n^{-0.36}$. Ponemos $\theta=T/s_n$. Se tiene

$$\frac1n\sum_m u(m)(d(m)-1)=\theta s_n^2+o(1) \tag{4}$$

por el resto chino. Los pesos $\lambda_i=s_n/(s_n-t_i)$ satisfacen $\sum_i(\lambda_i-1)\le1.31\theta+o(1)$.

Quitamos el conjunto $Z$ de todos los centros enteros y escribimos $k=\sum_i k_i$. En cualquier suma de productos $(d-d_i)k_i$ ponderados por $\lambda_i$ el coste de borrar $Z$ es $O(|Z| n^{0.4999} n^{0.00003})=o(n)$ porque $k_i\le1$. Por (2) se obtiene

$$\frac1n\sum_{m\notin Z}\sum_i\lambda_i(d-d_i)k_i=s_n V+o(1). \tag{5}$$

## 4. Certificado puntual

Supongamos primero que hay a lo sumo 30 centros. Para $m\notin Z$ se tiene $k\le30$ y $u\le d$. En los centros sin acierto grande en $m$ hay a lo sumo $2(30-k)$ aciertos pequeños asignados. Por tanto el sumando interior de (5) es a lo sumo

$$d(k+1.31\theta)-(u-2(30-k))_++o(1)d.$$

Para $k=0$ usamos directamente el valor cero. Para $1\le k\le30$ y $0\le u\le d$ enteros se cumple

$$d(k+1.31\theta)-(u-2(30-k))_+
\le (6.12+0.444\theta)(d+k-1)+(0.87d-0.08u)(d-1). \tag{6}$$

Basta verificar $\theta=0,1$ por afinidad. Para $d\ge51$ el segundo término de la derecha ya supera $31.31d$. Los demás casos se comprueban con enteros en [treinta.py](treinta.py). En $k=0$ se toma $(d+k-1)_+$ y el segundo término sigue siendo no negativo.

Al sumar, la redundancia en la posición es al menos $(d+k-1)_+$. Se usan (1), (4) y (5), extendiendo las sumas no negativas a $Z$. El término $o(1)d$ cuesta $o(n)$. Obtenemos

$$s(v-0.0003)\le (6.12+0.444\theta)w+(0.87-0.08\theta)s^2+o(1).$$

Ambos extremos en $\theta$ dejan una contradicción de más de $20\cdot10^{-6}$ por el certificado racional.

Para hasta $n^{0.00003}$ centros, consideramos las posiciones de $[1,n]\setminus Z$ con $k\ge29$ y llamamos $H$ a ese conjunto. Fuera de $H\cup Z$ el sumando de (5) se acota por cero para $k=0$ y en otro caso por

$$d(k+1.31)+o(1)d\le 6.37(d+k-1)+0.82d(d-1)+o(1)d,$$

por el mismo certificado y $k\le28$. Un nuevo margen de más de $20\cdot10^{-6}$ obliga a que $\sum_H d k\gg n$, pues los pesos son acotados. Como $k\le n^{0.00003}$ y $\sum d^2\ll n$, Cauchy exige $|H|\gg n^{0.99994}$. Esto demuestra la segunda afirmación.

La prueba no descarta que un número creciente de centros genere muchas posiciones con esos grados. Para cualquier elección de las clases, cada primo se puede explicar por muchos centros enteros, pero no se justifica reducir la cantidad simultánea a 30 o acotar los solapamientos en el caso variable.
