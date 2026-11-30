# Calcule o custo de Arad → Timisoara → Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest
#esse desafio deu muito trabalho, pois por causa dele descobri que a função custo_do_caminho estava com um erro no return total,
# que não estava retornando o valor correto. Voltei, corrigi o erro e agora o desafio está funcionando corretamente. Ele vai 
# calcular o custo do caminho por Timisoara e imprimir o custo total em km, que bate com o resultado do PDF. 
from fase2_caminhos import custo_do_caminho, mostrar_g_h_f
import mapa
por_Timissoara = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']
print('  custo =', custo_do_caminho(por_Timissoara), 'km')
mostrar_g_h_f(por_Timissoara)



