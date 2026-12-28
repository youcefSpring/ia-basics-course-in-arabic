long SommeA(int n) {                            // O(n^2) : on ajoute 1 par 1
    long s = 0;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= i; j++) s++;
    return s;
}

long SommeB(int n) {                            // O(n) : on ajoute i d'un coup
    long s = 0;
    for (int i = 1; i <= n; i++) s += i;
    return s;
}

long SommeC(int n) { return (long)n * (n + 1) / 2; }    // O(1) : la formule
