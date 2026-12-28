void MaxMin(const int *T, int g, int d, int *mx, int *mn) {
    if (d - g <= 1) {                           // une ou deux cases : 1 comparaison
        if (T[g] < T[d]) { *mx = T[d]; *mn = T[g]; }
        else { *mx = T[g]; *mn = T[d]; }
        return;
    }
    int m = (g + d) / 2, mx2, mn2;
    MaxMin(T, g, m, mx, mn);                    // à gauche
    MaxMin(T, m + 1, d, &mx2, &mn2);            // à droite
    if (mx2 > *mx) *mx = mx2;                   // 2 comparaisons pour réunir
    if (mn2 < *mn) *mn = mn2;
}
