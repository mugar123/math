# Comprobación local de los tres argumentos

Los cálculos son sondeos exactos sobre los objetos enumerados en [verificar.py](verificar.py), sin búsqueda asintótica ni certificación de un dominio exhaustivo. La salida completa está en [resultados.jsonl](resultados.jsonl) y los controles en [controles.log](controles.log). La revisión independiente y la parte asintótica no se sustituyen con estos controles.

* Se verifican <!-- const:muestras -->11<!-- /const --> perfiles concretos de tres o cuatro primos, con centros en cero y uno, cerca del borde y desplazamientos distintos. El potencial cúbico usa una palabra cíclica de parejas. El logarítmico usa bloques iguales con frecuencias redondeadas a la distribución de muestreo, representados por sus multiplicidades exactas. Se comprueban las puntuaciones por fila, las desigualdades variacionales y la transferencia en esos datos. Los iterados y las decisiones son racionales. Solo se imprimen decimales para orientación.
* En $n=70$, para $(3,5,7)$ y residuos $(0,4,4)$, el decodificador logarítmico hace <!-- const:pasos70 -->68<!-- /const --> actualizaciones y selecciona $(1,3,2)$. El coste W pasa de <!-- const:entrada70 -->9<!-- /const --> a <!-- const:salida70 -->8<!-- /const -->. El caso se eligió para activar la rama que cambia el perfil. No se afirma optimalidad.
* Se prueban <!-- const:ventanas -->20<!-- /const --> casos de la transferencia de ventanas, con $n=610,700,800,1000,120000$. Para cada tamaño se ensayan cuatro configuraciones y se comparan las progresiones explícitas por CRT con la definición directa. Se prueban los máximos, la cuenta de puntos malos, la cota recíproca global y la local para $X$ y dos subconjuntos alternos. Los bloques pequeños no pretenden realizar exactamente los exponentes asintóticos. Para $5,7,11$ y centro uno se comprueba por separado la unicidad en 384 y 385 y la segunda aparición en 386.
* Hay tres controles de dirección. Para $n=700$ se triplica el minorante de máximos. Para $n=150$ se reduce a uno la cota superior cúbica y se sube a una décima el minorante logarítmico. Cada mutación usa las funciones de verificación reales y debe producir código 10 y un registro de violación. La restricción original para el mismo objeto debe dar código cero y CONTROL_OK.

Repetición desde esta carpeta, con SWARM_TOOLS apuntando al directorio tools del kit.

```sh
python3 verificar.py --self-test
python3 verificar.py > resultados.jsonl
python3 "$SWARM_TOOLS/packet_gate.py" run --script verificar.py --out gate0_receipt.json --timeout 10 --mem 2G
python3 "$SWARM_TOOLS/packet_gate.py" check --packet-dir . --require-constants
```

La opción `--emit` regenera el manifiesto de constantes tras cambiar el script. Repetir `run` reemplaza el recibo, incluidos los metadatos de los regímenes ensayados.
