# Revisión ciega R108 · B-108 «Rigidez conjunta y redondeo de las clases breves»

Revisor: trabajador Orca `task_3490f65758f4`, familia Claude (Anthropic). Fecha 2026-12-26. Tiempo dedicado: unos 45 minutos.

**Digest revisado:** `SHA256SUMS` con SHA-256 `4a0472cea65a86df4d353d1b13077321e72dc88e567139659f464e1c7e2b6793`. Con `sha256sum -c` los 12 ficheros del manifiesto dan OK. Hash de `paquete/informe.md`: `ac8b7073…0c`. Hash de `paquete/verificar.py`: `79e4f9c8…9bf`.

**Material leído:** `.agents/skills/blind-review/SKILL.md`, `enunciado.txt`, `documentacion.txt`, `paquete/informe.md` completo, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `ronda5-capacidad_geometrica.md`, `ronda5-verificar_perfil.py`, `688.md` y `revision-2350.md`. No he abierto `688_estado.txt`, `688_map.tsv` ni `195-serial.log`, aunque están en el manifiesto, porque pueden incluir el veredicto del autor. Tampoco he consultado Kanvas, el chat ni otras revisiones.

**Primer veredicto**, escrito antes de leer los antecedentes (ver `primer_veredicto.md`): «(1) parece el dual habitual con el perfil corregido $g_6$. Hay que comprobar el lema de $Q$, la desigualdad (4), el truncado, el punto fijo de Brouwer y la cota de varianza.»

## 0. Controles mecánicos (Gate 0)

| Control | Resultado |
|---|---|
| `sha256sum -c SHA256SUMS` | 12/12 OK, digest exacto |
| `python3 -I verificar.py --self-test` | Imprime `VIOLATION: cota conjunta r=6, límite 37359/250000` y sale con **10** |
| `python3 -I -O verificar.py` | `CONTROL_OK`, sale con 0. Usa `require` en lugar de `assert`, así que `-O` no cambia nada |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | PASS. `stdout_sha256 = 37090383…5f7` y `script_sha256 = 79e4f9c8…9bf`, **idénticos** al recibo congelado |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. No se suministran constantes |

Las márgenes certificadas son $6{,}8\cdot10^{-7}$ para $r=0$ y $8{,}8\cdot10^{-7}$ para $r=6$. Son estrechas, pero toda la aritmética es racional exacta con redondeo dirigido, así que no hay riesgo numérico.

## 1. Comprobación del enunciado

* **Modelo.** «Una clase completa por primo $n^{c_n}<p\le n$ en $[1,n]$» coincide con `Erdos688Prop`, que asigna una clase $a_p$ a cada primo del rango. Una cobertura exige $h=0$.
* **Constantes de (1).** $G_6=A-6-B=1000{,}94-6-0{,}0630375=994{,}8769625$. En $[0,1]$, $\min g_6=114$ (en $x=0$, fuera del soporte de $T$) y $\max g_6=1426$ (en $[0{,}38;0{,}62]$, fuera de ese soporte). Dentro del soporte, $g_6\ge1426-bu=1419{,}85$. Por tanto $\sum g_6(R_i-H_i)\ge114W-1426h$ y (1) se sigue de (5) con $r=6$.
* **Alcance.** Si hay cobertura, (1) da $c_n\le1/e+(0{,}149446/e+o(1))/\log n$. Mejora la constante de segundo orden de la ronda 5 (0,149654), no cambia el límite $1/e$ y no resuelve ni (i) ni (ii). El informe lo dice: «Las dos preguntas originales siguen abiertas». El enunciado no es vacuo.
* **Observación central (redacción).** (5) es exactamente la desigualdad dual de la ronda 5 aplicada al perfil **único**, continuo, lineal a trozos y no negativo $g_r=f-r-T$, que ya no es cóncavo. La desigualdad (4) es solo una cota superior puntual de $M_{g_r}(t)$, pues $M_{g_r}\le M_r-Q-\varphi$. Lo que se presenta como «rigidez conjunta», «reparto» o «coste común de las filas impares» es, en el fondo, un cambio de perfil dual. En particular, $C<0{,}149446$ se obtiene directamente: $g_6/G_6$ pertenece a la clase del ínfimo que define $C$. El argumento con planes truncados de §2 es correcto, pero no hace falta.

## 2. §1: holgura, identidad (2) y descomposición (3)

