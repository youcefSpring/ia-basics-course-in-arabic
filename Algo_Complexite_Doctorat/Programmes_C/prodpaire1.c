void ProduitMax1(int n, const int *T, int *a, int *b) {
    *a = T[0]; *b = T[1];
    for (int i = 0; i < n - 1; i++)
        for (int j = i + 1; j < n; j++)
            if ((long)T[i] * T[j] > (long)*a * *b) { *a = T[i]; *b = T[j]; }
}
