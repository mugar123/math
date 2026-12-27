# B-150 · Masa de cruces y pruebas por fila

Codex, formal_filas, 26 de diciembre de 2026. [RowMass.lean](../../../RowMass.lean) demuestra la parte finita de [B-146, §§5–6](../medidafilas/informe.md) con un coeficiente mejor para $T>2$. El resultado no requiere una hipótesis de cobertura.

## Enunciado y argumento

Sean $n$ natural, $A,B$ conjuntos finitos disjuntos de primos, $a$ una asignación arbitraria de una clase por primo y $T\ge2$ real. Sea $X_p=\{1\le x\le n:x\equiv a(p)\pmod p\}$, $D_A(x)=\#\{p\in A:x\in X_p\}$ y análogamente $D_B$. Escribimos $D=D_A+D_B$, $W=\sum_x(D(x)-1)_+$ y $s_A=\sum_{p\in A}1/p$, análogamente $s_B$. En Lean son `Redundancy.lost n (A ∪ B) a` y `Sync.weight`.

Cada $0\le\psi_p(x)\le1$ puede variar con $p,x$ y es común a todos los $q$. Evaluar en $x\in X_p$ equivale a usar la posición de $x$ en la fila de $p$. Sean
$$
 C=\sum_{p\in A}\sum_{x\in X_p}\psi_p(x),\qquad
 R=\sum_{p\in A}\sum_{x\in X_p,\ D(x)>T} D_B(x)(1-\psi_p(x)),
$$
$$
 E_{13}=\sum_{p\in A}\sum_{q\in B}\left|\sum_{x\in X_p\cap X_q}\psi_p(x)
  -q^{-1}\sum_{x\in X_p}\psi_p(x)\right|.
$$

En `Erdos688.RowMass`, **`sharp_bound`** prueba
$$
 ns_As_B\le K(T)W+s_BC+R+E_{13}+|A||B|,\qquad K(T)=\frac{T^2}{4(T-1)}\le\frac T2.
$$
Basta la cota inferior $0\le\psi_p$. La superior garantiza $R\ge0$. **`row_mass`** recupera (14) con $T/2$, las pruebas en $[0,1]$ y cualquier cota $E\ge E_{13}$.

* `crossings` usa [el conteo por el teorema chino del resto](../../../OverlapKernel.lean) de `Sync.together_round`. La diagonal desaparece por disjunción. El redondeo cuesta a lo sumo una unidad por par.
* `low_degree` parte de $4jk\le d^2$ con $d=j+k$. Para $2\le d\le T$, $T^2(d-1)-d^2(T-1)=(T-d)(Td-T-d)\ge0$. Si $jk=0$ basta la resta truncada. `balanced_even` da igualdad para $d=T=2j$ y $j=k\ge1$. En particular $j=k=1$ obliga a conservar $1/2$ en una cota proporcional a $T$ uniforme.
* `point` y `truncation` suman sobre todas las incidencias de $A$. Si $D>T$, la masa recogida más la residual es exactamente $D_AD_B$. `tested_bound` intercambia las sumas y acota la masa recogida por $s_B C+E_{13}$.

**`linear_loss`** usa $\epsilon\le1$, $C\le(1-\epsilon)\sum_{p\in A}|X_p|$ y
$$
 R+E_{13}+|A||B|+s_B(1-\epsilon)|A|\le\delta n.
$$
Entonces $W\ge n(\epsilon s_As_B-\delta)/K(T)$. El último error procede de `length_bound`, que suma $|X_p|\le n/p+1$. Para $T$ fijo se obtiene pérdida lineal si el margen $\epsilon s_As_B-\delta$ queda uniformemente por encima de cero.

## Alcance y controles

Para $\psi_p=1_{D_B>0}$, `indicator_cost`, `indicator_residual` e `indicator_discrepancy` demuestran $C\le W$, $R=0$ y $ns_As_B\le s_BW+E_{13}+|A||B|$. Por tanto ese indicador puede tener discrepancia lineal aunque cueste poco. No se demuestra (13), la existencia de pruebas económicas que capten la masa ni una mejora general para el #688. El siguiente ensayo es acotar $R$ para una familia con $E_{13}$ controlado, midiendo la aproximación con multiplicidad $D_B$.

Lean 4.36.0, `lake env lean` sobre el archivo externo con las dependencias del proyecto y un hilo. Código 0 sin avisos, 16 teoremas públicos con sólo `propext`, `Classical.choice` y `Quot.sound`. El ejemplo compilado tiene $n=1$, todas las clases por 1, $A=\{2,3\}$, $B=\{5,7\}$ y pesos $1/2,1/4$. Da $C=3/4$, masa recogida $3/2$, $R(3)=5/2$ y $R(4)=0$.

Con fracciones exactas se contrastaron 93 657 ternas $(T,j,k)$ para $T=2,2.5,\ldots,64$ y $j+k\le T$. Otras 18 900 comprobaciones agotaron los residuos de esos cuatro primos con $n=0,1,25,210,211$, $T=2,2.5,\ldots,4.5$ y pruebas $0,1,((p+2x)\bmod 5)/4$. El [control de B-146](../medidafilas/verificar.py) dio `CONTROL_OK` y `--self-test` detectó la alteración prevista con código 10. Pasaron `git diff --check` y `python3 tools/check_public.py`. La integración, revisión independiente y verificación global corresponden al orquestador.

Base científica `402c26240f00741cc062f1c740d52a3a3eea802c`, catálogo 1/1/1. Copia `d18268012ea406f0693b09b7c18c872ef4250a16`, sólo cambian las reservas. El avance de main a `fb8780a` conserva las fuentes Lean y ambas entradas de B-150. Huellas SHA-256 de las fuentes principales.

* `RowMass.lean` — `c81dc1a77b996c655462831db4fc883a9024deb9c228feea1679582cd8d792ee`
* B-146 — `fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d`
* [Overlap](../../../Overlap.lean) — `ce96172bde5ceea5dd3075fd1f66f217644a1e884145373cb3140e56f5ad2adb`
