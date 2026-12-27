# B-212 · Revisión independiente de la consulta de ausencia

Revisor **auditoria_extremo**, 26 de diciembre de 2026. Base
`5f75dce3a9ab422ff51088a801814510c0e5201b`, copia local
`07b4d69385f18fdab87c4c0bc02120ab15dc4ecc`, versiones 50/7/87.

## 1. Reconstrucción en frío

Fijé esta sección antes de abrir las pruebas de B-212, leyendo la ficha, su
relevo y los antecedentes, en particular [B-206, §§2–3 y 6](../../packets/precision_alta/informe.md).

Sea $L=\log n$ natural. En $I=[1,n]\cap\mathbb Z$ se elige una clase verdadera
por primo. Tras la primera muestra y lo ya fijado, quedan etiquetas $R$ y
pesos $0\le f\le F\le h\le1$ determinados al consultar. Para cada $p\in R$
y cada uno de sus $p$ residuos $z$ se quiere el conteo ponderado de puntos
en esa fila sin aciertos de $R\setminus\{p\}$. El grado verdadero $d_p$
y el observado $J_p$ excluyen a $p$. Las marcas nuevas, de probabilidad
$\theta$, se toman por primo y son compartidas por todas las filas.
En (6) se estudia el error **centrado** a grado moderado
$$
Z_{p,z}=\frac pn\sum_{x\in I,\ x\equiv z\bmod p}
 f(x)1_{d_p(x)\le V}\big(W(J_p(x))-G(d_p(x))\big).
$$
El sesgo de $G$ respecto a $1_{d_p=0}$ se cobra aparte. El máximo absoluto
es sobre $z$ después de la muestra. El valor esperado es condicional al
pasado, sin maximizar sobre historias después de ver las marcas.

La pregunta que contrastaré es si al salir de $T\to\infty$ se puede
garantizar, uniformemente en perfiles, un error $o(1)$ por primo y, para
una banda $Q$ de extremos proporcionales a $n/L$,
$\mathbb E\sum_{p\in Q\cap R}p^{-1}\max_z|Z_{p,z}|=o(1/L)$ cuando
$\theta=o(1)$. Por el teorema de los números primos, la masa de una banda
de razón fija mayor que uno es $\asymp 1/L$. Un contraejemplo agregado
necesita **una misma configuración** antes de las marcas, sin escogerla
por separado para cada primo ni después de ver la consulta. Para el
estimador de B-206 ensayaré puntos de grado uno y filas sin vecinos
observados. Para una objeción a cualquier estimador habrá que precisar
qué conoce antes de responder y el orden entre regla, perfil y azar.
Intentaré invalidar la suma mediante dependencia entre filas o selección
previa de etiquetas. Terminaré cuando queden separados el error centrado,
el error para la ausencia y el efecto realmente demostrado sobre el valor.

Para el #688, $H_n(u)$ minimiza huecos con una clase por primo $n^u<p\le n$.
Por [B-119](../../packets/reparar/alcance.md) y [RepairLimit](../../../RepairLimit.lean),
la parte II equivale a $H_n(u)/(n/L)\to\infty$ para todo $0<u<1$ fijo.
B-206 (15) conserva esta escala dejando libres los primos superiores a
$n/\lceil\log_2(n+1)\rceil^2$. El orden $1/L$ en una puntuación normalizada
corresponde a $n/L$ puntos. Un obstáculo para el método de consulta no
prueba una pérdida de cobertura de esa magnitud, ni contradice (6) bajo
sus hipótesis, ni decide ninguna parte del problema.

## 2. Dictamen y modelo contrastado

**Favorable** al teorema de [la segunda respuesta, §§1–2](../../packets/prueba_extremo/completo.md)
con las correcciones y el complemento puntual de [la nota](../../packets/prueba_extremo/nota.md).
El [fragmento inicial](../../packets/prueba_extremo/informe.md) no es una prueba.
Las dos respuestas son de Opus según los registros. La simplificación,
la nota y el verificador de producción se deben al orquestador.

