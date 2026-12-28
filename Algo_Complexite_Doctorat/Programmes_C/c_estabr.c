// toutes les clés doivent être strictement entre min et max
bool EstABR(Noeud *a, long min, long max) {
    if (a == NULL) return true;
    if (a->val <= min || a->val >= max) return false;
    return EstABR(a->g, min, a->val) && EstABR(a->d, a->val, max);
}
