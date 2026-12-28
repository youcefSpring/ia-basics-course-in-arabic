"""La langue en cours (PL_LANG = fr, en ou ar) et le texte trilingue ⟦français¦anglais¦arabe⟧.
Le français utilise des noms SQL français ; l'anglais ET l'arabe utilisent les noms SQL anglais (dictionnaire MOTS)."""
import os
import re
LANG = os.environ.get("PL_LANG", "fr")

# noms de tables, de colonnes et données : français:anglais (l'ordre ne compte pas, mots entiers)
MOTS = dict(w.split(":") for w in """boutique:shop client:customer clients:customers produit:product produits:products commande:orders commandes:all_orders ligne:order_line abonne:subscriber tranche:price_band
num_client:customer_id num_produit:product_id num_commande:order_id date_commande:order_date nom:name ville:city libelle:label categorie:category prix:price quantite:quantity
email:email telephone:phone prix_min:min_price prix_max:max_price remise:discount categorie_nom:category_name nb_commandes:order_count nb_produits:product_count nb_clients:customer_count
quantite_totale:total_quantity prix_moyen:average_price montant:amount moins_cher:cheapest plus_cher:dearest valeur_stock:stock_value en_promo:on_sale etudiant:student
Alger:Algiers Sétif:Setif Béjaïa:Bejaia Souris:Mouse Clavier:Keyboard Informatique:Computing Téléphonie:Phones Casque:Headset Écouteurs:Earbuds Chargeur:Charger Batterie:Powerbank
achat:purchase num_achat:purchase_id livreur:courier num_livreur:courier_id colis:parcel num_colis:parcel_id poids:weight wilaya:wilaya region:region frais:fee
conversation:conversation num_conversation:conversation_id message:message num_message:message_id texte:text_body auteur:author date_debut:start_date agent:agent num_agent:agent_id modele:model
vendeur:seller num_vendeur:seller_id avis:review note:rating commentaire:comment_text date_avis:review_date fournisseur:supplier num_fournisseur:supplier_id livre:delivers delai:delay_days
depot:warehouse num_depot:warehouse_id stock_depot:warehouse_stock paiement:payment num_paiement:payment_id mode:method coupon:coupon code:code valeur:discount_value
abonnement:plan num_abonnement:plan_id film:film num_film:film_id titre:title duree:duration vue:view_log profil:profile num_profil:profile_id
carte:card especes:cash catalogue:catalog adresse:address reduction:rebate bon_plan:good_deal Écran:Screen Casquette:Cap prix_unitaire:unit_price total:total chef:manager
affiche:show garantie:warranty reponse:reply photo:photo pays:country expediteur:sender note_moyenne:average_rating gros_achat:big_order promo:promo produit_agent:product_agent agent_ia:ai_agent vente:sale nouveau:new_one ancien_prix:old_price produit_audio:audio_product produit_oran:oran_product petit_prix:low_price ventes:sales chiffre:revenue Tapis:Mat bonjour:hello merci:thanks Bien:Good Super:Super""".split())


def noms(s):
    """Traduit les noms SQL (tables, colonnes, données) quand la langue n'est pas le français."""
    if LANG == "fr":
        return s
    return re.sub(r"[A-Za-zÀ-ÖØ-öø-ÿŒœ_][\wÀ-ÖØ-öø-ÿœ]*", lambda m: MOTS.get(m[0], m[0]), s)


def choisir(s, decimaux=True):
    """⟦fr¦en¦ar⟧ -> le texte de la langue ; l'arabe manquant devient l'anglais."""
    def f(m):
        p = m[1].split("¦")
        if len(p) < 2:
            raise SystemExit("une seule langue : " + m[0][:80])
        p += [p[1]] * (3 - len(p))
        return p[{"fr": 0, "en": 1, "ar": 2}[LANG]]
    def g(m):       # un nombre à virgule se lit de gauche à droite, même en arabe
        s = f(m)
        return re.sub(r"(?<![\d.{])\d+\.\d+(?![\d.])(?=[ )،])", lambda n: r"\ltr{" + n[0] + "}", s) if decimaux and LANG == "ar" and s != m[1].split("¦")[1] and not re.search(r"\\ltr\{[^}]*\d\.\d", s) else s
    s = re.sub(r"⟦([^⟦⟧]*)⟧", g, s)
    if "⟦" in s or "⟧" in s:
        raise SystemExit("⟦⟧ mal fermé près de : " + re.search(r".{0,60}[⟦⟧].{0,60}", s)[0])
    return s


def tr(fr, en, ar):
    return {"fr": fr, "en": en, "ar": ar}[LANG]


def rl(fr, en, ar):
    return rf"\RL{{{ar}}}" if LANG == "ar" else tr(fr, en, ar)


OPS = {"σ": r"\sigma", "π": r"\pi", "ρ": r"\rho", "∪": r"\cup", "∩": r"\cap", "−": "-", "×": r"\times", "⋈": r"\bowtie", "÷": r"\div", "⟕": r"\jointg", "⟖": r"\jointd", "⟗": r"\jointf",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "→": r"\rightarrow", "↛": r"\nrightarrow", "≥": r"\geq", "≤": r"\leq", "≠": r"\neq", "⁺": "^{+}", "…": r"\dots", "[": "_{", "]": "}", "{": r"\{", "}": r"\}", "⇒": r"\Rightarrow", "∈": r"\in", "∉": r"\notin", "⊆": r"\subseteq", "∅": r"\emptyset", "~": r"\ ", "%": r"\%"}


def alg(s):
    """Algèbre relationnelle lisible -> LaTeX (sans $) : σ[prix > 3000](produit), client(!num_client, nom), commande(!num_commande, #num_client)."""
    out = ""
    for m in re.finditer(r"'[^']*'|[!#]{0,2}[A-Za-zÀ-ÖØ-öø-ÿŒœ_][\wÀ-ÖØ-öø-ÿœ']*|\s+|.", s):
        t = m[0]
        if t[0] == "'" and len(t) > 1:
            out += r"\text{'" + noms(t[1:-1]) + "'}"
        elif re.match(r"[!#]{0,2}[A-Za-zÀ-ÖØ-öø-ÿŒœ_]", t):
            p, w = t[:len(t) - len(t.lstrip('!#'))], t.lstrip('!#')
            w = r"\mathit{" + noms(w).replace("_", r"\_") + "}"
            out += r"\underline{" + w + "}" if p == "!" else r"\underline{\#" + w + "}" if p == "!#" else r"\#" + w if p == "#" else w
        elif t.isspace():
            out += r"\ "if out[-1:] == "," else " "
        else:
            out += OPS[t] + " " if t in OPS else t
    return out.replace(", ", r",\ ").replace(r",\ \ ", r",\ ")


def gd(s):
    """Un tableau de données reste de gauche à droite, même en arabe."""
    return r"\LR{\setLTR " + s + "}" if LANG == "ar" else s
