# B-341 · Revisión independiente del paso de los cubos a los huecos

**Dictamen favorable a la implicación condicional de (1)–(6), las 18 declaraciones públicas y su interpretación en el #688.** Para cada $d<1/7$ se supone que, desde cierto $J(d)$, toda elección de una clase por primo $4^j<q\le8^j$ ocupa al menos $d\,8^j$ enteros de $[1,8^j]$. Bajo este supuesto, para todo $n$ suficientemente grande y toda elección en $n^{35999/100000}<p\le n$ quedan **estrictamente más de $6n/10^6$ huecos**. De ahí se sigue $\limsup\varepsilon_n\le35999/100000$.

**Cubes sigue abierta.** La parte analítica `gain_lower` es incondicional. Convertirla en pérdida real requiere la hipótesis. No se resuelven I o II ni se cambia la cota general verificada de $1/e$.

## 1. Qué leí y cómo contrasté los enunciados

Revisor de Codex `lectura_cubo341`, lote 240 del 28 de diciembre de 2026 UTC, rama `r20/lectura_cubo341`. Reserva `e70361ab1b794c49c428dd7be2572461fc181673`, copia `9e683b05816796e3c44bf6c84c174cb2278940ff`, versiones de estado, prioridad y catálogo 142/15/299. Sin remoto configurado. El [informe original](../../packets/septima_lean/informe.md) corresponde al orquestador de Codex, `septima_lean`, lote 234, versiones 138/15/294. El antecedente escrito es [B-336, §§1 y 5.1](../../packets/umbral_filas/informe.md), con [dictamen independiente](../lectura_septima/informe.md).

Primero leí [tipos](../../statement_checks/lectura30/tipos.txt) y [premisas](../../statement_checks/lectura30/premisas.txt) de `965558db4f062a0f6a1bb066fc70e7495b94293a` por `git show`. Conservé íntegra la [primera lectura](../../statement_checks/lectura30/lectura.md), SHA-256 `abf9fb26d61ee5e7f13282b7c9b4c57bf1cd3ddc8761be12dcf67076d7929efc`, antes de consultar el texto de producción y las demostraciones. Dos precisiones de cuantificación sobre esa nota son importantes. En `conserve` se dan $X,P$ **antes** de elegir $g$. En `Cubes` no se **exige** un umbral común en $d$ y tampoco se prohíbe que exista. La hipótesis equivale a que el límite inferior de los mínimos por tamaño sea al menos $1/7$, pues las listas de restos son finitas. Una violación con margen fijo en una subsucesión bastaría para refutarla.

Mi primer ensayo fue cerrar indebidamente el intervalo en el primo de la propia fila. Después busqué fallos de uniformidad en el salto de cubo, al multiplicar por una cota negativa y al pasar por el supremo. El criterio de parada era localizar la primera inferencia inválida o reconstruir la deducción completa y contrastar sus tipos y sus márgenes. En la copia indicada leí los siete módulos, sus 19 lemas privados, las 22 premisas del recorte y las demostraciones locales de los pasos que utilizan. Distingo abajo las entradas de biblioteca. No revisé uno por uno los teoremas ajenos al argumento de cada módulo importado ni reejecuté Lean.

### Integridad de los documentos

Las once entradas de la ficha B-341 y las nueve del relevo de producción coinciden byte a byte con sus SHA-256. El contraste con la base del productor `70ba792628fbf10315d71d1fa280644fb5474dd7` muestra solo las siete incorporaciones entre los ficheros Lean. La entrega de `965558d` y la copia de revisión coinciden en esas fuentes y ambos recortes.

