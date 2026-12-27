set -eu
[ -f "sources/$1.pdf" ] || curl -fsSL "https://arxiv.org/pdf/$1" -o "sources/$1.pdf"
pdftotext -layout "sources/$1.pdf" "sources/$1.txt"
