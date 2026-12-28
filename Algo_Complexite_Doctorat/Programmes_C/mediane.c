// B et C : n cases chacun, triés ; rend le n-ième plus petit des 2n éléments
int Mediane(const int *B, const int *C, int n) {
    if (n == 1) return B[0] < C[0] ? B[0] : C[0];
    int m = (n - 1) / 2;                        // milieu de chaque tableau
    int k = n / 2;                              // nombre de cases à jeter
    if (B[m] == C[m]) return B[m];
    if (B[m] < C[m]) return Mediane(B + k, C, n - k);   // jeter le début de B
    return Mediane(B, C + k, n - k);                    // jeter le début de C
}
