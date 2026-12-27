# Revisión ciega independiente · R75 · B-75 «Retenciones adaptativas a ambos lados de la raíz»

Revisor: worker Orca c20f63ad (task_728a484c876b), familia Claude (Opus). Fecha: 2026-12-26 (UTC). Tiempo empleado: unos 45 minutos.

Digest revisado: SHA256SUMS de `/workspace/Erdos688/.jobs/revision_universo/` con SHA-256 **e2ae1199e8ff9d59856e6400f0064bc98cf7c5562ef84a06e0930a2ff0bad66d**. He comprobado ese valor y `sha256sum -c SHA256SUMS` da OK para los nueve ficheros. `paquete/informe.md` = 15865ff4…, `paquete/verificar.py` = c45abfe4…, `paquete/gate0_receipt.json` = 61c93e58….

Ficheros leídos: la skill blind-review, `enunciado.txt`, `paquete/informe.md` (completo), `paquete/verificar.py`, `paquete/gate0_receipt.json`. Después de escribir el primer veredicto leí también `688.md`, `revision-2350.md`, `688_estado.txt`, `688_map.tsv` y `195-serial.log`. No he leído Kanvas, el chat ni otros textos de investigación.

Primer veredicto: está en `veredicto_inicial.md`, con su marca de tiempo. Lo escribí antes de leer los ficheros de contexto del manifiesto.

## 1. Controles mecánicos (Gate 0)

| Control | Resultado |
|---|---|
| `sha256sum SHA256SUMS` | e2ae1199…ad66d, coincide con el digest del encargo |
| `sha256sum -c SHA256SUMS` | 9/9 OK |
| `python3 -I verificar.py --self-test` | `VIOLATION: varianza sin covarianzas p=5 r=1 fila=[1, 6, 11, 16] tope=1`, código 10 (la falla plantada se detecta) |
| `python3 -I -O verificar.py` | `CONTROL_OK`, código 0 (no depende de `assert`) |
| `packet_gate.py run --script <abs>/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`, código 0 |
| stdout_sha256 propio frente al congelado | 0341ac80…9912 = 0341ac80…9912, **coinciden** |
| script_sha256 propio frente al congelado | c45abfe4…ef7 = c45abfe4…ef7, **coinciden** |
| `packet_gate.py check --packet-dir <paquete> --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`, código 0. Omite las constantes porque no hay `constants.json` |

Mi recibo es `recibo_revisor.json`, en esta carpeta.

Alcance de los controles finitos. Son comprobaciones locales y exactas, con `Fraction`, de piezas algebraicas: (a) la independencia en una fila y las esperanzas de $Y$ y de la unión, (b) el intervalo de la raíz y el porcentaje, (c) la contabilidad de cadenas de (1) y (2) con 3 puntos, y (d) la implicación determinista que lleva a (3). El autotest solo planta una falla, en (a). Las funciones (b), (c) y (d) no tienen negativo plantado. Además, (d) no usa la admisibilidad, porque la implicación es determinista y vale para cualquier prueba. Nada de esto contrasta las afirmaciones asintóticas, y el informe lo reconoce.

## 2. Enunciado (antes de atacar la prueba)

- Lo que se afirma: con $c$ fijo, propuestas $a_p$ uniformes e independientes para los primos de $(n^c,n]$ y probabilidad $1-o(1)$, se cumple **simultáneamente** para todo $A$ y toda elección de clases en $B$: (1) $h/n\ge e^{-s_A}-s_B/(1+s_A)-o(1)$ y (2) $h/n\ge e^{-s_A}(1-s_B)-(1-e^{-s_A})E/n-o(1)$. Para $c\ge1/2$, (2) vale sin el término $E$.
- No es vacuo. Con $A=\emptyset$, (1) se reduce a la cota trivial por capacidad. Con $B=\emptyset$, es la afirmación no trivial de que ninguna subfamilia retenida cubre más que $1-e^{-s_A}$, que exige uniformidad sobre $2^{\pi(n)}$ subfamilias. Para $a,b\ge0$ se tiene $e^{-a}-b/(1+a)\ge 1-a-b$, de modo que (1) siempre es al menos tan fuerte como el recuento trivial. Es estrictamente más fuerte cuando $a>0$.
- Coherencia interna. Para $c\ge1/2$, el ejemplo del centro común da $h\approx e^{-a}(1-b)n$, y $e^{-a}(1-b)\ge e^{-a}-b/(1+a)$ porque $1+a\le e^a$. No contradice (1).
- Relación con Erdős 688. El enunciado formal pide $\varepsilon_n$ (Θ en la parte (i) y $o(1)$ en la (ii)). B-75 trata de la proximidad entre una asignación arbitraria y una propuesta aleatoria **típica**. No dice nada sobre la existencia de coberturas, ni sobre $\varepsilon_n$, ni sobre asignaciones que usen primos por debajo de $n^{c}$. El informe lo declara en su último punto, y el alcance declarado es correcto.

