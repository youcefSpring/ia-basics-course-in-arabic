#include <stdio.h>
#include <math.h>

/* Débit maximum d'un canal : Nyquist (sans bruit) et Shannon (avec bruit). */
int main(void)
{
    double B = 3000.0;                          /* bande passante : 3000 Hz */

    for (int V = 2; V <= 8; V *= 2)             /* V = nombre de niveaux */
        printf("Nyquist, %d niveaux : %6.0f bit/s\n", V, 2 * B * log2(V));

    for (int db = 10; db <= 30; db += 10) {
        double sn = pow(10, db / 10.0);         /* dB -> rapport S/N */
        printf("Shannon, S/N = %2d dB (%4.0f) : %6.0f bit/s\n", db, sn, B * log2(1 + sn));
    }
    return 0;
}
