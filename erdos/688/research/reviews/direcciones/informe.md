# Revisión ciega R82 · B-82 (direcciones)

Revisor: worker Orca task_683508b4a25a, familia Claude (Opus). Fecha: 2026-12-26.

## Primer veredicto (antes de leer nada fuera del paquete), escrito 2026-12-26T02:05:50Z

Tras leer paquete/informe.md completo y comprobar SHA256SUMS: no encuentro de momento ningún paso falso en los dos sentidos de la equivalencia T(b) ⇔ A(b) ni en la cota (1); quedan por revisar con detalle márgenes y redacción.

## Entradas leídas

Carpeta `/workspace/Erdos688/.jobs/revision_direcciones/`, solo los ficheros del manifiesto: `paquete/informe.md`, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt`, `proyecciones.md`, `688.md`, `revision-2350.md`, `688_estado.txt`, `688_map.tsv` (inicio), `195-serial.log` (inicio), y la guía `.agents/skills/blind-review/SKILL.md`. No he leído Kanvas, chat compartido, historial del ítem ni los ficheros enlazados fuera del paquete (`concentracion/ronda2/RESULTADOS.md`, `REVISION.md`, `sesgo/informe.md` de B-76). No he usado red.

## Integridad y control Gate 0

| Comprobación | Resultado |
|---|---|
| `sha256sum SHA256SUMS` | `5549840fbf807823ddff009f37731949e17e3b785e2a7424ad6354714221f77f`, coincide con el digest del encargo |
| `sha256sum -c SHA256SUMS` | los 10 ficheros OK |
| `python3 -I verificar.py` | `CONTROL_OK`, código 0 |
| `python3 -I -O verificar.py --self-test` | `VIOLATION: ('acarreo', 5, 1, -4, 1, 2, 1)`, código 10 (el fallo plantado se dispara también bajo `-O`, porque `exigir` no usa `assert`) |
| `packet_gate.py run --script <abs>/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`; `stdout_sha256 = b21c7479…66899a` y `script_sha256 = 68663c9b…dc4`, ambos idénticos al recibo congelado; 0,671 s |
| `packet_gate.py check --packet-dir <paquete> --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; constantes no suministradas (omitido) |

Mi recibo está en `recibo_revisor.json` de esta carpeta. No he modificado nada recibido.

## Enunciado (comprobado antes de la prueba)

* **T(b)** es un enunciado sobre la cola de multiplicidades de una sola banda de primos $[n^{0,89},n^{1-\eta}]$, para cada $\eta$ fijo, con $o(n)$ uniforme en las clases. No es el problema 688 ni la cota 9/25; es una hipótesis técnica de truncación en $n^{1-b}$. La masa total es $\Theta(n)$ por Mertens, así que T no es vacío ni trivial. La negación (existe $c>0$ y una sucesión con masa $\ge cn$ en la cola) es la que usan ambos sentidos.
* **A(b)** es un enunciado tipo Kakeya aritmético con progresiones largas ($J^u\le K\le J^v$), densidad relativa $\rho$ con huecos en posiciones arbitrarias, pasos distintos sin restricción de tamaño ni orígenes. La "densidad" es $|A\cap\{x_d+td:0\le t<K\}|\ge\rho K$; está bien definida.
* No vacuidad: (1) da A(β) y por tanto T(β) para todo β<1/α≈0,59697, de forma incondicional; la equivalencia es informativa para $b\in[1/\alpha,1)$. Observación del revisor: con el mismo razonamiento que (1), la conjetura de Kakeya aritmética (exponente $1-o(1)$ para progresiones de longitud $k(\epsilon)$ con pasos distintos) implicaría A(b), y por tanto T(b), para todo $b<1$. No veo ningún contraejemplo a A(b) para $b<1$ (la tabla de multiplicar y los intervalos dan $|A|\ge KJ^{1-o(1)}$).
* Cuantificadores: A fija $(u,v,\rho,\epsilon)$ y pide $J$ grande en función de ellos; T fija η. §1 usa A con $u=\eta/2$, $v=1$, ρ dependiente de la sucesión, todos fijos. §3 usa T en un único η=λ/4, fijo en función de $(u,\epsilon)$. Ambos usos son legítimos.

