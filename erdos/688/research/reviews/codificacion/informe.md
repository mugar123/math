# Revisión ciega R89 · B-89 «Un conjunto de correcciones sin orden y rareza para menús fijos»

Revisor: trabajador Orca (sesión a7966ae5), familia Claude (Opus). Fecha: 26 de diciembre de 2026. Tiempo empleado: unos 45 minutos.

**Digest revisado:** `SHA256SUMS` con SHA-256 `cdf9eeed15772202ac944a320bdef07fe295cf96df9ad502d64972c8be0f47a5`. Todos los ficheros del manifiesto dan `OK` con `sha256sum -c` (informe.md `ff66bed1…7918`, verificar.py `5061bb46…8326`, gate0_receipt.json `1dc6c998…c6`, orden.md `31863ac1…f7041`).

**Entradas leídas:** paquete/informe.md (completo), orden.md (B-85, la definición de la partida y su prueba), paquete/verificar.py, paquete/gate0_receipt.json, enunciado.txt, revision-2350.md, y solo el inicio de 195-serial.log. No he leído 688.md, 688_estado.txt ni 688_map.tsv. Tampoco he abierto los informes enlazados en §6 (Revelación, Entropía, Acopladas), porque no están en el manifiesto. No he consultado Kanvas, el chat ni el historial.

**Primer veredicto:** está en `primer_veredicto.md` (SHA-256 `56213a7c…729`), escrito antes de ejecutar los controles. Era provisional, sin una objeción fatal, y señalaba los puntos que había que verificar.

## 0. Controles mecánicos

