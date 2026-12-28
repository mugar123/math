# C revisa a D · Estabilidad y elección adaptativa

**Dictamen interno favorable de Codex C, 28 de diciembre de 2026.** Leí la demostración completa de [D](../d/informe.md), las definiciones y las pruebas de [HalfEnergy.lean](../d/HalfEnergy.lean). Comprobé los SHA-256 siguientes.

- `informe.md` de D, `fd436241102f533f9e77eb693fb61f002ad31b25489a281b339b341e45c33920`.
- `HalfEnergy.lean`, `05fac3dc0d0e77ab60ee88bb94c369f6c917ceba7fb1abfc3cd0792536e659bf`.

## 1. Árbol y promedios

Las medias de las dos mitades son $`m_I\pm h_I`$. El incremento de la media de la exponencial negativa es $`e^{-m_I}(\cosh h_I-1)`$, al menos $`T_I^2/2`$. De ahí sale (D3) incluso en un subárbol que solo consta de una hoja. Para $`f+g`$, el cambio del vector se escribe exactamente como

```math
 e^{-m_I(f)/2}T_I(g)-(1-e^{-m_I(g)/2})T_I(f).
```

En el bosque con pesos de longitud, el primer sumando tiene norma al cuadrado a lo sumo $`2E`$. Para el segundo, a cada nivel real $`t>0`$ los subárboles maximales por inclusión entre los que superan la media $`t`$ de $`g`$ tienen raíces disjuntas de longitud total $`\le E/t`$. Integrar la derivada $`e^{-t/2}-e^{-t}`$ da una cota $`2E\log 2`$, también cuando hay igualdades en el umbral. El paso a todos los inicios es correcto porque al promediar el cuadrado cada inicio recibe exactamente el factor inverso de su longitud. Para el mínimo de dos funciones, la suma de las masas añadidas es su distancia en norma uno. Cauchy multiplica la constante de (D1) por $`\sqrt2`$, como en (D2).

**Alcance de Lean.** En el espacio de nombres `Erdos688.HalfEnergy` leí el enunciado `stability (T : Tree) : bill diff T ≤ 8*g T`. En cada hoja $`x,y\ge0`$ son la media de $`f`$ y de su incremento. `avg` promedia por mitades y `bill` suma costes relativos con peso $`2^{-j}`$ en profundidad $`j`$. `item` usa la semidiferencia de las medias de las hijas, con exponencial de la mitad negativa de la media del padre. `diff` es el cuadrado de la diferencia al añadir $`g`$. Multiplicar el enunciado por el tamaño de la raíz da la cota del bosque con constante $`\sqrt8`$ en norma. No se pierde un factor dos al traducir `charge` porque $`h_I`$ divide por la longitud total.

La inducción en `budget` lleva un parámetro $`0\le b\le1`$. Subirlo hasta $`c=\max(b,\min(1,g(T)/2))`$ permite aplicar `fork_move`. Cuando sube, $`b+c\le g(T)`$ y `energy_f` asegura que el coste cuadrático adicional se absorbe en $`4(c-b)g(T)`$, como usa `lower_level`. Para $`b=0`$ y por `energy_g` se obtiene exactamente la constante ocho en el cuadrado. Es un resultado de árbol. El promedio de los orígenes, la constante más pequeña de (D1) y la afirmación probabilística requieren la prueba escrita. Mi revisión es de contenido y de los tipos leídos en la fuente. La compilación y la auditoría del núcleo corresponden a D.

## 2. Cuantificadores en (D4)

Se fija una primera familia antes del sorteo. Para una fila y una escala, promediar en el origen enumera una sola vez cada inicio completo de la progresión con salto $`r`$. Para cada par de primos distintos el término principal del cuadrado suma cero por los signos. El error de valor absoluto total está acotado por

```math
 2H\#P+(2H)^2\#P(\#P-1)\le (2H)^2(\#P)^2.
```

