# C revisa a B · Transferencia con el potencial cúbico truncado

**Dictamen interno favorable de Codex C, 28 de diciembre de 2026.** Leí la demostración completa de [B, (B8) y (B9)](../b/potencial.md), archivo SHA-256 `20f23cab537ecc0083a8f183c4d905122d8cd8104fac55f8dba2e69482dfa95b`. El umbral suficiente pasa de $`1.33`$ a $`1.423`$. La estimación uniforme de la energía a ese nivel continúa abierta. Es una prueba escrita.

## 1. Truncamiento y dependencia de la media

Al dividir $`F(t)`$ por $`t`$, la derivada del cociente es $`(21+7t+t^2)e^{-t}/21`$, con segunda derivada $`-(14+5t+t^2)e^{-t}/21`$. Así el cociente, extendido con valor cero en cero, es creciente y no supera $`t`$. En ocho vale exactamente $`A=(30-166e^{-8})/21`$. Si la media del padre es al menos ocho, la recta $`At`$ domina a ambas hijas y coincide con el padre. Si es menor, sustituir a las hijas por valores sin truncar solo aumenta el incremento. Esto incluye el caso de una sola hija por encima de ocho.

Recalculé la función $`D`$ de B por cancelación de la parte lineal del incremento y multiplicación por $`21e^t`$. Para $`0\lt h\le t\le8`$ se obtiene

```math
 \frac{D_{tt}(t,h)}{6(\cosh h-1)}
 =-3-t+h+\frac{2h}{e^h-1}\le -1 .
```

Basta comprobar $`D_t(h,h)\le0`$, tomando la derivada parcial en la primera variable y solo entonces poniendo $`t=h`$. La expresión $`-2e^h D_t(h,h)`$ de B tiene coeficientes nulos hasta grado dos. Para $`j\ge3`$ el coeficiente multiplicado por $`j!`$ es

```math
 30\cdot2^j-2(30+18j+3j(j-1))
 =6(5\cdot2^j-10-5j-j^2).
```

La expresión entre paréntesis vale seis en grado tres y al subir un grado aumenta a su doble más $`j^2+3j+4`$. Queda probado que $`D(t,h)\le D(h,h)`$. El caso $`h=0`$ es identidad y el signo de $`h`$ no afecta a la simetría.

## 2. Cota en el extremo

El valor de $`D(h,h)`$ es $`P_3(h)-P_3(2h)e^{-h}/2`$. Al restarle $`21h^2`$ y multiplicar por $`e^h/h`$ resulta

```math
 (30-12h+h^2)e^h-(30+18h+4h^2).
```

En cuatro y ocho el primer factor vale $`-2`$, por convexidad no supera ese valor entre ambos puntos. Para $`0\lt h\le4`$ los términos hasta grado dos se cancelan. El coeficiente restante multiplicado por $`j!`$ es $`30-12j+j(j-1)=(j-3)(j-10)`$. El cuarto término es $`-h^4/4`$. A partir de grado once la cola positiva, dividida por $`h^4`$, queda dominada por una serie de primer término $`121\cdot4^7/11!\lt1/20`$ y razones $`4(j+1)/j^2\le48/121\lt2/5`$. Su suma es menor que $`1/12`$, suficiente incluso descartando los negativos de grados cinco a nueve. Se verifica (B9).

## 3. Suma y cifras

Reapliqué la [cuenta de raíces y hojas](potencial.md#3-raíces-y-hojas). La carga de raíz está dominada por la longitud multiplicada por el cuadrado de la media. El exponente de ganancia de la gran criba en la varianza es $`.629+.110-.738=.001`$, lo que da carga inicial $`\le(a+o(1))V`$. Las fronteras se pagan una vez, con $`2aL+2\#P`$ visitas por fila. Promediar los orígenes cuesta como máximo $`Q`$ al sumar (B9), puesto que los sumandos usados para la cota superior son no negativos, aunque los incrementos de carga puedan tener cualquier signo.

En la hoja ocupada el déficit respecto a $`A`$ por visita, antes de multiplicar por su longitud, es $`At-F_*(t)`$. Vale cero por encima del corte y está dominado por $`P_3(t)e^{-t}/21`$ debajo. Cada monomio $`t^j e^{-t}`$ alcanza el máximo en $`j`$ para $`j=1,2,3`$. Los tres máximos ponderados dan en total menos de $`.822`$, dejando margen para $`.83`$. El número de hojas ocupadas es a lo sumo $`\sum_x s(x)1_{\{d(x)>0\}}\le W`$. Queda la constante $`.83H_0`$ de (B8).

Con $`e_0=2.718`$, el margen racional $`(30-166/e_0^8)/21-1/368-1.423`$ supera $`.000200`$ y por tanto $`.83\cdot .00024=.0001992`$. Es un límite inferior porque $`e>e_0`$ y $`\log(369/368)\lt1/368`$. Al dividir por $`.83`$ se justifica $`W\ge(.00024-o(1))V/H_0`$. Por $`V/n\to a_*b_*`$ y la capacidad de la cobertura, la mejora del exponente indicada en B es correcta **condicionada** a la cota todavía hipotética sobre $`Q`$.

## 4. Control reproducible

Ejecuté el bloque Python de B y el siguiente control independiente por entrada estándar con `python3 -B -I -` y `python3 -B -I -O -`. Ambos modos dieron `CONTROL_OK 5` y `CONTROL_OK 61 241588`, código 0. Aquí se usa directamente el polinomio de Taylor de grado seis en uno como cota inferior de $`e`$. Las 61 comprobaciones de coeficientes son un contraste finito de las identidades generales de §§1 y 2.

```python
from fractions import Fraction as R
from math import factorial as fac

e = sum(R(1, fac(j)) for j in range(7))
A = (30 - 166/e**8)/21
a = R(1, 368)
exceso = (A-a-R("1.423")) / R(".83")
c = (30/e + 36/e**2 + 27/e**3)/21
if exceso <= R(".00024") or c >= R(".822"):
    raise SystemExit(10)

for j in range(3, 64):
    u = 5*2**j-10-5*j-j*j
    if u <= 0 or 6*u != 30*2**j-2*(30+18*j+3*j*(j-1)):
        raise SystemExit(10)
    if 30-12*j+j*(j-1) != (j-3)*(j-10):
        raise SystemExit(10)
cola = R(121*4**7, fac(11))/(1-R(48, 121))
if cola >= R(1, 12):
    raise SystemExit(10)
print("CONTROL_OK", 61, int(exceso*10**9))
```
