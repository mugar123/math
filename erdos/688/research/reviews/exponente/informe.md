# Revisión ciega · C-20 (RC20) · Primos libres hasta $n^{0{,}251}$

Revisor: trabajador Orca `task_76c598ebfe2a`, familia Claude (Opus 5.5). 26 de diciembre de 2026. Tiempo empleado: unos 45 minutos.

**Digest revisado:** `SHA256SUMS` = `c5dcbfb6a7c026b84e78d99a0facdea989ba96ab0b9adad757bd83979d97d9c4` (coincide con el del encargo).

## 0. Entradas y huellas

- `sha256sum -c SHA256SUMS`: las 17 entradas dan OK, entre ellas `paquete/informe.md` `e89d7d23…`, `paquete/verificar.py` `b912a571…` y `paquete/gate0_receipt.json` `935c0a50…`.
- `originales.txt`: los cuatro ficheros (`mpz.pdf`, `mpz.txt`, `dec.pdf`, `dec.txt`) coinciden con sus huellas. Los enunciados de Polymath (arXiv:1402.0811v3) se cotejaron en `mpz.txt`: definición 1.2, ecuación (1.1), definiciones 2.1, 2.2, 2.5 y 2.6, teoremas 2.8 y 2.9, y teorema 5.1 con el comienzo de §5.3. No he usado `dec.*`, porque el informe no lo cita.
- Leído: `paquete/informe.md` completo, `verificar.py`, `enunciado.txt`, C-19 (`nivel-informe.md`, `nivel-alcance.md`), C-17 (`desplazados-informe.md`, `desplazados-alcance.md`), C-14 (el alcance completo y el informe hasta su §2), `documentacion.txt` y `originales.txt`. Por encima: `revision-2350.md`, la cabecera de `688_estado.txt`, la de `688_map.tsv` y la de `195-serial.log`. No he leído ningún otro texto de investigación, ni Kanvas ni el chat.

## 1. Primer veredicto (escrito antes de seguir leyendo, 2026-12-26T04:17:53Z)

> Provisional. El enunciado es asintótico, está condicionado a C-17 y C-19 y dice expresamente que no da una cota para clases arbitrarias en Erdős 688. El paso que carga el peso es (4): aplicar los teoremas 2.8(iv) y 2.9 de Polymath a convoluciones α∗β, con α a escala entre √n y y√n y β lisa. Puntos que atacar: (a) si las escalas cumplen la definición 2.6; (b) si la clase a₀ es única y primitiva módulo P_I; (c) si 2.8(iv) cubre la densidad de divisores con ω y δ; (d) la densidad de m=q[e,d]; (e) la constante 2/3 y el margen 3/1000.

## 2. Control finito (Gate 0), repetido por el revisor

| Comprobación | Resultado |
|---|---|
| `python3 -I verificar.py --self-test` | `VIOLATION: primer acierto omitido (0,…,0,1) 8`, código 10. El fallo sembrado se detecta como debe. |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | PASS, código 0, 1,57 s. |
| `stdout_sha256` | `442b614bb52063e8f22f4a791e96edf4f65a3cbb3ebcc003f06eded916739643`, **idéntico** al del recibo congelado. |
| `script_sha256` | `b912a571…6e`, **idéntico** al del recibo congelado y al de SHA256SUMS. |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. No se aportan constantes, así que esa parte se omite. |
| `python3 -O -I verificar.py` | `CONTROL_OK`. El script usa `need()` y no `assert`, de modo que `-O` no desactiva ninguna comprobación. |

La aritmética es exacta (`Fraction`) y las cotas logarítmicas se hacen por intervalos con resto positivo. El control usa $H=499/1000$ como sustituto discreto de $1/2-r^2$. El autotest solo siembra un fallo, en la identidad del primer acierto. No hay fallos sembrados para las constantes ni para los niveles (hallazgo 6). Como dice el propio informe, el control no prueba (4) ni ninguna estimación asintótica. Mi dictamen no se apoya en él.

