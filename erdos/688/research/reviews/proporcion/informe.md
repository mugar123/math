# Revisión independiente · B-126 «Restricción con pesos y liberación simultánea»

Revisor: trabajador R126 (familia Claude, Opus 5.6), sesión de Orca `orca_session_id:13802477-f56a-4dba-9e2a-548a204c9219`.
Fecha: 26 de diciembre de 2026. Tiempo empleado: unos 50 minutos.
Encargo: revisión matemática ciega del paquete congelado, sin auditoría de proyecto, sin `lean_gate` y sin contacto con otras revisiones del mismo resultado.

## 0. Paquete y digest

Paquete congelado: `/workspace/Erdos688/.jobs/revision_proporcion/`.

* `SHA256SUMS` tiene digest SHA-256 `401038513d12137f66566abdf07b8a9c4bbe377ac07ca940aa4dd3fdf4c0b70b`, que coincide exactamente con el indicado en el encargo.
* `sha256sum -c SHA256SUMS` da `OK` en las doce entradas del manifiesto, incluidas `paquete/informe.md` (`32ff9bfd…aca9`), `paquete/verificar.py` (`270bc22b…63cc`) y `paquete/gate0_receipt.json` (`05f54dd5…8520`).

Leídos: la guía `.agents/skills/blind-review/SKILL.md`, `enunciado.txt`, `documentacion.txt`, `reparar-informe.md` (en adelante UR), `reparar-alcance.md`, `revision-2350.md`, `paquete/informe.md`, `paquete/verificar.py`, `paquete/gate0_receipt.json`. No he leído ningún otro material de investigación del proyecto, ni Kanvas, ni chat, ni historial del ítem. Mi veredicto previo a toda ejecución está fechado en `veredicto_inicial.md` de este mismo directorio.

## 1. Reejecución del control y de las puertas

