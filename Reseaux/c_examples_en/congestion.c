#include <stdio.h>

int main(void)
{
    int cwnd = 1;          /* congestion window (in segments) */
    int ssthresh = 16;     /* threshold                       */

    for (int rtt = 1; rtt <= 14; rtt++) {
        const char *phase = cwnd < ssthresh ? "slow start" : "avoidance";
        printf("RTT %2d : cwnd = %2d  (%s)\n", rtt, cwnd, phase);

        if (rtt == 9) {                 /* a loss is detected */
            ssthresh = cwnd / 2;        /* divide by 2        */
            cwnd = ssthresh;
            printf("        loss! ssthresh = %d\n", ssthresh);
        } else if (cwnd < ssthresh) {
            cwnd *= 2;                  /* exponential growth */
            if (cwnd > ssthresh) cwnd = ssthresh;
        } else {
            cwnd += 1;                  /* linear growth */
        }
    }
    return 0;
}
