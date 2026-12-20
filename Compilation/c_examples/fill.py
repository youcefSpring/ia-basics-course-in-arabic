#!/usr/bin/env python3
"""Remplit un gabarit .tex : @@CODE fichier.c a-b@@ (lignes a..b, ou tout)
et @@RUN exe@@ (sortie reelle du programme). Usage : fill.py gabarit dossier sortie"""
import re, subprocess, sys, os

tpl, d, out = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(tpl).read()

def code(m):
    f, rng = m.group(1), m.group(2)
    lines = open(os.path.join(d, f)).read().rstrip('\n').split('\n')
    if rng:
        a, b = map(int, rng.split('-'))
        lines = lines[a-1:b]
    return '\n'.join(lines)

def run(m):
    f = m.group(1)
    exe = os.path.join(d, 'bin_' + f.replace('.c', ''))
    subprocess.run(['gcc', '-Wall', os.path.join(d, f), '-o', exe], check=True)
    r = subprocess.run([exe], capture_output=True, text=True, check=True)
    lines = r.stdout.rstrip('\n').split('\n')
    if m.group(2):
        a, b = map(int, m.group(2).split('-'))
        lines = lines[a-1:b]
    return '\n'.join(l.rstrip() for l in lines)

s = re.sub(r'@@CODE (\S+?)(?: (\d+-\d+))?@@', code, s)
s = re.sub(r'@@RUN (\S+?)(?: (\d+-\d+))?@@', run, s)
open(out, 'w').write(s)
