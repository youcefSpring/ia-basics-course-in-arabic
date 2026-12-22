/* dijkstra.c: shortest paths from ENSB and routing table */
#include <stdio.h>
#include <limits.h>

#define N 5
const char *name[N] = {"ENSB", "Algiers", "Blida", "Oran", "Constantine"};

/* link costs (0 = no link): e.g. a delay in ms */
int cost[N][N] = {
    /*              ENSB Alg Blida Oran Const */
    /* ENSB    */ {  0,   2,   1,   0,   0 },
    /* Algiers */ {  2,   0,   4,   7,   5 },
    /* Blida   */ {  1,   4,   0,   6,   0 },
    /* Oran    */ {  0,   7,   6,   0,   9 },
    /* Const   */ {  0,   5,   0,   9,   0 },
};

int main(void) {
    int dist[N], parent[N], done[N] = {0};
    for (int i = 0; i < N; i++) { dist[i] = INT_MAX; parent[i] = -1; }
    dist[0] = 0;                                     /* start: ENSB */

    for (int round = 0; round < N; round++) {
        int u = -1;                                  /* 1. the closest one not done */
        for (int i = 0; i < N; i++)
            if (!done[i] && dist[i] != INT_MAX && (u < 0 || dist[i] < dist[u])) u = i;
        if (u < 0) break;
        done[u] = 1;
        for (int v = 0; v < N; v++)                  /* 2. relax its neighbours */
            if (cost[u][v] && !done[v] && dist[u] + cost[u][v] < dist[v]) {
                dist[v] = dist[u] + cost[u][v];
                parent[v] = u;
            }
    }

    printf("Routing table of router ENSB\n");
    printf("%-12s %-6s %-12s %s\n", "Destination", "Cost", "Next hop", "Path");
    for (int d = 1; d < N; d++) {
        int p[N], k = 0;
        for (int x = d; x != -1; x = parent[x]) p[k++] = x;   /* walk back the parents */
        printf("%-12s %-6d %-12s ", name[d], dist[d], name[p[k - 2]]);
        for (int i = k - 1; i >= 0; i--) printf("%s%s", name[p[i]], i ? " > " : "\n");
    }
    return 0;
}