| Comprobación | Resultado |
|---|---|
| `python3 -I verificar.py` desde un directorio ajeno al del autor | `CONTROL_OK 9455`, código 0 |
| SHA-256 de su stdout | `7a314de277006a874652358996c81e4d1e72c53047695f5d1e88d2168f6ecf66` |
| `stdout_sha256` del recibo congelado | **idéntico**; también coinciden `script_sha256`, `exit_code`, `stdout_bytes` (87) y `stdout_tail` |
| `python3 -I verificar.py --self-test` | `VIOLATION: parábola 6 3 5 3 1 3/4`, código 10 (el fallo plantado se detecta, como dice §6) |
| `packet_gate.py run --script … --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS (0 error(s), 0 warning(s))`, recibo en `recibo_revisor.json` |
| `packet_gate.py check --packet-dir … --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; `constants` se salta por no haberse declarado |

Mi recibo sólo difiere del congelado en `wall_seconds` (0,868 frente a 1,028). La reproducción es byte a byte.

Sobre la calidad del verificador: las decisiones usan `Fraction` y `isqrt`, es decir aritmética exacta; los fallos se señalan con `print` y `SystemExit`, no con `assert`, de modo que el control sigue siendo efectivo bajo `python -O`; no hay constantes cocinadas ni rutinas que devuelvan éxito por omisión. La cuenta 9455 es exactamente $\sum_{j=1}^{30} j^2$, coherente con el rango $2\le n\le 31$ declarado. El recorrido de residuos es completo.

## 2. Comprobación del enunciado antes de la prueba

El enunciado de Formal Conjectures define $\varepsilon_n$ como el supremo de los $\varepsilon$ para los que existe una elección de clases $a_p$, para los primos $n^\varepsilon<p\le n$, que cubre todo $[1,n]$. Dos puntos que sí he verificado y que el informe usa sin decirlo explícitamente:

* El conjunto $\{\varepsilon:\text{Erdos688Prop }n\,\varepsilon\}$ es un conjunto inferior: si vale para $\varepsilon$ vale para todo $\varepsilon'<\varepsilon$, porque $(n^{\varepsilon},n]\subseteq(n^{\varepsilon'},n]$ y las mismas clases sirven. Por eso «aproximar el supremo desde abajo» con un corte $y$ que sí cubre es legítimo.
* Está acotado superiormente por $1$ (para $\varepsilon\ge1$ no hay primos en el rango y $m=1$ queda sin cubrir), de modo que el supremo existe.

El objeto que B-126 acota es $\liminf \varepsilon_m/\varepsilon_n$ con $n/m\to t>1$, es decir una **regularidad** de la sucesión $\varepsilon_n$ frente a cambios acotados de escala. No es ninguna de las dos partes del problema de Erdős, y el informe lo dice sin ambigüedad en §6 («No se resuelven I ni II»). Tampoco es vacuo: no hay cota trivial en esta dirección, porque al restringir una cobertura de $[1,n]$ a un bloque de longitud $m$ hay que **descartar** todos los primos de $(m,n]$, y el enunciado no ofrece de oficio ningún sustituto para ellos; cualquier $s>0$ es información nueva, y $s\to1$ cuando $t\to1$ es una afirmación fuerte.

## 3. Sección 1 · Regla finita, atribuciones y paso al límite

Reconstruí la cadena completa y la encuentro correcta. Los puntos de carga, en orden:

1. **Tirar hacia atrás por una progresión.** Con paso $k$ fijo y $k<y$, todo primo original $p>y$ cumple $p\nmid k$, luego la preimagen de la clase $a_p$ es una clase módulo $p$ en los índices $1..m$. Correcto, y $N_p\in\{\lfloor m/p\rfloor,\lceil m/p\rceil\}$ sin excepción.
2. **Orden de las operaciones.** La atribución disjunta se hace *después* de descartar los primos $p>m$ y sólo entre los primos retenidos; si se hiciera antes, un punto atribuido a un primo descartado se convertiría en hueco sin estar contado. El informe respeta ese orden («los huecos al retirar los primos grandes son a lo sumo la suma izquierda sin $s_0$; para cada primo retenido el número de posiciones atribuidas disjuntamente es a lo sumo $N_p$»). Con ello la configuración sobre $[1,m]$ es exactamente la hipótesis de UR §3 con $n$ sustituido por $m$ y corte $y$.
3. **Dirección de las desigualdades.** $k_p\le N_p$ y $(1-s)^{N_p}\le(1-s)^{k_p}$: usar $N_p$ da una **cota inferior** de la probabilidad de liberar, que es el lado conservador. El recuento de huecos $h\le\sum_{m<p\le n}N_p$ sobrecuenta los puntos cubiertos también por un primo retenido, otra vez del lado conservador.
4. **Parte positiva al final.** (2) es una desigualdad entre esperanzas sobre la elección aleatoria de la progresión. Como $sh-\sum_p[(1-s)^{N_p}-E]$ tiene esperanza negativa, existe una realización con valor negativo; sólo entonces se aplica UR (4) y se toma $[\,\cdot\,]_+$. No hay intercambio ilegítimo de esperanza y parte positiva, y la aleatoriedad de la progresión y la de los primos nuevos están correctamente anidadas.
5. **Sustituir $\sum_p[(1-s)^{N_p}-E]_+$ por $\sum_p(1-s)^{N_p}-E\pi(m)$** es válido porque hay a lo sumo $\pi(m)$ sumandos.
6. **$E N_p\le\min(1,B)$ para los descartados.** Depende de que $p>m$ implique $N_p\in\{0,1\}$; es cierto y el informe lo usa sin subrayarlo. Para los retenidos el truncado análogo es $\min(1,B-h)$ sobre la probabilidad de clase larga, también correcto.
7. **Reescritura del test.** $R_s(x,B)=u^h(1-s\min(1,B-h))$ es exactamente $\mathbb E u^{N_p}$ acotado, y comprobé la identidad $G/s=\Phi(s)+\int_0^1u^h(1-q)\,dx$ usando $\int_0^1u^{\lfloor 1/x\rfloor+1}dx=\sum_{j\ge1}u^{j+1}/(j(j+1))=1-s+s\log s=s\Phi(s)$, que es la serie (6) de UR reindexada. La identidad es exacta, no aproximada.
8. **Cortes móviles.** $z=y^s$ da $s_0\to s$ por Mertens y $E=o(1)$, y ambos necesitan $z\to\infty$, es decir $\log y\to\infty$. Esto no es circular: UR §5 prueba $\varepsilon_nL\to\infty$ (con el argumento del centro $c=\lceil n/2\rceil$) y $\limsup\varepsilon_n\le1/e$, de donde $y\to\infty$ y $y=n^{1/e+o(1)}=o(m)$. La comparación suma–integral usa sólo que los primos de $(am,bm]$ pesan $b-a$ tras dividir por $Q_m=m/\log m$ para $0<a<b\le t$ fijos, válido porque $\log(am)\sim\log m$ con $t$ fijo; la cola $x<\eta$ se pierde con coste a lo sumo $\eta$, y los integrandos son continuos a trozos con un número finito de fronteras en $x\ge\eta$. Finalmente $\log z/\log m=s(1+o(1))\varepsilon_n\log n/\log m\to s\varepsilon_n$ porque $\log n/\log m\to1$ con $t$ fijo.

**Sin objeciones en §1.** Dos observaciones de redacción, no de fondo, en §7 de este informe.

## 4. Sección 2 · Bloques y progresiones de paso fijo

* $B_k=\lceil k/x\rceil/k$: la suma de los $k$ bloques es la cuenta de la clase en $[1,km]$, a lo sumo $\lceil km/p\rceil$. Correcto.
* $C_k=H_{k-1}+(t-k)/k$: rehíce la integral con $\lceil k/x\rceil=1+\sum_{j=1}^{k-1}\mathbf 1_{x<k/j}$ para $x>1$ y obtengo exactamente ese valor. También confirmo $B_k\le1$ en $x>1$, de modo que el truncado no actúa en el lado del coste.
* Proporción máxima de clases largas $\lceil kf\rceil/k$: la cuenta total es a lo sumo $kh+\lceil kf\rceil$, luego a lo sumo $\lceil kf\rceil$ bloques son largos. Correcto, y es justo lo que verifica la rama `bloques` del script.
* Equivalencia bloques/progresiones de paso $k$: coinciden las sumas, los valores sólo pueden ser dos consecutivos, luego coincide la distribución. Requiere $p>k$, condición que el script impone explícitamente y que en el límite se cumple porque $p>y\to\infty$ con $k$ fijo.
* $\int_0^1u^h(1-\lceil kf\rceil/k)dx\to\gamma$ cuando $k\to\infty$, $s\to0$: el error por el redondeo es a lo sumo $1/k$ y $\int_{1/(h+1)}^{1/h}(1-f)dx=1/h-\log(1+1/h)$, cuya suma es $\gamma$. Verifiqué la primitiva y la telescópica.
* La salvedad para $t$ entero aproximado por debajo (usar $k<t$ o el test parabólico) es necesaria y está puesta.

**Sin objeciones en §2.**

## 5. Sección 3 · Cerca de uno, y la obstrucción

* **Los intervalos $I_h$ están bien colocados.** Como $\max\{(1-d)/h,\,t/(h+1)\}\ge t/(h+1)>1/(h+1)$, se tiene $I_h\subset(1/(h+1),1/h)$ y por tanto $\lfloor1/x\rfloor=h$ en todo $I_h$; son disjuntos. Este punto es el que más fácilmente podría fallar y no falla: la cota $t/(h+1)$, y no $1/(h+1)$, es la que lo garantiza.
* **La exclusión de dos bloques largos** es correcta: $x>t/(h+1)$ da a lo sumo $h+1$ aciertos en $[1,n]$, $x>(1-d)/h$ da a lo sumo $h$ en la intersección $[n-m+1,m]$ de longitud $2m-n$, y dos bloques largos obligarían a $\ge 2(h+1)-h=h+2$ aciertos en $[1,n]$. De ahí $q\le1/2$ y la ganancia $su^h/2$.
* **$|I_1|=d$ exactamente para $d<1/3$**: $1-d\ge t/2$ equivale a $d\le1/3$, con lo que la condición del informe es la justa, no una elección cómoda. Y $|I_h|\le d/h$ para $h\ge2$ da $O(du^2)$.
* **El coeficiente $11/6$.** Con $\Phi(1-u)=u^2/2+2u^3/3+3u^4/4+\cdots$, la ecuación $u^2/2+2u^3/3+du/2+O(u^4)=d$ y la sustitución $u=\sqrt{2d}+ad$ anulan el orden $d^{3/2}$ con $a\sqrt2+\tfrac{4\sqrt2}{3}+\tfrac{\sqrt2}{2}=0$, es decir $a=-\tfrac43-\tfrac12=-\tfrac{11}6$; sin el sumando $du/2$ queda $a=-4/3$. Reproduje el cálculo símbolo a símbolo y además numéricamente (§8). Los términos $h\ge2$ y $u^4$ entran como $O(d^2)$ en la ecuación, es decir $O(d^{3/2})$ en $u$ por la derivada de orden $\sqrt d$: el término de error declarado es el correcto y no esconde los sumandos omitidos.
* **La obstrucción.** Es el pasaje más delicado y lo doy por bueno. La cadena: para $d<1/3$ toda progresión de $m$ términos dentro de $[1,n]$ tiene paso $1$, luego es un bloque; el punto $m$ pertenece a todos los bloques, de modo que el máximo por primo descartado es $1$ y el coste límite es exactamente $d$, no mejorable; para $x<1$ con $hx<1-d$ caben $h+1$ aciertos en la intersección común y no hay ganancia; queda la banda de anchura $\le d/h$, que para $h\ge2$ aporta $O(du^2)$; y en $h=1$ el argumento de las dos parejas $\{b,b+p\}$ y $\{D+1,D+1+p\}$ da $M_b\ge A((b-1)/D)$ con $A(v)+A(1-v)\ge1$, luego $\int_0^1A\ge1/2$ y la ganancia es a lo sumo $du/2+O(du^2)$. Comprobé las dos pertenencias de parejas a bloques (la primera para $0\le a\le b-1$, la segunda para $D+1-b\le a\le D$) y la complementariedad. El uso de la función monótona $A$ para evitar cualquier hipótesis sobre primos en intervalos cortísimos es correcto y es la parte más cuidada del argumento: la suma inferior difiere de la integral en a lo sumo $1/J$ por monotonía aunque la ley dependa de $n$, y cada parte pesa $d/J+o(1)$ con $J$ fijo.
* **El alcance de la obstrucción está bien declarado.** Cubre «cualquier ley de bloques con maximización por separado sobre los residuos de cada primo», que es exactamente la forma de (2), e incluye por tanto al peso parabólico de §4. Excluye explícitamente elegir la ley tras mirar la cobertura y mejorar la reparación. No he encontrado ninguna lectura del texto en la que la obstrucción se afirme más ancha de lo demostrado.

**Sin objeciones en §3.**

## 6. Sección 4 · Peso parabólico, y Sección 5 · cortes móviles

* **$M(r)$.** La cota «toda suma de $g$ sobre una retícula de paso $r$ es a lo sumo $M(r)$» es correcta: los puntos del soporte son consecutivos, $\sum_i g(w_i)=\tfrac32l-6\sum(w_i-\tfrac12)^2$, y el mínimo de la suma cuadrática para $l$ puntos equiespaciados es $r^2l(l^2-1)/12$, alcanzado al centrar la media en $1/2$. Que los puntos centrados puedan salirse de $[0,1]$ no rompe nada, porque sólo se suman los del soporte y los demás aportarían valores negativos en la forma cuadrática.
* **La forma de serie.** $\varphi(l)-\varphi(l-1)=\tfrac32(1-l(l-1)r^2)$, decreciente en $l$, luego el máximo es la suma de los incrementos positivos: la igualdad $M(r)=\tfrac32\sum_{j\ge0}[1-j(j+1)r^2]_+$ es exacta. La rutina `envelope` del script localiza el mismo argmax (el menor $l$ con $l(l+1)p^2\ge D^2$ es el mayor $l$ con $(l-1)lp^2<D^2$); he comprobado esa equivalencia.
* **De $M$ a $B_T$.** Integrar primero la coordenada interna de los intervalos de longitud uno convierte la probabilidad en una suma de $g$ sobre una retícula de paso $p/D$; de ahí $\mathbb EN_p\le mM(p/D)/D=B_T(x)$ con $x=p/m$, $T=D/m$. El script comprueba esta desigualdad en aritmética exacta para todos los residuos y todos los arranques enteros.
* **$C^*$.** Rehíce la integral en $r=x/T$ (intervalo de longitud exactamente $1$, de $1/T$ a $1/T+1$) y obtengo término a término $\tfrac32+\sum_{j\le J}1/\sqrt{j(j+1)}-\tfrac{3J}{2T}+\tfrac{J(J+1)(J+2)}{6T^3}$, idéntica a la del informe. Con $J=T+O(1)$ los dos últimos tienden a $-3/2$ y $1/6$, y $\sum_{j\le J}1/\sqrt{j(j+1)}=\log J+\gamma-\Delta-\tfrac16+o(1)$, de donde $C^*=\log t+\gamma-\Delta+o(1)$. El $-1/6$ de la definición de $\Delta$ está puesto precisamente para cancelar el $+1/6$ de la cola: es una definición ajustada, no un ajuste a posteriori ilegítimo, pero conviene leerla con cuidado porque $\Delta$ **no** es la serie $\sum(1/j-1/\sqrt{j(j+1)})$ a secas.
* **La cota decimal $\Delta>0,39$** está certificada con rigor: `isqrt(10^{24}/(j(j+1)))+1\ge 10^{12}/\sqrt{j(j+1)}$, luego cada sumando se minora correctamente, y los mil primeros sumandos de una serie de términos positivos minoran la serie. El margen reportado es $\approx1{,}02\cdot10^{-3}$. Mi cálculo independiente da $\Delta\approx0{,}39152$.
* **$1\le rM(r)\le1+\tfrac12(1+r)r^2$.** La cota superior se comprueba en el script (`cola`) y la verifiqué por el camino del informe ($v=lr\le1+r$, $3v/2-v^3/2\le1$ por $(v-1)^2(v+2)\ge0$). La cota inferior se justifica por promedio ($\int g=1$) pero **no** se comprueba en el script; la he comprobado yo por separado (§8). No es necesaria para la validez de ninguna cota, sólo para el discurso comparativo.
* **El paso al límite $T\to\infty$, $s\to0$** de la ganancia a $\gamma$ es legítimo: el integrando está acotado por $1$ en $(0,1)$ y converge puntualmente a $1-f$ porque $B_T(x)-1/x=O(x/T^2)$, de modo que basta convergencia dominada, sin necesidad de uniformidad en $s$.
* **El orden de límites es el correcto y está declarado.** Primero $n\to\infty$ con $t$ fijo, lo que produce un $s(t)$ admisible; después $t\downarrow1$ o $t\to\infty$ como desarrollo de $s(t)$. El resumen lo dice («tomando primero el límite en los tamaños»), §4 lo instrumenta con el margen $\eta$ fijo en $1/s=\log t+\log\log t+1-\Delta+\eta$, y §5 advierte que el desarrollo de §3 no da tasa uniforme si $d$ decrece con el tamaño. Esta es la trampa habitual de este tipo de enunciados y aquí está evitada explícitamente.
* **§5.** El coste normalizado $\log m\sum_{m<p\le n}1/p+\pi(n)/(kQ_m)=(1+o(1))\log t$ sale de $\mathbb EN_p\le 1/k+m/p$ y de la suma parcial de $1/p$; la contribución de los extremos es $O(1)$ tras multiplicar por $\log m$, y $\pi(n)/(kQ_m)\to t/k\le 1+o(1)$ está acotada, de modo que el $(1+o(1))$ sólo es legítimo porque $\log t\to\infty$, como ocurre. Con $z=y^{\lambda/\log t}$ el lado izquierdo normalizado es $\le\lambda+o(1)$ y el derecho $\ge F(s_0)-o(1)\to1$ por UR (6) con $N_p\le\lceil m/p\rceil$ y uniformidad en $s$, que UR sí afirma. La dicotomía por subsucesiones según si $\log y/\log t$ diverge o queda acotada es correcta y necesaria, y en el caso acotado basta $\varepsilon_m\log m\to\infty$ porque entonces $\varepsilon_n/\log t\asymp1/\log n$. El caso $n/m\to1$ se despacha bien: $\pi(n)-\pi(m)=o(Q_m)$.

