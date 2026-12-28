void PermuterColonnes(int n, int m, int M[n][m]) {
    int cmax = 0, cmin = 0;                     // colonnes gagnantes
    long smax = 0, smin = 0;                    // leurs sommes
    for (int j = 0; j < m; j++) {
        long s = 0;
        for (int i = 0; i < n; i++) s += M[i][j];
        if (j == 0 || s > smax) { smax = s; cmax = j; }
        if (j == 0 || s < smin) { smin = s; cmin = j; }
    }
    for (int i = 0; i < n; i++) {               // on échange ligne par ligne
        int t = M[i][cmax]; M[i][cmax] = M[i][cmin]; M[i][cmin] = t;
    }
}
