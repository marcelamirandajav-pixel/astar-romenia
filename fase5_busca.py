# -*- coding: utf-8 -*-
# ----- PASSO 1: importar os dados ----
from mapa import mapa_romenia, heuristica_bucareste
# ----- PASSO 2: a função de busca A* ----
# Tenho muita dificuldade com esse nó, na disciplina de Estrutura de Dados também estou penando para compreender esses conceitos
#a partir da fase4 já estou bem confusa com o que está acontecendo com esse monte de nó e como ele está guardando as informaçãoes, 
#descartanto e continua contando.
def busca_a_estrela(inicio, objetivo):
#Devolve (caminho, custo) do melhor caminho, ou (None, infinito)."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()
    while fronteira:
# escolhe o nó de menor f
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)
# teste de objetivo: feito ao RETIRAR o nó, não ao gerar
        if cidade_atual == objetivo:
            return caminho, g_atual
# cidade já explorada por um caminho melhor: descarta
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)
# gera os filhos e coloca na fronteira
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return None, float('inf')
#aqui por enquanto apresentou um erro de identação, somente. Já corrigi.
# ----- PASSO 3: chamar a função e mostrar o resultado ----
#Aqui ele está junto caminho e custo, mas não sei se é correto, pois não entendi muito bem o que está acontecendo com esse nó.
caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo  :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')

