/* longest_prefix.c: choose the route like a router (longest prefix match) */
#include <stdio.h>
#include <stdint.h>

/* A route: network, mask length (/n), next hop, interface */
typedef struct { const char *net; int n; const char *hop; const char *iface; } Route;

Route table[] = {
    {"0.0.0.0",     0,  "192.168.1.1", "eth0"},   /* default route */
    {"10.0.0.0",    8,  "192.168.1.2", "eth0"},
    {"10.20.0.0",   16, "192.168.1.3", "eth0"},
    {"10.20.30.0",  24, "direct",      "eth1"},
    {"192.168.1.0", 24, "direct",      "eth0"},
};
int nb = sizeof table / sizeof table[0];

/* "10.20.30.7" -> a 32-bit integer */
uint32_t ip_to_int(const char *s) {
    unsigned a, b, c, d;
    sscanf(s, "%u.%u.%u.%u", &a, &b, &c, &d);
    return (a << 24) | (b << 16) | (c << 8) | d;
}

/* mask /n: n bits set to 1 on the left (careful: /0 gives 0) */
uint32_t mask(int n) { return n == 0 ? 0 : 0xFFFFFFFFu << (32 - n); }

void lookup(const char *dest) {
    uint32_t ip = ip_to_int(dest);
    int best = -1;
    for (int i = 0; i < nb; i++) {
        uint32_t m = mask(table[i].n);
        if ((ip & m) == (ip_to_int(table[i].net) & m))         /* the route matches */
            if (best < 0 || table[i].n > table[best].n)        /* and is more precise */
                best = i;
    }
    Route r = table[best];
    char pref[20];
    snprintf(pref, sizeof pref, "%s/%d", r.net, r.n);
    printf("%-13s -> %-15s via %-11s (%s)\n", dest, pref, r.hop, r.iface);
}

int main(void) {
    lookup("10.20.30.7");
    lookup("10.20.99.1");
    lookup("10.5.6.7");
    lookup("192.168.1.50");
    lookup("8.8.8.8");
    return 0;
}