**Sin objeciones en §4 ni §5.**

## 7. Hallazgos

Ninguno es un error ni una laguna. Los registro como cosméticos o de redacción.

1. **[cosmético] §1, $E N_p\le\min(1,B)$ para los descartados.** El truncado por $1$ es correcto porque $p>m$ fuerza $N_p\in\{0,1\}$, pero el texto no lo dice; un lector que lea $\min(1,B)$ como un simple recorte podría dudar de si se está infravalorando el coste. Reparación: añadir media frase. (Comprobado: no afecta a ninguna cota.)
2. **[cosmético] §1, orden de la atribución.** Conviene decir expresamente que la atribución disjunta se hace sobre los primos **retenidos** y **después** de descartar los grandes. El texto lo implica en el orden de las frases y la cuenta es la correcta, pero es el punto donde un lector apresurado puede reconstruir mal el argumento.
3. **[cosmético] §4, definición de $\Delta$.** $\Delta$ lleva restado $1/6$ respecto de la serie natural; como la serie natural vale $\approx0{,}55819$ y $\Delta\approx0{,}39152$, citar «$\Delta>0{,}39$» fuera de contexto se presta a confusión. Reparación: en el resumen, recordar la resta.
4. **[cosmético] cota inferior $rM(r)\ge1$ no verificada por el script.** Es la única de las desigualdades explícitas de §4 que no pasa por `verificar.py`. La he comprobado yo en el rango $2\le n\le60$ (§8) y la prueba escrita por promedio es correcta. No afecta a ninguna conclusión; sólo al comentario comparativo del final de §4.
5. **[redacción] alcance de «óptimo».** El informe dice «El coeficiente nuevo es óptimo para el modelo de recuento por primo del §3» y en §4 «No se afirma que la parábola sea óptima». Ambas formulaciones son exactas respecto de lo demostrado. Señalo sólo que al citar el resultado fuera del paquete conviene arrastrar siempre la coletilla del modelo, porque «óptimo» a secas sería falso como afirmación sobre $\varepsilon_n$.
6. **[cosmético] §6 y $a\in[0,D]$ frente a $a\in[0,D-1]$.** La obstrucción de §3 usa $D+1$ arranques enteros y el peso parabólico de §4 reparte masa sobre $[0,D]$ con $\lfloor V\rfloor\in\{0,\dots,D-1\}$ salvo en un punto de medida nula; el script usa $D$ pesos. Es consistente y sin consecuencias, pero son dos convenios en el mismo texto.

