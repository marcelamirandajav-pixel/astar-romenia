# -*- coding: utf-8 -*
# fase1_explorar.py — Fase 1: navegar nos dados, sem nenhuma busca ainda.
# Rode com:  python fase1_explorar.py
# ----- PASSO 1: trazer os dados do arquivo mapa.py ----
from mapa import mapa_romenia, heuristica_bucareste
#print: vai apresentar alguma coisa na tela; parenteses: o que vai ser feito
#neste caso uma frase; len: conta quantas chaves têm no dicionário mapa_romenia;
#mais outro parenteses para especificar onde o "len" vai contar.
print('Quantidade de cidades no mapa:', len(mapa_romenia))
#h(n): heusritica (a distancia em linha reta); len: conta quantos valores tem o dicionario
print('Quantidade de valores de h(n):', len(heuristica_bucareste))
#pular uma linha (printou um espaço em branco)
#colocamos uma variavel: vizinhos_arad, para guardar os valores do dicionário,
#escrevemos o nome dele e a chave, printa a lista de estradas
vizinhos_arad = mapa_romenia['Arad']
print()
print('Vizinhos de Arad:', vizinhos_arad)
print('Tipo do valor:', type(vizinhos_arad))

#Fiz uma alteração, troquei a variável para "segunda", deduzi que precisaria mudar também as posições e colocar [1] para a cidade 
# e [2] para o custo, mas deu erro. Voltei para [0] e [1] e funcionou.
segunda = vizinhos_arad[1]
print()
print('Segunda estrada que sai de Arad:', segunda)
print(' posição [0] -> cidade vizinha:', segunda[0])
print(' posição [1] -> custo em km :', segunda[1])
 # ----- PASSO 5: percorrer a lista com for e desempacotar ----
 #o sinal de igual entre aspas para que não seja interpretado como atribuição de valor.
 # o for usado para percorrer todos os itens da lista, separando cada tupla em duas variáveis: vizinho e custo.
print()
print('Estradas que saem de Arad:')
for vizinho, custo in mapa_romenia['Arad']:
  print('  Arad ->', vizinho, '=', custo, 'km')
# ----- PASSO 6: percorrer o mapa inteiro ----
# O primeiro print, igualmente os anteriores, inicia com uma frase que indica o que será exibido. Em seguida, 
# o for percorre todas as cidades do mapa_romenia, e para cada cidade, calcula a quantidade de estradas 
# (ou vizinhos), usando len(mapa_romenia[cidade]). Então ele vai mostrar o nome da cidade e a quantidade de estradas.
# No último print deste bloco, o f' é usado para formatar a saída, alinhando o nome da cidade com um espaço fixo de 15 caracteres 
# à esquerda e exibindo a quantidade de estradas à direita.
print()
print('Número de estradas de cada cidade:')
for cidade in mapa_romenia:
    quantidade = len(mapa_romenia[cidade])
    print(f'  {cidade:<15} {quantidade} estrada(s)')
 # ----- PASSO 7: consultar a heurística ----
# O segundo print busca pela chave 'Arad' dentro da heuristica_bucareste e retorna o valor numérico associado a ela e em seguida 
# Em seguida, o for percorre cada vizinho de Arad, obtendo o custo da estrada e a heurística correspondente a cada vizinho.
# o último print utiliza f-strings para formatar a saída, alinhando os nomes das cidades e os valores de custo e heurística de 
# forma organizada e visualmente mais bonita.
print()
print('h(Arad) =', heuristica_bucareste['Arad'], 'km em linha reta até Bucareste')
print('Para cada vizinho de Arad: custo da estrada e h(vizinho)')
for vizinho, custo in mapa_romenia['Arad']:
     h = heuristica_bucareste[vizinho]
     print(f'  {vizinho:<10} estrada = {custo:>3} km   h = {h:>3} km')


