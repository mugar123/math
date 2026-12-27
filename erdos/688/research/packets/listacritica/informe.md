# B-147 · Lista exacta en la escala de Dickman

Codex-Orca B-147, 26 de diciembre de 2026. Propuesta escrita para revisión.

## Enunciado

Para **cada constante fija** $0<\kappa<1/4$ (por ejemplo $1/5$), sean
$$
 L=\log n,\quad Q=n/L,\quad \rho(u)=\kappa/L,\quad y=n^{1/u},
 \qquad g=\lfloor n\exp(-5\sqrt L)\rfloor,
$$
con $\rho$ la función de Dickman. Para todo entero $n$ suficientemente grande existe una familia de clases, una por cada primo impar hasta $n/2$, tal que para **todo** $2\le z\le y$ la criba por sus clases con $z<p\le n/2$ deja exactamente el mismo conjunto $H$ de posiciones de $[1,n]$. Con todos los primos de $P=(n/2,n]\cap\mathbb P$ y los óptimos de [B-136, §1](../residuoexacto/informe.md),
$$
 F(H)=|H|,\qquad I(H)=|H|-g.
$$
Para $D=\lfloor n/2\rfloor$ todos los $i\in H$ cumplen
$\gcd(i-D,\prod_{3\le p\le y}p)=1$ (productos sobre primos). Solo se afirma coprimalidad con los primos impares indicados. Hay puntos de ambas paridades.

La modificación geométrica consiste en centrar el intervalo y conservar, por cada primo de reserva liberado, los dos puntos opuestos $-q,q$. Se estrechan las ventanas activas para que ninguno de estos puntos intervenga en una pareja alta. El segundo término del teorema de los números primos aporta el margen para el ajuste. Otra criba, aplicada al primo usado para borrar cada intruso, evita **todos** los impactos sobre los dos signos de la reserva.

## 1. Dos estimaciones auxiliares

Usamos $\rho=1$ en $[0,1]$, $t\rho'(t)=-\rho(t-1)$ para $t>1$, el equivalente de de Bruijn $-\log\rho(t)\sim t\log t$ y el teorema de Hildebrand en la [forma recogida en el informe cuarto](../cuarto/informe.md) para contar los enteros positivos con factores primos $\le y$, incluido 1. Para $v=\log x/\log y$,
$$
 \Psi(x,y)=x\rho(v)\left(1+O_\epsilon(\log(v+1)/\log y)\right)
 \quad (\exp((\log\log x)^{5/3+\epsilon})\le y\le x).
$$
Aquí $u\sim\log L/\log\log L$, $\log y=L^{1-o(1)}$, de modo que se aplica con $x=n/2+O(1)$. Entonces $v=u+O(1/\log y)$ y en el tramo entre ambos argumentos $|\rho'|\le\rho(u-2)=L^{-1+o(1)}$. Por ello $\rho(v)=\kappa/L+o(1/L)$. En
$J=[1-D,n-D]\cap\mathbb Z$ hay en total
$$
 \Psi(D-1,y)+\Psi(n-D,y)=(\kappa+o(1))Q                       \tag{1}
$$
lisos con signo, excluido el cero.

Damos la versión del lema fundamental que necesitamos para evitar depender de la uniformidad de una formulación externa. En un intervalo de $N$ enteros se excluyen $0\le b_p\le4$ residuos por primo $5\le p\le z$, con $z\to\infty$ y $\log z=o(\log N)$. El recuento es, uniformemente, de orden
$$
 N V,\qquad V=\prod_{5\le p\le z}(1-b_p/p)\gg(\log z)^{-4}.       \tag{2}
$$
La última desigualdad se sigue de Mertens. Para la primera, dividir los primos en bloques $(z^{2^{-j-1}},z^{2^{-j}}]$, $j\ge0$, hasta agotar los primos $\ge5$. Por Mertens la suma de $b_p/p$ en cada bloque está acotada por una constante absoluta $C$ y su producto local $V_j$ está separado de cero uniformemente, pues $b_p/p\le4/5$.

