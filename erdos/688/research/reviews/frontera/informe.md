# Revisión ciega independiente · R88 · B-88 «Precio de las predicciones en particiones»

Revisor: Claude Opus (familia Anthropic), trabajador Orca task_642e28b01bf8. Fecha: 2026-12-26. Tiempo: unos 40 minutos.

**Digest revisado:** SHA256SUMS con SHA-256 `b60d03431d46c16e85c6579bf4ce5220b30070cbcd5716486d574a82c18f8c3e` (coincide con el encargo). `sha256sum -c SHA256SUMS`: 10/10 OK, incluidos `paquete/informe.md` (b1b0b480…00ac), `paquete/verificar.py` (88edce4e…0ba4), `paquete/gate0_receipt.json` y `orden.md` (31863ac1…c6).

**Material leído:** la skill blind-review; `orden.md` (B-85/OR, definición de la partida, lema (7) y alcance); `paquete/informe.md` completo; `paquete/verificar.py`; `paquete/gate0_receipt.json`; `enunciado.txt`. Después del veredicto inicial ojeé `688_map.tsv`, `688_estado.txt`, `195-serial.log`, `688.md` y `revision-2350.md`, todos ellos del manifiesto. Solo los usé para ver que OR figura como dependencia «reviewed». No leí ningún otro texto de investigación, nada de Kanvas ni ningún chat.

**Veredicto inicial** (escrito en `veredicto_inicial.md` a las 2026-12-26T02:34Z, antes de leer los ficheros auxiliares): ninguna objeción matemática provisional a (1), a (2) ni a la frontera, a falta de las comprobaciones de detalle.

## 0. Separación de planos

| Plano | Estado |
|---|---|
| Auditoría del paquete | Los hashes coinciden y no se ha modificado nada de lo recibido. |
| Controles finitos (Gate 0) | Todos PASS (§6). Son pruebas finitas del cálculo y no certifican nada asintótico. |
| lean_gate | No procede: el paquete no contiene Lean y no ejecuté lean_gate. Nada de esto está verificado en Lean. |
| Revisión entre familias | Esta revisión es de la familia Anthropic. Resultado: **ninguna objeción matemática**, con observaciones de redacción. |
| Problema original (Erdős 688) | B-88 no afirma nada sobre $\epsilon_n$ y no mejora la cota $\limsup\epsilon_n\le1/e$. Es un resultado de predictibilidad condicionado a la cobertura. Su alcance está declarado correctamente. |

## 1. Enunciado y definición de la partida

Comparé la partida con orden.md §1–§2. Se anuncian las etiquetas en un orden adaptativo, la respuesta es adaptativa y se elige después de ver la propuesta, hay una única propuesta por turno y el lector no recibe información lateral. B-88 conserva exactamente el juego de OR: las hipótesis (2) sobre $r_p,m_p$ y $0<\delta\le1/2$ racional. Solo cambia la regla.

- (1) no es vacía. Para $j=1,2,3$ da $3W+h$, $2W+2h$ y $(5W+11h)/3$, cuentas que comprobé.
- (2) es una cota superior de la masa recíproca de los errores, válida en toda trayectoria. No presupone que exista una cobertura. El caso «bajo cobertura» es condicional y así lo dice el texto.
- La conclusión para $9/25$ tampoco afirma que exista una cobertura en $9/25$.
- La afirmación «para $c>1/e$ la cobertura es imposible por recuento» es correcta: $\sum 1/p\to\log(1/c)<1$.

**Conclusión de la sección:** el enunciado es coherente con la partida original y no se presenta como más de lo que es.

## 2. Regla y prueba finita de (1): equilibrio del potencial

**Identidades locales.** Tomo $a=\min(k,j)$.
- Para $k<j$: $w_j(k+1)-w_j(k)=2^k[(j+1-k)2-(j+2-k)]=(j-k)2^k=d_j(k)$, y $2w_j(k)-w_j(k+1)=2^{k+1}=2v_j(k)$.
- Para $k\ge j$: $d_j=0$ y $w_j=2^{j+1}=2v_j$.
- $w_j$ es creciente en $a$, porque el cociente $2(j+1-a)/(j+2-a)\ge1$ cuando $a\le j$. Por tanto $\max w_j=2^{j+1}$, y además $w_j\le (j+2)2^{\min(k,J)}$ cuando $j\le J$.

Todo es correcto. El verificador lo comprueba para $j\le64$, $k<100$.

