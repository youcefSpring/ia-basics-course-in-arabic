void EcartMax(int n, const int *T, int *a, int *b) {
    *a = *b = T[0];                             // *a : minimum, *b : maximum
    for (int i = 1; i < n; i++) {
        if (T[i] < *a) *a = T[i];
        if (T[i] > *b) *b = T[i];
    }
}
