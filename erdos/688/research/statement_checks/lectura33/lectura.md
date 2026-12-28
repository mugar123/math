# Lectura 33 de B-369 · Fase ciega

Lote 299, Codex, lector independiente `lectura_tuplas369`, 28 de diciembre de 2026.
Identificación comunicada para esta lectura, sin cotejo con Git ni con el catálogo en esta fase.

- Rama `r20/lectura_tuplas369`, HEAD `bbe485813afb09658460a864f03d5e50b0216b85`.
- Base `be20a66ab66ea16c50349e5035fbf3e2af875b8a`.
- `state_version` 173, `priority_revision` 16, `catalogue_revision` 364.

Desde la raíz de la copia, `sha256sum --check research/statement_checks/lectura33/lectura.sha256` devolvió `OK` para las dos entradas.

| Fichero en `research/statement_checks/lectura33/` | SHA-256 |
| --- | --- |
| `tipos.txt` | `43d266b8e902f782f80f5bc4bb432fad598d086dc56699c126fe5daf91c4e89b` |
| `premisas.txt` | `c82b05616692f793755312643dd3933131933b15994bd0d1ea6559d6820444dc` |

## Pregunta y conclusión previa

¿Bastaría demostrar las declaraciones entregadas para rebajar por sí solas la cota $1/e$ para el límite superior de $\\epsilon_n$? **La mejora sería condicional.** Para obtenerla bastaría además acreditar una de dos afirmaciones uniformes sobre todos los conjuntos admisibles, `Upper (102/100)` o `DiameterFloor (99/100)`. Ninguna aparece como conclusión sin hipótesis en el paquete. Sí habría una consecuencia de las firmas sin asumir ninguna de esas dos afirmaciones. Si el límite superior alcanza o supera $367873/10^6$, habría tuplas admisibles de diámetro estrictamente menor que $0.99 k\\log k$ para tamaños $k$ arbitrariamente grandes.

Esta es una lectura de alcance. Las únicas entradas matemáticas usadas son los textos identificados arriba. No localicé un enunciado original autónomo en la búsqueda acotada en `research/prior_work/688.md`. Tomo como objetivo formal la definición de las líneas 24–29 de `tipos.txt`. Queda pendiente su cotejo externo.

## Dominio y cobertura de las firmas

Recuento de `tipos.txt` por encabezados, con 32 definiciones y 45 teoremas. Las referencias siguientes son a sus líneas.

