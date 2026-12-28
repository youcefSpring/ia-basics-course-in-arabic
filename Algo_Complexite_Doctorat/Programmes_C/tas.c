// tas dans A[1..n] : les fils de i sont 2i et 2i+1
void Entasser(int *A, int n, int i) {           // fait descendre A[i]
    while (2 * i <= n) {                        // tant que i n'est pas une feuille
        int f = 2 * i;                          // fils gauche
        if (f < n && A[f + 1] > A[f]) f++;      // le plus grand des deux fils
        if (A[i] >= A[f]) return;               // le père est à sa place
        int t = A[i]; A[i] = A[f]; A[f] = t;
        i = f;                                  // on continue plus bas
    }
}

void ConstruireTas(int *A, int n) {
    for (int i = n / 2; i >= 1; i--) Entasser(A, n, i);     // du dernier père à la racine
}