En cada bloque sea $U_j$ la truncación de inclusión-exclusión a orden par $k_j=2(K+j)$, y $L_j$ la de orden $k_j+1$. Si $A_j$ indica pasar el bloque, $0\le A_j\le U_j$ y $L_j\le A_j$. Por telescopado,
$$
 \prod U_j-\sum_j(U_j-L_j)\prod_{i\ne j}U_i
 \le\prod A_j\le\prod U_j.
$$
En el modelo de residuos independientes la esperanza de $U_j-L_j$ es a lo sumo $C^{k_j+1}/(k_j+1)!$. Elegimos $K$ fijo tan grande que la suma de estas cotas divididas por los respectivos $V_j$ sea menor que $1/4$. Así la esperanza superior está entre $V$ y $e^{1/4}V$, y la inferior es al menos $3V/4$ por independencia entre bloques. En las expansiones cada módulo cuadrado libre $d$ aparece a lo sumo una vez por cada una de las dos cotas (en las correcciones solo un bloque rebasa el orden par). Todos satisfacen
$d\le B=z^{\sum_{j\ge0}(k_j+1)2^{-j}}=N^{o(1)}$.
El error total al sustituir las esperanzas multiplicadas por $N$ por recuentos es a lo sumo $\sum_{d\le B}4^{\omega(d)}\le B^3$ por el teorema chino del resto y $4^{\omega(d)}\le d^2$. Esto es $o(NV)$ y prueba (2).

En particular, uniformemente para $0<|t|\le n$ y $1\le |j|\le3$, hay $o(Q)$ primos $q>n/4$ hasta $n/2$ con $|t+jq|$ primo mayor que $n/4$. En efecto tomamos $z=\exp(L^{3/4})$ y excluimos los ceros de $q(t+jq)$ módulo cada primo entre 5 y $z$. Son dos residuos salvo en los divisores de $t$, donde hay uno. Por (2) y Mertens el número buscado es
$$
 \ll n(\log z)^{-2}\prod_{5\le p\mid t}(1+1/(p-2))
 \ll n L^{-3/2}\log L=o(Q).                                     \tag{3}
$$
El producto para $p\le L$ es $O(\log L)$ por Mertens y la convergencia de la suma de $p^{-2}$. Para $p>L$ hay a lo sumo $L/\log L$ factores. El caso $t=0$ se tratará antes del borrado.

## 2. Ventanas centradas y etiquetas

Sean $w=n/L^3$ y
$$
 R=\mathbb P\cap(n/4+w,n/2-30w),\qquad C_R=R\cup(-R).
$$
En $J$ los únicos múltiplos no nulos de cada $q\in R$ son $\pm q$. Los puntos activos bajos son impares en $X=-n/2+[5w,15w]$, los altos pares en $Y=[5w,15w]$. Las distancias desde $Y$ a $C_R$ son inferiores a $n/2$. Los puntos de $C_R$ entre sí o con $X$ tienen diferencias pares. Además $X,Y,C_R$ son disjuntos.

Usamos la construcción combinatoria de [B-136, §§2–3](../residuoexacto/informe.md) con [las precisiones de su alcance](../residuoexacto/alcance.md). Detallamos los cambios para justificar que esa prueba todavía da los objetos requeridos. Como en la idea de [B-138](../cortedos/informe.md), para $b=\lceil4L^{2/5}\rceil$ tomamos los primeros $b$ primos desde 5 en $\mathcal B$ y $M=6\prod_{p\in\mathcal B}p$. Así $\log M=o(\sqrt L)$ y $M$ supera cualquier potencia fija de $L$. Elegimos el residuo $r$ con más primos en $n/2+[4w,6w]$. Por el TNP con error $O(x/\log^5 x)$ respecto de $\operatorname{li}(x)$ y promedio hay $\gg w/(ML)$ y $r$ es reducido.

