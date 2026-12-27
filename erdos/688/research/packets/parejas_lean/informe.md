# B-226 · Un reparto para todas las restricciones de la última banda

Codex, trabajador `parejas_lean`. Lote 84, 26 de diciembre de 2026. Base asignada
`9beeb3ca64b329f3ae99ae6b7de73970916b0f00`, copia
`791744c5d84ae54bfb2c01d833ebbd507a85d353`, versiones 61/8/98. El argumento de
[las parejas](../paresfinales/informe.md) es del orquestador. Se usa el
[criterio entero del §4 de B-109](../huecosaltos/informe.md) y el método de
[precios del §2 de B-106](../perfil/informe.md) como antecedentes.

## Pregunta y prueba de fallo

Fijar un representante por primo. Asignar a cada hueco cubierto por encima de
la mitad un solo testigo de la clase que lo cubre. ¿Satisface ese reparto las
dos desigualdades del §2 de B-222 a la vez para todos los subconjuntos de la
última banda, con los pesos elegidos después del reparto? El primer ensayo es
restringir los testigos originales a los huecos que quedan al suprimir solo
los primos del subconjunto. Hay que descartar que una fibra de dos puntos de
la restricción use extremos distintos de la pareja original, que se duplique
un punto cubierto por varios primos o que se cobre una fibra vacía. Se exige
una prueba finita para todos los tamaños y una deducción condicional de las
cifras a partir de precios. El cálculo de los perfiles queda fuera del encargo.

## Criterio finito

Fijamos $n\in\mathbb N$, incluso cero, $I=\{1,\ldots,n\}$, una familia
finita $P$ de módulos y un representante $a(p)\in\mathbb N$ por módulo.
Sea $U\subseteq P$ una familia de primos de $(n/2,n]$. Para
$T\subseteq U$ escribimos $H_T$ para las posiciones de $I$ sin acierto en
$P\setminus T$ y $V$ para las que no reciben acierto en $P$. Se tienen
$V\subseteq H_T\subseteq H_U$. El reparto es **cualquier** función $f$
que a cada $i\in H_U\setminus V$ asigna un primo $f(i)\in U$ con
$a(f(i))\equiv i\pmod {f(i)}$. Existe por
[exists_full_deal](../../../UpperWitnessFinite.lean). La función $a$ elige
clases y $f$ elige testigos entre las clases que ya estaban elegidas.

Ponemos $E_p(T)=\{i\in H_T\setminus V:f(i)=p\}$ y
$N_0(T)=\#\{p\in T:E_p(T)=\varnothing\}$. Para todo $T$, incluso vacío,
se eligen después pesos $w(i)\in[m,1]$ con $m\ge0$ y precios $M(p)$
para $p\in P\setminus T$. Estos módulos deben ser positivos y para
**cada** residuo $0\le r<p$ exigimos
$\sum_{i\in I,\ i\equiv r\bmod p} w(i)\le M(p)$.
El exceso de incidencias $W^-_T$ es
$\sum_{i\in I}(d_i-1)_+$, donde $d_i$ es el número de aciertos en
$P\setminus T$. Es el entero [Redundancy.lost](../../../BandLoss.lean).
Definimos

$$
\begin{aligned}
s_T &= \sum_{i\in I}w(i)-\sum_{p\in P\setminus T} M(p)-|T|,\\
b_T &= s_T+m W^-_T,\\
B_T &= \sum_{p\in T}\left(\sum_{i\in E_p(T)} w(i)-1\right)_+,\\
S_T &= \left\{p\in T:\sum_{i\in E_p(T)}w(i)>1\right\}.
\end{aligned}
$$

El resultado [simultaneous](../../../UpperWitnessFinite.lean) tiene un solo
reparto dado $f$ y entrega una función de extremos izquierdos $x$ antes de
cuantificar $T,w,M,m$. Se cumplen

