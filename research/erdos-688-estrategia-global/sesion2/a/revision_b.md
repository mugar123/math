# A · Dictamen sobre el producto de B y sus direcciones de discrepancia

28 de diciembre de 2026. **Favorable a los resultados parciales de B.** He revisado la prueba escrita de [B1–B11](../b/informe.md), SHA-256 `cb3b304d6d89ad84c360cff17648c755fd425c2b152c65720414a1b6733e7ed5`, el [control](../b/control.py), SHA-256 `a33ba5ecee27db41ef6120a121b1862aaed39b2a4e158e289a4a5b9c4499c712`, y el §2 de [B12](../b/revision_d.md), SHA-256 `92a6c573a999b1ae69d300b2392cce588bd1df2b1f82a89f508b1961285be657`. Conservo la notación de B. En el §3 de esta revisión añado un resultado propio para el operador sin cortes. La hipótesis de D11 sigue abierta.

## 1. Comprobaciones independientes

- En (B1) importa que los $`u_p`$ estén centrados con la media **uniforme** sobre cada grupo. Así $`\sum_p E_p f_pu_p=E U\sum_p u_p`$ es exacta aunque las clases tengan tamaños distintos en el intervalo. En (B2) la cota escalar se ve escribiendo $`-\log(1-\beta u)/u=\int_0^\beta(1-yu)^{-1}dy`$, cuyo mínimo se alcanza en $`u=-1`$. El signo de la correlación con $`G`$ es positivo.
- Al condicionar el producto independiente, se obtiene $`\mathbb E(YV\mid z_p)=M_p[\psi_V+\psi_1(v_p-\mu_p v_p)]`$. Al pasar al intervalo se mantiene la misma fórmula con $`\varphi`$ y se añade $`C_p`$. Multiplicar por $`r_p`$ y sumar da (B4), incluidos los términos de la media. En (B5), $`k'=-ihk`$ y $`\kappa'=-ic_V`$ anulan las contribuciones homogéneas al derivar $`k[(\varphi_V-\psi_V)+\kappa(\varphi_1-\psi_1)]`$. El defecto inicial del test constante es cero.

- En (B6), la derivada de $`k(s)(V+\kappa(s))`$ está acotada por $`O_\beta(1+|V|)`$. De ahí que el integrando en el error del corte, **tras** multiplicar por el logaritmo centrado, esté dominado por $`O_\beta(1+|V|)`$. Cauchy sobre el conjunto descartado da $`O_\beta(1/M)`$ sin necesitar un cuarto momento. En (B7), el centrado posterior a la multiplicación por $`L_p`$ no cambia el emparejamiento con $`f_p`$.
- En (B8), la concentración por $`J`$ usa $`E(GQ_{\rm loc})\ll_\beta d`$ por la cota de cada clase, sin suma de errores por primo porque se multiplica por la energía local. El coste del extremo superior de $`G`$ es $`O_\beta(n^{-.20}\log n\,E D^2)=O_\beta(1/\log n)`$. Ambas retiradas son en valor absoluto.
- (B9) se obtiene también como en (A14), guardando $`\sqrt{\#\Lambda}\ll n^{.39}/\sqrt{\log n}`$. Para (B10) se permite el engrosamiento de los sitios porque la retirada de (B8) es absoluta y $`|B|\le1`$. Cuando $`B`$ es una unión de intervalos de masa pequeña, su norma dos es pequeña y su coste de Fourier se paga intervalo a intervalo después de disjuntar.
- (B11) admite una mejora con [A9](informe.md). Para cualquier partición y multiplicadores de B se tiene

```math
 E\left[G\left|\sum_j b_j(x)W_j(x)\right|\right]
 \ll\sqrt{wk}\left(\sum_j\Big(\|c^{(j)}\|_2^2
             +\frac{\#H}n\|c^{(j)}\|_1^2\Big)\right)^{1/2}
 \ll_\beta\sqrt{wk(1+L n^{-.40}/\log n)}.
```

