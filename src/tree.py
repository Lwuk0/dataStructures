class Node:
    def __init__(self, data):
        self.data = data
        self.children = []

    def add(self, child):
        self.children.append(child)

    def display(self, level = 0): # Não sei uma forma boa de demonstrar uma tree.
        print("  " * level + str(self.data))

        for child in self.children:
            child.display(level + 1)

if __name__ == "__main__":
    root = Node("A")
    b = Node("B")
    c = Node("C")
    d = Node("D")

    root.add(b)
    root.add(c)
    root.add(d)
    b.add(Node("E"))
    b.add(Node("F"))
    c.add(Node("G"))
    root.display()