**Descenso de $[w_j]_X$.** En un fallo, $A=V\cap\widehat R$ y $B_*=V\cap R_p$ son disjuntos porque son celdas distintas de una misma partición. $B_*$ sale de $V$ y $A$ sube un nivel. El descenso es $[w_j]_{B_*}-[d_j]_A=2[v_j]_{B_*}+[d_j]_{B_*}-[d_j]_A$, exactamente lo que dice el texto. En un acierto el descenso es $[w_j]_{R_p}\le (j+2)[v_J]_{R_p}$. El potencial empieza en $(j+2)n$ y termina en $\le2^{j+1}h$.

**Pesos y signos.**
- Los factores de $F_T$ están en $[1-\delta,1+\delta]$ porque $[v_J]_{A\cap T}\le 2^J|A\cap T|\le 2^Jm_{q(T)}$. Esto usa (2) con los papeles de $p$ y $q$ intercambiados, lo que es legítimo porque (2) se cuantifica sobre todas las etiquetas. Es un detalle implícito en el texto.
- Los factores de $G_j$ están en el mismo intervalo porque $0\le d_j\le2^j$ y $|A|,|B_*|\le r$.
- El cambio total de pesos tras el borrado es $\delta(L(\widehat R)-L(R_p))\le0$. Lo verifiqué término a término: el signo $+$ de $F$ con $A$ y el signo $-$ con $B_*$ corresponden al primer sumando de $L$, y los signos opuestos de $G$ al segundo.
- La suma inicial es $\le n^2\cdot n^{-2}+J\cdot J^{-1}=2$ (hay a lo sumo $n^2$ celdas). Por tanto el cociente entre el peso final y el inicial es $\le 2n^2$ para $F_T$ y $\le 2J\le2n^2$ para $G_j$, y $C=\log(2n^2)$ basta.

**Lema (7) de OR.** Lo comprobé desde cero. $\log(1+u)\ge u-u^2$ para $|u|\le1/2$. Además $z_i^2\le(a_i+b_i)/m$ también para reales con $0\le a_i,b_i\le m$. Si $Z>0$, de $\delta Z-\delta^2(2t+Z)\le mC$ se sigue $Z\le B(m,t)$. Admite masas reales, como afirma B-88.

**(3).** Tomo $a_i=[v_J]_{A_i\cap T}/2^J\le|A_i\cap T|\le m_q$ y $b_i=[v_J]_{B_i\cap T}/2^J$. Como los $B_i$ son disjuntos, $\sum b_i\le|T|\le r_q$. El cambio real de $[v_J]_T$ en un turno es $\le [v_J]_{A\cap T}-[v_J]_{B_*\cap T}$, porque subir un nivel a lo sumo duplica el peso. En un acierto el cambio es $\le0$, que coincide con el exponente nulo. Como $[v_J]_T=|T|$ al inicio, (3) es correcta.

**(4).** El signo es el de $G$ en OR: $z_i=(b_i-a_i)/m$ con $b_i=[d_j]_{B_*}/2^j\le|B_*|$, $\sum b_i\le n$ y $m=r$. Es correcta.

**Suma.** $(j+2)n-2^{j+1}h\le 2E+(j+2)(S-E)+\mathcal E_j$. Al despejar y usar $S-n=W-h$ resulta exactamente (1). El coeficiente $(j+2)2^J$ de $\sum_qB(m_q,r_q)$ cubre tanto los fallos (coeficiente 2) como los aciertos (coeficiente $j+2$).

**Conclusión de la sección:** (1) es correcta. El equilibrio del potencial y la conservación de los signos están bien. No encuentro ninguna grieta.

## 3. Primos y uniformidad: (2)

- Con $L=\lceil\log_2n\rceil$, $\delta=1/L$ y $J=\lfloor(\log_2L)/2\rfloor$ se tiene $2^J\le\sqrt L$.
- $B(r,n)+\sum_qB(m_q,r_q)=O(L^2n^{1-c}+L^2n/L^5+n/L)=O(n/L)$, con los parámetros de OR §6: $m_q=\lceil n/(p_0q)\rceil$, válido por coprimalidad, $\sum r_q=O(n)$ y $\#\text{celdas}\le n^2$.
- Entonces $\mathcal E_j/(jn)\le(2^j/j+3\cdot2^J)O(1/L)=O(2^J/L)$. Es incluso mejor que el $O(2^J\log L/L)$ que declara el texto.
- El recorte cuesta $O(\log L/L)$ en masa y en $h'$.
- Pasar de $W'$ a $W$ es correcto porque los coeficientes $(j+2)/j$ y $(2^{j+1}-j-2)/j$ son no negativos y $W'\le W$.
- El coste $(2^{j+1}/j)\cdot O(\log L/L)\le O(\sqrt L\log L/L)$ es uniforme en $j\le J$.
- El redondeo $|R_p|\ge n/p-1$ cuesta $\pi(n)/n=O(1/L)$.
- El álgebra $\frac{j+2}{j}u+\frac{2^{j+1}-j-2}{j}z=s-1+\frac2j(s-1+2^jz)$ con $u=s-1+z$ es correcta.
- Extensión a todo $j$: $2^x/x$ es creciente para $x\ge2$, así que el término con $J$ supera al de $i>J$ en a lo sumo $2(s-1)_+/J$. El error total queda $O(1/J)=O(1/\log\log n)$, que sigue siendo $o(1)$ y es uniforme si $c$ está separado de cero.
- Consecuencias:
  - Con $z\to0$ el ínfimo tiende a $s-1$, así que la masa de aciertos es $\ge1-o(1)$.
  - Bajo cobertura la fracción acertada es $\ge1/\log(1/c)-o(1)$.
  - En $9/25$: $\log(25/9)=2\,\mathrm{artanh}(8/17)=1{,}021651\ldots<1{,}021652$, de modo que $1/1{,}021652>0{,}97880$. Lo comprobé a mano y el verificador lo hace con racionales exactos y la cola geométrica correcta.
