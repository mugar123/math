"""Cross-check all three walks, the Lean inputs and the discovery tables.

Run with Python 3. No solver, generator or third-party dependency is needed.
"""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW = ROOT.parents[1] / 'lean/Conjectures/Samberg/Raw.lean'
CASES = (
    (2, 5, 56, 57, 'binary', 'binaryFive'),
    (4, 3, 116, 117, 'cube', 'sideFour'),
    (2, 5, 56, 57, 'alternate', 'alternate'),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def words(text):
    """One ASCII digit per coordinate for these two small cubes."""
    require(re.fullmatch(r'[0-9\s]+', text, flags=re.ASCII), 'invalid characters')
    return [tuple(map(int, word)) for word in text.split()]


def expand(block, k):
    """Follow the instructions printed above the tables in the paper."""
    result = []
    for r, line in enumerate(block.splitlines()):
        row = words(line)
        require(row and all(len(x) == k and sum(x) == r for x in row), 'bad layer')
        result.append(row[0])
        for left, right in zip(row, row[1:]):
            result.append(tuple(map(min, left, right)))
            result.append(right)
    return result


def inspect(walk, n, k):
    """Quadratic scan of first occurrence indices, independent of layer order."""
    require(walk and walk[0] == (0,) * k, 'missing origin')
    first = []
    for i, x in enumerate(walk):
        require(len(x) == k, f'wrong dimension at {i}')
        require(all(0 <= c < n for c in x), f'out of range at {i}')
        if i:
            # Integer coordinates imply squared distance one iff one axis changed by one.
            require(sum((u - v) ** 2 for u, v in zip(x, walk[i-1])) == 1,
                    f'bad step at {i}')
        if walk.index(x) == i:
            first.append(i)
        else:
            require(i + 1 < len(walk), f'terminal revisit at {i}')
            require(walk.index(walk[i+1]) == i + 1, f'successive revisits at {i}')
    singles = sum(b == a + 1 for a, b in zip(first, first[1:]))
    return len(walk) - 1, len(first), len(walk) - len(first), singles


def controls():
    # The origin may be used again several times if each return leads to a discovery.
    require(inspect(words('000 001 000 010 000 100'), 2, 3) == (5, 4, 2, 1),
            'legal control rejected')
    for text, reason in [('01 00', 'missing origin'), ('00 1', 'wrong dimension'),
                         ('00 01 02', 'out of range'), ('00 11', 'bad step'),
                         ('00 00', 'bad step'), ('00 01 00', 'terminal revisit'),
                         ('00 01 00 01 11', 'successive revisits')]:
        try:
            inspect(words(text), 2, 2)
        except ValueError as exc:
            require(str(exc).startswith(reason), f'unexpected error for {text}')
        else:
            raise ValueError(f'illegal control accepted: {text}')


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def main():
    controls()
    layers = re.findall(r'\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}',
                        read('paper/grid-walk.tex'), re.S)
    require(len(layers) == 2, 'expected two layer tables')
    raw = RAW.read_text(encoding='utf-8')
    viewer = json.loads(read('walk.html').split('const data = ', 1)[1].split(';', 1)[0])
    require(len(viewer) == len(CASES), 'unexpected viewer data')
    seen = set()
    for j, (n, k, prediction, length, name, key) in enumerate(CASES):
        guess = (n > 1) * (2 * n**k - k*n + k//n - (k == 1) - (n == 2 and k == 2))
        require(guess == prediction, 'transcription of conjecture disagrees')
        if k == 3:
            require(2*n**3 - 3*n + 3//n == guess, 'dimension-three conjecture')
        walk = words(read(f'walks/{name}.txt'))
        require(words(viewer[j]) == walk, f'{name} differs from viewer')
        literal = raw.split(f'def {key} : List V :=', 1)[1].split('\n\n', 1)[0]
        require(walk == [(0,) * k] + [tuple(v) for v in json.loads(literal)],
                f'{name} differs from Lean')
        if j < 2:
            require(expand(layers[j], k) == walk, f'{name} differs from paper')
        require(tuple(walk) not in seen, 'duplicate walk')
        seen.add(tuple(walk))
        steps, count, repeats, singles = inspect(walk, n, k)
        require(steps == length == 2*n**k - 2 - k*(n-1) and steps > guess,
                f'{name} length or comparison')
        require(count == n**k and singles == k*(n-1), f'{name} coverage or gaps')
        print(f'{name} ({n}, {k}): {steps} steps > {guess}, {count} distinct, '
              f'{repeats} revisits, {singles} single-step gaps')
    print('PASS')


if __name__ == '__main__':
    main()
