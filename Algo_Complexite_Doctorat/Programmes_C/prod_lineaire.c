Res ProduitLineaire(int n, const double *T) {
    Res r = {0, 0, T[0]};
    double p = T[0]; int i = 0;                 // meilleur produit finissant en j
    for (int j = 1; j < n; j++) {
        if (p < 1) { p = T[j]; i = j; }         // le passé fait baisser : on repart
        else p *= T[j];                         // le passé aide : on le garde
        if (p > r.p) r = (Res){i, j, p};
    }
    return r;
}
