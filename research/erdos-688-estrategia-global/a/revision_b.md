# Revisión de B y dos controles para el diseño espectral

Revisé el [informe de B](../b/informe.md), SHA-256 `50b837a183cdfbca051f3570570610a48b3591b28d65e658090da292730c9f78`. Distingo la propuesta de B de mi [piloto convexo (B)](informe.md). Los controles de las secciones 3 y 4 usan las bandas de A. La conclusión sobre el piloto convexo cambia mi voto preliminar.

## 1. La condición necesaria y la meta de B

Lectura favorable a la implicación condicional. Si $`h_S`$ es el grado alto y $`M`$ su indicador, en cada posición con $`M=1`$ el exceso completo paga $`d+h_S-1`$. La expansión de $`d`$ da exactamente el signo de (B) porque la transformada usa el signo negativo y se suma en todos los $`j\ne0\bmod p`$. El cuadrado de la norma del vector de prueba es $`\sum_p(p-1)/p^2=a+o(1)`$. Para una subfamilia baja de masa separada de cero, se debe reemplazar $`a`$ en ambas fórmulas por su masa efectiva. La estimación sería uniforme aunque la subfamilia dependiera de las elecciones.

Con $`pq>n`$, el centro entero común da el contraejemplo indicado en el informe. Para descartar los términos de (G) bajo exceso sublineal, considérese uno de sus centros y sea $`t`$ la masa baja explicada. El número de pares que coinciden es $`nt^2/2+o(n)`$ por el resto chino, uniformemente en el centro y la subfamilia. En el posible entero central contribuyen a lo sumo $`O(n^{.742})`$. Fuera de él, tres primos bajos no pueden dividir $`B_i x-A_i`$, pues $`3\cdot .368>1.02`$. Por tanto $`t=o(1)`$. Al probar un término de (G) contra (B), cada módulo aporta $`c_{i,p}(1_{a_p=z_{i,p}}/p-1/p^2)`$, con coste total $`o(1)`$ si los coeficientes están uniformemente acotados. El margen del diez por ciento bastaría. Esta verificación no da la descomposición (G).

Para el piloto de B, $`0\lt Bk+A\ll n^{.255}\lt p`$. Para $`k`$ fijo, la diferencia de dos frecuencias distintas sigue teniendo en el denominador reducido un primo de $`P`$, incluso si las frecuencias proceden de un mismo $`p`$. Una dilatación entera positiva menor que $`\min P`$ conserva la distinción y la cota inferior de separación $`1/(Bn^{.742})`$. Esto responde al riesgo de coincidencia en la criba. Para una frecuencia fija y un mismo $`p`$, el numerador fija $`j\bmod B`$ y después condiciona $`k`$ por una inversión módulo $`p`$. Los márgenes $`.811-.808`$ y $`.188-.1855`$ son positivos. No doy por demostrados aquí el completado con todos los cortes ni la estimación de primos (P).

## 2. Qué añade el recorte respecto a treinta centros

La [ronda 3, §2](../../../erdos/688/concentracion/ronda3/treinta.md) sí permite recalibrar el promedio **contra el grado entero** en las bandas de B. El piloto da centros $`A_i/B`$ con numeradores $`A_i=B u_q-(Aq\bmod B)`$. Son $`O_C(B)`$ centros reducidos no enteros y distintos módulo cada $`p`$ tras agrupar numeradores iguales. Cada grupo alto $`S_i`$ cae en una clase de $`q\bmod B`$. Por suma sobre enteros, $`v_i=\sum_{q\in S_i}1/q\ll(\log n)/B`$. Sea $`t_i`$ la masa de los primos bajos cuya clase concuerda con ese centro. Entonces $`\sum_i t_i\le a`$. Para una coincidencia en $`x`$, los primos que concuerdan con el centro dividen $`Bx-A_i`$, no nulo y $`O_C(n^{1.066})`$. En particular es imposible que coincidan dos altas del mismo grupo o una de ellas con una baja concordante.