**Conclusión de la sección:** el enunciado es preciso, no vacío y se limita a lo que dice; no afirma nada sobre $\epsilon_n$.

## §1 · A(b) ⇒ T(b)

Comprobado línea a línea. $|H|\le(\sum D)/n^{1-b}=O(n^b)$. Quitar filas con proporción en H menor que $c'$ pequeña cuesta $\le c'O(n)$. Hay $O(\log n)$ bandas diádicas; la elegida tiene masa $\gg n/\log n$ y cada fila pesa $\le 2n/Q$, así que $J\gg Q/\log n$; $J\le 2Q$. Con $K=\lceil 2n/Q\rceil$ cada fila inicial tiene $\ge n/(2Q)-1$ términos, luego densidad $\ge c'/5$ en las $K$ posiciones. $K\ge 2n^\eta\ge J^{\eta/2}$ y $K\le 3n^{0,11}\le J$. Exponente: con $Q=n^\gamma$, $1-\gamma(1-b+\epsilon)$ es mínimo en $\gamma=1-\eta$ y $1-(1-\eta)(1-b+\epsilon)-b=\eta(1-b)-(1-\eta)\epsilon>0$ si $\epsilon<\eta(1-b)/2$. El logaritmo no afecta a una brecha polinómica.

**Conclusión:** correcto. Sin objeción.

## §2 · Lema (2): productos, promedio en θ, celdas

* **Cuenta de productos (3).** El grafo $z\to sz$ ($s$ primo en $[S,2S)$) es subgrafo del retículo de valuaciones; el corte por un nivel de una coordenada que varía da un emparejamiento (cada vértice tiene a lo sumo una arista con multiplicador $s_i$ en cada sentido); $a\log a+(N-a)\log(N-a)+a\le N\log N$ para $a\le N/2$ equivale a $H_2(x)\ge x$ en $[0,1/2]$, cierto. Con $E\ge J(\pi(2S)-\pi(S))\gg JS/\log S$, $N\le J+P$, $\log N\ll_v\log J$ y $S\ge J^{c}$ resulta $P\gg_v JS/\log^2J$. Correcto, y no usa altura de los pasos.
* **Aceptación.** Arcos de radio $1/(sK)<1/(2s)$ centrados en $a/s$, $a\ne0$, disjuntos; probabilidad $2(s-1)/(sK)\ge1/K$. Una representación por valor de producto garantiza pasos $h=sd$ distintos. Correcto.
* **Clases.** $\lfloor K/s\rfloor\ge 16L/\rho-1\ge 8L/\rho$; $\ge\rho s/4$ clases con densidad $\ge\rho/2$; bloque de $L$ términos con $\ge 3\rho L/8\ge\rho L/4$ marcas. Correcto.
* **Celdas.** Desviación $|te|\le (K-1)/(sK)<1/s$ respecto de la malla $\theta x_d+ra/s$, que es completa porque $s$ es primo y $1\le a<s$. Celda ensanchada: $1/S+2/s\le 4/s$, a lo sumo 5 nodos de la malla (el informe dice seis, más holgado). Diámetro de clase $\le2/s\le2/S$: cinco celdas. $\ge\rho S/24$ celdas iniciales por producto; celdas pesadas $<\rho S/48$; por doble cuenta una celda ligera conserva $\ge\rho G/48$ productos, con $|A_i|\le 240|A|/(\rho S)\ll_\rho|A|L/K$. Correcto.

**Conclusión:** (2) correcto con constantes que dependen de ρ y v. El argumento es circular (cíclico) en θ sin problemas de borde.

## §2 · Aplicación incondicional (1)

