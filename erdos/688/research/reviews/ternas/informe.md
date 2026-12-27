# Revisión ciega R61 · B-61 «Cierres colineales de tres posiciones»

Revisor: worker Orca `task_760e5c6d722b` (Claude Opus, familia Anthropic). Fecha: 2026-12-26. Tiempo empleado: unos 50 minutos.

**Digest revisado.** Revisé el paquete congelado `/workspace/Erdos688/.jobs/revision_ternas/`. El SHA-256 de `SHA256SUMS` es `9c002d5333350426c63057bf71fc5470d5f4a2baca5e1a6d338442015d19a2cc` y coincide con el del encargo. `sha256sum -c` da OK en los diez ficheros, y después de mis ejecuciones siguen intactos y sin ficheros nuevos. Hashes relevantes:

- `paquete/informe.md`: `651c072d4c1b6259b4d7251cfc859480fd73672a2b4745bcb3044ab38d2adc5c`
- `paquete/verificar.py`: `69f76d9a88b839f01f7e5aee629f4ab7205fad11550f9b2d24421ea9c4cc6e74`
- `paquete/gate0_receipt.json`: `a098cb666935b0c89b6ac0a2954ea13e7eb80540dea3aa6ae7dc758feae1218b`
- `rectangulos.md` (B-58, definiciones): `e50af04075a48a3bfc539a5bd58ed9d1d41b25c68f0de0a81aa2731925cb0bc8`

**Material leído.** Leí la guía `.agents/skills/blind-review/SKILL.md` y todos los ficheros del manifiesto: el informe, el verificador, el recibo, `rectangulos.md`, `enunciado.txt`, `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` y `revision-2350.md`. No leí ningún otro texto de investigación, ni Kanvas ni el chat.

**Primer veredicto.** Lo dejé en `primer_veredicto.md` a las 00:49Z, antes de leer el resto del manifiesto. Decía que el núcleo de §§2-3 parecía correcto y apuntaba cuatro sospechas. El resto de la revisión las confirma, todas de redacción o alcance.

---

## 0. Controles ejecutados (Gate 0 del revisor)

