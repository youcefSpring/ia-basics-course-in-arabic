#!/usr/bin/env python3
"""Coupe la prose d'un .tex en paragraphes courts (une phrase par paragraphe)
et signale les phrases trop longues (> LIM caracteres de texte visible).
Usage : split_par.py fichier.tex [--write]"""
import re, sys

LIM = 150
SKIP = ('ccode', 'sortie', 'grammaire', 'tikzpicture', 'tabular', 'center',
        'minipage', 'enumerate', 'itemize')
path = sys.argv[1]
lines = open(path).read().split('\n')
out, para, depth, longs = [], [], [], []

def visible(t):
    t = re.sub(r'\\(py|cc|kalima|textbf|emph|textit|tok|NT|kw)\{', '', t)
    t = re.sub(r'\\[a-zA-Z]+\*?', '', t)
    return len(re.sub(r'[{}$\\]', '', t))

def flush():
    if not para:
        return
    text = ' '.join(l.strip() for l in para)
    # coupe apres . ! ? suivi d'une espace et d'une majuscule / commande
    parts = re.split(r'(?<=[.!?])\s+(?=[A-ZÀÂÉÈÊÎÔÙÇ\\])', text)
    for k, p in enumerate(parts):
        if visible(p) > LIM:
            longs.append(p)
        out.append(p)
        if k < len(parts) - 1:
            out.append('')
    para.clear()

for l in lines:
    s = l.strip()
    m = re.match(r'\\begin\{(\w+)\}', s)
    if depth:
        out.append(l)
        for e in re.findall(r'\\begin\{(\w+)\}', s):
            if e in SKIP: depth.append(e)
        for e in re.findall(r'\\end\{(\w+)\}', s):
            if depth and e == depth[-1]: depth.pop()
        continue
    if m and m.group(1) in SKIP:
        flush(); out.append(l)
        if not re.search(r'\\end\{%s\}' % m.group(1), s):
            depth.append(m.group(1))
        continue
    if s == '' or s.startswith('%') or (s.startswith('\\') and not re.match(
            r'\\(py|cc|kalima|textbf|emph|textit|tok|NT|kw|ltr|og)\b', s)):
        flush(); out.append(l)
        continue
    para.append(l)
flush()

if '--write' in sys.argv:
    open(path, 'w').write('\n'.join(out))
for p in longs:
    print('LONG(%d): %s\n' % (visible(p), p[:160]))