## 3. Revisión por secciones

**Preparación.** Correcta. El recorte en $n/L^{20}$ cuesta masa $\approx 20\log L/L=o(1)$ y capacidad $o(n)$. Hay $O_c(L)$ bloques y cada uno tiene masa $O_c(1/L)$, así que $\sum s_i^2=O(1/L)$. Hay una observación (hallazgo 2): la cota «a lo sumo $C_cn/\ell$ segmentos», y que todo segmento tenga longitud $\ge\ell$, dependen de que tras el recorte cada clase libre tenga al menos $L^{20}>\ell$ puntos. El texto no lo dice.

**Pruebas cortas admisibles y (3).** Correcto. Por la cota $\Pr(\ge k)\le\mu^k/k!\le(e\mu/k)^k$ con $\mu\le P/L^4$ y $k=\lceil\delta P/L\rceil$, el exponente es $\approx 3\,\delta P\log L/L=3P\sqrt{\log L}/L$. El logaritmo del número de pruebas es $\pi(P)\log2+O(P/L)+O(KP/L^5)+O(L)=O_c(P/L)$, de modo que la unión cabe con margen $\sqrt{\log L}$. Se condiciona solo en el pasado y las pruebas dependen solo del pasado y de datos arbitrarios fijados de antemano, así que la independencia de los $a_p$ del bloque está bien usada. La deducción $\sum_X d\ge t(s-k/P)$ es determinista. El factor $p$ en el umbral es correcto.

**Primera aplicación de la gran criba, (4)-(5) con $v=W$.** (4) es correcta: por Parseval en $\mathbb Z/p$, $p\sum_b(N_p-\Sigma/p)^2=\sum_{u\ne0}|F(u/p)|^2$; la separación es $\ge1/(4P^2)$, y el lema de Gallagher da $\delta^{-1}+4\pi n$. La constante $4\pi n$ es más débil que la usual $\pi n$, pero válida. (5) la he recalculado: $(L^2/n^2)(4P^2+4\pi n)HCn$, que es $\ll P/L^6$ en ambos regímenes cuando $H\le\min(P,n/P)/L^8$. Con $v=W$ se necesita $H=1$, es decir, $P\le n/L^8$, y eso queda garantizado por el recorte. El balance $\sum_W d=s|W|+O(\delta n/L)$ es correcto: las no excepciones dan $ns/L=O(n/L^2)$ y las excepciones $k\cdot O(n/P)$.

**Colisiones y concentración por segmentos, (6).** Correcto. He comprobado: el incremento martingala $(V/p-J_p)\prod(1-1/r)$; las cotas $|{\cdot}|\le b_0$ y varianza condicional $\le b_0m/p$; la elección de $\theta$ con $\theta b_0\le1/2$, que da $-\theta t_0/2$; y $\mathbb E\,\text{exceso}\le ms'^2/2$, porque $1-\prod(1-x_i)\ge\sum x_i-(\sum x_i)^2/2$. Para segmentos de longitud $m\in[\ell,2\ell)$ el exponente es $\asymp L^{11}$, suficiente para unir sobre $\le n^3$ segmentos y $O(L)$ bloques. La monotonía $d\le d'$ para segmentos de paso $q\notin A_0$ es correcta porque $q\in B$. La iteración de (6) acumula $O(\delta n)$ y $\prod(1-s_i)=e^{-s_A}(1+O(1/L))$.

