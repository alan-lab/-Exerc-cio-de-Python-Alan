consumo_total = 0

print("CÁLCULO DE CONSUMO ENERGÉTICO DA FÁBRICA")

for i in range(1, 6):
    while True:
        try:
            consumo_maquina = float(input(f"Digite o consumo da Máquina {i} (em kWh): "))
            if consumo_maquina >= 0:
                consumo_total = consumo_total + consumo_maquina
                break
            else:
                print("O consumo deve ser um valor não negativo. Tente novamente.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

print("\n--- RELATÓRIO DE CONSUMO ---")
print(f"Número de máquinas monitoradas: 5")
print(f"Consumo total da fábrica: {consumo_total:.2f} kWh")
print("----------------------------")