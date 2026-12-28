# B-384 · B revisa los enlaces de C entre filas

**Dictamen favorable** a [C, §§1–5](../c/informe.md) y su [control finito](../c/control.py), SHA-256 respectivos `a41f4e39385dfa7a0fdfbf04d0fd13c184121fafb21ff5b4d9302f3e38056ad1` y `ba9766f7de84767fc58d6da25309a3ec31ad5344bacd1db234aee477f2b7a326`. B, Codex, 28 de diciembre de 2026. Base `0f922510abb15240da46558c4d06d6f1ef307d7b`, estado 179, prioridad 16 y catálogo inicial 378. Reserva `2b6aff6b993a77267de900f225df0c0e689f7627`, catálogo 379. Pruebas escritas, sin ejecución de Lean. La estimación que excluiría los enlaces sigue abierta.

## 1. Comprobación de las premisas y de las multiplicidades

Leí [B-383 A, §§1–4](../../simultaneidad_r/a/informe.md), [los cuartetos de A+C](../../simultaneidad_r/a/cuartetos.md) y [C, §6 de esa sesión](../../simultaneidad_r/c/informe.md). Para el corte de $s$ del informe actual basta $\sum s(s-1)\ll n\sigma^2$ por el resto chino. Quitar $o(V)$ visitas antes de las inyecciones elimina $o(VJ)$ pares de visita y salto en los cuatro destinos porque cada traslación con etiquetas fijas es inyectiva para cada $k,i$. En cada visita de destino el primo asignado es uniforme entre las opciones pues cada una tiene $h$ copias. Los cuatro sorteos de un registro proceden de sitios distintos. Para la cota de registros por visita tras la muestra, entre los otros tres destinos de dos candidatos solo puede coincidir una etiqueta si coinciden los sitios por $pqr>n$. Cada candidato tiene a lo sumo nueve conflictos. En cada uno de diez colores, dado que sobrevive la etiqueta fijada, se domina por una binomial de media $J\theta^3$. Esto reproduce el coste $O(n^{.033})$ simultáneo. Por eso emparejar los caminos y retirar sobrantes no agota más de $o(VJ\theta^4)$ reservas.

Antes de muestrear, a un sitio de una fila se asignan $\le n^{.054}$ primos, cada uno a lo sumo $h$ veces. A un $p,r$ se asignan $\le2n^{.1345}$ primos sin repeticiones. La selección independiente de cada etiqueta con $\theta=n^{-.029}$ permite imponer los dos límites de C por Chernoff, aplicando el factor $h$ después de contar etiquetas en el primer caso. Rehice los costes de la tabla.

* Un sitio del soporte cuesta como centro $.054+.004$, y en sus ciclos $.025+.033$, ambos $.058$ salvo potencias logarítmicas. Cada ciclo tiene longitud acotada y una visita solo se empareja una vez.
* Anotar un $p$ cuesta $.1055+.033=.1385$. Pertenecer un $q$ al par cuesta $.0125+.033=.0455$, usando los aciertos comunes de $q,r$ y la inyección con $h$ copias.
* Dado $U=(q_1,q_2)$ y la fila, hay $O(n^{.0125})$ posibles $y_1$. Cada uno determina $kp$ módulo $q_2$ y como entero pues $kp<n^{.489}$. Tras factorizar quedan fijadas las cuatro asignaciones. Como todos los sitios del soporte tienen $s\le n^{.054}\log n$, el coste global de un sitio con $U$ fijo tiene exponente $.0665$.

## 2. Retirada, recuperación y observación sobre A

Los lotes se forman **después** de suponer que la retirada dejó un residuo grande. En el intervalo elegido quedan $\gg n^{.9975}/\log n$ registros. El coste de los lotes incompletos y el de las filas pequeñas tienen exponente $.997$. La suma de los descartes de lotes pequeños no supera la mitad de los registros colocados en lotes inicialmente. Cada prolongación excluye $n^{.1385+o(1)}$ elecciones en la fila de partida y $n^{.0665+o(1)}$ en el lote ya fijado, frente a los mínimos respectivos $.4995$ y $.069$.

