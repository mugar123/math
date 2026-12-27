# B-272 · Revisión independiente de los signos por primo

Codex, `lectura_signos`, 27 de diciembre de 2026 UTC. Lote 143. Autor del
original, Codex `signos_primos`, lote 133. Base de la reserva
`8f439fb0117c2d573dc99c900e4df1ccdd16b4a1`, copia
`1457b61c76c1ce7117efb3cce1920edf32dc48be`, versiones 97/13/185. Revisión
escrita y cálculo independiente, sin ejecución de Lean.

**Pregunta y falsación.** En el núcleo triangular de B-270, una fase de módulo
uno por primo puede elegirse según el tamaño, antes de la entrada. ¿Controla
uniformemente la masa cuadrática sobre conjuntos pequeños o la norma en algún
exponente fijo mayor que dos? Contrasté primero el cuarto momento con y sin
adaptación a los signos. Busqué fallos de reducción de las fracciones, de
uniformidad en los pesos y de paso del toro a las celdas, además de posibles
pérdidas de constante en el umbral de (38). Para (49) comprobé la posición de
cada indicador antes de aplicar Cauchy. El criterio de parada fue reconstruir
los pasos (1)–(49) del manuscrito exacto o aislar el primer fallo y determinar
qué sobrevive.

**Dictamen favorable como prueba escrita** a (1)–(49) con los alcances que
siguen. En §10 conviene distinguir el número de incidencias simples del soporte
efectivo si se anula un coeficiente. La precisión del §5 de esta lectura no
cambia ninguna cota. Para una entrada previa se controla el cuarto momento
promediado en los signos. Para las entradas elegidas después, falla incluso
el control uniforme de la masa cuadrática sobre conjuntos de densidad
decreciente. Se puede fijar el conjunto antes que los signos. En las celdas
fijas de (40) se elige al final el vector dual dentro de ese conjunto.

La condición (49) se refiere a otra suma de cuadrados y queda **abierta**.
Se ha demostrado la implicación condicional, sin mejora de $1/e$ ni solución
de ninguna de las dos partes del #688. El anexo A es una deducción del lector
para el caso restringido, separada del dictamen.

## 1. Fuentes y cobertura

Leí en su totalidad el [manuscrito](../../packets/signos_primos/informe.md)
y el [programa](../../packets/signos_primos/verificar.py) objeto de la reserva.
Cotejé la ficha y los relevos para B-272, el procedimiento, el estado, el
diario, el registro de intentos y los antecedentes pertinentes. Se conserva
la atribución del §13.1 a `signos_primos` y al orquestador. Esta lectura no
depende del trabajo en curso sobre (49).

Las rutas de esta tabla son relativas a `research/packets/` salvo cuando
empiezan por `docs/` o `research/`. Las huellas son SHA-256.

| Fuente | Huella |
|---|---|
| `signos_primos/informe.md` | `c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2` |
| `signos_primos/verificar.py` | `c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe` |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `multiplicador_primos/informe.md` | `ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9` |
| `multiplicador_primos/alcance.md` | `504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6` |
| `multiplicador_primos/verificar.py` | `7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1` |
| `research/reviews/lectura_multiplicador/informe.md` | `8af480f1236f2d9a603da86f3d6a64dddb8b70b277a7acc135cfaaf33df892ec` |
| `operador_filas/alcance.md` | `8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b` |
| `operador_filas/informe.md` | `f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121` |
| `espectro_farey/alcance.md` | `d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d` |
| `espectro_farey/informe.md` | `488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2` |
| `espectro_farey/verificar.py` | `9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db` |
| `energia_espectral/alcance.md` | `81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6` |
| `energia_breve/informe.md` | `ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb` |
| `energia_breve/alcance.md` | `5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4` |

Además de las cinco fuentes de la tarjeta y los alcances, leí B-270 completo,
los §§4–6 de su dictamen, el recuento en B-266 §§1 y 5, la criba en B-259
§§2–2.1 y los §§1–2, 4 y 6 de B-273. Su informe conserva la huella de
`2eef07cca28fc48ff24298caac04920dffcde347`. Los dos programas antecedentes
se ejecutaron como controles positivos. La evidencia de B-227 solo da
contexto. No se precisa su resultado de fases, la selección arbitraria de
esquinas de B-273 ni la bibliografía de B-270 §6. La revisión de los
antecedentes se limita a estas dependencias y comparaciones.

## 2. La entrada y el orden del sorteo · (1)–(3), (7)–(11)

Fijo $1/e<u<v<1/2$, $2v\le\alpha<1$, $N=\lfloor n^\alpha\rfloor$,
$A=\mathbb P\cap(n^u,n^v]$ y $I=[1,n]\cap\mathbb Z$. En adelante $E_B$
lleva divisor $n$ y $\ell^r$ usa conteo, salvo indicación de media local.
Escribo $s_F=\sum_{p\in F}1/p$ para las masas recíprocas. El peso $W(j)=(N-|j|)_+/N^2$ da radio $N-1$. El interior exacto es
$J=[N,n+1-N]\cap\mathbb Z$. Escribo $T_p$ para la convolución por
$W(j)(p1_{p\mid j}-1)$, $T_\beta=\sum_{p\in A}\beta_pT_p$ con
$|\beta_p|=1$ y $Qf=(\sum_p|T_pf|^2)^{1/2}$.

En (1) se puede fijar primero $E\subset J$, de cardinal
$\le\lfloor hn\rfloor$. La norma de la salida es el máximo de
$\Re E_I f\overline{T_{\bar\beta}g}$ sobre $g$ en $E$ con norma de conteo
$\le\sqrt n$. Fijado $g$, la fase de $T_{\bar\beta}g$ realiza el máximo
en $f$ y el soporte de $g$ sirve como $E$. También se admite el soporte
vacío. Esta igualdad usa los complejos en ambas optimizaciones. Para signos
reales se puede restringir a reales en ambas, sin postular igualdad de los dos
valores resultantes.

**Reducción a pérdidas.** Tomo la franja auxiliar $C$ de §2, de masa
recíproca límite positiva, disjunta de $A$. Para $\alpha>2v$ el mayor
extremo superior $d$ cumple $d<\alpha/2$. En la frontera tomo $C$ por
debajo de $A$ y $d=v$. Hay una clase $I_p$ por primo de la unión.
Si $D=\sum I_p$, $H=I\cap\{D\ge2\}$ y $w=E_I(D-1)_+$, entonces
$|H|/n\le w$ y $E_H D\le2w$. Con $|c_p|\le1$ y $D_c=\sum c_p I_p$,
los términos $c_p\bar c_q I_p I_q$ para $p\ne q$ se cuentan en cualquier
intervalo $B\subset I$ con un error de a lo sumo uno por pareja antes de
dividir por $n$. El coste de la diagonal en $H$ es $\le2w$ y el de completar
el término principal es $\le\sum p^{-2}=O(n^{-1/e})$. Se obtiene (7).
Esto también da $E_H D^2=s_{A\cup C}^2+O(w+n^{2d-1}+n^{-1/e})$, compatible
con la normalización corregida de B-259.

Si $S=\sum_A\bar\beta_p/p$, pongo $a=\min(1,s_C/|S|)$, tomando uno si
$S=0$. Los pesos $a\bar\beta_p$ y $-a S/s_C$ suman cero con medida $1/p$.
Quedan solo ondas $l/p$, $0<l<p$, de energía de coeficientes
$\le s_A+s_C$. En $J$ se pueden usar las clases periódicas completas. La
estimación de colas del §3 de esta lectura da error $O(n^{4d}/N^2)$
en el símbolo respecto a $\beta_p$ en $A$ o a cero en $C$ si $2d<\alpha$.
La desigualdad dual de (10) transforma esto en (8). En el borde
$\alpha=2v$ elijo $0<\epsilon<v-u$ fijo y quito las ondas con
$p>n^{v-\epsilon}$. Su coste en norma dos es
$O(\sqrt{\log(v/(v-\epsilon))})+o(1)$ por (10) y la cota global del símbolo.
Para las demás basta la distancia $n^{-2v+\epsilon}$ a cada centro distinto
y el coste es $O(n^{-\epsilon})$. Se toma primero el límite en $n$.

Retirar $1_HD_c$ cuesta $O(\sqrt w)+o(1)$ por (7) y Parseval. Para
$D_A$ en $E=H\cap J$, (7) da norma $\ge s_A-O(\sqrt w)-o(1)$.
Restar $s_A$ cuesta a lo sumo $s_A\sqrt w$. Queda
$\min(s_A,s_C)\le a s_A\le U_{\beta,n}(w)+O(\sqrt w)+o(1)$, uniformemente.
Un déficit fijo en $U_{\beta,n}(h_0)$ respecto de $a s_A$ para unos signos
en cada tamaño grande impondría $w\ge c_0>0$ por monotonía. En efecto
$w>h_0$ ya da margen y para $w\le h_0$ lo impone el error $O(\sqrt w)$.
El exceso no disminuye al agregar clases. Cualquier $e^{-1-c_0}<t<1/e$ incluye
ambas franjas y la masa de incidencias por sitio de todos los primos
$n^t<p\le n$ es $\le-\log t+o(1)$, con redondeo $\le\pi(n)/n$. Al
descontar $c_0$ queda menos de uno. Tampoco cubriría un corte mayor,
pues se podrían agregar a voluntad las clases omitidas. Este paso trata el
supremo sin exigir que se alcance.

