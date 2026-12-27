# Revisión ciega · B-123 (curvaborde) · R123

Revisor: trabajador Orca 9b9d5ac6 (Claude Opus, familia Anthropic). Fecha: 2026-12-26.

Digest de SHA256SUMS: `1763ce81f266304ccef111017e4341f52b2ea3b3497b624e940e8b174fea4e2d` (coincide; `sha256sum -c` OK en los 12 ficheros).

## Primer veredicto (antes del análisis detallado, 2026-12-26)

Lectura inicial: el enunciado es una afirmación sobre la constante continua b(d) de UT, no sobre Erdős 688. Las piezas (fórmula de filas (3), integral I(x), coste R_h, cota de concavidad W_w(q)-q ≥ e·min(q,1-q), cota (5)) parecen plausibles. Puntos a examinar: la cota de pérdida de fase en (5) (promedio sobre la ventana y tramo omitido), la mezcla con peso V(d)/18 en (1), y el paso a sucesiones minimizantes en (2). Veredicto provisional: sin objeción aparente, pendiente de comprobación línea a línea.

## Entradas leídas

Solo el paquete congelado `/workspace/Erdos688/.jobs/revision_curvaborde/`, verificado contra SHA256SUMS: `paquete/informe.md` (bddf125a…), `paquete/verificar.py` (0910bb3d…), `paquete/gate0_receipt.json` (9157c82b…), `transicion-informe.md` (UT, cbd1a79f…), `transicion-alcance.md` (e140eff5…), `enunciado.txt` (a01b12e1…) y `documentacion.txt` (20091e84…). También la guía `.agents/skills/blind-review/SKILL.md`. No he leído `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` ni `revision-2350.md`, aunque figuran en el manifiesto, porque no hacían falta para la revisión. Tampoco he consultado Kanvas, chat ni historial. Según `documentacion.txt`, UT y su fórmula (3) se aceptan como premisa y aquí solo se revisan sus aplicaciones.

## Controles ejecutados (Gate 0)

| Control | Resultado |
|---|---|
| `sha256sum SHA256SUMS` | 1763ce81…4e2d, coincide con el encargo |
| `sha256sum -c SHA256SUMS` | 12/12 OK |
| `python3 -I verificar.py` | `CONTROL_OK`, código 0 |
| `python3 -I verificar.py --self-test` | `VIOLATION: ahorro certificado insuficiente para 14/125`, código 10 (el fallo plantado se detecta) |
| `python3 -I -O verificar.py` | misma salida (sha cc8b5ca1…); usa `check`/`SystemExit` y no `assert` |
| `packet_gate.py run --script <abs>/verificar.py --out receipt_revisor.json --timeout 10 --mem 2G` | PASS; `stdout_sha256` = cc8b5ca149586f9bda636b8533aa0d53c528094df57ce9c89ce0817c23bad76f y `script_sha256` = 0910bb3d…, ambos **idénticos** a los del recibo congelado |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; constants no aportado (skipped) |

Mi recibo es `receipt_revisor.json`. No se ha ejecutado Lean ni existe una declaración en Lean de este resultado. Que el lean_gate no aplique aquí no supone ninguna verificación formal.

## Comprobación del enunciado

Con $d_0=d\le1$ y $D=1$, UT (3) da $b(d)=\inf_w\big(J(w)+\int_d^1W_w/q\big)$. Por tanto $g(d)=b(d)-(1-d)=\inf_w(J(w)+P_d(w))$, como se afirma. Además, $V(0)=\tfrac12+\int_{1/2}^1(1-q)/q\,dq=\log2$ y $V(1)=0$. En $d=1$, (1) queda $C\le C<\gamma-0{,}1111$, coherente con $C\le\gamma-\log(3/2)$. En $d=0$ se obtiene $b_0>C+1+0{,}369\log2/18=C+1+0{,}01421$. El enunciado no es vacío, ya que mejora estrictamente las cotas $C+1-d\le b(d)\le\gamma+1-d$ de UT (1). Es una afirmación sobre la constante continua $b(d)$ del modelo aleatorio de UT y no sobre $\epsilon_n$ de Erdős 688. El propio informe lo dice y yo no encuentro ninguna afirmación que vaya más allá.

## Revisión por secciones