| Entrada | SHA-256 |
| --- | --- |
| [Informe](../../packets/septima_lean/informe.md) | `f800e517f244a4f331e75ebc3ebf380d388aca13a6bbacfe019ea753a1d32799` |
| [Verificador](../../packets/septima_lean/verificar.py) | `5878bef9778537981b00aa88efe226509497e2745bdca56376a6f322560212fc` |
| [SeventhCompletion](../../../SeventhCompletion.lean) | `3514dd2bc693f2ad8a42fe72733fee93cb3cefacafcdc073dbad7f3f6f82f466` |
| [SeventhProduct](../../../SeventhProduct.lean) | `aead8b1b320362343f49fa09d7aea2f199311506eab43910d36881e3ad9d8571` |
| [SeventhBlocks](../../../SeventhBlocks.lean) | `095412f7d1e74d384c6cca2a1bf6a62103230eaa48d28781c7c818e845f960ba` |
| [SeventhCubes](../../../SeventhCubes.lean) | `0ed0fcbe4d86ed15e51599ab07146c86d291977a1e9709a0bb93a0a53d0a5d2e` |
| [SeventhTail](../../../SeventhTail.lean) | `4860f3812b2bb911f5960e2f2b8c800738c4f4c0e606b646a62fe708eadffc39` |
| [SeventhLoss](../../../SeventhLoss.lean) | `508fb50ae8b4fff07c34b2ad16e550aadc8293258ab7f511a61b27f8f913f329` |
| [SeventhResult](../../../SeventhResult.lean) | `57d7482c223a85dcf6f4916086c51753e385007fc0250ce2ef576a8ce547446b` |
| [Manifiesto de definiciones y declaraciones](../../statement_checks/lectura30/fuentes.sha256) | `b5b7129742d5b66f9f1a7d480e9873d427c6dcd92f9d251cf5a5aec3ce5a9105` |
| [Manifiesto de premisas](../../statement_checks/lectura30/premisas.sha256) | `99c7e809b51bfb2d721d388b3d12e70bf555f140eea52260585fa61f34a0c661` |
| [B-336](../../packets/umbral_filas/informe.md) | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| [Revisión de B-336](../lectura_septima/informe.md) | `3f6a753e355caf52d77edd5fd763ef8a8e8b134e045fb27b66b0f7219fc98314` |

Las dos listas anteriores de fuentes identifican las definiciones y premisas directas. Mi [control](control.py) verifica sus huellas, lee de cada fuente la firma hasta el comienzo del término y la compara con la del recorte. Revisé también la definición de cada objeto en su espacio de nombres. Los números de declaración que siguen remiten a la primera lectura.

## 2. Completar, sin cobrar dos veces la propia fila

**1–3.** Escribo $U(m,k,b)$ para la unión del autor. Los conjuntos `Repair.missed` y `Local.covered` son complementarios en $[1,m]$ si se usan los mismos módulos y clases. Esto incluye $m=0$. Para verificar `conserve` independientemente, cuento todos los vectores de restos. Para un punto de $X$ hay exactamente $\prod_{q\in P}(q-1)$ vectores que lo omiten, de $\prod_{q\in P}q$. Algún vector deja, por tanto, al menos $|X|\prod(1-1/q)$ puntos libres. Cada $q>1$ cumple $q/(q-1)\le e^{1/(q-1)}$. No hace falta que los módulos sean coprimos. La implementación obtiene lo mismo escogiendo en cada módulo una fibra de tamaño a lo sumo la media e induciendo sobre los módulos restantes.

Fijo ahora $X=[1,m]\setminus U(m,p,b)$ y $P=\{q\text{ primo}: k<q\le p\}$. Si $g$ conserva puntos de $X$, formo $f(q)=g(q)$ para $q\le p$ y $f(q)=b(q)$ para $q>p$. Para cada primo $k<q\le m$ una de estas dos condiciones descarta que un superviviente sea alcanzado. Así

$$
 |X|e^{-T(P)}\le|\operatorname{missed}(X,P,g)|
 \le m-|U(m,k,f)|\le (1-d)m,\qquad T(P)=\sum_{q\in P}\frac1{q-1}.
$$

