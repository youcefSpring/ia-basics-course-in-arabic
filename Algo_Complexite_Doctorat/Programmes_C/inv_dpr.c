long NbInversion2(const int *T, int bi, int bs) {
    if (bi >= bs) return 0;                     // une case : aucune inversion
    int m = (bi + bs) / 2;
    long nb = NbInversion2(T, bi, m) + NbInversion2(T, m + 1, bs);
    for (int i = bi; i <= m; i++)               // un à gauche, un à droite
        for (int j = m + 1; j <= bs; j++)
            if (T[i] > T[j]) nb++;
    return nb;
}