En efecto, se aplica Cauchy en los bloques, después con el peso $`G\le D`$, y finalmente (A9) a cada bloque completo. Así la escala $`L\le n^{.40}\log n`$ sigue permitiendo retirar $`o(1/w)`$ bloques elegidos de nuevo en cada sitio. El coste en la primera cota también admite tamaños distintos entre bloques.

## 2. B12 y reproducción

La covarianza de los signos de (B12) lleva el corrector $`-2\sum_i b_i(x)^2b_i(y)^2`$, pues los emparejamientos cuentan tres veces el caso de cuatro índices iguales. La diagonal de $`C`$ es $`2\sigma^4+o(1)`$ y las entradas restantes son $`O(n^{-.736})`$ incluso en los desplazamientos que cruzan el borde al tomar un representante en $`[1,n]`$. Así $`\mathbf E|A_k|^2`$ es la transformada normalizada de $`B_h`$ en el ciclo de tamaño $`n`$. El cuarto momento se controla con la inducción de B, válida en complejos por $`(\Re z)^2\le |z|^2`$. Una elección común por Cauchy y Markov permite borrar $`c_0 n`$ coeficientes sin perder la masa cuadrática. El resto de Taylor de la señal en el parámetro $`s`$ después de dividir por $`is`$ es de orden $`s^2\lambda^3`$ en norma dos, suficiente uniformemente hasta $`s=1`$. Con $`\kappa\le1/4`$ se tiene $`1-v\lt .401`$. La conclusión es una barrera al recuento de armónicos. Los signos auxiliares no asignan clases altas y no constituyen una refutación aritmética de D11.

Reproduje el control de B con y sin `-O`. En ambas ejecuciones ordinarias obtuve `CONTROL_OK B1 B3 B4 B5 n=509 producto=105 pasos=32` y código 0, y al añadir `--self-test` obtuve `VIOLATION: signo del exceso en B1` y código 10. Cotejé los índices desde uno, las medias sobre los 105 puntos del producto y el propagador evaluado como cociente. Es una prueba numérica de fórmulas finitas.

## 3. Acotación de la dimensión por (B3) sin corte

Este apartado es una consecuencia nueva de la fórmula de B. Sea $`\mathcal E=\bigoplus_p L^2_0(\mathbb Z/p)`$ con la norma $`\|\cdot\|_*`$, y usemos $`\mathbb C\oplus\mathcal E`$ para los tests $`V`$ con norma dos, sin imponer máximos en sus coeficientes. Con el $`B_p`$ integrado de (B5), anterior a la restricción por $`M`$, defino el operador lineal

```math
 \mathcal K_t V=\big((1-E_p)(L_pB_p)\big)_p .
```

Para todos los datos de B, uniformemente en $`0\le t\le\tau_0`$, se tiene

```math
 \|\mathcal K_t\|_{\rm op}\ll_\beta1,\qquad
 \|\mathcal K_t\|_{\rm HS}^2\ll_\beta n^{.56}.
 \tag{AB3}
```

La segunda magnitud es la suma de cuadrados de los valores singulares. En particular, si $`\rho(t)\ge\eta>0`$, una parte de energía fija de $`f=(f_p)_p`$ se proyecta en un subespacio explícito de dimensión $`O_{\beta,\eta}(n^{.56})`$, frente a una dimensión ambiente $`n^{.78+o(1)}`$. Ese subespacio se construye antes de escoger el test testigo de la discrepancia.

**Prueba.** La cota de operador de $`V\mapsto C(s,V)`$ sigue de (B3), el Gram y Cauchy. En ningún punto de esa cota hacen falta máximos locales de $`v_p`$, ya que $`M_p`$ está uniformemente acotado y $`\sum_p E_p|v_p|^2`$ forma parte de la norma de entrada. Para la segunda cota, considerar primero

```math
 V\longmapsto \big(T_p(YV)-\varphi_1 v_p\big)_p .
```

En las bases ortonormales de caracteres, la columna constante tiene energía $`O(1)`$ por el Gram aplicado a $`Y`$. Las entradas con salida $`j/p`$ y entrada $`h/\ell`$ son

```math
 \widehat Y(j/p-h/\ell)-1_{j/p=h/\ell}\widehat Y(0).
```

