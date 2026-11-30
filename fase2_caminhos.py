from mapa import mapa_romenia, heuristica_bucareste
# ----- PASSO 2: função que devolve o custo de UMA estrada ----
def custo_da_estrada(origem, destino):
      """Devolve os km da estrada origem -> destino, ou None se ela não existe."""
      for vizinho, custo in mapa_romenia[origem]:
          if vizinho == destino:
              return custo
      return None
#quebrei a cabeça para entender que esta é a função que devolve o custo de uma estrada, e que ela percorre o dicionário 
# mapa_romenia para encontrar o custo da estrada entre a cidade de origem e a cidade de destino.
#  Se a estrada não existir, ela retorna None. Eu testei a função com o print(custo_da_estrada("Arad", "Zerind")) e ela retornou 75,
# que é o custo da estrada entre Arad e Zerind. Levei um tempão para entender que eu deveria, obviamente, dar os nomes das cidades 
# para que ela trouxesse o custo. 
print(custo_da_estrada("Arad", "Zerind"))
#testei com duas cidades que não são vizinhas e apareceu None, que era o retorno esperado.
print(custo_da_estrada("Arad", "Oradea"))
#agora testando com os exemplos do PDF
print('Arad -> Sibiu custa', custo_da_estrada('Arad', 'Sibiu'), 'km')
print('Arad -> Bucharest custa', custo_da_estrada('Arad', 'Bucharest'),'(não existe estrada direta)')
 # ----- PASSO 3: função que soma o custo de um caminho inteiro ----
#Agora ele vai criar uma caminho que vai ser uma lista de cidades e devolve a soma das estradas (custo), em km. Como um caminho, por
#exemplo, com 4 cidades tem 3 estradas, ele vai percorrer a lista de cidades e somar o custo de cada estrada. Ele vai fazer isso com
# o for que vai de 0 até o tamanho da lista - 1, porque ele vai pegar a cidade atual e a próxima cidade. Ele vai chamar a função 
# custo_da_estrada para pegar o custo da estrada entre as duas cidades e somar ao total. No final, ele vai devolver o total.
def custo_do_caminho(caminho):
    """Recebe uma lista de cidades e devolve a soma das estradas, em km."""
    total = 0
    for i in range(len(caminho) - 1):
        custo = custo_da_estrada(caminho[i], caminho[i + 1])
        if custo is None:
            return None
        total = total + custo
    return total
#Agora testando os exemplos do PDF, que são os caminhos por Fagaras e por Pitesti. Ele vai criar duas listas de cidades,
# uma para cada caminho. O meu deu erro no return total. Não entendi examente qual foi o problema, cliquei no erro e ele me levou 
# para a função custo_do_caminho, que estava com o return total e ele mesmo corrigiu sozinho. 
#Apaereceu agora o 'join' que eu não tinha entendido ainda, mas ele vai juntar as cidades com ' -> ' entre elas. Esse sinalzinho é 
# só para deixar mais bonito na hora de imprimir. Ele vai imprimir o caminho por Fagaras e o custo, e depois o caminho por Pitesti 
# e o custo com o 'Km' no final.
por_fagaras = ['Arad', 'Sibiu', 'Fagaras', 'Bucharest']
por_pitesti = ['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest']
por_Timissoara = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']
print()
print('Caminho por Fagaras:', ' -> '.join(por_fagaras))
print('   custo =', custo_do_caminho(por_fagaras), 'km')
print('Caminho por Pitesti:', ' -> '.join(por_pitesti))
print('   custo =', custo_do_caminho(por_pitesti), 'km')
print('Caminho por Timisoara:', ' -> '.join(por_Timissoara))
print('   custo =', custo_do_caminho(por_Timissoara), 'km')
# ----- PASSO 5: g(n), h(n) e f(n) ao longo de um caminho ----
#Agora o PDF traz uma função que vai receber um caminho e imprimir o g(n), h(n) e f(n) para cada cidade do caminho. Essa função vai 
# imprimir o cabeçalho com os nomes das colunas, e depois vai percorrer a lista de cidades do caminho. Para cada cidade, vai calcular
# o g(n) chamando a função custo_do_caminho com o caminho até aquela cidade, o h(n) pegando o valor da heurística para aquela cidade
# e o f(n) somando g(n) e h(n). Então vai imprimir os valores formatados com 5 casas à direita (por isso o sinalzinho de maior) e a 
# cidade com 15 casas à esquerda (por isso o sinalzinho de menor). Ele vai fazer isso para cada cidade do caminho.
# ele está usando o exemplo anterior caminho por Fagaras e caminho por Pitesti, imprimindo os valores de g(n), h(n) e f(n) para cada 
# cidade desses caminhos.
def mostrar_g_h_f(caminho):
    print(f'  {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        print(f'  {cidade:<15} {g:>5} {h:>5} {f:>5}')
print()
print('Valores ao longo do caminho por Fagaras:')
mostrar_g_h_f(por_fagaras)
print()
print('Valores ao longo do caminho por Pitesti:')
mostrar_g_h_f(por_pitesti)



