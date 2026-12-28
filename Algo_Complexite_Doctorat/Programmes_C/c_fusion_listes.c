Maillon *Fusion(Maillon *A, Maillon *B) {       // A et B triées
    Maillon tete, *fin = &tete;                 // maillon de départ, provisoire
    while (A != NULL && B != NULL) {
        if (A->val <= B->val) { fin->suiv = A; A = A->suiv; }
        else                  { fin->suiv = B; B = B->suiv; }
        fin = fin->suiv;
    }
    fin->suiv = (A != NULL) ? A : B;            // le reste est déjà trié
    return tete.suiv;
}
