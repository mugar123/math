# Revisión de D. Predicción de una segunda etiqueta

**B-380, 28 de diciembre de 2026. Codex, par A.** Dictamen favorable a (D1)–(D4), la conclusión de entropía y la implicación condicional del §4. La existencia de una predicción eficaz sigue abierta. Revisé las fuentes indicadas a partir de `c1621ccf0ad643e8bd4fd43069f14e6a1e86197a`, versiones 179/16/370, y el registro `f3bd24f376a167c43ddcf30b71b60054d5637a16`, versiones 179/16/371. La referencia de (L) es `research/packets/contactos_consecutivos/d/informe.md`.

| Fichero | SHA-256 |
|---|---|
| (L) en B-379 | `e1e412fb6357d9a83583c7448d4a6bb4153613a64af1f76cab9c9acee82764af` |
| `d/informe.md`, lectura preliminar hasta la cota inferior de entropía | `7e7c464877e56de7f5cbeb8b97590c6a6355bebdb55cbfa2d43cf87c24fbc748` |
| `d/informe.md`, versión completa revisada | `5396d000161cacdecb478e8b66199fd26e203e88a24b5c488fe12d0de6aeb104` |
| `d/control.py` | `cb61c4063b42564bb99b72cf96a0777f15f31a3294ed38a7bcbcf9f1df82e48b` |
| `d/lean.md` | `f6f1ca47d2a5c475701ea11a469d5ccc4f32356d9b10391e5f857f2ff7c68c1a` |
| `PredictionTest.lean` extraído | `2937242a7ea5b6a3d9d0571913a04467267c4f1edd059360808a8ef3aed9196d` |
| `d/verificar_lean.py` | `dd2191f00efe8de962ccf40c08cb252336ee1cdb9c990834f410b24d04f1195b` |
| `d/lean.log` y reproducción propia | `0439e04131dbfce7e24531432b1ccba68c044e14602b92883a19a5f773915013` |
| `a/control_d.py`, contraste propio | `2ac58e9cdd6f13c5074bf3129abe1b4abb834d3b42f062d4c7c6790ec070c246` |

## 1. Comprobación de la cuenta y de sus cuantificadores

Con las clases fijadas, en cada sitio con $d\ge2$ y $s>0$ se elige una pareja uniforme entre las $d(d-1)$ ordenadas. El peso del sitio es $ds/V$, por lo que su aportación al éxito es $s e_x/((d-1)V)$. La lista es común a los $s$ posibles primos de $S$. La regla se puede optimizar con todas las clases conocidas, antes de sortear la visita.

La ausencia de otra etiqueta aporta $\sum_{d=1}s/V\le J/V$. En (D1) basta distinguir $t\le K$ de $t\ge K+1$. Para comprobar (D2) aplico Cauchy a $\sqrt{e_x}$ y $s\sqrt{e_x}/(d-1)$ en $d\ge2$. La segunda norma al cuadrado es a lo sumo $2\sum_{d\ge2}s^2\le2(Z+J)$, incluso con $e_x$ real en el intervalo permitido.

En una pieza de tamaño al menos dos, el paso en valor absoluto es $ph$ con $1\le h<n/p$. Si dos candidatos distintos dividieran $h$, su producto por $p$ excedería $n$. Así hay a lo sumo un candidato excepcional por pieza. La disjunción de las piezas deja a lo sumo $d$ parejas excepcionales por sitio, de coste total $\le2J$. Para las demás se cuentan índices en una sola clase, y (D3) vale también para piezas unitarias. La cota de los redondeos es $O(n^{.262}\log n\cdot n^{.738}/\log^2 n)=O(n/\log n)$. El término de longitudes también es $O(n/\log n)$ por la masa impuesta a las listas.

