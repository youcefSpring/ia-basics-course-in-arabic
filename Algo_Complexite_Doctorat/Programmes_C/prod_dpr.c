Res ProduitDPR(const double *T, int g, int d) {
    if (g == d) return (Res){g, g, T[g]};       // une seule case
    int m = (g + d) / 2;
    Res a = ProduitDPR(T, g, m);                // tout à gauche
    Res b = ProduitDPR(T, m + 1, d);            // tout à droite
    // à cheval : meilleur produit qui finit en m, meilleur qui commence en m+1
    int i0 = m, j0 = m + 1;
    double p = 1, mg = -1, md = -1;
    for (int i = m; i >= g; i--) { p *= T[i]; if (p > mg) { mg = p; i0 = i; } }
    p = 1;
    for (int j = m + 1; j <= d; j++) { p *= T[j]; if (p > md) { md = p; j0 = j; } }
    Res c = {i0, j0, mg * md};
    if (a.p >= b.p && a.p >= c.p) return a;     // le meilleur des trois
    return b.p >= c.p ? b : c;
}
