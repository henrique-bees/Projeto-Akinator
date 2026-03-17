"""
Módulo de estrutura da árvore de decisão para o sistema Akinator.
Henrique - Estrutura da árvore
"""


class Node:
    """
    Representa um nó na árvore de decisão.
    
    Atributos:
        question (str): Pergunta do nó (None se for folha)
        answer (str): Resposta final do nó (None se for interno)
        yes (Node): Ramo da árvore para resposta "sim"
        no (Node): Ramo da árvore para resposta "não"
    """
    
    def __init__(self, question=None, answer=None):
        """
        Inicializa um nó da árvore de decisão.
        
        Args:
            question (str, optional): A pergunta do nó
            answer (str, optional): A resposta final (se for uma folha)
        """
        self.question = question
        self.answer = answer
        self.yes = None
        self.no = None


def build_tree():
    """
    Constrói a árvore de decisão inicial com 7 nós.
    
    Estrutura da árvore:
                     Vive na água?
                     /           \\
                  Sim             Não
                  /                \\
          É mamífero?           Tem asas?
          /        \\             /      \\
       Sim        Não        Sim       Não
       /            \\         /          \\
    Golfinho     Tubarão   Águia     Cachorro
    
    Returns:
        Node: O nó raiz da árvore de decisão
    """
    
    # Criar os nós folha (respostas finais)
    golfinho = Node(answer="Golfinho")
    tubarao = Node(answer="Tubarão")
    aguia = Node(answer="Águia")
    cachorro = Node(answer="Cachorro")
    
    # Criar nós internos (perguntas)
    # Nó: "É mamífero?"
    e_mamifero = Node(question="É mamífero?")
    e_mamifero.yes = golfinho
    e_mamifero.no = tubarao
    
    # Nó: "Tem asas?"
    tem_asas = Node(question="Tem asas?")
    tem_asas.yes = aguia
    tem_asas.no = cachorro
    
    # Nó raiz: "Vive na água?"
    vive_agua = Node(question="Vive na água?")
    vive_agua.yes = e_mamifero
    vive_agua.no = tem_asas
    
    return vive_agua
