# Ronda 15 · Clases arbitrarias y segundo término

El [objetivo II](../statement_checks/parte-II.md), los [antecedentes comprobados](../prior_work/revision-0424.md) y el [mapa](../maps/688_map.md) siguen siendo los mismos. El [control de la potencia](control-0425.md) dio un contraste entre las asignaciones reales y una construcción abstracta, sin mejorar el exponente general. Suspendemos las variantes de sus paseos locales.

La [relajación por pesos de posición](../../concentracion/ronda5/capacidad_geometrica.md) es insuficiente para reducir $1/e$ por una constante. En esta ronda el objetivo es diferente. Con $L=\log n$ y $c_n=1/e+\xi/L$, al cubrir $[1,n]$ por una clase de cada primo en $(n^{c_n},n]$ se necesita $e\xi\le C+o(1)$ con $0{,}14303<C<0{,}149654$ según el argumento escrito. El límite superior para el coeficiente $\xi$ es uno de los pocos resultados cuantitativos para clases completamente arbitrarias de este proyecto. Cuantificamos qué se puede mejorar **en esta escala** y qué requeriría distinguir la asignación entera de la fraccionaria. El proyecto no da por demostradas para todas las búsquedas las notas de la ronda 5. Se comprobarán los pasos utilizados en cada afirmación.

* B-106 busca disminuir el certificado superior de $C$ mediante integración exacta, control de la cola y optimización de las formas del peso. Se busca una prueba que dependa solo del teorema de los primos para el paso al problema original.
* B-107 busca mejorar el reparto primal en el modelo continuo y obtener un certificado positivo, con traspaso al problema fraccionario discreto.
* B-108 y B-109 buscan restricciones adicionales para asignaciones enteras. El primer encargo trabaja con la holgura geométrica de las progresiones y el segundo con el conjunto que queda libre después de fijar las clases más bajas, antes de asignar las más altas.

Un intento inicial de hasta 50 minutos para cada autor remoto. La segunda ronda de una misma premisa sólo se justifica ante una diferencia matemática. Los certificados de búsqueda numérica deben comprobarse por separado, con aritmética exacta o intervalos garantizados. No se computará el tamaño de las tablas como avance en I o II.

