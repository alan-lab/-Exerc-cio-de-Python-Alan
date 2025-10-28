print("EXERCÍCIO 7: CÁLCULO DE EFICIÊNCIA")

try:
    producao_real = float(input("Digite a produção real: "))
    producao_esperada = float(input("Digite a produção esperada: "))

    if producao_esperada > 0:
        eficiencia = (producao_real / producao_esperada) * 100
        eficiencia_formatada = round(eficiencia, 2)

        if eficiencia >= 90:
            classificacao = "Excelente"
        elif 70 <= eficiencia < 90:
            classificacao = "Boa"
        else:
            classificacao = "Precisa melhorar"

        print("")
        print("--- RESULTADO DA EFICIÊNCIA ---")
        print("Produção Real:", producao_real)
        print("Produção Esperada:", producao_esperada)
        print("Eficiência:", eficiencia_formatada, "%")
        print("Classificação:", classificacao)

    elif producao_esperada == 0:
        print("")
        print("Erro: A produção esperada não pode ser zero.")
        print("Não é possível calcular a eficiência.")
    else:
        print("")
        print("Erro: A produção esperada deve ser um valor positivo.")


except ValueError:
    print("")
    print("Erro: Entrada inválida. Digite apenas números para a produção.")