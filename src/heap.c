#include <stdio.h>

#define MAX 100

typedef struct {
    int heap[MAX];
    int size;
} MinHeap;

void heap(MinHeap* h) { // init
    h->size = 0;
}

void add(MinHeap* h, int value) {
    if (h->size >= MAX) return;

    int index = h->size;
    h->heap[index] = value;
    h->size++;

    // reorganizar para cima
    while (index > 0) {
        int parent = (index - 1) / 2;

        if (h->heap[index] < h->heap[parent]) {
            int temp = h->heap[index];
            h->heap[index] = h->heap[parent];
            h->heap[parent] = temp;

            index = parent;
        } else break;
    }
}

// reorganizar
void reorder(MinHeap* h, int index) {
    int smallest = index;
    int left = 2 * index + 1;
    int right = 2 * index + 2;

    if (left < h->size && h->heap[left] < h->heap[smallest]) smallest = left;
    if (right < h->size && h->heap[right] < h->heap[smallest]) smallest = right;

    if (smallest != index) {
        int temp = h->heap[index];
        h->heap[index] = h->heap[smallest];
        h->heap[smallest] = temp;

        reorder(h, smallest);
    }
}

// remover o menor elemento
int extract_min(MinHeap* h) {
    if (h->size == 0) return -1;

    int minimum = h->heap[0];

    h->heap[0] = h->heap[h->size - 1];
    h->size--;
    if (h->size > 0) reorder(h, 0);

    return minimum;
}

void display(MinHeap* h) {
    printf("Heap: ");
    for (int i = 0; i < h->size; i++) printf("%d ", h->heap[i]);
    printf("\n");
}

int main() {
    MinHeap h;

    heap(&h);
    add(&h, 3);
    add(&h, 20);
    add(&h, 15);
    add(&h, 7);
    add(&h, 10);
    add(&h, 8);
    add(&h, 4);
    add(&h, 9);
    add(&h, 1);
    display(&h);
    printf("o menor removido: %d\n", extract_min(&h));
    display(&h);
    return 0;
}
