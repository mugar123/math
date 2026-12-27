# B-146 · Uniformidad que se puede utilizar

26 de diciembre de 2026. La [auditoría independiente](../../reviews/fibraslibres/informe.md) de la [prueba escrita](informe.md) no encontró objeción al descenso cuantitativo, bajo las entradas de [Teräväinen](https://arxiv.org/abs/2610.03707v2) especificadas en su §2. El [expediente](../../reviews/fibraslibres/congelado.zip) fija un manifiesto de huella `df5a9b2f8008489d1026d8ed782a3a97ab2c95c9d4c6374c360601372413b69e`. La revisión incluye dos regresiones sobre las restricciones de la conclusión. El argumento analítico no está formalizado en Lean.

## Resultado de trabajo

Dados $0<\delta<1/2$ y grado y dimensión fijos, hay $\eta>0$ tal que, para módulos distintos $2\le d\le N^{1-\delta}$ sin factores primos $\le N^\delta$, la suma de las discrepancias absolutas máximas por clase frente a una prueba nilpotente común satisface
$$
 \sum_d\max_{a\bmod d}\left|\sum_{\substack{1\le t\le N\\t\equiv a\bmod d}}\Psi(t)
       -\frac1d\sum_{t=1}^N\Psi(t)\right|\ll N^{1-\eta}.
$$
Se permiten nilsecuencias polinómicas acotadas por uno de grado y paso acotados, dimensión acotada y complejidad y norma Lipschitz $\le N^\eta$. La potencia admisible depende de las cotas fijas. Para parámetros variables se usa la condición (1) del artículo de trabajo. Los coeficientes del argumento polinómico pueden variar sin esas restricciones de tamaño. El ascenso desde un peso con masa acotada a una conclusión de Gowers requiere pasar primero a un indicador acotado y controlar el exceso.

## Aplicación

En dos franjas disjuntas de exponentes positivos y fijos con $v_A+v_B<1$ se puede usar un test distinto para cada fila $p\in A$ después de observar todas las clases. Debe ser común a los primos $q\in B$ en esa fila. Una elección por pareja destruye la afirmación. Por ejemplo, el carácter de frecuencia $1/q$ es constante en una clase módulo $q$.

Para $0\le\Psi_p\le1$ y $T\ge2$ se obtiene $TW/2+s_B C+R\ge Ns_As_B-O(N^{1-\eta})$. Se usan el coste total $C$ de las pruebas por fila y la masa de cruces $R$ de grado mayor que $T$ no detectada, con sus multiplicidades. Para concluir que $TW=o(N)$ y $R=o(N)$ obligan a ocupar casi todas las filas en promedio se exige que tanto $s_A$ como $s_B$ estén separadas de cero. Es automático en franjas completas de anchura fija dentro de los márgenes indicados.

El [control independiente](../../reviews/fibraslibres/control.py) reproduce 4725 verificaciones de diferencias, 5775 perfiles, 23 100 cambios de fila y 17 325 presupuestos. No verifica el descenso analítico. El [módulo de Lean](../../../RowMass.lean) deja explícito el error de la prueba. El estado de ese módulo se evalúa por separado.
