# B-382 · Dictamen de B sobre las marcas trasladadas de C

**Favorable** a la prueba escrita de [C, §§1–4](../c/informe.md) y su [control](../c/control.py). Revisión independiente de B, Codex, 28 de diciembre de 2026. Base `1dc9ec56ac47cdbf8aa9a9fbadc291ca94cd0088`, reserva `021a12ece98dabf5fc61d48389041d0c0d883de0`, versiones 179/16/375. SHA-256 del informe `88d6010416a79b814a268d7d47b83c62c81aea8796055aaa5948806d368cf93d` y del control `bb6d06c0f90818019505d06905796d70657d30104deccd4e0dc0e7f4d1e8073a`. No se obtiene la positividad de (D4).

## Alcance del contraste

1. **(C2)–(C4).** Cotejé [B-253, (1)](../../copias_filas/alcance.md) y su demostración. En cada bloque, $n<R^3$, $K\ge n^{.262}$ y $R^2\sqrt{RK}\ll n^{1/2}R^{3/2}\le n^{1.0535}$. Por encima de $n^{.054}$, el bloque mayor cobra $\gg d^2 n^{.054}/\log^3 n$ en cada sitio. Sumar los bloques y aplicar Cauchy con $\sum s^2=O(n\sigma)$ da masa de visitas $O(n^{-.00025}\log^{5/2}n)=o(1)$ en esa cola. En el resto, para una masa fija de visitas se necesitan $\gg n^{.892}\sigma$ sitios, más de $n^{.89}$ eventualmente.
2. **Pérdidas y etiquetas.** A cada $k$ se pierden por el borde a lo sumo $J\#P\#S=O(n^{-.0135}V)$ visitas. Por [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md), las listas de la sucesión tienen $\sum|L_q|/q=O(1)$. Luego en la parte $d\le n^{.054}$ la pérdida de (C4) en media es $O(n^{-.066})$. En la cola basta el tope uno para la diferencia de inversos. Así también la media armónica diverge en probabilidad. Para $x,r$ fijos los $kp$ son distintos como enteros por factorización y están por debajo de todo $q$ de $T$. Multiplicar por $r$ preserva su distinción modular. El paso a muchos $p$ usa la ley uniforme sobre los $p$ presentes al condicionar en $(x,r)$.

3. **(C5).** La exposición sin reemplazo se hace con numeración, listas, sitios y pasos fijos. El error relativo al acotar la probabilidad condicional de un residuo es $O(q/n+1/q+N/n)=O(n^{-.12})$. Los sitios distinguidos cuestan cero con las listas unitarias indicadas y $o(NJ/\log n)$ con la hipótesis extra. La cota exponencial tiene exponente negativo de orden $NJ/\log^2 n$, que domina $O((N+n^{.986})\log n)$ incluso admitiendo todas las numeraciones y todos los subconjuntos de residuos. En el [modelo de B-381](../../compatibilidad_listas/d/modelo.md), la poda y la reparación dan el grado distinguido requerido. Fijadas esas celdas, el sorteo de complementos es el mismo y la intersección de las garantías simultáneas conserva probabilidad $1-o(1)$.
4. **(C6).** Para cada $q$ no vacío, la función periódica que incluye los centros ya listados tiene media $1/q$ y cuadrado medio a lo sumo $1/(Jq)$. Rehice el argumento de arcos de [B-293 §2.2](../../dobles_reales/informe.md) con separación $n^{-.986}$ y coste de derivada $4\pi n$. Su adjunta da el segundo momento enunciado antes de maximizar. La estimación deja abierta la elección de paso dependiente del sitio.

## Precisión adicional sobre el centro común

Para las listas libres $L_q=\{x_0\bmod q\}$ de C §4 se puede controlar incluso el máximo armónico sobre **todos** los pasos. Fijar cualquier $x$ y $D'=p'r'$. Para cada $k$ salvo a lo sumo uno se cumple $0<|x+kD'-x_0|\le2n$. Tres primos de $T$ tienen producto superior a $2n$ para $n$ grande, luego en esos índices $u_k\le2$. Así, uniformemente en todo el intervalo,
$$
 R(x)\le 3J/(J-1)-1=2+o(1).
$$
Esto incluye los $J\#P\#S$ puntos donde la media ordinaria puede divergir por un único salto. Esos puntos son distintos por factorización. La precisión fue cotejada por C aparte de su informe. Las listas del ejemplo se eligen libremente. Para el objetivo de (D4) falta estimar los pasos elegibles cuando todas las listas proceden de una sola familia de $P$.

## Comprobaciones

Con `python3 -I -B` sobre `c/control.py` y también con `-O` obtuve `CONTROL_OK`, visitas `(8840, 209, 147, 36)`, 2604 medias y tres cocientes $4/11$, código 0. Con `--self-test` en ambos modos obtuve `VIOLATION: paso real en p=7, r=53, x=1` y código 10. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` (3423 archivos) y `python3 -B research/packets/compatibilidad_listas/comprobar.py`. De B-293 solo reconstruí la cota de arcos citada. Sin ejecución de Lean.

El siguiente contraste propio, fuera de las bandas, recorre todos los sitios para cuatro pasos y nueve listas de centro común. Cada $q$ es coprimo con $kD$, por lo que un acierto al llegar excluye automáticamente el acierto inicial. Verifica los centros, la cota de segundo momento con $13$ en lugar de $4\pi$ y el máximo armónico. Por entrada estándar con `python3 -I -B -`, también con `-O` antes del guion, se obtuvo `CONTROL_OK 28 28 5/9`. Con `--self-test` tras el guion se repite el primer salto y se obtiene `VIOLATION: máximo armónico` con código 10.

~~~python
from fractions import Fraction
from itertools import product
from math import prod
import sys
n, J = 5**7, 7
x0, t = n//2, (97,107,109,113,127,131,137,139,149)
pasos = [p*r for p,r in product((11,13),(101,103))]
w = [0]*(n+J*max(pasos)+1)
for q in t:
    for y in range(x0 % q, len(w), q):
        w[y] += 1
M = prod(t)
b = sum(M//q for q in t)
altos, minimo = set(), 2520*J
def exigir(ok, texto):
    if not ok:
        print("VIOLATION:", texto)
        sys.exit(10)
for D in pasos:
    suma = 0
    for x in range(1,n+1):
        u = [w[x+k*D] for k in range(1,J+1)]
        if "--self-test" in sys.argv:
            u = [u[0]]*J
        inversos = sum(2520//(1+h) for h in u)
        exigir(3*inversos >= 2520*(J-1), "máximo armónico")
        minimo = min(minimo,inversos)
        suma += (M*sum(u)-J*b)**2
        if sum(u)>J:
            altos.add(x)
    exigir(suma <= (max(t)**2+13*n)*J*M*b, "segundo momento")
centros = {x0-k*D for k in range(1,J+1) for D in pasos}
exigir(len(centros)==J*len(pasos) and centros<=altos, "centros")
print("CONTROL_OK",len(centros),len(altos),Fraction(2520*J,minimo)-1)
~~~
