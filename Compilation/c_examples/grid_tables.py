#!/usr/bin/env python3
"""Quadrille tous les tableaux d'un .tex : | entre colonnes et \\hline partout.
Usage : grid_tables.py fichier.tex"""
import re, sys

path = sys.argv[1]
s = open(path).read()

def group(t, i):
    """renvoie l'indice juste apres le groupe {...} qui commence en t[i]"""
    d = 0
    for k in range(i, len(t)):
        if t[k] == '{': d += 1
        elif t[k] == '}':
            d -= 1
            if d == 0: return k + 1
    raise ValueError

def columns(spec):
    cols, i, cur = [], 0, ''
    while i < len(spec):
        c = spec[i]
        if c.isspace() or c == '|': i += 1; continue
        if c in '>': j = group(spec, i + 1); cur += spec[i:j]; i = j; continue
        if c in 'mpb': j = group(spec, i + 1); cols.append(cur + spec[i:j]); cur = ''; i = j; continue
        cols.append(cur + c); cur = ''; i += 1
    return cols

out, pos = '', 0
for m in re.finditer(r'\\begin\{tabular\}', s):
    if m.start() < pos: continue
    a = m.end(); b = group(s, a)
    spec = s[a + 1:b - 1]
    if '|' in spec:           # deja quadrille
        continue
    e = s.index('\\end{tabular}', b)
    body = s[b:e]
    body = re.sub(r'\\\\[ \t]*(\n|$)', r'\\\\ \\hline\1', body)
    body = '\n\\hline' + body if not body.startswith('\n') else '\n\\hline' + body
    out += s[pos:a] + '{|' + '|'.join(columns(spec)) + '|}' + body
    pos = e
out += s[pos:]
open(path, 'w').write(out)
print(path, 'ok')
