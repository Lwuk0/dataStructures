class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def display(root, level = 0, prefix = ""):
    if root is None: return

    print("   " * (level - 1) + prefix + str(root.value))
    display(root.left, level + 1, "   ")
    display(root.right, level + 1, "   ")

if __name__ == "__main__":
    root = Node('A')
    root.left = Node('B')
    root.right = Node('C')
    root.left.left = Node('D')
    root.left.right = Node('E')
    root.right.left = Node('F')
    root.right.right = Node('G')

    print("Display:")
    print("a de cima é sempre a esquerda!!")
    display(root)