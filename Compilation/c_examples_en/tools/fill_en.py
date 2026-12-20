#!/usr/bin/env python3
"""Fill a chapter template: @@CODE:file.c@@ -> ccode block, @@OUT:prog@@ -> sortie block
(output produced by running ./prog.out in the example directory).
Usage: fill_en.py template.tex example_dir output.tex"""
import re, subprocess, sys, os
tpl, exdir, out = sys.argv[1:4]
s = open(tpl, encoding='utf-8').read()
def code(m):
    txt = open(os.path.join(exdir, m.group(1)), encoding='utf-8').read().rstrip('\n')
    return '\\begin{ccode}\n' + txt + '\n\\end{ccode}'
def run(m):
    prog = m.group(1)
    r = subprocess.run(['./' + prog + '.out'], cwd=exdir, capture_output=True, text=True)
    txt = '\n'.join(l.rstrip() for l in (r.stdout + r.stderr).rstrip('\n').split('\n'))
    return '\\begin{sortie}\n' + txt + '\n\\end{sortie}'
def file_(m):
    return open(os.path.join(exdir, m.group(1)), encoding='utf-8').read().rstrip('\n')
s = re.sub(r'@@CODE:([\w.]+)@@', code, s)
s = re.sub(r'@@OUT:([\w.]+)@@', run, s)
s = re.sub(r'@@FILE:([\w.]+)@@', file_, s)
assert '@@' not in s, 'unfilled placeholder'
open(out, 'w', encoding='utf-8').write(s)
print('wrote', out)