La reducción a la cota de Katz–Tao (en `proyecciones.md`) es correcta: $(a_h+uh,a_h+vh)$ tiene diferencia $(u-v)h$ inyectiva; $\pi_r$ es $(1+r)$ por un elemento de $A$ si $(p+q)\mid(u-v)$ para $r=p/q$, y se traslada para que los índices sean no negativos y $<k$. Szemerédi con $L=L(k,\rho/4)$ fijo da pasos $gh$ con $g\le L$, a lo sumo $L$ a uno. $|A|\gg(K/L)(j/L)^\beta\gg K(J/\log^2J)^\beta$. Correcto, condicionado al teorema externo. **No he verificado yo la fuente** (Katz–Tao, teorema 4.1, con pendientes racionales y el valor de α, raíz de $X^3-4X+2$); coincide con lo que recuerdo, y `verificar.py` comprueba que 0,596968<1/α.

## §3 · T(b) ⇒ A(b) (transferencia cíclica y acarreos)

* $\lambda<u/2$ garantiza $K/L\ge J^{u/2}$; (2) da $\gg J^{1-\lambda}/\log^2J\ge J^{1-2\lambda}$ pasos.
* Colisiones: $\le j+2j^2/p\le 3j$ pares; Cauchy da $\ge j/3$ imágenes, $\ge(p-1)/8$ no nulas.
* **Acarreo:** $f(x+th)-f(x)-tf(h)\equiv\lfloor\{X\}+t\{Y\}\rfloor\in[0,t]$, con $X=p\{\phi x\}$, $Y=p\{\phi h\}$. Así $f(x_0)+tf(h)\in f(A_0)-\{0,\dots,L-1\}$ para cada marca; los $L$ términos son distintos porque $L<p$ y $f(h)\ne0$. Correcto (lo he comprobado también con 20 000 casos aleatorios exactos, con φ racional arbitrario y pasos hasta $10^6$).
* Dilatación voraz: promedio $|\Sigma||M|/(p-1)\ge|M|/8$; $O(\log p)$ pasos. Correcto.
* Exponente: $|C|\ll J^{b-\epsilon+2\lambda}\log J$ y $p^b\ge J^{b-2b\lambda}$; basta $\epsilon>(2+2b)\lambda$, garantizado por $\lambda<\epsilon/5$.
* Levantamiento: $\eta=\lambda/4<0,025$ pone la banda dentro de $[p^{0,89},p^{1-\eta}]$; $m\le p^{\lambda/2}=o(L)$; un bloque de $m$ índices cruza el extremo como mucho una vez porque $(m-1)q<p$; uno de los dos trozos es una progresión real de paso $q$ con $\ge\rho m/16$ marcas en una única clase mod $q$ de $[1,p]$. Masa $\ge(\rho p/32)(\log\frac{1-\eta}{1-2\eta}+o(1))$; los puntos de grado $\le p^{1-b}$ aportan $\le p^{1-b}|H|=o(p)$. Las filas de relleno solo aumentan $D$. Contradicción con T(b) en η=λ/4.

**Conclusión:** correcto. Sin objeción.

## §4 · Corte y limitaciones

La cota $V^2\le R(n+4P^2)\sum w^2$ (Cauchy en residuos, Parseval por módulo, gran criba con separación $1/(4P^2)$) la he rehecho; $V=o(nR)$ equivale a $\theta>1-b$ con $\theta<1/2$. La cola cuesta $o(nR)$ por desigualdad triangular. Con (1) se obtiene $\theta>1-1/\alpha\approx0,40303$. Correcto como consecuencia; la referencia a B-76 no está en el paquete, pero el argumento es estándar y lo he comprobado sin ella.

## Controles finitos

Exactos (fracciones y enteros), deterministas, sin `assert`, con fallo plantado que se dispara. Comprueban: el lema de aristas en 1023 familias pequeñas (multiplicadores 2, 3 y 5, fuera de la condición $[S,2S)$, lo cual no afecta al lema), etiquetas y ventanas, acarreos y probabilidad de colisión con integración exacta en mallas (la malla $k=p\,\mathrm{mcm}(d,e)$ contiene todos los saltos, así que el muestreo en extremos izquierdos es exacto), el levantamiento con retorno, y márgenes numéricos de ejemplo. No comprueban (2) de extremo a extremo, ni la dilatación voraz, ni las desigualdades de exponentes en general (solo en valores muestrales; yo las he comprobado algebraicamente). Mi script independiente `control_revisor.py` (en esta carpeta) añade el lema de aristas con primos en $[S,2S)$ y pasos de hasta $10^9$, el acarreo con φ racional arbitrario, etiquetas con desviaciones aleatorias y la dilatación voraz para primos 53–397: `CONTROL_REVISOR_OK`, código 0; `--self-test` bajo `-O` da `VIOLATION ('etiquetas', 9, 11)`, código 10.

