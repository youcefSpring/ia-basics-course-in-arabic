// prec : noeud précédent en infixe ; x et y : les deux noeuds mal placés
void Reperer(Noeud *a, Noeud **prec, Noeud **x, Noeud **y) {
    if (a == NULL) return;
    Reperer(a->g, prec, x, y);
    if (*prec != NULL && (*prec)->val > a->val) {   // une descente
        if (*x == NULL) *x = *prec;             // 1re descente : la grande valeur
        *y = a;                                 // dernière descente : la petite
    }
    *prec = a;
    Reperer(a->d, prec, x, y);
}

void FixBetterBST(Noeud *a) {
    Noeud *prec = NULL, *x = NULL, *y = NULL;
    Reperer(a, &prec, &x, &y);
    if (x != NULL) { int t = x->val; x->val = y->val; y->val = t; }
}
