from mapa import mapa_romenia, heuristica_bucareste
inicio = 'Sibiu'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])
fronteira = [no_inicial]
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
print()
print('Nó retirado:', no)
print('  f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual,
      '| caminho =', caminho)
print()
cidade_atual= 'Sibiu'
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))
print()
print('Fronteira depois de expandir Sibiu (ordem de inserção):')
for item in fronteira:
    print('  ', item)
#o meu não printou o mesmo resultado que o PDF, copiei o passo 4, mas ele precisa do passo 3, que é o pop do nó Arad, 
# para que o g_atual seja 0 e o caminho seja ['Arad'], assim como no PDF. Troquei a cidade_atual para 'Sibiu'
fronteira.sort(key=lambda no: no[1])
print()
print('Fronteira ordenada pelo g (posição 1 da tupla):')
for item in fronteira:
    print('  ', item)
#quando mudei para no[1] o próprio programa me fez colocar "ordenar pelo g (posição 1 da tupla)" no print, 
# mas o PDF pede para ordenar pelo f