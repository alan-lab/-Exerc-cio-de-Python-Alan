META = 1000

def verificar_producao(quantidade_produzida):
    try:
        producao = int(quantidade_produzida)
    except ValueError:
        return "Erro: Entrada inválida. Por favor, insira um número inteiro."

    diferenca = META - producao

    if diferenca <= 0:
        return f"META ATINGIDA! Produção de {producao} unidades, superando a meta em {abs(diferenca)}."
    
    else:
        return f"META NÃO ATINGIDA. Faltam {diferenca} unidades para atingir a meta de {META}."

entrada = input("Insira a quantidade produzida hoje: ")
resultado = verificar_producao(entrada)
print(resultado)