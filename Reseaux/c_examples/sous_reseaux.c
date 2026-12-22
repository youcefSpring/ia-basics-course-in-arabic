#include <stdio.h>
#include <stdint.h>
#include <string.h>

/* Ecrire x sous la forme a.b.c.d dans le texte t */
void en_texte(char *t, uint32_t x)
{
    sprintf(t, "%u.%u.%u.%u", (x >> 24) & 255, (x >> 16) & 255, (x >> 8) & 255, x & 255);
}

int main(void)
{
    const char *services[] = {"Informatique", "Biologie", "Administration", "Wi-Fi"};
    uint32_t base = (192u << 24) | (168 << 16) | (10 << 8);   /* 192.168.10.0/24 */
    int nouveau_prefixe = 26;                     /* /24 + 2 bits -> 4 sous-reseaux */
    uint32_t taille = 1u << (32 - nouveau_prefixe);           /* 64 adresses */

    char t[20];
    printf("Service         Reseau             Machines     Diffusion\n");
    for (int i = 0; i < 4; i++) {
        uint32_t reseau = base + i * taille;
        en_texte(t, reseau);
        sprintf(t + strlen(t), "/%d", nouveau_prefixe);      /* ajouter "/26" */
        printf("%-15s %-18s .%-3u a .%-3u  .%u\n", services[i], t,
               (reseau + 1) & 255, (reseau + taille - 2) & 255, (reseau + taille - 1) & 255);
    }
    return 0;
}
