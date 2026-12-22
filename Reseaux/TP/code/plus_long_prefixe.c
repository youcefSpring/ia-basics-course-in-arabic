/* plus_long_prefixe.c : choisir la route comme un routeur (plus long préfixe) */
#include <stdio.h>
#include <stdint.h>

/* Une route : réseau, longueur du masque (/n), prochain saut, interface */
typedef struct { const char *reseau; int n; const char *saut; const char *iface; } Route;

Route table[] = {
    {"0.0.0.0",     0,  "192.168.1.1", "eth0"},   /* route par défaut */
    {"10.0.0.0",    8,  "192.168.1.2", "eth0"},
    {"10.20.0.0",   16, "192.168.1.3", "eth0"},
    {"10.20.30.0",  24, "direct",      "eth1"},
    {"192.168.1.0", 24, "direct",      "eth0"},
};
int nb = sizeof table / sizeof table[0];

/* "10.20.30.7" -> un entier de 32 bits */
uint32_t ip_en_entier(const char *s) {
    unsigned a, b, c, d;
    sscanf(s, "%u.%u.%u.%u", &a, &b, &c, &d);
    return (a << 24) | (b << 16) | (c << 8) | d;
}

/* masque /n : n bits à 1 à gauche (attention : /0 donne 0) */
uint32_t masque(int n) { return n == 0 ? 0 : 0xFFFFFFFFu << (32 - n); }

void chercher(const char *dest) {
    uint32_t ip = ip_en_entier(dest);
    int meilleure = -1;
    for (int i = 0; i < nb; i++) {
        uint32_t m = masque(table[i].n);
        if ((ip & m) == (ip_en_entier(table[i].reseau) & m))      /* la route correspond */
            if (meilleure < 0 || table[i].n > table[meilleure].n)  /* et elle est plus précise */
                meilleure = i;
    }
    Route r = table[meilleure];
    char pref[20];
    snprintf(pref, sizeof pref, "%s/%d", r.reseau, r.n);
    printf("%-13s -> %-15s via %-11s (%s)\n", dest, pref, r.saut, r.iface);
}

int main(void) {
    chercher("10.20.30.7");
    chercher("10.20.99.1");
    chercher("10.5.6.7");
    chercher("192.168.1.50");
    chercher("8.8.8.8");
    return 0;
}
