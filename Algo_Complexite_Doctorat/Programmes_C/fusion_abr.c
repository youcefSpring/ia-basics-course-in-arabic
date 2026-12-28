// arbre équilibré avec les valeurs T[g..d], déjà triées
Noeud *Construire(const int *T, int g, int d) {
    if (g > d) return NULL;
    int m = (g + d) / 2;                        // le milieu devient la racine
    Noeud *a = malloc(sizeof *a);
    a->val = T[m];
    a->g = Construire(T, g, m - 1);
    a->d = Construire(T, m + 1, d);
    return a;
}
