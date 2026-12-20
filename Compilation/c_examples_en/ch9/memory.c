#include <stdio.h>
#include <stdlib.h>

int global_value = 10;     /* static data */

void function(void) { }    /* code */

int main(void) {
    int local_value = 20;                      /* stack */
    int *heap_block = malloc(sizeof(int));     /* heap  */
    *heap_block = 30;
    printf("code   : %p\n", (void *)function);
    printf("global : %p\n", (void *)&global_value);
    printf("heap   : %p\n", (void *)heap_block);
    printf("stack  : %p\n", (void *)&local_value);
    free(heap_block);
    return 0;
}
