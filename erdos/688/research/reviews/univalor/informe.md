# Revisión ciega R80 · B-80 «Una propuesta de residuo por primo, con correcciones sucesivas»

Revisor: trabajador Orca `task_d3483df38416`, familia Claude (Opus). Fecha: 2026-12-26, de 01:55 a 02:05 UTC aproximadamente. Duración: unos 25 minutos.

**Digest revisado:** `SHA256SUMS` = `d80e073ac39f2957c5b37eeb8d3c9009a16ca7dc5899a6bd8cd0b20e0051a178` (lo comprobé con `sha256sum`; `sha256sum -c SHA256SUMS` da OK en los 9 ficheros).
- `paquete/informe.md` 5160e120…eb9a · `paquete/verificar.py` 8a599334…d13f · `paquete/gate0_receipt.json` 90f26fd2…29f7 · `enunciado.txt` a01b12e1…0fb3.

**Lo que leí:** la skill blind-review, `enunciado.txt`, `paquete/informe.md` completo, `paquete/verificar.py` y `paquete/gate0_receipt.json`. No leí `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` ni `revision-2350.md`; este último parece otra revisión y no lo leí para mantener la independencia. Tampoco leí Kanvas, el chat ni otras partes de la investigación.

## Primer veredicto (2026-12-26T01:59Z, tras leer el enunciado, el informe y el verificador y antes de consultar cualquier otro material)

El enunciado del paquete es una condición necesaria. Dice que una asignación de la franja $n^{9/25}<p\le n$ que cubre o casi cubre $[1,n]$ deja la parte baja predecible con un solo intento por primo, salvo una masa pequeña, usando un consejo sublineal por bloques. De ahí deduce una cota exponencial para construcciones aleatorias con incertidumbre constante. No dice nada directamente sobre $\epsilon_n$ ni resuelve 688(i)/(ii), y el informe lo declara así. Recorrí la prueba paso a paso y no encontré errores. **Sin objeciones de fondo**; solo hay observaciones de redacción y de alcance.

## Controles de ejecución

