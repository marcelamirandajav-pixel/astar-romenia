from mapa import mapa_romenia, heuristica_bucareste
h_zero = {c: 0 for c in mapa_romenia}
print (h_zero)
# Exemplo de como estava antes:
# caminho, custo, iteracoes = busca_a_estrela(mapa_romenia, 'Arad', 'Bucharest', heuristica)

# Como deve ficar agora:
caminho, custo, iteracoes = busca_a_estrela(mapa_romenia, 'Arad', 'Bucharest', h_zero)
print(f'Caminho: {caminho}')
