from mapa import mapa_romenia, heuristica_bucareste
def busca_a_estrela(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()
    while fronteira:
        key=lambda no: heuristica_bucareste[no[2]]
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)
        if cidade_atual == objetivo:
            return caminho, g_atual
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return None, float('inf')
caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo  :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')
#para o desafio mudei a linha do código de fronteira.sort(key=lambda no: no[0]) para key=lambda no: heuristica_bucareste[no[2]] e deu 
#certo
print()
from mapa import mapa_romenia, heuristica_bucareste
def busca_a_estrela(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()
    while fronteira:
        key=lambda no: heuristica_bucareste[no[2]]
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)
        if cidade_atual == objetivo:
            return caminho, g_atual
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho == objetivo: return caminho + [vizinho]   
            novo_g = g_atual + custo_estrada
            novo_f = novo_g + heuristica_bucareste[vizinho]
            fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return None, float('inf')
caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo  :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')
#A segunda alteração proposta no desafio não consegui realizar, deu erro e não consigo identificar o que está errado. Talvez tenha 
#colocado a linha nova no lugar errado.