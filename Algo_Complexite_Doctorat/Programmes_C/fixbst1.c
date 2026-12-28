void Remettre(Noeud *a, const int *T, int *k) { // écrit T dans l'arbre, en infixe
    if (a == NULL) return;
    Remettre(a->g, T, k);
    a->val = T[(*k)++];
    Remettre(a->d, T, k);
}

void FixBST(Noeud *a, int *T) {                 // T : au moins n cases
    int n = 0, k = 0;
    Infixe(a, T, &n);                           // les clés, presque triées
    TriFusionInt(n, T);                         // O(n log n)
    Remettre(a, T, &k);                         // les clés dans le bon ordre
}
