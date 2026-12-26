#!/usr/bin/env python3
"""Personnages des diapos (skill gen-ai-persona-creation, Picsart).
  python3 casting.py                      écrit <perso>/persona.md (gratuit)
  python3 casting.py --image karim        crée <perso>/casting.png (PAYANT, environ 3 crédits par personnage)
  python3 casting.py --image all          tous les personnages ; une image déjà faite n'est jamais refaite
  python3 casting.py --poses karim        crée <perso>/poses.png à partir de casting.png (PAYANT, environ 2 crédits)
Avant la première image : npm install -g @picsart/gen-ai   puis   gen-ai login
Pour changer un personnage : modifier GENS ici."""
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent
MODELE, MAX, MAX_POSES = "gemini-3.1-flash-image", "5", "3"      # arrêt si une image coûte plus de 5 crédits
OUVERTURE = ("Professional fashion photograph head-to-toe casting card / model sheet, shot on 85mm lens, RAW photo, 8k UHD, "
             "crisp focus, photorealistic, natural skin texture with visible pores, no AI smoothing.")

# clé (= GENS de ../moteur/scenes.py) : nom, rôle, voix, apparence figée, tenue
GENS = {
    "karim": ("كريم", "الشخصية الرئيسية: يستعمل بريدي موب كل يوم، ويتعلّم كيفاش يحمي دراهمو.", "هادئ، يسقسي قبل ما يضغط.",
              "Algerian man, 30 years old, light olive skin, oval face, straight nose, dark brown eyes, short black hair, full well-groomed black beard, average athletic build",
              "plain blue crew-neck sweater (#2f6f9f), dark navy trousers, white sneakers"),
    "samir": ("سمير", "يبيع ويشري في الأنترنت. يفرح بالهدايا، ومن بعد يولّي يتأكد.", "فرحان، يهدر بزاف.",
              "Algerian man, 35 years old, medium tan skin, square face, brown eyes, short dark brown hair, full dark brown beard, solid build",
              "plain green button-up shirt (#4f7a45), beige chinos, brown leather shoes"),
    "amine": ("أمين", "ولد عمّي صالح، طالب. توصلو رسائل فيها روابط كذّابة.", "خفيف، دايما بالتيليفون.",
              "Algerian man, 22 years old, light olive skin, slim face, brown eyes, short dark brown hair, short full brown beard, slim build",
              "plain rust-orange crew-neck sweater (#b5532f), blue jeans, white sneakers"),
    "bilal": ("بلال", "السرّاق يحب يستعمل حسابو. في اللخر يقول «لا!».", "طيّب، يثيق في الناس.",
              "Algerian man, 27 years old, brown skin, round face, dark brown eyes, short black hair, full black beard, medium build",
              "plain plum-purple button-up shirt (#6d3560), dark grey trousers, black shoes"),
    "salah": ("عمّي صالح", "بابا أمين، شيخ متقاعد. السرّاق يقلّد صوت ولدو.", "حنين، يهدر بالشوية.",
              "Algerian man, 68 years old, medium tan wrinkled skin, thin face, brown eyes, thin rectangular glasses, full grey beard, white knitted skullcap, slightly stooped slim build",
              "plain grey crew-neck sweater (#5b6068), dark grey trousers, brown leather shoes"),
    "agent": ("عون البريد", "يخدم في البريد. عمرو ما يطلب الكود.", "مؤدّب، واضح.",
              "Algerian man, 32 years old, light olive skin, oval face, dark brown eyes, neat short black hair, neatly trimmed full black beard, average build",
              "plain white button-up shirt, blank white badge on a blue lanyard, navy trousers, black shoes"),
    "police": ("الشرطي", "يعاون الناس لي سرقوهم ويكتب الشكوى.", "جدّي، يطمّن.",
               "Algerian man, 40 years old, medium tan skin, strong jaw, dark brown eyes, short black hair, neatly trimmed full black beard, broad shoulders",
               "generic plain dark navy uniform shirt and trousers with no insignia or lettering, plain dark navy peaked cap, black boots"),
    "voleur": ("السرّاق", "يكذب في التيليفون والرسائل باش يدّي الكود.", "يزرب عليك ويخوّفك.",
               "man, 30 years old, medium tan skin, narrow face, dark brown eyes, short black hair, full black beard, lean build",
               "plain charcoal-grey hooded sweatshirt (#4a5160) with the hood up, black trousers, black sneakers")}


