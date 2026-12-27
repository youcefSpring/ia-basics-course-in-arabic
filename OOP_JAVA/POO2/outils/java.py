"""Programmes Java du cours : met en forme les commentaires, compile, exécute, photographie les fenêtres.
python3 java.py            -> tout vérifier (en parallèle) ; écrit ../sorties/*.txt et ../captures/*.png
python3 java.py ch1        -> un chapitre (seulement les programmes modifiés ; --tout : tous)
Deux versions : ../java (français) et ../java_en (anglais et arabe), écrite par anglais.py ; résultats dans sorties_en, captures_en.
Java est cherché dans $JAVA_HOME, puis ~/.local/share/java-poo2/jdk, puis le PATH ; JavaFX dans ~/.local/share/java-poo2/javafx."""
import os
import pty
import re
import select
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent



def dirs(L="fr"):
    """Dossiers (programmes, sorties, photos) d'une langue ; l'arabe utilise les programmes anglais."""
    x = "" if L == "fr" else "_en"
    return ICI / f"java{x}", ICI / f"sorties{x}", ICI / f"captures{x}"


def nom(n, L="fr"):
    """Nom d'un programme dans la langue : « ch0/Bonjour » -> « ch0/Hello »."""
    if L == "fr":
        return n
    import anglais
    return anglais.nom(n)


LOCAL = Path.home() / ".local/share/java-poo2"
BIN = next((p for p in (Path(os.environ.get("JAVA_HOME", "/x")) / "bin", LOCAL / "jdk/bin") if (p / "javac").exists()), None)
JAVAC, JAVA = (str(BIN / "javac"), str(BIN / "java")) if BIN else ("javac", "java")
FX = ["--module-path", str(LOCAL / "javafx"), "--add-modules", "javafx.controls"]
FLAT = LOCAL / "flatlaf/flatlaf.jar"                     # look moderne des fenêtres Swing
LOOK = ["-Dswing.defaultlaf=com.formdev.flatlaf.FlatLightLaf"]
FORCE = "--tout" in sys.argv
MAX, COL = 96, 56


def coupe(l):
    """ligne -> (code, commentaire) ; « // » dans une chaîne ne compte pas."""
    d, l0 = False, l
    l = l.replace('"""', '   ')                           # bloc de texte : ses guillemets ne comptent pas
    for i, c in enumerate(l):
        if c == '"' and l[i - 1:i] != "\\":
            d = not d
        if not d and l[i:i + 2] == "//":
            return (l0[:i].rstrip() or l0[:i]), l0[i + 2:].strip()
    return l0.rstrip(), ""


def blocs(L):
    # numéros (dès 0) des lignes à l'intérieur d'un bloc de texte : on n'y écrit pas de commentaire
    dans, N = False, set()
    for i, l in enumerate(L):
        if dans and '"""' not in l:
            N.add(i)
        if l.count('"""') % 2:
            dans = not dans
    return N


def fin(o):
    """Commentaire d'une accolade fermante, selon la ligne qui l'a ouverte."""
    o = o.strip()
    if m := re.search(r"\b(class|interface|enum|record)\s+(\w+)", o):
        return {"class": "fin de la classe ", "interface": "fin de l'interface ", "enum": "fin de l'énumération ", "record": "fin du record "}[m[1]] + (m[2] if len(m[2]) < 18 else "").rstrip()
    if m := re.match(r"(?:\} *)?(if|else|for|while|try|catch|finally|switch|do)\b", o):
        return f"fin du {m[1]}"
    if m := re.search(r"(\w+)\s*\([^()]*\)\s*(?:throws [\w, ]+)?\{$", o):
        return f"fin de {m[1]}"
    return "fin du bloc"


def forme(s):
    """Aligne les commentaires et complète les lignes évidentes (accolades, @Override)."""
    L, pile, auto = [], [], set()
    T = s.rstrip().split("\n")
    B = blocs(T)
    for i, l in enumerate(T):
        if i in B:
            L.append((l.rstrip(), None))
            continue
        c, k = coupe(l)
        t = c.strip()
        nu = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])\'', "", c.replace('"""', ""))
        o = None
        for x in nu:
            if x == "{":
                pile.append(c)
            elif x == "}":
                o = pile.pop() if pile else ""
        if t == "}" and (not k or k.startswith("fin de la classe")):
            k = fin(o or "")
            auto.add(k)
        if not k and t == "@Override":
            k = "je remplace la méthode héritée"
        L.append((c, k))
    col = max([len(c) for c, k in L if k and c.strip() and len(c) <= COL] + [0]) + 2
    out = []
    for c, k in L:
        if k and c.strip() and k not in auto and max(col, len(c) + 2) + 3 + len(k) > MAX:      # trop long : le commentaire passe au-dessus
            out += [c[:len(c) - len(c.lstrip())] + "// " + k, c]
            continue
        out.append(c if not k else c + "// " + k if not c.strip() else c.ljust(max(col, len(c) + 2)) + "// " + k)
    return "\n".join(out) + "\n"


