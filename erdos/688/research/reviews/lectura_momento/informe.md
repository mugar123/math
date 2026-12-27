# B-234 · Revisión independiente del momento ponderado

## Reconstrucción a partir de las fuentes

Leí [GapMoment.lean](../../../GapMoment.lean) y reconstruí su afirmación antes de cotejar el informe de producción. El objetivo era comprobar si la misma $\kappa$ puede sustituir a la masa exacta en ambos miembros, para el mismo conjunto de primos y las mismas clases. Empecé buscando fallos al reducir solo el miembro derecho. El criterio de parada era una prueba para toda asignación o un contraejemplo admisible, y la comprobación del enlace finito con B-236.

En `Erdos688.GapMoment.force_charge`, $n$ es natural, $I=\{1,\ldots,n\}$ y $S$ es un conjunto finito de $s$ primos distintos con $n^9<p^{25}$ y $p\le n$. Una función $a:\mathbb N\to\mathbb N$ escoge una clase por primo. Sus representantes pueden exceder el módulo. Para $m\in I$ defino

$$
 j_m=\#\{p\in S:a(p)\equiv m\bmod p\},\quad
 d_m=(j_m-1)_+,\quad q_m=j_md_m,\quad t_m=q_m(j_m-2)_+.
$$

Con $b\ge0$ y $w:\mathbb N\to\mathbb R$ tal que $0\le w_m\le b$ solo en $I$, escribo
$u_m=w_md_m$, $Y=\sum_I u_m$, $P=\sum_I w_m q_m$, $T=\sum_I w_m t_m$ y $B=bs^3$.
Para todo $0<\kappa\le P$ el tipo afirma

$$
 \kappa^2\le Y(B+2\kappa).
$$

No presupone cobertura ni masa uno de los pesos. $Y$ mide solo el exceso de $S$. No hay condición $p^2\le n$.

### Recuento y dominio

`Energy.degree` cuenta el filtro por igualdad de restos. `Sync.charge` convierte a real la resta natural ya truncada. `pairs` cuenta pares ordenados de primos distintos y $t_m$ cuenta ternas ordenadas de primos distintos. En grados 0 y 1 los tres valores $(d_m,q_m,t_m)$ son nulos. En grado 2 son $(1,2,0)$. En todos los grados
$d_m j_m^2=t_m+2q_m$, por comprobación hasta 1 y por expansión desde 2. La conversión de `(List.range' 1 n).toFinset` a `Icc 1 n` usa $1\le m<1+n$, también para $n=0$.

Una terna común a dos sitios distintos obligaría a que $pqr$ dividiese la distancia positiva entre ellos. Los primos son coprimos dos a dos, pues el máximo común divisor divide a ambos y no puede igualar a los dos. En presencia de la terna, $n\ge2$ y $(pqr)^{25}>n^{27}\ge n^{25}$. La distancia es menor que $n$. Esta contradicción reconstruye `Centers.triple_gt` y `one_center`, donde $(m-k)+(k-m)$ en naturales es el valor absoluto. En `Redundancy.triple_count` los subconjuntos de tres primos de cada sitio son por ello disjuntos entre sitios. Multiplicar por $3!$ da

$$
 \sum_I t_m\le 6\binom{s}{3}\le s^3,\qquad
 T\le b\sum_I t_m\le B .
$$

Las dos últimas comparaciones usan, respectivamente, $t_m\ge0$ y $b\ge0$. Un mismo par sí puede repetirse en sitios distintos.

### Identidad independiente para el margen

Al desarrollar cuadrados se obtiene
$$
 R=\sum_{m<k\ \text{en }I}u_mu_k(j_m-j_k)^2
   =Y\sum_I u_mj_m^2-P^2=Y(T+2P)-P^2\ge0.
$$
Esta fórmula conserva los pesos reales, incluidos los ceros. Por expansión,
$$
 P\bigl[Y(B+2\kappa)-\kappa^2\bigr]
 =\kappa\bigl[R+Y(B-T)\bigr]+(P-\kappa)(YB+\kappa P).
$$
Cada sumando es no negativo y $P>0$. Esto prueba la conclusión sin dividir por $Y$ ni por el peso de sitio alguno. De hecho $P>0$ fuerza $s\ge2$, $b>0$ e $Y>0$, luego $T\le 6b\binom{s}{3}<B$ y el margen final es estricto aun si $\kappa=P$. La igualdad en el paso de cuadrados sí puede darse cuando el grado es constante sobre el soporte de $u$. Con intervalo vacío, $s<2$, $b=0$ o pesos nulos se tiene $P=0$, incompatible con $0<\kappa\le P$.

