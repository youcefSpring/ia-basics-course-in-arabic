void Largeur(int n, int A[n][n], int s, int *dist) {
    int file[n], tete = 0, fin = 0;
    for (int v = 0; v < n; v++) dist[v] = -1;   // -1 : pas encore vu
    dist[s] = 0; file[fin++] = s;
    while (tete < fin) {
        int u = file[tete++];                   // le plus ancien
        for (int v = 0; v < n; v++)
            if (A[u][v] && dist[v] == -1) {
                dist[v] = dist[u] + 1;          // une arête de plus
                file[fin++] = v;
            }
    }
}
