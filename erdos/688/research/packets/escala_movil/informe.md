# B-251 · Transferencia sin cambiar la potencia

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva 0f99eddc4feaa1366afe77f415be13d0b1a1f433, copia c6c8461c1afb22c7da480e2f1c4d6198c59f7f03 en r20/escala_movil. Versiones 78/11/135.

## 1. Objetivo y dos hipótesis

Escribo $g(d,a)$ para el número de sitios de $[1,n]$ que la elección de una clase $a_p$ por primo de $(n^d,n]$ deja libres. Sea $E$ el supremo de los cortes enteros factibles y $F$ el de los cortes fraccionarios. Usamos cero si el conjunto correspondiente es vacío.

El objetivo es transferir información de $g(F,a)$ a $F-E$ sin cambiar la potencia de $n$. El [certificado elemental de B-236](../../../GapFinite.lean) sustituye los primos por todos los enteros al calcular el coste de un desplazamiento. Eso puede gastar un factor $\log n$. Aquí se utiliza una [hipótesis de coste](../../../PassWindow.lean) precisa, independiente del valor de $F$.

* En el tamaño $n$, **Cost** pide que, para todo $d\le1$ y $v>0$ con $n>1$, $\log n\ge40$, $v\log n\le1/8$ y $n^{1/5}\le n^d v\log n$, y toda asignación $a$,
$$
 g(d,a)\le g(d-v,a)+640nv .
$$
* Dada una escala $V$ tal que $n^{-3/20}\le V$ y $12V\log n\le1$, se pide $g(d,a)>1000nV$ para toda elección $a$ en el corte de partida.

Son dos hipótesis distintas. Esta ficha demuestra la implicación. No da por probada la criba de B-250 ni sustituye la estimación de [B-248](../franja_movil/informe.md) por una ley de potencias sin haber acotado $P$.

## 2. Prueba de la transferencia

Supónganse $n>1$, $\log n\ge40$ y $9/25\le d\le1$. Se usa $v=3V/2$, de modo que $d-v>0$ y $v\log n\le1/8$. Además,
$$
 n^d v\log n\ge n^{d-3/20}\ge n^{1/5}.
$$
Así Cost da $g(d-3V/2,a)>40nV$, ya que $640\cdot3/2=960$. La elección $a$ es una función sobre todos los naturales. Por eso se puede mantener al comparar los cortes. Cada elección en el intervalo mayor de primos se restringe a una del intervalo inicial.

La [transferencia finita](../../../PassStep.lean) aplica la monotonía de los huecos a todos los cortes $c\ge d-3V/2$. El [criterio de supremo](../../../GapFinite.lean) da $E\le d-3V/2$, de donde $V<d-E$. Para $d=F$ las condiciones sobre el corte se cumplen simultáneamente para todo $n$ suficientemente grande por [GapRange](../../../GapRange.lean). La escala $V$ se cuantifica después de $n$.

**Falsación.** Si solo se baja $V$, la imposibilidad de cubrir en $d-V$ es compatible con $E=d-V$. De hecho, en cada extremo positivo de un conjunto de cortes factibles se pierde la clase del primo que salta al alcanzar el extremo. La reserva de $V/2$ evita esa inferencia. La demostración no supone $E>0$.

## 3. Especialización y límites

Para $A>0$ y $0<\rho<3/20$ fijos, $V=A n^{-\rho}$ satisface las dos condiciones de escala eventualmente. Basta $n^{\rho-3/20}\to0$ y $\log n/n^\rho\to0$. El [teorema sobre la potencia](../../../PassScale.lean) da, bajo Cost eventual y la segunda hipótesis en $d=F$ eventual,
$$
 F-E>A n^{-\rho},\qquad
 \forall c\ge F-\tfrac32 A n^{-\rho},\quad
 \forall a,\quad g(c,a)>40 A n^{1-\rho}.
$$
Aquí cabe $\rho=3/e-1$. El [último módulo](../../../PassRange.lean) permite expresar la diferencia usando solo exponentes estrictamente positivos. En $F-V\le c<F$ se tiene $c>0$, existe cobertura fraccionaria, no existe cobertura entera y hay un conjunto de sitios perdidos con las desigualdades expandidas para cada primo del problema.

**Controles y relevo.** Dos pasadas con Lean 4.36.0 y avisos como errores, la segunda en el orden PassWindow, PassStep, PassScale y PassRange. Los siete teoremas públicos usaron únicamente propext, Classical.choice y Quot.sound. Pasaron git diff --check y python3 tools/check_public.py. Las huellas están en el relevo. Se necesita revisión independiente y reproducción global. El siguiente paso es demostrar Cost con la criba y probar la hipótesis de huecos con $A=10^{-20}$ usando B-248 y la estimación móvil de B-249.
