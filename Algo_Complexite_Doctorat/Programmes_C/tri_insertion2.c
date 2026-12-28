// position du premier élément > x dans T[0..i-1] trié (i s'il n'y en a pas)
int Dichotomie(const int *T, int i, int x) {
    int d = 0, f = i;                       // la réponse est entre d et f
    while (d < f) {
        int m = (d + f) / 2;
        if (T[m] <= x) d = m + 1;           // la réponse est après m
        else f = m;                         // la réponse est m ou avant
    }
    return d;
}

void Tri_insertion2(int n, int *T) {
    for (int i = 1; i < n; i++) {
        int x = T[i];
        int j = Dichotomie(T, i, x);        // log2(i) comparaisons environ
        for (int k = i; k > j; k--) T[k] = T[k - 1];    // jusqu'à i décalages
        T[j] = x;
    }
}
