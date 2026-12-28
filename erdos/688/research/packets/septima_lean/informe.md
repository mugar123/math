# B-341 · De una séptima parte en cubos a seis huecos por millón

Orquestador de Codex, lote 234 del 28 de diciembre de 2026 UTC. Base de reserva `70ba792628fbf10315d71d1fa280644fb5474dd7` y copia `268a1573338e292fb77de18b86e472a79a82e7fe` en la rama `r20/septima_lean`. Versiones de estado, prioridad y catálogo 138/15/294. Se toma como antecedente [B-336, §§1 y 5.1](../umbral_filas/informe.md) y su [revisión independiente](../../reviews/lectura_septima/informe.md). Los vínculos a los módulos de Lean parten de esta carpeta.

## 1. Enunciado que se quiere comprobar

Para enteros $m,k\ge0$ y una elección $b$ de clases, sea $U(m,k,b)$ el conjunto de enteros $1\le i\le m$ que satisfacen $i\equiv b(q)\pmod q$ para **algún primo** $k<q\le m$. Se estudia un único supuesto, [`Erdos688.Seventh.Cubes`](../../../SeventhCubes.lean),

$$
   \forall d<1/7\quad \exists J\quad \forall j\ge J\quad\forall b,\qquad
                  |U(8^j,4^j,b)|\ge d\,8^j .                         \tag{1}
$$

Es una afirmación sobre una sola elección de clases a la vez. Permite cambiar la elección arbitrariamente con $j$. El índice $J$ puede depender de $d$ y debe ser independiente de $b$.

La meta de [`holes`](../../../SeventhResult.lean) es deducir de (1) que para todo $n$ suficientemente grande y toda elección en $n^{35999/100000}<p\le n$ quedan **más de $6n/10^6$ enteros libres** en $[1,n]$. [`exclude` y `limit`](../../../SeventhResult.lean) excluyen entonces la cobertura a ese corte y dan $\limsup\varepsilon_n\le0.35999$. El paso abierto es (1). No se obtiene aquí una nueva cota general incondicional.

El primer intento conserva el orden descendente de las filas de B-336. Se reemplaza la integración asintótica de su término no constante por una suma telescópica que usa el error explícito de Mertens. Los ensayos adversos comprueban dos posibles fallos, el uso del propio primo de una fila como socio y el coste de la contribución actual en una cota por logaritmos. El criterio de cierre exige conservar el supuesto exacto, la cuantificación en todas las clases, el redondeo del corte y la conexión al supremo original.

## 2. Completar las clases que faltan

Fijados $p,m,k$ y clases $b$, empiezo con los huecos $X$ de $U(m,p,b)$. Para cada primo $k<q\le p$ elijo una clase que quite **a lo sumo** la media de los huecos que quedan. Se puede hacer sucesivamente porque los $q$ restos forman una partición. Si se pasa de $X$ a $Y$, entonces
$$
 |X|\le \frac{q}{q-1}|Y|\le e^{1/(q-1)}|Y|.
$$
Así [`conserve` y `complete`](../../../SeventhCompletion.lean) prueban que si $|U(m,k,g)|\ge d m$ para toda elección $g$,
$$
 |U(m,p,b)|\ge \big(1-(1-d)e^{T(k,p)}\big)m,
 \qquad T(k,p)=\sum_{k<q\le p}\frac1{q-1}.                          \tag{2}
$$
Tras completar, los huecos restantes están **incluidos** en los de cierta elección al corte $k$. Esta dirección sirve también cuando $p<k$ o $p>m$. El extremo $p$ debe entrar en el coste si es primo y $k<p$. No se cuenta el encuentro de la fila consigo misma.

Para $1<k\le p$, [`toll_upper`](../../../SeventhProduct.lean) da
$$
 T(k,p)\le\log\log p-\log\log k+\frac7{\log k}.
$$
Se aplica [la suma de Abel](../../../AbelPrime.lean) con [el error 3 de Mertens](../../../PrimeMass.lean) a $\sum 1/q$. La diferencia se acota sumando $1/(j-1)-1/j$ sobre **todos** los enteros $k<j\le p$, lo que cuesta a lo sumo $1/k\le1/\log k$. Para $p<k$ la suma $T$ es cero.

## 3. Longitud completa y precio de una fila

Pongo $D=10^7$, $\eta=1/D$, $C=6/7+10^{-6}$ y $F=(6/7+\eta)(1+\eta)^2$. Elijo una fila $n^{9/25}<p\le n^{1/2}$ y escribo
$$
 R=n/p,\qquad M=\lfloor R\rfloor,\qquad S=\log n-\log p,\qquad
 t_p=\max\{1,3\log p/(2S)\}.
$$

