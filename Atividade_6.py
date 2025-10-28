print("EXERCÍCIO 6: CONTADOR DE PRODUÇÃO POR TURNO")

producao_total = 0
duracao_turno = 8

print("Início do Contador de Produção por Turno de", duracao_turno, "horas.")

for hora in range(1, duracao_turno + 1):
    try:
        producao_hora = int(input("Digite a produção da hora " + str(hora) + ": "))
        producao_total = producao_total + producao_hora
    except ValueError:
        print("Aviso: Entrada inválida. Contabilizando 0 para esta hora.")

print("")
print("--- FIM DO TURNO ---")
print("Total de horas trabalhadas:", duracao_turno)
print("Produção total do turno:", producao_total)