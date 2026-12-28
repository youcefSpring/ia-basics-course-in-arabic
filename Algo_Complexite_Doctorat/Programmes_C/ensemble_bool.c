// E[v] vaut true si v est dans l'ensemble, pour v de 1 à k
bool Recherche(const bool *E, int x) { return E[x]; }

int Successeur(const bool *E, int k, int x) {   // plus petit élément > x
    for (int v = x + 1; v <= k; v++) if (E[v]) return v;
    return 0;                                   // 0 : il n'y en a pas
}

int Predecesseur(const bool *E, int x) {        // plus grand élément < x
    for (int v = x - 1; v >= 1; v--) if (E[v]) return v;
    return 0;
}