- Comprobación de coherencia: en una malla de 40 000 puntos $(z,u)$ la envolvente queda siempre por debajo de la cota de OR, $2u+z\log_2(1/z)$. No hay contradicción con B-85.

**Conclusión de la sección:** (2) es correcta, con un error $O(1/\log\log n)$. Las dependencias del caso de primos son OR §4 (7), que he verificado aquí, OR §6 (parámetros y recorte, verificados aquí) y Mertens/Chebyshev, que son clásicos.

## 4. Construcción de optimalidad

- **Bloques $P_b$.** En cada capa el adversario elige la celda distinguida distinta de la propuesta. Si la propuesta es un singlete, cualquiera de las dos sirve. Así falla siempre, cada capa cuesta $n_{\text{bloque}}/2$ y, por la independencia de coordenadas, queda sin cubrir una fracción $2^{-b}$ cualquiera que sea el historial. Por tanto $u_b/z_b=1+(b-2)2^{b-1}=t_b$ y $t_{b+1}-t_b=b2^{b-1}$. El verificador lo comprueba por enumeración para $N,b\le3$.
- **Rectas.** $\mathrm{term}_j(z,u)=((j+2)u+(2^{j+1}-j-2)z)/j$ es lineal y homogénea. Vale $s_j=j/2$ en $P_j$ y en $P_{j+1}$, y $0$ en $Q$. Las pendientes en $\rho=u/z$ decrecen con $j$ y las rectas $j-1$ y $j$ se cortan en $t_j$. Por tanto el ínfimo se alcanza en el $j$ con $t_j\le\rho\le t_{j+1}$, y una mezcla de $P_j$, $P_{j+1}$ y $Q$ da un error exactamente igual a $\mathrm{term}_j$.
- **Fórmulas de la mezcla.** Comprobé $z$, $u$, $s$ y $T=\frac2j(s-1+2^jz)$, junto con la identidad $\mathrm{term}_j=s-1+T$.
- **Caso $T>1$.** $\lambda/T=(1-z)/(T-z)\le1$, así que la redundancia es $\le u$. La mezcla de $P_0$ y $P_m$ con peso $(1-z)/(1-2^{-m})\le1$ para $m$ grande hace crecer la masa sin cota. Interpolando se alcanza $s$ con todos los turnos fallidos, es decir, error igual a $s$, que es el mínimo.
- **Caso $z=0$.** Una capa $Q$ y $\lfloor2N(s-1)\rfloor$ etiquetas binarias dan un error de $s-1+O(1/N)$ con cobertura completa. Coincide con el ínfimo en $z=0$, que es $s-1$.
- **Parámetros.** $n=DN^2(2N)^d$. Las celdas binarias tienen tamaño $n/(2DN)\le n/N$. Las intersecciones entre capas distintas miden $n/(4DN^2)\le n/N^2$. Las capas iguales con índices distintos son disjuntas. Las celdas $Q$ miden $n/(DN)$. Hay a lo sumo $DdN\le n$ etiquetas y menos de $n$ celdas por partición.
- **Error auxiliar.** Con $N=t^2$ y $\delta=1/t$: $\mathcal E_j/(jn)=O(2^J\log t/t)=O(\log t/\sqrt t)$. Es correcto.
- El adversario actúa después de la propuesta, de modo que la cota inferior vale también frente a predictores aleatorizados, no solo deterministas.

**Conclusión de la sección:** la frontera es correcta en el sentido declarado, es decir, como límite de juegos abstractos con errores auxiliares que tienden a cero. Las afirmaciones «$P_2$ obliga a pagar $2h$ con coeficiente 2» y «$P_1$ obliga a pagar $h$ sin redundancia» son correctas. La optimalidad para clases primas queda abierta, como reconoce el texto.