| Control | Resultado |
|---|---|
| `python3 -I -O verificar.py --self-test` | `VIOLATION: reutilizacion observada=60 cota=1`, código 10 (negativo esperado) |
| `python3 -I -O verificar.py` | `CONTROL_OK ternas 315 reuso 60 margenes {...}`, código 0 |
| `packet_gate.py run --script <ruta absoluta>/verificar.py --out research/reviews/ternas/recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS (0 error(s), 0 warning(s))`, 1,425 s |
| `stdout_sha256` | `56d26ad677f1456f8c5773f4c68160ab4ce89efe69d0a68dce90f4fe9e47fb4f` en mi recibo y en el congelado: **coinciden** |
| `script_sha256` | `69f76d9a…6e74` en mi recibo, en el congelado y en el manifiesto: **coinciden** |
| `packet_gate.py check --packet-dir <paquete> --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; constants omitido, porque el paquete no lo trae |
| Script propio `scripts/comprobar_revisor.py` (sha256 `9f5c1d9c…be1d`) | `REVISOR_OK` código 0; `--self-test` da VIOLATION y código 10 |

Mi script comprueba de forma independiente cuatro cosas:

- la identidad del punto fijo del §2, en 20 000 casos aleatorios;
- las identidades del ejemplo del §6, en 3000 casos con B potencia de dos;
- la acotación de $(B/\varphi(B))\,\#\{j\le A:(j,B)=1\}/A$ para A grande con B primorial, y que para A=1 ese cociente alcanza $B/\varphi(B)$;
- todas las holguras de exponentes, recalculadas desde cero.

**Valoración de los controles del paquete.** Son exactos y no dependen de `assert`. Sus márgenes coinciden con los míos: small .002, large .002, unique .101, sieve .015, rich .142, overlap .141 y height .017. Tienen tres límites:

1. El negativo plantado solo afecta al contador de reutilización del modelo del §6. Ni (2) ni las holguras tienen un negativo propio.
2. El modelo finito tiene un único centro, $C/B=1/3$. Comprueba las identidades del §2, pero no ejercita la cota de cargos en un régimen donde compitan varios centros. Su comprobación de soportes, $\sum|S|^3\ge 6\binom73$, es casi vacía.
3. Las comprobaciones de criba y de intersecciones son ensayos de juguete con $B\le40$ y un universo de 4 posiciones.

Nada de esto es una objeción matemática. Los controles finitos no sustituyen el argumento asintótico, como el propio §7 reconoce.

## 1. Enunciado (comprobado antes de la prueba)

**Qué afirma.** Hay tres familias de primos en $(n^{.369},n^{.370}]$ con una clase por primo. Se toma una tabla de registros $(p,q,r,x)$ de aciertos simultáneos, con unicidad por pareja y entero, y se supone $W=o(n)$. Para cualquier $c_0>0$ y $L=c_0n^{.020}$, el número E de ternas ordenadas de posiciones ocupadas de una fila $(p,q,I)$ con al menos L alternativas colineales en una orientación fija cumple:

- (a) $\sum T\,E/T^3=o(n)$ en la medida de filas;
- (b) la esquina aleatoria de B-58 §3 tiene probabilidad media $o(1)$ de ser rica en alternativas colineales;
- (c) $\sum E=o(\sum T^3)$ en el conteo bruto, si p y q recorren celdas diádicas completas;
- (d) sin $W=o(n)$ la afirmación falla, según el ejemplo del §6.

**Relación con el problema.** No es el problema de Erdős 688 ni pretende serlo. El §7 declara abiertas la otra rama de B-58 (alternativas no colineales), la pérdida lineal, $1/e$, 9/25 y el límite cero. Es un lema intermedio de una vía por contradicción.

**Vacuidad.** La conclusión no es trivial: el ejemplo del §6 muestra que puede fallar con W lineal. La hipótesis $W=o(n)$ con tres familias de masa recíproca positiva no se demuestra realizable, ni hace falta para una vía por contradicción. Si fuese imposible, el lema sería vacuamente cierto. Lo anoto como alcance, no como defecto.

**Definiciones.** Coinciden con las de B-58 §§1 y 3: filas CRT completas, $T=F/(pq)+O(1)$, huecos en el denominador y alternativas en el mismo intervalo F. Las alternativas de B-58 §3 están «en el mismo intervalo, posiblemente en otras celdas», igual que aquí, donde P recorre toda la familia.

## 2. Conclusiones por sección

**§1 Marco y reducción.** Reverifiqué cuatro pasos:

- $\sum(g_U-g_V)^2\le n(a_U-a_V)^2+4M^2+2W$, a partir de $0\le d_Ud_V-g_Ug_V\le(D-1)_+$ y del CRT para parejas.
- La reposición de indicadores, con coste $O(W)$.
- La pérdida $o(n)$ al retener k etiquetas, por Cauchy con $\sum D^2=O(n)$.
- Los menores de $(i,j,i+j,i+2j)$, que valen $\pm1$ o $\pm2$ y son unidades para k impar.

Los cambios de medida para B-58 §3 son correctos: $.003+4v+.020-1-2(.257)=-.011$ y $.003+3v+.134-1-.257=-.010$. **Sin objeción.**

**§2 Centro y cargos.** Es el paso que carga el peso. Lo revisé línea a línea.

- Colinealidad: $y_i-y_0$ es múltiplo de $qP$, y la proporcionalidad con $h_i/g$ da H entero no nulo.
- Cotas: $|H|P\le Fg/(qU\,n^{-.0005})\ll Kp\,n^{.002}$, $|H|\ll n^{.003}$ porque $p/P\le n^{.001}$, y $b\ne0$.
- b determina P, porque P es el mayor factor primo de $HP$ y $|H|<P$.
- Invertibilidad: $p\nmid b$ siempre. Los b divisibles por q o por algún $r_i$ son $O(n^{.003})$, despreciables frente a L.
- Identidades: $c-x_i=-gp(y_i-x_i)/b$ y $c-y_i=HP(x_i-y_i)/b$, que también compruebo por ordenador. Con ellas c representa p, q, $r_0$, $r_1$, $r_2$ (y P).
- Coincidencia: todas las alternativas de una terna dan el mismo c, porque $n^{1.744}<n^{1.845}$. Entonces B divide a cada b y hay $\gg L$ valores distintos de b, de donde salen las cotas (1).
- Dos centros de altura (1) comparten como mucho 4 etiquetas, porque $n^{1.704}<n^{1.845}$.
- Cargo: la clave $(x,P,H,g)$ determina c, porque la pendiente $HP/(gp)$ es intrínseca y y queda fijado por $(P,q,r(x))$ mediante el CRT. Por tanto los conjuntos de claves de pares (c,x) distintos son disjuntos. Para x fijo, P queda fijado por y en la progresión de módulo $qr(x)$, que tiene a lo sumo $F/(qr)+1\le n^{.262}$ términos. Este es el uso correcto de la unicidad por pareja y entero. Así (2) se cumple.

**Sin objeción.** La definición de centro (C/B reducido, B>0, «representa» igual a denominador invertible más residuo prescrito) es coherente y no depende del orden de la terna.

**§3 De soportes a filas.**

- Centros pequeños: $Un^{.510}=o(U^3)$ uniformemente, porque $U^2\gg n^{.512}$.
- Centros intermedios: Cauchy en el universo del bloque da $S\le(1+o(1))U$, porque $U\ll n^{.262}<n^{.264}$, y su aportación es $\le2\delta^2U^3$. En realidad, dentro de una fila dos centros comparten a lo sumo **dos** posiciones, ya que p y q son comunes y cinco etiquetas comunes son imposibles. La cota 4 sigue siendo válida.
- Centros grandes: hay $O_\delta(n^{.114})$, porque $n^{.512}>n^{.370}$, y $\sum a_c=O(1)$.
- **$a_c=o(1)$ uniformemente.** En un x no excepcional, $d_c(x)\le3$ porque $4u=1.476>1.352$. Además $d_c\le D$, de modo que $d(d-1)\le4(D-1)_+$. El CRT da entonces $na_c^2\le4W+2M^2+n\sum t^{-2}$. Correcto. Es el único lugar donde interviene W.
- Las filas representadas por centros grandes pesan $\le2n\sum a_c^2\le2n\max a_c\sum a_c=o_\delta(n)$. Si una terna de una fila produce un centro grande, la fila está representada por él, así que en las demás filas todo centro tiene menos de $\delta U$ posiciones por bloque.

La conclusión $\sum TE/T^3=o(n)$ y la versión con Markov son correctas. **Sin objeción**, salvo la precisión H4 sobre la familia de bloques.

**§4 Esquina y colores.** La probabilidad de una terna fija es $O(1/(TH_*^2))$. Los bloques de longitud $2H_*\ge Tn^{-.001}/K$ están dentro del rango admitido. La cota media $O(T/H_*)\cdot\delta^2H_*^3/(TH_*^2)=O(\delta^2)$ vale en las filas buenas, más $o(n)$ de las filas excluidas. Las esquinas tienen $g=1$ y saltos $\ge H/2>Un^{-.0005}$, así que no caen en las ternas omitidas. Con $c_0=1/4$ quedan al menos $3n^{.020}/4-1\ge(L_3-1)/2$ alternativas no colineales, de modo que se activa la primera rama de la disyuntiva de B-58. **Sin objeción** en la parte de la esquina. El párrafo de colores es una observación aparte: ver H3.

**§5 Complemento para la medida bruta.** Lo reverifiqué con detalle.

- Para x usado por un centro grande, $Bx-C=pqra$ con $0<|a|\ll n^{.245}$ y $(a,B)=1$.
- p cae en una clase invertible módulo B.
- La división de casos según $|C|\lessgtr2nB$ es correcta: en el segundo caso $|a|\ge A/6$.
- $Y/B\gg n^{.015}$ en ambos casos, con P0/B de orden $n^{.017}$.
- La criba de Selberg: $\lambda_d=\mu(d)\frac d{\varphi(d)}\sum_m\mu^2(m)/\varphi(m)/G$, de modo que $|\lambda_d|\le1\le d$. La forma vale 1/G, el error es $\le z^4=n^{.008}$ y $G\ge(\varphi(B)/B)\log z$.
- La acotación absoluta de (3) para $A\ge(\log n)^2$, mediante el producto de Euler, Chebyshev y $B/\varphi(B)\ll\log\log n$. Mi script lo ilustra.
- El rango $A<(\log n)^2$, con el intervalo de razón $(\log n)^2$, aporta $O(n(\log\log n)^2/(q\log^2n))=o(n/(q\log n))$.
- La suma en q da $O(1/\log n)$.
- La cota $E_{\rm grande}\le T^2\cdot\#\{(c,x)\}$ con multiplicidad de centros, y la comparabilidad de T en cada pareja de celdas.

La conclusión $\sum E=o(\sum T^3)$ es correcta **bajo la hipótesis de celdas diádicas completas** para p y q. **Sin objeción** matemática. Ver H1 para el alcance.

**§6 Ejemplo sin W.** $0<|Bx-C|\le nB<n^{4u}$ da a lo sumo tres aciertos por entero y las tres unicidades. La probabilidad de contacto es $1/(pqr)$ con error relativo $n^{1.11-1.2}\to0$. Las demás piezas:

- Los grupos pequeños suman $O(n^{.224}\log n)$ primos, despreciables por celda.
- $y=x+(P-p)(Bx-C)/(pB)$ es entero, cumple $By-C=(P/p)(Bx-C)$ y acierta en P, q y $r_i$; lo compruebo por ordenador. Además $|y-x|\le n^{.996}$, cubierto por el margen $4n^{.996}$.
- La colinealidad es exacta, porque $x\mapsto y$ es afín con pendiente $P/p$.
- La convexidad con pesos T y $T^3$ está bien aplicada.

El modelo finito (63 contactos, 315 ternas no ordenadas, 60 repeticiones) se reproduce. **Sin objeción**, salvo H2.

**§7 Alcance.** Es honesto. Distingue los controles finitos del argumento asintótico y no afirma nada sobre el problema original.

## 3. Hallazgos

1. **[wording] Resumen y §1 frente al §5.** El resumen anuncia el resultado «para clases arbitrarias, en cualquier tabla», y el §1 admite «tres familias disjuntas» arbitrarias. El conteo bruto del §5, en cambio, usa que p y q recorren uniones de celdas diádicas completas: cada pareja de celdas debe tener $\asymp n/(\log n)^2$ posiciones y T debe ser comparable dentro de ella. Sin esa hipótesis la prueba no controla el peso $T^2$ de las filas excepcionales, que puede variar en un factor $n^{.004}$. *Reparación:* añadir al resumen «para el conteo bruto, con p y q en uniones de celdas diádicas completas, como en B-58». La medida de filas y la esquina no la necesitan. (Reparación comprobada: el §5 solo usa la hipótesis en ese punto.)
2. **[cosmetic] §6 frente a «cualquier constante $c_0>0$».** Los grupos con al menos $2n^{.020}$ miembros dan $2n^{.020}-1$ alternativas, lo que supera $L=c_0n^{.020}$ solo si $c_0<2$. *Reparación:* descartar los grupos con menos de $(c_0+2)n^{.020}$ miembros. El descarte sigue siendo $O_{c_0}(n^{.224}\log n)$ primos, despreciable. (Comprobada.)
3. **[wording] Párrafo de colores del §4.** Las frases «casi toda esquina aleatoria está ocupada en todos los colores y tiene muchos cierres totales en cada tabla» y «se forzarían tantos centros como colores» se apoyan en aplicar B-58 §§1-3 a cada color. No se prueban aquí y no se usan en el resultado. La distinción de centros entre dos colores, a partir de $d_c\le3$ en un punto no excepcional, sí es correcta. *Reparación:* rotular el párrafo como observación dependiente de B-58.
4. **[gap, reparable] Definición de «centro grande».** Se define con «al menos $\delta U$ posiciones en algún bloque», pero U depende de la familia de bloques: filas completas en los §§3 y 5, longitud $2H_*$ en el §4. *Reparación:* fijar la familia de bloques antes de definir los centros grandes. Las cotas $O_\delta(n^{.114})$ y $o_\delta(n)$ valen para cualquier familia con $U\gg n^{.256}$, que es lo único que se usa. (Comprobada.)
5. **[cosmetic] Constantes holgadas.** La intersección dentro de un bloque es $\le2$ y no 4. Un centro tiene $d_c\le3$ y no 4 en un x no excepcional (el §4 ya dice tres). Además $|\lambda_d|\le1$. Ninguna de estas holguras afecta al resultado.
6. **[proceso] Controles.** El negativo plantado no toca (2) ni las holguras, y el modelo tiene un solo centro (ver §0). Sugiero añadir un negativo sobre una holgura, por ejemplo usar $4u$ en lugar de $5u$ en «unique», como hace mi script.

No he encontrado errores (pasos falsos) ni contraejemplos.

## 4. Veredicto final

**Sin objeción matemática.** Los hallazgos 1-5 son de redacción, cosméticos o un gap reparable de precisión, y el 6 es de proceso. Recomiendo aplicar H1-H4 en una nueva revisión congelada, que necesitará su propio digest y su propia revisión. «Sin objeción» no significa «correcto»: este resultado no ha pasado por Lean y queda, como mucho, en el nivel de revisión entre familias de IA.

## 5. Separación pedida

- **Auditoría del proyecto:** no realizada por mí. `688_map.tsv` y `688_estado.txt` no tienen ninguna entrada para B-61.
- **lean_gate:** no aplicable y no ejecutado. No hay declaración en Lean de este resultado. `195-serial.log` se refiere a otros módulos y no cuenta como evidencia de B-61.
- **Revisión entre familias:** esta es una revisión de la familia Anthropic sobre el digest `9c002d53…a2cc`. Su peso depende de la familia del autor, que desconozco.
- **Estado del problema original:** sigue abierto. `688.md` y `revision-2350.md` no registran ninguna resolución de (i) o (ii), y B-61 no lo afirma.

## 6. Qué no comprobé

- Las afirmaciones heredadas de B-58 que se citan sin reprobar: las cotas de la poda del §2 de B-58 y la existencia de la cuadrícula de B-58 §3, salvo los cambios de medida del §1.
- Que $W=o(n)$ sea compatible con tres familias de masa positiva.
- Los detalles del teorema de los números primos en celdas diádicas, más allá del orden $n/(\log n)^2$.
- La rama no colineal de B-58.
- La exhaustividad de los controles finitos de criba fuera de $B\le40$.
