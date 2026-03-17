"""
Módulo de busca em largura (BFS) para a árvore de decisão.
Ygor - BFS
"""

from collections import deque

from tree import build_tree


def bfs(root):
    """
    Implementa o algoritmo Breadth First Search (BFS) - Busca em Largura.

    Percorre a árvore nível por nível usando uma fila.

    Args:
        root (Node): O nó raiz da árvore de decisão.
    """
    if root is None:
        return

    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node.question:
            print(node.question)
        elif node.answer:
            print(node.answer)

        if node.yes:
            queue.append(node.yes)

        if node.no:
            queue.append(node.no)


def run_bfs():
    """
    Executa o algoritmo BFS na árvore de decisão.
    """
    root = build_tree()
    bfs(root)


if __name__ == "__main__":
    run_bfs()