$$
 |H_T|\ge |T|+b_T,\qquad
 |V|+B_T\ge b_T+N_0(T),\qquad
 B_T\le |S_T|.
$$

Para cada $p\in S_T$ se tiene
$E_p(T)=E_p(U)=\{x(p),x(p)+p\}$, con suma de pesos mayor que uno.
Todas las fibras dobles de $U$ son disjuntas, incluidas las que no
contribuyen a un perfil. Cada diferencia es el primo que identifica
la fibra. Dos cotas para distintos $T$ pueden contar una misma pareja.
La [variante con omisiones](../../../UpperWitnessFinite.lean) permite asignar
solo $H_T\setminus F$ si cada punto de ese dominio recibe un testigo en
$T$. El término de error pasa a ser $|H_T\cap F|$. Para un reparto
incompleto en $U$, [restrict_deal](../../../UpperWitnessDeal.lean) conserva
el mismo $F$ en cada $T$, que puede incluir puntos cubiertos. Tomando $F=V$
el error es exactamente $|V|$ en todas las restricciones.

### Argumento

1. Si $i\in H_T$ recibió el testigo $p\in P$, entonces $p\in T$.
   De lo contrario habría un acierto fuera de $T$. Así se restringe $f$
   incluso si las clases de dos primos altos se solapan. Una posición
   cubierta por un primo de $P\setminus U$ nunca entra en el reparto.
2. Según [Repair.top_card](../../../RepairReserve.lean), la clase completa
   de $p>n/2$ en $I$ tiene a lo sumo dos puntos. Si hay dos, su diferencia
   positiva es múltiplo de $p$ y menor que $2p$. Por tanto es $p$.
   La inclusión $E_p(T)\subseteq E_p(U)$ es igualdad cuando la primera
   tiene dos puntos. Las fibras para primos distintos son disjuntas porque
   $f$ es una función. Los lemas están en
   [UpperWitnessPairs](../../../UpperWitnessPairs.lean).
3. La [cota de precios](../../../UpperWitnessPrice.lean) usa
   [Weighted.sum_price](../../../WeightedRows.lean) con masa entera en la
   clase elegida. En cada posición,
   $w(i)+m(d_i-1)_+\le w(i)d_i+w(i)1_{d_i=0}$.
   Sumando se obtiene $|T|+b_T\le\sum_{i\in H_T} w(i)\le |H_T|$.
4. Cada fibra no vacía aporta como máximo una unidad más su ganancia.
   Las vacías aportan cero y las omisiones a lo sumo una unidad por punto.
   Esto acota la masa de $H_T$ por $|T|-N_0(T)+B_T+|V|$. Una fibra
   con ganancia positiva tiene exactamente dos puntos y gana a lo sumo
   uno. [UpperWitnessGain](../../../UpperWitnessGain.lean) demuestra también
   la identidad de $B_T$ con la suma restringida a $S_T$.

El [criterio de CenterMatching](../../../CenterMatching.lean) caracteriza
la existencia de una asignación completa de un conjunto de huecos por
todos los primos libres mediante el ahorro de una pareja por primo doble.
[RepairReserve](../../../RepairReserve.lean) puede cambiar las clases de la
reserva para cubrir los puntos restantes uno a uno. Aquí se conservan
los representantes de la realización dada incluso si hay huecos.
El resultado es una condición necesaria simultánea. No decide si se puede
completar la cobertura.

## Límite bajo hipótesis de precios

Tomamos $Q=n/\log n$, $P=\{p\ \mathrm{primo}: e^\xi n^{1/e}<p\le n\}$
con $\xi$ real fijo y $U$ toda la mitad superior. El lema
[shifted_cut](../../../UpperWitnessBands.lean) identifica el corte para
$n>1$ con el exponente $e^{-1}+\xi/\log n$ de [Weighted](../../../WeightedLimit.lean).
Para $n$ suficientemente grande se tiene $U\subseteq P$. Escribimos
$T_\beta=\{p\in U:p/n\le\beta\}$ con $1/2\le\beta\le1$ fijo.
El límite $|T_\beta|/Q\to\beta-1/2$ procede de
[Center.prime_cumulative](../../../CenterPrimes.lean).

