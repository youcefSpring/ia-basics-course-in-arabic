#include <stdio.h>
#include <string.h>
#include <netdb.h>
#include <arpa/inet.h>

/* Ask the system (and so the DNS) for the IP address of a name. */
int main(void)
{
    struct addrinfo hints = {0}, *res, *p;
    hints.ai_family = AF_UNSPEC;           /* IPv4 or IPv6 */
    hints.ai_socktype = SOCK_STREAM;

    int err = getaddrinfo("localhost", "80", &hints, &res);
    if (err != 0) { printf("Error : %s\n", gai_strerror(err)); return 1; }

    for (p = res; p != NULL; p = p->ai_next) {
        char text[INET6_ADDRSTRLEN];
        void *addr;
        if (p->ai_family == AF_INET)
            addr = &((struct sockaddr_in *)p->ai_addr)->sin_addr;
        else
            addr = &((struct sockaddr_in6 *)p->ai_addr)->sin6_addr;
        inet_ntop(p->ai_family, addr, text, sizeof text);
        printf("localhost -> %s (%s)\n", text,
               p->ai_family == AF_INET ? "IPv4" : "IPv6");
    }
    freeaddrinfo(res);
    return 0;
}
