"""
Módulo de busca em profundidade (DFS) para a árvore de decisão.
Henrique - DFS
"""

from tree import build_tree


def dfs(node):
    """
    Implementa o algoritmo Depth First Search (DFS) - Busca em Profundidade.
    
    Percorre a árvore visitando um caminho completo até as folhas antes de voltar.
    Usa pré-ordem: visita o nó, depois os filhos.
    
    Args:
        node (Node): O nó atual sendo visitado
    """
    if node is None:
        return
    
    # Visita o nó atual
    if node.question:
        print(node.question)
    elif node.answer:
        print(node.answer)
    
    # Percorre primeiro o ramo "sim"
    if node.yes:
        dfs(node.yes)
    
    # Depois percorre o ramo "não"
    if node.no:
        dfs(node.no)


def run_dfs():
    """
    Executa o algoritmo DFS na árvore de decisão.
    
    Exemplo de saída:
        Vive na água?
        É mamífero?
        Golfinho
        Tubarão
        Tem asas?
        Águia
        Cachorro
    """
    print("=" * 50)
    print("ALGORITMO DFS (Busca em Profundidade)")
    print("=" * 50)
    print("Ordem de visita (pré-ordem):\n")
    
    root = build_tree()
    dfs(root)
    
    print("\n" + "=" * 50)


if __name__ == "__main__":
    run_dfs()
