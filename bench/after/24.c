#include <stdlib.h>
#include <string.h>

/* Returns a copy of text that the caller must free, or NULL. */
char *copy_text(const char *text) {
    size_t length = strlen(text);
    char *copy = malloc(length + 1);
    if (copy == NULL) return NULL;
    memcpy(copy, text, length + 1);
    return copy;
}
