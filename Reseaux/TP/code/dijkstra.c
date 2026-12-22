/* dijkstra.c : plus courts chemins depuis ENSB et table de routage */
#include <stdio.h>
#include <limits.h>

#define N 5
const char *nom[N] = {"ENSB", "Alger", "Blida", "Oran", "Constantine"};

/* coût des liens (0 = pas de lien) : par ex. un délai en ms */
int cout[N][N] = {
    /*            ENSB Alger Blida Oran Const */
    /* ENSB  */ {  0,   2,    1,   0,   0 },
    /* Alger */ {  2,   0,    4,   7,   5 },
    /* Blida */ {  1,   4,    0,   6,   0 },
    /* Oran  */ {  0,   7,    6,   0,   9 },
    /* Const */ {  0,   5,    0,   9,   0 },
};

int main(void) {
    int dist[N], pere[N], fini[N] = {0};
    for (int i = 0; i < N; i++) { dist[i] = INT_MAX; pere[i] = -1; }
    dist[0] = 0;                                     /* départ : ENSB */

    for (int tour = 0; tour < N; tour++) {
        int u = -1;                                  /* 1. le plus proche non fini */
        for (int i = 0; i < N; i++)
            if (!fini[i] && dist[i] != INT_MAX && (u < 0 || dist[i] < dist[u])) u = i;
        if (u < 0) break;
        fini[u] = 1;
        for (int v = 0; v < N; v++)                  /* 2. relâcher ses voisins */
            if (cout[u][v] && !fini[v] && dist[u] + cout[u][v] < dist[v]) {
                dist[v] = dist[u] + cout[u][v];
                pere[v] = u;
            }
    }

    printf("Table de routage du routeur ENSB\n");
    printf("%-12s %-6s %-12s %s\n", "Destination", "Cout", "Prochain", "Chemin");
    for (int d = 1; d < N; d++) {
        int ch[N], k = 0;
        for (int x = d; x != -1; x = pere[x]) ch[k++] = x;   /* remonter les pères */
        printf("%-12s %-6d %-12s ", nom[d], dist[d], nom[ch[k - 2]]);
        for (int i = k - 1; i >= 0; i--) printf("%s%s", nom[ch[i]], i ? " > " : "\n");
    }
    return 0;
}