* **(2).** Con $d_i-1=R_i-H_i$ se cumple $\sum_P\sum_{i\in P}f_r=\sum_if_r+\sum_i f_r(R_i-H_i)$. Además $\sum_if_r(i/n)=nA_r+O(1)$ y $\sum_PM_r(p/n)=A_rn\sum1/p+N(J_r+o(1))$. El truncado en $\delta$ es válido porque $M_r-A_r/t$ está acotado (la extensión por cero tiene variación finita) y hay $\sim\delta N$ primos por debajo de $\delta n$. Correcto.
* **(3).** Comprobado. Representamos $f=\alpha+\beta x-\sum_a\tfrac{c(a)}2|x-a|$ en $[0,1]$ y usamos que $|y+d-a|+|y-d-a|-2|y-a|=2(d-|y-a|)_+$. La fila reflejada $P^0-d$ es la imagen especular de $P\subset[0,1]$, así que no hace falta extender $f$. No hay nudo en $1/2$, porque la pendiente es 0 a ambos lados. Correcto.
* **Párrafo de $\eta$ y $\kappa$.** Es condicional (Markov sobre $\sum D\le A\kappa N$) y (1) no lo usa. Lo considero correcto como esbozo.

## 3. §2: lema de $Q$, desigualdad (4), integración y certificado

* **Mínimo de $T$ en la red.** $\varphi(v)=\sum_j[(u-v-jt)_++(u-(t-v)-jt)_+]$ es convexa y simétrica respecto de $t/2$, así que su mínimo es $Q$. Para filas impares he comprobado caso por caso el exceso $b(w-d)_+$ con $w=\operatorname{dist}(u,t\mathbb Z)$: solo contribuye el par $j_0=\lfloor u/t\rfloor$, separando $\rho\le t/2$ y $\rho>t/2$. Para $t\ge1/120$ también se cumple $w=\min(u,|u-t|)$, porque $1/120>2u/3$. Correcto.
* **(4).** Para la longitud par vale $D_r\ge(S_k-S_l)_+$ y $\sum T\ge Q$. Para la impar, (3) restringido a los pares (punto a $jt/2$, nudo a $z/2$) del mismo lado da $c_z(d-|z-jt|/2)_+$, y $(d-v)_++(w-d)_+\ge w-v$ con $\sum a\le b$. El par ficticio es legítimo, porque toda fila cabe en $[0,1]$ y por tanto $d\le(1-(k-1)t)/2$, de modo que su término de traslación vale 0. Los coeficientes son por par $(z,j)$, así que no hay doble recuento. Correcto.
* **Cota por cuerdas en `lower()`.** En cada subintervalo, $w$ es afín (los cortes $u$ y $2u$ están incluidos), $S_k-S_l$ es afín (los cortes $z/d$ también) y $-|z-jt|/2$ es cóncava. El mínimo es cóncavo, la cuerda queda por debajo y $\int[\psi]_+\ge\max(0,\int\text{cuerda})$. La selección codiciosa respeta $\text{take}\le c$ y $\sum\le b$. Correcto.
* **$\int_0^1(Q-B/t)=B(\log4u+\gamma-3/2)$.** La he comprobado de forma independiente con `integral_Q.py`, integrando exactamente por tramos con mpmath a 30 dígitos. Con $S=10^7$ tramos obtengo $-0{,}25952334176773326$, frente a $-0{,}25952334176773328$ de la fórmula. Correcto.
* **Cola y logaritmos.** $(120-r)(1+1/M)/(2M)$ procede de $\sum_{j\ge M}1/(2j^2)\le(1/M+1/M^2)/2$. El término $f'(0+)/(4M^2)$ usa $S[0]=6300$ y la variación de pendiente $4f'(0+)$. La cota $\gamma>H_{100}-\log100-1/200$ es válida. Las series de arcotangente hiperbólica tienen resto geométrico y el sentido del redondeo es el correcto en cada aparición. Correcto.
* **Contraste independiente por fuerza bruta** (`fuerza_bruta.py` y `holgura.py`, en coma flotante, sin código del autor). Calculo $M_g(t)$ exactamente en cada $t$ maximizando sobre las fases en que un punto toca un nudo o un extremo, e integro con el punto medio de 300 y de 900 nodos por banda.
  * Perfil $f$ sin corrección: la parte $[1/820,1]$ normalizada da 0,1495184. La parte del autor, descontada su cota de cola, da 0,1495184. Coinciden.
  * Perfil $g_6$: la parte $[1/820,1]$ da 0,1493689. Sumando la cota de cola $7{,}23\cdot10^{-5}$ resulta un coste real $\approx0{,}149441$, **por debajo** de la cota certificada 0,1494451. La diferencia de $\approx4\cdot10^{-6}$ se explica por la parte de la cuerda y la zona $t<1/120$, donde el autor toma $\varphi=0$. El certificado es coherente y casi ajustado, y no promete más de lo que el perfil da.
  * La holgura real $\int_{1/120}^1(M_6-Q-M_{g_6})$ vale $\approx0{,}39992\ge I_6=0{,}39862$, y el mínimo puntual es $\ge0$ salvo ruido de $10^{-11}$.

  Este contraste no es una prueba, pero descarta errores de escala o de signo en el certificado.
