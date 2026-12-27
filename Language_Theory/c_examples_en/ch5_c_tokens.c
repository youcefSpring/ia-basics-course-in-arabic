#include <stdio.h>                               // printf
#include <ctype.h>                               // isalpha, isdigit, isspace

int main(void) {                                 // start of the program
    const char *text = "age = age + 12;";        // one line of C
    int i = 0;                                   // reading position
    while (text[i] != '\0') {                    // until the end of the text
        if (isspace(text[i])) {                  // a space
            i++;                                 // we skip it
        } else if (isalpha(text[i])) {           // letter(letter|digit)*
            printf("name   : ");                 // it is a name
            while (isalnum(text[i]))             // while letter or digit
                printf("%c", text[i++]);         // writes and moves on
            printf("\n");                        // end of the name
        } else if (isdigit(text[i])) {           // digit digit*
            printf("number : ");                 // it is a number
            while (isdigit(text[i]))             // while digit
                printf("%c", text[i++]);         // writes and moves on
            printf("\n");                        // end of the number
        } else {                                 // everything else
            printf("symbol : %c\n", text[i++]);  // one single character
        }                                        // end of the choice
    }                                            // end of the text
    return 0;                                    // normal end
}                                                // end of the program
