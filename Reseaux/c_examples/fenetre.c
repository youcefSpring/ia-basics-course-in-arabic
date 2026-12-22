#include <stdio.h>

/* Contrôle de flux : envoyer et attendre (stop-and-wait) contre fenêtre glissante.
   Un aller simple dure 1 unité de temps, donc un aller-retour (RTT) = 2. */
int main(void)
{
    int trames = 8, rtt = 2;
    for (int w = 1; w <= 4; w *= 2) {          /* taille de la fenêtre */
        int tours = (trames + w - 1) / w;      /* nombre d'allers-retours */
        printf("Fenetre de %d trame(s) : %d allers-retours -> %2d unites de temps\n",
               w, tours, tours * rtt);
    }
    return 0;
}