- **21–57.** `Erdos688Prop n ε` pide una sola función $a:\\mathbb N\\to\\mathbb N$ para todo $m\\in[1,n]$ entero. El primo testigo puede depender de $m$, satisface $n^\\epsilon<p\\le n$ y $m\\equiv a(p)\\pmod p$. `epsilonFunction` toma el supremo real de los exponentes posibles. El extremo inferior estricto impide asumir que se alcance el supremo. Hay además una definición elemental de primalidad, recuentos en listas, una selección fija $n^9<p^{25}$, bandas de primos $(n^u,n^v]$ con pisos naturales, cobertura local y pesos logarítmicos. El `Admissible` de `PrimeBridge` trata un par de naturales. El de `Tuple` trata un conjunto. Los dos `hits` también tienen dominios diferentes. Ninguna firma final requiere fijar $\\epsilon=9/25$.
- **58–72.** `sites` cuenta posiciones distintas cubiertas en $[1,M]$ por la banda $(M^a,M^b]$ para una asignación $z$. `Uniform a b δ` exige al menos $\\delta M$ posiciones para todo $M$ suficientemente grande y toda $z$, con umbral independiente de $z$. `minimum`, `fraction` y `density` son el ínfimo de cardinales, su normalización y un límite inferior. La conclusión de `occupied` expresa directamente la cuantificación uniforme.
- **74–105.** `Omits A p` pide un residuo ausente, representado entre 0 y $p-1$. `Tuple.Admissible A` lo exige para cada primo. `Upper C` limita $|A|\\log M$ por $CM$ para todo conjunto así contenido en $[1,M]$, eventualmente en $M$. `small` contiene los primos hasta $M^{1/25}$ inclusive. `retain` es el producto de $1-1/p$. Las cinco firmas describen pertenencia, herencia por subconjuntos, signo y extracción de un subconjunto que omite clases conservando al menos la fracción del producto.
- **107–153.** `mean` y `variance` son sumas explícitas de pesos. `score` es cuadrático y `barrier` lo evalúa con $L=\\log M$, $X=\\log t+\\mathrm{mean}(S)$ y $V=\\mathrm{variance}(S)$. Las diez firmas dan identidades, cotas de signo, control de momentos y un piso para $t=1$, $S=\\mathrm{small}(M)$ y $\\log M\\ge100000$. No se prescribe independencia probabilística.
- **155–199.** `block` cuenta desplazamientos $1\\le h\\le M$ con $x+M+h=tk$. `Allowed` exige que todo factor primo de $k$ hasta $M^{3/5}$ pertenezca a $S$, sin restringir los mayores. Seis firmas tratan pertenencia, inclusiones, separación y recuento inicial por primos. Tres dan una ventana uniforme de longitud $W$ con origen en $[W,2W]$, su traducción logarítmica y la cota con $S$ vacío.
- **201–247.** `Bound` compara $0.999 M$ por la barrera con $t(\\log M)^3$ por el producto y el cardinal del bloque. Cinco firmas incluyen el caso $t\\ge M$, el paso de inserción y las cotas uniformes hasta `one_bound`. `Tuple.hits` recoge los $x\\in R$ que admiten un mismo desplazamiento. Otras cinco firmas pasan por un recuento doble y la elección de $h$ hasta `sift`. Para cada $R\\subseteq[1,M]$ se obtendría $A\\subseteq R$ con $|A|\\log M\\ge1.021|R|$ y omisión para los primos **solo hasta** $M^{3/5}$.
- **249–272.** Dos firmas completan la omisión en la banda y por encima de $M$. `transfer` promete un conjunto plenamente admisible para cada $z$. Su tipo solo garantiza $A\\subseteq[1,M]$ y la desigualdad de cardinales. La inclusión en el complemento de `sites` figura en `omits_band`, no en la conclusión de `transfer`. `occupied` añade la hipótesis `Upper`. `DiameterFloor c` pide $ck\\log k\\le b-a$ en **todo** intervalo natural cerrado que contenga una tupla admisible de tamaño $k$ suficientemente grande. `large_card` y `upper_of_diameter` conectan ambas escalas.
- **274–290.** Una cota exponencial condicional, una desigualdad numérica sin hipótesis, dos conclusiones estrictas condicionales y una consecuencia inversa por contraposición. `short_tuples` cuantifica frecuentemente en $k$ y permite variar tanto el conjunto como el intervalo.

Las seis entradas de `premisas.txt` describen pertenencia exacta a la banda (9–10), resto de potencias acotado por 2 y masa de Mertens con error absoluto 3 (12–16), cotas asintóticas de recuento de primos con constantes fijas a cada lado de 1 (18–22) y el paso de `Uniform` a una cota del límite superior bajo restricciones de banda (24–27). Las trato como premisas por cotejar. No infiero el grafo real de dependencias de los nombres de archivo.

## Qué mejora resultaría

Con $s=|\\mathrm{sites}(3/5,1,M,z)|$, las conclusiones de `transfer` y la hipótesis `Upper (102/100)` darían simultáneamente
$$
1021(M-s)\\le 1000|A|\\log M\\le1020M.
$$
Así, $s\\ge M/1021$ para toda asignación, aunque $A$ pueda cambiar con ella. La cota de diámetro sería suficiente porque cualquier violación de `Upper` tendría $k\\log M>1.02M$. Para $M$ suficientemente grande, `large_card` situaría $k$ en el rango requerido y $\\log k\\ge0.999\\log M$. Se exigiría $M-1\\ge0.99k\\log k>1.0087902M$, imposible.

