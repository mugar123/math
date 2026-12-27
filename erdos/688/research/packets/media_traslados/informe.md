# B-235 · Un traslado común con masa de pares

Producción de `media_traslados` para Erdős 688, 26 de diciembre de 2026.
Base local `edff57505cb47d0b32c90f96e8ad4fa4a0e2be71`.
Versiones de estado, prioridad y catálogo 70, 10 y 112.

## Pregunta y prueba prevista

Sean $n,h$ naturales con $h\ge1$, $S$ un conjunto finito de primos,
$a:\mathbb N\to\mathbb N$ arbitraria, $w:\mathbb N\to\mathbb R$
no negativa en $[1,n]$ con suma uno en ese intervalo y $\kappa\in\mathbb R$.
Con $s=\sum_{p\in S}1/p$ y $d=\sum_{p\in S}1/p^2$, se supone
$|S|^2\le h(s^2-d-\kappa)$.
Para $D_j(m)=\#\{p\in S:a(p)+j\equiv m\pmod p\}$ se busca un
solo $j\in[1,h]$ con $\sum_{m=1}^n w(m)D_j(m)(D_j(m)-1)\ge\kappa$.

El primer ensayo fija $m$ y cuenta en $j$ con clases
$(p-1)a(p)+m$, después intercambia las sumas. Se comprueba el signo
con $a(p)>m$, el caso de residuo cero y el soporte en los extremos.
La tarea termina en la elección finita de $j$ para su uso en B-236.

## Resultado

[GapTranslate.lean](../../../GapTranslate.lean) demuestra el enunciado.
La única declaración pública es `Erdos688.GapTranslate.pick`, utilizable como
`GapTranslate.pick a hh hs hw hm hk`. Los parámetros implícitos son
`{n h : ℕ} {S : Finset ℕ}` antes de `a` y `{w : ℕ → ℝ} {κ : ℝ}` después.
Se escribe `Sync.diag` para distinguirla de `Finset.diag`.

1. Para $m$ fijo, sea $b_m(p)=(p-1)a(p)+m$. Como $p\ge1$,
   $a(p)+b_m(p)=pa(p)+m$. Al sumar o cancelar $a(p)$ se obtiene
   $b_m(p)\equiv j\pmod p\iff a(p)+j\equiv m\pmod p$.
   Por tanto, los filtros que definen ambos grados son iguales.