A cada etiqueta $U\subset\mathcal B$ de tamaño $\lfloor b/2\rfloor$ asignamos el residuo bajo $t_U$ impar, igual a $r$ módulo 3 y a $(1+1_{p\in U})r$ módulo cada $p\in\mathcal B$. El alto es $t_U+r$. Ninguno se anula módulo ningún divisor primo impar de $M$. Un primo de $U\setminus V$ divide la diferencia desde el bajo de $U$ hasta el alto de $V$, y el cruce inverso usa $V\setminus U$. Ambos conjuntos son no vacíos para etiquetas distintas. Esos divisores son menores que las diferencias. Cada lado tiene residuos distintos entre etiquetas. Las $\ge2^b/(b+1)$ etiquetas bastan para $T=\lceil\exp(L^{2/5})\rceil$ copias por cada uno de $O(\sqrt L)$ grupos.

En el §3.1 de B-136 mantenemos $N_0=\lceil n/M\rceil+1$ para los índices de la progresión. La densidad es ahora $\gg L^{-4}$, de modo que sigue bastando $d=O(\log L)$ en la cota de Kelley y Meka de $N_0^2 2^{-O(d^{12})}$ ternas para densidad $\ge2^{-d}$. Con $E=\exp((\log L)^{13})$ quedan al menos $N_0^2/E$ progresiones positivas, y por Cauchy al menos $N_0^3/E^2$ pares con extremo mayor común. El descarte de pasos con desplazamientos demasiado próximos cuesta $O(N_0^2(1+N_0/E^4))$ como allí. Así hay pasos fijos $h_1,h_2\le w$, múltiplos de $M$, y $\gg N_0/E^2$ bases con los cinco primos separados por $\Delta=n/E^4$. La selección por esfera no cambia, pues $\Delta=o(w)$ y $\log M=o(\sqrt L)$. Da al menos $n\exp(- (\log 12+2+o(1))\sqrt L)>g$ bases. Usamos $g$ de ellas y los $5g$ colores $S$ de sus ciclos.

En el §3.2 sustituimos el tope de $A$ por $n/2+10w-n^{9/10}$, manteniendo las condiciones $q\in P$, $q\equiv r\bmod M$ y $q\notin S$. Escribimos $a_0=|A|\le n/M+1$. Para los ciclos y ventanas el parámetro bajo parte de $-n/2+7w$ y recorre el residuo de la copia en un intervalo de longitud $Z=\lfloor n^{4/5}\rfloor$. Los bajos quedan entre $-n/2+7w-o(w)$ y $-n/2+8w+o(w)$ y los altos entre $11w-o(w)$ y $14w+o(w)$ por las fórmulas de B-136, ya que el ancho $W\sim\Delta/1000$ es $o(w)$. Para las parejas exteriores redondeamos al residuo bajo más próximo a
$$
 (-n/2+20w-q)/2
$$
con empate hacia abajo y añadimos el múltiplo común de $M$ en $[0,Z]$. Para $q=n/2+e$ los extremos ideales son $-n/2+10w-e/2$ y $10w+e/2$. El margen exterior de $n^{9/10}/2$ basta. Dentro de cada grupo exterior la paridad del índice da el mismo redondeo, luego los cruces siguen siendo medias. En los ciclos y ventanas las diferencias cruzadas intragrupo quedan a distancia $\le 2W$ de la ventana de primos, por debajo del nuevo tope.

Así se conservan las comprobaciones de cifras, normas y separación de centros de B-136 §3.2, que solo usan las diferencias dentro de cada copia. Entre copias actúan las etiquetas. Se obtiene una progresión de al menos $Z/(2M)$ traslaciones de paso $M$ por copia de grupo. Después de elegir una versión por objeto quedan $2g$ ciclos y $a_0$ parejas disjuntos. Todas las diferencias primas altas son de $S\cup A$ y las de $S$ son exactamente las de los ciclos prescritos.

