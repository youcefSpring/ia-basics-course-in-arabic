#include <stdio.h>

#define N 5
#define INF 999

int main(void)
{
    const char nom[N] = {'A', 'B', 'C', 'D', 'E'};
    /* cout[i][j] : cout du lien entre deux routeurs (0 = pas de lien) */
    int cout[N][N] = {
        /*        A  B  C  D  E */
        /* A */ { 0, 2, 5, 0, 0 },
        /* B */ { 2, 0, 1, 4, 0 },
        /* C */ { 5, 1, 0, 1, 6 },
        /* D */ { 0, 4, 1, 0, 2 },
        /* E */ { 0, 0, 6, 2, 0 },
    };
    int dist[N], prec[N], fini[N] = {0};

    for (int i = 0; i < N; i++) { dist[i] = INF; prec[i] = -1; }
    dist[0] = 0;                                   /* depart : A */

    for (int tour = 0; tour < N; tour++) {
        int u = -1;                                /* le plus proche non fini */
        for (int i = 0; i < N; i++)
            if (!fini[i] && (u == -1 || dist[i] < dist[u])) u = i;
        fini[u] = 1;
        for (int v = 0; v < N; v++)                /* ameliorer les voisins */
            if (cout[u][v] && dist[u] + cout[u][v] < dist[v]) {
                dist[v] = dist[u] + cout[u][v];
                prec[v] = u;
            }
    }

    for (int i = 1; i < N; i++) {
        printf("A -> %c : cout %d, chemin ", nom[i], dist[i]);
        int pile[N], k = 0;
        for (int v = i; v != -1; v = prec[v]) pile[k++] = v;
        while (k > 0) printf("%c ", nom[pile[--k]]);
        printf("\n");
    }
    return 0;
}