def controle(f, s):
    T = s.split("\n")
    B = blocs(T)
    for i, l in enumerate(T, 1):
        if i - 1 not in B and l.strip() and not coupe(l)[1] and not (i > 1 and T[i - 2].strip().startswith("//")):
            raise SystemExit(f"{f}:{i} : ligne sans commentaire : {l}")
        if len(l) > MAX:
            print(f"ATTENTION {f.name}:{i} : {len(l)} caractères (max {MAX})")


def dialogue(cmd, saisies, cwd):
    """Exécute dans un vrai terminal : le texte tapé apparaît comme à l'écran."""
    m, e = pty.openpty()
    subprocess.run(["stty", "-F", os.ttyname(e), "-onlcr"], check=True)
    p = subprocess.Popen(cmd, stdin=e, stdout=e, stderr=e, cwd=cwd, close_fds=True)
    os.close(e)
    out, reste, vu, fin_ = b"", list(saisies), False, time.time() + 40
    while time.time() < fin_:
        r, _, _ = select.select([m], [], [], .5)
        if r:
            try:
                b = os.read(m, 4096)
            except OSError:
                break
            if not b:
                break
            out, vu = out + b, True
        elif vu and reste:
            os.write(m, (reste.pop(0) + "\n").encode())
            vu = False
        elif p.poll() is not None:
            break
    p.wait(5)
    return out.decode().replace("\r", "").replace("^D\b\b", "")


def options(s):
    """1re ligne possible : « //! args=... capture=... erreur stderr »"""
    m = re.match(r"//! ?(.*)\n", s)
    return (m[1] if m else ""), (s[m.end():] if m else s)


def lire(n, L="fr"):
    """Texte du programme, sans la ligne d'options."""
    return options((dirs(L)[0] / f"{nom(n, L)}.java").read_text(encoding="utf-8"))[1]


def sortie(n, L="fr"):
    return (dirs(L)[1] / f"{nom(n, L)}.txt").read_text(encoding="utf-8").rstrip().replace("\t", "    ")


def photo(n, L="fr"):
    """Chemin de la photo, depuis POO2/ (« ch4/Caisse », « projet »)."""
    f = dirs(L)[2] / (("projet" if n == "projet" else nom(n, L).replace("/", "_")) + ".png")
    assert f.exists(), f
    return f"{f.parent.name}/{f.name}"


def un(f):
    L = "en" if f.is_relative_to(ICI / "java_en") else "fr"
    SRC, SORTIES, CAPT = dirs(L)
    DON = "donnees" if L == "fr" else "data"
    nom = str(f.relative_to(SRC).with_suffix(""))
    opt, s = options(f.read_text(encoding="utf-8"))
    s = forme(s)
    neuf = (f"//! {opt}\n" if opt else "") + s
    if f.read_text(encoding="utf-8") != neuf:
        f.write_text(neuf, encoding="utf-8")
    controle(f, s)
    fx = "import javafx" in s
    outil = [ICI / "outils" / x for x in ("java.py", "Photo.java", "PhotoFX.java")]
    if not FORCE and (t := SORTIES / f"{nom}.txt").exists() and t.stat().st_mtime > max(x.stat().st_mtime for x in [f, *(outil if "capture" in opt else outil[:1]), *f.parent.glob(DON + "/**/*"), *f.parent.glob(f.stem + ".in")]):
        return f"ok   {nom} (déjà vérifié)"
    sortie = SORTIES / f"{nom}.txt"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / f.name).write_text(s, encoding="utf-8")
        for a in (f.parent / DON).glob("*") if (f.parent / DON).exists() else []:
            (shutil.copytree if a.is_dir() else shutil.copy)(a, Path(d) / a.name)
        r = subprocess.run([JAVAC, "-Xlint:all,-serial,-this-escape", "-encoding", "UTF-8", *(FX if fx else []), "-d", d, f"{d}/{f.name}"], capture_output=True, text=True)
        txt = r.stderr.replace(d + "/", "")
        if "nocompile" in opt:
            assert r.returncode, f"{nom} devait être refusé"
            sortie.write_text(txt, encoding="utf-8")
            return f"ok   {nom} (refusé, comme prévu)"
        assert r.returncode == 0 and not txt, f"{nom}\n{txt}"
        if "capture" in opt:                              # fenêtre : photo sans rien afficher à l'écran
            CAPT.mkdir(exist_ok=True)
            tool = ICI / "outils" / ("PhotoFX.java" if fx else "Photo.java")
            subprocess.run([JAVAC, "-encoding", "UTF-8", *(FX if fx else []), "-d", d, "-cp", d, "-sourcepath", str(ICI / "outils"), str(tool)], check=True, capture_output=True)
            act = re.search(r"capture=(\S*)", opt)[1]
            x = ["-Dglass.platform=Monocle", "-Dmonocle.platform=Headless", "-Dprism.order=sw", "-Dprism.text=t2k", "--patch-module", f"javafx.graphics={LOCAL}/monocle/monocle.jar"] if fx else LOOK
            r = subprocess.run([JAVA, *(FX if fx else []), *x, "-cp", f"{d}:{FLAT}", tool.stem, (re.search(r"fenetre=(\S+)", opt) or [0, f.stem])[1], str(CAPT / f"{f.parent.name}_{f.stem}.png"), act], capture_output=True, text=True, timeout=60, cwd=d)
            assert r.returncode == 0, f"{nom}\n{r.stderr[-1500:]}"
            sortie.write_text(r.stdout, encoding="utf-8")
            return f"ok   {nom} (photo)"
        cmd = [JAVA, f"-Duser.language={L}", "-Duser.country=DZ", "-XX:TieredStopAtLevel=1", "-cp", d, f.stem]
        inp = f.with_suffix(".in")
        if inp.exists():
            txt = dialogue(cmd, inp.read_text(encoding="utf-8").rstrip("\n").split("\n"), d)
        else:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=30, cwd=d, env={**os.environ, "LANG": "C.UTF-8"})
            assert (r.returncode != 0) == ("plante" in opt), f"{nom} : code {r.returncode}\n{r.stderr}"
            txt = r.stdout + r.stderr
        for a in re.findall(r"montre=(\S+)", opt):        # contenu d'un fichier créé par le programme
            (sortie.parent / f"{f.stem}.{a}.txt").write_text((Path(d) / a).read_text(encoding="utf-8"), encoding="utf-8")
        sortie.write_text(txt, encoding="utf-8")
    return f"ok   {nom}"


