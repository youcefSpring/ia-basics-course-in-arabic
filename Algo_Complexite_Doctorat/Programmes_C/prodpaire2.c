void ProduitMax2(int n, int *T, int *a, int *b) {
    TriFusionInt(n, T);
    long grands = (long)T[n - 1] * T[n - 2];    // les deux plus grands
    long petits = (long)T[0] * T[1];            // les deux plus petits (deux négatifs ?)
    if (grands >= petits) { *a = T[n - 1]; *b = T[n - 2]; }
    else { *a = T[0]; *b = T[1]; }
}
