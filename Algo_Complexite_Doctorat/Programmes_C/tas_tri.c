void TriTas(int *A, int n) {
    ConstruireTas(A, n);
    for (int k = n; k > 1; k--) {
        int t = A[1]; A[1] = A[k]; A[k] = t;    // le maximum va à la fin
        Entasser(A, k - 1, 1);                  // on répare le reste
    }
}
