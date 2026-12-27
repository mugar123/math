# B-234 · Momento ponderado de una familia de primos

Autoría de `momento_ponderado`, rama local `r20/momento_ponderado`. Base de reserva
`c72af6a69b4f8d3c9a30f53010f1639e6832d00c`, copia
`edff57505cb47d0b32c90f96e8ad4fa4a0e2be71`, versiones 70/10/112.

## Pregunta y ensayo inicial

Para cualquier natural $n$, sea $S$ un conjunto finito de primos con $n^9<p^{25}$
y $p\le n$. Una función $a$ elige una clase por primo. En $I=[1,n]\cap\mathbb N$
denoto por $j_m$ el número de clases de $S$ que contienen a $m$. Sean pesos reales
$0\le w_m\le b$ en $I$, con $b\ge0$. Defino
$Y=\sum_I w_m(j_m-1)_+$ y $P=\sum_I w_m j_m(j_m-1)_+$.
¿Todo real $0<\kappa\le P$ da $\kappa^2\le Y(b|S|^3+2\kappa)$?

El ensayo inicial aplica Cauchy con pesos $w_m(j_m-1)_+$ y controla las ternas
por su masa sin peso multiplicada por $b$. El ensayo comprueba el sentido de la sustitución
de $P$ por $\kappa$, incluidos pesos nulos, grados cero y uno e igualdad.
La parada es la verificación Lean de esta implicación finita para B-236 o el
primer obstáculo preciso. No se presupone cobertura ni masa total uno.

## Prueba de [force_charge](../../../GapMoment.lean)

**Sí.** Escribo $y_m=w_m(j_m-1)_+$, $t_m=j_m(j_m-1)_+(j_m-2)_+$ y
$B=b|S|^3$. Se cuentan pares y ternas **ordenados** de primos distintos.

