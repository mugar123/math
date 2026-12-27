# B-329 · Cierre de la verificación por ventanas desde 2503

Orquestador, lote 216. Base d7275364b6e4ca5f20778d30681641fdb28a4c9e, copia d00521354a9a9856f689f09437e179d62ff0095a, estado 130/14/268, rama ventanas_trece. 27 de diciembre de 2026 UTC.

**Alcance.** En todos los enteros entre 2503 y 2662 hay una cobertura desde el 11 y ninguna desde el 13. El corte máximo $L(n)$ vale 11 y el exponente supremo es $\log(11)/\log(n)$. Bastaron cuatro primos fijados en todos los ensayos. Este cálculo no decide dónde haría falta el quinto. Se cierra la búsqueda finita con las listas ya calculadas.

**Prueba.** Las 18 listas de [once.json](once.json) proceden de [B-320](../buscar_trece/testigos.json). Se verifican todas sus clases y todas las posiciones. Entre el último primo de cada lista y la longitud cubierta, ambos incluidos, se restringe la cobertura al intervalo necesario sin perder ningún primo. Los tramos son consecutivos.

En el sentido opuesto se sigue [B-314](../cuatro_trece/informe.md) y el trabajo previo de Balsa y Beltran. Para un tramo $[b,r]$ se fija la lista de primos iniciales $13,17,19,23$. Cada hoja tiene una fase $a$, una longitud $m\le b$ y pesos enteros no negativos $w$ en $[1,m]$, nulos en cada clase de $a$ para los cuatro primos. Se comprueba
$$
      \sum_{j=1}^m w_j>\sum_{29\le p\le r}\max_{c\bmod p}\sum_{j\equiv c\bmod p} w_j ,
$$
con la suma exterior sobre primos. Para cada $0\le t\le b-m$ se insertan los pesos en $[t+1,t+m]$ en orden directo e inverso. Se excluyen así las fases $t+a$ y $t+m+1-a$ módulo $13\cdot17\cdot19\cdot23=96577$. Los máximos no cambian al trasladar o reflejar una lista y solo pueden bajar si se omiten primos por encima del tamaño concreto. Por el resto chino, agotar las fases descarta cualquier tupla de residuos de los cuatro primos. C++ comprueba las tuplas directamente y Python usa la fase común.

| Intervalo | Hojas | Menor margen |
|---|---:|---:|
| 2503–2592 | 498 | 1 |
| 2593–2632 | 713 | 1 |
| 2633–2662 | 906 | 1 |

**Reproducción.** Los certificados se eligieron con programación lineal. La verificación usa solo enteros. La ordinaria comprueba huellas, la primera hoja de cada bloque y todas las coberturas. En el recorrido completo de Python el plegado binario de B-314 constata las cotas sin acarreos. El de C++ usa sumas directas y exige igualdad en cada máximo. Incluye 2117 hojas, 5 326 677 pesos y 789 156 máximos.

```sh
python3 verificar.py
python3 verificar.py --self-test
python3 verificar.py --completo
g++ -O3 -std=c++17 control.cpp -o /tmp/epa329/archived
python3 verificar.py --emitir | /tmp/epa329/archived
```

Evidencia de autor para archivo, sin revisión matemática independiente ni formalización nueva. La ampliación de esta tabla no permite por sí sola deducir una cota límite.