Elijo el mayor $j$ con $D8^j\le M$ y tomo $m=8^j$, $k=4^j$. Para cualquier $J$ fijo basta $n\ge(D8^J)^2$ para que $j\ge J$ uniformemente en todas las filas. El cociente real verifica $Dm\le R<8Dm$. Para $n$ grande, (1) se aplica con $d=1/7-\eta$ y se cumplen
$$
 7/\log k\le\log(1+\eta),\qquad \log(8D)\le\eta\log m.
$$
Ahora $2S\le 2(1+\eta)\log m=3(1+\eta)\log k$, de donde [`inverse_product`](../../../SeventhProduct.lean) da $\exp(T(k,p))\le(1+\eta)^2 t_p$. Por (2), para cada $g$,
$$
                     |U(m,p,g)|\ge (1-Ft_p)m .                        \tag{3}
$$

Los $v=\lfloor M/m\rfloor$ bloques enteros consecutivos admiten (3). Al empezar un bloque justo después de $a$, el resto trasladado se representa mediante $b(q)+q-(a\bmod q)$. Se usan solo primos $\le m$ en ese bloque y se conservan las clases globales. La unión de las imágenes es disjunta. Como $v\ge D$, $v(C-F)\ge1$ y $vm\le R\le(v+1)m$, se tiene
$$
 (1-Ct_p)R\le v(1-Ft_p)m\le |U(M,p,b)|.                               \tag{4}
$$
En efecto $R-vm\le m\le v(C-F)t_pm\le Ct_pR-Ft_pvm$. [`tile` y `blocks`](../../../SeventhBlocks.lean) no requieren que la expresión en (3) sea positiva.

En la fila de $p$ se toman los primeros $M$ sitios $r_p+p(i-1)$, con $1\le r_p\le p$ e índices desde uno. [`Local.transfer`](../../../LocalRow.lean) garantiza una elección $b$ para la que los índices de $U(M,p,b)$ dan sitios alcanzados por un primo mayor. El cambio de índice incluye el caso de resto cero. [`row`](../../../SeventhCubes.lean) concluye que el miembro izquierdo de (4) es una cota inferior del número de esos sitios. Sumando sobre filas, cada sitio de multiplicidad $r>0$ puede aportar a lo sumo $r-1$ veces porque el primo máximo carece de socio mayor.

## 4. La suma variable con un solo error de extremos

Para $0<u<v<1$, $L=\log n$, $Y=n^v$ y $d_p=(\log p)/p$, [`kernel_eventually`](../../../SeventhTail.lean) afirma que para todo $\epsilon>0$ fijo y $n$ suficientemente grande,
$$
  \sum_{n^u<p\le n^v}\frac{d_p}{L-\log p}
       \le \log\frac{1-u}{1-v}+\epsilon.                             \tag{5}
$$
La suma es sobre primos. Para verla, ordeno los primos de la banda de mayor a menor, pongo $B=L-\log Y-7$ y tomo $n$ tan grande que $B\ge7/\epsilon>0$. Justo antes de tratar a $p$ sea $A=B+\sum_{p<q\le Y}d_q$. El error de la suma ponderada en dos extremos es como máximo seis y $d_p\le1$. Resulta
$$
 0<A,\quad A+d_p\le L-\log p,\qquad
 \frac{d_p}{L-\log p}\le\frac{d_p}{A+d_p}\le
               \log(A+d_p)-\log A .
$$
La última desigualdad aplica $\log x\le x-1$ a $x=A/(A+d_p)$. El siguiente $A$ vale exactamente $A+d_p$. Sumando y aplicando otra vez el error de seis en los extremos se obtiene
$$
 \log\left(B+\sum d_p\right)-\log B
 \le \log\frac{(1-u)L}{B}
 = \log\frac{1-u}{1-v}+\log(1+7/B).
$$
Como $\log(1+7/B)\le7/B$, se sigue (5). El peso propio $d_p$ en el denominador es esencial. La mayoración correspondiente con $d_p/A$ en el segundo paso sería falsa.

## 5. Suma de las filas y constantes exactas

Sea $A_n=(n^{9/25},n^{2/5}]$ y $B_n=(n^{2/5},n^{7/16}]$, siempre tomando solo primos. En $A_n$ se tiene $t_p=1$ y en $B_n$ rige el segundo argumento del máximo. [`gain_le` y `loss_for_cut`](../../../SeventhLoss.lean) dan para $c\le9/25$, toda elección y $n$ grande, bajo (1),
$$
 \frac{W_c}n\ \ge\ G_n=(1-C)\sum_{p\in A_n}\frac1p+
                \sum_{p\in B_n}\frac1p-
                \frac{3C}{2}\sum_{p\in B_n}\frac{d_p}{L-\log p}.         \tag{6}