**Segunda aplicación de la gran criba y designaciones adaptativas, (7).** Esta sección carga el peso, y la he revisado línea a línea sin encontrar error.
- (5) se usa para $v=f$ como cuenta **determinista** de residuos malos, válida para cualquier $f$, incluso adaptativo, dentro del rango $0\le f\le\min(T,1/\beta)\le\min(P,n/P)/L^8$ y con $F\le\sum D\le C_cn$. El argumento no es circular, porque la admisibilidad solo depende de la prueba y no de los $a_p$.
- Independencia en cada fila. Dos puntos de un segmento difieren en $jq$ con $|j|<2\ell<p$ y $q\ne p$, de modo que un segmento corta cada fila módulo $p$ a lo sumo una vez. Los conjuntos designados para puntos distintos de una fila son, por tanto, disjuntos. El autotest planta precisamente el fallo de esta condición.
- $\mathbb EY_x=1-(1-\beta)^{\min(D,u)}=\beta g_\beta(\min(D,u))$, y $\Pr(x\in Z)=\beta g_\beta(D(x))$, porque por cada punto pasa exactamente un segmento de cada clase libre que lo contiene.
- Chebyshev: el margen es $\beta n/L=M/L$ y $\mathrm{Var}\le p^2\beta N_p(f,b)$. La suma da $(L^2/M^2)\beta F\sum_{p}p\ll P/L^7$, y por Markov la inadmisibilidad tiene probabilidad $O(L^{-2})$. La cota binomial para el número de segmentos funciona con $K>4eC$.
- En la parte buena, $|U\cap Z|\ge\sum_Xd-\sum_X(d-1)_+\ge sβF-O(\delta M/L)$. En la parte mala se pierde $O(L^{-2})\cdot O(M/L)$. Al dividir por $\beta$ (con $M/\beta=n$) se obtiene (7).
- El promedio auxiliar es independiente de los $a_p$ y solo sirve para mostrar que existe una prueba corta admitida. Sobre el suceso bueno, (3) vale para todas ellas a la vez. La lógica de cuantificadores es correcta.

**Estimación de colas y las dos fórmulas finales.** (1): $\sum_{U_i}D\ge\sum_{U_i}g_\beta(D)\ge s_iH-O(\delta n/L)$ y $\sum_{W_{\rm fin}}D\ge H$, de donde $\sum D\ge(1+s_A)H-o(n)$. Restando de (6) se obtiene (1). (2): he rehecho la recursión $G_{i+1}\le(1-s_i)G_i+E_{U_i}+O(\delta n/L)$, usando que $g_\beta$ decrece en $\beta$, que $g(D)-g(\min(D,T))\le(D-T)_+$, que $G_0\le\sum D-E$ y que $G_{\rm fin}\ge H$. Se obtiene $H\le e^{-s_A}(\sum D-E)+E+o(n)$, y con ello (2). Para $c\ge1/2$ la opción $u=\infty$ es admisible, porque $1/\beta=n/(PL^8)\le P/L^8$ cuando $P\ge\sqrt n$. La restitución de los primos recortados es correcta: el $E$ completo es mayor que el recortado, lo que solo debilita la cota y por tanto no la invalida. La explicación de por qué $u=\infty$ falla bajo la raíz es correcta y honesta.

**Umbral y porcentajes.** He comprobado de forma independiente, con mpmath a 40 dígitos: $\log(25/9)=1{,}0216512475\ldots$, raíz $0{,}0219081937163\ldots$, $\varphi(0{,}021908193)=-7{,}01\cdot10^{-10}$ y $\varphi(0{,}021908194)=+2{,}78\cdot10^{-10}$, valores que coinciden con los márgenes del script. La derivada es $\varphi'=1-\varepsilon-ae^{-a}\ge1-\varepsilon-1/e>0$. La fracción cambiada es $>1-0{,}021908194/\log(25/9)=0{,}97855609333>0{,}978556$. La lógica del intervalo racional es correcta: Taylor alternado de orden par da una cota superior y de orden impar una inferior, y la cola de artanh está bien acotada. La definición de masa de coincidencias es correcta: $A=\{p:\text{clase asignada}\equiv a_p\}$ con $B$ libre, y (1) admite cualquier clase en $B$. Ver el hallazgo 1 sobre el alcance.

**Contrastes.** Los tres casos extremos ($A=\emptyset$, $B=\emptyset$ y centro común para $c\ge1/2$) son correctos. El contraejemplo de pruebas dependientes del bloque muestra con acierto que la enumeración previa es imprescindible.

**Experimento propio (solo ilustrativo).** Probé un adversario voraz que elige $A$ entre los primos de $(n^{0{,}36},n/50]$ para maximizar la cobertura nueva, con $n=3\cdot10^5$ (`simulacion_voraz.py`). Los supervivientes quedan como mucho un 0,4 % por debajo de $e^{-s_A}$ hasta $s_A=0{,}63$, lo que encaja con un término $o(1)$. A este tamaño no sirve ni como prueba ni como refutación.

