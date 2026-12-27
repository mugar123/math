# Dictamen independiente · B-171 «De clases libres a cualquier lista prescrita de opciones»

Revisor matemático independiente (encargo B-171 del orquestador). Lectura de prueba escrita, sin ejecución de código.

## Huella de la prueba revisada

| Fuente | SHA-256 |
|---|---|
| `research/packets/ofertas_fijas/informe.md` | `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515` |
| `research/packets/ofertas_fijas/verificar.py` | `9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203` |
| `research/packets/ofertas_fijas/gate0_receipt.json` | `159a3caaf2c6821272f95653e25cc58064143e4c1eb36da3010ed12e2390ffaf` |
| `research/packets/poisson_minimo/informe.md` (B-166) | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `research/reviews/prioridades/informe.md` (dictamen B-166) | `8e4aabadb90f8edcb53cbeeb9f70c602caf4f8bf73603f99918ea4e864f133ec` |
| `research/packets/marcas_exactas/ley.md` (B-162) | `93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6` |

Las tres huellas de la ficha citadas en §8 del informe coinciden con las de las fuentes suministradas, y el `script_sha256` del recibo coincide con el verificador entregado. No dispongo de herramientas: no he recalculado ningún SHA-256 ni ejecutado `verificar.py`; solo he cotejado las cadenas declaradas entre documentos. Copia de trabajo fijada en `0032a53ca3e37e378b10ceb140fdecb355def97b`, versiones 19/5/31.

## 1. Veredicto global

**Favorable con precisiones de alcance.** He reconstruido (1)–(6), el anclaje de ternas de §3, el control de masa de §4, el completado de §4, el argumento por rondas de §§5–6 y todas las cifras y cuantificadores de §7. No he hallado ningún paso inválido ni contraejemplo. Lo demostrado son **implicaciones condicionales**: ninguna de las hipótesis cuantitativas ((13), los topes $\alpha^3/82$, $\alpha^3/64$, $\alpha/70$) está probada aquí, y el propio informe lo dice sin ambigüedad. La aportación real frente a B-166 es la eliminación de la aleatoriedad de las ofertas y la contabilidad de errores **aditiva en escala $\alpha^3$**, imprescindible para densidad decreciente.

## 2. Anclaje de ternas: (1)–(2)

Reconstruido y correcto. Puntos que verifiqué por separado:

* **Combinatoria del cobro.** $B(d)=\binom{d-1}{2}$; en una posición de origen $y$ con primer primo $p$ (el menor), si $p$ no sobrevive no se cobra nada, y si sobrevive los cobros son $\binom{k-1}{2}=B(k)\le B(D_{A_h}(x))$ con $k$ el número de aciertos originales conservados. Las posiciones de origen distintas dan $x$ distintos para un mismo $h$. (9) es correcta. La unicidad de la terna usa $3u>1$ (producto $>n$), hipótesis presente.
* **Criba.** Reobtuve (7) con la constante $1+3Q^2/J$: mayorante $V=1_{[a,b]}*1_{[-Q^2,Q^2]}/(2Q^2+1)$, $\hat V\le 1/(4(2Q^2+1)\lVert\theta\rVert^2)$, separación $1/Q^2$ y $\sum k^{-2}\le2$ dan diagonal $J+2Q^2$ y fuera de diagonal $\le Q^2$. (8) sale por dualidad con $\lambda=\alpha\ge\theta_r(1-\theta_r)$.
* **Dónde entra (1).** El error de ternas es $\ll\sqrt{|\mathcal E|}\cdot\sqrt{\binom N2\cdot\alpha^3}=O(\sqrt n\,N\alpha^{3/2})$, que es $o(n\alpha^3)$ **exactamente** cuando $N^2=o(n\alpha^3)$. La hipótesis (1) no es cosmética: es el punto de ruptura.
* **Consecuencias de (1) usadas tácitamente.** $n^{-u}=o(\alpha^3)$, $\alpha n^u\to\infty$, $N\alpha\to\infty$: se siguen con $v'\in(\max(u,1/3),v)$ y $1-2v'<u$, que vale porque $u>1/3$ implica $u>1-2u>1-2v$. Correcto.
* **Control de masa (§4).** Chebyshev con $\epsilon_n=(n^{-u}/\alpha^3)^{1/4}$ da densidad de malos $h$ igual a $n^{-u/2}\alpha^{1/2}=o(1)$ y $E_H(S^2 1_J)\ll \alpha n^{-u}+\alpha^{5/2}n^{-u/2}=o(\alpha^3)$. El promedio restringido a $J^{c}$ conserva (10). Correcto.

