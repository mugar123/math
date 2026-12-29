"""Check declaration names against an unmodified leanexport JSON Lines export."""
import json
from pathlib import Path
import sys
import re


ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
# Compiler-only helpers in Lean 4.35.0. Their mathematical definitions,
# equations and all proofs stay in both exports.
COMPILER = {
    "JointEntropy.High.laguerre._unsafe_rec",
    "JointEntropy.High.phi._unsafe_rec",
    "JointEntropy.Path.spatial._unsafe_rec",
    "JointEntropy.gm._unsafe_rec",
    "_private.Conjectures.JointEntropy.GaussMoments.0.JointEntropy.rising._unsafe_rec",
}


def require(ok, why):
    if not ok:
        raise SystemExit(why)


def read_export(path):
    names = {0: ""}
    found, axioms, unsupported = set(), set(), set()
    with path.open("rb") as stream:
        for line in stream:
            # Expressions and universe levels never introduce declarations.
            if b'"ie":' in line or b'"il":' in line:
                continue
            obj = json.loads(line)
            if "in" in obj:
                part = obj.get("str", obj.get("num"))
                prefix = names[part["pre"]]
                suffix = str(part["str"] if "str" in part else part["i"])
                names[obj["in"]] = prefix + "." + suffix if prefix else suffix
                continue
            kind, data = next(iter(obj.items()))
            if kind == "inductive":
                for group in data.values():
                    found.update(names[item["name"]] for item in group)
            elif isinstance(data, dict) and "name" in data:
                name = names[data["name"]]
                found.add(name)
                if kind == "axiom":
                    axioms.add(name)
                if data.get("safety") in {"partial", "unsafe"}:
                    unsupported.add(name)
    return found, axioms, unsupported


def check_map(rows):
    """Require every short name in the published map to resolve in its linked file."""
    source = Path(__file__).with_name("formalization.md").read_text()
    count, refs = 0, []
    for line in source.splitlines():
        if not line.startswith("| ") or "/JointEntropy/" not in line:
            continue
        count += 1
        for group in line.split("|")[2].split(" · "):
            match = re.search(r"JointEntropy/(\w+)\.lean\)", group)
            require(match, f"Bad theorem link {group}")
            module = "Conjectures.JointEntropy." + match[1]
            names = re.findall(r"\x60([^\x60]+)\x60", group)
            require(names, f"No declaration in {group}")
            for name in names:
                found = [r[2] for r in rows if r[1] == module and r[2].endswith("." + name)]
                require(len(found) == 1, f"Expected one match for {module}, {name}, got {found}")
                refs.append(found[0])
    require(count and refs, "Empty proof map")
    print(count, "claim rows,", len(refs), "references,", len(set(refs)), "distinct names")


def verify(output, project):
    rows = [s.split("\t") for s in (output / "audit.log").read_text().splitlines()
            if s.startswith("DECL\t")]
    sources = {"Conjectures.JointEntropy." + p.stem for p in project.glob("*.lean")}
    require({r[1] for r in rows} == sources, "Source and audit modules differ")
    check_map(rows)
    roots = {row[2] for row in rows}
    require(len(roots) == len(rows) > 0, "Empty or ambiguous root list")
    printable = set((output / "pub").read_text().splitlines())
    lines = (output / "print.log").read_text().splitlines()
    printed = {s.split("'")[1] for s in lines if s.startswith("'") and "axiom" in s}
    require(printed == printable, "Incomplete #print axioms output")
    print(len(sources), "modules,", len(roots), "declarations,",
          sum(r[3] == "true" for r in rows), "theorems,", len(printed), "explicit axiom prints")
    for folder in [output, output / "nanoda"]:
        full = folder == output
        required = roots if full else roots - COMPILER
        require(required == set((folder / "all").read_text().splitlines()), "Root mismatch")
        names, axioms, unsupported = read_export(folder / "export.ndjson")
        print("Full" if full else "Nanoda", len(names), "names,", len(required - names), "missing")
        require(not required - names, f"Missing roots {sorted(required - names)[:8]}")
        require(axioms == ALLOWED, f"Unexpected axiom set {sorted(axioms)}")
        require(unsupported == (COMPILER if full else set()), "Unexpected compiler helpers")
        if full:
            original = names
        else:
            require(original - COMPILER == names, "Exports differ beyond the compiler helpers")
    print("Axioms", sorted(ALLOWED))
    print("Compiler helpers omitted by Nanoda", sorted(COMPILER))


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