En [UpperWitnessLimit](../../../UpperWitnessLimit.lean),
$\mathrm{Estimate}(\xi,T,w,M,m,b)$ exige precios como arriba para todo
$n$ suficientemente grande y $s_T/Q>d$ eventualmente para cada $d<b$.
En este enunciado $T,w,M$ dependen de $n$. El lema
`estimate_of_totals` acepta las dos entradas de B-222

$$
 \frac{\sum_I w(i)-nA}{Q}\longrightarrow 0,\qquad
 \frac{nA-(\sum_{P\setminus T} M(p)+|T|)}Q
      \longrightarrow D+e\xi A
$$

y cualquier $b\le D+e\xi A$. Para $w(i)=f_0(i/n)$ se usa el perfil
$f_0$ sin dividir por su área. El lema
[progression_price](../../../UpperWitnessPrice.lean) reduce el tope de
cada clase a una cota no negativa que valga en las progresiones
$i,i+p,\ldots,i+kp$ contenidas en $I$. En efecto, una clase no vacía se
parametriza así desde su primer punto hasta el índice $\lfloor(n-i)/p\rfloor$.
Por tanto se puede tomar $M(p)=M_{f_0}(p/n)$ del §2 de B-222. Quedan como
entradas externas los precios de esas progresiones, la estimación de las dos
sumas y los datos de los perfiles. El barrido racional por sí solo no
establece los límites sobre primos.

Para una sucesión de conjuntos $T=T(n)\subseteq U$ con
$|T|/Q\to t$, los lemas `eventual_holes` y `eventual_pairs` dan,
uniformemente en $a,f$, las dos consecuencias siguientes.

* Para cada $c<t+b$, eventualmente $|H_T|>cQ$.
* Para $d+\delta<b$ y $rt<d$, eventualmente $|V|\le\delta Q$ implica
  $|S_T|>dQ$ y $|S_T|>r|T|$ en toda realización. Cada pareja cuenta
  dentro del emparejamiento global del reparto fijado.

### Especialización numérica

Los [teoremas numéricos](../../../UpperWitnessNumbers.lean) ponen $\xi=0$.
Las hipótesis `ProfileA` y `ProfileB` son instancias de `Estimate` con
las cotas racionales truncadas hacia abajo por el
[verificador de B-222](../paresfinales/verificar.py).

| Perfil | $\beta$ | $m$ | $b$ | $c$ | $d$ | $r$ |
|---|---:|---:|---:|---:|---:|---:|
| A | 0,92 | 0,1297514 | 0,0372820244 | 0,45728 | 0,03728 | 0,0887 |
| B | 0,75 | 0,0873109 | 0,0035738426 | 0,25357 | 0,00357 | 0,0142 |

Para la cota adicional $|H_U|>0{,}53728Q$ se exige además $M_A(p)\ge1$
eventualmente para todo $p\in U\setminus T_{0{,}92}$. En la prueba escrita
de B-222 el precio vale uno ahí, por el cálculo del borde con máximo
$0{,}9944996$ para dos puntos y la opción de un punto de peso uno.
[saving_mono](../../../UpperWitnessBands.lean) permite ampliar la ventana.
La cota $|S_{T_{0{,}92}}|>0{,}0745|U|$ usa $|U|/Q\to1/2$.

En `numerical_pairs` los márgenes de $b-d$ son $0{,}0000020244$ y
$0{,}0000038426$. Así se admite **$|V|\le 2\cdot10^{-6}Q$** con un
umbral común en $n$, incluso para repartos distintos en cada tamaño.
Toda sucesión con $|V|=o(Q)$ satisface eventualmente esta condición.
Una hipótesis $|V|=o(n)$ no basta para esta deducción. No se prueba una
imposibilidad de emparejar ni una mejora de la cota de primer orden
para el problema 688.

