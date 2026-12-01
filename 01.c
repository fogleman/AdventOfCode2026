#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 1000

typedef struct {
    int i;
    int n;
} Value;

int cmp(const void *a, const void *b) {
    int v1 = ((const Value *)a)->n;
    int v2 = ((const Value *)b)->n;
    return (v1 > v2) - (v1 < v2);
}

void print(Value *v, int i) {
    printf("%d\n", v[i+0].i * v[i+1].i * v[i+2].i);    
}

int main() {
    Value values[N] = {0};
    for (int i = 0; i < N; i++) {
        values[i].i = i;
    }

    char buffer[16];
    while (fgets(buffer, sizeof(buffer), stdin)) {
        values[atoi(buffer)].n++;
    }

    qsort(values, N, sizeof(Value), cmp);

    int zeros = 0;
    for (int i = 0; i < N; i++) {
        zeros += values[i].n == 0;
    }

    print(values, N - 3);
    print(values, zeros);

    return 0;
}