Para la premisa `RowFraction.limit` sirven $a=3/5$, $b=1$, $\\delta=1/1021$, $u=46/125$ y $v=3/8=a/(1+a)$. Se cumple $1/e<u<v$ y $v/u=375/368$. La cota sería
$$
\\limsup_n\\epsilon_n\\le e^{-1-\\log(375/368)/1021}<367873/10^6,
$$
y el exponente es estrictamente menor que $-1$. Una comprobación aritmética independiente de la escala usa $e>9864101/3628800$ por la suma hasta grado 10 y $\\log(375/368)>7/375$. Por $e^x\\ge1+x$, el lado exponencial es menor que $(3628800/9864101)(382875/382882)$. El producto cruzado a favor del umbral racional tiene diferencia $1060708852586$. Esto controla el redondeo sin decidir cómo se formaliza `numeric`.

La alternativa de `short_tuples` incluye la igualdad con el umbral. No da tuplas cortas para cada $k$ grande ni establece la recíproca. Tampoco se deducen de estas firmas el orden exacto de $\\epsilon_n$, su convergencia o una cobertura constructiva mejor.

## Intentos de falsación y controles pendientes

1. **Omisión incompleta.** Con $R=[1,M]$, leer `sift` como admisibilidad total chocaría con `Upper (102/100)` por $1.021>1.02$. Verificar que la omisión adicional usa el complemento de los sitios para el mismo $z$, que $p=M$ primo sigue dentro de la banda y que para $p>M$ puede faltar el residuo 0. Ensayar también $R=\\varnothing$. Con una cota superior de $1.021$ en lugar de $1.02$, la comparación solo exigiría $s\\ge0$.
2. **Escala de los extremos.** Bajo las premisas de recuento, los primos de $(2M/\\log M,M]$ forman un conjunto de tamaño $k\\sim M/\\log M$. Eventualmente $k<2M/\\log M$. Para $p\\le k$ falta el residuo 0 y para $p>k$ faltan residuos por cardinalidad. Este ensayo impide esperar constantes $C<1$ en `Upper` o $c>1$ en `DiameterFloor`. No refuta las dos hipótesis planteadas ni las acredita.
3. **Potencias repetidas.** Tomar $M=2^{25}$, $x=0$, $h=M$, $t=p=2$ y $S=\\varnothing$. El primo está justo en el corte inferior. Los cocientes para $t$ y $tp$ son $2^{25}$ y $2^{24}$. Ambos siguen necesitando permitir 2. Revisar la inserción en la rama $tp$, la disjunción de los bloques sumados y el progreso de `bound_step` cuando la segunda hipótesis conserva el conjunto ampliado.
4. **Ventana y barrera.** Para $M=8,x=3,t=1$, el intervalo inicial es $(11,19]$, con tres primos. Comprobar los pisos y el signo de las diferencias reales. Exigir uniformidad simultánea en $x,t,S$ y distinguir $\\log t<(2/5)\\log M$ del caso de barrera no positiva. En el borde $X=2L/5,V=0$ el valor de `score` es $-0.0256L^2$. En el extremo $X=L/25-3,V=(L/25+1)X$ es $1.0224L^2-2.12L-66$. Comprobar que el factor $0.999$ multiplica la barrera antes de obtener $1.021$.
5. **Límites y cuantificadores.** Revisar las condiciones reales de `sSup` y `limsup`, el tratamiento de tamaños iniciales, los límites eventuales en $M$ y $k$, la conversión de cardinal a diámetro $M-1$ y la negación de una propiedad eventual. Una asignación favorable por tamaño o un umbral dependiente de $z$ dejarían sin justificar el paso requerido.

La fase ciega termina aquí. No se han leído ni evaluado pruebas, cotejado fuentes o extractores, consultado otros dictámenes ni ejecutado Lean. El primer paso del contraste será cotejar definiciones, firmas y premisas con las fuentes exactas, empezando por la admisibilidad y los cuantificadores de `sift`, `transfer`, `occupied` y `limit`.
