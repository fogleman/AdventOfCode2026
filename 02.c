#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 4096

int code(char c) {
    switch (c) {
    case 'r': return 0;
    case 'o': return 1;
    case 'y': return 2;
    case 'g': return 3;
    case 'b': return 4;
    case 'v': return 5;
    }
    return 0;
}

int step(int a, int b) {
    int r = ((a % b) + b) % b;
    return r ? r : b;
}

int main() {
    char buffer[N];
    int program[N];
    int counts[6] = {0};
    fgets(buffer, sizeof(buffer), stdin);
    const int n = strlen(buffer);
    for (int i = 0; i < n; i++) {
        program[i] = code(buffer[i]);
        counts[program[i]]++;
    }

    // part 1
    {
        int idx = 0;
        int dist = 0;
        for (int i = 0; i < n; i++) {
            dist += step(program[i] - idx, 6);
            idx = program[i];
        }
        printf("%d\n", dist);
    }

    // part 2
    {
        int idx = 0;
        int dist = 0;
        for (int i = 0; i < n; i++) {
            int bestd = -1;
            int bestj = -1;
            for (int j = 0; j < 6; j++) {
                if (counts[j] <= 0) {
                    continue;
                }
                int d = step(j - idx, 6);
                if (d > bestd) {
                    bestd = d;
                    bestj = j;
                }
            }
            dist += bestd;
            idx = bestj;
            counts[bestj]--;
        }
        printf("%d\n", dist);
    }

    return 0;
}
