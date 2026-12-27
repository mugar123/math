# B-165 · Lectura independiente de las familias anidadas

La [firma final](../../../ElevenSets.lean#L101) coincide con el [informe de autor](../../packets/onceformal/informe.md). Para un entero $K$ fijado de antemano y $n$ suficientemente grande en función de $K$, se permiten $n/50000$ huecos en la asignación original, con primos $n^{9/25}<p\le n$. Se elige luego el conjunto excluido, de tamaño a lo sumo $K\sqrt n$. Los grupos se forman solo con primos hasta $n^{16/25}$. Hay al menos $n/1500$ grupos distintos con cuatro primos hasta $n^{89/200}$, dentro de una familia de al menos $n/1200$ grupos con cuatro hasta $n^{227/500}$. En ambos casos los cuatro tienen producto $\le n$ con cualquier otro del grupo, incluso con ellos mismos. La posición común a los once queda fuera del conjunto excluido.

El recuento no exige un corte único que separe los cuatro de los otros siete. El número de posiciones diferentes tiene su propia cota, superior a $K\sqrt n$ para cada $K$ fijo. El tipo no afirma que exista una asignación con tan pocos huecos, ni que sea imposible, ni da una mejora de la cota universal.

## Lectura y reservas

1. La [primera lectura](lectura.md) recibió solamente las [definiciones y una firma](tipos.txt) de la referencia `103d0f4121a15e2952683581f1404d0e26ab693b`, versiones 18/5/27. El SHA-256 del recorte es `222b18bae4fa11e66b28263e09af27d8a5314841f35155f5f549d22e7313ca57`. Se archivó la lectura antes de proporcionar el informe y las pruebas. Donde su introducción dice cuatro definiciones se deben contar seis, incluidas las presentes en los grupos hits y total.
2. La [revisión matemática](revision.md) recibió los ocho módulos nuevos con las pruebas, las [premisas](premisas.txt) y el informe de autor, junto con la guía y la primera lectura. Reconstruyó los pasos combinatorios, la suma con pérdida y las desigualdades enteras. Identificó las firmas auxiliares y comprobaciones numéricas que faltaban en el material de revisión.
3. En el [dictamen complementario](cierre.md) se cotejan las [firmas adicionales](suplemento.txt), las [39 salidas de axiomas](axiomas.txt) y los [intervalos de las sumas racionales](margenes.txt) con el [programa que las comprueba](anexo.py). El dictamen final es favorable. Los márgenes permiten subir el numerador de capacidad en 6553 y 2809 unidades respectivamente, manteniendo el denominador $10^9$ y los demás datos fijos. Se corrige así la apreciación sobre la sensibilidad del certificado. No se ha modificado la cota de capacidad.

La revisión leyó el material. La compilación, la comprobación de mathlib y los controles por fracciones corresponden al orquestador. Una precisión sobre el §2 del dictamen complementario es necesaria. En Lean 4.36 la recolección de axiomas es **transitiva**. Si un teorema usa una prueba que depende de `sorryAx`, esa dependencia sí se refleja en la consulta del teorema. Véase [CollectAxioms.lean](https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Util/CollectAxioms.lean). La lista de un teorema no verifica por sí sola el resto de las declaraciones que no intervienen en él. La [auditoría](../../../AUDITORIA.md) comprueba además cada teorema público local por nombre, incluidos los lemas importados señalados por el revisor. El cotejo de las firmas de Finset se realiza en el proyecto con el archivo de mathlib de la versión fijada, cuyo hash está en el suplemento. En una copia sin dependencias solo se comprueba su transcripción.

Las tres consultas solicitaron `claude-opus-5-6` en Claude Code, sin herramientas ni persistencia de sesión. El informe de uso de la herramienta incluye también `claude-opus-5-5` y `claude-opus-5`. Esto no identifica un único modelo para toda la revisión. Los tres archivos del revisor se conservan literalmente, incluidas sus precisiones y reservas.

## Reproducción

Los controles de fuentes, salida y aritmética se ejecutan desde la raíz. La compilación de todas las premisas se hace además con `bash verificar.sh` y el replay con `bash research/lean/compuerta.sh --serial`.

~~~sh
d=research/statement_checks/lectura21
python3 -B "$d/extraer.py"
python3 -B "$d/anexo.py"
sha256sum --check "$d/revision.sha256"
sha256sum --check "$d/reservas.sha256"
~~~
