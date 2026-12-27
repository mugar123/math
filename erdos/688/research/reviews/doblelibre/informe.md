# Revisión ciega · RC17 · C-17 «El coste de liberar los primos pequeños en la frontera»

Revisor: trabajador Orca task_aa3c20b962f9, Claude Opus (familia Anthropic). Fecha: 26-12-2026, 04:00–04:15 UTC aprox. Dedicación: unos 15 minutos de reloj.

**Digest revisado:** `SHA256SUMS` = `5553ad90936e5bdf2c0b4a74531311fb3d2560b2721ae8eae546de578942210a` (coincide con el del encargo). `sha256sum -c` da OK en los 15 ficheros, también al final de la revisión. Los dos originales de `originales.txt` (`dec.pdf` 067e3084…, `dec.txt` 68568aed…) coinciden con las huellas declaradas. No se ha modificado nada de lo recibido.

**Entradas leídas:** guía `.agents/skills/blind-review/SKILL.md`, `enunciado.txt`, `documentacion.txt`, `originales.txt`, `paquete/informe.md` (C-17, completo), `paquete/verificar.py`, `paquete/gate0_receipt.json`, `nivel-informe.md` y `nivel-alcance.md` (C-19), `frontera_centro-informe.md` y `frontera_centro-alcance.md` (C-14), `revision-2350.md` y los fragmentos citados de `dec.txt` (Gorodetsky, PRSE 155 (2025)): (1.5), (1.6), lema 2.1, lema A.4 y proposición A.5. No he leído `688.md`, `688_estado.txt`, `688_map.tsv` ni `195-serial.log`: no hacían falta para juzgar la prueba y así se reduce la exposición a veredictos ajenos. Tampoco he consultado Kanvas, el chat compartido ni otros textos de investigación.

**Primer veredicto** (guardado en `primer_veredicto.md` a las 2026-12-26T04:05:38Z, antes de leer C-14 y el resto): la cadena del resultado (1) parece correcta si se admiten C-19 (1)–(2) y las piezas citadas de C-14. Faltaba entonces comprobar el segundo orden.

---

## 1. Auditoría del proyecto: controles y huellas

| Control | Resultado |
|---|---|
| `python3 -I -B -O verificar.py --self-test` | código 10, `VIOLATION: rescates 20 2 0 [3] 4`: el ensayo adversario se detecta |
| `python3 -I -B -O verificar.py` | código 0, `CONTROL_OK`; sha256 de stdout `ac97e367…25980` |
| `packet_gate.py run --script <abs>/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`; `stdout_sha256` = `ac97e3674a353a4b82750adeb10202df0598f4e3c70d0ff9af92b7f1e9d25980` y `script_sha256` = `f6045a9d…efb9ae`, **idénticos** al recibo congelado |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; las constantes no se suministran (skipped) |

El verificador usa `check()` con `SystemExit`, no `assert`, así que `-O` no le afecta. Comprueba de forma exacta solo combinatoria finita: que las listas sean disjuntas, que las clases fijas no alcancen las listas, la contabilidad de rescates, el tope de aciertos por primo de la banda en una paridad y la desigualdad $h\ge T_0-C_0+T_+-R$. También comprueba la cota $j!\sum 1/d\ge M^j$. Ninguna estimación analítica queda cubierta, como el propio §6 reconoce. Mi recibo está en `recibo_revisor.json`.

Comprobaciones numéricas propias (`comprobaciones_numericas.py`/`.txt`): $a_*=0{,}298815\ldots$ anula $72d^2-24d+1$ con $d=a_*-1/4$; $A(a_*)=0{,}3394945$, de donde $A(a_*)/2=0{,}16974726$; las dos integrales de coste coinciden con las fórmulas cerradas $1/48$ y $1/16-d/2+3d^2/2$; en C-19, $2\ell=e^{-\gamma}$ con 9 cifras y $\min_{[0,10]}\bigl(B_0(x)-2\ell(x+\lambda/2)\bigr)\approx0{,}016>0$, que respalda (4) de C-19; la cola relativa $\delta_J$ de la serie exponencial tiende a cero.

