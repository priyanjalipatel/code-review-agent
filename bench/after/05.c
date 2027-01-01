#include <stdio.h>
#include <string.h>

/* Prints a greeting. The name comes from the network and can have any length. */
void greet(const char *name) {
    char buffer[32];
    strcpy(buffer, name);
    printf("Hello, %s\n", buffer);
}
