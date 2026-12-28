# Procedimiento de trabajo conservado para reproducir los dictámenes

Estos tres ficheros conservan los bytes de las instrucciones que se leyeron hasta la versión 173. Sirven solo para el cotejo histórico. Las [instrucciones vigentes](../../../AGENTS.md) y el [registro de pares](../../pares/README.md) rigen la investigación actual.

Las listas de huellas anteriores siguen intactas. En las que usaban las tres instrucciones, se coteja la ruta archivada solo cuando coinciden **tanto la ruta como el SHA-256** de aquella versión. Se comprueban las demás entradas en sus rutas originales. Por ejemplo, desde la raíz del proyecto se puede ejecutar

```sh
python3 tools/verificar_historial.py research/reviews/opus_mertens/dictamen.sha256
```

[Instrucciones](AGENTS.txt) · [Guía breve](autoresearch.txt) · [Procedimiento](agent-procedure.txt)
