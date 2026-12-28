void EcartMin(int n, int *T, int *a, int *b) {
    TriFusionInt(n, T);                         // O(n log n)
    *a = T[0]; *b = T[1];
    for (int i = 1; i < n - 1; i++)             // seulement les voisins
        if (T[i + 1] - T[i] < *b - *a) { *a = T[i]; *b = T[i + 1]; }
}
