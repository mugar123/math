"""Inspect local handoffs and pin the exact inputs used for a 688 assignment."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "docs/research/priority-state.json"
VERSIONS = ("state_version", "priority_revision", "catalogue_revision")
ROLES = ("producer", "reviewer")
STATUSES = ("open", "held", "completed")
DEFAULT_CACHE = (Path(tempfile.gettempdir()) /
                 f"erdos688-{os.getuid()}-{hashlib.sha256(str(ROOT).encode()).hexdigest()[:12]}" /
                 "overlap.json")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def stable(data):
    return digest(json.dumps(data, sort_keys=True, ensure_ascii=False).encode())


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def local(path, root=ROOT):
    relative = Path(path)
    require(not relative.is_absolute() and ".." not in relative.parts, "Ruta no local")
    file = root / relative
    require(file.is_file() and not file.is_symlink() and file.resolve().is_relative_to(root),
            f"Falta el fichero local {relative}")
    return file


def atomic(path, value):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    content = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, path)


def revision(ref):
    if not (ROOT / ".git").exists():
        return None
    proc = subprocess.run(["git", "rev-parse", "--verify", ref], cwd=ROOT, capture_output=True, text=True)
    require(proc.returncode == 0, f"Referencia Git no disponible {ref}")
    return proc.stdout.strip()


def normalize(value):
    return " ".join(value.casefold().split())


def key(card):
    return stable([sorted(card["sources"].values()), normalize(card["domain"]), normalize(card["question"])])


def validate(data, root=ROOT):
    for name in VERSIONS:
        require(type(data[name]) is int and data[name] >= 1, name)
    cards = data["cards"]
    require(len(cards) == len({c["id"] for c in cards}), "Identificador repetido")
    keys = {c["id"]: key(c) for c in cards}
    for c in cards:
        require(all(c[x].strip() for x in ("id", "domain", "question", "effect", "first",
                                           "falsification", "stop", "author", "family")), c["id"])
        require(c["status"] in STATUSES and type(c["weight"]) is int and c["weight"] > 0, c["id"])
        require(bool(c["sources"]), "Fuentes vacías")
        for path, sha in c["sources"].items():
            require(digest(local(path, root).read_bytes()) == sha, f"Reevaluar la fuente de {c['id']} en {path}")
        for path in c["existing_checks"]:
            local(path, root)
    active = set()
    for claim in data["claims"]:
        role = claim["role"]
        k = keys[claim["id"]]
        require(role in ROLES and claim["key"] == k, "Cambió la asignación en curso")
        require((k, role) not in active, "Reserva duplicada")
        active.add((k, role))
    for handoff in data["handoffs"]:
        require(handoff["id"] in keys and handoff["role"] in ROLES, "Relevo desconocido")
        for path, sha in handoff["evidence"].items():
            require(digest(local(path, root).read_bytes()) == sha, f"Cambió el relevo {path}")
    return keys


def snapshot(data):
    keys = validate(data)
    return dict(checked_at=now(), coverage="solo proyecto local, verificar también informes en prosa",
                base=revision("main"), head=revision("HEAD"), catalogue=stable(data),
                versions={x: data[x] for x in VERSIONS}, investigations=keys,
                claims=data["claims"], handoffs=data["handoffs"])


def overlaps(data, task=None):
    if task:
        require(any(c["id"] == task for c in data["cards"]), f"Tarea desconocida {task}")
    result = []
    for c in data["cards"]:
        if task and c["id"] != task:
            continue
        k = key(c)
        result.append(dict(id=c["id"], status=c["status"], question=c["question"], key=k,
                           same_scope=[q["id"] for q in data["cards"] if q["id"] != c["id"] and key(q) == k],
                           related=[q["id"] for q in data["cards"] if q["id"] != c["id"] and
                                    (q["family"] == c["family"] or
                                     set(q["sources"].values()) & set(c["sources"].values()))],
                           claims=[q for q in data["claims"] if q["key"] == k],
                           handoffs=[q for q in data["handoffs"] if q["key"] == k],
                           existing_checks=c["existing_checks"] or "desconocidos"))
    return result


def cache_path(path):
    resolved = path.expanduser().resolve()
    require(not resolved.is_relative_to(ROOT), "La caché debe quedar fuera del repositorio")
    return resolved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--cache", type=Path, default=DEFAULT_CACHE)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data = json.loads(CATALOGUE.read_text())
    snap = snapshot(data)
    items = overlaps(data, args.task)
    if args.refresh:
        dest = cache_path(args.cache)
        require(not dest.exists() or json.loads(dest.read_text()).get("investigations") is not None,
                "La caché no tiene el formato del proyecto")
        atomic(dest, snap)
    if args.json:
        print(json.dumps({**snap, "items": items}, ensure_ascii=False, indent=2))
    else:
        print(snap["checked_at"], snap["coverage"], snap["head"], snap["versions"])
        for x in items:
            print(x["id"], x["status"], x["question"])
            for name in ["same_scope", "related", "claims", "handoffs", "existing_checks"]:
                if x[name]:
                    print(" ", name, x[name])


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, TypeError) as error:
        raise SystemExit(str(error))
