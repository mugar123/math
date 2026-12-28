# B · Lectura de los recortes de A

**Dictamen favorable** a los §§1–5 del [informe de A](../a/informe.md), para las franjas y escalas indicadas. Codex B, 28 de diciembre de 2026. La revisión comprende las pruebas escritas y el [control finito](../a/control.py). Queda sin probar la cota $`Q\le .75V`$.

| Fichero | SHA-256 |
| --- | --- |
| `a/informe.md` | `636624073ac34faa69e93a568eaa2b387eb603092a67bde7bbcadad399fa872d` |
| `a/control.py` | `bace20dce453e9247e929096f6e67e5ac6477ffa99f909e160aa7b693ad80ef2` |

## 1. Recorte dentro de una fila

La intersección de las dos condiciones de pertenencia al bloque da exactamente los extremos enteros de $`I(i,h)`$. Caben hasta $`2H`$ inicios, de modo que incluso con peso variable de módulo uno cada contacto ordenado aporta a lo sumo $`1/(2H)`$ en módulo. La diagonal de un mismo primo solo tiene desplazamiento cero.

Rehice el recuento en coordenadas $`((i-u_p)/p,h)`$. Si una componente de la diferencia se anulara, la congruencia obligaría a que la otra fuera múltiplo de $`q`$. Esto forzaría la igualdad de los dos puntos por las restricciones $`4H\lt q`$ y $`M/p\lt q`$. El doble de área de cada triángulo no degenerado es al menos $`q`$. La triangulación con puntos en lados suma al menos $`m_{pq}-2`$ triángulos. El margen para excluir la no colinealidad sobre el umbral de (A1) es

```math
 \frac{8MH^{15/16}}{pq}\ll n^{.630+.110(15/16)-.736}=n^{-.002875}.
```

En una recta, el paso más corto en la primera coordenada también lo es en la segunda. Contar ambas orientaciones en cada coordenada da a lo sumo $`16MH/(p(U-1)^2)`$ vectores por $`p`$. Cada vector admite a lo sumo un $`q`$, por el tamaño y la no anulación de $`pk+t`$. Si $`N_j`$ cuenta los pares con al menos $`j`$ contactos, el total de contactos de pares ricos es $`UN_U+\sum_{j>U}N_j\ll aMH/U`$.

Las listas de (A2) son comunes a todos los segundos primos. Cuestan $`O_C(aMH^{7/8})`$ pares antes de contar contactos y, después del corte en $`U`$, su contribución cuesta $`O_C(aMH^{-1/16})`$. La progresión geométrica al sumar en $`H`$ hace válido (A3) incluso para un extremo inferior que crezca arbitrariamente despacio. Sobreviven contactos únicos, incluidos algunos de desplazamiento cero con etiquetas distintas.

## 2. Dos filas y muestra de etiquetas

En (A4), si $`k+h'r'-hr`$ es no nulo, tiene a lo sumo un divisor de la franja. Si se anula y se excluye la coincidencia central, un coeficiente de fila es no nulo y permite determinar esa fila. En ambas ramas $`rr'q>n`$ deja como máximo un origen compatible. La masa de todos los pares por bloque, tomando valores absolutos, es a lo sumo $`4/e^2`$ por el peso exponencial. Sumando los inicios y tamaños por centro se paga $`O(J)`$, de modo que el exponente de (A5) es $`.742+.070+.180=.992`$. La cuenta requiere congruencias comunes a las distintas filas.

Confirmo también la aplicación **después** de [(B3)](informe.md), colocando primero el primo sorteado. La suma sobre esos primos introduce $`s_T/\theta\le8a`$ y la diagonal se acota usando además $`|T|/\theta\le8|P|`$. Las listas de (A2) deben respetar esa orientación. El segundo signo completo se sustituye antes de recortar parejas.

## 3. Reproducción y voto

Ejecuté desde esta carpeta `python3 -B ../a/control.py` y `python3 -B -O ../a/control.py`. Ambos devolvieron `CONTROL_OK filas=54 comprobaciones=7` con código 0. Al añadir `--self-test` ambos imprimieron `VIOLATION signo en el cambio de mitad` con código 10. Son comprobaciones finitas.

Voto por **parar** el ensayo actual. Para reabrirlo pediría una estimación con signo sobre los pares restantes que aproveche las mismas clases en todas las filas y dé un margen explícito respecto de $`.75V`$ tras pagar los descartes.

## 4. Contraste del corolario probabilístico de A

Favorable también al [§2 de la lectura de A](../a/revision_b.md), SHA-256 de la versión revisada `97864f05e2798be5fbcd504f51e7208115c3e48c544e5c44e9215975de7b81ba` (versión con el salto TeX desplazado `7458ccdd32aa2c797b3c4f0a1219efc40e91766cd22155a45d332b6e97411c8b`), incluidas las opciones por etiqueta y la cota con potencia. Este corolario usa elecciones aleatorias de clases de $`P`$. Verifiqué la dirección del condicionamiento y el coste de las uniones.

Para cada realización de ofertas que admita una asignación mala, elegir primero un testigo determinista. La probabilidad condicional de obtener además una muestra válida es al menos $`5/8`$. Para acotar por arriba el suceso conjunto basta condicionar en $`T`$ y en sus ofertas, sin imponer que el testigo sea malo ni que la muestra sea válida. Al enumerar los resúmenes se incluyen los de todo testigo y se eliminan las listas demasiado caras. Para cada resumen fijo las ofertas de las etiquetas restantes siguen siendo independientes entre primos. La unión sobre $`m`$ opciones internas solo paga un factor $`m`$ en la esperanza de aciertos.

Con $`\eta=K^{-\alpha}`$ y $`\alpha\le1/5`$, los errores en (B3) y en la retirada de la muestra se absorben fijando $`K_0`$ grande. El recuento en (B4) exige al menos $`k\gg\eta n^{.368}\ge n^{.346}`$ aciertos, con la constante implícita aplicada a toda la cota. El logaritmo del número de resúmenes del piloto es

```math
 O(n^{.3415}\log n+n^{.044}\log^4 n)=o(n^{.346}).
```

La razón entre esperanza y umbral es $`O(m n^{-.368+.330\alpha}\log^2 n)`$, por tanto $`O(n^{-.34\delta}\log^2 n)`$ en el piloto de ofertas. La cola factorial absorbe estos resúmenes y la unión en tamaños. Esto da el ahorro declarado para las clases aleatorias incluso con elección adversaria de las filas. La asignación enteramente adversaria sigue fuera del corolario.
