/* udp_client.c: sends a message to the echo server and prints the reply */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(int argc, char *argv[]) {
    const char *msg = (argc > 1) ? argv[1] : "Salam";
    int s = socket(AF_INET, SOCK_DGRAM, 0);
    struct sockaddr_in server = {0};
    server.sin_family = AF_INET;
    server.sin_port = htons(9000);
    server.sin_addr.s_addr = inet_addr("127.0.0.1");

    sendto(s, msg, strlen(msg), 0, (struct sockaddr *)&server, sizeof server);
    char buf[100];
    int r = recvfrom(s, buf, sizeof buf - 1, 0, NULL, NULL);   /* wait for the echo */
    buf[r] = '\0';
    printf("Sent: %s | Reply: %s\n", msg, buf);
    close(s);
    return 0;
}
