#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

/* TCP server : accepts ONE client, reads its question, answers. */
int main(void)
{
    int s = socket(AF_INET, SOCK_STREAM, 0);         /* SOCK_STREAM = TCP */
    if (s < 0) { perror("socket"); return 1; }
    int yes = 1;
    setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &yes, sizeof yes);

    struct sockaddr_in me = {0};
    me.sin_family = AF_INET;
    me.sin_port = htons(6000);
    me.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (bind(s, (struct sockaddr *)&me, sizeof me) < 0) { perror("bind"); return 1; }
    listen(s, 5);                                    /* waiting queue : 5 */
    printf("Server : waiting on port 6000...\n");

    int c = accept(s, NULL, NULL);                   /* handshake done */
    if (c < 0) { perror("accept"); return 1; }
    char buf[100];
    int n = read(c, buf, sizeof buf - 1);
    if (n < 0) { perror("read"); return 1; }
    buf[n] = '\0';
    printf("Server : question \"%s\"\n", buf);

    const char *ans = "Grade for the Networks module : 15/20";
    write(c, ans, strlen(ans));
    close(c);                                        /* closing (FIN) */
    close(s);
    return 0;
}
