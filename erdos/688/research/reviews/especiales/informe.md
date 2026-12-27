# RC29 · Revisión matemática independiente de C-29 (cota de orden con distribución condicionada en los módulos grandes)

Revisor: worker Orca `cb14d9cf`, familia Claude (Opus). Fecha: 26 de diciembre de 2026. Tiempo dedicado: unos 45 minutos.

**Digest revisado:** `SHA256SUMS` = `103ab7716bbe9ec4a01810c8e434d8f24820fea9cbcd48cc5ac65b0d1ec12e98` (coincide con el del encargo). Las 20 entradas del manifiesto superan `sha256sum -c` antes y después de mi trabajo. Las 10 copias de `originales.txt` coinciden con sus huellas.

**Entradas leídas:** la guía `.agents/skills/blind-review/SKILL.md`; `paquete/informe.md`, `paquete/verificar.py` y `paquete/gate0_receipt.json`; del manifiesto, `enunciado.txt`, `prior_work-timofeev.md`, `nivel-informe.md`, `nivel-alcance.md`, `cribasigno-informe.md`, `cribasigno-alcance.md`, `exterior-alcance.md`, `documentacion.txt` y `originales.txt`; de las copias, `timof-eng.txt`, los recortes `t4.png`, `t5.png`, `r4a.png`, `r4b.png`, `r5b.png` y los pasajes de `bounded.txt` sobre (1.3) y el teorema 2.2. No abrí `195-serial.log`, `688.md`, `688_estado.txt`, `688_map.tsv`, `ordenexterior-*`, `exterior-informe.md` ni `revision-2350.md`, ni tampoco los PDF completos (véase «Qué no comprobé»). No he leído Kanvas, el chat ni otras revisiones.

## Veredicto inicial (escrito tras leer el enunciado y la prueba y antes de los cotejos, 05:40 UTC aprox.)

El argumento separa bien dos cosas: la distribución en los módulos rugosos, que se condiciona a la población real de primos en la clase módulo $d_0$ (teorema 2 de Timoféev), y la cuenta en los módulos lisos, que se paga con un mayorante de Brun y la cota inferior de C-23. La pieza que sostiene el resultado es (2) + (4). Si el teorema 2 dice lo que se cita, no veo ninguna objeción de fondo. Queda por comprobar el umbral $s<T/2$, el error del mayorante con $m$ creciente y la recuperación por cofactores.

## Controles mecánicos

| Control | Resultado |
|---|---|
| `verificar.py` (ordinario) | `CONTROL_OK`, salida 0 |
| `--self-test` | `VIOLATION: margen 12/7 …`, salida 10 (fallo plantado detectado) |
| `--poblacion` | `VIOLATION: población de referencia (3,) ()`, salida 10 |
| `--coste` | `VIOLATION: coste del mayorante 3 0`, salida 10 |
| `python3 -O --self-test` | también salida 10: usa `need()` y no `assert` |
| `packet_gate.py run --script …/paquete/verificar.py --out research/reviews/especiales/receipt.json --timeout 10 --mem 2G` | `RESULT: PASS`. `stdout_sha256 = 91a2463e…7acfd7` y `script_sha256 = 1601ec6b…a36029`, **idénticos** al recibo congelado |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. No hay `constants.json`, así que esa parte se omitió |

**Alcance del verificador.** Solo controla rejillas racionales de márgenes de nivel y una identidad de expansión en una población de juguete. Esa población es condicionalmente uniforme en los módulos altos por construcción, así que la identidad se cumple por definición. También comprueba la desigualdad puntual del coste con Bonferroni de órdenes 2 y 1. No comprueba (2), (3), (5) ni (6). Lo dice el propio §6 y es correcto, pero el verificador no aporta evidencia sobre la parte asintótica.

**Control propio** (`aux_check.py`, exacto con `Fraction`, con `--self-test` que falla). Usa `assert`, así que hay que ejecutarlo sin `-O`. Comprueba tres cosas: (i) $\prod_{3\le p\le 3000}\frac{p(p-2)}{(p-1)^2}>0{,}66$; (ii) $\sum_{k\le K,\ k\ B\text{-libre}}1/k\ge H_K\prod_{p\in B,\,p\le K}(1-1/p)$ en 300 pares $(K,B)$ aleatorios; (iii) $UF_1-(U-I_0)\le I_0I_1$ para $U=U_l(\nu)$ con $l\in\{0,2,4\}$ y cualquier $F_1\le I_1$, incluso muy negativo. Resultado: `AUX_OK`.

## Sección por sección

### §1 Enunciado

