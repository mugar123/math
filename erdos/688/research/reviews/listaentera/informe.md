# Revisión matemática independiente · R136 · B-136 «Brecha casi lineal para la lista exacta de huecos»

Revisor: trabajador Orca `orca_session_id:2a6fd72c-24db-4573-85bb-12df8fc3f073`, familia Claude (Opus),
distinta de la del autor (Codex / orquestador). Fecha: 26 de diciembre de 2026. Tiempo empleado: ~50 minutos.

## 0. Material y cotejo de integridad

Digest del manifiesto congelado, recalculado por el revisor:

```
sha256(SHA256SUMS) = bfc58f2f88dc32cfbf12d5087d604c3ca765d3ca1b9644cf91d93e4a09ac5ebf
```

Coincide con el digest encargado. `sha256sum -c SHA256SUMS` da `OK` en las quince entradas.

Insumos leídos (solo el paquete congelado y su manifiesto):
`enunciado.txt`, `documentacion.txt`, `paquete/informe.md` (`e5b10e12…`), `paquete/verificar.py` (`d0ee9fcc…`),
`paquete/gate0_receipt.json` (`632f66e8…`), `aristascoste-informe.md` + `aristascoste-alcance.md` (UI),
`subgrupos-informe.md` (UN), `todosaltos-informe.md` + `todosaltos-alcance.md` (UO),
y la guía `.agents/skills/blind-review/SKILL.md`.
**No** leí `revision-2350.md`, `688.md`, `688_estado.txt`, `688_map.tsv` ni `195-serial.log`, para no ver
veredictos ajenos, el mapa del problema ni el historial; tampoco Kanvas ni el chat.

### Controles ejecutados

