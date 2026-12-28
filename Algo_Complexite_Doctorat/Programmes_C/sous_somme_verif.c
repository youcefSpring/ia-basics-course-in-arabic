// choix[i] = 1 si E[i] est pris
bool Verifier(int n, const int *E, const bool *choix, long t) {
    long s = 0;
    for (int i = 0; i < n; i++)
        if (choix[i]) s += E[i];
    return s == t;
}
