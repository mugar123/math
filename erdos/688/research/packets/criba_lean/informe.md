# B-181 · Una criba finita para trasladar las listas

Orquestador, 26 de diciembre de 2026. Revisión de partida `9b92c2fd7b71ac2891da781d39c18a51e394f1a4`, copia `9759702e8dbbad6e9dda9627314cd74e7a33eac9`, versiones 24/6/43.

## 1. Objetivo exacto

En [B-177](../promedio/informe.md) se usaba como hipótesis una desigualdad cuadrática para las indicadoras centradas. Queremos demostrarla con constante explícita, sin tomar la criba grande como axioma, para cualquier lista de residuos en cada primo. Se pretende que la cota todavía sea útil cuando el número de traslaciones sea de orden apenas superior al cuadrado del mayor primo y la densidad de todas las listas tienda a cero.

Sea $H>0$ entero, $P$ un conjunto finito de primos con $pq\le H$ para todos $p,q\in P$, **incluidos los iguales**. Para $p\in P$ sea $M_p\subseteq\{0,\ldots,p-1\}$, $\theta_p=|M_p|/p\le b$ y $a_p$ un natural cualquiera. Escribamos $F_p(h)=1_{\{(a_p+h)\bmod p\in M_p\}}$. La conclusión de [quadratic](../../../SieveQuadratic.lean) es, para cualesquiera números reales $c_p$,
$$
 \sum_{h=0}^{H-1}\left(\sum_{p\in P} c_p(F_p(h)-\theta_p)\right)^2
 \le (2+8\pi^2)H b \sum_{p\in P}c_p^2.                                      \tag{1}
$$
La normalización es una **suma** sobre los traslados. La cota es uniforme en todos los residuos, en las listas y en $P$. Una lista puede ser vacía. Si $P$ es vacío la desigualdad dice $0\le 0$.

## 2. Prueba

Sea $e(x)=\exp(2\pi i x)$.

1. [SieveGrid](../../../SieveGrid.lean) demuestra la ortogonalidad de las potencias de las raíces de la unidad por suma geométrica. Para índices $i$ de un conjunto finito y enteros $0\le j_i<H$ sin repeticiones se obtiene
$$
 \sum_{0\le h<H}\left|\sum_i z_i e(h j_i/H)\right|^2=H\sum_i|z_i|^2 .
$$
2. [SievePerturb](../../../SievePerturb.lean) permite reemplazar $e(j_i/H)$ por $e(j_i/H)d_i$, si $|d_i|=1$ y $|d_i-1|\le L/H$. En efecto $d_i^h=1+\sum_{t<h} d_i^t(d_i-1)$. Para cada $h$ la norma al cuadrado de la nueva suma es a lo sumo dos veces la original al cuadrado más $2H$ veces la suma, sobre $t<h$, de las normas al cuadrado con coeficientes $z_i d_i^t(d_i-1)$. Ampliamos esta última suma a todos los $0\le t<H$ **después** de Cauchy. Sumando en $h$ usamos la identidad del primer paso para cada $t$. El resultado es una cota por $(2+2L^2)H\sum_i|z_i|^2$.
3. [SieveNodes](../../../SieveNodes.lean) toma los nodos $j_{p,k}=\lfloor Hk/p\rfloor$ con $1\le k<p$. Dos fracciones distintas $k/p,l/q$ se separan al menos $1/(pq)\ge1/H$, y una igualdad entre ellas obliga a $p=q$ y $k=l$. Los nodos son distintos. El factor corrector $e(k/p-j_{p,k}/H)$ difiere de uno en norma a lo sumo $2\pi/H$. Así podemos tomar $L=2\pi$.
4. [SieveMenus](../../../SieveMenus.lean) expande $F_p(h)$ en las frecuencias $k/p$ con coeficientes
$$
 u_{p,k}=e(k a_p/p)\cdot p^{-1}\sum_{z\in M_p}\overline{e(k z/p)}.
$$
El modo cero es exactamente $\theta_p$. Parseval en la malla de tamaño $p$ da $\sum_{0\le k<p}|u_{p,k}|^2=\theta_p$, y al quitar el modo cero queda a lo sumo $\theta_p$. Los elementos de la lista deben ser representantes reducidos en el sentido $z<p$.
5. [SieveQuadratic](../../../SieveQuadratic.lean) reúne en un solo conjunto las etiquetas $(p,k)$ con $1\le k<p$. Con $z_{p,k}=c_p u_{p,k}$ se tiene $\sum |z_{p,k}|^2\le b\sum c_p^2$. Los pasos anteriores dan (1).

## 3. Qué falta para bajar la cota

En [SieveConclusion](../../../SieveConclusion.lean), `menu_shift` usa (1) para aplicar [finite_shift](../../../AnchorCriterion.lean) con $D=(2+8\pi^2)Hb_1$. Se mantienen las demás hipótesis del [criterio de B-177](../promedio/informe.md), en particular la admisibilidad de cada primo, el presupuesto, la cota $W$ sobre la pérdida original, los tamaños y el margen numérico estricto (2) de ese informe. Se obtiene un solo traslado de las clases y una parte ofrecida de masa $\le m$ que supera el número $K$ de ternas ancladas.

Por contraposición, `loss_forced` parte del tope $\le K$ para cada **parte** de masa $\le m$ y cada elección de un elemento de su lista por primo de esa parte. Con la misma desigualdad de margen se concluye $W<\operatorname{lost}(n,P,a)$ para **todo** perfil libre $a$. La pérdida es la suma del exceso de incidencias, sin dividir por $n$.

Eliminar la hipótesis de criba deja dos trabajos distintos. El primero es verificar las desigualdades escalares para la banda y los parámetros de [B-171](../ofertas_fijas/alcance.md). El segundo es demostrar que para cada tamaño suficientemente grande existe una familia con el tope simultáneo. La criba por sí sola no prueba esa existencia.

## 4. Falsación y cobertura

La diagonal $p=q$ de la hipótesis impide índices repetidos aun si solo hay un primo. El caso $H=1$, $p=3$, $k=1,2$ muestra que quitar la diagonal rompería el paso 3. Con $H=p^2$ la separación por nodos sí funciona. Otro ensayo es la lista $\{0,p\}$, donde sumar dos términos para indicar una sola clase duplicaría el valor. La hipótesis $z<p$ elimina ese caso. El modo cero, las listas llenas y las vacías se tratan sin dividir por su densidad. La evaluación en $h=0$ no usa un resto negativo.

## 5. Reproducción de autor

Las seis fuentes se comprobaron en orden de dependencia con Lean 4.36.0, las bibliotecas de la copia de integración y salida en un directorio temporal de módulos. La primera pasada detectó cuatro usos de nombres obsoletos y un argumento de simplificación sobrante. Se corrigieron y se repitió la prueba con los avisos tratados como errores. Las 33 consultas de axiomas dieron solo `propext`, `Classical.choice` y `Quot.sound`. Una vez incorporadas las fuentes a Lake se puede reproducir la prueba en la raíz del proyecto con

```sh
lake build SieveConclusion
for m in SieveGrid SievePerturb SieveNodes SieveMenus SieveQuadratic SieveConclusion
do
  lake env lean -DwarningAsError=true "$m.lean" || exit 1
done
```

Pasaron asimismo `git diff --check` y `python3 tools/check_public.py` en la copia del autor. La comprobación de correspondencia entre tipos y objetivo, la repetición desde la fuente y el control externo de axiomas son etapas de integración separadas.
