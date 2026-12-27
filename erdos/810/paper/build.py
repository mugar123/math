"""Typeset the paper and add the running furniture. Run from any directory."""
from pathlib import Path
from io import BytesIO
from subprocess import run
from os import environ
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter

root = Path(__file__).resolve().parent
cache = root.parent / 'outputs' / 'scratch' / 'tex'
cache.mkdir(parents=True, exist_ok=True)
env = dict(environ, SOURCE_DATE_EPOCH='1798372800', FORCE_SOURCE_DATE='1')
run(['latexmk', '-pdf', '-g', '-interaction=nonstopmode', '-halt-on-error',
     '-outdir='+str(cache), 'rainbow.tex'], cwd=root, env=env, check=True)
reader = PdfReader(cache / 'rainbow.pdf')
writer = PdfWriter(clone_from=reader)
for num, page in enumerate(writer.pages, 1):
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    layer = BytesIO()
    c = canvas.Canvas(layer, pagesize=(w,h), invariant=1)
    accent = HexColor('#153F54')
    soft = HexColor('#A4BBBF')
    x = 31/25.4*72
    c.setFillColor(accent)
    c.setStrokeColor(soft)
    c.setLineWidth(0.35)
    c.setFont('Helvetica', 8.5)
    if num > 1:
        c.drawString(x, h-54, 'Nicolás Muñoz García')
        c.drawRightString(w-x, h-54, 'A local density bound for graphs with rainbow four-cycles')
        c.line(x, h-62, w-x, h-62)
    c.line(x, 62, w-x, 62)
    c.drawString(x, 47, 'Problem 810   /   Research note')
    c.drawRightString(w-x, 47, f'{num}   /   {len(reader.pages)}')
    c.showPage()
    c.save()
    page.merge_page(PdfReader(layer).pages[0])
# pdfTeX hashes the absolute output path in its trailer. Derive a fresh
# identifier from the finished PDF objects so two checkouts can agree.
writer._ID = None
writer.generate_file_identifiers()
writer.write(root / 'rainbow.pdf')
finished = PdfReader(root / 'rainbow.pdf')
assert len(finished.pages)==len(reader.pages)
assert finished.metadata.author == 'Nicolás Muñoz García'
assert sum(len(p.get('/Annots',[])) for p in finished.pages)==sum(len(p.get('/Annots',[])) for p in reader.pages)
print(root / 'rainbow.pdf')
