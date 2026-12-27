"""Conserva las definiciones locales let en el enunciado de simultaneous."""
from pathlib import Path
from argparse import ArgumentParser
import hashlib
import re
from extraer import root, recorte, data, premises

cli = ArgumentParser()
cli.add_argument("--generar", action="store_true")
args = cli.parse_args()
here = Path(__file__).parent
before, _ = recorte(data, "tipos")
if before != (here/"tipos.txt").read_text():
    raise SystemExit("Recorte original alterado")
changed = []
count = 0
for stem, names in data + premises:
    source = (root/(stem+".lean")).read_text()
    for name in names.split():
        match = re.search(r"(?m)^theorem "+name+r"\b", source)
        if not match:
            continue
        count += 1
        block = source[match.start():].split("\n\n")[0]
        # Para este conjunto de archivos los let al inicio de una línea
        # de la declaración son anteriores al delimitador de la prueba.
        mark = next(m for m in re.finditer(r" :=", block)
                    if not block[:m.start()].splitlines()[-1].strip().startswith("let "))
        whole = block[:mark.start()]
        prev = block.split(" :=", 1)[0]
        if whole != prev:
            if before.count(prev+"\n\n") != 1:
                raise SystemExit("Declaración sin identificar")
            changed.append(name)
            before = before.replace(prev+"\n\n", whole+"\n\n")
if changed != ["simultaneous"] or count != 54:
    raise SystemExit((changed, count))
out = here/"tipos_completos.txt"
if args.generar:
    out.write_text(before)
if out.read_text() != before:
    raise SystemExit("El nuevo extracto no coincide")
print(changed, count, hashlib.sha256(out.read_bytes()).hexdigest())
