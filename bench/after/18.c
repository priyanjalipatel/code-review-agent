#include <stdio.h>

/* Prints a greeting. The name comes from the network and can have any length. */
void greet(const char *name) {
    char buffer[32];
    snprintf(buffer, sizeof buffer, "%s", name);
    printf("Hello, %s\n", buffer);
}
