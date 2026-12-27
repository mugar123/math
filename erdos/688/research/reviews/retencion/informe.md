# Revisión ciega R74 · B-74 «Retener clases después de verlas y completar todas las demás»

Revisor: Claude (familia Anthropic, modelo Opus 5.x), sesión Orca 4f0870a6, tarea task_e11f91b7120b. Fecha: 2026-12-26. Tiempo aproximado: 40 min.

## Digest revisado

- `SHA256SUMS`: `468b7702125ecbc89c71180105a9715cf1d8543a4476ca6ca7aa088b583445c1` (coincide con el encargo).
- `sha256sum -c SHA256SUMS`: los 9 ficheros OK. Entre ellos `paquete/informe.md` = `1864da88…0eeb`, `paquete/verificar.py` = `1f017f5f…7aab` y `paquete/gate0_receipt.json` = `072d6a99…5edab`.
- No he modificado nada en `.jobs/revision_retencion/`.

Ficheros leídos: guía `.agents/skills/blind-review/SKILL.md`, `paquete/informe.md` (entero), `paquete/verificar.py`, `paquete/gate0_receipt.json` y, del manifiesto, `enunciado.txt`, `688.md`, `revision-2350.md`, `688_estado.txt`, `688_map.tsv` y `195-serial.log` (por encima, solo como contexto). No he leído Kanvas, el chat compartido, el historial del ítem ni otras revisiones.

## Primer veredicto (antes de leer nada más que el informe)

Está guardado en `primer_veredicto.md` (con marca UTC). Dice que no hay objeción matemática y que puede haber observaciones de redacción. Después de los controles y de releer la prueba, lo mantengo.

## 1. Enunciado, cuantificadores y definición de subfamilia retenida

- **Modelo.** Se fijan $c\in(0,1)$ y $\mathcal H=\{p\in\mathcal P: p>\sqrt n\}$. Cada $a_p$ es uniforme e independiente. $A\subseteq\mathcal H$ se elige **después** de ver todos los $a_p$. Los primos de $B=\mathcal P\setminus A$ (incluidos los altos no retenidos y todos los de $(n^c,\sqrt n]$) reciben residuo libre. $h_*(A)$ es el mínimo de huecos. La definición es coherente. «Retener» significa usar exactamente el $a_p$ propuesto.
- **Orden de los cuantificadores.** Es «con probabilidad $\to1$, para todo $A$ y toda extensión». La prueba lo respeta: los sucesos de §3 y §4 se definen sin referencia a $A$. Dentro de cada bloque, el suceso de §3 controla a la vez *todos* los primos (cuenta $N$ excepcionales para cada prueba $X$ fija). Las elecciones anteriores de $A$ solo influyen a través de $W$, y $W$ se enumera ($2^{\pi(P)}$ opciones dado el vector anterior). El muestreo de §5 es un promedio auxiliar determinista una vez fijados $A$ y la extensión. No hace falta una unión sobre extensiones, y la prueba no la usa.
- **¿Es vacío?** No. Con $c=9/25$ y $A=\mathcal H$, (1) da $h_*/n\ge \tfrac12(1-\log\tfrac{25}{18})-o(1)\approx0{,}336$: retener todas las propuestas altas impide cubrir. Con $A=\emptyset$ se recupera la cota trivial $1-s_{\mathcal P}$. Si $s_B>1$, (1) es trivial pero sigue siendo verdadera.
- **Alcance.** §1, §6 y §7 delimitan bien la afirmación: se trata de la distancia (en masa recíproca alta) a la muestra aleatoria. El informe no afirma que no haya coberturas, ni da una cota para $\epsilon_n$, ni nada sobre propuestas por debajo de $\sqrt n$. No resuelve ni la parte (i) ni la (ii) de `enunciado.txt`, y no dice hacerlo.

Conclusión de §1: el enunciado está bien formulado y no es vacío. El alcance declarado es correcto.

## 2. Intervalos y coste de enumeración

