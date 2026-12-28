#define N 100                                   // au plus N clauses
#define M 100                                   // au plus M variables
// C[i][j] = 1 si p_j est dans la clause i, -1 si c'est non p_j, 0 sinon
bool validation_s(int n, int m, int C[N][M], const bool *e) {
    for (int i = 0; i < n; i++) {               // chaque clause
        bool ok = false;
        for (int j = 0; j < m && !ok; j++)      // cherche un littéral vrai
            ok = (C[i][j] == 1 && e[j]) || (C[i][j] == -1 && !e[j]);
        if (!ok) return false;                  // une clause fausse suffit
    }
    return true;
}