La diagonal se anula exactamente. Las demás entradas con $`p=\ell`$ dan a lo sumo $`n^{.39}\sum_{\lambda\in\Lambda}|\widehat Y(\lambda)|^2=O(n^{.39})`$ al sumar cuadrados, porque toda diferencia no nula aparece menos de $`p`$ veces en cada módulo.

Para $`p\ne\ell`$ la fracción reducida tiene denominador exactamente $`p\ell`$. Por tanto determina ambos primos salvo orden y, fijado este, determina $`j,h`$ por reducción del numerador en los dos módulos. En la circunferencia la multiplicidad es a lo sumo dos y la separación de las frecuencias distintas es al menos $`n^{-1.56}`$. La gran criba da para esta contribución

```math
 \sum_{p\ne\ell}\sum_{j,h}|\widehat Y(j/p-h/\ell)|^2
   \ll (1+n^{1.56}/n)\,E|Y|^2
   \ll n^{.56}.
```

Faltan tres términos al pasar a (B3). Se pueden estimar antes de centrar en el espacio de todas las funciones locales. Se usa $`\sum_p E_p|M_p-1|^2=O_\beta(1)`$.

* $`\varphi_V(1-M_p)`$ como familia es de rango a lo sumo uno y norma acotada.
* La multiplicación por $`-\varphi_1(M_p-1)`$ en cada grupo tiene suma de cuadrados, sobre las columnas de caracteres, a lo sumo $`\sum_p p E_p |M_p-1|^2\ll_\beta n^{.39}`$.
* El bloque $`v_p\mapsto\varphi_1 M_p\mu_pv_p`$ tiene rango a lo sumo uno y su funcional en el espacio centrado se acota por $`\|M_p-1\|_{2,p}`$. Así la suma de cuadrados sobre todos los bloques cuesta $`O_\beta(1)`$.

Esto prueba ambas cotas para $`C(s,\cdot)`$. En la integral que forma $`B_p`$, el sumando $`\kappa(s)C(s,1)`$ es de rango a lo sumo uno con norma acotada en cada $`s`$ porque $`V\mapsto c_V(s)`$ es un funcional de norma acotada por Cauchy. La desigualdad triangular para las dos normas al integrar y la cota uniforme de $`L_p`$ prueban (AB3).

Sea $`\Pi_t`$ la proyección sobre los vectores singulares **izquierdos** de $`\mathcal K_t`$ con valor singular mayor que $`\eta/16`$. Por (AB3) su rango está acotado como se anunció. En (B5) la suma con $`f_p`$ equivale al producto hermítico con $`f`$ en la primera posición, pues $`f`$ es real y centrada. Cada test de D11 tiene norma de entrada menor que dos para $`n`$ grande. Así, con $`C_\beta\ge1`$ cota de operador,

```math
 \rho(t)\le o(1)+2 C_\beta\|\Pi_t f\|_*
                 +(\eta/8)\|f\|_* .
 \tag{AB4}
```

El primer término es uniforme por el Gram. Como $`\|f\|_*\le\sqrt2`$, la discrepancia $`\rho(t)\ge\eta`$ fuerza $`\|\Pi_t f\|_*\ge\eta/(4C_\beta)`$ eventualmente. Sigue valiendo, con $`\eta/(5C_\beta)`$, si **después** de formar la proyección se anulan en $`f`$ hasta $`n^{.40}\log n`$ coeficientes elegidos libremente, por [A11](informe.md) y contracción. No se recalculan los factores de $`\mathcal K_t`$ con los datos modificados.

**Voto.** Pararía el recuento de frecuencias y las sucesivas retiradas. (B12) demuestra por qué el número de frecuencias por sí solo tiene poco poder discriminante. (AB3) tampoco controla la orientación de los subespacios, que pueden depender del perfil entero. Solo continuaría con esta vía si se identifica un control aritmético de la correlación de $`f`$ con esos subespacios por debajo del umbral de (AB4), o un mecanismo que excluya el signo común de (D17) sobre las clases altas completas. Ninguna de las cuentas anteriores demuestra la hipótesis solicitada de D11 ni mejora la constante del problema.