2. En [Sync.together_round](../../../OverlapKernel.lean#L91) tomo
   ambas familias iguales a $S$, longitud $h$ y clases $b_m$.
   Para cada par de primos distintos el teorema chino del resto da
   una clase módulo el producto, cuyo recuento difiere de $h/(pq)$
   en a lo sumo uno. La diagonal se elimina tanto en el producto de
   grados como en la masa recíproca. Como `Window.interval h` es
   $[1,h]$ y `pairs D` cuenta $D^2-D$ incluso para $D=0$, queda
   $$
   \sum_{j=1}^h D_j(m)(D_j(m)-1)\ge h(s^2-d)-|S|^2\ge h\kappa.
   $$
3. Multiplico por $w(m)\ge0$, sumo en $m$ e intercambio las dos sumas.
   Por la normalización, el total es al menos $h\kappa$.
   Como $[1,h]$ tiene $h\ge1$ elementos, `Finset.exists_le_of_sum_le`
   da un traslado que alcanza $\kappa$ en la suma ponderada.

Se admite $S$ vacío, $h>n$, $\kappa\le0$ y cualquier valor de $w$
fuera de $[1,n]$. Para $n=0$ la condición de masa uno es imposible.
Si $h=1$, el único testigo es $1$. El lema es uniforme en las clases
y los pesos. El índice elegido puede depender de ambos.

## Comprobaciones

Con $S=\{2,3\}$, $a(2)=a(3)=8$, $n=5$, $h=13$ y masa $1/2$
en cada extremo, el mayor $\kappa$ permitido es $1/39$. En $m=1$
los dos primos aciertan para $j=5,11$, y en $m=5$ para $j=3,9$.
La suma ponderada vale uno en esos cuatro casos y cero en los demás.
En particular, $m=1$, $p=3$, $j=5$ distingue el signo correcto de
la resta truncada $1-8=0$ en naturales y del residuo de $8-1$.

Control independiente del cálculo con Python 3.12.14 y `fractions.Fraction`.
Para $n=5$ recorrí $S=\varnothing,\{2\},\{2,3\},\{2,3,5\}$ y el producto
de $a(p)\in\{0,\ldots,p-1\}\cup\{p,8,2p+1\}$, sin repeticiones.
Para cada $m=1,\ldots,5$ y $j=1,\ldots,31$ coincidieron las dos listas
de indicadores, 42 780 verificaciones. Para $h=1,5,13,31$ y los pesos
proporcionales a $(1,0,0,0,0)$, $(0,0,0,0,1)$, $(1,0,0,0,1)$ y
$(0,1,2,3,4)$ se verificó en 4 416 casos que el máximo de la suma
ponderada domina la media y que esta alcanza $s^2-d-|S|^2/h$ o más.

Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Compilación focalizada desde la copia asignada con las dependencias de la ronda.

```sh
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
prefix=/workspace/scratch/round20
export LEAN_PATH=$prefix/oleans235:$(cat $prefix/leanpath198)
flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o $prefix/oleans235/GapTranslate.olean GapTranslate.lean
git diff --check
python3 tools/check_public.py
```

Los tres controles terminaron con código cero. El control local encontró
2 242 archivos, 418 módulos, 227 lemas y objetivos, 94 investigaciones
y 6 reservas. Salida de Lean para la declaración pública.

```text
'Erdos688.GapTranslate.pick' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Fuentes y relevo

La rama local `r20/media_traslados` se creó tras registrar la reserva
sobre `c72af6a69b4f8d3c9a30f53010f1639e6832d00c`. Solo cambió el
catálogo entre esa referencia y la base de trabajo indicada arriba.
Sin remoto configurado. Huellas SHA-256 cotejadas con la ficha B-235
para sus cinco fuentes y calculadas también para los pasos auxiliares
y la entrega.

| Archivo | SHA-256 |
|---|---|
| `OverlapKernel.lean` | `36aa7bb772db01d891e517a128f228075a8e679164a5eb3c07f8b16f5a15a119` |
| `Energy.lean` | `a86cc36d44d99608b67f7783e1da1274448024fb29ec8ee855f1539de27a8faf` |
| `WindowBound.lean` | `1f4b55185a84b3a13b2b059bc0c1e9873b0e512e636080483ba9eead515dfa46` |
| `RealBridge.lean` | `61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc` |
| `research/packets/brecha_entera/informe.md` | `91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585` |
| `Overlap.lean` | `ce96172bde5ceea5dd3075fd1f66f217644a1e884145373cb3140e56f5ad2adb` |
| `PairCount.lean` | `0cff126990dd193d9b85f84174ecb3ab08f0abbde6010837bb952cba2e2e7cb1` |
| `PrimeBridge.lean` | `e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8` |
| `GapTranslate.lean` | `d5e82a1637725aa014d849b97e5565b0e39faf4f142fbf92c36b068b43b42d4d` |
| `GapTranslate.olean` local | `5cc4ca0fbb914761f0fd3fa5e0f1c06e7c44a664eff1262332f9eb9e507c131f` |

La estrategia de traslado procede de la ficha B-235 del orquestador.
En [B-228](../brecha_entera/informe.md) se consultaron los §§2 y 7.2
como contexto. Aquí se conservan los pesos y se desplazan las clases
para $1\le j\le h$. La prueba finita utiliza la estimación de
`Sync.together_round` y las definiciones formales. No presupone
cobertura, corte, tope de peso ni estimación asintótica.

Para B-236 el primer paso es aplicar B-234 a las clases $a(p)+j$ del
testigo elegido, una vez comprobadas las hipótesis de banda, tope
de peso y positividad de $\kappa$. Quedan a cargo del orquestador
el tratamiento del borde, la deducción asintótica, la revisión
independiente y la integración con las verificaciones completas.
