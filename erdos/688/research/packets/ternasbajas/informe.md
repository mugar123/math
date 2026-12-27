# B-100 · Muchas listas de centros para primos bajos

Codex, Orca B-100, 26 de diciembre de 2026. Argumento escrito del autor para revisión. Resultado parcial, sin Lean.

## Resultado y cuantificadores

Sean $a=0{,}368$, $b=0{,}369$, $d=0{,}002$, $M\le n^d$ y $T=\lceil n^{0{,}99}\rceil$. Se fijan enteros $u_i,v_i$ de valor absoluto a lo sumo $n^A$, $1\le i\le M$, con $A\ge1$ fijo, los $u_i$ distintos y $T\max_i|u_i|\le n$. Esta última restricción permite cambiar de origen en cada terna. Para

$$
 C_i(t)=v_i+t u_i,\qquad 1\le t\le T,
$$

salvo una proporción $O_A(n^{-0{,}003}(\log n)^{13/4})$ de los enteros $t$, vale simultáneamente lo siguiente.

* Se elige cualquier subfamilia de los primos $n^a<p\le n^b$ y para cada uno cualquier índice $i(p)$ de la lista. La clase pasa por $C_{i(p)}(t)$. Incluso se permite sumar a todos los centros un mismo entero $z$ con $|z|\le n$.
* Si la masa $s=\sum 1/p$ de la subfamilia es al menos $\eta>0$ fijo, entonces $W\gg_{A,\eta}n$ para $n$ suficientemente grande. Se pueden añadir clases arbitrarias al medir $W$.

En particular, tomando $u_i=i$, $v_i=0$, para casi todo paso $t\le T$ se admite **cualquier sublista** de la progresión $t,2t,\ldots,Mt$ dentro de $[1,n]$, incluso elegida tras ver los datos. El tamaño permitido es independiente de la rapidez de descenso de $W/n$.

Más generalmente, junto a cualquier lista prefijada $v$ de altura polinómica, casi todas las perturbaciones $v_i+i t$ funcionan. Cada entrada se mueve a lo sumo $MT=O(n^{0{,}992})$. Esta afirmación local es uniforme en $v$ en cuanto al número de excepciones.

También funciona para **casi todas las listas ordenadas de $[1,n]^M$**, con la misma cota para la proporción excepcional. En efecto, tomamos $u_i=i$ y recorremos todos los vectores $v$ en $[1-MT,n]^M$. Cada lista mala tiene una representación para cada uno de los $T$ pasos y en cada representación el paso es excepcional. Al dividir el recuento por $Tn^M$ solo se pierde el factor $(1+MT/n)^M=1+o(1)$.

El mismo recuento sirve para listas de cualquier intervalo de enteros de longitud al menos $n$ contenido en $[-n^A,n^A]$, ampliando a $A+1$ la cota del exponente de los términos independientes.

El orden de elección importa. La excepción puede depender del vector completo de pendientes y términos independientes. No se obtiene uniformidad sobre todas las listas de altura polinómica. Una asignación adversaria podría escoger precisamente una lista excepcional.

## 1. Poda y objetivo de tercer momento

Trabajamos solo con los primos retenidos. El exceso original es $W=\sum_{x=1}^n(D_{\rm tot}(x)-1)_+$, donde $D_{\rm tot}$ cuenta todas las clases acertadas. Eliminamos primero todos los primos de la banda que dividen alguna diferencia $u_i-u_j$ con $i\ne j$. De hecho aquí no se elimina ninguno para $n$ grande, pues $0<|u_i-u_j|\le 2n/T<n^a$. Destacamos esta condición porque garantiza que se pueden cancelar ambas diferencias en §3.

Sea $D$ el grado de los restantes, puesto a cero en las posiciones de los centros trasladados. Para cada índice, fuera de su centro hay $O_A(1)$ aciertos por posición, pues el producto de los primos divide un entero no nulo de módulo $\le n^{A+3}$. El teorema chino para parejas distintas y el error de redondeo dan, con $s'$ la masa restante,

