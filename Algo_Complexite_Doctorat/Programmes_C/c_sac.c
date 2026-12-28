int SacADos(int n, const int *poids, const int *gain, int B) {
    int V[n + 1][B + 1];                        // V[i][b] : i objets, budget b
    for (int b = 0; b <= B; b++) V[0][b] = 0;   // aucun objet : gain 0
    for (int i = 1; i <= n; i++)
        for (int b = 0; b <= B; b++) {
            V[i][b] = V[i - 1][b];              // choix 1 : sans l'objet i
            if (poids[i - 1] <= b) {            // choix 2 : avec l'objet i
                int avec = gain[i - 1] + V[i - 1][b - poids[i - 1]];
                if (avec > V[i][b]) V[i][b] = avec;
            }
        }
    return V[n][B];
}
