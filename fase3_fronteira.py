# _*_ coding: utf-8 _*_
from mapa import mapa_romenia, heuristica_bucareste
# Um nó é uma tupla com 4 posições: (f, g, cidade, caminho)
#Agora será criada a fronteira, que é uma lista de nós. Inicialmente, a fronteira terá apenas o nó inicial, 
# que é a cidade de Arad.
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])
fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)
# ----- PASSO 3: tirar o primeiro nó da fronteira ----
#pop é usado para remover o primeiro elemento da lista fronteira. O nó removido é armazenado na variável no, e suas 
# informações são extraídas para f_atual, g_atual, cidade_atual e caminho, no ultimo print apareceram somente os []
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
print()
print('Nó retirado:', no)
print('  f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual,
    '| caminho =', caminho)
print('Fronteira agora:', fronteira)
# ----- PASSO 4: gerar os filhos (vizinhos) do nó retirado ----
#criar um nó novo para cada estrada que sai da cidade atual. Cada nó novo terá o custo g atualizado, a heurística h 
# do vizinho e o caminho atualizado.
# o ultimo print deste bloco mostra a fronteira depois de expandir o nó Arad, com os nós filhos adicionados no 
# final da lista, com ('  ', item) para cada nó filho.
# o append é usado para adicionar cada nó filho à lista fronteira. Cada nó filho é uma tupla com 4 posições: 
# (f, g, vizinho, caminho).
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))
print()
print('Fronteira depois de expandir Arad (ordem de inserção):')
for item in fronteira:
    print('  ', item)
# ----- PASSO 5: ordenar a fronteira pelo f ----
#lambda é uma função anônima que recebe um nó (uma tupla) e retorna o valor de f (posição 0 da tupla). 
# A função sort() ordena a lista fronteira com base nos valores de f, garantindo que o nó com o menor f esteja 
# no início da lista.
fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print('  ', item)
# ----- PASSO 6: o próximo nó a ser expandido ----
#proximo é o nó com o menor f, que está no início da lista fronteira. O pop(0) remove esse nó da lista e o armazena
# na variável proximo. Em seguida, o código imprime as informações do próximo nó a ser expandido, incluindo a cidade 
# e o valor de f.
proximo = fronteira.pop(0)
print()
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0])

