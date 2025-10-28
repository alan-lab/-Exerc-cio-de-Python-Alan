print("ALERTA DE MANUTENÇÃO")

horas_alvo = 500
horas_operadas = 0
incremento = 50 

print("Simulação de Horas de Operação para Manutenção Preventiva.")
print("Alerta programado para:", horas_alvo, "horas.")
print("Horas Sendo operadas")

while horas_operadas < horas_alvo:
    
    horas_operadas = horas_operadas + incremento
    
    if horas_operadas >= horas_alvo:
        print("ALERTA: Manutenção necessária!")
        print("Horas totais operadas:", horas_operadas, "h")
        print("Simulação interrompida.")
        
    else:
        print("Horas operadas até agora:", horas_operadas, "h. Continua operando.")

print("Fim do programa de alerta.")