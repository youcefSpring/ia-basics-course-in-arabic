#include <stdio.h>

#define N 5
#define INF 999

int main(void)
{
    const char name[N] = {'A', 'B', 'C', 'D', 'E'};
    /* cost[i][j] : cost of the link between two routers (0 = no link) */
    int cost[N][N] = {
        /*        A  B  C  D  E */
        /* A */ { 0, 2, 5, 0, 0 },
        /* B */ { 2, 0, 1, 4, 0 },
        /* C */ { 5, 1, 0, 1, 6 },
        /* D */ { 0, 4, 1, 0, 2 },
        /* E */ { 0, 0, 6, 2, 0 },
    };
    int dist[N], prev[N], done[N] = {0};

    for (int i = 0; i < N; i++) { dist[i] = INF; prev[i] = -1; }
    dist[0] = 0;                                   /* start : A */

    for (int round = 0; round < N; round++) {
        int u = -1;                                /* the closest not done */
        for (int i = 0; i < N; i++)
            if (!done[i] && (u == -1 || dist[i] < dist[u])) u = i;
        done[u] = 1;
        for (int v = 0; v < N; v++)                /* improve the neighbours */
            if (cost[u][v] && dist[u] + cost[u][v] < dist[v]) {
                dist[v] = dist[u] + cost[u][v];
                prev[v] = u;
            }
    }

    for (int i = 1; i < N; i++) {
        printf("A -> %c : cost %d, path ", name[i], dist[i]);
        int stack[N], k = 0;
        for (int v = i; v != -1; v = prev[v]) stack[k++] = v;
        while (k > 0) printf("%c ", name[stack[--k]]);
        printf("\n");
    }
    return 0;
}
