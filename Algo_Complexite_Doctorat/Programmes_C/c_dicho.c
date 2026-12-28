int Dicho(int n, const int *T, int x) {         // T est trié
    int g = 0, d = n - 1;                       // x est entre g et d, s'il existe
    while (g <= d) {
        int m = g + (d - g) / 2;                // le milieu
        if (T[m] == x) return m;                // trouvé
        if (T[m] < x) g = m + 1;                // x est plus à droite
        else d = m - 1;                         // x est plus à gauche
    }
    return -1;                                  // zone vide : x est absent
}
