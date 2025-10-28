import random


leitura_sensor = random.randint(0, 150)

print(f"VALOR LIDO DO SENSOR: {leitura_sensor}")
print("--- DIAGNÓSTICO ---")


if leitura_sensor >= 1 and leitura_sensor <= 100:
    print("Sensor OK")
else:
    print("Sensor com problema")
    print("A faixa de operação normal é entre 1 e 100.")