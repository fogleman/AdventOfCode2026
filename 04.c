#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int count(const char *line) {
    const int N = strlen(line);
    for (int n = 1; n <= N; n++) {
        int valid = 1;
        for (int i = 0; valid && i < n; i++) {
            char c = '?';
            for (int j = i; valid && j < N; j += n) {
                char d = line[j];
                if (c == '?') {
                    c = d;
                } else if (d != '?' && c != d) {
                    valid = 0;
                }
            }
        }
        if (valid) {
            return n;
        }
    }
    return 0;
}

int main() {
    char line[16];
    char combined[65536];
    int total = 0;
    while (fgets(line, sizeof(line), stdin)) {
        line[strlen(line) - 1] = '\0';
        strcat(combined, line);
        total += count(line);
    }
    printf("%d\n", total);
    printf("%d\n", count(combined));
    return 0;
}
