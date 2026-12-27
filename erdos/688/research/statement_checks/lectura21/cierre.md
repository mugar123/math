# Informe de revisión complementaria — B-165, fase 3

Versión `103d0f4121a15e2952683581f1404d0e26ab693b`, revisiones 18/5/27. **No he ejecutado nada**: no dispongo de herramientas. Las ocho compilaciones, el control `anexo.py` y las salidas de `#print axioms` son trabajo del orquestador; los leo como material textual, no como verificación propia. Examino sólo las seis reservas de §4 del dictamen previo.

## 1. Reserva 2 — símbolos ausentes

`suplemento.txt` aporta las firmas que faltaban: `primes_nodup`, `smallPrimes` (filtro `p*p ≤ n` sobre `primes n`, coherente con `smallPrimes_eq_band` y `smallHits_eq`), `smallPrimes_nodup`, y `crosses n = rect n ++ extraRect n` con sus cuatro constituyentes. Admitidas como lemas, cierran los usos que señalé:

- `local_cost` usa `degree_hits a m (primes_nodup n)` para `degree (primes n).toFinset = total (primes n)`: la hipótesis `Nodup` queda ahora cubierta.
- `nodup_toList` y `toList_toFinset` tienen firma archivada contra `Mathlib/Data/Finset/Dedup.lean` 4.36.0 con digest; `anexo.py` sólo coteja el paquete si existe localmente, y su salida no está entre el material, de modo que **no consta cuál de las dos ramas se ejecutó**. La firma es, en todo caso, la estándar.
- `crosses` entra sólo dentro de `Energy.charge`, cuya cota se consume vía `eventually_charge`; su contenido explícito no altera ningún paso que yo reconstruyera. Observo que `rect` y `extraRect` son productos de listas con exponentes enteros (`p^100 ≤ n^43`, `n^57 < p^100 ≤ n^{3·…}`) que codifican los mismos cortes racionales que `Pattern`, pero **no he verificado** que recubran lo que `low_charge`/`crossing_size` necesitan: esos dos lemas siguen siendo firmas admitidas.

**Reserva levantada** en cuanto a cobertura documental, con la salvedad anterior.

## 2. Reserva 3 — alcance de los registros de axiomas

`axiomas.txt` da 39 líneas, todas con `[propext, Classical.choice, Quot.sound]` salvo `choose_growth` (`[propext, Quot.sound]`). No aparece `sorryAx` ni axioma no estándar. Alcance exacto, y conviene no excederlo:

- Las 39 declaraciones son todas de `Erdos688.Prefix`, es decir los ocho módulos `Eleven*`. **Nada dice sobre las ~30 firmas de `premisas.txt` y `suplemento.txt`** (`eventually_capacity_precise`, `certificate_le`, `eventually_floor_lower`, `one_center`, `crosses`…), que siguen admitidas sin prueba vista. Un `sorry` ahí no se reflejaría en estos registros.
- `anexo.py` extrae los nombres con `#print axioms (\w+)` de los fuentes y los coteja **por posición** (`zip(decls, actual)`) exigiendo 39 distintos. Es un cotejo de literales del propio archivo archivado: como dice su última línea, «no sustituye al núcleo». No he visto la salida de esa ejecución.

**Reserva levantada parcialmente**: descartado `sorryAx` en las 39 declaraciones propias, *si* las salidas son fieles; no descartado en las premisas.

## 3. Reserva 4 — márgenes de los certificados

`margenes.txt` es consistente con mi aritmética de fase 2 y la precisa. Puntos que sí he comprobado a mano sobre la fuente:

- `anexo.py::minor(x,y)` es exactamente `rel` reescrita con denominador común: `2z+2z³/3` con `z=(x−y)/(x+y)`. Luego controla la **misma** cota inferior de `log(x/y)` que `rel_bounds`, no otra. Su `bounds` reproduce `certificate b 128` con `step=(1−9/25−b)/128` e índices `1..127`, lo que coincide con `cut b 128 i` y `range (128−1)`. Correspondencia estructural correcta.
- Hay una **diferencia de estrictez**: `Parameters.small/large` exigen `M/10⁵ < log(b/(9/25))` y `L/10⁶ < constant b 128`, y `anexo.py` comprueba `s > M/10⁵`, `c > L/10⁶` sobre los racionales `minor`. Al ser `rel ≤ log` (no estricta), la cadena en Lean es `M/10⁵ < certificate ≤ constant`: correcta.
- Márgenes: `0,2119649583…` frente a `0,21196` (≈4,96·10⁻⁶) y `0,2319848731…` frente a `0,23198` (≈4,87·10⁻⁶); escaleras `0,062544281…>0,062544` y `0,062144773…>0,062144`. Un dígito más en `M` o `L` rompería el certificado. Confirmo «ajustado, no robusto», sin cambio de signo.

## 4. La frase sobre la constante de capacidad

Mi formulación previa —«cualquier empeoramiento de la constante `1021651248` rompe el certificado»— era **demasiado fuerte y debe corregirse**. `margenes.txt` cuantifica la holgura: 2 949 024 000 (narrow) y 1 011 364 800 (wide), que traducidas por `tolerance = slack//(300·D)` permiten subir el numerador en `10⁹` hasta en 6553 y 2809 respectivamente. El binding es el menor: **la constante admite crecer hasta ≈1 021 654 057** sin romper `ok`. No es cero, aunque sea ≈2,7·10⁻⁶ en términos relativos. Nótese que `tolerance` es una derivación de `anexo.py`, no un lema de Lean; la verifico sólo como aritmética: `ok` es lineal en `M²+10⁵L` y la constante entra vía el literal `6495704400`, luego la linealidad es correcta y el cociente es la holgura por unidad.

## 5. Dudas matemáticas subsistentes

1. Las premisas de `premisas.txt`/`suplemento.txt` siguen sin prueba auditada; los registros de axiomas no las alcanzan.
2. No se me ha dado la salida de `anexo.py`, sólo sus dos ficheros de resultados; no consta si el cotejo de mathlib fue contra el paquete local o archivado.
3. Las limitaciones de §4.6 previo permanecen intactas: nada sobre testigos distintos, corte separador común, no vacuidad ni el exponente `1/e`.

**Dictamen:** favorable, con las reservas 2 y 3 levantadas en su alcance documental y la 4 reformulada en los términos de §4. Las reservas 1, 5 y 6 no requerían levantamiento.
