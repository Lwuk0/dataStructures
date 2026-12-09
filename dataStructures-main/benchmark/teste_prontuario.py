import sys
import os
import time
import random

# Importa os arquivos limpos da pasta principal
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import tree
import binary
import heap

# --- FUNÇÕES AUXILIARES PARA OPERAR AS ÁRVORES EM ESCALA ---

def buscar_menor_comum(raiz):
    if raiz is None:
        return None
    menor = raiz.data
    for filho in raiz.children:
        menor_filho = buscar_menor_comum(filho)
        if menor_filho is not None and menor_filho < menor:
            menor = menor_filho
    return menor

def inserir_binaria(raiz, valor):
    novo = binary.Node(valor)
    if raiz is None:
        return novo

    atual = raiz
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
    return raiz

def remover_menor_binaria(raiz):
    if raiz is None:
        return None, None

    # Caso especial: o próprio nó raiz já é o menor (não tem filho à esquerda)
    if raiz.left is None:
        return raiz.right, raiz.value

    # Desce sempre para a esquerda até achar o último nó
    pai = raiz
    atual = raiz.left
    while atual.left is not None:
        pai = atual
        atual = atual.left

    # Remove o menor nó e liga o filho direito dele (se existir) no pai
    pai.left = atual.right
    return raiz, atual.value
# --- EXECUÇÃO DA BENCHMARK (TRIAGEM HOSPITALAR: PRIORIDADES 1 A 5) ---

TOTAL_PACIENTES = 1000
ATENDIMENTOS = 50

random.seed(42)
pacientes = [random.randint(1, 5) for _ in range(TOTAL_PACIENTES)]

print(f"=== BENCHMARK DE TRIAGEM EM PYTHON ({TOTAL_PACIENTES} pacientes | {ATENDIMENTOS} chamadas) ===")

# 1. ÁRVORE COMUM (tree.py)
inicio = time.perf_counter()
raiz_comum = tree.Node(pacientes[0])
fila = [raiz_comum]
for gravidade in pacientes[1:]:
    pai = fila[0]
    novo = tree.Node(gravidade)
    pai.add(novo)
    fila.append(novo)
    if len(pai.children) == 10:
        fila.pop(0)
t_insercao = (time.perf_counter() - inicio) * 1000

inicio = time.perf_counter()
for _ in range(ATENDIMENTOS):
    buscar_menor_comum(raiz_comum)
t_chamadas = (time.perf_counter() - inicio) * 1000
print(f"1. tree.py   -> Registrar fila: {t_insercao:.2f} ms | Chamar {ATENDIMENTOS}x: {t_chamadas:.2f} ms")

# 2. ÁRVORE BINÁRIA (binary.py)
inicio = time.perf_counter()
raiz_binaria = None
for gravidade in pacientes:
    raiz_binaria = inserir_binaria(raiz_binaria, gravidade)
t_insercao = (time.perf_counter() - inicio) * 1000

inicio = time.perf_counter()
for _ in range(ATENDIMENTOS):
    raiz_binaria, _ = remover_menor_binaria(raiz_binaria)
t_chamadas = (time.perf_counter() - inicio) * 1000
print(f"2. binary.py -> Registrar fila: {t_insercao:.2f} ms | Chamar {ATENDIMENTOS}x: {t_chamadas:.2f} ms")

# 3. MIN-HEAP (heap.py)
inicio = time.perf_counter()
h = heap.MinHeap()
for gravidade in pacientes:
    h.add(gravidade)
t_insercao = (time.perf_counter() - inicio) * 1000

inicio = time.perf_counter()
for _ in range(ATENDIMENTOS):
    h.extract_min()
t_chamadas = (time.perf_counter() - inicio) * 1000
print(f"3. heap.py   -> Registrar fila: {t_insercao:.2f} ms | Chamar {ATENDIMENTOS}x: {t_chamadas:.2f} ms")