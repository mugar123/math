# Qué está comprobado en las dos referencias del 27 de diciembre

Consulta del 27 de diciembre de 2026 UTC. La [ficha de Erdős Problem a Day](https://erdosproblemaday.com/problem/688) muestra un informe y seis contribuciones con dictamen favorable. Se leyeron los enunciados y evaluaciones. El estatus VERIFIED se refiere a lo que el sitio declaró haber revisado, no a una aceptación general ni a una reproducción nuestra. La última entrada aún no figuraba en la [consulta del 25](688.md).

La [base de teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml#L13053-L13066) distingue el estado abierto, la formalización del enunciado y la existencia de una demostración formal. El blob de la tabla consultada es `d30e3fbd26fd73b277051ca775d3b82ddfc3a26e`. Las partes I y II llevan la categoría de investigación abierta en [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean), blob `8e29f36babcf21536829a9814939d22c433f39fe`. La variante que sí aparece resuelta es la cota inferior de Erdős. El enlace a un registro no resuelve las dos preguntas principales.

## Lectura de las siete entradas

Aquí $L(n)$ es el máximo primo $q$ para el que se puede cubrir $[1,n]$ con una clase por cada primo $q\le p\le n$. Cuando existe, $\varepsilon_n=\log L(n)/\log n$ como supremo. Un testigo con corte $q$ prueba $L(n)\ge q$. Para la igualdad hace falta excluir el siguiente primo.

| Fuente | Afirmación comprobada por el sitio |
|---|---|
| [Informe de julio](https://erdosproblemaday.com/report/688) | La condición de Jacobsthal para un cociente de primoriales equivale a cubrir. Por capacidad se tiene $\limsup\varepsilon_n\le 1/e$. La tabla alcanza $11\le n\le70$. |
| [backlands420](https://erdosproblemaday.com/submission/e2ytdw) | $L(n)=3$ para $71\le n\le162$. |
| [Fernando Moreno Ruiz](https://erdosproblemaday.com/submission/vjsrpz) | Valores exactos para $11\le n\le179$, con $L(n)=3$ desde $67$ hasta $179$. |
| [David Balsa](https://erdosproblemaday.com/submission/5g2wo9) | $L(n)=3$ para $180\le n\le229$ y $L(251)=5$. Árboles con testigos enteros de no cobertura. |
| [Juan Beltran](https://erdosproblemaday.com/submission/33p8j8) | $L(n)=3$ entre $230$ y $238$, $L(n)=5$ entre $239$ y $300$. Aplica la monotonía dentro de los huecos entre primos. |
| [Nicolas Fernando Martini](https://erdosproblemaday.com/submission/dxv5z2) | $L(n)=5$ de $241$ a $247$, $L(n)\le5$ de $248$ a $251$, $L(n)=3$ de $230$ a $232$ y testigos de corte 7 en 24 enteros de 2477 a 3200. Estos últimos no cubren necesariamente todo el intervalo de tamaños. |
| [Iban Ameztoy](https://erdosproblemaday.com/submission/0wue9a) | $L(887)\ge7$ y $L(2477)\ge11$. La revisión se publicó el 27. Según el dictamen el sitio comprobó los residuos y los teoremas de Lean. Los datos y las fuentes de esa entrada son privados. No se afirma ni optimalidad ni minimalidad. |

## Ensayo que se desprende de las fuentes

1. Si $b$ y $b'$ son primos consecutivos, en $b\le n<b'$ la lista de primos es constante. Un testigo al final del tramo se restringe a todos los tamaños anteriores del tramo. La imposibilidad al principio vale para todos los posteriores del tramo. Si hace falta se parte el tramo.
2. En un nodo con sitios libres $U$ y primos restantes $R$, una lista de pesos enteros $w_x\ge0$ que cumpla
   $$
   \sum_{p\in R}\max_{a\bmod p}\sum_{x\in U,\ x\equiv a\bmod p} w_x < \sum_{x\in U}w_x
   $$
   imposibilita cubrir $U$. Si se cubriese, cada peso se contaría al menos una vez a la izquierda. Se puede ramificar sobre las clases de un primo y aplicar el criterio en cada hijo. Es la estrategia de Balsa y Beltran. La búsqueda de pesos puede usar aproximaciones, pero el certificado se evalúa en enteros.
3. Para mejorar las cotas inferiores identificadas basta conseguir testigos explícitos con corte 7 antes de 887, o 11 antes de 2477. La falta de un testigo en una búsqueda no prueba nada. Para extender la tabla exacta desde 301 hacen falta las dos direcciones. Una cota superior asintótica exigiría controlar los certificados de manera uniforme en $n$, o un argumento general diferente.

Huellas SHA-256 de los HTML consultados, en el orden de las fuentes anteriores con la ficha general al principio.

~~~text
3f160f9af503240bb3a4585318fb9fcd59539c8235ccf0eafbd8e88f29ff2432  problem/688
d83f8996c71f1d81d587814c4d56aa472367a067d7b89ec48a72d770a5374913  report/688
b8221ac3026300a78d8a0025d70da23dc7b72e09502064b203e5765c12a0ff8f  submission/e2ytdw
6574145d4f482231774eb75f86ab75191866a89d7feaf2f8d428c30447c49288  submission/vjsrpz
5b7a5b6640b4328a7cd74dda4087778f299b070e8d02ffc7ae1f6ad02e2b2f5a  submission/5g2wo9
8bf2edc222986f90aeee55656ffd19393875963e3714c8549432f8d9d9775952  submission/33p8j8
a0515924ed6531f9c3fbce7f3b5c0de29b9ef80db5523368670b7e1e66392753  submission/dxv5z2
7fa63bc6d68866d9befa72bc97049347911e1e540cdc1fa2e8c301650e658667  submission/0wue9a
~~~
