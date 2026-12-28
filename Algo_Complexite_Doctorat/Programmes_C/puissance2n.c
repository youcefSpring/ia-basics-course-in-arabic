double Puissance(double y, int n) {             // rend y^(2^n)
    for (int i = 1; i <= n; i++) y = y * y;     // l'exposant double à chaque tour
    return y;
}
