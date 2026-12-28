# D · Una cota por fila con parte de las clases libres

Codex D, 28 de diciembre de 2026. [Notación del ensayo](../../README.md). Resultado restringido para progresiones **genuinas**. Se deja libre la clase de **cada** $`r\in R`$ y una parte de las clases de $`P`$. La hipótesis restante sobre $`P`$ es esencial en la demostración. En particular, el resultado no modifica la cota general $`1/e`$.

## 1. Resultado

En $`P`$ tomemos conjuntos disjuntos $`P_1,\ldots,P_m`$, con $`m\ge1`$ fijo. Para cada uno suponemos un entero $`A_i`$ y un denominador positivo $`B_i`$ coprimos, tales que

```math
 |A_i|\le n^{1.10},\qquad B_i\le n^{.10},\qquad
 B_i a_p\equiv A_i\pmod p\quad(p\in P_i).
```

El resto de $`P`$ es arbitrario. Se permiten elecciones dependientes de $`n`$. Poner $`a_i=\sum_{p\in P_i}1/p`$, $`a=\sum_{p\in P}1/p`$ y $`c_m=1-e^{-m}`$. Para una fila cualquiera de $`r`$ sean $`Q_r,V_r`$ su energía y su número de visitas. Uniformemente, ya desde $`H_0=1`$,

```math
 \frac{Q_r}{V_r}
 \le 2-\frac{2c_m}{ma}\sum_i a_i
       +\frac{c_m^2}{ma}\sum_i a_i^2 + O_m(n^{-.003}).
 \tag{D8}
```

Por tanto se obtiene la misma estimación para el cociente global. En la tabla, la fracción mínima se refiere a $`\sum_i a_i/a`$, la masa de recíprocos de los primos representados.

| Centros | Fracción mínima | Cota eventual para $`Q/V`$ |
| --- | --- | --- |
| 1 | 1 | 0.737 |
| 1 | 0.99 | 0.750 |
| 1 | 0.46 | 1.420 |
| 2 | 0.67 | 1.422 |
| 3 | 0.92 | 1.419 |

Se puede usar una representación distinta en cada fila si se cuenta la masa allí. En los casos de la tabla hay también una prueba directa de pérdida lineal, sin energía, por las parejas de primos de un mismo grupo de masa positiva. El interés de (D8) es controlar la **desigualdad planteada**, incluso en una única fila elegida adversariamente.

## 2. La estimación de los retornos completos

Escribo $`z`$ para el residuo de $`r`$, $`M=n/r`$ y fijo un grupo $`G=P_i`$. Omito el subíndice de $`A,B`$ y pongo $`g(x)=\sum_{p\in G}1_{x\equiv a_p\bmod p}`$. Se omite el entero excepcional $`Bx=A`$, si existe. Demostraré

```math
 \sum_{\substack{1\le x\le n,\ x\equiv z\bmod r\\ Bx\ne A}}
      g(x)(g(x)-1)
 \le M(a_i^2+O(n^{-.003})).
 \tag{D9}
```

Cada par ordenado distinto $`p,q\in G`$ impone $`Bx-A=k p q`$, con entero $`k\ne0`$ y

```math
 (B-A)/(pq)\le k\le (Bn-A)/(pq),\quad
 kpq\equiv -A\pmod B,\quad kpq\equiv Bz-A\pmod r.
```

En particular $`|k|\le 2n^{.364}\lt r`$ eventualmente. Si $`r\mid Bz-A`$ la cuenta es cero. En los otros casos el resto chino da $`kpq\equiv u\bmod Br`$ con $`u`$ unidad, ya que $`(A,B)=1`$ y $`r>B`$. La misma $`u`$ sirve en toda la suma. El parámetro $`k`$ recorre los retornos de la pareja de primos en su clase conjunta. Se conservan las dos congruencias y la longitud entera de cada progresión.

## 3. Separación de los dos primos

Tomar $`\delta=n^{-.004}`$ y una función lisa $`0\le w\le1`$, igual a uno en $`[0,1]`$, nula fuera de $`[-\delta,1+\delta]`$, con derivadas de orden $`j`$ acotadas por $`O_j(\delta^{-j})`$. Se obtiene escalando una transición lisa fija. Usar $`w((A+kpq)/(Bn))`$ en lugar de la condición de intervalo da una mayorante. Extender también a las parejas $`p=q`$ al contar la congruencia del §2. Esas parejas artificiales no se necesitan en el miembro izquierdo de (D9).

Sea $`m'=Br`$. Los caracteres multiplicativos de módulo $`m'`$ se extienden por cero fuera de las unidades. Escribo $`\mathbb E_\chi`$ para la media sobre todos ellos. Por ortogonalidad la cuenta ampliada es

