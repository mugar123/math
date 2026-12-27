# Revisión ciega · B-139 (centros comunes y dilataciones) · R139

Revisor: worker Orca `e0ca95a6`, familia Claude (Opus). Fecha: 2026-12-26, de 09:14 a 09:30 UTC según el reloj del sistema. Duración: unos 20 minutos.

**Digest revisado:** `SHA256SUMS` = `0adf3d53a276641fc628d0d7e39e8beb625784672633ab646c7ba585423eda44`. El digest coincide y `sha256sum -c` da OK para los doce ficheros del manifiesto. Entre ellos están `paquete/informe.md` (`794f7ee6…c5f57`) y `paquete/verificar.py` (`4ab39f3d…a841c`).

**Ficheros leídos:** el SKILL de blind-review y, del manifiesto, `enunciado.txt`, `documentacion.txt`, `paquete/informe.md`, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `reparar-informe.md`, `reparar-alcance.md` y `revision-2350.md`. No abrí `688.md`, `688_estado.txt`, `688_map.tsv` ni `195-serial.log`. No leí Kanvas, el chat compartido, otras revisiones ni el historial del ítem.

## Primer veredicto (09:20 UTC, antes de redactar el análisis detallado)

Si se admite (U), la transferencia (2) me parece correcta. La mejora estricta $s<b/a$ también es correcta, y la constante del ejemplo coincide con mi cálculo independiente. No encuentro ningún error. Solo veo observaciones de redacción y una precisión sobre lo que (U) debe entregar exactamente.

## 1. Controles de ejecución (Gate 0)

