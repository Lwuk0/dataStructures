class MinHeap:
    def __init__(self):
        self.heap = []

    def add(self, value):
        self.heap.append(value)
        index = len(self.heap) - 1

        # reorganizar para cima
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] < self.heap[parent]:
                self.heap[index], self.heap[parent] = (self.heap[parent], self.heap[index])
                index = parent
            else:
                break

    # remover o smallest elemento
    def extract_min(self):
        if not self.heap:
            return None

        minimum = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            self.reorder(0)

        return minimum

    # reorganizar a Heap
    def reorder(self, index):
        size = len(self.heap)
        smallest = index

        left = 2 * index + 1
        right = 2 * index + 2

        if left < size and self.heap[left] < self.heap[smallest]:
            smallest = left

        if right < size and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = (self.heap[smallest], self.heap[index])
            self.reorder(smallest)

    def display(self):
        print("Heap:", self.heap)

if __name__ == "__main__":
    h = MinHeap()
    for value in [3, 20, 15, 7, 10, 8, 4, 9, 1]:
        h.add(value)

    h.display()
    print("o menor removido:", h.extract_min())
    h.display()