## 2. Enunciado y alcance (antes de atacar la prueba)

- **Modelo.** Para cada primo $y<p\le n$ hay una clase, con $y=n^{1/u}$ y $\rho(u)=\kappa/L$. Las clases de $Z<p\le n/4$ son todas la de un entero común $0\le b\le n$. Hay dos tramos libres: el bajo, $(y,Z]$ con $Z=n^{1/4}y^{3/4}$, y el alto, la banda $(n/4,n]$. $S$ es el conjunto de primos del tramo bajo que **no** eligen la clase de $b$, de modo que todas sus prohibiciones en distancias son clases no nulas. La definición es coherente y no deja huecos entre tramos: $Z<n/4$, y $p\le n/4$ queda fijo mientras $p>n/4$ queda libre. Los primos $\le y$ no intervienen, en consonancia con la condición estricta $n^\varepsilon<p$ de `Erdos688Prop`.
- **No vacuidad.** El enunciado (1) no es vacío. Para $\kappa>1$ fijo da $h\ge((\kappa-1)/2-o(1))n/L>0$, es decir, no hay cobertura en el modelo. Con $\kappa=1$, (2) da al menos $(0{,}16974726-o(1))\,n\log\log n/\log^2 n$ huecos.
- **Alcance.** Es una obstrucción **dentro de un modelo restringido**: centro común en $(Z,n/4]$ y $b\in[0,n]$. No acota $\varepsilon_n$ en Erdős 688 y el informe lo dice explícitamente al final de §1. La afirmación de que las conclusiones se mantienen si el centro se impone desde $n^{1/4}$ es trivial, porque ese modelo es un submodelo.

## 3. Revisión por secciones

**§2 (criba inicial y su nivel). Sin objeción.** Comparo con el enunciado de C-19 (2): $\mathcal P=S\cap(y^2,Z]\subset(y,n^{3/10}]$, $X=n/3$ en la dirección larga (siempre $\max(b,n-b)\ge n/2$), y prohibiciones no nulas, que coinciden con la precisión 1 del alcance de C-19. Para $q=p$ no hay acierto porque $pm\equiv0$. Los primos de $(y,Z]\setminus S$ y los fijos de $(Z,n/4]$ no dividen a $pm$, y C-19 admite prohibir solo una parte de las clases. Con $|\mathcal B|\gg (n/L)D^2\kappa M_>$, gracias a $\rho(u-\log_y 3p)\ge\rho(u-2)$ y a (3), quedan al menos $c(n/L)(t^2/u^2)M_>-O(n/L^4)$ supervivientes. Cada primo $p>n/4$ cubre como mucho $\lceil n/p\rceil\le4$ posiciones, así que $M_>=O(u^2/t^2)=o(1)$ y, por Mertens, $M\le\log2+o(1)$. He auditado la criba de C-19 en su estructura. La recursión de Buchstab de tipo Rosser satisface las identidades $-U_h'=D_{h-a}/a$ y $-D_h'=U_{h-a}/a$, que he comprobado derivando. El nivel $n^H\le\sqrt n/L^C$ se cumple porque $y^{-1/400}\le L^{-C}$. El parámetro $s=2+r/(400z)>2$ da $D_H(z)\gg r^2$, y la pérdida $O(u^3/L)=o(r^2)$. No he rehecho la gran criba bilineal de C-19 §2 línea a línea (véase «No comprobado»).