## 3. Coprimalidad y supervivencia

Llamamos ordinarios a los primos $y<p\le n/2$ fuera de $R$. Para una versión $V$ de un objeto definimos su soporte por los divisores ordinarios de los $v-d$ con $v\in V$, $0\le d\le16$. Son enteros no nulos de módulo a lo sumo $n$, por lo que hay a lo sumo $68u$ primos en el soporte. Elegimos las traslaciones de copias de grupos uniforme e independientemente. Para cada objeto fijo, los primos impares hasta $y$ que dividen $M$ ya se evitaron. Cada otro primo impar hasta $y$ prohíbe a lo sumo cuatro residuos del índice de traslación, pues el paso es invertible. Por (2) con $N\ge Z/(2M)$ y $z=y$ la probabilidad de evitarlos todos es $\gg(\log y)^{-4}$.

Examinamos las versiones del mismo objeto por orden. Guardamos la versión si pasa esa prueba y su soporte no toca los soportes del objeto ya guardados. Condicionando en todo el pasado de ese objeto, la probabilidad de choque antes de imponer la prueba es
$$
 O(Tu(1/y+M/Z))=o(L^{-4})
$$
por unión sobre los $\le68Tu$ primos y las $\le68$ expresiones afines. Como $L/\log y=u\to\infty$, la probabilidad condicional de guardar es al menos $a=L^{-4}$. Si $X_0$ es el número guardado, iterando la esperanza condicional,
$$
 \mathbb E e^{-X_0}\le(1-(1-e^{-1})a)^T,\qquad
 \Pr(X_0\le aT/2)\le e^{-(1/2-e^{-1})aT}.
$$
Una unión sobre $O(n)$ objetos permite fijar las traslaciones con al menos $aT/2$ versiones guardadas por objeto. La independencia entre objetos diferentes no hace falta.

Cada primo ordinario elige independientemente cero con probabilidad $1-\eta$, $\eta=L^{-6}$, y cada residuo de 1 a 16 con probabilidad $\eta/16$. Para cada versión guardada quedan al menos doce residuos no nulos admisibles en cada primo del soporte. Su supervivencia tiene probabilidad al menos $\beta=(3\eta/4)^{68u}$. Por disjunción de soportes dentro de cada objeto, la probabilidad de perder todas sus versiones guardadas es $\le\exp(-aT\beta/2)$. Como $u\log L=o(L^{2/5})$, la unión de estos fallos es $o(1)$.

Fuera de $C_R$ cada punto no nulo que no sea liso tiene un divisor ordinario, salvo posiblemente $(n+1)/2$ si $n$ es impar y este número es primo. En efecto los múltiplos de reserva ya se clasificaron y no hay más valores absolutos posibles mayores que $n/2$. La esperanza del número de estos supervivientes no lisos fuera de $C_R$ es a lo sumo $n\eta+1$. El cero sobrevive con probabilidad $\le\eta$ usando un solo ordinario. A su vez ningún $t\in C_R$ es múltiplo de un ordinario. Los divisores ordinarios de $t-d$ con $1\le d\le16$ dan una probabilidad de pérdida $\le16u\eta$ por punto. La esperanza del total de pérdidas en $C_R$ es pues $O(Qu\eta)$. Por Markov la suma de ambas cuentas (no lisos adicionales y pérdidas) es $\le n/L^3$ con probabilidad $1-o(1)$. Fijamos una realización que además cubre cero y conserva una versión guardada por objeto.

Elegimos una de estas versiones por objeto, con unión $H_*$ de tamaño $8g+2a_0=o(n/L^2)$. Denotamos por $B$ la lista de **todos** los supervivientes ordinarios fuera de $C_R\cup H_*$. Contiene, en particular, cualquier otro punto superviviente de versiones no elegidas que quede fuera de esa unión. Por (1),
$$
 |B|\le(\kappa+o(1))Q.