Si dos sitios compartieran tres primos $p,q,r$, su diferencia no nula
sería múltiplo de $pqr$. El corte estricto implica $(pqr)^{25}>n^{27}$
y $pqr>n$, imposible. Así, cada terna se cobra a lo sumo una vez.
[Redundancy.triple_moment](../../../Redundancy.lean#L56) formaliza
$\sum_I t_m\le |S|^3$ contando primero ternas sin ordenar. La lista
`List.range' 1 n` contiene exactamente los naturales de $1$ a $n$.
Los pesos dan $\sum_I w_m t_m\le B$.

La identidad puntual de [Redundancy.second_identity](../../../Redundancy.lean#L74)
da $M=\sum_I y_m j_m^2=\sum_I w_m t_m+2P$. En Lean la resta truncada y
el producto son naturales antes de pasar a los reales.
Aplico `Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul` de Mathlib a
$(y_m j_m)^2=y_m(y_m j_m^2)$, con ambos factores no negativos. Resulta
$P^2\le YM\le Y(B+2P)$. Es la versión ponderada de la cuenta en
[Redundancy.T_sq_le](../../../Redundancy.lean#L82), cobrando el exceso de $S$.

Para usar la cota inferior de pares, el lema privado de `GapMoment` prueba

$$
 \kappa^2 P\le P^2\kappa\le Y(B+2P)\kappa\le Y(B+2\kappa)P.
$$

La diferencia en el último paso es $YB(P-\kappa)\ge0$. Se cancela $P>0$.
Sustituir solo a la derecha sería inválido como inferencia algebraica.
Con $P=B=3$, $Y=\kappa=1$ se tendría $9\le 9$ de partida y se pediría $9\le5$.

## Fronteras y cálculo exacto

Los grados cero y uno dan $y_m=t_m=0$. En grado dos se tiene $t_m=0$ y el
término $2P$ recoge el momento completo de esos sitios. Los pesos nulos nunca
se cancelan. Si $n=0$, $|S|\le1$ o $b=0$, la hipótesis $0<\kappa\le P$ es
imposible. Se admite $P=\kappa$.

Con Python 3.12.14 ejecuté por entrada estándar una enumeración exacta
(`python3 -B -`). Para cada $0\le n\le6$ elegí todos los primos admisibles de
$\{2,3,5\}$ y recorrí, para cada uno, su ausencia de $S$ y todos sus residuos.
Para todos los vectores $u=6w\in\{0,1,3\}^n$ tomé $6b=\max u$, cero si está vacío.
Acumulé $6Y,6P,6M,6\sum_I w_m t_m$ con enteros. Comprobé Cauchy, la identidad
puntual sumada, la cota de las ternas y, para $K=12\kappa$ igual a $6P$ o $12P$
cuando $P>0$, la comparación $K^2\le4(6Y)(6B+K)$.
Pasaron 71 311 casos, con 37 399 de masa de pares nula. Los 33 912 restantes
dieron igualdad en Cauchy y 3 726 de ellos tuvieron masa de ternas positiva.

Dos ensayos más con `fractions.Fraction` discriminan la desigualdad estricta
y el papel del corte. Los pesos omitidos son cero y $b=\max w$.

* En $n=16$, $S=\{3,5,7\}$, $a_p=106$, $w_1=1/2$, $w_{16}=1/6$, los grados
  con peso son 3 y 2. Resultan $(Y,P,M)=(7/6,10/3,29/3)$ y $YM-P^2=1/6$.
* Al retirar el corte, en $n=150$ con $S=\{2,3,5\}$, $a_p=0$ y peso uno en
  los cinco múltiplos de 30, resulta $P=30$, $Y=10$, $B=27$. Para $\kappa=P$
  se exigiría $900\le870$. La misma terna aparece en cinco posiciones.

## Verificación y entrega

Cotejé `HEAD` y `main` locales con el SHA de copia y las versiones iniciales.
No hay remoto configurado. Desde la reserva solo cambió el registro de
asignaciones del catálogo. Leí las pruebas usadas de la cuenta de ternas,
la identidad y Cauchy, incluidas las de coprimalidad y unicidad de la terna.
La lectura de [B-228](../brecha_entera/informe.md) fue parcial, como contexto
para el exceso en (5). Sus estimaciones analíticas no son premisas del lema.

Lean 4.36.0, revisión `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`,
Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Usé la caché de dependencias indicada para la ronda con `LEAN_NUM_THREADS=1`
y `LEAN_PATH` precedido por el directorio `oleans234`. En las siguientes órdenes
`prefix` designa el directorio de la ronda y `lock` el bloqueo de Lean compartido.

```sh
flock "$lock" lean -DwarningAsError=true -o "$prefix/oleans234/GapMoment.olean" GapMoment.lean
flock "$lock" lean -DwarningAsError=true --stdin
git diff --check
python3 tools/check_public.py
```

El módulo compiló con código cero. Por entrada estándar importé `GapMoment`,
consulté `#check @Erdos688.GapMoment.force_charge` y lo apliqué mediante
`example` al tipo pedido con nombres cualificados. La firma conserva el orden
`{n} {S} (a) {w} {b κ}`, con `a` explícito y los demás parámetros implícitos.
El grado es `Energy.degree` y el exceso es `Sync.charge`.
La única declaración pública dio `[propext, Classical.choice, Quot.sound]`
en `#print axioms` en ambas ejecuciones. Los dos últimos controles pasaron.
El control local contó 2 242 archivos, 418 módulos, 227 lemas y objetivos,
94 investigaciones y 6 reservas. También comprobé los blancos de los dos
archivos nuevos contra `/dev/null` mediante `git diff --no-index --check`.

### Huellas SHA-256 de la entrega y los antecedentes

| Fuente | SHA-256 |
|---|---|
| `GapMoment.lean` | `9ab1f31d3f410e92f85a9eca9677a746c81daa5d454ed44682d4253a1da43884` |
| `Redundancy.lean` | `81e833f2411438fe3aafb04725c217fc5aea79aa47153490623ad34a05b889ea` |
| `OverlapKernel.lean` | `36aa7bb772db01d891e517a128f228075a8e679164a5eb3c07f8b16f5a15a119` |
| `WindowBound.lean` | `1f4b55185a84b3a13b2b059bc0c1e9873b0e512e636080483ba9eead515dfa46` |
| `PrimeBridge.lean` | `e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8` |
| `WeightedRows.lean` | `ee3b12b6f740c1b9383475ec24e80abe638caee5c76c8af3b5bf8aa2771a5c80` |
| `research/packets/brecha_entera/informe.md` | `91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585` |
| `Energy.lean` | `a86cc36d44d99608b67f7783e1da1274448024fb29ec8ee855f1539de27a8faf` |
| `Overlap.lean` | `ce96172bde5ceea5dd3075fd1f66f217644a1e884145373cb3140e56f5ad2adb` |
| `Blueprint.lean` | `12674160fac212935bc5789853dfa612b9c9f90a65dc1235bd4c4a4c9f08ff0f` |
| `PairCount.lean` | `0cff126990dd193d9b85f84174ecb3ab08f0abbde6010837bb952cba2e2e7cb1` |
| `concentracion/Centers.lean` | `6ea0d6943f7fc2f2073f05b930d7f397c8372bd1074073ba9020251593d2e5b9` |
| `Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean` | `aa14f233b0b83a55314925b119fd1cd2824a055cf1ebab8ec7f23fab96305f45` |

## Relevo para B-236

Importar `GapMoment` y aplicar `Erdos688.GapMoment.force_charge a hs hw hu hb hk hp`
a las clases que entregue B-235, con la misma función de pesos y la cota $b$.
Queda a cargo de la integración comparar esta pérdida con el coste del borde,
los huecos y las clases añadidas. B-234 solo prueba la implicación finita.
La revisión independiente, la compilación completa y cualquier cambio
de estado corresponden a la ronda de integración.