He comprobado que se refiere a lo que dice. Las distancias recorren $(a,a+n]$ una sola vez, porque $b$ es exterior. Un primo de $\mathcal P$ con la clase de $b$ prohíbe la clase cero en la coordenada distancia, y uno con otra clase prohíbe una clase no nula. La hipótesis $\frac{12}{7}\le A<\frac{20}{11}$ da $T=1-\frac{11A}{20}>0$, y la condición $s<\frac12-\frac{11A}{40}$ equivale a $2s<T$. En $A=7/4$ resulta $T=3/80$ y $s<3/160$, como se dice. El enunciado no es vacío: para $\tau\le c\eta V/4$ da $h\gg nV$, y la cota superior $h\le CnV$ procede de C-23 (3), sin centro. **No es una afirmación sobre el problema 688 original.** Para clases arbitrarias $\tau$ puede ser grande y la cota inferior se vuelve trivial, como el propio texto admite.

La constante $c_{A,s}$ depende además de la $\sigma$ de existencia de C-23 a través de $\xi$, y de constantes no efectivas de Timoféev y Kumchev. Por tanto «exponente explícito» se aplica a $s$, no a $c_{A,s}$ ni al umbral de $n$ (hallazgo 3).

### §2 Distribución respecto de la población real

**Cotejo con la fuente.** En la traducción (pp. 318–319) y en el original ruso (pp. 344–345, recortes r4a/r4b), $\Delta(Q,x,y,z,f)$ es la suma sobre $k_1k_2\le Q$ de máximos sobre $a$, sobre $x/2\le N\le x$ y sobre «$y\le x$» de
$$\Bigl|\sum_{N<n\le N+h,\ n\equiv a\,(k_1k_2)}f(n)-\frac1{\varphi(k_2)}\sum_{N<n\le N+h,\ n\equiv a\,(k_1),\ (n,k_2)=1}f(n)\Bigr|.$$
Los primos de $k_1$ son $<z$ y los de $k_2$ son $\ge z$, y se admite 1 en ambos grupos. La tercera estimación es $\Delta\ll Qx^{11/20+\delta}+\mathcal L^{B(f)}yz^{-1}+y\mathcal L^{-A}$ para $y\ge x^{11/20}\mathcal L^{2(A+C(f))}$, con $C(\Lambda)=64$. En r5b (p. 345 del ruso) se lee «$x/2\le N\le x$, $y\le x$, $h\le y$». La lectura con $h\le y$ es la única coherente. En cualquier caso, la prueba usa solo el punto $N=x$, $h=y$, que pertenece al rango del máximo en todas las lecturas razonables, así que la errata no afecta. En la traducción, la condición de coprimalidad está impresa como «$(a,k_1,k_2)=1$» y en el ruso como $(a,k_1k_2)=1$. Las clases que se usan son reducidas módulo $d_0d_1$, de modo que sirven para ambas (cosmético, hallazgo 6).

**Parámetros.** El corte $\lfloor z\rfloor+1$ traduce bien «$<$» y «$\ge$». También $Y\le x/2\le x$, porque $a\ge 2n$. Para el término de nivel: $H+A(\tfrac{11}{20}+\epsilon)=1-(T-H)+A\epsilon$ y $A\epsilon<(T-H)/4$, luego el exceso es $\le 1-\tfrac34(T-H)<1-\xi$. Para la condición de longitud basta $\tfrac{11A}{20}=1-T<1-\xi$. El término $\mathcal L^{B}Y/z$ es despreciable porque $\log z=L\log\log L/\log L$ supera cualquier múltiplo de $\log L$. La dependencia de la constante en $D$ y $\delta$ se lee del texto, que solo nombra $\delta$; la dependencia en $A$ se sobreentiende.

**Potencias de primos.** En $(x,x+Y]$ hay $O(\sqrt x)$ potencias $p^k$ con $k\ge2$, cada una de peso $\le 2L$. Su efecto en los dos términos es $O(Q\sqrt xL)\le n^{H+A/2}L$, y se tiene $H+A/2<H+11A/20<1-\xi$. El $L^2$ del texto es una sobreestimación inocua. Como $l>n>n^H\ge d_1$, la condición $(l,d_1)=1$ es automática para los primos. **(2) queda probado** si se acepta el teorema 2.

### §3 Separación de los dos polinomios

Las afirmaciones (3) salen de C-19 §§4–5. En $(z,Z]$, con nivel $H_0$ y $D_h(v)=(r/v)f((h+\lambda r)/v)$ para $h=H_0$ y $v=s$, la condición $h\ge v$ se cumple y el argumento $(H_0+\lambda r)/s>2$ da $f>0$. El error es $O(u_0^3/L)=o(1/u_0)$. Los coeficientes son $O((u_0+1)3^{u_0})=L^{o(1)}$, porque $\omega(d_1)\le H_0u_0$ (todos sus primos superan $n^{1/u_0}$). El umbral $H_0>2s$ es exactamente el del criba lineal, así que la frontera $s<T/2$ es propia del método y no un descuido.