No he encontrado ningún contraejemplo, ningún paso falso ni ninguna laguna reparable pendiente.

## 8. Controles numéricos propios (independientes del script del autor)

Script: `control_revisor.py` en este directorio, ejecutado con `python3 -I`. Salida en `control_revisor.out`.

**8.1 Cota parabólica fuera del rango del autor.** Repetí la desigualdad $\mathbb EN_p\le mM(p/D)/D$ en aritmética racional exacta para $2\le n\le40$, $1\le m<n$, $2\le p\le n$ y todos los residuos: **20540 casos, 0 fallos**, frente a los 9455 casos ($n\le31$) del autor. En el mismo barrido comprobé la cota de cola $rM(r)\le1+\tfrac12(1+r)r^2$ y, además, la cota inferior $rM(r)\ge1$ que el script del autor no comprueba: también sin fallos.

**8.2 Fórmula cerrada de $C^*$.** Comparé la expresión cerrada de §4 con la integración numérica directa de $\int_1^tM(x/T)/T\,dx$:

| $t$ | numérica | cerrada | $\log t+\gamma-\Delta$ |
|---|---|---|---|
| 1,5 | 1,500000000000 | 1,500000000000 | 0,589561 |
| 2 | 1,500000000000 | 1,500000000000 | 0,877243 |
| 3 | 1,582105312419 | 1,582106781187 | 1,282708 |
| 5 | 1,935267564530 | 1,935280206245 | 1,793534 |
| 10 | 2,547273390739 | 2,547272011111 | 2,486681 |
| 50 | 4,108056313777 | 4,108049658060 | 4,096119 |
| 200 | 5,486582822903 | 5,486532985524 | 5,482413 |

