int degre(int n, int A[n][n], int v) {          // version itérative
    int d = 0;
    for (int j = 0; j < n; j++) d += A[v][j];   // une arête compte 1
    return d;
}

int degreRec(int n, int A[n][n], int v, int k) {    // premier appel : k = n
    if (k == 0) return 0;                       // plus de colonne
    return A[v][k - 1] + degreRec(n, A, v, k - 1);
}
