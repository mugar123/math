"""Reproduce los dos inventarios del 28 de diciembre sin calcular coberturas.

Uso: python3 inventario.py /ruta/al/árbol/erdos/688
La carpeta indicada debe contener una de las dos instantáneas descritas en historial.md.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main(root):
    root = root.resolve()

    def filesafe(name):
        p = (root / name).resolve()
        require(p.is_relative_to(root) and p.is_file(), f'Falta {name}')
        return p

    def records(filename):
        with filesafe(filename).open(encoding="utf-8", newline="") as stream:
            return list(csv.DictReader(stream, delimiter="\t"))

    def read_json(filename):
        return json.loads(filesafe(filename).read_text(encoding="utf-8"))

    log = read_json('docs/research/priority-state.json')
    v = tuple(log[k] for k in ('state_version', 'priority_revision', 'catalogue_revision'))
    require(v in {(178, 16, 367), (179, 16, 368)}, 'Usa una de las dos instantáneas indicadas en historial.md')
    print('Estado, prioridades y catálogo', v)
    archive = read_json('research/historial/entregas.json')['entregas']
    cards, handoffs = log['cards'], log['handoffs']
    attempts = records('research/attempts.tsv')
    entries = records('research/maps/688_map.tsv')
    for records_list in [cards, archive, entries]:
        require(len({t['id'] for t in records_list}) == len(records_list), 'Identificador duplicado')
    rounds = sorted(p.name for p in root.glob('RONDA_*.md'))
    require(rounds == [f'RONDA_{j:02}.md' for j in range(1, 34)], 'Revise las rondas')
    old = {t['id'] for t in archive}
    new = {t['id'] for t in cards}
    numbers = {int(k[2:]) for k in old | new if k.startswith("B-")}
    print('Rondas', len(rounds), 'Archivo', len(old), 'Catálogo', len(new))
    print('Solapamientos', sorted(old & new), 'IDs distintos', len(old | new))
    print('Serie B', len(numbers), 'Sin ficha entre 1 y 378', sorted(set(range(1, 379)) - numbers))
    for label, sequence, field in (
        ('Intentos', attempts, 'outcome'), ('Fichas', cards, 'family'),
        ('Relevos', handoffs, 'outcome'), ('Mapa', entries, 'status')
    ):
        print(label, len(sequence), dict(Counter(x[field] for x in sequence)))
    group = [row for row in cards if 255 <= int(row['id'][2:]) <= 378]
    require(len(group) == 124, 'Revisar la serie B-255 a B-378')
    for field in ('question', 'first', 'falsification', 'effect', 'stop'):
        occ = Counter(x[field] for x in group)
        print('B-255 a B-378', field, 'distintos', len(occ), 'máxima repetición', max(occ.values()))

    hashes = {}
    for family, key in [(cards, 'sources'), (handoffs, 'evidence')]:
        for row in family:
            for name, value in row[key].items():
                require(hashes.setdefault(name, value) == value, 'Huellas distintas ' + name)
    for name, value in hashes.items():
        require(hashlib.sha256(filesafe(name).read_bytes()).hexdigest() == value, 'Revisar ' + name)
    print('Huellas SHA-256 comprobadas', len(hashes))
    refs = set(hashes) | {a['evidence'] for a in attempts} | {m['source'] for m in entries}
    for path in refs:
        filesafe(path)
    print('Rutas distintas', len(refs))
    for section in ('packets', 'reviews'):
        reports = {str(f.relative_to(root)) for f in root.glob('research/' + section + '/*/informe.md')}
        require(reports <= refs, 'Informes sin índice ' + str(sorted(reports - refs)))
        print('Informes en', section, len(reports))
    print('OK. Se contrastaron referencias y huellas, sin auditar argumentos matemáticos.')


if __name__ == '__main__':
    require(len(sys.argv) == 2, 'Indica la raíz de la instantánea del #688')
    main(Path(sys.argv[1]))
