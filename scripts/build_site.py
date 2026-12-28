"""Render the local catalogue using the upstream Pandoc reader."""
import json
from pathlib import Path
import subprocess
from check_readme_verification import check_counts, parse_results

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/mugar123/math"
STATUS_LABEL_SLUGS = {"✅": "full", "🟡": "partial", "🟢": "partial-computation", "⬜": "written"}
READER = "markdown+gfm_auto_identifiers+autolink_bare_uris+tex_math_single_backslash+tex_math_dollars+task_lists-smart"

def nodes(value):
    """Yield every AST node in document order. A caller may edit the node it holds."""
    stack = [value]
    while stack:
        value = stack.pop()
        if isinstance(value, dict):
            yield value
            value = value.get("c")
        if isinstance(value, list):
            stack.extend(item for item in reversed(value) if isinstance(item, (dict, list)))



def pandoc(arguments, *, text=None):
    return subprocess.check_output(["pandoc", *arguments], input=text, text=True)


def read_markdown(arguments, *, text=None) -> dict:
    return parse_markdown(pandoc(["--from", READER, "--to", "json", *arguments], text=text))


def parse_markdown(data):
    ast = json.loads(data)
    for node in nodes(ast["blocks"]):
        if node.get("t") == "CodeBlock" and node["c"][0][1] == ["math"]:
            tex = node["c"][1]
            node.update(t="Para", c=[{"t": "Math", "c": [{"t": "DisplayMath"}, tex]}])
        elif node.get("t") == "Math" and node["c"][0]["t"] == "InlineMath":
            tex = node["c"][1]
            if tex.startswith("`") and tex.endswith("`"):
                node["c"][1] = tex[1:-1]
    return ast


def main():
    source = (ROOT / 'README.md').read_text()
    entries = parse_results(source)
    check_counts(source, entries)
    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    out = ROOT / '_site'
    out.mkdir(exist_ok=True)
    ast = read_markdown([], text=source)
    for node in nodes(ast['blocks']):
        if node.get("t") == "Link":
            target = node["c"][2]
            if target[0].startswith(("https://", "#")):
                continue
            path = target[0].split('#')[0]
            if not (ROOT / path).exists():
                raise SystemExit(f"Broken catalogue link {path}")
            kind = "tree" if (ROOT / path).is_dir() else "blob"
            target[0] = f"{REPOSITORY}/{kind}/{commit}/{target[0]}"
    html = pandoc(["-f", "json", "-t", "html5", "-s", "--mathml", "-M", "pagetitle=Mathematics"],
                  text=json.dumps(ast))
    (out / 'index.html').write_text(html)
    data = {"repository": REPOSITORY, "commit": commit, "results": [
        {"rank": rank, "slug": slug, "status": STATUS_LABEL_SLUGS[emoji]}
        for rank, slug, emoji in entries]}
    for name in ('catalogue-provenance.json', 'build-manifest.json'):
        (out / name).write_text(json.dumps(data, indent=2) + '\n')
    print(f"Built {out} from {commit} with {len(entries)} ranked results.")


if __name__ == '__main__':
    main()