Para las bajas restantes, en un bloque $`q\asymp Q`$, $`p\asymp L`$, escribir $`|Bx-A_i|=qt`$, con $`1\le t\le N\ll n^{1.066}/Q`$. Aquí $`Q\gg L^2\gg N`$. La cuenta con caracteres del §2 citado, conservando la norma del indicador de $`S_i`$, cuesta por centro

```math
 \frac{n^{o(1)}}{L}\sqrt{(Q+L^2)(N+L^2)}
 \sqrt{\#\{q\in S_i:q\asymp Q\}}\sqrt N .
```

El coste sigue siendo válido con el corte en $`qt`$ y la condición módulo $`B`$ por el reparto en intervalos diádicos y la biyección de clases unidad de esa prueba. Al sumar por Cauchy en los centros, la suma de las raíces de los cardinales es $`O_C(\sqrt{BQ})`$. El error total es $`\ll n^{.812+.255/2+.066/2+o(1)}=o(n)`$. Como $`t\lt p`$, no hay excepciones de invertibilidad en ese factor. Cambiar $`1/(p-1)`$ por $`1/p`$ cuesta $`o(n)`$ incluso tras sumar todos los grupos, ya que cada clase alta entra una sola vez. Así, con $`b`$ igual a la masa alta usada,

```math
 E(dh_S)=\sum_i (a-t_i)v_i+o(1)=ab+o(1).
```

Esto no estima $`E(dM)`$. El error $`E(h_S-M)=o(1)`$ no controla el producto con $`d`$. En el [§4 de la misma fuente](../../../erdos/688/concentracion/ronda3/treinta.md) se distingue el caso de treinta centros de una condición necesaria para el número creciente de centros. La recalibración por sí sola no vuelve redundante el piloto espectral. Persistiría el problema de pasar de sus fases parametrizadas a las fases libres.

## 3. Falsación de la aproximación convexa con margen fijo

La construcción y el test son de B. Elijo $`r=.016`$ para superar incluso $`\sqrt a\,b`$ y especifico el argumento. En adelante uso $`H=(n^{.50},n^{.60}]`$, $`P=(n^{.368},n^{.39}]`$, $`\Lambda,a,b`$ del [informe de A](informe.md), siempre restringiendo bandas a primos. $`E`$ denota la media en $`[1,n]`$ y $`\mathbb E`$ la esperanza del sorteo.

Tomar $`J=(n^{.60\exp(-r)},n^{.60}]\cap\mathbb P`$. En $`H\setminus J`$ elegir el residuo cero, con indicador de unión $`C`$. Las clases son disjuntas, luego $`c_n=EC\to c=b-r`$. En $`J`$ elegir clases independientes y uniformes, con unión de indicador $`R`$. Sean

```math
 U=C+(1-C)R,\qquad
 \rho_n=\mathbb E R(x)=1-\prod_{q\in J}(1-1/q)\to\rho=1-e^{-r},
 \qquad f=-(C-c_n)(R-\rho_n).
```

En cada una de las dos partes $`C=0,1`$ la media de $`R`$ tiende en probabilidad a $`\rho`$. En efecto, el cambio de una fase modifica la suma normalizada por $`n`$ en $`O(1/q)`$ y $`\sum_{q\in J}q^{-2}=o(1)`$. Por tanto, en probabilidad,

```math
 b-EU\longrightarrow r-(1-c)\rho\in(.00276,.00278),\qquad
 E f^2,\ E(fU)\longrightarrow c(1-c)\rho(1-\rho).
```

