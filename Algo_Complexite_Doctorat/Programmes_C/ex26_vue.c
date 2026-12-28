// i passe avant j si son abscisse est plus petite, ou si, à abscisse
// égale, sa profondeur est plus petite
static bool avant(Info i, Info j) {
    return i.x < j.x || (i.x == j.x && i.prof < j.prof);
}

void TriFusion(Info *t, Info *aux, int g, int d) {  // tri stable, de g à d
    if (g >= d) return;
    int m = (g + d) / 2, i = g, j = m + 1;
    TriFusion(t, aux, g, m);
    TriFusion(t, aux, m + 1, d);
    for (int k = g; k <= d; k++)                    // à égalité : la gauche d'abord
        if (j > d || (i <= m && !avant(t[j], t[i]))) aux[k] = t[i++];
        else aux[k] = t[j++];
    for (int k = g; k <= d; k++) t[k] = aux[k];
}

void VueParLeBas(Noeud *A) {
    static File F, aux;
    F.n = 0;
    CreerFile(A, 0, 0, &F);
    TriFusion(F.t, aux.t, 0, F.n - 1);
    for (int k = 0; k < F.n; k++)                   // le dernier de chaque abscisse
        if (k == F.n - 1 || F.t[k].x != F.t[k + 1].x)
            printf("%d ", F.t[k].val);
}
