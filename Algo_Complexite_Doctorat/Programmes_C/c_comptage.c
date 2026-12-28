void TriComptage(int n, int *T, int k) {        // valeurs de 0 à k
    int *nb = calloc(k + 1, sizeof *nb);        // que des zéros
    for (int i = 0; i < n; i++) nb[T[i]]++;     // combien de fois chaque valeur ?
    int i = 0;
    for (int v = 0; v <= k; v++)
        while (nb[v]-- > 0) T[i++] = v;         // on réécrit dans l'ordre
    free(nb);
}
