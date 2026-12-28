bool PointFixe(int n, const int *A) {           // A[1..n]
    for (int i = 1; i <= n; i++)
        if (A[i] == i) return true;
    return false;
}

long Somme(int n, const int *A) {
    long s = 0;
    for (int i = 1; i <= n; i++) s += A[i];
    return s;
}

long SommeDPR(const int *A, int g, int d) {     // premier appel : 1, n
    if (g > d) return 0;
    if (g == d) return A[g];
    int m = (g + d) / 2;
    return SommeDPR(A, g, m) + SommeDPR(A, m + 1, d);
}