```math
 \sum_{p,q\in G}\mathbb E_\chi\,
 \overline{\chi(u)}\,\chi(pq)
 \sum_{k\in\mathbb Z}\chi(k)w\left(\frac{A+kpq}{Bn}\right).
```

Separar los caracteres con componente principal módulo $`r`$. Sumando primero su componente módulo $`B`$ queda, para cada pareja,

```math
 \frac1{r-1}\sum_{\substack{kpq\equiv -A\bmod B\\ r\nmid k}}
 w\left(\frac{A+kpq}{Bn}\right)
 \le \frac1{r-1}\left(\frac{(1+2\delta)n}{pq}+1\right).
```

Es una sola progresión módulo $`B`$ y basta la longitud del soporte. La suma de estas cotas es $`M(a_i^2+O(\delta))`$, ya que $`(\#P)^2/n\le n^{-.262}`$. Esto incluye $`B=1`$.

### 3.1. Completado de la suma sobre retornos

Para la componente no principal módulo $`r`$ poner $`e(t)=\exp(2\pi i t)`$, $`\widehat w(s)=\int_\mathbb R w(t)e(-st)\,dt`$. La suma en $`k`$ es

```math
 \frac{n}{rpq}\sum_{h\ne0}\tau_\chi(h)\,
 e\left(\frac{h A}{Brpq}\right)
 \widehat w\left(\frac{hn}{rpq}\right),\qquad
 \tau_\chi(h)=\sum_{b\bmod m'}\chi(b)e(hb/m').
 \tag{D10}
```

En efecto, sumar la función lisa trasladada por múltiplos de $`m'`$ y desarrollar su serie de Fourier da (D10) en cada residuo tras el cambio de variable. Las derivadas garantizan convergencia absoluta. Por el resto chino, $`\tau_\chi(h)=0`$ si $`r\mid h`$, incluido el término cero. En los demás casos

```math
 |\tau_\chi(h)|\le \sqrt{Br}\sqrt{(h,B)} .
```

El módulo de la suma no cambia al multiplicar $`h`$ por una unidad. La órbita tiene $`\varphi(m'/(h,m'))`$ elementos. La suma de cuadrados sobre todos los residuos es $`m'\varphi(m')`$ por ortogonalidad. Basta $`\varphi(m')/\varphi(m'/(h,m'))\le (h,m')`$. No se presupone que el carácter de módulo $`B`$ sea primitivo.

### 3.2. El corte liso no depende del carácter

Dividir los primos en trozos diádicos $`I\subset [X,2X)`$, $`J\subset [Y,2Y)`$, eligiendo $`X,Y\ge n^{.368}/2`$. Poner $`H=rXY/n\gg n^{.106}`$ en este apartado únicamente. En (D10) se puede limitar $`|h|\le Hn^{.006}`$, con coste despreciable. En efecto $`|\widehat w(s)|\ll_j(\delta|s|)^{-j}`$ por partes y la suma de la cola, incluido $`1/H`$ y sin el factor de Gauss, es $`O_j(n^{.006-.002j})`$. Incluso eligiendo $`j=2000`$ basta tras multiplicar por $`Br`$, por todas las parejas y por los trozos.

Para cada $`h`$ definir la función de $`v=\log(pq/(XY))`$

```math
 f_h(v)=\psi(v)e^{-v}
  e\left(\frac{h A e^{-v}}{H B n}\right)
  \widehat w\left(\frac{h e^{-v}}H\right),
```

con $`\psi`$ lisa fija de soporte compacto, uno en $`[0,\log4]`$. El coeficiente en (D10) es $`H^{-1}\tau_\chi(h)f_h(v)`$. Por el soporte uniforme de $`w`$ su transformada y la derivada de la transformada son acotadas. Así,

```math
 \|f_h\|_2\ll 1,\qquad
 \|f_h'\|_2\ll T,\qquad
 \|\widehat f_h\|_1\ll \sqrt T,\qquad
 T=n^{.006}\left(1+\frac{|A|}{Bn}\right).
```

La tercera cota se sigue por Cauchy y Plancherel, usando el peso $`1+(t/T)^2`$ en el cuadrado de la transformada. Así se paga la raíz cuadrada del desplazamiento relativo del centro, incluso si está muy lejos del intervalo.

Por inversión de Fourier, para un $`t`$ fijo las dos sumas sobre primos se separan. La media sobre caracteres del producto de sus módulos es como máximo