def paquets(L, nom, classe, photo=None, actions=""):
    """Un projet en plusieurs paquets : ../java/<nom>/ ; compile tout, lance la classe."""
    SRC, SORTIES, CAPT = dirs(L)
    d0 = SRC / nom
    for f in d0.rglob("*.java"):
        s = forme(f.read_text(encoding="utf-8"))
        f.write_text(s, encoding="utf-8")
        controle(f, s)
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([JAVAC, "-Xlint:all,-serial,-this-escape", "-encoding", "UTF-8", "-d", d, *map(str, d0.rglob("*.java"))], capture_output=True, text=True)
        assert r.returncode == 0 and not r.stderr, r.stderr
        r = subprocess.run([JAVA, f"-Duser.language={L}", "-Duser.country=DZ", "-cp", d, classe], capture_output=True, text=True, timeout=30, cwd=d)
        assert r.returncode == 0, r.stderr
        if photo:
            subprocess.run([JAVAC, "-encoding", "UTF-8", "-d", d, str(ICI / "outils/Photo.java")], check=True, capture_output=True)
            r2 = subprocess.run([JAVA, *LOOK, "-cp", f"{d}:{FLAT}", "Photo", photo, str(CAPT / f"{nom}.png"), actions], capture_output=True, text=True, timeout=60, cwd=d)
            assert r2.returncode == 0, r2.stderr[-1500:]
    (SORTIES / f"{nom}.txt").write_text(r.stdout, encoding="utf-8")
    return "ok   " + nom


def essai(f):
    try:
        return paquets(*f) if isinstance(f, tuple) else un(f)
    except (AssertionError, SystemExit, subprocess.SubprocessError) as e:
        return f"ERREUR {e}"


if __name__ == "__main__":
    import anglais
    anglais.tout(sys.modules["__main__"])                 # écrit java_en
    chs = [a for a in sys.argv[1:] if a != "--tout"] or ["ch0", "ch1", "ch2", "ch3", "ch4", "exos", "tp"]
    F = [f for L in ("fr", "en") for c in chs for f in sorted((dirs(L)[0] / c.split("/")[0]).glob((c.split("/") + ["*"])[1] + ".java"))]
    if "paquets" in chs or len(chs) > 3:                  # projets en plusieurs paquets
        for d in ("sorties", "sorties_en", "captures", "captures_en"):
            (ICI / d).mkdir(exist_ok=True)
        F += [("fr", "paquets", "boutique.app.Principal"), ("fr", "tp1", "agence.app.Depart"),
              ("fr", "projet", "boutique.app.Essais", "boutique.ui.FenetreBoutique", "texte:0:2,clic:Vendre,clic:Analyse"),
              ("en", "paquets", "shop.app.MainApp"), ("en", "tp1", "agency.app.Start"),
              ("en", "projet", "shop.app.Trials", "shop.ui.ShopWindow", "texte:0:2,clic:Sell,clic:Analysis")]
    with ThreadPoolExecutor(4) as e:
        R = list(e.map(essai, F))
    print("\n".join(r for r in R if not r.startswith("ok")) or f"{len(R)} programmes : tout compile et s'exécute")
    sys.exit(any(r.startswith("ERREUR") for r in R))