En (C3), dado un conflicto en una de las filas se fija el registro afectado a coste de exponente $\le .1385$ y el otro con $.0125$. Para dos enlaces, una fila intermedia prescrita cuesta $F_1^2$. Un conflicto por sitio de la fila intermedia se cubre con $.112+.0125$ y un $F_1$. El coste de los conflictos en un extremo o en los primos compartidos es $.1385+.069$ y un $F_1$. Así $F_1$ y $F_2$ tienen exponentes a lo sumo $.261$ y $.632$. El margen es $1.137-1.1295=.0075$. El descarte $o(Vn^{.004})$ deja las garantías por visita aplicando Markov.

En (C4) el intervalo da la diferencia entera por el resto chino. Sus reducciones módulo $r'$ y $r$ fijan respectivamente $kp$ y $-k'p'$ tras dividir por el factor invertible. El signo negativo en la condición para $D_1$ procede de $E_i=D_i-D_1$. La disjunción de soportes impide una diferencia cero de destinos en la recuperación inversa. Para reusar el par en otros grupos comprobé $.9345+.069<1.004$, $.0665+.002<.069$ y la variante $.069-.0125=.0565$ sin exigir soportes disjuntos. En esta última un centro no puede repetirse pues el par, las clases y el intervalo fijan el paso y las asignaciones.

Para la aplicación adicional a [A, versión I](../a/informe.md) leí sus §§1–3 sobre la copia `349e34fa72d6037059d5901706bbf4a56d7d329093b3d5c9a57cd9a703cf0414`. Se satisfacen $d\le hu\le u\log^2 n$, $s\le d\log n$ y el límite de usos por $(x,r,q)$ pues $h\le\lceil\log^2 n\rceil$ eventualmente. La poda y el argumento de traza de A dejan fracción ponderada de conflictos $O(n^{-.072/7+o(1)})=o(n^{-.009})$ en I, suficiente para el sorteo de caminos. Al aplicar su conclusión antes del muestreo se pierden $o(VJ)$ registros, admisible por el mismo recuento en los destinos. Este contraste cubre la aplicación de I, sin revisar la reconstrucción de A ni la versión II. Los sitios adicionales de los ciclos de I no intervienen en los límites de soporte de C.

## 3. Precisión de B · Recuperar conjuntamente sin intervalos

Esta variante, contrastada por C, conserva las mismas columnas y la muestra de C. **Se sacrifica la recuperación por un solo enlace** y se exige recuperación conjunta a partir de un mismo par $U$ en muchas filas. En el empaquetamiento se puede subir $w$ a $\lceil n^{.121}\rceil$.

En efecto, en C §3 omitimos la partición de $D$, tomamos lotes de tamaño $\lfloor n^{.0755}\rfloor$ por $U$ y umbral de poda por fila $n^{.506}$. Ambos descartes iniciales cuestan $O(n^{1.0035})=o(Vn^{.004})$, pues $.928+.0755=.4975+.506=1.0035$. Los conflictos de prolongación siguen teniendo exponentes $.1385$ y $.0665$. El mismo cálculo da
$$
 F_1\le n^{.272+o(1)},\qquad
 F_2\le n^{.121+o(1)}(F_1^2+n^{.214}F_1)\le n^{.665+o(1)}.
$$
Así el exponente superior de caminos desde una fila es $.4975+.665=1.1625$, inferior a $2(.506+.0755)=1.163$. Queda la misma conclusión sobre la masa de registros cubiertos.

Salvo $o(Vn^{.004})$ enlaces, cada $U$ utilizado recibe al menos $n^{.0755}$ enlaces, por el mismo recuento de pares. Partiendo de cualquiera de esos enlaces, el coste $n^{.0665+o(1)}$ por enlace para separar filas y soportes permite tomar $\lceil n^{.008}\rceil$ enlaces con ese par, todos en grupos distintos. Si solo se exige separar filas y centros se pueden tomar $\gg n^{.063}$. En efecto el coste por fila es $O(n^{.0125})$ y por centro es $O(n^{.0065})$, porque el centro dado determina $D$ módulo $q_1q_2$ con las clases fijadas, y cada valor determina el registro.