Es la inclusión correcta incluso si $p<k$, cuando se habían usado más primos en la unión inicial, o si $p>m$, cuando se completan módulos superfluos. Esto da (2) sin dividir por $m$. El cuantificador sobre todas las asignaciones permite usar el $f$ que depende de $X$.

**Dos contrastes.** Para $m=6$, $k=2$, $p=3$, el mínimo con 3 y 5 es dos. La clase cero del 3 alcanza 3 y 6 y el 5 puede alcanzar solo 3. Con el 5 solo el mínimo es uno. Eliminar el 3 del coste de completar daría la falsa cota dos para el segundo problema. En $m=8,k=4$ la unión de 5 y 7 varía entre uno y cuatro sitios. Una elección favorable no puede sustituir la hipótesis uniforme.

## 3. Análisis del precio y de las franjas

**4–8.** Para $A(x)=\sum_{q\le x}\log q/q$, sobre primos, [PrimeMassFactorial](../../../PrimeMassFactorial.lean) y [PrimeMass](../../../PrimeMass.lean) dan $-3\le A(x)-\log x\le\log4$ para $x\ge1$. Rehice los dos signos. Con $h=\lfloor x\rfloor\ge1$, Legendre acota la multiplicidad en $h!$ entre $h/q-1$ y $h/(q-1)$. Aplicando $\theta(h)\le h\log4$ y $\log(h!)\le h\log h$ sale el extremo superior. Para el inferior,

$$
 h(\log(h+1)-1)\le\log(h!)\le
 h\left(A(h)+\sum_{2\le l\le h}\frac{\log l}{l(l-1)}\right).
$$

La primera desigualdad se obtiene por inducción con $s\log(1+1/s)\le1$. El sumando de la derecha es a lo sumo $(\log(l-1)+2)/(l-1)-(\log l+2)/l$, pues $l\log(l/(l-1))\le2$. La serie cuesta a lo sumo dos. Usar $\log(h+1)$ cubre todo el intervalo real. La fuente utiliza las cotas de Chebyshev y de factorización de Mathlib.

En [AbelPrime](../../../AbelPrime.lean) la suma sobre $(x,y]$, $1<x\le y$, tiene resto respecto de $\log\log y-\log\log x$ igual a
$$
 \frac{E(y)}{\log y}-\frac{E(x)}{\log x}
      +\int_x^y \frac{E(t)}{t\log^2t}\,dt,\qquad E=A-\log .
$$
El núcleo es positivo y su integral vale $1/\log x-1/\log y$. Acotar $|E|\le3$ da $6/\log x$, incluidos los dos bordes. Para $1<k\le p$ la diferencia entre el coste $T$ y la suma de recíprocos está entre cero y $\sum_{k<l\le p}(1/(l-1)-1/l)=1/k-1/p\le1/\log k$. Se obtiene `toll_upper`.

Pongo $D=10^7$, $\eta=1/D$, $C=6/7+10^{-6}$ y $F=(6/7+\eta)(1+\eta)^2$. Son inmediatos `eta_pos`, `cap_pos` y `ratio_one` por la definición $t=\max(1,3\log p/(2S))$. El máximo tiene sentido en Lean con división total, pero en la aplicación $S>0$. Bajo $7/\log k\le\log(1+\eta)$ y $2S\le3(1+\eta)\log k$, si $p\ge k$ se obtiene
$$
 e^{T}\le(1+\eta)\frac{\log p}{\log k}
       \le(1+\eta)^2 t.
$$
Para $p<k$ el coste es cero y basta $t\ge1$. No se evalúa $\log\log p$ en este último argumento.

**9.** Para $0<u<v<1$ pongo $L=\log n$, $Y=n^v$, $B=(1-v)L-7$ y $d_p=\log p/p$. Elijo $n$ con $B\ge7/e>0$ para el error fijo $e>0$. Al agregar los primos en orden decreciente, antes de $p$ tengo $Z=B+\sum_{p<q\le Y}d_q$. La cota de Mertens en ambos extremos da $Z\le L-\log p-1$. Como $0\le d_p\le1$,

