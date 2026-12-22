#include <stdio.h>
#include <stdint.h>
#include <string.h>

/* Write x as a.b.c.d into the text t */
void to_text(char *t, uint32_t x)
{
    sprintf(t, "%u.%u.%u.%u", (x >> 24) & 255, (x >> 16) & 255, (x >> 8) & 255, x & 255);
}

int main(void)
{
    const char *depts[] = {"Computing", "Biology", "Administration", "Wi-Fi"};
    uint32_t base = (192u << 24) | (168 << 16) | (10 << 8);   /* 192.168.10.0/24 */
    int new_prefix = 26;                          /* /24 + 2 bits -> 4 subnets */
    uint32_t size = 1u << (32 - new_prefix);                  /* 64 addresses */

    char t[20];
    printf("Department      Network            Hosts        Broadcast\n");
    for (int i = 0; i < 4; i++) {
        uint32_t network = base + i * size;
        to_text(t, network);
        sprintf(t + strlen(t), "/%d", new_prefix);           /* add "/26" */
        printf("%-15s %-18s .%-3u to .%-3u .%u\n", depts[i], t,
               (network + 1) & 255, (network + size - 2) & 255, (network + size - 1) & 255);
    }
    return 0;
}
