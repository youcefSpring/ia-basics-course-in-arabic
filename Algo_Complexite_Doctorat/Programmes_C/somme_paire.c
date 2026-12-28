// T est trié ; rend true s'il existe g < d avec T[g] + T[d] = x
bool SommePaire(int n, const double *T, double x, int *g, int *d) {
    *g = 0;
    *d = n - 1;
    while (*g < *d) {
        double s = T[*g] + T[*d];
        if (s == x) return true;
        if (s < x) (*g)++;                      // trop petit : on augmente
        else (*d)--;                            // trop grand : on diminue
    }
    return false;
}
