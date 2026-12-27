"""Local public-file checks. No network, commits, scheduling, theorem changes or publication."""
import argparse
import csv
import json
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from find_overlap import CATALOGUE, digest, local, require, validate


def files():
    for path in sorted(ROOT.iterdir()):
        if path.name.startswith(".") and path.name != ".gitignore":
            continue
        if path.is_file() and (path.name in {".gitignore", "lean-toolchain", "lakefile.toml",
                                             "lake-manifest.json", "LICENSE-FormalConjectures.txt",
                                             "verificar.sh", "experiment.py", "auditar.py", "Erdos688.ipynb"}
                              or path.suffix in {".lean", ".md"}):
            yield path
        elif path.name in {"docs", "scripts", "research", "concentracion", "tools"}:
            for file in sorted(path.rglob("*")):
                if any(part.startswith(".") or part == "__pycache__" for part in file.relative_to(ROOT).parts):
                    continue
                if file.is_file() and (file.name == "LICENSE" or file.suffix in {
                        ".md", ".lean", ".txt", ".json", ".jsonl", ".tsv", ".cpp", ".py", ".sh",
                        ".zip", ".sha256", ".xz", ".out", ".log"}):
                    yield file


def check_map():
    with (ROOT / "research/maps/688_map.tsv").open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    index = {x["id"]: x for x in rows}
    require(len(rows) == len(index), "Mapa con identificadores repetidos")
    seen = set()

    def visit(name, chain):
        if name in seen:
            return
        require(name not in chain and name in index, f"Dependencia inválida {chain} {name}")
        row = index[name]
        for dep in re.split(r"[\s,;]+", row["depends_on"]):
            if dep not in {"-", ""}:
                visit(dep, chain + [name])
        seen.add(name)

    for name in index:
        visit(name, [])
    return len(index)


def check(full=False):
    data = json.loads(CATALOGUE.read_text())
    validate(data)
    paths = set(files())
    require(f"**Versión {data['state_version']} ·" in (ROOT / "docs/STATE.md").read_text(),
            "Versiones del estado incompatibles")
    require(data["priority_log"][-1]["revision"] == data["priority_revision"], "Prioridad sin motivo")
    for c in data["cards"]:
        for name in list(c["sources"]) + c["existing_checks"]:
            require(local(name) in paths, f"Antecedente fuera de la entrega {name}")
    for h in data["handoffs"]:
        for name in h["evidence"]:
            require(local(name) in paths, f"Relevo fuera de la entrega {name}")
    for p in sorted(paths):
        name = str(p.relative_to(ROOT))
        require(not p.is_symlink() and p.stat().st_size and p.resolve().is_relative_to(ROOT), name)
        require(not re.search(r"(?i)(^|/)(kanvas|orca|\.env|\.credentials|auth\.json|\.ssh)([./]|$)", name),
                f"Fichero ajeno a la entrega {name}")
        if p.suffix in {".xz", ".zip"}:
            if p.suffix == ".zip":
                require(name.startswith("research/reviews/") and p.name == "congelado.zip", name)
                with ZipFile(p) as z:
                    require(all(not s.startswith(("/", ".")) and ".." not in Path(s).parts
                                for s in z.namelist()), name)
            continue
        content = p.read_text()
        # El bloque anterior a # puede extenderse hasta el inicio de su palabra.
        # Probar solo ese inicio evita el coste cuadrático en literales largos.
        require(not re.search(r"sk-[\w-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY|[?&](?:code|token)=[\w-]{20,}|(?<![\w-])[\w-]{40,}#[\w-]{32,}", content), f"Revisar contenido privado en {name}")
        if p.suffix == ".md":
            for dest in re.findall(r"\]\(([^\s)]+)\)", content):
                target = dest.split("#")[0]
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                resolved = (p.parent / unquote(target)).resolve()
                require(resolved in paths or (resolved.is_dir() and resolved.is_relative_to(ROOT)),
                        f"Enlace interno roto en {name} a {dest}")
    count = check_map()
    modules = [p for p in paths if p.suffix == ".lean" and "tools" not in p.relative_to(ROOT).parts]
    if full:
        audit = (ROOT / "AUDITORIA.md").read_text()
        require(all(digest(f.read_bytes()) in audit for f in modules), "Auditoría matemática desactualizada")
        lake = tomllib.loads((ROOT / "lakefile.toml").read_text())
        required = {lib["name"] for lib in lake["lean_lib"]}
        present = {".".join(p.relative_to(ROOT).with_suffix("").parts) for p in modules}
        require(required == present, f"Fuentes de Lake divergentes {required ^ present}")
    print(f"{len(paths)} archivos, {len(modules)} módulos, {count} lemas y objetivos, "
          f"{len(data['cards'])} investigaciones y {len(data['claims'])} reservas. Control local OK.")
    return paths


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--full", action="store_true", help="Exigir coincidencia con el índice de la auditoría")
    try:
        check(cli.parse_args().full)
    except (OSError, KeyError, ValueError, TypeError) as error:
        raise SystemExit(str(error))
