"""The single local controller reserves distinct scopes and records scoped handoffs."""
import argparse
import fcntl
import json
from pathlib import Path
import random

from find_overlap import (CATALOGUE, DEFAULT_CACHE, ROLES, atomic, cache_path, digest,
                          key, local, normalize, now, require, snapshot, validate)


def split_slot(value):
    task, sep, role = value.partition(":")
    require(task and sep and role in ROLES, "Usar ID:producer o ID:reviewer")
    return task, role


def choose(data, size, assignments, rng=None):
    rng = rng or random.SystemRandom()
    cards = {c["id"]: c for c in data["cards"]}
    require(0 < size <= len(cards) * 2 and len(assignments) <= size, "Tamaño de lote inválido")
    occupied = {(x["key"], x["role"]) for x in data["claims"]}
    done = {(x["key"], x["role"]) for x in data["handoffs"] if x["outcome"] == "completed"}
    blocked = {key(c) for c in cards.values() if c["status"] != "open"}
    picked = []

    def add(card, role):
        k = key(card)
        require((k, role) not in occupied | done, "Mismo encargo ocupado o ya concluido")
        require(card["status"] != "held", "Investigación suspendida")
        if role == "producer":
            require(k not in blocked, "Producción cerrada o en espera")
        picked.append(dict(**card, role=role, key=k))
        occupied.add((k, role))

    for slot in assignments:
        task, role = split_slot(slot)
        require(task in cards, f"Tarea desconocida {task}")
        add(cards[task], role)
    while len(picked) < size:
        pool = {}
        for c in cards.values():
            k = key(c)
            if k not in blocked and all(k != pair[0] for pair in occupied) and (k, "producer") not in done:
                pool.setdefault(k, c)
        require(pool, "Sin investigaciones distintas suficientes. Consultar los relevos.")
        options = list(pool.values())
        add(rng.choices(options, weights=[c["weight"] for c in options], k=1)[0], "producer")
    return picked


def reserve(data, picks, workers, snap):
    require(len(picks) == len(workers), "Hace falta un --worker por encargo")
    used = {normalize(x["worker"]) for x in data["claims"]}
    pending = []
    for c, worker in zip(picks, workers):
        w = normalize(worker)
        require(w and w not in used, "El agente ya tiene un encargo")
        if c["role"] == "reviewer":
            authors = {normalize(c["author"])} | {normalize(h["worker"]) for h in data["handoffs"]
                                                  if h["role"] == "producer" and h["key"] == c["key"]}
            require(w not in authors, "El autor no puede revisar su prueba")
        used.add(w)
        pending.append(dict(id=c["id"], role=c["role"], key=c["key"], worker=worker,
                            assigned=now(), base=snap["base"], head=snap["head"], versions=snap["versions"]))
    data["claims"].extend(pending)
    return pending


def finish(data, slot, worker, outcome, paths, followup):
    task, role = split_slot(slot)
    claim = next((x for x in data["claims"] if (task, role, worker) ==
                  (x["id"], x["role"], x["worker"])), None)
    require(claim is not None, "No hay reserva de ese agente para ese encargo")
    require(outcome and paths and followup and followup.strip(), "Faltan resultado, evidencia o relevo")
    evidence = {p: digest(local(p).read_bytes()) for p in paths}
    record = dict(**claim, finished=now(), outcome=outcome, evidence=evidence, next=followup)
    data["claims"].remove(claim)
    data["handoffs"].append(record)
    if role == "producer" and outcome != "interrupted":
        for c in data["cards"]:
            if key(c) == claim["key"]:
                c["status"] = outcome
        data["catalogue_revision"] += 1
    return record


def fresh(snap, cache):
    require(all(cache.get(k) == v for k, v in snap.items() if k != "checked_at"),
            "Base, fuentes o relevos cambiados. Revisar y actualizar find_overlap.py --refresh")


def run(args):
    data = json.loads(CATALOGUE.read_text())
    snap = snapshot(data)
    if args.finish:
        require(not args.claim and not args.assign and not args.task and len(args.worker) == 1, "Cierre ambiguo")
        result = finish(data, args.finish, args.worker[0], args.outcome, args.evidence, args.next)
    else:
        cache = cache_path(args.coordination_cache)
        require(cache.is_file(), "Primero ejecutar find_overlap.py --refresh")
        fresh(snap, json.loads(cache.read_text()))
        require(not args.role or args.task, "Indicar --task al usar --role")
        require(not args.task or not args.assign, "Usar --task o --assign")
        require(not args.worker or args.claim, "Para reservar, indicar --claim")
        slots = [args.task + ":" + (args.role or "producer")] if args.task else args.assign
        picks = choose(data, args.batch if args.batch is not None else max(1, len(slots)), slots)
        result = dict(versions=snap["versions"], base=snap["base"], head=snap["head"],
                      picks=picks, claims=reserve(data, picks, args.worker, snap) if args.claim else [])
    if args.finish or args.claim:
        validate(data)
        atomic(CATALOGUE, data)
    if args.json or args.finish:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for c in result["picks"]:
            print(c["id"], c["role"], c["status"], c["question"], "\n ", c["first"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coordination-cache", type=Path, default=DEFAULT_CACHE)
    parser.add_argument("--batch", "--count", type=int)
    parser.add_argument("--assign", action="append", default=[])
    parser.add_argument("--task")
    parser.add_argument("--role", choices=ROLES)
    parser.add_argument("--claim", action="store_true")
    parser.add_argument("--worker", action="append", default=[])
    parser.add_argument("--finish")
    parser.add_argument("--outcome", choices=("completed", "held", "interrupted"))
    parser.add_argument("--next")
    parser.add_argument("--evidence", action="append")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    with open(__file__, "rb") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        run(args)


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, TypeError) as error:
        raise SystemExit(str(error))
