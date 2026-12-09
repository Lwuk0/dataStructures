import random
import time
from collections import deque
from datetime import datetime
from pathlib import Path

import binary
import heap
import tree

TOTAL_PATIENTS = 1000
ATENDIMENTOS = 50
RUNS = 10
SEED = 42
RESULTS_DIR = Path.cwd() / "results"

def buildArvoreComum(pacientes):
    root = tree.Node(pacientes[0])
    queue = deque([root])

    for gravidade in pacientes[1:]:
        parent = queue[0]
        novo = tree.Node(gravidade)

        parent.add(novo)
        queue.append(novo)
        if len(parent.children) == 10:
            queue.popleft()

    return root

def destroirMenorArvoreComum(root):
    if root is None:
        return None, None

    minNode = root
    minParent = None
    queue = deque([(root, None)])

    while queue:
        node, parent = queue.popleft()

        if node.data < minNode.data:
            minNode = node
            minParent = parent
        for child in node.children:
            queue.append((child, node))

    removido = minNode.data

    if minParent is None:
        if not root.children:
            return None, removido

        new_root = root.children[0]

        new_root.children.extend(root.children[1:])
        return new_root, removido

    idx = minParent.children.index(minNode)

    minParent.children[idx : idx + 1] = minNode.children
    return root, removido


def inserirBinary(root, valor):
    novo = binary.Node(valor)
    if root is None:
        return novo

    atual = root

    while True:
        if valor < atual.value:
            if atual.left is None:
                atual.left = novo
                break

            atual = atual.left
        else:
            if atual.right is None:
                atual.right = novo
                break

            atual = atual.right

    return root

def destroirMenorBinaria(root):
    if root is None:
        return None, None

    if root.left is None:
        return root.right, root.value

    parent = root
    atual = root.left
    while atual.left is not None:
        parent = atual
        atual = atual.left

    parent.left = atual.right
    return root, atual.value

def benchmarkTree(pacientes, atendimentos):
    inicio = time.perf_counter()
    root = buildArvoreComum(pacientes)
    tInsert = (time.perf_counter() - inicio) * 1000

    inicio = time.perf_counter()

    for _ in range(atendimentos):
        root, _ = destroirMenorArvoreComum(root)

    tCall = (time.perf_counter() - inicio) * 1000
    return tInsert, tCall

def benchmarkBinary(pacientes, atendimentos):
    inicio = time.perf_counter()
    root = None

    for gravidade in pacientes:
        root = inserirBinary(root, gravidade)

    tInsert = (time.perf_counter() - inicio) * 1000

    inicio = time.perf_counter()

    for _ in range(atendimentos):
        root, _ = destroirMenorBinaria(root)

    tCall = (time.perf_counter() - inicio) * 1000
    return tInsert, tCall

def benchmarkHeap(pacientes, atendimentos):
    inicio = time.perf_counter()
    h = heap.MinHeap()

    for gravidade in pacientes:
        h.add(gravidade)

    tInsert = (time.perf_counter() - inicio) * 1000
    inicio = time.perf_counter()

    for _ in range(atendimentos):
        h.extract_min()

    tCall = (time.perf_counter() - inicio) * 1000
    return tInsert, tCall

def main():
    rng = random.Random(SEED)
    started = datetime.now()
    lines = []

    def log(text=""):
        print(text)
        lines.append(text)

    log("Benchmark de triagem hospitalar")
    log(f"Pacientes: {TOTAL_PATIENTS} | Atendimentos: {ATENDIMENTOS} | Rodadas: {RUNS} | Seed: {SEED}")
    log("-" * 72)
    log()

    structures = [
        ("Árvore", benchmarkTree),
        ("Árvore binária", benchmarkBinary),
        ("Heap Data", benchmarkHeap)
    ]

    for label, benchCall in structures:
        insertMs = []
        callMs = []

        for _ in range(RUNS):
            pacientes = [rng.randint(1, 5) for _ in range(TOTAL_PATIENTS)]
            tInsert, tCall = benchCall(pacientes, ATENDIMENTOS)

            insertMs.append(tInsert)
            callMs.append(tCall)

        avgIns = sum(insertMs) / len(insertMs)
        avgCalls = sum(callMs) / len(callMs)

        log(f"{label}")
        log(f"  Inserir: Melhor {min(insertMs):6.3f} ms | Média {avgIns:6.3f} ms")
        log(f"  Atender: Melhor {min(callMs):6.3f} ms | Média {avgCalls:6.3f} ms")
        log()

    RESULTS_DIR.mkdir(parents = True, exist_ok = True)

    filepath = RESULTS_DIR / f"benchmark_{started:%Y-%m-%d_%H-%M-%S}.txt"

    filepath.write_text("\n".join(lines), encoding="utf-8")
    print(f"Results saved to {filepath}")

if __name__ == "__main__":
    main()