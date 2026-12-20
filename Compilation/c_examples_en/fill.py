"""Fill a .tpl.tex template: lines '@@CODE chN/file.c@@' -> file content,
'@@OUT chN/file@@' -> real output of chN/file.out (run from c_examples_en)."""
import sys, subprocess, re
tpl, out = sys.argv[1], sys.argv[2]
res = []
for line in open(tpl, encoding='utf-8'):
    m = re.match(r'\s*@@(CODE|OUT|INC) (\S+)@@\s*$', line)
    if not m:
        res.append(line); continue
    kind, path = m.groups()
    if kind == 'INC':
        res.append(open(path, encoding='utf-8').read().rstrip('\n') + '\n')
    elif kind == 'CODE':
        res.append(open(path).read().rstrip('\n') + '\n')
    else:
        r = subprocess.run(['./' + path + '.out'], capture_output=True, text=True)
        res.append('\n'.join(l.rstrip() for l in r.stdout.rstrip('\n').split('\n')) + '\n')
open(out, 'w', encoding='utf-8').write(''.join(res))