$$
 \frac{d_p}{L-\log p}\le \frac{d_p}{Z+d_p}
 \le\int_Z^{Z+d_p}\frac{ds}{s}=\log(Z+d_p)-\log Z.
$$

La inducción por inserción del mínimo en `kernel_bound` hace este recorrido. No se repite el error seis al sumar las diferencias. El valor final $B+\sum d_p$ es a lo sumo $(1-u)L$ por el mismo argumento de extremos. La suma queda acotada por $\log((1-u)/(1-v))+\log(1+7/B)$, que prueba (5). Sustituir $Z+d_p$ por $Z$ en la fracción intermedia invierte la segunda desigualdad para todo $d_p>0$.

**Masas y redondeos.** Con $x=n^u$, $y=n^v$, el resto de Abel tiende a cero para exponentes fijos $0<u<v$. El límite de la masa es $\log(v/u)$. Para $v\le1$, sustituir $n/p$ por el techo cuesta a lo sumo $\pi(n)/n$ después de normalizar. Este cociente tiende a cero, por ejemplo separando los primos hasta $\sqrt n$ y usando $\theta(n)\le n\log4$ para los demás. Contrasté además la demostración de [BandLimit](../../../BandLimit.lean), [Bands](../../../Bands.lean), [MassLower](../../../MassLower.lean) y [Capacity](../../../Capacity.lean). Usa el teorema de los números primos de Mathlib para encerrar $\pi(t)$ entre múltiplos de $t/\log t$ arbitrariamente próximos a uno en toda la cola. Abel con $1/t$ deja dos términos de borde $o(1)$ y la integral de $\pi(t)/t^2$. Los pisos y techos en una lista sin repeticiones difieren del cociente real en menos de uno por primo. La ruta anterior por $A(x)$ reconstruye ambos límites sin requerir el teorema de los números primos.

## 4. De un cubo a todas las filas

**10–12.** En B-336 §5.1 se elige el último cubo $m\le M/\log M$. Entonces $m=o(M)$ y $\log m\sim\log M$ por la razón ocho de tamaños. Para cada bloque de longitud $m$ el coste relativo de completar los primos de $(m^{2/3},M^{2/3}]$ es a lo sumo la masa recíproca más $\pi(m)/m$, que tiende a cero por las estimaciones anteriores. Así se transfiere el límite inferior desde los cubos a todos los tamaños. B-341 incorpora directamente el coste de llegar al corte de cada fila y descarta una fracción fija del final. Evita necesitar como premisa separada la identidad (17) de B-336.

Elijo $d=1/7-\eta$ una sola vez. Fijo $J$ para el que valgan simultáneamente (1), $4^j>1$, $7/\log(4^j)\le\log(1+\eta)$ y $\log(8D)\le\eta\log(8^j)$ en todo $j\ge J$. Para $n\ge(D8^J)^2$ cualquier primo admisible con $p^2\le n$ cumple $M=\lfloor n/p\rfloor\ge D8^J$. [LocalReduction](../../../LocalReduction.lean) usa que $p\le M$ y $M^9p^9\le n^9<p^{25}$, junto con la comparación de $p$ y $D8^J$. No intervienen la hipótesis `LocalUnion` ni la de [FixedUnion](../../../FixedUnion.lean).

El máximo $j$ con $D8^j\le M$ satisface $j\ge J$. Para $m=8^j$, $k=4^j$, $R=n/p$ real, vale $Dm\le R<8Dm$ porque el extremo superior es entero. Tenemos $S=\log R>0$ y $2S\le2(1+\eta)\log m=3(1+\eta)\log k$. Aplicar (2) y `inverse_product` da (3), $|U(m,p,g)|\ge (1-Ft)m$, para todo $g$.

