int col[20];                                    // col[l] : colonne de la dame l

bool possible(int l, int c) {                   // la case (l, c) est-elle libre ?
    for (int k = 0; k < l; k++)
        if (col[k] == c || abs(col[k] - c) == l - k) return false;
    return true;
}

int Reines(int l, int n) {                      // rend le nombre de solutions
    if (l == n) return 1;                       // toutes les dames sont posées
    int nb = 0;
    for (int c = 0; c < n; c++)
        if (possible(l, c)) {                   // sinon : branche coupée
            col[l] = c;
            nb += Reines(l + 1, n);
        }
    return nb;
}