$$
Llamamos completos a los $q\in R$ cuyos dos signos siguen vivos. Si $R'$ es su conjunto, $|R\setminus R'|\le n/L^3$. Cada pérdida individual incapacita a lo sumo un par. Dejaremos en cero toda la reserva incompleta, sacrificando a lo sumo $2n/L^3$ puntos respecto del total inicial.

## 4. Limpieza y ajuste exacto

El TNP con el error indicado da, para $m=|P|$,
$$
 |R|=(1/4+o(1))Q,\qquad
 2|R'|-m=(\tfrac12\log 2+o(1))n/L^2.                                  \tag{4}
$$
En efecto $2|R|-m=3\pi(n/2)-2\pi(n/4)-\pi(n)+O(w+1)$ y se sustituye $\pi(cn)=cn/L+c(1-\log c)n/L^2+O(n/L^3)$ para $c$ fijo. La pérdida al pasar a $R'$ es de orden menor.

Apartamos dos primos completos $r_1\in(0{,}28n,0{,}29n)$ y $r_2\in(0{,}40n,0{,}41n)$, disponibles por el TNP y la cota de incompletos. Para cada $t\in B$ damos a un primo nuevo $q\in R'$ distinto de ellos la clase de $t$, exigiendo que evite $H_*\cup C_R$. Cada punto de $H_*$ descarta a lo sumo un primo, por $0<|t-v|<n$ y $(n/4)^2>n$. Si se toca $C_R$, entonces $t+jq$ es un primo con signo de módulo mayor que $n/4$ para algún $1\le |j|\le3$, porque $t\notin C_R$ y el diámetro de $J$ es $n-1$. Como $t\ne0$, (3) descarta en total $o(Q)$ primos uniformemente. Así en cada paso quedan al menos $(1/4-\kappa-o(1))Q$ opciones, incluso descontados los ya usados. Se procesa toda la lista aunque haya borrados repetidos. Los $s=|B|$ primos especiales conservan exactamente sus dos signos dentro de su propio par y no perjudican a ningún otro par.