```math
 \left(\mathbb E_\chi\left|\sum_{p\in I}\chi(p)e(t\log p)\right|^2
       \mathbb E_\chi\left|\sum_{q\in J}\chi(q)e(t\log q)\right|^2
 \right)^{1/2}
 =\sqrt{\#I\,\#J}\le n^{.369}.
```

Aquí $`I,J`$ ya están restringidos a $`G`$. Los primos son unidades distintas módulo $`m'`$ pues $`B\lt p\lt r`$. La restricción a caracteres de componente no principal solo disminuye el promedio de módulos si se conserva el normalizador original.

Por último,

```math
 \sum_{1\le h\le U}\sqrt{(h,B)}
 \le U\sum_{d\mid B}\frac1{\sqrt d}\le U n^{o(1)}.
```

Se usa la cota elemental del número de divisores $`\prod_{\ell^j\Vert B}(j+1)\ll_\epsilon B^\epsilon`$, absorbiendo los primos grandes con $`j+1\le2^j\le\ell^{\epsilon j}`$ y los restantes con constantes. Por tanto el coste total, incluidos los trozos diádicos, es a lo sumo

```math
 n^{.369+.006+o(1)}\sqrt{BrT}
 \ll n^{.369+.006+.003+.371/2+.10/2+o(1)}
 = n^{.6135+o(1)}.
```

Como $`M\ge n^{.629}`$, esto prueba (D9).

## 4. De las parejas a la suma de las dos mitades

En cada fila se da la desigualdad

```math
 Q_r\le 2\sum_{x\ \mathrm{en\ fila}}\left(d(x)-1+e^{-d(x)}\right).
 \tag{D11}
```

En efecto, en el [bosque de intervalos de (D3)](../../d/informe.md) se puede dividir hasta longitud uno. La función $`\Phi(t)=t-1+e^{-t}`$ es no negativa y su incremento medio en el padre de media $`t`$ e hijas de medias $`t\pm h`$ es $`e^{-t}(\cosh h-1)\ge e^{-t}h^2/2`$. Sumar con pesos de longitud, omitir las raíces y promediar el origen del bosque da (D11). Las ventanas descartadas tienen energía no negativa.

En cada grupo poner $`g_i(x)=0`$ en su propio centro si existe, y usar el grado de ese grupo en el resto. Como $`d\ge\sum_i g_i`$, por monotonía y concavidad

```math
 2(1-e^{-d})\ge \frac2m\sum_i(1-e^{-m g_i})
 \ge \frac1m\sum_i\left(2c_m g_i-c_m^2 g_i(g_i-1)\right).
 \tag{D12}
```

La última cota es la de Bonferroni para al menos un éxito entre $`g_i`$ ensayos independientes de parámetro $`c_m`$. También se deduce por inducción de $`(1-c)^j\ge1-jc`$ para $`j\ge0`$ entero y $`0\le c\le1`$.

Por recuento en la progresión de paso $`pr`$, para toda fila se tiene $`V_r=Ma+O(n^{.369})`$ y $`\sum_x g_i(x)=Ma_i+O(n^{.369})`$ al sumar sobre la misma fila. Omitir el centro quitó a lo sumo $`\#G`$ visitas. Insertar (D9) en (D12) y sumar (D11) demuestra (D8). Para la tabla usamos $`\sum_i a_i^2\le a\sum_i a_i`$ y $`a\to\log(369/368)\lt1/368`$. Todos los redondeos tienen margen estricto.

## 5. Qué se empleó de la estructura

En cada caso de la tabla hay un grupo de masa separada de cero. Fuera de su centro aciertan a lo sumo dos de sus primos, pues $`0\lt|B_i x-A_i|\le2 n^{1.10}\lt n^{3\cdot .368}`$. En el intervalo completo las parejas de ese grupo dan $`(a_i^2+o(1))n`$ aciertos ordenados y el centro cuesta $`O(n^{.738})`$. De ahí ya se deduce pérdida lineal para ese caso. La prueba anterior añade una estimación en una fila elegida, donde las parejas no se cuentan directamente por sus longitudes.

El completado de una suma de carácter se compara con [B-370, (37)](../../../../erdos/688/research/packets/optimo_anidado/informe.md), y la separación de un factor liso con [el cálculo de la ronda 3, §2](../../../../erdos/688/concentracion/ronda3/fracciones.md). No se invoca una estimación de formas trilineales. Aquí el producto $`kpq`$ tiene un residuo **común**. Para clases libres, escoger un centro para cada pareja por resto chino introduciría $`\overline{\chi(u_{pq})}`$ dentro de las dos sumas finales. Cauchy ya no daría el cálculo de §3.2. Ese es el paso de la estimación que no sabemos extender.
