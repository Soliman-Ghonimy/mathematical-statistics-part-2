#!/usr/bin/env python3
"""Check docs/ (GitHub Pages): a page for every lab of labs/labs.tsv, code and output on it equal to labs/, every local link
and data file present, no TeX left in the text. Run from the repository root."""
import filecmp, glob, json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import urldefrag
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.pre, s.cur, s.links, s.text, s.stack = [], None, [], '', []
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == 'pre': s.cur = ''
        for k in ('href', 'src'):
            if a.get(k): s.links.append(a[k])
        if t not in ('meta', 'link', 'br', 'img'): s.stack.append(t)
    def handle_endtag(s, t):
        if t == 'pre': s.pre.append(s.cur); s.cur = None
        if not s.stack or s.stack.pop() != t: s.bad = f'tag {t} not nested'
    def handle_data(s, d):
        if s.cur is not None: s.cur += d
        else: s.text += d
bad = []
labs = [l.split('\t')[0] for l in open('labs/labs.tsv', encoding='utf-8') if l.strip() and l[0] != '#']
urls = {x['id']: x['url'] for x in json.load(open('docs/labs.json', encoding='utf-8'))}
if sorted(labs) != sorted(urls): bad.append('labs.tsv and labs.json list different labs')
for f in glob.glob('docs/**/*.html', recursive=True):
    p = P(); p.bad = None; p.feed(open(f, encoding='utf-8').read())
    if p.bad or p.stack: bad.append(f'{f}: {p.bad or p.stack}')
    if re.search(r'\\[A-Za-z]|\$|\{', p.text.split('document.')[0]): bad.append(f'{f}: TeX left in the text')
    for h in p.links:
        h = urldefrag(h)[0]
        if re.match(r'https?:', h):
            m = re.search(r'/blob/main/(notebooks/\S+)$', h)
            if m and not os.path.isfile(m.group(1)): bad.append(f'{f}: {h}')
            continue
        q = os.path.normpath(os.path.join(os.path.dirname(f), h)); q = os.path.join(q, 'index.html') if h.endswith('/') else q
        if not os.path.isfile(q): bad.append(f'{f}: broken link {h}')
    m = re.search(r'docs/(lab[^/]+)/', f.replace(os.sep, '/'))
    if m:
        want = [open(f'labs/{m.group(1)}.{x}', encoding='utf-8').read().rstrip() for x in ('R', 'R.out', 'py', 'py.out')]
        if p.pre != want: bad.append(f'{f}: code or output differs from labs/')
for l, u in urls.items():
    if not u.endswith('/' + l) or not os.path.isfile(f'docs/{l}/index.html'): bad.append(f'{l}: no page')
for f in glob.glob('docs/data/*'):
    if not filecmp.cmp(f, 'labs/' + os.path.basename(f), shallow=False): bad.append(f'{f} differs from labs/')
print(len(urls), 'lab pages; problems:', bad or 'none'); sys.exit(1 if bad else 0)