| Control | Resultado |
|---|---|
| `sha256sum -c SHA256SUMS` y digest del manifiesto | OK. El digest coincide con el encargo. |
| `python3 -I verificar.py --self-test` | La violación plantada se activa: `VIOLATION: una predicción errada exige corregir la clase antes de seguir`, con salida 10. Es lo esperado, porque el test plantado lee la propuesta en vez de la corrección. |
| `python3 -O -I verificar.py` | Termina con salida 0 y la misma salida estándar. `need` no depende de `assert`. |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`. `stdout_sha256` = `008d7307…e3f7` y `script_sha256` = `8a599334…d13f`, **idénticos** al recibo congelado. |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. No se suministró `constants.json`, así que esa comprobación se omitió. |
| Constantes, recalculadas por mí con mpmath a 40 dígitos (`constantes_revisor.py`) | $a=0{,}328504067$, $S-1=0{,}021651248$. El límite de la fila 1 es $0{,}0218908522$, y con $d_0=10^{-8}$, $\tau=10^{-19}$ sale $0{,}0218908525<0{,}02189086$. La fila 2 da $0{,}0232867026$ con $\tau\to0$ y $0{,}0232867201$ con $\tau=10^{-10}$, ambos $<0{,}023287$. Las fracciones de acierto son $93{,}3362\,\%$ y $92{,}9112\,\%$, y $\log(e/2)=0{,}30685$. Todo coincide con el informe. |
| Prueba aleatoria independiente de (5) y (6) con muestra completa $M=n$ (`azar_revisor.py`) | 300 asignaciones aleatorias con $n\in[60,250]$ y conjuntos $A$ y $F$ aleatorios: 7442 desigualdades comprobadas en aritmética exacta y 0 violaciones. |

La aceptación del paquete (gate 0) es una cosa y la validez matemática es otra. Los dos PASS de arriba solo certifican la ejecución, el hash y el lint.

## Enunciado (se comprueba antes que la prueba)

- `enunciado.txt` define $\epsilon_n$ mediante coberturas de $[1,n]$ por clases $a_p \bmod p$ con $n^{\epsilon}<p\le n$. Una fila $h=0$ con $c=9/25$ equivale a `Erdos688Prop n (9/25)`. El paquete no afirma que tales coberturas existan ni que no existan, así que **no decide** `parts.i` ni `parts.ii`. Lo dice explícitamente: «Estas conclusiones son condiciones necesarias. Se sigue sin saber si existen coberturas». El alcance está bien declarado.
- **Vacuidad:** las filas podrían ser vacuas si no hay coberturas con $c=9/25$, porque $9/25<1/e$ y el conteo no las excluye. Eso no es un defecto, ya que el resultado es condicional por diseño. La consecuencia probabilística (1) no es vacua: se aplica a cualquier construcción aleatoria con incertidumbre constante.
- **Definición de predicción:** la regla está fija para cada $n$. Recibe un mensaje que puede depender de toda la asignación y conoce las respuestas correctas de los primos bajos anteriores. Propone un residuo por primo y solo después recibe $a_p$. Esto es coherente con la lectura descrita en el §6 y con el control `lectura de las etapas`/`pertenencia en orden` del verificador.

## Revisión por secciones

**§1 Información del lector.** Comprobé las masas: la baja es $\log((1/2)/(9/25))=\log(25/18)$ y la total es $\log(25/9)$. Los porcentajes salen de dividir la masa de fallos entre $a$ y los recalculé. «Bits acumulados» significa el prefijo leído hasta el final del bloque, y es justo lo que necesita el §8. Sin objeción.

**§2 Recorte, (2).** Tenemos $h_0\le z+\sum_{q>n^{1-5\tau}}(1/q+1/n)$ con $\pi(n)=o(n)$, de modo que $h_0\le z+\log\frac1{1-5\tau}+o(1)$. La redundancia anterior al recorte es $\sum(n/p+1)-(n-h)$, lo que da $w\le S-1+z+o(1)$, y retirar una clase no aumenta la redundancia. Es correcto.

**§3 Muestras y (3).** Comprobé lo siguiente:
- $C\subseteq\{D>0\}$ porque toda posición fuera de $H$ está cubierta por alguna clase conservada que no es de $A$.
- Dos puntos de $R(p,d)\cap C$ no pueden compartir segmento. Si el paso es $q\ne p$, la diferencia es $kq$ con $k<2\ell<p$. Si el paso es $p$, el segmento está en la clase $a_p\ne d$. Lo verifiqué también para $p\in B$.
- Chernoff inferior: $\exp(-t^2/2\mu)$ con $t=M/(pL)$ y $\mu\le2M/p$ da $\exp(-M/(4pL^2))$, y $M/p\ge\lfloor n^\tau\rfloor/2$.
- Número de segmentos: $\le$ incidencias$/\ell\le3n/\ell$. La cota de cola $(e\mu'/k)^k$ es correcta.
- En la segunda línea, el número de segmentos que contienen $x$ es exactamente $D(x)$, porque los segmentos de una clase la particionan. El condicionamiento cuesta un factor $1/P(G)\le1+1/L$ porque $P(G^c)=o(1/L)$.

Es correcto, y vale para cada etapa sin exigir independencia entre etapas.

**§4 Puntuación y (5).** $W_p\setminus C\subseteq H\cup\bigcup_{q\in A,q\ge p}R(q,a_q)$. El término $q=p$ es disjunto de $R(p,d)$ y el CRT da $n/(pq)+1$. El error es $\le\pi(\sqrt n)/\sqrt n$. Después de sustituir (3), la masa restante $\sum_{q\in A,q>p}1/q$ queda absorbida por $\widehat s_A-\sum_{q<p}1/q\ge\sum_{q>p}1/q+[p\in A]/p$. Funciona igual para $p\notin A$. Es correcto, y el lector solo necesita la pertenencia de los primos anteriores.

**§5 Coste conjunto, (6).** El primer término es $\ge r-w_A-|F|/n$. El segundo usa que las primeras retiradas son disjuntas, quedan dentro de $U_P$ y cumplen la segunda línea de (3). La identidad clave es $w_A+\frac1n\sum_{x\in U}D(x)\le w$: para $x\in U$ se tiene $(k(x)-1)_+=(k_A(x)-1)+D(x)$, y las demás posiciones aportan $\ge0$. Así no se cobra dos veces. El tercer término se acota por $\frac12(r^2+\sum_F p^{-2})+r(s_A-r)$ más el redondeo $r/L$. Es correcto. Con el redondeo, el factor $(1+1/L)\sum D/n$ cuesta $O(1/L)$ porque $\sum D/n\le1{,}1$.

**§6 Etapas, lectura y falsos.**
- Por telescopado sobre $L$ etapas con $s_{A_1}<0{,}34$, alguna etapa pierde $\le0{,}34/L$. Con $F=A_{j+1}$, cada $T\le d_0$ da $d_0r\ge$ (6), de donde $(1-d_0)r-r^2/2\le w+O(1/L)$. La función es creciente con derivada $\ge0{,}56$ en $[0,0{,}34]$, lo que da (7) y $s_{A_{L+1}}\le r$.
- **Lectura:** para cada etapa, el lector conoce la pertenencia de los anteriores y sus residuos verdaderos y calcula $T_{p,j}(\cdot)$ en todas las etapas. Propone el argmax de $\max_j$ y, una vez recibida la corrección, actualiza la pertenencia. No usa índices futuros. Es correcto.
- **Fallos:** hay dos casos. (i) Si $p\in A_{L+1}$, cuenta dentro de $R$. (ii) Si $p$ salió en la etapa $j$, entonces $T_{p,j}(a_p)>d_0$, y como $b_p$ maximiza, $\max_{j'}T_{p,j'}(b_p)\ge T_{p,j}(a_p)>d_0$. Por (5), que vale en toda etapa, incluso si $p\notin A_{j'}$, se obtiene $pN_p(H,b_p)/n\ge d_0-O(1/L)$. Comprobé (8): $\mathbb E D_*(D_*-1)\le t^2+\pi(\sqrt n)^2/n$, y $\mathbb E1_HD_*^2\le y+\mathbb E D_*(D_*-1)$. Para (9), en un límite parcial se tiene $t(u^2-b)\le bu$, y $bu/(u^2-b)$ es decreciente para $u>\sqrt b$ (su derivada es $-b(u^2+b)/(u^2-b)^2$). Es correcto.
- **Bits:** cada etapa usa $\le100M/\ell\le200Pn^{-3\tau}$ segmentos por bloque, con $O(L)$ bits por segmento. Sumando la serie geométrica sobre los bloques y multiplicando por $L$ etapas sale $O(PL^2n^{-3\tau})$. Añadiendo $L$ masas de $O(\log L)$ bits y los contadores, el total es $O(Pn^{-2\tau})$, porque $P\ge n^{c}/2$. Es correcto.

**§7 Constantes.** Para la fila 1 el orden de los límites es $d_0\to0$ y después $\tau\to0$. Para la fila 2, $d_0=3/100$ y $b\to1/50000$. Lo recalculé de forma independiente (tabla de controles). El verificador usa cotas racionales de $\log$ con el sentido conservador correcto: cota inferior de $a$ y cotas superiores de $S$ y $b$. También comprueba $f(\text{cap}-t)>w_0$ con $\text{cap}-t<1-d$, lo que equivale a $R+t<\text{cap}$. Es correcto.

**Umbral.** Con $c_n\to1/e$ se obtiene $w_0=0$, luego $R=0$, y el segundo término de (10) tiende a 0 cuando $\tau\to0$. Además $s_{A_1}\to\log(e/2)\approx0{,}307<0{,}34$, y Mertens es uniforme porque los exponentes están separados de 0. Esto vale tanto si $c_n$ se acerca a $1/e$ por arriba como por abajo. Es correcto.

**§8 Probabilidad.**
- Fijado el prefijo, la propuesta en el bloque $P$ es una función de la historia baja, así que es previsible respecto de la filtración natural de las elecciones bajas. Esto funciona aunque haya aleatoriedad oculta: $\mathbb E[I_p\mid\mathcal F_{p-}]=P(a_p=g\mid\mathcal F_{p-})\le\alpha$.
- Azuma con $\sum1/p^2\ll1/(P\log n)$ da $\exp(-\Omega(\xi^2P/\log n))$. La unión sobre $\exp(O(Pn^{-\lambda}))$ prefijos funciona porque $n^{-\lambda}\log n\to0$. La unión sobre $O(\log n)$ bloques queda dominada por el primero, con $P\ge n^c/2$.
- El suceso bueno depende solo de las elecciones bajas, por lo que la elección libre posterior de las clases altas no afecta a la conclusión. Es correcto.
- El margen de la fila 2 es pequeño pero positivo: hace falta $s_{A_1}>0{,}023287/0{,}0709=0{,}32845$, y $a=0{,}32850$. Después hay que tomar $Cξ<10^{-4}s_{A_1}$.

## Hallazgos

1. **[wording]** §3: la frase «$B$ el resto de los primos **recortados**» puede leerse como «los retirados». Debería decir «los primos **conservados** tras el recorte ($q\le n^{1-5\tau}$) que no están en $A$». Es lo que exigen $C\subseteq\{D>0\}$ y la longitud $\ge\ell$ de los segmentos. Reparación: cambiar esa palabra. (Comprobado: con esa lectura todo el §3 y el §5 cierran.)
2. **[wording/alcance]** Las constantes son puramente asintóticas: $\lambda=2\tau$ vale $2\cdot10^{-19}$ en la fila 1 y $2\cdot10^{-10}$ en la fila 2, de modo que el $n_0$ implícito es astronómico ($n^{\tau}\gg L^2$ exige $\log n\gtrsim10^{20}$). El informe lo reconoce («sin estimar el tamaño inicial de $n$», «$\lambda$ pueden ser muy pequeños»), así que no hace falta reparación. Conviene que ningún resumen hable de una cota efectiva.
3. **[cosmetic]** §3 «Condicionar … factor $1+1/L$»: hace falta $P(G^c)\le1/(L+1)$, y $o(1/L)$ lo da para $n$ grande. Podría explicitarse.
4. **[cosmetic, verificador]** `verificar.py` toma la muestra completa ($M=n$, $Z$ igual a toda la cobertura de $B$). Por eso **no** comprueba el lema de muestreo (3) ni el coste en bits. El control `falso detectado` usa un redondeo más holgado que (5) (suma sobre todos los primos de `lo`). El docstring y el §8 del informe ya dicen que el programa no comprueba lo asintótico, así que no hay sobreafirmación.

No encontré errores, contraejemplos ni huecos que afecten a las conclusiones.

## Veredicto final

**Sin objeciones** sobre el digest `d80e073ac39f2957c5b37eeb8d3c9009a16ca7dc5899a6bd8cd0b20e0051a178`, salvo las observaciones de redacción 1 a 4. Por separado:
- **Auditoría del paquete:** los hashes coinciden.
- **Gate 0:** PASS al reejecutar y PASS en `check --strict-warnings`, con `stdout_sha256` idéntico al recibo congelado.
- **lean_gate:** no aplica; no hay Lean en el paquete y no lo ejecuté.
- **Revisión entre familias:** esta revisión es de la familia Claude y debe combinarse con al menos otra familia sobre el mismo digest.
- **Problema original:** Erdős 688 sigue abierto. El resultado es una condición necesaria condicional, no un avance sobre el valor de $\epsilon_n$.

«Sin objeción» no equivale a «correcto».

## Lo que no comprobé

- Las constantes implícitas de Mertens y de $\pi(x)\ll x/\log x$ en forma explícita. Solo usé sus versiones asintóticas estándar.
- Un umbral $n_0$ efectivo.
- Una simulación del lema de muestreo (3) con $M<n$. Solo lo verifiqué a mano.
- Novedad y trabajos previos, porque no leí `688.md` por la consigna de independencia.
- Una formalización en Lean, que no existe en el paquete.
- Los ficheros del manifiesto que no leí: `688_estado.txt`, `688_map.tsv`, `195-serial.log` y `revision-2350.md`.

Artefactos del revisor en esta carpeta: `recibo_revisor.json` (packet_gate run), `constantes_revisor.py` y `azar_revisor.py`.