La prueba Lean usa Cauchy con factores no negativos $u_m$ y $w_m d_m j_m^2$, cuyo producto es $(w_m q_m)^2$. El tope $b$ se emplea solo en las ternas. `lower_mass` multiplica por $P>0$ y encadena
$$
 \kappa^2P\le P^2\kappa\le Y(B+2P)\kappa\le Y(B+2\kappa)P.
$$
Al final se cancelan los términos mixtos y queda $YB\kappa\le YBP$. El signo correcto depende de $Y,B\ge0$.

## Contraste y alcance del dictamen

**Favorable a B-234 para la implicación finita.** El [informe de producción](../../packets/momento_ponderado/informe.md) de `momento_ponderado` concuerda con la firma, las convenciones y la prueba. En Mathlib, `Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul` separa el caso de suma nula del segundo factor. En el caso positivo basta la desigualdad $2z\le x+y$ para $x,y\ge0$, $z^2\le xy$. Se usa con $x=u_m(\sum_I u_kj_k^2)^2$, $y=u_m j_m^2 P^2$ y $z=w_mq_m(\sum_I u_kj_k^2)P$. No se cancela una suma de signo desconocido.

### Un paso concreto para B-236

Sea $A_*$ la banda estricta $n^{c_*}<p\le n$, con $c_*=\varepsilon_n^*$. Supónganse un `Fractional.Certificate` de nivel 1 sobre $A_*,I$ con pesos $w$, la cota $w\le b$ en $I$ y $S\subseteq A_*$ admisible para $9/25$. Para una subbanda $(n^\alpha,n^\beta]$ basta $n>1$, $\max(c_*,9/25)\le\alpha<\beta\le1$ por `rational_cut_iff`. Para $h\ge1$ entero y $\kappa>0$ con
$$
 s^2\le h\left[\left(\sum_{p\in S}1/p\right)^2-\sum_{p\in S}1/p^2-\kappa\right],
$$
[GapTranslate.pick](../../../GapTranslate.lean) entrega $1\le r\le h$ y exactamente la premisa de pares de `force_charge` para $a'(p)=a(p)+r$. Se usa `prime_iff_isPrime` para la primalidad, y `nonneg` y `mass` del certificado. El signo estricto de $\kappa$ y la cota superior de $w$ se aportan aparte. Es el mismo peso, sin moverlo ni renormalizarlo.

