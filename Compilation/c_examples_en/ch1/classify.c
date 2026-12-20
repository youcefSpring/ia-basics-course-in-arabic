#include <stdio.h>
#include <ctype.h>

int main(void) {
    char text[] = "x1 = 42;";
    int position = 0;
    while (text[position] != '\0') {
        char character = text[position];
        if (isdigit(character))       printf("'%c' : digit\n", character);
        else if (isalpha(character))  printf("'%c' : letter\n", character);
        else if (character == ' ')    printf("' ' : space\n");
        else                          printf("'%c' : symbol\n", character);
        position++;
    }
    return 0;
}
