#include <stdio.h>

int count(void) {
    static int call_count = 0;  /* static area: survives between calls */
    int local_counter = 0;      /* stack: recreated at every call */
    call_count++; local_counter++;
    printf("call_count = %d, local_counter = %d\n", call_count, local_counter);
    return call_count;
}

int main(void) {
    count(); count(); count();
    return 0;
}
