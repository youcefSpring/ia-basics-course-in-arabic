#include <stdio.h>

int main(void)
{
    int cwnd = 1;          /* fenetre de congestion (en segments) */
    int seuil = 16;        /* ssthresh                             */

    for (int rtt = 1; rtt <= 14; rtt++) {
        const char *phase = cwnd < seuil ? "demarrage lent" : "evitement";
        printf("RTT %2d : cwnd = %2d  (%s)\n", rtt, cwnd, phase);

        if (rtt == 9) {                 /* une perte est detectee */
            seuil = cwnd / 2;           /* on divise par 2        */
            cwnd = seuil;
            printf("        perte ! seuil = %d\n", seuil);
        } else if (cwnd < seuil) {
            cwnd *= 2;                  /* croissance exponentielle */
            if (cwnd > seuil) cwnd = seuil;
        } else {
            cwnd += 1;                  /* croissance lineaire */
        }
    }
    return 0;
}
