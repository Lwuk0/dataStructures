#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    char value;
    struct Node* left;
    struct Node* right;
} Node;

Node* createNode(char value) {
    Node* node = malloc(sizeof(Node));

    node->value = value;
    node->left = NULL;
    node->right = NULL;

    return node;
}

void display(Node* root, int level, const char* prefix) {
    if (root == NULL) return;

    for (int i = 0; i < level; i++) printf("   ");
    printf("%s%c\n", prefix, root->value);
    display(root->left, level + 1, "   ");
    display(root->right, level + 1, "   ");
}

int main() {
    Node* root = createNode('A');

    root->left = createNode('B');
    root->right = createNode('C');
    root->left->left = createNode('D');
    root->left->right = createNode('E');
    root->right->left = createNode('F');
    root->right->right = createNode('G');
    printf("Display:\n");
    printf("A de cima e sempre a esquerda!\n");
    display(root, 0, "");

    return 0;
}
