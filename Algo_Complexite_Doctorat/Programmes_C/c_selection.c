void TriSelection(int n, int *T) {
    for (int i = 0; i < n - 1; i++) {
        int m = i;                              // place du plus petit
        for (int j = i + 1; j < n; j++) if (T[j] < T[m]) m = j;
        int t = T[i]; T[i] = T[m]; T[m] = t;    // il va en position i
    }
}