* **Cota de $C$.** Es válida y además directa, porque $g_6/G_6$ es admisible. $C<0{,}149446$.

## 4. §3: los pesos con $f(0)>0$ no alcanzan $C$

Lo he comprobado. La dualidad débil contra planes acepta pesos medibles, acotados y no negativos, de modo que $C\le\operatorname{coste}(w')$ aunque $w'$ sea discontinuo. En la banda $j$ con $t>2v$ hay a lo sumo un punto por franja. Las filas cortas pierden $a+O(t)\ge a/2=2s$, así que $M_{w'}\le M_f-2s$ (o $-s$) en medidas $v/j$ (más $v/j$), lo que da $3sv/j$. Para $t<2v$, $M_{w'}\le M_f-s(2v/t-2)$, porque $w'\ge0$ y basta considerar filas completas. El balance $sv\log(1/v)$ domina a $O(sv)$. Correcto en lo cualitativo. Es una afirmación de no optimalidad y no da ninguna cota numérica, como el propio informe declara.

## 5. §4: acoplamiento por longitudes, reparto y redondeo

* **4.1, Brouwer.** Las piezas son correctas: (a) la ley condicionada de la fila $i$ es proporcional a $q_i(a)b_i(a)$; (b) $b_i\ge1-\epsilon/(1-\epsilon)\ge2/3$, porque cada opción de la fila $i$ corta a lo sumo $K$ opciones de cada otra fila y la renormalización es como mucho $1/(1-\epsilon)$; (c) $\Phi$ lleva el conjunto convexo compacto $\{q_i\le2\mu_i\}$ en sí mismo, porque $\mu/b\le\tfrac32\mu$ y $\sum\mu/b\ge1$; (d) $\Phi$ es continua, porque la probabilidad de disjunción es positiva por la regla de la cadena. En el punto fijo, las marginales son exactamente $\mu_i$. Además $\epsilon=O(DK/\log n)\to0$. Correcto.
* **4.2.** Reproduce la construcción de la ronda 5 con átomos de tamaño $O_\rho(1/n)$. Como $2H<p$, los puntos trasladados de una fila caen en una única clase. Con marginales exactas, $P_i=\sum$ de las incidencias $>\beta_n$ de manera uniforme. Correcto.
* **4.3, concentración.** La inclinación conserva la estructura de producto condicionado. La cota de variación total $a\theta$ y el acoplamiento estacionario de Glauber dan $p_j\le\theta\sum_lp_l$ y por tanto $\sum p\le2$. Luego $\operatorname{Cov}(Y_i,Y)\le2\mathbb EY_i$, $\operatorname{Var}_sY\le2\mathbb E_sY$ y $\Lambda(s)\le es^2\mu$. La cola de Bernstein y la unión sobre $\le n^3$ progresiones dan (6). Correcto, con una errata: se escribe $|s|\le1$ para $D'$ y luego se usa $|s|\le1/2$. Ambas versiones funcionan.
* **Redondeo de soluciones fraccionarias, alcance.** §4 **no** redondea la solución fraccionaria de las clases bajas. Construye para las altas una asignación entera disjunta con marginales exactas y un residuo auxiliar $1-1_R$ que no está factorizado en clases. El informe lo declara («falta factorizar la multiplicidad baja en las clases prescritas»).

## Hallazgos

1. **[redacción] Resumen y §2, «rigidez conjunta», «la mejora es de reparto y vale para mezclas de clases».** (5) y (1) son la cota dual ordinaria con un único perfil corregido no cóncavo $g_r=f-r-T$, y (4) es la evaluación de $M_{g_r}$. No hay ningún fenómeno conjunto entre filas más allá de lo que captura un peso. Además, de la mejora total de la cota de $C$ (de 0,149654 a 0,149446), unos $6\cdot10^{-5}$ provienen solo de la cola más fina ($J_0/A<0{,}149594$ sin $T$) y unos $1{,}5\cdot10^{-4}$ de la tienda $T$. Reparación: decir «nuevo perfil dual $g_6$ con coste $<0{,}149446$» y separar las dos fuentes de la mejora. Comprobado: sí, con la fuerza bruta de la sección 3.
2. **[redacción] §2, «Para $C$ se integra … contra cualquier plan».** Es correcto, pero basta con que $g_6/G_6$ sea admisible en la definición de $C$. Reparación: citar la caracterización $C=\inf_w$ de la ronda 5. Comprobado: sí.
3. **[redacción] §4, resumen y final de 4.3: «supera las pruebas de discrepancia por progresiones» y «permite imponer… el coste dual alto».** La comparación con una asignación real solo tiene resolución $(\delta+o(1))N$, así que no distingue nada por debajo de esa escala. La extensión al «coste dual alto» no está detallada (hay que normalizar por $\max g$ y por $K$). Ninguna de las dos cosas es evidencia de que las clases bajas sean realizables. Reparación: indicar la escala $\delta N$ y marcar la extensión como esbozo. Comprobado: sí.
4. **[cosmético] 4.3:** $|s|\le1$ frente a $|s|\le1/2$ para $D'=2eD/n$. Con $Y_j\in[0,1]$ la razón de inclinación es $\le e^{|s|}$ y vale para $|s|\le1$. Sin consecuencias.
5. **[cosmético o lagunas del control automático] `verificar.py`.** El self-test solo estrecha el umbral de $r=6$ en $10^{-5}$, así que no planta fallos en `lower()` ni en el lema de $Q$. El ejemplo con $n=2003$ es un juguete trivialmente disjunto y no ejercita el punto fijo de 4.1. Mi fuerza bruta independiente cubre la primera carencia. Reparación sugerida: añadir un fallo plantado en la selección de coeficientes, por ejemplo permitir $\sum a>b$, y comprobar que el probe lo detecta.

No encuentro ningún **error**, **contraejemplo** ni **laguna** matemática en el paso que sostiene el resultado, que es (4) más el lema de $Q$ más la integración.

## Veredicto final

**Sin objeción matemática** para el digest `4a0472cea65a86df4d353d1b13077321e72dc88e567139659f464e1c7e2b6793`, con las salvedades de redacción 1 a 3. (1) y $C<0{,}149446$ quedan respaldados como cota dual. El control automático se reproduce bit a bit. §3 y §4 son correctos en el alcance que declaran. «Sin objeción» no significa «correcto».

**Por separado:**
- Auditoría del paquete: digest y hashes OK, ficheros sin alterar.
- Gate 0 (`packet_gate.py`): PASS en `run` y en `check --strict-warnings`, `stdout_sha256` idéntico.
- Lean / `lean_gate`: **no ejecutado**. Fuera del encargo, ningún resultado de este paquete está en Lean.
- Revisión entre familias: esta revisión es de la familia Claude, y la convergencia con otras familias queda pendiente.
- Problema original: las partes (i) y (ii) de Erdős 688 siguen **abiertas**. Este resultado solo afina la constante de segundo orden de una cota superior de $\epsilon_n$.

## Lo que no he comprobado

- La derivación del TNP con resto $O(x/\log^3x)$ y su suma por partes, que se toman de la ronda 5.
- La validez del primal de la ronda 5 ($C>0{,}14303$), que aquí no se usa.
- La fórmula de cuantiles de 4.2 en detalle y el paso al límite $\rho\downarrow0$, más allá de cotejarlos con la ronda 5.
- Todas las ramas de `fast()` frente a `center()`. Me apoyo en el probe del autor y en mi fuerza bruta.
- `688_estado.txt`, `688_map.tsv` y `195-serial.log`, que no he leído para preservar la ceguera.

Mi fuerza bruta es en coma flotante y no certifica nada: solo sirve de contraste.

## Ficheros de esta revisión

`primer_veredicto.md`, `recibo_revisor.json`, `integral_Q.py`, `fuerza_bruta.py`, `holgura.py`, `fuerza_bruta_salida.txt` (300 nodos por banda) y `fuerza_bruta_900.txt` (900 nodos por banda).