**Siguiente paso propuesto.** Formalizar la siguiente comparación presupuestaria. Para $c\le c_*$ sea $N=\{p\text{ primo}:n^c<p\le n^{c_*},\ p\le n\}$ y sean $G$ los huecos antes del traslado en $A_*\cup N$. Trasladar todas las clases por el mismo $r$. Los huecos nuevos forman un conjunto $G'$ de tamaño a lo sumo $|G|+h$, pues todo $m>r$ sin cubrir procede de $m-r\in G$. Para el grado trasladado total $D$ se obtiene
$$
 Y\le\sum_I w_m(D_m-1)_+
 =\sum_I w_mD_m-1+\sum_{G'} w_m
 < b\left(h+|G|+\sum_{p\in N}\lceil n/p\rceil\right)=:E .
$$
En efecto, el coste en $A_*$ es menor que 1 por `cap` y `strict`, reduciendo el representante de cada clase módulo $p$. Cada otra clase cuesta a lo sumo $b\lceil n/p\rceil$ por `PrimeBridge.class_upper`. Esto incluye el primo del extremo superior de $N$ cuando procede. Es suficiente demostrar $E(B+2\kappa)\le\kappa^2$ bajo la hipótesis de pocos huecos para obtener una contradicción. La prueba escrita de esta comparación aclara la interfaz. Siguen fuera de B-234 las estimaciones uniformes, la disponibilidad de los parámetros y la separación de los supremos. La lectura de [B-228](../../packets/brecha_entera/informe.md) fue contextual, en particular su fórmula (5). Sus premisas analíticas no intervienen aquí.

## Intentos de refutación y control

El [control independiente](control.py) genera las progresiones desde su primer término positivo, contrasta la igualdad de restos y enumera permutaciones de dos y tres primos. Comprueba la disjunción de ternas, el margen de cuadrados y la sustitución simultánea para $\kappa=P/6,P/2,P$ si $P>0$.

* En $0\le n\le6$ se recorrieron todas las subfamilias, clases y vectores $w\in\{0,1/6,1/2\}^n$ con $b=\max w$ o cero en vacío. La escala entera de $1/36$ da los recuentos del autor. En $n=16$, $S=\{3,5,7\}$, los 105 vectores de residuos con $36w_m=6(1+(m\bmod 5))$ y $b=1$ dan dos casos $R>0$. Con $a_p=106$, $w_1=1/2$, $w_{16}=1/6$ y los demás nulos se reproduce $R=1/6$. También se alcanza grado 5 en el extremo $n=13$.
* El error de reducir solo la derecha se da con primos admisibles. En $n=71$, $S=\{5,7\}$, $a_p=1$ y peso unitario solo en $1,36,71$, se tiene $P=6$, $Y=3$ y $B=8$ con $b=1$. Para $\kappa=1$ se pediría $36\le30$. Con esos pesos divididos por tres, $h=71$ y $\kappa=2/2485$ hay igualdad en la condición de B-235. Solo $r=35,70$ alcanzan ese umbral y ambos satisfacen B-234.
* En el caso $n=16$, $a_p=106$, mantener solo $w_1=1$ y $w_{16}=-2$ da $P=2,Y=0$. Mantener solo $w_1=1$ y fingir $b=1/10$ da $36>147/5$ con $\kappa=P$. Sin el corte se reproduce el ejemplo de producción en $n=150$ con primos $2,3,5$ y peso unitario en los cinco múltiplos de 30, donde se exigiría $900\le870$.

Con Python 3.12.14 ejecuté desde `docs/` las cuatro órdenes

```sh
python3 -B ../research/reviews/lectura_momento/control.py
python3 -B ../research/reviews/lectura_momento/control.py --self-test
python3 -B -O ../research/reviews/lectura_momento/control.py
python3 -B -O ../research/reviews/lectura_momento/control.py --self-test
```

Los dos modos dieron las mismas salidas, con códigos 0 y 10 respectivamente. La ejecución directa como programa también pasó.

```text
CONTROL_OK casos 71311 P=0 37399 T>0 3726 Cauchy_estricto_n16 2 hipotesis_retiradas 3
VIOLATION: cambio de masa 36 > 30 P 6 kappa 1
```

## Procedencia y verificaciones

Revisor independiente `lectura_momento`, rama `r20/lectura_momento`, reserva `0b4cd2146d4353753751cc3b7cdb285b0cac14da` y copia `cedf16ea88153fa1ac753758536ab0bf31962225`, versiones 70/10/114. Entre reserva y copia solo cambió la coordinación. Al cotejar `main` local en `c976b2d268ed7c0bdfa193afcbcb95cf702e9c3b`, versiones 70/10/115, siguieron intactas las fuentes y la ficha B-234. No había remoto configurado.

Pasaron `git diff --check` y `python3 tools/check_public.py` desde la raíz de la copia, con 2 246 archivos, 419 módulos, 227 lemas y objetivos, 94 investigaciones y 6 reservas. Contrasté además cada fichero nuevo con `git diff --no-index --check /dev/null RUTA`, sin diagnósticos y con código 1 por diferencia. Esta revisión cubre la matemática, la lectura del código y los controles finitos. La compilación y reproducción de Lean corresponden a la integración. Entorno fijado en Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

| Fuente o control | SHA-256 |
|---|---|
| `GapMoment.lean` | `9ab1f31d3f410e92f85a9eca9677a746c81daa5d454ed44682d4253a1da43884` |
| `research/packets/momento_ponderado/informe.md` | `7f7e0e8629cce645b9e786bac5439d0c1b91d9588f6cd16b7225b5129f585bbb` |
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
| `GapTranslate.lean` | `d5e82a1637725aa014d849b97e5565b0e39faf4f142fbf92c36b068b43b42d4d` |
| `RealBridge.lean` | `61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc` |
| `Fractional.lean` | `e71b6981e0567960eecdea624b54c67f6a85949d512c71eac1b95d56a8b53d25` |
| `FractionalBand.lean` | `50456dbcd856c05cbdf8073b2ff4a2eeebe0f1efacfcac3b85719d78f393ef57` |
| `DualCut.lean` | `a530e0d8b8c7fcb81b8fa8af2991b6677247731a22b9469a3821a38563630b57` |
| `research/reviews/lectura_momento/control.py` | `d3f83527c3aa1a26cf9e64ad3807e86763dd64061aba038df21a8ee249f3c682` |
| `Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean` | `aa14f233b0b83a55314925b119fd1cd2824a055cf1ebab8ec7f23fab96305f45` |
| `Mathlib/Algebra/Order/Ring/Unbundled/Basic.lean` | `64364d3561b3e31556e86260b971adc66a7a371cc418d1c14c74a6a48771fb14` |