En (4) he comprobado lo siguiente. Los monomios de $U$ son libres de cuadrados, cada uno aparece una sola vez y tiene coeficiente $\pm1$. Las clases conjuntas son reducidas, porque las prohibiciones son no nulas. Cada $d=d_0d_1$ tiene una única separación y $d\le z^{2m+4}n^{H_0}\le n^H$. Por tanto el error es como máximo $\max|\alpha\beta|\cdot\sum_{d\le n^H}\max_v|\cdots|\ll L^{o(1)}YL^{-6}$, sin multiplicador por pares. El término principal $\sum_{d_0}\alpha_{d_0}P_{d_0}(v_{d_0})$ es **exactamente** $\Sigma(U)$. Esta es la idea central y es correcta: nunca se compara con una densidad absoluta en módulos pequeños.

### §4 Peso inferior y error del grupo bajo

(5) se deduce de C-23 (6), versión 53/100, con $\mathcal Q=$ los impares $\le z$, que es un subconjunto de los impares $\le n^{\sigma}$. Sus hipótesis se cumplen: $H=Y\ge n^{1-\xi}\ge n/n^\sigma$; $z_{C23}=H$ porque $Y\ge X^{53/100}$ (pues $\tfrac{53A}{100}<0{,}964<1-\xi$); $n\le X\le n^2$; $v-H=x\ge n$. Conviene observar que (5) **no** depende del $m$ creciente, porque la cota sale de C-23 con su $m$ fijo y de $U\ge I_0$.

En (6) rehíce el paso (9)–(11) de C-23 con límite de bandas $z$ y orden $m=2\lceil\sqrt{u_0}\rceil$. Las constantes $C_0$ y $C_2$ son absolutas e independientes de $m$, el denominador es $\log z$ y el corchete es $\asymp C_0^{m+1}/(m+1)!=\exp(-(1+o(1))\sqrt{u_0}\log u_0)=o(u_0^{-2})$. El resto es $Lz^{2m+22}=n^{O(1/\sqrt{u_0})}=n^{o(1)}$. La desigualdad puntual $UF_1-(U-I_0)\le I_0I_1$ es válida para $F_1\le I_1\le1$ y $U\ge I_0\ge0$; la comprobé en los cuatro casos y con `aux_check.py`. Así se obtiene $\Sigma(I_0I_1)\ge\Sigma(I_0)\,\mathbb EF_1-o(YV_0/u_0)-O(YL^{-4})\gg YV_0/u_0\asymp Y/L$. Correcto. El paso usa $\mathbb EF_1>0$.

### §5 Familias, paridad y Dickman

**Promedio sobre compleciones.** Este paso está solo esbozado (hallazgo 1). Lo reconstruí así. Si $N(\omega)\ge cY/L^2$ para cada compleción $\omega$, entonces $\mathbb E_\omega N=N_S\prod_{p\notin S}(1-\tfrac1{p-1})$. Como $\prod(1-\tfrac1{p-1})/\prod(1-\tfrac1p)\ge0{,}66$, resulta $N_S\gg(Y/L)\prod_{p\in S}(1-1/p)$, uniformemente.

**Cofactores** (C-23 §5 con $K=\min(n^\xi,a/n)$). Se cumplen $2\le K\le n^\xi<Z$ y $x=a/k\ge n$. La representación $d=kl$ es única porque $l>n>k$. Los primos de $\mathcal P$ por encima de $Z$ con la clase de $b$ no dividen $kl$. El caso que conviene vigilar es aquel en que todos los primos impares pequeños tienen la clase de $b$, de modo que solo valen $k$ formados por primos de $\mathcal G$. La identidad final de C-23 §5 lo compensa. Lo comprobé por una vía independiente: $\sum_{B\text{-libres}}1/k\ge H_K\prod_{p\in B,\,p\le K}(1-1/p)$, verificado en `aux_check.py`, y se cancela contra el producto de $\mathcal S$. La paridad (factor $e$) es correcta: si $2\in\mathcal P$ con la clase de $b$, $k$ ha de ser impar, y si tiene la otra clase, $k$ ha de ser par. El coste de las excepciones es $\lceil n/p\rceil\le2n/p$, porque $p\le n$. También $\log K\ge\min(1,\xi/(A-1))\log(a/n)$. Correcto.