## 3. Enunciado (comprobado antes de la prueba)

- **Qué afirma.** Es un modelo con centro: un entero común $0\le b\le n$ fija las clases de los primos de $(n^{0{,}251},n/4]$, y los dos extremos son libres, $(y,n^{0{,}251}]$ y $(n/4,n]$. Los primos $\le y=n^{1/u}$ no intervienen, lo que concuerda con $\epsilon_n$ en `enunciado.txt`. La afirmación técnica es (1): para cualquier $\mathcal P\subset(y^2,Z]$ y prohibiciones no nulas arbitrarias en $(y,Z]$, sobreviven $\ge c\,(n/L)(t^2/u)M_>-O(nL^{-4})$ elementos de $\mathcal B$. De ahí se sigue que (1) y (2) de C-17 valen con $Z=n^{0{,}251}$.
- **Extremos libres.** Coinciden con la corrección de C-17 ("los dos tramos restantes son libres"), y C-17 admite cualquier $Z\le n^{29/100}$. $Z$ es cerrado tanto en $S\subset(y,Z]$ como en $\mathcal P\subset(y^2,Z]$, y el centro empieza en $p>Z$. No hay solapes ni huecos de definición.
- **No vacuidad y alcance.** El error es aditivo, así que (1) no dice nada si $M_>$ es diminuto. Esto es correcto y está declarado. La frase "ganancia frente a $1/4+3/(4u)$ a partir de $u>750$" es aritméticamente correcta, porque $3/(4u)<10^{-3}$ si y solo si $u>750$. Sin embargo, con $u\sim t/\log t$ eso exige $\log\log n$ del orden de $10^4$. Es puramente asintótico y no da ningún umbral numérico (hallazgo 4).
- **Problema original.** El informe declara que no deduce ninguna cota para clases arbitrarias. Es correcto: Erdős 688 (i) y (ii) siguen abiertos según este paquete. Nada en C-20 toca $\epsilon_n$ para clases libres en todo $(n^{\epsilon},n]$.

## 4. Revisión por secciones

