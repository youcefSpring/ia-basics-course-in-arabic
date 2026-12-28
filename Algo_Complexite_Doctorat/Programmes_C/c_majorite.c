int occurrences(const int *T, int g, int d, int x) {
    int nb = 0;
    for (int i = g; i <= d; i++) if (T[i] == x) nb++;
    return nb;
}

// true si T[g..d] a un élément présent plus de la moitié du temps
bool Majoritaire(const int *T, int g, int d, int *x) {
    if (g == d) { *x = T[g]; return true; }
    int m = (g + d) / 2, c;
    if (Majoritaire(T, g, m, &c) && 2 * occurrences(T, g, d, c) > d - g + 1) {
        *x = c; return true;                    // le gagnant de gauche
    }
    if (Majoritaire(T, m + 1, d, &c) && 2 * occurrences(T, g, d, c) > d - g + 1) {
        *x = c; return true;                    // le gagnant de droite
    }
    return false;
}