**§3 (uniformidad de prefijos, suma sobre productos, término exponencial).** Las distancias $dm$ son impares. La parte $y$-rugosa de $dm$ es exactamente $d$, de modo que no se repiten ni coinciden con la lista original: $d$ primo con $m=1$ da como mucho $n^{3/10}<n/4$. Las clases fijas y los primos de $(y,Z]\setminus S$ no las alcanzan. Para $q\in S$ con $q\nmid d$ se prohíbe una clase reducida de $m$. La cota de unión con (1) de C-19 en módulos primos $q\le Z\le\sqrt X/L^C$ es correcta y su término principal es $\text{recuento}/(q-1)$, porque todo liso es coprimo con $q>y$. El error total $O(n L^{-4})$ se obtiene porque $\sum_{d\in\mathcal D}1/d\le\prod_{p\in S}(1-1/p)^{-1}=O(1)$. Prefijos: para $z\ge\epsilon$ basta Hildebrand o (1.6)+A.5, con $|v-v_d|\le u\log(1/\epsilon)/L$ y $r(v)=O(\log u)$. Para $z<\epsilon$, la monotonía da un error $\le\epsilon\,(n/d)\rho(v_d)$, que es **multiplicativo** sobre $\Omega$, como se requiere. Término exponencial: $\rho(v_d)\ge\rho(u-j)$ porque $\log_y d\ge j$, y cada multiconjunto aparece como mucho $j!$ veces. La cola $x\sum_{j>J}C'^{j-1}/j!$ se compara con $e^x-1\ge x$, por lo que el error sigue siendo relativo cuando $DM\to0$. Los términos $p>y^2$ dominan $e^{DM}-e^{DM_0}\ll DM_>=o(D^2M_>)$. No hay circularidad: $M<1$ sale de §2, y $\Omega=O(1)$ y $M=o(1)$ se deducen después. **Hallazgo 1** (abajo).

**§4 (paridad, (6) y (7)). Sin objeción.** La cuenta $h\ge T_0-R+T_+-C_0$ es correcta: todas las posiciones están a distancia impar, y la capacidad por paridad de la banda es $C_0=\pi(n)+\pi(n/2)-2\pi(n/4)$ (2 por primo en $(n/4,n/2]$ y 1 por encima). La cota (6) se sigue de la cota de unión para lisos y de Brun–Titchmarsh (Montgomery–Vaughan), con $\log(n/q)\gg L$. La absorción en $\Omega\ge\kappa DM$ con $D\to\infty$ es correcta. He comprobado la cuenta $(2L/n)(T_0-C_0)=\kappa-1+2(1/4-a)_++o(1)$ en los dos regímenes $a\gtrless1/4$. Con (5) se obtiene (1).

**§5 (segundo orden y geometría de los centros). Sin objeción.** Con $S\ne\varnothing$, las plazas de la banda que se gastan en $T_+$ o en posiciones rescatadas por $S$ se cuentan correctamente como «no usadas para la lista original»: $C_0-T_0+R+h=O((w+e)n/L)$. La lista original solo se usa como cota superior por prefijo. He verificado en exacto y en numérico las integrales $1/48$ y $1/16-d/2+3d^2/2$, así como la raíz simple $d_-=(2-\sqrt2)/12$. Por eso la pérdida en el centro es **lineal**, $a\ge a_*-O(w+e)$, y en $F_*$ cuesta $O((w+e)e)$, que se absorbe en $(2+O(e))w$ y en $O(e^2)=o(1/L)$. La división de casos en $w=\sqrt e$ es correcta: $e^{3/2}=o(1/L)$ porque $t^{3/2}=o(L^{1/2})$, y al dividir por $1+\delta$ no se pierde el término $F_*$ ni el factor de $\Omega$. Valores: $A(a_*)/2=0{,}16974726$ y $M=O(1/L)$ si $h=O(nt/L^2)$. Las citas externas de C-14 cotejadas con `dec.txt` son exactas: (1.6) exige $\pi(x)=\mathrm{Li}(x)(1+O(e^{-(\log x)^a}))$ en el rango $\log y\ge(\log\log x)^{1/a+\epsilon}$. Con $a=1/3$, como fija el alcance, el error clásico basta y $\log y=L/u$ cumple el rango. **Hallazgo 2.**

**§6 (controles).** La descripción es fiel al código (véase el apartado 1).

## 4. Hallazgos