### §1–§2 · El subconjunto $\mathcal B'$ y la descomposición en convoluciones
- (2): para $p\in(y^2,Z]$ se tiene $\log_y(n/p)\le u-2$, y como $\rho$ es decreciente, $\rho(v_p)\ge\rho(u-2)\sim\kappa D^2/L\asymp t^2/L$, por (3) de C-17 en $X=n/(5p)\ge n^{0{,}749}/5$. La diferencia entre $n/6$ y $n/5$ se controla por $\rho'/\rho=O(\log u)$. Es correcto, condicionado a C-17 (3).
- Algoritmo de cruce: $p$ es el único primo mayor que $y$ y el mayor de todos. Al añadir en orden decreciente, el último primo $j$ es el menor de $a/p$, y $a/j<\sqrt n\le a$ caracteriza el primer cruce. Comprobé que $P^+(k)\le J<j$ permite recuperar $a$ de forma única. También que $ak\le 11n/40<n/3$ y que $k\in(n/(6{,}6R),n/(5R)]\subset[n/(8R),n/(4R)]$. Correcto.
- Pérdida con $j\le V$: $k$ es $V$-liso con $K\ge\sqrt n/y\ge n^{2/5}$. Rankin con exponente $1-1/\sqrt L$ da $K\exp(-0{,}4\sqrt L+O(\log L))$. Sumar sobre $a<y\sqrt n$ cuesta un factor $L$. Correcto.
- Pérdida por la celda de $J$: hay dos primos (quizá iguales) en $(J,J']$, y la cota es $n\sum(\sum 1/\ell)^2\ll n(L^{-10}+1/V)\log L$. Correcto. Número de cajas: $O(L)\cdot O(L^{11})$. Correcto.

### §3 · Los dos niveles para la misma clase (el paso que carga el peso)
- **Escalas.** $\alpha$ está en $[R,1{,}1R)$ y $\beta$ en $[N/8,N/4]$, con $N=n/R$, $MN=n=x$ y $N\in(\sqrt n/y,\sqrt n]=[x^{1/2-o(1)},x^{1/2}]$. Se cumplen (2.11) y (5.2) para cualquier $c,\sigma>0$ fijos. Los coeficientes son indicadoras, así que (2.4) vale.
- **Clase.** $a_0\bmod P_I$, con $I=(y,Z]$ acotado, es primitiva porque las prohibiciones son no nulas (y se completan con otras no nulas). La definición 2.6 admite cualquier $I$ acotado, sin exigir $I\subset[1,x^\delta]$ (lo comprobé en el teorema 5.1).
- **Parámetros.** $68\omega+14\delta=249/250<1$, $\omega<1/4$ y $\delta<1/4+\omega$, de modo que 2.8(iv) da $\mathrm{TypeII}^{(1)}[\omega,\delta]$. La "densidad simple" del informe es exactamente $D^{(1)}(x^\delta)$ de la definición 2.1 con $j=k=0$.
- **Siegel–Walfisz para $\beta$.** Lo comprobé línea a línea. Para $Q>L^{2A+10}$ basta la cota trivial $N/\sqrt Q$. Para $Q$ pequeño se descompone $k=l\ell$ con $\ell=P^+(k)>V$, $\log X\ge\sqrt L$ y $Q\le(\log V)^{4A+20}$, así que Siegel–Walfisz clásico se aplica en cada intervalo. Excluir $\ell\mid h$ cuesta $O(\tau(h))$ por cada $l$. Es correcto y uniforme en $R$ y $J$.
- **Primer nivel.** El teorema 2.9 necesita $n^{H}\le\sqrt n\,L^{-B(A)}$, es decir $L/u^2\ge B\log L$, que se cumple eventualmente porque $u\asymp\log L/\log\log L$. La escala SW es $N\ge x^{\varepsilon}$. Correcto.
- **Paso del término coprimo a $|\mathcal B'|/\varphi(m)$.** Solo puede compartirse el primo marcado $p$. El coste es $\ll nL/y$. Correcto.
- **Uniformidad sobre las $O(L^{12})$ cajas.** No está escrita explícitamente (hallazgo 1).

### §4 · Ampliación del soporte de Selberg y densidad de $q[e,d]$
- Primos de la familia por debajo de $q$: en el primer tramo, $T=(H-v)/2<v$ porque $H<3z_0$. En el segundo, la densidad obliga a $p^2\le Y'd$, luego $\log_n p\le(T+\delta)/2\le(1/6+0{,}042)/2<1/6\le v$. Correcto.
- Cierre y densidad $Y$ de los divisores $e>n^T$: $l/(l,e)\mid d/e\le n^\omega$ por ser libre de cuadrados, y $Y'n^\omega=n^\delta$. Correcto.
- El cuadrado de Selberg sobre una familia cerrada por divisores tiene media $1/G_v$ con $G_v=\sum\nu$, y $|\lambda_d|\le\nu(d)/g(d)\le 1+o(1)$. Rehice la inversión y es correcta. Es una cota puntual para cualquier soporte con $\lambda_1=1$.
- Densidad de $m=q[e,d]>n^H$: obliga a $e>n^T$. El lema "si $D$ es $Y$-denso y $l\le YD$, entonces $Dl$ es $Y$-denso" es correcto. Para el segundo paso, $q\le Y[e,d]$ se sigue de $2v\le 2s=0{,}502<H+\delta$. Nivel: $m\le n^{H+2\omega}<x^{1/2+2\omega}$. El mayor primo es $q$, así que no hay colisiones entre distintos $q$ ni con el polinomio inicial, cuyos primos son $\le n^{z_0}$. Hay como mucho $3^{\omega(m')}\le3^u=L^{o(1)}$ pares $(e,d)$ por monomio. Correcto.

### §5 · Peso de la ampliación y la constante 2/3
- La caracterización de "no $Y'$-denso" (algún primo supera $Y'$ por el producto de los anteriores) es correcta en ambos sentidos. La factorización $d=AB$ sobrecuenta, lo que es admisible porque se trata de una cota superior de la pérdida.
- Fórmula de masas $B_0(t'/r)+O(u^2/L)$ y función acumulada normalizada $t'+o(1)$ uniforme: correctas, por $b(x)\to2\ell$ y $r(x+1)b(x)/(2\ell)$.
- Cálculo de $I(t')$, rehecho a mano: $B_0'(x)=b(x-1)\le0{,}5672$ para $x\ge2$, y $1/x$ en $(1,2]$. El corte en $a=(t'-2d_0)/3$ da $0{,}57\log\frac{t'+d_0}{3d_0}+\log\frac43$. Con $t'+d_0\le T+\omega+d_0\le1/6+\delta$ obtengo $0{,}5700\cdot0{,}6586+0{,}2877=0{,}6631<2/3$, lo que concuerda con las 663088 partes por millón del control. La condición $t'\ge T\ge0{,}1245>2d_0=0{,}072$ también se cumple. Conclusión: $G_v\ge(2\ell/r)(T+\omega/3-o(1))$ y $1/G_v\le(r/\ell)/(A_0-v)$, con $A_0=63/125$. Correcto.
- Contraste: con $A_0=1/2$ y $s=1/4$, la integral vale exactamente $2\log2$. El margen nulo es la barrera clásica de $1/4$, lo que confirma que la normalización ($\ell=e^{-\gamma}/2$, $f(3)=\log2/(3\ell)$) coincide con la del lineal estándar.

### §6 · Primer acierto y aplicación
- La identidad $1_{\text{evita }(y,Z]}=1_{\text{evita }(y,n^{z_0}]}-\sum_q E_q 1_{\text{evita }(y,q)}$ es correcta, con los signos bien puestos: inferior menos producto de no negativo por superior.
- $D_H(z_0)=(r/z_0)f(3^+)=(r/\ell)\,2\log2$: correcto, porque $sf_0(s)=\log(s-1)$ en $(2,4]$. Las identidades diferenciales de C-19 §5 son genéricas en $h$ y $v$ (las comprobé con $(sF)'=f(s-1)$).
- Margen: $2\log2-\frac1{A_0}\log\frac{s(A_0-z_0)}{z_0(A_0-s)}=1{,}386294-1{,}383234=0{,}00306>3/1000$. Es fino pero fijo, y todos los restos son $o(1)$ uniformes. Correcto.
- Aplicación a C-17: las posiciones $b\pm pm$ con $p\in S$ no las cubre ninguna clase centrada ni ningún primo $\le y$ (no los hay). La prohibición de $q\in S$ es no nula. Los primos mayores que $n/4$ cubren cada uno como mucho 4 posiciones. Así, $M_>=O(u/t^2)$ y $M\le\log2+o(1)$. Las condiciones $Z\le n^{29/100}$, $Z\le\sqrt X/L^C$ para $X\ge n^{7/10}$ y $\log(n/Z)\gg L$ se cumplen. Correcto, dentro de lo que C-17 corregido exige.

## 5. Hallazgos

1. **[laguna menor] §3, uniformidad en las cajas.** Se suman $O(L^{12})$ aplicaciones de 2.8(iv) y 2.9 con escalas $R$, $J$ que dependen de $n$. La constante implícita es uniforme gracias al convenio de la definición 1.2: si fallara, se elegiría para cada $x$ la peor caja, que es una elección admisible dependiente de $x$ con las mismas constantes fijas de localización ($1/8$, $1/4$, $1$, $11/10$). El texto lo da por supuesto. *Reparación:* añadir esa frase. Comprobado: basta.
2. **[laguna menor] §3, Siegel–Walfisz con $r$ general.** La definición 2.5(ii) pide la cota para $\beta1_{(\cdot,r)=1}$ con todo $r$, y el informe lo hace con $h$ en el papel de $r$ y con $(l,Qh)=1$. Es correcto, pero el término principal "cuenta coprima/$\varphi(Q)$" mezcla dos aplicaciones de Siegel–Walfisz y una del teorema de los números primos sin escribir el error. *Reparación:* escribir $\sum_l[\pi(I_l;Q,\bar l a)-\pi(I_l)/\varphi(Q)]$, cuyo error es el mismo $O((N/l)L^{-B}+1)$. Comprobado.
3. **[cosmético] §5.** La sustitución $t'+d_0\le1/6+\delta$ usa $T\le1/6$, que solo se justifica en §4 a partir de $v\ge z_0$ y $H<1/2$. Conviene citarlo allí.
4. **[redacción] §1.** "La ganancia… aparece a partir de $u>750$" debería añadir que eso corresponde a $\log\log n\gtrsim10^4$, para que no se lea como un umbral práctico.
5. **[dependencia, no objeción]** La prueba es completa *módulo* C-19 §3–§5 (funciones $F$, $f$, (4) con $\lambda$, recursión y pérdida $O(u^3/L)$), C-17 corregido (3)–(7), C-14 y Gorodetsky. Revisé las interfaces que C-20 usa: la cota $b\le0{,}57$, las identidades diferenciales, $|\lambda_d|$, $3^u=L^{o(1)}$, el rango $Z\le n^{29/100}$ y la no nulidad de las clases de $S$. No he vuelto a demostrar esas notas por completo.
6. **[cosmético] Control.** El autotest siembra un solo fallo, el del primer acierto. Sería útil sembrar también una alteración de las constantes (por ejemplo $\delta$ con $68\omega+14\delta\ge1$, o $s=0{,}252$, donde el margen se vuelve negativo) para que el control de parámetros quede probado contra regresiones.

No encuentro ningún error (paso falso), ningún contraejemplo ni ninguna afirmación que exceda lo demostrado.

## 6. Dictamen final

**Sin objeción** al resultado (1) de C-20 ni a su aplicación a C-17 con $Z=n^{0{,}251}$, en el alcance declarado (asintótico, modelo con centro en $(n^{0{,}251},n/4]$ y extremos libres). Las lagunas 1 y 2 se reparan con una frase cada una, y comprobé que las reparaciones bastan. "Sin objeción" no significa "correcto": significa que no encontré grietas en lo que revisé.

Informe separado, como pide AGENTS.md:
- **Auditoría del proyecto y Gate 0:** las huellas coinciden, la repetición reproduce `stdout_sha256` y `script_sha256` del recibo, `check --strict-warnings` da PASS y el autotest detecta su fallo sembrado.
- **lean_gate:** no aplica. No hay declaración Lean para C-20 y no he ejecutado lean_gate. `195-serial.log` se refiere a otros módulos y no sustituye a este juicio.
- **Revisión entre familias:** esta es una revisión de la familia Claude sobre el digest `c5dcbfb6…d9c4`. Falta saber qué familia es la autora; si fuera Claude, esta revisión no cuenta como entre familias.
- **Problema original:** Erdős 688 (i) y (ii) siguen abiertos. C-20 no da ninguna cota para clases arbitrarias.

## 7. Lo que no he comprobado

- Las demostraciones internas de los teoremas 2.8(iv) y 2.9 de Polymath (solo cotejé sus enunciados en v3). Tampoco si la versión publicada difiere de v3.
- C-19 §2 (gran criba) y la recursión completa de C-19 §5, más allá de las identidades y las cotas de interfaz.
- C-17 §3–§5 y C-14 en detalle, en particular la constante $0{,}16974726$ y los términos de segundo orden.
- Las estimaciones de Gorodetsky y de Hildebrand o Saias para $\Psi(X,y)$ en el rango usado.
- Ninguna comprobación numérica de las cotas asintóticas para un $n$ concreto (no existe umbral efectivo).

Recibo del revisor: `recibo_revisor.json` en esta carpeta.
