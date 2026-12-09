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
