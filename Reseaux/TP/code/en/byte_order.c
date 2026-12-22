/* byte_order.c: see the byte order of a number in memory */
#include <stdio.h>
#include <arpa/inet.h>   /* htons, htonl */

void show(const char *name, const void *addr, int size) {
    const unsigned char *b = addr;         /* read memory byte by byte */
    printf("%-14s :", name);
    for (int i = 0; i < size; i++) printf(" %02X", b[i]);
    printf("\n");
}

int main(void) {
    unsigned short port = 8080;            /* 8080 = 0x1F90 */
    unsigned short net_port = htons(port);
    printf("port = %u (0x%04X)\n", port, port);
    show("in PC memory", &port, 2);
    show("after htons", &net_port, 2);
    printf("ntohs(...) = %u\n", ntohs(net_port));
    return 0;
}
