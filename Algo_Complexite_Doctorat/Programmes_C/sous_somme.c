// peut-on atteindre t avec les éléments E[i], ..., E[n-1] ?
bool SousSomme(int n, const int *E, int i, long t, bool *choix) {
    if (t == 0) {                               // cible atteinte
        for (int k = i; k < n; k++) choix[k] = false;
        return true;
    }
    if (i == n || t < 0) return false;          // plus rien à prendre, ou dépassé
    choix[i] = true;                            // essai 1 : on prend E[i]
    if (SousSomme(n, E, i + 1, t - E[i], choix)) return true;
    choix[i] = false;                           // essai 2 : on ne le prend pas
    return SousSomme(n, E, i + 1, t, choix);
}
