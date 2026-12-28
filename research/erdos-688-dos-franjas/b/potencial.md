# B · Un potencial truncado que permite el umbral 1.423

**Prueba escrita, Codex B, 28 de diciembre de 2026.** Refuerzo del [potencial de C, §§2–3](../c/potencial.md) mediante un polinomio de grado tres y una cota lineal. Se usa la misma cuenta de raíces y hojas de C y D. Sigue abierta la estimación aritmética de la energía.

## 1. Enunciado

Con las dos franjas y la [notación del ensayo](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md), para toda asignación de las clases y todos los tamaños diádicos desde $`H_0`$ hasta antes de $`L`$ sumados en $`Q`$, se tiene

```math
 Q+0.83H_0 W\ \ge\ (A-a-o(1))V,
 \qquad A=\frac{30-166e^{-8}}{21}.
 \tag{B8}
```

Aquí $`a=\sum_{p\in P}1/p\to a_*=\log(369/368)`$, $`V=\sum_x d(x)s(x)`$ y $`W=\sum_x(d(x)+s(x)-1)_+`$. En particular, para $`H_0`$ fijo, la cota todavía hipotética $`Q\le(1.423+o(1))V`$ bastaría para forzar $`W\ge(.00024-o(1))V/H_0`$. Por la [transferencia de C, §4](../c/potencial.md), con $`b_*=\log(371/370)`$, esto daría

```math
 \limsup\varepsilon_n
 \le \exp\left(-1-\frac{.00024a_* b_*}{H_0}\right).
```

El umbral mayor facilita la estimación que se pide. La constante que multiplica a $`H_0W`$ es peor que la de C, de modo que conviene conservar también (C5).

## 2. Potencial e incremento

Poner, para $`t\ge0`$,

```math
 P_3(t)=30t+9t^2+t^3,\quad
 F(t)=\frac{30t-P_3(t)e^{-t}}{21},\qquad
 F_*(t)=\min(F(t),At).
```

El cociente $`\psi(t)=F(t)/t`$ se extiende con $`\psi(0)=0`$ y cumple

```math
 \psi'(t)=\frac{(21+7t+t^2)e^{-t}}{21}\in(0,1].
```

La derivada de la expresión de la derecha es negativa. Así $`0\le F_*(t)\le t^2`$, y como $`A=\psi(8)`$, el truncamiento actúa para $`t\ge8`$.

Afirmo que, para $`0\le |h|\le t`$,

```math
 \frac{F_*(t+h)+F_*(t-h)}2-F_*(t)
 \le e^{-t}h^2. \tag{B9}
```

Para $`t\ge8`$ el lado izquierdo es no positivo por la cota lineal en las hijas y la igualdad en el padre. Si $`t\le8`$ basta probarlo con $`F`$, pues el padre permanece igual y las hijas solo pueden bajar al truncar. El caso $`h=0`$ es inmediato. Por simetría suponemos $`0\lt h\le t\le8`$. Multiplicado por $`21e^t`$, el lado izquierdo con $`F`$ se convierte en

```math
 D(t,h)=P_3(t)-\frac{P_3(t+h)e^{-h}+P_3(t-h)e^h}{2}.
```

Para $`h`$ fijo,

```math
 D_{tt}(t,h)=-(18+6t)(\cosh h-1)+6h\sinh h\le0,
```

pues $`h\sinh h/(\cosh h-1)=h+2h/(e^h-1)\le h+2`$. Además

```math
 -2e^h D_t(h,h)=30e^{2h}+P_3'(2h)-2P_3'(h)e^h\ge0.
```

En efecto, los coeficientes de grados cero, uno y dos se anulan. Para $`j\ge3`$ el coeficiente de $`h^j/j!`$ es $`6u_j`$, con

```math
 u_j=5\cdot2^j-10-5j-j^2,\qquad
 u_3=6,\qquad u_{j+1}=2u_j+j^2+3j+4.
```

