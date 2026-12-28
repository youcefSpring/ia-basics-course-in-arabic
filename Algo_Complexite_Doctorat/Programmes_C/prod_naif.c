typedef struct { int i, j; double p; } Res;     // indices et produit

Res ProduitNaif(int n, const double *T) {
    Res r = {0, 0, T[0]};
    for (int i = 0; i < n; i++) {
        double p = 1;
        for (int j = i; j < n; j++) {
            p *= T[j];                          // p = T[i] * ... * T[j]
            if (p > r.p) r = (Res){i, j, p};
        }
    }
    return r;
}
