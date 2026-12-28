# B-367 · Qué exigiría el corte crítico a las tuplas admisibles

**28 de diciembre de 2026. Prueba escrita con revisión independiente.** El [informe](informe.md) y el [dictamen](../../reviews/lectura_tuplas367/informe.md) cubren §§1–8 y (1)–(16) del autor. El anexo de la revisión no forma parte del resultado aceptado. El [control de autor](verificar.py) y el [control independiente](../../reviews/lectura_tuplas367/control.py) usan certificados racionales distintos para los márgenes de los cortes.

Sea $E=\limsup_n\varepsilon_n$, y sea $B^*(M)$ el mayor cardinal de una tupla en $[1,M]$ que omite una clase de restos para cada primo. Escribamos $C=\limsup_M B^*(M)\log M/M$. Si $A(k)$ es el diámetro mínimo para $k$ enteros admisibles, $\liminf_k A(k)/(k\log k)=1/C$.

* $E=1/e$ implica $C>1.16125$, luego $A(k)<0.8612\,k\log k$ para infinitos $k$. Además, la cota $0.869\,k\log k$ se cumpliría en intervalos completos de tamaños cuya densidad superior es uno y cuya densidad logarítmica superior es al menos $3/100$. En §8 hay tres variantes para otras densidades.
* Si se probase $C\le1.009$, se tendría $E\le0.35998$. La igualdad $C=1$ del [problema 1204](https://www.erdosproblems.com/1204) implicaría $E\le0.35895$.
* Para cualquier $0<t\le0.18$, $E=1/e$ obligaría al límite inferior del mínimo de $\log N(T)/(M\log M)$ entre conjuntos de tamaño $\lfloor tM\rfloor$ a ser estrictamente menor que $0.43058\,t^2$. Basta contradecirlo para un solo $t$.

En la primera reducción se traslada la parte libre del intervalo y se seleccionan enteros formados por un primo grande y un cofactor liso. En la del divisor fijo hace falta conseguir dos estimaciones **con el mismo traslado**. El ejemplo de $M=13$ del dictamen explica por qué tomar las medias por separado sería insuficiente. La desigualdad (12) soluciona ese paso.

Queda por demostrar una de las premisas suficientes. La prueba no da una mejora incondicional del #688 ni resuelve el #1204. El siguiente paso consiste en mantener un único intervalo para todos los cocientes y comprobar qué situaciones excluye esta condición.