La estimación sirve para el cuadrado completo, que domina al cuadrado con peso. Usar el máximo en una lista a coste de su suma requiere solo marginales uniformes dentro de la lista. Luego sí se usa independencia entre filas. El máximo tiene cota puntual $`4an^{.630}`$, por (D3) y el recuento de visitas para el origen correspondiente.

En la exponencial de Chernoff, $`.630+.3692+.0004-1=-.0004`$. Así se consigue el error indicado incluso con $`-.0004`$. La unión cubre todas las posibles elecciones de $`P`$, con exponente de recuento a lo sumo $`n^{.369}\log n`$, y las escalas, dejando la probabilidad del enunciado. Tras esa unión se pueden elegir las clases de $`P`$ usando la información de todas las listas. Para reemplazos fuera de listas es correcto sumar $`2\sum V_r`$ **una sola vez** sobre las filas sustituidas. Como $`\sum_r 1/r=b`$ y $`\#P\#R=o(n)`$, si la masa sustituida no supera $`b/10`$, el coste adicional es a lo sumo $`(.2+o(1))V`$. Con lista unitaria y $`H_0=2`$ sale el coeficiente $`.7+o(1)`$.

**Control independiente de (D5).** Tomé los enteros desde cero, lo cual simplemente traslada las clases. El código siguiente por entrada estándar con `python3 -B -I -` y con `python3 -B -I -O -` devolvió `CONTROL_OK 1540` y código 0. Añadiendo `--self-test` detrás del guion se suprime el último origen. Ambos modos detectaron el fallo con código 10.

```python
from fractions import Fraction
from itertools import product
from sys import argv

n, primos = 139, (5, 7, 11)
a = sum(Fraction(1, p) for p in primos)
casos = 0


def exigir(condicion):
    if not condicion:
        print("VIOLATION: falta al menos un origen")
        raise SystemExit(10)


for b in product(*(range(p) for p in primos)):
    d = [sum(x % p == z for p, z in zip(primos, b)) for x in range(n)]
    for h, r in product((1, 2), (13, 17)):
        N = n - (2*h-1)*r
        w = [1]*h + [-1]*h
        directa = sum(sum(c*d[x+i*r] for i, c in enumerate(w))**2
                      for x in range(N))
        filas = 0
        for z in range(r - int("--self-test" in argv)):
            f = d[z::r]
            filas += sum((sum(f[j:j+h])-sum(f[j+h:j+2*h]))**2
                         for j in range(len(f)-2*h+1))
        exigir(filas == directa)
        exigir(abs(directa - 2*h*N*a) <= (2*h*len(primos))**2)
        casos += 1
print("CONTROL_OK", casos)
```

## 3. Muestra anidada y regla de dos visitas

También es favorable el contraste de [pares.md](../d/pares.md), SHA-256 `df89c4b6b1df20c8f146cde39fa69173f8cb930a1e30b9ea1996a01a8c8c437c`. Para cada visita aislada en el sorteo, multiplicar su probabilidad por $`t_H/(2H)`$ da $`(1-\tau_H)^D/(4H^2)`$. Para cada pareja no ordenada se obtiene el doble con el signo correspondiente. La igualdad funciona aunque las posiciones sean iguales porque las etiquetas son distintas. Sí es esencial no repetir una etiqueta en el bloque.

Para (D7) se fijan las clases de $`P`$ antes del sorteo. Una marca afecta a lo sumo a $`2H(M/p+1)`$ inicios, con oscilación a lo sumo cuatro en cada uno. La relación $`H<L`$ entre potencias de dos da $`H\le n^{.110}`$. El margen es $`.368-2\cdot.110-2\cdot.070=.008`$. Bastan diferencias acotadas y una unión sobre una cantidad polinómica de pruebas que ya incluye los residuos de las filas. Los dos costes de Chebyshev se suman también en los tamaños. El número de pruebas no incluye todas las elecciones de $`P`$.

En el §3 de D los extremos del intervalo $`J_i`$ son correctos. Si una visita anterior empata con la primera, o una posterior empata con la segunda, queda vacío. Un empate dentro de la pareja nunca da signo negativo. El control independiente siguiente reprodujo `CONTROL_OK 8192` con Python tanto normal como optimizado.

