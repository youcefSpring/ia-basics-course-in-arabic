bool IsDominantSet(int n, int A[n][n], int m, const int *D) {
    for (int v = 0; v < n; v++) {
        bool ok = false;
        for (int k = 0; k < m && !ok; k++)      // v est dans D, ou voisin de D[k]
            ok = (D[k] == v) || A[v][D[k]] == 1;
        if (!ok) return false;                  // un sommet non dominé suffit
    }
    return true;
}