**Reconstrucción del cuarto momento.** Para (10), tras trasladar el soporte
a $[1,b]$, sobre el arco de longitud $1/R$ de cada muestra se integra el
cuadrado de módulo de su polinomio $P$ y se cobra su oscilación por la
integral de $2|P P'|$. Los interiores son disjuntos y
$\|P'\|_2\le2\pi b\|P\|_2$, dando $R+4\pi b$. La versión dual tiene la
misma constante para el cuadrado de la norma.

Para un bloque de $N$ sitios uso las funciones $A_p(t,a)$ del original
con $t$ real en el bloque y $a$ libre módulo $p$. Es crucial tomar el
supremo en $t$ **por resto** antes de usar los cruces. Si $V$ es la suma
de $|f|^2$ en los tres bloques dividida por $N$, Parseval en $a$ y (10)
con $R=n^{2v}\le2N$ dan
$$
 \sum_p p^{-1}\sum_a |A_p(t,a)|^2\ll V,\qquad
 \sum_p p^{-1}\sum_a |\partial_t A_p(t,a)|^2\ll V/N^2
$$
casi en todo $t$ para la segunda. Intervienen todos los armónicos salvo cero,
y sus fracciones son distintas. Se usan $|W|\le1/N$ y $|W'|\le1/N^2$.
Para cada resto basta dos veces el cuadrado inicial más $2N$ veces la
integral del cuadrado de la derivada. Esto prueba (11), también si se
toman subconjuntos de primos.

Cada pareja $p\ne q$ admite a lo sumo $N/(pq)+1$ visitas por par de restos.
La suma de los términos mixtos es $O(N V^2)$ por bloque y
$\sum N V^2\le9\sum|f|^4$. Con un solo resto se obtiene la cota de orden
dos en $(x,p)$. Para la diagonal se puede interpolar esta última estimación
con la cota de norma infinito $\le4$ para el operador lineal
$f\mapsto (T_pf(x))_{x,p}$. En la prueba por niveles del original,
la parte $|f|\le\lambda/8$ aporta $\le\lambda/2$ porque cada núcleo tiene
norma uno de conteo $\le4$. La medida del nivel restante se acota por
$O(\lambda^{-2})\sum_{|f|>\lambda/8}|f|^2$, que al integrarse contra
$4\lambda^3$ da la cuarta potencia. En la interpolación de $Q$ entre dos
y cuatro las integrales dan los factores $1/(r-2)$ y $1/(4-r)$.
La densidad de las entradas finitas permite (2) en toda la recta.

Para complejos $z_p$ y signos reales simétricos independientes,
$$
 \mathbb E\big|\sum_p\sigma_p z_p\big|^4
  =\big(\sum_p|z_p|^2\big)^2+
      4\sum_{p<q}(\Re(z_p\bar z_q))^2
  \le3\big(\sum_p|z_p|^2\big)^2 .
$$
Al fijar la entrada, Cauchy en el conjunto elegido al final y después en
la esperanza prueban (3). La fórmula exige que los $z_p$ estén fijados
antes del sorteo. El control del §9 de esta lectura la rompe al adaptar
la entrada con los mismos signos, incluso con indicadores disjuntos.
Para un primo aislado la norma uno del núcleo sí da $4\sqrt h$.

## 3. Cubos, fracciones y crecimiento de la norma · (6), (12)–(19)

En los §§4–6 del original $d$ pasa a ser la dimensión. Escojo
$u<\rho<v$ y $10\eta<\min(3\rho-1,\alpha-2\rho,\rho-u,v-\rho)$.
Los dos primeros márgenes son estrictos, incluso para $\alpha=2v$. Pongo
$P=\lfloor n^\rho\rfloor$, $H_0=\lfloor n^\eta\rfloor$,
$L=\log\log n$ y $m=2^d$.

* En $\binom{2a}a$ cada primo aporta al logaritmo a lo sumo $\log(2a)$,
  pues en cada potencia la diferencia de suelos vale cero o uno. Los
  primos de $(a,2a]$ dividen el binomial. Las cotas $4^a/(2a+1)$ y
  $4^a$, con suma por escalas de dos para la superior, dan las constantes
  asintóticas $\log2$ y $8\log2$ de §4.1 sobre $\pi(x)\log(x)/x$.
  En particular $32\log2>8\log2$ deja masa suficiente en $(P,32P]$.
  Al contar factores de $\lfloor x\rfloor!$, el error por redondeo es
  $O(x)$ por la cota superior para $\vartheta(x)$ y el coste
  $O(\sqrt x\log x)$ de las potencias de orden mayor. Las potencias con $j\ge2$
  aportan $O(1)$ a la suma con divisor $p^j$. Se obtiene
  $\sum_{p\le x}\log(p)/p=\log x+O(1)$, y la sumación parcial contra
  $1/\log x$ da la masa recíproca con error $O(1/\log x)$ al incluir
  la constante de integración. Estas cuentas sirven para todos los
  extremos reales de esta revisión.
* En cada bloque de $H_0$ sitios, extender por cero al grupo de tamaño
  $2H_0$ permite aplicar Cauchy. Promediar en la última dirección y el
  origen da la media del cuadrado de la media en el origen del producto
  de dimensión anterior. Iterar da la densidad elevada a $m$. Dos
  representantes de una arista en $[-H_0+1,H_0-1]$ que coinciden módulo
  $2H_0$ son iguales, así que las direcciones se levantan simultáneamente
  a enteros. El origen identifica el bloque. Tras perder $<H_0$ posiciones
  y aplicar convexidad entre bloques salen al menos
  $P H_0^d\exp(-mL-O(m+d))$ tuplas, como en (13).
* Para los índices prohibidos en (12), una coordenada de $h$ queda
  determinada por las otras $d-1$. El cociente entre el descarte y la
  cota anterior es $\le n^{-7\eta/8+o(1)}$, pues
  $B_n^d\le n^{\eta/8}$ y $mL=o(\log n)$. Los desplazamientos de todas
  las formas son entonces distintos. En dimensión fija basta que $B_n$
  supere el tamaño de los índices de la lista fija. En dimensión
  creciente $B_n\to\infty$ y la lista es $\{0,1,2\}^d$.

**Criba de la forma adicional.** Fijado $h$ válido, junto a los $m$
vértices se añade un desplazamiento, en total $t=m+1$. Con
$R=t!\prod_{i<j}|s_i-s_j|$, para cada primo $\ell\nmid R$ hay exactamente
$t$ raíces y $\ell>t$. En los libres de cuadrados coprimos con $R$ de
tamaño $\le D=\lfloor P^{1/9}\rfloor$, la inversión del autor equivale a
$$
 \lambda_a g(a)=\frac{\mu(a)}G\sum_{r:\ a\mid r}j(r).
$$
En particular $\lambda_1=1$, $|\lambda_a|\le a$. Las raíces módulo un
mínimo común múltiplo $c$ tienen densidad $g(c)$ aunque $c>D$.
Se tiene $1/g((a,b))=\sum_{r\mid(a,b)}1/j(r)$ primo a primo. Por tanto
la forma de masas es $\sum_r j(r)/G^2=1/G$. El cuadrado mayoriza a las
tuplas buscadas porque todos sus primos superan $D$. El error al sumar
por $q$ cuesta a lo sumo $D^2$ parejas por $D^2$ de pesos por $D^2$ de
raíces. El control independiente verifica además por enumeración de
raíces cada fila de la ecuación de mínimo en una lista cerrada por divisores.

En el producto de $1+j(\ell)$ hasta $z=D^{1/(10t)}$ los divisores
sorteados incluyen cada $\ell$ permitido con probabilidad $t/\ell$.
La esperanza de $\log a$ es $\le(\log D)/10+O(t)$, de modo que sobrevive
al menos la mitad por Markov. La desigualdad
$(1-1/\ell)^t\ge1-t/\ell$ y la suma armónica hasta $z$ dan
$G\ge\frac12(\log z\,\varphi(R)/R)^t$. Los divisores primos
$\le(\log n)^2$ cuestan $O(L)$ en $R/\varphi(R)$ por la estimación de
recíprocos. Los mayores cuestan $\exp(O(t^2/\log n))$ porque
$\log R\ll t^2\log n$. Se obtiene (14). Al sumar en $h$ y en las formas
adicionales el cociente de su primer término respecto de (13) es
$\exp(-L+o(L))$. En efecto $t\log(tL)=o(L)$ incluso para
$d=\lfloor\log_2(L/(\log L)^2)\rfloor$, y $\log|\mathcal F|=O(1+d)$.
El otro término da $P^{-1/3}n^{o(1)}$. Queda demostrada la prescripción
de **todos** los compuestos de la lista junto con los vértices primos.