### Anidamiento con la condición de peso

Durante el trabajo, la referencia local principal avanzó hasta
`be79fd9f837794d0e2cd4ca16f82d551df317b60`, versiones 62/8/99, sin cambiar
las fuentes de la ficha. Leí mediante `git show` el alcance de B-222 y el
dictamen añadido en `research/reviews/lectura_pares/informe.md`, SHA-256
`bdff55bbeaaa3327a964a06b68a310281fe958cff41afafa3804b0cc4b97aa22`.
A `lectura_pares` se debe en particular la observación del §6 formalizada
en `nested_pairs`. Si A vale al menos $0{,}1297514$ en todo $I$ y al menos
$0{,}9016248$ cuando $n\le8i\le7n$, cada fibra doble de la restricción
corta pertenece a $S_{T_{0{,}92}}$ para A. En efecto, $n/2<p\le3n/4$
obliga a que al menos uno de $i,i+p$ esté en ese tramo central. La suma
es al menos $1{,}0313762$. La fibra sigue siendo la misma al ampliar el
subconjunto. El control de este paquete comprueba ambos mínimos en los
nudos de A, incluidos $1/8$ y $1/2$. Se pasa de los nudos a todo el intervalo
por linealidad a trozos y simetría en la prueba escrita. Esta precisión
requiere el mínimo central además de las hipótesis de `numerical_pairs`.

## Comprobaciones y relevo

Se cotejaron las ocho huellas SHA-256 de la ficha B-226 de
[la instantánea del catálogo](../../../docs/research/priority-state.json)
y se leyeron los textos de B-106 y B-109, las fuentes Lean citadas, el
informe de B-222 y su verificador. Los dos programas se ejecutan desde la
raíz de esta copia.

```sh
python3 -B research/packets/paresfinales/verificar.py --self-test
python3 -B research/packets/paresfinales/verificar.py
python3 -B research/packets/parejas_lean/verificar.py --self-test
python3 -B research/packets/parejas_lean/verificar.py
```

El control alterado de B-222 salió con código 10 en la suma de fase
`0 199800 2`. El ordinario salió con código 0 y dio

```text
A 372820244 8927312679 1297514000 1701984 80364
B 35738426 8286745897 873109000 1342233 32242
CONTROL_OK B-222
```

El [control nuevo](verificar.py) enumera para $0\le n\le11$ todos los
representantes de dos familias, la de todos los primos hasta $n$ y la de
la mitad superior, sin duplicar la familia si coinciden. Para $U$ toda
la mitad superior prueba todos los repartos con omisión opcional y
todos los subconjuntos $T$. Usa pesos constantes 0, 1/2 y 1, además de
un perfil asimétrico en sextos. En $n=17$ se añade la elección
$a(11)=a(13)=1$, $a(17)=3$. En el reparto con $f(1)=f(12)=11$,
$f(3)=17$ y $f(14)=13$, al tomar $T=\{11,13\}$ se puede cambiar
$f(1)$ a 13 de forma que su clase todavía cubre el punto. La pareja
$\{1,14\}$ resultante falta en el reparto global. La mutación detecta
precisamente ese fallo con código 10. La pasada sin mutación comprueba
3 439 elecciones, 7 167 repartos, 27 986 restricciones y 111 944 casos
ponderados, con `CONTROL_OK B-226` y salida 0. Entre ellos hay 494 casos
con alguna pareja de peso exactamente uno y 701 con ganancia positiva.
La repetición de los dos modos del control nuevo con Python 3.12.14 y
`-B -O` dio los mismos resultados.

### Compilación dirigida

Lean 4.36.0, ocho módulos y 47 teoremas en `Erdos688.Witness`. Se usaron
los módulos base ya construidos y un directorio exclusivo para los ocho
objetos nuevos. Las órdenes equivalentes desde la raíz de la copia son

