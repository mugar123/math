# Revisión ciega R107 · B-107, reparto fraccionario para clases de primos

Revisor: Claude (Opus), familia Anthropic. Fecha: 2026-12-26. Tiempo: unos 35 minutos.

Digest revisado: SHA-256 de `SHA256SUMS` = `ac8b97e88adb3a89e9fbd1cda30be49bb15c8788f89780c6497482896750998d`, coincide con el encargo. `sha256sum -c SHA256SUMS` da OK en los 17 ficheros, antes y después de la revisión. No he modificado nada en `.jobs/revision_plancontinuo/`.

Entradas leídas: `.agents/skills/blind-review/SKILL.md`, `enunciado.txt`, `documentacion.txt`, `paquete/informe.md` (completo), `paquete/verificar.py`, `paquete/constants.json`, `paquete/gate0_receipt.json`, el certificado. Tras escribir el primer veredicto ojeé las cabeceras de los demás ficheros del manifiesto (`688.md`, `revision-2350.md`, que es una recomprobación de antecedentes y no una revisión de B-107, `688_estado.txt`, `688_map.tsv`, `fraccional-busqueda.txt`, `195-serial.log`). No he leído Kanvas, el chat ni otras revisiones.

Primer veredicto (fichero `primer_veredicto.md`, 2026-12-26T06:22:46Z, antes de ejecutar nada): modelo, fórmula de densidad, reserva, cota de log y transferencia discreta correctos en lectura. Pendiente de la comprobación independiente del certificado.

## 1. Enunciado

Lo que se afirma es: con $c_n=1/e+\xi_n/L$, $\xi_n$ acotada, y $F_n$ el valor del programa lineal fraccionario (máximo sobre distribuciones $\mu_p$, $p\in(n^{c_n},n]$, del mínimo sobre $m\in[1,n]$ de $\sum_p\mu_p(m\bmod p)$),
$$\liminf_n\,[L(F_n-1)+e\xi_n]\ \ge\ B-\log(1/\delta)>0{,}148821703710.$$
No es vacuo ($F_n$ está bien definido, el máximo existe por compacidad). Es un enunciado sobre la relajación fraccionaria, no sobre $\epsilon_n$: solo dice que ningún certificado dual de tipo «peso de posición» puede excluir coberturas con $c_n$ hasta $1/e+(0{,}1488-\varepsilon)/(eL)$. El informe lo dice explícitamente («no decide las preguntas originales»). Alcance correctamente acotado.

## 2. Modelo continuo y margen

- La extensión por fase uniforme da exactamente $dx/t$ (partición de $[0,1]$ en trozos de longitud $t$), luego el margen no decrece al bajar $\delta$, y el total de depósitos $\le\int_\delta^1(1+1/t)dt$ da margen $\le1-\delta$. Correcto.
- Las condiciones $0\le a\le k$, $0\le a+b\le k+d$ dan $0\le x_0(s)\le t(s)$ por linealidad en $s$. El conjunto retenido $\{j: a+jk<N,\ x_j(s)\le1\}$ es intersección de dos prefijos, luego prefijo; $j=0$ siempre está ($a\le k<N$ porque $d\ge1$). Omitir términos con $a+jk\ge N$ es lícito porque el modelo admite cualquier progresión finita no vacía contenida en $[0,1]$.
- Densidad: el término $j$ recorre $(x+vs)/N$ con $dt=(d/N)ds$; el empuje es uniforme de densidad $wd/(W|v|)$ en $[x,y]/N$, mitad tras el reflejo. Con $v<0$ se tiene $x+v\ge0$ (valor en $s=1$), y con $v>0$ el recorte $y=\min(N,x+v)$ es exacto. Extremos enteros, así que las celdas se cubren completas. Comprobado además por histograma numérico en 5 filas (incluidas $b<0$ y $d$ grande): coincide salvo error de discretización.
- Reserva: masa temporal $R/(NW)$, entrada $i$ con probabilidad $r_i/R$, mitad en cada celda reflejada, densidad $r_i/(2W)$. Correcto; $i<N/2$ con $N$ par evita autorreflejo. Aquí $\sum r_i=R$ exactamente (holgura entera 0).
- Cota de $\log 1920$: reducción a $u=1{,}875$ y diez veces $\log2$, serie de $\operatorname{artanh}$ truncada en grado 47 con resto $2z^{49}/(49(1-z^2))$: cota superior válida.

## 3. Certificado (recomprobación independiente)

`recomprobar.py` (en esta carpeta, salida en `recomprobar.out`) rehace todo con otro código: estructura de filas, masa temporal $\le W$, $\sum r_i\le R$, densidad sin el redondeo a $10^{-26}$ (Decimal de 80 cifras, acumulación por velocidad), $\ln(1920)$ con Decimal, y muestreo exacto (Fraction) de 15 000 progresiones para la condición de prefijo y la pertenencia a $[0,1]$.

- Densidad mínima 7,70890216873219161000826929… (celda 1502); la cota del verificador es menor en $3{,}7\cdot10^{-23}$.
- $\ln 1920=7{,}56008046502182723191662942\ldots$
- Margen $=0{,}14882170371036437809\ldots>0{,}148821703710$. El exceso sobre la cifra declarada es solo $3{,}6\cdot10^{-13}$, pero la comparación es exacta, así que es válido.
- Cifras del informe (malla 3840, corte 1/1920, 24684 filas, 130213 términos, $B$) coinciden con la ejecución. Comprobadas también: $0{,}149-0{,}148821\ldots<0{,}000179$ y $0{,}148821\ldots-0{,}14303>0{,}00579$.