**Precisión de lectura:** en (2)–(3) se usa el perfil que minimiza $w_P$; eso maximiza $U_P$ solo *hasta $O(R)$* por (6), lo cual basta porque $R=o(\alpha^3)$, pero conviene decirlo explícitamente. No afecta a ningún umbral.

## 3. (3) y (4)

Correctos. Verifiqué $G(s_A)-w_A=U_A-R_3(s_A)+O(R)$ con $R_3(t)=\tfrac{t^3}{2}\int_0^1(1-z)^2e^{-tz}dz$ (resto integral de Taylor), y $R_3(s_A)/\alpha^3=R_3(\alpha s)/\alpha^3+o(1)$ uniformemente también cuando $\alpha\to0$, por $s_A=\alpha s(1+o(1))$.

En el completado: $e^{-V}\le e^{-r}-e^{-r}(V-r)+\tfrac12(V-r)^2$ es legítima porque $V,r\ge0$ y $(e^{-t})''\le1$ en el semieje positivo (la desigualdad ingenua $e^{-y}\le1-y+y^2/2$ sería **falsa** para $y<0$; el autor usa la correcta). Los tres errores del término lineal son $O(N/n)$, $O(N^2/n)$ y $O(\sqrt{\alpha n^{-u}})$; este último y $O(n^{-u}/\alpha)$ son $o(\alpha^3)$ **solo** bajo $\alpha^5n^u\to\infty$, que es justamente la hipótesis añadida. La hipótesis es necesaria tal como está usada, no sobrante.

Es correcto y relevante que (4) se enuncie con $G(s_n)$ y error $o(\alpha^3)$: con $\alpha=n^{-1/300}$, el error de Mertens $|s_n-s|=O(1/\log n)$ es enormemente mayor que $\alpha^3$, y la versión de B-166 con $-o_{\mathbb P}(1)$ aditivo sería vacía. Esta corrección de contabilidad es, a mi juicio, el aporte técnico más valioso del paquete junto con el anclaje.

## 4. Rondas: (5), §5–§6, y la ley final de §6

**(5) y §6 (hasta el producto de huecos): correctos.** El punto clave es que la probabilidad condicional de aceptación es $m_p/p+O(1/p+Q/H)$ **sea cual sea** la oferta, porque $|M_{p,j}|=m_p$ y $h_j$ es fresco; por eso el adversario que renueva ofertas con toda la historia pasada no gana nada. (12) solo usa marginales de aceptación por primo contra cantidades deterministas (filas no primeras), de modo que las correlaciones que el adversario pueda inducir son irrelevantes: la linealidad basta. La recurrencia afín tiene punto fijo $w_b/s_n$ en cada paso y requiere $s_na_j\le1$, garantizado por $s_n<1$. El orden de límites ($J$ fijo, $n\to\infty$, luego $J\to\infty$) está correctamente declarado. El tratamiento del borde ($y\in[1-H,0]$, incidencias $\le Hs_n+N=o(n)$) está presente.

La **frontera del experimento** (adversario que ve $h_j$ antes de ofertar excluye $b_p+h_j$) es correcta para $\alpha<1$ y justifica que el cuantificador no se pueda invertir. Igualmente correcta la advertencia final de §7: no se autoriza renovar oferta tras cada primo aceptado dentro de la misma ronda.

**La ley al final de §6 (suma de Bernoulli de parámetros $sa_j$ cuando $w_b=o(1)$): esbozo verosímil, no plenamente reconstruible con el detalle escrito.** El lema de descorrelación en $h$ ($\lVert H^{-1}\sum_h\epsilon_h(D_h-t_h)\rVert_2\ll\sqrt{1/H+R}$, con $O_u(1)$ primos dividiendo $h-k$) sí lo reconstruí. Lo que queda comprimido es el paso inductivo con los $2^j$ patrones cuando el conjunto aceptado $A_j$ y las masas $t_h$ son ellos mismos aleatorios y dependientes de la historia adversaria. Dado que esta ley **no se usa en §7 ni en ninguna otra desigualdad del paquete**, la marco como afirmación auxiliar que exigiría revisión propia antes de citarse.