**Símbolo y portadora.** Por ortogonalidad aditiva y recuento de diferencias,
el símbolo es la suma indicada en §5 de traslaciones de
$F_N=N^{-2}|\sum_{j=0}^{N-1}e(j\,\cdot)|^2$. La serie geométrica y
$\sum W=1$ dan $F_N(s)\le\min(1,(2N\|s\|)^{-2})$ y $|F_N'|\le2\pi N$.
Con separación $\Delta=n^{-2v}$, tras el centro más cercano, la distancia
del $j$-ésimo restante es al menos $j\Delta/2$. La suma de los picos
sin pesos es a lo sumo $1+(N\Delta)^{-2}\sum_{j\ge1}j^{-2}$.
Para una cola a distancia $\tau\ge\Delta$ basta sumar en ambos sentidos
$(2N(\tau+j\Delta))^{-2}$, de coste $O((N^2\Delta\tau)^{-1})$.

Para $s=b\cdot h$ y $1\le a\le A_*=\lfloor n^{3\rho-\alpha-3\eta}\rfloor$,
el defecto de la aproximación $a(q-s)/q^2$ a $a/(q+s)$ es exactamente
$a s^2/(q^2(q+s))$. Multiplicado por $N$ cuesta $O(d^2 n^{-\eta})$.
Si $a$ es coprimo con el producto de la lista, la fracción reducida de
denominador compuesto queda separada de **todo** centro, y la de
denominador primo de todos salvo el propio. La distancia residual es
$\gg n^{-\rho-v}$ después del desplazamiento. La cola cuesta
$O(n^{\rho+3v-2\alpha})$, a lo sumo $O(n^{\rho-v})$. Esto da (15)
incluido el borde. Sin portadora la frecuencia de (16) es
$O(n^{\rho-\alpha-2\eta})=o(n^{-v})$ para un índice fijo. No hay centro
en cero. El control negativo del §9 muestra el fallo de quitar la
coprimalidad con los compuestos.

En (17) la media sobre $q^2$ sitios anula cada monomio no constante
de índices hasta $2B_n$. Si $b_0\ne0$, $2B_ndH_0=o(q)$ impide
$b_0q=b\cdot h$. Si $b_0=0$ lo impide (12). Además
$A_* B_n=o(q)$, por lo que tampoco se anula el numerador módulo $q^2$.
La regla sirve en la dimensión creciente para cualquier grado fijo.

**Ganancia de norma.** Sea $\sigma=r-2\in(0,1]$ y $s=r/2$ en §6.
En la derivada de $\int|1+z/2-tz^2|^r$ el término inicial tras dividir
por $-r$ es $s(s-1)/8$. La suma de módulos restante es a lo sumo su
tercio por las razones de los coeficientes binomiales. Queda al menos
$\sigma/24$. La cota 12 para la segunda derivada se sigue de
$r(r-1)(7/4)^{r-2}$. Poner $t=\sigma/144$ da ganancia
$\ge(r-1)\sigma^2/3456$, suficiente para (18).

Tomo $a=1$ y la dimensión creciente. Aplicar $T_\beta^*T_\beta$ al
producto con el término $-tz^2$ selecciona por (15) el producto sin él
con error uniforme $O(2^d n^{-\kappa})$. La suma de módulos de coeficientes
cuesta a lo sumo $2^d$. Es (19). La aproximación por arriba y por abajo
con error $\sigma^2/(4\cdot3456)$ se exige en **un** factor y con
polinomios no negativos. La cota inferior $|1+z/2|^r\ge1/8$ permite
restar el error. La regla de medias aplicada al producto da la razón
de bases $\ge1+\sigma^2/55296$ al usar que el denominador es $\le8$.
El error uniforme de (19) es relativo $o(1)$ porque la norma del producto
objetivo es al menos su norma dos $(5/4)^{d/2}$.

Repetir muchos períodos y cortar los bordes para el operador fijo justifica
pasar de la norma periódica a la de la recta. La isometría
$f(x)\mapsto\overline{f(-x)}$ conjuga cada convolución a su adjunto
en el mismo exponente. Al sacar la raíz del producto de normas resulta
exactamente $\gamma_r=\log(1+\sigma^2/55296)/(2r\log 2)$ en (6), con el
suelo de $d$ absorbido en la constante.