Para $`q\in H`$ y $`z\bmod q`$, condicionar en la elección de ese $`q`$ si pertenece a $`J`$. En la suma de $`f`$ sobre $`X_{q,z}`$, cambiar la elección de cualquier otro primo de $`J`$ altera a lo sumo dos términos porque el producto de los módulos supera $`n`$. Por diferencias acotadas, el error simultáneo frente a las esperanzas condicionales es $`O(n^{.30}\log n)`$ con probabilidad tendente a uno. En efecto, hay $`O(n^{.60})`$ variables y $`O(n^{1.20})`$ pruebas. Se puede usar la desigualdad del [§2 de B-73](../../../erdos/688/research/packets/extension/informe.md) con la suma de los cuadrados de las sensibilidades. Este error, normalizado, sumado sobre módulos y multiplicado por $`n^{.005}`$, cuesta $`O(n^{-.095}\log n)`$.

La esperanza es cero para $`q\notin J`$. En $`q\in J`$, para una clase no seleccionada, la diferencia de la probabilidad condicional frente a $`\rho_n`$ es $`O(1/q)`$, de coste total normalizado $`O(\sum_{q\in J}q^{-2})`$ antes del presupuesto. Para la clase seleccionada $`a_q`$ queda a lo sumo $`|E(F X_{q,a_q})|`$, con $`F=C-c_n`$. Por Parseval módulo $`q`$ y [gran criba, proposición 3.1](https://arxiv.org/pdf/1311.6176v1#page=8),

```math
 \sum_{q\in J,\ q\asymp Q}\mathbb E|E(F X_{q,a_q})|^2
 =\sum_{q\in J,\ q\asymp Q}\frac1{q^2}
       \sum_{j=1}^{q-1}|\widehat F(j/q)|^2
 \ll Q^{-2}(1+Q^2/n)\ll 1/n.
```

Por Cauchy, la suma esperada de los módulos cuesta $`O(n^{-.20})`$ por bloque. Incluso tras multiplicar por el presupuesto y sumar los bloques tiende a cero. Markov y las cotas simultáneas dan

```math
 n^{.005}\sum_{q\in H}\max_z |E(fX_{q,z})|=o_{\mathbb P}(1).
```

Aplicando el test dual $`f/\sqrt{Ef^2}`$, la distancia del piloto convexo queda por tanto acotada inferiormente, con probabilidad tendente a uno, por

```math
 \sqrt{c(1-c)\rho(1-\rho)}-o(1)
 >.0465>\sqrt a\,b \quad\text{para } n\text{ suficientemente grande}.
```

Los intervalos numéricos se pueden comprobar con $`\log u=2\sum_{k\ge0}t^{2k+1}/(2k+1)`$, $`t=(u-1)/(u+1)`$, reteniendo diez términos y acotando el resto por $`2|t|^{21}/(21(1-t^2))`$, y con la serie alternada hasta grados cinco y seis para $`e^{-.016}`$.

Este ejemplo refuta el piloto con $`\tau=.003`$, incluso con cualquier umbral estricto inferior a $`\sqrt a\,b`$. **No** refuta el enunciado con un margen suficientemente pequeño ni con exceso $`o(n)`$. La siguiente comprobación muestra por qué se pierde información al controlar todos los tests del dual.

## 4. La misma unión tiene proyección baja despreciable

Permito ahora $`C`$ cualquier máscara binaria determinista, $`J\subset H`$ arbitrario prefijado y en cada $`q\in J`$ una ley $`\pi_q`$ para su fase, con elecciones independientes y $`\max_z\pi_q(z)\le n^{.21}/q`$. Escribo $`U=C\lor R`$ y $`s_J=\sum_{q\in J}1/q`$. Entonces

```math
 \mathbb E\sum_{\lambda\in\Lambda}
 \left|\widehat U(\lambda)-e^{-s_J}\widehat C(\lambda)\right|^2=o(1).
 \tag{1}
```

El error es uniforme para datos prefijados. Para la **fluctuación**, renovar la fase de $`q`$ con una copia independiente, usando primas para los datos renovados. La identidad

```math
 U-U'=(1-U')X_{q,a_q}-(1-U)X_{q,a'_q}
```

permite emplear una sola máscara $`F=1-U`$ en toda la suma. En efecto, por la desigualdad de Efron y Stein,

```math
 \mathop{\mathrm{Var}}(\widehat U(\lambda))
 \le 2\sum_{q\in J}\mathbb E\left|
 \widehat{F X_{q,a'_q}}(\lambda)\right|^2 .
```

La versión usada acota la varianza por media suma de los cuadrados de los cambios al renovar una coordenada. Se sigue al exponer las coordenadas en orden, sumar las varianzas de las diferencias de martingala y aplicar Jensen a la diferencia entre las dos copias promediando sobre las coordenadas aún no expuestas. Luego se usa $`|u-v|^2\le2(|u|^2+|v|^2)`$ y la simetría de las copias.

Condicionar en $`F`$, independiente de las copias nuevas. Por Parseval, el sumando promediado en $`a'_q`$ está acotado por

```math
 \frac{n^{.21}}{q^2}\sum_{l=0}^{q-1}|\widehat F(\lambda+l/q)|^2.
```

El término $`l=0`$ cuesta en total $`O(n^{.21-.50})`$ al sumar primero sobre $`\Lambda`$ por gran criba, pues su separación es al menos $`n^{-.78}`$. Para $`l\ne0`$, por cada $`\lambda`$ y cada bloque $`q\asymp Q`$, las frecuencias distintas tienen separación $`\gg Q^{-2}`$. El coste es $`O(n^{.21}Q^{-2}(1+Q^2/n))=O(n^{-.79})`$ por gran criba. Como $`|\Lambda|\le n^{.78}`$, la suma de varianzas es $`O(n^{-.01}\log n)`$.

Para la **media**, poner $`m_q(x)=\pi_q(x\bmod q)`$. En cada bloque, por ortogonalidad módulo $`q`$ y la gran criba dual,

```math
 \left\|\sum_{q\in J,\ q\asymp Q}(m_q-1/q)\right\|_{L^2(E)}^2
 \ll(1+Q^2/n)\sum_{q\asymp Q,\ q\in J}q^{-1}\sum_z\pi_q(z)^2
 \ll n^{.21}Q/n\ll n^{-.19}.
```

Por suma de normas, $`\sum m_q=s_J+o_{L^2}(1)`$. Además $`\sum m_q^2\le n^{-.29}\sum m_q`$. La aproximación de $`\prod(1-m_q)`$ por $`e^{-s_J}`$ tiene por ello error $`o_{L^2}(1)`$, usando el desarrollo del logaritmo y que $`t\mapsto e^{-t}`$ es 1-Lipschitz para $`t\ge0`$.

Por independencia, $`\mathbb E U=1-(1-C)\prod(1-m_q)`$. La gran criba en $`\Lambda`$ transporta el error de norma dos. La proyección de la constante es $`o(1)`$ por suma geométrica, con lo que queda (1).

Para el §3, $`C`$ es exactamente el grado de las clases que pasan por cero, así que $`\|\widehat C\|_{\ell^2(\Lambda)}=o(1)`$ por la cuenta elemental del [informe de A](informe.md). Esto prueba que existen elecciones genuinas que **superan el umbral del dual convexo y al mismo tiempo satisfacen la estimación espectral (A)** con margen. Con una masa aleatoria fija el exceso de la propia familia $`J`$ tiende en probabilidad, dividido por $`n`$, a $`s_J-1+e^{-s_J}`$ salvo $`o(1)`$ por el mismo cálculo de media y diferencias acotadas. Por eso (1) no es un resultado sobre las fases adversarias de una cobertura crítica.

## 5. Qué intervalo de amplitudes basta probar

Propongo ajustar el [criterio de D contrastado por C](../c/revision_a.md) a dos franjas algo menores y a tests de fase. Para este control uso $`P_0=(n^{.368},n^{.369}]`$, $`H_0=(n^{.50},n^{.501}]`$ en primos, de masas recíprocas $`a_0,b_0`$, ambas separadas de cero. Escribo $`D,U,G=D-U`$ para grado, máscara y exceso alto de $`H_0`$. Bastan los tests

```math
 V=\sum_{p\in P_0,z\bmod p} b_{p,z}(X_{p,z}-1/p),
 \qquad \sum_z|b_{p,z}|\le1\quad(\text{cada }p).
```

Estos tests incluyen $`d-a_0`$ para todo grado bajo genuino y tienen coeficientes de módulo a lo sumo $`1/p`$. No se afirma el recíproco. Si $`E D|V|^{1.01}`$ está uniformemente acotado y $`E G=o(1)`$, entonces $`E(G|V|)=o(1)`$ por Hölder. Como $`E(DV)=o(1)`$ por la separación elemental de frecuencias, se deduce $`E(Ud)=a_0 b_0+o(1)`$. Contradiría el exceso global sublineal. Basta para una mejora estricta en $`1/e`$ sin exigir la estimación (A) para todos los coeficientes de norma dos unitaria.

**Control heredado.** Para $`L\ge n^{.057}`$ vale

```math
 E|V|^2 1_{\{|V|\ge L\}}
 \ll \frac{n^{.0535+o(1)}}{\min(L,n^{.262})}.
 \tag{2}
```

En efecto, para un grado genuino $`d_i`$ de un bloque $`(Y,2Y]`$ de la franja baja se tiene $`n\lt Y^3`$, $`K=\lceil n/Y^2\rceil\gg n^{.262}`$ y, con el número $`s`$ de sus primos,

```math
 s^2\sqrt{sK}\ll n^{1/2}Y^{3/2}\ll n^{1.0535}.
```

Por [B-253, (1)](../../../erdos/688/research/packets/copias_filas/informe.md), para $`T\ge4`$ se obtiene $`E d_i^2 1_{\{d_i\ge T\}}\ll n^{.0535}/\min(T,n^{.262})`$. Los $`m=O(\log n)`$ bloques se suman tomando el máximo puntual de los $`d_i`$ y multiplicando por $`m`$. Para $`d\ge L/4`$ ese máximo es al menos $`L/(4m)`$, por lo que todas las pérdidas son logarítmicas.

Elegir ahora una clase aleatoria de cada $`p`$ con probabilidades que dominen $`|b_{p,z}|`$, completando libremente la masa sobrante. Su grado genuino $`d`$ cumple $`\mathbb E d\ge |V|-a_0`$. Donde $`|V|\ge L`$, resulta $`\mathbb E d-L/4\ge |V|/2`$ para $`n`$ grande. Jensen aplicado a $`(d-L/4)_+^2`$ y la cota anterior para $`d`$ demuestran (2).

Como $`E D^2\ll n^{.002}`$ por (C2) de [la revisión de C](../c/revision_a.md), en $`L\le |V|\lt2L`$ el coste por Cauchy es

```math
 E D|V|^{1.01}1_{\{L\le |V|\lt2L\}}
 \ll n^{.02775+o(1)}L^{.01}\min(L,n^{.262})^{-1/2}.
```

Hasta $`n^{.262}`$ la mayor potencia resulta $`.02775-.49\cdot .057=-.00018`$. A partir de ahí basta $`|V|\ll n^{.369}`$, con exponente $`.02775+.00369-.131\lt0`$. La suma de los bloques restantes es $`o(1)`$.

**Voto final.** Retiraría el piloto convexo con el margen de ejemplo y descartaría una campaña centrada en fases racionales comunes. Preferiría contrastar la integrabilidad uniforme de los tests de fase contra $`G`$ en $`L_0\lt|V|\lt n^{.057}`$ al tender $`L_0`$ a infinito con $`E G=o(1)`$. Para $`|V|\le L_0`$ se paga $`L_0 E G`$. Habría que obtener una cota sumable en las amplitudes intermedias o una estimación conjunta que use la aritmética de las fases libres. Dejaría la vía si solo se recupera el recorte de amplitudes grandes, se tratan elecciones independientes, o se necesita como premisa la separación de las mismas máscaras. **El control de amplitudes intermedias queda abierto y la cota general sigue en $`1/e`$.**
