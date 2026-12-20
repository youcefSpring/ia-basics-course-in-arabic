#include <stdio.h>
#include <stdlib.h>

int globale = 10;          /* donnees statiques */

void fonction(void) { }    /* code */

int main(void) {
    int locale = 20;                          /* pile */
    int *bloc_tas = malloc(sizeof(int));      /* tas  */
    *bloc_tas = 30;
    printf("code     : %p\n", (void *)fonction);
    printf("globale  : %p\n", (void *)&globale);
    printf("tas      : %p\n", (void *)bloc_tas);
    printf("pile     : %p\n", (void *)&locale);
    free(bloc_tas);
    return 0;
}
