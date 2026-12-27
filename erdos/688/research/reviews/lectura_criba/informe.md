# B-246 · Lectura independiente de la criba en un intervalo

**Dictamen favorable.** Reconstruí las 17 demostraciones de los cuatro módulos y contrasté el [informe de `criba_cuadrado`](../../packets/criba_cuadrado/informe.md). No encuentro un paso inválido en su dominio. [`ShortSieve.prime_bound`](../../../ShortSieve.lean#L44) tiene exactamente el tipo de la premisa de [`SieveMass.prime_count_le`](../../../SieveMass.lean#L66). La ampliación del §6 de esta lectura es una propuesta escrita independiente. Quedan para integración la reproducción de Lean y la decisión de estado.

Codex `lectura_criba`, 27 de diciembre de 2026 UTC. La ficha y la elección de las coordenadas proceden del orquestador. El antecedente escrito es B-240, §6.

## 1. Pregunta y criterio de contraste

Para **todos** $A,H,D\in\mathbb N$ con $1\le D\le A$, escribo $I=[1,D]\cap\mathbb N$, $J=(A,A+H]\cap\mathbb N$, $P=\#\{p\in J\mid p\text{ primo}\}$ y $B=\sum_{d\in I}\mu(d)^2/d$. Se busca
$$
 P B^2\le H B+D^4.
$$
Los índices, los extremos y el cardinal son naturales. El cardinal, $H$ y $D$ se convierten a reales para la desigualdad. No hay requisito entre $A$ y $H$ ni excepción cuando $A=D$. En el problema 688 esta entrada permite contar primos al bajar el corte una vez justificadas las condiciones de la transferencia.

Mi primer ensayo fue resolver el sistema triangular desde $D$ hasta $1$ y comparar sus coeficientes con la fórmula de Möbius, incluidas coordenadas sostenidas en múltiplos de cuadrados. Para refutar la demostración basta que falle la recuperación de una coordenada, el recuento de un extremo o la desigualdad firmada de una pareja, aunque el coste $D^4$ oculte el defecto en el resultado final. El criterio de parada era localizar el primer fallo demostrado o reconstruir la cadena completa y el tipo de la premisa de B-247.

## 2. Pesos e inversión

Las [tres definiciones](../../../ShortSieveWeights.lean#L19) concuerdan con la ficha. La notación `μ` designa `ArithmeticFunction.moebius` con valores en $\mathbb Z$. En `coefficient D v k` el argumento $d/k$ de $\mu$ es división natural bajo $k\mid d$. Los cocientes $b_k/k$ y $\mu(d)/d$ se forman en $\mathbb R$. Denoto por
$$
 c_k(v)=k\sum_{\substack{d\in I\\k\mid d}}\mu(d/k)v(d),\qquad
 b_k=c_k\big(d\mapsto\mu(d)/d\big)
$$
los coeficientes generales y los pesos de la criba.

**`moebius_sum` y `moebius_between`, válidas** ([líneas 31–67](../../../ShortSieveWeights.lean#L31)). Para $t>0$, los divisores sin factores cuadrados corresponden a los subconjuntos de sus primos distintos. Sus signos suman $\prod_{p\mid t}(1-1)$, igual a uno para $t=1$ y a cero para $t>1$. En la identidad de Dirichlet $\mu * \zeta=1$ usada por Lean, la unidad vale uno en $t=1$ y cero en los demás índices. Para $t=0$ el conjunto `Nat.divisors 0` es vacío por definición, así que también se cumple la fórmula.

Fijados $r>0$ y $d\in I$, el filtro $r\mid k\mid d$ es vacío si $r\nmid d$, incluido $r>D$. En otro caso $d=rt$ con $t>0$. Cada $k$ se escribe de manera única como $rj$, $j\mid t$. Recíprocamente $1\le rj\le d\le D$. El cambio de variable conserva todos los términos. Como $j\mapsto t/j$ es una involución en los divisores de $t$,
$$
 \sum_{\substack{k\in I\\r\mid k,\ k\mid d}}\mu(d/k)
   =\sum_{j\mid t}\mu(t/j)=\mathbf1_{d=r}.
$$

**`inversion`, válida** ([líneas 69–88](../../../ShortSieveWeights.lean#L69)). Para todo $v:\mathbb N\to\mathbb R$ y $r\in I$ se cancela $k>0$ en $c_k(v)/k$. Al permutar las dos sumas finitas, el coeficiente de $v(d)$ es el que acabo de calcular. Queda $v(r)$. El supuesto $r\in I$ es esencial para el último paso. Fuera de $I$ la suma puede ser vacía mientras $v(r)\ne0$.

**`weight_one` y `weight_abs`, válidas** ([líneas 90–116](../../../ShortSieveWeights.lean#L90)). Con $k=1$ se obtiene $b_1=B$. Todo sumando del peso con $k\mid d$ tiene módulo a lo sumo $k/d\le1$ porque $d>0$ y $|\mu|\le1$. Hay a lo sumo $D$ sumandos, y ninguno para $k=0$ o $k>D$. Ambas afirmaciones admiten $D=0$.

## 3. Término principal

**`expand_square`, válida** ([líneas 18–41](../../../ShortSieveKernel.lean#L18)). Para $S,T$ finitos de naturales, una relación decidible $R(i,k)$ y funciones reales $u,b$ de signo cualquiera, cada término tras desarrollar es
$u(i)b_kb_l\mathbf1_{R(i,k)}\mathbf1_{R(i,l)}$. Sumando primero en $i$ se agrupan los dos indicadores por conjunción. Se conservan la diagonal y los dos órdenes cuando $k\ne l$.

**`common_divisors` y `lcm_form`, válidas** ([líneas 43–67](../../../ShortSieveKernel.lean#L43)). Sean $k\in I$, $l\in\mathbb N$ y $g=\gcd(k,l)$. Se tiene $g>0$ incluso si $l=0$. Los divisores comunes son los de $g$ y todos están en $I$ por dividir a $k$. Clasificar $0\le a<g$ por $\gcd(g,a)=d$ da $\varphi(g/d)$ elementos por fibra. Incluye $a=0$ con $d=g$ y $\varphi(1)=1$. Así la suma de $\varphi$ sobre los divisores comunes es $g$.

Ahora $k,l\in I$. Por los exponentes mínimo y máximo de cada primo en los dos índices, $g[k,l]=kl$ con $[k,l]=\operatorname{mcm}(k,l)>0$. Aplicando el desarrollo anterior con $R(r,k)$ dado por $r\mid k$, $u(r)=\varphi(r)$ y coeficientes $b_k/k$ se recupera, para cualquier familia real,
$$
 Q(b)=\sum_{k,l\in I}\frac{b_k b_l}{[k,l]}
     =\sum_{r\in I}\varphi(r)
       \left(\sum_{\substack{k\in I\\r\mid k}}\frac{b_k}{k}\right)^2 .
$$

**`principal_le`, válida** ([líneas 69–82](../../../ShortSieveKernel.lean#L69)). Para los pesos del §2 la inversión da la coordenada $\mu(r)/r$ incluso si $r$ tiene factor cuadrado. Entonces $Q(b)=\sum_{r\in I}\varphi(r)\mu(r)^2/r^2\le B$ pues $\varphi(r)\le r$ y $r>0$.

Como contraste adicional, para cada $k\in I$ se puede calcular la fila antes de multiplicar por $b_k$. Si $\operatorname{rad}(k)$ es el producto de sus primos distintos, con producto vacío uno,
$$
 \sum_{l\in I}\frac{b_l}{[k,l]}
   =\frac1k\sum_{r\mid k}\frac{\varphi(r)\mu(r)}r
   =\frac1k\prod_{p\mid k}\left(1-\frac{p-1}{p}\right)
   =\frac1{k\operatorname{rad}(k)} .
$$
En la primera igualdad se suma sobre $l$ para cada divisor de $k$. En la segunda solo quedan los productos de primos distintos y $\varphi(r)/r=\prod_{p\mid r}(1-1/p)$ por inclusión y exclusión. Para $D\ge4$ la fila $k=4$ vale $1/8$ aunque $b_4=0$. Verificar solo $Q(b)$ ocultaría un error en esa fila.

## 4. Intervalo y primos

**`multiples_card` y `discrepancy`, válidas** ([líneas 16–44](../../../ShortSieveInterval.lean#L16)). Para $m>0$ la biyección $q\mapsto qm$ lleva $(\lfloor A/m\rfloor,\lfloor(A+H)/m\rfloor]$ en los múltiplos de $m$ de $J$, con inversa $x\mapsto x/m$. La resta natural de los dos cocientes no trunca porque el segundo extremo es mayor o igual que el primero. Si $N_m$ es ese cardinal y $r_x=x\bmod m$, la división euclídea da en reales
$$
 N_m-H/m=(r_A-r_{A+H})/m,\qquad |N_m-H/m|<1.
$$
Basta el $\le1$ de la fuente. Para $H=0$ coinciden los restos, $J$ es vacío y todos los $N_m$ valen cero.

**`signed_count` e `interval_square`, válidas** ([líneas 46–69](../../../ShortSieveInterval.lean#L46)). Para $t\in\mathbb R$, $(N_m-H/m)t\le |N_m-H/m|\,|t|\le |t|$. La segunda aplicación de `expand_square` usa $k\mid x$ y peso unitario en $x$. Las dos divisibilidades equivalen a $[k,l]\mid x$, incluso para $k=l$. Sumando con $t=b_k b_l$ se obtiene
$$
 S=\sum_{x\in J}\left(\sum_{\substack{k\in I\\k\mid x}}b_k\right)^2
   =\sum_{k,l\in I}N_{[k,l]}b_kb_l
   \le H Q(b)+\left(\sum_{k\in I}|b_k|\right)^2 .
$$
No se trunca el módulo en $D$. Por ejemplo $k=6,l=10$ con $D=10$ requieren $30$. El máximo común divisor $2$ contaría erróneamente el $28$, y el producto $60$ perdería el $30$.

**`prime_sum` y `primes_le_square`, válidas** ([líneas 14–33](../../../ShortSieve.lean#L14)). Para $p$ primo con $1\le D<p$, todo $k\in I$ verifica $\gcd(p,k)=1$, pues el máximo común divisor divide a $p$ y es menor que $p$. Si además $k\mid p$ ese máximo es $k$ y queda $k=1$. Es la dicotomía de divisores de `Nat.Prime.eq_one_or_self_of_dvd`. Ser coprimo solo con $D$ sería insuficiente, como muestra $9$ con $D=4$ y divisor $3$. En el intervalo basta $D\le A<p$, también cuando $A=D$ es primo, ya que el extremo inferior queda fuera. Cada primo aporta $(b_1)^2$ y el resto de los enteros aporta cuadrados no negativos.

**`weight_cost` y `prime_bound`, válidas** ([líneas 35–50](../../../ShortSieve.lean#L35)). Los $D$ índices y `weight_abs` dan $\sum |b_k|\le D^2$. Se puede elevar al cuadrado por no negatividad. Con $H\ge0$, las comparaciones dan $P B^2\le S\le H B+D^4$. Para $H=0$ queda $0\le D^4$. Para $D=1$ se tiene $B=b_1=Q=1$ y $S=H$.

**Pruebas de frontera.** Para $D=2$, $(b_1,b_2)=(3/2,-1)$ y $Q=5/4$. En $(2,3]$ el primo $3$ aporta $9/4$, $N_2=0$ y el par $(1,2)$ tiene $t=-3/2$. La desigualdad con el signo correcto es $0\le3/4$. Mantener el sentido al multiplicar $N_2\le 1/2+1$ por $t$ daría $0\le-9/4$. En $(3,4]$ la diagonal $(2,2)$ cuenta el $4$. En $(1,2]$ ya se tiene $A<D$ y el primo $2$ aporta $1/4<9/4$. Este es el primer paso que fallaría al retirar $D\le A$ de la comparación puntual.

## 5. Encaje en B-247 y antecedentes

**Premisa satisfecha.** Las masas de [B-246](../../../ShortSieveWeights.lean#L20) y [B-247](../../../SieveMass.lean#L15) se reducen por definición a la misma suma real sobre `Icc 1 D`. Al expandir la notación de Möbius y quitar espacios, las dos definiciones de la masa y las dos desigualdades coinciden también como texto. Ambas expresiones de $P$ filtran por `Nat.Prime` el mismo `Ioc A (A + H)`. En el espacio de nombres `Erdos688`, el tipo común de `ShortSieve.prime_bound` y del argumento `hBound` de B-247, desplegando la masa, es

~~~lean
∀ A H D : ℕ, 1 ≤ D → D ≤ A →
  (((Finset.Ioc A (A + H)).filter Nat.Prime).card : ℝ) *
    (∑ d ∈ Finset.Icc 1 D, (ArithmeticFunction.moebius d : ℝ)^2 / (d : ℝ))^2 ≤
  (H : ℝ) * (∑ d ∈ Finset.Icc 1 D, (ArithmeticFunction.moebius d : ℝ)^2 / (d : ℝ)) +
    (D : ℝ)^4
~~~

Tras $A,H,D$ se proporcionan las pruebas de $1\le D$ y $D\le A$, en ese orden. El término `SieveMass.prime_count_le ShortSieve.prime_bound H hH A hA` usa después `hH : 8 ≤ Real.log H` y `hA : H ≤ A`. Lo confirmé también por lectura de `735811d:SieveSliceCount.lean`, líneas 15–18, incorporado con posterioridad a mi copia. No queda una hipótesis de criba.

Para comprobar el uso del tamaño, en [B-247](../../../SieveMass.lean#L58) cada $1\le m\le D$ se escribe como $t^2 d$ con $d$ libre de cuadrados. Elegir un par por $m$ da una inyección en $I^2$ con peso $\mu(d)^2/(d t^2)=1/m$. Los restantes pesos son no negativos, por lo que $\log(D+1)\le\sum_{m\le D}1/m\le B\sum_{t\le D}1/t^2\le2B$, con índices positivos. La última desigualdad se obtiene sumando $1/t^2\le2/t-2/(t+1)$. Si $\log H\ge8$ y $H\le A$, entonces $H>0$. Para $D=\operatorname{Nat.sqrt}(\operatorname{Nat.sqrt}(H))$ se cumple
$$
 1\le D\le H\le A,\qquad D^4\le H<(D+1)^4,\qquad 8\le\log H\le8B.
$$
Así $D^4\le HB$, $B\ge1$ y $P B^2\le2HB$ da $P\le16H/\log H$. El umbral es uniforme en $A$. Esta lectura comprueba el enlace. La revisión de B-247 tiene su propia asignación.

**Comparación con las fuentes.** [B-240 §6](../../packets/efectivo/informe.md#L268) y [su revisión §5](../lectura_efectivo/informe.md#L236) eligen $v(r)=\mu(r)/(\varphi(r)G)$, $G=\sum_{d\in I}\mu(d)^2/\varphi(d)$. Con las mismas identidades resultan $b_1=1$, $Q=1/G$. Allí $|b_k|\le1$ permite el error $D^2$. Para $D=2$ resulta $G=2$, mientras que aquí $B=3/2$. La distinción impide trasladar a este cálculo la constante $2{,}11$ de (19). Los cálculos de Selberg de [B-209 §5.1](../../packets/cola_exacta/informe.md#L214) y [B-227 §3.4](../../packets/energia_espectral/informe.md#L262) también usan la normalización por $G$. La prueba finita de B-246 solo importa sus propios módulos y Mathlib.

En [`Bands.band`](../../../Bands.lean#L17) los primos añadidos al pasar de $d$ a $c\le d$ pertenecen a $(n^c,n^d]$. [`Gap.old_holes`](../../../GapBudget.lean#L14) cobra la unión de esas clases con la misma función $a$ en ambos cortes. [`slice_card`](../../../GapBudget.lean#L33) usa todos los enteros entre los suelos. Para $1\le n$ y $d\le1$, [`slice_class`](../../../GapBudget.lean#L45) cobra a lo sumo $2n/n^c$ por primo mediante [`Outside.one_price`](../../../OutsideCharge.lean#L53) y [`PrimeBridge.class_upper`](../../../PrimeBridge.lean#L102). La transferencia puede ahorrar un logaritmo en el recuento al justificar la inclusión de la franja y las condiciones sobre $A,H$. La criba por sí sola no determina la pérdida por cruces, una separación de exponentes ni una respuesta a las partes I o II.

## 6. Ampliación escrita del revisor para $A<D$

**Propuesta independiente, pendiente de revisión.** Para cualesquiera $A,H,D\in\mathbb N$, incluso con $A<D$, se obtiene
$$
 P B^2 \le H B + D^4-\frac34 D^2(D-1)^2 .
$$
Todas las operaciones de esta expresión son reales. Para $D=0$ ambos lados valen cero. Sea $D\ge1$. En el argumento de `weight_abs`, cada sumando cuesta a lo sumo uno y requiere $k\le d\le D$. Luego
$$
 |b_k|\le D-k+1\quad(k\in I),\qquad
 \sum_{k\in I}|b_k|\le\frac{D(D+1)}2,\qquad 0\le B\le D .
$$
Parto los primos de $J$ en dos grupos. Por `prime_sum`, cada primo $p>D$ aporta $B^2$ a $S$. Los $p\le D$ son a lo sumo $D-1$, ya que pertenecen a $\{2,\ldots,D\}$. Por tanto
$$
 \begin{aligned}
 P B^2 &\le S+(D-1)B^2\\
       &\le H B + D^2(D+1)^2/4 + (D-1)D^2\\
       &= H B + D^4-3D^2(D-1)^2/4 .
 \end{aligned}
$$
Se conserva así la desigualdad final con error $D^4$ para todo $A$. Al repetir la deducción numérica del §5 con esta entrada más amplia, $P\le16H/\log H$ para $\log H\ge8$ también vale para todo $A$ natural. Los tipos actuales conservan sus hipótesis originales.

Otro control de la norma, útil para medir la holgura del término de error, consiste en poner $d=kq$ en cada peso. El módulo del sumando está acotado por $1/q$. Así
$$
 \sum_{k\in I}|b_k|\le\sum_{q\in I}\frac{\lfloor D/q\rfloor}{q}
 \le D\sum_{q\in I}\frac1{q^2}\le\frac{2D^2}{D+1}
$$
por la telescopía del §5. La demostración anterior solo requiere el recuento triangular.

## 7. Control exacto y reproducibilidad

El [control independiente](control.py) usa la biblioteca estándar de Python 3.12.14. Calcula $\mu$ a partir de los primos distintos y $\varphi$ contando residuos coprimos. Para $L=\operatorname{mcm}(1,\ldots,D)$ resuelve en enteros
$$
 z_k=L\mu(k)/k-\sum_{\substack{j>k,\ j\in I\\k\mid j}} z_j,
 \qquad z_k=L b_k/k.
$$
Contrasta estos enteros con la fórmula de los pesos. Además prueba por separado todas las columnas correspondientes a $v=\mathbf1_{\{d\}}$, para cada $d\in I$ y cada $1\le r\le D+1$. En $r=D+1$ solo se verifica `moebius_between`. El programa multiplica la fila del §3 por $L k$, por lo que la contrasta con $L/\operatorname{rad}(k)$. El cálculo de los cuadrados usa pesos $L b_k$ y escala $L^2$. La división de cada producto por $[k,l]$ es exacta porque $[k,l]\mid kl$.

La prueba adversaria `--self-test` elimina de la fórmula de inversión los $k$ con factor cuadrado. Los pesos específicos de la criba no cambian porque cada múltiplo de tal $k$ tiene $\mu(d)=0$. Para $D=4$ y $v=\mathbf1_{\{4\}}$, en cambio, las coordenadas $c_k(v)/k$ son $(0,-1,0,1)$. Al omitir $k=4$ la suma en $r=1$ pasa de cero a $-1$. El control reconoce el fallo antes de aplicar la criba.

En el barrido $0\le D\le48$ se comparan las filas del §3 y el desarrollo sobre los sitios con el recuento por parejas. Se incluyen $H=0$, $A=D$, $H>A$, las longitudes $2981,4095,4096,4097$ y ventanas desde $80!+1$ donde todo $80!+j$ con $2\le j\le D+2$ es compuesto. Se registran los nueve pares de signos de $b_kb_l$ y $mN_m-H$. Los recuentos de la salida se refieren al barrido. Aparte se prueban las 64 relaciones de dos sitios con tres índices y pesos de ambos signos, y un ejemplo con doce coeficientes ajenos a la criba.

~~~text
CONTROL_OK columnas 1176 filas 1176 intervalos_B246 1032 intervalos_A_menor_D 559 intervalos_D0 97 pares 376973 signos 9
VIOLATION: inversión D=4 d=4 r=1 obtenido -1 esperado 0
~~~

El modo normal termina con código 0 y el mutante con 10. Las salidas fueron idénticas con y sin `-O`, desde la raíz y desde `docs/` con ruta absoluta. En procesos independientes probé además nueve cambios, uno por ejecución, pasando por entrada estándar el programa modificado en memoria. Todos produjeron `VIOLATION:` y código 10 en ambos modos. Los cambios fueron cerrar por la izquierda y abrir por la derecha, suprimir la diagonal, sustituir el período por el máximo común divisor o por el producto, usar $t$ en lugar de $|t|$, eliminar $d=D$, sumar en vez de restar en el descenso, aceptar $p=D$ como grande y contar solo $\lfloor H/m\rfloor$.

Reproduje el cálculo insertado en el informe original con las comprobaciones activas. Dio `D 32 coordenadas 528 intervalos 160 pares 57200`. El [verificador previo](../../packets/efectivo/verificar.py) dio 96 intervalos, 264 casos, 65 840 traslados y 257 pruebas de dos centros. Su mutante de la diagonal detectó $1/6>0$ en $n=6$ con código 10, también con `-O`. Este último ensayo pertenece a B-240. El fragmento de B-246 usa comprobaciones que Python elimina con `-O`, por lo que su contador bajo optimización no bastaría como evidencia. El control de esta lectura comprueba explícitamente cada condición en ambos modos.

~~~sh
sed -n '/^~~~python$/,/^~~~$/p' research/packets/criba_cuadrado/informe.md | sed '1d;$d' | python3 -B -
for p in research/packets/efectivo/verificar.py research/reviews/lectura_criba/control.py
do
  python3 -B "$p"
  python3 -B "$p" --self-test
  python3 -B -O "$p"
  python3 -B -O "$p" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_criba/control.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

La inspección estricta del programa dio cero errores y cero avisos. Pasó `git diff --check`. También cotejé los dos archivos nuevos con `git diff --no-index --check /dev/null RUTA`, sin diagnósticos y con código 1 por diferencia. El control público de la copia dio 2 364 archivos, 467 módulos, 241 lemas y objetivos, 108 investigaciones y 10 reservas.

## 8. Fuentes, alcance y relevo

Trabajé en `r20/lectura_criba`, sin remoto, con reserva `eed5cc51c843b11d9dd5711255b9347c842e8cf6` y copia `213561e5523927d06cb47a32353f0effe68bfcc9`, versiones de estado, prioridades y catálogo **77/11/134**. Entre ambas solo se añadieron reservas al catálogo. La clave de alcance coincide con la del productor. Los cinco archivos de B-246 coinciden con `227fd769ab81d1c008b2720461a6f41fa89998ee` y los dos de B-247 con `9da462422ea58a5ca716a1ea65c9124a941694cd`.

En `main`, revisión `498c44d40ce52cb4384f29f6c74243b22cb346b2`, versiones **82/12/141**, seguían iguales las dos fichas, esta reserva y los seis relevos consultados. Comprobé con SHA-256 los 43 archivos distintos de las fuentes de las fichas B-246 y B-247 y las 40 entradas de evidencia de los relevos de B-236, B-240 y las dos producciones. Comparé además `RepairGreedy.lean`, los dos antecedentes de Selberg, `lean-toolchain` y `lake-manifest.json`. Los 48 coincidían en la reserva, la copia, sus archivos locales y esa revisión de `main`. Los módulos de B-250 se consultaron mediante `git show` en `735811d95fcb5b940e5c90f69393ba0452d54ea0` y sus huellas coincidían también en la revisión indicada de `main`.

Leí íntegramente los cinco archivos objeto de revisión, las cuatro fuentes de la ficha, `SieveMass.lean` y el informe de B-247. De los antecedentes auxiliares consulté las partes pertinentes, en particular las secciones citadas en §5 y las definiciones [`Hit`](../../../RepairGreedy.lean#L13) y [`holes`](../../../GapHoles.lean#L10). La consulta de Mathlib fue parcial, en la revisión `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` del manifiesto para Lean 4.36.0. Cotejé en especial `NumberTheory/ArithmeticFunction/{Defs,Zeta,Moebius}`, `NumberTheory/Divisors`, `Data/Nat/{Totient,Prime/Defs,Cast/Order/Field}` y los intervalos y sumas de `Finset`. Los 15 archivos de Mathlib que cotejé con esa revisión coinciden byte a byte. En la fuente local confirmé la correspondencia de los 17 teoremas con las 17 consultas `#print axioms`. No ejecuté Lean. Las consultas de axiomas y la compilación individual proceden del informe del autor. Los ensayos finitos del §7 complementan la reconstrucción escrita.

### Huellas SHA-256 de las fuentes principales

| Archivo | SHA-256 |
|---|---|
| `ShortSieveWeights.lean` | `3b8b4474c9fb35e024a9e13309930a9a39c441eac89ba9367bfbc3f2d08b4534` |
| `ShortSieveKernel.lean` | `9bd5d6027c119368dfe7d55b12d6ce847636c0f5fc2622f47182367377072b83` |
| `ShortSieveInterval.lean` | `94396acf0d73eedc4c242af3dea9f4149bed2715044e8ca015bb6cd54278aef6` |
| `ShortSieve.lean` | `a70999c751e14f52dff35420c5f8644513750f4e9aa4947cc2ffabe3d6dfec88` |
| `research/packets/criba_cuadrado/informe.md` | `08bc9be45ab5045e1c0e0ea46f20bd30f7780709c545a6d0ccfd9bf7ad24e1f3` |
| `SieveMass.lean` | `c6b7c54c66f2e8218aacf77e01bdbc8afd61cd2b613762ef6d3918288ac7b2c9` |
| `research/packets/masa_criba/informe.md` | `05419ee832d80ebb33241480ddb895ad98c7c267801778d1a001e7f85e5875e0` |
| `GapBudget.lean` | `96e3c49fb20315bc2bdc78ee91200442e575e3b4d7c691e1df3cdd4ab142c4a5` |
| `OutsideCharge.lean` | `8d7b140bf4bac137acbe4317c2c69a1305bd38dba8e2a7984d0995d72376f9f4` |
| `PrimeBridge.lean` | `e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8` |
| `Bands.lean` | `8ae0a659fb62648b659794a73f9b72e959bd9439eed7545de294c5b72a847c8b` |
| `GapHoles.lean` | `fbe68f3b650632a0d6e7c519569e104c9d771b15e20e07c8770a5bc2015c2e7d` |
| `RepairGreedy.lean` | `10acbddbfd440d520621d2c68b12b71beff6cf83b14eea0c7569174b72c8f984` |
| `research/packets/efectivo/informe.md` | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| `research/packets/efectivo/verificar.py` | `5b2ddc24a45bf606cb8c9902a5a0d546e07fd0fe04407e602abcbc4eed64a379` |
| `research/reviews/lectura_efectivo/informe.md` | `a60b81c154481cb7d7f10db1d2c76e4222debb8c1533a5f14a093a9e445787ed` |
| `research/packets/cola_exacta/informe.md` | `9eb173ed8aff02377de9fab0a9b172ccdf566a3652ab17b5a7a5cf41ff2d629b` |
| `research/packets/energia_espectral/informe.md` | `8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03` |
| `735811d:SieveSliceCount.lean` | `e83c897c66c8d8a48f6ac4d6fc663d09e10249def16a525ef6342114f4d0a458` |
| `735811d:SieveSlice.lean` | `fe5d27165c8b359a723d5defe44eb1aa90bc99aeec68109051b59ed0a99ed6c8` |
| `research/reviews/lectura_criba/control.py` | `c33f7e9a00bf9a0436755e3c9c9e47b3f48c6ef4dc9a76387dff52e1d27477c7` |

**Siguiente paso.** En integración, reproducir los cuatro módulos, `SieveMass` y la aplicación en `Erdos688.SieveSlice.prime_count_le` del módulo `SieveSliceCount` en la misma revisión con el control de axiomas. Si se estudia la ampliación aparte, el primer lema a formalizar es $|b_k|\le D-k+1$ para $k\in I$, restringiendo el filtro al intervalo $[k,D]$. Luego se separan los primos $\le D$ antes de invocar `prime_sum`. La prueba de (1) de B-247 en su dominio actual ya está cubierta por B-246.