**Perfil y fórmula de filas (3).** Para $x\in[0,1]$, $(1_{[0,a]}*1_{[0,h]})(x)=|[\max(0,x-h),\min(a,x)]|=\min(x,h,1-x)$, y su integral es $ah$. La suma periódica de la convolución es la convolución en el círculo $\mathbb R/t\mathbb Z$ de $(\lfloor a/t\rfloor+1_\alpha)$ y $(\lfloor h/t\rfloor+1_\beta)$, con $|\alpha|=tp$ y $|\beta|=tz$. Solo el término $|\alpha\cap(x-\beta)|$ depende de la fase. Su máximo es $t\min(p,z)$ y su media $tpz$, y la media total es $1/t$. Como el peso es no negativo y se extiende por cero, el máximo sobre $(x,k)$ coincide con el máximo sobre fases de la red completa. Correcto, incluidos los restos nulos. Lo comprobé además por fuerza bruta (máximo sobre las fases de rotura, 3000 pares $(h,t)$ reales aleatorios): error máximo $6\cdot10^{-14}$. El ensayo entero de `rows` del verificador también pasa.

**Integrales exactas (4).** Comprobé a mano la identidad $2(\min(p,z)-pz)=f(p)+f(z)-f(p-z)$ en los dos órdenes, usando que $p-z\equiv u/t \pmod 1$. Para $s>1$, el cambio $t=xs$ da $\int_1^{1/x}(1-1/s)\,ds$, de donde $I(x)=x^2I(1)+x-x^2+x^2\log x$. En $[1/(j+1),1/j]$ el integrando es $2j+1-1/t-j(j+1)t$ y su integral $\tfrac12(1/j+1/(j+1))-\log\frac{j+1}j$. La suma telescópica da $I(1)=\gamma-\tfrac12$. Con $a^2+h^2-u^2=2ah$ y $a+h-u=2h$ se llega a (4). Para $h=1/3$ queda $J=\gamma-\log(3/2)$ exactamente. Una cuadratura numérica directa de $\int(M-1/t)$ para $h=0{,}18$ da 0,275729, frente a $\gamma-0{,}301486=0{,}275736$ de la fórmula. Correcto.

**Coste de transición $R_h$.** Los conjuntos de superficie de nivel son intervalos centrales. Para $q>u$ se añaden $\delta=(q-u)/2\le h$ por cada rampa, así que $W=q/a-(q-u)^2/(4ah)$. La integral $\int_u^1(q-u)^2/q=(1-u^2)/2-2u(1-u)-u^2\log u$ es correcta. La cota $g(d)\le J+P_0(w_h)=J+R_h-1$ se deduce de $W\ge q$. Correcto.

**Certificado de la cota superior.** En `costs` todos los logaritmos se redondean en la dirección adecuada: cota superior de $\log a$ y $\log h$ en $J$, y cota inferior de $\log u$ en $-u^2\log u$. En $R_h$ se usa la cota superior de $\log u$, lo que da una cota inferior del numerador restado. El resto de la serie se acota geométricamente, y para $k<0$ se usa $\min/\max$ con $k\log2$. El ahorro certificado es $\ge0{,}11110529$. Con mpmath obtengo 0,1111052901. El margen sobre 0,1111 es solo $5{,}3\cdot10^{-6}$, pero está certificado en aritmética racional. Barriendo $h$ en pasos de 0,001, el óptimo es $h\approx0{,}181$ con 0,1111058, así que la constante 0,1111 está prácticamente optimizada dentro de esta familia. La desigualdad estricta sobrevive al límite $d\downarrow0$ porque la cota $\gamma-0{,}11110529$ es uniforme en $d$. Correcto.

**Concavidad y $W_w(q)-q\ge e\min(q,1-q)$.** $W_w$ es cóncava (mezcla de candidatos), vale 0 en $q=0$ y 1 en $q=1$, y en $q_0=|\{w>1\}|$ se tiene $W\ge q_0+e$. La interpolación da $\ge e\min(q/q_0,(1-q)/(1-q_0))\ge e\min(q,1-q)$. Si $q_0=0$, entonces $e=0$. El caso $q_0=1$ es imposible porque $\int w=1$. Correcto.

**Cota (5) por pérdida de fase.** Para $t\in(1/(j+1),1/j)$ se tiene $1-jt<t$, así que los intervalos $[it,it+1-jt]$, $0\le i\le j$, son disjuntos y están en $[0,1]$. El promedio de la fila de $j+1$ puntos pierde como mucho $e/(1-jt)$ respecto de $M_1=j+1$. En el resto, la pérdida es $\le M_1-1/t\le1$, porque la fase uniforme da $M_w\ge1/t$. El corte en $400/(401j)$ es mayor que $1/(j+1)$ porque $j\le40<400$. Esto da exactamente $K=\sum_{j\le40}\frac1j\log\frac{401}{j+1}$ y $A=\frac1{41}+\frac{H_{40}}{401}$. Valores en alta precisión: $A=0{,}035060$, $K=17{,}63514$. $J(1)=\gamma$ se obtiene por cálculo directo. Contrasté además (5) numéricamente en 12 pesos (perfiles $w_h$, el constante y lineales a trozos aleatorios): nunca se viola. El margen mínimo es 0,0347, en el peso constante, donde $J=\gamma$ y la cota es $\gamma-A$. Correcto.

