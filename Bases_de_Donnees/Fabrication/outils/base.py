"""Exécute le SQL du cours dans un MySQL privé et provisoire, et garde les réponses dans cache/.
Rien n'est lancé si toutes les réponses sont déjà dans le cache. BDD_SOCK=... : utiliser un serveur déjà lancé."""
import atexit
import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from langue import choisir, noms
import langue

ICI = Path(__file__).resolve().parent.parent
_sock = [os.environ.get("BDD_SOCK")]


def serveur():
    if _sock[0]:
        return _sock[0]
    d = tempfile.mkdtemp(prefix="bdd_")
    subprocess.run(["mysqld", "--no-defaults", "--initialize-insecure", f"--datadir={d}/data", f"--log-error={d}/err"], check=True)
    p = subprocess.Popen(["mysqld", "--no-defaults", f"--datadir={d}/data", f"--socket={d}/s", f"--pid-file={d}/p", "--skip-networking", "--mysqlx=OFF", "--innodb-buffer-pool-size=32M", "--performance-schema=OFF", f"--log-error={d}/err"])
    atexit.register(lambda: (p.terminate(), p.wait(), shutil.rmtree(d, ignore_errors=True)))
    for _ in range(80):
        if subprocess.run(["mysql", "--no-defaults", "-uroot", "-S", f"{d}/s", "-e", "select 1"], capture_output=True).returncode == 0:
            break
        time.sleep(.25)
    _sock[0] = f"{d}/s"
    return _sock[0]


def script():
    """Le script de la boutique dans la langue des noms (fr, sinon en)."""
    return noms(choisir((ICI / "sources" / "boutique.sql").read_text(encoding="utf-8")))


def _mysql(sql, *opt, base=True):
    db = [noms("boutique")] if base else []
    return subprocess.run(["mysql", "--no-defaults", "-uroot", "-S", serveur(), "--default-character-set=utf8mb4", *opt, *db], input=sql, capture_output=True, text=True)


def executer(sql, avant=""):
    """sql : une ou plusieurs instructions ; avant : ce qui a déjà été fait. -> {tables: [[colonnes], lignes...], msg: [...], err}"""
    s = script()
    cle = hashlib.sha1("\0".join([s, avant, sql]).encode()).hexdigest()[:16]
    f = ICI / "cache" / f"{cle}.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    verrou = open(tempfile.gettempdir() + "/bdd_cours.lock", "w")          # une seule langue à la fois sur le serveur
    fcntl.flock(verrou, fcntl.LOCK_EX)
    r = _mysql(s, base=False)
    if r.returncode:
        raise SystemExit("boutique.sql : " + r.stderr)
    if avant:
        r = _mysql(avant)
        if r.returncode:
            raise SystemExit("avant : " + r.stderr + avant)
    rep = dict(tables=[], msg=[], err=None)
    # une instruction à la fois : on garde les colonnes, les lignes ou le message
    nu = re.sub(r"--[^\n]*", "", sql)
    ins = [i.strip() for i in nu.split(";") if i.strip()]
    prec = ""
    if re.search(r"START TRANSACTION|SET @", nu):
        ins, seul = [nu], True
    for i in ins:
        r = _mysql(i + ";", "-X", "-vvv")
        if r.returncode:
            rep["err"] = re.sub(r" at line \d+(?=:)", "", r.stderr.strip())
            break
        x = re.findall(r"<resultset.*?</resultset>|<resultset[^>]*/>", r.stdout, re.S)
        if x:
            for k in x:
                L = [[(c.get("name"), None if c.get("{http://www.w3.org/2001/XMLSchema-instance}nil") else c.text or "") for c in row] for row in ET.fromstring(k)]
                if not L:
                    q = _mysql(i + ";", "--column-type-info", "-vv")
                    cols = q.stdout.split("--------------\n\n", 1)[1].split("\n")[0].split("\t")
                    rep["tables"].append([cols])
                else:
                    rep["tables"].append([[c for c, _ in L[0]]] + [[v for _, v in l] for l in L])
                rep["msg"].append(None)
        else:
            m = re.search(r"Query OK, \d+ rows? affected", r.stdout)
            c = re.search(r"Rows matched[^\n]*|Records:[^\n]*", r.stdout)
            rep["msg"].append((m[0] if m else "Query OK") + ("\n" + c[0] if c else ""))
        prec += i
    f.parent.mkdir(exist_ok=True)
    f.write_text(json.dumps(rep, ensure_ascii=False), encoding="utf-8")
    return rep


