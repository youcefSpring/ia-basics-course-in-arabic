long NbInversion3(int *T, int *aux, int bi, int bs) {   // compte ET trie
    if (bi >= bs) return 0;
    int m = (bi + bs) / 2, i = bi, j = m + 1;
    long nb = NbInversion3(T, aux, bi, m) + NbInversion3(T, aux, m + 1, bs);
    for (int k = bi; k <= bs; k++)
        if (j > bs || (i <= m && T[i] <= T[j])) aux[k] = T[i++];
        else {
            nb += m - i + 1;        // T[j] passe devant tous ceux qui restent à gauche
            aux[k] = T[j++];
        }
    for (int k = bi; k <= bs; k++) T[k] = aux[k];
    return nb;
}