## 4. Paso al problema discreto, con bordes

Revisado línea a línea; sin objeción.
- Primos pequeños $(n^{c_n},\delta n)$ uniformes: $1-(e\xi_n+\log(1/\delta))/L+O_\delta(L^{-2})$, uniforme en $\xi_n$ acotada; usa $\pi(x)=\mathrm{Li}(x)+O(x/\log^3x)$ (PNT de de la Vallée Poussin). Correcto.
- Asignación monótona: $\eta_n=O_\delta(1/L)$; $|z_j/n-x_j|\le1/n+j\eta_n$ con $j\le1/t\le1/\delta$. Por tanto $nE_n=O(n/L)=o(H)$ para $h$ fijo y el radio $H/n-E_n$ es positivo para $n$ grande.
- Desplazamiento $s\in[-H,H]$: cada término a distancia $\le H/n-E_n$ de $m/n$ da $|z_j-m|\le H$; como $h<\delta/4$, $2H<p$ y distintos $j$ dan $s$ distintos. Para $H<m\le n-H$ el intervalo está dentro de $(0,1)$, así que $D(I)\ge 2B r$ vale. Sumando: $\frac{LM}{1-\delta}\cdot\frac{2B(H-nE_n)}{2H+1}=B+o(1)$.
- Bordes ($m\le H$ o $m>n-H$, exactamente $2H$ enteros): con probabilidad $\rho=2hB/(1-\delta)$ cada primo grande elige uno de ellos, así que cada borde recibe $L\rho M/(2H)=B+o(1)$. El interior conserva $(1-\rho)(B+o(1))$. Con $h<\delta/4$ se tiene $\rho<0{,}003<1$. El liminf no depende de $h$, luego $h\downarrow0$ es lícito.
- Primos en $[\delta n,n]$ incluido $p=n$; la frontera $p=\delta n$ va al grupo grande. Sin huecos.
- Dualidad del último párrafo: $\sum_m\lambda_m\sum_p\mu_p(m)=\sum_p\sum_a\mu_p(a)\lambda(a+p\mathbb Z)\le\sum_p\max_a\lambda(a+p\mathbb Z)$. Correcto.

## 5. Controles

- `python3 -I verificar.py --self-test`: `VIOLATION: margen exigido > 1`, código 10. Control ordinario (también con `-O`): `CONTROL_OK`, código 0.
- `packet_gate.py run --script …/paquete/verificar.py --out receipt_revisor.json --timeout 10 --mem 2G`: PASS. stdout_sha256 `6e4b66ff…18b0` y script_sha256 `03861ad3…e970` coinciden con `gate0_receipt.json`.
- `packet_gate.py check --packet-dir …/paquete --strict-warnings`: `RESULT: PASS (0 error(s), 0 warning(s))`.
- Mutaciones propias (`mutaciones.py`, `mutaciones.out`): el verificador rechaza quitar una fila, $w+1$, reserva $+1$, fase fuera de rango, $L=1$ y pendiente nula. Acepta $w-1$ y reserva $-1$ en la celda mínima, lo cual es coherente porque bajan la densidad en $\lesssim10^{-14}$, por debajo del exceso de $3{,}6\cdot10^{-13}$.

## Hallazgos

1. [cosmetic] Autoprueba y fuzz: `--self-test` solo sube el objetivo a 1 y no planta un certificado defectuoso. La parte «borde» de `transfer_test` solo comprueba que $m$ está en su propia clase, lo que es casi vacuo. No afecta a la validez. Reparación: añadir al self-test mutaciones como las de `mutaciones.py`. Comprobado: las detecta.
2. [wording] Último párrafo: «ningún peso de posición … excluye una cobertura» vale solo para $n$ suficientemente grande (consecuencia del liminf). Reparación: añadir «para todo $n$ suficientemente grande». Comprobado: basta.
3. [wording] Las cifras 0,149 («objetivo») y 0,14303 («umbral») no tienen fuente en el paquete. He comprobado la aritmética de las diferencias, pero no su procedencia. Reparación: citarlas o retirarlas.

Ninguna grieta matemática: ni error, ni hueco, ni contraejemplo.

## Veredicto final

**Sin objeción** al enunciado acotado (cota inferior $>0{,}148821703710$ para el margen fraccionario, con la transferencia uniforme al problema discreto). Solo hay tres observaciones menores de redacción y de controles. «Sin objeción» no es «correcto».

Separación pedida:
- Auditoría del paquete: digest e integridad OK; cifras y certificado recomprobados de forma independiente.
- lean_gate: no aplica; no hay Lean en este paquete y no lo he ejecutado.
- Revisión entre familias: esta es una revisión de la familia Anthropic sobre el digest `ac8b97e8…998d`.
- Problema original: sin cambio. El resultado trata de la relajación fraccionaria y no decide (i) ni (ii).

## Lo que no he comprobado

- La reproducción de la búsqueda (SciPy/HiGHS, `genera.py`, `origen.py`, `precio.cpp`, `reserva.py`). No hace falta para la validez, porque el certificado se acepta solo por la comprobación exacta.
- Una simulación discreta para $n$ finito: la transferencia es asintótica y los $o(1)$ no son efectivos.
- La procedencia de 0,149 y 0,14303, y cualquier afirmación de optimalidad (el informe no la hace).
