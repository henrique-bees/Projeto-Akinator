"""
Arquivo principal do projeto Akinator Tree.
Ygor - Main
"""

from bfs import bfs
from dfs import dfs
from game import play_game
from tree import build_tree


def main():
    """
    Executa a montagem da árvore, o DFS, o BFS e o jogo.
    """
    root = build_tree()

    print("=== DFS ===")
    dfs(root)

    print("\n=== BFS ===")
    bfs(root)

    print("\n=== JOGO ===")
    play_game()


if __name__ == "__main__":
    main()
