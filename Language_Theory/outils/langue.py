"""La langue en cours (fr, en, ar) et le choix du texte : tr(français, anglais, arabe)."""
LANG = "fr"


def fixe(l):
    global LANG
    LANG = l


def tr(fr, en, ar):
    return {"fr": fr, "en": en, "ar": ar}[LANG]