Pongo $\ell=\log L$, $P_0=(n^{1/4},n^{1/2}]$ y $Q=(n/L,n]$, siempre
restringidos a primos. Son disjuntos para $n$ grande. En $P_0\cup Q$ se
elige una clase uniforme e independiente por primo, formando $a$.
Para $q\in Q$ y **todos** sus residuos $z$, $A_{q,z}$ cuenta los puntos
de la fila en $I$ que evitan las clases de todos los demás primos.
Aquí $A$ es un entero, igual a $n$ veces la puntuación de B-206 con peso
uno y todas esas etiquetas pendientes. Se revelan todas las clases de $Q$,
el subconjunto $M\subseteq P_0$ y sus clases. El vector completo de marcas
es independiente de $a$, con $\Pr(p\in M)=\pi_p\le\pi=1/100$.
Las marcas pueden depender entre sí.

Para todo $n$ suficientemente grande, toda ley así y toda regla que
seleccione $\hat z_q$ con esos datos, escribiendo
$D_q=\max_z A_{q,z}-A_{q,\hat z_q}$ y $m_q=\lfloor n/q\rfloor$, se tiene
$$
 \forall q\in Q,\quad \mathbb E D_q\ge m_q/5,\qquad
 \mathbb E\sum_{q\in Q}D_q\ge n\ell/(3L).
$$
La esperanza es sobre configuración y marcas. La regla puede coordinar
todas las decisiones y usar monedas independientes, fijándolas antes de
aplicar el argumento. Para cada regla y cada ley hay **un perfil** anterior
a la muestra con al menos el déficit agregado en esperanza sobre la
muestra y las monedas. No se asegura el mismo perfil para cada cota
puntual. Intercambiar «toda regla» y «existe perfil» sería falso, pues
para un perfil fijo la regla constante que devuelve sus maximizadores es
admisible. Tampoco es una cota para cada realización. Con marcas
independientes de tasa positiva, $M=P_0$ puede ocurrir y permite acertar
todos los máximos.

## 3. Prueba reconstruida y ataques a la uniformidad

**Intento de explotar la información visible.** Condicionado a la vista,
las clases ocultas siguen siendo independientes y uniformes. La esperanza
de $A_{q,z}$ es exactamente el número de puntos de la fila que evitan las
clases visibles distintas de la propia multiplicado por
$C_M=\prod_{p\in P_0\setminus M}(1-1/p)$. Por tanto la puntuación esperada
del selector está acotada por $\lceil n/q\rceil\mathbb E C_M$, incluso al
maximizar después de ver las marcas. Con marcas independientes
$\mathbb E C_M=\prod_{p\in P_0}(1-(1-\pi_p)/p)\le 2^{-(1-\pi)}+o(1)$.
Aquí uso Mertens para $\sum_{P_0}1/p=\log 2+o(1)$ y
$\sum_{p>n^{1/4}}1/p^2=O(n^{-1/4})$.

Con marcas correlacionadas esta factorización puede fallar. Sean
$T_0=-\log C_\varnothing$ y $S=\log(C_M/C_\varnothing)$. Entonces
$0\le S\le T_0$, $\mathbb E S\le\pi T_0$ y por la cuerda
$C_M\le C_\varnothing+(1-C_\varnothing)S/T_0$.
Así $\mathbb E C_M\le \pi+(1-\pi)C_\varnothing=0{,}505+o(1)$.
La marca común de tasa $\pi$ satura esta última desigualdad para
$\mathbb E C_M$, sin asegurar que cualquier fila evite lo visible.
El $o(1)$ no tiene signo prescrito.

**Intento de destruir todas las filas largas.** Sea $s_Q=\sum_Q1/q$.
Por suma parcial y el teorema de los números primos, con error relativo
uniforme para $t\ge n/L$,
$$
 s_Q=O(1/L)+(1+o(1))\int_{n/L}^n\frac{dt}{t\log t}
     \sim \ell/L .
