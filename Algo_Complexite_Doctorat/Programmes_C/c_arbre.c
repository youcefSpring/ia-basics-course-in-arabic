int Taille(Noeud *a) {                          // nombre de noeuds
    return a == NULL ? 0 : 1 + Taille(a->g) + Taille(a->d);
}

int Hauteur(Noeud *a) {                         // nombre de niveaux
    if (a == NULL) return 0;
    int g = Hauteur(a->g), d = Hauteur(a->d);
    return 1 + (g > d ? g : d);
}

int Feuilles(Noeud *a) {
    if (a == NULL) return 0;
    if (a->g == NULL && a->d == NULL) return 1;
    return Feuilles(a->g) + Feuilles(a->d);
}