## 5. §7: cifras y cuantificadores

Recalculé a mano todas las cifras. Todas se sostienen.

* $s=\log(99/74)$, $0{,}291<s<0{,}29108$ por la serie de $\log\frac{1+z}{1-z}$ con $z=25/173$; el extremo inferior es ajustado (la suma de tres términos da $0{,}2910543$).
* $d_0=24$: $s^2/2-1/24>0{,}0006738$; basta $w_0>0$ para $\limsup\varepsilon_n<1/e$.
* $d_0=49$: $s^2/2-1/49>0{,}0219323$ y $e^{1{,}0219323}\approx2{,}778559>10000/3599=2{,}7785496$. **El margen es de $\sim9\cdot10^{-6}$**; la certificación por serie positiva truncada a grado 10 es el método correcto, pero cualquier reajuste futuro de $s$, $u$ o $v$ debe rehacerlo.
* Criterio «lectura necesaria»: $-1-\log(0{,}36)=0{,}0216512475$, más $1/50000$, da $0{,}021671248<0{,}0219323$; quedan $2{,}6\cdot10^{-4}$ para absorber los $o(1)$, incluido $|s_n^2-s^2|/2=O(1/\log n)$. Es lógicamente correcto, pero el «$n$ suficientemente grande» es astronómico.
* Criterios alternativos: $Z_0(s)=s^2/2-s^3/6>0{,}0382335$ (creciente en $s$, evaluable en $0{,}291$), $99/(74\cdot82)=0{,}0163151$, diferencia $0{,}0219184>0{,}0216513$; y $1/64=0{,}015625<0{,}0163151$. Correctos; el segundo criterio no lleva el factor $e^{-s}$ porque usa (3) y no (4), lo cual es coherente.
* Densidad fija: $\sum_j a_j=1$, $\sum_j a_j^2=\alpha/(2-\alpha)$, $\Pi_\alpha\ge1-s$ (unión), $e^{-s}-\Pi_\alpha\ge\frac{8}{11}\cdot\frac{\alpha}{49+\alpha}\ge\frac{4\alpha}{275}$ y $4/275-1/70=1/3850$ exacto. Coincide con el dictamen de B-166 con los nuevos cuantificadores.
* **Admisibilidad de §7.** $2v-1=-3\cdot\frac1{300}$: la condición (1) se cumple **solo** gracias al factor $\log^{-2}n$ de $\pi(n^v)\ll n^v/\log n$. El informe lo declara. $\alpha^5n^u=n^{0{,}3533}\to\infty$.
* **Cuantificadores de (13).** «Para cada $n$ grande **existe** una familia; **para toda** parte $A$ con $s_A\le3\alpha/10$ y **toda** elección». Ese orden es el que exige (2), que produce un $A$ dependiente de la familia y del perfil óptimo. Correcto. $s_A=(1+o(1))\alpha s_n$ y $s<0{,}3$ garantizan el límite de masa. La conclusión es un $\liminf$ y requiere la hipótesis en todos los tamaños grandes: una subsucesión no bastaría. El paso «ningún $c$ permite coberturas para infinitos tamaños» más la monotonía del conjunto de cortes factibles sí da $\limsup\varepsilon_n\le e^{-1-w_0}$, incluso si $\varepsilon_n$ excediera $u$.

**Prueba de estrés propia.** El ataque más natural contra (13) es el centro único: elegir $A=\{p: x_1\bmod p\in M_p\}$ (masa $\approx\alpha s_n\le3\alpha/10$) y $b_p=x_1\bmod p$. Aporta $\binom{|A|-1}{2}\approx\alpha^2N^2/2$ a $\sum_xB$, que es $o(n\alpha^5)=o(n\alpha^3)$ **precisamente por (1)**. Es decir, (1) cumple un doble papel y el carácter cuadrático de $B$ (frente a $\binom d3$) es esencial; con $\binom d3$ el ataque de centro único sería fatal. Esto respalda la observación del autor y, en mi lectura, hace plausible (13) sin demostrarla: el valor «de Poisson» $\approx(0{,}3\alpha)^3/6=0{,}0045\alpha^3$ está un factor $4{,}5$ por debajo del umbral $\alpha^3/49$, y el presupuesto de entropía de las selecciones ($\approx\alpha N\log n\approx n^{v+o(1)}$) es mucho menor que el coste de desviación ($n\alpha^3\gg n^{2v}$). Es heurística, **no** prueba: la sensibilidad a un solo primo ($\sim n^{1-u}$) excede el presupuesto por primo, de modo que una desigualdad tipo McDiarmid con unión sobre selecciones no cierra.

