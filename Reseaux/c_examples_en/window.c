#include <stdio.h>

/* Flow control: stop-and-wait versus sliding window.
   One way takes 1 time unit, so a round trip (RTT) = 2. */
int main(void)
{
    int frames = 8, rtt = 2;
    for (int w = 1; w <= 4; w *= 2) {          /* window size */
        int trips = (frames + w - 1) / w;      /* number of round trips */
        printf("Window of %d frame(s): %d round trips -> %2d time units\n",
               w, trips, trips * rtt);
    }
    return 0;
}
