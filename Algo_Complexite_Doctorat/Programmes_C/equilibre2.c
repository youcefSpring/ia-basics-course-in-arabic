typedef struct { int cle, donnee; } Couple;

int LongMaxLineaire(int n, const int *T) {
    Couple *A = malloc((n + 1) * sizeof *A), *B = malloc((n + 1) * sizeof *B);
    int *nb = calloc(2 * n + 2, sizeof *nb);
    A[0] = (Couple){0, -1};                     // somme vide, avant la case 0
    for (int k = 0; k < n; k++) A[k + 1] = (Couple){A[k].cle + T[k], k};
    // tri par comptage : les clés vont de -n à n
    for (int k = 0; k <= n; k++) nb[A[k].cle + n + 1]++;
    for (int c = 1; c < 2 * n + 2; c++) nb[c] += nb[c - 1];     // places de départ
    for (int k = 0; k <= n; k++) B[nb[A[k].cle + n]++] = A[k];
    // dans un groupe de même clé : dernier indice - premier indice
    int L = 0, debut = 0;
    for (int k = 1; k <= n; k++) {
        if (B[k].cle != B[debut].cle) debut = k;        // nouveau groupe
        if (B[k].donnee - B[debut].donnee > L) L = B[k].donnee - B[debut].donnee;
    }
    free(A); free(B); free(nb);
    return L;
}
