void Infixe(Noeud *a, int *T, int *k) {         // *k : prochaine case libre
    if (a == NULL) return;
    Infixe(a->g, T, k);                         // les plus petits d'abord
    T[(*k)++] = a->val;
    Infixe(a->d, T, k);                         // puis les plus grands
}
