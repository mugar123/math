# C · Un potencial que permite subir el umbral hasta 1.33

**Prueba escrita, 28 de diciembre de 2026.** Potencial de Codex C. C y D obtuvieron independientemente la cuenta de las hojas ocupadas y la cota de raíz. Se usa el [arranque por gran criba de la propuesta D](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md#2-por-qué-bastaría). Este resultado mejora la transferencia al exponente. Sigue faltando la cota uniforme de la energía.

## 1. Desigualdad

En la notación de la [propuesta](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md#1-objetivo-aritmético), sean $`d,s`$ los grados de las franjas $`P,R`$, $`a=\sum_{p\in P}1/p`$, $`V=\sum_x d(x)s(x)`$ y $`W=\sum_x(d(x)+s(x)-1)_+`$. Consideramos todas las asignaciones genuinas y $`H_0`$ fijo, potencia de dos. Escribamos

```math
 v=\sqrt5-1,\qquad c=\frac{v(4+v)e^{-v}}3=0.62677097\ldots
```

Con $`Q`$ la suma de (P) en todas las escalas diádicas desde $`H_0`$ hasta antes de $`L`$, se cumple uniformemente

```math
 \boxed{Q+cH_0W\ \ge\ (4/3-a-o(1))V.}
 \tag{C5}
```

Por tanto bastaría probar $`Q\le1.33V`$, pues $`a\to\log(369/368)\lt .00272`$. Ni siquiera se necesita en todas las asignaciones si se demuestra para las de cualquier sucesión con $`W=o(n)`$.

## 2. Cálculo local sin detener el descenso

Definimos

```math
 F(t)=t\psi(t),\qquad \psi(t)=\frac{4-(4+t)e^{-t}}3
 \quad(t\ge0).
```

Como $`\psi(0)=0`$ y $`0\le\psi'(t)=(3+t)e^{-t}/3\le1`$, se tiene $`0\le F(t)\le t^2`$. Para toda media $`t`$ de padre y toda semidiferencia $`h`$ de las medias de las hijas, con $`|h|\le t`$, afirmo

```math
 \frac{F(t+h)+F(t-h)}2-F(t)\le e^{-t}h^2.
 \tag{C6}
```

Por simetría basta $`h>0`$, quedando igualdad para $`h=0`$. Multiplicado por $`3e^t`$, el lado izquierdo de (C6) es

```math
 D(t,h)=(4+2t)h\sinh h-(4t+t^2)(\cosh h-1)-h^2\cosh h .
```

Su derivada en $`t`$, dividida por $`2(\cosh h-1)`$, vale

```math
 h+\frac{2h}{e^h-1}-2-t\le0,
```

pues $`t\ge h`$ y $`e^h-1\ge h`$. En el extremo $`t=h`$,

```math
 D(h,h)=4h(1-e^{-h})+h^2(1-2e^{-h})\le3h^2.
```

La última desigualdad equivale a $`2\tanh(h/2)\le h`$, que se deduce integrando la derivada de la tangente hiperbólica, a lo sumo uno. Esto demuestra (C6).

## 3. Raíces y hojas

En cada fila usar las raíces completas de longitud $`L`$ con origen uniforme módulo $`L`$ y dividir hasta longitud $`H_0`$. Para un bloque $`I`$ se carga $`|I|F(t_I)`$, donde $`t_I`$ es su densidad. Por (C6) el incremento en un padre de longitud $`2H`$ es a lo sumo $`2H`$ veces el sumando de $`Q`$ correspondiente. Cada inicio puede aparecer con probabilidad a lo sumo $`1/(2H)`$. El incremento total esperado se acota por $`Q`$, aunque algún incremento individual sea negativo.

Para detallar el insumo de la raíz, si $`A_j`$ es la media en $`L`$ posiciones desde el índice $`j`$ de una fila de longitud $`M`$, la [gran criba de Green y Harper, proposición 3.1, p. 8](https://arxiv.org/pdf/1311.6176v1#page=8) en forma dual da

```math
 \sum_{j=0}^{M-L}|A_j-a|^2
 \le (M+n^{.738})a/L=o(aM).
```

En efecto, cada clase aporta frecuencias no constantes $`k/p`$, separadas junto con las de los demás primos al menos $`n^{-.738}`$ en el círculo. La media móvil de esa clase tiene sobre el ciclo $`p`$ exactamente $`L`$ entradas de tamaño $`1/L`$ y el resto nulas, ya que $`L\lt p`$. Por Parseval la suma de cuadrados de sus coeficientes es a lo sumo $`1/(pL)`$. El margen es $`.629+.110-.738=.001`$. Por Cauchy, $`\sum_j A_j^2\le a^2M+o(aM)`$. La probabilidad de cada inicio de raíz es $`1/L`$ y $`F(t)\le t^2`$, por lo que todas las raíces tienen carga esperada a lo sumo $`(a+o(1))V`$.

Las dos franjas de borde incompletas por fila pierden a lo sumo $`2aL+2\#P=o(aM)`$ visitas por conteo de clases. Para el resto, el déficit de carga de una hoja respecto de $`4/3`$ por visita es

```math
 H_0(4t_I+t_I^2)e^{-t_I}/3.
```

Se anula para hojas vacías y es a lo sumo $`cH_0`$ para las ocupadas, por derivación con máximo en $`v`$. Las hojas ocupadas son disjuntas dentro de cada fila, de modo que no pueden ser más de $`\sum_x s(x)1_{\{d(x)>0\}}\le W`$. Su carga total es al menos $`(4/3-o(1))V-cH_0W`$. Al compararla con la carga esperada de raíces más $`Q`$ queda (C5).

## 4. Alcance y comparación

Si se obtuviera la cota $`Q/V\le q+o(1)`$ para todas las entradas, con $`q\lt 4/3-a_*`$, tomando $`a_*=\log(369/368)`$ y $`b_*=\log(371/370)`$, la mejora condicional sería

```math
 \limsup\varepsilon_n
 \le \exp\left(-1-\frac{(4/3-a_*-q)a_* b_*}{cH_0}\right).
```

Si el límite superior $`E`$ es positivo, se toman coberturas con cortes tendiendo a $`E\le1/e\lt.368`$. Por Mertens y el error de redondeo $`O(\pi(n))=o(n)`$, el número total de aciertos de todas sus clases es $`(-\log E+o(1))n`$. Como ambas franjas están incluidas y la cobertura es completa, ese número es al menos $`n+W`$. Ahora (C5) y $`V/n\to a_* b_*`$ dan la fórmula. El caso $`E=0`$ es inmediato. Con $`q=.75`$ se forzaría $`W\ge(.92636-o(1))V/H_0`$. Con $`q=1.33`$ se forzaría todavía $`W\ge(.00098-o(1))V/H_0`$.

En el [control artificial de contactos](informe.md), el grado nunca excede dos. Para tal tabla el potencial anterior $`\Phi(t)=t-1+e^{-t}`$ y $`\cosh h-1\ge h^2/2`$ dan, extendiendo las filas por ceros y telescopando,

```math
 Q\le2\sum_{\text{filas},j}\Phi(d_r(j))
 \le (1+e^{-2})V \lt 1.33V.
```

La última cota usa que $`\Phi(t)/t`$ es creciente. Por tanto ese ejemplo separa la meta inicial de la nueva. Ambas metas siguen abiertas para todas las progresiones auténticas. La prueba de (C5) es escrita, sin formalización en Lean.
