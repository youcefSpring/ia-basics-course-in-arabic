#include <stdio.h>

/* A simulated activation stack: each cell is a frame */
typedef struct {
    const char *function;
    int parameter;
    int return_line;      /* line number where to resume */
} Frame;

Frame stack[100];
int top = 0;              /* number of pushed frames */

void push(const char *function_name, int parameter_value, int return_line) {
    stack[top].function = function_name;
    stack[top].parameter = parameter_value;
    stack[top].return_line = return_line;
    top++;
}

void pop(void) {
    top--;
}

void show(void) {
    printf("stack :");
    for (int i = 0; i < top; i++)
        printf(" [%s(%d)]", stack[i].function, stack[i].parameter);
    printf("\n");
}

int main(void) {
    push("main", 0, 0);   show();
    push("fact", 3, 12);  show();
    push("fact", 2, 7);   show();
    push("fact", 1, 7);   show();
    pop();                show();   /* return from fact(1) */
    pop();                show();
    pop();                show();
    return 0;
}