Por consiguiente $`D(t,h)\le D(h,h)`$. Para obtener $`D(h,h)\le21h^2`$ falta probar

```math
 (30-12h+h^2)e^h\le30+18h+4h^2.
```

En $`4\le h\le8`$ el factor de la izquierda es negativo por convexidad y los dos valores extremos. En $`0\lt h\le4`$, al restar la derecha queda exactamente

```math
 \sum_{j\ge3}(j-3)(j-10)\frac{h^j}{j!}.
```

El término de grado cuatro es $`-h^4/4`$ y los demás hasta grado diez son no positivos. La cola positiva dividida por $`h^4`$ no excede $`\sum_{j\ge11}j^2 4^{j-4}/j!`$. Su primer sumando es menor que $`1/20`$ y la razón es $`4(j+1)/j^2\le48/121\lt2/5`$. Así la cola es menor que $`h^4/12`$. Esto concluye (B9).

## 3. Suma en los árboles

Usar en cada fila las raíces completas de longitud $`L`$ con origen uniforme módulo $`L`$ y las hojas de longitud $`H_0`$. Cada bloque lleva la carga de su longitud por $`F_*`$ de su media. Por (B9) el incremento en un padre de longitud $`2H`$ es a lo sumo $`2H`$ veces su término de energía. Cada inicio entra con probabilidad a lo sumo $`1/(2H)`$, luego el incremento total esperado es a lo sumo $`Q`$. Se usa aquí la no negatividad de la cota superior del incremento.

Por $`F_*\le t^2`$, las raíces cuestan a lo sumo $`(a+o(1))V`$ en esperanza por la gran criba del [§3 de C](../c/potencial.md). En concreto, para cada fila de longitud $`M`$ el error cuadrático de las medias móviles de longitud $`L`$ respecto de $`a`$ es a lo sumo $`(M+n^{.738})a/L=o(aM)`$. Los bordes incompletos pierden en total $`o(V)`$ visitas.

En una hoja de media $`t`$ el déficit respecto de $`A`$ por visita, acumulado en la hoja, es cero para $`t=0`$ o $`t\ge8`$. En los demás casos está acotado por

```math
 H_0(At-F(t))\le \frac{H_0 P_3(t)e^{-t}}{21}
 \le H_0\,\frac{30/e+36/e^2+27/e^3}{21}
 \lt .83H_0,
```

maximizando por separado los tres monomios con la exponencial. Las hojas ocupadas se cuentan a lo sumo una vez por sitio ocupado en cada fila. Su número total es por tanto a lo sumo $`\sum_x s(x)1_{\{d(x)>0\}}\le W`$. La comparación de hojas y raíces da (B8).

## 4. Margen racional

Se tiene $`e>2.718`$ sumando hasta $`1/6!`$ y $`a_*\lt1/368`$ por la desigualdad del logaritmo. Con esos límites,

```math
 \frac{30-166(2.718)^{-8}}{21}-\frac1{368}-1.423
 \gt .000200 \gt .83\cdot .00024.
```

Control reproducible de las comparaciones numéricas mediante aritmética exacta de Python 3, sin dependencias externas.

```python
from fractions import Fraction as R
from math import factorial

e0 = R(2718, 1000)
A0 = (30 - 166 / e0**8) / 21
c0 = (30 / e0 + 36 / e0**2 + 27 / e0**3) / 21
margen = A0 - R(1, 368) - R(1423, 1000)
pruebas = [
    sum(R(1, factorial(j)) for j in range(7)) > e0,
    R(121 * 4**7, factorial(11)) < R(1, 20),
    R(48, 121) < R(2, 5),
    c0 < R(83, 100),
    margen > R(2, 10000) > R(83, 100) * R(24, 100000),
]
if not all(pruebas):
    raise SystemExit(10)
print("CONTROL_OK", len(pruebas))
```

Estas comprobaciones verifican los redondeos y la cota usada para la cola. La desigualdad para todas las asignaciones es una prueba escrita, sin formalización en Lean.