def prompt(k):
    _, _, _, app, tenue = GENS[k]
    return (f"{OUVERTURE} The image shows the same exact character from four camera angles in a 2x2 portrait grid (9:16 canvas). ALL FOUR PANELS share: "
            "identical plain seamless studio gray background, flat uniform fill, no gradient, texture or scene. "
            f"Identical signature wardrobe, same complete outfit head to feet: {tenue}. Identical neutral expression, relaxed mouth. "
            "Identical even soft frontal softbox key, subtle fill, soft ground shadow, no rim lights, no colored gels. Identical hair and beard. "
            f"Same identity in every panel: {app}. Differs only in angle: TOP-LEFT front-facing full body eyes at camera; "
            "TOP-RIGHT 3/4 facing camera-right; BOTTOM-LEFT full left profile looking off-left; BOTTOM-RIGHT 3/4 from behind over-the-shoulder. "
            "Magazine fashion model sheet composition, thin clean grid lines. The four panels MUST look like consecutive shots from one session: "
            "same wardrobe, backdrop, lighting, character; only angle differs. Absolutely no text, no captions, no watermarks, no logos, "
            "no UI elements, no phone, no device, no screen, no social media overlays in any panel.")


# six poses par planche, dans l'ordre de lecture ; la main active est toujours à gauche de l'image
POSES = (("tient", "one hand (on the left side of the image) holds a plain black smartphone upright at chest height, its back to the camera, warm friendly smile, eyes at camera"),
         ("oreille", "one hand (on the left side of the image) holds a plain black smartphone against the ear, phone call, attentive serious face"),
         ("stop", "one hand (on the left side of the image) raised at shoulder height, open palm facing the camera, firm STOP gesture, serious face"),
         ("donne", "one arm (on the left side of the image) extended sideways toward the left, open empty palm up, offering gesture, friendly smile"),
         ("tete", "one hand (on the left side of the image) on the forehead, worried and sad face"),
         ("bas", "both arms relaxed along the body, gentle smile, eyes at camera"))


def prompt_poses(k):
    _, _, _, app, tenue = GENS[k]
    return ("Photorealistic studio photographs, 85mm lens, natural skin texture. The image is a clean 3 columns x 2 rows grid of six equal panels showing the same exact man "
            f"as in the reference casting card: {app}. Same outfit in every panel: {tenue}. Every panel: framed from the hips up, head fully visible with empty space above it, "
            "body centered, hands and arms entirely inside the panel, front view, same scale in all panels, identical plain flat light gray background, identical soft frontal light, no shadow on the background. "
            "Exactly two arms and five fingers per hand. " + " ".join(f"PANEL {i} ({'top' if i < 4 else 'bottom'} row, {('left', 'middle', 'right')[(i - 1) % 3]}): {d}."
                                                                      for i, (_, d) in enumerate(POSES, 1))
            + " Thin clean grid lines. No text, no captions, no watermarks, no logos.")


def fiche(k):
    nom, role, voix, app, tenue = GENS[k]
    (ICI / k).mkdir(exist_ok=True)
    (ICI / k / "persona.md").write_text(
        f"# {nom} (`{k}`)\n\n**الدور:** {role}\n\n**الهدرة:** {voix}\n\n## Apparence figée (à recopier dans chaque prompt)\n\n{app}.\n\n"
        f"## Tenue\n\n{tenue}.\n\n## Prompt du casting ({MODELE}, 9:16)\n\n{prompt(k)}\n", encoding="utf-8")


def image(k, nom="casting"):
    but = ICI / k / f"{nom}.png"
    if but.exists():
        return print(k, nom, ": déjà fait")
    if nom == "poses":
        p, plus = prompt_poses(k), ["-i", str(ICI / k / "casting.png"), "--aspect-ratio", "16:9"]
        essais = (["--resolution", "2K"], [])                # 2K si le prix reste sous MAX_POSES, sinon taille normale
        lim = MAX_POSES
    else:
        p, plus, essais, lim = prompt(k), ["--aspect-ratio", "9:16"], ([],), MAX
    for e in essais:
        r = subprocess.run(["gen-ai", "generate", "-m", MODELE, "-p", p, *plus, *e, "--max-cost", lim, "--json", "--no-input"], capture_output=True, text=True)
        u = re.search(r'https?://[^"\s]+', r.stdout) if not r.returncode else None
        if u:
            break
        msg = r.stdout + r.stderr
        print(k, nom, e, ": échec\n", msg[-600:])
        if not re.search(r"cost|credit", msg, re.I):         # autre erreur : ne pas relancer, l'image est peut-être déjà payée
            break
    if not u:
        raise SystemExit(1)
    print(k, nom, ":", u[0])                                  # l'adresse reste visible si le téléchargement échoue
    with urllib.request.urlopen(u[0]) as f:
        but.write_bytes(f.read())
    m = ICI / k / "_meta.json"
    t = json.loads(m.read_text(encoding="utf-8")) if m.exists() else {}
    t[nom] = {"model": MODELE, "options": plus[-2:] + e, "prompt": p, "url": u[0]}
    m.write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and (len(a) != 2 or a[0] not in ("--image", "--poses") or a[1] not in (*GENS, "all")):
        raise SystemExit(__doc__)
    for k in GENS:
        fiche(k)
    print(len(GENS), "fiches")
    for k in (GENS if a[1:] == ["all"] else a[1:]):
        image(k, "poses" if a[0] == "--poses" else "casting")
