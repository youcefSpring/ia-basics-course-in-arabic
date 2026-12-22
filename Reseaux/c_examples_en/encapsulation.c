#include <stdio.h>
#include <string.h>

/* Each layer adds its header in front of the data of the layer above. */
struct segment { int src_port, dst_port; char data[32]; };       /* layer 4 */
struct packet  { char src_ip[16], dst_ip[16]; struct segment seg; }; /* layer 3 */
struct frame   { char dst_mac[18]; struct packet pkt; int crc; }; /* layer 2 */

int main(void)
{
    struct frame f;
    strcpy(f.pkt.seg.data, "GET /notes");         /* message of the application */
    f.pkt.seg.src_port = 50000;                   /* transport: the ports */
    f.pkt.seg.dst_port = 80;
    strcpy(f.pkt.src_ip, "192.168.1.10");         /* network: the IP addresses */
    strcpy(f.pkt.dst_ip, "193.194.83.10");
    strcpy(f.dst_mac, "08:00:27:3a:5b:7c");       /* link: the MAC address */
    f.crc = 1234;                                 /* + the check code */

    printf("Application : %s\n", f.pkt.seg.data);
    printf("Transport   : [%d -> %d] %s\n", f.pkt.seg.src_port,
           f.pkt.seg.dst_port, f.pkt.seg.data);
    printf("Network     : [%s -> %s] [segment]\n", f.pkt.src_ip, f.pkt.dst_ip);
    printf("Link        : [%s] [packet] [CRC %d]\n", f.dst_mac, f.crc);
    printf("Size of a frame in memory: %zu bytes\n", sizeof f);
    return 0;
}
