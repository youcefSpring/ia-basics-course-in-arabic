void TriNain(int n, int *T) {
    int i = 0;                                  // on compare T[i] et T[i+1]
    while (i < n - 1) {
        if (T[i] <= T[i + 1]) i++;              // dans l'ordre : on avance
        else {
            int t = T[i]; T[i] = T[i + 1]; T[i + 1] = t;
            if (i > 0) i--; else i++;           // on recule, sauf au début
        }
    }
}
