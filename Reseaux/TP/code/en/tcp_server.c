/* tcp_server.c: "server time" TCP server on 127.0.0.1:9001 */
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(void) {
    int s = socket(AF_INET, SOCK_STREAM, 0);         /* 1. a TCP socket */
    int yes = 1;
    setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &yes, sizeof yes);
    struct sockaddr_in me = {0};
    me.sin_family = AF_INET;
    me.sin_port = htons(9001);
    me.sin_addr.s_addr = inet_addr("127.0.0.1");
    if (bind(s, (struct sockaddr *)&me, sizeof me) < 0) { perror("bind"); return 1; }
    listen(s, 5);                                    /* 2. up to 5 waiting clients */
    printf("TCP server listening on 127.0.0.1:9001\n");
    fflush(stdout);
    for (int n = 0; n < 2; n++) {                    /* 2 clients, then stop */
        struct sockaddr_in client;
        socklen_t len = sizeof client;
        int c = accept(s, (struct sockaddr *)&client, &len);   /* 3. a client arrives */
        char name[50];
        int r = recv(c, name, sizeof name - 1, 0);   /* 4. read its name */
        name[r] = '\0';
        char hour[120];
        time_t t = time(NULL);
        strftime(hour, sizeof hour, "%H:%M:%S", localtime(&t));
        char msg[200];
        snprintf(msg, sizeof msg, "Salam %s, it is %s on the server", name, hour);
        send(c, msg, strlen(msg), 0);                /* 5. reply */
        printf("Client %s:%d (%s) served\n", inet_ntoa(client.sin_addr), ntohs(client.sin_port), name);
        fflush(stdout);
        close(c);                                    /* 6. close THIS connection */
    }
    close(s);
    return 0;
}