def table(sql, avant=""):
    r = executer(noms(sql).rstrip(";") + ";", noms(avant))
    if r["err"]:
        raise SystemExit(f"{sql}\n{r['err']}")
    return r["tables"][-1]


ESC = {"\\": r"\textbackslash{}", "_": r"\_", "%": r"\%", "&": r"\&", "#": r"\#", "$": r"\$", "{": r"\{", "}": r"\}"}
tex = lambda s: "".join(ESC.get(c, c) for c in s)


def tableau(T, titre=None, lignes=(), cols=(), pk=(), taille=r"\small", barre=(), jaune=(), rose=()):
    """Un résultat -> tabular. lignes, cols : à colorer (1 = première) ; barre : lignes grisées."""
    h, *L = T
    n = len(h)
    num = [all(re.fullmatch(r"-?\d+(\.\d+)?", l[j]) for l in L if l[j] is not None) and bool(L) for j in range(n)]
    o = [r"\begin{tabular}{@{}c@{}}" if titre else "", (r"\textbf{\color{prune}\small\ttfamily " + tex(noms(titre)) + r"}\\[1mm]") if titre else "",
         r"{\renewcommand{\arraystretch}{1.25}\regle" + taille + r"\begin{tabular}{|" + "|".join("r" if x else "l" for x in num) + r"|}\hline"]
    o.append(" & ".join(r"\cellcolor{prune}\textcolor{white}{\bfseries " + (r"\underline{" + tex(c) + "}" if c in [noms(p) for p in pk] else tex(c)) + "}" for c in h) + r"\\\hline ")
    for i, l in enumerate(L, 1):
        c = []
        for j, v in enumerate(l, 1):
            t = r"\textcolor{gris}{\itshape NULL}" if v is None else tex(v)
            if langue.LANG == "ar" and v and re.search(r"\d.*[-:.,+]", v):      # une date garde son sens
                t = r"\textenglish{" + t + "}"
            bg = r"\cellcolor{menthe!25}" if i in lignes else r"\cellcolor{soleil!25}" if i in jaune else r"\cellcolor{rose!22}" if i in rose else r"\cellcolor{soleil!25}" if j in cols else ""
            if i in barre:
                t = r"\textcolor{gris!55}{" + t + "}"
            c.append(bg + t)
        o.append(" & ".join(c) + r"\\\hline ")
    if not L:
        o.append(rf"\multicolumn{{{n}}}{{|c|}}{{\textcolor{{gris}}{{\itshape " + langue.rl("(aucune ligne)", "(no row)", "(لا يوجد أي سطر)") + r"}}\\\hline")
    o.append(r"\end{tabular}}" + (r"\end{tabular}" if titre else ""))
    return "".join(o)


def scene(txt, taille=r"\small"):
    """Plusieurs tables côte à côte. Une ligne par objet :
    titre | SELECT ... | l=1,3 c=2 b=4 pk=nom (m, r : lignes jaunes, roses)        une table (ou : titre | (col1, col2) a, b ; c, d | options ; / = virgule dans une case)        = ⋈      un signe entre deux tables"""
    out = []
    for x in filter(None, map(str.strip, txt.strip().split("\n"))):
        if x[0] == "=":
            out.append(r"{\Large$" + langue.alg(x[1:].strip()) + "$}")
            continue
        t, q, *o = [y.strip() for y in x.split("|")]
        d = dict(re.findall(r"(\w+)=(\S+)", o[0] if o else ""))
        nb = lambda k: [int(v) for v in d[k].split(",")] if k in d else []
        T = table(q) if q[0] != "(" else [[noms(v.strip()) for v in q[1:q.index(")")].split(",")]] + [[noms(v.strip()).replace("/", ", ") for v in l.split(",")] for l in q[q.index(")") + 1:].split(";")]
        out.append(tableau(T, t or None, nb("l"), nb("c"), d.get("pk", "").split(","), taille, nb("b"), nb("m"), nb("r")))
    return out


def aligne(s, sig="--", large=80):
    """Commentaires alignés ; si une ligne devient trop longue, chaque commentaire passe au-dessus de son code."""
    L = [re.match(rf"(.*?)(?:\s*({sig} .*))?$", l).groups() if not l.lstrip().startswith(sig) else (l, None) for l in s.split("\n")]
    c = [(len(a), len(b)) for a, b in L if b]
    if not c:
        return s
    w = max(a for a, _ in c)
    if w + 3 + max(b for _, b in c) * .92 <= large:
        return "\n".join(a.ljust(w + 3) + b if b else a for a, b in L)
    return "\n".join(" " * (len(a) - len(a.lstrip())) + b + "\n" + a if b else a for a, b in L)