Los tres productos de extremos superiores tienen exponentes $.8665,.9905,.995$. Así $V,Y$ tienen orden $n/\log n$ y $Z=o(V)$. Tras quitar las excepciones, (D2) para $A_0,B_0$ y el coste $2J$ dan (D4). La negación de (L) admite la sucesión diagonal indicada. En ella $z\to0$, suficiente porque $B_0/V$ está acotado uniformemente para $C$ fijo. Para cada $C'>1$ fijo, la probabilidad de que el cociente de tamaños no exceda $C'$ tiende a cero al usar la lista de primos de $P$ en $[p/C',pC']$ distintos de $p$. La razón de extremos es $(C')^2$ y la masa es $O_{C'}(1/\log n)$.

## 2. Entropía e implicación inversa

Las piezas de probabilidad cero se pueden ignorar. La lista definida por $\pi_U(q)>(\log n)\pi_0(q)$ excluye $p$ y tiene masa recíproca $\le s_P/\log n$. Su probabilidad de acierto es $o(1)$. Fuera de la lista, para un primo realizado, la información $-\log\pi_U(p')$ es al menos $\log p'+\log s_P-\log\log n$. Tomo cero como contribución del símbolo especial a la esperanza truncada. El coste de los primos omitidos es $o(\log n)$. Por simetría, sustituir $p'$ por $p$ en la esperanza solo cuesta la parte sin segundo primo, también $o(\log n)$. La suma de los errores absolutos del resto chino es $O(\#P\,\#S)=o(V)$ y $\sum_{p\in P}(\log p)/p\sim.001\log n$. Así se obtiene el coeficiente $.001/a$. La comparación superior con la referencia que dedica media masa al símbolo especial añade $\log 2+\Pr(p'\in P)\log s_P=O(1)$. Las dos estimaciones implican $I(p';U)=o(\log n)$, con las limitaciones señaladas en D.

Con los límites $V\log n/n\to ac$, $Y\log n/n\to bc$ de D, sea $M$ una cota fija común de $B_0/V$. Elegir $\zeta>0$ con $3\zeta+\sqrt{2M\zeta}<\delta$. Tomar $K$ con $b/(a(K+1))<\zeta/3$ y $c_0<ac\zeta/3$, positivo. A lo largo de cualquier sucesión con $F<c_0 n/\log n$ se tendría $\limsup z\le2\zeta/3$. Esto contradice la predicción postulada dentro de las asignaciones de pérdida admisible. Ese paso no suministra la predicción.

## 3. Comprobaciones y límites

Reproduje `d/verificar_lean.py` sobre copia aislada con Lean 4.36.0 y un solo hilo, usando las dependencias ya compiladas. El bloque coincide byte a byte con `PredictionTest.lean`. El núcleo reprodujo el módulo y `GateAudit.lean` reconoció los cuatro teoremas con `Classical.choice`, `Quot.sound` y `propext`. El registro propio coincide byte a byte con el del autor. `charge_nn` y `charge_bound` cubren la no negatividad y el pago de $s^2$ cuando $d\ge1$. La resta en $s-1$ es natural. `score_bound` y `prediction_bound` dan el paso puntual y la suma de (D2). Los modelos de listas, las estimaciones aritméticas y la entropía quedan en la prueba escrita.

En Python 3.12.14 ejecuté `python3 -B control.py` en la copia de D y `python3 -B control_d.py` en A. Ambos devolvieron `CONTROL_OK` y código cero. El primero recorrió diez configuraciones y tres umbrales en cada una. Con `--self-test` dieron `VIOLATION paso no invertible en la predicción` y `VIOLATION factor excepcional insuficiente` respectivamente, código 10. Los cuatro resultados fueron idénticos con `-O`.

El control propio muestra que en las cuentas finitas no se pueden suprimir los factores dos por separado. Toma las clases de 1 en $P=\{7,11\},T=\{13,17,19\},S=\{23\}$, $K=2$. Con $n=76$ cada fila completa anuncia el otro primo y hay igualdad en (D2), pues $A=B=2$, $Z=F=0$, $Y=3$. Con $n=78$ se separan residuos módulo 77 en cada fila. Solo la pieza $\{1,78\}$ anuncia el otro primo. Se tiene $A-A_0=2J=2$ y el coste sin excluir esos pasos violaría (D3), pues $B=4>2+2/7+2/11$. Son controles de casos límite, fuera de las franjas asintóticas.