## 6. Qué se puede usar y qué exigiría nueva revisión

**Usable ya** (prueba escrita revisada por un segundo agente, sin verificación Lean): (1)–(6) y (9)–(12) con sus hipótesis literales; la transferencia (2)–(3) uniforme en perfil y ofertas; la cota (4) bajo (1) y $\alpha^5n^u\to\infty$; la cota (5) para menús prescritos arbitrarios y adversarios por rondas; la tabla de §7 y los tres criterios alternativos, **siempre como implicaciones condicionales**.

**No usable sin revisión nueva:** la ley de grado al final de §6; cualquier traslado de (13) a otra banda, otro $\alpha$ o $d_0$ distinto (los márgenes de $10^{-5}$–$10^{-4}$ no toleran reutilización); cualquier versión de (5) con adversario que observe la traslación de su propia ronda (refutada en §6); y cualquier afirmación de que $w_*\to0$ construya una cobertura (no se afirma, y B-162 ya lo delimita).

**Clasificación.** Resultado demostrado: (2)–(5) y las implicaciones de §7. Cálculo: todos los números de §7 y las comprobaciones finitas de `verificar.py` ($n=3107$, primos 13–43, $\alpha=3/5$), que instancian el cobro de ternas, la criba dual y los umbrales racionales, con un control de fallo intencional (`--self-test`, código 10). No certifican ninguna asíntota. Conjetura: (13) y los tres topes de ganancia; ninguno está probado.

## 7. Siguiente ensayo concreto

Atacar (13) en el caso **más fácil** y falsable: menús intervalo $M_p=\{0,\dots,\lfloor\alpha p\rfloor-1\}$ (o una dilatación $\{c_p i\bmod p\}$) y el $d_0$ mínimo útil $d_0=24$. Descomponer $\sum_xB(D_A)$ en posiciones de grado $\le T$ y $>T$: la parte alta se controla con la cota cuadrática y (1) como en el ataque de centro único; para la parte baja, buscar un momento tercero uniforme sobre selecciones restringidas a $T$ acotado, usando que $\sum_xB\le\#\{\text{ternas con posición común}\}$ **solo** como control auxiliar (es demasiado laxo en configuraciones concentradas). Falsación inmediata y barata: en una escala reducida con $3u>1$, maximizar por búsqueda voraz o programación lineal el valor de $U_A$ sobre selecciones de masa $\le0{,}3\alpha$ con esos menús, y comprobar si se supera el factor $4{,}5$ sobre el valor de Poisson; si se supera de forma estable al crecer la escala, (13) queda descartada para menús intervalo y el paquete pierde su vía principal sin tocar (2)–(5).

## 8. Origen de la evidencia y límites de la lectura

Evidencia: únicamente los textos adjuntos en esta consulta (informe B-171, su verificador y recibo, B-166, el dictamen `prioridades`, B-162 `ley.md`, y las tres guías de procedimiento). **Lectura parcial declarada:** no se me suministraron `research/packets/marcas_exactas/informe.md` (B-161), B-102 `distancia`, B-72, la auditoría B-168 de §§5.1–5.4 y §6 de B-166, `docs/STATE.md`, el diario ni el catálogo; por tanto no he podido cotejar la procedencia de la criba de B-166 §6.1 más allá de rederivarla yo mismo desde el esbozo, ni comprobar reservas, relevos o regresiones. No he ejecutado `verificar.py` ni ningún comando, no he recalculado huellas y no he usado Lean; el recibo `gate0` declara código 0, pero esa ejecución no está verificada por mí. Todas las cifras de §7 las recomprobé a mano con desigualdades de series; dos de ellas tienen márgenes de orden $10^{-5}$ y conviene que el orquestador las reconfirme con aritmética exacta antes de cualquier cambio de estado.