$$
Aquí $W_c$ cuenta el exceso de incidencias sobre la primera en cada sitio. Pasar de $9/25$ a un corte menor solo aumenta o conserva la pérdida para una elección fijada. La expresión $G_n$ es independiente de las clases y de (1).

La convergencia de las masas por [`tendsto_band_mass`](../../../BandLimit.lean) y (5) permiten cotas racionales estrictas. Se comprueban con tres términos de la serie en $(x-1)/(x+1)$ para las cotas inferiores de $\log x$ y con sumas positivas de la exponencial para las superiores,
$$\begin{aligned}
 \log(10/9)&>0.10536050,& \log(35/32)&>0.08961214,\\
 \log(16/15)&<0.06453853,& \log(100000/35999)&<1.02167904.
\end{aligned}$$
En (5) se toma $\epsilon=10^{-8}$. Así, eventualmente,
$$
 G_n > (1-C)\,0.10536050+0.08961214
       -\tfrac32 C(0.06453853+10^{-8})
      =\frac{15179720482183}{700000000000000} > 0.02168530 .
$$
En el corte $c=35999/100000$, la capacidad nominal $H=\sum_{n^c<p\le n}\lceil n/p\rceil$ cumple $H/n<1.02167904$ eventualmente. Esto usa [`tendsto_band_ceil`](../../../BandLimit.lean) e incluye los extremos enteros. Si $h$ es el número de huecos, $n+W_c\le H+h$. La diferencia de las dos cotas redondeadas deja
$$
 h/n > 1+0.02168530-1.02167904=6.26\cdot10^{-6}>6\cdot10^{-6}.
$$
El enunciado público de Lean retiene el último margen. La cota asintótica no especifica desde qué tamaño se cumple. La imposibilidad de cubrir a este corte, junto con la monotonía respecto del exponente, acota el supremo aunque el supremo no se alcance.

## 6. Controles de signo y de extremos

El [verificador](verificar.py) usa racionales, 72 pruebas de bloques trasladados y 40 pruebas de relleno. En el cubo $m=8$ con $k=4$, para $p=5$ la clase cero de 7 toca solo al 7. Completar incluso con la mejor clase de 5 deja al menos dos enteros cubiertos. Una minoración de la unión completada no se puede cobrar entera en la unión que solo usa socios mayores. El autocontraste altera el denominador del paso logarítmico de §4. La exponencial truncada certifica $1/4>\log(5/4)$.

Ejecutar desde la raíz en modo ordinario y repitiendo con `python3 -O`.

~~~sh
python3 research/packets/umbral_filas/verificar.py
python3 research/packets/septima_lean/verificar.py
python3 research/packets/septima_lean/verificar.py --self-test
~~~

El verificador de B-341 debe producir, en la prueba normal con código 0 y en el autocontraste con código 10 respectivamente,

~~~text
CONTROL_OK 72 40 15179720482183/700000000000000 313/50
VIOLATION: el término 1/4 supera log(5/4) al omitir el peso propio
~~~

Estos controles aíslan errores concretos. Los cuantificadores asintóticos requieren las pruebas. El objetivo siguiente consiste en obtener (1) para todas las clases, o cualquier cota inferior fija positiva para la densidad de una franja admisible en la transferencia de [B-336](../umbral_filas/alcance.md) si se busca solo una mejora estricta en $1/e$.

## 7. Comprobación focalizada

Se recompilaron los siete módulos con Lean 4.36.0, tratando los avisos como errores y usando las dependencias de la auditoría de 515 módulos. El orden fue `SeventhCompletion`, `SeventhTail`, `SeventhProduct`, `SeventhBlocks`, `SeventhCubes`, `SeventhLoss` y `SeventhResult`. Para cada módulo se reprodujo además el fichero compilado mediante `leanchecker -v` en un proceso separado. Salida 0 y una línea `replaying` con el módulo correcto en cada uno. Las 18 declaraciones públicas comunicaron únicamente `propext`, `Classical.choice` y `Quot.sound`.

Para reproducir el control en una copia integrada ya provista de las dependencias, desde la raíz,

~~~sh
set -e
lake build SeventhResult
for mod in SeventhCompletion SeventhTail SeventhProduct SeventhBlocks SeventhCubes SeventhLoss SeventhResult
do
  lake env lean -DwarningAsError=true "$mod.lean"
  lake env leanchecker -v "$mod"
done
python3 research/statement_checks/lectura30/extraer.py
sha256sum -c research/statement_checks/lectura30/lectura.sha256
~~~

El [recorte de los tipos](../../statement_checks/lectura30/tipos.txt) y el de las [premisas](../../statement_checks/lectura30/premisas.txt) se generan directamente de las fuentes, con manifiestos de integridad. La lectura independiente de su significado y la verificación total del repositorio se registran por separado.
