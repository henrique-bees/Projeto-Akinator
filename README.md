# Akinator Tree

Projeto em Python que implementa uma árvore de decisão binária para simular um jogo de adivinhação de animais. A aplicação também inclui os algoritmos de busca em profundidade (DFS) e busca em largura (BFS) para percorrer a árvore e mostrar a ordem de visita dos nós.

## Descrição do projeto

O sistema monta uma árvore de decisão com perguntas e respostas sobre animais. A partir dessa árvore, é possível:

- Percorrer os nós em profundidade usando DFS.
- Percorrer os nós por níveis usando BFS.
- Jogar uma versão simples de adivinhação no terminal.

## Estrutura dos arquivos

- `tree.py`: define a classe `Node` e monta a árvore de decisão com `build_tree()`.
- `dfs.py`: implementa a busca em profundidade (Depth First Search).
- `bfs.py`: implementa a busca em largura (Breadth First Search).
- `game.py`: executa o jogo de adivinhação no terminal.
- `main.py`: arquivo principal que executa a árvore, o DFS, o BFS e o jogo em sequência.

## Como executar

Certifique-se de ter o Python 3 instalado. Depois, no diretório do projeto, execute:

```bash
python3 main.py
```

O terminal exibirá:

1. O percurso em DFS.
2. O percurso em BFS.
3. O jogo de adivinhação.

## Saída esperada do BFS

```text
Vive na água?
É mamífero?
Tem asas?
Golfinho
Tubarão
Águia
Cachorro
```

## Comparação entre DFS e BFS

| Pergunta | DFS | BFS |
| --- | --- | --- |
| Qual é mais rápido em árvores profundas? | DFS | BFS |
| Qual consome mais memória? | Menos memória na maioria dos casos | Mais memória |
| Quando usar BFS? | Não é a escolha principal para menor caminho por níveis | Menor caminho ou explorar por níveis |
| Quando usar DFS? | Explorar caminhos completos | Não é a escolha principal para esse caso |

## Observação

Neste projeto, a árvore representa perguntas sobre animais e cada caminho leva a uma resposta final. Isso torna o projeto útil para praticar estruturas de dados, recursão e algoritmos clássicos de busca.
