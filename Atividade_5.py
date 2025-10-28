try:
    hora = int(input("Digite a hora atual (0 a 23): "))

    
    if 0 <= hora <= 23:
        
        if 6 <= hora < 12:
            turno = "Manhã"
        elif 12 <= hora < 18:
            turno = "Tarde"
        else:
         
            turno = "Noite"

        
        print("A hora atual é:", hora, "h")
        print("O turno é:", turno)

    else:
        print("Erro: A hora deve ser um valor entre 0 e 23.")

except ValueError:
    print("Erro: Entrada inválida. Digite apenas um número inteiro para a hora.")