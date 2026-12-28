int PlusGrandPremier(int n) {                   // le plus grand premier <= n
    for (int p = n; p > 2; p--) {
        bool premier = true;
        for (int d = 2; d * d <= p && premier; d++)
            if (p % d == 0) premier = false;    // d divise p
        if (premier) return p;
    }
    return n;                                   // n vaut 1 ou 2
}