1. **[gap, menor y reparable] §3, rango de $X$.** Con $d\le n^{3/10}$ y $z=\epsilon$, $X=\epsilon n/d$ queda por debajo de $n^{7/10}$, fuera del rango enunciado en (1) de C-19 («uniformemente en $n^{7/10}\le X\le n$»). El texto afirma que la prueba de C-19 §2 «sirve literalmente» para $X\ge n^{0,69}$. Es plausible, porque los únicos requisitos que veo son $\sqrt X\ge Z L^C$ y $X^{2/5}/y\to\infty$, pero no es la premisa revisada. La alternativa $\epsilon=1/L$ tampoco evita el problema, ya que da $X\ge n^{7/10}/(2L)$. **Reparación:** sustituir $n^{3/10}$ por $n^{0,29}$ en la definición de $\mathcal D$. Todos los usos siguen valiendo: $y^{2J}\le n^{0,29}$ para $J$ fijo o de crecimiento lento, $p\le Z=n^{1/4+o(1)}\le n^{0,29}$ y $\sum1/d=O(1)$. Además $X/2\ge\epsilon n^{0,71}/2\ge n^{7/10}$ para $n$ grande, de modo que se aplica C-19 (1) tal como está enunciado, también al dividir por dos. *Comprobada: sí.*
2. **[wording] Citas.** C-17 §2 hereda de C-14 «$D=t+u+o(u)$», enunciado allí solo para $\kappa=1+O(t/L)$. La extensión a $\kappa$ en un compacto es inmediata porque $\log\kappa=O(1)$, pero conviene decirlo. C-14 §2 menciona $a=1/2$ en (1.6), y eso exigiría una constante 1 en el error clásico. La versión correcta es la del alcance ($a=1/3$), y C-17 debería citarla así.
3. **[wording] §1, frase sobre $\kappa=1$.** «para $\kappa=1$ y cualquier elección de las clases» debe leerse como «cualquier elección **dentro del modelo** (centro común $0\le b\le n$ en $(Z,n/4]$)». Recomiendo escribirlo así para que no se lea como un enunciado sobre Erdős 688 sin restricciones.

No encuentro errores (pasos falsos) ni contraejemplos.

## 5. Dictamen

**Sin objeción a la propuesta completa una vez incorporada la reparación del hallazgo 1**, que he comprobado y que basta. Los hallazgos 2 y 3 son de redacción. «Sin objeción» no significa «correcto». El resultado es condicional en C-19 (1)–(2) y en C-14 §2–§4, que he auditado en enunciados, hipótesis y pasos principales pero no he rehecho por completo.

Separación pedida:
- **Auditoría del proyecto:** las huellas coinciden; el auto-test detecta la alteración; la reejecución coincide byte a byte con el recibo congelado; `packet_gate check --strict-warnings` da PASS.
- **lean_gate:** no aplicable y no ejecutado. El paquete no contiene Lean, y Lean corresponde al orquestador.
- **Revisión entre familias:** esta es una revisión de la familia Anthropic sobre el digest `5553ad90…210a`. Hacen falta otras familias sobre el mismo digest, o sobre una revisión nueva si se incorpora la reparación.
- **Estado del problema original:** Erdős 688 (i) y (ii) siguen abiertos. C-17 solo descarta coberturas del modelo restringido con $\kappa>1$ fijo, y también con $\kappa=1$ por el término de segundo orden.

## 6. No comprobado

- La gran criba bilineal de C-19 §2 (descomposición en árboles, cajas y franjas, pérdida $O(L^6)$), revisada solo en estructura y exponentes. La constancia de los coeficientes $L^{o(1)}$ de los polinomios de criba.
- El cálculo de $B_0(x)=(x+1)(F_0+f_0)(x+1)$, comprobado solo numéricamente en $[0,10]$, junto con su cola por la oscilación.
- Los desarrollos de segundo orden de C-14 (2)–(4) con resto $o(1/L)$ más allá del cotejo de (1.6), A.4, A.5 y el lema 2.1 con la fuente y de la comprobación del rango y de $K(s)=1+(\gamma-1)s+O(s^2)$.
- La extensión a $X\ge n^{0,69}$ que afirma el texto: la evito con la reparación en lugar de verificarla.
- No he leído `688.md`, `688_estado.txt`, `688_map.tsv` ni `195-serial.log`.