$$
Los términos de borde son $O(1/L)$. Es suficiente la forma usual del
teorema. Para cada $q$ tomo a priori la familia más numerosa de filas de
igual longitud $m$. Tiene $N\ge q/2$ miembros, y
$m_q\le m\le m_q+1\le L+1$. Para cualquier otro primo $p$ del modelo, el
paso $q$ es invertible módulo $p$ y $m<p$ eventualmente. La probabilidad
de libertad total de cada fila es, con productos sobre los demás primos,
$$
 b=\prod_{p\ne q}(1-m/p)
   =\exp\{-m(\log 2+o(1))\}.
$$
En efecto, el resto del logaritmo es $O((L+1)^2 n^{-1/4})=o(1)$ y
$m s_Q=o(m)$ también cuando $m$ es pequeño. Para $X$ igual al número de
filas totalmente libres, $\mathbb E X=Nb\ge n^{1-\log 2-o(1)}\ge n^{0{,}30}$.

**Intento de correlacionar el éxito de filas distintas.** La inyección
anterior hace que el número $c_p$ de residuos compartidos cuente
exactamente las parejas entre ambas filas congruentes módulo $p$.
Cada diferencia es no nula y de módulo menor que $n$. Cuatro divisores
primos distintos mayores que $n^{1/4}$ darían producto mayor que $n$.
Así $\sum c_p\le3m^2$. El cociente local entre probabilidad conjunta y
producto de las marginales es
$$
 \frac{1-(2m-c_p)/p}{(1-m/p)^2}
 =1+\frac{c_p/p-m^2/p^2}{(1-m/p)^2}
 \le 1+4c_p/p
$$
eventualmente, pues $m/p\le1/2$. El cociente global es a lo sumo
$\exp(12m^2n^{-1/4})=1+o(1)$. La diagonal cuesta a lo sumo
$1/\mathbb E X$ en $\operatorname{Var}(X)/(\mathbb E X)^2$, luego
$\Pr(X=0)=o(1)$ por Chebyshev. Las cotas son uniformes en $q$. No se
afirma que todos los primos tengan éxito a la vez.

**Redondeos.** Con $m_q\ge2$ resulta
$\mathbb E D_q/m_q\ge1-1{,}5\cdot0{,}505-o(1)=0{,}2425-o(1)$.
Para $q=n$ primo solo hay filas unitarias y queda $0{,}495-o(1)$.
Si $n/2<q<n$, la fila de $1$ contiene también $1+q$. Por la misma
fórmula del producto, aplicada a esos dos puntos, está libre con
probabilidad $1/4+o(1)$. El máximo vale al menos uno con probabilidad $1-o(1)$.
Sumar las probabilidades de alcanzar uno y dos da una esperanza de al
menos $5/4-o(1)$, sin ninguna independencia entre los sucesos. Descontar
$2\cdot0{,}505+o(1)$ deja $0{,}24-o(1)$. Esto verifica $m_q/5$ en todos los casos.

**Agregado.** Para conservar $1/3$ uso la estimación anterior al redondeo
a $m_q/5$. Como $|Q|=O(n/L)$,
$$
 \sum_{q\in Q}m_q=ns_Q+O(n/L),\qquad
 \sum_{q\in Q}\mathbb E D_q\ge(0{,}495-o(1))n\ell/L .
$$
También se verifica la vía del autor. En $q\le n/100$ queda al menos
$(1-1{,}01\cdot0{,}505-o(1))m_q\ge0{,}48m_q$. El resto tiene masa
$O(1/L)$ y déficit no negativo. En la sola banda $(n/L,2n/L]$ hay
$\sim n/L^2$ primos con $m_q\ge L/2-1$ y $m_q\le L$, por lo que la
pérdida esperada allí es $\asymp n/L$.

## 4. Contraste con la ficha y afirmaciones rechazadas

1. **Estimación uniforme.** Para puntuaciones estimadas visibles
   $\widetilde A_{q,z}$, elíjase un maximizador suyo deshaciendo empates
   por el menor residuo. Comparando en ese residuo y en un máximo verdadero,
   $D_q\le 2\max_z|\widetilde A_{q,z}-A_{q,z}|$. Por tanto, para el error
   $e_q=(q/n)\max_z|\widetilde A_{q,z}-A_{q,z}|$ se tiene
   $\mathbb E e_q\ge q m_q/(10n)\ge1/20$ y
   $\mathbb E\sum_Q e_q/q\ge\ell/(6L)$. En la banda de razón dos del §3
   la cota inferior es de orden $1/L$. Esto responde a la alternativa de
   estimación de la **ausencia verdadera** en la ficha. No se limita el grado
   a uno ni se exige independencia entre filas.

