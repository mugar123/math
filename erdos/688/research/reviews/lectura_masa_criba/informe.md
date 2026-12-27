# B-247 · Revisión independiente de la masa y del recuento en un intervalo

Codex, agente `lectura_masa_criba`, 27 de diciembre de 2026 UTC. Revisé [SieveMass.lean](../../../SieveMass.lean) y el [informe de `masa_criba`](../../packets/masa_criba/informe.md) completos. Reconstruí las firmas a partir de las fuentes antes de cotejar la exposición. Mi primera prueba fue buscar una pérdida de términos en los extremos y en los cambios de raíz, o una masa distinta en la entrada de B-246. El criterio de parada era localizar la primera inferencia inválida o justificar la transferencia con las hipótesis exactas.

**Dictamen favorable para los dos teoremas públicos.** La cota de masa es incondicional. La de primos recibe una hipótesis universal que [B-246](../../../ShortSieve.lean#L44) satisface por igualdad definicional. La primera precisión necesaria aparece en la aplicación escrita del §4, línea 52. La igualdad entre la banda y los primos añadidos requiere conservar el tope $p\le n$. El dominio de B-250 ya lo garantiza.

| Afirmación | Dictamen |
|---|---|
| `sum_inv_sq_le_two`, líneas 18–29 | Correcta para todo $D\in\mathbb N$, incluso con el resto $-2/(D+1)$ en el mayorante. |
| `harmonic_sum_le`, líneas 31–56 | Correcta. La inyección no requiere coprimalidad ni la unicidad de la descomposición. |
| `log_le_mass`, líneas 58–64, §§1–2 | Correcta. El denominador de cada término es $d$ y el factor global es $1/2$. |
| `prime_count_le`, líneas 66–100, §§1 y 3 | Correcta como implicación, con constante 16 y las dos desigualdades débiles $\log H\ge8$, $A\ge H$. |
| Aplicación y comparación con B-240, §4 | Válida para $u\le v\le1$. Para $v>1$ la banda sin recortar aún mayora el número de primos nuevos. El ahorro respecto de contar $H$ enteros es asintótico. |
| Comprobaciones, §5 | Reproduje la aritmética. La ejecución de Lean y las salidas de axiomas constan en el informe del autor. Esta revisión es matemática y de lectura de tipos. |

## 1. Qué dicen las declaraciones

Los tres índices $A,H,D$ son naturales. Pongo $I_D=\{d\in\mathbb N:1\le d\le D\}$,
$$
 B(D)=\sum_{d\in I_D}\frac{\mu(d)^2}{d},
 \qquad P(A,H)=\#\{p\in\mathbb N:A<p\le A+H,\ p\text{ primo}\}.
$$
`Icc 1 D` incluye ambos extremos. `Ioc A (A + H)` excluye $A$ e incluye $A+H$. Los términos de la masa y las operaciones con el cardinal convertido son reales. Se convierte el valor entero de Möbius a real antes de elevarlo al cuadrado. La suma $A+H$, el filtro de primalidad y su cardinal se calculan antes de convertir el cardinal a real.

El tipo de `Erdos688.SieveMass.log_le_mass` afirma $\forall D,\ \log(D+1)/2\le B(D)$. El de `Erdos688.SieveMass.prime_count_le` tiene la forma
$$
 \begin{aligned}
 &\left[\forall A,H,D,\quad 1\le D\ \Longrightarrow\ D\le A\quad
   \Longrightarrow\ P(A,H) B(D)^2\le H B(D)+D^4\right]\\
 &\quad\Longrightarrow
 \left[\forall H,\quad 8\le\log H\ \Longrightarrow\quad
   \forall A,\quad H\le A\ \Longrightarrow\quad
   P(A,H)\le\frac{16H}{\log H}\right].
 \end{aligned}
$$
La premisa exige todas las longitudes, incluido $H=0$, para cada $A\ge D\ge1$. La prueba la usa una vez, en una raíz determinada solo por $H$. En la conclusión el umbral es común a todas las posiciones admitidas. No hay un supuesto sobre las clases elegidas, los huecos ni la densidad de primos.

## 2. Reconstrucción de la masa

Sean $S_D=\sum_{m\in I_D}1/m$ y $T_D=\sum_{t\in I_D}1/t^2$. `harmonic` es racional, con índices $i=0,\ldots,D-1$ y sumandos $1/(i+1)$. `harmonic_eq_sum_Icc` desplaza esos índices y la conversión a reales conserva suma e inversos. La integral de $1/x$ en $[m,m+1]$ es a lo sumo $1/m$ para $m\ge1$. Sumando se recupera `log_add_one_le_harmonic`, con borde superior $D+1$. Por otra parte,
$$
 \frac2t-\frac2{t+1}-\frac1{t^2}=\frac{t-1}{t^2(t+1)}\ge0
 \quad(t\ge1),
 \qquad T_D\le 2-\frac2{D+1}.
$$
Hay igualdad en el paso $t=1$. Al añadir $t=D+1$ la diferencia tiene numerador $D$, lo que justifica el cierre tras eliminar denominadores positivos.

Para cada $m>0$ escribo el exponente de cada primo en $m$ como $2q+r$ con $r=0,1$. Los exponentes $q$ forman $t$ y los $r$ forman $d$. Entonces $t^2d=m$, $d$ es libre de cuadrados y $\mu(d)^2=1$. Para $m=1$ ambos productos vacíos valen 1. La elección de Lean abarca también $m=0$ porque `exists_sq_mul_squarefree` permite $t=0,d=1$ en ese caso. El cero queda fuera de las sumas.

La aplicación $e(m)=(d,t)$ admite inversa izquierda $(d,t)\mapsto t^2d$, luego es inyectiva. Cuando $m\in I_D$ los dos factores son divisores positivos de $m$ y no exceden $D$. En el producto $I_D\times I_D$ el sumando en $e(m)$ vale $\mu(d)^2/(d t^2)=1/m$. Todos los términos que quedan fuera de la imagen son no negativos, justo la condición de `Finset.sum_le_sum_of_injOn`. La cota resultante es
$$
 \log(D+1)\le S_D\le B(D)T_D\le 2B(D).
$$
El último paso usa $B(D)\ge0$. Para $D=0$ todas las sumas y $\log 1$ valen cero. Para $D=1$ se obtiene $S_1=T_1=B(1)=1$. No se divide por $B(0)$.

Por unicidad de los exponentes se obtiene además la igualdad
$S_D=\sum_{1\le t\le\sqrt D} B(\lfloor D/t^2\rfloor)/t^2$.
La uso como comprobación independiente. Imponer $\gcd(d,t)=1$ destruye esta identidad en $m=8=2^2\cdot2$.

## 3. Enlace con la criba finita

Leí [los pesos](../../../ShortSieveWeights.lean), [el núcleo](../../../ShortSieveKernel.lean), [el error](../../../ShortSieveInterval.lean), [la conclusión](../../../ShortSieve.lean) y [el informe de `criba_cuadrado`](../../packets/criba_cuadrado/informe.md). En `ShortSieveWeights`, líneas 17–21, la notación local `μ` se expande a `ArithmeticFunction.moebius`. Al desplegar ambas definiciones de `mass` quedan idénticos el intervalo, las conversiones, el cuadrado y el denominador. `prime_bound` recibe $A,H,D$, la prueba de $1\le D$ y la de $D\le A$ en ese orden. Con ambos módulos importados y las cuatro entradas de la conclusión en contexto, el término es

~~~lean
Erdos688.SieveMass.prime_count_le Erdos688.ShortSieve.prime_bound H hH A hA
~~~

Verifiqué por escrito la premisa. Con $v_d=\mu(d)/d$ y $b_k=k\sum_{d\in I_D,\,k\mid d}\mu(d/k)v_d$ se tiene $b_1=B(D)$. Al intercambiar sumas para $r\in I_D$ el coeficiente de $v_d$ en $\sum_{r\mid k,\,k\in I_D} b_k/k$ es cero si $r\nmid d$. Para $d=rs$ vale $\sum_{j\mid s}\mu(s/j)=\mathbf1_{s=1}$ por expansión de $\prod_{p\mid s}(1-1)$. Así se recupera $v_r$ para todos los índices, también los no libres de cuadrados. Con $[k,l]=\operatorname{mcm}(k,l)$, la identidad de divisores de Euler da
$$
 \sum_{k,l\in I_D}\frac{b_k b_l}{[k,l]}
 =\sum_{r\in I_D}\varphi(r)\left(\sum_{k\in I_D,\,r\mid k}\frac{b_k}{k}\right)^2
 =\sum_{r\in I_D}\frac{\varphi(r)\mu(r)^2}{r^2}\le B(D).
$$
En efecto $1/[k,l]=\gcd(k,l)/(kl)$ y $\sum_{r\mid\gcd(k,l)}\varphi(r)=\gcd(k,l)$ por clasificación según el máximo común divisor. Se conservan la diagonal y los pares ordenados. Se usa $\varphi(r)\le r$ en la última desigualdad.

En $(A,A+H]$ el número de múltiplos de $m=[k,l]$ es $\lfloor(A+H)/m\rfloor-\lfloor A/m\rfloor$. La diferencia respecto a $H/m$ tiene valor absoluto menor que 1. Por ello el error de cada pareja se mayora por $|b_k b_l|$ incluso con signo negativo. Cada término de $b_k$ cuesta en valor absoluto a lo sumo $k/d\le1$, así que $(\sum|b_k|)^2\le D^4$. Si $D=A$ todavía se tiene $p>D$ para cada primo del intervalo. En estos primos solo contribuye $b_1$ y en el resto el cuadrado es no negativo. Sumar los cuadrados da exactamente la cota requerida por `hBound`. Esto comprueba el enlace lógico sin suponer de entrada la desigualdad ni atribuir su demostración al módulo B-247.

## 4. Raíz cuarta, signos y constante

Pongo $L=\log H$. En Lean, `Real.log 0` y `Real.log 1` valen cero. El supuesto $L\ge8$ da $H>0$ y $L>0$. Con $s=\lfloor\sqrt H\rfloor$ y $D=\lfloor\sqrt s\rfloor$,
$$
 D^2\le s<(D+1)^2,\quad s^2\le H<(s+1)^2
 \quad\Longrightarrow\quad D^4\le H<(D+1)^4.
$$
Para la desigualdad estricta se usa $s+1\le(D+1)^2$ en naturales. Así la doble raíz entera da el suelo de la raíz cuarta real. Las dos raíces son positivas y no aumentan el argumento, luego $1\le D\le H\le A$. En particular $H=k^4$ da $D=k$, y $A=H$ está permitido. La comparación superior de potencias, convertida a reales, y la monotonía del logaritmo dan
$$
 8\le L\le 4\log(D+1)\le8B,\qquad B=B(D)\ge1.
$$
De ahí $D^4\le H\le HB$. La premisa da $PB^2\le2HB$ con $P=P(A,H)$. Como $B>0$, queda $PB\le2H$. Multiplicar $L\le8B$ por $P\ge0$ y dividir por $L>0$ da $P\le16H/L$. El cálculo admite el borde $L=8$, aunque ningún $H$ natural lo alcanza. En cambio, al admitir $H=1$ sin condición sobre el logaritmo, $P(1,1)=1$ excedería el lado derecho, que por la división por cero en Lean vale 0.

Como contraste, la diferencia del último paso admite la identidad
$$
 B(16H-PL)=8\big[(HB+D^4-PB^2)+(H-D^4)+H(B-1)\big]+PB(8B-L).
$$
Cada sumando es no negativo por una hipótesis o estimación ya comprobada. El control evalúa también esta identidad en una cota racional superior de $L$.

## 5. Alcance para Erdős 688 y primera precisión

Para $n\ge2$ y $u\le v$, [`Erdos688Prop`](../../../RealBridge.lean#L25) solo admite primos hasta $n$. Al bajar el corte de $v$ a $u$ se añaden exactamente los primos de
$$
 (n^u,n^v]\cap[1,n].
$$
La primera frase del [§4 del informe](../../packets/masa_criba/informe.md#L52) omite el recorte si se lee para $v$ arbitrario. Escribo $A=\lfloor n^u\rfloor$ y $H=\lfloor n^v\rfloor-A$. En $n=4096$, $u=1$, $v=13/12$ salen $A=H=4096$, $\log H>8$. La banda contiene 464 primos, entre ellos 4099, y en el problema no se añade ninguno. Esta distinción no altera las dos declaraciones revisadas. El uso de [`slice_class`](../../../GapBudget.lean#L45) y la ficha B-250 ya exigen $v\le1$.

Bajo $u\le v\le1$, la monotonía da $A+H=\lfloor n^v\rfloor$ aun con resta natural. [`band` y `mem_band`](../../../Bands.lean#L17) conservan el primo de la derecha y excluyen el de la izquierda cuando los extremos son primos. Si los suelos coinciden se tiene $H=0$ y la banda es vacía. [`slice_card`](../../../GapBudget.lean#L33) usa $P(A,H)\le H\le n^v-n^u+1$. Con $H\le A$ y $\log H\ge8$ se puede tomar el mínimo entre $H$ y $16H/\log H$. **El segundo término mejora el primero solo si $\log H>16$.** El primer $H$ admisible es 2981 y el primero que mejora $H$ es 8 886 111.

Sea $g(c,a)$ el número de huecos en $[1,n]$ con una sola clase $a(p)$ por primo de $(n^c,n]$. Por [`old_holes`](../../../GapBudget.lean#L14) un hueco antiguo que desaparece tiene una incidencia de la banda nueva. La misma función $a$ se restringe a los primos antiguos. Cada nueva clase ocupa a lo sumo $\lceil n/p\rceil\le2n/p\le2n/n^u$ posiciones por [`class_upper`](../../../PrimeBridge.lean#L102) y [`one_price`](../../../OutsideCharge.lean#L53). Por tanto, en el dominio indicado,
$$
 g(v,a)-g(u,a)\le \frac{2n}{n^u}\min\left(H,\frac{16H}{\log H}\right)
$$
para toda asignación, sin exigir que se cubra el intervalo. La diferencia cuenta huecos que desaparecen, aunque al mayorarla se sumen incidencias repetidas. No resulta de aquí una separación de exponentes ni una mejora de $1/e$.

**Comparación con B-240.** En [§6 de la prueba escrita](../../packets/efectivo/informe.md#L268) y [§5 del dictamen](../lectura_efectivo/informe.md#L236), $z=\lfloor\sqrt H/\log H\rfloor$, $G(z)=\sum_{1\le d\le z}\mu(d)^2/\varphi(d)$ y el primer peso es 1. Para $d$ libre de cuadrados, sumar $1/j$ sobre todos los $j$ con radical $d$ da $1/\varphi(d)$ por producto de series geométricas, incluido $d=1$. Por ello $G(z)\ge S_z$. En B-240 la cota $H/G(z)+z^2$ para primos mayores que $z$ implica $2{,}11H/\log H$ si $\log H\ge250$, pues $\log(z+1)\ge(\log H)/2-\log\log H\ge(1/2-6/250)\log H$ y $1/(1/2-6/250)+1/250<2{,}11$. Esa minoración de $G$ no se transfiere a $B$. El primer fallo de $B(D)\ge\log(D+1)$ ocurre en $D=12$,
$$
 B(12)=1951/770<64/25<\log13<G(12)=113/30.
$$
El control contrasta también $0\le D<12$.

**Uso en B-250.** Con $T=n^d$, $s=V\log n$, $A=\lfloor Te^{-s}\rfloor$ y $H=\lceil Ts\rceil$, supongamos $\log n\ge40$, $d\le1$, $V>0$, $s\le1/8$ y $Ts\ge n^{1/5}$. Se tiene $H\le2Ts\le T/4\le Te^{-s}$ por $e^{-s}\ge1-s$, de donde $H\le A$. Además $\log H\ge(\log n)/5\ge8$. La desigualdad $T\le Te^{-s}+H$ implica $\lfloor T\rfloor\le A+H$, porque $H$ es entero. Así se mantiene el extremo superior y la cuenta da $16H/\log H\le160TV$. Solo se cobran las clases de la franja original.

Al cotejar la referencia posterior `0a5c273c897869b550c4248ba088d7051643e043`, encontré el término del §3 en `SieveSliceCount.lean`, líneas 16–18. El tipo de `SieveSlice.cost` conserva $d\le1$ al estimar el coste de cada clase. **Siguiente paso de integración.** Comprobar en el candidato conjunto que `Erdos688.SieveSlice.cost n` satisface `Erdos688.Pass.Cost n` antes de especializar el descenso. Esta comparación de interfaces deja aparte la revisión completa de B-250 y B-251.

## 6. Reproducción y alcance de los controles

El [control independiente](control.py) usa solo la biblioteca estándar de Python. Calcula $\mu$ por inversión de la suma sobre divisores y enumera por separado los pares mediante la detección de cuadrados divisores. Los intervalos para el logaritmo usan $k=\lfloor\log_2 x\rfloor$, calculado por longitud binaria, e $y=1-2^k/x$. A $\log x=k\log 2-\log(1-y)$ se le aplica, también para $\log 2$ con $y=1/2$,
$$
 0\le -\log(1-y)-\sum_{j=1}^{40}\frac{y^j}{j}
 \le \frac{y^{41}}{41(1-y)}\quad(0\le y\le1/2).
$$
El resto se acota término a término por la serie geométrica. Esto da, redondeando hacia fuera, $\log2980<7{,}999678580$ y $\log2981>8{,}000014093$, además de $\log8886110<15{,}999999942$ y $\log8886111>16{,}000000053$.

* En los 257 prefijos $0\le D\le256$ comprobé las masas, la suma restringida por $dt^2\le D$, el producto completo y el resto telescópico. Contrasté las raíces para $0\le H\le65536$ y a ambos lados de cuartas potencias, incluidas las de $2^{53}+1$ y $10^{80}-1$.
* Para $7\le D\le256$ comprobé $(B+1)\,4\log(D+1)\le16B^2$ con la cota superior del logaritmo. Esto certifica la transferencia condicional para $2981\le H<257^4$ porque $D^4/H\le1$ y $\log H\le4\log(D+1)$. La prueba general está en los §§2–4.
* Una criba directa de los enteros $A+1,\ldots,A+H$ contrasta la premisa en tres intervalos cortos y la cadena completa en otros trece. Para $(2999,5981]$ se obtienen 352 primos, 351 si se excluye también 5981 y 353 si se incluye también 2999. En $A=H=2981$ salen 352. Para $A=H=8\,886\,111$ comprobé también por una criba desde 2 que $\pi(2H)-\pi(H)=1\,137\,638-595\,341=542\,297$.

Con Python 3.12.14 ejecuté desde la raíz de la copia

~~~sh
R=research/reviews/lectura_masa_criba
python3 -B "$R/control.py"
python3 -B "$R/control.py" --self-test
python3 -B -O "$R/control.py"
python3 -B -O "$R/control.py" --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$R/control.py"
git diff --check
git diff --no-index --check /dev/null "$R/control.py"
git diff --no-index --check /dev/null "$R/informe.md"
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Con y sin optimización obtuve las mismas dos salidas, con códigos 0 y 10 respectivamente.

~~~text
CONTROL_OK masas 257 bloques 250 intervalos 13 P(8886111,8886111) 542297
VIOLATION: m=8 peso 0 esperado 1/8
~~~

La mutación exige coprimalidad sin tocar el peso esperado. El examen estático estricto dio 0 errores y 0 avisos. Git no emitió diagnósticos, con código 0 para `git diff --check` y 1 por diferencia al comparar los archivos nuevos con `/dev/null`. El control público dio 2 364 archivos, 467 módulos, 241 lemas y objetivos, 108 investigaciones y 10 reservas.

Repetí con `python3 -B -` los bloques Python de los dos informes de producción. En B-247 se recuperaron los 256 pares, 65 537 raíces y el primer $H=2981$. En B-246 se recuperaron 528 coordenadas, 160 intervalos y 57 200 parejas ordenadas. Ejecuté también, con `python3 -B` y de nuevo con `--self-test`, [el anexo B-236](../../statement_checks/lectura27b/anexo.py), [el control B-240](../../packets/efectivo/verificar.py) y [su control de revisión](../lectura_efectivo/control.py). Los tres dieron código 0 en modo normal y 10 con la mutación. Se reprodujeron respectivamente 14 622 cambios de corte, 65 840 traslados y 1 140 traslados. Estas pruebas previas no sustituyen el control de la masa con denominador $d$.

## 7. Fuentes, autoría y vigencia

La [ficha B-247](../../../docs/research/priority-state.json) propuso el argumento que formalizó `masa_criba`. La prueba finita es de `criba_cuadrado`. La identidad de los márgenes y el control son de esta revisión. La rama aislada es `r20/lectura_masa_criba`. Reserva `eed5cc51c843b11d9dd5711255b9347c842e8cf6`, copia `213561e5523927d06cb47a32353f0effe68bfcc9`, versiones de estado, prioridad y catálogo 77/11/134. Entre ambas solo se añadieron reservas. Sin remoto configurado.

Comparé por SHA-256 las fuentes de las fichas B-246 y B-247 y la evidencia de los relevos B-236 y B-240. Coinciden los 36 archivos distintos en las dos revisiones históricas del autor, `d5a38acb1509ae0403ff58a884c0d0c1be86cb70` y `515e0d6286c1e7ca03494dea6a8a7c3370182e7d`. Con los siete archivos de producción B-246 y B-247 coinciden las 43 huellas en la reserva, la copia y `main` en `0a5c273c897869b550c4248ba088d7051643e043` (81/11/140). En esta última referencia, externa a la copia, cotejé también por `git show` las huellas SHA-256 de B-250. Las de `SieveSliceCount.lean` y `SieveSlice.lean` son `e83c897c66c8d8a48f6ac4d6fc663d09e10249def16a525ef6342114f4d0a458` y `fe5d27165c8b359a723d5defe44eb1aa90bc99aeec68109051b59ed0a99ed6c8`. Verifiqué además el [manifiesto B-236](../../statement_checks/lectura27b/fuentes.sha256) resolviendo `tipos.txt` junto al manifiesto y los 30 módulos desde la raíz.

Además de B-246 y B-247, leí las fuentes completas de la ficha B-247 y las demostraciones utilizadas en la aplicación. La lectura del [dictamen sobre B-240](../lectura_efectivo/informe.md) se centró en el §5. Consulté como contexto [B-209 §5.1](../../packets/cola_exacta/informe.md#L214), [B-227 §3.4](../../packets/energia_espectral/informe.md#L262) y [el cambio de corte en B-236](../../statement_checks/lectura27b/revision.md#L69). No revisé las cadenas asintóticas completas de esos trabajos.

El proyecto fija Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. En esa revisión de Mathlib cotejé la descomposición (`Algebra/Squarefree/Basic.lean`, 279–290), la notación y el cuadrado de Möbius (`NumberTheory/ArithmeticFunction/Moebius.lean`, 53–90), `NumberTheory/Harmonic/Defs.lean` y `Bounds.lean`, la comparación de sumas por inyección (`Algebra/Order/BigOperators/Group/Finset.lean`, 228–235, versión aditiva), las raíces (`Data/Nat/Sqrt.lean`, 30–67) y las reglas de `Analysis/SpecialFunctions/Log/Basic.lean`. Comprobé los usos pertinentes, sin auditar toda la biblioteca. **No ejecuté Lean.** La comprobación de elaboración, axiomas y reproducción del enlace en el candidato integrado corresponde al orquestador.

| Archivo desde la raíz | SHA-256 |
|---|---|
| `SieveMass.lean` | `c6b7c54c66f2e8218aacf77e01bdbc8afd61cd2b613762ef6d3918288ac7b2c9` |
| `research/packets/masa_criba/informe.md` | `05419ee832d80ebb33241480ddb895ad98c7c267801778d1a001e7f85e5875e0` |
| `ShortSieveWeights.lean` | `3b8b4474c9fb35e024a9e13309930a9a39c441eac89ba9367bfbc3f2d08b4534` |
| `ShortSieveKernel.lean` | `9bd5d6027c119368dfe7d55b12d6ce847636c0f5fc2622f47182367377072b83` |
| `ShortSieveInterval.lean` | `94396acf0d73eedc4c242af3dea9f4149bed2715044e8ca015bb6cd54278aef6` |
| `ShortSieve.lean` | `a70999c751e14f52dff35420c5f8644513750f4e9aa4947cc2ffabe3d6dfec88` |
| `research/packets/criba_cuadrado/informe.md` | `08bc9be45ab5045e1c0e0ea46f20bd30f7780709c545a6d0ccfd9bf7ad24e1f3` |
| `Bands.lean` | `8ae0a659fb62648b659794a73f9b72e959bd9439eed7545de294c5b72a847c8b` |
| `GapBudget.lean` | `96e3c49fb20315bc2bdc78ee91200442e575e3b4d7c691e1df3cdd4ab142c4a5` |
| `RealBridge.lean` | `61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc` |
| `GapHoles.lean` | `fbe68f3b650632a0d6e7c519569e104c9d771b15e20e07c8770a5bc2015c2e7d` |
| `RepairGreedy.lean` | `10acbddbfd440d520621d2c68b12b71beff6cf83b14eea0c7569174b72c8f984` |
| `OutsideCharge.lean` | `8d7b140bf4bac137acbe4317c2c69a1305bd38dba8e2a7984d0995d72376f9f4` |
| `PrimeBridge.lean` | `e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8` |
| `research/packets/efectivo/informe.md` | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| `research/packets/efectivo/verificar.py` | `5b2ddc24a45bf606cb8c9902a5a0d546e07fd0fe04407e602abcbc4eed64a379` |
| `research/reviews/lectura_efectivo/informe.md` | `a60b81c154481cb7d7f10db1d2c76e4222debb8c1533a5f14a093a9e445787ed` |
| `research/reviews/lectura_efectivo/control.py` | `e92c9317e978fe986a369b0e7262381f2fec095ba918f21788c1acfeee8486bc` |
| `research/statement_checks/lectura27b/fuentes.sha256` | `a2e1f9474a402a18b53d22c59614639fad125d942154abf17f756af959730673` |
| `research/reviews/lectura_masa_criba/control.py` | `162b81a741ed5d512144f409afd99e4455196844c873b62d83c2373e9d8a6d5d` |
