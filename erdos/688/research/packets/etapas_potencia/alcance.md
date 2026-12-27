# B-203 · Ahorro en la cantidad de elecciones y error de reparación

26 de diciembre de 2026. Acepto §§1–9 del [informe de autor](informe.md) como prueba escrita. La primera devolución de Opus, conservada [tal como llegó](../../reviews/etapas_potencia/dictamen.md), comienza en mitad del apartado de concentración. La [lectura complementaria](../../reviews/etapas_potencia/complemento.md) revisó desde el inicio los §§1–2 y cotejó la identificación de los huecos en §9 con varios módulos de Lean. Los dos [registros](../../reviews/etapas_potencia/registro.json) de [ejecución](../../reviews/etapas_potencia/registro_complemento.json) consignan Opus 5.6 y otras versiones. La revisión de los programas se hizo localmente.

## Decisión

Para $P$ con $N$ primos en $[n^\kappa,n^{1-\kappa}]$, datos y pesos prescritos, con error $\epsilon s$ a $\epsilon>0$ fijo se alcanza $\log\#=O_{\kappa,\epsilon}((N n^{-\delta}+1)\log n)$ con algún $\delta>0$. Aquí $s=\sum_{p\in P}1/p$. La constante puede ser muy pequeña. En la versión variable, la longitud es la de (15). Si además $pq\le n^{1-\kappa}$ para cada pareja distinta, la pérdida admisible de valor pasa a ser $o(1/\log n)$. Estos enunciados son sobre utilidad aditiva, aun si el mejor valor es pequeño. No son aproximaciones relativas.

## Precisiones de la lectura

1. El control (2) a grado fijo tiene umbral independiente del perfil oculto, la tabla de pesos y los menús, con una cota fija para el grado del polinomio que limita el tamaño de la tabla. Para el grado creciente se usa la nueva justificación del §8.2. La tabla de cada consulta se fija antes de sus monedas. Su coste en bits se prueba para los pesos que usa el algoritmo.
2. En la etapa de (5) se puede recorrer la tabla completa. La bisección del control finito es válida allí porque cada sumando estimado de $x^r$ tiene coeficiente no negativo en la base de factoriales descendentes y el peso disminuye con $\lambda$. En particular es válida para la tabla exacta del control.
3. En §8.1 se usa $1/n\le n^{-\kappa}/(pq)$ para las parejas. Si $N\le1$ basta la elección individual sin muestras. Para el error de una fila la estimación usa los extremos de la banda, y para el de dos filas usa además el tope de su producto.
4. En (18) y (19) $H_n(u)$ es siempre el mínimo con todos los primos de $(n^u,n]$ y ninguna restricción adicional sobre las clases. El umbral es uniforme en las elecciones de la franja alta, para los extremos fijos. No se piden umbrales comunes a todos los cortes racionales.
5. [Few](../../../RepairScale.lean) usa [normFactor](../../../CenterDistribution.lean) igual a $\log n/n$, los [huecos](../../../RepairGreedy.lean) en $[1,n]$ y la [banda](../../../Bands.lean) de extremo inferior abierto. El [teorema sobre la parte II](../../../RepairLimit.lean) se cotejó tanto en la [auditoría desde la fuente](../../../AUDITORIA.md) como en la [reproducción externa](../../lean/370-serial.log) de su lista de axiomas. Ambos dan únicamente elección clásica, cocientes y extensionalidad de proposiciones.

No se controla el mínimo sobre todas las clases altas. El paso a través de la raíz se estudia en [B-206](../precision_alta/informe.md), que no es una premisa de este resultado.
