void fusion_rec(int *T, int *aux, int g, int d) {
    if (g >= d) return;                         // une case : déjà triée
    int m = (g + d) / 2, i = g, j = m + 1;
    fusion_rec(T, aux, g, m);                   // 1. trier la gauche
    fusion_rec(T, aux, m + 1, d);               // 2. trier la droite
    for (int k = g; k <= d; k++)                // 3. prendre le plus petit des deux
        if (j > d || (i <= m && T[i] <= T[j])) aux[k] = T[i++];
        else aux[k] = T[j++];
    for (int k = g; k <= d; k++) T[k] = aux[k]; // recopier
}

void TriFusionInt(int n, int *T) {
    int *aux = malloc(n * sizeof *aux);
    fusion_rec(T, aux, 0, n - 1);
    free(aux);
}