## Hallazgos

1. [wording] Resultado, «el umbral exacto 0,359 equivale a A(0,641)»: lo que se prueba es T(0,641) ⇔ A(0,641), donde T es la truncación en $n^{0,359}$ en una banda $[n^{0,89},n^{1-\eta}]$. No hay equivalencia con el corte 9/25 ni con una cota sobre $\epsilon_n$; §4 da solo una implicación (T(0,641) ⇒ equidistribución de la banda alta con $\theta>0,359$). Reparación: escribir «T(0,641), truncación en $n^{0,359}$, equivale a A(0,641)». (comprobado: sí, la frase reparada es exactamente lo probado).
2. [wording] «Para las filas primas del encargo esto recupera el exponente de localización»: no se define en el paquete qué exponente es, así que no es verificable aquí. Reparación: citar el enunciado concreto o suprimir la frase.
3. [cosmetic] Enlaces relativos a `concentracion/ronda2/RESULTADOS.md`, `REVISION.md` y `sesgo/informe.md` (B-76) fuera del paquete. La sustancia de los dos primeros parece estar en `proyecciones.md`; la de B-76 la he reconstruido. Conviene incluirlos o citarlos por digest.
4. [cosmetic] §2: «a lo sumo seis etiquetas» puede ser cinco; no afecta. «$|V|\le J(1+2S)$» puede ser $J(1+S)$; no afecta.
5. [cosmetic] `verificar.py`: `producto()` imprime el literal «1023 familias» sin contarlas (aunque coincide con el rango del bucle); el bucle de colisiones recorre `combinations(range(1,10),4)` y repite las mismas parejas muchas veces; la comprobación `m % k == 0` es decorativa. No son teatro, pero sobran.
6. [gap menor, cerrado por el revisor] §1 dice «$J^{\eta/2}\le K\le J$ para $n$ grande» sin detallar; lo he comprobado ($K\ge2n^\eta\ge(2n)^{\eta/2}\ge J^{\eta/2}$, $K\le3n^{0,11}\le n^{0,89}/\log n\le J$).

No encuentro errores, contraejemplos ni huecos sustantivos.

## Veredicto final

**Sin objeción matemática** a la equivalencia T(b) ⇔ A(b) para cada $0<b<1$ ni a la cota incondicional (1) condicionada al teorema de Katz–Tao; **objeciones de redacción** 1 y 2, que deben corregirse antes de citar el resultado. «Sin objeción» no significa «correcto».

Separación de niveles:
* Auditoría del proyecto: digest y manifiesto coinciden; paquete inalterado.
* lean_gate: no aplica; no hay enunciado Lean de este resultado y no he ejecutado lean_gate. Nada de B-82 está verificado en Lean.
* Revisión entre familias: esta es una revisión de la familia Claude sobre el digest `5549840f…f77f`; requiere convergencia con otra familia sobre el mismo digest.
* Problema original: Erdős 688 sigue abierto; B-82 no lo afecta directamente.

## Qué no he comprobado

* Las fuentes externas (Katz–Tao def. 3.1 y teor. 4.1, Tao 2511.15135, Green–Ruzsa): sin red, me baso en `proyecciones.md` y en memoria.
* Los ficheros enlazados fuera del paquete.
* Constantes explícitas de Szemerédi y la dependencia exacta de los $\ll$ en ρ (solo su finitud).
* La afirmación del «exponente de localización» (hallazgo 2).
* Cualquier verificación Lean.

Tiempo empleado: unos 40 minutos.
