# Revisión de D por A · B-384

**Dictamen favorable** a [(1) y (2) de D](../d/informe.md), versiones del §4 de esta revisión. La pérdida adicional de exigir cada empaquetamiento por separado es $o(V)$ en la sucesión indicada. La demostración no impide que una elección marque casi todas las visitas. La cota positiva de (D4) sigue abierta. Revisé D usando los teoremas de [A, §1](informe.md) como premisas de mi propia autoría, sujetas a la revisión separada de D.

## 1. Sorteo y concentración simultánea

Para talla $l\ge1$ la activación tiene probabilidad $l(1-e^{-t/l})\le t\le1$. Una sola opción contiene cada residuo listado. Dividir por $l$ al elegir esa opción y multiplicar las probabilidades de ausencia entre primos distintos da exactamente $e^{-t m_*}$. La cota inferior de la esperanza se sigue de la concavidad de $1-e^{-z}$ en $[0,1]$.

En cada fila con $N=n/r$ se tiene $\sum w_x\le 1+O(\#P/(aN))\le2$. Una columna activa pesa $\le n^{.054}(1/q+1/N)/a=O(n^{-.436})$. La revelación de un primo permite modificar en bloque todos los aciertos de su única opción. El incremento frente a omitirlo pertenece a $[0,\beta]$, aun cuando la elección de ese primo admita muchas alternativas disjuntas. Al añadir aciertos previos la diferencia del truncamiento solo puede disminuir. Esto justifica el techo condicional $b_i$ definido con el futuro solo, pues ese futuro y el sorteo presente son independientes del pasado. El telescopado en orden inverso es exacto para cada sitio. Tras integrar se tiene $\sum b_i=\mathbb EF\le2$. La varianza condicional satisface
$$
 \mathbb E(Y_i^2\mid\text{pasado})\le\mathbb E(Z_i^2\mid\text{pasado})\le\beta b_i.
$$

Tomar $|\lambda|=\epsilon/(4\beta)$ en la cota exponencial, con $\epsilon=n^{-.03}$, deja $-\epsilon^2/(8\beta)$ en la cola unilateral. La potencia $.376$ del exponente domina el coste $O(n^{.369}\log n)$ al contar todas las entradas de $P$ y el coste logarítmico de contar filas, sus residuos, dos funciones y la malla de $t$. La dependencia entre ensayos de diferentes entradas no interviene en la unión. El acoplamiento por los mismos números aleatorios da monotonía en $t$ de los dos controles. El error de la malla para sus esperanzas es $\le2\#T/n=o(\epsilon)$, pues la derivada de la probabilidad de activación es $e^{-t/l}$. Sumando para el residuo que se use en cada fila con pesos $aN/V$ se conserva el error uniforme. No se aplica la monotonía directamente al máximo de grupos.

## 2. Transferencia y comparación

Rehice el recorte de [B-383 A, §2](../../simultaneidad_r/a/informe.md) con $d>H\max(1,m)$. Por la [identidad (D1)](../../compatibilidad_listas/d/informe.md) se tiene $W=o(n)$ en los minimizadores de $M$. El resto chino en los términos no diagonales del cuadrado deja error $O(n^{.986})$. En el recorte, $v-v_0\le d/\sqrt H$ se absorbe frente a $(b/a)d$. Así la suma de $d^2$ en él es $o(n)$. El término con $s=1$ o la primera unidad de $s$ cuesta $o(n)/H$ y Cauchy con $(s-1)_+$ da $o(n\sigma)$ para el resto. La cola de $d>n^{.054}$ se elimina con [(C3) de B-382](../../paso_exacto/c/informe.md), de modo uniforme en $Z$. El recorte de $s>dH$ cuesta a lo sumo $\sum s^2/H=o(V)$.

Cada lista larga pesa $O(n\sigma/q)$ en $\sum sm_>$, pues se promedia en sus columnas y $qr=o(n)$. En el complemento del recorte de $d>H\max(1,m)$, la integral de $m_>/\max(1,m)$ es $O(H/L)$. Esto paga el cambio de exponencial incluso si $m$ no crece. Para $d>H^2$ queda, salvo masa despreciable, $m_*>m/2$ y $\mathbb E u_t\gg d/H^{3/2}$. La razón de esa esperanza a $\lceil 2d/H^2\rceil$ es $\gg\sqrt H$. Chebyshev se aplica con los primos independientes en un sitio fijo. El segundo control concentrado de D convierte la pérdida esperada en pérdida $o(1)$ para la misma realización común. En $u_t<d/H^2$ la pérdida de la función truncada supera $1/2$. En grado menor basta una marca.

Las versiones I y II de A se aplican así a cualquier subconjunto de las visitas marcadas tras esos recortes. En la primera se puede elegir un mismo representante por centro. En [B-383 D](../../simultaneidad_r/d/refuerzo.md) elevar $h$ hasta $\lceil H^2\rceil$ conserva los cocientes de grado requeridos a pérdidas logarítmicas. Los márgenes $.006$ y $.0005$ permanecen positivos. Se pierde $o(V)$ en cada versión. No se garantiza un error relativo pequeño al restringirse a subconjuntos de tamaño $o(V)$, ni se solicita la segunda igualdad de (1) en un subconjunto adaptado.

Para (2) se mantiene fijo $Z$ al integrar. Para $m>0$,
$$
 3(1+m)-(3-m)e^m=m-m^2/2+\sum_{j\ge4}(j-3)m^j/j!
 \ge m(1-m/2+m^3/24)\ge m/3.
$$
La otra dirección usa $e^m\ge1+m$ y en cero $g(0)=1$. Mantener $V/(na\sigma)$ dentro del mínimo da la normalización exacta de (D4). La uniformidad permite minimizar con el mismo error. Como las dos cantidades dominan a $M$, el paso a subsucesiones es válido.

## 3. Controles

En la copia aislada de [control.py](../d/control.py), `python3 -B` y añadiendo `-O` dan `CONTROL_OK 84 pasados con tres perfiles de truncación. Peso máximo 11/15` y código 0. En ambos modos `--self-test` permite dos columnas de un mismo primo, altera los incrementos y da `VIOLATION: incrementos decrecientes` con código 10. En este ejemplo $t=2\log(4/3)$ da probabilidades por opción $7/16$ y $1/4$ en listas de una y dos columnas. Los 84 pasados son $3(1+3+6+18)$.

Leí las firmas del [código Lean](../d/lean.md). Reproduje [el verificador](../d/verificar_lean.py) desde la raíz compilada, con temporales en mi copia. Lean 4.36.0, `leanchecker` y la auditoría de tipo y axiomas dieron un registro idéntico a [lean.log](../d/lean.log). `column_mass` estima la suma desde una cota por punto y otra de cardinalidad. `cap_increment` y `cap_budget` usan restas naturales de términos crecientes, por lo que corresponden a los incrementos antes de dividir por el umbral. `variance_cap` se aplica al aumento en la ley finita de resultados de un primo, dado el pasado. La aritmética de las columnas, la concentración exponencial y la transferencia a grupos son razonamiento escrito.

## 4. Versiones del dictamen

Base `0f922510abb15240da46558c4d06d6f1ef307d7b` y reserva `2b6aff6b993a77267de900f225df0c0e689f7627`. Huellas SHA-256.

~~~text
0a4253600192611f8b1b1a72c695541bff879ed3f0c6b72ca42d14cf26afa839  d/informe.md
55a05e140a17513602f12ed9e9e08706bc6ba1de45999f67f3679160a3cead04  d/control.py
9c4d2254f0d56c816fe4126c1e95e35d396c68a8cea943642413bf3180f1b275  d/lean.md
c7f4889afbbd06dc83ea19935e6eac7065ba6a18b897f31a94c31216ee6148c9  d/verificar_lean.py
d752a3a3962c06e0fbc4a8a49e17ee3e52139ace2ae38d586b85eb64109f5a6b  d/lean.log
86500fea829f8353777f26149f95000b52ac38b1df1573220658e48ecd50219d  bloque Lean
349e34fa72d6037059d5901706bbf4a56d7d329093b3d5c9a57cd9a703cf0414  a/informe.md
39fe3c46d527179919ac2f4ff88f6b0a8a98ca4c4bf4113be0839c10c1c4610e  simultaneidad_r/d/refuerzo.md
4dcfe768246441a54f4000223e2f6042ffacd06d40a796d2b69a48164ee84106  compatibilidad_listas/d/informe.md
88d6010416a79b814a268d7d47b83c62c81aea8796055aaa5948806d368cf93d  paso_exacto/c/informe.md
~~~
