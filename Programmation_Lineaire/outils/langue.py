"""La langue en cours (fr, en, ar) et le choix du texte : tr(français, anglais, arabe)."""
import os
LANG = os.environ.get("PL_LANG", "fr")


def fixe(l):
    global LANG
    LANG = l


def tr(fr, en, ar):
    return {"fr": fr, "en": en, "ar": ar}[LANG]


def rl(fr, en, ar):
    """Un mot dans un dessin ou un tableau écrit de gauche à droite."""
    return rf"\RL{{{ar}}}" if LANG == "ar" else tr(fr, en, ar)


def gd(s):
    """Un tableau de nombres reste de gauche à droite, même en arabe."""
    return r"\LR{\setLTR " + s + "}" if LANG == "ar" else s
