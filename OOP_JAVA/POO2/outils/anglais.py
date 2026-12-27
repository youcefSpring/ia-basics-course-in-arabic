"""Programmes anglais (communs à l'anglais et à l'arabe) : ../java -> ../java_en, avec les dictionnaires de anglais.json.
ids : noms de classes, méthodes, variables ; textes : contenu des guillemets ; comm : commentaires ; donnees : fichiers lus.
Ne jamais modifier java_en : modifier ../java ou anglais.json, puis relancer. Un mot non traduit est signalé."""
import json
import re
import shutil
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
D = json.loads((ICI / "outils/anglais.json").read_text(encoding="utf-8"))
ID, TX, CO, DO = D["ids"], D["textes"], D["comm"], D["donnees"]
JETON = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])\'|java[x]?(?:\.\w+)+|-fx-[\w-]+|[^\W\d]\w*')
MANQUE = set()
ICI_ = {}                    # noms propres au fichier en cours (par_fichier)


def code(c):
    """Une ligne de code : noms et textes."""
    def f(m):
        t = m[0]
        return '"' + TX.get(t[1:-1], t[1:-1]) + '"' if t[0] == '"' else t if t[0] == "'" else ICI_.get(t) or ID.get(t, t)
    return JETON.sub(f, c)


def comm(k):
    if k in CO:
        return CO[k]
    m = re.fullmatch(r"fin (?:de la|de l'|du|de) ?(classe|interface|énumération|record|bloc de texte|lambda|\w+)(?: (\w+))?(.*)", k)
    if not m or m[3]:
        MANQUE.add(k)
        return k
    n = {"classe": "class", "énumération": "enum", "bloc": "block", "bloc de texte": "the text block", "lambda": "the lambda",
         "écouteur": "the listener", "filtre": "the filter"}.get(m[1], ID.get(m[1], m[1]))
    return "end of " + n + (" " + ID.get(m[2], m[2]) if m[2] else "")


def option(l):
    """//! capture=clic:Acheter montre=journal.txt : seuls les textes changent."""
    def f(m):
        a = m[0].replace("_", " ")
        return (TX.get(a) or D["actions"].get(m[0]) or ID.get(m[0], a)).replace(" ", "_")
    return re.sub(r"(?<=[:=])[^:=,\s]+(?=[,\s]|$)", lambda m: m[0] if re.fullmatch(r"[\d:]+", m[0]) else f(m), l)


def prog(s, java):
    L = s.split("\n")
    B, out = java.blocs(L), []
    for i, l in enumerate(L):
        if l.startswith("//!"):
            out.append(option(l))
        elif i in B:
            out.append(l.replace(l.strip(), TX.get(l.strip(), l.strip())))
        else:
            c, k = java.coupe(l)
            c = "\"\"\"".join(code(x) for x in c.split('"""')) if '"""' in c else code(c)
            out.append(c if not k else c + "// " + comm(k))
    return "\n".join(out)


def nom(n):
    """« ch0/RappelClasse », « projet/boutique/modele/Produit », « ch3/EcrireTexte.commandes.txt » -> nom anglais."""
    p = n.split("/")
    d = [x if i == 0 else ID.get(x, x) for i, x in enumerate(p[:-1])]
    a, _, f = p[-1].partition(".")
    return "/".join(d + [ID.get(a, a) + ("." + TX.get(f, f) if f else "")])


def ecrit(f, t):
    f.parent.mkdir(parents=True, exist_ok=True)
    if not f.exists() or f.read_bytes() != t:
        f.write_bytes(t)


def tout(java):
    """Régénère java_en ; seuls les fichiers qui changent sont réécrits. Signale les lignes décalées."""
    fr, en, vus = ICI / "java", ICI / "java_en", set()
    for f in sorted(fr.rglob("*")):
        if f.is_dir():
            continue
        r = f.relative_to(fr)
        ICI_.clear()
        ICI_.update(D["par_fichier"].get(str(r.with_suffix("")), {}))
        if f.suffix == ".java":
            t = java.forme(prog(f.read_text(encoding="utf-8"), java)) if not f.read_text(encoding="utf-8").startswith("//!") else None
            if t is None:
                o, _, s = prog(f.read_text(encoding="utf-8"), java).partition("\n")
                t = o + "\n" + java.forme(s)
            a, b = f.read_text(encoding="utf-8").count("\n"), t.count("\n")
            if a != b:
                print(f"ATTENTION {r} : {a} lignes en français, {b} en anglais")
            d, t = en / (nom(str(r.with_suffix(""))) + ".java"), t.encode()
        else:
            d = en / DO.get(str(r), {}).get("nom", nom(str(r)) if f.suffix == ".in" else str(r).replace("/donnees/", "/data/"))
            if f.suffix == ".in":
                d = en / (nom(str(r.with_suffix(""))) + ".in")
            t = DO[str(r)]["texte"].encode() if "texte" in DO.get(str(r), {}) else f.read_bytes()
        vus.add(d)
        ecrit(d, t)
    for f in en.rglob("*"):                               # programme supprimé ou renommé en français
        if f.is_file() and f not in vus:
            f.unlink()
    for k in sorted(MANQUE):
        print("NON TRADUIT", k)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    import java
    tout(java)
