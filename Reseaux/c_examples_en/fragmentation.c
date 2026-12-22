#include <stdio.h>

int main(void)
{
    int total = 4000;             /* size of the IP packet (header included) */
    int header = 20;              /* IPv4 header without options             */
    int mtu = 1500;               /* largest packet Ethernet accepts         */

    int data = total - header;                 /* 3980 bytes to send   */
    int per_fragment = (mtu - header) / 8 * 8; /* multiple of 8 : 1480 */
    int offset = 0;                            /* in bytes             */

    printf("Frag     Data  Offset(x8)  MF\n");
    for (int n = 1; data > 0; n++) {
        int part = data > per_fragment ? per_fragment : data;
        data -= part;
        printf("%4d  %7d  %10d  %2d\n", n, part, offset / 8, data > 0);
        offset += part;
    }
    return 0;
}
