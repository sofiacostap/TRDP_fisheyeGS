from docx import Document
from pathlib import Path
import sys

path = Path(sys.argv[1])
doc = Document(path)
print(f"PARAGRAPHS={len(doc.paragraphs)} TABLES={len(doc.tables)} SECTIONS={len(doc.sections)}")
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if text:
        print(f"P|{i}|{p.style.name}|{text}")
for ti, table in enumerate(doc.tables):
    print(f"TABLE|{ti}|ROWS={len(table.rows)}|COLS={len(table.columns)}")
    for row in table.rows[:10]:
        print("ROW|" + " | ".join(cell.text.replace("\n", " / ") for cell in row.cells))