**Cota inferior uniforme (1).** Por (5) y $\gamma-C\ge\log(3/2)>0{,}405$ se tiene $J\ge C+0{,}369-18e$. La mezcla con $\lambda=V(d)/18\in[0,\log2/18]\subset[0,1]$ y $P_d\ge eV(d)$ cancela $e$. Después se toma el ínfimo y el límite, con $V$ continua. Además, $0{,}369\log2/18=0{,}014210>0{,}014$, comprobado con la cota inferior de $\log2$. Correcto.

**Monotonía estricta (2).** Para una sucesión minimizante en $d>0$, a partir de cierto término se cumple $J\le J+P_d<\gamma-0{,}1111$, porque $g(d)\le\gamma-0{,}11110529$ con desigualdad estricta. Por (5), $e>(0{,}1111-A)/K\ge0{,}00431>1/240=0{,}004167$. El verificador comprueba la versión más burda $0{,}1111-0{,}036>18/240$. Para esos pesos $J+P_d\ge g(r)+e(V(d)-V(r))$. Esto no requiere la existencia de un minimizador. El caso $d=0$ se obtiene por límite usando la existencia de $b(0)$ (UT). La positividad estricta se debe a que $v>0$ en $(0,1)$. La consecuencia «$(1+1/240)s$» es correcta en términos de $b$ para $0\le d<r\le1/2$, donde $V(d)-V(r)=r-d$. Correcto.

**Extremos de los parámetros.** $d=1$, $r=1$: trivial y coherente. $d=0$: solo como límite iterado, y así lo declara el texto. $h=9/50$ y $h=1/3$ están en $(0,1/2)$. En el verificador $u>0$ y el dominio del logaritmo se comprueba. Pesos con $e=0$: cubiertos.

## Hallazgos

1. [cosmetic] Resultado, frase «en la mitad inferior del intervalo…»: conviene precisar «para $0\le d<r\le1/2$», pues se necesitan ambos extremos en $[0,1/2]$. Reparación: añadir esa condición. Comprobado: sí.
2. [cosmetic] El margen del certificado superior es muy estrecho ($5{,}3\cdot10^{-6}$). Es válido porque se certifica en aritmética racional, pero cualquier revisión de las constantes debe volver a ejecutar el certificado. Sin reparación necesaria.
3. [cosmetic] «La función $W_w(q)-q$ es cóncava por mezcla de funciones admisibles»: conviene decir «por mezcla de candidatos $F$ admisibles», que es lo que se usa. Sin efecto en la prueba.

No he encontrado gaps, errores ni contraejemplos.

## Veredicto final

**Sin objeción** al paquete con digest `1763ce81f266304ccef111017e4341f52b2ea3b3497b624e940e8b174fea4e2d`, condicionado a la premisa UT, incluida su fórmula (3) y la existencia de $b(0)$, que según el encargo se admite ya revisada. «Sin objeción» no significa «correcto»: es una revisión de prosa por una sola familia de modelos.

Separación pedida:
- **Auditoría del proyecto:** el digest coincide y los 12 hashes son OK.
- **Gate 0:** PASS; la re-ejecución da stdout y script sha idénticos al recibo congelado, y `check --strict-warnings` da PASS sin advertencias.
- **lean_gate:** no aplicable y no ejecutado; no hay formalización.
- **Revisión entre familias:** esta es una revisión de familia Anthropic, sin objeción.
- **Problema original:** Erdős 688 sigue abierto. El resultado trata de la constante de umbral del modelo aleatorio de UT y no identifica los huecos aritméticos con una muestra.

## Qué no he comprobado

- La propia UT (§§2–7 de transicion-informe.md), en particular la dualidad (2)–(3), la existencia del límite $b(0)$ y la relación entre $b(d)$ y la cobertura. Se admite como premisa por instrucción.
- Ninguna formalización en Lean.
- Si las constantes 0,014 y 0,1111 son óptimas más allá de la familia $w_h$; esto no se afirma.
- Los ficheros del manifiesto no relacionados (688.md, 688_estado.txt, 688_map.tsv, 195-serial.log, revision-2350.md).

Scripts auxiliares del revisor: `comprobacion_formulas.py` (fórmulas (3), (4), $R_h$ y constantes en alta precisión) y `comprobacion_cota5.py` (contraste numérico de (5)).