En la familia completa, para $r>\alpha/v$ y
$\max(u,\alpha/r)<b<b'<v$, los valores en centros de
$(n^b,n^{b'}]$ son $\beta_p+o(1)$, incluso en $\alpha=2v$.
$|K_\beta(0)|\le \pi(n^v)n^v/N=o(1)$ y el numerador cero cuesta $O(1/p)$.
La media descontada tiene módulo al menos $1-o(1)$. Un desplazamiento
no nulo de módulo $<N$ admite a lo sumo dos divisores primos de la
franja por $3u>1$. Ponderar por $1/p$ fuerza $\|K_\beta\|_1\gg n^b$.
Evaluar en cero con las fases conjugadas reflejadas da la potencia
$n^{b-\alpha/r}$. Para $r$ finito la potencia $r$ sumada de los pesos
de los divisores es $\ll_r Nn^{-rb}/\log n$ por bloques diádicos.
Hölder y la norma del funcional en cero dan el factor adicional
$(\log n)^{1/r}$. Como $\alpha/v<e$, se cubren todos los exponentes
mayores que dos. La banda de ensayo con $r=5/2$ necesita el argumento
de (6) o el de (4).

## 4. Un mismo testigo dual antes de las fases · (4)–(5), (20)–(32)

Escribo $g_0=(1+z)/\sqrt2$, $Y=|g_0|^2$, $G=\prod_{i=1}^k g_0(z_i)$ y
$S=|G|^2$. En la ley de densidad $Y$ respecto a Haar,
$\mu=\mathbb E\log Y>0$ por convexidad estricta de $y\log y$.
La varianza es positiva y el tercer momento absoluto finito porque
$y|\log y|^3$ está acotada en $(0,2]$. En la ley de densidad $S$ se
suman $k$ copias independientes. Con $M=\lceil e^{k\mu}\rceil$ y
$t=k^{1/4}$, los tres cortes logarítmicos de (20), centrados y divididos
por la desviación típica, son $o(1)$. Sustituir cada variable centrada y
normalizada por una normal con la misma varianza cuesta $O(k^{-3/2})$
para una prueba fija de tercera derivada acotada. Los términos de órdenes
cero, uno y dos coinciden. Dos aproximaciones suaves por encima y por
debajo de los semiejes bastan para tomar el límite $1/2$ en los tres casos.

Con la función de corte $\psi$ del original, tanto $c_k=\int S\psi$ como
$d_k=\int S\psi^2$ tienden a $1/2$. Los sumandos $U=G\psi$ y $R=|G|\psi$
tienen soporte de medida $\le e^{-t}/M$. Invertir cada coordenada con índice
uno conserva $S$ e intercambia $g_0(z)\bar z$ y $g_0(z)$. Los coeficientes
de $U$ en los vértices son iguales. Su producto interno con $G$ fija la
proyección exactamente en $c_k G$.

Para $H=2^{-k/2}\sum_{\epsilon\in\{0,1\}^k}\omega_\epsilon z^\epsilon$ de fases arbitrarias, (21) se verifica al
condicionar en todos los círculos salvo el último. Si
$H=(A+z_k B)/\sqrt2$, el cuadrado tiene ley $r+|AB|\cos\theta$ con
$r=(|A|^2+|B|^2)/2$. Para una prueba convexa la media es par y convexa en
el coeficiente del coseno y alcanza un máximo en $r$ dentro de $[-r,r]$.
Queda $rY$. La convexidad en $r$ separa las dos ramas y la inducción
para cada $Y$ acaba la prueba. Se usa la invariancia por **cualquier**
rotación del círculo. Con solo las cuatro raíces de la unidad y
$H=(1+\omega z)/\sqrt2$, la media de $(|H|^2-1)_+$ vale $1/4$ para
$\omega=1$ y $7/20$ para $\omega=(3+4i)/5$. El ensayo discreto del autor
con sus tablas de fases no basta para justificar el paso continuo.

Para $M$ bloques distintos de coordenadas, las variables
$Z_j=\min(|H_j|^2,M e^{-t})$ son independientes aun con pesos repetidos.
Por (21) aplicada al negativo del mínimo y (20), sus medias están entre
$1/2-o(1)$ y uno. La varianza de su media es $\le e^{-t}$ por
$Z_j^2\le M e^{-t} Z_j$. El paso a la raíz cuesta $\le e^{-t/4}$ en
media absoluta, lo que prueba (22).

Las variables $\tau_j$ de (23) son aquí coordenadas del toro, independientes
también de $z_0$. Tras integrar en ellas y en $z_0$, la diagonal es
$(\delta+1/2)d_k$, $\delta=0,1$. Los productos de bloques distintos
cuestan en norma uno $O(M(\int R)^2)=O(e^{-t})$. La unión de soportes
tiene medida $\le e^{-t}$ y $R=|U|$ asegura positividad si $\delta=1$.
Así $D_\delta\to\sqrt{2\delta+1}/2$. Al dividir por esta norma y proyectar
en ambas orientaciones se obtiene (25), con el factor $c_k/(2D_\delta)$.
Los coeficientes de los vértices antes de darles fase son reales.
En la orientación negativa se evalúa $H_j(\bar z)$ con el mismo peso
$\bar\beta_{p_b}$. Conjugado el polinomio completo se conjugaría también
el peso, lo que daría otra expresión para fases complejas.

Para $Z=\sum_j\tau_j v_j$ con $s=\sum|v_j|^2$,
$\mathbb E|Z|^4=2s^2-\sum |v_j|^4$. Interpolar entre uno y cuatro da
$\mathbb E|Z|\ge\sqrt{s/2}$. Junto a (22) se obtiene al menos $1/2-o(1)$
en cada una de las dos orientaciones. Al integrar en $z_0$ se gana el
factor $2/\pi$ sobre la suma de módulos, por rotación y la media de
$|\cos\theta|$. Sale $1/(\pi\sqrt{2\delta+1})$ en (26).
Para (27), todos los productos cruzados juntos cuestan $O(e^{-t})$
por la estimación anterior. Cada índice diagonal no nulo que use una
coordenada de bloque solo admite una copia, con coste $O(1/M)$.
Los índices no constantes que solo usan $z_0$ se anulan integrando en las $\tau_j$.
En particular $k\epsilon_k\to0$ para el supremo no constante de (27).

**Transferencia.** Para cada $k$ fijo se toma primero el corte fijo
$B(k)$ y después $n$ grande, con $d=(k+1)M$. La suavidad de las entradas
permite sumar absolutamente la cola de Fourier, eligiendo coste
$\le1/k$ después de multiplicarla por la cota del símbolo. Las potencias
de $z_0$ son $0,\pm1$. Para la negativa se usa el índice $-b$ de la
caja simétrica. Las reglas (15)–(16) reproducen (28). Los módulos de los
polinomios de salida tienen cotas y continuidad uniformes para $k$ fijo,
incluidas todas las fases. Se pueden aproximar por convolución con los
núcleos de Fejér producto. La regla de medias de (17) se aplica a cada
aproximante y el error de períodos incompletos es $O_k(q^2/N)=o(1)$
en todo tramo de longitud $\ge N$.

Para los bloques físicos de $4kN$ sitios más el resto final, el producto
$R_*$ de los denominadores de la caja fija cumple $\log R_*=O_k(\log n)$.
Entonces $\varphi(R_*)/R_*\gg_k1/L$ por el mismo recuento de divisores
y $2^{\omega(R_*)}=n^{o(1)}$ por $\omega(R_*)!\le R_*$. La inclusión
y exclusión deja $\gg_k A_*/L$ numeradores en la mitad superior.
Cada coincidencia de (29) descarta a lo sumo uno, aun si el factor que
multiplica a $a$ no es invertible módulo $q^2$. Basta que sea distinto
de cero y que su módulo por $A_*$ sea $<q^2$. Se pierden a lo sumo
$O_k(n^{1-\alpha+\eta/4})=o(A_*/L)$ por paso porque
$3\rho-1>10\eta$. Las decisiones son previas a los signos.

En un período completo cada $S_j$ tiene media exacta uno. Cubrir cada
bloque por períodos con exceso $<q^2$ da (30) sin requerir regularidad
del borde del soporte. Los interiores usados en (31) suman una proporción
$1-1/(2k)+o(1)$ para $k$ fijo. Cada sitio de ellos lee solo su bloque.
Descartar el resto es lícito para la media de módulos.

Para (32) se trunca el **cuadrado** a grado $B_n$ creciente. La cola de
coeficientes cuesta $O_{k,D'}(B_n^{d+1-D'})$ tras $D'$ integraciones por
partes. El exponente elegido en §9 da error uniforme $\le n^{-3}$.
El índice constante da uno en cada bloque. Para cualquier intervalo y
frecuencia trasladada, el modo no constante más próximo cuesta
$\le8kN\epsilon_k$. Por (29) todos los demás modos, sumados ya sobre
todos los bloques, cuestan $O(q^2\log q)=o(N)$ por la progresión
geométrica y la serie armónica. No hay un factor adicional igual al
número de bloques. Completar por cero cuesta $2(N-1)$ y completar por
uno no cuesta nada en el cuadrado. Tomar frecuencia cero e intervalo
entero controla la renormalización en ambos casos.

Escoger umbrales de $n$ crecientes para todos los $k$ y mantener cada
$k$ hasta el siguiente umbral impone a la vez los errores anteriores y
la cota $n^{o(1)}$ del máximo, para todo tamaño grande. Los testigos de
(4) están en $J$. Solo para el refuerzo $o(N/n)$ de (5) se rellena
$I\setminus J$. Por (1) se puede elegir la fase de la entrada tras conocer
$\beta$ en el mismo soporte dual $E_n$. Para signos reales y el testigo
real esa fase es un signo. Así se refuta el intercambio de orden en
(3), y Hölder en $E_n$ da divergencia para entradas acotadas y toda
norma de orden $r>2$ con media por $n$. Al promediar en signos se
obtiene también $E_I Qg_n\ge1/\pi-o(1)$ por Cauchy. Aquí la entrada de
$Q$ es el vector dual de norma dos uno, sin tope puntual uno.

## 5. Presupuesto, gaussiana y constantes · (33)–(38) y §10.3

Al retirar $H$, cada sitio lleva como máximo el módulo de un coeficiente.
Sumar por clase da el presupuesto $B_\beta^2$ de §10 más $o(1)$.
Tomar la fase óptima con módulo $B_\beta$ multiplica la cota dual por
ese factor. Se tiene $a s_A/B_\beta\le\sqrt{s_A}$ y si $\beta=1$ el
cuadrado de la razón es $s_A s_C/(s_A+s_C)\le(s_A+s_C)/4$.
La desigualdad $s_A+s_C\le1-\log 2+o(1)$ verifica las comparaciones de
§§2 y 10 con $1/\pi$ y con $1/(\pi\sqrt3)$ para el umbral mínimo.
En particular el obstáculo en (1) ya excede el margen de (9).

**Precisión sobre el soporte.** En §10, $(s_A+s_C+o(1))n$ es un
presupuesto superior y cuenta los simples bajo $w\to0$. Como igualdad
para el soporte de la función podría fallar. Con fases complejas,
$\sum_A\bar\beta_p/p$ puede anularse. En efecto los módulos posibles
de una suma de vectores planos de longitudes $l_i$ forman el intervalo
$[\max(0,2\max l_i-\sum l_i),\sum l_i]$, por inducción al añadir un
segmento y girarlo. Aquí $\max 1/p=o(1)$ y $s_A$ tiene límite positivo.
Al anularse la suma, el coeficiente de $C$ es cero. En tal caso cuéntense
solo los simples de $A$. Si se quiere respetar incluso el tamaño efectivo
del soporte en (33), se puede poner
$m_n=\min(\lfloor n s_A\rfloor,\#\{\text{simples de }A\})$.
Sigue cumpliéndose $m_n/n\to s=\log(v/u)$ por $E_H D\le2w$.
Esta precisión no requiere suponer que existan clases con $w\to0$.

**Reemplazo gaussiano.** La entrada compleja $V_*$ de §10.1 tiene
$D_*^2=d_k$ exactamente por integración en $\tau$. Su proyección
normalizada tiene factor $c_k/D_*\to1/\sqrt2$ ante $z_0 A_\tau$.
Para pesos reales la de $V_0$ tiene factor $c_k/D_0\to1$ ante
$\Re(z_0 A_\tau)$. El cambio de factor cuesta $o(1)$ en toda prueba de
constante de Lipschitz uno por $\int |A_\tau|^2=1$.

Condiciono en $z,z_0$ y contraigo cada $H_j$ a módulo
$\le\sqrt{M e^{-t}}$. La contracción por $\lambda\in[0,1]$ se realiza como
media de dos signos con probabilidades $(1\pm\lambda)/2$. Jensen y la
invariancia de $\tau_j$ minoran la esperanza original de toda prueba convexa
por la contraída. Es esencial que cada signo actúe sobre el sumando entero.
La suma de los cuadrados de los módulos contraídos, ya con factor
$1/\sqrt M$, es $r_z^2=M^{-1}\sum_j Z_j$. Salvo medida $o(1)$,
$1/2-o(1)\le r_z^2\le2$. Cada sumando tiene módulo $\le e^{-t/2}$ y
covarianza real igual a la mitad de su módulo al cuadrado por la identidad.

En dimensión fija, suavizar con una densidad de radio $\epsilon$ una
prueba de constante de Lipschitz uno cuesta $\le\epsilon$. Restando el
valor en el centro dentro de la integral de la tercera derivada del núcleo
se obtiene la cota $O(\epsilon^{-2})$. La suma de terceros momentos de los
sumandos y sus sustitutos gaussianos es $O(r_z^2 e^{-t/2})$. Se cancelan
los términos de órdenes cero a dos, de modo que
$\epsilon=e^{-t/8}$ da error $o(1)$ uniforme incluso en el umbral de las
partes positivas. La suma gaussiana tiene ley $r_z\mathcal Z$ para
densidad plana $\pi^{-1}e^{-|z|^2}$. Se puede bajar la escala a
$1/\sqrt2-o(1)$ por convexidad, añadiendo un resto gaussiano independiente
centrado para recuperar cualquier varianza mayor. La parte mala del toro
se descarta en la minoración y cuesta $o(1)$ en la referencia gaussiana.
Con los factores anteriores salen, respectivamente,
$\mathcal Z/2$, $\mathcal N/2$ y, al proyectar la salida compleja en
cualquier dirección, $\mathcal N/\sqrt8$. Aquí $\mathcal N$ es la normal
real de varianza uno. Quedan probadas (34), (35) y la comparación de
(37). Las partes positivas con umbral $\lambda\ge0$ son no negativas,
equicontinuas y uniformemente acotadas en cada familia compacta del toro
para $k$ fijo. Por ello la transferencia de §8 es uniforme y permite
escoger la dirección y el umbral después. La renormalización cuesta
$o(1)$ en media por la norma dos del operador.

**Constantes mejoradas.** En umbral cero, la referencia compleja da
$\sqrt\pi/4$. Así $\int |A_\tau|\ge\sqrt\pi/(2\sqrt2)-o(1)$ y vale
lo mismo para $B_\tau$, aun con otra lista de fases. El cálculo angular
de (26) da $1/\sqrt{2\pi(2\delta+1)}$ para ambas elecciones de $\delta$.
En el presupuesto cuadrático se supera $a s_A$ siempre que
$\log(v/u)<1/(2\pi)$. Para el testigo positivo adicional escribo
$x=\Re w$. Las identidades de $\chi$ se siguen de
$\chi(w)-\chi(-w)=x$ y
$\chi(w)^2+\chi(-w)^2=x^2+k^{-2}/2$. Así $\int\chi^2=(1+k^{-2})/4$,
$D_+^2\to1/8$ y la parte impar de la entrada normalizada es
$V_0/(2D_+)$. Las cotas del soporte, la suavidad y (27) se conservan
por el corte cerca de $G_j=0$, la mayorante $2R_j$ y la integración en
$\tau$. La parte par cortada tiene frecuencias de portadora no
clasificadas, pero multiplicar cada monomio por el símbolo conserva la
paridad y mantiene una familia acotada de polinomios de grado fijo.
En el toro, promediar en $z_0,-z_0$ deja como cota inferior la integral
del módulo de la parte impar. Se transfiere el módulo de la suma por la
misma aproximación uniforme y la cola cuesta $\le1/k$. El factor
$D_0/(2D_+)\to1/\sqrt2$ da $1/(2\sqrt\pi)$.

**Elegir los sitios.** Para valores reales $u_x$, la suma de los $m$
mayores dividida por $n$ es
$$
 \inf_{\lambda\in\mathbb R}
  \left((m/n)\lambda+E_I(u_x-\lambda)_+\right).
$$
Tomar como umbral el último incluido da igualdad aun con empates.
Para módulos basta $\lambda\ge0$. En la salida dual, la fase óptima en
esos $m$ sitios realiza la suma. Si $X$ es la referencia de módulo de
§10.2, el coste es al menos $b\min(m/n,\Pr(X\ge b))-o(1)$ al separar
$\lambda\ge b$ de $0\le\lambda<b$. Para $|\mathcal Z|/2$ la cola vale
$e^{-4b^2}$ y sale (33). Para $|\mathcal N|/2$ la cola en $11/10$
supera $e^{-4}$, por la cota inferior por partes del autor o la cuenta
racional del §9. Por tanto para $s<e^{-4}$ las dos pruebas mejoran
$s$ estrictamente. Multiplicar por $a$ y exigir $m\le n s_A$ respeta
la norma $a\sqrt{s_A}\le B_\beta$.

Para (36) se requiere $s=\log(185/184)$, un módulo $a_n$ separado de cero
en $m/n\to s$ entradas distinguidas, cota uno y media compleja $o(1)$.
Para $u_x=\Re(\gamma\bar y(x))$ con $y=T_\beta^*g_n$ y el testigo complejo,
$E_I y=o(1)$ porque $y$ vive en $I$, el símbolo en cero es acotado y
$E_I|g_n|=o(1)$. Esta vez se permiten umbrales negativos. En $[-1,0]$
basta la comparación en cero menos $m/n$, de límite inferior
$1/(4\sqrt\pi)-s$. Para $\lambda<-1$ basta $1-s-o(1)$. Para $\lambda\ge0$
se integra la parte lineal en $\mathcal N\ge x_0=51/20$, que da
$$
 \frac{\varphi(x_0)}{\sqrt8}+
 \lambda\big(m/n-\Pr(\mathcal N\ge x_0)\big)-o(1).
$$
El signo del coeficiente de $\lambda$ es positivo eventualmente. En (38)
la recurrencia de los $I_j$ da efectivamente
$I_5=8+9x^2+x^4-(15x+10x^3+x^5)I_0$. Con una integración independiente
obtengo
$$
 0{,}005386<\Pr(\mathcal N\ge x_0)<0{,}005387,\qquad
 0{,}005462<\varphi(x_0)/\sqrt8<0{,}005463 .
$$
En particular $0{,}00546>1{,}007s$ y queda margen para las celdas.

## 6. Qué se permuta dentro de las celdas · (36), (39)–(46)

**Cuotas y permutación.** Sea $b$ la media de la parte no distinguida
de la lista y $S$ la suma de las $m$ entradas distinguidas. En la fila
$i\le m$ se reparte una unidad por igual entre los $m$ mejores sitios
para la proyección según $v_i-b$, permitiendo cualquier desempate.
Cada columna recibe a lo sumo uno. Repartir su hueco por igual entre
las otras $n-m$ filas completa una matriz doblemente estocástica.
El objetivo inicial es exactamente
$$
 \Re(b E_I\bar y)+\frac1m\sum_{i\le m}|v_i-b|D_m(\gamma_i),
$$
con la dirección de $v_i-b$ cuando es no nulo. Por la condición de media,
$b=-S/(n-m)+o(1)$ y
$m^{-1}\sum_{i\le m}|v_i-b|\ge a_n-\Re(b\bar S)/(m a_n)\ge a_n-o(1)$.
El grafo de las entradas fraccionarias tiene grado mínimo dos entre sus
vértices no aislados. Un ciclo par admite dos sentidos de variación
alternada. En uno de ellos el objetivo lineal no decrece, y se puede
avanzar hasta que desaparezca una entrada fraccionaria. El proceso finito
conserva las sumas y entrega una permutación. El producto interno real
contra $g_n$ minora la norma de salida en su soporte por Cauchy, también
si la lista es real y el testigo complejo. Se obtiene (36). Las listas
del §2 con $w\to0$ cumplen las hipótesis por los simples de $A$ y el
coste $E_H D\le2w$ en la media. Las multiplicidades $\lfloor n/p\rfloor$
completadas con ceros también sirven por los redondeos y el equilibrio.

**Celdas crecientes.** Para $\alpha-v<\ell<\alpha$ se puede imponer
$\alpha-\rho+3\eta<\ell$. La frecuencia de un monomio fijo no constante
tiene valor absoluto $o(1)$ antes de reducir, y su módulo es
$\ge A_*/(2q^2)$ por el numerador entero no nulo. Así (39) permite
promediar en cualquier celda de longitud $\lfloor n^\ell\rfloor$ por
serie geométrica. Transfiere tanto (37) como la media cero de la salida
de referencia por la portadora. Se exige uniformidad en umbrales y
direcciones a $k$ fijo, lo que permiten las mismas familias equicontinuas.
Las celdas que cortan bordes cuestan en densidad $O(1/k)+o(1)$ y,
junto a las excepciones de las listas, se tratan por Cauchy y norma dos
global. En las otras se aplica la asignación anterior con divisor local.
Para las clases, el redondeo por primo da $O(n^d/\lfloor n^\ell\rfloor)$
para la media equilibrada anterior al recorte. Aquí $d$ vuelve a ser el
extremo superior de §2. El recorte cuesta en media absoluta $\le2w$.
Lo mismo da la proporción de simples de $A$, y Markov permite descartar
una fracción $o(1)$. En la diagonal $\ell_k=\alpha-v+1/k$,
$\rho_k=v-1/(4k)$ queda margen $3/(4k)$ para $3\eta_k$. Se eligen
los umbrales con $k$ fijo y $d\le\alpha/2<\ell_k$.

**Celdas fijas.** Para (40) se fija $L$ primero. Se repite la búsqueda de
(12) con $d=kM$ y todos los vértices en una misma clase módulo $(ML)!$.
El factor perdido en la densidad es fijo para $k,L$ dados y la criba
sigue excluyendo primos en todas las formas adicionales. Cada dirección
es múltiplo del factorial, luego $p_b\equiv q\bmod (ML)!$ incluso en los
compuestos. Como $q>ML$, todo $a_j\le ML$ y $L$ son coprimos con cada
$p_b$. Se toman $a_j$ en los intervalos disjuntos indicados, de resto
$-t_j q$ módulo $L$. Al imponer $a\equiv1\bmod L$ en (29), cada divisor
libre de cuadrados de $R_*$ impone una clase módulo su producto con $L$.
La cuenta principal se divide por $L$ sin multiplicar el error.

Para el índice soportado en la copia $j$, el entero
$(t_j p_b+a a_j)/L$ está en $[1,p_b-1]$ eventualmente porque
$a a_j=o(q)$. Es coprimo con $p_b$ por los dos controles de coprimalidad.
La distancia entre el centro de ese numerador y la frecuencia de
$w_j z^b$ es $a a_j(b\cdot h)^2/(Lq^2p_b)$. Se sigue (42) por el mismo
cálculo que (15), incluidas las repeticiones de $q$. Las $\tau_j$ son
ahora parámetros auxiliares únicos para **todo** el intervalo. El soporte
disponible es la unión de los soportes de $U_j$ evaluados en $J$, anterior
a la lista y a las fases.

En las coordenadas lentas, los índices se multiplican por $a_j\le ML$.
Cada monomio fijo no constante de esas variables tiene media cero en
$L q^2$ sitios, también cada $L$ enteros sobre $q^2$ muestras, por (12)
y $|a b\cdot h|<q^2$. Así se controla el soporte. Truncar los productos
del cuadrado del módulo a grado $\lfloor B_n/(ML)\rfloor$ cuesta
$\le n^{-3}$ a $k,L$ fijos. En (43) basta multiplicar por $L$ una
presunta igualdad módulo uno para reducirla a (29). El índice cero exige
$j=j'$ y todos los índices lentos nulos, pues los $a_j$ son distintos.
Su coeficiente total es uno. Los índices diagonales no nulos pertenecen
a una sola copia y cuestan $\le1/M$. Para cada pareja distinta el
índice de Fourier queda determinado y el coste por coeficiente es
$\le(\int |U|)^2/(M d_k)\le e^{-t}/M^2$. Incluso si coinciden parejas,
la cota agregada es $e^{-t}$. La malla de paso $1/(Lq^2)$ cuesta
$O_L(q^2\log q)=o(N)$. Se conserva (5) para $|g_\tau|^2$ tras normalizar,
uniformemente en todas las elecciones auxiliares.

**Comparación en una celda.** $F_B$ es el máximo de formas lineales reales
de norma $\le1/\sqrt L$. En una celda interior se congela la parte lenta
con error uniforme $o(1)$ porque $a a_j/q$ y $a a_j H_0/q^2$ tienden a
cero, con $k,L$ fijos. La rotación inicial de cada portadora se absorbe
en la ley de $\tau_j$ para esa esperanza. Para cada resto $r$ hay
$M/L+O(1)$ copias y el $W_r$ de §11.7 satisface
$$
 \frac{1/2-o(1)}L\le\mathbb E W_r\le\frac{1+o(1)}L,\qquad
 \operatorname{Var} W_r\le e^{-t}(1/L+O(1/M)).
$$
Las dos medias necesarias se transfieren a los inicios de celda de cada
bloque con error $\le e^{-2t}$ al tomar $n$ grande en función de
$k,L$. Se usa aproximación uniforme y el coste de períodos incompletos
$O_{k,L}(q^2/N)$. Chebyshev con desviación $e^{-t/4}$ y unión sobre los
$L$ restos fijos da (44) salvo una fracción $o(1)$. Se permite que las
celdas excepcionales dependan de $\beta$, sin depender de $\tau$.

La contracción radial afecta al vector de $L$ coordenadas completo.
Antes del factor $c_k/\sqrt{d_k}$ sus sumandos tienen norma máxima
$\sqrt L e^{-t/2}$ y suma de normas al cuadrado $\le2L$. Reemplazar
$\tau_j$ por gaussianas complejas conserva la covarianza real de cada
vector de dimensión $2L$. El coste de los terceros momentos es
$O_L(e^{-t/2})$, y la prueba suavizada del §5 de esta lectura sirve
uniformemente sobre las listas. Las gaussianas agrupadas por resto tienen
varianzas complejas $W_r$. Por Jensen se puede bajar cada una a
$(1/2-o(1))/L$ retirando un resto independiente centrado. Solo entonces
la matriz de caracteres normalizada por $\sqrt L$ entrega componentes
independientes de idéntica ley gaussiana. Multiplicar por
$c_k/\sqrt{d_k}\to1/\sqrt2$ da la escala $1/2$ de (45).
La mera ausencia de correlación en las sumas originales sería insuficiente.

Con $m=\lceil0{,}00540 L\rceil$, el número de proyecciones gaussianas
$\ge x_0/\sqrt8$ es $\le m$ y el de positivas es $\ge m$ salvo probabilidad
$O(1/L)$. Es consecuencia de (38) y Chebyshev. Completar la suma con
positivos la aumenta, y en la excepción se pierde a lo sumo dos veces
la media de módulos. Por Cauchy la pérdida esperada es $o(1)$.
En cada realización se redondean las cuotas como arriba. El primer término
con $b$ tiene esperanza cero y la media de $|v_i-b|$ es al menos
$a_n-2\epsilon_0$ porque $m<L/2$ y la media de la celda tiene módulo
$\le\epsilon_0$. Para las celdas descartadas y los sitios sobrantes, la
identidad aporta esperanza cero con $g_\tau$ **antes** de normalizar.
Se suman las esperanzas de los máximos por celda, de modo que no hace
falta independencia entre ellas. Alguna elección común de $\tau$ logra
la media global. La normalización uniforme y Cauchy dan (40).

Como comprobación del margen en esta etapa, basta tomar
$\epsilon_0=10^{-5}\min(1,a_0)$ y $L\ge10^{24}$ para las listas
abstractas. Por las cotas racionales del §5, los dos fallos de recuento
tienen probabilidad conjunta $\le(10^{10}+9)/L$, y el segundo momento
de cada proyección es $1/8$. La pérdida esperada es $<10^{-7}$.
El producto
$(1-10^{-5})(1-2\cdot10^{-5})(0{,}005462-10^{-7})$
supera $0{,}00546$. Esto solo verifica la elección de las constantes en
el límite de (40). No da un primer $n$.

**Aplicación de (46).** Para el promedio en $R=\lfloor\sqrt L\rfloor$
sitios la identidad de Parseval de §11.9 vale porque $R<p$. (10) da
coste medio cuadrático $O(1/R)$. La diferencia de medias en la celda
usa a lo sumo $2R$ valores con coeficientes $\le1/L$ en módulo.
Su multiplicidad es acotada y (10) en $[1,n+R]$ permite cobrar
$O(R/L)$. Esto basta para (46).

También comprobé directamente el paso para $L$ fijo. Indexando las celdas
completas por $j$, el número $X_p(j)$ de impactos en $Lj+[1,L]$ es un
indicador de $L$ restos distintos de $j$ módulo $p$, ya que $p>L$.
Para $p\ne q$, $X_p X_q$ cuenta $L^2$ restos módulo $pq$. Si hay
$B=\lfloor n/L\rfloor$ celdas, el error de la media de $X_p/L$ respecto de
$1/p$ es $\le1/B$ y el del producto normalizado respecto de $1/(pq)$
también. Al centrar y sumar con pesos de módulo $\le1$, la media del
cuadrado de las medias locales es
$\le(s_A+s_C)/L+O(n^{2d}/B)$. El error tiende a cero con $L$ fijo.
Tras el recorte, en media absoluta se paga a lo sumo $2wn/(LB)$.
Aplicado a los pesos equilibrados y a los de $D_A-s_A$, Markov y
$s>0{,}00540$ dan las hipótesis de (40) aumentando $L_0$ según haga
falta. Para las listas de multiplicidades enteras sin clases, al muestrear
sin reemplazo la covarianza de dos extracciones centradas es el negativo
de la varianza dividido por $n-1$, y la varianza de la media es $\le1/L$.
Se obtiene alguna distribución válida por la misma cota de excepciones.

Las permutaciones conservan cada etiqueta y desplazan cada sitio menos
de $L$ lugares. Nada las obliga a trasladar los valores de un primo de
una manera compatible con una sola clase suya. No dan una asignación
nueva para el #688.

## 7. Elección de los primos y variantes del símbolo · (47)–(48)

1. **Selección anterior.** Si $A'\subseteq A$ tiene masa recíproca
   $\ge\zeta>0$, quitar dos franjas exteriores suficientemente estrechas
   deja al menos $\zeta/2$. Algún intervalo diádico interior contiene
   $\gg_\zeta P/\log n$ primos elegidos, con $\rho=\log P/\log n$ alejado
   de $u,v$. Sirve el mismo $\eta$ para todos esos $\rho$. En (13) se
   cuentan solo elegidos y en (14) todos los primos. La restricción a una
   clase módulo $(ML)!$ para (40) pierde un factor fijo en la densidad.
   Los testigos pueden depender de $A'$. Se conservan (2)–(6), (33),
   (36) y (40) con las hipótesis indicadas en §12.1. El acercamiento de
   $\ell$ a $\alpha-v$ no forma parte de esta deducción. Tampoco se
   transfiere automáticamente la potencia de §6 tomada junto a $v$.
   Por ejemplo, si $A'$ termina en $n^{v'}$ con $u<v'<v$, la norma es
   $\le4\#A'=O(n^{v'}/\log n)$, incompatible con $n^{b-\alpha/r}$
   para $v'<b<v$ y $r$ suficientemente grande. Para $r>3$ sí sirve
   $n^{u-\alpha/r}$ por la masa interior elegida.
2. **Selección posterior.** Retirar los primos de los vértices cuesta
   $o(1)$ de masa haciendo $2^d\le n^{1/k}$ en los umbrales.
   Entonces (28) tiene referencia cero, y lo mismo vale para (42) con
   su propio cubo. Para las salidas junto a los bordes basta la entrada
   a distancia $\le2N$ de algún extremo. Por (5) su masa cuadrática es
   $O((n/(kN)+1)N/n)=o(1)$, y la norma dos del operador está acotada.
   En la versión positiva con $\chi$ se retiran también los primos de
   los $J_k$ centros más próximos a cada frecuencia del corte par en
   cada bloque. La cola de la serie cuadrática cuesta $O(1/J_k)$ y
   basta $J_k$ fijo según $k$ para absorber los coeficientes del corte.
   El coste de masa es $O_k(n^{1-\alpha-u})=o(1)$ porque $\alpha+u>1$.
   Los mismos bordes y el máximo del símbolo controlan la versión
   cíclica. Se puede entonces tomar una mitad de la masa original con
   error $\le n^{-u}$ entre los primos restantes.
3. **Ventanas y cuadrado.** Con todos los signos positivos el símbolo
   de los primos no retirados es $\ge1-o(1)$ en sus ventanas de radio
   $(\log n)^3/n$ por el pico propio. Son disjuntas porque $2v<1$.
   Parseval cíclico fuerza que la suma de las energías $e_p$ sobre esos
   primos sea $o(1)$. Así el déficit total positivo vale $s_A-o(1)$,
   en sentido opuesto a la condición necesaria B-273 (27). Para (47)
   el cuadrado en el toro de cada testigo real tiene media uno y no
   es constante por el soporte. Para $k$ fijo se elige un coeficiente
   no constante de módulo $c'_k>0$, se incluye en el corte, y se exige
   $c'_k\ge n^{-1/k}$. Al evaluar en la frecuencia del primer bloque,
   el término propio tiene módulo al menos $4kNc'_k$. Los demás cuestan
   $O(q^2\log q)+n^{-2}$ y los términos constantes en los bordes y la
   renormalización cuestan $O(q^2)$ por ser la frecuencia no nula en
   la malla. Se puede hacer el error menor que $kNc'_k$ con $k$ fijo
   antes de pasar al siguiente. Junto con (5) esto prueba el exponente
   de (47), incluso con relleno. No se logra el $0{,}264$ de B-273 con
   $\alpha=0{,}999$.
4. **Perfiles (48).** Con grado $\le CN$ y decaimiento de orden
   $1+\delta$, la suma de la cola se acota por
   $O_{C,\delta}((N\Delta)^{-1}(N\tau)^{-\delta})$ para
   $\tau\ge\Delta$, por integración de la potencia. En (15)
   $N\tau\gg n^{\alpha-\rho-v}$ y en (16) se puede tomar
   $\tau\asymp n^{-v}$. La aproximación lineal de (48) controla el
   pico propio. Queda error de potencia. Se conserva al multiplicar
   un número fijo de símbolos o conjugados con la misma selección,
   retirando en cada borde la suma de los radios enteros. La pérdida
   relativa en los bloques sigue siendo $O(1/k)$. En (19) se usa
   el módulo al cuadrado y para (25) dos tablas, una por orientación,
   ahora dependientes del bloque. Las cotas del toro se aplican por
   separado, y la paridad del polinomio auxiliar tras multiplicar cada
   coeficiente sigue siendo suficiente. En (42)–(45) se permite una
   tabla por copia. Esto confirma las extensiones enumeradas en §12.4,
   incluida (33) para entradas complejas. El balance de (8)–(9) sí
   requiere un valor principal común por primo. Un multiplicador del
   criterio general de B-270 no tiene por qué cumplir (48).

## 8. Qué exige la condición (49)

En la definición de $C_n(h)$ tomo los $F_p$ indicadores en $I$, disjuntos
entre sí, como precisa el texto tras la fórmula. El divisor para $E_E$ es
$n$. Para cualquier lista de estos indicadores y signos independientes,
$f=\sum_p\sigma_p F_p$ es real y $|f|\le1$. Se cumple puntualmente
$$
 \big(\sum_p|T_p F_p|^2\big)^2
 \le\big(\mathbb E_\sigma (Qf)^2\big)^2
 \le\mathbb E_\sigma (Qf)^4
$$
porque la esperanza central antes de cuadrar suma todos los términos
$|T_p F_q|^2$. Así $C_n(h)\le B_n(h)\ll1$ por (2). El conjunto $E$ se
puede fijar para esta prueba porque $B_n(h)$ ya domina la media en todo
$E$ permitido, para cada realización.

Supongo ahora una sucesión de elecciones de **una clase por primo de
$A$ solo**, con $w\to0$. Pongo $D=D_A$, $H=I\cap\{D\ge2\}$,
$E=H\cap J$ y $F_p=1_{I\setminus H}I_p$. Entonces $|E|/n\le w$ y (7)
da $\|D\|_{2,E}^2=s_A^2+o(1)$. Para controlar el efecto del recorte
tomo el adjunto del operador lineal $f\mapsto(T_p f)_p$ de (2) en
exponente dos. Los $T_p$ son autoadjuntos, así que
$$
 \left\|\sum_p T_p(1_H I_p)\right\|_{2,I}^2
       \ll n^{-1}\sum_{p\in A}\sum_{x\in H} I_p(x)
       \le 2w
$$
con la constante implícita de la cota anterior. Se usa el operador sobre
toda la recta y luego se limita la salida a $I$.

Para comprobar el triángulo sin una estimación de Fourier, escribo
$N=lp+t$, $0\le t<p$, y $R_p=\{0,\ldots,t-1\}\bmod p$.
El número de pares de $[0,N-1]$ con diferencia en la clase $r$ es
$$
 B_{p,r}=N^2\sum_{j\equiv r\ (p)}W(j)
        =pl^2+2lt+|R_p\cap(R_p+r)|.
$$
Al centrar el indicador de $R_p$ y aplicar Cauchy se obtiene
$|B_{p,r}-N^2/p|\le t(1-t/p)\le p/4$. En $J$ se tiene la identidad
$$
 T_p(1_I I_p)(x)=(pI_p(x)-1)B_{p,x-b_p}/N^2 .
$$
Por tanto el error respecto de $I_p-1/p$ es $\le p^2/(4N^2)$ en
activos y $\le p/(4N^2)$ en inactivos. Su suma es
$O(n^{3v}/N^2)=o(1)$ también en la frontera.
Con $L(x)=\sum_p T_p F_p(x)$ resulta
$\|L-(D-s_A)\|_{2,J}=o(1)$. En $E$ la constante cuesta a lo sumo
$s_A\sqrt w$. La parte positiva es una contracción que conserva $D$,
de donde $\|L_+\|_{2,E}\ge s_A-o(1)$.

Para cada $p$ inactivo todos los sitios de $F_p$ pertenecen a la clase
$b_p$ y el núcleo sobre ellos es no positivo. Este es el uso de la
posición exacta que no da la mera disjunción. Cauchy en los $D(x)$
activos da
$L_+^2(x)\le D(x)\sum_p |T_p F_p(x)|^2$.
Otra vez Cauchy, ahora en $E$, prueba
$$
 s_A^2-o(1)\le(s_A+o(1))\sqrt{C_n(h_0)}
$$
para todo $h_0>0$ fijo en el dominio, eventualmente. Como
$s_A\to s=\log(v/u)>0$, se contradice (49) si se ha probado su margen
estricto. Si la pérdida mínima no estuviera separada de cero para todo
tamaño grande, se podría elegir precisamente una sucesión con $w\to0$.
Así se justifica la conclusión condicional por el argumento del §2.
Una norma de $Q$ uniforme en $r>4$ daría
$B_n(h)\ll h^{1-4/r}$ por Hölder. El cuarto momento acotado por sí solo
no da tal conclusión.

## 9. Controles, refutaciones y reproducción

**Del autor.** Revisé cada función de `verificar.py`. La inversión de los
pesos y la forma principal usan índices libres de cuadrados y permiten
mínimos comunes fuera de la lista. Las 14 400 pruebas de mayoración se
hacen con desplazamientos primos candidatos mayores que el corte.
El cubo examina la caja entera de 25 índices. Los ensayos de portadoras
del autor verifican los ejes usados y las coincidencias de índices,
sin exigir un cubo completo de cuatro direcciones ni el factorial.
La malla del toro verifica la proyección en sus 44 casos y la comparación
de energías en sus 512 tablas. El adjunto respeta la conjugación y la
escala $N^2$. Los momentos se comprueban allí para valores reales.
La segunda evaluación por la norma uno de las filas distingue el intercambio
de los máximos. La cuenta de las colas usa desigualdades estrictas y el
redondeo entero de 12 matrices se coteja con las $7!$ permutaciones.
Se reproducen las cifras de §13.2, incluidos los 197 pasos de redondeo.
Ninguna de estas muestras finitas prueba la transferencia asintótica.

**De esta lectura.** El [control independiente](control.py), SHA-256
`1fb5ef6b5df8ca451e7aadb4c762ff77689ee37ef202e90755ad0093ce65c60c`,
usa solo la biblioteca estándar, sin importar los programas de autor.
Las pruebas son exactas con enteros o fracciones.

* Para (38) usé la identidad de Machin para $\pi$, las sumas alternadas
  hasta índices 15 y 16 y raíces acotadas por enteros a escala $10^{17}$.
  Integré los Taylor de grados 25 y 26 de $e^{-t}$ con $t=x^2/2$ para
  la cola desde $x_0$ y la de $11/5$. El resto tiene el signo siguiente.
  Para la masa de la banda usé $2\operatorname{atanh}(1/369)$ y la cola
  geométrica. Los primeros dos intervalos impresos van en millonésimas.
* Para la criba usé las cinco traslaciones $0,24,216,240,432$ y los
  nueve divisores de $7\cdot11\cdot13\cdot19$ hasta 170. Enumeré las
  raíces en los 16 módulos de la familia completa, invertí por sustitución
  hacia atrás y verifiqué $(g([a,b]))_{a,b}\lambda=e_1/G$.
* Para (12), (15), (29), (41) y (43) probé $q=1\,000\,255\,657$,
  $h=(24,216)$ en toda la caja $[-2,2]^2$. Solo los cuatro vértices
  son primos, la congruencia es módulo $4!$, y no hay relación no nula
  con coeficientes de módulo $\le8$. Con $M=L=2$, $t=(0,1)$,
  $a_j=(2,3)$, de los 25 numeradores impares entre 51 y 99 se retiran
  17 por coprimalidad y dos por colisión. Quedan 4 368 frecuencias de
  (29), 132 del corte de productos y 60 portadoras. Se prueba el
  error multiplicado por $N=2^{60}$ menor que $1/20$.
  Es un ensayo algebraico de la construcción a escala finita, sin
  pretender los márgenes de $H_0,A_*,B_n$ en función de $n$.
* **Fallo inyectado.** Al pedir coprimalidad solo con los vértices,
  $a=77$ parece admisible. Para la segunda portadora y $b=(0,2)$,
  $p_b=1\,000\,256\,089=7\cdot142\,893\,727$.
  El numerador $(p_b+77\cdot3)/2=500\,128\,160$ también es múltiplo
  de siete y el denominador reducido es primo. Ese centro sí pertenece
  a la banda de $n=2^{66}$, $u=3/8$, $v=5/11$, $\alpha=2v$.
  Con el error ya comprobado, $F_N$ allí supera $0{,}95$ por
  $\cos x\ge1-x^2/2$ aplicada a las diferencias. El modo negativo
  descubre la clasificación errónea mediante la fracción reducida.
* Para $n=651$, $u=37/100$, $v=4/9$, $\alpha=2v$, verifico por potencias
  enteras $N=316$, $A=\{11,13,17\}$ y $J=[316,336]$. En un bloque
  examino 316 momentos complejos, la derivada a trozos, el supremo por
  resto y los términos mixtos. En el cruce común $x=320$ tomo
  $f_\sigma=\sum\sigma_pF_p$ con los sitios simples de esas clases.
  Para $R_\sigma=N^2T_\sigma$ se obtiene
  $$
  \sum_\sigma|R_\sigma f_\sigma(x)|^4
   =29\,828\,964\,304\,283\,601\,159\,168
   >10\,044\,554\,315\,451\,708\,913\,152
   =3N^8\sum_\sigma(Qf_\sigma(x))^4 .
  $$
  Para cada entrada congelada el análogo con signos independientes
  sí pasa. También se comprueba Jensen para (49) en el mismo sitio.
  En las 2 431 asignaciones de las tres clases se contrastan en todos
  los 51 051 sitios interiores el recuento triangular por dos vías,
  los signos, la cota activa y el coste del recorte, incluido el caso de
  21 triples y 40 320 huecos contados con su asignación. Para el ensayo
  del coste uso constante nueve en el cuadrado de la norma dual, pues
  los centros se separan por $1/N$ o más en esta banda y la suma de
  los picos sin fases es $\le1+\sum_{j\ge1}j^{-2}<3$.
* Con cuatro raíces de la unidad y cuatro restos contrasto la
  covarianza compleja y la pseudocovarianza de los 256 vectores.
  Antes de la comparación gaussiana el producto de energías de las
  dos primeras coordenadas tiene esperanza 12 frente al producto de
  esperanzas 16. En 1 536 casos se comprueban las cuotas contra todas
  las permutaciones y la contracción de un sumando en todas sus
  coordenadas. Las respectivas desigualdades son estrictas en 1 152 y
  576 casos. Elegir la permutación después de observar las fases da
  esperanza positiva, mientras que cada permutación fija tiene media cero.

**Comandos.** Desde la raíz de la copia, Python 3.12.14, con
`PYTHONDONTWRITEBYTECODE=1`. Para cada programa focalizado fijé ocho segundos
de plazo y 2 000 000 000 bytes de espacio de direcciones por proceso.
Verifiqué códigos, salida estándar idéntica byte a byte entre intérpretes
y ausencia de salida de error. Los códigos de ambos programas en el orden
siguiente fueron 0, 10, 0, 10. En la primera reproducción completa ningún
modo de ambos pasó de 2,1 segundos ni de 15 MiB residentes.

~~~sh
for f in research/packets/signos_primos/verificar.py research/reviews/lectura_signos/control.py
do
    python3 "$f"
    python3 "$f" --self-test
    python3 -O "$f"
    python3 -O "$f" --self-test
done
python3 research/packets/multiplicador_primos/verificar.py
python3 research/packets/espectro_farey/verificar.py
python3 tools/check_public.py
git diff --check
~~~

~~~text
CONTROL_OK criba 12 14400 84 cubo 19 105 26 2356 475 1439171 portadoras 80 480 48 16 toro 44 512 432 5 signos 256 768 8010992 12192586 márgenes 540/100000 273/50000 1007/1000 listas 12 197 12
VIOLATION: máximo de entrada tras los signos 8010992 12192586
CONTROL_OK intervalos 5386..5387 5462..5463 criba 9 16 portadoras 6 17 2 4368 132 60 142893727 momento 316 316 orden 244088 29828964304283601159168 10044554315451708913152 clases 2431 51051 21 40320 celdas 1536 1152 576 12
VIOLATION: portadora 77 (0, 2) 1000256089 se reduce a 142893727
CONTROL_OK dilataciones 1176 6 muestras 2351 15 30895914492848201604/44623547391194706935 interior 2969 429 92 99
CONTROL_OK arcos (1864, 7467, 14) retículo (15048, 8236, 7524, 7524) cribas 36 marcas (2187, '16351/1885218')
~~~

En la copia asignada, el control público informó de 2 570 archivos,
482 módulos, 269 lemas y objetivos, 136 investigaciones y tres reservas,
con código cero. `git diff --check` terminó sin diagnóstico y también
comprobé los dos ficheros nuevos por separado con
`git diff --no-index --check` contra `/dev/null`, sin avisos de espacios.
No hay remoto. En el cotejo por `git show` de `main` en
`74bde72fa0bc487a77a1fa42613e7a486b6c45a9`, versiones 97/13/186,
solo había cambiado el catálogo respecto a la copia. Las quince huellas
del §1 coinciden en la base de la reserva, la copia y esa revisión.

## Anexo A · Sentido inverso para indicadores en clases, separado del dictamen

Conservo $A$ y defino $C_n^{\rm clase}(h)$ como en (49) restringiendo
cada $F_p$ a una clase de su primo. Se mantienen los indicadores disjuntos.
Sea $w_n^*$ el mínimo de la pérdida en $A$. Entonces, para $h$ fijo,
$$
 C_n^{\rm clase}(h)
 \le s_A^2-2w_n^*+3\sqrt{h(s_A+s_A^2+o(1))}+o(1).
$$

En efecto, dadas las clases que contienen esos indicadores, completo las
de indicadores vacíos a voluntad. En un sitio activo de $J$ se cumple
$0\le T_p F_p\le(1-1/p)(1+p^2/(4N^2))\le1$ porque $N\ge p^2$.
En un sitio inactivo $|T_p F_p|\le1/p+p/(4N^2)$ por el signo constante
en la clase y la identidad de $B_{p,r}$. Así
$\sum_p|T_p F_p(x)|^2\le D(x)+o(1)$ uniformemente, dado que
$\sum_p p^{-2}=o(1)$. Al cuadrar e integrar sobre $E$ el error sigue
siendo $o(1)$ por $E_I D=O(1)$. Ahora
$$
 E_E D^2
  =E_I D(D-1)-E_{I\setminus E}D(D-1)+E_E D
  \le s_A^2-2w+3E_E D+o(1)
$$
por $D(D-1)\ge2(D-1)_+$ y el recuento de pares. Se termina con
$E_E D\le\sqrt{h E_I D^2}$ y $E_I D^2=s_A+s_A^2+o(1)$.
En la sucesión hipotética del §8 el propio $E=H\cap J$ tiene densidad
$o(1)$, por lo que se alcanza exactamente $s^2+o(1)$ con los indicadores
simples de esa prueba.

En consecuencia, el margen de (49) para la familia restringida y algún
$h_0>0$ equivale a $\liminf_n w_n^*>0$ en esa banda. La implicación desde
el margen es el §8. Si se tiene la pérdida, basta elegir $h_0$ pequeño
en la cota anterior. Este argumento requiere una clase que contenga cada
indicador. No da el recíproco para la familia libre de (49).

**Primer paso pendiente.** Al ensayar el margen en la familia libre se
puede separar la contribución de los pares de primos distintos de la
diagonal. Para la diagonal basta probar que en un conjunto pequeño es
pequeña la suma de cuadrados, pues $|T_pF_p|\le4$. Para estos indicadores
esa suma, al promediar en $E$, es $\le\sqrt{h C_n(h)}=O(\sqrt h)$
por Cauchy. Falta separar estrictamente de $s^2$ el término de parejas
en todos los conjuntos pequeños. La equivalencia anterior advierte que
en clases el recuento total por parejas, por sí solo, deja justo la
misma dificultad de pérdida.
