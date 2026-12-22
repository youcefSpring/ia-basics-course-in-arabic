/* udp_server.c: UDP "echo" server on 127.0.0.1:9000 */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>   /* socket, sockaddr_in, htons, inet_ntoa */

int main(void) {
    int s = socket(AF_INET, SOCK_DGRAM, 0);          /* 1. a UDP socket */
    struct sockaddr_in me = {0};
    me.sin_family = AF_INET;
    me.sin_port = htons(9000);                       /* port in network order */
    me.sin_addr.s_addr = inet_addr("127.0.0.1");
    if (bind(s, (struct sockaddr *)&me, sizeof me) < 0) {   /* 2. reserve the port */
        perror("bind"); return 1;
    }
    printf("UDP server ready on 127.0.0.1:9000\n");
    fflush(stdout);
    for (int n = 0; n < 2; n++) {                    /* handle 2 messages, then stop */
        char buf[100];
        struct sockaddr_in client;
        socklen_t len = sizeof client;
        int r = recvfrom(s, buf, sizeof buf - 1, 0, (struct sockaddr *)&client, &len);
        buf[r] = '\0';
        printf("From %s:%d -> \"%s\"\n", inet_ntoa(client.sin_addr), ntohs(client.sin_port), buf);
        fflush(stdout);
        sendto(s, buf, r, 0, (struct sockaddr *)&client, len);  /* 3. send it back (echo) */
    }
    close(s);
    return 0;
}