- **Recorte a $(\sqrt nL^3, n/L^{20}]$.** Por Mertens, la masa excluida es $O(\log L/L)$ y el tamaño total de sus clases es $O(n\log L/L)+\pi(n)=o(n)$. Liberar primos de $A$ a $B$ solo reduce $h_*$ (la propuesta sigue siendo una opción) y cambia $s_A$ y $s_B$ en $o(1)$. Correcto.
- **Bloques diádicos.** Hay $O(L)$ bloques de masa $O(1/L)$. $\beta=PL^8/n\le L^{-12}$ crece de un bloque al siguiente.
- **Recuento.** $\log\#W\le\pi(P)\log2=O(P/L)$. Para $Z$, $(KM/\ell)\cdot3L=O(KP/L^5)$. Total $O(P/L)$. Correcto. Además $|X|\le2KM_0$ en ambos tipos.

## 3. Criba (2) y suceso de pocos excepcionales

- **Identidad.** $\sum_p p\sum_b(N_p(b)-|X|/p)^2=\sum_p\sum_{h=1}^{p-1}|F(h/p)|^2$. Correcta.
- **Separación.** Las fracciones están separadas al menos $1/(pp')>1/(4P^2)$ (y $1/p$ si comparten $p$), también al dar la vuelta al círculo.
- **Lema de Gallagher en versión débil.** $|f(c)|\le$ media de $|f|$ sobre el arco más $\int|f'|$, con $f=F^2$. Con Cauchy–Schwarz y Parseval queda $(4P^2+4\pi n)|X|$. Constantes comprobadas.
- **Chebyshev con $1/p\le p/P^2$.** Da $\mathbb EN\le (PL/M_0)^2(4P^2+4\pi n)|X|/P^2$, y $P^2\ge n$ hace el factor $O(1)$. Para $M_0=M$ sale $O_K(P/L^6)$; para $M_0=n$ es aún menor.
- **Cola binomial.** $\Pr(N\ge k)\le(e\mathbb EN/k)^k$ con $k=\delta P/L$. La razón es $O_K(\sqrt{\log L}/L^5)$, así que el exponente es $\approx 5\,P\sqrt{\log L}/L$. Supera el recuento $O(P/L)$ porque $\delta\log L=\sqrt{\log L}\to\infty$. La suma sobre $O(L)$ bloques es despreciable, ya que $P\ge\sqrt n$. Correcto.
- **(3).** Los primos ordinarios cuestan $O(P/L)\cdot M_0/(PL)$. Los excepcionales son menos de $k$ y cada uno cuesta $\le 2KM_0/P$: total $O(K\delta M_0/L)$. La cota superior para $X=W$ usa $N_p\le n/P+1$. Correcto.

Conclusión de §3: sin objeciones.

## 4. Colisiones intrabloque (4)

- **Exclusión del paso $q$.** Es necesaria. Si $q$ estuviera en la familia, la progresión $R$ igual a la clase $a_q$ tendría $(d-1)_+\approx ms'$. El argumento la aplica correctamente: solo hace falta $q\notin A_0$, y los pasos de los segmentos pertenecen a $B$.
- **Monotonía de $(d-1)_+$ y Bonferroni.** Dan $\mathbb E[\text{incid.}]-\mathbb E[\text{unión}]\le m s'^2/2=O(m/L^2)$.
- **Martingalas.** La de Doob para los supervivientes tiene incremento $(U/p-J)\prod_{r>p}(1-1/r)$. He comprobado la fórmula. Las cotas son $|Y|\le b_0=m/P+1$ (por coprimalidad) y $\mathrm{Var}\le b_0m/p$.
- **Desigualdad exponencial.** $e^u\le1+u+u^2$ para $|u|\le1$. Con $\theta=t/(2(V+b_0t))\le1/(2b_0)$ queda $2\exp(-t^2/(4(V+b_0t)))$. He rehecho la cuenta. El exponente es $\asymp\min(m,P)/L^3\ge L^{11}$, frente a $3L$ de la unión sobre $n^3$ progresiones. Correcto.
- **(5).** «Borrados $=\sum d-\sum(d-1)_+$» es una identidad exacta (la confirma también el verificador). La iteración de la primera línea, con errores $O(\delta n/L)\cdot O(L)=O(\delta n)=o(n)$ y $\sum s_j^2=O(1/L)$, da $|W_{\rm fin}|=e^{-s_A}n+o(n)$ uniformemente en $A$.

## 5. Muestreo, misma extensión en todas las escalas

- **Segmentación.** Basta $q\le n/(2\ell)$ para que cada clase tenga $\ge2\ell$ términos. Los segmentos miden entre $\ell$ y $2\ell$. Los primos libres $q>n/(2\ell)$ aportan $O(n\log L/L)+\pi(n)=o(n)$. El número de segmentos es $\le C_cn/\ell$.
- **Muestreo.** Con $K>4eC_c$, la cola de Chernoff es $\le4^{-KM/\ell}$, y $M/\ell=P/L^6\ge\sqrt n/L^3$. El error en el suceso malo es $\le 2n\cdot4^{-KM/\ell}=o(M/L^2)$. En el suceso bueno, $Z$ es una prueba admisible y (5) vale de forma determinista.
- **Identidad $\mathbb E|U\cap Z|=\beta T_\beta(U)$.** Exacta para $U$ fijo. $W$ y $W'$ no dependen del muestreo.
- **Concatenación.** $g_\beta(d)$ decrece en $\beta$ y $\mathbf 1_{d>0}\le g_\beta\le d$. La cadena $T_{\beta_{j+1}}(W_{j+1})\le T_{\beta_j}(W_{j+1})\le(1-s_j)T_{\beta_j}(W_j)+O(\delta n/L)$ es válida. El resultado es $|W_{\rm fin}\cap\{D>0\}|\le e^{-s_A}(s_Bn+\pi(n))+o(n)$. Restándolo de la estimación de supervivientes sale (1).

Este es el paso que soporta el peso. Lo he comprobado línea a línea y no encuentro grieta. Un punto a destacar, que no es un fallo: el promedio auxiliar convierte una afirmación sobre *una* extensión arbitraria en una media sobre pruebas pequeñas ya controladas, así que no hace falta una unión sobre extensiones.

## 6. Igualdad para $c\ge1/2$ y constantes

- **Centro común.** Con $t$ como centro común, dos clases libres solo se cortan en $t$ porque $qq'>n$. La incidencia media es $s_B|H|\pm|B||H|/n$, y la pérdida por repeticiones es $\le|B|$. Hay $|H|=e^{-s_A}n+o(n)$ uniformemente, tras restituir los extremos (coste $o(n)$). La igualdad asintótica es correcta y simultánea en $A$.
- **Cifras para 9/25, con mpmath a 30 dígitos.** $r=\log(25/9)-1=0{,}02165124753\ldots$.
  - Primera pasada: $r+2/50000=0{,}0216912<0{,}022$.
  - Segunda pasada: $r+1/(50000\cdot0{,}978)=0{,}02167170<0{,}021672$, con margen $3{,}0\cdot10^{-7}$, suficiente para absorber el $o(1)$. Usar $1/(1-0{,}022)\ge e^{0{,}022}$ es legítimo.
  - Porcentaje: $0{,}021672<0{,}0313\log2=0{,}0216955$, y $1-0{,}021672/\log2=0{,}96873$. «Más del 96,87 %» es correcto, entendido como masa $\sum1/p$ de $\mathcal H$, tal como dice el informe.
- **Despeje.** $s_A\le r+e^{s_A}h_*/n+o(1)$ se deduce bien de (1) con $s_B=\log(25/9)-s_A+o(1)$.

## 7. Controles finitos y Gate 0

| Control | Resultado |
|---|---|
| `python3 -I verificar.py --self-test` | `VIOLATION: concatenación al cambiar de escala, d=2`, salida 10 (el fallo plantado se detecta, como se espera) |
| `python3 -I -O verificar.py` | salida 0, mismo stdout; no depende de `assert` |
| `packet_gate.py run --script …/paquete/verificar.py --out research/reviews/retencion/recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`. `stdout_sha256=38747d92a5cab613d258a9f9a8fe4b12e8eb3b93d36c3bfe53f3c79debde6bc1` y `script_sha256=1f017f5f…7aab`, **idénticos** al recibo congelado |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; se omitieron las constantes porque el paquete no trae `constants.json` |

El verificador usa aritmética racional exacta. Comprueba la identidad geométrica de $g_\beta$, la monotonía en $\beta$, la identidad de muestreo sobre máscaras, la identidad unión/incidencias, la monotonía de colisiones, el argumento del centro y la identidad de segundo momento. También comprueba las cifras de §6 con cotas rigurosas de la serie de $\log$. Son calibraciones en casos diminutos y **no certifican** la afirmación asintótica, tal como reconoce §7 del informe.

## Hallazgos

1. [cosmetic] §3, «la cota aún tiende a cero con margen». Conviene explicitar que el exponente es $\approx5\delta P\log L/L=5P\sqrt{\log L}/L$ y el recuento $\le(\log2+o(1))\pi(P)+O(KP/L^5)$. El margen viene de $\sqrt{\log L}\to\infty$ y no de las constantes. Reparación: añadir esa línea (verificada arriba).
2. [cosmetic] §3, (2). Con Gallagher en su forma estándar el término es $\int|FF'|$ y no $2\int|FF'|$. La versión del informe es más débil pero válida. No hace falta cambiarla.
3. [cosmetic] §5. Podría decirse explícitamente que $D(x)$ es el número de clases libres con $q\le n/(2\ell)$ que contienen $x$ (los segmentos de una misma clase son disjuntos). La cota $g_\beta\le d$ se aplica con esa lectura.
4. [wording, menor] §1. La masa de referencia del «96,87 %» es $s_{\mathcal H}=\log2+o(1)$. El margen $0{,}0313\log2-0{,}021672\approx2{,}4\cdot10^{-5}$ absorbe el $o(1)$, así que la frase es correcta para $n$ grande. Basta con que el texto mantenga «para $n$ suficientemente grande».

No encuentro errores, contraejemplos ni lagunas que requieran reparación sustantiva.

## Veredicto final

**Sin objeción** al digest `468b7702125ecbc89c71180105a9715cf1d8543a4476ca6ca7aa088b583445c1`. Solo hay observaciones cosméticas. «Sin objeción» no significa «correcto»: es la opinión de un único revisor de la familia Anthropic. Hacen falta revisiones de otras familias sobre el mismo digest.

Separación pedida:
- **Auditoría del paquete:** integridad SHA-256 correcta y paquete inalterado.
- **Gate 0 (packet_gate):** PASS en `run` y `check --strict-warnings`; stdout y script idénticos al recibo congelado.
- **lean_gate:** no aplica. El paquete no contiene Lean para esta afirmación y `195-serial.log` se refiere a otros módulos. No sustituye a esta revisión.
- **Revisión entre familias:** esta es una revisión (Anthropic) sin objeción.
- **Problema original:** sigue abierto. B-74 es un resultado probabilístico sobre retener propuestas aleatorias, no una cota para $\epsilon_n$.

## Lo que no he comprobado

- Las estimaciones de tipo Mertens y $\pi(n)=o(n)$ las acepto como estándar, sin rehacer constantes explícitas.
- No he rehecho con constantes explícitas los $O(\cdot)$ de §2 y §5 (por ejemplo $C_c$). Solo he comprobado el orden de magnitud.
- No he formalizado nada en Lean.
- No he hecho búsqueda de antecedentes ni juzgo la novedad.
