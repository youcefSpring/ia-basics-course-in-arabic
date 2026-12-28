void InsererTas(int *A, int *n, int x) {        // A a au moins une place libre
    int i = ++*n;                               // nouvelle feuille
    while (i > 1 && A[i / 2] < x) {             // père trop petit
        A[i] = A[i / 2];                        // il descend
        i /= 2;
    }
    A[i] = x;
}