| Control | Resultado |
|---|---|
| `verificar.py --self-test` (adversario) | `VIOLATION: clase 2593 1 2`, salida 10. El control negativo falla como debe. |
| `verificar.py` ordinario | `CONTROL_OK`, salida 0. Bajo `python -O` el hash de stdout es el mismo. El script usa `exigir` y no `assert`. |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`. `stdout_sha256 = 764a403b…f5f641` y `script_sha256 = 4ab39f3d…a841c`. Los **dos coinciden** con `gate0_receipt.json`. |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. El control de constantes se omite porque el paquete no incluye `constants.json`. |

Mi recibo está en `recibo_revisor.json`, en esta carpeta. No modifiqué nada de lo recibido.

**Alcance del verificador.** Es un control de contabilidad sobre un modelo de juguete ($n=72$ y primos 5, 7 y 11). Comprueba cuatro cosas: la equivalencia "superviviente ⇔ $f(z+tx)=1$", la identidad de reagrupación $\sum_q\eta_q\sum_t=\sum_d\omega(d)$, la cota de traslación $|\Delta|\le tx$ y la inclusión-exclusión, que aquí es casi una tautología. No prueba nada asintótico ni toca (U), y el propio informe lo dice (§6). La parte del certificado numérico es rigurosa (§8 abajo).

## 2. Enunciado

- **Relación con el problema.** $h_n(a)$ es el mínimo de huecos con una clase por primo $n^a<p\le n$. Esto es coherente con `Erdos688Prop` de `enunciado.txt` (corte estricto $n^\varepsilon<p$). El teorema es una **transferencia** entre dos cortes. Si $h\le cQ$ con $c<\Phi(s)$, da $h_n(b)=0$ y por tanto $\varepsilon_n\ge b$ en esos $n$. No resuelve (i) ni (ii), y el texto lo reconoce: la existencia de asignaciones con $O(Q)$ huecos sigue abierta.
- **No vacuidad.** $0<s<1$ queda justificado (§3 del informe y mi §3). La implicación "$c<\Phi(s)\Rightarrow$ cobertura" sale de (2), porque $F(s)/s=\Phi(s)$.
- **Cuantificadores.** (2) se lee así: para todo $\varepsilon>0$ existe $n_0$ tal que, para $n\ge n_0$ y **toda** asignación inicial, $h_n(b)\le[(s+\varepsilon)h-(F(s)-\varepsilon)Q]_+$. La construcción depende de $\varepsilon$ a través de $A$, lo cual es legítimo porque $h_n(b)$ es un mínimo. Las bandas $B_i$ y las alturas $C_i\ge1$ son fijas.
- **Uso de (U).** Concuerda con `documentacion.txt`. No se supone la primalidad de varias formas ni ninguna aleatoriedad de las posiciones $x_q$. Solo se aplica (U) a la función de divisores $F_\delta$ de la banda.

**Conclusión §2:** el enunciado es correcto, no es vacío y tiene el alcance adecuado.

## 3. Densidad en las bandas, fronteras y truncamiento (§3 del informe)

- $f(z)=\sum_{d\mid z,\ d\ \text{de banda, libre de cuadrados}}\mu(d)$ vale exactamente $1_{\text{sin primos de banda}}$. Para $z\asymp N$, $\omega_{\mathcal B}(z)\le (C+o(1))/b$, así que $|F_\delta|\le 2^{O(C/b)}$ uniformemente en $\delta$. **Correcto.**
- $s_\delta\to S(B,(1-\delta)C)$: la convergencia débil de $\sum_{p\in\mathcal B}p^{-1}\delta_{\log p/\log n}$ (Mertens) da las medidas producto. Las diagonales cuestan $O(\sum_{p>n^b}p^{-2})$ y el borde $\{\sum u_i=(1-\delta)C\}$ es nulo. **Correcto.**
- Truncamiento: la cota $\#\{\text{múltiplos de }d\text{ en }J\}\le\max J/d$ evita el término "+1". Así el error es $(\max J/|J|)\sum_{N^{1-\delta}<d\le\max J}1/d$. En escala logarítmica esto es una franja $((1-\delta)C,\,C+o(1)]$ con $j\le (C+1)/b$ factores y densidad $\prod du_i/u_i\le b^{-j}$. Por portmanteau (cerrados), el límite superior es $O_{b,C}(\delta)$. **Correcto.**
- Frontera $C$ cuando $\max J>N$: los divisores con $\sum u_i\in(C,C+o(1)]$ (por ejemplo, cuatro primos $>n^{1/4}$ que dividen $z\approx 3An$ en el ejemplo con $C=1$) existen, pero su masa tiende a 0. Quedan dentro del error de (4). **Correcto.**
- Positividad $S>0$: el argumento con $d=p_1\cdots p_l$, $p_i\in(n^e,n^f]$ y $m<n^b$ es correcto. Las condiciones $le>D-b$ y $lf<D$ son compatibles, y la multiplicidad está acotada. $S<1$ si $\lambda>0$, y $s<1$ porque $(b/a)e^{\sum\lambda_i}\le1$ y $\prod S_i<1$. **Correcto.**
- **Comprobación numérica independiente** (criba en ventanas de $2\cdot10^6$ enteros en $z_0=2n$ y $z_0=5n$, con $n=10^{12}$ y la banda $(n^{1/4},n^{1/3}]$). La densidad sale 0,75174 y 0,75173. $\prod(1-1/p)$ vale 0,751985. El cociente 0,99967 coincide con $S/e^{-\lambda}=0{,}99964$ predicho por (1). Esto confirma el efecto de la frontera $j=4$ que el informe aprovecha.

**Conclusión §3:** sin objeción. (3) y (4) son incondicionales, porque solo usan Mertens y el recuento de múltiplos.

## 4. Elección aleatoria, precio de supervivencia y traslación (§4)

- Con $t\in\mathcal T$ coprimo con la banda y la clase $-zt^{-1}\bmod p$: "$x$ cubierto por $p$" ⇔ $p\mid z+tx$. La supervivencia equivale a $f(z+tx)=1$. **Correcto.** El verificador lo comprueba en el caso de juguete.
- $tx\le Tn\le N$ y $|I|=AN$. Trasladar $z$ cuesta $\le 1/A$, de modo que la supervivencia de cada punto es $S+O(1/A)+o(1)$ uniformemente. Este es el precio de supervivencia. **Correcto.**
- $|\mathcal T|\gg T$: es trivial si $C-1<b$. Si no, sale del argumento de positividad con $D=C-1$. **Correcto.** Solo interviene en la normalización.
- En (5), la traslación en $t x_q\le Tq\le N/k$ cuesta $\le 2/A$ por esperanza y es uniforme en $x_q$. Esto es lo que elimina cualquier hipótesis sobre los huecos. **Correcto.**

## 5. De tuplas a pesos en diferencias (§4.1)

- La sustitución $f\to F_\delta$ se hace **antes** de introducir $\omega$. Para cada $d$, $I+jd\subset(AN,(2A+k+1)N]$, así que el promedio sobre $I+jd$ es a lo sumo $(A+k+1)/A$ veces el promedio sobre el intervalo grande. Junto con (4) y la cota $|\prod a-\prod b|\le M^{|J_0|-1}\sum|a_j-b_j|$, el coste es $O_{A,k,b,C}(\delta)+o(1)$, uniforme en $d$. **Correcto.**
- Los signos $\eta_q$ eliminan el valor absoluto. $d=tq\le \lfloor n^{C-1}\rfloor n\le\lfloor n^C\rfloor=N$. Como cada $d\le N$ tiene $\le C+o(1)$ divisores primos en $(n/(k+1),n/k]$, $\|\omega\|_\infty=O_{C,k}(1)$. **Correcto.**

## 6. Von Neumann generalizada y aplicación de (U) (§4.2)

- Formas en $(z,d)\in\mathbb F_P^2$: $z$, $d$ y $z+jd$ con $1\le j\le k$. Son dos a dos no proporcionales porque $P>k$. Con $t=r+1\le k+2$ formas, la complejidad es $\le t-2$ y la cota es $\|g_*\|_{U^{r}}\prod\|g_i\|_\infty$. El esbozo (Cauchy–Schwarz $r$ veces) es el estándar. Los casos degenerados $J_0=\{0\}$ ($U^1\le U^2$) y $J_0=\{j\}$ ($U^2$) están cubiertos. **Correcto.**
- Sin retornos: $z\in I$, $d\in[1,N]$ y $z+jd<(2A+k+1)N<P/10$. Cambio de dominio: con $P>10|J|$, todo cubo de $\mathbb F_P$ con vértices en $J$ es un cubo entero. Lo comprobé inductivamente por caras: cada vértice nuevo cae a distancia $<2|J|$ de $J$, por lo que su representante es único. De ahí $\|g\|_{U^r(\mathbb F_P)}^{2^r}=(\Sigma_{\mathbb Z}1_J/P^{r+1})\|g\|_{U^r(J)}^{2^r}\le\|g\|_{U^r(J)}^{2^r}$. **Correcto.**
- Normalización: $P^2/(Q|\mathcal T||I|)\asymp N^2\log n/(n\cdot n^{C-1}\cdot AN)\asymp_{A,k,C}\log n$. Basta que (U) ahorre $(\log N)^{-A'}$ con $A'>1$. El informe usa $A'=3$. **Correcto.** El peso $\omega$, con soporte de densidad $\asymp1/\log n$, solo entra por su norma del supremo. No hace falta ninguna uniformidad de $\omega$ ni de los primos $q$.
- La función distinguida es $(F_\delta-s_\delta)1_{J}$ con $J=I$ o $J=(AN,(2A+k+1)N]$, y $\sum c_d/d=s_\delta$ exactamente. Se cumplen las condiciones de soporte de (U): $d\le N^{1-\delta}$ y primos $>n^b>N^\delta$ cuando $\delta<b/(2C)$.

**Conclusión §§5-6:** sin objeción, condicionado a (U).

## 7. Liberación de filas, independencia y orden de límites (§5)

- Las bandas tienen pares $(t_i,z_i)$ independientes y los demás primos nuevos son uniformes. La supervivencia conjunta de $J_0$ se factoriza. Para los primos uniformes, los residuos $x_q+jq$ son distintos módulo $p$ ($k<p<q$), y $\prod(1-r/p)=(\prod(1-1/p))^r(1+o(1))$ con $\prod_{\text{resto}}(1-1/p)\to(b/a)e^{\sum\lambda_i}$. **Correcto.**
- La desviación de productos en $[0,1]$ es como mucho la suma de desviaciones, y la inclusión-exclusión es exacta para cada $q$. Promediando (5) se obtiene $\sum_q\Pr(\text{libre})\ge(1-s)^{k+1}|\mathcal Q_k|-O_k(Q/A)-o(Q)$. **Correcto.**
- Exigir la cobertura de los puntos exteriores $x_q+jq>n$ solo endurece el suceso. Las $k+1$ posiciones contienen toda la clase en $[1,n]$ porque $(k+1)q>n$. Liberar simultáneamente todos los primos libres es válido porque se exige que **todos** los puntos de la clase estén cubiertos por primos nuevos, que no se mueven. No aparecen huecos nuevos. **Correcto.**
- Serie: $\sum_{k\ge1}(1-s)^{k+1}/(k(k+1))=1-s+s\log s$. Lo verifiqué numéricamente con 40 dígitos. El orden de límites es $K$, luego $A(K)$, luego $\delta$ (que es solo de análisis, porque la construcción no depende de $\delta$ y las constantes de (4) dependen de $A$ y $k$), y por último $n$. Es coherente. La parte positiva se toma después de elegir la realización. **Correcto.**

## 8. Mejora estricta y constante numérica

- Receta general: con $k$ par, $(k-1)v<C<ku$ y $C\ge1$, solo contribuyen los términos $j\le k-1$, y por el resto de Lagrange $S<e^{-\lambda}=u/v$, de donde $s<b/a$. Los parámetros existen para todo $0<b<a<1$. Como $\Phi'(s)=(s-1)/s^2<0$ y $F'(s)=\log s<0$, mejoran a la vez el coeficiente de huecos y la reserva. **Correcto.**
- Recalculé con mpmath a 40 dígitos: $S=0{,}74973027\ldots$, $s=0{,}49982018233\ldots$, $\Phi(s)=0{,}30721264886\ldots$ y una ganancia sobre $1-\log2$ de $0{,}00035982942\ldots$. Todo está dentro de los intervalos del informe. El código racional usa los sentidos correctos de monotonía: $p(\lambda)$ es decreciente y $\Phi$ también. El resto geométrico de la serie de $\log$ es correcto. Con $c=0{,}307212$ la reserva finita deja margen positivo ya con $K=16$ ($3{,}0\cdot10^{-7}$), así que "bastan dieciocho" es cierto.

## Hallazgos

1. **[wording] §1, ejemplo sencillo.** $B=(1/4,1/3]$, $C=1$ y $k=4$ **no** cumplen las desigualdades estrictas de la receta: $ku=1=C=(k-1)v$. El ejemplo es válido por otra vía. Los empates $u_1+u_2+u_3=1$ (solo en el vértice $(1/3,1/3,1/3)$) y $\sum_{i\le4}u_i=1$ (vacío, porque $u_i>1/4$) tienen medida nula, de modo que $S=\sum_{j\le3}(-\lambda)^j/j!$ por (1). Además, en §3 la franja $(1,1+o(1)]$ tiene masa que tiende a cero. **Reparación:** decir explícitamente que el ejemplo está en la frontera de la receta y se justifica directamente con (1). *Comprobada:* sí. La criba numérica de mi §3 lo confirma.
2. **[cosmetic] §1.** La condición $\log(v/u)<1$ sobra. El resto de Lagrange de orden par es positivo para todo $\lambda>0$. Lo comprobé con $\lambda\in\{0{,}1;0{,}5;1{,}5;3\}$.
3. **[gap menor, de alcance] §2, formulación de (U).** (U) se enuncia para coeficientes $|c_d|\le1$ arbitrarios con $|F|$ acotada. Esa generalidad no se usa, y no la he evaluado: no sé si es cierta para coeficientes adversarios. La prueba solo necesita el caso $c_d=\mu(d)\,1_{d\le N^{1-\delta}}\,1_{p\mid d\Rightarrow p\in\mathcal B}$, para todo $2\le r\le K+1$, con un ahorro $(\log N)^{-A'}$ con algún $A'>1$, en los intervalos $I=(AN,2AN]$ y $(AN,(2A+k+1)N]$ con $A$ y $k$ fijos. **Reparación:** que B-140 enuncie y demuestre exactamente ese caso, o que se compruebe que su versión lo implica. Si no, la dependencia queda en una afirmación más fuerte de lo necesario. *Comprobada:* sí. El resto de la prueba no usa más que eso.
4. **[cosmetic] §6.** "Dieciocho reservas" no es mínimo: dieciséis bastan con $c=0{,}307212$. Esto no afecta a ninguna afirmación.

## Veredicto final

**No objection** a la transferencia (2), a la mejora estricta $s<b/a$ ni a la constante $0{,}30721264<\Phi(s)<0{,}30721266$ del ejemplo, **condicionado a (U)** en la forma restringida del hallazgo 3. Esto no equivale a "correcto": es una revisión de una sola familia sobre un argumento en prosa, sin Lean.

**Separación pedida:**
- *Auditoría del paquete:* el digest coincide, los doce ficheros dan OK, el self-test falla como debe y el control ordinario pasa.
- *packet_gate:* `run` y `check --strict-warnings` dan PASS, y los hashes del script y de stdout coinciden con el recibo congelado.
- *lean_gate:* no aplica. No hay Lean en este paquete y no lo ejecuté.
- *Revisión entre familias:* esta es una sola revisión, de la familia Claude. Hacen falta otras familias sobre este mismo digest.
- *Estado del problema original:* sigue abierto. B-139 mejora la constante de una transferencia condicional y no da asintótica de $\varepsilon_n$ ni decide (ii).

## Lo que no comprobé

- La veracidad de (U), ni en su forma general ni en la restringida. Tampoco la prueba de B-140 ni los resultados de Teräväinen.
- La demostración detallada de la desigualdad de von Neumann generalizada en $\mathbb F_P^2$. Revisé el esbozo y lo acepté como resultado estándar.
- Ninguna verificación numérica de las correlaciones (5) a escala asintótica. Mi único control numérico fue la densidad de una banda.
- Los ficheros del manifiesto `688.md`, `688_estado.txt`, `688_map.tsv` y `195-serial.log`, que no abrí.
- Ninguna comprobación de antecedentes ni de novedad.