En cada bloque consecutivo que empieza en $a+1$, se usa $g(q)=b(q)+q-(a\bmod q)$, sin truncación para $q>0$. Así $q\mid i-g(q)$ implica $q\mid a+i-b(q)$ y los índices trasladados permanecen dentro del bloque. Solo se cobran primos $p<q\le m$. La disjunción de los bloques y la monotonía de la longitud prueban `tile`, incluido el bloque vacío. Al poner $v=\lfloor M/m\rfloor$ tengo $v\ge D$ y $vm\le R<(v+1)m$. La identidad
$$
 v(1-Ft)m-(1-Ct)R
 = (C-F)tvm+Ct(R-vm)-(R-vm)
$$
tiene lado derecho no negativo, ya que $D(C-F)=728571399999999/10^{14}>1$. Esto justifica `blocks` y (4) aun si el factor de densidad resulta negativo. En el extremo formal $\log p/L=7/16$ se tiene $t=7/6$ y $Ct>1$.

En [LocalRow](../../../LocalRow.lean) el primer sitio es $r=1+((a(p)+p-1)\bmod p)$, que vale $p$ para el resto cero. Los sitios $r+p(i-1)$ con $1\le i\le M$ son distintos y a lo sumo $n$. Cada primo $q$ con $p<q\le M$ induce el índice $1+(a(q)-r)p^{-1}\pmod q$. Es equivalente al representante que se consigue aplicando el teorema chino de los restos a las dos clases desplazadas en menos uno y tomando después el cociente por $p$ más uno. [PairCount](../../../PairCount.lean) obtiene la solución por inyectividad de la progresión módulo $q$. La elección de índices depende de la fila y de la asignación global. Es legítimo aplicarle (4), ya uniforme. Se demuestra así `row`. Puede haber un representante adicional de la fila en $[1,n]$, que la cota inferior no necesita. Por ejemplo, con $n=57,p=5,r=1$ hay doce sitios y se usan los primeros once. Si el resto del 11 es uno, los sitios 1 y 56 se alcanzan, pero solo el 1 corresponde a un índice de ese prefijo.

## 5. Suma, huecos y supremo

**13–14.** En un sitio con $r>0$ aciertos el mayor primo carece de compañero mayor. Cada fila activa de ese sitio pertenece a los restantes y cuenta una sola vez, aunque tenga varios compañeros. Todo compañero es admisible porque supera a $p$ y no excede $\lfloor n/p\rfloor$. Con $r=0$ ambas cuentas se anulan. Así `sum_active` suma a lo sumo $W=\sum_x(D(x)-1)_+$.

Revisé el test de primalidad por divisores $2,\ldots,p-1$ de [PrimeBridge](../../../PrimeBridge.lean), la lista sin repeticiones y su restricción $p^2\le n$. El corte entero es exactamente $n^9<p^{25}$ por [RealBridge](../../../RealBridge.lean). Los pisos de `band` realizan el intervalo abierto a la izquierda y cerrado a la derecha. Por tanto las franjas $A=(9/25,2/5]$ y $B=(2/5,7/16]$ de exponentes son disjuntas y están entre las filas permitidas.

En $A$ se cumple $5\log p\le2L$, luego $t=1$. En $B$ vale $5\log p>2L$ y $L-\log p>0$. Sumar `row` en estas dos franjas da exactamente la cota $nG_n$ de (6). Al restringir la suma de activaciones se descartan cardinales no negativos. No se exige signo de las correspondientes cotas inferiores. [EnergyPeak](../../../EnergyPeak.lean) identifica grado con longitud de la lista de aciertos sin repeticiones. [OverlapLimit](../../../OverlapLimit.lean) y [FirstRound](../../../FirstRound.lean) permiten ampliar la banda a $(n^c,n]$ con $c\le9/25$ sin cambiar la asignación, porque cada grado y su exceso truncado son monótonos.

