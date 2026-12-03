#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct Node {
    char data;
    struct Node* children[10]; // presumo q n passa de 10
    int child;
} Node;

Node* create(char charac) {
    Node* node = malloc(sizeof(Node));

    node->data = charac;
    node->child = 0;

    return node;
}

void add(Node* parent, Node* child) {
    if (parent->child < 10) parent->children[parent->child++] = child;
}

void display(Node* root, int level) {
    if (root == NULL) return;

    for (int i = 0; i < level; i++) printf("  ");
    printf("%c\n", root->data); // line breaak
    for (int i = 0; i < root->child; i++) display(root->children[i], level + 1);
}

int main() {
    Node* root = create('A');
    Node* b = create('B');
    Node* c = create('C');
    Node* d = create('D');

    add(root, b);
    add(root, c);
    add(root, d);
    add(b, create('E'));
    add(b, create('F'));
    add(c, create('G'));
    display(root, 0);

    return 0;
}
