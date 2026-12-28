void TriBullesListe(Maillon *L) {
    bool echange = true;
    Maillon *fin = NULL;                        // à partir de fin, tout est rangé
    while (echange) {
        echange = false;
        Maillon *p;
        for (p = L; p != NULL && p->suiv != fin; p = p->suiv)
            if (p->val > p->suiv->val) {
                int t = p->val; p->val = p->suiv->val; p->suiv->val = t;
                echange = true;
            }
        fin = p;                                // le plus grand est arrivé à sa place
    }
}
