// Coupe L en deux : L garde la première moitié, *B reçoit la seconde
void Split(Maillon *L, Maillon **B) {
    *B = NULL;
    if (L == NULL) return;
    Maillon *lent = L, *rapide = L->suiv;
    while (rapide != NULL && rapide->suiv != NULL) {
        lent = lent->suiv;                  // avance de 1
        rapide = rapide->suiv->suiv;        // avance de 2
    }
    *B = lent->suiv;                        // début de la seconde moitié
    lent->suiv = NULL;                      // on coupe le lien
}