## 4. Hallazgos

1. [wording] Umbral y porcentajes. El $o(1)$ contiene $\delta=(\log\log n)^{-1/2}$, $O(L^{-1})$ y el error de Mertens. El margen de la raíz es $\approx3\cdot10^{-10}$, así que la conclusión «$s_A<0{,}021908194$, cambia más del 97,8556 %» solo vale para un $n$ no efectivo y astronómicamente grande. Las nueve cifras no describen ningún $n$ computable. Reparación: añadir «para todo $n\ge n_0(c)$ no efectivo» y, si se citan cifras, decir que son el límite asintótico. Por ejemplo, «$\limsup s_A\le0{,}0219082$». (Comprobado: con este cambio la afirmación es exacta.)
2. [gap, reparable] Recuento de segmentos. «A lo sumo $C_cn/\ell$ segmentos» y «longitud entre $\ell$ y $2\ell$» solo valen porque, tras el recorte en $n/L^{20}$, cada clase libre tiene $\ge L^{20}>\ell$ puntos. Sin recorte habría $\asymp\pi(n)\gg n/\ell$ segmentos cortos, el número esperado de segmentos muestreados sería $\asymp PL^7$ y la unión de (3) fallaría. Reparación: enunciarlo de forma explícita en la Preparación. (Comprobado: con el recorte ya presente, la cuenta $\le\sum_q(n/q+1)/\ell\le C_cn/\ell$ es correcta.)
3. [wording] Ajuste para $c\ge1/2$. «La cota exponencial es ajustada» se refiere a (2) sin $E$, para cada $A$ fijo y en promedio sobre el centro. No se refiere a (1). Conviene decirlo.
4. [wording] Alcance respecto de Erdős 688. Con $c=9/25$ fijo, la conclusión afecta solo a asignaciones sobre la franja exacta $(n^{9/25},n]$. No cubre coberturas que usen también primos de $(n^{\varepsilon},n^{9/25}]$, que es lo pertinente para $\varepsilon_n<9/25$. El informe ya dice que no resuelve el problema; basta con precisar esta restricción.
5. [cosmetic] (4) usa $4\pi n$ en lugar de $\pi n$, lo cual es válido. «El mismo argumento probabilístico de (3)» aplicado a $v=W$ debería repetir que se usa el mismo $k$ y que la unión es solo sobre los $2^{\pi(P)}$ posibles $W$. En (5), la frase «número esperado de fallos» designa la suma ponderada $\sum_p\#\mathrm{malos}/p$.
6. [cosmetic, verificador] El autotest solo planta una falla, en `samples`. Las funciones `threshold`, `chain` y `quantifiers` no tienen caso negativo plantado, y `quantifiers` no usa la admisibilidad. No es una objeción, pero la frase del informe sobre los controles debería decirlo.

## 5. Veredicto final

**Sin objeción** matemática a (1), (2), la variante sin $E$ para $c\ge1/2$ y el umbral 0,021908193–0,021908194 con el 97,8556 % (como límite asintótico). Hay observaciones de redacción y un hueco de exposición reparable (hallazgos 1-6). Ninguno afecta a la validez. «Sin objeción» no significa «correcto»: es la conclusión de una sola revisión de una familia.

Informe separado, según AGENTS.md:
- **Auditoría del proyecto:** no realizada por mí. No pertenece al encargo.
- **lean_gate:** no aplica. B-75 no tiene formalización Lean. `195-serial.log` (`RESULT: PASS`, con `statement fidelity: not kernel-checked`) se refiere a otros módulos y no verifica nada de este paquete.
- **Revisión entre familias:** esta revisión (familia Claude) concluye sin objeción sobre el digest e2ae1199…ad66d. Se necesitan otras familias sobre el mismo digest para que haya convergencia.
- **Estado del problema original:** sigue abierto. B-75 no decide ni (i) ni (ii).

## 6. Lo que no he comprobado

- La auditoría de las constantes implícitas $C_c$, $K$ y $n_0(c)$ de forma efectiva. Ninguna cota es explícita.
- El lema de Gallagher y la desigualdad de Freedman en su forma exacta frente a la bibliografía. Los he rederivado a mano.
- Mertens con término de error explícito.
- Ninguna verificación Lean. No hay formalización de B-75.
- La novedad frente a la literatura. Solo he leído `688.md` y `revision-2350.md`, que no tratan este resultado.