2. **Primera muestra y consulta.** Con $h=1$, si se fijan primero las
   clases verdaderas de una muestra $I_0$ y se consulta por separado otra
   de las restantes, el peso $F$ elimina justo los aciertos de $I_0$.
   Para $q\notin I_0$ queda la misma identidad
   $nA^{\rm B206}_{q,z}=A_{q,z}$ al excluir $q$. Con muestras independientes
   de tasas $\beta,\theta=o(1)$ por primo, la unión de revelaciones bajas
   tiene tasa $\beta+(1-\beta)\theta\le1/100$ eventualmente. El reparto de
   las marcas entre etapas no informa de las clases ocultas. Incluso
   al condicionar a $q\notin I_0$ la ley baja no cambia, de modo que sumar
   solo sobre altos supervivientes multiplica la cota en esperanza por
   $1-\beta$. Esto describe la primera consulta, sin sustituciones previas,
   y permite las etiquetas altas completas como información adicional.
   No se extrapola a historiales que revelen más datos.

3. **Fragmento inicial, §§5–8.** Falta la parte que define y prueba sus
   lemas. En la lectura con $A/n$ su constante $1/200$ queda cubierta
   **en esperanza** por el complemento, aunque el argumento allí citado
   no está disponible. Quitar la esperanza del agregado es inválido.
   Para $A/n$ se suman los déficits y se multiplica una sola vez por $n$.
   El peso $1/q$ corresponde al error ya reescalado por $q$. Contar
   oportunidades como huecos es falso. Por ejemplo, si las etiquetas
   verdaderas son todas cero, las filas propuestas de residuo uno para
   dos altos incluyen ambas el punto libre $1$. El exceso de incidencias
   sobre la unión es $\sum_x(D(x)-1)_+$, que para grado tres vale dos en
   vez de las tres parejas. El tope $D\le\ell$ por sí solo tampoco aporta
   en esa cuenta un error $o(n/(L\ell))$.

4. **Escalas del fragmento.** Para $Q$ completo es falso que
   $s_Q=O(1/L)$. En una fila fija con $m\asymp L$ el número esperado de
   incidencias de los otros altos es $m(s_Q-1/q)\asymp\ell$. El recorte
   $K\le L$ no incluye las bandas hasta $K=L^2$, y $q\asymp n/K$ no da
   $\lfloor n/q\rfloor=K$. Tampoco hay aquí un umbral de imposibilidad
   en $0{,}027$. Para cada $\pi<1$ fijo la misma suma da como coeficiente
   inferior asintótico $(1-\pi)/2$ con correlaciones, y
   $1-2^{-(1-\pi)}$ con independencia. No certifico las conjeturas finales
   de coste del fragmento.

5. **Segunda respuesta.** En el lema A se sustituye $\pi_p$ por $\pi$
   solo como mayoración y se conserva $o(1)$ con $0{,}505$. En el lema B
   la cota es $L+1$ para la longitud y se descarta la cadena que presenta
   $\ell$ como $o(m)+o(1)$ incluso para $m=1$. El §3.1 yerra al declarar
   falsa la cota puntual a partir de una estimación insuficiente. La
   división en tres casos del §3 de este dictamen resuelve la objeción.
   En el §5, si las revelaciones dependen de $a$, falla el condicionamiento
   empleado. Eso solo no decide cuánto se puede recuperar. Con transmisión
   explícita de todas las clases bajas sí se calcula cada máximo.

