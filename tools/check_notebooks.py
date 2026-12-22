#!/usr/bin/env python3
"""Run every notebook and compare what it prints with the output printed in the book (labs/<id>.py.out, labs/<id>.R.out).
The data files are taken from labs/, so no download is needed. Exit 1 on an error or a difference. Run from the repository root."""
import glob, os, re, shutil, subprocess, sys, tempfile
import nbformat
from nbclient import NotebookClient
norm = lambda s: '\n'.join(l.rstrip() for l in s.strip().splitlines())
bad = done = 0
def folder():
    t = tempfile.TemporaryDirectory()
    for f in glob.glob('labs/*.csv'): shutil.copy(f, t.name)
    return t
for path in sorted(glob.glob('notebooks/*_labs.ipynb')):
    nb = nbformat.read(path, as_version=4)
    for c in nb.cells:
        if c.cell_type == 'code': c.outputs = []
    with folder() as tmp: NotebookClient(nb, timeout=900, kernel_name='python3', resources={'metadata': {'path': tmp}}).execute()
    lab = None
    for c in nb.cells:
        if c.cell_type == 'markdown':
            m = re.search(r'`(lab[^`]+)`', c.source); lab = m.group(1) if m else lab; continue
        if 'setup' in c.metadata.get('tags', []): continue
        got = ''.join(o.get('text', '') for o in c.outputs if o.output_type == 'stream'); done += 1
        if any(o.output_type == 'error' for o in c.outputs) or norm(got) != norm(open(f'labs/{lab}.py.out', encoding='utf-8').read()):
            bad += 1; print('PY', path, lab, 'differs from the book')
for path in sorted(glob.glob('notebooks/*_labs.Rmd')):
    chunks = re.findall(r'```\{r ([^}]+)\}\n(.*?)\n```', open(path, encoding='utf-8').read(), re.S)
    with folder() as tmp:
        f = os.path.join(tmp, 'purl.R'); open(f, 'w', encoding='utf-8').write(''.join(f'cat("@@CHUNK {l}\\n")\n{c}\n' for l, c in chunks))
        r = subprocess.run(['Rscript', '--vanilla', '-e', 'source("purl.R", print.eval = TRUE)'], capture_output=True, text=True, cwd=tmp)
    if r.returncode: bad += 1; print('R', path, r.stderr[-400:]); continue
    parts = dict(re.findall(r'@@CHUNK (\S+)\n(.*?)(?=@@CHUNK |\Z)', r.stdout, re.S))
    for l, _ in chunks:
        if l == 'setup': continue
        done += 1
        if norm(parts.get(l, '')) != norm(open(f'labs/{l}.R.out', encoding='utf-8').read()): bad += 1; print('R', path, l, 'differs from the book')
print(done, 'notebook cells run; problems:', bad); sys.exit(1 if bad or not done else 0)