**Dickman.** Con $\rho(u)=1/L$ se tiene $u\sim\log L/\log\log L$ y $V\sim1/u$. La masa de $(n/4,n]$ es $\tau\approx\log4/L$, y $(\log L)/u\sim\log\log L\to\infty$, así que el término principal domina a $2n\tau$. Correcto. Con $a\ge n^{1+\eta}$ y $\lambda$ pequeño en función de $(A,s,\eta)$ también es correcto.

**Variante sin Kumchev.** La BHP que se cita coincide con la (1.3) de Alweiss–Luo para $\delta\ge0{,}525$. Al empaquetar intervalos se pierde $(x+Y)^{21/40}\le n^{21A/40}$, y $21A/40<0{,}955<1-\xi$. La relación (2) con $d_0=1$ basta, porque no hay primos de $\mathcal P$ por debajo de $y$. Los $k$ con factores $\le y$ no imponen restricciones a $l$. Correcto.

## Hallazgos

1. **[gap, reparable]** §5, «completar … y promediar, como en C-28»: el argumento no está escrito en el paquete. **Reparación:** la cuenta de esperanza con el factor $\prod p(p-2)/(p-1)^2\ge0{,}66$ descrita arriba (comprobada: sí).
2. **[gap, reparable]** §4, (6): se remite a C-23 (9)–(11) «con $z$ en lugar de $n^\sigma$ y $m$ creciente» sin repetir la cuenta. **Reparación:** escribir que $C_0$ y $C_2$ no dependen de $m$ ni del límite de bandas, que el número de módulos seleccionados es $\le z^{2m+6}$ y que el resto es $z^{2m+22}$ (comprobada: sí, a mano).
3. **[wording]** §1, «exponente explícito»: lo explícito es $s$. En cambio $c_{A,s}$ y el umbral de $n$ dependen de la $\sigma$ no numérica de C-23 y de constantes no efectivas de las fuentes. Conviene decirlo.
4. **[wording]** §2, potencias propias: la cota es $O(Q\sqrt x\,L)$. El $L^2$ es holgado pero correcto.
5. **[cosmetic]** §3: «salvo $O_s(u_0^3/L)$» es un error aditivo sobre $\mathbb EF_1$, no un factor. Así lo entiendo y así es válido.
6. **[cosmetic]** Fuente: la traducción imprime $(a,k_1,k_2)=1$ y el original $(a,k_1k_2)=1$. No afecta, porque las clases son reducidas.

No hallé errores (pasos falsos) ni contraejemplos.

## Separación pedida

* **Auditoría del paquete:** las huellas coinciden y el paquete no se alteró. El verificador reproduce exactamente el recibo, sus tres mutaciones fallan como deben y `packet_gate check --strict-warnings` da PASS. Su cobertura matemática es mínima, como ya declara el §6.
* **lean_gate:** no aplica. No hay Lean en este paquete y no lo ejecuté.
* **Revisión entre familias** (esta, familia Claude): **sin objeción** a la propuesta completa, con dos huecos menores reparados arriba y salvedades de redacción. Esto descansa en tres premisas externas que no se han reprobado: el teorema 2 de Timoféev (tercera estimación), el teorema 2.2 de Kumchev en la formulación de Alweiss–Luo y BHP (1.3). Descansa además en C-19 §§3–5 y C-23 §§2–5, que leí y cuyo uso comprobé, aunque no reconstruí con detalle la recursión de C-19 ni la desigualdad (4) de C-19 §3.
* **Estado del problema original:** sin cambios. C-29 es una cota de orden para el modelo de centro exterior a altura $a\le n^A$ con $A<20/11$, bajo una condición de masa excepcional pequeña. No dice nada sobre $\epsilon_n$ ni sobre $\epsilon_n=o(1)$.

## Veredicto final

**Sin objeción** (en el sentido de la guía, lo que no equivale a «correcto»), con los hallazgos 1 a 6.

## Qué no comprobé

* Las demostraciones de Timoféev, Kumchev, Harman–Watt–Wong y BHP. Tampoco la versión editorial de Kumchev (2002), ni que la constante del teorema 2 sea uniforme en $A$ más allá de lo impreso.
* Los PDF completos `timof-rus.pdf`, `timof-eng.pdf` y `bounded.pdf`. Me limité a los recortes y a la extracción de texto.
* La prueba interna de C-19 (4) y de su recursión, más allá de las hipótesis de uso. Tampoco la prueba de C-23 (3) y (8) más allá de seguir la cuenta.
* La comparación con C-28 y la novedad de la región.
* Una comprobación numérica de las cotas asintóticas: (6) se comprobó analíticamente.