$$
 \sum_x D(x)(D(x)-1)
 = n\left((s')^2-\sum_p p^{-2}\right)+O((1+M)n^{2b}).
$$

En particular el lado izquierdo es $\gg_\eta n$ y $\sum D^2=O(n)$, usando $s'=O(1)$ por la cota elemental de Chebyshev y suma diádica. Para esta última basta que los primos en $(L,2L]$ dividen $\binom{2L}L\le4^L$ para $L$ entero. Las ternas ordenadas con algún índice de centro repetido aportan $O_A(\sum D^2)$, eligiendo las dos posiciones del índice común y acotando una de sus multiplicidades. Esto incluye las repeticiones de primos. Para las ternas con tres índices distintos estimaremos incluso antes de quitar las posiciones de los centros. Si aportan $O(n)$, Cauchy da

$$
 \left(\sum D(D-1)\right)^2\le W\sum D^3,
$$

lo que basta. En efecto $D^2(D-1)_+\le D^3$ y la poda solo disminuye el exceso.

## 2. Una matriz por tres bloques y tres índices

Tomamos bloques diádicos $(P,2P],(Q,2Q],(R,2R]$ recortados a la banda y a los primos que sobrevivieron a la primera poda. Cada escala está entre $n^a/2$ y $n^b$. Fijamos tres índices distintos $i,j,k$ y primos distintos $p,q,r$ de los respectivos bloques. Escribimos $m=pqr$ y $y(t)=V+tU\pmod m$ para la solución simultánea tras restar $z+t u_i$ a la posición. Por el teorema chino, $U$ tiene residuos $0,u_j-u_i,u_k-u_i$, y $V$ usa los residuos $v_i,v_j,v_k$. El cambio de origen se hace antes de formar la matriz y es común a todo el bloque.

Si hay un acierto común en $[1,n]$, la clase $y(t)$ tiene representante de valor absoluto a lo sumo $3n$. Hay a lo sumo un acierto pues $m>n$. Ponemos $H=\lfloor m/(24n)\rfloor$, que tiende uniformemente a infinito, y $e(w)=\exp(2\pi\mathrm i w)$. El núcleo de Fejér
$$
 K_H(w)=\sum_{|h|<H}(1-|h|/H)e(hw)
       =H^{-1}\left|\sum_{l=0}^{H-1}e(lw)\right|^2
$$
es no negativo y vale al menos $H/2$ cuando $\|w\|\le 3n/m$, pues todos los cosenos son al menos $1/2$. Así el número de aciertos está mayorado por $2K_H(y(t)/m)/H$. Los términos constantes suman $O(n)$ sobre todas las ternas efectivamente elegidas, ya que $2/H\le96n/m$ y la masa es acotada.

Para los demás términos formamos la matriz real de filas $p$ y columnas $(q,r)$
$$
 F_{p,qr}(t)=\frac{PQR}{n}\frac2H
 \sum_{0<|h|<H}(1-|h|/H)e(hy(t)/m),
$$
con entrada cero si se repite algún primo. Cada coeficiente es $O(1)$ y $|F|\ll B=n^{3b-1}$. Para abreviar ponemos
$$
 G_{ps}=\frac1{QR}\sum_{q,r} F_{p,qr}\overline{F_{s,qr}},\qquad
 E=\frac1{P^2}\sum_{p,s}|G_{ps}|^2 .
$$
Aquí $s$ como subíndice es otro primo del primer bloque. Para cualquier selección de filas y columnas el valor absoluto de la suma de las entradas seleccionadas es $\le PQR E^{1/4}$. En efecto, Cauchy sobre las columnas, ampliando a todas tras cuadrar, da como cota para el cuadrado $(QR)^2\sum_{p,s}|G_{ps}|$, y se aplica Cauchy de nuevo. Por tanto el coste adicional del bloque es a lo sumo $n E^{1/4}$, uniformemente en todas las asignaciones. Los bloques pueden coincidir.

## 3. Frecuencias al variar un único parámetro

Promediamos sobre $1\le t\le T$. Fijemos $p\ne s$. En la expansión de $G_{ps}$, un par de armónicos no nulos $h,l$ produce la frecuencia

$$
 f=\frac{h U_{pqr}}{pqr}-\frac{l U_{sqr}}{sqr}\pmod 1.
$$

La normalización del origen en §2 es esencial. Como $p\mid U_{pqr}$ y $s\mid U_{sqr}$, queda $f=J/(qr)$, donde para $L=hs-lp$ se cumple
$$
 ps J\equiv (u_j-u_i)L\pmod q,\qquad
 ps J\equiv (u_k-u_i)L\pmod r.
$$
Los términos de $V$ solo modifican los coeficientes por fases de módulo uno. Se tiene $0<|L|\ll B n^b=o(n^{2a})$, pues $|h|,|l|<\min(p,s)$ y $p,s$ son primos distintos.

Para cada par $h,l$ como máximo un primo de la banda divide $L$. Por la poda inicial, las fracciones que se reducen contribuyen en total a $G_{ps}$, en valor absoluto, a lo sumo $O(B^2(1/Q+1/R))$. Para las demás, el denominador reducido determina $q,r$ salvo el orden. Fijado el orden, los dos residuos determinan $L$ módulo $qr$, luego como entero para $n$ grande, y este determina $h,l$ pues dos posibles valores de $h$ difieren en un múltiplo de $p$ y $2B<p$. La multiplicidad es a lo sumo dos. Al agrupar estas frecuencias, sus coeficientes $c_f$ satisfacen
$$
 \sum |c_f|^2\ll B^2/(QR).
$$

Las frecuencias distintas distan en el círculo al menos $\lambda=(4QR)^{-2}$. La suma geométrica da
$$
 \frac1T\sum_{t=1}^T\left|\sum_f c_f e(tf)\right|^2
 \ll (1+\lambda^{-1}\log n/T)\sum_f |c_f|^2 .
$$
En efecto, cada entrada fuera de la diagonal del promedio de productos tiene módulo a lo sumo $1/(2T\|f-g\|)$, y en cada dirección la distancia al vecino número $l$ hasta media vuelta es al menos $l\lambda$. Se suma la serie armónica usando $2|c_fc_g|\le |c_f|^2+|c_g|^2$.

La contribución fuera de la diagonal al promedio de $E$ es por tanto de orden a lo sumo
$$
 B^4 n^{-2a}
 + B^2 n^{-2a}(1+n^{4b-0{,}99}\log n).
$$

**Diagonal.** Para $p=s$ usamos el promedio de $|F_{p,qr}|^2$. La frecuencia básica $U_{pqr}/m$ tiene denominador reducido $qr$ por la poda. Para una terna fija, en un período las frecuencias de los armónicos son distintas y por ortogonalidad la media de $|F|^2$ es $O(B)$. Como $T\ge qr$, la misma cota con factor dos vale en el intervalo de promedio por no negatividad. Así $0\le G_{pp}\ll B^2$ y $\mathbb E G_{pp}\ll B$, de modo que la diagonal cuesta $O(B^3 n^{-a})$. Esto da finalmente
$$
 \mathbb E_t E\ll n^{-0{,}047}+n^{-0{,}308}+n^{-0{,}036}\log n.
$$

## 4. Suma del error y alcance

Por Hölder, la esperanza de la suma de $E^{1/4}$ sobre todos los bloques y ternas de índices distintos es
$$
 \ll M^3(\log n)^3 n^{-0{,}009}(\log n)^{1/4}
 \le n^{-0{,}003}(\log n)^{13/4}
$$
hasta una constante absoluta. Markov excluye los pasos donde esa suma supera uno. En los demás pasos el coste adicional total es a lo sumo $n$, sin pérdida logarítmica en el tercer momento. Esto concluye el argumento de §1.

La limitación cuantitativa está en el promedio de frecuencias. Si se reemplaza $T$ por $n^\tau$, el último término exige $2a-2(3b-1)-(4b-\tau)>12d$ cuando $4b>\tau$. Con los valores elegidos exige $\tau>0{,}978$. El argumento no controla un paso fijado. El cambio de origen que elimina la componente de frecuencia en el primo de la fila requiere además desplazamientos de tamaño $O(n)$, aunque los términos independientes pueden tener altura polinómica. No hay conclusión para I o II de Erdős 688 ni una cota general para W.

## 5. Control finito

En este directorio, `python3 verificar.py` dio código 0 y `CONTROL_OK`. La ejecución limitada a 10 segundos y 2 GB figura en `gate0_receipt.json`. Con `python3 verificar.py --self-test` se omite deliberadamente la poda en el caso $n=100$ con los tres primos $5,7,11$ y centro 1. Se obtuvo código 10 y la línea `VIOLATION: poda 100 (5, 7, 11) (1, 1, 1) 1 [5, 7, 11]`.

El control normal recorre las 1024 combinaciones de cuatro centros en $\{0,1,\lfloor n/2\rfloor,n\}$ para $n=30,60,101,251$ con primos $5,7,11,13$, y las 729 matrices $2\times3$ con entradas $-1,0,1$ con todas las máscaras de columnas. La fase se comprueba por residuos exactos para las parejas crecientes de $7,11,13,17$, bloques de columnas $\{19,23,29\}$ y $\{31,37,41\}$, ambas diferencias en $\{-3,1,5\}$ y $2\le H\le6$. De 106920 términos se reducen 6318. Se comprueban además 360 casos de ortogonalidad diagonal, el minorante del núcleo en ventanas finitas y los tres márgenes de exponentes por aritmética racional. Son controles de los pasos indicados, sin revisión independiente ni comprobación formal del argumento asintótico.