```sh
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH
export LEAN_NUM_THREADS=1
mkdir -p /workspace/scratch/round20/oleans226
export LEAN_PATH=/workspace/scratch/round20/oleans226:$(cat /workspace/scratch/round20/leanpath198)
for M in UpperWitnessDeal UpperWitnessPairs UpperWitnessPrice UpperWitnessGain \
         UpperWitnessFinite UpperWitnessBands UpperWitnessLimit UpperWitnessNumbers
do
  flock /workspace/scratch/lean.lock lean -DwarningAsError=true \
    -o /workspace/scratch/round20/oleans226/$M.olean $M.lean || exit 1
done
```

Cada fichero final terminó con código 0, sin avisos. Se sustituyó un nombre
obsoleto en Gain y se precisó `Finset.mem_sdiff` en Bands antes de compilar
sus dependientes. Los 47 `#print axioms` siguen el orden de las declaraciones
y devolvieron exclusivamente `[propext, Classical.choice, Quot.sound]`.
Se cotejó la lista de nombres con las declaraciones y se comprobó la
ausencia de admisiones, axiomas propios y decisiones nativas. La compilación
completa, la reproducción con un comprobador externo y la lectura independiente
de los tipos de B-226 corresponden a la integración.

Se repitió el cotejo de las ocho entradas con la referencia local
`1a1a1b397c762bebdd6bc1f7276349fbea5f2a0a`, versiones 62/8/99, sin cambio
en las fuentes de la ficha ni en Lean. No hay remoto configurado.
`git diff --check` terminó con código 0 y la comprobación
`git diff --no-index --check /dev/null RUTA` de cada fichero nuevo no dio
avisos. `python3 tools/check_public.py` dio código 0 y `Control local OK`
con 2 133 archivos, 406 módulos, 215 lemas y objetivos, 84 investigaciones
y 5 reservas en la copia asignada.

### Huellas SHA-256 de las fuentes nuevas

```text
2ddeaebd145b60a168a248308df7f9fba95acdeb37613040800dec5a748f95ab  UpperWitnessBands.lean
4e2c80c2284d801d4fd103c543cc6f50ac8b26871a2765bea1a6347936a614ba  UpperWitnessDeal.lean
c6aea577333712ef7d52e7fa37a78d575af7f63eeda93f08e5826da8f9228cfd  UpperWitnessFinite.lean
b9501db964215611805655112d785dd7dcdb63a57ecf0185141417993d94bd1c  UpperWitnessGain.lean
fec2b4c58d2b4f76c475b140b1f53a8395b55653a8a2560b8e5363340dd2465a  UpperWitnessLimit.lean
37a565425b95af832d62e714fc9f15ba00d52a8ac637c6af8f8198cb8ef0bb5a  UpperWitnessNumbers.lean
6e004725526be6109e86e3383d07cd5ddee305d0dd31168663fd98a4ea632b01  UpperWitnessPairs.lean
5c37accea065d9bc295dccb3c4ccd62fdaaf57ef62a9915e91ca2d4b88f8a1ca  UpperWitnessPrice.lean
f57907b349ec7eb9309e8494558468ab606d163760eb285e417dce1489cb5695  research/packets/parejas_lean/verificar.py
```

La huella de las ocho fuentes Lean mediante
`sha256sum UpperWitness*.lean | sha256sum` es
`b8a406138536f5dbef43caba717620b4c0211ce6da22f74c40561150ccbf46b5`.

**Siguiente ensayo.** Para los huecos producidos por las clases bajas,
formar las aristas de diferencia prima con ganancia positiva y agruparlas
por conflictos en puntos o en primos. Comprobar si un único emparejamiento
puede alcanzar a la vez ambas cuotas, empezando por los casos finitos
donde cada cuota por separado es alcanzable. La dificultad es obtener un
déficit uniforme en todas las elecciones inferiores.