A todos los restantes damos provisionalmente cero. Esta clase no toca $H_*$, porque los únicos múltiplos no nulos son los del par propio. Quedan exactamente $|H_*|+2s$ puntos. Para llegar a $h=m+a_0+4g$ faltan
$$
 f=m-a_0-4g-2s\ge(1/2-2\kappa-o(1))Q,\qquad
 2(|R'|-s)-f=2|R'|-m+a_0+4g\to+\infty
$$
por (4). Las dos desigualdades dejan holgura incluso para reservar los dos primos apartados.

* Para liberar un par se da a su primo la clase de 1. En $J$ solo puede tocar $1,1-q,1+q$. El primero es ajeno a la lista permitida y los otros dos son pares de módulo mayor que $15w$ y distinto de todos los puntos activos pares. Se ganan dos puntos.
* Si $f$ es impar, primero se libera $r_2$ con esa regla y se da a $r_1$ la clase de $r_2$. Dentro de $J$ además de $r_2$ solo caben $r_2-jr_1$ para $j=1,2,3$. Están respectivamente en $(0{,}11n,0{,}13n)$, $(-0{,}18n,-0{,}15n)$ y $(-0{,}47n,-0{,}43n)$. Los dos primeros quedan fuera de las zonas permitidas y el tercero es par y está fuera de $Y$. Se ganan tres puntos, $\pm r_1$ y $-r_2$.

Completamos por parejas con los primos completos libres fuera de los dos apartados. La limpieza de $B$ se fijó antes de las clases provisionales, por lo que no reaparece ningún otro punto. El conjunto en coordenadas trasladadas es exactamente $H_*$ más los puntos aislados de $C_R$ conservados, hasta cardinal $h$. Los puntos de $H_*$ son coprimos con el producto de primos impares hasta $y$ por la selección de versiones y los de $C_R$ por su tamaño y primalidad en valor absoluto. En coordenadas originales sumamos $D$ a cada clase y a cada punto. Ponemos la clase de $D$ en cada primo impar hasta $y$. Ninguna subfamilia de estas clases cambia la lista.

## 5. Óptimos y alcance

En los dos ciclos de cada índice ponemos peso $1/2$ sobre cada arista. El color central compartido recibe una unidad, igual que cada color repetido en un ciclo, y los demás reciben a lo sumo una. Las parejas auxiliares reciben peso uno. El peso total es $4g+a_0=h-m$, que permite saturar los $h$ puntos con el presupuesto sobrante en individuales. En el emparejamiento entero con colores distintos, tomar dos aristas en un ciclo exige el color central, luego se logran a lo sumo tres por índice usando $S$. Se alcanzan tres como en B-136 §6, y se añaden las parejas auxiliares disjuntas. Todas las parejas adicionales de colores de $A$ juntas siguen sujetas al tope de $a_0$ por colores, incluidas las accidentales. Así $\nu=3g+a_0$ y la identidad $I=\min(h,m+\nu)$ da el resultado.

El margen $1/4-\kappa$ es propio del gasto de un primo completo por intruso. En esta elección aleatoria los lisos perdidos son también $o(Q)$ con probabilidad $1-o(1)$, pues salvo los a lo sumo 16 valores $t=d$ la misma unión sobre divisores de $t-d$ cuesta $O(u\eta)$ por liso. Por tanto para $\kappa>1/4$ la receta de asignar un primo distinto a **cada** elemento de la lista inicial típicamente excede la reserva. No se resuelve el extremo $1/4$, ni se descartan limpiezas más eficientes. No se obtiene conclusión para clases inferiores que puedan volverse a elegir ni para I o II del problema original.

Los insumos externos son el TNP cuantitativo clásico indicado, Mertens, de Bruijn, Hildebrand y Kelley–Meka en las formas escritas. Se utiliza la prueba combinatoria revisada de B-136 en el alcance señalado. No se han cotejado aquí las fuentes originales externas, ni se ha hecho auditoría global, formalización, ejecución de lean_gate o revisión entre familias de B-147.

## 6. Control reproducible

[verificar.py](verificar.py) ensaya dos intervalos centrados con un bloque explícito de dos ciclos, sin parejas auxiliares y con parámetros finitos elegidos para el ensayo. Se da a cada ordinario el menor residuo entre 0 y 16 que evita los activos. Se reconstruye la lista completa, se borra cada intruso con un primo completo distinto y se vuelve a cribar desde cero en coordenadas originales, primero al corte superior y después al añadir cada primo impar menor o igual. Se comprueba la coprimalidad, se enumeran todas las diferencias primas altas por su extremo par y se calcula el máximo entero por subconjuntos de aristas. La cuenta fraccionaria comprueba las capacidades de extremos y colores a semipesos.

| $n$ | Corte | Reserva completa de 18 799 | Especiales | Ajuste | $F$ | $I$ |
|---:|---:|---:|---:|:---|---:|---:|
| 1 000 000 | 13 | 18 742 | 7 212 | par | 36 964 | 36 963 |
| 1 000 003 | 17 | 18 742 | 10 372 | impar | 36 965 | 36 964 |

Con `python3 verificar.py` se obtuvo `CONTROL_OK`, código 0 en aproximadamente un segundo. Con `python3 verificar.py --self-test` se fuerza cero en un primo especial, con resultado `VIOLATION: lista exacta 1000000 None [-396883, 396883, 500000]`, código 10. Se pierden ambos signos y reaparece un intruso. Estos ejemplos solo contrastan los pasos finitos indicados. No prueban la escala de Dickman, la selección asintótica de objetos ni los errores uniformes de la criba.
