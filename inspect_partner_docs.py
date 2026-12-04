from docx import Document

paths = [
    r'C:\Users\SOFIA\Documents\TRDP\DirectFisheyeGS_Final_Report_Outline_Draft.docx',
    r'C:\Users\SOFIA\Documents\TRDP\Fisheye_View_Selection_Benchmark_Proposal.docx',
]
for path in paths:
    print('---', path)
    d = Document(path)
    for p in d.paragraphs:
        if p.text.strip():
            print(p.style.name + ' | ' + p.text)
    print('TABLES', len(d.tables))
    for ti, table in enumerate(d.tables):
        print('TABLE', ti)
        for row in table.rows:
            print(' || '.join(c.text.replace('\n', ' / ') for c in row.cells))