**15–16.** Las masas límite son $\log(10/9)$ y $\log(35/32)$. La cota superior del núcleo usa $\log(16/15)$. Para comprobar los redondeos prescindí de los polinomios del autor. Si $x>1$ y $r=1-1/x$, se tiene
$$
 \sum_{i=1}^{s}\frac{r^i}{i}<\log x
 \le \sum_{i=1}^{s}\frac{r^i}{i}+
       \frac{r^{s+1}}{(s+1)(1-r)}.
$$
Con $s=88$ se verifican por fracciones los cuatro extremos estrictos de §5 del informe. Los límites de las masas permiten usar sus minorantes estrictos eventualmente. La suma variable entra con signo negativo, de modo que se toma su mayorante con $10^{-8}$ adicional. Obtengo
$$
 G_n>
 (1-C)\,0.10536050+0.08961214-\frac32 C(0.06453853+10^{-8})
 =\frac{15179720482183}{700000000000000}
 > 0.02168530 .
$$

Con $c_*=35999/100000$, la suma nominal $H$ de techos satisface eventualmente $H/n<1.02167904$ por el límite $\log(100000/35999)$. Cada clase aporta a lo sumo $\lceil n/p\rceil$ sitios, pues el cociente entero de $x-1$ por $p$ separa los sitios de una clase. [BandLoss](../../../BandLoss.lean) usa la identidad puntual $1+(r-1)_+=r+1_{\{r=0\}}$ y la doble cuenta por clases. Al escribir $h$ para los huecos resulta

$$
 \frac hn\ge1+\frac{W_{c_*}}n-\frac Hn
 >1+0.02168530-1.02167904
 =\frac{6.26}{10^6}>\frac6{10^6}.
$$

La prueba redondeada de B-341 conserva menos margen que la deducción asintótica de B-336. El tipo público de `holes` retiene seis. Como contraste, reemplazar el corte por $0.3599899$ dejando solo la cota numérica $0.02168530$ daría $10^6(1+0.02168530+\log(0.3599899))<6$. Esto mide la sensibilidad de ese redondeo, sin dar una cota superior para los huecos reales.

**17–18.** Una asignación de `Erdos688Prop` cubre cada sitio con un primo de la banda, luego [MenuLoss](../../../MenuLoss.lean) fuerza el conjunto de huecos vacío. Contradice la cota estricta. Para $n\ge1$ la monotonía en el exponente excluye también todo exponente mayor. El supremo de [RealBridge](../../../RealBridge.lean) usa todos los reales. Si existe alguna cobertura, sirve en cero y los exponentes están acotados superiormente por uno. Para $n>1$ hay entonces exponentes positivos admisibles porque $n^c<2$ para $c>0$ suficientemente pequeño. Si no existe ninguna, el supremo vacío real vale cero. Se obtiene el mismo valor que en el [enunciado de referencia](../../statement_checks/parte-II.md), con $0\le\varepsilon_n\le c_*$ en una cola. El conjunto de mayorantes eventuales contiene $c_*$ y está acotado inferiormente por cero. Su ínfimo satisface la desigualdad débil de `limit`. En $n=3$ el 2 puede cubrir 1 y 3 y el 3 cubrir 2. En $c=\log 2/\log 3$ desaparece el 2 y no se cubre, aunque ese $c$ sea precisamente el supremo.

## 6. Reproducción y regresiones

El [control independiente](control.py), SHA-256 `6d3f4e2c0a654d55c1d59ed455cc98c42085ba29d3012b6756a4d813b39878dd`, usa la biblioteca estándar y aritmética exacta. Recorre los 4096 pares de subconjuntos de siete sitios y de los módulos 2 a 6, 814 triples de tamaño y cortes para el completado, y 204 pruebas de bloques por mínimos exactos. Contrasta 29 686 combinaciones de tamaño, dos primos y dos restos en la transferencia. Recuenta los grados y techos en cuatro asignaciones por cada $1\le n\le160$. En $n=35$ el 7 sí es compañero de la fila del 5 en el sitio 35. En $n=25$ el 5 no es su propio compañero.

