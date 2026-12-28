int Chercher(const int *A, int n, int i, int x) {   // premier appel : i = 1
    if (i > n || A[i] < x) return 0;            // sous A[i], tout est encore plus petit
    if (A[i] == x) return i;
    int p = Chercher(A, n, 2 * i, x);           // fils gauche
    return p ? p : Chercher(A, n, 2 * i + 1, x);
}
