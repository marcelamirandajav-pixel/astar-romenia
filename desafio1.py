from mapa import mapa_romenia, heuristica_bucareste
#Desafio1 - mostrar as cidades que só têm uma estrada (ou seja, aquelas que são "pontas" no mapa). Para isso, podemos percorrer 
# o dicionário mapa_romenia e verificar a quantidade de vizinhos de cada cidade. Se a quantidade for igual a 1, significa que a 
# cidade tem apenas uma estrada. Vamos implementar isso no código:
print()
print('Cidades com apenas uma estrada (pontas no mapa):')
for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print(f'  {cidade}')
#Mostrar as cidades com h(n), a distancia em linha reta, menor que 200 km:
print()
print('Cidades com heurística menor que 200 km:')
for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(f'  {cidade}: {heuristica_bucareste[cidade]} km')

#Mostrar a estrada mais longa no mapa, ou seja, a estrada com o maior custo em km. Ele ercorre todas as cidades e seus vizinhos.
print()
print("Estrada mais longa do mapa:")
max_custo = 0
estrada_mais_longa = ("", "", 0)  # (cidade1, cidade2, custo)
for cidade in mapa_romenia:
    for vizinho, custo in mapa_romenia[cidade]:
        if custo > max_custo:
            max_custo = custo
            estrada_mais_longa = (cidade, vizinho, custo)
print(f'  {estrada_mais_longa[0]} -> {estrada_mais_longa[1]} = {estrada_mais_longa[2]} km')