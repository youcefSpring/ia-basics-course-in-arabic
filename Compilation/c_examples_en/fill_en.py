"""Fill @@file.c@@ and @@prog.out[:a-b]@@ placeholders in a .tpl.tex.
Usage: python3 fill_en.py <dir with sources and .out binaries> <template> <output .tex>"""
import re, subprocess, sys, os
src_dir, tpl, out = sys.argv[1:4]
text = open(tpl).read()
cache = {}
def run(prog):
    if prog not in cache:
        res = subprocess.run([os.path.abspath(os.path.join(src_dir, prog))], capture_output=True, text=True, cwd=src_dir)
        cache[prog] = [l.rstrip() for l in res.stdout.rstrip('\n').split('\n')]
    return cache[prog]
def repl(m):
    name, rng = m.group(1), m.group(2)
    if name.endswith('.out'):
        lines = run(name)
        if rng:
            a, b = map(int, rng.split('-')); lines = lines[a-1:b]
        return '\n'.join(lines)
    return open(os.path.join(src_dir, name)).read().rstrip('\n')
text = re.sub(r'@@([\w.]+?)(?::(\d+-\d+))?@@', repl, text)
assert '@@' not in text
open(out, 'w').write(text)
print('written', out)