## 5. Hallazgos

1. **[wording]** Resultado: «si $h=o(n)$ se acierta en masa al menos $1-o(1)$». Es una masa absoluta, no una fracción, y la frase es vacía para $c>1/e$. Reparación: escribir «masa de aciertos $\ge1-o(1)$, es decir, fracción $\ge1/s-o(1)$». (Comprobada: sí.)
2. **[wording]** El resumen solo dice $o(1)$ para (2). El error real es $O(1/\log\log n)$, mucho más lento que el $O((\log\log n)^2/\log n)$ de OR, y conviene decirlo junto a la comparación con OR. Además, $2W+2h$ no es mejor que OR uniformemente: para $h\gtrsim n/4$ el término $h\log_2(n/h)$ es menor que $2h$. «Sustituye» es exacto, pero no debe leerse como «mejora siempre». (Comprobada: sí.)
3. **[wording]** La sección de optimalidad debería decir en una frase el cuantificador exacto. Para todo $(s,z)$ admisible y todo $\varepsilon>0$ hay juegos que cumplen (2) con $\max_{j\le J}\mathcal E_j/(jn)<\varepsilon$ y un adversario que, frente a cualquier predictor, fuerza un error $\ge$ envolvente $-\varepsilon$. Además, $s$ significa $\log(1/c)$ en (2) y $S/n$ en la frontera. La diferencia es $O(1/L)$ y no tiene consecuencias, pero conviene señalarla. (Comprobada: sí.)
4. **[cosmetic]** En (3) se usa $|A\cap T|\le m_{q(T)}$, que es (2) con los papeles intercambiados. Bastaría una línea. En §3, el error declarado $O(2^J\log L/L)$ puede afinarse a $O(2^J/L)$ para la parte de $\mathcal E_j$, aunque el recorte sí aporta $\log L$.
5. **[cosmetic, controles]** El fallo plantado de `--self-test` solo rebaja una identidad local ($j=3$, $k=1$) y no ejerce el juego ni el potencial. Un control negativo más fuerte invertiría un signo en la actualización de $G_j$ o $F_T$. La comprobación «escala» es casi tautológica: `n%N**2==0` se cumple por construcción. Nada de esto invalida el PASS.

No encontré ningún error ni contraejemplo, ni ningún hueco que necesite reparación matemática.

## 6. Controles ejecutados

- `python3 -I verificar.py --self-test`: imprime `VIOLATION: precio 3 1 1` con código 10, como se espera.
- `python3 -I verificar.py`: `stdout_sha256` = `0aee940dc8c8fc04c201fac4943ae34485656ff40b2c65cd67b365e9ec06de35`. Con `python3 -O` también termina en CONTROL_OK. Usa `need`, no `assert`.
- `packet_gate.py run --script <abs>/paquete/verificar.py --out research/reviews/frontera/recibo_revisor.json --timeout 10 --mem 2G`: RESULT: PASS.
  - `script_sha256` = 88edce4e…0ba4 y `stdout_sha256` = 0aee940d…de35. Ambos coinciden con el recibo congelado.
  - stdout_bytes = 169, también igual.
- `packet_gate.py check --packet-dir <paquete> --strict-warnings`: RESULT: PASS, con 0 errores y 0 avisos. Se omitieron las constantes porque el paquete no las aporta.
- Control independiente propio (`/tmp/rev88/indep.py`, fuera de los ficheros compartidos):
  - Es una reimplementación de la regla con fracciones exactas, probada en 400 partidas aleatorias con $n\le10$, hasta 5 particiones, $J\le4$, $\delta\in\{1/2,1/3,1/4\}$ y adversarios codiciosos, aleatorios o siempre en contra.
  - Se cumplen la suma de pesos $\le2$, (4) y (1) para todo $j\le J$.
  - La envolvente queda por debajo de OR en toda la malla.

## 7. Veredicto final

**Sin objeción matemática.** (1), (2) y la frontera en el juego abstracto son correctos en el sentido declarado, con los matices de redacción 1–3. «Sin objeción» no equivale a «correcto»: es una revisión de una sola familia y no hay verificación en Lean.

**Lo que no comprobé:**
- Las constantes implícitas de Mertens/Chebyshev ni la uniformidad en $c$ más allá de «separado de cero».
- La complejidad polinómica, más allá de una lectura plausible.
- Formalización en Lean: no hay ninguna.
- La exactitud de las fuentes de antecedentes (`688.md`, `revision-2350.md`): no las audité.
- Cualquier consecuencia para Erdős 688, que B-88 tampoco afirma.