| Control | Resultado |
|---|---|
| `sha256sum -c SHA256SUMS` | todos OK; el digest del manifiesto coincide |
| `verificar.py --self-test` | `VIOLATION: bola (2, 2, 2) 10 8 8`, código 10: el control negativo se activa |
| `verificar.py` normal (también con `python3 -O`) | `CONTROL_OK reconstrucciones [2048, 384] pares 1152 colas 240`, código 0. No usa `assert`, así que `-O` no le afecta |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`. stdout_sha256 `7be26104…c9c6` y script_sha256 `5061bb46…8326`, **idénticos** al recibo congelado |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. No hay constants.json (se omite) |
| Contraste propio `control/contraste.py` (SHA-256 `25f673e1…5243`) | `CONTRASTE_OK casos 13606`. Con `--self-test` da código 10 |

Mi contraste es independiente del verificador del autor. Usa alfabetos $(2,2,2,2)$, $(3,3,2)$ y $(2,3,2)$ con pesos $1/p$ racionales y unas 1800 familias aleatorias más los cubos llenos. Comprueba lo siguiente:

- el valor minimax del juego con orden libre, calculado por exploración exhaustiva y no por la fórmula, es igual a $d(F)$;
- la cota (1);
- el lema de Pajor ($|F|\le$ número de conjuntos pulverizados) en el caso binario;
- la reconstrucción con prioridades aleatorias y $\tau_p\in\{1,2/3,1/2\}$;
- la reconstrucción desde muestras parciales y la supresión de **conjuntos arbitrarios** de datos no guardados (el autor solo prueba uno por vez);
- que no haya colisiones de certificados con $\tau=1$;
- las constantes numéricas $b(0)=0,0433025$, $b(1/50000)=0,0436547$, fracciones $0,95762$ y $0,95727$, y $0,36e=0,97858$.

Los controles finitos no certifican nada asintótico.

## 1. Enunciado y partida (antes de la prueba)

- **Partida de lectura (orden.md, §1).** Las etiquetas se anuncian en orden libre y adaptativo, se hace una sola propuesta antes de conocer el valor y el adversario elige el valor después de ver la propuesta. En B-85 el lector solo conoce $n$ y los primos. B-89 §1 usa exactamente esta partida para acotar $d(F)\le b$, y la transferencia es válida. El adversario del árbol $d(F)$ elige etiquetas de $I$ y valores realizables, y al final completa con una extensión de $F$ que tiene $\le zn$ huecos. Las demás etiquetas solo pueden añadir errores, que son no negativos. Hay un matiz que el autor declara: el predictor óptimo y el decodificador de B-89 conocen $F$, es decir $n$, $z$, $I$ y los menús públicos. Eso es más que el lector de B-85. Es legítimo porque se trata de datos públicos y no de muestras, y el texto lo admite («Esto cambia la regla de OR»).
- **Valor de $b$.** He comprobado la cuenta $W/n=\log(1/c)-1+z+O(1/L)$. Como $f(u)=u\log_2(1/u)$ crece en $[0,1/e]$, $b(z)$ es monótona en $[0,1/50000]$, con holgura de sobra.
- **No vacuidad y alcance.** Los enunciados acotan desde arriba cardinales y probabilidades. Son ciertos trivialmente si no hay extensiones, y el texto no afirma ni existencia ni ausencia de coberturas. Ninguna afirmación toca $\varepsilon_n$ ni las partes (i) y (ii) de enunciado.txt. Es una contribución estructural.

## 2. Revisión por secciones

**§1 Certificado simultáneo. Correcto.**
- Recursión de $d$. El adversario sigue la arista discrepante de un par óptimo y fuerza $\ge d(F)$, de modo que $d(F)\le b$. Si dos ramas superaran $d(V)-1/p$, se contradiría la definición de $d(V)$, así que hay a lo sumo una. La optimalidad con orden libre es correcta y mi minimax exhaustivo coincide con $d$.
- Cuantificadores de la reconstrucción. Para toda $x\in F$ existe un $S(x)$ con $\sum_S\tau_p/p\le d(F)\le b$, y hay un único decodificador fijo que solo depende de $F$. El estado terminal es la intersección de las condiciones, que conmutan. La parada da $d(V_{px_p})>d(V)-\tau_p/p\ge d(V)-1/p$ para **todo** $p\in I$, y por unicidad esa rama es la de $x$. No hace falta que $x$ sea el único miembro compatible con el certificado; esto está bien explicado. No hay colisiones: si $x'\neq x$ diera el mismo certificado, se decodificaría $x$.
- Estabilidad 1 (prioridad fija y supresión de datos no guardados). La inducción sobre la primera elección es correcta para conjuntos arbitrarios, y lo he comprobado con todos los subconjuntos. El argumento de «dos muestras que se contradicen en un bloque» también es correcto. Requiere implícitamente que ambas muestras tengan las mismas etiquetas fuera del bloque, que es lo que significa «coinciden fuera».
- Estabilidad 2. La rama correcta supera a las competidoras en más de $\eta/Q$. En el caso anidado, $d(V'_{px'_p})>d(V')-(1-\eta)/p\ge d(V)-\eta/Q-(1-\eta)/p\ge d(V)-1/p$ usa $p\le Q$, y la monotonía da $d(V_{px'_p})>d(V)-1/p$, luego $x'_p=x_p$. Correcto.

**§2 Bits y cota exacta. Correcto.**
- (1) se obtiene inyectando $x\mapsto$ (conjunto de fallos y rango del valor entre los $k_p-1$ restantes) con el predictor óptimo en orden público. Su exactitud se ve en la bola ponderada con la propuesta constante.
- El binomio $\sum_{e\le\lambda N}\binom Ne\le2^{NH_2(\lambda)}$ requiere $\lambda\le1/2$, lo cual se cumple.
- El ejemplo de $(n/2,n]$, del orden de $n/(2\log2)$ bits, es correcto por el TNP. La «bola interior condicional» es trivial y está bien acotada en el texto.
- Ahorro $\Theta(n^a/L)$ o $\Theta(n^a)$. He comprobado:
  - el umbral $a=e^{-b/q}$;
  - las masas $\log(1/a)\mp D/(aL)+O(1/L)$;
  - la cota inferior, forzando coincidencias hasta $y_+$, con Chebyshev y varianza $O(1/(y_+L))$;
  - en la cota superior, Hoeffding con $\varepsilon\asymp1/L$ y $\sum p^{-2}\asymp1/(yL)$, que da $\exp(-\Omega(y/L))$;
  - para alfabeto completo, la función generadora con $\theta=ayL/2$ y $e^{u}-1\le ue^u$: $\theta e^{\theta/y}\sum_{p>y}p^{-2}=O(n^{a/2})$ y $\theta\varepsilon\asymp y$.

  Todo es correcto. La advertencia sobre sustituir $b$ por su límite dentro de la potencia es pertinente.

**§3 Menús dependientes del pasado. Correcto.**
- La supermartingala es correcta porque $\exp(-t\xi/p)$ decrece en el indicador de fallo y la probabilidad de fallo es $\ge q$. El producto es determinista porque $I$ está fijado.
- La desigualdad de Azuma con rangos $1/p$ sobre un $J$ prefijado y orden adaptativo es válida, porque $\sum_Jp^{-2}$ no depende del orden.
- $F$, y con ello el predictor, no depende del proceso aleatorio.

**§4 Distancia a mezclas extensibles. Correcto.**
- $r(x)\ge\rho^{m(x)}$, y la cota de $|A^c|$ es la de Markov con $\sum_xm(x)\le knC(J)$.
- En (2) el sentido de las desigualdades es el correcto. Se usa la cota **inferior** de la masa total ($|A|-|E_{T_0}|$) y las cotas **superiores** por fila. Los puntos de $Z>0$ sobreviven a las clases de $X$ en $J$ y solo pueden estar en filas de $O$ o en los a lo sumo $n(z+D)$ huecos de la extensión transportada.
- Concentración: $l_p\le kM_T$ por coprimalidad, $\sum_Jl_p\le K|T|$ y $c_p=Bl_p$. Con $\lambda=2B\sqrt{kKLM_T|T|}$, McDiarmid da $2e^{-8L}=2n^{-8}$ por prueba, y como hay $\le n^2+1$ pruebas, el total es $O(n^{-6})\subset O(n^{-4})$.
- En (3), el término $\sum_{q\in O}1/q\le s(P)=O_c(1)$ explica la dependencia de la constante en $c$, y $\sum_{q\le t}q^{-1/2}\ll\sqrt t/\log t$ con $\log t\ge cL$.
- Distancia y rareza: $f$ es Lipschitz con $c_p=\lceil n/p\rceil/n$, se cumple $\{X\text{ extensible}\}\subset\{f\le\mathbb Ef-d/2\}$, y la cola **inferior** de McDiarmid da exactamente (4). Es cierto que el $O(n^{-4})$ no entra en (4).

**§5 Consecuencias. Correcto, con observaciones de redacción.**
- Masa de libertad. Con $Y=X$, $1-C(O)=s(J)-w+O(1/L)$, de donde $(1-k/(K+1))s(J)\le w+o(1)$, con uniformidad en $J$ porque $u\ge n^c$. Después $K\to\infty$ por diagonal. Correcto.
- La cuenta $|G|\le B_I(w+o(1))$ con el lema de Pajor (Sauer–Shelah) es correcta: un $J$ pulverizado por $G$ es un $J$ con todas las combinaciones extensibles. El texto aclara bien que es un radio de recuento y no un certificado del §1.
- Cola con $0.36\le c<1/e$:
  - $1-C(O)=D_0/(\alpha\sqrt L)+O_{D_0}(1/L)$ con $\alpha=ec$;
  - $kC(J)/(K+1)\approx k\log(1/\alpha)/\sqrt L$, con una constante que no depende de $D_0$ salvo en $O_{D_0}(1/L)$;
  - $R\ll e^{O(\sqrt L)}L^{3/4}(n^{-\alpha/2}e^{D_0\sqrt L/2}+n^{-(1-\alpha)/2})=o(1/\sqrt L)$;
  - $d=1/(B\sqrt L)$, y entonces $d^2y\log y\asymp y/B^2=n^{ec}e^{-O(\sqrt L)}$.

  Correcto. Que los primos de $(n^{0,97},y]$ se traten como libres en $O$ solo hace más fuerte la afirmación.
- Variante con $z=o(1)$ y $a\in(0.97,ec)$: correcta.
- Extremo $1/e$: $C(J)=\log L/L+O(1/L)$, $1-C(O)=\log L/L+O(1/L)$, $R=O(1/L)$, $d=\log L/(4BL)$ y exponente $n(\log L)^2/L^2$. Correcto para $z=o(\log L/L)$.

**§6 Comparación y controles.** Las comparaciones con los informes enlazados quedan **sin verificar**, porque esos textos no están en el manifiesto. La descripción del verificador se corresponde con el código.

**Premisa B-85 (orden.md).** He hecho una comprobación por muestreo, no una revisión completa:
- el potencial (6) cambia exactamente en $L(\hat R)-L(R_p)\le0$;
- (7) con $\log(1+u)\ge u-u^2$ y $|a-b|^2\le(a+b)m$;
- la identidad (10);
- la descomposición $E_0+W$;
- el balance $\ll n/L$ de §6;
- los números de $c=9/25$.

No he encontrado errores.

## 3. Hallazgos

1. **[wording] Resumen inicial, «estimación de rareza más fuerte que el recuento por bolas».** No hay una comparación explícita en el texto. Mi cálculo con §2 la confirma para menús binarios ($q=1/2$): con radio $w$ el ahorro es del orden de $n^{e^2c^2}$, con radio $2w$ del orden de $n^{e^4c^4}$, y ambos exponentes son menores que $ec$ porque $ec<1$. Sin embargo, §2 supone $b$ fijo, y el propio texto advierte del error $o(1)$ en el exponente. Reparación: añadir esa comparación de una línea con la condición «$b$ fijo». Comprobada: sí.
2. **[wording] §5, «con $z$ fijo se añade $Bz$».** Con $z$ fijo no se puede hacer crecer $K$ libremente porque $B=\rho^{-K}$. La conclusión correcta es $s(J)\le\min_K\,(w+\rho^{-K}z+o(1))/(1-k/(K+1))$. Reparación: escribirla así. Comprobada: sí.
3. **[wording] Resumen, «para $c$ fijo».** Las constantes implícitas $O_c$ dependen también de $k$ y de $\rho$, y en el caso uniforme $\rho=1/2$. El texto lo dice en §4 y en §6, pero no en el resumen. Es cosmético.
4. **[gap menor] §1, estabilidad 1.** «Coinciden fuera» debe entenderse como mismas etiquetas y mismos valores fuera del bloque. Si los conjuntos de etiquetas difieren fuera, el argumento no se aplica. Reparación: explicitarlo. Comprobada: sí, mi contraste usa muestras con las mismas etiquetas.
5. **[cobertura de controles] verificar.py.** Solo suprime una etiqueta no guardada cada vez, usa la prioridad natural y no prueba la estabilidad 2 (el caso anidado) ni la reconstrucción desde muestras parciales. Mi contraste cubre la supresión de conjuntos arbitrarios, las prioridades aleatorias, las muestras parciales y $\tau<1$, pero tampoco prueba el caso anidado, que he verificado solo a mano. No es una objeción matemática.

No he encontrado ningún error ni contraejemplo.

## 4. Veredicto final

**Sin objeción** sobre el digest `cdf9eeed15772202ac944a320bdef07fe295cf96df9ad502d64972c8be0f47a5`, con las cuatro observaciones de redacción o huecos menores de arriba, todas reparables sin cambiar los enunciados.

Separación pedida:
- **Auditoría del paquete:** los hashes coinciden; el self-test, el control ordinario, el recibo reproducido (mismos stdout_sha256 y script_sha256) y `check --strict-warnings` dan PASS.
- **lean_gate:** no se aplica y no se ejecutó. No hay Lean en este paquete y el paquete declara que no tiene prueba Lean.
- **Revisión entre familias:** esta es una revisión de la familia Claude. Convergencia pendiente de otra familia sobre el mismo digest.
- **Problema original:** Erdős 688 (i) y (ii) siguen abiertos. B-89 no afirma nada sobre $\varepsilon_n$ ni excluye una cobertura aislada.

«Sin objeción» no significa «correcto».

## 5. Lo que no he comprobado

- La prueba completa de B-85, solo por muestreo como se describe arriba, incluido el término $O((\log\log n)^2/\log n)$ que se hereda en $b$.
- Las comparaciones de §6 con Revelación, Entropía y Acopladas.
- La validez de los resultados clásicos citados (Mertens, Chebyshev, TNP, McDiarmid, Azuma, Pajor), que se usan en sus formas estándar.
- La uniformidad exacta de las constantes al acercarse $c$ a $1/e$ en §5, que el autor declara no uniforme.
- Ninguna formalización en Lean.
