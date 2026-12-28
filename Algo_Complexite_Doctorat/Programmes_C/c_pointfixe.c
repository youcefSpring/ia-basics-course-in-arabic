int PointFixe(int n, const int *T) {            // T[1..n], entiers distincts, triés
    int g = 1, d = n;
    while (g <= d) {
        int m = (g + d) / 2;
        if (T[m] == m) return m;
        if (T[m] < m) g = m + 1;                // tout est trop petit à gauche
        else d = m - 1;                         // tout est trop grand à droite
    }
    return 0;                                   // pas de point fixe
}
