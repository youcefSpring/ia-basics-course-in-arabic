#include <stdio.h>
#include <math.h>

/* Digitise a signal: sample, quantise on 3 bits, encode. */
int main(void)
{
    const double PI = 3.14159265358979;
    double f = 1.0;        /* signal frequency: 1 Hz */
    double fs = 8.0;       /* sampling frequency: 8 Hz (>= 2 f) */
    int levels = 8;        /* 3 bits -> 2^3 = 8 levels */

    printf(" n   t(s)    value  level  code\n");
    for (int n = 0; n < 8; n++) {
        double t = n / fs;                       /* time of the measure */
        double v = sin(2 * PI * f * t);          /* value between -1 and +1 */
        int q = (int)lround((v + 1) / 2 * (levels - 1)); /* level 0..7 */
        printf("%2d  %5.3f  %6.3f    %d     %d%d%d\n", n, t, v, q,
               (q >> 2) & 1, (q >> 1) & 1, q & 1);
    }
    return 0;
}
