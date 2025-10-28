def monitorar_temperatura(temperatura):
    try:
        temp = float(temperatura)
    except ValueError:
        return "Erro: Entrada inválida. Por favor, insira um número."

    if temp > 80:
        return f"TEMPERATURA: {temp}°C - ALERTA CRÍTICO: Sistema precisa de atenção imediata!"
    
    elif 60 <= temp <= 80:
        return f"TEMPERATURA: {temp}°C - AVISO: Temperatura elevada, monitorar!"
    
    else:
        return f"TEMPERATURA: {temp}°C - NORMAL: Temperatura em níveis seguros."

temperatura_atual = input("Insira a temperatura atual (°C): ")
resultado = monitorar_temperatura(temperatura_atual)
print(resultado)