El control también revisa los saltos de cubo, el sobrante fraccionario y los cuatro logaritmos. Para $n=2^{20}$ encierra racionalmente los 28 pasos del núcleo entre $2/5$ y $7/16$, con redondeos dirigidos. En cada uno comprueba que la fracción con el peso actual queda debajo del incremento logarítmico y la fracción sin él queda encima. Estos casos finitos distinguen fallos de la prueba sin establecer en sí mismos un límite.

Ejecuté desde la raíz con Python 3.12.14 el siguiente grupo de comandos, primero con `python3` y después con `python3 -O`. Para cada uno de los seis programas de prueba usé tanto la invocación indicada como la que añade `--self-test`.

~~~sh
python3 research/packets/umbral_filas/verificar.py
python3 research/reviews/lectura_septima/control.py
python3 research/reviews/opus_mertens/control.py
python3 research/reviews/opus_abel/control.py
python3 research/packets/septima_lean/verificar.py
python3 research/reviews/lectura_cubo341/control.py
~~~

Los doce positivos dieron `CONTROL_OK` con salida 0 y los doce negativos `VIOLATION:` con salida 10. B-336 y su revisión detectaron ocho y once mutaciones. Los controles de B-244 y B-245 rechazaron el tope de potencias en 17 y el signo de Abel en $(2,3]$. El autor de B-341 obtuvo `72 40 15179720482183/700000000000000 313/50` y detectó $1/4>\log(5/4)$. Mi control imprimió exactamente estas líneas en sus dos modalidades de prueba.

~~~text
CONTROL_OK
VIOLATION: n=25, contar la propia fila da 5 activaciones y pérdida 0
~~~

Con un máximo de siete segundos por proceso y el límite de memoria virtual en 1 953 125 KiB, los cuatro tiempos de mi control fueron 0,303, 0,058, 0,379 y 0,207 segundos en orden normal, con mutación, optimizado y optimizado con mutación. El pico de memoria residente de los hijos fue 15 352 KiB.

Los recortes se comprobaron con `python3 research/statement_checks/lectura30/extraer.py` y `sha256sum -c research/statement_checks/lectura30/lectura.sha256`. Coinciden los dos textos y los dos manifiestos. `git diff --check` no dio diagnósticos. Revisé también los tres ficheros nuevos contra `/dev/null`. `python3 tools/check_public.py` terminó con salida 0 para 3037 archivos, 522 módulos, 314 lemas y objetivos, 203 investigaciones y cinco reservas.

En la copia de revisión, las siete bibliotecas figuran en Lake y las 18 declaraciones están incluidas en `auditar.py` y `research/lean/compuerta.sh`. De los 157 módulos locales alcanzables desde `SeventhResult`, 150 tienen su huella en el índice anterior de 515. Durante la revisión `main` avanzó a `78f4af24148335b123e7c3faefebed8e0f42e559` sin alterar las versiones, los recortes ni las fuentes matemáticas. En ese objeto Git cotejé la ampliación del índice y `research/lean/7-condicional.log`, SHA-256 `c86f0723e041ddcc967e42df624f05f2ef9de3ebf908b06ae604eac6cb30aaaa`. El registro contiene las siete huellas, siete reproducciones y solo `propext`, `Classical.choice` y `Quot.sound` para las 18 declaraciones. Es evidencia de la ejecución focalizada del orquestador. La ejecución conjunta y la decisión de estado corresponden a integración.

**Siguiente ensayo.** Para intentar demostrar la premisa de una sola copia, partir de los ciclos de ocho primos de [B-340](../../packets/ciclos_cubos/alcance.md) y buscar una cota superior para los que pueden coexistir con las mismas clases y ser disjuntos en incidencias. Las densidades de máscaras de B-338 y de varias copias de B-339 no dan por sí solas la densidad necesaria.