6. **B-206.** Rechazo la pretendida refutación de (4), (6) o (7)–(13).
   Fuera de $T\to\infty$ no se dispone de sus parámetros. Si $k=0$,
   $16j/k$ ni siquiera está definido. Postular $G=1$ y $W=1$ a grado
   moderado anularía por definición el error centrado, sin aproximar la
   ausencia en grado uno. La prueba revisada tampoco separa ese error
   del sesgo y la cola en las consultas verdaderas. La palabra existencial
   de B-206 puede depender de $a$. El caso de B-212 usa solo dos familias
   de primos y trata puntuaciones separadas. Quedan fuera el valor de la
   unión, la optimización sobre el intervalo completo de primos y el
   mensaje adaptado de B-215. El paso siguiente es cotejar por separado
   la diferencia de uniones bajo la información permitida en esa ficha.

## 5. Evidencia y cierre

Revisión de 19:33 a 19:40 UTC. Leí ambas respuestas, la nota y el
verificador completos, las cinco fuentes y los dos controles de la ficha,
y contrasté la equivalencia con [la prueba escrita de B-119](../../packets/reparar/informe.md)
y `RepairLimit.lean`. No reaudité la cadena Lean ni ejecuté Lean.
La primera sección quedó fijada a las 19:34:23 UTC.

SHA-256 de los objetos revisados en `research/packets/prueba_extremo/`

| Archivo | Huella |
|---|---|
| `informe.md` | `1e8dee7336468b35053114da9831c7fa4d96d74e3a555e788dfbe71f7bd61879` |
| `completo.md` | `dc0d29355af52e0e2d9db9e6d44f0f49b5c78ad815fcb23fb820c69e6e23d3d9` |
| `nota.md` | `7d4dece9f06e02bebd0f195a01ac36e8393bdf97bf7d6723ae0c87e5627aff97` |
| `verificar.py` | `e4b3990199cb0cecfcf78b2d619531f66840893770b35f5dc7a4740bebf70709` |

Con Python 3.12.14 ejecuté `python3 research/packets/prueba_extremo/verificar.py`
y `python3 research/reviews/prueba_extremo/control.py`, también con
`--self-test`, y repetí los cuatro con `python3 -O`. En ambos modos
obtuve 0 y `CONTROL_OK` en los ensayos positivos, 10 y `VIOLATION:` en los
mutantes.

* El verificador de producción reproduce la salida del recibo, con
  déficits sin marcas de $4/7$ y $123/115$. Omitir las coincidencias
  entre filas falla en $q=23$, residuos 0 y 1. Es legítimo no enumerar
  la clase propia independiente. La línea de mezclas acota la ley producto
  por la cuerda, pero no calcula un selector con marcas correlacionadas.
* El [control independiente](control.py) usa $n=131$, clases bajas de
  $5,7,11$ y una subfamilia alta con $29$ y el primo consultado.
  Cada uno de $131,127,67,61,31$ se prueba sobre $11165$ traslaciones
  equiprobables por el resto chino. Comprueba los dos momentos de $X$,
  las dos colas cuando $m_q=1$ y la media condicional punto por punto
  mediante dígitos sin acarreo. Maximiza tras condicionar y contrasta
  tres leyes de marcas, dos correlacionadas. Con $q=n$ y marca común,
  usar en su lugar la cota producto da la falsación exacta
  $439/700>3133013/5000000$. Además $1002-1=7\cdot11\cdot13$ realiza
  tres divisores en filas distintas módulo 337. Son ensayos finitos.
  El límite se justifica en el §3. La huella SHA-256 de `control.py`
  es `9a369ed5b2426c2457f4dbbb74fd7af2d579a2d4d27f96cd6e4d1f4c525e329a`.

Pasaron `sha256sum -c` sobre ambos manifiestos, `git diff --check` y
`python3 tools/check_public.py` (2024 archivos, 383 módulos, 199 entradas
del mapa, 73 fichas y 6 reservas en la copia). No hay remoto configurado.
En el cotejo de las 19:39 UTC, `main` pasó de la cabeza de la copia a
`7d1a97e01b1c94fd2e431c384fc0d23f4e37c96b`, versiones 51/7/87.
Los cambios de B-211 y B-214 dejan idénticos la ficha, reserva y relevo
de B-212. Los cinco SHA-256 de las fuentes y los nueve del relevo coinciden
en la base, la copia, sus archivos de trabajo y esa referencia. Comunicado
al orquestador para su integración.