Las diferencias entre ambas columnas son del orden del error de cuadratura sobre un integrando con esquinas ($\le5\cdot10^{-5}$), y la aproximación $\log t+\gamma-\Delta$ converge visiblemente al crecer $t$. La fórmula cerrada queda confirmada.

**8.3 $\Delta$.** Suma independiente con mpmath: $\Delta=0{,}391520457817\ldots>0{,}39$, compatible con la minoración racional del verificador ($0{,}39102$ con mil sumandos y cola $\approx5\cdot10^{-4}$). La serie sin restar $1/6$ vale $\approx0{,}55819$.

**8.4 El coeficiente $11/6$.** Resolví numéricamente la raíz exacta del test (4) **con todos los sumandos** $h\ge1$, no sólo el primero, y comparé con los dos desarrollos:

| $d$ | $s$ exacto del test | $1-\sqrt{2d}+\tfrac{11}{6}d$ | $(s-\text{aprox}_{11/6})/d^{3/2}$ | $(s-\text{aprox}_{4/3})/d^{3/2}$ |
|---|---|---|---|---|
| $10^{-2}$ | 0,874960992203 | 0,876911977096 | $-1,951$ | $+3,049$ |
| $10^{-3}$ | 0,957045690225 | 0,957111973783 | $-2,096$ | $+13,715$ |
| $10^{-4}$ | 0,986039051340 | 0,986041197710 | $-2,146$ | $+47,854$ |
| $10^{-6}$ | 0,998587617603 | 0,998587619771 | $-2,168$ | $+497,832$ |

