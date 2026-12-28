Maillon *Inverser(Maillon *L) {             // retourne les flèches
    Maillon *prec = NULL;
    while (L != NULL) {
        Maillon *s = L->suiv;               // on garde la suite
        L->suiv = prec;                     // la flèche change de sens
        prec = L;
        L = s;
    }
    return prec;                            // la nouvelle tête
}

void Reorganise(Maillon *L) {
    Maillon *A = L, *B;
    Split(L, &B);                           // 1. couper
    B = Inverser(B);                        // 2. inverser la fin
    while (B != NULL) {                     // 3. intercaler
        Maillon *sa = A->suiv, *sb = B->suiv;
        A->suiv = B;
        B->suiv = sa;
        A = sa;
        B = sb;
    }
}
