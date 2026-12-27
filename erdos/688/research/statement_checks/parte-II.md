# Comprobación de la parte II

Se comparó `Erdos688.targetII_iff_littleO` de [RealBridge](../../RealBridge.lean) con [Formal Conjectures, archivo 688](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean). La copia de referencia tiene identificador de contenido Git `8e29f36babcf21536829a9814939d22c433f39fe`. Las dos definiciones coinciden textualmente. La equivalencia se demuestra en el proyecto con el lado derecho de la parte II. No se importa como probado el teorema abierto de la colección.

## Lectura a ciegas

Un agente independiente de Astra 6.3, de la misma familia OpenAI que el orquestador, recibió únicamente definiciones con nombres neutros y el tipo de la equivalencia el 25 de diciembre de 2026. Identificó una función a común a todas las posiciones para cada n y exponente, un primo testigo que puede depender de la posición, un N que solo depende de k y un entero sin cubrir que puede depender de n, k y a. Identificó el lado derecho con la convergencia de εₙ a cero. No se trata de una revisión entre familias.

La distinción entre supremo y máximo importa. Para n>1 la igualdad εₙ=1/k es compatible con no cubrir en 1/k. Para k=1 no hay primos admisibles. En n=0 la condición sobre m es vacía y el conjunto de exponentes no está acotado. En n=1 o n=2 no se cubre. La convención real de Lean da supremo cero en estos casos degenerados. La demostración asintótica trabaja con n suficientemente grande.

La [igualdad exacta en 71](../../Exact71.lean) y la [cobertura en 43](../../Overlap.lean) distinguen el caso no vacío. La hipótesis de cobertura en el corte 9/25 para tamaños no acotados sigue sin conocerse. Las consecuencias que se deducen de ella pueden ser vacuas para todos los tamaños grandes. La equivalencia no resuelve ninguno de sus lados.