El cociente del error por $d^{3/2}$ tiende a una constante ($\approx-2{,}17$) con el coeficiente $11/6$, es decir el término de error $O(d^{3/2})$ declarado es exacto y no mayor; con el coeficiente antiguo $4/3$ el cociente diverge como $\tfrac12 d^{-1/2}$, exactamente la diferencia $11/6-4/3=1/2$. Esto confirma de forma independiente tanto el valor nuevo como la afirmación de que el anterior era peor en el orden $d$.

**8.5 Pendiente explícito.** Dos controles numéricos más que preparé no terminaron dentro del límite de una hora y quedan **sin ejecutar**: (a) resolver la raíz del test parabólico (5) para $t\in\{10,10^2,10^3,10^4\}$ y comparar $1/s$ con $\log t+\log\log t+1-\Delta$; (b) lo mismo para el test de bloques (3) con $k=\lfloor t\rfloor$ frente a $\log t+\log\log t+1$ y a la constante antigua $1+\gamma$. Las verificaciones simbólicas de ambas inversiones sí las hice a mano y son correctas; lo que falta es sólo la confirmación numérica. El script queda en `control_revisor.py` con esas dos secciones listas para ejecutar.

## 9. Veredicto

**Sin objeciones.**

He comprobado el enunciado antes de atacar la prueba, he rehecho por mi cuenta las tres pruebas suficientes, la regla de atribución, las extremales por primo, los dos desarrollos en el orden de límites declarado, la obstrucción de §3 y el caso de cortes móviles de §5, y no he encontrado ningún paso falso, ninguna laguna ni ningún contraejemplo. Las seis observaciones de §7 son todas cosméticas o de redacción y ninguna exige reparación matemática. La reejecución del verificador reproduce byte a byte el recibo congelado y las dos puertas de `packet_gate.py` dan PASS.