| control | resultado |
|---|---|
| `verificar.py --self-test` (control negativo) | `VIOLATION: lista exacta, diferencia [356287]`, código 10 — el control negativo **sí** dispara |
| `packet_gate.py run --script …/verificar.py --out …/recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`, código 0 |
| `stdout_sha256` del recibo del revisor vs. recibo congelado | `43f77d1186dec09cc4a09b96d6e425a2f67c3821e221bbc51a25f1610c2478d1` = idéntico |
| `script_sha256` vs. fichero en disco y vs. `SHA256SUMS` | `d0ee9fcc8d856c7c31e84c7016534ea140f01c3010b22535872a41da8c4e922a` = idéntico |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS` (0 errores, 0 avisos; `constants` no suministrado, omitido) |
| control propio del revisor `control_revisor.py` (reglas de ventana) | `CONTROL_REVISOR_OK`; su control negativo detecta 16 y 416 colisiones |

Mi recibo queda en `recibo_revisor.json` y mi programa en `control_revisor.py`, ambos en esta carpeta.
No se modificó nada del paquete recibido. No se ejecutó Lean (no procede: no hay fichero Lean en el paquete
aparte del enunciado del catálogo, y el propio informe no reivindica formalización).

## 1. Veredicto inicial, antes de cualquier análisis fino

*(escrito tras una sola lectura del enunciado y del §1 del informe, antes de auditar secciones)*

> El enunciado es coherente y modesto: no afirma resolver 688.I ni 688.II, sino exhibir una asignación
> **adversa** de clases para los primos de $(y,n/2]$ cuyo conjunto exacto de huecos tiene brecha
> fraccionario-entero $g=n^{1-o(1)}$ frente a los primos de $(n/2,n]$. El salto respecto de UO es real: allí
> $H$ se prescribía libremente, aquí $H$ ha de ser el conjunto de huecos de una criba verdadera, lo que obliga
> a controlar *todo* $[1,n]$ y no solo los puntos deseados. Mis sospechas iniciales eran tres: (a) que el
> ajuste exacto del cardinal fuese imposible por paridad o por falta de primos de reserva; (b) que los
> supervivientes «parásitos» (lisos, primos altos, dobles) introdujesen aristas que elevaran $\nu$; (c) que la
> elección independiente de copias por objeto rompiera el análisis hecho copia a copia.

Las tres sospechas resultaron estar explícitamente contempladas y, tras la auditoría, resueltas. Detallo abajo.

## 2. ¿Dice el enunciado lo que debe decir? ¿Es vacuo?

- El objeto del catálogo (`enunciado.txt`) define $\epsilon_n$ como el máximo $\varepsilon$ tal que **existe**
  una elección de clases $a_p$ para $n^{\varepsilon}<p\le n$ que cubre todo $[1,n]$. El informe no afirma nada
  sobre $\epsilon_n$. Afirma que **una** asignación concreta sobre $(y,n/2]$, con
  $y=\exp(L^{7/10})=n^{L^{-3/10}}$, deja un conjunto de huecos sobre el que la relajación fraccionaria supera
  al óptimo entero en $g$. Es una afirmación sobre la **pérdida al redondear**, no sobre cubrimiento.
  La delimitación de la línea 13 («Es una asignación adversa para el redondeo, sin consecuencia de
  imposibilidad para otras asignaciones ni solución de I o II de Erdős») es exacta y la respaldo.
- El corte es el correcto para la escala del problema: $\varepsilon=L^{-3/10}\to0$ y $n^{\varepsilon}=y$
  exactamente, de modo que criba y primos altos cubren juntos todo el rango $(n^\varepsilon,n]$ del catálogo.
  La afirmación «el corte tiende a infinito y es subpolinómico» es correcta.
- No es vacuo: $g=\lfloor n e^{-5\sqrt L}\rfloor$ cumple $\log g/\log n\to1$, y las identidades
  $F=|H_0|$, $F-I=g$ son igualdades, no cotas.
- Las funciones $F,I$ son las de UI §2, y la identidad invocada
  $I=\min(h,m+\nu)$, $F=\min(h,m+W)$ la verifiqué de forma independiente (cota superior por asignación de cada
  punto cubierto a un solo primo; cota inferior por emparejamiento máximo y reparto del presupuesto sobrante).
  Es correcta y elemental.
- La prueba es de existencia, por búsqueda finita lexicográfica, sin eficiencia. Declarado. Correcto.

**Conclusión §2: el enunciado dice lo que pretende, no es vacuo y no sobrepasa su alcance.**

## 3. Geometría, etiquetas y divisibilidades (§2 del informe)

Reconstruí la traslación $u=i-D$, $D=\lfloor n/200\rfloor$: la clase de un primo ordinario en coordenadas
originales es $D+d$ con $d\in\{0,\dots,16\}$, de modo que $u$ muere si $p\mid u-d_p$. Esto es consistente con
la definición de $B(V)$ del §4. Correcto.

**Aislamiento de los puntos ajenos.** Comprobé *una por una* las diez parejas de tipos
($X$ impar en $[0{,}360n,0{,}370n]$, $Y$ par en $[0{,}860n,0{,}870n]$, $P_0$, $R$, $2R$):

| pareja | motivo | verificado |
|---|---|---|
| $P_0$–$X$, $R$–$X$, $P_0$–$P_0$, $P_0$–$R$, $R$–$R$ | ambos impares ⟹ diferencia par | sí |
| $P_0$–$Y$ | $|{\cdot}|\le\max(0{,}995-0{,}86,\;0{,}87-0{,}5)n=0{,}37n<n/2$ | sí |
| $R$–$Y$ | $\in[0{,}45n,0{,}47n]<n/2$ | sí |
| $2R$–$X$ | $\in(0{,}43n,0{,}46n)<n/2$ | sí |
| $2R$–$2R$, $2R$–$Y$, $2R$–$P_0$, $R$–$2R$ | $\le0{,}32n<n/2$ | sí |
| $X$–$X$, $Y$–$Y$ | $\le0{,}01n$ | sí |

Luego solo quedan diferencias $Y-X\in[0{,}49n,0{,}51n]$, y las $>n/2$ caen en $(0{,}5n,0{,}510n]$, como dice el
informe. *Observación cosmética*: el texto no menciona explícitamente las parejas $2R$–$Y$ ni $2R$–$P_0$;
ambas son triviales ($<n/2$), pero la enumeración queda incompleta en la letra.

**Etiquetas.** $M=2\prod_{j\le b}p_j^{\rm impar}$, $b=\lceil4L^{2/5}\rceil$; etiqueta $U$ = subconjunto de
$\lfloor b/2\rfloor$ primos impares; $t_U\equiv1\ (2)$, $\equiv r\ (p\in U)$, $\equiv0\ (p\notin U)$.
Verifiqué el argumento de divisibilidad en los **dos** sentidos, que es donde podía fallar:

- para $p\in U\setminus V$: $\text{alto}_V-\text{bajo}_U\equiv(t_V+r)-t_U\equiv 0+r-r=0 \pmod p$;
- para $p\in V\setminus U$: $\text{alto}_U-\text{bajo}_V\equiv(t_U+r)-t_V\equiv 0+r-r=0 \pmod p$.

Nótese que el sentido cruzado da $2r\not\equiv0$, de modo que **es esencial** que las etiquetas tengan todas
el mismo cardinal $\lfloor b/2\rfloor$ (así $U\setminus V$ y $V\setminus U$ son ambos no vacíos). El informe lo
usa implícitamente al decir «El sentido opuesto usa $V\setminus U$»; es correcto, pero conviene dejar escrito
que la equicardinalidad es lo que lo garantiza. La diferencia ($\approx0{,}5n$) excede con mucho a
$p\le p_b=O(L^{2/5}\log L)$, luego es compuesta. Correcto.

También comprobé que un residuo bajo nunca iguala a uno alto: $t_U$ impar, $t_V+r$ par (pues $r$ es impar por
ser residuo de primos impares y $M$ es par). Esto es lo que fuerza $X$ impar e $Y$ par, y **es la pieza de la
que depende todo el aislamiento por paridad** del cuadro anterior. Cierra correctamente.

Recuento: $\binom{b}{\lfloor b/2\rfloor}\ge2^b/(b+1)=e^{(4\log2+o(1))L^{2/5}}$ frente a
$T\cdot O(\sqrt L)=e^{(1+o(1))L^{2/5}}$ necesarias, con $4\log2=2{,}77>1$. Holgura correcta.
$\log M=O(b\log b)=O(L^{2/5}\log L)=o(\sqrt L)$. Correcto.

**Conclusión §3: sin objeción; una laguna de exposición (parejas $2R$–$Y$, $2R$–$P_0$) y una premisa tácita
(equicardinalidad de las etiquetas) que conviene explicitar.**

## 4. Recuento en la clase seleccionada por promedio y elección de copias (§3.1)

- $r$ se elige por promedio sobre las $M$ clases entre los primos de $[0{,}504n,0{,}506n]$: hay
  $\gg n/(ML)$ por TNP y casillero, y automáticamente $(r,M)=1$. Correcto; **no** se usa distribución de primos
  en progresiones de módulo creciente, como el informe afirma en §7. Confirmo esa afirmación.
- Kelley–Meka se aplica **después** de dividir por $M$, sobre $[N_0]$ con $N_0=\lceil n/M\rceil+1$ y densidad
  $\asymp1/L$, es decir $d=O(\log L)=O(\ell)$. La pérdida es $e^{O(\ell^{12})}$ y se absorbe en
  $E=e^{\ell^{13}}$. Rehíce las tres etapas: $N_0^2/E$ progresiones (con la precisión de
  `todosaltos-alcance.md` sobre el factor dos), $N_0^3/E^2$ ternas por Cauchy, descarte degenerado de coste
  $O(N_0^2(1+N_0/E^4))=o(N_0^3/E^2)$, y casillero sobre $\le N_0^2$ parejas de pasos dejando $\gg N_0/E^2$
  bases. Correcto. Como los tres términos de la progresión viven en un intervalo de anchura $0{,}002n$, se
  sigue $h_j\le0{,}001n$, que es justo el margen usado en §3.2. Correcto.
- Esfera: $B$ impar máximo con $B\le(\Delta/(1000M))^{1/k}$, $k=\lfloor\sqrt L\rfloor$, $\log B\sim\sqrt L$,
  $k/B=o(1)$, $W=MN\sim\Delta/1000$. Recuento de bases:
  $\gg N12^{-k}/(E^2(1+kB^2))=n e^{-(\log12+2+o(1))\sqrt L}$. Verifiqué el exponente:
  $\log12+2=4{,}4849<5$, luego **hay holgura estricta** para extraer $g=\lfloor ne^{-5\sqrt L}\rfloor$ bases.
  El cambio de $W$ (en UN) por $N$ (aquí) es inocuo porque $\log M=o(\sqrt L)$. Correcto.
- Que los $5g$ colores sean distintos se sigue de $|Mf(v_i)|<W/10$ y la separación $\ge\Delta\ge1000W$ de los
  cinco centros. Correcto. Además todos los colores quedan en $[0{,}504n,0{,}506n]\subset(n/2,0{,}510n]$.

**Conclusión §4: sin objeción.**

## 5. Grupos, copias, ventanas y márgenes (§3.2)

**Elección independiente de copias (mi sospecha (c)).** La clave del diseño es que la etiqueta es exclusiva
por **par (grupo, copia)**. Por tanto, tras cualquier elección individual de copias:

- dos objetos en la misma copia del mismo grupo ⟹ el análisis dentro de la copia (que se hace para todos los
  objetos del grupo) se aplica tal cual;
- dos objetos en copias distintas o en grupos distintos ⟹ etiquetas distintas ⟹ la diferencia es divisible por
  un primo pequeño de $M$ y la excede ⟹ compuesta, no hay arista.

Esto hace que el argumento sea robusto frente a la elección posterior, que es exactamente lo que hace falta
porque la criba aleatoria decide qué copia sobrevive. El informe lo dice en una línea (52 y 72); es correcto y
es, a mi juicio, la idea estructural que sostiene toda la construcción.

**Márgenes.** Verifiqué numéricamente los encajes con $z\in[0{,}362n,0{,}362n+Z]$, $Z=n^{4/5}$,
$|Mf(v)|\le W/2\le0{,}0005n$, $h_j\le0{,}001n$, colores en $[0{,}504n,0{,}506n]$:

- ciclos: bajos $\subset[0{,}3619n,0{,}3631n]\subset X$; altos $\subset[0{,}865n,0{,}869n]\subset Y$;
- ventanas (regla 1 y regla 2): bajos $\subset[0{,}3615n,0{,}3626n]$, altos $\subset[0{,}865n,0{,}869n]$;
- fuera de ventanas: $x_q\approx(1{,}230n-q)/2$ con $q\in(n/2,0{,}510n-n^{9/10}]$ da
  $x_q\in[0{,}360n+n^{9/10}/2,\;0{,}365n]$ e $y_q\in[0{,}865n,\;0{,}870n-n^{9/10}/2]$, con margen
  $n^{9/10}/2\gg Z+M=n^{4/5+o(1)}$ en los bordes exteriores.

Es decir, la franja $(0{,}510n-n^{9/10},0{,}510n]$ reservada para poder trasladar está correctamente
dimensionada. Y que esa franja «no cause pérdida» se comprueba porque toda diferencia realmente presente es
o bien $(q+q')/2\le$ corte (grupos exteriores), o bien está a $\le2W\le n/(500E^4)\le0{,}002n$ de un primo de
$[0{,}504n,0{,}506n]$, luego $\le0{,}508n<0{,}510n-n^{9/10}$. Correcto.

**Grupos exteriores.** El error de redondeo es constante en el grupo porque dentro de él los $q$ difieren en
múltiplos de $2M$ (de ahí la partición por paridad de $(q-r)/M$) y «el entero de residuo $t$ más cercano»
conmuta con traslaciones por $M$. Entonces $x_{q'}-x_q=(q-q')/2$ *exactamente* y la diferencia cruzada es
$(q+q')/2$, que por convexidad queda en la misma componente del complemento de $\bigcup J_c$, luego fuera de
$S$. Inyectividad de ambas coordenadas comprobada. Correcto.

**Grupos de ventana.** Es la parte más delicada y la verifiqué dos veces: a mano y con programa.

- Regla 1: $x_q=z+Mf(v)$, $y_q=z+a_c+2Mf(v)$; $y_q-x_q=a_c+Mf(v)=q$ ✔; cruzada $=a_c+Mf(2v-w)$ ✔.
- Regla 2: $x_q=z-M(f(v)-e)/2$, $y_q=z+a_c+M(f(v)+e)/2$; $y_q-x_q=q$ ✔; cruzada $=a_c+M(f(v)+f(w))/2$ ✔,
  entera porque la paridad $e$ es constante en el grupo. Los residuos mod $M$ se conservan porque
  $(f(v)-e)/2$ es entero.
- Cifras grandes: con $|v_j|,|w_j|$ del mismo signo y mismo $\lfloor30|v_j|/B\rfloor$, las cifras de $2v-w$
  anteriores a $j$ tienen módulo $\le3B/8<B/2$ (equilibradas), y
  $|2v_j-w_j|\in(B/8-B/30,\;B/2+B/30)=(0{,}0917B,\;0{,}5333B)$. Frente a $|v_{i,j}|\le B/20=0{,}05B$:
  no pueden ser iguales ($0{,}0917>0{,}05$) ni diferir en $\pm B$ ($0{,}5833B<B$), luego no son congruentes
  módulo $B$. Reduciendo sucesivamente módulo $B$ hasta la posición $j$ se excluye $f(2v-w)=f(v_i)$.
  Verifiqué que esta reducción es legítima: en las posiciones $m<j$ ambas cifras son equilibradas, así que
  coinciden una a una, y en la posición $j$ sobrevive la congruencia. Correcto.
- Norma superior: con $\|v\|^2-s,\|w\|^2-s\in[2^j,2^{j+1})$ se obtiene
  $\|2v-w\|^2=2\|v\|^2-\|w\|^2+2\|v-w\|^2\ge 2(s+2^j)-(s+2^{j+1})=s$, con desigualdad estricta si $v\ne w$, y
  si $v=w$ la norma es $\|v\|^2>s$. Comprobé la identidad polarizada. Correcto.
- Norma igual: $\|2v-w\|^2=s+2\|v-w\|^2>s$ salvo $v=w$, que da $q\notin S$ por hipótesis. Correcto.
- Norma inferior: $f(v)+f(w)=2f(v_i)$ fuerza $v+w=2v_i$ (cifras de $v+w$ con módulo $\le B/4$ y de $2v_i$ con
  módulo $\le B/10$, ambas equilibradas), y entonces $s=\|v_i\|^2\le(\|v\|^2+\|w\|^2)/2<s$. Correcto.

**Control propio.** Programé `control_revisor.py`, que enumera *todas* las cifras equilibradas para
$(B,k)\in\{(21,2),(41,2),(11,3),(15,3)\}$, aplica exactamente las cuatro reglas y comprueba para cada par
$(v,w)$ del mismo grupo que la diferencia cruzada no cae en $\{f(v_i)\}$, barriendo además todos los valores
posibles de $s$. Resultado: **0 colisiones** en los cuatro regímenes. Control negativo (fundir todos los
grupos diádicos de norma superior en uno solo): **16** colisiones para $(21,2)$ y **416** para $(41,2)$.
Es decir, la partición diádica no es decorativa y la comprobación no es vacía.

Recuento de grupos: $O(k)$ (cifras grandes) $+\,O(\log k+\log B)$ (diádicos) $+\,1+2$, por cinco centros, más
doce exteriores y dos de ciclos: $O(\sqrt L)$. Correcto.

**Ciclos.** $\text{alto}_l-\text{bajo}_i=a_c+Mf(2v_l-v_i)$; en $S$ obliga a $2v_l-v_i=v_d$ con las tres normas
iguales a $s$, luego $\langle v_l,v_i\rangle=s=\|v_l\|\|v_i\|$ y por Cauchy–Schwarz $v_l=v_i=v_d$.
Comprobé el cálculo: $\|2v_l-v_i\|^2=5s-4\langle v_l,v_i\rangle=s\Rightarrow\langle v_l,v_i\rangle=s$.
Correcto. Los cuatro puntos de cada lado son distintos por $h_j\ge\Delta\ge1000W$ y la inyectividad de $f$.

**Conclusión §5: sin objeción.**

## 6. Alcance de «todas las diferencias altas están en $S\cup A$» (línea 72) y el papel de $a_0$

Este es el punto donde conviene no confundirse, porque el informe **no** afirma que no haya aristas además de
las de los ciclos y las parejas. Afirma algo más débil y suficiente:

1. toda diferencia prima alta entre puntos activos es $\equiv r\pmod M$ (dentro de una copia) y $\le$ corte,
   luego pertenece a $S\cup A=\{q\in P:\ q\equiv r\ (M),\ n/2<q\le 0{,}510n-n^{9/10}\}$;
2. ninguna diferencia de $S$ aparece fuera de los ciclos.

De ahí, un emparejamiento con colores distintos usa $\le3g$ aristas de color en $S$ (porque dos aristas
disjuntas de colores distintos en un 4-ciclo obligan a usar $p_i$, y los dos ciclos de índice $i$ comparten
$p_i$) y $\le|A|=a_0$ aristas de color en $A$ (una por color). Luego $\nu\le3g+a_0$, **se tengan o no aristas
cruzadas adicionales de color en $A$**, que sí pueden existir, p. ej. $(q+q')/2$ en los grupos exteriores.
Y $\nu\ge3g+a_0$ se alcanza con los ciclos y las parejas auxiliares, disjuntas entre sí.

Mi lectura es que **este es precisamente el papel de las parejas auxiliares**: no hacen falta para la brecha,
hacen falta como colchón que absorbe cualquier arista parásita de color en $A$ sin alterar el recuento. El
informe no lo dice con estas palabras (dice solo «No se requiere que las parejas auxiliares estén forzadas en
todo óptimo»), y creo que merecería una frase: es el motivo por el que la construcción es robusta.
*Clasificación: cosmético / exposición.*

**Verificación directa de $F=|H|$.** No me conformé con la identidad de UI y rehíce el reparto de masa:
cada punto de ciclo recibe exactamente $1$ (dos medias unidades); cada punto de pareja, $1$; sobran
$m-5g-a_0$ unidades completas más $g$ unidades formadas por los dos medios de $p_i-2h_1$ y $p_i-2h_2$ de cada
índice (que han de apuntar al **mismo** punto aislado para sumar 1). Total de presupuesto sobrante
$=m-4g-a_0$, que coincide **exactamente** con el número de puntos aislados
$h-8g-2a_0=m-4g-a_0$. Por tanto $F=h$ con igualdad justa, y de ahí que el ajuste exacto del cardinal del §5
no sea un lujo sino una necesidad. Correcto.

$F-I=(m+4g+a_0)-(m+3g+a_0)=g$. Correcto.

**Conclusión §6: sin objeción; una aclaración de exposición recomendada.**

## 7. La criba: parte aleatoria, lisos y limpieza (§4)

**Soportes.** $|B(V)|\le 4\cdot17\cdot L/\log y=68L^{3/10}$, legítimo porque todo $u-d$ con $u\in X\cup Y$,
$0\le d\le16$ cae en $[1,n]$ y es no nulo. Correcto.

**Traslaciones.** Para un objeto fijo, al examinar su versión $i$ hay $\le68TL^{3/10}$ primos que evitar y,
condicionado a lo anterior, cada divisibilidad tiene probabilidad $\le1/p+O(M/Z)$ porque los desplazamientos
recorren una progresión de paso $M$, coprimo con $p$ (todo primo de $M$ es $O(L^{2/5}\log L)\ll y$), y
longitud $\gg Z/M$. Luego la probabilidad de descarte es $O(TL^{3/10}(1/y+M/Z))$ con
$T/y=e^{L^{2/5}-L^{7/10}}\to0$ y $TM/Z=n^{o(1)}/n^{4/5}\to0$. Correcto, y $<1/16$ para $n$ grande.
El salto a $2^T16^{-T/2}=2^{-T}$ por conteo de subconjuntos y condicionamiento en orden es estándar y válido
(el condicionamiento no estropea la cota $1/16$). Unión sobre $O(n)$ objetos: hace falta $T\gg L$, y
$T=e^{L^{2/5}}$. Correcto. Nótese que no se exige disjunción **entre** objetos distintos, y en efecto no hace
falta: la unión es sobre objetos.

**Clases.** $\eta=L^{-4}$, residuo $0$ con probabilidad $1-\eta$, cada $d\in\{1,\dots,16\}$ con $\eta/16$.
En cada $p\in B(V)$ hay a lo sumo $4$ valores de $d$ prohibidos (uno por punto, pues $p>y>16$), luego
$\ge12$ residuos no nulos admisibles y supervivencia $\ge3\eta/4$ por primo. Con soportes disjuntos los
ensayos guardados son independientes y $\Pr[\text{objeto sin versión}]\le e^{-T\rho/2}$ con
$\log(T\rho)\sim L^{2/5}$. Unión sobre $O(n)$ objetos: correcto.

**Puntos ajenos.** Rehíce la clasificación: fuera de $P_0\cup R_2$, todo $u\ne0$ con $|u|$ no $y$-liso tiene
divisor ordinario. Comprobé los tres casos límite: (i) lado negativo, $|u|\le D-1<0{,}005n$, luego ningún
factor $>n/2$ ni en $R$; (ii) factor $>n/2$ en el lado positivo fuerza $u$ primo, es decir $u\in P_0$;
(iii) factor $q\in R$ fuerza $u\in\{q,2q\}$ porque $u\le0{,}995n<3\cdot0{,}4n$. La enumeración es exhaustiva.
Correcto. Tal $u$ sobrevive con probabilidad $\le\eta$ porque $p\mid u$ obliga a $d_p\ne0$.

**Rankin.** $\sigma=1-L^{-7/10}$; $n^\sigma=ne^{-L^{3/10}}$; $p^{-\sigma}\le e/p$ porque
$\log p\cdot L^{-7/10}\le\log y\cdot L^{-7/10}=1$; $\sum_{p\le y}1/p=O(\log\log y)=O(\log L)$. Total
$ne^{-L^{3/10}+O(\log L)}=o(Q)$ con holgura amplia. Correcto, y la cota de partida
$\sum_{u\text{ liso}}1\le\sum(n/u)^\sigma$ es válida (incluye $u=1$). Ambos signos y el cero aparte: correcto;
el cero muere por cualquier primo ordinario de clase $0$, y si sobreviviera iría a la lista de borrado.

**Markov.** Esperanza total $\varepsilon_nQ$ con $\varepsilon_n\to0$; umbral $\sqrt{Q\cdot\varepsilon_nQ}$ da
fallo $\le\sqrt{\varepsilon_n}\to0$, y unión con el $o(1)$ de «algún objeto sin versión». Correcto.
Importante y bien visto por el autor: las **versiones no elegidas que sobrevivan** están contadas dentro de
ese $o(Q)$ y pasan a la lista de borrado (línea 104).

**Conclusión §7: sin objeción.**

## 8. Borrado exacto y ajuste del cardinal (§5)

**Borrado.** Un primo nuevo $q\in R$ por punto $u$ de la lista, con clase $u\bmod q$. Cada $v\in H_*$ prohíbe
$\le1$ primo porque $0<|u-v|<n<(0{,}4n)^2$. Lista y $H_*$ son $o(Q)$ frente a $|R|\sim0{,}010Q$. Cada clase
especial toca $\le3$ puntos de $J$ ($n/q<2{,}5$). Correcto.

**Clases provisionales cero.** Retiran exactamente $q,2q$ (y el $0$, ya muerto): $3q>0{,}995n$ y
$-q<1-D$. No tocan $H_*$ porque ningún punto de $X\cup Y$ es múltiplo de $q\in(0{,}4n,0{,}41n)$
(sería $2q\in(0{,}8n,0{,}82n)$, fuera de $Y=[0{,}86n,0{,}87n]$). No tocan $P_0$. Correcto.

**Déficit.** $h-h_{\rm prov}=(m-|P_0|)-4g-a_0-o(Q)$ con $m-|P_0|=\pi(n)-\pi(n-D)\sim D/L=0{,}005Q$,
$g=ne^{-5\sqrt L}=o(Q)$ y $a_0\le n/M+1=o(Q)$ (pues $M\gg L$). Luego faltan $(0{,}005+o(1))Q$ puntos,
positivo. Correcto, y obsérvese que solo se necesita una **cota superior** para $a_0$ (trivial) y una cota
inferior para los primos de una clase (casillero), de nuevo sin distribución en progresiones.

**Regla de los dos puntos.** $d\in\{1,3,5\}$ con $3\mid2q+d$: existe siempre, pues $q\not\equiv0\ (3)$ y
$d=1$ sirve si $q\equiv1$, $d=5$ si $q\equiv2$. Los tres impactos en $J$ son $d$, $q+d$, $2q+d$
($d-q<1-D$ queda fuera). Verifiqué uno por uno que ninguno está en $H_*\cup P_0\cup R_2$:

- $d\in\{1,3,5\}$: trivial;
- $q+d$ **par** $\approx0{,}4n$: cae en el intervalo de $R$ pero $R$ son impares; no es primo; no está en
  $2R\subset(0{,}8n,0{,}82n)$ ni en $X\cup Y$;
- $2q+d$ **impar** $\approx0{,}81n$: cae en el intervalo de $2R$ pero $2R$ son pares; es compuesto por
  $3\mid2q+d$, luego no está en $P_0$; no está en $X\cup Y$.

Las dos paridades y la divisibilidad por 3 son necesarias las tres, y están. Correcto. Neto: $+2$.

**Ajuste impar.** $r_1\in(0{,}400n,0{,}401n)$ con clase $2r_2\bmod r_1$ y $r_2\in(0{,}409n,0{,}410n)$ con la
clase $d$: reviven $r_1,2r_1,r_2,2r_2$ ($+4$) y muere $2r_2$ ($-1$), neto $+3$. Los demás impactos de la clase
de $r_1$ en $J$ son $2r_2-r_1\in(0{,}417n,0{,}420n)$ y $2r_2-2r_1\in(0{,}016n,0{,}020n)$ —comprobé que
$2r_2+r_1\approx1{,}218n>n-D$ y $2r_2-3r_1<1-D$ quedan fuera—, y ninguno está en
$R\cup2R\cup P_0\cup X\cup Y$. Correcto. Nótese que $r_1\nmid2r_2$, de modo que $r_1$ y $2r_1$ sí reviven.

**Disponibilidad.** $(0{,}008+o(1))Q$ primos en el interior frente a $(0{,}0025+o(1))Q$ necesarios, y
$\sim0{,}001Q$ en cada extremo frente a uno necesario. Correcto.

**No reaparición.** La observación de la línea 120 es la correcta y es esencial: la lista se calculó **sin**
clases de reserva, luego cambiar clases de reserva solo puede matar más, nunca resucitar un punto ajeno.
Correcto.

**Conclusión §8: sin objeción.**

## 9. Auditoría del verificador

Leí `verificar.py` entero. Resumen de lo que realmente comprueba y de lo que no:

Comprueba de verdad:
- `etiquetas()`: con $n=2\cdot10^6$, $M=2310$, $p=1\,014\,749$, que la ventana contiene exactamente los seis
  colores esperados; que las seis etiquetas de peso dos **cruzadas** dan siempre un divisor común en
  $\{3,5,7,11\}$ en ambos sentidos; que las ocho elecciones de copia dan siempre 9 aristas con los colores
  esperados y óptimo entero 4 incluyendo la pareja auxiliar; y que los soportes por copia son disjuntos con
  $\ge12$ residuos admisibles.
- `ensayo()`: reconstruye la criba **desde cero** por posiciones originales $i=1,\dots,n$ con todas las clases
  (no reutiliza la lista esperada para construirla) y compara `H == esperado` como conjuntos exactos; verifica
  `len(H)==m+4g`; verifica que todos los puntos bajos son positivos e impares; y **recalcula el grafo**
  `reales` por fuerza bruta sobre todos los pares (bajo, alto par) con diferencia prima $>n/2$, exigiendo
  `reales == aristas`. Esto último es una comprobación fuerte: cierra la posibilidad de aristas parásitas en
  los ejemplos.
- El óptimo entero por bloque se obtiene por enumeración con la condición correcta (las tres coordenadas
  —bajo, alto, color— distintas dentro del subconjunto), dando 3; y la condición de masa
  `max(count)==2` garantiza que el peso $1/2$ respeta capacidades.
- Se ejercitan las dos paridades del ajuste (`paridades == {0,1}`), con seis asignaciones
  ($n\in\{10^6,2\cdot10^6\}$, $D=n/200+j$, $j\in\{0,20,50\}$).
- No hay ningún `assert`: `comprobar` imprime y lanza `SystemExit(10)`, luego es seguro bajo `python -O`.
  Lo ejecuté con `-O` en mi propio control y el paquete pasa `lint-verifier`.
- El control negativo quita un punto activo de la lista esperada y **dispara** (`VIOLATION`, código 10).

No comprueba (y el informe lo declara en la línea 138, con honestidad):
- $y=2$ en vez de $\exp(L^{7/10})$, de modo que los únicos «lisos» son potencias de dos;
- geometría de prueba (bajos primos, altos dobles de primo) en vez de las ventanas $X,Y$ asintóticas;
- $I$ se **imprime** como $m+3g$, no se calcula globalmente; se infiere de `opt==3` por bloque más la
  disyunción de bloques y de colores. La inferencia es correcta (los $8g$ primos de `base` son distintos y
  ningún bajo impar puede ser el doble de un primo), pero conviene saber que la cifra `I=` de la salida es
  derivada, no medida. *Clasificación: cosmético.*
- nada del recuento asintótico, de Kelley–Meka, de Rankin ni de las cotas probabilísticas.

**Conclusión §9: el verificador es honesto, su control negativo funciona y lo que comprueba está bien
elegido (en particular la igualdad exacta de la lista de huecos y la reconstrucción independiente del grafo).**

## 10. Hallazgos

1. **[cosmético] §2, enumeración de aislamientos.** No se citan las parejas $2R$–$Y$ y $2R$–$P_0$.
   Ambas cumplen $|{\cdot}|\le0{,}32n<n/2$. *Reparación:* añadirlas a la frase. *Comprobada: sí.*
2. **[cosmético] §2, etiquetas.** El argumento de divisibilidad en los dos sentidos requiere que $U\setminus V$
   y $V\setminus U$ sean ambos no vacíos, lo que se tiene **porque todas las etiquetas tienen el mismo
   cardinal $\lfloor b/2\rfloor$**. El sentido cruzado da $2r\not\equiv0$, no $0$. *Reparación:* decirlo
   explícitamente, es una premisa de diseño y no un detalle. *Comprobada: sí.*
3. **[wording] §1, línea 6.** «para **todos** sus huecos $H_0$ en $[1,n]$» sugiere una familia de conjuntos
   cuando $H_0$ es el conjunto de huecos, único una vez fijadas las clases. *Reparación:* «tales que su
   conjunto de huecos $H_0$ en $[1,n]$ cumple, frente a $P=(n/2,n]\cap\mathbb P$, …». *Comprobada: sí.*
4. **[cosmético] §6, papel de $a_0$.** Conviene escribir que las parejas auxiliares no son necesarias para la
   brecha sino para absorber posibles aristas parásitas de color en $A$ (p. ej. $(q+q')/2$ en los grupos
   exteriores) sin alterar $\nu\le3g+a_0$. Es el motivo de la robustez del recuento y hoy queda implícito.
   *Reparación:* una frase. *Comprobada: sí, la cota $\nu\le 3g+a_0$ se sostiene con o sin esa frase.*
5. **[cosmético] §7 / verificador.** La salida imprime `I=m+3g` como valor derivado, no medido. Sugiero
   renombrarlo o añadir una nota, para que nadie lo lea como un óptimo calculado.
   *Reparación:* comentario en el programa. *Comprobada: la inferencia es válida.*

Ningún hallazgo es una laguna, un error, ni un contraejemplo. No encontré ningún paso cuya reparación exija
cambiar la construcción, los parámetros o las constantes.

## 11. Veredicto final

**Sin objeción**, para el digest congelado
`sha256(SHA256SUMS)=bfc58f2f88dc32cfbf12d5087d604c3ca765d3ca1b9644cf91d93e4a09ac5ebf`
(y en particular `paquete/informe.md = e5b10e12dc2744fdb3d87138f2657841e1c49d980636cb4b07ba23e5d30f8c1b`,
`paquete/verificar.py = d0ee9fcc8d856c7c31e84c7016534ea140f01c3010b22535872a41da8c4e922a`).

«Sin objeción» no es «correcto». Es un argumento escrito, largo y con muchas piezas que encajan justo; lo que
digo es que recorrí todas las piezas que el encargo enumera y no hallé ninguna que ceda.

Estado del resultado tal y como yo lo describiría: **afirmación pendiente de más revisión entre familias,
sin formalización en Lean**. No es un resultado «verificado en Lean»: el paquete no contiene ninguna
declaración Lean del enunciado de B-136, y el fichero del catálogo tiene `sorry` en las cuatro entradas.
Respecto del problema original de Erdős, este trabajo **no** cierra 688.I ni 688.II ni aporta cota alguna
sobre $\epsilon_n$; acota la pérdida del redondeo para una asignación adversa concreta.

## 12. Lo que no comprobé

- **Kelley–Meka, teorema 1.2.** No tuve acceso a la fuente (sin red). Tomé el enunciado tal como lo transcribe
  UN («densidad $2^{-d}$ en $[N]$ da $\ge N^22^{-O(d^{12})}$ ternas ordenadas $x+y=2z$»). Observo que el
  argumento es **robusto al exponente**: con $d=O(\ell)$ y $E=e^{\ell^{13}}$, cualquier exponente constante
  $C<13$ sirve. Aun así, verificar el número de teorema, las hipótesis y el exponente contra el preprint
  queda **pendiente de forma explícita**, igual que la auditoría de si existe formalización Lean sorry-free.
- **Las secciones §§3–5 de UI** (redondeo del emparejamiento fraccionario, dualidad, extracción). No se usan
  aquí: B-136 solo invoca la identidad (1) del §2 de UI, que sí verifiqué de forma independiente.
- **Los recibos y controles de UN y UO.** No estaban en el manifiesto del paquete; no los ejecuté. Las
  precisiones de `todosaltos-alcance.md` sí las leí y las usé donde corresponde (factor dos en el paso de
  ternas ordenadas a pasos positivos).
- **El comportamiento para $n$ concretos de tamaño realista.** Todas las cotas son asintóticas y los únicos
  ejemplos ejecutables ($n\le2\cdot10^6$, $y=2$) usan una geometría de prueba distinta; no afirmo nada sobre
  a partir de qué $n$ valen las desigualdades.
- **Búsqueda de trabajo previo.** No me correspondía y no la hice; no emito juicio de novedad.
- **Lean.** No ejecuté `lean_gate`. No procede sobre este paquete.
- **Prosa de otros revisores.** Deliberadamente no leída, para mantener la independencia.