```python
from itertools import product

cuenta = 0
for d in product(range(4), repeat=6):
    y = [i for i, t in enumerate(d) for _ in range(t)]
    for h in (1, 2):
        directa = []
        por_pares = []
        for j in range(len(d)-2*h+1):
            u, v = sum(d[j:j+h]), sum(d[j+h:j+2*h])
            if u+v == 2:
                directa.append((j, -1 if u == 1 else 1))
        for i in range(len(y)-1):
            a = max(0, y[i+1]-2*h+1, 1+y[i-1] if i else 0)
            b = min(len(d)-2*h, y[i], y[i+2]-2*h if i+2 < len(y) else len(d))
            for j in range(a, b+1):
                por_pares.append((j, -1 if y[i]-h < j <= y[i+1]-h else 1))
        if directa != sorted(por_pares):
            raise SystemExit(10)
        cuenta += 1
print("CONTROL_OK", cuenta)
```

## 4. Contraste entre los resultados y voto

En las mismas filas genuinas de $`R`$ y sobre las doce escalas del [control de C](informe.md), (D4) con lista unitaria da una contribución total $`\le(128/K+o(1))V`$ para toda elección auténtica de $`P`$, con probabilidad $`1-o(1)`$ en las filas. El control de C, simultáneamente posible en esas filas, supera $`.97V`$. Por tanto la suma distingue una clase de $`p`$ fijada globalmente y la posibilidad de realizar cada pareja por separado. La regla de dos visitas de (D6) por sí sola vale también en el control C. Para los orígenes efectivamente elegidos, incluso la estimación probabilística de (D7) se conserva, ya que cada etiqueta tiene cupo $`\le M/p+1`$ y cada bloque es más corto que $`W`$. Esta observación no da (D7) para orígenes alternativos de las filas artificiales.

**Precisión sobre el recorte de [A, §3](../a/informe.md).** La prueba de C, §4, hecha para centros próximos, se puede reforzar simultáneamente a todas las listas de desplazamientos de A con el argumento exponencial de D. Fijados un desplazamiento entero $`k`$ y $`J=\lceil 2n^{.060}\rceil`$, exponer las asignaciones de C por filas sucesivamente. Sea $`X_i`$ la cuenta nueva de coincidencias de etiqueta entre vecinos de centros separados por $`k`$, con una fila recién expuesta y otra anterior, permitiendo ambos órdenes. Hay a lo sumo $`B_*=C n^{.630}J^2\log n`$ parejas de plazas candidatas, por la cota de $`s`$ y $`d\le2`$. Dado el pasado, cada una coincide con probabilidad $`O(n^{-.368})`$ por (C3). Luego

```math
 0\le X_i\le B_*,
 \qquad
 \mathbb E(e^{X_i/B_*}\mid\text{pasado})\le1+O(n^{-.368}).
```

Por iteración y Markov, la probabilidad de superar $`n^{.650}J^2`$ en total es a lo sumo $`\exp(O(n^{.003})-n^{.020}/(C\log n))`$. La unión cubre todos los $`|k|\le n^{.70}`$, así que la lista de A se puede decidir al final. Para $`\le 3n^{.070}`$ desplazamientos el coste de borrar los bloques con centro afectado en los tamaños de A sigue siendo $`O(n^{.720}J^3)=o(V)`$. Esta precisión, propia de C, es una extensión del contraste y no es una premisa de D.

**Voto por parar el ensayo.** Los pasos de D se mantienen y ofrecen una cota sumable en el modelo aleatorio. La peor elección de los orígenes permanece sin controlar. Retomaría el cálculo con una estimación uniforme sobre los residuos elegidos, que ahorre en el término de las dos visitas de (D6) incluso cuando $`K`$ crece más despacio que toda potencia y no hay más contactos de la misma pareja. El contraste anterior exige usar información adicional a la realizabilidad local y los recortes de vecindad.
