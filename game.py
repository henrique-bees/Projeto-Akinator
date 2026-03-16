"""
Módulo do jogo de adivinhação inspirado no Akinator.
Henrique - Jogo de Adivinhação
"""

from tree import build_tree


def play_game():
    """
    Simula o jogo de adivinhação usando a árvore de decisão.
    
    Fluxo do jogo:
    1. Começa na raiz da árvore
    2. Faz uma pergunta ao usuário
    3. Recebe 's' ou 'n' como resposta
    4. Segue para o próximo nó (ramo sim ou não)
    5. Para ao chegar em uma resposta final
    6. Exibe o objeto adivinhado
    
    Exemplo de execução:
        Vive na água? (s/n): s
        É mamífero? (s/n): s
        Você pensou em: Golfinho
    """
    
    print("=" * 50)
    print("BEM-VINDO AO MINI AKINATOR!")
    print("=" * 50)
    print("Pense em um animal e responda às perguntas com 's' ou 'n'")
    print("=" * 50)
    print()
    
    root = build_tree()
    node_atual = root
    
    while node_atual:
        # Se chegou em uma folha (resposta)
        if node_atual.answer:
            print(f"\n{'=' * 50}")
            print(f"Você pensou em: {node_atual.answer}")
            print(f"{'=' * 50}\n")
            break
        
        # Se ainda é uma pergunta
        if node_atual.question:
            # Fazer pergunta e validar entrada
            while True:
                resposta = input(f"{node_atual.question} (s/n): ").lower().strip()
                
                if resposta == 's':
                    node_atual = node_atual.yes
                    break
                elif resposta == 'n':
                    node_atual = node_atual.no
                    break
                else:
                    print("Entrada inválida! Por favor, digite 's' para sim ou 'n' para não.")


def run_game():
    """
    Inicia o jogo de adivinhação.
    """
    play_game()


if __name__ == "__main__":
    run_game()