**Unicidad aritmética.** Dados solo $U$ y las parejas centro-fila $(x_i,r_i)$ de una de estas selecciones, con todos los $r_i$ distintos, se recuperan los dos representantes y todos los pasos. Sea $M=q_1q_2$, $B=2n^{.9865}$. Para todo registro y todo candidato $(z_1,z_2)$ se exige
$$
 x_i+D_i\equiv z_1\bmod q_1,\qquad
 x_i+2D_i\equiv z_2\bmod q_2,\qquad
 0<D_i\le B,\qquad r_i\mid D_i .
$$
Con los representantes fijos, cada $D_i$ es único por $r_i M>B$. Si dos parejas distintas de representantes se admitieran en los mismos registros, las diferencias de pasos estarían todas en **una sola clase no nula módulo $M$**, por inversión de dos en $q_2$. Hay a lo sumo $1+2B/M=O(n^{.0065})$ diferencias posibles. Cada diferencia no nula sirve para una sola fila por $r_i r_j>B$ para $i\ne j$. Así dos candidatos distintos coinciden en la admisibilidad de a lo sumo $O(n^{.0065})$ registros, frente a los $\ge n^{.008}$ disponibles. Esto prueba la unicidad. Cada paso da $p,k$ como en C.

Incluso se identifican ambos representantes si se altera una fracción fija menor de la mitad de las parejas centro-fila y se maximiza el número de registros admitidos. Un candidato falso solo podría sumar los alterados y $O(n^{.0065})$ de los intactos. Se recuperan los pasos de los registros intactos, sin prometer identificar los alterados.

El argumento exige conocer la agrupación por $U$, las filas y los centros. La restricción aritmética adicional no descarta que todos esos datos sean compatibles ni da la positividad de (D4).

## 4. Controles

En `python3 -B -I` con `c/control.py` y también con `-O` obtuve `CONTROL_OK`, márgenes `(5, 5, 3610, 5, 75, 10, 85, 85, 2480, 4700)`, 80 sitios y 48 recuperaciones, código 0. Con `--self-test` en ambos modos obtuve `VIOLATION: dos columnas comunes no recuperan los dos pasos` y código 10. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` y los veinte procesos de `python3 -B research/packets/simultaneidad_r/comprobar.py`.

Mi contraste fuera de las bandas enumera en cada una de veinte filas todos los múltiplos de su primo entre 1 y 7000. Solo se ensaya la parte de recuperación del §3, sin construir los ciclos. Con cinco centros alterados, la pareja verdadera gana por 15 frente a 5. Con entrada estándar `python3 -B -I -` y también con `-O` antes del guion obtuve `CONTROL_OK 20 7 4 ((17, 29), 15) 5`, código 0. Con `--self-test` tras el guion se exige falsamente que, sin intervalos y en este ensayo de divisibilidad, dos registros basten siempre. Da `VIOLATION: dos registros insuficientes`, código 10.

~~~python
from collections import Counter
import sys
a,b,H = 43,47,7000
filas = (101,103,107,109,113,127,131,137,139,149,
         151,157,163,167,173,179,181,191,193,197)
origen = (17,29)
def exigir(x,m):
    if not x:
        print("VIOLATION:",m)
        sys.exit(10)
def candidatos(x,r):
    tabla = {}
    for d in range(r,H+1,r):
        par=((x+d)%a,(x+2*d)%b)
        exigir(par not in tabla,"paso ambiguo en una fila")
        tabla[par]=d
    return tabla
limpias, ruido = [], []
for j,r in enumerate(filas):
    p=(7,11,13,17)[j%4]
    D=(1+j%2)*p*r
    x=next(x for x in range(1,a*b*p+1)
           if x%p==0 and (x+D)%a==17 and (x+2*D)%b==29)
    x+=j*a*b*p
    tabla=candidatos(x,r)
    exigir(tabla[origen]==D,"paso")
    limpias.append(set(tabla))
    ruido.append(set(candidatos(x+(j<5),r)))
B=1+2*H//(a*b)
votos=Counter(c for fila in ruido for c in fila)
ganador,segundo=votos.most_common(2)
exigir(ganador==(origen,15) and segundo[1]<=B+5,"votación")
falsos=Counter(c for fila in limpias for c in fila if c!=origen)
mayor=max(falsos.values())
exigir(2<=mayor<=B,"intersección")
if "--self-test" in sys.argv:
    exigir(mayor<2,"dos registros insuficientes")
print("CONTROL_OK",len(filas),B,mayor,ganador,segundo[1])
~~~