«Sin objeciones» no es «correcto».

**Lo que no he comprobado:**

* La corrección interna de UR (`reparar-informe.md`). El encargo admite su transferencia escrita y yo sólo he verificado su **aplicación**; de UR únicamente releí y validé los enunciados que B-126 invoca: (4), (5), (6), $\int_0^1u^{h+1}dx=s\Phi(s)$, $\varepsilon_nL\to\infty$, $\limsup\varepsilon_n\le1/e$ y la uniformidad en $s$ de (6). El argumento híbrido de UR (5) lo revisé por encima y lo encuentro correcto, pero no es mi encargo certificarlo.
* Nada en Lean. No ejecuté `lean_gate`, no miré declaraciones ni axiomas, y no me pronuncio sobre si algo de esto está formalizado. El `sorry` de las tres partes del enunciado sigue ahí en el archivo que recibí.
* La búsqueda de antecedentes. Leí `revision-2350.md`, que es una recomprobación **parcial** con cuatro fuentes no consultadas; no he buscado por mi cuenta si este tipo de cota de regularidad para $\varepsilon_n$ existe en la literatura, y no afirmo novedad.
* Los dos controles numéricos de §8.5.
* El comportamiento del método fuera del régimen declarado: $t$ fijo, o bien $t\to\infty$ con $\log t=o(\log m)$, o bien $t\to1$. Para $d$ que decrece junto con el tamaño no hay tasa, y el informe lo dice.
* Toda afirmación sobre las partes I y II del problema 688. B-126 no las toca y yo tampoco.
