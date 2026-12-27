set -eu
cd "$(dirname "$0")"
curl -fsSL "https://raw.githubusercontent.com/teorth/erdosproblems/350b210f569a1dfc93ea1ba6a9d1ac02b44eab71/data/problems.yaml" -o problems.yaml
git hash-object problems.yaml
curl -fsSL "https://codeload.github.com/google-deepmind/formal-conjectures/tar.gz/43e3765f4d82ffb28063d87c8baa201f2f010031" -o formal.tgz
tar -xzf formal.tgz --strip-components=2 --wildcards '*/FormalConjectures/ErdosProblems/*'
curl -fsSL "https://erdosproblemaday.com/board" -o board.html
